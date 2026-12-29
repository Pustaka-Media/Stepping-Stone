<h1>Emisi Terstimulasi dan Dasar Osilasi Laser</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas interaksi cahaya-materi, koefisien Einstein A dan B, lebar garis, inversi populasi sistem 3 dan 4 tingkat, penguatan optik dan saturasi, resonator Fabry-Perot, syarat ambang, persamaan laju, berkas Gaussian, stabilitas ABCD, koherensi, mode tunggal, Q-switching, mode-locking, ASE, serta pemompaan laser. Jenis laser spesifik (HeNe, CO2, Nd:YAG) dibahas pada Buku 27.</p>

<details>
<summary><h2>Bab 1: Interaksi Cahaya dan Materi: Kuantum Tingkat Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada transisi kuantum dua tingkat, koefisien Einstein, dan populasi termal sebagai landasan emisi terstimulasi, tanpa membahas rancangan resonator atau rincian konstruksi laser tertentu.</p>
  <details>
  <summary><h3>A. Transisi atom dua tingkat dan energi foton h nu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan antara selisih energi dua tingkat atom dan frekuensi foton yang dapat diserap atau dipancarkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton dan panjang gelombang transisi dari selisih energi tingkat yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Transisi dari tingkat energi E₂ ke E₁ menghasilkan foton dengan energi yang sama dengan selisih tingkat, ΔE = E₂ − E₁ = hν. Hubungan λ = c/ν mengubah frekuensi transisi menjadi panjang gelombang di vakum. (Saleh &amp; Teich, 2019, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>E₁ dan E₂ adalah energi tingkat dalam joule (J), dengan E₂ di atas E₁; ΔE adalah selisih energi dalam J; h = 6,62607015 × 10⁻³⁴ J s adalah konstanta Planck; ν adalah frekuensi dalam hertz (Hz); c = 299 792 458 m s⁻¹ adalah laju cahaya di vakum; λ adalah panjang gelombang dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE = hν = hc/λ. Langkah 1: hitung ΔE = E₂ − E₁. Langkah 2: hitung ν = ΔE/h atau λ = hc/ΔE sesuai besaran yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ΔE = 3,313035075 × 10⁻¹⁹ J, ν = ΔE/h = 5,000000000 × 10¹⁴ Hz dan λ = c/ν = 5,99584916 × 10⁻⁷ m = 599,584916 nm. Jawaban: frekuensi transisinya 5,000000000 × 10¹⁴ Hz dan panjang gelombangnya 599,584916 nm. Latihan: berapa energi foton dengan ν = 6,00 × 10¹⁴ Hz? (Jawaban: 3,97564209 × 10⁻¹⁹ J.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada kinematika transisi dua tingkat dan tidak membahas rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang proses Einstein yang menghubungkan transisi dengan laju absorpsi dan emisi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memakai λ = c/ν untuk panjang gelombang di dalam medium tanpa mengganti laju cahaya vakum dengan laju fase dalam medium.</p>
  </details>
  <details>
  <summary><h3>B. Tiga proses Einstein: absorpsi, emisi spontan, emisi terstimulasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan absorpsi, emisi spontan, dan emisi terstimulasi melalui arah perpindahan populasi serta ketergantungannya pada medan radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi proses yang sesuai dari perubahan tingkat energi atom dan menuliskan laju masing-masing untuk intensitas radiasi yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Absorpsi memindahkan atom dari tingkat bawah ke tingkat atas dengan laju per atom B₁₂ρ(ν), sedangkan emisi terstimulasi memindahkan atom ke bawah dengan laju per atom B₂₁ρ(ν). Emisi spontan berlangsung tanpa medan pemicu dengan laju per atom A₂₁, sehingga laju total emisi dari populasi N₂ adalah N₂[A₂₁ + B₂₁ρ(ν)]. (Svelto, 2010, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>A₂₁ adalah koefisien laju emisi spontan dalam s⁻¹; B₁₂ dan B₂₁ adalah koefisien Einstein untuk absorpsi dan emisi terstimulasi; ρ(ν) adalah rapat energi spektral radiasi pada frekuensi ν, dengan satuan SI J m⁻³ Hz⁻¹ menurut konvensi per satuan frekuensi; N₁ dan N₂ adalah jumlah atom pada tingkat bawah dan atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_abs = N₁B₁₂ρ(ν), R_sp = N₂A₂₁, dan R_st = N₂B₂₁ρ(ν). Langkah 1: tentukan populasi tingkat yang terlibat dan nilai koefisien. Langkah 2: kalikan populasi dengan laju per atom yang sesuai, lalu jumlahkan hanya proses yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika N₂ = 1,00 × 10⁶ atom dan A₂₁ = 2,00 × 10⁷ s⁻¹, laju emisi spontan adalah R_sp = N₂A₂₁ = 2,00 × 10¹³ foton s⁻¹. Jawaban: dalam 1,00 ns dipancarkan rata-rata 2,00 × 10⁴ foton spontan. Latihan: jika N₂ tetap sama dan laju emisi terstimulasi per atom 3,00 × 10⁶ s⁻¹, berapa R_st? (Jawaban: 3,00 × 10¹² foton s⁻¹.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada proses dan laju Einstein, tanpa membahas rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan selisih energi pada subbab A dan menjadi prasyarat pembahasan sifat medan emisi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut emisi spontan sebagai bergantung pada ρ(ν), sebab suku itu hanya mengalikan laju absorpsi dan emisi terstimulasi.</p>
  </details>
  <details>
  <summary><h3>C. Makna koherensi fasa, arah, dan polarisasi pada emisi terstimulasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan sifat foton terstimulasi relatif terhadap medan pemicu pada frekuensi transisi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kesamaan frekuensi dari kesamaan fasa dan menjelaskan hubungan arah serta polarisasi emisi dengan medan pemicu.</p>
  <h4>Poin bahasan</h4><p>Dalam gambaran medan klasik, emisi terstimulasi memperkuat komponen medan pada frekuensi dan modus yang cocok, termasuk arah rambat dan polarisasi medan tersebut. Kesamaan fasa relatif terhadap medan pemicu memungkinkan amplitudo medan bertambah koheren, tetapi tidak berarti semua emisi spontan dalam sampel otomatis sefasa. (Saleh &amp; Teich, 2019, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Koherensi fasa adalah keteraturan beda fasa; arah rambat dinyatakan oleh vektor gelombang k dalam m⁻¹; polarisasi menyatakan orientasi dan keadaan vektor medan listrik E dalam V m⁻¹; ν adalah frekuensi dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk medan pemicu E_p = E₀ cos(ωt − k·r + φ), ω = 2πν dan λ = 2π/|k|. Langkah 1: identifikasi ν, k, dan polarisasi E_p. Langkah 2: bandingkan komponen medan emisi pada ν, arah k, dan polarisasi yang sama untuk menentukan apakah komponen itu memperkuat medan pemicu.</p>
  <h4>Contoh &amp; latihan</h4><p>Medan pemicu dengan ν = 5,00 × 10¹⁴ Hz memiliki λ = c/ν = 5,99584916 × 10⁻⁷ m = 599,584916 nm. Jika emisi terstimulasi berada pada arah dan polarisasi medan pemicu serta sefasa dengannya, amplitudonya bertambah; medan berlawanan fasa dapat mengurangi amplitudo. Jawaban: kecocokan arah dan polarisasi saja tidak menjamin penguatan jika beda fasa berlawanan. Latihan: berapa λ untuk ν = 3,00 × 10¹⁴ Hz? (Jawaban: 9,99308193 × 10⁻⁷ m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas sifat emisi relatif terhadap medan pemicu, tanpa membahas rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menafsirkan emisi terstimulasi pada subbab B dan mendahului analisis populasi termal pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menganggap kesamaan frekuensi saja cukup untuk menjamin interferensi konstruktif tanpa memperhitungkan beda fasa.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi Boltzmann pada kesetimbangan termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung perbandingan populasi dua tingkat pada suhu tertentu dengan memasukkan degenerasi tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio populasi termal dua tingkat dari selisih energi, degenerasi, dan suhu yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada kesetimbangan termal, populasi tingkat i sebanding dengan gᵢ exp(−Eᵢ/kBT), dengan gᵢ sebagai degenerasi dan kB sebagai konstanta Boltzmann. Karena E₂ di atas E₁, rasio N₂/N₁ = (g₂/g₁) exp[−(E₂ − E₁)/(kBT)] lebih kecil daripada rasio degenerasinya. (Svelto, 2010, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Nᵢ adalah populasi tingkat i; gᵢ adalah degenerasi tingkat tanpa satuan; Eᵢ adalah energi dalam J; kB = 1,380649 × 10⁻²³ J K⁻¹; T adalah suhu termodinamik dalam K; ΔE = E₂ − E₁ dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>N₂/N₁ = (g₂/g₁) exp(−ΔE/kBT). Langkah 1: hitung x = ΔE/(kBT). Langkah 2: evaluasi exp(−x) dan kalikan dengan g₂/g₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ΔE = 1,986445857 × 10⁻¹⁹ J, T = 300 K, serta g₂ = g₁, diperoleh x = 47,99999999 dan N₂/N₁ ≈ 1,42516 × 10⁻²¹. Jawaban: populasi tingkat atas praktis jauh lebih kecil daripada populasi tingkat bawah. Latihan: untuk ΔE = kBT dan g₂ = g₁, berapa N₂/N₁? (Jawaban: e⁻¹ ≈ 0,367879.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada populasi termal dua tingkat, tanpa membahas rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan energi transisi dari subbab A dan menyiapkan alasan termodinamik pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menghilangkan faktor g₂/g₁ ketika kedua tingkat memiliki degenerasi yang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa kesetimbangan termal tidak mungkin menghasilkan laser</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa populasi kesetimbangan termal tidak menghasilkan inversi populasi pada transisi dua tingkat biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan tanda koefisien absorpsi bersih dari populasi dua tingkat dan menjelaskan mengapa kesetimbangan termal tidak memberi penguatan bersih.</p>
  <h4>Poin bahasan</h4><p>Untuk tingkat yang memiliki degenerasi sama, kesetimbangan termal memberi N₂/N₁ = exp(−ΔE/kBT) di bawah 1, sehingga absorpsi mengungguli emisi terstimulasi. Secara umum, koefisien penguatan bersih memerlukan N₂/g₂ di atas N₁/g₁, kondisi yang bertentangan dengan distribusi Boltzmann untuk ΔE positif pada suhu positif. (Svelto, 2010, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi populasi adalah keadaan N₂/g₂ di atas N₁/g₁; N₁ dan N₂ adalah populasi tingkat bawah dan atas; g₁ dan g₂ adalah degenerasinya; ΔE adalah selisih energi positif dalam J; kB adalah konstanta Boltzmann dalam J K⁻¹; T adalah suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio populasi termal adalah N₂/N₁ = (g₂/g₁)e^(−ΔE/kBT), sedangkan syarat inversi adalah N₂/g₂ di atas N₁/g₁. Langkah 1: hitung rasio Boltzmann. Langkah 2: bandingkan rasio itu dengan g₂/g₁ atau uji langsung syarat inversi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ΔE = 1,986445857 × 10⁻¹⁹ J, T = 300 K, dan g₁ = g₂, rasio N₂/N₁ ≈ 1,42516 × 10⁻²¹ di bawah 1. Jawaban: tidak ada inversi, sehingga absorpsi bersih mendominasi emisi terstimulasi. Latihan: jika g₁ = g₂ dan T di atas 0, dapatkah rasio Boltzmann melebihi 1 untuk ΔE di atas 0? (Jawaban: tidak.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan batas termal pada penguatan, tanpa membahas metode pemompaan atau rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan hasil distribusi Boltzmann pada subbab D dan diikuti pembagian cakupan pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyimpulkan inversi dari N₂ di atas N₁ tanpa membandingkan populasi per keadaan degenerasi.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 26 terhadap Buku 25 dan Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas editorial: Buku 26 berfokus pada emisi terstimulasi dan dasar osilasi laser, dengan prasyarat dan kelanjutan yang dibagi ke dua buku terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan topik yang dipelajari dalam Buku 26 dan membedakannya dari topik prasyarat Buku 25 serta aplikasi spesifik Buku 27.</p>
  <h4>Poin bahasan</h4><p>Buku 26 membahas mekanisme emisi terstimulasi, syarat penguatan, dan prinsip osilasi laser pada tingkat umum; konsep gelombang dan kuantum yang diperlukan diperlakukan sebagai prasyarat dari Buku 25. Buku 27 menjadi cakupan lanjutan untuk rincian laser HeNe, CO2, dan Nd:YAG, yang tidak dikembangkan sebagai studi konstruksi di sini. (Silfvast, 2004, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 25 adalah cakupan prasyarat konsep yang dirujuk; Buku 26 adalah cakupan emisi terstimulasi dan dasar osilasi laser; Buku 27 adalah cakupan rincian laser HeNe, CO2, dan Nd:YAG; osilasi laser adalah pembangkitan medan optik berulang melalui penguatan dan umpan balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemisahan cakupan dinyatakan sebagai prasyarat (Buku 25) → mekanisme dan prinsip umum (Buku 26) → rincian jenis laser (Buku 27). Langkah 1: klasifikasikan topik menurut apakah ia prasyarat, prinsip umum, atau rincian jenis. Langkah 2: tempatkan hanya prinsip umum emisi dan osilasi dalam Buku 26.</p>
  <h4>Contoh &amp; latihan</h4><p>Klasifikasikan topik “syarat penguatan pada transisi dua tingkat” sebagai prinsip umum Buku 26, sedangkan rincian konstruksi laser Nd:YAG termasuk Buku 27. Jawaban: topik pertama masuk Buku 26 dan topik kedua dikecualikan ke Buku 27. Latihan: ke buku mana prasyarat konsep gelombang dirujuk? (Jawaban: Buku 25.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan batas Buku 26 dan tidak membahas rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Sebagai subbab penutup, bagian ini merangkum kaitan subbab A sampai E dan tidak memiliki subbab sesudahnya dalam Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan editorial yang perlu dihindari ialah mengembangkan uraian konstruksi HeNe, CO2, atau Nd:YAG dalam Buku 26 sehingga mengulang cakupan Buku 27.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Koefisien Einstein A dan B serta Lebar Garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada hubungan koefisien Einstein dan kepadatan mode serta mekanisme dan representasi lebar garis spektral, tanpa mengembangkan rancangan resonator atau laser tertentu.</p>
  <details>
  <summary><h3>A. Hubungan rasio Einstein A21/B21 dan kepadatan mode optik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan rasio koefisien transisi spontan dan terstimulasi dengan energi foton serta jumlah mode elektromagnetik per volume dan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio A21/B21 dari frekuensi transisi dan menafsirkan satuannya berdasarkan definisi rapat energi spektral.</p>
  <h4>Poin bahasan</h4><p>Untuk rapat energi spektral per frekuensi, hubungan Einstein adalah A21/B21 = 8πhν³/c³ = hνρm(ν), dengan ρm(ν) = 8πν²/c³ sebagai kepadatan mode dalam ruang bebas yang mencakup dua polarisasi. Pada ν = 4,99654 × 10¹⁴ Hz, rasio tersebut bernilai sekitar 7,70 × 10⁻¹⁴ J m⁻³ Hz⁻¹, sesuai satuan rapat energi spektral (Saleh &amp; Teich, 2019, Ch. 17).</p>
  <h4>Definisi &amp; notasi</h4><p>A21 adalah laju transisi spontan dari tingkat 2 ke 1, satuan s⁻¹; B21 adalah koefisien emisi terstimulasi, dengan satuan bergantung pada definisi rapat energi; h = 6,62607015 × 10⁻³⁴ J s; ν adalah frekuensi, Hz; c = 299792458 m s⁻¹; ρm adalah kepadatan mode per volume per frekuensi, m⁻³ Hz⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>A21/B21 = 8πhν³/c³ = hνρm(ν), dengan ρm(ν) = 8πν²/c³. Langkah 1: hitung ν = c/λ; langkah 2: substitusikan ν ke 8πhν³/c³ untuk memperoleh rasio.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 600 nm, ν = 299792458/(600 × 10⁻⁹) = 4,99654097 × 10¹⁴ Hz dan A21/B21 = 8π(6,62607015 × 10⁻³⁴)(4,99654097 × 10¹⁴)³/(299792458)³ = 7,70 × 10⁻¹⁴ J m⁻³ Hz⁻¹. Jawaban: 7,70 × 10⁻¹⁴ J m⁻³ Hz⁻¹. Latihan: hitung ν untuk λ = 500 nm. (Jawaban: 5,99584916 × 10¹⁴ Hz.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang hubungan waktu hidup radiatif dengan lebar garis alami.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menghilangkan faktor 8π atau memakai kepadatan mode satu polarisasi ketika rumus yang digunakan mencakup dua polarisasi.</p>
  </details>
  <details>
  <summary><h3>B. Waktu hidup radiatif spontan τsp dan lebar garis alami</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan hubungan antara laju peluruhan spontan total tingkat atas, waktu hidup radiatif, dan lebar garis alami pada kondisi terbatas oleh waktu hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu hidup dari beberapa kanal peluruhan spontan dan memperoleh lebar alami dalam hertz.</p>
  <h4>Poin bahasan</h4><p>Jika tingkat atas meluruh spontan melalui beberapa kanal, maka τsp = 1/Σi A2i; untuk transisi dengan tingkat bawah yang stabil dan tanpa pelebaran tambahan, lebar penuh setengah maksimum alami adalah Δνnat = 1/(2πτsp). Rumus lebar tersebut mengasumsikan pelebaran dibatasi oleh waktu hidup populasi tingkat atas, sehingga faktor 2π tidak boleh dihilangkan (Svelto, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>τsp adalah waktu hidup radiatif spontan, s; A2i adalah koefisien Einstein untuk peluruhan dari tingkat 2 ke tingkat i, s⁻¹; Δνnat adalah lebar penuh setengah maksimum alami, Hz; π adalah konstanta pi.</p>
  <h4>Rumus &amp; prosedur</h4><p>τsp = 1/Σi A2i dan Δνnat = 1/(2πτsp). Langkah 1: jumlahkan semua laju peluruhan spontan untuk memperoleh 1/τsp; langkah 2: gunakan τsp pada rumus Δνnat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu kanal dengan A21 = 1,00 × 10⁸ s⁻¹, τsp = 1/A21 = 1,00 × 10⁻⁸ s = 10,0 ns dan Δνnat = 1/[2π(1,00 × 10⁻⁸)] = 1,59155 × 10⁷ Hz = 15,9155 MHz. Jawaban: τsp = 10,0 ns dan Δνnat = 15,9155 MHz. Latihan: tentukan lebar alami jika τsp = 20,0 ns. (Jawaban: 7,95775 MHz.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan menyiapkan definisi waktu hidup yang digunakan pada pelebaran homogen di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai 1/τsp sebagai lebar penuh alami, padahal untuk asumsi pada subbab ini lebar penuh adalah 1/(2πτsp).</p>
  </details>
  <details>
  <summary><h3>C. Pelebaran homogen (Lorentzian): tumbukan dan waktu hidup</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penjumlahan laju dekoherensi akibat waktu hidup dan tumbukan yang menghasilkan profil Lorentzian homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung lebar penuh Lorentzian dari laju peluruhan populasi dan laju dekoherensi tumbukan.</p>
  <h4>Poin bahasan</h4><p>Untuk dekoherensi eksponensial, laju dekoherensi total memenuhi 1/T2 = 1/(2τsp) + γφ, dengan γφ laju dekoherensi tambahan akibat tumbukan. Profil Lorentzian hasilnya memiliki lebar penuh ΔνL = 1/(πT2), sehingga kontribusi tumbukan harus dimasukkan sebagai laju sebelum lebar dihitung (Svelto, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>T2 adalah waktu dekoherensi, s; τsp adalah waktu hidup radiatif spontan, s; γφ adalah laju dekoherensi tumbukan, s⁻¹; ΔνL adalah lebar penuh setengah maksimum Lorentzian, Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1/T2 = 1/(2τsp) + γφ dan ΔνL = 1/(πT2). Langkah 1: jumlahkan 1/(2τsp) dan γφ untuk memperoleh 1/T2; langkah 2: bagi hasil tersebut dengan π untuk memperoleh ΔνL.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τsp = 10,0 ns dan γφ = 2,00 × 10⁷ s⁻¹, 1/T2 = 1/[2(10,0 × 10⁻⁹)] + 2,00 × 10⁷ = 7,00 × 10⁷ s⁻¹, sehingga ΔνL = (7,00 × 10⁷)/π = 2,22817 × 10⁷ Hz = 22,2817 MHz. Jawaban: ΔνL = 22,2817 MHz. Latihan: tentukan ΔνL jika 1/T2 = 1,00 × 10⁸ s⁻¹. (Jawaban: 31,8310 MHz.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B dan membedakan pelebaran homogen dari pelebaran Doppler tak homogen pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menambahkan γφ langsung ke lebar dalam hertz, bukan ke laju dekoherensi 1/T2 dalam s⁻¹.</p>
  </details>
  <details>
  <summary><h3>D. Pelebaran tak homogen (Gaussian): efek Doppler termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan distribusi kecepatan termal atom atau molekul dengan distribusi frekuensi Doppler Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung lebar Doppler penuh setengah maksimum dari suhu, massa partikel, dan frekuensi transisi.</p>
  <h4>Poin bahasan</h4><p>Untuk gas bersuhu T dengan distribusi kecepatan Maxwell-Boltzmann, lebar Doppler penuh setengah maksimum dalam frekuensi adalah ΔνD = (ν0/c)√(8kBT ln 2/m). Pelebaran ini tak homogen karena partikel dengan komponen kecepatan berbeda mengalami pergeseran Doppler berbeda (Silfvast, 2004, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔνD adalah lebar Doppler penuh setengah maksimum, Hz; ν0 adalah frekuensi pusat transisi, Hz; kB = 1,380649 × 10⁻²³ J K⁻¹; T adalah suhu, K; m adalah massa partikel, kg; c adalah laju cahaya, m s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔνD = (ν0/c)√(8kBT ln 2/m), dengan ν0 = c/λ0. Langkah 1: hitung ν0 dari panjang gelombang pusat; langkah 2: substitusikan ν0, T, dan m ke rumus lebar Doppler.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk atom hidrogen bermassa 1,6735575 × 10⁻²⁷ kg pada T = 300 K dan λ0 = 500 nm, ν0 = 5,99584916 × 10¹⁴ Hz dan ΔνD = (ν0/c)√[8(1,380649 × 10⁻²³)(300)ln 2/(1,6735575 × 10⁻²⁷)] ≈ 7,41 × 10⁹ Hz. Jawaban: ΔνD ≈ 7,41 GHz. Latihan: nyatakan frekuensi pusat untuk λ0 = 600 nm. (Jawaban: 4,99654097 × 10¹⁴ Hz.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C dan menyediakan komponen Gaussian untuk profil gabungan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menggunakan lebar Doppler standar deviasi √(kBT/m) sebagai lebar penuh setengah maksimum tanpa faktor √(8 ln 2).</p>
  </details>
  <details>
  <summary><h3>E. Faktor bentuk garis g(ν) dan profil Voigt</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan normalisasi faktor bentuk garis dan menggabungkan kontribusi Gaussian Doppler serta Lorentzian melalui konvolusi Voigt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan profil Voigt sebagai konvolusi ternormalisasi dan memperkirakan lebar penuhnya dari dua lebar komponen.</p>
  <h4>Poin bahasan</h4><p>Faktor bentuk garis ternormalisasi memenuhi ∫g(ν)dν = 1 dan berdimensi Hz⁻¹; profil Voigt adalah konvolusi profil Gaussian dan Lorentzian, bukan penjumlahan kedua profil. Untuk lebar penuh Gaussian ΔνG dan Lorentzian ΔνL, pendekatan lebar Voigt adalah ΔνV ≈ 0,5346ΔνL + √(0,2166ΔνL² + ΔνG²) (Saleh &amp; Teich, 2019, Ch. 17).</p>
  <h4>Definisi &amp; notasi</h4><p>g(ν) adalah faktor bentuk garis ternormalisasi, Hz⁻¹; ν adalah frekuensi, Hz; ΔνG adalah lebar penuh Gaussian, Hz; ΔνL adalah lebar penuh Lorentzian, Hz; ΔνV adalah pendekatan lebar penuh Voigt, Hz; konvolusi menyatakan integral tumpang tindih dua fungsi terhadap frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>gV(ν) = ∫gG(ν′)gL(ν − ν′)dν′, dengan ∫gV(ν)dν = 1; ΔνV ≈ 0,5346ΔνL + √(0,2166ΔνL² + ΔνG²). Langkah 1: pastikan kedua lebar komponen memakai satuan frekuensi yang sama; langkah 2: substitusikan ΔνG dan ΔνL ke pendekatan lebar Voigt.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ΔνG = 1,000 GHz dan ΔνL = 0,100 GHz, ΔνV ≈ 0,5346(0,100) + √[0,2166(0,100)² + (1,000)²] GHz = 0,05346 + √1,002166 GHz ≈ 1,05454 GHz. Jawaban: ΔνV ≈ 1,05454 GHz. Latihan: hitung pendekatan lebar Voigt jika ΔνG = 2,00 GHz dan ΔνL = 0. (Jawaban: 2,00 GHz.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab D dan merangkum gabungan bentuk garis Lorentzian pada subbab C dengan pelebaran Gaussian pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menjumlahkan lebar Gaussian dan Lorentzian secara langsung lalu menyebut hasilnya lebar Voigt.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Syarat Inversi Populasi dan Sistem Tiga/Empat Tingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada definisi inversi, batas sistem dua tingkat, dan model laju ideal untuk ambang serta pemeliharaan inversi pada sistem tiga dan empat tingkat, tanpa membahas rancangan resonator atau jenis laser tertentu.</p>
  <details>
  <summary><h3>A. Definisi Inversi Populasi ΔN = N₂ − (g₂/g₁)N₁</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan inversi sebagai selisih populasi tingkat atas dan populasi tingkat bawah yang telah dikoreksi terhadap degenerasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ΔN dari populasi dan degenerasi kedua tingkat, lalu menentukan apakah medium mengalami inversi.</p>
  <h4>Poin bahasan</h4><p>Untuk transisi antara tingkat 1 dan 2, ΔN positif berarti populasi per keadaan degenerat pada tingkat atas melebihi populasi per keadaan pada tingkat bawah. Jika g₁ = g₂, kriteria itu menyederhana menjadi N₂ di atas N₁ (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>N₁ dan N₂ adalah rapat populasi tingkat 1 dan 2 dalam m⁻³; g₁ dan g₂ adalah degenerasi tingkat yang tak berdimensi; ΔN adalah rapat inversi dalam m⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔN = N₂ − (g₂/g₁)N₁. Langkah 1: hitung rasio g₂/g₁ dan kalikan dengan N₁. Langkah 2: kurangkan hasilnya dari N₂; ΔN di atas 0 menandakan inversi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil N₂ = 3,0 × 10²⁰ m⁻³, N₁ = 4,0 × 10²⁰ m⁻³, g₂ = 3, dan g₁ = 2. ΔN = 3,0 × 10²⁰ − (3/2)(4,0 × 10²⁰) = −3,0 × 10²⁰ m⁻³, jadi tidak ada inversi. Latihan: jika N₂ = 8,0 × 10²⁰ m⁻³ dengan nilai lain tetap, hitung ΔN. (Jawaban: 2,0 × 10²⁰ m⁻³, terjadi inversi.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup kriteria populasi untuk satu transisi dan tidak membahas rincian konstruksi laser tertentu yang dibahas dalam Buku 27 HeNe/CO₂/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B yang menerapkan kriteria inversi pada sistem dua tingkat.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor g₂/g₁ menghasilkan kriteria keliru ketika degenerasi kedua tingkat berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Sistem Dua Tingkat Mentok pada N₂ = N₁ (Optik)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa pemompaan optik resonan pada sistem dua tingkat ideal menyamakan populasi per keadaan degenerat, bukan menghasilkan inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan batas keadaan tunak sistem dua tingkat dan membedakan kesetaraan populasi dari inversi untuk degenerasi yang tidak sama.</p>
  <h4>Poin bahasan</h4><p>Pada pemompaan optik resonan dua arah, laju absorpsi dan emisi terstimulasi seimbang pada keadaan tunak sehingga N₂/g₂ = N₁/g₁. Karena itu ΔN = 0, sedangkan N₂ = N₁ hanya berlaku jika g₂ = g₁ (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>N₁ dan N₂ adalah rapat populasi dalam m⁻³; g₁ dan g₂ adalah degenerasi; keadaan tunak berarti populasi tidak berubah terhadap waktu; pemompaan resonan menghubungkan langsung kedua tingkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada keadaan tunak ideal, N₂/g₂ = N₁/g₁, sehingga N₂ = (g₂/g₁)N₁ dan ΔN = 0. Langkah 1: gunakan kesetaraan populasi per keadaan untuk memperoleh N₂. Langkah 2: substitusikan N₂ ke rumus ΔN untuk memeriksa bahwa hasilnya nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N₁ = 6,0 × 10²⁰ m⁻³, g₁ = 2, dan g₂ = 4, keadaan tunak batas memberi N₂ = (4/2)(6,0 × 10²⁰) = 1,2 × 10²¹ m⁻³. ΔN = 1,2 × 10²¹ − 2(6,0 × 10²⁰) = 0 m⁻³, jadi N₂ lebih besar daripada N₁ tetapi tidak ada inversi. Latihan: untuk g₁ = g₂ dan N₁ = 5,0 × 10²⁰ m⁻³, tentukan N₂ pada batas. (Jawaban: 5,0 × 10²⁰ m⁻³.)</p>
  <h4>Batas Cakupan</h4><p>Model dibatasi pada transisi dua tingkat ideal dengan pemompaan optik resonan dan tidak membahas skema tingkat tambahan atau rincian laser tertentu dalam Buku 27 HeNe/CO₂/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti definisi pada subbab A dan menyiapkan perbandingan dengan sistem tiga tingkat pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan N₂ tidak mungkin melampaui N₁ untuk semua degenerasi mencampuradukkan populasi total dengan populasi per keadaan degenerat.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Tiga Tingkat dan Tingginya Daya Ambang Pemompaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan ambang inversi sistem tiga tingkat dengan kebutuhan memindahkan lebih dari separuh populasi total dari tingkat dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan syarat ambang Rτ di atas 1 dari model laju ideal dan menghitung populasi tingkat atas pada ambang.</p>
  <h4>Poin bahasan</h4><p>Dalam model tiga tingkat ideal dengan degenerasi sama, tingkat bawah laser adalah tingkat dasar, sehingga inversi mulai muncul hanya ketika N₂ di atas N₁. Pada ambang N₂ = N₁ = N/2, sehingga pemompaan harus mengisi sedikitnya separuh populasi total ke tingkat atas laser (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>N = N₁ + N₂ adalah rapat populasi total dalam m⁻³; R adalah laju pemompaan efektif per atom tingkat dasar dalam s⁻¹; τ adalah umur tingkat atas dalam s; model menganggap peluruhan tingkat atas berorde satu dan tidak memasukkan rugi rongga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada keadaan tunak model dua tingkat terpompa, N₂ = RτN₁ dan N = N₁ + N₂, sehingga N₂/N = Rτ/(1 + Rτ); ambang N₂ = N/2 memberi Rτ = 1. Langkah 1: hitung Rτ. Langkah 2: gunakan N₂/N = Rτ/(1 + Rτ) dan bandingkan dengan 1/2 untuk menentukan apakah ambang terlampaui.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τ = 2,0 ms dan R = 500 s⁻¹, Rτ = (500)(0,0020) = 1, sehingga N₂/N = 1/(1 + 1) = 0,500, tepat pada ambang ideal. Latihan: jika R = 750 s⁻¹ dengan τ tetap, tentukan N₂/N. (Jawaban: 1,5/(1 + 1,5) = 0,600.)</p>
  <h4>Batas Cakupan</h4><p>Analisis memakai model laju ideal tiga tingkat dan tidak memasukkan rugi resonator, efisiensi transfer pompa, atau konstruksi laser tertentu yang dibahas dalam Buku 27 HeNe/CO₂/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti batas dua tingkat pada subbab B dan menjadi pembanding bagi sistem empat tingkat pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ambang tiga tingkat terjadi saat N₂ baru melebihi nol mengabaikan bahwa tingkat bawah laser tetap dihuni oleh sebagian populasi tingkat dasar.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Empat Tingkat dan Efisiensi Ambang Rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa pengosongan cepat tingkat bawah laser membuat inversi lebih mudah dicapai daripada pada sistem tiga tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menunjukkan bagaimana populasi kecil di tingkat bawah laser mengurangi kebutuhan populasi tingkat atas untuk memenuhi ambang.</p>
  <h4>Poin bahasan</h4><p>Pada sistem empat tingkat, tingkat bawah laser berada di atas tingkat dasar dan diasumsikan cepat dikosongkan, sehingga N₁ laser dapat tetap kecil. Dengan demikian syarat ΔN di atas 0 lebih mudah dipenuhi daripada sistem tiga tingkat, meskipun ambang nyata tetap ditentukan oleh rugi dan penguatan medium (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Nᵤ dan Nₗ adalah rapat populasi tingkat atas dan bawah laser dalam m⁻³; gᵤ dan gₗ adalah degenerasinya; ΔN = Nᵤ − (gᵤ/gₗ)Nₗ; ΔN_th adalah inversi ambang dalam m⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inversi ambang memenuhi Nᵤ di atas (gᵤ/gₗ)Nₗ; pada ambang penguatan, ΔN = ΔN_th, dengan ΔN_th ditetapkan oleh rugi sistem. Langkah 1: hitung kontribusi bawah (gᵤ/gₗ)Nₗ. Langkah 2: tambahkan ΔN_th untuk memperoleh Nᵤ ambang, yaitu Nᵤ = (gᵤ/gₗ)Nₗ + ΔN_th.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gᵤ = gₗ, Nₗ = 1,0 × 10¹⁶ m⁻³, dan ΔN_th = 4,0 × 10¹⁶ m⁻³, maka Nᵤ ambang = 1,0 × 10¹⁶ + 4,0 × 10¹⁶ = 5,0 × 10¹⁶ m⁻³. Latihan: jika Nₗ diturunkan menjadi 2,0 × 10¹⁵ m⁻³ dengan parameter lain tetap, hitung Nᵤ ambang. (Jawaban: 4,2 × 10¹⁶ m⁻³.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membandingkan populasi dan ambang secara umum tanpa membahas rincian konstruksi laser tertentu yang dibahas dalam Buku 27 HeNe/CO₂/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membandingkan ambang dengan sistem tiga tingkat pada subbab C dan menjadi dasar pembahasan laju pemompaan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa sistem empat tingkat tidak memiliki ambang nyata mengabaikan kebutuhan mengatasi rugi resonator dan mencapai ΔN_th.</p>
  </details>
  <details>
  <summary><h3>E. Laju Pemompaan Kritis untuk Mempertahankan Inversi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan laju pemompaan keadaan tunak yang diperlukan untuk mempertahankan fraksi populasi tingkat atas tertentu dalam model ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung R kritis dari fraksi populasi sasaran dan umur tingkat atas, serta menafsirkan hasilnya sebagai syarat keadaan tunak model.</p>
  <h4>Poin bahasan</h4><p>Untuk model efektif dengan N₂ = RτN₁ dan N = N₁ + N₂, fraksi tingkat atas x = N₂/N memenuhi x = Rτ/(1 + Rτ). Laju minimum untuk mencapai fraksi sasaran x adalah R = x/[(1 − x)τ], dengan 0 di bawah x di bawah 1 (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah laju pemompaan efektif per atom tingkat bawah dalam s⁻¹; τ adalah umur tingkat atas dalam s; x adalah fraksi populasi tingkat atas yang tak berdimensi; R kritis adalah laju yang menghasilkan x sasaran pada keadaan tunak model.</p>
  <h4>Rumus &amp; prosedur</h4><p>x = Rτ/(1 + Rτ), sehingga R_kritis = x/[(1 − x)τ]. Langkah 1: tentukan x sasaran dari syarat inversi atau ambang yang digunakan. Langkah 2: substitusikan x dan τ untuk memperoleh R_kritis dalam s⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mempertahankan x = 0,60 dengan τ = 2,0 ms, R_kritis = 0,60/[(1 − 0,60)(0,0020 s)] = 0,60/0,0008 s = 750 s⁻¹. Latihan: tentukan R_kritis untuk x = 0,75 dan τ = 1,0 ms. (Jawaban: 0,75/[0,25(0,0010 s)] = 3,0 × 10³ s⁻¹.)</p>
  <h4>Batas Cakupan</h4><p>Rumus berlaku untuk model laju efektif ideal dan tidak menentukan daya pompa optik tanpa data penyerapan, volume, rugi, serta efisiensi; rincian konstruksi laser tertentu dalam Buku 27 HeNe/CO₂/Nd:YAG tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyimpulkan bab dengan menerapkan model laju yang diperkenalkan pada subbab C dan membandingkan kebutuhan ambang yang dijelaskan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Rτ di atas 1 sebagai syarat universal untuk semua laser mengabaikan bahwa syarat tersebut berasal dari model tiga tingkat ideal, sedangkan ambang empat tingkat bergantung pada populasi bawah dan rugi sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penguatan Optik (Optical Gain) dan Saturasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada penguatan intensitas oleh emisi terstimulasi dalam medium aktif dan perubahan penguatan saat intensitas sinyal meningkat, tanpa membahas resonator atau rancangan laser tertentu.</p>
  <details>
  <summary><h3>A. Penampang lintang emisi terstimulasi σ(ν)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penampang lintang sebagai ukuran peluang emisi terstimulasi per satuan fluks foton pada frekuensi ν.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju emisi terstimulasi per atom dari penampang lintang dan intensitas sinyal yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk medan monokromatik, laju emisi terstimulasi per atom adalah R_st(ν)=σ(ν)I/(hν), dengan σ bergantung pada frekuensi dan satuan m². Untuk garis transisi yang sama, σ(ν) memetakan profil spektral transisi ke peluang interaksi pada frekuensi tersebut (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>σ(ν) ialah penampang lintang emisi terstimulasi dalam m²; ν frekuensi dalam Hz; I intensitas dalam W·m⁻²; h konstanta Planck dalam J·s; R_st laju transisi per atom dalam s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_st(ν)=σ(ν)I/(hν). Langkah 1: hitung energi foton E=hν. Langkah 2: hitung R_st=σI/E.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ν=5,00×10¹⁴ Hz, σ=3,00×10⁻²⁰ m², dan I=1,00×10⁶ W·m⁻², E=(6,62607015×10⁻³⁴)(5,00×10¹⁴)=3,313035075×10⁻¹⁹ J dan R_st=(3,00×10⁻²⁰)(1,00×10⁶)/(3,313035075×10⁻¹⁹)=9,054×10⁴ s⁻¹. Latihan: hitung R_st jika intensitas menjadi 2,00×10⁶ W·m⁻² pada frekuensi dan penampang lintang yang sama (Jawaban: 1,811×10⁵ s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada makna dan penggunaan σ(ν), tanpa menguraikan struktur tingkat energi atom atau rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang koefisien penguatan sinyal kecil.</p>
  <h4>Kesalahan umum</h4><p>Menganggap σ(ν) sebagai besaran tanpa ketergantungan frekuensi dapat menghasilkan estimasi penguatan yang keliru di luar pusat garis transisi.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien penguatan sinyal kecil γ₀(ν)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan penampang lintang emisi terstimulasi dengan selisih populasi tingkat atas dan bawah saat intensitas sinyal cukup kecil sehingga belum menjenuhkan medium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung γ₀(ν) dari selisih populasi dan σ(ν), serta menentukan apakah medium menguatkan atau menyerap sinyal.</p>
  <h4>Poin bahasan</h4><p>Untuk sistem dua tingkat dengan degenerasi yang diabaikan, koefisien penguatan intensitas sinyal kecil adalah γ₀(ν)=σ(ν)ΔN, dengan ΔN=N₂−N₁ dalam m⁻³. Nilai positif menunjukkan penguatan, sedangkan nilai negatif menunjukkan absorpsi bersih (Svelto, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>γ₀(ν) ialah koefisien penguatan intensitas sinyal kecil dalam m⁻¹; N₂ dan N₁ adalah kerapatan populasi tingkat atas dan bawah dalam m⁻³; ΔN=N₂−N₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>γ₀(ν)=σ(ν)(N₂−N₁). Langkah 1: hitung ΔN=N₂−N₁. Langkah 2: kalikan ΔN dengan σ(ν) untuk memperoleh γ₀ dalam m⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika σ=3,00×10⁻²⁰ m², N₂=3,00×10²² m⁻³, dan N₁=1,00×10²² m⁻³, maka ΔN=2,00×10²² m⁻³ dan γ₀=(3,00×10⁻²⁰)(2,00×10²²)=600 m⁻¹, sehingga medium memberi penguatan. Latihan: tentukan γ₀ jika N₂=0,80×10²² m⁻³ dan N₁=1,00×10²² m⁻³ dengan σ yang sama (Jawaban: −60 m⁻¹, berarti absorpsi).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada penguatan sinyal kecil dan tanda koefisiennya, tanpa membahas persamaan laju lengkap atau rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan σ(ν) dari subbab A dan menjadi masukan untuk penguatan satu lintasan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan N₂−N₁ menjadi N₁−N₂ membalik tanda γ₀ dan membuat penguatan terbaca sebagai absorpsi.</p>
  </details>
  <details>
  <summary><h3>C. Penguatan satu lintasan (single-pass gain) medium sepanjang L</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perubahan intensitas setelah sinyal melewati medium aktif sepanjang L dengan koefisien penguatan yang konstan dan belum jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio intensitas keluaran terhadap masukan dan intensitas keluaran untuk satu lintasan medium.</p>
  <h4>Poin bahasan</h4><p>Jika γ₀ konstan dan absorpsi lain diabaikan, persamaan rambat dI/dz=γ₀I menghasilkan rasio penguatan intensitas G=I_out/I_in=exp(γ₀L). G adalah rasio tanpa satuan untuk satu lintasan, bukan penguatan daya keluaran osilator yang memasukkan rugi resonator (Svelto, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang medium dalam m; I_in dan I_out adalah intensitas masukan dan keluaran dalam W·m⁻²; G adalah rasio penguatan intensitas tanpa satuan; γ₀ dalam m⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>G=exp(γ₀L), I_out=I_inG. Langkah 1: hitung hasil kali tak berdimensi γ₀L. Langkah 2: hitung G=exp(γ₀L), lalu kalikan dengan I_in untuk memperoleh I_out.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk γ₀=600 m⁻¹, L=0,0100 m, dan I_in=2,00 W·m⁻², γ₀L=6,00, G=exp(6)=403,428793, dan I_out=2,00×403,428793=806,857586 W·m⁻². Latihan: hitung G untuk γ₀=300 m⁻¹ dan L=0,0100 m (Jawaban: exp(3)=20,085537).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada rambatan satu lintasan dengan koefisien konstan dan tanpa rugi tambahan, tanpa membahas resonator atau rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai γ₀ dari subbab B dan menjadi acuan untuk memahami penurunan gain pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan γ₀L sebagai rasio penguatan, bukan sebagai eksponen G=exp(γ₀L), meremehkan hasil penguatan secara signifikan.</p>
  </details>
  <details>
  <summary><h3>D. Intensitas saturasi I_sat dan penurunan gain pada daya tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan intensitas karakteristik saat penguatan mulai menurun akibat pengosongan populasi tingkat atas oleh sinyal yang kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung intensitas saturasi pada model dua tingkat dan menentukan koefisien penguatan pada intensitas sinyal tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk model dua tingkat homogen dalam keadaan tunak, definisi yang digunakan di sini adalah I_sat=hν/(στ), dengan τ waktu relaksasi populasi tingkat atas. Dengan definisi tersebut, γ(I)=γ₀/(1+I/I_sat), sehingga pada I=I_sat penguatan lokal menjadi setengah dari nilai sinyal kecil (Svelto, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>I_sat ialah intensitas saturasi dalam W·m⁻²; τ ialah waktu relaksasi dalam s; γ(I) ialah koefisien penguatan pada intensitas I dalam m⁻¹; rumus berlaku untuk model dan definisi saturasi yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_sat=hν/(στ), γ(I)=γ₀/[1+I/I_sat]. Langkah 1: hitung I_sat dari hν, σ, dan τ dalam satuan SI. Langkah 2: substitusikan I/I_sat ke persamaan γ(I).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ν=5,00×10¹⁴ Hz, σ=3,00×10⁻²⁰ m², dan τ=1,00×10⁻⁸ s, I_sat=(6,62607015×10⁻³⁴×5,00×10¹⁴)/(3,00×10⁻²⁰×1,00×10⁻⁸)=1,104345025×10⁹ W·m⁻². Jika γ₀=600 m⁻¹ dan I=I_sat, maka γ=600/(1+1)=300 m⁻¹. Latihan: tentukan γ jika I=3I_sat dan γ₀=600 m⁻¹ (Jawaban: 150 m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada model saturasi dua tingkat homogen dalam keadaan tunak, tanpa membahas dinamika transien atau rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengembangkan penguatan satu lintasan pada subbab C dan menyiapkan perbandingan mekanisme saturasi pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan γ=γ₀/(1+I/I_sat) tanpa menyatakan asumsi model dua tingkat dan definisi I_sat dapat mencampurkan konvensi yang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan gain saturation homogen (gain clamping) vs tak homogen (hole burning)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan respons saturasi pada medium yang seluruh kelas atomnya berbagi pelebaran homogen dengan medium yang memiliki kelas frekuensi berbeda akibat pelebaran tak homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan apakah saturasi menurunkan penguatan seluruh garis atau terutama mengosongkan penguatan pada rentang frekuensi yang berinteraksi dengan sinyal.</p>
  <h4>Poin bahasan</h4><p>Pada pelebaran homogen, sinyal pada frekuensi tertentu menjenuhkan seluruh ensemble yang berkontribusi pada garis, sehingga penguatan efektif dapat terjepit saat osilasi menetap, yang disebut gain clamping. Pada pelebaran tak homogen, sinyal terutama menjenuhkan kelas atom yang resonan dengannya dan membentuk penurunan lokal spektrum penguatan yang disebut spectral hole burning (Svelto, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Gain saturation ialah penurunan penguatan akibat intensitas sinyal; gain clamping ialah pembatasan penguatan efektif oleh osilasi yang menetap; hole burning ialah penurunan lokal penguatan terhadap frekuensi; pelebaran homogen memengaruhi semua atom secara serupa, sedangkan pelebaran tak homogen membedakan kelas atom menurut frekuensi resonansinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ilustrasi ideal, γ_hom(ν,I)=γ₀(ν)/[1+I/I_sat] dan, pada model kelas frekuensi tak homogen, γ_inhom(ν,I)=γ₀(ν)/[1+I_ν/I_sat]. Langkah 1: tentukan apakah intensitas menjenuhkan seluruh ensemble atau hanya kelas resonan. Langkah 2: gunakan intensitas total untuk model homogen atau intensitas yang berinteraksi dengan kelas frekuensi ν untuk model tak homogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil γ₀=600 m⁻¹ dan I=I_sat. Dalam model homogen, γ_hom=600/2=300 m⁻¹ untuk ensemble yang berkontribusi; dalam model tak homogen, jika hanya kelas resonan menerima I_sat dan kelas lain tidak tersaturasi, penguatan kelas resonan menjadi 300 m⁻¹ sedangkan kelas tak tersaturasi tetap 600 m⁻¹. Latihan: jika kelas resonan menerima 3I_sat, berapa penguatan kelas itu pada model ilustratif tersebut (Jawaban: 150 m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada perbedaan mekanisme saturasi dan spektrum penguatan, tanpa membahas mode atau rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 4 dengan membandingkan saturasi yang diperkenalkan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hole burning pada medium tak homogen menurunkan penguatan semua kelas frekuensi secara sama menghapus perbedaan utama antara saturasi homogen dan tak homogen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rongga Resonator Optik Fabry-Perot</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada resonator Fabry-Perot linear, mode longitudinal, rugi dan parameter resonansi, serta kecocokan spektrum resonator dengan spektrum gain.</p>
  <details>
  <summary><h3>A. Syarat gelombang berdiri dan frekuensi mode longitudinal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan syarat fase untuk pengulangan gelombang setelah satu lintasan pulang-pergi di antara dua cermin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi mode longitudinal dari panjang rongga dan indeks bias medium.</p>
  <h4>Poin bahasan</h4><p>Resonansi terjadi ketika fase pulang-pergi memenuhi 2βL = 2πq, sehingga panjang rongga memuat bilangan bulat setengah panjang gelombang dalam medium. Untuk indeks bias fase n yang dianggap konstan, frekuensi mode ke-q ialah νq = qc/(2nL), dengan q bilangan bulat positif. (Svelto, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang rongga dalam meter (m), n adalah indeks bias tanpa satuan, c = 299 792 458 m s⁻¹ adalah laju cahaya dalam vakum, β = 2πnν/c adalah konstanta propagasi dalam radian per meter, q adalah bilangan bulat positif tanpa satuan, dan νq adalah frekuensi mode dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat fase: 2βL = 2πq; dengan β = 2πnν/c diperoleh νq = qc/(2nL). Langkah kerja: (1) hitung ν1 = c/(2nL); (2) kalikan ν1 dengan q untuk memperoleh νq.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 0,100 m, n = 1,50, dan q = 200 000, ν1 = 299 792 458/(2 × 1,50 × 0,100) = 998 000 000 Hz dan νq = 200 000 × 998 000 000 = 199 600 000 000 000 Hz = 199,6 THz. Latihan: tentukan ν1 untuk L = 0,250 m dan n = 1,00 (Jawaban: 599 584 916 Hz).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak menguraikan resonator non-Fabry-Perot atau rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.1 menjadi dasar bagi subbab 5.2 yang menghitung jarak frekuensi antarmode.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang gelombang di vakum tanpa faktor indeks bias n akan menghasilkan frekuensi mode yang keliru untuk rongga berisi medium.</p>
  </details>
  <details>
  <summary><h3>B. Free Spectral Range (FSR = c / 2nL) dan jumlah mode aktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan jarak frekuensi antarmode dengan rentang gain yang dapat menopang osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung FSR dan memperkirakan jumlah mode longitudinal dalam lebar pita gain.</p>
  <h4>Poin bahasan</h4><p>Untuk n yang hampir konstan pada rentang frekuensi yang ditinjau, FSR = νq+1 − νq = c/(2nL). Perkiraan jumlah mode dalam lebar pita gain Δνg adalah Δνg/FSR, sedangkan jumlah tepat bergantung pada posisi pusat gain terhadap kisi frekuensi mode dan syarat ambang osilasi. (Svelto, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>FSR adalah rentang spektral bebas dalam hertz (Hz), Δνg adalah lebar pita gain dalam hertz (Hz), L adalah panjang rongga dalam meter (m), n adalah indeks bias tanpa satuan, dan c adalah laju cahaya dalam vakum dalam meter per sekon (m s⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>FSR = c/(2nL); perkiraan jumlah mode N ≈ Δνg/FSR. Langkah kerja: (1) hitung FSR dari c, n, dan L; (2) bagi Δνg dengan FSR untuk memperoleh perkiraan jumlah mode yang tercakup.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 0,100 m, n = 1,50, dan Δνg = 10,0 GHz, FSR = 299 792 458/0,300 = 999 308 193,3 Hz = 0,9993081933 GHz dan N ≈ 10,0/0,9993081933 = 10,0069, sehingga perkiraannya sekitar 10 interval mode. Latihan: berapa FSR untuk L = 0,200 m dan n = 1,00? (Jawaban: 749 481 145 Hz, atau 0,749481145 GHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menentukan ambang osilasi tiap mode atau membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.2 menggunakan frekuensi mode dari subbab 5.1 dan menyiapkan dasar bagi parameter resonansi pada subbab 5.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Δνg/FSR selalu sama dengan jumlah mode aktif tepat mengabaikan posisi kisi mode dan syarat ambang.</p>
  </details>
  <details>
  <summary><h3>C. Faktor kualitas Q, finesse, dan waktu hidup foton tau_c</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan ukuran ketajaman resonansi, finesse spektral, dan peluruhan energi tersimpan dalam rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung Q, finesse, dan waktu hidup foton serta memeriksa konsistensi hubungan antarnilai tersebut.</p>
  <h4>Poin bahasan</h4><p>Faktor kualitas didefinisikan sebagai Q = ν0/δν, sedangkan finesse ialah F = FSR/δν, dengan δν lebar penuh resonansi pada setengah maksimum. Jika energi rongga meluruh sebagai exp(−t/τc), maka Q = 2πν0τc; untuk rongga simetris dengan rugi kecil, pendekatan finesse cermin ialah F ≈ π√R/(1−R). (Svelto, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Q adalah faktor kualitas tanpa satuan, ν0 adalah frekuensi resonansi dalam hertz (Hz), δν adalah lebar penuh setengah maksimum dalam hertz (Hz), F adalah finesse tanpa satuan, FSR adalah rentang spektral bebas dalam hertz (Hz), τc adalah waktu hidup energi foton dalam sekon (s), dan R adalah reflektivitas daya cermin tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q = ν0/δν = 2πν0τc; F = FSR/δν; untuk rugi kecil dan cermin identik, F ≈ π√R/(1−R). Langkah kerja: (1) hitung F dari R atau dari FSR/δν; (2) hitung τc = Q/(2πν0), dengan Q = ν0/δν.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ν0 = 3,00 × 10¹⁴ Hz, FSR = 9,993081933 × 10⁸ Hz, R = 0,990, dan rugi internal diabaikan, pendekatan memberikan F = π√0,990/0,010 = 312,584; δν = FSR/F = 3,197 × 10⁶ Hz; Q = ν0/δν = 9,384 × 10⁷; dan τc = Q/(2πν0) = 4,977 × 10⁻⁸ s. Latihan: hitung Q untuk ν0 = 2,00 × 10¹⁴ Hz dan δν = 2,00 MHz (Jawaban: 1,00 × 10⁸).</p>
  <h4>Batas Cakupan</h4><p>Hubungan finesse cermin yang dicantumkan merupakan pendekatan untuk rongga simetris dengan rugi kecil, bukan uraian rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.3 memakai FSR dari subbab 5.2 dan hasilnya menjadi konteks bagi rugi rongga pada subbab 5.4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan τc dengan waktu pulang-pergi rongga mengabaikan banyaknya lintasan sebelum energi tersimpan meluruh.</p>
  </details>
  <details>
  <summary><h3>D. Kehilangan rongga terdistribusi alpha_i dan cermin R1/R2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan pengaruh rugi daya sepanjang medium dan reflektivitas kedua cermin terhadap peluruhan rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rugi ambang per satuan panjang dan waktu hidup foton dari parameter rugi rongga.</p>
  <h4>Poin bahasan</h4><p>Jika αi menyatakan koefisien rugi daya intensitas dalam rongga, faktor daya satu lintasan pulang-pergi tanpa gain ialah R1R2 exp(−2αiL). Rugi ambang ekuivalen per satuan panjang ialah αth = αi + [ln(1/(R1R2))]/(2L), dan waktu hidup energi ialah τc = (2ngL/c)/[2αiL + ln(1/(R1R2))] untuk indeks grup ng. (Svelto, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>αi adalah koefisien rugi daya terdistribusi dalam meter⁻¹ (m⁻¹), R1 dan R2 adalah reflektivitas daya cermin tanpa satuan, L adalah panjang rongga dalam meter (m), αth adalah rugi ambang ekuivalen dalam m⁻¹, ng adalah indeks grup tanpa satuan, c adalah laju cahaya vakum dalam m s⁻¹, dan τc adalah waktu hidup energi dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor daya pulang-pergi = R1R2 exp(−2αiL); αth = αi + ln[1/(R1R2)]/(2L); τc = (2ngL/c)/[2αiL + ln(1/(R1R2))]. Langkah kerja: (1) hitung rugi logaritmik pulang-pergi 2αiL + ln[1/(R1R2)]; (2) bagi waktu pulang-pergi 2ngL/c dengan rugi logaritmik tersebut untuk memperoleh τc.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 0,100 m, ng = 1,50, αi = 0,010 m⁻¹, R1 = 0,990, dan R2 = 0,980, rugi logaritmik pulang-pergi = 0,002 + ln[1/(0,990 × 0,980)] = 0,032358, αth = 0,032358/(0,200) = 0,16179 m⁻¹, dan τc = (0,300/299 792 458)/0,032358 = 3,092 × 10⁻⁸ s. Latihan: hitung αth jika αi = 0,020 m⁻¹, L = 0,100 m, dan R1 = R2 = 0,990 (Jawaban: 0,12050 m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi rugi pada model koefisien terdistribusi dan rugi refleksi cermin, tanpa membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.4 memperluas parameter kualitas pada subbab 5.3 dan menyiapkan analisis kecocokan spektrum pada subbab 5.5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ln[1/(R1R2)]/(2L) sebagai rugi total tanpa menambahkan αi menghilangkan rugi daya yang terdistribusi di sepanjang rongga.</p>
  </details>
  <details>
  <summary><h3>E. Lebar pita resonansi cermin terhadap lebar garis gain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan rentang frekuensi yang dapat dilewatkan resonator dengan rentang spektral penguatan medium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan apakah rentang resonansi cermin membatasi bagian spektrum gain yang berpotensi berosilasi.</p>
  <h4>Poin bahasan</h4><p>Rentang resonansi cermin yang relevan ditentukan oleh reflektivitas cermin terhadap frekuensi, sedangkan lebar garis gain Δνg menyatakan rentang spektral penguatan medium. Banyaknya mode yang berpotensi memenuhi syarat spektral dibatasi oleh tumpang tindih rentang refleksi efektif dengan gain, tetapi osilasi tetap memerlukan gain bersih yang melampaui rugi rongga. (Saleh &amp; Teich, 2019, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>Δνm adalah lebar pita refleksi efektif cermin dalam hertz (Hz), Δνg adalah lebar garis gain dalam hertz (Hz), FSR adalah rentang spektral bebas dalam hertz (Hz), dan N adalah perkiraan jumlah interval mode tanpa satuan yang berada dalam tumpang tindih spektral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lebar pita yang relevan adalah Δνoverlap, yaitu lebar irisan rentang refleksi efektif cermin dan rentang gain; perkiraan jumlah interval mode ialah N ≈ Δνoverlap/FSR. Langkah kerja: (1) tentukan irisan kedua rentang spektral untuk memperoleh Δνoverlap; (2) bagi Δνoverlap dengan FSR dan tafsirkan hasil sebagai perkiraan, bukan jumlah mode aktif yang pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Δνm = 8,00 GHz, Δνg = 12,0 GHz, kedua rentang berpusat pada frekuensi yang sama, dan FSR = 1,00 GHz, maka Δνoverlap = 8,00 GHz dan N ≈ 8,00/1,00 = 8 interval mode. Latihan: jika Δνm = 5,00 GHz, Δνg = 12,0 GHz, keduanya berpusat sama, dan FSR = 1,00 GHz, tentukan perkiraan jumlah interval mode (Jawaban: sekitar 5 interval mode).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kecocokan lebar spektral cermin dan gain, bukan desain lapisan cermin atau rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 5.5 menggunakan FSR dari subbab 5.2 dan rugi rongga dari subbab 5.4 untuk menafsirkan rentang resonansi yang relevan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lebar garis gain saja menentukan jumlah mode osilasi mengabaikan pembatasan refleksi cermin dan syarat gain bersih melampaui rugi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Syarat Ambang Osilasi Laser (Threshold Condition)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada syarat ambang osilasi, kaitan ambang dengan pemompaan dan ekstraksi daya, serta dampak rugi internal, tanpa menguraikan rancangan laser tertentu.</p>
  <details>
  <summary><h3>A. Keseimbangan gain terhadap total kehilangan satu putaran penuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan kondisi ketika penguatan intensitas dalam satu lintasan pulang-pergi tepat mengimbangi transmisi cermin dan rugi internal rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung gain ambang dari panjang medium aktif, reflektansi kedua cermin, dan koefisien rugi internal.</p>
  <h4>Poin bahasan</h4><p>Untuk rongga linear dengan panjang medium aktif l, intensitas setelah satu putaran dikalikan faktor exp(2γl)R₁R₂exp(−2αᵢl), dengan γ sebagai koefisien gain intensitas dan αᵢ sebagai koefisien rugi intensitas internal. Ambang terjadi ketika faktor putaran tersebut sama dengan satu, yaitu saat gain tepat mengimbangi semua kehilangan putaran penuh (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>γ ialah koefisien gain intensitas dalam m⁻¹; αᵢ ialah koefisien rugi internal intensitas dalam m⁻¹; l ialah panjang medium aktif dalam m; R₁ dan R₂ ialah reflektansi cermin, tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>exp(2γ_th l)R₁R₂exp(−2αᵢl)=1. Langkah 1: ambil logaritma natural sehingga 2γ_th l + ln(R₁R₂) − 2αᵢl = 0. Langkah 2: susun γ_th = αᵢ + ln[1/(R₁R₂)]/(2l).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk l = 0,30 m, αᵢ = 0,020 m⁻¹, R₁ = 0,99, dan R₂ = 0,90, diperoleh γ_th = 0,020 + ln[1/(0,99 × 0,90)]/0,60 = 0,2123514 m⁻¹. Latihan: hitung γ_th jika R₂ = 0,80 dengan parameter lain tetap (Jawaban: 0,4099900 m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menetapkan kondisi dasar yang digunakan untuk menurunkan γ_th pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai ln[1/(R₁R₂)]/l, sehingga kontribusi kehilangan cermin terhitung dua kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan nilai threshold gain γ_th</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan nilai gain ambang dari persamaan penguatan bersih rongga dan menunjukkan pengaruh panjang aktif serta reflektansi cermin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung γ_th dalam m⁻¹ dan menjelaskan secara kuantitatif perubahan ambang saat parameter rongga berubah.</p>
  <h4>Poin bahasan</h4><p>Dengan konvensi bahwa γ dan αᵢ adalah koefisien untuk intensitas, gain bersih setelah satu putaran ditentukan oleh 2(γ − αᵢ)l + ln(R₁R₂). Menyelesaikan persamaan gain bersih nol menghasilkan γ_th = αᵢ + ln[1/(R₁R₂)]/(2l), sehingga peningkatan l atau reflektansi cermin menurunkan kontribusi ambang dari kehilangan cermin (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>γ_th ialah koefisien gain intensitas ambang dalam m⁻¹; αᵢ ialah koefisien rugi internal intensitas dalam m⁻¹; l ialah panjang medium aktif dalam m; R₁ dan R₂ ialah reflektansi cermin tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>γ_th = αᵢ + ln[1/(R₁R₂)]/(2l). Langkah 1: hitung rugi cermin per putaran sebagai ln[1/(R₁R₂)]. Langkah 2: bagi rugi tersebut dengan 2l dan tambahkan αᵢ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk αᵢ = 0,015 m⁻¹, l = 0,20 m, R₁ = 0,995, dan R₂ = 0,95, γ_th = 0,015 + ln[1/(0,995 × 0,95)]/0,40 = 0,1550035 m⁻¹. Latihan: hitung γ_th jika l dinaikkan menjadi 0,40 m dengan parameter lain tetap (Jawaban: 0,0850018 m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan keseimbangan putaran penuh dari subbab A dan menyediakan γ_th untuk perhitungan pemompaan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah mencampur koefisien gain intensitas dengan koefisien gain amplitudo tanpa mengubah faktor dua pada eksponen.</p>
  </details>
  <details>
  <summary><h3>C. Daya pemompaan ambang P_th dan efisiensi kemiringan (slope efficiency)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan gain ambang dengan daya pompa melalui model gain terhadap pemompaan serta mendefinisikan efisiensi kemiringan keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung P_th dari parameter gain-pompa dan menghitung daya keluaran di atas ambang dari efisiensi kemiringan.</p>
  <h4>Poin bahasan</h4><p>Dalam model linear γ = κ(P − P_tr), P_th = P_tr + γ_th/κ, dengan κ sebagai koefisien perubahan gain per daya pompa dan P_tr sebagai daya ekstrapolasi saat gain nol. Untuk pendekatan ekstraksi foton sederhana, efisiensi kemiringan dapat ditulis η_s = η_absη_q(ν_l/ν_p)T/(T + L), dengan T rugi transmisi keluaran dan L rugi internal per putaran dalam pendekatan rugi kecil (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>P_th dan P_tr ialah daya dalam W; κ ialah koefisien gain-pompa dalam m⁻¹ W⁻¹; γ_th ialah gain ambang dalam m⁻¹; η_s, η_abs, dan η_q ialah efisiensi tanpa satuan; ν_l dan ν_p ialah frekuensi laser dan pompa dalam Hz; T dan L ialah fraksi rugi tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_th = P_tr + γ_th/κ; η_s = η_absη_q(ν_l/ν_p)T/(T + L); P_out = η_s(P_p − P_th) untuk P_p ≥ P_th. Langkah 1: hitung P_th dari γ_th, κ, dan P_tr. Langkah 2: hitung η_s, lalu kalikan dengan daya pompa di atas ambang untuk memperoleh P_out.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika γ_th = 0,24 m⁻¹, κ = 0,080 m⁻¹ W⁻¹, dan P_tr = 1,0 W, maka P_th = 1,0 + 0,24/0,080 = 4,0 W. Dengan η_abs = 0,80, η_q = 0,90, λ_p = 808 nm, λ_l = 1064 nm, T = 0,10, dan L = 0,020, η_s = 0,80 × 0,90 × (808/1064) × [0,10/(0,10 + 0,020)] = 0,4556391; pada P_p = 6,0 W, P_out = 0,9112782 W. Latihan: hitung P_out pada P_p = 5,0 W dengan parameter sama (Jawaban: 0,4556391 W).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai γ_th dari subbab B dan memperkenalkan T yang dioptimalkan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai ν_l/ν_p = λ_l/λ_p, padahal rasio frekuensi sama dengan λ_p/λ_l.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi reflektansi output coupler R₂ untuk daya maksimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan transmisi cermin keluaran optimum dalam model sederhana yang mempertimbangkan ekstraksi daya dan rugi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh T optimum dari rugi internal L dan mengubahnya menjadi reflektansi output coupler R₂.</p>
  <h4>Poin bahasan</h4><p>Untuk model pendekatan P_out = C T/(T + L)² pada daya pompa tetap, C adalah faktor positif yang tidak bergantung pada T dan L adalah fraksi rugi internal efektif. Turunan terhadap T menunjukkan maksimum saat T = L, sehingga reflektansi output coupler optimum adalah R₂ = 1 − L dalam pendekatan rugi kecil (Saleh &amp; Teich, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>P_out ialah daya keluaran dalam W; C ialah konstanta proporsionalitas dalam W; T = 1 − R₂ ialah transmisi output coupler tanpa satuan; L ialah fraksi rugi internal efektif tanpa satuan; R₂ ialah reflektansi output coupler tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_out = C T/(T + L)². Langkah 1: turunkan terhadap T, sehingga dP_out/dT = C(L − T)/(T + L)³. Langkah 2: samakan turunan dengan nol untuk memperoleh T_opt = L dan R₂,opt = 1 − L.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika L = 0,040, maka T_opt = 0,040 dan R₂,opt = 1 − 0,040 = 0,960. Untuk C = 0,160 W, daya pada optimum ialah P_out = 0,160 × 0,040/(0,040 + 0,040)² = 1,000 W. Latihan: hitung R₂,opt jika L = 0,025 (Jawaban: 0,975).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengoptimalkan T yang muncul dalam efisiensi kemiringan subbab C, sedangkan rugi internal yang menentukan L diuraikan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menyamakan R₂,opt dengan L, padahal pada model ini yang sama dengan L adalah transmisi T_opt.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh rugi difraksi dan penyerapan internal pada daya keluar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memasukkan rugi difraksi dan penyerapan ke dalam rugi internal efektif serta menilai akibatnya terhadap ambang dan daya keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggabungkan koefisien penyerapan dengan rugi difraksi, lalu menghitung perubahan gain ambang akibat rugi tersebut.</p>
  <h4>Poin bahasan</h4><p>Jika penyerapan dinyatakan sebagai koefisien intensitas α_abs dan rugi difraksi sebagai rugi fraksi per putaran D, keduanya menambah rugi putaran rongga dan menaikkan γ_th. Dalam pendekatan rugi kecil, koefisien rugi internal efektif dapat ditulis α_eff ≈ α_abs + D/(2l), lalu dimasukkan ke persamaan ambang dan model keluaran (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>α_abs ialah koefisien penyerapan intensitas dalam m⁻¹; D ialah fraksi rugi difraksi per putaran tanpa satuan; α_eff dan γ_th ialah koefisien dalam m⁻¹; l ialah panjang medium aktif dalam m; P_out ialah daya keluaran dalam W.</p>
  <h4>Rumus &amp; prosedur</h4><p>α_eff ≈ α_abs + D/(2l); γ_th ≈ α_eff + ln[1/(R₁R₂)]/(2l). Langkah 1: ubah D menjadi kontribusi koefisien dengan membaginya terhadap 2l, lalu tambahkan α_abs. Langkah 2: substitusikan α_eff ke persamaan threshold untuk memperoleh γ_th.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α_abs = 0,030 m⁻¹, D = 0,010, l = 0,25 m, R₁ = 0,99, dan R₂ = 0,90, α_eff ≈ 0,030 + 0,010/0,50 = 0,050 m⁻¹ dan γ_th ≈ 0,050 + ln[1/(0,99 × 0,90)]/0,50 = 0,2808217 m⁻¹. Latihan: hitung γ_th jika D = 0,020 dengan parameter lain tetap (Jawaban: 0,3008217 m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merinci kontribusi rugi internal L yang digunakan untuk optimasi output coupler pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menambahkan D langsung ke α_abs, karena D adalah fraksi tanpa satuan sedangkan α_abs bersatuan m⁻¹.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Persamaan Laju (Rate Equations) dan Dinamika Laser</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi analisis pada model laju kontinu untuk populasi tingkat atas dan foton rongga, keadaan tunak, serta transien penyalaan tanpa membahas konstruksi laser tertentu.</p>
  <details>
  <summary><h3>A. Persamaan laju populasi N₂(t) dan kerapatan foton Φ(t)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun persamaan laju untuk laser empat tingkat sederhana dengan populasi tingkat bawah dianggap dapat diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi suku pompa, peluruhan, penguatan terstimulasi, dan rugi rongga dalam dua persamaan laju.</p>
  <h4>Poin bahasan</h4><p>Perubahan populasi tingkat atas merupakan selisih antara pemompaan, peluruhan spontan, dan pengosongan akibat emisi terstimulasi. Perubahan kerapatan foton ditentukan oleh penguatan bersih setelah dikurangi rugi rongga, dengan emisi spontan masuk rongga diabaikan pada model deterministik ini (Svelto, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>N₂ adalah kerapatan populasi tingkat atas dalam m⁻³; Φ adalah kerapatan foton dalam m⁻³; Rₚ adalah laju pompa volumetrik dalam m⁻³ s⁻¹; τ₂ adalah waktu hidup tingkat atas dalam s; τ_c adalah waktu hidup foton rongga dalam s; v_g adalah kecepatan grup dalam m s⁻¹; σ adalah penampang emisi terstimulasi dalam m².</p>
  <h4>Rumus &amp; prosedur</h4><p>dN₂/dt = Rₚ − N₂/τ₂ − v_gσN₂Φ; dΦ/dt = (v_gσN₂ − 1/τ_c)Φ. Langkah 1: tentukan suku kehilangan populasi, N₂/τ₂ + v_gσN₂Φ. Langkah 2: substitusikan N₂ dan Φ ke persamaan masing-masing untuk memperoleh laju perubahan sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N₂ = 1,0 × 10²⁰ m⁻³, Φ = 1,0 × 10¹⁵ m⁻³, Rₚ = 2,0 × 10²³ m⁻³ s⁻¹, τ₂ = 1,0 × 10⁻³ s, τ_c = 1,0 × 10⁻⁸ s, dan v_gσ = 1,0 × 10⁻¹² m³ s⁻¹, diperoleh dN₂/dt = 8,0 × 10²² m⁻³ s⁻¹ dan dΦ/dt = 0; latihan: hitung dΦ/dt jika N₂ menjadi 0,5 × 10²⁰ m⁻³ (Jawaban: −5,0 × 10²² m⁻³ s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memakai model empat tingkat sederhana dan tidak merinci konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO₂/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi solusi tunak pada subbab 7.B dan menggunakan definisi waktu hidup yang dibahas kembali pada subbab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor Φ dari suku pengosongan terstimulasi akan membuat laju pengosongan populasi tetap ada meskipun tidak terdapat foton.</p>
  </details>
  <details>
  <summary><h3>B. Solusi tunak (steady-state) di bawah dan di atas ambang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan solusi keadaan tunak tanpa osilasi laser dari solusi dengan penguatan tepat menyeimbangkan rugi rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kerapatan ambang, laju pompa ambang, dan kerapatan foton keadaan tunak untuk pompa di atas ambang.</p>
  <h4>Poin bahasan</h4><p>Ambang tercapai ketika penguatan per satuan waktu sama dengan rugi foton, sehingga populasi tingkat atas terkunci pada nilai ambang ketika laser berosilasi. Di bawah ambang, solusi foton nol berlaku pada model tanpa sumber foton spontan, sedangkan populasi tingkat atas setimbang dengan laju pompa (Saleh &amp; Teich, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>N_th adalah kerapatan populasi ambang dalam m⁻³; R_th adalah laju pompa ambang dalam m⁻³ s⁻¹; Rₚ adalah laju pompa dalam m⁻³ s⁻¹; Φ_ss adalah kerapatan foton tunak dalam m⁻³; g = v_gσ adalah koefisien laju penguatan per kerapatan populasi dalam m³ s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di bawah ambang: N₂,ss = Rₚτ₂ dan Φ_ss = 0. Di atas ambang: N_th = 1/(gτ_c), R_th = N_th/τ₂, N₂,ss = N_th, dan Φ_ss = τ_c(Rₚ − R_th). Langkah 1: hitung N_th dan R_th dari g, τ_c, dan τ₂. Langkah 2: bandingkan Rₚ dengan R_th, lalu gunakan rumus di bawah atau di atas ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan g = 1,0 × 10⁻¹² m³ s⁻¹, τ_c = 1,0 × 10⁻⁸ s, dan τ₂ = 1,0 × 10⁻³ s, diperoleh N_th = 1,0 × 10²⁰ m⁻³ dan R_th = 1,0 × 10²³ m⁻³ s⁻¹; untuk Rₚ = 2,0 × 10²³ m⁻³ s⁻¹, Φ_ss = 1,0 × 10¹⁵ m⁻³, sedangkan untuk Rₚ = 5,0 × 10²² m⁻³ s⁻¹, N₂,ss = 5,0 × 10¹⁹ m⁻³ dan Φ_ss = 0; latihan: tentukan Φ_ss pada Rₚ = 1,5 × 10²³ m⁻³ s⁻¹ (Jawaban: 5,0 × 10¹⁴ m⁻³).</p>
  <h4>Batas Cakupan</h4><p>Solusi mengabaikan emisi spontan ke mode rongga dan tidak merinci konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO₂/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai persamaan laju dari subbab 7.A dan menyediakan keadaan setimbang acuan bagi osilasi relaksasi pada subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan N₂,ss = Rₚτ₂ di atas ambang mengabaikan pengosongan terstimulasi dan menghasilkan populasi yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Osilasi relaksasi (relaxation oscillations) saat laser dinyalakan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan osilasi transien populasi dan foton yang timbul ketika laser mendekati keadaan tunak setelah penyalaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan frekuensi osilasi relaksasi dari waktu hidup foton, waktu hidup tingkat atas, dan rasio pompa terhadap ambang.</p>
  <h4>Poin bahasan</h4><p>Penyimpangan populasi dan foton dari keadaan tunak saling mengkopel sehingga dapat menghasilkan osilasi teredam sebelum sistem mencapai keadaan tunak. Dalam pendekatan laju sederhana di atas ambang, frekuensi sudut relaksasi berbanding dengan akar rasio pompa lebih ambang terhadap hasil kali waktu hidup foton dan waktu hidup tingkat atas (Svelto, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>ω_R adalah frekuensi sudut osilasi relaksasi dalam rad s⁻¹; f_R adalah frekuensinya dalam Hz; r = Rₚ/R_th adalah rasio pompa tak berdimensi; τ_c dan τ₂ masing-masing adalah waktu hidup foton dan waktu hidup tingkat atas dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R ≈ √[(r − 1)/(τ_cτ₂)] dan f_R = ω_R/(2π). Langkah 1: hitung r dari laju pompa dan laju ambang. Langkah 2: masukkan r, τ_c, dan τ₂ untuk memperoleh ω_R, lalu bagi dengan 2π untuk memperoleh f_R.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 4, τ_c = 1,0 × 10⁻⁸ s, dan τ₂ = 1,0 × 10⁻³ s, ω_R ≈ √(3,0 × 10¹¹) = 5,4772 × 10⁵ rad s⁻¹ dan f_R ≈ 8,7199 × 10⁴ Hz; latihan: hitung f_R jika r = 2 dengan waktu hidup yang sama (Jawaban: 5,0329 × 10⁴ Hz).</p>
  <h4>Batas Cakupan</h4><p>Perkiraan frekuensi memakai model laju linear sederhana dan tidak merinci konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO₂/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menelaah transien menuju keadaan tunak yang ditetapkan pada subbab 7.B dan mengantar pembahasan spiking pada subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung f_R langsung sebagai ω_R tanpa membagi dengan 2π menghasilkan nilai numerik yang salah satuan.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku spiking pada laser pulsa pompa cepat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembentukan lonjakan foton setelah pompa cepat menaikkan populasi tingkat atas melampaui ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan waktu tercapainya ambang selama pompa konstan dengan mengabaikan pengosongan terstimulasi sebelum ambang.</p>
  <h4>Poin bahasan</h4><p>Pompa cepat dapat menaikkan populasi tingkat atas melewati nilai ambang sebelum kerapatan foton tumbuh besar, lalu emisi terstimulasi menguras populasi dan menghasilkan lonjakan foton. Waktu pembentukan ambang dapat diperkirakan dari solusi populasi tanpa pengosongan terstimulasi, tetapi bentuk dan amplitudo spiking memerlukan penyelesaian persamaan laju terkopel (Agrawal, 2021, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>t_th adalah waktu mencapai ambang dalam s; N_th adalah kerapatan populasi ambang dalam m⁻³; N₂(t) adalah kerapatan populasi tingkat atas dalam m⁻³; Rₚ adalah laju pompa konstan dalam m⁻³ s⁻¹; τ₂ adalah waktu hidup tingkat atas dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum ambang, dengan N₂(0) = 0 dan Φ diabaikan, N₂(t) = Rₚτ₂[1 − exp(−t/τ₂)]. Waktu ambang adalah t_th = −τ₂ ln[1 − N_th/(Rₚτ₂)] untuk Rₚτ₂ di atas N_th. Langkah 1: hitung rasio N_th/(Rₚτ₂). Langkah 2: substitusikan rasio itu ke rumus t_th.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τ₂ = 1,0 × 10⁻³ s, N_th = 1,0 × 10²⁰ m⁻³, dan Rₚ = 1,0 × 10²⁴ m⁻³ s⁻¹, t_th = −1,0 × 10⁻³ ln(0,9) = 1,053605 × 10⁻⁴ s atau 105,3605 μs; latihan: hitung t_th jika Rₚ = 2,0 × 10²⁴ m⁻³ s⁻¹ dengan nilai lain tetap (Jawaban: 51,2933 μs).</p>
  <h4>Batas Cakupan</h4><p>Perkiraan hanya menghitung waktu menuju ambang sebelum pengosongan terstimulasi dan tidak merinci konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO₂/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memperluas analisis transien pada subbab 7.C dan menggunakan waktu hidup yang dibandingkan pada subbab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap t_th sebagai durasi seluruh lonjakan mengabaikan pertumbuhan dan pengurasan foton setelah ambang tercapai.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan waktu hidup foton τ_c dan waktu hidup atas τ₂</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan skala waktu penyimpanan foton di rongga dengan skala waktu peluruhan populasi tingkat atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio waktu hidup dan menjelaskan implikasinya bagi pemisahan skala waktu dalam dinamika laser.</p>
  <h4>Poin bahasan</h4><p>Waktu hidup foton mengukur laju hilangnya energi optik dari rongga, sedangkan waktu hidup atas mengukur skala peluruhan populasi tanpa pompa. Rasio τ_c/τ₂ ikut menentukan skala frekuensi relaksasi melalui hasil kali τ_cτ₂ pada model sederhana (Saleh &amp; Teich, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_c adalah waktu hidup foton rongga dalam s; τ₂ adalah waktu hidup populasi tingkat atas dalam s; ρ = τ_c/τ₂ adalah rasio tak berdimensi; ω_R adalah frekuensi sudut relaksasi dalam rad s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ = τ_c/τ₂ dan, dalam pendekatan subbab ini, ω_R ≈ √[(r − 1)/(τ_cτ₂)]. Langkah 1: samakan satuan τ_c dan τ₂, lalu hitung ρ. Langkah 2: gunakan kedua waktu hidup dalam rumus ω_R bersama rasio pompa r.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τ_c = 1,0 × 10⁻⁸ s dan τ₂ = 1,0 × 10⁻³ s, ρ = 1,0 × 10⁻⁵, sehingga waktu hidup atas 100.000 kali waktu hidup foton; latihan: hitung ρ jika τ_c = 2,0 × 10⁻⁸ s dan τ₂ tetap (Jawaban: 2,0 × 10⁻⁵).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi kaitan pada skala waktu dalam model laju dan tidak merinci konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO₂/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum parameter waktu yang digunakan pada subbab 7.A hingga 7.D dan menutup Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan τ_c dan τ₂ tanpa memastikan keduanya memakai satuan waktu yang sama dapat menghasilkan rasio yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Berkas Gaussian dan Mode Transversal (TEM_mn)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model dan ukuran berkas laser paraaksial dari solusi Gaussian ideal hingga mutu berkas nyata, tanpa membahas rancangan rongga atau konstruksi laser tertentu.</p>
  <details>
  <summary><h3>A. Solusi paraaksial Helmholtz dan bentuk intensitas Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan bentuk berkas Gaussian fundamental dari pendekatan paraaksial dan menghubungkan amplitudo medan dengan distribusi intensitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan profil intensitas Gaussian pada jarak z dan menghitung intensitas relatif pada radius tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk gelombang harmonik dengan variasi melintang yang lambat, persamaan Helmholtz dapat didekati sebagai persamaan gelombang paraaksial. Intensitas berkas fundamental mengikuti profil eksponensial dengan lebar yang berubah terhadap z, I(r,z)=I0[w0/w(z)]² exp[-2r²/w²(z)]. (Saleh &amp; Teich, 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah amplitudo medan listrik kompleks dalam V/m; I adalah intensitas dalam W/m²; r adalah jarak radial dari sumbu dalam m; z adalah jarak aksial dalam m; w(z) adalah radius berkas pada intensitas 1/e² dalam m; w0 adalah radius pinggang dalam m; λ adalah panjang gelombang dalam m; zR adalah jarak Rayleigh dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>w(z)=w0√[1+(z/zR)²] dan I(r,z)=I0[w0/w(z)]²exp[-2r²/w²(z)]. Langkah 1: hitung zR=πw0²/λ dan w(z) dari z yang diberikan. Langkah 2: masukkan r dan w(z) ke persamaan intensitas untuk memperoleh I/I0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ=1,064 μm, w0=0,500 mm, z=1,00 m, dan r=0, w(z)=0,878 mm sehingga I(0,z)/I0=(0,500/0,878)²=0,324. Latihan: pada z yang sama, berapa I/I0 di r=w(z)? (Jawaban: exp(-2)=0,1353).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada mode Gaussian fundamental dalam pendekatan paraaksial dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.1 menetapkan profil dasar yang dipakai Subbab 8.2 untuk menjelaskan parameter geometri berkas.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan radius w dengan radius tempat intensitas turun menjadi 1/e akan keliru karena definisi Gaussian standar memakai intensitas 1/e² pada r=w.</p>
  </details>
  <details>
  <summary><h3>B. Radius pinggang berkas w0, jari-jari kelengkungan R(z), dan jarak Rayleigh zR</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan geometri berkas Gaussian sepanjang sumbu, termasuk pinggang, kelengkungan muka gelombang, dan batas jarak Rayleigh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung zR dan R(z), serta mengenali bidang pinggang dan bidang Rayleigh dari parameter berkas yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Jarak Rayleigh mengukur jarak dari pinggang saat luas penampang berkas menjadi dua kali luasnya di pinggang. Jari-jari kelengkungan muka gelombang adalah R(z)=z[1+(zR/z)²], dengan R menuju tak hingga tepat pada bidang pinggang z=0. (Svelto, 2010, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>w0 adalah radius pinggang berkas dalam m; zR adalah jarak Rayleigh dalam m; R(z) adalah jari-jari kelengkungan muka gelombang dalam m; z adalah koordinat aksial relatif terhadap pinggang dalam m; λ adalah panjang gelombang dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>zR=πw0²/λ dan R(z)=z[1+(zR/z)²]. Langkah 1: hitung zR dari w0 dan λ. Langkah 2: substitusikan z dan zR ke persamaan R(z); pada z=0 gunakan limit R→∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ=1,064 μm, w0=0,500 mm, dan z=1,00 m, zR=π(0,500×10⁻³)²/(1,064×10⁻⁶)=0,738 m dan R=1,00[1+(0,738/1,00)²]=1,544 m. Latihan: tentukan R pada z=zR untuk parameter ini. (Jawaban: R=2zR=1,476 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada parameter geometri berkas Gaussian ideal dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.2 menggunakan profil pada Subbab 8.1 dan menyediakan parameter geometri untuk perhitungan divergensi di Subbab 8.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan R(0)=0 adalah keliru karena jari-jari kelengkungan pada pinggang mendekati tak hingga, bukan nol.</p>
  </details>
  <details>
  <summary><h3>C. Sudut divergensi medan jauh θ0=λ/(πw0)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pelebaran sudut berkas Gaussian fundamental pada medan jauh dan definisi sudut divergensi setengah sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut divergensi medan jauh dari panjang gelombang dan radius pinggang, lalu memperkirakan radius berkas pada jarak jauh.</p>
  <h4>Poin bahasan</h4><p>Untuk berkas Gaussian fundamental, sudut divergensi setengah sudut pada medan jauh memenuhi θ0=λ/(πw0) dalam radian. Hubungan ini berlaku bagi berkas ideal M²=1 dan mengasumsikan sudut kecil sehingga radius jauh dapat diperkirakan sebagai w≈θ0|z|. (Saleh &amp; Teich, 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>θ0 adalah sudut divergensi setengah sudut dalam radian; λ adalah panjang gelombang dalam m; w0 adalah radius pinggang dalam m; z adalah jarak aksial dari pinggang dalam m; w(z) adalah radius berkas dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ0=λ/(πw0) dan w(z)≈θ0|z| pada medan jauh. Langkah 1: samakan satuan λ dan w0 ke meter lalu hitung θ0. Langkah 2: kalikan θ0 dengan jarak medan jauh untuk memperkirakan radius berkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ=1,064 μm dan w0=0,500 mm, θ0=1,064×10⁻⁶/[π(0,500×10⁻³)]=6,774×10⁻⁴ rad=0,6774 mrad; pada z=2,00 m, radius medan jauh diperkirakan 1,355 mm. Latihan: berapa θ0 jika w0=1,00 mm pada λ yang sama? (Jawaban: 0,3387 mrad).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas divergensi berkas Gaussian fundamental ideal dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.3 menerapkan parameter pinggang dan jarak Rayleigh dari Subbab 8.2, sebelum bentuk mode dibahas di Subbab 8.4.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan θ0 sebagai sudut penuh akan menghasilkan nilai dua kali sudut divergensi setengah sudut yang didefinisikan oleh rumus.</p>
  </details>
  <details>
  <summary><h3>D. Mode Hermite-Gaussian (TEM_mn) dan Laguerre-Gaussian (LG_pl)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan simetri, indeks, dan pola intensitas mode transversal Hermite-Gaussian dan Laguerre-Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi indeks mode dan menentukan jumlah simpul atau orde transversal dari indeks yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Mode Hermite-Gaussian memiliki indeks m dan n yang menghitung variasi nodal pada arah x dan y, dengan orde transversal m+n. Mode Laguerre-Gaussian memiliki indeks radial p dan indeks azimutal l, dengan orde transversal 2p+|l| serta faktor fase azimutal exp(ilφ). (Svelto, 2010, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>TEM_mn menyatakan mode Hermite-Gaussian dengan indeks m,n bilangan bulat tak negatif; LG_pl menyatakan mode Laguerre-Gaussian dengan p bilangan bulat tak negatif dan l bilangan bulat; x,y,r adalah koordinat transversal dalam m; φ adalah sudut azimut dalam radian; w adalah radius mode dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Orde HG=N=m+n dan orde LG=N=2p+|l|; untuk HG10, faktor polinomialnya sebanding dengan H1(√2x/w)=2√2x/w. Langkah 1: jumlahkan indeks untuk memperoleh orde mode. Langkah 2: tentukan simpul dengan mencari nol polinomial mode, misalnya x=0 untuk HG10.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mode HG10 dengan w=1,00 mm, H1(√2x/w)=0 pada x=0, sehingga terdapat satu garis simpul melintang pada sumbu; untuk LG_1,-2, orde transversal adalah 2(1)+|-2|=4. Latihan: tentukan orde mode HG21. (Jawaban: 3).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada struktur matematis mode transversal dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.4 memperluas berkas fundamental pada Subbab 8.1, sedangkan Subbab 8.5 membahas mutu berkas nyata yang dapat menyimpang dari mode ideal.</p>
  <h4>Kesalahan umum</h4><p>Menghitung orde LG sebagai p+|l| mengabaikan kontribusi radial yang bernilai 2p.</p>
  </details>
  <details>
  <summary><h3>E. Parameter kualitas berkas M² (M-squared) untuk laser nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan M² untuk mengukur penyimpangan divergensi berkas nyata dari berkas Gaussian ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung M² dari radius pinggang dan divergensi terukur serta membedakan nilai ideal dari nilai berkas nyata.</p>
  <h4>Poin bahasan</h4><p>Untuk berkas dengan definisi radius dan divergensi berbasis momen kedua, M²=πw0θ0/λ dan bernilai satu untuk berkas Gaussian ideal. Nilai M² yang lebih besar dari satu menunjukkan bahwa produk radius pinggang dan divergensi berkas nyata melebihi nilai difraksi ideal pada panjang gelombang yang sama. (Saleh &amp; Teich, 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>M² adalah parameter mutu berkas tanpa satuan; w0 adalah radius pinggang berbasis momen kedua dalam m; θ0 adalah sudut divergensi setengah sudut berbasis momen kedua dalam radian; λ adalah panjang gelombang dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>M²=πw0θ0/λ. Langkah 1: ubah w0 dan λ ke meter serta pastikan θ0 dalam radian. Langkah 2: substitusikan ketiga nilai ke rumus dan bandingkan hasilnya dengan satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ=1,064 μm, w0=0,500 mm, dan θ0=1,000 mrad, M²=π(0,500×10⁻³)(1,000×10⁻³)/(1,064×10⁻⁶)=1,477. Latihan: hitung M² jika θ0=0,6774 mrad dengan w0 dan λ yang sama. (Jawaban: M²≈1,000).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas parameter mutu berkas dan pengukuran berbasis momen kedua, bukan rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab 8.5 menggunakan konsep divergensi dari Subbab 8.3 dan membandingkan berkas nyata dengan mode transversal ideal pada Subbab 8.4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter berkas sebagai w0 tanpa membaginya dua kali akan menggandakan nilai M².</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Stabilitas Resonator dan Metode Matriks ABCD</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kestabilan resonator dua cermin, analisis berkas paraaksial dengan matriks ABCD, dan perubahan kestabilan akibat lensa termal tipis.</p>
  <details>
  <summary><h3>A. Syarat stabilitas g1 g2 antara 0 dan 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan kestabilan transversal resonator dua cermin melalui parameter geometri g1 dan g2 serta membedakan kestabilan dari batas marginal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung g1g2 dari jarak antarcermin dan jari-jari kelengkungan, lalu mengklasifikasikan resonator sebagai stabil, marginal, atau tidak stabil.</p>
  <h4>Poin bahasan</h4><p>Untuk panjang rongga L dan jari-jari kelengkungan cermin R1 serta R2, definisikan g1=1−L/R1 dan g2=1−L/R2; resonator stabil secara ketat jika 0 di bawah g1g2 di bawah 1. Nilai g1g2=0 atau 1 menandai batas marginal, sedangkan nilai di luar interval tertutup [0,1] tidak stabil dalam model paraaksial ideal (Svelto, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah jarak antarcermin (m), R1 dan R2 adalah jari-jari kelengkungan bertanda (m), g1 dan g2 tak berdimensi, dan g1g2 adalah hasil kali tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>g1=1−L/R1; g2=1−L/R2; S=g1g2. Langkah 1: masukkan L, R1, dan R2 dengan konvensi tanda yang sama. Langkah 2: hitung S dan bandingkan dengan 0 di bawah S di bawah 1; jika S=0 atau 1, tandai sebagai marginal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil L=0,40 m dan R1=R2=1,00 m. g1=g2=1−0,40/1,00=0,60, sehingga S=0,60×0,60=0,36 dan resonator stabil. Latihan: untuk L=0,50 m dan R1=R2=1,00 m, tentukan S. (Jawaban: g1=g2=0,50 dan S=0,25, stabil.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menggunakan model resonator dua cermin paraaksial dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyediakan kriteria yang divisualisasikan pada subbab B dan digunakan bersama matriks pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua nilai pada batas 0≤g1g2≤1 stabil ketat mengabaikan bahwa nilai 0 dan 1 adalah kasus marginal.</p>
  </details>
  <details>
  <summary><h3>B. Diagram stabilitas resonator: planar, konsentris, konfokal, hemisferis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan geometri resonator umum ke bidang g1,g2 dan menunjukkan posisi batas kestabilannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan koordinat g1,g2 untuk empat geometri yang disebutkan dan mengidentifikasi apakah tiap konfigurasi berada di dalam daerah stabil atau pada batasnya.</p>
  <h4>Poin bahasan</h4><p>Pada diagram g1 terhadap g2, daerah stabil ketat memenuhi 0 di bawah g1g2 di bawah 1; batasnya mencakup kurva g1g2=0 dan g1g2=1. Rongga planar, konsentris, konfokal, dan hemisferis masing-masing berada pada kasus marginal tertentu, sehingga stabilitasnya peka terhadap penyimpangan geometri (Svelto, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram stabilitas adalah bidang koordinat g1 dan g2 yang keduanya tak berdimensi; planar berarti R1=R2=∞, konsentris berarti R1=R2=L/2, konfokal berarti R1=R2=L, dan hemisferis berarti satu cermin datar serta satu cermin dengan R=L.</p>
  <h4>Rumus &amp; prosedur</h4><p>g1=1−L/R1 dan g2=1−L/R2. Langkah 1: tentukan R1 dan R2 untuk geometri yang diberikan, dengan R=∞ menghasilkan g=1. Langkah 2: plot pasangan (g1,g2) dan hitung g1g2 untuk menguji posisinya terhadap batas stabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L=0,50 m: planar memberi (g1,g2)=(1,1), S=1; konsentris dengan R1=R2=0,25 m memberi (−1,−1), S=1; konfokal dengan R1=R2=0,50 m memberi (0,0), S=0; hemisferis dengan R1=∞ dan R2=0,50 m memberi (1,0), S=0. Keempatnya berada pada batas marginal, bukan kestabilan ketat. Latihan: hitung pasangan g untuk rongga simetris dengan R=1,00 m dan L=0,50 m. (Jawaban: (0,50; 0,50), S=0,25, stabil.)</p>
  <h4>Batas Cakupan</h4><p>Pemetaan dibatasi pada empat geometri ideal dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan parameter dari subbab A dan menjadi konteks geometris bagi perhitungan matriks pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menamai rongga simetris dengan R=L sebagai konsentris keliru; konfigurasi itu konfokal, sedangkan konsentris memenuhi R=L/2.</p>
  </details>
  <details>
  <summary><h3>C. Perkalian matriks ABCD untuk propagasi ruang bebas dan cermin lengkung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun lintasan paraaksial berurutan menggunakan matriks propagasi ruang bebas dan pantulan pada cermin sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membentuk matriks sistem dengan urutan perkalian yang benar dan memeriksa elemen matriks hasil untuk susunan optik sederhana.</p>
  <h4>Poin bahasan</h4><p>Untuk vektor sinar (y,θ), propagasi sejauh d direpresentasikan oleh matriks ruang bebas, sedangkan pantulan pada cermin sferis memakai daya optik paraaksial −2/R pada konvensi sudut sebelum dan sesudah pantulan yang digunakan di sini. Matriks lintasan total diperoleh dengan mengalikan matriks dari kanan ke kiri sesuai urutan sinar melewati elemen optik (Saleh &amp; Teich, 2019, Ch. 16).</p>
  <h4>Definisi &amp; notasi</h4><p>y adalah tinggi sinar (m), θ sudut paraaksial (rad), d jarak propagasi (m), R jari-jari cermin (m), dan A,B,C,D adalah elemen matriks ABCD; A,D tak berdimensi, B berm satuan m, dan C berm satuan m⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>P(d)=[[1,d],[0,1]]; M_c=[[1,0],[-2/R,1]]; M_total=M_n…M_2M_1. Langkah 1: tulis matriks tiap segmen dalam urutan lintasan sinar. Langkah 2: kalikan dari kanan ke kiri dan periksa bahwa determinan matriks tiap elemen ideal bernilai 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinar menempuh 0,20 m ruang bebas lalu memantul pada cermin R=1,00 m. M_total=M_cP(0,20)=[[1,0],[-2,1]][[1,0,20],[0,1]]=[[1,0,20],[−2,0,60]], dengan angka desimal memakai satuan SI untuk B. Determinannya 1×0,60−0,20×(−2)=1. Latihan: tulis matriks P(0,30 m). (Jawaban: [[1,0,30],[0,1]].)</p>
  <h4>Batas Cakupan</h4><p>Matriks dibatasi pada optik paraaksial ideal dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyediakan matriks yang dipakai untuk mencari parameter berkas pada subbab D dan menganalisis lensa termal pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan perkalian matriks tanpa membalik urutan lintasan mengubah hasil karena perkalian matriks ABCD umumnya tidak komutatif.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan ukuran pinggang berkas w_0 dari elemen matriks ABCD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan matriks satu putaran resonator dengan parameter kompleks berkas dan ukuran pinggang Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan parameter q pada bidang acuan, mengambil bagian imajinernya, dan menghitung w0 dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Parameter kompleks q berkas Gaussian harus memenuhi q=(Aq+B)/(Cq+D) agar distribusi berkas berulang setelah satu putaran resonator. Pada bidang pinggang, q=izR dan w0²=λzR/π, dengan zR panjang Rayleigh dan λ panjang gelombang di dalam medium yang digunakan (Svelto, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>q adalah parameter kompleks berkas (m), w0 radius pinggang berkas pada intensitas 1/e² (m), zR panjang Rayleigh (m), λ panjang gelombang (m), dan A,B,C,D elemen matriks satu putaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cq²+(D−A)q−B=0; pada pinggang q=izR dan w0=√(λzR/π). Langkah 1: bentuk matriks satu putaran lalu selesaikan persamaan kuadrat untuk akar q dengan Im(q) di atas 0 pada konvensi waktu yang dipakai. Langkah 2: pada bidang pinggang gunakan zR=Im(q), lalu hitung w0=√(λzR/π).</p>
  <h4>Contoh &amp; latihan</h4><p>Resonator simetris dengan L=0,50 m, R=1,00 m, dan λ=1,00×10⁻⁶ m memiliki zR=√[L(R−L)]=√(0,50×0,50)=0,50 m. Maka w0=√[(1,00×10⁻⁶×0,50)/π]=3,989422804×10⁻⁴ m, atau 0,3989422804 mm. Latihan: untuk zR=0,20 m pada λ=1,00×10⁻⁶ m, hitung w0. (Jawaban: 2,523132522×10⁻⁴ m.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dibatasi pada mode Gaussian fundamental dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan matriks dari subbab C dan hasilnya menjadi acuan untuk menilai perubahan berkas pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan q yang bukan akar dengan bagian imajiner positif dapat menghasilkan panjang Rayleigh atau ukuran berkas yang tidak fisik pada konvensi yang dipilih.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh efek lensa termal (thermal lensing) pada stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memodelkan perubahan muka gelombang akibat pemanasan sebagai daya lensa tipis dan menilai ulang kestabilan resonator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah fokus termal menjadi elemen matriks, memasukkannya ke matriks satu putaran, dan menguji kestabilan dari jejak matriks.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan lensa tipis, lensa termal dengan panjang fokus f menambahkan matriks [[1,0],[−1/f,1]] dan harus disisipkan pada posisi fisiknya dalam perkalian satu putaran. Untuk matriks satu putaran dengan determinan 1, syarat kestabilan osilasi transversal ketat adalah |(A+D)/2| di bawah 1; perubahan f dapat menggeser nilai jejak dan mendorong sistem melewati batas stabilitas (Agrawal, 2021, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah panjang fokus termal efektif (m), daya lensa Φ=1/f bersatuan m⁻¹ atau diopter, A dan D adalah elemen diagonal matriks satu putaran, dan τ=(A+D)/2 adalah setengah jejak tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>M_T=[[1,0],[−1/f,1]]; τ=(A+D)/2; stabil ketat jika |τ| di bawah 1. Langkah 1: sisipkan M_T pada posisi lensa dalam urutan matriks lintasan dan hitung matriks satu putaran baru. Langkah 2: hitung τ dan bandingkan |τ| dengan 1; nilai sama dengan 1 adalah batas marginal.</p>
  <h4>Contoh &amp; latihan</h4><p>Lensa termal dengan f=2,00 m memiliki Φ=1/2,00=0,500 m⁻¹=0,500 diopter dan matriks M_T=[[1,0],[−0,500 m⁻¹,1]]. Latihan: hitung daya lensa bila f=0,250 m. (Jawaban: Φ=4,00 m⁻¹=4,00 diopter.)</p>
  <h4>Batas Cakupan</h4><p>Model hanya mencakup lensa termal tipis paraaksial dan uji kestabilan matriks, bukan mekanisme pemanasan rinci atau rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan perkalian matriks pada subbab C dan dapat mengubah ukuran pinggang yang dihitung pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan daya lensa termal langsung ke g1 atau g2 tanpa membentuk ulang matriks satu putaran mengabaikan posisi lensa dan lintasan optik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Koherensi Spasial dan Temporal Cahaya Laser</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada ukuran koherensi temporal dan spasial, kaitannya dengan lebar garis spektrum, batas linewidth fundamental, serta perbandingan koherensi laser dan sumber termal tanpa menguraikan konstruksi laser tertentu.</p>
  <details>
  <summary><h3>A. Fungsi autokorelasi temporal dan waktu koherensi τ_c</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas autokorelasi medan listrik sebagai ukuran korelasi fase pada dua waktu yang berbeda dan menetapkan konvensi waktu koherensi untuk spektrum Lorentzian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung τ_c dari lebar garis Lorentzian dan menafsirkan nilai korelasi medan pada selang waktu tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk medan stasioner, autokorelasi ternormalisasi g^(1)(τ) menyatakan korelasi kompleks antara medan pada waktu t dan t+τ; pada spektrum Lorentzian, |g^(1)(τ)| = exp(−πΔν|τ|). Dalam subbab ini τ_c didefinisikan sebagai waktu saat |g^(1)(τ_c)| = 1/e, sehingga τ_c = 1/(πΔν) dan hasilnya bergantung pada konvensi definisi yang dinyatakan secara eksplisit (Saleh &amp; Teich, 2019, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>E(t) adalah amplitudo kompleks medan listrik, τ adalah selang waktu dalam sekon (s), g^(1)(τ) adalah autokorelasi temporal ternormalisasi tanpa satuan, Δν adalah lebar penuh pada setengah maksimum (FWHM) spektrum Lorentzian dalam hertz (Hz), dan τ_c adalah waktu koherensi dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>|g^(1)(τ)| = exp(−πΔν|τ|), dengan |g^(1)(τ_c)| = 1/e sehingga τ_c = 1/(πΔν). Langkah 1: pastikan Δν dinyatakan sebagai FWHM dalam Hz; langkah 2: hitung τ_c dengan membagi 1 oleh πΔν.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Δν = 1,00 MHz = 1,00 × 10^6 Hz, τ_c = 1/(π × 1,00 × 10^6) = 3,1831 × 10^−7 s = 0,31831 μs; pada τ = τ_c, |g^(1)| = 1/e = 0,36788. Latihan: jika Δν = 2,00 MHz, tentukan τ_c (Jawaban: 1,5915 × 10^−7 s = 0,15915 μs).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memakai definisi τ_c berbasis penurunan korelasi menjadi 1/e dan tidak membahas bentuk spektrum non-Lorentzian secara terperinci; tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi Subbab B yang mengubah waktu koherensi menjadi panjang koherensi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai τ_c = 1/Δν tanpa menyebut konvensi, padahal untuk definisi 1/e pada spektrum Lorentzian berlaku τ_c = 1/(πΔν).</p>
  </details>
  <details>
  <summary><h3>B. Hubungan panjang koherensi L_c = cτ_c dengan lebar garis Δν</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan jarak rambat cahaya selama waktu koherensi dengan lebar garis spektral untuk spektrum Lorentzian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan L_c dalam meter dari Δν serta menjelaskan pengaruh pelebaran garis terhadap panjang koherensi.</p>
  <h4>Poin bahasan</h4><p>Dalam vakum, panjang koherensi didefinisikan sebagai jarak yang ditempuh cahaya selama waktu koherensi, L_c = cτ_c; dengan konvensi 1/e untuk spektrum Lorentzian, L_c = c/(πΔν). Karena c tetap, kenaikan Δν memperpendek L_c secara berbanding terbalik, sedangkan dalam medium berindeks bias n jarak rambat terkait kecepatan grup dan memerlukan perhatian pada definisi panjang yang dipakai (Saleh &amp; Teich, 2019, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>L_c adalah panjang koherensi dalam meter (m), c = 299 792 458 m s^−1 adalah laju cahaya di vakum, τ_c adalah waktu koherensi dalam sekon (s), dan Δν adalah FWHM spektrum Lorentzian dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_c = cτ_c = c/(πΔν). Langkah 1: hitung τ_c = 1/(πΔν) dengan Δν dalam Hz; langkah 2: kalikan τ_c dengan c = 299 792 458 m s^−1 untuk memperoleh L_c dalam meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Δν = 1,00 MHz, τ_c = 1/(π × 1,00 × 10^6) = 3,183098862 × 10^−7 s dan L_c = 299 792 458 × 3,183098862 × 10^−7 = 95,4248 m. Latihan: tentukan L_c untuk Δν = 10,0 MHz (Jawaban: 9,54248 m).</p>
  <h4>Batas Cakupan</h4><p>Rumus numerik memakai perambatan di vakum dan spektrum Lorentzian dengan definisi τ_c sebesar waktu saat korelasi turun menjadi 1/e; tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan τ_c dari Subbab A dan menyiapkan pembahasan batas lebar garis pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah mengalikan panjang koherensi dengan Δν, padahal untuk konvensi ini L_c berbanding terbalik dengan Δν.</p>
  </details>
  <details>
  <summary><h3>C. Batas linewidth fundamental Schawlow-Townes</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan linewidth Schawlow-Townes ideal sebagai batas pelebaran fase akibat emisi spontan pada osilator laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung linewidth ideal dari frekuensi optik, daya keluaran, dan linewidth rongga dengan menyatakan asumsi rumusnya.</p>
  <h4>Poin bahasan</h4><p>Dengan konvensi linewidth rongga sebagai FWHM dan mengabaikan faktor koreksi indeks bias fase-amplitudo serta faktor emisi spontan tambahan, bentuk ideal Schawlow-Townes adalah Δν_ST = (hν/(4πP_out))(Δν_cav)^2. Nilai aktual dapat lebih besar karena derau teknis dan faktor koreksi medium aktif, sehingga hasil rumus ideal bukan jaminan linewidth terukur (Svelto, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Δν_ST adalah linewidth fundamental ideal dalam hertz (Hz), h = 6,62607015 × 10^−34 J s adalah konstanta Planck, ν adalah frekuensi optik dalam hertz (Hz), P_out adalah daya keluaran dalam watt (W), dan Δν_cav adalah FWHM rongga dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δν_ST = (hν/(4πP_out))(Δν_cav)^2. Langkah 1: hitung energi foton hν dan kuadratkan Δν_cav; langkah 2: hitung hν(Δν_cav)^2/(4πP_out), dengan satuan akhir Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil ν = 3,00 × 10^14 Hz, P_out = 1,00 × 10^−3 W, dan Δν_cav = 1,00 × 10^7 Hz; hν = 1,987821045 × 10^−19 J dan Δν_ST = (1,987821045 × 10^−19 × 1,00 × 10^14)/(4π × 1,00 × 10^−3) = 1,5813 × 10^−3 Hz. Latihan: jika P_out menjadi 2,00 mW dengan parameter lain tetap, hitung Δν_ST (Jawaban: 7,9067 × 10^−4 Hz).</p>
  <h4>Batas Cakupan</h4><p>Rumus dibatasi pada bentuk ideal dengan asumsi dan konvensi linewidth rongga yang dinyatakan, tanpa menghitung koreksi medium aktif atau derau teknis; tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menghubungkan linewidth dengan koherensi temporal pada Subbab B sebelum beralih ke koherensi spasial pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memasukkan Δν_cav dalam MHz tanpa mengubahnya ke Hz, sehingga hasil linewidth salah sebesar faktor 10^12 karena linewidth rongga dikuadratkan.</p>
  </details>
  <details>
  <summary><h3>D. Koherensi spasial transversal dan percobaan celah ganda Young</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai visibilitas interferensi Young untuk mengukur korelasi kompleks medan pada dua titik transversal berjarak tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak antarfrinji dan memperoleh besar koherensi spasial dari visibilitas pada intensitas celah yang sama.</p>
  <h4>Poin bahasan</h4><p>Untuk dua celah dengan intensitas sama, visibilitas frinji V = (I_max − I_min)/(I_max + I_min) sama dengan besar koherensi spasial ternormalisasi |g^(1)(r_1,r_2)|. Dalam pendekatan sudut kecil, jarak antarfrinji adalah β = λD/d, dengan λ panjang gelombang, D jarak bidang celah ke layar, dan d jarak antarpusat celah (Saleh &amp; Teich, 2019, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>V adalah visibilitas tanpa satuan, I_max dan I_min adalah intensitas maksimum dan minimum dalam W m^−2, g^(1)(r_1,r_2) adalah koherensi spasial ternormalisasi tanpa satuan, β adalah jarak antarfrinji dalam meter (m), λ adalah panjang gelombang dalam meter (m), D adalah jarak layar dalam meter (m), dan d adalah jarak antarpusat celah dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>V = (I_max − I_min)/(I_max + I_min) = |g^(1)(r_1,r_2)| untuk intensitas celah sama; β = λD/d. Langkah 1: hitung V dari intensitas maksimum dan minimum untuk menentukan besar koherensi; langkah 2: masukkan λ, D, dan d dalam satuan meter ke rumus β.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 600 nm = 6,00 × 10^−7 m, D = 2,00 m, dan d = 0,500 mm = 5,00 × 10^−4 m, β = (6,00 × 10^−7 × 2,00)/(5,00 × 10^−4) = 2,40 × 10^−3 m = 2,40 mm. Jika I_max = 19,0 dan I_min = 1,00 dalam satuan intensitas yang sama, V = 18,0/20,0 = 0,900; latihan: hitung V untuk I_max = 9,00 dan I_min = 1,00 (Jawaban: 0,800).</p>
  <h4>Batas Cakupan</h4><p>Hubungan visibilitas dengan |g^(1)| mengasumsikan intensitas kedua celah sama dan interferensi teramati dalam kondisi stabil; tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan konsep korelasi pada Subbab A dalam ruang dan menjadi dasar perbandingan sumber pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan visibilitas dengan |g^(1)| saat intensitas kedua celah tidak sama, sebab ketaksamaan intensitas menurunkan visibilitas maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa berkas laser jauh lebih koheren dari lampu termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan koherensi laser dan lampu termal melalui lebar spektrum, ukuran sumber, serta mode transversal, tanpa menganggap semua laser memiliki koherensi sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan secara kuantitatif bagaimana lebar garis dan ukuran sudut sumber memengaruhi koherensi temporal dan spasial.</p>
  <h4>Poin bahasan</h4><p>Laser yang berosilasi pada satu mode longitudinal dengan linewidth sempit cenderung memiliki waktu koherensi panjang, sedangkan emisi termal yang menjumlahkan banyak frekuensi memiliki korelasi temporal yang cepat menurun. Secara spasial, sumber tak koheren berukuran sudut lebih besar umumnya menghasilkan daerah koherensi transversal lebih kecil; laser bermode transversal tunggal dapat memiliki koherensi spasial tinggi, tetapi tidak semua berkas laser memenuhi kondisi itu (Saleh &amp; Teich, 2019, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Δν adalah lebar spektrum dalam hertz (Hz), τ_c adalah waktu koherensi dalam sekon (s), a adalah lebar sumber seragam dalam meter (m), R adalah jarak sumber ke bidang pengamatan dalam meter (m), λ adalah panjang gelombang dalam meter (m), dan ℓ_c adalah skala koherensi transversal dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sumber garis seragam dengan lebar a, pendekatan medan jauh memberi |g^(1)(d)| = |sinc(πad/(λR))| dan skala karakteristik ℓ_c ≈ λR/a. Langkah 1: samakan seluruh panjang a, d, λ, dan R dalam meter; langkah 2: hitung ℓ_c = λR/a sebagai skala transversal, bukan batas koherensi yang tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lampu termal dengan a = 1,00 mm = 1,00 × 10^−3 m, R = 1,00 m, dan λ = 500 nm = 5,00 × 10^−7 m, ℓ_c ≈ (5,00 × 10^−7 × 1,00)/(1,00 × 10^−3) = 5,00 × 10^−4 m = 0,500 mm. Latihan: jika a menjadi 2,00 mm dengan R dan λ tetap, tentukan ℓ_c (Jawaban: 0,250 mm).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini memakai model sumber garis seragam untuk skala koherensi spasial dan tidak menyatakan bahwa seluruh laser selalu koheren sempurna; tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum hubungan temporal Subbab A sampai C dan spasial Subbab D melalui perbandingan sumber cahaya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyatakan lampu termal tidak memiliki koherensi sama sekali, padahal koherensinya terbatas dan ditentukan antara lain oleh ukuran sumber serta pita spektrumnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Operasi Mode Tunggal dan Seleksi Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persaingan mode, filter frekuensi, seleksi mode transversal, dan penekanan gelombang berdiri pada tingkat prinsip, tanpa menguraikan rancangan lengkap laser tertentu.</p>
  <details>
  <summary><h3>A. Mekanisme persaingan mode dan pembakaran lubang spasial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana saturasi penguatan mengubah persaingan antarmode longitudinal dan bagaimana pola gelombang berdiri dapat menyisakan variasi penguatan sepanjang medium aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak frekuensi antarmode longitudinal dan menjelaskan mengapa saturasi penguatan yang bergantung posisi dapat mendukung lebih dari satu mode.</p>
  <h4>Poin bahasan</h4><p>Jarak bebas spektral resonator linear dengan panjang optik nL adalah Δν = c/(2nL), sedangkan persaingan mode ditentukan oleh penguatan bersaturasi dan rugi rongga. Pada gelombang berdiri, intensitas memiliki simpul dan perut sehingga penguatan lebih banyak terdeplesi di sekitar perut daripada simpul, membentuk pembakaran lubang spasial. (Saleh &amp; Teich, 2019, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>Δν adalah jarak bebas spektral dalam hertz (Hz), c adalah laju cahaya dalam vakum sebesar 299.792.458 m/s, n adalah indeks bias tanpa satuan, dan L adalah panjang resonator dalam meter (m); pembakaran lubang spasial adalah deplesi penguatan yang tidak seragam secara posisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δν = c/(2nL). Langkah 1: hitung panjang optik nL; langkah 2: bagi c dengan 2nL untuk memperoleh Δν.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk resonator linear di udara dengan L = 0,300 m dan n = 1,000, Δν = 299.792.458/(2 × 1,000 × 0,300) = 499.654.096,7 Hz, atau 499,654 MHz. Latihan: jika L = 0,600 m dan n = 1,000, tentukan Δν (Jawaban: 249.827.048,3 Hz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas persaingan mode dan distribusi penguatan secara umum, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang pemilihan frekuensi menggunakan etalon intrarongga.</p>
  <h4>Kesalahan umum</h4><p>Menganggap saturasi penguatan selalu menghapus semua mode selain mode terkuat mengabaikan pembakaran lubang spasial pada pola gelombang berdiri.</p>
  </details>
  <details>
  <summary><h3>B. Etalon Fabry-Perot intrarongga sebagai penyaring frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas resonansi dan jarak bebas spektral etalon yang ditempatkan di dalam rongga untuk memberi rugi berbeda pada frekuensi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan panjang gelombang resonansi etalon dan menghitung jarak bebas spektralnya dari indeks bias serta jarak antarmuka.</p>
  <h4>Poin bahasan</h4><p>Untuk datang tegak lurus, resonansi transmisi etalon terjadi saat 2nd = mλ, dengan d sebagai jarak antarmuka dan m sebagai orde bulat. Jarak bebas spektralnya dalam frekuensi adalah c/(2nd), sehingga etalon dapat membedakan mode rongga yang berada di dalam pita transmisinya. (Saleh &amp; Teich, 2019, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>d adalah jarak antarmuka etalon dalam meter (m), n adalah indeks bias medium di antara antarmuka tanpa satuan, m adalah orde resonansi bilangan bulat, λ adalah panjang gelombang dalam vakum dalam meter (m), dan Δν adalah jarak bebas spektral dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>2nd = mλ dan Δν = c/(2nd). Langkah 1: gunakan 2nd = mλ untuk mencari orde atau panjang gelombang resonansi; langkah 2: gunakan Δν = c/(2nd) untuk memperoleh jarak bebas spektral.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk etalon dengan d = 1,000 mm dan n = 1,500, pada λ = 600,0 nm ordenya m = 2nd/λ = (2 × 1,500 × 1,000 × 10⁻³)/(600,0 × 10⁻⁹) = 5.000; jarak bebas spektralnya Δν = 299.792.458/(2 × 1,500 × 1,000 × 10⁻³) = 99.930.819.333,3 Hz. Latihan: untuk etalon yang sama, hitung orde pada λ = 500,0 nm (Jawaban: 6.000).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kondisi resonansi etalon dan seleksi frekuensi secara umum, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan konsep persaingan mode pada subbab A dan mendahului seleksi panjang gelombang dengan kisi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus Δν = c/(2d) tanpa faktor indeks bias n menghasilkan jarak bebas spektral yang keliru untuk etalon bermedium.</p>
  </details>
  <details>
  <summary><h3>C. Cermin kisi difraksi Littrow untuk penyetelan panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemilihan panjang gelombang dengan kisi difraksi yang dipasang dalam geometri Littrow sehingga berkas orde pertama kembali ke arah sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut Littrow dari kerapatan garis kisi dan panjang gelombang sasaran menggunakan persamaan kisi.</p>
  <h4>Poin bahasan</h4><p>Dalam geometri Littrow, untuk orde m dan jarak antar-garis kisi d, kondisi difraksi balik adalah mλ = 2d sin θ, dengan θ sudut terhadap normal kisi. Perubahan sudut kisi mengubah panjang gelombang yang memenuhi kondisi balik dan dengan demikian mengubah frekuensi yang mendapat umpan balik rongga. (Saleh &amp; Teich, 2019, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah orde difraksi bilangan bulat, λ adalah panjang gelombang dalam vakum dalam meter (m), d adalah jarak antar-garis kisi dalam meter (m), dan θ adalah sudut Littrow terhadap normal kisi dalam derajat atau radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>mλ = 2d sin θ dan d = 1/σ, dengan σ kerapatan garis per meter. Langkah 1: hitung d dari kebalikan kerapatan garis σ; langkah 2: hitung θ = arcsin(mλ/(2d)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kisi 1.200 garis/mm, d = 1/(1.200 × 10³) = 8,333333 × 10⁻⁷ m; untuk λ = 600 nm dan m = 1, θ = arcsin(600 × 10⁻⁹/(2 × 8,333333 × 10⁻⁷)) = arcsin(0,36) = 21,10°. Latihan: hitung sudut Littrow orde pertama untuk λ = 500 nm dengan kisi yang sama (Jawaban: 17,46°).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas hubungan sudut kisi dan panjang gelombang secara umum, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan penyaringan frekuensi pada subbab B dan diikuti pembahasan seleksi mode transversal pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kerapatan garis secara langsung sebagai d, alih-alih mengambil kebalikannya, membuat dimensi dan sudut hasil perhitungan salah.</p>
  </details>
  <details>
  <summary><h3>D. Celah apertur intrarongga untuk memaksa operasi TEM₀₀</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan penggunaan apertur untuk memberi rugi difraksi lebih besar pada mode transversal berorde tinggi daripada pada mode TEM₀₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fraksi daya Gaussian TEM₀₀ yang lolos apertur bundar dari jari-jari apertur dan jari-jari berkas.</p>
  <h4>Poin bahasan</h4><p>Untuk profil intensitas Gaussian TEM₀₀, intensitas radial sebanding dengan exp(−2r²/w²), dengan w sebagai jari-jari berkas pada intensitas 1/e². Fraksi daya yang lolos apertur bundar berjari-jari a adalah 1 − exp(−2a²/w²), sedangkan mode berorde lebih tinggi umumnya mengalami rugi difraksi berbeda. (Saleh &amp; Teich, 2019, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>a adalah jari-jari apertur dalam meter (m), w adalah jari-jari berkas Gaussian pada intensitas 1/e² dalam meter (m), r adalah jarak radial dari sumbu dalam meter (m), dan T adalah fraksi daya yang lolos tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = 1 − exp(−2a²/w²). Langkah 1: hitung rasio tak berdimensi 2a²/w²; langkah 2: hitung 1 − exp(−2a²/w²) untuk memperoleh fraksi daya yang lolos.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 0,500 mm dan w = 0,250 mm, T = 1 − exp[−2(0,500)²/(0,250)²] = 1 − exp(−8) = 0,9996645374, atau 99,96645374%. Latihan: jika a = w = 0,250 mm, hitung daya lolos (Jawaban: T = 1 − exp(−2) = 0,8646647168, atau 86,46647168%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penyaringan spasial oleh apertur secara umum, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi seleksi frekuensi pada subbab C dengan seleksi mode transversal dan mendahului laser cincin pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyebut apertur yang meloloskan sebagian besar daya TEM₀₀ sebagai jaminan operasi TEM₀₀ mengabaikan rugi relatif mode transversal lain dan kondisi penguatannya.</p>
  </details>
  <details>
  <summary><h3>E. Laser cincin untuk menekan gelombang berdiri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana perambatan satu arah dalam rongga cincin mengurangi pembentukan pola gelombang berdiri dan pembakaran lubang spasial yang menyertainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak bebas spektral rongga cincin dan membandingkannya dengan rongga linear yang memiliki panjang lintasan optik sama.</p>
  <h4>Poin bahasan</h4><p>Pada rongga cincin dengan panjang lintasan geometris total L dan indeks bias n, jarak bebas spektralnya adalah c/(nL), karena satu putaran penuh mengembalikan medan ke fase yang sama. Perambatan satu arah menghasilkan gelombang berjalan, sehingga pola simpul dan perut gelombang berdiri di medium aktif dapat ditekan dibandingkan rongga linear. (Saleh &amp; Teich, 2019, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang lintasan geometris satu putaran dalam meter (m), n adalah indeks bias tanpa satuan, c adalah laju cahaya dalam vakum dalam meter per sekon (m/s), dan Δν adalah jarak bebas spektral dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δν = c/(nL). Langkah 1: hitung panjang lintasan optik nL untuk satu putaran; langkah 2: bagi c dengan nL untuk memperoleh Δν.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rongga cincin dengan L = 0,600 m dan n = 1,500, Δν = 299.792.458/(1,500 × 0,600) = 333.102.731,1 Hz, atau 333,103 MHz. Rongga linear dengan panjang lintasan geometris yang sama memiliki Δν = 299.792.458/(2 × 1,500 × 0,600) = 166.551.365,6 Hz. Latihan: hitung Δν rongga cincin dengan L = 0,300 m dan n = 1,000 (Jawaban: 999.308.193,3 Hz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip rongga cincin dan penekanan gelombang berdiri, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menghubungkan pembakaran lubang spasial pada subbab A dengan strategi rongga yang menekan pola gelombang berdiri.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Δν = c/(2nL) untuk rongga cincin memasukkan faktor dua yang hanya berlaku pada resonator linear dengan panjang L sebagai jarak ant cermin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Q-Switching: Membangkitkan Pulsa Energi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyimpanan energi pada inversi populasi dan pelepasannya melalui pengendalian faktor kualitas rongga, serta batas perkiraan kinerja dan penggunaan pulsa Q-switched tanpa menguraikan rancangan laser tertentu.</p>
  <details>
  <summary><h3>A. Prinsip penyimpanan energi inversi lalu pelepasan cepat Q tinggi</h3></summary>
  <p><strong>Catatan:</strong> Penghalang rugi rongga menunda osilasi sehingga energi tersimpan sebagai inversi populasi, lalu rugi diturunkan untuk menghasilkan pelepasan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi inversi tersimpan dari selisih populasi, volume aktif, dan panjang gelombang.</p>
  <h4>Poin bahasan</h4><p>Saat rugi rongga dibuat besar, osilasi laser tertahan sementara pemompaan membangun inversi populasi. Setelah rugi diturunkan dan penguatan melampaui ambang, energi tersimpan dapat dilepaskan dalam pulsa singkat. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Q adalah faktor kualitas tak berdimensi, ω adalah frekuensi sudut dalam rad s⁻¹, τph adalah umur foton dalam s, ΔN adalah selisih populasi inversi dalam m⁻³, V adalah volume aktif dalam m³, h adalah konstanta Planck dalam J s, c adalah laju cahaya dalam m s⁻¹, dan λ adalah panjang gelombang dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_simpan ≈ ΔN V hc/λ dan Q = ωτph. Langkah 1: hitung jumlah eksitasi bersih ΔN V; langkah 2: kalikan jumlah itu dengan energi foton hc/λ untuk memperoleh E_simpan dalam joule.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ΔN = 2,00 × 10²³ m⁻³, V = 1,00 × 10⁻⁶ m³, dan λ = 1,064 × 10⁻⁶ m, E_simpan ≈ (2,00 × 10¹⁷)(6,62607015 × 10⁻³⁴)(299792458)/(1,064 × 10⁻⁶) = 0,03732 J. Jawaban: energi inversi tersimpan sekitar 37,3 mJ; latihan: jika ΔN menjadi 1,00 × 10²³ m⁻³ dengan V dan λ tetap, berapa E_simpan? (Jawaban: 0,01866 J.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada prinsip energi inversi dan faktor kualitas, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab berikutnya tentang cara aktif mengubah rugi rongga.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Q tinggi berarti rugi rongga besar, padahal Q tinggi menandakan rugi relatif rendah dan umur foton relatif panjang.</p>
  </details>
  <details>
  <summary><h3>B. Q-switch aktif: elektro-optik (Pockels cell) dan akusto-optik</h3></summary>
  <p><strong>Catatan:</strong> Q-switch aktif mengubah rugi rongga dengan kendali listrik pada sel Pockels atau kendali difraksi melalui gelombang akustik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu lintas akustik pada apertur tertentu dan membedakannya dari pensaklaran elektro-optik.</p>
  <h4>Poin bahasan</h4><p>Sel Pockels menggunakan efek elektro-optik untuk mengubah polarisasi cahaya, lalu polarizer dapat menjadikan perubahan tersebut sebagai perubahan rugi rongga. Modulator akusto-optik menggunakan gelombang suara untuk mendifraksikan cahaya keluar dari lintasan resonator saat rugi tinggi, kemudian mengurangi difraksi untuk membuka rongga. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Pockels cell adalah kristal elektro-optik yang birefringensinya berubah oleh medan listrik; modulator akusto-optik adalah medium dengan indeks bias termodulasi gelombang suara; d adalah lebar lintasan akustik dalam m, v_a adalah kecepatan suara dalam medium dalam m s⁻¹, dan t_a adalah waktu lintas akustik dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_a = d/v_a. Langkah 1: ubah d ke meter; langkah 2: bagi d dengan v_a untuk memperoleh skala waktu lintas akustik, bukan waktu respons universal perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = 5,00 mm = 5,00 × 10⁻³ m dan v_a = 4,00 × 10³ m s⁻¹, t_a = (5,00 × 10⁻³)/(4,00 × 10³) = 1,25 × 10⁻⁶ s = 1,25 μs. Jawaban: skala waktu lintas akustiknya 1,25 μs; latihan: jika d = 2,00 mm dan v_a tetap, berapa t_a? (Jawaban: 0,500 μs.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan mekanisme dan skala waktu pensaklaran, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan prinsip penyimpanan pada subbab sebelumnya dan mendahului pembahasan Q-switch pasif.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan waktu lintas akustik dengan lebar pulsa keluaran, padahal keduanya ditentukan oleh proses fisik yang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Q-switch pasif menggunakan saturable absorber</h3></summary>
  <p><strong>Catatan:</strong> Saturable absorber menyerap kuat pada intensitas rendah dan menjadi lebih transparan saat fluensinya meningkat, sehingga dapat memicu pelepasan pulsa tanpa kendali listrik eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung transmisi absorber dalam model saturasi eksponensial sederhana untuk fluensi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Absorber yang dapat dijenuhkan mengurangi rugi rongga pada intensitas rendah dan mengalami pemutihan ketika intensitas cahaya meningkat. Dalam model ideal sederhana, transmisi bertambah terhadap fluensi, sedangkan rugi tak jenuh dan dinamika pemulihan material membatasi penerapan model tersebut. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah transmisi daya tak berdimensi, T₀ adalah transmisi awal tak berdimensi, F adalah fluensi dalam J m⁻², dan F_sat adalah fluensi saturasi dalam J m⁻²; model mengabaikan rugi tak jenuh tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>T(F) = 1 − (1 − T₀) exp(−F/F_sat). Langkah 1: hitung rasio tak berdimensi F/F_sat; langkah 2: substitusikan rasio itu ke eksponensial untuk memperoleh T.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T₀ = 0,100 dan F = 2F_sat, T = 1 − (1 − 0,100)exp(−2) = 1 − 0,9(0,1353352832) = 0,8781982451. Jawaban: transmisi modelnya 0,878, atau 87,8%; latihan: untuk F = F_sat dengan T₀ sama, berapa transmisi? (Jawaban: 0,6689, atau 66,9%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas model transmisi saturasi sederhana, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi metode aktif pada subbab sebelumnya dan menyiapkan dasar kuantitatif untuk menaksir pulsa pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap absorber tetap memiliki transmisi awal setelah tersaturasi, padahal model ini memprediksi transmisi meningkat saat fluensi naik.</p>
  </details>
  <details>
  <summary><h3>D. Perkiraan daya puncak dan lebar pulsa nanodetik Q-switched</h3></summary>
  <p><strong>Catatan:</strong> Energi pulsa dan bentuk temporal menentukan hubungan antara lebar pulsa nanodetik dan daya puncak, yang dapat jauh melampaui daya rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya puncak pulsa Gaussian dari energi pulsa dan lebar penuh pada setengah maksimum.</p>
  <h4>Poin bahasan</h4><p>Untuk pulsa Gaussian dengan lebar penuh pada setengah maksimum τ_FWHM, energi pulsa adalah E_p = 1,064 P_p τ_FWHM, dengan P_p sebagai daya puncak. Karena faktor bentuk bergantung pada profil temporal, pembagian E_p/τ_FWHM tanpa faktor bentuk hanya memberi perkiraan skala, bukan nilai puncak Gaussian yang tepat. (Saleh &amp; Teich, 2019, Ch. 16)</p>
  <h4>Definisi &amp; notasi</h4><p>E_p adalah energi pulsa dalam J, P_p adalah daya puncak dalam W, τ_FWHM adalah lebar penuh pada setengah maksimum dalam s, dan faktor 1,064 adalah faktor bentuk Gaussian untuk definisi lebar tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_p = E_p/(1,064τ_FWHM). Langkah 1: ubah τ_FWHM ke sekon; langkah 2: bagi E_p dengan hasil kali 1,064τ_FWHM untuk mendapatkan P_p dalam watt.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_p = 5,00 mJ = 5,00 × 10⁻³ J dan τ_FWHM = 10,0 ns = 1,00 × 10⁻⁸ s, P_p = (5,00 × 10⁻³)/(1,064 × 1,00 × 10⁻⁸) = 469924,812 W. Jawaban: daya puncaknya sekitar 4,70 × 10⁵ W atau 470 kW; latihan: berapa P_p untuk E_p = 2,00 mJ dan τ_FWHM = 10,0 ns? (Jawaban: 188 kW.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memperkirakan daya dari energi dan bentuk pulsa, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan konsep pelepasan energi dari subbab A sampai C dan mendahului penerapan pulsa pada penandaan, lidar, serta ablasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan energi pulsa dibagi lebar FWHM sebagai daya puncak Gaussian tanpa memasukkan faktor bentuk 1,064.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi praktis pada penandaan, lidar, dan ablasi material</h3></summary>
  <p><strong>Catatan:</strong> Pulsa Q-switched berguna ketika energi terkonsentrasi dalam durasi singkat, tetapi hasil proses ditentukan pula oleh ukuran berkas dan respons bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fluensi pada bidang sasaran dari energi pulsa dan diameter berkas berbentuk lingkaran.</p>
  <h4>Poin bahasan</h4><p>Pada penandaan dan ablasi, fluensi serta durasi pulsa membantu memperkirakan intensitas paparan dan respons permukaan, tetapi ambang proses bergantung pada material dan kondisi penyinaran. Pada lidar, pulsa singkat membantu menentukan waktu tempuh; untuk pantulan satu arah, jarak R diperoleh dari R = ct/(2n), dengan t sebagai waktu pulang-pergi dan n sebagai indeks bias lintasan. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah fluensi dalam J m⁻², E_p adalah energi pulsa dalam J, A adalah luas berkas dalam m², d adalah diameter berkas dalam m, I adalah intensitas rata-rata selama pulsa dalam W m⁻², t adalah waktu pulang-pergi dalam s, dan n adalah indeks bias tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = E_p/A dan A = π(d/2)²; untuk pulsa dengan profil dianggap seragam sepanjang durasi τ, I ≈ F/τ. Langkah 1: hitung luas lingkaran dari diameter; langkah 2: bagi energi pulsa dengan luas untuk memperoleh fluensi, lalu bagi fluensi dengan τ jika intensitas rata-rata selama pulsa diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_p = 1,00 mJ = 1,00 × 10⁻³ J dan d = 100 μm = 1,00 × 10⁻⁴ m, A = π(5,00 × 10⁻⁵)² = 7,853981634 × 10⁻⁹ m² dan F = 1,00 × 10⁻³/A = 127323,9545 J m⁻² = 12,73239545 J cm⁻². Jika τ = 10,0 ns dan profil dianggap seragam, I ≈ 1,273239545 × 10¹³ W m⁻²; latihan: berapa fluensi untuk energi 0,500 mJ pada diameter sama? (Jawaban: 6,36620 J cm⁻².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi aplikasi pada hubungan energi, fluensi, durasi, dan waktu tempuh, bukan rincian konstruksi laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan taksiran daya dan durasi pada subbab sebelumnya untuk menafsirkan penggunaan pulsa.</p>
  <h4>Kesalahan umum</h4><p>Menyebut fluensi hasil hitung sebagai jaminan ablasi, padahal ambang ablasi bergantung pada bahan, panjang gelombang, durasi, dan kondisi permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Mode-Locking: Membangkitkan Pulsa Ultracepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan dan propagasi pulsa ultracepat melalui penguncian fasa mode longitudinal, dengan batas pada hubungan spektral, mekanisme penguncian, dispersi, dan laju pengulangan tanpa menguraikan rancangan laser tertentu.</p>
  <details>
  <summary><h3>A. Penyelarasan fasa antar banyak mode longitudinal sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah bagaimana beda fasa yang tetap antar-mode longitudinal menghasilkan interferensi konstruktif berkala dalam waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan syarat penguncian fasa dan menghitung jarak waktu antarpulsa dari jarak frekuensi mode.</p>
  <h4>Poin bahasan</h4><p>Medan total dapat ditulis sebagai penjumlahan mode dengan frekuensi ν_q = ν_0 + qΔν_mode; ketika fasa relatifnya tetap, komponen-komponen tersebut membentuk deret pulsa periodik. Untuk resonator linear, jarak mode ideal Δν_mode = c/(2nL), sehingga periodenya adalah 1/Δν_mode. (Svelto, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>ν_q adalah frekuensi mode ke-q dalam Hz; Δν_mode adalah jarak frekuensi antar-mode dalam Hz; φ_q adalah fasa mode dalam radian; c adalah laju cahaya dalam vakum dalam m s⁻¹; n adalah indeks bias efektif tanpa satuan; L adalah panjang optik satu arah resonator dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>E(t) = Σ_q A_q cos(2πν_q t + φ_q); untuk fasa terkunci, φ_q = φ_0 + qφ_1 dan T_rep = 1/Δν_mode. Langkah 1: tentukan Δν_mode dari parameter resonator. Langkah 2: hitung T_rep = 1/Δν_mode.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Δν_mode = 250 MHz, maka T_rep = 1/(250 × 10⁶ Hz) = 4,00 × 10⁻⁹ s = 4,00 ns. Latihan: berapakah T_rep jika Δν_mode = 500 MHz? (Jawaban: 2,00 ns.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada prinsip interferensi mode dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang batas lebar pulsa akibat lebar pita gain.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fasa semua mode harus bernilai sama, padahal syarat pentingnya adalah beda fasa antarmode tetap.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan lebar pulsa τ_p terhadap lebar pita gain Δν</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah batas bandwidth yang tersedia bagi pembentukan pulsa dan hubungan waktu-frekuensi untuk profil pulsa Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas bawah lebar pulsa Gaussian dari lebar pita frekuensi yang tersedia dan membedakan batas itu dari lebar pita gain aktual.</p>
  <h4>Poin bahasan</h4><p>Untuk pulsa Gaussian transform-limited, hasil kali lebar penuh pada setengah maksimum (FWHM) memenuhi Δt_FWHM Δν_FWHM = 0,441. Lebar pita gain menyediakan rentang frekuensi yang dapat berosilasi, tetapi lebar pita efektif yang benar-benar terkunci dapat lebih sempit daripada lebar pita gain. (Svelto, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>τ_p adalah lebar pulsa intensitas FWHM dalam s; Δν_FWHM adalah lebar spektral FWHM dalam Hz; Δν_gain adalah lebar pita gain dalam Hz; 0,441 adalah hasil kali waktu-bandwidth untuk pulsa Gaussian transform-limited.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ_p Δν_FWHM = 0,441, sehingga τ_p,min = 0,441/Δν_FWHM. Langkah 1: konversikan lebar pita ke Hz. Langkah 2: bagi 0,441 dengan lebar pita untuk memperoleh τ_p,min dalam s.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lebar pita efektif Gaussian 10,0 THz = 1,00 × 10¹³ Hz, τ_p,min = 0,441/(1,00 × 10¹³ Hz) = 4,41 × 10⁻¹⁴ s = 44,1 fs. Latihan: hitung batas lebar pulsa untuk 20,0 THz. (Jawaban: 22,05 fs.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas batas waktu-bandwidth untuk profil Gaussian dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan menyiapkan pembahasan mekanisme penguncian aktif maupun pasif pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lebar pita gain sebagai Δν_FWHM efektif tanpa memeriksa apakah seluruh rentang gain benar-benar ikut terkunci fasa.</p>
  </details>
  <details>
  <summary><h3>C. Mode-locking aktif vs pasif (Kerr-lens mode locking)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbedaan penguncian yang digerakkan modulasi eksternal dan penguncian pasif berbasis respons intensitas, termasuk efek lensa Kerr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan mekanisme aktif dan pasif serta mengidentifikasi bagaimana lensa Kerr dapat memberi preferensi pada pulsa berintensitas tinggi.</p>
  <h4>Poin bahasan</h4><p>Mode-locking aktif menggunakan modulator yang digerakkan pada frekuensi terkait jarak mode resonator, sedangkan mode-locking pasif memanfaatkan elemen dengan respons transmisi atau rugi yang bergantung pada intensitas. Pada Kerr-lens mode locking, indeks bias nonlinier n = n₀ + n₂I menghasilkan fokus diri bergantung intensitas yang, bersama seleksi apertur efektif, dapat mengurangi rugi relatif bagi pulsa intensitas tinggi. (Svelto, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Mode-locking aktif adalah penguncian fasa dengan modulasi eksternal; mode-locking pasif adalah penguncian melalui respons optik bergantung intensitas; n₀ adalah indeks bias linear tanpa satuan; n₂ adalah indeks bias nonlinier dalam m² W⁻¹; I adalah intensitas dalam W m⁻².</p>
  <h4>Rumus &amp; prosedur</h4><p>n = n₀ + n₂I dan Δn = n₂I. Langkah 1: hitung perubahan indeks Δn dari n₂ dan I. Langkah 2: masukkan Δn ke n untuk memperoleh indeks bias pada intensitas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n₂ = 3,0 × 10⁻²⁰ m² W⁻¹ dan I = 1,0 × 10¹⁴ W m⁻², Δn = 3,0 × 10⁻⁶; jika n₀ = 1,500000, maka n = 1,500003. Latihan: tentukan Δn jika intensitasnya 2,0 × 10¹⁴ W m⁻² dengan n₂ sama. (Jawaban: 6,0 × 10⁻⁶.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan prinsip mekanisme penguncian dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti batas bandwidth pada subbab B dan mengantar ke pengaruh dispersi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan Kerr-lens mode locking dengan penyerap jenuh, padahal mekanisme Kerr berasal dari indeks bias yang bergantung intensitas.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh dispersi kecepatan grup (GVD) pada pulsa femtodetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perubahan lebar pulsa Gaussian akibat dispersi kecepatan grup selama propagasi melalui medium dispersif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pelebaran pulsa Gaussian dari durasi awal, dispersi terintegrasi, dan jarak rambat.</p>
  <h4>Poin bahasan</h4><p>Dispersi kecepatan grup dinyatakan oleh β₂ = d²β/dω² dan memiliki satuan s² m⁻¹; nilainya mengubah fase spektral komponen pulsa dan dapat memperlebar pulsa femtodetik. Untuk pulsa Gaussian transform-limited dengan lebar intensitas FWHM τ₀, lebar setelah menempuh medium dengan dispersi terintegrasi β₂L adalah τ_out = τ₀√[1 + (4 ln 2 β₂L/τ₀²)²]. (Agrawal, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>β₂ adalah parameter dispersi kecepatan grup dalam s² m⁻¹; L adalah panjang medium dalam m; τ₀ adalah lebar pulsa awal FWHM dalam s; τ_out adalah lebar pulsa keluaran FWHM dalam s; β₂L adalah dispersi terintegrasi dalam s².</p>
  <h4>Rumus &amp; prosedur</h4><p>τ_out = τ₀√[1 + (4 ln 2 β₂L/τ₀²)²]. Langkah 1: samakan satuan τ₀² dan β₂L, lalu hitung x = 4 ln 2 β₂L/τ₀². Langkah 2: hitung τ_out = τ₀√(1 + x²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τ₀ = 100 fs dan β₂L = 1000 fs², x = 4 ln 2 × 1000/10000 = 0,277258872; maka τ_out = 100√(1 + 0,277258872²) fs = 103,77 fs. Latihan: jika β₂L = 0 fs², tentukan τ_out. (Jawaban: 100 fs.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada pelebaran pulsa Gaussian oleh GVD orde kedua dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembahasan mekanisme mode-locking pada subbab C dan mendahului penentuan laju pengulangan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan β₂ dalam s² m⁻¹ langsung sebagai β₂L tanpa mengalikan panjang rambat L.</p>
  </details>
  <details>
  <summary><h3>E. Laju pengulangan pulsa f_rep = c / 2nL</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah hubungan antara panjang resonator linear, indeks bias efektif, dan frekuensi pengulangan deret pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju pengulangan dan periode pulsa dari panjang optik satu arah resonator linear.</p>
  <h4>Poin bahasan</h4><p>Untuk resonator linear dengan panjang optik satu arah nL, waktu pulang-pergi adalah 2nL/c, sehingga frekuensi pengulangan pulsa ideal adalah f_rep = c/(2nL). Dalam resonator berisi beberapa bagian medium, nL harus diganti dengan panjang optik total satu arah, yaitu jumlah hasil kali indeks bias dan panjang tiap bagian. (Svelto, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>f_rep adalah laju pengulangan dalam Hz; c = 299 792 458 m s⁻¹ adalah laju cahaya dalam vakum; n adalah indeks bias efektif tanpa satuan; L adalah panjang optik satu arah resonator dalam m; T_rep adalah periode pengulangan dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_rep = c/(2nL) dan T_rep = 1/f_rep = 2nL/c. Langkah 1: hitung panjang optik satu arah nL. Langkah 2: hitung f_rep dengan membagi c oleh 2nL.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 1,50 dan L = 1,00 m, f_rep = 299 792 458/(2 × 1,50 × 1,00) Hz = 99 930 819,3 Hz = 99,9308193 MHz; T_rep = 10,007 ns. Latihan: hitung f_rep untuk n = 1,00 dan L = 0,75 m. (Jawaban: 199 861 638,7 Hz atau 199,861639 MHz.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memakai model resonator linear ideal dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian dari penyelarasan mode pada subbab A hingga dampak dispersi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor dua pada resonator linear dengan memakai waktu lintasan satu arah, bukan waktu pulang-pergi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Amplified Spontaneous Emission (ASE) dan Derau Laser</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pembangkitan dan dampak ASE serta derau intensitas dan fasa pada laser, termasuk pengurangan ASE di jalur optik tanpa menguraikan rancangan laser tertentu.</p>
  <details>
  <summary><h3>A. Mekanisme Penguatan Emisi Spontan Tanpa Umpan Balik Rongga</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana emisi spontan yang merambat di medium berpenguatan dapat diperkuat sepanjang lintasan tanpa resonator yang mengembalikan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya ASE keluaran dari penguatan seragam dan sumber spontan per satuan panjang.</p>
  <h4>Poin bahasan</h4><p>Tanpa umpan balik rongga, foton spontan yang bergerak searah dengan arah rambat dapat mengalami penguatan melalui emisi terstimulasi selama melintasi medium aktif. Untuk penguatan bersih konstan dan sumber spontan seragam, daya ASE bertambah secara eksponensial terhadap panjang medium. (Svelto, 2010, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>P_ASE adalah daya ASE keluaran dalam watt (W), s adalah sumber daya spontan efektif per satuan panjang dalam watt per meter (W m⁻¹), g adalah koefisien penguatan bersih dalam meter pangkat minus satu (m⁻¹), dan L adalah panjang medium dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_ASE(L) = (s/g)[exp(gL) − 1]. Langkah 1: hitung penguatan sepanjang medium, gL. Langkah 2: masukkan gL dan s/g ke persamaan untuk memperoleh P_ASE.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk s = 1,00 × 10⁻⁶ W m⁻¹, g = 2,00 m⁻¹, dan L = 0,500 m, diperoleh gL = 1,00 dan P_ASE = (1,00 × 10⁻⁶/2,00)(e¹ − 1) = 8,591 × 10⁻⁷ W. Latihan: jika L menjadi 1,00 m dengan s dan g tetap, berapa P_ASE? (Jawaban: 3,195 × 10⁻⁶ W.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi Subbab 14.2 yang membahas pengaruh ASE terhadap inversi populasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ASE memerlukan umpan balik rongga adalah keliru karena penguatan dapat terjadi pada lintasan satu arah tanpa resonator.</p>
  </details>
  <details>
  <summary><h3>B. Dampak ASE terhadap Penipisan Inversi Populasi Medium</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan kontribusi fluks foton ASE terhadap laju transisi terstimulasi dan berkurangnya populasi tingkat atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan populasi tingkat atas keadaan tunak dari laju pemompaan, umur hidup, dan fluks foton ASE.</p>
  <h4>Poin bahasan</h4><p>Foton ASE dapat memicu emisi terstimulasi sehingga mengurangi populasi tingkat atas, sekalipun tidak ada medan laser berosilasi di dalam rongga. Dalam model dua tingkat sederhana, laju transisi terstimulasi per atom sebanding dengan penampang emisi dan fluks foton. (Svelto, 2010, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>N₂ adalah densitas populasi tingkat atas dalam meter pangkat minus tiga (m⁻³), R_p adalah laju pemompaan volumetrik dalam meter pangkat minus tiga per detik (m⁻³ s⁻¹), τ adalah umur hidup tingkat atas dalam sekon (s), σ_e adalah penampang emisi dalam meter persegi (m²), dan Φ_ASE adalah fluks foton ASE dalam foton per meter persegi per sekon (m⁻² s⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada keadaan tunak, N₂ = R_p/[1/τ + σ_eΦ_ASE]. Langkah 1: hitung laju kehilangan total, 1/τ + σ_eΦ_ASE. Langkah 2: bagi R_p dengan laju kehilangan total untuk memperoleh N₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R_p = 1,00 × 10²² m⁻³ s⁻¹, τ = 1,00 × 10⁻³ s, σ_e = 2,00 × 10⁻²⁰ m², dan Φ_ASE = 1,00 × 10²² m⁻² s⁻¹, laju kehilangan total = 1,20 × 10³ s⁻¹ dan N₂ = 8,333 × 10¹⁸ m⁻³. Latihan: berapa N₂ jika Φ_ASE = 0 dan parameter lain tetap? (Jawaban: 1,00 × 10¹⁹ m⁻³.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan mekanisme ASE pada Subbab 14.1 dan mendasari pembahasan derau intensitas pada Subbab 14.3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku σ_eΦ_ASE dalam persamaan laju akan melebihkan populasi tingkat atas ketika fluks ASE tidak nol.</p>
  </details>
  <details>
  <summary><h3>C. Derau Intensitas Relatif (RIN) pada Laser Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan RIN sebagai ukuran spektral fluktuasi intensitas relatif terhadap daya rata-rata laser kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah RIN dan lebar pita pengukuran menjadi simpangan baku fluktuasi daya dengan asumsi spektrum datar.</p>
  <h4>Poin bahasan</h4><p>RIN menyatakan rapat spektral daya fluktuasi intensitas yang dinormalisasi terhadap kuadrat daya rata-rata, dengan satuan Hz⁻¹. Untuk RIN konstan pada lebar pita pengukuran B, varians relatif diperoleh dengan mengintegrasikan RIN pada lebar pita tersebut. (Svelto, 2010, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>RIN adalah rapat spektral derau intensitas relatif dalam Hz⁻¹, S_I adalah rapat spektral fluktuasi daya dalam W² Hz⁻¹, Ī adalah daya rata-rata dalam watt (W), B adalah lebar pita dalam hertz (Hz), dan σ_I adalah simpangan baku fluktuasi daya dalam watt (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>RIN = S_I/Ī² dan σ_I = Ī√(RIN × B) untuk RIN datar pada pita B. Langkah 1: ubah nilai RIN dalam dBc/Hz menjadi satuan linear dengan 10^(RIN_dBc/Hz ÷ 10). Langkah 2: kalikan RIN linear dengan B, ambil akar kuadrat, lalu kalikan dengan Ī.</p>
  <h4>Contoh &amp; latihan</h4><p>Laser memiliki Ī = 10,0 mW, RIN = −150 dBc/Hz, dan B = 1,00 MHz. RIN linear = 10⁻¹⁵ Hz⁻¹, sehingga σ_I = 0,0100 W × √(10⁻¹⁵ × 1,00 × 10⁶) = 3,162 × 10⁻⁷ W = 0,3162 µW. Latihan: berapa fluktuasi relatif RMS pada B = 1,00 MHz dengan RIN sama? (Jawaban: 3,162 × 10⁻⁵.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini beralih dari penipisan populasi pada Subbab 14.2 ke derau intensitas, lalu diikuti pembahasan derau fasa pada Subbab 14.4.</p>
  <h4>Kesalahan umum</h4><p>Nilai RIN dalam dBc/Hz tidak boleh langsung dikalikan dengan lebar pita karena harus dikonversi ke satuan linear terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Derau Fasa Kuantum dan Kaitannya dengan Kestabilan Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan difusi fasa akibat derau kuantum dengan lebar garis spektrum dan kestabilan frekuensi laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung varians fasa selama waktu tertentu dan lebar garis Lorentzian dari koefisien difusi fasa yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Fluktuasi kuantum pada medan laser dapat menyebabkan fasa mengalami difusi acak, sehingga fase optik makin tidak pasti seiring waktu. Untuk difusi fasa Wiener dengan koefisien Dφ, varians perubahan fasa tumbuh linier terhadap waktu dan menghasilkan lebar garis Lorentzian yang terkait dengan kestabilan frekuensi. (Svelto, 2010, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>φ adalah fasa dalam radian (rad), Dφ adalah koefisien difusi fasa dalam rad² s⁻¹, t adalah waktu dalam sekon (s), dan Δν adalah lebar garis Lorentzian frekuensi penuh pada setengah maksimum dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>⟨[φ(t) − φ(0)]²⟩ = 2Dφt dan Δν = Dφ/π. Langkah 1: kalikan 2Dφ dengan waktu t untuk mendapatkan varians fasa. Langkah 2: bagi Dφ dengan π untuk memperoleh lebar garis dalam hertz.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Dφ = 314,159 rad² s⁻¹ dan t = 1,00 ms, varians perubahan fasa = 2 × 314,159 × 0,00100 = 0,628318 rad², sedangkan Δν = 314,159/π = 100,000 Hz. Latihan: berapa varians fasa setelah 2,00 ms dengan Dφ sama? (Jawaban: 1,256636 rad².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan pembahasan derau laser pada Subbab 14.3 dan mendahului pengurangan ASE pada Subbab 14.5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan Dφ dengan lebar garis Δν tanpa faktor π menghasilkan satuan atau nilai lebar garis yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Pengurangan ASE Menggunakan Isolator Optik dan Filter</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengurangan ASE yang merambat balik atau berada di luar pita spektral yang diinginkan menggunakan isolator dan filter optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya ASE keluaran setelah penyaringan spektral dan atenuasi isolator berdasarkan asumsi spektrum datar.</p>
  <h4>Poin bahasan</h4><p>Isolator optik meredam cahaya yang merambat berlawanan arah dengan arah transmisi yang diizinkan, sehingga membantu membatasi umpan balik optik ke sumber. Filter optik mengurangi komponen di luar pita lolosnya, tetapi tidak menghilangkan ASE yang berada di dalam pita tersebut. (Svelto, 2010, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>P_in adalah daya ASE sebelum komponen optik dalam watt (W), Δλ_in adalah lebar pita spektrum awal dalam nanometer (nm), Δλ_f adalah lebar pita filter dalam nanometer (nm), A_iso adalah atenuasi isolator dalam desibel (dB), dan P_out adalah daya sesudah filter serta isolator dalam watt (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk spektrum datar dan filter ideal, P_out = P_in(Δλ_f/Δλ_in)10^(−A_iso/10). Langkah 1: hitung fraksi daya yang lolos filter, Δλ_f/Δλ_in. Langkah 2: kalikan fraksi tersebut dengan P_in dan faktor transmisi isolator 10^(−A_iso/10).</p>
  <h4>Contoh &amp; latihan</h4><p>ASE datar sebesar 1,00 mW pada lebar pita 10,0 nm melewati filter ideal selebar 1,00 nm dan isolator dengan atenuasi 30,0 dB. Fraksi lolos filter = 0,100 dan faktor transmisi isolator = 0,00100, sehingga P_out = 1,00 mW × 0,100 × 0,00100 = 0,100 µW. Latihan: berapa P_out jika atenuasi isolator menjadi 20,0 dB dengan parameter lain tetap? (Jawaban: 1,00 µW.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 14 dengan teknik penanganan ASE setelah mekanisme, penipisan populasi, serta derau intensitas dan fasa pada Subbab 14.1 sampai 14.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap filter atau isolator dapat menghapus seluruh ASE adalah keliru karena keduanya hanya meredam komponen sesuai respons spektral atau arah rambatnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Metode Pemompaan (Pumping) Laser</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memasok energi ke medium aktif, membandingkan jalur optik dan elektrik, serta menilai penyerapan dan pembuangan panas tanpa menguraikan konstruksi laser tertentu.</p>
  <details>
  <summary><h3>A. Pemompaan optik: lampu kilat (flashlamp) vs dioda laser</h3></summary>
  <p><strong>Catatan:</strong> Uraian membandingkan lampu kilat dan dioda laser berdasarkan efisiensi konversi listrik-ke-optik, kecocokan spektral dengan serapan medium, dan kestabilan daya pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya optik pompa dari daya listrik dan efisiensi sumber, lalu membandingkan energi pompa yang tersedia pada dua sumber.</p>
  <h4>Poin bahasan</h4><p>Lampu kilat umumnya menghasilkan spektrum lebar dan pulsa berintensitas tinggi, sedangkan dioda laser dapat menghasilkan emisi berpita sempit yang dipilih agar berimpit dengan pita serapan medium aktif. Daya optik pompa dihitung dari hasil kali daya listrik masukan dan efisiensi konversi sumber, tetapi daya yang benar-benar diserap juga bergantung pada geometri serta spektrum serapan medium (Svelto, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>P_el adalah daya listrik masukan dalam watt (W), η_s adalah efisiensi konversi sumber tanpa satuan, dan P_opt adalah daya optik keluaran sumber dalam watt (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_opt = η_s P_el. Langkah 1: ubah efisiensi persen menjadi pecahan desimal; langkah 2: kalikan pecahan itu dengan P_el untuk memperoleh P_opt.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P_el = 100 W, lampu kilat dengan η_s = 0,40 menghasilkan P_opt = 0,40 × 100 = 40 W, sedangkan dioda laser dengan η_s = 0,50 menghasilkan P_opt = 0,50 × 100 = 50 W. Latihan: berapa daya optik dioda dengan efisiensi 0,45 dan masukan 80 W? (Jawaban: 36 W.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan prinsip dan kinerja sumber pompa, bukan rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mendahului A.2 yang mengukur kecocokan spektrum pompa dengan serapan dan membahas rugi energi kuantum.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya listrik masukan sama dengan daya optik pompa mengabaikan rugi konversi pada sumber.</p>
  </details>
  <details>
  <summary><h3>B. 2 Efisiensi tumpang tindih spektrum dan kuantum (quantum defect)</h3></summary>
  <p><strong>Catatan:</strong> Uraian membedakan efisiensi tumpang tindih spektrum dari rugi energi kuantum antara foton pompa dan foton laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung quantum defect dari panjang gelombang pompa dan laser serta menjelaskan mengapa tumpang tindih spektral memengaruhi penyerapan pompa.</p>
  <h4>Poin bahasan</h4><p>Tumpang tindih spektral menyatakan bagian distribusi spektrum pompa yang berada pada wilayah serapan medium aktif dan dapat dinyatakan sebagai integral hasil kali spektrum pompa ternormalisasi dengan respons serapan ternormalisasi. Untuk satu foton pompa yang menghasilkan paling banyak satu foton laser, fraksi energi minimum yang tidak menjadi energi foton laser adalah quantum defect, yaitu 1 − λ_p/λ_L ketika λ_L lebih panjang daripada λ_p (Svelto, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>λ_p adalah panjang gelombang pompa dan λ_L adalah panjang gelombang laser, keduanya dalam meter (m) atau nanometer (nm); δ_q adalah quantum defect, fraksi tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ_q = 1 − λ_p/λ_L. Langkah 1: nyatakan kedua panjang gelombang dalam satuan yang sama; langkah 2: hitung rasionya λ_p/λ_L lalu kurangkan hasilnya dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ_p = 808 nm dan λ_L = 1064 nm, δ_q = 1 − 808/1064 = 1 − 0,7593984962 = 0,2406015038, atau 24,06015038%. Latihan: hitung δ_q untuk λ_p = 980 nm dan λ_L = 1550 nm. (Jawaban: 0,3677419355 atau 36,77419355%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada tumpang tindih spektrum dan neraca energi foton, bukan rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A dan mendahului A.3 tentang pemompaan elektrik melalui pelepasan gas dan injeksi pembawa muatan.</p>
  <h4>Kesalahan umum</h4><p>Quantum defect bukan ukuran tumpang tindih spektrum; nilainya berasal dari selisih energi foton pompa dan laser untuk panjang gelombang yang ditetapkan.</p>
  </details>
  <details>
  <summary><h3>C. 3 Pemompaan elektrik: pelepasan gas dan injeksi semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Uraian membandingkan pemindahan energi melalui tumbukan pada pelepasan gas dengan injeksi elektron dan hole pada semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya listrik pelepasan gas dari tegangan dan arus serta laju injeksi pembawa dari arus listrik.</p>
  <h4>Poin bahasan</h4><p>Pada pelepasan gas, medan listrik mempercepat elektron yang kemudian mentransfer energi melalui tumbukan dengan spesies dalam gas; daya listrik masukan ditentukan oleh tegangan dan arus. Pada injeksi semikonduktor, arus memasok pembawa muatan ke daerah aktif, dengan laju muatan elementer yang melintasi sambungan sebesar I/e dalam satuan per detik (Agrawal, 2021, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>V adalah tegangan dalam volt (V), I adalah arus dalam ampere (A), P_el adalah daya listrik dalam watt (W), e = 1,602176634 × 10⁻¹⁹ coulomb (C), dan Ṅ adalah laju muatan elementer per detik (s⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_el = VI dan Ṅ = I/e. Langkah 1: hitung daya dengan mengalikan V dan I; langkah 2: untuk arus injeksi, bagi I dalam ampere dengan e dalam coulomb untuk memperoleh laju per detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelepasan gas pada V = 500 V dan I = 0,200 A menerima P_el = 500 × 0,200 = 100 W; arus injeksi I = 0,200 A setara dengan Ṅ = 0,200/(1,602176634 × 10⁻¹⁹) = 1,248301 × 10¹⁸ s⁻¹ muatan elementer. Latihan: hitung daya pada V = 300 V dan I = 0,150 A. (Jawaban: 45 W.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menguraikan mekanisme pemompaan elektrik secara umum, bukan rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A.2 dan mendahului A.4 tentang pengaruh geometri pemompaan ujung dan samping terhadap penyerapan.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan tegangan dengan arus menghasilkan daya listrik masukan, bukan langsung daya optik laser keluaran.</p>
  </details>
  <details>
  <summary><h3>D. 4 Geometri pemompaan ujung (end-pumped) vs samping (side-pumped)</h3></summary>
  <p><strong>Catatan:</strong> Uraian membandingkan arah rambat pompa terhadap sumbu resonator dan dampaknya pada distribusi penyerapan dalam medium aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fraksi daya pompa yang diserap sepanjang lintasan dengan hukum Beer-Lambert dan menghubungkan hasilnya dengan panjang lintasan geometris.</p>
  <h4>Poin bahasan</h4><p>Pada pemompaan ujung, pompa masuk sejajar atau hampir sejajar dengan sumbu medium aktif, sedangkan pada pemompaan samping pompa masuk melintang terhadap sumbu tersebut. Dalam medium homogen dengan koefisien serapan konstan, fraksi daya yang terserap meningkat terhadap hasil kali koefisien serapan dan panjang lintasan optik (Saleh &amp; Teich, 2019, Ch. 16).</p>
  <h4>Definisi &amp; notasi</h4><p>P_in adalah daya pompa yang memasuki lintasan dalam watt (W), P_out adalah daya yang lolos dalam watt (W), α adalah koefisien serapan dalam m⁻¹, dan L adalah panjang lintasan dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_out/P_in = exp(−αL) dan f_abs = 1 − exp(−αL). Langkah 1: hitung hasil kali tak berdimensi αL; langkah 2: hitung exp(−αL), lalu kurangkan hasilnya dari 1 untuk memperoleh fraksi terserap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α = 500 m⁻¹ dan L = 0,010 m, αL = 5 dan f_abs = 1 − exp(−5) = 0,9932620530, yaitu 99,32620530%. Latihan: hitung f_abs untuk α = 200 m⁻¹ dan L = 0,005 m. (Jawaban: 1 − exp(−1) = 0,6321205588 atau 63,21205588%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada geometri lintasan dan hukum serapan, bukan rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A.3 dan mendahului A.5 tentang pelepasan panas dari energi pompa yang tidak dikonversi menjadi keluaran laser.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lintasan pompa sama panjang pada geometri ujung dan samping dapat menghasilkan perkiraan penyerapan yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. 5 Manajemen panas akibat pembuangan energi tak terkonversi</h3></summary>
  <p><strong>Catatan:</strong> Uraian menautkan neraca daya pompa dan keluaran optik dengan beban panas yang harus dialirkan keluar dari medium aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya panas dari daya pompa yang diserap dan daya optik laser yang keluar pada kondisi tunak.</p>
  <h4>Poin bahasan</h4><p>Dalam neraca daya tunak, energi pompa yang diserap tetapi tidak keluar sebagai radiasi laser menjadi panas atau kanal nonradiasi lain yang akhirnya berkontribusi pada beban termal sistem. Perkiraan dasar panas adalah selisih antara daya pompa terserap dan daya optik laser yang dihasilkan, dengan asumsi tidak ada kanal keluaran energi lain yang diperhitungkan (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>P_abs adalah daya pompa terserap dalam watt (W), P_L adalah daya optik laser keluaran dalam watt (W), dan P_heat adalah daya panas dalam watt (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_heat = P_abs − P_L. Langkah 1: tentukan P_abs dari daya pompa yang benar-benar diserap; langkah 2: kurangi P_L dari P_abs untuk memperoleh beban panas perkiraan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P_abs = 60 W dan P_L = 24 W, maka P_heat = 60 − 24 = 36 W. Latihan: jika P_abs = 75 W dan P_L = 30 W, berapa P_heat? (Jawaban: 45 W.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada neraca daya termal dasar, bukan rincian konstruksi laser tertentu yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A.4 dan menutup Bab 15 setelah pembahasan penyerapan pompa menurut geometri lintasan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daya listrik total sumber sebagai P_abs tanpa mengurangi rugi sumber dan daya pompa yang tidak terserap akan melebihkan perkiraan panas medium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengukuran Karakteristik Berkas dan Kesalahan Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pengukuran profil, energi, daya, dan spektrum berkas laser serta pembedaan interpretasi lebar garis dan ambang osilasi, tanpa membahas rancangan laser tertentu.</p>
  <details>
  <summary><h3>A. Pengukuran profil berkas dengan knife-edge dan kamera CCD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara memperoleh profil intensitas melintang dari pemindaian tepi pisau atau citra kamera CCD yang telah dikalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jari-jari berkas Gaussian dari data transmisi knife-edge dan mengidentifikasi dua syarat kalibrasi citra CCD.</p>
  <h4>Poin bahasan</h4><p>Untuk berkas Gaussian dengan intensitas I(x)=I₀ exp(−2x²/w²), fraksi daya yang lolos tepi pisau pada posisi x adalah T(x)=0,5[1+erf(√2 x/w)]. Pada citra CCD, ukuran piksel harus dikonversi ke panjang fisik dan respons kamera dikoreksi sebelum menafsirkan intensitas sebagai profil berkas (Saleh &amp; Teich, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>I adalah intensitas dalam W·m⁻², I₀ intensitas puncak, x posisi tepi dalam m, w jari-jari berkas pada intensitas 1/e² dalam m, T fraksi daya tanpa satuan, dan erf fungsi galat.</p>
  <h4>Rumus &amp; prosedur</h4><p>T(x)=0,5[1+erf(√2 x/w)]; langkah 1: ukur daya lolos P(x) pada beberapa posisi x dan hitung T=P(x)/Ptotal; langkah 2: sesuaikan data T(x) dengan persamaan untuk memperoleh w.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x=0,250 mm, ukur T=0,8413 untuk profil Gaussian terpusat; karena erf⁻¹(2T−1)=erf⁻¹(0,6826)≈0,7071, w=√2x/0,7071=0,500 mm. Latihan: berapa T pada x=0 untuk berkas yang sama? (Jawaban: 0,5000.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada analisis profil berkas dan kalibrasi detektor, bukan rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan pembahasan pengukuran berkas menuju pengukuran energi pulsa dan daya rata-rata pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lebar penuh pada setengah maksimum sebagai diameter 1/e² menyebabkan ukuran berkas Gaussian salah.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran energi pulsa dan daya rata-rata dengan termopil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pembacaan daya rata-rata termopil dari energi tiap pulsa pada sumber berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah daya rata-rata terukur menjadi energi pulsa dengan frekuensi pengulangan yang diketahui dan menyatakan satuan hasil dengan benar.</p>
  <h4>Poin bahasan</h4><p>Termopil menyerap daya optik dan menghasilkan respons termal yang umumnya merepresentasikan daya rata-rata selama waktu respons alat. Untuk pulsa berulang seragam dengan frekuensi f, energi per pulsa diperoleh dari daya rata-rata dibagi f (Svelto, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Pavg adalah daya rata-rata dalam W, Ep energi per pulsa dalam J, f frekuensi pengulangan dalam Hz, dan τ waktu respons pengukuran dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pavg=fEp sehingga Ep=Pavg/f; langkah 1: ukur Pavg dengan termopil pada kondisi pengulangan stabil; langkah 2: bagi Pavg dengan f dalam Hz untuk memperoleh Ep dalam J.</p>
  <h4>Contoh &amp; latihan</h4><p>Termopil membaca Pavg=0,240 W saat laser berulang pada f=120 Hz; Ep=0,240/120=0,00200 J=2,00 mJ. Latihan: jika Pavg=0,300 W dan f=150 Hz, tentukan Ep. (Jawaban: 0,00200 J atau 2,00 mJ.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas inferensi energi pulsa dari daya rata-rata, bukan rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pengukuran profil pada subbab A dan mendahului pembahasan kesalahan interpretasi lebar garis pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyebut pembacaan 0,240 W pada 120 Hz sebagai energi pulsa adalah salah karena satuannya daya, sedangkan energi pulsanya 2,00 mJ.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan mencampur lebar garis homogen dan Doppler</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pelebaran homogen yang berprofil Lorentz dari pelebaran Doppler yang berprofil Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali bentuk profil kedua mekanisme dan menjelaskan mengapa lebar garis gabungannya tidak boleh dijumlahkan begitu saja.</p>
  <h4>Poin bahasan</h4><p>Pelebaran homogen menghasilkan profil Lorentzian, sedangkan distribusi kecepatan termal menghasilkan profil Doppler Gaussian; gabungannya secara umum adalah profil Voigt. Karena bentuk profil berbeda, penjumlahan langsung kedua FWHM bukan aturan umum untuk memperoleh lebar Voigt (Svelto, 2010, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔνH adalah FWHM homogen dalam Hz, ΔνD adalah FWHM Doppler dalam Hz, ν frekuensi dalam Hz, dan profil Voigt adalah konvolusi profil Lorentzian dengan Gaussian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi FWHM Voigt, ΔνV≈0,5346ΔνH+√(0,2166ΔνH²+ΔνD²); langkah 1: masukkan kedua FWHM dalam satuan Hz; langkah 2: hitung suku akar lalu jumlahkan dengan suku linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ΔνH=10 MHz dan ΔνD=20 MHz, ΔνV≈0,5346(10)+√[0,2166(100)+400]=5,346+20,535=25,881 MHz, bukan 30 MHz. Latihan: hitung estimasi jika ΔνH=0 dan ΔνD=20 MHz. (Jawaban: 20 MHz.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada pembedaan bentuk profil dan estimasi lebar gabungan, bukan rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pengukuran termal pada subbab B dan mendahului pembedaan ambang osilasi dari efisiensi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan FWHM homogen dan Doppler secara langsung mengabaikan konvolusi Lorentzian-Gaussian yang membentuk profil Voigt.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan menyamakan ambang osilasi dengan efisiensi maksimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan syarat tercapainya osilasi laser dari ukuran efisiensi konversi energi atau daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kondisi gain sama dengan rugi total dari efisiensi diferensial yang ditentukan melalui perubahan keluaran terhadap pompa.</p>
  <h4>Poin bahasan</h4><p>Ambang osilasi terjadi ketika gain satu lintasan mengimbangi rugi resonator, sehingga merupakan kondisi awal osilasi, bukan titik definisi efisiensi maksimum. Efisiensi diferensial dapat ditentukan dari kemiringan daya keluaran terhadap daya pompa di atas ambang (Saleh &amp; Teich, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>g adalah koefisien gain dalam m⁻¹, L panjang medium aktif dalam m, R₁ dan R₂ reflektivitas cermin tanpa satuan, dan ηd efisiensi diferensial tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi ambang ideal adalah exp(2gthL)R₁R₂=1; ηd=ΔPout/ΔPpump; langkah 1: tentukan ambang dari kesetaraan gain dan rugi; langkah 2: hitung kemiringan data daya keluaran terhadap daya pompa di atas ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika daya keluaran bertambah dari 0,20 W menjadi 0,50 W saat daya pompa bertambah dari 1,0 W menjadi 2,0 W, ηd=(0,50−0,20)/(2,0−1,0)=0,30 atau 30%. Latihan: jika kenaikan keluaran 0,24 W untuk kenaikan pompa 0,80 W, tentukan ηd. (Jawaban: 0,30 atau 30%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kriteria ambang dan efisiensi diferensial, bukan rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembahasan lebar garis pada subbab C dan mendahului interpretasi spektrum Fabry-Perot pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kondisi gain sama dengan rugi sebagai efisiensi maksimum mencampur syarat osilasi dengan rasio daya keluaran terhadap daya masukan.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi spektrum mode menggunakan scanning Fabry-Perot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan hubungan jarak antarresonansi Fabry-Perot dengan jarak frekuensi longitudinal pada spektrum laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak bebas spektral dari panjang rongga Fabry-Perot dan memakai jarak puncak terukur untuk mengestimasi panjang rongga.</p>
  <h4>Poin bahasan</h4><p>Untuk Fabry-Perot dengan panjang rongga L dan indeks bias n, jarak bebas spektral frekuensi adalah c/(2nL), dengan c kecepatan cahaya di vakum. Puncak berulang pada pemindaian menunjukkan resonansi berjarak periodik, tetapi jarak puncak itu sendiri tidak mengidentifikasi semua sifat mode laser tanpa kalibrasi rentang pemindaian (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>FSR adalah jarak bebas spektral dalam Hz, c=299 792 458 m·s⁻¹, n indeks bias tanpa satuan, L panjang rongga dalam m, dan Δν jarak frekuensi antarpuncak dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>FSR=c/(2nL); langkah 1: hitung FSR dari L dan n atau ukur jarak frekuensi antarpuncak; langkah 2: jika FSR terukur diketahui, hitung L=c/(2nFSR).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L=0,150 m dan n=1,000, FSR=299 792 458/(2×1,000×0,150)=999 308 193,3 Hz, yaitu sekitar 0,9993 GHz. Latihan: tentukan panjang rongga jika FSR=1,50 GHz dan n=1,000. (Jawaban: 0,09993 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas jarak resonansi dan pembacaan spektrum, bukan rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 16 setelah pembahasan ambang dan efisiensi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap puncak pada sapuan sebagai mode laser tanpa memeriksa FSR instrumen dapat membuat jarak mode laser ditafsirkan keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Persamaan Kunci Osilasi Laser</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum persamaan dan prosedur pemeriksaan kuantitatif untuk osilasi laser ideal, tanpa menguraikan rancangan rinci laser HeNe, CO2, atau Nd:YAG yang dibahas di Buku 27.</p>
  <details>
  <summary><h3>A. Kumpulan rumus: Einstein, gain, FSR, Q, threshold, Gaussian, Q-switch</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan relasi emisi terstimulasi, penguatan, resonator, berkas Gaussian, dan pensaklaran-Q dalam satu rujukan persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio koefisien Einstein, gain bersih, FSR, faktor Q, gain ambang, parameter Gaussian, dan skala waktu simpan energi dari besaran yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk rapat energi spektral per satuan frekuensi, koefisien Einstein memenuhi g₁B₁₂ = g₂B₂₁ dan A₂₁/B₂₁ = 8πhν³/c³, sedangkan gain intensitas bersih medium dua aras dapat ditulis g = σₑN₂ − σₐN₁. Untuk rongga linear, FSR = c/(2nL), Q = ωτₚ, gain ambang g_th = αᵢ + ln[1/(R₁R₂)]/(2L), z_R = πw₀²/λ, dan w(z) = w₀√[1+(z/z_R)²]; pelepasan energi Q-switch berlangsung pada skala waktu hidup foton τₚ. (Saleh &amp; Teich, 2019, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>g₁ dan g₂ adalah degenerasi aras tanpa satuan; A₂₁ bersatuan s⁻¹; B₁₂ dan B₂₁ adalah koefisien Einstein; h bersatuan J·s; ν bersatuan Hz; σₑ dan σₐ bersatuan m²; N₁ dan N₂ bersatuan m⁻³; g dan αᵢ bersatuan m⁻¹; FSR bersatuan Hz; c bersatuan m·s⁻¹; n tanpa satuan; L dan z_R bersatuan m; Q tanpa satuan; ω bersatuan rad·s⁻¹; τₚ bersatuan s; R₁ dan R₂ adalah reflektansi tanpa satuan; w dan w₀ adalah jari-jari berkas pada intensitas 1/e² dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan g₁B₁₂ = g₂B₂₁, A₂₁/B₂₁ = 8πhν³/c³, g = σₑN₂ − σₐN₁, FSR = c/(2nL), Q = ωτₚ, g_th = αᵢ + ln[1/(R₁R₂)]/(2L), z_R = πw₀²/λ, dan w(z) = w₀√[1+(z/z_R)²]. Langkah 1: masukkan parameter dengan satuan konsisten, khususnya L dalam m dan ν dalam Hz. Langkah 2: hitung besaran yang diminta dengan rumus terkait dan periksa satuan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rongga udara dengan L = 0,300 m, n = 1,00, dan c = 299 792 458 m·s⁻¹, FSR = c/(2nL) = 499 654 096,7 Hz, atau 499,654 MHz. Latihan: hitung FSR jika panjang rongga 0,600 m dengan parameter lain sama (Jawaban: 249 827 048,3 Hz, atau 249,827 MHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada persamaan umum dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai konsep emisi dan resonator dari bab sebelumnya serta menjadi dasar perbandingan rezim operasi pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan FSR rongga linear c/(2nL) untuk rongga cincin tanpa menyesuaikan panjang lintasan optik penuh menghasilkan jarak mode yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Tabel perbandingan laser kontinu, Q-switched, dan mode-locked</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan tiga rezim operasi berdasarkan bentuk keluaran temporal, daya puncak, dan skala waktu pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan keluaran laser dari bentuk temporalnya dan menghitung daya puncak atau duty cycle berdasarkan energi, laju pengulangan, dan durasi pulsa.</p>
  <h4>Poin bahasan</h4><p>Laser kontinu menghasilkan keluaran yang relatif tidak terputus, Q-switched menghasilkan pulsa berenergi tinggi dengan pembukaan faktor Q rongga, dan mode-locked menghasilkan rangkaian pulsa pendek dengan fase antarmode terkunci. Untuk pulsa berulang dengan energi E_p dan laju pengulangan f_rep, daya rata-rata P_avg = E_pf_rep, sedangkan pendekatan pulsa persegi memberi P_peak ≈ E_p/τ_pulse dan duty cycle D = f_repτ_pulse. (Svelto, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>P_avg dan P_peak bersatuan W; E_p bersatuan J; f_rep bersatuan Hz; τ_pulse bersatuan s; D tanpa satuan; mode kontinu berarti keluaran tidak berupa rangkaian pulsa terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan P_avg = E_pf_rep, P_peak ≈ E_p/τ_pulse, dan D = f_repτ_pulse untuk pulsa persegi. Langkah 1: samakan satuan, lalu hitung E_p = P_avg/f_rep bila daya rata-rata yang diketahui. Langkah 2: hitung P_peak dan D dari durasi pulsa, dengan menyatakan bahwa P_peak adalah pendekatan untuk pulsa persegi.</p>
  <h4>Contoh &amp; latihan</h4><p>Laser Q-switched memiliki P_avg = 1,00 W, f_rep = 1,00 kHz, dan τ_pulse = 20,0 ns; E_p = 1,00/1000 = 1,00 mJ, P_peak ≈ 1,00 mJ/20,0 ns = 50,0 kW, dan D = 1000 × 20,0 × 10⁻⁹ = 2,00 × 10⁻⁵. Latihan: jika durasi pulsa menjadi 10,0 ns dengan daya rata-rata dan laju pengulangan tetap, hitung daya puncak pendekatannya (Jawaban: 100 kW).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini membahas ciri temporal dan hubungan daya umum, bukan rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan persamaan dasar pada Subbab A dan menyiapkan pemilihan kestabilan rongga pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daya puncak dengan daya rata-rata mengabaikan duty cycle dan dapat menghasilkan taksiran daya pulsa yang salah beberapa orde magnitudo.</p>
  </details>
  <details>
  <summary><h3>C. Peta keputusan parameter rongga resonator stabil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan cara menilai kestabilan geometris rongga dua cermin dari panjang rongga dan jari-jari kelengkungan cermin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung parameter g₁ dan g₂ serta memutuskan apakah rongga berada dalam daerah stabil geometris ideal.</p>
  <h4>Poin bahasan</h4><p>Untuk rongga dua cermin dengan jarak L dan jari-jari kelengkungan bertanda R₁ serta R₂, parameter kestabilan adalah g₁ = 1 − L/R₁ dan g₂ = 1 − L/R₂. Rongga stabil geometris ideal jika 0 di bawah g₁g₂ di bawah 1; nilai pada batas 0 atau 1 bersifat marginal dan lebih peka terhadap penyimpangan atau apertur. (Svelto, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>L, R₁, dan R₂ bersatuan m; g₁ dan g₂ tanpa satuan; untuk cermin datar R bernilai tak hingga; tanda R mengikuti konvensi geometri yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan g₁ = 1 − L/R₁, g₂ = 1 − L/R₂, lalu uji 0 di bawah g₁g₂ di bawah 1. Langkah 1: hitung kedua parameter g dengan tanda jari-jari kelengkungan yang konsisten. Langkah 2: kalikan g₁g₂ dan klasifikasikan hasilnya sebagai stabil ideal, marginal, atau tidak stabil menurut batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 0,500 m dan R₁ = R₂ = 1,00 m, g₁ = g₂ = 1 − 0,500/1,00 = 0,500, sehingga g₁g₂ = 0,250 dan rongga stabil geometris ideal. Latihan: untuk L = 0,500 m, R₁ = 0,500 m, dan R₂ = 1,00 m, tentukan klasifikasinya (Jawaban: g₁g₂ = 0, sehingga marginal, bukan stabil ideal).</p>
  <h4>Batas Cakupan</h4><p>Peta ini hanya menilai kestabilan geometris ideal dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai definisi rongga pada Subbab A dan mendukung pemeriksaan kehilangan serta ambang pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil g₁g₂ = 0 sebagai stabil ideal keliru karena nilai itu berada tepat pada batas marginal.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa diagnostik bila laser gagal mencapai ambang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengurutkan pemeriksaan kuantitatif atas gain, kehilangan rongga, dan umpan balik ketika osilasi laser tidak muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung gain ambang dari parameter rongga dan menentukan apakah gain tersedia masih kurang atau pemeriksaan eksperimental berikutnya diperlukan.</p>
  <h4>Poin bahasan</h4><p>Untuk rongga linear dengan reflektansi cermin R₁ dan R₂, panjang medium penguat L, serta kehilangan internal intensitas αᵢ, gain ambang ideal adalah g_th = αᵢ + ln[1/(R₁R₂)]/(2L). Jika gain aktual g₀ kurang dari g_th, periksa secara berurutan gain medium, kehilangan internal, reflektansi efektif, keselarasan rongga, dan kemungkinan salah satuan sebelum menyimpulkan ada kegagalan komponen. (Agrawal, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>g_th dan g₀ bersatuan m⁻¹; αᵢ adalah koefisien kehilangan internal intensitas dalam m⁻¹; R₁ dan R₂ adalah reflektansi daya tanpa satuan; L bersatuan m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan g_th = αᵢ + ln[1/(R₁R₂)]/(2L), lalu bandingkan g₀ dengan g_th. Langkah 1: hitung produk reflektansi dan rugi cermin ln[1/(R₁R₂)]/(2L). Langkah 2: tambahkan αᵢ, bandingkan dengan g₀, lalu periksa kontribusi kehilangan dan gain jika g₀ di bawah g_th.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 0,300 m, R₁ = 0,990, R₂ = 0,950, dan αᵢ = 0,0200 m⁻¹, ln[1/(R₁R₂)]/(2L) = ln(1/0,9405)/0,600 m = 0,10226 m⁻¹, sehingga g_th = 0,12226 m⁻¹. Latihan: jika gain aktual g₀ = 0,110 m⁻¹, apakah ambang tercapai menurut model ini (Jawaban: tidak, karena 0,110 m⁻¹ di bawah 0,12226 m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini terbatas pada logika gain dan kehilangan ambang, bukan rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan rumus ambang pada Subbab A dan hasil kestabilan geometris pada Subbab C sebelum konversi besaran di Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan reflektansi amplitudo sebagai R pada rumus rugi cermin yang mensyaratkan reflektansi daya menyebabkan nilai ambang salah.</p>
  </details>
  <details>
  <summary><h3>E. Konversi satuan radiometrik dan spektroskopi umum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum konversi radiansi spektral dan besaran panjang gelombang atau bilangan gelombang yang sering dipakai dalam pengukuran optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah radiansi spektral per panjang gelombang menjadi per frekuensi dan mengonversi panjang gelombang menjadi frekuensi serta bilangan gelombang tanpa mencampur satuan.</p>
  <h4>Poin bahasan</h4><p>Untuk radiansi spektral, L_ν = L_λ|dλ/dν| = L_λλ²/c ketika L_λ dinyatakan per meter dan L_ν per hertz; faktor turunan ini wajib dipakai agar besaran per interval spektral tetap konsisten. Konversi spektroskopi yang umum adalah ν = c/λ dan bilangan gelombang dalam cm⁻¹, ṽ = 1/λ dengan λ dinyatakan dalam cm. (Saleh &amp; Teich, 2019, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>L_λ bersatuan W·m⁻²·sr⁻¹·m⁻¹; L_ν bersatuan W·m⁻²·sr⁻¹·Hz⁻¹; λ bersatuan m atau cm sesuai rumus; ν bersatuan Hz; ṽ bersatuan cm⁻¹; c = 299 792 458 m·s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan L_ν = L_λλ²/c dengan L_λ per meter, ν = c/λ, dan ṽ = 1/λ dengan λ dalam cm. Langkah 1: ubah panjang gelombang ke m untuk ν dan radiansi spektral ke satuan per meter sebelum menghitung L_ν. Langkah 2: untuk ṽ, ubah panjang gelombang ke cm lalu ambil kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 500,0 nm dan L_λ = 1,000 W·m⁻²·sr⁻¹·nm⁻¹, nilai per meter adalah 1,000 × 10⁹ W·m⁻²·sr⁻¹·m⁻¹, sehingga L_ν = (1,000 × 10⁹)(500,0 × 10⁻⁹)²/(299 792 458) = 8,339102 × 10⁻¹³ W·m⁻²·sr⁻¹·Hz⁻¹; ν = 5,99584916 × 10¹⁴ Hz dan ṽ = 20 000,0 cm⁻¹. Latihan: ubah 1000 nm menjadi bilangan gelombang (Jawaban: 10 000 cm⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mencakup konversi satuan umum dan tidak membahas rincian konstruksi jenis laser spesifik yang dibahas di Buku 27 HeNe/CO2/Nd:YAG.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi parameter yang digunakan pada Subbab A sampai D dan menutup rangkaian ringkasan persamaan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan L_λ dalam W·m⁻²·sr⁻¹·nm⁻¹ langsung ke rumus L_ν tanpa mengubahnya menjadi per meter menimbulkan faktor skala yang salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Laser Gas dan Solid-State (Buku 27)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani model inversi, penguatan, dan resonator yang telah dipelajari dengan parameter desain fisik laser, tanpa menguraikan konstruksi khusus HeNe, CO2, atau Nd:YAG.</p>
  <details>
  <summary><h3>A. Menerapkan teori inversi 4-tingkat ke HeNe, CO2, dan Nd:YAG</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan persamaan laju dan syarat penguatan ambang untuk menafsirkan inversi populasi pada keluarga laser gas dan solid-state, tanpa merinci rancangan perangkat tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung inversi populasi ambang dari rugi rongga, penampang lintang emisi, dan faktor tumpang tindih yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Dalam model 4-tingkat ideal, tingkat bawah transisi laser cepat dikosongkan sehingga inversi efektif mendekati populasi tingkat atas laser. Ambang terjadi saat penguatan modal ΓσₑΔN menyamai rugi intensitas αᵢ, tanpa menganggap parameter ini sama untuk HeNe, CO2, dan Nd:YAG (Svelto, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔN adalah inversi populasi efektif dalam m⁻³, Γ adalah faktor tumpang tindih tanpa satuan, σₑ adalah penampang lintang emisi dalam m², dan αᵢ adalah koefisien rugi intensitas dalam m⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΓσₑΔN_th = αᵢ, sehingga ΔN_th = αᵢ/(Γσₑ). Langkah 1: substitusikan αᵢ = 0,020 m⁻¹, Γ = 0,80, dan σₑ = 3,0 × 10⁻²³ m²; langkah 2: hitung ΔN_th = 0,020/(0,80 × 3,0 × 10⁻²³) = 8,33 × 10²⁰ m⁻³.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: untuk medium hipotetis dengan parameter pada rumus, inversi ambangnya 8,33 × 10²⁰ m⁻³. Latihan: jika αᵢ = 0,012 m⁻¹ dengan Γ dan σₑ tetap, hitung ΔN_th (Jawaban: 5,00 × 10²⁰ m⁻³).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada penerapan model inversi dan syarat ambang, serta tidak membahas rincian konstruksi HeNe, CO2, atau Nd:YAG yang menjadi materi Buku 27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan perangkat matematis Buku 26 dan menyiapkan pemetaan konsep ke parameter fisik pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memakai populasi total tingkat atas sebagai ΔN tanpa mengurangi populasi tingkat bawah transisi.</p>
  </details>
  <details>
  <summary><h3>B. Peta hubungan teori Buku 26 dengan desain fisik Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan besaran teori penguatan, rugi, resonator, dan pemompaan ke parameter desain yang akan dipakai pada Buku 27.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji kestabilan rongga dua cermin dengan menghitung g₁g₂ dari panjang rongga dan jari-jari kelengkungan cermin.</p>
  <h4>Poin bahasan</h4><p>Parameter teori seperti penguatan ambang, rugi, dan panjang rongga menjadi masukan untuk pemilihan konfigurasi resonator, sedangkan rincian desain aktual memerlukan data medium dan komponen. Untuk rongga dua cermin, kestabilan paraaksial diuji dengan 0 di bawah g₁g₂ di bawah 1, dengan gᵢ = 1 − L/Rᵢ (Svelto, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah jarak antarcermin dalam m, R₁ dan R₂ adalah jari-jari kelengkungan cermin dalam m, g₁ dan g₂ adalah parameter kestabilan tanpa satuan, dan g₁g₂ adalah hasil kali kestabilan.</p>
  <h4>Rumus &amp; prosedur</h4><p>g₁g₂ = (1 − L/R₁)(1 − L/R₂), dengan syarat kestabilan 0 di bawah g₁g₂ di bawah 1. Langkah 1: untuk L = 0,20 m, R₁ = 1,00 m, dan R₂ = 0,50 m, hitung g₁ = 0,80 dan g₂ = 0,60; langkah 2: hitung g₁g₂ = 0,48, sehingga rongga berada dalam rentang stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: rongga dengan L = 0,20 m, R₁ = 1,00 m, dan R₂ = 0,50 m memiliki g₁g₂ = 0,48 dan stabil menurut kriteria paraaksial. Latihan: jika R₂ = 0,25 m dengan L dan R₁ tetap, hitung g₁g₂ (Jawaban: 0,16, stabil).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pemetaan besaran teori dan uji kestabilan dasar, bukan rincian konstruksi laser tertentu yang dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti penerapan inversi pada subbab A dan mendahului rangkuman prasyarat matematika serta optika kuantum pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyatakan rongga stabil hanya karena g₁g₂ positif tanpa memeriksa bahwa hasil kalinya kurang dari satu.</p>
  </details>
  <details>
  <summary><h3>C. Rangkuman kesiapan matematika dan optika kuantum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum kompetensi aljabar, satuan, energi foton, dan hubungan frekuensi-panjang gelombang yang diperlukan untuk mengikuti pembahasan laser berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi satu foton dan jumlah foton dalam pulsa dari panjang gelombang dan energi pulsa yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Energi foton ditentukan oleh E = hν = hc/λ, sehingga frekuensi dan panjang gelombang harus merujuk pada medium yang sama ketika indeks bias berpengaruh. Jumlah foton dalam pulsa berenergi E_p adalah N = E_p/E, yang menjadi pemeriksaan dasar konsistensi satuan dan skala energi (Saleh &amp; Teich, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah energi foton dalam J, h = 6,62607015 × 10⁻³⁴ J·s adalah konstanta Planck, c = 299 792 458 m·s⁻¹ adalah laju cahaya di vakum, λ adalah panjang gelombang dalam m, dan N adalah jumlah foton tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ dan N = E_p/E. Langkah 1: untuk λ = 1,00 × 10⁻⁶ m, hitung E = (6,62607015 × 10⁻³⁴)(299 792 458)/(1,00 × 10⁻⁶) = 1,986445857 × 10⁻¹⁹ J; langkah 2: untuk E_p = 1,00 × 10⁻³ J, hitung N = 5,0341 × 10¹⁵ foton.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pulsa 1,00 mJ pada panjang gelombang 1,00 μm berisi sekitar 5,0341 × 10¹⁵ foton. Latihan: hitung energi foton pada λ = 2,00 μm (Jawaban: 9,932229285 × 10⁻²⁰ J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya mengulas prasyarat matematika dan relasi kuantum dasar, bukan teori kuantum lanjutan atau rincian konstruksi laser tertentu dalam Buku 27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti peta teori-desain pada subbab B dan menyiapkan perhitungan proyek simulasi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis spesifik ialah memasukkan panjang gelombang dalam nm ke rumus SI tanpa mengubahnya terlebih dahulu menjadi m.</p>
  </details>
  <details>
  <summary><h3>D. Proyek simulasi resonator ABCD dan efisiensi kemiringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan proyek komputasi untuk menguji matriks resonator paraaksial dan menghitung batas efisiensi kemiringan dari rasio energi foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun matriks ABCD satu lintasan rongga dua cermin dan menghitung efisiensi kemiringan dengan efisiensi konversi diferensial yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Matriks rambat ruang bebas sepanjang L adalah [[1, L], [0, 1]], sedangkan matriks cermin sferis paraaksial berjari-jari R adalah [[1, 0], [−2/R, 1]]. Untuk pompa satu foton ke satu foton keluaran, batas efisiensi kemiringan energi adalah η_s = η_d λ_p/λ_l, dengan η_d efisiensi diferensial yang dinyatakan terpisah (Agrawal, 2021, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>A, B, C, dan D adalah elemen matriks ABCD dengan B dalam m dan C dalam m⁻¹; η_s dan η_d adalah efisiensi tanpa satuan; λ_p adalah panjang gelombang pompa dalam m dan λ_l adalah panjang gelombang keluaran dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>η_s = η_d(hc/λ_l)/(hc/λ_p) = η_dλ_p/λ_l. Langkah 1: untuk λ_p = 808 nm, λ_l = 1064 nm, dan η_d = 0,50, hitung rasio energi foton 808/1064 = 0,7593984962; langkah 2: kalikan dengan 0,50 sehingga η_s = 0,3796992481 atau 37,96992481%.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: dengan parameter di atas, kemiringan keluaran terhadap daya pompa terserap yang diprediksi model ialah 37,96992481%. Latihan: jika η_d = 0,80 pada panjang gelombang yang sama, hitung η_s (Jawaban: 60,75187970%).</p>
  <h4>Batas Cakupan</h4><p>Proyek dibatasi pada simulasi paraaksial dan efisiensi kemiringan ideal berbasis data masukan, bukan perancangan rinci atau konstruksi laser spesifik Buku 27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti rangkuman prasyarat pada subbab C dan mendahului evaluasi penguasaan seluruh materi Buku 26 pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah membalik rasio panjang gelombang, sebab rasio energi foton keluaran terhadap pompa adalah λ_p/λ_l.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 26</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan evaluasi kumulatif atas konsep, penurunan persamaan, penggunaan satuan, dan interpretasi hasil dari seluruh 18 bab Buku 26.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung persentase capaian dari skor berbobot dan menentukan apakah ambang kelulusan 80% tercapai.</p>
  <h4>Poin bahasan</h4><p>Evaluasi kumulatif perlu menguji pemahaman konsep sekaligus kemampuan memakai persamaan dengan satuan yang konsisten, bukan sekadar mengingat definisi. Jika semua butir berbobot sama, persentase capaian dihitung dari jumlah jawaban benar dibagi jumlah seluruh butir, lalu dikalikan 100% (Saleh &amp; Teich, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah persentase capaian dalam %, n adalah jumlah jawaban benar, dan N adalah jumlah seluruh butir evaluasi; keduanya berupa bilangan cacah tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = 100n/N %. Langkah 1: untuk 18 butir dengan 15 jawaban benar, substitusikan n = 15 dan N = 18; langkah 2: hitung S = 100 × 15/18 = 83,333…%, sehingga hasil pembulatan dua desimal adalah 83,33%.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 15 jawaban benar dari 18 butir menghasilkan 83,33% dan melampaui ambang 80%. Latihan: berapa persentase untuk 14 jawaban benar dari 18 butir (Jawaban: 77,78%, belum mencapai ambang).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini mengukur penguasaan materi Buku 26 dan kesiapan memasuki Buku 27, bukan penilaian praktik konstruksi laser tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 18 setelah proyek simulasi pada subbab D dan menjadi gerbang belajar menuju pembahasan fisik Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis dalam penskoran ialah membulatkan jumlah benar sebelum membaginya dengan jumlah butir sehingga persentase akhir berubah.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Saleh, B. E. A., &amp; Teich, M. C. (2019). Fundamentals of Photonics (3rd ed., 2-vol. set). John Wiley &amp; Sons. ISBN 978-1-119-50687-4.</li>
<li>Svelto, O. (2010). Principles of Lasers (5th ed.). Springer. ISBN 978-1-4419-1301-2.</li>
<li>Agrawal, G. P. (2021). Fiber-Optic Communication Systems (5th ed.). John Wiley &amp; Sons. ISBN 978-1-119-73736-0.</li>
<li>Silfvast, W. T. (2004). Laser Fundamentals (2nd ed.). Cambridge University Press. ISBN 978-0-521-54105-3.</li>
</ul>