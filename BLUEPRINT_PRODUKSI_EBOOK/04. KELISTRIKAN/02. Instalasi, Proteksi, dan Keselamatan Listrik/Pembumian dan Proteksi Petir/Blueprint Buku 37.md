<h1>Surge Protection Device (SPD): Tipe 1, 2, dan 3</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas fenomena tegangan lebih transien dan gelombang surja (10/350, 8/20, dan 1,2/50 mikrodetik), standar produk dan aplikasi IEC 61643-11/12/21, parameter kunci (Uc, Up, Iimp, In, Imax, Ifi, ISCCR, TOV), koordinasi energi SPD Tipe 1/2/3, konfigurasi TN/TT/IT, aturan kabel 0,5 meter, proteksi cadangan (fuse/SCB), proteksi surja DC PV dan jalur data, hingga instalasi, inspeksi, dan audit proyek menurut IEC 60364-4-44, IEC 60364-5-53, IEC 62305-4, dan SNI 0225:2011/2020 (PUIL). Tidak mengulang perancangan LPS eksternal (dibahas pada Buku 36).</p>

<h2>Daftar Sumber Utama</h2>
<ul>
  <li><strong>IEC 61643-11 / 61643-12 / 61643-21:</strong> International Electrotechnical Commission, <em>Low-voltage surge protective devices — Performance, selection/application, and telecom/signalling networks</em>. <a href="https://webstore.iec.ch/en/publication/5687">IEC Webstore IEC 61643-11</a></li>
  <li><strong>IEC 60364-4-44 &amp; IEC 60364-5-53:</strong> International Electrotechnical Commission, <em>Protection against voltage disturbances &amp; Selection and erection of SPDs</em>. <a href="https://webstore.iec.ch/en/publication/1884">IEC Webstore</a></li>
  <li><strong>IEC 62305-4:</strong> International Electrotechnical Commission, <em>Protection against lightning — Electrical and electronic systems within structures</em>. <a href="https://webstore.iec.ch/en/publication/6794">IEC Webstore IEC 62305-4</a></li>
  <li><strong>IEC 60664-1:</strong> International Electrotechnical Commission, <em>Insulation coordination for equipment within low-voltage supply systems</em> (kategori tegangan lebih I–IV). <a href="https://webstore.iec.ch/en/publication/59671">IEC Webstore IEC 60664-1</a></li>
  <li><strong>IEC 60364-7-710:</strong> International Electrotechnical Commission, <em>Requirements for special installations or locations — Medical locations</em>. <a href="https://webstore.iec.ch/en/publication/61802">IEC Webstore IEC 60364-7-710</a></li>
  <li><strong>SNI 0225:2011 (PUIL 2011 + Amd 1:2013) &amp; SNI 0225:2020 (PUIL 2020 / Permen ESDM No. 7 Tahun 2021):</strong> Badan Standardisasi Nasional (BSN) / Kementerian ESDM RI, <em>Persyaratan Umum Instalasi Listrik</em>. <a href="https://peraturan.bpk.go.id/Details/180040/permen-esdm-no-7-tahun-2021">JDIH BPK</a></li>
</ul>

<h2>Daftar Bab Buku 37</h2>
<ul>
  <li>Bab 1: Dasar Tegangan Lebih Transien dan Fenomena Surja</li>
  <li>Bab 2: Standar SPD: IEC 61643-11, IEC 61643-12, dan PUIL</li>
  <li>Bab 3: Parameter Kunci Pada Datasheet SPD</li>
  <li>Bab 4: Komponen Internal SPD: MOV, GDT, Spark Gap, dan TVS</li>
  <li>Bab 5: SPD Tipe 1 (Kelas I): Proteksi Arus Petir Langsung</li>
  <li>Bab 6: SPD Tipe 2 (Kelas II): Proteksi Surja Tidak Langsung dan Switching</li>
  <li>Bab 7: SPD Tipe 3 (Kelas III): Proteksi Halus Titik Beban</li>
  <li>Bab 8: Koordinasi Energi Antar Tingkat SPD (Cascade Protection)</li>
  <li>Bab 9: Pemilihan SPD Berdasarkan Sistem Pembumian TN, TT, dan IT</li>
  <li>Bab 10: Panjang Kabel Sambungan, Induktansi, dan Aturan 0,5 Meter</li>
  <li>Bab 11: Proteksi Cadangan (Backup Protection / Fuses &amp; MCB)</li>
  <li>Bab 12: SPD untuk Sistem Tenaga Surya PV dan Arus Searah (DC)</li>
  <li>Bab 13: SPD untuk Jaringan Data, Telekomunikasi, dan Sinyal Kontrol</li>
  <li>Bab 14: Proteksi Surja Fasilitas Khusus: Data Center, Medis, dan EV</li>
  <li>Bab 15: Pemasangan Fisik, Routing Kabel, dan Pemisahan Jalur</li>
  <li>Bab 16: Inspeksi, Pemantauan Status, dan Pemeliharaan SPD</li>
  <li>Bab 17: Kesalahan Umum Instalasi SPD dan Diagnosis Kegagalan</li>
  <li>Bab 18: Studi Kasus Desain Koordinasi SPD Terpadu &amp; Dokumen Proyek</li>
</ul>

<details>
<summary><h2>Bab 1: Dasar Tegangan Lebih Transien dan Fenomena Surja</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan asal, bentuk, jalur kopling, dampak, dan koordinasi tegangan lebih transien sebagai dasar pemilihan SPD.</p>

<details><summary><h3>A. Sumber tegangan lebih transien: petir langsung, induksi, dan switching beban</h3></summary>
<p><strong>Brief:</strong> Tegangan lebih transien dapat berasal dari petir maupun perubahan cepat pada rangkaian listrik.</p>
<h4>Tujuan</h4><p>Membedakan sumber surja utama dan memahami cara sumber tersebut memengaruhi instalasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Sambaran petir langsung pada instalasi atau saluran dapat memasukkan arus surja besar ke sistem dan struktur yang terhubung. (Sumber: IEC 62305-4).</li>
<li>Petir di sekitar instalasi dapat menimbulkan tegangan induksi pada penghantar tanpa sambaran langsung ke penghantar tersebut. (Sumber: IEC 62305-4).</li>
<li>Penyakelaran beban induktif atau kapasitif dapat menghasilkan transien akibat perubahan arus atau tegangan yang cepat. (Sumber: IEC 60364-4-44).</li>
<li>Penilaian risiko perlu mempertimbangkan sumber surja, jalur masuk, dan karakteristik instalasi yang dilindungi. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan lebih transien adalah kenaikan tegangan yang berlangsung singkat; $U$ menyatakan tegangan dan $I$ menyatakan arus surja.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan sumber dan impedansi sederhana, $U=IZ$. Prosedur awal ialah mengidentifikasi sumber, jalur masuk, penghantar yang terpapar, dan peralatan yang harus dilindungi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: arus surja hipotetis $2{,}4\ \text{kA}$ melewati impedansi ekuivalen $0{,}8\ \Omega$; $U=IZ=2.400\ \text{A}\times0{,}8\ \Omega=1.920\ \text{V}=1{,}92\ \text{kV}$. Latihan 1.1: Jelaskan perbedaan jalur masuk surja akibat sambaran langsung dan induksi petir pada saluran daya.</p>
<h4>Batas Cakupan</h4><p>Uraian ini tidak menghitung probabilitas sambaran atau menggantikan kajian risiko proteksi petir untuk lokasi tertentu.</p>
<h4>Keterkaitan</h4><p>Sumber surja menentukan bentuk gelombang dan tingkat paparan yang perlu dipertimbangkan saat merancang koordinasi SPD.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua tegangan lebih transien berasal dari petir, padahal penyakelaran beban juga dapat menjadi sumbernya.</p>
</details>

<details><summary><h3>B. Bentuk gelombang standar 10/350 mikrodetik vs 8/20 mikrodetik vs 1,2/50 mikrodetik</h3></summary>
<p><strong>Brief:</strong> Bentuk gelombang standar membantu menjelaskan karakter uji surja, tetapi tidak boleh dianggap saling dapat dipertukarkan.</p>
<h4>Tujuan</h4><p>Membedakan gelombang arus surja dan tegangan surja serta memahami fungsi umum bentuknya.</p>
<h4>Poin bahasan</h4><ul>
<li>Gelombang arus 10/350 mikrodetik digunakan dalam konteks pengujian arus petir untuk SPD Tipe 1. (Sumber: IEC 61643-11).</li>
<li>Gelombang arus 8/20 mikrodetik digunakan dalam pengujian SPD untuk menggambarkan arus surja yang berdurasi lebih singkat. (Sumber: IEC 61643-11).</li>
<li>Gelombang tegangan 1,2/50 mikrodetik merupakan bentuk gelombang tegangan yang digunakan dalam pengujian surja. (Sumber: IEC 61643-11).</li>
<li>Pemilihan SPD dan interpretasi uji perlu mengacu pada kelas uji, parameter, dan penerapan yang ditetapkan dalam standar terkait. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Notasi $10/350$ dan $8/20$ menyatakan parameter waktu gelombang arus, sedangkan $1{,}2/50$ menyatakan parameter waktu gelombang tegangan; angka dinyatakan dalam mikrodetik.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbandingan durasi ekor yang dinyatakan pada notasi arus dapat dihitung sebagai $r=350/20$. Sebelum membandingkan, pastikan besaran yang diuji sama: arus dengan arus atau tegangan dengan tegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: perbandingan angka durasi ekor $350\ \mu\text{s}$ dan $20\ \mu\text{s}$ ialah $r=350/20=17{,}5$; nilai ini hanya membandingkan parameter waktu tersebut, bukan energi atau tingkat bahaya secara langsung. Latihan 1.2: Sebutkan mana dari notasi 10/350, 8/20, dan 1,2/50 yang merujuk pada gelombang tegangan.</p>
<h4>Batas Cakupan</h4><p>Notasi ringkas tidak memuat seluruh parameter gelombang, toleransi, rangkaian uji, atau kriteria kelulusan.</p>
<h4>Keterkaitan</h4><p>Karakter gelombang berkaitan dengan kemampuan uji SPD dan penentuan koordinasi antartingkat proteksi.</p>
<h4>Kesalahan umum</h4><p>Menganggap 10/350 dan 8/20 sebagai gelombang yang setara atau menafsirkan 1,2/50 sebagai gelombang arus.</p>
</details>

<details><summary><h3>C. Mekanisme kopling galvanik, induktif, dan kapasitif ke jaringan daya</h3></summary>
<p><strong>Brief:</strong> Surja dapat mencapai jaringan daya melalui hubungan konduktif maupun kopling medan listrik dan magnet.</p>
<h4>Tujuan</h4><p>Mengenali tiga mekanisme kopling dan menghubungkannya dengan jalur masuk gangguan.</p>
<h4>Poin bahasan</h4><ul>
<li>Kopling galvanik terjadi melalui hubungan konduktif atau impedansi bersama antara jalur surja dan rangkaian yang terpengaruh. (Sumber: IEC 62305-4).</li>
<li>Kopling induktif timbul ketika perubahan arus membangkitkan medan magnet yang menginduksi tegangan pada loop penghantar di dekatnya. (Sumber: IEC 62305-4).</li>
<li>Kopling kapasitif terjadi melalui medan listrik antara penghantar yang memiliki kapasitansi parasit. (Sumber: IEC 62305-4).</li>
<li>Penataan kabel, pembumian, ikatan ekuipotensial, dan pemilihan SPD perlu dipertimbangkan bersama sebagai langkah pengurangan gangguan. (Sumber: IEC 60364-5-53).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kopling adalah pemindahan gangguan antarrangkaian; $C$ menyatakan kapasitansi, $i$ arus, dan $v$ tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Arus kapasitif sesaat dapat diperkirakan dengan $i=C\,dv/dt$. Evaluasi lapangan dimulai dengan menelusuri hubungan konduktif, luas loop, kedekatan penghantar, dan lintasan pembumian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika kapasitansi parasit $220\ \text{pF}$ mengalami perubahan tegangan $2.000\ \text{V}$ dalam $1\ \mu\text{s}$, maka $i=C\,dv/dt=220\times10^{-12}\times(2.000/10^{-6})=0{,}44\ \text{A}$. Latihan 1.3: Tentukan mekanisme kopling yang paling mungkin ketika tegangan muncul pada kabel berdekatan akibat perubahan cepat arus pada penghantar lain.</p>
<h4>Batas Cakupan</h4><p>Model sederhana ini tidak menghitung distribusi medan, impedansi frekuensi tinggi, atau geometri instalasi secara rinci.</p>
<h4>Keterkaitan</h4><p>Pengenalan jalur kopling membantu menentukan lokasi pemasangan SPD dan kebutuhan penataan kabel serta ikatan ekuipotensial.</p>
<h4>Kesalahan umum</h4><p>Menganggap SPD saja menghilangkan semua gangguan tanpa memperhatikan jalur kopling dan instalasi penghantar.</p>
</details>

<details><summary><h3>D. Dampak kerusakan insulasi, semikonduktor, dan downtime sistem kritis</h3></summary>
<p><strong>Brief:</strong> Tegangan lebih transien dapat merusak komponen secara langsung maupun mengganggu kontinuitas layanan.</p>
<h4>Tujuan</h4><p>Menjelaskan dampak surja pada isolasi, perangkat elektronik, dan operasi sistem.</p>
<h4>Poin bahasan</h4><ul>
<li>Tegangan transien yang melampaui ketahanan isolasi dapat memicu tembus listrik, pelacakan, atau penuaan isolasi. (Sumber: IEC 60364-4-44).</li>
<li>Semikonduktor dan rangkaian masukan elektronik dapat rusak atau mengalami gangguan fungsi saat menerima tegangan atau arus di luar ketahanannya. (Sumber: IEC 61643-21).</li>
<li>Kerusakan perangkat atau aktivasi proteksi dapat menghentikan layanan sistem kritis dan menimbulkan waktu pemulihan. (Sumber: IEC 62305-4).</li>
<li>Proteksi perlu mempertimbangkan peralatan, saluran yang terhubung, dan koordinasi tindakan pengurangan risiko. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Downtime adalah periode layanan tidak tersedia; $E$ menyatakan energi yang diterima komponen, sedangkan $R$ menyatakan resistansi ekuivalen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan tegangan konstan pada resistansi, energi selama waktu $t$ adalah $E=V^2t/R$. Persamaan ini hanya perkiraan energi disipasi dan bukan model lengkap kerusakan semikonduktor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tegangan hipotetis $600\ \text{V}$ selama $10\ \mu\text{s}$ pada resistansi ekuivalen $1.200\ \Omega$ menghasilkan $E=600^2\times10\times10^{-6}/1.200=360.000\times0{,}00001/1.200=3{,}6/1.200=0{,}003\ \text{J}$. Latihan 1.4: Sebutkan dua dampak yang berbeda dari surja pada peralatan elektronik dan operasi sistem kritis.</p>
<h4>Batas Cakupan</h4><p>Perhitungan energi contoh tidak memprediksi ambang kerusakan, yang bergantung pada konstruksi dan kondisi komponen.</p>
<h4>Keterkaitan</h4><p>Penilaian dampak membantu menetapkan prioritas proteksi dan kebutuhan koordinasi SPD pada sistem yang menuntut kontinuitas layanan.</p>
<h4>Kesalahan umum</h4><p>Menganggap tidak adanya kerusakan yang terlihat berarti tidak terjadi degradasi atau gangguan layanan akibat surja.</p>
</details>

<details><summary><h3>E. Konsep koordinasi insulasi menurut IEC 60664-1 dan kategori tegangan lebih</h3></summary>
<p><strong>Brief:</strong> Koordinasi insulasi menyesuaikan ketahanan isolasi peralatan dengan tegangan lebih yang mungkin terjadi pada titik pemasangannya.</p>
<h4>Tujuan</h4><p>Memahami hubungan antara kategori tegangan lebih, tingkat ketahanan impuls, dan proteksi yang direncanakan.</p>
<h4>Poin bahasan</h4><ul>
<li>IEC 60664-1 membahas koordinasi insulasi pada sistem tegangan rendah dengan mempertimbangkan tegangan kerja, kondisi lingkungan, dan ketahanan isolasi.</li>
<li>Kategori tegangan lebih I, II, III, dan IV mengelompokkan kondisi transien berdasarkan posisi serta karakteristik peralatan dalam instalasi.</li>
<li>Pemilihan tingkat ketahanan impuls perlu sesuai dengan kategori peralatan dan kondisi instalasi yang berlaku.</li>
<li>SPD dipilih dan dikoordinasikan dengan instalasi serta perlindungan peralatan berdasarkan kondisi penggunaan yang ditetapkan. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Koordinasi insulasi adalah pencocokan ketahanan isolasi dengan tegangan lebih yang diantisipasi; $U_\text{imp}$ menyatakan tegangan ketahanan impuls peralatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemeriksaan konseptual margin dapat ditulis $\Delta U=U_\text{imp}-U_\text{paparan}$. Prosedur desain harus merujuk pada IEC 60664-1 dan standar instalasi yang sesuai untuk menentukan parameter serta jarak isolasi yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika peralatan hipotetis memiliki $U_\text{imp}=4{,}0\ \text{kV}$ dan tegangan paparan yang diperkirakan $2{,}5\ \text{kV}$, maka $\Delta U=4{,}0-2{,}5=1{,}5\ \text{kV}$; perbandingan ini belum membuktikan kepatuhan desain. Latihan 1.5: Jelaskan mengapa kategori tegangan lebih harus ditetapkan berdasarkan posisi peralatan dalam instalasi.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak memberikan tabel nilai ketahanan impuls atau jarak bebas; nilai desain wajib diverifikasi pada edisi standar yang berlaku.</p>
<h4>Keterkaitan</h4><p>Koordinasi insulasi menjadi dasar untuk menilai tingkat proteksi yang diperlukan dan mengintegrasikan SPD dengan ketahanan peralatan.</p>
<h4>Kesalahan umum</h4><p>Menyamakan kategori tegangan lebih dengan tipe SPD, padahal keduanya mengelompokkan aspek yang berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Standar SPD: IEC 61643-11, IEC 61643-12, dan PUIL</h2></summary>
<p><strong>Catatan:</strong> Gunakan edisi standar yang berlaku di proyek dan periksa naskah resminya untuk persyaratan lengkap.</p>

<details><summary><h3>A. Perbedaan ruang lingkup standar produk (IEC 61643-11) dan aplikasi (61643-12)</h3></summary>
<p><strong>Brief:</strong> Standar produk menilai karakteristik dan kinerja SPD, sedangkan standar aplikasi membantu memilih serta memasangnya pada sistem tenaga.</p>
<h4>Tujuan</h4><p>Membedakan persyaratan yang melekat pada perangkat dari panduan penerapannya di instalasi.</p>
<h4>Poin bahasan</h4><ul>
<li>IEC 61643-11 menetapkan persyaratan dan metode pengujian SPD yang terhubung ke sistem tenaga AC tegangan rendah, termasuk karakteristik keselamatannya. (Sumber: IEC 61643-11).</li>
<li>IEC 61643-12 membahas prinsip pemilihan dan penerapan SPD pada sistem tenaga AC dengan mempertimbangkan instalasi, tegangan lebih, dan koordinasi perlindungan. (Sumber: IEC 61643-12).</li>
<li>Penandaan serta hasil uji produk tidak dengan sendirinya membuktikan bahwa pemilihan SPD sesuai dengan risiko dan konfigurasi instalasi tertentu. (Sumber: IEC 61643-11).</li>
<li>Penerapan perlu menilai parameter sistem, lokasi pemasangan, panjang sambungan, proteksi arus lebih, dan koordinasi antar-SPD. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SPD adalah perangkat untuk membatasi tegangan lebih transien dan mengalihkan arus surja; $U_c$ menyatakan tegangan operasi kontinu maksimum SPD.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sistem satu fase, periksa hubungan $U_0 \leq U_c$ sebagai pemeriksaan dasar kesesuaian tegangan operasi, lalu cocokkan konfigurasi SPD dengan susunan penghantar dan pembumian; ketentuan pemilihan lengkap mengikuti standar dan data produk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem memiliki tegangan fase-netral 230 V dan SPD ber-$U_c$ 275 V; selisihnya $275-230=45$ V, sehingga tegangan nominal berada di bawah $U_c$ sebesar 45 V, tetapi pemeriksaan ini saja belum menetapkan kesesuaian seluruh instalasi. Latihan 2.1: Tentukan selisih antara tegangan fase-netral 240 V dan $U_c$ 300 V, lalu sebutkan dua pemeriksaan lain sebelum memilih SPD.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menggantikan tabel, prosedur uji, atau persyaratan lengkap dalam teks resmi standar.</p>
<h4>Keterkaitan</h4><p>Perbedaan ruang lingkup ini menjadi dasar untuk membaca persyaratan pemasangan dan pengujian pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Menganggap sertifikat atau kelas uji produk sebagai bukti bahwa SPD otomatis tepat untuk setiap lokasi.</p>
</details>

<details><summary><h3>B. Persyaratan pemasangan SPD dalam IEC 60364-4-44 dan 60364-5-53</h3></summary>
<p><strong>Brief:</strong> Pemasangan SPD ditentukan oleh kebutuhan perlindungan instalasi dan tata cara pemilihan, sambungan, serta koordinasinya.</p>
<h4>Tujuan</h4><p>Menjelaskan peran standar instalasi dalam menentukan kebutuhan dan cara memasang SPD.</p>
<h4>Poin bahasan</h4><ul>
<li>IEC 60364-4-44 membahas perlindungan instalasi terhadap gangguan tegangan, termasuk pertimbangan tegangan lebih transien dan kebutuhan penggunaan SPD. (Sumber: IEC 60364-4-44).</li>
<li>IEC 60364-5-53 memuat ketentuan pemilihan dan pemasangan perangkat proteksi, termasuk SPD pada bagian yang relevan. (Sumber: IEC 60364-5-53).</li>
<li>Penentuan kebutuhan perlindungan mempertimbangkan jenis suplai, paparan surja, konsekuensi gangguan, dan ketentuan nasional yang berlaku. (Sumber: IEC 60364-4-44).</li>
<li>Rute sambungan SPD dibuat sesingkat dan serendah mungkin impedansinya; perangkat proteksi hulu serta koordinasi SPD harus diperiksa terhadap petunjuk pabrikan. (Sumber: IEC 60364-5-53).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$U_p$ adalah tingkat proteksi tegangan SPD, sedangkan $U_w$ adalah tegangan impuls ketahanan peralatan yang dilindungi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa prinsip koordinasi dasar $U_p \leq U_w$ dengan memperhitungkan jatuh tegangan pada sambungan dan kondisi pemasangan; nilai akhir serta margin yang diperlukan harus ditetapkan menurut standar dan rancangan sistem.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $U_p=1{,}2$ kV dan $U_w=2{,}5$ kV, selisih nominalnya $2{,}5-1{,}2=1{,}3$ kV; hasil ini belum memasukkan kenaikan tegangan akibat sambungan. Latihan 2.2: Untuk $U_p=1{,}5$ kV dan $U_w=2{,}0$ kV, hitung selisih nominal dan jelaskan mengapa panjang sambungan tetap perlu diperiksa.</p>
<h4>Batas Cakupan</h4><p>Persamaan perbandingan tegangan adalah pemeriksaan konsep, bukan pengganti seluruh ketentuan instalasi atau koordinasi.</p>
<h4>Keterkaitan</h4><p>Pemasangan yang benar harus didasarkan pada kemampuan SPD yang dibuktikan melalui pengujian produk.</p>
<h4>Kesalahan umum</h4><p>Memilih SPD hanya berdasarkan $U_p$ tanpa memeriksa sistem pembumian, sambungan, dan perangkat proteksi hulu.</p>
</details>

<details><summary><h3>C. Klasifikasi pengujian Kelas I, Kelas II, dan Kelas III menurut IEC 61643-11</h3></summary>
<p><strong>Brief:</strong> Kelas pengujian menunjukkan jenis uji yang dijalani SPD, bukan urutan mutu yang berlaku universal.</p>
<h4>Tujuan</h4><p>Menghubungkan kelas uji SPD dengan bentuk gelombang dan besaran surja yang digunakan untuk menilai kinerjanya.</p>
<h4>Poin bahasan</h4><ul>
<li>Uji Kelas I menggunakan arus impuls dengan bentuk gelombang 10/350 μs untuk menilai kemampuan SPD menghadapi arus impuls yang ditetapkan. (Sumber: IEC 61643-11).</li>
<li>Uji Kelas II menggunakan arus impuls bentuk 8/20 μs dan mencakup penilaian kemampuan SPD terhadap surja yang ditentukan untuk kelas tersebut. (Sumber: IEC 61643-11).</li>
<li>Uji Kelas III menggunakan generator gelombang kombinasi, yang menguji respons SPD terhadap tegangan impuls 1,2/50 μs dan arus hubung singkat 8/20 μs. (Sumber: IEC 61643-11).</li>
<li>Pemilihan jenis uji yang relevan harus mengikuti lokasi, paparan surja, koordinasi, dan karakteristik sistem, bukan anggapan bahwa satu kelas selalu lebih baik. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Notasi 10/350 μs, 8/20 μs, dan 1,2/50 μs menyatakan parameter waktu gelombang impuls; $I_{\mathrm{imp}}$ lazim digunakan untuk arus impuls uji Kelas I.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menghitung muatan dari arus konstan saja berlaku $Q=I t$, tetapi arus impuls berubah terhadap waktu sehingga muatan aktual dihitung dengan $Q=\int i(t)\,\mathrm{d}t$; bentuk gelombang uji tidak dapat disederhanakan menjadi arus konstan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk perkiraan arus konstan 12 kA selama 10 μs, $Q=12.000\times0{,}000010=0{,}12$ C; ini hanya ilustrasi aritmetika dan bukan muatan gelombang 10/350 μs yang sesungguhnya. Latihan 2.3: Hitung $Q$ untuk arus konstan 8 kA selama 15 μs dan jelaskan batas penggunaan hasil tersebut untuk gelombang impuls.</p>
<h4>Batas Cakupan</h4><p>Nilai dan prosedur uji lengkap, termasuk toleransi serta urutan pengujian, harus diambil dari edisi resmi IEC 61643-11.</p>
<h4>Keterkaitan</h4><p>Kelas uji membantu mengidentifikasi kemampuan yang diuji, lalu hasilnya digunakan dalam pemilihan SPD untuk instalasi dan LPZ yang sesuai.</p>
<h4>Kesalahan umum</h4><p>Menyamakan angka kelas uji dengan peringkat mutu sederhana atau menganggap Kelas III menggantikan perlindungan hulu.</p>
</details>

<details><summary><h3>D. Ketentuan perlindungan surja dalam SNI 0225:2011 dan PUIL 2020</h3></summary>
<p><strong>Brief:</strong> PUIL menjadi rujukan instalasi nasional, tetapi edisi dan ketentuan yang berlaku harus ditentukan sebelum merancang perlindungan surja.</p>
<h4>Tujuan</h4><p>Menempatkan ketentuan PUIL 2011 dan PUIL 2020 dalam proses penentuan serta pemasangan SPD.</p>
<h4>Poin bahasan</h4><ul>
<li>SNI 0225:2011, yang dikenal sebagai PUIL 2011 beserta Amd 1:2013, perlu dibaca sebagai dokumen edisi tertentu, bukan disamakan otomatis dengan edisi 2020. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
<li>SNI 0225:2020 merupakan edisi PUIL 2020; perancang perlu memastikan bagian dan ketentuan yang relevan untuk instalasi yang dikerjakan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Perlindungan surja perlu diselaraskan dengan persyaratan instalasi, sistem pembumian, karakteristik peralatan, dan standar produk SPD yang digunakan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Untuk proyek tertentu, persyaratan kontrak, regulasi, tanggal penerapan, dan ketentuan otoritas berwenang perlu diperiksa bersama edisi standar yang dirujuk. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>PUIL adalah Persyaratan Umum Instalasi Listrik Indonesia; SNI 0225:2011 dan SNI 0225:2020 menandai edisi yang berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur praktisnya adalah mengidentifikasi edisi yang mengikat, menemukan bagian perlindungan surja, lalu memeriksa kesesuaian perangkat dan pemasangan; tidak ada satu rumus numerik yang menggantikan pembacaan persyaratan tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah dokumen proyek mengutip PUIL 2011 dan Amd 1:2013, sedangkan spesifikasi perangkat mencantumkan kepatuhan pada IEC 61643-11 edisi 2011; terdapat dua rujukan edisi yang harus diverifikasi, sehingga kesimpulan kesesuaian tidak dapat dibuat hanya dari tahun pada label. Latihan 2.4: Buat daftar tiga dokumen yang perlu diperiksa sebelum menetapkan edisi PUIL yang berlaku untuk proyek instalasi baru.</p>
<h4>Batas Cakupan</h4><p>Ringkasan ini tidak menyatakan nomor pasal atau menafsirkan kesesuaian proyek tanpa pemeriksaan naskah resmi.</p>
<h4>Keterkaitan</h4><p>Ketentuan PUIL perlu diterapkan bersama standar IEC produk dan instalasi sesuai dasar hukum serta spesifikasi proyek.</p>
<h4>Kesalahan umum</h4><p>Mengutip ketentuan dari edisi berbeda seolah-olah nomor pasal dan redaksinya identik.</p>
</details>

