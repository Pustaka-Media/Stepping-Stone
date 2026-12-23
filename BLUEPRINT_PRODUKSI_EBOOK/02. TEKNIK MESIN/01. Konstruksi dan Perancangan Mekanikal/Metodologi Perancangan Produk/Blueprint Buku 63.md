<h1>Memilih Material dengan Cerdas: Metode Ashby</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin — Cabang 01. Konstruksi dan Perancangan Mekanikal — Rumpun Metodologi Perancangan Produk — Blueprint Buku 63 (18 bab, 91 subbab).</p>

<p><strong>Batas Cakupan:</strong> Sifat material yang menentukan fungsi (kuat, kaku, ringan, tahan panas, tahan korosi, biaya); penerapan hasil seleksi material pada keputusan desain komponen untuk fungsi tarik, lentur, torsi, kekakuan, dan serapan energi — peta bubble Ashby, indeks kinerja, dan screening tidak disajikan ulang di sini, melainkan dirujuk ke Buku 09 — Pemilihan Material: Metode Ashby dan Indeks Kinerja (Material dan Metalurgi); tradeoff berat versus biaya; gambaran ringkas baja, aluminium, polimer, dan komposit. Pembagian peran: buku ini pemerinci yang menyempit; acuan utamanya Buku 09 — Pemilihan Material: Metode Ashby dan Indeks Kinerja (Material dan Metalurgi). TIDAK membahas metalurgi dan diagram fasa (milik rumpun Metalurgi Fisik dan Diagram Fasa), korosi mendalam (Korosi dan Proteksi Permukaan), dan material maju mendalam (Metalurgi Serbuk dan Material Maju).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Ashby, M. F. (2017). <em>Materials Selection in Mechanical Design</em> (Ed. 5). Butterworth-Heinemann.</li>
<li>Budynas, R. G., &amp; Nisbett, J. K. (2020). <em>Shigley's Mechanical Engineering Design</em> (Ed. 11). McGraw-Hill.</li>
<li>Dieter, G. E., &amp; Schmidt, L. C. (2013). <em>Engineering Design</em> (Ed. 5). McGraw-Hill.</li>
<li>Ulrich, K. T., Eppinger, S. D., &amp; Yang, M. C. (2020). <em>Product Design and Development</em> (Ed. 7). McGraw-Hill.</li>
</ul>

<h2>Daftar Bab Buku 63</h2>

