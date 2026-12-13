<h1>Detektor Cahaya: Kamera, CCD, dan CMOS</h1>
<h2>Daftar Bab Buku 11</h2>
<p><strong>Batas Cakupan:</strong> Sensor CCD versus CMOS; gain, noise, dan efisiensi kuantum; kalibrasi (bias, dark, flat-field); bit depth dan dynamic range; kecepatan baca dan frame rate; pendinginan sensor; dasar fotometri digital untuk astronomi. <strong>TIDAK</strong> membahas pemrosesan citra dan stacking (milik Buku 15 (Astrofisika, Kosmologi, dan Relativitas)), <strong>TIDAK</strong> membahas spektroskopi (milik Buku 13 (Astrofisika, Kosmologi, dan Relativitas)), dan <strong>TIDAK</strong> membahas optika teleskop maupun rig astrofotografi lapangan (milik Buku 10 dan Buku 12).</p>
<details>
<summary><h2>Bab 1: Fisika Semikonduktor dan Efek Fotolistrik pada Silikon</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana energi foton, sifat silikon, dan struktur gerbang MOS menentukan pembentukan serta pengumpulan muatan pada detektor CCD dan CMOS.</p>
<details>
<summary><h3>A. Celah Pita Silikon (1,12 eV) dan Panjang Gelombang Potong (1.100 nm)</h3></summary>
<p><strong>Catatan:</strong> Celah pita menentukan energi minimum foton pembentuk pasangan elektron-hole dan batas respons intrinsik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan energi foton, celah pita silikon, dan panjang gelombang potong.</p>
<h4>Poin bahasan</h4><p>Energi foton berbanding terbalik dengan panjang gelombang. Celah pita silikon tak langsung sekitar 1,12 eV pada suhu kamar. Foton di bawah batas panjang gelombang ideal dapat membangkitkan pasangan elektron-hole; respons dekat batas dipengaruhi suhu, ketebalan, dan desain sensor.</p>
<h4>Definisi &amp; notasi</h4><p>E: energi foton (J atau eV); h: konstanta Planck, 6,626 × 10<sup>−34</sup> J·s; c: laju cahaya, sekitar 2,998 × 10<sup>8</sup> m/s; λ: panjang gelombang (m atau nm); E<sub>g</sub>: celah pita silikon, sekitar 1,12 eV pada suhu kamar; λ<sub>g</sub>: batas ideal saat energi foton sama dengan E<sub>g</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) E = hc/λ; satuan praktis: E (eV) ≈ 1.240/λ (nm). 2) Samakan energi foton dengan celah pita: λ<sub>g</sub> ≈ 1.240/1,12 nm ≈ 1.107 nm, dibulatkan menjadi sekitar 1.100 nm. 3) Jika E ≥ E<sub>g</sub>, eksitasi pita dimungkinkan; jika E &lt; E<sub>g</sub>, penyerapan intrinsik pembentuk pasangan pita tidak berlangsung.</p>
<h4>Contoh &amp; latihan</h4><p>Pada λ = 800 nm, E ≈ 1.240/800 = 1,55 eV. Karena 1,55 eV &gt; 1,12 eV, foton dapat membangkitkan pasangan elektron-hole di silikon. Ini menunjukkan kemungkinan penyerapan, bukan jaminan foton terserap atau muatan terkumpul. Latihan meniru: Hitung energi foton 650 nm dan bandingkan dengan E<sub>g</sub> silikon. Latihan mengubah: Jelaskan mengapa foton 1.200 nm tidak menghasilkan respons pita-ke-pita intrinsik pada silikon ideal.</p>
<h4>Batas Cakupan</h4><p>Membahas batas energi intrinsik, bukan transmisi optik sistem, filter, atau kurva respons sensor tertentu.</p>
<h4>Keterkaitan</h4><p>Batas energi terkait koefisien absorpsi pada subbab B dan pembentukan muatan pada subbab C.</p>
<p><strong>Sumber:</strong> Howell, Steve B. (2006), Handbook of CCD Astronomy, edisi ke-2, Bab 2, §2.1; Janesick, James R. (2001), Scientific Charge-Coupled Devices, edisi pertama, Bab 1, §1.1–1.2.</p>
</details>
<details>
<summary><h3>B. Koefisien Absorpsi Silikon terhadap Panjang Gelombang (UV hingga NIR)</h3></summary>
<p><strong>Catatan:</strong> Koefisien absorpsi menentukan kedalaman penyerapan cahaya dalam silikon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan perbedaan kedalaman penyerapan foton biru dan merah/NIR serta kaitannya dengan volume peka piksel.</p>
<h4>Poin bahasan</h4><p>UV dan biru diserap dekat permukaan, sedangkan merah dan NIR menembus lebih dalam. Ketebalan silikon dan kedalaman pengumpulan memengaruhi penyerapan serta pengumpulan muatan.</p>
<h4>Definisi &amp; notasi</h4><p>α(λ): koefisien absorpsi (cm<sup>−1</sup>); z: kedalaman dari permukaan (cm); I(z): intensitas pada kedalaman z; δ = 1/α: panjang absorpsi karakteristik saat α konstan. Model ideal mengabaikan pantulan, interferensi, dan variasi komposisi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Dalam silikon homogen: I(z) = I<sub>0</sub> exp[−α(λ)z]. 2) Fraksi terserap dalam ketebalan d tanpa pantulan: 1 − exp[−α(λ)d]. 3) Gunakan α(λ) pada panjang gelombang dan suhu relevan; bandingkan δ dengan ketebalan silikon dan kedalaman deplesi atau pengumpulan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan α = 10<sup>4</sup> cm<sup>−1</sup> dan d = 2 μm = 2 × 10<sup>−4</sup> cm. αd = 2, sehingga fraksi terserap 1 − exp(−2) ≈ 0,865 atau 86,5%. α ini asumsi ilustratif, bukan nilai universal. Latihan meniru: Untuk α = 5 × 10<sup>3</sup> cm<sup>−1</sup> dan d = 4 μm, hitung fraksi terserap dengan model yang sama. Latihan mengubah: Jika panjang gelombang bergeser dari biru ke merah dan α menurun, jelaskan perubahan kedalaman penyerapan dan kebutuhan ketebalan silikon.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan nilai absorpsi tiap panjang gelombang atau membahas rancangan optik dan lapisan antirefleksi.</p>
<h4>Keterkaitan</h4><p>Kedalaman penyerapan menentukan lokasi awal muatan, dipengaruhi sumur potensial pada subbab C dan arsitektur kanal pada subbab D.</p>
<p><strong>Sumber:</strong> Howell, Steve B. (2006), Handbook of CCD Astronomy, edisi ke-2, Bab 2, §2.1; Janesick, James R. (2001), Scientific Charge-Coupled Devices, edisi pertama, Bab 1, §1.2–1.3.</p>
</details>
<details>
<summary><h3>C. Kapasitor MOS, Sumur Potensial, dan Kedalaman Deplesi</h3></summary>
<p><strong>Catatan:</strong> Bias gerbang MOS membentuk deplesi untuk mengarahkan fotoelektron menuju penyimpanan piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pembentukan sumur potensial dan pengaturan deplesi melalui bias gerbang MOS.</p>
<h4>Poin bahasan</h4><p>MOS memiliki gerbang, isolator, dan semikonduktor. Tegangan gerbang mengubah muatan permukaan; deplesi mengurangi pembawa mayoritas dan membentuk medan. Profil tegangan antargerbang menentukan lokasi penyimpanan dan pemindahan muatan.</p>
<h4>Definisi &amp; notasi</h4><p>MOS (metal-oxide-semiconductor); V<sub>G</sub> (tegangan gerbang); V<sub>FB</sub> (tegangan pita datar); ε<sub>Si</sub> (permitivitas silikon); N<sub>A</sub> (konsentrasi akseptor substrat tipe-p); W (lebar deplesi); Q (muatan). Polaritas bias akumulasi/deplesi bergantung pada substrat dan struktur perangkat.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tegangan efektif permukaan sederhana: V<sub>G</sub> − V<sub>FB</sub>; analisis lengkap mencakup tegangan oksida dan muatan antarmuka. 2) Deplesi 1D pada substrat tipe-p: W ≈ √[2ε<sub>Si</sub>ψ<sub>s</sub>/(qN<sub>A</sub>)], dengan ψ<sub>s</sub> potensial permukaan dan q muatan elementer. 3) Pilih polaritas bias untuk memperluas deplesi atau memperdalam sumur; profil nyata bergantung pada proses dan geometri.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan ε<sub>Si</sub> = 1,04 × 10<sup>−12</sup> F/cm, ψ<sub>s</sub> = 0,50 V, N<sub>A</sub> = 1,0 × 10<sup>15</sup> cm<sup>−3</sup>, dan q = 1,602 × 10<sup>−19</sup> C, diperoleh W ≈ √(6,49 × 10<sup>−9</sup> cm²) ≈ 8,06 × 10<sup>−5</sup> cm = 0,806 μm. Ini perkiraan ideal. Latihan meniru: Hitung W jika N<sub>A</sub> menjadi 4,0 × 10<sup>15</sup> cm<sup>−3</sup>, parameter lain tetap. Latihan mengubah: Jelaskan pengaruh kenaikan konsentrasi dopan terhadap lebar deplesi pada potensial permukaan sama.</p>
<h4>Batas Cakupan</h4><p>Model dasar tidak mencakup fabrikasi, geometri tiga dimensi, atau clocking sensor spesifik.</p>
<h4>Keterkaitan</h4><p>Sumur dan medan mengumpulkan muatan; kanal terkubur subbab D mengurangi cacat antarmuka.</p>
<p><strong>Sumber:</strong> Howell, Steve B. (2006), Handbook of CCD Astronomy, edisi ke-2, Bab 2, §2.2; Janesick, James R. (2001), Scientific Charge-Coupled Devices, edisi pertama, Bab 1, §1.3–1.4.</p>
</details>
<details>
<summary><h3>D. Kanal Permukaan (Surface-Channel) vs Kanal Terkubur (Buried-Channel)</h3></summary>
<p><strong>Catatan:</strong> Posisi kanal muatan terhadap antarmuka Si-SiO<sub>2</sub> memengaruhi perangkap, transfer, dan sensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kanal dan fungsi implantasi tipe-n dalam menggeser muatan dari antarmuka.</p>
<h4>Poin bahasan</h4><p>Kanal permukaan menempatkan muatan dekat antarmuka silikon-oksida, tempat cacat dapat menjebaknya. Implantasi tipe-n dapat membentuk kanal potensial di bawah permukaan. Kanal terkubur mengurangi interaksi dengan antarmuka, tetapi tidak menghapus semua cacat atau rugi transfer.</p>
<h4>Definisi &amp; notasi</h4><p>Si-SiO<sub>2</sub> ialah antarmuka silikon-dioksida; x<sub>j</sub> kedalaman minimum potensial kanal (μm); N<sub>it</sub> rapat perangkap antarmuka (cm<sup>−2</sup>); N<sub>b</sub> rapat perangkap curah (cm<sup>−3</sup>); Δx tebal efektif kanal terkubur (cm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Petakan profil potensial Φ(x) terhadap kedalaman x dari antarmuka Si-SiO<sub>2</sub>. 2) Bandingkan x<sub>j</sub> = 0 (kanal permukaan) dengan x<sub>j</sub> positif (kanal terkubur akibat implantasi donor). 3) Bandingkan paparan perangkap antarmuka N<sub>it</sub> terhadap perangkap kolom curah N<sub>b</sub>·Δx.</p>
<h4>Contoh &amp; latihan</h4><p>Jika N<sub>it</sub> = 10<sup>10</sup> cm<sup>−2</sup> pada kanal permukaan dan N<sub>b</sub> = 10<sup>12</sup> cm<sup>−3</sup> dalam kanal terkubur setebal Δx = 0,5 μm (5 × 10<sup>−5</sup> cm), jumlah perangkap curah kolom ialah N<sub>b</sub>·Δx = 5 × 10<sup>7</sup> cm<sup>−2</sup>, sekitar 200 kali lebih kecil. Latihan meniru: Hitung rapat perangkap kolom untuk N<sub>b</sub> = 2 × 10<sup>12</sup> cm<sup>−3</sup> dan Δx = 0,4 μm. Latihan mengubah: Mengapa kanal terkubur mengurangi penangkapan muatan, tetapi tetap menyisakan rugi transfer kecil?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip kanal pada CCD/CMOS, bukan resep implantasi, tata letak rangkaian, atau fabrikasi.</p>
<h4>Keterkaitan</h4><p>Lokasi kanal memengaruhi pengumpulan dan pemindahan fotoelektron dari berbagai kedalaman serapan untuk pembacaan sensor.</p>
<p><strong>Sumber:</strong> Howell, Steve B. (2006), Handbook of CCD Astronomy, edisi ke-2, Bab 2, §2.1–2.2; Janesick, James R. (2001), Scientific Charge-Coupled Devices, edisi pertama, Bab 1, §1.4.</p>
</details>
<details>
<summary><h3>E. Efisiensi Konversi Foton-ke-Elektron dan Faktor Fano pada Silikon</h3></summary>
<p><strong>Catatan:</strong> Muatan ditentukan energi foton, relaksasi, pengumpulan, dan statistik pasangan elektron-hole.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan foton optik penghasil satu pasangan dari foton tinggi penghasil banyak pasangan.</p>
<h4>Poin bahasan</h4><p>Energi rata-rata pembentukan pasangan silikon ≈3,65 eV. Foton tampak terserap biasanya menghasilkan satu pasangan terukur, bukan E/3,65; energi berlebih cepat terdisipasi. Foton UV tinggi atau sinar-X menghasilkan banyak pasangan. Faktor Fano mengukur reduksi fluktuasi jumlah pasangan dibanding statistik Poisson.</p>
<h4>Definisi &amp; notasi</h4><p>ε: energi rata-rata per pasangan (≈3,65 eV); N: jumlah pasangan; F: faktor Fano tanpa satuan; σ<sub>N</sub><sup>2</sup>: varians N. Efisiensi kuantum eksternal foton optik dipengaruhi refleksi, absorpsi, rekombinasi, dan pengumpulan muatan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika foton berenergi tinggi terutama kehilangan energi lewat ionisasi, perkirakan N ≈ E/ε, dengan E dalam eV. 2) Model Fano: σ<sub>N</sub><sup>2</sup> ≈ FN. F bergantung pada material dan kondisi, bukan pengali rata-rata pasangan. 3) Foton optik terserap diperkirakan membangkitkan satu pasangan bila energinya melampaui celah pita. Peluang elektron terbaca bergantung pada efisiensi kuantum sensor.</p>
<h4>Contoh &amp; latihan</h4><p>Foton 5,9 keV = 5.900 eV; dengan ε = 3,65 eV, N ≈ 5.900/3,65 ≈ 1.616. Untuk F = 0,12 (ilustratif), σ<sub>N</sub> ≈ √(0,12 × 1.616) ≈ 13,9 pasangan. Ini fluktuasi intrinsik ideal, bukan noise baca kamera. Latihan meniru: Perkirakan pasangan rata-rata untuk foton 2,0 keV dengan ε = 3,65 eV. Latihan mengubah: Bandingkan respons foton tampak 2,0 eV dan sinar-X 2,0 keV; jelaskan perbedaan konversinya.</p>
<h4>Batas Cakupan</h4><p>Mencakup pembentukan muatan dan statistik intrinsik, bukan kalibrasi atau analisis citra.</p>
<h4>Keterkaitan</h4><p>Elektron mengisi sumur potensial subbab C dan menentukan sinyal piksel.</p>
<p><strong>Sumber:</strong> Howell, Steve B. (2006), Handbook of CCD Astronomy, edisi ke-2, Bab 2, §2.1–2.2; Janesick, James R. (2001), Scientific Charge-Coupled Devices, edisi pertama, Bab 1, §1.5.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Arsitektur Sensor CCD dan Mekanisme Transfer Muatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara paket elektron dibentuk, dipindahkan, dibaca, dan dibatasi pada CCD, serta konsekuensi arsitekturnya bagi pengukuran cahaya.</p>
<details>
<summary><h3>A. Siklus Clocking 3-Fase, 2-Fase, dan 4-Fase pada Register Paralel-Serial</h3></summary>
<p><strong>Catatan:</strong> Clocking mengatur sumur potensial CCD untuk memindahkan muatan piksel ke register baca dan penguat keluaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami pemindahan muatan tanpa mencampur paket piksel bersebelahan.</p>
<h4>Poin bahasan</h4><p>Fase clock mengatur urutan sumur potensial. Register paralel menggeser baris ke register serial, yang mengirim paket ke penguat. Jumlah fase dan gelombang mengikuti desain sensor.</p>
<h4>Definisi &amp; notasi</h4><p>φ<sub>i</sub>: fase clock ke-i; V<sub>H</sub>/V<sub>L</sub>: tegangan tinggi/rendah; t<sub>φ</sub>: durasi fase; Q: muatan paket dalam elektron (e⁻). Sumur potensial menahan elektron saat integrasi atau transfer.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Clock 3-fase mengaktifkan φ<sub>1</sub>, φ<sub>2</sub>, φ<sub>3</sub> bergiliran; sumur lebih dalam mengambil paket sebelum fase sebelumnya dilemahkan. 2) Clock 2-fase memakai gerbang atau implantasi asimetris untuk mengarahkan transfer; clock 4-fase mengurutkan empat kelompok gerbang sesuai desain. 3) Untuk N langkah, waktu ideal t = N·t<sub>s</sub>. Waktu dan tepi clock nyata harus sesuai spesifikasi sensor.</p>
<h4>Contoh &amp; latihan</h4><p>1.000 langkah serial pada 10 μs per langkah memerlukan 1.000 × 10 μs = 10.000 μs = 10 ms, belum termasuk keluaran dan jeda clock. Latihan meniru: Hitung waktu untuk 2.048 langkah serial dengan t<sub>s</sub> = 8 μs. Latihan mengubah: Jelaskan mengapa perubahan urutan fase dapat menghambat transfer meski semua gerbang menerima clock.</p>
<h4>Batas Cakupan</h4><p>Mencakup mekanisme clock dan urutan transfer, bukan rancangan penggerak tegangan atau kendali kamera.</p>
<h4>Keterkaitan</h4><p>Clocking mendasari waktu baca arsitektur CCD pada subbab B dan akumulasi ketidaksempurnaan transfer pada subbab C.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, 2006, edisi ke-2, Bab 2, §2.2; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, 2008, edisi ke-2, Bab 7, §7.2.</p>
</details>
<details>
<summary><h3>B. Arsitektur Full-Frame, Frame-Transfer, dan Interline-Transfer CCD</h3></summary>
<p><strong>Catatan:</strong> Area peka dan penyimpanan menentukan penangkapan cahaya, akhir eksposur, dan pembacaan bingkai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan faktor pengisian, kebutuhan shutter mekanis, dan waktu mati tiga arsitektur CCD.</p>
<h4>Poin bahasan</h4><p>Full-frame memakai hampir seluruh area piksel untuk cahaya, tetapi umumnya perlu shutter. Frame-transfer memiliki area penyimpanan terlindung; interline-transfer memiliki kanal penyimpanan di samping area peka. Faktor pengisian tinggi tidak menjamin efisiensi kuantum keseluruhan tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Faktor pengisian f ialah fraksi luas piksel peka cahaya (tanpa satuan). t<sub>exp</sub> ialah lama eksposur dan t<sub>d</sub> waktu mati sebelum eksposur berikutnya (sekon). Efisiensi kuantum QE ialah fraksi foton yang menghasilkan elektron terdeteksi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Perkirakan f = A<sub>aktif</sub>/A<sub>piksel</sub>; mikrolensa dan gerbang dapat mengubah respons efektif. 2) Full-frame memerlukan shutter tertutup saat pembacaan agar cahaya tak terus membentuk muatan. 3) Frame-transfer memindahkan muatan ke area terlindung, interline-transfer ke kanal lokal. Bandingkan t<sub>d</sub> dan potensi smear selama transfer.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk t<sub>exp</sub> = 20 ms dan t<sub>d</sub> = 2 ms, fraksi waktu siklus tanpa eksposur ialah 2/(20 + 2) = 0,091, atau sekitar 9,1%. Arsitektur lebih cepat dapat menguranginya, bergantung pada operasi sistem. Latihan meniru: hitung fraksi waktu mati jika t<sub>exp</sub> = 50 ms dan t<sub>d</sub> = 5 ms. Latihan mengubah: jelaskan kompromi saat kanal penyimpanan interline memperkecil area peka cahaya.</p>
<h4>Batas Cakupan</h4><p>Mencakup struktur sensor dan konsekuensi pembacaan, bukan pemilihan shutter, optika, atau desain sistem pengambilan gambar.</p>
<h4>Keterkaitan</h4><p>Waktu transfer dan luas aktif berkaitan dengan clocking pada subbab A; kapasitas muatan dan luapan dibahas pada subbab D.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, 2006, edisi ke-2, Bab 2, §2.3; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, 2008, edisi ke-2, Bab 7, §§7.2–7.3.</p>
</details>
<details>
<summary><h3>C. Charge Transfer Efficiency (CTE) dan Dampak Ekor Muatan (CTI)</h3></summary>
<p><strong>Catatan:</strong> Perangkap menahan lalu melepas elektron, mengurangi sinyal atau membentuk ekor searah pembacaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung dampak transfer berulang dan mengaitkan kehilangan muatan dengan bias sentroid serta fotometri.</p>
<h4>Poin bahasan</h4><p>CTE ialah fraksi muatan yang pindah per langkah; CTI ialah fraksi yang tertinggal. Kehilangan kecil terakumulasi; waktu pelepasan perangkap membuat ekor bergantung pada sinyal dan kondisi sensor.</p>
<h4>Definisi &amp; notasi</h4><p>CTE dan CTI tak berdimensi; secara sederhana, CTI = 1 − CTE. Q<sub>0</sub> ialah muatan awal dalam e⁻, n jumlah transfer, dan Q<sub>n</sub> muatan tiba. Model ideal menganggap CTE tetap dan muatan hilang tak kembali ke paket.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Model sederhana: Q<sub>n</sub> = Q<sub>0</sub> × CTE<sup>n</sup>; fraksi tertahan setelah n langkah: 1 − CTE<sup>n</sup>. 2) Catat jarak sumber ke register baca; ukur sesuai tingkat sinyal dan suhu operasi. 3) Periksa profil sumber dan latar untuk mendeteksi ekor; evaluasi perubahan fluks dan sentroid.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Q<sub>0</sub> = 30.000 e⁻, CTE = 0,99999, dan n = 1.000, Q<sub>n</sub> ≈ 30.000 × 0,99005 = 29.702 e⁻; kehilangan sekitar 298 e⁻ atau 0,995% muatan awal. Latihan meniru: hitung fraksi muatan yang tiba setelah 2.000 transfer jika CTE = 0,999995. Latihan mengubah: jelaskan mengapa ekor searah transfer dapat menggeser sentroid meski muatan hilang sedikit.</p>
<h4>Batas Cakupan</h4><p>Model eksponensial mengabaikan distribusi perangkap, waktu pelepasan, dan koreksi kalibrasi khusus sensor.</p>
<h4>Keterkaitan</h4><p>CTE bergantung pada clocking di subbab A; mutu pembacaan juga dipengaruhi binning pada subbab E.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, 2006, edisi ke-2, Bab 2, §§2.2–2.3; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, 2008, edisi ke-2, Bab 7, §7.3.</p>
</details>
<details>
<summary><h3>D. Mekanisme Blooming dan Struktur Anti-Blooming Gate (ABG)</h3></summary>
<p><strong>Catatan:</strong> Muatan melebihi kapasitas sumur dapat meluap ke piksel lain; ABG menyediakan jalur pembuangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan blooming serta kompromi pencegahannya terhadap luas aktif dan linearitas.</p>
<h4>Poin bahasan</h4><p>Sumur potensial berkapasitas maksimum; luapan mengikuti arah transfer atau jalur potensial terendah. ABG mengalihkan muatan berlebih ke saluran pembuangan, tetapi dapat mengurangi area peka, mengubah respons, atau menurunkan kapasitas efektif piksel.</p>
<h4>Definisi &amp; notasi</h4><p>Q: muatan piksel (e⁻); Q<sub>FW</sub>: kapasitas sumur penuh (e⁻); Q<sub>ABG</sub>: kapasitas efektif sebelum pengalihan; f: faktor pengisian. Kapasitas dan ambang pengalihan bergantung pada rancangan sensor dan kondisi operasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bandingkan Q dengan Q<sub>FW</sub>. Jika terlampaui, kelebihan ideal ΔQ = Q − Q<sub>FW</sub>. 2) Pada sensor ber-ABG, ukur apakah pengalihan dimulai sebelum sumur penuh; jangan samakan Q<sub>ABG</sub> dengan kapasitas keluaran terkalibrasi tanpa pengukuran. 3) Uji linearitas dengan membandingkan keluaran dan paparan pada rentang muatan; periksa luapan di sekitar piksel sumber terang.</p>
<h4>Contoh &amp; latihan</h4><p>Jika kapasitas sumur 80.000 e⁻ dan muatan 100.000 e⁻, kelebihan ideal ialah 100.000 − 80.000 = 20.000 e⁻, yang berpotensi meluap. ABG dapat membuang sebagian; muatan tertahan bergantung pada ambang pengalihan. Latihan meniru: hitung muatan berlebih untuk Q = 75.000 e⁻ dan Q<sub>FW</sub> = 60.000 e⁻. Latihan mengubah: jelaskan mengapa ABG tidak menjamin respons linear hingga muatan tak terbatas.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemulihan citra jenuh atau penghapusan jejak luapan melalui pemrosesan citra.</p>
<h4>Keterkaitan</h4><p>Kapasitas sumur membatasi sinyal; binning pada subbab E mengubah pengumpulan dan pembacaan muatan beberapa piksel.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, 2006, edisi ke-2, Bab 2, §§2.3–2.4; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, 2008, edisi ke-2, Bab 7, §7.3.</p>
</details>
<details>
<summary><h3>E. Binning Perangkat Keras (On-Chip) vs Binning Perangkat Lunak</h3></summary>
<p><strong>Catatan:</strong> Binning on-chip menjumlahkan muatan sebelum satu pembacaan, mengurangi derau baca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan binning sebelum dan sesudah pembacaan serta membandingkan dampak derau.</p>
<h4>Poin bahasan</h4><p>Binning perangkat keras menjumlahkan muatan di sensor sebelum konversi; perangkat lunak menjumlahkan nilai digital setelah pembacaan piksel. Binning 2 × 2 menggabungkan empat piksel. Keuntungan derau on-chip bergantung pada derau transfer, kapasitas register, dan rantai keluaran.</p>
<h4>Definisi &amp; notasi</h4><p>m: jumlah piksel; S: total sinyal (elektron); σ<sub>r</sub>: derau baca per pembacaan (e⁻ RMS); σ<sub>tot</sub>: derau total (e⁻ RMS). Dengan derau foton Poisson dan derau baca independen, varians m pembacaan = S + mσ<sub>r</sub><sup>2</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) On-chip ideal, satu pembacaan: σ<sub>tot</sub> = √(S + σ<sub>r</sub><sup>2</sup>). Muatan gabungan harus muat dalam kapasitas register dan rentang konversi. 2) Perangkat lunak, m pembacaan terpisah: σ<sub>tot</sub> = √(S + mσ<sub>r</sub><sup>2</sup>), dengan derau baca independen dan derau foton dari S. 3) Bandingkan pada S, m, dan σ<sub>r</sub> sama. Penggabungan membesarkan piksel efektif, tetapi mengurangi informasi spasial per piksel.</p>
<h4>Contoh &amp; latihan</h4><p>Empat piksel masing-masing memberi 1.000 e⁻: S = 4.000 e⁻. Jika σ<sub>r</sub> = 5 e⁻, on-chip menghasilkan σ = √(4.000 + 25) ≈ 63,4 e⁻; perangkat lunak σ = √(4.000 + 4 × 25) ≈ 64,0 e⁻. Latihan meniru: hitung kedua derau total untuk empat piksel dengan S = 2.000 e⁻ dan σ<sub>r</sub> = 4 e⁻. Latihan mengubah: jelaskan kapan keuntungan derau baca on-chip kecil dibandingkan derau foton.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan korelasi derau, ketidakseragaman piksel, kapasitas register, dan pemrosesan citra lanjut.</p>
<h4>Keterkaitan</h4><p>Binning on-chip memakai clocking register (subbab A); kapasitas muatan berkaitan dengan blooming (subbab D).</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, 2006, edisi ke-2, Bab 2, §2.4; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, 2008, edisi ke-2, Bab 7, §§7.2–7.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Arsitektur Sensor CMOS (APS) dan Perbandingan CCD vs CMOS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara piksel CMOS mengubah foton menjadi sinyal digital, arsitektur pembacaannya, serta perbandingannya dengan CCD pada tingkat detektor.</p>
<details>
<summary><h3>A. Piksel Aktif 3T dan 4T (Pinned Photodiode) pada Sensor CMOS</h3></summary>
<p><strong>Catatan:</strong> Piksel aktif mengubah muatan fotodioda menjadi tegangan lokal dengan transistor pembaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami integrasi, transfer, reset, dan penguatan sinyal pada piksel CMOS 3T/4T.</p>
<h4>Poin bahasan</h4><p>Fotodioda mengumpulkan elektron saat integrasi. Piksel 3T memakai transistor reset, source follower, dan select; piksel 4T menambahkan transistor transfer dan pinned photodiode untuk transfer muatan serta correlated double sampling.</p>
<h4>Definisi &amp; notasi</h4><p>Nₑ: elektron terkumpul (e⁻); tᵢ: waktu integrasi (s); C: kapasitansi node (F); q: muatan elektron, sekitar 1,602 × 10⁻¹⁹ C; Vₛ: tegangan sinyal (V). Pendekatan sederhana: ΔV = Nₑq/C. Source follower memberi penguatan tegangan mendekati satu, bukan penguatan daya tanpa batas.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Foton terserap membangkitkan pasangan elektron-lubang; elektron terkumpul menjadi sinyal: Nₑ ≈ ηNγ, dengan η efisiensi kuantum dan Nγ jumlah foton datang. 2) 3T: reset mengatur potensial fotodioda, source follower menyangga sinyal, dan select menghubungkan piksel ke kolom. Pembacaan/reset dapat menyisakan noise reset. 3) 4T: pulsa transfer memindahkan elektron dari pinned photodiode ke floating diffusion; pengurangan sampel reset dan sinyal menekan noise bersama.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 12.000 e⁻ dan C = 10 fF, ΔV = 12.000 × 1,602 × 10⁻¹⁹ C ÷ 10 × 10⁻¹⁵ F = 0,192 V. Nilai ideal ini belum memperhitungkan kapasitansi parasit, faktor konversi rangkaian, atau batas kapasitas sumur. Latihan meniru: Hitung ΔV untuk 8.000 e⁻ pada C = 8 fF. Latihan mengubah: Mengapa transfer muatan 4T yang tidak lengkap dapat meninggalkan sinyal sisa pada pembacaan berikutnya?</p>
<h4>Batas Cakupan</h4><p>Mencakup prinsip piksel dan pembacaan muatan, bukan rancangan mikroelektronika terperinci atau fabrikasi semikonduktor.</p>
<h4>Keterkaitan</h4><p>Konversi lokal menjadi masukan pembacaan kolom-paralel (subbab B) dan memengaruhi noise serta kapasitas (subbab F).</p>
<p><strong>Sumber:</strong> Ian S. McLean, Electronic Imaging in Astronomy, 2008, edisi ke-2, Bab 8, §8.1; C. R. Kitchin, Astrophysical Techniques, 2020, edisi ke-7, Bab 1, §1.1.15.</p>
</details>
<details>
<summary><h3>B. Arsitektur Pembacaan Kolom-Paralel dan ADC Terintegrasi</h3></summary>
<p><strong>Catatan:</strong> Pembacaan paralel memproses banyak kolom serentak, meningkatkan laju keluaran tanpa ADC tunggal ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan dampak rangkaian kolom dan ADC terintegrasi pada waktu baca, kuantisasi, dan noise.</p>
<h4>Poin bahasan</h4><p>Baris piksel dipilih; sinyal dikirim ke rangkaian kolom dan banyak ADC membaca paralel. Laju baca bergantung pada jumlah baris, kecepatan konversi, dan overhead; resolusi ADC menentukan langkah kuantisasi, bukan noise total.</p>
<h4>Definisi &amp; notasi</h4><p>Nᵣ: jumlah baris; N𝚌: jumlah kolom; fₚ: laju piksel total (piksel/s); tᵣᵢₛₑ: waktu baca (s); b: bit ADC; VFS: rentang tegangan masukan penuh (V); qₐ: langkah kuantisasi. ADC ideal: qₐ = VFS/2ᵇ; noise kuantisasi rms ≈ qₐ/√12. Noise ekuivalen elektron bergantung pada gain konversi (V/e⁻) dan noise analog.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Sampel: Nₚ = NᵣN𝚌; tambahkan overscan atau referensi bila dipakai. 2) Waktu ideal: tᵣᵢₛₑ ≈ Nₚ/fₚ. Tambahkan reset, transfer baris, dan overhead antarmuka untuk waktu nyata. 3) Hitung langkah VFS/2ᵇ; bandingkan noise ekuivalen dengan noise baca analog agar resolusi ADC bukan pembatas dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor 4.096 × 4.096 piksel pada 20 juta piksel/s menghasilkan 16.777.216 sampel; waktu ideal 16.777.216 ÷ 20.000.000 = 0,839 s. ADC 16 bit, VFS = 2 V: qₐ = 2/65.536 = 30,5 μV; noise kuantisasi ideal 8,8 μV rms. Waktu aktual bertambah karena overhead. Latihan meniru: Hitung waktu ideal untuk 2.048 × 2.048 piksel pada 10 juta piksel/s. Latihan mengubah: Jika ADC tetap 16 bit tetapi VFS diperkecil, jelaskan perubahan langkah kuantisasi dan syarat agar sinyal tidak terklip.</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip baca dan konversi, bukan protokol antarmuka kamera atau optimasi perangkat lunak akuisisi.</p>
<h4>Keterkaitan</h4><p>Kecepatan baca kolom-paralel memengaruhi waktu eksposur rolling shutter (subbab C) dan perbandingan laju CCD–CMOS (subbab F).</p>
<p><strong>Sumber:</strong> Ian S. McLean, Electronic Imaging in Astronomy, 2008, edisi ke-2, Bab 8, §§8.1–8.2; C. R. Kitchin, Astrophysical Techniques, 2020, edisi ke-7, Bab 1, §1.1.15.</p>
</details>
<details>
<summary><h3>C. Rolling Shutter vs Global Shutter pada Sensor CMOS Astronomi</h3></summary>
<p><strong>Catatan:</strong> Arsitektur piksel menentukan integrasi serentak atau per baris serta luas fotodioda dan derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan rangkaian piksel rolling shutter dan global shutter CMOS serta dampaknya pada area fotodioda dan derau.</p>
<h4>Poin bahasan</h4><p>Rolling shutter memakai piksel 4T standar dengan reset dan baca per baris. Global shutter menambah simpul penyimpan muatan di dalam piksel agar integrasi serentak, yang menyita area fotodioda serta menambah derau kTC atau baca bila tanpa CDS penuh.</p>
<h4>Definisi &amp; notasi</h4><p>A<sub>pik</sub>: luas total piksel (μm<sup>2</sup>); A<sub>PD</sub>: luas aktif fotodioda (μm<sup>2</sup>); FF = A<sub>PD</sub>/A<sub>pik</sub>: faktor isi optik; C<sub>SN</sub>: kapasitansi simpul penyimpan (F); σ<sub>r</sub>: derau baca (e⁻ RMS).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung luas fotodioda tersisa A<sub>PD</sub> = A<sub>pik</sub> − A<sub>rangkaian</sub>. 2) Bandingkan FF = A<sub>PD</sub>/A<sub>pik</sub> antara piksel rolling (4T) dan global (5–8 transistor plus kapasitor penyimpan). 3) Evaluasi penalti derau baca atau kebutuhan mikrolensa akibat penambahan simpul.</p>
<h4>Contoh &amp; latihan</h4><p>Pada piksel 6 × 6 μm<sup>2</sup> (A<sub>pik</sub> = 36 μm<sup>2</sup>), rangkaian 4T menyita 9 μm<sup>2</sup> sehingga A<sub>PD</sub> = 27 μm<sup>2</sup> (FF = 75%). Simpul penyimpan global shutter menyita 16 μm<sup>2</sup>, menyisakan A<sub>PD</sub> = 20 μm<sup>2</sup> (FF ≈ 55,6%). Latihan meniru: Hitung FF jika piksel 5 × 5 μm<sup>2</sup> kehilangan 10 μm<sup>2</sup> untuk rangkaian global shutter. Latihan mengubah: Mengapa simpul penyimpan dalam piksel cenderung menurunkan efisiensi kuantum efektif dan menambah derau gelap parasit?</p>
<h4>Batas Cakupan</h4><p>Hanya arsitektur rangkaian piksel rolling vs global shutter CMOS, bukan kinematika distorsi gerak target maupun pelacakan teleskop.</p>
<h4>Keterkaitan</h4><p>Waktu baca baris terkait arsitektur kolom-paralel pada subbab B; perbandingannya dibahas pada subbab F.</p>
<p><strong>Sumber:</strong> Ian S. McLean, Electronic Imaging in Astronomy, 2008, edisi ke-2, Bab 8, §8.2; C. R. Kitchin, Astrophysical Techniques, 2020, edisi ke-7, Bab 1, §1.1.15.</p>
</details>
<details>
<summary><h3>D. Amp Glow (Pendar Penguat) dan Desain Penekanannya pada CMOS Modern</h3></summary>
<p><strong>Catatan:</strong> Amp glow ialah foton dari rangkaian CMOS aktif yang terdeteksi sensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami asal amp glow, bedanya dari sinyal astronomi, dan desain zero-amp-glow.</p>
<h4>Poin bahasan</h4><p>Transistor/rangkaian pembaca aktif memancarkan foton, terutama inframerah-dekat. Foton pada area peka membentuk pola tambahan yang bergantung pada waktu baca, suhu, dan mode operasi. Emisi ditekan dengan memisahkan, mematikan, atau melindungi sumber saat integrasi.</p>
<h4>Definisi &amp; notasi</h4><p>Nₐ: elektron tambahan akibat amp glow (e⁻); Nₛ: elektron sinyal; tᵢ: waktu integrasi (s); rₐ: laju tambahan lokal (e⁻/s); B(x,y): pola glow pada piksel. Model: Nₐ ≈ rₐtᵢ; distribusi dapat tidak seragam. Zero-amp-glow berarti kontribusi sangat kecil, bukan noise sensor nol.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil paparan gelap dengan waktu integrasi, gain, suhu, dan mode baca sama; pola yang berubah menurut posisi bukan offset konstan. 2) Bandingkan area dekat rangkaian dan area referensi untuk mengukur sinyal tambahan serta ketidakseragaman spasial. 3) Evaluasi penempatan rangkaian, waktu aktif, pelindung optik internal, dan pengukuran gelap pada kondisi operasi relevan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk rₐ = 0,20 e⁻/s/piksel dan integrasi 300 s, Nₐ ≈ 0,20 × 300 = 60 e⁻/piksel. Noise Poisson: √60 ≈ 7,75 e⁻; mengurangi pola rata-rata tidak menghapus fluktuasi foton. Latihan meniru: Hitung elektron tambahan dan noise Poisson untuk rₐ = 0,10 e⁻/s/piksel selama 200 s. Latihan mengubah: Sebutkan pengukuran pembanding untuk membedakan amp glow dari gradien sinyal langit.</p>
<h4>Batas Cakupan</h4><p>Membahas emisi internal sensor dan pengukurannya, bukan kalibrasi lanjutan atau penghilangan pola melalui pemrosesan.</p>
<h4>Keterkaitan</h4><p>Amp glow menambah sinyal gelap dan noise, sehingga perlu dicatat dalam karakterisasi sensor dan perbandingan kinerja pada subbab F.</p>
<p><strong>Sumber:</strong> Ian S. McLean, Electronic Imaging in Astronomy, 2008, edisi ke-2, Bab 8, §§8.2–8.3; C. R. Kitchin, Astrophysical Techniques, 2020, edisi ke-7, Bab 1, §§1.1.14–1.1.15.</p>
</details>
<details>
<summary><h3>E. Sensor sCMOS Ilmiah: Dual-Gain Amplifier dan Mode High Dynamic Range</h3></summary>
<p><strong>Catatan:</strong> Jalur gain berbeda membaca sinyal lemah dengan noise rendah dan mencegah sinyal kuat jenuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami fungsi serta pemilihan atau penggabungan jalur high-gain dan low-gain untuk memperluas rentang dinamis.</p>
<h4>Poin bahasan</h4><p>High-gain memberi lebih banyak volt per elektron dan dapat menurunkan noise baca ekuivalen; low-gain menampung muatan lebih besar sebelum klip. Penggabungan perlu kalibrasi gain, offset, dan batas jenuh; hasil HDR bergantung pada noise, linearitas, serta kesesuaian jalur.</p>
<h4>Definisi &amp; notasi</h4><p>Gₕ dan Gₗ adalah gain high dan low (DN/e⁻); DN ialah hitungan digital. Rₕ dan Rₗ adalah noise baca ekuivalen (e⁻ rms), Fₕ dan Fₗ batas jenuh (e⁻). Keluaran jalur j: Dⱼ = GⱼNₑ + Oⱼ; estimasi muatan: N̂ₑ = (Dⱼ − Oⱼ)/Gⱼ. HDR memperluas rentang dinamis gabungan, tetapi tidak otomatis meningkatkan kualitas pada semua tingkat sinyal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kalibrasi Oⱼ, Gⱼ, Rⱼ, dan batas linear tiap jalur. 2) Gunakan high-gain untuk sinyal kecil; pindah ke low-gain mendekati batas high-gain, setelah konversi ke elektron. 3) Gabungkan dengan bobot berbasis varians, misalnya wⱼ ∝ 1/σⱼ²; abaikan jalur tidak linear atau terklip.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Gₕ = 2 DN/e⁻ dan batas 20.000 DN, batas idealnya 10.000 e⁻. Jika Gₗ = 0,5 DN/e⁻ dengan batas sama, batasnya 40.000 e⁻. Sinyal 8.000 e⁻ menjadi 16.000 DN pada high-gain (belum jenuh); 30.000 e⁻ menjadi 15.000 DN pada low-gain, sementara high-gain terklip. Latihan meniru: Tentukan batas muatan low-gain jika Gₗ = 0,4 DN/e⁻ dan ADC maksimum 16.000 DN. Latihan mengubah: Mengapa offset tak terkalibrasi menimbulkan loncatan saat berpindah dari high-gain ke low-gain?</p>
<h4>Batas Cakupan</h4><p>Membahas pembacaan multi-gain, bukan rekonstruksi HDR atau pengolahan citra lanjut.</p>
<h4>Keterkaitan</h4><p>Gain dan noise baca terkait fotometri digital serta evaluasi kuantitatif CCD dan CMOS pada subbab F.</p>
<p><strong>Sumber:</strong> Ian S. McLean, Electronic Imaging in Astronomy, 2008, edisi ke-2, Bab 8, §8.3; C. R. Kitchin, Astrophysical Techniques, 2020, edisi ke-7, Bab 1, §1.1.15.</p>
</details>
<details>
<summary><h3>F. Perbandingan Kuantitatif CCD Ilmiah vs CMOS Modern untuk Astronomi</h3></summary>
<p><strong>Catatan:</strong> Bandingkan noise, laju baca, keseragaman, binning, biaya pada kondisi dan satuan seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan CCD ilmiah dan CMOS melalui parameter terukur tanpa mengunggulkan teknologi tertentu.</p>
<h4>Poin bahasan</h4><p>Nyatakan noise baca dalam e⁻ rms pada mode dan laju tertentu. CMOS sering membaca paralel lebih cepat; CCD memindahkan muatan ke register keluaran. Ukur keseragaman piksel dan respons. Binning CCD dapat menjumlahkan muatan sebelum baca; pada CMOS, binning sering setelah konversi sehingga dampaknya pada noise berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>R: noise baca (e⁻ rms); S: sinyal (e⁻); D: derau gelap (e⁻); η: efisiensi kuantum; F: kapasitas penuh (e⁻); tᵣ: waktu baca (s). Noise total satu piksel: σₜ = √(S + D + R²), dengan komponen independen dan shot noise Poisson. Samakan suhu, waktu integrasi, gain, ukuran piksel, mode shutter, dan laju baca.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur R dari pasangan bias atau gelap; perhitungkan gain (e⁻/DN) dan metode data. 2) Ukur variasi respons piksel dan linearitas pada rentang sinyal sama; laporkan sebaran atau pola. 3) Bandingkan waktu baca dan noise total pada skenario sama, termasuk binning, kapasitas penuh, shutter, kalibrasi, dan biaya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk S = 100 e⁻ dan D = 4 e⁻, CCD dengan R = 5 e⁻ menghasilkan σₜ = √(100 + 4 + 25) = √129 ≈ 11,36 e⁻. CMOS dengan R = 1,5 e⁻ menghasilkan σₜ = √(100 + 4 + 2,25) = √106,25 ≈ 10,31 e⁻. Selisih terbatas karena shot noise sinyal mendominasi. Latihan meniru: Hitung σₜ untuk S = 25 e⁻, D = 1 e⁻, dan R = 2 e⁻. Latihan mengubah: Jika CMOS lebih cepat dibaca tetapi keseragaman pikselnya lebih buruk, tentukan pengukuran tambahan sebelum memilih sensor.</p>
<h4>Batas Cakupan</h4><p>Mencakup detektor dan kalibrasi dasar; mengecualikan optika, rig, spektroskopi, stacking, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Merangkum piksel, ADC, shutter, amp glow, dan gain A–E sebagai dasar fotometri.</p>
<p><strong>Sumber:</strong> Ian S. McLean, Electronic Imaging in Astronomy, 2008, edisi ke-2, Bab 8, §§8.1–8.3; C. R. Kitchin, Astrophysical Techniques, 2020, edisi ke-7, Bab 1, §§1.1.14–1.1.15.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Efisiensi Kuantum (QE), Iluminasi Depan vs Belakang, dan Fringing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana struktur dan bahan CCD/CMOS menentukan peluang foton menjadi sinyal elektron, serta bagaimana refleksi dan interferensi memengaruhi respons spektral sensor.</p>
<details>
<summary><h3>A. Definisi Efisiensi Kuantum (QE) dan Detective Quantum Efficiency (DQE)</h3></summary>
<p><strong>Catatan:</strong> QE mengukur konversi foton-elektron; DQE mengukur informasi sinyal relatif terhadap derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan QE, pengumpulan muatan, DQE, serta respons pelat fotografi.</p>
<h4>Poin bahasan</h4><p>QE bergantung pada λ, foton terserap, dan muatan terkumpul. QE eksternal memakai foton yang tiba di permukaan aktif. DQE bergantung pada frekuensi spasial dan derau. Respons kuantum pelat fotografi dipengaruhi absorpsi, pusat laten, dan pengembangan.</p>
<h4>Definisi &amp; notasi</h4><p>QE(λ) = Nₑ/Nγ, dengan Nₑ fotoelektron terukur dan Nγ foton datang pada λ; dinyatakan sebagai fraksi atau persen. DQE(u) = SNR²keluar(u)/SNR²masuk(u), dengan u frekuensi spasial dan SNR rasio sinyal terhadap derau. Pengukuran dipengaruhi pengumpulan muatan, gain, derau baca, dan kalibrasi. QE tinggi tak menjamin DQE tinggi untuk semua fitur.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan λ, luas piksel, durasi paparan, dan fluks foton terkalibrasi. 2) Kurangi bias dan sinyal gelap; ubah hitungan digital menjadi elektron memakai gain e⁻/ADU. 3) Hitung QE(λ) = Nₑ/Nγ. Hitung DQE dengan membandingkan kuadrat SNR masukan dan keluaran pada kondisi serta frekuensi spasial sama.</p>
<h4>Contoh &amp; latihan</h4><p>10.000 foton dan sinyal terkoreksi 6.500 e⁻ memberi QE = 6.500/10.000 = 0,65 atau 65%. SNR masukan 20 dan keluaran 12 memberi DQE = 12²/20² = 144/400 = 0,36 atau 36%. DQE mencakup seluruh rantai pengukuran; perbandingan dengan pelat fotografi perlu menyebut spektrum, paparan, dan definisi respons. Latihan meniru: 8.000 foton menghasilkan 5.200 e⁻; hitung QE dalam persen. Latihan mengubah: jelaskan mengapa derau baca atau derau lain dapat membuat DQE lebih rendah daripada QE.</p>
<h4>Batas Cakupan</h4><p>Membahas respons dan derau sensor, bukan optika teleskop atau pengolahan citra.</p>
<h4>Keterkaitan</h4><p>QE membantu memahami respons FSI, BSI, lapisan AR, dan sensor deep-depletion.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em>, 2001, Bab 3, §3.1; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2, 2008, Bab 7, §7.3.</p>
</details>
<details>
<summary><h3>B. Sensor Frontside-Illuminated (FSI), Gerbang Polisilikon, dan Microlens</h3></summary>
<p><strong>Catatan:</strong> Pada FSI, lapisan rangkaian dapat menghalangi atau menyerap cahaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan dampak lapisan FSI pada QE dan fungsi mikrolensa.</p>
<h4>Poin bahasan</h4><p>Cahaya FSI melewati gerbang, isolator, dan interkoneksi. Polisilikon menyerap atau memantulkan cahaya, terutama pada λ pendek. Area peka bisa lebih kecil dari luas piksel; mikrolensa mengarahkannya ke area itu, tetapi tak memulihkan foton terserap atau terpantul.</p>
<h4>Definisi &amp; notasi</h4><p>QE(λ) ialah fraksi foton datang yang terukur sebagai elektron; T(λ) dan R(λ) ialah transmisi dan reflektansi lapisan. Fill factor optik f ialah fraksi luas piksel efektif penerima cahaya sebelum mikrolensa (0 &le; f &le; 1). Efisiensi pengumpulan mikrolensa ηₘ ialah fraksi cahaya yang diarahkan ke area peka. Faktor ini bergantung pada desain dan panjang gelombang.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gambarkan lintasan cahaya FSI, tandai gerbang, interkoneksi, dan fotodioda. 2) Gunakan pendekatan QEefektif(λ) ≈ T(λ) × ηabsorpsi(λ) × ηkumpul(λ); faktor mikrolensa dapat dinyatakan sebagai ηₘ. 3) Bandingkan QE dengan dan tanpa mikrolensa pada λ, geometri, dan kondisi ukur setara.</p>
<h4>Contoh &amp; latihan</h4><p>Pada λ tertentu, misalkan fill factor f = 0,50, transmisi lapisan T = 0,80, absorpsi efektif 0,75, dan pengumpulan muatan 0,90. Tanpa mikrolensa, QE = 0,50 × 0,80 × 0,75 × 0,90 = 0,27 (27%). Dengan mikrolensa (ηₘ = 0,90) dan faktor lain tetap, QE = 0,90 × 0,80 × 0,75 × 0,90 = 0,486 (48,6%). Nilai aktual bergantung geometri dan perlu data pabrikan. Latihan meniru: hitung QE pendekatan untuk T = 0,85, ηabsorpsi = 0,70, dan ηkumpul = 0,95. Latihan mengubah: jelaskan mengapa mikrolensa tak menghilangkan kerugian akibat penyerapan polisilikon.</p>
<h4>Batas Cakupan</h4><p>Membahas lintasan cahaya sensor FSI, bukan rancangan lensa kamera atau teleskop.</p>
<h4>Keterkaitan</h4><p>Subbab C membandingkan FSI dan BSI serta dampak perubahan sisi iluminasi.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em>, 2001, Bab 3, §3.2; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2, 2008, Bab 7, §7.3.</p>
</details>
<details>
<summary><h3>C. Sensor Backside-Illuminated (BSI) dan Proses Penipisan Substrat (Thinning)</h3></summary>
<p><strong>Catatan:</strong> BSI menerima cahaya dari belakang substrat tipis, mengurangi halangan gerbang dan interkoneksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pengaruh iluminasi belakang dan ketebalan substrat terhadap foton mencapai daerah aktif.</p>
<h4>Poin bahasan</h4><p>Iluminasi BSI mengurangi halangan gerbang polisilikon dan metalisasi; penipisan memendekkan jalur cahaya dan muatan ke pengumpul. Substrat 10–20 µm dapat menghasilkan QE &gt;90% pada pita tertentu, bergantung proses dan lapisan. Kendali penipisan dan pasivasi membatasi rekombinasi, kerusakan permukaan, serta ketidakseragaman.</p>
<h4>Definisi &amp; notasi</h4><p>t: ketebalan substrat aktif (µm); α(λ): koefisien absorpsi (µm⁻¹); ℓ(λ) = 1/α(λ): panjang serapan. Fraksi absorpsi pada jarak t: A = 1 − e<sup>−αt</sup>. QE dapat di bawah A akibat refleksi, rekombinasi, dan kehilangan pengumpulan muatan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan sisi iluminasi dan ukur atau gunakan spesifikasi t. 2) Perkirakan A = 1 − e<sup>−α(λ)t</sup>; ini bukan QE karena refleksi dan efisiensi pengumpulan belum dihitung. 3) Periksa kurva QE(λ) dan keseragaman sensor pada panjang gelombang tujuan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk t = 15 µm dan α = 0,20 µm⁻¹, αt = 3, sehingga A = 1 − e<sup>−3</sup> ≈ 1 − 0,0498 = 0,9502, atau sekitar 95,0%. Ini absorpsi ideal, bukan jaminan QE 95%: refleksi dan kehilangan muatan menurunkan QE terukur. Ketebalan 10–20 µm dapat menjadi kompromi desain BSI; respons aktual bergantung pada bahan, pasivasi, dan λ. Latihan meniru: hitung absorpsi ideal untuk t = 12 µm dan α = 0,15 µm⁻¹. Latihan mengubah: jelaskan mengapa substrat lebih tipis tidak selalu menaikkan QE pada semua λ.</p>
<h4>Batas Cakupan</h4><p>Membahas struktur dan respons internal BSI, bukan fabrikasi atau desain perangkat semikonduktor.</p>
<h4>Keterkaitan</h4><p>AR subbab D mengurangi refleksi; subbab E membahas substrat tebal untuk NIR.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em>, 2001, Bab 3, §§3.2–3.3; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2, 2008, Bab 7, §7.5.</p>
</details>
<details><summary><h3>D. Lapisan Anti-Refleksi (AR Coating) dan Respons UV hingga Inframerah-Dekat</h3></summary><p><strong>Catatan:</strong> Lapisan AR mengurangi pantulan sensor melalui indeks bias dan ketebalan yang sesuai panjang gelombang.</p><p><strong>Brief:</strong></p><h4>Tujuan</h4><p>Menjelaskan interferensi lapisan tipis AR dan pengaruhnya pada respons spektral sensor.</p><h4>Poin bahasan</h4><p>Perbedaan indeks bias udara, lapisan, dan semikonduktor menentukan refleksi antarmuka. Ketebalan optik yang tepat melemahkan pantulan pada λ sasaran. Satu lapisan efektif pada pita terbatas; respons UV, tampak, dan inframerah-dekat memerlukan kompromi. Transmisi tinggi tidak menjamin QE tinggi bila absorpsi substrat atau pengumpulan muatan rendah.</p><h4>Definisi &amp; notasi</h4><p>n₀, n₁, nₛ: indeks bias medium datang, lapisan AR, substrat; d: ketebalan film; λ₀: panjang gelombang desain. Untuk datang hampir tegak lurus, d ≈ λ₀/(4n₁). Indeks ideal satu lapisan pada λ₀ ialah n₁ ≈ √(n₀nₛ); nilai nyata dipengaruhi absorpsi, sudut datang, dan bahan.</p><h4>Rumus &amp; prosedur</h4><p>1) Tentukan rentang λ dan indeks bias bahan. 2) Perkirakan d = λ₀/(4n₁); evaluasi refleksi dan transmisi di seluruh pita. 3) Ukur QE(λ) dan bandingkan dengan desain untuk membedakan pengaruh refleksi, absorpsi, dan pengumpulan muatan.</p><h4>Contoh &amp; latihan</h4><p>Untuk λ₀ = 600 nm, udara n₀ = 1,0, dan substrat silikon nₛ ≈ 3,6, indeks lapisan tunggal ideal ialah n₁ = √(1,0 × 3,6) ≈ 1,90 (mendekati Si₃N₄), sehingga d = 600/(4 × 1,90) ≈ 78,9 nm. Rancangan ideal hanya berlaku pada λ dan sudut tertentu; indeks nyata berubah terhadap λ. Latihan meniru: tentukan d untuk λ₀ = 500 nm dan n₁ = 1,90. Latihan mengubah: mengapa lapisan optimal untuk tampak belum tentu memaksimalkan QE UV dan NIR sekaligus?</p><h4>Batas Cakupan</h4><p>Membahas lapisan permukaan sensor dan respons spektralnya, bukan pelapis seluruh elemen optik kamera atau teleskop.</p><h4>Keterkaitan</h4><p>Efek AR melengkapi perbandingan FSI dan BSI serta membantu menafsirkan kurva QE pada subbab A.</p><p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em>, 2001, Bab 3, §3.3; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2, 2008, Bab 7, §7.5.</p></details>
<details>
<summary><h3>E. Sensor Deep-Depletion dan Interferensi Tipis (Etaloning / Fringing)</h3></summary>
<p><strong>Catatan:</strong> Substrat tebal meningkatkan absorpsi NIR, tetapi pantulan koheren menimbulkan fringing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami peningkatan respons NIR dan modulasi spektral akibat interferensi pada substrat tebal.</p>
<h4>Poin bahasan</h4><p>Substrat deep-depletion 40–100 µm meningkatkan penyerapan foton NIR yang panjang serapannya besar. Pantulan depan-belakang membentuk rongga; perubahan λ, ketebalan lokal, atau sudut menggeser fase dan menimbulkan fringing. Pola ini memodulasi respons spektral, bukan QE yang dapat dihapus dengan mengubah gain.</p>
<h4>Definisi &amp; notasi</h4><p>t = ketebalan substrat, n = indeks bias, λ = panjang gelombang, θ = sudut lintasan internal terhadap normal. Beda lintasan optik: Δ ≈ 2nt cos θ; fase relatif φ = 2πΔ/λ. Interferensi berulang tiap fase berubah sebesar kelipatan 2π. Jarak antarfringe bergantung pada t, n, dan λ; kontras ditentukan koherensi serta reflektivitas.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Periksa ketebalan dan kurva QE atau respons spektral, terutama di NIR. 2) Gunakan Δ ≈ 2nt cos θ untuk menilai fase; perubahan fase 2π = satu siklus interferensi. 3) Ukur respons terhadap λ untuk mengenali fringing; kalibrasikan sesuai kondisi, bukan sebagai sinyal objek.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 3,6, t = 50 µm, dan θ ≈ 0, beda lintasan Δ ≈ 2 × 3,6 × 50 µm = 360 µm. Pada λ = 1.000 nm = 1 µm, Δ/λ = 360 siklus optik. Perubahan λ atau ketebalan lokal mengubah fase dan memodulasi respons. Ini jumlah lintasan fase, bukan fringe tampak pada citra; kontras bergantung pada refleksi dan koherensi. Latihan meniru: hitung Δ untuk n = 3,5, t = 40 µm, dan θ = 0. Latihan mengubah: jelaskan mengapa substrat lebih tebal membantu NIR sekaligus memungkinkan fringing.</p>
<h4>Batas Cakupan</h4><p>Membahas absorpsi dan interferensi substrat detektor, bukan stacking atau pemrosesan citra.</p>
<h4>Keterkaitan</h4><p>Subbab C membahas penipisan BSI; bagian ini membahas substrat tebal sensor NIR.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em>, 2001, Bab 3, §3.4; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2, 2008, Bab 7, §7.3 dan §7.5.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Kapasitas Sumur Penuh (Full Well), Linearitas, dan Saturasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas muatan, hubungan respons sensor dengan eksposur, dan penyimpangan yang menentukan rentang aman pengukuran fotometri digital.</p>
<details>
<summary><h3>A. Kapasitas Sumur Penuh (Full Well Capacity / FWC) dalam Elektron</h3></summary>
<p><strong>Catatan:</strong> FWC ialah batas elektron per piksel sebelum jenuh atau meluap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami FWC, sinyal digital, dan rentang ukur sensor.</p>
<h4>Poin bahasan</h4><p>Sumur potensial menampung fotoelektron selama eksposur. FWC dinyatakan dalam elektron per piksel, bukan ADU; nilainya dipengaruhi desain piksel, pembacaan, dan gerbang anti-blooming. Saat jenuh, respons tak lagi sebanding dengan tambahan muatan.</p>
<h4>Definisi &amp; notasi</h4><p>Q<sub>FW</sub> atau FWC ialah muatan maksimum (e⁻/piksel); N<sub>e</sub> jumlah elektron terdeteksi; g gain konversi (e⁻/ADU); S sinyal keluaran (ADU) setelah offset dikurangi. Di wilayah linear, S ≈ N<sub>e</sub>/g dan batas digital ideal S<sub>FW</sub> ≈ Q<sub>FW</sub>/g. Batas ADC bisa di bawah batas sumur fisik.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan Q<sub>FW</sub> sebagai batas muatan nominal; cek gain dan kedalaman bit, jangan samakan dengan rentang kode ADC. 2) Perkirakan S<sub>FW</sub> ≈ Q<sub>FW</sub>/g jika respons linear dan offset dikurangi. 3) Periksa piksel terang, plateau respons, dan keluaran tertinggi; analisis hanya rentang linear terverifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Q<sub>FW</sub> = 40.000 e⁻/piksel dan g = 2,0 e⁻/ADU, S<sub>FW</sub> ≈ 40.000/2,0 = 20.000 ADU. Karena maksimum ADC 65.535 ADU, sumur piksel lebih dahulu mencapai batas. Angka ini perkiraan, bukan pengganti kalibrasi. Latihan meniru: Hitung S<sub>FW</sub> untuk Q<sub>FW</sub> = 30.000 e⁻/piksel dan g = 1,5 e⁻/ADU. Latihan mengubah: Mengapa ADC 16 bit tak menjamin tiap piksel menyimpan 65.535 e⁻?</p>
<h4>Batas Cakupan</h4><p>Mencakup kapasitas muatan dan konversi dasar, bukan rancangan sumur semikonduktor atau fabrikasi sensor.</p>
<h4>Keterkaitan</h4><p>FWC menjadi acuan linearitas (Subbab B), batas aman (Subbab C), dan kompromi ABG (Subbab E).</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.2–3.4; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2.7, dan Bab 4, §4.2.</p>
</details>
<details>
<summary><h3>B. Kurva Linearitas Respons Sensor (ADU vs Waktu Eksposur)</h3></summary>
<p><strong>Catatan:</strong> Eksposur beruntun pada sumber stabil menguji kesebandingan sinyal digital dan waktu sebelum saturasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur linearitas sensor, dengan memisahkan respons, offset, dan variasi cahaya.</p>
<h4>Poin bahasan</h4><p>Setelah koreksi offset, respons ideal sebanding dengan eksposur. Stabilkan sumber dan pencahayaan; hitung rerata wilayah piksel bebas cacat dan saturasi. Kemiringan serta residu menunjukkan rentang kerja.</p>
<h4>Definisi &amp; notasi</h4><p>t: waktu eksposur (sekon); ADU: unit keluaran digital; B: bias/offset (ADU); S(t) = ADU(t) − B: sinyal terkoreksi; k: kemiringan (ADU/s). Untuk cahaya stabil dan sensor linear, S(t) ≈ k·t. Residu Δ(t) ialah selisih pengukuran dari garis acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Estimasi B dari citra gelap atau bias dengan setelan baca sama; jaga suhu, gain, dan mode baca. 2) Rekam beberapa t pada sumber stabil; hitung S(t) dari rerata/median wilayah piksel tetap yang tidak jenuh. 3) Pasang S = k·t pada bagian linear; hitung Δ = S − k·t dan deviasi relatif 100 × Δ/(k·t).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk B = 500 ADU, pada t = 2, 4, 6 s terukur 2.500, 4.500, 6.500 ADU. S = 2.000, 4.000, 6.000 ADU; k = 1.000 ADU/s dan semua titik linear. Pada 8 s, S = 7.800 ADU memberi residu terhadap 8.000 ADU sebesar −200 ADU atau −2,5%. Latihan meniru: Hitung k jika S = 1.800 ADU pada 3 s dan S = 3.000 ADU pada 5 s. Latihan mengubah: Jelaskan bagaimana perubahan intensitas sumber dapat menyerupai non-linearitas sensor.</p>
<h4>Batas Cakupan</h4><p>Uji ini terbatas pada linearitas respons piksel terhadap eksposur, bukan kalibrasi spektral atau pengukuran keluaran optika.</p>
<h4>Keterkaitan</h4><p>Kurva menjadi acuan koreksi pada Subbab C dan membantu mengenali pendekatan ke FWC pada Subbab A.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.2–3.4; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 4, §4.2.</p>
</details>
<details>
<summary><h3>C. Non-Linearitas Mendekati Saturasi dan Koreksi Polinomial</h3></summary>
<p><strong>Catatan:</strong> Respons sumur menyimpang sebelum plateau; batas presisi fotometri ditentukan melalui data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai non-linearitas dekat saturasi dan mengoreksi empiris pada rentang tervalidasi.</p>
<h4>Poin bahasan</h4><p>Deviasi dapat muncul pada fraksi FWC tinggi. Kisaran 70–85% indikatif, bukan ambang universal; batas bergantung toleransi galat dan sensor. Polinomial memodelkan data, bukan memulihkan informasi yang hilang saat saturasi. Uji koreksi pada data terpisah atau di luar rentang pencocokan.</p>
<h4>Definisi &amp; notasi</h4><p>f = N<sub>e</sub>/Q<sub>FW</sub> adalah fraksi kapasitas sumur; ε adalah non-linearitas relatif dalam persen; x adalah sinyal terkoreksi offset; y adalah sinyal linear ekuivalen. Model y = a<sub>1</sub>x + a<sub>2</sub>x² + a<sub>3</sub>x³ memakai koefisien a hasil kalibrasi. Gunakan unit sinyal konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan garis acuan S<sub>lin</sub> = k·t dari eksposur di wilayah rendah yang terbukti linear. 2) Hitung ε = 100 × (S<sub>ukur</sub> − S<sub>lin</sub>)/S<sub>lin</sub> tiap tingkat sinyal; petakan terhadap fraksi FWC atau sinyal. 3) Jika perlu, cocokkan polinomial pada rentang kalibrasi dan evaluasi residu; jangan ekstrapolasi atau koreksi piksel jenuh.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk y = x + 1,0 × 10⁻⁵x² (x dan y dalam ADU), saat x = 10.000 ADU, y = 10.000 + 1.000 = 11.000 ADU. Koreksi invers untuk y = 11.000 ADU menghasilkan x = 10.000 ADU. Berlaku hanya jika koefisien diuji pada rentang relevan. Latihan meniru: Untuk y = x + 2,0 × 10⁻⁶x², hitung y saat x = 5.000 ADU. Latihan mengubah: Jika toleransi fotometri 1%, jelaskan mengapa kurva kalibrasi perlu diperiksa sebelum menetapkan batas sinyal.</p>
<h4>Batas Cakupan</h4><p>Koreksi berbasis pengukuran; tidak menghilangkan saturasi atau merekonstruksi muatan hilang.</p>
<h4>Keterkaitan</h4><p>Subbab B memilih rentang koreksi; Subbab D membahas efek spasial muatan tinggi.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.2–3.4; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 4, §4.2.</p>
</details>
<details>
<summary><h3>D. Efek Brighter-Fatter pada Piksel Silikon Beresolusi Tinggi</h3></summary>
<p><strong>Catatan:</strong> Muatan menggeser fotoelektron berikutnya ke piksel tetangga, melebarkan citra terang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan brighter-fatter dan membedakannya dari kenaikan intensitas pusat seiring bertambahnya sinyal.</p>
<h4>Poin bahasan</h4><p>Elektron tersimpan mengubah potensial dan batas pengumpulan muatan, melebarkan profil sumber terang sebelum saturasi. Efek terlihat pada distribusi spasial atau korelasi antarpiksel, sesuai sensor dan kondisi operasi.</p>
<h4>Definisi &amp; notasi</h4><p>PSF: respons citra sumber titik; FWHM: lebar setengah maksimum (piksel/satuan citra); N<sub>e</sub>: muatan terkumpul; r: jarak piksel dari pusat. Brighter-fatter mengubah PSF terhadap sinyal, sering menaikkan lebar efektif saat N<sub>e</sub> bertambah; ukuran piksel tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bandingkan profil sumber titik pada sinyal berbeda dengan setelan sensor dan metode sama; hindari kelompok jenuh. 2) Ukur FWHM atau momen kedua terhadap sinyal total; kendalikan fokus, gerak citra, dan kondisi pengukuran. 3) Laporkan perubahan lebar atau korelasi antarpiksel terhadap muatan; koreksi spasial memerlukan kalibrasi khusus sensor dan rentang sinyal.</p>
<h4>Contoh &amp; latihan</h4><p>FWHM naik dari 2,00 menjadi 2,06 piksel saat sinyal total naik dari 10.000 menjadi 30.000 e⁻; pengukuran pembanding konsisten. Perubahan relatif: (2,06 − 2,00)/2,00 × 100 = 3,0%. Ini menunjukkan pelebaran, tetapi penyebabnya belum terbukti tanpa kendali pengukuran. Latihan meniru: Hitung kenaikan relatif FWHM dari 1,80 menjadi 1,89 piksel. Latihan mengubah: Sebutkan dua perubahan pengukuran yang dapat meniru pelebaran PSF selain brighter-fatter.</p>
<h4>Batas Cakupan</h4><p>Membahas pengaruh muatan pada distribusi piksel, bukan optika atau pemrosesan citra lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi kajian non-linearitas Subbab C: bentuk citra berubah sebelum respons mencapai saturasi.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.2–3.4; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2.7, dan Bab 4, §4.2.</p>
</details>
<details>
<summary><h3>E. Kompromi Anti-Blooming Gate terhadap FWC dan Linearitas Fotometri</h3></summary>
<p><strong>Catatan:</strong> ABG membatasi blooming, tetapi dapat menurunkan FWC dan linearitas dekat saturasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kompromi ABG antara blooming, FWC, dan kestabilan respons fotometri.</p>
<h4>Poin bahasan</h4><p>ABG mengalihkan muatan berlebih, tetapi struktur atau bias dapat membatasi muatan di wilayah peka. Respons bisa melengkung sebelum keluaran maksimum. Kompromi bergantung pada jenis sensor, bukan label ABG.</p>
<h4>Definisi &amp; notasi</h4><p>ABG (anti-blooming gate) mengalihkan sebagian muatan berlebih; Q<sub>FW</sub> kapasitas efektif piksel dalam e⁻/piksel; S sinyal digital terkoreksi offset dalam ADU; f = N<sub>e</sub>/Q<sub>FW</sub> fraksi kapasitas. Blooming menyebarkan muatan ke piksel lain; saturasi menandai hilangnya respons linear.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur respons terhadap eksposur; catat gain, bias, kondisi sensor, dan setelan gerbang. 2) Estimasi FWC dan ambang deviasi; bandingkan kurva ABG pada kondisi setara. 3) Tetapkan batas fotometri dari toleransi non-linearitas terukur; pencegahan blooming tak menjamin linearitas hingga keluaran maksimum.</p>
<h4>Contoh &amp; latihan</h4><p>Uji hipotetis: sensor tanpa ABG memiliki Q<sub>FW</sub> = 60.000 e⁻/piksel, sedangkan sensor ber-ABG 30.000 e⁻/piksel. Pada gain 2 e⁻/ADU, batas idealnya 30.000 dan 15.000 ADU. Jika deviasi 1% mulai pada 80% FWC sensor ber-ABG, batasnya 0,80 × 30.000 = 24.000 e⁻, atau sekitar 12.000 ADU; angka ini khusus uji tersebut. Latihan meniru: Hitung batas 75% FWC untuk Q<sub>FW</sub> = 40.000 e⁻/piksel dan ubah ke ADU jika g = 2 e⁻/ADU. Latihan mengubah: Mengapa pengurangan blooming tak otomatis melinearkan respons dekat saturasi?</p>
<h4>Batas Cakupan</h4><p>Membahas dampak ABG pada kapasitas dan respons, bukan pemilihan perangkat astrofotografi.</p>
<h4>Keterkaitan</h4><p>ABG memengaruhi FWC (Subbab A), linearitas (Subbab C), serta kalibrasi (Subbab B).</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.2–3.4; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2.7, dan Bab 4, §4.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Gain Sistem, Konversi Analog-ke-Digital (ADC), dan Bit Depth</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana muatan elektron dari piksel dipetakan menjadi kode digital, serta bagaimana gain, kapasitas sumur penuh, derau, dan offset membatasi rentang sinyal yang dapat direkam.</p>
<details>
<summary><h3>A. Definisi Gain Sistem g (e−/ADU) dan Pencocokan dengan Full Well</h3></summary>
<p><strong>Catatan:</strong> Gain menyatakan elektron per ADU dan menentukan pemetaan full well ke rentang ADC tanpa clipping.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan gain agar kode maksimum ADC selaras dengan kapasitas muatan piksel, tanpa membuang rentang full well atau memotong sinyal.</p>
<h4>Poin bahasan</h4><p>Konversi elektron ke ADU; kode ADC N-bit; pencocokan gain dan FWC; dampak gain terhadap clipping dan pemanfaatan kode.</p>
<h4>Definisi &amp; notasi</h4><p>g adalah gain sistem dalam elektron per ADU (e−/ADU); FWC kapasitas sumur penuh dalam elektron; N bit depth ADC; ADU unit digital keluaran. Dengan offset diabaikan, ADU ≈ Q/g untuk muatan Q. ADC unsigned N-bit menyediakan kode 0 sampai 2<sup>N</sup> − 1, sehingga kode maksimum bukan 2<sup>N</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan kode maksimum M = 2<sup>N</sup> − 1 dan FWC yang hendak dipetakan. 2) Gain ideal g<sub>ideal</sub> = FWC/M membuat FWC setara dengan M ADU. 3) Periksa Q/g terhadap M; jika Q/g &gt; M, sinyal terpotong. Gain jauh lebih kecil dari g<sub>ideal</sub> menyisakan kode sebelum sumur penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk FWC = 30.000 e− dan ADC 16-bit, M = 65.535 dan g<sub>ideal</sub> = 30.000/65.535 ≈ 0,458 e−/ADU. Muatan 30.000 e− menghasilkan sekitar 65.535 ADU, tepat pada batas kode; pada g = 0,50 e−/ADU, hasilnya 60.000 ADU dan rentang penuh ADC tidak terpakai sebelum FWC. Latihan meniru: Hitung g<sub>ideal</sub> untuk FWC 20.000 e− dan ADC 14-bit. Latihan mengubah: Jelaskan dampak bit depth ADC lebih rendah terhadap gain pencocokan jika FWC tetap.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas pemetaan muatan-ke-kode sensor, bukan optika, pengaturan kamera astrofotografi, atau pemrosesan citra lanjut.</p>
<h4>Keterkaitan</h4><p>Gain pencocokan mendasari penilaian derau kuantisasi pada subbab B dan rentang dinamis pada subbab C.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.1 dan §3.8; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2.3 dan §2.2.6.</p>
</details>
<details>
<summary><h3>B. Resolusi ADC (12-bit, 14-bit, 16-bit) dan Derau Kuantisasi</h3></summary>
<p><strong>Catatan:</strong> Bit depth menentukan jumlah kode; gain menentukan langkah kode (elektron) dan derau kuantisasi (muatan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung resolusi digital dan membandingkan kuantisasi dengan derau baca pada gain tertentu.</p>
<h4>Poin bahasan</h4><p>Jumlah kode 2<sup>N</sup>; langkah ditentukan g; derau kuantisasi seragam; syarat praktis g ≤ 2·σ<sub>read</sub>.</p>
<h4>Definisi &amp; notasi</h4><p>N = bit depth; g = e−/ADU; σ<sub>q</sub> = simpangan baku derau kuantisasi (elektron); σ<sub>read</sub> = simpangan baku derau baca (elektron). Satu langkah setara g elektron. Untuk galat pembulatan seragam −g/2 hingga +g/2, σ<sub>q</sub> = g/√12.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jumlah kode: 2<sup>N</sup>; 12-bit = 4.096, 14-bit = 16.384, 16-bit = 65.536 kode. 2) Hitung σ<sub>q</sub> = g/√12; untuk ADU, bagi σ<sub>q</sub> dengan g. 3) Syarat g ≤ 2·σ<sub>read</sub> membatasi setengah langkah agar tak melebihi derau baca; tetap periksa rentang FWC.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk g = 0,8 e−/ADU dan σ<sub>read</sub> = 2,0 e−, σ<sub>q</sub> = 0,8/√12 ≈ 0,231 e−. Syarat terpenuhi: 0,8 ≤ 2 × 2,0 = 4,0 e−. Derau kuantisasi lebih kecil daripada derau baca, tetapi sinyal tetap perlu diperiksa terhadap FWC. Latihan meniru: Hitung σ<sub>q</sub> untuk g = 1,2 e−/ADU dan periksa syarat jika σ<sub>read</sub> = 0,5 e−. Latihan mengubah: Mengapa menaikkan bit depth saja tak menjamin derau kuantisasi dalam elektron mengecil jika gain berubah?</p>
<h4>Batas Cakupan</h4><p>Membahas kuantisasi ADC dan derau baca, bukan pemrosesan atau pemulihan informasi terklip.</p>
<h4>Keterkaitan</h4><p>Nilai g dibahas di subbab A; subbab D membahas pengaruh gain pada resolusi efektif.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.1 dan §3.8; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2.3 dan §2.2.6.</p>
</details>
<details>
<summary><h3>C. Dynamic Range (DR) dalam Rasio, Desibel (dB), dan Stop Fotografi</h3></summary>
<p><strong>Catatan:</strong> DR sensor membandingkan sinyal maksimum dengan derau minimum, bukan jumlah bit ADC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung DR dari FWC dan derau baca sebagai rasio, dB, dan stop.</p>
<h4>Poin bahasan</h4><p>DR = FWC/σ<sub>read</sub>; konversi ke dB (basis 10) dan stop (basis 2); beda DR sensor dan bit depth ADC.</p>
<h4>Definisi &amp; notasi</h4><p>DR = FWC/σ<sub>read</sub>, rasio tak berdimensi; keduanya dalam elektron. Konvensi amplitudo: DR<sub>dB</sub> = 20·log<sub>10</sub>(DR); stop = log<sub>2</sub>(DR). Bit depth menyatakan kode ideal ADC; DR sensor ditentukan kapasitas muatan dan lantai derau.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan FWC dan σ<sub>read</sub> dari mode sama; DR = FWC/σ<sub>read</sub>. 2) DR<sub>dB</sub> = 20·log<sub>10</sub>(FWC/σ<sub>read</sub>); rasio amplitudo bukan 10·log<sub>10</sub>. 3) DR<sub>stop</sub> = log<sub>2</sub>(FWC/σ<sub>read</sub>); bandingkan dengan rentang kode ADC untuk mengetahui batas lebih sempit.</p>
<h4>Contoh &amp; latihan</h4><p>FWC = 30.000 e−, σ<sub>read</sub> = 2,0 e−: DR = 30.000/2 = 15.000:1; 20·log<sub>10</sub>(15.000) ≈ 83,52 dB; log<sub>2</sub>(15.000) ≈ 13,87 stop. ADC 16-bit punya 65.536 kode ideal, tetapi bukan berarti DR sensor 16 stop. Latihan meniru: Hitung DR rasio dan stop untuk FWC 24.000 e− serta σ<sub>read</sub> 3 e−. Latihan mengubah: Jika bit depth bertambah, tetapi FWC dan σ<sub>read</sub> tetap, apakah DR fisik sensor otomatis bertambah? Jelaskan.</p>
<h4>Batas Cakupan</h4><p>DR dibatasi pada FWC dan derau baca; tidak mencakup kurva tonal, rentang tampilan, atau pengolahan citra.</p>
<h4>Keterkaitan</h4><p>Subbab A dan B membahas batas digitalisasi; D membahas kompromi FWC dan derau baca saat memilih gain.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.1 dan §3.8; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2.3 dan §2.2.6.</p>
</details>
<details>
<summary><h3>D. Pemilihan Gain (Unity Gain, High-Gain, Low-Gain) pada Kamera CMOS</h3></summary>
<p><strong>Catatan:</strong> Gain menghubungkan muatan piksel dan keluaran digital, menyeimbangkan derau serta rentang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan unity, high-, dan low-gain untuk memilih mode sesuai sinyal.</p>
<h4>Poin bahasan</h4><p>Unity ≈ satu elektron/ADU; high-gain dapat menekan derau baca; low-gain memperbesar ruang kode sebelum ADC jenuh. Periksa FWC efektif dan rentang ADC.</p>
<h4>Definisi &amp; notasi</h4><p>Gain g (e−/ADU): unity umumnya g ≈ 1 e−/ADU (definisi produsen bisa berbeda). High-gain biasanya g lebih kecil, sehingga muatan sama menghasilkan lebih banyak ADU. σ<sub>read</sub>: derau baca (elektron); FWC: kapasitas sumur penuh (elektron).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Catat g, σ<sub>read</sub>, FWC efektif, bit depth, dan batas kode ADC dari spesifikasi atau pengukuran. 2) Perkirakan muatan sebelum clipping: Q<sub>max</sub> ≈ min(FWC, (2<sup>N</sup> − 1)·g); offset mengurangi kode tersedia. 3) Pilih high-gain untuk menekan derau baca jika sinyal muat; low-gain untuk muatan lebih besar atau sinyal terang. Verifikasi tiap mode.</p>
<h4>Contoh &amp; latihan</h4><p>Dua mode kamera 12-bit memiliki FWC efektif 20.000 e−. High-gain: g = 0,5 e−/ADU dan σ<sub>read</sub> = 1,2 e−; batas ADC 4.095 × 0,5 = 2.047,5 e−, sehingga ADC membatasi rentang sebelum FWC. Low-gain: g = 5 e−/ADU dan σ<sub>read</sub> = 3 e−; batas ADC 20.475 e−, sehingga FWC 20.000 e− membatasi. High-gain cocok untuk sinyal lemah; low-gain untuk muatan lebih besar. Latihan meniru: Untuk ADC 14-bit, hitung Q<sub>max</sub> jika g = 1 e−/ADU dan FWC = 12.000 e−. Latihan mengubah: Mode mana lebih sesuai untuk piksel terang jika high-gain mengklip lebih dahulu?</p>
<h4>Batas Cakupan</h4><p>Membahas gain sensor CMOS, bukan rig astrofotografi, optika, atau strategi pencitraan.</p>
<h4>Keterkaitan</h4><p>Terkait subbab A (pencocokan), B (derau kuantisasi), dan C (dynamic range).</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.1 dan §3.8; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2.3 dan §2.2.6, serta Bab 7, §7.2.3.</p>
</details>
<details>
<summary><h3>E. Pengaturan Offset (Pedestal) untuk Mencegah Negative Clipping</h3></summary>
<p><strong>Catatan:</strong> Offset/pedestal menambahkan nilai dasar agar derau baca di sekitar sinyal gelap tidak terpotong batas bawah ADC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih offset yang memberi ruang di bawah sinyal tanpa banyak mengurangi rentang atas ADC atau menganggap pedestal sebagai sinyal optik.</p>
<h4>Poin bahasan</h4><p>ADC unsigned tak menyimpan kode negatif. Pedestal menggeser derau gelap ke kode positif, tetapi offset besar mengurangi ruang bagi sinyal terang.</p>
<h4>Definisi &amp; notasi</h4><p>P adalah offset digital (ADU); g gain sistem (e−/ADU); σ<sub>read</sub> derau baca (elektron); σ<sub>read,ADU</sub> = σ<sub>read</sub>/g. Model pembacaan: ADU ≈ P + Q/g + n/g, dengan Q muatan sinyal dan n fluktuasi derau (elektron). Kode minimum ADC adalah 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Samakan satuan: σ<sub>read,ADU</sub> = σ<sub>read</sub>/g. 2) Beri margin kσ di atas nol: P ≥ k·σ<sub>read,ADU</sub>; pilih k sesuai toleransi clipping dan kamera. 3) Jaga rentang atas: P + Q<sub>maks</sub>/g ≤ 2<sup>N</sup> − 1.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ<sub>read</sub> = 2 e− dan g = 0,5 e−/ADU, derau baca = 4 ADU. P = 20 ADU memberi margin 5σ (20/4 = 5); rata-rata pembacaan gelap 20 ADU, bukan nol. Pada ADC 12-bit, ruang di atas pedestal = 4.095 − 20 = 4.075 ADU. Uji juga batas atas. Latihan meniru: Hitung pedestal minimum untuk margin 4σ jika σ<sub>read</sub> = 1,5 e− dan g = 0,5 e−/ADU. Latihan mengubah: Jelaskan mengapa pedestal mencegah clipping bawah, tetapi meningkatkan risiko clipping atas.</p>
<h4>Batas Cakupan</h4><p>Mencakup offset dasar dan clipping keluaran sensor, bukan pengurangan bias, kalibrasi citra lanjutan, atau pemrosesan pascapengambilan.</p>
<h4>Keterkaitan</h4><p>Offset mengurangi kode tersedia untuk pencocokan gain (subbab A) dan pemilihan batas sinyal (subbab D).</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.1 dan §3.8; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2.3 dan §2.2.6, serta Bab 7, §7.2.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Derau Foton, Derau Baca (Read Noise), dan Correlated Double Sampling</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membahas derau foton, derau baca (read noise), dan correlated double sampling.</p>
<details>
<summary><h3>A. Statistik Poisson dan Derau Tembakan Foton (Photon Shot Noise)</h3></summary>
<p><strong>Catatan:</strong> Derau tembakan muncul dari variasi acak foton terdeteksi pada laju rata-rata tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan statistik Poisson, derau tembakan, dan batas SNR ideal sensor CCD/CMOS.</p>
<h4>Poin bahasan</h4><p>Foton independen memberi hitungan Poisson dengan varians sama dengan nilai harapan. Simpangan baku dan SNR ideal naik menurut akar jumlah elektron; derau elektronik tak menghapus batas ini.</p>
<h4>Definisi &amp; notasi</h4><p>N: rata-rata elektron foto selama paparan (e⁻); n: hitungan aktual per piksel. Poisson: E[n] = N dan Var(n) = N. σ<sub>shot</sub> = √N: simpangan baku derau tembakan (e⁻ RMS); SNR: rasio sinyal rata-rata terhadap simpangan baku. N menghitung elektron terdeteksi, bukan semua foton datang; efisiensi kuantum memengaruhi jumlahnya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan N dari muatan sinyal, koreksi bias dan gelap bila perlu, lalu konversi ADU ke elektron dengan faktor gain. 2) Untuk Poisson: varians σ<sub>shot</sub>² = N e⁻²; simpangan baku σ<sub>shot</sub> = √N e⁻ RMS; fluktuasi relatif σ<sub>shot</sub>/N = 1/√N. 3) Dengan derau tembakan saja, SNR<sub>ideal</sub> = N/√N = √N. Derau baca, arus gelap, latar, dan ketidakseragaman menurunkan SNR aktual; rumus bukan jaminan kinerja kamera.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 10.000 e⁻: σ<sub>shot</sub> = √10.000 = 100 e⁻ RMS, SNR ideal = 10.000/100 = 100, fluktuasi relatif = 1%, dan varians Poisson = 10.000 e⁻². Latihan meniru: Piksel mengumpulkan 2.500 e⁻. Hitung σ<sub>shot</sub> dan SNR ideal. Latihan mengubah: Jika elektron foto menjadi empat kali, bagaimana perubahan simpangan baku absolut dan fluktuasi relatif? Apakah SNR ideal naik empat kali?</p>
<h4>Batas Cakupan</h4><p>Mencakup statistik muatan dan batas SNR ideal CCD/CMOS, bukan optika atau pemrosesan.</p>
<h4>Keterkaitan</h4><p>Menjadi acuan membandingkan derau tembakan dan derau baca pada fotometri digital.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 6, §6.3, §6.5, §6.7; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.5, dan Bab 4, §4.3.</p>
</details>
<details>
<summary><h3>B. Sumber Derau Baca: White Noise, Flicker (1/f), dan Telegraph Noise (RTS)</h3></summary>
<p><strong>Catatan:</strong> Derau baca muncul saat MOSFET mengubah muatan piksel menjadi tegangan, bukan foton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan white, flicker, RTS pada penguat CCD/CMOS sebagai derau muatan ekuivalen.</p>
<h4>Poin bahasan</h4><p>White memiliki rapat spektral datar, flicker meningkat pada frekuensi rendah, dan RTS berasal dari perangkap pembawa yang berpindah keadaan. Hasil ukur dipengaruhi bandwidth, waktu sampel, dan konversi tegangan-ke-muatan.</p>
<h4>Definisi &amp; notasi</h4><p>v_n: tegangan derau keluaran (V RMS); S_v(f): rapat spektral daya tegangan (V²/Hz); B: bandwidth derau ekuivalen (Hz); C_conv: gain konversi keluaran (V/e⁻); σ_Q: derau muatan ekuivalen (e⁻ RMS). Model white satu sisi: S_v(f)=e_n² konstan; flicker sederhana: S_v(f)=K/f, K dalam V². RTS memiliki dua tingkat berjarak ΔV dan probabilitas okupansi p serta 1−p.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur derau tegangan saat baca pada bandwidth tetap; untuk white, σ_v²=e_n²B. 2) Integrasikan spektrum: σ_v²=∫S_v(f)df; flicker memerlukan batas frekuensi bawah dan atas agar hasil terhingga. 3) Konversi ke muatan: σ_Q=σ_v/C_conv; varians ideal RTS dua-keadaan: p(1−p)(ΔV)² sebelum konversi.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan C_conv=5 μV/e⁻ dan derau 15 μV RMS pada bandwidth baca sama, derau ekuivalen 15/5=3 e⁻ RMS. Pisahkan komponen dengan analisis spektrum atau pengukuran tambahan. Latihan meniru: Gain 4 μV/e⁻ dan derau 20 μV RMS; hitung σ_Q dalam e⁻ RMS. Latihan mengubah: Mengapa waktu baca lebih lama mengubah kontribusi flicker dan peluang mengamati loncatan RTS, tetapi tidak otomatis menghilangkan derau white?</p>
<h4>Batas Cakupan</h4><p>Membahas derau penguat CCD/CMOS dan pengukuran dasar tanpa optika, spektroskopi, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Derau penguat melengkapi derau foton, memengaruhi anggaran derau, kalibrasi, dan ketidakpastian fotometri.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 6, §6.3, §6.5, §6.7; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.5, dan Bab 4, §4.3.</p>
</details>
<details>
<summary><h3>C. Prinsip Correlated Double Sampling (CDS) untuk Meredam kTC Reset Noise</h3></summary>
<p><strong>Catatan:</strong> CDS mengurangkan dua sampel pada keadaan reset sama untuk membatalkan derau reset berkorelasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami sampel level reset sebelum transfer dan level sinyal sesudahnya untuk mengurangi derau reset kTC pada keluaran CCD atau CMOS.</p>
<h4>Poin bahasan</h4><p>Asal derau reset termal; urutan sampel; pembatalan dan batasnya; derau baca tak berkorelasi.</p>
<h4>Definisi &amp; notasi</h4><p>C ialah kapasitansi node sense (F), k konstanta Boltzmann (J/K), T suhu mutlak (K), q muatan elementer (C). Derau reset RMS ideal: σV = √(kT/C), setara muatan RMS σQ = √(kTC). VR ialah sampel reset, VS sampel setelah transfer, dan ΔV = VR − VS keluaran CDS untuk polaritas sinyal positif.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Reset node keluaran; ambil VR sebelum muatan dipindahkan ke node sense. 2) Transfer muatan, tunggu stabil, lalu ambil VS; hitung ΔV = VR − VS. Muatan ideal Q = CΔV, atau jumlah elektron n = CΔV/q. 3) Pengurangan membatalkan offset reset yang sama. Derau yang tak berkorelasi tak terhapus sempurna; derau baca independen RMS σr per sampel menjadi √2σr pada selisih.</p>
<h4>Contoh &amp; latihan</h4><p>Pada T = 300 K dan C = 10 fF, σV = √(1,38×10⁻²³ × 300 / 10⁻¹⁴) ≈ 0,643 mV, atau sekitar 40 elektron RMS. Jika VR = 1,2000 V dan VS = 1,1808 V, ΔV = 19,2 mV; Q = 1,92×10⁻¹⁶ C, setara kira-kira 1.200 elektron. Ini sinyal terukur, bukan sisa derau reset ideal. Latihan meniru: Untuk C = 20 fF dan ΔV = 8,0 mV, hitung Q dan n. Latihan mengubah: Mengapa derau reset yang berubah antara sampel tidak terhapus sempurna oleh CDS?</p>
<h4>Batas Cakupan</h4><p>Membahas pembacaan CCD/CMOS dan kalibrasi dasar, bukan optika teleskop, rig astrofotografi, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>CDS menghubungkan model derau baca detektor dengan pengukuran sinyal untuk fotometri digital.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 6, §§6.3, 6.5, 6.7; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.5, dan Bab 4, §4.3.</p>
</details>
<details>
<summary><h3>D. Skipper CCD dan Pembacaan Berulang Sub-Elektron</h3></summary>
<p><strong>Catatan:</strong> Skipper CCD membaca muatan piksel berulang kali secara non-destruktif, menekan derau baca efektif hingga di bawah satu elektron per piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami penurunan derau baca melalui N pembacaan dan perataan, serta asumsi dan batasnya.</p>
<h4>Poin bahasan</h4><p>Pembacaan berulang tanpa mengosongkan piksel; perataan N sampel dengan derau acak tak berkorelasi; makna derau sub-elektron untuk sinyal lemah; kompromi jumlah pembacaan, waktu, dan kestabilan.</p>
<h4>Definisi &amp; notasi</h4><p>Q: muatan piksel (e⁻); N: jumlah pembacaan; xᵢ: hasil pembacaan ke-i (e⁻); x̄: rata-rata N hasil; σᵣ: simpangan baku derau baca satu pembacaan (e⁻); σ̄ᵣ: derau baca rata-rata. Sub-elektron berarti σ̄ᵣ &lt; 1 e⁻, bukan muatan elektron terpecah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Baca muatan berulang tanpa memindahkan atau menghapusnya; catat xᵢ. 2) Hitung x̄ = (x₁ + x₂ + … + xN)/N. Jika derau acak, bermean nol, dan tak berkorelasi, σ̄ᵣ = σᵣ/√N. 3) Periksa kestabilan dan korelasi, lalu bandingkan dengan target; korelasi atau drift mengurangi penurunan nyata menurut hukum √N.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σᵣ = 3,0 e⁻ dan N = 9 pembacaan independen, σ̄ᵣ = 3,0/√9 = 1,0 e⁻. Untuk N = 16, hasil model 0,75 e⁻, yakni sub-elektron; derau foton tetap ada. Latihan meniru: Kamera memiliki σᵣ = 4,0 e⁻. Berapa N minimum agar model ideal memprediksi σ̄ᵣ ≤ 0,5 e⁻? Latihan mengubah: Mengapa korelasi atau drift antarpembacaan dapat menggagalkan penurunan derau sebesar 1/√N?</p>
<h4>Batas Cakupan</h4><p>Membahas fisika pembacaan CCD dan kalibrasi dasar, bukan optika teleskop, rig astrofotografi, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi bahasan derau baca dan correlated double sampling, serta membantu menafsirkan batas deteksi fotometri digital pada sinyal lemah.</p>
<p><strong>Sumber:</strong> James R. Janesick, Scientific Charge-Coupled Devices (2001), Bab 6, §§6.3, 6.5, 6.7; Steve B. Howell, Handbook of CCD Astronomy, edisi ke-2 (2006), Bab 3, §3.5, dan Bab 4, §4.3.</p>
</details>
<details>
<summary><h3>E. Rezim Sky-Background Limited dan Syarat Eksposur Optimal</h3></summary>
<p><strong>Catatan:</strong> Rezim berlaku saat varians foton langit per piksel melebihi varians derau baca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan eksposur minimum saat varians langit sepuluh kali varians derau baca.</p>
<h4>Poin bahasan</h4><p>Rezim sky-background limited; faktor sepuluh; laju foton langit dan eksposur; penerapan pada piksel/aperture; asumsi serta batas eksposur optimal.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>sky</sub>: elektron foto langit/piksel (e<sup>−</sup>); &sigma;<sub>read</sub>: derau baca RMS/piksel (e<sup>−</sup>), varians &sigma;<sub>read</sub><sup>2</sup> dalam (e<sup>−</sup>)<sup>2</sup>; b<sub>sky</sub>: laju elektron langit/piksel (e<sup>−</sup> s<sup>−1</sup>); t: eksposur (s). Foton Poisson: varians sky = N<sub>sky</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) N<sub>sky</sub> = b<sub>sky</sub>t; varians baca = &sigma;<sub>read</sub><sup>2</sup>; syarat b<sub>sky</sub>t &ge; 10&sigma;<sub>read</sub><sup>2</sup>. 2) Jika b<sub>sky</sub> diketahui, t<sub>min</sub> = 10&sigma;<sub>read</sub><sup>2</sup>/b<sub>sky</sub>; samakan satuan. 3) Untuk aperture n piksel seragam, varians sky total nN<sub>sky</sub> dan baca n&sigma;<sub>read</sub><sup>2</sup>; faktor n saling meniadakan. Hindari saturasi.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan &sigma;<sub>read</sub> = 5 e<sup>−</sup> RMS/piksel dan b<sub>sky</sub> = 2,5 e<sup>−</sup> s<sup>−1</sup> piksel<sup>−1</sup>, ambang langit 10(5)<sup>2</sup> = 250 e<sup>−</sup>/piksel dan t<sub>min</sub> = 250/2,5 = 100 s. Pada 100 s, varians sky 250 (e<sup>−</sup>)<sup>2</sup>, sepuluh kali varians baca 25 (e<sup>−</sup>)<sup>2</sup>. Latihan meniru: Untuk &sigma;<sub>read</sub> = 4 e<sup>−</sup> RMS dan b<sub>sky</sub> = 1,6 e<sup>−</sup> s<sup>−1</sup> piksel<sup>−1</sup>, hitung t<sub>min</sub>. Latihan mengubah: Bagaimana t<sub>min</sub> berubah jika laju latar langit menjadi dua kali lipat, dengan derau baca tetap?</p>
<h4>Batas Cakupan</h4><p>Mencakup statistik derau detektor, kalibrasi, fotometri digital; mengecualikan optika dan pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Menggabungkan varians foton dan baca untuk menentukan eksposur sebelum fotometri.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 6, §6.3, §6.5, §6.7; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.5, dan Bab 4, §4.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Arus Gelap (Dark Current), Pendinginan Sensor, dan Pengendalian Termal</h2></summary>
<p><strong>Catatan:</strong> Bab 8 membahas arus gelap (dark current), pendinginan sensor, dan pengendalian termal.</p>
<details>
<summary><h3>A. Pembangkitan Termal Elektron dan Hukum Penggandaan Suhu (5–7 °C)</h3></summary>
<p><strong>Catatan:</strong> Elektron termal menambah sinyal tanpa cahaya; arus gelap naik saat sensor menghangat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami pengaruh suhu dan celah pita pada pembangkitan termal serta aturan penggandaan.</p>
<h4>Poin bahasan</h4><p>Panas membebaskan elektron melintasi celah pita, membentuk pasangan elektron-lubang. Peluang pembangkitan bergantung eksponensial pada energi aktivasi relatif terhadap kT. Arus gelap CCD/CMOS kira-kira berlipat tiap 5–7 °C, bergantung sensor dan suhu. Pendinginan mengurangi, bukan menghilangkan, sinyal gelap.</p>
<h4>Definisi &amp; notasi</h4><p>I_d ialah arus atau laju muatan gelap (misalnya e⁻/piksel/s); T suhu mutlak (kelvin); E_g celah pita silikon, sekitar 1,12 eV dekat suhu ruang; k konstanta Boltzmann, 8,617 × 10⁻⁵ eV/K. E_g/(2kT) tak berdimensi pada model pembangkitan intrinsik; model nyata dapat memiliki energi aktivasi efektif berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Model: I_d(T) ∝ T^n exp[−E_g/(2kT)]; n bergantung mekanisme, sedangkan bagian eksponensial menjelaskan sensitivitas suhu. 2) Untuk perubahan kecil, gunakan I₂/I₁ ≈ 2^(ΔT/ΔT₂), dengan ΔT₂ sekitar 5–7 °C; ini perkiraan, bukan konstanta universal. 3) Bandingkan pengukuran pada waktu integrasi dan pengaturan sensor sama; kurangi bias bila perlu, serta catat suhu dan satuan laju muatan.</p>
<h4>Contoh &amp; latihan</h4><p>Arus 4 e⁻/piksel/s pada 0 °C, dengan penggandaan tiap 6 °C, diperkirakan menjadi 16 e⁻/piksel/s pada 12 °C: 2^(12/6) = 4. Hasil empiris dapat menyimpang. Latihan meniru: Arus 3 e⁻/piksel/s pada 5 °C, mengganda tiap 5 °C. Perkirakan pada 15 °C. Latihan mengubah: Mengapa aturan penggandaan tidak sama untuk semua sensor dan suhu?</p>
<h4>Batas Cakupan</h4><p>Cakupan: fisika sensor, arus gelap, kalibrasi; bukan optika, spektroskopi, stacking, atau pemrosesan.</p>
<h4>Keterkaitan</h4><p>Membantu memilih suhu operasi serta memahami sinyal gelap dalam kalibrasi dan fotometri.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.6; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §7.3–7.4.</p>
</details>
<details>
<summary><h3>B. Teknologi Multi-Pinned Phase (MPP) untuk Menekan Arus Gelap Permukaan</h3></summary>
<p><strong>Catatan:</strong> MPP menekan arus gelap antarmuka, bukan komponen bulk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bias gerbang CCD mengurangi pembangkitan termal antarmuka.</p>
<h4>Poin bahasan</h4><p>Perangkap antarmuka Si-SiO₂ menjadi pusat pembangkitan. Bias MPP menjaga permukaan kaya lubang (sering disebut inversi pada kanal-n), mengurangi elektron minoritas dan arus gelap permukaan. Komprominya: tegangan clock, kapasitas sumur, dan kompatibilitas perangkat.</p>
<h4>Definisi &amp; notasi</h4><p>I<sub>d,s</sub> ialah laju arus gelap permukaan; I<sub>d,b</sub> komponen bulk (keduanya e⁻ piksel⁻¹ s⁻¹). Q<sub>h</sub> ialah muatan lubang antarmuka (C cm⁻²); V<sub>g</sub> tegangan gerbang (V). Tanda bias akumulasi lubang bergantung pada struktur dan acuan tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada CCD kanal-n, buat level rendah fase clock cukup negatif terhadap substrat untuk menarik lubang; patuhi batas tegangan pabrikan. 2) Lapisan kaya lubang mengurangi elektron minoritas bagi perangkap. Konseptual, I<sub>d</sub> = I<sub>d,s</sub> + I<sub>d,b</sub>; MPP terutama menekan suku permukaan. 3) Ukur laju gelap pada suhu dan waktu integrasi tetap. Bandingkan MPP aktif/nonaktif setelah koreksi bias; penurunan bukan bukti perubahan komponen bulk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu dan kondisi baca sama, laju turun dari 0,20 menjadi 0,01 e⁻ piksel⁻¹ s⁻¹. Penurunan relatif (0,20 − 0,01)/0,20 = 0,95, atau 95%; nilai ini bukan universal. Latihan meniru: laju turun dari 0,30 menjadi 0,06 e⁻ piksel⁻¹ s⁻¹. Hitung penurunan relatif. Latihan mengubah: mengapa MPP tak menjamin hilangnya arus gelap bulk atau cacat piksel?</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika CCD/CMOS dan pengukuran arus gelap.</p>
<h4>Keterkaitan</h4><p>MPP menekan arus gelap permukaan; pendinginan menekan pembangkitan termal.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.6; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §§7.3–7.4.</p>
</details>
<details>
<summary><h3>C. Pendingin Termoelektrik (TEC/Peltier) Satu-Tahap dan Dua-Tahap</h3></summary>
<p><strong>Catatan:</strong> TEC mendinginkan sensor CCD/CMOS hingga 35–45 °C di bawah ambien, bergantung beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih dan mengendalikan TEC untuk menstabilkan sensor serta mengurangi arus gelap.</p>
<h4>Poin bahasan</h4><p>Satu-tahap lebih sederhana dan efisien pada ΔT moderat. Dua-tahap berpotensi memberi ΔT lebih besar, tetapi kapasitas pendinginan dan efisiensinya biasanya lebih rendah. Sisi panas membuang panas sensor dan TEC. PID mengatur daya ke setpoint dari umpan balik sensor dan pemasangannya.</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>a</sub> = suhu ambien, T<sub>c</sub> = suhu sisi dingin/sensor, T<sub>h</sub> = suhu sisi panas (°C atau K untuk selisih). ΔT = T<sub>h</sub> − T<sub>c</sub> (K); pendinginan terhadap ambien = T<sub>a</sub> − T<sub>c</sub>. Q<sub>c</sub> = laju panas dipompa (W), I = arus (A), R = hambatan (Ω), K = konduktansi termal (W/K), α = koefisien Seebeck (V/K).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Perkirakan beban dan jalur termal; cek kurva pabrikan Q<sub>c</sub> terhadap arus dan ΔT pada kondisi operasi, bukan ΔT maksimum tanpa beban. 2) Model ideal satu-tahap: Q<sub>c</sub> ≈ αIT<sub>c</sub> − ½I²R − KΔT; panas sisi panas Q<sub>h</sub> = Q<sub>c</sub> + P<sub>in</sub>. Pastikan pembuang panas menangani Q<sub>h</sub>. 3) Atur setpoint di bawah ambien dan ukur dekat sensor. Naikkan penguatan PID bertahap; pantau overshoot/osilasi, batasi keluaran, tunggu stabil, dan cegah kondensasi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambien 20 °C, target −20 °C: pendinginan = 20 − (−20) = 40 °C, dalam sasaran 35–45 °C. Hasil bergantung pada kurva modul dan pembuangan panas; PID menjaga target, bukan menjamin kapasitas TEC. Latihan meniru: ambien 25 °C, target sensor −15 °C; hitung pendinginan terhadap ambien. Latihan mengubah: jelaskan mengapa dua-tahap tidak otomatis lebih baik daripada satu-tahap untuk kamera berbeban panas kecil.</p>
<h4>Batas Cakupan</h4><p>Mencakup pendinginan sensor CCD/CMOS, kestabilan suhu, dan arus gelap; mengecualikan optika.</p>
<h4>Keterkaitan</h4><p>Suhu stabil mendukung pengukuran arus gelap dan kalibrasi dasar sebelum fotometri digital.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.6; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §§7.3–7.4.</p>
</details>
<details>
<summary><h3>D. Pendinginan Kriogenik (Nitrogen Cair &amp; Stirling) untuk Observatorium</h3></summary>
<p><strong>Catatan:</strong> Pendinginan ke 150–170 K dapat menekan arus gelap; hasil bergantung sensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami kendali suhu untuk menjaga arus gelap rendah selama akuisisi.</p>
<h4>Poin bahasan</h4><p>Nitrogen cair menyediakan reservoir dingin; pengatur suhu menjaga titik kerja. Stirling bersiklus tertutup mengurangi pengisian kriogen, tetapi berisiko menimbulkan getaran dan riak suhu. Isolasi vakum, jalur termal, serta pencegahan kondensasi dan embun beku melindungi sensor. Suhu stabil mendukung kalibrasi pola gelap.</p>
<h4>Definisi &amp; notasi</h4><p>T: suhu sensor (K); t: lama paparan (h); i<sub>d</sub>: laju arus gelap (e−/piksel/jam); D: muatan gelap (e−/piksel). K ialah satuan suhu absolut; 150–170 K ≈ −123 hingga −103 °C, dibulatkan −120 hingga −100 °C.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pilih titik kerja dalam rentang sasaran. Setelah kesetimbangan termal, ukur suhu dekat sensor karena suhu reservoir berbeda dari suhu CCD/CMOS. 2) Hitung D = i<sub>d</sub> × t. Ukur i<sub>d</sub> pada suhu kerja dari citra gelap berdurasi diketahui, dengan paparan dan penguatan seperti pengamatan. 3) Jaga setpoint; pantau kestabilan, kebocoran panas, vakum, dan kondensasi. Ambil citra gelap pada suhu dan durasi yang sesuai untuk kalibrasi dasar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 160 K, misalkan i<sub>d</sub> = 0,8 e−/piksel/jam. Untuk paparan 600 s = 1/6 jam, D = 0,8 × 1/6 ≈ 0,13 e−/piksel. Laju di bawah 1 e−/piksel/jam tidak menjamin hasil serupa pada semua sensor. Latihan meniru: Jika i<sub>d</sub> = 0,6 e−/piksel/jam, hitung D untuk paparan 900 s. Latihan mengubah: Mengapa suhu reservoir nitrogen cair tidak otomatis menjadi suhu sensor? Sebutkan satu risiko operasional pendingin Stirling.</p>
<h4>Batas Cakupan</h4><p>Mencakup sensor, arus gelap, kendali suhu, dan kalibrasi; tidak mencakup optika atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Pendinginan mengurangi sinyal termal dan mendukung kalibrasi citra serta fotometri digital.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.6; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §§7.3–7.4.</p>
</details>
<details>
<summary><h3>E. Hot Pixels, Warm Pixels, dan Pengendalian Embun pada Jendela Sensor</h3></summary>
<p><strong>Catatan:</strong> Arus gelap menambah sinyal tanpa cahaya; embun mengurangi transmisi, diatasi kendali termal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah embun dan memetakan piksel berarus gelap tinggi melalui bingkai gelap.</p>
<h4>Poin bahasan</h4><p>Pemanas menjaga jendela sedikit di atas titik embun tanpa memanaskan sensor berlebihan. Purge argon kering mengurangi uap air. Peta menandai piksel hangat dan panas, yang memiliki sinyal gelap tinggi, untuk koreksi.</p>
<h4>Definisi &amp; notasi</h4><p>I<sub>d</sub> ialah laju arus gelap per piksel (e⁻/s); t waktu paparan (s); D = I<sub>d</sub>t muatan gelap terkumpul (e⁻). Piksel hangat atau panas menyimpang tinggi dari populasi pada suhu operasi; batas ditentukan dari data kamera, bukan nilai universal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil bingkai gelap tanpa cahaya dengan suhu, waktu paparan, penguatan, dan konfigurasi baca sama; bagi sinyal terkalibrasi tiap piksel dengan t. 2) Gunakan acuan populasi, misalnya median dan sebaran; tandai piksel yang konsisten jauh di atasnya, lalu simpan koordinat dalam peta piksel buruk. 3) Atur pemanas sedikit di atas titik embun dan pantau suhu. Purge argon kering melalui jalur rancangan kamera dengan tekanan dan aliran terkendali.</p>
<h4>Contoh &amp; latihan</h4><p>Pada paparan 300 s, piksel biasa (0,2 e⁻/s) mengumpulkan 60 e⁻, sedangkan piksel panas (5 e⁻/s) mengumpulkan 1.500 e⁻; kelebihannya 1.440 e⁻ sebelum koreksi bingkai gelap. Latihan meniru: Piksel berlaju gelap 1,5 e⁻/s. Berapa muatan setelah paparan 240 s? Latihan mengubah: Mengapa menaikkan daya pemanas tanpa memantau suhu dapat merugikan kestabilan pengukuran?</p>
<h4>Batas Cakupan</h4><p>Mencakup sensor CCD/CMOS, kendali embun, dan pemetaan; bukan optika atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Peta piksel melengkapi kalibrasi arus gelap; kendali embun menjaga mutu sinyal fotometri.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.6; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §§7.3–7.4.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Kurva Transfer Foton (Photon Transfer Curve / PTC) dan Karakterisasi Kamera</h2></summary>
<p><strong>Catatan:</strong> Bab 9 membahas kurva transfer foton (photon transfer curve / ptc) dan karakterisasi kamera.</p>
<details>
<summary><h3>A. Persamaan Dasar PTC dan Tiga Rezim Derau Detektor</h3></summary>
<p><strong>Catatan:</strong> Kemiringan derau terhadap sinyal membedakan derau baca, foton, dan FPN.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan PTC dan mengenali rezim derau dari sinyal rata-rata serta simpangan baku.</p>
<h4>Poin bahasan</h4><p>Derau baca membentuk lantai, statistik Poisson menghasilkan derau shot, dan FPN tumbuh sebanding sinyal. Flat berpasangan memisahkan komponennya.</p>
<h4>Definisi &amp; notasi</h4><p>S ialah sinyal rata-rata dalam DN setelah koreksi bias; g gain dalam e⁻/DN; σ simpangan baku derau dalam DN; σᵣ derau baca dalam e⁻; f fraksi FPN. Untuk komponen tak berkorelasi, varians total σ² ≈ (σᵣ/g)² + S/g + (fS)². Suku-sukunya mewakili derau baca, hitungan foton, dan variasi respons piksel.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan pasangan flat pada pencahayaan sama, koreksi bias, lalu hitung S dan varians beda: σ² = Var(F₁ − F₂)/2. Faktor 1/2 menghilangkan derau independen yang sama besar. 2) Ukur lantai derau pada sinyal rendah; untuk varians DN², σᵣ = gσ. Koreksi bias dan pola tetap. 3) Plot σ terhadap S pada skala log-log: kemiringan 0, 1/2, dan 1 menandai read-noise, shot-noise, dan FPN. Pada plot varians terhadap S, kemiringannya 0, 1, dan 2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk g = 2 e⁻/DN, σᵣ = 4 e⁻, f = 0,01, dan S = 1.000 DN, σ² ≈ (4/2)² + 1.000/2 + (0,01 × 1.000)² = 4 + 500 + 100 = 604 DN², sehingga σ ≈ 24,6 DN. Shot-noise dominan, dengan kontribusi FPN nyata. Latihan meniru: Dengan g = 1,5 e⁻/DN, σᵣ = 3 e⁻, f = 0,02, dan S = 500 DN, hitung σ. Latihan mengubah: Jika kemiringan plot σ terhadap S berubah dari 1/2 menjadi 1 pada sinyal tinggi, komponen apa yang mulai dominan?</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika derau CCD/CMOS dan kalibrasi dasar, bukan optika teleskop, rig astrofotografi, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>PTC mendasari pengukuran gain dan derau detektor sebelum fotometri digital.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.8.</p>
</details>
<details>
<summary><h3>B. Penentuan Gain Sistem g dari Sepasang Frame Datar (Metode Janesick)</h3></summary>
<p><strong>Catatan:</strong> Selisih frame mengurangi pola tetap; ragamnya terutama mengukur derau acak foton dan baca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan gain kamera g (elektron/ADU) dari dua frame datar seragam dengan sinyal serupa.</p>
<h4>Poin bahasan</h4><p>Pengambilan/pengurangan frame, ragam selisih, satuan, dan validitas.</p>
<h4>Definisi &amp; notasi</h4><p>S_1, S_2: rerata sinyal frame (ADU) pascakoreksi bias sama; σ_diff²: ragam selisih (ADU²); g: gain (elektron/ADU). ADU ialah keluaran digital kamera. Ukur ragam di wilayah valid sama, tanpa piksel cacat atau sumber tak seragam. Asumsi: derau foton Poisson dan derau acak bebas.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil dua frame datar berurutan dengan pencahayaan dan pengaturan tetap. Hindari saturasi; koreksi bias konsisten. Jangan ubah penguatan, waktu baca, atau suhu. 2) Hitung D = F_1 − F_2 dan σ_diff² pada wilayah analisis. Pola tetap terhapus, derau acak kedua frame tetap berkontribusi. 3) Hitung g = (S_1 + S_2) / σ_diff²; untuk rerata sama, g = 2S / σ_diff². Pastikan hasil positif dan konsisten antarwilayah; ketidakseragaman, perubahan pola, atau korelasi derau dapat membiasinya.</p>
<h4>Contoh &amp; latihan</h4><p>Jika S_1 = 12.000 ADU, S_2 = 12.000 ADU, σ_diff² = 8.000 ADU², maka g = (12.000 + 12.000) / 8.000 = 3 elektron/ADU. Cek: ragam derau foton selisih = 2S/g = 24.000/3 = 8.000 ADU². Latihan meniru: Untuk S_1 = 9.000 ADU, S_2 = 9.200 ADU, dan σ_diff² = 6.067 ADU², hitung g dalam elektron/ADU. Latihan mengubah: Mengapa ragam satu frame, bukan ragam selisih dua frame, dapat memasukkan pola tetap ke estimasi gain?</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika detektor CCD/CMOS, kalibrasi dasar, dan fotometri digital; tidak mencakup optika teleskop, rig astrofotografi, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Gain menghubungkan sinyal digital dengan jumlah elektron dan mendasari interpretasi derau serta kurva transfer foton.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em>, 2001, Bab 2, §2.2; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2, 2006, Bab 3, §3.8.</p>
</details>
<details>
<summary><h3>C. Mengukur Read Noise, Full Well, dan Dynamic Range dari Grafik PTC</h3></summary>
<p><strong>Catatan:</strong> PTC menunjukkan batas kinerja sensor melalui titik potong, kemiringan, dan penurunan kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir read noise, full well, dynamic range, linearitas, dan saturasi.</p>
<h4>Poin bahasan</h4><p>Titik potong sinyal rendah menaksir noise baca; kemiringan shot-noise menentukan gain; kurva jatuh menandai saturasi dan taksiran full well. Dynamic range membandingkan sinyal maksimum dengan noise minimum.</p>
<h4>Definisi &amp; notasi</h4><p>μ: sinyal rata-rata (ADU atau e⁻); V: varians antarpiksel (ADU² atau e⁻²); g: gain (e⁻/ADU); σᵣ: read noise (e⁻ RMS); QFW: kapasitas full well (e⁻); DR: rasio sinyal maksimum terhadap noise baca. Pada grafik log-log, shot-noise ideal berslope satu bila sumbu memakai μ dan V.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan pasangan flat terkoreksi bias pada beberapa paparan. Hitung μ dan varians selisih citra dibagi dua untuk memperoleh noise acak tanpa pola tetap. 2) Di wilayah linear, V dalam ADU² dan μ dalam ADU memberi m=ΔV/Δμ=1/g. Ekstrapolasi ke sinyal nol: V₀ memberi σᵣ= g√V₀ e⁻; jika PTC dalam e⁻, σᵣ=√V₀. 3) Awal penyimpangan dan penurunan menaksir QFW dari sinyal maksimum sebelum jatuh (e⁻). Hitung DR=QFW/σᵣ; laporkan log₂(DR) stop atau 20 log₁₀(DR) dB, metode, dan kondisi sensor.</p>
<h4>Contoh &amp; latihan</h4><p>Misal m=2 ADU dan V₀=4 ADU²: g=0,5 e⁻/ADU, σᵣ=0,5×√4=1 e⁻ RMS. Jika kurva jatuh pada μ=60.000 ADU, QFW≈30.000 e⁻; DR≈30.000:1 atau 14,9 stop. Taksiran bergantung pada kriteria saturasi. Latihan meniru: Jika m=4 ADU, V₀=9 ADU², dan μ jatuh pada 20.000 ADU, hitung g, σᵣ, QFW, dan DR. Latihan mengubah: Jelaskan mengapa titik jatuh PTC belum tentu sama dengan batas digital maksimum ADC.</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika CCD/CMOS, kalibrasi, dan fotometri digital; tidak membahas optika, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi kalibrasi bias dan flat untuk menilai batas sinyal fotometri digital.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.8.</p>
</details>
<details>
<summary><h3>D. Karakterisasi Dark Current terhadap Suhu di Laboratorium</h3></summary>
<p><strong>Catatan:</strong> Dark current ialah muatan termal tanpa cahaya, meningkat bersama suhu detektor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur laju dark current pada beberapa suhu dan membandingkannya dengan spesifikasi kamera.</p>
<h4>Poin bahasan</h4><p>Ketergantungan laju pada suhu; citra gelap dengan durasi berbeda; pemisahan sinyal gelap, bias, dan pola tetap; ketidakpastian serta syarat pembandingan spesifikasi.</p>
<h4>Definisi &amp; notasi</h4><p>I<sub>d</sub>: laju dark current (e−/piksel/s); T: suhu sensor (°C atau K); t: waktu integrasi (s); g: gain konversi (e−/ADU); D: sinyal gelap terkoreksi bias (ADU). Rata-rata piksel menunjukkan laju tipikal, sebarannya ketidakseragaman.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Stabilkan sensor pada T, tutup jalur cahaya, ambil citra gelap pada beberapa durasi, lalu catat suhu aktual, gain, dan waktu. 2) Kurangi bias dari eksposur nol atau sangat singkat. Ukur rata-rata sinyal pada wilayah piksel sama, lalu konversi ke elektron dengan g. 3) Fit D<sub>e</sub>(t)=a+I<sub>d</sub>t; kemiringan I<sub>d</sub> ialah e−/piksel/s. Ulangi pada beberapa T, laporkan sebaran atau galat fit, dan bandingkan spesifikasi pada suhu, gain, serta definisi pabrikan yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Pada suhu tetap, citra gelap 100 s dan 400 s berbeda 60 ADU/piksel setelah koreksi bias. Dengan g=2 e−/ADU, I<sub>d</sub>=2×60/(400−100)=0,40 e−/piksel/s. Satuan: elektron per piksel per sekon. Latihan meniru: Selisih sinyal 45 ADU pada 50 s dan 200 s, dengan g=1,5 e−/ADU; hitung I<sub>d</sub>. Latihan mengubah: Mengapa suhu sensor harus stabil dan citra terlindung dari cahaya saat mengukur dark current?</p>
<h4>Batas Cakupan</h4><p>Terbatas pada fisika CCD/CMOS dan kalibrasi dasar, tanpa optika atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi kurva transfer foton, mengkarakterisasi derau termal, menilai dampaknya pada fotometri.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.8.</p>
</details>
<details>
<summary><h3>E. Pengujian Linearitas Respons Sensor dan Rasio Penyimpangan Maksimum</h3></summary>
<p><strong>Catatan:</strong> Bandingkan respons dengan garis terbaik pada rentang 5%–95% FWC, hindari ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Ukur deviasi maksimum respons CCD/CMOS dari model linear dalam rentang kerja.</p>
<h4>Poin bahasan</h4><p>Ukur bertingkat dengan pencahayaan stabil dan waktu integrasi berbeda; koreksi bias/gelap, konversi DN ke elektron bila gain diketahui, lalu fit kuadrat terkecil pada 5%–95% FWC. Laporkan deviasi maksimum, rentang, satuan, dan kondisi ukur.</p>
<h4>Definisi &amp; notasi</h4><p>FWC ialah kapasitas sumur penuh (e⁻); xᵢ muatan rata-rata per piksel (e⁻), yᵢ respons terkoreksi (DN atau e⁻). Garis terbaik ŷᵢ=a+bxᵢ (intersep a, kemiringan b). Deviasi dᵢ=100|yᵢ−ŷᵢ|/|ŷᵢ| (%); Dmaks ialah dᵢ terbesar saat 0,05 FWC ≤ xᵢ ≤ 0,95 FWC.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil citra gelap dan datar pada sinyal meningkat, beberapa bingkai per tingkat; hindari jenuh dan koreksi bias/gelap konsisten. 2) Estimasi xᵢ dan yᵢ dari daerah piksel sama; gunakan gain untuk konversi DN ke elektron dan tentukan FWC dari spesifikasi atau pengukuran terdokumentasi. 3) Pilih titik 5%–95% FWC, fit ŷᵢ=a+bxᵢ dengan kuadrat terkecil, hitung dᵢ, lalu laporkan Dmaks=max(dᵢ) dan rentang fit; jangan ekstrapolasi.</p>
<h4>Contoh &amp; latihan</h4><p>Jika FWC=20.000 e⁻, rentang uji 1.000–19.000 e⁻. Untuk ŷ=2x DN dan x=10.000 e⁻, respons 20.020 DN memberi deviasi 100×20/20.000=0,10%. Jika titik lain lebih kecil, Dmaks=0,10%. Latihan meniru: Pada ŷ=1,8x DN dan x=8.000 e⁻, respons 14.500 DN; hitung deviasinya. Latihan mengubah: Jelaskan pengaruh rentang fit pada Dmaks dan alasan titik di luar 5%–95% FWC tidak dipakai.</p>
<h4>Batas Cakupan</h4><p>Mencakup respons dan kalibrasi dasar CCD/CMOS; mengecualikan optika, spektroskopi, stacking, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi kurva transfer foton, membatasi linearitas konversi sinyal menjadi fluks fotometri.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em>, SPIE Press, 2001, Bab 2, §2.2; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2, Cambridge University Press, 2006, Bab 3, §3.8.</p>
</details>
<details>
<summary><h3>F. Pengukuran Photo-Response Non-Uniformity (PRNU) dan Bias Structure</h3></summary>
<p><strong>Catatan:</strong> PRNU mengukur variasi respons piksel, bukan derau tembakan acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengestimasi PRNU dari flat terkoreksi dan membedakannya dari pola bias tetap.</p>
<h4>Poin bahasan</h4><p>Pasangan flat seragam, koreksi bias, estimasi PRNU setelah koreksi derau acak, dan identifikasi bias structure dari bingkai gelap.</p>
<h4>Definisi &amp; notasi</h4><p>F<sub>i</sub>: sinyal piksel ke-i (e⁻); S: rerata sinyal flat per piksel (e⁻); σ<sub>r</sub>: derau baca RMS (e⁻); v: varians spasial relatif; PRNU: RMS variasi respons relatif (%). Bias structure: pola tetap tanpa cahaya (e⁻ atau DN).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil dua flat F<sub>1</sub>, F<sub>2</sub> dengan pencahayaan dan penguatan sama. Kurangi master bias, koreksi dasar, samakan rerata, dan gunakan wilayah serta piksel sehat yang sama. 2) Hitung M<sub>i</sub>=(F<sub>1,i</sub>+F<sub>2,i</sub>)/2 dan v<sub>ukur</sub>=Var(M<sub>i</sub>)/S². Untuk dua paparan independen, v<sub>acak</sub>=(S+σ<sub>r</sub>²)/(2S²); data dalam elektron dan derau baca independen. 3) Estimasi PRNU=100√max(0,v<sub>ukur</sub>−v<sub>acak</sub>)%. Rerata bingkai bias gelap; pola menetap menunjukkan struktur bias, bukan variasi sensitivitas flat.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan S=20.000 e⁻, σ<sub>r</sub>=3 e⁻, dan simpangan spasial 1,20%, v<sub>ukur</sub>=0,000144. Koreksi: v<sub>acak</sub>=(20.000+9)/(2×20.000²)=0,00002501; PRNU=100√(0,00011899)=1,09% (pembulatan). Latihan meniru: S=10.000 e⁻, σ<sub>r</sub>=4 e⁻, simpangan spasial rerata dua flat 0,90%. Hitung PRNU. Latihan mengubah: Mengapa pola peta bias gelap tidak boleh langsung dianggap PRNU?</p>
<h4>Batas Cakupan</h4><p>Fisika dan kalibrasi dasar CCD/CMOS; tanpa optika, spektroskopi, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi kurva transfer foton melalui karakterisasi respons piksel dan derau baca.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 2, §2.2; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 3, §3.8.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Kalibrasi Dasar Detektor: Bias, Dark, dan Flat-Field</h2></summary>
<p><strong>Catatan:</strong> Bab 10 membahas kalibrasi dasar detektor: bias, dark, dan flat-field.</p>
<details>
<summary><h3>A. Frame Bias, Overscan Strip, dan Struktur Offset Elektronik</h3></summary>
<p><strong>Catatan:</strong> Bias mengukur offset elektronik pada eksposur minimum; gunakan mode baca tepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur pedestal dan pola offset baris/kolom sebelum kalibrasi lanjutan secara sistematis.</p>
<h4>Poin bahasan</h4><p>Bias memakai eksposur minimum dan jalur baca sains; overscan ialah piksel tanpa citra untuk menaksir offset. Median baris/kolom mengungkap pola tersembunyi dari nilai global. Samakan gain, suhu, kecepatan baca, dan mode sensor dengan akuisisi.</p>
<h4>Definisi &amp; notasi</h4><p>B(x,y) ialah bias piksel kolom x, baris y, dalam ADU (analog-to-digital unit); O(y) estimasi offset overscan baris y, dalam ADU; g gain dalam elektron/ADU. Pedestal ialah offset elektronik aditif yang bergantung posisi. Bias bukan dark dan idealnya bebas muatan termal bergantung durasi paparan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil beberapa frame bias pada eksposur minimum dengan suhu, gain, binning, dan mode baca sama. Tolak piksel cacat; gabungkan tiap piksel dengan median menjadi master bias B(x,y). 2) Hitung median overscan tiap baris O(y); periksa median kolom bila perlu, hindari tepi dan piksel anomali. 3) Koreksi D(x,y) dengan D₁(x,y)=D(x,y)−O(y), lalu kurangi master bias: D₂(x,y)=D₁(x,y)−B(x,y). Samakan definisi B agar offset overscan tidak dikurangi dua kali.</p>
<h4>Contoh &amp; latihan</h4><p>Median overscan 1002 ADU dan piksel citra 1018 ADU menghasilkan 1018−1002=16 ADU. Dengan bias residual 3 ADU, hasilnya 16−3=13 ADU; ini pengurangan offset, bukan konversi elektron. Latihan meniru: piksel 1240 ADU, median overscan 1015 ADU, bias residual 7 ADU. Hitung nilai terkoreksi. Latihan mengubah: mengapa satu median global dapat meninggalkan garis baris jika offset berubah sepanjang citra?</p>
<h4>Batas Cakupan</h4><p>Mencakup koreksi bias CCD/CMOS, bukan optika, spektroskopi, stacking, atau pemrosesan lanjutan.</p>
<h4>Keterkaitan</h4><p>Master bias memisahkan offset elektronik dari sinyal gelap serta variasi respons piksel.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §4.1–4.2; Richard Berry dan James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 6–7.</p>
</details>
<details>
<summary><h3>B. Frame Dark dan Penskalaan Waktu (Dark Scaling) pada CCD vs CMOS</h3></summary>
<p><strong>Catatan:</strong> Skalakan dark hanya saat linear; amp glow CMOS dapat menyimpang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami penskalaan dark dan keterbatasan amp glow pada CCD serta CMOS.</p>
<h4>Poin bahasan</h4><p>Arus gelap termal CCD sebanding dengan waktu pada suhu stabil; pisahkan bias sebelum skala. Amp glow CMOS dari rangkaian baca dapat berubah durasi dan pola. Kecocokan suhu, gain, mode baca, dan residual menentukan koreksi.</p>
<h4>Definisi &amp; notasi</h4><p>D(t) ialah dark terukur pada paparan t (ADU/piksel), B bias (ADU/piksel), d laju dark (ADU/piksel/s), dan T suhu sensor (°C). Model: D(t)=B+dt. Pada CCD, d tetap hanya pada kondisi akuisisi sama. Amp glow ialah sinyal berpola dari elektronik baca CMOS, belum tentu sebanding dengan t.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil master bias dan dark dengan suhu, gain, serta mode baca sesuai; gabungkan beberapa frame untuk mengurangi noise acak. 2) Hitung dark bersih C(t)=D(t)−B. Jika linear dan polanya tetap, skalakan C(s)≈C(t)×(s/t), lalu tambahkan bias bila perlu. 3) Kurangi dark cocok dari frame sains dan periksa residual. Jika glow tak mengikuti skala seragam, gunakan master dark berdurasi cocok.</p>
<h4>Contoh &amp; latihan</h4><p>CCD stabil memiliki laju dark 0,04 e⁻/piksel/s dan bias 100 ADU (anggap konversi 1 e⁻/ADU). Pada 300 s, D=100+0,04×300=112 ADU; komponen gelap 12 ADU. Pada 600 s, model memprediksi 100+24=124 ADU. Mengalikan seluruh nilai 112 dengan dua keliru karena bias ikut diskalakan. Latihan meniru: Jika B=80 ADU, d=0,03 ADU/s, dan t=200 s, hitung dark bersih serta prediksi untuk 500 s. Latihan mengubah: Jelaskan mengapa glow dekat penguat baca yang tumbuh tidak linear meninggalkan residual saat diskalakan dengan satu faktor.</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika sensor serta kalibrasi bias-dark dasar, tanpa pemrosesan lanjutan.</p>
<h4>Keterkaitan</h4><p>Dark melengkapi bias dan flat-field untuk kalibrasi fotometri digital, bukan uji linearitas.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §4.1–4.2; Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 6–7.</p>
</details>
<details>
<summary><h3>C. Frame Flat-Field untuk Koreksi PRNU dan Vinyet Optik</h3></summary>
<p><strong>Catatan:</strong> Flat-field memetakan respons spasial; koreksi memerlukan sumber seragam dan detektor linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyamakan respons relatif dengan membagi sinyal sains menggunakan flat ternormalisasi.</p>
<h4>Poin bahasan</h4><p>PRNU ialah perbedaan sensitivitas piksel; vinyet mengubah iluminasi menurut posisi. Flat harus linear dan tak jenuh; gabungkan beberapa untuk menekan derau.</p>
<h4>Definisi &amp; notasi</h4><p>F<sub>i</sub> ialah sinyal flat piksel i (e⁻), setelah bias dan dark dikurangi; m median flat terkoreksi di wilayah valid; f<sub>i</sub> = F<sub>i</sub>/m faktor respons tanpa satuan; S<sub>i</sub> sinyal sains terkoreksi bias dan dark (e⁻). FWC dalam e⁻ per piksel.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Rekam flat dari sumber stabil dan seragam pada 40–60% FWC; hindari jenuh, lalu koreksi bias/dark. 2) Gabungkan flat terkoreksi dengan median atau rerata penolak pencilan; hitung m, lalu f<sub>i</sub> = F<sub>i</sub>/m. 3) Hitung C<sub>i</sub> = S<sub>i</sub>/f<sub>i</sub>. Masker piksel buruk atau f<sub>i</sub> menyimpang; jangan membagi dengan flat nol/tidak valid.</p>
<h4>Contoh &amp; latihan</h4><p>Detektor ber-FWC 20.000 e⁻/piksel: flat 10.000 e⁻ = 50% FWC. Jika median flat 10.000 e⁻ dan satu piksel 8.000 e⁻, f<sub>i</sub> = 0,8. Sinyal sains terkoreksi bias-dark 1.200 e⁻ menjadi 1.200/0,8 = 1.500 e⁻. Ini koreksi respons relatif, bukan penambahan foton terukur. Latihan meniru: Median flat 12.000 e⁻; piksel mencatat 9.600 e⁻ dan sinyal sains 720 e⁻. Hitung f<sub>i</sub> dan C<sub>i</sub>. Latihan mengubah: Mengapa flat jenuh atau di luar rentang linear menghasilkan koreksi keliru?</p>
<h4>Batas Cakupan</h4><p>Mencakup kalibrasi CCD/CMOS dan fotometri digital; mengecualikan optika, rig, spektroskopi, stacking.</p>
<h4>Keterkaitan</h4><p>Melengkapi koreksi bias-dark sebelum fotometri; tidak menggantikan pemeriksaan linearitas dan kualitas data.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §§4.1–4.2; Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 6–7.</p>
</details>
<details>
<summary><h3>D. Persamaan Kalibrasi Piksel Tunggal dan Propagasi Derau Kalibrasi</h3></summary>
<p><strong>Catatan:</strong> Kalibrasi mengoreksi offset, arus gelap, respons piksel; derau master frame memengaruhi hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung piksel terkoreksi dan derau total melalui propagasi ketidakpastian independen.</p>
<h4>Poin bahasan</h4><p>Urutan bias, dark, dan flat; normalisasi flat; derau master frame; asumsi independensi dan batas pendekatan galat.</p>
<h4>Definisi &amp; notasi</h4><p>I_raw adalah piksel mentah (ADU); B dan D adalah master bias dan dark yang diskalakan menurut waktu paparan (ADU); F_norm adalah respons relatif tanpa satuan; I_cal adalah hasil kalibrasi (ADU). σ_x adalah ketidakpastian baku x. Untuk N frame independen berderau sama, varians master = varians satu frame / N.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung S = I_raw − B − D. Sesuaikan dark dengan waktu paparan dan kondisi sensor. 2) Normalisasi flat, lalu hitung I_cal = S / F_norm. Hindari F_norm nol atau sangat kecil. 3) Untuk galat independen, σ²_cal = (σ²_raw + σ²_B + σ²_D) / F_norm² + S²σ²_F / F_norm⁴. σ_F adalah ketidakpastian master flat ternormalisasi; kovariansi diabaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk I_raw = 1200 ADU, B = 100 ADU, D = 20 ADU, dan F_norm = 1,08, diperoleh S = 1080 ADU dan I_cal = 1080/1,08 = 1000 ADU. Dengan σ_raw = 10 ADU, σ_B = 2 ADU, σ_D = 3 ADU, serta σ_F = 0,01, varians hasil = 113/1,08² + 1080²(0,01²)/1,08⁴ ≈ 182,6 ADU², sehingga σ_cal ≈ 13,5 ADU. Latihan meniru: Hitung I_cal untuk I_raw = 950 ADU, B = 80 ADU, D = 10 ADU, dan F_norm = 0,95. Latihan mengubah: Jelaskan pengaruh jumlah frame independen pada kontribusi derau bias terhadap varians hasil.</p>
<h4>Batas Cakupan</h4><p>Kalibrasi dasar CCD/CMOS dan fotometri digital; mengecualikan optika, spektroskopi, stacking, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan master bias, dark, flat sebelumnya; mendasari penilaian ketidakpastian fotometri digital.</p>
<p><strong>Sumber:</strong> Steve B. Howell (2006), <em>Handbook of CCD Astronomy</em>, edisi ke-2, Bab 4, §4.1–4.2; Richard Berry &amp; James Burnell (2005), <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2, Bab 6–7.</p>
</details>
<details>
<summary><h3>E. Flat-Field Langit Senja (Twilight), Kubah (Dome), dan Superflat</h3></summary>
<p><strong>Catatan:</strong> Pemilihan metode flat-field menentukan akurasi koreksi gradien spasial dan kesesuaian spektrum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan flat senja, kubah, dan superflat berdasarkan gradien langit, spektrum sumber, dan penyamaran objek.</p>
<h4>Poin bahasan</h4><p>• Senja: kecerahan berubah cepat dan bergradien terhadap azimut; • Kubah: terukur terjadwal, tetapi spektrum lampu dapat berbeda dari langit malam; • Superflat: gabungan banyak citra sains berdither setelah objek bintang/galaksi dimasker.</p>
<h4>Definisi &amp; notasi</h4><p>G: gradien iluminasi relatif melintasi medan (%/medan atau %/piksel); Δλ: ketidakcocokan distribusi spektrum lampu kubah terhadap langit malam; N<sub>obj</sub>: jumlah citra sains pembentuk superflat.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Flat senja: pantau laju kecerahan langit, ukur gradien G, dan lakukan rotasi atau dither antarframe untuk meratakan kemiringan. 2) Flat kubah: periksa kesesuaian spektrum lampu terhadap pita filter serta pantulan layar. 3) Superflat: masker objek astronomi, skalakan tiap frame ke median latar yang sama, lalu gabungkan dengan median penolak pencilan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika flat senja memiliki gradien linear 2% dari tepi barat ke timur melintasi 2.000 piksel (0,001%/piksel), penggabungan dua set yang diputar 180° menekan residu gradien hingga di bawah 0,1%. Latihan meniru: Hitung laju gradien per piksel bila variasi tepi-ke-tepi 1,5% pada lebar sensor 3.000 piksel. Latihan mengubah: Mengapa lampu kubah berfilamen pijar bermasalah saat mengkalibrasi filter pita sempit atau biru?</p>
<h4>Batas Cakupan</h4><p>Mencakup sumber dan kalibrasi flat sensor; mengecualikan optika, spektroskopi, stacking, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi prosedur normalisasi flat pada subbab C sebelum fotometri.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §§4.1–4.2; Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 6–7.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Kecepatan Baca, Frame Rate, ROI, dan Mode Berkecepatan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membahas kecepatan baca, frame rate, roi, dan mode berkecepatan tinggi.</p>
<details>
<summary><h3>A. Trade-Off Frekuensi Pixel Clock terhadap Derau Baca (Read Noise)</h3></summary>
<p><strong>Catatan:</strong> Derau baca bergantung sensor; clock cepat dapat meningkatkannya, jadi ukur perubahannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kompromi waktu baca dan derau saat frekuensi mencapai megahertz.</p>
<h4>Poin bahasan</h4><p>Laju rendah memberi penguat dan konverter waktu menetapkan tegangan piksel. Laju tinggi memperlebar pita frekuensi, dapat menaikkan derau elektronik, tetapi mengurangi waktu integrasi per sampel. Kapasitansi keluaran, desain penguat, sampling, dan suhu turut berpengaruh; hubungan laju-derau tak selalu linier. Pilih clock sesuai waktu baca, derau, dan kebutuhan pengamatan.</p>
<h4>Definisi &amp; notasi</h4><p>f<sub>pix</sub>: frekuensi pixel clock (Hz); t<sub>pix</sub>: waktu per piksel, ≈ 1/f<sub>pix</sub>; RN: derau baca RMS (elektron per piksel, e<sup>−</sup>); N: jumlah piksel. Pembacaan serial ideal: t<sub>baca</sub> ≈ N/f<sub>pix</sub>, tanpa overhead.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur RN pada beberapa f<sub>pix</sub> dari citra bias berulang dengan gain, suhu, dan mode sama. Kurangi pola tetap; estimasi simpangan baku selisih dua bias dibagi √2. 2) Perkirakan t<sub>baca</sub> ≈ N/f<sub>pix</sub>; tambahkan overhead dari spesifikasi atau pengukuran kamera. 3) Untuk sinyal S elektron dan derau foton Poisson, SNR per piksel ≈ S/√(S + RN² + σ<sub>lain</sub>²). Bandingkan mode dengan parameter lain setara.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh ilustratif, 1024 × 1024 piksel tanpa overhead: 50 kHz memberi waktu baca ≈ 1.048.576/50.000 = 20,97 s; 1 MHz ≈ 1,05 s. Jika RN terukur masing-masing 3 dan 8 e<sup>−</sup>, untuk sinyal 100 e<sup>−</sup>, SNR ideal berubah dari 100/√109 = 9,58 menjadi 100/√164 = 7,81. RN ini contoh hasil karakterisasi, bukan hukum umum. Latihan meniru: hitung waktu baca ideal 2048 × 2048 piksel pada 400 kHz. Latihan mengubah: jelaskan kapan mode MHz dipilih meski RN meningkat, dengan mempertimbangkan waktu dan sinyal.</p>
<h4>Batas Cakupan</h4><p>Membahas pembacaan CCD/CMOS dan kalibrasi bias; mengecualikan optika, spektroskopi, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Dasar memilih laju baca sebelum membahas frame rate, ROI, dan mode cepat.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §7.4–7.5, dan Bab 8; C. R. Kitchin, <em>Astrophysical Techniques</em>, edisi ke-7 (2020), Bab 1, §1.1.14–1.1.15.</p>
</details>
<details>
<summary><h3>B. Region of Interest (ROI / Subarray) dan Peningkatan Frame Rate</h3></summary>
<p><strong>Catatan:</strong> ROI mengurangi piksel baca, tetapi belum tentu paparan, jeda, atau overhead.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih subarray CCD/CMOS, memahami batas baca untuk frame rate tinggi.</p>
<h4>Poin bahasan</h4><p>ROI menetapkan baris dan kolom yang dibaca. Lebih sedikit piksel dapat mempercepat baca dan transfer, bergantung pada paparan, clock piksel, overhead, serta arsitektur sensor. Untuk fotometri, cakup sumber dan latar.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>x</sub>, N<sub>y</sub>: lebar, tinggi ROI (piksel); N<sub>ROI</sub> = N<sub>x</sub>N<sub>y</sub>: jumlah piksel; R<sub>pix</sub>: laju baca (piksel s<sup>−1</sup>); t<sub>exp</sub>, t<sub>read</sub>, t<sub>ovh</sub>: waktu paparan, baca, overhead (s); f: frame rate (frame s<sup>−1</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan baris dan kolom ROI; pastikan piksel di luarnya dilewati. Pada sebagian CCD, pembuangan baris atau transfer vertikal tetap memakan waktu. 2) Perkirakan t<sub>read</sub> ≈ N<sub>ROI</sub>/R<sub>pix</sub> + t<sub>baris</sub>, dengan t<sub>baris</sub> sebagai overhead transfer/clock baris; rujuk spesifikasi kamera. 3) Untuk akuisisi berurutan, f ≈ 1/(t<sub>exp</sub> + t<sub>read</sub> + t<sub>ovh</sub>). Jika paparan dan baca tumpang tindih, batas siklus mendekati waktu terlama, sesuai mode kamera.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 1,00 × 10<sup>6</sup> piksel s<sup>−1</sup>, tanpa overhead dan dengan paparan sangat singkat, ROI 256 × 256 (65.536 piksel) memberi t<sub>read</sub> ≈ 0,0655 s dan f ≈ 15,3 frame s<sup>−1</sup>. ROI 64 × 64 (4.096 piksel) memberi t<sub>read</sub> ≈ 0,00410 s dan batas ideal ≈ 244 frame s<sup>−1</sup>; kamera nyata bisa lebih lambat akibat batas clock, transfer, atau overhead. Latihan meniru: R<sub>pix</sub> = 2,00 × 10<sup>6</sup> piksel s<sup>−1</sup>, ROI 128 × 128. Hitung t<sub>read</sub> ideal dan frame rate untuk t<sub>exp</sub> = 0,010 s tanpa overhead. Latihan mengubah: Jika ROI dipersempit, bagaimana memastikan sumber dan latar fotometri tetap tercakup?</p>
<h4>Batas Cakupan</h4><p>Mencakup baca CCD/CMOS dan fotometri dasar; mengecualikan optika, spektroskopi, stacking, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>ROI mengaitkan waktu baca, frame rate, area ukur, dan kalibrasi detektor.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §7.4–7.5, dan Bab 8; C. R. Kitchin, <em>Astrophysical Techniques</em>, edisi ke-7 (2020), Bab 1, §1.1.14–1.1.15.</p>
</details>
<details>
<summary><h3>C. Antarmuka Transfer Data (USB3, CameraLink, CoaXPress) dan Buffer DDR</h3></summary>
<p><strong>Catatan:</strong> Sesuaikan antarmuka dan buffer dengan laju sensor aktual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai laju data, transfer, dan buffer DDR agar frame tidak hilang.</p>
<h4>Poin bahasan</h4><p>Payload bergantung pada piksel, kedalaman bit, dan frame rate. Laju efektif USB3, CameraLink, dan CoaXPress bergantung implementasi. Buffer DDR menampung data saat keluaran lambat; ROI dan format penyimpanan mengubah beban.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>x</sub>, N<sub>y</sub> = ukuran citra (piksel); b = bit/piksel; f = frame/detik; R = laju mentah (bit/s); B = kapasitas buffer (byte); R<sub>ef</sub> = laju transfer efektif. MB/s = 10<sup>6</sup> byte/s; MiB = 2<sup>20</sup> byte.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Piksel/frame: P = N<sub>x</sub> × N<sub>y</sub>; payload: D = P × b bit/frame. 2) Laju masuk: R = D × f; byte/s, R<sub>B</sub> = R/8. Bandingkan dengan R<sub>ef</sub> dan perhitungkan overhead serta metadata. 3) Aliran berkelanjutan: R<sub>ef</sub> &gt; R<sub>B</sub>. Jika keluaran berhenti t detik, buffer minimum ideal B = R<sub>B</sub> × t; sisakan margin.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor 2048 × 2048 piksel, 12 bit/piksel, 30 fps: D = 50.331.648 bit/frame; R = 1.509.949.440 bit/s = 188,74 MB/s (tanpa overhead). Buffer 512 MiB menampung sekitar 2,84 s saat keluaran berhenti. Hindari drop dengan jalur yang mengimbangi laju rata-rata dan buffer untuk jeda singkat. Penyimpanan 16 bit/piksel menaikkan laju menjadi sekitar 251,66 MB/s. Latihan meniru: Hitung laju mentah kamera 1920 × 1080, 10 bit/piksel, 25 fps dalam MB/s. Latihan mengubah: Jelaskan dampak ROI setengah lebar dan setengah tinggi pada laju data jika fps tetap.</p>
<h4>Batas Cakupan</h4><p>Mencakup pembacaan sensor, transfer, buffer, kalibrasi, dan fotometri; mengecualikan optika, spektroskopi, stacking, serta pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Menghubungkan piksel dan frame rate dengan keutuhan citra, kalibrasi, dan fotometri.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §7.4–7.5, dan Bab 8; C. R. Kitchin, <em>Astrophysical Techniques</em>, edisi ke-7 (2020), Bab 1, §1.1.14–1.1.15.</p>
</details>
<details>
<summary><h3>D. Electron-Multiplying CCD (EMCCD) dan Faktor Derau Berlebih (Excess Noise)</h3></summary>
<p><strong>Catatan:</strong> EMCCD menguatkan elektron sebelum pembacaan. Derau baca efektif bisa kurang dari 1 e−, tetapi gain acak menambah derau foton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan manfaat dan batas penguatan internal terhadap SNR.</p>
<h4>Poin bahasan</h4><p>Tumbukan terkontrol menggandakan elektron saat pemindahan. Gain besar menekan derau baca masukan, tetapi penguatan acak memberi faktor derau berlebih F² yang mendekati 2. EMCCD cocok untuk sinyal lemah dan pembacaan cepat, namun tidak menggantikan pendinginan atau kalibrasi.</p>
<h4>Definisi &amp; notasi</h4><p>N: elektron foto masukan (e−); M: gain perkalian (tanpa satuan); σ_R: simpangan baku derau baca amplifier (e−); σ_R,ef = σ_R/M: derau baca efektif masukan; F: faktor derau berlebih, F² ≈ 2 pada gain tinggi; SNR: rasio sinyal terhadap simpangan baku derau.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan N, σ_R, dan M dalam satuan elektron untuk muatan. 2) Hitung σ_R,ef = σ_R/M; bandingkan dengan derau foton dan latar. 3) Untuk sinyal Poisson tanpa latar berarti, gunakan SNR ≈ N/√(F²N + σ_R,ef²). Pada gain tinggi F² ≈ 2, sehingga derau perkalian membatasi SNR.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 100 e−, σ_R = 20 e−, M = 100, diperoleh σ_R,ef = 0,2 e− dan F² ≈ 2. SNR ≈ 100/√(200 + 0,04) ≈ 7,07. Batas Poisson ideal tanpa derau perkalian ialah 100/√100 = 10. Gain mengatasi derau baca, bukan penalti penguatan acak. Latihan meniru: N = 400 e−, σ_R = 30 e−, M = 150. Hitung σ_R,ef dan SNR dengan F² = 2. Latihan mengubah: Mengapa kenaikan M tidak terus meningkatkan SNR saat derau baca efektif jauh di bawah derau perkalian?</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika pembacaan CCD dan derau, bukan optika teleskop, rig astrofotografi, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi bahasan frame rate dan mode baca cepat dengan kompromi kecepatan, derau baca, dan derau penguatan.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7 §§7.4–7.5 dan Bab 8; C. R. Kitchin, <em>Astrophysical Techniques</em>, edisi ke-7 (2020), Bab 1 §§1.1.14–1.1.15.</p>
</details>
<details>
<summary><h3>E. sCMOS Berkecepatan Tinggi untuk Okultasi Bintang dan Lucky Imaging</h3></summary>
<p><strong>Catatan:</strong> sCMOS merekam perubahan terang singkat dengan derau baca rendah tanpa penggandaan muatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih laju bingkai, ROI, dan derau untuk fotometri waktu serta lucky imaging.</p>
<h4>Poin bahasan</h4><p>Okultasi perlu cap waktu dan integrasi singkat. sCMOS mencapai puluhan bingkai/detik dengan derau baca 1–1,5 e⁻. Pembacaan langsung menghindari faktor derau berlebih F² dari penggandaan elektron. ROI mempercepat baca, tetapi mempersempit medan.</p>
<h4>Definisi &amp; notasi</h4><p>R: laju bingkai (Hz); t: waktu integrasi/bingkai (s); S dan B: elektron sinyal bintang dan latar/piksel/bingkai; Rₙ: derau baca RMS (e⁻/piksel/bingkai); nₚ: jumlah piksel apertur. Asumsikan derau Poisson dan pembacaan independen.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Sesuaikan t dan R dengan durasi kejadian; tetapkan cap waktu awal atau tengah integrasi secara konsisten. 2) Varians apertur per bingkai (e⁻²): V = S + nₚB + nₚRₙ²; rasio sinyal terhadap derau: S/√V. Tanpa penggandaan elektron, tidak ada faktor F². 3) Pilih ROI untuk target, piksel latar, dan cadangan gerak citra. Ukur derau bias dan respons piksel dengan bingkai kalibrasi pada mode baca yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 0,020 s (50 Hz), apertur satu piksel menerima S = 25 e⁻, B = 0, dan Rₙ = 1,2 e⁻. V = 25 + 1,2² = 26,44 e⁻² dan S/√V ≈ 4,86 per bingkai. Ini anggaran derau, bukan jaminan kinerja kamera. Latihan meniru: Hitung V dan rasio sinyal terhadap derau untuk S = 16 e⁻, B = 2 e⁻, nₚ = 4, dan Rₙ = 1,5 e⁻. Latihan mengubah: Jelaskan pertukaran ROI lebih kecil, laju baca, dan peluang merekam bintang pembanding.</p>
<h4>Batas Cakupan</h4><p>Mencakup detektor CCD/CMOS, kalibrasi, dan fotometri; mengecualikan optika, spektroskopi, serta pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Laju baca dan ROI meneruskan mode cepat, mendukung pencatatan deret fotometri konsisten.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7 §§7.4–7.5 dan Bab 8; C. R. Kitchin, <em>Astrophysical Techniques</em>, edisi ke-7 (2020), Bab 1 §§1.1.14–1.1.15.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Pencuplikan Spasial (Sampling), Skala Piksel, dan PSF pada Detektor</h2></summary>
<p><strong>Catatan:</strong> Bab 12 membahas pencuplikan spasial (sampling), skala piksel, dan psf pada detektor.</p>
<details>
<summary><h3>A. Skala Pelat dan Skala Piksel (Arcsec/Piksel) pada Bidang Fokus</h3></summary>
<p><strong>Catatan:</strong> Skala piksel ialah sudut langit per piksel, bukan batas pemisahan sudut detektor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung skala sudut bidang fokus dari ukuran piksel dan panjang fokus serta menafsirkannya pada citra digital.</p>
<h4>Poin bahasan</h4><p>Skala pelat dan panjang fokus; konversi μm ke mm; arcsec/piksel dengan pendekatan sudut kecil; pengaruh ukuran piksel dan panjang fokus.</p>
<h4>Definisi &amp; notasi</h4><p>d adalah sisi piksel dalam μm (d<sub>μm</sub>); f panjang fokus efektif dalam mm (f<sub>mm</sub>); skala pelat ialah sudut langit per panjang bidang fokus; s skala sudut dalam arcsec/piksel. Satu radian ≈ 206265 detik busur.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Konversi ukuran piksel: d<sub>mm</sub> = d<sub>μm</sub>/1000, sebab 1 mm = 1000 μm. 2) Skala pelat: P = 206265/f<sub>mm</sub> arcsec/mm; gunakan sudut kecil dan f dalam mm. 3) Skala piksel: s = P d<sub>mm</sub> = 206,265 d<sub>μm</sub>/f<sub>mm</sub> arcsec/piksel; samakan satuan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk d = 9 μm dan f = 1500 mm, s = 206,265 × 9/1500 = 1,23759 arcsec/piksel, atau sekitar 1,24 arcsec/piksel. Satu piksel mencakup sekitar 1,24 detik busur. Latihan meniru: Hitung skala untuk piksel 6,5 μm dan panjang fokus 1000 mm dalam arcsec/piksel. Latihan mengubah: Tanpa menghitung, jelaskan perubahan skala arcsec/piksel jika ukuran piksel tetap dan panjang fokus menjadi dua kali semula.</p>
<h4>Batas Cakupan</h4><p>Membahas perhitungan skala pada detektor CCD/CMOS, bukan rancangan optika teleskop, pengambilan citra, spektroskopi, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Skala piksel menghubungkan koordinat piksel hasil kalibrasi dan fotometri digital dengan sudut langit.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §4.4; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 4, §4.4.</p>
</details>
<details>
<summary><h3>B. Teorema Nyquist dan Pencuplikan Kritis PSF (2–3 Piksel per FWHM)</h3></summary>
<p><strong>Catatan:</strong> 2–3 piksel per FWHM merekam bentuk PSF, tetapi tidak menjamin bebas aliasing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih skala piksel untuk menjaga profil bintang dan efisiensi SNR.</p>
<h4>Poin bahasan</h4><p>Nyquist mengaitkan frekuensi tertinggi dengan jarak sampel; FWHM ialah lebar profil pada setengah puncak. Pencuplikan jarang mengaburkan bentuk dan posisi; pencuplikan rapat menyebar foton ke banyak piksel dan dapat meningkatkan derau baca.</p>
<h4>Definisi &amp; notasi</h4><p>FWHM ialah lebar PSF pada setengah intensitas maksimum, dalam detik busur atau mikrometer. s ialah skala piksel (detik busur/piksel atau mikrometer/piksel); q = FWHM/s ialah piksel per FWHM. f<sub>N</sub> = 1/(2s) ialah frekuensi Nyquist (siklus per satuan koordinat). PSF ialah profil respons titik pada detektor.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur FWHM PSF dalam satuan yang sama dengan s; gunakan lebar efektif yang mencakup respons detektor bila tersedia. 2) Hitung q = FWHM/s. Sasaran praktis q sekitar 2–3, sehingga FWHM/3 ≤ s ≤ FWHM/2. 3) q &lt; 2 berisiko kehilangan detail; q jauh di atas 3 menyebar sinyal ke lebih banyak piksel dan dapat memperbesar derau baca. Verifikasi SNR dengan derau baca dan latar aktual.</p>
<h4>Contoh &amp; latihan</h4><p>FWHM bintang 1,0 detik busur dan skala 0,4 detik busur/piksel memberi q = 1,0/0,4 = 2,5 piksel per FWHM, sesuai sasaran. Skala 0,25 memberi q = 4; pencuplikan rapat tidak otomatis meningkatkan SNR. Latihan meniru: FWHM = 1,8 detik busur dan s = 0,6 detik busur/piksel; hitung q dan nilai kesesuaiannya. Latihan mengubah: Mengapa memperkecil s mengurangi risiko aliasing, tetapi tidak selalu memperbaiki SNR fotometri?</p>
<h4>Batas Cakupan</h4><p>Membahas pencuplikan, respons piksel, derau, dan fotometri digital CCD/CMOS.</p>
<h4>Keterkaitan</h4><p>Menghubungkan karakteristik piksel dan derau detektor dengan pengukuran fluks bintang.</p>
<p><strong>Sumber:</strong> Howell, Steve B. (2006), <em>Handbook of CCD Astronomy</em>, edisi ke-2, Bab 4, §4.4; Janesick, James R. (2001), <em>Scientific Charge-Coupled Devices</em>, Bab 4, §4.4.</p>
</details>
<details>
<summary><h3>C. Dampak Undersampling dan Oversampling terhadap Sentroid dan Fotometri</h3></summary>
<p><strong>Catatan:</strong> Skala piksel membentuk profil bintang; ukuran piksel memengaruhi pembacaan dan derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum kompromi ketelitian sentroid dan fotometri pada citra bintang undersampled maupun oversampled.</p>
<h4>Poin bahasan</h4><p>Undersampling membuat profil dan sentroid bergantung pada posisi bintang di kisi. Oversampling merinci profil, tetapi menambah piksel terbaca dan derau baca. Dampak ditentukan skala piksel, FWHM, dan metode ekstraksi.</p>
<h4>Definisi &amp; notasi</h4><p>p: skala piksel (detik busur/piksel); FWHM: lebar profil pada setengah maksimum (piksel); x₀: sentroid (piksel); N: jumlah piksel pengukuran; σ_R: derau baca per piksel (elektron); F: fluks bintang (elektron). FWHM sekitar 2 piksel atau lebih mengurangi undersampling, tetapi bias masih mungkin.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Lebar dalam piksel: FWHM_pix = FWHM_″ / p. Nilai jauh di bawah 2 menandakan profil kurang tersampel. 2) Untuk piksel i pada xᵢ dengan sinyal terkoreksi latar Bᵢ: x₀ = ΣxᵢBᵢ / ΣBᵢ. Uji kestabilan saat sumber bergeser dalam satu piksel. 3) Dalam apertur N piksel: ragam derau baca = Nσ_R²; simpangan baku σ_baca = √N σ_R. Sertakan derau foton sumber dan latar dalam galat fluks.</p>
<h4>Contoh &amp; latihan</h4><p>FWHM citra 2,4 detik busur dan p = 1,0 detik busur/piksel memberi FWHM_pix = 2,4. Untuk apertur 25 piksel dan σ_R = 5 elektron/piksel, derau baca total = √25 × 5 = 25 elektron, belum termasuk derau foton dan latar. Latihan meniru: Hitung FWHM dalam piksel untuk FWHM citra 3,0 detik busur pada p = 1,5 detik busur/piksel. Latihan mengubah: Mengapa piksel lebih kecil memperbaiki representasi profil, tetapi menaikkan derau baca bila apertur fisik mencakup area sama?</p>
<h4>Batas Cakupan</h4><p>Mencakup sampling, sentroid, fotometri CCD/CMOS; mengecualikan optika, spektroskopi, dan pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Mengaitkan skala piksel dan PSF dengan ketidakpastian sentroid serta fluks fotometri digital.</p>
<p><strong>Sumber:</strong> Steve B. Howell, Handbook of CCD Astronomy, edisi ke-2 (2006), Bab 4, §4.4; James R. Janesick, Scientific Charge-Coupled Devices (2001), Bab 4, §4.4.</p>
</details>
<details>
<summary><h3>D. Difusi Muatan (Charge Diffusion) dan MTF Intrinsik Piksel</h3></summary>
<p><strong>Catatan:</strong> Fotoelektron menyebar di substrat sebelum terkumpul, memperlebar sebaran muatan dan mengurangi kontras spasial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan batas MTF prapencuplikan akibat difusi muatan dan luas aktif piksel.</p>
<h4>Poin bahasan</h4><p>Fotoelektron terbentuk pada kedalaman berbeda, lalu berdifusi ke daerah pengumpulan. Sebarannya didekati PSF Gaussian; integrasi pada bukaan piksel persegi menghasilkan respons sinc. Keduanya menurunkan MTF sebelum pencuplikan.</p>
<h4>Definisi &amp; notasi</h4><p>PSF adalah respons terhadap sumber titik; MTF ialah besar transformasi Fourier PSF, dinormalisasi pada frekuensi nol. p: pitch piksel (µm); f: frekuensi spasial (siklus/µm); σ: lebar baku difusi Gaussian (µm). Piksel persegi dengan fill factor penuh memiliki MTF bukaan satu dimensi berbentuk sinc.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Difusi isotropik dimodelkan sebagai PSF Gaussian, dengan MTF exp(−2π²σ²f²). σ bergantung pada bahan, kedalaman serapan, dan medan listrik. 2) Untuk lebar piksel p, MTF bukaan satu dimensi ialah |sin(πfp)/(πfp)|; pada f=0 nilainya 1. 3) Dengan respons linear dan efek terpisah, MTF intrinsik prapencuplikan adalah hasil kali MTF difusi dan bukaan. Evaluasi hingga Nyquist, fN=1/(2p); ini bukan MTF sistem optik.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p=6 µm dan σ=2 µm pada Nyquist, fN=1/12 siklus/µm. MTF piksel=2/π≈0,637; MTF difusi=exp(−π²/18)≈0,577; hasil kali≈0,367. Jadi, kontras sinusoidal tersisa sekitar 36,7% dari frekuensi nol. Latihan meniru: Hitung MTF gabungan pada Nyquist untuk p=8 µm dan σ=1,5 µm. Latihan mengubah: Jelaskan perubahan MTF Nyquist bila σ membesar dan p tetap.</p>
<h4>Batas Cakupan</h4><p>Membahas difusi muatan dan respons piksel CCD/CMOS, bukan optika teleskop, rig astrofotografi, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi konsep pitch, pencuplikan, dan PSF dengan menjelaskan batas resolusi detektor sebelum analisis fotometri digital.</p>
<p><strong>Sumber:</strong> Steve B. Howell, Handbook of CCD Astronomy, edisi ke-2 (2006), Bab 4, §4.4; James R. Janesick, Scientific Charge-Coupled Devices (2001), Bab 4, §4.4.</p>
</details>
<details>
<summary><h3>E. Perbandingan SNR Sumber Titik (Bintang) vs Sumber Luas (Nebula) per Piksel</h3></summary>
<p><strong>Catatan:</strong> Nebula mengisi piksel; bintang mengikuti PSF; skala piksel memengaruhi sinyal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pengaruh skala piksel terhadap sinyal dan SNR sumber titik serta luas.</p>
<h4>Poin bahasan</h4><p>Sinyal nebula seragam per piksel ∝ kuadrat ukuran linear piksel. Sinyal bintang terbagi menurut PSF dan pencuplikan. SNR bergantung pada derau foton, latar, dan baca; bandingkan dengan satuan dan paparan konsisten.</p>
<h4>Definisi &amp; notasi</h4><p>p: ukuran linear piksel sensor (µm); α: skala sudut (detik busur/piksel); I: laju sinyal nebula (e⁻ s⁻¹ detik busur⁻²); t: paparan (s); S, B: elektron sumber dan latar per piksel (e⁻); r: derau baca RMS per piksel (e⁻). Bintang: F: laju elektron total (e⁻ s⁻¹); fᵢ: fraksi fluks PSF pada piksel ke-i.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Piksel persegi: Ω=α²; pada geometri tetap α sebanding dengan p, sehingga Sneb=I·t·Ω ∝ p². 2) Bintang: Si=F·t·fᵢ. Jumlah pada piksel yang mencakup PSF mendekati F·t; tiap piksel menerima bagian berbeda. 3) Per piksel: SNR≈S/√(S+B+r²). Hitung S, B, r dalam elektron untuk tiap ukuran piksel; bandingkan pada paparan dan kondisi sama.</p>
<h4>Contoh &amp; latihan</h4><p>Nebula: I=10 e⁻ s⁻¹ detik busur⁻², t=100 s; latar dan derau baca diabaikan. Pada α=0,5 detik busur/piksel, S=10·100·0,25=250 e⁻ dan SNR=√250≈15,8. Pada α=1,0, S=1.000 e⁻ dan SNR=√1.000≈31,6: sinyal empat kali, SNR dua kali. Ini SNR per piksel, bukan jaminan SNR total lebih baik. Latihan meniru: Hitung sinyal dan SNR sumber luas untuk I=6 e⁻ s⁻¹ detik busur⁻², t=50 s, α=0,8 detik busur/piksel; abaikan derau lain. Latihan mengubah: Jika ukuran piksel dilipatgandakan, jelaskan perubahan fluks nebula per piksel dan ketergantungan sinyal bintang per piksel pada PSF.</p>
<h4>Batas Cakupan</h4><p>Mencakup CCD/CMOS, kalibrasi dasar, dan fotometri digital; mengabaikan optik lanjutan.</p>
<h4>Keterkaitan</h4><p>Mengaitkan skala piksel, PSF, derau, dan fotometri per piksel.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §4.4; James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 4, §4.4.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Shutter Mekanis, Shutter Elektronik, dan Sinkronisasi Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membahas shutter mekanis, shutter elektronik, dan sinkronisasi waktu.</p>
<details>
<summary><h3>A. Iris Shutter vs Blade/Focal-Plane Shutter dan Koreksi Eksposur Singkat</h3></summary>
<p><strong>Catatan:</strong> Waktu shutter menentukan paparan efektif; posisi baris menentukan waktu mulai dan selesai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan paparan CCD/CMOS serta mengukur dan mengoreksi selisih waktu efektif.</p>
<h4>Poin bahasan</h4><p>Iris membuka dari pusat, memaparkan bidang hampir serentak. Dua tirai focal-plane melintas, membuat waktu mulai bergantung pada posisi. Durasi tiap baris idealnya sama, tetapi celah tirai dapat membatasi paparan singkat. Kalibrasi detektor linear mengestimasi offset dan menguji keseragaman spasial.</p>
<h4>Definisi &amp; notasi</h4><p>t_set: waktu perintah kamera (s); t_eff: durasi efektif (s); δt: koreksi (s), dengan t_eff = t_set + δt; y: posisi baris; t_mulai(y), t_selesai(y): waktu buka dan tutup lokal. Untuk foton konstan, muatan sebanding dengan t_eff selama respons linear dan detektor belum jenuh.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil citra datar pada beberapa t_set singkat dengan pencahayaan stabil. Kurangi bias, lalu ukur sinyal rata-rata di wilayah sama, jauh dari tepi dan piksel cacat. 2) Fit S = m t_set + b. Dalam rentang linear, t_eff = (S − S₀)/m dan δt = b/m; S₀ ialah sinyal bias setelah koreksi. Uji beberapa tingkat sinyal. 3) Bandingkan profil baris: t_eff(y) = t_selesai(y) − t_mulai(y). Koreksi hanya jika pola shutter, orientasi, dan rentang waktu kalibrasi sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Jika m = 1.000 e⁻/s dan b = 20 e⁻ setelah koreksi bias, pada t_set = 0,10 s sinyal 120 e⁻ memberi t_eff = 120/1.000 = 0,12 s dan δt = 0,02 s. Model memprediksi 220 e⁻ pada 0,20 s jika respons linear dan laju foton stabil. Latihan meniru: Fit memberi m = 800 e⁻/s dan b = 16 e⁻; hitung δt dan t_eff pada setelan 0,05 s. Latihan mengubah: Jelaskan mengapa dua baris dapat menerima paparan pada waktu berbeda meski durasinya sama, serta akibatnya bagi objek yang berubah cepat.</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika sensor, shutter mekanis, kalibrasi dasar, dan fotometri digital.</p>
<h4>Keterkaitan</h4><p>Koreksi membandingkan fluks antarcitra dan memisahkan efek shutter dari respons detektor.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2, 2006, Bab 4, §4.1; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2, 2008, Bab 7, §§7.3–7.4.</p>
</details>
<details>
<summary><h3>B. Shutter Elektronik (Global vs Rolling) dan Distorsi Gerakan Cepat</h3></summary>
<p><strong>Catatan:</strong> Global memaparkan semua baris serentak; rolling berurutan, sehingga gerak cepat mendistorsi citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami hubungan pembacaan CCD/CMOS, paparan, dan distorsi target bergerak.</p>
<h4>Poin bahasan</h4><p>Global menyelaraskan integrasi piksel, biasanya dengan memindahkan muatan ke penyimpanan. Jeda antarbaris rolling dapat memiringkan atau mengubah bentuk target; paparan menentukan blur.</p>
<h4>Definisi &amp; notasi</h4><p>t<sub>e</sub>: waktu paparan per baris (s); t<sub>l</sub>: selang pemulaian antarbaris (s); N: jumlah baris; v: laju citra pada sensor (piksel/s). Untuk rolling seragam, rentang waktu baris pertama–terakhir Δt<sub>r</sub>=(N−1)t<sub>l</sub>; pergeseran relatif Δx=vΔt<sub>r</sub> (piksel).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi mode shutter, t<sub>e</sub>, t<sub>l</sub>, dan jumlah baris aktif N dari spesifikasi atau urutan akuisisi. 2) Untuk rolling, hitung Δt<sub>r</sub>=(N−1)t<sub>l</sub>, bukan waktu paparan t<sub>e</sub>. 3) Hitung distorsi antarbaris Δx=vΔt<sub>r</sub>; blur tiap baris diperkirakan v t<sub>e</sub>. Pada global, beda waktu antarbaris idealnya nol, tetapi blur paparan tetap mungkin.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor rolling 1080 baris dengan t<sub>l</sub>=20 μs memiliki Δt<sub>r</sub>=1079×20 μs=21,58 ms. Pada laju citra 500 piksel/s, pergeseran baris pertama–terakhir Δx=500×0,02158=10,79 piksel. Ini skew antarbaris, bukan blur satu baris. Latihan meniru: Untuk 720 baris, t<sub>l</sub>=15 μs dan v=200 piksel/s, hitung Δt<sub>r</sub> serta Δx. Latihan mengubah: Jelaskan perubahan bentuk garis miring pada target bergerak jika rolling diganti global dengan t<sub>e</sub> tetap.</p>
<h4>Batas Cakupan</h4><p>Mencakup pembacaan dan integrasi CCD/CMOS serta dampaknya pada pengukuran citra.</p>
<h4>Keterkaitan</h4><p>Integrasi dan pembacaan mendasari kalibrasi, fotometri digital, serta pencatatan sumber dinamis.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2, 2006, Bab 4, §4.1; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2, 2008, Bab 7, §§7.3–7.4.</p>
</details>
<details>
<summary><h3>C. Efek Frame-Transfer Smear pada Full-Frame CCD Tanpa Shutter</h3></summary>
<p><strong>Catatan:</strong> Transfer muatan tetap peka cahaya; sumber terang meninggalkan jejak searah perpindahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan penyebab, estimasi, dan mitigasi smear saat transfer bingkai CCD.</p>
<h4>Poin bahasan</h4><p>CCD full-frame merekam seluruh area dan biasanya memakai shutter saat pembacaan. Tanpa shutter, muatan peka cahaya selama transfer; sumber titik membentuk jejak vertikal. Smear meningkat menurut waktu transfer dan laju foton, mengganggu fotometri.</p>
<h4>Definisi &amp; notasi</h4><p>N = jumlah baris; t<sub>r</sub> = waktu geser per baris (s/baris); t<sub>ft</sub> = <em>N t</em><sub>r</sub>, waktu transfer bingkai (s); t<sub>e</sub> = waktu paparan (s); F = laju fotoelektron (e⁻/s). Rasio f<sub>s</sub> ≈ t<sub>ft</sub>/t<sub>e</sub> memperkirakan smear relatif terhadap sinyal paparan untuk transfer singkat dan laju stabil.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung waktu transfer dari baris aktif dan waktu geser per baris; gunakan nilai operasi, bukan waktu baca serial saja. 2) Untuk sumber konstan, Q<sub>s</sub> ≈ <em>F t</em><sub>ft</sub> e⁻ dan Q<sub>e</sub> = <em>F t</em><sub>e</sub>. 3) Kurangi smear dengan menutup shutter sebelum transfer atau memakai area tertutup pada mode frame-transfer. Catat arah jejak; koreksinya bukan kalibrasi bias atau gelap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 1.024 baris dan 10 μs/baris, t<sub>ft</sub> = 10,24 ms. Untuk paparan 1,00 s, f<sub>s</sub> ≈ 0,01024 atau 1,024%. Sumber 5.000 e⁻/s menambah kira-kira 51,2 e⁻. Ini pendekatan, bukan prediksi distribusi tiap piksel. Latihan meniru: Hitung t<sub>ft</sub> dan f<sub>s</sub> untuk 2.048 baris, 8 μs/baris, dan paparan 0,50 s. Latihan mengubah: Jelaskan perubahan jejak jika waktu transfer dipangkas setengah, sementara paparan dan sumber tetap.</p>
<h4>Batas Cakupan</h4><p>Membahas fisika CCD dan dampak citra dasar, tanpa optika atau pemrosesan lanjutan.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan shutter elektronik dan sinkronisasi, terutama penerimaan cahaya selama transfer.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §4.1; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §§7.3–7.4.</p>
</details>
<details>
<summary><h3>D. Sinkronisasi Waktu GPS/PPS untuk Okultasi Bintang dan Transit Eksoplanet</h3></summary>
<p><strong>Catatan:</strong> PPS memberi acuan UTC; jeda pemicu, sensor, dan paparan memengaruhi cap waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan waktu tengah paparan UTC berketidakpastian milidetik memakai pemicu eksternal dan kamera.</p>
<h4>Poin bahasan</h4><p>PPS dan UTC; tepi pemicu dan jeda kamera; awal, durasi, titik tengah paparan; galat dan verifikasi fotometri digital.</p>
<h4>Definisi &amp; notasi</h4><p>t<sub>PPS</sub>: epoch UTC pada tepi PPS (s); Δt: jeda tepi PPS ke pemicu (s); δ: jeda pemicu ke awal paparan (s); T: durasi paparan (s); t<sub>mid</sub>: waktu tengah paparan (UTC); σ<sub>t</sub>: ketidakpastian waktu (s). Pada rolling shutter, waktu bergantung pada baris.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hubungkan PPS dan pemicu ke pencatat waktu yang sama. Cocokkan tepi PPS dengan label UTC GPS dan perbarui konversi GPS–UTC. 2) Ukur δ dan T sesuai mode kamera. Untuk global-shutter: t<sub>mid</sub> = t<sub>PPS</sub> + Δt + δ + T/2; waktu perintah perangkat lunak bukan awal paparan. 3) Gabungkan ketidakpastian PPS, pencatat, jeda pemicu, dan respons kamera dalam σ<sub>t</sub>. Uji variasi jeda; catat mode sensor, baris rolling shutter, waktu tengah, dan fotometri.</p>
<h4>Contoh &amp; latihan</h4><p>PPS 12:00:00.000 UTC, pemicu 0,250 s kemudian, jeda kamera 0,002 s, T = 10,000 s: t<sub>mid</sub> = 12:00:05.252 UTC. Ketidakpastian gabungan 0,0008 s menghasilkan 12:00:05.252 ± 0,001 s setelah pembulatan milidetik. Angka ilustrasi, bukan spesifikasi GPS/kamera. Latihan meniru: δ = 0,003 s, T = 4,000 s, pemicu 0,600 s setelah PPS. Hitung t<sub>mid</sub>. Latihan mengubah: Mengapa cap waktu satu baris tidak mewakili semua baris rolling shutter?</p>
<h4>Batas Cakupan</h4><p>Mencakup waktu paparan CCD/CMOS, bukan optika, rig astrofotografi, spektroskopi, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Kalibrasi waktu melengkapi fotometri digital; waktu tengah menempatkan intensitas pada kurva cahaya.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §4.1; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §§7.3–7.4.</p>
</details>
<details>
<summary><h3>E. Waktu Mati (Dead Time) dan Siklus Tugas (Duty Cycle) Pengamatan Deret Waktu</h3></summary>
<p><strong>Catatan:</strong> Readout mengurangi waktu pengumpulan foton; bedakan dari rentang pengamatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung fraksi eksposur efektif dan menilai dampak readout terhadap cakupan serta keteraturan deret waktu.</p>
<h4>Poin bahasan</h4><p>Eksposur dan readout; duty cycle, waktu mati, siklus, titik data, rentang pengamatan; efisiensi mode baca dan pengaturan eksposur.</p>
<h4>Definisi &amp; notasi</h4><p>t<sub>exp</sub>: eksposur efektif per bingkai (sekon); t<sub>rd</sub>: readout/jeda antareksposur (sekon); t<sub>cyc</sub>: waktu siklus (sekon); D: fraksi siklus untuk sinyal; f<sub>mati</sub>: fraksi tanpa eksposur.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil t<sub>exp</sub> dan t<sub>rd</sub> dari pengaturan kamera atau cap waktu; tanpa jeda tambahan, t<sub>cyc</sub> = t<sub>exp</sub> + t<sub>rd</sub>. 2) Hitung D = t<sub>exp</sub> / t<sub>cyc</sub> dan f<sub>mati</sub> = t<sub>rd</sub> / t<sub>cyc</sub> = 1 − D; kalikan 100% untuk persen. 3) Untuk N siklus, T<sub>int</sub> = N t<sub>exp</sub> dan T<sub>rentang</sub> = N t<sub>cyc</sub>; cek T<sub>int</sub> / T<sub>rentang</sub> = D.</p>
<h4>Contoh &amp; latihan</h4><p>Eksposur 10 s dan readout 2 s memberi t<sub>cyc</sub> = 12 s, D = 10/12 = 0,833 atau 83,3%, dan f<sub>mati</sub> = 2/12 = 16,7%. Dalam 60 siklus, integrasi 600 s dari rentang 720 s; readout memakai 120 s. Latihan meniru: Eksposur 8 s dan readout 2 s; hitung waktu siklus, duty cycle, dan fraksi waktu mati. Latihan mengubah: Jika readout dipercepat sementara eksposur tetap, jelaskan perubahan duty cycle dan rentang waktu untuk jumlah bingkai sama.</p>
<h4>Batas Cakupan</h4><p>Membahas eksposur, readout, dan efisiensi siklus CCD/CMOS; mengecualikan optika teleskop, rig astrofotografi, spektroskopi, stacking, serta pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Menghubungkan shutter, sinkronisasi waktu, pengaturan detektor, dan efisiensi pencatatan fotometri digital.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §4.1; Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 7, §§7.3–7.4.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Matriks Filter Bayer (OSC) versus Sensor Monokrom</h2></summary>
<p><strong>Catatan:</strong> Bab 14 membahas matriks filter bayer (osc) versus sensor monokrom.</p>
<details>
<summary><h3>A. Pola RGGB Bayer dan Kurva Transmisi Spektral Filter Mikro</h3></summary>
<p><strong>Catatan:</strong> Sensor OSC memakai mosaik filter mikro; tiap piksel mengukur intensitas berbobot spektrum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pola RGGB 2×2 dan hubungan transmisi filter RGB dengan sinyal fotoelektron.</p>
<h4>Poin bahasan</h4><p>Tile Bayer berisi 1 R, 2 G, 1 B; kanal G lebih rapat untuk menangkap variasi luminans. Kurva transmisi punya rentang dan tumpang tindih, bukan pemisahan sempurna. Respons juga dipengaruhi efisiensi kuantum dan elektronik sensor.</p>
<h4>Definisi &amp; notasi</h4><p>R, G, B menandai filter merah, hijau, biru; T<sub>c</sub>(λ) ialah transmisi kanal c pada λ (0–1); QE(λ) efisiensi kuantum dalam elektron per foton; Φ(λ) fluks foton datang per luas, waktu, dan panjang gelombang. Sinyal dalam elektron (e⁻), λ dalam nanometer (nm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tile 2×2: baris pertama R, G; kedua G, B. Pola berulang, satu kanal diukur per piksel. 2) Laju elektron kanal c: Ṅ<sub>e,c</sub> = A∫Φ(λ)T<sub>c</sub>(λ)QE(λ)dλ, dengan A luas efektif piksel; integrasikan pada rentang spektrum relevan. 3) Bandingkan T<sub>R</sub>, T<sub>G</sub>, T<sub>B</sub> terhadap λ memakai kurva dan QE sensor. Nilai kanal ialah respons terintegrasi, bukan intensitas pada satu λ.</p>
<h4>Contoh &amp; latihan</h4><p>Tile RGGB berisi 4 piksel: 1 R, 2 G, 1 B (25%, 50%, 25%). Pada 4.000 piksel berpola berulang terdapat 1.000 R, 2.000 G, 1.000 B. Latihan meniru: Hitung jumlah tiap kanal pada 12.000 piksel yang membentuk tile RGGB lengkap. Latihan mengubah: Jelaskan mengapa kurva transmisi yang tumpang tindih membuat kanal Bayer bukan pengukuran pita warna terisolasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada filter mikro dan respons CMOS; mengecualikan optika, spektroskopi, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Pola dan respons kanal mendasari perbandingan OSC-monokrom, kalibrasi dasar, serta fotometri digital.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 8, §8.2; Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 4.</p>
</details>
<details>
<summary><h3>B. Efisiensi Pengumpulan Foton Efektif: Sensor OSC vs Monokrom dengan Filter</h3></summary>
<p><strong>Catatan:</strong> Bandingkan foton lolos filter, QE, dan fraksi piksel sasaran terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pengaruh respons spektral dan piksel Bayer terhadap foton efektif berbagai filter.</p>
<h4>Poin bahasan</h4><p>LRGB mencakup rentang berbeda; hitung transmisi dan respons spektral. Filter pita sempit membatasi foton pada garis emisi. OSC memakai piksel kanal terkait, monokrom semua piksel aktif. Hasil bergantung pada QE, transmisi, mosaik, dan kondisi pembacaan setara.</p>
<h4>Definisi &amp; notasi</h4><p>Φλ ialah fluks foton per luas, waktu, dan panjang gelombang; T(λ) transmisi filter; QE(λ) efisiensi kuantum; f fraksi piksel sesuai; A luas aktif; t waktu paparan. Foton efektif: A·t·f·∫ΦλT(λ)QE(λ)dλ. Bayer ideal: fR≈1/4, fG≈1/2, fB≈1/4; nilai nyata bergantung pola dan kamera.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Samakan sumber, luas sensor, paparan, filter, dan kondisi kamera; gunakan fluks foton. 2) Hitung Ndet = A·t·f·∫ΦλT(λ)QE(λ)dλ; monokrom f≈1, OSC memakai fraksi kanal relevan. 3) Bandingkan Ndet per luas sensor atau piksel; sertakan read noise dan arus gelap untuk menilai SNR.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh ideal Hα: area 16 piksel, masing-masing menerima 100 foton lolos filter, QE=0,8, noise diabaikan. OSC Bayer memiliki 4 piksel merah: 4×100×0,8=320 elektron; monokrom: 16×100×0,8=1.280 elektron. Rasio hitungan 4:1, bukan jaminan SNR empat kali karena noise dan sampling berbeda. Latihan meniru: Untuk [O III], hitung rasio hitungan ideal jika fraksi piksel OSC sesuai 1/2 dan parameter lain sama. Latihan mengubah: Mengapa filter LRGB dan Hα tak dapat dibandingkan hanya dari lebar pita, tanpa spektrum sumber dan QE?</p>
<h4>Batas Cakupan</h4><p>Mencakup detektor, kalibrasi, dan fotometri digital; mengecualikan optika serta pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi bahasan matriks Bayer melalui dasar kuantitatif hitungan foton dan fotometri.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2, 2008, Bab 8, §8.2; Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2, 2005, Bab 4.</p>
</details>
<details>
<summary><h3>C. Demosaicing (Debayering) dan Penurunan Resolusi Spasial Efektif</h3></summary>
<p><strong>Catatan:</strong> Sensor Bayer merekam sebagian kanal; interpolasi dapat mengurangi detail dibanding sensor monokrom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan dampak Bayer pada detail serta variasi penurunan resolusi efektif.</p>
<h4>Poin bahasan</h4><p>Pola RGGB 2 × 2 memuat satu sampel merah, dua hijau, satu biru; kisi hijau lebih rapat. Demosaicing menaksir kanal tak terukur. Hasil bergantung pada objek, algoritme, noise, dan kontras; detail kromatik dapat hilang sebelum luminans.</p>
<h4>Definisi &amp; notasi</h4><p>p = jarak antarpiksel sensor (µm); f<sub>s</sub> = 1/p, sampling satu dimensi; f<sub>N</sub> = f<sub>s</sub>/2, Nyquist kisi seragam; R, G, B = kanal merah, hijau, biru. Faktor 1,4–2 adalah rasio resolusi efektif monokrom/warna pada kondisi tertentu, bukan ukuran piksel fisik.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kisi monokrom berjarak p: batas Nyquist satu dimensi f<sub>N</sub> = 1/(2p), sebagai acuan sampling, bukan jaminan ketajaman. 2) Pada Bayer RGGB, sampel merah dan biru searah baris atau kolom berjarak 2p; batas Nyquist arah itu 1/(4p), setengah acuan monokrom. Sampel hijau lebih rapat, tetapi tiap kanal bukan kisi penuh. 3) Bandingkan respons detail halus pada skala sama. Demosaicing menaksir kanal tak terukur; faktor resolusi bergantung pada pola, algoritme, dan kriteria ukur.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p = 4 µm, f<sub>N</sub> monokrom = 1/(2 × 0,004 mm) = 125 siklus/mm. Jarak sampel merah searah baris 8 µm; batas Nyquist arah itu 62,5 siklus/mm, setengah nilai monokrom. Ini mendukung kisaran penurunan, bukan tepat 2× untuk semua detail. Latihan meniru: Sensor berpiksel 3 µm memakai pola Bayer. Hitung Nyquist monokrom dan Nyquist merah sepanjang baris dalam siklus/mm. Latihan mengubah: Jelaskan mengapa garis hitam-putih dapat tampak tajam, sedangkan pola warna halus mengalami artefak atau kehilangan detail setelah demosaicing.</p>
<h4>Batas Cakupan</h4><p>Membahas sampling dan dampaknya pada resolusi efektif, bukan optika atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Pola sampling melengkapi respons piksel, kalibrasi, dan fotometri digital sensor CCD/CMOS.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 8, §8.2; Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 4.</p>
</details>
<details>
<summary><h3>D. Binning pada Sensor Bayer vs Monokrom (Color Binning vs Mono Binning)</h3></summary>
<p><strong>Catatan:</strong> Binning 2×2 Bayer mencampur respons spektral; susunan warna hilang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan dampak binning 2×2 terhadap intensitas mono dan warna Bayer.</p>
<h4>Poin bahasan</h4><p>Blok RGGB berisi 1 merah, 2 hijau, 1 biru. Penjumlahan sebelum pembacaan menghasilkan nilai campuran, bukan tiga kanal. Mono menjumlah respons spektral sama; binning digital tak memulihkan warna.</p>
<h4>Definisi &amp; notasi</h4><p>Q_R, Q_G1, Q_G2, Q_B adalah muatan foto (e⁻) piksel Bayer; Q_Σ jumlahnya; σ_r derau baca per pembacaan (e⁻ RMS). Bayer memakai mosaik filter warna, mono tidak. Respons warna bergantung pada spektrum sumber dan sensitivitas sensor.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bayer: Q_Σ = Q_R + Q_G1 + Q_G2 + Q_B; hasilnya tak memisahkan R, G, B. 2) Mono: Q_Σ = Q_1 + Q_2 + Q_3 + Q_4. Jika dijumlah sebelum satu pembacaan, σ_Σ = √(Q_Σ + σ_r²), dengan derau foton Poisson dan derau baca independen. 3) Periksa cara kerja sensor: penjumlahan sebelum penguat/pembacaan dapat mengurangi derau baca dibanding empat pembacaan. Penjumlahan digital menggabungkan angka yang sudah dibaca; keluaran Bayer 2×2 bukan RGB.</p>
<h4>Contoh &amp; latihan</h4><p>Blok RGGB bernilai 100, 120, 140, dan 80 e⁻ menghasilkan 440 e⁻ campuran, bukan R=100, G=120+140, B=80 terpisah. Pada mono, empat piksel masing-masing 100 e⁻ memberi Q_Σ=400 e⁻; untuk σ_r=5 e⁻ dan satu pembacaan, σ_Σ=√425≈20,6 e⁻, sehingga SNR≈19,4. Latihan meniru: Empat piksel mono masing-masing 64 e⁻. Hitung Q_Σ dan derau total untuk σ_r=4 e⁻ pada satu pembacaan hasil binning. Latihan mengubah: Mengapa satu angka hasil penjumlahan RGGB tak cukup menentukan tiga kanal warna, sekalipun jumlah fotonnya diketahui?</p>
<h4>Batas Cakupan</h4><p>Membahas pembacaan CCD/CMOS dan pengukuran digital dasar; tanpa optika atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi bahasan matriks Bayer dan sensitivitas sensor; membedakan data OSC dan mono.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 8, §8.2; Richard Berry dan James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 4.</p>
</details>
<details>
<summary><h3>E. Kriteria Pemilihan OSC vs Monokrom untuk Fotometri dan Survei</h3></summary>
<p><strong>Catatan:</strong> Pilih sensor menurut ketelitian warna, efisiensi foton, dan durasi survei.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan monokrom untuk presisi pita sempit dan OSC untuk survei cepat.</p>
<h4>Poin bahasan</h4><p>OSC Bayer merekam satu kanal per fotosit dan merekonstruksi kanal lain dari tetangga. Monokrom mengukur semua fotosit melalui filter, memberi fluks dan pencuplikan ruang lebih seragam. Pada pita sempit, monokrom memakai semua fotosit; OSC dibatasi respons kanal Bayer. OSC merekam warna serentak dengan sedikit pergantian filter, tetapi perlu kalibrasi spektral dan pemisahan pita.</p>
<h4>Definisi &amp; notasi</h4><p>N ialah sinyal elektron (e⁻); σ derau baku (e⁻); SNR = N/σ; t waktu paparan (s); QE efisiensi kuantum; f fraksi fotosit Bayer pada kanal terpilih (merah/biru ≈1/4, hijau 1/2 pada pola umum). f bukan QE; transmisi filter, derau baca, dan latar juga berpengaruh.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kalibrasikan bias, dark, dan flat; ukur fluks bintang dalam apertur serta latar di cincin sekitar. 2) Jika derau foton dominan, σ ≈ √N dan SNR ≈ √N; sertakan derau baca dan latar dalam varians total bila berarti. 3) Bandingkan kanal/filter pada paparan, QE, transmisi, dan batas ketelitian warna setara. Pilih monokrom untuk kontrol pita/presisi, OSC untuk cakupan serentak/survei cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 10.000 e⁻, derau foton saja memberi SNR ≈ √10.000 = 100. Kanal merah OSC menghasilkan 2.500 e⁻ pada kondisi pembanding, sehingga SNR ≈ 50. Ini ilustrasi, bukan prediksi universal; respons dan pencuplikan berbeda. Latihan meniru: hitung SNR batas foton untuk 3.600 e⁻ sinyal. Latihan mengubah: mengapa survei warna cepat dapat memilih OSC, meski monokrom lebih terkendali untuk fotometri pita sempit?</p>
<h4>Batas Cakupan</h4><p>Mencakup sensor, kalibrasi dasar, dan fotometri; mengecualikan optika, spektroskopi, dan pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Mengaitkan respons detektor dan derau dengan pemilihan sensor, kalibrasi, serta pengukuran fluks.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 8, §8.2; Richard Berry dan James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 4.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Detektor Inframerah-Dekat dan Hibrida (HgCdTe &amp; InSb)</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membahas detektor inframerah-dekat dan hibrida (hgcdte &amp; insb).</p>
<details>
<summary><h3>A. Batas Silikon (&gt; 1,1 μm) dan Celah Pita Paduan HgCdTe serta InSb</h3></summary>
<p><strong>Catatan:</strong> Silikon membatasi deteksi sekitar 1,1 μm; komposisi Hg(1−x)Cdx mengatur panjang gelombang potong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan hubungan fraksi Cd, celah pita, dan panjang gelombang potong HgCdTe pada 1,7–5 μm, serta membandingkannya dengan InSb.</p>
<h4>Poin bahasan</h4><p>Celah pita silikon sekitar 1,12 eV membatasi respons. Pada HgCdTe, kenaikan x umumnya memperlebar celah pita dan memperpendek panjang gelombang potong; suhu operasi turut memengaruhi celah pita, sehingga x ditetapkan bersama suhu. InSb bercelah pita sempit dan potong dekat 5,5 μm pada suhu kriogenik, tanpa penyetelan melalui x.</p>
<h4>Definisi &amp; notasi</h4><p>Hg(1−x)Cdx ialah paduan dengan fraksi mol Cd x, 0≤x≤1; Eg celah pita (eV), T suhu (K), dan λc panjang gelombang potong (μm). Ambang potong menandai energi foton pembentuk pasangan elektron–lubang, bukan respons seragam.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Perkiraan: λc(μm) ≈ 1,24/Eg(eV), dari energi foton pada batas celah pita. 2) Model empiris HgCdTe: Eg ≈ −0,302 + 1,93x − 0,81x² + 0,832x³ + 0,000543T(1−2x), dengan T dalam K dan Eg dalam eV. 3) Tetapkan T operasi, tentukan Eg sasaran dari λc, cari x yang memenuhi model, lalu verifikasi dengan data bahan dan rancangan detektor.</p>
<h4>Contoh &amp; latihan</h4><p>Pada T=77 K dan x=0,30, model memberi Eg≈0,243 eV, sehingga λc≈1,24/0,243≈5,1 μm. Ini perkiraan, bukan spesifikasi pasti; suhu dan variasi bahan dapat menggeser hasil. Latihan meniru: Pada 77 K, hitung Eg dan λc untuk x=0,40 menggunakan model di atas. Latihan mengubah: Mengapa perubahan suhu operasi dapat mengubah fraksi Cd untuk sasaran λc yang sama?</p>
<h4>Batas Cakupan</h4><p>Membahas bahan dan respons detektor, bukan optika teleskop, rig astrofotografi, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Pemilihan bahan dan batas spektral mendasari karakterisasi, kalibrasi dasar, dan fotometri digital detektor inframerah.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 9, §9.1–9.5; Pierre Léna dkk., <em>Observational Astrophysics</em>, edisi ke-3 (2012), Bab 7, §7.3.</p>
</details>
<details>
<summary><h3>B. Arsitektur Hibrida ROIC dan Ikatan Indium Bump</h3></summary>
<p><strong>Catatan:</strong> Detektor inframerah terpisah dari CMOS; bump indium menghubungkan setiap piksel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami aliran sinyal detektor HgCdTe/InSb ke ROIC hingga konversi digital.</p>
<h4>Poin bahasan</h4><p>Detektor menyerap foton, menghasilkan muatan, lalu bump menghubungkan piksel ke ROIC. ROIC menyediakan bias, kapasitor integrasi, pemilih piksel, dan keluaran baca. Mutu sambungan, kebocoran, serta kapasitansi memengaruhi keseragaman dan derau.</p>
<h4>Definisi &amp; notasi</h4><p>N adalah elektron terkumpul (elektron); e = 1,602 × 10⁻¹⁹ C adalah muatan elementer; Q = Ne adalah muatan sinyal (C); C<sub>int</sub> adalah kapasitansi integrasi per piksel (F); ΔV adalah perubahan tegangan masukan ROIC (V). Integrasi ideal: |ΔV| = Q/C<sub>int</sub>; tanda bergantung pada polaritas rangkaian.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Foton terserap menghasilkan pasangan pembawa yang dikumpulkan medan bias; efisiensi bergantung pada bahan dan panjang gelombang. 2) Tiap piksel terhubung ke masukan ROIC melalui satu bump indium. Muatan terkumpul selama t<sub>int</sub>, lalu dibaca pemilih piksel. 3) Hitung respons ideal dengan Q = Ne dan |ΔV| = Q/C<sub>int</sub>. Derau, arus gelap, kapasitansi parasit, dan variasi respons memengaruhi hasil nyata; gunakan kalibrasi dasar.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 10.000 elektron dan C<sub>int</sub> = 20 fF, Q = 10.000 × 1,602 × 10⁻¹⁹ C = 1,602 × 10⁻¹⁵ C, sehingga |ΔV| = Q/C<sub>int</sub> = 0,0801 V, atau sekitar 80 mV (model ideal). Latihan meniru: Hitung |ΔV| untuk 5.000 elektron pada C<sub>int</sub> = 10 fF. Latihan mengubah: Jelaskan akibat satu bump terbuka pada pembacaan piksel terkait dan bedakan dari perubahan respons seluruh larik.</p>
<h4>Batas Cakupan</h4><p>Mencakup detektor, sambungan hibrida, pembacaan CMOS, dan kalibrasi; mengecualikan optika serta pemrosesan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan konversi foton ke muatan dengan pembacaan CMOS untuk kalibrasi fotometri digital.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 9, §9.1–9.5; Pierre Léna dkk., <em>Observational Astrophysics</em>, edisi ke-3 (2012), Bab 7, §7.3.</p>
</details>
<details>
<summary><h3>C. Pembacaan Non-Destruktif: Sample-Up-The-Ramp (SUTR) dan Fowler Sampling</h3></summary>
<p><strong>Catatan:</strong> Detektor inframerah HgCdTe dan InSb dapat dibaca berulang tanpa memindahkan muatan; penggabungan sampel menekan derau baca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Estimasi akumulasi muatan dari pembacaan berulang dan pemilihan sampling dengan derau efektif lebih kecil.</p>
<h4>Poin bahasan</h4><p>Pembacaan nondestruktif mempertahankan muatan. SUTR memakai kemiringan ramp; Fowler merata-ratakan sampel awal dan akhir. Manfaat dibatasi derau baca/foton, korelasi sampel, dan waktu baca.</p>
<h4>Definisi &amp; notasi</h4><p>V<sub>i</sub>: tegangan sampel ke-i (V); t<sub>i</sub>: waktunya (s); Q: muatan (e⁻). σ<sub>r</sub>: derau baca satu sampel (e⁻ rms); N: sampel per kelompok Fowler; n: sampel SUTR. Kemiringan ramp ialah laju akumulasi (e⁻ s⁻¹).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil sampel tanpa reset selama integrasi, catat waktu, lalu konversi tegangan ke elektron dengan kalibrasi gain detektor. 2) SUTR: untuk jarak sama Δt dan derau independen, pasang Q<sub>i</sub>=a+bt; pada rentang T=(n−1)Δt, σ<sub>Q</sub>=σ<sub>r</sub>√[12(n−1)/(n(n+1))]. 3) Fowler: selisih rerata N sampel akhir dan awal; untuk derau independen, σ<sub>F</sub>=σ<sub>r</sub>√(2/N). Periksa saturasi, drift, dan derau foton saat memilih N atau n.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σ<sub>r</sub>=15 e⁻ rms dan N=4, σ<sub>F</sub>=15√(2/4)=10,6 e⁻ rms, dibanding 21,2 e⁻ untuk dua pembacaan tunggal. Asumsi: sampel independen; derau foton tak tercakup. Latihan meniru: σ<sub>r</sub>=12 e⁻, N=9; hitung σ<sub>F</sub> (e⁻ rms). Latihan mengubah: Mengapa korelasi derau antarsampel mengurangi keuntungan menambah sampel Fowler?</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika pembacaan detektor, kalibrasi gain dasar, dan estimasi muatan; bukan optika teleskop, rig astrofotografi, spektroskopi, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi bahasan derau baca dan kalibrasi CMOS/CCD dengan strategi akuisisi inframerah.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 9, §§9.1–9.5; Pierre Léna dkk., <em>Observational Astrophysics</em>, edisi ke-3 (2012), Bab 7, §7.3.</p>
</details>
<details>
<summary><h3>D. Efek Persistence (Memori Citra) dan Kalibrasi Non-Linearitas Detektor IR</h3></summary>
<p><strong>Catatan:</strong> Muatan perangkap pascapaparan kuat menimbulkan persistence; kapasitor piksel dapat merespons non-linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami persistence pascasaturasi dan koreksi non-linearitas detektor untuk fotometri IR.</p>
<h4>Poin bahasan</h4><p>Muatan perangkap dan jejak tertunda; respons tegangan piksel; kalibrasi dan inversi polinomial.</p>
<h4>Definisi &amp; notasi</h4><p>Q: muatan foto (elektron); V: tegangan keluaran (volt); V₀: offset; x = V − V₀: sinyal terkoreksi. Koefisien a₁, a₂, a₃ menyatakan respons linear, kuadrat, kubik: x = a₁Q + a₂Q² + a₃Q³. Persistence ialah sinyal sisa akibat paparan sebelumnya; peluruhan bergantung pada populasi dan waktu pelepasan perangkap.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil paparan datar bertingkat, termasuk terang; ukur x terhadap Q rujukan tanpa saturasi. 2) Fit x = a₁Q + a₂Q² + a₃Q³ pada rentang terkalibrasi. Cari Q dari persamaan atau polinomial invers hasil fit; jangan ekstrapolasi. 3) Setelah paparan kuat, ukur bingkai gelap berurutan pada jeda tercatat. Catat sinyal sisa terhadap waktu, tandai piksel terdampak, lalu tunda pengamatan atau gunakan model persistence tervalidasi.</p>
<h4>Contoh &amp; latihan</h4><p>Jika x dinormalisasi terhadap 10.000 elektron dan x = q + 0,02q², dengan q = Q/10.000, maka Q = 10.000 elektron memberi x = 1,02. Inversi memberi q = 1, sehingga muatan terkoreksi tetap 10.000 elektron. Latihan meniru: Dengan x = q + 0,01q² dan q = 2, hitung x serta Q jika satu unit q setara 8.000 elektron. Latihan mengubah: Mengapa koreksi polinomial tidak menghapus persistence dari paparan sebelumnya? Usulkan pengukuran untuk memetakannya.</p>
<h4>Batas Cakupan</h4><p>Fisika piksel, kalibrasi dasar, dampak fotometri; tanpa optika teleskop atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi koreksi offset dan respons piksel sebelum hitungan digital digunakan untuk fotometri.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 9, §9.1–9.5; Pierre Léna dkk., <em>Observational Astrophysics</em>, edisi ke-3 (2012), Bab 7, §7.3.</p>
</details>
<details>
<summary><h3>E. Pendinginan Kriogenik Ekstrem dan Perisai Termal Latar Instrumen</h3></summary>
<p><strong>Catatan:</strong> Pendinginan dan perisai menekan emisi inframerah kamera, mengurangi latar dan sinyal semu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menekan emisi termal detektor InSb dan HgCdTe agar latar inframerah-dekat rendah.</p>
<h4>Poin bahasan</h4><p>Emisi bergantung pada suhu dan emisivitas. Perisai dingin menghalangi bagian hangat, tetapi bukaan/celah tetap menjadi jalur radiasi. Hitung beban panas dan kestabilan suhu.</p>
<h4>Definisi &amp; notasi</h4><p>T: suhu termodinamik (K); ε: emisivitas (0–1); λ: panjang gelombang (m); B<sub>λ</sub>(T): radiansi spektral benda hitam; Ω: sudut ruang (sr). Perisai mengurangi faktor pandang ke permukaan hangat, bukan emisinya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hukum Planck: B<sub>λ</sub>(T) = (2hc<sup>2</sup>/λ<sup>5</sup>)/[exp(hc/(λkT)) − 1]. Bandingkan radiansi pada suhu dan panjang gelombang sama; h dan k ialah konstanta Planck dan Boltzmann, c laju cahaya. 2) Estimasi latar permukaan dengan εB<sub>λ</sub>(T); perhitungkan luas, Ω, transmisi optik, dan respons spektral detektor untuk memperoleh fluks di bidang fokus. 3) Pasang perisai dingin beremisivitas rendah antara bidang fokus dan badan hangat. Ukur suhu bertahap, periksa kebocoran bukaan, lalu bandingkan latar gelap saat operasi dengan kondisi perisai berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Hukum Wien: λ<sub>maks</sub> ≈ 2898 μm·K/T. Badan kamera 300 K berpuncak sekitar 9,66 μm; perisai 77 K sekitar 37,6 μm. Pendinginan menggeser puncak menjauhi inframerah-dekat, tetapi radiansi pada panjang gelombang pengamatan tetap perlu dihitung dengan hukum Planck. Latihan meniru: hitung λ<sub>maks</sub> perisai 100 K menggunakan konstanta Wien tersebut. Latihan mengubah: jelaskan mengapa celah yang memberi detektor pandangan langsung ke badan 300 K dapat menaikkan latar meski perisai dingin.</p>
<h4>Batas Cakupan</h4><p>Mencakup pendinginan, emisi kamera, perisai, dan kalibrasi; mengecualikan optika, spektroskopi, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Mendukung kalibrasi gelap dan fotometri digital akurat pada detektor inframerah-dekat.</p>
<p><strong>Sumber:</strong> Ian S. McLean, <em>Electronic Imaging in Astronomy</em>, edisi ke-2 (2008), Bab 9, §§9.1–9.5; Pierre Léna dkk., <em>Observational Astrophysics</em>, edisi ke-3 (2012), Bab 7, §7.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Cacat Kosmetik, Sinar Kosmik, dan Artifak Fisik Detektor</h2></summary>
<p><strong>Catatan:</strong> Bab 16 membahas cacat kosmetik, sinar kosmik, dan artifak fisik detektor.</p>
<details>
<summary><h3>A. Piksel Mati, Piksel Panas, dan Peta Piksel Cacat (Bad Pixel Map)</h3></summary>
<p><strong>Catatan:</strong> Pisahkan cacat permanen dari sinyal langit, noise baca, dan kejadian sesaat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Identifikasi piksel cacat melalui kalibrasi, lalu kecualikan koordinatnya dari fotometri.</p>
<h4>Poin bahasan</h4><p>Piksel mati berrespons rendah/tak terbaca; piksel panas berarus gelap berlebih; piksel bocor bersinyal abnormal. Cacat berbeda antar-detektor. Peta menandai lokasi tetap, bukan memulihkan informasi.</p>
<h4>Definisi &amp; notasi</h4><p>Pada piksel (i,j), F<sub>ij</sub> adalah respons medan rata setelah koreksi bias (ADU), g gain (e<sup>−</sup>/ADU), dan D<sub>ij</sub> laju arus gelap (e<sup>−</sup>/s). M<sub>ij</sub>=1 menandai cacat; M<sub>ij</sub>=0 lolos. Ambang mengikuti kalibrasi dan kebutuhan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil beberapa citra gelap pada suhu dan waktu sesuai; koreksi bias, lalu hitung D<sub>ij</sub>=g(B<sub>ij</sub>−B<sub>0,ij</sub>)/t (B: sinyal gelap; B<sub>0</sub>: bias). 2) Koreksi bias dan gelap pada citra medan rata; bandingkan F<sub>ij</sub> dengan median piksel sehat. Respons amat rendah: mati; arus gelap berlebih/tak stabil: panas/bocor. 3) Gabungkan uji dalam masker biner seukuran sensor; simpan koordinat (baris, kolom), kelas, ambang, suhu, paparan, dan versi kalibrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan gain 2 e<sup>−</sup>/ADU, waktu gelap 10 s, dan selisih 41 ADU, lajunya 2×41/10=8,2 e<sup>−</sup>/s. Median sehat 0,2 e<sup>−</sup>/s; jika ambang &gt;5 e<sup>−</sup>/s, tandai piksel panas. Latihan meniru: Gain 1,5 e<sup>−</sup>/ADU, selisih 30 ADU, paparan 15 s. Hitung laju gelap dan uji terhadap ambang 2 e<sup>−</sup>/s. Latihan mengubah: Mengapa ambang respons medan rata perlu disesuaikan saat noise dan distribusi respons sensor berubah?</p>
<h4>Batas Cakupan</h4><p>Mencakup detektor CCD/CMOS, kalibrasi dasar, dan masker untuk fotometri digital.</p>
<h4>Keterkaitan</h4><p>Masker melengkapi koreksi bias, arus gelap, dan medan rata sebelum fotometri.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 7, §§7.1.5, 7.1.7, 7.1.9, dan Bab 8; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §§4.1–4.2.</p>
</details>
<details>
<summary><h3>B. Jejak Sinar Kosmik dan Peluruhan Radioaktif Jendela Optik</h3></summary>
<p><strong>Catatan:</strong> Partikel silikon meninggalkan muatan; peluruhan dekat jendela optik dapat meniru jejak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan muatan partikel CCD/CMOS dan membedakannya dari foton.</p>
<h4>Poin bahasan</h4><p>Muon kosmik dan proton sekunder mengionisasi silikon, membentuk piksel terang atau jejak. Muatan bergantung pada panjang lintasan aktif, daya henti, dan pembagian antarpiksel. Peluruhan dekat sensor menghasilkan partikel atau foton yang berinteraksi di sensor. Kejadian sporadis berbeda dari piksel panas tetap dan bukan bukti sumber langit.</p>
<h4>Definisi &amp; notasi</h4><p>E<sub>dep</sub> = energi terdeposit di silikon (eV); w = energi pembentukan pasangan elektron–lubang (≈3,6 eV pada silikon); N<sub>e</sub> = jumlah elektron terkumpul; Q = muatan total (C), Q = eN<sub>e</sub>; e = 1,602 × 10<sup>−19</sup> C; g = gain konversi (elektron/ADU). ADU = hitungan digital kamera.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika seluruh muatan terkumpul, N<sub>e</sub> = E<sub>dep</sub>/w; nilai nyata dipengaruhi geometri lintasan, kehilangan muatan, dan respons sensor. 2) Periksa frame mentah serta bias/dark. Kejadian partikel biasanya melonjak pada satu atau beberapa piksel; cacat tetap berulang di koordinat sensor. 3) Catat posisi, ukuran gugus, dan amplitudo dalam ADU; konversikan ke elektron jika gain diketahui. Tandai kejadian sporadis saat fotometri, bukan sebagai sinyal sumber.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh ideal: deposisi 100 keV seluruhnya membentuk pasangan: N<sub>e</sub> = 100.000/3,6 ≈ 27.800 elektron. Dengan gain 2 elektron/ADU, sinyal sekitar 13.900 ADU, sebelum batas sumur penuh, konversi, dan pembagian muatan. Ini estimasi, bukan amplitudo universal sinar kosmik. Latihan meniru: untuk deposisi 50 keV, hitung pasangan elektron–lubang dengan w = 3,6 eV. Latihan mengubah: jelaskan mengapa piksel terang pada satu frame saja belum membuktikan sumber langit.</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika sensor dan kalibrasi dasar; mengecualikan optika, spektroskopi, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Hubungkan kejadian sporadis dengan piksel panas, noise baca, dan fluks digital.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em>, SPIE Press, 2001, Bab 7 (§7.1.5, §7.1.7, §7.1.9) dan Bab 8; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2, Cambridge University Press, 2006, Bab 4 (§4.1–4.2).</p>
</details>
<details>
<summary><h3>C. Residual Bulk Image (RBI) dan Efek Memori pada CCD Deep-Depletion</h3></summary>
<p><strong>Catatan:</strong> RBI adalah sinyal tertunda akibat muatan terperangkap setelah iluminasi kuat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami asal, peluruhan, dan pengukuran RBI untuk mengenali sinyal sisa.</p>
<h4>Poin bahasan</h4><p>Foton dalam deplesi tebal menghasilkan pembawa yang dapat terperangkap cacat. Perangkap bulk dan antarmuka belakang melepas muatan dengan waktu beragam, membentuk jejak temporal-spasial. Uji memakai urutan iluminasi, jeda, dan frame gelap.</p>
<h4>Definisi &amp; notasi</h4><p>Q₀ ialah muatan awal (e⁻); τ konstanta waktu pelepasan (s); t_d jeda dari sumber terang ke uji (s); T lama eksposur uji (s). Model satu perangkap: R(t)=(Q₀/τ)exp(−t/τ), dalam e⁻ s⁻¹. Karena τ beragam, model ini pendekatan, bukan hukum universal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Stabilkan suhu dan pengaturan baca; ambil frame gelap dasar, lalu terangi CCD deep-depletion tanpa mengubah kondisi. 2) Setelah jeda t_d, ambil frame gelap selama T. Model satu τ memberi Q_RBI=Q₀[exp(−t_d/τ)−exp(−(t_d+T)/τ)]. 3) Ulangi untuk beberapa jeda dan eksposur; kurangi gelap dasar, ukur sinyal di wilayah terang, bandingkan amplitudo dan peluruhan. Satu τ tak mewakili semua perangkap.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Q₀=10.000 e⁻, τ=20 s, t_d=10 s, dan T=10 s, Q_RBI=10.000[exp(−0,5)−exp(−1)]=≈2.387 e⁻. Ini prediksi model, bukan nilai baku; kalibrasi perlu suhu dan riwayat iluminasi sama. Latihan meniru: Untuk Q₀=8.000 e⁻, τ=12 s, t_d=6 s, dan T=6 s, hitung Q_RBI. Latihan mengubah: Jelaskan dampak jeda lebih panjang pada RBI terukur dan perlunya frame gelap dasar.</p>
<h4>Batas Cakupan</h4><p>Mencakup fisika sensor, uji, kalibrasi, dan dampak RBI; bukan pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Melengkapi cacat piksel dan arus gelap: pencahayaan meninggalkan sinyal sisa bergantung waktu.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 7, §§7.1.5, 7.1.7, 7.1.9, dan Bab 8; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §§4.1–4.2.</p>
</details>
<details>
<summary><h3>D. Crosstalk Antar-Kanal pada Sensor Multi-Port dan Multi-Amplifier</h3></summary>
<p><strong>Catatan:</strong> Kopling kapasitif menyalin sinyal terang ke kanal tetangga, menghasilkan bintang hantu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan asal, pengukuran, dan koreksi crosstalk; mengecualikan cacat optik serta pemrosesan lanjut.</p>
<h4>Poin bahasan</h4><p>Kopling melalui kapasitansi parasit. Tanda dan besar artefak bergantung pada polaritas, arsitektur, kanal, tingkat sinyal, waktu sampling, dan konfigurasi. Karakterisasi memakai citra uji; koreksi hanya berlaku pada rentang terukur.</p>
<h4>Definisi &amp; notasi</h4><p>S<sub>j</sub>: sinyal sumber kanal j (elektron); G<sub>i</sub>: penguatan kanal i (elektron/ADU); D<sub>i</sub>: bacaan kanal i (ADU). k<sub>ij</sub>: koefisien tak berdimensi, fraksi sinyal j pada kanal i; tandanya menunjukkan polaritas relatif. C<sub>x</sub>: kapasitansi kopling parasit; C<sub>in</sub>: kapasitansi efektif masukan kanal korban (farad).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Model: D<sub>i</sub> = B<sub>i</sub> + S<sub>i</sub>/G<sub>i</sub> + k<sub>ij</sub>S<sub>j</sub>/G<sub>i</sub>, dengan B<sub>i</sub> sebagai bias. Ini pendekatan, bukan pengganti pengukuran. 2) Perkiraan pembagi muatan: |k<sub>ij</sub>| ≈ C<sub>x</sub>/(C<sub>in</sub>+C<sub>x</sub>). Nilai aktual dipengaruhi geometri, impedansi, dan waktu sampling. 3) Ambil citra gelap, lalu terangi kanal j. Koreksi bias, regresikan bacaan kanal i terhadap S<sub>j</sub> pada beberapa tingkat, dan catat k<sub>ij</sub> tiap pasangan. Verifikasi pada tingkat serta arah pembacaan lain sebelum mengurangkan kontribusi terukur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: S<sub>j</sub> = 40.000 e⁻ dan k<sub>ij</sub> = 0,002 menghasilkan 80 e⁻ semu. Pada G<sub>i</sub> = 2 e⁻/ADU, artefaknya 40 ADU. Koefisien ini asumsi, bukan spesifikasi sensor. Latihan meniru: Untuk S<sub>j</sub> = 25.000 e⁻, k<sub>ij</sub> = 0,0015, dan G<sub>i</sub> = 1,5 e⁻/ADU, hitung sinyal hantu dalam e⁻ dan ADU. Latihan mengubah: Mengapa koefisien terukur pada satu tingkat sinyal atau konfigurasi belum tentu berlaku bagi kanal dan konfigurasi lain?</p>
<h4>Batas Cakupan</h4><p>Mencakup kalibrasi fotometri digital; mengecualikan optika teleskop, spektroskopi, stacking, dan pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Crosstalk mengubah fluks terukur; bedakan dari bias dan respons kanal.</p>
<p><strong>Sumber:</strong> Janesick, James R. (2001), <em>Scientific Charge-Coupled Devices</em>, SPIE Press, Bab 7 §§7.1.5, 7.1.7, 7.1.9 dan Bab 8; Howell, Steve B. (2006), <em>Handbook of CCD Astronomy</em>, edisi ke-2, Cambridge University Press, Bab 4 §§4.1–4.2.</p>
</details>
<details>
<summary><h3>E. Vinyet Mekanis Rumah Shutter, Jendela Kamera, dan Roda Filter</h3></summary>
<p><strong>Catatan:</strong> Bukaan kecil memotong berkas sudut sensor, meredupkan tepi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan bukaan minimum agar kerucut f/N mencakup sensor.</p>
<h4>Poin bahasan</h4><p>Jarak bidang pembatas menentukan pelebaran berkas; sudut sensor terjauh membatasi bukaan. Bukaan lingkaran dan persegi panjang berbeda. Margin mengakomodasi toleransi, bukan menggantikan perhitungan.</p>
<h4>Definisi &amp; notasi</h4><p>W dan H ialah lebar dan tinggi sensor aktif (mm); a=W/2 dan b=H/2 ialah setengah dimensinya; z ialah jarak bidang pembatas dari sensor (mm); N ialah bilangan f; r<sub>c</sub>=√(a²+b²) ialah jarak sudut dari pusat. Secara paraaksial, jari-jari kerucut bertambah z/(2N). D<sub>bebas</sub> ialah diameter bukaan lingkaran yang tak menghalangi berkas.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur W, H, dan z dari sensor ke bidang tersempit pada rumah shutter, jendela, atau roda filter. 2) Hitung r<sub>c</sub>=√[(W/2)²+(H/2)²]; untuk bukaan lingkaran berpusat pada sumbu, D<sub>bebas</sub> ≥ 2r<sub>c</sub>+z/N. 3) Untuk bukaan persegi panjang sejajar sensor: W<sub>b</sub> ≥ W+z/N dan H<sub>b</sub> ≥ H+z/N. Tambahkan margin toleransi dan periksa tiap bidang pembatas.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor 13,2 × 8,8 mm berjarak 10 mm dari bidang pembatas pada f/4. r<sub>c</sub>=√(6,6²+4,4²)=7,93 mm; D<sub>bebas</sub> ≥ 2(7,93)+10/4=18,36 mm. Pilih bukaan nominal sekurangnya 18,4 mm sebelum margin toleransi. Ini pendekatan geometri paraaksial. Latihan meniru: Sensor 22 × 15 mm, z=8 mm, f/5. Hitung diameter minimum bukaan lingkaran. Latihan mengubah: Jika jendela tak dapat diperbesar, jelaskan dampak memperpendek z pada risiko pemotongan sudut.</p>
<h4>Batas Cakupan</h4><p>Mencakup ukuran bukaan dekat sensor; bukan rancangan optika, instrumen, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Pemotongan berkas meredupkan tepi; bedakan dari respons piksel pada kalibrasi dan fotometri.</p>
<p><strong>Sumber:</strong> James R. Janesick, <em>Scientific Charge-Coupled Devices</em> (2001), Bab 7, §§7.1.5, 7.1.7, 7.1.9, dan Bab 8; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §§4.1–4.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Dasar Fotometri Digital: Persamaan SNR dan Anggaran Kesalahan</h2></summary>
<p><strong>Catatan:</strong> Bab 17 membahas dasar fotometri digital: persamaan snr dan anggaran kesalahan.</p>
<details>
<summary><h3>A. Persamaan Lengkap CCD Signal-to-Noise Ratio (Merline-Howell)</h3></summary>
<p><strong>Catatan:</strong> SNR apertur satu eksposur, mencakup derau bintang, langit, gelap, dan baca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sinyal bintang relatif terhadap total ketidakpastian derau apertur.</p>
<h4>Poin bahasan</h4><p>Foton bintang/langit, derau Poisson, arus gelap, dan derau baca.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>*</sub> = sinyal bintang bersih (e<sup>−</sup>); n<sub>pix</sub> = jumlah piksel; N<sub>sky</sub> = sinyal langit per piksel (e<sup>−</sup>); i<sub>dark</sub> = arus gelap (e<sup>−</sup>/piksel/detik); t = waktu eksposur (detik); N<sub>dark</sub> = i<sub>dark</sub>t (e<sup>−</sup>/piksel); R = derau baca RMS (e<sup>−</sup>/piksel). SNR tak bersatuan; gunakan elektron, bukan ADU.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur N<sub>*</sub> setelah pengurangan latar; tentukan parameter lain pada detektor dan eksposur yang sama. 2) σ<sup>2</sup> = N<sub>*</sub> + n<sub>pix</sub>(N<sub>sky</sub> + N<sub>dark</sub> + R<sup>2</sup>). Varians Poisson sama dengan hitungan elektron; derau baca menyumbang R<sup>2</sup> per piksel. 3) SNR = N<sub>*</sub>/σ. Konversikan ADU memakai gain (e<sup>−</sup>/ADU); kuadratkan derau baca sebelum dikalikan jumlah piksel.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N<sub>*</sub> = 10.000 e<sup>−</sup>, n<sub>pix</sub> = 25, N<sub>sky</sub> = 100 e<sup>−</sup>/piksel, i<sub>dark</sub>t = 2 e<sup>−</sup>/piksel, dan R = 5 e<sup>−</sup>/piksel: varians = 10.000 + 25(100 + 2 + 25) = 13.175 e<sup>−</sup><sup>2</sup>; σ ≈ 114,8 e<sup>−</sup>; SNR ≈ 87,1. Latihan meniru: Hitung SNR untuk 6.000 e<sup>−</sup>, 16 piksel, langit 80 e<sup>−</sup>/piksel, gelap 1 e<sup>−</sup>/piksel, dan R = 4 e<sup>−</sup>/piksel. Latihan mengubah: Jelaskan dampak memperbesar apertur hingga lebih banyak piksel langit dan derau baca terhitung.</p>
<h4>Batas Cakupan</h4><p>Mencakup derau CCD/CMOS dan fotometri digital; mengecualikan optika, spektroskopi, stacking.</p>
<h4>Keterkaitan</h4><p>Dasar menilai ketidakpastian fluks serta membandingkan apertur dalam fotometri digital.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4 §4.3 dan Bab 5 §§5.1–5.2; Brian D. Warner, <em>A Practical Guide to Lightcurve Photometry and Analysis</em>, edisi ke-2 (2006), Bab 3 dan Bab 5.</p>
</details>
<details>
<summary><h3>B. Fotometri Apertur Melingkar: Jejari Apertur Target dan Anulus Langit</h3></summary>
<p><strong>Catatan:</strong> Jejari apertur menyeimbangkan cahaya terkumpul dan derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih apertur dan anulus langit untuk mengukur fluks serta SNR andal.</p>
<h4>Poin bahasan</h4><p>Kurva pertumbuhan, FWHM, fraksi cahaya tertangkap. Apertur kecil mengurangi derau, tetapi kehilangan fluks; mulai dari 1,5–2 FWHM. Anulus mengukur latar lokal; hindari bintang lain dan sayap target.</p>
<h4>Definisi &amp; notasi</h4><p>rₐ: jejari apertur; rᵢ, rₒ: jejari dalam dan luar anulus (piksel); FWHM: lebar profil pada setengah tinggi maksimum (piksel); nₐ, nₛ: jumlah piksel apertur dan langit valid; C: hitungan elektron bersih bintang; B: hitungan elektron langit per piksel; R: derau baca (elektron/piksel). FWHM bergantung pada profil citra, bukan ukuran piksel.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan pusat dan FWHM; mulai rₐ ≈ 1,5–2 FWHM, lalu uji beberapa jejari. Untuk profil Gaussian, f = 1 − exp[−rₐ²/(2σ²)], dengan FWHM = 2,355σ. 2) Hitung nₐ, nₛ; estimasikan langit b̄ dengan median anulus setelah menolak piksel bintang. Hitung C = Σₐxᵢ − nₐb̄; pilih anulus jauh dari sayap, tetapi mewakili latar sekitar. 3) Perkirakan SNR ≈ C / √[C + nₐ(B + R²) + nₐ²(B + R²)/nₛ]. Bandingkan SNR, kestabilan, dan kehilangan fluks; pilih kompromi terukur.</p>
<h4>Contoh &amp; latihan</h4><p>FWHM = 3,0 piksel memberi jejari awal 1,5 FWHM = 4,5 piksel. Untuk Gaussian ideal, σ = 3/2,355 ≈ 1,27 piksel; fraksi fluks ≈ 1 − exp[−4,5²/(2 × 1,27²)] ≈ 99,8%. Latar, piksel cacat, dan galat pusat belum diperhitungkan; uji SNR dari data. Latihan meniru: FWHM 2,8 piksel. Hitung jejari awal pada 1,5 FWHM dan luas apertur πrₐ² dalam piksel persegi. Latihan mengubah: Saat bintang makin redup dan latar meningkat, mengapa jejari lebih kecil dapat menaikkan SNR meski sebagian fluks terlewat?</p>
<h4>Batas Cakupan</h4><p>Mencakup fotometri apertur digital; tidak membahas optika, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Fluks apertur mendukung perhitungan SNR serta anggaran kesalahan pada bab ini.</p>
<p><strong>Sumber:</strong> Howell, Steve B. (2006), Handbook of CCD Astronomy, edisi ke-2, Bab 4 §4.3 dan Bab 5 §§5.1–5.2; Warner, Brian D. (2006), A Practical Guide to Lightcurve Photometry and Analysis, edisi ke-2, Bab 3 dan Bab 5.</p>
</details>
<details>
<summary><h3>C. Konversi SNR ke Ketidakpastian Magnitudo (σ_m ≈ 1,0857 / SNR)</h3></summary>
<p><strong>Catatan:</strong> Mengubah galat relatif fluks menjadi galat magnitudo, dengan asumsi galat kecil dan propagasi orde pertama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir presisi fotometri dalam mag atau mmag dari SNR citra CCD/CMOS.</p>
<h4>Poin bahasan</h4><p>Makna SNR, asal konstanta 1,0857 dari skala Pogson, konversi mmag, dan penerapan pada fluks terkalibrasi serta derau.</p>
<h4>Definisi &amp; notasi</h4><p>SNR = F/σ_F: rasio tak berdimensi fluks bersih F terhadap ketidakpastian baku σ_F; satuan fluks (elektron atau ADU) harus konsisten. σ_m ialah ketidakpastian baku magnitudo (mag); 1 mmag = 0,001 mag. SNR tinggi berarti galat relatif fluks dan σ_m lebih kecil, bukan magnitudo objek berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Magnitudo Pogson m = −2,5 log₁₀ F; untuk galat kecil, |dm| = (2,5/ln 10)|dF|/F. 2) Hitung SNR = fluks bersih/ketidakpastian total, mencakup derau foton, baca, dan latar sesuai model. 3) σ_m = (2,5/ln 10)/SNR ≈ 1,0857/SNR mag; σ_m ≈ 1085,7/SNR mmag. Ini galat satu pengukuran, bukan otomatis galat diferensial dua bintang.</p>
<h4>Contoh &amp; latihan</h4><p>F = 10.000 elektron dan σ_F = 100 elektron memberi SNR = 100. σ_m = 1,0857/100 = 0,010857 mag = 10,857 mmag (≈ 10,86 mmag). Ini ketidakpastian baku; pembulatan mengikuti ketelitian data. Latihan meniru: Fluks bersih 25.000 elektron, ketidakpastian 125 elektron. Hitung SNR dan σ_m dalam mag serta mmag. Latihan mengubah: Mengapa pengurangan derau latar yang menaikkan SNR memperkecil σ_m, tetapi tidak menghapus galat sistematis kalibrasi?</p>
<h4>Batas Cakupan</h4><p>Mencakup konversi SNR dan ketidakpastian fotometri CCD/CMOS serta kalibrasi dasar; bukan optika teleskop, rig astrofotografi, spektroskopi, stacking, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Memakai SNR dari persamaan SNR dan anggaran kesalahan detektor untuk menilai presisi fotometri digital.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4 §4.3 dan Bab 5 §§5.1–5.2; Brian D. Warner, <em>A Practical Guide to Lightcurve Photometry and Analysis</em>, edisi ke-2 (2006), Bab 3 dan Bab 5.</p>
</details>
<details>
<summary><h3>D. Batas Kesalahan Sintilasi Atmosfer pada Bintang Terang</h3></summary>
<p><strong>Catatan:</strong> Sintilasi membatasi presisi bintang terang saat derau foton dan baca rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai dominasi sintilasi serta pengaruh apertur, massa udara, ketinggian, dan lama paparan.</p>
<h4>Poin bahasan</h4><p>Sintilasi ialah fluktuasi intensitas atmosfer selama paparan, bukan derau elektronik CCD/CMOS. Estimasi bergantung pada kondisi pengamatan dan apertur; bandingkan dengan derau instrumental pada fluks sama. Paparan lebih lama dan apertur lebih besar umumnya menguranginya.</p>
<h4>Definisi &amp; notasi</h4><p>σ<sub>scint</sub>: RMS fraksional sintilasi (tak berdimensi); D: diameter apertur (cm); X: massa udara (tak berdimensi); h: ketinggian lokasi (m); t: paparan (s); h<sub>0</sub> ≈ 8000 m: skala tinggi atmosfer; σ<sub>m,scint</sub>: RMS magnitudo. Rumus empiris hanya perkiraan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Perkirakan σ<sub>scint</sub> ≈ 0,09 D<sup>−2/3</sup> X<sup>7/4</sup> exp(−h/h<sub>0</sub>)(2t)<sup>−1/2</sup>; gunakan satuan di atas. 2) Konversi: σ<sub>m,scint</sub> ≈ 1,0857σ<sub>scint</sub>. Hitung derau foton dan baca dari elektron, gain, serta RMS baca; jumlahkan kuadrat besaran independen, lalu akarkan. 3) Sintilasi dominan jika σ<sub>scint</sub> &gt; σ<sub>inst</sub> (RMS fraksional gabungan foton dan baca); jika setara, keduanya sama penting. Sertakan galat kalibrasi bila relevan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: D = 20 cm, X = 1,2, h = 2000 m, t = 10 s menghasilkan σ<sub>scint</sub> ≈ 0,00293 (0,293%) atau σ<sub>m,scint</sub> ≈ 0,00318 mag. Pada σ<sub>inst</sub> = 0,0010, sintilasi dominan. Latihan meniru: Hitung σ<sub>scint</sub> untuk D = 30 cm, X = 1,5, h = 1000 m, t = 20 s; bandingkan dengan σ<sub>inst</sub> = 0,001. Latihan mengubah: Jelaskan dampak kenaikan X atau penggandaan t jika parameter lain tetap.</p>
<h4>Batas Cakupan</h4><p>Estimasi sintilasi dan fotometri CCD/CMOS; bukan rancangan teleskop, spektroskopi, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Gabungkan persamaan SNR dan anggaran kesalahan untuk menilai presisi fotometri bintang terang.</p>
<p><strong>Sumber:</strong> Howell, Steve B. (2006), <em>Handbook of CCD Astronomy</em>, edisi ke-2, Bab 4 §4.3 dan Bab 5 §§5.1–5.2; Warner, Brian D. (2006), <em>A Practical Guide to Lightcurve Photometry and Analysis</em>, Bab 3 dan 5.</p>
</details>
<details>
<summary><h3>E. Strategi Waktu Eksposur dan Batas Linearitas agar Tidak Jenuh</h3></summary>
<p><strong>Catatan:</strong> Batas 70% FWC konservatif, bukan jaminan linearitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga piksel puncak bintang di bawah ambang linearitas aman.</p>
<h4>Poin bahasan</h4><p>Estimasi laju elektron puncak; bedakan FWC dan batas linearitas; hitung latar serta arus gelap; verifikasi citra uji, bukan ADU mentah.</p>
<h4>Definisi &amp; notasi</h4><p>t_exp: waktu eksposur (s); FWC: kapasitas sumur penuh (e⁻/piksel); f: fraksi batas aman (0,70); r_p: laju elektron bintang di piksel puncak (e⁻/s/piksel); r_l: laju latar langit dan arus gelap (e⁻/s/piksel); S_p: sinyal puncak (e⁻). Sesuaikan FWC dan batas linearitas dengan mode gain, suhu, dan setelan sensor.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Perkirakan r_p dari eksposur singkat yang belum jenuh: kurangi bias dan latar, konversi ADU ke elektron dengan gain (e⁻/ADU), lalu bagi sinyal puncak dengan waktu eksposur. 2) Hitung t_exp,maks = f × FWC / (r_p + r_l). Jika batas linear terukur lebih rendah daripada f × FWC, gunakan batas terukur sebagai pembilang dan sisakan margin. 3) Uji waktu terpilih: periksa piksel puncak terhadap ambang elektron, clipping, dan linearitas; kurangi waktu bila perlu. Ulangi jika latar atau setelan berubah.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan FWC = 50.000 e⁻/piksel, f = 0,70, r_p = 8.000 e⁻/s/piksel, dan r_l = 2.000 e⁻/s/piksel. Maka t_exp,maks = 0,70 × 50.000 / 10.000 = 3,5 s. Pada 3,5 s, piksel puncak mengumpulkan 35.000 e⁻, tepat 70% FWC; pilih waktu sedikit lebih pendek untuk margin. Latihan meniru: FWC 40.000 e⁻/piksel, f = 0,70, r_p = 5.000 dan r_l = 1.000 e⁻/s/piksel. Hitung t_exp,maks. Latihan mengubah: Jika respons mulai menyimpang dari linearitas pada 60% FWC, ambang mana yang dipakai dan mengapa?</p>
<h4>Batas Cakupan</h4><p>Mencakup CCD/CMOS dan fotometri digital; mengecualikan optika, spektroskopi, stacking, pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Menghubungkan anggaran sinyal dan derau dengan eksposur, SNR, serta kalibrasi dasar.</p>
<p><strong>Sumber:</strong> Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4 §4.3 dan Bab 5 §§5.1–5.2; Brian D. Warner, <em>A Practical Guide to Lightcurve Photometry and Analysis</em> (2006), Bab 3 dan Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Fotometri Diferensial, Kalibrasi Nol-Titik, dan Desain Misi Detektor</h2></summary>
<p><strong>Catatan:</strong> Bab 18 membahas fotometri diferensial, kalibrasi nol-titik, dan desain misi detektor.</p>
<details>
<summary><h3>A. Fotometri Diferensial dan Ensemble Bintang Pembanding</h3></summary>
<p><strong>Catatan:</strong> Citra sama membantu membatalkan perubahan transparansi melalui target dan bintang pembanding.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur perubahan kecerlangan relatif melalui rasio fluks target dan pembanding.</p>
<h4>Poin bahasan</h4><p>Ekstraksi fluks dan pengurangan latar CCD/CMOS; pembanding stabil tak jenuh; awan tipis; ensemble dan sebaran hasil.</p>
<h4>Definisi &amp; notasi</h4><p>F<sub>target</sub> dan F<sub>comp</sub> ialah fluks bersih (elektron atau ADU per eksposur) setelah pengurangan latar. Δm = m<sub>target</sub> − m<sub>comp</sub> = −2,5·log<sub>10</sub>(F<sub>target</sub>/F<sub>comp</sub>) dalam magnitudo; Δm positif berarti target lebih redup. Δm ensemble dapat berupa rata-rata berbobot selisih tiap pembanding.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pilih target dan pembanding pada citra/eksposur sama, tak jenuh, bersinyal memadai, dan stabil. 2) Ukur sinyal dalam aperture, taksir latar di wilayah sekitar bebas sumber, lalu hitung fluks bersih. 3) Hitung Δm tiap pembanding dan gabungkan yang stabil, misalnya dengan rata-rata berbobot. Transmisi T sama pada kedua fluks, sehingga rasio tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Fluks target 8.000 ADU dan pembanding 10.000 ADU memberi rasio 0,8 dan Δm = −2,5·log<sub>10</sub>(0,8) = +0,2423 mag; target lebih redup. Jika awan meneruskan 70% cahaya, fluks menjadi 5.600 dan 7.000 ADU; rasio 0,8 dan Δm tetap. Latihan meniru: F<sub>target</sub> = 6.000 ADU, F<sub>comp</sub> = 9.000 ADU; hitung Δm dan tentukan yang lebih redup. Latihan mengubah: Mengapa pembanding yang berubah intrinsik atau terkena awan berbeda merusak pembatalan transparansi?</p>
<h4>Batas Cakupan</h4><p>Mencakup fotometri CCD/CMOS dasar; tidak membahas optika, spektroskopi, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Kurva diferensial mendukung pembahasan kalibrasi nol-titik dan membedakan magnitudo relatif.</p>
<p><strong>Sumber:</strong> Brian D. Warner, <em>A Practical Guide to Lightcurve Photometry and Analysis</em> (2006), Bab 6–8; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 5, §5.1–5.3.</p>
</details>
<details>
<summary><h3>B. Koreksi Ekstingsi Atmosfer Orde Pertama dan Transformasi Warna Standar</h3></summary>
<p><strong>Catatan:</strong> Memisahkan ekstingsi massa udara dari respons warna instrumen terhadap standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir k′ dari massa udara dan menentukan T_BV menggunakan bintang standar.</p>
<h4>Poin bahasan</h4><p>Kemiringan magnitudo terhadap X memberi k′; transformasi warna menyelaraskan pita instrumen dan standar. Pengamatan satu malam membatasi dampak perubahan transparansi.</p>
<h4>Definisi &amp; notasi</h4><p>X ialah massa udara relatif; k′ koefisien ekstingsi orde pertama (mag per massa udara), biasanya positif; m_inst magnitudo instrumental setelah koreksi bias, gelap, dan flat-field; B−V indeks warna standar; T_BV koefisien transformasi warna sesuai persamaan dan sistem filter-detektor.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Amati standar pada beberapa X dengan fotometri apertur konsisten. Hitung m_inst=−2,5 log₁₀(F/t), dengan F fluks terkoreksi dan t waktu paparan. 2) Pasangkan m_inst−m_ref=Z+k′X; Z titik nol relatif. Kemiringan regresi memberi k′. Gunakan bintang dan pita yang sama; catat kondisi langit. 3) Setelah koreksi ekstingsi, cocokkan (B−V)_std=Z_BV+T_BV(b−v)_corr. Z_BV titik nol warna. Pilih standar dengan rentang warna memadai; evaluasi residu dan ketidakpastian.</p>
<h4>Contoh &amp; latihan</h4><p>Pada V, m_inst−m_ref berubah dari 0,12 mag pada X=1,00 menjadi 0,30 mag pada X=1,75. k′=(0,30−0,12)/(1,75−1,00)=0,24 mag per massa udara; beda terkoreksi ke X=0 ialah 0,12−0,24(1,00)=−0,12 mag. Nilai ini bukan universal. Latihan meniru: beda magnitudo 0,08 menjadi 0,26 mag saat X berubah 1,10 menjadi 1,85; hitung k′. Latihan mengubah: jelaskan dampak rentang warna standar sempit pada T_BV dan transformasi objek lebih merah.</p>
<h4>Batas Cakupan</h4><p>Mencakup kalibrasi dasar fotometri CCD/CMOS; bukan optika, spektroskopi, atau pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>k′ dan T_BV melengkapi koreksi citra serta titik nol untuk magnitudo standar.</p>
<p><strong>Sumber:</strong> Brian D. Warner, <em>A Practical Guide to Lightcurve Photometry and Analysis</em>, 2006, Bab 6–8; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2, 2006, Bab 5, §§5.1–5.3.</p>
</details>
<details>
<summary><h3>C. Anggaran Kalibrasi untuk Fotometri Presisi Milimagnitudo</h3></summary>
<p><strong>Catatan:</strong> Kendalikan galat piksel, nonlinieritas, dan sentroid untuk presisi milimagnitudo.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Susun anggaran galat kalibrasi, bandingkan fotometri relatif, lalu tekan galat.</p>
<h4>Poin bahasan</h4><p>Flat-field mengoreksi sensitivitas piksel, dengan batas dari iluminasi tak seragam dan derau master flat. Nonlinieritas mengubah hubungan hitungan elektron-fluks; sentroid mengubah bobot sinyal antar piksel. Gabungkan galat independen secara kuadratur, galat berkorelasi terpisah.</p>
<h4>Definisi &amp; notasi</h4><p>F = fluks terkoreksi (elektron); m = magnitudo; r = galat relatif fluks (pecahan/persen); σ = ketidakpastian baku; x,y = koordinat sentroid (piksel). Untuk r kecil, galat magnitudo (mmag) ≈ 1086r (r pecahan); residual flat-field 0,1% berarti r = 0,001, bukan 0,1 mag.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil bias/dark bila perlu dan flat pada tingkat sinyal aman. Gabungkan paparan konsisten, normalkan master flat ke rerata atau median, lalu bagi citra sains dengannya. Periksa residual respons dan derau area ukur; sasaran residual &lt; 0,1%. 2) Uji linearitas dengan membandingkan sinyal terkoreksi bias terhadap waktu paparan pada beberapa tingkat hitungan. Tetapkan rentang kerja sesuai anggaran, hindari saturasi, dan koreksi hanya memakai kurva terukur. 3) Ukur fluks dengan apertur dan latar konsisten; uji perubahan x,y fraksional memakai citra atau model respons piksel. Untuk komponen independen, hitung σ_total = √(σ_flat² + σ_nl² + σ_cent² + σ_lain²); konversi r_total ke mmag dengan 1086r_total.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk residual flat, nonlinieritas, dan sentroid independen 0,06%, 0,05%, dan 0,04%, r_total = √(0,06² + 0,05² + 0,04²)% = 0,0877%; galat magnitudo ≈ 1086 × 0,000877 = 0,95 mmag. Ketiganya memenuhi sasaran 1 mmag sebelum galat lain dihitung. Latihan meniru: Hitung r_total dan galat mmag untuk komponen independen 0,05%, 0,04%, dan 0,03%. Latihan mengubah: Mengapa flat halus belum menjamin koreksi sentroid subpiksel jika respons antar piksel berbeda?</p>
<h4>Batas Cakupan</h4><p>Detektor CCD/CMOS, kalibrasi dasar, fotometri; mengecualikan optika, spektroskopi, stacking, pemrosesan lanjutan.</p>
<h4>Keterkaitan</h4><p>Mengaitkan kalibrasi piksel, fotometri diferensial, dan penetapan nol-titik bab.</p>
<p><strong>Sumber:</strong> Brian D. Warner, A Practical Guide to Lightcurve Photometry and Analysis (2006), Bab 6–8; Steve B. Howell, Handbook of CCD Astronomy, edisi ke-2 (2006), Bab 5, §5.1–5.3.</p>
</details>
<details>
<summary><h3>D. Pemilihan Detektor Optimal Berdasarkan Misi (Eksoplanet, Okultasi, Survei)</h3></summary>
<p><strong>Catatan:</strong> Detektor optimal menyeimbangkan presisi, kecepatan, rentang sinyal, dan risiko kejenuhan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih CCD/CMOS sesuai karakteristik sensor, sinyal, dan skala waktu target.</p>
<h4>Poin bahasan</h4><p>Eksoplanet perlu fotometri relatif presisi dan stabil saat transit; okultasi perlu paparan singkat, read noise rendah, dan waktu rapat; survei mengutamakan cakupan, frame rate, dan rentang dinamis. Ukuran piksel memengaruhi sinyal per piksel, saturasi, dan jumlah piksel yang dijumlahkan.</p>
<h4>Definisi &amp; notasi</h4><p>FWC: kapasitas sumur penuh (e⁻/piksel); R: read noise (e⁻/baca); QE: fraksi foton menjadi elektron; f: frame rate (bingkai/s); p: ukuran piksel (µm); S: sinyal elektron per paparan; t: lama paparan (s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung sinyal: S = F × QE × t, dengan F laju foton pada piksel (foton/s). Jaga muatan di bawah FWC. 2) Untuk aperture n piksel: σ² = S + n(R² + B + D t), dengan B latar dan D arus gelap per piksel (e⁻ dan e⁻/s); abaikan suku tak berarti. 3) Bandingkan σ/S pada waktu total sama. Pilih f untuk menangkap perubahan target dan sesuaikan p dengan sampling tanpa mengorbankan sinyal per piksel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Transit menghasilkan 100.000 e⁻ pada aperture; FWC tiap piksel 60.000 e⁻. Jika terbagi rata pada 4 piksel, tiap piksel menerima 25.000 e⁻ dan tidak jenuh. Dengan R = 5 e⁻ per piksel serta latar dan arus gelap diabaikan, σ = √(100.000 + 4 × 25) ≈ 316 e⁻; galat relatif ≈ 0,316%. Ini batas ideal, bukan jaminan presisi akhir. Latihan meniru: Hitung galat relatif untuk sinyal 40.000 e⁻ pada 4 piksel dan R = 6 e⁻; abaikan latar dan arus gelap. Latihan mengubah: Jelaskan kompromi menaikkan frame rate untuk okultasi jika tiap pembacaan menambah read noise.</p>
<h4>Batas Cakupan</h4><p>Mencakup detektor dan fotometri digital; mengecualikan optika, spektroskopi, serta pemrosesan lanjut.</p>
<h4>Keterkaitan</h4><p>Mengaitkan pemilihan detektor dengan fotometri diferensial dan kalibrasi nol-titik sesuai misi.</p>
<p><strong>Sumber:</strong> Brian D. Warner, <em>A Practical Guide to Lightcurve Photometry and Analysis</em> (2006), Bab 6–8; Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 5, §5.1–5.3.</p>
</details>
<details>
<summary><h3>E. Menyusun Lembar Spesifikasi dan Rencana Pengujian Kamera Detektor</h3></summary>
<p><strong>Catatan:</strong> Tetapkan penerimaan kamera melalui pengukuran laboratorium berulang berkondisi tercatat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun rencana uji penerimaan kamera untuk memverifikasi gain, derau baca, arus gelap, dan linearitas terhadap ambang spesifikasi.</p>
<h4>Poin bahasan</h4><p>Catat model sensor, mode baca, suhu, dan perangkat lunak akuisisi. Ukur gain, derau baca dari selisih dua bias, laju arus gelap pada beberapa durasi eksposur, serta deviasi linearitas hingga batas sumur penuh, lalu bandingkan dengan kriteria lulus/gagal.</p>
<h4>Definisi &amp; notasi</h4><p>g: gain sistem (e⁻/ADU); σ<sub>Δbias</sub>: simpangan baku selisih dua frame bias (ADU); R = g·σ<sub>Δbias</sub>/√2: derau baca (e⁻ RMS); d: arus gelap (e⁻/piksel/s); FWC: kapasitas sumur penuh (e⁻); ε<sub>lin</sub>: deviasi non-linearitas (%).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Rekam pasangan bias pada suhu target; hitung R = g·σ<sub>Δbias</sub>/√2 dan bandingkan dengan R<sub>maks</sub>. 2) Rekam seri dark bertingkat pada suhu tetap; hitung kemiringan sinyal terhadap waktu untuk memperoleh d, lalu uji d ≤ d<sub>maks</sub>. 3) Rekam seri paparan sumber stabil hingga mendekati saturasi; ukur ε<sub>lin</sub> dan verifikasi kesesuaian terhadap ambang penerimaan.</p>
<h4>Contoh &amp; latihan</h4><p>Target mensyaratkan R ≤ 2,0 e⁻ RMS dan d ≤ 0,005 e⁻/piksel/s pada −20 °C. Uji laboratorium memberi g = 0,80 e⁻/ADU dan σ<sub>Δbias</sub> = 2,1 ADU, sehingga R = (0,80 × 2,1)/√2 ≈ 1,19 e⁻ (LULUS), tetapi d terukur 0,012 e⁻/piksel/s pada −20 °C (GAGAL; perlu pendinginan lebih dalam atau penolakan unit). Latihan meniru: Hitung R terukur bila g = 0,65 e⁻/ADU dan σ<sub>Δbias</sub> = 3,0 ADU, lalu uji terhadap batas 1,5 e⁻. Latihan mengubah: Mengapa uji penerimaan memakai simpangan baku selisih dua frame bias alih-alih satu frame tunggal?</p>
<h4>Batas Cakupan</h4><p>Mencakup pengujian dan kalibrasi kamera detektor; mengecualikan optika, astrofotografi, spektroskopi, dan stacking.</p>
<h4>Keterkaitan</h4><p>Menggabungkan pengukuran gain, derau, dan linearitas dari bab sebelumnya untuk validasi kamera sebelum survei.</p>
<p><strong>Sumber:</strong> Warner, Brian D. (2006), <em>A Practical Guide to Lightcurve Photometry and Analysis</em>, Bab 6–8; Howell, Steve B. (2006), <em>Handbook of CCD Astronomy</em>, edisi ke-2, Bab 5, §§5.1–5.3.</p>
</details>
</details>