<details><summary><h3>E. Keterkaitan SPD dengan zona proteksi petir LPZ 0A, 0B, 1, dan 2</h3></summary>
<p><strong>Brief:</strong> Konsep LPZ membagi lingkungan menurut paparan elektromagnetik petir dan membantu merencanakan batas perlindungan.</p>
<h4>Tujuan</h4><p>Menjelaskan hubungan antara lokasi SPD, perubahan tingkat paparan surja, dan perlindungan peralatan di berbagai LPZ.</p>
<h4>Poin bahasan</h4><ul>
<li>LPZ 0A merupakan zona dengan ancaman sambaran langsung dan medan elektromagnetik petir penuh; arus petir dapat memasuki instalasi melalui jalur terkait. (Sumber: IEC 62305-4).</li>
<li>LPZ 0B terlindung dari sambaran langsung, tetapi dapat terpapar medan elektromagnetik petir penuh dan arus surja yang masuk melalui penghantar. (Sumber: IEC 62305-4).</li>
<li>Di batas zona, tindakan proteksi yang sesuai dapat mencakup ikatan ekuipotensial dan SPD yang dipilih menurut arus surja serta tingkat perlindungan yang diperlukan. (Sumber: IEC 62305-4).</li>
<li>LPZ 1 dan LPZ 2 adalah zona terlindung dengan paparan elektromagnetik dan surja yang dikurangi bertahap melalui tindakan proteksi serta pembagian zona yang terkoordinasi. (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LPZ adalah Lightning Protection Zone; angka sesudah LPZ menandai zona dengan tingkat paparan yang berbeda, bukan kelas SPD.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pembagian arus surja ideal pada $n$ jalur identik, perkiraan sederhananya $I_{\mathrm{jalur}}=I_{\mathrm{total}}/n$; pembagian nyata bergantung pada impedansi, tata letak, ikatan ekuipotensial, dan sifat impuls.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika arus surja total 24 kA diasumsikan terbagi rata pada 3 jalur identik, maka $24/3=8$ kA per jalur; nilai ini hanya perkiraan ideal, bukan dasar tunggal penentuan rating SPD. Latihan 2.5: Dengan asumsi pembagian rata, hitung arus tiap jalur untuk 36 kA pada 4 jalur dan sebutkan dua faktor yang dapat mengubah pembagian sebenarnya.</p>
<h4>Batas Cakupan</h4><p>Penetapan LPZ dan rancangan proteksi menyeluruh memerlukan penilaian risiko serta kajian sistem sesuai seri IEC 62305.</p>
<h4>Keterkaitan</h4><p>Konsep LPZ menghubungkan lokasi SPD dengan strategi pengurangan surja dan koordinasi perlindungan dari masuknya penghantar hingga peralatan.</p>
<h4>Kesalahan umum</h4><p>Menganggap penomoran LPZ sebagai padanan langsung kelas SPD atau sebagai jaminan bahwa tegangan surja telah hilang.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Parameter Kunci Pada Datasheet SPD</h2></summary>
<p><strong>Catatan:</strong> Nilai pada datasheet harus dinilai sesuai jenis SPD, konfigurasi jaringan, dan kondisi pemasangan yang dinyatakan produsen.</p>

<details><summary><h3>A. Tegangan operasi kontinu maksimum (Uc) dan margin terhadap fluktuasi jaringan</h3></summary>
  <p><strong>Brief:</strong> Uc dipilih agar SPD dapat terhubung terus-menerus tanpa terpicu atau rusak oleh tegangan normal jaringan.</p>
  <h4>Tujuan</h4><p>Menentukan Uc yang sesuai dengan tegangan maksimum berkelanjutan pada tiap mode proteksi dan kondisi sistem.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Uc adalah tegangan efektif maksimum yang boleh diterapkan terus-menerus pada SPD dalam konfigurasi yang ditetapkan, bukan tegangan nominal sistem itu sendiri. (Sumber: IEC 61643-11).</li>
    <li>Pemilihan Uc perlu mempertimbangkan tegangan sistem, toleransi jaringan, pembumian, serta tegangan yang mungkin muncul antara konduktor dan bumi. (Sumber: IEC 61643-12).</li>
    <li>Periksa tegangan pada setiap mode proteksi, misalnya L–N, L–PE, dan N–PE; nilai yang sesuai pada satu mode tidak otomatis sesuai pada mode lain. (Sumber: IEC 60364-5-53).</li>
    <li>Koordinasikan Uc dengan kondisi suplai dan skema instalasi, termasuk kemungkinan tegangan netral terhadap bumi yang tidak normal. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Uc menyatakan tegangan operasi kontinu maksimum SPD untuk mode sambungan tertentu, sedangkan $U_n$ menyatakan tegangan nominal sistem dan bukan pengganti Uc.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jaringan satu fase, tegangan nominal antarkonduktor dapat dinyatakan $U_0=230\ \mathrm{V}$; tentukan tegangan maksimum kontinu pada mode yang dipilih, lalu pastikan nilainya tidak melebihi Uc sesuai data produsen. Margin relatif dapat dihitung sebagai $m=(U_c-U_{\mathrm{kont}})/U_{\mathrm{kont}}\times100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tegangan kontinu maksimum terukur pada mode L–N adalah $253\ \mathrm{V}$ dan Uc SPD $275\ \mathrm{V}$; selisihnya $275-253=22\ \mathrm{V}$, sehingga margin $22/253\times100\%=8{,}695652\ldots\%\approx8{,}70\%$. Latihan 3.1: Jika tegangan kontinu maksimum mode L–N adalah $264\ \mathrm{V}$ dan Uc SPD $300\ \mathrm{V}$, hitung margin relatifnya.</p>
  <h4>Batas Cakupan</h4><p>Contoh margin tidak menggantikan verifikasi toleransi, pembumian, dan ketentuan pemilihan SPD untuk sistem aktual.</p>
  <h4>Keterkaitan</h4><p>Uc harus dibaca bersama Up, karakteristik TOV, dan konfigurasi proteksi yang akan dipasang.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan Uc dengan tegangan nominal jaringan dapat membuat SPD bekerja di luar kondisi kontinu yang diizinkan.</p>
</details>

<details><summary><h3>B. Tingkat proteksi tegangan (Up) dibanding ketahanan impuls peralatan (Uw)</h3></summary>
  <p><strong>Brief:</strong> Up perlu dikoordinasikan dengan ketahanan impuls peralatan, termasuk efek tegangan pada sambungan instalasi.</p>
  <h4>Tujuan</h4><p>Memastikan tegangan yang sampai ke terminal peralatan berada dalam batas koordinasi isolasi yang sesuai.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Up adalah tingkat proteksi tegangan yang dinyatakan untuk SPD berdasarkan kondisi uji dan bukan jaminan bahwa tegangan di terminal beban selalu sama dengan nilai tersebut. (Sumber: IEC 61643-11).</li>
    <li>Uw adalah tegangan tahan impuls yang ditetapkan bagi peralatan; koordinasi proteksi mempertimbangkan hubungan Up, Uw, dan kondisi pemasangan. (Sumber: IEC 60364-4-44).</li>
    <li>Panjang penghantar penghubung dan tata letaknya dapat menambah tegangan pada peralatan saat impuls, sehingga sambungan SPD dibuat sesingkat dan serendah impedansinya. (Sumber: IEC 60364-5-53).</li>
    <li>Koordinasi proteksi pada sistem elektronik perlu mempertimbangkan lokasi SPD, jalur kabel, serta karakteristik port yang dilindungi. (Sumber: IEC 62305-4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Up adalah tingkat proteksi tegangan SPD, sedangkan Uw adalah tegangan tahan impuls peralatan pada kategori dan kondisi yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemeriksaan awal $U_p&lt;U_w$ sebagai penyaringan koordinasi, bukan satu-satunya kriteria penerimaan. Tegangan efektif di peralatan dapat diperkirakan secara konseptual sebagai $U_{\mathrm{peralatan}}\approx U_p+\Delta U_{\mathrm{sambungan}}$ dan harus dinilai terhadap Uw serta panduan instalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SPD memiliki $U_p=1{,}2\ \mathrm{kV}$, sambungan memberi tambahan perkiraan $0{,}3\ \mathrm{kV}$, dan peralatan memiliki $U_w=2{,}5\ \mathrm{kV}$; tegangan perkiraan $1{,}2+0{,}3=1{,}5\ \mathrm{kV}$, masih di bawah Uw dengan selisih $2{,}5-1{,}5=1{,}0\ \mathrm{kV}$. Latihan 3.2: Hitung tegangan perkiraan pada peralatan jika Up $1{,}5\ \mathrm{kV}$ dan tambahan sambungan $0{,}4\ \mathrm{kV}$, lalu bandingkan dengan Uw $2{,}0\ \mathrm{kV}$.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan penjumlahan tidak memodelkan seluruh bentuk gelombang, induktansi sambungan, atau koordinasi antar-SPD.</p>
  <h4>Keterkaitan</h4><p>Penilaian Up–Uw melengkapi pemilihan Uc dan penentuan lokasi SPD dalam sistem proteksi bertingkat.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan Up dan Uw tanpa memeriksa sambungan serta kondisi uji dapat memberi kesan proteksi yang lebih baik daripada kondisi nyata.</p>
</details>

<details><summary><h3>C. Arus impuls (Iimp 10/350) vs arus pelepasan nominal (In) dan maksimum (Imax 8/20)</h3></summary>
  <p><strong>Brief:</strong> Bentuk gelombang dan fungsi rating arus harus dibedakan sebelum membandingkan kemampuan SPD.</p>
  <h4>Tujuan</h4><p>Mencocokkan rating arus SPD dengan tingkat paparan impuls dan peran SPD dalam instalasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Iimp adalah arus impuls dengan bentuk gelombang 10/350 μs yang digunakan untuk menilai kemampuan SPD Tipe 1 menghadapi arus impuls petir. (Sumber: IEC 61643-11).</li>
    <li>In adalah arus pelepasan nominal dengan bentuk gelombang 8/20 μs yang dipakai dalam penilaian SPD, khususnya untuk pengujian operasi berulang yang ditetapkan. (Sumber: IEC 61643-11).</li>
    <li>Imax adalah arus pelepasan maksimum 8/20 μs yang dinyatakan SPD untuk pengujian tertentu; Imax bukan nilai yang dapat disetarakan langsung dengan Iimp. (Sumber: IEC 61643-12).</li>
    <li>Pemilihan rating arus mempertimbangkan lokasi pemasangan dan risiko impuls pada sistem, bukan hanya memilih angka arus terbesar pada datasheet. (Sumber: IEC 62305-4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Iimp, In, dan Imax masing-masing merujuk pada besaran arus dengan bentuk gelombang serta tujuan pengujian yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Muatan arus dapat dihitung sebagai $Q=\int i(t)\,dt$, tetapi nilai Q saja tidak mengubah satu rating bentuk gelombang menjadi rating lain. Cocokkan jenis gelombang, kelas SPD, dan nilai rating yang secara eksplisit dinyatakan produsen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SPD Tipe 1 berlabel $I_{\mathrm{imp}}=12{,}5\ \mathrm{kA}$ per kutub pada gelombang 10/350 μs; untuk empat kutub dengan rating sama, jumlah aritmetis rating per kutub adalah $4\times12{,}5=50{,}0\ \mathrm{kA}$, tetapi ini bukan rating satu jalur atau pengganti penilaian sistem. Latihan 3.3: SPD mencantumkan In $8\ \mathrm{kA}$ dan Imax $20\ \mathrm{kA}$ pada 8/20 μs; jelaskan mengapa nilai tersebut tidak dapat dinyatakan sebagai Iimp 10/350.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan jumlah rating antarkutub tidak memprediksi pembagian arus impuls pada instalasi nyata.</p>
  <h4>Keterkaitan</h4><p>Rating arus perlu dibaca bersama lokasi SPD, Up, dan koordinasinya dengan perangkat proteksi lain.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Imax 8/20 setara dengan Iimp 10/350 mengabaikan perbedaan bentuk gelombang dan tingkat tuntutan pengujian.</p>
</details>

<details><summary><h3>D. Arus ikutan (follow current Ifi) dan arus hubung singkat tahanan (ISCCR)</h3></summary>
  <p><strong>Brief:</strong> Ifi dan ISCCR menerangkan perilaku SPD serta keselamatannya dalam kondisi gangguan yang berbeda.</p>
  <h4>Tujuan</h4><p>Menilai kemampuan SPD menangani arus ikutan dan bekerja dengan aman pada kondisi arus hubung singkat yang dinyatakan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Arus ikutan adalah arus frekuensi daya yang dapat mengalir setelah perangkat pemicu SPD bekerja; kemampuan memutusnya dinyatakan sesuai jenis SPD dan uji yang berlaku. (Sumber: IEC 61643-11).</li>
    <li>Ifi menyatakan kemampuan pemutusan arus ikutan pada SPD yang relevan, dan harus ditafsirkan menurut definisi serta kondisi uji dalam standar dan datasheet. (Sumber: IEC 61643-12).</li>
    <li>ISCCR menyatakan arus hubung singkat prospektif maksimum yang dapat ditangani SPD dalam kondisi yang ditetapkan, termasuk koordinasi dengan proteksi cadangan yang disyaratkan. (Sumber: IEC 60364-5-53).</li>
    <li>Pemasangan harus memastikan perangkat proteksi arus lebih dan karakteristik sumber memenuhi kondisi koordinasi yang ditentukan produsen SPD. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ifi adalah kemampuan pemutusan arus ikutan yang relevan untuk SPD tertentu, sedangkan ISCCR adalah rating arus hubung singkat SPD pada kondisi koordinasi yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan arus hubung singkat prospektif pada titik pemasangan dengan ISCCR dalam konfigurasi proteksi yang disetujui produsen: $I_{\mathrm{prospektif}}\leq I_{\mathrm{SCCR}}$. Verifikasi pula bahwa Ifi memenuhi kondisi jaringan dan jenis SPD; jangan menyamakan Ifi dengan arus beban nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: arus hubung singkat prospektif di panel adalah $18\ \mathrm{kA}$ dan ISCCR SPD, dengan proteksi cadangan yang ditentukan, adalah $25\ \mathrm{kA}$; selisih ratingnya $25-18=7\ \mathrm{kA}$, sehingga pemeriksaan ketaksamaan terpenuhi untuk data tersebut. Latihan 3.4: Titik pemasangan memiliki arus prospektif $32\ \mathrm{kA}$ dan SPD ber-ISCCR $30\ \mathrm{kA}$; tentukan apakah syarat perbandingan terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan arus saja tidak menggantikan pemeriksaan jenis, rating, dan koordinasi proteksi cadangan yang disyaratkan.</p>
  <h4>Keterkaitan</h4><p>Ketentuan Ifi dan ISCCR melengkapi pemilihan Uc dan pemeriksaan ketahanan SPD terhadap TOV serta gangguan jaringan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ISCCR sebagai kemampuan pemutusan mandiri SPD dapat mengabaikan kebutuhan perangkat proteksi cadangan.</p>
</details>

<details><summary><h3>E. Tegangan lebih sementara (TOV) dan ketahanan SPD pada gangguan jaringan</h3></summary>
  <p><strong>Brief:</strong> Ketahanan TOV menunjukkan perilaku SPD saat mengalami tegangan lebih frekuensi daya untuk durasi tertentu.</p>
  <h4>Tujuan</h4><p>Memastikan SPD sesuai dengan tegangan lebih sementara yang mungkin timbul akibat gangguan atau perubahan kondisi jaringan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>TOV adalah tegangan lebih frekuensi daya yang berlangsung relatif lama dibanding impuls petir dan perlu dinilai berdasarkan amplitudo serta durasinya. (Sumber: IEC 61643-11).</li>
    <li>Ketahanan TOV SPD merupakan hasil atau batas uji pada kondisi tertentu, bukan jaminan bahwa SPD mampu menahan semua gangguan jaringan. (Sumber: IEC 61643-12).</li>
    <li>Gangguan pembumian dan kondisi netral dapat menaikkan tegangan pada mode tertentu; penilaian harus mengikuti sistem pembumian dan susunan penghantar. (Sumber: IEC 60364-4-44).</li>
    <li>Koordinasikan pemilihan SPD dengan proteksi instalasi dan kondisi suplai agar respons terhadap gangguan tidak menimbulkan risiko keselamatan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>TOV adalah tegangan lebih sementara pada frekuensi daya, sementara $U_{\mathrm{TOV}}$ dan durasinya merujuk pada kondisi yang dinyatakan dalam uji atau datasheet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pasangan tegangan-durasi, bukan tegangan saja: $(U_{\mathrm{TOV}},t_{\mathrm{TOV}})$ harus berada dalam kemampuan yang dinyatakan produsen untuk mode terkait. Jika Uc dipakai sebagai acuan awal, tetap periksa kurva atau tabel ketahanan TOV karena Uc bukan rating TOV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jaringan mengalami TOV $440\ \mathrm{V}$ selama $5\ \mathrm{s}$ pada mode yang ditinjau; datasheet menyatakan ketahanan $480\ \mathrm{V}$ selama $10\ \mathrm{s}$ untuk mode tersebut, sehingga tegangan berada $480-440=40\ \mathrm{V}$ di bawah batas dan durasi $10-5=5\ \mathrm{s}$ lebih singkat. Latihan 3.5: Bandingkan TOV $510\ \mathrm{V}$ selama $2\ \mathrm{s}$ dengan data ketahanan $500\ \mathrm{V}$ selama $5\ \mathrm{s}$ dan jelaskan apakah pasangan kondisi memenuhi kedua batas.</p>
  <h4>Batas Cakupan</h4><p>Contoh hanya membandingkan kondisi pada mode dan data uji yang diasumsikan, bukan mengesahkan keselamatan keseluruhan instalasi.</p>
  <h4>Keterkaitan</h4><p>Ketahanan TOV perlu dibaca bersama Uc, skema pembumian, proteksi arus lebih, serta rating hubung singkat SPD.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SPD ber-Uc tinggi otomatis tahan terhadap setiap TOV mengabaikan besaran, durasi, dan mode gangguan.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Komponen Internal SPD: MOV, GDT, Spark Gap, dan TVS</h2></summary>
<p><strong>Catatan:</strong> Karakteristik dan koordinasi komponen harus dinilai berdasarkan data produk serta standar yang berlaku.</p>

<details><summary><h3>A. Prinsip kerja varistor oksida logam (MOV) dan kurva V-I nonlinier</h3></summary>
  <p><strong>Brief:</strong> MOV membatasi tegangan lebih dengan mengubah resistansinya secara tajam saat tegangan meningkat.</p>
  <h4>Tujuan</h4><p>Memahami kurva V-I MOV dan cara menghubungkannya dengan pembatasan tegangan lebih.</p>
  <h4>Poin bahasan</h4><ul>
    <li>MOV umumnya berupa keramik oksida logam dengan perilaku resistif nonlinier yang kuat terhadap tegangan. (Sumber: IEC 61643-11).</li>
    <li>Di bawah tegangan kerja normal, MOV memiliki impedansi tinggi; saat tegangan naik, arus meningkat tajam dan tegangan pada MOV dibatasi. (Sumber: IEC 61643-12).</li>
    <li>Kurva V-I harus dibaca bersama nilai tegangan kerja kontinu maksimum, arus, dan tingkat proteksi yang dinyatakan produsen. (Sumber: IEC 61643-11).</li>
    <li>Arus impuls berulang dan paparan energi dapat mengubah karakteristik MOV, sehingga kondisi serta indikatornya perlu diperhatikan. (Sumber: IEC 60364-5-53).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kurva V-I menyatakan hubungan tegangan $V$ dan arus $I$; eksponen nonlinier $\alpha$ menggambarkan kemiringan lokal, bukan konstanta universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan lokal, gunakan $I \approx kV^\alpha$; dari dua titik ukur, $\alpha=\ln(I_2/I_1)/\ln(V_2/V_1)$. Nilai hasil pendekatan hanya berlaku pada rentang ukur tersebut dan tidak menggantikan kurva produsen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dua titik data, $V_1=430$ V, $I_1=1$ mA, $V_2=521$ V, dan $I_2=10$ mA; maka $\alpha=\ln(10)/\ln(521/430)\approx2{,}3026/0{,}1920\approx12{,}0$. Latihan 4.1: Hitung $\alpha$ untuk pasangan data MOV lain yang diberikan pada lembar data, lalu nyatakan rentang berlakunya.</p>
  <h4>Batas Cakupan</h4><p>Contoh kurva lokal tidak cukup untuk menetapkan kesesuaian MOV sebagai SPD tanpa pengujian dan parameter lengkap.</p>
  <h4>Keterkaitan</h4><p>Kurva V-I membantu menjelaskan tegangan sisa dan pemanasan yang dibahas pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan nominal MOV sebagai tegangan penjepit atau menafsirkan kurva pendekatan sebagai garis lurus universal.</p>
</details>

<details><summary><h3>B. Tabung pelepasan gas (GDT) dan spark gap energi tinggi untuk Tipe 1</h3></summary>
  <p><strong>Brief:</strong> GDT dan spark gap mengalihkan arus impuls besar setelah celah isolasinya mengalami tembus listrik.</p>
  <h4>Tujuan</h4><p>Menjelaskan pemicuan celah gas dan batas pentingnya saat digunakan untuk menyalurkan arus impuls.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Sebelum menyala, GDT memiliki impedansi tinggi; saat tegangan mencapai kondisi tembus, gas terionisasi dan jalur konduksi terbentuk. (Sumber: IEC 61643-11).</li>
    <li>Spark gap energi tinggi dirancang untuk mengalihkan arus impuls besar, termasuk arus yang relevan bagi pengujian SPD Tipe 1. (Sumber: IEC 62305-4).</li>
    <li>Setelah impuls, arus susulan dari sistem dapat bertahan; kemampuan pemadaman dan koordinasi dengan proteksi hulu harus diperiksa. (Sumber: IEC 61643-12).</li>
    <li>Parameter seperti tegangan penyalaan, kemampuan arus impuls, dan kondisi jaringan membatasi pemilihan serta lokasi pemasangan. (Sumber: IEC 60364-5-53).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan penyalaan adalah tegangan saat celah mulai menghantar, sedangkan arus impuls puncak adalah nilai maksimum arus selama bentuk gelombang uji yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi listrik yang diteruskan secara sederhana dapat diperkirakan dengan $E \approx VIt$ bila tegangan dan arus dianggap konstan. Untuk gelombang nyata, gunakan $E=\int v(t)i(t)\,dt$ dan bentuk gelombang uji yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendekatan persegi dengan tegangan busur 1,2 kV, arus 5 kA, dan durasi 20 µs memberi $E\approx1.200\times5.000\times0{,}000020=120$ J. Latihan 4.2: Hitung energi pendekatan untuk tegangan busur 900 V, arus 3 kA, dan durasi 40 µs.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan persegi hanya ilustrasi energi dan bukan pengganti uji impuls atau data kemampuan pemadaman perangkat.</p>
  <h4>Keterkaitan</h4><p>Perilaku celah gas berhubungan dengan penggunaan MOV dalam rangkaian hibrida pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kemampuan mengalihkan arus impuls otomatis berarti perangkat mampu memadamkan setiap arus susulan.</p>
</details>

<details><summary><h3>C. Dioda TVS/avalanche silikon untuk respons sangat cepat pada beban sensitif</h3></summary>
  <p><strong>Brief:</strong> Dioda TVS membatasi transien cepat pada tegangan relatif rendah, terutama untuk rangkaian elektronik yang sensitif.</p>
  <h4>Tujuan</h4><p>Memahami fungsi TVS sebagai pembatas lokal dan kebutuhan koordinasinya dengan proteksi hulu.</p>
  <h4>Poin bahasan</h4><ul>
    <li>TVS memasuki kondisi avalanche ketika tegangan balik mencapai daerah kerjanya dan mengalihkan arus transien. (Sumber: IEC 61643-21).</li>
    <li>Waktu respons yang cepat bermanfaat bagi proteksi antarmuka, tetapi tegangan jepit aktual bergantung pada arus serta impedansi jalur. (Sumber: IEC 61643-21).</li>
    <li>Pemilihan TVS mempertimbangkan tegangan kerja kontinu, tegangan jepit, arus impuls, kapasitansi, dan polaritas rangkaian. (Sumber: IEC 61643-21).</li>
    <li>TVS tidak menggantikan SPD hulu untuk impuls energi besar; koordinasi harus mencegah beban TVS melampaui ratingnya. (Sumber: IEC 61643-12).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan jepit $V_C$ adalah tegangan pada TVS ketika mengalirkan arus tertentu, sedangkan $V_R$ menyatakan tegangan kerja balik yang ditentukan produsen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa margin proteksi dengan membandingkan $V_C$ pada arus uji terhadap batas ketahanan masukan; secara sederhana, margin tegangan adalah $M=V_{\text{tahan}}-V_C$. Gunakan nilai pada kondisi uji yang sama dan perhitungkan induktansi sambungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika masukan memiliki batas ketahanan 1.500 V dan TVS menjepit pada 1.200 V pada arus yang dinilai, margin sederhana ialah $1.500-1.200=300$ V. Latihan 4.3: Tentukan margin apabila batas masukan 1.250 V dan tegangan jepit TVS 980 V pada kondisi uji yang sesuai.</p>
  <h4>Batas Cakupan</h4><p>Margin sederhana ini belum memperhitungkan toleransi, induktansi tata letak, bentuk gelombang, dan koordinasi energi.</p>
  <h4>Keterkaitan</h4><p>TVS dapat menjadi proteksi dekat beban setelah SPD hulu yang mengurangi energi transien.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan tegangan jepit TVS tanpa menyamakan arus uji atau mengabaikan induktansi jalur pengawatan.</p>
</details>

<details><summary><h3>D. Kombinasi hibrida MOV-GDT untuk mengeliminasi arus bocor dan follow current</h3></summary>
  <p><strong>Brief:</strong> Rangkaian hibrida memadukan fungsi MOV dan GDT untuk mengurangi arus bocor serta membantu mengendalikan arus susulan.</p>
  <h4>Tujuan</h4><p>Menjelaskan pembagian fungsi dan batas klaim pada kombinasi MOV-GDT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>GDT yang berada dalam keadaan tidak menyala dapat mengisolasi MOV dari tegangan sistem sehingga arus bocor kontinu pada cabang itu dapat dikurangi. (Sumber: IEC 61643-11).</li>
    <li>MOV dapat membantu membatasi tegangan sebelum atau selama proses penyalaan celah, bergantung pada topologi dan desain produk. (Sumber: IEC 61643-12).</li>
    <li>Elemen kopling dan koordinasi harus memastikan GDT menyala sesuai kebutuhan tanpa membebani MOV secara berlebihan. (Sumber: IEC 61643-12).</li>
    <li>Pengurangan arus bocor dan pemadaman arus susulan harus dibuktikan pada perangkat lengkap, bukan diasumsikan dari nama komponen. (Sumber: IEC 61643-11).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arus bocor adalah arus kecil yang mengalir pada kondisi normal, sedangkan arus susulan adalah arus dari sistem yang tetap mengalir melalui SPD setelah impuls berlalu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio pengurangan arus bocor dapat dinyatakan sebagai $R=I_{\text{MOV}}/I_{\text{hibrida}}$. Rasio ini hanya sah bila kedua arus diukur pada tegangan, suhu, dan kondisi rangkaian yang sebanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: arus bocor MOV 0,8 mA dan arus cabang hibrida 2 µA menghasilkan $R=0{,}8/0{,}002=400$; dalam kondisi ukur tersebut, arus cabang hibrida 400 kali lebih kecil. Latihan 4.4: Hitung rasio jika arus MOV 1,2 mA dan arus hibrida 3 µA.</p>
  <h4>Batas Cakupan</h4><p>Rasio contoh tidak membuktikan bahwa semua desain hibrida menghilangkan arus bocor atau memadamkan arus susulan.</p>
  <h4>Keterkaitan</h4><p>Topologi hibrida memengaruhi tegangan sisa, respons, dan kondisi termal yang dibahas pada subbab A dan E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kata “mengeliminasi” sebagai jaminan mutlak tanpa melihat kebocoran komponen, topologi, dan hasil pengujian.</p>
</details>

<details><summary><h3>E. Mekanisme degradasi termal MOV dan fungsi pemutus termal internal</h3></summary>
  <p><strong>Brief:</strong> Pemanasan berlebih dapat mempercepat degradasi MOV, sedangkan pemutus termal internal memisahkannya bila kondisi berbahaya terdeteksi.</p>
  <h4>Tujuan</h4><p>Memahami hubungan antara energi yang diserap, kenaikan suhu, degradasi, dan pemutusan termal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Arus bocor, tegangan lebih, suhu sekitar, serta impuls berulang dapat meningkatkan pemanasan MOV dan mempercepat penuaan. (Sumber: IEC 61643-11).</li>
    <li>Perubahan karakteristik listrik MOV dapat menambah disipasi daya dan membentuk kondisi pemanasan yang semakin berat. (Sumber: IEC 61643-12).</li>
    <li>Pemutus termal internal dirancang untuk memutus sambungan MOV ketika suhu lokal mencapai kondisi operasi yang ditetapkan desain. (Sumber: IEC 61643-11).</li>
    <li>Indikator status dan koordinasi proteksi arus lebih perlu diperhatikan karena pemutus termal bukan pengganti seluruh proteksi instalasi. (Sumber: IEC 60364-5-53).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Disipasi daya $P$ adalah laju perubahan energi menjadi panas, sedangkan pemutus termal adalah elemen internal yang memisahkan MOV saat kondisi termal tertentu tercapai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kondisi tunak sederhana, $P=VI$; selama selang waktu tetap, energi panas listrik pendekatan adalah $E=Pt$. Pada transien, gunakan integrasi daya sesaat dan model termal yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 230 V dan arus bocor 12 mA, $P=230\times0{,}012=2{,}76$ W; jika dianggap tetap selama 600 s, $E=2{,}76\times600=1.656$ J. Latihan 4.5: Hitung daya dan energi selama 300 s untuk 230 V dan arus 8 mA dengan asumsi nilai tetap.</p>
  <h4>Batas Cakupan</h4><p>Asumsi arus dan tegangan tetap tidak memodelkan suhu internal, kondisi impuls, ambang pemutus, maupun perpindahan panas.</p>
  <h4>Keterkaitan</h4><p>Degradasi termal menjelaskan pentingnya indikator status, penggantian modul, dan pemeriksaan berkala SPD.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemutus termal mencegah semua kerusakan atau tetap melindungi instalasi setelah MOV terputus.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: SPD Tipe 1 (Kelas I): Proteksi Arus Petir Langsung</h2></summary>
<p><strong>Catatan:</strong> Pemilihan dan pemasangan harus mengikuti hasil desain proteksi petir, sistem pembumian, serta edisi standar yang berlaku.</p>

<details><summary><h3>A. Lokasi pemasangan di MDP / panel utama perbatasan LPZ 0A ke LPZ 1</h3></summary>
<p><strong>Brief:</strong> SPD Tipe 1 dipasang dekat titik masuk instalasi untuk membatasi sebagian arus petir yang merambat melalui penghantar.</p>
<h4>Tujuan</h4><p>Menjelaskan posisi SPD Tipe 1 dalam koordinasi proteksi petir pada instalasi tegangan rendah.</p>
<h4>Poin bahasan</h4><ul>
<li>LPZ 0A adalah zona yang dapat terkena sambaran langsung, sedangkan LPZ 1 membatasi arus impuls melalui pembondingan dan proteksi yang sesuai. (Sumber: IEC 62305-4).</li>
<li>SPD Tipe 1 ditempatkan sedekat mungkin dengan titik masuk saluran daya ke instalasi, lazimnya di MDP atau panel utama. (Sumber: IEC 60364-5-53).</li>
<li>Penempatan, panjang penghantar sambungan, dan pembondingan harus dirancang untuk mengurangi tegangan induktif serta menjaga efektivitas proteksi. (Sumber: IEC 62305-4).</li>
<li>Koordinasikan SPD dengan sistem proteksi petir eksternal, penghantar pembumian, dan perangkat proteksi arus lebih instalasi. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>MDP adalah panel distribusi utama; LPZ menyatakan zona proteksi petir; SPD Tipe 1 diuji dengan arus impuls berbentuk gelombang 10/350 μs.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa jalur masuk, sistem pembumian, dan pembondingan, lalu tentukan letak SPD serta panjang sambungan sesuai desain; tegangan induktif pada sambungan secara sederhana dinyatakan $u_L=L\,\mathrm{d}i/\mathrm{d}t$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan SPD memiliki induktansi 0,8 μH dan laju perubahan arus 2 kA/μs; $u_L=0{,}8\times10^{-6}\times2\times10^{9}=1.600$ V. Latihan 5.1: Hitung tegangan induktif jika induktansi sambungan 0,6 μH dan laju perubahan arus 1,5 kA/μs.</p>
<h4>Batas Cakupan</h4><p>Uraian ini tidak menetapkan jarak pemisah LPZ atau rancangan lengkap sistem proteksi petir eksternal.</p>
<h4>Keterkaitan</h4><p>Lokasi SPD menjadi dasar penentuan arus impuls, konfigurasi sambungan, dan koordinasi dengan SPD hilir.</p>
<h4>Kesalahan umum</h4><p>Memasang SPD jauh dari titik masuk atau memakai sambungan panjang tanpa memperhitungkan tegangan induktif dapat menurunkan tingkat proteksi efektif.</p>
</details>

<details><summary><h3>B. Kriteria pemilihan arus impuls Iimp per kutub berdasarkan LPL I–IV</h3></summary>
<p><strong>Brief:</strong> Nilai Iimp dipilih dari pembagian arus petir yang mungkin masuk ke instalasi, bukan dari LPL saja tanpa asumsi sistem.</p>
<h4>Tujuan</h4><p>Memberi dasar untuk menghubungkan tingkat proteksi petir dengan kemampuan arus impuls SPD per kutub.</p>
<h4>Poin bahasan</h4><ul>
<li>Arus puncak rujukan maksimum untuk LPL I, II, III, dan IV berturut-turut adalah 200 kA, 150 kA, 100 kA, dan 100 kA. (Sumber: IEC 62305-4).</li>
<li>Iimp SPD Tipe 1 dinyatakan per kutub dan diuji menggunakan bentuk gelombang arus impuls 10/350 μs. (Sumber: IEC 61643-11).</li>
<li>Pemilihan harus mempertimbangkan kemungkinan arus yang masuk melalui layanan, jumlah penghantar, pembumian, dan pembagian arus pada instalasi. (Sumber: IEC 61643-12).</li>
<li>Nilai nominal produk perlu diverifikasi terhadap tegangan sistem, konfigurasi jaringan, dan koordinasi proteksi yang ditetapkan desain. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$I_{\mathrm{LPL}}$ adalah arus puncak rujukan menurut LPL, sedangkan $I_{\mathrm{imp}}$ adalah arus impuls yang mampu ditangani SPD pada satu kutub.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk estimasi awal dengan fraksi arus ke layanan $k$ dan pembagian merata pada $n$ jalur, gunakan $I_{\mathrm{imp,est}}=kI_{\mathrm{LPL}}/n$; hasil wajib ditinjau ulang terhadap rancangan aktual dan ketentuan standar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk LPL II, ambil $I_{\mathrm{LPL}}=150$ kA, $k=0{,}5$, dan empat jalur pembagi; arus layanan $=0{,}5\times150=75$ kA, sehingga estimasi per jalur $=75/4=18{,}75$ kA. Latihan 5.2: Hitung estimasi per jalur untuk LPL III dengan $k=0{,}5$ dan lima jalur pembagi.</p>
<h4>Batas Cakupan</h4><p>Estimasi pembagian merata bukan pengganti analisis arus petir dan tidak otomatis menjadi nilai minimum universal SPD.</p>
<h4>Keterkaitan</h4><p>Nilai Iimp terpilih bergantung pada skenario pembagian arus yang dibahas pada Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap angka arus puncak LPL sama langsung dengan Iimp setiap kutub mengabaikan pembagian arus dan konfigurasi instalasi.</p>
</details>

<details><summary><h3>C. Perhitungan pembagian arus petir 50% ke tanah dan 50% ke saluran daya</h3></summary>
<p><strong>Brief:</strong> Pembagian 50/50 merupakan asumsi perhitungan yang harus dinyatakan dan disesuaikan dengan jalur arus nyata.</p>
<h4>Tujuan</h4><p>Menunjukkan cara menghitung arus rujukan yang dialirkan ke tanah dan yang dapat masuk melalui saluran daya.</p>
<h4>Poin bahasan</h4><ul>
<li>Pembagian arus petir di antara pembumian dan layanan dipengaruhi konfigurasi bangunan, ikatan ekuipotensial, serta jumlah jalur konduktif. (Sumber: IEC 62305-4).</li>
<li>Asumsi 50% ke tanah dan 50% ke layanan dapat dipakai sebagai skenario desain yang dinyatakan secara eksplisit, bukan hukum tetap untuk semua instalasi. (Sumber: IEC 61643-12).</li>
<li>Arus pada sisi layanan selanjutnya terbagi di antara penghantar yang terlibat sesuai impedansi dan kondisi jaringan. (Sumber: IEC 62305-4).</li>
<li>Penentuan kapasitas SPD harus mencakup jalur arus yang relevan dan koordinasi dengan perangkat proteksi lainnya. (Sumber: IEC 60364-5-53).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$I_{\mathrm{tanah}}$ dan $I_{\mathrm{daya}}$ menyatakan bagian arus ke tanah dan saluran daya; $k_{\mathrm{daya}}$ adalah fraksi arus menuju saluran daya.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan asumsi 50/50, $I_{\mathrm{tanah}}=0{,}5I_{\mathrm{LPL}}$ dan $I_{\mathrm{daya}}=0{,}5I_{\mathrm{LPL}}$; jika arus daya terbagi merata pada $n$ jalur, estimasi tiap jalur adalah $I_{\mathrm{daya}}/n$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk LPL I sebesar 200 kA, arus ke tanah $=0{,}5\times200=100$ kA dan ke saluran daya $=0{,}5\times200=100$ kA; bila terbagi pada empat jalur, tiap jalur menerima estimasi $100/4=25$ kA. Latihan 5.3: Ulangi perhitungan untuk LPL IV sebesar 100 kA dengan empat jalur pembagi.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini tidak memodelkan pembagian arus kompleks pada jaringan dengan banyak ikatan, layanan, atau impedansi berbeda.</p>
<h4>Keterkaitan</h4><p>Hasil estimasi arus layanan menjadi masukan untuk memilih Iimp SPD pada Subbab B.</p>
<h4>Kesalahan umum</h4><p>Menerapkan pembagian 50/50 tanpa memeriksa jalur arus aktual dapat menghasilkan estimasi kapasitas yang tidak sesuai kondisi instalasi.</p>
</details>

<details><summary><h3>D. Perbandingan teknologi spark gap tertutup vs MOV energi tinggi Tipe 1</h3></summary>
<p><strong>Brief:</strong> Spark gap dan MOV memiliki karakteristik kerja berbeda sehingga pemilihan harus berdasarkan parameter produk dan kebutuhan instalasi.</p>
<h4>Tujuan</h4><p>Membandingkan prinsip kerja umum dua teknologi yang digunakan pada SPD Tipe 1.</p>
<h4>Poin bahasan</h4><ul>
<li>Spark gap membentuk jalur pelepasan ketika tegangan memicu celah, sedangkan MOV menurunkan impedansi secara nonlinier saat tegangan meningkat. (Sumber: IEC 61643-11).</li>
<li>Kemampuan arus impuls, tegangan proteksi, arus ikutan, dan perilaku setelah impuls harus dinilai dari data uji produk. (Sumber: IEC 61643-11).</li>
<li>Konstruksi tertutup dapat mengendalikan pelepasan internal, tetapi kebutuhan jarak, ventilasi, dan perlindungan tetap mengikuti petunjuk pabrikan. (Sumber: IEC 61643-12).</li>
<li>Pemilihan teknologi perlu dikoordinasikan dengan tegangan sistem, proteksi arus lebih, dan perangkat SPD hilir. (Sumber: IEC 60364-5-53).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Spark gap adalah celah percikan terkendali; MOV adalah varistor oksida logam; $U_p$ menyatakan tingkat proteksi tegangan yang dinyatakan untuk SPD.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai Iimp, $U_p$, tegangan kerja maksimum, kemampuan memutus arus ikutan bila relevan, serta koordinasi energi; tidak ada rumus tunggal yang menggantikan pemeriksaan lembar data dan uji kesesuaian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Produk A memiliki $U_p=2{,}5$ kV dan produk B $U_p=1{,}8$ kV; selisihnya $2{,}5-1{,}8=0{,}7$ kV, sehingga B memiliki nilai deklarasi $U_p$ lebih rendah, tetapi belum dapat dipilih tanpa memeriksa Iimp dan parameter lainnya. Latihan 5.4: Bandingkan dua SPD dengan $U_p$ 2,2 kV dan 1,6 kV, lalu sebutkan dua parameter tambahan yang harus diperiksa.</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini bersifat umum dan tidak menyatakan bahwa satu teknologi selalu lebih unggul.</p>
<h4>Keterkaitan</h4><p>Karakteristik teknologi menentukan kesesuaian SPD terhadap lokasi MDP dan koordinasi dengan proteksi hilir.</p>
<h4>Kesalahan umum</h4><p>Memilih hanya berdasarkan label teknologi atau nilai Iimp tanpa menilai $U_p$, arus ikutan, dan data uji produk berisiko menghasilkan proteksi yang tidak cocok.</p>
</details>

<details><summary><h3>E. Kelebihan SPD Tipe 1+2 kombinasi untuk panel utama kompak</h3></summary>
<p><strong>Brief:</strong> SPD kombinasi Tipe 1+2 dapat menggabungkan fungsi pelepasan arus impuls dan pembatasan tegangan lebih dalam satu perangkat.</p>
<h4>Tujuan</h4><p>Menjelaskan manfaat dan syarat penggunaan SPD kombinasi pada panel utama dengan ruang terbatas.</p>
<h4>Poin bahasan</h4><ul>
<li>Perangkat kombinasi yang sesuai menggabungkan pengujian Tipe 1 dan Tipe 2 sesuai klasifikasi serta deklarasi pabrikan. (Sumber: IEC 61643-11).</li>
<li>Penggunaan satu unit dapat menghemat ruang panel dan menyederhanakan susunan perangkat dibandingkan pemasangan terpisah. (Sumber: IEC 61643-12).</li>
<li>Kapasitas impuls, tingkat proteksi tegangan, serta koordinasi dengan SPD hilir tetap harus memenuhi kebutuhan desain instalasi. (Sumber: IEC 60364-5-53).</li>
<li>Verifikasi kesesuaian dengan sistem pembumian, konfigurasi penghantar, dan proteksi arus lebih sebelum pemasangan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SPD Tipe 1+2 adalah perangkat kombinasi yang memenuhi fungsi uji Tipe 1 dan Tipe 2; ukuran fisik yang ringkas tidak menggantikan persyaratan kinerja.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa nilai Iimp dan $U_p$ memenuhi desain, lalu pastikan koordinasi perangkat serta sambungan panel; ruang yang tersedia harus mencakup perangkat, sambungan, dan akses pemeriksaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Panel menyediakan lebar 96 mm dan SPD kombinasi selebar 72 mm; sisa lebar nominal $96-72=24$ mm, tetapi kecukupan pemasangan baru dapat dipastikan setelah ruang untuk terminal, kabel, dan akses servis diperiksa. Latihan 5.5: Panel menyediakan 110 mm, sedangkan SPD kombinasi selebar 80 mm; hitung sisa lebar nominal dan sebutkan dua pemeriksaan ruang tambahan.</p>
<h4>Batas Cakupan</h4><p>Keuntungan ruang tidak menjamin koordinasi otomatis dengan setiap SPD hilir atau pemenuhan seluruh persyaratan panel.</p>
<h4>Keterkaitan</h4><p>Pemilihan perangkat kombinasi menyatukan pertimbangan arus impuls, tegangan proteksi, teknologi, dan tata letak MDP.</p>
<h4>Kesalahan umum</h4><p>Menganggap perangkat kombinasi selalu menghilangkan kebutuhan evaluasi koordinasi dan perlindungan tambahan dapat mengabaikan kondisi instalasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: SPD Tipe 2 (Kelas II): Proteksi Surja Tidak Langsung dan Switching</h2></summary>
<p><strong>Catatan:</strong> Pemilihan dan pemasangan SPD harus mengikuti sistem pembumian, karakteristik jaringan, koordinasi proteksi, serta edisi standar yang berlaku.</p>

<details><summary><h3>A. Lokasi pemasangan di SDP / panel distribusi lantai perbatasan LPZ 1 ke LPZ 2</h3></summary>
<p><strong>Brief:</strong> Tempatkan SPD sedekat mungkin dengan titik masuk instalasi ke zona yang dilindungi dan dengan sambungan penghantar sesingkat mungkin.</p>
<h4>Tujuan</h4><p>Menjelaskan penempatan SPD Tipe 2 pada panel distribusi yang melayani batas LPZ 1 ke LPZ 2.</p>
<h4>Poin bahasan</h4><ul>
<li>Pasang SPD pada SDP atau panel distribusi yang sesuai dengan batas zona dan susunan instalasi, serta dekatkan ke penghantar aktif dan terminal pembumian atau PE. (Sumber: IEC 62305-4).</li>
<li>Rancang jalur sambungan SPD sesingkat dan selurus mungkin karena induktansi penghantar dapat menambah tegangan yang muncul pada peralatan terlindungi. (Sumber: IEC 60364-5-53).</li>
<li>Pastikan jenis sambungan, jumlah kutub, dan tegangan kerja kontinu sesuai sistem jaringan serta konfigurasi netral dan PE. (Sumber: IEC 61643-11).</li>
<li>Periksa koordinasi SPD dengan proteksi arus lebih dan tata letak panel sesuai ketentuan instalasi tegangan rendah yang berlaku. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LPZ adalah zona proteksi petir, sedangkan $l$ menyatakan panjang total penghantar sambungan SPD pada sisi yang ditinjau.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan tegangan induktif sambungan dapat ditulis $U_L=L\frac{\mathrm{d}i}{\mathrm{d}t}$; gunakan nilai induktansi dan laju perubahan arus yang sesuai dengan rancangan, bukan angka asumsi sebagai nilai universal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan asumsi ilustratif induktansi penghantar $1{,}0\ \mu\mathrm{H/m}$, panjang total $0{,}40\ \mathrm{m}$ memberi $L=1{,}0\times0{,}40=0{,}40\ \mu\mathrm{H}$; jika laju perubahan arus $1{,}25\ \mathrm{kA/\mu s}$, maka $U_L=0{,}40\times1{,}25=0{,}50\ \mathrm{kV}$. Latihan 6.1: Hitung tegangan induktif untuk sambungan total $0{,}32\ \mathrm{m}$ dengan asumsi induktansi dan laju perubahan arus yang sama.</p>
<h4>Batas Cakupan</h4><p>Contoh ini hanya memperlihatkan pengaruh induktansi sambungan dan bukan pengganti perhitungan koordinasi atau petunjuk pabrikan.</p>
<h4>Keterkaitan</h4><p>Penempatan panel menentukan panjang sambungan SPD dan perlu ditinjau bersama jarak kabel menuju beban sensitif.</p>
<h4>Kesalahan umum</h4><p>Memasang SPD di panel yang jauh dari batas zona atau membuat sambungan berliku dapat mengurangi efektivitas proteksi.</p>
</details>

<details><summary><h3>B. Penentuan nilai In dan Imax berdasarkan intensitas gangguan surja</h3></summary>
<p><strong>Brief:</strong> Nilai In dan Imax dipilih berdasarkan paparan surja, karakteristik SPD, serta koordinasi dengan perangkat lain.</p>
<h4>Tujuan</h4><p>Membedakan parameter arus pelepasan SPD dan menjelaskan cara memilihnya tanpa menganggap satu nilai cocok untuk semua instalasi.</p>
<h4>Poin bahasan</h4><ul>
<li>In adalah arus pelepasan nominal yang dinyatakan untuk bentuk gelombang uji yang ditentukan bagi SPD Tipe 2. (Sumber: IEC 61643-11).</li>
<li>Imax adalah arus pelepasan maksimum yang dinyatakan untuk uji terkait dan tidak boleh disamakan dengan kemampuan menahan arus petir langsung. (Sumber: IEC 61643-11).</li>
<li>Nilai yang dipilih perlu mempertimbangkan lokasi, kemungkinan paparan surja, karakteristik jaringan, dan hasil penilaian risiko instalasi. (Sumber: IEC 60364-4-44).</li>
<li>Bandingkan parameter uji, tingkat proteksi, ketahanan, dan rekomendasi koordinasi pada lembar data produk yang dipilih. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$I_n$ adalah arus pelepasan nominal SPD dan $I_{\max}$ adalah arus pelepasan maksimum sesuai kondisi uji yang dinyatakan produsen.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus universal yang mengubah intensitas gangguan menjadi $I_n$ atau $I_{\max}$; tentukan kebutuhan dari penilaian instalasi, lalu verifikasi rating, bentuk gelombang uji, koordinasi, dan batas produsen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua calon SPD mempunyai $I_n=10\ \mathrm{kA}$ dan $I_{\max}=20\ \mathrm{kA}$ serta $I_n=20\ \mathrm{kA}$ dan $I_{\max}=40\ \mathrm{kA}$. Rasio masing-masing adalah $20/10=2$ dan $40/20=2$; perbandingan rasio saja tidak menetapkan pilihan, sehingga paparan lokasi dan parameter lain tetap harus diperiksa. Latihan 6.2: Bandingkan dua SPD dengan pasangan nilai $I_n/I_{\max}$ yang diberikan dalam lembar data proyek dan tulis informasi tambahan yang diperlukan sebelum memilih.</p>
<h4>Batas Cakupan</h4><p>Contoh tidak menetapkan ambang universal berdasarkan intensitas surja dan tidak menggantikan penilaian risiko atau spesifikasi proyek.</p>
<h4>Keterkaitan</h4><p>Pemilihan rating harus selaras dengan lokasi pemasangan, koordinasi proteksi, dan kebutuhan beban di hilir.</p>
<h4>Kesalahan umum</h4><p>Menganggap Imax yang lebih besar selalu berarti tingkat proteksi lebih baik dapat mengabaikan tegangan proteksi, koordinasi, dan kecocokan sistem.</p>
</details>

<details><summary><h3>C. Kapan gedung tanpa LPS eksternal tetap wajib memasang SPD Tipe 2</h3></summary>
<p><strong>Brief:</strong> Tidak adanya LPS eksternal tidak dengan sendirinya menghapus kebutuhan SPD karena surja dapat masuk melalui jaringan atau timbul dari switching.</p>
<h4>Tujuan</h4><p>Menjelaskan bahwa kewajiban atau kebutuhan pemasangan dinilai dari aturan instalasi, kondisi suplai, dan risiko, bukan hanya keberadaan LPS.</p>
<h4>Poin bahasan</h4><ul>
<li>Periksa ketentuan instalasi yang berlaku untuk bangunan, sistem suplai, dan kondisi khusus proyek sebelum menetapkan kebutuhan SPD. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Surja dapat merambat melalui jaringan suplai atau timbul akibat operasi switching, sehingga ketiadaan LPS eksternal bukan bukti bahwa instalasi bebas surja. (Sumber: IEC 60364-4-44).</li>
<li>Evaluasi konsekuensi gangguan, kontinuitas layanan, dan kerentanan peralatan dalam penilaian risiko yang relevan. (Sumber: IEC 62305-4).</li>
<li>Jika SPD diperlukan, tentukan jenis dan lokasi berdasarkan kondisi jaringan serta koordinasikan perangkat di tingkat distribusi. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LPS eksternal adalah sistem proteksi petir eksternal, sedangkan SPD membatasi tegangan lebih transien pada instalasi sesuai karakteristik dan pemasangannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan prosedur penilaian risiko dan pemeriksaan persyaratan instalasi yang berlaku; jangan menyimpulkan kewajiban hanya dari kondisi ada atau tidaknya LPS eksternal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gedung tanpa LPS eksternal memiliki panel utama yang menyuplai beban kendali bernilai tinggi; pemeriksaan aturan proyek dan evaluasi risiko tetap diperlukan, sehingga kesimpulan “tanpa LPS berarti tanpa SPD” tidak sah. Latihan 6.3: Susun tiga data instalasi yang perlu dikumpulkan untuk menilai kebutuhan SPD Tipe 2 pada gedung kantor tanpa LPS eksternal.</p>
<h4>Batas Cakupan</h4><p>Penentuan kewajiban akhir harus mengacu pada edisi peraturan yang diadopsi, ketentuan otoritas setempat, serta kajian teknis proyek.</p>
<h4>Keterkaitan</h4><p>Hasil evaluasi kebutuhan menentukan lokasi SPD dan persyaratan koordinasinya dengan panel lanjutan.</p>
<h4>Kesalahan umum</h4><p>Meniadakan SPD semata-mata karena tidak ada LPS eksternal mengabaikan surja dari suplai dan sumber switching internal.</p>
</details>

<details><summary><h3>D. Koordinasi proteksi untuk panel distribusi beban motor, VFD, dan HVAC</h3></summary>
<p><strong>Brief:</strong> Koordinasikan SPD dengan sistem suplai dan perangkat elektronik daya, serta hindari asumsi bahwa SPD pada sisi keluaran VFD selalu sesuai.</p>
<h4>Tujuan</h4><p>Menguraikan pertimbangan koordinasi SPD pada panel yang memasok motor, penggerak frekuensi variabel, dan peralatan HVAC.</p>
<h4>Poin bahasan</h4><ul>
<li>Pastikan tegangan kerja kontinu SPD cocok dengan tegangan jaringan dan cara pembumian pada panel yang dilindungi. (Sumber: IEC 61643-11).</li>
<li>Koordinasikan SPD di panel utama dan panel beban berdasarkan karakteristik perangkat serta rekomendasi produsen. (Sumber: IEC 61643-12).</li>
<li>Perlakukan VFD sebagai perangkat elektronik daya yang rentan terhadap gangguan, dan tinjau kebutuhan proteksi pada terminal suplai sesuai petunjuk pabrikan. (Sumber: IEC 60364-5-53).</li>
<li>Periksa kebutuhan proteksi rangkaian kendali dan komunikasi secara terpisah dari proteksi rangkaian daya. (Sumber: IEC 61643-21).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$U_c$ adalah tegangan kerja kontinu maksimum SPD, sedangkan pemilihan nilai tersebut harus cocok dengan tegangan dan konfigurasi jaringan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan awal, bandingkan nilai jaringan yang relevan dengan $U_c$ menurut konfigurasi sistem dan ketentuan produk; keputusan akhir juga harus mempertimbangkan tegangan lebih sementara dan petunjuk produsen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada jaringan satu fasa nominal $230\ \mathrm{V}$, pemeriksaan awal dengan faktor ilustratif $1{,}10$ menghasilkan $230\times1{,}10=253\ \mathrm{V}$; calon SPD dengan $U_c=275\ \mathrm{V}$ melampaui hasil awal sebesar $275-253=22\ \mathrm{V}$, tetapi kecocokannya tetap harus diverifikasi terhadap konfigurasi dan spesifikasi. Latihan 6.4: Ulangi pemeriksaan awal untuk jaringan nominal $240\ \mathrm{V}$ dan calon SPD dengan $U_c=275\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4><p>Contoh bukan penetapan rating untuk seluruh jaringan dan tidak mencakup analisis rinci transien atau desain keluaran VFD.</p>
<h4>Keterkaitan</h4><p>Koordinasi panel beban harus mempertimbangkan panjang kabel menuju perangkat dan kemungkinan kebutuhan SPD tambahan di dekat beban.</p>
<h4>Kesalahan umum</h4><p>Memasang SPD sembarang pada keluaran VFD tanpa memeriksa kompatibilitas dapat mengganggu operasi atau melanggar petunjuk pabrikan.</p>
</details>

<details><summary><h3>E. Evaluasi jarak kabel dari panel SPD ke beban sensitif di atas 10 m</h3></summary>
<p><strong>Brief:</strong> Kabel panjang antara SPD dan beban dapat mengurangi tegangan proteksi efektif pada beban akibat induktansi dan kopling transien.</p>
<h4>Tujuan</h4><p>Menilai perlunya perlindungan bertingkat atau penempatan SPD lebih dekat ketika jarak kabel ke beban sensitif melebihi 10 m.</p>
<h4>Poin bahasan</h4><ul>
<li>Periksa panjang, rute, dan konfigurasi kabel karena sambungan dapat menimbulkan tegangan lebih pada sisi beban selama transien. (Sumber: IEC 60364-5-53).</li>
<li>Jangan memperlakukan jarak 10 m sebagai batas mutlak yang menjamin atau meniadakan kebutuhan SPD tambahan. (Sumber: IEC 61643-12).</li>
<li>Evaluasi koordinasi SPD tambahan di dekat beban agar karakteristik perangkat dan jarak antarperangkat sesuai rekomendasi produsen. (Sumber: IEC 61643-11).</li>
<li>Pertimbangkan zona proteksi dan jalur kabel saat melindungi peralatan elektronik sensitif dalam rancangan proteksi petir. (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$l$ adalah panjang lintasan kabel dari panel ber-SPD ke beban, sedangkan $U_L$ adalah tegangan induktif perkiraan pada lintasan yang dimodelkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk model ilustratif, gunakan $U_L=L\frac{\mathrm{d}i}{\mathrm{d}t}$ dengan induktansi lintasan yang sesuai; evaluasi kebutuhan SPD di dekat beban berdasarkan tingkat proteksi yang diperlukan dan koordinasi produk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan asumsi ilustratif induktansi kabel $0{,}8\ \mu\mathrm{H/m}$, lintasan $12\ \mathrm{m}$ memberi $L=0{,}8\times12=9{,}6\ \mu\mathrm{H}$; pada laju perubahan arus $0{,}50\ \mathrm{kA/\mu s}$, perkiraan $U_L=9{,}6\times0{,}50=4{,}8\ \mathrm{kV}$. Latihan 6.5: Hitung $U_L$ untuk lintasan $15\ \mathrm{m}$ dengan asumsi induktansi per meter dan laju perubahan arus yang sama.</p>
<h4>Batas Cakupan</h4><p>Angka induktansi dan laju perubahan arus pada contoh hanya asumsi untuk menunjukkan metode, bukan karakteristik universal kabel atau surja.</p>
<h4>Keterkaitan</h4><p>Evaluasi jarak beban melengkapi penentuan lokasi SPD di panel dan koordinasi proteksi panel distribusi.</p>
<h4>Kesalahan umum</h4><p>Menganggap SPD pada panel selalu memberikan tingkat proteksi identik di beban yang jauh tanpa menilai kabel dan koordinasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: SPD Tipe 3 (Kelas III): Proteksi Halus Titik Beban</h2></summary>
<p><strong>Catatan:</strong> SPD Tipe 3 dipasang sebagai proteksi tambahan dekat peralatan dan harus dikoordinasikan dengan proteksi hulu.</p>

<details><summary><h3>A. Gelombang kombinasi 1,2/50 mikrodetik dan 8/20 mikrodetik (Uoc dan Isc)</h3></summary>
  <p><strong>Brief:</strong> Kenali parameter gelombang kombinasi yang digunakan untuk menguji SPD Tipe 3.</p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan tegangan rangkaian terbuka Uoc dan arus hubung singkat Isc pada uji gelombang kombinasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gelombang tegangan 1,2/50 mikrodetik dan gelombang arus 8/20 mikrodetik menyatakan bentuk gelombang uji yang berbeda, bukan dua angka waktu untuk satu besaran yang sama (Sumber: IEC 61643-11).</li>
    <li>Uoc adalah tegangan keluaran generator ketika rangkaian uji terbuka, sedangkan Isc adalah arus keluaran ketika rangkaian uji dihubung-singkat (Sumber: IEC 61643-11).</li>
    <li>Uji kombinasi menggunakan generator yang dapat menghasilkan tegangan dan arus puncak terkait sesuai kondisi rangkaian uji yang ditetapkan (Sumber: IEC 61643-11).</li>
    <li>Pemilihan SPD harus mempertimbangkan tingkat paparan, koordinasi proteksi, dan petunjuk pabrikan, bukan hanya membandingkan satu nilai Uoc atau Isc (Sumber: IEC 61643-12).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Uoc menyatakan tegangan puncak rangkaian terbuka, Isc arus puncak hubung-singkat, dan impedansi ekivalen generator ideal dapat dinyatakan sebagai Z = Uoc/Isc.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan rasio ideal, gunakan $Z=\frac{U_{oc}}{I_{sc}}$ dengan satuan volt per ampere atau ohm. Nilai ini tidak menggantikan bentuk gelombang, impedansi sumber, maupun kondisi uji yang ditentukan standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Uoc = 4.800 V dan Isc = 2.400 A, maka Z = 4.800 V ÷ 2.400 A = 2 Ω. Latihan 7.1: Hitung rasio Uoc/Isc untuk Uoc 3.600 V dan Isc 1.200 A.</p>
  <h4>Batas Cakupan</h4><p>Bagian ini menjelaskan notasi uji, bukan tata cara membangun atau mengoperasikan generator impuls.</p>
  <h4>Keterkaitan</h4><p>Nilai uji membantu membaca spesifikasi SPD sebelum koordinasi dengan Tipe 2 di hulu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Uoc sebagai tegangan yang selalu muncul pada terminal SPD saat terpasang adalah keliru.</p>
</details>

<details><summary><h3>B. Pemasangan di dekat soket, rack server, PLC, dan perangkat medis</h3></summary>
  <p><strong>Brief:</strong> Penempatan dekat beban mengurangi bagian instalasi yang masih rentan terhadap tegangan lebih transien.</p>
  <h4>Tujuan</h4><p>Menentukan prinsip penempatan dan pemasangan SPD Tipe 3 pada titik beban tanpa mengabaikan keselamatan instalasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pasang SPD sedekat mungkin dengan beban yang dilindungi dan minimalkan panjang konduktor sambungan sesuai petunjuk produsen (Sumber: IEC 61643-12).</li>
    <li>Pada rack server, pastikan proteksi sesuai sistem distribusi, pembumian, arus beban, dan kebutuhan kesinambungan layanan (Sumber: IEC 60364-5-53).</li>
    <li>Pada PLC, periksa apakah jalur yang perlu diproteksi adalah catu daya, sinyal, atau keduanya karena jenis port memerlukan pemilihan perangkat yang sesuai (Sumber: IEC 61643-21).</li>
    <li>Untuk perangkat medis, pemasangan wajib memperhatikan sistem kelistrikan lokasi medis dan persyaratan keselamatan peralatan; SPD tidak menggantikan kajian teknis fasilitas (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Panjang sambungan adalah panjang jalur konduktor antara terminal SPD, titik pembumian, dan konduktor aktif yang dilindungi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan pada beban dapat diperkirakan sebagai $U_{beban}\approx U_p+L\frac{di}{dt}$, dengan L sebagai induktansi sambungan dan di/dt laju perubahan arus. Tata letak, luas bidang rangkaian, dan konfigurasi pembumian memengaruhi tegangan aktual, sehingga pemeriksaan lapangan tetap diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk L sambungan 0,8 µH dan di/dt 1,5 kA/µs, jatuh tegangan induktif = 0,8 × 10⁻⁶ H × 1,5 × 10⁹ A/s = 1.200 V. Latihan 7.2: Hitung jatuh tegangan induktif jika L 0,5 µH dan di/dt 2,0 kA/µs.</p>
  <h4>Batas Cakupan</h4><p>Bagian ini tidak menetapkan rancangan khusus fasilitas medis atau pusat data yang harus ditelaah oleh tenaga kompeten.</p>
  <h4>Keterkaitan</h4><p>Penempatan yang benar baru efektif bila nilai Up dan koordinasi proteksi hulu sesuai kebutuhan beban.</p>
  <h4>Kesalahan umum</h4><p>Memasang SPD jauh dari beban dengan kabel panjang dapat menambah tegangan pada beban akibat induktansi sambungan.</p>
</details>

<details><summary><h3>C. Mengapa SPD Tipe 3 tidak boleh bekerja sendirian tanpa Tipe 2 di hulu</h3></summary>
  <p><strong>Brief:</strong> Tipe 3 merupakan proteksi halus dan umumnya tidak dirancang menanggung sendiri energi surja besar yang masuk dari jaringan.</p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi koordinasi bertingkat agar SPD titik beban tidak menerima beban yang melampaui kemampuan desainnya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>SPD hulu membatasi sebagian energi surja dan membantu mengurangi tekanan pada SPD yang dipasang lebih dekat ke beban (Sumber: IEC 61643-12).</li>
    <li>Tanpa koordinasi, energi dan arus yang mencapai Tipe 3 dapat melampaui kemampuan yang ditetapkan pabrikan (Sumber: IEC 61643-11).</li>
    <li>Koordinasi mencakup karakteristik proteksi, jarak atau elemen pemisah yang disyaratkan, serta ketentuan kombinasi perangkat dari produsen (Sumber: IEC 60364-5-53).</li>
    <li>Rancangan proteksi terhadap efek petir mempertimbangkan sistem secara menyeluruh, termasuk jalur masuk dan koordinasi perangkat (Sumber: IEC 62305-4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Koordinasi SPD adalah pengaturan perangkat bertingkat agar tiap perangkat bekerja dalam batas kemampuannya dan tingkat proteksi total sesuai dengan ketahanan peralatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat dasar proteksi dapat dinyatakan $U_{proteksi}\leq U_{w}$, dengan Uproteksi sebagai tegangan yang benar-benar sampai ke peralatan dan Uw sebagai ketahanan impuls peralatan. Verifikasi koordinasi dilakukan memakai data pabrikan dan ketentuan instalasi, bukan dengan menganggap nilai Up perangkat hulu dan hilir dapat dijumlahkan begitu saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Uw peralatan 2.500 V dan perkiraan Uproteksi di terminal beban 1.900 V, margin tegangan = 2.500 V − 1.900 V = 600 V; hasil ini memenuhi perbandingan dasar, tetapi belum membuktikan koordinasi perangkat. Latihan 7.3: Hitung margin jika Uw 2.000 V dan Uproteksi 1.650 V.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan sederhana ini tidak menggantikan pemeriksaan arus surja, perlindungan cadangan, maupun ketentuan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Setelah proteksi hulu dipastikan, nilai Up dan sambungan Tipe 3 dinilai pada titik beban.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Tipe 3 dapat menggantikan Tipe 2 mengabaikan perbedaan fungsi dan kapasitas perangkat.</p>
</details>

<details><summary><h3>D. Batas tegangan proteksi Up untuk peralatan elektronik tegangan rendah</h3></summary>
  <p><strong>Brief:</strong> Nilai Up harus dinilai bersama tegangan yang timbul pada sambungan dan ketahanan impuls peralatan.</p>
  <h4>Tujuan</h4><p>Memilih sasaran tegangan proteksi dengan membandingkannya terhadap ketahanan impuls peralatan yang dilindungi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Up merupakan tingkat tegangan proteksi SPD yang dinyatakan menurut kondisi uji standar, bukan jaminan tegangan maksimum di semua titik instalasi (Sumber: IEC 61643-11).</li>
    <li>Koordinasi instalasi mempertimbangkan tegangan lebih sementara, kategori peralatan, dan tegangan impuls yang dapat ditahan (Sumber: IEC 60364-4-44).</li>
    <li>Nilai Up harus dipilih dengan memperhatikan tegangan kerja sistem dan karakteristik perangkat yang akan dilindungi (Sumber: IEC 61643-12).</li>
    <li>Penerapan persyaratan proteksi instalasi tegangan rendah harus mengikuti edisi PUIL yang berlaku untuk proyek terkait (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Up adalah tingkat tegangan proteksi SPD, sedangkan Uw adalah tegangan impuls ketahanan yang dinyatakan untuk peralatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemeriksaan dasar $U_{proteksi}=U_p+\Delta U_{sambungan}\leq U_w$, dengan ΔUsambungan sebagai tambahan tegangan akibat sambungan dan konfigurasi instalasi. Pastikan nilai pembanding berasal dari spesifikasi yang relevan dan margin desain mengikuti standar serta produsen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Up = 1.200 V, tambahan tegangan sambungan = 350 V, dan Uw = 2.000 V, maka Uproteksi = 1.200 V + 350 V = 1.550 V; margin = 2.000 V − 1.550 V = 450 V. Latihan 7.4: Hitung Uproteksi dan marginnya untuk Up 900 V, tambahan 280 V, serta Uw 1.800 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu batas Up universal untuk seluruh perangkat elektronik karena ketahanan impuls dan kondisi pemasangan berbeda.</p>
  <h4>Keterkaitan</h4><p>Nilai Up yang sesuai tetap memerlukan sambungan pendek dan koordinasi dengan tingkat proteksi hulu.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan Up langsung dengan Uw tanpa memperhitungkan tambahan tegangan sambungan dapat menghasilkan penilaian terlalu optimistis.</p>
</details>

<details><summary><h3>E. Koordinasi jarak efektif dan proteksi soket berstandar industri</h3></summary>
  <p><strong>Brief:</strong> Jarak, tata letak kabel, dan kesesuaian produk menentukan efektivitas proteksi soket.</p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa jarak efektif bukan sekadar ukuran kabel, melainkan bagian dari koordinasi proteksi antara SPD dan beban.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Jarak antara SPD dan beban dapat memengaruhi tegangan yang sampai ke peralatan akibat induktansi kabel dan rambatan transien (Sumber: IEC 61643-12).</li>
    <li>Jika jarak atau konfigurasi tidak sesuai rekomendasi produsen, diperlukan evaluasi proteksi tambahan dekat beban (Sumber: IEC 60364-5-53).</li>
    <li>SPD untuk jaringan daya dan SPD untuk jalur sinyal memiliki ruang lingkup karakteristik yang berbeda dan tidak boleh dipertukarkan tanpa verifikasi (Sumber: IEC 61643-21).</li>
    <li>Perangkat proteksi harus dipilih dan dipasang sesuai ketentuan instalasi nasional yang berlaku pada lokasi pekerjaan (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak efektif adalah jarak pemasangan yang masih memungkinkan proteksi memenuhi koordinasi dan batas tegangan pada terminal beban dalam konfigurasi nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan tambahan tegangan kabel dapat dihitung dengan $\Delta U=L\frac{di}{dt}$. Prosedurnya ialah memeriksa petunjuk kombinasi SPD, panjang dan rute konduktor, sambungan pembumian, serta kesesuaian perangkat soket dengan tegangan dan arus beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada L jalur 0,6 µH dan di/dt 0,9 kA/µs, ΔU = 0,6 × 10⁻⁶ H × 0,9 × 10⁹ A/s = 540 V. Latihan 7.5: Hitung ΔU untuk L 0,4 µH dan di/dt 1,25 kA/µs.</p>
  <h4>Batas Cakupan</h4><p>Penghitungan induktif sederhana bukan pengganti uji sistem atau petunjuk jarak maksimum spesifik dari produsen.</p>
  <h4>Keterkaitan</h4><p>Proteksi soket menjadi lapisan akhir yang efektif jika kompatibel dengan SPD hulu serta beban yang terhubung.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap soket ber-SPD setara dapat mengabaikan rating, jenis port, kondisi pembumian, dan koordinasi sistem.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Koordinasi Energi Antar Tingkat SPD (Cascade Protection)</h2></summary>
<p><strong>Catatan:</strong> Koordinasi bertingkat harus diverifikasi terhadap karakteristik surja, instalasi, dan data uji pabrikan; jarak kabel tertentu bukan jaminan universal.</p>

<details><summary><h3>A. Prinsip pembagian energi agar SPD hilir tidak rusak oleh arus petir hulu</h3></summary>
<p><strong>Brief:</strong> SPD bertingkat membatasi tegangan dan membagi tugas penyaluran arus surja sesuai kemampuan tiap tingkat.</p>
<h4>Tujuan</h4><p>Memahami bagaimana koordinasi yang benar mengurangi energi yang harus ditangani SPD hilir.</p>
<h4>Poin bahasan</h4><ul>
<li>SPD hulu menyalurkan sebagian arus surja dan membatasi tegangan, sedangkan SPD hilir menangani tegangan sisa sesuai tingkat perlindungan dan kemampuan arusnya (Sumber: IEC 61643-12).</li>
<li>Pembagian energi bergantung pada bentuk gelombang, impedansi pengawatan, tegangan proteksi, serta karakteristik dinamis setiap SPD (Sumber: IEC 62305-4).</li>
<li>Koordinasi harus mempertimbangkan lokasi pemasangan dan sistem instalasi, bukan hanya nilai arus nominal pada label (Sumber: IEC 60364-5-53).</li>
<li>Pemilihan dan pemasangan perangkat proteksi surja perlu mengikuti persyaratan instalasi yang berlaku di Indonesia (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Energi surja $W$ adalah integral daya sesaat selama surja, sedangkan $i(t)$ dan $u(t)$ masing-masing menyatakan arus dan tegangan terhadap waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Energi yang diserap secara ideal dihitung dengan $W=\int_{t_0}^{t_1}u(t)i(t)\,dt$; pembagian energi nyata harus ditetapkan dari data uji koordinasi, bukan dari rumus pembagi tegangan statis saja. Periksa bentuk gelombang yang relevan, arus maksimum, tegangan proteksi, serta ketahanan SPD hilir terhadap kondisi surja yang telah dikoordinasikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada model ilustratif, SPD hulu menyerap 1.260 J dari energi surja 1.800 J; energi tersisa pada model adalah $1.800-1.260=540$ J. Persentase yang terserap hulu ialah $1.260/1.800\times100=70\%$, sehingga model menyisakan 30%; angka ini bukan prediksi pembagian energi instalasi nyata. Latihan 8.1: Jika model surja 2.400 J dan tingkat hulu menyerap 1.560 J, hitung energi serta persentase yang tersisa.</p>
<h4>Batas Cakupan</h4><p>Contoh energi ini hanya aritmetika model dan tidak menggantikan pengujian koordinasi SPD yang dinyatakan pabrikan.</p>
<h4>Keterkaitan</h4><p>Prinsip pembagian energi menjadi dasar pemilihan pemisah listrik dan evaluasi arus sisa di tingkat hilir.</p>
<h4>Kesalahan umum</h4><p>Menganggap arus atau energi terbagi tetap berdasarkan rasio nominal tanpa memperhitungkan bentuk gelombang dan impedansi rangkaian.</p>
</details>

<details><summary><h3>B. Induktansi pemisah (decoupling coil) vs panjang kabel minimum 10 m</h3></summary>
<p><strong>Brief:</strong> Induktansi atau panjang penghantar dapat membantu koordinasi, tetapi nilai minimum 10 m tidak berlaku sebagai aturan universal.</p>
<h4>Tujuan</h4><p>Menilai fungsi impedansi pemisah dan batas penggunaan aturan praktis panjang kabel.</p>
<h4>Poin bahasan</h4><ul>
<li>Impedansi antara SPD hulu dan hilir dapat membantu membatasi interaksi arus dan tegangan selama surja (Sumber: IEC 61643-12).</li>
<li>Tegangan induktif bergantung pada laju perubahan arus dan induktansi efektif jalur, bukan panjang kabel saja (Sumber: IEC 62305-4).</li>
<li>Jika jarak instalasi terlalu pendek untuk koordinasi yang dinyatakan pabrikan, gunakan perangkat decoupling yang sesuai dan terkoordinasi (Sumber: IEC 60364-5-53).</li>
<li>Aturan jarak kabel harus dibaca bersama petunjuk produk dan ketentuan instalasi, bukan dijadikan angka wajib untuk semua sistem (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Decoupling coil adalah induktor seri yang dirancang untuk memberi impedansi pemisah; $L$ adalah induktansi dan $di/dt$ adalah laju perubahan arus.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan induktif, $u_L=L\,di/dt$; gunakan parameter komponen serta bentuk gelombang yang sesuai. Verifikasi jarak atau induktor yang dipersyaratkan dengan tabel koordinasi pabrikan dan persyaratan pemasangan, karena kabel juga memiliki induktansi parasit serta kopling ke penghantar lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk induktansi efektif 18 µH dan kenaikan arus 3 kA dalam 6 µs, $di/dt=3.000/0{,}000006=500.000.000$ A/s; maka $u_L=18\times10^{-6}\times500.000.000=9.000$ V. Nilai ini adalah tegangan induktif model, bukan tegangan pasti pada terminal SPD. Latihan 8.2: Hitung tegangan induktif untuk 24 µH dengan kenaikan 2,4 kA dalam 8 µs.</p>
<h4>Batas Cakupan</h4><p>Perhitungan tidak menetapkan panjang kabel ekuivalen atau menggantikan data impedansi dan uji koordinasi produk.</p>
<h4>Keterkaitan</h4><p>Pemilihan decoupling berpengaruh pada koordinasi SPD terpisah dan arus yang mencapai SPD hilir.</p>
<h4>Kesalahan umum</h4><p>Menganggap kabel 10 m selalu cukup atau selalu wajib tanpa memeriksa jenis SPD, konfigurasi, dan arahan pabrikan.</p>
</details>

<details><summary><h3>C. Koordinasi SPD Tipe 1+2 terpadu vs dua unit terpisah</h3></summary>
<p><strong>Brief:</strong> Perangkat terpadu dan susunan dua unit dapat sama-sama digunakan bila rating dan koordinasinya sesuai dengan kondisi instalasi.</p>
<h4>Tujuan</h4><p>Membandingkan cara mengevaluasi perangkat Tipe 1+2 terpadu dengan SPD Tipe 1 dan Tipe 2 terpisah.</p>
<h4>Poin bahasan</h4><ul>
<li>Perangkat gabungan harus memiliki klasifikasi, rating, dan deklarasi kinerja yang sesuai dengan paparan surja di lokasi (Sumber: IEC 61643-11).</li>
<li>Dua unit terpisah memerlukan verifikasi koordinasi energi dan tegangan proteksi pada konfigurasi pengawatan yang digunakan (Sumber: IEC 61643-12).</li>
<li>Panjang sambungan, perlindungan arus lebih, dan cara pemasangan memengaruhi kinerja perlindungan pada instalasi (Sumber: IEC 60364-5-53).</li>
<li>Pemilihan perangkat harus mempertimbangkan kebutuhan proteksi sistem dan ketentuan instalasi setempat (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SPD Tipe 1+2 terpadu menggabungkan fungsi pengujian Tipe 1 dan Tipe 2 dalam satu rakitan, sedangkan susunan terpisah menggunakan perangkat berbeda pada lokasi yang dikoordinasikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tegangan total yang sampai ke peralatan dapat diperkirakan dengan $U_{\mathrm{total}}=U_p+L_{\mathrm{jalur}}\,di/dt$ sebagai pendekatan untuk kontribusi induktif sambungan. Bandingkan nilai tersebut dan ketahanan impuls peralatan dengan data produk serta panjang sambungan aktual; jangan menganggap rating gabungan otomatis setara dengan susunan dua unit tertentu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: SPD terpadu memiliki $U_p=1{,}5$ kV; pada model sambungan dengan $L=1{,}2$ µH dan $di/dt=0{,}5$ kA/µs, kontribusi induktif ialah $1{,}2\times10^{-6}\times0{,}5\times10^9=600$ V = 0,6 kV. Perkiraan $U_{\mathrm{total}}=1{,}5+0{,}6=2{,}1$ kV; ini bukan nilai uji produk. Latihan 8.3: Untuk $U_p=1{,}2$ kV, $L=1{,}5$ µH, dan $di/dt=0{,}4$ kA/µs, hitung perkiraan tegangan total.</p>
<h4>Batas Cakupan</h4><p>Perbandingan tidak menyatakan salah satu konfigurasi selalu unggul; kesesuaian bergantung pada desain dan data uji.</p>
<h4>Keterkaitan</h4><p>Konfigurasi terpadu atau terpisah menentukan kebutuhan pemisah dan metode verifikasi koordinasi.</p>
<h4>Kesalahan umum</h4><p>Membandingkan perangkat hanya dari label Tipe 1 atau Tipe 2 tanpa memeriksa rating, $U_p$, pengawatan, dan koordinasinya.</p>
</details>

<details><summary><h3>D. Pengujian koordinasi energi antar merek berbeda dan risiko ketidaksesuaian</h3></summary>
<p><strong>Brief:</strong> SPD dari merek berbeda tidak boleh dianggap terkoordinasi hanya karena klasifikasi tipenya sama.</p>
<h4>Tujuan</h4><p>Menetapkan bukti teknis yang perlu diperiksa sebelum menggabungkan SPD berbeda merek.</p>
<h4>Poin bahasan</h4><ul>
<li>Karakteristik pembatasan tegangan dan respons surja harus dinilai terhadap konfigurasi pasangan SPD yang digunakan (Sumber: IEC 61643-12).</li>
<li>Pengujian dan deklarasi kinerja perangkat mengikuti kategori serta metode uji yang relevan untuk jenis SPD (Sumber: IEC 61643-11).</li>
<li>Koordinasi perlindungan perlu memperhitungkan bentuk surja dan sistem yang dilindungi, termasuk jalur kabel dan pembumian (Sumber: IEC 62305-4).</li>
<li>Persyaratan penerapan SPD pada instalasi harus sesuai dengan aturan nasional yang berlaku (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ketidaksesuaian koordinasi terjadi ketika karakteristik respons atau pembagian tegangan dan arus antarperangkat menyebabkan salah satu SPD menerima tekanan melebihi kemampuan yang dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Energi uji dapat dinyatakan sebagai $W=\int u(t)i(t)\,dt$, tetapi nilai hasil integrasi satu SPD saja tidak membuktikan koordinasi pasangan. Minta bukti uji atau tabel kompatibilitas untuk kombinasi perangkat, konfigurasi, dan panjang pengawatan yang relevan; bila tidak tersedia, minta verifikasi teknis sebelum pemasangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada rekaman uji ilustratif, arus dan tegangan SPD bernilai tetap rata-rata 2,4 kA dan 320 V selama 20 µs; energi pendekatan ialah $W=2.400\times320\times20\times10^{-6}=15{,}36$ J. Pemeriksaan perkalian: $2.400\times320=768.000$ W, lalu $768.000\times0{,}000020=15{,}36$ J. Nilai ini tidak mengesahkan koordinasi antar merek. Latihan 8.4: Hitung energi pendekatan bila nilai rata-rata 1,8 kA, 450 V, dan durasi 16 µs.</p>
<h4>Batas Cakupan</h4><p>Contoh merupakan pendekatan gelombang persegi dan tidak menggantikan analisis rekaman gelombang maupun pengujian tersertifikasi.</p>
<h4>Keterkaitan</h4><p>Bukti koordinasi antar merek membantu memilih pasangan SPD Tipe 1, Tipe 2, atau perangkat gabungan.</p>
<h4>Kesalahan umum</h4><p>Menganggap kesamaan merek tidak relevan atau, sebaliknya, bahwa perbedaan merek otomatis berarti tidak kompatibel tanpa memeriksa data teknis.</p>
</details>

<details><summary><h3>E. Studi perhitungan arus sisa menuju SPD Tipe 2 pada surja besar</h3></summary>
<p><strong>Brief:</strong> Estimasi arus sisa harus memakai model jalur yang dinyatakan jelas dan dikonfirmasi dengan data surja serta koordinasi.</p>
<h4>Tujuan</h4><p>Melatih perhitungan arus cabang menuju SPD Tipe 2 tanpa menyamakan model sederhana dengan hasil instalasi nyata.</p>
<h4>Poin bahasan</h4><ul>
<li>Arus yang mencapai SPD hilir dipengaruhi pembagian arus pada jalur paralel dan impedansi transien jalur tersebut (Sumber: IEC 61643-12).</li>
<li>Kemampuan arus SPD harus dinilai menurut bentuk gelombang dan klasifikasi pengujian yang dinyatakan (Sumber: IEC 61643-11).</li>
<li>Rute konduktor, sambungan pembumian, dan susunan instalasi dapat memengaruhi tegangan serta arus surja pada perangkat (Sumber: IEC 60364-5-53).</li>
<li>Analisis perlindungan terhadap surja perlu selaras dengan rancangan proteksi sistem dan instalasi terkait (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$I_T$ adalah arus total pada model, $I_2$ arus cabang menuju SPD Tipe 2, dan $Z_2$ serta $Z_a$ impedansi model cabang SPD dan jalur alternatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sumber arus ideal yang membagi arus pada dua impedansi paralel, $I_2=I_T\,Z_a/(Z_2+Z_a)$. Terapkan hanya sebagai estimasi model dengan impedansi efektif yang sesuai pada surja; arus impuls nyata dapat bersifat nonlinier dan memerlukan data atau simulasi tervalidasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk model surja $I_T=15{,}6$ kA, $Z_2=2{,}4$ Ω, dan $Z_a=1{,}2$ Ω, arus menuju cabang SPD Tipe 2 ialah $15{,}6\times1{,}2/(2{,}4+1{,}2)=18{,}72/3{,}6=5{,}2$ kA. Cek: faktor cabang $1{,}2/3{,}6=1/3$, sehingga $15{,}6/3=5{,}2$ kA. Latihan 8.5: Untuk $I_T=21$ kA, $Z_2=3{,}5$ Ω, dan $Z_a=1{,}4$ Ω, hitung arus cabang SPD Tipe 2 pada model ini.</p>
<h4>Batas Cakupan</h4><p>Model pembagi arus resistif ini bukan pengganti evaluasi impedansi transien, karakteristik SPD nonlinier, atau pengukuran lapangan.</p>
<h4>Keterkaitan</h4><p>Hasil estimasi membantu menilai apakah arus yang diperkirakan selaras dengan koordinasi dan rating SPD hilir.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pembagi arus sederhana sebagai nilai pasti lalu mengabaikan bentuk gelombang, tegangan sisa, dan toleransi perangkat.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Pemilihan SPD Berdasarkan Sistem Pembumian TN, TT, dan IT</h2></summary>
<p><strong>Catatan:</strong> Pilihan konfigurasi dan Uc harus diverifikasi terhadap sistem aktual, petunjuk pabrikan, serta edisi standar yang berlaku.</p>

<details><summary><h3>A. Konfigurasi koneksi 3+0, 4+0, 3+1, dan 1+1 pada sistem tiga fasa</h3></summary>
  <p><strong>Brief:</strong> Konfigurasi menunjukkan jumlah dan susunan elemen proteksi antara penghantar aktif, netral, dan PE.</p>
  <h4>Tujuan</h4><p>Membedakan jalur proteksi SPD agar pemilihannya sesuai susunan jaringan dan pembumian.</p>
  <h4>Poin bahasan</h4><ul>
    <li>3+0 umumnya berarti tiga elemen proteksi dari L1, L2, dan L3 ke PE; konfigurasi ini tidak dengan sendirinya memberi jalur proteksi N-PE. (Sumber: IEC 61643-11).</li>
    <li>4+0 umumnya menambahkan elemen keempat pada N-PE, sedangkan 3+1 memakai tiga elemen L- N dan satu elemen khusus N-PE; arti simbol harus dikonfirmasi pada diagram produk. (Sumber: IEC 61643-12).</li>
    <li>1+1 lazim menggambarkan dua elemen berurutan, L-N dan N-PE, tetapi bukan pengganti konfigurasi tiga fasa lengkap tanpa rancangan khusus. (Sumber: IEC 60364-5-53).</li>
    <li>Konfigurasi harus mempertahankan koordinasi proteksi, sambungan PE yang benar, dan kinerja yang dinyatakan pabrikan. (Sumber: IEC 62305-4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>L ialah penghantar fasa, N netral, PE penghantar proteksi, dan tanda “+” menyatakan susunan elemen proteksi yang maknanya perlu dibaca dari diagram SPD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem tiga fasa dengan netral, hitung jumlah penghantar aktif yang dilindungi: $n_L=3$; kemudian cocokkan setiap jalur L-N, L-PE, atau N-PE dengan diagram rangkaian dan sistem pembumian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada jaringan 3 fasa + N, terdapat $3+1=4$ elemen pada susunan 3+1; tiga elemen menangani jalur L-N dan satu elemen menangani N-PE, sehingga jumlahnya tepat empat. Latihan 9.1: Gambarkan jalur proteksi pada SPD 3+1 dan jelaskan jalur yang tidak ditunjukkan oleh tiga elemen L-N.</p>
  <h4>Batas Cakupan</h4><p>Penamaan konfigurasi tidak menggantikan pemeriksaan diagram, kelas uji, atau batas operasi produk.</p>
  <h4>Keterkaitan</h4><p>Susunan ini menjadi dasar pemilihan konfigurasi khusus untuk TN, TT, dan IT pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap notasi 3+1 dan 4+0 selalu memiliki arti sambungan yang sama pada semua produk.</p>
</details>

<details><summary><h3>B. Pemilihan Uc pada sistem TN-S dan TN-C-S (275 V, 320 V, atau 350 V)</h3></summary>
  <p><strong>Brief:</strong> Uc dipilih agar SPD dapat beroperasi pada tegangan kontinu maksimum yang mungkin muncul di antara terminalnya.</p>
  <h4>Tujuan</h4><p>Menentukan Uc dengan mempertimbangkan tegangan sistem, mode proteksi, dan kondisi operasi jaringan TN.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Uc adalah tegangan operasi kontinu maksimum SPD untuk mode atau terminal tertentu, bukan tegangan nominal sistem secara langsung. (Sumber: IEC 61643-11).</li>
    <li>Pada jaringan 230/400 V, 275 V lazim dipertimbangkan untuk mode L-N atau L-PE yang mengalami sekitar 230 V, setelah pemeriksaan kondisi sistem. (Sumber: IEC 60364-5-53).</li>
    <li>Nilai 320 V atau 350 V dapat memberi margin lebih terhadap kenaikan tegangan kontinu, tetapi umumnya menaikkan tegangan proteksi Up yang perlu diperiksa terhadap ketahanan peralatan. (Sumber: IEC 61643-12).</li>
    <li>Pada TN-C-S, peralihan PEN menjadi N dan PE serta kemungkinan kondisi abnormal harus diperhitungkan saat menentukan mode dan Uc. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Uc ialah tegangan kontinu maksimum pada terminal SPD; Up ialah tingkat proteksi tegangan yang dinyatakan pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mode L-N pada sistem nominal 230 V, verifikasi syarat praktis $U_c \geq U_{L-N,\mathrm{maks}}$; lalu pastikan $U_p$ tetap di bawah ketahanan impuls peralatan dengan margin koordinasi yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tegangan maksimum terukur L-N adalah 253 V, margin Uc 275 V ialah $275-253=22$ V; untuk 320 V ialah $320-253=67$ V; untuk 350 V ialah $350-253=97$ V. Nilai dengan margin lebih besar belum tentu terbaik bila Up tidak memenuhi koordinasi. Latihan 9.2: Bandingkan margin ketiga pilihan Uc bila tegangan maksimum L-N yang ditetapkan adalah 246 V.</p>
  <h4>Batas Cakupan</h4><p>Angka Uc pada contoh bukan rekomendasi universal; nilai akhir mengikuti tegangan aktual, mode proteksi, dan data produk.</p>
  <h4>Keterkaitan</h4><p>Keputusan Uc berkaitan langsung dengan tegangan kerja, Up, dan ketahanan impuls peralatan yang dilindungi.</p>
  <h4>Kesalahan umum</h4><p>Memilih Uc tertinggi tanpa memeriksa apakah Up masih cukup rendah untuk melindungi peralatan.</p>
</details>

<details><summary><h3>C. Kewajiban konfigurasi 3+1 (N-PE spark gap) pada sistem pembumian TT</h3></summary>
  <p><strong>Brief:</strong> Pada TT, susunan 3+1 sering dipilih agar proteksi N-PE memakai elemen yang sesuai dan tidak membentuk jalur arus bocor yang tidak dikehendaki.</p>
  <h4>Tujuan</h4><p>Menjelaskan alasan teknis memilih elemen N-PE khusus pada sistem TT tanpa menganggap satu konfigurasi wajib untuk semua keadaan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada susunan 3+1 yang lazim, tiga elemen menghubungkan L-N dan elemen keempat, berupa spark gap, menghubungkan N-PE. (Sumber: IEC 61643-12).</li>
    <li>Elemen spark gap N-PE membantu membatasi arus susulan dan arus bocor pada jalur ke bumi, sesuai karakteristik produk yang diuji. (Sumber: IEC 61643-11).</li>
    <li>Pemilihan harus memperhitungkan RCD, skema proteksi gangguan, sambungan PE, serta petunjuk pemasangan pabrikan. (Sumber: IEC 60364-5-53).</li>
    <li>Persyaratan pemasangan mengikuti ketentuan instalasi nasional yang berlaku; jangan menyimpulkan kewajiban universal hanya dari nama konfigurasi. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>TT ialah sistem dengan titik netral sumber dibumikan dan bagian konduktif terbuka instalasi terhubung ke elektroda bumi tersendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa koordinasi RCD dengan arus bocor SPD: $I_{\Delta,\mathrm{SPD}}$ harus sesuai batas operasi dan ketentuan pabrikan; verifikasi pula tegangan kerja serta kemampuan elemen N-PE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SPD memiliki arus bocor total terukur 0,8 mA dan RCD berarus operasi nominal 30 mA; perbandingan arusnya $0,8/30=0,0267$, atau sekitar 2,67%. Angka ini saja tidak membuktikan koordinasi aman karena arus transien, toleransi, dan ketentuan pabrikan tetap harus diperiksa. Latihan 9.3: Sebutkan tiga pemeriksaan yang diperlukan sebelum memasang SPD 3+1 pada TT dengan RCD 30 mA.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan ini bukan penetapan bahwa 3+1 wajib pada setiap instalasi TT tanpa pengecualian atau pemeriksaan standar.</p>
  <h4>Keterkaitan</h4><p>Pemilihan elemen N-PE harus dibaca bersama risiko RCD dan kesesuaian konfigurasi terhadap sistem TT.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua SPD 3+1 memiliki karakteristik arus bocor dan koordinasi RCD yang identik.</p>
</details>

<details><summary><h3>D. Pemilihan Uc lebih tinggi pada sistem IT terhadap tegangan fasa-fasa</h3></summary>
  <p><strong>Brief:</strong> Pada sistem IT, tegangan terhadap bumi saat gangguan bumi pertama dapat meningkat sehingga Uc mode fasa-bumi perlu dipilih dengan cermat.</p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa tegangan fasa-fasa menjadi pertimbangan penting bagi Uc SPD pada sistem IT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada IT, titik aktif sumber tidak dibumikan langsung atau dibumikan melalui impedansi, sehingga potensial terhadap bumi bergantung pada kondisi jaringan. (Sumber: IEC 60364-4-44).</li>
    <li>Ketika terjadi gangguan bumi pertama, tegangan fasa sehat terhadap bumi dapat mendekati tegangan fasa-fasa nominal. (Sumber: IEC 60364-5-53).</li>
    <li>Karena itu, Uc mode L-PE sering dipilih dengan mempertimbangkan tegangan fasa-fasa sistem dan kondisi gangguan yang diperkirakan. (Sumber: IEC 61643-12).</li>
    <li>Rancangan harus mempertimbangkan pemantauan isolasi, cara deteksi gangguan bumi, dan batas penggunaan yang dinyatakan pabrikan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan fasa-fasa ialah tegangan antara dua fasa, sedangkan Uc L-PE ialah tegangan kontinu maksimum SPD di antara terminal fasa dan PE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem seimbang, $U_{LL}=\sqrt{3}\,U_{LN}$; bandingkan Uc mode L-PE dengan tegangan fasa-bumi maksimum yang mungkin, termasuk keadaan gangguan pertama, bukan hanya tegangan nominal fasa-netral.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem IT 230/400 V, $U_{LL}=\sqrt{3}\times230=398{,}37$ V, atau sekitar 400 V; evaluasi Uc L-PE terhadap potensi mendekati 400 V dan pilih nilai produk yang sesuai data serta standar. Latihan 9.4: Hitung tegangan fasa-fasa sistem dengan tegangan fasa-netral 240 V, lalu jelaskan implikasinya bagi pemilihan Uc L-PE.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan seimbang tidak menggantikan analisis kondisi gangguan, ketidakseimbangan, atau petunjuk pabrikan.</p>
  <h4>Keterkaitan</h4><p>Pemilihan Uc pada IT terkait langsung dengan pengawasan isolasi dan perilaku jaringan saat gangguan bumi pertama.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan fasa-netral nominal sebagai satu-satunya dasar Uc L-PE pada sistem IT.</p>
</details>

<details><summary><h3>E. Kesalahan fatal memasang SPD mode bersama 4+0 langsung pada sistem TT</h3></summary>
  <p><strong>Brief:</strong> SPD 4+0 tidak boleh dipasang langsung pada TT hanya berdasarkan label konfigurasi tanpa memeriksa jalur N-PE dan koordinasi proteksinya.</p>
  <h4>Tujuan</h4><p>Mencegah sambungan yang dapat menimbulkan arus bocor, operasi RCD yang tidak dikehendaki, atau gangguan keselamatan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konfigurasi yang menghubungkan setiap penghantar, termasuk N, ke PE dapat membentuk jalur N-PE yang tidak sesuai untuk instalasi TT bila perangkat dan rancangan tidak mengizinkannya. (Sumber: IEC 60364-5-53).</li>
    <li>Arus bocor kontinu atau sambungan yang keliru dapat menyebabkan RCD bekerja, tetapi kegagalan RCD bukan satu-satunya risiko yang harus dinilai. (Sumber: IEC 60364-4-44).</li>
    <li>Pada TT, periksa pemisahan N dan PE, pembumian, perlindungan gangguan, serta kesesuaian rangkaian SPD terhadap konfigurasi sistem. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
    <li>Gunakan hanya konfigurasi yang dinyatakan cocok untuk aplikasi tersebut dan ikuti diagram serta petunjuk pemasangan pabrikan. (Sumber: IEC 61643-11).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Mode bersama ialah proteksi antara penghantar aktif dan PE; istilah 4+0 harus ditafsirkan berdasarkan rangkaian internal yang sesungguhnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk TT, tinjau arus gangguan bumi dengan hubungan umum $I_d \approx U_0/(R_A+R_B)$; hasilnya harus dinilai bersama waktu pemutusan, RCD, dan parameter sistem, bukan dijadikan satu-satunya kriteria SPD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $U_0=230$ V, $R_A=40$ Ω, dan $R_B=10$ Ω, maka $I_d\approx230/(40+10)=230/50=4{,}6$ A. Nilai ilustratif ini menunjukkan pentingnya evaluasi proteksi gangguan dan tidak membenarkan sambungan N-PE langsung oleh SPD. Latihan 9.5: Pada TT dengan RCD, daftar pemeriksaan yang harus dilakukan sebelum mempertimbangkan SPD berlabel 4+0.</p>
  <h4>Batas Cakupan</h4><p>Pelarangan di sini ditujukan pada pemasangan langsung tanpa verifikasi, bukan penilaian semua produk atau rangkaian yang memakai istilah 4+0.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi pembahasan konfigurasi 3+1, Uc, dan koordinasi RCD pada sistem TT.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SPD 4+0 aman untuk TT karena jumlah terminalnya cocok dengan tiga fasa dan netral.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Panjang Kabel Sambungan, Induktansi, dan Aturan 0,5 Meter</h2></summary>
<p><strong>Catatan:</strong> Aturan panjang sambungan harus diterapkan dengan memperhatikan geometri kabel, konfigurasi instalasi, dan petunjuk produsen SPD.</p>

<details><summary><h3>A. Pengaruh induktansi kabel sekitar 1 mikrohenry per meter pada di/dt tinggi</h3></summary>
<p><strong>Brief:</strong> Kabel sambungan dapat menambah tegangan induktif yang berarti saat arus surja berubah sangat cepat.</p>
<h4>Tujuan</h4><p>Menjelaskan mengapa panjang dan susunan kabel memengaruhi tegangan yang muncul pada sambungan SPD ketika terjadi surja.</p>
<h4>Poin bahasan</h4><ul>
<li>Induktansi kabel lurus dapat berada pada orde sekitar 1 mikrohenry per meter, tetapi nilai sebenarnya bergantung pada geometri penghantar dan jalur balik arus. (Sumber: IEC 61643-12).</li>
<li>Perubahan arus yang cepat menghasilkan tegangan induktif pada kabel sesuai hubungan antara induktansi dan laju perubahan arus. (Sumber: IEC 62305-4).</li>
<li>Panjang kabel yang bertambah umumnya meningkatkan induktansi sambungan jika konfigurasi penghantar lainnya tetap sebanding. (Sumber: IEC 60364-5-53).</li>
<li>Nilai induktansi per meter adalah pendekatan untuk perkiraan awal, bukan nilai tetap yang berlaku bagi setiap jenis kabel dan tata letak. (Sumber: IEC 61643-11).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Induktansi $L$ dinyatakan dalam henry, arus $i$ dalam ampere, dan laju perubahan arus $di/dt$ dalam ampere per detik.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk perkiraan awal, gunakan $L \approx l \times 1\,\mu\text{H/m}$, dengan $l$ panjang jalur kabel dalam meter; kemudian hitung tegangan induktif menggunakan $U_L=L\times di/dt$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kabel sepanjang 0,8 m diperkirakan memiliki $L=0,8\times1=0,8\,\mu\text{H}=0,0000008\,\text{H}$. Jika $di/dt=3.000\,\text{A}/\mu\text{s}=3.000.000.000\,\text{A/s}$, maka $U_L=0,0000008\times3.000.000.000=2.400\,\text{V}$. Latihan 10.A: Hitung perkiraan tegangan induktif pada kabel 0,6 m ketika laju perubahan arus 1.500 A/µs.</p>
<h4>Batas Cakupan</h4><p>Perkiraan ini tidak menggantikan data induktansi hasil pengukuran atau informasi instalasi dari produsen.</p>
<h4>Keterkaitan</h4><p>Konsep ini menjadi dasar penilaian jatuh tegangan induktif pada sambungan SPD.</p>
<h4>Kesalahan umum</h4><p>Menganggap angka 1 µH/m sebagai nilai pasti tanpa mempertimbangkan jarak antar-penghantar dan jalur balik arus.</p>
</details>

<details><summary><h3>B. Perhitungan tambahan jatuh tegangan induktif U_L = L × di/dt</h3></summary>
<p><strong>Brief:</strong> Tegangan pada sambungan SPD dapat mencakup tegangan induktif selain tegangan proteksi yang dinyatakan untuk perangkat.</p>
<h4>Tujuan</h4><p>Menghitung kontribusi induktansi kabel terhadap tegangan efektif yang dapat muncul pada beban saat surja.</p>
<h4>Poin bahasan</h4><ul>
<li>Persamaan $U_L=L\times di/dt$ menunjukkan bahwa tegangan induktif meningkat seiring kenaikan induktansi atau laju perubahan arus. (Sumber: IEC 61643-12).</li>
<li>Untuk mengubah mikrohenry menjadi henry, kalikan nilai dalam mikrohenry dengan $10^{-6}$ sebelum memasukkannya ke persamaan SI. (Sumber: IEC 62305-4).</li>
<li>Perkiraan $U_L$ harus memperhitungkan panjang jalur arus yang relevan dan bentuk susunan konduktor pada sambungan SPD. (Sumber: IEC 60364-5-53).</li>
<li>Penilaian tegangan pada beban perlu memperhatikan koordinasi SPD dan kondisi instalasi, bukan hanya satu nilai tegangan perangkat. (Sumber: IEC 61643-11).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$U_L$ ialah tegangan induktif dalam volt, $L$ ialah induktansi jalur dalam henry, dan $di/dt$ ialah laju perubahan arus dalam ampere per detik.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan $U_L=L\times di/dt$ dengan satuan SI; untuk penilaian konservatif, kontribusikan $U_L$ pada tegangan proteksi SPD sesuai polaritas dan konfigurasi sambungan yang ditinjau.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jumlah panjang jalur yang ditinjau ialah $0,42+0,31=0,73\,\text{m}$, sehingga $L\approx0,73\,\mu\text{H}=0,00000073\,\text{H}$. Pada $di/dt=2.400\,\text{A}/\mu\text{s}=2.400.000.000\,\text{A/s}$, diperoleh $U_L=0,00000073\times2.400.000.000=1.752\,\text{V}$. Latihan 10.B: Dengan pendekatan 1 µH/m, hitung $U_L$ untuk jalur 0,55 m dan $di/dt$ sebesar 1.200 A/µs.</p>
<h4>Batas Cakupan</h4><p>Persamaan ini merupakan model induktif sederhana dan tidak menghitung seluruh respons transien jaringan maupun karakteristik nonlinier SPD.</p>
<h4>Keterkaitan</h4><p>Hasil perhitungan dapat digunakan untuk memahami mengapa tegangan efektif pada beban berbeda dari tegangan proteksi SPD.</p>
<h4>Kesalahan umum</h4><p>Mencampur satuan mikrohenry dan ampere per mikrodetik tanpa mengonversinya sehingga hasil tegangan meleset.</p>
</details>

<details><summary><h3>C. Koneksi V-wiring (Kelvin connection) untuk meminimalkan tegangan efektif Up,eff</h3></summary>
<p><strong>Brief:</strong> Koneksi V-wiring mengatur sambungan beban dan SPD agar panjang jalur bersama yang membawa arus surja dapat dikurangi.</p>
<h4>Tujuan</h4><p>Menerangkan prinsip sambungan Kelvin dan pengaruhnya terhadap tegangan efektif yang dialami beban.</p>
<h4>Poin bahasan</h4><ul>
<li>Pada V-wiring, penghantar masuk dan menuju beban disusun agar sambungan SPD berada dekat titik percabangan yang sesuai. (Sumber: IEC 61643-12).</li>
<li>Pengurangan panjang penghantar bersama dapat mengurangi tegangan induktif yang jatuh pada bagian jalur yang juga memengaruhi beban. (Sumber: IEC 60364-5-53).</li>
<li>Nilai $U_{p,\mathrm{eff}}$ perlu mempertimbangkan tegangan proteksi SPD dan kontribusi sambungan dalam konfigurasi yang dipakai. (Sumber: IEC 61643-11).</li>
<li>V-wiring harus mengikuti terminal, diagram, dan batas sambungan yang ditetapkan produsen SPD. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$U_{p,\mathrm{eff}}$ menyatakan tegangan efektif yang dipertimbangkan pada peralatan terlindungi setelah pengaruh SPD dan sambungannya diperhitungkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk perkiraan konservatif, gunakan $U_{p,\mathrm{eff}}\approx U_p+U_L$ apabila kontribusi induktif menambah tegangan pada peralatan; sambungan Kelvin bertujuan mengurangi bagian $U_L$ yang relevan, bukan mengubah rating $U_p$ perangkat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah SPD memiliki $U_p = 1{,}2\text{ kV}$. Pada sambungan cabang panjang (T-wiring) dengan tambahan jatuh tegangan sambungan $\Delta U_{\text{cabang}} = 0{,}8\text{ kV}$, tegangan efektif di beban menjadi $U_{p,\text{eff}} = 1{,}2 + 0{,}8 = 2{,}0\text{ kV}$. Dengan V-wiring (Kelvin connection), jalur beban mengalir langsung melalui terminal SPD sehingga tambahan jatuh tegangan mendekati $0\text{ kV}$ dan $U_{p,\text{eff}} \approx 1{,}2\text{ kV}$ (turun $40\%$). Latihan 10.3: Bandingkan $U_{p,\text{eff}}$ pada beban berketahanan $U_w = 1{,}5\text{ kV}$ antara SPD $U_p = 1{,}1\text{ kV}$ dengan T-wiring (tambahan $0{,}7\text{ kV}$) dan V-wiring.</p>
  <h4>Batas Cakupan</h4><p>Contoh hanya menunjukkan kontribusi induktif jalur bersama dan tidak menetapkan kesesuaian konfigurasi bagi suatu produk tertentu.</p>
<h4>Keterkaitan</h4><p>V-wiring berkaitan langsung dengan pemendekan sambungan SPD dan penerapan aturan panjang kabel.</p>
<h4>Kesalahan umum</h4><p>Menganggap sambungan V-wiring meniadakan seluruh tegangan induktif atau selalu sesuai untuk semua jenis SPD.</p>
</details>

<details><summary><h3>D. Risiko panjang kabel PE terlalu panjang terhadap kegagalan proteksi beban</h3></summary>
<p><strong>Brief:</strong> Jalur PE yang panjang dapat menambah tegangan induktif sehingga tegangan sisa pada beban meningkat ketika SPD mengalirkan arus surja.</p>
<h4>Tujuan</h4><p>Menjelaskan risiko jalur PE yang panjang serta pentingnya sambungan proteksi yang pendek dan tertata.</p>
<h4>Poin bahasan</h4><ul>
<li>Panjang penghantar PE pada sambungan SPD dapat menambah induktansi jalur pelepasan arus surja. (Sumber: IEC 60364-5-53).</li>
<li>Tegangan induktif pada jalur PE dapat menambah tegangan yang terlihat oleh peralatan, bergantung pada konfigurasi dan arah arus. (Sumber: IEC 61643-12).</li>
<li>Aturan panjang sambungan sekitar 0,5 m merupakan sasaran instalasi yang lazim digunakan, tetapi persyaratan spesifik harus diperiksa pada standar dan petunjuk produk yang berlaku. (Sumber: IEC 60364-4-44).</li>
<li>Gangguan fungsi atau kerusakan beban tidak dapat dipastikan hanya dari panjang PE karena kemampuan tahan surja peralatan dan koordinasi proteksi juga berpengaruh. (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>PE ialah penghantar proteksi, sedangkan panjang sambungan PE yang ditinjau adalah panjang jalur penghantar dari terminal SPD menuju titik sambungan proteksi yang relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkirakan kontribusi jalur PE dengan $L\approx l\times1\,\mu\text{H/m}$ dan $U_L=L\times di/dt$; periksa panjang total jalur sambungan serta persyaratan instalasi dan produsen sebelum menyimpulkan risiko.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk jalur PE 0,95 m, perkiraan induktansinya $0,95\times1=0,95\,\mu\text{H}=0,00000095\,\text{H}$. Pada $di/dt=1.800\,\text{A}/\mu\text{s}=1.800.000.000\,\text{A/s}$, tegangan induktifnya $0,00000095\times1.800.000.000=1.710\,\text{V}$. Latihan 10.D: Hitung perkiraan tegangan induktif pada jalur PE 0,7 m ketika $di/dt=2.000$ A/µs.</p>
<h4>Batas Cakupan</h4><p>Perhitungan tidak menetapkan bahwa beban pasti gagal dan tidak menggantikan verifikasi desain proteksi, pembumian, maupun ketahanan surja peralatan.</p>
<h4>Keterkaitan</h4><p>Panjang PE harus ditinjau bersama tata letak terminal, jalur arus SPD, serta koordinasi dengan proteksi beban.</p>
<h4>Kesalahan umum</h4><p>Menganggap PE yang terhubung sudah cukup tanpa memperhatikan panjang, rute, dan geometri sambungannya.</p>
</details>

<details><summary><h3>E. Tata letak fisik bar terminal dan busbar di dalam panel listrik</h3></summary>
<p><strong>Brief:</strong> Tata letak terminal dan busbar yang ringkas membantu mengendalikan panjang sambungan dan jalur arus surja di dalam panel.</p>
<h4>Tujuan</h4><p>Memberikan prinsip penataan fisik panel agar sambungan SPD jelas, pendek, dan sesuai dengan jalur proteksi yang dirancang.</p>
<h4>Poin bahasan</h4><ul>
<li>Tempatkan SPD sedekat mungkin dengan titik sambungan yang ditetapkan untuk mengurangi panjang penghantar penghubung. (Sumber: IEC 60364-5-53).</li>
<li>Rute penghantar aktif dan PE perlu direncanakan agar jalur arus surja tidak berputar atau membentuk lintasan yang tidak perlu panjang. (Sumber: IEC 62305-4).</li>
<li>Bar terminal dan busbar harus dipilih serta dipasang sesuai fungsi, rating, dan ketentuan instalasi yang berlaku. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Penerapan aturan panjang sambungan perlu dievaluasi pada tata letak nyata panel, termasuk jalur dari SPD menuju penghantar masuk dan PE. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Busbar ialah penghantar kaku bersama untuk distribusi listrik, sedangkan bar terminal menyediakan titik sambungan bagi penghantar sesuai fungsi rangkaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur panjang jalur sambungan yang benar-benar dilalui arus surja, perkirakan $L\approx l\times1\,\mu\text{H/m}$, lalu hitung $U_L=L\times di/dt$ untuk membandingkan alternatif tata letak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel dengan busbar fasa dan busbar PE berjarak $D = 0{,}35\text{ m}$, menggeser rel DIN SPD tepat di antara keduanya memangkas panjang bentang total dari $0{,}62\text{ m}$ menjadi $0{,}28\text{ m}$ (pengurangan geometri jalur sebesar $54{,}8\%$). Penataan jarak terminal simetris juga meminimalkan luas loop induksi magnetis. Latihan 10.5: Hitung persentase pengurangan luas loop persegi panjang bila dimensi sambungan berubah dari $0{,}40\text{ m} \times 0{,}25\text{ m}$ menjadi $0{,}20\text{ m} \times 0{,}15\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Prinsip tata letak ini tidak menggantikan persyaratan keselamatan panel, jarak isolasi, kapasitas hantar arus, atau petunjuk produsen.</p>
<h4>Keterkaitan</h4><p>Penataan busbar mendukung penerapan sambungan pendek, V-wiring, dan jalur PE yang ringkas.</p>
<h4>Kesalahan umum</h4><p>Menyusun komponen berdasarkan kerapian visual saja tanpa menelusuri panjang dan lintasan arus surja.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Proteksi Cadangan (Backup Protection / Fuses &amp; MCB)</h2></summary>
<p><strong>Catatan:</strong> Nilai dan koordinasi proteksi harus mengikuti petunjuk pabrikan SPD serta rancangan instalasi yang diverifikasi oleh personel kompeten.</p>

<details><summary><h3>A. Mengapa SPD memerlukan fuse atau MCB cadangan (SCB) terhadap hubung singkat</h3></summary>
  <p><strong>Brief:</strong> Proteksi cadangan membatasi akibat arus lebih atau hubung singkat yang dapat timbul saat SPD gagal atau mengalami kerusakan.</p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi alat proteksi cadangan dalam memutus arus gangguan tanpa menganggap SPD sebagai alat pemutus hubung singkat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>SPD yang rusak dapat membentuk lintasan berimpedansi rendah sehingga arus gangguan bertahan dan perlu diputus oleh perangkat proteksi yang sesuai. (Sumber: IEC 61643-11).</li>
    <li>Koordinasi SPD dengan perangkat proteksi arus lebih perlu mempertimbangkan karakteristik jaringan, arus gangguan, dan petunjuk pabrikan. (Sumber: IEC 61643-12).</li>
    <li>Pemilihan dan pemasangan perangkat proteksi dalam instalasi harus mengikuti ketentuan proteksi terhadap arus lebih. (Sumber: IEC 60364-5-53).</li>
    <li>Proteksi sistem listrik perlu dirancang sebagai bagian dari tindakan untuk mengurangi dampak surja pada instalasi. (Sumber: IEC 62305-4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Proteksi cadangan adalah fuse atau pemutus yang dikoordinasikan dengan SPD, sedangkan $I_{\mathrm{SCCR}}$ menyatakan kemampuan tahan hubung singkat bersyarat SPD sesuai konfigurasi yang ditetapkan pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa arus prospektif di titik pemasangan tidak melebihi kemampuan bersyarat SPD: $I_{\mathrm{k,prospektif}} \leq I_{\mathrm{SCCR}}$. Pastikan jenis, rating, dan konfigurasi perangkat cadangan sesuai tabel koordinasi pabrikan; ketaksamaan ini saja tidak membuktikan koordinasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data rancangan hipotetis menyatakan $I_{\mathrm{k,prospektif}}=7{,}2\,\mathrm{kA}$ dan $I_{\mathrm{SCCR}}=10\,\mathrm{kA}$; selisihnya $10-7{,}2=2{,}8\,\mathrm{kA}$, sehingga pemeriksaan batas arus bersyarat terpenuhi, tetapi kesesuaian perangkat cadangan tetap harus diperiksa pada tabel pabrikan. Latihan 11.1: Tentukan pemeriksaan tambahan yang diperlukan jika arus prospektif tercatat $10{,}5\,\mathrm{kA}$.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak menetapkan ukuran proteksi untuk instalasi nyata dan tidak menggantikan verifikasi arus gangguan serta koordinasi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pemilihan fuse atau SCB pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SPD sendiri pasti dapat memutus arus hubung singkat setelah mengalami kegagalan.</p>
</details>

<details><summary><h3>B. Memilih arus nominal fuse gG sesuai rekomendasi maksimum pabrikan</h3></summary>
  <p><strong>Brief:</strong> Fuse gG dipilih dengan mematuhi batas maksimum proteksi cadangan yang dinyatakan untuk model dan konfigurasi SPD tertentu.</p>
  <h4>Tujuan</h4><p>Mencegah pemilihan fuse yang melampaui rekomendasi pabrikan atau tidak sesuai dengan kondisi instalasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Fuse gG merupakan fuse rentang penuh untuk proteksi arus lebih sesuai karakteristik dan pemakaian yang dinyatakan bagi jenis fuse tersebut. (Sumber: IEC 60364-5-53).</li>
    <li>Rekomendasi maksimum fuse cadangan harus dibaca untuk tipe SPD dan susunan sambungan yang benar, bukan dipindahkan begitu saja dari model lain. (Sumber: IEC 61643-11).</li>
    <li>Pemilihan perangkat proteksi perlu mempertimbangkan koordinasinya dengan SPD dan kondisi instalasi yang relevan. (Sumber: IEC 61643-12).</li>
    <li>Perangkat proteksi harus dipilih dan dipasang sebagai bagian dari rancangan instalasi yang memenuhi ketentuan proteksi. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>$I_n$ adalah arus nominal fuse, sedangkan $I_{\mathrm{gG,max}}$ adalah batas maksimum fuse gG yang direkomendasikan pabrikan untuk konfigurasi SPD yang ditinjau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat batas rekomendasi adalah $I_n \leq I_{\mathrm{gG,max}}$. Pilih rating standar yang tidak melampaui batas itu, lalu verifikasi kemampuan pemutusan, kondisi beban, penampang penghantar, dan koordinasi menurut dokumen pabrikan serta rancangan instalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk SPD hipotetis dengan rekomendasi maksimum fuse gG $125\,\mathrm{A}$, pilihan $100\,\mathrm{A}$ memenuhi batas karena $125-100=25\,\mathrm{A}$; pilihan $160\,\mathrm{A}$ melampauinya sebesar $160-125=35\,\mathrm{A}$ dan tidak memenuhi syarat tersebut. Latihan 11.2: Jika batas pabrikan $80\,\mathrm{A}$, nilai berapa yang tersisa sebagai pilihan dari $63\,\mathrm{A}$ dan $100\,\mathrm{A}$ berdasarkan batas maksimum saja?</p>
  <h4>Batas Cakupan</h4><p>Memenuhi batas maksimum pabrikan belum membuktikan kecocokan fuse terhadap kabel, arus gangguan, atau kebutuhan selektivitas.</p>
  <h4>Keterkaitan</h4><p>Pemilihan rating ini berkaitan dengan karakteristik operasi fuse dan SCB pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memilih fuse hanya berdasarkan arus nominal tanpa memeriksa batas maksimum, kemampuan pemutusan, dan koordinasi.</p>
</details>

<details><summary><h3>C. Perbedaan kerja fuse gG standar vs Surge Circuit Breaker (SCB) khusus</h3></summary>
  <p><strong>Brief:</strong> Fuse gG dan SCB memiliki prinsip kerja serta karakteristik yang berbeda, sehingga keduanya tidak boleh dianggap saling menggantikan tanpa verifikasi.</p>
  <h4>Tujuan</h4><p>Menguraikan alasan pemilihan perangkat harus didasarkan pada kinerja teruji bersama SPD, bukan hanya pada rating arus nominal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Fuse gG memutus arus ketika elemen fusinya meleleh; kemampuan pemutusan dan karakteristik waktu-arusnya harus sesuai dengan kondisi pemasangan. (Sumber: IEC 60364-5-53).</li>
    <li>Perangkat cadangan yang dinyatakan pabrikan untuk SPD perlu digunakan dalam batas koordinasi yang ditetapkan bagi kombinasi tersebut. (Sumber: IEC 61643-11).</li>
    <li>Evaluasi kombinasi SPD dan perangkat cadangan tidak dapat hanya mengandalkan kesamaan arus nominal. (Sumber: IEC 61643-12).</li>
    <li>Perangkat proteksi pada rangkaian harus sesuai dengan rancangan instalasi dan kondisi gangguan yang dapat terjadi. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>SCB adalah perangkat pemutus khusus yang dipasarkan untuk koordinasi dengan SPD tertentu, sedangkan $I^2t$ menggambarkan integral kuadrat arus terhadap waktu pada interval yang ditinjau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Besaran energi let-through dapat dinyatakan sebagai $I^2t=\int_{0}^{t_{\mathrm{p}}} i^2(t)\,\mathrm{d}t$. Bandingkan data yang relevan hanya dengan batas dan metode pengujian pabrikan; kesamaan $I^2t$ saja tidak membuktikan bahwa fuse gG dan SCB setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data hipotetis sebuah perangkat mencatat arus tetap $1.000\,\mathrm{A}$ selama $0{,}02\,\mathrm{s}$, pendekatan arus konstan memberi $I^2t=(1{,}000)^2\times0{,}02=20.000\,\mathrm{A^2s}$. Nilai hitung ini hanya contoh matematis, bukan nilai kinerja fuse atau SCB tertentu. Latihan 11.3: Dengan pendekatan arus konstan $800\,\mathrm{A}$ selama $0{,}05\,\mathrm{s}$, hitung $I^2t$ dan jelaskan mengapa hasil itu belum cukup untuk menyatakan koordinasi.</p>
  <h4>Batas Cakupan</h4><p>Karakteristik aktual SCB, fuse, dan SPD bergantung pada produk serta hasil uji yang didokumentasikan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Perbedaan karakteristik perangkat memengaruhi selektivitas proteksi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SCB selalu lebih baik daripada fuse gG atau menganggap semua perangkat dengan rating sama memiliki perilaku sama.</p>
</details>

<details><summary><h3>D. Koordinasi selektivitas agar MCB utama tidak trip saat surja kecil</h3></summary>
  <p><strong>Brief:</strong> Koordinasi yang benar membantu mencegah pemutusan yang tidak perlu, tetapi tidak dapat dijamin hanya dengan memilih rating MCB utama yang lebih besar.</p>
  <h4>Tujuan</h4><p>Menjelaskan pemeriksaan koordinasi antara SPD, perangkat cadangan, dan proteksi hulu agar gangguan diputus pada perangkat yang tepat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Perangkat proteksi harus dikoordinasikan dengan karakteristik SPD dan susunan rangkaian tempat SPD dipasang. (Sumber: IEC 61643-12).</li>
    <li>Pemilihan proteksi dalam instalasi perlu mempertimbangkan karakteristik perangkat dan hubungan proteksi antara bagian hulu dan hilir. (Sumber: IEC 60364-5-53).</li>
    <li>Perlindungan terhadap surja pada sistem listrik memerlukan koordinasi tindakan proteksi sesuai rancangan yang ditetapkan. (Sumber: IEC 62305-4).</li>
    <li>Pemasangan SPD dan perangkat proteksinya harus mengikuti ketentuan instalasi serta dokumentasi produk yang berlaku. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Selektivitas adalah pemutusan gangguan oleh perangkat proteksi yang dimaksud tanpa operasi proteksi hulu yang tidak diperlukan, selama kondisi dan batas koordinasi yang dinyatakan terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada satu rumus rating yang menjamin selektivitas untuk semua perangkat; pemeriksaannya menggunakan kurva waktu-arus dan data koordinasi pabrikan pada rentang arus gangguan yang relevan. Verifikasi juga bahwa SPD dan perangkat cadangan memenuhi batas arus gangguan serta kondisi instalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk data hipotetis, waktu operasi perangkat hilir pada arus gangguan tertentu adalah $0{,}08\,\mathrm{s}$ dan waktu operasi proteksi hulu pada arus yang sama adalah $0{,}30\,\mathrm{s}$; selisih waktunya $0{,}30-0{,}08=0{,}22\,\mathrm{s}$. Perbandingan satu titik ini saja belum membuktikan selektivitas pada seluruh rentang arus. Latihan 11.4: Sebutkan data kurva dan batas pabrikan yang perlu diperiksa sebelum menyimpulkan MCB utama tidak akan trip.</p>
  <h4>Batas Cakupan</h4><p>Analisis selektivitas bergantung pada kurva dan konfigurasi aktual, sehingga tidak dapat ditetapkan dari contoh hipotetis ini.</p>
  <h4>Keterkaitan</h4><p>Selektivitas yang tepat harus tetap menjaga fungsi proteksi kebakaran dan hubung singkat yang dibahas pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan rating MCB utama untuk menghindari trip tanpa memeriksa kapasitas penghantar dan koordinasi proteksi.</p>
</details>

<details><summary><h3>E. Risiko kebakaran bila proteksi cadangan terlalu besar atau ditiadakan</h3></summary>
  <p><strong>Brief:</strong> Proteksi yang terlalu besar atau tidak ada dapat membiarkan kegagalan SPD berkembang menjadi pemanasan berlebih dan bahaya kebakaran.</p>
  <h4>Tujuan</h4><p>Menghubungkan pemilihan proteksi cadangan yang keliru dengan risiko kerusakan termal dan menegaskan perlunya verifikasi oleh personel kompeten.</p>
  <h4>Poin bahasan</h4><ul>
    <li>SPD harus dipasang bersama proteksi yang sesuai dengan ketentuan produk dan koordinasi yang dinyatakan pabrikan. (Sumber: IEC 61643-11).</li>
    <li>Rancangan proteksi terhadap arus lebih perlu mempertimbangkan kemampuan penghantar dan kondisi instalasi agar risiko pemanasan berbahaya dikendalikan. (Sumber: IEC 60364-4-44).</li>
    <li>Pemilihan perangkat proteksi dan koordinasinya merupakan bagian dari rancangan keselamatan instalasi listrik. (Sumber: IEC 60364-5-53).</li>
    <li>Ketentuan instalasi nasional harus diterapkan dalam pemilihan serta pemasangan perangkat proteksi. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pemutusan adalah penghentian arus gangguan oleh perangkat proteksi, sedangkan kegagalan termal berarti pemanasan komponen atau sambungan yang dapat merusak bahan di sekitarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi yang dilepas oleh arus pada suatu resistansi dapat diperkirakan dengan $E=I^2Rt$, dengan $E$ dalam joule, $I$ dalam ampere, $R$ dalam ohm, dan $t$ dalam sekon. Rumus ini menjelaskan pengaruh arus serta waktu secara sederhana, tetapi tidak menetapkan ambang kebakaran atau ukuran proteksi yang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model hipotetis dengan $I=12\,\mathrm{A}$, $R=0{,}4\,\Omega$, dan $t=30\,\mathrm{s}$, energi hasil pendekatan adalah $E=12^2\times0{,}4\times30=144\times0{,}4\times30=57{,}6\times30=1.728\,\mathrm{J}$. Ini bukan prediksi suhu atau bukti ambang kebakaran suatu produk. Latihan 11.5: Hitung energi model untuk $I=10\,\mathrm{A}$, $R=0{,}5\,\Omega$, dan $t=20\,\mathrm{s}$, lalu jelaskan batas penggunaan hasilnya.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan energi sederhana tidak menggantikan penilaian risiko kebakaran, pemeriksaan lapangan, atau petunjuk pabrikan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum alasan proteksi cadangan harus dipilih dan dikoordinasikan secara benar.</p>
  <h4>Kesalahan umum</h4><p>Meniadakan proteksi cadangan atau memperbesar ratingnya demi mengurangi trip tanpa memastikan SPD dan penghantar tetap terlindungi.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: SPD untuk Sistem Tenaga Surya PV dan Arus Searah (DC)</h2></summary>
<p><strong>Catatan:</strong> Nilai dan konfigurasi akhir harus disesuaikan dengan rancangan instalasi, petunjuk produsen, serta edisi standar yang berlaku.</p>

<details><summary><h3>A. Karakteristik surja sisi DC string PV dan kebutuhan SPD tipe Y</h3></summary>
<p><strong>Brief:</strong> Pahami jalur masuk surja pada rangkaian PV dan fungsi konfigurasi SPD tipe Y.</p>
<h4>Tujuan</h4><p>Menjelaskan perlindungan sisi DC terhadap surja diferensial dan surja common-mode tanpa menganggap satu konfigurasi cocok untuk semua sistem.</p>
<h4>Poin bahasan</h4><ul>
<li>Kabel PV yang panjang dan terpajan dapat menginduksi surja akibat sambaran petir di sekitar instalasi. (Sumber: IEC 62305-4).</li>
<li>SPD sisi DC harus sesuai untuk karakteristik rangkaian fotovoltaik dan tegangan kerja maksimumnya. (Sumber: IEC 61643-12).</li>
<li>Konfigurasi tipe Y dapat menyediakan jalur proteksi antarkonduktor dan dari konduktor ke pembumian bila dirancang untuk sistem tersebut. (Sumber: IEC 60364-5-53).</li>
<li>Penentuan kebutuhan SPD perlu mempertimbangkan jenis sistem, pengawatan, dan risiko surja, bukan hanya jarak kabel. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Surja diferensial muncul antarkonduktor, surja common-mode muncul antara konduktor aktif dan bumi, sedangkan tipe Y menyatakan susunan elemen proteksi yang harus diverifikasi pada lembar data.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk string seri, tegangan rangkaian terbuka nominalnya $V_{\mathrm{oc,string}}=N_sV_{\mathrm{oc,module}}$; identifikasi jalur surja dan sistem pembumian, lalu pilih SPD PV dengan konfigurasi serta mode proteksi yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: String berisi 12 modul, masing-masing $V_{\mathrm{oc}}=49{,}8\ \mathrm{V}$ pada kondisi acuan, memiliki $V_{\mathrm{oc,string}}=12\times49{,}8=597{,}6\ \mathrm{V}$; nilai ini belum dikoreksi suhu dan belum cukup untuk memilih SPD. Latihan 12.1: Uraikan jalur surja diferensial dan common-mode pada string 10 modul dengan rangka kabel sejajar sepanjang 28 m.</p>
<h4>Batas Cakupan</h4><p>Uraian ini tidak menetapkan bahwa tipe Y wajib digunakan pada setiap sistem PV atau menggantikan evaluasi risiko petir.</p>
<h4>Keterkaitan</h4><p>Pemahaman jalur surja menjadi dasar penentuan tegangan kerja SPD dan lokasi pemasangannya pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Menganggap susunan tipe Y selalu sesuai tanpa memeriksa diagram rangkaian, tegangan maksimum, dan instruksi produsen.</p>
</details>

<details><summary><h3>B. Menentukan Ucpv berdasarkan tegangan hubung terbuka maksimum Voc,max</h3></summary>
<p><strong>Brief:</strong> Tetapkan tegangan kerja kontinu SPD DC dengan merujuk pada tegangan rangkaian terbuka maksimum yang mungkin terjadi.</p>
<h4>Tujuan</h4><p>Memilih nilai Ucpv yang tidak lebih rendah daripada tegangan maksimum rangkaian PV pada kondisi desain.</p>
<h4>Poin bahasan</h4><ul>
<li>Ucpv adalah tegangan operasi kontinu maksimum yang dinyatakan untuk SPD PV; nilainya dibandingkan dengan Voc,max rangkaian. (Sumber: IEC 61643-12).</li>
<li>Voc,max ditentukan dari jumlah modul seri dan tegangan hubung terbuka modul yang telah dikoreksi untuk kondisi desain. (Sumber: IEC 60364-5-53).</li>
<li>Nilai Ucpv yang terlalu rendah dapat menyebabkan SPD bekerja tidak semestinya atau mengalami tegangan berlebih kontinu. (Sumber: IEC 61643-11).</li>
<li>Nilai pada pelat nama dan batas penggunaan SPD harus diperiksa terhadap data sistem serta petunjuk pabrikan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$U_{\mathrm{cpv}}$ adalah tegangan operasi kontinu maksimum SPD PV, $V_{\mathrm{oc,max}}$ adalah tegangan hubung terbuka maksimum string, dan $N_s$ adalah jumlah modul yang disusun seri.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan syarat pemilihan $U_{\mathrm{cpv}}\geq V_{\mathrm{oc,max}}$ dan hitung $V_{\mathrm{oc,max}}=N_sV_{\mathrm{oc,module,max}}$; tentukan tegangan modul maksimum dari kondisi suhu desain sebelum memilih nilai standar SPD yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 15 modul seri dengan $V_{\mathrm{oc,module,max}}=54{,}2\ \mathrm{V}$, diperoleh $V_{\mathrm{oc,max}}=15\times54{,}2=813{,}0\ \mathrm{V}$; pilih SPD PV dengan Ucpv sekurang-kurangnya 813,0 V dan verifikasi nilai tersedia serta batas sistem. Latihan 12.2: Hitung Voc,max string 17 modul jika Voc maksimum tiap modul setelah koreksi adalah 51,6 V, lalu nyatakan syarat Ucpv.</p>
<h4>Batas Cakupan</h4><p>Pemilihan Ucpv saja tidak menentukan tingkat proteksi, kapasitas arus surja, atau koordinasi SPD.</p>
<h4>Keterkaitan</h4><p>Perhitungan Voc,max pada subbab ini bergantung pada koreksi suhu dingin yang dijelaskan pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Membandingkan Ucpv hanya dengan tegangan operasi nominal atau tegangan maksimum daya, bukan Voc,max terkoreksi.</p>
</details>

<details><summary><h3>C. Ketentuan koreksi suhu dingin pada perhitungan Voc,max rangkaian PV</h3></summary>
<p><strong>Brief:</strong> Koreksi Voc modul untuk suhu minimum desain agar pemilihan Ucpv tidak mengabaikan kenaikan tegangan saat cuaca dingin.</p>
<h4>Tujuan</h4><p>Menghitung Voc,max string secara konsisten dari data modul dan suhu minimum yang relevan.</p>
<h4>Poin bahasan</h4><ul>
<li>Tegangan rangkaian terbuka modul umumnya meningkat ketika suhu sel turun, sehingga kondisi dingin perlu diperhitungkan. (Sumber: IEC 60364-5-53).</li>
<li>Koefisien suhu Voc harus diambil dari data pabrikan dan digunakan dengan tanda serta satuan yang benar. (Sumber: IEC 61643-12).</li>
<li>Suhu minimum desain harus mewakili kondisi lokasi dan metode penentuan yang ditetapkan dalam rancangan. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
<li>Perhitungan harus menggunakan suhu sel acuan yang sesuai dengan kondisi data Voc modul, bukan suhu perkiraan tanpa dasar. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$T_{\mathrm{ref}}$ adalah suhu acuan data modul, $T_{\min}$ suhu minimum desain, dan $\beta_{\mathrm{Voc}}$ adalah koefisien perubahan Voc per derajat Celsius.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika koefisien dinyatakan sebagai besar penurunan relatif per derajat, gunakan $V_{\mathrm{oc,module,max}}=V_{\mathrm{oc,ref}}\left[1+\beta_{\mathrm{Voc}}(T_{\mathrm{ref}}-T_{\min})\right]$; pastikan $\beta_{\mathrm{Voc}}$ ditulis sebagai pecahan per °C dan bahwa $T_{\min}<T_{\mathrm{ref}}$ menghasilkan faktor kenaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Modul memiliki $V_{\mathrm{oc,ref}}=48{,}0\ \mathrm{V}$ pada $25\,^\circ\mathrm{C}$ dan koefisien penurunan $0{,}28\%/^\circ\mathrm{C}=0{,}0028/^\circ\mathrm{C}$; pada $-15\,^\circ\mathrm{C}$, selisih suhu $25-(-15)=40\,^\circ\mathrm{C}$, faktor kenaikan $1+0{,}0028\times40=1{,}112$, sehingga Voc modul terkoreksi $48{,}0\times1{,}112=53{,}376\ \mathrm{V}$. Latihan 12.3: Hitung Voc terkoreksi modul 46,5 V dengan koefisien 0,30%/°C pada suhu minimum −10 °C dan suhu acuan 25 °C.</p>
<h4>Batas Cakupan</h4><p>Contoh memakai koefisien konstan sebagai pendekatan desain dan bukan pengganti metode yang diwajibkan oleh data pabrikan atau ketentuan setempat.</p>
<h4>Keterkaitan</h4><p>Voc,max hasil koreksi suhu menjadi masukan untuk menetapkan Ucpv serta memeriksa batas tegangan DC inverter.</p>
<h4>Kesalahan umum</h4><p>Menggunakan persen sebagai bilangan bulat, salah menangani suhu negatif, atau memakai koefisien bertanda tanpa menyesuaikan bentuk rumus.</p>
</details>

<details><summary><h3>D. Pemasangan SPD DC di combiner box dan sisi input MPPT inverter</h3></summary>
<p><strong>Brief:</strong> Tempatkan SPD DC untuk membatasi tegangan surja pada jalur string dan terminal masukan inverter.</p>
<h4>Tujuan</h4><p>Menjelaskan prinsip penempatan, pengawatan, dan koordinasi SPD pada combiner box serta input MPPT.</p>
<h4>Poin bahasan</h4><ul>
<li>SPD ditempatkan sedekat mungkin dengan peralatan yang dilindungi dan jalur sambungannya dibuat sesingkat serta serendah impedansinya. (Sumber: IEC 60364-5-53).</li>
<li>Pemasangan pada combiner box dapat melindungi penghimpunan string, sedangkan SPD dekat input inverter dapat membatasi tegangan pada terminal inverter. (Sumber: IEC 61643-12).</li>
<li>Konfigurasi kutub, sambungan bumi, dan Ucpv wajib sesuai sistem PV serta petunjuk produsen SPD. (Sumber: IEC 61643-11).</li>
<li>Panjang dan tata letak penghantar sambungan memengaruhi tegangan sisa yang sampai ke peralatan. (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Combiner box menggabungkan keluaran string, MPPT adalah pelacak titik daya maksimum inverter, dan panjang sambungan adalah panjang lintasan penghantar SPD ke titik yang dilindungi.</p>
<h4>Rumus &amp; prosedur</h4><p>Petakan panjang kabel string dan posisi peralatan, lalu tempatkan SPD pada titik masuk yang relevan dengan sambungan pendek; bila koordinasi bertingkat digunakan, verifikasi kompatibilitas energi dan jarak sesuai dokumentasi produsen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jarak lintasan dari SPD di combiner box ke terminal inverter adalah 18 m, sedangkan sambungan SPD ke rel lokal 0,35 m; hitung panjang lintasan yang perlu ditinjau untuk kebutuhan proteksi inverter, yaitu 18+0,35=18,35 m, lalu evaluasi kebutuhan SPD tambahan dekat input MPPT berdasarkan panduan koordinasi pabrikan. Latihan 12.4: Untuk kabel combiner ke inverter sepanjang 24 m dan sambungan SPD 0,40 m, tentukan total lintasan yang perlu dievaluasi dan sebutkan lokasi proteksi yang dikaji.</p>
<h4>Batas Cakupan</h4><p>Jarak contoh bukan ambang universal dan tidak menentukan sendiri kewajiban pemasangan SPD tambahan.</p>
<h4>Keterkaitan</h4><p>SPD DC harus dikoordinasikan dengan batas tegangan input inverter dan perlindungan sisi AC yang dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Memasang SPD dengan kabel sambungan panjang, membalik polaritas, atau mengabaikan instruksi pembumian dan proteksi arus lebih.</p>
</details>

<details><summary><h3>E. Koordinasi SPD sisi AC inverter dan proteksi komunikasi RS485/Ethernet</h3></summary>
<p><strong>Brief:</strong> Lindungi sisi AC dan jalur komunikasi secara terpadu agar surja tidak masuk melalui antarmuka lain.</p>
<h4>Tujuan</h4><p>Menjelaskan koordinasi perlindungan daya dan sinyal pada inverter PV tanpa mencampuradukkan spesifikasi SPD yang berbeda.</p>
<h4>Poin bahasan</h4><ul>
<li>SPD sisi AC dipilih menurut sistem tegangan, susunan konduktor, pembumian, dan kebutuhan koordinasi instalasi. (Sumber: IEC 60364-5-53).</li>
<li>Koordinasi SPD sisi AC dengan perlindungan sisi DC perlu mempertimbangkan jalur surja dan ketahanan impuls peralatan. (Sumber: IEC 62305-4).</li>
<li>SPD untuk jalur komunikasi harus sesuai jenis antarmuka, laju data, susunan kabel, dan tegangan kerja sinyal. (Sumber: IEC 61643-21).</li>
<li>Jalur RS485 dan Ethernet yang keluar dari area terlindungi perlu dinilai sebagai jalur masuk surja tersendiri. (Sumber: IEC 60364-4-44).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>RS485 adalah antarmuka komunikasi diferensial, Ethernet adalah antarmuka jaringan, dan SPD sinyal adalah pelindung yang dirancang untuk karakteristik listrik serta transmisi jalur terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Inventarisasi port AC, DC, dan komunikasi yang terhubung ke inverter, lalu pilih SPD sesuai tegangan kerja, arus atau data, konektor, dan pembumian; koordinasikan tingkat proteksi dengan ketahanan impuls peralatan serta ikuti petunjuk produsen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Inverter terhubung ke RS485 sepanjang 32 m dan satu kabel Ethernet sepanjang 21 m; panjang jalur komunikasi yang dinilai adalah $32+21=53\ \mathrm{m}$, tetapi kedua jalur tetap memerlukan evaluasi serta SPD yang sesuai antarmukanya masing-masing, bukan satu SPD daya AC. Latihan 12.5: Sebuah inverter memiliki kabel RS485 27 m dan Ethernet 16 m yang melewati batas bangunan; tentukan total panjang jalur dan uraikan dua pemeriksaan kompatibilitas SPD sinyal.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan kelas SPD tertentu untuk semua sistem AC maupun tingkat proteksi universal untuk RS485 dan Ethernet.</p>
<h4>Keterkaitan</h4><p>Koordinasi AC dan komunikasi melengkapi proteksi DC agar jalur daya maupun sinyal menuju inverter diperhitungkan.</p>
<h4>Kesalahan umum</h4><p>Menganggap SPD AC melindungi port komunikasi, atau memasang SPD sinyal tanpa memeriksa kompatibilitas laju data dan skema pembumian.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: SPD untuk Jaringan Data, Telekomunikasi, dan Sinyal Kontrol</h2></summary>
<p><strong>Catatan:</strong> Pemilihan SPD sinyal harus mempertimbangkan jenis antarmuka, karakteristik transmisi, tingkat paparan surja, dan tata ikatan sistem.</p>

<details><summary><h3>A. Kategori D1, C2, dan C1 menurut IEC 61643-21 untuk jalur sinyal</h3></summary>
<p><strong>Brief:</strong> Kategori uji membantu menjelaskan kemampuan SPD sinyal menghadapi jenis dan tingkat tekanan surja tertentu.</p>
<h4>Tujuan</h4><p>Membedakan kategori D1, C2, dan C1 sebagai dasar membaca spesifikasi serta memilih SPD bagi jalur sinyal.</p>
<h4>Poin bahasan</h4><ul>
<li>IEC 61643-21 menetapkan persyaratan dan metode uji SPD yang digunakan pada jaringan telekomunikasi dan pensinyalan. (Sumber: IEC 61643-21).</li>
<li>D1 berkaitan dengan uji arus impuls petir dan relevan untuk jalur yang dapat menerima sebagian arus petir. (Sumber: IEC 61643-21).</li>
<li>C2 merupakan kategori uji dengan tekanan surja kombinasi yang lebih berat daripada tingkat uji C1 pada konfigurasi terkait. (Sumber: IEC 61643-21).</li>
<li>C1 merupakan kategori uji untuk tekanan surja kombinasi pada tingkat uji yang lebih rendah daripada C2; pemilihan tetap harus mengikuti kondisi pemasangan. (Sumber: IEC 61643-21).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>D1, C2, dan C1 adalah penanda kategori pengujian, bukan nilai universal tegangan sisa, arus nominal, atau jaminan proteksi untuk semua instalasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan koordinasi tegangan, gunakan $U_{\mathrm{total}}=U_{\mathrm{SPD}}+L\,\frac{di}{dt}$ dan pastikan $U_{\mathrm{total}}&lt;U_{\mathrm{tahan}}$ pada perangkat yang dilindungi. Cocokkan kategori uji, parameter produk, konfigurasi penghantar, serta paparan instalasi; jangan menyimpulkan kinerja hanya dari label kategori.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tegangan sisa SPD terukur 0,62 kV dan jatuh tegangan induktif pada sambungan diperkirakan 0,18 kV, sehingga $U_{\mathrm{total}}=0{,}62+0{,}18=0{,}80$ kV; untuk masukan instrumen dengan tegangan tahan 1,00 kV, margin hitungannya $1{,}00-0{,}80=0{,}20$ kV. Latihan 13.1: Tentukan parameter apa yang perlu diverifikasi sebelum memilih SPD kategori D1 untuk jalur sinyal luar gedung.</p>
<h4>Batas Cakupan</h4><p>Kategori uji tidak menggantikan evaluasi risiko petir, tegangan tahan peralatan, atau petunjuk pemasangan produsen.</p>
<h4>Keterkaitan</h4><p>Pemahaman kategori menjadi dasar pemilihan SPD pada antarmuka Ethernet, serial, instrumen, dan koaksial.</p>
<h4>Kesalahan umum</h4><p>Menganggap kategori yang lebih tinggi otomatis menjamin kompatibilitas sinyal dan proteksi memadai pada setiap sistem.</p>
</details>

<details><summary><h3>B. Proteksi Ethernet/PoE, RS-485/Modbus, 4–20 mA, dan antena koaksial</h3></summary>
<p><strong>Brief:</strong> SPD harus sesuai dengan bentuk sinyal, susunan konduktor, tegangan kerja, dan jalur masuk gangguan pada tiap antarmuka.</p>
<h4>Tujuan</h4><p>Menentukan pertimbangan dasar proteksi empat jenis jalur komunikasi dan instrumentasi yang umum digunakan.</p>
<h4>Poin bahasan</h4><ul>
<li>Pada Ethernet/PoE, periksa kecepatan data, pasangan yang digunakan, tegangan PoE, arus, serta kesesuaian konektor dan skema proteksi. (Sumber: IEC 61643-21).</li>
<li>Pada RS-485/Modbus, pertahankan polaritas dan keseimbangan pasangan diferensial serta pilih SPD dengan tegangan kerja kontinu yang sesuai. (Sumber: IEC 61643-21).</li>
<li>Pada loop 4–20 mA, periksa tegangan kerja, arus loop, kemungkinan catu dua kawat, dan pengaruh SPD terhadap ketelitian pengukuran. (Sumber: IEC 61643-21).</li>
<li>Untuk antena koaksial, pilih SPD dengan rentang frekuensi dan impedansi yang sesuai, serta ikat jalur pembumian secara pendek dan langsung. (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>PoE adalah penyaluran daya melalui kabel Ethernet, RS-485 adalah antarmuka diferensial, 4–20 mA adalah sinyal arus analog, dan koaksial membawa sinyal frekuensi radio melalui konduktor pusat serta pelindung.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memperkirakan arus beban PoE, gunakan $I=P/V$ dengan tegangan dan daya pada titik yang sama. Sebelum pemasangan, cocokkan parameter SPD dengan antarmuka, susunan kabel, batas tegangan, laju data atau frekuensi, serta persyaratan terminasi dan ikatan pelindung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Beban PoE sebesar 60 W pada tegangan 48 V menarik arus ideal $I=60/48=1{,}25$ A; SPD yang dipilih harus dinilai terhadap tegangan dan arus operasi yang relevan, selain kompatibilitas data. Latihan 13.2: Susun daftar parameter yang perlu diperiksa untuk SPD pada bus RS-485 dua kawat dengan terminasi di kedua ujung.</p>
<h4>Batas Cakupan</h4><p>Contoh arus tidak memperhitungkan rugi kabel, toleransi tegangan, pembagian daya, atau batas khusus perangkat PoE.</p>
<h4>Keterkaitan</h4><p>Spesifikasi jalur menentukan batas rugi sisipan dan bandwidth yang dibahas pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Menggunakan SPD daya untuk jalur data tanpa memeriksa impedansi, karakteristik sinyal, susunan pin, dan kemampuan membawa PoE.</p>
</details>

<details><summary><h3>C. Batas rugi sisipan dan kapasitas bandwidth frekuensi tinggi</h3></summary>
<p><strong>Brief:</strong> SPD sinyal dapat memengaruhi amplitudo, bentuk gelombang, dan mutu transmisi sehingga parameter frekuensinya perlu diverifikasi.</p>
<h4>Tujuan</h4><p>Menetapkan cara membaca rugi sisipan dan bandwidth agar SPD tidak menurunkan kinerja jalur secara berlebihan.</p>
<h4>Poin bahasan</h4><ul>
<li>Rugi sisipan menyatakan perubahan transmisi akibat SPD pada frekuensi dan kondisi ukur yang ditentukan. (Sumber: IEC 61643-21).</li>
<li>Nilai rugi sisipan yang dapat diterima harus ditetapkan berdasarkan persyaratan sistem, bukan diasumsikan sama untuk semua protokol. (Sumber: IEC 61643-21).</li>
<li>Bandwidth SPD harus mencakup rentang frekuensi kerja jalur, dengan memperhatikan impedansi, konektor, dan konfigurasi pengukuran. (Sumber: IEC 61643-21).</li>
<li>Pada Ethernet dan radio, verifikasi spesifikasi transmisi atau frekuensi perangkat bersama data uji SPD yang relevan. (Sumber: IEC 61643-21).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rugi sisipan $IL$ dinyatakan dalam desibel dan menggambarkan perubahan tingkat sinyal yang melewati rangkaian, sedangkan bandwidth adalah rentang frekuensi dengan kinerja yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk besaran tegangan pada kondisi impedansi yang sama, rasio transmisi adalah $k=10^{-IL/20}$. Bandingkan kurva atau nilai $IL$ pada frekuensi operasi dengan batas sistem, lalu periksa pula kesesuaian impedansi dan data uji produk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk rugi sisipan 0,50 dB, $k=10^{-0{,}50/20}=10^{-0{,}025}\approx0{,}9441$; penurunan amplitudo relatifnya sekitar $(1-0{,}9441)\times100\%=5{,}59\%$. Latihan 13.3: Hitung rasio transmisi tegangan untuk SPD dengan rugi sisipan 0,80 dB pada frekuensi kerja yang ditentukan.</p>
<h4>Batas Cakupan</h4><p>Perhitungan rasio tidak menggantikan pengujian kanal lengkap yang mencakup kabel, konektor, pantulan, dan gangguan elektromagnetik.</p>
<h4>Keterkaitan</h4><p>Rugi sisipan yang rendah tetap harus dipertimbangkan bersama koordinasi proteksi dan tata ikatan ekuipotensial.</p>
<h4>Kesalahan umum</h4><p>Menganggap angka bandwidth tanpa kondisi ukur menjamin kompatibilitas dengan setiap laju data atau frekuensi.</p>
</details>

<details><summary><h3>D. Pentingnya ikatan ekuipotensial antara SPD daya dan SPD sinyal</h3></summary>
<p><strong>Brief:</strong> Ikatan ekuipotensial membantu mengendalikan beda potensial antara jalur daya, sinyal, dan sistem pembumian saat terjadi surja.</p>
<h4>Tujuan</h4><p>Menjelaskan mengapa koordinasi ikatan antara SPD daya dan SPD sinyal penting bagi perlindungan menyeluruh.</p>
<h4>Poin bahasan</h4><ul>
<li>SPD daya dan SPD sinyal perlu terhubung ke sistem ikatan yang terkoordinasi agar beda potensial berbahaya dapat dikurangi. (Sumber: IEC 62305-4).</li>
<li>Panjang dan tata letak penghantar sambungan dapat menambah tegangan induktif saat arus surja berubah cepat. (Sumber: IEC 60364-5-53).</li>
<li>Rute penghantar SPD dibuat pendek dan tertata untuk membatasi impedansi sambungan serta kopling ke rangkaian lain. (Sumber: IEC 60364-5-53).</li>
<li>Koordinasikan proteksi pada jalur daya dan sinyal yang memasuki area terlindung sebagai bagian dari sistem proteksi internal. (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ikatan ekuipotensial menghubungkan bagian konduktif yang relevan agar beda potensial di antaranya dibatasi dalam kondisi gangguan atau surja.</p>
<h4>Rumus &amp; prosedur</h4><p>Tegangan induktif dapat diperkirakan dengan $U_L=L\,\frac{di}{dt}$. Identifikasi jalur masuk, sambungkan SPD daya dan sinyal ke ikatan yang dirancang, minimalkan panjang sambungan, lalu verifikasi kesinambungan serta koordinasi dengan sistem proteksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan dengan induktansi 0,80 µH dialiri perubahan arus 2,00 kA/µs menghasilkan perkiraan $U_L=0{,}80\times10^{-6}\times2{,}00\times10^{9}=1{,}60\times10^{3}$ V, atau 1,60 kV. Latihan 13.4: Jelaskan pengaruh pemanjangan kabel sambungan SPD terhadap tegangan induktif pada saat surja.</p>
<h4>Batas Cakupan</h4><p>Model induktansi sederhana tidak mencakup seluruh pengaruh geometri, kopling, pembumian, dan bentuk gelombang surja.</p>
<h4>Keterkaitan</h4><p>Ikatan bersama perlu dirancang tanpa menciptakan jalur arus gangguan yang merusak loop instrumen.</p>
<h4>Kesalahan umum</h4><p>Memasang SPD daya dan SPD sinyal tanpa menilai beda potensial antara titik ikatannya saat terjadi surja.</p>
</details>

<details><summary><h3>E. Pencegahan kerusakan loop tanah pada instrumen otomasi industri</h3></summary>
<p><strong>Brief:</strong> Tata pembumian, pelindung kabel, dan sambungan SPD harus dirancang agar arus tak diinginkan tidak mengalir melalui jalur sinyal instrumen.</p>
<h4>Tujuan</h4><p>Mengurangi risiko gangguan pengukuran dan kerusakan akibat beda potensial atau arus sirkulasi pada loop instrumen.</p>
<h4>Poin bahasan</h4><ul>
<li>Periksa beda potensial antartitik pembumian dan jalur arus sebelum menghubungkan pelindung kabel atau terminal SPD. (Sumber: IEC 60364-5-53).</li>
<li>Gunakan praktik ikatan dan pemisahan jalur yang sesuai dengan rancangan instalasi serta kebutuhan kompatibilitas elektromagnetik. (Sumber: IEC 62305-4).</li>
<li>Jangan memutus konduktor pelindung yang diwajibkan; evaluasi isolasi galvanis hanya sebagai bagian rancangan sistem yang sesuai. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Pastikan pemasangan SPD tidak mengubah konfigurasi referensi sinyal atau melampaui batas tegangan kerja instrumen. (Sumber: IEC 61643-21).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Loop tanah adalah jalur tertutup yang memungkinkan arus sirkulasi akibat beda potensial antara titik-titik yang terhubung melalui pembumian, pelindung, atau referensi sinyal.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam pendekatan resistif sederhana, arus sirkulasi diperkirakan dengan $I_{\mathrm{loop}}=\frac{\Delta V}{R_{\mathrm{loop}}}$. Petakan titik ikat, ukur beda potensial sesuai prosedur keselamatan, telusuri jalur arus, lalu pilih penataan pelindung dan SPD tanpa menghilangkan fungsi proteksi listrik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Beda potensial 0,12 V pada jalur loop dengan resistansi total 0,60 Ω menghasilkan $I_{\mathrm{loop}}=0{,}12/0{,}60=0{,}20$ A; nilai ini menunjukkan arus yang perlu dievaluasi terhadap batas instrumen dan rancangan instalasi. Latihan 13.5: Susun langkah pemeriksaan untuk menemukan jalur loop tanah pada pemancar 4–20 mA yang terhubung ke dua panel.</p>
<h4>Batas Cakupan</h4><p>Model resistif tidak menggambarkan komponen induktif, arus transien, atau perilaku rangkaian elektronik instrumen.</p>
<h4>Keterkaitan</h4><p>Pengendalian loop tanah melengkapi ikatan ekuipotensial dan pemilihan SPD untuk menjaga kinerja otomasi.</p>
<h4>Kesalahan umum</h4><p>Mengatasi gangguan dengan melepas pembumian pelindung tanpa analisis keselamatan, fungsi proteksi, dan rancangan sistem.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Proteksi Surja Fasilitas Khusus: Data Center, Medis, dan EV</h2></summary>
<p><strong>Catatan:</strong> Pemilihan dan pemasangan SPD harus mengikuti desain fasilitas, ketentuan yang berlaku, serta petunjuk produsen.</p>

<details><summary><h3>A. Arsitektur proteksi surja berlapis untuk rak server dan UPS data center</h3></summary>
<p><strong>Brief:</strong> Proteksi berlapis mengurangi tegangan surja secara bertahap dari titik masuk fasilitas hingga peralatan sensitif.</p>
<h4>Tujuan</h4><p>Menjelaskan koordinasi SPD pada suplai listrik dan jalur sinyal yang melayani UPS, distribusi daya, serta rak server.</p>
<h4>Poin bahasan</h4><ul>
<li>Tempatkan SPD hulu sesuai tingkat paparan dan konfigurasi sistem, lalu koordinasikan dengan SPD hilir agar energi surja terbagi sesuai rancangan. (Sumber: IEC 61643-12).</li>
<li>Pilih SPD sisi AC berdasarkan tegangan sistem, bentuk gelombang uji, arus hubung singkat prospektif, serta proteksi arus lebih yang ditentukan produsen. (Sumber: IEC 61643-11).</li>
<li>Rancang panjang dan rute penghantar penghubung SPD sesingkat mungkin untuk membatasi tegangan tambahan akibat induktansi penghantar. (Sumber: IEC 60364-5-53).</li>
<li>Koordinasikan proteksi daya dan jalur telekomunikasi yang masuk ke ruang server dengan konsep proteksi sistem elektronik terhadap surja. (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$U_p$ adalah tingkat proteksi tegangan SPD, sedangkan $L$ dan $di/dt$ masing-masing menyatakan induktansi penghantar dan laju perubahan arus surja.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan tegangan pada peralatan dapat ditulis $U_{\text{peralatan}}\approx U_p+L(di/dt)$ untuk jalur penghubung yang dimodelkan secara induktif. Identifikasi titik masuk, periksa koordinasi perangkat menurut data uji dan petunjuk produsennya, lalu verifikasi tegangan yang sampai ke terminal beban.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $U_p=1{,}2\ \text{kV}$, $L=0{,}20\ \mu\text{H}$, dan $di/dt=2{,}0\ \text{kA}/\mu\text{s}$, komponen tambahan ialah $0{,}20\times10^{-6}\times2{,}0\times10^{9}=400\ \text{V}=0{,}4\ \text{kV}$; perkiraan tegangan total $1{,}2+0{,}4=1{,}6\ \text{kV}$. Latihan 14.1: Hitung perkiraan tegangan total jika $U_p=1{,}0\ \text{kV}$, $L=0{,}15\ \mu\text{H}$, dan $di/dt=1{,}6\ \text{kA}/\mu\text{s}$.</p>
<h4>Batas Cakupan</h4><p>Perkiraan induktif ini tidak menggantikan evaluasi transien lengkap, pemilihan perangkat, atau pengujian instalasi.</p>
<h4>Keterkaitan</h4><p>Topik ini berkaitan dengan pemilihan SPD sisi AC, proteksi jalur komunikasi, pembumian, dan tata letak ruang teknologi.</p>
<h4>Kesalahan umum</h4><p>Menganggap label tingkat proteksi SPD sebagai tegangan yang pasti muncul pada beban tanpa memperhitungkan penghantar dan koordinasi.</p>
</details>

<details><summary><h3>B. Koordinasi SPD pada sistem pengisian kendaraan listrik (EV charging)</h3></summary>
<p><strong>Brief:</strong> Sistem pengisian EV memerlukan proteksi yang selaras dengan suplai, lokasi pemasangan, perangkat pengendali, dan jalur komunikasi.</p>
<h4>Tujuan</h4><p>Menguraikan hal yang perlu diperiksa saat merencanakan SPD pada sirkuit pengisi daya EV dan peralatan terkait.</p>
<h4>Poin bahasan</h4><ul>
<li>Pastikan SPD cocok dengan tegangan, susunan konduktor, sistem pembumian, serta kondisi pemasangan pada sirkuit yang dilindungi. (Sumber: IEC 61643-11).</li>
<li>Koordinasikan SPD hulu dan hilir dengan mempertimbangkan jarak, karakteristik perangkat, serta ketentuan produsen. (Sumber: IEC 61643-12).</li>
<li>Nilai kebutuhan proteksi pada jalur data dan komunikasi pengisi daya jika jalur tersebut terhubung ke luar bangunan atau rentan terhadap surja. (Sumber: IEC 61643-21).</li>
<li>Periksa perlindungan instalasi terhadap tegangan lebih sementara dan kondisi tegangan lebih yang relevan pada sistem tegangan rendah. (Sumber: IEC 60364-4-44).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$P$ ialah daya aktif, $U$ tegangan antarfasa, $I$ arus saluran, dan $\cos\varphi$ faktor daya pada sistem tiga fasa.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk beban tiga fasa seimbang, daya aktif dihitung dengan $P=\sqrt{3}\,UI\cos\varphi$. Gunakan hasil perhitungan beban bersama data instalasi untuk memeriksa rancangan sirkuit dan SPD; persamaan daya ini tidak menentukan sendiri rating SPD.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengisi daya tiga fasa beroperasi pada $U=400\ \text{V}$, $I=32\ \text{A}$, dan $\cos\varphi=0{,}98$; maka $P=\sqrt{3}\times400\times32\times0{,}98=21.726{,}8\ \text{W}$ (dibulatkan), atau sekitar $21{,}73\ \text{kW}$. Latihan 14.2: Hitung daya aktif pengisi daya tiga fasa pada $400\ \text{V}$, $25\ \text{A}$, dan faktor daya $0{,}95$.</p>
<h4>Batas Cakupan</h4><p>Perhitungan daya tidak menggantikan penentuan kapasitas kabel, proteksi arus lebih, proteksi kebocoran arus, atau persyaratan khusus pengisi daya.</p>
<h4>Keterkaitan</h4><p>Koordinasi SPD perlu diselaraskan dengan rancangan distribusi, sistem pembumian, proteksi arus lebih, dan komunikasi pengisi daya.</p>
<h4>Kesalahan umum</h4><p>Memilih SPD hanya dari arus pengisi daya tanpa memeriksa sistem pembumian, tegangan maksimum kontinu, dan ketentuan produsen.</p>
</details>

<details><summary><h3>C. Persyaratan kontinuitas pelayanan ruang medis grup 2 menurut IEC 60364-7-710</h3></summary>
<p><strong>Brief:</strong> Ruang medis grup 2 menuntut perencanaan keselamatan dan kontinuitas pelayanan yang sesuai fungsi klinis serta standar yang berlaku.</p>
<h4>Tujuan</h4><p>Menjelaskan hubungan proteksi surja, suplai esensial, dan kesinambungan daya tanpa menyamakan SPD dengan sumber daya cadangan.</p>
<h4>Poin bahasan</h4><ul>
<li>Tentukan klasifikasi ruang dan kebutuhan suplai berdasarkan fungsi medis serta penilaian risiko fasilitas, bukan asumsi umum. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Rencanakan perangkat suplai keselamatan dan pembagian beban sesuai kategori layanan serta persyaratan instalasi yang berlaku. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
<li>Koordinasikan SPD agar proteksi terhadap surja tidak mengganggu fungsi suplai esensial atau memicu pemutusan yang tidak dikehendaki. (Sumber: IEC 60364-5-53).</li>
<li>Evaluasi tegangan lebih sementara sebagai bagian dari desain instalasi tegangan rendah dan kesinambungan layanan. (Sumber: IEC 60364-4-44).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$E$ menyatakan energi tersimpan dalam baterai yang dapat digunakan, $P$ beban, dan $t$ waktu dukungan ideal berdasarkan model sederhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan waktu dukungan ideal ialah $t=E/P$ apabila satuan konsisten. Untuk perencanaan nyata, gunakan kapasitas efektif, efisiensi konversi, kondisi baterai, profil beban, dan persyaratan layanan keselamatan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika energi baterai yang dapat digunakan $E=15{,}6\ \text{kWh}$ dan beban esensial $P=12\ \text{kW}$, maka $t=15{,}6/12=1{,}3\ \text{jam}$, yaitu $1$ jam $18$ menit pada model ideal. Latihan 14.3: Hitung waktu dukungan ideal untuk energi tersedia $18{,}9\ \text{kWh}$ dan beban $14\ \text{kW}$.</p>
<h4>Batas Cakupan</h4><p>Bab ini bukan pengganti penentuan klasifikasi ruang, rancangan sistem suplai keselamatan, atau verifikasi persyaratan rinci IEC 60364-7-710.</p>
<h4>Keterkaitan</h4><p>Kontinuitas pelayanan bergantung pada koordinasi SPD dengan UPS, sumber keselamatan, distribusi esensial, pemantauan, dan prosedur klinis.</p>
<h4>Kesalahan umum</h4><p>Menganggap pemasangan SPD saja dapat menjaga suplai tetap tersedia saat terjadi gangguan atau hilangnya sumber utama.</p>
</details>

<details><summary><h3>D. Perlindungan panel pompa kebakaran dan sistem keselamatan jiwa</h3></summary>
<p><strong>Brief:</strong> Proteksi panel pompa kebakaran perlu membatasi dampak surja tanpa mengurangi kesiapan dan keandalan fungsi keselamatan jiwa.</p>
<h4>Tujuan</h4><p>Menetapkan prinsip koordinasi SPD, proteksi rangkaian, dan pemeliharaan untuk peralatan keselamatan yang harus siap beroperasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Tempatkan dan pilih SPD dengan mempertimbangkan lokasi panel, sistem pembumian, karakteristik suplai, serta ketentuan desain yang berlaku. (Sumber: IEC 61643-12).</li>
<li>Pastikan rating SPD dan perangkat proteksi terkait sesuai tegangan sistem, arus gangguan prospektif, serta petunjuk produsen. (Sumber: IEC 61643-11).</li>
<li>Perhitungkan sistem proteksi petir bangunan dan kebutuhan koordinasi proteksi internal bagi sistem keselamatan. (Sumber: IEC 62305-4).</li>
<li>Rancang perlindungan tegangan lebih dan pemilihan perangkat instalasi agar tidak menimbulkan pemutusan yang tidak sesuai fungsi keselamatan. (Sumber: IEC 60364-5-53).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$I_{\text{beban}}$ adalah arus kerja beban, $I_n$ arus nominal perangkat proteksi, dan $I_{\text{start}}$ arus saat motor mulai beroperasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Arus beban tiga fasa motor dapat diperkirakan dengan $I_{\text{beban}}=P/(\sqrt{3}\,U\,\eta\,\cos\varphi)$, dengan $P$ daya keluaran motor. Verifikasi arus mula, karakteristik pengendali motor, koordinasi proteksi, dan persyaratan keselamatan berdasarkan data pabrikan serta standar yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk motor $P=18{,}5\ \text{kW}$, $U=400\ \text{V}$, $\eta=0{,}90$, dan $\cos\varphi=0{,}85$, penyebutnya $\sqrt{3}\times400\times0{,}90\times0{,}85=530{,}036\ \text{V}$; arusnya $18.500/530{,}036=34{,}9\ \text{A}$ (dibulatkan). Latihan 14.4: Perkirakan arus beban motor $22\ \text{kW}$ pada $400\ \text{V}$, efisiensi $0{,}92$, dan faktor daya $0{,}86$.</p>
<h4>Batas Cakupan</h4><p>Contoh arus kerja tidak menetapkan rating pemutus, ukuran kabel, atau konfigurasi panel pompa kebakaran.</p>
<h4>Keterkaitan</h4><p>Topik ini terkait dengan ketahanan suplai, sistem proteksi kebakaran, sistem pembumian, serta pengujian dan inspeksi berkala.</p>
<h4>Kesalahan umum</h4><p>Menerapkan pemutusan atau pemeliharaan SPD tanpa menilai dampaknya terhadap kesiapan pompa dan prosedur keselamatan.</p>
</details>

<details><summary><h3>E. Pertimbangan redudansi dan hot-swap cartridge pada fasilitas 24/7</h3></summary>
<p><strong>Brief:</strong> Redundansi dan penggantian kartrid saat operasi harus dirancang agar pemeliharaan SPD tidak menurunkan keselamatan maupun ketersediaan fasilitas.</p>
<h4>Tujuan</h4><p>Menjabarkan cara menilai kapasitas redundan dan batas aman penggantian kartrid berdasarkan desain perangkat.</p>
<h4>Poin bahasan</h4><ul>
<li>Pastikan SPD modular memiliki indikasi status dan mekanisme penggantian yang sesuai dengan konfigurasi sistem serta instruksi produsennya. (Sumber: IEC 61643-11).</li>
<li>Rencanakan inspeksi dan koordinasi perangkat agar penggantian satu modul tidak meniadakan proteksi yang dibutuhkan oleh beban. (Sumber: IEC 60364-5-53).</li>
<li>Evaluasi proteksi jalur komunikasi dan kendali yang ikut menopang pemantauan fasilitas selama pemeliharaan. (Sumber: IEC 61643-21).</li>
<li>Dokumentasikan koordinasi proteksi sistem elektronik dan perubahan konfigurasi saat pekerjaan pemeliharaan berlangsung. (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$N$ menyatakan jumlah modul terpasang, $N_{\text{perlu}}$ jumlah minimum untuk kapasitas rancangan, dan $N_{\text{sisa}}$ jumlah modul yang tetap aktif setelah satu modul dilepas.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk satu modul cadangan, syarat hitung sederhananya ialah $N_{\text{sisa}}=N-1\geq N_{\text{perlu}}$. Sebelum hot-swap, pastikan produsen secara eksplisit mengizinkannya pada kondisi operasi tersebut dan ikuti prosedur isolasi, keselamatan kerja, serta verifikasi status.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Rancangan memiliki $N=5$ modul dan membutuhkan sedikitnya $N_{\text{perlu}}=4$ modul aktif; saat satu modul dilepas, $N_{\text{sisa}}=5-1=4$, sehingga syarat jumlah minimum terpenuhi. Latihan 14.5: Fasilitas memiliki $6$ modul dan membutuhkan minimum $5$ modul; tentukan jumlah modul aktif setelah satu modul dilepas dan apakah batas minimum tercapai.</p>
<h4>Batas Cakupan</h4><p>Perhitungan jumlah modul tidak membuktikan kemampuan arus, pembagian energi surja, ataupun izin hot-swap pada produk tertentu.</p>
<h4>Keterkaitan</h4><p>Redundansi perlu diselaraskan dengan pemantauan jarak jauh, persediaan kartrid, jadwal inspeksi, dan prosedur perubahan konfigurasi.</p>
<h4>Kesalahan umum</h4><p>Menganggap kartrid dapat dilepas saat bertegangan hanya karena bentuknya modular atau fasilitas memiliki lebih dari satu modul.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Pemasangan Fisik, Routing Kabel, dan Pemisahan Jalur</h2></summary>
<p><strong>Catatan:</strong> Ikuti petunjuk produsen SPD serta ketentuan instalasi yang berlaku; nilai contoh bukan ketentuan universal.</p>

<details><summary><h3>A. Jarak pemisahan kabel terproteksi dan tidak terproteksi di dalam panel</h3></summary>
<p><strong>Brief:</strong> Pisahkan jalur masuk yang belum terlindungi dari jalur keluar SPD menuju beban.</p>
<h4>Tujuan</h4><p>Mengurangi kopling elektromagnetik yang dapat meneruskan gangguan ke rangkaian terproteksi.</p>
<h4>Poin bahasan</h4><ul>
<li>Identifikasi sisi kabel yang belum terlindungi dan sisi terproteksi sebelum menentukan tata letak panel. (Sumber: IEC 61643-12).</li>
<li>Gunakan pemisahan fisik, sekat, atau jalur berbeda bila kabel kedua sisi harus berada dalam panel yang sama. (Sumber: IEC 62305-4).</li>
<li>Hindari bentangan sejajar yang panjang antara penghantar masuk dan penghantar keluar SPD. (Sumber: IEC 60364-4-44).</li>
<li>Jangan menganggap satu jarak minimum berlaku untuk semua panel; pertimbangkan konstruksi, tata letak, dan petunjuk produsen. (Sumber: IEC 60364-5-53).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jarak pemisahan adalah celah fisik antara jalur yang belum terlindungi dan jalur terproteksi, sedangkan panjang sejajar menunjukkan bagian keduanya yang berdekatan searah.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan panjang sejajar sebelum dan sesudah penataan dengan $\Delta l_{\parallel}=l_{\parallel,\mathrm{awal}}-l_{\parallel,\mathrm{akhir}}$. Tata ulang atau sekat jalur, lalu verifikasi jarak dan kemudahan inspeksi terhadap rancangan serta petunjuk produsen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: panjang sejajar awal 0,84 m dikurangi menjadi 0,26 m, sehingga $\Delta l_{\parallel}=0{,}84-0{,}26=0{,}58$ m. Latihan 15.1: Rancang pemisahan untuk panel yang memiliki 0,73 m bentangan kabel masuk sejajar kabel terproteksi; tentukan perubahan tata letak dan cara verifikasinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas tata letak di dalam panel, bukan perhitungan jarak pisah proteksi petir eksternal.</p>
<h4>Keterkaitan</h4><p>Pemisahan jalur perlu diselaraskan dengan panjang penghantar SPD dan routing menuju pembumian.</p>
<h4>Kesalahan umum</h4><p>Menganggap sekat atau jarak tertentu otomatis memadai tanpa memeriksa susunan kabel dan petunjuk produsen.</p>
</details>

<details><summary><h3>B. Penarikan kabel lurus tanpa melingkar (loop) untuk menekan induktansi</h3></summary>
<p><strong>Brief:</strong> Susun penghantar SPD sependek dan selurus mungkin tanpa membentuk loop yang tidak diperlukan.</p>
<h4>Tujuan</h4><p>Membatasi induktansi jalur penghubung agar tegangan tambahan saat arus transien mengalir tidak membesar.</p>
<h4>Poin bahasan</h4><ul>
<li>Kurangi panjang total penghantar penghubung sesuai tata letak dan batas yang ditetapkan produsen. (Sumber: IEC 61643-12).</li>
<li>Hindari gulungan kabel dan lengkungan berlebih yang memperpanjang jalur arus. (Sumber: IEC 62305-4).</li>
<li>Atur lintasan penghantar agar luas loop rangkaian arus transien tidak membesar. (Sumber: IEC 60364-4-44).</li>
<li>Pastikan routing tetap memenuhi persyaratan isolasi, penampang, serta koneksi terminal instalasi. (Sumber: IEC 60364-5-53).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$L$ adalah induktansi lintasan dan $\frac{di}{dt}$ adalah laju perubahan arus transien terhadap waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Tegangan induktif diperkirakan dengan $u_L=L\frac{di}{dt}$. Petakan lintasan arus, hilangkan loop yang tidak perlu, kemudian ukur ulang panjang jalur dan periksa kekencangan sambungan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: lintasan awal 0,42 m dipendekkan menjadi 0,09 m; pengurangan panjangnya $0{,}42-0{,}09=0{,}33$ m. Latihan 15.2: Pada panel dengan penghantar SPD sepanjang 0,61 m yang membentuk satu putaran, usulkan rute lurus dan jelaskan pemeriksaan yang diperlukan.</p>
<h4>Batas Cakupan</h4><p>Persamaan induktif ini merupakan pendekatan dan tidak menggantikan data uji atau karakteristik SPD dari produsen.</p>
<h4>Keterkaitan</h4><p>Panjang jalur dan pemisahan sisi terproteksi dibahas bersama agar arus transien tidak terkopel kembali.</p>
<h4>Kesalahan umum</h4><p>Menyisakan kabel berlebih dalam gulungan di dekat SPD karena dianggap tidak memengaruhi kinerja.</p>
</details>

<details><summary><h3>C. Kabel kontak bantu (remote signalling) untuk pemantauan BMS/SCADA</h3></summary>
<p><strong>Brief:</strong> Hubungkan kontak status SPD ke masukan pemantauan sesuai diagram terminal dan batas listrik produsen.</p>
<h4>Tujuan</h4><p>Meneruskan indikasi status atau akhir umur SPD ke sistem pemantauan tanpa mengganggu rangkaian daya.</p>
<h4>Poin bahasan</h4><ul>
<li>Verifikasi jenis kontak, keadaan normal, kapasitas kontak, dan terminal yang ditetapkan produsen SPD. (Sumber: IEC 61643-11).</li>
<li>Gunakan masukan BMS/SCADA yang sesuai dengan tegangan, arus, serta jenis kontak yang tersedia. (Sumber: IEC 61643-21).</li>
<li>Rutekan kabel sinyal terpisah dari penghantar daya dan jalur transien sejauh rancangan memungkinkan. (Sumber: IEC 62305-4).</li>
<li>Uji perubahan status kontak dan kecocokan indikasi di sistem pemantauan setelah pemasangan. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kontak bantu adalah kontak bebas potensial atau keluaran status yang mengubah keadaan sesuai kondisi SPD dan rancangan perangkat.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk $n$ SPD dengan satu kanal status tiap perangkat, jumlah kanal masukan adalah $N_{\mathrm{kanal}}=n$. Cocokkan diagram terminal, tegangan rangkaian sinyal, dan logika alarm; lakukan uji kontinuitas atau simulasi status sesuai petunjuk produsen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: empat SPD masing-masing menggunakan satu kanal status, sehingga $N_{\mathrm{kanal}}=4\times1=4$ kanal masukan. Latihan 15.3: Rencanakan pemantauan enam SPD dengan satu kanal status per SPD dan jelaskan uji penerimaan alarmnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan protokol komunikasi BMS/SCADA atau skema alarm yang seragam.</p>
<h4>Keterkaitan</h4><p>Kabel sinyal harus dikoordinasikan dengan pemisahan jalur dan pengawatan daya di dalam panel.</p>
<h4>Kesalahan umum</h4><p>Menganggap keadaan kontak normal dan logika alarm sama pada seluruh model SPD.</p>
</details>

<details><summary><h3>D. Ukuran penampang kabel penghubung SPD sesuai IEC 60364-5-53</h3></summary>
<p><strong>Brief:</strong> Pilih penampang penghantar berdasarkan standar yang berlaku, desain proteksi, serta batas sambungan SPD.</p>
<h4>Tujuan</h4><p>Memastikan penghantar penghubung mampu bekerja aman secara termal dan mekanis dalam kondisi instalasi yang dirancang.</p>
<h4>Poin bahasan</h4><ul>
<li>Periksa persyaratan IEC 60364-5-53 dan ketentuan nasional yang berlaku untuk pemasangan SPD. (Sumber: IEC 60364-5-53).</li>
<li>Gunakan nilai minimum dan jenis penghantar yang dinyatakan produsen untuk terminal SPD terkait. (Sumber: IEC 61643-12).</li>
<li>Koordinasikan penampang dengan proteksi arus lebih, kondisi pemasangan, dan kemampuan sambungan terminal. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Jangan menetapkan penampang hanya dari arus nominal beban; periksa pula kondisi gangguan dan persyaratan instalasi. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$S$ adalah penampang penghantar, $I$ arus gangguan, $t$ durasi gangguan, dan $k$ konstanta yang bergantung pada bahan serta kondisi penghantar.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemeriksaan adiabatik awal dapat menggunakan $S\geq\frac{I\sqrt{t}}{k}$, dengan kesesuaian nilai $k$ dan ruang lingkup metode harus diverifikasi untuk kondisi desain. Hasil tersebut bukan satu-satunya dasar pemilihan; cocokkan dengan ketentuan IEC 60364-5-53, proteksi, pemasangan, dan terminal SPD.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk pemeriksaan ilustratif dengan $I=3.200$ A, $t=0{,}12$ s, dan $k=143$, diperoleh $\sqrt{0{,}12}\approx0{,}3464$, lalu $S\geq(3.200\times0{,}3464)/143\approx7{,}75$ mm²; nilai ini belum menjadi pilihan akhir sebelum pemeriksaan persyaratan lainnya. Latihan 15.4: Uji penghantar pada $I=2.750$ A, $t=0{,}08$ s, dan $k=143$, lalu sebutkan pemeriksaan tambahan sebelum memilih ukuran.</p>
<h4>Batas Cakupan</h4><p>Contoh hitung tidak menetapkan ukuran minimum universal karena kondisi instalasi dan ketentuan produk dapat berbeda.</p>
<h4>Keterkaitan</h4><p>Penampang yang dipilih harus tetap dapat dipasang dengan rute pendek dan terminasi mekanis yang benar.</p>
<h4>Kesalahan umum</h4><p>Memilih penampang dari hasil satu rumus tanpa memeriksa standar, proteksi, dan batas terminal.</p>
</details>

<details><summary><h3>E. Pengujian torsi terminal dan keandalan mekanis rel DIN</h3></summary>
<p><strong>Brief:</strong> Pastikan terminal dikencangkan sesuai nilai produsen dan SPD terpasang kokoh pada rel DIN.</p>
<h4>Tujuan</h4><p>Mencegah sambungan longgar dan pergeseran perangkat yang dapat merusak koneksi atau keandalan pemasangan.</p>
<h4>Poin bahasan</h4><ul>
<li>Gunakan nilai torsi terminal yang ditentukan produsen untuk model SPD dan jenis konduktor terkait. (Sumber: IEC 61643-11).</li>
<li>Gunakan alat torsi yang sesuai dan catat hasil pemeriksaan sebagai bagian dokumentasi pemasangan. (Sumber: IEC 60364-5-53).</li>
<li>Pastikan pengunci SPD terpasang benar pada rel DIN serta rel terikat kokoh pada panel. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Periksa bahwa tarikan kabel dan penataan di panel tidak membebani terminal maupun menggeser perangkat. (Sumber: IEC 61643-12).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Torsi adalah momen puntir pengencangan terminal, sedangkan keandalan mekanis rel DIN mencakup kekokohan rel, pengunci, dan dudukan perangkat.</p>
<h4>Rumus &amp; prosedur</h4><p>Persentase beban mekanis terhadap nilai terukur dihitung dengan $p=\frac{m_{\mathrm{aktual}}}{m_{\mathrm{acuan}}}\times100\%$. Nilai acuan harus berasal dari spesifikasi komponen atau desain panel; pemeriksaan torsi tetap mengikuti petunjuk produsen, bukan persamaan ini.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: beban terpasang 7,5 kg pada sistem dengan nilai acuan terdokumentasi 10 kg memberikan $p=(7{,}5/10)\times100\%=75\%$; verifikasi tetap diperlukan bahwa nilai acuan berlaku untuk konfigurasi tersebut. Latihan 15.5: Terminal mensyaratkan torsi 2,1 N·m menurut produsen; uraikan alat, pencatatan, dan pemeriksaan rel DIN yang diperlukan.</p>
<h4>Batas Cakupan</h4><p>Contoh beban bukan kapasitas umum rel DIN dan tidak menggantikan verifikasi spesifikasi produsen panel.</p>
<h4>Keterkaitan</h4><p>Routing kabel yang rapi membantu mengurangi gaya tarik pada terminal dan dudukan rel.</p>
<h4>Kesalahan umum</h4><p>Mengencangkan terminal berdasarkan perkiraan atau menganggap perangkat terkunci hanya karena tampak menempel pada rel.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Inspeksi, Pemantauan Status, dan Pemeliharaan SPD</h2></summary>
<p><strong>Catatan:</strong> Ikuti petunjuk produsen, prosedur keselamatan kelistrikan, dan ketentuan setempat; indikator tidak menggantikan pemeriksaan instalasi.</p>

<details><summary><h3>A. Membaca indikator status visual (hijau/merah) dan kontak kering jarak jauh</h3></summary>
  <p><strong>Brief:</strong> Kenali arti indikator dan keluaran jarak jauh berdasarkan dokumentasi perangkat yang terpasang.</p>
  <h4>Tujuan</h4><p>Menilai status SPD tanpa menganggap warna indikator memiliki arti universal.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pastikan arti warna hijau, merah, atau tanda lain dengan membaca label dan manual model SPD tersebut. (Sumber: IEC 61643-11).</li>
    <li>Indikator status menunjukkan kondisi yang didefinisikan produsen, bukan jaminan bahwa seluruh fungsi proteksi masih memenuhi parameter awal. (Sumber: IEC 61643-12).</li>
    <li>Periksa kontak jarak jauh sebagai kontak sinyal sesuai diagram terminal, rating, dan konfigurasi normal-terbuka atau normal-tertutup perangkat. (Sumber: IEC 61643-21).</li>
    <li>Hubungkan alarm jarak jauh ke rangkaian pemantauan yang sesuai dan verifikasi responsnya tanpa mengganggu fungsi proteksi. (Sumber: IEC 60364-5-53).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indikator lokal adalah penanda visual pada SPD, sedangkan kontak kering adalah kontak sinyal yang tidak menyediakan tegangan sumber bagi rangkaian pemantau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persentase kanal alarm yang terpantau dapat dihitung dengan $P=\frac{n_{\text{terpantau}}}{n_{\text{total}}}\times100\%$. Cocokkan status lokal dengan alarm jarak jauh memakai prosedur uji produsen dan personel berwenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 12 kanal, 11 terbaca pada sistem pemantauan; $11\div12=0{,}9167$, sehingga $P=0{,}9167\times100\%=91{,}67\%$. Latihan 16.1: Sebuah panel memiliki 15 kanal SPD dan 14 kanal terpantau; hitung persentase kanal yang terbaca.</p>
  <h4>Batas Cakupan</h4><p>Warna dan logika kontak berbeda antarproduk sehingga manual perangkat tetap menjadi rujukan utama.</p>
  <h4>Keterkaitan</h4><p>Status yang dibaca menjadi masukan inspeksi berkala dan pencatatan kejadian pada subbab B dan E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua indikator hijau berarti SPD pasti bekerja sempurna atau semua indikator merah bermakna sama.</p>
</details>

<details><summary><h3>B. Jadwal inspeksi berkala dan pemeriksaan pascabadai petir besar</h3></summary>
  <p><strong>Brief:</strong> Susun inspeksi berbasis risiko, kondisi lokasi, petunjuk produsen, dan kejadian surja yang diketahui.</p>
  <h4>Tujuan</h4><p>Menemukan perubahan kondisi SPD dan instalasinya sebelum mengabaikan tanda kerusakan atau kehilangan status.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tetapkan interval pemeriksaan dengan mempertimbangkan petunjuk produsen, lingkungan, riwayat gangguan, serta tingkat kepentingan beban. (Sumber: IEC 61643-12).</li>
    <li>Periksa indikator, sambungan yang dapat diamati, kondisi selungkup, dan alarm tanpa membuka bagian bertegangan. (Sumber: IEC 60364-5-53).</li>
    <li>Setelah badai petir besar atau gangguan surja yang diketahui, lakukan pemeriksaan terencana sesegera mungkin setelah kondisi aman. (Sumber: IEC 62305-4).</li>
    <li>Catat temuan, tindakan, tanggal, identitas perangkat, dan pihak pemeriksa agar perubahan kondisi dapat ditelusuri. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi berkala adalah pemeriksaan terjadwal, sedangkan pemeriksaan pascabadai merupakan pemeriksaan tambahan setelah kejadian yang berpotensi memengaruhi SPD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah pemeriksaan terjadwal per tahun dapat diperkirakan dengan $N=\frac{365}{d}$, dengan $d$ sebagai interval hari. Angka ini alat perencanaan, bukan interval wajib; tetapkan jadwal akhir menurut standar yang berlaku, manual, dan penilaian risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila rencana internal menetapkan interval 73 hari, $365\div73=5$ pemeriksaan terjadwal per tahun. Latihan 16.2: Jika interval rencana adalah 91 hari, hitung jumlah pemeriksaan terjadwal per tahun dengan pendekatan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Jadwal ini tidak menggantikan inspeksi instalasi menyeluruh atau kewajiban pemeriksaan yang ditetapkan otoritas dan standar setempat.</p>
  <h4>Keterkaitan</h4><p>Temuan pemeriksaan harus dibandingkan dengan status perangkat dan riwayat penggantian dalam log.</p>
  <h4>Kesalahan umum</h4><p>Menunggu jadwal berikutnya setelah badai besar meskipun alarm berubah atau terlihat kerusakan.</p>
</details>

<details><summary><h3>C. Penggantian cartridge plug-in secara aman sesuai prosedur LOTO</h3></summary>
  <p><strong>Brief:</strong> Ganti cartridge hanya dengan tipe yang disetujui, setelah pengamanan energi dan verifikasi kondisi aman.</p>
  <h4>Tujuan</h4><p>Mencegah sengatan listrik, busur listrik, dan pemasangan cartridge yang tidak kompatibel selama pemeliharaan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Identifikasi sumber energi dan lakukan lockout/tagout (LOTO) sesuai prosedur fasilitas sebelum bekerja pada perangkat. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
    <li>Isolasi rangkaian sesuai desain, cegah penyambungan kembali, lalu verifikasi ketiadaan tegangan dengan alat yang sesuai prosedur keselamatan. (Sumber: IEC 60364-5-53).</li>
    <li>Gunakan cartridge pengganti dengan karakteristik dan kompatibilitas yang ditentukan produsen untuk SPD tersebut. (Sumber: IEC 61643-11).</li>
    <li>Pasang dan periksa kembali penguncian, penutup, sambungan, serta status sebelum mengembalikan instalasi ke layanan. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cartridge plug-in adalah modul SPD yang dapat dilepas dari basisnya, sedangkan LOTO adalah penguncian dan pelabelan sumber energi untuk mencegah energisasi tak terduga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio keberhasilan penggantian tanpa pengulangan dapat dicatat sebagai $R=\frac{n_{\text{berhasil}}}{n_{\text{penggantian}}}\times100\%$. LOTO, verifikasi bebas tegangan, dan langkah pelepasan atau pemasangan wajib mengikuti prosedur kerja aman serta petunjuk produsen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 8 penggantian tercatat, 7 selesai tanpa pengulangan; $7\div8=0{,}875$, maka $R=0{,}875\times100\%=87{,}5\%$. Latihan 16.3: Dari 10 penggantian, 9 selesai tanpa pengulangan; hitung nilai $R$.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini tidak mengizinkan pekerjaan oleh personel yang tidak kompeten atau penyimpangan dari prosedur keselamatan fasilitas.</p>
  <h4>Keterkaitan</h4><p>Setiap penggantian yang dilakukan setelah inspeksi harus dicatat pada log di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Melepas cartridge saat rangkaian masih bertegangan atau menggantinya dengan modul yang tampak serupa tetapi tidak disetujui.</p>
</details>

<details><summary><h3>D. Pengujian fungsi dasar SPD dan larangan uji megger tegangan tinggi tanpa melepas</h3></summary>
  <p><strong>Brief:</strong> Batasi pemeriksaan pada metode yang sesuai dan lindungi SPD dari tegangan uji isolasi yang tidak kompatibel.</p>
  <h4>Tujuan</h4><p>Memastikan pemeriksaan dasar tidak menimbulkan kerusakan atau menghasilkan kesimpulan keliru tentang kemampuan SPD.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mulai dari inspeksi visual, status indikator, alarm jarak jauh, dan pemeriksaan sambungan yang diizinkan prosedur. (Sumber: IEC 61643-12).</li>
    <li>Jangan menganggap pengukuran kontinuitas sederhana sebagai bukti bahwa SPD masih memiliki seluruh kemampuan proteksi yang disyaratkan. (Sumber: IEC 61643-11).</li>
    <li>Sebelum uji tahanan isolasi dengan megger, lepaskan atau isolasi SPD sesuai petunjuk produsen dan prosedur pengujian instalasi. (Sumber: IEC 60364-5-53).</li>
    <li>Pilih tegangan uji dan konfigurasi pengujian instalasi menurut standar yang berlaku serta karakteristik peralatan yang terhubung. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Megger adalah alat uji tahanan isolasi yang menerapkan tegangan uji; hasilnya tidak dengan sendirinya menilai kemampuan pembatasan surja SPD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan nilai indikator ukur dapat dinyatakan sebagai $\Delta x=x_{\text{akhir}}-x_{\text{awal}}$. Gunakan hanya pengujian yang dinyatakan produsen, dan jangan menerapkan uji megger tegangan tinggi pada SPD yang masih terhubung tanpa prosedur pelepasan atau isolasi yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembacaan parameter pemantauan berubah dari 24 menjadi 19 satuan; $\Delta x=19-24=-5$ satuan, yaitu penurunan 5 satuan, bukan bukti tunggal kegagalan SPD. Latihan 16.4: Jika pembacaan berubah dari 31 menjadi 27 satuan, hitung $\Delta x$ dan jelaskan mengapa hasil itu perlu ditafsirkan sesuai metode ukur.</p>
  <h4>Batas Cakupan</h4><p>Pengujian diagnostik khusus hanya dilakukan dengan alat, metode, dan personel yang kompeten sesuai dokumentasi perangkat.</p>
  <h4>Keterkaitan</h4><p>Hasil pengujian yang sah melengkapi inspeksi visual dan dapat menjadi catatan tindak lanjut pada log.</p>
  <h4>Kesalahan umum</h4><p>Menguji isolasi tanpa mengisolasi SPD lalu menafsirkan hasil atau kerusakan yang timbul sebagai kondisi instalasi biasa.</p>
</details>

<details><summary><h3>E. Pencatatan log penggantian untuk analisis tren kejadian surja lokasi</h3></summary>
  <p><strong>Brief:</strong> Catat penggantian secara konsisten agar pola kejadian surja dan kebutuhan tindak lanjut dapat ditelaah.</p>
  <h4>Tujuan</h4><p>Membangun riwayat yang membantu menghubungkan perubahan status SPD dengan waktu, lokasi, dan kejadian yang dilaporkan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Catat tanggal, lokasi, identitas SPD, tipe atau nomor cartridge, status sebelum dan sesudah tindakan, serta petugas. (Sumber: IEC 61643-12).</li>
    <li>Tambahkan informasi kejadian yang tersedia, seperti waktu badai, gangguan suplai, alarm, dan dampak pada beban. (Sumber: IEC 62305-4).</li>
    <li>Gunakan satuan waktu dan identitas lokasi yang konsisten agar catatan dari periode berbeda dapat dibandingkan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
    <li>Tinjau penggantian berulang sebagai pemicu pemeriksaan lanjutan pada koordinasi proteksi dan kondisi instalasi. (Sumber: IEC 60364-4-44).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Log penggantian adalah rekaman kronologis tindakan pemeliharaan SPD beserta konteks kejadian dan hasil pemeriksaan terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju penggantian sederhana ialah $\lambda=\frac{n}{T}$, dengan $n$ jumlah penggantian dan $T$ lama pengamatan; satuannya, misalnya, penggantian per tahun. Bandingkan hanya data dengan cakupan dan definisi pencatatan yang sepadan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga penggantian tercatat selama 18 bulan; $18\div12=1{,}5$ tahun dan $\lambda=3\div1{,}5=2$ penggantian per tahun. Latihan 16.5: Dua penggantian terjadi dalam 15 bulan; hitung laju rata-rata per tahun.</p>
  <h4>Batas Cakupan</h4><p>Laju penggantian tidak membuktikan penyebab surja dan tidak dapat menggantikan investigasi teknis lokasi.</p>
  <h4>Keterkaitan</h4><p>Log menghubungkan hasil inspeksi, pemantauan status, dan keputusan pemeliharaan pada subbab A sampai D.</p>
  <h4>Kesalahan umum</h4><p>Mencatat jumlah penggantian tanpa mencantumkan lama pengamatan, lokasi, atau identitas perangkat.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum Instalasi SPD dan Diagnosis Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Pemeriksaan dan perbaikan panel harus dilakukan personel kompeten dengan instalasi diisolasi dan standar yang berlaku diverifikasi.</p>

<details><summary><h3>A. Kabel sambungan terlalu panjang sehingga tegangan sisa melampaui Uw beban</h3></summary>
<p><strong>Brief:</strong> Sambungan SPD yang panjang menambah tegangan induktif sehingga tegangan pada beban dapat melampaui kemampuan impuls isolasinya.</p>
<h4>Tujuan</h4><p>Menilai pengaruh panjang sambungan dan menentukan kebutuhan penataan ulang atau proteksi tambahan.</p>
<h4>Poin bahasan</h4><ul>
<li>Tegangan pada beban merupakan gabungan tingkat proteksi SPD dan jatuh tegangan induktif pada penghantar sambungan. (Sumber: IEC 61643-12).</li>
<li>Jalur penghantar SPD sebaiknya dibuat sesingkat dan selurus mungkin sesuai petunjuk pabrikan serta rancangan instalasi. (Sumber: IEC 60364-5-53).</li>
<li>Panjang yang dinilai mencakup lintasan penghantar aktif menuju SPD dan lintasan dari SPD menuju titik pembumian atau penghantar proteksi. (Sumber: IEC 61643-12).</li>
<li>Koordinasi proteksi harus mempertimbangkan Uw peralatan, tegangan proteksi SPD, dan susunan instalasi aktual. (Sumber: IEC 60364-4-44).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Up adalah tingkat proteksi tegangan SPD, Uw adalah tegangan impuls ketahanan beban, dan $\Delta U$ adalah jatuh tegangan sambungan akibat arus impuls.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan sederhana untuk sambungan induktif ialah $\Delta U \approx L\,di/dt$, dengan induktansi penghantar bergantung pada geometri dan pemasangan; periksa pula batas metode hitung yang digunakan. Tegangan pada beban diperkirakan sebagai $U_{\mathrm{beban}}\approx U_p+\Delta U$ dan dibandingkan dengan Uw.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk perkiraan ilustratif, ambil induktansi jalur 1 μH/m, panjang lintasan total 2,0 m, laju perubahan arus 1 kA/μs, dan Up 1,4 kV. Maka $L=2{,}0$ μH; $\Delta U=2{,}0\times1=2{,}0$ kV; $U_{\mathrm{beban}}\approx1{,}4+2{,}0=3{,}4$ kV. Nilai ini melampaui Uw beban 2,5 kV sebesar $3{,}4-2{,}5=0{,}9$ kV; hasil merupakan estimasi, bukan pengganti data uji pabrikan. Latihan 17.1: Hitung perkiraan tegangan beban jika panjang lintasan 0,7 m, Up 1,2 kV, dan laju perubahan arus 0,8 kA/μs dengan asumsi induktansi yang sama.</p>
<h4>Batas Cakupan</h4><p>Estimasi induktansi per meter hanya pendekatan dan tidak menggantikan pemodelan atau data pabrikan untuk geometri tertentu.</p>
<h4>Keterkaitan</h4><p>Subbab ini terkait dengan pemilihan lokasi SPD, koordinasi bertingkat, dan pemeriksaan Uw peralatan.</p>
<h4>Kesalahan umum</h4><p>Menilai Up pada label SPD saja tanpa memasukkan jatuh tegangan penghantar sambungan.</p>
</details>

<details><summary><h3>B. Penggunaan SPD Tipe 2 pada panel utama gedung dengan LPS eksternal</h3></summary>
<p><strong>Brief:</strong> SPD Tipe 2 saja pada asal instalasi dapat tidak sesuai ketika sistem proteksi petir eksternal menuntut penanganan arus petir parsial.</p>
<h4>Tujuan</h4><p>Menjelaskan perlunya menilai kelas SPD di panel utama berdasarkan LPS dan rancangan proteksi petir.</p>
<h4>Poin bahasan</h4><ul>
<li>Keberadaan LPS eksternal harus diperhitungkan dalam rancangan proteksi terhadap arus petir yang dapat masuk ke instalasi. (Sumber: IEC 62305-4).</li>
<li>Pada lokasi masuk yang relevan, pemilihan SPD Tipe 1 ditentukan oleh rancangan proteksi petir dan parameter arus yang harus ditangani. (Sumber: IEC 61643-12).</li>
<li>SPD Tipe 2 dapat digunakan pada tingkat distribusi lanjutan sebagai bagian koordinasi, bukan otomatis sebagai pengganti Tipe 1 pada panel utama. (Sumber: IEC 60364-5-53).</li>
<li>Verifikasi dilakukan terhadap skema pembumian, lokasi pemasangan, arus impuls yang dipersyaratkan, dan koordinasi perangkat. (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Tipe 1 diuji untuk arus impuls petir, sedangkan Tipe 2 diuji untuk arus surja; pemilihan tidak cukup ditentukan oleh nilai Up saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada satu rumus tunggal untuk menetapkan kelas SPD; tetapkan kebutuhan dari analisis risiko dan pembagian arus petir pada rancangan. Cocokkan parameter arus impuls dan tegangan proteksi dengan dokumen desain, konfigurasi jaringan, serta ketentuan standar dan pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Panel utama gedung memiliki LPS eksternal dan SPD Tipe 2 ber-Up 1,5 kV; beban memiliki Uw 2,5 kV. Selisih nominalnya $2{,}5-1{,}5=1{,}0$ kV, tetapi margin ini tidak membuktikan kecukupan terhadap arus petir yang masuk. Audit harus memeriksa kebutuhan Tipe 1 dari rancangan LPS, lalu memastikan koordinasi dan pemasangan; tidak dapat disimpulkan hanya dari selisih tegangan tersebut. Latihan 17.2: Sebutkan dokumen dan parameter desain yang harus diperiksa sebelum menilai apakah SPD Tipe 2 di panel utama memadai.</p>
<h4>Batas Cakupan</h4><p>Penetapan kelas serta kapasitas SPD memerlukan analisis lokasi dan desain proyek, bukan aturan universal berdasarkan keberadaan LPS saja.</p>
<h4>Keterkaitan</h4><p>Subbab ini terkait dengan analisis risiko petir, sistem pembumian, dan koordinasi SPD Tipe 1, 2, dan 3.</p>
<h4>Kesalahan umum</h4><p>Menganggap SPD Tipe 2 selalu setara dengan Tipe 1 karena keduanya memiliki nilai Up yang tampak serupa.</p>
</details>

<details><summary><h3>C. Kegagalan akibat TOV dan netral putus pada jaringan distribusi</h3></summary>
<p><strong>Brief:</strong> Tegangan lebih sementara dan gangguan netral dapat membebani SPD di luar kemampuan surjanya hingga terjadi pemanasan atau kegagalan.</p>
<h4>Tujuan</h4><p>Membedakan kegagalan akibat TOV dari kerusakan akibat impuls dan mengenali pentingnya pemeriksaan netral.</p>
<h4>Poin bahasan</h4><ul>
<li>TOV adalah tegangan lebih sementara yang berbeda sifat dan durasinya dari surja transien petir atau pensakelaran. (Sumber: IEC 60364-4-44).</li>
<li>Netral putus pada sistem tertentu dapat menyebabkan tegangan fasa-netral tidak seimbang dan merusak peralatan maupun SPD. (Sumber: IEC 60364-4-44).</li>
<li>Periksa kondisi terminal netral, sambungan pembumian, proteksi arus lebih, dan indikator status SPD sebelum mengganti perangkat. (Sumber: IEC 60364-5-53).</li>
<li>Pemilihan SPD harus memperhitungkan tegangan operasi kontinu dan ketahanan TOV sesuai jaringan serta petunjuk pabrikan. (Sumber: IEC 61643-11).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TOV adalah tegangan lebih sementara berfrekuensi daya, sedangkan Uc adalah tegangan operasi kontinu maksimum yang ditetapkan untuk SPD.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil ukur dan kondisi jaringan dengan nilai Uc serta kurva ketahanan TOV pabrikan; jangan memakai hubungan surja impuls untuk menilai durasi TOV. Isolasi instalasi sebelum inspeksi, verifikasi netral dan sambungan, lalu ganti SPD yang dinyatakan rusak sesuai prosedur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem nominal 230/400 V, ditemukan tegangan fasa-netral 278 V saat gangguan yang diduga terkait netral. Kenaikan terhadap nominal ialah $278-230=48$ V, atau $48/230\times100\%=20{,}87\%$ (pembulatan dua desimal). Angka ukur itu menunjukkan kondisi perlu ditangani, tetapi tidak menentukan sendiri ketahanan TOV SPD; bandingkan durasi dan nilai dengan data pabrikan serta perbaiki penyebab jaringan oleh personel berwenang. Latihan 17.3: Sebuah pengukuran menunjukkan 265 V pada jaringan nominal 230 V; hitung kenaikannya dalam volt dan persen, lalu sebutkan dua pemeriksaan yang harus dilakukan.</p>
<h4>Batas Cakupan</h4><p>Diagnosis gangguan netral dan TOV harus mengikuti karakteristik jaringan setempat serta tidak dapat ditetapkan dari satu pembacaan sesaat.</p>
<h4>Keterkaitan</h4><p>Subbab ini terkait dengan pemilihan Uc, proteksi cadangan, dan analisis sebab kegagalan SPD.</p>
<h4>Kesalahan umum</h4><p>Mengganti SPD berulang kali tanpa mencari penyebab TOV atau sambungan netral yang buruk.</p>
</details>

<details><summary><h3>D. Mencampur kabel input dan output dalam satu bundel tanpa segregasi</h3></summary>
<p><strong>Brief:</strong> Penghantar masuk dan keluar yang dirutekan berdekatan dapat menimbulkan kopling elektromagnetik dan mengurangi efektivitas proteksi.</p>
<h4>Tujuan</h4><p>Mendorong penataan kabel yang mengurangi kopling dan mempertahankan jalur proteksi SPD yang efektif.</p>
<h4>Poin bahasan</h4><ul>
<li>Jalur penghantar yang membawa surja dan jalur menuju beban perlu ditata agar kopling induktif yang tidak diinginkan diminimalkan. (Sumber: IEC 61643-12).</li>
<li>Gunakan segregasi atau pemisahan rute sesuai rancangan panel dan petunjuk produsen peralatan. (Sumber: IEC 60364-5-53).</li>
<li>Hindari membuat loop besar dan persilangan panjang antara penghantar yang dilindungi dan penghantar yang membawa arus surja. (Sumber: IEC 62305-4).</li>
<li>Periksa tata letak, panjang penghantar, sambungan pembumian, dan koordinasi proteksi saat audit panel. (Sumber: IEC 60364-5-53).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kopling elektromagnetik adalah pemindahan gangguan melalui medan antara penghantar, sedangkan segregasi berarti pemisahan rute menurut kebutuhan desain.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan pendekatan $u_{\mathrm{ind}}\approx M\,di/dt$, dengan $M$ sebagai induktansi mutual yang ditentukan oleh geometri penghantar. Telusuri jalur dari terminal masuk, SPD, hingga beban; pisahkan rute dan minimalkan luas loop sesuai instruksi desain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika pendekatan kopling menghasilkan $M=0{,}25$ μH dan $di/dt=0{,}8$ kA/μs, maka $u_{\mathrm{ind}}\approx0{,}25\times0{,}8=0{,}20$ kV atau 200 V. Ini nilai ilustratif untuk menunjukkan pengaruh kopling, bukan batas penerimaan universal; nilai aktual bergantung pada tata letak. Latihan 17.4: Hitung tegangan induksi pendekatan jika $M=0{,}18$ μH dan $di/dt=1{,}5$ kA/μs.</p>
<h4>Batas Cakupan</h4><p>Perhitungan kopling mutual bersifat pendekatan dan evaluasi rinci memerlukan geometri serta karakteristik impuls yang diketahui.</p>
<h4>Keterkaitan</h4><p>Subbab ini terkait dengan panjang sambungan SPD dan tata letak fisik panel MDP atau SDP.</p>
<h4>Kesalahan umum</h4><p>Mengikat semua penghantar menjadi satu bundel demi kerapian tanpa mempertimbangkan jalur arus surja dan koplingnya.</p>
</details>

<details><summary><h3>E. Checklist audit cepat kepatuhan instalasi SPD di panel MDP/SDP</h3></summary>
<p><strong>Brief:</strong> Checklist terstruktur membantu menemukan ketidaksesuaian yang terlihat sebelum pengujian atau pemeriksaan teknis lebih mendalam.</p>
<h4>Tujuan</h4><p>Menyediakan urutan audit visual dan dokumenter untuk panel distribusi utama dan subdistribusi.</p>
<h4>Poin bahasan</h4><ul>
<li>Pastikan tipe SPD, Uc, Up, kemampuan arus, dan konfigurasi sesuai desain serta karakteristik jaringan. (Sumber: IEC 61643-11).</li>
<li>Periksa pemutus atau proteksi cadangan, ukuran dan kondisi penghantar, terminal, serta tanda kerusakan termal. (Sumber: IEC 60364-5-53).</li>
<li>Pastikan jalur sambungan pendek, sambungan pembumian benar, dan rute penghantar tidak menambah kopling yang tidak diinginkan. (Sumber: IEC 61643-12).</li>
<li>Catat status indikator SPD, identitas perangkat, tanggal inspeksi, hasil ukur, dan tindakan korektif. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>MDP adalah panel distribusi utama, SDP adalah panel subdistribusi, dan checklist adalah rekaman pemeriksaan terhadap kriteria desain serta kondisi lapangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan urutan: tinjau dokumen, amankan panel, inspeksi visual, verifikasi kesesuaian perangkat, lalu dokumentasikan temuan. Untuk rekap sederhana, hitung persentase butir terpenuhi sebagai $100\times n_{\mathrm{sesuai}}/n_{\mathrm{diperiksa}}$; hasil rekap tidak menggantikan penilaian risiko.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 16 butir checklist, 13 terpenuhi, 2 tidak terpenuhi, dan 1 belum dapat diverifikasi. Persentase terpenuhi terhadap butir yang diperiksa ialah $100\times13/16=81{,}25\%$; catat dua temuan dan satu butir tertunda terpisah, bukan menganggapnya lulus. Latihan 17.5: Dari 20 butir, 17 terpenuhi dan 3 tidak terpenuhi; hitung persentase terpenuhi dan tentukan jumlah tindakan korektif minimal yang perlu dicatat.</p>
<h4>Batas Cakupan</h4><p>Checklist cepat tidak menggantikan pengujian, inspeksi berkala formal, atau verifikasi desain oleh personel kompeten.</p>
<h4>Keterkaitan</h4><p>Subbab ini menyatukan pemeriksaan sambungan, pemilihan SPD, pembumian, dan tindak lanjut temuan.</p>
<h4>Kesalahan umum</h4><p>Menyatakan instalasi patuh hanya berdasarkan indikator SPD yang masih menunjukkan status normal.</p>
</details>

<details><summary><h3>F. Analisis pascakegagalan SPD terbakar dan langkah pencegahan ulang</h3></summary>
<p><strong>Brief:</strong> SPD yang terbakar harus diperlakukan sebagai petunjuk adanya gangguan yang perlu diselidiki, bukan sekadar komponen yang perlu diganti.</p>
<h4>Tujuan</h4><p>Menyusun langkah aman untuk mendokumentasikan kegagalan, mencari penyebab, dan mengurangi risiko kejadian berulang.</p>
<h4>Poin bahasan</h4><ul>
<li>Isolasi sumber dengan prosedur keselamatan, cegah penyalaan ulang, dan lakukan pemeriksaan oleh personel kompeten. (Sumber: IEC 60364-5-53).</li>
<li>Dokumentasikan posisi SPD, indikator, kerusakan, proteksi cadangan, kondisi terminal, dan riwayat gangguan sebelum pembongkaran bila aman. (Sumber: IEC 61643-12).</li>
<li>Telusuri kemungkinan TOV, netral putus, surja, sambungan longgar, kesalahan konfigurasi, atau kapasitas proteksi yang tidak sesuai. (Sumber: IEC 60364-4-44).</li>
<li>Ganti perangkat dengan spesifikasi yang sesuai dan verifikasi koordinasi, pembumian, serta penyebab awal sebelum mengenergikan kembali. (Sumber: IEC 61643-11).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Analisis pascakegagalan adalah pemeriksaan bukti dan kondisi rangkaian untuk membedakan pemicu, mekanisme kerusakan, serta faktor pemasangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kronologi gangguan, catat hasil ukur dan bukti visual, lalu bandingkan konfigurasi aktual dengan diagram serta data pabrikan. Jangan mengenergikan ulang sebelum sebab yang berbahaya disingkirkan dan penggantian diverifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Catatan pemeliharaan menunjukkan SPD gagal setelah 3 kejadian gangguan dalam 12 bulan, dengan penggantian terakhir 4 bulan lalu. Laju kejadian tercatat ialah $3/12=0{,}25$ kejadian per bulan, atau satu kejadian tiap $12/3=4$ bulan secara rata-rata. Angka ini tidak membuktikan sebab; cocokkan waktu kejadian dengan catatan tegangan, kondisi netral, status proteksi, dan pemeriksaan sambungan. Latihan 17.6: Dalam 18 bulan tercatat 4 kegagalan; hitung laju rata-rata per bulan dan sebutkan tiga bukti yang harus dikumpulkan sebelum penggantian berikutnya.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan forensik kebakaran atau penentuan tanggung jawab memerlukan tenaga ahli dan prosedur investigasi yang sesuai.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan diagnosis TOV, audit panel, kualitas pemasangan, dan pemilihan SPD pengganti.</p>
<h4>Kesalahan umum</h4><p>Mengganti SPD terbakar dengan tipe yang sama tanpa memastikan penyebab kegagalan dan kondisi proteksi di sekitarnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Desain Koordinasi SPD Terpadu &amp; Dokumen Proyek</h2></summary>
<p><strong>Catatan:</strong> Data dan angka berikut merupakan contoh desain konseptual; verifikasi kondisi lokasi, standar yang berlaku, serta koordinasi terhadap data pabrikan sebelum konstruksi.</p>

<details><summary><h3>A. Desain lengkap SPD gedung perkantoran 6 lantai dengan LPS kelas III</h3></summary>
<p><strong>Brief:</strong> Susun konsep proteksi berjenjang untuk gedung enam lantai, dari masuknya suplai hingga beban akhir, dengan LPS kelas III.</p>
<h4>Tujuan</h4><p>Menetapkan arsitektur SPD yang mengurangi tegangan lebih pada instalasi tenaga dan jalur komunikasi secara terkoordinasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Catat sistem pembumian, konfigurasi suplai, lokasi masuk layanan, LPS, jalur logam, dan tingkat ketahanan impuls peralatan sebelum memilih SPD (Sumber: IEC 62305-4).</li>
<li>Evaluasi kebutuhan SPD pada asal instalasi dan koordinasinya dengan proteksi arus lebih serta sistem pembumian (Sumber: IEC 60364-5-53).</li>
<li>Gunakan proteksi berjenjang: SPD Tipe 1 pada masuk layanan bila arus petir sebagian dapat masuk, disusul Tipe 2 pada panel distribusi dan Tipe 3 dekat peralatan sensitif bila diperlukan (Sumber: IEC 61643-12).</li>
<li>Koordinasikan kelas LPS, pembagian arus petir, zona proteksi, dan ikatan ekuipotensial sebagai satu desain, bukan pemilihan SPD terpisah (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>LPS adalah sistem proteksi petir; T1, T2, dan T3 menunjukkan kelas pengujian SPD, sedangkan LPZ menyatakan zona proteksi petir.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari survei suplai dan LPZ, lalu tentukan titik masuk, panel utama, panel lantai, dan beban sensitif; pilih kelas SPD berdasarkan arus yang mungkin masuk dan tingkat proteksi peralatan. Untuk LPS kelas III, parameter impuls tidak ditentukan hanya dari label kelas LPS: pembagian arus, konfigurasi instalasi, dan koordinasi harus dihitung atau diverifikasi menurut desain proyek.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gedung contoh memiliki suplai 400/230 V, enam panel lantai, dan ruang server di lantai 6. Arsitektur awalnya menempatkan T1+T2 di panel utama, T2 di panel lantai yang jalurnya panjang, serta T3 dekat server; jumlah panel lantai adalah 6, sehingga enam lokasi panel lantai diperiksa satu per satu untuk kebutuhan T2. Latihan 18.1: Tentukan data lapangan yang diperlukan sebelum mengubah arsitektur awal tersebut menjadi spesifikasi pembelian.</p>
<h4>Batas Cakupan</h4><p>Contoh ini tidak menetapkan nilai arus petir desain atau menggantikan analisis risiko dan desain LPS proyek.</p>
<h4>Keterkaitan</h4><p>Arsitektur ini menjadi dasar perhitungan parameter pada subbab B dan gambar SLD pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap kelas LPS saja cukup untuk menentukan rating setiap SPD tanpa memeriksa jalur arus dan pembagian arus petir.</p>
</details>

<details><summary><h3>B. Perhitungan Uc, Iimp, In, Up,eff, dan fuse cadangan tiap tingkat panel</h3></summary>
<p><strong>Brief:</strong> Tetapkan parameter SPD per tingkat panel menggunakan data sistem, kebutuhan proteksi, dan batas koordinasi pabrikan.</p>
<h4>Tujuan</h4><p>Memastikan SPD sesuai tegangan operasi, arus impuls, arus nominal, tingkat proteksi efektif, dan perangkat proteksi cadangan.</p>
<h4>Poin bahasan</h4><ul>
<li>Pilih Uc sesuai tegangan maksimum kontinu pada konfigurasi antara penghantar aktif dan bumi atau netral yang dilindungi (Sumber: IEC 61643-11).</li>
<li>Tentukan Iimp untuk SPD Tipe 1 dan In untuk SPD Tipe 2 berdasarkan skenario arus petir serta tingkat paparan yang dirancang (Sumber: IEC 61643-12).</li>
<li>Bandingkan Up SPD dengan tegangan ketahanan impuls peralatan, lalu perhitungkan tambahan tegangan pada sambungan penghantar (Sumber: IEC 60364-5-53).</li>
<li>Gunakan nilai dan jenis fuse cadangan yang diizinkan pabrikan SPD serta koordinasikan dengan proteksi hulu instalasi (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Uc ialah tegangan operasi kontinu maksimum, Iimp arus impuls, In arus nominal pelepasan, Up tegangan proteksi SPD, dan Up,eff tegangan proteksi efektif pada peralatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan konservatif sambungan: $U_{p,\mathrm{eff}}=U_p+L_{\mathrm{tot}}\frac{di}{dt}$, dengan kontribusi induktif sambungan mengikuti geometri dan arus transien aktual. Tentukan fuse cadangan dari tabel pabrikan untuk SPD dan arus hubung singkat prospektif lokasi; jangan menyimpulkan rating fuse hanya dari In atau Iimp.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk panel 230 V fase-netral, dipilih Uc = 275 V, Iimp = 12,5 kA per kutub, In = 20 kA, Up = 1,5 kV; dengan Ltot = 0,30 μH dan laju arus asumsi 1 kA/μs, tambahan induktif = 0,30 × 1 = 0,30 kV, sehingga Up,eff = 1,50 + 0,30 = 1,80 kV. Jika lembar pabrikan menetapkan fuse cadangan maksimum 125 A, perangkat yang dipilih harus memenuhi batas tersebut dan kemampuan pemutusan instalasi; angka ini hanya ilustrasi, bukan rating universal. Latihan 18.2: Hitung Up,eff jika panjang sambungan berubah sehingga Ltot menjadi 0,45 μH, dengan laju arus tetap.</p>
<h4>Batas Cakupan</h4><p>Nilai contoh bukan hasil pembagian arus petir terverifikasi dan tidak boleh dipakai sebagai spesifikasi tanpa konfirmasi pabrikan.</p>
<h4>Keterkaitan</h4><p>Parameter tiap panel harus konsisten dengan arsitektur berjenjang subbab A dan kriteria uji subbab E.</p>
<h4>Kesalahan umum</h4><p>Membandingkan Up tertera saja dengan ketahanan peralatan sambil mengabaikan induktansi kabel penghubung.</p>
</details>

<details><summary><h3>C. Penempatan SPD pada sub-panel PV atap dan sistem komunikasi gedung</h3></summary>
<p><strong>Brief:</strong> Lindungi rangkaian DC fotovoltaik dan antarmuka komunikasi dengan perangkat yang sesuai karakteristik masing-masing rangkaian.</p>
<h4>Tujuan</h4><p>Menentukan lokasi SPD PV dan komunikasi berdasarkan panjang kabel, paparan petir, tegangan operasi, serta jenis sinyal.</p>
<h4>Poin bahasan</h4><ul>
<li>Hitung tegangan rangkaian terbuka PV pada suhu minimum desain dan pilih Ucpv di atas nilai maksimum tersebut sesuai petunjuk produk (Sumber: IEC 61643-11).</li>
<li>Evaluasi kebutuhan SPD pada sisi DC dan AC inverter serta penempatan dekat batas zona atau ujung kabel yang berisiko (Sumber: IEC 62305-4).</li>
<li>Pilih SPD komunikasi yang sesuai dengan jenis antarmuka, tegangan kerja, arus sinyal, laju data, dan skema pembumian (Sumber: IEC 61643-21).</li>
<li>Koordinasikan rute kabel daya dan komunikasi, ikatan ekuipotensial, serta panjang sambungan untuk membatasi tegangan pada peralatan (Sumber: IEC 60364-4-44).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ucpv adalah tegangan operasi kontinu maksimum yang ditetapkan untuk SPD PV; Voc ialah tegangan rangkaian terbuka modul atau string.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk string seri, hitung $V_{oc,\mathrm{dingin}}=N_s V_{oc,\mathrm{STC}}[1+\beta_{Voc}(T_{STC}-T_{min})]$, dengan koefisien suhu dan satuan yang konsisten. Pilih SPD DC dengan Ucpv sekurang-kurangnya sebesar hasil maksimum desain, lalu pastikan rating, polaritas, proteksi cadangan, dan skema pembumian sesuai pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: String memiliki 10 modul, Voc STC 49,5 V per modul, kenaikan Voc terkoreksi suhu 12%; Voc dingin = 10 × 49,5 × 1,12 = 495 × 1,12 = 554,4 V. Dengan demikian Ucpv yang dipilih harus tidak kurang dari 554,4 V; perangkat berlabel 600 V memenuhi pemeriksaan tegangan dasar ini, tetapi rating arus dan koordinasi tetap harus diverifikasi. Latihan 18.3: Hitung Voc dingin untuk 12 modul dengan Voc 48 V dan faktor koreksi suhu 1,10.</p>
<h4>Batas Cakupan</h4><p>Contoh PV tidak mencakup perhitungan arus hubung singkat string, proteksi kebakaran, maupun verifikasi desain inverter.</p>
<h4>Keterkaitan</h4><p>Lokasi SPD PV dan komunikasi harus ditandai pada SLD bersama batas zona proteksi dan ikatan ekuipotensial.</p>
<h4>Kesalahan umum</h4><p>Menggunakan SPD AC pada sisi DC PV atau memilih SPD komunikasi hanya berdasarkan bentuk konektornya.</p>
</details>

<details><summary><h3>D. Penyusunan gambar diagram satu garis (SLD) dengan simbol SPD lengkap</h3></summary>
<p><strong>Brief:</strong> Dokumentasikan topologi proteksi, sambungan, dan identitas perangkat agar gambar dapat dipakai untuk pemasangan serta pemeriksaan.</p>
<h4>Tujuan</h4><p>Menghasilkan SLD yang menunjukkan posisi SPD, sistem pembumian, proteksi cadangan, dan informasi teknis minimum.</p>
<h4>Poin bahasan</h4><ul>
<li>Tampilkan suplai, pemutus utama, busbar, panel turunan, penghantar PE, dan titik ikatan ekuipotensial secara konsisten (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Berikan simbol atau legenda SPD yang membedakan Tipe 1, Tipe 2, Tipe 3, jumlah kutub, serta sambungan ke PE atau netral (Sumber: IEC 61643-12).</li>
<li>Catat Uc, Iimp atau In yang relevan, Up, fuse cadangan, dan identitas model pada tabel perangkat yang terhubung ke SLD (Sumber: IEC 61643-11).</li>
<li>Gambarkan jalur komunikasi dan PV beserta SPD yang sesuai, lokasi pemasangan, dan titik pembumian untuk menghindari jalur proteksi yang ambigu (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>SLD adalah diagram satu garis; simbol SPD wajib dijelaskan dalam legenda proyek dan tidak boleh bergantung pada tafsir gambar.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun alur dari sumber ke beban: sumber–pemutus utama–SPD panel utama–panel lantai–beban, dengan cabang PE dan hubungan SPD yang jelas. Cantumkan kode perangkat, rating, fuse, panjang sambungan rancangan, serta revisi gambar; gunakan simbol standar proyek yang konsisten dan disetujui.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel utama, satu simbol SPD T1+T2 diberi kode SPD-MDB-01; tabel menyatakan Uc 275 V, Iimp 12,5 kA per kutub, In 20 kA, Up 1,5 kV, dan fuse cadangan sesuai pabrikan. Di enam panel lantai, kode SPD-F01 sampai SPD-F06 menunjukkan SPD T2; urutan penomoran menghasilkan 6 perangkat bernomor 01–06. Latihan 18.4: Buat legenda SLD yang membedakan SPD AC, SPD PV DC, dan SPD komunikasi.</p>
<h4>Batas Cakupan</h4><p>Simbol yang dicontohkan bukan pengganti standar gambar teknik atau persetujuan otoritas proyek.</p>
<h4>Keterkaitan</h4><p>SLD menjadi acuan inspeksi, pengujian, daftar material, dan dokumen serah terima.</p>
<h4>Kesalahan umum</h4><p>Menggambar SPD tanpa menunjukkan sambungan PE, proteksi cadangan, atau parameter yang memungkinkan identifikasi perangkat.</p>
</details>

<details><summary><h3>E. Kriteria penerimaan pengujian dan serah terima akhir proyek SPD</h3></summary>
<p><strong>Brief:</strong> Tetapkan pemeriksaan terdokumentasi sebelum energisasi dan serah terima tanpa menguji SPD dengan metode yang dapat merusaknya.</p>
<h4>Tujuan</h4><p>Memastikan pemasangan sesuai desain, perangkat teridentifikasi, dan seluruh bukti pemeriksaan tersedia bagi pemilik.</p>
<h4>Poin bahasan</h4><ul>
<li>Periksa kesesuaian tipe, rating, lokasi, indikator status, dan proteksi cadangan terhadap gambar serta lembar data yang disetujui (Sumber: IEC 61643-12).</li>
<li>Pastikan kontinuitas dan sambungan pembumian serta ikatan ekuipotensial memenuhi desain instalasi (Sumber: IEC 60364-5-53).</li>
<li>Gunakan pemeriksaan dan pengujian instalasi yang sesuai; jangan menerapkan uji tegangan yang dapat merusak SPD tanpa prosedur pabrikan (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
<li>Serahkan rekaman konfigurasi, hasil inspeksi, lembar data, petunjuk penggantian, dan gambar as-built yang telah disahkan (Sumber: IEC 62305-4).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria penerimaan adalah syarat terdokumentasi untuk menerima instalasi; indikator SPD menunjukkan status perangkat menurut rancangan pabrikannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Penerimaan berbasis daftar lulus/gagal terhadap dokumen desain, inspeksi visual, kekencangan dan identifikasi sambungan, kontinuitas PE, serta pemeriksaan indikator. Jika diperlukan pengujian khusus, ikuti metode, batas, dan instrumen yang dinyatakan pabrikan serta standar instalasi yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksa memverifikasi 1 panel utama dan 6 panel lantai; total titik panel = 1 + 6 = 7. Ketujuh panel diperiksa terhadap kode SLD, rating SPD, fuse cadangan, sambungan PE, dan indikator status; bila satu dari 7 panel tidak cocok, status penerimaan keseluruhan tetap tertahan sampai ketidaksesuaian ditutup dan dicatat. Latihan 18.5: Susun tiga bukti wajib yang harus ditambahkan ke berkas bila satu SPD diganti sebelum serah terima.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini tidak menetapkan ambang ukur universal; nilai penerimaan mengikuti desain, standar instalasi, dan petunjuk produsen.</p>
<h4>Keterkaitan</h4><p>Hasil penerimaan menjadi kondisi awal untuk catatan kondisi dan inspeksi berkala pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Menganggap indikator hijau saja membuktikan instalasi dan koordinasi SPD telah memenuhi seluruh kriteria.</p>
</details>

<details><summary><h3>F. Daftar periksa pemeliharaan tahunan dan estimasi biaya siklus hidup</h3></summary>
<p><strong>Brief:</strong> Rencanakan inspeksi berkala, penggantian terukur, dan biaya kepemilikan sepanjang umur layanan.</p>
<h4>Tujuan</h4><p>Menjaga kesiapan proteksi dan menyusun anggaran pemeliharaan berdasarkan kondisi serta umur layanan perangkat.</p>
<h4>Poin bahasan</h4><ul>
<li>Periksa indikator status, alarm jarak jauh, kerusakan fisik, kontaminasi, dan tanda panas berlebih pada setiap SPD (Sumber: IEC 61643-12).</li>
<li>Verifikasi label, sambungan, fuse cadangan, dan kondisi konduktor sesuai prosedur keselamatan serta petunjuk pabrikan (Sumber: IEC 60364-5-53).</li>
<li>Catat gangguan petir, perubahan instalasi, operasi indikator, dan setiap penggantian untuk memperbarui evaluasi proteksi (Sumber: IEC 62305-4).</li>
<li>Susun biaya siklus hidup yang memasukkan biaya awal, inspeksi, penggantian, dan biaya pekerjaan, dengan asumsi yang dinyatakan terbuka (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Biaya siklus hidup adalah total biaya kepemilikan selama periode analisis; inspeksi tahunan tidak menggantikan pemeriksaan setelah kejadian petir atau perubahan instalasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tanpa diskonto, $C_{LCC}=C_0+nC_a+mC_r$, dengan biaya awal $C_0$, biaya inspeksi tahunan $C_a$, jumlah tahun $n$, biaya penggantian $C_r$, dan jumlah penggantian $m$. Untuk anggaran bernilai kini, diskontokan arus biaya tiap tahun memakai tingkat diskonto yang disepakati organisasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk periode 10 tahun, biaya awal Rp18.500.000, inspeksi tahunan Rp1.250.000, dan satu penggantian Rp7.800.000, maka C_LCC = Rp18.500.000 + (10 × Rp1.250.000) + (1 × Rp7.800.000) = Rp18.500.000 + Rp12.500.000 + Rp7.800.000 = Rp38.800.000. Latihan 18.6: Hitung biaya tanpa diskonto untuk 8 tahun, biaya awal Rp16.200.000, inspeksi tahunan Rp900.000, dan dua penggantian masing-masing Rp5.400.000.</p>
<h4>Batas Cakupan</h4><p>Estimasi tidak mencakup kerugian akibat henti operasi, inflasi, pajak, atau nilai waktu uang kecuali dimasukkan secara eksplisit.</p>
<h4>Keterkaitan</h4><p>Temuan pemeliharaan harus memperbarui daftar perangkat, SLD as-built, dan rencana penggantian proyek.</p>
<h4>Kesalahan umum</h4><p>Menunda penggantian SPD yang menunjukkan kegagalan atau menghitung biaya siklus hidup tanpa menyatakan asumsi dan periode analisis.</p>
</details>
</details>