<details>
<summary><h2>Bab 1: Sifat Material yang Menentukan Fungsi: Kuat, Kaku, Ringan, Tahan Panas, Tahan Korosi, dan Biaya</h2></summary>
<p><strong>Catatan:</strong> Mengaitkan kebutuhan desain produk langsung ke properti fisik terukur material sebelum menghitung indeks kinerja.</p>
  <details>
  <summary><h3>A. Membedakan kuat (σ_y / σ_u) dari kaku (E)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Meluruskan perbedaan antara ketahanan terhadap patah/luluh dan ketahanan terhadap lendutan elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan perbedaan antara ketahanan terhadap patah/luluh dan ketahanan terhadap lendutan elastis.</p>
  <h4>Poin bahasan</h4><p>Modulus Young E (GPa) = kekakuan; Kekuatan luluh σ_y (MPa) = batas deformasi permanen.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua sifat mekanis paling dasar dalam pemilihan bahan tidak berjalan seiring: baja lunak dan baja paduan tinggi memiliki kekakuan E hampir sama (~210 GPa) meski kekuatannya berbeda jauh (Ashby, 2017, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kegagalan komponen berupa melendut berlebihan (→ butuh E tinggi) atau bengkok permanen/patah (→ butuh σ_y tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti baja karbon (σ_y = 250 MPa, E = 205 GPa) dengan baja keras (σ_y = 800 MPa, E = 205 GPa) menaikkan kekuatan 3,2× lipat, tetapi lendutan balok pada beban kerja sama tidak berkurang 1% pun! Latihan: Sifat mana yang paling utama untuk rak buku panjang agar tidak melengkung di tengah?</p>
  <h4>Batas Cakupan</h4><p>Dasar mekanika bahan tanpa diagram fasa metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menjadi akar peringatan kesalahan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membeli baja mahal berkekuatan tinggi untuk mengatasi rangka mesin yang terlalu lentur.</p>
  </details>
  <details>
  <summary><h3>B. Massa jenis (ρ) sebagai penentu bobot komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan rasio kepadatan logam, polimer, dan komposit pada volume bagian yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio kepadatan logam, polimer, dan komposit pada volume bagian yang sama.</p>
  <h4>Poin bahasan</h4><p>Baja ~7.850, Aluminium ~2.700, Titanium ~4.430, CFRP ~1.550, ABS/PP ~950–1.050 kg/m³.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa jenis ρ tidak pernah bekerja sendiri dalam desain struktural; ia selalu dinilai berdampingan dengan E atau σ_y sesuai beban komponen (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perbandingan berat pada geometri sama (m = ρ·V), lalu ingatkan bahwa penampang mungkin harus diperbesar bila E atau σ_y bahan pengganti lebih rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada volume identik, aluminium (2.700) hanya 34% berat baja (7.850), tetapi bila kekakuan lentur harus sama persis, tebal pelat aluminium wajib diperbesar 1,44× sehingga berat aktualnya menjadi ~50% baja! Latihan: Mengapa komponen plastik tidak otomatis 7,5× lebih ringan dari baja pada beban lentur sama?</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar densitas terhadap geometri.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis ringan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan rasio ρ_Al/ρ_baja = 0,34 lalu mengira berat balok pasti turun 66%.</p>
  </details>
  <details>
  <summary><h3>C. Suhu kerja maksimum dan ketahanan panas dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan material tidak melunak, merangkak, atau kehilangan kekuatan di suhu operasi produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan material tidak melunak, merangkak, atau kehilangan kekuatan di suhu operasi produk.</p>
  <h4>Poin bahasan</h4><p>T_max pakai: PP/ABS ~70–95 °C; Nilon/PC ~110–130 °C; Aluminium ~150–200 °C; Baja ~400+ °C.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat mekanis polimer turun tajam mendekati suhu transisi gelas (T_g), sedangkan logam umumnya stabil jauh di atas suhu kerja produk rumah tangga (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan suhu lingkungan terburuk komponen (+margin 20 °C) terhadap batas suhu kontinu material.</p>
  <h4>Contoh &amp; latihan</h4><p>Wadah uap panas 100 °C akan langsung melengkung bila memakai ABS biasa (T_g ≈ 95 °C), sehingga wajib bergeser ke PP tahan panas, polikarbonat, atau baja tahan karat. Latihan: Mengapa pegangan panci logam selalu dilapisi polimer atau kayu?</p>
  <h4>Batas Cakupan</h4><p>Batas suhu makro tingkat seleksi awal.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan keluarga material panas Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai kuat tarik suhu ruang 25 °C untuk komponen yang bekerja kontinu di 110 °C.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan korosi dan lingkungan basah secara ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih kelas material yang sesuai terhadap udara lembap, air laut, maupun bahan kimia ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kelas material yang sesuai terhadap udara lembap, air laut, maupun bahan kimia ringan.</p>
  <h4>Poin bahasan</h4><p>Baja karbon butuh cat/lapisan; baja tahan karat/aluminium membentuk lapisan pasif; polimer kebal karat.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkungan kerja basah atau korosif sering menyingkirkan material kuat-murah seperti baja polos kecuali diberi biaya tambahan pelapisan atau diganti kelas tahan korosi (Ashby, 2017, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah lingkungan bersifat kering dalam ruang, lembap luar ruang, air garam, atau kontak makanan (food-grade).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rak pengering dapur, baja karbon berlapis cat mudah terkelupas dan berkarat, sedangkan baja tahan karat 304 atau polimer PP tetap bersih tanpa perawatan cat ulang. Latihan: Sebutkan 1 kelemahan baja tahan karat 304 dibanding baja karbon biasa.</p>
  <h4>Batas Cakupan</h4><p>Seleksi lingkungan dasar; korosi elektrokimia mendalam ada di rumpun Korosi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih baja karbon tanpa perlindungan di area dekat pantai berair asin.</p>
  </details>
  <details>
  <summary><h3>E. Biaya per kilogram (C_m) vs biaya per fungsi struktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa bahan murah per kg bisa berakhir lebih mahal bila membutuhkan massa jauh lebih banyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa bahan murah per kg bisa berakhir lebih mahal bila membutuhkan massa jauh lebih banyak.</p>
  <h4>Poin bahasan</h4><p>Bandingkan C_m (Rp/kg) × ρ (kg/m³) = biaya per satuan volume!</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan ekonomis terbaik selalu membandingkan biaya material yang dibutuhkan untuk memenuhi satu fungsi mekanis tertentu, bukan sekadar harga per kilogram di katalog (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan harga per kg dengan massa jenis untuk perbandingan adil volume sama, lalu terapkan indeks biaya pada Bab 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja Rp15.000/kg (ρ = 7.850) berharga Rp117.750/dm³; aluminium Rp45.000/kg (ρ = 2.700) berharga Rp121.500/dm³ — per unit volume harganya hampir sama! Latihan: Hitung harga per dm³ polimer ABS seharga Rp35.000/kg (ρ = 1.050 kg/m³).</p>
  <h4>Batas Cakupan</h4><p>Ekonomi material tingkat seleksi awal (bukan HPP detail Buku 68).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar trade-off berat vs biaya Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menolak polimer atau aluminium hanya karena harga per kg-nya lebih tinggi dari baja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menerapkan Indeks Kinerja Ashby pada Komponen Tarik, Lentur, dan Torsi</h2></summary>
<p><strong>Catatan:</strong> Menerapkan rumus indeks kinerja standar M dari Buku 09 Metalurgi langsung ke tiga jenis pembebanan mekanis utama.</p>
  <details>
  <summary><h3>A. Pengingat prinsip indeks kinerja M (tanpa mengulang peta penuh)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyegarkan cara memakai indeks kinerja sebagai nilai skor &#x27;makin besar makin ringan/baik&#x27;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyegarkan cara memakai indeks kinerja sebagai nilai skor &#x27;makin besar makin ringan/baik&#x27;.</p>
  <h4>Poin bahasan</h4><p>Fungsi → Batasan → Tujuan → Variabel Bebas → Indeks M.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kinerja Ashby merangkum kombinasi sifat material yang meminimalkan massa atau biaya untuk fungsi mekanis tertentu; penurunan peta bubble lengkap dirujuk ke Buku 09 Metalurgi (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis beban (tarik, lentur, torsi) dan sasaran (ringan-kaku atau ringan-kuat), lalu pilih rumus M yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada desain tiang pendek kuat-ringan, indeks M = σ_y/ρ langsung mengurutkan kandidat: baja 250 MPa (31,8) kalah dari aluminium 6061-T6 276 MPa (102,2) lebih dari 3 kali lipat! Latihan: Indeks mana yang membedakan komponen kaku vs komponen kuat?</p>
  <h4>Batas Cakupan</h4><p>Pemerinci aplikasi keputusan komponen; peta Ashby dan screening dirujuk ke Buku 09.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan rujukan silang Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu indeks tarik σ_y/ρ untuk semua komponen termasuk balok lentur.</p>
  </details>
  <details>
  <summary><h3>B. Indeks batang tarik (tie) ringan: kaku dan kuat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih bahan optimal untuk kabel, tali tarik, dan batang pengikat aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bahan optimal untuk kabel, tali tarik, dan batang pengikat aksial.</p>
  <h4>Poin bahasan</h4><p>Tarik kaku ringan: M = E/ρ; Tarik kuat ringan: M = σ_y/ρ.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pembebanan tarik aksial murni di mana luas penampang menjadi variabel bebas, efisiensi massa berbanding lurus dengan kekakuan spesifik (E/ρ) atau kekuatan spesifik (σ_y/ρ) (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai E/ρ (MN·m/kg) atau σ_y/ρ (kN·m/kg) untuk tiap kandidat material menggunakan satuan konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk batang tarik kaku-ringan: baja (205/7,85 = 26,1), aluminium (69/2,70 = 25,6), CFRP searah (130/1,55 = 83,9)! Menarik: baja dan aluminium hampir seri pada tarik kaku-ringan! Latihan: Hitung σ_y/ρ untuk baja 400 MPa (7.850) vs Al 6061 276 MPa (2.700).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk batang tarik murni tanpa risiko tekuk (buckling).</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada latihan penuh Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira aluminium pasti jauh lebih efisien dari baja pada batang tarik kaku-ringan.</p>
  </details>
  <details>
  <summary><h3>C. Indeks balok lentur ringan (lengan pengangkat, rangka, balok meja)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan lonjakan pangkat fraksional pada pembebanan lentur akibat peran momen inersia penampang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan lonjakan pangkat fraksional pada pembebanan lentur akibat peran momen inersia penampang.</p>
  <h4>Poin bahasan</h4><p>Balok lentur kaku ringan: M = E^(1/2)/ρ; Pelat lentur kaku ringan: M = E^(1/3)/ρ.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena kekakuan lentur tumbuh lebih cepat dengan tinggi penampang (h³), material berdensitas rendah mendapat keuntungan besar pada balok dan pelat lentur dibanding tarik murni (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E^(1/2)/ρ (balok) atau E^(1/3)/ρ (pelat) dengan E dalam GPa dan ρ dalam Mg/m³ (ton/m³).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat lentur kaku-ringan M = E^(1/3)/ρ: baja (205^0,333/7,85 = 0,75), aluminium (69^0,333/2,70 = 1,52 — dua kali lebih ringan!), PP (1,3^0,333/0,90 = 1,21 — mengalahkan baja!). Latihan: Hitung M = E^(1/2)/ρ untuk balok baja vs aluminium.</p>
  <h4>Batas Cakupan</h4><p>Bentuk penampang diasumsikan seragam (geometri tetap).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar studi kasus rangka sepeda dan lengan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan pangkat 1/2 atau 1/3 saat mengevaluasi komponen lentur.</p>
  </details>
  <details>
  <summary><h3>D. Indeks poros torsi (shaft) ringan: kaku dan kuat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih material untuk poros transmisi, tongkat pemutar, dan tabung torsi ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih material untuk poros transmisi, tongkat pemutar, dan tabung torsi ringan.</p>
  <h4>Poin bahasan</h4><p>Torsi kaku ringan: M = G^(1/2)/ρ; Torsi kuat ringan: M = τ_f^(2/3)/ρ.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada poros silinder padat yang memikul torsi murni, modulus geser G dan kekuatan luluh geser τ_f mengendalikan massa poros melalui hubungan pangkat setengah dan dua pertiga (Budynas dan Nisbett, 2020, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai G ≈ E/(2(1+ν)) (baja ~80 GPa, aluminium ~26 GPa), lalu hitung G^(1/2)/ρ.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros torsi kaku-ringan M = G^(1/2)/ρ: baja (√80/7,85 = 1,14) vs aluminium (√26/2,70 = 1,89)! Aluminium memangkas berat poros hingga 40% pada kekakuan puntir sama (dengan diameter sedikit lebih besar)! Latihan: Hitung M = G^(1/2)/ρ untuk titanium (G = 44 GPa, ρ = 4,43).</p>
  <h4>Batas Cakupan</h4><p>Silinder pejal; poros berdinding tipis dapat merujuk rumus lanjutan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pemilihan material poros Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai modulus tarik E langsung ke rumus torsi tanpa mengonversi ke modulus geser G.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah perbandingan indeks M menjadi persentase penghematan berat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan selisih angka indeks menjadi angka kilogram nyata yang mudah dipahami manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan selisih angka indeks menjadi angka kilogram nyata yang mudah dipahami manajemen.</p>
  <h4>Poin bahasan</h4><p>Rasio massa m_2 / m_1 = M_1 / M_2.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan langsung dua nilai indeks M langsung memberikan rasio massa komponen baru terhadap komponen lama tanpa harus menghitung ulang seluruh luas penampang (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi indeks lama M_1 dengan indeks baru M_2, lalu hitung penghematan persen = (1 − M_1/M_2) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat lentur kaku-ringan, beralih dari baja (M = 0,75) ke aluminium (M = 1,52) memberikan rasio massa 0,75/1,52 = 0,49 (hemat 51% berat!). Bila pelat baja 4 kg, pelat aluminium cukup ~1,97 kg! Latihan: Berapa kg berat akhir jika balok baja 10 kg diganti bahan berindeks 1,6× lebih besar?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan cepat dampak berat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan trade-off berat vs biaya Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Terbalik membagi M_2/M_1 sehingga mengira material berindeks lebih tinggi justru lebih berat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Fungsi Kekakuan Ringan dan Kekuatan Ringan dalam Pemilihan Bahan Komponen Mesin</h2></summary>
<p><strong>Catatan:</strong> Membandingkan perilaku kandidat logam, polimer, dan komposit khusus pada dua tuntutan paling populer: kaku-ringan dan kuat-ringan.</p>
  <details>
  <summary><h3>A. Kapan komponen dikendalikan oleh kekakuan (stiffness-limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi bagian mesin yang gagal bekerja bila melendut sedikit saja meski belum patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bagian mesin yang gagal bekerja bila melendut sedikit saja meski belum patah.</p>
  <h4>Poin bahasan</h4><p>Poros mesin presisi, rangka CNC, meja kerja panjang, lengan pengukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen yang fungsinya menuntut ketelitian posisi atau bebas getaran hampir selalu dibatasi kekakuan elastis (E), bukan kekuatan luluh (σ_y) (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dengan pertanyaan: &#x27;Apakah komponen akan gagal fungsi akibat melendut 0,5 mm meski masih jauh dari patah?&#x27;</p>
  <h4>Contoh &amp; latihan</h4><p>Meja bor duduk yang melendut 1 mm saat ditekan akan menghasilkan lubang miring walaupun tegangan bajanya baru 15% dari batas luluh! Latihan: Sebutkan 1 komponen sepeda yang dikendalikan kekakuan vs 1 yang dikendalikan kekuatan.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi fungsi mekanis komponen.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih plastik fleksibel yang kuat tarik tinggi untuk dudukan alat ukur presisi.</p>
  </details>
  <details>
  <summary><h3>B. Kapan komponen dikendalikan oleh kekuatan (strength-limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi bagian yang diizinkan melentur sedikit asalkan tidak bengkok permanen atau patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bagian yang diizinkan melentur sedikit asalkan tidak bengkok permanen atau patah.</p>
  <h4>Poin bahasan</h4><p>Baut pengikat, mata kait derek, tuas pengungkit, braket penahan beban puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada komponen pengaman beban puncak, tegangan izin material menentukan apakah ukuran bagian bisa diperkecil dan diperingan (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dengan pertanyaan: &#x27;Apakah lendutan elastis kecil boleh terjadi asalkan komponen kembali ke bentuk semula saat beban dilepas?&#x27;</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baut pengikat roda mobil, kekuatan luluh tinggi baja paduan kelas 10.9 memungkinkan baut tetap ramping tanpa putus akibat beban kejut jalan. Latihan: Mengapa pegas mobil termasuk komponen yang dikendalikan kekuatan (bukan kekakuan)?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi pembatasan komponen.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan analisis pegas Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Memakai aluminium lunak untuk kait pengangkat beban kejut hanya karena ringan.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan peringkat logam vs komposit pada kaku-ringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat perbedaan tajam peringkat saat berubah dari tarik murni ke balok lentur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat perbedaan tajam peringkat saat berubah dari tarik murni ke balok lentur.</p>
  <h4>Poin bahasan</h4><p>Tarik: baja ≈ aluminium kurang dari CFRP; Pelat lentur: baja kurang dari polimer kaku kurang dari aluminium kurang dari kayu/CFRP.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat geometri lentur memungkinkan material ringan seperti aluminium, kayu struktural, dan komposit karbon melompat jauh di atas baja pada komponen panel maupun balok ringan (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah bentuk bagian menyerupai batang tarik, balok, atau pelat tipis sebelum membaca peringkat ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pelat kaku-ringan, kayu birch (E = 12 GPa, ρ = 0,65) memberi M = 12^0,333/0,65 = 3,52 — lebih ringan secara fungsi dibanding baja (0,75) dan aluminium (1,52)! Latihan: Mengapa kayu tetap jarang dipakai di mesin basah bergetar?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan lintas kelas material.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke kapan komposit layak Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap baja selalu menjadi satu-satunya pilihan untuk rangka kaku.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan peringkat kuat-ringan untuk beban lentur (σ_y^(2/3)/ρ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai material terbaik bagi balok ringan yang tidak boleh bengkok permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai material terbaik bagi balok ringan yang tidak boleh bengkok permanen.</p>
  <h4>Poin bahasan</h4><p>Balok kuat-ringan: M = σ_y^(2/3)/ρ; Pelat kuat-ringan: M = σ_y^(1/2)/ρ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk balok lentur berbatas kekuatan, titanium, aluminium paduan seri 7075, dan komposit serat karbon menonjol jauh di atas baja karbon biasa (Budynas dan Nisbett, 2020, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung σ_y^(2/3)/ρ dengan σ_y dalam MPa dan ρ dalam Mg/m³.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja lunak (250^0,667/7,85 = 5,05), Al 6061-T6 (276^0,667/2,70 = 15,7 — tiga kali lebih baik!), Ti-6Al-4V (880^0,667/4,43 = 20,7)! Latihan: Hitung σ_y^(2/3)/ρ untuk baja paduan tinggi σ_y = 800 MPa (ρ = 7,85).</p>
  <h4>Batas Cakupan</h4><p>Indeks kekuatan lentur penampang padat.</p>
  <h4>Keterkaitan</h4><p>Menopang studi rangka sepeda Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira aluminium 6061 lebih lemah daripada baja lunak untuk balok lentur ringan.</p>
  </details>
  <details>
  <summary><h3>E. Penambahan faktor batas ruang bila diameter/tebal dibatasi ketat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali situasi ketika indeks ringan kalah oleh batasan ukuran luar yang sangat sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi ketika indeks ringan kalah oleh batasan ukuran luar yang sangat sempit.</p>
  <h4>Poin bahasan</h4><p>Bila ruang dibatasi: baja sering kembali menang karena nilai absolut E dan σ_y sangat tinggi!</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks Ashby berbasis massa mengasumsikan kita bebas memperbesar penampang material ringan; begitu ruang dibatasi sempit, material terpadat terkuat (baja) langsung kembali unggul (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah tebal hasil hitung aluminium atau plastik masih muat di ruang layout Buku 62.</p>
  <h4>Contoh &amp; latihan</h4><p>Di dalam kotak gearbox sempit di mana diameter poros tidak boleh melebihi 20 mm, baja paduan wajib dipilih dibanding aluminium karena ukuran ruang tidak bisa diperbesar. Latihan: Sebutkan 1 contoh komponen sehari-hari yang tetap wajib memakai baja karena ruang sangat sempit.</p>
  <h4>Batas Cakupan</h4><p>Pengingat batas asumsi variabel bebas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan batas bentuk penampang Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih polimer ringan pada poros kecil lalu terkejut diameternya harus membengkak 3 kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Serapan Energi dan Ketangguhan sebagai Fungsi Pemilihan Material Pelindung Benturan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Memilih bahan untuk bumper, helm, pegas kejut, dan rangka pelindung yang harus menyerap tumbukan tanpa pecah getas.</p>
  <details>
  <summary><h3>A. Perbedaan energi elastis (modulus resilience) vs energi patah (toughness)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan bahan yang memantul kembali utuh dari bahan yang hancur perlahan untuk menyelamatkan nyawa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bahan yang memantul kembali utuh dari bahan yang hancur perlahan untuk menyelamatkan nyawa.</p>
  <h4>Poin bahasan</h4><p>U_r = σ_y² / (2E) (pegas/bantalan); serapan tumbuk total = luas kurva σ–ε sampai patah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk komponen yang harus kembali utuh setelah benturan berulang seperti bumper ringan atau pegas, indeks serapan energi elastis σ_y²/(2E) menentukan pilihan; untuk helm pelindung, deformasi plastis/hancur terkendali yang utama (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan tujuan desain: kembali utuh (elastis → pilih σ_y tinggi, E sedang/rendah) vs selamatkan isi dalam satu tabrakan (plastik/busa).</p>
  <h4>Contoh &amp; latihan</h4><p>Karet elastomer dan nilon ulet mampu menyimpan regangan besar tanpa rusak, sedangkan keramik keras langsung pecah berkeping-keping saat dijatuhkan! Latihan: Mengapa kaca tempered tidak cocok untuk bumper mobil?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan pengantar ketangguhan benturan.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pegas Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira material terkuat (paling keras) selalu paling baik menahan benturan jatuh.</p>
  </details>
  <details>
  <summary><h3>B. Indeks pegas dan pelindung elastis ringan σ_y²/(E·ρ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan mengapa baja pegas, fiberglass (GFRP), dan elastomer mendominasi komponen penyimpan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa baja pegas, fiberglass (GFRP), dan elastomer mendominasi komponen penyimpan energi.</p>
  <h4>Poin bahasan</h4><p>Pegas ringan: M = σ_y² / (E · ρ).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada indeks energi elastis per kilogram, kekuatan tinggi di pembilang dikuadratkan sementara kekakuan E berada di penyebut sehingga material lentur tapi kuat sangat diuntungkan (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai σ_y² / (E·ρ) untuk membandingkan baja pegas, kayu, GFRP, dan titanium.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja pegas (σ_y = 1.200 MPa, E = 205.000 MPa, ρ = 7,85): M = 1,44×10⁶/1,61×10⁶ = 0,89 kJ/kg; GFRP (σ_y = 600, E = 28.000, ρ = 1,9): M = 360.000/53.200 = 6,77 kJ/kg (7,6× lebih ringan!). Latihan: Mengapa busur panah modern memakai fiberglass atau karbon daripada baja?</p>
  <h4>Batas Cakupan</h4><p>Pengantar indeks penyimpanan energi mekanis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan pegas Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih baja berkekuatan sedang σ_y = 250 MPa untuk pegas suspensi karena murah.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya patah getas pada bahan keras dan suhu rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali risiko retak merambat mendadak pada besi cor, plastik getas, atau baja di suhu dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali risiko retak merambat mendadak pada besi cor, plastik getas, atau baja di suhu dingin.</p>
  <h4>Poin bahasan</h4><p>Ketangguhan retak K_Ic; hindari bahan getas untuk beban kejut mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah komponen pelindung wajib memunculkan deformasi peringatan sebelum patah, bukan pecah mendadak tanpa aba-aba seperti piring keramik (Budynas dan Nisbett, 2020, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan material penahan tumbukan memiliki perpanjangan patah (elongation) cukup tinggi dan uji pada suhu kerja terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja tahan karat austenitik 304 dan polimer polikarbonat (PC) dipilih untuk kacamata keselamatan maupun pelindung mesin karena sangat tangguh menyerap benturan tanpa pecah tajam. Latihan: Sebutkan 1 perbedaan terlihat antara patah ulet dan patah getas.</p>
  <h4>Batas Cakupan</h4><p>Kewaspadaan keselamatan material dasar.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan prinsip keamanan fail-safe Buku 62.</p>
  <h4>Kesalahan umum</h4><p>Memakai akrilik (PMMA) yang getas sebagai perisai mesin bubut yang rawan lemparan logam.</p>
  </details>
  <details>
  <summary><h3>D. Peran struktur busa dan zona remuk dalam menyerap benturan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa geometri berongga memperpanjang jarak henti sehingga gaya tumbukan turun drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa geometri berongga memperpanjang jarak henti sehingga gaya tumbukan turun drastis.</p>
  <h4>Poin bahasan</h4><p>Energi = F × d; perpanjang jarak henti d → gaya puncak F jatuh!</p>
  <h4>Definisi &amp; notasi</h4><p>Pada helm maupun kemasan pelindung barang elektronik, busa polimer EPS/PU dipilih bukan karena kuat, melainkan karena mampu terkompresi stabil menjaga gaya henti di bawah ambang cedera (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan kulit luar keras (mendistribusikan beban titik) dengan lapisan busa lunak di dalam (menyerap energi).</p>
  <h4>Contoh &amp; latihan</h4><p>Menjatuhkan benda 1 kg dari tinggi 1 m (9,8 J): berhenti dalam 1 mm berarti gaya rata-rata 9.800 N (pecah!); berhenti dalam 20 mm busa menurunkan gaya rata-rata ke 490 N (aman!). Latihan: Mengapa pelindung dalam helm sepeda harus diganti setelah satu benturan keras?</p>
  <h4>Batas Cakupan</h4><p>Gambaran komposit kulit-inti penyerap bentur.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke pilihan komposit Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghapus lapisan busa tipis dan menebalkan kulit plastik keras dengan harapan helm makin aman.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan panduan memilih bahan pelindung benturan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyajikan aturan tiga arah sesuai sifat tumbukan produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan aturan tiga arah sesuai sifat tumbukan produk.</p>
  <h4>Poin bahasan</h4><p>Tumbukan berulang ringan → elastomer/nilon; pegas/lenting → baja pegas/GFRP; proteksi sekali tabrak → busa + kulit ulet.</p>
  <h4>Definisi &amp; notasi</h4><p>Memilah karakter energi benturan sejak awal menghindarkan penggunaan material keras yang justru membahayakan benda di dalamnya (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah benturan terjadi sekali (kritis keselamatan) atau berulang ribuan kali sebelum menetapkan kandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>Casing luar alat ukur lapangan memakai kulit polikarbonat ulet plus sudut bumper karet TPU untuk menahan jatuh 1,5 m ke lantai beton! Latihan: Kelas bahan mana paling cocok untuk alas peredam getar kaki kompresor?</p>
  <h4>Batas Cakupan</h4><p>Penutup bab serapan energi sekilas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan trade-off berat vs biaya Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu bahan paling kaku untuk semua fungsi pelindung jatuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Trade-Off Berat versus Biaya pada Keputusan Material Satu Komponen</h2></summary>
<p><strong>Catatan:</strong> Mengkuantifikasi berapa rupiah yang layak dibayarkan untuk setiap kilogram penghematan berat agar keputusan bahan masuk akal secara bisnis.</p>
  <details>
  <summary><h3>A. Indeks kinerja berbasis biaya (M_biaya)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memasukkan harga per kilogram C_m langsung ke dalam penyebut indeks Ashby.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan harga per kilogram C_m langsung ke dalam penyebut indeks Ashby.</p>
  <h4>Poin bahasan</h4><p>Tarik kaku termurah: E/(C_m·ρ); Balok lentur kaku termurah: E^(1/2)/(C_m·ρ).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika biaya menjadi tujuan utama—seperti pada mesin industri stasioner atau rangka bangunan—mengalikan ρ dengan C_m dalam indeks Ashby langsung memunculkan bahan paling ekonomis per fungsi (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan harga pasar lokal Rp/kg untuk menghitung nilai M_biaya tiap kandidat material.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada balok lentur kaku termurah: baja karbon (√205/(15×7,85) = 0,122) mengalahkan aluminium (√69/(45×2,70) = 0,068) hampir dua kali lipat — itulah sebabnya rangka gedung dan mesin diam hampir selalu baja! Latihan: Mengapa baja juga menang pada indeks tarik kaku termurah?</p>
  <h4>Batas Cakupan</h4><p>Biaya bahan baku awal; biaya pemesinan/finishing dirinci di Buku 64 &amp; 68.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengertian harga per volume Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai aluminium di mesin berat stasioner yang tidak perlu dipindahkan hanya karena ringan.</p>
  </details>
  <details>
  <summary><h3>B. Nilai ekonomis per kilogram penghematan berat (Rp/kg saved)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung harga yang rela dibayar untuk memangkas 1 kg massa pada berbagai industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung harga yang rela dibayar untuk memangkas 1 kg massa pada berbagai industri.</p>
  <h4>Poin bahasan</h4><p>Alat diam: rendah; mobil/truk: sedang; sepeda balap/drone/pesawat: sangat tinggi!</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap bidang aplikasi memiliki &#x27;nilai tukar&#x27; antara berat dan biaya yang jelas sehingga pilihan komposit mahal yang masuk akal bagi pesawat menjadi tidak masuk akal bagi meja bengkel (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio ΔBiaya / ΔMassa = (Biaya_baru − Biaya_lama) / (Massa_lama − Massa_baru) lalu bandingkan dengan batas proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rangka sepeda beralih dari baja (2,8 kg, Rp300 rb) ke karbon (1,4 kg, Rp3,1 jt), maka biaya per kg penghematan adalah Rp2,8 jt / 1,4 kg = Rp2.000.000/kg! Pada sepeda balap kompetitif itu layak, tetapi tidak pada sepeda kota harian! Latihan: Hitung Rp/kg penghematan jika ganti baja (4 kg, Rp60 rb) ke aluminium (2 kg, Rp90 rb).</p>
  <h4>Batas Cakupan</h4><p>Alat bantu keputusan bisnis rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi komposit Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap material yang menang indeks ringan otomatis wajib dipilih tanpa mengecek ΔBiaya/ΔMassa.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan biaya bahan baku vs biaya total komponen jadi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari bahwa harga bahan murah bisa kalah jika biaya pemesinan dan pelapisannya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa harga bahan murah bisa kalah jika biaya pemesinan dan pelapisannya tinggi.</p>
  <h4>Poin bahasan</h4><p>Biaya total = Bahan baku + Proses bentuk + Pelapisan + Perakitan.</p>
  <h4>Definisi &amp; notasi</h4><p>Polimer yang lebih mahal per kg daripada baja sering kali berakhir jauh lebih murah per unit jadi karena sekali cetak injeksi tidak memerlukan pengelasan maupun pengecatan ulang (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kandidat murah (baja karbon) membutuhkan tambahan ongkos cat anti-karat dan beberapa jam pengelasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Casing baja (bahan Rp25 rb + las/cat Rp45 rb = Rp70 rb) kalah jauh dari casing ABS cetak injeksi (bahan Rp18 rb + cetak Rp12 rb = Rp30 rb) pada volume tinggi! Latihan: Sebutkan 1 biaya tersembunyi bila memilih baja karbon untuk alat rumah tangga lembap.</p>
  <h4>Batas Cakupan</h4><p>Kait erat antara biaya material dan proses Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan hubungan proses Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan tagihan harga bahan mentah per kg saat memilih antara plastik dan logam.</p>
  </details>
  <details>
  <summary><h3>D. Kurva batas Pareto dalam trade-off berat vs biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali titik kandidat yang tidak dapat diperingan lagi tanpa menaikkan biaya (dan sebaliknya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali titik kandidat yang tidak dapat diperingan lagi tanpa menaikkan biaya (dan sebaliknya).</p>
  <h4>Poin bahasan</h4><p>Kandidat dominan (murah &amp; ringan) mengalahkan kandidat mahal &amp; berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Memplot seluruh kandidat pada sumbu Berat vs Biaya membantu tim membuang seketika opsi yang kalah di kedua sisi sekaligus lalu memilih titik kompromi terbaik di garis depan (Pareto) (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang setiap opsi yang lebih berat DAN lebih mahal dari kandidat lain; fokus diskusikan hanya 2–3 titik terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 4 kandidat: A (2 kg, Rp90 rb), B (4 kg, Rp60 rb), C (1,4 kg, Rp450 rb), D (3 kg, Rp110 rb) → D langsung dicoret karena kalah oleh A baik di berat maupun biaya! Latihan: Jika anggaran maksimum Rp100 rb, kandidat mana yang terpilih?</p>
  <h4>Batas Cakupan</h4><p>Visualisasi trade-off 2 variabel sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup kerangka perbandingan berat-biaya.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan opsi yang sudah jelas kalah di berat maupun biaya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan cepat aturan pemilihan berat vs biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Aturan 3 tingkat untuk memutuskan kapan naik kelas dari baja ke aluminium atau komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Aturan 3 tingkat untuk memutuskan kapan naik kelas dari baja ke aluminium atau komposit.</p>
  <h4>Poin bahasan</h4><p>Diam/berat tak masalah → baja; bergerak/genggam/hemat bahan bakar → aluminium/polimer; performa puncak → komposit.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan rasional antara berat dan biaya menyatukan analisis fisika Ashby dengan realitas anggaran proyek produk (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan apakah produk digenggam, dipindahkan tiap hari, atau dipasang permanen di lantai sebelum menetapkan bobot biaya vs berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin bubut lantai tetap memilih besi cor dan baja murah demi redaman getar, sedangkan bor tangan tanpa kabel rela memakai aluminium dan nilon serat kaca demi kenyamanan lengan! Latihan: Pilih kelas prioritas (biaya atau berat) untuk tiang lampu jalan vs tongkat pendaki gunung.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab trade-off.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan gambaran kelas bahan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyalin pilihan material produk portabel ke mesin industri stasioner tanpa meninjau biaya.</p>
  </details>
  <details>
  <summary><h3>F. Contoh hitungan perbandingan ΔBiaya/ΔMassa tiga kandidat rangka</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melatih pengambilan keputusan kuantitatif memakai satu angka kasus nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengambilan keputusan kuantitatif memakai satu angka kasus nyata.</p>
  <h4>Poin bahasan</h4><p>Baja karbon vs Aluminium 6061 vs CFRP pada rangka penyangga beban lentur.</p>
  <h4>Definisi &amp; notasi</h4><p>Menyandingkan ketiga kandidat secara angka membuat alasan pemilihan akhir sangat mudah dijelaskan kepada pimpinan proyek (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total biaya bahan tiap kandidat (m × C_m), lalu hitung rasio kenaikan biaya per kg penghematan terhadap baja sebagai acuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja: 5,0 kg × Rp16.000 = Rp80.000; Al 6061: 2,5 kg × Rp48.000 = Rp120.000 (Δ = Rp16.000/kg hemat!); CFRP: 1,2 kg × Rp450.000 = Rp540.000 (Δ = Rp121.053/kg hemat!). Untuk sepeda listrik harian, Al 6061 sangat rasional! Latihan: Hitung ΔBiaya/ΔMassa bila harga karbon turun menjadi Rp250.000/kg.</p>
  <h4>Batas Cakupan</h4><p>Contoh numerik komparatif sederhana.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung menganggap aluminium selalu jauh lebih mahal tanpa menghitung harga per komponen jadi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Gambaran Ringkas Baja, Aluminium, Polimer, dan Komposit untuk Kelas Fungsi Berbeda</h2></summary>
<p><strong>Catatan:</strong> Peta ringkas karakter kuat, lemah, harga relatif, serta contoh pakai empat keluarga material utama rekayasa.</p>
  <details>
  <summary><h3>A. Keluarga baja (karbon, paduan, tahan karat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami keunggulan tak tertandingi baja pada kekuatan absolut, kekakuan, dan biaya rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan tak tertandingi baja pada kekuatan absolut, kekakuan, dan biaya rendah.</p>
  <h4>Poin bahasan</h4><p>E ≈ 205 GPa, σ_y 250–1.200+ MPa, ρ = 7.850 kg/m³; mudah dilas dan dimesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Baja tetap menjadi tulang punggung teknik mesin karena kombinasi kekakuan tinggi, ketangguhan baik, ketersediaan luas, dan harga paling ekonomis per satuan kekakuan (Budynas dan Nisbett, 2020, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih baja karbon untuk struktur umum murah, baja paduan untuk poros/gigi beban tinggi, dan baja tahan karat untuk lingkungan basah/makanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka konveyor, poros utama, roda gigi, dan baut struktural mayoritas besar memakai baja karena paling tahan aus dan kaku dalam ruang sempit. Latihan: Sebutkan 2 kelemahan utama baja karbon yang harus ditangani desainer.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan makro; tanpa diagram fasa Fe-C.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta kelas material Bab 4 Buku 62.</p>
  <h4>Kesalahan umum</h4><p>Memakai baja tahan karat untuk seluruh rangka dalam ruangan kering sehingga biaya melonjak percuma.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga aluminium paduan (seri 5xxx, 6xxx, 7xxx)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat peran aluminium sebagai jembatan ideal antara ringan, tahan karat alami, dan mudah dibentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat peran aluminium sebagai jembatan ideal antara ringan, tahan karat alami, dan mudah dibentuk.</p>
  <h4>Poin bahasan</h4><p>E ≈ 69 GPa, σ_y 100–500 MPa, ρ = 2.700 kg/m³; konduktor panas baik.</p>
  <h4>Definisi &amp; notasi</h4><p>Aluminium paduan seperti 6061-T6 menggabungkan bobot sepertiga baja dengan lapisan oksida alami pelindung karat serta kemudahan ekstrusi menjadi profil rumit (Ashby, 2017, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aluminium bila bobot penting, butuh pendinginan panas baik (sirip heatsink), atau bentuk profil panjang seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Profil rangka mesin modular T-slot, bodi gearbox portabel, heatsink LED, dan rangka sepeda modern sangat diuntungkan oleh ekstrusi aluminium 6061/6063! Latihan: Mengapa aluminium lebih sulit dilas dibanding baja karbon biasa?</p>
  <h4>Batas Cakupan</h4><p>Gambaran umum; perlakuan panas detail ada di rumpun Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke aplikasi rangka sepeda Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aluminium memiliki kekakuan sama dengan baja pada ukuran ketebalan dinding yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Keluarga polimer teknik (ABS, PP, PA/Nilon, PC, POM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali keunggulan polimer pada kebebasan bentuk cetak massal, isolator listrik, dan ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali keunggulan polimer pada kebebasan bentuk cetak massal, isolator listrik, dan ringan.</p>
  <h4>Poin bahasan</h4><p>E ≈ 1–4 GPa, σ_y 25–80 MPa, ρ ≈ 900–1.400 kg/m³; sangat rendah biaya produksi massal.</p>
  <h4>Definisi &amp; notasi</h4><p>Polimer rekayasa sangat efisien untuk casing ergonomis, roda gigi beban ringan, dan komponen isolator yang tidak memikul tegangan atau suhu ekstrem (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih PP untuk engsel hidup &amp; murah, ABS untuk bodi halus, PC untuk perisai bening tangguh, dan Nilon/POM untuk komponen gesek ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gigi kecil mesin cetak dan penggerak wiper memanfaatkan POM/Nilon karena rendah gesekan, senyap, dan bisa dicetak utuh tanpa pelumasan berat! Latihan: Sebutkan 2 batas utama polimer dibanding logam.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan polimer teknik sehari-hari.</p>
  <h4>Keterkaitan</h4><p>Menunjang zonasi isolator produk Buku 62.</p>
  <h4>Kesalahan umum</h4><p>Memakai polimer biasa untuk poros pemikul torsi tinggi atau area bersuhu di atas 120 °C.</p>
  </details>
  <details>
  <summary><h3>D. Keluarga komposit serat (GFRP &amp; CFRP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami lonjakan performa rasio kekakuan/kekuatan terhadap berat melalui penggabungan serat dan matriks resin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami lonjakan performa rasio kekakuan/kekuatan terhadap berat melalui penggabungan serat dan matriks resin.</p>
  <h4>Poin bahasan</h4><p>GFRP (serat kaca): terjangkau, tangguh; CFRP (serat karbon): sangat ringan &amp; kaku, mahal.</p>
  <h4>Definisi &amp; notasi</h4><p>Komposit memungkinkan desainer menaruh serat kuat hanya searah jalur beban sehingga mencapai efisiensi massa luar biasa yang tidak tertandingi logam isotropik (Ashby, 2017, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan arah beban: komposit searah amat kuat sejajar serat tetapi jauh lebih lemah bila ditarik tegak lurus serat.</p>
  <h4>Contoh &amp; latihan</h4><p>Daun turbin angin panjang puluhan meter memakai GFRP karena ringan dan tahan lelah, sedangkan lengan drone balap memakai CFRP demi kekakuan maksimal di bobot minimum. Latihan: Sebutkan 1 kelemahan komposit dalam hal perbaikan/daur ulang.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan makro; dibahas lebih lanjut kapan layak dipakai pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke prinsip TRIZ #40 Buku 61.</p>
  <h4>Kesalahan umum</h4><p>Mengira kekuatan komposit selalu sama rata di segala arah seperti pelat logam.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pilihan cepat 4 keluarga material untuk 4 tuntutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan peta ringkas ke satu tabel keputusan tingkat pertama sebelum masuk hitungan indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan peta ringkas ke satu tabel keputusan tingkat pertama sebelum masuk hitungan indeks.</p>
  <h4>Poin bahasan</h4><p>Kaku-murah → baja; ringan-dingin → aluminium; bentuk kompleks massal → polimer; super ringan-kaku → komposit.</p>
  <h4>Definisi &amp; notasi</h4><p>Menguasai karakter dasar keempat keluarga besar mempercepat proses penyaringan awal sehingga insinyur tidak menguji bahan yang jelas tidak relevan (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan prioritas utama produk ke satu baris matriks lalu baru perinci grade di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bodi bor tangan: tuntutan isolator + bentuk ergonomis + volume 50.000 unit → langsung menunjuk keluarga polimer (ABS/PA + rusuk serat kaca). Latihan: Tentukan keluarga material utama untuk tangki udara tekan bengkel dan alas heatsink lampu sorot.</p>
  <h4>Batas Cakupan</h4><p>Penutup gambaran ringkas empat keluarga.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan lingkungan ekstrem Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih satu bahan favorit pribadi untuk semua proyek berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Keluarga Material untuk Komponen Panas, Aus, dan Lingkungan Basah Sekilas</h2></summary>
<p><strong>Catatan:</strong> Mempersempit kandidat material ketika komponen tidak hanya menahan beban mekanis, tetapi juga suhu tinggi, gesekan aus, atau cairan korosif.</p>
  <details>
  <summary><h3>A. Pilihan kelas material untuk suhu operasi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali kapan polimer gugur dan kapan aluminium, baja, atau keramik mengambil alih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan polimer gugur dan kapan aluminium, baja, atau keramik mengambil alih.</p>
  <h4>Poin bahasan</h4><p>100–200 °C: aluminium/baja; 200–500 °C: baja/stainless; di atas 600 °C: paduan nikel/keramik.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan suhu menurunkan kekuatan luluh dan modulus elastisitas sebagian besar material sekaligus memicu deformasi lambat jangka panjang (creep) (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan suhu kerja kontinu tetap berada jauh di bawah batas suhu layanan aman material (terutama untuk polimer dan elastomer).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kepala pompa air panas 90 °C, seal karet NBR biasa cepat mengeras sehingga wajib beralih ke EPDM atau silikon yang tahan suhu tersebut! Latihan: Mengapa baut baja biasa mulai melemah pada suhu knalpot mesin?</p>
  <h4>Batas Cakupan</h4><p>Gambaran umum tingkat seleksi; analisis creep lanjut di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas suhu Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengecek kekuatan material hanya pada lembar data suhu ruang 23 °C.</p>
  </details>
  <details>
  <summary><h3>B. Material tahan aus dan gesekan untuk komponen saling bergeser</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa kekerasan permukaan dan koefisien gesek rendah menentukan umur komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa kekerasan permukaan dan koefisien gesek rendah menentukan umur komponen.</p>
  <h4>Poin bahasan</h4><p>Baja keras (bantalan/cam), perunggu (bushing), PTFE/POM/Nilon (geser ringan bebas oli).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pasangan gesek logam-lawan-logam, memadukan dua bahan berbeda kekerasan (misal poros baja keras dengan bushing perunggu) mencegah keausan lengket (galling) dan memperpanjang umur pakai (Budynas dan Nisbett, 2020, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan permukaan keras dengan permukaan lebih lunak yang mudah diganti (sacrificial bushing) pada titik putar.</p>
  <h4>Contoh &amp; latihan</h4><p>Engsel dan bantalan luncur murah pada mesin ringan memakai bushing perunggu berminyak atau PTFE yang aus sangat lambat tanpa merusak poros baja utamanya. Latihan: Mengapa dua pelat baja tahan karat yang sama jenis sering macet (galling) bila digeser tanpa pelumas?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan ringkas ketahanan aus (tribologi rinci ada di rumpun Tribologi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke material roda gigi Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Memasangkan dua komponen lunak sejenis saling bergesek di bawah tekanan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Strategi bahan untuk lingkungan basah, laut, dan pangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih antara melapisi baja karbon murah vs langsung memakai bahan tahan korosi bawaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara melapisi baja karbon murah vs langsung memakai bahan tahan korosi bawaan.</p>
  <h4>Poin bahasan</h4><p>Cat/galvanis (ekonomis di ruang lembap); stainless 304/316 (pangan/laut); plastik (kimia ringan).</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan antara baja berlapis atau bahan tahan korosi penuh bergantung pada risiko goresan permukaan serta tuntutan kebersihan jangka panjang produk (Ashby, 2017, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila permukaan mungkin tergores rutin oleh gesekan barang, hindari mengandalkan lapisan cat tipis saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada alat pengolahan makanan yang dicuci deterjen setiap hari, baja tahan karat 304 dipilih meski lebih mahal karena goresan pisau tidak langsung menimbulkan karat seperti pelat baja cat! Latihan: Apa keunggulan baja tahan karat 316 dibanding 304 untuk dekat air laut?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan kelas tahan korosi; kimia korosi mendalam ada di rumpun Korosi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai baja karbon hanya berlapis cat semprot tipis untuk komponen yang terendam air terus-menerus.</p>
  </details>
  <details>
  <summary><h3>D. Pertimbangan bahan di lingkungan luar ruang (sinar UV &amp; hujan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari kerentanan polimer tertentu terhadap sinar matahari yang membuatnya getas dan pudar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari kerentanan polimer tertentu terhadap sinar matahari yang membuatnya getas dan pudar.</p>
  <h4>Poin bahasan</h4><p>UV merusak ABS/PP biasa tanpa aditif; pilih ASA, HDPE stabil UV, atau logam dilapisi powder coat.</p>
  <h4>Definisi &amp; notasi</h4><p>Paparan sinar ultraviolet matahari dalam jangka panjang memutus rantai polimer permukaan sehingga komponen luar ruang yang tidak distabilkan cepat retak rapuh (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan syarat &#x27;tahan UV&#x27; pada daftar spesifikasi setiap kali produk digunakan di luar ruangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Casing sensor taman berbahan ABS putih biasa menguning dan retak hanya dalam 12 bulan di bawah matahari tropis, sedangkan polimer ASA tetap kuat bertahun-tahun! Latihan: Sebutkan 1 cara sederhana melindungi komponen plastik dari UV.</p>
  <h4>Batas Cakupan</h4><p>Catatan praktis desain luar ruang.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan kondisi lingkungan layout Buku 62 Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai jenis plastik kemasan dalam ruang untuk penutup perangkat atap luar ruang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan cek silang lingkungan sebelum mengunci kandidat Ashby</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyaring material berindeks mekanis tinggi yang gagal di suhu, aus, atau korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring material berindeks mekanis tinggi yang gagal di suhu, aus, atau korosi.</p>
  <h4>Poin bahasan</h4><p>Indeks M tinggi + Gagal lingkungan = Gugur (No-Go).</p>
  <h4>Definisi &amp; notasi</h4><p>Menempatkan kondisi lingkungan sebagai syarat saring mutlak (constraints) mencegah terpilihnya bahan ringan-murah yang cepat rusak di lapangan (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan cek 3 baris lingkungan (suhu, air/kimia, UV/aus) pada 3 kandidat peringkat atas dari indeks M.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun kayu birch memiliki indeks pelat lentur sangat tinggi (Bab 3.C), ia langsung disaring keluar pada komponen pompa yang terendam air terus-menerus! Latihan: Kandidat mana gugur bila alat bekerja di ruang asam ringan: baja karbon polos atau PP?</p>
  <h4>Batas Cakupan</h4><p>Penutup bab lingkungan sekilas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan pegas, poros, dan roda gigi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca nilai E dan ρ tanpa pernah mengecek ketahanan air atau suhu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Material untuk Pegas, Poros, dan Roda Gigi sebagai Keputusan Kelas Awal</h2></summary>
<p><strong>Catatan:</strong> Menerapkan logika fungsi Ashby langsung ke tiga komponen mesin paling lazim dalam konstruksi mekanikal.</p>
  <details>
  <summary><h3>A. Material kelas awal untuk pegas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengaitkan fungsi menyimpan energi elastis dengan kebutuhan batas luluh tinggi dan ketahanan lelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan fungsi menyimpan energi elastis dengan kebutuhan batas luluh tinggi dan ketahanan lelah.</p>
  <h4>Poin bahasan</h4><p>Baja pegas (karbon tinggi / krom-vanadium), stainless 302 (tahan karat), perunggu fosfor (konduktor listrik).</p>
  <h4>Definisi &amp; notasi</h4><p>Pegas wajib memiliki batas luluh setinggi mungkin agar dapat melentur jauh tanpa berubah bentuk permanen maupun patah lelah setelah jutaan siklus (Budynas dan Nisbett, 2020, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih baja pegas biasa untuk ruang kering, stainless 302 untuk ruang basah, dan perunggu fosfor/berilium tembaga bila pegas juga mengalirkan arus listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pegas katup dan pegas kopling kendaraan memakai baja pegas paduan tinggi yang tahan beban bolak-balik jutaan kali dibanding baja lunak biasa yang langsung melorot bengkok pada tekukan pertama! Latihan: Mengapa baut baja lunak tidak pernah cocok dipakai sebagai bahan pegas?</p>
  <h4>Batas Cakupan</h4><p>Keputusan kelas awal; hitungan lilitan pegas ada di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan indeks pegas Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar diameter kawat pegas selalu bisa menggantikan kebutuhan kekuatan luluh tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Material kelas awal untuk poros transmisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan poros penggerak ringan, poros torsi sedang, dan poros beban kejut tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan poros penggerak ringan, poros torsi sedang, dan poros beban kejut tinggi.</p>
  <h4>Poin bahasan</h4><p>Baja karbon rendah/menengah (1018–1045) untuk umum; baja paduan (4140) untuk beban berat/kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Mayoritas poros industri dikendalikan kekakuan puntir dan kelelahan lentur berputar sehingga baja karbon menengah menjadi standar paling ekonomis karena modulus E seragam tinggi (Budynas dan Nisbett, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari baja karbon menengah (misal AISI 1045) sebagai patokan; naikkan ke baja paduan hanya bila kekuatan lelah atau pengerasan permukaan leher poros dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros konveyor biasa berputaran lambat, baja karbon biasa sudah sangat memadai; beralih ke baja paduan 4140 baru diperlukan saat poros menanggung beban kejut berat dan torsi tinggi dalam diameter terbatas. Latihan: Kapan poros baja tahan karat wajib dipilih menggantikan baja karbon?</p>
  <h4>Batas Cakupan</h4><p>Kelas material awal poros.</p>
  <h4>Keterkaitan</h4><p>Menerapkan indeks torsi Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Membeli baja paduan mahal untuk poros pendek berbeban sangat ringan.</p>
  </details>
  <details>
  <summary><h3>C. Material kelas awal untuk roda gigi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menimbang ketahanan aus permukaan gigi, beban lentur akar, dan kebutuhan operasi senyap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang ketahanan aus permukaan gigi, beban lentur akar, dan kebutuhan operasi senyap.</p>
  <h4>Poin bahasan</h4><p>Baja keras (torsi besar), besi cor (gigi besar lambat), polimer POM/Nilon (ringan &amp; senyap).</p>
  <h4>Definisi &amp; notasi</h4><p>Roda gigi menghadapi dua tantangan sekaligus: patah lentur pada akar gigi dan keausan/pitting pada permukaan kontak, sehingga baja yang dikeraskan permukaannya menjadi pilihan dominan beban berat (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih POM/Nilon untuk beban kecil peralatan kantor/dapur yang menuntut hening; pilih baja karbon/paduan untuk transmisi daya besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada printer dan mixer kecil, roda gigi nilon/POM bekerja senyap tanpa oli; pada transmisi mobil, baja paduan dikeraskan permukaan menahan ribuan N·m torsi! Latihan: Mengapa gigi pinion kecil sering dibuat sedikit lebih keras daripada roda gigi besar pasangannya?</p>
  <h4>Batas Cakupan</h4><p>Seleksi kelas awal; perhitungan tegangan AGMA/Lewis ada di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke prinsip aus Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Memasang roda gigi plastik biasa pada transmisi mesin potong kayu berdaya tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Daftar ringkas perbandingan 3 komponen klasik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum alasan utama pemilihan kelas awal pegas, poros, dan roda gigi dalam satu pandangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum alasan utama pemilihan kelas awal pegas, poros, dan roda gigi dalam satu pandangan.</p>
  <h4>Poin bahasan</h4><p>Pegas → σ_y²/E; Poros → E, σ_y &amp; fatik; Roda gigi → kekerasan permukaan &amp; ketangguhan inti.</p>
  <h4>Definisi &amp; notasi</h4><p>Menghubungkan masing-masing elemen mesin ke sifat kuncinya membuat pemilihan material tidak lagi berdasarkan hafalan resep, melainkan penalaran fungsi (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji setiap pilihan komponen klasik dengan pertanyaan: &#x27;Sifat mana yang pertama kali gagal bila komponen ini kurang mutu?&#x27;</p>
  <h4>Contoh &amp; latihan</h4><p>Pegas gagal → turun tinggi (luluh); Poros gagal → getar/patah lelah; Roda gigi gagal → gigi aus/ompong. Masing-masing langsung menunjuk prioritas sifat yang berbeda! Latihan: Sifat apa yang paling kritis pada pasak pengaman (shear pin)?</p>
  <h4>Batas Cakupan</h4><p>Rangkuman lintas komponen mesin.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan rujukan peta Ashby Buku 09 pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan persyaratan material poros dengan persyaratan material roda gigi.</p>
  </details>
  <details>
  <summary><h3>E. Catatan perlakuan panas/permukaan sebagai pelengkap kelas bahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali bahwa satu jenis baja dapat diubah kekerasannya di permukaan untuk kebutuhan aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa satu jenis baja dapat diubah kekerasannya di permukaan untuk kebutuhan aus.</p>
  <h4>Poin bahasan</h4><p>Inti ulet penahan kejut + permukaan keras penahan aus (sekilas).</p>
  <h4>Definisi &amp; notasi</h4><p>Meskipun metalurgi detail berada di rumpun lain, desainer perlu tahu bahwa pilihan baja karbon/paduan membuka opsi pengerasan permukaan tanpa harus mengganti kelas bahan dasar (Budynas dan Nisbett, 2020, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai pada BOM awal bila komponen memerlukan catatan &#x27;permukaan dikeraskan&#x27; (misal untuk gigi atau pin cam).</p>
  <h4>Contoh &amp; latihan</h4><p>Pin cam dan gigi transmisi memakai baja paduan rendah berinti tangguh yang bagian luarnya dikeraskan 55–60 HRC agar tahan kejut sekaligus tahan aus. Latihan: Sebutkan 1 rumpun rujukan bila ingin mempelajari proses perlakuan panas detail.</p>
  <h4>Batas Cakupan</h4><p>Catatan sekilas; diagram fasa ada di rumpun Metalurgi Fisik.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan Buku 63.</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang roda gigi dari besi lunak tanpa pelapisan atau pengerasan permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Rujukan Peta Ashby dan Screening ke Buku Pemilihan Material Metalurgi Sekilas</h2></summary>
<p><strong>Catatan:</strong> Memetakan pembagian peran resmi antara Buku 63 (aplikasi keputusan desain) dan Buku 09 Metalurgi (peta bubble &amp; screening penuh).</p>
  <details>
  <summary><h3>A. Pembagian peran resmi: Buku 09 (Metalurgi) vs Buku 63 (Perancangan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari pengulangan materi agar pembaca tahu persis kapan harus membuka buku pasangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pengulangan materi agar pembaca tahu persis kapan harus membuka buku pasangannya.</p>
  <h4>Poin bahasan</h4><p>Buku 09 Metalurgi: peta bubble E–ρ, σ–ρ, garis panduan kemiringan, screening; Buku 63: penerapan pada desain komponen &amp; keputusan produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 63 dirancang sebagai buku pemerinci aplikatif yang menerjemahkan hasil pemetaan umum dari Buku 09 Pemilihan Material (Metalurgi) menjadi keputusan komponen nyata di proyek teknik mesin (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila butuh mencari kelas bahan baru lewat grafik logaritmik penuh → buka Buku 09; bila sudah punya 3–5 kandidat untuk komponen tertentu → pakai Buku 63.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perancangan lengan robot, Buku 09 membantu menyaring ratusan material lewat garis miring E^(1/2)/ρ = C, lalu Buku 63 menimbang biaya, stok lokal, dan trade-off untuk memilih profil aluminium 6061. Latihan: Buku mana yang dirujuk bila Anda ingin mempelajari cara membaca sumbu logaritmik peta bubble?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan batas peran sesuai Batas Cakupan seri.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi struktur lintas bidang.</p>
  <h4>Kesalahan umum</h4><p>Mencari penurunan lengkap seluruh peta bubble di Buku 63 yang sengaja tidak mengulangnya.</p>
  </details>
  <details>
  <summary><h3>B. Cara membaca hasil garis indeks dari peta Ashby (ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami makna posisi titik kandidat di atas garis miring panduan pada grafik log–log.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami makna posisi titik kandidat di atas garis miring panduan pada grafik log–log.</p>
  <h4>Poin bahasan</h4><p>Di atas/kiri garis = kandidat lebih baik (lebih ringan); di bawah/kanan = gugur.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada grafik logaritmik seperti E vs ρ, persamaan indeks konstan seperti E^(1/2)/ρ = C berubah menjadi garis lurus miring sehingga semua material yang sama efisiennya terletak di satu garis (Ashby, 2017, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil keluaran 3–5 kandidat dari garis teratas grafik Buku 09, lalu bawa daftar pendek itu masuk ke matriks biaya dan lingkungan Buku 63.</p>
  <h4>Contoh &amp; latihan</h4><p>Garis kemiringan 2 pada peta log(E)–log(ρ) mewakili balok kaku-ringan (E^(1/2)/ρ): menggeser garis ke atas kiri menyisakan komposit CFRP, kayu, aluminium, dan magnesium. Latihan: Apa arti bila dua bahan berada tepat pada garis miring yang sama?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan pembacaan output peta tanpa mencetak ulang grafik penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke indeks Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih material hanya dari tinggi sumbu vertikal (E) tanpa mengikuti kemiringan garis indeks.</p>
  </details>
  <details>
  <summary><h3>C. Tahapan lengkap metode Ashby: Translate → Screen → Rank → Document</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menempatkan peran tiap bab Buku 63 di dalam alur baku 4 langkah Ashby.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan peran tiap bab Buku 63 di dalam alur baku 4 langkah Ashby.</p>
  <h4>Poin bahasan</h4><p>Translate (fungsi/batasan) → Screen (lingkungan) → Rank (indeks M &amp; biaya) → Document (keputusan).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerangka empat langkah Ashby menjamin proses seleksi material selalu logis, transparan, dan dapat dipertanggungjawabkan dalam audit rekayasa (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa langkah mana yang sedang dikerjakan: Translate (Bab 1–2), Screen (Bab 7), Rank (Bab 2–5), Document (Bab 16).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus batang tarik ringan Bab 13, keempat langkah dikerjakan runtut mulai menerjemahkan beban tarik hingga mendokumentasikan alasan memilih aluminium 6061 atau baja. Latihan: Langkah mana yang paling sering terlewat sehingga material bagus tapi cepat berkarat?</p>
  <h4>Batas Cakupan</h4><p>Alur kerja ringkas lintas bab.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dokumentasi alasan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke langkah Rank (hitung angka) tanpa melewati langkah Screen lingkungan.</p>
  </details>
  <details>
  <summary><h3>D. Data sifat material tepercaya yang wajib dipakai saat menghitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengingatkan penggunaan rentang sifat standar (minimum aman) bukan nilai sampel laboratorium terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingatkan penggunaan rentang sifat standar (minimum aman) bukan nilai sampel laboratorium terbaik.</p>
  <h4>Poin bahasan</h4><p>Gunakan buku pegangan (Ashby/Shigley/MatWeb) dan pilih nilai konservatif untuk desain aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap paduan material memiliki sebaran sifat akibat variasi proses produksi; memakai nilai puncak promosi pemasok berisiko membuat komponen gagal di lapangan (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat sumber dan kondisi perlakuan panas (misal Al 6061-T6 bukan 6061-O lunak) di sebelah angka σ_y yang Anda pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbedaan kondisi perlakuan panas pada Aluminium 6061 sangat ekstrem: kondisi anil (O) hanya σ_y ≈ 55 MPa, sedangkan kondisi T6 melonjak 5× menjadi 276 MPa! Latihan: Mengapa wajib menulis kode &#x27;-T6&#x27; di gambar teknik, bukan hanya &#x27;Al 6061&#x27;?</p>
  <h4>Batas Cakupan</h4><p>Disiplin sumber data sifat material.</p>
  <h4>Keterkaitan</h4><p>Mendukung dokumentasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka kekuatan 276 MPa lalu memesan pelat aluminium 6061 lunak tanpa temper.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman jembatan lintas buku (09 Metalurgi ↔ 63 ↔ 64)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup bab rujukan dengan alur kerja praktis untuk insinyur desain produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup bab rujukan dengan alur kerja praktis untuk insinyur desain produk.</p>
  <h4>Poin bahasan</h4><p>Buku 09 (Peta &amp; Screening) → Buku 63 (Keputusan Komponen) → Buku 64 (Proses Pembuatan).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinergi ketiga buku memungkinkan seorang perancang berpindah mulus dari ruang ratusan material menuju satu pilihan paduan dan proses siap produksi (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan tautan referensi Buku 09 di catatan proyek bila di kemudian hari muncul tuntutan material eksotis di luar 4 kelas umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 90% desain mekanis harian, 4 keluarga utama Buku 63 plus prinsip indeks sudah cukup menyelesaikan pilihan; bila muncul kebutuhan keramik ultra-panas baru buka peta penuh Buku 09. Latihan: Urutkan posisi Buku 09, 63, dan 64 dalam sebuah proyek baru.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab rujukan sekilas.</p>
  <h4>Keterkaitan</h4><p>Menuju peringatan kesalahan klasik Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengulang proses screening dari 3.000 material untuk setiap baut braket biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kesalahan Memilih Material Terkuat untuk Fungsi yang Ditentukan Kekakuan</h2></summary>
<p><strong>Catatan:</strong> Meluruskan miskonsepsi paling mahal dalam pemilihan bahan: mengganti baja biasa ke baja mahal demi mengurangi lendutan.</p>
  <details>
  <summary><h3>A. Bukti fisika mengapa kekuatan tinggi tidak memperkecil lendutan elastis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan bahwa lendutan balok δ = F·L³/(3·E·I) hanya mengandung E, tidak pernah σ_y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa lendutan balok δ = F·L³/(3·E·I) hanya mengandung E, tidak pernah σ_y.</p>
  <h4>Poin bahasan</h4><p>E baja karbon ≈ 205 GPa; E baja paduan mahal ≈ 205 GPa → lendutan identik!</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan luluh menentukan kapan sebuah bagian mulai bengkok permanen, tetapi selama masih berada di daerah elastis, besarnya lendutan hanya dikendalikan modulus Young E dan momen inersia I (Ashby, 2017, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat melihat komponen melendut terlalu jauh, periksa apakah tegangannya sudah melewati σ_y; bila belum, menaikkan mutu baja sama sekali tidak berguna!</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan meja kerja baja 1018 (σ_y = 300 MPa) melendut 3,0 mm di bawah beban 500 N; menggantinya ke baja 4340 (σ_y = 1.000 MPa, harga 3× lipat!) tetap melendut tepat 3,0 mm! Latihan: Sebutkan 2 cara nyata untuk menurunkan lendutan balok dari 3,0 mm menjadi kurang dari 1,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian konseptual-matematis mekanika bahan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam perbedaan sifat Bab 1.A.</p>
  <h4>Kesalahan umum</h4><p>Membeli baja paduan termahal di bengkel untuk mengatasi rangka las yang terasa goyang.</p>
  </details>
  <details>
  <summary><h3>B. Cara benar mengatasi lendutan: ubah geometri (I) sebelum ganti bahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan kekuatan hukum pangkat tiga tinggi penampang (h³) pada kekakuan lentur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kekuatan hukum pangkat tiga tinggi penampang (h³) pada kekakuan lentur.</p>
  <h4>Poin bahasan</h4><p>Balok persegi: I = b·h³/12 → gandakan tinggi h, kekakuan melonjak 8 kali lipat!</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam hampir semua masalah kekakuan rangka mesin, mengubah pelat datar menjadi profil U, kotak berongga, atau rusuk penguat jauh lebih murah dan ringan daripada mengganti material (Budynas dan Nisbett, 2020, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan efek menaikkan tinggi penampang h 25% (kekakuan naik ~95%!) terhadap mengganti jenis baja (kekakuan naik 0%).</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat baja tebal 4 mm (h = 4 mm, I = b·64/12) yang ditekuk berbentuk kanal U setinggi 20 mm melonjakkan kekakuan puluhan kali lipat tanpa menambah satu gram pun berat atau rupiah biaya bahan! Latihan: Berapa kali lipat I naik bila tinggi balok ditambah dari 10 mm menjadi 20 mm?</p>
  <h4>Batas Cakupan</h4><p>Peran geometri penampang (shape factor).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke batas bentuk penampang Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti baja dengan titanium mahal tanpa pernah mencoba bentuk profil kotak atau rusuk.</p>
  </details>
  <details>
  <summary><h3>C. Mengidentifikasi kasus nyata ketika kekuatan (σ_y) memang menjadi penentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan pembaca tidak berbalik mengabaikan kekuatan luluh pada komponen beban puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca tidak berbalik mengabaikan kekuatan luluh pada komponen beban puncak.</p>
  <h4>Poin bahasan</h4><p>Komponen yang bengkok permanen atau patah lelah → di sini σ_y dan ketahanan fatik menentukan!</p>
  <h4>Definisi &amp; notasi</h4><p>Menaikkan grade baja baru memberi manfaat besar ketika tegangan kerja sudah mendekati atau melampaui batas luluh material lama (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan cek sederhana: apakah komponen kembali lurus saat beban dilepas? Ya → masalah kekakuan (E/I); Tidak (bengkok tetap) → masalah kekuatan (σ_y).</p>
  <h4>Contoh &amp; latihan</h4><p>Baut roda yang melar atau tuas pengungkit yang bengkok permanen saat dipakai jelas merupakan masalah kekuatan sehingga menaikkan grade baja dari 4.6 ke 8.8 atau 10.9 langsung menyelesaikan masalah! Latihan: Diagnosis: apakah poros gerinda yang bergetar saat ditekan ringan tanpa bengkok tetap termasuk masalah E atau σ_y?</p>
  <h4>Batas Cakupan</h4><p>Pembeda praktis kegagalan elastis vs plastis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3.A–B.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan ukuran penampang hanya sedikit ketika masalah sebenarnya adalah kelelahan patah di sudut tajam.</p>
  </details>
  <details>
  <summary><h3>D. Biaya tersembunyi akibat memilih baja paduan kuat secara keliru</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari konsekuensi ongkos beli, sulitnya pemesinan, serta risiko getas akibat salah pilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari konsekuensi ongkos beli, sulitnya pemesinan, serta risiko getas akibat salah pilih.</p>
  <h4>Poin bahasan</h4><p>Harga lebih tinggi + pahat cepat aus + lebih sulit dilas + lendutan tetap tidak membaik!</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan menaikkan kekuatan pada komponen terbatas kekakuan tidak hanya memboroskan anggaran material, melainkan juga memperpanjang waktu pemesinan dan pengelasan di pabrik (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan estimasi biaya total antara menambah 1 rusuk tekuk baja biasa vs mengganti ke baja paduan keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja karbon lunak dapat dilas cepat tanpa pemanasan awal, sedangkan baja paduan keras menuntut prosedur las ketat dan waktu bubut 2× lebih lama — tanpa mengurangi lendutan sama sekali! Latihan: Sebutkan 1 bahaya retak jika baja karbon tinggi dilas sembarangan.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan dampak manufaktur Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan hubungan proses pembuatan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua baja paduan mahal &#x27;lebih baik di segala hal&#x27; daripada baja karbon biasa.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa 2 pertanyaan sebelum menaikkan mutu baja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Alat verifikasi cepat sebelum menulis spesifikasi paduan tinggi di gambar teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Alat verifikasi cepat sebelum menulis spesifikasi paduan tinggi di gambar teknik.</p>
  <h4>Poin bahasan</h4><p>(1) Apakah bagian bengkok permanen atau melendut? (2) Sudahkah bentuk penampang I dioptimalkan?</p>
  <h4>Definisi &amp; notasi</h4><p>Dua pertanyaan singkat ini mencegah mayoritas kesalahan spesifikasi material berlebihan di industri perancangan mesin (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jawab kedua pertanyaan tersebut sebelum menyetujui penggantian baja karbon ke baja paduan mahal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek lengan bor meja yang melendut 1,5 mm, jawaban pertanyaan (1) = &#x27;melendut elastis&#x27; langsung membatalkan usulan baja paduan mahal dan menggantinya dengan tabung kotak lebih tinggi! Latihan: Terapkan 2 pertanyaan ini pada dudukan kamera yang goyang.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab koreksi kesalahan klasik.</p>
  <h4>Keterkaitan</h4><p>Menuju jembatan proses pembuatan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan angka σ_y pada lembar desain tanpa memeriksa lendutan elastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hubungan Keputusan Material dengan Proses Pembuatan Buku 64</h2></summary>
<p><strong>Catatan:</strong> Menjaga keselarasan antara material pilihan hasil Buku 63 dan kemampuan proses pembentukan/pemesinan di Buku 64.</p>
  <details>
  <summary><h3>A. Mengapa material dan proses selalu berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa satu material tidak dapat dibentuk dengan semua proses manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa satu material tidak dapat dibentuk dengan semua proses manufaktur.</p>
  <h4>Poin bahasan</h4><p>Aluminium cor vs tempa; polimer termoplastik (injeksi) vs termoset (kompresi).</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan material di Buku 63 langsung menyempitkan daftar proses manufaktur yang mungkin dipakai di Buku 64 karena titik leleh, keuletan, dan kekerasan sangat membatasi cara membentuknya (Ashby, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek setiap pilihan material di matriks: proses apa yang cocok pada volume produksi target proyek?</p>
  <h4>Contoh &amp; latihan</h4><p>Polimer ABS mudah dicetak injeksi ribuan unit per hari, sedangkan baja tahan karat tidak mungkin dicetak injeksi plastik dan harus dipotong-tekuk, dicor investasi, atau dimesin CNC. Latihan: Mengapa baja karbon lebih cocok dilas daripada besi cor kelabu?</p>
  <h4>Batas Cakupan</h4><p>Pengantar keterkaitan menuju Buku 64.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan awal kelas material-proses Buku 62 Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan material pilihan tanpa pernah mengecek proses pembentukannya.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh sifat mampu mesin (machinability) pada biaya produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari perbedaan waktu potong antara baja lunak, aluminium, dan baja tahan karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari perbedaan waktu potong antara baja lunak, aluminium, dan baja tahan karat.</p>
  <h4>Poin bahasan</h4><p>Aluminium: cepat dimesin; Baja karbon: sedang; Baja tahan karat 304: lambat &amp; cepat memanaskan pahat.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua komponen dengan bentuk identik dapat memiliki ongkos pemesinan CNC yang sangat berbeda tergantung pada sifat mampu mesin material pilihannya (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan estimasi waktu mesin relatif (misal aluminium ~1×, baja karbon ~2×, stainless 304 ~3–4×) sebelum mengunci bahan komponen kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumah sensor rumit dari Aluminium 6061 memakan waktu CNC 12 menit, sementara bentuk identik dari Stainless 304 memakan 40 menit dan sering mematahkan pahat kecil! Latihan: Mengapa kuningan sering dipilih untuk fitting kecil berulir banyak?</p>
  <h4>Batas Cakupan</h4><p>Gambaran ekonomis manufaktur awal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan trade-off biaya total Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca harga bahan mentah per kg saat memilih material komponen bubut rumit.</p>
  </details>
  <details>
  <summary><h3>C. Kecocokan material terhadap volume produksi rendah vs massal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan pilihan material Buku 63 dengan skala jumlah produksi tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pilihan material Buku 63 dengan skala jumlah produksi tahunan.</p>
  <h4>Poin bahasan</h4><p>Volume kecil: baja potong-tekuk / Al CNC; Volume massal: die-cast Al / injeksi polimer.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada produksi massal puluhan ribu unit, investasi cetakan mahal bagi polimer atau aluminium die-casting terbayar lunas oleh waktu siklus cepat dan minimnya pekerjaan las/finishing (Ashby, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan target volume tahunan ditulis jelas di samping nama material terpilih sebelum pindah ke Buku 64.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 50 unit casing alat ukur, tekuk pelat aluminium adalah pemenang biaya; untuk 50.000 unit, injeksi plastik ABS menjadi 4× lebih murah per unit! Latihan: Pilih pasangan material-proses untuk 200 unit rangka meja laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Panduan strategis volume produksi.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan titik impas tooling Buku 62 Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Memilih material die-casting magnesium untuk produk pesanan khusus berjumlah 15 unit.</p>
  </details>
  <details>
  <summary><h3>D. Daftar risiko proses yang wajib dicatat ke Buku 64</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyiapkan catatan peringatan khusus bagi tim manufaktur (misal pelengkungan las atau retak tekuk).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan catatan peringatan khusus bagi tim manufaktur (misal pelengkungan las atau retak tekuk).</p>
  <h4>Poin bahasan</h4><p>Catat: kekerasan tinggi, sensitivitas panas, kebutuhan anil/pelapisan, atau sifat korosif.</p>
  <h4>Definisi &amp; notasi</h4><p>Serah terima catatan sifat khusus material dari Buku 63 ke Buku 64 mencegah cacat manufaktur dini seperti retak saat menekuk aluminium keras atau perubahan dimensi setelah perlakuan panas (Budynas dan Nisbett, 2020, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan 1 baris catatan proses di samping setiap material kritis di BOM final.</p>
  <h4>Contoh &amp; latihan</h4><p>Aluminium 6061-T6 sangat kuat untuk rangka, tetapi mudah retak bila ditekuk tajam 90° — catatan serah terima ke Buku 64 langsung menyarankan radius tekuk besar atau gunakan seri 5052 untuk bagian tekuk! Latihan: Apa risiko umum bila baja karbon tebal dilas tanpa persiapan celah?</p>
  <h4>Batas Cakupan</h4><p>Komunikasi teknis antar-tahap desain.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 63 ke Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua tipe aluminium paduan sama mudahnya ditekuk 90°.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan segitiga emas: Desain ↔ Material ↔ Proses</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup bab penghubung dengan pengingat bahwa ketiganya saling menentukan satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup bab penghubung dengan pengingat bahwa ketiganya saling menentukan satu sama lain.</p>
  <h4>Poin bahasan</h4><p>Ubah satu sudut (misal ganti logam → plastik), cek ulang dua sudut lainnya!</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja puncak dan biaya terendah tercapai hanya ketika geometri desain, sifat material, dan proses manufaktur saling mendukung tanpa paksaan (Ashby, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang kelayakan geometri setiap kali mengubah material di akhir Buku 63.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila keputusan Buku 63 mengganti baja pelat tekuk menjadi plastik ABS, bentuk sudut kotak tajam langsung diubah menjadi bentuk bercabang rusuk tipis berdraf agar cocok cetak injeksi Buku 64! Latihan: Sebutkan 1 perubahan bentuk wajib bila sebuah produk berpindah dari baja las ke aluminium die-casting.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab transisi menuju Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi penutup rangka sepeda dan lengan pengangkut Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyalin mentah gambar komponen baja las ke spesifikasi cetakan plastik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Penutup: Rangka Sepeda dan Lengan Pengangkut dalam Satu Kerangka Keputusan Material</h2></summary>
<p><strong>Catatan:</strong> Menerapkan metode Ashby lengkap secara berdampingan pada dua kasus nyata dengan tuntutan fungsi dan anggaran berbeda.</p>
  <details>
  <summary><h3>A. Kasus 1 — Rangka sepeda: fungsi, batasan, dan indeks utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan rangka sepeda menjadi balok/tabung lentur-torsi ringan dan tahan lelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan rangka sepeda menjadi balok/tabung lentur-torsi ringan dan tahan lelah.</p>
  <h4>Poin bahasan</h4><p>Fungsi: tabung lentur &amp; torsi; Tujuan: massa minimum; Batasan: kekakuan, kekuatan, biaya segmen.</p>
  <h4>Definisi &amp; notasi</h4><p>Rangka sepeda harus cukup kaku agar tenaga kayuhan efisien serta cukup kuat menahan hentakan jalan tanpa patah lelah, dengan batas berat sangat peka bagi pengguna (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan indeks balok kaku-ringan E^(1/2)/ρ dan kuat-ringan σ_y^(2/3)/ρ untuk membandingkan baja chromoly, Al 6061-T6, Ti-6Al-4V, dan CFRP.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja chromoly (σ_y = 650, E = 205, ρ = 7,85) memberi M_kuat = 9,56; Al 6061-T6 (276, 69, 2,70) memberi M_kuat = 15,7 dan M_kaku = 3,08 vs baja 1,82! Aluminium langsung unggul di kedua metrik ringan! Latihan: Mengapa CFRP tetap dipilih pada sepeda balap profesional meski harganya 5–10× aluminium?</p>
  <h4>Batas Cakupan</h4><p>Studi kasus komparatif tingkat desain awal.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan indeks Bab 2–3 dan trade-off Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan rangka sepeda hanya menggunakan kekuatan tarik murni tanpa melihat kekakuan tabung.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2 — Lengan pengangkut pabrik: fungsi, batasan, dan indeks biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan lengan pengangkut konveyor stasioner yang tidak sensitif berat namun sensitif biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan lengan pengangkut konveyor stasioner yang tidak sensitif berat namun sensitif biaya.</p>
  <h4>Poin bahasan</h4><p>Fungsi: balok lentur kantilever; Tujuan: biaya minimum; Batasan: lendutan ≤ 1 mm, kekuatan aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari sepeda yang dipikul manusia, lengan pengangkut mesin stasioner memprioritaskan biaya total terendah per satuan kekakuan dibandingkan bobot ultra-ringan (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan indeks balok kaku termurah E^(1/2)/(C_m·ρ) dengan harga lokal Rp/kg untuk memilih material paling ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja karbon (√205/(15×7,85) = 0,122) menang mutlak hampir 2× atas aluminium (0,068) dan lebih dari 10× atas CFRP! Tidak ada alasan ekonomis membayar aluminium pada lengan mesin diam ini. Latihan: Kapan lengan pengangkut berubah prioritasnya sehingga aluminium kembali dipertimbangkan?</p>
  <h4>Batas Cakupan</h4><p>Kontras langsung terhadap kasus sepeda.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5.A secara nyata.</p>
  <h4>Kesalahan umum</h4><p>Meniru rangka aluminium sepeda balap untuk dudukan mesin pabrik diam tanpa menghitung biaya.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan dampak pilihan material terhadap profil penampang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat bagaimana diameter dan tebal tabung berubah mengikuti bahan yang dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana diameter dan tebal tabung berubah mengikuti bahan yang dipilih.</p>
  <h4>Poin bahasan</h4><p>Sepeda baja: tabung ramping kuat; sepeda Al: tabung berdiameter lebih besar agar sama kaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menyamai kekakuan lentur tabung baja ramping, rangka aluminium wajib menggunakan tabung luar berdiameter lebih lebar tetapi berdinding cukup tipis sehingga tetap lebih ringan total (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bentuk visual kedua rangka: geometri luar tabung berubah mengikuti modulus elastisitas E materialnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sepeda baja klasik menggunakan tabung atas Ø28 mm, sedangkan rangka aluminium 6061 memakai tabung Ø38–44 mm dengan tebal dinding tipis untuk menyeimbangkan kekakuan E = 69 GPa vs 205 GPa! Latihan: Mengapa rangka aluminium juga tetap jauh lebih tahan karat dari hujan?</p>
  <h4>Batas Cakupan</h4><p>Kaitan erat material dengan geometri tabung.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke batas penampang Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengganti bahan rangka baja menjadi aluminium dengan diameter tabung luar persis sama.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi akhir lingkungan dan proses manufaktur kedua kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melengkapi perbandingan dengan pertimbangan las, korosi, dan ketersediaan stok lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi perbandingan dengan pertimbangan las, korosi, dan ketersediaan stok lokal.</p>
  <h4>Poin bahasan</h4><p>Sepeda Al → pengelasan TIG + perlakuan panas; Lengan pabrik baja → potong + las MIG murah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan material terbaik selalu lolos uji tiga saringan sekaligus: indeks kinerja fungsi, trade-off biaya, serta kemudahan manufaktur dan perawatan (Budynas dan Nisbett, 2020, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek stok profil lokal dan kemampuan bengkel las/pemesinan sebelum mengunci spesifikasi akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bengkel umum daerah, baja profil kotak 40×40×2 mm tersedia di semua toko besi dan mudah dilas MIG murah — mengunci kemenangan total untuk lengan pengangkut! Latihan: Sebutkan 1 tantangan manufaktur rangka sepeda aluminium dibanding baja.</p>
  <h4>Batas Cakupan</h4><p>Integrasi penuh dengan Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan stok pasar lokal Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengunci paduan langka yang sulit dilas di bengkel produksi lokal.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis satu kerangka keputusan untuk dua produk berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyimpulkan bahwa metode Ashby menghasilkan jawaban berbeda justru karena tujuannya berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan bahwa metode Ashby menghasilkan jawaban berbeda justru karena tujuannya berbeda.</p>
  <h4>Poin bahasan</h4><p>Satu kerangka (Translate → Screen → Rank → Document), dua jawaban optimal berbeda!</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan sejati metode Ashby bukan menunjuk satu &#x27;material terbaik di dunia&#x27;, melainkan melahirkan pilihan paling rasional untuk fungsi, tujuan, dan batasan spesifik tiap produk (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan ringkasan 1 kalimat keputusan untuk masing-masing kasus lengkap dengan alasan indeks utamanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka sepeda kota → Aluminium 6061-T6 (menang E^(1/2)/ρ dan tahan karat); Lengan pengangkut pabrik → Baja karbon kotak (menang E^(1/2)/(C_m·ρ) dan mudah dilas). Latihan: Tentukan bahan optimal untuk rangka drone balap memakai kerangka sama.</p>
  <h4>Batas Cakupan</h4><p>Penutup studi kasus utama Buku 63.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan hitung batang tarik Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghafal satu jenis bahan andalan untuk semua kondisi pembebanan berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Menetapkan Indeks Kinerja untuk Batang Tarik Ringan dan Kaku</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu lengkap menurunkan dan menghitung peringkat material bagi batang tarik aksial ringan dan kaku.</p>
  <details>
  <summary><h3>A. Mendefinisikan fungsi, batasan, tujuan, dan variabel bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan kalimat kebutuhan soal ke tabel 4 baris metode Ashby.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kalimat kebutuhan soal ke tabel 4 baris metode Ashby.</p>
  <h4>Poin bahasan</h4><p>Batang panjang L = 1,2 m, beban tarik F = 25 kN, batas perpanjangan ΔL ≤ 1,0 mm, massa minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah Translate yang tegas adalah fondasi agar rumus indeks yang diturunkan sesuai tepat dengan kondisi pembebanan komponen nyata (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi tabel 4 baris: Function (tie rod), Constraints (L tetap, ΔL ≤ 1 mm, tidak luluh), Objective (minimalkan massa m), Free variable (luas penampang A).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan F = 25.000 N, L = 1,2 m, dan ΔL ≤ 0,001 m, kekakuan aksial minimum yang diwajibkan adalah F/ΔL = 25 MN/m! Latihan: Apa yang berubah di baris Constraints bila beban berbalik menjadi tekan panjang?</p>
  <h4>Batas Cakupan</h4><p>Latihan terpandu lengkap langkah demi langkah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan alur 4 langkah Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecekan batas luluh (σ_y) saat merancang batang tarik kaku.</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan indeks kekakuan tarik ringan M = E / ρ</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghilangkan variabel bebas luas penampang A dari persamaan massa menggunakan syarat kekakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan variabel bebas luas penampang A dari persamaan massa menggunakan syarat kekakuan.</p>
  <h4>Poin bahasan</h4><p>m = ρ·A·L dan ΔL = F·L/(A·E) → A = F·L/(E·ΔL) → m = (F·L²/ΔL) · (ρ/E).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menyingkirkan variabel bebas A, seluruh besaran fungsional dan geometri terpisah dari rasio sifat material (ρ/E) sehingga massa minimum tercapai saat M = E/ρ maksimum (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan A ke persamaan m lalu kelompokkan sifat material murni ke satu pecahan di ujung kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai konstanta tugas (F·L²/ΔL) = 25.000 × 1,44 / 0,001 = 36×10⁶ N·m. Untuk bahan mana pun, massa batang tarik langsung dihitung memakai m = 36×10⁶ / (E/ρ) dalam satuan SI murni! Latihan: Turunkan konstanta baru bila panjang L dipendekkan menjadi 0,6 m.</p>
  <h4>Batas Cakupan</h4><p>Penurunan aljabar ringkas satu variabel bebas.</p>
  <h4>Keterkaitan</h4><p>Memperjelas rumus Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Salah menginversi pecahan hingga mencari nilai ρ/E terbesar.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan angka massa nyata 4 kandidat material</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung E/ρ dan massa sesungguhnya dalam kilogram untuk baja, aluminium, titanium, dan CFRP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung E/ρ dan massa sesungguhnya dalam kilogram untuk baja, aluminium, titanium, dan CFRP.</p>
  <h4>Poin bahasan</h4><p>Baja (205 GPa, 7.850), Al 6061 (69 GPa, 2.700), Ti-6Al-4V (114 GPa, 4.430), CFRP searah (130 GPa, 1.550).</p>
  <h4>Definisi &amp; notasi</h4><p>Mengubah rasio E/ρ menjadi massa dalam kg langsung membuktikan bahwa logam struktural umum memiliki kekakuan spesifik yang hampir identik satu sama lain (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung M = E / ρ (dalam GPa / [ton/m³] = MN·m/kg), lalu m = 36 / M (kg).</p>
  <h4>Contoh &amp; latihan</h4><p>Baja: M = 26,1 → m = 1,38 kg; Al 6061: M = 25,6 → m = 1,41 kg; Ti: M = 25,7 → m = 1,40 kg; CFRP searah: M = 83,9 → m = 0,43 kg! Menarik: ketiganya logam seri di ~1,4 kg, hanya CFRP yang memangkas berat 69%! Latihan: Hitung massa batang jika memakai GFRP searah (E = 40 GPa, ρ = 1.900).</p>
  <h4>Batas Cakupan</h4><p>Contoh numerik terverifikasi SI penuh.</p>
  <h4>Keterkaitan</h4><p>Membuktikan pelajaran mengejutkan Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan titanium pasti jauh lebih ringan dari baja untuk batang tarik kaku.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan silang syarat kekuatan luluh (apakah aman dari bengkok?)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan luas penampang A hasil kekakuan juga cukup kuat menahan tegangan F/A di bawah σ_y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan luas penampang A hasil kekakuan juga cukup kuat menahan tegangan F/A di bawah σ_y.</p>
  <h4>Poin bahasan</h4><p>A_min_kaku = F·L/(E·ΔL); σ = F/A → cek σ lebih kecil dari σ_y / SF.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap komponen yang dirancang berdasarkan syarat kekakuan wajib tetap diperiksa kekuatan luluhnya agar tidak gagal permanen saat menerima beban puncak (Budynas dan Nisbett, 2020, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung A dan σ = F/A untuk kandidat terpilih, lalu bandingkan terhadap kekuatan luluh σ_y dengan faktor keamanan SF = 2,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk baja: A = 25.000×1,2/(205×10⁹×0,001) = 146,3 mm² → σ = 170,8 MPa (baja karbon 250 MPa tidak memenuhi SF = 2,0! Butuh baja ≥ 350 MPa atau naikkan A!). Untuk Al 6061-T6: A = 434,8 mm² → σ = 57,5 MPa (sangat aman terhadap σ_y = 276 MPa!). Latihan: Cek σ untuk titanium (A = 263,2 mm²).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi ganda kekakuan + kekuatan.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan pemeriksaan kendala sekunder.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengunci luas penampang A dari syarat ΔL tanpa memeriksa apakah tegangannya melampaui batas luluh.</p>
  </details>
  <details>
  <summary><h3>E. Keputusan akhir dengan mempertimbangkan harga lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan pemenang praktis setelah membandingkan massa, keamanan kekuatan, dan harga bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pemenang praktis setelah membandingkan massa, keamanan kekuatan, dan harga bahan.</p>
  <h4>Poin bahasan</h4><p>Baja ~1,4 kg murah &amp; ramping; Al 6061 ~1,4 kg tahan karat; CFRP ~0,43 kg sangat mahal.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil latihan menegaskan bahwa keputusan akhir memadukan angka indeks M dengan batasan ruang, korosi, dan anggaran proyek (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kandidat paling seimbang antara massa, harga per batang, serta kemudahan ujung sambungan drat/baut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin umum indoor, baja 1045 seharga ~Rp25.000 menang telak; untuk perangkat pesawat atau balap, CFRP 0,43 kg menang meski harganya puluhan kali lipat! Latihan: Tulis 1 alasan mengapa sambungan ujung batang tarik CFRP lebih rumit dibuat dibanding logam.</p>
  <h4>Batas Cakupan</h4><p>Penutup latihan mandiri Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan ketersediaan stok lokal Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di angka E/ρ tertinggi tanpa mengecek biaya maupun kemudahan sambungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Ketersediaan Bentuk Bahan: Pelat, Batang, dan Profil Baku di Pasar Lokal</h2></summary>
<p><strong>Catatan:</strong> Mengingat realitas lapangan bahwa material berindeks terbaik sekalipun tidak berguna bila ukuran bakunya tidak tersedia di pasaran.</p>
  <details>
  <summary><h3>A. Mengenal ukuran stok standar pasar (pelat, batang bulat, pipa, profil)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyesuaikan dimensi desain agar cocok langsung dengan ukuran stok toko besi atau distributor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan dimensi desain agar cocok langsung dengan ukuran stok toko besi atau distributor.</p>
  <h4>Poin bahasan</h4><p>Pelat baja: 1,2; 2; 3; 4; 5; 6 mm; Batang bulat: Ø10, Ø12, Ø16, Ø20, Ø25 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Merancang tebal pelat 3,4 mm atau diameter poros Ø21,5 mm memaksa biaya pemesinan ekstra untuk mengikis ukuran stok standar terdekat (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bulatkan hasil hitungan ketebalan atau diameter ke atas menuju ukuran stok standar terdekat yang tersedia di katalog lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hitungan minimum poros adalah Ø18,2 mm, pilih langsung stok batang Ø20 mm (bukan Ø19 mm langka) agar pas dengan bantalan standar 6004! Latihan: Mengapa ukuran tebal pelat 1,5 mm lebih mudah dicari daripada 1,7 mm?</p>
  <h4>Batas Cakupan</h4><p>Pedoman praktis rekayasa lokal.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan komponen baku Buku 62 Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka desimal hasil kalkulator langsung ke dokumen pemesanan bahan baku.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa ketersediaan grade paduan khusus vs grade umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan paduan populer siap gudang dari paduan eksotis yang menuntut pesanan impor minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan paduan populer siap gudang dari paduan eksotis yang menuntut pesanan impor minimum.</p>
  <h4>Poin bahasan</h4><p>Stok umum lokal: baja A36/SS400, AISI 1045, Al 6061/6063, SS 304; Langka: Ti, Mg, Al 7075 tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak distributor mensyaratkan jumlah pembelian minimum (MOQ) besar untuk paduan non-standar sehingga produk bervolume kecil wajib memilih grade yang selalu tersedia (Ashby, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfirmasikan ketersediaan stok lokal untuk setiap paduan non-umum sebelum membekukan gambar teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti spesifikasi langka Al 2024 menjadi Al 6061-T6 memang sedikit mengubah sifat, tetapi memangkas waktu tunggu dari 10 minggu impor menjadi pengiriman 2 hari dari gudang lokal! Latihan: Sebutkan 1 bahaya menulis spesifikasi material &#x27;Titanium Grade 5&#x27; untuk prototipe bengkel kecil.</p>
  <h4>Batas Cakupan</h4><p>Kesadaran rantai pasok bahan baku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi risiko pemasok tunggal Buku 61 Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Menyalin grade baja khusus buku teks Amerika tanpa mengecek padanan stok lokal.</p>
  </details>
  <details>
  <summary><h3>C. Meminimalkan sisa potongan (nesting/yield) dari ukuran lembaran baku</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari ukuran lembaran pelat standar (misal 1.220 × 2.440 mm) memengaruhi biaya bahan terbuang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari ukuran lembaran pelat standar (misal 1.220 × 2.440 mm) memengaruhi biaya bahan terbuang.</p>
  <h4>Poin bahasan</h4><p>Efisiensi bahan = luas produk / luas lembaran dibeli.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengurangi sedikit panjang sebuah komponen pelat agar muat satu baris ekstra di atas lembaran baku dapat langsung memangkas biaya material hingga 15–25% (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur dimensi komponen kotak mendekati pembagi bulat dari lebar lembaran standar 1.220 mm atau panjang 2.440 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperkecil lebar penutup meja dari 630 mm menjadi 600 mm memungkinkan 2 lembar dipotong bersih dari lebar 1.220 mm (sisa kurang dari 2%) dibanding harus membuang hampir separuh lembar! Latihan: Berapa potongan kotak 400×400 mm muat pada satu lembar 1.220×2.440 mm?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan pemanfaatan bahan makro sederhana.</p>
  <h4>Keterkaitan</h4><p>Mendukung efisiensi biaya Buku 64 &amp; 68.</p>
  <h4>Kesalahan umum</h4><p>Merancang satu pelat selebar 1.250 mm yang melebihi lembaran baku 1.220 mm hanya sebesar 30 mm.</p>
  </details>
  <details>
  <summary><h3>D. Konsistensi ukuran dan mutu bahan antar-pemasok lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mewaspadai variasi toleransi ketebalan maupun sertifikat mutu (mill certificate) pada bahan baku murah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mewaspadai variasi toleransi ketebalan maupun sertifikat mutu (mill certificate) pada bahan baku murah.</p>
  <h4>Poin bahasan</h4><p>Cek apakah komponen kritis butuh sertifikat uji kimia/tarik dari pabrik baja.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk aplikasi struktural berbeban berat atau pengaman keselamatan, tidak cukup hanya membeli &#x27;besi siku&#x27; generik tanpa mengetahui batas luluh minimumnya (Budynas dan Nisbett, 2020, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan kebutuhan: rangka penutup non-kritis cukup grade komersial umum; poros beban besar dan kait angkat wajib disertai sertifikat material.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja komersial tanpa sertifikat bisa memiliki σ_y bervariasi antara 190–260 MPa; pada kait angkat kritis hal ini berbahaya tanpa faktor keamanan dan bukti uji! Latihan: Kapan Anda wajib meminta mill certificate dari pemasok?</p>
  <h4>Batas Cakupan</h4><p>Pengendalian mutu awal bahan baku.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dokumentasi material Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua baja hitam yang dijual di toko bangunan memiliki kekuatan seragam tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan cepat cek ketersediaan sebelum mengunci spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Tiga cek singkat untuk memastikan bahan pilihan benar-benar bisa dibeli minggu ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tiga cek singkat untuk memastikan bahan pilihan benar-benar bisa dibeli minggu ini.</p>
  <h4>Poin bahasan</h4><p>Ada bentuk bakunya? Ada grade lokalnya? Harga sesuai estimasi?</p>
  <h4>Definisi &amp; notasi</h4><p>Menyelesaikan cek tiga baris tersebut sebelum merilis gambar kerja menghindarkan revisi darurat akibat stok kosong di tengah produksi (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan ukuran stok terdekat di catatan gambar (misal &#x27;dari pelat t = 3,0 mm standar&#x27;).</p>
  <h4>Contoh &amp; latihan</h4><p>Spesifikasi &#x27;Al 6061-T6 profil kotak 40×40×2 mm&#x27; langsung diverifikasi tersedia di 2 pemasok lokal dengan harga Rp52.000/kg sebelum gambar disetujui. Latihan: Sebutkan 1 tindakan cepat bila grade pilihan ternyata kosong di seluruh kota.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab ketersediaan pasar lokal.</p>
  <h4>Keterkaitan</h4><p>Menuju bahasan material daur pakai Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menunggu bagian pembelian melaporkan &#x27;stok tidak ada&#x27; setelah seluruh cetakan siap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Material Daur Pakai dan Konsekuensinya pada Pilihan Paduan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Memahami peluang ekonomi dan lingkungan dari bahan daur ulang serta batas teknisnya pada sifat mekanis dan keandalan.</p>
  <details>
  <summary><h3>A. Peluang dan batasan logam daur ulang (baja &amp; aluminium sekunder)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui bahwa baja dan aluminium dapat didaur ulang berkali-kali dengan penghematan energi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa baja dan aluminium dapat didaur ulang berkali-kali dengan penghematan energi besar.</p>
  <h4>Poin bahasan</h4><p>Aluminium sekunder menghemat ~95% energi peleburan dibanding bauksit primer!</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan logam daur ulang menekan jejak karbon produk secara dramatis namun menuntut pengendalian pengotor kimia untuk komponen berkinerja tinggi (Ashby, 2017, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan paduan standar mudah didaur ulang (seperti Al 6061/ADC12 atau baja karbon umum) dan hindari mencampur terlalu banyak jenis logam yang sulit dipisahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Aluminium tuang daur ulang sangat cocok untuk blok gearbox dan kaki lampu non-kritis, menghemat energi peleburan besar dengan sifat mekanis tetap memadai! Latihan: Mengapa baja sangat mudah dipisahkan dari tumpukan limbah di pabrik daur ulang?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan keberlanjutan material sekilas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke prinsip modular daur ulang Buku 61 Bab 21.D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh logam daur ulang pasti berkualitas buruk dan lemah.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan sifat pada polimer daur ulang (regrind/PCR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami pemendekan rantai molekul polimer akibat panas dan geseran selama proses daur ulang berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pemendekan rantai molekul polimer akibat panas dan geseran selama proses daur ulang berulang.</p>
  <h4>Poin bahasan</h4><p>Kekuatan bentur &amp; tampilan warna dapat sedikit menurun; tidak seragam antar-batch.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari logam, polimer termoplastik mengalami degradasi rantai ringan tiap kali dilelehkan ulang sehingga sifat ketangguhan dan keseragaman warnanya perlu diuji lebih ketat (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai memakai polimer daur ulang pada bagian dalam non-struktural atau campurkan persentase terkendali (misal 20–30% regrind) bersama resin murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan 100% ABS daur ulang tanpa uji cocok untuk penutup dalam yang gelap dan tidak terlihat, namun bisa kurang konsisten untuk engsel lentur tipis! Latihan: Mengapa polimer termoset jauh lebih sulit didaur ulang dibanding termoplastik?</p>
  <h4>Batas Cakupan</h4><p>Batasan umum polimer daur ulang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi gambaran polimer Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai 100% plastik daur ulang tak teruji pada komponen keselamatan kritis atau kontak pangan.</p>
  </details>
  <details>
  <summary><h3>C. Pentingnya penandaan kode material untuk memudahkan daur ulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menambahkan simbol identifikasi kecil pada cetakan plastik agar dapat dipilah di akhir umur produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan simbol identifikasi kecil pada cetakan plastik agar dapat dipilah di akhir umur produk.</p>
  <h4>Poin bahasan</h4><p>Simbol standar &gt;ABS&lt;, &gt;PP&lt;, &gt;PA6-GF30&lt; dicetak timbul di sisi dalam casing.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen plastik yang tidak memiliki tanda kode jenis polimer hampir pasti berakhir di tempat pembuangan karena pekerja pemilah tidak bisa membedakannya secara kasat mata (Ashby, 2017, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Minta penandaan kode material pada cetakan bagian dalam komponen plastik berberat di atas 25 g.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencetak tanda &#x27;&gt;PP&lt;&#x27; kecil di bawah tutup kotak makanan memungkinkan pabrik daur ulang memisahkan PP murni dari HDPE sehingga nilai jual limbah plastiknya naik! Latihan: Mengapa bagian yang ditempel cat tebal atau lem logam sulit didaur ulang?</p>
  <h4>Batas Cakupan</h4><p>Praktik ramah lingkungan sederhana.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan catatan gambar Buku 62 &amp; 64.</p>
  <h4>Kesalahan umum</h4><p>Mencampur ABS, PC, dan PP menjadi satu produk tanpa label jenis plastik.</p>
  </details>
  <details>
  <summary><h3>D. Meminimalkan jumlah variasi paduan dalam satu produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurangi campuran paduan eksotis agar komponen bekas mudah diproses ulang sebagai satu aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi campuran paduan eksotis agar komponen bekas mudah diproses ulang sebagai satu aliran.</p>
  <h4>Poin bahasan</h4><p>Dari 5 jenis plastik berbeda menjadi 1–2 jenis utama saja (mono-material design).</p>
  <h4>Definisi &amp; notasi</h4><p>Merancang produk dengan sedikit jenis material yang berbeda tidak hanya mempermudah daur ulang akhir umur, tetapi juga menyederhanakan pembelian stok dan menurunkan harga satuan (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa BOM: bila 4 komponen plastik kecil bisa semuanya memakai PP yang sama, satukan spesifikasinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyeragamkan bodi, tutup, dan pegangan menjadi satu jenis PP berwarna senada mempermudah daur ulang 100% tanpa perlu pembongkaran pemilahan! Latihan: Sebutkan 1 keuntungan bisnis langsung dari memakai lebih sedikit jenis material di satu pabrik.</p>
  <h4>Batas Cakupan</h4><p>Strategi penyederhanaan material berkelanjutan.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan standardisasi Buku 62 Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai 6 jenis plastik berbeda hanya untuk membedakan tekstur halus di tiap sisi produk.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan posisi daur pakai dalam dokumen spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menempatkan keberlanjutan sebagai kriteria tambahan yang jujur dan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan keberlanjutan sebagai kriteria tambahan yang jujur dan terukur.</p>
  <h4>Poin bahasan</h4><p>Boleh pakai daur ulang? Ya (non-kritis) / Terkontrol (uji batch) / Tidak (medis/kritis tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Menulis batas penggunaan bahan daur ulang secara transparan sejak fase seleksi material menghindari konflik antara klaim ramah lingkungan dan keamanan produk (Ashby, 2017, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan kategori di catatan BOM masing-masing komponen utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka dalam memakai baja karbon sekunder (lolos uji tarik), sedangkan perisai bening kacamata pengaman tetap memakai PC murni agar jernih dan tangguh! Latihan: Kategori mana paling pas untuk casing luar kotak penyimpanan perkakas?</p>
  <h4>Batas Cakupan</h4><p>Penutup bab daur pakai sekilas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dokumentasi alasan material Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim produk 100% ramah lingkungan tanpa menguji apakah umurnya menjadi jauh lebih pendek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Dokumentasi Alasan Pemilihan Material dalam Berkas Rancangan Produk</h2></summary>
<p><strong>Catatan:</strong> Mencatat bukti, angka indeks, asumsi lingkungan, serta alternatif cadangan agar keputusan material tahan uji audit dan mudah direvisi.</p>
  <details>
  <summary><h3>A. Mengapa tidak cukup hanya menulis nama material di gambar kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa gambar kerja hanya menjawab &#x27;APA bahannya&#x27;, bukan &#x27;MENGAPA bahan itu dipilih&#x27;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa gambar kerja hanya menjawab &#x27;APA bahannya&#x27;, bukan &#x27;MENGAPA bahan itu dipilih&#x27;.</p>
  <h4>Poin bahasan</h4><p>Tanpa alasan tertulis, penggantian bahan sembarangan di masa depan dapat merusak produk!</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika bagian pengadaan mengusulkan mengganti bahan demi menghemat 5%, dokumentasi alasan pemilihan material langsung menyelamatkan insinyur dari menyetujui penggantian yang diam-diam melanggar kekakuan atau batas suhu (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan satu lembar ringkas &#x27;Catatan Seleksi Material&#x27; untuk setiap komponen kritis bertanda bintang (*).</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan tertulis menjelaskan mengapa tutup pompa memakai EPDM (bukan NBR): &#x27;terpapar air panas 90 °C dan klorin&#x27;. Tanpa catatan itu, staf pembelian bisa menggantinya ke NBR murah yang langsung retak 2 minggu! Latihan: Beri 1 contoh bahaya lain akibat ketiadaan catatan alasan material.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola dokumen teknis rekayasa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsip alasan konsep Buku 61 Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan hanya kata &#x27;Aluminium&#x27; atau &#x27;Plastik&#x27; di kolom material tanpa alasan maupun kondisi temper.</p>
  </details>
  <details>
  <summary><h3>B. Isi standar 1 lembar ringkasan pemilihan material komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Format singkat 5 bagian yang langsung dapat dibaca insinyur lain dalam 2 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Format singkat 5 bagian yang langsung dapat dibaca insinyur lain dalam 2 menit.</p>
  <h4>Poin bahasan</h4><p>Fungsi &amp; beban | Syarat lingkungan | Indeks M &amp; tabel kandidat | Alasan pilih &amp; cadangan | Catatan proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar standar lima bagian menyingkap seluruh alur berpikir Translate → Screen → Rank → Document tanpa membebani tim dengan laporan panjang bertele-tele (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satu tabel kecil berisi 3 kandidat teratas dengan kolom E, σ_y, ρ, harga, dan skor indeks M.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar poros utama mencatat: torsi 50 N·m, ruang kering, M = G^(1/2)/ρ, dipilih AISI 1045 (stok lokal melimpah, Rp18.000/kg), cadangan AISI 1020 dengan diameter +12%. Latihan: Bagian mana dari 5 baris tersebut yang paling penting dibaca oleh tim pembelian?</p>
  <h4>Batas Cakupan</h4><p>Templat dokumentasi ringkas siap pakai.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke buku lanjutan Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Membuat lembar alasan sepanjang 15 halaman salin-tempel teori umum tanpa angka komponen.</p>
  </details>
  <details>
  <summary><h3>C. Menuliskan kode standar lengkap termasuk kondisi perlakuan panas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah kekeliruan pemesanan bahan akibat kode material tidak lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kekeliruan pemesanan bahan akibat kode material tidak lengkap.</p>
  <h4>Poin bahasan</h4><p>Contoh lengkap: Al 6061-T6 (ASTM B209) atau AISI 1045 (dingin-tarik), bukan &#x27;Al&#x27; atau &#x27;Besi&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Menulis nama keluarga umum tanpa grade dan kondisi perlakuan panas membuat kekuatan aktual bahan yang diterima bengkel bisa meleset hingga 3–5 kali lipat (Budynas dan Nisbett, 2020, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan tiga unsur pada spesifikasi final: sistem standar, nomor grade, dan kondisi temper/pengerjaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menulis &#x27;SS 304&#x27; jauh lebih aman daripada &#x27;Stainless&#x27;; menulis &#x27;Al 6061-T6&#x27; menjamin σ_y ≈ 276 MPa (bukan 55 MPa kondisi lunak)! Latihan: Sebutkan 1 bahaya bila hanya menulis &#x27;baja&#x27; di kolom bahan poros mesin.</p>
  <h4>Batas Cakupan</h4><p>Standar penulisan spesifikasi bahan.</p>
  <h4>Keterkaitan</h4><p>Menopang konsistensi pemasok Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai istilah pasaran informal seperti &#x27;besi bagus&#x27; atau &#x27;plastik keras&#x27; di gambar produksi.</p>
  </details>
  <details>
  <summary><h3>D. Mencantumkan satu material alternatif cadangan yang sah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melindungi produksi saat harga naik drastis atau stok utama mendadak habis di pasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi produksi saat harga naik drastis atau stok utama mendadak habis di pasaran.</p>
  <h4>Poin bahasan</h4><p>Kandidat #2 hasil tabel peringkat Ashby disimpan sebagai alternatif resmi disetujui.</p>
  <h4>Definisi &amp; notasi</h4><p>Menyimpan satu alternatif material setara yang telah lolos cek lingkungan dan kekuatan menghemat waktu uji ulang darurat ketika terjadi kelangkaan pasok (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis secara jelas apakah alternatif butuh penyesuaian ukuran (misal tebal +0,5 mm) atau langsung tukar sama ukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila stok pelat Al 5052 kosong, catatan mengizinkan tukar ke Al 6061-O untuk bagian tekuk ringan dengan pemeriksaan radius tekuk ulang! Latihan: Mengapa alternatif cadangan harus dihitung terlebih dahulu sebelum produksi dimulai?</p>
  <h4>Batas Cakupan</h4><p>Mitigasi risiko pasok bahan baku.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip multi-source Buku 61 Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui bahan pengganti darurat lewat telepon tanpa mengecek sifat mekanisnya.</p>
  </details>
  <details>
  <summary><h3>E. Tinjauan cepat dokumen sebelum diserahkan ke manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Tiga cek akhir untuk memastikan catatan material lengkap dan tidak saling bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tiga cek akhir untuk memastikan catatan material lengkap dan tidak saling bertentangan.</p>
  <h4>Poin bahasan</h4><p>Grade lengkap? Sumber data dicatat? Cocok dengan catatan proses Buku 64?</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan akhir singkat memastikan berkas desain selaras 100% antara gambar CAD, tabel BOM, dan dokumen pembelian bahan baku (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan ejaan kode material di gambar kerja dan BOM agar tidak ada beda satu angka (misal 6061 vs 6063).</p>
  <h4>Contoh &amp; latihan</h4><p>Salah ketik &#x27;SS 316&#x27; menjadi &#x27;SS 304&#x27; pada BOM dapat membuat katup air laut cepat berkarat; cek silang satu menit mencegah kesalahan mahal tersebut! Latihan: Sebutkan 1 data penting yang wajib ada di sebelah angka kekuatan luluh.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab dokumentasi alasan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan batas indeks tanpa bentuk penampang Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan dokumen tanpa pernah menyinkronkan kode bahan di gambar dan BOM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Batas Pemeringkatan Indeks tanpa Memeriksa Bentuk Penampang Tersedia</h2></summary>
<p><strong>Catatan:</strong> Menyadari bahwa indeks kinerja murni hanya mengasumsikan bentuk padat tetap, padahal efisiensi profil berongga (shape factor) bisa mengubah pemenang.</p>
  <details>
  <summary><h3>A. Pengenalan konsep faktor bentuk (shape factor φ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa pipa berongga atau balok I jauh lebih kaku per kg daripada batang padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa pipa berongga atau balok I jauh lebih kaku per kg daripada batang padat.</p>
  <h4>Poin bahasan</h4><p>Kekakuan lentur bergantung pada E · φ_e; bentuk berongga memperbesar momen inersia I di luar massa!</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeringkatan indeks material sederhana seperti E^(1/2)/ρ hanya sah apabila semua kandidat memiliki bentuk penampang yang sama persis; mengganti bentuk menjadi profil berongga bisa mengalahkan keunggulan bahan ringan (Ashby, 2017, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua langkah: perbaiki bentuk penampang (φ) DAN pilih material (M) — indeks gabungan untuk balok kaku adalah (φ_e · E)^(1/2) / ρ.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabung baja berdinding tipis berdiameter lebih lebar dapat memiliki kekakuan lentur per kg lebih tinggi dari batang aluminium padat pejal! Latihan: Mengapa rangka sepeda modern selalu memakai tabung berongga dan tidak pernah batang padat?</p>
  <h4>Batas Cakupan</h4><p>Pengantar konsep shape factor; optimasi bentuk lanjut ada di Buku 09 Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas asumsi Bab 2.C dan Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan material A pasti lebih baik dari B tanpa membandingkan bentuk profil yang tersedia di pasar.</p>
  </details>
  <details>
  <summary><h3>B. Keterbatasan membuat profil tipis pada material tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari mengapa baja dapat dibentuk profil super tipis sementara bahan getas tidak bisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari mengapa baja dapat dibentuk profil super tipis sementara bahan getas tidak bisa.</p>
  <h4>Poin bahasan</h4><p>Batas tekuk lokal (local buckling) &amp; batas proses manufaktur membatasi nilai maksimum φ.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap material dan proses memiliki batas kelangsingan dinding (R/t) maksimum sebelum dinding tipis terlipat keriput (buckling) atau tidak bisa diekstrusi/dicor (Ashby, 2017, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah profil berongga tipis yang Anda harapkan benar-benar dapat dibuat oleh proses yang dipilih (ekstrusi, tekuk pelat, atau roll forming).</p>
  <h4>Contoh &amp; latihan</h4><p>Aluminium sangat mudah diekstrusi menjadi profil rumit berongga dengan banyak rusuk dalam satu tarikan, sedangkan baja lebih sering ditekuk-las atau dibuat pipa bulat/kotak standar. Latihan: Sebutkan 1 bahaya bila dinding pipa logam dibuat terlalu tipis seperti kertas.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan praktis batasan kelangsingan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke pilihan proses Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan dinding beton atau plastik getas dapat dibuat setipis pelat baja 0,5 mm.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa kayu dan polimer sering diuntungkan profil berusuk/I</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat cara desainer menaikkan kekakuan material bermodulus E rendah memakai rusuk penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat cara desainer menaikkan kekakuan material bermodulus E rendah memakai rusuk penguat.</p>
  <h4>Poin bahasan</h4><p>Penambahan rusuk (ribs) pada plastik cetak injeksi menaikkan I tanpa menebalkan dinding penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekurangan modulus rendah E pada polimer dapat sebagian besar diimbangi melalui desain rusuk dan cangkang melengkung yang mudah dicetak tanpa menambah banyak massa (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ketebalan rusuk plastik sekitar 50–60% ketebalan dinding utama agar tidak menimbulkan cekungan di sisi luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak wadah plastik 2 mm dengan rusuk dalam setinggi 8 mm terasa sama kokohnya dengan kotak polos setebal 5 mm namun jauh lebih ringan dan cepat didinginkan di cetakan! Latihan: Mengapa kardus bergelombang jauh lebih kaku daripada kertas datar dengan berat sama?</p>
  <h4>Batas Cakupan</h4><p>Prinsip efisiensi bentuk pada material ringan.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan aturan DFM Buku 62 Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Menambah kekakuan casing plastik dengan menebalkan seluruh dinding hingga 8 mm pejal.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi ulang peringkat bila kandidat terbatas pada stok profil berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguji contoh nyata ketika baja profil pipa bersaing melawan aluminium batang padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji contoh nyata ketika baja profil pipa bersaing melawan aluminium batang padat.</p>
  <h4>Poin bahasan</h4><p>Indeks gabungan balok kaku: M_gab = (φ_e · E)^(1/2) / ρ.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam praktik bengkel, peringkat akhir selalu dihitung dari penampang aktual yang benar-benar tersedia di katalog, bukan dari bentuk hipotesis seragam (Ashby, 2017, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil luas A dan momen inersia I asli dari katalog profil toko, lalu hitung langsung kekakuan (E·I) dibagi massa per meter (ρ·A).</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung (E·I)/(ρ·A) langsung memakai data tabel pipa baja vs profil aluminium memastikan tidak ada bias bentuk tersembunyi dalam keputusan akhir! Latihan: Besaran katalog apa yang harus dibandingkan untuk menguji dua profil balok berbeda bentuk?</p>
  <h4>Batas Cakupan</h4><p>Cara praktis menghindari bias bentuk.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemakaian katalog lokal Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan momen inersia I profil katalog dan hanya membandingkan angka E^(1/2)/ρ.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan kehati-hatian memakai indeks sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup bab dengan 3 cek singkat sebelum mempercayai urutan peringkat M murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup bab dengan 3 cek singkat sebelum mempercayai urutan peringkat M murni.</p>
  <h4>Poin bahasan</h4><p>Bentuk sama? Dinding cukup tebal dari tekuk lokal? Tersedia di katalog lokal?</p>
  <h4>Definisi &amp; notasi</h4><p>Kesadaran atas batas indeks sederhana menjadikan seorang insinyur jauh lebih bijak menggunakan hasil analisis Ashby di dunia produksi nyata (Budynas dan Nisbett, 2020, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis asumsi bentuk penampang (padat/pipa/pelat) tepat di samping judul setiap perhitungan indeks M.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan &#x27;M = E^(1/2)/ρ (asumsi penampang persegi padat)&#x27; langsung mengingatkan tim untuk meninjau ulang bila di tengah proyek desain beralih ke pipa berongga! Latihan: Sebutkan 1 kasus di mana shape factor tidak berpengaruh sama sekali (selalu sama dengan 1).</p>
  <h4>Batas Cakupan</h4><p>Penutup bab batas bentuk penampang.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bab akhir kapan komposit layak Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan angka indeks M tanpa memeriksa asumsi bentuk yang melandasinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kapan Komposit Layak Menggantikan Logam pada Komponen Struktur Ringan</h2></summary>
<p><strong>Catatan:</strong> Sintesis akhir Buku 63: menimbang secara dingin kapan keunggulan luar biasa komposit serat benar-benar sepadan dengan biaya dan kompleksitasnya.</p>
  <details>
  <summary><h3>A. Lonjakan kinerja komposit CFRP/GFRP dibanding logam struktural</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengkuantifikasi keunggulan kekakuan dan kekuatan spesifik serat karbon serta kaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi keunggulan kekakuan dan kekuatan spesifik serat karbon serta kaca.</p>
  <h4>Poin bahasan</h4><p>CFRP searah: E/ρ ≈ 84 (3,2× baja &amp; aluminium!); GFRP: tangguh, tahan korosi, terjangkau.</p>
  <h4>Definisi &amp; notasi</h4><p>Komposit serat terus-menerus menembus langit-langit kinerja logam pada komponen yang sangat peka terhadap berat sekaligus tahan lelah dan korosi alami (Ashby, 2017, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah arah beban komponen dominan searah atau dua arah sebelum memakai angka performa searah serat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lengan drone atau tiang layang balap, CFRP searah memangkas massa hingga 55–65% dibanding aluminium dengan kekakuan lebih tinggi! Latihan: Mengapa performa komposit turun drastis bila serat disusun acak atau dibebani tegak lurus serat?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan strategis pengantar; mekanika lamina lanjut di luar cakupan Buku 63.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengenalan keluarga komposit Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai kekuatan searah serat CFRP untuk hitungan komponen berbeban segala arah (isotropik).</p>
  </details>
  <details>
  <summary><h3>B. Lima alasan utama mengapa logam tetap menang di mayoritas produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan hambatan nyata komposit: harga bahan, waktu cetak lama, sulit disambung, tak ulet saat jatuh, dan sulit didaur ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hambatan nyata komposit: harga bahan, waktu cetak lama, sulit disambung, tak ulet saat jatuh, dan sulit didaur ulang.</p>
  <h4>Poin bahasan</h4><p>Harga, proses manufaktur lambat, sambungan baut rawan robek, deteksi retak dalam sulit, daur ulang rumit.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengganti logam dengan komposit tanpa mempertimbangkan ongkos cetakan, perakitan sambungan, dan perbaikan lapangan sering berakhir membengkakkan biaya total hingga 5–10 kali lipat (Dieter dan Schmidt, 2013, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelima hambatan ini satu per satu: jika produk bukan aplikasi ultra-ringan bernilai tinggi, aluminium atau baja hampir selalu lebih rasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka rak gudang atau meja bengkel, baja yang dapat dilas cepat dalam menit dan didaur ulang 100% mengalahkan komposit jauh dalam setiap ukuran ekonomi! Latihan: Mengapa lubang baut pada pelat karbon membutuhkan ring lebar atau sisipan logam (insert)?</p>
  <h4>Batas Cakupan</h4><p>Penyeimbang objektif terhadap promosi komposit.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke trade-off berat vs biaya Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengusulkan rangka serat karbon hanya karena terlihat modern pada produk berbiaya ketat.</p>
  </details>
  <details>
  <summary><h3>C. Menilai titik impas nilai berat (value of mass saved)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung apakah produk kita berada di zona biaya tinggi yang membenarkan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung apakah produk kita berada di zona biaya tinggi yang membenarkan komposit.</p>
  <h4>Poin bahasan</h4><p>Pesawat/satelit/balap (Rp jutaan/kg hemat) → komposit layak; produk umum (Rp puluhan rb/kg) → logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai penghematan energi bahan bakar atau peningkatan muatan angkut selama masa pakai produk adalah satu-satunya dasar rasional membenarkan harga tinggi komposit (Ashby, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ΔBiaya/ΔMassa komposit (dari Bab 5.B) terhadap nilai jual/hemat energi tiap kg pengurangan massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pesawat komersial, 1 kg penghematan berat dapat menghemat ribuan liter avtur selama 20 tahun operasi sehingga komposit sangat menguntungkan; pada kursi dapur hal tersebut tidak berlaku! Latihan: Sebutkan 1 produk olahraga atau transportasi darat di mana GFRP lebih masuk akal daripada CFRP.</p>
  <h4>Batas Cakupan</h4><p>Analisis kelayakan aplikasi berbasis nilai.</p>
  <h4>Keterkaitan</h4><p>Menyatukan tema berat-biaya sepanjang Buku 63.</p>
  <h4>Kesalahan umum</h4><p>Memilih CFRP pada mesin stasioner yang tidak pernah berpindah tempat.</p>
  </details>
  <details>
  <summary><h3>D. Solusi hibrida: hanya lapisi atau ganti bagian paling kritis saja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menikmati keunggulan komposit tanpa harus mencetak seluruh produk dari serat karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menikmati keunggulan komposit tanpa harus mencetak seluruh produk dari serat karbon.</p>
  <h4>Poin bahasan</h4><p>Rangka utama aluminium + lengan/tutup komposit; atau penguatan lokal serat pada titik tegangan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan hibrida logam-komposit menekan biaya material sekaligus mempertahankan kemudahan sambungan baut dan ulir pada bagian logamnya (Budynas dan Nisbett, 2020, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi satu sub-komponen paling ringan-kritis atau paling butuh redaman getar, biarkan bagian sisanya tetap memakai logam atau polimer murah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bodi mesin cetak atau robot ringan, tiang rangka tetap memakai profil aluminium 6061 murah sementara lengan ujung yang berayun cepat memakai pipa CFRP agar inersia turun drastis! Latihan: Sebutkan 1 keunggulan memakai pipa komposit dengan ujung sambungan aluminium yang direkatkan.</p>
  <h4>Batas Cakupan</h4><p>Strategi perancangan hibrida praktis.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip lokal TRIZ Buku 61 Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh rakitan menjadi komposit penuh saat hanya 1 bagian ujung yang sensitif inersia.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis akhir Buku 63 dan jembatan menuju Buku 64</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum seluruh kompetensi pemilihan material cerdas metode Ashby menuju proses pembuatan produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh kompetensi pemilihan material cerdas metode Ashby menuju proses pembuatan produk.</p>
  <h4>Poin bahasan</h4><p>Sifat → Indeks M → Lingkungan → Berat vs Biaya → Stok Lokal → Dokumentasi → Buku 64.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan tuntasnya penerapan indeks Ashby, verifikasi kekakuan-kekuatan, trade-off biaya, dan dokumentasi spesifikasi lengkap pada Buku 63, pembaca telah siap menghubungkan material pilihan ke proses manufaktur paling ekonomis di Buku 64 (Ashby, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar cek penutup 4 poin: (1) fungsi &amp; indeks M cocok; (2) lingkungan aman; (3) biaya &amp; stok lokal terkonfirmasi; (4) catatan proses siap diserahkan ke Buku 64.</p>
  <h4>Contoh &amp; latihan</h4><p>Baik rangka aluminium 6061 sepeda kota, lengan baja kotak mesin pabrik, maupun pipa CFRP robot cepat kini memiliki alasan matematis dan ekonomis tertulis yang siap diproduksi di Buku 64! Latihan: Tulis 1 alasan mengapa Buku 63 wajib diselesaikan sebelum mengunci biaya cetakan di Buku 64.</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Blueprint Buku 63 (merujuk Buku 09 Metalurgi untuk peta penuh).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 63 langsung ke Buku 64 (Proses Pembuatan / DFM).</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke manufaktur massal tanpa meninjau kembali keselarasan antara desain, material, dan proses.</p>
  </details>
</details>
