<h1>Laser Gas dan Laser Solid-State: HeNe, CO2, Nd:YAG</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas fisika, konstruksi, dan operasi laser gas (HeNe 632,8 nm, CO2 10,6 um, Ar+, excimer, N2) serta laser solid-state (Nd:YAG 1064 nm, Ruby, Nd:YVO4, Ti:Sapphire, pengantar fiber laser), pemompaan flashlamp vs dioda, efek lensa termal, penggandaan frekuensi SHG/THG, Q-switching, dan aplikasi industri/pengukuran. Laser dioda semikonduktor dibahas pada Buku 28.</p>

<details>
<summary><h2>Bab 1: Klasifikasi Laser Gas dan Solid-State</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengelompokkan laser HeNe, CO₂, dan Nd:YAG menurut medium aktif, tingkat energi, panjang gelombang, pemompaan, serta karakter keluaran, tanpa menguraikan rancangan rangkaian atau prosedur penyelarasan resonator.</p>
  <details>
  <summary><h3>A. Perbandingan medium aktif gas encer dan kristal padat terdoping</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan medium aktif HeNe dan CO₂ berupa gas bertekanan rendah dengan Nd:YAG berupa kristal YAG yang didoping ion neodimium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi fase medium, spesies aktif, dan cara pembentukan populasi invers untuk ketiga laser dalam tabel perbandingan tiga baris.</p>
  <h4>Poin bahasan</h4><p>Pada HeNe, tumbukan dalam campuran gas memindahkan energi ke atom neon, sedangkan pada CO₂ tumbukan antarmolekul membantu mengisi tingkat vibrasi laser CO₂. Pada Nd:YAG, ion Nd³⁺ berada dalam kisi kristal Y₃Al₅O₁₂ dan menerima energi pompa optik, (Svelto, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Medium aktif adalah bahan tempat transisi laser terjadi; HeNe dan CO₂ memakai campuran gas, sedangkan Nd:YAG memakai kristal padat terdoping; konsentrasi dopan dinyatakan sebagai fraksi atau persen mol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konsentrasi fraksi dopan x = N_d/N_host. Langkah 1: tentukan jumlah ion dopan N_d dan jumlah situs host N_host; langkah 2: hitung x = N_d/N_host dan kalikan 100% untuk memperoleh persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kristal berisi 2,0 × 10²⁰ ion Nd³⁺ dan 1,0 × 10²² situs host, x = 2,0 × 10²⁰/(1,0 × 10²²) = 0,020 = 2,0%. Latihan: berapa x jika N_d = 1,0 × 10²⁰ dan N_host = 5,0 × 10²¹? (Jawaban: 0,020 atau 2,0%).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi perbandingan pada medium aktif dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi Subbab B tentang tingkat energi dan terkait dengan Subbab D tentang metode pemompaan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Nd:YAG sebagai medium gas merupakan kesalahan karena YAG adalah kristal padat yang menjadi host ion Nd³⁺.</p>
  </details>
  <details>
  <summary><h3>B. Skema tingkat energi HeNe, CO₂, dan Nd:YAG</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri tingkat atas dan bawah transisi laser serta peran transfer energi pada tiga medium aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggambar skema tingkat energi sederhana tiap laser dan menandai transisi laser serta proses pengisian tingkat atasnya.</p>
  <h4>Poin bahasan</h4><p>Pada HeNe, transfer energi dari atom helium tereksitasi membantu mengisi tingkat atas neon; pada CO₂, transisi laser utama berasal dari tingkat vibrasi molekul CO₂. Pada Nd:YAG, pemompaan mengisi pita serapan Nd³⁺, diikuti relaksasi menuju tingkat metastabil yang menjadi tingkat atas transisi 1064 nm, (Svelto, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat atas dan bawah adalah keadaan energi transisi laser; energi foton E dinyatakan dalam joule (J), panjang gelombang λ dalam meter (m), konstanta Planck h = 6,62607015 × 10⁻³⁴ J·s, dan c = 299792458 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ. Langkah 1: ubah λ ke meter; langkah 2: substitusikan λ ke rumus untuk memperoleh energi per foton dalam joule.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk transisi Nd:YAG pada 1064 nm, E = (6,62607015 × 10⁻³⁴)(299792458)/(1,064 × 10⁻⁶) = 1,869 × 10⁻¹⁹ J per foton. Latihan: hitung energi foton pada 632,8 nm. (Jawaban: 3,139 × 10⁻¹⁹ J per foton).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas skema tingkat energi secara konseptual dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan klasifikasi medium dari Subbab A dan menyiapkan pembahasan panjang gelombang pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyebut transisi 1064 nm Nd:YAG sebagai transisi langsung dari pita serapan pompa mengabaikan relaksasi menuju tingkat metastabil.</p>
  </details>
  <details>
  <summary><h3>C. Panjang gelombang khas 632,8 nm, 10,6 µm, dan 1064 nm</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan panjang gelombang emisi khas HeNe, CO₂, dan Nd:YAG beserta implikasinya terhadap energi foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengurutkan ketiga panjang gelombang dan menghitung energi fotonnya dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Laser HeNe merah yang umum beroperasi pada 632,8 nm, laser CO₂ pada sekitar 10,6 µm, dan Nd:YAG pada 1064 nm. Karena energi foton berbanding terbalik dengan panjang gelombang, foton CO₂ memiliki energi lebih rendah daripada foton HeNe dan Nd:YAG, (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang gelombang λ adalah jarak spasial satu siklus gelombang elektromagnetik; 1 µm = 10⁻⁶ m dan 1 nm = 10⁻⁹ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ. Langkah 1: konversikan panjang gelombang ke meter; langkah 2: hitung E, lalu bandingkan energi berdasarkan nilai λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk CO₂, 10,6 µm = 1,06 × 10⁻⁵ m, sehingga E = (6,62607015 × 10⁻³⁴)(299792458)/(1,06 × 10⁻⁵) = 1,874 × 10⁻²⁰ J per foton. Latihan: konversikan 1064 nm ke mikrometer. (Jawaban: 1,064 µm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas panjang gelombang emisi laser yang ditetapkan dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan konsep tingkat energi dari Subbab B dan mendukung perbandingan keluaran pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan 10,6 µm dengan 10,6 nm menghasilkan panjang gelombang yang berbeda dengan faktor 1000.</p>
  </details>
  <details>
  <summary><h3>D. Pemompaan elektrik glow discharge dan pemompaan optik flashlamp atau dioda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan cara pemberian energi pada laser gas dan Nd:YAG berdasarkan mekanisme eksitasi medium aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasangkan glow discharge dengan laser gas serta flashlamp atau dioda pompa dengan Nd:YAG dan menjelaskan alur energinya.</p>
  <h4>Poin bahasan</h4><p>Glow discharge menghasilkan elektron dan tumbukan dalam gas yang mengeksitasi spesies terkait pada tabung HeNe atau CO₂. Pada Nd:YAG, flashlamp atau dioda pompa memberi radiasi yang diserap Nd³⁺, lalu relaksasi nonradiasi membantu mengisi tingkat laser atas, (Svelto, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya pompa P_in dan daya keluaran P_out diukur dalam watt (W); efisiensi konversi optik-ke-optik didefinisikan sebagai η = P_out/P_in tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>η = P_out/P_in. Langkah 1: ukur daya optik pompa yang masuk dan daya laser keluaran; langkah 2: bagi P_out dengan P_in dan kalikan 100% untuk persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Nd:YAG menerima daya optik pompa 100 W dan menghasilkan keluaran 20 W, sehingga η = 20/100 = 0,20 = 20%. Latihan: berapa efisiensi jika 150 W pompa menghasilkan 30 W? (Jawaban: 20%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip pemompaan dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan perbedaan medium pada Subbab A dan menjadi masukan bagi perbandingan efisiensi di Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyebut dioda pompa Nd:YAG sebagai medium aktif mencampuradukkan sumber pompa dengan kristal Nd:YAG yang menghasilkan transisi laser.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan daya keluaran, efisiensi, dan kualitas berkas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan karakter keluaran tipikal tanpa menyamakan kelas daya, mode operasi, atau mutu berkas ketiga jenis laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan daya, efisiensi, dan kualitas berkas serta menghitung efisiensi dari data daya yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Laser HeNe umumnya dipakai sebagai sumber berdaya rendah dengan keluaran kontinu dan berkas yang mendekati mode transversal dasar; laser CO₂ dapat menghasilkan daya lebih tinggi, sedangkan Nd:YAG tersedia dalam operasi kontinu maupun pulsa. Nilai efisiensi dan kualitas berkas bergantung pada rancangan, pendinginan, mode, serta cara pengukuran, sehingga perbandingan harus menyebut kondisi operasinya, (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya P adalah energi per waktu dalam watt; efisiensi optik-ke-optik η = P_out/P_in; kualitas berkas M² adalah parameter tanpa satuan dengan nilai ideal 1 untuk berkas Gaussian terbatas difraksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>η = P_out/P_in. Langkah 1: catat P_in dan P_out dalam watt pada kondisi operasi yang sama; langkah 2: hitung rasio dan nyatakan sebagai persen dengan mengalikan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Laser dengan daya masuk 500 W dan keluaran 100 W memiliki η = 100/500 = 0,20 = 20%. Latihan: hitung η untuk P_in = 250 W dan P_out = 50 W. (Jawaban: 20%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan metrik keluaran secara umum dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum konsekuensi pemompaan pada Subbab D dan mendukung penetapan batas buku pada Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa daya keluaran lebih besar selalu berarti kualitas berkas lebih baik adalah keliru karena M² merupakan metrik berbeda dari daya.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 27 terhadap Buku 26 dan Buku 28 (dioda)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas isi Buku 27 agar pembahasan laser gas dan solid-state tidak tumpang tindih dengan buku pendamping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan HeNe, CO₂, Nd:YAG, dan laser dioda ke buku yang tepat berdasarkan medium aktif dan tujuan pembahasan.</p>
  <h4>Poin bahasan</h4><p>Buku 27 memusatkan pembahasan pada laser gas HeNe dan CO₂ serta laser solid-state Nd:YAG, termasuk medium, pemompaan, dan karakter keluaran. Buku 28 menangani laser dioda sebagai sumber semikonduktor dan Buku 26 menangani dasar atau topik pendamping yang ditetapkan dalam seri, (Saleh &amp; Teich, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan buku adalah batas topik yang dibahas; laser gas memakai medium aktif fase gas, laser solid-state memakai medium padat terdoping, dan laser dioda memakai medium aktif semikonduktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah topik khusus Buku 27, N = N_gas + N_solid-state. Langkah 1: hitung kategori laser gas yang dibahas; langkah 2: tambahkan kategori laser solid-state dan pisahkan laser dioda ke Buku 28.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam daftar tiga laser Buku 27, HeNe dan CO₂ termasuk gas, sedangkan Nd:YAG termasuk solid-state, sehingga N = 2 + 1 = 3. Latihan: dari daftar tersebut, berapa laser gas? (Jawaban: 2).</p>
  <h4>Batas Cakupan</h4><p>Buku 27 membatasi pembahasan pada HeNe, CO₂, dan Nd:YAG serta tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 1 dengan merangkum kategori pada Subbab A sampai E dan menetapkan batas terhadap Buku 26 serta Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Mengelompokkan Nd:YAG sebagai laser dioda hanya karena dapat dipompa oleh dioda adalah keliru karena pengelompokan ditentukan oleh medium aktif, bukan sumber pompa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Laser Helium-Neon (HeNe)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada mekanisme eksitasi, garis emisi, penguatan, campuran gas, dan pemilihan polarisasi pada laser HeNe, tanpa menguraikan rancangan laser lain.</p>
  <details>
  <summary><h3>A. Peran atom He sebagai donor energi lewat tumbukan resonan</h3></summary>
  <p><strong>Catatan:</strong> Uraian berfokus pada transfer energi dari atom helium metastabil ke tingkat eksitasi neon melalui tumbukan dalam plasma tabung HeNe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton dari panjang gelombang dan membandingkannya dengan energi eksitasi metastabil helium.</p>
  <h4>Poin bahasan</h4><p>Elektron dalam pelepasan listrik mengeksitasi helium ke keadaan metastabil, lalu tumbukan He* dengan Ne dapat memindahkan energi karena tingkat energi yang terlibat berdekatan. Transfer ini membantu membentuk inversi populasi neon, tetapi besarnya juga bergantung pada populasi metastabil, laju tumbukan, dan kehilangan energi. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>He* adalah atom helium metastabil; Ne* adalah atom neon tereksitasi; E adalah energi dalam joule (J); h = 6,62607015 × 10⁻³⁴ J·s; c = 299792458 m/s; λ adalah panjang gelombang dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Eγ = hc/λ. Langkah 1: ubah λ menjadi meter. Langkah 2: hitung Eγ dengan mengalikan h dan c lalu membagi hasilnya dengan λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 632,8 nm = 6,328 × 10⁻⁷ m, Eγ = (6,62607015 × 10⁻³⁴)(299792458)/(6,328 × 10⁻⁷) = 3,141 × 10⁻¹⁹ J, atau sekitar 1,960 eV. Latihan: hitung Eγ pada 1,15 µm (Jawaban: 1,727 × 10⁻¹⁹ J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas kinetika plasma secara rinci atau fisika laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Tidak ada subbab sebelumnya dalam Bab 2; subbab sesudahnya adalah B tentang transisi emisi HeNe.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi metastabil helium dan tingkat neon harus identik agar transfer resonan dapat berlangsung, padahal kecocokan dekat serta lebar tingkat dan energi translasi tumbukan turut berperan.</p>
  </details>
  <details>
  <summary><h3>B. Transisi utama merah 632,8 nm, inframerah 1,15 µm, dan 3,39 µm</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan tiga garis emisi HeNe berdasarkan panjang gelombang dan energi fotonnya, tanpa menyamakan ketiganya sebagai keluaran yang selalu tersedia pada setiap tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi dan energi foton untuk ketiga panjang gelombang yang disebutkan dengan satuan konsisten.</p>
  <h4>Poin bahasan</h4><p>Garis merah HeNe yang umum adalah 632,8 nm, sedangkan garis inframerah yang dikenal berada di sekitar 1,15 µm dan 3,39 µm. Panjang gelombang tersebut terkait dengan transisi neon yang berbeda, dan keluaran aktual bergantung pada seleksi resonator serta penguatan relatif tiap transisi. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>ν adalah frekuensi dalam hertz (Hz); λ adalah panjang gelombang dalam meter (m); Eγ adalah energi foton dalam joule (J); h dan c masing-masing konstanta Planck dan laju cahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>ν = c/λ dan Eγ = hν. Langkah 1: konversi panjang gelombang ke meter lalu hitung ν. Langkah 2: kalikan ν dengan h untuk memperoleh Eγ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 3,39 µm = 3,39 × 10⁻⁶ m, ν = 299792458/(3,39 × 10⁻⁶) = 8,843 × 10¹³ Hz dan Eγ = (6,62607015 × 10⁻³⁴)(8,843 × 10¹³) = 5,859 × 10⁻²⁰ J. Latihan: hitung frekuensi garis 632,8 nm (Jawaban: 4,738 × 10¹⁴ Hz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas tiga garis HeNe yang ditetapkan, bukan rincian spektrum laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab sebelumnya adalah A tentang transfer energi tumbukan; subbab sesudahnya adalah C tentang diameter kapiler dan gain.</p>
  <h4>Kesalahan umum</h4><p>Menyebut 1,15 µm dan 3,39 µm sebagai keluaran inframerah yang pasti muncul bersamaan dengan garis 632,8 nm tanpa memperhitungkan seleksi resonator dan kondisi gain.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh diameter kapiler tabung terhadap gain sinyal kecil</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan menautkan diameter kapiler dengan luas permukaan terhadap volume, kehilangan difusi, dan penguatan sinyal kecil dalam model yang dinyatakan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung gain intensitas sinyal kecil dari koefisien gain dan panjang lintasan, serta membandingkan laju kehilangan difusi untuk dua diameter.</p>
  <h4>Poin bahasan</h4><p>Untuk medium seragam yang belum jenuh, intensitas sinyal memenuhi I(L) = I(0)exp(g₀L), dengan g₀ sebagai koefisien gain sinyal kecil. Kapiler yang lebih kecil dapat mengubah kerapatan arus dan kehilangan difusi; karena itu diameter tidak menentukan gain secara tunggal dan perlu dinilai bersama tekanan, arus, serta kondisi pelepasan. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>I(0) dan I(L) adalah intensitas dalam W·m⁻²; g₀ adalah koefisien gain dalam m⁻¹; L adalah panjang lintasan dalam m; d adalah diameter kapiler dalam m; D adalah koefisien difusi dalam m²·s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>I(L)/I(0) = exp(g₀L); untuk model difusi silinder, γD ≈ D(2,405/a)² dengan a = d/2. Langkah 1: hitung a dan γD untuk tiap diameter. Langkah 2: hitung faktor intensitas exp(g₀L) secara terpisah, sebab γD bukan koefisien gain.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan D = 0,010 m²·s⁻¹, d = 1,00 mm memberi a = 5,00 × 10⁻⁴ m dan γD ≈ 2,314 × 10⁵ s⁻¹; d = 2,00 mm memberi γD ≈ 5,785 × 10⁴ s⁻¹, tepat seperempatnya menurut model ini. Untuk g₀ = 0,020 m⁻¹ dan L = 3,00 m, I(L)/I(0) = exp(0,060) = 1,0618. Latihan: hitung rasio intensitas untuk g₀ = 0,030 m⁻¹ dan L = 2,00 m (Jawaban: exp(0,060) = 1,0618).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan model gain sinyal kecil dan kehilangan difusi sederhana, bukan simulasi pelepasan gas lengkap atau fisika laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab sebelumnya adalah B tentang panjang gelombang transisi; subbab sesudahnya adalah D tentang rasio tekanan He:Ne.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa memperkecil diameter selalu menaikkan gain, padahal peningkatan kehilangan difusi dan perubahan kondisi pelepasan dapat menurunkan penguatan bersih.</p>
  </details>
  <details>
  <summary><h3>D. Rasio tekanan campuran gas He:Ne (sekitar 5:1 hingga 10:1)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara membaca rasio tekanan parsial helium terhadap neon dan menghitung tekanan masing-masing gas pada tekanan total tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan tekanan parsial He dan Ne dari tekanan total serta rasio campuran yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Campuran tabung HeNe lazim menggunakan tekanan parsial helium beberapa kali tekanan parsial neon; kisaran rasio He:Ne sekitar 5:1 hingga 10:1 merupakan rentang acuan, bukan satu nilai optimum universal. Pada pendekatan gas ideal, tekanan parsial tiap komponen sebanding dengan fraksi molnya pada suhu dan volume yang sama. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>PHe dan PNe adalah tekanan parsial helium dan neon dalam pascal (Pa); Ptot adalah tekanan total dalam Pa; r adalah rasio tak berdimensi PHe/PNe.</p>
  <h4>Rumus &amp; prosedur</h4><p>r = PHe/PNe dan Ptot = PHe + PNe, sehingga PHe = [r/(r+1)]Ptot dan PNe = [1/(r+1)]Ptot. Langkah 1: masukkan r dan Ptot ke persamaan tekanan parsial. Langkah 2: periksa bahwa PHe + PNe = Ptot.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 7 dan Ptot = 600 Pa, PHe = (7/8)(600) = 525 Pa dan PNe = (1/8)(600) = 75 Pa; jumlahnya 600 Pa dan rasionya 7:1. Latihan: hitung tekanan parsial untuk r = 5 dan Ptot = 600 Pa (Jawaban: PHe = 500 Pa dan PNe = 100 Pa).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas rasio tekanan campuran HeNe, bukan rancangan campuran gas laser lain atau fisika laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab sebelumnya adalah C tentang diameter kapiler; subbab sesudahnya adalah E tentang jendela Brewster.</p>
  <h4>Kesalahan umum</h4><p>Membaca rasio He:Ne = 7:1 sebagai tujuh bagian helium ditambah satu bagian neon di atas tekanan total, bukan sebagai perbandingan kedua tekanan parsial.</p>
  </details>
  <details>
  <summary><h3>E. Jendela Brewster untuk polarisasi linier murni berkas HeNe</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan orientasi jendela Brewster pada tabung HeNe dan menghitung sudut datang yang meminimalkan refleksi komponen polarisasi sejajar bidang datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut Brewster dari indeks bias dua medium dan mengidentifikasi orientasi polarisasi yang mendapat refleksi minimum.</p>
  <h4>Poin bahasan</h4><p>Untuk antarmuka dielektrik tanpa absorpsi yang berarti, sudut Brewster memenuhi tan θB = n₂/n₁, dengan θB diukur dari garis normal. Jendela yang ditempatkan pada sudut ini memberi rugi pantul lebih besar pada komponen polarisasi tegak lurus bidang datang, sehingga resonator cenderung memilih polarisasi linier sejajar bidang datang. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>θB adalah sudut Brewster dalam derajat atau radian; n₁ dan n₂ adalah indeks bias tak berdimensi sebelum dan sesudah antarmuka; bidang datang dibentuk oleh berkas datang dan garis normal permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>θB = arctan(n₂/n₁). Langkah 1: tentukan indeks bias kedua medium pada panjang gelombang operasi. Langkah 2: hitung arctan rasio n₂/n₁ dan ukur sudut dari garis normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jendela kaca dengan n₁ = 1,00 (udara) dan n₂ = 1,50, θB = arctan(1,50) = 56,31° dari garis normal. Latihan: hitung sudut Brewster untuk n₂ = 1,45 di udara (Jawaban: 55,41°).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada polarisasi oleh jendela Brewster HeNe dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab sebelumnya adalah D tentang rasio tekanan campuran; subbab ini menutup daftar subbab Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sudut Brewster dari permukaan jendela, bukan dari garis normal, sehingga sudut yang dilaporkan keliru sebesar komplemennya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konstruksi, Mode, dan Stabilitas Laser HeNe</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi resonator HeNe, seleksi dan kestabilan frekuensinya, karakteristik daya, serta penggunaan keluarannya, tanpa menguraikan rancangan laser gas selain HeNe.</p>
  <details>
  <summary><h3>A. Struktur tabung kaca tersegel dan cermin dielektrik berreflektansi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Uraian berfokus pada tabung pelepasan tersegel, susunan cermin, dan syarat penguatan ambang resonator HeNe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung penguatan ambang ideal dari reflektansi kedua cermin dan panjang resonator dengan toleransi pembulatan 0,1%.</p>
  <h4>Poin bahasan</h4><p>Tabung HeNe tersegel memuat campuran helium dan neon bertekanan rendah, sedangkan cermin dielektrik membentuk resonator dan dipilih agar satu cermin menjadi kopler keluaran. Untuk resonator ideal tanpa rugi internal, penguatan intensitas ambang per satuan panjang adalah g_th = ln[1/(R1R2)]/(2L). (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>R1 dan R2 adalah reflektansi intensitas cermin tanpa satuan; L adalah panjang resonator dalam meter; g_th adalah koefisien penguatan intensitas dalam m⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>g_th = ln[1/(R1R2)]/(2L). Langkah 1: kalikan R1 dengan R2 dan hitung ln[1/(R1R2)]. Langkah 2: bagi hasilnya dengan 2L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R1 = 0,999, R2 = 0,990, dan L = 0,300 m, R1R2 = 0,98901 dan ln[1/0,98901] = 0,0110508; maka g_th = 0,0110508/0,600 = 0,0184 m⁻¹. Jawaban: penguatan ambang ideal 0,0184 m⁻¹. Latihan: hitung g_th untuk R1 = 0,999, R2 = 0,980, dan L = 0,300 m (Jawaban: 0,0352 m⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada tabung dan resonator HeNe, tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 3 dan menjadi dasar bagi Subbab B tentang mode longitudinal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap reflektansi cermin sebagai fraksi amplitudo, bukan fraksi intensitas, menghasilkan perhitungan ambang yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Pelebaran Doppler dan jumlah mode longitudinal aktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan lebar Doppler garis penguatan HeNe dengan jarak frekuensi antarmode resonator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan jumlah mode longitudinal dalam lebar garis Doppler dengan menyatakan asumsi pembulatan yang digunakan.</p>
  <h4>Poin bahasan</h4><p>Untuk distribusi kecepatan Maxwell, lebar penuh pada setengah maksimum garis Doppler adalah Δν_D = (ν0/c)√(8kBT ln 2/m), dengan m massa atom neon. Jarak bebas antarmode resonator linear adalah Δν_FSR = c/(2L), sehingga rasio Δν_D/Δν_FSR memberi perkiraan jumlah mode yang tercakup dalam lebar garis, bukan jumlah mode yang pasti berosilasi. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>ν0 adalah frekuensi pusat dalam hertz; c = 299 792 458 m s⁻¹; kB = 1,380 649 × 10⁻²³ J K⁻¹; T dalam kelvin; m adalah massa atom dalam kilogram; L dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δν_D = (ν0/c)√(8kBT ln 2/m), Δν_FSR = c/(2L), N_angg ≈ Δν_D/Δν_FSR. Langkah 1: hitung Δν_D dan Δν_FSR dengan satuan hertz. Langkah 2: bagi Δν_D dengan Δν_FSR dan bulatkan ke bilangan mode terdekat sebagai perkiraan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil λ0 = 632,8 nm, T = 300 K, massa atom neon m = 20,18 u = 3,351 × 10⁻²⁶ kg, dan L = 0,300 m. Dengan ν0 = c/λ0 = 4,738 × 10¹⁴ Hz, diperoleh Δν_D ≈ 1,47 GHz dan Δν_FSR = 499,654 MHz; rasionya ≈ 2,94. Jawaban: perkiraan sekitar 3 mode longitudinal tercakup dalam lebar Doppler. Latihan: hitung Δν_FSR untuk L = 0,600 m (Jawaban: 249,827 MHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada pelebaran Doppler dan mode longitudinal HeNe, tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab A dan mendahului Subbab C tentang penyetelan frekuensi tunggal.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan rasio lebar Doppler terhadap jarak bebas antarmode dengan jumlah mode yang pasti aktif mengabaikan profil penguatan dan rugi tiap mode.</p>
  </details>
  <details>
  <summary><h3>C. Penyetelan frekuensi tunggal dan stabilisasi panjang tabung (thermal lock)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemilihan satu mode resonator dan penguncian panjang rongga melalui perubahan termal yang terkontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan frekuensi resonansi akibat perubahan panjang kecil dan menentukan arah koreksinya.</p>
  <h4>Poin bahasan</h4><p>Frekuensi mode longitudinal resonator memenuhi νq = qc/(2L), sehingga perubahan kecil panjang memberi Δν/ν ≈ −ΔL/L. Thermal lock memanfaatkan pemanasan terkontrol untuk mengubah panjang efektif tabung atau resonator, sedangkan pemilihan frekuensi tunggal memerlukan seleksi mode dan umpan balik yang sesuai. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>q adalah indeks mode longitudinal bilangan bulat; νq adalah frekuensi mode dalam hertz; ΔL adalah perubahan panjang dalam meter; Δν adalah perubahan frekuensi dalam hertz; α adalah koefisien muai panjang dalam K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>νq = qc/(2L), Δν/ν ≈ −ΔL/L, dan ΔL = αLΔT. Langkah 1: hitung ΔL dari α, L, dan ΔT. Langkah 2: hitung Δν ≈ −νΔL/L untuk memperoleh pergeseran frekuensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 0,300 m, ν = 4,738 × 10¹⁴ Hz, α = 3,3 × 10⁻⁶ K⁻¹, dan kenaikan suhu ΔT = 0,010 K, ΔL = 3,3 × 10⁻⁶ × 0,300 × 0,010 = 9,9 × 10⁻⁹ m. Maka Δν ≈ −(4,738 × 10¹⁴)(9,9 × 10⁻⁹/0,300) = −15,6 MHz. Jawaban: frekuensi resonansi turun sekitar 15,6 MHz. Latihan: hitung pergeseran untuk ΔT = 0,020 K (Jawaban: −31,2 MHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini dibatasi pada penguncian termal resonator HeNe, tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab B dan mendahului Subbab D tentang daya keluaran dan arus operasi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada Δν/ν ≈ −ΔL/L membuat arah pergeseran frekuensi saat rongga memuai menjadi terbalik.</p>
  </details>
  <details>
  <summary><h3>D. Daya keluaran khas miliwatt dan batas saturasi arus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kisaran daya keluaran HeNe kontinu dan hubungan praktis antara arus pelepasan dengan batas operasi tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah daya keluaran dalam miliwatt menjadi watt dan menghitung energi keluaran selama interval waktu tertentu.</p>
  <h4>Poin bahasan</h4><p>HeNe komersial berdaya rendah lazim menghasilkan keluaran kontinu pada orde miliwatt, tetapi nilai terukur bergantung pada panjang tabung, kopler keluaran, dan kondisi pelepasan. Kenaikan arus tidak menaikkan daya tanpa batas karena pemanasan dan perubahan populasi dapat membuat daya mendekati maksimum atau menurun; batas arus harus mengikuti spesifikasi tabung. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah daya optik dalam watt (W); 1 mW = 10⁻³ W; E adalah energi dalam joule (J); t adalah waktu dalam sekon (s); I adalah arus pelepasan dalam ampere (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>E = Pt. Langkah 1: ubah P dari mW menjadi W dengan mengalikan 10⁻³. Langkah 2: kalikan P dalam W dengan t dalam s untuk memperoleh E dalam J.</p>
  <h4>Contoh &amp; latihan</h4><p>Laser HeNe yang mengeluarkan P = 1,00 mW selama t = 60,0 s menghasilkan E = (1,00 × 10⁻³ W)(60,0 s) = 0,0600 J. Jawaban: energi optik 0,0600 J. Latihan: hitung energi selama 10,0 s pada daya 2,00 mW (Jawaban: 0,0200 J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada daya dan arus operasi tabung HeNe, tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab C dan mendahului Subbab E tentang aplikasi optik HeNe.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus pelepasan yang lebih besar selalu menghasilkan daya optik lebih besar dapat mendorong pengoperasian di luar batas spesifikasi tabung.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi HeNe dalam interferometri, holografi, dan kalibrasi optik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan panjang gelombang HeNe merah yang stabil dengan pengukuran interferometrik, perekaman hologram, dan kalibrasi instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perpindahan cermin dari jumlah pita interferensi terhitung menggunakan panjang gelombang HeNe.</p>
  <h4>Poin bahasan</h4><p>Pada interferometer Michelson, perpindahan cermin sebesar setengah panjang gelombang mengubah beda lintasan optik satu panjang gelombang dan menghasilkan satu siklus pita. Koherensi serta panjang gelombang HeNe yang diketahui juga berguna dalam holografi dan kalibrasi skala optik, dengan memperhitungkan indeks bias medium bila pengukuran tidak dilakukan di vakum. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah pita yang melintasi titik acuan, bilangan tanpa satuan; λ adalah panjang gelombang dalam meter; Δx adalah perpindahan cermin dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δx = Nλ/2. Langkah 1: ubah λ ke meter dan kalikan dengan N. Langkah 2: bagi hasil kali tersebut dengan 2 untuk memperoleh perpindahan cermin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 1 582 pita dan λ = 632,8 nm = 632,8 × 10⁻⁹ m, Δx = 1 582 × 632,8 × 10⁻⁹/2 = 5,005448 × 10⁻⁴ m = 500,5448 µm. Jawaban: cermin berpindah 500,5448 µm. Latihan: hitung perpindahan untuk 100 pita pada panjang gelombang yang sama (Jawaban: 31,64 µm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi aplikasi pada interferometri, holografi, dan kalibrasi optik berbasis HeNe, tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab D dan menjadi penutup Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Δx = Nλ alih-alih Δx = Nλ/2 untuk perpindahan cermin Michelson menggandakan hasil secara keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Fisika Laser Karbon Dioksida (CO2)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada tingkat vibrasi dan rotasi CO₂, fungsi N₂ dan He dalam campuran aktif, pita keluaran 9,4 µm dan 10,6 µm, serta efisiensi listrik-ke-optik laser CO₂, tanpa menguraikan rancangan rongga secara mendalam.</p>
  <details>
  <summary><h3>A. Tiga mode vibrasi molekul CO₂: simetris, tekuk, dan asimetris</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya ialah hubungan tiga koordinat normal molekul linear O=C=O dengan peran masing-masing dalam pembentukan tingkat energi vibrasi laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan mode simetris, tekuk yang terdegenerasi, dan asimetris, serta mengidentifikasi mode yang aktif menyerap radiasi inframerah.</p>
  <h4>Poin bahasan</h4><p>Molekul CO₂ linear memiliki satu mode regangan simetris, dua koordinat tekuk yang berdegenerasi, dan satu mode regangan asimetris; regangan asimetris dan tekuk mengubah momen dipol sehingga aktif inframerah, sedangkan regangan simetris tidak aktif inframerah dalam pendekatan dipol listrik. Tingkat vibrasi asimetris CO₂ berperan penting sebagai tingkat atas laser, sementara relaksasi dan pertukaran energi antarmode menentukan populasi tingkat tersebut. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>ν₁ adalah bilangan gelombang regangan simetris, ν₂ bilangan gelombang tekuk, dan ν₃ bilangan gelombang regangan asimetris, semuanya dalam m⁻¹; cm⁻¹ lazim dipakai untuk spektrum. vᵢ adalah bilangan kuantum vibrasi tanpa satuan; degenerasi mode tekuk adalah dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_vib = hcΣᵢνᵢ(vᵢ + dᵢ/2), dengan νᵢ dalam m⁻¹ dan dᵢ degenerasi. Langkah 1: masukkan bilangan gelombang tiap mode dan bilangan kuantumnya; Langkah 2: jumlahkan kontribusi untuk memperoleh energi dalam joule.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu kuantum pada mode asimetris dengan ν₃ = 2349 cm⁻¹ = 234900 m⁻¹, ΔE = hcν₃ = (6,62607015×10⁻³⁴ J s)(2,99792458×10⁸ m s⁻¹)(234900 m⁻¹) = 4,667×10⁻²⁰ J. Latihan: hitung energi satu kuantum pada 667 cm⁻¹. (Jawaban: 1,326×10⁻²⁰ J)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan secara rinci dinamika tumbukan atau spektrum molekul selain yang diperlukan untuk membedakan mode CO₂.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang transfer energi N₂ ke tingkat vibrasi CO₂.</p>
  <h4>Kesalahan umum</h4><p>Menganggap regangan simetris CO₂ aktif inframerah seperti regangan asimetris mengabaikan bahwa perubahan momen dipolnya nol pada pendekatan dipol listrik.</p>
  </details>
  <details>
  <summary><h3>B. Peran gas nitrogen (N₂) untuk transfer energi vibrasi resonan</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya ialah transfer energi tumbukan dari N₂ tereksitasi vibrasi ke mode asimetris CO₂ dan pengaruhnya terhadap populasi tingkat atas laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ketidakcocokan energi antara vibrasi dasar tereksitasi N₂ dan mode asimetris CO₂ serta menjelaskan mengapa transfer tumbukan tetap efektif.</p>
  <h4>Poin bahasan</h4><p>Pelepasan listrik mengeksitasi vibrasi N₂, dan tumbukan N₂(v=1) dengan CO₂ dapat memindahkan energi ke CO₂ pada mode asimetris karena selisih energinya kecil. Kedekatan resonansi mempermudah transfer, tetapi laju aktual juga bergantung pada penampang tumbukan, distribusi energi, komposisi gas, dan tekanan. (Silfvast, 2004, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>ν_N₂ dan ν₃,CO₂ adalah bilangan gelombang vibrasi dalam m⁻¹; ΔE adalah selisih energi dalam joule; h adalah konstanta Planck dalam J s dan c adalah laju cahaya dalam m s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE = hc|ν₃,CO₂ − ν_N₂|. Langkah 1: samakan satuan kedua bilangan gelombang; Langkah 2: kalikan selisihnya dengan hc untuk memperoleh ketidakcocokan energi per molekul.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ν₃,CO₂ = 2349 cm⁻¹ dan ν_N₂ = 2331 cm⁻¹, selisihnya 18 cm⁻¹ = 1800 m⁻¹, sehingga ΔE = hc(1800 m⁻¹) = 3,578×10⁻²² J per molekul. Latihan: berapa selisih energi untuk ketidakcocokan 25 cm⁻¹? (Jawaban: 4,966×10⁻²² J per molekul)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada transfer vibrasi N₂-CO₂ dan tidak menghitung kinetika tumbukan lengkap dalam campuran gas.</p>
  <h4>Keterkaitan</h4><p>Subbab B mengikuti uraian mode vibrasi pada subbab A dan dilanjutkan dengan fungsi He pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyebut N₂ sebagai pemancar laser utama keliru karena N₂ terutama memasok energi vibrasi kepada CO₂ melalui tumbukan.</p>
  </details>
  <details>
  <summary><h3>C. Peran helium (He) untuk pendinginan dinding dan pengosongan tingkat bawah</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya ialah fungsi He dalam membawa panas dari campuran gas ke dinding tabung dan membantu relaksasi tingkat bawah CO₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguraikan dua fungsi He yang berbeda dan menautkannya dengan kestabilan operasi serta pemeliharaan inversi populasi.</p>
  <h4>Poin bahasan</h4><p>He membantu menghantarkan energi termal dari gas ke dinding tabung, sehingga membatasi pemanasan gas selama pelepasan listrik. Tumbukan yang melibatkan He juga dapat membantu mengosongkan tingkat bawah laser melalui relaksasi vibrasi, tetapi besarnya kontribusi bergantung pada campuran dan kondisi operasi. (Silfvast, 2004, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah daya panas dalam watt (W), Q adalah energi panas dalam joule (J), t adalah waktu dalam sekon (s), dan τ adalah waktu relaksasi dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>P = Q/t; untuk peluruhan populasi tingkat bawah, N(t)=N₀e^(−t/τ). Langkah 1: bagi energi panas yang dipindahkan dengan waktu untuk memperoleh daya; Langkah 2: gunakan waktu relaksasi dan waktu t pada eksponen untuk menghitung populasi tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika He membantu memindahkan Q = 120 J ke dinding selama t = 3,0 s, daya perpindahan panas rata-rata P = 120/3,0 = 40 W. Latihan: untuk N₀ = 1,00×10⁶ dan t = τ, tentukan N(t). (Jawaban: 3,68×10⁵ molekul, dengan pembulatan tiga angka penting)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rancangan penukar panas, geometri tabung, atau pemodelan lengkap kinetika relaksasi.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengikuti peran transfer energi N₂ pada subbab B dan menyiapkan pembahasan transisi laser pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan He sendiri menghasilkan inversi populasi mengabaikan bahwa He membantu perpindahan panas dan relaksasi, sedangkan transisi laser berasal dari CO₂.</p>
  </details>
  <details>
  <summary><h3>D. Transisi pita rotasi-vibrasi 9,4 µm dan 10,6 µm</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya ialah asal dua panjang gelombang keluaran utama dari transisi rotasi-vibrasi CO₂ yang melibatkan tingkat vibrasi asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah panjang gelombang kedua pita menjadi energi foton dan membandingkan energi per fotonnya dengan benar.</p>
  <h4>Poin bahasan</h4><p>Pita 10,6 µm dan 9,4 µm berasal dari transisi rotasi-vibrasi antara manifold vibrasi CO₂, dengan garis rotasi yang berbeda menghasilkan panjang gelombang keluaran yang berdekatan dalam tiap pita. Karena energi foton berbanding terbalik dengan panjang gelombang, foton 9,4 µm memiliki energi lebih tinggi daripada foton 10,6 µm. (Saleh &amp; Teich, 2019, Ch. 14)</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah panjang gelombang dalam meter (m), ν adalah frekuensi dalam hertz (Hz), E adalah energi foton dalam joule (J), h adalah konstanta Planck, dan c adalah laju cahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ. Langkah 1: ubah panjang gelombang dari µm ke m; Langkah 2: bagi hasil kali hc dengan λ untuk memperoleh energi foton.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 10,6 µm = 10,6×10⁻⁶ m, E = (6,62607015×10⁻³⁴)(2,99792458×10⁸)/(10,6×10⁻⁶) = 1,874×10⁻²⁰ J, atau 0,1170 eV. Latihan: hitung energi foton pada 9,4 µm. (Jawaban: 2,114×10⁻²⁰ J, atau 0,1320 eV)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas struktur rongga resonator atau pemilihan garis rotasi tertentu secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab D mengikuti pembahasan fungsi He pada subbab C dan dilanjutkan dengan perbandingan efisiensi pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan foton 10,6 µm lebih energik daripada foton 9,4 µm membalik hubungan E = hc/λ.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa efisiensi wall-plug laser CO₂ tinggi dibandingkan HeNe</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya ialah definisi efisiensi wall-plug dan perbandingan nilai tipikal CO₂ dengan HeNe tanpa menyamakan semua kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung efisiensi wall-plug dari daya optik keluaran dan daya listrik masukan serta membandingkan dua contoh secara kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Efisiensi wall-plug adalah rasio daya optik keluaran terhadap daya listrik masukan; laser CO₂ dapat mencapai sekitar 10-20% karena transfer energi vibrasi dan relaksasi tingkat bawah mendukung ekstraksi energi yang efektif. Laser HeNe umumnya jauh lebih rendah, antara lain karena proses eksitasi dan pelepasan energinya kurang efisien, tetapi perbandingan harus menyebut jenis perangkat dan kondisi operasi. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>η_wp adalah efisiensi wall-plug tanpa satuan atau dalam persen; P_opt adalah daya optik keluaran dalam watt (W); P_listrik adalah daya listrik masukan dalam watt (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>η_wp = P_opt/P_listrik × 100%. Langkah 1: bagi daya optik keluaran dengan daya listrik masukan; Langkah 2: kalikan hasilnya dengan 100% untuk menyatakan efisiensi sebagai persentase.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk laser CO₂ dengan P_opt = 100 W dan P_listrik = 1000 W, η_wp = (100/1000)×100% = 10%. Untuk HeNe dengan P_opt = 0,002 W dan P_listrik = 10 W, η_wp = (0,002/10)×100% = 0,02%; contoh CO₂ ini 500 kali lebih tinggi. Latihan: hitung η_wp jika laser CO₂ menghasilkan 150 W dengan masukan 1000 W. (Jawaban: 15%)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan efisiensi wall-plug tanpa membahas efisiensi kuantum, efisiensi setiap tahap pelepasan, atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab E menutup bab setelah pembahasan pita keluaran pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efisiensi wall-plug dengan efisiensi kuantum keliru karena wall-plug membandingkan daya optik dengan seluruh daya listrik masukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Arsitektur dan Operasi Laser CO2 Daya Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur, pengelolaan panas dan gas, optika, serta keselamatan laser CO2 industri, tanpa menguraikan rancangan rinci sistem kendali mesin pemotong.</p>
  <details>
  <summary><h3>A. Laser CO2 sealed-off tabung rendah daya vs fast-axial-flow</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan tabung sealed-off yang mempertahankan campuran gas tertutup dengan sistem fast-axial-flow yang mengalirkan gas melewati pelepasan listrik untuk mendukung operasi daya lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kedua arsitektur berdasarkan jalur aliran gas, pengeluaran panas, dan kebutuhan pengelolaan campuran gas.</p>
  <h4>Poin bahasan</h4><p>Pada laser sealed-off, gas berada dalam tabung tertutup sehingga pengotoran dan perubahan komposisi akibat pelepasan listrik membatasi umur operasi serta daya kontinu yang praktis. Pada fast-axial-flow, gas mengalir searah sumbu tabung pelepasan untuk membawa panas dan produk disosiasi keluar, sehingga laju alir dan penukar panas menjadi bagian penting sistem (Svelto, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah daya optik keluaran dalam watt (W); Qdot adalah laju aliran volumetrik gas dalam meter kubik per sekon (m³/s); t adalah waktu dalam sekon (s); sealed-off berarti campuran gas tidak disirkulasikan selama operasi normal; fast-axial-flow berarti gas bergerak cepat sejajar sumbu tabung pelepasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi keluaran selama interval t: E = P t. Langkah 1: tetapkan P dalam W dan t dalam s; langkah 2: kalikan keduanya untuk memperoleh E dalam joule (J).</p>
  <h4>Contoh &amp; latihan</h4><p>Laser sealed-off berdaya 40 W beroperasi selama 30 menit: t = 30 × 60 = 1.800 s, sehingga E = 40 × 1.800 = 72.000 J = 72 kJ. Latihan: berapa energi keluaran pada 25 W selama 10 menit? (Jawaban: 15 kJ.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi perbandingan pada arsitektur tabung CO2 dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang pelepasan TEA berpulsa dan didahului oleh pembahasan umum jenis laser CO2 pada bagian sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sealed-off dan fast-axial-flow hanya berbeda pada daya keluaran mengabaikan bahwa sirkulasi gas mengubah pembuangan panas serta pengelolaan produk disosiasi.</p>
  </details>
  <details>
  <summary><h3>B. Laser CO2 TEA (Transversely Excited Atmospheric) berpulsa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan ciri pelepasan melintang pada tekanan atmosfer dan hubungan energi pulsa dengan daya puncak laser CO2 TEA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya puncak dari energi pulsa dan durasi pulsa serta membedakannya dari daya rata-rata.</p>
  <h4>Poin bahasan</h4><p>Pada laser TEA, medan pelepasan listrik melintang terhadap sumbu optik dan operasi pada tekanan mendekati atmosfer memungkinkan penguatan berpulsa dengan daya puncak tinggi. Daya puncak ditentukan oleh energi pulsa dan durasinya, sedangkan daya rata-rata juga bergantung pada frekuensi pengulangan pulsa (Svelto, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>E_p adalah energi per pulsa dalam joule (J); tau adalah durasi pulsa dalam sekon (s); P_p adalah daya puncak dalam watt (W); f adalah frekuensi pengulangan dalam hertz (Hz); P_avg adalah daya rata-rata dalam watt (W); TEA berarti transversely excited atmospheric.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa dengan daya dianggap konstan selama durasinya, P_p = E_p/tau dan P_avg = E_p f. Langkah 1: ubah tau ke sekon dan f ke hertz; langkah 2: hitung P_p dengan membagi E_p oleh tau, lalu hitung P_avg dengan mengalikan E_p dan f.</p>
  <h4>Contoh &amp; latihan</h4><p>Pulsa 0,10 J berdurasi 100 ns memiliki P_p = 0,10/(100 × 10⁻⁹) = 1,0 × 10⁶ W = 1,0 MW; pada 100 Hz, P_avg = 0,10 × 100 = 10 W. Latihan: pulsa 0,20 J berdurasi 200 ns pada 50 Hz, tentukan daya puncak dan rata-ratanya. (Jawaban: 1,0 MW dan 10 W.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada operasi pulsa TEA CO2 dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti perbandingan arsitektur pada subbab A dan mendahului pengelolaan pendinginan serta campuran gas pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daya puncak dengan daya rata-rata menghasilkan kekeliruan besar karena durasi pulsa dapat jauh lebih singkat daripada sela antarpulsa.</p>
  </details>
  <details>
  <summary><h3>C. Pendinginan air, pencampuran gas, dan pencegahan disosiasi CO</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan beban panas yang harus dibuang melalui air dengan pengaturan campuran gas dan pengurangan dampak disosiasi CO2 selama pelepasan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju aliran air minimum dari beban panas dan kenaikan suhu yang diizinkan serta menghitung fraksi campuran gas dari rasio volume.</p>
  <h4>Poin bahasan</h4><p>Laju aliran air untuk membuang panas dapat diperkirakan dari neraca energi, dengan kapasitas panas jenis air sekitar 4.180 J kg⁻¹ K⁻¹ pada kondisi sekitar suhu ruang. Sirkulasi dan penggantian atau pencampuran gas yang sesuai membantu mengelola panas serta perubahan komposisi akibat disosiasi, tetapi tidak menjamin pencegahan disosiasi secara mutlak (Svelto, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Qdot_h adalah laju panas yang dibuang dalam watt (W); mdot adalah laju aliran massa air dalam kilogram per sekon (kg/s); c_p adalah kapasitas panas jenis dalam J kg⁻¹ K⁻¹; DeltaT adalah kenaikan suhu air dalam kelvin (K); fraksi volume adalah volume komponen dibagi volume total pada kondisi acuan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca panas air: Qdot_h = mdot c_p DeltaT, sehingga mdot = Qdot_h/(c_p DeltaT). Langkah 1: masukkan Qdot_h dalam W, c_p dalam J kg⁻¹ K⁻¹, dan DeltaT dalam K; langkah 2: hitung mdot dalam kg/s dan, bila diperlukan, ubah menjadi L/min dengan pendekatan rho air = 1.000 kg/m³.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beban panas 4.000 W dan kenaikan suhu air dibatasi 5 K, mdot = 4.000/(4.180 × 5) = 0,19138756 kg/s, setara sekitar 11,48 L/min dengan rho = 1.000 kg/m³. Latihan: untuk beban 2.000 W dan DeltaT = 5 K, hitung laju aliran. (Jawaban: 0,09569378 kg/s atau sekitar 5,74 L/min.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada neraca panas sederhana dan pengelolaan campuran gas CO2, N2, serta He, tanpa membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembahasan pulsa TEA pada subbab B dan mendahului pembahasan optika inframerah jauh pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung aliran air hanya dari daya listrik masukan, tanpa memisahkan daya optik yang keluar dan panas yang benar-benar ditangani pendingin, dapat menghasilkan spesifikasi aliran yang keliru.</p>
  </details>
  <details>
  <summary><h3>D. Optika transmisi inframerah jauh: lensa ZnSe dan cermin tembaga/emas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan dan penggunaan lensa ZnSe serta cermin tembaga atau berlapis emas untuk panjang gelombang operasi laser CO2 sekitar 10,6 µm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung irradiansi rata-rata pada permukaan optik dari daya berkas dan luas penampang bundar serta mengenali faktor utama pemilihan material optik.</p>
  <h4>Poin bahasan</h4><p>ZnSe lazim digunakan sebagai bahan transmisi untuk lensa CO2 pada panjang gelombang sekitar 10,6 µm, dengan perhatian pada lapisan antirefleksi, kebersihan, dan batas daya komponen. Cermin tembaga atau cermin berlapis emas digunakan sebagai reflektor inframerah, tetapi bahan, lapisan, pendinginan, serta kontaminasi permukaan menentukan kinerja dan ketahanan optik (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>lambda adalah panjang gelombang dalam meter (m); d adalah diameter berkas dalam meter (m); r = d/2 adalah jari-jari; A adalah luas penampang dalam meter persegi (m²); P adalah daya berkas dalam watt (W); I adalah irradiansi rata-rata dalam watt per meter persegi (W/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk berkas bundar dengan irradiansi merata, A = pi(d/2)² dan I = P/A. Langkah 1: ubah diameter ke meter lalu hitung luas A; langkah 2: bagi daya P dengan A untuk memperoleh I.</p>
  <h4>Contoh &amp; latihan</h4><p>Berkas 1.000 W berdiameter 6 mm memiliki r = 0,003 m dan A = pi(0,003)² = 2,827433388 × 10⁻⁵ m², sehingga I = 3,536776514 × 10⁷ W/m² atau 3,536776514 × 10³ W/cm². Latihan: hitung irradiansi untuk 500 W pada diameter 4 mm. (Jawaban: 3,978873577 × 10⁷ W/m² atau 3,978873577 × 10³ W/cm².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada optika transmisi dan refleksi laser CO2 serta tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembahasan pengelolaan panas dan gas pada subbab C serta mendahului keselamatan sistem berdaya kilowatt pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh lensa ZnSe atau cermin tembaga aman pada daya tinggi tanpa memeriksa spesifikasi daya, lapisan, pendinginan, dan kondisi permukaan berisiko merusak optik.</p>
  </details>
  <details>
  <summary><h3>E. Kebutuhan keselamatan daya kilowatt untuk pemotongan logam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan pokok pengendalian risiko pada sistem CO2 kelas kilowatt untuk pemotongan logam, termasuk berkas langsung, pantulan, emisi plume, dan bahaya kebakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi langkah pengendalian teknik dan administratif yang perlu diverifikasi sebelum pengoperasian sistem pemotong CO2 berdaya tinggi.</p>
  <h4>Poin bahasan</h4><p>Laser CO2 berdaya kilowatt termasuk sumber berbahaya yang memerlukan jalur berkas tertutup, interlok pada akses dan penutup, penghentian pancaran darurat, serta pengendalian pantulan dan kebakaran. Penilaian keselamatan harus mempertimbangkan panjang gelombang, daya, paparan, bahan yang diproses, ventilasi plume, dan pelindung mata yang sesuai; pelindung mata bukan pengganti penutup berinterlok (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah daya laser dalam watt (W); t adalah durasi dalam sekon (s); E = Pt adalah energi dalam joule (J); interlok adalah perangkat yang menghentikan atau mencegah emisi saat kondisi keselamatan tidak terpenuhi; plume adalah asap dan partikel hasil pemrosesan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi pancaran kontinu selama waktu t: E = Pt. Langkah 1: ubah durasi operasi ke sekon; langkah 2: kalikan daya dalam W dengan durasi dalam s untuk memperoleh energi dalam J.</p>
  <h4>Contoh &amp; latihan</h4><p>Pancaran 1.000 W yang berlangsung 0,10 s memiliki E = 1.000 × 0,10 = 100 J. Latihan: berapa energi dari pancaran 2.000 W selama 0,05 s? (Jawaban: 100 J.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mencakup prinsip keselamatan operasi dan pengendalian paparan, bukan prosedur sertifikasi fasilitas, dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian setelah optika pada subbab D dan menghubungkan aspek perangkat keras dengan praktik operasi aman.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kacamata pelindung saja sementara jalur berkas terbuka dan interlok tidak berfungsi tidak memberikan pengendalian memadai terhadap pancaran langsung atau pantulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Laser Gas Lainnya: Argon-Ion, Excimer, dan Nitrogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja, panjang gelombang, kinerja, dan pemanfaatan laser Ar+, excimer, serta nitrogen, tanpa menguraikan laser HeNe, CO2, atau Nd:YAG yang dibahas pada bab lain.</p>
  <details>
  <summary><h3>A. Prinsip laser ion gas mulia Ar+ pada 488 nm dan 514,5 nm</h3></summary>
  <p><strong>Catatan:</strong> Uraian berfokus pada penguatan cahaya tampak oleh ion argon dalam pelepasan listrik dan dua garis emisi biru-hijau yang umum digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton untuk garis 488 nm dan 514,5 nm serta membedakan kedua garis berdasarkan panjang gelombangnya.</p>
  <h4>Poin bahasan</h4><p>Pelepasan listrik mengionisasi argon, lalu tumbukan elektron membantu menghasilkan inversi populasi pada tingkat energi Ar+ sehingga muncul emisi laser pada garis 488 nm dan 514,5 nm. Garis 488 nm berwarna biru dan garis 514,5 nm berwarna hijau, dengan energi foton masing-masing sekitar 4,07 × 10⁻¹⁹ J dan 3,86 × 10⁻¹⁹ J (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Ar+ adalah ion argon bermuatan positif; λ adalah panjang gelombang dalam meter (m); h adalah konstanta Planck, 6,62607015 × 10⁻³⁴ J·s; c adalah laju cahaya vakum, 299 792 458 m/s; E adalah energi foton dalam joule (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ. Langkah 1: ubah λ dari nanometer ke meter. Langkah 2: masukkan λ ke persamaan untuk memperoleh E dalam joule.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 488 nm, E = (6,62607015 × 10⁻³⁴ J·s)(299 792 458 m/s)/(488 × 10⁻⁹ m) = 4,071 × 10⁻¹⁹ J per foton. Latihan: hitung E untuk 514,5 nm (Jawaban: 3,862 × 10⁻¹⁹ J per foton).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada garis emisi Ar+ dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengawali Bab 6 dan dilanjutkan oleh subbab B tentang laser excimer ultraviolet.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut 514,5 nm sebagai garis biru, padahal garis tersebut berada pada wilayah hijau.</p>
  </details>
  <details>
  <summary><h3>B. Laser excimer ultraviolet ArF 193 nm dan KrF 248 nm untuk litografi</h3></summary>
  <p><strong>Catatan:</strong> Uraian menjelaskan pasangan gas excimer dan panjang gelombangnya serta kaitannya dengan pemaparan pola pada proses litografi semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton ArF dan KrF dari panjang gelombangnya serta mengidentifikasi panjang gelombang yang lebih pendek.</p>
  <h4>Poin bahasan</h4><p>Laser ArF menghasilkan radiasi ultraviolet sekitar 193 nm, sedangkan laser KrF menghasilkan radiasi sekitar 248 nm; keduanya digunakan dalam sistem litografi proyeksi untuk memindahkan pola ke bahan peka cahaya. Energi foton ArF lebih besar daripada energi foton KrF karena energi berbanding terbalik dengan panjang gelombang (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>ArF adalah media excimer argon-fluorida; KrF adalah media excimer kripton-fluorida; λ adalah panjang gelombang dalam meter (m); E adalah energi foton dalam joule (J); 1 eV = 1,602176634 × 10⁻¹⁹ J.</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ. Langkah 1: konversikan panjang gelombang dari nanometer ke meter. Langkah 2: hitung E dalam joule, lalu bagi dengan 1,602176634 × 10⁻¹⁹ J/eV jika diperlukan dalam elektronvolt.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ArF pada 193 nm, E = hc/λ = 1,029 × 10⁻¹⁸ J = 6,42 eV per foton, dengan pembulatan tiga angka penting. Latihan: hitung energi foton KrF pada 248 nm (Jawaban: 8,01 × 10⁻¹⁹ J atau 5,00 eV per foton, tiga angka penting).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penggunaan panjang gelombang excimer dalam litografi dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A tentang Ar+ dan dilanjutkan oleh subbab C tentang laser nitrogen.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyatakan bahwa foton KrF 248 nm memiliki energi lebih besar daripada foton ArF 193 nm.</p>
  </details>
  <details>
  <summary><h3>C. Laser nitrogen superradian 337,1 nm tanpa cermin output</h3></summary>
  <p><strong>Catatan:</strong> Uraian berfokus pada emisi nitrogen molekuler yang diperkuat menjadi pulsa ultraviolet superradian tanpa memerlukan resonator bercermin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan energi satu foton 337,1 nm dan menjelaskan peran penguatan sepanjang medium pada keluaran superradian.</p>
  <h4>Poin bahasan</h4><p>Laser nitrogen umumnya memancarkan pulsa ultraviolet pada sekitar 337,1 nm dari transisi molekul nitrogen yang tereksitasi oleh pelepasan listrik. Penguatan sepanjang medium dapat menghasilkan emisi superradian tanpa cermin output, tetapi bentuk pulsa dan keluaran bergantung pada kondisi pelepasan serta panjang medium (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>N₂ adalah molekul nitrogen; superradian adalah emisi yang diperkuat sepanjang medium tanpa resonator optik bercermin; λ adalah panjang gelombang dalam meter (m); E adalah energi foton dalam joule (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ. Langkah 1: ubah 337,1 nm menjadi 337,1 × 10⁻⁹ m. Langkah 2: substitusikan nilai tersebut untuk mendapatkan energi per foton.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 337,1 nm, E = (6,62607015 × 10⁻³⁴)(299 792 458)/(337,1 × 10⁻⁹) = 5,893 × 10⁻¹⁹ J per foton. Latihan: nyatakan energi itu dalam eV (Jawaban: 3,678 eV per foton).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada laser nitrogen superradian dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B tentang excimer dan dilanjutkan oleh subbab D tentang efisiensi serta pendinginan laser Ar+.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyimpulkan bahwa ketiadaan cermin output berarti emisi laser nitrogen tidak mengalami penguatan optik.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi rendah dan kebutuhan pendinginan besar pada laser Ar+</h3></summary>
  <p><strong>Catatan:</strong> Uraian membahas hubungan antara daya listrik masukan, daya optik keluaran, efisiensi konversi, dan beban panas pada laser Ar+.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung efisiensi optik dan memperkirakan daya yang tidak keluar sebagai cahaya laser dari data daya masukan dan keluaran.</p>
  <h4>Poin bahasan</h4><p>Laser Ar+ memerlukan pelepasan listrik berarus tinggi dan efisiensi konversi listrik-ke-optik yang rendah, sehingga sebagian besar daya masukan menjadi panas. Karena itu, pengoperasiannya memerlukan pembuangan panas yang besar, sering kali melalui sistem pendinginan aktif yang disesuaikan dengan daya dan rancangan perangkat (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>P_in adalah daya listrik masukan dalam watt (W); P_out adalah daya optik laser dalam watt (W); η adalah efisiensi konversi tanpa satuan atau dalam persen; P_panas adalah perkiraan daya yang tidak menjadi keluaran optik, dalam watt (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>η = P_out/P_in × 100%; P_panas ≈ P_in − P_out. Langkah 1: bagi P_out dengan P_in dan kalikan 100% untuk mendapatkan η. Langkah 2: kurangi P_out dari P_in untuk memperoleh perkiraan beban panas dengan asumsi seluruh daya selain keluaran optik menjadi panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P_in = 20 000 W dan P_out = 10 W, η = (10/20 000) × 100% = 0,0500% dan P_panas ≈ 20 000 − 10 = 19 990 W. Latihan: untuk P_in = 10 000 W dan P_out = 5 W, hitung efisiensi dan perkiraan panas (Jawaban: 0,0500% dan 9 995 W).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas neraca daya dan konsekuensi pendinginan laser Ar+ saja, serta tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C tentang nitrogen dan dilanjutkan oleh subbab E tentang aplikasi laser gas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyamakan daya listrik masukan dengan daya panas tanpa mengurangkan daya optik keluaran.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi pada semikonduktor, bedah kornea LASIK, dan fluoresensi</h3></summary>
  <p><strong>Catatan:</strong> Uraian membandingkan penggunaan laser excimer dalam litografi dan bedah kornea dengan pemanfaatan laser gas sebagai sumber eksitasi fluoresensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencocokkan laser ArF 193 nm, KrF 248 nm, dan nitrogen 337,1 nm dengan contoh aplikasi yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Sumber ArF 193 nm digunakan dalam litografi ultraviolet dan prosedur refraktif kornea seperti LASIK, sedangkan laser KrF 248 nm juga digunakan untuk litografi. Laser nitrogen 337,1 nm dapat berfungsi sebagai sumber eksitasi fluoresensi untuk sampel yang menyerap pada wilayah ultraviolet dekat tersebut (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>LASIK adalah prosedur bedah refraktif kornea berbantuan laser; litografi adalah proses pemindahan pola melalui pemaparan bahan peka cahaya; fluoresensi adalah emisi cahaya setelah penyerapan radiasi; λ adalah panjang gelombang dalam meter (m); E adalah energi foton dalam joule (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ. Langkah 1: konversikan panjang gelombang sumber ke meter. Langkah 2: hitung energi foton untuk menilai energi radiasi sumber, tanpa menganggapnya sebagai ukuran dosis klinis atau dosis paparan sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sumber ArF 193 nm pada litografi atau LASIK, energi foton adalah E = hc/(193 × 10⁻⁹ m) = 1,029 × 10⁻¹⁸ J per foton. Latihan: hitung energi foton nitrogen 337,1 nm untuk eksitasi fluoresensi (Jawaban: 5,893 × 10⁻¹⁹ J per foton).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pencocokan sumber laser dengan aplikasi dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 6 setelah subbab D tentang efisiensi dan pendinginan laser Ar+.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyamakan energi foton dengan dosis paparan LASIK, karena dosis juga bergantung pada parameter pulsa dan paparan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fisika Medium Aktif Solid-State: Nd:YAG</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas struktur kristal YAG terdoping Nd³⁺, tingkat energi dan emisi Nd:YAG, serta parameter spektral dan termal yang menentukan kinerjanya, tanpa menguraikan rancangan rongga laser secara menyeluruh.</p>
  <details>
  <summary><h3>A. Struktur Kristal Induk Y₃Al₅O₁₂ (YAG) dan Ion Dopan Nd³⁺</h3></summary>
  <p><strong>Catatan:</strong> YAG memiliki struktur garnet kubik dengan situs yttrium yang dapat ditempati Nd³⁺ sebagai ion aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan rumus kimia YAG dan menjelaskan substitusi Nd³⁺ pada situs Y³⁺ tanpa mengubah kenetralan muatan kristal.</p>
  <h4>Poin bahasan</h4><p>YAG adalah kristal garnet kubik dengan rumus Y₃Al₅O₁₂, dan ion Y³⁺ berada pada situs dodekahedral yang dapat disubstitusi oleh Nd³⁺ karena keduanya bermuatan tiga positif. Substitusi isovalen ini tidak memerlukan kompensasi muatan, sedangkan konsentrasi Nd perlu dinyatakan dengan basis yang jelas, misalnya fraksi situs Y yang diganti; (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>YAG: yttrium aluminium garnet, Y₃Al₅O₁₂; Nd³⁺: ion neodimium bermuatan +3; fraksi dopan x: jumlah situs Y yang ditempati Nd dibagi jumlah seluruh situs Y, tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Komposisi substitusi: Y₃₋ₓNdₓAl₅O₁₂. Langkah 1: tetapkan x sebagai jumlah Nd per satuan rumus. Langkah 2: ganti x dari tiga atom Y dengan x atom Nd, sehingga jumlah muatan kation trivalen pada situs itu tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = 0,03, rumusnya Y₂․₉₇Nd₀․₀₃Al₅O₁₂; fraksi situs Y yang ditempati Nd adalah 0,03/3 = 0,01 = 1,00%. Latihan: hitung fraksi situs Y untuk x = 0,06 (Jawaban: 0,06/3 = 0,02 = 2,00%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada struktur kristal induk dan substitusi Nd³⁺, bukan pertumbuhan kristal atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang tingkat energi Nd³⁺ dan mengikuti pengantar medium aktif solid-state pada awal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan x = 0,03 pada Y₃₋ₓNdₓAl₅O₁₂ sebagai dopan 3% dari seluruh situs Y keliru, sebab fraksinya adalah 0,03/3 = 1%.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Empat Tingkat Laser Nd:YAG pada 1064 nm</h3></summary>
  <p><strong>Catatan:</strong> Emisi laser utama pada 1064 nm berasal dari transisi Nd³⁺ antara manifold ⁴F₃/₂ dan ⁴I₁₁/₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi tingkat pompa, tingkat atas laser, tingkat bawah laser, dan relaksasi menuju keadaan dasar pada skema empat tingkat Nd:YAG.</p>
  <h4>Poin bahasan</h4><p>Pemompaan optik mengangkat Nd³⁺ ke manifold tingkat tinggi, yang kemudian mengalami relaksasi nonradiasi menuju manifold metastabil ⁴F₃/₂. Transisi ⁴F₃/₂ → ⁴I₁₁/₂ menghasilkan emisi sekitar 1064 nm, sedangkan tingkat bawah laser cepat berelaksasi menuju manifold dasar ⁴I₉/₂; (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>λ: panjang gelombang, m; h: konstanta Planck, 6,62607015 × 10⁻³⁴ J·s; c: laju cahaya vakum, 299 792 458 m·s⁻¹; Eγ: energi foton, J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eγ = hc/λ. Langkah 1: ubah λ = 1064 nm menjadi 1,064 × 10⁻⁶ m. Langkah 2: substitusikan nilai h dan c untuk memperoleh energi satu foton.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 1064 nm, Eγ = (6,62607015 × 10⁻³⁴)(299 792 458)/(1,064 × 10⁻⁶) = 1,867 × 10⁻¹⁹ J per foton. Latihan: hitung frekuensi ν = c/λ (Jawaban: 2,817 × 10¹⁴ Hz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas tingkat energi dan transisi 1064 nm, bukan rancangan resonator atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A tentang situs Nd³⁺ dan mendahului subbab C tentang transisi emisi alternatif.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ⁴I₁₁/₂ sebagai manifold dasar Nd³⁺ keliru, sebab manifold dasar Nd³⁺ adalah ⁴I₉/₂.</p>
  </details>
  <details>
  <summary><h3>C. Transisi Alternatif 946 nm, 1319 nm, dan Perbandingan Emisi</h3></summary>
  <p><strong>Catatan:</strong> Selain garis 1064 nm, manifold atas ⁴F₃/₂ dapat menghasilkan garis 946 nm dan 1319 nm melalui transisi ke manifold bawah yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasangkan setiap panjang gelombang dengan manifold akhir dan menghitung energi fotonnya untuk membandingkan emisi.</p>
  <h4>Poin bahasan</h4><p>Garis sekitar 946 nm berkaitan dengan transisi ⁴F₃/₂ → ⁴I₉/₂, sedangkan garis sekitar 1319 nm berkaitan dengan transisi ⁴F₃/₂ → ⁴I₁₃/₂. Energi foton berbanding terbalik dengan panjang gelombang, tetapi panjang gelombang saja tidak menentukan keluaran laser karena populasi tingkat, rugi-rugi, dan penguatan turut berpengaruh; (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>λ: panjang gelombang, m; Eγ: energi foton, J; manifold: kelompok tingkat energi ion yang berdekatan; ⁴I₉/₂, ⁴I₁₁/₂, dan ⁴I₁₃/₂: manifold akhir transisi Nd³⁺.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eγ = hc/λ. Langkah 1: nyatakan setiap panjang gelombang dalam meter. Langkah 2: hitung Eγ untuk tiap garis dengan nilai h dan c yang sama, lalu bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 946 nm, Eγ = 2,101 × 10⁻¹⁹ J; untuk 1319 nm, Eγ = 1,506 × 10⁻¹⁹ J, sehingga foton 946 nm berenergi lebih tinggi. Latihan: hitung Eγ pada 1064 nm (Jawaban: 1,867 × 10⁻¹⁹ J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan tujuan transisi dan energi foton, bukan perancangan seleksi panjang gelombang atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B tentang garis 1064 nm dan mendahului subbab D tentang pelebaran spektrum serta cross-section emisi.</p>
  <h4>Kesalahan umum</h4><p>Memasangkan garis 946 nm dengan manifold akhir ⁴I₁₃/₂ keliru, karena garis itu berasal dari transisi menuju ⁴I₉/₂.</p>
  </details>
  <details>
  <summary><h3>D. Pelebaran Homogen dan Cross-Section Emisi Terstimulasi σ</h3></summary>
  <p><strong>Catatan:</strong> Lebar garis homogen menentukan bentuk spektrum emisi dan berhubungan dengan nilai puncak cross-section emisi terstimulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung cross-section puncak untuk profil Lorentz menggunakan panjang gelombang, indeks bias, waktu hidup radiatif, dan lebar garis yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk profil Lorentz ternormalisasi dengan lebar penuh pada setengah maksimum Δν, cross-section puncak terkait dengan waktu hidup radiatif τrad dan indeks bias n. Nilai hasil bergantung pada asumsi profil dan parameter material, sehingga tidak boleh diperlakukan sebagai konstanta universal untuk semua sampel Nd:YAG; (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>σ₀: cross-section emisi puncak, m²; λ: panjang gelombang, m; n: indeks bias, tak berdimensi; τrad: waktu hidup radiatif, s; Δν: lebar penuh pada setengah maksimum, Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>σ₀ = λ²/(4π²n²τradΔν). Langkah 1: samakan satuan masukan menjadi m, s, dan Hz. Langkah 2: substitusikan nilai dan evaluasi hasil dalam m².</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan λ = 1,064 × 10⁻⁶ m, n = 1,82, τrad = 230 × 10⁻⁶ s, dan Δν = 1,00 × 10⁹ Hz, σ₀ = 1,132096 × 10⁻¹²/[4π²(1,82)²(230 × 10⁻⁶)(1,00 × 10⁹)] = 3,76 × 10⁻²⁰ m². Latihan: jika Δν menjadi 2,00 × 10⁹ Hz dengan parameter lain tetap, tentukan σ₀ (Jawaban: 1,88 × 10⁻²⁰ m²).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas model profil garis homogen dan perhitungan σ, bukan dinamika penguatan lengkap atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C tentang garis emisi Nd:YAG dan mendahului subbab E tentang konduktivitas termal serta kerusakan optik.</p>
  <h4>Kesalahan umum</h4><p>Menggandakan Δν pada rumus σ₀ sambil mempertahankan asumsi profil Lorentz yang sama akan menghasilkan cross-section puncak yang salah dengan faktor dua.</p>
  </details>
  <details>
  <summary><h3>E. Konduktivitas Termal dan Ambang Kerusakan Optik Kristal YAG</h3></summary>
  <p><strong>Catatan:</strong> Konduktivitas termal YAG memengaruhi pelepasan panas, sedangkan ambang kerusakan optik harus dinyatakan bersama kondisi pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung beda suhu konduksi satu dimensi dan mengonversi ambang fluens dari J·cm⁻² ke J·m⁻².</p>
  <h4>Poin bahasan</h4><p>Untuk konduksi tunak satu dimensi melalui slab, beda suhu ditentukan oleh daya panas, panjang lintasan, luas penampang, dan konduktivitas termal. Ambang kerusakan optik tidak tunggal karena dipengaruhi durasi pulsa, ukuran berkas, kualitas permukaan, dan kondisi pengujian; (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT: beda suhu, K; P: daya panas, W; L: panjang lintasan, m; k: konduktivitas termal, W·m⁻¹·K⁻¹; A: luas penampang, m²; F: fluens, J·m⁻².</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = PL/(kA), dan 1 J·cm⁻² = 10⁴ J·m⁻². Langkah 1: samakan P, L, k, dan A dengan satuan SI sebelum menghitung ΔT. Langkah 2: untuk fluens, kalikan nilai dalam J·cm⁻² dengan 10⁴ agar diperoleh J·m⁻².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 14 W·m⁻¹·K⁻¹, L = 0,010 m, A = 1,00 × 10⁻⁴ m², dan P = 10 W, ΔT = (10)(0,010)/[(14)(1,00 × 10⁻⁴)] = 71,4 K. Fluens 10 J·cm⁻² = 1,00 × 10⁵ J·m⁻². Latihan: konversi 2 J·cm⁻² (Jawaban: 2,00 × 10⁴ J·m⁻²).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi hitungan pada konduksi slab ideal dan definisi ambang berbasis kondisi uji, bukan analisis kerusakan lengkap atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab D tentang pelebaran garis dan cross-section, serta menutup rangkaian subbab Bab 7 yang tercantum.</p>
  <h4>Kesalahan umum</h4><p>Menyebut satu nilai ambang kerusakan YAG tanpa menyatakan durasi pulsa dan kondisi berkas mengabaikan ketergantungan ambang pada kondisi pengujian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemompaan Flashlamp vs Dioda pada Nd:YAG</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan cara memasukkan energi pompa ke Nd:YAG dan mengelola panasnya, tanpa membahas konstruksi laser HeNe atau CO2.</p>
  <details>
  <summary><h3>A. Pemompaan lampu kilat Xe/Kr (flashlamp) dan kerugian quantum defect</h3></summary>
  <p><strong>Catatan:</strong> Uraian membatasi perbandingan flashlamp Xe/Kr dengan pemompaan pada 808 nm pada spektrum serapan Nd:YAG dan energi yang berubah menjadi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas fraksi energi yang hilang sebagai panas akibat quantum defect untuk pasangan panjang gelombang pompa dan emisi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Lampu kilat Xe/Kr menghasilkan spektrum lebar, sehingga hanya bagian spektrum yang sesuai dengan pita serapan Nd:YAG yang efektif dipakai dan bagian lain terutama menambah beban termal. Untuk satu foton pompa 808 nm dan satu foton emisi 1064 nm, fraksi quantum defect ideal adalah 1 − 808/1064 = 24,06%, sebelum memperhitungkan rugi optik dan nonradiatif (Svelto, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>λp adalah panjang gelombang pompa dalam meter atau nanometer; λL adalah panjang gelombang laser dalam meter atau nanometer; quantum defect adalah selisih energi foton pompa dan foton laser relatif terhadap energi foton pompa, tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ηQD = 1 − λp/λL. Langkah 1: masukkan λp = 808 nm dan λL = 1064 nm. Langkah 2: hitung ηQD = 1 − 808/1064 = 0,2406015 = 24,06%.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 100 W daya pompa terserap pada 808 nm, batas daya yang dapat keluar sebagai cahaya 1064 nm pada konversi satu foton ideal adalah 100 × 808/1064 = 75,94 W, sedangkan minimum akibat quantum defect adalah 24,06 W. Latihan: hitung fraksi quantum defect untuk pompa 885 nm dan emisi 1064 nm (Jawaban: 1 − 885/1064 = 16,82%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak merinci rancangan rangkaian pemicu lampu kilat maupun fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 8 dan menjadi dasar perbandingan efisiensi pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh daya listrik yang diberikan ke lampu kilat menjadi daya pompa terserap Nd:YAG mengabaikan rugi spektral, optik, dan listrik.</p>
  </details>
  <details>
  <summary><h3>B. Pemompaan dioda 808 nm (DPSSL) dengan efisiensi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan menautkan kecocokan pita serapan Nd:YAG sekitar 808 nm dengan batas quantum defect dan daya keluaran optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas daya laser ideal serta membedakannya dari daya keluaran aktual yang dipengaruhi rugi dan efisiensi konversi.</p>
  <h4>Poin bahasan</h4><p>Dioda yang dipilih dekat pita serapan Nd:YAG mengurangi daya pompa yang tidak terserap dibanding sumber spektrum lebar, tetapi tidak menghapus quantum defect antara 808 nm dan 1064 nm. Untuk 100 W daya pompa optik terserap, batas satu foton ideal adalah 75,94 W keluaran 1064 nm; efisiensi aktual lebih rendah karena rugi internal dan ekstraksi (Svelto, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>DPSSL adalah laser solid-state yang dipompa dioda; Pabs adalah daya optik pompa yang terserap dalam watt; PL adalah daya keluaran laser dalam watt; ηopt = PL/Pabs adalah efisiensi optik pompa-ke-laser.</p>
  <h4>Rumus &amp; prosedur</h4><p>PL,ideal = Pabs × λp/λL dan ηopt = PL/Pabs. Langkah 1: hitung PL,ideal = 100 × 808/1064 = 75,94 W. Langkah 2: bila keluaran aktual 60 W, hitung ηopt = 60/100 = 60%.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah DPSSL menyerap 100 W pompa 808 nm dan menghasilkan 60 W pada 1064 nm; efisiensi optiknya 60%, di bawah batas ideal 75,94 W. Latihan: jika Pabs = 50 W dan efisiensi aktual 60%, tentukan PL (Jawaban: 0,60 × 50 = 30 W).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas struktur pita, sambungan, atau desain rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan dasar energi pada subbab A dan menyiapkan pembahasan geometri pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan batas konversi satu foton 75,94% dengan efisiensi alat nyata mengabaikan rugi resonator dan proses nonradiatif.</p>
  </details>
  <details>
  <summary><h3>C. Geometri batang (rod), lempeng (slab), dan cakram (thin-disk)</h3></summary>
  <p><strong>Catatan:</strong> Subbab membandingkan jalur panas dan distribusi pompa pada tiga bentuk medium aktif Nd:YAG tanpa merinci desain mekanis perangkat tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan ketiga geometri berdasarkan arah aliran panas dan mengaitkan pilihan geometri dengan pengelolaan daya pompa.</p>
  <h4>Poin bahasan</h4><p>Pada batang, pendinginan radial dari permukaan silinder dapat menghasilkan gradien suhu radial; geometri slab menyediakan permukaan lebar untuk pendinginan dan dapat mengurangi efek gradien pada arah tertentu. Thin-disk memakai lapisan aktif tipis dengan pendinginan melalui permukaan belakang, sehingga jalur panas pendek, tetapi memerlukan pengelolaan pompa dan lintasan optik yang sesuai (Svelto, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Rod adalah medium aktif berbentuk silinder; slab adalah medium aktif berbentuk lempeng; thin-disk adalah medium aktif berbentuk cakram tipis; L adalah panjang dalam meter, A adalah luas penampang dalam meter persegi, dan V adalah volume dalam meter kubik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Vsilinder = πr²L dan Vcakram = πr²t. Langkah 1: untuk rod dengan r = 2 mm dan L = 50 mm, ubah ke SI menjadi 0,002 m dan 0,050 m. Langkah 2: hitung V = π(0,002)²(0,050) = 6,283 × 10⁻⁷ m³.</p>
  <h4>Contoh &amp; latihan</h4><p>Rod berjari-jari 2 mm dan panjang 50 mm memiliki volume 6,283 × 10⁻⁷ m³, atau 628,3 mm³. Latihan: hitung volume thin-disk berjari-jari 5 mm dan tebal 0,5 mm (Jawaban: π × 5² × 0,5 = 39,27 mm³).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas geometri medium aktif dan implikasi termalnya secara konseptual, bukan analisis rinci tegangan termomekanik atau desain dudukan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pemilihan sumber pompa pada subbab B dan mendahului pembahasan tumpang tindih mode pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap thin-disk selalu menghilangkan lensa termal keliru karena pemanasan tak seragam tetap dapat mengubah indeks bias dan bentuk permukaan.</p>
  </details>
  <details>
  <summary><h3>D. End-pumping vs side-pumping terhadap tumpang tindih mode TEM_00</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab adalah kecocokan spasial antara distribusi pompa dan mode dasar TEM_00 pada konfigurasi pompa ujung dan pompa samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien tumpang tindih ideal dua profil Gaussian koaksial dan menjelaskan dampak ketidakcocokan ukuran berkas.</p>
  <h4>Poin bahasan</h4><p>End-pumping memasukkan pompa searah sumbu resonator dan umumnya memudahkan pencocokan volume pompa dengan mode TEM_00, sedangkan side-pumping memasukkan pompa melintang dan dapat menghasilkan distribusi spasial yang lebih luas. Untuk profil Gaussian ideal koaksial dengan jari-jari berkas pompa wp dan mode wm, koefisien tumpang tindih ternormalisasi adalah 2wpwm/(wp² + wm²) (Svelto, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>TEM_00 adalah mode transversal dasar; wp dan wm adalah jari-jari berkas Gaussian pompa dan mode dalam meter, diukur pada intensitas 1/e²; Γ adalah koefisien tumpang tindih tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Γ = 2wpwm/(wp² + wm²). Langkah 1: masukkan wp = 0,40 mm dan wm = 0,30 mm. Langkah 2: hitung Γ = 2(0,40)(0,30)/(0,40² + 0,30²) = 0,96.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk wp = 0,40 mm dan wm = 0,30 mm pada profil Gaussian koaksial ideal, Γ = 0,96 atau 96%. Latihan: hitung Γ saat wp = wm = 0,25 mm (Jawaban: 2 × 0,25²/(0,25² + 0,25²) = 1,00 atau 100%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada profil Gaussian koaksial ideal dan tidak menguraikan simulasi tiga dimensi transportasi pompa atau desain optik resonator lengkap.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti geometri medium aktif pada subbab C dan mendahului pengaturan operasi CW serta pulsa pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan Γ sebagai efisiensi listrik-ke-optik adalah keliru karena Γ hanya mengukur kecocokan spasial profil yang diasumsikan.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen daya pompa untuk operasi kontinu (CW) dan pulsa</h3></summary>
  <p><strong>Catatan:</strong> Subbab membatasi manajemen daya pada hubungan daya puncak, duty cycle, dan daya rata-rata serta konsekuensi beban panas pada Nd:YAG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya pompa rata-rata dari daya puncak dan duty cycle serta membedakan daya puncak dari beban termal rata-rata.</p>
  <h4>Poin bahasan</h4><p>Dalam operasi CW, daya pompa berlangsung terus-menerus sehingga beban panas rata-rata mendekati beban saat operasi tunak; pada operasi pulsa, duty cycle menentukan daya rata-rata untuk pulsa berulang. Pada gelombang kotak berulang, Pavg = Ppeak × D, dengan D = τrep/Trep, sehingga pengaturan duty cycle membantu membatasi beban termal rata-rata (Svelto, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>CW adalah operasi kontinu; Ppeak dan Pavg adalah daya puncak dan rata-rata dalam watt; τrep adalah lebar pulsa dalam sekon; Trep adalah periode pengulangan dalam sekon; D adalah duty cycle tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>D = τrep/Trep dan Pavg = PpeakD. Langkah 1: untuk Ppeak = 100 W, τrep = 2 ms, dan Trep = 10 ms, hitung D = 2/10 = 0,20. Langkah 2: hitung Pavg = 100 × 0,20 = 20 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Sumber pompa berpuncak 100 W dengan pulsa 2 ms setiap 10 ms memiliki duty cycle 20% dan daya rata-rata 20 W. Latihan: tentukan Pavg untuk Ppeak = 60 W dan D = 0,25 (Jawaban: 60 × 0,25 = 15 W).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas neraca daya rata-rata dan duty cycle, bukan desain pengendali pulsa atau perhitungan transien termal terperinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 8 setelah perbandingan geometri dan tumpang tindih pompa pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daya puncak sebagai daya rata-rata pada operasi pulsa akan melebihkan beban termal rata-rata sebesar kebalikan duty cycle.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Efek Lensa Termal (Thermal Lensing) pada Solid-State</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan lensa termal, tegangan termal, pengaruhnya pada resonator laser solid-state, dan batas operasi batang kristal, tanpa menguraikan desain laser dioda semikonduktor.</p>
  <details>
  <summary><h3>A. Gradien suhu radial akibat pemanasan volume dan pendinginan tepi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi model pada batang silinder dengan pemanasan volumetrik seragam dan suhu tepi yang dipertahankan oleh pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung beda suhu pusat-ke-tepi dari laju pemanasan volumetrik, jari-jari batang, dan konduktivitas termal.</p>
  <h4>Poin bahasan</h4><p>Pada keadaan tunak, batang silinder berkonduktivitas tetap dan pemanasan seragam memiliki suhu maksimum pada sumbu serta suhu minimum pada permukaan yang didinginkan. Model ini mengabaikan variasi aksial dan perubahan sifat bahan terhadap suhu. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>q&#x27;&#x27;&#x27; adalah laju panas per volume (W m⁻³), R adalah jari-jari batang (m), k adalah konduktivitas termal (W m⁻¹ K⁻¹), dan ΔT₀₋R adalah beda suhu pusat-ke-tepi (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT₀₋R = q&#x27;&#x27;&#x27;R²/(4k). Langkah 1: hitung q&#x27;&#x27;&#x27;R²; langkah 2: bagi hasilnya dengan 4k untuk memperoleh ΔT₀₋R.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk q&#x27;&#x27;&#x27; = 2,0 × 10⁷ W m⁻³, R = 2,0 × 10⁻³ m, dan k = 10 W m⁻¹ K⁻¹, ΔT₀₋R = (2,0 × 10⁷)(2,0 × 10⁻³)²/(4 × 10) = 2,0 K. Latihan: hitung ΔT₀₋R jika q&#x27;&#x27;&#x27; = 1,0 × 10⁷ W m⁻³ dengan R dan k yang sama (Jawaban: 1,0 K).</p>
  <h4>Batas Cakupan</h4><p>Model ini tidak mencakup variasi aksial, konveksi terperinci, atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang fokus termal dan mendahului pembahasan tegangan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter batang sebagai R dalam persamaan akan menghasilkan beda suhu empat kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Rumus panjang fokus lensa termal f_th terhadap daya panas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai pendekatan lensa tipis untuk menunjukkan ketergantungan fokus termal pada daya panas terserap dan ukuran berkas pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung f_th dari parameter termal dan membandingkan perubahan fokus saat daya panas berubah.</p>
  <h4>Poin bahasan</h4><p>Untuk distribusi pemanasan mendekati Gaussian, pendekatan lensa tipis menghubungkan daya panas dengan kelengkungan muka gelombang melalui konduksi radial. Besaran χ merangkum kontribusi perubahan indeks bias dan deformasi termomekanis dalam model yang dipakai. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>f_th adalah panjang fokus termal (m), k adalah konduktivitas termal (W m⁻¹ K⁻¹), w_p adalah jari-jari berkas pompa (m), P_h adalah daya panas terserap (W), dan χ adalah koefisien optotermal efektif (K⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_th = πkw_p²/(P_hχ). Langkah 1: hitung πkw_p²; langkah 2: bagi dengan P_hχ, dengan tanda χ menentukan tanda fokus dalam konvensi lensa yang digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 14 W m⁻¹ K⁻¹, w_p = 0,50 mm = 5,0 × 10⁻⁴ m, P_h = 10 W, dan χ = 1,0 × 10⁻⁵ K⁻¹, f_th = π(14)(5,0 × 10⁻⁴)²/[10(1,0 × 10⁻⁵)] = 1,0996 m, atau 1,10 m. Latihan: hitung fokus jika P_h dinaikkan menjadi 20 W dengan parameter lain tetap (Jawaban: 0,5498 m, atau 0,550 m).</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini adalah pendekatan lensa tipis dan tidak membahas pemodelan numerik lengkap atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan gradien suhu dari subbab A dan mengantar ke akibat mekanis-optik pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daya optik keluaran sebagai P_h tanpa menghitung daya yang benar-benar berubah menjadi panas membuat estimasi fokus tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>C. Tegangan termal dan birefringence pemicu kehilangan polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan tegangan akibat gradien suhu dengan birefringence tegangan dan perubahan keadaan polarisasi berkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung beda fase retardasi dari tegangan utama dan panjang lintasan optik dalam pendekatan fotoelastik linear.</p>
  <h4>Poin bahasan</h4><p>Tegangan termal membuat indeks bias berbeda untuk dua polarisasi eigen yang terkait dengan sumbu tegangan utama. Beda fase yang terakumulasi dapat mengubah polarisasi keluaran dan menurunkan daya yang lolos dari elemen selektif polarisasi. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>δ adalah retardasi fase (rad), C adalah koefisien fotoelastik efektif (Pa⁻¹), Δσ adalah beda tegangan utama (Pa), L adalah panjang lintasan (m), dan λ adalah panjang gelombang (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = 2πCLΔσ/λ. Langkah 1: hitung Δn = CΔσ; langkah 2: hitung δ = 2πLΔn/λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk C = 3,0 × 10⁻¹² Pa⁻¹, Δσ = 20 MPa = 2,0 × 10⁷ Pa, L = 5,0 mm, dan λ = 1064 nm, Δn = 6,0 × 10⁻⁵ dan δ = 2π(5,0 × 10⁻³)(6,0 × 10⁻⁵)/(1,064 × 10⁻⁶) = 1,771 rad. Latihan: hitung δ jika Δσ menjadi 10 MPa (Jawaban: 0,886 rad).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini memakai koefisien fotoelastik efektif dan tidak mencakup analisis tensor penuh atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembentukan lensa termal pada subbab B dan mendahului strategi kompensasi resonator pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan perubahan polarisasi dengan kehilangan daya total mengabaikan bahwa besar kehilangan bergantung pada orientasi dan elemen selektif polarisasi.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi lensa termal lewat desain resonator simetris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemanfaatan simetri rongga dan pencocokan mode untuk mengurangi sensitivitas operasi terhadap perubahan daya panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan apakah parameter g rongga simetris berada pada wilayah stabil untuk panjang rongga dan fokus termal yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk rongga dua cermin dengan panjang L dan jari-jari kelengkungan R₁ serta R₂, kestabilan paraaksial ditentukan oleh produk parameter g. Simetri optik dapat mengurangi ketidakseimbangan mode, tetapi tidak menghilangkan daya lensa termal pada medium aktif. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>g₁ = 1 − L/R₁ dan g₂ = 1 − L/R₂ adalah parameter kestabilan tanpa satuan; L adalah panjang rongga (m), R₁ dan R₂ adalah jari-jari kelengkungan cermin (m), dan syarat stabilitas ialah 0 di bawah g₁g₂ di bawah 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>g₁g₂ = (1 − L/R₁)(1 − L/R₂). Langkah 1: hitung g₁ dan g₂ memakai panjang rongga efektif yang memasukkan daya lensa; langkah 2: uji apakah hasil kalinya berada di antara 0 dan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rongga simetris dengan L = 0,30 m dan R₁ = R₂ = 0,50 m, g₁ = g₂ = 1 − 0,30/0,50 = 0,40, sehingga g₁g₂ = 0,16 dan rongga berada dalam wilayah stabil. Latihan: hitung produk g untuk L = 0,40 m dan R₁ = R₂ = 0,50 m (Jawaban: 0,04, stabil).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada kestabilan paraaksial rongga dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan konsep fokus termal dari subbab B dan mengantar ke batas material pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan rongga simetris selalu bebas dari lensa termal keliru karena simetri rongga tidak menghapus pemanasan medium aktif.</p>
  </details>
  <details>
  <summary><h3>E. Batas retak termal batang kristal (thermal fracture limit)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai tegangan izin sederhana untuk memperkirakan beda suhu maksimum sebelum risiko retak menjadi batas desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung beda suhu izin dari tegangan izin, modulus Young, koefisien muai, dan rasio Poisson.</p>
  <h4>Poin bahasan</h4><p>Gradien suhu menimbulkan tegangan karena bagian kristal yang lebih panas tertahan oleh bagian yang lebih dingin. Estimasi batas sederhana harus memakai tegangan izin yang sesuai dengan mutu kristal, geometri, cacat, dan kondisi pemasangan. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_izin adalah beda suhu izin (K), σ_izin adalah tegangan izin (Pa), E adalah modulus Young (Pa), α adalah koefisien muai linear (K⁻¹), dan ν adalah rasio Poisson tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT_izin = σ_izin(1 − ν)/(Eα). Langkah 1: hitung σ_izin(1 − ν); langkah 2: bagi dengan Eα untuk memperoleh ΔT_izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk σ_izin = 100 MPa, ν = 0,25, E = 300 GPa, dan α = 7,8 × 10⁻⁶ K⁻¹, ΔT_izin = (1,00 × 10⁸)(0,75)/[(3,00 × 10¹¹)(7,8 × 10⁻⁶)] = 32,0513 K, atau 32,1 K. Latihan: hitung ΔT_izin jika σ_izin = 50 MPa dengan parameter lain tetap (Jawaban: 16,0256 K, atau 16,0 K).</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini bukan prediksi kegagalan lengkap dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti strategi resonator pada subbab D dan menutup rangkaian pembahasan efek termal solid-state dalam bab ini.</p>
  <h4>Kesalahan umum</h4><p>Memakai kekuatan tarik nominal sebagai σ_izin tanpa faktor keselamatan dan pertimbangan cacat kristal dapat melebihkan batas operasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penggandaan Frekuensi (SHG/THG) pada Nd:YAG</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konversi harmonik keluaran Nd:YAG 1064 nm menjadi panjang gelombang tampak dan ultraviolet, dengan fokus pada pencocokan fase, intensitas puncak, serta karakteristik pulsa Q-switched.</p>
  <details>
  <summary><h3>A. Prinsip optika non-linear untuk mengubah 1064 nm ke 532 nm (hijau)</h3></summary>
  <p><strong>Catatan:</strong> Uraikan pembangkitan harmonik kedua (SHG) sebagai pencampuran dua foton fundamental dalam medium berkerentanan non-linear orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang gelombang harmonik kedua dari panjang gelombang fundamental dan menjelaskan peran ketidakcocokan fase pada konversi.</p>
  <h4>Poin bahasan</h4><p>Dalam SHG, dua foton berfrekuensi ω berkontribusi menghasilkan satu foton berfrekuensi 2ω, sehingga panjang gelombangnya menjadi setengah panjang gelombang fundamental di vakum. Intensitas harmonik tumbuh sebanding dengan kuadrat intensitas fundamental pada pendekatan gelombang tak terdeplesi dan pencocokan fase sempurna. (Svelto, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>λω = panjang gelombang fundamental (m); λ2ω = panjang gelombang SHG (m); ω = frekuensi sudut (rad s⁻¹); Δk = ketidakcocokan vektor gelombang (m⁻¹); SHG = pembangkitan harmonik kedua.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ2ω = λω/2; Δk = k2ω − 2kω. Langkah 1: masukkan λω dalam meter. Langkah 2: bagi dua untuk memperoleh λ2ω; untuk konversi efisien, sesuaikan medium agar Δk mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λω = 1064 nm, λ2ω = 1064/2 = 532 nm (hijau). Latihan: hitung λ2ω jika λω = 1064 nm. (Jawaban: 532 nm)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada prinsip SHG Nd:YAG dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar subbab B tentang harmonik ketiga dan keempat serta subbab C tentang pencocokan fase.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa SHG mengubah 1064 nm menjadi 1064/4 nm adalah keliru karena pembagian empat merupakan harmonik keempat, bukan harmonik kedua.</p>
  </details>
  <details>
  <summary><h3>B. Penggandaan harmonik ketiga (355 nm UV) dan keempat (266 nm)</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan bahwa keluaran 355 nm dan 266 nm diperoleh melalui proses pencampuran atau konversi harmonik bertingkat, bukan dengan sekadar menggandakan frekuensi fundamental sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang gelombang harmonik ketiga dan keempat dari keluaran fundamental Nd:YAG 1064 nm.</p>
  <h4>Poin bahasan</h4><p>Harmonik ketiga memiliki frekuensi 3ω dan panjang gelombang vakum 1064/3 = 354,67 nm, yang lazim disebut 355 nm. Harmonik keempat memiliki frekuensi 4ω dan panjang gelombang vakum 266 nm; kedua keluaran lazim dibangkitkan melalui tahapan pencampuran non-linear yang harus memenuhi pencocokan fase pada tiap tahap. (Svelto, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>n = orde harmonik (tanpa satuan); λnω = panjang gelombang harmonik ke-n (m); ω = frekuensi sudut fundamental (rad s⁻¹); THG = pembangkitan harmonik ketiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>λnω = λω/n. Langkah 1: tentukan orde n, yaitu 3 untuk THG atau 4 untuk harmonik keempat. Langkah 2: bagi 1064 nm dengan n dan bulatkan sesuai ketelitian yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 3, λ3ω = 1064/3 = 354,666… nm, atau 354,67 nm (sekitar 355 nm); untuk n = 4, λ4ω = 1064/4 = 266 nm. Latihan: hitung λ3ω hingga dua angka di belakang koma. (Jawaban: 354,67 nm)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas keluaran harmonik dari Nd:YAG dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan dasar pada subbab A dan menyiapkan pembahasan pemilihan pencocokan fase pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 355 nm sebagai hasil tepat pembagian 1064 nm dengan tiga mengabaikan bahwa nilai tepatnya 354,666… nm.</p>
  </details>
  <details>
  <summary><h3>C. Syarat phase matching birefringent (KTP, LBO, BBO)</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan syarat pencocokan fase birefringen pada kristal KTP, LBO, dan BBO sebagai cara mengurangi ketidakcocokan fase selama pembangkitan harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan syarat pencocokan fase SHG dan mengidentifikasi besaran yang perlu dikendalikan dalam pengaturan kristal.</p>
  <h4>Poin bahasan</h4><p>Untuk SHG, syarat pencocokan fase adalah k2ω = 2kω, dengan bilangan gelombang ditentukan oleh indeks bias pada panjang gelombang, polarisasi, dan arah propagasi di dalam kristal. KTP, LBO, dan BBO dapat digunakan dalam rancangan konversi harmonik, tetapi kecocokan bahan, panjang gelombang, polarisasi, suhu, serta sudut kristal harus ditentukan untuk konfigurasi tertentu. (Svelto, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>k = 2πn/λ, bilangan gelombang (m⁻¹); n = indeks bias (tanpa satuan); λ = panjang gelombang di vakum (m); Δk = k2ω − 2kω (m⁻¹); birefringensi = perbedaan indeks bias bergantung polarisasi dan arah rambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δk = 2π(n2ω/λ2ω − 2nω/λω); untuk λ2ω = λω/2, Δk = (4π/λω)(n2ω − nω). Langkah 1: tentukan indeks bias efektif pada kedua panjang gelombang dan polarisasi. Langkah 2: atur arah atau kondisi kristal sampai Δk ≈ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika indeks bias efektif yang diberikan adalah nω = 1,80 dan n2ω = 1,80, dengan λω = 1064 nm, maka Δk = (4π/1,064×10⁻⁶ m)(0) = 0 m⁻¹, sehingga syarat pencocokan fase terpenuhi pada nilai ideal tersebut. Latihan: jika kedua indeks efektif tetap sama, berapakah Δk? (Jawaban: 0 m⁻¹)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pencocokan fase kristal untuk harmonik Nd:YAG dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengembangkan syarat konversi pada subbab A dan menjadi dasar untuk memahami efisiensi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Δk = 0 cukup dengan memilih nama bahan kristal tanpa memperhitungkan panjang gelombang, polarisasi, arah propagasi, dan kondisi operasinya adalah keliru.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi konversi terhadap kerapatan daya puncak</h3></summary>
  <p><strong>Catatan:</strong> Hubungkan kerapatan daya puncak pulsa dengan pertumbuhan konversi harmonik dan jelaskan batas pendekatan intensitas rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kerapatan daya puncak dari energi pulsa, durasi pulsa, dan luas berkas menggunakan pendekatan berkas seragam.</p>
  <h4>Poin bahasan</h4><p>Pada pendekatan gelombang tak terdeplesi dengan pencocokan fase, intensitas SHG bertumbuh sebanding dengan kuadrat intensitas fundamental, sehingga peningkatan intensitas puncak dapat menaikkan konversi. Pada intensitas tinggi, deplesi fundamental, kerusakan optik, pemanasan, dan ketidakseragaman berkas membatasi manfaat peningkatan intensitas. (Svelto, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Ipeak = kerapatan daya puncak (W m⁻²); Ep = energi pulsa (J); τ = durasi pulsa (s); A = luas penampang berkas (m²); η = efisiensi konversi (tanpa satuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ipeak ≈ Ep/(τA); untuk berkas bundar berjari-jari r, A = πr². Langkah 1: hitung A dari jari-jari berkas. Langkah 2: bagi energi pulsa dengan hasil kali durasi dan luas untuk memperoleh Ipeak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Ep = 0,010 J, τ = 10×10⁻⁹ s, dan r = 0,50×10⁻³ m, A = π(0,50×10⁻³)² = 7,8539816×10⁻⁷ m² dan Ipeak ≈ 0,010/(10×10⁻⁹ × 7,8539816×10⁻⁷) = 1,2732395×10¹² W m⁻², atau 1,27×10¹² W m⁻². Latihan: jika energi pulsa menjadi 0,020 J dengan τ dan A sama, berapa Ipeak? (Jawaban: 2,55×10¹² W m⁻²)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas estimasi kerapatan daya untuk konversi harmonik dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan prinsip pencocokan fase dari subbab C dan mengantar pada alasan penggunaan pulsa Q-switched di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Ipeak sebagai Ep/A tanpa membaginya dengan durasi pulsa menghasilkan satuan J m⁻², bukan W m⁻².</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Q-switching memaksimalkan efisiensi konversi harmonik</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan bahwa Q-switching menghasilkan pulsa berenergi tinggi dan berdurasi singkat, yang dapat menaikkan intensitas puncak untuk proses harmonik non-linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan intensitas puncak dua kondisi pulsa dengan energi dan luas berkas yang sama tetapi durasi berbeda.</p>
  <h4>Poin bahasan</h4><p>Untuk energi pulsa dan luas berkas yang sama, memperpendek durasi pulsa menaikkan kerapatan daya puncak, yang menguntungkan proses harmonik dengan respons non-linear terhadap intensitas. Q-switching tidak menjamin efisiensi maksimum tanpa syarat karena pencocokan fase, kualitas berkas, durasi pulsa, dan ambang kerusakan optik tetap membatasi kinerja. (Saleh &amp; Teich, 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Q-switching = teknik menghasilkan pulsa laser dengan mengubah faktor kualitas rongga; Ep = energi pulsa (J); τ = durasi pulsa (s); A = luas berkas (m²); Ipeak ≈ Ep/(τA) = kerapatan daya puncak (W m⁻²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ipeak ≈ Ep/(τA), sehingga untuk Ep dan A tetap, Ipeak ∝ 1/τ. Langkah 1: hitung intensitas untuk durasi awal. Langkah 2: bagi durasi awal dengan durasi baru untuk memperoleh faktor perubahan intensitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Ep = 0,010 J dan A = 1,0×10⁻⁶ m², pulsa 10 ns memberi Ipeak ≈ 0,010/(10×10⁻⁹ × 1,0×10⁻⁶) = 1,0×10¹² W m⁻²; pulsa 5 ns dengan energi dan luas sama memberi 2,0×10¹² W m⁻², dua kali lebih besar. Latihan: berapa faktor kenaikan intensitas jika durasi berubah dari 10 ns menjadi 2 ns? (Jawaban: 5 kali)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas hubungan Q-switching dan konversi harmonik Nd:YAG, bukan desain rinci rongga laser atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup bab dengan menerapkan pembahasan intensitas puncak pada subbab D untuk menjelaskan operasi Q-switched.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan intensitas puncak yang lebih tinggi dengan efisiensi harmonik yang selalu lebih tinggi mengabaikan batas pencocokan fase, deplesi, dan kerusakan optik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Laser Solid-State Lain: Ruby, Nd:YVO4, Ti:Sapphire</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas karakteristik, parameter waktu, dan pemilihan medium aktif laser ruby, Nd:YVO4, serta Ti:sapphire, tanpa mengulang uraian laser Nd:YAG yang dibahas pada bab sebelumnya.</p>
  <details>
  <summary><h3>A. Laser Ruby Historis Tiga Tingkat pada 694,3 nm (Maiman, 1960)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada laser ruby berion Cr3+ dalam Al2O3 sebagai laser pertama yang berhasil didemonstrasikan Maiman pada 1960, dengan transisi merah 694,3 nm dan skema tiga tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi satu foton 694,3 nm dari konstanta Planck dan kecepatan cahaya serta menyatakan hasilnya dalam joule dan elektronvolt.</p>
  <h4>Poin bahasan</h4><p>Kristal ruby menggunakan ion Cr3+ sebagai pusat aktif, dan karena skema tiga tingkatnya memerlukan pembalikan populasi terhadap tingkat dasar, pemompaan ambang relatif tinggi. Emisi laser ruby yang lazim dirujuk berada pada 694,3 nm, sedangkan keluaran awal Maiman bersifat berdenyut (Silfvast, 2004, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah panjang gelombang dalam meter (m), h adalah konstanta Planck sebesar 6,62607015 × 10^-34 J s, c adalah kecepatan cahaya dalam vakum sebesar 299792458 m s^-1, Eγ adalah energi foton dalam joule (J), dan 1 eV = 1,602176634 × 10^-19 J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eγ = hc/λ. Langkah 1: ubah 694,3 nm menjadi 6,943 × 10^-7 m; langkah 2: hitung hc/λ dan, bila perlu, bagi hasil joule dengan 1,602176634 × 10^-19 untuk memperoleh eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 694,3 nm, Eγ = (6,62607015 × 10^-34)(299792458)/(6,943 × 10^-7) = 2,861 × 10^-19 J = 1,785 eV, dengan pembulatan tiga angka penting. Latihan: hitung energi foton untuk 694,3 nm dengan empat angka penting (Jawaban: 2,861 × 10^-19 J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada medium ruby, sejarah demonstrasi, panjang gelombang emisi, dan implikasi skema tiga tingkat, bukan pada fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembahasan laser Nd:YAG pada Bab 10 dan mendahului subbab B tentang Nd:YVO4.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut laser ruby sebagai sistem empat tingkat, padahal tingkat dasar ikut menjadi tingkat bawah transisi laser pada skema tiga tingkat.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan Nd:YVO4 untuk Pemompaan Dioda Kompak Daya Sedang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada Nd:YVO4 yang dipompa dioda untuk resonator kompak berdaya sedang, terutama karena serapan pompa dan penampang emisi yang besar serta emisi yang terpolarisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya pompa terserap dari daya datang dan efisiensi serapan, lalu menjelaskan bagaimana serapan tinggi mendukung rancangan kepala laser kompak.</p>
  <h4>Poin bahasan</h4><p>Nd:YVO4 sering dipilih untuk laser kompak yang dipompa dioda karena serapan pompa yang kuat dan penampang emisi yang besar dapat mendukung penguatan tinggi dalam panjang kristal relatif pendek. Sifat emisinya yang terpolarisasi dan karakter termalnya tetap perlu dipertimbangkan saat merancang rongga serta pembuangan panas (Svelto, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Pinc adalah daya pompa datang dalam watt (W), ηabs adalah fraksi daya yang terserap dan tidak berdimensi, serta Pabs adalah daya pompa terserap dalam watt (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pabs = ηabs Pinc. Langkah 1: nyatakan efisiensi serapan sebagai fraksi, bukan persen; langkah 2: kalikan fraksi itu dengan daya datang untuk memperoleh daya terserap.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dioda memasok Pinc = 80 W dan fraksi serapan ηabs = 0,75, maka Pabs = 0,75 × 80 W = 60 W. Latihan: hitung daya terserap untuk Pinc = 50 W dan ηabs = 0,80 (Jawaban: 40 W).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemilihan dan pemompaan kristal Nd:YVO4, bukan fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A tentang ruby dan mendahului subbab C tentang pita lebar Ti:sapphire.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menganggap serapan pompa tinggi otomatis menjamin daya keluaran tinggi tanpa memperhitungkan rugi rongga, efisiensi kuantum, dan beban termal.</p>
  </details>
  <details>
  <summary><h3>C. Laser Ti:Sapphire Pita Lebar (650-1100 nm) untuk Pulsa Femtodetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rentang emisi lebar Ti:sapphire dan kaitannya dengan pembangkitan pulsa femtodetik melalui penguncian mode serta pengelolaan dispersi rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan durasi pulsa Gaussian transform-limited dari lebar pita frekuensi dan membedakan hasil perkiraan itu dari rentang penyetelan panjang gelombang.</p>
  <h4>Poin bahasan</h4><p>Ti:sapphire dapat memberikan emisi yang dapat disetel secara luas, dengan rentang yang lazim dinyatakan sekitar 650-1100 nm, sehingga mendukung osilator ultracepat. Untuk pulsa Gaussian transform-limited, hasil kali lebar pita frekuensi dan durasi pulsa intensitas memenuhi ΔνΔt ≈ 0,44 (Saleh &amp; Teich, 2019, Ch. 22).</p>
  <h4>Definisi &amp; notasi</h4><p>Δλ adalah lebar pita panjang gelombang dalam meter (m), λ0 adalah panjang gelombang pusat dalam meter (m), Δν adalah lebar pita frekuensi dalam hertz (Hz), dan Δt adalah durasi pulsa intensitas dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δν ≈ cΔλ/λ0² dan Δt ≈ 0,44/Δν untuk pulsa Gaussian transform-limited. Langkah 1: ubah Δλ dan λ0 ke meter, lalu hitung Δν; langkah 2: bagi 0,44 dengan Δν untuk memperoleh Δt dalam sekon.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ0 = 800 nm dan Δλ = 20 nm, Δν ≈ (299792458)(20 × 10^-9)/(800 × 10^-9)² = 9,3685 × 10^12 Hz, sehingga Δt ≈ 0,44/(9,3685 × 10^12) = 4,697 × 10^-14 s = 46,97 fs. Latihan: berapa durasi Gaussian transform-limited jika Δν = 10 THz? (Jawaban: 44 fs).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi cakupan pada pita emisi dan estimasi batas durasi pulsa Ti:sapphire, bukan pada fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B tentang Nd:YVO4 dan mendahului subbab D tentang perbandingan waktu hidup fluoresensi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyamakan rentang penyetelan 650-1100 nm dengan lebar pita spektral satu pulsa tanpa menetapkan panjang gelombang pusat dan lebar pita aktual.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Waktu Hidup Fluoresensi τf antar Kristal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan nilai representatif waktu hidup fluoresensi ruby, Nd:YVO4, dan Ti:sapphire, dengan penegasan bahwa nilai aktual bergantung pada komposisi dan kondisi kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio waktu hidup fluoresensi antar-medium dari nilai representatif yang diberikan dan menafsirkan konstanta waktu peluruhan eksponensial.</p>
  <h4>Poin bahasan</h4><p>Nilai representatif τf yang sering dipakai sebagai acuan adalah sekitar 3 ms untuk ruby, sekitar 90 μs untuk Nd:YVO4, dan sekitar 3,2 μs untuk Ti:sapphire, tetapi nilai terukur bergantung pada komposisi, suhu, dan kondisi sampel. Untuk peluruhan fluoresensi eksponensial, intensitas atau populasi tereksitasi berkurang menjadi 1/e nilai awal setelah satu waktu hidup τf (Svelto, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>τf adalah waktu hidup fluoresensi dalam sekon (s); N(t) adalah populasi tereksitasi pada waktu t; N0 adalah populasi awal; e adalah bilangan Euler; dan t adalah waktu dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>N(t) = N0 exp(-t/τf). Langkah 1: ubah semua waktu hidup ke satuan yang sama, misalnya sekon; langkah 2: hitung rasio dengan membagi waktu hidup yang lebih besar dengan yang lebih kecil, atau substitusikan t = τf untuk memperoleh N(t)/N0 = 1/e.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan nilai representatif ruby 3 ms dan Nd:YVO4 90 μs, rasio τruby/τNd:YVO4 = 3000 μs/90 μs = 33,33. Latihan: hitung rasio 90 μs terhadap 3,2 μs untuk Nd:YVO4 dan Ti:sapphire (Jawaban: 28,125).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan waktu hidup fluoresensi representatif dan hukum peluruhan, bukan fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C tentang Ti:sapphire dan mendahului subbab E tentang pemilihan medium aktif.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memperlakukan nilai waktu hidup fluoresensi sebagai konstanta universal yang tidak berubah terhadap komposisi, suhu, atau kondisi sampel.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Medium Aktif sesuai Kebutuhan CW vs Ultrashort</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan ruby, Nd:YVO4, atau Ti:sapphire berdasarkan kebutuhan operasi kontinu (CW), keluaran berdenyut, lebar pita, dan durasi pulsa yang ditargetkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya puncak ideal dari energi pulsa dan durasinya serta menggunakan hasil itu untuk membedakan skala keluaran berdenyut ultracepat dari daya rata-rata CW.</p>
  <h4>Poin bahasan</h4><p>Untuk operasi CW, pemilihan medium mempertimbangkan penguatan, pemompaan, pembuangan panas, dan kestabilan rongga; Nd:YVO4 lazim digunakan pada sistem kompak yang dipompa dioda. Untuk pulsa ultracepat, pita emisi lebar Ti:sapphire mendukung durasi singkat, sedangkan daya puncak pulsa tidak boleh disamakan dengan daya rata-rata sumber (Agrawal, 2021, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Ep adalah energi satu pulsa dalam joule (J), τp adalah durasi pulsa dalam sekon (s), dan Pp adalah daya puncak ideal dalam watt (W) dengan asumsi pendekatan energi dibagi durasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pp ≈ Ep/τp. Langkah 1: ubah energi pulsa ke joule dan durasi ke sekon; langkah 2: bagi energi dengan durasi untuk memperoleh daya puncak ideal dalam watt.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Ep = 1,0 μJ = 1,0 × 10^-6 J dan τp = 100 fs = 1,0 × 10^-13 s, Pp ≈ (1,0 × 10^-6)/(1,0 × 10^-13) = 1,0 × 10^7 W = 10 MW. Latihan: hitung daya puncak ideal untuk Ep = 2,0 μJ dan τp = 200 fs (Jawaban: 10 MW).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pemilihan pada medium aktif dan sasaran operasi CW atau ultrashort, bukan pada fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab D tentang waktu hidup fluoresensi dan menjadi penutup Bab 11 sebelum pembahasan bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut daya puncak 10 MW dari contoh sebagai daya rata-rata laser, karena daya rata-rata juga bergantung pada laju pengulangan pulsa dan bentuk pulsa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Laser Serat Optik (Fiber Laser) Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada struktur, pemompaan, pengelolaan panas, mutu berkas, dan perbandingan pemotongan fiber laser, tanpa menguraikan desain rinci resonator atau proses pemotongan lengkap.</p>
  <details>
  <summary><h3>A. Geometri pandu gelombang serat dopan Yb3+ (1070 nm) dan Er3+ (1550 nm)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada inti serat aktif, kelongsong, dan perambatan mode pada serat terdoping Yb3+ untuk sekitar 1070 nm serta Er3+ untuk sekitar 1550 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung luas penampang inti dari diameter yang diberikan dan membedakan peran inti aktif dari kelongsong serat.</p>
  <h4>Poin bahasan</h4><p>Inti serat berindeks bias lebih tinggi memandu cahaya, sedangkan ion Yb3+ dan Er3+ menyediakan penguatan pada pita emisi yang berbeda dan panjang gelombang operasi bergantung pada transisi serta desain resonator. Untuk inti berdiameter 20 µm, luas penampang geometrisnya sekitar 314 µm², tetapi luas efektif optik dapat berbeda karena distribusi medan mode. (Saleh &amp; Teich, 2019, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>d ialah diameter inti dalam meter (m), r=d/2 ialah jari-jari inti (m), A=πr² ialah luas penampang geometris (m²), Yb3+ ialah ion iterbium bermuatan tiga, dan Er3+ ialah ion erbium bermuatan tiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>A=π(d/2)². Langkah 1: ubah d=20 µm menjadi 20×10⁻⁶ m dan hitung r=10×10⁻⁶ m. Langkah 2: hitung A=π(10×10⁻⁶ m)²=3,14159265×10⁻¹⁰ m²=314,159265 µm².</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: inti serat Yb3+ berdiameter 20 µm memiliki A=314,159265 µm² berdasarkan geometri lingkaran. Latihan: hitung A untuk inti berdiameter 10 µm. (Jawaban: 78,539816 µm²)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.1 memperkenalkan geometri serat aktif dan diikuti Subbab 12.2 tentang pemompaan double-clad.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan luas inti geometris dengan luas efektif mode optik dapat menghasilkan perkiraan intensitas yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Konsep double-clad fiber untuk pemompaan dioda berdaya tinggi</h3></summary>
  <p><strong>Catatan:</strong> Uraian menitikberatkan pada inti aktif kecil dan kelongsong dalam berdiameter lebih besar yang menyalurkan cahaya pompa dari dioda berdaya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya pompa terserap sepanjang serat dari koefisien absorpsi dan panjang serat yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada serat double-clad, sinyal laser dipandu di inti aktif, sementara pompa dapat merambat di kelongsong dalam sehingga kopling dari dioda berdaya tinggi lebih toleran terhadap kualitas berkas pompa. Fraksi daya pompa terserap bergantung pada koefisien absorpsi efektif, panjang serat, dan rancangan kelongsong, bukan hanya pada daya masukan. (Svelto, 2010, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>P₀ ialah daya pompa masukan (W), Pₐ ialah daya pompa terserap (W), α ialah koefisien absorpsi efektif (m⁻¹), dan L ialah panjang serat aktif (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pₐ=P₀[1−exp(−αL)]. Langkah 1: hitung αL=(0,5 m⁻¹)(5 m)=2,5. Langkah 2: untuk P₀=100 W, hitung Pₐ=100[1−exp(−2,5)]=91,7915 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pompa 100 W melewati serat sepanjang 5 m dengan α=0,5 m⁻¹, sehingga daya terserap 91,7915 W menurut model eksponensial. Latihan: tentukan fraksi terserap untuk α=0,2 m⁻¹ dan L=5 m. (Jawaban: 63,2121%)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.2 melanjutkan geometri serat pada Subbab 12.1 dan menjadi dasar pembahasan pembuangan panas pada Subbab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh daya pompa yang masuk diserap serat mengabaikan transmisi pompa dan rugi kopling.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan pembuangan panas permukaan luas (tanpa lensa termal)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas rasio luas permukaan terhadap volume serat dan implikasinya bagi pembuangan panas, sekaligus membatasi klaim bahwa fiber laser bebas efek termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung luas permukaan silinder serat per panjang dan fluks panas rata-rata dari daya panas yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk serat silindris, luas permukaan samping per satuan panjang adalah πd, sehingga geometri serat mendukung pelepasan panas terdistribusi sepanjang jalur aktif. Serat tidak memiliki batang masif dengan lensa termal seperti konfigurasi tertentu, tetapi gradien suhu, tegangan termal, dan perubahan indeks bias tetap dapat memengaruhi sistem. (Saleh &amp; Teich, 2019, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>d ialah diameter luar serat (m), L ialah panjang serat (m), S=πdL ialah luas permukaan samping (m²), Q̇ ialah laju panas (W), dan q&#x27;&#x27;=Q̇/S ialah fluks panas rata-rata (W/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>S=πdL dan q&#x27;&#x27;=Q̇/S. Langkah 1: untuk d=400 µm dan L=1 m, hitung S=π(400×10⁻⁶ m)(1 m)=0,00125663706 m². Langkah 2: untuk Q̇=20 W, hitung q&#x27;&#x27;=20/0,00125663706=15.915,4943 W/m².</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: serat berdiameter 400 µm dan panjang 1 m yang melepas panas 20 W memiliki luas samping 0,00125663706 m² dan fluks rata-rata 15.915,4943 W/m². Latihan: hitung luas samping jika panjangnya 2 m dengan diameter sama. (Jawaban: 0,00251327412 m²)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.3 memakai geometri serat dari Subbab 12.1 dan konsep pompa Subbab 12.2, lalu mengantar ke mutu berkas pada Subbab 12.4.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan fiber laser sama sekali tidak mengalami efek termal keliru karena pemanasan tetap dapat mengubah indeks bias dan kondisi mekanis serat.</p>
  </details>
  <details>
  <summary><h3>D. Kualitas berkas M² mendekati 1 pada daya multi-kilowatt</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada faktor kualitas berkas M², hubungannya dengan parameter berkas, serta syarat bahwa nilai mendekati satu tidak otomatis berlaku untuk setiap laser fiber berdaya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung M² dari panjang gelombang, jari-jari pinggang berkas, dan divergensi setengah sudut.</p>
  <h4>Poin bahasan</h4><p>Untuk berkas dengan pinggang mendekati Gaussian, M² membandingkan hasil kali parameter berkas terukur dengan batas difraksi; nilai satu menunjukkan batas difraksi ideal. Fiber laser multi-kilowatt dapat mempertahankan M² mendekati satu pada rancangan dan kondisi operasi tertentu, tetapi daya tinggi saja tidak menjamin mutu berkas tersebut. (Svelto, 2010, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>M² ialah faktor kualitas berkas tanpa satuan, w₀ ialah jari-jari pinggang berkas (m), θ ialah divergensi setengah sudut dalam radian, dan λ ialah panjang gelombang (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>M²=πw₀θ/λ. Langkah 1: ubah θ=0,227 mrad menjadi 0,000227 rad dan gunakan w₀=1,5×10⁻³ m serta λ=1,07×10⁻⁶ m. Langkah 2: hitung M²=π(1,5×10⁻³)(0,000227)/(1,07×10⁻⁶)=0,9997, yang dibulatkan menjadi 1,000.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: berkas 1070 nm dengan w₀=1,5 mm dan θ=0,227 mrad menghasilkan M²=0,9997 berdasarkan rumus, atau 1,000 pada empat angka penting. Latihan: untuk w₀ dan λ yang sama tetapi θ=0,454 mrad, hitung M². (Jawaban: 1,9994)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.4 mengaitkan rancangan serat dan pengelolaan panas dari Subbab 12.1 sampai 12.3 dengan pembahasan pemotongan pada Subbab 12.5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap M² selalu sama dengan satu pada semua fiber laser multi-kilowatt mengabaikan pengaruh rancangan, mode, dan kondisi operasi.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan fiber laser vs CO2 pada pemotongan lembaran baja</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan dibatasi pada panjang gelombang, pengantaran berkas, dan energi laser per panjang lintasan sebagai konteks awal pemotongan baja lembaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi laser nominal per panjang lintasan dari daya dan kecepatan potong, lalu menjelaskan mengapa angka tersebut saja tidak menentukan mutu potong.</p>
  <h4>Poin bahasan</h4><p>Fiber laser sekitar 1,07 µm dan laser CO₂ sekitar 10,6 µm berbeda panjang gelombang, sehingga penyerapan pada baja, kebutuhan optik, dan kondisi proses dapat berbeda. Energi nominal per panjang lintasan P/v berguna untuk perbandingan awal, tetapi hasil potong juga dipengaruhi fokus, gas bantu, ketebalan, dan parameter proses lainnya. (Agrawal, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>P ialah daya laser (W), v ialah kecepatan potong (m/s), Eℓ=P/v ialah energi nominal per panjang lintasan (J/m), λ ialah panjang gelombang (m), dan CO₂ ialah laser yang menggunakan campuran gas berbasis karbon dioksida sebagai medium aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eℓ=P/v. Langkah 1: untuk fiber laser 6.000 W pada 0,1 m/s, hitung Eℓ=6.000/0,1=60.000 J/m. Langkah 2: untuk CO₂ 4.000 W pada 0,1 m/s, hitung Eℓ=4.000/0,1=40.000 J/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pada kecepatan sama 0,1 m/s, fiber laser 6 kW memberi energi nominal 60.000 J/m dan CO₂ 4 kW memberi 40.000 J/m; selisihnya 20.000 J/m, tanpa menyimpulkan mutu potong hanya dari angka ini. Latihan: hitung Eℓ untuk laser 3.000 W pada 0,05 m/s. (Jawaban: 60.000 J/m)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 12.5 merangkum implikasi mutu berkas Subbab 12.4 bagi perbandingan pemotongan fiber laser dan CO₂.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan fiber laser pasti memotong lebih cepat hanya dari panjang gelombangnya atau daya nominal mengabaikan parameter proses dan kondisi benda kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Operasi Q-Switched dan Mode-Locked pada Nd:YAG</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembangkitan, pemilihan, kestabilan, penggunaan, dan perlindungan optik pada Nd:YAG beroperasi Q-switched atau mode-locked, tanpa merancang sistem klinis untuk pasien.</p>
  <details>
  <summary><h3>A. Pembentukan pulsa nanodetik energi tinggi (mJ sampai J)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pelepasan energi tersimpan di Nd:YAG melalui Q-switching dan hubungan energi pulsa, durasi, daya puncak, serta laju pengulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya puncak pulsa Gaussian dari energi pulsa dan durasi FWHM dengan galat pembulatan kurang dari 1%.</p>
  <h4>Poin bahasan</h4><p>Q-switching menahan osilasi laser saat inversi populasi meningkat, lalu menaikkan faktor kualitas rongga dengan cepat sehingga energi dilepas sebagai pulsa singkat. Untuk pulsa Gaussian, energi pulsa berkaitan dengan daya puncak melalui durasi FWHM dan faktor bentuk 1,064 (Saleh &amp; Teich, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>E_p adalah energi pulsa dalam joule (J), τ adalah durasi FWHM dalam sekon (s), P_p adalah daya puncak dalam watt (W), dan f_rep adalah laju pengulangan dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_p = E_p/(1,064τ); P_avg = E_p f_rep. Langkah 1: ubah τ ke sekon dan masukkan E_p serta τ untuk memperoleh P_p. Langkah 2: kalikan E_p dengan f_rep untuk memperoleh daya rata-rata P_avg.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_p = 0,500 J dan τ = 10,0 ns = 1,00 × 10⁻⁸ s, P_p = 0,500/(1,064 × 1,00 × 10⁻⁸) = 4,699 × 10⁷ W = 46,99 MW. Latihan: hitung P_p untuk E_p = 0,200 J dan τ = 20,0 ns. (Jawaban: 9,40 MW)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pembentukan dan besaran pulsa Nd:YAG, bukan fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 13 setelah Bab 12 dan menjadi dasar pemilihan Q-switch pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan durasi FWHM sebagai lebar persegi panjang tanpa faktor bentuk Gaussian menghasilkan estimasi daya puncak yang tidak konsisten dengan profil pulsa.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Q-switch akusto-optik vs Pockels cell</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan mekanisme, kecepatan kendali, kebutuhan polarisasi, dan pertimbangan praktis dalam memilih Q-switch untuk rongga Nd:YAG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan kedua jenis Q-switch berdasarkan mekanisme kendali dan menghitung daya rata-rata dari energi pulsa serta frekuensi pengulangan.</p>
  <h4>Poin bahasan</h4><p>Q-switch akusto-optik mengubah rugi rongga melalui difraksi berkas oleh kisi akustik, sedangkan Pockels cell mengubah polarisasi melalui efek elektro-optik dan umumnya dipasangkan dengan polarizer. Pemilihan harus mempertimbangkan waktu buka, tegangan penggerak, rugi sisipan, dan laju pengulangan, bukan hanya energi pulsa (Saleh &amp; Teich, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Q-switch adalah elemen kendali faktor kualitas rongga; E_p adalah energi pulsa (J), f_rep adalah frekuensi pengulangan (Hz), dan P_avg adalah daya rata-rata (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_avg = E_p f_rep. Langkah 1: samakan satuan E_p ke joule dan f_rep ke hertz. Langkah 2: kalikan keduanya untuk memperoleh daya rata-rata dalam watt.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada Q-switch akusto-optik dan Pockels cell di Nd:YAG, bukan fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan menyiapkan konteks kestabilan pulsa pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Pockels cell menghasilkan pulsa tanpa polarizer mengabaikan bahwa perubahan polarisasi saja tidak cukup untuk mengendalikan rugi rongga.</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas pulsa pada aplikasi penandaan dan ablasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada variasi energi pulsa, daya rata-rata, dan konsistensi paparan sebagai parameter mutu proses penandaan dan ablasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien variasi energi pulsa dari simpangan baku dan nilai rata-rata serta menilai kestabilan berdasarkan batas yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Koefisien variasi energi pulsa memungkinkan kestabilan sumber dibandingkan tanpa bergantung langsung pada skala energi nominal. Pada penandaan dan ablasi, variasi energi, waktu tunda pemicu, dan perubahan ukuran berkas dapat mengubah dosis energi lokal serta hasil proses (Saleh &amp; Teich, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>CV adalah koefisien variasi tanpa satuan, s_E adalah simpangan baku energi pulsa (J), dan Ē adalah energi pulsa rata-rata (J); persentase CV dihitung dengan mengalikan rasio s_E/Ē dengan 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>CV = (s_E/Ē) × 100%. Langkah 1: hitung rasio simpangan baku terhadap energi rata-rata. Langkah 2: kalikan rasio tersebut dengan 100% dan bandingkan dengan batas kestabilan yang ditetapkan untuk proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Ē = 20,0 mJ dan s_E = 0,600 mJ, CV = (0,600/20,0) × 100% = 3,00%. Jika batas proses yang ditentukan adalah CV ≤ 5,00%, hasil ini memenuhi batas. Latihan: tentukan CV untuk Ē = 10,0 mJ dan s_E = 0,800 mJ. (Jawaban: 8,00%)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada metrik kestabilan pulsa untuk penandaan dan ablasi, bukan fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B dan mendahului bahasan aplikasi medis pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kestabilan energi pulsa dengan kestabilan daya rata-rata mengabaikan variasi energi tiap pulsa pada frekuensi pengulangan tetap.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi medis: terapi mata Nd:YAG capsulotomy</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prinsip penggunaan Nd:YAG Q-switched untuk membuka opasitas kapsul posterior setelah operasi katarak serta batas keselamatan bahasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan fungsi pulsa terfokus dan menghitung fluence rata-rata dari energi pulsa dan luas berkas pada model geometris yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Pada capsulotomy, pulsa Nd:YAG terfokus digunakan untuk membuat bukaan pada kapsul posterior yang mengalami opasifikasi, dengan penargetan dan kendali paparan ditentukan oleh tenaga klinis terlatih. Nilai energi dan fluence dalam contoh ini hanya ilustrasi perhitungan fisika, bukan parameter terapi atau panduan tindakan medis (Saleh &amp; Teich, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluence F adalah energi per luas dalam joule per meter persegi (J/m²); E_p adalah energi pulsa (J), d adalah diameter berkas (m), dan A = π(d/2)² adalah luas lingkaran (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>F = E_p/A = 4E_p/(πd²). Langkah 1: ubah diameter ke meter dan hitung A = π(d/2)². Langkah 2: bagi energi pulsa dengan A untuk memperoleh fluence dalam J/m².</p>
  <h4>Contoh &amp; latihan</h4><p>Model ilustratif dengan E_p = 1,50 mJ = 1,50 × 10⁻³ J dan d = 20,0 μm = 2,00 × 10⁻⁵ m memberi A = π(1,00 × 10⁻⁵)² = 3,14159 × 10⁻¹⁰ m² dan F = 4,77465 × 10⁶ J/m² = 477,465 J/cm². Latihan: hitung F untuk E_p = 1,00 mJ dan d = 40,0 μm. (Jawaban: 7,95775 × 10⁵ J/m² atau 79,5775 J/cm²)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan prinsip optik dan perhitungan ilustratif capsulotomy, bukan rekomendasi klinis, parameter terapi, atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C dan mendahului pencegahan kerusakan cermin pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fluence rata-rata pada luas berkas sebagai dosis klinis yang aman mengabaikan fokus, profil spasial, jaringan sasaran, dan penilaian tenaga medis.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan kerusakan cermin akibat fluence puncak tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perhitungan fluence pada cermin, profil spasial berkas, ambang kerusakan, dan margin keselamatan optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fluence rata-rata berkas lingkaran dan membandingkannya dengan ambang kerusakan yang diberikan untuk menentukan margin relatif.</p>
  <h4>Poin bahasan</h4><p>Kerusakan cermin bergantung pada fluence lokal, panjang gelombang, durasi pulsa, kualitas permukaan, kontaminasi, dan jumlah pulsa, sehingga ambang harus merujuk pada spesifikasi komponen untuk kondisi operasi yang sesuai. Penggunaan fluence rata-rata tanpa memperhitungkan profil spasial dapat meremehkan fluence puncak pada berkas Gaussian (Saleh &amp; Teich, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>F_avg adalah fluence rata-rata (J/m²), E_p adalah energi pulsa (J), d adalah diameter berkas lingkaran (m), dan F_th adalah ambang fluence kerusakan yang dinyatakan dalam satuan sama dengan F_avg.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_avg = 4E_p/(πd²); M = F_th/F_avg, dengan M sebagai rasio ambang terhadap fluence operasi. Langkah 1: hitung F_avg dari energi dan diameter berkas. Langkah 2: bagi F_th dengan F_avg untuk memperoleh rasio margin, lalu nilai kesesuaiannya terhadap kriteria desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_p = 0,800 J dan diameter berkas seragam d = 4,00 mm = 4,00 × 10⁻³ m, F_avg = 4(0,800)/(π(4,00 × 10⁻³)²) = 6,36620 × 10⁴ J/m² = 6,36620 J/cm². Jika ambang yang diberikan untuk kondisi yang sama adalah F_th = 10,0 J/cm², maka M = 10,0/6,36620 = 1,5708. Latihan: untuk E_p = 0,400 J dan diameter 4,00 mm, hitung F_avg. (Jawaban: 3,18310 J/cm²)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dibatasi pada fluence dan margin optik cermin Nd:YAG, bukan prosedur pengujian destruktif atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab D dan menutup rangkaian subbab Bab 13 sebelum Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan fluence rata-rata berkas Gaussian dengan ambang kerusakan tanpa koreksi profil dapat mengabaikan fluence puncak yang lebih tinggi di pusat berkas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perbandingan Teknis: HeNe, CO2, Nd:YAG, dan Fiber</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan HeNe, CO₂, Nd:YAG, dan fiber berdasarkan parameter kinerja, interaksi panjang gelombang dengan bahan, infrastruktur optik, biaya kepemilikan, serta kebutuhan aplikasi tanpa menguraikan rancangan rongga resonator atau fisika rinci laser dioda semikonduktor.</p>
  <details>
  <summary><h3>A. Matriks panjang gelombang, daya, efisiensi, kualitas berkas, biaya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan kisaran representatif dan membedakan angka karakteristik sumber dari spesifikasi model produk tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi panjang gelombang nominal tiap laser dan menghitung rasio daya keluaran terhadap daya listrik masukan dari data yang diberikan.</p>
  <h4>Poin bahasan</h4><p>HeNe merah lazim beroperasi pada 632,8 nm dengan daya kontinu dari orde miliwatt, sedangkan CO₂ beroperasi terutama pada 10,6 µm dan dapat tersedia dari orde watt hingga industri berdaya tinggi. Nd:YAG dan fiber umumnya beroperasi dekat 1064 nm; efisiensi, kualitas berkas, harga, dan biaya kepemilikan bergantung pada konfigurasi, daya, pendinginan, serta masa pakai komponen, sehingga perbandingan harus memakai spesifikasi produk dan kondisi ukur yang setara (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah panjang gelombang dalam meter atau nanometer; P_out adalah daya optik keluaran dalam watt; P_in adalah daya listrik masukan dalam watt; η adalah efisiensi konversi optik-listrik, tanpa satuan atau dinyatakan dalam persen; M² adalah faktor kualitas berkas tanpa satuan, dengan nilai ideal 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>η = P_out/P_in × 100%. Langkah 1: samakan satuan P_out dan P_in dalam watt; langkah 2: bagi P_out dengan P_in lalu kalikan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Laser dengan P_out = 20 W dan P_in = 1000 W memiliki η = 20/1000 × 100% = 2%. Latihan: jika P_out = 30 W dan P_in = 600 W, hitung η (Jawaban: 5%).</p>
  <h4>Batas Cakupan</h4><p>Kisaran kinerja dan biaya hanya dipakai sebagai pembanding awal dan tidak mencakup fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.A menetapkan parameter pembanding yang dipakai pada Subbab 14.B untuk menilai interaksi panjang gelombang dengan bahan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan daya optik keluaran dengan daya listrik masukan saat menghitung efisiensi.</p>
  </details>
  <details>
  <summary><h3>B. Serapan panjang gelombang pada logam vs plastik/kayu/jaringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kecenderungan serapan dan pantulan pada bahan dengan menekankan bahwa respons aktual bergantung pada komposisi, keadaan permukaan, dan kondisi proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih panjang gelombang kandidat berdasarkan bahan dan menjelaskan satu faktor material yang mengubah serapan efektif.</p>
  <h4>Poin bahasan</h4><p>Logam sering memantulkan kuat radiasi dekat inframerah pada permukaan awal, tetapi serapan dapat meningkat ketika permukaan meleleh atau berubah; CO₂ pada 10,6 µm lazim berinteraksi kuat dengan banyak polimer dan bahan organik, tetapi bukan aturan universal bagi semua formulasi. Kayu dan jaringan biologis bersifat heterogen serta mengandung air, sehingga respons terhadap 10,6 µm berbeda dari logam dan harus dinilai dengan data bahan serta prosedur keselamatan yang sesuai (Svelto, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah absorptansi, yaitu fraksi daya datang yang diserap tanpa satuan; R adalah reflektansi; T adalah transmitansi; untuk sampel pasif berlaku A + R + T = 1; λ dinyatakan dalam meter atau mikrometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>A = 1 − R − T. Langkah 1: ukur atau ambil R dan T pada panjang gelombang proses yang sama; langkah 2: hitung satu dikurangi jumlah R dan T.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel dengan R = 0,35 dan T = 0,05, A = 1 − 0,35 − 0,05 = 0,60 atau 60%. Latihan: jika R = 0,20 dan T = 0,10, hitung A (Jawaban: 0,70 atau 70%).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada kecenderungan serapan dan parameter material, bukan prosedur pemotongan, ablasi, atau terapi jaringan, serta tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.B memakai panjang gelombang dari matriks Subbab 14.A dan menjadi dasar pembahasan kompatibilitas optika pada Subbab 14.C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menganggap semua logam menyerap 1064 nm dengan nilai yang sama tanpa memperhitungkan paduan, oksidasi, kekasaran, dan sudut datang.</p>
  </details>
  <details>
  <summary><h3>C. Ketersediaan optika transmisi serat (1064 nm vs 10,6 µm)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan kemudahan penyaluran radiasi dekat inframerah melalui serat dari kendala transmisi radiasi CO₂ pada 10,6 µm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya yang tersisa setelah rugi transmisi dan menyimpulkan apakah suatu jalur serat layak untuk panjang gelombang yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Serat silika dan komponen optik terkait lazim tersedia untuk sekitar 1064 nm, tetapi tetap harus dipilih sesuai daya, jenis serat, dan batas kerusakan optik. Radiasi CO₂ pada 10,6 µm umumnya tidak disalurkan melalui serat silika biasa; sistemnya lazim memakai lintasan bebas dengan optik yang sesuai, sedangkan opsi pandu gelombang khusus memiliki batas aplikasi dan ketersediaan berbeda (Saleh &amp; Teich, 2019, Ch. 22).</p>
  <h4>Definisi &amp; notasi</h4><p>P_in dan P_out adalah daya optik sebelum dan sesudah lintasan dalam watt; L adalah rugi daya dalam desibel; α adalah koefisien atenuasi dalam dB/km; ℓ adalah panjang serat dalam kilometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_out = P_in × 10^(−L/10), dengan L = αℓ. Langkah 1: hitung L dari αℓ dengan satuan panjang yang konsisten; langkah 2: masukkan L ke persamaan daya untuk memperoleh P_out.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α = 3 dB/km, ℓ = 0,100 km, dan P_in = 10 W, L = 0,300 dB sehingga P_out = 10 × 10^(−0,300/10) W = 9,332543007 W. Latihan: jika rugi total 1,000 dB dan P_in = 5 W, hitung P_out (Jawaban: 3,971641 W).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup kompatibilitas transmisi dan rugi serat secara umum, bukan desain konektor berdaya tinggi atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.C menerapkan panjang gelombang dan serapan yang dibandingkan pada Subbab 14.A dan 14.B, lalu menyediakan kendala untuk keputusan pada Subbab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menyimpulkan bahwa serat silika standar dapat menyalurkan 10,6 µm hanya karena serat tersebut mampu menyalurkan 1064 nm.</p>
  </details>
  <details>
  <summary><h3>D. Perkiraan biaya operasional dan perawatan tabung/dioda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun estimasi biaya tahunan dengan memisahkan konsumsi listrik, komponen pengganti, dan biaya layanan dari harga beli awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung biaya energi tahunan dan biaya total tahunan berdasarkan jam operasi, daya masukan, tarif listrik, serta biaya perawatan yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Tabung HeNe dan tabung CO₂ memiliki kebutuhan penggantian atau servis yang bergantung pada model, jam operasi, kondisi penggunaan, dan ketersediaan suku cadang. Sumber Nd:YAG dan fiber berbasis pemompaan dioda juga memerlukan evaluasi umur pakai dioda, pendinginan, dan layanan pabrikan; angka biaya harus diperoleh dari penawaran serta data garansi untuk perangkat yang benar-benar dipilih (Silfvast, 2004, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>C_E adalah biaya energi dalam mata uang per tahun; P_in adalah daya listrik masukan dalam kilowatt; t adalah waktu operasi dalam jam per tahun; c_e adalah tarif listrik dalam mata uang per kilowatt-jam; C_M adalah biaya perawatan tahunan dalam mata uang per tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_tahunan = P_in t c_e + C_M. Langkah 1: hitung energi tahunan P_in t dalam kWh dengan P_in dalam kW; langkah 2: kalikan energi dengan tarif, lalu tambahkan C_M.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P_in = 2,00 kW, t = 1000 h/tahun, c_e = Rp1.500/kWh, dan C_M = Rp2.000.000/tahun, C_tahunan = 2,00 × 1000 × 1.500 + 2.000.000 = Rp5.000.000/tahun. Latihan: jika P_in = 1,50 kW dengan nilai t, c_e, dan C_M yang sama, hitung biaya tahunan (Jawaban: Rp4.250.000/tahun).</p>
  <h4>Batas Cakupan</h4><p>Estimasi dibatasi pada biaya energi dan perawatan tahunan yang dinyatakan, tidak mencakup depresiasi, biaya modal, atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.D menerapkan parameter daya dari Subbab 14.A dan ketersediaan komponen dari Subbab 14.C sebagai masukan bagi pemilihan pada Subbab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menghitung biaya listrik dari daya optik keluaran, bukan dari daya listrik masukan perangkat.</p>
  </details>
  <details>
  <summary><h3>E. Panduan keputusan pemilihan laser untuk laboratorium dan industri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah kebutuhan bahan, panjang gelombang, jalur optik, kualitas berkas, daya, dan biaya menjadi urutan keputusan yang dapat didokumentasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun pilihan awal dengan menyingkirkan kandidat yang tidak memenuhi kebutuhan bahan, panjang gelombang, daya, dan transmisi sebelum membandingkan biaya.</p>
  <h4>Poin bahasan</h4><p>Untuk aplikasi laboratorium, pilih sumber berdasarkan kebutuhan daya, kestabilan, kualitas berkas, serta kompatibilitas detektor dan optik; HeNe dapat sesuai untuk penyelarasan tampak berdaya rendah, sedangkan Nd:YAG atau fiber dapat dipertimbangkan untuk kebutuhan dekat inframerah. Untuk proses industri, evaluasi serapan bahan, kemampuan penyaluran, keselamatan, waktu operasi, dan layanan lokal secara bersama; tidak ada satu jenis laser yang unggul untuk seluruh material dan tugas (Saleh &amp; Teich, 2019, Ch. 22).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah skor keputusan tanpa satuan; w_i adalah bobot kriteria ke-i tanpa satuan dengan jumlah semua bobot sama dengan 1; r_i adalah nilai kandidat pada kriteria ke-i dalam skala 0 sampai 10; n adalah jumlah kriteria.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = Σ(i=1 sampai n) w_i r_i, dengan Σw_i = 1. Langkah 1: tetapkan bobot dan nilai kandidat hanya untuk kriteria yang lolos syarat wajib; langkah 2: kalikan tiap nilai dengan bobotnya, jumlahkan, lalu bandingkan skor kandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kriteria kompatibilitas bahan dan biaya dengan bobot 0,60 dan 0,40, kandidat A bernilai 8 dan 6 sehingga S_A = 0,60 × 8 + 0,40 × 6 = 7,2; kandidat B bernilai 7 dan 9 sehingga S_B = 0,60 × 7 + 0,40 × 9 = 7,8, maka B unggul menurut bobot tersebut. Latihan: untuk kandidat bernilai 9 pada kompatibilitas bahan dan 5 pada biaya dengan bobot sama, hitung S (Jawaban: 7,0).</p>
  <h4>Batas Cakupan</h4><p>Panduan ini merupakan penyaringan awal dan tidak menggantikan uji kelayakan, penilaian keselamatan, atau analisis fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab 14.E merangkum parameter pada Subbab 14.A sampai 14.D menjadi keputusan pemilihan yang dapat ditelusuri.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah memilih laser hanya berdasarkan daya nominal tanpa memastikan serapan bahan dan kompatibilitas jalur optiknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Industri dan Pengukuran Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan CO2, Nd:YAG, dan HeNe untuk pemrosesan material, pengukuran, penginderaan, serta pengendalian keselamatan, tanpa merinci rancangan sumber laser atau parameter proses yang khusus untuk suatu fasilitas.</p>
  <details>
  <summary><h3>A. Pemotongan dan pengelasan logam menggunakan CO2 dan Nd:YAG</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan penggunaan berkas CO2 dan Nd:YAG untuk pemotongan serta pengelasan logam berdasarkan daya, kecepatan gerak, dan energi per panjang lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi per panjang lintasan dari daya laser dan kecepatan gerak untuk menilai dua kondisi proses secara kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Pada pemrosesan logam, CO2 dan Nd:YAG dapat digunakan untuk pemotongan atau pengelasan, sedangkan hasil proses juga dipengaruhi absorpsi material, fokus, dan kondisi permukaan. Energi per panjang lintasan adalah ukuran masukan energi nominal, bukan jaminan mutu potongan atau sambungan (Svelto, 2010, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah daya laser dalam watt (W), v adalah kecepatan gerak dalam meter per sekon (m/s), dan q_l adalah energi per panjang lintasan dalam joule per meter (J/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>q_l=P/v. Langkah 1: samakan P dalam W dan v dalam m/s. Langkah 2: bagi P dengan v untuk memperoleh q_l dalam J/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: P=2.000 W dan v=0,010 m/s, sehingga q_l=2.000/0,010=200.000 J/m=200 kJ/m. Jawaban: energi per panjang lintasan nominal adalah 200 kJ/m. Latihan: untuk P=1.500 W dan v=0,015 m/s, hitung q_l (Jawaban: 100 kJ/m).</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada pemrosesan logam dengan CO2 dan Nd:YAG, bukan optimasi parameter produksi untuk mesin atau material tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan aplikasi industri pada 15.1 dan dilanjutkan oleh pengukiran atau marking presisi pada 15.2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan q_l yang sama dengan mutu hasil yang sama mengabaikan perbedaan absorpsi, fokus, dan dinamika kolam leleh.</p>
  </details>
  <details>
  <summary><h3>B. Pengukiran dan marking presisi pada baja dan semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan energi pulsa dan luas titik penyinaran untuk memperkirakan fluens nominal pada permukaan baja atau wafer semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fluens satu pulsa dari energi pulsa dan diameter titik berkas serta menyatakan hasilnya dalam J/m² dan J/cm².</p>
  <h4>Poin bahasan</h4><p>Fluens pulsa menyatakan energi yang jatuh per satuan luas dan berguna untuk membandingkan paparan nominal pada permukaan. Nilainya tidak dengan sendirinya menentukan kedalaman marking karena respons bergantung pada material, panjang gelombang, dan keadaan permukaan (Silfvast, 2004, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>E_p adalah energi pulsa dalam joule (J), d adalah diameter titik berkas dalam meter (m), A adalah luas titik berkas dalam meter persegi (m²), dan F adalah fluens dalam J/m²; 1 J/cm²=10.000 J/m².</p>
  <h4>Rumus &amp; prosedur</h4><p>A=π(d/2)² dan F=E_p/A. Langkah 1: hitung A dengan d dalam meter. Langkah 2: bagi E_p dengan A, lalu bagi hasil J/m² dengan 10.000 untuk memperoleh J/cm².</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: E_p=1,00 mJ=0,00100 J dan d=100 µm=0,000100 m, sehingga A=π(0,000050 m)²=7,8539816×10⁻⁹ m² dan F=127.323,954 J/m²=12,7323954 J/cm². Jawaban: fluens nominalnya 12,7324 J/cm². Latihan: jika E_p=0,500 mJ dengan diameter sama, hitung F (Jawaban: 6,36620 J/cm²).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada estimasi fluens untuk marking baja dan semikonduktor, bukan proses fabrikasi semikonduktor atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pemrosesan logam pada 15.1 dan mendahului pengukuran pergeseran dengan HeNe pada 15.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter berkas sebagai jari-jari dalam A=π(d/2)² menghasilkan luas empat kali terlalu besar dan fluens empat kali terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Pemakaian HeNe untuk interferometer pengukur pergeseran nanometer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengubahan perubahan fase interferensi HeNe menjadi pergeseran cermin pada interferometer refleksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran dari jumlah frinji dan panjang gelombang HeNe serta menjelaskan faktor dua pada konfigurasi refleksi.</p>
  <h4>Poin bahasan</h4><p>Pada interferometer refleksi, pergeseran cermin mengubah panjang lintasan optik pulang-pergi sehingga satu frinji bersesuaian dengan pergeseran cermin sebesar setengah panjang gelombang. Resolusi nanometer memerlukan pembacaan fase yang lebih halus daripada satu frinji penuh (Saleh &amp; Teich, 2019, Ch. 干).</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah panjang gelombang dalam vakum, dalam meter (m); N adalah jumlah frinji, tak berdimensi; dan Δx adalah pergeseran cermin dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δx=Nλ/2. Langkah 1: masukkan panjang gelombang dalam meter dan jumlah frinji. Langkah 2: kalikan N dengan λ lalu bagi dua untuk memperoleh Δx.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: untuk λ=632,8 nm=632,8×10⁻⁹ m dan N=100, Δx=100×632,8×10⁻⁹/2=31.640×10⁻⁹ m=31,64 µm. Jawaban: cermin bergeser 31,64 µm. Latihan: hitung pergeseran untuk N=10 frinji (Jawaban: 3,164 µm).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pengukuran pergeseran dengan interferometer HeNe, bukan kalibrasi lengkap ketertelusuran metrologi atau analisis semua sumber galat optik.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti marking presisi pada 15.2 dan dilanjutkan oleh penginderaan atmosfer pada 15.4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Δx=Nλ untuk interferometer refleksi mengabaikan lintasan pulang-pergi dan menggandakan hasil pergeseran.</p>
  </details>
  <details>
  <summary><h3>D. Penginderaan atmosfer dan pemantauan gas jejak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penaksiran kerapatan molekul gas penyerap dari transmisi terukur melalui lintasan atmosfer menggunakan hukum Beer-Lambert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kerapatan kolom gas dan fraksi campuran berdasarkan transmisi, panjang lintasan, dan penampang serapan yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Dalam pengukuran serapan, transmisi berkurang secara eksponensial terhadap penampang serapan, kerapatan molekul, dan panjang lintasan. Hasil kuantitatif bergantung pada pemilihan garis serapan serta kendali terhadap latar dan kondisi pengukuran (Saleh &amp; Teich, 2019, Ch. 22).</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah transmisi, tak berdimensi; σ adalah penampang serapan dalam m²; n adalah kerapatan molekul dalam m⁻³; L adalah panjang lintasan dalam m; dan x=n/n_air adalah fraksi campuran, tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>T=exp(−σnL), sehingga n=−ln(T)/(σL) dan x=n/n_air. Langkah 1: hitung n dari T, σ, dan L dengan satuan SI. Langkah 2: bagi n dengan kerapatan udara n_air untuk memperoleh fraksi campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: T=0,80, σ=1,00×10⁻²³ m², L=100 m, dan n_air=2,46×10²⁵ m⁻³. Maka n=−ln(0,80)/(1,00×10⁻²³×100)=2,2314355×10²⁰ m⁻³ dan x=9,07169×10⁻⁶=9,07169 ppm. Jawaban: kerapatan gas adalah 2,23144×10²⁰ m⁻³ dan fraksi campurannya 9,07169 ppm. Latihan: bila T=0,90 dengan nilai lain tetap, hitung x (Jawaban: 4,28314 ppm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada estimasi serapan gas atmosfer melalui hukum Beer-Lambert, bukan identifikasi semua interferen spektral atau prosedur pemantauan regulatori.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti interferometri HeNe pada 15.3 dan mendahului keselamatan ruang kerja pada 15.5.</p>
  <h4>Kesalahan umum</h4><p>Memakai logaritma basis 10 tanpa faktor konversi yang sesuai pada persamaan eksponensial menghasilkan kerapatan yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Keamanan ruang kerja dan sistem interlock pintu laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fungsi interlock pintu sebagai penghalang rekayasa yang menghentikan emisi berbahaya ketika akses ruang kerja terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjumlahkan waktu respons subsistem interlock dan membandingkannya dengan batas waktu yang ditetapkan dalam analisis keselamatan fasilitas.</p>
  <h4>Poin bahasan</h4><p>Interlock harus dirancang agar kondisi pintu terbuka membawa sistem ke keadaan aman dan kegagalan terdeteksi ditangani sesuai analisis risiko fasilitas. Pengujian berkala perlu memverifikasi sensor, logika kendali, dan elemen pemutus emisi sebagai satu rantai keselamatan (Svelto, 2010, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>t_s adalah waktu respons sensor, t_l adalah waktu respons logika, t_p adalah waktu pemutus emisi, dan t_r adalah waktu total, semuanya dalam milisekon (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_r=t_s+t_l+t_p. Langkah 1: catat waktu respons tiap subsistem dalam ms dari spesifikasi atau pengujian. Langkah 2: jumlahkan waktu tersebut dan bandingkan dengan batas fasilitas yang telah ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: hasil pengujian menunjukkan t_s=8 ms, t_l=7 ms, dan t_p=20 ms, sedangkan batas waktu fasilitas adalah 50 ms. Maka t_r=8+7+20=35 ms, yang lebih kecil 15 ms daripada batas tersebut. Jawaban: rantai memenuhi batas waktu contoh 50 ms, dengan tetap memerlukan verifikasi fungsi keseluruhan. Latihan: jika t_p menjadi 40 ms, hitung t_r dan tentukan apakah memenuhi batas 50 ms (Jawaban: 55 ms, tidak memenuhi).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup prinsip interlock pintu dan pemeriksaan waktu respons, bukan rancangan rangkaian rinci atau pengganti standar keselamatan dan penilaian risiko setempat.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian aplikasi Bab 15 setelah penginderaan atmosfer pada 15.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu tunda sensor saja sebagai waktu penghentian emisi mengabaikan waktu logika dan pemutus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Troubleshooting dan Perawatan Laser Gas/Solid-State</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi troubleshooting pada gejala, pemeriksaan noninvasif, dan perawatan terjadwal HeNe, CO2, serta Nd:YAG, dengan pekerjaan di dalam rongga atau pada sistem bertegangan tinggi dilakukan hanya oleh teknisi berwenang sesuai manual pabrikan.</p>
  <details>
  <summary><h3>A. Penurunan daya HeNe akibat kebocoran helium atau kotoran optik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan penurunan keluaran yang konsisten dengan perubahan campuran gas dari penurunan akibat kontaminasi permukaan optik melalui pemeriksaan daya dan riwayat pemakaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung persentase penurunan daya dari dua pengukuran terkalibrasi dan mencatat hasilnya tanpa membuka tabung laser.</p>
  <h4>Poin bahasan</h4><p>Ukur daya keluaran pada kondisi operasi yang sama dengan detektor terkalibrasi, lalu bandingkan dengan nilai acuan dan riwayat alat sebelum menyimpulkan penyebabnya. Jangan membuka tabung HeNe atau membersihkan optik internal; serahkan dugaan kebocoran dan kontaminasi internal kepada teknisi berwenang (Svelto, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>P_0 adalah daya acuan dalam watt (W), P adalah daya terukur dalam W, dan D adalah penurunan relatif dalam persen (%); kebocoran helium berarti berkurangnya helium dari tabung tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>D = 100(P_0 - P)/P_0. Langkah 1: ukur P_0 dan P dengan alat serta kondisi yang sama. Langkah 2: masukkan kedua nilai ke persamaan dan laporkan D dengan jumlah angka penting sesuai ketelitian alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Daya acuan 1,00 mW dan daya terukur 0,82 mW menghasilkan D = 100(1,00 - 0,82)/1,00 = 18%. Latihan: jika daya turun dari 0,80 mW menjadi 0,72 mW, berapa D? (Jawaban: 10%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pembongkaran tabung, pengisian gas, atau fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian troubleshooting dan dilanjutkan oleh Subbab B tentang penyelarasan cermin rongga resonator.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan daya sebagai bukti tunggal kebocoran helium adalah keliru karena kontaminasi optik, penuaan tabung, dan perubahan kondisi pengukuran juga dapat menurunkan pembacaan.</p>
  </details>
  <details>
  <summary><h3>B. Penyelarasan ulang (alignment) cermin rongga resonator</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali dampak perubahan sudut cermin terhadap pergeseran sumbu berkas dan menetapkan batas pekerjaan alignment pada prosedur aman pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perkiraan pergeseran sumbu berkas akibat perubahan sudut kecil pada satu cermin untuk menilai kebutuhan pemeriksaan teknisi.</p>
  <h4>Poin bahasan</h4><p>Perubahan sudut cermin sebesar θ mengubah arah pantulan sekitar 2θ, sehingga pergeseran pada jarak L dapat diperkirakan dengan geometri sudut kecil. Pengamatan dan penyetelan rongga hanya boleh dilakukan dengan prosedur pabrikan, interlock, dan perlindungan laser yang sesuai; jangan melihat berkas langsung atau mengubah cermin saat sistem berenergi terbuka (Silfvast, 2004, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>θ adalah perubahan sudut cermin dalam radian (rad), L adalah jarak rambat dalam meter (m), dan x adalah pergeseran melintang berkas dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>x ≈ 2Lθ untuk sudut kecil. Langkah 1: ubah sudut dari derajat ke radian bila diperlukan. Langkah 2: kalikan 2L dengan θ untuk memperoleh perkiraan x.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 0,50 m dan θ = 0,10 mrad = 0,00010 rad, x ≈ 2(0,50)(0,00010) = 0,00010 m = 0,10 mm. Latihan: jika L = 0,40 m dan θ = 0,050 mrad, hitung x. (Jawaban: 0,040 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada perkiraan geometris dan keselamatan alignment, tanpa membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab A dan dilanjutkan oleh Subbab C tentang pencegahan kerusakan termal lensa ZnSe.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan x = Lθ untuk cermin pemantul mengabaikan perubahan arah pantulan sebesar kira-kira dua kali perubahan sudut cermin.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan kerusakan termal lensa ZnSe laser CO2 akibat debu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengaitkan daya laser yang diserap kontaminan pada lensa ZnSe dengan pemanasan lokal serta menekankan inspeksi dan pembersihan sesuai petunjuk pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya yang diserap dari fraksi absorpsi yang diketahui dan mengidentifikasi kapan inspeksi oleh teknisi diperlukan.</p>
  <h4>Poin bahasan</h4><p>Debu pada optik CO2 dapat menyerap sebagian energi berkas dan membentuk titik panas, sehingga inspeksi harus dilakukan dalam keadaan aman dan pembersihan mengikuti prosedur khusus optik ZnSe dari pabrikan. Jangan menyentuh permukaan lensa atau membersihkan optik saat laser aktif; ZnSe juga memerlukan penanganan yang mencegah paparan debu materialnya (Saleh &amp; Teich, 2019, Ch. 16).</p>
  <h4>Definisi &amp; notasi</h4><p>P_in adalah daya datang dalam watt (W), f adalah fraksi daya terserap tanpa satuan, dan P_abs adalah daya terserap dalam W.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_abs = fP_in. Langkah 1: nyatakan persen absorpsi sebagai fraksi dengan membaginya dengan 100. Langkah 2: kalikan fraksi tersebut dengan P_in untuk memperoleh daya terserap.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P_in = 40 W dan fraksi absorpsi pada kontaminan diperkirakan 0,002, maka P_abs = 0,002(40) = 0,080 W. Latihan: pada P_in = 25 W dan absorpsi 0,4%, tentukan P_abs. (Jawaban: 0,10 W).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas risiko kontaminasi dan perawatan lensa ZnSe, bukan fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab B dan dilanjutkan oleh Subbab D tentang flashlamp serta air deionisasi Nd:YAG.</p>
  <h4>Kesalahan umum</h4><p>Mengusap debu pada lensa dengan kain biasa saat optik terpasang dapat menggores permukaan atau menyebarkan kontaminan, bukan menghilangkan risiko titik panas.</p>
  </details>
  <details>
  <summary><h3>D. Degradasi flashlamp dan perawatan air deionisasi (DI water) Nd:YAG</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemantauan perubahan energi keluaran flashlamp dan pemeriksaan mutu air pendingin menurut batas resistivitas, aliran, serta jadwal servis pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan energi keluaran relatif terhadap nilai acuan dan mencatat parameter mutu air untuk dibandingkan dengan spesifikasi unit.</p>
  <h4>Poin bahasan</h4><p>Penurunan energi keluaran yang berulang pada pengukuran terkontrol dapat menandakan degradasi flashlamp atau masalah lain, sehingga penggantian ditentukan dengan diagnostik dan batas umur pabrikan. Pantau resistivitas atau konduktivitas, suhu, aliran, dan kondisi sirkuit DI water sesuai spesifikasi; jangan menyentuh rangkaian lampu bertegangan tinggi atau mengubah kimia pendingin tanpa persetujuan teknis (Svelto, 2010, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>E_0 adalah energi acuan per pulsa dalam joule (J), E adalah energi terukur per pulsa dalam J, dan D adalah penurunan energi relatif dalam persen (%); DI water adalah air deionisasi untuk sirkuit pendingin sesuai spesifikasi pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>D = 100(E_0 - E)/E_0. Langkah 1: ambil nilai acuan dan nilai terukur dengan instrumen serta kondisi operasi yang sama. Langkah 2: hitung D dan bandingkan hasilnya dengan ambang servis pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_0 = 0,50 J dan E = 0,45 J, maka D = 100(0,50 - 0,45)/0,50 = 10%. Latihan: jika E_0 = 0,80 J dan E = 0,76 J, tentukan D. (Jawaban: 5%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perawatan pada pemantauan flashlamp dan pendingin Nd:YAG, tanpa membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab C dan dilanjutkan oleh Subbab E tentang pemeriksaan pola mode TEM_00.</p>
  <h4>Kesalahan umum</h4><p>Mengisi sirkuit pendingin dengan air yang tidak memenuhi spesifikasi pabrikan dapat menurunkan mutu pendinginan dan meningkatkan risiko korosi atau gangguan listrik.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan mode TEM_00 dari pola bintik panas (burn paper)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan pola berkas sebagai pemeriksaan kualitatif profil keluaran, dengan burn paper hanya ditangani dalam sistem tertutup dan oleh personel terlatih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio intensitas pusat terhadap rerata intensitas untuk data profil yang tersedia dan membedakan hasil ukur kuantitatif dari indikasi visual.</p>
  <h4>Poin bahasan</h4><p>Profil Gaussian ideal mode TEM_00 memiliki intensitas pusat tertinggi dan menurun terhadap jarak radial, sedangkan bekas bakar saja tidak membuktikan mode karena respons kertas dipengaruhi energi, durasi, dan ambang kerusakan. Gunakan kamera atau profiler berperingkat sesuai panjang gelombang dan daya; burn paper hanya boleh digunakan pada jalur berkas tertutup dengan prosedur keselamatan laser yang disetujui (Agrawal, 2021, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>TEM_00 adalah mode transversal dasar; I_0 adalah intensitas pada pusat berkas dalam watt per meter persegi (W/m²), I_avg adalah intensitas rerata pada area ukur dalam W/m², dan R = I_0/I_avg adalah rasio tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = I_0/I_avg. Langkah 1: peroleh I_0 dan I_avg dari profiler terkalibrasi pada kondisi pengukuran yang sama. Langkah 2: bagi I_0 dengan I_avg dan gunakan pola spasial lengkap, bukan R saja, untuk evaluasi mode.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika I_0 = 120 W/m² dan I_avg = 60 W/m², maka R = 120/60 = 2,0. Latihan: jika I_0 = 90 W/m² dan I_avg = 45 W/m², tentukan R. (Jawaban: 2,0).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemeriksaan profil keluaran HeNe, CO2, atau Nd:YAG dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian setelah Subbab D dan mengaitkan hasil pemeriksaan pola dengan tindak lanjut servis pada Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mode TEM_00 hanya dari satu bekas bakar berbentuk bulat adalah tidak sah karena pola tersebut tidak mengukur distribusi intensitas secara kuantitatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Parameter dan Rumus Desain Cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum data, persamaan pendekatan, konversi satuan, dan pemeriksaan keselamatan untuk laser HeNe, CO2, Nd:YAG, Ruby, dan Ti:Sapphire tanpa menggantikan analisis desain rinci atau penilaian keselamatan profesional.</p>
  <details>
  <summary><h3>A. Tabel Sifat Spektroskopi HeNe, CO2, Nd:YAG, Ruby, dan Ti:Sapphire</h3></summary>
  <p><strong>Catatan:</strong> Tabel membandingkan panjang gelombang keluaran yang lazim, medium aktif, transisi atau pita emisi, dan ciri spektral utama kelima laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencocokkan lima medium aktif dengan rentang panjang gelombang dan jenis transisi yang benar.</p>
  <h4>Poin bahasan</h4><p>HeNe merah lazim beroperasi pada 632,8 nm, CO2 pada 10,6 µm, Nd:YAG pada 1064 nm, Ruby pada 694,3 nm, sedangkan Ti:Sapphire mempunyai pita emisi lebar yang memungkinkan penyetelan kira-kira 650 hingga 1100 nm. Nilai tersebut merupakan garis atau rentang representatif, bukan jaminan bahwa setiap rancangan menghasilkan tepat panjang gelombang itu (Silfvast, 2004, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah panjang gelombang dalam meter (m), ν adalah frekuensi dalam hertz (Hz), Δλ adalah lebar spektral dalam meter (m), dan medium aktif adalah gas atau padatan yang menyediakan transisi optik.</p>
  <h4>Rumus &amp; prosedur</h4><p>ν = c/λ. Langkah 1: ubah λ ke meter. Langkah 2: hitung ν dengan c = 299 792 458 m/s. Contoh tabel ringkas: HeNe, campuran He-Ne, 632,8 nm, emisi tampak; CO2, campuran gas dengan molekul CO2, 10,6 µm, transisi vibrasi-rotasi inframerah; Nd:YAG, Nd3+:Y3Al5O12, 1064 nm, transisi ion Nd3+; Ruby, Cr3+:Al2O3, 694,3 nm, transisi ion Cr3+; Ti:Sapphire, Ti3+:Al2O3, emisi lebar sekitar 650-1100 nm.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk garis HeNe 632,8 nm, ν = 299 792 458/(632,8 × 10^-9) = 4,738 × 10^14 Hz (pembulatan 4 angka penting). Latihan: hitung frekuensi Nd:YAG pada 1064 nm (Jawaban: 2,818 × 10^14 Hz, 4 angka penting).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada sifat spektroskopi representatif dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi acuan panjang gelombang untuk subbab B sebelum penerapan rumus dan pemeriksaan keselamatan pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut 10,6 µm sebagai keluaran utama semua laser CO2 tanpa menyatakan bahwa garis emisi lain juga tersedia.</p>
  </details>
  <details>
  <summary><h3>B. Kumpulan Rumus Cepat: Gain, Thermal Lensing, SHG, dan Efisiensi Wall-Plug</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan persamaan pendekatan untuk penguatan intensitas, lensa termal, pembangkitan harmonik kedua, dan efisiensi listrik-ke-optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung empat besaran desain dasar dari parameter masukan yang dinyatakan dengan satuan konsisten.</p>
  <h4>Poin bahasan</h4><p>Untuk medium dua tingkat, koefisien gain kecil-sinyal dapat ditulis g = σeN2 - σaN1; pada pendekatan garis yang sama dan penampang serapan-emisi setara, bentuk sederhananya g = σ(N2 - N1). Lensa termal dan SHG sangat bergantung pada geometri, distribusi panas, serta pencocokan fase, sehingga rumus ringkas di sini adalah pendekatan dengan asumsi yang harus disebutkan (Saleh &amp; Teich, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>g adalah koefisien gain dalam m^-1; σe dan σa adalah penampang emisi dan serapan dalam m²; N2 dan N1 adalah rapat populasi dalam m^-3; κ adalah konduktivitas termal dalam W m^-1 K^-1; dn/dT adalah koefisien termo-optik dalam K^-1; Pabs dan Pω adalah daya dalam W; L adalah panjang kristal dalam m; ηwp adalah efisiensi wall-plug tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gain: g = σeN2 - σaN1. Lensa termal perkiraan untuk pemanasan paraksial: 1/f ≈ C(Pabs/κw²)(dn/dT), dengan C faktor geometri tanpa satuan dan w jari-jari berkas dalam m. SHG tak jenuh: P2ω ≈ ηnorm Pω²L² sinc²(ΔkL/2). Efisiensi: ηwp = Popt/Pelec. Langkah 1: masukkan besaran dalam satuan SI dan nyatakan asumsi, termasuk C atau ηnorm. Langkah 2: hitung besaran keluaran dan periksa dimensinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Popt = 12 W dan Pelec = 240 W, ηwp = 12/240 = 0,0500 = 5,00%. Latihan: laser menghasilkan 8 W optik dari masukan listrik 200 W (Jawaban: ηwp = 0,0400 = 4,00%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan rumus dibatasi pada model pendekatan dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai parameter medium dari subbab A dan menyiapkan konteks daya serta fokus berkas untuk daftar periksa subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai rumus SHG tak jenuh pada konversi tinggi tanpa memperhitungkan deplesi gelombang fundamental dan pencocokan fase.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Sebelum Menyalakan Laser Daya Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa menekankan pengendalian akses, pengungkung berkas, perlindungan yang sesuai panjang gelombang, dan pemeriksaan sistem sebelum emisi diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi seluruh butir keselamatan yang tercantum sebelum mengizinkan laser daya tinggi menyala.</p>
  <h4>Poin bahasan</h4><p>Sebelum pengoperasian, tetapkan area terkendali, kendali akses, penghentian darurat, penutup atau pengungkung berkas, terminator berkas yang sesuai, serta prosedur tertulis dan petugas yang berwenang. Kacamata pelindung harus memiliki rentang panjang gelombang dan densitas optik yang sesuai terhadap paparan yang dinilai, dan tidak menggantikan pengungkung atau pengendalian rekayasa (Silfvast, 2004, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>OD adalah densitas optik tanpa satuan dan didefinisikan sebagai OD = log10(1/T), dengan T transmitansi; terminator berkas adalah komponen yang menyerap atau mengurung berkas; interlock adalah mekanisme yang mencegah emisi saat kondisi pengaman tidak terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>OD = log10(1/T). Langkah 1: tentukan transmitansi maksimum T yang diizinkan dari penilaian paparan dan filter. Langkah 2: hitung OD minimum, lalu verifikasi sertifikasi pelindung serta kesesuaiannya dengan panjang gelombang dan prosedur setempat. Periksa juga penutup, interlock, terminator, jalur berkas, akses, dan fungsi penghentian darurat sebelum mengaktifkan sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk transmitansi yang diizinkan T = 10^-4, OD minimum = log10(10^4) = 4, sehingga diperlukan OD sekurang-kurangnya 4 pada panjang gelombang terkait, setelah penilaian keselamatan yang kompeten. Latihan: tentukan OD untuk T = 10^-5 (Jawaban: OD = 5).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada daftar pemeriksaan umum dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan keluaran dan besaran optik dari subbab A dan B, lalu mendahului perbandingan bahaya panjang gelombang pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan keselamatan yang nyata ialah menganggap kacamata dengan label OD tinggi otomatis melindungi pada panjang gelombang yang tidak tercantum pada spesifikasinya.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kelas Keamanan Mata pada 532 nm, 632,8 nm, 1064 nm, dan 10,6 µm</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan bahaya biologis menurut panjang gelombang dari kelas produk laser yang ditetapkan berdasarkan emisi yang dapat diakses dan standar yang berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa panjang gelombang saja tidak cukup untuk menetapkan kelas keselamatan laser.</p>
  <h4>Poin bahasan</h4><p>Radiasi 532 nm, 632,8 nm, dan 1064 nm dapat mencapai retina melalui media optik mata, sedangkan 10,6 µm terutama diserap di bagian depan mata; radiasi inframerah tak tampak tetap berbahaya dan tidak memicu respons menghindar yang andal. Kelas keselamatan tidak dapat ditentukan dari panjang gelombang saja, karena juga bergantung pada daya atau energi, durasi, geometri, aksesibilitas, dan standar klasifikasi yang diterapkan (Silfvast, 2004, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas laser adalah kategori produk berdasarkan batas emisi yang dapat diakses menurut standar yang berlaku; MPE adalah paparan maksimum yang diizinkan; λ dinyatakan dalam nm atau µm dan paparan dinilai pada kondisi serta durasi yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus kelas yang hanya memakai λ. Langkah 1: catat panjang gelombang, daya atau energi, durasi, ukuran dan divergensi berkas, serta kondisi akses. Langkah 2: bandingkan emisi yang dapat diakses dengan standar klasifikasi dan batas paparan yang berlaku melalui penilaian keselamatan kompeten. Perbandingan kualitatif: 532 nm, tampak hijau dan berpotensi bahaya retina; 632,8 nm, tampak merah dan berpotensi bahaya retina; 1064 nm, tak tampak dan berpotensi bahaya retina; 10,6 µm, tak tampak dan terutama berbahaya bagi kornea serta permukaan mata.</p>
  <h4>Contoh &amp; latihan</h4><p>Sumber 1064 nm yang tak tampak tidak dapat dinyatakan aman hanya karena berkasnya tidak terlihat; kelasnya harus ditentukan dari emisi yang dapat diakses dan standar yang berlaku. Latihan: apakah λ = 532 nm saja cukup untuk menetapkan kelas (Jawaban: tidak, diperlukan data emisi yang dapat diakses dan kondisi pengukuran menurut standar).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada perbandingan bahaya mata kualitatif dan tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan panjang gelombang pada subbab A dan melengkapi pemeriksaan operasional subbab C sebelum konversi paparan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis dan keselamatan ialah menyamakan panjang gelombang dengan kelas laser, padahal kelas bergantung pada emisi yang dapat diakses dan parameter lainnya.</p>
  </details>
  <details>
  <summary><h3>E. Konversi Satuan Fluence (J/cm²) dan Iradiansi (W/cm²)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan faktor konversi tepat dari satuan per sentimeter persegi ke satuan SI dan menghubungkan fluence dengan iradiansi untuk paparan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi fluence dan iradiansi ke satuan SI serta menghitung salah satunya dari yang lain ketika durasi dan kondisi paparan diketahui.</p>
  <h4>Poin bahasan</h4><p>Karena 1 cm² = 10^-4 m², maka 1 J/cm² = 10^4 J/m² dan 1 W/cm² = 10^4 W/m². Untuk iradiansi konstan selama waktu t, fluence F = I t; untuk iradiansi yang berubah terhadap waktu, F = ∫I(t)dt (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah fluence dalam J/m² atau J/cm²; I adalah iradiansi dalam W/m² atau W/cm²; t adalah waktu dalam sekon (s); A adalah luas dalam m² atau cm².</p>
  <h4>Rumus &amp; prosedur</h4><p>1 J/cm² = 10^4 J/m²; 1 W/cm² = 10^4 W/m²; F = It untuk I konstan; I = P/A. Langkah 1: ubah luas dengan 1 cm² = 10^-4 m² atau gunakan faktor 10^4 untuk besaran per luas dari cm² ke m². Langkah 2: untuk paparan konstan kalikan I dengan t untuk memperoleh F, dengan satuan waktu dalam sekon.</p>
  <h4>Contoh &amp; latihan</h4><p>I = 2,00 W/cm² selama 3,00 s menghasilkan F = 6,00 J/cm² = 60 000 J/m². Latihan: konversikan 0,250 W/cm² ke W/m² (Jawaban: 2500 W/m²).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada konversi satuan dan hubungan paparan sederhana, serta tidak membahas fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 17 dengan satuan yang digunakan dalam penilaian paparan pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan hitung yang umum ialah mengalikan nilai J/cm² dengan 10^-4 ketika mengubahnya menjadi J/m², padahal faktor yang benar adalah 10^4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Laser Dioda dan Semikonduktor (Buku 28)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum batas praktis laser gas dan laser batang solid-state serta menyiapkan peralihan konseptual ke Buku 28 tanpa menguraikan fisika rinci laser dioda semikonduktor.</p>
  <details>
  <summary><h3>A. Keterbatasan ukuran dan efisiensi laser gas serta batang solid-state</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kebutuhan volume medium aktif, sistem pelepasan panas, dan efisiensi listrik-ke-optik sebagai kendala praktis laser gas dan laser batang Nd:YAG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung efisiensi listrik-ke-optik dari daya masukan dan daya keluaran serta menafsirkan hasilnya sebagai salah satu ukuran kinerja sistem.</p>
  <h4>Poin bahasan</h4><p>Laser gas memerlukan tabung pelepasan dan catu daya yang sesuai, sedangkan laser batang solid-state perlu membuang panas yang terbentuk dalam medium aktif. Efisiensi listrik-ke-optik didefinisikan sebagai daya optik keluaran dibagi daya listrik masukan dan tidak dengan sendirinya menyatakan efisiensi konversi kuantum. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>P_in adalah daya listrik masukan dalam watt (W), P_out adalah daya optik keluaran dalam watt (W), dan η_wp adalah efisiensi listrik-ke-optik, besaran tanpa satuan yang lazim dinyatakan dalam persen (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>η_wp = P_out/P_in; langkah kerja: 1) samakan satuan P_out dan P_in dalam W; 2) bagi P_out dengan P_in lalu kalikan 100% untuk menyatakan hasil sebagai persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Laser menerima P_in = 1.000 W dan menghasilkan P_out = 20 W, sehingga η_wp = 20/1.000 = 0,020 = 2,0%; jawaban: efisiensi listrik-ke-optiknya 2,0%. Latihan: jika P_in = 800 W dan P_out = 16 W, hitung η_wp (Jawaban: 2,0%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan kendala ukuran dan efisiensi secara sistem, bukan membahas rancangan rinci tabung gas, rongga laser, atau mekanisme termal batang.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan pembahasan laser gas dan solid-state sebelumnya dan mengantar ke Subbab B tentang penggunaan laser dioda sebagai pompa.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut P_out/P_in sebagai efisiensi kuantum, padahal rasio itu adalah efisiensi daya listrik-ke-optik.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan menuju laser dioda sebagai pompa DPSSL</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peran laser dioda sebagai sumber pompa optik untuk laser solid-state yang dipompa dioda atau DPSSL serta batas energi foton akibat perbedaan panjang gelombang pompa dan keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas efisiensi energi foton ideal dari panjang gelombang pompa dan keluaran untuk satu foton keluaran per foton pompa.</p>
  <h4>Poin bahasan</h4><p>Pada DPSSL, laser dioda memasok cahaya pompa yang diserap medium aktif, sehingga pemompaan optik dapat menggantikan sumber pompa lain pada sistem solid-state. Untuk satu foton pompa yang menghasilkan paling banyak satu foton keluaran, batas rasio energi foton ideal adalah λ_p/λ_L bila λ_p lebih pendek daripada λ_L. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>DPSSL adalah laser solid-state yang dipompa laser dioda; λ_p adalah panjang gelombang pompa dan λ_L panjang gelombang keluaran, keduanya dalam meter (m) atau nanometer (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>η_q,ideal = E_L/E_p = λ_p/λ_L; langkah kerja: 1) nyatakan kedua panjang gelombang dalam satuan yang sama; 2) bagi λ_p dengan λ_L dan kalikan 100% untuk memperoleh batas rasio energi foton ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ_p = 808 nm dan λ_L = 1.064 nm, η_q,ideal = 808/1.064 = 0,7593984962, sehingga 75,94% (empat angka penting); jawaban: batas rasio energi foton idealnya 75,94%. Latihan: hitung batas ideal untuk 885 nm menuju 1.064 nm (Jawaban: 83,18%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memperkenalkan fungsi pemompaan dan batas energi foton DPSSL, bukan fisika rinci laser dioda semikonduktor yang menjadi cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan Subbab A tentang kendala laser konvensional dan menyiapkan perbandingan tingkat energi pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menganggap rasio λ_p/λ_L sebagai efisiensi aktual DPSSL, sebab rugi serapan, konversi, dan ekstraksi dapat menurunkannya.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan transisi atomik diskrit dan pita energi semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan konseptual antara tingkat energi diskrit pada atom atau ion aktif dan pita energi pada bahan semikonduktor tanpa menguraikan mekanisme laser semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah panjang gelombang menjadi energi foton dan menjelaskan secara ringkas perbedaan tingkat diskrit dengan pita energi.</p>
  <h4>Poin bahasan</h4><p>Transisi laser pada ion aktif seperti Nd³⁺ dalam kristal Nd:YAG melibatkan tingkat energi yang terdefinisi, sedangkan pada semikonduktor keadaan elektronik tersusun dalam pita valensi dan pita konduksi. Energi foton terkait dengan panjang gelombangnya melalui E = hc/λ, sehingga panjang gelombang dapat digunakan untuk memperkirakan skala energi transisi. (Saleh &amp; Teich, 2019, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah energi foton dalam joule (J), h = 6,62607015 × 10⁻³⁴ J·s adalah konstanta Planck, c = 299.792.458 m/s adalah laju cahaya vakum, dan λ adalah panjang gelombang dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ; langkah kerja: 1) ubah λ ke meter; 2) substitusikan h, c, dan λ untuk memperoleh E dalam joule, lalu bagi dengan 1,602176634 × 10⁻¹⁹ J/eV jika diperlukan dalam elektronvolt.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 1.064 nm = 1,064 × 10⁻⁶ m, E = (6,62607015 × 10⁻³⁴)(299.792.458)/(1,064 × 10⁻⁶) = 1,867006 × 10⁻¹⁹ J = 1,165214 eV; jawaban: energi foton sekitar 1,867 × 10⁻¹⁹ J atau 1,165 eV. Latihan: hitung energi foton pada 532 nm (Jawaban: sekitar 3,734 × 10⁻¹⁹ J atau 2,331 eV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada perbedaan representasi tingkat energi dan hubungan energi foton dengan panjang gelombang, bukan teori pita, rekombinasi, atau penguatan laser dioda.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab B tentang pemompaan DPSSL dan menjadi landasan istilah bagi peta belajar pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyamakan transisi diskrit ion Nd³⁺ dengan transisi antarpita semikonduktor karena keduanya sama-sama dapat menghasilkan foton.</p>
  </details>
  <details>
  <summary><h3>D. Peta belajar lanjutan menuju spektroskopi dan optika kuantum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada urutan belajar yang menghubungkan pemahaman panjang gelombang dan energi foton dengan resolusi spektroskopi, lalu dengan konsep dasar optika kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resolusi spektral minimum dari panjang gelombang dan daya pisah alat serta menyebutkan urutan dua tahap belajar lanjutan.</p>
  <h4>Poin bahasan</h4><p>Daya pisah spektrometer dinyatakan sebagai R = λ/Δλ, dengan Δλ sebagai selisih panjang gelombang terkecil yang dapat dibedakan pada panjang gelombang λ. Pemahaman transisi dan energi foton menjadi bekal untuk mempelajari spektrum, lalu konsep kuantisasi medan dan keadaan cahaya pada optika kuantum. (Saleh &amp; Teich, 2019, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah daya pisah spektrometer tanpa satuan, λ adalah panjang gelombang acuan, dan Δλ adalah perbedaan panjang gelombang terkecil yang terurai; λ dan Δλ harus memakai satuan yang sama, misalnya nanometer (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>R = λ/Δλ, sehingga Δλ = λ/R; langkah kerja: 1) tentukan λ dan R yang diketahui dengan satuan panjang yang konsisten; 2) hitung Δλ dengan membagi λ oleh R.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 600 nm dan R = 30.000, Δλ = 600/30.000 nm = 0,020 nm; jawaban: dua garis harus terpisah sekurang-kurangnya 0,020 nm menurut daya pisah tersebut. Latihan: hitung Δλ pada 500 nm untuk R = 25.000 (Jawaban: 0,020 nm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menyusun prasyarat belajar dan contoh daya pisah, bukan membahas rancangan spektrometer atau teori rinci optika kuantum.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab C tentang tingkat energi dan menyiapkan evaluasi prasyarat pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memakai Δλ = R/λ, padahal dari definisi R = λ/Δλ hubungan yang benar adalah Δλ = λ/R.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeriksaan pemahaman terpadu atas materi 18 bab Buku 27 melalui soal hitung dan penjelasan konsep tentang laser gas serta laser solid-state.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan penilaian 18 butir dengan skor maksimum 72 dan menentukan persentase capaian menggunakan rumus yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Penilaian dapat menggunakan satu butir bernilai maksimum empat poin untuk setiap bab, sehingga 18 butir menghasilkan skor maksimum 72 poin. Persentase capaian dihitung dari skor perolehan dibagi skor maksimum, kemudian dikalikan 100%. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>n = 18 adalah jumlah butir, s adalah skor perolehan dalam poin, S_max adalah skor maksimum dalam poin, dan P adalah persentase capaian (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_max = 18 × 4 = 72 poin; P = (s/S_max) × 100%; langkah kerja: 1) jumlahkan poin jawaban untuk memperoleh s; 2) bagi s dengan 72 lalu kalikan 100% untuk memperoleh P.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika skor perolehan s = 54 poin, P = (54/72) × 100% = 75%; jawaban: capaian 75%. Latihan: hitung persentase untuk s = 63 poin (Jawaban: 87,5%).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini menilai penguasaan materi Buku 27 tentang laser gas dan solid-state, bukan kemampuan merancang atau menganalisis laser dioda semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 18 dan mengarahkan pembaca dari Buku 27 menuju materi laser dioda semikonduktor dalam Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah membagi skor dengan 18 butir, bukan dengan skor maksimum 72 poin, ketika menghitung persentase capaian.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Saleh, B. E. A., &amp; Teich, M. C. (2019). Fundamentals of Photonics (3rd ed., 2-vol. set). John Wiley &amp; Sons. ISBN 978-1-119-50687-4.</li>
<li>Svelto, O. (2010). Principles of Lasers (5th ed.). Springer. ISBN 978-1-4419-1301-2.</li>
<li>Agrawal, G. P. (2021). Fiber-Optic Communication Systems (5th ed.). John Wiley &amp; Sons. ISBN 978-1-119-73736-0.</li>
<li>Silfvast, W. T. (2004). Laser Fundamentals (2nd ed.). Cambridge University Press. ISBN 978-0-521-54105-3.</li>
</ul>