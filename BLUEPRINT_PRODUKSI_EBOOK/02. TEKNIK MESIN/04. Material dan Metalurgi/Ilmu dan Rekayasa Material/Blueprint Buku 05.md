<h1>Blueprint Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh</h1>

<p><strong>Bidang:</strong> 02. Teknik Mesin | <strong>Cabang:</strong> Material dan Metalurgi | <strong>Rumpun:</strong> Ilmu dan Rekayasa Material</p>
<p><strong>Versi:</strong> v2 (Upgrade Substantif &amp; Verifikasi Perhitungan Python) | <strong>Tanggal:</strong> 2026-12-25</p>
<p><strong>Batas Cakupan:</strong> Tegangan dan regangan (tarik, tekan, geser); modulus elastisitas, batas proporsional, dan batas elastis; kekuatan luluh (offset 0,2%) dan kekuatan tarik; keuletan (persen elongasi, reduksi luas penampang); ketangguhan dan energi serap; konsep faktor keamanan dan tegangan izin; uji tarik (ASTM E8/ISO 6892 sekilas). TIDAK membahas kekerasan dan uji impak Charpy (milik Buku 06 di Material dan Metalurgi), TIDAK membahas patah, kelelahan, dan creep (milik Buku 07 di Material dan Metalurgi), dan TIDAK membahas kalibrasi dan akreditasi laboratorium (milik rumpun Pengujian Material dan Analisis Kegagalan di Material dan Metalurgi).</p>

<details>
<summary><h2>Peta Sumber Primer &amp; Daftar Pustaka</h2></summary>
<ul>
<li><strong>Callister, W. D., Jr., &amp; Rethwisch, D. G. (2018).</strong> <em>Materials Science and Engineering: An Introduction</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-32159-0. Digunakan untuk konsep tegangan-regangan rekayasa dan sejati, Hukum Hooke, dislokasi &amp; Schmid, kekuatan luluh offset 0,2%, keuletan (%EL, %RA), resiliensi/ketangguhan, dan kriteria luluh ulet.</li>
<li><strong>Shackelford, J. F. (2021).</strong> <em>Introduction to Materials Science for Engineers</em> (9th ed.). Pearson. ISBN 978-0-13-565012-7. Digunakan untuk komparasi sifat mekanis lintas kelas material (logam, keramik, polimer, komposit), peta pemilihan Ashby, statistik mutu dasar, standar uji tarik ASTM E8 / ISO 6892-1, dan faktor keamanan desain.</li>
<li><strong>Askeland, D. R., &amp; Wright, W. J. (2016).</strong> <em>The Science and Engineering of Materials</em> (7th ed.). Cengage Learning. ISBN 978-1-305-07676-1. Digunakan untuk mekanisme penguatan logam, sifat tekan vs tarik keramik dan besi cor, torsi poros, kriteria Considère, serta batas cakupan kegagalan lanjutan.</li>
</ul>
</details>

<h2>Daftar Bab Buku 05</h2>

