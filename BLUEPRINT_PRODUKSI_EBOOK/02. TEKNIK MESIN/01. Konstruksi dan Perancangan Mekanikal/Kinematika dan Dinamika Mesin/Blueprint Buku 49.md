<h1>Engkol dan Torak: Mekanisme Slider-Crank dan Inversi</h1>
<h2>Daftar Bab Buku 49</h2>
<p><strong>Batas Cakupan:</strong> geometri, inversi rantai slider-crank tunggal dan ganda, analisis analitis serta grafis posisi, kecepatan, dan percepatan, pengaruh rasio batang hubung terhadap engkol (n = l/r), konfigurasi offset (desaxe), mekanisme kembali cepat, fasa kinematik multi-silinder, toleransi manufaktur dasar, komputasi numerik, serta studi kasus kompresor torak dan mesin cetak datar dalam satuan SI baku; mekanisme empat batang murni R-R-R-R menjadi milik Buku 48, perancangan profil cam menjadi milik Buku 50, dan perhitungan gaya inersia maupun penyeimbangan massa menjadi milik Buku 55.</p>
<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Norton, R. L. (2020). <em>Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines</em> (ed. ke-6). McGraw-Hill Education. ISBN 978-1-260-11331-0.</li>
  <li>Uicker, J. J., Pennock, G. R., &amp; Shigley, J. E. (2017). <em>Theory of Machines and Mechanisms</em> (ed. ke-5). Oxford University Press. ISBN 978-0-19-026450-5.</li>
  <li>Waldron, K. J., Kinzel, G. L., &amp; Agrawal, S. K. (2016). <em>Kinematics, Dynamics, and Design of Machinery</em> (ed. ke-3). John Wiley &amp; Sons. ISBN 978-1-118-93328-2.</li>
  <li>Rattan, S. S. (2019). <em>Theory of Machines</em> (ed. ke-5). McGraw Hill Education (India). ISBN 978-93-5316-628-1.</li>
</ul>

