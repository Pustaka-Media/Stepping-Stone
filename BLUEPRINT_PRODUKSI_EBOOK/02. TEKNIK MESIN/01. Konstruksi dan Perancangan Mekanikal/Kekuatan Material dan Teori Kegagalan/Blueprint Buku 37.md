<h1>Lingkaran Mohr: Tegangan Kombinasi dan Tegangan Utama</h1>
<h2>Daftar Bab Buku 37</h2>
<p><strong>Batas Cakupan:</strong> Tegangan bidang dan tegangan tiga dimensi; transformasi tegangan dan regangan; lingkaran Mohr (titik pusat dan jari-jari); tegangan utama dan tegangan geser maksimum; regangan bidang; aplikasi pada bejana tekan dinding tipis (tegangan hoop dan longitudinal). TIDAK membahas teori kegagalan (milik Buku 38 (Konstruksi dan Perancangan Mekanikal)) dan tidak membahas analisis berbasis elemen hingga.</p>
<details><summary><h2>Bab 1: Keadaan Tegangan Bidang pada Elemen Kecil Dua Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun cara membaca keadaan tegangan pada elemen kecil melalui pemeriksaan hitungan, pengendalian kesalahan, pemilihan keputusan teknis, dan prosedur hitung yang dapat ditelusuri.</p>
<details><summary><h3>A. Keadaan Tegangan Bidang pada Elemen Kecil Dua Dimensi: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa konsistensi hasil tegangan kombinasi dengan dua jalur hitung yang independen sebelum angka dipakai dalam evaluasi komponen.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan sumbu x dan y serta tanda tegangan normal tarik dan geser.</li><li>Hitung pusat lingkaran dan jari-jari dari komponen awal.</li><li>Bandingkan tegangan utama dengan pemeriksaan invarian jumlah tegangan normal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keadaan tegangan bidang berarti komponen pada arah z diabaikan, sedangkan tegangan dalam bidang x-y dapat mencakup tegangan normal dan geser.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σx = 72 MPa, σy = 18 MPa, dan τxy = 24 MPa, C = (σx + σy)/2 = 45 MPa; R = √[((σx − σy)/2)² + τxy²] = √(27² + 24²) = 36,1 MPa. Maka σ1 = 81,1 MPa dan σ2 = 8,9 MPa; jumlahnya 90 MPa, sama dengan σx + σy.</p>
<h4>Contoh &amp; latihan</h4><p>Perhitungan tersebut lolos pemeriksaan jumlah, dan hasil perkalian akar memberi R sekitar 36,1 MPa. Latihan: jika σx = 40 MPa, σy = 10 MPa, τxy = 0, hitung kedua tegangan utama (kunci: 40 MPa dan 10 MPa).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini menguji aritmetika dan konsistensi tanda, bukan kecukupan kekuatan material, mutu fabrikasi, atau pengaruh tegangan lokal di takik.</p>
<h4>Keterkaitan</h4><p>Setelah angka tervalidasi, subbab berikutnya mengidentifikasi kekeliruan pengukuran dan interpretasi yang dapat mengubah hasil meskipun operasi.</p>
<p><strong>Sumber:</strong> Rujukan persamaan: R. C. Hibbeler, Mechanics of Materials, pembahasan transformasi tegangan bidang.</p>
</details>
<details><summary><h3>B. Keadaan Tegangan Bidang pada Elemen Kecil Dua Dimensi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali sumber selisih antara sketsa teknis, pengukuran lapangan, dan hasil hitungan tegangan kombinasi.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan orientasi bidang tempat komponen bekerja dari arah normal bidang itu.</li><li>Catat konvensi tanda geser secara konsisten pada keempat sisi elemen.</li><li>Jangan mencampur satuan tekanan, gaya, panjang, dan luas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser positif bergantung pada konvensi sumbu dan pasangan arah gaya pada muka elemen. Kesalahan tanda tidak selalu mengubah besar jari-jari lingkaran, tetapi dapat membalik sudut orientasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan utama, arah bidang diperoleh dari tan(2θp) = 2τxy/(σx − σy). Bila σx = 50 MPa, σy = 20 MPa, dan τxy = −15 MPa, maka tan(2θp) = −1;</p>
<h4>Contoh &amp; latihan</h4><p>Pada data itu, 2θp dapat dinyatakan sebagai −45° atau sudut ekuivalen yang berbeda 180°, sehingga θp = −22,5° modulo 90°. Latihan: untuk τxy = +10 MPa dengan σx − σy = 20 MPa, tentukan tan(2θp) (kunci: 1).</p>
<h4>Batas Cakupan</h4><p>Orientasi hasil hitung hanya bermakna jika gambar elemen, arah sumbu, dan sisi acuan sesuai dengan penandaan benda kerja.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini menjadi masukan bagi keputusan desain: nilai numerik harus dipilih bersama konteks arah, lokasi, dan asumsi model.</p>
<p><strong>Sumber:</strong> Konvensi transformasi merujuk Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Keadaan Tegangan Bidang pada Elemen Kecil Dua Dimensi: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun keputusan teknis berbasis keluaran tegangan bidang tanpa melampaui ruang lingkup evaluasi yang ditetapkan.</p>
<h4>Poin bahasan</h4><ul><li>Laporkan nilai dan orientasi, bukan hanya satu angka maksimum.</li><li>Nyatakan lokasi elemen yang dianalisis serta beban yang bekerja.</li><li>Pisahkan hasil transformasi tegangan dari penilaian kelayakan komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir pada bab ini adalah penetapan keluaran analisis yang layak diteruskan ke proses desain lain, disertai alasan pemilihan nilai representatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Tegangan geser maksimum dalam bidang sama dengan R, yakni √[((σx − σy)/2)² + τxy²]. Untuk σx = 30 MPa, σy = −10 MPa, dan τxy = 30 MPa, diperoleh R = √(20² + 30²) = 36,1 MPa;</p>
<h4>Contoh &amp; latihan</h4><p>Catatan desain dapat menyebutkan σ1 tarik 46,1 MPa, σ2 tekan 26,1 MPa, serta geser maksimum bidang 36,1 MPa, masing-masing pada orientasi terkait. Latihan: untuk σx = σy = 12 MPa dan τxy = 5 MPa, tentukan R (kunci: 5 MPa).</p>
<h4>Batas Cakupan</h4><p>Nilai tersebut tidak menilai faktor keamanan, kelelahan, konsentrasi tegangan, maupun kemungkinan tegangan di luar bidang.</p>
<h4>Keterkaitan</h4><p>Pelaporan yang dapat ditinjau ulang memerlukan notasi dan satuan yang seragam, dibahas pada bagian selanjutnya.</p>
<p><strong>Sumber:</strong> Formulasi tegangan bidang sejalan dengan Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>D. Keadaan Tegangan Bidang pada Elemen Kecil Dua Dimensi: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan penulisan besaran agar pembaca dapat menafsirkan sketsa, tabel, dan hasil komputasi tanpa menebak konvensinya.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan σx dan σy untuk tegangan normal pada muka dengan normal sumbu terkait.</li><li>Tuliskan τxy sebagai komponen geser dengan urutan indeks yang dinyatakan.</li><li>Cantumkan satuan pada data masukan serta keluaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>σ menyatakan tegangan normal, τ menyatakan tegangan geser, dan indeks menunjukkan orientasi komponen dalam sistem koordinat. MPa setara dengan N/mm²;</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungan satuan yang berguna ialah 1 MPa = 1 N/mm² dan 1 GPa = 1000 MPa. Untuk keadaan tegangan bidang, σz = τxz = τyz = 0 merupakan asumsi idealisasi, bukan pernyataan bahwa semua benda nyata bebas tegangan arah tebal.</p>
<h4>Contoh &amp; latihan</h4><p>Bila data uji mencatat σx = 0,08 GPa, konversinya menjadi 80 MPa. Tegangan geser 12 N/mm² juga sama dengan 12 MPa. Latihan: ubah 0,035 GPa menjadi MPa (kunci: 35 MPa).</p>
<h4>Batas Cakupan</h4><p>Notasi berbeda dapat ditemukan pada buku atau perangkat ukur; jangan menyalin tanda tanpa memeriksa definisi sumbu.</p>
<h4>Keterkaitan</h4><p>Dengan besaran dan unit tertata, persamaan berikutnya dapat digunakan secara terkontrol sesuai asumsi mekanika yang mendasarinya.</p>
<p><strong>Sumber:</strong> Definisi satuan mengikuti Sistem Internasional dan konvensi umum mekanika bahan pada Engineering LibreTexts.</p>
</details>
<details><summary><h3>E. Keadaan Tegangan Bidang pada Elemen Kecil Dua Dimensi: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan persamaan transformasi yang diperlukan untuk menghitung komponen tegangan pada bidang berorientasi tertentu.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan sudut bidang yang diukur dari sumbu x sesuai definisi gambar.</li><li>Pertahankan satuan seragam selama operasi trigonometri.</li><li>Kenali batas idealisasi tegangan bidang sebelum menarik kesimpulan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transformasi tegangan menghitung komponen normal dan geser pada elemen yang diputar sebesar θ terhadap orientasi awal. Model mengandaikan elemen kecil, keadaan lokal dapat direpresentasikan oleh.</p>
<h4>Rumus &amp; prosedur</h4><p>Persamaan kerjanya: σx′ = C + [(σx − σy)/2] cos 2θ + τxy sin 2θ; τx′y′ = −[(σx − σy)/2] sin 2θ + τxy cos 2θ. Bentuk ini memakai konvensi tanda geser standar; perubahan konvensi menuntut penyesuaian tanda yang konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx = 60 MPa, σy = 20 MPa, τxy = 0, dan θ = 45°, σx′ = 40 MPa serta τx′y′ = −20 MPa. Latihan: dengan data sama pada θ = 0°, tentukan σx′ (kunci: 60 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan tidak mencakup gradien tegangan yang berubah tajam dalam skala elemen, respons nonlinier, atau keadaan tiga dimensi.</p>
<h4>Keterkaitan</h4><p>Bagian prosedural menata urutan penerapan persamaan agar masukan, sudut, dan hasil dapat diperiksa kembali.</p>
<p><strong>Sumber:</strong> Persamaan transformasi tegangan terdapat pada Hibbeler dan Beer & Johnston, Mechanics of Materials.</p>
</details>
<details><summary><h3>F. Keadaan Tegangan Bidang pada Elemen Kecil Dua Dimensi: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan kerja yang dapat diulang untuk memperoleh tegangan utama dan geser maksimum bidang dari satu set komponen awal.</p>
<h4>Poin bahasan</h4><ul><li>Gambar elemen dan tandai sumbu, muka, serta arah komponen.</li><li>Hitung pusat dan jari-jari lingkaran sebelum menentukan keluaran.</li><li>Periksa satuan, tanda, dan kewajaran hasil terhadap data awal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian operasi yang memisahkan penyiapan data, evaluasi persamaan, dan validasi hasil. Urutan eksplisit mengurangi peluang tertukarnya komponen normal atau terlewatnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keluaran utama, gunakan σ1,2 = C ± R dan τmaks bidang = R, dengan C = (σx + σy)/2 serta R = √[((σx − σy)/2)² + τxy²]. R tidak negatif; pasangan utama memiliki jumlah σx + σy.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σx = 90 MPa, σy = 30 MPa, τxy = 40 MPa. Langkah hitung: C = 60 MPa; R = √(30² + 40²) = 50 MPa; hasilnya σ1 = 110 MPa, σ2 = 10 MPa, dan τmaks bidang = 50 MPa. Latihan: jika σx = 25 MPa, σy = 5 MPa, τxy = 0, cari C dan R (kunci: 15 MPa dan 10 MPa).</p>
<h4>Batas Cakupan</h4><p>Prosedur ini menghasilkan kondisi lokal ideal pada tegangan bidang; beban tak seragam atau tegangan arah tebal memerlukan model yang sesuai.</p>
<h4>Keterkaitan</h4><p>Hasil tersusun ini menjadi dasar untuk bab transformasi dan regangan, serta kelak untuk aplikasi bejana tekan dinding tipis.</p>
<p><strong>Sumber:</strong> Urutan dan relasi lingkaran Mohr merujuk Gere & Goodno serta materi Mechanics of Materials pada Engineering LibreTexts.</p>
</details>
</details>
<details><summary><h2>Bab 2: Tegangan Tiga Dimensi dan Tegangan Utama Terurut Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan keadaan tegangan tiga dimensi dan urutan tegangan utama sebagai bekal membaca hasil transformasi tegangan. Pembahasan dibatasi pada perhitungan mekanika bahan dasar;</p>
<details><summary><h3>A. Tegangan Tiga Dimensi dan Tegangan Utama Terurut Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali komponen tegangan pada titik serta membedakan nilai utama berdasarkan urutannya.</p>
<h4>Poin bahasan</h4><ul><li>Keadaan tegangan tiga dimensi memuat tiga tegangan normal dan tiga komponen geser independen.</li><li>Tegangan utama bekerja pada bidang yang komponen gesernya nol.</li><li>Urutan konvensional ialah σ1 ≥ σ2 ≥ σ3.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan utama adalah tegangan normal pada bidang utama; nilainya merupakan akar persamaan karakteristik tensor tegangan. Simbol σx, σy, dan σz menyatakan tegangan normal, sedangkan τxy, τyz, dan τzx.</p>
<h4>Rumus &amp; prosedur</h4><p>Tensor tegangan: [σ] = [[σx,τxy,τzx],[τxy,σy,τyz],[τzx,τyz,σz]]. Nilai utama memenuhi det([σ] − λ[I]) = 0; akar λ diurutkan sebagai σ1 ≥ σ2 ≥ σ3.</p>
<h4>Contoh &amp; latihan</h4><p>Jika akar persamaan adalah 120, 35, dan −20 MPa, urutan tegangan utamanya σ1 = 120 MPa, σ2 = 35 MPa, σ3 = −20 MPa. Latihan: urutkan −8, 44, 13 MPa (kunci: 44, 13, −8 MPa).</p>
<h4>Batas Cakupan</h4><p>Konvensi tanda tarik positif dan tekan negatif harus dinyatakan. Tensor ini menggambarkan kondisi lokal, bukan distribusi tegangan seluruh komponen.</p>
<h4>Keterkaitan</h4><p>Notasi yang konsisten diperlukan sebelum persamaan transformasi tiga dimensi diterapkan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Tegangan Tiga Dimensi dan Tegangan Utama Terurut Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan yang sesuai untuk memperoleh nilai utama dari komponen tegangan lokal.</p>
<h4>Poin bahasan</h4><ul><li>Persamaan karakteristik memberi tiga nilai utama dari enam komponen independen.</li><li>Untuk tegangan bidang, σz, τxz, dan τyz bernilai nol.</li><li>Rumus lingkaran Mohr dua dimensi tidak langsung mewakili seluruh keadaan tiga dimensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Invarian tensor membantu merangkum keadaan tegangan tanpa bergantung pada orientasi sumbu. Untuk tensor simetris, persamaan karakteristik kubik memiliki tiga akar nyata.</p>
<h4>Rumus &amp; prosedur</h4><p>Persamaan umum: λ³ − I1λ² + I2λ − I3 = 0, dengan I1 = σx+σy+σz, I2 = σxσy+σyσz+σzσx−τxy²−τyz²−τzx², dan I3 = det([σ]). Pada tegangan bidang, C=(σx+σy)/2, R=√[((σx−σy)/2)²+τxy²], σ1,2=C±R, serta σ3=0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=80 MPa, σy=20 MPa, τxy=30 MPa, C=50 MPa dan R=√(30²+30²)=42,4 MPa. Nilai bidangnya 92,4 dan 7,6 MPa; σz=0. Latihan: bila τxy=0, tentukan R (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Asumsi elastisitas linear dan tensor simetris mendasari penggunaan rutin persamaan ini; kondisi dinamis atau material khusus memerlukan formulasi.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan asumsi menentukan apakah penyelesaian kubik atau bentuk tegangan bidang dapat dipakai.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Tegangan Tiga Dimensi dan Tegangan Utama Terurut Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun alur hitung yang dapat diperiksa dari data komponen sampai urutan nilai utama.</p>
<h4>Poin bahasan</h4><ul><li>Samakan satuan dan tetapkan tanda setiap komponen.</li><li>Susun tensor simetris sebelum menghitung determinan.</li><li>Verifikasi urutan akar dan jumlahnya terhadap invarian pertama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian operasi aljabar untuk memperoleh tegangan utama dari komponen pada suatu titik. Pemeriksaan silang mengurangi kesalahan tanda, pembulatan, maupun penyalinan data.</p>
<h4>Rumus &amp; prosedur</h4><p>Bentuk [σ], hitung I1, I2, I3, lalu selesaikan λ³−I1λ²+I2λ−I3=0. Setelah mengurutkan akar, periksa σ1+σ2+σ3=I1. Untuk bidang, gunakan σ1,2=C±R dan sertakan σ3=0 sebelum mengurutkan ulang.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil diagonal tensor 60, 25, −10 MPa dan semua geser nol. Akar langsung terbaca 60, 25, −10 MPa; jumlahnya 75 MPa, sama dengan I1. Latihan: urutkan akar 12, −30, 47 MPa (kunci: 47, 12, −30 MPa).</p>
<h4>Batas Cakupan</h4><p>Jika komponen berasal dari pengukuran, ketidakpastian alat dan pembulatan perlu dicatat; akar yang berdekatan dapat berubah urutan akibat galat kecil.</p>
<h4>Keterkaitan</h4><p>Urutan hasil menjadi masukan untuk menilai geser maksimum tiga dimensi secara kinematis.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>D. Tegangan Tiga Dimensi dan Tegangan Utama Terurut Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca keluaran tabel atau grafik tanpa menyamakan lingkaran tegangan bidang dengan representasi tiga dimensi.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan sumbu, satuan, tanda, serta orientasi sudut pada grafik.</li><li>Tiga lingkaran Mohr tiga dimensi dibangun dari pasangan nilai utama.</li><li>Tegangan geser maksimum absolut berbeda dari maksimum dalam bidang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lingkaran Mohr memetakan tegangan normal dan geser pada bidang dengan orientasi berbeda. Dalam keadaan tiga dimensi, lingkaran pasangan (σ1,σ2), (σ2,σ3), dan (σ1,σ3) memiliki pusat di titik tengah.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pasangan i,j: pusat Cij=(σi+σj)/2 dan jari-jari Rij=|σi−σj|/2. Maka τmaks,3D=(σ1−σ3)/2. Pada lingkaran bidang, R=√[((σx−σy)/2)²+τxy²] dan τmaks,dalam bidang=R.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ1=90, σ2=30, σ3=−30 MPa, lingkaran terbesar berpusat 30 MPa dengan radius 60 MPa. Latihan: hitung τmaks,3D untuk σ1=70 dan σ3=−10 MPa (kunci: 40 MPa).</p>
<h4>Batas Cakupan</h4><p>Grafik cetak hanya memberi ketelitian visual; gunakan persamaan untuk nilai desain atau pelaporan presisi.</p>
<h4>Keterkaitan</h4><p>Grafik membantu memeriksa hasil aljabar dan menunjukkan orientasi bidang kritis geser.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>E. Tegangan Tiga Dimensi dan Tegangan Utama Terurut Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pemeriksaan batas tegangan yang konsisten dengan data izin, tanpa memasuki teori kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan besaran hasil hitung dengan batas desain yang dinyatakan sumbernya.</li><li>Gunakan faktor keamanan sebagai rasio batas terhadap nilai kerja.</li><li>Jangan menganggap satu batas berlaku bagi semua bahan dan kondisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan izin adalah batas yang ditetapkan spesifikasi, standar, atau rancangan untuk kondisi penggunaan tertentu. Faktor keamanan menyatakan perbandingan kapasitas batas terhadap tuntutan kerja,.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batas skalar yang sesuai: n = σizin/σkerja. Bila acuan menetapkan batas geser, gunakan nτ=τizin/τkerja. Penerimaan mensyaratkan nilai kerja tidak melampaui batas yang berlaku dan faktor keamanan memenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Jika batas tegangan normal yang diberikan 150 MPa dan σkerja=90 MPa, n=150/90=1,67. Latihan: σizin=120 MPa dan σkerja=80 MPa, hitung n (kunci: 1,50).</p>
<h4>Batas Cakupan</h4><p>Tidak ada nilai faktor keamanan universal. Jangan menyimpulkan keamanan dari σ1 saja apabila dokumen desain menetapkan besaran pembanding lain atau.</p>
<h4>Keterkaitan</h4><p>Sesudah hasil terurut diperoleh, pemeriksaan ini menghubungkan perhitungan dengan persyaratan teknis yang sah.</p>
<p><strong>Sumber:</strong> Spesifikasi material dan standar desain yang berlaku; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details><summary><h3>F. Tegangan Tiga Dimensi dan Tegangan Utama Terurut Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali gejala kerusakan yang berhubungan dengan tegangan tanpa mengembangkan teori kegagalan material.</p>
<h4>Poin bahasan</h4><ul><li>Amati retak, deformasi menetap, kebocoran, dan kerusakan sambungan.</li><li>Periksa konsentrasi tegangan di lubang, perubahan penampang, serta daerah tumpuan.</li><li>Pisahkan pengamatan kerusakan dari penentuan kriteria desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah bentuk hilangnya fungsi komponen, misalnya retak, luluh, pecah, atau bocor. Istilah ini dipakai secara deskriptif di sini, bukan sebagai dasar untuk membangun teori kegagalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menandai geser maksimum tiga dimensi dari hasil utama, τmaks=(σ1−σ3)/2. Persamaan ini mengukur rentang tegangan utama, bukan kriteria universal untuk memprediksi kerusakan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada σ1=100 MPa dan σ3=−20 MPa, τmaks=60 MPa; nilai itu dapat menjadi indikator lokasi pemeriksaan, bukan putusan gagal. Latihan: σ1=50 dan σ3=10 MPa (kunci: τmaks=20 MPa).</p>
<h4>Batas Cakupan</h4><p>Penilaian kelayakan wajib merujuk data material, riwayat beban, lingkungan, dan standar terkait. Analisis retak rinci berada di luar bab ini.</p>
<h4>Keterkaitan</h4><p>Pengenalan gejala membantu menentukan kebutuhan inspeksi setelah perhitungan tegangan lokal.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; standar inspeksi dan material yang berlaku.</p>
</details>
<details><summary><h3>G. Tegangan Tiga Dimensi dan Tegangan Utama Terurut Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data katalog secara tertib saat memilih komponen yang menerima tekanan atau kombinasi beban.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan bahan, ukuran, tekanan nominal, suhu, dan kondisi layanan.</li><li>Bedakan nilai nominal katalog dari tegangan hasil analisis lokal.</li><li>Validasi sambungan dan batas pemakaian melalui lembar data pabrikan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data katalog merangkum kapasitas atau rentang operasi komponen berdasarkan konfigurasi dan standar tertentu. Untuk bejana tipis, tegangan membran dapat menjadi pemeriksaan awal;</p>
<h4>Rumus &amp; prosedur</h4><p>Silinder berdinding tipis: σhoop=pr/t dan σlongitudinal=pr/(2t). Bola tipis: σ=p r/(2t). Gunakan tekanan p, jari-jari r, dan tebal t dalam satuan konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Silinder dengan p=2 MPa, r=0,5 m, t=0,01 m menghasilkan σhoop=100 MPa dan σlongitudinal=50 MPa. Latihan: hitung σhoop bila p=1 MPa, r=0,4 m, t=0,008 m (kunci: 50 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus membran mengandaikan dinding tipis dan geometri ideal; jangan menerapkannya sebagai sertifikasi bejana atau pengganti batas katalog.</p>
<h4>Keterkaitan</h4><p>Perbandingan hitung terhadap dokumen pabrikan mendukung pemilihan awal dan pemeriksaan kesesuaian layanan.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; katalog dan lembar data pabrikan terkait.</p>
</details>
</details>
<details><summary><h2>Bab 3: Persamaan Transformasi Tegangan untuk Bidang Miring Sebarang Sudut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan komponen tegangan pada bidang acuan dengan tegangan yang bekerja pada bidang miring, lalu menunjukkan cara memeriksa hasilnya dalam konteks perancangan.</p>
<details><summary><h3>A. Persamaan Transformasi Tegangan untuk Bidang Miring Sebarang Sudut: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca perubahan komponen tegangan pada bidang miring dengan sudut yang diukur dari sumbu x menuju normal bidang. Konvensi sudut dan tanda harus ditetapkan sebelum memakai tabel.</p>
<h4>Poin bahasan</h4><ul><li>Untuk keadaan tegangan bidang, gunakan σx, σy, dan τxy sebagai data masukan.</li><li>Komponen normal dan geser berubah menurut orientasi bidang, tetapi pasangan tegangan utama tetap.</li><li>Grafik lingkaran Mohr memakai sudut dua kali sudut fisik bidang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bidang miring adalah bidang potong yang normalnya membentuk sudut θ terhadap sumbu x; tanda geser mengikuti konvensi yang dinyatakan pada gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>σn=C+((σx−σy)/2)cos2θ+τxy sin2θ; τnt=−((σx−σy)/2)sin2θ+τxy cos2θ; C=(σx+σy)/2.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σx=80 MPa, σy=20 MPa, τxy=30 MPa, dan θ=30°. Diperoleh σn=50+30(0,5)+30(0,866)=90,98 MPa; τnt=−30(0,866)+30(0,5)=−10,98 MPa. Latihan: hitung σn pada θ=0° untuk data yang sama (kunci: 80 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan mengasumsikan tegangan seragam lokal dan bahan kontinu; pastikan sudut grafik tidak tertukar dengan sudut bidang.</p>
<h4>Keterkaitan</h4><p>Nilai hasil transformasi dapat dibandingkan dengan pusat C dan jari-jari R lingkaran Mohr.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Persamaan Transformasi Tegangan untuk Bidang Miring Sebarang Sudut: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah tegangan normal dan geser pada bidang yang ditinjau berada di bawah nilai izin yang ditetapkan untuk komponen.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan tegangan izin dari spesifikasi desain yang berlaku, bukan nilai leleh sebagai pengganti otomatis.</li><li>Periksa komponen normal dan geser dengan kriteria yang dinyatakan secara eksplisit.</li><li>Faktor keamanan di sini membandingkan kapasitas izin dengan tuntutan tegangan, bukan teori kegagalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap batas izin adalah rasio tegangan batas yang disetujui terhadap besar tegangan kerja terkait; pemeriksaan harus menyebutkan jenis tegangan dan sumber batasnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batas izin terpisah, nσ=σizin/|σn| dan nτ=τizin/|τnt|. Syarat pemeriksaan: |σn|≤σizin serta |τnt|≤τizin.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bidang dengan σn=90,98 MPa dan τnt=−10,98 MPa, misalkan σizin=120 MPa dan τizin=50 MPa. Maka nσ=120/90,98=1,32 dan nτ=50/10,98=4,55; pemeriksaan normal mengendalikan. Latihan: jika σizin menjadi 100 MPa, hitung nσ (kunci: 1,10).</p>
<h4>Batas Cakupan</h4><p>Nilai izin wajib berasal dari standar, spesifikasi, atau persyaratan proyek; contoh ini tidak menetapkan batas universal dan tidak menggantikan.</p>
<h4>Keterkaitan</h4><p>Orientasi bidang yang menghasilkan tuntutan terbesar perlu dikenali melalui transformasi atau lingkaran Mohr.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; spesifikasi desain yang berlaku untuk komponen.</p>
</details>
<details><summary><h3>C. Persamaan Transformasi Tegangan untuk Bidang Miring Sebarang Sudut: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kondisi fisik yang dapat merusak komponen akibat tegangan pada bidang miring, tanpa mengembangkan teori kegagalan atau kriteria gabungan material.</p>
<h4>Poin bahasan</h4><ul><li>Tarikan normal berlebih dapat membuka sambungan atau memicu retak pada bidang lemah.</li><li>Geser tinggi dapat menyebabkan pergeseran lapisan, sambungan, atau permukaan kontak.</li><li>Tekanan lokal dan perubahan penampang dapat membuat tegangan nyata berbeda dari asumsi seragam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah bentuk kerusakan yang menghambat fungsi komponen, misalnya retak, sobek, atau slip; pengenalannya memerlukan konteks geometri dan fungsi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bidang dengan normal θ, hitung σn=C+((σx−σy)/2)cos2θ+τxy sin2θ dan τnt=−((σx−σy)/2)sin2θ+τxy cos2θ; bandingkan terpisah dengan batas desain.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=60 MPa, σy=0, τxy=20 MPa, θ=45°, didapat σn=30+20=50 MPa dan τnt=−30+0=−30 MPa. Nilai tersebut menandai bidang yang perlu ditinjau terhadap retak terbuka maupun slip. Latihan: hitung σn pada θ=0° (kunci: 60 MPa).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan tegangan nominal tidak memodelkan retak, kelelahan, konsentrasi tegangan, korosi, atau kualitas sambungan.</p>
<h4>Keterkaitan</h4><p>Daftar mode kerusakan membantu menetapkan arah bidang dan besaran yang harus diperiksa pada subbab batas aman.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>D. Persamaan Transformasi Tegangan untuk Bidang Miring Sebarang Sudut: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai data katalog secara terukur ketika memilih komponen yang menerima kombinasi tegangan, sambil membedakan kapasitas terbitan dari hasil transformasi tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Catat satuan, kondisi pemasangan, rentang suhu, dan jenis beban pada lembar data.</li><li>Pastikan rating katalog berlaku bagi geometri, sambungan, dan arah pembebanan yang digunakan.</li><li>Jangan menyamakan tekanan kerja maksimum dengan batas tegangan setiap bidang internal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rating katalog adalah batas atau kapasitas yang dinyatakan pabrikan untuk konfigurasi dan kondisi tertentu, bukan sifat material universal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tabung silinder berdinding tipis, σh=pr/t dan σl=pr/(2t); tegangan tersebut dapat dipakai sebagai σx dan σy dengan τxy=0 bila sumbu dipilih sejajar dan tegangan lain diabaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Tabung katalog memiliki p=2 MPa, r=100 mm, t=4 mm. Maka σh=50 MPa dan σl=25 MPa; pada bidang θ=45°, σn=37,5 MPa dan |τnt|=12,5 MPa. Latihan: hitung σh bila tebal menjadi 5 mm (kunci: 40 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus dinding tipis mengandaikan ketebalan kecil dibanding jari-jari; sambungan, korosi, dan batas tekanan katalog perlu diperiksa terpisah.</p>
<h4>Keterkaitan</h4><p>Transformasi mengungkap pembebanan pada orientasi yang mungkin tidak tercantum langsung di katalog.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; lembar data pabrikan terkait.</p>
</details>
<details><summary><h3>E. Persamaan Transformasi Tegangan untuk Bidang Miring Sebarang Sudut: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvalidasi hasil hitung transformasi dengan pemeriksaan batas sudut, lingkaran Mohr, dan konsistensi satuan sebelum hasil dipakai dalam keputusan teknik.</p>
<h4>Poin bahasan</h4><ul><li>Pada θ=0°, komponen harus kembali menjadi σx dan τxy sesuai konvensi tanda.</li><li>Jari-jari lingkaran Mohr memberi nilai geser maksimum dalam bidang.</li><li>Periksa juga bahwa tegangan utama memiliki jumlah yang sama dengan σx+σy.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi hasil melalui relasi matematis independen, bukan pengganti pemeriksaan asumsi dan data masukan.</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2; R=√[((σx−σy)/2)²+τxy²]; σ1,2=C±R; τmaks,dalam bidang=R.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=70 MPa, σy=10 MPa, τxy=20 MPa, C=40 MPa dan R=√(30²+20²)=36,06 MPa. Jadi σ1=76,06 MPa, σ2=3,94 MPa, dan τmaks=36,06 MPa; jumlah utama 80 MPa cocok dengan σx+σy. Latihan: tentukan C (kunci: 40 MPa).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini berlaku bagi tegangan bidang; keadaan tiga dimensi memerlukan tegangan utama ketiga dan pemeriksaan geser maksimum tiga dimensi.</p>
<h4>Keterkaitan</h4><p>Kecocokan transformasi langsung dengan hasil lingkaran Mohr meningkatkan keyakinan pada perhitungan sudut sebarang.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
</details>
<details><summary><h2>Bab 4: Konstruksi Lingkaran Mohr: Titik Pusat dan Jari-Jari Lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan cara menetapkan titik pusat dan jari-jari lingkaran Mohr dari komponen tegangan, lalu memeriksa hasilnya dengan perhitungan dan pertimbangan teknis. Contoh-contohnya memakai keadaan tegangan bidang;</p>
<details><summary><h3>A. Konstruksi Lingkaran Mohr: Titik Pusat dan Jari-Jari Lingkaran: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pembaca mengambil data tegangan yang relevan dari lembar data pabrikan sebelum menyusun lingkaran Mohr.</p>
<h4>Poin bahasan</h4><ul><li>Pilih komponen yang dinyatakan pada bidang dan sumbu koordinat yang sama.</li><li>Bedakan nilai tegangan normal dari tegangan geser serta catat konvensi tanda sumber.</li><li>Pastikan data merujuk pada kondisi operasi yang sedang dianalisis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Komponen tegangan bidang ialah pasangan tegangan normal sx, sy dan tegangan geser txy pada dua bidang saling tegak lurus; ketiganya harus berasal dari lokasi serta kondisi beban yang konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Titik pusat C=(sx+sy)/2, sedangkan jari-jari R=√{[(sx−sy)/2]²+txy²}. Keduanya berdimensi tegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Katalog poros menunjukkan sx=80 MPa, sy=20 MPa, dan txy=30 MPa. Maka C=50 MPa dan R=√(30²+30²)=42,4 MPa. Latihan: jika sy menjadi 10 MPa dengan komponen lain tetap, tentukan C (kunci: 45 MPa).</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur tegangan izin, tegangan nominal, dan hasil pengukuran tanpa memastikan definisi serta keadaan pembebanannya sepadan.</p>
<h4>Keterkaitan</h4><p>Nilai pusat dan radius menjadi masukan untuk menentukan rentang tegangan normal serta geser pada orientasi bidang lain.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; katalog pabrikan yang mencantumkan keadaan beban, satuan, dan lokasi tegangan.</p>
</details>
<details><summary><h3>B. Konstruksi Lingkaran Mohr: Titik Pusat dan Jari-Jari Lingkaran: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membiasakan pemeriksaan numerik independen agar hasil konstruksi lingkaran tidak hanya bergantung pada gambar.</p>
<h4>Poin bahasan</h4><ul><li>Periksa kembali jumlah dan selisih tegangan normal.</li><li>Bandingkan akar persamaan karakteristik dengan titik potong lingkaran pada sumbu normal.</li><li>Gunakan tanda komponen geser sesuai orientasi bidang yang dipilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi hasil melalui hubungan matematis lain yang memakai masukan sama, tetapi tidak mengulang langkah hitung pertama.</p>
<h4>Rumus &amp; prosedur</h4><p>Tegangan utama memenuhi λ²−(sx+sy)λ+(sx sy−txy²)=0; akar-akar λ adalah s1 dan s2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sx=60 MPa, sy=20 MPa, txy=15 MPa, persamaan memberi diskriminan 40²+4(15²)=2500 MPa². Akarnya (80±50)/2, sehingga s1=65 MPa dan s2=15 MPa. Latihan: berapa jumlah kedua akar bila sx=40 MPa dan sy=10 MPa (kunci: 50 MPa)?</p>
<h4>Batas Cakupan</h4><p>Verifikasi ini memeriksa konsistensi aljabar, bukan ketepatan data masukan atau kesesuaian model terhadap geometri nyata.</p>
<h4>Keterkaitan</h4><p>Akar persamaan harus sama dengan perpotongan lingkaran pada sumbu tegangan normal.</p>
<p><strong>Sumber:</strong> Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials; pemeriksaan polinomial karakteristik matriks tegangan bidang.</p>
</details>
<details><summary><h3>C. Konstruksi Lingkaran Mohr: Titik Pusat dan Jari-Jari Lingkaran: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kekeliruan pencatatan dan interpretasi yang dapat menggeser titik pusat atau mengubah ukuran lingkaran.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan geser tidak boleh dijumlahkan ke nilai normal untuk memperoleh pusat.</li><li>Kesalahan tanda txy tidak mengubah radius, tetapi mengubah posisi titik representasi pada diagram.</li><li>Perhatikan faktor dua antara sudut bidang fisik dan sudut pada lingkaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi ketika konvensi tanda, bidang acuan, atau satuan komponen tidak selaras dengan konstruksi yang digunakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk rotasi bidang sebesar θ, koordinat normal berubah menurut sx′=C+[(sx−sy)/2]cos(2θ)+txy sin(2θ).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan sx=50 MPa, sy=10 MPa, txy=20 MPa dan θ=30°, diperoleh C=30 MPa serta sx′=30+20(0,5)+20(0,866)=57,3 MPa. Latihan: berapa sudut pada diagram Mohr untuk θ=15° (kunci: 30°)?</p>
<h4>Batas Cakupan</h4><p>Contoh menganggap tegangan seragam setempat; pembacaan alat ukur bengkel tidak otomatis mewakili kondisi tersebut.</p>
<h4>Keterkaitan</h4><p>Pencatatan sumbu dan arah rotasi harus ditetapkan sebelum memplot pasangan tegangan.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; konvensi transformasi tegangan dua dimensi.</p>
</details>
<details><summary><h3>D. Konstruksi Lingkaran Mohr: Titik Pusat dan Jari-Jari Lingkaran: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan hasil lingkaran sebagai dasar keputusan teknis tentang orientasi tegangan, tanpa memasuki teori kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Laporkan rentang tegangan normal hasil analisis, bukan hanya satu komponen awal.</li><li>Bedakan geser maksimum dalam bidang dari kemungkinan geser maksimum tiga dimensi.</li><li>Nyatakan alasan pemilihan orientasi yang diperiksa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir dalam subbab ini ialah penetapan besaran tegangan yang perlu dilaporkan untuk evaluasi lanjutan, bukan penilaian aman atau gagal.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari lingkaran bidang, s1,2=C±R dan tegangan geser maksimum dalam bidang bernilai R.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan pelat memiliki sx=70 MPa, sy=30 MPa, txy=20 MPa. C=50 MPa dan R=√(20²+20²)=28,3 MPa; s1=78,3 MPa, s2=21,7 MPa, serta geser maksimum bidang 28,3 MPa. Latihan: bila R=12 MPa, tentukan selisih s1−s2 (kunci: 24 MPa).</p>
<h4>Batas Cakupan</h4><p>Nilai ini tidak menetapkan kelayakan material; evaluasi tersebut memerlukan kriteria desain yang berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Pelaporan terpisah menghindari penyamaan geser maksimum bidang dengan maksimum tiga dimensi.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; definisi tegangan utama dan geser maksimum dalam keadaan bidang.</p>
</details>
<details><summary><h3>E. Konstruksi Lingkaran Mohr: Titik Pusat dan Jari-Jari Lingkaran: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan penulisan agar pembaca dapat menelusuri setiap komponen pada diagram maupun laporan hitungan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan huruf kecil untuk komponen tegangan dan indeks yang menunjukkan bidang atau arah.</li><li>Cantumkan satuan pada data masukan serta hasil antara yang dilaporkan.</li><li>Jangan memakai simbol yang sama untuk tegangan dan regangan tanpa penanda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sx dan sy menyatakan tegangan normal; txy menyatakan tegangan geser terkait bidang x dengan arah y; C dan R masing-masing menyatakan koordinat pusat serta radius lingkaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Semua komponen tegangan dalam MPa atau Pa; rasio tanpa dimensi seperti cos(2θ) tidak mengubah satuan hasil tegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Catatan uji bertulis sx=6 MPa, sy=−2 MPa, txy=3 MPa menghasilkan C=2 MPa dan R=√(4²+3²)=5 MPa. Latihan: tuliskan satuan SI untuk 2 MPa (kunci: 2×10⁶ Pa).</p>
<h4>Batas Cakupan</h4><p>Konvensi tanda geser dapat berbeda antarreferensi; laporan wajib menyatakan konvensi yang dipakai, bukan mengandalkan simbol semata.</p>
<h4>Keterkaitan</h4><p>Notasi konsisten memudahkan perpindahan data dari pengukuran ke diagram dan pemeriksaan hitungan.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Sistem Satuan Internasional untuk besaran tegangan.</p>
</details>
<details><summary><h3>F. Konstruksi Lingkaran Mohr: Titik Pusat dan Jari-Jari Lingkaran: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum persamaan operasional dan menyatakan syarat penggunaannya pada masalah tegangan bidang maupun konteks terkait.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan komponen pada satu titik dan sistem koordinat yang sama.</li><li>Tegangan bidang mengasumsikan komponen luar bidang yang relevan dapat diabaikan.</li><li>Untuk bejana tekan tipis, bedakan tegangan keliling dari tegangan memanjang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan bidang adalah keadaan dengan komponen tegangan pada arah ketiga dianggap nol atau tidak diperlukan dalam model yang sedang digunakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada silinder tipis, sh=pr/t dan sl=pr/(2t); pada bola tipis, s=pr/(2t). Untuk tegangan tiga dimensi, nilai utama diperoleh dari akar persamaan karakteristik tensor tegangan, bukan langsung dari lingkaran bidang.</p>
<h4>Contoh &amp; latihan</h4><p>Silinder bertekanan p=2 MPa, berjari-jari r=0,5 m, dan tebal t=0,01 m memiliki sh=100 MPa serta sl=50 MPa. Latihan: hitung sh bila p=1 MPa, r=0,4 m, t=0,008 m (kunci: 50 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus bejana memerlukan dinding tipis, respons elastis, dan tekanan internal; efek ujung, sambungan, serta konsentrasi tegangan tidak tercakup.</p>
<h4>Keterkaitan</h4><p>Tegangan hoop dan longitudinal dapat menjadi komponen normal awal sebelum analisis transformasi bidang.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; Gere dan Goodno, Mechanics of Materials.</p>
</details>
</details>
<details><summary><h2>Bab 5: Tegangan Utama dan Bidang Utama dari Lingkaran Mohr</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan lingkaran Mohr dengan penentuan besar tegangan utama dan orientasi bidang yang memuatnya. Hasil hitung digunakan sebagai masukan keputusan desain, dengan batas pemeriksaan yang dinyatakan secara.</p>
<details><summary><h3>A. Tegangan Utama dan Bidang Utama dari Lingkaran Mohr: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara menggunakan hasil lingkaran Mohr untuk memilih orientasi pemeriksaan komponen dan menyampaikan keputusan desain yang dapat ditelusuri.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan tegangan utama dengan batas izin material yang telah ditetapkan untuk kondisi layanan terkait.</li><li>Catat orientasi bidang utama relatif terhadap sumbu acuan; jangan menyimpulkan orientasi hanya dari nilai.</li><li>Pertahankan tanda tegangan sesuai konvensi tarik positif dan geser yang digunakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan utama ialah tegangan normal pada bidang yang tegangan gesernya nol. Bidang utama menunjukkan orientasi bidang tersebut dalam elemen yang dianalisis.</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2; R=√[((σx−σy)/2)²+τxy²]; σ1,2=C±R; tan(2θp)=2τxy/(σx−σy). Gunakan fungsi atan2 untuk menentukan kuadran sudut.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=80 MPa, σy=20 MPa, dan τxy=30 MPa, C=50 MPa dan R=√(30²+30²)=42,4 MPa. Maka σ1=92,4 MPa dan σ2=7,6 MPa; θp=22,5° dari sumbu x dengan konvensi transformasi tegangan yang dipakai. Keputusan awal: lanjutkan pemeriksaan terhadap batas izin, bukan langsung menyatakan aman. Latihan: σx=60, σy=20, τxy=20 MPa;</p>
<h4>Batas Cakupan</h4><p>Sudut bergantung pada konvensi tanda geser dan arah rotasi. Untuk keadaan tegangan tiga dimensi, hasil bidang tegangan tidak otomatis mencakup.</p>
<h4>Keterkaitan</h4><p>Nilai dan orientasi yang dipilih menjadi dasar dokumentasi pemeriksaan, sedangkan syarat penerimaan desain dibahas pada subbab F.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Tegangan Utama dan Bidang Utama dari Lingkaran Mohr: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi, indeks, tanda, dan satuan sebelum membaca atau mengomunikasikan hasil analisis.</p>
<h4>Poin bahasan</h4><ul><li>σx dan σy menyatakan komponen tegangan normal pada muka berarah x dan y.</li><li>τxy menyatakan komponen geser; urutan indeks perlu mengikuti definisi sumbu dan muka yang dipakai.</li><li>Sudut θ menyatakan rotasi elemen dari orientasi acuan, bukan satuan tegangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan normal bekerja tegak lurus bidang, sedangkan tegangan geser bekerja sejajar bidang. Simbol σ1 dan σ2 lazim menunjukkan nilai ekstrem pada keadaan tegangan bidang;</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2 adalah absis pusat lingkaran; R=√[((σx−σy)/2)²+τxy²] adalah jari-jari. σ1=C+R dan σ2=C−R, dengan σ dalam satuan yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σx=110 MPa, σy=50 MPa, τxy=−30 MPa. C=80 MPa dan R=√(30²+30²)=42,4 MPa, sehingga pasangan tegangan utamanya 122,4 MPa dan 37,6 MPa. Tanda negatif geser memengaruhi posisi titik dan arah sudut, tetapi tidak mengubah jari-jari karena τxy dikuadratkan.</p>
<h4>Batas Cakupan</h4><p>MPa setara dengan N/mm²; jangan mencampur nilai dalam Pa dengan geometri dalam mm tanpa konversi konsisten.</p>
<h4>Keterkaitan</h4><p>Notasi ini menjadi masukan bagi persamaan transformasi pada subbab C dan menghindari salah tafsir ketika membandingkan tabel hasil.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Tegangan Utama dan Bidang Utama dari Lingkaran Mohr: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan kerja yang sesuai dengan kondisi tegangan bidang serta mengenali asumsi yang menopang penerapannya.</p>
<h4>Poin bahasan</h4><ul><li>Model tegangan bidang memakai σz=τxz=τyz=0 pada permukaan atau idealisasi yang sesuai.</li><li>Lingkaran Mohr merangkum perubahan komponen akibat rotasi sumbu dalam satu keadaan tegangan pada titik.</li><li>Tegangan normal ekstrem terjadi saat komponen geser pada bidang tersebut bernilai nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transformasi tegangan memetakan komponen pada sumbu awal ke komponen pada sumbu yang diputar, tanpa mengubah keadaan fisik di titik yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan bidang, σn=C+((σx−σy)/2)cos2θ+τxy sin2θ dan τnt=−((σx−σy)/2)sin2θ+τxy cos2θ. Ekstrem geser dalam bidang bernilai R.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σx=60 MPa, σy=0, dan τxy=40 MPa, diperoleh C=30 MPa dan R=√(30²+40²)=50 MPa. Jadi σ1=80 MPa dan σ2=−20 MPa; tegangan geser maksimum dalam bidang sebesar 50 MPa. Latihan: untuk σx=40, σy=20, τxy=0 MPa, tentukan C (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan menganggap komponen tegangan terdefinisi pada titik dan sistem koordinat ortogonal. Pada tegangan tiga dimensi, pasangan bidang saja tidak.</p>
<h4>Keterkaitan</h4><p>Asumsi ini menentukan apakah prosedur hitung berikut dapat langsung diterapkan atau perlu perluasan menjadi analisis tiga dimensi.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Engineering LibreTexts, Stress Transformation.</p>
</details>
<details><summary><h3>D. Tegangan Utama dan Bidang Utama dari Lingkaran Mohr: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan urutan perhitungan yang dapat diperiksa ulang dari data komponen hingga nilai dan orientasi bidang utama.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan sumbu, satuan, serta konvensi tanda sebelum memasukkan data.</li><li>Hitung pusat dan jari-jari, lalu urutkan hasil sebagai nilai terbesar dan terkecil.</li><li>Periksa sudut menggunakan fungsi atan2 dan uji bahwa geser tertransformasi menjadi nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian operasi yang menjaga keterlacakan input, pengolahan, dan hasil, bukan pengganti penilaian kondisi batas komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>θp=½ atan2(2τxy, σx−σy). Dua bidang utama saling tegak lurus, sehingga orientasinya berbeda 90°; nilai ekstrem diperoleh dari pusat ditambah atau dikurangi jari-jari.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan σx=100 MPa, σy=40 MPa, τxy=30 MPa. Langkah 1: C=70 MPa. Langkah 2: R=√(30²+30²)=42,4 MPa. Langkah 3: σ1=112,4 MPa dan σ2=27,6 MPa. Langkah 4: θp=22,5°. Langkah 5: substitusi sudut ke transformasi menghasilkan τnt≈0 pada bidang utama. Latihan: σx=50, σy=30, τxy=0 MPa; berapa R (kunci: 10 MPa).</p>
<h4>Batas Cakupan</h4><p>Pembulatan sudut atau tegangan terlalu dini dapat menyebabkan residu geser kecil yang keliru dianggap sebagai kesalahan model.</p>
<h4>Keterkaitan</h4><p>Urutan ini menghasilkan koordinat yang dapat dicocokkan dengan konstruksi grafis dan tabel standar pada subbab E.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>E. Tegangan Utama dan Bidang Utama dari Lingkaran Mohr: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan tabel transformasi dan grafik lingkaran Mohr sebagai sarana pemeriksaan visual atas hasil analitis.</p>
<h4>Poin bahasan</h4><ul><li>Pada diagram, sumbu horizontal menyatakan tegangan normal dan sumbu vertikal menyatakan tegangan geser.</li><li>Titik awal komponen pada dua muka berseberangan terletak pada sisi berlawanan lingkaran.</li><li>Perpotongan lingkaran dengan sumbu normal menunjukkan tegangan utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Grafik Mohr adalah representasi geometris pasangan tegangan normal dan geser untuk orientasi bidang yang berubah; sudut pada lingkaran berhubungan dengan dua kali sudut rotasi bidang fisik.</p>
<h4>Rumus &amp; prosedur</h4><p>Pusat berada di (C,0), sedangkan titik ekstrem normal berada di (C+R,0) dan (C−R,0). Jarak vertikal dari pusat ke keliling sama dengan R.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=90 MPa, σy=30 MPa, τxy=40 MPa, pusat C=60 MPa dan jari-jari R=√(30²+40²)=50 MPa. Grafik memotong sumbu normal pada 110 MPa dan 10 MPa. Saat memeriksa tabel, pastikan baris untuk τxy=40 MPa memakai konvensi tanda yang sama. Latihan: C=25 MPa dan R=8 MPa; tentukan titik potong kiri (kunci: 17 MPa).</p>
<h4>Batas Cakupan</h4><p>Grafik berskala tidak menggantikan hitungan presisi; pembacaan manual dapat meleset akibat resolusi, skala, atau arah positif geser yang berbeda.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan visual membantu menemukan salah tanda atau salah kuadran sebelum nilai dipakai untuk evaluasi batas desain.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Engineering LibreTexts, Stress Transformation.</p>
</details>
<details><summary><h3>F. Tegangan Utama dan Bidang Utama dari Lingkaran Mohr: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaitkan tegangan utama terhitung dengan batas izin yang ditetapkan dalam spesifikasi, tanpa memperkenalkan teori kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan batas izin yang sesuai dengan material, temperatur, durasi beban, dan ketentuan desain yang berlaku.</li><li>Faktor keamanan berbasis tegangan dapat dinyatakan sebagai rasio batas izin terhadap nilai tegangan.</li><li>Laporkan komponen yang mengendalikan pemeriksaan serta sumber nilai batasnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas aman pada subbab ini berarti pemenuhan kriteria penerimaan tegangan yang telah ditetapkan oleh standar atau spesifikasi proyek, bukan prediksi lengkap perilaku material.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika kriteria proyek memakai tegangan utama tarik terbesar, n=σizin/σ1 untuk σ1 positif. Penerimaan mensyaratkan σ1≤σizin; pilihan kriteria harus dinyatakan, bukan diasumsikan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan hasil analisis memberi σ1=96 MPa dan dokumen desain menetapkan σizin=120 MPa. Faktor rasio n=120/96=1,25, sehingga syarat tersebut terpenuhi jika spesifikasi meminta n≥1,20. Kesimpulan hanya berlaku pada kriteria dan kombinasi beban yang diperiksa. Latihan: σizin=150 MPa dan σ1=100 MPa; hitung n (kunci: 1,50).</p>
<h4>Batas Cakupan</h4><p>Nilai izin dan faktor minimum tidak universal. Periksa standar, sambungan, konsentrasi tegangan, variasi beban, serta kondisi lingkungan sesuai.</p>
<h4>Keterkaitan</h4><p>Keputusan penerimaan memakai hasil pada A dan data material atau standar; mekanisme kerusakan yang perlu dicegah dirangkum pada subbab G.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; standar desain dan spesifikasi material yang berlaku.</p>
</details>
<details><summary><h3>G. Tegangan Utama dan Bidang Utama dari Lingkaran Mohr: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bentuk kerusakan yang relevan terhadap tegangan kombinasi dan mengarahkan pemeriksaan komponen secara proporsional.</p>
<h4>Poin bahasan</h4><ul><li>Tarik lokal dapat memicu deformasi permanen pada material ulet atau perambatan retak pada material yang peka.</li><li>Geser tinggi dapat berkaitan dengan distorsi dan kerusakan pada sambungan atau bagian tipis.</li><li>Perubahan tekanan, beban siklik, korosi, dan cacat geometri dapat memperburuk kondisi layanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah bentuk hilangnya fungsi komponen, misalnya deformasi berlebih, retak, kebocoran, atau pemisahan sambungan; identifikasi ini bukan teori untuk memprediksi kapasitas runtuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam tegangan bidang, τmaks dalam bidang=R. Untuk keadaan tiga dimensi, evaluasi pasangan tegangan utama dan selisih antar-nilai sesuai kriteria proyek yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=70 MPa, σy=−10 MPa, dan τxy=40 MPa, C=30 MPa, R=√(40²+40²)=56,6 MPa, sehingga σ1=86,6 MPa dan σ2=−26,6 MPa. Nilai tersebut menandai bidang yang patut diperiksa terhadap retak atau deformasi menurut spesifikasi material. Latihan: σx=30, σy=10, τxy=0 MPa; hitung σ1 (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Hasil lingkaran Mohr sendiri tidak menetapkan umur lelah, ketangguhan retak, atau kapasitas sambungan;</p>
<h4>Keterkaitan</h4><p>Temuan ini mengarahkan inspeksi dan mitigasi, sementara keputusan aman tetap harus mengikuti batas penerimaan yang dinyatakan pada subbab F.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials.</p>
</details>
</details>
<details><summary><h2>Bab 6: Tegangan Geser Maksimum dalam Bidang dan di Luar Bidang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan tegangan geser maksimum yang diperoleh dari transformasi dalam bidang dan maksimum absolut yang mempertimbangkan tegangan utama ketiga.</p>
<details><summary><h3>A. Tegangan Geser Maksimum dalam Bidang dan di Luar Bidang: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan tegangan geser maksimum dalam bidang dan membedakannya dari nilai maksimum tiga dimensi.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan tanda tegangan normal dan geser menurut konvensi yang digunakan.</li><li>Hitung pusat lingkaran Mohr bidang, C=(σx+σy)/2, dan jari-jari R=√[((σx−σy)/2)²+τxy²].</li><li>Untuk tegangan bidang, gunakan σ3=0; maksimum absolut berasal dari rentang tegangan utama terbesar hingga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser maksimum dalam bidang ialah R, sedangkan maksimum tiga dimensi ialah setengah selisih tegangan utama terbesar dan terkecil.</p>
<h4>Rumus &amp; prosedur</h4><p>σ1,2=C±R; τmaks,bidang=R; τmaks,3D=(σmaks−σmin)/2, dengan memasukkan σ3=0 pada keadaan tegangan bidang.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=80 MPa, σy=20 MPa, τxy=30 MPa, C=50 MPa dan R=√(30²+30²)=42,4 MPa. Maka σ1=92,4 MPa, σ2=7,6 MPa; bersama σ3=0, τmaks,3D=46,2 MPa. Latihan: σx=60, σy=0, τxy=20 MPa; kunci: R=36,1 MPa, σ1=66,1 MPa, σ2=−6,1 MPa, τmaks,3D=36,1 MPa.</p>
<h4>Batas Cakupan</h4><p>Hasil memakai tegangan seragam setempat dan konvensi tarik positif. Keadaan tegangan bidang tidak berarti tegangan geser maksimum tiga dimensi selalu.</p>
<h4>Keterkaitan</h4><p>Prosedur ini menjadi dasar pemeriksaan hasil pada tabel atau grafik, lalu dibandingkan dengan batas desain komponen.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Tegangan Geser Maksimum dalam Bidang dan di Luar Bidang: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca hasil transformasi tegangan pada lingkaran Mohr, tabel sifat penampang, dan grafik standar secara konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan satuan, tanda, serta orientasi sumbu pada tabel sesuai dengan soal.</li><li>Pada lingkaran Mohr, koordinat horizontal menyatakan tegangan normal dan koordinat vertikal menyatakan.</li><li>Grafik bidang hanya menunjukkan τmaks,bidang; periksa σ3 sebelum menentukan maksimum absolut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lingkaran Mohr adalah representasi grafis keadaan tegangan, dengan pusat C pada sumbu normal dan radius R.</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2; R=√[((σx−σy)/2)²+τxy²]; τmaks,3D=(σmaks−σmin)/2 setelah mengurutkan σ1, σ2, σ3.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel sebuah titik ukur memberi σx=40 MPa, σy=−20 MPa, dan τxy=30 MPa. C=10 MPa, R=√(30²+30²)=42,4 MPa. Lingkaran membentang dari −32,4 hingga 52,4 MPa; dengan σ3=0, τmaks,3D=(52,4−(−32,4))/2=42,4 MPa. Latihan: C=15 MPa dan R=25 MPa, σ3=0; kunci: σ1=40 MPa, σ2=−10 MPa, τmaks,3D=25 MPa.</p>
<h4>Batas Cakupan</h4><p>Grafik dapat membulatkan nilai dan memakai konvensi tanda berbeda. Jangan membaca ordinat geser sebagai nilai tegangan normal atau mengabaikan.</p>
<h4>Keterkaitan</h4><p>Pembacaan yang benar mencegah perbandingan keliru dengan tegangan izin yang dicantumkan dalam dokumen desain.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Engineering LibreTexts, pembahasan transformasi tegangan dan lingkaran Mohr.</p>
</details>
<details><summary><h3>C. Tegangan Geser Maksimum dalam Bidang dan di Luar Bidang: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi kecukupan tegangan geser hasil hitung terhadap batas izin yang ditentukan untuk komponen.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan tegangan izin yang sesuai dengan material, kondisi layanan, dan spesifikasi proyek.</li><li>Bandingkan tegangan hitung dengan tegangan izin menggunakan faktor keamanan yang dinyatakan secara eksplisit.</li><li>Bedakan nilai dalam bidang dari nilai absolut tiga dimensi sebelum menetapkan pemeriksaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap batas tegangan geser adalah rasio tegangan izin terhadap tegangan geser hitung, bila kedua besaran memakai dasar yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>n=τizin/τhitung; syarat pemeriksaan sederhana: τhitung≤τizin. Pilih τhitung=τmaks,bidang atau τmaks,3D sesuai persyaratan desain.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan dengan τmaks,3D=36 MPa memiliki batas izin dokumen 90 MPa. Faktor keamanan n=90/36=2,50, sehingga memenuhi kriteria contoh nminimum=2,0. Latihan: τizin=72 MPa dan τhitung=48 MPa; kunci: n=1,50, sehingga tidak memenuhi nminimum=2,0.</p>
<h4>Batas Cakupan</h4><p>Batas izin dan faktor minimum harus berasal dari standar, spesifikasi, atau penanggung jawab desain; angka contoh bukan ketentuan universal.</p>
<h4>Keterkaitan</h4><p>Setelah lolos pemeriksaan numerik, identifikasi lokasi dan bentuk kerusakan yang tetap perlu dicegah dalam operasi.</p>
<p><strong>Sumber:</strong> Spesifikasi desain proyek dan standar material yang berlaku; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>D. Tegangan Geser Maksimum dalam Bidang dan di Luar Bidang: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan konsentrasi tegangan geser dengan tindakan pencegahan pada komponen dan sambungan.</p>
<h4>Poin bahasan</h4><ul><li>Periksa kemungkinan retak pada takikan, lubang, perubahan penampang, dan tepi sambungan.</li><li>Evaluasi slip atau deformasi pada sambungan baut, pasak, dan bidang kontak.</li><li>Tinjau beban berulang, korosi, serta mutu pengerjaan sebagai faktor yang dapat mempercepat kerusakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal geser adalah kerusakan yang berkembang ketika tegangan tangensial menyebabkan pergeseran relatif atau retak pada suatu bidang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keadaan bidang, hitung τmaks,bidang=√[((σx−σy)/2)²+τxy²]; untuk pemeriksaan tiga dimensi, gunakan τmaks,3D=(σmaks−σmin)/2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada poros bertakik, σx=50 MPa, σy=10 MPa, τxy=20 MPa memberi R=√(20²+20²)=28,3 MPa. Radius takik dapat menaikkan tegangan setempat, sehingga pemeriksaan tegangan nominal saja belum menjamin ketahanan. Latihan: σx=30, σy=10, τxy=15 MPa; kunci: τmaks,bidang=18,0 MPa.</p>
<h4>Batas Cakupan</h4><p>Persamaan transformasi tegangan tidak memprediksi umur retak, mutu sambungan, atau laju korosi; gunakan inspeksi dan ketentuan desain yang relevan.</p>
<h4>Keterkaitan</h4><p>Temuan lokasi rawan membantu menetapkan spesifikasi komponen katalog dan kebutuhan pemeriksaan berkala.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; panduan inspeksi dan standar sambungan yang berlaku.</p>
</details>
<details><summary><h3>E. Tegangan Geser Maksimum dalam Bidang dan di Luar Bidang: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih komponen berdasarkan data katalog yang dapat dibandingkan dengan hasil analisis tegangan geser.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan bahan, ukuran, kondisi layanan, dan jenis pembebanan dengan lembar data pabrikan.</li><li>Periksa apakah rating katalog menyatakan tegangan izin, beban, tekanan, atau kapasitas sambungan.</li><li>Minta klarifikasi pabrikan jika dasar rating atau faktor reduksinya tidak tersedia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rating katalog adalah kapasitas yang dinyatakan produsen untuk konfigurasi dan kondisi penggunaan tertentu, bukan otomatis tegangan izin universal.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung τmaks,bidang=R atau τmaks,3D=(σmaks−σmin)/2; bandingkan hanya dengan rating berbasis besaran dan kondisi yang sepadan.</p>
<h4>Contoh &amp; latihan</h4><p>Katalog pasak mencantumkan tegangan geser izin 55 MPa. Hasil analisis sambungan memberi σx=40 MPa, σy=0, τxy=18 MPa; R=√(20²+18²)=26,9 MPa. Rasio izin terhadap hasil=55/26,9=2,04. Latihan: rating 48 MPa dan hasil 32 MPa; kunci: rasio=1,50.</p>
<h4>Batas Cakupan</h4><p>Contoh mengasumsikan rating katalog memang berupa tegangan geser izin. Kapasitas beban tidak boleh dianggap setara tanpa luas efektif dan metode.</p>
<h4>Keterkaitan</h4><p>Untuk bejana tekan dinding tipis, data material dan tekanan desain juga perlu cocok dengan tegangan hoop serta longitudinal hasil perhitungan.</p>
<p><strong>Sumber:</strong> Katalog teknis pabrikan komponen terpilih; Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
</details>
<details><summary><h2>Bab 7: Transformasi Regangan dan Lingkaran Mohr Regangan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau perubahan komponen regangan ketika arah pengamatan diputar, lalu menghubungkannya dengan penggunaan diagram Mohr dan pemeriksaan teknis. Pembahasan dibatasi pada interpretasi regangan;</p>
<details><summary><h3>A. Transformasi Regangan dan Lingkaran Mohr Regangan Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali risiko salah membaca regangan utama saat orientasi komponen berubah, khususnya ketika penilaian deformasi menjadi dasar pencegahan retak atau perubahan bentuk yang tidak.</p>
<h4>Poin bahasan</h4><ul><li>Regangan normal bertanda positif untuk tarik dan negatif untuk tekan; kesepakatan tanda harus dipakai.</li><li>Pada diagram Mohr regangan, ordinat geser adalah setengah regangan geser teknik, yaitu γxy/2.</li><li>Regangan utama terjadi saat komponen geser pada bidang terpilih bernilai nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan utama adalah nilai regangan normal pada orientasi yang tidak memiliki regangan geser. Nilainya menunjukkan respons arah, bukan kriteria kegagalan material.</p>
<h4>Rumus &amp; prosedur</h4><p>εθ=(εx+εy)/2+[(εx−εy)/2]cos2θ+(γxy/2)sin2θ. Pusat lingkaran Cε=(εx+εy)/2; jari-jari Rε=√{[(εx−εy)/2]²+(γxy/2)²}. Regangan utama ialah Cε±Rε.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk εx=400 με, εy=−100 με, γxy=300 με, diperoleh Cε=150 με dan Rε=291,5 με; regangan utama 441,5 με serta −141,5 με. Pada θ=30°, εθ=150+125+129,9=404,9 με. Latihan: jika εx=200 με, εy=0, γxy=200 με, tentukan Cε. (kunci: 100 με).</p>
<h4>Batas Cakupan</h4><p>Nilai regangan saja tidak menetapkan keamanan komponen; hubungan konstitutif, sifat bahan, kondisi tumpuan, dan kriteria desain perlu dinilai.</p>
<h4>Keterkaitan</h4><p>Identifikasi orientasi regangan ekstrem membantu memilih arah pemasangan pengukur regangan dan mengarahkan pemeriksaan deformasi pada area kritis.</p>
<p><strong>Sumber:</strong> Rujukan: Gere dan Goodno, Mechanics of Materials, pembahasan transformasi regangan; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Transformasi Regangan dan Lingkaran Mohr Regangan Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun dasar pemeriksaan katalog komponen dengan membandingkan respons regangan hasil pengukuran terhadap orientasi, rentang, dan spesifikasi produk yang dinyatakan pabrikan.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan katalog menyebut jenis regangan, rentang ukur, toleransi, dan kondisi pemasangan.</li><li>Gunakan transformasi koordinat untuk mengubah hasil pada sumbu ukur menjadi arah komponen.</li><li>Periksa apakah satuan katalog berupa regangan tanpa dimensi, mikroregangan, atau keluaran listrik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rentang ukur adalah interval nilai yang dapat ditampilkan atau diterima oleh perangkat tanpa melampaui spesifikasi operasinya. Rentang ini bukan batas tegangan izin material.</p>
<h4>Rumus &amp; prosedur</h4><p>εθ=εx cos²θ+εy sin²θ+γxy sinθ cosθ. Untuk roset tiga arah, data εa, εb, εc pada sudut yang diketahui dapat dipakai menyelesaikan εx, εy, dan γxy melalui persamaan transformasi masing-masing orientasi.</p>
<h4>Contoh &amp; latihan</h4><p>Roset menunjukkan εx=250 με, εy=50 με, dan γxy=120 με. Pada sumbu katalog yang diputar 45°, εθ=250(0,5)+50(0,5)+120(0,5)=210 με. Perangkat dengan rentang ±500 με mencakup nilai itu. Latihan: untuk putaran 90°, berapa εθ? (kunci: 50 με).</p>
<h4>Batas Cakupan</h4><p>Kesesuaian rentang belum membuktikan kesesuaian komponen terhadap beban; verifikasi bahan, geometri, suhu operasi, sambungan, serta ketentuan.</p>
<h4>Keterkaitan</h4><p>Hasil transformasi memberi besaran searah sumbu produk sehingga spesifikasi katalog dapat dibaca pada orientasi yang tepat, bukan melalui.</p>
<p><strong>Sumber:</strong> Rujukan: Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials; lembar data pabrikan perangkat ukur yang dipilih.</p>
</details>
<details><summary><h3>C. Transformasi Regangan dan Lingkaran Mohr Regangan Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji hasil transformasi regangan dengan pemeriksaan independen, agar kekeliruan tanda, sudut, atau faktor dua dapat ditemukan sebelum angka dipakai dalam laporan teknik.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan hasil persamaan transformasi dengan koordinat pada lingkaran Mohr.</li><li>Pastikan putaran fisik θ bersesuaian dengan putaran 2θ pada diagram.</li><li>Uji invariansi jumlah regangan normal terhadap perubahan sumbu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Invariansi adalah besaran yang tidak berubah akibat rotasi sistem koordinat. Untuk regangan bidang, jumlah εx+εy sama dengan jumlah regangan normal pada dua sumbu baru yang saling tegak lurus.</p>
<h4>Rumus &amp; prosedur</h4><p>εx′+εy′=εx+εy. Pada diagram Mohr, koordinat titik memenuhi (ε−Cε)²+(γ/2)²=Rε²; sudut pada lingkaran adalah dua kali sudut rotasi bidang fisik.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil εx=600 με, εy=200 με, γxy=400 με, lalu putar sumbu 30°. Persamaan memberi εx′=400+100+173,2=673,2 με. Karena jumlah tetap 800 με, εy′ harus 126,8 με. Latihan: jika hasil hitungan lain memberi εy′=126,8 με, berapa jumlah pasangan baru? (kunci: 800 με).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan invariansi tidak mengungkap semua kesalahan, misalnya penggunaan data dari titik ukur berbeda atau salah orientasi roset.</p>
<h4>Keterkaitan</h4><p>Perhitungan tangan menjadi acuan silang bagi hasil perangkat lunak sederhana atau spreadsheet, tanpa mengubah pemeriksaan ini menjadi analisis elemen.</p>
<p><strong>Sumber:</strong> Rujukan: Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials, bagian transformasi regangan.</p>
</details>
<details><summary><h3>D. Transformasi Regangan dan Lingkaran Mohr Regangan Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesalahan saat pengukuran lapangan dan pembacaan diagram regangan, terutama akibat pemasangan sensor yang tidak sesuai arah atau pencatatan tanda yang tidak seragam.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyamakan γxy dengan ordinat γxy/2 pada lingkaran Mohr.</li><li>Catat arah sumbu, sudut sensor, dan konvensi tanda sebelum melakukan rotasi.</li><li>Hindari mencampur mikroregangan dengan regangan desimal tanpa konversi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan geser teknik γxy adalah perubahan sudut antara dua garis yang semula tegak lurus, dinyatakan dalam radian untuk nilai kecil. Komponen tensor geser εxy bernilai γxy/2.</p>
<h4>Rumus &amp; prosedur</h4><p>γxy=2εxy. Transformasi regangan geser dapat ditulis γx′y′=−(εx−εy)sin2θ+γxy cos2θ, dengan orientasi sumbu baru mengikuti konvensi rotasi yang dinyatakan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika εx=300 με, εy=100 με, dan γxy=80 με, ordinat lingkaran Mohr adalah 40 με, bukan 80 με. Memakai 80 sebagai ordinat akan menghasilkan jari-jari keliru: nilai benar √(100²+40²)=107,7 με. Latihan: untuk γxy=−60 με, berapa ordinat diagram? (kunci: −30 με).</p>
<h4>Batas Cakupan</h4><p>Persamaan rotasi bergantung pada definisi arah positif sudut dan sumbu. Cocokkan konvensi gambar kerja atau alat ukur sebelum menginterpretasikan.</p>
<h4>Keterkaitan</h4><p>Catatan bengkel yang menyertakan unit, orientasi, dan sketsa sumbu memudahkan insinyur menelusuri sumber selisih antara hasil ukur dan perhitungan.</p>
<p><strong>Sumber:</strong> Rujukan: Beer dan Johnston, Mechanics of Materials; manual pemasangan dan kalibrasi sensor regangan yang digunakan.</p>
</details>
<details><summary><h3>E. Transformasi Regangan dan Lingkaran Mohr Regangan Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengintegrasikan nilai regangan tertransformasi ke keputusan rancangan tanpa mengaburkan perbedaan antara respons deformasi dan penilaian kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan sumbu yang relevan berdasarkan arah geometri dan fungsi komponen.</li><li>Untuk bejana tipis, bedakan arah keliling dari arah memanjang sebelum mengubah tegangan menjadi regangan.</li><li>Nyatakan asumsi bahan elastis linier dan tegangan bidang bila digunakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan elastis adalah perubahan bentuk yang berbanding lurus dengan tegangan selama asumsi elastis linier berlaku. Perhitungan ini tidak dengan sendirinya menetapkan umur lelah atau faktor keamanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Bejana silinder tipis: σh=pr/t dan σl=pr/(2t). Untuk tegangan bidang, εh=(σh−νσl)/E dan εl=(σl−νσh)/E.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan p=1,2 MPa, r=500 mm, t=8 mm, E=200.000 MPa, ν=0,30, didapat σh=75 MPa, σl=37,5 MPa; lalu εh=318,75 με dan εl=75 με. Latihan: untuk bejana bola pada p, r, t yang sama, berapa tegangan membrannya? (kunci: 37,5 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus dinding tipis mensyaratkan ketebalan kecil terhadap jari-jari dan tidak menggantikan pemeriksaan sambungan, korosi, beban eksternal, maupun.</p>
<h4>Keterkaitan</h4><p>Keputusan arah pengukuran mengikuti tegangan membran dominan, sedangkan persetujuan rancangan memerlukan evaluasi menyeluruh di luar transformasi.</p>
<p><strong>Sumber:</strong> Rujukan: Engineering LibreTexts, Thin-Walled Pressure Vessels; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>F. Transformasi Regangan dan Lingkaran Mohr Regangan Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan notasi yang konsisten agar persamaan transformasi, data pengukuran, dan gambar lingkaran dapat ditafsirkan sama oleh penyusun maupun pemeriksa dokumen.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan ε untuk regangan normal dan γ untuk regangan geser teknik.</li><li>Cantumkan sumbu x-y serta orientasi positif θ pada sketsa.</li><li>Bedakan satuan tegangan dari regangan yang tak berdimensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan normal ε adalah perubahan panjang relatif terhadap panjang awal. Regangan merupakan besaran tak berdimensi, tetapi lazim ditulis dalam mm/mm, μm/m, atau mikroregangan (με).</p>
<h4>Rumus &amp; prosedur</h4><p>1 με=10⁻⁶ m/m. Untuk regangan bidang, Cε=(εx+εy)/2 dan Rε=√{[(εx−εy)/2]²+(γxy/2)²}; nilai ekstrem adalah Cε±Rε.</p>
<h4>Contoh &amp; latihan</h4><p>Data εx=−150 με, εy=50 με, γxy=100 με menghasilkan Cε=−50 με dan Rε=√(100²+50²)=111,8 με. Ekstremnya 61,8 με serta −161,8 με. Latihan: ubah 250 με menjadi bentuk desimal m/m. (kunci: 0,000250 m/m).</p>
<h4>Batas Cakupan</h4><p>Jangan menambahkan satuan MPa pada ε atau γ. Tegangan memakai satuan tekanan; regangan tidak memiliki dimensi, meskipun format pelaporan dapat.</p>
<h4>Keterkaitan</h4><p>Daftar simbol pada awal lembar hitung mencegah salah tafsir antara γxy sebagai regangan geser teknik dan εxy sebagai komponen tensor geser.</p>
<p><strong>Sumber:</strong> Rujukan: Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials, notasi transformasi regangan.</p>
</details>
</details>
<details><summary><h2>Bab 8: Regangan Bidang dan Pembacaan Roset Regangan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau regangan bidang dan cara membaca roset regangan secara ringkas, dari pemeriksaan pemasangan hingga penafsiran hasil hitung. Angka roset menjadi dasar penentuan keadaan regangan, tetapi keputusan desain.</p>
<details><summary><h3>A. Regangan Bidang dan Pembacaan Roset Regangan Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kesalahan lapangan yang dapat mengubah pembacaan roset dan hasil penafsiran regangan bidang.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan permukaan benda bersih dan kisi ukur menempel tanpa rongga.</li><li>Catat arah setiap elemen terhadap sumbu acuan sebelum pembebanan.</li><li>Periksa keseragaman beban serta kestabilan suhu selama pengukuran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Roset regangan ialah susunan beberapa kisi pengukur pada arah berbeda untuk memperoleh komponen regangan di satu titik. Regangan bidang menganggap komponen tegak lurus permukaan pengukuran dapat.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk roset 0°-45°-90°, εx=ε0, εy=ε90, dan γxy=2ε45−ε0−ε90. Sudut kisi yang keliru membuat komponen geser hasil hitung tidak mewakili orientasi sebenarnya.</p>
<h4>Contoh &amp; latihan</h4><p>Misal ε0=120 με, ε45=80 με, ε90=−20 με. Maka γxy=160−120−(−20)=60 με. Latihan: jika ε0=100 με, ε45=70 με, ε90=−10 με, tentukan γxy (kunci: 50 με).</p>
<h4>Batas Cakupan</h4><p>Lem yang mengelupas, kabel terganggu, atau gradien suhu dapat menghasilkan bacaan semu. Ukur ulang bila satu kisi menyimpang tanpa sebab mekanis yang.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini mendahului transformasi regangan dan penentuan regangan utama pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> D.J. Dunn, Engineering LibreTexts, pembahasan pengukuran regangan; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Regangan Bidang dan Pembacaan Roset Regangan Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah hasil roset menjadi dasar keputusan desain yang dapat ditelusuri, tanpa mencampurkannya dengan teori kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan apakah nilai yang dipakai hasil ukur, hasil transformasi, atau nilai rencana.</li><li>Bandingkan respons dengan batas regangan yang ditetapkan untuk fungsi komponen.</li><li>Dokumentasikan orientasi sumbu, kondisi beban, dan ketidakpastian alat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pemilihan tindakan teknis setelah respons terukur dibandingkan dengan persyaratan layanan dan batas regangan yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika batas regangan izin εizin tersedia, rasio pemanfaatan dapat ditulis Uε=|εukur|/εizin. Nilai Uε di bawah satu menunjukkan batas itu belum terlampaui, bukan jaminan umum terhadap semua mode kerusakan.</p>
<h4>Contoh &amp; latihan</h4><p>Roset menghasilkan regangan utama 420 με dan batas izin proyek 600 με, sehingga Uε=420/600=0,70. Hasil memenuhi batas yang dipilih. Latihan: εukur=360 με dan εizin=480 με, hitung Uε (kunci: 0,75).</p>
<h4>Batas Cakupan</h4><p>Jangan menetapkan εizin dari angka tegangan tanpa hubungan bahan yang sesuai, misalnya modulus elastisitas dan kondisi temperatur.</p>
<h4>Keterkaitan</h4><p>Keluaran keputusan memakai simbol yang diseragamkan dalam bagian notasi serta persamaan kerja.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Regangan Bidang dan Pembacaan Roset Regangan Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan simbol agar pembacaan, perhitungan, dan pelaporan roset tidak tertukar.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan regangan normal dari regangan geser teknik.</li><li>Nyatakan satuan regangan sebagai tak berdimensi atau mikroregangan.</li><li>Tulis sudut kisi relatif terhadap sumbu x yang dinyatakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>εx dan εy menyatakan regangan normal pada sumbu x dan y, sedangkan γxy adalah regangan geser teknik. Besaran εx, εy, dan γxy tidak bersatuan; 1 με sama dengan 10⁻⁶ regangan.</p>
<h4>Rumus &amp; prosedur</h4><p>εθ=εx cos²θ+εy sin²θ+γxy sinθ cosθ. Karena faktor geser pada persamaan ini ialah γxy, menggantinya dengan εxy tanpa perubahan faktor akan memberi hasil salah.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk εx=200 με, εy=−40 με, γxy=80 με pada θ=45°, εθ=80+160+40=280 με. Latihan: εx=100 με, εy=20 με, γxy=40 με, θ=45° (kunci: 80+40+20=140 με).</p>
<h4>Batas Cakupan</h4><p>Konvensi tanda harus konsisten: regangan tarik lazimnya positif dan tekan negatif. Catat apakah keluaran alat menampilkan γxy atau komponen tensor.</p>
<h4>Keterkaitan</h4><p>Notasi yang konsisten memungkinkan penggunaan persamaan transformasi pada lembar hitung berikutnya.</p>
<p><strong>Sumber:</strong> Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>D. Regangan Bidang dan Pembacaan Roset Regangan Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan yang sesuai untuk memperoleh regangan utama dari hasil kisi roset.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan orientasi kisi yang diketahui dan datum pembacaan yang sama.</li><li>Pisahkan regangan rata-rata dari bagian yang berubah terhadap arah.</li><li>Tafsirkan hasil sebagai keadaan lokal pada lokasi pemasangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan utama ialah nilai normal ekstrem pada suatu titik ketika sumbu pengamatan diputar, sehingga regangan geser pada sumbu tersebut nol.</p>
<h4>Rumus &amp; prosedur</h4><p>εavg=(εx+εy)/2 dan ε1,2=εavg±√[((εx−εy)/2)²+(γxy/2)²]. Sudut utama memenuhi tan(2θp)=γxy/(εx−εy); gunakan fungsi atan2 agar kuadran tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan εx=300 με, εy=100 με, γxy=200 με, εavg=200 με dan akar=√(100²+100²)=141,4 με. Jadi ε1=341,4 με dan ε2=58,6 με. Latihan: εx=200, εy=0, γxy=0 με (kunci: ε1=200 με; ε2=0 με).</p>
<h4>Batas Cakupan</h4><p>Persamaan mengandaikan deformasi kecil dan pengukuran mewakili satu titik. Pada gradien tajam, hasil kisi berukuran terbatas dapat merata-ratakan.</p>
<h4>Keterkaitan</h4><p>Nilai ekstrem tersebut dapat disajikan secara grafis sebagai lingkaran regangan, dengan komponen geser tensor sebagai ordinat.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details><summary><h3>E. Regangan Bidang dan Pembacaan Roset Regangan Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan urutan kerja yang dapat diulang untuk roset tiga elemen berorientasi 0°, 45°, dan 90°.</p>
<h4>Poin bahasan</h4><ul><li>Periksa identitas kanal dan arah tiap kisi pada gambar pemasangan.</li><li>Konversi seluruh bacaan ke satu satuan sebelum operasi aritmetika.</li><li>Simpan angka antara agar pembulatan tidak menumpuk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Roset 0°-45°-90° memiliki elemen pada sumbu x, diagonal, dan sumbu y. Tiga bacaan ini cukup untuk memperoleh εx, εy, serta γxy dalam asumsi regangan bidang.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil εx=ε0, εy=ε90, lalu γxy=2ε45−ε0−ε90. Berikutnya hitung εavg dan jari-jari lingkaran regangan Rε=√[((εx−εy)/2)²+(γxy/2)²], kemudian ε1,2=εavg±Rε.</p>
<h4>Contoh &amp; latihan</h4><p>Bacaan 150, 90, dan 30 με memberi εx=150, εy=30, γxy=180−150−30=0 με. Maka εavg=90 dan Rε=60 με, sehingga ε1=150 serta ε2=30 με. Latihan: ε0=80, ε45=60, ε90=20 με (kunci: γxy=20 με).</p>
<h4>Batas Cakupan</h4><p>Verifikasi orientasi roset sebelum menghitung; susunan sudut berbeda memerlukan persamaan inversi yang sesuai.</p>
<h4>Keterkaitan</h4><p>Hasil hitung dapat diperiksa silang dengan tabel atau grafik transformasi regangan.</p>
<p><strong>Sumber:</strong> D.J. Dunn, Engineering LibreTexts, materi strain roset; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>F. Regangan Bidang dan Pembacaan Roset Regangan Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca keluaran tabel atau grafik transformasi tanpa kehilangan tanda, orientasi, maupun satuan.</p>
<h4>Poin bahasan</h4><ul><li>Periksa judul kolom dan definisi sumbu sebelum mengambil angka.</li><li>Gunakan grafik sebagai pemeriksaan silang, bukan pengganti data mentah.</li><li>Tandai titik ekstrem dan sudut yang dirujuk pada sumbu awal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lingkaran Mohr untuk regangan menggambarkan perubahan regangan normal terhadap setengah regangan geser teknik. Pusatnya εavg; jari-jarinya Rε.</p>
<h4>Rumus &amp; prosedur</h4><p>Koordinat pusat ialah (εavg,0), dengan Rε=√[((εx−εy)/2)²+(γxy/2)²]. Titik pada diagram berada di (εx,γxy/2); sudut pada lingkaran adalah dua kali rotasi fisik sumbu.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk εx=100 με, εy=20 με, γxy=40 με, pusat 60 με dan Rε=√(40²+20²)=44,7 με. Ekstremnya 104,7 dan 15,3 με. Latihan: pusat untuk εx=80, εy=40 με (kunci: 60 με).</p>
<h4>Batas Cakupan</h4><p>Pastikan grafik memakai konvensi tanda geser yang sama dengan laporan alat. Pembacaan visual kurang presisi daripada evaluasi numerik persamaan.</p>
<h4>Keterkaitan</h4><p>Nilai grafik yang telah diverifikasi dapat dibandingkan dengan batas regangan operasional.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>G. Regangan Bidang dan Pembacaan Roset Regangan Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pemeriksaan batas regangan yang transparan tanpa menyimpulkan kriteria kegagalan material.</p>
<h4>Poin bahasan</h4><ul><li>Pilih batas dari spesifikasi komponen atau persyaratan proyek yang berlaku.</li><li>Bandingkan besaran sejenis pada arah dan kondisi lingkungan yang sama.</li><li>Laporkan margin serta ketidakpastian pengukuran secara terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan berbasis regangan, bila digunakan dalam prosedur proyek, membandingkan batas regangan yang diizinkan dengan regangan rencana.</p>
<h4>Rumus &amp; prosedur</h4><p>nε=εizin/εrencana untuk regangan positif yang dibandingkan pada definisi sama. Syarat pemeriksaan ialah εrencana≤εizin, atau nε≥1; faktor tambahan dapat diwajibkan oleh standar proyek.</p>
<h4>Contoh &amp; latihan</h4><p>Jika εizin=500 με dan εrencana=250 με, nε=500/250=2,00, sehingga pemeriksaan batas ini terpenuhi. Latihan: batas 450 με, rencana 300 με (kunci: nε=1,50).</p>
<h4>Batas Cakupan</h4><p>Jangan menamai hasil tersebut faktor keamanan universal. Regangan izin bergantung pada bahan, temperatur, durasi beban, dan ketentuan desain;</p>
<h4>Keterkaitan</h4><p>Keputusan akhir harus merujuk kembali pada kualitas data roset, asumsi transformasi, dan persyaratan layanan komponen.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; spesifikasi desain dan prosedur mutu yang berlaku untuk komponen.</p>
</details>
</details>
<details><summary><h2>Bab 9: Bejana Tekan Dinding Tipis: Tegangan Keliling (Hoop) Silinder</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah tegangan keliling pada silinder berdinding tipis, mulai dari pemilihan model hingga pemeriksaan batas kerja dan potensi kerusakan.</p>
<details><summary><h3>A. Bejana Tekan Dinding Tipis: Tegangan Keliling (Hoop) Silinder: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan persamaan tegangan keliling silinder dan mengenali kondisi yang membuat pendekatan membran layak digunakan.</p>
<h4>Poin bahasan</h4><ul><li>Untuk silinder tipis bertekanan internal, tegangan keliling rata-rata dihitung dengan sh = p r/t.</li><li>Besaran p ialah tekanan ukur internal, r jari-jari bagian dalam, dan t ketebalan dinding.</li><li>Model menganggap geometri silinder teratur, bahan homogen, serta tegangan seragam menjauhi sambungan dan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan hoop adalah tegangan normal tangensial yang cenderung membelah selubung silinder sepanjang garis sejajar sumbu.</p>
<h4>Rumus &amp; prosedur</h4><p>sh = p r/t; untuk kondisi ujung tertutup, tegangan longitudinal membran sl = p r/(2t).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan p = 1,2 MPa, r = 0,30 m, dan t = 0,006 m, sh = 1,2 × 0,30/0,006 = 60 MPa. Karena sl = 30 MPa, keadaan jauh dari ujung memuat dua tegangan normal berbeda. Latihan: p = 0,8 MPa, r = 0,25 m, t = 0,005 m; tentukan sh (kunci: 40 MPa).</p>
<h4>Batas Cakupan</h4><p>Pendekatan tidak menangkap konsentrasi tegangan pada nozel, las, perubahan ketebalan, atau daerah penutup.</p>
<h4>Keterkaitan</h4><p>Nilai sh dan sl dapat diperlakukan sebagai tegangan bidang untuk memperoleh tegangan utama melalui transformasi tegangan.</p>
<p><strong>Sumber:</strong> Rujukan persamaan: Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials;</p>
</details>
<details><summary><h3>B. Bejana Tekan Dinding Tipis: Tegangan Keliling (Hoop) Silinder: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan urutan kerja yang dapat diikuti untuk menghitung tegangan keliling tanpa tertukar antara tekanan, diameter, dan jari-jari.</p>
<h4>Poin bahasan</h4><ul><li>Catat tekanan desain atau tekanan operasi yang diminta, lalu samakan satuannya dengan dimensi.</li><li>Periksa apakah ukuran yang tersedia berupa diameter dalam; bila ya, gunakan r = D/2.</li><li>Substitusikan data ke relasi tegangan selubung, kemudian laporkan hasil beserta satuan dan pembulatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah urutan penetapan data, pemeriksaan konsistensi, substitusi, dan penilaian hasil terhadap nilai acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika diameter dalam diketahui, sh = pD/(2t), yang setara dengan p r/t.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah tabung memiliki D = 0,80 m, t = 0,010 m, dan p = 0,90 MPa. Jari-jari dalamnya 0,40 m; maka sh = 0,90 × 0,40/0,010 = 36 MPa. Latihan: D = 0,60 m, t = 0,008 m, p = 0,64 MPa; cari sh (kunci: 24 MPa).</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur tekanan absolut dengan tekanan ukur tanpa menetapkan tekanan luar acuan. Ketebalan nominal juga belum tentu sama dengan ketebalan.</p>
<h4>Keterkaitan</h4><p>Setelah hasil diperoleh, tegangan longitudinal dapat ditambahkan sebagai komponen ortogonal untuk membentuk keadaan tegangan bidang.</p>
<p><strong>Sumber:</strong> Urutan ini mengikuti pemakaian persamaan bejana berdinding tipis pada Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Bejana Tekan Dinding Tipis: Tegangan Keliling (Hoop) Silinder: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pembaca memakai tabel sifat bahan atau grafik acuan secara tertib tanpa memperlakukan nilai ilustratif sebagai ketentuan universal.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan tabel menyatakan jenis bahan, kondisi perlakuan, temperatur, dan satuan tegangan yang cocok.</li><li>Baca kolom nilai izin atau sifat mekanik sesuai definisi dokumen, bukan hanya angka terbesar yang tampak.</li><li>Untuk grafik, identifikasi sumbu tekanan, dimensi geometri, kurva parameter, serta metode interpolasinya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai acuan adalah besaran terbitan yang berlaku hanya untuk cakupan material dan kondisi yang diterangkan oleh sumbernya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tabel yang menyediakan tegangan izin Sizin, indeks pemakaian dapat ditulis U = sh/Sizin.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan tabel proyek menetapkan Sizin = 120 MPa untuk kondisi layanan tertentu. Bila hasil hitung sh = 48 MPa, U = 48/120 = 0,40. Nilai itu menunjukkan pemakaian 40 persen terhadap acuan tersebut. Latihan: sh = 72 MPa dan Sizin = 144 MPa; hitung U (kunci: 0,50 atau 50 persen).</p>
<h4>Batas Cakupan</h4><p>Angka tabel di sini bersifat contoh, bukan kutipan standar desain. Verifikasi edisi, yurisdiksi, kategori sambungan, temperatur, dan faktor koreksi.</p>
<h4>Keterkaitan</h4><p>Indeks tabel hanya menilai hoop terhadap acuan yang dipilih; tegangan lain dan kondisi lokal tetap memerlukan pemeriksaan terpisah.</p>
<p><strong>Sumber:</strong> Gunakan standar bejana tekan resmi yang berlaku di lokasi proyek serta lembar data bahan yang dapat ditelusuri.</p>
</details>
<details><summary><h3>D. Bejana Tekan Dinding Tipis: Tegangan Keliling (Hoop) Silinder: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan tegangan keliling terhitung dengan batas izin yang relevan, serta menjelaskan arti faktor keamanan dalam konteks terbatas.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan lebih dahulu dasar pembanding, misalnya tegangan izin yang ditetapkan standar atau spesifikasi.</li><li>Pastikan kriteria memakai basis tegangan yang sama dan memasukkan kondisi layanan yang diwajibkan.</li><li>Laporkan rasio pemakaian maupun margin, bukan sekadar menyatakan komponen aman.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap batas yang dipilih ialah perbandingan kapasitas acuan dengan respons tegangan yang dihitung.</p>
<h4>Rumus &amp; prosedur</h4><p>n = Sizin/sh; syarat pemeriksaan sederhana ialah sh ≤ Sizin, atau n ≥ 1.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sh = 88,8 MPa dan Sizin = 148 MPa, faktor keamanan n = 148/88,8 = 1,67. Rasio tersebut berlaku hanya bagi pembanding yang ditetapkan, bukan penilaian menyeluruh atas bejana. Latihan: sh = 75 MPa, Sizin = 150 MPa; tentukan n (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Kriteria sederhana ini bukan pengganti verifikasi kode, evaluasi sambungan, korosi, tekanan transien, maupun kombinasi beban yang disyaratkan.</p>
<h4>Keterkaitan</h4><p>Hoop dapat menjadi komponen dominan, tetapi kelayakan perlu mempertimbangkan longitudinal dan geser bila pembebanan tidak aksisimetris.</p>
<p><strong>Sumber:</strong> Pilih faktor dan batas izin dari kode desain yang diadopsi, spesifikasi pemilik, serta data material yang disahkan.</p>
</details>
<details><summary><h3>E. Bejana Tekan Dinding Tipis: Tegangan Keliling (Hoop) Silinder: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan tegangan keliling dengan kerusakan yang mungkin muncul, sekaligus menunjukkan keterbatasan pemeriksaan tegangan rata-rata.</p>
<h4>Poin bahasan</h4><ul><li>Tekanan internal dapat memicu luluh atau robek memanjang ketika tegangan tangensial melampaui kemampuan.</li><li>Cacat las, takik, dan korosi setempat dapat menaikkan tegangan lokal dibandingkan nilai membran.</li><li>Tekanan berulang dapat menyebabkan retak lelah, sedangkan kehilangan kestabilan mungkin dominan saat tekanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme kerusakan yang membatasi fungsi atau keutuhan komponen, seperti luluh, retak, kebocoran, atau runtuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk silinder tertutup tipis, rasio tegangan membran adalah sh/sl = 2; keduanya tetap harus dinilai sesuai kondisi aktual.</p>
<h4>Contoh &amp; latihan</h4><p>Pada p = 1,5 MPa, r = 0,20 m, dan t = 0,005 m, sh = 60 MPa dan sl = 30 MPa. Nilai rata-rata ini tidak mengungkap puncak di sekitar cacat las. Latihan: bila sh = 54 MPa, berapa sl menurut model ujung tertutup? (kunci: 27 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan membran tidak memprediksi umur lelah, ukuran retak kritis, kebocoran, atau tekanan runtuh akibat tekuk;</p>
<h4>Keterkaitan</h4><p>Pemeriksaan tegangan kombinasi membantu memilah komponen dominan, tetapi tidak menggantikan inspeksi dan penilaian integritas.</p>
<p><strong>Sumber:</strong> Mode kerusakan harus ditinjau dengan kode bejana tekan, prosedur inspeksi, serta panduan integritas yang sesuai layanan.</p>
</details>
</details>
<details><summary><h2>Bab 10: Bejana Tekan Dinding Tipis: Tegangan Longitudinal dan Kepala Bola</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan tekanan internal dengan tegangan membran pada silinder dan kepala bola, lalu menempatkan hasil hitungan dalam alur pemilihan serta pemeriksaan komponen.</p>
<details><summary><h3>A. Bejana Tekan Dinding Tipis: Tegangan Longitudinal dan Kepala Bola: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara membandingkan tegangan hasil tekanan dengan tegangan izin bahan tanpa mengaburkan perbedaan geometri silinder dan bola.</p>
<h4>Poin bahasan</h4><ul><li>Untuk silinder, tegangan hoop dua kali tegangan longitudinal pada asumsi dinding tipis.</li><li>Kepala bola memiliki tegangan membran sama besar pada dua arah tangensial.</li><li>Faktor keamanan dihitung terhadap acuan kekuatan yang dinyatakan dan kondisi bahan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan izin adalah batas tegangan kerja yang ditetapkan untuk pemeriksaan desain; faktor keamanan merupakan rasio kekuatan acuan terhadap tegangan kerja yang dibandingkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Silinder: σh=pr/t dan σl=pr/(2t); bola: σb=pr/(2t). Pemeriksaan: σkerja≤σizin; n=Srujukan/σkerja.</p>
<h4>Contoh &amp; latihan</h4><p>Silinder berjari-jari 0,40 m, tebal 8 mm, dan tekanan 1,2 MPa menghasilkan σh=60 MPa serta σl=30 MPa. Jika σizin hoop 90 MPa, rasio izin/kerja ialah 1,50. Latihan: hitung σb untuk bola dengan r=0,30 m, t=6 mm, p=0,8 MPa (kunci: 20 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus membran mengandaikan dinding tipis, bahan homogen, tekanan seragam, dan tidak menghitung sambungan, bukaan, korosi, atau konsentrasi tegangan.</p>
<h4>Keterkaitan</h4><p>Nilai hoop yang mengendalikan silinder menjadi masukan awal bagi pemilihan tebal dan penilaian kapasitas katalog.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, pembahasan bejana tekan berdinding tipis; periksa pula ketentuan tegangan izin pada standar desain yang.</p>
</details>
<details><summary><h3>B. Bejana Tekan Dinding Tipis: Tegangan Longitudinal dan Kepala Bola: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali keadaan tegangan yang dapat memicu kerusakan agar pemeriksaan desain tidak hanya bertumpu pada satu komponen tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Tekanan menimbulkan tegangan membran tarik yang berbeda menurut arah dan bentuk bejana.</li><li>Silinder rentan pada tuntutan hoop lebih tinggi daripada longitudinal.</li><li>Ketidakseragaman ketebalan atau cacat sambungan dapat membuat asumsi membran tidak mewakili keadaan setempat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal dalam konteks pemeriksaan ini adalah bentuk kehilangan fungsi yang perlu dihindari, seperti kebocoran, pembukaan sambungan, atau deformasi permanen;</p>
<h4>Rumus &amp; prosedur</h4><p>Pada elemen bidang silinder, C=(σh+σl)/2 dan R=√[((σh−σl)/2)²+τ²]; σ1,2=C±R. Untuk membran ideal τ=0.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σh=48 MPa, σl=24 MPa, dan τ=0, diperoleh C=36 MPa, R=12 MPa, sehingga tegangan utama 48 MPa dan 24 MPa. Latihan: bila τ=5 MPa, tentukan R (kunci: 13 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan tidak memprediksi umur lelah, retak, atau kebocoran; faktor tersebut memerlukan data material, detail sambungan, dan prosedur pemeriksaan.</p>
<h4>Keterkaitan</h4><p>Peta tegangan utama membantu mengarahkan inspeksi pada arah tarik dominan dan daerah sambungan yang menerima beban tekanan.</p>
<p><strong>Sumber:</strong> Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials, bagian transformasi tegangan dan bejana berdinding tipis.</p>
</details>
<details><summary><h3>C. Bejana Tekan Dinding Tipis: Tegangan Longitudinal dan Kepala Bola: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data katalog secara tertib dengan mengubah kebutuhan tekanan dan geometri menjadi persyaratan komponen yang dapat dibandingkan.</p>
<h4>Poin bahasan</h4><ul><li>Samakan satuan tekanan, diameter, ketebalan, dan temperatur sebelum membaca kapasitas.</li><li>Pastikan bahan, jenis kepala, sambungan, serta rentang operasi sesuai kebutuhan.</li><li>Bedakan tebal nominal dari tebal minimum setelah toleransi manufaktur atau allowance yang dinyatakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data katalog adalah nilai dimensi atau batas operasi yang diterbitkan produsen untuk konfigurasi tertentu; nilainya hanya berlaku ketika kondisi penggunaan cocok dengan keterangan produk.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan awal silinder, σh=pr/t dan σl=pr/(2t). Pada kepala bola, σb=pr/(2t); gunakan radius dan tebal yang ditetapkan katalog.</p>
<h4>Contoh &amp; latihan</h4><p>Katalog menawarkan silinder r=0,25 m dengan tebal efektif 5 mm untuk p=0,6 MPa. Hitungan hoop memberi 30 MPa, sedangkan longitudinal 15 MPa. Latihan: untuk kepala bola pada data sama, hitung tegangan membran (kunci: 15 MPa).</p>
<h4>Batas Cakupan</h4><p>Hitungan ringkas ini bukan pengganti sertifikasi bejana, evaluasi nozzle, aturan temperatur, maupun verifikasi kode konstruksi yang diwajibkan.</p>
<h4>Keterkaitan</h4><p>Sesudah kandidat terpilih, pemeriksaan silang independen memastikan data katalog ditafsirkan dengan satuan dan kondisi batas yang benar.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; gunakan lembar data dan petunjuk teknis spesifik dari produsen komponen.</p>
</details>
<details><summary><h3>D. Bejana Tekan Dinding Tipis: Tegangan Longitudinal dan Kepala Bola: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun pemeriksaan aritmetika independen untuk mendeteksi salah satuan, salah radius, atau kekeliruan membedakan silinder dari bola.</p>
<h4>Poin bahasan</h4><ul><li>Hitung ulang dengan satu sistem satuan yang konsisten.</li><li>Bandingkan rasio tegangan hoop terhadap longitudinal pada silinder ideal.</li><li>Periksa apakah hasil kepala bola berada setara dengan tegangan longitudinal silinder pada p, r, dan t identik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah penghitungan pembanding menggunakan hubungan fisik lain atau besaran turunan, bukan pengganti validasi masukan dan asumsi model.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk silinder ideal, σh/σl=2. Untuk bola, σb=pr/(2t). Pada keadaan bidang umum, τmaks dalam bidang=√[((σx−σy)/2)²+τxy²].</p>
<h4>Contoh &amp; latihan</h4><p>Silinder dengan p=0,9 MPa, r=0,20 m, dan t=6 mm memberi σh=30 MPa serta σl=15 MPa; rasio tepat 2. Bola dengan parameter identik memberi 15 MPa. Latihan: jika σh terhitung 28 MPa, berapa σl ideal (kunci: 14 MPa).</p>
<h4>Batas Cakupan</h4><p>Kesetaraan tersebut berlaku untuk membran ideal; kepala sambungan, bentuk transisi, dan tekanan luar tidak tercakup.</p>
<h4>Keterkaitan</h4><p>Jika dua cara hitung tidak cocok, telusuri definisi diameter atau radius, konversi MPa, serta tebal efektif sebelum menyetujui desain.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials, bab tegangan bidang dan bejana tekan berdinding tipis.</p>
</details>
<details><summary><h3>E. Bejana Tekan Dinding Tipis: Tegangan Longitudinal dan Kepala Bola: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesalahan penerjemahan gambar dan ukuran aktual ke dalam perhitungan tegangan membran.</p>
<h4>Poin bahasan</h4><ul><li>Menggunakan diameter pada rumus yang mensyaratkan radius menggandakan hasil tegangan.</li><li>Memasukkan tebal nominal ketika korosi atau toleransi mengurangi tebal efektif.</li><li>Menerapkan rumus silinder pada kepala bola tanpa mengganti hubungan arah tegangannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tebal efektif ialah ketebalan yang tersedia untuk menahan tekanan setelah pengurangan yang ditentukan oleh spesifikasi desain; pengukurannya perlu dicatat bersama lokasi dan metode ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan radius r, silinder memiliki σh=pr/t dan σl=pr/(2t); bila yang diketahui diameter D, substitusi r=D/2, bukan D.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p=0,5 MPa, D=0,50 m, dan t=5 mm, σh yang benar 25 MPa. Memasukkan D sebagai r memberi 50 MPa, dua kali nilai semestinya. Latihan: hitung σl dari data benar (kunci: 12,5 MPa).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan dimensi tidak memastikan mutu las, kebulatan, kondisi permukaan, atau kesesuaian prosedur fabrikasi.</p>
<h4>Keterkaitan</h4><p>Catatan bengkel tentang ukuran aktual dan identitas bahan harus dikembalikan ke perhitungan sebelum pelepasan produk.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; cocokkan simbol dan dimensi dengan gambar kerja serta prosedur inspeksi bengkel.</p>
</details>
<details><summary><h3>F. Bejana Tekan Dinding Tipis: Tegangan Longitudinal dan Kepala Bola: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum dasar pemilihan konfigurasi dan dokumentasi keputusan tanpa menyatakan kelayakan hanya dari satu angka tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Pilih geometri berdasarkan ruang, kebutuhan sambungan, dan kondisi operasi yang ditetapkan.</li><li>Gunakan tegangan dominan untuk mengarahkan kebutuhan tebal awal, lalu tinjau batas desain yang berlaku.</li><li>Rekam asumsi, sumber data, satuan, dan persetujuan teknis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pemilihan konfigurasi yang memenuhi persyaratan proyek setelah hitungan, data bahan, batas standar, dan verifikasi manufaktur ditinjau bersama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tekanan dan radius sama, σh,silinder=pr/t, sedangkan σb,bola=pr/(2t). Perbandingan ini hanya membandingkan tegangan membran ideal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada p=1 MPa, r=0,30 m, dan t=10 mm, silinder memberi σh=30 MPa serta σl=15 MPa; bola menghasilkan σb=15 MPa. Latihan: tentukan σh silinder jika tebal menjadi 12 mm (kunci: 25 MPa).</p>
<h4>Batas Cakupan</h4><p>Hasil membran saja tidak mengesahkan bejana untuk operasi; tinjau kode, sambungan, bukaan, temperatur, korosi, pengujian, dan persetujuan pihak.</p>
<h4>Keterkaitan</h4><p>Dokumentasi keputusan menyediakan jejak untuk peninjauan independen, pembelian komponen, dan pemeriksaan saat fabrikasi.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; lengkapi dengan kode bejana tekan dan dokumen proyek yang berlaku.</p>
</details>
</details>
<details><summary><h2>Bab 11: Gabungan Tekanan Dalam dan Torsi pada Tabung Dinding Tipis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menilai keadaan tegangan pada tabung dinding tipis yang menerima tekanan dalam dan torsi secara bersamaan. Urutan pembahasan bergerak dari pemeriksaan hasil dan pemilihan data hingga prosedur hitung serta.</p>
<details><summary><h3>A. Gabungan Tekanan Dalam dan Torsi pada Tabung Dinding Tipis: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa apakah hasil tegangan gabungan dari hitungan tangan konsisten secara numerik dan fisik.</p>
<h4>Poin bahasan</h4><ul><li>Pisahkan tegangan normal akibat tekanan dari tegangan geser akibat puntiran.</li><li>Bandingkan nilai utama dengan tegangan rata-rata dan radius lingkaran Mohr.</li><li>Pastikan satuan torsi diubah sebelum digunakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah penghitungan ulang dengan hubungan yang berbeda atau pemeriksaan batas untuk menemukan kesalahan aritmetika, tanda, dan satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk silinder, σh=pr/t dan σl=pr/(2t). Untuk tabung tertutup tipis, τ=T/(2πr²t). Dengan σx=σh, σy=σl, pusat C=(σx+σy)/2 dan radius R=√[((σx−σy)/2)²+τ²]; tegangan utama ialah C±R.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil p=4 MPa, r=100 mm, t=4 mm, T=2,513 kN·m. Diperoleh σh=100 MPa, σl=50 MPa, τ≈10 MPa, C=75 MPa, R≈26,93 MPa, sehingga σ1≈101,93 MPa dan σ2≈48,07 MPa. Nilai rata-rata utama kembali 75 MPa. Latihan: jika τ=0, berapa σ1 dan σ2? (kunci: 100 MPa dan 50 MPa).</p>
<h4>Batas Cakupan</h4><p>Perkiraan berlaku untuk dinding tipis, bahan homogen, dan tegangan membran jauh dari sambungan atau perubahan geometri.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini menjadi gerbang sebelum hasil dipakai untuk menilai kelayakan berdasarkan batas tegangan yang ditetapkan proyek.</p>
<p><strong>Sumber:</strong> Rujukan: Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Gabungan Tekanan Dalam dan Torsi pada Tabung Dinding Tipis: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan pengukuran dan penerapan rumus yang dapat mengubah hasil tegangan secara berarti.</p>
<h4>Poin bahasan</h4><ul><li>Catat apakah ukuran radius diambil pada permukaan dalam, luar, atau garis tengah dinding.</li><li>Jangan mencampur MPa, N·m, dan milimeter tanpa konversi konsisten.</li><li>Tentukan kondisi ujung tabung sebelum menghitung tegangan memanjang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan ialah penyimpangan prosedur dari model fisik yang dipilih, bukan sekadar salah hitung angka.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk silinder tertutup, tegangan memanjang tekanan adalah σl=pr/(2t); untuk tutup terbuka yang tidak menahan gaya aksial, kontribusi tekanan aksial pada dinding dapat berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Tabung memiliki p=2 MPa, r=80 mm, t=2 mm dan ujung tertutup. Tegangan hoop yang benar 80 MPa; nilai longitudinal 40 MPa. Menggunakan rumus longitudinal tanpa faktor dua menghasilkan 80 MPa dan menggandakan kontribusi aksial. Latihan: berapa σh bila r=60 mm dan t=3 mm pada tekanan 1,5 MPa? (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Kekakuan sambungan, korosi setempat, ovalisasi, serta tekanan transien tidak tercakup oleh perhitungan membran sederhana.</p>
<h4>Keterkaitan</h4><p>Catatan inspeksi bengkel perlu menyertakan dimensi aktual, status ujung, dan satuan agar hitungan dapat ditelusuri.</p>
<p><strong>Sumber:</strong> Rujukan: Engineering LibreTexts, Thin-Walled Pressure Vessels; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Gabungan Tekanan Dalam dan Torsi pada Tabung Dinding Tipis: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun keputusan desain yang dapat diaudit tanpa mencampur analisis tegangan dengan teori kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan nilai tegangan hasil kombinasi pada orientasi yang relevan.</li><li>Bandingkan hasil dengan batas tegangan izin yang ditetapkan spesifikasi.</li><li>Dokumentasikan ketidakpastian dimensi dan kondisi operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah rekomendasi menerima, mengubah, atau menunda rancangan berdasarkan hasil analisis dan kriteria proyek yang dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keadaan bidang dengan tegangan normal σx, σy dan geser τxy, tegangan geser maksimum dalam bidang adalah R=√[((σx−σy)/2)²+τxy²]. Nilai itu merupakan besaran analisis, bukan kriteria penerimaan universal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tabung lain, hasil perhitungan memberi σh=72 MPa, σl=36 MPa, dan τ=18 MPa. R=√(18²+18²)=25,46 MPa; tegangan utama terbesar 79,46 MPa. Jika spesifikasi proyek membatasi tegangan utama tarik pada 90 MPa, hasil ini memenuhi batas tersebut.</p>
<h4>Batas Cakupan</h4><p>Batas izin harus berasal dari spesifikasi, kode desain yang berlaku, atau persetujuan penanggung jawab; bab ini tidak menetapkan faktor keselamatan.</p>
<h4>Keterkaitan</h4><p>Setelah keputusan dicatat, lampirkan lembar hitung dan data masukan untuk penelaahan desain independen.</p>
<p><strong>Sumber:</strong> Rujukan: Hibbeler, Mechanics of Materials; dokumen spesifikasi proyek yang berlaku.</p>
</details>
<details><summary><h3>D. Gabungan Tekanan Dalam dan Torsi pada Tabung Dinding Tipis: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan simbol dan satuan agar pertukaran data antara perancang, pemeriksa, dan bengkel tidak menimbulkan ambiguitas.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan simbol berbeda untuk tegangan normal dan tegangan geser.</li><li>Nyatakan radius yang dipakai, terutama pada model dinding tipis.</li><li>Tulis satuan pada setiap masukan dan hasil akhir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi adalah sistem lambang yang menetapkan arti setiap besaran; konsistensi notasi mencegah kekeliruan antara momen puntir dan tegangan geser.</p>
<h4>Rumus &amp; prosedur</h4><p>p menyatakan tekanan dalam (Pa atau MPa), r radius garis tengah (m atau mm), t tebal dinding, T torsi (N·m atau N·mm), σh tegangan hoop, σl tegangan longitudinal, dan τ tegangan geser.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p=0,8 MPa, r=50 mm, t=2 mm, hasil σh=20 MPa karena 0,8 N/mm²×50 mm/2 mm. Penulisan T=500 N·m harus diubah menjadi 500.000 N·mm bila dimensi panjang memakai milimeter. Latihan: ubah 0,25 kN·m ke N·mm. (kunci: 250.000 N·mm).</p>
<h4>Batas Cakupan</h4><p>Satuan sudut untuk rotasi puntir tidak diperlukan dalam persamaan tegangan ini; jangan menyamakan rotasi dengan torsi.</p>
<h4>Keterkaitan</h4><p>Gunakan daftar simbol ini pada gambar kerja, lembar perhitungan, dan legenda grafik yang menyertai evaluasi.</p>
<p><strong>Sumber:</strong> Rujukan: konvensi satuan SI dan Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
<details><summary><h3>E. Gabungan Tekanan Dalam dan Torsi pada Tabung Dinding Tipis: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan kerja sesuai bentuk bejana, kondisi ujung, serta jalur beban yang benar-benar ada.</p>
<h4>Poin bahasan</h4><ul><li>Tekanan menghasilkan tegangan membran yang bergantung pada geometri.</li><li>Torsi menimbulkan aliran geser pada penampang tertutup berdinding tipis.</li><li>Transformasi tegangan diperlukan untuk mendapatkan arah utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah hubungan mekanika yang dipakai untuk memperoleh besaran desain dengan asumsi dan kondisi batas yang dinyatakan secara eksplisit.</p>
<h4>Rumus &amp; prosedur</h4><p>Silinder tertutup memiliki σh=pr/t dan σl=pr/(2t); bola tipis memiliki tegangan membran σ=pr/(2t). Untuk sel tertutup dengan ketebalan seragam, τ=T/(2Am t).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk bola tipis bertekanan 3 MPa, radius 120 mm, dan tebal 6 mm, tegangan membran sebesar 30 MPa pada kedua arah tangensial. Rumus longitudinal silinder tidak digunakan untuk bola. Latihan: hitung tegangan membran bola dengan p=2 MPa, r=90 mm, t=3 mm. (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Asumsi mencakup t jauh lebih kecil daripada radius, tegangan merata sepanjang dinding, elastisitas linear, serta ketiadaan konsentrasi lokal.</p>
<h4>Keterkaitan</h4><p>Pemilihan model geometri mendahului penggabungan komponen tekanan dan puntiran dalam satu keadaan tegangan.</p>
<p><strong>Sumber:</strong> Rujukan: Beer dan Johnston, Mechanics of Materials; Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
<details><summary><h3>F. Gabungan Tekanan Dalam dan Torsi pada Tabung Dinding Tipis: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan hitung yang dapat diikuti dan diperiksa ulang untuk memperoleh keadaan tegangan gabungan.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan geometri, tekanan, torsi, dan kondisi penutup ujung.</li><li>Hitung komponen normal dan geser secara terpisah sebelum transformasi.</li><li>Laporkan arah serta besar hasil utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah urutan operasi yang menjaga keterlacakan dari data masukan hingga besaran akhir, termasuk konversi dan pemeriksaan hasil.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tabung silinder tertutup, tetapkan σx=pr/t dan σy=pr/(2t); hitung τ=T/(2πr²t) bagi dinding seragam. Sudut orientasi tegangan utama dapat diperoleh dari tan(2θp)=2τ/(σx−σy), dengan kuadran ditentukan melalui fungsi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil p=1,2 MPa, r=75 mm, t=3 mm, T=1,272 kN·m. Didapat σx=30 MPa, σy=15 MPa, τ≈12 MPa, C=22,5 MPa, R≈16,77 MPa; maka σ1≈39,27 MPa dan σ2≈5,73 MPa. Latihan: berapa C untuk σx=40 MPa dan σy=20 MPa? (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Tanda τ bergantung pada konvensi sumbu dan arah torsi; konsistenkan tanda saat menghitung sudut, walaupun besar tegangan utama tetap dapat diperiksa.</p>
<h4>Keterkaitan</h4><p>Urutan ini menghasilkan nilai yang kemudian dapat dibandingkan dengan batas proyek atau divisualisasikan pada lingkaran Mohr.</p>
<p><strong>Sumber:</strong> Rujukan: Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>G. Gabungan Tekanan Dalam dan Torsi pada Tabung Dinding Tipis: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan tabel dan grafik rujukan secara cermat tanpa menganggap kurva umum sebagai persetujuan desain.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan tabel merujuk pada geometri, kondisi ujung, dan satuan yang sama.</li><li>Baca skala grafik beserta legenda, rentang, serta konvensi tanda.</li><li>Verifikasi nilai interpolasi dengan hitungan persamaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel atau grafik standar menyajikan data atau hubungan terpilih untuk kasus tertentu; validitasnya dibatasi oleh definisi parameter dan asumsi penyusunnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika tabel memberi faktor tanpa dimensi K untuk konfigurasi yang cocok, tegangan terkait dapat dinyatakan σ=Kp setelah satuan dan definisi K dipastikan.</p>
<h4>Contoh &amp; latihan</h4><p>Grafik Mohr dengan pusat 20 MPa dan radius 12 MPa menunjukkan tegangan utama 32 MPa dan 8 MPa; titik potong sumbu geser berada pada ±12 MPa. Pembacaan ini dapat dibandingkan dengan hitungan analitik. Latihan: jika C=15 MPa dan R=7 MPa, berapa tegangan utama terbesar? (kunci: 22 MPa).</p>
<h4>Batas Cakupan</h4><p>Jangan mengekstrapolasi di luar rentang grafik atau memakai tabel untuk sambungan dan bentuk yang tidak dicakup.</p>
<h4>Keterkaitan</h4><p>Catat nomor halaman, edisi, kurva, serta metode interpolasi agar pembaca lain dapat mereproduksi pembacaan.</p>
<p><strong>Sumber:</strong> Rujukan: grafik lingkaran Mohr pada Hibbeler, Mechanics of Materials; Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
</details>
<details><summary><h2>Bab 12: Kesalahan Tanda Tegangan Geser pada Lingkaran Mohr yang Lazim Terjadi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri kekeliruan tanda geser dari pemilihan konvensi hingga pemeriksaan hasil pada diagram dan batas desain. Setiap contoh memakai konvensi yang dinyatakan secara eksplisit agar tanda, sudut, dan nilai.</p>
<details><summary><h3>A. Kesalahan Tanda Tegangan Geser pada Lingkaran Mohr yang Lazim Terjadi: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan tanda komponen geser dari besar fisiknya sebelum titik keadaan tegangan ditempatkan pada lingkaran Mohr.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan sumbu x dan y untuk arah normal bidang, serta τxy untuk geser pada bidang normal x yang mengarah ke y.</li><li>Dengan konvensi elemen positif, geser pada sisi +x menuju +y dan pada sisi +y menuju +x bernilai positif.</li><li>Tanda τ mengubah letak titik pada diagram, tetapi bukan satuan ataupun besar tegangan geser.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser bertanda adalah komponen τxy yang nilainya positif atau negatif menurut konvensi sumbu dan orientasi bidang yang dipilih; satuannya sama dengan tegangan normal.</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2; R=√[((σx−σy)/2)²+τxy²]; σ1,2=C±R. Dalam rumus, τxy harus memakai tanda sesuai konvensi, walaupun kuadratnya menentukan jari-jari.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=80 MPa, σy=20 MPa, dan τxy=−30 MPa, C=50 MPa serta R=√(30²+30²)=42,4 MPa. Maka σ1=92,4 MPa dan σ2=7,6 MPa. Titik awal dapat ditulis (80,−30) MPa; titik pasangannya (20,+30) MPa. Latihan: jika pasangan tegangan sama tetapi τxy=+30 MPa, berapa σ1? (kunci: 92,4 MPa).</p>
<h4>Batas Cakupan</h4><p>Tanda tidak boleh ditetapkan hanya dari arah panah yang tampak; pastikan sisi elemen dan sumbu acuannya diketahui.</p>
<h4>Keterkaitan</h4><p>Penetapan notasi yang mantap menjadi dasar penggunaan persamaan transformasi pada Subbab B.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Kesalahan Tanda Tegangan Geser pada Lingkaran Mohr yang Lazim Terjadi: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai persamaan transformasi dengan konvensi geser yang konsisten, termasuk saat sudut bidang dan sudut diagram memiliki arah berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Sudut θ diukur dari bidang acuan menuju bidang yang ditinjau; arah positif mesti dinyatakan.</li><li>Persamaan transformasi memakai 2θ, sehingga arah putaran pada lingkaran Mohr tidak boleh disamakan begitu.</li><li>Untuk tegangan bidang, tegangan normal keluar bidang bernilai nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transformasi tegangan adalah penghitungan komponen normal dan geser pada orientasi bidang baru dari komponen pada sumbu acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>σθ=C+[(σx−σy)/2]cos2θ+τxy sin2θ; τθ=−[(σx−σy)/2]sin2θ+τxy cos2θ. Sudut utama memenuhi tan2θp=2τxy/(σx−σy), dengan kuadran diperiksa dari komponen asal.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σx=60 MPa, σy=0, τxy=40 MPa. C=30 MPa dan R=√(30²+40²)=50 MPa, sehingga σ1=80 MPa dan σ2=−20 MPa. Untuk θ=45°, persamaan memberi σθ=70 MPa dan τθ=−10 MPa; tanda negatif menunjukkan arah geser menurut konvensi yang dipilih, bukan kesalahan aritmetika. Latihan: hitung σθ pada θ=0° untuk data ini (kunci: 60 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus mengandaikan keadaan tegangan pada titik yang sama dan konvensi sumbu ortogonal. Jangan mencampurkan tanda dari diagram yang memakai arah.</p>
<h4>Keterkaitan</h4><p>Persamaan ini menjadi landasan urutan hitung praktis, termasuk pemeriksaan arah sudut dalam Subbab C.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Kesalahan Tanda Tegangan Geser pada Lingkaran Mohr yang Lazim Terjadi: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan urutan kerja yang mengurangi salah salin tanda dan membantu pemeriksaan mandiri hasil tegangan utama.</p>
<h4>Poin bahasan</h4><ul><li>Catat komponen pada elemen kecil beserta panah dan sumbu sebelum menghitung.</li><li>Hitung pusat dan jari-jari secara terpisah; gunakan τxy bertanda pada pencatatan, lalu kuadratkan dalam R.</li><li>Uji hasil dengan jumlah tegangan utama yang harus sama dengan σx+σy.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah urutan pencatatan, substitusi, evaluasi, dan pemeriksaan yang mempertahankan konsistensi antara elemen fisik dan diagram.</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2; R=√{[(σx−σy)/2]²+τxy²}; σ1=C+R; σ2=C−R; τmaks dalam bidang=R.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan σx=100 MPa, σy=40 MPa, τxy=+30 MPa. Langkah pertama: C=(100+40)/2=70 MPa. Berikutnya, R=√(30²+30²)=42,4 MPa, sehingga σ1=112,4 MPa dan σ2=27,6 MPa. Pemeriksaan jumlah memberi 140 MPa, sama dengan 100+40 MPa. Karena R merupakan jarak radial, tandanya tidak menjadi negatif.</p>
<h4>Batas Cakupan</h4><p>Pembulatan dilakukan setelah nilai antara dihitung, bukan pada komponen awal. Tegangan geser maksimum yang disebut di sini adalah nilai dalam bidang,.</p>
<h4>Keterkaitan</h4><p>Urutan numerik ini dapat diterjemahkan menjadi pembacaan grafis pada Subbab D tanpa mengubah konvensi tanda.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Engineering LibreTexts, Stress Transformation.</p>
</details>
<details><summary><h3>D. Kesalahan Tanda Tegangan Geser pada Lingkaran Mohr yang Lazim Terjadi: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca posisi titik dan hasil transformasi pada lingkaran Mohr tanpa tertukar antara tanda ordinat dan arah geser fisik.</p>
<h4>Poin bahasan</h4><ul><li>Plot pasangan titik (σx,τxy) dan (σy,−τxy) pada skala yang sama.</li><li>Pusat berada pada sumbu tegangan normal; jari-jari menghubungkan pusat ke salah satu titik keadaan.</li><li>Tabel sudut atau grafik standar harus menyebut konvensi ordinat geser dan satuan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembacaan grafik adalah penaksiran koordinat atau sudut dari diagram berskala, yang kemudian diverifikasi menggunakan persamaan analitis.</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2; R=√[((σx−σy)/2)²+τxy²]. Perpotongan lingkaran dengan sumbu σ memberi σ1 dan σ2; ordinat ekstrem bernilai ±R.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=90 MPa, σy=30 MPa, dan τxy=−40 MPa, pusat grafik C=60 MPa. Jari-jarinya √(30²+40²)=50 MPa, sehingga potong sumbu normal berada di 10 dan 110 MPa, sedangkan puncak ordinat berjarak 50 MPa dari pusat. Titik pada sisi x diplot pada ordinat −40 MPa menurut konvensi yang dinyatakan.</p>
<h4>Batas Cakupan</h4><p>Grafik berskala kasar dapat menggeser hasil beberapa MPa; gunakan nilai grafik sebagai pemeriksaan, bukan pengganti hitungan presisi.</p>
<h4>Keterkaitan</h4><p>Hasil pembacaan ekstrem tegangan dapat dibandingkan dengan batas yang ditetapkan untuk komponen pada Subbab E.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details><summary><h3>E. Kesalahan Tanda Tegangan Geser pada Lingkaran Mohr yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai hasil transformasi terhadap batas tegangan yang telah ditentukan tanpa mencampur pemeriksaan tersebut dengan teori kegagalan material.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan batas tegangan izin atau batas desain yang diberikan spesifikasi, bukan angka yang diasumsikan.</li><li>Bandingkan besaran tegangan yang relevan pada orientasi kritis dengan batas yang sama satuannya.</li><li>Nyatakan apakah faktor keamanan yang dihitung memenuhi nilai minimum yang disyaratkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan berbasis batas yang ditetapkan adalah rasio antara batas tegangan acuan dan tegangan kerja pembanding; maknanya bergantung pada definisi batas dalam spesifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan batas σb yang ditentukan dan tegangan pembanding σkerja, n=σb/|σkerja|. Untuk pemeriksaan izin langsung, syaratnya |σkerja|≤σizin; jangan menyamakan σb dengan σizin tanpa dasar rancangan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan hasil suatu keadaan tegangan memberi σ1=80 MPa dan spesifikasi menetapkan batas acuan 120 MPa serta nminimum=1,5. Rasio n=120/80=1,50, tepat memenuhi ambang yang dinyatakan. Tanda geser yang menghasilkan posisi cermin pada lingkaran tidak mengubah rasio ini jika nilai utama tetap sama.</p>
<h4>Batas Cakupan</h4><p>Contoh ini bukan penetapan kelayakan material atau teori kegagalan. Batas, definisi tegangan pembanding, kombinasi beban, dan nilai minimum harus.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan batas hanya sah setelah tanda dan orientasi tegangan divalidasi; hasilnya tidak menggantikan analisis desain yang berada di luar cakupan.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
</details>
<details><summary><h2>Bab 13: Hubungan Tegangan Utama dengan Kriteria Kegagalan Buku 38</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan hasil transformasi tegangan dengan prosedur pemilihan dan pemeriksaan komponen yang dirujuk dalam Buku 38. Pembahasan dibatasi pada pembacaan data, perhitungan tegangan, dan pemeriksaan praktis;</p>
<details><summary><h3>A. Hubungan Tegangan Utama dengan Kriteria Kegagalan Buku 38: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pembaca memakai tegangan utama sebagai masukan saat membaca tabel atau grafik kriteria yang dirujuk Buku 38, tanpa menurunkan teori kriterianya.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan tabel berlaku untuk bahan, kondisi pembebanan, dan satuan yang sedang digunakan.</li><li>Catat definisi simbol serta apakah data menyatakan tegangan tarik, tekan, atau batas lain.</li><li>Bandingkan besaran dengan kondisi yang sama, bukan sekadar angka yang tampak paling dekat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan utama adalah tegangan normal pada bidang yang tidak mengalami tegangan geser; pada tegangan bidang, nilainya diperoleh dari pusat dan jari-jari lingkaran Mohr.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keadaan bidang, C=(σx+σy)/2, R=√[((σx−σy)/2)²+τxy²], dan σ1,2=C±R. Besaran ini dapat menjadi koordinat masukan pada grafik rujukan.</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui σx=80 MPa, σy=20 MPa, dan τxy=30 MPa. C=50 MPa, R=√(30²+30²)=42,4 MPa, sehingga σ1=92,4 MPa dan σ2=7,6 MPa. Cocokkan pasangan tersebut dengan sumbu grafik yang dinyatakan sumber. Latihan: jika C=40 MPa dan R=10 MPa, tentukan σ1 dan σ2 (kunci: 50 MPa dan 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Grafik dari edisi atau standar berbeda mungkin memakai konvensi tanda maupun besaran pembanding yang berlainan;</p>
<h4>Keterkaitan</h4><p>Subbab ini menyiapkan pembacaan data untuk pemeriksaan batas aman pada subbab B, bukan menggantikan kriteria desain Buku 38.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials; dokumentasi grafik atau tabel yang secara khusus dirujuk Buku.</p>
</details>
<details><summary><h3>B. Hubungan Tegangan Utama dengan Kriteria Kegagalan Buku 38: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menata pemeriksaan margin desain dengan membandingkan tegangan hasil transformasi terhadap batas yang ditetapkan dalam sumber desain Buku 38.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan batas izin sesuai bahan, temperatur, kondisi layanan, dan metode desain yang dinyatakan.</li><li>Jangan mencampur tegangan nominal dengan nilai yang sudah memuat faktor atau koreksi tertentu.</li><li>Simpan jejak nilai masukan agar pemeriksaan dapat diulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan dalam konteks pemeriksaan ini adalah rasio kapasitas batas rujukan terhadap tuntutan tegangan yang dibandingkan, dengan definisi tepat mengikuti metode Buku 38.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika metode rujukan menetapkan tegangan batas σb dan tegangan pembanding σd, rasio pemeriksaan dapat ditulis n=σb/σd. Penetapan σd dan kelayakan rumus rasio harus mengikuti definisi desain yang dipakai.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan sumber desain memberi σb=240 MPa, sedangkan hasil hitung tegangan pembanding adalah 80 MPa. Rasio n=240/80=3,0. Angka itu hanya menunjukkan rasio untuk masukan tersebut, bukan keputusan universal; syarat penerimaan tetap merujuk aturan proyek. Latihan: σb=180 MPa dan σd=60 MPa, berapa rasionya (kunci: 3,0).</p>
<h4>Batas Cakupan</h4><p>Nilai faktor keamanan tidak boleh dipilih hanya dari kebiasaan bengkel. Ketidakpastian beban, mutu bahan, sambungan, dan ketentuan kode berada di.</p>
<h4>Keterkaitan</h4><p>Nilai σd dapat berupa tegangan utama atau besaran lain yang diwajibkan metode Buku 38; pemilihan besaran harus dilakukan sebelum pembagian.</p>
<p><strong>Sumber:</strong> Buku 38, spesifikasi desain proyek, dan rujukan bahan yang disebut di dalamnya; Hibbeler, Mechanics of Materials, untuk transformasi.</p>
</details>
<details><summary><h3>C. Hubungan Tegangan Utama dengan Kriteria Kegagalan Buku 38: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membantu pembaca menyusun daftar pemeriksaan mode kerusakan yang relevan sebelum menilai komponen dengan prosedur Buku 38.</p>
<h4>Poin bahasan</h4><ul><li>Pisahkan indikasi tegangan normal dominan dari keadaan geser yang berarti.</li><li>Periksa pula lokasi perubahan geometri, sambungan, dan daerah pembebanan setempat.</li><li>Gunakan istilah mode gagal sesuai dokumen desain, bukan dugaan dari satu angka.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah bentuk kehilangan fungsi atau kerusakan yang ditetapkan sebagai sasaran pencegahan dalam desain; identifikasinya perlu mempertimbangkan komponen dan kondisi operasinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keadaan tegangan tiga dimensi, tegangan geser maksimum dapat ditulis τmaks=(σmaks−σmin)/2, dengan σmaks dan σmin masing-masing tegangan utama terbesar dan terkecil secara aljabar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada keadaan utama σ1=100 MPa, σ2=20 MPa, dan σ3=−40 MPa, diperoleh τmaks=[100−(−40)]/2=70 MPa. Nilai ini membantu mengidentifikasi besarnya geser maksimum, tetapi tidak sendirinya menetapkan mode gagal. Latihan: σmaks=75 MPa dan σmin=−25 MPa, tentukan τmaks (kunci: 50 MPa).</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan kriteria luluh, patah, tekuk, atau umur lelah. Penentuan penerimaan dan pencegahan harus mengikuti Buku 38 serta ketentuan.</p>
<h4>Keterkaitan</h4><p>Daftar mode yang disepakati menjadi dasar memilih besaran pemeriksaan dari tabel atau panduan desain, lalu dicatat bersama hasil hitung.</p>
<p><strong>Sumber:</strong> Buku 38 untuk definisi mode desain; Gere dan Goodno, Mechanics of Materials, untuk keadaan tegangan dan tegangan geser maksimum.</p>
</details>
<details><summary><h3>D. Hubungan Tegangan Utama dengan Kriteria Kegagalan Buku 38: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan hasil tegangan kombinasi ketika menyaring ukuran komponen katalog, sambil menjaga kesesuaian antara asumsi perhitungan dan data pabrikan.</p>
<h4>Poin bahasan</h4><ul><li>Periksa dimensi, kelas bahan, tekanan atau beban terukur, serta batas penggunaan produk.</li><li>Pastikan satuan katalog sejalan dengan satuan hitungan dan kondisi operasi.</li><li>Catat nomor produk dan revisi katalog sebagai bagian dari jejak pemilihan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rating katalog adalah batas atau kapasitas yang dinyatakan pabrikan untuk produk pada kondisi tertentu; angka tersebut bukan otomatis tegangan izin untuk setiap susunan pemasangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk silinder berdinding tipis, tegangan hoop σh=pr/t dan tegangan longitudinal σl=pr/(2t), dengan p tekanan, r jari-jari, dan t tebal dinding.</p>
<h4>Contoh &amp; latihan</h4><p>Bejana silinder memiliki p=2 MPa, r=150 mm, t=5 mm. Maka σh=2×150/5=60 MPa dan σl=2×150/(2×5)=30 MPa. Bandingkan dengan batas katalog yang sesuai konfigurasi produk. Latihan: p=1,2 MPa, r=100 mm, t=4 mm, hitung σh (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus dinding tipis mengandaikan ketebalan kecil dibanding jari-jari. Katalog harus menyatakan cakupan tekanan, temperatur, fluida, sambungan, dan.</p>
<h4>Keterkaitan</h4><p>Jika data katalog tidak menyatakan tegangan utama atau kondisi pembebanan gabungan, jangan menyimpulkan kesetaraan tanpa pemeriksaan teknik tambahan.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; katalog resmi pabrikan; Buku 38 untuk aturan pemilihan komponen.</p>
</details>
<details><summary><h3>E. Hubungan Tegangan Utama dengan Kriteria Kegagalan Buku 38: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun langkah verifikasi independen agar hasil transformasi tegangan yang akan dipakai dalam rujukan Buku 38 tidak bergantung pada satu jalur hitung.</p>
<h4>Poin bahasan</h4><ul><li>Periksa kembali tanda tegangan normal dan arah tegangan geser pada sketsa elemen.</li><li>Uji hasil dengan persamaan invariansi atau kondisi khusus yang mudah dikenali.</li><li>Bandingkan pembulatan akhir, bukan hanya angka antara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah penghitungan ulang melalui relasi atau pendekatan berbeda untuk menemukan kesalahan tanda, substitusi, maupun satuan sebelum hasil digunakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada tegangan bidang, σ1+σ2=σx+σy dan σ1σ2=σxσy−τxy². Kedua relasi ini dapat digunakan untuk memeriksa nilai utama dari lingkaran Mohr.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σx=60 MPa, σy=20 MPa, τxy=20 MPa. C=40 MPa dan R=√(20²+20²)=28,3 MPa, sehingga σ1=68,3 MPa dan σ2=11,7 MPa. Jumlahnya 80 MPa, sama dengan σx+σy. Latihan: σx=30 MPa, σy=10 MPa, τxy=0, tentukan jumlah tegangan utama (kunci: 40 MPa).</p>
<h4>Batas Cakupan</h4><p>Kesamaan numerik bukan bukti bahwa model beban, geometri, atau kondisi batas telah dipilih benar; yang diuji hanya konsistensi aljabar hitungan.</p>
<h4>Keterkaitan</h4><p>Setelah lolos pemeriksaan silang, catat asumsi dan nilai utama sebelum memasukkannya ke prosedur desain yang dirujuk Buku 38.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Hibbeler, Mechanics of Materials; catatan perhitungan teknik yang dapat ditelusuri.</p>
</details>
<details><summary><h3>F. Hubungan Tegangan Utama dengan Kriteria Kegagalan Buku 38: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kekeliruan saat hasil hitung dipindahkan menjadi keputusan kerja, terutama pada pembacaan satuan, orientasi komponen, dan data material.</p>
<h4>Poin bahasan</h4><ul><li>Jangan memakai tekanan ukur tanpa memastikan apakah sumber meminta tekanan relatif atau absolut.</li><li>Hindari memasukkan diameter pada rumus yang mensyaratkan jari-jari.</li><li>Jangan menganggap tegangan terbesar selalu cukup mewakili seluruh kondisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan antara asumsi hitungan dan keadaan komponen aktual, misalnya karena salah ukuran, salah orientasi, atau data operasi yang tidak cocok.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bejana bola berdinding tipis, tegangan membran σ=p r/(2t). Rumus ini berbeda dari tegangan hoop silinder, sehingga bentuk bejana harus dikenali sebelum menghitung.</p>
<h4>Contoh &amp; latihan</h4><p>Bejana bola memiliki p=1,5 MPa, r=200 mm, dan t=5 mm. Tegangan membrannya σ=1,5×200/(2×5)=30 MPa. Memasukkan rumus hoop silinder akan memberi 60 MPa dan menghasilkan kekeliruan faktor dua. Latihan: p=2 MPa, r=120 mm, t=4 mm, hitung σ bola (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan dinding tipis tidak berlaku otomatis untuk dinding tebal, sambungan khusus, atau beban lokal.</p>
<h4>Keterkaitan</h4><p>Tandai setiap penyimpangan lapangan dan kembalikan ke perhitungan sebelum menetapkan kesesuaian terhadap prosedur Buku 38.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; Gere dan Goodno, Mechanics of Materials;</p>
</details>
</details>
<details><summary><h2>Bab 14: Studi Penutup: Elemen Dinding Pipa Bertekanan dengan Beban Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pemeriksaan elemen dinding pipa yang menerima tekanan internal dan beban aksial, dari pemilihan komponen hingga keputusan desain.</p>
<details><summary><h3>A. Studi Penutup: Elemen Dinding Pipa Bertekanan dengan Beban Aksial: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memandu pemilihan pipa dan sambungan berdasarkan ukuran, bahan, serta data tekanan katalog, lalu menghubungkannya dengan tegangan kombinasi pada dinding.</p>
<h4>Poin bahasan</h4><ul><li>Periksa diameter, tebal nominal, toleransi manufaktur, jenis bahan, dan rentang tekanan katalog.</li><li>Pastikan tekanan desain, suhu, kompatibilitas fluida, serta spesifikasi sambungan sesuai kebutuhan sistem.</li><li>Gunakan ukuran aktual dalam hitungan; jangan menyamakan tebal nominal dengan tebal minimum tersedia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan hoop adalah tegangan keliling akibat tekanan internal, sedangkan tegangan longitudinal muncul pada silinder tertutup. Beban aksial eksternal menambah atau mengurangi komponen longitudinal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk silinder tipis, σh=pr/t dan σl=pr/(2t). Beban aksial F memberi tambahan σF=F/(2πrt), sehingga σx=σl+σF; tanda tarik positif.</p>
<h4>Contoh &amp; latihan</h4><p>Katalog menyediakan pipa dengan r=40 mm dan t=4 mm. Pada p=3 MPa, σh=3×40/4=30 MPa dan σl=15 MPa. Gaya tarik 5 kN menambah 5000/(2π×40×4)=4,97 MPa; tegangan aksial menjadi 19,97 MPa. Latihan: jika tekanan naik menjadi 3,2 MPa, berapa σh? (kunci: 32 MPa).</p>
<h4>Batas Cakupan</h4><p>Pendekatan mengandaikan dinding tipis, tekanan seragam, dan perilaku elastis. Data katalog bukan pengganti evaluasi korosi, sambungan, temperatur,.</p>
<h4>Keterkaitan</h4><p>Hasil pemilihan memasok geometri dan bahan untuk pemeriksaan silang hitungan tangan pada subbab B.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Engineering LibreTexts, Thin-Walled Pressure Vessels; katalog pabrikan pipa yang dipilih.</p>
</details>
<details><summary><h3>B. Studi Penutup: Elemen Dinding Pipa Bertekanan dengan Beban Aksial: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan cara membandingkan keluaran kalkulasi dengan persamaan analitis sederhana, termasuk pemeriksaan kewajaran tegangan utama.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan sumbu keliling dan aksial sebelum memasukkan komponen tegangan.</li><li>Bandingkan satuan tekanan, panjang, dan gaya agar hasil tidak berbeda akibat konversi.</li><li>Uji hasil dengan kasus batas, misalnya gaya aksial nol atau tegangan geser nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lingkaran Mohr merepresentasikan perubahan komponen tegangan pada bidang yang diputar. Pusatnya merupakan rerata dua tegangan normal, sementara jari-jarinya menunjukkan amplitudo transformasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σx, σy, dan τxy, pusat C=(σx+σy)/2, R=√[((σx−σy)/2)²+τxy²], serta σ1,2=C±R; τmaks bidang=R.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σx=24 MPa, σy=8 MPa, τxy=6 MPa. C=16 MPa dan R=√(8²+6²)=10 MPa; jadi σ1=26 MPa, σ2=6 MPa, τmaks=10 MPa. Latihan: untuk σx=18 MPa, σy=6 MPa, τxy=0, tentukan σ1. (kunci: 18 MPa).</p>
<h4>Batas Cakupan</h4><p>Perbandingan sah hanya jika kedua metode memakai komponen, tanda, dan keadaan tegangan yang sama. Hasil tegangan bidang tidak otomatis menggambarkan.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini membantu menemukan kekeliruan sebelum menafsirkan masalah bengkel pada subbab C.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Studi Penutup: Elemen Dinding Pipa Bertekanan dengan Beban Aksial: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kekeliruan pengukuran dan pembebanan yang dapat mengubah hasil analisis tegangan pipa.</p>
<h4>Poin bahasan</h4><ul><li>Salah memasukkan diameter dalam sebagai jari-jari atau memakai diameter luar tanpa penyesuaian.</li><li>Mengabaikan eksentrisitas gaya tarik yang menimbulkan lentur tambahan.</li><li>Menganggap tekanan ukur dan tekanan absolut dapat dipertukarkan tanpa konteks.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser τxy bekerja sejajar bidang tinjau dan dapat muncul akibat pembebanan tidak simetris atau transfer gaya. Pada model ideal tekanan silinder, komponen geser bidang sering dianggap nol,.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika komponen tersedia, hitung σ1,2=C±R dengan C=(σx+σy)/2 dan R=√[((σx−σy)/2)²+τxy²]. Untuk beban eksentris, momen tambahan M=Fe perlu dievaluasi terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa memiliki σx=30 MPa, σy=10 MPa, dan τxy=5 MPa. C=20 MPa, R=√(10²+5²)=11,18 MPa, sehingga σ1=31,18 MPa. Latihan: bila τxy diabaikan, berapa σ1? (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan ini tidak menilai cacat las, konsentrasi tegangan lokal, kelelahan, atau kerusakan akibat korosi.</p>
<h4>Keterkaitan</h4><p>Kesalahan identifikasi geometri yang ditemukan di lapangan harus dikoreksi sebelum keputusan desain akhir pada subbab D.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
<details><summary><h3>D. Studi Penutup: Elemen Dinding Pipa Bertekanan dengan Beban Aksial: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan keputusan teknis berdasarkan tekanan, gaya aksial, tegangan kombinasi, dan batas informasi yang tersedia.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan komponen terpilih beserta bahan, ukuran, dan tebal efektif yang dipakai.</li><li>Tampilkan tegangan hoop serta longitudinal secara terpisah sebelum menggabungkannya.</li><li>Dokumentasikan kondisi yang masih memerlukan pemeriksaan standar atau persetujuan pihak berwenang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan utama adalah tegangan normal pada orientasi bidang ketika tegangan geser transformasi bernilai nol. Nilainya digunakan untuk menggambarkan keadaan tegangan lokal, bukan sebagai kriteria.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan σx=σl+σF, σy=σh, dan τxy yang diketahui, gunakan C=(σx+σy)/2 serta R=√[((σx−σy)/2)²+τxy²]; σ1,2=C±R.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=22 MPa, σy=36 MPa, τxy=0, diperoleh C=29 MPa dan R=7 MPa; tegangan utama ialah 36 dan 22 MPa. Latihan: berapa τmaks bidang? (kunci: 7 MPa).</p>
<h4>Batas Cakupan</h4><p>Keputusan akhir tidak dapat ditetapkan dari tegangan elastis saja apabila kode, temperatur, siklus tekanan, sambungan, dan faktor korosi belum.</p>
<h4>Keterkaitan</h4><p>Notasi seragam yang diperkenalkan pada subbab E membuat alasan keputusan dapat ditelusuri dan ditinjau ulang.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials; spesifikasi kode perpipaan yang berlaku.</p>
</details>
<details><summary><h3>E. Studi Penutup: Elemen Dinding Pipa Bertekanan dengan Beban Aksial: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan simbol agar lembar hitung, gambar, dan laporan inspeksi dapat dibaca tanpa ambiguitas.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan σh untuk tegangan keliling dan σl untuk tegangan longitudinal akibat tekanan.</li><li>Bedakan τxy sebagai tegangan geser dari τmaks sebagai nilai maksimum bidang.</li><li>Cantumkan basis tekanan, sistem satuan, dan posisi pengukuran tebal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam bab ini, p adalah tekanan internal dalam MPa, r jari-jari representatif dalam mm, t tebal dinding dalam mm, dan F gaya aksial dalam N. Tegangan dinyatakan dalam MPa, setara dengan N/mm².</p>
<h4>Rumus &amp; prosedur</h4><p>σh=pr/t dan σl=pr/(2t) berlaku bila p dalam N/mm² serta r dan t dalam mm. σF=F/A; untuk dinding tipis, A≈2πrt.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan p=2 N/mm², r=60 mm, t=3 mm, σh=2×60/3=40 N/mm²=40 MPa. Latihan: tentukan σl untuk data yang sama. (kunci: 20 MPa).</p>
<h4>Batas Cakupan</h4><p>Nilai r dapat merujuk radius dalam atau radius rata-rata, bergantung konvensi pendekatan. Pilihan tersebut harus dicatat dan digunakan konsisten.</p>
<h4>Keterkaitan</h4><p>Kesepakatan simbol menyiapkan pembaca menggunakan persamaan kerja pada subbab F tanpa mencampur tanda atau satuan.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
<details><summary><h3>F. Studi Penutup: Elemen Dinding Pipa Bertekanan dengan Beban Aksial: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan persamaan yang dipakai untuk mengestimasi tegangan dinding pipa dan menentukan ruang lingkup keberlakuannya.</p>
<h4>Poin bahasan</h4><ul><li>Model silinder tertutup memberi tegangan keliling dua kali tegangan longitudinal akibat tekanan saja.</li><li>Gaya aksial ditambahkan secara aljabar pada komponen searah sumbu pipa.</li><li>Untuk tegangan bidang, transformasi dapat dilakukan setelah seluruh komponen disusun.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dinding tipis berarti tebal relatif kecil terhadap jari-jari, sehingga variasi tegangan melalui ketebalan diabaikan untuk estimasi membran. Regangan bidang berbeda dari tegangan bidang;</p>
<h4>Rumus &amp; prosedur</h4><p>σh=pr/t; σl=pr/(2t); σF=F/(2πrt); σaksial=σl±σF. Untuk tegangan bidang, σ1,2=C±R dengan C=(σx+σy)/2 dan R=√[((σx−σy)/2)²+τxy²].</p>
<h4>Contoh &amp; latihan</h4><p>Pada bola tipis dengan p=1,5 MPa, r=80 mm, t=3 mm, tegangan membran p r/(2t)=20 MPa. Latihan: hitung nilai untuk p=2 MPa dengan geometri sama. (kunci: 26,67 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus membran tidak menangkap tegangan lokal pada nosel, penyangga, ujung tertutup, perubahan penampang, atau kondisi tebal.</p>
<h4>Keterkaitan</h4><p>Pembaca menerapkan persamaan tersebut secara berurutan melalui prosedur hitung pada subbab G.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Engineering LibreTexts, Thin-Walled Pressure Vessels; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details><summary><h3>G. Studi Penutup: Elemen Dinding Pipa Bertekanan dengan Beban Aksial: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan kerja yang dapat diulang untuk menghitung keadaan tegangan pada elemen pipa yang menerima tekanan dan gaya memanjang.</p>
<h4>Poin bahasan</h4><ul><li>Catat geometri, tekanan, gaya, serta konvensi tanda sebelum operasi numerik.</li><li>Hitung kontribusi tekanan dan gaya secara terpisah, lalu susun tensor tegangan bidang.</li><li>Periksa kembali satuan serta kewajaran hasil relatif terhadap komponen penyusunnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan bidang adalah kondisi ketika regangan normal pada arah tertentu dianggap nol, bukan berarti tegangan normal pada arah itu lenyap.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan: σh=pr/t; σl=pr/(2t); σF=F/(2πrt); tetapkan σx=σl+σF dan σy=σh; lalu C=(σx+σy)/2, R=√[((σx−σy)/2)²+τxy²), σ1,2=C±R.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=25 MPa, σy=45 MPa, τxy=0, C=35 MPa dan R=10 MPa, sehingga tegangan utama 45 serta 25 MPa. Latihan: berapa nilai geser maksimum bidang? (kunci: 10 MPa).</p>
<h4>Batas Cakupan</h4><p>Langkah ini merupakan estimasi analitis elemen dinding, bukan pengganti pemeriksaan kode atau analisis detail pada daerah sambungan dan.</p>
<h4>Keterkaitan</h4><p>Rangkaian hitung menyatukan pemilihan komponen, pemeriksaan silang, identifikasi kesalahan, dan dokumentasi keputusan dalam bab penutup.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials; Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
</details>
<details><summary><h2>Bab 15: Latihan Menggambar Lingkaran Mohr dari Dua Tegangan Normal dan Satu Geser</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembentukan lingkaran Mohr dari keadaan tegangan bidang yang memuat dua tegangan normal dan satu tegangan geser. Setiap latihan menekankan keputusan pembacaan, konsistensi tanda, atau pemeriksaan hasil,.</p>
<details><summary><h3>A. Latihan Menggambar Lingkaran Mohr dari Dua Tegangan Normal dan Satu Geser: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan hasil akhir latihan secara konsisten dengan orientasi bidang dan konvensi tanda yang dipilih.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan tegangan normal tarik sebagai positif dan tekan sebagai negatif.</li><li>Plot pasangan bidang saling tegak lurus sebagai dua titik berdiameter.</li><li>Periksa hasil melalui pusat, jari-jari, serta posisi tegangan utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan akhir adalah ringkasan nilai tegangan utama, geser maksimum dalam bidang, dan orientasi bidangnya menurut konvensi yang dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σx=72 MPa, σy=−18 MPa, dan τxy=24 MPa: C=(72−18)/2=27 MPa; R=√[((72+18)/2)²+24²]=√(45²+24²)=51 MPa. Maka σ1=78 MPa, σ2=−24 MPa, dan τmaks,dalam=51 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Pusat positif menunjukkan rata-rata normal tarik; jari-jari menentukan jarak ke kedua tegangan utama. Latihan: jika σx=40 MPa, σy=10 MPa, τxy=0, berapa σ1 dan σ2? (kunci: 40 MPa dan 10 MPa).</p>
<h4>Batas Cakupan</h4><p>Hasil ini berlaku untuk tegangan bidang dan tidak menyatakan aman atau gagal; penilaian tersebut berada di luar cakupan bab.</p>
<h4>Keterkaitan</h4><p>Nilai yang diputuskan menjadi acuan pemeriksaan angka pada prosedur hitung dan pembacaan grafik di subbab berikutnya.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, pembahasan transformasi tegangan bidang dan lingkaran Mohr.</p>
</details>
<details><summary><h3>B. Latihan Menggambar Lingkaran Mohr dari Dua Tegangan Normal dan Satu Geser: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kekeliruan antara komponen tegangan, koordinat grafik, dan satuan yang dipakai dalam latihan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan σx dan σy untuk normal pada bidang berorientasi sumbu x dan y.</li><li>Tuliskan τxy untuk geser pada bidang x dengan arah sejajar y.</li><li>Pastikan seluruh masukan memakai satuan tegangan yang seragam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada grafik Mohr, koordinat mendatar menyatakan tegangan normal σ, sedangkan koordinat tegak menyatakan tegangan geser τ; keduanya berdimensi tekanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh masukan: σx=−30 MPa, σy=50 MPa, τxy=20 MPa. C=(−30+50)/2=10 MPa dan R=√[((−30−50)/2)²+20²]=√(40²+20²)=44,72 MPa. Karena itu σ1=54,72 MPa dan σ2=−34,72 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Tanda minus pada σx menandai tekan; tanda geser mengikuti konvensi sumbu yang digunakan, bukan label tarik atau tekan. Latihan: ubah 2 kN/cm² menjadi MPa. (kunci: 20 MPa).</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur nilai dalam Pa, kPa, MPa, atau satuan gaya per luas tanpa konversi sebelum menghitung.</p>
<h4>Keterkaitan</h4><p>Notasi yang tertib membantu pembaca memetakan data soal ke titik koordinat tanpa menukar arah normal dan geser.</p>
<p><strong>Sumber:</strong> Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials, notasi tegangan dan satuan.</p>
</details>
<details><summary><h3>C. Latihan Menggambar Lingkaran Mohr dari Dua Tegangan Normal dan Satu Geser: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan lingkaran yang tepat serta menyatakan kondisi yang membuat perhitungan sah digunakan.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan rata-rata menentukan absis pusat lingkaran.</li><li>Selisih normal dan komponen geser bersama-sama menentukan radius.</li><li>Rotasi fisik bidang sebesar θ berkorespondensi dengan perubahan sudut grafik sebesar 2θ.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lingkaran Mohr adalah representasi grafis keadaan tegangan pada berbagai orientasi bidang di satu titik material.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungan kerja: C=(σx+σy)/2; R=√[((σx−σy)/2)²+τxy²]; σ1,2=C±R; τmaks,dalam=R. Untuk σx=σy=36 MPa dan τxy=15 MPa, C=36 MPa, R=15 MPa, sehingga σ1=51 MPa dan σ2=21 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Kesamaan tegangan normal menempatkan pusat tepat pada σ=36 MPa; geser menjadi radius. Latihan: untuk σx=σy=12 MPa dan τxy=5 MPa, tentukan radius. (kunci: 5 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan ini menganggap keadaan tegangan bidang pada titik, material kontinu, dan komponen dinyatakan dalam sistem sumbu yang sama.</p>
<h4>Keterkaitan</h4><p>Asumsi tersebut perlu diperiksa sebelum memakai prosedur numerik, terutama ketika soal mencampur kondisi bidang dan tiga dimensi.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials, transformasi tegangan dan hubungan sudut Mohr.</p>
</details>
<details><summary><h3>D. Latihan Menggambar Lingkaran Mohr dari Dua Tegangan Normal dan Satu Geser: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun alur hitung yang dapat diaudit dari pencatatan data sampai pengecekan hasil.</p>
<h4>Poin bahasan</h4><ul><li>Tulis data bertanda beserta unitnya sebelum melakukan operasi.</li><li>Hitung pusat terlebih dahulu, lalu tentukan radius dari selisih normal dan geser.</li><li>Gunakan nilai pusat dan radius untuk memperoleh ekstrem tegangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah urutan operasi terkontrol yang mempertahankan tanda, unit, dan keterkaitan setiap besaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Data latihan: σx=80 MPa, σy=20 MPa, τxy=30 MPa. C=(80+20)/2=50 MPa; R=√[((80−20)/2)²+30²]=√(30²+30²)=42,43 MPa. Jadi σ1=92,43 MPa, σ2=7,57 MPa, dan τmaks,dalam=42,43 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Pemeriksaan cepat: σ1+σ2=100 MPa, sama dengan σx+σy. Latihan: untuk σx=60 MPa, σy=20 MPa, τxy=0, hitung C dan R. (kunci: C=40 MPa; R=20 MPa).</p>
<h4>Batas Cakupan</h4><p>Pembulatan dilakukan setelah nilai antara tersedia; pembulatan dini dapat menggeser hasil orientasi atau ekstrem.</p>
<h4>Keterkaitan</h4><p>Urutan ini menghasilkan pusat dan radius yang kemudian dapat dicocokkan dengan kurva atau tabel standar.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, contoh penyelesaian lingkaran Mohr untuk tegangan bidang.</p>
</details>
<details><summary><h3>E. Latihan Menggambar Lingkaran Mohr dari Dua Tegangan Normal dan Satu Geser: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca ekstrem dan orientasi dari representasi grafik dengan verifikasi terhadap nilai hitungan.</p>
<h4>Poin bahasan</h4><ul><li>Tandai kedua keadaan awal sebagai pasangan titik pada keliling lingkaran.</li><li>Ukur pusat dan radius pada skala tegangan yang seragam.</li><li>Baca sudut grafik, kemudian bagi dua untuk memperoleh rotasi bidang fisik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembacaan grafik standar memperkirakan besaran dari skala sumbu; tabel dapat menyajikan nilai transformasi untuk sudut tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Misalkan diagram yang dibuat dari σx=50 MPa, σy=10 MPa, τxy=20 MPa memberi C=30 MPa dan R=28,28 MPa. Ekstremnya σ1=58,28 MPa serta σ2=1,72 MPa; ordinat geser maksimum bernilai ±28,28 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Titik paling kanan dan kiri menunjukkan tegangan utama, sementara puncak atas dan bawah menunjukkan geser ekstrem. Latihan: bila C=25 MPa dan R=12 MPa, tentukan σ1. (kunci: 37 MPa).</p>
<h4>Batas Cakupan</h4><p>Ketelitian pembacaan bergantung pada skala, ketebalan garis, dan resolusi; gunakan perhitungan sebagai pemeriksaan, bukan mengganti data presisi.</p>
<h4>Keterkaitan</h4><p>Grafik memudahkan interpretasi visual, sedangkan tabel sudut mendukung pembacaan keadaan pada orientasi yang ditentukan.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Stress Transformation and Mohr’s Circle; Gere dan Goodno, Mechanics of Materials.</p>
</details>
</details>
<details><summary><h2>Bab 16: Tegangan pada Bidang Las Miring akibat Gaya Aksial Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau tegangan pada bidang las miring ketika batang menerima gaya aksial, dengan perhatian pada orientasi bidang, komponen tegangan, dan pemeriksaan hasil. Pembahasan dibatasi pada model tegangan rata-rata;</p>
<details><summary><h3>A. Tegangan pada Bidang Las Miring akibat Gaya Aksial Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung komponen normal dan geser pada bidang las miring secara runtut, sambil menyatakan konvensi sudut yang digunakan.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan gaya aksial P dan luas penampang batang A.</li><li>Ambil θ sebagai sudut antara normal bidang las dan sumbu batang.</li><li>Pisahkan tegangan pada bidang menjadi komponen tegak lurus dan sejajar bidang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan aksial nominal ialah σ=P/A. Untuk bidang dengan normal membentuk sudut θ terhadap arah gaya, komponen traksinya adalah σn=σ cos²θ dan τ=σ sinθ cosθ.</p>
<h4>Rumus &amp; prosedur</h4><p>σn=(P/A)cos²θ; τ=(P/A)sinθ cosθ. Jika sudut β diukur antara bidang las dan sumbu batang, gunakan θ=90°−β.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk P=60 kN, A=600 mm², dan θ=30°, σ=100 MPa; σn=75,0 MPa dan τ=43,3 MPa. Latihan: θ=45° dengan σ=80 MPa; hitung σn dan τ (kunci: 40 MPa dan 40 MPa).</p>
<h4>Batas Cakupan</h4><p>Model mengandaikan beban sentris, bahan homogen, dan distribusi tegangan nominal seragam; geometri kaki las atau konsentrasi tegangan lokal tidak.</p>
<h4>Keterkaitan</h4><p>Komponen ini dapat dipandang sebagai transformasi tegangan bidang dengan σx=σ, σy=0, dan τxy=0.</p>
<p><strong>Sumber:</strong> Rujuk Hibbeler, Mechanics of Materials, bagian transformasi tegangan; bandingkan konvensi sudut dengan Gere dan Goodno.</p>
</details>
<details><summary><h3>B. Tegangan pada Bidang Las Miring akibat Gaya Aksial Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca tabel atau grafik transformasi dengan teliti agar nilai untuk orientasi bidang tidak tertukar akibat konvensi sudut.</p>
<h4>Poin bahasan</h4><ul><li>Periksa apakah sudut grafik merujuk normal bidang atau bidang itu sendiri.</li><li>Gunakan rasio tak berdimensi σn/σ dan τ/σ untuk memeriksa skala.</li><li>Cocokkan tanda komponen geser dengan orientasi sumbu lokal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel transformasi menyajikan faktor proyeksi komponen traksi sebagai fungsi orientasi. Untuk beban aksial murni, faktor tersebut adalah cos²θ bagi tegangan normal dan sinθ cosθ bagi besar tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari grafik, baca fn=σn/σ dan ft=|τ|/σ; kemudian kalikan keduanya dengan P/A. Nilai maksimum |ft| adalah 0,5 pada θ=45°.</p>
<h4>Contoh &amp; latihan</h4><p>Grafik memberi fn=0,75 dan ft=0,433 pada θ=30°. Jika σ=100 MPa, hasilnya σn=75,0 MPa dan |τ|=43,3 MPa. Latihan: fn=0,50, ft=0,50, σ=64 MPa (kunci: 32 MPa untuk masing-masing komponen).</p>
<h4>Batas Cakupan</h4><p>Ketebalan garis, pembulatan sudut, dan resolusi gambar membatasi ketelitian pembacaan; gunakan persamaan analitis untuk nilai desain akhir.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi prosedur hitung dengan verifikasi visual, bukan menggantikan penetapan geometri dan satuan.</p>
<p><strong>Sumber:</strong> Gunakan diagram transformasi tegangan pada Beer dan Johnston serta pastikan legenda sudutnya dibaca sebelum interpolasi.</p>
</details>
<details><summary><h3>C. Tegangan pada Bidang Las Miring akibat Gaya Aksial Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan tegangan hasil perhitungan dengan batas izin yang ditetapkan proyek tanpa memasuki teori kegagalan material.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan nilai izin dari spesifikasi material, sambungan, dan ketentuan desain yang berlaku.</li><li>Bandingkan komponen normal maupun geser dengan batas masing-masing.</li><li>Nyatakan faktor keamanan berdasarkan besaran izin dan tuntutan yang konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan dalam pemeriksaan sederhana ialah rasio nilai batas yang diizinkan terhadap nilai kerja yang dibandingkan. Untuk sambungan, batas normal dan batas geser harus berasal dari dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>nσ=σizin/|σn| dan nτ=τizin/|τ|. Lulus pemeriksaan ini mensyaratkan kedua rasio sekurang-kurangnya sama dengan faktor sasaran proyek.</p>
<h4>Contoh &amp; latihan</h4><p>Pada hasil σn=75 MPa dan τ=43,3 MPa, misalkan batas izin masing-masing 120 MPa dan 70 MPa. Maka nσ=1,60 dan nτ≈1,62. Latihan: tegangan 50 MPa dengan izin 100 MPa (kunci: n=2,00).</p>
<h4>Batas Cakupan</h4><p>Angka izin harus ditentukan menurut kode, mutu sambungan, kondisi layanan, dan tanggung jawab insinyur; contoh tidak menetapkan nilai universal.</p>
<h4>Keterkaitan</h4><p>Komponen tegangan berasal dari transformasi bidang, sedangkan keputusan penerimaan memerlukan persyaratan desain yang terpisah.</p>
<p><strong>Sumber:</strong> Terapkan standar konstruksi dan dokumen proyek yang berlaku; buku Mechanics of Materials memberi transformasi, bukan pengganti kode.</p>
</details>
<details><summary><h3>D. Tegangan pada Bidang Las Miring akibat Gaya Aksial Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bentuk kerusakan sambungan yang berkaitan dengan tegangan normal dan geser agar pemeriksaan detail diarahkan secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Tinjau kemungkinan pemisahan melintasi bidang las akibat komponen normal tarik.</li><li>Periksa kecenderungan gelincir sepanjang bidang yang dibebani geser.</li><li>Amati pula logam dasar dan zona sekitar las sebagai lokasi kerusakan alternatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemisahan normal merujuk pada terbukanya bidang sambungan, sedangkan gelincir menunjukkan pergeseran relatif sepanjang bidang. Keduanya merupakan deskripsi mode kerusakan fisik, bukan kriteria.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk penapisan nominal, catat σn=(P/A)cos²θ dan |τ|=(P/A)|sinθ cosθ|; bandingkan masing-masing dengan batas desain yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ=90 MPa dan θ=45°, komponen normal dan geser masing-masing 45 MPa. Pemeriksaan menunjukkan dua tuntutan yang perlu dinilai terpisah. Latihan: θ=0° dengan σ=90 MPa (kunci: σn=90 MPa, τ=0).</p>
<h4>Batas Cakupan</h4><p>Retak, cacat fusi, kelelahan, korosi, dan tegangan sisa membutuhkan evaluasi khusus; hitungan nominal ini tidak menjamin bebas kerusakan.</p>
<h4>Keterkaitan</h4><p>Orientasi bidang menentukan pembagian traksi, sementara inspeksi dan kualifikasi prosedur las menilai kondisi nyata sambungan.</p>
<p><strong>Sumber:</strong> Gunakan terminologi inspeksi dan persyaratan sambungan dari standar pengelasan yang relevan, bukan menyimpulkan mutu hanya dari proyeksi.</p>
</details>
<details><summary><h3>E. Tegangan pada Bidang Las Miring akibat Gaya Aksial Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kecocokan produk atau detail las katalog terhadap beban dan geometri yang dihitung, tanpa menganggap katalog sebagai pengganti desain.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi jenis sambungan, ukuran efektif, mutu material, serta orientasi bidang pada gambar katalog.</li><li>Cocokkan kapasitas terbitan dengan tuntutan normal dan geser yang relevan.</li><li>Periksa kondisi pemakaian, toleransi, dan batas penerapan data produsen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas katalog adalah nilai yang dinyatakan pabrikan untuk konfigurasi dan asumsi tertentu. Ukuran las nominal tidak selalu sama dengan tebal tenggorok efektif, sehingga dimensi yang dipakai dalam.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila katalog memberi kapasitas Fk untuk konfigurasi identik, rasio pemanfaatan sederhana ialah U=P/Fk; gunakan hanya jika basis kapasitas dan kombinasi beban cocok.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk P=24 kN dan kapasitas katalog 40 kN pada konfigurasi yang sama, U=0,60. Latihan: P=18 kN, Fk=30 kN (kunci: U=0,60).</p>
<h4>Batas Cakupan</h4><p>Jangan memindahkan rating antarjenis sambungan, material, proses, atau kondisi layanan tanpa persetujuan teknis dan verifikasi standar.</p>
<h4>Keterkaitan</h4><p>Hasil transformasi tegangan membantu menyaring geometri, tetapi pemilihan akhir juga memerlukan data kapasitas spesifik produk.</p>
<p><strong>Sumber:</strong> Prioritaskan lembar data resmi, gambar berdimensi, catatan asumsi, dan standar yang dirujuk produsen; catat revisi dokumen.</p>
</details>
<details><summary><h3>F. Tegangan pada Bidang Las Miring akibat Gaya Aksial Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi konsistensi hasil dengan pemeriksaan keseimbangan, satuan, orientasi sudut, dan batas nilai komponen.</p>
<h4>Poin bahasan</h4><ul><li>Hitung tegangan aksial P/A secara independen sebelum proyeksi bidang.</li><li>Uji kondisi sudut khusus untuk menemukan kesalahan definisi atau kalkulasi.</li><li>Bandingkan magnitudo hasil dengan batas matematis yang semestinya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah pengujian independen atas hasil, bukan pengulangan prosedur dengan urutan identik. Untuk beban aksial murni, tegangan utama pada sistem asal ialah σ dan nol;</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan C=(σx+σy)/2 dan R=√[((σx−σy)/2)²+τxy²], kasus σx=σ, σy=τxy=0 memberi C=σ/2, R=|σ|/2, sehingga σ1=σ dan σ2=0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σ=100 MPa, pusat lingkaran Mohr 50 MPa dan jari-jari 50 MPa; tegangan utama 100 MPa serta 0 MPa. Latihan: σ=60 MPa (kunci: C=30 MPa, R=30 MPa).</p>
<h4>Batas Cakupan</h4><p>Kesepakatan hitungan tidak membuktikan asumsi beban sentris atau kualitas las; validasi model fisik tetap diperlukan.</p>
<h4>Keterkaitan</h4><p>Komponen bidang las harus konsisten dengan lingkaran Mohr, termasuk tegangan geser maksimum dalam bidang sebesar R.</p>
<p><strong>Sumber:</strong> Bandingkan transformasi dengan Gere dan Goodno atau Hibbeler, lalu lakukan pemeriksaan numerik memakai satuan MPa dan mm² secara seragam.</p>
</details>
</details>
<details><summary><h2>Bab 17: Pusat Lingkaran Mohr sebagai Tegangan Hidrostatik Bidang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menafsirkan koordinat pusat lingkaran Mohr sebagai tegangan normal rata-rata pada bidang, lalu menghubungkan pembacaan tersebut dengan keputusan pemeriksaan dan praktik bengkel.</p>
<details><summary><h3>A. Pusat Lingkaran Mohr sebagai Tegangan Hidrostatik Bidang: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan tegangan normal rata-rata pada bidang dari keadaan hidrostatik tiga dimensi, serta mengenali risiko salah tafsir ketika mengidentifikasi mode kegagalan komponen.</p>
<h4>Poin bahasan</h4><ul><li>Pusat lingkaran pada sumbu tegangan normal ialah C=(σx+σy)/2.</li><li>Dalam dua dimensi, C menyatakan bagian normal sama pada semua orientasi bidang yang diputar dalam bidang.</li><li>Keadaan hidrostatik tiga dimensi mensyaratkan σx=σy=σz dan seluruh tegangan geser bernilai nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan hidrostatik bidang adalah istilah praktis bagi komponen rata-rata normal pada representasi tegangan bidang; istilah itu tidak membuktikan bahwa keadaan tegangan benda bersifat hidrostatik.</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2; R=√[((σx−σy)/2)²+τxy²]; σ1,2=C±R. Pusat tidak memuat komponen σz.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=100 MPa, σy=40 MPa, dan τxy=30 MPa, C=70 MPa serta R=√(30²+30²)=42,4 MPa. Maka σ1=112,4 MPa dan σ2=27,6 MPa. Menyebut C sebagai tegangan hidrostatik penuh dapat menutupi σz atau geser luar bidang yang memicu kerusakan. Latihan: jika σx=80 MPa dan σy=20 MPa, berapa C? (kunci: 50 MPa).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan mode gagal memerlukan data material, geometri, kondisi batas, dan komponen tegangan yang relevan;</p>
<h4>Keterkaitan</h4><p>Gunakan pusat untuk memahami pergeseran seragam lingkaran pada sumbu normal, kemudian periksa jari-jari dan tegangan utama secara terpisah.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, bagian transformasi tegangan; Beer dan Johnston, Mechanics of Materials, pembahasan tegangan bidang.</p>
</details>
<details><summary><h3>B. Pusat Lingkaran Mohr sebagai Tegangan Hidrostatik Bidang: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai tegangan rata-rata sebagai salah satu masukan pemeriksaan awal ketika memilih komponen katalog, tanpa menganggapnya sebagai satu-satunya dasar pemilihan.</p>
<h4>Poin bahasan</h4><ul><li>Catat tekanan kerja, ukuran nominal, bahan, dan batas operasi dari lembar data.</li><li>Pastikan nilai katalog merupakan tegangan izin, tekanan maksimum, atau parameter lain;</li><li>Bandingkan keadaan tegangan lokal dengan orientasi beban dan sambungan komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pusat Mohr memberi ukuran bagian normal rata-rata dalam bidang x-y. Pada komponen katalog, nilai itu membantu membaca keadaan gabungan, tetapi tidak otomatis sama dengan kapasitas produk yang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk silinder berdinding tipis, σh=pr/t dan σl=pr/(2t), sehingga C=(σh+σl)/2=3pr/(4t) jika arah hoop dan longitudinal dipakai sebagai x-y.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah silinder berdiameter 0,40 m, tebal 4 mm, dan tekanan 1,2 MPa memiliki r=0,20 m. Diperoleh σh=60 MPa, σl=30 MPa, dan C=45 MPa. Angka katalog tetap harus dicocokkan dengan bahan, temperatur, sambungan, serta standar produk. Latihan: untuk p=0,8 MPa, r=0,15 m, t=3 mm, hitung σh. (kunci: 40 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus dinding tipis mengandaikan ketebalan kecil terhadap jari-jari dan tegangan membran dominan. Katalog pabrikan serta standar yang berlaku.</p>
<h4>Keterkaitan</h4><p>Setelah nilai terhitung diperoleh, verifikasi bahwa satuan, kondisi layanan, dan definisi kapasitas pada katalog selaras.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; lembar data dan standar produk dari pabrikan terkait.</p>
</details>
<details><summary><h3>C. Pusat Lingkaran Mohr sebagai Tegangan Hidrostatik Bidang: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun pemeriksaan independen yang menemukan kesalahan aritmetika atau tanda pada perhitungan pusat, radius, dan tegangan hasil transformasi.</p>
<h4>Poin bahasan</h4><ul><li>Hitung pusat dari dua tegangan normal sebelum mencari radius.</li><li>Pastikan radius tidak negatif dan sekurang-kurangnya sebesar nilai mutlak τxy.</li><li>Uji hasil dengan hubungan jumlah tegangan utama terhadap jumlah tegangan normal awal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah evaluasi hasil menggunakan identitas matematis atau kasus khusus yang berbeda dari urutan hitung pertama.</p>
<h4>Rumus &amp; prosedur</h4><p>Identitas pemeriksaan: σ1+σ2=2C=σx+σy. Untuk τxy=0, radius menjadi |(σx−σy)/2|.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σx=90 MPa, σy=10 MPa, τxy=20 MPa. C=50 MPa; R=√(40²+20²)=44,7 MPa. Maka σ1=94,7 MPa dan σ2=5,3 MPa. Jumlahnya 100 MPa, sama dengan σx+σy; radius juga melampaui |τxy|. Jika hasil hitung memberi jumlah 110 MPa, periksa kembali substitusi dan pembulatan. Latihan: untuk σx=60 MPa, σy=20 MPa, τxy=0, tentukan R.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan identitas memastikan konsistensi aljabar, bukan kebenaran model fisik, pengukuran, atau nilai masukan yang digunakan.</p>
<h4>Keterkaitan</h4><p>Lanjutkan dengan membandingkan hasil transformasi pada sudut tertentu terhadap lingkaran, terutama saat memvalidasi lembar kerja hitung manual.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials, transformasi tegangan; Hibbeler, Mechanics of Materials, lingkaran Mohr.</p>
</details>
<details><summary><h3>D. Pusat Lingkaran Mohr sebagai Tegangan Hidrostatik Bidang: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kekeliruan lapangan saat membaca orientasi komponen, tanda tegangan, dan satuan sebelum hasil pengukuran atau perhitungan diterapkan.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyamakan tegangan rata-rata bidang dengan tekanan fluida atau tegangan hidrostatik ruang.</li><li>Tentukan sumbu lokal dengan jelas sebelum memasukkan komponen normal dan geser.</li><li>Hindari mencampur MPa, N/mm², serta tekanan dalam bar tanpa konversi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi ketika angka matematis yang benar dipasangkan dengan arah, satuan, lokasi, atau asumsi fisik yang keliru.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi kerja: 1 MPa=1 N/mm²; 1 bar=0,1 MPa. Pergantian tanda τxy dapat mengubah orientasi sudut, tetapi tidak mengubah besar R.</p>
<h4>Contoh &amp; latihan</h4><p>Pekerja mencatat σx=75 MPa dan σy=25 MPa, lalu memperoleh C=50 MPa. Namun, jika angka kedua sebenarnya 25 bar, nilainya hanya 2,5 MPa; pusat yang benar menjadi 38,75 MPa. Kesalahan satuan itu mengubah interpretasi beban secara nyata. Latihan: ubah 6 bar menjadi MPa. (kunci: 0,6 MPa).</p>
<h4>Batas Cakupan</h4><p>Nilai ukur lokal dapat dipengaruhi temperatur, konsentrasi tegangan, kondisi permukaan, dan metode instrumen;</p>
<h4>Keterkaitan</h4><p>Gunakan pencatatan sumbu dan satuan yang konsisten agar hasil bengkel dapat dibandingkan dengan gambar teknik serta data pabrikan.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; praktik dokumentasi pengukuran teknik dan lembar data instrumen.</p>
</details>
<details><summary><h3>E. Pusat Lingkaran Mohr sebagai Tegangan Hidrostatik Bidang: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan keputusan desain yang membedakan indikator rata-rata dari nilai ekstrem, serta menetapkan informasi yang masih diperlukan sebelum rancangan disahkan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan C untuk membaca komponen normal bersama, bukan sebagai tegangan puncak otomatis.</li><li>Nilai ekstrem pada bidang diperoleh dari C dan R.</li><li>Dokumentasikan dasar penerimaan, batas layanan, serta sumber parameter desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah penetapan apakah konfigurasi yang dianalisis dapat dilanjutkan berdasarkan persyaratan yang berlaku dan data teknis yang telah diverifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tegangan geser maksimum dalam bidang adalah τmax,in-plane=R; tegangan normal utama ialah σ1,2=C±R.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=120 MPa, σy=40 MPa, τxy=0, C=80 MPa dan R=40 MPa. Jadi σ1=120 MPa, σ2=40 MPa, sedangkan τmax,in-plane=40 MPa. Keputusan tidak boleh didasarkan pada C=80 MPa saja karena nilai puncak normal dan geser berbeda. Latihan: jika C=35 MPa dan R=15 MPa, tentukan σ1. (kunci: 50 MPa).</p>
<h4>Batas Cakupan</h4><p>Persetujuan rancangan memerlukan kriteria kode, sifat bahan, beban siklik bila ada, kondisi sambungan, serta penelaahan yang berwenang;</p>
<h4>Keterkaitan</h4><p>Catatan keputusan sebaiknya menautkan hasil transformasi dengan dimensi, orientasi beban, dan pemeriksaan dokumentasi produk.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; standar desain dan ketentuan layanan yang berlaku untuk komponen terkait.</p>
</details>
<details><summary><h3>F. Pusat Lingkaran Mohr sebagai Tegangan Hidrostatik Bidang: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi yang dipakai dalam perhitungan pusat Mohr agar pembaca dapat membedakan komponen normal, geser, tekanan, dan geometri.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan σ untuk tegangan normal dan τ untuk tegangan geser.</li><li>Tambahkan indeks sumbu agar komponen tidak tertukar, misalnya σx dan τxy.</li><li>Nyatakan semua panjang serta tekanan dalam sistem satuan yang konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi adalah sistem lambang yang menunjukkan jenis besaran, arah komponen, serta satuan yang digunakan dalam model mekanika.</p>
<h4>Rumus &amp; prosedur</h4><p>C menyatakan koordinat pusat pada sumbu σ; R menyatakan jarak radial. Keduanya memiliki satuan tegangan, lazimnya MPa atau N/mm².</p>
<h4>Contoh &amp; latihan</h4><p>Pada bejana, tulis σh untuk tegangan hoop dan σl untuk tegangan longitudinal. Jika σh=48 MPa dan σl=24 MPa, pusatnya C=(48+24)/2=36 MPa. Penulisan indeks mencegah kekeliruan menganggap σl sebagai panjang atau l sebagai satuan. Latihan: berapa C untuk σx=32 MPa dan σy=18 MPa? (kunci: 25 MPa).</p>
<h4>Batas Cakupan</h4><p>Lambang dapat berbeda antar buku atau standar. Definisikan notasi lokal pada awal laporan dan jangan mengubah maknanya di tengah analisis.</p>
<h4>Keterkaitan</h4><p>Notasi yang stabil memudahkan pemindahan hasil ke sketsa elemen tegangan, tabel perhitungan, atau lembar pemeriksaan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials, konvensi komponen tegangan.</p>
</details>
<details><summary><h3>G. Pusat Lingkaran Mohr sebagai Tegangan Hidrostatik Bidang: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan persamaan pusat Mohr serta prasyarat pemakaian pada transformasi tegangan bidang dan contoh bejana berdinding tipis.</p>
<h4>Poin bahasan</h4><ul><li>Pilih elemen kecil dan tetapkan arah positif sebelum menyusun komponen.</li><li>Gunakan kondisi tegangan bidang hanya bila komponen luar bidang dapat diabaikan atau dinyatakan terpisah.</li><li>Bedakan pusat lingkaran dari jari-jari dan orientasi bidang utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja ialah hubungan matematis yang digunakan untuk menghitung koordinat pusat berdasarkan komponen normal pada dua sumbu tegak lurus.</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2. Untuk tegangan bidang, R=√{[(σx−σy)/2]²+τxy²}; σ1,2=C±R dan τmax,in-plane=R.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σx=50 MPa, σy=−10 MPa, dan τxy=24 MPa, maka C=20 MPa dan R=√(30²+24²)=38,4 MPa. Tegangan utama sekitar 58,4 MPa dan −18,4 MPa. Asumsi tegangan bidang harus dinyatakan, bukan disimpulkan dari adanya lingkaran. Latihan: hitung C untuk σx=44 MPa dan σy=−4 MPa. (kunci: 20 MPa).</p>
<h4>Batas Cakupan</h4><p>Model bidang tidak menentukan σz secara otomatis. Pada bejana bola tipis, dua tegangan membran sama, yakni σ=p r/(2t), tetapi keadaan tiga dimensi.</p>
<h4>Keterkaitan</h4><p>Pakai persamaan ini setelah memastikan geometri, beban, sumbu, dan asumsi model sesuai dengan benda yang dianalisis.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; Gere dan Goodno, Mechanics of Materials.</p>
</details>
</details>
<details><summary><h2>Bab 18: Lingkaran Mohr Tiga Dimensi dan Tegangan Geser Absolut Maksimum Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan tiga lingkaran Mohr utama (σ1, σ2, σ3) untuk menentukan tegangan geser absolut maksimum τ_abs = (σ_maks - σ_min)/2 pada permukaan bebas maupun elemen ruang.</p>
<details><summary><h3>A. Lingkaran Mohr Tiga Dimensi dan Tegangan Geser Absolut Maksimum Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah tafsir hasil pengukuran atau perhitungan tegangan saat kondisi komponen tidak cukup dijelaskan oleh satu lingkaran Mohr bidang.</p>
<h4>Poin bahasan</h4><ul><li>Lingkaran tiga dimensi dibentuk dari tiga tegangan utama, bukan dari tiga komponen tegangan sembarang.</li><li>Kesalahan umum ialah menganggap tegangan geser maksimum dalam bidang selalu sama dengan nilai absolut.</li><li>Tegangan utama harus diurutkan dari terbesar ke terkecil, termasuk tegangan nol pada asumsi tegangan bidang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lingkaran Mohr tiga dimensi terdiri atas pasangan lingkaran dengan diameter masing-masing (σ1, σ2), (σ2, σ3), dan (σ1, σ3). Geser absolut maksimum adalah jari-jari lingkaran terbesar.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan σ1 ≥ σ2 ≥ σ3, τmaks,abs = (σ1 − σ3)/2. Untuk lingkaran bidang, C = (σx + σy)/2 dan R = √[((σx − σy)/2)² + τxy²]; nilai R hanya menyatakan geser maksimum dalam bidang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada keadaan tegangan utama 90, 20, dan −30 MPa, τmaks,abs = [90 − (−30)]/2 = 60 MPa. Lingkaran antara 90 dan 20 MPa berjari-jari 35 MPa, sehingga bukan lingkaran penentu. Latihan: untuk σ utama 50, 10, −10 MPa, tentukan geser absolut maksimum (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Angka contoh mengandaikan tegangan seragam pada titik tinjau; ketidakpastian alat dan konsentrasi tegangan setempat memerlukan pemeriksaan terpisah.</p>
<h4>Keterkaitan</h4><p>Pembedaan ini menjadi dasar pemilihan lingkaran yang tepat sebelum nilai tegangan dipakai dalam evaluasi komponen.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Lingkaran Mohr Tiga Dimensi dan Tegangan Geser Absolut Maksimum Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun keputusan pelaporan tegangan berdasarkan keadaan pembebanan dan besaran yang benar-benar diminta dalam spesifikasi komponen.</p>
<h4>Poin bahasan</h4><ul><li>Laporkan ketiga tegangan utama beserta urutannya agar rentang tegangan yang digunakan dapat diperiksa.</li><li>Pilih geser absolut maksimum ketika kebutuhan analisis meminta nilai terbesar pada semua orientasi ruang.</li><li>Jangan menyamakan hasil transformasi dua dimensi dengan penilaian seluruh keadaan tegangan tanpa memeriksa σz.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir dalam konteks bab ini ialah penetapan besaran tegangan representatif dan asumsi modelnya, bukan penentuan aman atau gagal berdasarkan teori kegagalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ1 ≥ σ2 ≥ σ3, τmaks,abs = (σ1 − σ3)/2. Jika hanya tegangan bidang diketahui dan σz = τxz = τyz = 0, kumpulkan σx, σy, τxy, serta nol, lalu urutkan nilai utama hasilnya.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat dengan σx = 80 MPa, σy = 20 MPa, τxy = 0, dan σz = 0 memiliki tegangan utama 80, 20, 0 MPa. Maka geser absolut maksimum = 40 MPa, bukan sekadar memilih nilai lain tanpa memasukkan σz. Latihan: tegangan utama 35, 5, −15 MPa; tentukan nilai yang dilaporkan (kunci: 25 MPa).</p>
<h4>Batas Cakupan</h4><p>Keputusan ini tidak menetapkan faktor keamanan, kriteria luluh, maupun kelayakan material; semua itu berada di luar cakupan bab.</p>
<h4>Keterkaitan</h4><p>Penyajian urutan utama memudahkan pembaca menelusuri asumsi dan membandingkan hasil antarorientasi.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Lingkaran Mohr Tiga Dimensi dan Tegangan Geser Absolut Maksimum Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan lambang supaya nilai komponen, nilai utama, serta besaran geser tidak tertukar dalam catatan perhitungan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan σ untuk tegangan normal dan τ untuk tegangan geser.</li><li>Indeks x, y, z menunjukkan arah bidang atau komponen menurut konvensi koordinat yang dinyatakan.</li><li>Nilai tegangan memakai satuan tekanan, lazimnya MPa dalam perhitungan teknik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>σx adalah tegangan normal pada bidang berarah normal sumbu x; τxy menyatakan komponen geser dengan indeks yang mengikuti konvensi koordinat yang dipakai. σ1, σ2, σ3 menandai tegangan utama berurutan.</p>
<h4>Rumus &amp; prosedur</h4><p>C = (σx + σy)/2 dan R = √{[(σx − σy)/2]² + τxy²}; σ1,2 = C ± R. Dalam ruang tiga dimensi, τmaks,abs = (σ1 − σ3)/2 setelah σ1 ≥ σ2 ≥ σ3.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σx = 60 MPa, σy = 20 MPa, τxy = 15 MPa. C = 40 MPa dan R = √(20² + 15²) = 25 MPa, sehingga σ1 = 65 MPa dan σ2 = 15 MPa. Latihan: σx = 30, σy = 10, τxy = 0 MPa; hitung C (kunci: 20 MPa).</p>
<h4>Batas Cakupan</h4><p>Tanda τxy harus konsisten dengan diagram elemen dan konvensi positif yang digunakan; perubahan satuan wajib diterapkan pada semua komponen.</p>
<h4>Keterkaitan</h4><p>Notasi yang stabil mendukung penggunaan persamaan transformasi dan pemeriksaan dimensi pada langkah hitung.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>D. Lingkaran Mohr Tiga Dimensi dan Tegangan Geser Absolut Maksimum Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan hubungan persamaan bidang dengan representasi tegangan utama ruang tanpa memperluas model melampaui asumsi yang tersedia.</p>
<h4>Poin bahasan</h4><ul><li>Persamaan bidang menghasilkan dua tegangan normal utama dan geser maksimum dalam bidang.</li><li>Keadaan ruang memerlukan tiga tegangan utama untuk menentukan lingkaran berdiameter terbesar.</li><li>Tegangan bidang menetapkan komponen keluar bidang tertentu sama dengan nol, bukan menghapus kemungkinan nilai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan utama adalah tegangan normal pada bidang yang komponen gesernya nol. Lingkaran Mohr menggambarkan perubahan komponen tegangan akibat rotasi orientasi bidang.</p>
<h4>Rumus &amp; prosedur</h4><p>C = (σx + σy)/2; R = √{[(σx − σy)/2]² + τxy²}; σ1,2 = C ± R; τmaks,inplane = R. Untuk tiga tegangan utama terurut, τmaks,abs = (σ1 − σ3)/2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx = 40 MPa, σy = −20 MPa, τxy = 0, didapat σ1,2 = 40 dan −20 MPa. Dengan σz = 0, urutan ruang ialah 40, 0, −20 MPa, sehingga τmaks,abs = 30 MPa. Latihan: utama ruang 24, 0, −8 MPa; cari geser absolut (kunci: 16 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus mengasumsikan tegangan klasik pada titik dan tidak mencakup gradien melalui ketebalan, efek dinamis, atau analisis elemen hingga.</p>
<h4>Keterkaitan</h4><p>Asumsi model harus dicatat sebelum prosedur numerik diterapkan pada kasus komponen nyata.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
<details><summary><h3>E. Lingkaran Mohr Tiga Dimensi dan Tegangan Geser Absolut Maksimum Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberi urutan kerja yang dapat diulang untuk memperoleh geser absolut maksimum dari komponen tegangan yang diketahui.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan seluruh komponen tegangan pada titik dan nyatakan sistem koordinatnya.</li><li>Hitung tegangan utama, lalu masukkan komponen nol yang berlaku hanya jika asumsi tegangan bidang sah.</li><li>Urutkan hasil sebelum mengurangkan tegangan ekstrem.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung ialah rangkaian operasi dari pemeriksaan data, transformasi menjadi tegangan utama, hingga evaluasi selisih nilai terbesar dan terkecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk data bidang, hitung C = (σx + σy)/2 dan R = √{[(σx − σy)/2]² + τxy²}; lalu σ1,2 = C ± R. Sertakan σz = 0 untuk tegangan bidang, urutkan tiga nilai, dan gunakan τmaks,abs = (σterbesar − σterkecil)/2.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan σx = 70, σy = 10, τxy = 24 MPa dan tegangan bidang. C = 40 MPa; R = √(30² + 24²) = 38,42 MPa. Nilai utama bidang 78,42 dan 1,58 MPa; dengan nol, geser absolut = (78,42 − 0)/2 = 39,21 MPa. Latihan: utama 18, 6, −6 MPa (kunci: 12 MPa).</p>
<h4>Batas Cakupan</h4><p>Pembulatan dilakukan setelah nilai ekstrem dipilih; jangan membulatkan komponen terlalu dini jika selisihnya kecil.</p>
<h4>Keterkaitan</h4><p>Urutan tersebut melengkapi pemeriksaan bengkel dan memberi dasar dokumentasi keputusan teknis tanpa menggantikan evaluasi desain lain.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials.</p>
</details>
</details>
<details><summary><h2>Bab 19: Tegangan pada Bejana Bola dan Kepala Elipsoida Dinding Tipis Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau tegangan membran pada bejana bola dan kepala elipsoida berdinding tipis, dengan perhatian pada asumsi, perhitungan, serta penggunaan data standar.</p>
<details><summary><h3>A. Tegangan pada Bejana Bola dan Kepala Elipsoida Dinding Tipis Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan persamaan membran yang sesuai untuk bejana bola dan menjelaskan perlakuan awal kepala elipsoida.</p>
<h4>Poin bahasan</h4><ul><li>Untuk bola, tegangan membran tangensial sama pada dua arah utama di permukaan.</li><li>Pada kepala elipsoida, distribusi tegangan dapat berubah menurut posisi dan geometri;</li><li>Model dinding tipis mengabaikan tegangan yang berubah melintasi ketebalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan membran ialah tegangan rata-rata pada ketebalan yang menahan tekanan internal melalui resultan gaya dalam bidang permukaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bola, σ = pr/(2t), dengan p tekanan, r jari-jari, dan t ketebalan. Karena dua tegangan bidangnya sama, σx = σy = σ dan τxy = 0; maka pusat lingkaran Mohr C = σ, jari-jari R = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Bola beradius 0,60 m, t = 8 mm, dan p = 1,6 MPa menghasilkan σ = (1,6×10⁶×0,60)/(2×0,008) = 60 MPa. Latihan: hitung σ untuk r = 0,75 m, t = 10 mm, p = 2 MPa (kunci: 75 MPa).</p>
<h4>Batas Cakupan</h4><p>Gunakan pendekatan ini bila t/r kecil, bahan kontinu, tekanan seragam, dan respons elastis; sambungan, bukaan, serta perubahan bentuk perlu evaluasi.</p>
<h4>Keterkaitan</h4><p>Nilai membran menjadi pasangan tegangan bidang untuk transformasi tegangan, tetapi tidak mewakili konsentrasi lokal.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials; Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
<details><summary><h3>B. Tegangan pada Bejana Bola dan Kepala Elipsoida Dinding Tipis Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan hitung yang menjaga konsistensi satuan dan membedakan geometri bola dari kepala elipsoida.</p>
<h4>Poin bahasan</h4><ul><li>Catat tekanan desain, dimensi dalam, ketebalan efektif, dan satuannya sebelum memasukkan angka.</li><li>Tentukan apakah lokasi yang ditinjau berada pada badan bola atau bagian kepala.</li><li>Untuk elipsoida, ambil faktor geometri dari standar yang sesuai dengan rasio dimensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketebalan efektif adalah tebal yang tersedia untuk menahan beban setelah pengurangan korosi atau toleransi yang ditetapkan oleh spesifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan bola: ubah semua besaran ke satuan seragam, tentukan radius dalam r, lalu hitung σ = pr/(2t). Untuk kepala elipsoida, gunakan persamaan standar yang memuat dimensi kepala dan faktor bentuk K;</p>
<h4>Contoh &amp; latihan</h4><p>Ambil bola r = 0,45 m, t efektif = 6 mm, p = 0,8 MPa. σ = (0,8×10⁶×0,45)/(2×0,006) = 30 MPa. Latihan: gunakan r = 0,50 m, t = 5 mm, p = 0,6 MPa (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur radius luar dengan ketebalan nominal bila persamaan meminta radius dalam dan tebal efektif.</p>
<h4>Keterkaitan</h4><p>Langkah pengolahan ini menyiapkan masukan untuk pemeriksaan tegangan utama tanpa menganggap tegangan lokal telah tercakup.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Tegangan pada Bejana Bola dan Kepala Elipsoida Dinding Tipis Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca faktor geometri kepala elipsoida dari referensi teknik tanpa menerapkan nilai di luar kondisi rujukan.</p>
<h4>Poin bahasan</h4><ul><li>Periksa judul tabel, sistem satuan, definisi dimensi, dan edisi standar.</li><li>Pilih baris atau kurva berdasarkan rasio diameter terhadap tinggi kepala.</li><li>Lakukan interpolasi hanya jika metode tersebut diizinkan oleh dokumen sumber.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor geometri adalah pengali atau parameter tabel yang mengakomodasi perubahan tegangan akibat kelengkungan kepala yang bukan bola sempurna.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada perhitungan kepala elipsoida, bentuk umum pemeriksaan tegangan membran dapat ditulis σ = KpD/(2t), apabila definisi K dan persamaan tersebut memang digunakan oleh standar yang dirujuk.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel proyek memberi K = 1,20 untuk geometri tertentu; dengan p = 1,0 MPa, D = 1,0 m, t = 10 mm, σ = 1,20×1,0×1,0/(2×0,010) = 60 MPa. Latihan: jika K = 1,10 dan parameter lain tetap (kunci: 55 MPa).</p>
<h4>Batas Cakupan</h4><p>Angka K pada contoh bersifat ilustratif, bukan nilai desain universal; konfirmasi sumber, cakupan, dan satuan sebelum dipakai.</p>
<h4>Keterkaitan</h4><p>Faktor terpilih memengaruhi tegangan masukan bagi penilaian kombinasi dan orientasi tegangan.</p>
<p><strong>Sumber:</strong> Standar desain bejana tekan yang berlaku; Engineering LibreTexts, Thin-Walled Pressure Vessels.</p>
</details>
<details><summary><h3>D. Tegangan pada Bejana Bola dan Kepala Elipsoida Dinding Tipis Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerangkan pemeriksaan batas tegangan secara umum tanpa menyusun kriteria kegagalan material atau menggantikan aturan desain bejana.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan hasil hitung dengan nilai izin yang ditetapkan standar dan spesifikasi proyek.</li><li>Gunakan tekanan serta ketebalan pada kondisi desain yang konsisten.</li><li>Pisahkan faktor keamanan material dari faktor atau batas yang telah tercakup dalam standar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan izin ialah batas pembanding yang ditentukan oleh ketentuan desain, kondisi layanan, dan data material yang dapat ditelusuri.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio pemanfaatan sederhana U = σhitung/σizin; penerimaan terhadap batas yang ditetapkan memerlukan U ≤ 1. Faktor keamanan umum dapat dinyatakan n = σacuan/σkerja, tetapi σacuan harus didefinisikan dengan benar dan n.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tegangan membran bola 60 MPa dan tegangan izin proyek 120 MPa, U = 60/120 = 0,50. Latihan: σhitung = 90 MPa dan σizin = 150 MPa (kunci: U = 0,60).</p>
<h4>Batas Cakupan</h4><p>Contoh ini tidak membuktikan kelayakan bejana; beban siklik, korosi, sambungan, inspeksi, dan yurisdiksi dapat mengubah persyaratan.</p>
<h4>Keterkaitan</h4><p>Perbandingan batas menggunakan hasil analisis tegangan, tetapi bukan teori kegagalan yang menentukan mekanisme kerusakan material.</p>
<p><strong>Sumber:</strong> Kode desain bejana tekan yang berlaku dan spesifikasi material proyek.</p>
</details>
<details><summary><h3>E. Tegangan pada Bejana Bola dan Kepala Elipsoida Dinding Tipis Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kondisi fisik yang dapat merusak integritas bejana tanpa mengembangkan teori kegagalan atau kriteria material.</p>
<h4>Poin bahasan</h4><ul><li>Kebocoran dapat bermula pada sambungan, penetrasi, atau cacat fabrikasi.</li><li>Tekanan berlebih meningkatkan tegangan membran dan dapat melampaui batas operasi yang ditentukan.</li><li>Korosi lokal mengurangi ketebalan efektif serta mengubah tegangan setempat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal ialah bentuk kehilangan fungsi, misalnya kebocoran atau deformasi permanen, yang perlu dicegah melalui desain, fabrikasi, operasi, dan inspeksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bola ideal, σ = pr/(2t) menunjukkan bahwa kenaikan p atau r, maupun penurunan t, menaikkan tegangan nominal. Hubungan ini bukan persamaan prediksi umur atau kriteria patah.</p>
<h4>Contoh &amp; latihan</h4><p>Jika ketebalan efektif turun dari 8 mm menjadi 6 mm sementara p dan r tetap, tegangan naik dengan rasio 8/6. Dari 48 MPa menjadi 64 MPa. Latihan: tebal turun dari 10 mm menjadi 8 mm, mula-mula 40 MPa (kunci: 50 MPa).</p>
<h4>Batas Cakupan</h4><p>Daftar ini tidak menetapkan metode inspeksi, probabilitas kerusakan, atau penilaian retak; gunakan prosedur keselamatan yang disahkan.</p>
<h4>Keterkaitan</h4><p>Perubahan tegangan nominal memberi petunjuk lokasi dan kondisi yang layak ditinjau lebih lanjut.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; pedoman inspeksi bejana tekan yang berlaku.</p>
</details>
<details><summary><h3>F. Tegangan pada Bejana Bola dan Kepala Elipsoida Dinding Tipis Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyaring data katalog bejana atau kepala sebelum mengaitkan spesifikasi komponen dengan hasil hitung tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan diameter, bentuk kepala, tebal nominal, material, dan tekanan kerja.</li><li>Tinjau batas temperatur, sambungan, toleransi, serta ketentuan korosi yang dinyatakan produsen.</li><li>Minta dokumen sertifikasi bila data katalog tidak menjelaskan dasar desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data katalog adalah spesifikasi produk terbitan pabrikan; data tersebut bukan pengganti verifikasi terhadap kondisi operasi aktual.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk penyaringan bola, hitung σ = pr/(2t efektif), lalu bandingkan dengan batas izin yang berlaku. Jangan menggunakan tebal nominal sebagai tebal efektif tanpa memeriksa toleransi dan allowance.</p>
<h4>Contoh &amp; latihan</h4><p>Produk bola beradius 0,40 m memiliki tebal efektif 8 mm dan tekanan 1,2 MPa; σ = (1,2×10⁶×0,40)/(2×0,008) = 30 MPa. Latihan: p = 1,5 MPa, r = 0,50 m, t = 10 mm (kunci: 37,5 MPa).</p>
<h4>Batas Cakupan</h4><p>Harga, dimensi sambungan, dan klaim tekanan maksimum perlu dikonfirmasi pada lembar data aktual serta persetujuan yurisdiksi.</p>
<h4>Keterkaitan</h4><p>Seleksi komponen menutup alur dari model tegangan menuju pemeriksaan kesesuaian produk.</p>
<p><strong>Sumber:</strong> Katalog dan lembar data pabrikan, disertai kode bejana tekan yang berlaku.</p>
</details>
</details>
<details><summary><h2>Bab 20: Batas Lingkaran Mohr untuk Keadaan Tegangan Tiga Sumbu Penuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan lingkaran Mohr tiga dimensi dengan pemeriksaan batas tegangan, pemilihan komponen, dan keputusan desain yang dapat ditelusuri.</p>
<details><summary><h3>A. Batas Lingkaran Mohr untuk Keadaan Tegangan Tiga Sumbu Penuh: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara membandingkan keadaan tegangan tiga sumbu dengan batas tegangan desain yang berlaku bagi komponen.</p>
<h4>Poin bahasan</h4><ul><li>Urutkan tegangan utama sebagai σ1 ≥ σ2 ≥ σ3, dengan tanda tarik positif dan tekan negatif.</li><li>Tiga lingkaran berpusat pada (σ1+σ2)/2, (σ2+σ3)/2, dan (σ1+σ3)/2; jari-jarinya masing-masing setengah selisih.</li><li>Kriteria penerimaan harus berasal dari spesifikasi material, standar, atau persyaratan proyek, bukan dari.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas aman adalah kondisi ketika seluruh besaran pemeriksaan yang diwajibkan tidak melampaui nilai izin untuk kondisi layanan yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan normal tarik yang dibatasi: n=σizin/σtarik,maks. Untuk pemeriksaan geser maksimum: τmaks=(σ1−σ3)/2 dan nτ=τizin/τmaks. Gunakan rumus faktor keamanan hanya jika nilai izin dan basisnya telah ditetapkan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ1=120 MPa, σ2=30 MPa, σ3=−20 MPa, maka τmaks=(120−(−20))/2=70 MPa. Dengan τizin=100 MPa, nτ=100/70=1,43. Latihan: jika τizin=84 MPa pada keadaan sama, hitung nτ (kunci: 1,20).</p>
<h4>Batas Cakupan</h4><p>Nilai faktor keamanan ini bukan pengganti pemeriksaan umur lelah, konsentrasi tegangan, stabilitas, atau kriteria lain yang diwajibkan.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan menjadi dasar pemilihan komponen pada Subbab C; mode yang perlu diperiksa dirinci pada Subbab B.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, pembahasan tegangan utama; Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials.</p>
</details>
<details><summary><h3>B. Batas Lingkaran Mohr untuk Keadaan Tegangan Tiga Sumbu Penuh: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pemeriksa mengenali respons fisik yang berpotensi merusak sebelum menetapkan batas penerimaan.</p>
<h4>Poin bahasan</h4><ul><li>Tarik utama berlebih dapat memicu retak atau pemisahan pada material yang rentan terhadap tarik.</li><li>Geser berlebih dapat menyebabkan deformasi geser permanen atau kerusakan sambungan, bergantung pada material.</li><li>Tekanan utama negatif yang besar menuntut pemeriksaan kestabilan bentuk, terutama pada elemen ramping atau.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah bentuk kehilangan fungsi yang ditentukan oleh material, geometri, sambungan, lingkungan, dan pola pembebanan; lingkaran Mohr hanya membantu mengidentifikasi besaran tegangan terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari tegangan utama terurut, τmaks,3D=(σ1−σ3)/2. Lingkaran terbesar menghubungkan σ1 dan σ3; dua lingkaran lain menghubungkan pasangan σ1-σ2 dan σ2-σ3.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σ1=90 MPa, σ2=10 MPa, σ3=−50 MPa, lingkaran terbesar memiliki τmaks=(90−(−50))/2=70 MPa, sedangkan jari-jari pasangan σ1-σ2 adalah 40 MPa. Latihan: tentukan lingkaran terbesar bila σ1=75 MPa dan σ3=−15 MPa (kunci: jari-jari 45 MPa).</p>
<h4>Batas Cakupan</h4><p>Besaran utama tidak dengan sendirinya meramalkan retak, tekuk, atau kerusakan lelah; mekanisme tersebut memerlukan data serta metode pemeriksaan.</p>
<h4>Keterkaitan</h4><p>Daftar mode yang relevan mengarahkan spesifikasi katalog dan persyaratan inspeksi pada Subbab C.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials, bagian tegangan utama dan tegangan geser; Hibbeler, Mechanics of Materials.</p>
</details>
<details><summary><h3>C. Batas Lingkaran Mohr untuk Keadaan Tegangan Tiga Sumbu Penuh: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan hasil analisis tegangan menjadi persyaratan pembelian komponen yang dapat diverifikasi.</p>
<h4>Poin bahasan</h4><ul><li>Catat mutu bahan, rentang temperatur, ukuran, kondisi perlakuan, serta standar produk yang tercantum dalam.</li><li>Pastikan data izin pabrikan sesuai jenis tegangan yang dihitung; kekuatan tarik nominal tidak otomatis.</li><li>Periksa pula tekanan kerja, toleransi dimensi, sambungan, dan ketentuan sertifikat material.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan katalog adalah pencocokan kebutuhan rancangan dengan kapasitas komponen yang dinyatakan pabrikan pada kondisi dan batas penggunaan tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bejana silinder tipis, σh=pr/t dan σl=pr/(2t). Nilai tersebut menjadi input tegangan bidang; keadaan tiga sumbu setempat tetap perlu dianalisis bila terdapat beban tambahan atau kondisi pengekangan.</p>
<h4>Contoh &amp; latihan</h4><p>Silinder dengan p=2 MPa, r=200 mm, t=8 mm menghasilkan σh=50 MPa dan σl=25 MPa. Jika katalog mencantumkan batas izin 80 MPa untuk keadaan yang sesuai, rasio batas terhadap hoop adalah 80/50=1,60. Latihan: hitung σh saat r=150 mm dengan p dan t sama (kunci: 37,5 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus dinding tipis mengasumsikan dinding jauh lebih tipis daripada jari-jari dan tidak mencakup detail lokal, seperti nosel atau diskontinuitas.</p>
<h4>Keterkaitan</h4><p>Sesudah opsi katalog disaring, verifikasi independen terhadap perhitungan dilakukan melalui langkah Subbab D.</p>
<p><strong>Sumber:</strong> Engineering LibreTexts, Thin-Walled Pressure Vessels; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details><summary><h3>D. Batas Lingkaran Mohr untuk Keadaan Tegangan Tiga Sumbu Penuh: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan pemeriksaan numerik mandiri untuk mendeteksi kesalahan transformasi atau pengurutan tegangan utama.</p>
<h4>Poin bahasan</h4><ul><li>Periksa simetri tensor tegangan dan konsistensi satuan sebelum menghitung nilai eigen.</li><li>Bandingkan hasil perangkat lunak atau tabel dengan reduksi kasus sederhana yang dapat dihitung langsung.</li><li>Verifikasi bahwa lingkaran terbesar memakai tegangan utama paling tinggi dan paling rendah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah penghitungan kedua dengan jalur atau representasi berbeda untuk menguji kewajaran hasil, bukan sekadar mengulang operasi yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan bidang, C=(σx+σy)/2, R=√[((σx−σy)/2)²+τxy²], σ1,2=C±R, dan τmaks,inplane=R. Untuk keadaan tiga dimensi, hitung tiga tegangan utama, lalu gunakan τmaks,3D=(σ1−σ3)/2 setelah pengurutan.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σx=80 MPa, σy=20 MPa, τxy=30 MPa. C=50 MPa dan R=√(30²+30²)=42,43 MPa, sehingga σ1=92,43 MPa dan σ2=7,57 MPa. Latihan: tentukan τmaks,inplane (kunci: 42,43 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan tegangan bidang tidak menggantikan eigenanalisis tensor umum jika τxz atau τyz tidak nol.</p>
<h4>Keterkaitan</h4><p>Ketidaksesuaian yang terdeteksi harus ditelusuri sebelum toleransi bengkel dan keputusan desain ditetapkan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, transformasi tegangan; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details><summary><h3>E. Batas Lingkaran Mohr untuk Keadaan Tegangan Tiga Sumbu Penuh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kekeliruan antara hasil analisis ideal dan keadaan komponen yang benar-benar dibuat atau dirakit.</p>
<h4>Poin bahasan</h4><ul><li>Mencampur MPa dengan Pa atau milimeter dengan meter mengubah hasil secara drastis.</li><li>Mengabaikan tanda tekan dapat membuat urutan tegangan utama dan lingkaran terbesar keliru.</li><li>Menganggap tegangan nominal mencakup takik, permukaan kasar, atau ketidakselarasan sambungan dapat meremehkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan prosedur, pengukuran, atau interpretasi yang membuat hasil hitung tidak mewakili kondisi komponen aktual.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk audit hasil, bandingkan τmaks,3D=(σ1−σ3)/2 dengan setengah rentang tegangan utama. Selisih yang tidak nol menandakan kesalahan aritmetika, pengurutan, atau pemakaian satuan.</p>
<h4>Contoh &amp; latihan</h4><p>Bila σ1=60 MPa dan σ3=−40 MPa, rentangnya 100 MPa sehingga τmaks=50 MPa. Jika lembar kerja memberi 10 MPa, periksa tanda σ3 dan faktor pembagi. Latihan: hitung τmaks untuk σ1=45 MPa dan σ3=−25 MPa (kunci: 35 MPa).</p>
<h4>Batas Cakupan</h4><p>Inspeksi dimensi dan mutu pengerjaan tetap diperlukan; hitungan tidak dapat memastikan kondisi permukaan atau mutu las secara langsung.</p>
<h4>Keterkaitan</h4><p>Temuan bengkel harus dicatat sebagai masukan revisi asumsi, lalu dipertimbangkan dalam keputusan akhir di Subbab F.</p>
<p><strong>Sumber:</strong> Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials; prosedur inspeksi dan standar produk yang berlaku.</p>
</details>
<details><summary><h3>F. Batas Lingkaran Mohr untuk Keadaan Tegangan Tiga Sumbu Penuh: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun keputusan yang dapat diaudit dengan mengaitkan hasil tegangan, kriteria, dan batas penggunaan komponen.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan pilihan komponen beserta mutu bahan dan kondisi kerja yang menjadi dasar keputusan.</li><li>Lampirkan tegangan utama, besaran pembatas, batas izin, serta rasio pemanfaatan yang relevan.</li><li>Sebutkan asumsi yang belum terverifikasi dan tindakan tindak lanjutnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah rekomendasi teknis terdokumentasi untuk menerima, mengubah, atau menolak rancangan berdasarkan kriteria yang disepakati.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio pemanfaatan U=Q/Qizin, dengan Q besaran pemeriksaan yang sesuai. Penerimaan mensyaratkan U≤1 untuk setiap batas wajib; bila memakai faktor keamanan, definisikan n=Qizin/Q secara konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Komponen dengan τmaks=45 MPa dan τizin=75 MPa memiliki U=0,60 serta n=1,67. Jika kriteria proyek mensyaratkan U≤0,80, pemeriksaan geser ini lolos. Latihan: untuk Q=64 MPa dan Qizin=80 MPa, hitung U (kunci: 0,80).</p>
<h4>Batas Cakupan</h4><p>Kelulusan satu pemeriksaan tidak membuktikan semua persyaratan desain terpenuhi; evaluasi tekanan, sambungan, kelelahan, dan inspeksi dapat tetap.</p>
<h4>Keterkaitan</h4><p>Keputusan hanya dapat ditinjau ulang secara konsisten bila lambang, satuan, dan konvensi pada Subbab G digunakan seragam.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; spesifikasi desain dan katalog pabrikan yang berlaku untuk komponen terpilih.</p>
</details>
<details><summary><h3>G. Batas Lingkaran Mohr untuk Keadaan Tegangan Tiga Sumbu Penuh: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan penulisan variabel agar diagram, hitungan, dan dokumen produksi dapat dibaca tanpa ambiguitas.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan σ untuk tegangan normal dan τ untuk tegangan geser; indeks menunjukkan arah bidang atau sumbu terkait.</li><li>Tegangan utama ditulis σ1, σ2, σ3 dan diurutkan dari terbesar ke terkecil secara aljabar.</li><li>Cantumkan satuan pada data masukan, hasil antara, tabel, dan gambar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi adalah sistem lambang dan indeks yang menghubungkan besaran mekanika dengan komponen tensor serta sumbu koordinat yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>C=(σx+σy)/2 dan R=√[((σx−σy)/2)²+τxy²) untuk tegangan bidang; σ1,2=C±R. Gunakan MPa untuk tegangan, N untuk gaya, mm untuk panjang, dan MPa setara N/mm².</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx=40 MPa, σy=10 MPa, τxy=15 MPa, C=25 MPa dan R=√(15²+15²)=21,21 MPa. Maka σ1=46,21 MPa serta σ2=3,79 MPa. Latihan: tentukan C jika σx=30 MPa dan σy=−10 MPa (kunci: 10 MPa).</p>
<h4>Batas Cakupan</h4><p>Konvensi tanda harus dicatat karena perangkat lunak, standar, atau gambar pabrikan dapat memakai orientasi sumbu berbeda.</p>
<h4>Keterkaitan</h4><p>Notasi seragam menutup rantai dokumentasi dari pemeriksaan batas pada Subbab A hingga keputusan teknis Subbab F.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials, notasi dan transformasi tegangan.</p>
</details>
</details>