<details>
<summary><h2>Bab 1: Peta Sifat Mekanis Material dan Perannya dalam Rekayasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan peran sifat mekanis dalam perancangan komponen teknik, klasifikasi jenis pembebanan dasar, serta batas cakupan buku terhadap buku tetangga dan pengujian lanjut.</p>
  <details>
  <summary><h3>A. Mengapa Perancang Mesin Membutuhkan Data Sifat Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan hubungan antara beban luar pada komponen rekayasa, respons deformasi material, dan kebutuhan data terukur sebelum dimensi dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara beban luar pada komponen rekayasa, respons deformasi material, dan kebutuhan data terukur sebelum dimensi dipilih.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fungsi kekuatan, kekakuan, keuletan, dan ketangguhan pada komponen nyata seperti poros, rangka baja, dan pegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Respons mekanis = deformasi dan kegagalan akibat gaya luar; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi jenis beban kerja komponen, 2) petakan mode kegagalan dominan (luluh, patah, lentur berlebih), 3) pilih parameter sifat mekanis yang harus dikendalikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros transmisi baja menuntut kekuatan luluh tinggi agar tidak bengkok permanen, sementara peredam kejut menuntut ketangguhan agar menyerap energi tumbukan. Latihan: sebutkan dua sifat mekanis utama untuk rangka sepeda balap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode elemen hingga (FEA) atau analisis struktur statis penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka orientasi untuk seluruh Bab 2–20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap material yang paling kuat selalu otomatis paling cocok untuk semua aplikasi mesin.</p>
  </details>
  <details>
  <summary><h3>B. Batas Cakupan Buku terhadap Buku 06, Buku 07, dan Rumpun Pengujian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan ruang lingkup Sifat Mekanis dasar di buku ini agar tidak tumpang tindih dengan kekerasan/impak, patah/lelah/creep, dan akreditasi laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan ruang lingkup Sifat Mekanis dasar di buku ini agar tidak tumpang tindih dengan kekerasan/impak, patah/lelah/creep, dan akreditasi laboratorium.</p>
  <h4>Poin bahasan</h4><p>Pembagian tegas antara uji tarik kuasi-statik di sini dengan pengujian kekerasan/Charpy (Buku 06), mekanika patah/fatigue/creep (Buku 07), serta kalibrasi/ISO 17025 (rumpun Pengujian).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuasi-statik = pembebanan lambat pada suhu ruang; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa laju regangan dan suhu operasi masalah, 2) gunakan buku ini untuk tarik/tekan/geser statik suhu ruang, 3) rujuk Buku 06–07 bila melibatkan impak, retak, atau suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaluasi peregangan batang tie-rod saat beban statik 40 kN masuk cakupan buku ini, sedangkan umur lelah akibat beban siklik 10 juta siklus masuk cakupan Buku 07. Latihan: kelompokkan uji Charpy dan uji creep ke buku rujukannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian kekerasan Brinell/Rockwell/Vickers maupun analisis kelelahan siklus tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin struktur kurikulum rumpun Ilmu dan Rekayasa Material.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan rumus tegangan luluh tarik statik cukup untuk memprediksi umur kelelahan komponen.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Beban Luar: Tarik, Tekan, Geser, dan Torsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan empat modus pembebanan dasar pada benda padat beserta arah gaya relatif terhadap penampang lintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan empat modus pembebanan dasar pada benda padat beserta arah gaya relatif terhadap penampang lintang.</p>
  <h4>Poin bahasan</h4><p>Beban aksial tarik, aksial tekan, geser langsung pada sambungan baut/paku keling, dan puntiran (torsi) pada poros bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya normal (tegak lurus penampang) vs gaya geser (sejajar penampang); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gambar potongan bebas benda (FBD), 2) urai gaya dalam menjadi komponen normal dan tangensial, 3) tentukan modus deformasi dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel jembatan gantung dominan menerima tarik, kolom beton pendek menerima tekan, sedangkan pasak poros menerima geser langsung. Latihan: tentukan jenis beban utama pada baut sambungan pelat tarik ganda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas beban lentur balok balistik atau kombinasi beban kompleks 3D.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi definisi tegangan dan regangan pada Bab 2–4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan arah gaya tekan dengan gaya geser pada analisis sambungan.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Struktur Atom dan Perilaku Mekanis Makro</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara kualitatif kaitan antara kekuatan ikatan atom, tipe kristal, dan kekakuan maupun kekuatan logam, keramik, serta polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif kaitan antara kekuatan ikatan atom, tipe kristal, dan kekakuan maupun kekuatan logam, keramik, serta polimer.</p>
  <h4>Poin bahasan</h4><p>Peran ikatan logam, ionik, kovalen, dan sekunder (van der Waals) terhadap kekakuan elastis dan kemampuan deformasi plastis.</p>
  <h4>Definisi &amp; notasi</h4><p>E berbanding lurus dengan kelengkungan sumur potensial antar-atom; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali jenis ikatan dominan material, 2) hubungkan kekakuan dengan energi ikatan, 3) kaitkan kemudahan gerak dislokasi dengan sifat liat atau getas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja memiliki ikatan logam kuat sehingga E mencapai 207 GPa, sedangkan polietilena berikatan sekunder antar-rantai memiliki E di bawah 1 GPa. Latihan: mengapa keramik kuat secara tekan namun umumnya getas saat ditarik?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan mekanika kuantum ikatan kimia atau energi kisi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 01–03 (ikatan, kristal, cacat) dengan data mekanis makro buku ini.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua logam memiliki kekakuan identik hanya karena sama-sama berikatan logam.</p>
  </details>
  <details>
  <summary><h3>E. Sifat Mekanis sebagai Properti Desain vs Properti Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan parameter intrinsik material (tegangan, modulus, regangan) dari respons struktural yang bergantung pada geometri (gaya, kekakuan pegas, lendutan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan parameter intrinsik material (tegangan, modulus, regangan) dari respons struktural yang bergantung pada geometri (gaya, kekakuan pegas, lendutan).</p>
  <h4>Poin bahasan</h4><p>Peran normalisasi gaya oleh luas penampang dan perpindahan oleh panjang awal agar data hasil uji dapat dipakai lintas ukuran komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>k (kekakuan pegas, N/m) berbeda dengan E (modulus elastisitas, Pa); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur gaya dan perpindahan mentah dari mesin uji, 2) normalisasi dengan luas penampang A0 dan panjang ukur L0, 3) bandingkan antar-material pada basis yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua batang baja dengan panjang sama tetapi diameter berbeda memiliki kekakuan aksial (AE/L) berbeda meski modulus E keduanya tetap 207 GPa. Latihan: jika luas penampang dilipatgandakan, apakah kekuatan luluh baja berubah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi topologi penampang profil baja.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan logika menuju definisi tegangan dan regangan rekayasa di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kekakuan struktural (N/mm) dengan modulus elastisitas material (MPa/GPa).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tegangan dan Regangan Rekayasa pada Tarik dan Tekan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan konsep tegangan dan regangan rekayasa aksial, satuan SI yang benar, serta penerapannya pada komponen tarik dan kolom pendek tekan.</p>
  <details>
  <summary><h3>A. Tegangan Rekayasa Aksial Tarik dan Satuan Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan dan menghitung tegangan rekayasa tarik rata-rata menggunakan luas penampang awal spesimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung tegangan rekayasa tarik rata-rata menggunakan luas penampang awal spesimen.</p>
  <h4>Poin bahasan</h4><p>Konvensi tanda tegangan tarik (positif), konversi N/mm² ke MPa dan psi ke MPa, serta asumsi distribusi seragam jauh dari titik jepit.</p>
  <h4>Definisi &amp; notasi</h4><p>σ = F / A0 (satuan Pa atau MPa = N/mm², syarat A0 lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung luas awal A0 = π·d0²/4 untuk penampang bulat, 2) konversi gaya ke Newton, 3) bagi F dengan A0 dan nyatakan dalam MPa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang ASTM E8 berdiameter d0 = 12,8 mm (A0 = 128,68 mm²) yang menerima gaya tarik 25 kN mengalami tegangan rekayasa σ = 194,3 MPa. Latihan: hitung tegangan tarik batang d = 16 mm dengan gaya 40 kN (kunci: 198,9 MPa).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk beban aksial sentris tanpa konsentrasi tegangan lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus dasar seluruh pembacaan sumbu vertikal kurva uji tarik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan gaya kN dibagi mm² tanpa faktor 1.000 sehingga salah sebesar 1.000 kali.</p>
  </details>
  <details>
  <summary><h3>B. Regangan Rekayasa Aksial dan Elongasi Relatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung regangan rekayasa sebagai ukuran tak berdimensi perubahan panjang terhadap panjang ukur awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung regangan rekayasa sebagai ukuran tak berdimensi perubahan panjang terhadap panjang ukur awal.</p>
  <h4>Poin bahasan</h4><p>Notasi regangan dalam desimal (mm/mm), persen (%), dan mikroregangan (με), serta peran panjang ukur L0 dalam perbandingan spesimen.</p>
  <h4>Definisi &amp; notasi</h4><p>ε = (L - L0) / L0 = ΔL / L0 (syarat L0 lebih besar dari 0); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur panjang ukur awal L0 dengan presisi, 2) catat perubahan panjang ΔL dari ekstensometer, 3) bagi ΔL dengan L0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesimen dengan L0 = 50,0 mm yang memanjang ΔL = 0,0469 mm mengalami regangan ε = 0,00094 atau 0,094% (938 με). Latihan: hitung regangan batang L0 = 100 mm yang memanjang 0,25 mm (kunci: 0,0025 atau 0,25%).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggambarkan rata-rata deformasi sepanjang panjang ukur L0.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumbu horizontal kurva tegangan-regangan rekayasa di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang total spesimen termasuk bagian penjepit sebagai L0.</p>
  </details>
  <details>
  <summary><h3>C. Tegangan dan Regangan pada Pembebanan Tekan Aksial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan formulasi tegangan-regangan rekayasa pada beban tekan pendek dengan memperhatikan efek pemendekan dan perluasan penampang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan formulasi tegangan-regangan rekayasa pada beban tekan pendek dengan memperhatikan efek pemendekan dan perluasan penampang.</p>
  <h4>Poin bahasan</h4><p>Konvensi tanda negatif untuk tekan, fenomena barreling akibat gesekan pelat tekan, dan perbedaan kekuatan tekan vs tarik pada material getas.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_c = -F / A0, ε_c = -ΔL / L0 (syarat komponen pendek bebas tekuk); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan rasio kelangsingan komponen cukup rendah agar tidak menekuk, 2) hitung luas penampang awal A0, 3) evaluasi tegangan tekan rata-rata dalam MPa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder tekan berdiameter 50 mm (A0 = 1.963,5 mm²) yang memikul beban tekan 250 kN mengalami tegangan tekan σ_c = 127,3 MPa. Latihan: hitung tegangan tekan kubus beton sisi 150 mm di bawah beban 450 kN (kunci: 20,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidakstabilan tekuk Euler kolom langsing.</p>
  <h4>Keterkaitan</h4><p>Membandingkan perilaku tekan keramik/beton terhadap tarik logam di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek tekuk saat menghitung kapasitas tekan batang panjang dan tipis.</p>
  </details>
  <details>
  <summary><h3>D. Asumsi Distribusi Tegangan Seragam dan Prinsip Saint-Venant</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan di wilayah mana rumus sederhana F/A0 berlaku akurat serta kapan geometri takikan atau tumpuan merusak keseragaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan di wilayah mana rumus sederhana F/A0 berlaku akurat serta kapan geometri takikan atau tumpuan merusak keseragaman.</p>
  <h4>Poin bahasan</h4><p>Pengaruh perubahan penampang mendadak, lubang baut, dan rahang cekam terhadap puncak tegangan lokal dibanding tegangan nominal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan nominal σ_nom = F / A_net; faktor konsentrasi tegangan K_t sekilas; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa lokasi pengukuran relatif terhadap ujung penjepit (minimal 1–2 diameter dari perubahan penampang), 2) bedakan tegangan nominal vs lokal, 3) pakai luas bersih untuk lubang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji tarik spesimen bahu (dog-bone), panjang ukur L0 ditempatkan di bagian paralel tengah agar pengaruh jepitan sudah merata. Latihan: mengapa lubang kecil pada pelat tarik dapat memicu luluh lebih awal di tepi lubang?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan solusi elastisitas analitik Kirsch atau analisis FEA konsentrasi tegangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan bentuk spesimen ASTM E8 pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus F/A0 secara langsung di sudut tajam takikan tanpa memperhitungkan konsentrasi tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Konversi Satuan Tegangan SI, Metrik Teknis, dan Imperial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melatih ketepatan konversi satuan antar-standar industri global agar tidak terjadi salah baca datasheet material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih ketepatan konversi satuan antar-standar industri global agar tidak terjadi salah baca datasheet material.</p>
  <h4>Poin bahasan</h4><p>Faktor konversi 1 MPa = 1 N/mm² = 145,038 psi = 0,145 ksi; 1 GPa = 1.000 MPa; 1 kgf/mm² ≈ 9,807 MPa.</p>
  <h4>Definisi &amp; notasi</h4><p>1 Pa = 1 N/m²; 1 MPa = 10⁶ Pa; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis satuan asal dan satuan target secara eksplisit, 2) kalikan dengan faktor konversi berdimensi, 3) cek kewajaran orde besaran untuk kelas material tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tegangan luluh baja struktural 400 MPa setara dengan 58,0 ksi atau sekitar 40,8 kgf/mm². Latihan: konversi 69 GPa (modulus aluminium) ke dalam MPa dan ksi (kunci: 69.000 MPa; 10.008 ksi).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup satuan tekanan/tegangan mekanis dasar.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan satuan pada semua latihan Bab 3–20.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara MPa dan GPa atau memakai 1 psi ≈ 145 MPa (arah faktor terbalik).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Tegangan Geser, Regangan Geser, dan Puntiran Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanika geser langsung, sudut distorsi geser, serta tegangan geser akibat torsi pada poros padat sederhana.</p>
  <details>
  <summary><h3>A. Tegangan Geser Rata-Rata pada Sambungan Baut dan Pin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung tegangan geser langsung pada kasus geser tunggal dan geser ganda untuk sambungan mekanis dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan geser langsung pada kasus geser tunggal dan geser ganda untuk sambungan mekanis dasar.</p>
  <h4>Poin bahasan</h4><p>Definisi bidang geser efektif, perbedaan kapasitas geser tunggal vs ganda, serta batasan distribusi tegangan tak seragam di penampang pin.</p>
  <h4>Definisi &amp; notasi</h4><p>τ = F_s / A_s (geser tunggal) atau τ = F_s / (2·A_s) (geser ganda); syarat A_s lebih besar dari 0; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung berapa bidang geser yang harus terpotong agar sambungan lepas, 2) hitung luas penampang satu pin A_s = π·d²/4, 3) bagi gaya geser dengan jumlah bidang dikali A_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut d = 10 mm (A_s = 78,54 mm²) memikul gaya 15 kN menghasilkan τ = 191,0 MPa pada geser tunggal dan τ = 95,5 MPa pada geser ganda. Latihan: hitung tegangan geser tunggal pin d = 12 mm pada gaya 18 kN (kunci: 159,2 MPa).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tegangan tumpu (bearing) dinding pelat maupun gaya geser akibat lentur balok (VQ/It).</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap beban aksial dari Bab 2 pada perancangan sambungan.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi gaya dengan dua bidang saat mengevaluasi sambungan clevis (geser ganda).</p>
  </details>
  <details>
  <summary><h3>B. Regangan Geser dan Sudut Distorsi Elemen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami regangan geser sebagai perubahan sudut siku elemen material di bawah pasangan tegangan geser murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami regangan geser sebagai perubahan sudut siku elemen material di bawah pasangan tegangan geser murni.</p>
  <h4>Poin bahasan</h4><p>Definisi tangen sudut geser γ = tan θ ≈ θ untuk deformasi kecil dalam radian, serta satuan tak berdimensi radian.</p>
  <h4>Definisi &amp; notasi</h4><p>γ = Δx / y = tan θ (satuan radian, syarat y lebih besar dari 0); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan sisi elemen yang sejajar arah gaya geser, 2) ukur pergeseran lateral Δx relatif terhadap tinggi y, 3) hitung rasio γ dalam radian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan elastomer setebal y = 20 mm yang bergeser lateral Δx = 1,0 mm mengalami regangan geser γ = 0,05 rad (sekitar 2,86°). Latihan: hitung regangan geser bila tebal 50 mm dan geseran 0,5 mm (kunci: 0,01 rad).</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat untuk asumsi sudut kecil pada rezim elastis linier.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan definisi modulus geser G pada Hukum Hooke geser di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sudut dalam derajat langsung ke rumus γ = τ/G alih-alih radian.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Hooke untuk Geser dan Hubungan E, G, serta ν</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung modulus geser G dan mengaitkannya secara konsisten dengan modulus elastisitas E dan rasio Poisson ν pada material isotropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung modulus geser G dan mengaitkannya secara konsisten dengan modulus elastisitas E dan rasio Poisson ν pada material isotropik.</p>
  <h4>Poin bahasan</h4><p>Persamaan isotropik linier G = E / [2(1 + ν)], rentang teoretis ν dari -1 hingga 0,5, serta makna fisis material hampir tak termampatkan.</p>
  <h4>Definisi &amp; notasi</h4><p>τ = G·γ dan G = E / [2(1 + ν)] (syarat material isotropik elastis, ν tidak sama dengan -1); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah material bersifat isotropik (mis. logam tempa tanpa tekstur kuat), 2) ambil E dan ν dari tabel material, 3) hitung G dan cek rasio G/E ≈ 0,35–0,40 untuk logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja dengan E = 207 GPa dan ν = 0,30 memiliki modulus geser G = 79,6 GPa. Latihan: hitung G untuk aluminium 6061-T6 dengan E = 69 GPa dan ν = 0,33 (kunci: 25,9 GPa).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku langsung untuk komposit serat searah yang bersifat ortotropik/anisotropik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konstanta elastis aksial Bab 4 dengan respons geser di sini.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus G = E/[2(1+ν)] untuk kayu atau laminasi komposit anisotropik.</p>
  </details>
  <details>
  <summary><h3>D. Tegangan Geser Torsi pada Poros Bulat Padat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan rumus torsi elastis untuk memperkirakan tegangan geser maksimum di permukaan luar poros transmisi bulat padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus torsi elastis untuk memperkirakan tegangan geser maksimum di permukaan luar poros transmisi bulat padat.</p>
  <h4>Poin bahasan</h4><p>Distribusi linier tegangan geser dari nol di sumbu hingga maksimum di permukaan r = d/2, dan momen inersia polar J.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_maks = T·c / J dengan J = π·d⁴/32 dan c = d/2 (syarat d lebih besar dari 0, rezim elastis); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi torsi T ke N·m dan diameter d ke meter, 2) hitung J = π·d⁴/32, 3) evaluasi τ_maks = 16·T/(π·d³).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros baja padat d = 30 mm (J = 79.521,6 mm⁴) yang menerima torsi T = 400 N·m mengalami τ_maks = 75,5 MPa. Latihan: hitung τ_maks jika diameter poros naik menjadi 40 mm pada torsi sama (kunci: 31,8 MPa).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk poros penampang lingkaran elastis linier tanpa efek lengkungan (warping).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi keamanan poros sebelum merujuk teori kegagalan luluh di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan momen inersia lentur I = π·d⁴/64 alih-alih momen inersia polar J = π·d⁴/32.</p>
  </details>
  <details>
  <summary><h3>E. Tegangan Utama dan Geser Maksimum pada Uji Tarik Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa spesimen tarik ulet mengalami bidang luluh miring sekitar 45° akibat keberadaan tegangan geser maksimum internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa spesimen tarik ulet mengalami bidang luluh miring sekitar 45° akibat keberadaan tegangan geser maksimum internal.</p>
  <h4>Poin bahasan</h4><p>Transformasi sederhana tegangan normal menjadi tegangan geser pada bidang miring θ = 45° dengan nilai τ_maks = σ/2.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_θ = (σ/2)·sin(2θ); τ_maks = σ / 2 pada θ = 45°; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tinjau batang tarik aksial dengan tegangan σ, 2) evaluasi bidang miring 45° terhadap sumbu tarik, 3) amati nilai τ_maks sebesar setengah tegangan normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat batang tarik mencapai tegangan luluh 400 MPa, bidang miring 45° mengalami tegangan geser maksimum 200 MPa yang memicu pita luluh Lüders. Latihan: pada sudut berapa tegangan geser bernilai nol? (kunci: 0° dan 90°).</p>
  <h4>Batas Cakupan</h4><p>Pengantar satu sumbu saja; lingkaran Mohr 2D/3D penuh dibahas dalam Mekanika Bahan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fenomena bidang geser pada necking dan cup-and-cone di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap beban tarik aksial murni sama sekali tidak menimbulkan tegangan geser di dalam material.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Modulus Elastisitas, Batas Proporsional, dan Batas Elastis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami perilaku deformasi pulih (reversibel), Hukum Hooke, rasio Poisson, modulus bulk, dan metode penentuan titik akhir perilaku elastis.</p>
  <details>
  <summary><h3>A. Hukum Hooke dan Kemiringan Kurva Elastis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung modulus elastisitas Young E dari gradien linier kurva tegangan-regangan tarik dan menginterpretasikan kekakuan material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung modulus elastisitas Young E dari gradien linier kurva tegangan-regangan tarik dan menginterpretasikan kekakuan material.</p>
  <h4>Poin bahasan</h4><p>Hubungan σ = E·ε, perbedaan nilai E antar-kelas (baja ~207 GPa, Ti ~114 GPa, Al ~69 GPa, polimer ~1–3 GPa), dan pengaruh suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>E = Δσ / Δε pada rentang linier (satuan GPa atau MPa, Δε lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih dua titik stabil di daerah linier awal (setelah slack grip hilang), 2) hitung Δσ dan Δε, 3) bagi Δσ dengan Δε dan cek kesesuaian orde GPa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada batang baja dengan σ = 194,3 MPa dan ε = 0,00094, diperoleh E = 207 GPa. Latihan: jika material memiliki E = 114 GPa dan regangan elastis 0,002, hitung tegangannya (kunci: 228 MPa).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada elastomer hiperelastik atau regangan melampaui batas proporsional.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter wajib untuk perhitungan modulus resiliensi pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menarik garis modulus dari titik awal yang masih melengkung akibat slip rahang penjepit.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Poisson dan Kontraksi Lateral Elastis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung perubahan diameter atau lebar komponen akibat regangan aksial melalui rasio Poisson ν.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan diameter atau lebar komponen akibat regangan aksial melalui rasio Poisson ν.</p>
  <h4>Poin bahasan</h4><p>Kontraksi lateral saat ditarik, pengembangan saat ditekan, nilai khas logam (~0,28–0,33), dan contoh material auksetik (ν negatif).</p>
  <h4>Definisi &amp; notasi</h4><p>ν = -ε_lateral / ε_aksial (tak berdimensi, syarat material isotropik); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung regangan aksial ε_x = σ_x/E, 2) kalikan dengan -ν untuk memperoleh ε_lateral, 3) kalikan dengan diameter awal d0 untuk Δd.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja d0 = 12,8 mm (ν = 0,30) yang mengalami regangan aksial ε = 0,00094 menyusut diameter sebesar Δd = -0,00360 mm (-3,6 μm). Latihan: hitung Δd untuk batang Al d0 = 20 mm (ν = 0,33) pada ε = 0,002 (kunci: -0,0132 mm).</p>
  <h4>Batas Cakupan</h4><p>Pada deformasi plastis volume tetap, nilai rasio kontraksi mendekati 0,5.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama E untuk menurunkan G (Bab 3) dan modulus bulk K di bawah.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan tanda negatif sehingga salah menyimpulkan batang menebal saat ditarik.</p>
  </details>
  <details>
  <summary><h3>C. Modulus Bulk K dan Respons Tekanan Hidrostatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung perubahan volume material di bawah tekanan hidrostatis seragam menggunakan modulus bulk K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan volume material di bawah tekanan hidrostatis seragam menggunakan modulus bulk K.</p>
  <h4>Poin bahasan</h4><p>Persamaan K = -Δp / (ΔV/V0) serta kaitan isotropik K = E / [3(1 - 2ν)] dan perilaku asimtotik saat ν mendekati 0,5.</p>
  <h4>Definisi &amp; notasi</h4><p>K = E / [3(1 - 2ν)] (syarat ν kurang dari 0,5 agar K berhingga); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan beban bersifat hidrostatis seragam dari segala arah, 2) hitung K dari E dan ν, 3) cari fraksi perubahan volume ΔV/V0 = -p/K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja dengan E = 207 GPa dan ν = 0,30 memiliki K = 172,5 GPa; pada tekanan air laut dalam 100 MPa, volume menyusut hanya 0,058%. Latihan: hitung K untuk kuningan dengan E = 100 GPa dan ν = 0,34 (kunci: 104,2 GPa).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kompresibilitas fluida hidrolik maupun bahan berpori terbuka.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konstanta elastis isotropik E, G, dan ν dari Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Memakai ν = 0,50 pada rumus K sehingga menghasilkan pembagian dengan nol.</p>
  </details>
  <details>
  <summary><h3>D. Batas Proporsional vs Batas Elastis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan titik penyimpangan dari kelinieran kurva (batas proporsional) dari titik dimulainya deformasi permanen (batas elastis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan titik penyimpangan dari kelinieran kurva (batas proporsional) dari titik dimulainya deformasi permanen (batas elastis).</p>
  <h4>Poin bahasan</h4><p>Contoh material non-linier elastis seperti karet atau beberapa baja/besi cor yang tetap pulih meskipun menyimpang dari garis lurus Hooke.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_p = batas proporsional; σ_e = batas elastis; umumnya σ_p ≤ σ_e; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) amati penyimpangan garis singgung awal untuk menentukan σ_p, 2) lakukan siklus muat-lepas (load-unload) bertahap, 3) catat tegangan tertinggi yang masih kembali ke regangan nol sebagai σ_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elastomer vulkanisasi menyimpang jauh dari garis lurus sejak regangan rendah namun tetap kembali ke bentuk semula hingga regangan ratusan persen. Latihan: mengapa dalam praktik rekayasa σ_p dan σ_e sulit diukur tanpa alat super-presisi?</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas deteksi bergantung pada resolusi ekstensometer yang digunakan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan industri menciptakan metode offset 0,2% pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas proporsional dan batas elastis selalu merupakan satu titik yang identik.</p>
  </details>
  <details>
  <summary><h3>E. Elastisitas Anisotropik dan Non-Linier (Sekilas Material Lanjut)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara ringkas mengapa kristal tunggal, kayu, dan komposit tidak memiliki satu nilai E tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara ringkas mengapa kristal tunggal, kayu, dan komposit tidak memiliki satu nilai E tunggal.</p>
  <h4>Poin bahasan</h4><p>Variasi E terhadap arah kristalografi (contoh Fe BCC: [100] ~125 GPa vs [111] ~273 GPa) dan konsep modulus sekan/tangen pada polimer.</p>
  <h4>Definisi &amp; notasi</h4><p>E_sekan = σ / ε; E_tangen = dσ / dε; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek apakah struktur material simetris segala arah atau bertekstur/berarah, 2) untuk polimer non-linier, nyatakan regangan acuan saat melaporkan modulus sekan, 3) bedakan arah longitudinal dan transversal komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: datasheet polimer sering mencantumkan modulus sekan pada regangan 1% atau 2% karena kurvanya langsung melengkung sejak awal. Latihan: mengapa pelat baja canai dingin dapat memiliki sedikit perbedaan kekuatan arah canai vs melintang?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan matriks kekakuan 6×6 hukum Hooke umum untuk kristal anisotropik.</p>
  <h4>Keterkaitan</h4><p>Memberikan peringatan atas batas asumsi isotropik pada Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan satu angka modulus tunggal cukup untuk merancang panel serat karbon searah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kurva Tegangan-Regangan Rekayasa secara Utuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca membaca seluruh daerah kurva tegangan-regangan rekayasa dari nol hingga putus serta membandingkan pola kurva antar-kelas material.</p>
  <details>
  <summary><h3>A. Anatomi Empat Daerah Kurva Uji Tarik Logam Ulet</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan daerah elastis linier, peralihan luluh, pengerasan regangan seragam, dan penyempitan lokal (necking) hingga patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan daerah elastis linier, peralihan luluh, pengerasan regangan seragam, dan penyempitan lokal (necking) hingga patah.</p>
  <h4>Poin bahasan</h4><p>Penanda fisik pada spesimen di tiap daerah kurva, mulai dari peregangan tak terlihat hingga mengecilnya pinggang spesimen pasca-UTS.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan titik: 0 → σ_p → σ_y → σ_u (UTS) → σ_f (fracture); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tandai akhir daerah lurus, 2) cari puncak tegangan maksimum sebagai UTS, 3) perhatikan penurunan tegangan rekayasa setelah puncak akibat necking hingga garis putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja karbon rendah ulet memperlihatkan titik luluh tegas, daerah pengerasan regangan naik menuju 620 MPa, lalu kurva turun karena penyempitan penampang lokal sebelum putus di ε = 23%. Latihan: pada titik mana beban absolut mesin mencapai maksimum?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kurva rekayasa; kurva tegangan sejati diulas khusus pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep Bab 2 dan Bab 4 menjadi satu profil visual utuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira material melemah secara fisik setelah UTS hanya karena kurva rekayasa menurun.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Profil Kurva: Getas, Ulet, dan Polimer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali ciri khas bentuk kurva uji tarik untuk logam ulet, keramik/besi cor getas, polimer semi-kristalin, dan elastomer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri khas bentuk kurva uji tarik untuk logam ulet, keramik/besi cor getas, polimer semi-kristalin, dan elastomer.</p>
  <h4>Poin bahasan</h4><p>Ciri putus mendadak tanpa luluh pada keramik, fenomena cold drawing pada polimer ulet, serta kurva berbentuk huruf S pada karet.</p>
  <h4>Definisi &amp; notasi</h4><p>Tipe kegagalan: elastis-getas vs elastis-plastis vs viskoelastis-hiperelastik; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) lihat besarnya regangan putus (kurang dari 5% cenderung getas), 2) periksa keberadaan puncak luluh atau dataran gambar dingin (drawing), 3) interpretasikan luas di bawah kurva.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaca silika putus lurus pada regangan di bawah 0,5%, baja lunak putus di 20–30%, sementara HDPE dapat memanjang lebih dari 100% akibat penataan ulang rantai polimer. Latihan: sketsakan beda utama kurva besi cor kelabu vs baja karbon rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan matematika hiperelastik Mooney-Rivlin.</p>
  <h4>Keterkaitan</h4><p>Memberikan intuisi visual sebelum angka keuletan dihitung di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kriteria luluh offset logam secara langsung pada elastomer sangat lentur.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Titik Luluh Atas dan Bawah pada Baja Karbon Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara fisik terjadinya lonjakan luluh atas dan dataran bergelombang luluh bawah akibat interaksi dislokasi dan atom karbon interstisial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik terjadinya lonjakan luluh atas dan dataran bergelombang luluh bawah akibat interaksi dislokasi dan atom karbon interstisial.</p>
  <h4>Poin bahasan</h4><p>Konsep atmosfer Cottrell yang mengunci dislokasi, pelepasan mendadak yang menurunkan tegangan alir, serta pita Lüders di permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_y,atas vs σ_y,bawah (baja lunak anil); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi lonjakan tajam pada ujung daerah elastis baja karbon rendah, 2) catat nilai minimum stabil di dataran sebagai tegangan luluh bawah untuk desain konservatif, 3) lanjutkan ke pengerasan regangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lembaran baja bodi mobil yang mengalami fenomena ini bisa menampakkan pola goresan gelombang (stretcher strains) saat dicetak tekan jika tidak di-skin-pass terlebih dahulu. Latihan: nilai mana yang lebih aman dipakai perancang, luluh atas atau luluh bawah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika difusi karbon Cottrell secara kuantitatif (lihat Buku 04).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan metode offset 0,2% tetap diperlukan untuk baja tanpa titik luluh tegas.</p>
  <h4>Kesalahan umum</h4><p>Mengambil puncak luluh atas yang sensitif terhadap laju uji sebagai batas desain utama.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Kekuatan Tarik (UTS) vs Kekuatan Patah Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan tegangan rekayasa maksimum yang dapat ditahan material sebelum necking dari tegangan nominal saat spesimen benar-benar putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tegangan rekayasa maksimum yang dapat ditahan material sebelum necking dari tegangan nominal saat spesimen benar-benar putus.</p>
  <h4>Poin bahasan</h4><p>Alasan σ_f rekayasa terlihat lebih rendah daripada UTS pada logam ulet, padahal tegangan sejati justru terus meningkat hingga putus.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_u = F_maks / A0; σ_f,eng = F_putus / A0; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca gaya puncak F_maks dari mesin uji, 2) bagi dengan A0 untuk memperoleh UTS, 3) catat gaya sesaat sebelum putus untuk tegangan patah rekayasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang ASTM E8 (A0 = 128,68 mm²) dengan F_maks = 79,78 kN memiliki UTS = 620 MPa; jika putus pada gaya 61,8 kN, maka σ_f rekayasa = 480 MPa. Latihan: untuk material getas sempurna, bagaimana perbandingan UTS dan σ_f?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tegangan patah lokal di dasar cacat retak (lihat Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan terhadap kurva tegangan sejati di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai UTS sebagai tegangan izin desain komponen tahan luluh.</p>
  </details>
  <details>
  <summary><h3>E. Efek Laju Regangan dan Suhu terhadap Bentuk Kurva (Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan arah perubahan umum kekuatan luluh, modulus, dan keuletan saat laju pembebanan dipercepat atau suhu ditingkatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arah perubahan umum kekuatan luluh, modulus, dan keuletan saat laju pembebanan dipercepat atau suhu ditingkatkan.</p>
  <h4>Poin bahasan</h4><p>Tren umum pada logam: suhu tinggi menurunkan E dan σ_y namun menaikkan keuletan; laju regangan sangat tinggi cenderung menaikkan σ_y.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas laju regangan m dan perubahan termal kualitatif; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa suhu operasi komponen terhadap suhu ruang data uji (23 °C), 2) beri catatan bila laju beban jauh di luar kuasi-statik, 3) gunakan data datasheet pada suhu yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural yang diuji pada suhu mendekati 500 °C kehilangan sekitar setengah kekuatan luluhnya dibanding suhu ruang sehingga perlu proteksi api pada gedung. Latihan: mengapa data uji tarik suhu ruang tidak boleh dipakai mentah untuk bilah turbin 800 °C?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva creep jangka panjang atau uji tumbukan laju sangat tinggi (Buku 06–07).</p>
  <h4>Keterkaitan</h4><p>Mengingatkan pembaca tentang batas keabsahan data ASTM E8 suhu ruang.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan nilai kekuatan luluh dan modulus pada tabel selalu konstan di segala suhu kerja.</p>
  </details>
  <details>
  <summary><h3>F. Pembacaan Data Uji Tarik Nyata dari Grafik ke Tabel Parameter</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melatih ekstraksi terstruktur lima parameter kunci (E, σ_y, UTS, %EL, U_r) dari satu set data kurva laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih ekstraksi terstruktur lima parameter kunci (E, σ_y, UTS, %EL, U_r) dari satu set data kurva laboratorium.</p>
  <h4>Poin bahasan</h4><p>Verifikasi urutan konsistensi (E sesuai kelas, σ_y kurang dari UTS, regangan elastis kecil) untuk menangkap kesalahan pencatatan sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist verifikasi: 0 kurang dari σ_y ≤ UTS; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil gradien awal untuk E, 2) tarik garis sejajar offset 0,2% untuk σ_y, 3) baca puncak UTS dan titik potong regangan putus setelah pengurangan bagian elastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data batang baja diperoleh E = 207 GPa, σ_y = 400 MPa, UTS = 620 MPa, dan %EL = 23,0%; rasio σ_y/UTS = 0,65 menunjukkan kapasitas pengerasan regangan yang sehat. Latihan: jika laporan uji baja menulis σ_y = 700 MPa dan UTS = 600 MPa, apa diagnosis Anda?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyaringan sinyal digital atau kalibrasi beban sel mesin (rumpun Pengujian).</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan integrasi pertengahan pertama untuk Bab 2–5.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan regangan total saat putus tanpa mengurangkan pemulihan elastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Deformasi Plastis dan Mekanisme Dislokasi pada Logam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa logam dapat memanjang secara permanen tanpa langsung patah melalui gerakan dislokasi dan interaksi penghalangnya.</p>
  <details>
  <summary><h3>A. Tegangan Geser Kritis Terurai (CRSS) dan Hukum Schmid</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung tegangan geser yang bekerja pada bidang slip kristal tunggal untuk memahami pemicu awal luluh logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan geser yang bekerja pada bidang slip kristal tunggal untuk memahami pemicu awal luluh logam.</p>
  <h4>Poin bahasan</h4><p>Geometri sudut φ (antara sumbu tarik dan normal bidang slip) serta λ (antara sumbu tarik dan arah slip), serta nilai maksimum faktor Schmid 0,5.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_R = σ · cos φ · cos λ (faktor Schmid m = cos φ · cos λ ≤ 0,5); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan sudut φ dan λ dari orientasi kristal terhadap beban, 2) hitung faktor Schmid m = cos φ · cos λ, 3) bandingkan τ_R terhadap CRSS material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika kristal tunggal memiliki φ = 45° dan λ = 45° maka m = 0,50 sehingga luluh terjadi paling mudah (σ_y = 2·CRSS). Latihan: hitung τ_R bila σ = 100 MPa, φ = 60°, dan λ = 45° (kunci: 35,4 MPa).</p>
  <h4>Batas Cakupan</h4><p>Diterapkan pada kristal tunggal ideal; pada polikristal dirata-ratakan lewat faktor Taylor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan cacat kristal (Buku 03) dengan perilaku luluh makro di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut antara arah slip dan normal bidang sebagai pengganti sudut terhadap sumbu tarik.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Slip FCC, BCC, dan HCP serta Hubungannya dengan Keuletan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan jumlah sistem slip aktif pada kristal logam utama untuk menjelaskan perbedaan keuletan alami aluminium, besi, dan magnesium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jumlah sistem slip aktif pada kristal logam utama untuk menjelaskan perbedaan keuletan alami aluminium, besi, dan magnesium.</p>
  <h4>Poin bahasan</h4><p>FCC (12 sistem bidang rapat, sangat ulet), BCC (48 sistem kurang rapat, transisi suhu), dan HCP (3 sistem basal pada suhu ruang, cenderung kurang ulet).</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem slip = gabungan bidang terpadat dan arah terpadat; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi struktur kristal logam pada suhu ruang, 2) periksa kerapatan bidang dan arah slip, 3) hubungkan banyaknya sistem slip independen dengan kemampuan deformasi plastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aluminium dan tembaga (FCC) tetap ulet hingga suhu kriogenik, sedangkan magnesium (HCP) sulit dibentuk dingin karena hanya punya sedikit sistem slip aktif di suhu ruang. Latihan: mengapa besi BCC memerlukan pemeriksaan keuletan khusus di suhu sangat dingin?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deformasi kembaran (twinning) suhu rendah secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan variasi bentuk kurva Bab 5 berdasarkan struktur kristal.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua logam berkekuatan sedang pasti sama mudahnya dibentuk dingin (cold forming).</p>
  </details>
  <details>
  <summary><h3>C. Pengerasan Regangan (Strain Hardening) dan Kenaikan Kepadatan Dislokasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa logam menjadi lebih kuat dan lebih keras tetapi kurang ulet setelah mengalami pengerjaan dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa logam menjadi lebih kuat dan lebih keras tetapi kurang ulet setelah mengalami pengerjaan dingin.</p>
  <h4>Poin bahasan</h4><p>Interaksi tolak-menolak medan tegangan antar-dislokasi yang saling menghalangi saat kerapatan dislokasi naik dari ~10⁶ ke ~10¹⁰ cm⁻².</p>
  <h4>Definisi &amp; notasi</h4><p>Persen kerja dingin: %CW = [(A0 - A_d) / A0] × 100%; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung perubahan luas penampang akibat penarikan/pengerolan dingin, 2) tentukan %CW, 3) baca tren kenaikan σ_y dan penurunan %EL dari grafik karakteristik paduan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang kuningan d0 = 15 mm yang ditarik dingin menjadi d_d = 12 mm mengalami %CW = 36,0%, sehingga kekuatan luluhnya meningkat tajam namun elongasinya menyusut. Latihan: hitung %CW bila tebal pelat turun dari 4,0 mm menjadi 3,0 mm (kunci: 25,0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas siklus anil pemulihan dan rekristalisasi penuh (rumpun Perlakuan Panas).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan fisis mengapa kurva tegangan sejati terus naik di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan kerja dingin ekstrem tanpa menyadari risiko retak akibat habisnya keuletan sisa.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Penguatan Logam: Batas Butir (Hall-Petch)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan persamaan Hall-Petch untuk menghitung dampak pengecilan ukuran butir rata-rata terhadap kekuatan luluh logam polikristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan persamaan Hall-Petch untuk menghitung dampak pengecilan ukuran butir rata-rata terhadap kekuatan luluh logam polikristal.</p>
  <h4>Poin bahasan</h4><p>Peran batas butir sebagai penghalang gerak dislokasi sekaligus keunggulannya karena dapat menaikkan kekuatan tanpa mengorbankan ketangguhan.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_y = σ_0 + k_y · d^(-1/2) (syarat d lebih besar dari 0 dalam meter atau mm yang konsisten dengan k_y); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan satuan ukuran butir d cocok dengan satuan konstanta k_y, 2) hitung d^(-1/2), 3) kalikan dengan k_y dan tambahkan tegangan gesek kisi σ_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila baja memiliki σ_0 = 70 MPa dan k_y = 0,74 MPa·m^(1/2), mengecilkan butir dari 100 μm ke 25 μm menaikkan σ_y dari 144 MPa menjadi 218 MPa. Latihan: hitung σ_y pada d = 10 μm dengan konstanta sama (kunci: 304 MPa).</p>
  <h4>Batas Cakupan</h4><p>Persamaan standar mulai menyimpang pada skala nanobutir ekstrem (inverse Hall-Petch).</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi peningkatan kekuatan luluh pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan mikrometer langsung ke konstanta k_y yang bersatuan MPa·m^(1/2).</p>
  </details>
  <details>
  <summary><h3>E. Penguatan Larutan Padat dan Endapan (Tinjauan Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan mekanisme penguatan akibat atom terlarut dan partikel endapan mikro sebagai komplemen dari kerja dingin dan Hall-Petch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme penguatan akibat atom terlarut dan partikel endapan mikro sebagai komplemen dari kerja dingin dan Hall-Petch.</p>
  <h4>Poin bahasan</h4><p>Interaksi medan regangan atom substitusi/interstisi serta pemotongan vs pengelilingan (Orowan) partikel fasa kedua oleh dislokasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Δσ_total mencakup kontribusi kisi, larutan padat, batas butir, dislokasi, dan presipitasi; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali unsur paduan utama (larutan padat vs pembentuk endapan), 2) identifikasi apakah paduan diperkuat dengan pengerasan penuaan (age hardening), 3) bandingkan efeknya terhadap keuletan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paduan aluminium 6061-T6 mengandalkan endapan Mg2Si halus untuk mencapai σ_y = 276 MPa dibanding aluminium murni 1100-O (~35 MPa). Latihan: sebutkan perbedaan ukuran penghalang dislokasi pada penguatan larutan padat vs presipitasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram fasa atau resep perlakuan panas penuaan penuh (rumpun Perlakuan Panas).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber variasi besar nilai σ_y dalam satu golongan logam yang sama.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peningkatan kekuatan akibat paduan hanya dengan menjumlahkan persentase berat secara linier.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kekuatan Luluh Offset 0,2% dan Kekuatan Tarik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan prosedur baku menentukan kekuatan luluh menggunakan metode offset 0,2% serta menginterpretasikan tegangan luluh dan kekuatan tarik dalam pemilihan material.</p>
  <details>
  <summary><h3>A. Prosedur Grafis Metode Offset 0,2%</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan tegangan luluh σ_y secara konsisten dan dapat diulang pada material yang tidak memiliki transisi luluh tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tegangan luluh σ_y secara konsisten dan dapat diulang pada material yang tidak memiliki transisi luluh tajam.</p>
  <h4>Poin bahasan</h4><p>Mengapa angka offset dipilih 0,2% (ε = 0,002), cara menarik garis sejajar kemiringan E, dan cara membaca titik potong kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan garis offset: σ_garis = E · (ε - 0,002); rujukan ASTM E8 / ISO 6892-1 &amp; Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan garis lurus elastis awal dengan kemiringan E, 2) geser garis tersebut ke kanan sebesar ε = 0,002 (0,2%), 3) baca nilai tegangan di titik potong pertama dengan kurva uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aluminium 6061-T6 melengkung halus di atas 250 MPa; titik potong garis sejajar E = 69 GPa yang digeser 0,002 menetapkan Rp0,2 = 276 MPa. Latihan: jika gradien elastis E = 200 GPa, pada regangan berapa garis offset melewati σ = 400 MPa? (kunci: 0,004 atau 0,4%).</p>
  <h4>Batas Cakupan</h4><p>Offset lain seperti 0,1% atau 0,5% kadang dipakai khusus pada logam tertentu atau pipa baja.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan hasil uji tarik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai tegangan tepat di regangan total 0,002 tanpa menggeser garis sejajar E.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Notasi R_p0,2, R_eH, R_eL, dan R_m (ISO vs ASTM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyelaraskan pembacaan simbol kekuatan luluh dan tarik antara standar Amerika (ASTM E8) dan Eropa/Internasional (ISO 6892-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan pembacaan simbol kekuatan luluh dan tarik antara standar Amerika (ASTM E8) dan Eropa/Internasional (ISO 6892-1).</p>
  <h4>Poin bahasan</h4><p>Padanan langsung: σ_y / YS (ASTM) ↔ R_p0,2 (ISO); UTS / TS ↔ R_m; luluh atas/bawah ↔ R_eH / R_eL.</p>
  <h4>Definisi &amp; notasi</h4><p>R_p0,2 = proof strength 0,2% plastic extension; R_m = tensile strength; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa standar rujukan yang tertulis di sertifikat uji pabrik (MTC), 2) terjemahkan kode simbol ISO/ASTM ke parameter desain, 3) verifikasi satuan MPa atau ksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural yang mencantumkan R_eH = 365 MPa, R_eL = 355 MPa, dan R_m = 520 MPa berarti memiliki kekuatan luluh minimum desain 355 MPa dan UTS 520 MPa. Latihan: pasangkan R_p0,2 dengan istilah yang setara pada ASTM E8.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persyaratan sertifikasi mutu pabrik EN 10204.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pembacaan dokumen spesifikasi global di Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap R_p0,2 dan R_m sebagai dua istilah berbeda untuk nilai UTS yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Rasio Luluh terhadap Tarik (Y/T Ratio) dalam Desain Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menafsirkan rasio σ_y/UTS sebagai indikator cadangan pengerasan regangan sebelum kegagalan struktural akibat beban berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan rasio σ_y/UTS sebagai indikator cadangan pengerasan regangan sebelum kegagalan struktural akibat beban berlebih.</p>
  <h4>Poin bahasan</h4><p>Baja struktural ulet umum memiliki Y/T sekitar 0,55–0,75; paduan berkekuatan sangat tinggi atau hasil kerja dingin berat bisa mendekati 0,90–0,95.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio Y/T = σ_y / UTS (tak berdimensi, selalu ≤ 1); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung rasio σ_y dibagi UTS, 2) nilai margin pengerasan regangan sebelum necking, 3) pertimbangkan risiko patah cepat jika rasio mendekati 1 pada bangunan tahan gempa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja kita (σ_y = 400 MPa, UTS = 620 MPa) memiliki Y/T = 0,65 yang menyediakan cadangan deformasi plastis aman, berbeda dari baja pegas kerja dingin (Y/T = 0,92). Latihan: hitung rasio Y/T aluminium 6061-T6 (σ_y = 276 MPa, UTS = 310 MPa) (kunci: 0,89).</p>
  <h4>Batas Cakupan</h4><p>Rasio Y/T tidak menggantikan perhitungan faktor keamanan eksplisit di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kekuatan luluh Bab 7 dengan evaluasi keamanan struktural Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih paduan dengan Y/T ≈ 0,95 untuk struktur peredam gempa tanpa mengevaluasi daktilitasnya.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Beban Luluh (Fy) dan Beban Maksimum (Fmax) Komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengonversi data tegangan material dari tabel menjadi kapasitas gaya aktual yang boleh dipikul batang uji maupun elemen tarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi data tegangan material dari tabel menjadi kapasitas gaya aktual yang boleh dipikul batang uji maupun elemen tarik.</p>
  <h4>Poin bahasan</h4><p>Hubungan linier kapasitas terhadap luas penampang: F_y = σ_y · A0 dan F_maks = UTS · A0.</p>
  <h4>Definisi &amp; notasi</h4><p>F_y = σ_y · A0 (satuan N jika MPa × mm²); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung luas penampang minimum batang, 2) kalikan dengan σ_y untuk beban awal luluh, 3) kalikan dengan UTS untuk gaya puncak sebelum necking.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja d0 = 12,8 mm (A0 = 128,68 mm²) dengan σ_y = 400 MPa dan UTS = 620 MPa mulai luluh pada F_y = 51,47 kN dan mencapai puncak pada F_maks = 79,78 kN. Latihan: hitung F_y untuk pelat tarik lebar 40 mm, tebal 5 mm, σ_y = 250 MPa (kunci: 50,0 kN).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan beban sentris murni tanpa efek lubang sambungan atau konsentrasi tegangan.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk mengatur skala sel beban mesin uji di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengkali MPa dengan cm² tanpa konversi 100 mm²/cm².</p>
  </details>
  <details>
  <summary><h3>E. Kekuatan Luluh pada Logam vs Kekuatan Tekuk/Luluh Polimer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan makna fisis titik luluh logam (gerak dislokasi) dengan puncak luluh pada polimer semi-kristalin (orientasi rantai).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan makna fisis titik luluh logam (gerak dislokasi) dengan puncak luluh pada polimer semi-kristalin (orientasi rantai).</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tinggi titik luluh polimer terhadap suhu dan kecepatan uji dibanding logam struktural.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas luluh polimer umumnya di puncak lokal pertama kurva tarik; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali kelas material sebelum menerapkan standar luluh, 2) untuk polimer gunakan ASTM D638 bukan E8, 3) pastikan kecepatan tarik sesuai spesifikasi datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilon kering (PA6) menunjukkan kekuatan luluh jauh lebih tinggi dibanding nilon lembap karena molekul air berfungsi sebagai pemlastis rantai. Latihan: sebutkan perbedaan utama mekanisme luluh antara baja dan polipropilena.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan viskoelastis linear Kelvin-Voigt.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komparasi kurva antar-material pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan metode uji logam ASTM E8 berlaku persis untuk semua plastik rekayasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Tegangan Sejati dan Regangan Sejati (True Stress–Strain)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan koreksi penampang sesaat setelah melewati titik luluh serta model pengerasan regangan Hollomon yang penting untuk proses pembentukan logam.</p>
  <details>
  <summary><h3>A. Definisi Tegangan Sejati dan Regangan Sejati</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan hubungan antara besaran rekayasa dan besaran sejati dengan asumsi volume konstan selama deformasi plastis seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan antara besaran rekayasa dan besaran sejati dengan asumsi volume konstan selama deformasi plastis seragam.</p>
  <h4>Poin bahasan</h4><p>Penurunan σ_T = σ(1 + ε) dan ε_T = ln(1 + ε), serta syarat berlakunya hanya sampai awal necking (ε ≤ ε_u).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_T = F / A_i = σ·(1 + ε); ε_T = ln(L_i / L0) = ln(1 + ε) (syarat deformasi plastis seragam); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan titik data berada sebelum atau tepat pada UTS, 2) hitung σ_T = σ·(1 + ε), 3) hitung ε_T = ln(1 + ε).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada titik UTS batang baja kita (σ = 620 MPa, ε_u = 0,14), tegangan sejati adalah σ_T = 706,8 MPa dan regangan sejati ε_T = 0,1310. Latihan: hitung σ_T dan ε_T bila σ = 450 MPa dan ε = 0,08 (kunci: 486,0 MPa; 0,0770).</p>
  <h4>Batas Cakupan</h4><p>Tidak valid memakai rumus 1+ε setelah necking mulai terbentuk karena volume tidak lagi seragam di seluruh L0.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan misteri kurva rekayasa yang menurun pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus σ_T = σ(1+ε) sampai titik putus sehingga meremehkan tegangan sejati sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Numerik Kurva Rekayasa vs Sejati pada Daerah Elastis dan Plastis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan kapan pendekatan rekayasa sudah cukup akurat dan kapan koreksi sejati wajib dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kapan pendekatan rekayasa sudah cukup akurat dan kapan koreksi sejati wajib dilakukan.</p>
  <h4>Poin bahasan</h4><p>Selisih kecil di bawah 0,5% pada regangan elastis kecil (ε ~0,002), namun melebar drastis pada regangan plastis 10–30%.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif ≈ ε / (1 + ε) untuk tegangan; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa besarnya regangan kerja komponen, 2) gunakan nilai rekayasa untuk desain elastis biasa, 3) beralih ke nilai sejati untuk simulasi tempa/rolling/pembentukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada regangan 0,002 selisih σ_T vs σ hanya 0,2% (dapat diabaikan), sedangkan pada regangan 0,20 selisihnya mencapai 20%. Latihan: pada regangan rekayasa berapa nilai ε_T berbeda lebih dari 5% dari ε? (kunci: sekitar ε = 0,11).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elemen hingga non-linier plastisitas penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman memilih basis data desain pada Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan sejati selalu jauh berbeda bahkan saat komponen masih berada di daerah elastis.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Pengerasan Regangan Hollomon dan Eksponen n</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memodelkan kenaikan tegangan alir plastis dengan persamaan pangkat Hollomon untuk memperkirakan sifat mampu bentuk logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan kenaikan tegangan alir plastis dengan persamaan pangkat Hollomon untuk memperkirakan sifat mampu bentuk logam.</p>
  <h4>Poin bahasan</h4><p>Makna koefisien kekuatan K_H dan eksponen pengerasan regangan n (biasanya 0,10–0,50 pada logam ulet).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_T = K_H · ε_T^n (berlaku pada daerah plastis seragam, ε_T lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot log σ_T terhadap log ε_T untuk daerah plastis seragam, 2) tentukan kemiringan garis lurus sebagai eksponen n, 3) evaluasi K_H pada ε_T = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja kita yang memiliki puncak UTS di ε_T = 0,1310 dan σ_T = 706,8 MPa, bila n = 0,1310 maka diperoleh K_H = 922,5 MPa. Latihan: dengan K_H = 922,5 MPa dan n = 0,131, hitung σ_T pada ε_T = 0,05 (kunci: 622,8 MPa).</p>
  <h4>Batas Cakupan</h4><p>Persamaan Hollomon tidak akurat di sekitar transisi elastis-plastis awal.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menurunkan syarat kestabilan Considère di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan regangan rekayasa ε bukan regangan sejati ε_T dalam persamaan Hollomon.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Necking Considère (n = ε_T saat UTS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan secara ringkas bahwa ketidakstabilan necking dimulai tepat ketika regangan sejati menyamai eksponen pengerasan regangan n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara ringkas bahwa ketidakstabilan necking dimulai tepat ketika regangan sejati menyamai eksponen pengerasan regangan n.</p>
  <h4>Poin bahasan</h4><p>Persaingan antara naiknya kekuatan akibat pengerasan regangan vs mengecilnya luas penampang akibat pemanjangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat maksimum gaya: dσ_T / dε_T = σ_T → ε_T,u = n; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan F = σ_T · A dan tetapkan dF = 0, 2) gunakan syarat volume konstan dA/A = -dε_T, 3) substitusikan persamaan Hollomon sehingga muncul ε_T = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tembaga anil yang memiliki n besar (0,40–0,50) dapat memanjang seragam sangat jauh sebelum necking dibanding baja berkekuatan tinggi (n ~0,12). Latihan: jika suatu paduan memiliki n = 0,22, berapa regangan rekayasa seragam perkiraan saat UTS? (kunci: e^0,22 - 1 ≈ 24,6%).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada tarik uniaksial kuasi-statik; efek laju regangan dinamis tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara teoretis batas kapasitas peregangan seragam sebelum Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira necking baru dimulai setelah tegangan sejati mencapai nilai puncaknya.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi Tegangan Sejati Setelah Necking (Bridgman Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bahwa setelah necking terbentuk, harus dipakai pengukuran diameter aktual di leher serta adanya kondisi tegangan triaksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa setelah necking terbentuk, harus dipakai pengukuran diameter aktual di leher serta adanya kondisi tegangan triaksial.</p>
  <h4>Poin bahasan</h4><p>Penggunaan rumus ε_T = ln(A0/A_i) = 2·ln(d0/d_i) pada leher spesimen serta pengantar faktor koreksi geometri Bridgman.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_T,koreksi = (F / A_i) · f_Bridgman; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur diameter terkecil leher d_i secara real-time atau di titik putus, 2) hitung luas aktual A_i = π·d_i²/4, 3) sadari nilai F/A_i agak lebih tinggi dari tegangan alir sejati uniaksial akibat triaksialitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada batang baja kita saat putus (d_f = 8,9 mm, A_f = 62,21 mm²), regangan sejati patah mencapai ln(128,68/62,21) = 0,727 jauh di atas elongasi rekayasa 23%. Latihan: hitung ε_T patah bila diameter awal 10 mm menyusut jadi 6 mm (kunci: 1,022).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan integral persamaan kesetimbangan Bridgman secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data reduksi luas penampang Bab 9 dengan regangan sejati patah.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ε_T patah dari panjang L_f rata-rata dan mengiranya sama dengan regangan di pusat leher.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Keuletan: Persen Elongasi dan Reduksi Luas Penampang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dua ukuran standar keuletan material, alasan hasilnya bergantung pada geometri spesimen, serta maknanya bagi keselamatan kegagalan.</p>
  <details>
  <summary><h3>A. Menghitung Persen Elongasi (%EL) dan Ambang Getas–Ulet</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur kemampuan material memanjang plastis hingga putus dengan membandingkan panjang ukur yang dirapatkan kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kemampuan material memanjang plastis hingga putus dengan membandingkan panjang ukur yang dirapatkan kembali.</p>
  <h4>Poin bahasan</h4><p>Rumus %EL, standar ambang kasar getas (kurang dari 5%) vs ulet (di atas 5–10%), dan alasan spesimen harus disambung kembali setelah putus.</p>
  <h4>Definisi &amp; notasi</h4><p>%EL = [(L_f - L0) / L0] × 100% (syarat L0 lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) rapatkan kedua belahan spesimen putus secara hati-hati, 2) ukur jarak akhir antar-tanda ukur L_f, 3) hitung persentase kenaikan terhadap L0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja dengan L0 = 50,0 mm dan L_f = 61,5 mm memiliki keuletan %EL = 23,0%. Latihan: hitung %EL spesimen dengan L0 = 50 mm dan L_f = 51,8 mm lalu klasifikasikan getas atau ulet (kunci: 3,6%, getas).</p>
  <h4>Batas Cakupan</h4><p>Sangat sensitif terhadap rasio panjang-ke-diameter spesimen (L0/d0).</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter verifikasi utama pada sertifikat baja di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak L_f saat patahan masih terpisah celah di mesin tanpa menyambungkannya kembali.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Reduksi Luas Penampang (%RA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan keuletan lokal di daerah necking sebagai ukuran yang lebih bebas dari pengaruh panjang ukur L0 dibanding %EL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan keuletan lokal di daerah necking sebagai ukuran yang lebih bebas dari pengaruh panjang ukur L0 dibanding %EL.</p>
  <h4>Poin bahasan</h4><p>Rumus %RA berdasarkan diameter awal d0 dan diameter terkecil patahan d_f, serta kegunaannya bagi evaluasi proses tempa/ekstrusi.</p>
  <h4>Definisi &amp; notasi</h4><p>%RA = [(A0 - A_f) / A0] × 100% (syarat A0 lebih besar dari 0); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur diameter rata-rata penampang terkecil patahan dari dua arah saling tegak lurus, 2) hitung A_f = π·d_f²/4, 3) evaluasi persentase penurunan luas terhadap A0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja d0 = 12,8 mm (A0 = 128,68 mm²) yang menyusut ke d_f = 8,9 mm (A_f = 62,21 mm²) menghasilkan %RA = 51,7%. Latihan: hitung %RA bila A0 = 100 mm² dan A_f = 72 mm² (kunci: 28,0%).</p>
  <h4>Batas Cakupan</h4><p>Kurang akurat diukur bila penampang patahan berbentuk lonjong tajam atau sangat tipis (pelat).</p>
  <h4>Keterkaitan</h4><p>Melengkapi %EL untuk membandingkan data dari laboratorium berbeda.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai %EL dan %RA selalu sama besar secara numerik.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Panjang Ukur L0 terhadap Nilai %EL</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa dua laporan uji dari material yang sama bisa menghasilkan %EL berbeda jika rasio L0/d0 tidak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa dua laporan uji dari material yang sama bisa menghasilkan %EL berbeda jika rasio L0/d0 tidak seragam.</p>
  <h4>Poin bahasan</h4><p>Pemisahan komponen pemanjangan seragam (sebanding L0) dan pemanjangan necking lokal (tidak sebanding L0).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar proporsional ISO: L0 = 5,65·√A0 (≈ 5·d0); ASTM E8 bulat: L0 = 4·d0 (50 mm utk d=12,5 mm); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat nilai L0 dan d0 dari masing-masing laporan uji, 2) sadari bahwa L0 lebih pendek memperbesar porsi necking sehingga menaikkan %EL semu, 3) samakan rasio standar sebelum membandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja yang diuji pada L0 = 50 mm memberi %EL = 23%, tetapi bila diuji pada L0 = 200 mm nilai %EL bisa turun menjadi sekitar 16% karena panjang necking tetap sama. Latihan: mengapa perbandingan %EL dari dua standar berbeda memerlukan kehati-hatian?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus konversi empiris ISO 2566 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah pilih pemasok baja akibat perbedaan standar uji (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka %EL dari spesimen panjang 200 mm langsung dengan spesimen 50 mm.</p>
  </details>
  <details>
  <summary><h3>D. Ciri Makroskopis Patahan Ulet (Cup-and-Cone) vs Patahan Getas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali mekanisme kegagalan lewat penampakan visual permukaan patahan batang uji tarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme kegagalan lewat penampakan visual permukaan patahan batang uji tarik.</p>
  <h4>Poin bahasan</h4><p>Pembentukan void mikro, koalesensi, dan bibir geser 45° pada patah ulet cup-and-cone vs permukaan datar berkilau granular pada patah getas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kualitatif makroskopis: berserabut kusam (ulet) vs datar mengilap (getas); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) inspeksi permukaan patahan dengan pencahayaan miring tanpa menyentuh dengan jari, 2) periksa adanya necking dan bibir geser 45°, 3) cocokkan dengan nilai %EL dan %RA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja karbon rendah suhu ruang menunjukkan cup-and-cone kusam berserabut dengan %RA di atas 50%, sedangkan besi cor kelabu patah datar melintang dengan %RA mendekati 0%. Latihan: ciri permukaan apa yang mengindikasikan patah getas pada baut tarik?</p>
  <h4>Batas Cakupan</h4><p>Analisis fraktografi mikroskopis SEM dan mekanika retak dibahas mendalam di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menautkan nilai angka keuletan dengan bukti fisik pasca-uji.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan patahan mengilap datar pasti disebabkan kesalahan pemasangan rahang mesin.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Keuletan Penting sebagai Peringatan Dini Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan nilai rekayasa keuletan tinggi dalam memberi tanda deformasi terlihat dan meredistribusi tegangan sebelum runtuh total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan nilai rekayasa keuletan tinggi dalam memberi tanda deformasi terlihat dan meredistribusi tegangan sebelum runtuh total.</p>
  <h4>Poin bahasan</h4><p>Keamanan struktur baja ulet saat terjadi beban berlebih dibanding keruntuhan tiba-tiba keramik atau baja terlalu getas.</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off klasik: kekuatan sangat tinggi umumnya diikuti penurunan keuletan; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi konsekuensi bila komponen patah mendadak, 2) tetapkan syarat minimum %EL dalam spesifikasi pengadaan, 3) hindari memilih paduan terkeras jika daktilitas jatuh di bawah batas aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada struktur jembatan dan bangunan, kode desain mensyaratkan baja memiliki elongasi cukup agar mampu berdeformasi nyata dan memberi waktu evakuasi sebelum runtuh. Latihan: sebutkan dua keuntungan praktis memiliki %EL minimal 15–20% pada bejana tekan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan plastisitas struktur portal rangka bertingkat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan ketangguhan dan energi serap pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memandang keuletan sekadar sebagai sifat sisa yang tidak berguna selama komponen tidak boleh luluh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Ketangguhan dan Energi Serap pada Kurva Uji Tarik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi energi deformasi elastis (modulus resiliensi) dan energi total hingga putus (modulus ketangguhan) sebagai luas di bawah kurva tegangan-regangan.</p>
  <details>
  <summary><h3>A. Modulus Resiliensi (Ur): Energi Elastis Pulih Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung kapasitas material menyerap energi tanpa deformasi permanen dari luas segitiga daerah elastis linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas material menyerap energi tanpa deformasi permanen dari luas segitiga daerah elastis linier.</p>
  <h4>Poin bahasan</h4><p>Turunan U_r = ∫σ dε = σ_y² / (2E), satuan energi per volume (J/m³ atau MJ/m³), serta kriteria material pegas ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>U_r = 0,5 · σ_y · ε_y = σ_y² / (2·E) (syarat E lebih besar dari 0, perilaku linier elastis); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi σ_y dan E ke satuan sama (MPa), 2) hitung U_r = σ_y²/(2·E) dalam MJ/m³, 3) kalikan 1.000 untuk menyatakan dalam kJ/m³.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja (σ_y = 400 MPa, E = 207.000 MPa) memiliki U_r = 0,386 MJ/m³ (386,5 kJ/m³). Latihan: hitung U_r aluminium 6061-T6 (σ_y = 276 MPa, E = 69.000 MPa) (kunci: 0,552 MJ/m³ atau 552,0 kJ/m³).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengukur energi pulih sebelum luluh pada beban kuasi-statik.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memilih material pegas dan bantalan elastis pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira material paling kaku (E terbesar) selalu memiliki resiliensi paling tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Resiliensi Baja, Aluminium, dan Titanium</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan trade-off antara kekuatan luluh tinggi dan modulus elastisitas moderat untuk memaksimalkan energi elastis per satuan volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off antara kekuatan luluh tinggi dan modulus elastisitas moderat untuk memaksimalkan energi elastis per satuan volume.</p>
  <h4>Poin bahasan</h4><p>Mengapa titanium Ti-6Al-4V unggul jauh dalam resiliensi berkat kombinasi σ_y sangat tinggi (880 MPa) dan E moderat (114 GPa).</p>
  <h4>Definisi &amp; notasi</h4><p>U_r proporsional terhadap σ_y² dan berbanding terbalik terhadap E; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung rasio σ_y²/(2·E) tiap kandidat, 2) bandingkan dengan densitas bila aplikasi sensitif berat, 3) evaluasi harga dan kemudahan manufaktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada basis volume, Ti-6Al-4V menghasilkan U_r = 3,40 MJ/m³ — hampir 9 kali lebih tinggi dari baja karbon σ_y = 400 MPa (0,386 MJ/m³). Latihan: mengapa baja pegas diperkeras hingga σ_y di atas 1.200 MPa?</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya bahan baku dan kelelahan pegas siklus tinggi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi kuantitatif subbab 10A dalam seleksi awal material.</p>
  <h4>Kesalahan umum</h4><p>Memilih material hanya berdasarkan kekuatan luluh tanpa membagi dengan modulus E.</p>
  </details>
  <details>
  <summary><h3>C. Modulus Ketangguhan (Ut): Energi Total Hingga Putus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung dan menafsirkan luas total di bawah kurva tegangan-regangan rekayasa dari nol hingga regangan patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan luas total di bawah kurva tegangan-regangan rekayasa dari nol hingga regangan patah.</p>
  <h4>Poin bahasan</h4><p>Integral energi total U_t = ∫σ dε, mengapa kekuatan dan keuletan keduanya harus tinggi agar ketangguhan optimal.</p>
  <h4>Definisi &amp; notasi</h4><p>U_t = ∫σ dε dari 0 hingga ε_f (satuan MJ/m³); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bagi kurva menjadi beberapa segmen trapesium atau pakai pendekatan parabola/rata-rata, 2) jumlahkan seluruh luas Δε·σ_rata, 3) bandingkan antar-kelas material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan pendekatan trapesium 3 segmen, baja ulet kita (σ_y=400, UTS=620 pada ε=0,14, putus 480 pada ε=0,23) memiliki U_t sekitar 120,3 MJ/m³. Latihan: mengapa keramik dengan kekuatan tekan 1.000 MPa namun ε_f = 0,002 tetap sangat tidak tangguh?</p>
  <h4>Batas Cakupan</h4><p>Ketangguhan statik U_t berbeda secara metode dengan uji impak Charpy (Buku 06) dan K_Ic (Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data kekuatan (Bab 7) dan keuletan (Bab 9) menjadi metrik gabungan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan satuan energi per volume MJ/m³ dengan energi impak Joule dari uji Charpy.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Numerik Aturan Trapesium untuk Luas Kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan integrasi numerik sederhana langsung pada tabel data mentah mesin uji untuk menghitung U_t secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan integrasi numerik sederhana langsung pada tabel data mentah mesin uji untuk menghitung U_t secara akurat.</p>
  <h4>Poin bahasan</h4><p>Langkah penjumlahan segmen trapesium ΔA = 0,5·(σ_i + σ_{i+1})·(ε_{i+1} - ε_i) pada data spreadsheet.</p>
  <h4>Definisi &amp; notasi</h4><p>U_t ≈ Σ 0,5·(σ_i + σ_{i+1})·(ε_{i+1} - ε_i); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan regangan ε dalam satuan desimal (bukan persen!), 2) hitung luas tiap baris selang berurutan, 3) jumlahkan seluruh segmen dari baris pertama hingga titik putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: segmen antara (ε = 0,002, σ = 400 MPa) dan (ε = 0,05, σ = 510 MPa) menyumbang luas 0,5×910×0,048 = 21,84 MJ/m³. Latihan: hitung sumbangan segmen dari (ε=0,10, σ=580 MPa) ke (ε=0,14, σ=620 MPa) (kunci: 24,0 MJ/m³).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan kerapatan titik data yang cukup di sekitar lutut luluh agar kesalahan rendah.</p>
  <h4>Keterkaitan</h4><p>Menjadi keterampilan pengolahan data praktis pada laporan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi nilai persen elongasi dengan 100 sehingga luas kurva meleset 100 kali lebih besar.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Ketangguhan Statik dengan Ketangguhan Retak (Batas Buku)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan batas penggunaan U_t ketika komponen nyata mengandung retak awal atau beban kejut suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas penggunaan U_t ketika komponen nyata mengandung retak awal atau beban kejut suhu rendah.</p>
  <h4>Poin bahasan</h4><p>Mengapa material ber-U_t tinggi belum tentu tahan retak tajam pada laju pembebanan tinggi dan kapan K_Ic atau Charpy dibutuhkan.</p>
  <h4>Definisi &amp; notasi</h4><p>U_t (spesimen mulus kuasi-statik) vs Charpy (takik + impak) vs K_Ic (retak tajam); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa keberadaan takikan tajam, las, atau suhu dingin, 2) pakai U_t hanya sebagai penyaringan awal berbasis uji tarik, 3) lanjutkan ke Buku 06/07 untuk verifikasi retak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja jembatan yang lulus U_t besar di suhu ruang tetap harus lolos uji impak Charpy pada suhu operasi musim dingin agar terhindar dari patah getas. Latihan: sebutkan dua kondisi lapangan yang membuat U_t saja tidak memadai.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus intensitas tegangan K_Ic atau kurva transisi ulet-getas DBTT.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan terhadap Buku 06 dan Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai modulus ketangguhan tarik untuk memprediksi panjang retak kritis pesawat.</p>
  </details>
  <details>
  <summary><h3>F. Visualisasi Trade-Off: Kuat vs Liat vs Tangguh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan tiga profil material ekstrem (keramik keras-getas, baja ulet-kuat, polimer sangat lentur-lemah) untuk menanamkan intuisi desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga profil material ekstrem (keramik keras-getas, baja ulet-kuat, polimer sangat lentur-lemah) untuk menanamkan intuisi desain.</p>
  <h4>Poin bahasan</h4><p>Diagram kuadran luas di bawah kurva yang memperlihatkan bahwa puncak tinggi-sempit dan puncak rendah-lebar sama-sama dapat menghasilkan luas kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan optimal = kombinasi tinggi (σ) dan lebar (ε_f); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan tiga kurva pada skala sumbu sama, 2) tandai luas masing-masing secara visual, 3) identifikasi area yang hilang pada keramik dan pada karet lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural dengan σ tinggi dan ε besar mengungguli baik kaca (sangat kuat-getas) maupun karet alam (sangat lentur-lemah) dalam hal ketangguhan volume. Latihan: mengapa menaikkan kekerasan baja lewat kerja dingin berlebihan bisa menurunkan ketangguhannya?</p>
  <h4>Batas Cakupan</h4><p>Hanya berupa perbandingan konseptual pada skala suhu ruang.</p>
  <h4>Keterkaitan</h4><p>Merangkum inti seluruh Paruh Pertama (Bab 1–10) buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kata 'tangguh' dalam bahasa sehari-hari dengan 'keras' atau 'kuat'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hukum Hooke Tergeneralisasi dan Regangan Tiga Dimensi (Sekilas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep elastisitas linier satu sumbu ke kondisi dua dan tiga sumbu sederhana agar pembaca mampu menafsirkan efek Poisson silang pada pelat dan bejana.</p>
  <details>
  <summary><h3>A. Efek Regangan Silang pada Pembebanan Dua Sumbu (Biaxial)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung regangan total pada arah x dan y ketika pelat tipis menerima tegangan normal pada kedua sumbu sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung regangan total pada arah x dan y ketika pelat tipis menerima tegangan normal pada kedua sumbu sekaligus.</p>
  <h4>Poin bahasan</h4><p>Prinsip superposisi elastis linier: regangan pada satu sumbu merupakan hasil tarikan langsung dikurangi kontraksi Poisson dari sumbu tegak lurus.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_x = (σ_x - ν·σ_y) / E; ε_y = (σ_y - ν·σ_x) / E (syarat elastis isotropik, E lebih besar dari 0); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan kedua tegangan berada di daerah elastis linier, 2) tentukan tanda positif tarik dan negatif tekan, 3) substitusikan E dan ν ke persamaan superposisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja (E = 207 GPa, ν = 0,30) yang ditarik σ_x = 180 MPa dan σ_y = 90 MPa mengalami ε_x = (180 - 27)/207.000 = 0,000739 (739 με). Latihan: hitung ε_y pada pelat baja yang sama (kunci: 174 με).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis pelat lentur atau teori elastisitas penuh 3D.</p>
  <h4>Keterkaitan</h4><p>Menjadi perluasan langsung dari Hukum Hooke satu sumbu di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ε_x = σ_x/E sambil mengabaikan pengaruh kontraksi lateral dari σ_y.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Pembatasan Lateral dan Regangan Bidang (Plane Strain)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa dinding tebal yang terkekang ke samping terasa lebih kaku dibanding batang tipis bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa dinding tebal yang terkekang ke samping terasa lebih kaku dibanding batang tipis bebas.</p>
  <h4>Poin bahasan</h4><p>Syarat ε_z = 0 menghasilkan tegangan normal pengunci σ_z = ν(σ_x + σ_y) yang meningkatkan kekakuan efektif arah utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan efektif arah x dalam plane strain: E / (1 - ν²); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi apakah komponen sangat tebal atau terkekang penuh pada satu sumbu, 2) tetapkan ε_z = 0, 3) evaluasi tegangan reaksi lateral σ_z.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja dengan ν = 0,30, faktor 1/(1 - ν²) = 1,099 sehingga dinding terkekang terasa hampir 10% lebih kaku dibanding batang bebas. Latihan: hitung tegangan reaksi σ_z bila σ_x = 100 MPa dan σ_y = 0 dalam kondisi plane strain dengan ν = 0,30 (kunci: 30,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan parameter intensitas tegangan retak mode I pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Membantu memahami perbedaan perilaku spesimen tipis vs pelat tebal.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan σ_z bernilai nol hanya karena tidak ada gaya luar yang mendorong arah z.</p>
  </details>
  <details>
  <summary><h3>C. Dilatasi Volumetrik Elastis (ΔV/V0)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung perubahan volume kecil relatif pada elemen kubus elastis yang mengalami kombinasi tegangan normal tiga arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan volume kecil relatif pada elemen kubus elastis yang mengalami kombinasi tegangan normal tiga arah.</p>
  <h4>Poin bahasan</h4><p>Hubungan e = ε_x + ε_y + ε_z = [(1 - 2ν)/E]·(σ_x + σ_y + σ_z) dan perbandingannya dengan deformasi plastis volume tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV/V0 ≈ ε_x + ε_y + ε_z (berlaku untuk regangan kecil elastis); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jumlahkan tiga tegangan normal σ_x + σ_y + σ_z, 2) kalikan faktor (1 - 2ν)/E, 3) periksa apakah volume mengembang (positif) atau menyusut (negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang tarik baja uniaksial 200 MPa (E = 207 GPa, ν = 0,30) mengalami pengembangan volume ΔV/V0 = (0,4/207.000)×200 = 0,0386%. Latihan: berapa ΔV/V0 jika ν = 0,50 (material inkompresibel ideal)? (kunci: 0%).</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat untuk regangan sangat kecil sebelum batas luluh.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbedaan ekspansi elastis vs invariansi volume plastis pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira volume batang baja saat ditarik elastis tetap tepat nol perubahannya.</p>
  </details>
  <details>
  <summary><h3>D. Energi Regangan Elastis Spesifik pada Beban Kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperluas konsep modulus resiliensi Bab 10 ke kondisi tegangan tiga sumbu sederhana dalam kerangka elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas konsep modulus resiliensi Bab 10 ke kondisi tegangan tiga sumbu sederhana dalam kerangka elastis.</p>
  <h4>Poin bahasan</h4><p>Kontribusi kerja tiap pasangan tegangan-regangan u = 0,5·(σ_x·ε_x + σ_y·ε_y + σ_z·ε_z + τ_xy·γ_xy).</p>
  <h4>Definisi &amp; notasi</h4><p>u = 0,5·Σ(σ_i·ε_i) (satuan J/m³); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung semua komponen tegangan dan regangan yang saling berpasangan, 2) kalikan masing-masing pasangan lalu jumlahkan, 3) bagi dua untuk memperoleh rapat energi elastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elemen geser murni baja dengan τ = 80 MPa dan G = 79,6 GPa menyimpan energi elastis u = τ²/(2G) = 40,2 kJ/m³. Latihan: hitung energi elastis geser bila τ = 100 MPa pada aluminium G = 25,9 GPa (kunci: 193,1 kJ/m³).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan energi distorsi penuh untuk kriteria von Mises dirangkum di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 10 (resiliensi 1D) dengan teori luluh multiaxial Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kuadrat tegangan normal dan geser tanpa memakai konstanta E dan G yang tepat.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Regangan dengan Strain Gauge dan Roset (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan prinsip kerja foil strain gauge untuk mengukur regangan permukaan secara eksperimental pada komponen nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja foil strain gauge untuk mengukur regangan permukaan secara eksperimental pada komponen nyata.</p>
  <h4>Poin bahasan</h4><p>Hubungan perubahan hambatan listrik ΔR/R = GF·ε serta kegunaan roset tiga arah bila arah tegangan utama belum diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>GF = (ΔR/R) / ε (gauge factor khas foil logam ≈ 2,0); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tempelkan gauge searah sumbu ukur pada permukaan bersih, 2) baca ΔR/R melalui jembatan Wheatstone, 3) bagi dengan gauge factor GF untuk memperoleh regangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: foil gauge dengan GF = 2,05 dan hambatan awal 120 Ω yang berubah +0,123 Ω menunjukkan regangan ε = 0,00050 (500 με). Latihan: jika GF = 2,0 dan ΔR/R = 0,002, hitung regangan permukaan (kunci: 1.000 με).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi suhu rangkaian elektronik atau kalibrasi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana teori Bab 4 dan Bab 11 diuji di luar laboratorium tarik.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu gauge searah sumbu x pada pelat yang menerima torsi sehingga salah arah utama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sifat Mekanis Komparatif Lintas Kelas Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan profil kekuatan, kekakuan, keuletan, dan rasio sifat-terhadap-berat antara logam, keramik, polimer, dan komposit serat.</p>
  <details>
  <summary><h3>A. Kekuatan Spesifik dan Modulus Spesifik untuk Desain Ringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi efisiensi berat material menggunakan rasio E/ρ dan σ_y/ρ dalam pemilihan komponen otomotif maupun dirgantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi efisiensi berat material menggunakan rasio E/ρ dan σ_y/ρ dalam pemilihan komponen otomotif maupun dirgantara.</p>
  <h4>Poin bahasan</h4><p>Mengapa aluminium dan titanium sering mengalahkan baja pada komponen sensitif berat meski tegangan absolut baja kadang sebanding.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulus spesifik = E / ρ; kekuatan spesifik = σ_y / ρ (satuan konsisten); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil E, σ_y, dan densitas ρ tiap kandidat material, 2) hitung rasio E/ρ dan σ_y/ρ, 3) urutkan kandidat berdasarkan tujuan kekakuan vs kekuatan ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: modulus spesifik baja (207/7,85 = 26,4), aluminium (69/2,70 = 25,6), dan titanium (114/4,43 = 25,7) ternyata hampir sama, tetapi kekuatan spesifik Ti-6Al-4V (198,6) jauh melampaui baja lunak (51,0). Latihan: hitung kekuatan spesifik Al 6061-T6 (276 MPa, ρ = 2,70 Mg/m³) (kunci: 102,2 MPa·m³/Mg).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya bahan baku, kemudahan pengelasan, atau ketahanan korosi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan data mekanis Bab 4 dan Bab 7 dengan parameter densitas fisik.</p>
  <h4>Kesalahan umum</h4><p>Memilih titanium semata karena kekakuan spesifiknya tanpa menyadari nilainya setara baja.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Perilaku Tarik vs Tekan pada Keramik dan Besi Cor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan rasio kekuatan tekan yang jauh melampaui kekuatan tarik pada material getas yang mengandung pori atau serpih grafit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rasio kekuatan tekan yang jauh melampaui kekuatan tarik pada material getas yang mengandung pori atau serpih grafit.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas retak mikro saat ditarik (membuka retak) vs saat ditekan (menutup retak), sehingga keramik dan beton unggul di bawah beban tekan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: σ_c / σ_t bisa mencapai 5–15 kali lipat pada keramik/beton; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa sifat getas material, 2) evaluasi apakah aplikasi didominasi tekan atau tarik, 3) rancang geometri struktur agar beban tarik dipikul tulangan atau logam ulet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: besi cor kelabu memiliki kekuatan tarik hanya ~200 MPa namun kekuatan tekan dapat mencapai ~800 MPa karena serpih grafit bertindak sebagai pemusat tegangan saat ditarik. Latihan: mengapa uji lentur tiga titik (MOR) lebih sering dipakai untuk keramik daripada uji tarik langsung?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika retak statistik Weibull untuk keramik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan tekan Bab 2C dengan karakteristik kelas material.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data kekuatan tekan beton atau keramik untuk menghitung kapasitas tarik langsung.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Mekanis Polimer Rekayasa dan Elastomer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan perbedaan kekakuan, kekuatan, dan elongasi antara termoset, termoplastik semi-kristalin, dan elastomer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perbedaan kekakuan, kekuatan, dan elongasi antara termoset, termoplastik semi-kristalin, dan elastomer.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu transisi gelas (T_g) terhadap perubahan plastik dari kaku-getas menjadi lentur-kenyal serta perilaku viskoelastis awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang E khas: polimer 0,5–4 GPa, elastomer 0,001–0,05 GPa; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek posisi suhu kerja terhadap T_g polimer, 2) pisahkan data modulus jangka pendek vs jangka panjang (relaksasi), 3) pilih tipe polimer sesuai kebutuhan kekakuan atau peredaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: polietilena (HDPE) memiliki T_g jauh di bawah suhu ruang sehingga ulet dan mudah dilenturkan, sedangkan polistirena (PS) berada di bawah T_g sehingga kaku dan cenderung getas. Latihan: sebutkan mengapa karet ban bisa kembali ke bentuk semula setelah diregangkan 200%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model viskoelastisitas Maxwell atau creep polimer jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks material non-logam terhadap kurva Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sifat mekanis plastik selalu stabil pada rentang suhu lebar seperti baja.</p>
  </details>
  <details>
  <summary><h3>D. Komposit Matriks Polimer Diperkuat Serat (Pengantar Anisotropi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung perkiraan modulus longitudinal komposit serat searah menggunakan aturan campuran (Rule of Mixtures) sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkiraan modulus longitudinal komposit serat searah menggunakan aturan campuran (Rule of Mixtures) sederhana.</p>
  <h4>Poin bahasan</h4><p>Pembagian beban antara serat kaku-kuat dan matriks pengikat, serta ketergantungan drastis kekuatan pada arah serat (0° vs 90°).</p>
  <h4>Definisi &amp; notasi</h4><p>E_cl = E_f·V_f + E_m·V_m (dengan V_f + V_m = 1, arah sejajar serat); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan fraksi volume serat V_f dan matriks V_m = 1 - V_f, 2) pastikan satuan modulus sama, 3) hitung E_cl sebagai rata-rata berbobot arah serat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komposit epoksi (E_m = 3,5 GPa) dengan 60% volume serat kaca E-glass (E_f = 72 GPa) mencapai E_cl = 44,6 GPa pada arah serat. Latihan: hitung E_cl bila V_f = 0,50 dengan serat karbon E_f = 230 GPa dan epoksi 3,5 GPa (kunci: 116,8 GPa).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk estimasi arah longitudinal serat kontinu; perhitungan delaminasi dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara mengatasi keterbatasan polimer murni menggunakan konsep Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus E_cl arah serat sejajar untuk memprediksi kekakuan komposit arah melintang 90°.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Peta Pemilihan Ashby (Kekuatan vs Densitas / Modulus)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan konsep grafik log-log Ashby untuk membandingkan rentang properti seluruh kelas material secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan konsep grafik log-log Ashby untuk membandingkan rentang properti seluruh kelas material secara cepat.</p>
  <h4>Poin bahasan</h4><p>Cara membaca klaster logam, keramik, polimer, dan busa serta garis indeks performa material untuk desain batang tarik ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks batang tarik ringan: maksimalkan σ_y/ρ atau E/ρ; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan sumbu sifat yang ingin dioptimasi pada peta Ashby, 2) gambarkan garis batas syarat minimum, 3) identifikasi klaster kelas material yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bingkai pesawat yang menuntut modulus tinggi pada massa minimum, komposit karbon dan paduan aluminium/titanium mendominasi sudut kiri atas peta E vs ρ. Latihan: klaster material apa yang terletak di area modulus terendah dan densitas sangat kecil?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perangkat lunak pemilihan material komersial spesifik.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh perbandingan lintas kelas pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan dari satu nilai rata-rata klaster tanpa memeriksa sebaran rentang paduannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Konsep Faktor Keamanan dan Tegangan Izin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menerjemahkan data sifat mekanis material menjadi tegangan izin kerja agar komponen aman terhadap ketidakpastian beban, geometri, dan mutu bahan.</p>
  <details>
  <summary><h3>A. Definisi Faktor Keamanan (SF) dan Tegangan Izin (σ_allow)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung tegangan izin desain berbasis kekuatan luluh untuk material ulet atau UTS untuk material getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan izin desain berbasis kekuatan luluh untuk material ulet atau UTS untuk material getas.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pendekatan N = σ_y/σ_allow (ulet) vs N = UTS/σ_allow (getas) serta rentang umum SF 1,25–4,0 sesuai risiko aplikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_allow = σ_y / SF (ulet) atau UTS / SF (getas); syarat SF lebih besar dari 1; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan sifat dominan material (ulet atau getas), 2) pilih faktor keamanan sesuai tingkat risiko dan kepastian data, 3) bagi kekuatan acuan dengan SF untuk mendapat σ_allow.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja ulet dengan σ_y = 400 MPa dan SF = 2,0 memiliki tegangan izin σ_allow = 200,0 MPa. Latihan: hitung tegangan izin besi cor getas (UTS = 210 MPa) bila digunakan SF = 3,5 (kunci: 60,0 MPa).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan SF resmi untuk gedung/pesawat/bejana tekan mengikuti kode desain mengikat (ASME, SNI, AISC).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data hasil uji tarik Bab 7 dengan ukuran aman komponen di lapangan.</p>
  <h4>Kesalahan umum</h4><p>Memakai SF sangat besar secara membabi buta hingga komponen menjadi terlalu berat dan mahal.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Diameter Minimum Batang dan Pin dari Tegangan Izin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang dimensi penampang komponen tarik atau geser langsung berdasarkan gaya kerja dan tegangan izin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang dimensi penampang komponen tarik atau geser langsung berdasarkan gaya kerja dan tegangan izin.</p>
  <h4>Poin bahasan</h4><p>Alur terbalik dari σ_allow = F/A_req menuju A_req = F/σ_allow dan diameter bulat minimum d_req = √(4·A_req/π).</p>
  <h4>Definisi &amp; notasi</h4><p>A_req = F / σ_allow; d_req = √(4·A_req / π) (syarat σ_allow lebih besar dari 0); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi gaya desain ke Newton, 2) bagi dengan σ_allow dalam MPa untuk mendapat A_req (mm²), 3) hitung d_req lalu bulatkan ke atas ke ukuran standar pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang tarik baja (σ_allow = 200,0 MPa) memikul beban 120 kN membutuhkan A_req = 600,0 mm² atau d_req = 27,64 mm (dipilih stok bulat Ø28 mm atau Ø30 mm). Latihan: hitung d_req untuk beban 50 kN dengan σ_allow = 125 MPa (kunci: 22,57 mm → pilih ≥24 mm).</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup pembesaran penampang akibat lubang ulir, korosi, atau lendutan maksimum.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 2 dan Bab 3 ke dalam keputusan ukuran desain nyata.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke bawah diameter hasil perhitungan dari 27,64 mm ke 26 mm sehingga SF turun di bawah target.</p>
  </details>
  <details>
  <summary><h3>C. Sumber Ketidakpastian yang Menentukan Besarnya SF</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis faktor-faktor teknis yang menuntut nilai SF lebih tinggi atau mengizinkan SF lebih ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis faktor-faktor teknis yang menuntut nilai SF lebih tinggi atau mengizinkan SF lebih ketat.</p>
  <h4>Poin bahasan</h4><p>Variasi beban dinamis tak terduga, toleransi manufaktur, sebaran mutu batch material, efek korosi/lingkungan, dan konsekuensi kegagalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan kualitatif Pugsley/pertimbangan risiko rekayasa; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nilai kepastian beban luar, 2) nilai keandalan data material dan inspeksi NDT, 3) nilai dampak ekonomi dan keselamatan nyawa jika terjadi kegagalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: industri dirgantara memakai SF kecil (~1,5) karena beban diukur ketat dan mutu material diverifikasi penuh, sementara alat angkat tambang memakai SF tinggi (4–6) karena risiko beban kejut. Latihan: sebutkan tiga kondisi yang mengharuskan Anda menaikkan SF.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode keandalan probabilistik First-Order Reliability Method (FORM).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan rasional di balik angka SF pada subbab 13A.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu angka SF universal (mis. 2,0) cocok untuk segala jenis mesin dan lingkungan.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Tegangan Izin (ASD) vs Faktor Beban dan Ketahanan (LRFD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali perbedaan filosofi desain tegangan izin tunggal (ASD) dibanding faktor terpisah pada beban dan tahanan (LRFD).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan filosofi desain tegangan izin tunggal (ASD) dibanding faktor terpisah pada beban dan tahanan (LRFD).</p>
  <h4>Poin bahasan</h4><p>Mengapa kode struktural modern memisahkan ketidakpastian beban (γ_L &gt; 1) dari ketidakpastian material (φ &lt; 1).</p>
  <h4>Definisi &amp; notasi</h4><p>φ·R_n ≥ γ_D·D + γ_L·L (prinsip dasar LRFD); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali filosofi kode yang diwajibkan proyek, 2) pada ASD bagi kekuatan dengan SF tunggal, 3) pada LRFD kalikan beban mati/hidup dengan faktor pengali dan kurangi tahanan nominal dengan φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beban hidup yang tidak pasti diberi faktor pengali lebih besar (1,6) daripada beban mati berat sendiri struktur (1,2) pada konstruksi baja. Latihan: sebutkan satu keunggulan LRFD dibanding SF tunggal ASD.</p>
  <h4>Batas Cakupan</h4><p>Tidak memaparkan tabel faktor beban SNI/ASCE secara penuh.</p>
  <h4>Keterkaitan</h4><p>Memberi jembatan pemahaman dari buku material ke kuliah mekanika struktur.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan faktor beban LRFD sekaligus membagi lagi dengan SF ASD sehingga desain ganda.</p>
  </details>
  <details>
  <summary><h3>E. Margin of Safety (MoS) dan Pengecekan Ulang Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung margin keamanan sebagai ukuran cepat seberapa jauh desain aktual berada di atas batas minimum yang disyaratkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung margin keamanan sebagai ukuran cepat seberapa jauh desain aktual berada di atas batas minimum yang disyaratkan.</p>
  <h4>Poin bahasan</h4><p>Definisi MoS = (SF_aktual / SF_target) - 1; nilai positif atau nol berarti aman, nilai negatif berarti gagal memenuhi kriteria.</p>
  <h4>Definisi &amp; notasi</h4><p>MoS = (σ_y / (σ_kerja · SF_target)) - 1; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung tegangan kerja aktual pada ukuran stok yang dipilih, 2) bandingkan dengan σ_allow, 3) evaluasi persentase MoS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang Ø28 mm (A = 615,8 mm²) memikul 120 kN memiliki σ_kerja = 194,9 MPa; dibanding σ_allow = 200 MPa diperoleh MoS = +2,6%. Latihan: hitung MoS bila batang Ø30 mm (706,9 mm²) memikul beban sama dengan σ_allow = 200 MPa (kunci: +17,8%).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk verifikasi mode kegagalan aksial sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus perhitungan ukuran pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan MoS positif saat tegangan kerja melebihi tegangan izin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Variabilitas Data Mekanis dan Pengantar Statistik Mutu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan mengapa hasil uji tarik tidak pernah berupa satu angka mutlak serta bagaimana melaporkan rata-rata, simpangan baku, dan nilai minimum terjamin.</p>
  <details>
  <summary><h3>A. Sumber Sebaran Hasil Uji Mekanis antar-Spesimen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi faktor material dan faktor pengujian yang menyebabkan perbedaan hasil uji tarik pada baja dari batch yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi faktor material dan faktor pengujian yang menyebabkan perbedaan hasil uji tarik pada baja dari batch yang sama.</p>
  <h4>Poin bahasan</h4><p>Variasi komposisi lokal, ukuran butir, cacat mikro inklusi, presisi pengukuran diameter, serta kelurusan pemasangan penjepit.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat acak vs galat sistematik (bias) dalam pengukuran sifat mekanis; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kelompokkan sumber variasi ke kategori bahan, geometri, atau mesin, 2) periksa apakah nilai menyimpang acak atau selalu ke satu arah, 3) gunakan minimal 3–5 spesimen uji per kondisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika rahang cekam tidak segaris (misalignment), spesimen getas menerima lentur tambahan sehingga selalu menghasilkan UTS lebih rendah secara sistematik. Latihan: sebutkan dua faktor internal material yang menyumbang sebaran data kekuatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit kalibrasi ISO 17025 laboratorium (rumpun Pengujian).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pelaporan nilai statistik untuk desain Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu hasil uji spesimen tunggal untuk meluluskan ribuan unit produksi.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Rata-Rata (Mean), Simpangan Baku, dan Koefisien Variasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengolah sekelompok hasil uji tarik menjadi ukuran pemusatan dan penyebaran data yang dapat dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengolah sekelompok hasil uji tarik menjadi ukuran pemusatan dan penyebaran data yang dapat dibandingkan.</p>
  <h4>Poin bahasan</h4><p>Rumus rata-rata sampel x̄, simpangan baku sampel s, dan koefisien variasi CV = (s/x̄)×100% sebagai indikator konsistensi mutu.</p>
  <h4>Definisi &amp; notasi</h4><p>s = √[Σ(x_i - x̄)² / (n - 1)] (syarat n ≥ 2); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung nilai rata-rata sampel x̄, 2) jumlahkan kuadrat selisih tiap data terhadap x̄, 3) bagi (n-1) lalu akar kuadratkan untuk memperoleh s dan CV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 spesimen aluminium menghasilkan σ_y = [272, 278, 275, 281, 274] MPa; diperoleh rata-rata x̄ = 276,0 MPa, simpangan baku s = 3,54 MPa, dan CV = 1,28%. Latihan: hitung rata-rata dan rentang data UTS baja [610, 622, 618, 630] MPa (kunci: 620 MPa; rentang 20 MPa).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada statistik deskriptif dasar; uji hipotesis ANOVA di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kualitas pembacaan laporan uji tarik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai pembagi n (populasi) pada sampel sangat kecil n=3–5 sehingga meremehkan simpangan baku.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Rata-Rata (Typical) vs Nilai Minimum Terjamin (Guaranteed Min)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan angka 'typical' katalog pemasok dari nilai minimum standar spesifikasi (ASTM/SNI) yang wajib dipakai dalam desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan angka 'typical' katalog pemasok dari nilai minimum standar spesifikasi (ASTM/SNI) yang wajib dipakai dalam desain.</p>
  <h4>Poin bahasan</h4><p>Alasan menggunakan rata-rata untuk desain berisiko tinggi berarti sekitar separuh komponen berpotensi berada di bawah angka desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan konservatif: σ_desain ≤ x̄ - k·s (mis. basis B/A atau minimum standar); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa label kolom datasheet ('typical' vs 'minimum'), 2) selalu utamakan nilai minimum tersertifikasi untuk hitungan SF, 3) gunakan nilai typical hanya untuk perbandingan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural ASTM A36 memiliki σ_y minimum terjamin 250 MPa meskipun hasil uji tipikal pabrik sering berada di kisaran 290–320 MPa. Latihan: mengapa desainer jembatan tidak boleh memakai 310 MPa sebagai dasar desain A36?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan faktor toleransi statistik MMPDS A-basis/B-basis secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data statistik Bab 14 dengan pemilihan σ_y pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai tipikal tertinggi dari brosur pemasok sebagai batas aman struktur.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Sebaran Kekuatan Logam Ulet vs Keramik Getas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara kualitatif mengapa CV kekuatan logam ulet jauh lebih kecil (~1–5%) dibanding keramik getas (~10–25%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif mengapa CV kekuatan logam ulet jauh lebih kecil (~1–5%) dibanding keramik getas (~10–25%).</p>
  <h4>Poin bahasan</h4><p>Peran ukuran cacat terburuk (teori mata rantai terlemah) pada material getas dibanding pemerataan tegangan lokal pada logam ulet.</p>
  <h4>Definisi &amp; notasi</h4><p>Logam ulet cenderung simetris normal; keramik getas mengikuti distribusi Weibull; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali kelas material saat membaca laporan uji, 2) perhatikan nilai CV; bila besar pada keramik, gunakan SF lebih tinggi, 3) rujuk modul Weibull pada studi lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaca arsitektur dari lembar produksi yang sama dapat pecah pada rentang tegangan tarik sangat lebar akibat variasi mikrogoresan permukaan yang tak kasatmata. Latihan: mengapa logam ulet lebih toleran terhadap cacat kecil daripada keramik?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi distribusi kumulatif Weibull dua-parameter.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kembali mengapa SF besi cor/keramik di Bab 13A lebih besar dari baja.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kurva lonceng normal simetris untuk meramal batas bawah kaca tipis tanpa catatan.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan Ketidakpastian dan Angka Penting yang Jujur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan aturan praktis pembulatan angka penting saat melaporkan hasil uji maupun perhitungan desain mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan praktis pembulatan angka penting saat melaporkan hasil uji maupun perhitungan desain mekanis.</p>
  <h4>Poin bahasan</h4><p>Menghindari presisi semu seperti menulis σ_y = 401,84729 MPa saat resolusi ekstensometer dan alat ukur hanya mendukung 3 angka penting.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi umum laporan: σ_y &amp; UTS dibulatkan ke 1 MPa (atau 3 angka penting); %EL ke 0,5% atau 1%; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) simpan angka penuh selama perhitungan antara di Python/kalkulator, 2) identifikasi input yang paling kasar ketelitiannya, 3) bulatkan hasil akhir secara wajar sesuai ketelitian alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika gaya diukur hingga 0,1 kN dan diameter hingga 0,05 mm, pelaporan tegangan 194,3 MPa atau 194 MPa wajar, bukan 194,28419 MPa. Latihan: berapa angka penting paling wajar untuk melaporkan modulus E hasil regresi laboratorium dasar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan anggaran ketidakpastian penuh GUM ISO/IEC 98.</p>
  <h4>Keterkaitan</h4><p>Menutup prinsip ketelitian data sebelum masuk ke protokol uji tarik Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan angka antara terlalu cepat di tengah perhitungan sehingga galat menumpuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Uji Tarik Standar: ASTM E8 / E8M dan ISO 6892-1 (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan panduan ringkas pelaksanaan uji tarik standar logam, geometri spesimen, pemasangan alat ukur, serta cara memverifikasi laporan hasil uji tanpa masuk ke akreditasi laboratorium.</p>
  <details>
  <summary><h3>A. Geometri Spesimen Uji Tarik Standar (Batang Bulat vs Pelat Datar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali dimensi utama spesimen tipe tulang anjing (dog-bone) menurut ASTM E8/E8M dan ISO 6892-1 serta fungsi radius transisi bahu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dimensi utama spesimen tipe tulang anjing (dog-bone) menurut ASTM E8/E8M dan ISO 6892-1 serta fungsi radius transisi bahu.</p>
  <h4>Poin bahasan</h4><p>Tujuan penampang tengah paralel lebih kecil agar patah terjadi di dalam panjang ukur L0, bukan di rahang penjepit.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesimen bulat standar ASTM E8: d0 = 12,5 mm, L0 = 50 mm (4·d0); ISO 6892-1 proporsional: L0 = 5,65·√A0; rujukan ASTM E8 &amp; Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih tipe spesimen sesuai bentuk produk bahan baku (batang, pelat, pipa), 2) pastikan kekasaran permukaan halus bebas goresan melintang, 3) tandai panjang ukur L0 dengan akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesimen pelat tipis 3 mm tidak dapat dibubut bulat sehingga digunakan spesimen datar sub-size ASTM E8 lebar ukur 12,5 mm. Latihan: mengapa radius filet di bahu spesimen tidak boleh dibuat siku tajam?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail toleransi permesinan CNC seluruh sub-ukuran lampiran ASTM E8.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal-usul geometri spesimen d0 = 12,8 mm, L0 = 50 mm pada latihan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menguji sebatang kawat atau pelat lurus seragam tanpa mempersempit zona ukur sehingga putus di jepitan.</p>
  </details>
  <details>
  <summary><h3>B. Komponen Utama Mesin Uji Universal (UTM) dan Ekstensometer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali fungsi rangka kaku, crosshead gerak, load cell pengukur gaya, rahang cekam (grips), dan ekstensometer pengukur regangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali fungsi rangka kaku, crosshead gerak, load cell pengukur gaya, rahang cekam (grips), dan ekstensometer pengukur regangan.</p>
  <h4>Poin bahasan</h4><p>Mengapa perpindahan crosshead mesin tidak boleh langsung dipakai untuk menghitung modulus Young E karena adanya kelenturan rangka mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan mesin (machine compliance): ΔL_mesin = ΔL_spesimen + ΔL_rangka; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pasang spesimen lurus segaris sumbu beban, 2) jepit ekstensometer langsung pada bagian paralel L0, 3) lepaskan ekstensometer sebelum patah (bila tipe kontak) agar sensor tidak rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika E dihitung dari gerak crosshead tanpa ekstensometer, nilai E baja bisa tampak anjlok dari 207 GPa menjadi hanya 80–120 GPa akibat elastisitas rangka dan slip rahang. Latihan: kapan ekstensometer kontak harus dilepas saat pengujian logam ulet?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kalibrasi sel beban atau standar ASTM E4 (rumpun Pengujian).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keandalan data regangan untuk perhitungan Bab 4 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai E dari data jarak tempuh crosshead mesin tanpa koreksi compliance.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Kecepatan Pengujian dan Kontrol Laju (Mode Tegangan vs Regangan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan pentingnya menjaga laju pengujian dalam batas standar kuasi-statik agar kekuatan luluh tidak melonjak semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pentingnya menjaga laju pengujian dalam batas standar kuasi-statik agar kekuatan luluh tidak melonjak semu.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kecepatan pengujian di daerah elastis (mis. 0,00025 s⁻¹ atau kontrol laju tegangan) vs daerah pasca-luluh menuju putus.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang laju regangan kuasi-statik ISO 6892-1 Metode A/B; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) atur laju lambat di daerah elastis hingga penentuan Rp0,2 agar ekstensometer akurat, 2) laju boleh dinaikkan terkendali setelah luluh, 3) catat laju uji di lembar laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan kecepatan penarikan sepuluh kali lipat di atas spesifikasi dapat menaikkan angka kekuatan luluh terukur pada beberapa baja lunak dan membuat laporan tidak sah untuk sertifikasi. Latihan: mengapa laju uji harus dicatat pada laporan hasil uji?</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci kode pemrograman PID mesin servo-hidrolik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan sensitivitas laju regangan di Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menarik spesimen secepat mungkin demi menghemat waktu antrean uji di laboratorium.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Validitas Patahan di Dalam Panjang Ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan apakah hasil pengujian sah secara geometri berdasarkan lokasi patahan terhadap tanda panjang ukur L0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah hasil pengujian sah secara geometri berdasarkan lokasi patahan terhadap tanda panjang ukur L0.</p>
  <h4>Poin bahasan</h4><p>Mengapa patahan di luar garis tanda atau dekat bahu membuat nilai %EL tidak valid dan mengharuskan pengujian ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat validitas: patahan idealnya berada di sepertiga tengah panjang ukur L0; rujukan ASTM E8 &amp; Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa lokasi putus setelah spesimen dilepas, 2) bila putus di luar tanda atau dalam jarak kurang dari seperempat L0 dari bahu, tandai sebagai cacat uji, 3) ulangi uji dengan spesimen cadangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesimen yang patah tepat di ujung penjepit rahang akibat cekam terlalu kasar harus dibuang datanya untuk perhitungan UTS dan %EL karena adanya tegangan kontak lokal. Latihan: apa tindakan tepat jika satu dari tiga spesimen patah di luar garis ukur?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengecualian penempatan garis ukur alternatif metode pembagian segmen ASTM E8.</p>
  <h4>Keterkaitan</h4><p>Menjamin kualitas data mentah sebelum masuk ke pengolahan statistik Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan data spesimen yang putus di dalam rahang jepitan ke dalam nilai rata-rata mutu.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Sertifikat Uji Pabrik (Mill Test Certificate / MTC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengekstrak informasi inti dari dokumen MTC baja untuk memastikan material memenuhi spesifikasi pesanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak informasi inti dari dokumen MTC baja untuk memastikan material memenuhi spesifikasi pesanan.</p>
  <h4>Poin bahasan</h4><p>Cara memeriksa nomor heat/batch, standar produk, komposisi kimia, σ_y (Rp0,2), UTS (Rm), dan %EL terhadap syarat kontrak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian minimum: nilai uji MTC ≥ syarat standar produk; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cocokkan nomor heat di MTC dengan stempel fisik material di gudang, 2) cek standar uji (ASTM E8/ISO 6892-1), 3) bandingkan tiap nilai mekanis terhadap ambang minimum pesanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MTC baja menyatakan Rp0,2 = 385 MPa, Rm = 540 MPa, %EL = 26% untuk pesanan yang mensyaratkan minimum 355/490/22%; lot dinyatakan lolos penerimaan mekanis. Latihan: sebutkan dua tanda ketidaksesuaian pada MTC yang wajib membuat Anda menahan penggunaan material.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas verifikasi hukum tanda tangan digital atau akreditasi ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan industri langsung dari seluruh isi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menerima pengiriman baja hanya karena nama grade di surat jalan sesuai tanpa membaca angka MTC.</p>
  </details>
  <details>
  <summary><h3>F. Batas Prosedur Standar: Hal yang Ditinggalkan untuk Laboratorium Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum pemisahan antara pemahaman pengguna data (insinyur mesin) dan kompetensi manajer mutu laboratorium terakreditasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pemisahan antara pemahaman pengguna data (insinyur mesin) dan kompetensi manajer mutu laboratorium terakreditasi.</p>
  <h4>Poin bahasan</h4><p>Aspek yang di luar cakupan buku ini: kalibrasi load cell tahunan, uji banding antar-laboratorium, validasi perangkat lunak akuisisi, dan akreditasi ISO 17025.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan peran: insinyur desain vs laboratorium pengujian terakreditasi; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pahami cara kerja uji tarik agar kritis membaca laporan, 2) pastikan penyedia uji memiliki ruang lingkup kalibrasi resmi, 3) serahkan urusan audit teknis alat ke rumpun Pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila nilai E suatu laporan menyimpang jauh dari 207 GPa untuk baja standar, insinyur cukup meminta verifikasi laporan dan status kalibrasi ke laboratorium tanpa membongkar sendiri sensor. Latihan: sebutkan dua topik manajemen laboratorium yang tidak dibahas di buku ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur audit internal ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang batas cakupan terhadap rumpun Pengujian Material dan Analisis Kegagalan.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengklaim validitas hukum hasil uji dari mesin yang tidak pernah dikalibrasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Perhitungan Terpadu Uji Tarik ke Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh rumus penting dari Bab 2–15 ke dalam alur penyelesaian studi kasus komponen nyata dari data mentah hingga pemilihan dimensi.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Analisis Lengkap Spesimen Baja Silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengerjakan satu alur utuh dari data diameter, panjang ukur, dan titik beban untuk menghasilkan seluruh tabel parameter mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan satu alur utuh dari data diameter, panjang ukur, dan titik beban untuk menghasilkan seluruh tabel parameter mekanis.</p>
  <h4>Poin bahasan</h4><p>Verifikasi berurutan A0, E, σ_y, UTS, F_y, F_maks, %EL, %RA, U_r, serta σ_T dan ε_T di puncak UTS.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu set contoh terintegrasi dengan konsistensi satuan N, mm, MPa, dan MJ/m³; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung A0 dari diameter awal, 2) konversi gaya luluh dan puncak ke tegangan, 3) hitung daktilitas dan energi elastis pulih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesimen baja d0 = 10,0 mm (A0 = 78,54 mm²), L0 = 50,0 mm, F_y = 27,5 kN, F_maks = 43,2 kN, L_f = 62,0 mm memberi σ_y = 350,1 MPa, UTS = 550,0 MPa, dan %EL = 24,0%. Latihan: hitung rasio Y/T dan U_r (jika E = 200 GPa) spesimen ini (kunci: Y/T = 0,64; U_r = 306,4 kJ/m³).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan angka ideal tanpa koreksi cacat uji atau konsentrasi tegangan.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan seluruh alat hitung Bab 2–10 secara simultan.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai beban luluh dari satu spesimen dengan luas awal dari ukuran nominal katalog.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Evaluasi Sambungan Tarik Pelat Berbaut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi keamanan pelat tarik baja dan baut penghubung secara bersamaan terhadap tarik aksial dan geser langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keamanan pelat tarik baja dan baut penghubung secara bersamaan terhadap tarik aksial dan geser langsung.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan ganda mode kegagalan: tarik pada luas bersih pelat (setelah dikurangi lubang) dan geser tunggal/ganda pada pin baut.</p>
  <h4>Definisi &amp; notasi</h4><p>F_aman = min(F_tarik,pelat, F_geser,baut); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung luas bersih pelat A_net = (w - d_lubang)·t, 2) cek tegangan tarik pelat terhadap σ_allow, 3) cek tegangan geser baut terhadap τ_allow (biasanya ~0,5–0,6·σ_allow).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat lebar 50 mm, tebal 6 mm, lubang 12 mm memiliki A_net = 228 mm²; pada gaya 30 kN tegangan tarik pelat adalah 131,6 MPa, sementara baut d = 12 mm geser tunggal (113,1 mm²) mengalami τ = 265,3 MPa (baut kritis!). Latihan: bagaimana tegangan baut berubah jika sambungan diubah menjadi geser ganda? (kunci: turun menjadi 132,6 MPa).</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup tegangan tumpu dinding lubang (bearing) dan sobek ujung pelat.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2, Bab 3, dan Bab 13 ke dalam komponen rakitan nyata.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek kekuatan pelat tanpa mengecek kapasitas geser baut yang menyambungkannya.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Seleksi Antara Baja Karbon dan Aluminium 6061-T6</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan dua kandidat material nyata untuk batang tarik ringan dengan batas tegangan luluh dan batas perpanjangan elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua kandidat material nyata untuk batang tarik ringan dengan batas tegangan luluh dan batas perpanjangan elastis.</p>
  <h4>Poin bahasan</h4><p>Evaluasi berat total batang (ρ·A·L) ketika desain dikendalikan oleh kekuatan vs ketika desain dikendalikan oleh kekakuan/lendutan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Kendali kekuatan: m ∝ ρ/σ_allow; kendali kekakuan: m ∝ ρ/E; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung luas penampang minimum untuk batas kekuatan bagi tiap bahan, 2) hitung perpanjangan elastis ΔL = F·L/(A·E), 3) perbesar luas bila ΔL melebihi syarat, lalu bandingkan massa total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk F = 60 kN panjang 1 m dengan SF = 2, baja (σ_y=400, E=207, ρ=7,85) perlu 300 mm² (massa 2,36 kg, ΔL = 0,97 mm), sedangkan Al 6061-T6 (σ_y=276, E=69, ρ=2,70) perlu 435 mm² (massa 1,17 kg, ΔL = 2,00 mm). Latihan: jika syarat ΔL maksimal 1,0 mm, berapa luas baru aluminium yang diperlukan? (kunci: 870 mm², massa 2,35 kg!).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya pengelasan, anodizing, atau ketersediaan profil.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana syarat kekakuan dapat membalikkan keputusan desain ringan.</p>
  <h4>Kesalahan umum</h4><p>Memilih aluminium karena separuh berat baja tanpa memeriksa apakah pemanjangan elastisnya melampaui batas mesin.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Interpretasi Penurunan Kurva Saat Beban Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mendiagnosis perubahan sifat mekanis komponen setelah mengalami satu kali kejadian beban berlebih hingga masuk ke daerah plastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis perubahan sifat mekanis komponen setelah mengalami satu kali kejadian beban berlebih hingga masuk ke daerah plastis.</p>
  <h4>Poin bahasan</h4><p>Pemulihan elastis sejajar kemiringan E saat beban dilepas, terbentuknya regangan permanen (set), serta efek kenaikan σ_y semu saat dibebani ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_permanen = ε_total - σ_beban / E; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung regangan elastis pulih σ_beban/E, 2) kurangkan dari regangan total puncak untuk menemukan perubahan panjang permanen, 3) catat σ_y baru telah naik namun sisa keuletan telah berkurang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja E = 207 GPa yang ditarik hingga σ = 480 MPa dan ε_total = 0,040 akan pulih elastis sebesar 0,00232 saat dilepas, menyisakan regangan permanen 3,77%. Latihan: jika panjang awal 100 mm, berapa panjang akhir permanen batang tersebut setelah beban dilepas? (kunci: 103,77 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek Bauschinger saat beban dibalik arah dari tarik ke tekan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip pengerasan regangan Bab 6 dengan pemulihan elastis Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira komponen yang sudah bengkok permanen akan memiliki nilai modulus E yang berubah drastis.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus 5: Pemeriksaan Cepat Klaim Pemasok Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melatih kemampuan mendeteksi anomali fisik atau inkonsistensi angka pada brosur pemasok atau laporan uji yang meragukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kemampuan mendeteksi anomali fisik atau inkonsistensi angka pada brosur pemasok atau laporan uji yang meragukan.</p>
  <h4>Poin bahasan</h4><p>Pengecekan kewajaran: σ_y vs UTS, rentang E sesuai unsur utama, satuan MPa vs ksi, dan hubungan antara %EL dan %RA.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konsistensi cepat: E baja 190–215 GPa; E Al 68–73 GPa; σ_y ≤ UTS; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa modulus E terhadap basis logam utama, 2) pastikan rasio Y/T kurang dari 1, 3) cek apakah keuletan selaras dengan tingkat kekuatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: klaim 'paduan aluminium cor berkekuatan luluh 450 MPa dengan modulus E = 190 GPa dan %EL = 40%' jelas tidak mungkin secara fisik karena E aluminium selalu dekat 69 GPa. Latihan: audit klaim 'baja struktural E = 205 GPa, σ_y = 355 MPa, UTS = 320 MPa' (kunci: mustahil karena σ_y &gt; UTS).</p>
  <h4>Batas Cakupan</h4><p>Merupakan penyaringan kewajaran teknis, bukan pengganti uji laboratorium resmi.</p>
  <h4>Keterkaitan</h4><p>Memadukan pemahaman dasar Bab 1–15 sebagai filter rekayasa praktis.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka tabel hasil salin-tempel yang salah satuan atau tertukar baris tanpa verifikasi silang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengantar Teori Kegagalan Luluh Multiaxial (Tresca &amp; von Mises)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara membandingkan kombinasi tegangan 2D/3D terhadap satu angka kekuatan luluh hasil uji tarik uniaksial menggunakan kriteria Tresca dan von Mises.</p>
  <details>
  <summary><h3>A. Mengapa Diperlukan Teori Kegagalan untuk Beban Kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan keterbatasan membandingkan masing-masing komponen tegangan sendiri-sendiri terhadap σ_y saat poros menerima torsi dan tarik bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan membandingkan masing-masing komponen tegangan sendiri-sendiri terhadap σ_y saat poros menerima torsi dan tarik bersamaan.</p>
  <h4>Poin bahasan</h4><p>Konsep tegangan ekivalen yang menyederhanakan keadaan tegangan multiaxial menjadi satu skalar pembanding terhadap data uji tarik.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat aman luluh: σ_ekivalen ≤ σ_y / SF; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kumpulkan komponen tegangan normal dan geser pada titik kritis, 2) hitung tegangan utama σ_1, σ_2, σ_3 bila diperlukan, 3) masukkan ke rumus Tresca atau von Mises.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah poros baja (σ_y = 400 MPa) yang menerima tarik 250 MPa dan torsi menghasilkan geser 180 MPa bisa saja luluh meskipun masing-masing angka terlihat di bawah 400 MPa. Latihan: mengapa perbandingan σ_x ≤ σ_y saja tidak aman saat ada torsi besar?</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kriteria luluh material ulet statik; kriteria Mohr-Coulomb getas diulas singkat di 17D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tegangan geser torsi Bab 3 dengan kekuatan luluh uniaksial Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi keamanan poros kombinasi hanya dengan melihat tegangan tarik terbesar tanpa menghitung geser.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria Tegangan Geser Maksimum (Tresca)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung faktor keamanan luluh dengan kriteria Tresca yang konservatif dan mudah dihitung dari tegangan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor keamanan luluh dengan kriteria Tresca yang konservatif dan mudah dihitung dari tegangan utama.</p>
  <h4>Poin bahasan</h4><p>Kaitan τ_maks = (σ_1 - σ_3)/2 terhadap batas luluh geser τ_y = σ_y/2 sehingga σ_tresca = σ_1 - σ_3.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_tresca = |σ_1 - σ_3| ≤ σ_y / SF; pada geser murni τ_y = 0,50·σ_y; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) urutkan tiga tegangan utama dari terbesar ke terkecil (σ_1 ≥ σ_2 ≥ σ_3), 2) hitung selisih σ_1 - σ_3, 3) bagi σ_y dengan σ_tresca untuk SF aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila titik kritis baja (σ_y = 400 MPa) memiliki σ_1 = 220 MPa, σ_2 = 0, dan σ_3 = -80 MPa, maka σ_tresca = 300 MPa sehingga SF = 1,33. Latihan: berapa kekuatan luluh geser murni menurut Tresca untuk baja σ_y = 300 MPa? (kunci: 150 MPa).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan pengaruh tegangan utama tengah σ_2 dan agak lebih konservatif dari eksperimen logam ulet.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur konservatif terhadap kriteria von Mises di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tegangan utama nol (σ_2 = 0) pada keadaan bidang dua sumbu positif-positif sehingga salah menentukan σ_3.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Energi Distorsi Maksimum (von Mises)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung tegangan ekivalen von Mises untuk memprediksi awal luluh logam ulet dengan akurasi paling dekat terhadap hasil eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan ekivalen von Mises untuk memprediksi awal luluh logam ulet dengan akurasi paling dekat terhadap hasil eksperimen.</p>
  <h4>Poin bahasan</h4><p>Rumus bidang 2D sederhana σ_vm = √(σ_x² - σ_x·σ_y + σ_y² + 3·τ_xy²) serta prediksi kekuatan luluh geser murni 0,577·σ_y.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_vm = √(σ_x² - σ_x·σ_y + σ_y² + 3·τ_xy²); pada geser murni τ_y = σ_y / √3 ≈ 0,577·σ_y; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) masukkan σ_x, σ_y, dan τ_xy pada elemen 2D, 2) evaluasi nilai di dalam akar kuadrat, 3) bandingkan σ_vm terhadap σ_y / SF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada poros tarik σ_x = 200 MPa dan geser torsi τ_xy = 100 MPa, diperoleh σ_vm = √(40.000 + 30.000) = 264,6 MPa; bila σ_y = 400 MPa maka SF = 1,51. Latihan: hitung σ_vm untuk elemen geser murni τ_xy = 150 MPa (kunci: 259,8 MPa).</p>
  <h4>Batas Cakupan</h4><p>Diterapkan untuk material isotropik ulet dengan kekuatan luluh tarik dan tekan sama.</p>
  <h4>Keterkaitan</h4><p>Digunakan luas pada keluaran warna simulasi FEA standar industri.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor pengali 3 di depan τ_xy² dalam rumus von Mises.</p>
  </details>
  <details>
  <summary><h3>D. Batas Penerapan untuk Material Getas (Sekilas Rankine &amp; Mohr)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa kriteria Tresca dan von Mises tidak boleh digunakan untuk keramik, kaca, atau besi cor getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kriteria Tresca dan von Mises tidak boleh digunakan untuk keramik, kaca, atau besi cor getas.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mekanisme kegagalan: luluh geser (ulet) vs patah tarik normal (getas) sehingga digunakan kriteria tegangan normal maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Rankine: σ_1 ≤ UTS_tarik / SF; Coulomb-Mohr untuk σ_t tidak sama dengan σ_c; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan dahulu keuletan material (%EL ≥ 5% untuk Tresca/von Mises), 2) untuk getas pakai batas tarik UTS_t dan tekan UTS_c terpisah, 3) cek kedua ekstrem tegangan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen besi cor kelabu yang mengalami σ_1 = +150 MPa dan σ_3 = -300 MPa bisa patah oleh tegangan tarik +150 MPa bila UTS_t hanya 180 MPa, meski jauh di bawah kekuatan tekan 700 MPa. Latihan: mengapa elips von Mises tidak akurat untuk kaca?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika patah linier elastis (Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menjaga agar teori di Bab 17 tidak disalahgunakan ke luar domain material ulet.</p>
  <h4>Kesalahan umum</h4><p>Memakai hasil warna von Mises dari perangkat lunak FEA untuk menilai keamanan kaca atau keramik.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Visual Tresca vs von Mises dalam Bidang σ1–σ2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami bahwa segi enam Tresca selalu berada di dalam atau menyentuh elips von Mises dengan selisih maksimum 15,5% pada geser murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa segi enam Tresca selalu berada di dalam atau menyentuh elips von Mises dengan selisih maksimum 15,5% pada geser murni.</p>
  <h4>Poin bahasan</h4><p>Kapan keduanya memberi jawaban identik (tarik uniaksial atau tarik seimbang σ_1 = σ_2) dan kapan berbeda paling jauh (geser murni).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio σ_vm / σ_tresca berada pada rentang 0,866 hingga 1,000; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot titik kerja (σ_1, σ_2) terhadap batas σ_y, 2) ketahui Tresca aman berarti von Mises pasti aman, 3) gunakan von Mises jika ingin efisiensi berat yang lebih dekat ke data eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada keadaan geser murni, Tresca memprediksi luluh pada 0,500·σ_y sedangkan von Mises pada 0,577·σ_y (Tresca lebih konservatif ~15,5%). Latihan: sebutkan dua kondisi tegangan utama ketika Tresca dan von Mises menghasilkan SF persis sama (kunci: tarik uniaksial dan tarik/tekan seimbang).</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada perpotongan bidang tegangan datar (σ_3 = 0).</p>
  <h4>Keterkaitan</h4><p>Merangkum pemahaman praktis kriteria luluh sebelum masuk ke studi aplikasi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Terkejut melihat nilai SF von Mises berbeda 10–15% dari perhitungan tangan Tresca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peran Sifat Mekanis dalam Pemilihan Aplikasi Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengilustrasikan cara menyeimbangkan parameter kekuatan, kekakuan, keuletan, dan resiliensi pada empat keluarga komponen mekanis nyata.</p>
  <details>
  <summary><h3>A. Material Pegas dan Elemen Elastis (Fokus Resiliensi Tinggi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan profil mekanis ideal untuk pegas koil, pegas daun, dan klip penahan yang harus menyimpan energi elastis berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan profil mekanis ideal untuk pegas koil, pegas daun, dan klip penahan yang harus menyimpan energi elastis berulang.</p>
  <h4>Poin bahasan</h4><p>Optimalisasi σ_y²/E, kebutuhan batas luluh sangat tinggi, dan pentingnya stabilitas modulus elastisitas terhadap suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik utama: U_r = σ_y² / (2·E); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan energi elastis yang harus disimpan per siklus, 2) cari material ber-σ_y tinggi namun E wajar (baja pegas, titanium, perunggu fosfor), 3) lanjutkan verifikasi umur lelah di Buku 07.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas katup otomotif memakai baja pegas paduan dengan σ_y di atas 1.100 MPa agar tidak mengendur (permanent set) setelah jutaan kompresi. Latihan: mengapa baja karbon rendah σ_y = 250 MPa tidak cocok untuk pegas penahan beban?</p>
  <h4>Batas Cakupan</h4><p>Analisis umur lelah siklus tinggi pegas dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus resiliensi Bab 10A–B ke desain nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih material semata karena kekakuannya (E) tanpa memaksimalkan σ_y.</p>
  </details>
  <details>
  <summary><h3>B. Rangka Struktural dan Balok Penumpu (Fokus Kekakuan &amp; Luluh)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan perancangan rangka yang dikendalikan kekakuan (lendutan kecil) dari rangka yang dikendalikan kekuatan luluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perancangan rangka yang dikendalikan kekakuan (lendutan kecil) dari rangka yang dikendalikan kekuatan luluh.</p>
  <h4>Poin bahasan</h4><p>Mengapa mengganti baja lunak dengan baja berkekuatan dua kali lipat tidak mengurangi lendutan balok selama modulus E keduanya sama (~207 GPa).</p>
  <h4>Definisi &amp; notasi</h4><p>Lendutan elastis δ ∝ F·L³ / (E·I); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek apakah masalah utama berupa bengkok permanen atau getaran/lendutan elastis, 2) untuk lendutan naikkan momen inersia I atau E, 3) untuk cegah luluh naikkan σ_y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti balok baja ASTM A36 (250 MPa) ke baja mutu tinggi (500 MPa) berpenampang sama tetap menghasilkan lendutan identik karena E keduanya sama-sama 207 GPa. Latihan: sebutkan dua cara paling efektif untuk memperkaku lengan robot tanpa mengganti jenis logam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan lendutan balok Euler-Bernoulli penuh.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan perbedaan E (kekakuan) vs σ_y (kekuatan) dari Bab 1 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membayar lebih mahal untuk baja berkekuatan super tinggi dengan harapan mengurangi lendutan elastis.</p>
  </details>
  <details>
  <summary><h3>C. Komponen Penyerap Energi Tabrakan (Fokus Ketangguhan &amp; Keuletan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana zona remuk (crumple zone) kendaraan memanfaatkan deformasi plastis terkendali untuk menyerap energi kinetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana zona remuk (crumple zone) kendaraan memanfaatkan deformasi plastis terkendali untuk menyerap energi kinetik.</p>
  <h4>Poin bahasan</h4><p>Peran luas kurva tegangan-regangan plastis yang stabil dan panjang tanpa patah mendadak untuk menurunkan puncak perlambatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi serap volume = luas di bawah kurva σ–ε hingga batas deformasi kerja; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih material dengan kombinasi σ_y memadai dan %EL tinggi, 2) pastikan desain profil menekuk teratur (progressive buckling), 3) hindari baja getas di area penyerap benturan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja bodi otomotif mutu DP/HSLA memadukan kekuatan tinggi dan daktilitas memadai agar dapat menyerap energi besar saat tabrakan depan tanpa langsung sobek. Latihan: mengapa serat kaca sangat getas tidak langsung menggantikan baja di zona remuk?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi crashworthiness dinamis eksplisit.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan ketangguhan statik Bab 10C dalam konteks keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Mengira komponen paling kaku dan tak mau penyok adalah yang paling aman bagi penumpang saat tabrakan.</p>
  </details>
  <details>
  <summary><h3>D. Baut Pengikat dan Sambungan Berbeban Tarik Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengaitkan kelas kekuatan baut (mis. ISO 8.8, 10.9) dengan tegangan luluh proof load dan kebutuhan daktilitas pengencangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan kelas kekuatan baut (mis. ISO 8.8, 10.9) dengan tegangan luluh proof load dan kebutuhan daktilitas pengencangan.</p>
  <h4>Poin bahasan</h4><p>Makna kode kelas baut metrik: angka pertama × 100 = UTS (MPa), hasil kali keduanya × 10 = σ_y nominal (MPa).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas 8.8: UTS = 800 MPa, σ_y = 640 MPa; kelas 10.9: UTS = 1.000 MPa, σ_y = 900 MPa; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca kode angka di kepala baut, 2) hitung UTS dan σ_y nominal dari kode tersebut, 3) verifikasi luas tarik efektif ulir (stress area A_t) bukan luas batang penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut M12 kelas 8.8 memiliki luas tegangan ulir A_t ≈ 84,3 mm² sehingga gaya luluh nominalnya sekitar 53,9 kN. Latihan: hitung UTS dan σ_y nominal untuk baut metrik kelas 12.9 (kunci: UTS = 1.200 MPa; σ_y = 1.080 MPa).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas torsi pengencangan gesekan ulir dan kelelahan baut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi kekuatan Bab 7 dengan komponen pengikat standar pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan luas penampang polos shank baut padahal patahan selalu terjadi di ulir berluas A_t lebih kecil.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Awal untuk Komponen Berotasi dan Statik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun matriks ringkas prioritas properti mekanis (E, σ_y, %EL, U_r, U_t, SF) lintas aplikasi mesin dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks ringkas prioritas properti mekanis (E, σ_y, %EL, U_r, U_t, SF) lintas aplikasi mesin dasar.</p>
  <h4>Poin bahasan</h4><p>Panduan cepat satu halaman yang membantu insinyur menerjemahkan kebutuhan fungsional komponen ke persyaratan tabel material.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan Fungsi → Sifat Utama → Pengendali Risiko; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) definisikan fungsi primer komponen, 2) pilih 2 sifat mekanis pengendali utama, 3) tentukan batas minimum sifat pengaman sekunder (seperti %EL ≥ 10%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros transmisi mengutamakan σ_y/SF terhadap von Mises dan E cukup untuk defleksi sudut kecil; kabel angkat mengutamakan UTS, keuletan, dan SF tinggi. Latihan: tentukan dua sifat pengendali utama untuk tangki penyimpanan bertekanan statik.</p>
  <h4>Batas Cakupan</h4><p>Matriks berupa penyaringan awal; verifikasi impak, korosi, dan kelelahan tetap wajib di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh aplikasi Bab 18 menuju evaluasi kritis di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu spesifikasi material seragam untuk semua komponen dalam sebuah mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Miskonsepsi Umum dan Jebakan Pembacaan Sifat Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lima kesalahan konseptual yang paling sering muncul di kelas teknik maupun praktik industri agar pembaca kebal terhadap salah tafsir data.</p>
  <details>
  <summary><h3>A. Miskonsepsi 1: Kuat Sama Dengan Kaku (Mengacaukan σy dan E)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah meluruskan kesalahan mencampuradukkan kekuatan menahan beban permanen (σ_y) dengan ketahanan terhadap lenturan elastis (E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan mencampuradukkan kekuatan menahan beban permanen (σ_y) dengan ketahanan terhadap lenturan elastis (E).</p>
  <h4>Poin bahasan</h4><p>Bukti nyata: baja lunak 250 MPa dan baja perkakas 1.500 MPa sama-sama memiliki E ≈ 207 GPa sehingga sama kaku di daerah elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>E = gradien elastis (kekakuan); σ_y = tinggi batas elastis (kekuatan); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) saat ditanya seberapa jauh benda melentur, lihat nilai E, 2) saat ditanya berapa beban hingga bengkok permanen, lihat nilai σ_y, 3) jangan tertukar keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja sangat kuat tetapi tipis masih lebih mudah melendut elastis daripada pelat aluminium tebal karena I·E aluminium lebih besar. Latihan: jika dua batang seukuran (baja A36 dan baja 4140) ditarik 100 MPa, mana yang memanjang lebih jauh? (kunci: sama jauhnya).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada daerah elastis linier suhu ruang.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemisahan konsep Bab 4 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira perlakuan panas pengerasan baja akan menaikkan modulus elastisitas E secara drastis.</p>
  </details>
  <details>
  <summary><h3>B. Miskonsepsi 2: Keras/Kuat Sama Dengan Tangguh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan perbedaan antara kemampuan menahan goresan/beban puncak vs kemampuan menyerap energi tanpa patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan perbedaan antara kemampuan menahan goresan/beban puncak vs kemampuan menyerap energi tanpa patah.</p>
  <h4>Poin bahasan</h4><p>Mengapa peningkatan kekerasan dan kekuatan ekstrem lewat kerja dingin atau martensit tanpa temper justru dapat membuat komponen mudah pecah.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketangguhan menuntut kekuatan sekaligus keuletan; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa nilai %EL saat memilih paduan ber-σ_y tinggi, 2) evaluasi kebutuhan energi serap, 3) lakukan verifikasi lanjut dengan uji impak (Buku 06) bila ada beban kejut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mata bor karbida sangat keras dan kuat tekan tetapi mudah patah getas jika dijatuhkan ke lantai beton, berbeda dari pahat baja tangguh. Latihan: jelaskan mengapa baja kuat dengan %EL = 1% memiliki ketangguhan sangat rendah.</p>
  <h4>Batas Cakupan</h4><p>Pengujian kekerasan secara detail berada di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kesimpulan trade-off Bab 10F.</p>
  <h4>Kesalahan umum</h4><p>Memilih material paling keras untuk komponen mesin yang sering terkena benturan.</p>
  </details>
  <details>
  <summary><h3>C. Miskonsepsi 3: Kurva Menurun Setelah UTS Berarti Material Melemah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah meluruskan salah baca pada kurva tegangan-regangan rekayasa setelah melewati beban puncak F_maks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan salah baca pada kurva tegangan-regangan rekayasa setelah melewati beban puncak F_maks.</p>
  <h4>Poin bahasan</h4><p>Penjelasan fisik bahwa penurunan σ rekayasa semata disebabkan pembagian oleh luas awal A0 tetap, padahal penampang aktual menyempit tajam (necking) dan tegangan sejati terus menanjak.</p>
  <h4>Definisi &amp; notasi</h4><p>σ_eng = F/A0 turun karena A_i mengecil; σ_true = F/A_i naik; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) amati kurva sejati di atas kurva rekayasa setelah puncak UTS, 2) kaitkan penurunan gaya absolut dengan penyempitan lokal luas leher, 3) sadari pengerasan regangan masih berlangsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tepat sebelum putus pada d_f = 8,9 mm (A_f = 62,21 mm²), gaya batang baja masih ~61,8 kN sehingga tegangan sejati sesungguhnya hampir 993 MPa (jauh di atas UTS 620 MPa). Latihan: apa yang sebenarnya menurun pasca-UTS: gaya penopang atau tegangan sejati material? (kunci: gaya penopang).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada logam ulet ber-necking.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali hubungan Bab 5 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deformasi plastis besar melunakkan baja pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>D. Miskonsepsi 4: Data Uji Tarik Statik Cukup untuk Semua Mode Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberikan peringatan atas bahaya mengabaikan kelelahan siklik, retak awal, creep suhu tinggi, dan korosi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan peringatan atas bahaya mengabaikan kelelahan siklik, retak awal, creep suhu tinggi, dan korosi tegangan.</p>
  <h4>Poin bahasan</h4><p>Katalog singkat kegagalan nyata di industri ketika komponen gagal jauh di bawah σ_y statik karena beban berulang atau lingkungan agresif.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain buku ini: kuasi-statik suhu ruang bebas retak tajam; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah beban bersifat berulang (siklik), suhu tinggi (&gt;0,4 T_m), atau korosif, 2) jika ya, rujuk buku lanjut untuk batas endurance, K_Ic, dan creep.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros mesin yang menerima lentur berputar dapat patah kelelahan di bawah 50% kekuatan luluhnya setelah beberapa juta putaran. Latihan: sebutkan dua kondisi operasi ketika σ_allow berbasis σ_y statik tidak lagi memadai.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan detail mekanika patah/lelah/creep diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menutup kembali pagar batas cakupan buku sejak Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SF = 2 terhadap σ_y otomatis menjamin poros aman seumur hidup terhadap beban putar.</p>
  </details>
  <details>
  <summary><h3>E. Miskonsepsi 5: Mengabaikan Efek Anisotropi, Suhu, dan Arah Canai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan risiko mengasumsikan semua produk logam/polimer bersifat isotropik seragam tanpa melihat proses manufakturnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko mengasumsikan semua produk logam/polimer bersifat isotropik seragam tanpa melihat proses manufakturnya.</p>
  <h4>Poin bahasan</h4><p>Perbedaan properti pada pelat canai (arah sejajar vs tegak lurus canai), cetakan injeksi plastik berarah, dan kayu.</p>
  <h4>Definisi &amp; notasi</h4><p>Properti bergantung pada arah orientasi mikrostruktur dan suhu operasi; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa arah beban komponen terhadap arah serat atau arah canai pelat, 2) periksa suhu kerja terhadap suhu uji 23 °C, 3) gunakan data terlemah bila arah tidak terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komposit serat karbon atau pelat baja canai dingin dengan tekstur kuat memiliki keuletan dan kekuatan berbeda saat ditarik melintang dibanding sejajar arah proses. Latihan: mengapa lembar datasheet plastik mencantumkan suhu pengujian di sebelah nilai kekuatan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks konstitutif anisotropik 3D.</p>
  <h4>Keterkaitan</h4><p>Menguatkan peringatan Bab 4E dan Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai longitudinal tertinggi komposit untuk menghitung kapasitas beban transversal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis, Daftar Periksa Desain, dan Jembatan ke Buku Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh peta konsep buku menjadi satu alur kerja desain mekanis siap pakai sekaligus memetakan langkah belajar menuju Buku 06 dan Buku 07.</p>
  <details>
  <summary><h3>A. Peta Konsep Terpadu: Dari Beban hingga Keputusan Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatukan hubungan logis antara jenis beban, tegangan-regangan, kurva uji tarik, parameter sifat mekanis, dan pemilihan ukuran aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan hubungan logis antara jenis beban, tegangan-regangan, kurva uji tarik, parameter sifat mekanis, dan pemilihan ukuran aman.</p>
  <h4>Poin bahasan</h4><p>Diagram alur verbal: Beban → Tegangan/Regangan → Properti Uji (E, σ_y, UTS, %EL, U_r, U_t) → Kriteria Luluh/SF → Dimensi Final.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu rantai verifikasi terstruktur; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) definisikan gaya dan kondisi operasi, 2) hitung tegangan nominal/multiaxial, 3) bandingkan dengan nilai minimum terjamin dibagi SF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam merancang batang tarik gantry, insinyur mengikuti rantai tersebut mulai dari gaya 120 kN hingga verifikasi diameter Ø28 mm dan cek pemanjangan elastisnya. Latihan: urutkan enam tahap utama dari identifikasi beban hingga pemilihan stok diameter.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perangkat lunak desain profesional untuk struktur kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman visual-konseptual Bab 1–19.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke rumus diameter tanpa memverifikasi jenis beban dan batas keuletan.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Audit Perhitungan Sifat Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyediakan 8 butir verifikasi cepat sebelum insinyur menandatangani lembar perhitungan atau laporan uji tarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan 8 butir verifikasi cepat sebelum insinyur menandatangani lembar perhitungan atau laporan uji tarik.</p>
  <h4>Poin bahasan</h4><p>Cek satuan SI, cek nilai A0/L0, cek konvensi ASTM vs ISO, cek σ_y ≤ UTS, cek sifat ulet/getas, cek SF, cek batas suhu, dan cek pembulatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 8 poin pengendalian mutu rekayasa; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jalankan seluruh 8 pemeriksaan secara berurutan pada hasil hitung, 2) tandai setiap asumsi penyederhanaan, 3) perbaiki temuan sebelum rilis gambar kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan poin satuan akan langsung menangkap kesalahan kN/mm² yang belum dikali 1.000, sementara cek Y/T menangkap salah ketik baris tabel. Latihan: pilih dua butir checklist yang paling krusial saat membaca MTC baja dari pemasok baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit struktural bersertifikat oleh insinyur berlisensi.</p>
  <h4>Keterkaitan</h4><p>Menginstitusikan kebiasaan kerja teliti dari Bab 2–16.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan hasil perhitungan tanpa pengecekan kewajaran orde besaran angka.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan Persamaan Kunci Siap Pakai (Lembar Referensi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengompilasi satu daftar padat rumus inti buku beserta syarat berlakunya dan satuannya untuk referensi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengompilasi satu daftar padat rumus inti buku beserta syarat berlakunya dan satuannya untuk referensi cepat.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi σ, ε, τ, γ, E, ν, G, K, σ_T, ε_T, Hollomon, %EL, %RA, U_r, SF, Tresca, dan von Mises.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh persamaan dalam satuan SI konsisten (Pa/MPa, m/mm, N, J/m³); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih rumus yang cocok dengan jenis beban (aksial, geser, torsi, atau 2D), 2) periksa syarat domain dan batas elastis/plastis, 3) pastikan semua satuan selaras sebelum dihitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja elastis isotropik, cukup memiliki E dan ν untuk menghitung G dan K, serta σ_y untuk menghitung U_r dan σ_allow. Latihan: rumus mana yang dipakai jika komponen menerima torsi sekaligus tarik pada baja ulet? (kunci: von Mises atau Tresca).</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat rumus mekanika patah K_Ic, kurva S-N lelah, atau creep Arrhenius.</p>
  <h4>Keterkaitan</h4><p>Menjadi indeks rumus utama seluruh isi Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus tanpa mengingat syarat domainnya seperti 'hanya elastis' atau 'sebelum necking'.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Menuju Buku 06: Kekerasan dan Uji Impak Charpy</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan bagaimana pengetahuan sifat mekanis tarik di buku ini langsung dipakai untuk memahami uji kekerasan non-destruktif dan energi impak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana pengetahuan sifat mekanis tarik di buku ini langsung dipakai untuk memahami uji kekerasan non-destruktif dan energi impak.</p>
  <h4>Poin bahasan</h4><p>Hubungan empiris kasar kekerasan Brinell dengan kekuatan tarik baja (UTS ≈ 3,45 × HB dalam MPa) serta kebutuhan uji takik laju tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi: kuasi-statik mulus (Buku 05) → kekerasan &amp; impak takik (Buku 06); rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan data uji tarik sebagai patokan sifat dasar, 2) lanjutkan ke Buku 06 untuk pengujian cepat permukaan tanpa memotong spesimen besar, 3) pahami kurva transisi ulet-getas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi poros baja di lapangan memakai alat ukur kekerasan portabel lalu mengonversinya secara perkiraan ke rentang UTS untuk skrining awal mutu. Latihan: mengapa korelasi kekerasan ke UTS tidak boleh langsung diterapkan pada keramik getas?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan metode Brinell, Rockwell, Vickers, dan Charpy ada penuh di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan akhir Buku 05 dengan awal Buku 06 secara mulus.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka kekerasan saja sudah cukup untuk mengetahui regangan putus %EL secara presisi.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Buku 07: Patah, Kelelahan, dan Creep</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan tiga mode kegagalan lanjutan berbasis waktu, siklus, dan cacat yang melampaui cakupan uji tarik suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tiga mode kegagalan lanjutan berbasis waktu, siklus, dan cacat yang melampaui cakupan uji tarik suhu ruang.</p>
  <h4>Poin bahasan</h4><p>Peran K_Ic (retak tajam), kurva S-N (beban siklik), dan laju creep (suhu tinggi di atas 0,4 T_m) sebagai pelengkap wajib desain kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain lanjutan: mekanika retak, fatigue, dan deformasi rangkak; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) selesaikan dahulu pemeriksaan statik dengan metode Buku 05, 2) identifikasi apakah ada retak, beban berulang, atau panas berlebih, 3) lanjutkan verifikasi dengan teori Buku 07.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap pembangkit listrik dan sayap pesawat terbang wajib melalui perhitungan creep dan kelelahan selain perhitungan kekuatan luluh statik. Latihan: sebutkan satu contoh komponen mesin untuk masing-masing kegagalan patah, lelah, dan creep.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan umur sisa atau laju rambat retak Paris.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta kurikulum rumpun Ilmu dan Rekayasa Material.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memeriksa keselamatan komponen setelah tegangan statik berada di bawah σ_allow.</p>
  </details>
  <details>
  <summary><h3>F. Proyek Mandiri Penutup: Membangun Lembar Evaluasi Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menugaskan pembaca menyusun satu lembar evaluasi mekanis lengkap untuk satu komponen pilihan sendiri menggunakan seluruh konsep buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menugaskan pembaca menyusun satu lembar evaluasi mekanis lengkap untuk satu komponen pilihan sendiri menggunakan seluruh konsep buku.</p>
  <h4>Poin bahasan</h4><p>Format tugas: identifikasi fungsi &amp; beban, pilih 2 kandidat material dari literatur resmi, hitung dimensi &amp; SF, cek risiko mode kegagalan lain, dan simpulkan rekomendasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria selesai: seluruh angka terverifikasi, satuan SI benar, rujukan primer tercantum; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih satu komponen nyata (mis. braket penopang, poros kecil, atau baut kait), 2) kumpulkan data E, σ_y, UTS, %EL, dan ρ dari dua kandidat, 3) sajikan perhitungan transparan dan catatan batas cakupan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaluasi pemilihan baja S45C vs Al 7075-T6 untuk lengan ayun ringan dengan beban statik 8 kN menghasilkan rekomendasi akhir beserta alasan kekakuan dan berat. Latihan: susun satu tabel ringkas berisi 5 parameter wajib untuk komponen pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Bersifat latihan sintesis edukatif, bukan persetujuan desain produksi tanpa peninjauan profesional.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan belajar Buku 05 secara aplikatif.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan rekomendasi pemilihan material hanya berdasarkan opini tanpa perhitungan dimensi dan perbandingan numerik.</p>
  </details>
</details>
