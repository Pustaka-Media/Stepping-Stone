<h1>Steam yang Hemat: Sistem Uap dari Ketel ke Proses</h1>

<h2>Daftar Bab Buku 54</h2>

<p><strong>Batas Cakupan:</strong> Steam system efficiency: audit steam trap, kebocoran uap eksternal, pemulihan kondensat; insulasi termal dan survei hot spots; optimasi tekanan operasi dan blowdown; pemanfaatan flash steam; keseimbangan header bertingkat (HP/MP/LP); efisiensi pemakaian akhir; pemantauan daring, keselamatan kerja uap, analisis ekonomi/CO2, serta tata kelola ISO 50001. Teknologi peralatan ketel dan pembakar milik Buku 36 (Konversi Energi dan Termofluida); perancangan termal penukar kalor milik Buku 42; keselamatan bejana tekan milik Buku 45; neraca utilitas pabrik terpadu dan manajemen aset utilitas milik Buku 47. TIDAK membahas desain jaringan pipa CAD maupun perizinan statuter ketel uap.</p>

<details>
<summary><h2>Bab 1: Peta Efisiensi Sistem Uap Industri dan Batas Cakupan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun kerangka empat zona sistem uap (pembangkitan, distribusi, pemakaian akhir, dan pemulihan kondensat) menurut U.S. DOE Sourcebook Edisi 2 agar peluang penghematan energi dapat diprioritaskan secara sistemik.</p>

  <details>
  <summary><h3>A. Empat zona sistem uap dari umpan ketel hingga pemulihan kondensat</h3></summary>

  <p><strong>Catatan:</strong> Memetakan batas fisik empat zona sistem uap dan mengidentifikasi titik ukur utama untuk perhitungan efisiensi distribusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan aliran massa dan entalpi melintasi empat zona sistem uap industri.</p>
  <h4>Poin bahasan</h4>
  <p>Zona pembangkitan, distribusi, pemakaian akhir proses, dan pemulihan kondensat/air umpan; interaksi antara sisi pasokan dan sisi permintaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{dist}} = \frac{\dot{m}_{\text{useful}}}{\dot{m}_{\text{gen}}} \times 100\%$; mass balance; enthalpy loop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan diagram blok sederhana dari pompa air umpan hingga return header kondensat. Catat laju alir massa dan tekanan pada tiap batas zona.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ketel menghasilkan 12.000 kg/jam uap tetapi hanya 9.960 kg/jam tiba berguna di proses, efisiensi distribusi adalah $9.960/12.000 = 83{,}0\%$. Latihan: hitung selisih kehilangan massa (jawaban: 2.040 kg/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknologi konstruksi ruang bakar ketel dan HRSG diserahkan ke Buku 36; neraca seluruh utilitas pabrik di luar uap milik Buku 47.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka induk bagi pemodelan neraca uap pada Bab 2 dan seluruh audit lapangan Bab 3–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan efisiensi pembakaran ketel sambil membiarkan kebocoran distribusi membuang 17% uap yang sudah diproduksi.</p>
  <p><em>Sumber: U.S. DOE EERE/NREL, Improving Steam System Performance Sourcebook (2nd Ed., DOE/GO-102012-3423).</em></p>
  </details>

  <details>
  <summary><h3>B. Mengapa pendekatan sistem mengalahkan perbaikan komponen terpisah</h3></summary>

  <p><strong>Catatan:</strong> Menghitung efek penggandaan energi ketika penghematan pada ujung proses merambat balik ke kebutuhan bahan bakar ketel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak berantai penghematan pada sisi pengguna terhadap beban distribusi, ketel, dan pompa air umpan.</p>
  <h4>Poin bahasan</h4>
  <p>Efek penggandaan (compounding savings) ketika pengurangan 1 MW beban uap proses otomatis menurunkan kehilangan pipa, laju blowdown, dan bahan bakar ketel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta Q_{\text{fuel}} = \frac{\Delta Q_{\text{process}}}{\eta_{\text{boiler}} \cdot \eta_{\text{dist}}}$; steam multiplier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai audit dari sisi pemakaian akhir dan kebocoran (sisi permintaan) sebelum menyimpulkan kebutuhan penambahan kapasitas ketel baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penghematan 500 kW panas pada sisi proses dengan $\eta_{\text{boiler}} = 0{,}82$ dan $\eta_{\text{dist}} = 0{,}85$ menurunkan konsumsi bahan bakar sekitar $500/(0{,}82 \times 0{,}85) = 717{,}4\text{ kW}$. Latihan: hitung penghematan jika $\eta_{\text{boiler}}$ naik ke 0,88 (jawaban: 668,4 kW).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan dinamika beban uap transien detik-per-detik pada kontrol turbin uap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan strategis urutan pembahasan dari audit lapangan sebelum optimasi header dan tekanan pada Bab 11–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli ketel tambahan berkapasitas besar padahal defisit tekanan semata-mata dipicu puluhan steam trap gagal terbuka.</p>
  <p><em>Sumber: U.S. DOE EERE/NREL Sourcebook (2nd Ed.); ISO 50001:2018.</em></p>
  </details>

  <details>
  <summary><h3>C. Indikator kinerja energi (EnPI) sistem uap berbasis ISO 50001:2018</h3></summary>

  <p><strong>Catatan:</strong> Merancang baseline SEC dan indikator kinerja terukur sesuai pendekatan siklus PDCA ISO 50001:2018.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun indikator kinerja energi spesifik untuk memantau tren penghematan sistem uap secara objektif.</p>
  <h4>Poin bahasan</h4>
  <p>Specific Energy Consumption (SEC) dalam ton uap/ton produk atau kWh bahan bakar/ton uap; penetapan baseline energi (EnB) dan faktor normalisasi cuaca/produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$SEC = \frac{\dot{m}_{\text{steam}}}{\dot{P}_{\text{product}}}$; EnPI (Energy Performance Indicator); EnB (Energy Baseline).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan data konsumsi uap dan volume produksi minimal 12 bulan untuk membentuk regresi garis dasar sebelum proyek penghematan dijalankan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik mengolah 4.000 ton produk/bulan dengan 10.000 ton uap, menghasilkan $SEC = 2{,}50\text{ ton uap/ton produk}$. Setelah audit menurunkan uap ke 8.800 ton, $SEC$ turun ke 2,20 (hemat 12%). Latihan: hitung persentase penurunan SEC bila uap turun ke 9.000 ton (jawaban: 10%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata cara sertifikasi eksternal ISO 50001 oleh badan akreditasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan metrik evaluasi untuk tinjauan KPI dan peta jalan Bab 18–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan total pemakaian bahan bakar mentah bulanan tanpa menormalisasinya terhadap perubahan volume produksi.</p>
  <p><em>Sumber: ISO 50001:2018 (Energy Management Systems).</em></p>
  </details>

  <details>
  <summary><h3>D. Properti dasar uap jenuh dan panas laten untuk audit lapangan</h3></summary>

  <p><strong>Catatan:</strong> Menyiapkan parameter entalpi standar IAPWS-IF97 sebagai basis hitung neraca panas seluruh bab buku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan nilai entalpi cairan jenuh ($h_f$), panas laten ($h_{fg}$), dan entalpi uap jenuh ($h_g$) dalam perhitungan cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan panas laten pada suhu konstan; pembacaan tabel uap IAPWS-IF97 pada 10 bar abs, 4 bar abs, dan tekanan atmosfer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$h_g = h_f + h_{fg}$ (kJ/kg); pada 10 bar abs: $T_{\text{sat}} = 179{,}9\text{ °C}$, $h_f = 762{,}8$, $h_{fg} = 2.014{,}3$, $h_g = 2.777{,}1\text{ kJ/kg}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tekanan absolut ($P_{\text{abs}} = P_{\text{gauge}} + 1{,}013\text{ bar}$), lalu ambil nilai $h_f$ dan $h_{fg}$ dari tabel uap jenuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Porsi panas laten pada 10 bar abs adalah $2.014{,}3/2.777{,}1 = 72{,}5\%$ dari total entalpi uap. Latihan: hitung porsi panas laten pada 1,013 bar abs dengan $h_f = 419{,}1$ dan $h_{fg} = 2.256{,}4\text{ kJ/kg}$ (jawaban: 84,3%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derivasi persamaan keadaan uap lewat jenuh superheater bertekanan ultra-kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tabel referensi utama untuk seluruh perhitungan flash steam (Bab 8) dan kondensat (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan tekanan gauge langsung ke tabel uap absolut sehingga menimbulkan kesalahan temperatur jenuh.</p>
  <p><em>Sumber: IAPWS-IF97; U.S. DOE Steam System Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>E. Peta pemisahan dari buku tetangga dan ruang lingkup praktik</h3></summary>

  <p><strong>Catatan:</strong> Memperjelas batas irisan antar-buku dalam cabang agar tidak terjadi tumpang tindih materi teknis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan cakupan buku tetap fokus pada efisiensi operasional uap dari ketel hingga proses.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan tugas dengan Buku 36 (peralatan ketel/pembakar), Buku 42 (desain heat exchanger), Buku 45 (keselamatan bejana tekan), dan Buku 47 (manajemen utilitas terpadu).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Boundary definition; scope check; operational steam efficiency.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah setiap topik studi mengarah pada penghematan bahan bakar, air, atau penekanan kerugian uap tanpa merancang ulang perangkat keras ketel utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit perbaikan steam trap dan insulasi katup termasuk Buku 54; perancangan ketebalan cangkang steam drum termasuk Buku 45. Latihan: klasifikasikan pemulihan panas blowdown vs desain pembakar low-NOx (jawaban: Buku 54 vs Buku 36).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tata letak gambar isometrik CAD jaringan pipa baru maupun sertifikasi keselamatan operator ketel uap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kohesi seluruh seri Teknik Mesin pada cabang Rekayasa Terapan dan Keandalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang bab teori pembakaran dan pemilihan burner dari buku peralatan ketel sehingga fokus audit uap kabur.</p>
  <p><em>Sumber: U.S. DOE EERE/NREL Sourcebook (2nd Ed.).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Neraca Massa, Energi, dan Pengukuran Aliran Uap</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pembangunan neraca massa dan energi sistem uap pabrik untuk mengkuantifikasi ke mana setiap kilogram uap dan megajoule energi mengalir sebelum kampanye perbaikan dimulai.</p>

  <details>
  <summary><h3>A. Penyusunan neraca massa uap (ketel, proses, blowdown, dan hilang)</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan neraca air makeup sederhana untuk menghitung besaran kehilangan sistem yang belum terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup persamaan kekekalan massa untuk menemukan porsi uap tak terlacak (unaccounted steam).</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan antara air makeup ($\dot{m}_{\text{mu}}$), kembalian kondensat ($\dot{m}_{\text{cond}}$), uap produksi ($\dot{m}_s$), laju blowdown ($\dot{m}_{\text{bd}}$), dan kehilangan kebocoran/venting.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{m}_{\text{mu}} + \dot{m}_{\text{cond}} = \dot{m}_s + \dot{m}_{\text{bd}}$; $\dot{m}_{\text{loss}} = \dot{m}_{\text{mu}} - \dot{m}_{\text{bd}} - \dot{m}_{\text{direct}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur total air makeup pada pompa masuk dan kondensat kembali pada tangki umpan selama 24 jam tunak. Kurangkan blowdown dan pemakaian uap injeksi langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila makeup 4.200 kg/jam, blowdown 900 kg/jam, dan uap injeksi langsung 500 kg/jam, kehilangan uap dan kondensat terbuang mencapai $4.200 - 900 - 500 = 2.800\text{ kg/jam}$. Latihan: hitung persen pemulihan kondensat jika total uap 10.000 kg/jam dan uap langsung 500 kg/jam (jawaban: 70,5%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup neraca reaksi kimia air demineralisasi pada instalasi water treatment plant.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan besaran potensi penghematan air dan panas pada Bab 7 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uap injeksi langsung ke proses sehingga seluruh selisih air makeup dianggap kebocoran pipa.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ASME PTC 4-2013 (R2023).</em></p>
  </details>

  <details>
  <summary><h3>B. Penilaian efisiensi ketel operasional berbasis metode tidak langsung</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan nilai ekonomi marjinal per ton uap dengan mempertimbangkan suhu air umpan dan efisiensi aktual ketel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan konsep rugi-rugi ASME PTC 4-2013 (R2023) untuk menentukan biaya sebenarnya per ton uap.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan efisiensi langsung (rasio output/input) vs tidak langsung (100% dikurangi rugi gas buang, radiasi, dan blowdown); dampak excess air O2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{ind}} = 100\% - (L_{\text{dry flue}} + L_{\text{moisture}} + L_{\text{rad}} + L_{\text{bd}})$; $C_{\text{steam}} = \frac{C_{\text{fuel}} \cdot (h_g - h_{fw})}{\eta_{\text{boiler}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pembacaan suhu cerobong dan kadar O2 flue gas sebagai indikator kesehatan biaya uap saat ini untuk memvaluasi setiap kilogram kebocoran uap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada efisiensi 82%, entalpi uap 2.777,1 kJ/kg, air umpan 377 kJ/kg (90 °C), dan harga energi USD 0,04/kWh_th, biaya bahan bakar uap adalah $(2.400{,}1/3.600)/0{,}82 \times 0{,}04 \times 1.000 = \text{USD } 32{,}52\text{/ton}$. Latihan: hitung biaya jika air umpan dingin 25 °C ($h_{fw} = 104{,}8$ kJ/kg) (jawaban: USD 36,21/ton).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur uji penerimaan formal lengkap ketel baru merujuk langsung ke kode ASME PTC 4-2013 (R2023) dan Buku 36.</p>
  <h4>Keterkaitan</h4>
  <p>Menetapkan harga marjinal uap (USD/ton) untuk seluruh analisis ROI audit pada Bab 3–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung penghematan kebocoran uap menggunakan harga gas mentah tanpa membaginya dengan efisiensi ketel.</p>
  <p><em>Sumber: ASME PTC 4-2013 (R2023, Fired Steam Generators).</em></p>
  </details>

  <details>
  <summary><h3>C. Pemilihan dan koreksi alat ukur laju alir uap (orifice, vortex, DP)</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi kesalahan pembacaan densitas uap pada flowmeter DP agar neraca header tidak meleset.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari salah hitung energi akibat pembacaan flowmeter uap yang tidak terkompensasi tekanan dan suhu.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip vortex shedding vs differential pressure orifice; efek penyimpangan tekanan aktual terhadap densitas uap ($\rho$); kebutuhan kompensasi P/T.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{m}_{\text{corr}} = \dot{m}_{\text{ind}} \sqrt{\frac{\rho_{\text{act}}}{\rho_{\text{design}}}}$ untuk meter DP/orifice.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tekanan garis aktual saat membaca panel flowmeter. Bila tekanan berbeda &gt;5% dari basis desain meter, lakukan koreksi akar rasio densitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meter orifice yang dirancang pada 10 bar abs ($\rho = 5{,}15\text{ kg/m}^3$) tetapi beroperasi pada 8 bar abs ($\rho = 4{,}16\text{ kg/m}^3$) akan membaca terlalu tinggi sebesar faktor $\sqrt{5{,}15/4{,}16} = 1{,}113$ (+11,3%). Latihan: jika panel menunjukkan 10.000 kg/jam, hitung laju massa sebenarnya (jawaban: 8.987 kg/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman sinyal HART/Modbus transmitter tekanan diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian data sub-metering untuk neraca header pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima angka totalizer uap dari panel lama tanpa mengecek apakah kompensasi tekanan-suhu aktif.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ISO 5167.</em></p>
  </details>

  <details>
  <summary><h3>D. Kualitas uap (dryness fraction) dan dampak uap basah pada proses</h3></summary>

  <p><strong>Catatan:</strong> Menilai dampak langsung fraksi kekeringan uap terhadap efisiensi transfer panas dan keausan peralatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kehilangan kapasitas pemanasan akibat uap basah yang membawa tetesan air (carryover).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi fraksi kekeringan $x$; pengaruh water hammer, erosi katup PRV, serta penurunan laju transfer panas akibat film air ekstra.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$h = h_f + x \cdot h_{fg}$; untuk $x = 0{,}95$ pada 10 bar abs, panas laten efektif turun 5%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kondisi separator kelembapan (moisture separator) dan penguras header utama sebelum titik pemakaian proses kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 10 bar abs ($h_{fg} = 2.014{,}3\text{ kJ/kg}$), uap basah $x = 0{,}92$ kehilangan energi laten $0{,}08 \times 2.014{,}3 = 161{,}1\text{ kJ/kg}$ dibanding uap jenuh kering. Latihan: hitung energi laten tersedia pada $x = 0{,}96$ (jawaban: 1.933,7 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan kalorimeter throttling laboratorium secara konstruktif.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemeriksaan titik drainase header pada Bab 12 dan kinerja trap Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan laju alir uap untuk mengejar target suhu padahal masalah sebenarnya adalah uap basah yang merusak katup.</p>
  <p><em>Sumber: Spirax Sarco Steam Engineering Tutorials; IAPWS-IF97.</em></p>
  </details>

  <details>
  <summary><h3>E. Visualisasi diagram Sankey dan identifikasi prioritas rugi terbesar</h3></summary>

  <p><strong>Catatan:</strong> Memetakan aliran energi pabrik secara visual agar urutan proyek penghematan paling cepat balik modal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah tabel neraca energi menjadi diagram Sankey agar pemangku kepentingan langsung melihat kebocoran terbesar.</p>
  <h4>Poin bahasan</h4>
  <p>Proporsi lebar panah energi input bahan bakar, uap berguna, rugi gas buang, blowdown, radiasi pipa, trap gagal, dan kondensat terbuang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energy loss share $\% = \frac{Q_{\text{loss},i}}{Q_{\text{fuel}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan seluruh komponen rugi dari megajoule/jam terbesar ke terkecil dan tandai tiga penyumbang utama sebagai target proyek 12 bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari input bahan bakar 10 MW: 6,2 MW menjadi panas berguna proses (62%), 1,8 MW rugi cerobong, 0,9 MW kondensat terbuang, 0,6 MW trap &amp; bocor, 0,3 MW blowdown, dan 0,2 MW pipa tak berinsulasi. Latihan: hitung total persen rugi dari distribusi/recovery (jawaban: 15%).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan perangkat lunak grafis Sankey spesifik tidak dibatasi pada satu merek.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi ringkasan awal sebelum masuk ke audit detail steam trap pada Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu memperbaiki rugi insulasi 0,2 MW sebelum menangani 0,9 MW kondensat yang dibuang ke selokan.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ISO 50001:2018.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Prinsip Kerja dan Klasifikasi Steam Trap Industri</h2></summary>

<p><strong>Catatan:</strong> Steam trap adalah katup otomatis yang membuang kondensat dan udara sembari menahan uap hidup. Bab ini mengupas tiga keluarga utama trap (mekanis, termostatik, termodinamik) agar auditor dapat memilih dan mendiagnosis trap secara tepat.</p>

  <details>
  <summary><h3>A. Steam trap mekanis: inverted bucket dan float &amp; thermostatic</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan cara kerja fisik trap mekanis serta penempatan tepatnya di jaringan distribusi dan proses.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme pengapungan dan aplikasi optimal trap tipe mekanis.</p>
  <h4>Poin bahasan</h4>
  <p>Float &amp; thermostatic (F&amp;T) untuk pengeluaran kondensat kontinu di penukar kalor; inverted bucket untuk tahan water hammer dan jalur header utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F&amp;T trap; inverted bucket trap; air vent integral; continuous vs intermittent discharge.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang F&amp;T di hilir beban proses termodulasi dengan risiko stall; gunakan inverted bucket dengan priming seal pada jalur uap kotor bertekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Reboiler 800 kg/jam kondensat memakai trap F&amp;T agar tidak terjadi genangan kondensat saat beban turun ke 30%. Latihan: jelaskan risiko utama bila inverted bucket kehilangan water seal saat uap superheat (jawaban: blow-through uap hidup).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan dimensi internal pegas katup pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari prosedur pengujian akustik dan termal untuk trap mekanis pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang trap F&amp;T di area terbuka berisiko beku tanpa insulasi sehingga pelampung mudah pecah.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Steam Tip Sheets.</em></p>
  </details>

  <details>
  <summary><h3>B. Steam trap termostatik: bimetallic dan balanced pressure</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prinsip subcooling dan batas penerapan trap termostatik agar salah diagnosis dapat dicegah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pemanfaatan beda suhu antara uap jenuh dan kondensat terdinginkan (subcooled).</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan pembuangan udara saat start-up dan ukuran kompak; kekurangan tertahannya kondensat panas pada beban penukar kalor kritis (waterlogging).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subcooling $\Delta T_{\text{sub}} = T_{\text{sat}} - T_{\text{discharge}}$ (umumnya 5–30 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan trap termostatik pada sistem steam tracing atau aplikasi yang sengaja memanfaatkan panas sensibel kondensat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Trap bimetallic yang disetel membuang pada 20 °C di bawah $T_{\text{sat}}$ 180 °C akan membuka di 160 °C dan menghemat flash steam di pipa tracing. Latihan: sebutkan dampak bila trap ini dipasang pada reboiler cepat (jawaban: kondensat menggenang/waterlogging).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kurva kalibrasi ekspansi kapsul pabrikan tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan langsung dengan trap termodinamik pada subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira trap termostatik yang dingin di bagian luar pasti gagal tertutup padahal memang sedang menahan subcooling normal.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheets; Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>C. Steam trap termodinamik (disk trap) dan pola siklus buka-tutup</h3></summary>

  <p><strong>Catatan:</strong> Memahami siklus kerja normal trap termodinamik dan efek backpressure return header.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali mekanisme kerja trap cakram berbasis prinsip Bernoulli dan kecepatan uap flash.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk ringkas, tahan tekanan tinggi dan water hammer; pola suara klik ritmis buka-tutup normal vs bunyi desis kontinu saat gagal terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermodynamic disk trap; flash steam backpressure; cycling frequency.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengarkan siklus normal (umumnya membuka 2–6 kali per menit). Hindari penggunaan bila backpressure return header melampaui 80% tekanan masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Disk trap pada header 10 bar abs membuka selama 1 detik dan menutup 15 detik secara teratur. Jika cakram berbunyi cepat terus-menerus (machine-gunning), cek keausan dudukan atau tekanan balik tinggi. Latihan: hitung rasio backpressure jika $P_{\text{in}} = 10$ bar dan $P_{\text{back}} = 8{,}5$ bar (jawaban: 85%, berisiko gagal tutup).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain metalurgi pengerasan cakram untuk tekanan ultra-tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengenalan suara ultrasonik trap disk pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap disk trap yang berbunyi lebih sering akibat hujan deras di area terbuka sebagai trap rusak permanen.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Kriteria sizing kapasitas kondensat dan safety factor</h3></summary>

  <p><strong>Catatan:</strong> Mengikat sizing steam trap ke beban kondensat aktual dan $\Delta P$ minimum, bukan sekadar diameter pipa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas pembuangan trap berdasarkan beban panas, tekanan diferensial, dan faktor beban awal (start-up).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kapasitas kondensat operasi tunak vs beban start-up dingin; faktor keamanan umum (2× untuk F&amp;T/disk, 3× untuk inverted bucket pada header).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{m}_{\text{cap}} = SF \cdot \dot{m}_{\text{cond,run}}$, dengan $\Delta P = P_{\text{in}} - P_{\text{back}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kondensat dari beban panas ($Q / h_{fg}$), tentukan $\Delta P$ minimum saat modulasi, lalu pilih ukuran orifice dari kurva pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila beban proses 400 kg/jam pada $\Delta P = 4$ bar dan digunakan faktor keamanan 2, pilih kapasitas trap minimal 800 kg/jam pada 4 bar (bukan 10 bar). Latihan: hitung beban kondensat dari penukar kalor 500 kW dengan $h_{fg} = 2.014\text{ kJ/kg}$ (jawaban: 893,7 kg/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sizing pipa kondensat return header multi-trap.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan stall dan penuaan dini trap sebelum audit Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran trap hanya menyamakan diameter pipa masuk (pipe-size matching) tanpa menghitung tekanan diferensial.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>E. Pemasangan perpipaan sekitar trap dan komponen pendukung wajib</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan standar tata letak stasiun steam trap agar handal beroperasi dan mudah diaudit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan strainer, isolation valve, test valve, check valve, dan sight glass di sekitar trap.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak pipa drip leg, posisi strainer Y horizontal agar kotoran terkumpul, fungsi check valve untuk mencegah backflow kondensat saat shutdown.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Drip leg; Y-strainer; swing/lift check valve; isolation valve; test tee.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan trap dipasang datar/sesuai orientasi tanda panah aliran, mudah diakses dari lantai kerja, dan memiliki kran isolasi hulu-hilir untuk perawatan aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada header DN150, kantong drip leg berukuran minimal DN100 sedalam 300 mm menangkap air lebih efektif sebelum masuk ke trap 3/4 inci. Latihan: sebutkan dua fungsi utama memasang test tee di hilir trap (jawaban: uji visual pembuangan dan verifikasi gagal terbuka).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis tegangan ekspansi termal pipa utama.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan pelaksanaan survei visual dan verifikasi perbaikan pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang strainer menghadap ke atas sehingga kotoran langsung jatuh kembali menyumbat orifice saat aliran berhenti.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Steam Tip Sheets.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Audit Steam Trap di Lapangan dan Estimasi Kerugian Uap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas eksekusi survei steam trap skala pabrik menggunakan kombinasi ultrasonik, termometer inframerah/kontak, serta pengamatan visual untuk memisahkan trap sehat, gagal terbuka (blow-through), dan gagal tertutup (cold).</p>

  <details>
  <summary><h3>A. Pengujian ultrasonik kontak untuk mendeteksi kebocoran uap hidup</h3></summary>

  <p><strong>Catatan:</strong> Menstandarkan teknik mendengarkan ultrasonik untuk mengidentifikasi trap gagal terbuka dengan presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan detektor ultrasonik frekuensi tinggi (36–44 kHz) guna membedakan aliran kondensat tenang dari desis uap berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Penempatan ujung probe logam langsung pada bodi trap di sisi outlet/seat; pengenalan pola suara (disk klik, F&amp;T aliran halus, inverted bucket berselang, gagal terbuka desis keras).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ultrasonic contact probe; dB reading; live steam bypass; ambient noise rejection.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan sensitivitas alat sehingga kebisingan pipa sekitar teredam. Uji selama 20–30 detik penuh untuk menangkap satu siklus buka-tutup lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Trap F&amp;T sehat menampilkan aliran tenang rendah (~15–25 dB), sedangkan trap gagal terbuka mencatat desis kontinu keras (~65–80 dB). Latihan: mengapa probe kontak wajib ditempelkan pada logam tanpa cat tebal (jawaban: mencegah atenuasi gelombang suara frekuensi tinggi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan sinyal akustik digital FFT di laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Dikombinasikan dengan pembacaan suhu pada subbab 4.B agar tingkat salah diagnosis minimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendengarkan trap hanya 2 detik sehingga trap intermiten yang sedang membuang kondensat dikira gagal terbuka.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #1; Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>B. Verifikasi suhu hulu-hilir dengan termometer kontak dan IR</h3></summary>

  <p><strong>Catatan:</strong> Memadukan pembacaan suhu dan ultrasonik untuk menyingkirkan salah diagnosis trap sehat maupun tersumbat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari diagnosis keliru akibat suhu tinggi atau rendah palsu pada pipa di sekitar steam trap.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran beda suhu $\Delta T = T_{\text{in}} - T_{\text{out}}$ pada logam polos; efek flash steam yang membuat pipa hilir tampak sepanas suhu jenuh tekanan balik; deteksi trap gagal tertutup (dingin).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T_{\text{trap}} = T_{\text{in}} - T_{\text{out}}$; emissivity; contact thermocouple.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur pada permukaan logam yang sama jaraknya (150–300 mm) di hulu dan hilir trap. Gunakan termokopel kontak jika permukaan baja tahan karat mengilap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Trap bertekanan 10 bar abs ($T_{\text{in}} = 179{,}9\text{ °C}$) yang dingin pada 45 °C di sisi masuk maupun keluar menandakan gagal tertutup/tersumbat strainer. Latihan: tafsirkan kondisi trap dengan $T_{\text{in}} = 179{,}9\text{ °C}$ dan $T_{\text{out}} = 101\text{ °C}$ (jawaban: normal membuang ke return atmosfer).</p>
  <h4>Batas Cakupan</h4>
  <p>Termografi IR tidak dapat diandalkan sendirian untuk memastikan kebocoran uap hidup pada return header bertekanan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi data suara ultrasonik (4.A) sebelum mengklasifikasikan status trap pada subbab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan trap bocor semata-mata karena suhu pipa keluar tinggi, padahal return header memang bertekanan 4 bar.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #1; ASTM C1055.</em></p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi status audit, penandaan tag fisik, dan basis data trap</h3></summary>

  <p><strong>Catatan:</strong> Menyiapkan skema identifikasi fisik dan metrik tingkat kegagalan trap untuk dikelola tahunan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun sistem pelabelan dan pencatatan kondisi trap agar tim perawatan dapat mengeksekusi penggantian tanpa salah lokasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori standar: Good/Operating, Failed Open (Blow-through), Failed Closed (Cold/Plugged), Rapid Cycling, Out of Service; penandaan kode warna tag tahan panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Trap tag ID; failure rate $\% = \frac{N_{\text{failed}}}{N_{\text{active}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang label aluminium bernomor unik di setiap trap. Catat lokasi gedung/isometrik, tipe, ukuran, tekanan operasi, hasil suhu/dB, dan status akhir dalam tablet audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 500 trap aktif, ditemukan 60 trap gagal terbuka (12%) dan 20 trap gagal tertutup (4%), sehingga total failure rate adalah $80/500 = 16\%$. Latihan: hitung target jumlah trap gagal maksimal bila perusahaan menetapkan batas terbaik industri &lt;5% (jawaban: &lt;25 trap).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi perangkat lunak cloud komersial spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan kerugian tahunan pada subbab 4.D dan rencana perbaikan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan catatan audit hanya dengan deskripsi lokasi umum seperti dekat pompa A sehingga teknisi salah mengganti trap.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Estimasi kehilangan uap dan biaya tahunan dari trap gagal terbuka</h3></summary>

  <p><strong>Catatan:</strong> Mengubah daftar trap rusak menjadi angka rupiah/dolar kerugian bahan bakar tahunan yang mudah dipahami manajemen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi laju uap hilang menggunakan rumus aliran orifice tercekik (Napier) untuk mendukung persetujuan anggaran perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi ukuran orifice efektif gagal terbuka, tekanan absolut hulu, koefisien buang ($C_d$), dan konversi jam operasi tahunan ke biaya bahan bakar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju bocor orifice kritis (Napier): $\dot{m} \approx 0{,}0171 \cdot C_d \cdot P_{\text{abs}} \cdot d^2$ (estimasi kg/jam, $P$ bar abs, $d$ mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan jumlah trap gagal terbuka dengan rata-rata laju kebocoran (umumnya 5–15 kg/jam tergantung orifice dan tekanan), jam operasi tahunan, serta harga marjinal uap (Bab 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 60 trap gagal terbuka dengan rata-rata bocor 8 kg/jam selama 8.000 jam/tahun, total kehilangan mencapai $60 \times 8 \times 8.000 / 1.000 = 3.840\text{ ton/tahun}$. Pada USD 32,52/ton, kerugian mencapai USD 124.877/tahun. Latihan: hitung kerugian jika diperbaiki sehingga tinggal 10 trap gagal (jawaban: USD 20.813/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Formula berlaku estimasi konservatif untuk uap kering; campuran kondensat-uap menurunkan sedikit laju massa uap hidup sebenarnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi angka pembenaran investasi program pemeliharaan trap rutin pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kebocoran uap hanya menggunakan tekanan gauge tanpa menambah tekanan atmosfer.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>E. Prioritas perbaikan cepat dan jadwal survei tahunan</h3></summary>

  <p><strong>Catatan:</strong> Membangun siklus survei-perbaikan berkelanjutan dengan prioritas berbasis payback period.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan penggantian trap yang memberi penghematan energi terbesar dalam waktu tercepat.</p>
  <h4>Poin bahasan</h4>
  <p>Prioritas 1: trap tekanan tinggi gagal terbuka; Prioritas 2: trap proses kritis gagal tertutup (risiko kualitas/water hammer); Prioritas 3: trap tracing gagal ringan; frekuensi audit (6 bulan untuk HP, 12 bulan untuk LP).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Payback period $= \frac{C_{\text{replace}}}{S_{\text{annual}}}$; PM frequency.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan tim perbaikan segera setelah survei selesai, jangan menunda hingga turnaround tahun depan bila trap memiliki kran isolasi hulu-hilir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti satu trap gagal terbuka seharga USD 350 yang membuang 8 kg/jam (USD 2.081/tahun) memiliki masa balik modal hanya $350/2.081 \times 12 = 2{,}0\text{ bulan}$. Latihan: hitung payback jika biaya ganti naik menjadi USD 500 (jawaban: 2,9 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan izin kerja panas/panas permukaan untuk penggantian trap tanpa isolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan manajemen suku cadang trap pada Bab 18 dan audit KPI Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan survei audit setiap tahun namun tidak pernah mengeksekusi perbaikan atas daftar temuan tahun sebelumnya.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #1; ISO 50001:2018.</em></p>
  </details>

  <details>
  <summary><h3>F. Verifikasi pasca-perbaikan dan pembaruan baseline kehilangan trap</h3></summary>

  <p><strong>Catatan:</strong> Menutup siklus verifikasi lapangan agar setiap rupiah penghematan perbaikan trap didukung bukti uji fisik pasca-penggantian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan penggantian trap benar-benar menghentikan kebocoran uap hidup serta merekam penghematan bersih dalam daftar trap aktif.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian ulang ultrasonik dan suhu kontak 24–72 jam pasca-instalasi; pengecekan kebocoran gasket/flensa dan kran bypass tertutup rapat; pembaruan status database dari Failed Open ke Good/Operating; penghitungan reduksi failure rate aktual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Post-repair verification; verified savings $\Delta \dot{m}_{\text{saved}}$; failure rate reduction $\Delta FR = FR_{\text{awal}} - FR_{\text{akhir}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunggu trap mencapai kondisi operasi tunak (minimal 30 menit pasca-start). Ulangi uji kontak ultrasonik 20–30 detik dan ukur beda suhu logam polos, lalu arsipkan nilai sesudah perbaikan bersama tanggal penggantian dan nomor suku cadang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pabrik dengan 500 trap aktif, penggantian 45 dari 60 trap gagal terbuka menurunkan failure rate dari 16,0% menjadi $35/500 = 7{,}0\%$. Jika rata-rata bocor per trap 8 kg/jam pada 8.000 jam/tahun, penghematan terverifikasi mencapai $45 \times 8 \times 8.000 / 1.000 = 2.880\text{ ton/tahun}$ atau USD 93.658/tahun (pada USD 32,52/ton). Latihan: hitung sisa potensi penghematan bila 15 trap gagal terbuka terakhir turut diganti (jawaban: 960 ton/tahun atau USD 31.219/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup klaim penghematan otomatis tanpa pengukuran ulang sesudah instalasi (deemed savings tidak diterima untuk audit IPMVP).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus audit lapangan Bab 4 sebelum pemantauan trap daring dan pemeliharaan berkelanjutan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai trap otomatis sehat di database segera setelah perintah kerja ditutup tanpa pernah diuji ulang di bawah tekanan operasi normal.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #1; IPMVP Core Concepts.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Deteksi dan Perbaikan Kebocoran Uap Eksternal</h2></summary>

<p><strong>Catatan:</strong> Kebocoran uap terlihat jelas sebagai semburan putih pada valve packing, gasket flange, dan pipa berlubang, namun sering dibiarkan. Bab ini mengkuantifikasi laju kebocoran Napier dan memandu metode penambalan permanen maupun sementara.</p>

  <details>
  <summary><h3>A. Titik rawan kebocoran eksternal pada jaringan uap pabrik</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi titik kebocoran eksternal tipikal untuk ditindaklanjuti sebelum menjadi kegagalan besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan lokasi langganan kebocoran eksternal untuk mempercepat inspeksi rutin operator.</p>
  <h4>Poin bahasan</h4>
  <p>Valve gland packing yang aus akibat siklus buka-tutup, gasket flange yang kendor akibat siklus termal, sambungan ulir kecil, dan lubang korosi pada drip leg mati.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Plume length; gland packing leak; flange blow-out; fugitive steam loss.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan survei visual pagi/sore hari saat udara lembap dingin karena kepulan uap lebih kontras terlihat; tandai posisi kebocoran dengan pita keselamatan dan tag.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari survei 1 hari di area proses, ditemukan 4 kebocoran valve stem, 3 gasket flange merembes, dan 1 lubang kecil pada pipa vent. Latihan: sebutkan 2 penyebab utama kendornya baut flange uap setelah start-up (jawaban: relaksasi creep gasket dan siklus ekspansi termal).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengamatan visual dapat meremehkan kebocoran uap lewat jenuh (superheated) yang tampak transparan dekat orifice.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung perhitungan kehilangan massa Napier pada subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan semburan uap kecil di area rak pipa tinggi hanya karena tidak mengganggu lantai kerja operator.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #5.</em></p>
  </details>

  <details>
  <summary><h3>B. Perhitungan laju kebocoran uap dengan persamaan Napier</h3></summary>

  <p><strong>Catatan:</strong> Mengukur kerugian kebocoran uap menggunakan hukum kuadrat diameter orifice Napier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi diameter lubang kebocoran dan tekanan uap menjadi kehilangan massa (kg/jam) dan biaya tahunan.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan aliran tercekik Napier (choked flow) untuk uap jenuh keluar ke atmosfer; pengaruh faktor bentuk lubang ($C_d = 0{,}6$–$0{,}75$) terhadap akurasi estimasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$w\,[\text{lb/jam}] = 51{,}43 \cdot P_{\text{psia}} \cdot A_{\text{in}^2} \cdot C_d$; konversi ke kg/jam dengan faktor 0,4536.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan diameter lubang ekuivalen ($d$, mm) dari lebar awal kepulan uap dengan penggaris acuan jarak aman (hindari kontak langsung tangan!). Masukkan $P_{\text{abs}}$ dan $C_d = 0{,}70$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $P_{\text{abs}} = 10\text{ bar}$ ($C_d = 0{,}70$), perhitungan Python menunjukkan lubang $d = 3\text{ mm}$ membocorkan $25{,}9\text{ kg/jam}$, sedangkan lubang $d = 6\text{ mm}$ membocorkan $103{,}8\text{ kg/jam}$ (4× lebih besar!). Latihan: hitung tonase bocor tahunan (8.000 jam) untuk lubang 3 mm (jawaban: 207,2 ton/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati bahaya luka bakar tak kasat mata; estimasi lubang wajib dilakukan dari jarak aman tanpa menyentuh semburan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan data biaya kerugian untuk menjustifikasi perbaikan online pada subbab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaksir kerugian kebocoran 6 mm hanya dua kali lipat dari 3 mm padahal aliran sebanding dengan kuadrat diameter ($d^2$).</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #5; Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>C. Opsi perbaikan: pengencangan aman, perbaikan on-line, dan isolasi permanen</h3></summary>

  <p><strong>Catatan:</strong> Menimbang keselamatan kerja dan nilai ekonomi antara perbaikan on-line sementara dan perbaikan permanen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih teknik perbaikan kebocoran sesuai kondisi akses isolasi dan risiko keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengencangan gland packing bertahap, injeksi sealant on-line (leak sealing clamp) oleh kontraktor spesialis sebagai jembatan hingga shutdown, serta penggantian gasket/packing permanen saat isolasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>On-line leak sealing; clamp injection; re-packing; ASME PCC-2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dilarang keras mengencangkan baut flange bertekanan tinggi tanpa prosedur evaluasi rekayasa. Catat setiap perbaikan sementara ke dalam daftar kerja wajib turnaround.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kebocoran flange 10 bar sebesar 25,9 kg/jam yang merugikan USD 6.738/tahun dapat disegel sementara dengan injeksi sealant (USD 2.200) sambil menunggu shutdown 8 bulan kemudian. Latihan: hitung payback perbaikan sementara tersebut (jawaban: 3,9 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ketebalan mekanis clamp bertekanan khusus merujuk pada kode ASME PCC-2.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke pencegahan kehilangan panas permukaan pipa pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan clamp penambal sementara terpasang permanen selama bertahun-tahun tanpa menjadwalkan penggantian gasket aslinya.</p>
  <p><em>Sumber: ASME PCC-2; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Deteksi kebocoran uap lewat jenuh yang tidak terlihat menggunakan akustik</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan deteksi akustik jarak jauh agar kebocoran uap superheat terdeteksi aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan kebocoran uap superheat transparan yang sering terlewat oleh pengamatan mata biasa.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan fisik uap lewat jenuh tampak jernih di dekat titik bocor sebelum terkondensasi jauh di udara; pemanfaatan kamera akustik ultrasonik jarak jauh untuk memindai rak pipa tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ultrasonic imaging camera; superheated steam leak; acoustic triangulation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai area katup isolasi utama dan saluran bypass di dekat outlet superheater dari lantai kerja menggunakan kamera akustik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kamera akustik menemukan kebocoran tersembunyi pada katup drain superheater 40 bar yang tidak terlihat mata namun mengeluarkan energi bunyi kuat di 40 kHz. Latihan: sebutkan dua bahaya keselamatan terbesar saat pekerja mendekati kebocoran uap superheat tanpa alat deteksi (jawaban: luka bakar parah dan amputasi semburan tekanan tinggi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode optik inframerah laser jarak jauh.</p>
  <h4>Keterkaitan</h4>
  <p>Menambah cakupan audit kebocoran pada area header bertekanan tinggi (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Berjalan di area uap bertekanan tinggi sambil mengibaskan tangan untuk mencari sumber kebocoran yang tidak terlihat.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #5.</em></p>
  </details>

  <details>
  <summary><h3>E. Program perbaikan berkelanjutan dan pencatatan leak tag</h3></summary>

  <p><strong>Catatan:</strong> Membangun disiplin penutupan kebocoran uap berkelanjutan dengan dukungan tag visual dan metrik backlog.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap semburan uap yang ditemukan masuk ke sistem tiket pemeliharaan dan tidak hilang tanpa tindak lanjut.</p>
  <h4>Poin bahasan</h4>
  <p>Siklus tag-log-repair-verify; pembaruan bulanan daftar kebocoran terbuka (open steam leak backlog); target penutupan dalam 30 hari untuk kebocoran terisolasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Leak log; backlog aging; verification photo; closure rate %.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan nomor unik tiap kebocoran, catat tanggal temuan, estimasi kg/jam, serta lampirkan foto sebelum-sesudah saat tiket ditutup di CMMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan memangkas backlog kebocoran terbuka dari 25 titik menjadi 3 titik dalam satu kuartal, pabrik menghemat sekitar 350 ton uap per kuartal. Latihan: hitung penghematan dolar per kuartal pada harga USD 32,52/ton (jawaban: USD 11.382).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan antarmuka software CMMS disesuaikan dengan sistem internal masing-masing perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian audit fisik trap dan kebocoran eksternal sebelum beralih ke insulasi (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan kampanye audit kebocoran satu kali saja tanpa membangun rutinitas pelaporan harian operator.</p>
  <p><em>Sumber: ISO 50001:2018; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Insulasi Termal, Hot Spots, dan Rugi Radiasi Pipa</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi kehilangan panas pada pipa, katup, dan flange uap yang tidak terisolasi maupun rusak, sekaligus memandu survei termografi inframerah untuk perbaikan insulasi cepat balik modal.</p>

  <details>
  <summary><h3>A. Perhitungan kehilangan panas pipa uap telanjang vs berinsulasi</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi kehilangan panas permukaan pipa uap telanjang secara tepat untuk menghitung potensi hemat energi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rugi energi konveksi dan radiasi dari permukaan pipa uap panas ke udara ambien.</p>
  <h4>Poin bahasan</h4>
  <p>Luas permukaan luar pipa silinder ($\pi \cdot OD \cdot L$); koefisien gabung konveksi-radiasi ($h_{c+r}$); persentase reduksi rugi panas setelah isolasi dipasang (umumnya 85–95%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{bare}} = h_{c+r} \cdot (\pi \cdot OD \cdot L) \cdot (T_s - T_a)$; $Q_{\text{saved}} = Q_{\text{bare}} - Q_{\text{ins}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur diameter luar pipa, panjang segmen telanjang, suhu permukaan logam ($T_s$), serta suhu udara sekitar ($T_a$). Gunakan $h_{c+r} \approx 16$–$20\text{ W/(m}^2\cdot\text{K)}$ untuk estimasi cepat ruang terbuka tenang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pipa DN100 ($OD = 114{,}3\text{ mm}$) sepanjang 50 m pada 175 °C ($T_a = 30\text{ °C}$), perhitungan Python memberikan luas $17{,}95\text{ m}^2$, rugi telanjang $46{,}86\text{ kW}$, dan setelah diisolasi turun menjadi $4{,}69\text{ kW}$ (hemat $42{,}17\text{ kW}$). Latihan: hitung penghematan energi per tahun untuk 8.000 jam (jawaban: 337.360 kWh).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka estimasi permukaan tenang harus dinaikkan apabila pipa berada pada lorong berangin kencang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur langsung pembenaran ekonomi perbaikan insulasi pada subbab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung luas permukaan pipa menggunakan diameter nominal alih-alih diameter luar aktual (OD).</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #2; ASTM C680.</em></p>
  </details>

  <details>
  <summary><h3>B. Rugi panas tersembunyi pada katup, flange, dan fitting terbuka</h3></summary>

  <p><strong>Catatan:</strong> Mengubah daftar katup dan flange terbuka menjadi setara panjang pipa telanjang agar mudah divaluasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir ekuivalen panjang pipa telanjang dari komponen katup dan flange yang sering dibiarkan terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan praktis ekuivalen panjang pipa telanjang (satu gate valve terbuka setara ~0,6–1,5 m pipa telanjang; satu pasangan flange setara ~0,4–0,8 m tergantung ukuran); manfaat jaket insulasi lepas-pasang (removable blanket).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Removable insulation jacket/blanket; equivalent bare pipe length.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah flange dan katup telanjang pada ruang ketel dan rak pipa proses. Prioritaskan pemasangan selimut insulasi lepas-pasang untuk katup yang sering dirawat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua puluh gate valve DN100 yang terbuka setara dengan sekitar 24 m pipa telanjang (~22,5 kW rugi panas kontinu). Latihan: hitung biaya bahan bakar hilang per tahun bila biaya energi termal efektif USD 0,049/kWh (jawaban: USD 8.820/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan ketebalan selimut akustik peredam bising katup.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi survei termografi IR pada subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak mengisolasi katup uap dengan alasan sulit dibuka saat perawatan padahal tersedia jaket velcro/kawat lepas-pasang.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #2.</em></p>
  </details>

  <details>
  <summary><h3>C. Survei termografi inframerah untuk pemetaan hot spots</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan survei termografi terkalibrasi untuk memetakan area kehilangan panas tersembunyi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kamera termal IR guna menemukan insulasi basah, tipis, atau robek yang menurunkan efektivitas termal.</p>
  <h4>Poin bahasan</h4>
  <p>Koreksi emisivitas permukaan jaket aluminium mengilap (emisivitas rendah ~0,05–0,20) vs permukaan logam teroksidasi/cat (~0,80–0,90); deteksi selisih suhu permukaan lebih dari 15 °C di atas area sehat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Infrared thermography (IRT); emissivity ($\varepsilon$); hot spot anomaly.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan survei dari jarak aman saat beban uap penuh. Tempelkan pita hitam beremisivitas diketahui atau ukur dengan termokopel kontak sebagai titik kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaket insulasi pipa 10 bar, area sehat tercatat 42 °C sementara satu segmen sepanjang 3 m terbaca 118 °C akibat wol mineral jenuh air bocor dari atas. Latihan: sebutkan dampak air di dalam insulasi terhadap konduktivitas termal (jawaban: melonjak tajam karena air menggeser udara diam).</p>
  <h4>Batas Cakupan</h4>
  <p>Kamera IR tidak mengukur ketebalan sisa korosi baja di bawah insulasi (ranah inspeksi integritas API RP 583).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke peringatan risiko CUI pada pipa berinsulasi basah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai angka suhu rendah pada layar kamera IR saat membidik jaket aluminium baru yang mengilap memantulkan langit.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ASTM C1055.</em></p>
  </details>

  <details>
  <summary><h3>D. Optimasi ketebalan insulasi ekonomis dan keselamatan sentuh</h3></summary>

  <p><strong>Catatan:</strong> Memastikan ketebalan insulasi memenuhi sekaligus syarat payback energi dan perlindungan luka bakar personel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ketebalan insulasi yang menyeimbangkan biaya investasi awal terhadap penghematan panas dan batas suhu aman kulit.</p>
  <h4>Poin bahasan</h4>
  <p>Batas suhu sentuh keselamatan personel (umumnya &le; 60 °C untuk permukaan logam menurut panduan ASTM C1055); hukum penurunan hasil (diminishing returns) untuk penambahan ketebalan ekstra.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Economic insulation thickness; ASTM C1055 burn threshold (60 °C); simple payback.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya tambahan material+pasang tiap kenaikan 25 mm tebal insulasi terhadap nilai energi yang terselamatkan selama 3–5 tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang insulasi 65 mm wol mineral pada pipa 50 m DN100 menghemat 42,17 kW (setara ~USD 16.530/tahun pada tarif termal efektif USD 0,049/kWh) dengan biaya pasang sekitar USD 5.500 (payback ~4 bulan). Latihan: hitung payback jika biaya pasang naik ke USD 8.265 (jawaban: 6 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan isolasi kriogenik di bawah 0 °C.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi pemulihan panas pada Bab 7–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih insulasi tipis murah hanya untuk menghemat modal awal namun membiarkan permukaan jaket melebihi 75 °C dan membahayakan pekerja.</p>
  <p><em>Sumber: ASTM C680; ASTM C1055; U.S. DOE Tip Sheet #2.</em></p>
  </details>

  <details>
  <summary><h3>E. Pemeliharaan jaket tahan air dan pencegahan penurunan mutu insulasi</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan disiplin pemeliharaan jaket insulasi agar efisiensi termal bertahan lama dan aman dari kebakaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga keawetan investasi insulasi agar tidak cepat rusak akibat hujan, injakan teknisi, dan kebocoran cairan proses.</p>
  <h4>Poin bahasan</h4>
  <p>Tumpang tindih jaket searah gravitasi, penyegelan sambungan, larangan menginjak pipa berinsulasi sebagai pijakan tangga, dan pemeriksaan visual pasca-hujan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Weather barrier; caulking; jacketing overlap; insulation protection.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan inspeksi kerusakan jaket ke daftar periksa rutin operator bulanan. Perbaiki segera jaket penyok sebelum air hujan merembes ke seluruh segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggantian segmen jaket rusak 2 m seharga USD 180 menyelamatkan 10 m insulasi kering senilai USD 1.100 sekaligus mencegah korosi eksternal pipa. Latihan: sebutkan dua alasan mengapa insulasi yang pernah terendam minyak wajib segera diganti (jawaban: hilangnya daya isolasi dan risiko kebakaran spontan/auto-ignition).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail pencegahan korosi di bawah insulasi (CUI) API RP 583 dibahas mendalam pada Buku 48.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan distribusi permukaan sebelum masuk ke pemulihan kondensat pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan insulasi yang telah tersiram kebocoran oli tetap terpasang pada pipa uap panas bersuhu di atas 180 °C.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); API RP 583 (referensi silang).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pemulihan Kondensat dan Sistem Pengembalian ke Ketel</h2></summary>

<p><strong>Catatan:</strong> Setiap liter kondensat yang dibuang ke selokan berarti membuang air olahan mahal, bahan kimia water treatment, dan energi panas sensibel. Bab ini membahas desain operasional dan perhitungan nilai ekonomi pemulihan kondensat.</p>

  <details>
  <summary><h3>A. Nilai ekonomi dan penghematan bahan bakar pemulihan kondensat</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi nilai ganda kondensat sebagai penghemat bahan bakar, air bersih, dan kimia pengolahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi penghematan energi, air makeup, dan kimia pengolahan air dari peningkatan persentase kembalian kondensat.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan entalpi kondensat panas (80–95 °C) terhadap air makeup dingin (25 °C); dampak pengurangan beban bahan bakar ketel, biaya air demineralisasi, dan penurunan laju blowdown.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{rec}} = \dot{m}_{\text{cond}} \cdot (h_{\text{cond}} - h_{\text{mu}})$; $Q_{\text{fuel saved}} = \frac{Q_{\text{rec}}}{\eta_{\text{boiler}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih entalpi tiap kg kondensat yang dikembalikan dibanding air dingin. Bagi dengan efisiensi ketel untuk memperoleh penghematan bahan bakar aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengembalikan 8.000 kg/jam kondensat 90 °C ($h = 377\text{ kJ/kg}$) menggantikan air makeup 25 °C ($h = 104{,}8\text{ kJ/kg}$) memulihkan $604{,}9\text{ kW}$ panas dan menghemat $737{,}7\text{ kW}$ bahan bakar ($\eta = 0{,}82$). Selama 8.000 jam pada USD 0,04/kWh_th, hemat USD 236.054/tahun. Latihan: hitung penghematan per tahun jika suhu kondensat 80 °C ($h = 335\text{ kJ/kg}$) (jawaban: USD 199.644/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka belum menyertakan penghematan tambahan dari biaya bahan kimia dan penurunan biaya pengolahan air limbah panas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi argumen finansial utama proyek pemulihan kondensat pada subbab 7.B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung penghematan kondensat hanya berdasarkan biaya air PDAM murah sambil melupakan kandungan panasnya yang jauh lebih bernilai.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #8; IAPWS-IF97.</em></p>
  </details>

  <details>
  <summary><h3>B. Sistem kondensat gravitasi vs berpompa (listrik dan pump-trap)</h3></summary>

  <p><strong>Catatan:</strong> Memilih sistem pemompaan kondensat panas yang bebas kavitasi dan sesuai area klasifikasi pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode pengangkutan kondensat kembali ke tangki umpan berdasarkan elevasi dan risiko kavitasi.</p>
  <h4>Poin bahasan</h4>
  <p>Return gravitasi alami bila tangki lebih rendah; pompa listrik (perlu NPSH memadai agar bebas kavitasi pada air panas); pompa mekanis bertenaga uap/udara (pressure-powered pump) tanpa risiko kavitasi dan tahan area berbahaya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NPSHA vs NPSHR; vapor pressure; pressure-powered pump (PPP); motive steam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa elevasi titik tertinggi pengembalian kondensat dan suhu air. Jika suhu mendekati 95–100 °C di tangki atmosfer, pertimbangkan pompa mekanis atau peningkatan tinggi statis (head) tangki suplai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penukar kalor di lantai dasar mengalirkan kondensat 95 °C ke tangki deaerator setinggi 8 m; pompa sentrifugal biasa sering kavitasi sehingga diganti pompa mekanis bertenaga uap dengan motive steam minimal 2 bar di atas head balik. Latihan: hitung tekanan statis minimal kolom air 8 m (jawaban: ~0,78 bar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi kurva karakteristik pompa sentrifugal multi-tingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah genangan kondensat dan water hammer pada header balik Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pompa listrik sentrifugal standar untuk memompa kondensat 98 °C dari elevasi rendah tanpa menyediakan NPSH cukup.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>C. Pemantauan kontaminasi kondensat dan proteksi ketel</h3></summary>

  <p><strong>Catatan:</strong> Membangun sistem pengawasan kualitas kondensat daring agar pemulihan tinggi tetap aman bagi ketel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melindungi ketel dari kerusakan kerak atau busa akibat kondensat proses yang tercemar minyak, gula, atau asam.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko kebocoran tabung penukar kalor yang membawa fluida proses masuk ke jalur kondensat; pemantauan konduktivitas, pH, kekeruhan, dan detektor hidrokarbon daring; katup pengalih otomatis (dump valve).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Conductivity probe ($\mu$S/cm); oil-in-water detector; auto-divert valve; contamination threshold.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang sensor konduktivitas dan katup pengalih 3-arah sebelum kondensat masuk tangki umpan. Atur batas alarm agar aliran tercemar segera dibuang sementara sambil memicu penyelidikan kebocoran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kondensat bersih umumnya memiliki konduktivitas &lt; 10–20 $\mu$S/cm. Lonjakan mendadak ke 120 $\mu$S/cm langsung mengaktifkan katup pengalih untuk melindungi ketel dari priming dan carryover. Latihan: sebutkan dampak fatal jika minyak masuk bersama kondensat ke dalam ketel (jawaban: isolasi termal lokal pada tabung ketel yang memicu overheating dan pecah tabung).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas toleransi kimia air umpan eksak mengikuti tekanan operasi ketel dan pedoman ASME/ABMA.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keamanan sistem ketel ketika persentase pemulihan kondensat dinaikkan mendekati 85–95%.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang seluruh kondensat secara permanen hanya karena takut kontaminasi tanpa pernah mempertimbangkan sensor konduktivitas pengaman.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #8.</em></p>
  </details>

  <details>
  <summary><h3>D. Pencegahan water hammer dan perancangan kemiringan pipa balik</h3></summary>

  <p><strong>Catatan:</strong> Mengenali penyebab fisis water hammer pada jalur dua-fasa serta langkah praktis pencegahannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan hentakan air berbahaya pada saluran kondensat dua-fasa (cair + uap flash).</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab utama water hammer kondensat (kantong air dingin bertemu kantong uap flash yang langsung mengembun cepat); kemiringan pipa minimal 1:100 searah aliran; larangan mencampur langsung discharge trap tekanan tinggi ke pipa dingin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Water hammer; two-phase condensate flow; slope 1:100; thermal shock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan peninjauan jalur pipa balik untuk menghilangkan kantong rendah tanpa drain dan sambungan tee tegak lurus yang memicu tumbukan aliran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saluran balik sepanjang 60 m harus memiliki penurunan elevasi kontinu sekitar 0,60 m menuju tangki pengumpul. Latihan: sebutkan dua gejala fisik water hammer yang paling merusak pada jaringan uap (jawaban: lonjakan tekanan sesaat yang memecahkan bodi katup/trap dan rusaknya tumpuan pipa).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis tegangan transien dinamika fluida CFD berada di luar cakupan audit efisiensi ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keselamatan operasi pipa balik dengan manajemen flash steam pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pipa discharge bertekanan tinggi ke bagian bawah tangki kondensat dingin melalui pipa panjang tanpa diffuser atau pemisah flash.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>E. Audit persentase pemulihan dan identifikasi kondensat terbuang</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi titik buang kondensat tersembunyi untuk meningkatkan rasio pengembalian menuju standar terbaik industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung gap antara kondensat aktual yang kembali dan potensi maksimum kondensat bersih di pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan setiap titik buang terbuka (open drain, sump, saluran pendingin); penentuan prioritas penyambungan kembali berdasarkan debit, jarak pipa, dan tingkat kebersihan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Condensate return rate $\% = \frac{\dot{m}_{\text{cond}}}{\dot{m}_s - \dot{m}_{\text{direct}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berjalanlah menyusuri seluruh parit drainase di area produksi untuk mencari kepulan air panas mengalir. Ukur laju alir dengan ember dan stopwatch untuk menghitung potensi jam/tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik menghasilkan 10.000 kg/jam uap (500 kg/jam injeksi langsung), namun hanya 6.100 kg/jam kondensat kembali ($64{,}2\%$). Menangkap 2.400 kg/jam yang sebelumnya terbuang menaikkan rasio ke $89{,}5\%$. Latihan: hitung tambahan volume kondensat bersih yang terkumpul dalam 8.000 jam (jawaban: 19.200 ton/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengadaan pipa balik baru skala besar tetap mempertimbangkan analisis tata letak fasilitas pada Buku 47.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan cairan kondensat dan membuka pemanfaatan uap sekundernya (flash steam) pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai rasio pemulihan kondensat 65% sudah baik padahal standar fasilitas proses tertutup dapat mencapai 85–90%.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #8.</em></p>
  </details>

  <details>
  <summary><h3>F. Integrasi tangki kondensat dan deaerator terhadap risiko back-pressure</h3></summary>

  <p><strong>Catatan:</strong> Menjamin pengembalian kondensat panas tetap aman bagi pompa dan tidak mengganggu kinerja trap lain di jaringan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoordinasikan titik masuk kondensat bertekanan tinggi ke tangki penerima atmosfer atau deaerator agar tidak menimbulkan water hammer maupun lonjakan tekanan balik.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan jalur pengembalian tekanan tinggi dan rendah (dedicated flash tank sebelum tangki atmosfer); ukuran pipa vent tanpa hambatan; kontrol level dan pompa transfer kondensat tahan kavitasi (NPSH tersedia); pencegahan uap masuk ke suction pompa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Back-pressure $P_{\text{back}}$; $\text{NPSH}_a = \frac{P_{\text{tank}} - P_v}{\rho g} + z_{\text{head}} - h_f$; flash steam vent sizing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang kepala statis ($z_{\text{head}}$) tangki kondensat cukup di atas centerline pompa (umumnya $\ge 2$ m untuk suhu dekat titik didih) dan jaga suhu tangki di bawah batas kavitasi desain atau gunakan pompa berpenggerak uap/mekanis bila suhu melebihi 98 °C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk air kondensat pada 95 °C ($P_v = 84{,}5\text{ kPa abs}$, $\rho = 961{,}9\text{ kg/m}^3$) dalam tangki atmosfer ($P_{\text{tank}} = 101{,}3\text{ kPa abs}$), suku tekanan hanya memberi $(101{,}3 - 84{,}5) \times 1.000 / (961{,}9 \times 9{,}81) = 1{,}78\text{ m}$ head. Dengan tinggi elevasi 2,0 m dan rugi friksi 0,5 m, $\text{NPSH}_a = 3{,}28\text{ m}$. Latihan: hitung penurunan $\text{NPSH}_a$ jika suhu naik menjadi 99 °C ($P_v = 97{,}8\text{ kPa abs}$, $\rho = 959{,}0\text{ kg/m}^3$) (jawaban: turun $\approx 1{,}41\text{ m}$, dari $3{,}28\text{ m}$ menjadi $1{,}87\text{ m}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan struktur sipil rangka dudukan tangki atau analisis dinamika transien water hammer 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemulihan kondensat Bab 7 langsung ke skema pemanfaatan flash steam pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan keluaran kondensat bertekanan 10 bar langsung ke pipa pengembalian atmosfer bersama trap kecil sehingga back-pressure memblokir drainase peralatan rendah.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pemanfaatan Flash Steam dari Kondensat Bertekanan</h2></summary>

<p><strong>Catatan:</strong> Ketika kondensat bertekanan tinggi dilepas ke tekanan lebih rendah, sebagian cairannya langsung menguap menjadi flash steam. Bab ini mengajarkan cara menghitung fraksi flash steam dan menangkapnya kembali ke proses tekanan rendah.</p>

  <details>
  <summary><h3>A. Termodinamika pembentukan flash steam dan rumus fraksi uap</h3></summary>

  <p><strong>Catatan:</strong> Membedakan secara kuantitatif kepulan flash steam alami dari uap bocor menggunakan perhitungan fraksi isentalpik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase massa kondensat yang menguap seketika ketika tekanannya diturunkan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip proses isentalpik ($h_1 = h_2$) saat melewati steam trap; pelepasan kelebihan panas sensibel cairan menjadi panas laten pada tekanan rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$x_{\text{flash}} = \frac{h_{f,1} - h_{f,2}}{h_{fg,2}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil $h_{f,1}$ pada tekanan absolut hulu, lalu ambil $h_{f,2}$ dan $h_{fg,2}$ pada tekanan absolut tujuan (bejana flash atau atmosfer).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kondensat 10 bar abs ($h_{f,1} = 762{,}8\text{ kJ/kg}$) yang dilepas ke atmosfer ($h_{f,2} = 419{,}1$, $h_{fg,2} = 2.256{,}4$) menghasilkan $x_{\text{flash}} = (762{,}8 - 419{,}1)/2.256{,}4 = 15{,}23\%$. Jika dilepas ke 4 bar abs ($h_{f,3} = 604{,}7$, $h_{fg,3} = 2.133{,}4$), hasilnya $7{,}41\%$. Latihan: hitung massa flash steam dari 2.000 kg/jam kondensat 10 bar ke atmosfer (jawaban: 304,6 kg/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Kondensat yang sudah terdinginkan di bawah suhu jenuh tekanan hulu (subcooled) akan menghasilkan persentase flash lebih kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rumus inti untuk desain operasional flash vessel pada subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kepulan uap putih di pipa vent tangki kondensat sebagai kebocoran trap padahal itu adalah flash steam alami.</p>
  <p><em>Sumber: IAPWS-IF97; Spirax Sarco; U.S. DOE Steam Tip Sheet #3.</em></p>
  </details>

  <details>
  <summary><h3>B. Konsep pemisahan pada flash vessel dan integrasi ke header LP</h3></summary>

  <p><strong>Catatan:</strong> Memastikan kesepadanan profil beban uap tekanan rendah sebelum membangun sistem pemulihan flash steam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan tangki pemisah flash steam untuk memasok uap bertekanan rendah tanpa membakar bahan bakar ekstra.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi flash vessel: menurunkan kecepatan aliran agar tetesan air jatuh ke bawah sementara uap kering naik keluar melalui puncak ke header LP atau deaerator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Flash vessel; steam velocity limit (&lt; 3 m/s); pressure relief protection; LP demand match.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kapasitas beban pengguna uap tekanan rendah selalu lebih besar daripada produksi flash steam minimum agar tidak terjadi tekanan berlebih yang membuang uap lewat katup pengaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 4.000 kg/jam kondensat 10 bar yang diturunkan ke 4 bar abs ($7{,}41\%$), dihasilkan 296,4 kg/jam uap LP gratis yang menghemat sekitar 210 kW beban ketel. Latihan: hitung penghematan tahunan (8.000 jam) jika 296,4 kg/jam dinilai USD 32,52/ton (jawaban: USD 77.111/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ketebalan mekanis cangkang bertekanan flash vessel tunduk pada ASME VIII Div. 1 dan Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan keseimbangan pasokan-permintaan header LP pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang flash vessel untuk menghasilkan uap LP 2 bar ketika tidak ada satu pun peralatan proses di sekitarnya yang membutuhkan uap 2 bar.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #3; Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>C. Pemulihan panas flash steam pada deaerator dan pemanas air makeup</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan deaerator sebagai penyerap flash steam paling handal untuk memangkas beban uap hidup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan uap flash langsung untuk memanaskan air umpan ketel dan membuang oksigen terlarut.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan deaerator sebagai penerima flash steam yang stabil sepanjang hari; kontrol tekanan balik dengan katup spill-over (backpressure valve) menuju kondensor uap atau vent.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deaerator; spill-over valve; backpressure control; oxygen stripping.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arahkan keluaran atas flash vessel ke jalur suplai uap deaerator bertekanan rendah (~1,2–1,5 bar abs) dan sediakan katup PRV cadangan bila suplai flash kurang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasok 300 kg/jam flash steam ke deaerator langsung mengurangi bukaan katup uap hidup dari header utama sebesar volume yang sama. Latihan: mengapa tangki umpan tidak boleh melampaui suhu operasi maksimum pompa umpan (jawaban: risiko kavitasi pompa umpan ketel).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan kimia oxygen scavenger (sulfit/hidrazin).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke optimasi suhu air umpan dan efisiensi ketel pada Bab 2 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalirkan seluruh flash steam tanpa kontrol tekanan sehingga suhu tangki air umpan berfluktuasi tajam dan mengganggu pompa.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Kondensor uap vent (vent condenser) untuk kehilangan flash tersisa</h3></summary>

  <p><strong>Catatan:</strong> Memakai vent condenser sebagai solusi praktis ketika uap flash tidak ekonomis dikirim ke header LP jarak jauh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangkap sisa panas dari pipa vent tangki kondensat terbuka ketika tidak ada beban uap LP dekat tangki.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip penukar kalor vent condenser menggunakan air makeup dingin sebagai penyerap panas agar uap flash mengembun dan menetes kembali ke tangki.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vent condenser; heat recovery; makeup preheating; plume abatement.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah terdapat kepulan uap permanen dari pipa vent tangki. Ukur aliran air makeup harian yang melewati area tangki untuk melihat kecukupan pendinginan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menangkap 200 kg/jam flash steam yang sebelumnya terbuang ke udara menggunakan air makeup dingin menaikkan suhu air makeup sekitar 15–20 °C dan menghilangkan polusi uap putih di atap gedung. Latihan: hitung penghematan air suling jika seluruh 200 kg/jam kembali menjadi cairan selama 8.000 jam (jawaban: 1.600 ton air/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Rancangan termal pelat/tabung internal vent condenser merupakan lingkup Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi kehilangan air dan energi dari tangki pengumpul Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengarahkan pipa vent tangki kondensat ke saluran air hujan bawah tanah untuk menyembunyikan kepulan uap tanpa menangkap panasnya.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Steam Tip Sheet #3.</em></p>
  </details>

  <details>
  <summary><h3>E. Evaluasi ekonomi pemulihan flash steam dan batasan operasional</h3></summary>

  <p><strong>Catatan:</strong> Memastikan tekanan flash vessel tetap memberi selisih tekanan aman bagi seluruh steam trap hulu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelayakan finansial proyek flash steam dibandingkan perbaikan berbiaya lebih rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen biaya (vessel, pipa, katup kontrol, isolasi, safety valve), risiko backpressure ke steam trap hulu, serta ambang payback minimal proyek.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Flash recovery payback; backpressure margin; safety relief valve.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh steam trap yang bermuara ke flash vessel memiliki tekanan hulu minimal 1,5–2× tekanan vessel agar pembuangan kondensat tidak terhambat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya instalasi sistem flash vessel adalah USD 45.000 dan penghematan bahan bakar USD 77.111/tahun, masa balik modalnya hanya 7,0 bulan. Latihan: hitung payback jika penghematan turun menjadi USD 30.000/tahun (jawaban: 18,0 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan perubahan insentif pajak efisiensi energi nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penyeimbang keputusan portofolio proyek penghematan energi pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Meningkatkan tekanan flash vessel terlalu tinggi sehingga trap bertekanan menengah di dekatnya berhenti membuang kondensat (stall).</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #3.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Optimasi Boiler Blowdown dan Pemulihan Panasnya</h2></summary>

<p><strong>Catatan:</strong> Blowdown menjaga kadar padatan terlarut (TDS) air ketel agar tidak terjadi priming dan kerak, tetapi membuang air panas bertekanan tinggi. Bab ini memodelkan laju blowdown optimal dan cara memulihkan panasnya.</p>

  <details>
  <summary><h3>A. Neraca TDS dan perhitungan persentase blowdown minimum</h3></summary>

  <p><strong>Catatan:</strong> Menghitung laju blowdown minimum secara matematis agar air panas tidak terbuang berlebihan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju blowdown yang benar-benar dibutuhkan berdasarkan mutu air umpan dan batas TDS ketel.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan langsung antara $TDS_{\text{fw}}$ (air umpan gabungan makeup + kondensat) dan batas maksimum $TDS_{\max}$ sesuai tekanan ketel dan pedoman produsen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$BD\% = \frac{TDS_{\text{fw}}}{TDS_{\max} - TDS_{\text{fw}}} \times 100\%$; $\dot{m}_{\text{bd}} = \dot{m}_s \cdot \frac{BD\%}{100}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur $TDS$ air umpan dan air ketel secara rutin. Hitung $BD\%$ teoretis dan bandingkan terhadap bukaan katup blowdown aktual di lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk produksi uap 10.000 kg/jam, $TDS_{\text{fw}} = 250\text{ ppm}$, dan batas $TDS_{\max} = 3.000\text{ ppm}$, perhitungan Python menghasilkan $BD\% = 9{,}09\%$ ($909{,}1\text{ kg/jam}$). Bila batas dinaikkan aman ke $3.500\text{ ppm}$, $BD\%$ turun ke $7{,}69\%$. Latihan: hitung pengurangan aliran blowdown (jawaban: 140 kg/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas kimia silika, alkalinitas, dan fosfat tetap harus dipatuhi selain nilai TDS total.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke manfaat pemulihan kondensat murni pada Bab 7 untuk menekan $TDS_{\text{fw}}$.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka katup blowdown kontinu secara tetap berdasarkan kebiasaan lama meskipun rasio kondensat bersih telah naik drastis.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #9; ASME/ABMA guidelines.</em></p>
  </details>

  <details>
  <summary><h3>B. Blowdown otomatis berbasis konduktivitas vs manual berkala</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan fungsi kontrol TDS otomatis dan pembuangan lumpur dasar guna mencegah pemborosan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan stabilitas TDS dan penghematan energi menggunakan kontrol blowdown kontinu otomatis.</p>
  <h4>Poin bahasan</h4>
  <p>Kelemahan blowdown manual (osilasi TDS tinggi-rendah yang boros panas atau rawan carryover); keunggulan sensor konduktivitas inline dengan katup kontrol termodulasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Automatic surface blowdown; bottom blowdown (lumpur); TDS setpoint band.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan blowdown permukaan kontinu otomatis untuk mengendalikan TDS, sedangkan blowdown dasar (bottom) hanya dilakukan singkat periodik untuk membuang endapan lumpur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan dari manual (rata-rata blowdown 11%) ke kontrol otomatis presisi (setpoint 8%) pada ketel 10 ton/jam menghemat 300 kg/jam air jenuh 180 °C. Latihan: sebutkan mengapa blowdown dasar berdurasi lama sangat tidak efisien (jawaban: membuang banyak air panas tanpa menurunkan lumpur jauh lebih baik dari semburan singkat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman PID controller katup modulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menurunkan rugi bahan bakar dasar pada neraca ASME PTC 4 Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan katup blowdown dasar bocor perlahan (passing) tanpa terdeteksi karena saluran buangnya tertutup di bawah lantai.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #9; Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>C. Pengaruh peningkatan kualitas air makeup terhadap blowdown</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi pengaruh langsung mutu air umpan terhadap siklus konsentrasi dan energi terbuang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana pemurnian air (RO/softener) atau kembalian kondensat memangkas energi yang terbuang.</p>
  <h4>Poin bahasan</h4>
  <p>Dampak penurunan $TDS_{\text{fw}}$ dari 250 ppm menjadi 50 ppm melalui penambahan RO atau kenaikan kembalian kondensat bersih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cycles of concentration $COC = \frac{TDS_{\text{boiler}}}{TDS_{\text{fw}}}$; inverse energy savings.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang $BD\%$ dan total tonase air panas terbuang bila air umpan dimurnikan. Bandingkan penghematan energi ketel terhadap biaya operasi membran RO.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan $TDS_{\text{fw}}$ dari 250 ppm ke 50 ppm (dengan $TDS_{\max} = 3.000\text{ ppm}$) memangkas $BD\%$ dari $9{,}09\%$ turun drastis menjadi $1{,}69\%$ (turun ~81%). Latihan: hitung $COC$ pada kedua kondisi tersebut (jawaban: 12 kali vs 60 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengoperasian kimia resin penukar ion dan membran RO berada di luar lingkup efisiensi termal ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan manfaat ekonomi pengolahan air dengan efisiensi bahan bakar Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung penghematan air saat mengevaluasi proyek RO tanpa memasukkan penghematan panas blowdown.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Pemulihan panas blowdown dua tahap: flash tank dan heat exchanger</h3></summary>

  <p><strong>Catatan:</strong> Merangkai pemulihan panas blowdown dua tahap untuk efisiensi maksimum dan pendinginan limbah aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangkap kembali hampir seluruh energi air blowdown sebelum dibuang ke instalasi pengolah limbah.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1: flash steam tank untuk mengambil ~15% uap bersih ke deaerator; Tahap 2: heat exchanger air-ke-air untuk memanaskan awal air makeup dingin dari sisa air blowdown ~100 °C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{bd hx}} = \dot{m}_{\text{liquid}} \cdot c_p \cdot (T_{\text{in}} - T_{\text{out}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rangkaian seri: katup blowdown, ke flash tank, lalu ke penukar kalor makeup, hingga suhu buang aman (&lt; 45–50 °C untuk drainase).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 909 kg/jam blowdown 10 bar abs: tahap 1 menghasilkan ~138 kg/jam flash steam (~15,2%); sisa 771 kg/jam air 100 °C didinginkan ke 40 °C memulihkan $771/3.600 \times 4{,}18 \times 60 = 53{,}7\text{ kW}$ panas tambahan. Latihan: hitung suhu buang akhir jika efisiensi penukar kalor ditingkatkan agar pulih 62,7 kW (jawaban: ~30 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan luas pelat/tabung internal penukar kalor mengacu pada Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep pemulihan flash steam Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang air blowdown bersuhu 100 °C langsung ke parit drainase beton sehingga merusak saluran dan membahayakan lingkungan.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #9; Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>E. Evaluasi penghematan energi dan payback proyek blowdown recovery</h3></summary>

  <p><strong>Catatan:</strong> Memastikan kapasitas dan jam operasi blowdown mencukupi sebelum berinvestasi pada skid recovery.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kelayakan finansial instalasi kontrol TDS otomatis dan sistem pemulihan panas blowdown.</p>
  <h4>Poin bahasan</h4>
  <p>Total penghematan tahunan gabungan (panas flash + panas penukar kalor + penurunan konsumsi air/kimia); biaya instalasi peralatan dan pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simple payback $= \frac{C_{\text{cap}}}{S_{\text{thermal}} + S_{\text{water}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai uang tahunan untuk kedua tahap pemulihan energi serta bandingkan terhadap modal investasi paket skid otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Paket pemulihan panas blowdown berbiaya USD 30.000 yang menghemat USD 28.000/tahun memiliki masa balik modal ~12,9 bulan. Latihan: hitung payback jika biaya instalasi pipa mencapai USD 39.000 (jawaban: ~16,7 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi finansial sederhana tanpa menghitung pajak depresiasi korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Masuk ke pemeringkatan portofolio proyek energi pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun sistem pemulihan panas mahal pada ketel kecil yang blowdown-nya hanya berjalan 1 jam per hari.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #9.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pengurangan Beban Uap Berlebih dan Optimasi Tekanan Operasi</h2></summary>

<p><strong>Catatan:</strong> Banyak pabrik mengoperasikan ketel dan header pada tekanan jauh lebih tinggi daripada kebutuhan sebenarnya, sehingga meningkatkan rugi kebocoran, flash steam, dan suhu cerobong. Bab ini membahas strategi penurunan tekanan terkendali.</p>

  <details>
  <summary><h3>A. Dampak penurunan tekanan ketel terhadap rugi-rugi sistem</h3></summary>

  <p><strong>Catatan:</strong> Memetakan efek penurunan tekanan terhadap efisiensi ketel, kebocoran, dan rugi radiasi secara serentak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan empat sumber penghematan sekaligus ketika tekanan pembangkitan uap diturunkan mendekati kebutuhan minimum proses.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan suhu gas buang cerobong (efisiensi ketel naik), penurunan laju kebocoran uap (Napier linear terhadap $P$), penurunan rugi panas permukaan pipa (suhu jenuh turun), serta penurunan fraksi flash steam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T_{\text{sat}}$; Napier linear ratio $\frac{P_2}{P_1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi peralatan proses yang membutuhkan tekanan tertinggi (critical user) lalu ukur apakah margin tekanan ketel dapat diturunkan 1–2 bar tanpa mengganggu produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan tekanan header dari 10 bar abs ($T_{\text{sat}} = 179{,}9\text{ °C}$) ke 8 bar abs ($170{,}4\text{ °C}$) menurunkan laju kebocoran lubang tetap sebesar 20% dan suhu dinding pipa turun 9,5 °C. Latihan: hitung persen penghematan laju kebocoran bila tekanan diturunkan dari 12 bar abs ke 9 bar abs (jawaban: 25%).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji penurunan tekanan tidak boleh melampaui batas carry-over ketel (kecepatan lepas uap di drum naik saat densitas turun).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengaturan header bertingkat pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan tekanan ketel secara drastis dalam satu hari tanpa memverifikasi kemampuan aliran katup kontrol proses (Cv).</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #4.</em></p>
  </details>

  <details>
  <summary><h3>B. Identifikasi pengguna tekanan tertinggi dan hambatan penurunan tekanan</h3></summary>

  <p><strong>Catatan:</strong> Mendeteksi bottleneck tekanan melalui profil pengukuran aktual dari ketel sampai titik pakai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan peralatan bottleneck yang memaksa seluruh sistem bertahan pada tekanan tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengguna kritis (mis. reaktor suhu tinggi, injeksi stripper, turbin); verifikasi apakah masalah sebenarnya hanyalah pipa cabang terlalu kecil atau strainer tersumbat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pressure profile audit; bottleneck equipment; line pressure drop $\Delta P$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang pengukur tekanan terkalibrasi di outlet ketel, header utama, dan inlet tiap peralatan pengguna utama pada saat beban puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari audit terlihat hanya 1 autoclave kecil (8% total beban) yang meminta 9 bar, sementara 92% pabrik cukup memakai 5 bar. Mengganti pemanas khusus lokal dapat memungkinkan seluruh ketel utama turun tekanan. Latihan: sebutkan kerugian jika 1 beban kecil memaksa 10 ton/jam uap dibangkitkan lebih tinggi (jawaban: pemborosan energi distribusi di seluruh jalur).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain ulang ukuran pipa cabang baru (domain CAD/pipa).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke optimasi pemanfaatan PRV vs turbin tekanan balik pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan angka tekanan pada label spesifikasi lama peralatan tanpa menguji tekanan aktual proses.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #4; Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>C. Pemangkasan uap idle, beban mati, dan deadleg aktif</h3></summary>

  <p><strong>Catatan:</strong> Mengungkap beban uap tersembunyi melalui audit jam non-produksi (baseload test).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus aliran uap yang mengalir terus-menerus ke peralatan yang sedang tidak memproduksi.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan katup isolasi otomatis pada unit batch saat standby; pemotongan atau isolasi mati (blind) deadleg panjang yang tetap panas tanpa fungsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Idle steam load; deadleg elimination; automated isolation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit sistem uap pada akhir pekan saat pabrik berhenti berproduksi untuk membaca beban dasar (baseload) yang seharusnya minimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji akhir pekan mengungkap 1.200 kg/jam uap tetap mengalir ke 3 tangki kosong dan 2 jalur tracing musim dingin yang lupa dimatikan. Latihan: hitung penghematan biaya jika beban mati 1.200 kg/jam dimatikan 2.000 jam/tahun pada USD 32,52/ton (jawaban: USD 78.048/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Jalur yang berfungsi untuk pemanasan darurat proteksi beku tetap dipertahankan sesuai kebutuhan iklim.</p>
  <h4>Keterkaitan</h4>
  <p>Menurunkan beban dasar energi pada analisis tren EnPI Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan jalur uap ke gedung yang sudah dibongkar tetap terbuka hanya karena katup utamanya macet.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ISO 50001:2018.</em></p>
  </details>

  <details>
  <summary><h3>D. Penggunaan uap bertekanan lebih rendah untuk proses pemanasan</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan kenaikan panas laten uap tekanan rendah untuk pemanasan bersuhu moderat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi peluang pemindahan pengguna panas sensibel/suhu moderat dari header HP ke header LP.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan panas laten uap bertekanan rendah yang justru lebih tinggi ($h_{fg}$ di 4 bar abs = 2.133 kJ/kg vs 10 bar abs = 2.014 kJ/kg) pada suhu memadai untuk pemanas air dan pengering.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Latent heat advantage; LP migration; heat transfer area check.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kecukupan beda suhu LMTD penukar kalor saat uap diturunkan tekanannya; pastikan pipa masuk dan trap mampu melewatkan volume spesifik lebih besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memanaskan air proses dari 30 °C ke 70 °C, uap 4 bar abs ($T_{\text{sat}} = 143{,}6\text{ °C}$) sudah memberi margin $\Delta T$ sangat lebar sekaligus menyediakan panas laten 5,9% lebih tinggi per kg dibanding 10 bar. Latihan: hitung selisih $h_{fg}$ per kg (jawaban: 119,1 kJ/kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ulang dimensi permukaan penukar kalor untuk pemindahan tekanan rendah mengikuti Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keseimbangan header HP/MP/LP pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uap 10 bar untuk memanaskan air sanitasi 60 °C sehingga membebani trap dan menghasilkan flash steam tinggi.</p>
  <p><em>Sumber: IAPWS-IF97; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>E. Uji coba bertahap penurunan tekanan dan validasi keselamatan</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan uji penurunan tekanan bertahap dengan pemantauan bukaan katup kontrol proses.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan protokol langkah demi langkah penurunan tekanan agar stabilitas proses tetap terjaga.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan bertahap 0,2–0,5 bar per langkah sambil memantau suhu proses, tinggi air drum ketel, arus pompa, dan respons katup PRV/kontrol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Step-down trial; drum swell check; control valve % open.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan batas alarm rendah, siapkan rencana rollback cepat jika kualitas produk terpengaruh, dan sosialisasikan pada operator setiap shift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan tekanan bertahap 0,5 bar tiap 3 hari dari 10 bar ke 8,5 bar berhasil tanpa satu pun keluhan suhu produk serta menurunkan laju konsumsi bahan bakar ketel ~1,8%. Latihan: tanda apa yang muncul pada bukaan katup kontrol jika tekanan sudah terlalu rendah (jawaban: bukaan katup mendekati 90–100% terus-menerus).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyetelan ulang pegas katup pengaman (PSV) tanpa izin inspektur berwenang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup optimasi sisi tekanan sebelum masuk ke pemanfaatan daya mekanis PRV pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan tekanan ketel 3 bar sekaligus saat shift malam tanpa memberi tahu operator unit produksi hilir.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #4.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Katup Penurun Tekanan (PRV) dan Turbin Tekanan Balik (BPST)</h2></summary>

<p><strong>Catatan:</strong> Penurunan tekanan uap melalui PRV bersifat isentalpik sehingga membuang potensi kerja mekanis (eksergi). Bab ini membandingkan kinerja PRV terhadap peluang kogenerasi menggunakan Back-Pressure Steam Turbine (BPST).</p>

  <details>
  <summary><h3>A. Evaluasi efisiensi eksergi pada stasiun PRV eksisting</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi stasiun PRV beraliran besar sebagai target konversi energi ke listrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai besarnya potensi kerja mekanis yang hilang akibat pencekikan uap melintasi katup PRV.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan proses isentalpik ($h_1 = h_2$, rugi eksergi besar) di PRV vs ekspansi isentropik ideal di turbin uap; efek superheating ringan uap jenuh setelah melewati PRV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Isenthalpic expansion; exergy destruction; superheat gain $\Delta T_{\text{sh}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat laju alir rata-rata harian dan rasio tekanan hulu-hilir ($P_1 / P_2$) pada setiap stasiun PRV pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Stasiun PRV yang menurunkan 15.000 kg/jam uap dari 10 bar abs ke 4 bar abs terus-menerus membuang potensi daya listrik ratusan kW selama 8.000 jam/tahun. Latihan: sebutkan dampak termal bila uap jenuh melewati PRV isentalpik (jawaban: menjadi sedikit lewat jenuh/superheated).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain mekanis internal katup kendali globa maupun analisis kebisingan akustik aerodinamis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penyaringan kelayakan turbin tekanan balik pada subbab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi pada stasiun PRV tidak ada yang hilang karena total entalpi sebelum dan sesudah katup sama.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #11; IAPWS-IF97.</em></p>
  </details>

  <details>
  <summary><h3>B. Estimasi daya listrik dari turbin tekanan balik (BPST)</h3></summary>

  <p><strong>Catatan:</strong> Menaksir daya listrik realistis pengganti PRV menggunakan parameter entropi konstan dan efisiensi turbin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya listrik kotor yang dapat dibangkitkan bila PRV diganti turbin uap tekanan balik.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan daya turbin berdasarkan penurunan entalpi isentropik ($\Delta h_s$), efisiensi isentropik turbin ($\eta_t$), dan efisiensi generator ($\eta_g$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$W_{\text{el}} = \dot{m}_s \cdot \Delta h_s \cdot \eta_t \cdot \eta_g$ (kW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil $\Delta h_s$ dari tabel/diagram Mollier antara $P_1$ dan $P_2$ pada entropi konstan; gunakan $\eta_t \approx 0{,}55$–$0{,}70$ untuk turbin skala kecil-menengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aliran $\dot{m}_s = 15.000\text{ kg/jam}$ ($4{,}17\text{ kg/s}$), misalkan $\Delta h_s = 150\text{ kJ/kg}$, $\eta_t = 0{,}60$, dan $\eta_g = 0{,}94$, daya listrik adalah $4{,}17 \times 150 \times 0{,}60 \times 0{,}94 = 352{,}5\text{ kW}$. Latihan: hitung produksi listrik tahunan untuk 8.000 jam (jawaban: 2.820.000 kWh).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan tidak mencakup desain rotor, bantalan, dan sistem pelumasan turbin (ranah mesin berputar/Buku 36).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung bagi beban daya listrik PLN pada neraca utilitas Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan laju alir uap dengan efisiensi generator saja tanpa memasukkan efisiensi isentropik turbin aktual.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); Steam Tip Sheet #11.</em></p>
  </details>

  <details>
  <summary><h3>C. Desuperheating dan perlindungan uap proses hilir PRV/BPST</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan kualitas uap jenuh pasca-ekspansi agar pemanasan proses tetap maksimal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga temperatur uap keluar PRV atau turbin agar tetap sesuai kebutuhan pemanasan proses.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip spray water desuperheater; rasio air pendingin untuk menurunkan suhu uap lewat jenuh kembali mendekati suhu jenuh guna meningkatkan koefisien transfer panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{m}_w = \dot{m}_s \cdot \frac{h_{\text{in}} - h_{\text{target}}}{h_{\text{target}} - h_w}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jarak pipa lurus memadai di hilir nosel semprot agar air benar-benar menguap seluruhnya sebelum menyentuh elbow atau sensor suhu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uap yang turun dari 20 bar ke 4 bar sering menjadi lewat jenuh; menyemprotkan sekitar 3–5% massa air kondensat panas mengembalikan kondisi jenuh optimal. Latihan: mengapa air makeup keras tidak boleh dipakai pada desuperheater (jawaban: meninggalkan kerak padat pada pipa dan turbin).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan pola butiran atomisasi nosel semprot.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin efisiensi peralatan pemanas proses di hilir header tekanan rendah (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan uap lewat jenuh 40 °C masuk ke penukar kalor permukaan tanpa desuperheating sehingga koefisien perpindahan panas turun.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Konfigurasi paralel PRV cadangan dan kontrol tekanan header</h3></summary>

  <p><strong>Catatan:</strong> Menata setpoint paralel turbin dan PRV agar suplai uap proses tidak pernah terputus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga keandalan pasokan uap proses ketika turbin BPST mengalami perjalanan darurat (trip) atau perawatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaturan PRV paralel bertekanan setpoint sedikit lebih rendah (0,2–0,3 bar di bawah setpoint header LP) sehingga otomatis membuka seketika saat turbin turun beban.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Split-range control; backpressure setpoint; failover response.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji fungsi buka cepat PRV cadangan secara berkala pada saat pengujian rutin keselamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika header LP dijaga 4,0 bar g oleh turbin BPST, PRV paralel disetel pada 3,8 bar g agar selalu siaga menutup kekurangan pasokan saat permintaan melonjak. Latihan: apa yang terjadi jika PRV disetel lebih tinggi 4,2 bar g (jawaban: PRV akan mengambil alih seluruh aliran sehingga turbin menganggur).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain logic interlok PLC/DCS turbin penggerak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kestabilan header bertingkat yang dibahas pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas stasiun PRV lama sepenuhnya setelah memasang turbin BPST sehingga pabrik berhenti total saat turbin dirawat.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #11.</em></p>
  </details>

  <details>
  <summary><h3>E. Screening kelayakan finansial BPST vs PRV biasa</h3></summary>

  <p><strong>Catatan:</strong> Menghitung spark spread realistis sebelum menyetujui proyek turbin tekanan balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas minimum aliran uap, beda tekanan, dan tarif listrik agar investasi BPST layak secara ekonomi.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya modal (turbin, generator, gearbox, panel sinkronisasi, pipa bypass) dibanding penghematan tagihan listrik tahunan dikurangi energi uap ekstra (~5–10% akibat kerja diekstrak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Net savings $= (W_{\text{el}} \cdot C_{\text{elec}}) - (W_{\text{el}}/\eta_g/\eta_b \cdot C_{\text{fuel}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio harga listrik per kWh terhadap harga bahan bakar per kWh termal (spark spread); proyek BPST sangat menarik bila rasio &gt; 2,5–3,0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tarif listrik USD 0,10/kWh dan biaya bahan bakar efektif USD 0,04/kWh_th, produksi 352,5 kW menghasilkan penghematan bersih tahunan sekitar USD 160.000/tahun sebelum biaya perawatan. Latihan: hitung penghematan kotor listrik untuk 2.820.000 kWh pada USD 0,10/kWh (jawaban: USD 282.000/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan insentif karbon atau tarif interkoneksi jual listrik ke grid.</p>
  <h4>Keterkaitan</h4>
  <p>Dimasukkan ke ranking proyek energi pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang BPST pada stasiun PRV yang alirannya sangat fluktuatif dan sering berhenti sehingga turbin bekerja pada efisiensi buruk.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheet #11.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Keseimbangan Header Uap Bertingkat (HP, MP, LP)</h2></summary>

<p><strong>Catatan:</strong> Jaringan header uap bertingkat rentan terhadap kelebihan uap tekanan rendah (venting) maupun defisit mendadak. Bab ini membahas penyusunan neraca header HP/MP/LP dan pengendalian pembuangan uap ke atmosfer.</p>

  <details>
  <summary><h3>A. Arsitektur neraca header uap HP, MP, dan LP</h3></summary>

  <p><strong>Catatan:</strong> Membuat neraca tiga tingkat tekanan pada beragam kondisi beban guna mendeteksi venting uap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan seluruh sumber pasokan dan beban konsumsi pada setiap tingkat tekanan header.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber HP (ketel/HRSG), konsumen HP (turbin penggerak/reaktor), transfer antar-header (PRV/BPST), sumber LP (flash vessel/exhaust turbin), serta katup buang berlebih (vent).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum \dot{m}_{\text{in},i} = \sum \dot{m}_{\text{out},i}$ pada setiap level header $i \in \{HP, MP, LP\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel matriks tiga baris (HP, MP, LP) untuk kondisi beban puncak, normal, dan beban rendah musim dingin/malam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Header LP menerima 3.500 kg/jam dari exhaust turbin dan 1.500 kg/jam dari PRV sementara beban proses 5.000 kg/jam (seimbang). Saat proses turun ke 3.000 kg/jam, muncul surplus 500 kg/jam yang berisiko terbuang lewat vent. Latihan: hitung persen pemborosan jika 500 kg/jam terbuang ke udara dari total 5.000 kg/jam (jawaban: 10%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi penurunan tekanan hidrolika pipa cabang (ranah desain jaringan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gambaran menyeluruh yang mengikat Bab 8 (flash), Bab 10 (optimasi P), dan Bab 11 (BPST).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa neraca rata-rata bulanan sehingga venting harian saat pergantian shift batch tidak terdeteksi.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ISO 50001:2018.</em></p>
  </details>

  <details>
  <summary><h3>B. Menghilangkan venting uap berlebih dari header LP</h3></summary>

  <p><strong>Catatan:</strong> Mengubah penggerak turbin/motor secara taktis untuk menyeimbangkan header LP tanpa membuang uap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi akar penyebab katup vent atmosfer terbuka dan strategi teknis menghilangkannya.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran beban dari turbin uap ke motor listrik (swing drive), pengalihan uap ke deaerator/pemanas air umpan, serta modulasi otomatis PRV dan exhaust turbin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Steam venting; swing drive; dump condenser; steam balance controller.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur durasi dan estimasi laju uap yang keluar dari katup vent/silencer atap selama 7 hari penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengalihkan 1 pompa berdaya 110 kW dari penggerak turbin uap ke motor listrik saat surplus LP memangkas 1.200 kg/jam uap terbuang ke udara (hemat ~USD 39.000/tahun pada 1.000 jam surplus). Latihan: sebutkan dampak akustik dan lingkungan bila vent LP dibiarkan membuka terus (jawaban: kebisingan tinggi dan polusi termal/plume).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan proteksi motor listrik cadangan ditangani tim kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan rugi massa tak tercatat pada neraca Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup manual katup vent pengaman tanpa mengalihkan kelebihan pasokan uap sehingga tekanan header naik berbahaya.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>C. Drainase header utama, kantong air (drip leg), dan separator</h3></summary>

  <p><strong>Catatan:</strong> Memastikan tata letak drip leg dan cabang atas header menjaga kualitas uap kering.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah akumulasi kondensat pada header distribusi agar uap kering dan bebas water hammer.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak antar-drip leg pada jalur lurus (umumnya 30–50 m dan di tiap titik naik/rendah), ukuran diameter kantong drip leg, serta fungsi separator kelembapan di hilir ketel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Drip leg spacing; moisture separator; condensate pocket; entrainment.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit setiap jalur pipa utama sepanjang rak pabrik untuk memastikan seluruh drip leg memiliki trap berfungsi baik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Header DN200 sepanjang 200 m membutuhkan minimal 5 titik drip leg aktif dengan trap inverted bucket atau F&amp;T yang diuji setiap 6 bulan. Latihan: mengapa pipa cabang ke peralatan proses selalu diambil dari puncak header utama (jawaban: agar hanya mengambil uap kering dan meninggalkan kondensat di dasar).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail kekuatan struktural penyangga pipa tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah uap basah merusak efisiensi proses seperti dijelaskan pada Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan cabang pemakaian uap langsung dari sisi bawah header utama sehingga air kondensat ikut masuk ke penukar kalor.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Manajemen pemanasan awal header (warm-up) saat start-up</h3></summary>

  <p><strong>Catatan:</strong> Menertibkan prosedur warm-up agar header aman dari water hammer dan bebas bypass uap pasca-start.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kejutan termal dan kehilangan uap berlebih saat menyalakan header dingin.</p>
  <h4>Poin bahasan</h4>
  <p>Pembukaan katup bypass warm-up kecil secara bertahap; pembuangan udara awal melalui air vent otomatis; penutupan kembali drain manual setelah uap kering mengalir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Warm-up rate; bypass crack-open; thermal expansion; vent closure.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar periksa start-up yang mencantumkan perintah wajib menutup seluruh katup bypass drain manual pasca-pemanasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu katup drain manual DN25 yang lupa ditutup setelah warm-up pada 10 bar dapat membuang lebih dari 100 kg/jam uap terus-menerus selama berbulan-bulan. Latihan: sebutkan alasan udara wajib dibuang dari header sebelum beban proses dibuka (jawaban: udara menurunkan suhu jenuh uap dan menghambat transfer panas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman urutan pemanasan ruang bakar ketel (Buku 36).</p>
  <h4>Keterkaitan</h4>
  <p>Menekan kehilangan energi start-up pada pabrik batch yang sering berhenti-hidup.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan katup bypass trap terbuka sedikit secara permanen karena operator khawatir header akan penuh air.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Steam Tip Sheets.</em></p>
  </details>

  <details>
  <summary><h3>E. Penyelarasan penjadwalan beban ketel paralel (load allocation)</h3></summary>

  <p><strong>Catatan:</strong> Mengatur alokasi beban multi-ketel pada titik efisiensi terbaik tanpa mengorbankan keandalan pasokan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan pembagian beban pada fasilitas yang memiliki beberapa ketel beroperasi bersamaan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pembebanan ketel paling efisien terlebih dahulu (base-load), pemanfaatan satu ketel sebagai swing boiler, serta menghindari operasi banyak ketel di beban terlalu rendah (&lt; 30%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Optimal dispatch; turn-down ratio; part-load efficiency.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot kurva efisiensi masing-masing ketel terhadap % beban (25–100%). Uji apakah mematikan 1 ketel cadangan memungkinkan ketel tersisa berjalan di pita efisiensi puncak (65–85%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan 2 ketel masing-masing pada beban 35% (efisiensi ~77%) lebih boros daripada 1 ketel pada beban 70% (efisiensi ~84%), selama kapasitas cadangan panas terpenuhi. Latihan: hitung selisih persentase efisiensi beban tersebut (jawaban: 7 poin persen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kontrol pembakaran gas/udara internal burner (Buku 36).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan kinerja pasokan ke penghematan total sistem Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan seluruh ketel secara bersamaan dengan pembagian beban rata demi kenyamanan operator padahal boros bahan bakar.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ASME PTC 4-2013 (R2023).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Efisiensi Uap di Peralatan Pemakaian Akhir Proses</h2></summary>

<p><strong>Catatan:</strong> Hingga 70% potensi gangguan efisiensi berawal dari cara uap dipakai di sisi proses. Bab ini membahas masalah praktis operasional di koil pemanas, jaket reaktor, pemanas udara, dan injeksi uap langsung tanpa merancang ulang perangkat keras.</p>

  <details>
  <summary><h3>A. Pencegahan stalling dan waterlogging pada koil serta penukar kalor</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi gejala stall akibat modulasi beban rendah dengan kombinasi pump-trap yang tepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi fenomena tekanan masuk uap turun di bawah tekanan balik kondensat saat beban proses melambat.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme stall akibat katup kontrol termodulasi menurunkan tekanan ruang uap; gejala suara pukulan, suhu fluktuatif, dan korosi asam karbonat akibat genangan kondensat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stall condition ($P_{\text{steam}} \le P_{\text{back}}$); pump-trap combination; vacuum breaker.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tekanan uap di dalam penukar kalor saat beban 20–40% terhadap total head balik return header. Bila terlalu rendah, pasang pump-trap atau vacuum breaker.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan ruang uap turun ke 0,8 bar g sementara return header menekan balik 1,2 bar g, kondensat berhenti mengalir keluar hingga tergenang penuh. Latihan: sebutkan dampak penumpukan kondensat terhadap laju perpindahan panas (jawaban: luas permukaan kondensasi tertutup air sehingga suhu proses jatuh).</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan ulang jumlah lintasan dan diameter tabung penukar kalor berada di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kriteria sizing F&amp;T trap Bab 3 dan pemompaan kondensat Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan bukaan bypass trap untuk mengusir kondensat tergenang sehingga justru menyemburkan uap hidup ke return header.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>B. Penghilangan udara dan gas tak terkondensasi (air venting)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan pembuangan udara efektif pada peralatan proses untuk menjaga suhu permukaan seragam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak buruk keberadaan udara tipis di permukaan koil terhadap suhu jenuh efektif dan perpindahan panas.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum tekanan parsial Dalton ($P_{\text{total}} = P_{\text{steam}} + P_{\text{air}}$); lapisan film udara isolator yang menurunkan koefisien transfer panas hingga separuhnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalton's law; non-condensable gas (NCG); automatic air vent; start-up purge.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang air vent termostatik pada titik terjauh dari saluran masuk uap di peralatan bervolume besar (seperti autoclave, silinder pengering, atau tangki pemanas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tekanan total 4 bar abs, jika terdapat 10% udara ($P_{\text{steam}} = 3{,}6$ bar abs), suhu jenuh turun dari 143,6 °C menjadi sekitar 139,9 °C sekaligus memperlambat laju kondensasi secara tajam. Latihan: jelaskan mengapa lapisan udara tipis menghambat kondensasi (jawaban: udara bertindak sebagai penghalang difusi dan isolator termal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kimia sumber CO2 terlarut dalam air umpan.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan unjuk kerja proses tanpa menambah tekanan ketel pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap steam trap selalu sanggup membuang udara cepat pada awal pemanasan tanpa menyediakan air vent terpisah.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Steam Tip Sheets.</em></p>
  </details>

  <details>
  <summary><h3>C. Optimasi penggunaan uap langsung (sparging dan stripping)</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan laju injeksi uap langsung berbasis parameter proses untuk mencegah uap lolos percuma.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi pemborosan pada proses yang menyuntikkan uap langsung ke cairan atau kolom pemisah.</p>
  <h4>Poin bahasan</h4>
  <p>Pengendalian laju alir berbasis umpan balik suhu/rasio produk; pemakaian sparger injeksi tenang untuk mencegah water hammer dan menjamin gelembung uap terkondensasi penuh sebelum mencapai permukaan cairan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Direct steam injection; stripping ratio; submergence depth; condensing efficiency.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang flowmeter dan katup kontrol pada jalur uap langsung; periksa apakah terdapat kepulan uap tak terkondensasi keluar dari permukaan tangki terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjaga rasio uap stripping sesuai batas kebutuhan minimum memotong konsumsi uap 8% pada kolom distilasi dengan aliran dasar 2.500 kg/jam (hemat 200 kg/jam). Latihan: hitung penghematan tahunan (8.000 jam) pada USD 32,52/ton (jawaban: USD 52.032/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan kesetimbangan uap-cair kolom distilasi kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi langsung perhitungan neraca air makeup pada Bab 2.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka katup injeksi uap tangki pencuci berdasarkan hitungan waktu tetap tanpa sensor suhu akhir cairan.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Efisiensi sistem steam tracing untuk pipa dan instrumen</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan jalur steam tracing secara zona suhu guna menekan kehilangan energi latar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan jalur tracing uap kecil agar menjaga viskositas fluida tanpa membakar energi berlebih saat cuaca hangat.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan trap termostatik hemat energi yang membuang pada suhu subcooled; pemakaian ambient temperature control valve (self-acting) untuk mematikan tracing saat suhu udara luar cukup hangat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Steam tracing; ambient control valve; heat transfer cement; condensate collection.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan jalur tracing per zona suhu operasi; matikan segera jalur tracing yang tidak lagi dibutuhkan oleh produk musiman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang katup kontrol suhu ambien pada jaringan tracing 200 m menurunkan pemakaian uap tracing hingga 30–50% sepanjang tahun. Latihan: sebutkan mengapa trap F&amp;T umumnya boros dibanding bimetallic pada sistem tracing (jawaban: bimetallic menahan dan memanfaatkan panas sensibel kondensat lebih optimal).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan biaya investasi dengan electric heat tracing tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prioritas survei audit steam trap Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghidupkan seluruh jalur tracing pelindung beku sepanjang tahun di iklim tropis atau musim panas tanpa pernah menutup suplai.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheets; Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>E. Dampak penurunan kualitas permukaan panas (fouling dan kerak sisi air)</h3></summary>

  <p><strong>Catatan:</strong> Mendeteksi penurunan transfer panas sejak dini agar tidak mendorong kenaikan tekanan seluruh pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana kerak di sisi uap maupun deposit produk di sisi proses memaksa kenaikan tekanan operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Deteksi gejala kenaikan suhu uap masuk yang dibutuhkan untuk mempertahankan suhu produk; pembersihan berkala agar kebutuhan tekanan header tetap rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermal fouling resistance $R_f$; heat duty recovery; approach temperature.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau beda suhu pendekatan (approach temperature) antara uap masuk dan produk keluar setiap bulan; jadwalkan pembersihan sebelum operator meminta kenaikan tekanan ketel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan approach temperature dari 15 °C menjadi 28 °C menandakan lapisan kerak tebal yang dapat menurunkan efisiensi produksi 10–15%. Latihan: hubungkan pencegahan kerak sisi uap dengan tata kelola kualitas air (jawaban: kondensat bersih dan bebas carryover mineral dari ketel).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis detail fouling dan pembersihan bundel exchanger shell-and-tube dibahas khusus pada Buku 48.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus sisi pemakai sebelum beralih ke otomasi pengukuran dan pemantauan pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta operator menaikkan tekanan ketel 2 bar terus-menerus untuk menutupi masalah koil pemanas yang kotor.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pemantauan Daring, Sub-Metering, dan Otomasi Pengendalian Uap</h2></summary>

<p><strong>Catatan:</strong> Tanpa pengukuran kontinu, efisiensi yang sudah diperbaiki akan cepat merosot kembali. Bab ini membahas strategi sub-metering per area, sensor pemantau steam trap nirkabel, dan integrasi data ke dashboard energi ISO 50001.</p>

  <details>
  <summary><h3>A. Strategi sub-metering uap per departemen dan unit produksi</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan sub-metering berbasis prinsip Pareto agar titik pemborosan cepat terlihat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik pemasangan flowmeter yang paling bernilai untuk memisahkan konsumsi tiap unit proses.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip Pareto: fokuskan meter pada 20% konsumen terbesar yang menyumbang 80% pemakaian uap; alokasi biaya internal (cost center) untuk mendorong akuntabilitas penghematan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sub-metering; cost allocation; energy champion; variance tracking.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan diagram distribusi utama dan beri prioritas meter baru pada cabang uap berkapasitas di atas 10% total produksi ketel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang 4 meter vortex terkompensasi P/T pada empat gedung produksi utama mengungkap Gedung C memakai 35% lebih banyak uap per ton produk dibanding Gedung A. Latihan: sebutkan manfaat non-teknis sub-metering bagi manajer produksi (jawaban: menumbuhkan rasa tanggung jawab anggaran energi di masing-masing unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi jaringan ethernet industri atau server historian.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan data granular bagi indikator EnPI ISO 50001 pada Bab 1 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi biaya tagihan gas ketel secara rata per luas lantai gedung tanpa memperhatikan intensitas pemakaian uap sebenarnya.</p>
  <p><em>Sumber: ISO 50001:2018; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>B. Sistem pemantau steam trap nirkabel (wireless acoustic/thermal)</h3></summary>

  <p><strong>Catatan:</strong> Memfokuskan investasi pemantau trap kontinu pada titik bertekanan tinggi atau sulit dijangkau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kapan sensor kontinu nirkabel layak dipasang menggantikan atau melengkapi survei manual tahunan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip kerja sensor clamp-on nirkabel (baterai tahan lama, membaca suhu masuk/keluar dan getaran akustik); prioritas pemasangan pada trap kritis bertekanan tinggi dan area berbahaya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Wireless trap monitor; real-time failure alert; battery life; hazardous area rating.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya kerugian rata-rata jika satu trap kritis gagal terbuka selama 6 bulan sebelum survei berikutnya dibanding harga sensor nirkabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memasang 15 sensor nirkabel pada trap header utama 10 bar menangkap kegagalan trap dalam 24 jam dibanding 180 hari (survei tahunan), menyelamatkan lebih dari 100 ton uap per kejadian. Latihan: hitung penghematan per kejadian pada USD 32,52/ton (jawaban: USD 3.252).</p>
  <h4>Batas Cakupan</h4>
  <p>Sensor nirkabel tidak menggantikan kebutuhan perawatan fisik katup isolasi dan strainer.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus audit manual Bab 4 untuk trap bernilai energi tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor pemantau nirkabel mahal pada seluruh trap kecil tracing berbiaya rendah yang payback-nya lebih dari 10 tahun.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>C. Pelacakan data DCS untuk anomali venting, blowdown, dan kondensat</h3></summary>

  <p><strong>Catatan:</strong> Memakai rasio air makeup terhadap produksi uap sebagai alarm pemborosan termurah dan tercepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan sensor eksisting pada DCS untuk mendeteksi pemborosan uap secara harian tanpa menunggu audit tahunan.</p>
  <h4>Poin bahasan</h4>
  <p>Penyiapan tren harian untuk rasio air makeup terhadap uap (indikator kehilangan kondensat/bocor), konduktivitas blowdown, dan suhu air umpan deaerator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DCS trending; makeup-to-steam ratio; automated exception report.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan batas alarm peringatan dini bila rasio makeup/uap melompat lebih dari 3–5 poin persen di atas rata-rata mingguan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lonjakan rasio makeup dari 18% ke 26% pada hari Selasa langsung terdeteksi dalam rapat pagi sehingga tim menemukan katup drain tangki kondensat terbuka sebagian dalam 4 jam. Latihan: hitung tambahan air makeup (kg/jam) jika uap 10.000 kg/jam dan rasio naik 8 poin persen (jawaban: 800 kg/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman skrip laporan otomatis SCADA khusus vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan neraca massa Bab 2 secara waktu nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk ribuan data DCS dalam server historian tanpa pernah membuat grafik tren rasio efisiensi harian.</p>
  <p><em>Sumber: ISO 50001:2018; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Kontrol pemanasan berbasis kebutuhan (demand-side automation)</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan stabilitas loop kendali permintaan dengan penghematan konsumsi puncak uap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan overshoot suhu dan aliran uap dengan menyetel loop kendali proses yang responsif.</p>
  <h4>Poin bahasan</h4>
  <p>Eliminasi katup kontrol hunting (naik-turun berosilasi); penyesuaian PID pada penukar kalor proses; pemakaian katup otomatis on/off terhubung jadwal batch.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Control loop tuning; hunting oscillation; batch setpoint ramp.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit daftar loop kendali uap yang masih dioperasikan secara manual oleh operator dan identifikasi penyebabnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memperbaiki 1 katup kontrol uap yang hunting ±15% menstabilkan tekanan header sekaligus menurunkan konsumsi puncak sekitar 4%. Latihan: jelaskan mengapa operator sering meletakkan loop PID ke mode manual (jawaban: tuning lambat/tidak stabil atau katup kebesaran).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi teori kendali PID domain Laplace berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang keberhasilan penurunan tekanan ketel Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah kapasitas ketel untuk meredam ayunan tekanan padahal pemicunya hanyalah katup kontrol proses yang berosilasi.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>E. Dashboard KPI energi uap untuk rapat tinjauan bulanan</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan kurva CuSum dan 6 metrik inti untuk mengawal agar penghematan energi tidak meluntur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tampilan satu halaman indikator energi uap agar manajemen cepat mengambil keputusan korektif.</p>
  <h4>Poin bahasan</h4>
  <p>Enam metrik inti: SEC (ton uap/ton produk), rasio makeup/uap, persentase kondensat kembali, failure rate steam trap, jumlah kebocoran terbuka, dan efisiensi cerobong ketel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energy dashboard; target vs actual; CuSum (Cumulative Sum of Savings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan grafik CuSum penghematan kumulatif untuk membuktikan keberlanjutan proyek efisiensi dibandingkan baseline EnB tahun lalu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Grafik CuSum memperlihatkan penghematan kumulatif naik stabil hingga USD 180.000 pada bulan ke-9, lalu melandai datar saat 12 trap baru mulai gagal; manajemen langsung memicu inspeksi ulang. Latihan: tafsirkan arti kemiringan negatif pada kurva CuSum energi (jawaban: pemakaian energi memburuk di atas baseline).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menentukan alat BI visualisasi tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perangkat pelaporan utama bagi manajemen ISO 50001 pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dashboard yang terlalu banyak menampilkan angka mentah tanpa garis target maupun tren pembanding.</p>
  <p><em>Sumber: ISO 50001:2018.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Keselamatan Operasional Sistem Uap dan Pencegahan Insiden</h2></summary>

<p><strong>Catatan:</strong> Setiap upaya penghematan energi wajib berjalan di dalam batas keselamatan kerja uap panas bertekanan. Bab ini mengulas risiko luka bakar, water hammer, ruang terbatas, dan prosedur isolasi energi aman selama audit dan perbaikan.</p>

  <details>
  <summary><h3>A. Bahaya water hammer, thermal shock, dan lonjakan tekanan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan setiap aktivitas pengoperasian katup uap mematuhi protokol pembuangan air awal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali mekanisme fisik water hammer serta kondisi operasi yang memicunya pada jaringan uap.</p>
  <h4>Poin bahasan</h4>
  <p>Beda antara water hammer kondensat (kantong air dingin bertemu uap) dan steam-propelled slug hammer saat katup utama dibuka terlalu cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermal shock; condensate slug; slow valve opening; isolation interlock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buka katup utama header secara perlahan melalui jalur bypass warm-up; pastikan seluruh kantong air telah dikuras habis sebelum tekanan penuh masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membuka katup gate DN150 pada header dingin berisi air dapat melontarkan sumbat air pada kecepatan puluhan meter/detik dan memecahkan bodi katup besi cor. Latihan: sebutkan dua langkah pencegahan saat memulihkan operasi pasca-shutdown (jawaban: buka drain terlebih dahulu dan lakukan warm-up bertahap lewat bypass).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kekuatan material dan keselamatan bejana tekan dibahas mendalam pada Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat keselamatan mutlak saat mengeksekusi penyesuaian header Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan cacat pabrikasi katup ketika bodi katup retak pasca-start-up tergesa-gesa tanpa pembuangan air.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); Spirax Sarco.</em></p>
  </details>

  <details>
  <summary><h3>B. Proteksi luka bakar kontak, semburan uap, dan batas ASTM C1055</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan batas aman permukaan 60 °C dan pengamanan fisik pada area akses pekerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga suhu permukaan logam terjangkau pekerja dan menetapkan jarak aman saat audit kebocoran.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang batas suhu sentuh maksimum permukaan logam panas (~60 °C untuk kontak singkat tanpa luka bakar); APD sarung tangan/pelindung wajah tahan uap panas; larangan inspeksi jarak dekat pada kebocoran bertekanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ASTM C1055 (heated system surface conditions); PPE thermal; exclusion zone.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan insulasi atau sangkar pelindung (cage/guard) pada setiap pipa uap dan badan trap di bawah ketinggian 2,1 m yang berpotensi tersentuh pekerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa uap 10 bar telanjang pada 179,9 °C dapat menyebabkan luka bakar parah hanya dalam kontak sepersekian detik, sedangkan permukaan berinsulasi di bawah 55 °C aman terhadap sentuhan tak sengaja. Latihan: sebutkan alternatif selain insulasi wol mineral untuk pipa perlindungan personel (jawaban: sangkar kawat/guard logam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur medis penanganan luka bakar termal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kelayakan keselamatan dari proyek insulasi pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pipa pembuangan kondensat terbuka pada tepi jalur pejalan kaki tanpa pelindung maupun penanda panas.</p>
  <p><em>Sumber: ASTM C1055; U.S. DOE Steam Tip Sheet #2.</em></p>
  </details>

  <details>
  <summary><h3>C. Prosedur LOTO dan isolasi aman saat penggantian trap dan gasket</h3></summary>

  <p><strong>Catatan:</strong> Menegakkan prinsip verifikasi nol energi saat setiap tindakan perawatan perpipaan uap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin zero energy state sebelum teknisi membuka sambungan flange atau mengganti steam trap.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan konfigurasi isolasi ganda (double block and bleed) untuk sistem bertekanan tinggi/kritis; pelepasan tekanan sisa melalui vent sebelum baut flange dilonggarkan; pelepasan kunci LOTO terkoordinasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LOTO (Lock-Out Tag-Out); DBB (Double Block and Bleed); zero energy verification; line break permit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup kran hulu dan hilir, buka kran test/drain di antara keduanya untuk membuktikan tidak ada tekanan maupun uap terperangkap (dan pastikan kran isolasi tidak passing).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat membuka flange hilir, longgarkan baut yang terjauh dari tubuh terlebih dahulu agar jika masih ada sisa uap panas akan menyembur menjauhi teknisi. Latihan: apa fungsi kran bleed di antara dua kran blok tertutup (jawaban: memverifikasi isolasi rapat dan membuang uap terperangkap).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail izin kerja spesifik lokasi mengikuti peraturan K3 perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat sebelum mengeksekusi rencana perbaikan trap Bab 4 dan kebocoran Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka sambungan trap segera setelah kran isolasi diputar tanpa memverifikasi suhu dan tekanan sisa melalui drain.</p>
  <p><em>Sumber: OSHA 1910.147 (referensi umum LOTO); U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Keselamatan pembuangan kondensat panas dan pengelolaan air limbah</h3></summary>

  <p><strong>Catatan:</strong> Mengamankan seluruh titik pembuangan kondensat panas dan blowdown agar bebas risiko melepuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah cedera akibat uap mendadak (flash) saat pengujian test tee atau pembuangan blowdown.</p>
  <h4>Poin bahasan</h4>
  <p>Arahkan pipa keluar katup test trap menjauhi jalur lalu lintas orang; gunakan tangki quench/blowdown berpendingin agar air buang ke selokan bersuhu aman (&lt; 45–50 °C).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Quench tank; blowdown separator; safe discharge direction; scald hazard.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa secara rutin arah semburan semua katup test trap dan saluran pembuangan terbuka di area pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Semburan air blowdown 180 °C yang langsung mengenai genangan air dingin dapat melepaskan semburan uap flash mendadak sejauh beberapa meter. Latihan: sebutkan manfaat tambahan pendinginan air buang dengan makeup (jawaban: memulihkan energi panas terbuang).</p>
  <h4>Batas Cakupan</h4>
  <p>Baku mutu pembuangan air limbah kimia mengacu pada regulasi lingkungan setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke sistem pemulihan blowdown pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji trap dengan membuka penuh test tee yang menghadap langsung ke arah pekerja lain atau panel listrik.</p>
  <p><em>Sumber: Spirax Sarco; U.S. DOE Steam Tip Sheet #9.</em></p>
  </details>

  <details>
  <summary><h3>E. Keselamatan saat masuk ruang terbatas dan audit area bersuhu tinggi</h3></summary>

  <p><strong>Catatan:</strong> Melindungi keselamatan auditor saat bekerja di ruang terbatas dan lingkungan bersuhu ekstrem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola risiko stres panas, kebisingan tinggi, dan keterbatasan oksigen saat inspeksi ruang ketel atau saluran pipa sempit.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran atmosfer sebelum masuk area bawah tanah/pit kondensat (oksigen, gas beracun, suhu); penjadwalan istirahat hidrasi untuk auditor saat survei termal di ruang ketel; pelindung telinga dekat PRV/vent.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Confined space entry; heat stress index; hearing protection; buddy system.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan sistem kerja berpasangan (buddy system) bila auditor memeriksa pit kondensat atau rak pipa tinggi yang sulit diakses.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit di atas rak pipa bersuhu 48 °C membatasi durasi paparan efektif auditor maksimal 30–40 menit sebelum istirahat pendinginan dan hidrasi. Latihan: sebutkan satu bahaya tersembunyi di pit kondensat yang tertutup lama (jawaban: kekurangan oksigen akibat penggantian uap atau suhu ekstrem).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur penyelamatan darurat ruang terbatas dikelola oleh tim tanggap darurat K3.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek K3 sebelum beralih ke analisis ekonomi energi pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan audit sendirian di dalam terowongan utilitas panas tanpa melapor kepada pengawas shift.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis Ekonomi, Dekarbonisasi, dan Emisi Karbon Sistem Uap</h2></summary>

<p><strong>Catatan:</strong> Setiap ton uap yang dihemat langsung memangkas tagihan bahan bakar dan emisi gas rumah kaca (CO2). Bab ini mengonversi penghematan energi fisik menjadi indikator finansial (NPV, IRR, Payback) serta pengurangan emisi karbon Scope 1.</p>

  <details>
  <summary><h3>A. Konversi penghematan uap menjadi reduksi emisi CO2 (Scope 1)</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi reduksi emisi karbon Scope 1 langsung dari setiap proyek penghematan sistem uap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dampak iklim langsung dari setiap proyek penghematan bahan bakar ketel uap.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor emisi gas alam (~0,202 kg CO2/kWh_th atau 53,06 kg CO2/MMBtu pada LHV/HHV acuan) dan batubara (~0,34 kg CO2/kWh_th); konversi penghematan ton uap ke ton CO2/tahun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{CO2}} = Q_{\text{fuel saved}} \cdot EF_{\text{fuel}}$ (ton CO2/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan penghematan bahan bakar tahunan (dalam kWh_th atau GJ) dengan faktor emisi bahan bakar ketel aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghemat 737,7 kW bahan bakar gas alam dari pemulihan kondensat selama 8.000 jam (5.901.600 kWh_th) menekan emisi sebesar $5.901{,}6 \times 0{,}202 = 1.192\text{ ton CO2/tahun}$. Latihan: hitung emisi yang dicegah jika ketel memakai bahan bakar batubara (faktor 0,34 kg CO2/kWh_th) (jawaban: 2.007 ton CO2/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor emisi tepat per jenis bahan bakar harus mengikuti inventaris nasional atau panduan IPCC terkini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pelaporan keberlanjutan dan target dekarbonisasi manajemen ISO 50001 pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan penghematan emisi uap memakai faktor emisi listrik jaringan PLN alih-alih faktor emisi bahan bakar ketel.</p>
  <p><em>Sumber: ISO 50001:2018; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>B. Evaluasi finansial proyek uap: Payback, NPV, dan IRR</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan perbandingan kelayakan finansial yang konsisten lintas skala proyek efisiensi uap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan proyek perbaikan cepat (trap/bocor/insulasi) terhadap proyek modal besar (flash/BPST/blowdown).</p>
  <h4>Poin bahasan</h4>
  <p>Periode pengembalian modal sederhana (simple payback), nilai kini bersih (NPV), serta tingkat pengembalian internal (IRR) untuk horizon 5–10 tahun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV = \sum_{t=1}^{n} \frac{CF_t}{(1+r)^t} - C_0$; $PB = \frac{C_0}{CF_{\text{annual}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tingkat diskonto perusahaan (10–12%); pisahkan arus kas dari penghematan energi, air makeup, dan kimia perawatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Paket perbaikan 60 trap dan insulasi 50 m pipa berbiaya modal total USD 26.500 dengan penghematan tahunan USD 141.400 memiliki payback hanya 2,2 bulan dan NPV positif sangat tinggi. Latihan: hitung arus kas kumulatif akhir tahun ke-3 tanpa diskonto (jawaban: USD 397.700).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan insentif pajak energi atau struktur pembiayaan ESCO pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat seleksi utama portofolio investasi pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda proyek payback 3 bulan hanya demi menunggu dana investasi modal besar tahun depan.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>C. Pemeringkatan peluang berdasarkan kurva biaya penghematan (MACC)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun prioritas eksekusi swadana dari kurva biaya penghematan uap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan eksekusi seluruh temuan audit dari biaya paling rendah per ton CO2 atau per ton uap.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep Marginal Abatement Cost Curve (MACC): batang proyek paling kiri (negatif/payback tercepat) dieksekusi terlebih dahulu untuk membiayai proyek tahap berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Abatement cost $= \frac{EAC - S_{\text{annual}}}{\Delta E_{\text{CO2}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan minimal 6 proyek uap (perbaikan trap, kebocoran, insulasi, kondensat, flash, BPST) berdasarkan nilai payback terpendek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pendapatan dari perbaikan trap dan kebocoran pada bulan 1–3 dapat membiayai pemasangan insulasi pada bulan 4–6 dan proyek blowdown recovery pada tahun ke-2 (model swadana/self-funding). Latihan: sebutkan 2 proyek uap yang umumnya selalu berada di posisi paling kiri MACC (jawaban: perbaikan trap gagal terbuka dan kebocoran eksternal).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis MACC mengasumsikan interaksi tumpang tindih antar-proyek sudah dinormalisasi agar tidak terjadi penghitungan ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari pengklaiman ganda penghematan energi pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan penghematan seluruh proyek secara terpisah tanpa mengurangi efek perubahan harga marjinal uap pasca-proyek sebelumnya.</p>
  <p><em>Sumber: ISO 50001:2018; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Menghindari penghitungan ganda (double counting) antar-proyek</h3></summary>

  <p><strong>Catatan:</strong> Menghitung efek perkalian efisiensi secara berurutan agar klaim penghematan selalu akurat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga kredibilitas angka penghematan energi ketika beberapa proyek berjalan pada sistem yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Efek interaksi: ketika tekanan ketel diturunkan, penghematan dari perbaikan trap dan insulasi menjadi sedikit lebih kecil per unit; urutkan kalkulasi dari permintaan ke pasokan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sequential savings calculation; net adjusted savings.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang harga marjinal uap dan laju kebocoran menggunakan tekanan serta efisiensi terbaru setiap kali satu proyek besar dimasukkan ke model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika perbaikan trap menghemat 10% beban dan efisiensi ketel naik 4%, penghematan total bukan 14%, melainkan $1 - (0{,}90 \times 0{,}96) = 13{,}6\%$! Latihan: hitung penghematan gabungan dari dua perbaikan berurutan masing-masing 15% dan 10% (jawaban: 23,5%).</p>
  <h4>Batas Cakupan</h4>
  <p>Model spreadsheet sederhana memadai selama rantai urutan perhitungan dikunci secara konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi pelaporan penghematan ke komite energi ISO 50001.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumumkan total penghematan 40% di rapat direksi dari penjumlahan mentah lima studi kasus terpisah padahal tagihan gas hanya turun 22%.</p>
  <p><em>Sumber: ISO 50001:2018; IPMVP.</em></p>
  </details>

  <details>
  <summary><h3>E. Peluang elektrifikasi panas suhu rendah dan heat pump uap</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan elektrifikasi panas suhu rendah pada posisi tepat setelah efisiensi dasar tercapai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau secara singkat arah transisi jangka panjang untuk beban uap di bawah 100–120 °C.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep industrial heat pump dan pemanas listrik untuk memutus ketergantungan bahan bakar fosil pada beban air panas dan uap LP ketika listrik terbarukan tersedia.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>COP (Coefficient of Performance); industrial heat pump; fuel switching.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah pabrik memiliki sumber panas buang (40–60 °C) dari menara pendingin atau kondensat yang dapat dinaikkan suhunya oleh heat pump.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Heat pump dengan COP 3,0 menghasilkan 3 kW panas dari 1 kW listrik, menjadi kompetitif ketika rasio harga listrik terhadap gas turun di bawah 2,5 dan tersedia listrik rendah emisi. Latihan: sebutkan syarat utama agar dekarbonisasi lewat elektrifikasi efektif (jawaban: rasio tarif listrik rendah atau sumber listrik terbarukan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kompresor refrigeran suhu tinggi secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbaikan sistem uap konvensional menuju peta jalan jangka panjang Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengusulkan heat pump mahal sebelum memperbaiki kebocoran dasar trap, insulasi, dan pemulihan kondensat.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ISO 50001:2018.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Verifikasi Penghematan (M&amp;V) dan Audit Ulang Pasca-Proyek</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan prosedur Measurement and Verification (M&amp;V) agar manfaat finansial dan penghematan bahan bakar dari seluruh proyek perbaikan sistem uap benar-benar terbukti secara objektif.</p>

  <details>
  <summary><h3>A. Prinsip pengukuran dan verifikasi (M&amp;V) pasca-implementasi</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rencana M&amp;V sederhana agar hasil penghematan uap dapat dipertanggungjawabkan ke bagian keuangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rencana pembuktian penghematan energi mengacu pada pendekatan International Performance Measurement and Verification Protocol (IPMVP).</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan opsi M&amp;V: isolasi komponen retrofit (Opsi A/B, mis. aliran trap/suhu pipa) vs seluruh fasilitas (Opsi C, membandingkan tagihan bahan bakar setelah dinormalisasi produksi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IPMVP Options A–D; baseline adjustment; verified savings.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan metode M&amp;V dan lokasi titik ukur sebelum pekerjaan perbaikan dimulai agar data awal (baseline) terekam lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk proyek pemulihan kondensat 8.000 kg/jam, dilakukan Opsi B dengan mengukur debit dan suhu kondensat langsung selama 30 hari pasca-startup lalu dibandingkan terhadap beban bahan bakar ketel. Latihan: sebutkan satu faktor eksternal yang wajib dinormalisasi pada Opsi C (jawaban: volume produksi atau suhu lingkungan musiman).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit sertifikasi auditor M&amp;V profesional bersertifikat CMVP.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kurva CuSum pemantauan pada Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pengambilan data baseline sebelum perbaikan sehingga klaim penghematan pasca-proyek tidak dapat dibuktikan.</p>
  <p><em>Sumber: ISO 50001:2018; IPMVP.</em></p>
  </details>

  <details>
  <summary><h3>B. Normalisasi variabel produksi dan cuaca pada evaluasi tahunan</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan regresi sederhana berbasis ton produksi guna membuktikan penghematan riil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan penghematan akibat proyek efisiensi dari fluktuasi pesanan pabrik maupun perubahan iklim musiman.</p>
  <h4>Poin bahasan</h4>
  <p>Regresi linear konsumsi bahan bakar ketel terhadap ton produk dan suhu luar ($Q_{\text{exp}} = a + b \cdot P + c \cdot HDD$); perhitungan selisih aktual vs ekspektasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Regression baseline; coefficient of determination ($R^2$); normalized savings.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun model regresi mingguan/bulanan minimal 12 titik data; pastikan nilai $R^2$ memadai (&gt; 0,75) sebelum dipakai memverifikasi proyek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila produksi naik 15% tetapi tagihan bahan bakar ketel hanya naik 6%, model normalisasi membuktikan efisiensi riil membaik ~7,8% dibanding ekspektasi baseline lama. Latihan: mengapa tanpa normalisasi manajemen bisa salah mengira proyek gagal saat produksi sedang melonjak (jawaban: total tagihan bahan bakar mentah tampak naik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan regresi deret waktu non-linear kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pelaporan EnPI tahunan ISO 50001 pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan tagihan bahan bakar bulan Ramadan atau libur panjang langsung dengan bulan produksi penuh tanpa normalisasi.</p>
  <p><em>Sumber: ISO 50001:2018.</em></p>
  </details>

  <details>
  <summary><h3>C. Uji verifikasi lapangan terhadap kualitas perbaikan fisik</h3></summary>

  <p><strong>Catatan:</strong> Menyertakan uji verifikasi lapangan sebagai syarat penutupan kerja perbaikan uap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh pekerjaan penggantian trap, insulasi, dan perbaikan kebocoran memenuhi mutu pemasangan.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar cek inspeksi ulang: uji ultrasonik trap baru (memastikan tidak passing/kotoran), verifikasi kerapatan jaket insulasi dengan kamera IR, serta uji bebas bocor pada gasket baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Quality close-out; post-repair IR check; zero leak verification.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan sampling ulang minimal 20% titik perbaikan atau 100% pada perbaikan tekanan tinggi dalam 14 hari setelah pekerjaan selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji ultrasonik pasca-penggantian menemukan 3 dari 60 trap baru kotor karena kotoran pipa lama akibat strainer lupa dibersihkan; tindakan cepat memulihkan penghematan penuh. Latihan: sebutkan mengapa katup strainer wajib dibilas sebelum mengoperasikan trap baru (jawaban: mencegah kotoran langsung mengganjal dudukan katup baru).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan inspeksi las bertekanan kode API/ASME bila menyangkut pipa utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keawetan perbaikan fisik dari Bab 4–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menutup kontrak pekerjaan insulasi hanya dari berita acara jumlah meter tanpa mengecek suhu permukaan menggunakan termometer IR.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>D. Analisis ketidakpastian hasil pengukuran penghematan</h3></summary>

  <p><strong>Catatan:</strong> Melaporkan penghematan energi sebagai rentang realistis berdasarkan ketidakpastian alat ukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan secara jujur rentang keyakinan perhitungan penghematan sesuai ketelitian sensor lapangan.</p>
  <h4>Poin bahasan</h4>
  <p>Perambatan ketidakpastian dasar dari error flowmeter (±2%), termokopel (±1 °C), dan estimasi orifice trap; pentingnya menyajikan rentang estimasi konservatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uncertainty band; conservative baseline; sensitivity check.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji sensitivitas sederhana (±10% pada asumsi jam operasi dan laju bocor) agar manajemen memahami batas bawah dan atas penghematan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Estimasi penghematan perbaikan trap sebesar USD 124.877/tahun dengan rentang sensitivitas ±15% dilaporkan sebagai USD 106.000–143.000/tahun untuk menjaga ekspektasi anggaran realistis. Latihan: hitung batas bawah konservatif jika estimasi awal USD 80.000 dengan margin ±20% (jawaban: USD 64.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi statistik GUM (Guide to the Expression of Uncertainty in Measurement) penuh tidak diperlukan untuk laporan audit energi pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menambah kredibilitas presentasi manajemen pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka penghematan estimasi dengan ketelitian desimal palsu (mis. USD 124.877,43) dari asumsi ukuran lubang kasar.</p>
  <p><em>Sumber: ASME PTC 4-2013 (R2023); IPMVP.</em></p>
  </details>

  <details>
  <summary><h3>E. Pencegahan degradasi ulang penghematan (savings persistence)</h3></summary>

  <p><strong>Catatan:</strong> Mengunci disiplin audit dan pemeliharaan tahunan agar penghematan energi bersifat permanen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar penghematan sistem uap tidak menghilang perlahan dalam 1–2 tahun akibat kurangnya perawatan rutin.</p>
  <h4>Poin bahasan</h4>
  <p>Fenomena backsliding (laju kegagalan trap kembali merangkak naik 5–10%/tahun, insulasi robek, kebocoran kecil diabaikan); penguncian prosedur pemeliharaan preventif pada CMMS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Savings persistence; PM lock-in; trap failure trend; annual re-audit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan jadwal survei trap, pemeriksaan kebocoran eksternal, dan cek rasio makeup ke kalender kerja tahunan tetap (bukan proyek sekali selesai).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fasilitas yang menjalankan audit trap rutin tiap tahun mempertahankan failure rate di bawah 5%, sedangkan fasilitas tanpa audit kembali melampaui 18% dalam 3 tahun. Latihan: hitung berapa tahun hingga 500 trap kembali ke 15% rusak jika laju kegagalan 5%/tahun tanpa perawatan (jawaban: sekitar 3 tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan struktur organisasi perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup siklus M&amp;V menuju tata kelola permanen pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap proyek penghematan uap sebagai tugas satu kali selesai sehingga anggaran audit tahunan dihapus di tahun kedua.</p>
  <p><em>Sumber: ISO 50001:2018; U.S. DOE Sourcebook (2nd Ed.).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Tata Kelola Manajemen Energi Uap dan Standar ISO 50001</h2></summary>

<p><strong>Catatan:</strong> Bab ini menempatkan seluruh perbaikan teknis uap di dalam struktur organisasi berkelanjutan berbasis ISO 50001:2018 agar tanggung jawab, anggaran, pelatihan operator, dan audit berjalan konsisten.</p>

  <details>
  <summary><h3>A. Pembentukan tim lintas fungsi manajemen energi uap</h3></summary>

  <p><strong>Catatan:</strong> Menyusun struktur tim lintas departemen dengan pembagian peran jelas untuk mengawal efisiensi uap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun struktur tim yang menyatukan operasi ketel, proses produksi, pemeliharaan, dan keuangan.</p>
  <h4>Poin bahasan</h4>
  <p>Peran Energy Manager, operator ketel, insinyur proses, teknisi instrumen/perawatan, dan pengawas keuangan; jadwal rapat tinjauan bulanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross-functional energy team; RACI matrix; monthly energy review.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan satu koordinator khusus sistem uap yang memiliki akses langsung ke data DCS serta wewenang mengajukan tiket perbaikan prioritas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rapat bulanan 45 menit meninjau 6 metrik KPI Bab 14.E dan memantau status 5 proyek perbaikan uap teratas menghasilkan eksekusi jauh lebih cepat dibanding rapat tahunan. Latihan: tentukan siapa yang bertanggung jawab memverifikasi perbaikan kebocoran uap vs menyetujui investasi BPST (jawaban: pemeliharaan vs manajemen puncak/keuangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengatur skema penggajian atau struktur HR korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin eksekusi nyata dari seluruh daftar proyek hasil audit Bab 4–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan seluruh tanggung jawab efisiensi uap hanya kepada operator ketel padahal sebagian besar pemborosan terjadi di unit produksi.</p>
  <p><em>Sumber: ISO 50001:2018 (Klausul 5 Kepemimpinan).</em></p>
  </details>

  <details>
  <summary><h3>B. Penyelarasan SOP operasional dan standar perawatan preventif</h3></summary>

  <p><strong>Catatan:</strong> Mengintegrasikan praktik hemat uap langsung ke dalam SOP operasi dan PM tahunan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pengetahuan teknis audit menjadi prosedur kerja tertulis yang wajib dipatuhi lintas shift.</p>
  <h4>Poin bahasan</h4>
  <p>Pembaruan SOP warm-up header, penutupan drain manual, jadwal blowdown dasar, aturan penggantian insulasi pasca-perbaikan pipa, serta checklist pemeriksaan kebocoran rutin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SOP integration; CMMS preventive task; shift handover checklist.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap prosedur kerja singkat (1–2 halaman), dilengkapi gambar/foto lokasi jelas, dan tersimpan di tempat mudah diakses operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan satu baris wajib tutup katup drain warm-up pada daftar periksa serah terima shift berhasil memangkas kebocoran bypass musiman sebesar 90%. Latihan: buat 2 butir checklist perawatan pasca-perbaikan katup uap (jawaban: pasang kembali jaket insulasi dan uji bebas bocor packing).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tata kelola dokumen hukum ketenagakerjaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelajaran keselamatan Bab 15 ke rutinitas kerja harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil audit konsultan energi di lemari direksi tanpa pernah memperbarui SOP harian operator di lapangan.</p>
  <p><em>Sumber: ISO 50001:2018 (Klausul 8 Operasi).</em></p>
  </details>

  <details>
  <summary><h3>C. Pelatihan operator, teknisi, dan insinyur sistem uap</h3></summary>

  <p><strong>Catatan:</strong> Membangun kompetensi praktis lintas peran guna menopang efisiensi harian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan kesadaran energi sehingga seluruh personel dapat mengenali dan melaporkan pemborosan sejak dini.</p>
  <h4>Poin bahasan</h4>
  <p>Kurikulum ringkas berbasis peran: operator (deteksi plume/water hammer/warm-up), teknisi (pemasangan trap/strainer/insulasi), insinyur (neraca massa/EnPI/optimasi header).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Role-based training; competency refresh; spot-a-leak campaign.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan sesi pelatihan praktis di lapangan selama 2 jam tiap tahun termasuk demo mendengarkan trap sehat vs gagal terbuka menggunakan detektor ultrasonik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah pelatihan pengenalan uap, jumlah laporan kebocoran dini oleh operator naik 3× lipat sehingga sebagian besar semburan diperbaiki sebelum membesar. Latihan: sebutkan satu materi wajib yang perlu diajarkan kepada teknisi insulasi baru (jawaban: arah tumpang tindih jaket anti-air dan larangan membiarkan katup terbuka).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persyaratan lisensi sertifikasi operator ketel statuter nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kesenjangan kompetensi teknis untuk menjaga keawetan program efisiensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli alat uji ultrasonik canggih tanpa melatih teknisi cara menggunakannya dengan benar di lapangan.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ISO 50001:2018.</em></p>
  </details>

  <details>
  <summary><h3>D. Pengelolaan anggaran bergulir (revolving fund) untuk efisiensi uap</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan mekanisme anggaran bergulir agar penghematan sistem uap membiayai perawatannya sendiri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin ketersediaan dana rutin untuk perbaikan trap, kebocoran, dan insulasi tanpa terhambat siklus anggaran kaku.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme menyisihkan sebagian (mis. 20–30%) dari penghematan tahunan terverifikasi ke pos dana khusus perawatan efisiensi uap tahun berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Revolving energy fund; ring-fenced budget; self-funding cycle.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buka pos anggaran tahunan khusus berdasar persentase dari estimasi biaya uap tahunan pabrik (1–2%) untuk memastikan tidak ada penundaan penggantian trap rusak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyediakan anggaran khusus USD 40.000/tahun untuk pemeliharaan trap dan insulasi rutin berhasil menjaga penghematan tahunan di atas USD 200.000 secara konsisten. Latihan: hitung rasio manfaat terhadap biaya anggaran tersebut (jawaban: 5:1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan pembukuan pajak dan akuntansi dana bergulir mengikuti kebijakan keuangan internal.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan keberlanjutan ekonomi dari MACC Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus pos pemeliharaan steam trap setiap kali terjadi pemotongan anggaran sementara tanpa menyadari tagihan bahan bakar justru melonjak jauh lebih besar.</p>
  <p><em>Sumber: ISO 50001:2018.</em></p>
  </details>

  <details>
  <summary><h3>E. Audit internal sistem uap dan tinjauan manajemen tahunan</h3></summary>

  <p><strong>Catatan:</strong> Menutup siklus tata kelola ISO 50001 untuk memastikan perbaikan efisiensi terus berlanjut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan keseluruhan sistem manajemen energi uap terus membaik mengikuti siklus PDCA ISO 50001.</p>
  <h4>Poin bahasan</h4>
  <p>Agenda audit tahunan: verifikasi pembaruan EnB/EnPI, hasil audit trap/bocor/insulasi, status M&amp;V proyek, serta penetapan target penghematan tahun berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Internal energy audit; management review; PDCA closure; continuous improvement.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sandingkan capaian tahun ini terhadap target awal serta perbarui daftar 5 proyek prioritas terbesar untuk tahun mendatang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tinjauan tahunan 2026 mencatat penurunan SEC uap pabrik dari 2,50 ke 2,18 ton uap/ton produk (-12,8%) dan menyetujui proyek tahap berikutnya berupa pemulihan panas blowdown otomatis. Latihan: sebutkan 2 bukti nyata bahwa sistem PDCA berjalan efektif (jawaban: penutupan temuan audit tepat waktu dan perbaikan tren SEC tahun-ke-tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Audit internal ini merupakan persiapan praktis, bukan audit sertifikasi resmi eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh lapisan tata kelola menuju sintesis peta jalan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan tinjauan tahunan sekadar rapat seremonial tanpa menetapkan anggaran dan target terukur.</p>
  <p><em>Sumber: ISO 50001:2018 (Klausul 9–10).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Program Hemat Uap dan Peta Jalan 12–24 Bulan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup merangkum seluruh komponen teknis dan ekonomis buku menjadi peta jalan implementasi praktis 12–24 bulan bagi pabrik industri dari tahap stabilisasi dasar hingga optimasi lanjutan.</p>

  <details>
  <summary><h3>A. Rekapitulasi metrik penghematan terpadu dari ketel hingga proses</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh peluang efisiensi uap berdasarkan dampak energi dan kecepatan balik modal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh estimasi penghematan dari lima pilar utama: steam trap, kebocoran eksternal, insulasi, kondensat/flash, dan blowdown/tekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan potensi penghematan energi, air, biaya modal, masa balik modal, serta tingkat kesulitan teknis tiap pilar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrated savings matrix; priority tiering; benchmark SEC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks sintesis ini sebagai lembar ringkasan eksekutif saat memulai program efisiensi uap di fasilitas baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan ilustratif: perbaikan trap (USD 104 rb/th, PB ~2 bln), insulasi 50 m (USD 16,5 rb/th, PB ~4 bln), pemulihan kondensat (USD 236 rb/th), flash steam LP (USD 77 rb/th, PB ~7 bln), blowdown recovery (USD 28 rb/th, PB ~13 bln). Latihan: urutkan 3 proyek teratas berdasarkan payback tercepat (jawaban: trap, kebocoran/insulasi, flash steam).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka riil sangat bergantung pada tekanan operasi, jam kerja tahunan, serta tarif bahan bakar lokal masing-masing fasilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh bab perhitungan teknis Bab 2–17 dalam satu pandangan utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan persentase penghematan satu pabrik secara mentah ke pabrik lain yang profil bebannya berbeda jauh.</p>
  <p><em>Sumber: U.S. DOE EERE/NREL Sourcebook (2nd Ed.).</em></p>
  </details>

  <details>
  <summary><h3>B. Fase 1 (Bulan 1–6): audit cepat dan perbaikan berbiaya rendah</h3></summary>

  <p><strong>Catatan:</strong> Menyusun urutan kerja 6 bulan pertama untuk mengklaim penghematan cepat dan bersih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamankan kemenangan cepat (quick wins) untuk membangun kepercayaan manajemen dan mendanai tahap berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pelaksanaan survei steam trap lengkap, kampanye tag &amp; tutup kebocoran eksternal, perbaikan insulasi telanjang, penutupan drain bypass manual, dan penetapan baseline EnB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Quick wins; no-cost/low-cost actions; baseline lock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan seluruh perbaikan isolasi/trap paling kritis dalam 90 hari pertama sambil mulai mencatat data harian rasio makeup/uap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada akhir Bulan 6, fasilitas tipikal sudah berhasil menekan failure rate trap di bawah 8% dan mengurangi konsumsi bahan bakar ketel 4–8% tanpa belanja modal besar. Latihan: sebutkan 1 tindakan tanpa biaya (no-cost) yang berdampak instan (jawaban: menutup katup drain bypass manual yang lupa tertutup atau mematikan uap deadleg).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup modifikasi struktural pipa utama yang membutuhkan shutdown panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan keuangan dan data akurat sebelum memasuki investasi modal Fase 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membeli sistem kontrol canggih sebelum menyelesaikan kebocoran dasar yang terlihat jelas di lapangan.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ISO 50001:2018.</em></p>
  </details>

  <details>
  <summary><h3>C. Fase 2 (Bulan 7–12): pemulihan kondensat, flash steam, dan blowdown</h3></summary>

  <p><strong>Catatan:</strong> Memandu pelaksanaan proyek pemulihan termal menengah selama paruh kedua tahun pertama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeksekusi proyek modal menengah untuk mengoptimalkan pemanfaatan kembali air panas dan uap sekunder.</p>
  <h4>Poin bahasan</h4>
  <p>Penyambungan kembali jalur kondensat terbuang, pemasangan sensor konduktivitas pengaman, instalasi flash vessel menuju deaerator/header LP, dan otomatisasi blowdown berbasis TDS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medium-capex phase; condensate &amp; flash integration; blowdown automation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan jendela jadwal perawatan tahunan (turnaround pendek) untuk menyambungkan tie-in pipa kondensat dan flash vessel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akhir Bulan 12 menargetkan rasio kembalian kondensat melampaui 85%, laju blowdown stabil di bawah 8%, dan efisiensi distribusi naik di atas 90%. Latihan: mengapa sensor konduktivitas wajib dipasang sebelum kondensat proses tercemar dihubungkan kembali ke tangki umpan (jawaban: melindungi ketel dari minyak/kerak mendadak).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengadaan bejana flash dan penukar kalor khusus tunduk pada jadwal lead time vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbaikan dasar Fase 1 menuju optimasi tekanan dan kogenerasi Fase 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pipa balik kondensat baru tanpa memverifikasi kecukupan NPSH pompa maupun kemiringan 1:100 bebas water hammer.</p>
  <p><em>Sumber: U.S. DOE Steam Tip Sheets #3, #8, #9.</em></p>
  </details>

  <details>
  <summary><h3>D. Fase 3 (Bulan 13–24): optimasi tekanan, BPST, dan sub-metering cerdas</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan optimasi tekanan, kogenerasi, dan otomasi sebagai puncak peta jalan 24 bulan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membawa fasilitas ke tingkat kematangan efisiensi tinggi melalui optimasi sistem menyeluruh dan pemantauan otomatis.</p>
  <h4>Poin bahasan</h4>
  <p>Uji coba penurunan tekanan bertahap, studi kelayakan turbin tekanan balik (BPST) pengganti PRV besar, pemasangan sub-metering Pareto, sensor trap nirkabel titik kritis, serta integrasi dashboard CuSum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>System optimization; smart monitoring; continuous improvement.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan data bersih hasil Fase 1–2 untuk memastikan ukuran turbin BPST tidak kebesaran akibat beban bocor lama yang sudah dihilangkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan beban uap yang sudah ramping dan stabil pasca-Fase 2, ukuran turbin BPST dapat dipilih tepat sasaran sehingga bekerja pada efisiensi puncak sepanjang tahun. Latihan: jelaskan risiko jika ukuran BPST ditentukan sebelum kebocoran pabrik diperbaiki (jawaban: turbin menjadi kebesaran dan turun efisiensi setelah kebocoran diperbaiki).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan penuh digitalisasi prediktif disesuaikan dengan kematangan infrastruktur TI pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan peta jalan peningkatan performa uap 24 bulan.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang kapasitas pembangkitan kogenerasi menggunakan data konsumsi boros sebelum audit dasar selesai.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); Steam Tip Sheet #11.</em></p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan penerapan buku dan acuan standar terbaru</h3></summary>

  <p><strong>Catatan:</strong> Memberikan penegasan batas penerapan teknis dan acuan standar primer yang digunakan di sepanjang buku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan secara jelas batas keabsahan data ilustratif buku serta kewajiban verifikasi regulasi lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat angka contoh untuk tujuan pembelajaran rekayasa; keharusan mengecek ulang edisi terbaru ASME PTC 4, ISO 50001, ASTM C1055, serta peraturan keselamatan ketel uap pemerintah setempat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Engineering disclaimer; site-specific verification; standard currency.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan data pengujian lapangan langsung, spesifikasi tekanan desain resmi, dan persetujuan insinyur berwenang sebelum mengubah parameter operasi ketel dan header uap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh contoh buku mengacu pada properti uap IAPWS-IF97 dan metodologi standar aktif hingga 2026 (ASME PTC 4-2013 R2023, ISO 50001:2018, U.S. DOE Sourcebook 2nd Ed.). Latihan: sebutkan 2 standar lokal/nasional yang perlu dipadankan saat menerapkan rekomendasi buku ini (jawaban: regulasi keselamatan pesawat uap nasional dan baku mutu air limbah daerah).</p>
  <h4>Batas Cakupan</h4>
  <p>Buku ini bukan pengganti inspeksi statuter ketel uap maupun jasa rekayasa berlisensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan kerangka Blueprint Buku 54 secara utuh dan dapat diaudit.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah setelan tekanan ketel atau katup pengaman hanya berdasarkan contoh numerik buku tanpa evaluasi teknis spesifik fasilitas.</p>
  <p><em>Sumber: U.S. DOE Sourcebook (2nd Ed.); ASME PTC 4-2013 (R2023); ISO 50001:2018.</em></p>
  </details>

</details>

<h2>Daftar Pustaka Kunci</h2>
<ul>
  <li>U.S. Department of Energy (DOE), Advanced Manufacturing Office &amp; NREL. (2012). <em>Improving Steam System Performance: A Sourcebook for Industry</em> (2nd Edition, Revised, DOE/GO-102012-3423, DOI: 10.2172/1094887). https://energy.gov/sites/prod/files/2014/05/f15/steamsourcebook.pdf</li>
  <li>American Society of Mechanical Engineers (ASME). (2023). <em>ASME PTC 4-2013 (R2023): Fired Steam Generators — Performance Test Code</em> (ISBN 978-0-7918-6899-7). https://www.asme.org/codes-standards/find-codes-standards/fired-steam-generators</li>
  <li>International Organization for Standardization (ISO). (2018). <em>ISO 50001:2018 — Energy Management Systems: Requirements with Guidance for Use</em>.</li>
  <li>U.S. Department of Energy (DOE) BestPractices Steam Program. <em>Steam Tip Sheets</em> (#1 Steam Trap Inspection, #2 Insulate Distribution Lines, #3 Flash Steam Recovery, #4 Lower Steam Pressure, #5 Repair Steam Leaks, #8 Condensate Return, #9 Boiler Blowdown Recovery, #11 Backpressure Steam Turbines).</li>
  <li>International Association for the Properties of Water and Steam (IAPWS). <em>IAPWS-IF97 Industrial Formulation for the Thermodynamic Properties of Water and Steam</em>.</li>
  <li>ASTM International. <em>ASTM C680</em> (Heat Gain or Loss and Surface Temperatures of Insulated Pipe) dan <em>ASTM C1055</em> (Heated System Surface Conditions Producing Contact Burn Injuries).</li>
  <li>Efficiency Valuation Organization (EVO). <em>International Performance Measurement and Verification Protocol (IPMVP)</em> — Opsi A–D verifikasi penghematan energi.</li>
  <li>Spirax Sarco. <em>The Steam and Condensate Loop — Steam Engineering Tutorials</em>.</li>
</ul>