<details>
<summary><h2>Bab 1: Anatomi, Geometri Dasar, dan Derajat Kebebasan Slider-Crank</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan komponen fisik, jenis pasangan kinematik, derajat kebebasan, dan parameter geometris pokok mekanisme slider-crank segaris maupun tak-segaris sebelum masuk ke analisis inversi dan persamaan gerak.</p>
  <details>
  <summary><h3>A. Topologi Rantai Kinematik Empat Batang Berpasangan Prismatik</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi empat tautan (frame, engkol, batang hubung, torak) dan pasangan R-R-R-P. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mekanisme slider-crank menjadi empat tautan kaku dan empat pasangan kinematik rendah (tiga pasangan putar dan satu pasangan prismatik).</p>
  <h4>Poin bahasan</h4><p>Penamaan tautan: rangka tetap (link 1), engkol (link 2), batang hubung (link 3), dan peluncur atau torak (link 4); simbol pasangan R (revolute) dan P (prismatic); analogi slider-crank sebagai kasus batas mekanisme empat batang dengan jari-jari ayun tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan putar (R) hanya mengizinkan satu rotasi relatif planar; pasangan prismatik (P) hanya mengizinkan satu translasi relatif sepanjang sumbu luncur; rantai tertutup R-R-R-P menunjukkan urutan sambungan dari rangka tetap kembali ke rangka tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema sambungan standar: R₁₂ (bantalan utama poros engkol), R₂₃ (pena engkol), R₃₄ (pena torak), dan P₄₁ (dinding silinder atau rel luncur). Verifikasi topologi dilakukan dengan menghitung jumlah simpul tautan N = 4 dan pasangan rendah J₁ = 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor torak satu silinder, identifikasi poros engkol sebagai link 2, stang piston sebagai link 3, kepala torak beserta cincin sebagai link 4, dan blok silinder sebagai link 1. Latihan: petakan keempat tautan tersebut pada gergaji bolak-balik (power hacksaw) dan tuliskan urutan pasangan R-R-R-P-nya.</p>
  <h4>Batas Cakupan</h4><p>Kajian dibatasi pada rantai tertutup empat tautan bidang datar dengan satu pasangan prismatik tanpa celah (clearance = 0) dan tanpa deformasi elastis. Mekanisme empat batang murni R-R-R-R dibahas terpisah di Buku 48.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi topologis bagi seluruh bab Buku 49 dan memperluas konsep pasangan kinematik dasar dari Buku 47. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung cincin torak atau baut pengikat tutup bantalan sebagai tautan kinematik terpisah sehingga jumlah tautan dan pasangan salah dihitung.</p>
  </details>
  <details>
  <summary><h3>B. Derajat Kebebasan dengan Persamaan Kutzbach-Grübler dan Pengecualian Redundan</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan mobilitas planar M = 1 serta deteksi kendala geometris berlebihan. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa slider-crank ideal memiliki mobilitas satu (M = 1) menggunakan persamaan Kutzbach-Grübler serta mengenali kasus sumbu tidak sejajar.</p>
  <h4>Poin bahasan</h4><p>Persamaan Kutzbach-Grübler untuk mekanisme bidang datar; nilai j₁ = 4 pasangan ber-DOF 1 dan j₂ = 0 pasangan tinggi; implikasi M = 1 terhadap satu masukan tunggal sudut engkol θ; penjelasan fisik mengapa dua engkol identik paralel dapat memicu kendala redundan.</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah derajat kebebasan atau mobilitas mekanisme (tak berdimensi); N adalah jumlah seluruh tautan termasuk rangka tetap; j₁ adalah jumlah pasangan satu derajat kebebasan (R atau P); j₂ adalah jumlah pasangan dua derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan planar: M = 3(N − 1) − 2j₁ − j₂. Untuk slider-crank tunggal N = 4, j₁ = 4, j₂ = 0 sehingga M = 3(4 − 1) − 2(4) − 0 = 9 − 8 = 1. Prosedur audit: pastikan seluruh sumbu putar tegak lurus bidang gerak agar rumus planar tetap sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mekanisme slider-crank ditambah satu batang penuntun sejajar identik untuk mencegah miringnya kepala silang. Secara rumus planar M = 3(5 − 1) − 2(6) = 0, tetapi secara fisik M = 1 karena satu kendala bersifat redundan (overconstrained). Latihan: hitung M untuk slider-crank ganda (double slider-crank) dengan N = 4, j₁ = 4.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Kutzbach-Grübler hanya memvalidasi mobilitas topologis dan tidak mendeteksi posisi penguncian sesaat (toggle) atau kemacetan akibat gesekan. Analisis gaya dan kekakuan diserahkan ke buku dinamika serta elemen mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan struktur topologi Subbab 1A dengan penentuan parameter koordinat independen tunggal θ pada Bab 3. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mekanisme macet hanya karena hasil Kutzbach-Grübler bernilai nol pada struktur simetris dengan kendala redundan.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Segaris (Inline) dan Tak-Segaris (Offset) pada Bidang Datar</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan lintasan pena torak terhadap pusat poros engkol pada model inline dan desaxe. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan geometri slider-crank segaris (e = 0) dan tak-segaris (e ≠ 0) serta memetakan tanda arah offset terhadap arah putaran engkol.</p>
  <h4>Poin bahasan</h4><p>Definisi garis lintasan pusat pena torak (line of stroke); posisi pusat poros engkol O₂; jarak tegak lurus offset atau eksentrisitas e; alasan praktis pergeseran sumbu silinder (desaxe) pada mesin bakar modern untuk mengurangi gaya samping selama langkah kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>e adalah jarak tegak lurus antara sumbu poros engkol O₂ dan garis lintasan pusat pena torak (satuan m atau mm). Konfigurasi segaris berarti e = 0; konfigurasi offset berarti e &gt; 0 dengan konvensi tanda positif bila bergeser ke arah turunnya beban langkah ekspansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio eksentrisitas terhadap engkol: ε = e/r. Jarak proyeksi lintasan maksimum dan minimum sepanjang garis luncur memenuhi x_max = √((l + r)² − e²) dan x_min = √((l − r)² − e²). Saat e = 0, persamaan menyederhana menjadi x_max = l + r dan x_min = l − r.</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu mekanisme memiliki jari-jari engkol r = 0,050 m dan batang hubung l = 0,200 m. Pada kondisi segaris (e = 0), x_max = 0,250 m dan x_min = 0,150 m. Jika diberi offset e = 0,025 m, maka x_max = √(0,250² − 0,025²) = 0,2487 m dan x_min = √(0,150² − 0,025²) = 0,1479 m. Latihan: hitung perubahan x_max dan x_min untuk e = 0,015 m.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya meninjau geometri bidang datar dan belum menghitung perbandingan waktu langkah maju-kembali atau gaya samping dinding silinder. Pembahasan asimetri kinematik penuh disajikan di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan model dasar dari Subbab 1A menjadi dua kelas geometri yang dianalisis secara terpisah pada Bab 3 (segaris) dan Bab 8 (offset). Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa langkah efektif torak tetap persis sama dengan 2r ketika poros engkol sudah digeser sejauh e ≠ 0.</p>
  </details>
  <details>
  <summary><h3>D. Syarat Geometris Perakitan dan Indeks Eksentrisitas Mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Syarat ketidaksamaan agar engkol dapat berputar penuh 360 derajat tanpa terputus. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menguji syarat ketidaksamaan panjang r, l, dan e agar slider-crank dapat berputar penuh (full rotation crank) secara geometris.</p>
  <h4>Poin bahasan</h4><p>Analogi hukum Grashof untuk rantai slider-crank; syarat l &gt; r pada mekanisme segaris; syarat l &gt; r + e pada mekanisme offset untuk menghindari terkuncinya engkol; konsekuensi fisik ketika l ≤ r + e berupa gerak ayun terbatas (rocker).</p>
  <h4>Definisi &amp; notasi</h4><p>r adalah panjang efektif engkol (O₂A) dalam meter; l adalah panjang efektif batang hubung (AB) dalam meter; e adalah offset dalam meter; batas perakitan menyatakan keberadaan solusi nyata untuk sudut batang hubung φ pada seluruh θ ∈ [0, 2π).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari hubungan vertikal segaris-offset: l·sin φ = r·sin θ − e. Agar sin φ ∈ [−1, 1] untuk semua θ, diperlukan |r·sin θ − e| ≤ l, yang menghasilkan syarat putar penuh: l &gt; r + |e|. Untuk konfigurasi segaris (e = 0), syarat menyederhana menjadi l &gt; r atau n = l/r &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mekanisme dengan r = 0,040 m dan offset e = 0,020 m harus memiliki batang hubung l &gt; 0,060 m agar engkol dapat berputar 360 derajat. Jika dipilih l = 0,055 m, pada θ = −90° nilai |r·sin θ − e| = 0,060 m &gt; 0,055 m sehingga sambungan putus secara geometris. Latihan: tentukan nilai l minimum jika r = 0,055 m dan e = 0,012 m dengan margin keamanan 20%.</p>
  <h4>Batas Cakupan</h4><p>Syarat l &gt; r + |e| menjamin kelayakan kinematik teoretis tanpa memperhitungkan tabrakan fisik antara batang hubung dan dinding bawah silinder (skirt clearance). Evaluasi kelonggaran mekanis wajib diverifikasi pada gambar teknik 2D/3D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi definisi offset pada Subbab 1C dan menetapkan domain sah bagi rumus sudut φ = arcsin((r·sin θ − e)/l) di Bab 3 dan Bab 8. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa syarat l &gt; r pada desain offset sehingga terlewat bahwa offset besar dapat membuat engkol gagal melewati kuadran bawah.</p>
  </details>
  <details>
  <summary><h3>E. Rasio Batang Hubung terhadap Engkol (n = l/r) dan Rentang Praktis</h3></summary>
  <p><strong>Catatan:</strong> Parameter tak berdimensi n sebagai pengatur utama oblikuitas, kompaknya mesin, dan harmonik kedua. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio n = l/r dan kebalikannya λ = r/l serta menjelaskan rentang desain praktis pada mesin otomotif, kompresor, dan mesin industri.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio rod-to-crank n = l/r dan parameter oblikuitas λ = 1/n; rentang tipikal n ≈ 3,0–4,5 pada mesin bakar dalam; kecenderungan n lebih besar pada kompresor industri berkecepatan rendah; pertukaran antara tinggi blok mesin dan kelandaian sudut tekan.</p>
  <h4>Definisi &amp; notasi</h4><p>n = l/r adalah rasio tak berdimensi panjang batang hubung terhadap jari-jari engkol (n &gt; 1); λ = r/l = 1/n adalah parameter oblikuitas atau kebalikan rasio yang muncul langsung dalam ekspansi deret binomial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan dasar: l = n·r dan λ = 1/n. Sudut batang hubung maksimum pada slider-crank segaris tercapai saat θ = 90° atau 270°, yaitu φ_max = arcsin(1/n). Semakin besar n, semakin kecil φ_max sehingga gerak torak semakin mendekati gerak harmonik sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4,0, φ_max = arcsin(0,25) = 14,48°. Untuk n = 3,0, φ_max = arcsin(0,3333) = 19,47°. Untuk n = 2,0, φ_max = arcsin(0,5) = 30,00°. Terlihat penurunan n dari 4 ke 2 menggandakan sudut oblikuitas maksimum. Latihan: hitung n minimum agar φ_max tidak melebihi 16°.</p>
  <h4>Batas Cakupan</h4><p>Rentang n praktis yang disebutkan merupakan patokan kinematik umum dan tidak menggantikan optimasi kekuatan struktural batang hubung atau batas ruang mesin. Analisis getaran orde kedua secara gaya diselesaikan pada Buku 55.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan parameter tunggal n yang menjadi pengubah utama pada ekspansi deret Bab 3, percepatan Bab 5, dan pembahasan oblikuitas Bab 9. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menukar definisi n = l/r dengan λ = r/l saat menyubstitusikan nilai ke dalam rumus percepatan sekunder rω²·cos(2θ)/n.</p>
  </details>
  <details>
  <summary><h3>F. Konvensi Koordinat, Sudut Engkol, dan Satuan SI dalam Pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Standarisasi sumbu acuan, titik nol sudut θ = 0° di TMA, dan disiplin konversi satuan. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan satu sistem koordinat konsisten dan konversi satuan SI baku untuk mencegah kesalahan tanda positif/negatif pada kecepatan dan percepatan torak.</p>
  <h4>Poin bahasan</h4><p>Pilihan titik asal x di TMA (mengarah ke poros engkol) versus di pusat poros engkol O₂; konvensi sudut engkol θ = 0° di TMA dengan putaran ω searah/berlawanan jarum jam; konversi RPM ke rad/s; aturan pembulatan antara sebelum hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>θ adalah sudut engkol (rad untuk kalkulus, derajat untuk pembacaan grafik); ω = dθ/dt adalah kecepatan sudut engkol (rad/s); N_rpm adalah putaran poros (putaran/menit); x adalah perpindahan torak dari TMA menuju poros engkol (m atau mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi kecepatan sudut wajib: ω = 2π·N_rpm / 60 (rad/s). Jika x diukur dari TMA ke arah poros engkol, maka x = 0 di θ = 0° dan x = 2r di θ = 180°. Hubungan turunan waktu dengan kecepatan sudut konstan: d/dt = ω·d/dθ.</p>
  <h4>Contoh &amp; latihan</h4><p>Putaran mesin N_rpm = 3000 putaran/menit setara dengan ω = 2π(3000)/60 = 100π ≈ 314,159 rad/s. Pada langkah r = 0,050 m (50 mm), suku skala kecepatan adalah rω = 15,708 m/s dan skala percepatan rω² = 4934,80 m/s². Latihan: konversi N_rpm = 1200 dan 4500 putaran/menit ke rad/s beserta nilai rω untuk r = 0,060 m.</p>
  <h4>Batas Cakupan</h4><p>Seluruh rumus analitis di Buku 49 mengasumsikan kecepatan sudut engkol konstan (α₂ = 0) kecuali dinyatakan secara eksplisit lain. Kasus fluktuasi kecepatan sudut akibat roda gila (flywheel) dibahas pada buku dinamika rotasi terkait.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan penulisan tanda dan satuan bagi seluruh turunan analitis Bab 3–5 serta algoritma komputasi Bab 15. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai sudut θ dalam satuan derajat langsung ke turunan fungsi trigonometri atau lupa membagi 60 saat mengonversi RPM ke rad/s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Inversi Rantai Slider-Crank Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana penetapan tautan tetap (frame) yang berbeda pada satu rantai R-R-R-P menghasilkan empat mekanisme industri dengan fungsi gerak yang sangat berbeda.</p>
  <details>
  <summary><h3>A. Konsep Inversi Kinematik dan Peran Batang Tetap (Frame)</h3></summary>
  <p><strong>Catatan:</strong> Prinsip perubahan gerak absolut tanpa mengubah gerak relatif antar tautan. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan gerak relatif dan gerak absolut saat melakukan inversi kinematik pada rantai slider-crank empat tautan.</p>
  <h4>Poin bahasan</h4><p>Definisi inversi kinematik; fakta bahwa sebuah rantai dengan N = 4 tautan memiliki paling banyak empat inversi unik; pelestarian hubungan sudut relatif antar tautan saat rangka tetap dipindahkan; perbedaan antara gerak mekanisme absolut terhadap tanah.</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi kinematik adalah proses menahan satu tautan berbeda secara bergantian sebagai rangka tetap (ground/frame) pada suatu rantai kinematik yang sama. Setiap inversi mengubah gerak absolut tautan lain terhadap pengamat diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rantai asimetris N = 4 tautan (link 1 silinder, link 2 engkol, link 3 batang hubung, link 4 torak), jumlah inversi kinematik berbeda secara topologis = 4. Pasangan kinematik R₁₂, R₂₃, R₃₄, dan P₄₁ tidak berubah jenis maupun dimensinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika silinder ditahan diam, torak bergerak bolak-balik lurus dan engkol berputar. Jika batang hubung ditahan diam pada titik yang sama, silinder justru berayun sementara engkol tetap berputar relatif terhadap batang hubung. Latihan: buat tabel 4×4 yang menunjukkan gerak absolut masing-masing tautan pada keempat inversi.</p>
  <h4>Batas Cakupan</h4><p>Bab ini berfokus pada empat inversi rantai slider-crank tunggal. Inversi rantai slider-crank ganda (Scotch Yoke, Elliptical Trammel, Oldham Coupling) dibahas khusus pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan topologi R-R-R-P dari Bab 1A ke eksplorasi mekanisme nyata pada Subbab 2B hingga 2E. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inversi mengubah jumlah derajat kebebasan atau membutuhkan jenis pasangan kinematik baru di luar R dan P.</p>
  </details>
  <details>
  <summary><h3>B. Inversi Pertama: Mesin Torak, Kompresor, dan Pompa Resiprokal</h3></summary>
  <p><strong>Catatan:</strong> Penetapan silinder (link 1) sebagai rangka tetap untuk konversi rotasi-translasi. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan fungsi konversi energi gerak dua arah pada inversi pertama slider-crank (rotasi ke translasi pada kompresor/pompa dan sebaliknya pada mesin bakar).</p>
  <h4>Poin bahasan</h4><p>Silinder/blok mesin sebagai link 1 tetap; peran engkol sebagai masukan daya (kompresor, pompa) atau keluaran daya (mesin bakar dalam, mesin uap); gerak bolak-balik murni torak sepanjang garis sumbu; contoh nyata pada kompresor udara industri dan motor bakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi pertama adalah konfigurasi slider-crank dengan rangka tetap berupa tautan pemandu silinder (link 1), sehingga pasangan prismatik P₄₁ menentukan sumbu translasi tetap bagi torak (link 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mode pompa/kompresor: masukan θ(t), keluaran x(t). Mode mesin penggerak: masukan posisi dan tekanan gas pada x(t), keluaran putaran θ(t). Rasio kinematik sesaat antara kecepatan torak dan kecepatan sudut engkol tetap memenuhi v = rω·[sin θ + sin(2θ)/(2√(n² − sin²θ))].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa resiprokal tunggal berputar pada 600 putaran/menit dengan langkah 0,100 m (r = 0,050 m) mendorong fluida melalui langkah isap dan langkah tekan. Bandingkan alur daya mekanisnya dengan mesin bensin satu silinder 4-tak. Latihan: sebutkan dua komponen tambahan yang diperlukan pada inversi pertama agar dapat melampaui titik mati.</p>
  <h4>Batas Cakupan</h4><p>Analisis termodinamika ruang bakar, efisiensi volumetrik pompa, serta katup isap/buang berada di luar cakupan buku kinematika ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi model acuan utama yang dianalisis secara matematis mendalam pada Bab 3 hingga Bab 9 dan studi kasus Bab 16. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira arah aliran daya mengubah persamaan kinematik posisi-kecepatan-percepatan, padahal hubungan geometris antara x dan θ tetap identik.</p>
  </details>
  <details>
  <summary><h3>C. Inversi Kedua: Mekanisme Whitworth dan Penggerak Batang Goyang (Crank and Slotted Lever)</h3></summary>
  <p><strong>Catatan:</strong> Penetapan batang hubung (link 3) sebagai rangka tetap untuk gerak kembali cepat. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan inversi kedua pada konfigurasi Whitworth (r &gt; c) dan crank and slotted lever (r &lt; c) berdasarkan perbandingan panjang engkol dan jarak pusat.</p>
  <h4>Poin bahasan</h4><p>Tautan batang hubung sebagai frame tetap sepanjang jarak pusat c; syarat r &gt; c menghasilkan mekanisme Whitworth (dua poros berputar penuh tak-seragam); syarat r &lt; c menghasilkan mekanisme crank and slotted lever (tuas berayun untuk mesin sekrap).</p>
  <h4>Definisi &amp; notasi</h4><p>c adalah jarak tetap antara dua pusat putar pada rangka (link 3); r adalah panjang engkol berputar (link 2); blok luncur (link 4) meluncur di dalam alur batang (link 1) yang kini berfungsi sebagai tuas berayun atau batang berputar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilah inversi kedua: jika r &lt; c (crank and slotted lever), sudut langkah balik β memenuhi cos(β/2) = r/c. Jika r &gt; c (Whitworth), sudut langkah balik β memenuhi cos(β/2) = c/r. Rasio waktu kembali cepat QRR = (360° − β) / β.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin sekrap memakai mekanisme crank and slotted lever dengan jarak pusat c = 0,300 m dan engkol r = 0,120 m, sehingga β = 2·arccos(0,120/0,300) = 132,84° dan QRR = 227,16°/132,84° = 1,710. Pada Whitworth dengan c = 0,100 m dan r = 0,200 m, β = 120° dan QRR = 2,000. Latihan: hitung QRR jika c = 0,250 m dan r = 0,100 m.</p>
  <h4>Batas Cakupan</h4><p>Penurunan lengkap panjang langkah ram, kecepatan potong sesaat, dan penyetelan mekanisme pengembalian cepat disajikan khusus di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip inversi Subbab 2A dengan pembahasan khusus mekanisme perkakas di Bab 10. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus cos(β/2) = r/c dan cos(β/2) = c/r sehingga rasio pengembalian cepat menjadi kurang dari satu atau menghasilkan domain arccos di luar [−1, 1].</p>
  </details>
  <details>
  <summary><h3>D. Inversi Ketiga: Silinder Osilasi dan Mesin Putar (Rotary Engine)</h3></summary>
  <p><strong>Catatan:</strong> Penetapan engkol (link 2) sebagai rangka tetap sehingga silinder dan blok berputar/berayun. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan dua wujud praktis inversi ketiga: mesin silinder osilasi (oscillating cylinder engine) dan mesin putar bintang klasik (Gnome rotary engine).</p>
  <h4>Poin bahasan</h4><p>Engkol menjadi tautan tetap (link 2); pada mesin uap silinder osilasi, silinder berayun pada trunnion mengikuti gerak torak untuk menghilangkan kebutuhan batang hubung terpisah; pada mesin pesawat klasik Gnome, poros engkol diam sementara blok silinder berputar bersama baling-baling.</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi ketiga menempatkan tautan engkol (link 2) sebagai rangka diam dengan dua poros tetap yang terpisah sejauh r. Panjang batang hubung lama (link 3) kini berfungsi sebagai lengan engkol atau jalur putar blok silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mesin silinder osilasi, sudut ayun maksimum silinder φ_max terhadap garis pusat memenuhi sin(φ_max) = r / c_os, dengan c_os adalah jarak antara pusat engkol dan poros trunnion silinder (analog dengan rasio 1/n pada mekanisme segaris).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah model mesin uap silinder osilasi memiliki jari-jari piringan engkol r = 0,030 m dan jarak ke trunnion silinder c_os = 0,120 m. Sudut ayun total silinder ke kiri dan kanan adalah ±arcsin(0,030/0,120) = ±14,48° (ayunan penuh 28,96°). Latihan: bandingkan sudut ayun tersebut jika c_os diperpendek menjadi 0,090 m.</p>
  <h4>Batas Cakupan</h4><p>Aspek kebocoran paking uap pada trunnion, pelumasan sentrifugal mesin bintang, dan efek giroskopik pesawat tidak dihitung secara kuantitatif di dalam bab kinematik ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana parameter oblikuitas Subbab 1E muncul kembali sebagai sudut ayun absolut silinder pada inversi ketiga. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan mesin putar Gnome (inversi slider-crank) dengan mesin Wankel (mekanisme rotor epitrokoid) yang memiliki rantai kinematik berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Inversi Keempat: Pompa Tangan (Bull Engine / Pendulum Pump)</h3></summary>
  <p><strong>Catatan:</strong> Penetapan peluncur/torak (link 4) sebagai rangka tetap sehingga silinder bergerak naik-turun. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali prinsip kerja inversi keempat saat blok peluncur ditahan tetap dan silinder bertranslasi bolak-balik mengikuti ayunan batang hubung.</p>
  <h4>Poin bahasan</h4><p>Torak atau blok luncur dijadikan rangka tetap (link 4); pasangan prismatik P₄₁ memaksa badan silinder bergerak lurus terhadap torak diam; penerapan historis pada pompa tangan pendulum (pendulum pump) dan bull engine pertambangan uap abad ke-19.</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi keempat adalah konfigurasi dengan link 4 (torak/slider) menjadi ground tetap, sehingga link 1 (silinder) meluncur bolak-balik relatif terhadap torak yang diam sementara link 3 berayun seperti pendulum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara kinematik, perpindahan relatif antara link 1 dan link 4 tetap memenuhi persamaan slider-crank segaris x₁₄(θ) = r[(1 − cos θ) + (n − √(n² − sin²θ))], tetapi pengamat di tanah melihat silinder (link 1) yang berpindah sejauh x₁₄.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa air tangan tipe pendulum, tuas pengayun bertindak sebagai batang hubung (link 3) yang terhubung ke batang engkol kecil di bawahnya, sementara piston penahan duduk diam di dalam tabung pemompa yang naik turun. Latihan: uraikan mengapa inversi keempat jarang dipakai pada mesin pembakaran dalam berkecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Penerapan pompa modern bertekanan tinggi dan sambungan selang fleksibel pada silinder bergerak hanya dibahas secara konseptual sebagai alasan keterbatasan desain.</p>
  <h4>Keterkaitan</h4><p>Melengkapi himpunan keempat inversi slider-crank tunggal sebelum dibandingkan secara keseluruhan di Subbab 2F. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak ada aplikasi nyata inversi keempat sehingga melompati identifikasi gerakan pasangan prismatik P₄₁ saat link 4 ditahan diam.</p>
  </details>
  <details>
  <summary><h3>F. Pembandingan Karakteristik Gerak dan Kesesuaian Aplikasi Keempat Inversi</h3></summary>
  <p><strong>Catatan:</strong> Matriks keputusan rekayasa berdasarkan tautan tetap, jenis gerak keluaran, dan kompleksitas penyegelan. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih inversi slider-crank yang tepat berdasarkan kebutuhan gerak keluaran (translasi, osilasi, rotasi tak-seragam), ruang instalasi, dan kemudahan penyegelan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan keempat inversi pada kolom tautan tetap, gerak tautan lain, efisiensi penyegelan fluida, dan beban inersia massa bergerak; alasan dominasi inversi pertama untuk mesin termal; alasan dominasi inversi kedua untuk mesin perkakas kembali cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks perbandingan inversi memetakan indeks inversi (I–IV), tautan ground (1–4), profil kecepatan maju-kembali (simetris vs asimetris), serta contoh perangkat utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan empat langkah: (1) tetapkan jenis gerak keluaran yang dibutuhkan; (2) periksa apakah fluida bertekanan memerlukan silinder diam; (3) tentukan kebutuhan rasio kembali cepat QRR; (4) pilih inversi yang meminimalkan massa berosilasi dan sambungan fluida bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk merancang mesin sekrap logam dengan gerak potong lambat-merata dan balik cepat, inversi kedua (crank and slotted lever) dipilih karena menghasilkan QRR &gt; 1 tanpa gearbox pembalik. Sebaliknya, kompresor refrigerasi memilih inversi pertama karena silinder diam memudahkan perpipaan gas bertekanan. Latihan: pilih inversi paling cocok untuk pompa tangan dan jelaskan dua alasan utamanya.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan akhir pada desain industri tetap wajib dilengkapi evaluasi biaya manufaktur, ketersediaan bantalan standar, dan analisis keandalan jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan peta pemilihan konsep yang dirujuk kembali pada studi kasus Bab 16 dan Bab 17. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih mekanisme berosilasi atau silinder bergerak untuk sistem bertekanan tinggi tanpa mempertimbangkan risiko kelelahan sambungan pipa atau kebocoran trunnion.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Analisis Posisi Analitis Slider-Crank Segaris</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan posisi eksak torak dan sudut batang hubung dari persamaan loop vektor tertutup, menyusun pendekatan deret binomial, dan memetakan diagram perpindahan satu putaran.</p>
  <details>
  <summary><h3>A. Persamaan Loop Vektor Tertutup untuk Slider-Crank Segaris</h3></summary>
  <p><strong>Catatan:</strong> Representasi vektor r₂ + r₃ − r₁ = 0 dan proyeksi komponen sumbu x–y. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan penutupan vektor dua dimensi untuk mekanisme slider-crank segaris serta menguraikannya menjadi dua persamaan skalar.</p>
  <h4>Poin bahasan</h4><p>Definisi vektor engkol r₂, vektor batang hubung r₃, dan vektor posisi torak x₁; persamaan loop vektor R₂ + R₃ = R₁; proyeksi horizontal dan vertikal dengan sumbu x berimpit dengan garis langkah; penetapan orientasi sudut θ dan φ.</p>
  <h4>Definisi &amp; notasi</h4><p>R₂ = r·e^{iθ} adalah vektor engkol; R₃ = l·e^{−iφ} adalah vektor batang hubung (dengan φ sudut lancip antara batang hubung dan sumbu langkah); R₁ = s·e^{i0} adalah jarak pena torak dari pusat poros engkol O₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Proyeksi sumbu-x (horizontal): s = r·cos θ + l·cos φ. Proyeksi sumbu-y (vertikal): r·sin θ − l·sin φ = 0, sehingga sin φ = (r/l)·sin θ = (sin θ)/n. Kedua persamaan ini membentuk sistem kinematik lengkap untuk konfigurasi segaris.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 60°, r = 0,050 m, dan l = 0,200 m (n = 4), proyeksi vertikal memberi sin φ = sin(60°)/4 = 0,2165 sehingga φ = 12,504° dan cos φ = 0,9763. Proyeksi horizontal memberi s = 0,050(0,5) + 0,200(0,9763) = 0,22026 m. Latihan: hitung s dan φ pada θ = 120°.</p>
  <h4>Batas Cakupan</h4><p>Persamaan proyeksi ini berlaku untuk konfigurasi segaris (e = 0). Suku offset vertikal sebesar e ditambahkan pada Bab 8 ketika garis langkah tidak melalui pusat poros engkol.</p>
  <h4>Keterkaitan</h4><p>Menyediakan persamaan vektor dasar yang diturunkan pada Subbab 3B untuk posisi x dari TMA serta Bab 4–5 untuk kecepatan dan percepatan. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan tanda plus pada kedua komponen vertikal tanpa memperhatikan arah putar sudut φ yang berlawanan kuadran terhadap engkol.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Eksak Sudut Batang Hubung φ dan Jarak Torak x(θ)</h3></summary>
  <p><strong>Catatan:</strong> Eliminasi sudut φ menggunakan identitas Pythagoras untuk memperoleh x(θ) dalam bentuk tertutup. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan perpindahan eksak torak x(θ) yang diukur dari TMA dalam bentuk tertutup tanpa variabel φ.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan identitas cos φ = √(1 − sin²φ) untuk cabang positif (φ ∈ (−π/2, π/2)); substitusi ke persamaan s(θ); pergeseran titik nol dari O₂ ke TMA (s_TMA = l + r) sehingga x(θ) = (l + r) − s(θ).</p>
  <h4>Definisi &amp; notasi</h4><p>x(θ) adalah perpindahan eksak torak diukur dari TMA menuju poros engkol (m); n = l/r &gt; 1 adalah rasio panjang batang hubung terhadap engkol; akar √(n² − sin²θ) selalu bernilai positif karena n &gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan eksak: x(θ) = r·[(1 − cos θ) + (n − √(n² − sin²θ))]. Sudut batang hubung eksak: φ(θ) = arcsin((sin θ)/n). Di TMA (θ = 0°), x = 0; di TMB (θ = 180°), x = 2r.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan r = 0,050 m dan n = 4,0 pada θ = 90°: x(90°) = 0,050[(1 − 0) + (4 − √15)] = 0,050(1 + 0,12702) = 0,05635 m (56,351 mm). Perhatikan bahwa pada setengah putaran sudut, torak sudah melewati titik tengah langkah 50 mm sejauh 6,351 mm. Latihan: hitung x(30°) dan x(45°) untuk r = 0,050 m, n = 4,0.</p>
  <h4>Batas Cakupan</h4><p>Bentuk tertutup ini mensyaratkan n &gt; 1 (agar batang hubung tidak terlipat) dan e = 0. Untuk mekanisme dengan offset, fungsi √(n² − sin²θ) harus diganti dengan bentuk ((l)² − (r·sin θ − e)²)^(1/2).</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan posisi baku yang langsung diaproksimasi dengan deret binomial di Subbab 3C dan diturunkan terhadap waktu di Bab 4. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai x = r(1 − cos θ) pada θ = 90° (50 mm) dengan mengira batang hubung tidak memengaruhi perpindahan vertikal torak.</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan Deret Binomial untuk Jarak Torak dari TMA</h3></summary>
  <p><strong>Catatan:</strong> Ekspansi akar √(1 − (sin²θ)/n²) untuk menghasilkan rumus harmonik yang mudah diturunkan. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan pendekatan deret binomial orde dua dan orde empat bagi x(θ) serta menuliskan hasilnya dalam suku cos θ dan cos 2θ.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Newton (1 − u)^(1/2) = 1 − u/2 − u²/8 − ... untuk |u| &lt; 1; substitusi u = (sin²θ)/n²; konversi identitas setengah sudut sin²θ = (1 − cos 2θ)/2; perbandingan bentuk orde dua (suku 1/n) dan orde empat (suku 1/n³).</p>
  <h4>Definisi &amp; notasi</h4><p>u = sin²θ / n² adalah parameter ekspansi kecil (0 ≤ u ≤ 1/n²); x_app(θ) adalah perpindahan pendekatan torak yang mempertahankan suku harmonik kedua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari n − √(n² − sin²θ) = n[1 − (1 − sin²θ/n²)^(1/2)] ≈ sin²θ/(2n) + sin⁴θ/(8n³). Pendekatan standar orde pertama dalam 1/n: x_app(θ) ≈ r·[(1 − cos θ) + sin²θ/(2n)] = r·[(1 − cos θ) + (1 − cos 2θ)/(4n)].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, n = 4,0, θ = 90°: x_app = 0,050[(1 − 0) + 1/(2·4)] = 0,050(1,125) = 0,05625 m (56,250 mm), berselisih hanya 0,101 mm (0,18%) terhadap nilai eksak 56,351 mm. Latihan: hitung x_app(90°) jika suku orde keempat sin⁴θ/(8n³) turut ditambahkan.</p>
  <h4>Batas Cakupan</h4><p>Deret binomial konvergen lambat bila n mendekati 1; pemotongan pada suku 1/n hanya direkomendasikan untuk n ≥ 3,5 dan evaluasi kasar. Batas ketidakakuratan pada n &lt; 3 dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan rumus eksak Subbab 3B sehingga dapat diturunkan menjadi komponen harmonik primer dan sekunder pada Bab 4 dan Bab 5. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Salah meletakkan tanda atau faktor 2 pada substitusi sin²θ = (1 − cos 2θ)/2 sehingga nilai x_app tidak lagi nol di TMA (θ = 0°).</p>
  </details>
  <details>
  <summary><h3>D. Posisi Ujung Besar, Ujung Kecil, dan Titik Berat Batang Hubung</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan koordinat (x, y) setiap titik penting batang hubung untuk analisis gerak dan desain ruang. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat kartesian (x, y) ujung besar (pena engkol A), ujung kecil (pena torak B), dan titik berat G batang hubung pada sudut engkol θ sembarang.</p>
  <h4>Poin bahasan</h4><p>Koordinat titik A(r·cos θ, r·sin θ); koordinat titik B(r·cos θ + l·cos φ, 0); interpolasi linier titik berat G berjarak l_G dari ujung besar A; lintasan titik G yang membentuk kurva tertutup menyerupai elips pipih.</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah pusat pena engkol (ujung besar batang hubung); B adalah pusat pena torak (ujung kecil); G adalah titik pusat massa batang hubung dengan rasio jarak ξ = l_G / l (0 ≤ ξ ≤ 1, umumnya ξ ≈ 0,25–0,35 dari A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan origin di pusat poros engkol O₂: x_A = r·cos θ, y_A = r·sin θ; x_B = r·cos θ + √(l² − r²·sin²θ), y_B = 0; x_G = x_A + ξ(x_B − x_A) = (1 − ξ)x_A + ξx_B dan y_G = (1 − ξ)y_A.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan r = 0,050 m, l = 0,200 m, ξ = 0,30, dan θ = 90°: A(0, 0,050 m), B(0,19365 m, 0), sehingga G(0,05809 m, 0,03500 m). Titik G bergerak melingkar dekat A namun semakin pipih saat ξ mendekati 1. Latihan: hitung koordinat titik tengah batang hubung (ξ = 0,50) pada θ = 60°.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menentukan posisi geometris lintasan (lokas kurva) tanpa menghitung momen inersia massa I_G atau distribusi massa ekivalen dua titik yang masuk ranah Buku 55.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi evaluasi kecepatan linier titik sembarang batang hubung di Subbab 4E serta pemeriksaan amplop ruang bebas karter mesin. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengukur rasio ξ dari ujung kecil B tetapi memasukkan nilainya ke rumus yang mengasumsikan jarak diukur dari ujung besar A.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Galat Pemotongan Suku Orde Kedua dan Keempat</h3></summary>
  <p><strong>Catatan:</strong> Kuantifikasi galat absolut dan galat relatif antara x_eksak dan x_app terhadap sudut θ dan rasio n. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat absolut dan galat relatif pemotongan deret binomial untuk posisi torak di berbagai nilai rasio n = 2 sampai 5.</p>
  <h4>Poin bahasan</h4><p>Definisi galat absolut |x_eksak − x_app| dan galat relatif persen; sudut terjadinya galat maksimum (di sekitar θ = 90° dan 270° ketika sin θ = ±1); penurunan galat secara drastis ketika n meningkat atau ketika suku sin⁴θ/(8n³) dimasukkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Δx = x_eksak − x_app adalah galat pemotongan posisi (m atau mm); δ_x = (Δx / S) × 100% adalah galat relatif terhadap langkah total S = 2r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suku sisa dominan pada pendekatan pertama: Δx ≈ r·sin⁴θ/(8n³). Nilai maksimum dicapai saat sin θ = 1 (θ = 90°, 270°), yakni Δx_max ≈ r/(8n³), yang menurun sebanding dengan pangkat tiga dari n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m dan n = 4,0 pada θ = 90°: x_eksak = 56,351 mm, x_app = 56,250 mm, sehingga Δx = 0,101 mm (δ_x = 0,101% terhadap langkah 100 mm). Jika n = 2,0, rumus estimasi memberi Δx_max ≈ 50/(8·8) = 0,781 mm (sebenarnya 0,848 mm). Latihan: bandingkan galat posisi di θ = 90° untuk n = 3,0 dan n = 5,0.</p>
  <h4>Batas Cakupan</h4><p>Galat posisi yang terlihat sangat kecil (&lt; 0,2% pada n = 4) tidak berarti galat percepatannya juga kecil; faktor turunan kedua memperbesar dampak harmonik tinggi sebesar kuadrat orde harmoniknya.</p>
  <h4>Keterkaitan</h4><p>Mengukur akurasi ekspansi Subbab 3C dan menyiapkan kesadaran kritis sebelum mengevaluasi galat percepatan di Subbab 5D dan Bab 9. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengambil kesimpulan bahwa rumus pendekatan aman dipakai untuk percepatan hanya karena galat posisinya kurang dari 0,5%.</p>
  </details>
  <details>
  <summary><h3>F. Diagram Perpindahan Torak untuk Satu Putaran Penuh Engkol</h3></summary>
  <p><strong>Catatan:</strong> Plot x(θ) pada domain 0° hingga 360° serta perbandingan visual dengan gelombang kosinus murni. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan membaca diagram perpindahan torak x(θ) satu putaran penuh serta mengenali sifat simetri terhadap garis θ = 180°.</p>
  <h4>Poin bahasan</h4><p>Penyusunan titik sampling setiap 30° dari 0° sampai 360°; ciri simetri cermin x(360° − θ) = x(θ) pada slider-crank segaris; perbandingan kurva eksak terhadap kurva gerak harmonik sederhana r(1 − cos θ); pembacaan posisi pertengahan langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram perpindahan adalah grafik koordinat posisi torak x (sumbu vertikal, m atau mm) terhadap sudut engkol θ (sumbu horizontal, 0°–360°). Titik tengah langkah didefinisikan sebagai x = r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik kunci kurva segaris: x(0°) = 0, x(90°) = r(1 + n − √(n² − 1)), x(180°) = 2r, x(270°) = x(90°), x(360°) = 0. Kurva eksak selalu berada di atas kurva harmonik sederhana r(1 − cos θ) untuk seluruh θ kecuali di TMA dan TMB.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m dan n = 4,0: x(0°) = 0; x(30°) = 8,267 mm; x(60°) = 29,744 mm; x(90°) = 56,351 mm; x(120°) = 79,744 mm; x(180°) = 100,000 mm. Posisi x = 50 mm tercapai sebelum θ = 90° (sekitar θ ≈ 82,8°). Latihan: plot kurva x(θ) dan tandai area selisih terhadap r(1 − cos θ).</p>
  <h4>Batas Cakupan</h4><p>Simetri cermin terhadap θ = 180° hanya berlaku pada konfigurasi segaris (e = 0). Diagram kurva gabungan lengkap dengan kecepatan dan percepatan disajikan di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 3 ke dalam bentuk visual yang menjadi masukan utama pembacaan grafik kecepatan (Bab 4) dan kurva terpadu (Bab 13). Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva perpindahan x(θ) sebagai garis sinus simetris sempurna dengan titik tengah langkah tepat pada θ = 90° dan θ = 270°.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kecepatan Analitis Torak dan Batang Hubung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan kecepatan linier torak dan kecepatan sudut batang hubung secara eksak maupun pendekatan harmonik, lengkap dengan penentuan sudut kecepatan puncak.</p>
  <details>
  <summary><h3>A. Penurunan Pertama Jarak Torak terhadap Waktu (Kecepatan Eksak)</h3></summary>
  <p><strong>Catatan:</strong> Derivasi v(θ) = dx/dt dengan aturan rantai pada asumsi ω konstan. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan eksak kecepatan linier torak v(θ) dari x(θ) serta memverifikasi tanda gerak maju dan mundur.</p>
  <h4>Poin bahasan</h4><p>Aturan rantai dx/dt = (dx/dθ)·(dθ/dt) = ω·(dx/dθ); turunan suku √(n² − sin²θ); penggunaan identitas trigonometri 2·sin θ·cos θ = sin 2θ; interpretasi tanda positif saat torak bergerak dari TMA ke TMB (0° &lt; θ &lt; 180°).</p>
  <h4>Definisi &amp; notasi</h4><p>v(θ) = dx/dt adalah kecepatan linier torak sesaat (m/s); positif menuju poros engkol (langkah turun), negatif kembali menuju TMA (langkah naik); ω = dθ/dt dianggap konstan (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunan eksak: v(θ) = rω·[sin θ + sin(2θ) / (2√(n² − sin²θ))]. Saat θ = 0° atau 180°, v = 0. Saat θ = 90°, sin 2θ = 0 sehingga v(90°) = rω (sama persis dengan kecepatan tangensial pena engkol).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, n = 4,0, N = 3000 putaran/menit (ω = 314,159 rad/s, rω = 15,708 m/s): di θ = 45°, v = 15,708·[0,7071 + 1/(2√15,5)] = 13,102 m/s; di θ = 90°, v = 15,708 m/s; di θ = 120°, v = 11,862 m/s. Latihan: hitung v pada θ = 30° dan θ = 60°.</p>
  <h4>Batas Cakupan</h4><p>Persamaan di atas berlaku untuk ω konstan dan konfigurasi segaris (e = 0). Apabila ω berubah terhadap waktu, kecepatan tetap memakai rumus yang sama dengan ω sesaat, namun percepatan memerlukan tambahan suku dω/dt.</p>
  <h4>Keterkaitan</h4><p>Merupakan turunan langsung dari posisi eksak Subbab 3B dan dasar bagi penurunan percepatan pada Subbab 5A. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan hasil turunan d/dθ dengan ω sehingga dimensi hasil masih m/rad bukan m/s.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan Sudut Batang Hubung ω₃ = φ̇ sebagai Fungsi Sudut Engkol</h3></summary>
  <p><strong>Catatan:</strong> Turunan pertama hubungan sin φ = (sin θ)/n terhadap waktu. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan sudut sesaat batang hubung ω₃(θ) dan mengidentifikasi saat ω₃ bernilai nol serta maksimum.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi implisit l·sin φ = r·sin θ menghasilkan l·cos φ·φ̇ = r·cos θ·ω; konvensi tanda minus yang mencerminkan ayunan berlawanan; nilai ekstrem |ω₃| saat θ = 0° dan 180° (ω₃ = ±ω/n); posisi diam sesaat ω₃ = 0 saat θ = 90° dan 270°.</p>
  <h4>Definisi &amp; notasi</h4><p>ω₃ = dφ/dt adalah kecepatan sudut batang hubung dalam rad/s. Tanda negatif menunjukkan arah putaran berlawanan dengan orientasi positif engkol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan eksak: ω₃(θ) = −ω·cos θ / √(n² − sin²θ). Bentuk pendekatan untuk n besar: ω₃ ≈ −(ω/n)·cos θ. Nilai maksimum dicapai di TMA dan TMB: |ω₃|_max = ω/n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4,0 dan ω = 314,159 rad/s (3000 putaran/menit): di TMA (θ = 0°), ω₃ = −314,159/4 = −78,54 rad/s; di θ = 60°, ω₃ = −314,159(0,5)/√15,25 = −40,22 rad/s; di θ = 90°, ω₃ = 0 rad/s. Latihan: tentukan nilai ω₃ di θ = 30° dan θ = 120°.</p>
  <h4>Batas Cakupan</h4><p>Kecepatan sudut batang hubung ini penting bagi penentuan kecepatan titik sembarang (Subbab 4E) dan energi kinetik rotasi di buku dinamika mesin; perhitungan torsi inersia berada di Buku 55.</p>
  <h4>Keterkaitan</h4><p>Melengkapi v(θ) Subbab 4A untuk memberikan deskripsi gerak penuh dua derajat informasi (translasi dan rotasi) pada tautan 3. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira ω₃ mencapai nilai maksimum ketika sudut φ mencapai maksimum (θ = 90°), padahal justru saat sudut φ ekstrem kecepatan sudutnya sama dengan nol.</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan Harmonik Pertama dan Kedua untuk Kecepatan Torak</h3></summary>
  <p><strong>Catatan:</strong> Penyederhanaan suku √(n² − sin²θ) ≈ n untuk pemisahan komponen primer dan sekunder. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan kecepatan torak pendekatan menjadi komponen frekuensi ω (primer) dan frekuensi 2ω (sekunder) serta menjelaskan efeknya terhadap kemiringan kurva.</p>
  <h4>Poin bahasan</h4><p>Turunan langsung x_app(θ) terhadap waktu; bentuk v_app = rω[sin θ + sin(2θ)/(2n)]; karakteristik komponen sin θ yang simetris terhadap 90° dan komponen sin 2θ yang mendorong puncak kecepatan maju ke θ &lt; 90°.</p>
  <h4>Definisi &amp; notasi</h4><p>v₁ = rω·sin θ adalah komponen kecepatan harmonik pertama (m/s); v₂ = (rω/(2n))·sin(2θ) adalah komponen kecepatan harmonik kedua (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan standar: v_app(θ) = rω·[sin θ + sin(2θ)/(2n)]. Pada θ = 90° dan 270°, sin(2θ) = 0 sehingga v_app(90°) = v_eksak(90°) = rω.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, n = 4,0, ω = 314,159 rad/s pada θ = 45°: v₁ = 11,107 m/s, v₂ = 15,708(1)/(8) = 1,964 m/s, sehingga v_app = 13,071 m/s (selisih −0,031 m/s atau −0,24% terhadap eksak 13,102 m/s). Latihan: hitung v₁, v₂, dan v_app pada θ = 135°.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini hanya cocok untuk n ≥ 3,5 pada analisis pendahuluan. Evaluasi galat pada sudut mendekati 75° untuk rasio batang sangat pendek harus menggunakan rumus eksak.</p>
  <h4>Keterkaitan</h4><p>Merupakan turunan dari ekspansi posisi Subbab 3C dan menghasilkan struktur harmonik yang diturunkan sekali lagi pada Subbab 5C. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi 2 pada suku sekunder saat menulis turunan dari (1 − cos 2θ)/(4n), sehingga menulis sin(2θ)/n bukan sin(2θ)/(2n).</p>
  </details>
  <details>
  <summary><h3>D. Sudut Engkol saat Kecepatan Torak Maksimum (Eksak vs Pendekatan)</h3></summary>
  <p><strong>Catatan:</strong> Penentuan titik nol percepatan a(θ) = 0 sebagai lokasi kecepatan puncak torak. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan sudut engkol θ_vmax dan nilai kecepatan maksimum torak v_max secara pendekatan maupun numerik eksak.</p>
  <h4>Poin bahasan</h4><p>Syarat ekstremum dv/dt = a(θ) = 0; pergeseran θ_vmax dari 90° menuju kuadran pertama seiring mengecilnya rasio n; persamaan kuadratik dalam cos θ untuk solusi pendekatan; mengapa batang hubung tegak lurus engkol hampir tepat menandai titik v_max.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_vmax adalah sudut engkol (0° &lt; θ &lt; 90°) ketika |v(θ)| mencapai nilai maksimum v_max (m/s); pada paruh langkah balik, puncak negatif tercapai pada 360° − θ_vmax.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari pendekatan a_app = rω²(cos θ + cos(2θ)/n) = 0 dan identitas cos 2θ = 2cos²θ − 1: 2cos²θ + n·cos θ − 1 = 0, sehingga cos θ_vmax ≈ (−n + √(n² + 8)) / 4. Untuk solusi eksak, selesaikan a_eksak(θ) = 0 secara numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, N = 3000 putaran/menit: pada n = 4,0 diperoleh solusi eksak v_max = 16,193 m/s di θ = 76,72° (pendekatan kuadratik memberi cos θ = 0,2247 → θ = 77,01°). Pada n = 3,0, v_max = 16,566 m/s di θ = 73,18°; pada n = 2,0, v_max = 17,643 m/s di θ = 67,70°. Latihan: hitung estimasi θ_vmax untuk n = 5,0.</p>
  <h4>Batas Cakupan</h4><p>Persamaan kuadratik di atas hanya berlaku untuk mekanisme segaris (e = 0) dengan ω konstan. Pada mekanisme offset, θ_vmax langkah turun dan langkah naik tidak lagi simetris terhadap 180°.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis kecepatan Bab 4 langsung ke pencarian akar percepatan nol pada Bab 5. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan maksimum torak terjadi tepat di θ = 90° dengan nilai v_max = rω; pada kenyataannya v_max selalu lebih besar dari rω untuk setiap n berhingga.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kecepatan Linier Titik Sembarang pada Batang Hubung</h3></summary>
  <p><strong>Catatan:</strong> Persamaan kecepatan relatif vektor v_G = v_A + ω₃ × r_{G/A} untuk titik berat dan titik kerja. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar dan arah vektor kecepatan linier titik berat G atau titik sembarang pada batang hubung dari v_A dan ω₃.</p>
  <h4>Poin bahasan</h4><p>Superposisi kecepatan translasi pena engkol A dan kecepatan rotasi relatif terhadap A; komponen ortogonal v_Gx dan v_Gy; besar kecepatan resultan |v_G| = √(v_Gx² + v_Gy²); verifikasi kasus batas ξ = 0 (kembali ke v_A) dan ξ = 1 (kembali ke v_B = v).</p>
  <h4>Definisi &amp; notasi</h4><p>v_A adalah vektor kecepatan pena engkol (m/s); r_{G/A} = ξ(r_B − r_A) adalah vektor posisi titik G relatif terhadap A (m); ω₃ = ω₃·k̂ adalah vektor kecepatan sudut batang hubung (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan kecepatan relatif: v_G = v_A + ω₃ × r_{G/A}. Dengan komponen langsung: v_Gx = −rω·sin θ − ξ·l·ω₃·sin φ dan v_Gy = rω·cos θ + ξ·l·ω₃·cos φ (dalam koordinat O₂ dengan x ke kanan). Besar kecepatan: v_G = √(v_Gx² + v_Gy²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, l = 0,200 m (n = 4), ω = 314,159 rad/s, ξ = 0,30 pada θ = 90°: karena ω₃ = 0 di θ = 90°, seluruh batang hubung mengalami translasi sesaat dengan v_A = v_G = v_B = (−15,708, 0) m/s (arah ke kiri menuju O₂). Latihan: hitung vektor v_G di θ = 0° saat ω₃ = −78,54 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini menggunakan koordinat benda kaku tanpa regangan aksial batang hubung dan menjadi masukan dasar pada perhitungan energi kinetik di buku dinamika mesin.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan koordinat titik G dari Subbab 3D serta ω₃ dari Subbab 4B, sekaligus mempersiapkan validasi poligon kecepatan grafis di Subbab 6A. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menginterpolasi hanya besar skalar |v_G| secara linier di antara |v_A| dan |v_B| tanpa menjumlahkan komponen vektor x dan y.</p>
  </details>
  <details>
  <summary><h3>F. Contoh Perhitungan Kecepatan Torak dari Putaran Poros Engkol (RPM)</h3></summary>
  <p><strong>Catatan:</strong> Latihan terstruktur mengaitkan spesifikasi mesin nyata (RPM, langkah S) dengan kecepatan rata-rata dan puncak. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan rata-rata torak (mean piston speed), kecepatan puncak v_max, dan profil v(θ) lengkap dari spesifikasi teknis RPM, diameter, langkah, dan n.</p>
  <h4>Poin bahasan</h4><p>Definisi kecepatan rata-rata torak v_mean = 2·S·(N_rpm/60); perbandingan v_max/v_mean yang selalu lebih besar dari π/2 ≈ 1,571; interpretasi batas praktis kecepatan rata-rata torak pada mesin otomotif dan kompresor industri sebagai indikator keausan dan gesekan.</p>
  <h4>Definisi &amp; notasi</h4><p>S = 2r adalah langkah efektif torak (m); v_mean adalah kecepatan rata-rata torak selama satu siklus naik-turun (m/s); faktor pengali puncak k_v = v_max / v_mean (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_mean = 2·S·N_rpm / 60 = 4·r·N_rpm / 60 = (2/π)·rω. Untuk mesin ideal harmonik murni (n → ∞), v_max / v_mean = π/2 ≈ 1,5708. Pada n berhingga, k_v &gt; π/2 akibat kontribusi komponen sekunder.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kompresor dengan r = 0,060 m (S = 0,120 m), l = 0,240 m (n = 4,0), dan N = 1200 putaran/menit memiliki ω = 125,664 rad/s, rω = 7,540 m/s, dan v_mean = 2(0,120)(20) = 4,800 m/s. Kecepatan puncaknya sekitar 1,031 × rω ≈ 7,773 m/s (k_v ≈ 1,619). Latihan: hitung v_mean dan estimasi v_max untuk mesin r = 0,045 m, n = 3,5, N = 5000 putaran/menit.</p>
  <h4>Batas Cakupan</h4><p>Batas kecepatan rata-rata torak industri bersifat empiris dan sangat bergantung pada material cincin, pelumasan, dan pendinginan dinding silinder. Pembahasan batas operasional kompresor dirinci di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh rumus analitis Bab 4 dengan praktik pembacaan spesifikasi katalog mesin di Bab 16 dan Bab 17. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghitung v_mean hanya dengan rumus S·N_rpm/60 tanpa faktor 2, lupa bahwa satu putaran engkol menempuh dua kali langkah (langkah turun dan langkah naik).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Percepatan Analitis Torak dan Batang Hubung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan percepatan linier torak dan percepatan sudut batang hubung secara eksak maupun pendekatan harmonik, membedakan komponen primer-sekunder, serta memetakan perannya sebagai sumber eksitasi inersia.</p>
  <details>
  <summary><h3>A. Penurunan Kedua Jarak Torak terhadap Waktu (Percepatan Eksak)</h3></summary>
  <p><strong>Catatan:</strong> Derivasi penuh a(θ) = dv/dt termasuk suku sin²(2θ) di penyebut pangkat tiga. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan eksak percepatan linier torak a(θ) secara matematis dan memeriksa konsistensinya melalui diferensiasi numerik beda hingga.</p>
  <h4>Poin bahasan</h4><p>Penerapan aturan hasil bagi pada suku sin(2θ) / (2√(n² − sin²θ)); kemunculan dua suku koreksi oblikuitas dengan penyebut pangkat satu dan pangkat tiga; konvensi tanda positif (percepatan ke arah poros engkol) dan negatif (perlambatan menuju TMA).</p>
  <h4>Definisi &amp; notasi</h4><p>a(θ) = dv/dt = d²x/dt² adalah percepatan linier torak sesaat (m/s²); bernilai positif di TMA (mengarah turun ke poros engkol) dan negatif di TMB (mengarah naik ke TMA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan eksak untuk ω konstan: a(θ) = rω²·[cos θ + cos(2θ)/√(n² − sin²θ) + sin²(2θ)/(4(n² − sin²θ)^(3/2))]. Di θ = 0° (TMA), a(0°) = rω²(1 + 1/n). Di θ = 180° (TMB), a(180°) = −rω²(1 − 1/n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, n = 4,0, N = 3000 putaran/menit (ω = 314,159 rad/s, rω² = 4934,80 m/s²): di θ = 0°, a = +6168,50 m/s²; di θ = 90°, a = −1274,16 m/s²; di θ = 180°, a = −3701,10 m/s². Terverifikasi cocok hingga dua angka desimal terhadap diferensiasi numerik v(θ). Latihan: hitung a(30°) dan a(60°) menggunakan rumus eksak.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini mengasumsikan kecepatan sudut engkol konstan (α₂ = 0) dan mekanisme segaris (e = 0). Fluktuasi kecepatan sudut sesaat menambahkan suku percepatan tangensial engkol.</p>
  <h4>Keterkaitan</h4><p>Merupakan turunan langsung dari v(θ) Subbab 4A dan menjadi dasar verifikasi keakuratan pendekatan harmonik Subbab 5C. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku sin²(2θ)/(4(n² − sin²θ)^(3/2)) saat menurunkan hasil bagi sehingga perhitungan eksak di θ = 45° atau θ = 90° meleset.</p>
  </details>
  <details>
  <summary><h3>B. Percepatan Sudut Batang Hubung α₃ = φ̈ sebagai Fungsi θ dan ω</h3></summary>
  <p><strong>Catatan:</strong> Turunan waktu kedua dari hubungan sin φ = (sin θ)/n untuk rotasi batang hubung. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung percepatan sudut batang hubung α₃(θ) serta mengenali bahwa nilai ekstrem α₃ terjadi di sekitar θ = 90° dan 270°.</p>
  <h4>Poin bahasan</h4><p>Turunan pertama ω₃(θ) = −ω·cos θ / √(n² − sin²θ); penyederhanaan menjadi bentuk eksak α₃ = ω²·sin θ·(n² − 1) / (n² − sin²θ)^(3/2); kondisi α₃ = 0 di TMA dan TMB; pendekatan α₃ ≈ (ω²/n)·sin θ untuk n besar.</p>
  <h4>Definisi &amp; notasi</h4><p>α₃ = dω₃/dt = d²φ/dt² adalah percepatan sudut batang hubung dalam rad/s². Tanda positif menunjukkan percepatan rotasi searah arah acuan positif φ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan eksak (ω konstan): α₃(θ) = ω²·(n² − 1)·sin θ / (n² − sin²θ)^(3/2). Pendekatan orde pertama: α₃_app(θ) ≈ (ω²/n)·sin θ. Di TMA (θ = 0°) dan TMB (θ = 180°), sin θ = 0 sehingga α₃ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4,0 dan ω = 314,159 rad/s (ω² = 98696 rad²/s²): di θ = 90°, α₃ = 98696·(15)·(1) / (15)^(3/2) = 98696 / √15 = +25483 rad/s². Pendekatan sederhana memberi 98696/4 = 24674 rad/s² (selisih −3,2%). Latihan: hitung α₃ eksak pada θ = 45° untuk n = 3,5.</p>
  <h4>Batas Cakupan</h4><p>Percepatan sudut ini tidak memasukkan lenturan elastis batang hubung (whipping vibration) pada putaran sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi a(θ) Subbab 5A dan dibutuhkan pada konstruksi poligon percepatan grafis di Subbab 6C untuk komponen tangensial a_{B/A}^t. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan percepatan sudut batang hubung dengan nol pada θ = 90° hanya karena kecepatan sudut ω₃ sedang melewati nilai nol.</p>
  </details>
  <details>
  <summary><h3>C. Komponen Percepatan Primer (Harmonik Pertama) dan Sekunder (Harmonik Kedua)</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan a_app menjadi frekuensi ω dan 2ω yang menjadi kunci teori getaran mesin. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan percepatan torak pendekatan menjadi komponen primer a₁ dan sekunder a₂ serta menjelaskan perbedaan amplitudo dan frekuensinya.</p>
  <h4>Poin bahasan</h4><p>Derivasi a_app = rω²[cos θ + cos(2θ)/n]; komponen primer berfrekuensi 1× putaran poros dengan amplitudo rω²; komponen sekunder berfrekuensi 2× putaran poros dengan amplitudo rω²/n; efek penguatan di TMA (sefase) dan pelemahan di TMB (berlawanan fasa).</p>
  <h4>Definisi &amp; notasi</h4><p>a₁ = rω²·cos θ adalah percepatan harmonik primer (m/s²); a₂ = (rω²/n)·cos(2θ) adalah percepatan harmonik sekunder (m/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>a_app(θ) = a₁ + a₂ = rω²·cos θ + (rω²/n)·cos(2θ). Rasio amplitudo sekunder terhadap primer = 1/n. Pada θ = 0°, a₁ dan a₂ sama-sama positif sehingga saling menjumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, n = 4,0, ω = 314,159 rad/s (rω² = 4934,80 m/s²): di TMA (θ = 0°), a₁ = +4934,80 m/s² dan a₂ = +1233,70 m/s² → total +6168,50 m/s². Di TMB (θ = 180°), a₁ = −4934,80 m/s² dan a₂ = +1233,70 m/s² → total −3701,10 m/s². Latihan: hitung a₁ dan a₂ di θ = 45° dan θ = 90°.</p>
  <h4>Batas Cakupan</h4><p>Dekomposisi dua harmonik mengabaikan suku harmonik ke-4, ke-6, dan seterusnya yang menjadi signifikan ketika n kurang dari 3.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis pembatalan harmonik multi-silinder pada Bab 12 dan menjadi jembatan langsung menuju penyeimbangan gaya inersia di Buku 55. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira komponen sekunder cos(2θ) juga berbalik tanda di TMB (θ = 180°), padahal cos(360°) = +1 sehingga selalu memperbesar TMA dan mengurangi magnitudo TMB.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Percepatan Eksak dan Pendekatan pada Nilai n Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi numerik selisih a_eksak dan a_app sepanjang 0°–180° untuk n = 2, 3, 4, 5. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur seberapa besar penyimpangan pendekatan dua harmonik terhadap percepatan eksak pada berbagai rasio n dan sudut engkol θ.</p>
  <h4>Poin bahasan</h4><p>Kesamaan persis a_eksak = a_app di θ = 0° dan θ = 180° untuk semua n &gt; 1; lokasi penyimpangan terbesar di sekitar θ = 45°–90°; efek penurunan galat cepat saat n dinaikkan dari 2 menjadi 4 atau 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Δa = a_eksak − a_app adalah galat percepatan (m/s²); ε_a = (|Δa| / rω²) × 100% adalah galat ternormalisasi terhadap percepatan sentripetal engkol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada θ = 90°, a_eksak(90°) = −rω² / √(n² − 1) sedangkan a_app(90°) = −rω² / n. Selisih di θ = 90°: Δa(90°) = rω²·[1/n − 1/√(n² − 1)].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, n = 4,0, ω = 314,159 rad/s (rω² = 4934,80 m/s²): di θ = 90°, a_eksak = −1274,16 m/s² sedangkan a_app = −1233,70 m/s² (selisih −40,46 m/s² atau 0,82% dari rω²). Di θ = 75°, a_eksak = +181,49 m/s² dan a_app = +208,80 m/s². Latihan: hitung Δa(90°) dalam persen dari rω² untuk n = 2,0 dan n = 3,0.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini dibatasi pada galat rumus akibat pemotongan deret harmonik, belum memasukkan ketidakpastian pengukuran RPM atau toleransi dimensi r dan l.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas peringatan Subbab 3E dan dirinci lebih lanjut pada evaluasi batas n kurang dari 3 di Bab 9. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap a_app = a_eksak pada θ = 90° seperti yang terjadi pada kecepatan torak; kenyataannya pada θ = 90° percepatan pendekatan justru memiliki galat lokal besar.</p>
  </details>
  <details>
  <summary><h3>E. Percepatan Ekstrem di TMA, TMB, dan Titik Balik Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi nilai puncak percepatan sebagai dasar pemeriksaan beban kejut kinematik. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan besar percepatan ekstrem torak di TMA, TMB, dan titik balik serta mengenali kasus khusus ketika percepatan maksimum tidak berada di TMB.</p>
  <h4>Poin bahasan</h4><p>Posisi global maksimum absolut percepatan selalu berada di TMA (θ = 0°) dengan nilai rω²(1 + 1/n); besar percepatan di TMB (θ = 180°) sebesar rω²(1 − 1/n); kasus unik untuk n sangat pendek (n &lt; 2) ketika ekstrem negatif tidak lagi di TMB.</p>
  <h4>Definisi &amp; notasi</h4><p>a_TMA = rω²(1 + 1/n) adalah percepatan positif maksimum (m/s²); a_TMB = −rω²(1 − 1/n) adalah percepatan di titik mati bawah (m/s²); R_a = |a_TMA / a_TMB| = (n + 1)/(n − 1) adalah rasio asimetri percepatan ujung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan pendekatan dua harmonik, turunan da_app/dθ = −rω²[sin θ + (2/n)sin(2θ)] = 0 memberi solusi sin θ = 0 (TMA/TMB) serta cos θ = −n/4 yang hanya muncul jika n &lt; 4. Rasio ujung: R_a = (n + 1) / (n − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4,0: a_TMA = 1,25·rω², a_TMB = −0,75·rω², sehingga R_a = 5/3 ≈ 1,667 (percepatan di TMA 66,7% lebih besar dari TMB). Pada n = 3,0: R_a = 4/2 = 2,000. Pada n = 2,0: R_a = 3/1 = 3,000. Latihan: hitung rasio R_a untuk n = 5,0.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi percepatan ekstrem ini merupakan batas kinematik ideal benda kaku; adanya tumbukan tekanan gas pembakaran di TMA tidak termasuk dalam angka a_TMA.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemetaan percepatan Subbab 5C–5D dengan implikasi gaya inersia di Subbab 5F dan studi kasus Bab 16. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai percepatan di TMB untuk memperkirakan beban inersia maksimum, padahal nilainya jauh lebih rendah daripada percepatan di TMA.</p>
  </details>
  <details>
  <summary><h3>F. Percepatan Torak sebagai Sumber Eksitasi Gaya Inersia (Tanpa Perhitungan Gaya)</h3></summary>
  <p><strong>Catatan:</strong> Jembatan konseptual yang menjelaskan mengapa profil a(θ) menentukan getaran mesin tanpa menghitung gaya. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan kualitatif antara bentuk gelombang percepatan a(θ) (harmonik primer dan sekunder) dengan eksitasi getaran bolak-balik mesin.</p>
  <h4>Poin bahasan</h4><p>Hukum Newton kedua secara proporsional (a(θ) sebagai pemicu percepatan massa bolak-balik); mengapa peningkatan putaran mesin (ω) dua kali lipat melipatgandakan beban percepatan empat kali lipat (∝ ω²); peran harmonik kedua dalam menimbulkan getaran berfrekuensi 2× RPM.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksitasi inersia kinematik adalah variasi percepatan a(θ) yang dialami komponen bermassa bolak-balik (torak, pena torak, dan bagian atas batang hubung) selama satu putaran engkol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan skala frekuensi dan kecepatan: a(θ) ∝ r·ω²·[cos θ + (1/n)·cos(2θ)]. Jika N_rpm digandakan (N₂ = 2N₁), maka ω₂ = 2ω₁ sehingga percepatan naik 4 kali lipat di seluruh posisi θ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor berkecepatan r = 0,060 m, n = 4,0, menaikkan putaran dari 1200 ke 2400 putaran/menit akan menaikkan percepatan TMA dari 1184,35 m/s² menjadi 4737,40 m/s² (tepat 4× lipat) tanpa mengubah geometri mekanisme. Latihan: jelaskan mengapa memperpanjang batang hubung (menaikkan n) dapat meredam eksitasi frekuensi 2× RPM.</p>
  <h4>Batas Cakupan</h4><p>Sesuai batas cakupan Buku 49, perhitungan gaya inersia dalam satuan newton, distribusi massa ekivalen, counterweight engkol, serta balance shaft diserahkan seluruhnya ke Buku 55 (Keseimbangan Massa).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan menghubungkan kurva percepatan terhadap kebutuhan desain dinamika di Buku 55 dan kajian multi-silinder Bab 12. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan putaran mesin berbanding lurus dengan kenaikan percepatan torak (faktor 2× alih-alih 4×).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Analisis Grafis Kecepatan dan Percepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode poligon vektor, pusat kecepatan sesaat (instant center), serta konstruksi cepat Klein dan Ritterhaus sebagai pembanding visual terhadap solusi analitis.</p>
  <details>
  <summary><h3>A. Poligon Kecepatan dengan Persamaan Kecepatan Relatif</h3></summary>
  <p><strong>Catatan:</strong> Penyusunan diagram vektor v_B = v_A + v_{B/A} berskala untuk verifikasi arah dan magnitudo. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar poligon kecepatan berskala untuk mekanisme slider-crank pada sudut θ tertentu dan membaca v_B serta v_{B/A} langsung dari panjang segmen.</p>
  <h4>Poin bahasan</h4><p>Penentuan kutub kecepatan o_v (titik berkecepatan nol); menggambar vektor oa = v_A tegak lurus engkol O₂A; menarik garis arah v_{B/A} tegak lurus batang hubung AB dari a; menarik garis arah v_B sejajar sumbu luncur dari o_v hingga berpotongan di titik b.</p>
  <h4>Definisi &amp; notasi</h4><p>Poligon kecepatan adalah diagram vektor ruang kecepatan dengan skala s_v (m/s per cm). Titik o_v mewakili semua titik pada rangka tetap (link 1); segmen ab mewakili v_{B/A}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan vektor grafis: v_B = v_A + v_{B/A}. Besarnya: v_A = ω·r (tegak lurus O₂A); arah v_{B/A} ⊥ AB; arah v_B ∥ sumbu silinder. Dari panjang segmen ab terukur, kecepatan sudut batang hubung diperoleh sebagai ω₃ = |v_{B/A}| / l.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, l = 0,200 m, N = 3000 putaran/menit (v_A = 15,708 m/s), pilih skala 1 cm = 2 m/s sehingga panjang oa = 7,854 cm. Pada θ = 60° (arah v_A pada 150°), tarik garis tegak lurus AB (sudut φ = 12,50°) hingga memotong sumbu horizontal; hasil bacaan v_B ≈ 15,35 m/s. Latihan: selesaikan poligon kecepatan pada θ = 45° dengan skala 1 cm = 2 m/s.</p>
  <h4>Batas Cakupan</h4><p>Metode grafis hanya memberikan nilai sesaat pada satu sudut θ tertentu dan keakuratannya dibatasi oleh ketelitian mistar, busur derajat, dan ketebalan garis gambar.</p>
  <h4>Keterkaitan</h4><p>Menguji secara visual hasil persamaan kecepatan analitis Subbab 4A–4B dan menjadi langkah pendahuluan sebelum menggambar poligon percepatan di Subbab 6C. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menarik arah v_{B/A} sejajar batang hubung AB bukan tegak lurus, atau salah menentukan tanda arah putar ω₃ dari vektor ab.</p>
  </details>
  <details>
  <summary><h3>B. Pusat Kecepatan Sesaat (Instant Center) pada Slider-Crank</h3></summary>
  <p><strong>Catatan:</strong> Penentuan lokasi keenam pusat sesaat dan pemakaian teorema Aronhold-Kennedy. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan keenam pusat kecepatan sesaat (instant center) pada slider-crank dan memakai I₁₃ untuk menghitung kecepatan torak serta ω₃.</p>
  <h4>Poin bahasan</h4><p>Jumlah total pusat sesaat K = N(N − 1)/2 = 6; empat pusat primer I₁₂, I₂₃, I₃₄, I₁₄ (di tak hingga tegak lurus sumbu luncur); penentuan pusat sekunder I₁₃ melalui perpotongan garis I₁₂–I₂₃ dan garis tegak lurus sumbu luncur di I₃₄; konsep rasio jarak ke I₁₃.</p>
  <h4>Definisi &amp; notasi</h4><p>I_ij adalah titik bersama pada bidang gerak yang memiliki vektor kecepatan linier sama baik dianggap sebagai bagian dari tautan i maupun tautan j. Untuk slider-crank, I₁₄ berada di tak hingga arah tegak lurus garis luncur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah pusat: K = 4(3)/2 = 6. Setelah I₁₃ ditemukan, karena link 3 berotasi sesaat terhadap I₁₃, berlaku hubungan: ω₃ = v_A / (A·I₁₃) dan v_B = ω₃ · (B·I₁₃) = v_A · (B·I₁₃)/(A·I₁₃).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 90° untuk slider-crank segaris, garis O₂A (vertikal) dan garis tegak lurus sumbu luncur di B (vertikal) menjadi sejajar, sehingga I₁₃ berada di tak hingga vertikal. Akibatnya ω₃ = 0 dan v_B = v_A = rω (link 3 bertranslasi sesaat). Latihan: tentukan posisi I₁₃ dan I₂₄ secara grafis pada θ = 60°.</p>
  <h4>Batas Cakupan</h4><p>Metode instant center sangat cepat untuk analisis kecepatan tetapi tidak dapat digunakan secara langsung untuk mencari percepatan karena adanya komponen sentripetal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metode poligon kecepatan Subbab 6A dengan konsep pusat sesaat empat batang yang diperdalam di Buku 48. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan pusat sesaat I₁₄ tepat di pena torak B alih-alih di tak hingga sepanjang garis yang tegak lurus lintasan luncur.</p>
  </details>
  <details>
  <summary><h3>C. Poligon Percepatan dan Identifikasi Komponen Normal-Tangensial</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi diagram vektor percepatan a_B = a_A^n + a_{B/A}^n + a_{B/A}^t. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar poligon percepatan berskala dengan memisahkan komponen normal (sentripetal) dan tangensial pada batang hubung.</p>
  <h4>Poin bahasan</h4><p>Kutub percepatan o_a; vektor percepatan sentripetal engkol a_A^n = rω² mengarah ke O₂; penjumlahan vektor normal relatif a_{B/A}^n = ω₃²·l mengarah dari B ke A; perpotongan garis tegak lurus AB (arah a_{B/A}^t) dengan sumbu luncur (arah a_B).</p>
  <h4>Definisi &amp; notasi</h4><p>a_A^n adalah percepatan normal pena engkol (m/s²); a_{B/A}^n adalah percepatan normal titik B relatif terhadap A (m/s²); a_{B/A}^t = α₃·l adalah percepatan tangensial relatif (m/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan vektor: a_B = a_A^n + a_A^t + a_{B/A}^n + a_{B/A}^t. Untuk ω konstan (a_A^t = 0): |a_A^n| = rω² (arah A→O₂); |a_{B/A}^n| = v_{B/A}²/l = ω₃²·l (arah B→A); arah a_{B/A}^t ⊥ AB; arah a_B ∥ sumbu langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 60° (r = 0,050 m, l = 0,200 m, ω = 314,159 rad/s, ω₃ = −40,22 rad/s): |a_A^n| = 4934,80 m/s² (arah 240°); |a_{B/A}^n| = (40,22)²(0,200) = 323,53 m/s² (mengarah dari B ke A). Perpotongan pada sumbu x menghasilkan a_B ≈ +1851 m/s². Latihan: gambar poligon percepatan di TMA (θ = 0°) saat a_{B/A}^t = 0.</p>
  <h4>Batas Cakupan</h4><p>Poligon percepatan membutuhkan nilai kecepatan relatif v_{B/A} (atau ω₃) dari poligon kecepatan terlebih dahulu; kesalahan baca kecepatan akan terkuadratkan pada a_{B/A}^n.</p>
  <h4>Keterkaitan</h4><p>Merupakan pasangan grafis bagi percepatan analitis Subbab 5A–5B dan dasar metode cepat Klein pada Subbab 6D. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan vektor normal relatif a_{B/A}^n dari A ke B (keluar) alih-alih dari B ke A (menuju pusat rotasi relatif A).</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi Klein dan Metode Ritterhaus untuk Percepatan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Prosedur geometris langsung di atas gambar mekanisme tanpa membuat poligon kecepatan terpisah. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan konstruksi Klein langkah demi langkah pada gambar berskala slider-crank segaris untuk memperoleh kecepatan dan percepatan torak sekaligus.</p>
  <h4>Poin bahasan</h4><p>Langkah konstruksi Klein: perpanjangan garis batang hubung BA memotong sumbu vertikal O₂ di titik M; lingkaran berpusat di A dengan jari-jari AM; lingkaran berdiameter AB; garis hubung kedua perpotongan lingkaran memotong sumbu luncur di titik N; poligon O₂AMN.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi Klein adalah metode grafis tertutup pada slider-crank segaris di mana segmen O₂M mewakili vektor kecepatan (skala ω) dan segmen O₂N mewakili vektor percepatan torak (skala ω²) secara langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan skala posisi 1 : k_s, hasil bacaan vektor kecepatan adalah v_B = ω·(O₂M)·k_s dan percepatan torak adalah a_B = ω²·(O₂N)·k_s. Posisi titik N di kanan atau kiri O₂ menunjukkan arah vektor percepatan terhadap poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 60° dengan r = 50 mm dan l = 200 mm, perpanjangan batang hubung BA memotong garis vertikal melalui O₂ di titik M pada ketinggian y_M ≈ 48,84 mm. Perkalian ω·y_M = 314,159 × 0,04884 = 15,345 m/s, tepat sama dengan v_B analitis. Latihan: jelaskan keterbatasan konstruksi Klein jika θ mendekati 0° atau 180°.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi Klein standar hanya berlaku untuk slider-crank segaris (e = 0) dengan ω konstan. Untuk konfigurasi offset atau θ mendekati titik mati, titik perpotongan mudah keluar kertas gambar atau tidak stabil.</p>
  <h4>Keterkaitan</h4><p>Menyediakan jalan pintas grafis dibandingkan konstruksi dua tahap Subbab 6A dan 6C. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor skala percepatan ω tanpa mengkuadratkannya (ω²) saat membaca panjang segmen O₂N.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Ketelitian Metode Grafis versus Analitis</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi sumber galat gambar manual (ketebalan pena, perpotongan sudut lancip) versus akurasi floating-point. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kapan metode grafis memadai (verifikasi intuisi awal) dan kapan metode analitis wajib digunakan (desain produksi, optimasi, multi-posisi).</p>
  <h4>Poin bahasan</h4><p>Sumber galat gambar tangan: toleransi garis ±0,2–0,5 mm, perpotongan garis hampir sejajar, dan perambatan galat dari poligon kecepatan ke percepatan; efisiensi waktu pada analisis 360 derajat penuh (36–360 posisi) dengan metode analitis.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat gambar Δd (mm) adalah deviasi pengukuran mistar/busur yang terkonversi menjadi galat kecepatan Δv = s_v·Δd dan galat percepatan Δa = s_a·Δd.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika skala percepatan adalah s_a = 1000 m/s² per cm (100 m/s² per mm) dan kesalahan baca manual Δd = ±0,3 mm, maka ketidakpastian hasil sudah mencapai ±30 m/s². Semakin kecil sudut perpotongan dua garis konstruksi, semakin besar pengali galat (∝ 1/sin γ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 75° dengan n = 4,0, percepatan torak kecil (+181,49 m/s²) dibandingkan skala percepatan engkol (4934,80 m/s²). Kesalahan gambar 0,5 mm pada skala 1 cm = 1000 m/s² menghasilkan galat ±50 m/s² (±27,5% relatif!). Latihan: pilih skala gambar terbaik untuk meminimalkan galat baca di kertas A3.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mengasumsikan pengerjaan manual dengan alat gambar teknik konvensional; penggambaran berbasis CAD parametrik presisi tinggi memiliki ketelitian mendekati analitis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh metode grafis Bab 6 dengan verifikasi silang numerik di Subbab 6F dan algoritma Python di Bab 15. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan poligon gambar tangan untuk menentukan sudut θ_vmax secara presisi ketika percepatan berada di sekitar nilai nol.</p>
  </details>
  <details>
  <summary><h3>F. Validasi Silang Poligon Grafis terhadap Perhitungan Numerik Python/Kalkulator</h3></summary>
  <p><strong>Catatan:</strong> Protokol audit dua arah agar kesalahan tanda aljabar maupun kesalahan gambar langsung terdeteksi. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur validasi silang sederhana yang membandingkan besar dan arah vektor dari metode grafis terhadap keluaran rumus analitis.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa lima poin: tanda gerak torak, arah putaran ω₃, besaran relatif v_B terhadap rω, posisi percepatan di TMA/TMB, dan uji kasus sudut istimewa (θ = 0°, 90°, 180°).</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi silang adalah pencocokan dua metode independen (analitis dan grafis) pada titik uji yang sama; ambang selisih terima untuk gambar tangan umumnya ≤ 2–3% terhadap skala maksimum rω atau rω².</p>
  <h4>Rumus &amp; prosedur</h4><p>Persentase selisih ternormalisasi: E_v = |v_grafis − v_analitis| / (rω) × 100% dan E_a = |a_grafis − a_analitis| / (rω²) × 100%. Bila E_v &gt; 3% atau E_a &gt; 5%, periksa ulang konversi RPM, tanda sin/cos, atau skala gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 60° (n = 4,0, rω = 15,708 m/s), poligon grafis membaca v_B = 15,2 m/s sedangkan kalkulator memberi 15,345 m/s; diperoleh E_v = |15,2 − 15,345|/15,708 = 0,92% (lulus uji validasi grafis). Latihan: lakukan validasi silang pada θ = 120° untuk v_B dan a_B.</p>
  <h4>Batas Cakupan</h4><p>Validasi silang mendeteksi kesalahan prosedural dan tanda, tetapi tidak menggantikan pengujian fisik pada prototipe nyata jika terdapat deformasi atau celah mekanis besar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan penerapan komputasi terotomasi pada Bab 15. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menilai perbedaan hasil hanya dengan persen relatif terhadap v_B lokal ketika v_B sedang mendekati nol di TMA atau TMB sehingga rasio galat membesar semu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Titik Mati, Langkah Efektif, dan Sudut Kembali Cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kondisi geometris ekstrem di Titik Mati Atas (TMA) dan Titik Mati Bawah (TMB), perhitungan langkah efektif, simetri waktu langkah, serta pencegahan penguncian.</p>
  <details>
  <summary><h3>A. Penentuan Posisi Titik Mati Atas (TMA) dan Titik Mati Bawah (TMB)</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi kolinier engkol dan batang hubung yang menghentikan gerak torak sesaat. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi geometris dan sudut engkol pada TMA (extended dead center) serta TMB (retracted dead center) untuk konfigurasi segaris maupun offset.</p>
  <h4>Poin bahasan</h4><p>Pengertian kondisi segaris (collinearity) antara O₂, A, dan B; TMA terjadi saat engkol dan batang hubung membentang penuh (jarak l + r); TMB terjadi saat keduanya tumpang tindih (jarak l − r); posisi sudut θ = 0° dan 180° hanya berlaku tepat pada e = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>TMA (Top Dead Center / TDC) adalah posisi terjauh torak dari poros engkol; TMB (Bottom Dead Center / BDC) adalah posisi terdekat torak terhadap poros engkol; pada kedua titik ini kecepatan linier torak v = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak O₂B di titik mati: d_TMA = l + r dan d_TMB = l − r. Untuk segaris (e = 0): θ_TMA = 0°, θ_TMB = 180°. Untuk offset (e &gt; 0): θ_TMA = −arcsin(e/(l + r)) dan θ_TMB = 180° − arcsin(e/(l − r)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada slider-crank segaris r = 0,050 m dan l = 0,200 m: d_TMA = 0,250 m dan d_TMB = 0,150 m. Jika diberi offset e = 0,025 m, titik mati bergeser ke sudut θ_TMA = −5,739° dan θ_TMB = 170,406°. Latihan: tentukan kedua jarak d_TMA dan d_TMB untuk r = 0,045 m, l = 0,180 m.</p>
  <h4>Batas Cakupan</h4><p>Penamaan 'Atas' dan 'Bawah' berasal dari konvensi silinder vertikal; pada mesin horizontal atau boxer digunakan istilah Inner Dead Center (IDC) dan Outer Dead Center (ODC).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas geometri Subbab 1C dengan penurunan langkah efektif di Subbab 7B dan analisis offset penuh di Bab 8. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa titik mati pada mesin offset selalu terjadi tepat pada θ = 0° dan 180°, padahal kedua titik mati bergeser dengan sudut yang tidak sama besar.</p>
  </details>
  <details>
  <summary><h3>B. Langkah Efektif Torak (S = 2r) dan Ruang Bebas Silinder (Clearance)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan antara langkah kinematik S dan panjang total silinder termasuk tinggi ruang sisa. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung langkah efektif torak S serta mengaitkannya dengan jarak aman ruang bebas (clearance height) di atas TMA dan di bawah TMB.</p>
  <h4>Poin bahasan</h4><p>S = d_TMA − d_TMB = 2r pada slider-crank segaris; independensi langkah S terhadap panjang batang hubung l pada konfigurasi segaris; pentingnya ruang bebas (clearance) untuk mencegah benturan kepala torak dengan kepala silinder atau katup.</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah jarak tempuh penuh torak dari TMA ke TMB (m atau mm); h_c adalah tinggi ruang bebas minimum antara puncak torak di TMA dan permukaan kepala silinder (m atau mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Slider-crank segaris: S = (l + r) − (l − r) = 2r. Volume langkah teoritis untuk diameter silinder D: V_d = (π/4)·D²·S. Rasio kompresi geometris (untuk model silinder datar): r_c = (S + h_c) / h_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor berdiameter D = 0,090 m dan jari-jari engkol r = 0,060 m memiliki langkah S = 2(0,060) = 0,120 m (120 mm) dan volume langkah V_d = (π/4)(0,090)²(0,120) = 763,41 cm³. Jika diubah panjang batang hubung dari 240 mm ke 210 mm, nilai S tetap 120 mm. Latihan: hitung perubahan V_d jika D dinaikkan menjadi 0,095 m.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan volume ruang bebas di atas mengasumsikan ruang bakar berbentuk silinder rata tanpa cekungan katup atau kubah torak (piston crown).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan kapasitas langkah kompresor pada studi kasus Bab 16. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperpanjang batang hubung l akan memperpanjang langkah torak S pada slider-crank segaris.</p>
  </details>
  <details>
  <summary><h3>C. Rasio Waktu Maju-Kembali pada Slider-Crank Segaris vs Offset</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi perbandingan sudut tempuh engkol antara langkah maju dan langkah balik. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio waktu kembali cepat (QRR) dari sudut engkol α dan β serta membedakan slider-crank segaris (QRR = 1) dari konfigurasi offset (QRR &gt; 1).</p>
  <h4>Poin bahasan</h4><p>Definisi sudut langkah maju α dan sudut langkah balik β dengan α + β = 360°; alasan QRR = 1 pada seluruh mekanisme segaris berapa pun nilai n; mekanisme geometris pergeseran e yang membuat α &gt; 180° dan β &lt; 180° pada arah putar yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>α adalah sudut putar engkol untuk langkah kerja/maju (derajat); β adalah sudut putar engkol untuk langkah balik (derajat); QRR = α / β adalah Time Ratio atau Quick-Return Ratio (tak berdimensi, ≥ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan ω konstan, waktu tempuh sebanding dengan sudut putar: QRR = t_maju / t_balik = α / β dan α + β = 360°. Pada segaris (e = 0): α = β = 180°, sehingga QRR = 1,000. Pada offset (e &gt; 0): Δθ = arcsin(e/(l − r)) − arcsin(e/(l + r)), sehingga QRR = (180° + Δθ)/(180° − Δθ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = 0,050 m, l = 0,200 m, e = 0,025 m: arcsin(0,025/0,150) = 9,594° dan arcsin(0,025/0,250) = 5,739°, menghasilkan Δθ = 3,855°. Maka α = 183,855°, β = 176,145°, dan QRR = 1,0438 (sekitar 4,4% lebih cepat di langkah balik). Latihan: hitung QRR jika e diperbesar menjadi 0,040 m.</p>
  <h4>Batas Cakupan</h4><p>Untuk memperoleh QRR tinggi (1,5–2,5) pada mesin perkakas, offset slider-crank biasa tidak memadai karena sudut tekan menjadi terlalu besar; gunakan inversi Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri titik mati Subbab 7A dengan desain kembali cepat inversi kedua di Bab 10 dan analisis offset di Bab 8. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menukar arah putar engkol saat merakit mekanisme offset sehingga langkah kerja justru menjadi lebih singkat dan gaya samping dinding silinder membesar.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Oblikuitas terhadap Simetri Kurva Langkah</h3></summary>
  <p><strong>Catatan:</strong> Mengapa gerak turun dari 0°→90° selalu lebih besar dari gerak 90°→180° meski QRR = 1. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan simetri waktu langkah (0°–180° vs 180°–360°) dari ketidaksimetrian internal setengah-langkah (0°–90° vs 90°–180°).</p>
  <h4>Poin bahasan</h4><p>Fraksi langkah yang ditempuh pada 90° pertama putaran engkol; posisi sudut ketika torak tepat melewati setengah langkah (x = r); efek batang hubung pendek yang membuat torak bergerak lebih cepat di separuh atas silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>f_90 = x(90°) / S adalah fraksi langkah pada seperempat putaran pertama dari TMA; θ_mid adalah sudut engkol saat x(θ_mid) = r (tepat di tengah silinder).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari x(90°) = r(1 + n − √(n² − 1)) dan S = 2r: f_90 = (1 + n − √(n² − 1)) / 2. Untuk n → ∞, f_90 = 0,500 (50%); untuk n berhingga, f_90 &gt; 0,500.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4,0: f_90 = (5 − √15)/2 = 0,5635 (56,35% langkah sudah selesai di θ = 90°, menyisakan hanya 43,65% pada 90°→180°). Pada n = 2,0: f_90 = (3 − √3)/2 = 0,6340 (63,40%). Latihan: hitung persentase langkah sisa dari θ = 90° hingga 180° untuk n = 3,0.</p>
  <h4>Batas Cakupan</h4><p>Nilai f_90 di atas berlaku untuk mekanisme segaris (e = 0) dan hanya menggambarkan distribusi geometri tanpa mempertimbangkan tekanan gas silinder.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa puncak kecepatan bergeser ke θ kurang dari 90° (Subbab 4D) dan percepatan TMA lebih besar dari TMB (Subbab 5E). Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio QRR = 1 pada mekanisme segaris berarti kecepatan torak antara paruh atas dan paruh bawah langkah juga simetris.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kondisi Batas Geometris untuk Mencegah Penguncian (Jamming)</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi batas sudut tekan kritis dan rasio l/r minimum agar dorongan torak tidak macet. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dua mode penguncian pada slider-crank: penguncian geometris perakitan dan penguncian gesekan (self-locking) akibat sudut tekan terlalu besar.</p>
  <h4>Poin bahasan</h4><p>Batas sudut tekan φ terhadap koefisien gesek statis μ antara torak dan dinding silinder; perbedaan penggerak dari engkol (tidak pernah self-lock di titik mati kinematik) versus penggerak dari torak (rawan macet tepat di TMA/TMB); peran roda gila.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut tekan (pressure angle) ψ adalah sudut antara garis gaya batang hubung dan arah translasi torak (pada segaris, ψ = |φ|). Sudut gesek ρ = arctan(μ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat bebas macet gesek saat torak menjadi penggerak: ψ_max &lt; 90° − ρ (umumnya praktik desain membatasi ψ_max ≤ 30° pada slider presisi, dan ≤ 20° pada mesin kecepatan tinggi). Syarat perakitan putar penuh tetap l &gt; r + |e|.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah mekanisme segaris menggunakan n = 1,5 (l = 1,5r), sudut tekan maksimumnya ψ_max = arcsin(1/1,5) = 41,81°. Gaya normal ke dinding silinder sebesar F_N = F_g·tan(41,81°) = 0,894·F_g, memicu keausan tinggi dan potensi kemacetan. Latihan: hitung n minimum agar ψ_max ≤ 18° pada konfigurasi segaris.</p>
  <h4>Batas Cakupan</h4><p>Batas sudut tekan praktis (≤ 20°–30°) bersifat pedoman rekayasa untuk meminimalkan gesekan dan keausan; nilai akurat koefisien gesek μ bergantung pada pelumasan dan kekasaran permukaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat perakitan Subbab 1D dengan evaluasi sudut tekan pada offset (Subbab 8E) dan studi kasus kompresor (Subbab 16C). Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mendesain mekanisme hanya agar memenuhi l &gt; r tanpa memeriksa apakah sudut tekan ψ_max sudah terlalu curam bagi pelumasan dinding silinder.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Slider-Crank Tak-Segaris (Offset) dan Asimetri Gerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas seluruh persamaan posisi, langkah efektif, kecepatan, dan percepatan untuk mekanisme slider-crank dengan pergeseran sumbu silinder e (desaxe).</p>
  <details>
  <summary><h3>A. Geometri Offset e, Jarak Ekstensi, dan Posisi Sudut Ekstrem θ₁, θ₂</h3></summary>
  <p><strong>Catatan:</strong> Penurunan sudut engkol dan posisi horizontal saat mekanisme mencapai kedua titik mati. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan loop vektor tertutup untuk slider-crank offset dan menentukan sudut ekstrem θ₁ (TMA) serta θ₂ (TMB).</p>
  <h4>Poin bahasan</h4><p>Penambahan komponen tetap offset e pada persamaan vertikal; pergeseran garis sumbu langkah sejajar sumbu x; penentuan sudut θ₁ saat panjang O₂B = l + r dan sudut θ₂ saat O₂B = l − r; pengamatan bahwa θ₂ − θ₁ tidak sama dengan 180°.</p>
  <h4>Definisi &amp; notasi</h4><p>e adalah jarak vertikal tegak lurus dari pusat poros engkol O₂ ke garis langkah torak (m); θ₁ adalah sudut engkol di titik mati terjauh (ekstensi); θ₂ adalah sudut engkol di titik mati terdekat (retraksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan vertikal offset: l·sin φ = r·sin θ − e. Saat ekstensi penuh (segmen lurus r + l): sin θ₁ = e / (l + r). Saat retraksi penuh (segmen lipat l − r): sin θ₂ = e / (l − r) dengan θ₂ di kuadran II (atau 180° − arcsin(e/(l − r)) sesuai arah sumbu).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, l = 0,200 m, dan e = 0,025 m: sudut ekstensi β₁ = arcsin(0,025/0,250) = 5,739°, sudut retraksi β₂ = arcsin(0,025/0,150) = 9,594°. Selisih sudut α − β = 2(β₂ − β₁) = 7,710°. Latihan: hitung β₁ dan β₂ untuk e = 0,010 m.</p>
  <h4>Batas Cakupan</h4><p>Syarat mutlak agar kedua sudut terdefinisi real dan mekanisme berputar penuh adalah e &lt; l − r. Jika e = l − r, terjadi singularitas di titik mati dalam.</p>
  <h4>Keterkaitan</h4><p>Memperluas persamaan loop segaris Subbab 3A dengan memasukkan parameter offset dari Subbab 1C. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda yang sama bagi e pada persamaan β₁ dan β₂ tanpa menggambar segitiga siku-siku ekstensi dan retraksi.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Langkah Efektif Offset: S = √((l+r)²−e²) − √((l−r)²−e²)</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian bahwa offset memperpanjang langkah efektif sedikit di atas 2r. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung langkah efektif S pada slider-crank offset dan membandingkannya secara kuantitatif terhadap nilai 2r pada konfigurasi segaris.</p>
  <h4>Poin bahasan</h4><p>Aplikasi teorema Pythagoras pada segitiga ekstensi (sisi miring l + r) dan retraksi (sisi miring l − r); pembuktian aljabar bahwa S_offset selalu lebih besar dari 2r selama e &gt; 0; dampak kecil offset tipis (e/r ≤ 0,2) terhadap kenaikan kapasitas langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>S_offset adalah panjang langkah efektif sepanjang garis luncur offset (m atau mm); ΔS = S_offset − 2r adalah tambahan langkah akibat eksentrisitas (m atau mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus eksak langkah efektif offset: S_offset = √((l + r)² − e²) − √((l − r)² − e²). Pemeriksaan batas e → 0 mengembalikan S = (l + r) − (l − r) = 2r.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, l = 0,200 m, dan e = 0,025 m: √(0,250² − 0,025²) = 0,24875 m dan √(0,150² − 0,025²) = 0,14790 m, sehingga S_offset = 0,100845 m (100,845 mm), lebih panjang 0,845 mm (0,85%) dibanding 100 mm. Latihan: hitung S_offset untuk e = 0,050 m pada r dan l yang sama.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini hanya menghitung jarak tempuh kinematik pada dua titik mati; volume langkah nyata juga dipengaruhi oleh kelonggaran ruang bebas dan bentuk kepala torak.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rumus S = 2r (Subbab 7B) untuk desain silinder desaxe. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira pergeseran sumbu offset memperpendek langkah torak karena sisi miring segitiga terproyeksi lebih pendek; kenyataannya pengurangan di sisi retraksi jauh lebih besar daripada pengurangan di sisi ekstensi.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Kecepatan dan Percepatan Eksak untuk Konfigurasi Offset</h3></summary>
  <p><strong>Catatan:</strong> Penurunan langsung x(θ), φ(θ), v(θ), dan a(θ) dengan suku offset e ≠ 0. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengevaluasi persamaan eksak posisi, kecepatan, dan percepatan torak pada mekanisme offset untuk sudut θ sembarang.</p>
  <h4>Poin bahasan</h4><p>Definisi jarak s(θ) = r·cos θ + √(l² − (r·sin θ − e)²); turunan pertama terhadap waktu untuk memperoleh v(θ) dan ω₃(θ); pemanfaatan metode numerik atau turunan rantai kedua untuk a(θ); ketiadaan simetri v(θ) pada kuadran atas dan bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>φ(θ) = arcsin((r·sin θ − e)/l) adalah sudut batang hubung offset; s(θ) adalah koordinat posisi pena torak diukur dari sumbu vertikal melalui O₂ (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan sudut batang hubung: ω₃ = (r·ω·cos θ) / (l·cos φ). Kecepatan linier torak: v = −r·ω·sin θ − l·ω₃·sin φ = −r·ω·sin(θ + φ) / cos φ. Percepatan linier torak: a = −r·ω²·cos(θ + φ)/cos φ − l·ω₃²/cos φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 90°, r = 0,050 m, l = 0,200 m, e = 0,025 m, ω = 314,159 rad/s: sin φ = (0,050 − 0,025)/0,200 = 0,125 → φ = 7,181°, ω₃ = 0, dan v = −15,708·sin(97,181°)/cos(7,181°) = −15,708 m/s (tanda minus menuju O₂). Latihan: hitung φ, ω₃, dan v pada θ = 270° untuk melihat asimetrinya.</p>
  <h4>Batas Cakupan</h4><p>Rumus di atas menggunakan tanda sudut sumbu koordinat standar (x ke kanan, θ berlawanan jarum jam). Hati-hati menjaga konsistensi tanda ketika membandingkan dengan konvensi θ = 0° di TMA.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi seluruh persamaan Bab 3–5 ke domain offset yang diimplementasikan secara numerik di Bab 15. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pendekatan sin φ ≈ (sin θ)/n milik mekanisme segaris saat menghitung kecepatan dan percepatan mekanisme offset.</p>
  </details>
  <details>
  <summary><h3>D. Rasio Kembali Cepat akibat Pergeseran Sumbu Silinder (Desaxe)</h3></summary>
  <p><strong>Catatan:</strong> Hubungan sensitivitas antara rasio offset ε = e/r, rasio batang n = l/r, dan nilai QRR. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pengaruh perubahan nilai offset e terhadap besar sudut kembali cepat Δθ serta memahami keterbatasan QRR maksimum pada slider-crank offset.</p>
  <h4>Poin bahasan</h4><p>Peningkatan QRR seiring membesarnya rasio e/r; berkurangnya efek offset jika batang hubung terlalu panjang (n besar); trade-off terhadap pembesaran langkah S dan peningkatan sudut tekan pada langkah balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Δθ = arcsin(e/(l − r)) − arcsin(e/(l + r)) adalah ketidaksimetrian sudut antara dua titik mati (derajat); QRR = (180° + Δθ) / (180° − Δθ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk r = const dan n = const: sudut maju α = 180° + Δθ, sudut balik β = 180° − Δθ. Pemilihan arah putar harus menjamin langkah beban berat menempuh sudut α (&gt; 180°).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = 0,050 m dan l = 0,200 m (n = 4,0): e = 0,010 m memberi QRR = 1,017; e = 0,025 m memberi QRR = 1,044; e = 0,050 m memberi QRR = 1,093. Angka QRR tetap moderat (&lt; 1,15) dibanding inversi kedua. Latihan: hitung berapa offset e yang dibutuhkan agar QRR = 1,05 pada n = 3,5.</p>
  <h4>Batas Cakupan</h4><p>Nilai e tinggi (&gt; 0,5r) tidak lazim digunakan pada motor bakar karena lonjakan sudut tekan saat langkah kompresi dan risiko kebocoran sisi rok torak.</p>
  <h4>Keterkaitan</h4><p>Membandingkan efektivitas QRR offset terhadap mekanisme quick-return khusus pada Bab 10. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencapai rasio QRR = 2,0 hanya dengan menggeser offset slider-crank tunggal hingga mendekati batas e = l − r.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Offset terhadap Sudut Tekan (Pressure Angle) dan Keausan Dinding Silinder</h3></summary>
  <p><strong>Catatan:</strong> Alasan rekayasa utama desaxe di mesin otomotif modern untuk meluruskan batang hubung saat ekspansi. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan nilai sudut tekan maksimum φ pada langkah turun (kerja) versus langkah naik (kompresi/buang) akibat offset e.</p>
  <h4>Poin bahasan</h4><p>Pengurangan sudut batang hubung maksimum di langkah turun: sin φ_turun = (r − e)/l; peningkatan sudut maksimum di langkah naik: sin φ_naik = (r + e)/l; alasan mengapa offset ringan (sekitar 0,15r–0,30r) menurunkan gaya samping puncak saat tekanan pembakaran sedang tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>φ_turun adalah sudut tekan maksimum pada langkah ekspansi (θ = 90°); φ_naik adalah sudut tekan maksimum pada langkah kembali/kompresi (θ = 270°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi sudut tekan ekstrem pada slider-crank offset: sin φ_turun = (r − e) / l dan sin φ_naik = (r + e) / l. Sebagai pembanding, pada segaris (e = 0) keduanya sama: sin φ_max = r/l.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 0,050 m, l = 0,200 m (n = 4,0), pada kondisi segaris φ_max = 14,48° di kedua langkah. Dengan offset e = 0,015 m: φ_turun = arcsin(0,035/0,200) = 10,08° (turun 30%!), sementara φ_naik = arcsin(0,065/0,200) = 18,97° pada langkah bertekanan rendah. Latihan: hitung φ_turun dan φ_naik untuk e = 0,025 m.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas sudut tekan geometris; besar gaya normal dinding silinder (dalam newton) bergantung pada kurva tekanan gas p(θ) dan gesekan pelumas yang di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis sudut tekan Subbab 7E dan menjadi pertimbangan desain industri di Bab 17. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih tanda offset terbalik sehingga sudut tekan justru membengkak saat tekanan gas berada di puncak langkah ekspansi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengaruh Rasio Batang Hubung (n = l/r) dan Oblikuitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis secara sistematis dampak pemilihan rasio n = l/r terhadap percepatan ujung, galat pengabaian oblikuitas, batas validitas rumus deret pada n &lt; 3, dan trade-off desain.</p>
  <details>
  <summary><h3>A. Definisi Oblikuitas φ dan Hubungannya dengan Parameter λ = r/l = 1/n</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan variasi sudut kemiringan batang hubung φ(θ) terhadap parameter oblikuitas λ. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menafsirkan profil sudut oblikuitas φ(θ) sepanjang satu putaran engkol untuk berbagai nilai λ = 1/n.</p>
  <h4>Poin bahasan</h4><p>Definisi sudut oblikuitas φ; fungsi sin φ = λ·sin θ; nilai puncak φ_max = arcsin λ; konvergensi kurva slider-crank menuju gerak harmonik sederhana (Mekanisme Scotch Yoke) ketika λ → 0 (n → ∞).</p>
  <h4>Definisi &amp; notasi</h4><p>Oblikuitas adalah kemiringan sudut batang hubung terhadap garis sumbu luncur torak; λ = r/l = 1/n adalah parameter tak berdimensi oblikuitas (0 &lt; λ &lt; 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>sin φ(θ) = λ·sin θ = (sin θ)/n. Untuk sudut kecil (λ ≤ 0,25), pendekatan sudut kecil φ ≈ λ·sin θ (dalam radian) memiliki galat kurang dari 1,1%.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 0,25 (n = 4,0) pada θ = 90°: φ_eksak = arcsin(0,25) = 0,25268 rad (14,48°) sedangkan pendekatan φ ≈ 0,25 rad (14,32°). Untuk λ = 0,50 (n = 2,0): φ_eksak = 0,5236 rad (30,00°) vs pendekatan 28,65°. Latihan: bandingkan φ_eksak dan pendekatan radian untuk λ = 0,333.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan φ ≈ λ·sin θ hanya cocok untuk λ ≤ 0,25 (n ≥ 4) dan tidak boleh diterapkan pada mekanisme dengan batang hubung sangat pendek.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rasio dasar Subbab 1E dengan evaluasi ketidakakuratan deret di Subbab 9C–9D. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pendekatan φ ≈ λ·sin θ lalu mengonversi hasilnya langsung sebagai derajat tanpa mengalikan 180/π.</p>
  </details>
  <details>
  <summary><h3>B. Variasi Percepatan di TMA dan TMB terhadap Perubahan Rasio n</h3></summary>
  <p><strong>Catatan:</strong> Tabel parametrik faktor percepatan ujung (1 + 1/n) dan (1 − 1/n) dari n = 1,5 hingga ∞. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan faktor percepatan tak berdimensi di TMA dan TMB serta menentukan rasio asimetri ujung R_a untuk berbagai nilai n.</p>
  <h4>Poin bahasan</h4><p>Kurva percepatan TMA terhadap n yang menaik tajam saat n &lt; 3; penurunan magnitudo percepatan TMB menuju nol saat n → 1⁺; stabilitas relatif pada rentang desain n = 3,5–4,5.</p>
  <h4>Definisi &amp; notasi</h4><p>k_TMA = 1 + 1/n dan k_TMB = 1 − 1/n adalah faktor pengali tak berdimensi terhadap percepatan sentripetal engkol rω² di kedua titik mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>a_TMA = rω²·(1 + 1/n); a_TMB = −rω²·(1 − 1/n); selisih magnitudo: |a_TMA| − |a_TMB| = 2rω²/n.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan nilai (k_TMA, k_TMB, R_a): n = 2,0 → (1,50, 0,50, 3,00); n = 3,0 → (1,33, 0,67, 2,00); n = 4,0 → (1,25, 0,75, 1,67); n = 5,0 → (1,20, 0,80, 1,50); n = ∞ → (1,00, 1,00, 1,00). Latihan: hitung a_TMA dan a_TMB pada r = 0,050 m, ω = 200 rad/s untuk n = 2,5 dan n = 4,5.</p>
  <h4>Batas Cakupan</h4><p>Faktor k_TMA dan k_TMB tepat sama antara rumus eksak dan pendekatan dua harmonik karena seluruh suku harmonik orde lebih tinggi bernilai genap nol/saling meniadakan atau tetap memenuhi jumlah eksak (1 ± 1/n).</p>
  <h4>Keterkaitan</h4><p>Memperluas contoh titik ekstrem Subbab 5E menjadi panduan pemilihan parametrik n. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor percepatan sekunder di TMA bernilai 1/(2n) alih-alih 1/n karena tertukar dengan suku kecepatan sekunder sin(2θ)/(2n).</p>
  </details>
  <details>
  <summary><h3>C. Galat Mengabaikan Oblikuitas (Asumsi Gerak Harmonik Sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Kuantifikasi bahaya merancang mesin torak dengan mengasumsikan n → ∞ (a = rω²·cos θ). Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar galat relatif yang timbul jika oblikuitas diabaikan dalam perhitungan posisi, kecepatan, dan percepatan torak.</p>
  <h4>Poin bahasan</h4><p>Perbandingan gerak harmonik sederhana (SHM: x = r(1 − cos θ), v = rω·sin θ, a = rω²·cos θ) terhadap mekanisme aktual; galat posisi di θ = 90° sebesar r/(2n); galat percepatan di TMA sebesar 1/n (25% pada n = 4, 33% pada n = 3!).</p>
  <h4>Definisi &amp; notasi</h4><p>SHM (Simple Harmonic Motion) adalah model batas slider-crank dengan n → ∞; ε_SHM = |a_eksak − a_SHM| / |a_eksak| × 100% adalah galat relatif pengabaian oblikuitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada θ = 0° (TMA): a_SHM = rω² sedangkan a_eksak = rω²(1 + 1/n). Galat under-estimate relatif di TMA: ε_SHM = (1/n) / (1 + 1/n) = 1 / (n + 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4,0, mengasumsikan SHM meremehkan percepatan TMA sebesar 1/(4 + 1) = 20,0% (melaporkan 4934,80 m/s² padahal aktual 6168,50 m/s²!). Pada n = 3,0, galatnya mencapai 25,0%. Latihan: hitung persen kesalahan posisi di θ = 90° jika oblikuitas diabaikan pada n = 3,0.</p>
  <h4>Batas Cakupan</h4><p>Asumsi SHM hanya sah secara eksak pada mekanisme Scotch Yoke (Subbab 11C) atau pendekatan awal yang secara eksplisit menyatakan batasan r/l ≪ 1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perbandingan SHM di Subbab 3F dengan desain Scotch Yoke pada Subbab 11C–11E. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus gerak harmonik sederhana rω² untuk memprediksi beban inersia puncak pada mesin kompak berbatang hubung pendek.</p>
  </details>
  <details>
  <summary><h3>D. Batas Rumus Pendekatan Deret Binomial untuk Rasio Batang Sangat Pendek (n &lt; 3)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi kegagalan konvergensi pendekatan dua harmonik saat n mendekati 1⁺. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa rumus pendekatan dua harmonik kehilangan keandalan pada rasio batang sangat pendek (n &lt; 3) dan wajib diganti dengan rumus eksak.</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan cepat suku harmonik ke-4 yang berbanding terbalik dengan n³; divergensi nilai percepatan di sekitar θ = 45°–90° ketika n = 1,2–2,0; ketidakakuratan prediksi θ_vmax apabila hanya menggunakan persamaan kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>n_kritis adalah batas bawah rasio batang hubung (secara praktis n ≈ 3,0) di bawah mana pendekatan deret binomial dua harmonik menghasilkan deviasi percepatan &gt; 5% dari rω².</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada θ = 90°, galat percepatan ternormalisasi |a_eksak − a_app| / (rω²) = 1/√(n² − 1) − 1/n. Untuk n = 4: 0,82%; n = 3: 2,02%; n = 2: 7,74%; n = 1,5: 22,74%!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada desain pompa kompak dengan n = 1,5, pendekatan dua harmonik memprediksi percepatan θ = 90° sebesar −0,667·rω², sedangkan nilai eksaknya adalah −0,894·rω² (melenceng 22,74% dari rω²!). Oleh sebab itu, perhitungan eksak atau numerik wajib dipakai. Latihan: hitung galat ternormalisasi di θ = 90° untuk n = 1,8 dan n = 2,5.</p>
  <h4>Batas Cakupan</h4><p>Rumus eksak tetap sah secara matematis hingga n &gt; 1, namun secara fisik konstruksi slider-crank dengan n &lt; 1,5 hampir tidak pernah dipakai karena masalah ruang dan sudut tekan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan peringatan Subbab 3C dan 5D serta memotivasi penulisan algoritma eksak pada Bab 15. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tetap menggunakan rumus a_app = rω²(cos θ + cos(2θ)/n) untuk desain mekanisme mikro atau alat khusus yang memiliki n = 1,5 hingga 2,2.</p>
  </details>
  <details>
  <summary><h3>E. Pertukaran Desain antara Tinggi Mesin, Sudut Tekan, dan Getaran Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Analisis multi-kriteria pemilihan n optimal pada kompresor, motor bakar, dan mesin industri. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun alasan pertukaran rekayasa (engineering trade-off) ketika memilih nilai n tinggi versus n rendah pada suatu perancangan mesin.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi n rendah (mesin kompak, ringan, tinggi rendah, tetapi sudut tekan besar dan percepatan sekunder tinggi); konsekuensi n tinggi (gerak halus mendekati harmonik, sudut tekan landai, tetapi tinggi blok meningkat dan massa batang hubung bertambah).</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off rasio n adalah proses kompromi desain yang menyeimbangkan batas ruang (kemasan), sudut tekan φ_max, rasio amplitudo sekunder 1/n, dan kelangsingan kolom batang hubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator kinerja simultan dari pilihan n: tinggi minimum perakitan H_min ≈ r(n + 1); sudut tekan maksimum φ_max = arcsin(1/n); faktor sekunder a₂_max/a₁_max = 1/n.</p>
  <h4>Contoh &amp; latihan</h4><p>Meningkatkan n dari 3,0 ke 4,5 pada r = 0,050 m menambah jarak O₂ ke TMA sebesar 75 mm (dari 200 mm ke 275 mm, naik 37,5%), namun menurunkan sudut tekan maksimum dari 19,47° ke 12,84° dan menekan getaran sekunder sebesar 33,3%. Latihan: tentukan nilai n yang sesuai untuk kompresor stasioner versus mesin pemotong rumput portabel.</p>
  <h4>Batas Cakupan</h4><p>Analisis tekuk kolom (buckling) batang hubung akibat peningkatan panjang l dan berat massa bolak-balik dibahas di mata kuliah elemen mesin dan dinamika struktur.</p>
  <h4>Keterkaitan</h4><p>Merangkum implikasi Bab 9 ke dalam prosedur sintesis dimensi awal pada Subbab 18A. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai n setinggi mungkin hanya demi meminimalkan percepatan sekunder tanpa memperhitungkan kenaikan massa batang hubung dan risiko tekuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Inversi Pengembalian Cepat (Quick-Return Mechanisms)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip penghematan waktu langkah balik pada mesin perkakas, menurunkan rasio waktu (QRR) untuk mekanisme Crank and Slotted Lever serta Whitworth, dan mengevaluasi batas percepatan serta keselamatan penyetelannya.</p>
  <details>
  <summary><h3>A. Prinsip Penghematan Waktu Langkah Balik pada Mesin Perkakas</h3></summary>
  <p><strong>Catatan:</strong> Alasan produktivitas mesin sekrap, slotter, dan pengumpan otomatis menggunakan QRR &gt; 1. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kuantitatif bagaimana rasio waktu QRR &gt; 1 meningkatkan efisiensi siklus pemotongan tanpa menaikkan kecepatan potong saat pahat menyayat benda kerja.</p>
  <h4>Poin bahasan</h4><p>Pemisahan siklus menjadi langkah kerja (pemotongan lambat, berbeban) dan langkah balik (tanpa beban, cepat); hubungan antara QRR, sudut maju α, dan sudut balik β; pengurangan waktu siklus total pada kecepatan engkol tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>QRR = t_kerja / t_balik = α / β adalah Quick-Return Ratio (tak berdimensi); η_siklus = t_kerja / (t_kerja + t_balik) = α / 360° adalah fraksi waktu produktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan α + β = 360°: β = 360° / (1 + QRR) dan α = 360° · QRR / (1 + QRR). Fraksi waktu potong produktif: η_siklus = QRR / (1 + QRR).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah mesin sekrap memiliki QRR = 1,0 (simetris), hanya 50% waktu siklus yang dipakai memotong. Dengan QRR = 2,0 (α = 240°, β = 120°), waktu potong meningkat menjadi 2/3 = 66,7% dari siklus total sehingga waktu menganggur berkurang signifikan. Latihan: hitung α, β, dan η_siklus untuk QRR = 1,75.</p>
  <h4>Batas Cakupan</h4><p>Peningkatan QRR secara berlebihan memperbesar percepatan dan beban kejut pada langkah balik; penggunaan praktis biasanya berada pada rentang 1,4 ≤ QRR ≤ 2,2.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan pengenalan inversi kedua Subbab 2C menjadi spesifikasi kinerja mesin perkakas. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira QRR = 2,0 menggandakan kecepatan potong pahat, padahal QRR hanya mempercepat langkah balik tanpa beban.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Rasio Waktu (QRR) pada Mekanisme Crank and Slotted Lever</h3></summary>
  <p><strong>Catatan:</strong> Hubungan panjang engkol r, jarak pusat c, dan panjang langkah ram L_s. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut langkah balik β, rasio waktu QRR, dan panjang langkah maksimum ram pada mekanisme crank and slotted lever (r &lt; c).</p>
  <h4>Poin bahasan</h4><p>Kondisi garis singgung saat blok luncur mencapai titik balik ekstrem tuas berayun; segitiga siku-siku dengan hipotenusa c dan sisi r; pengaruh panjang tuas ayun L_tuas terhadap besar langkah ram mesin sekrap.</p>
  <h4>Definisi &amp; notasi</h4><p>c adalah jarak tetap antara pusat engkol dan poros engsel tuas ayun (m); r adalah panjang efektif engkol yang dapat disetel (m, r &lt; c); L_tuas adalah panjang penuh tuas beralur (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>cos(β/2) = r / c; α = 360° − β; QRR = (360° − β) / β. Panjang langkah ram (pendekatan gerak horizontal): L_s = 2 · L_tuas · (r / c).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin sekrap dengan c = 0,300 m, r = 0,120 m, dan L_tuas = 0,600 m: cos(β/2) = 0,400 → β/2 = 66,42° → β = 132,84°, α = 227,16°, dan QRR = 1,710. Langkah ram efektif adalah L_s = 2(0,600)(0,400) = 0,480 m (480 mm). Latihan: hitung ulang QRR dan L_s jika r diperkecil menjadi 0,090 m.</p>
  <h4>Batas Cakupan</h4><p>Rumus L_s = 2·L_tuas·(r/c) berlaku ketika poros ram dihubungkan lewat tautan pendek mendekati lintasan busur rata; penyimpangan sudut batang penghubung ram tidak diperhitungkan.</p>
  <h4>Keterkaitan</h4><p>Merinci inversi kedua Subbab 2C dan menjadi pembanding utama bagi mekanisme Whitworth pada Subbab 10C. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memperbesar panjang tuas L_tuas akan mengubah nilai QRR; kenyataannya QRR hanya ditentukan oleh rasio r/c.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Rasio Waktu (QRR) pada Mekanisme Whitworth</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi r &gt; c yang menghasilkan rotasi penuh kedua poros dengan kecepatan sudut tak seragam. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung sudut β, rasio QRR, serta panjang langkah pada mekanisme kembali cepat Whitworth.</p>
  <h4>Poin bahasan</h4><p>Perbedaan topologi r &gt; c dibanding crank and slotted lever; keberadaan dua engkol berputar penuh 360°; penentuan panjang langkah ram dari dua kali jarak pena penghubung terhadap pusat putar tuas beralur.</p>
  <h4>Definisi &amp; notasi</h4><p>c adalah jarak tetap antara dua sumbu putar pada rangka (m); r adalah jari-jari engkol penggerak (m, r &gt; c); d_p adalah jari-jari pemasangan pena keluaran pada piringan beralur (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>cos(β/2) = c / r; QRR = (360° − β) / β. Panjang langkah ram kira-kira sebesar S_w = 2 · d_p (untuk sambungan lurus horizontal).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mekanisme Whitworth memiliki jarak pusat c = 0,100 m dan engkol r = 0,200 m. Diperoleh cos(β/2) = 0,500 → β/2 = 60° → β = 120°, α = 240°, dan QRR = 240°/120° = 2,000. Jika pena penggerak ram dipasang pada d_p = 0,080 m, langkah ram adalah 160 mm. Latihan: hitung jarak pusat c agar QRR = 1,80 pada r = 0,220 m.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi Whitworth memiliki risiko keausan tinggi pada blok luncur yang harus meluncur sambil berputar penuh 360° sehingga membutuhkan pelumasan bertekanan baik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan inversi kedua dari Subbab 10B. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio c/r pada mekanisme yang memenuhi r &lt; c atau mencampur definisi panjang langkah dengan jarak r.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Lintasan, Kecepatan Potong, dan Akselerasi Langkah Balik</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi karakteristik profil kecepatan di tengah langkah potong versus tengah langkah balik. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kecepatan puncak langkah potong dan langkah balik serta menjelaskan mengapa percepatan langkah balik jauh lebih tinggi.</p>
  <h4>Poin bahasan</h4><p>Kecepatan sudut maksimum tuas ayun pada langkah kerja ω_max_kerja = ω·r/(c + r); kecepatan sudut maksimum langkah balik ω_max_balik = ω·r/(c − r); lonjakan rasio kecepatan balik terhadap maju sebesar (c + r)/(c − r).</p>
  <h4>Definisi &amp; notasi</h4><p>R_v = ω_max_balik / ω_max_kerja adalah rasio kecepatan puncak balik terhadap maju (tak berdimensi); parameter ini jauh lebih besar daripada rasio waktu rata-rata QRR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk crank and slotted lever (r &lt; c): ω_max_kerja = ω·r/(c + r) dan ω_max_balik = ω·r/(c − r), sehingga R_v = (c + r) / (c − r).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk c = 0,300 m dan r = 0,120 m (QRR = 1,710): R_v = (0,300 + 0,120) / (0,300 − 0,120) = 0,420 / 0,180 = 2,333. Artinya kecepatan sudut puncak langkah balik 2,33× lebih besar daripada langkah potong. Latihan: hitung R_v ketika r/c dinaikkan dari 0,4 menjadi 0,6.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kecepatan di atas mengasumsikan kecepatan engkol penggerak konstan dan mengabaikan efek sudut kecil tautan penghubung antara ujung tuas dan ram.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri QRR Subbab 10B dengan analisis batas kejut dan keselamatan pada Subbab 10E. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio kecepatan puncak langkah balik sama dengan QRR; padahal R_v selalu jauh melampaui QRR.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Kinematik dan Keamanan Penyetelan Langkah Pengembalian Cepat</h3></summary>
  <p><strong>Catatan:</strong> Risiko beban kejut Coriolis, penguncian alur, dan batas keselamatan operator saat mengubah panjang engkol r. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi risiko percepatan Coriolis serta prosedur aman saat menyetel panjang langkah pada mekanisme alur pengembalian cepat.</p>
  <h4>Poin bahasan</h4><p>Keberadaan percepatan Coriolis a_c = 2·ω_tuas·v_luncur pada blok luncur di dalam alur; risiko peningkatan tajam QRR dan gaya gesek saat r disetel terlalu dekat dengan c; wajib mematikan daya dan mengunci poros (lockout/tagout) sebelum menyetel r.</p>
  <h4>Definisi &amp; notasi</h4><p>Percepatan Coriolis adalah komponen percepatan tegak lurus sumbu alur yang muncul akibat blok luncur bergerak relatif terhadap tuas yang sedang berotasi (m/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Komponen Coriolis: a_c = 2 · ω_tuas · v_luncur (satuan m/s²). Arahnya ditentukan dengan memutar vektor kecepatan luncur v_luncur sebesar 90° searah dengan arah putar ω_tuas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tuas ayun sedang berputar dengan ω_tuas = 4,0 rad/s berlawanan jarum jam dan blok meluncur keluar sepanjang alur dengan v_luncur = 0,50 m/s, maka a_c = 2(4,0)(0,50) = 4,0 m/s² tegak lurus alur. Latihan: identifikasi arah vektor a_c jika ω_tuas berbalik arah.</p>
  <h4>Batas Cakupan</h4><p>Analisis kekuatan alur tuas, kelelahan dinding beralur, dan pemilihan material perunggu blok luncur menjadi bahasan elemen mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan aspek keselamatan operasional sebelum beralih ke rantai slider-crank ganda pada Bab 11. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komponen percepatan Coriolis dalam analisis dinamika blok luncur karena menganggap geraknya sekadar translasi lurus ditambah rotasi biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Mekanisme Slider-Crank Ganda dan Turunannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas rantai kinematik dua pasangan putar dan dua pasangan prismatik (R-R-P-P) beserta ketiga inversinya: Elliptical Trammel, Scotch Yoke, dan Oldham Coupling.</p>
  <details>
  <summary><h3>A. Struktur Rantai Double Slider-Crank (Dua Pasangan Putar, Dua Prismatik)</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi pasangan R-P-P-R dan pembuktian mobilitas M = 1. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali susunan tautan dan pasangan pada rantai double slider-crank serta memverifikasi derajat kebebasannya dengan rumus Kutzbach-Grübler.</p>
  <h4>Poin bahasan</h4><p>Perbedaan rantai R-R-R-P (tunggal) dengan R-R-P-P (ganda); empat tautan: dua blok luncur (sliders), satu batang penghubung, dan satu rangka beralur silang tegak lurus; bukti mobilitas M = 3(4 − 1) − 2(4) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai double slider-crank adalah rantai tertutup empat tautan dengan dua pasangan putar (R) dan dua pasangan prismatik (P) yang umumnya bersumbu tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji mobilitas planar: N = 4, j₁ = 4 (dua R, dua P), j₂ = 0 → M = 3(3) − 2(4) = 1. Karena pasangan bersifat berulang berpasangan, rantai ini hanya memiliki tiga inversi kinematik unik secara fungsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Kedua blok luncur terpasang di dalam dua alur tegak lurus pada pelat silang dan dihubungkan oleh satu batang kaku berjarak l. Ketika satu blok digeser sepanjang sumbu x, blok kedua bergeser sepanjang sumbu y. Latihan: sebutkan dua alasan mengapa hanya ada 3 inversi unik dibanding 4 pada slider-crank tunggal.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada pasangan prismatik ortogonal (sudut 90°); variasi alur miring hanya disinggung secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Membandingkan keluarga rantai baru dengan topologi R-R-R-P dari Bab 1A. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira pelat beralur silang terdiri dari dua tautan berbeda karena memiliki dua sumbu alur luncur yang saling tegak lurus.</p>
  </details>
  <details>
  <summary><h3>B. Inversi Elliptical Trammel untuk Pembangkitan Lintasan Elips</h3></summary>
  <p><strong>Catatan:</strong> Penetapan pelat beralur silang sebagai rangka tetap untuk menghasilkan kurva elips murni. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara analitis bahwa setiap titik pada batang penghubung di luar kedua pena blok luncur menempuh lintasan elips eksak.</p>
  <h4>Poin bahasan</h4><p>Pelat beralur silang sebagai ground tetap; penentuan koordinat titik pena P(x_P, y_P) berjarak a dari blok B dan b dari blok A; pembuktian persamaan (x_P/a)² + (y_P/b)² = 1; kasus khusus lingkaran saat P tepat di tengah AB (a = b).</p>
  <h4>Definisi &amp; notasi</h4><p>a dan b adalah jarak dari titik gambar P ke masing-masing pena blok luncur di sumbu y dan sumbu x (m), yang menjadi setengah sumbu utama (semi-axis) elips.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika batang membentuk sudut θ terhadap sumbu x: x_P = a·cos θ dan y_P = b·sin θ. Eliminasi θ dengan identitas cos²θ + sin²θ = 1 menghasilkan (x_P/a)² + (y_P/b)² = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah jangka elips (elliptical trammel) diatur dengan jarak pena ke titik gambar a = 0,150 m dan b = 0,100 m. Lintasan yang digambar memiliki sumbu mayor 300 mm dan sumbu minor 200 mm. Latihan: tentukan bentuk lintasan jika pena dipasang tepat di tengah batang (a = b = 0,120 m).</p>
  <h4>Batas Cakupan</h4><p>Keakuratan gambar lintasan nyata bergantung pada kerataan alur silang dan tidak adanya kelonggaran (backlash) pada kedua blok luncur.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana inversi pertama double slider-crank menghasilkan generator kurva geometris murni. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua titik di sepanjang batang hanya dapat bergerak elips di antara kedua blok, padahal ekstensi batang di luar A dan B juga membentuk elips.</p>
  </details>
  <details>
  <summary><h3>C. Inversi Scotch Yoke dan Pembangkitan Gerak Harmonik Sederhana Murni</h3></summary>
  <p><strong>Catatan:</strong> Penetapan salah satu blok luncur sebagai rangka tetap untuk memperoleh SHM eksak. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan posisi, kecepatan, dan percepatan Scotch Yoke serta membuktikan ketiadaan harmonik kedua.</p>
  <h4>Poin bahasan</h4><p>Engkol berputar menggerakkan pena di dalam alur vertikal kuk (yoke); gerak translasi horisontal murni tanpa oblikuitas batang hubung; ketiadaan percepatan sekunder (a₂ = 0); penerapan pada aktuator katup industri dan meja uji getaran sinus murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Scotch Yoke adalah inversi rantai double slider-crank yang menghasilkan proyeksi langsung gerak melingkar seragam ke sumbu lurus (gerak harmonik sederhana murni).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan origin di TMA (θ = 0°): x(θ) = r(1 − cos θ), v(θ) = rω·sin θ, dan a(θ) = rω²·cos θ. Perhatikan a_TMA = +rω² dan a_TMB = −rω² (simetris sempurna).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = 0,050 m dan N = 3000 putaran/menit (ω = 314,159 rad/s), Scotch Yoke menghasilkan percepatan TMA = +4934,80 m/s² dan TMB = −4934,80 m/s² (20% lebih rendah di TMA dibanding slider-crank n = 4 yang mencapai 6168,50 m/s²). Latihan: hitung posisi dan kecepatan di θ = 45°.</p>
  <h4>Batas Cakupan</h4><p>Ketiadaan harmonik kedua dicapai dengan mengorbankan kontak luncur bertekanan tinggi antara pena engkol dan dinding alur kuk yang rentan aus pada kecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi batas ideal (n → ∞) bagi evaluasi oblikuitas di Subbab 9C dan dibandingkan langsung dengan slider-crank di Subbab 11E. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan suku koreksi sekunder cos(2θ)/n ke dalam rumus percepatan Scotch Yoke.</p>
  </details>
  <details>
  <summary><h3>D. Inversi Oldham Coupling untuk Kopling Poros Sejajar Tak-Segaris</h3></summary>
  <p><strong>Catatan:</strong> Penetapan batang penghubung sebagai rangka tetap untuk meneruskan putaran antar dua poros sejajar. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip kerja Oldham coupling serta menghitung kecepatan relatif geser pelat tengahnya terhadap jarak offset e_p kedua poros.</p>
  <h4>Poin bahasan</h4><p>Tiga piringan: dua flensa poros beralur dan satu cakram tengah berlidah silang tegak lurus; transmisi rasio kecepatan sudut konstan 1:1 antara poros masuk dan keluar; lintasan melingkar pusat cakram tengah berdiameter e_p dengan kecepatan putar 2ω.</p>
  <h4>Definisi &amp; notasi</h4><p>e_p adalah jarak offset lateral antara dua sumbu poros sejajar yang dihubungkan (m); kecepatan luncur relatif lidah cakram terhadap flensa bergantung langsung pada e_p dan ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan sudut keluaran ω_out = ω_in = ω (rasio konstan 1:1). Kecepatan luncur maksimum lidah di dalam alur: v_geser_max = e_p · ω. Pusat cakram tengah mengorbit lingkaran berjari-jari e_p / 2 pada frekuensi sudut 2ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua poros sejajar berjarak offset e_p = 0,004 m (4 mm) berputar pada N = 1500 putaran/menit (ω = 157,08 rad/s). Kecepatan geser maksimum pada lidah kopling adalah v_geser_max = 0,004 × 157,08 = 0,628 m/s. Latihan: hitung kecepatan geser maksimum jika offset naik ke 6 mm.</p>
  <h4>Batas Cakupan</h4><p>Oldham coupling hanya mengakomodasi ketaksejajaran lateral sejajar (parallel misalignment), bukan ketaksejajaran sudut besar; pelumasan dan batas panas gesekan membatasi pemakaian pada putaran sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup ketiga inversi rantai double slider-crank sebelum diringkas dalam perbandingan desain di Subbab 11E. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pusat cakram tengah Oldham coupling berputar pada kecepatan sudut ω yang sama dengan kedua poros, padahal kecepatannya adalah 2ω.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Slider-Crank Tunggal versus Scotch Yoke dari Segi Percepatan dan Keausan</h3></summary>
  <p><strong>Catatan:</strong> Panduan pemilihan antara keduanya untuk kompresor, aktuator katup, dan meja uji getaran. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kelebihan dan kekurangan kinematik serta tribologis antara slider-crank tunggal dan Scotch Yoke untuk suatu aplikasi industri.</p>
  <h4>Poin bahasan</h4><p>Profil harmonik: slider-crank memiliki harmonik kedua, Scotch Yoke harmonik murni; keausan sambungan: bantalan putar penuh pada slider-crank vs gesekan garis berulang pada alur Scotch Yoke; dimensi aksial yang lebih ringkas pada Scotch Yoke.</p>
  <h4>Definisi &amp; notasi</h4><p>Tribologi sambungan membedakan kontak bidang bantalan jurnal (pelumasan hidrodinamik) pada slider-crank dari kontak geser bolak-balik bertekanan tinggi pada alur Scotch Yoke.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan percepatan puncak TMA (ω dan r sama): a_TMA_slider / a_TMA_scotch = 1 + 1/n. Untuk n = 4,0, rasio = 1,25 (slider-crank 25% lebih tinggi percepatannya di TMA).</p>
  <h4>Contoh &amp; latihan</h4><p>Meja uji getaran kalibrasi sensor memilih Scotch Yoke agar eksitasi murni pada satu frekuensi f = ω/(2π) tanpa gangguan 2f. Sebaliknya, mesin mobil memilih slider-crank karena bantalan luncur pena engkol mampu bekerja jutaan siklus pada ribuan RPM. Latihan: rekomendasikan mekanisme terbaik untuk aktuator katup pneumatik lambat berruang sempit.</p>
  <h4>Batas Cakupan</h4><p>Analisis kelelahan permukaan (pitting) dan perhitungan ketebalan film oli minimum dibahas pada disiplin tribologi dan elemen mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh Bab 11 kembali ke evaluasi rasio n pada Bab 9. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih Scotch Yoke untuk mesin otomotif kecepatan tinggi hanya karena bentuk kurva percepatannya lebih sederhana tanpa memperhitungkan keausan alur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengenalan Fasa Multi-Silinder (Tinjauan Posisi dan Percepatan)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana penjumlahan kinematik posisi dan percepatan antar-silinder berbeda fasa menghasilkan pembatalan atau penguatan harmonik sebelum masuk ke penyeimbangan massa di Buku 55.</p>
  <details>
  <summary><h3>A. Interval Penyalaan dan Sudut Fasa Engkol pada Konfigurasi 2, 3, dan 4 Silinder</h3></summary>
  <p><strong>Catatan:</strong> Hubungan siklus kerja (2-tak atau 4-tak) terhadap penentuan sudut fasa engkol δ_i. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan sudut fasa engkol θ_i = θ + δ_i untuk konfigurasi mesin segaris 2, 3, dan 4 silinder pada siklus 4-tak (720°).</p>
  <h4>Poin bahasan</h4><p>Interval penyalaan seragam = 720° / z untuk mesin 4-tak dengan z silinder; konfigurasi Inline-4 datar (flat-plane) dengan fasa 0°–180°–180°–0°; konfigurasi Inline-3 dengan jarak fasa 120°.</p>
  <h4>Definisi &amp; notasi</h4><p>z adalah jumlah silinder; δ_i adalah sudut fasa geometris pin engkol ke-i terhadap pin engkol referensi (silinder 1) dalam derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi sudut silinder ke-i: θ_i = θ + δ_i. Untuk interval penyalaan seragam 4-tak: Δθ_fire = 720° / z. Inline-4 urutan 1-3-4-2 memiliki δ = [0°, 180°, 180°, 0°].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin Inline-4 4-tak (Δθ_fire = 180°), saat silinder 1 di TMA (θ = 0°), silinder 4 juga di TMA (δ = 0°), sedangkan silinder 2 dan 3 berada di TMB (δ = 180°). Pada Inline-3, pin engkol terpisah merata δ = [0°, 240°, 120°]. Latihan: tentukan Δθ_fire dan δ untuk mesin Inline-6 4-tak.</p>
  <h4>Batas Cakupan</h4><p>Bab ini hanya meninjau hubungan kinematik fasa engkol; urutan pembakaran untuk keseimbangan aliran gas masuk dan buang (manifold) tidak dianalisis.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi penjumlahan gelombang percepatan pada Subbab 12B dan 12C. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membagi 360° dengan jumlah silinder untuk menentukan interval penyalaan mesin 4-tak padahal satu siklus penuh mesin 4-tak membutuhkan 720°.</p>
  </details>
  <details>
  <summary><h3>B. Superposisi Posisi dan Kecepatan Torak Antar-Silinder (Inline-4 Datar)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi jumlah posisi dan kecepatan seluruh torak saat fasa 0°–180°–180°–0°. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah kinematik perpindahan dan kecepatan keempat torak mesin Inline-4 datar dan mengamati bahwa posisi pusat massa gabungan tidak konstan.</p>
  <h4>Poin bahasan</h4><p>Substitusi θ₁ = θ₄ = θ dan θ₂ = θ₃ = θ + 180° ke rumus posisi pendekatan; pembatalan suku cos θ namun penguatan suku cos(2θ); akibatnya pusat massa sistem torak tetap berosilasi pada frekuensi 2× RPM.</p>
  <h4>Definisi &amp; notasi</h4><p>Σx_i(θ) adalah jumlah perpindahan kinematik seluruh torak (m); Σv_i(θ) adalah jumlah kecepatan linier seluruh torak (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan pendekatan harmonik untuk Inline-4 (δ = [0°, 180°, 180°, 0°]): Σx_i(θ) = 4r + (r/n)·[1 − cos(2θ)] − 2r·[cos θ + cos(θ + 180°)] = 4r + (r/n)[1 − cos(2θ)]. Jumlah kecepatan: Σv_i(θ) = (2rω/n)·sin(2θ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 0° (dua torak di TMA, dua di TMB), Σv = 0 m/s. Pada θ = 45° (r = 0,050 m, n = 4,0, ω = 314,159 rad/s), Σv = 2(15,708/4)·sin(90°) = +7,854 m/s (tidak nol!). Latihan: hitung Σx_i pada θ = 0° dan θ = 90° untuk r = 0,050 m, n = 4,0.</p>
  <h4>Batas Cakupan</h4><p>Asumsi keempat silinder identik secara geometris (r, l, n sama) dan sejajar sempurna; efek offset antar-silinder tidak dihitung.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus posisi Subbab 3C dan kecepatan Subbab 4C pada sistem multi-silinder. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah posisi keempat torak Inline-4 selalu konstan karena dua naik dan dua turun; efek oblikuitas membuat gerak turun lebih cepat dari gerak naik.</p>
  </details>
  <details>
  <summary><h3>C. Pembatalan Harmonik Pertama dan Akumulasi Harmonik Kedua pada Inline-4</h3></summary>
  <p><strong>Catatan:</strong> Alasan mengapa mesin 4-silinder segaris tetap memerlukan poros penyeimbang sekunder pada kapasitas besar. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa jumlah percepatan primer Σa₁ = 0 sedangkan jumlah percepatan sekunder Σa₂ = 4(rω²/n)·cos(2θ) pada Inline-4 datar.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan vektor primer cos(θ) + cos(θ + 180°) = 0; penjumlahan vektor sekunder cos(2θ) + cos(2θ + 360°) = 2·cos(2θ); akumulasi keempat silinder menghasilkan amplitudo percepatan sekunder total sebesar 4× satu silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Σa₁ adalah resultan percepatan harmonik primer (m/s²); Σa₂ adalah resultan percepatan harmonik sekunder (m/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Inline-4 (δ = [0°, 180°, 180°, 0°]): Σa₁ = 2rω²[cos θ + cos(θ + π)] = 0. Σa₂ = 2(rω²/n)[cos(2θ) + cos(2θ + 2π)] = 4(rω²/n)·cos(2θ).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan r = 0,050 m, n = 4,0, ω = 314,159 rad/s (rω² = 4934,80 m/s²): di θ = 0°, Σa₁ = 0 namun Σa₂ = 4(4934,80/4) = +4934,80 m/s² (tepat setara 1× rω² bergetar pada frekuensi 2× RPM = 100 Hz!). Latihan: buktikan bahwa pada Inline-6 dengan fasa 0°–120°–240°–240°–120°–0°, baik Σa₁ maupun Σa₂ sama-sama nol.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian di atas hanya meninjau resultan translasi sumbu silinder (tidak menghitung momen guling/rocking couple akibat jarak aksial antar-silinder yang menjadi ranah Buku 55).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dekomposisi harmonik Subbab 5C ke tinjauan batas Buku 55 pada Subbab 12E. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan mesin Inline-4 seimbang sempurna hanya karena dua torak berada di atas saat dua lainnya di bawah.</p>
  </details>
  <details>
  <summary><h3>D. Tinjauan Geometris Sudut V pada Mesin Konfigurasi V-Twin dan V6</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh sudut bukaan bank silinder γ_V terhadap pergeseran fasa kinematik antar-baris. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pergeseran sudut geometris antar bank silinder γ_V dari sudut fasa pin engkol pada mesin konfigurasi V sederhana.</p>
  <h4>Poin bahasan</h4><p>Definisi sudut bank γ_V (misalnya 60°, 90°); dua batang hubung pada satu pin engkol bersama (shared crankpin); pergeseran fasa efektif posisi TMA sebesar γ_V antar kedua silinder bank kiri dan kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>γ_V adalah sudut antara sumbu silinder bank kiri dan bank kanan pada mesin konfigurasi V (derajat). Mesin datar (boxer) merupakan konfigurasi khusus dengan sudut 180° dan pin terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kedua silinder berbagi satu pin engkol, saat silinder bank kiri berada di sudut relatif θ, maka silinder bank kanan berada di sudut relatif (θ − γ_V).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada V-Twin 90° dengan satu pin engkol bersama, ketika silinder depan mencapai TMA (θ₁ = 0°), silinder belakang berada pada posisi θ₂ = −90° (270°). Latihan: tentukan posisi sudut kedua silinder pada V-Twin 60° saat silinder 1 di TMB (180°).</p>
  <h4>Batas Cakupan</h4><p>Kajian ini dibatasi pada proyeksi fasa kinematik sumbu silinder dan tidak menurunkan persamaan vektor penyeimbangan counterweight pin terpisah (split-pin crank).</p>
  <h4>Keterkaitan</h4><p>Memperluas tinjauan fasa segaris Subbab 12A ke susunan dua dimensi berbentuk V. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung fasa silinder V-Twin sama dengan mesin segaris tanpa memperhitungkan sudut bukaan bank γ_V.</p>
  </details>
  <details>
  <summary><h3>E. Batas Bahasan Fasa Kinematik Menuju Penyeimbangan Massa (Buku 55)</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan tegas antara penjumlahan kinematik (tanpa massa) dan penyeimbangan dinamik (dengan massa). Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan data kinematik apa saja yang diserahkan Buku 49 kepada Buku 55 untuk analisis gaya inersia dan momen guling.</p>
  <h4>Poin bahasan</h4><p>Daftar keluaran kinematik Buku 49: θ_i, x_i, v_i, a_i, Σa₁, Σa₂; daftar variabel baru di Buku 55: massa bolak-balik m_r, massa putar m_rot, jarak antar-silinder z_i, counterweight, dan poros penyeimbang Lanchester.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan lintas buku menetapkan pemisahan antara deskripsi geometri-gerak (Buku 49) dan sintesis keseimbangan gaya-momen berbasis massa (Buku 55).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan jembatan konseptual: gaya guncang (shaking force) dihitung di Buku 55 sebagai F_s = Σ m_i · a_i(θ), dan momen guncang (shaking moment) sebagai M_s = Σ z_i · m_i · a_i(θ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin Inline-4, Buku 49 sudah membuktikan Σa₁ = 0 tetapi Σa₂ ≠ 0; di Buku 55 fakta tersebut digunakan untuk menentukan ukuran bobot sepasang balance shaft yang berputar pada kecepatan 2ω berlawanan arah. Latihan: identifikasi parameter geometri yang harus dipasok ke Buku 55.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada perhitungan bobot penyeimbang, sudut pasang counterweight, atau spesifikasi balance shaft yang dilakukan dalam Buku 49.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menegaskan batas cakupan langsung terhadap Buku 55. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan bahwa jika Σa₁ = 0 maka mesin bebas getaran, melupakan kemungkinan adanya momen guling (couple) atau harmonik kedua yang kuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Diagram Kinematik Satu Putaran dan Pembacaan Kurva</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun prosedur diskritisasi tabel sudut engkol dan menginterpretasikan grafik terpadu posisi, kecepatan, dan percepatan untuk diagnosis perilaku mekanisme.</p>
  <details>
  <summary><h3>A. Penyusunan Tabel Diskritisasi Sudut Engkol (Interval 15° atau 30°)</h3></summary>
  <p><strong>Catatan:</strong> Format tabel rekayasa standar mencakup θ, φ, x, v, a eksak, dan perbandingan pendekatan. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel evaluasi kinematik lengkap pada interval 15° atau 30° sepanjang satu putaran penuh (0°–360°) dengan kolom satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Pilihan resolusi sudut Δθ (30° untuk sketsa manual, 15° atau 1° untuk komputer); kolom wajib: θ (deg), φ (deg), x (mm), v (m/s), a (m/s²), dan ω₃ (rad/s); penggunaan sifat simetri cermin untuk memeriksa kesalahan ketik pada θ &gt; 180°.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel diskritisasi adalah matriks nilai numerik diskrit yang merepresentasikan fungsi kontinu kinematik slider-crank pada satu siklus penuh [0°, 360°].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan simetri segaris untuk verifikasi cepat: x(360° − θ) = x(θ), v(360° − θ) = −v(θ), dan a(360° − θ) = a(θ). Jumlah baris pada Δθ = 30° adalah 13 baris (termasuk titik penutup 360°).</p>
  <h4>Contoh &amp; latihan</h4><p>Cuplikan baris standar (r = 0,050 m, n = 4,0, N = 3000 putaran/menit): θ = 0° (φ = 0°, x = 0,000 mm, v = 0,000 m/s, a = +6168,50 m/s²); θ = 30° (φ = 7,181°, x = 8,267 mm, v = 9,568 m/s, a = +4910,19 m/s²); θ = 60° (φ = 12,504°, x = 29,744 mm, v = 15,345 m/s, a = +1851,10 m/s²). Latihan: lengkapi baris θ = 120°, 150°, dan 180°.</p>
  <h4>Batas Cakupan</h4><p>Interval kasar 30° dapat melewatkan nilai puncak persis v_max yang terletak di sekitar θ = 76,7° pada n = 4; gunakan interpolasi atau interval halus 1° untuk pencarian ekstremum.</p>
  <h4>Keterkaitan</h4><p>Mengumpulkan seluruh rumus Bab 3–5 menjadi satu paket data siap plot pada Subbab 13B. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan tanda negatif pada kecepatan v(θ) saat sudut θ melewati 180°.</p>
  </details>
  <details>
  <summary><h3>B. Kurva Posisi x(θ), Kecepatan v(θ), dan Percepatan a(θ) dalam Satu Grafik Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Penyelarasan sumbu sudut θ vertikal yang sama untuk membaca hubungan turunan antar kurva. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tiga panel grafik bertumpuk (x, v, a) dengan sumbu θ sejajar serta memverifikasi hubungan turunan secara visual.</p>
  <h4>Poin bahasan</h4><p>Penumpukan vertikal tiga sumbu Y dengan satu sumbu X bersama (0°–360°); pencocokan titik nol v(θ) dengan puncak/lembah x(θ); pencocokan titik nol a(θ) dengan puncak/lembah v(θ).</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik kinematik terpadu adalah penyajian sejajar x(θ), v(θ), dan a(θ) yang memperlihatkan hubungan diferensiasi bertingkat secara langsung dalam satu pandangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan konsistensi gradien: kemiringan dx/dθ = v/ω dan dv/dθ = a/ω. Luas daerah di bawah kurva v(θ) dari 0° ke 180° dibagi ω harus sama dengan langkah S.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4,0, tarik garis vertikal pada θ = 76,72°: kurva x(θ) sedang mencapai kemiringan tercuram, kurva v(θ) mencapai puncak +16,193 m/s, dan kurva a(θ) memotong sumbu nol dari positif ke negatif. Latihan: periksa tiga titik nol utama pada θ = 0°, 180°, dan 283,28°.</p>
  <h4>Batas Cakupan</h4><p>Grafik bertumpuk dengan satuan berbeda sebaiknya tidak ditumpuk pada satu sumbu Y tunggal tanpa normalisasi agar pembaca tidak keliru membandingkan skala magnitudo.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data tabel Subbab 13A dengan teknik diagnosis visual Subbab 13C. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggambar grafik percepatan a(θ) memotong sumbu nol di θ = 90° padahal perpotongannya bergeser ke θ_vmax &lt; 90° akibat oblikuitas.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi Puncak Positif/Negatif, Titik Belok, dan Perpotongan Sumbu Nol</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa geometris untuk membaca anomali atau kesalahan perhitungan langsung dari bentuk kurva. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak seluruh fitur kritis (maksimum, minimum, titik belok, dan akar) dari grafik kinematik slider-crank secara cepat.</p>
  <h4>Poin bahasan</h4><p>TMA sebagai puncak percepatan positif dan awal kecepatan positif; TMB sebagai lembah percepatan negatif; titik belok kurva x(θ) tepat di θ_vmax; perilaku melandai kurva percepatan di sekitar TMB saat rasio n mengecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik belok (inflection point) kurva perpindahan adalah posisi sudut di mana kelengkungan berubah tanda (a(θ) = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kurva segaris normal (n ≥ 2): jumlah titik nol v(θ) dalam [0°, 360°) = 2 (di 0° dan 180°); jumlah titik nol a(θ) dalam [0°, 360°) = 2 (di θ_vmax dan 360° − θ_vmax).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah program numerik menghasilkan grafik a(θ) dengan nilai positif di TMB (θ = 180°) pada n = 4,0, segera periksa kemungkinan tanda minus terbalik pada rumus cos θ atau salah konversi radian-derajat. Latihan: identifikasi fitur kritis pada kurva untuk kasus ekstrem n = 1,5.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan visual mendeteksi kesalahan kualitatif besar; untuk verifikasi toleransi presisi tetap diperlukan angka eksak tabel.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembacaan kurva terpadu Subbab 13B ke perbandingan offset Subbab 13D. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cek tanda pada θ = 90° dan 180° sehingga grafik terbalik vertikal tidak disadari.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Visual Kurva Offset versus Segaris pada n yang Sama</h3></summary>
  <p><strong>Catatan:</strong> Overlay kurva e = 0 dan e &gt; 0 untuk menampakkan pergeseran fasa titik mati dan asimetri langkah balik. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan visual utama antara kurva slider-crank offset dan segaris ketika keduanya diplot pada rasio n = l/r yang sama.</p>
  <h4>Poin bahasan</h4><p>Pergeseran horizontal letak puncak dan titik nol pada θ₁ ≠ 0° dan θ₂ ≠ 180°; kenaikan sedikit tinggi puncak kurva x(θ) sebesar ΔS = S_offset − 2r; ketidaksimetrian amplitudo maksimum langkah turun versus langkah naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Overlay kurva adalah penempatan dua grafik pada sumbu θ yang sama untuk mengamati pergeseran fasa dan perubahan magnitudo akibat parameter desain e.</p>
  <h4>Rumus &amp; prosedur</h4><p>Besaran pergeseran puncak pada grafik: Δx_puncak = S_offset − 2r; selisih sudut antara dua perpotongan nol kecepatan v(θ) berubah dari 180° menjadi α = 180° + Δθ dan β = 180° − Δθ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = 0,050 m, l = 0,200 m, saat e dinaikkan dari 0 ke 0,025 m, kurva x(θ) memuncak lebih tinggi 0,845 mm dan titik nol kecepatan bergeser ke −5,74° dan 170,41°. Latihan: sketsa perbandingan kedua kurva kecepatan v(θ) dan tandai area langkah balik yang lebih cepat.</p>
  <h4>Batas Cakupan</h4><p>Tampilan visual perbedaan sudut Δθ untuk offset tipis (&lt; 0,2r) mungkin tampak sangat kecil pada skala penuh 0°–360°; perbesar tampilan (zoom) di sekitar titik mati.</p>
  <h4>Keterkaitan</h4><p>Menyajikan wujud grafis dari persamaan offset Bab 8. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan titik puncak x_max pada mesin offset dengan θ = 180° tanpa menggeser sumbu.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi Kurva untuk Pemeriksaan Awal Keausan Cincin dan Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Kaitan profil kecepatan rendah di titik mati dengan keruntuhan film oli pelumas. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif mengapa zona TMA dan TMB mengalami keausan cincin torak paling parah berdasarkan kurva kecepatan v(θ) dan percepatan a(θ).</p>
  <h4>Poin bahasan</h4><p>Kecepatan v(θ) → 0 di TMA dan TMB melemahkan pembentukan film pelumas hidrodinamik; pembalikan arah gerak memicu tumbukan ringan (piston slap) akibat kelonggaran; zona tengah langkah (v_max) justru memiliki film oli paling stabil namun suhu gesekan puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelumasan batas (boundary lubrication) terjadi ketika v(θ) mendekati nol sehingga ketebalan lapisan oli tipis dan kontak puncak permukaan logam meningkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara kualitatif (teori Stribeck), ketebalan film oli hidrodinamik sebanding dengan akar kecepatan relatif (h_oli ∝ √|v(θ)|); ketika v → 0 di titik mati, h_oli menyusut tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran keausan dinding silinder motor bakar, diameter aus berbentuk lonceng (ridge) umumnya paling besar tepat di dekat posisi cincin kompresi atas saat TMA, lokasi di mana v = 0, a = a_TMA maksimum, dan tekanan gas berada di puncak. Latihan: bandingkan risiko keausan di TMA versus TMB berdasarkan profil kinematik.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menyajikan korelasi kualitatif berbasis kurva kinematik; perhitungan ketebalan film oli Reynolds dan laju keausan Archard merupakan topik tribologi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka relevansi praktis toleransi serta celah mekanis pada Bab 14. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira keausan terbesar selalu terjadi tepat di titik kecepatan maksimum v_max padahal ketahanan film oli paling rapuh justru terjadi di TMA saat v = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Toleransi Manufaktur, Kelonggaran, dan Penyimpangan Kinematik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji dampak ketidaksempurnaan manufaktur nyata (toleransi r dan l, kelonggaran bantalan, dan eksentrisitas tak sengaja) terhadap penyimpangan langkah dan posisi TMA.</p>
  <details>
  <summary><h3>A. Pengaruh Toleransi Panjang Engkol r dan Batang Hubung l terhadap Langkah</h3></summary>
  <p><strong>Catatan:</strong> Analisis batas terburuk (worst-case tolerance stack-up) pada d_TMA, d_TMB, dan S. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rentang deviasi langkah S dan tinggi dek TMA akibat toleransi pemesinan ±Δr pada engkol dan ±Δl pada batang hubung.</p>
  <h4>Poin bahasan</h4><p>Pengaruh Δr terhadap langkah: ΔS = 2·Δr; independensi langkah S terhadap Δl pada slider-crank segaris namun pergeseran posisi absolut TMA sebesar Δl; penumpukan batas terburuk (worst-case stack-up) untuk mencegah benturan kepala silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Δr dan Δl adalah toleransi dimensi linier (±mm) antara pusat bantalan utama-pena engkol serta jarak pusat ujung besar-ujung kecil batang hubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada slider-crank segaris: S_min = 2(r − Δr) dan S_max = 2(r + Δr). Deviasi tinggi TMA maksimum (worst-case): Δd_TMA = Δr + Δl.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika r = 50,00 ± 0,05 mm dan l = 200,00 ± 0,10 mm, maka langkah S bervariasi dalam rentang 99,90 hingga 100,10 mm (±0,10 mm), sedangkan posisi puncak TMA dapat bergeser naik hingga +0,15 mm. Latihan: tentukan tinggi ruang bebas minimum jika margin aman deformasi termal adalah 0,40 mm.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memakai penumpukan toleransi worst-case deterministik; analisis statistik RSS (Root Sum of Squares) untuk produksi massal dibahas pada mata kuliah metrologi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan syarat ruang bebas Subbab 7B dengan memasukkan ketidaksempurnaan pemesinan nyata. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan toleransi batang hubung Δl saat menghitung ruang bebas TMA hanya karena Δl tidak mengubah panjang langkah total S.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Kelonggaran (Clearance) Pena Torak dan Bantalan Besar terhadap Posisi</h3></summary>
  <p><strong>Catatan:</strong> Model permainan radial (radial play) sebagai sumber hilang gerak (lost motion) dan tumbukan. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi besar hilang gerak aksial maksimum (backlash) akibat kelonggaran radial pada bantalan utama, pena engkol, dan pena torak.</p>
  <h4>Poin bahasan</h4><p>Jumlah celah radial pada tiga pasangan putar R₁₂, R₂₃, R₃₄; pergeseran posisi TMA/TMB saat arah beban membalik; pemicu lonjakan suara ketukan dan percepatan kejut sesaat.</p>
  <h4>Definisi &amp; notasi</h4><p>c_r = (D_lubang − d_poros)/2 adalah kelonggaran radial satu bantalan putar (mm). Lost motion total adalah jumlah pergeseran bebas maksimum sejajar sumbu silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas atas pergeseran posisi bebas aksial di titik mati (worst-case sejajar): Δx_play ≈ c_{r12} + c_{r23} + c_{r34} (dalam mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sebuah kompresor dengan kelonggaran radial bantalan utama 0,03 mm, bantalan besar 0,04 mm, dan pena torak 0,02 mm, total hilang gerak aksial maksimum di titik mati mencapai 0,09 mm. Pada 3000 RPM, penutupan celah ini memicu tumbukan akustik setiap pergantian arah. Latihan: hitung pengaruh kenaikan c_{r23} menjadi 0,10 mm akibat keausan.</p>
  <h4>Batas Cakupan</h4><p>Kelonggaran radial tertentu wajib ada untuk ruang aliran oli pelumas dan ekspansi termal; tujuannya bukan menolkan celah melainkan menjaga dalam spesifikasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber penyimpangan terhadap model kinematik ideal tanpa celah (Subbab 1A) dan melengkapi diagnosis keausan Subbab 13E. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai kelonggaran diametral (bukan radial) tanpa dibagi dua saat menghitung pergeseran satu arah di titik mati.</p>
  </details>
  <details>
  <summary><h3>C. Eksentrisitas Tidak Disengaja akibat Cacat Pemesinan Sumbu Silinder</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pergeseran blok silinder kecil menciptakan perilaku offset e yang tidak diinginkan. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah cacat offset pemesinan sumbu silinder δ_e menghasilkan perubahan langkah dan sudut tekan yang signifikan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara offset desain (desaxe) dan eksentrisitas tak sengaja (bore offset error); sensitivitas kecil perubahan langkah S namun pergeseran besar sudut tekan apabila l pendek; tanda ketidaksimetrian keausan dinding kiri versus kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>δ_e adalah deviasi tegak lurus antara sumbu hasil bor silinder dan garis sumbu poros engkol akibat toleransi jig/fixture pemesinan (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran sudut tekan maksimum pada sumbu cacat: Δφ_max ≈ arcsin((r + δ_e)/l) − arcsin(r/l). Perubahan langkah: ΔS = √((l + r)² − δ_e²) − √((l − r)² − δ_e²) − 2r.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika r = 50 mm, l = 200 mm, dan terdapat cacat offset δ_e = 0,50 mm, langkah hanya bertambah 0,0003 mm (dapat diabaikan), tetapi sudut tekan pada satu sisi bertambah 0,15°. Cacat kemiringan sumbu (angularity) jauh lebih merusak daripada pergeseran sejajar tipis. Latihan: hitung ΔS dan Δφ_max jika δ_e = 2,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Analisis ini menganggap sumbu silinder tetap sejajar tegak lurus poros engkol; cacat kemiringan silinder (taper/skew) memerlukan analisis spasial tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus offset Bab 8 untuk pengendalian mutu pemesinan blok silinder. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deviasi bor silinder sebesar beberapa desimal milimeter pasti mengubah rasio kompresi secara drastis.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sensitivitas Sederhana terhadap Perubahan Geometri Δr, Δl, dan Δe</h3></summary>
  <p><strong>Catatan:</strong> Turunan parsial orde pertama untuk memeringkat parameter paling sensitif terhadap kesalahan dimensi. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien sensitivitas linier ∂a_TMA/∂r dan ∂a_TMA/∂l untuk menentukan parameter mana yang menuntut toleransi paling ketat.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas linier langkah S terhadap r (∂S/∂r = 2); sensitivitas percepatan TMA terhadap perubahan panjang r versus perubahan l; mengapa toleransi panjang engkol r selalu lebih kritis daripada panjang batang hubung l.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien sensitivitas S_p = ∂f/∂p mengukur laju perubahan keluaran kinematik f terhadap variasi kecil parameter desain p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari a_TMA = rω²(1 + r/l): ∂a_TMA/∂r = ω²(1 + 2r/l) = ω²(1 + 2/n) dan ∂a_TMA/∂l = −ω²(r/l)² = −ω²/n². Perbandingan sensitivitas absolut: |S_r/S_l| = n² + 2n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4,0, rasio sensitivitas |S_r / S_l| = 16 + 8 = 24. Artinya kesalahan 0,1 mm pada jari-jari engkol r memberi dampak 24× lebih besar terhadap percepatan TMA dibanding kesalahan 0,1 mm pada panjang batang hubung l. Latihan: hitung rasio sensitivitas tersebut untuk n = 3,0.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan diferensial orde pertama hanya akurat untuk perturbasi sangat kecil (Δr/r &lt; 0,02 dan Δl/l &lt; 0,02).</p>
  <h4>Keterkaitan</h4><p>Memadukan evaluasi dimensi Subbab 14A dengan prioritas penetapan toleransi metrologi pada Subbab 14E. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memberikan batas toleransi sama longgar pada jari-jari engkol r seperti pada panjang batang hubung l.</p>
  </details>
  <details>
  <summary><h3>E. Batas Penerimaan Geometris dan Kesiapan Inspeksi Metrologi Dasar</h3></summary>
  <p><strong>Catatan:</strong> Prosedur inspeksi bengkel sederhana memakai dial indicator untuk memverifikasi TMA dan langkah aktual. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang langkah pengukuran bengkel untuk memverifikasi langkah aktual S, mencari TMA sejati, dan memeriksa kelurusan gerak torak.</p>
  <h4>Poin bahasan</h4><p>Metode positif stop (busur derajat) untuk menemukan TMA sejati secara akurat di atas ketidakpekaan kurva datar x(θ); penggunaan dial gauge pada puncak torak untuk membaca S; pencatatan perbedaan nilai desain vs nilai ukur sebagai laporan inspeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>TMA sejati (true TDC) adalah sudut engkol tepat di tengah dua bacaan sudut simetris yang dihentikan pada posisi torak identik sebelum dan sesudah melewati titik puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika penghentian searah jarum jam terbaca θ_a dan berlawanan jarum jam terbaca θ_b (pada tinggi blok penahan yang sama): θ_TMA = (θ_a + θ_b) / 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mencari TMA dengan piston stop, poros berhenti pada bacaan busur 12,0° sebelum TMA dan 11,6° sesudah TMA (simetri −12,0° dan +11,6°). Koreksi titik nol busur adalah 0,2° ke arah bacaan lebih besar sehingga titik TMA sejati teridentifikasi jauh lebih presisi daripada membaca dial gauge di puncak datar. Latihan: hitung selisih posisi Δx antara θ = 0° dan θ = 1° untuk r = 50 mm, n = 4.</p>
  <h4>Batas Cakupan</h4><p>Metode piston stop hanya dilakukan saat pemutaran poros secara manual tanpa tekanan gas dan tanpa menyalakan motor.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dengan tautan langsung antara teori toleransi dan validasi perakitan nyata. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menentukan posisi TMA hanya dengan melihat jarum dial gauge berhenti bergerak, padahal sekitar ±1° di dekat puncak perpindahan torak hampir tidak berubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Komputasi Numerik dan Verifikasi Mandiri Slider-Crank</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun kerangka algoritma untuk menghitung kinematika eksak maupun offset secara otomatis, memverifikasi turunan dengan beda hingga, dan menguji keandalan kode pada kasus tepi.</p>
  <details>
  <summary><h3>A. Formulasi Algoritma Loop Tertutup untuk Evaluasi Sudut φ, x, v, dan a</h3></summary>
  <p><strong>Catatan:</strong> Alur komputasi modular terstruktur yang menerima (r, l, e, N_rpm, θ_deg) dalam satuan SI. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis pseudocode atau fungsi Python modular yang mengevaluasi φ, x, v, a, ω₃, dan α₃ secara eksak tanpa membedakan kasus segaris dan offset.</p>
  <h4>Poin bahasan</h4><p>Validasi masukan (cek l &gt; r + |e| dan konversi N_rpm ke ω serta θ_deg ke radian); perhitungan berurutan φ → ω₃ → x → v → a; pemisahan fungsi eksak dan fungsi pendekatan; format keluaran terstruktur (dict atau CSV).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kinematik deterministik adalah rutinitas perangkat lunak yang memetakan vektor parameter geometri (r, l, e, ω, θ) ke vektor keadaan gerak (φ, x, v, a, ω₃, α₃).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan eksekusi wajib: (1) θ = rad(θ_deg); (2) ω = 2π·N_rpm/60; (3) assert l &gt; r + |e|; (4) φ = arcsin((r·sin θ − e)/l); (5) hitung x, v, a, ω₃ dengan persamaan tertutup Bab 3–5 atau Bab 8.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan masukan r = 0,050, l = 0,200, e = 0,0, N_rpm = 3000, dan θ_deg = 45, fungsi mengembalikan φ = 10,182°, x = 17,794 mm, v = 13,102 m/s, a = 3509,65 m/s², dan ω₃ = −56,42 rad/s. Latihan: tambahkan blok penanganan galat jika pengguna memasukkan l = 0,040 m pada r = 0,050 m.</p>
  <h4>Batas Cakupan</h4><p>Algoritma mengasumsikan kecepatan sudut engkol konstan (α₂ = 0) dan aritmetika titik mengambang ganda (IEEE 754 float64); belum mencakup integrasi persamaan gerak dinamika.</p>
  <h4>Keterkaitan</h4><p>Mengotomatiskan seluruh persamaan Bab 3, 4, 5, dan 8 serta menjadi alat ukur Subbab 15B–15E. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi sudut engkol ke radian sebelum memanggil fungsi trigonometri pustaka standar (math.sin, math.cos) sehingga hasil menjadi acak.</p>
  </details>
  <details>
  <summary><h3>B. Diskritisasi Sudut dan Analisis Konvergensi Turunan Numerik (Beda Hingga)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi rumus analitis v(θ) dan a(θ) menggunakan metode beda hingga pusat. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bebasnya bug aljabar pada rumus v dan a dengan membandingkannya terhadap turunan numerik beda hingga pusat (central difference).</p>
  <h4>Poin bahasan</h4><p>Rumus beda hingga pusat orde dua untuk turunan pertama dan kedua; pemilihan langkah ε optimal (misalnya 10⁻⁵ hingga 10⁻⁶ rad) agar galat pemotongan dan pembulatan seimbang; kriteria lulus verifikasi otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Beda hingga pusat (central difference) adalah hampiran turunan menggunakan dua titik simetris θ ± ε di sekitar titik evaluasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>v_num(θ) = ω · [x(θ + ε) − x(θ − ε)] / (2ε); a_num(θ) = ω · [v(θ + ε) − v(θ − ε)] / (2ε). Kriteria audit otomatis: |a_eksak − a_num| / (rω²) &lt; 10⁻⁶.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 60°, r = 0,050 m, n = 4,0, ω = 314,159 rad/s dengan ε = 10⁻⁶ rad: a_eksak = 1851,10 m/s² dan a_num = 1851,10 m/s² (selisih &lt; 10⁻⁴ m/s²), membuktikan turunan analitis bebas kesalahan tanda. Latihan: uji langkah ε = 10⁻¹ rad dan 10⁻¹² rad untuk melihat galat pemotongan versus round-off.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan ε yang terlalu kecil (&lt; 10⁻¹⁰ rad pada float64) memicu pembatalan katastrofik (catastrophic cancellation) sehingga menurunkan ketelitian.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode verifikasi mandiri untuk kode Subbab 15A. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan langkah ε terlalu besar (seperti 5°) pada beda hingga sehingga menyimpulkan rumus analitis salah padahal galatnya berasal dari aproksimasi numerik kasar.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Otomatis Rumus Eksak vs Pendekatan Deret pada Rentang n = 2–6</h3></summary>
  <p><strong>Catatan:</strong> Pembuatan sapuan parametrik otomatis untuk memetakan galat maksimum v dan a terhadap rasio n. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan sapuan parametrik (parameter sweep) untuk menentukan nilai n minimum yang memenuhi ambang toleransi galat tertentu.</p>
  <h4>Poin bahasan</h4><p>Loop ganda atas daftar n ∈ [2,0, 2,5, 3,0, 3,5, 4,0, 5,0, 6,0] dan sudut θ ∈ [0°, 359°]; ekstraksi nilai galat maksimum global max|a_eksak − a_app| / (rω²); visualisasi kurva peluruhan galat terhadap n.</p>
  <h4>Definisi &amp; notasi</h4><p>Sapuan parametrik adalah eksekusi berulang model matematis untuk memetakan perilaku galat atau kinerja di seluruh ruang desain parameter masukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metrik galat maksimum per nilai n: E_max(n) = max_{θ ∈ [0, 2π)} (|a_eksak(θ, n) − a_app(θ, n)| / (rω²)) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari evaluasi pada θ = 90°, galat ternormalisasi percepatan turun dari 7,74% (n = 2,0) menjadi 2,02% (n = 3,0), 0,82% (n = 4,0), dan 0,41% (n = 5,0). Bila syarat desain menetapkan E_max ≤ 1,0%, maka n harus minimal ≥ 3,8. Latihan: perluas skrip untuk mencatat juga sudut θ tempat galat maksimum terjadi.</p>
  <h4>Batas Cakupan</h4><p>Sapuan ini mengevaluasi konfigurasi segaris ideal (e = 0); variasi offset e memerlukan dimensi loop ketiga.</p>
  <h4>Keterkaitan</h4><p>Mengeneralisasi analisis manual Bab 9 ke dalam kerangka komputasi terotomasi. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi galat hanya di titik θ = 0° atau 180° (yang selalu bernilai 0%) sehingga salah menyimpulkan rumus pendekatan tepat untuk semua n.</p>
  </details>
  <details>
  <summary><h3>D. Penyusunan Grafik Diagnosa Galat Relatif dalam Persen</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan normalisasi penyebut (rω² vs nilai lokal) agar grafik galat tidak meledak di dekat nol. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang grafik diagnosa galat yang informatif sepanjang 0°–360° tanpa distorsi pembagian dengan nol di dekat TMA, TMB, atau θ_vmax.</p>
  <h4>Poin bahasan</h4><p>Bahaya galat relatif lokal |Δa / a| di dekat akar a(θ) = 0; keunggulan galat ternormalisasi terhadap skala puncak rω²; peletakan garis ambang terima horizontal (misalnya ±1% atau ±2%).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat ternormalisasi adalah selisih absolut yang dibagi konstanta skala karakteristik mekanisme (S untuk posisi, rω untuk kecepatan, rω² untuk percepatan).</p>
  <h4>Rumus &amp; prosedur</h4><p>e_x(θ) = (x_eksak − x_app) / (2r) × 100%; e_v(θ) = (v_eksak − v_app) / (rω) × 100%; e_a(θ) = (a_eksak − a_app) / (rω²) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Di θ = 75° (n = 4,0), nilai lokal a_eksak = +181,49 m/s² sedangkan selisihnya −27,31 m/s². Secara lokal terlihat seperti galat 15,0%, tetapi bila dinormalisasi terhadap skala rω² = 4934,80 m/s², galatnya hanya 0,55%. Latihan: plot grafik e_a(θ) untuk n = 2,5 dan 4,0.</p>
  <h4>Batas Cakupan</h4><p>Grafik diagnosa galat harus selalu mencantumkan definisi penyebut di label sumbu Y agar tidak menimbulkan salah tafsir pembaca.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip validasi silang Subbab 6F dan evaluasi sapuan Subbab 15C. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung |a_eksak − a_app| / |a_eksak| lalu kebingungan karena muncul galat ribuan persen atau ZeroDivisionError di sekitar θ_vmax.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Kasus Tepi (n → 1⁺ dan e mendekati l − r) untuk Keandalan Kode</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan error akar negatif (NaN/ValueError) dan pembagian nol pada masukan ekstrem. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun suite uji unit (unit test) yang mencakup kasus batas n mendekati 1⁺, e mendekati l − r, dan input tidak sah agar skrip kinematik tangguh.</p>
  <h4>Poin bahasan</h4><p>Kasus uji batas perakitan l = r + |e| (singularitas sudut φ = ±90°); uji batas domain arcsin([−1, 1]) menggunakan penjepitan (clamping) numerik tipis untuk menahan derau float 1,0000000000000002; uji simetri cermin otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus tepi (edge case) adalah kombinasi parameter masukan di perbatasan domain matematis yang berpotensi memicu pembagian nol, akar bilangan negatif, atau luapan numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penjaga domain numerik: u = (r·sin θ − e) / l; pastikan |u| &lt; 1 − δ_tol (misalnya δ_tol = 10⁻⁹) sebelum mengevaluasi √(1 − u²) dan arcsin(u).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 1,001 dan θ = 90°, nilai sin φ = 0,999001 masih sah, sehingga cos φ = 0,04469 dan percepatan eksak di θ = 90° melonjak drastis menjadi −22,38·rω². Bila n = 0,99, fungsi harus melempar pesan galat ValueError yang jelas. Latihan: tulis tiga assertion unit test untuk kasus n = 4,0, e = 0, dan n = 0,95.</p>
  <h4>Batas Cakupan</h4><p>Keandalan kode hanya menjamin ketiadaan crash numerik di rentang input valid, bukan memvalidasi kelayakan fisik/kekuatan struktur mekanisme ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan membekali alat hitung tepercaya bagi studi kasus Bab 16 dan 17. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kode gagal diam-diam dengan menghasilkan nilai NaN pada beberapa sudut saja ketika mekanisme tidak memenuhi syarat perakitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Kompresor Torak Satu Silinder</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh persamaan Buku 49 ke dalam evaluasi kinematik lengkap satu unit kompresor udara torak satu silinder dari spesifikasi hingga batas keselamatan.</p>
  <details>
  <summary><h3>A. Spesifikasi Geometris, Putaran Operasi, dan Asumsi Kinematik Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Penetapan parameter acuan: D = 90 mm, r = 60 mm, l = 240 mm, e = 0, N = 1200 putaran/menit. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan model kinematik terukur dari lembar data spesifikasi kompresor beserta daftar asumsi penyederhanaan yang relevan.</p>
  <h4>Poin bahasan</h4><p>Parameter tetap: diameter silinder D = 0,090 m, jari-jari engkol r = 0,060 m (S = 0,120 m), panjang batang hubung l = 0,240 m (n = 4,0), konfigurasi segaris (e = 0), putaran nominal N = 1200 putaran/menit (ω = 125,664 rad/s); asumsi benda kaku, kecepatan sudut konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar spesifikasi kinematik adalah himpunan parameter minimum (D, r, l, e, N_rpm) yang diperlukan untuk menurunkan seluruh besaran gerak dan volume langkah kompresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan kelayakan awal: n = l/r = 240/60 = 4,0 &gt; 1 (lulus putar penuh); ω = 2π(1200)/60 = 40π ≈ 125,6637 rad/s; skala kecepatan rω = 7,5398 m/s; skala percepatan rω² = 947,48 m/s².</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan putaran kompresor stasioner 1200 putaran/menit terhadap motor listrik 4-kutub (≈1450 RPM) yang diturunkan lewat puli-sabuk rasio 1,21:1 untuk mencapai 1200 RPM poros. Latihan: hitung ulang rω dan rω² jika kompresor dioperasikan langsung pada 1500 RPM.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ini tidak membahas siklus tekanan-volume (indikator P-V), katup buluh, intercooler, maupun daya motor penggerak dalam kW.</p>
  <h4>Keterkaitan</h4><p>Menarik bersama standar satuan Subbab 1F dan parameter geometri Subbab 1E. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai putaran motor listrik langsung tanpa memperhitungkan rasio reduksi sabuk penggerak pada poros kompresor.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Profil Posisi, Kecepatan Maksimum, dan Percepatan di TMA/TMB</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi titik-titik kunci siklus kompresor menggunakan persamaan eksak. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi, kecepatan maksimum, dan percepatan titik mati pada kompresor acuan menggunakan persamaan eksak.</p>
  <h4>Poin bahasan</h4><p>Posisi di θ = 0° (0 mm), 90° (67,621 mm), dan 180° (120,000 mm); kecepatan rata-rata torak 4,800 m/s dan puncak di θ ≈ 76,72° sebesar 7,773 m/s; percepatan TMA (+1184,35 m/s²) versus TMB (−710,61 m/s²).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik kinerja kinematik kompresor mencakup (x(90°), v_mean, v_max, a_TMA, a_TMB) yang menjadi masukan pemeriksaan keandalan mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>a_TMA = rω²(1 + 1/n) = 947,48 × 1,25 = +1184,35 m/s²; a_TMB = −rω²(1 − 1/n) = −947,48 × 0,75 = −710,61 m/s²; v_mean = 2·S·(N/60) = 2(0,120)(20) = 4,800 m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 90°, torak telah menempuh x = 67,621 mm (56,35% langkah), melaju dengan kecepatan v = 7,540 m/s, dan sedang mengalami perlambatan a = −244,64 m/s². Latihan: hitung percepatan pada θ = 45° dan θ = 135° menggunakan rumus eksak.</p>
  <h4>Batas Cakupan</h4><p>Percepatan yang dihitung berasal dari kinematika murni; fluktuasi kecepatan sudut akibat beban kompresi gas selama langkah tekan diabaikan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus Bab 3, 4, dan 5 secara terpadu pada satu objek mesin nyata. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai v_mean = 4,800 m/s untuk menggantikan kecepatan sesaat saat menghitung aliran sesaat ke katup tekan di tengah langkah.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan Rasio Batang Hubung dan Sudut Tekan Maksimum terhadap Dinding Silinder</h3></summary>
  <p><strong>Catatan:</strong> Audit batas kemiringan batang hubung φ_max dan perbandingannya dengan desain kompresor industri. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah rasio n = 4,0 dan sudut tekan maksimum φ_max memenuhi standar keawetan dinding silinder kompresor stasioner.</p>
  <h4>Poin bahasan</h4><p>Nilai φ_max = arcsin(1/4) = 14,48° (di bawah ambang praktik 18°–20° untuk kompresor); analisis sensitivitas jika pabrikan berniat memendekkan tinggi blok dengan n = 3,0 (φ_max naik ke 19,47°); opsi offset ringan untuk meringankan langkah kompresi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut tekan maksimum φ_max adalah kemiringan terbesar sumbu batang hubung terhadap sumbu silinder (terjadi di θ = 90° dan 270° pada konfigurasi segaris).</p>
  <h4>Rumus &amp; prosedur</h4><p>φ_max = arcsin(1/n). Pengali komponen gaya samping geometris: tan(φ_max) = 1 / √(n² − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4,0: φ_max = 14,48° dan tan(φ_max) = 0,2582 (gaya samping ≈ 25,8% dari gaya aksial batang hubung). Jika diperpendek ke n = 3,0: tan(19,47°) = 0,3536 (naik 36,9%!). Latihan: hitung berapa nilai n minimum agar tan(φ_max) ≤ 0,22.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi sudut tekan ini tidak menggantikan perhitungan gaya normal maksimum dalam newton yang terjadi saat tekanan udara mencapai puncak dekat TMA.</p>
  <h4>Keterkaitan</h4><p>Menguji kriteria keselamatan sudut tekan Subbab 7E dan trade-off Subbab 9E. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan atau menurunkan n hanya berdasarkan target tinggi rangka tanpa memeriksa lonjakan faktor tan(φ_max) yang mempercepat keausan silinder.</p>
  </details>
  <details>
  <summary><h3>D. Implikasi Volume Langkah Teoritis dari Geometri Engkol dan Diameter Torak</h3></summary>
  <p><strong>Catatan:</strong> Kaitan langsung parameter r dan D dengan laju aliran volumetrik teoritis (FAD ideal). Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung volume langkah V_d dan laju alir volumetrik teoritis Q_th kompresor satu silinder kerja tunggal dari dimensi r, D, dan putaran N.</p>
  <h4>Poin bahasan</h4><p>Rumus volume langkah V_d = (π/4)D²(2r); konversi satuan cm³ ke liter (1 L = 1000 cm³) dan m³/menit; perbedaan laju alir teoritis (displacement) terhadap udara bebas aktual (Free Air Delivery / FAD) akibat efisiensi volumetrik.</p>
  <h4>Definisi &amp; notasi</h4><p>V_d adalah volume yang disapu torak dalam satu langkah (cm³ atau m³); Q_th adalah laju alir perpindahan geometris teoritis (m³/menit atau L/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_d = (π/4) · D² · S = (π/2) · D² · r. Untuk kompresor kerja tunggal (1 langkah tekan per putaran): Q_th = V_d · N_rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 0,090 m dan S = 0,120 m: V_d = (π/4)(0,090)²(0,120) = 7,6341 × 10⁻⁴ m³ (763,41 cm³). Pada N = 1200 putaran/menit: Q_th = 0,76341 L × 1200 = 916,09 L/menit (0,916 m³/menit). Latihan: hitung Q_th jika N diturunkan ke 900 putaran/menit.</p>
  <h4>Batas Cakupan</h4><p>Nilai Q_th merupakan batas atas geometris murni; kapasitas kirim nyata selalu lebih kecil karena rugi ruang bebas, kebocoran cincin, dan pemanasan udara masuk.</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus langkah Subbab 7B menjadi parameter kapasitas katalog industri. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan V_d dengan 2·N pada kompresor kerja tunggal, lupa bahwa satu putaran penuh hanya menghasilkan satu kali langkah tekan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Keselamatan Operasi dan Batas Kecepatan Rata-Rata Torak</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan ambang aman kecepatan rata-rata torak (v_mean) dan bahaya putaran berlebih (overspeed). Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan v_mean kompresor terhadap batas praktik industri serta merumuskan batas putaran aman (overspeed limit) dari sudut pandang kinematik.</p>
  <h4>Poin bahasan</h4><p>Patokan empiris v_mean kompresor industri stasioner (umumnya 3–6 m/s untuk umur panjang katup dan cincin); lonjakan percepatan inersia kuadratik saat terjadi overspeed; kebutuhan pelindung puli-sabuk dan katup pelepas tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kecepatan rata-rata torak aman adalah ambang desain v_mean yang menjaga gesekan, temperatur cincin, dan laju keausan tetap berada dalam spesifikasi servis kompresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari v_mean = 2·S·N_rpm / 60, putaran maksimum izin berdasarkan ambang v_mean_izin adalah: N_max = (60 · v_mean_izin) / (2 · S) = 30 · v_mean_izin / S.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor acuan memiliki v_mean = 4,800 m/s, berada nyaman di dalam rentang kerja kontinu 3–6 m/s. Jika ditetapkan batas v_mean_izin = 6,0 m/s, maka batas putaran maksimumnya adalah N_max = 30(6,0)/0,120 = 1500 putaran/menit. Melebihi angka itu pada 1800 RPM menaikkan percepatan TMA sebesar (1800/1200)² = 2,25 kali lipat. Latihan: hitung batas N_max untuk kompresor langkah S = 0,150 m dengan v_mean_izin = 5,5 m/s.</p>
  <h4>Batas Cakupan</h4><p>Batas 3–6 m/s merupakan patokan umum kompresor udara torak berpelumas oli; kompresor bebas oli (oil-free) atau bertekanan tinggi memiliki batas berbeda sesuai rekomendasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 16 dengan kriteria keselamatan operasional yang dapat diverifikasi. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan ukuran puli penggerak untuk mengejar debit udara lebih besar tanpa memeriksa kenaikan v_mean dan lonjakan percepatan inersia kuadratik di TMA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Mesin Cetak Datar dan Mekanisme Penggerak Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis kebutuhan gerak bolak-balik meja mesin cetak datar (flatbed printing press), memilih konfigurasi mekanisme terbaik, dan memeriksa profil kecepatan zona kerja kritis.</p>
  <details>
  <summary><h3>A. Persyaratan Gerak Bolak-Balik Presisi pada Meja Mesin Cetak Datar</h3></summary>
  <p><strong>Catatan:</strong> Spesifikasi langkah kerja, sinkronisasi dengan silinder tekan, dan kebutuhan kembali cepat. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kebutuhan operasional mesin cetak datar menjadi spesifikasi kinematik (langkah S, rasio QRR, dan keseragaman kecepatan di zona cetak).</p>
  <h4>Poin bahasan</h4><p>Meja pelat cetak bergerak lurus bolak-balik di bawah silinder penekan; kecepatan meja harus selaras dengan kecepatan keliling silinder selama proses pencetakan; langkah balik tanpa pencetakan harus berlangsung lebih cepat untuk produktivitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona cetak aktif adalah segmen lintasan langkah maju (biasanya di sekitar tengah langkah) di mana variasi kecepatan linier meja harus ditekan seminimal mungkin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi ketidakseragaman kecepatan (speed ripple) di zona cetak: δ_v = (v_max_zona − v_min_zona) / v_rata_zona × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah meja cetak memiliki langkah total S = 0,600 m dengan zona cetak sepanjang 0,400 m di bagian tengah (x = 0,100 m hingga 0,500 m). Agar tinta tidak bergeser/kabur, diinginkan kecepatan meja mendekati konstan sepanjang zona tengah tersebut. Latihan: tentukan rentang sudut engkol θ untuk segmen 0,100 m hingga 0,500 m pada slider-crank n = 4,0.</p>
  <h4>Batas Cakupan</h4><p>Penyelarasan mekanis presisi dengan roda gigi rak-pinion atau mekanisme cam kompensasi dibahas di buku desain elemen mesin dan Buku 50 (Cam).</p>
  <h4>Keterkaitan</h4><p>Menerapkan kriteria seleksi gerak Subbab 2F pada kasus mesin industri nyata. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Merancang penggerak meja cetak hanya berdasarkan pencapaian langkah S tanpa mengecek fluktuasi kecepatan di zona kontak silinder tekan.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan antara Slider-Crank Segaris, Offset, dan Mekanisme Pengembalian Cepat</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi tiga kandidat mekanisme terhadap kebutuhan kecepatan cetak, QRR, dan kompleksitas. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur mekanisme paling tepat antara slider-crank segaris, offset, dan crank and slotted lever untuk penggerak meja cetak datar.</p>
  <h4>Poin bahasan</h4><p>Slider-crank segaris (QRR = 1,0, sederhana, kokoh); slider-crank offset (QRR ≈ 1,04–1,10, keuntungan kecil); crank and slotted lever (QRR = 1,5–2,0, hemat waktu balik tetapi memiliki percepatan balik tinggi dan keausan alur).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks seleksi mekanisme industri memberi bobot pada kriteria produktivitas (QRR), kehalusan kecepatan kerja, batas percepatan balik, serta biaya perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan rasio kecepatan balik maksimum: pada segaris R_v = 1,0; pada offset ringan R_v ≈ 1,05–1,15; pada crank and slotted lever R_v = (c + r)/(c − r) &gt; 1,8.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin cetak volume tinggi berlangkah panjang, crank and slotted lever dengan QRR = 1,60 dipilih karena memangkas waktu langkah balik kosong hampir 38%, sementara beban inersia masih terkendali pada kecepatan rendah-menengah. Latihan: buat tabel perbandingan skor 3 kriteria untuk mesin pengumpan kertas kecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Mesin cetak modern kecepatan sangat tinggi telah beralih ke sistem silinder putar (rotary offset) atau motor servo linier untuk menghindari pembalikan massa meja besar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 8 (offset) dan Bab 10 (quick-return) dalam satu keputusan desain. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih mekanisme pengembalian cepat dengan QRR &gt; 2,5 untuk meja baja berat tanpa mengevaluasi lonjakan beban inersia saat pembalikan arah.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Profil Kecepatan Konstan pada Zona Kerja Kritis</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi mengapa slider-crank dengan n besar memberikan kurva kecepatan puncak yang lebih landai. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fluktuasi kecepatan δ_v di sepanjang zona tengah langkah dan menunjukkan bagaimana peningkatan rasio n meratakan kurva kerja.</p>
  <h4>Poin bahasan</h4><p>Bentuk puncak sinusoida v(θ) di sekitar θ = 60°–120°; evaluasi selisih v(θ) pada tepi zona kerja terhadap nilai v_max; keterbatasan kinematik dasar slider-crank yang tidak mampu menghasilkan daerah kecepatan konstan sempurna (flat top).</p>
  <h4>Definisi &amp; notasi</h4><p>Zona datar relatif (quasi-constant velocity zone) adalah rentang posisi langkah di mana kecepatan tidak turun lebih dari batas toleransi tertentu (misalnya 10%) dari v_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rasio harmonik ideal (n → ∞), v(θ)/v_max = sin θ. Agar v ≥ 0,90·v_max, sudut engkol harus berada pada rentang arcsin(0,90) ≤ θ ≤ 180° − arcsin(0,90), yakni 64,16° ≤ θ ≤ 115,84° (sekitar 43,6% dari langkah tengah).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4,0 (r = 0,300 m, S = 0,600 m, v_max = 1,031·rω), rentang sudut di mana kecepatan ≥ 90% dari v_max adalah sekitar 55°–105° yang lebih condong ke TMA. Latihan: hitung persentase langkah tengah yang memiliki kecepatan ≥ 86,6%·v_max pada model harmonik (θ ∈ [60°, 120°]).</p>
  <h4>Batas Cakupan</h4><p>Jika dibutuhkan profil kecepatan benar-benar konstan (δ_v &lt; 1%) di sepanjang sebagian besar langkah, diperlukan mekanisme cam khusus (Buku 50) atau penggerak rak-pinion.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pembacaan kurva Subbab 13B pada persyaratan industri Subbab 17A. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar diameter roda gila (flywheel) akan meratakan variasi kecepatan kinematik meja cetak terhadap θ; roda gila hanya meratakan kecepatan sudut engkol ω.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Batas Percepatan agar Beban Inersia Tidak Merusak Mekanisme Pengumpan</h3></summary>
  <p><strong>Catatan:</strong> Penetapan batas atas percepatan operasi a_max (dalam satuan g) untuk menjaga kertas/pelat tidak tergelincir. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan putaran kerja maksimum N_max dari batas percepatan aman yang dinyatakan sebagai kelipatan percepatan gravitasi g (9,81 m/s²).</p>
  <h4>Poin bahasan</h4><p>Penggunaan satuan tak berdimensi g (a / 9,81) sebagai intuisi rekayasa pada mesin pengumpan dan cetak; pembatasan putaran berdasarkan titik percepatan puncak TMA atau langkah balik cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>a_g = |a| / 9,81 adalah percepatan ternormalisasi dalam satuan gravitasi (g). Batas percepatan pengumpan a_izin ditentukan oleh gesekan penjepit atau kekuatan rangka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk slider-crank segaris di TMA: a_TMA = rω²(1 + 1/n) ≤ a_izin. Maka batas kecepatan sudut maksimum: ω_max = √[a_izin / (r(1 + 1/n))], dan N_max = 60 · ω_max / (2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah meja pengumpan dengan r = 0,150 m (S = 0,300 m) dan n = 4,0 dibatasi percepatan puncaknya maksimum 2,0 g (a_izin = 19,62 m/s²). Diperoleh ω_max = √[19,62 / (0,150 × 1,25)] = 10,23 rad/s, sehingga N_max = 97,7 putaran/menit. Latihan: hitung ulang N_max jika a_izin dinaikkan menjadi 3,5 g.</p>
  <h4>Batas Cakupan</h4><p>Batas g ini hanya mencakup beban inersia translasi meja; kekuatan baut pengikat, defleksi rel linier, dan kekakuan pengunci lembaran tetap perlu diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas percepatan ekstrem Subbab 5E dengan pembatasan produktivitas mesin. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung N_max dari percepatan TMB atau mengabaikan faktor (1 + 1/n) sehingga percepatan nyata di TMA melampaui batas aman.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Parameter Kinematik dan Kebutuhan Verifikasi Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Rekapitulasi data teknis yang siap diteruskan ke analisis elemen mesin, cam, dan dinamika. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lembar ringkasan parameter kinematik lengkap untuk satu proyek mesin cetak datar beserta daftar verifikasi lintas disiplin.</p>
  <h4>Poin bahasan</h4><p>Kompilasi parameter akhir (r, l, e, n, S, N_max, v_max, a_TMA, φ_max, QRR); daftar pekerjaan lanjutan di luar Buku 49: analisis tegangan batang hubung, pemilihan bantalan dan rel linier, serta sistem pelumasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar serah terima kinematik (kinematic handover sheet) adalah dokumen ringkas satu halaman yang merangkum seluruh keluaran analisis gerak untuk tim desain mekanikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kelengkapan wajib sebelum serah terima: 100% satuan SI tercantum, syarat perakitan terverifikasi, sudut tekan φ_max terperiksa, dan toleransi ruang bebas tercatat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek meja pengumpan r = 0,150 m, l = 0,600 m, n = 4,0, N_max = 97,7 RPM: S = 0,300 m, QRR = 1,00, φ_max = 14,48°, v_max = 1,582 m/s, dan a_TMA = 19,62 m/s² (2,0 g). Latihan: tambahkan kolom rekomendasi ukuran poros pena torak sebagai agenda tahap berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Dokumen ini hanya mengesahkan kelayakan kinematik, bukan sertifikasi keselamatan mesin atau persetujuan produksi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan format sintesis akhir yang diperluas secara umum pada Bab 18. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hanya nilai langkah S dan RPM ke tim struktur tanpa menyertakan percepatan puncak a_TMA dan sudut tekan φ_max.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Desain Kinematik dan Jembatan ke Dinamika Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh prosedur pemilihan dimensi awal slider-crank, daftar periksa audit kinematik, latihan perancangan menyeluruh, evaluasi batas model benda kaku, dan peta transisi ke buku terkait dalam rumpun Kinematika dan Dinamika Mesin.</p>
  <details>
  <summary><h3>A. Prosedur Terpadu Pemilihan Dimensi Awal Slider-Crank (r, l, e, ω)</h3></summary>
  <p><strong>Catatan:</strong> Alur kerja enam langkah dari kebutuhan langkah S dan batas operasi menuju dimensi terverifikasi. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan dimensi awal terverifikasi (r, l, e, ω) dari daftar kebutuhan langkah, kecepatan rata-rata, dan batas sudut tekan.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: tetapkan S dan hitung r = S/2; Langkah 2: pilih target rasio n (3,5–4,5) dan hitung l = n·r; Langkah 3: tentukan offset e bila dibutuhkan (periksa l &gt; r + |e|); Langkah 4: hitung ω dari RPM atau v_mean; Langkah 5: verifikasi φ_max dan a_TMA; Langkah 6: jalankan verifikasi numerik 0°–360°.</p>
  <h4>Definisi &amp; notasi</h4><p>Sintesis dimensi awal adalah prosedur pemetaan terbalik dari spesifikasi kinerja target (S, v_mean, φ_max, a_izin) menjadi parameter geometri nyata (r, l, e, N_rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus penentu berurutan: r = S/2; l = n·r dengan n ≥ 1/sin(φ_izin); N_rpm ≤ 30·v_mean_izin/S; validasi akhir a_TMA = rω²(1 + 1/n) ≤ a_izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target S = 0,100 m, v_mean ≤ 8,0 m/s, dan φ_max ≤ 16°: diperoleh r = 0,050 m; n ≥ 1/sin(16°) = 3,63 (pilih n = 4,0 → l = 0,200 m); N_max = 30(8,0)/0,100 = 2400 putaran/menit (ω = 251,33 rad/s); percepatan TMA = 0,050(251,33)²(1,25) = 3947,84 m/s². Latihan: ulangi sintesis untuk S = 0,080 m, v_mean ≤ 6,0 m/s, φ_max ≤ 18°.</p>
  <h4>Batas Cakupan</h4><p>Dimensi awal ini bersifat kinematik; penyesuaian akhir dapat terjadi saat analisis kekuatan batang hubung, kekakuan karter, atau standar komponen katalog diterapkan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan seluruh kaidah Bab 1, 7, 8, 9, dan 15 menjadi satu protokol kerja utuh. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melompati pemeriksaan syarat perakitan dan sudut tekan setelah mengubah salah satu parameter dimensi dalam iterasi desain.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Audit Kinematik sebelum Masuk ke Analisis Gaya dan Kekuatan</h3></summary>
  <p><strong>Catatan:</strong> Delapan titik pemeriksaan wajib sebelum model slider-crank diteruskan ke analisis dinamik. Rujukan utama: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit kinematik menyeluruh untuk memastikan tidak ada cacat geometri, kesalahan satuan, atau asumsi keliru yang terbawa ke tahap desain struktur.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan topologi &amp; M = 1; pemeriksaan syarat putar penuh l &gt; r + |e|; konsistensi satuan SI dan konversi rad/s; validasi silang a_eksak vs beda hingga; pemeriksaan sudut tekan φ_max; pemeriksaan ruang bebas TMA; dokumentasi asumsi ω konstan; verifikasi batas n &lt; 3 jika memakai rumus pendekatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit kinematik adalah pemeriksaan verifikasi terstruktur yang memastikan seluruh masukan gerak bebas dari galat konseptual maupun numerik sebelum perhitungan gaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus audit: seluruh 8 butir berstatus terverifikasi dengan galat validasi numerik |a_eksak − a_num| / (rω²) &lt; 10⁻⁶ dan l &gt; r + |e|.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah model desain gagal audit karena memakai rumus a_app pada rasio n = 2,2 sehingga memprediksi percepatan terlalu rendah sebesar &gt; 5% di θ = 90°. Model dikoreksi memakai rumus eksak Bab 5A sebelum diteruskan ke tim dinamika. Latihan: audit desain latihan yang Anda hasilkan di Subbab 18A dengan delapan butir tersebut.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini tidak memeriksa kekuatan fatik, korosi, termal, atau pemenuhan regulasi emisi dan kebisingan produk.</p>
  <h4>Keterkaitan</h4><p>Memadukan protokol validasi Subbab 6F dan 15B menjadi gerbang mutu penutup Buku 49. Sumber: Uicker, Pennock, &amp; Shigley (2017), Theory of Machines and Mechanisms (ed. ke-5), Oxford University Press, Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung gaya inersia dan tegangan elemen mesin memakai output kinematik yang belum diverifikasi tanda maupun satuan SI-nya.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Komprehensif Perancangan Kinematik dari Spesifikasi Langkah dan Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Proyek mini terintegrasi yang menuntut penentuan dimensi, tabel 12 sudut, plot kurva, dan evaluasi toleransi. Rujukan utama: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntaskan satu proyek desain kinematik slider-crank utuh dari pernyataan masalah terbuka hingga verifikasi angka akhir.</p>
  <h4>Poin bahasan</h4><p>Perancangan pompa piston industri berlangkah S = 0,140 m, putaran 900 putaran/menit, target sudut tekan ≤ 15°, dan opsi perbandingan segaris vs offset 0,020 m; penyusunan tabel 30°, identifikasi v_max dan a_TMA, serta hitung sensitivitas Δr = ±0,05 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyek sintesis komprehensif menguji kemampuan memadukan pemilihan parameter, penurunan eksak, validasi numerik, dan penilaian batas keselamatan secara mandiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target awal proyek: r = 0,070 m; n ≥ 1/sin(15°) = 3,86 → pilih n = 4,0 (l = 0,280 m); ω = 2π(900)/60 = 94,248 rad/s; v_mean = 4,200 m/s; rω = 6,597 m/s; rω² = 621,78 m/s².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk konfigurasi segaris pompa di atas: a_TMA = 621,78 × 1,25 = +777,23 m/s², a_TMB = −466,34 m/s², dan φ_max = 14,48° (lulus ≤ 15°). Jika diberi offset e = 0,020 m, langkah bertambah sedikit menjadi 140,717 mm dan φ_turun turun ke 10,29°. Latihan: lengkapi tabel 0°–180° setiap 30° dan verifikasi QRR konfigurasi offset tersebut.</p>
  <h4>Batas Cakupan</h4><p>Solusi proyek mini ini bersifat analitis-kinematik; pemilihan material poros, seal fluida, dan katup isap-tekan memerlukan buku desain lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi uji penguasaan menyeluruh atas seluruh konsep Bab 1 hingga Bab 17. Sumber: Rattan (2019), Theory of Machines (ed. ke-5), McGraw Hill Education, Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung titik TMA dan TMB dalam proyek desain tanpa memeriksa pergeseran sudut v_max dan kesesuaian sudut tekan maksimum φ_max.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Batas Model Benda Kaku (Keterbatasan Elastisitas dan Gesekan)</h3></summary>
  <p><strong>Catatan:</strong> Daftar fenomena dunia nyata yang mulai menyimpang dari prediksi slider-crank benda kaku ideal. Rujukan utama: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kapan asumsi benda kaku dan kecepatan sudut konstan mulai gagal serta metode lanjutan apa yang harus digunakan.</p>
  <h4>Poin bahasan</h4><p>Deformasi elastis memanjang/memendek batang hubung pada beban tekan tinggi; getaran torsional poros engkol yang melanggar asumsi α₂ = 0; tumbukan celah bantalan; histeresis gesekan dinding silinder dan perubahan viskositas oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Model benda kaku (rigid-body model) mengasumsikan jarak antar dua titik pada tautan yang sama tidak pernah berubah akibat gaya luar maupun percepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator regangan elastis batang hubung (kualitatif): ε_el = σ / E. Pada tegangan aksial baja 100 MPa (E = 200 GPa), pemendekan batang 200 mm sekitar 0,10 mm, nilai kecil namun setara dengan ukuran celah ruang bebas yang penting pada mesin berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin balap berputaran 10.000 RPM ke atas, pemanjangan elastis batang hubung akibat gaya inersia di TMA (regangan dinamis) dapat menambah tinggi efektif torak beberapa persepuluh milimeter sehingga ruang bebas harus dirancang lebih besar. Latihan: jelaskan mengapa asumsi ω konstan paling tidak akurat pada mesin satu silinder putaran rendah dengan roda gila kecil.</p>
  <h4>Batas Cakupan</h4><p>Analisis kineto-elastodinamika (KED), metode elemen hingga (FEA), dan dinamika poros fleksibel berada sepenuhnya di luar lingkup Buku 49.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks kritis bagi seluruh asumsi yang dipakai sejak Bab 1 hingga Bab 18. Sumber: Waldron, Kinzel, &amp; Agrawal (2016), Kinematics, Dynamics, and Design of Machinery (ed. ke-3), Wiley, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai prediksi model benda kaku akan cocok sampai angka desimal mikrometer pada mesin nyata yang bekerja di bawah tekanan dan temperatur ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Peta Transisi ke Topik Terkait (Buku 48 Empat Batang, Buku 50 Cam, dan Buku 55 Keseimbangan Massa)</h3></summary>
  <p><strong>Catatan:</strong> Navigasi kurikulum rumpun Kinematika dan Dinamika Mesin agar tidak terjadi pengulangan materi. Rujukan utama: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan posisi Buku 49 di antara buku tetangga dalam rumpun Kinematika dan Dinamika Mesin serta menentukan buku rujukan lanjut sesuai kebutuhannya.</p>
  <h4>Poin bahasan</h4><p>Prasyarat langsung: Buku 47 (Posisi, Kecepatan, Percepatan Dasar); mekanisme taut komparatif: Buku 48 (Mekanisme Empat Batang &amp; Instant Center); alternatif gerak presisi: Buku 50 (Cam dan Pengikut); kelanjutan dinamika berbasis massa: Buku 55 (Keseimbangan Massa).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta transisi rumpun adalah indeks navigasi yang memisahkan topik kinematik slider-crank dari mekanisme empat batang murni, cam, maupun penyeimbangan gaya inersia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan belajar yang disarankan: Buku 47 → Buku 48 (R-R-R-R) → Buku 49 (R-R-R-P &amp; inversi) → Buku 50 (profil cam) → Buku 55 (gaya inersia, counterweight, &amp; balance shaft).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika proyek Anda membutuhkan kurva gerak yang berhenti diam (dwell) selama 90° lalu naik halus sesuai hukum sikloida, tinggalkan slider-crank Buku 49 dan lanjutkan ke Buku 50. Jika Anda perlu menghitung massa counterweight engkol untuk meredam getaran kompresor Bab 16, lanjutkan langsung ke Buku 55. Latihan: tentukan buku rujukan terbaik untuk menganalisis suspensi wishbone ganda mobil.</p>
  <h4>Batas Cakupan</h4><p>Peta transisi ini merujuk pada cakupan buku-buku di dalam rumpun Kinematika dan Dinamika Mesin bidang Teknik Mesin; topik perpindahan panas dan getaran mekanis umum berada pada rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Buku 49 secara rapi dan menegaskan kembali batas cakupan terhadap Buku 47, 48, 50, dan 55. Sumber: Norton (2020), Design of Machinery (ed. ke-6), McGraw-Hill Education, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan mekanisme slider-crank untuk kebutuhan dwell sempurna atau menghitung counterweight tanpa mempelajari konsep distribusi massa ekivalen di Buku 55.</p>
  </details>
</details>

