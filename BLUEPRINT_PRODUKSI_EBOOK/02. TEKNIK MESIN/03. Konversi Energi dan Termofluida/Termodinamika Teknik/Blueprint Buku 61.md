<h1>Hukum I Termodinamika: Energi, Entalpi, dan Neraca Energi</h1>

<h2>Daftar Bab Buku 61</h2>

<p><strong>Batas Cakupan:</strong> Hukum I termodinamika untuk sistem tertutup (energi dalam, kalor, kerja batas gerak, kerja poros, proses siklik) dan sistem terbuka (kerja aliran, entalpi, kontinuitas, persamaan energi aliran tunak / SFEE, perangkat rekayasa, proses aliran tak tunak / USFE, keselamatan termal, audit rugi cerobong ketel, dan neraca energi pembangkit uap sederhana). Pembahasan Hukum II, entropi, mesin Carnot, dan efisiensi isentropik berada pada Buku 62; sifat zat murni, diagram P–v–T, dan penyusunan tabel uap berada pada Buku 63; sedangkan persamaan keadaan gas ideal dan derivasi penuh proses politropik berada pada Buku 64.</p>

<p><strong>Ringkasan Eksekutif:</strong> Buku ini memuat 18 bab (92 subbab) berstandar rekayasa Teknik Mesin berbasis satuan SI. Seluruh contoh numerik — mulai dari kerja batas isobarik, kerja pompa air umpan, kecepatan keluar nosel, penukar kalor, pengisian tangki vakum adiabatik, audit rugi cerobong ketel, hingga neraca daya pembangkit uap 8,92 MW — telah diuji konsistensi dimensi dan penutupan neraca energinya secara programatis.</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li>ASME PTC 4-2013. Fired Steam Generators — Performance Test Codes. American Society of Mechanical Engineers.</li>
  <li>ASME BPVC Section I &amp; VIII. Boiler and Pressure Vessel Code (prinsip keselamatan tekanan desain dan katup pengaman).</li>
  <li>Borgnakke, C., &amp; Sonntag, R. E. (2019). Fundamentals of Thermodynamics (10th ed.). Wiley. ISBN 978-1-119-82077-2.</li>
  <li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). Thermodynamics: An Engineering Approach (9th ed.). McGraw-Hill Education. ISBN 978-1-259-82267-4.</li>
  <li>Moran, M. J., Shapiro, H. N., Boettner, D. D., &amp; Bailey, M. B. (2018). Fundamentals of Engineering Thermodynamics (9th ed.). Wiley. ISBN 978-1-119-39138-8.</li>
  <li>NIST Chemistry WebBook (SRD 69). National Institute of Standards and Technology.</li>
</ul>

<details>
<summary><h2>Bab 1: Sistem Termodinamika, Batas Kontrol, dan Konvensi Tanda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan bahasa dasar analisis energi rekayasa: pemilihan sistem tertutup versus volume kontrol, penggambaran skema batas, konsistensi satuan SI, dan konvensi tanda kalor–kerja yang konsisten di seluruh buku.</p>

  <details>
  <summary><h3>A. Sistem tertutup, sistem terbuka, dan sistem terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiga klasifikasi sistem berdasarkan izin lintas massa dan energi pada batasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model sistem tertutup, volume kontrol (terbuka), atau terisolasi secara tepat untuk perangkat teknik mesin.</p>
  <h4>Poin bahasan</h4><p>Kriteria perpindahan massa dan energi; batas tetap versus batas gerak; contoh silinder-piston, nosel, dan tangki berinsulasi sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem tertutup (massa kontrol) memiliki massa konstan m tetapi energi dapat melintasi batas; sistem terbuka (volume kontrol, CV) mengizinkan massa dan energi melintasi permukaan kontrol (CS); sistem terisolasi melarang keduanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi apakah ada aliran masuk/keluar massa selama selang analisis. 2) Bila tidak ada → pilih sistem tertutup. 3) Bila ada → gambar volume kontrol dan tandai semua bukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara di dalam silinder motor dengan katup tertutup merupakan sistem tertutup; turbin uap yang beroperasi tunak merupakan sistem terbuka; termos ideal tertutup rapat merupakan sistem terisolasi. Latihan: klasifikasikan radiator mobil, kompresor piston selama langkah tekan, dan ketel uap yang sedang menyala.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamik sistem multi-komponen kompleks atau CFD tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi wajib sebelum menuliskan neraca energi Bab 5 (tertutup) dan Bab 9 (terbuka).</p>
  <h4>Kesalahan umum</h4><p>Menganggap piston yang bergerak menjadikan silinder sebagai sistem terbuka padahal tidak ada massa yang keluar masuk.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 1.3; Moran dkk. (2018), Bab 1.2.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan batas sistem dan skema diagram rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan menggambar batas sistem putus-putus beserta panah aliran energi dan massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram batas sistem (boundary sketch) yang lengkap dan tidak ambigu untuk persoalan neraca energi.</p>
  <h4>Poin bahasan</h4><p>Garis putus-putus untuk batas sistem/CS; penempatan panah Q_in, Q_out, W_in, W_out, dan ṁ; pembedaan batas diatermal (menghantarkan kalor) dan adiabatik (berinsulasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sistem (boundary) adalah permukaan nyata atau khayal dengan ketebalan nol yang memisahkan sistem dari lingkungan (surroundings). Segala sesuatu di luar batas disebut lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar skema sederhana perangkat. 2) Tarik garis putus-putus mengitari wilayah analisis. 3) Beri label semua interaksi kalor, kerja poros/listrik, dan aliran massa tepat pada tempatnya memotong garis batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menganalisis pemanas air listrik, bila batas ditarik hanya pada air (tanpa kumparan), energi masuk dicatat sebagai kalor Q_in; bila kumparan dimasukkan ke dalam batas, energi masuk dicatat sebagai kerja listrik W_e,in. Latihan: gambar dua pilihan batas berbeda untuk kompresor udara berpendingin udara.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada skema 2D konseptual, bukan gambar teknik detail CAD atau toleransi GD&amp;T.</p>
  <h4>Keterkaitan</h4><p>Mendukung langsung ketepatan penentuan suku energi pada Bab 3 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gesekan atau rugi pompa ke dalam dua suku sekaligus karena batas sistem tidak konsisten.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 1.2; Borgnakke &amp; Sonntag (2019), Bab 2.1.</p>
  </details>

  <details>
  <summary><h3>C. Konvensi tanda kalor dan kerja dalam analisis energi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan satu konvensi tanda eksplisit agar tidak terjadi salah jumlah pada neraca energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konvensi tanda masuk/keluar maupun konvensi klasik (Q masuk positif, W keluar positif) secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Perbandingan konvensi notasi eksplisit E_in − E_out = ΔE_system (Çengel) versus Q − W = ΔE (Moran/Borgnakke); konversi antar konvensi; arti tanda negatif pada hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada konvensi klasik teknik mesin: Q &gt; 0 bila kalor masuk ke sistem, W &gt; 0 bila kerja dilakukan oleh sistem (keluar). Bentuk eksplisit bebas-bingung memakai besaran positif Q_in, Q_out, W_in, W_out.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih satu konvensi pada awal penyelesaian soal. 2) Tuliskan arah panah asumsi di skema. 3) Jika hasil perhitungan bernilai negatif, simpulkan bahwa arah interaksi sebenarnya berlawanan dengan asumsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kalor keluar 50 kJ dan kerja poros masuk 80 kJ, dalam konvensi klasik Q = −50 kJ dan W = −80 kJ, sehingga Q − W = −50 − (−80) = +30 kJ. Latihan: nyatakan ulang W_keluar = 120 kW dan Q_masuk = 40 kW pada kedua konvensi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konvensi kimia (ΔU = q + w dengan kerja masuk positif) kecuali sebagai catatan pembanding.</p>
  <h4>Keterkaitan</h4><p>Dipakai seragam di seluruh contoh numerik Bab 4–18.</p>
  <h4>Kesalahan umum</h4><p>Mencampur konvensi fisika/kimia (W masuk positif) dengan persamaan Q − W = ΔU.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.4; Moran dkk. (2018), Bab 2.2.</p>
  </details>

  <details>
  <summary><h3>D. Sistem satuan SI dan pemeriksaan homogenitas dimensi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ketepatan satuan energi (J, kJ, MJ), daya (W, kW, MW), tekanan (Pa, kPa, MPa), dan laju massa (kg/s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan konversi satuan energi–daya secara bebas galat serta memverifikasi homogenitas dimensi setiap suku persamaan.</p>
  <h4>Poin bahasan</h4><p>Hubungan 1 kPa·m^3 = 1 kJ; 1 kJ/s = 1 kW; 1 m^2/s^2 = 1 J/kg = 0,001 kJ/kg; penanganan tekanan gage vs absolut (P_abs = P_gage + P_atm).</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi energi adalah [M L^2 T^{−2}] (joule = N·m = Pa·m^3), sedangkan daya adalah energi per waktu [M L^2 T^{−3}] (watt = J/s). Tekanan absolut wajib dipakai pada sifat termodinamika.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Konversikan seluruh tekanan ke kPa absolut dan laju massa ke kg/s. 2) Ubah energi kinetik V^2/2 (m^2/s^2) dan potensial gz ke kJ/kg dengan membagi 1000. 3) Cek kesamaan satuan di kiri dan kanan tanda sama dengan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air bertekanan gage 250 kPa pada P_atm = 101,3 kPa memiliki P_abs = 351,3 kPa; produk P·V = 351,3 kPa × 0,2 m^3 = 70,26 kJ. Latihan: konversikan energi kinetik spesifik aliran gas 120 m/s dari m^2/s^2 ke kJ/kg (jawab: 7,20 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas sistem satuan US Customary (Btu, lbf, ft) secara mendalam selain rujukan konversi singkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat kendali mutu hitung bagi seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi suku V^2/2 dan gz dengan 1000 sehingga mencampur J/kg dengan kJ/kg.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 1.2; Moran dkk. (2018), Bab 1.5.</p>
  </details>

  <details>
  <summary><h3>E. Sifat intensif, ekstensif, dan besaran spesifik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat yang bergantung pada ukuran sistem dari sifat bebas massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan energi ekstensif (kJ, kW) menjadi bentuk spesifik per satuan massa (kJ/kg) dan memakainya dalam pemodelan.</p>
  <h4>Poin bahasan</h4><p>Notasi huruf besar untuk ekstensif (U, H, V, E) dan huruf kecil untuk spesifik (u, h, v, e); tekanan P dan temperatur T sebagai sifat intensif; definisi sifat keadaan versus fungsi lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat ekstensif bernilai proporsional dengan massa m (misal U = m·u), sedangkan sifat intensif tidak bergantung massa (misal T, P, ρ = 1/v).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bagilah seluruh sifat ekstensif dengan massa m (atau laju massa ṁ untuk sistem aliran). 2) Gunakan huruf kecil untuk besaran spesifik (u, h, v, ke, pe). 3) Pastikan satuan akhir kJ/kg.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki 2,5 kg air memiliki energi dalam total U = 1050 kJ, sehingga energi dalam spesifiknya u = 1050 / 2,5 = 420 kJ/kg. Latihan: klasifikasikan massa, volume spesifik, entalpi total, tekanan, dan daya poros ke sifat intensif/ekstensif.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun tabel sifat zat murni lengkap (dirujuk ke Buku 63).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan notasi huruf kecil/besar yang dipakai konsisten sejak Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi dalam U sama dengan sifat intensif lalu mengalikannya dengan massa dua kali.</p>
  <p><strong>Sumber:</strong> Borgnakke &amp; Sonntag (2019), Bab 2.2; Çengel, Boles, &amp; Kanoğlu (2019), Bab 1.4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Bentuk Energi Total: Energi Dalam, Kinetik, dan Potensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen energi makroskopik dan mikroskopik yang tersimpan di dalam suatu sistem. Fokusnya adalah formulasi kuantitatif energi total E = U + KE + PE serta kapan KE dan PE dapat diabaikan.</p>

  <details>
  <summary><h3>A. Energi dalam (U) sebagai energi mikroskopik sistem</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal molekular energi dalam tanpa mencampurkannya dengan kalor yang ditransfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan komponen penyusun energi dalam (sensibel, laten, kimia, dan nuklir) serta mengidentifikasinya pada proses teknik mesin.</p>
  <h4>Poin bahasan</h4><p>Energi translasi, rotasi, dan vibrasi molekul (energi sensibel); energi ikatan fase (energi laten); energi ikatan kimia; penegasan bahwa U adalah sifat keadaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi dalam U (kJ) adalah jumlah seluruh bentuk energi mikroskopik dalam suatu sistem. Energi dalam spesifik u = U/m bersatuan kJ/kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pada proses tanpa reaksi kimia dan nuklir, fokuskan perubahan ΔU pada energi sensibel dan laten. 2) Gunakan data Δu dari kalor jenis (Bab 6) atau tabel zat murni (Buku 63).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemanasan air cair dari 25°C ke 80°C menaikkan energi sensibel (translasi/vibrasi molekul); pendidihan air pada 100°C menaikkan energi laten untuk memutus ikatan antarmolekul. Latihan: jelaskan mengapa 'kandungan kalor dalam benda' adalah istilah tidak baku dibandingkan energi dalam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika statistik atau perhitungan energi ikatan reaksi pembakaran secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi suku penyimpanan utama pada Hukum I Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyebut energi dalam U sebagai 'panas yang tersimpan' padahal kalor hanya ada saat melintasi batas.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.2; Moran dkk. (2018), Bab 2.1.</p>
  </details>

  <details>
  <summary><h3>B. Energi kinetik (KE) dan energi potensial (PE) makroskopik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan energi gerak dan ketinggian sistem relatif terhadap kerangka acuan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung KE, PE, ke, dan pe dalam satuan kJ dan kJ/kg serta membandingkan magnitudonya terhadap Δu.</p>
  <h4>Poin bahasan</h4><p>Rumus KE = (1/2)mV^2 dan PE = mgz; bentuk spesifik ke = V^2/2000 dan pe = gz/1000 (kJ/kg); pengaruh percepatan gravitasi standar g = 9,81 m/s^2.</p>
  <h4>Definisi &amp; notasi</h4><p>KE (kJ) = mV^2/2000 dan PE (kJ) = mgz/1000, dengan V dalam m/s, g dalam m/s^2, z dalam m, dan m dalam kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan datum ketinggian z = 0. 2) Hitung ke = V^2/2000 (kJ/kg) dan pe = 9,81·z/1000 (kJ/kg). 3) Bandingkan dengan Δu atau Δh untuk menilai signifikansinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: aliran air atau uap dengan kecepatan V = 40 m/s pada ketinggian z = 50 m memiliki ke = 40^2/2000 = 0,800 kJ/kg dan pe = 9,81 × 50/1000 = 0,4905 kJ/kg (keduanya jauh lebih kecil dibanding perubahan entalpi turbin ratusan kJ/kg!). Latihan: hitung kecepatan yang menghasilkan ke = 10 kJ/kg (jawab: 141,4 m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek relativistik atau energi kinetik rotasi benda kaku kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan suku energi makroskopik untuk persamaan energi aliran tunak Bab 9 dan nosel Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi 1000 saat memasukkan V dalam m/s sehingga menghasilkan angka 1000 kali terlalu besar.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.2; Moran dkk. (2018), Bab 2.1.</p>
  </details>

  <details>
  <summary><h3>C. Energi total E dan sistem stasioner</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan energi ketika pusat massa sistem tidak bergerak dan tidak berubah ketinggian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi syarat sistem stasioner sehingga ΔE = ΔU dapat digunakan secara sah.</p>
  <h4>Poin bahasan</h4><p>Definisi E = U + KE + PE; bentuk laju Ė = ṁ(u + V^2/2000 + gz/1000); kondisi stasioner ΔKE = ΔPE = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu sistem tertutup disebut stasioner bila kecepatan dan ketinggian pusat massanya tetap sepanjang proses, sehingga ΔE = ΔU.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah kecepatan dan elevasi sistem berubah selama proses. 2) Bila tetap → tulis ΔE = ΔU. 3) Bila berubah (misal kendaraan yang mengerem) → pertahankan ΔKE atau ΔPE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air dalam tangki kaku yang dipanaskan di atas kompor diam di tempat → ΔKE = ΔPE = 0 sehingga ΔE = ΔU. Latihan: tentukan suku mana dalam ΔE yang tak nol saat air dipompa naik 25 m dari kolam ke tandon atas.</p>
  <h4>Batas Cakupan</h4><p>Asumsi stasioner tidak berlaku untuk analisis kendaraan, turbin angin, atau nosel berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjembatani definisi energi ke bentuk sederhana Hukum I di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencoret ΔKE pada nosel atau turbin angin di mana energi kinetik justru merupakan keluaran utama.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.2; Borgnakke &amp; Sonntag (2019), Bab 2.6.</p>
  </details>

  <details>
  <summary><h3>D. Energi sebagai fungsi keadaan (sifat titik)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa ΔE hanya bergantung pada keadaan awal dan akhir, bukan lintasan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat fungsi keadaan ΔU = U_2 − U_1 dan membedakannya dari fungsi lintasan Q dan W.</p>
  <h4>Poin bahasan</h4><p>Notasi diferensial eksak dU, dE versus diferensial tak eksak δQ, δW; konsekuensi integral siklus ∮ dU = 0; analogi perpindahan posisi versus jarak tempuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap proses antara keadaan 1 dan keadaan 2, ∫_1^2 dE = E_2 − E_1 tidak bergantung lintasan; untuk siklus tertutup, ∮ dE = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan indeks keadaan (1, 2) pada U_2 − U_1. 2) Gunakan notasi proses (Q_{12}, W_{12}) pada kalor dan kerja, BUKAN Q_2 − Q_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memanaskan air dari 20°C ke 60°C dengan api langsung atau dengan pengaduk mekanis memberi ΔU yang persis sama, meskipun nilai Q dan W masing-masing lintasan berbeda. Latihan: jelaskan mengapa menulis ΔW = W_2 − W_1 adalah notasi yang keliru.</p>
  <h4>Batas Cakupan</h4><p>Bukti matematis kalkulus multivariat untuk diferensial eksak hanya dirujuk singkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penting untuk memahami Hukum I proses siklik pada Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menulis ΔQ atau ΔW seolah-olah kalor dan kerja tersimpan sebagai sifat di dalam sistem.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 2.2; Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.3.</p>
  </details>

  <details>
  <summary><h3>E. Kapan KE dan PE boleh diabaikan dalam perhitungan rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan praktis orde magnitudo agar penyederhanaan model rekayasa tetap dapat dipertanggungjawabkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah kontribusi ΔKE dan ΔPE kurang dari 1% terhadap ΔU atau ΔH sebelum mencoretnya.</p>
  <h4>Poin bahasan</h4><p>Kriteria galat relatif &lt; 1%; tabel ambang kecepatan untuk gas (Δh ≈ 100 kJ/kg → V &lt; 45 m/s) dan perbedaan tinggi untuk uap/air; kehati-hatian pada sistem hidraulik.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku Δke dapat diabaikan bila |Δke| ≪ |Δh| (lazimnya &lt; 1% dari |Δh|); suku Δpe dapat diabaikan bila perbedaan elevasi Δz kecil sehingga gΔz/1000 ≪ |Δh|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Taksir orde |Δh| perangkat. 2) Hitung |Δke| = |V_2^2 − V_1^2|/2000 dan |Δpe| = 9,81|z_2 − z_1|/1000. 3) Bila rasio &lt; 1%, coret sambil mencantumkan asumsi secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penukar kalor dengan Δh = 150 kJ/kg, kecepatan aliran 10 m/s hanya menyumbang ke = 0,05 kJ/kg (0,03% — sangat aman diabaikan!). Sebaliknya, pada turbin air terjun dengan Δz = 100 m, pe = 0,981 kJ/kg justru merupakan energi utama! Latihan: hitung rasio ke/Δh untuk udara berkecepatan 150 m/s dengan Δh = 200 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Aturan 1% merupakan panduan praktis umum; audit presisi ASME memerlukan evaluasi penuh.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca membuat asumsi eksplisit pada seluruh soal Bab 9–18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan Δpe pada analisis pompa air gedung tinggi atau pembangkit listrik tenaga air (PLTA).</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.2; Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme Transfer Energi: Kalor dan Daya Mekanis</h2></summary>
<p><strong>Catatan:</strong> Energi hanya melintasi batas sistem tertutup melalui dua mekanisme: kalor dan kerja. Bab ini mengkaji sifat keduanya, laju transfer (daya), serta bentuk kerja mekanis dan listrik umum dalam teknik mesin.</p>

  <details>
  <summary><h3>A. Kalor (Q) sebagai energi akibat perbedaan temperatur</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kalor dari energi dalam serta mengenali syarat proses adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi arah dan besar transfer kalor Q serta laju perpindahan kalor Q̇ pada batas sistem.</p>
  <h4>Poin bahasan</h4><p>Gaya penggerak ΔT; satuan J, kJ, dan W = J/s; definisi proses adiabatik (Q = 0) dan mengapa adiabatik ≠ isotermal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalor Q (kJ) adalah energi yang berpindah melintasi batas sistem semata-mata karena perbedaan temperatur. Laju kalor Q̇ = dQ/dt bersatuan kW.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan ada perbedaan temperatur antara sistem dan lingkungan. 2) Untuk Q̇ konstan selama Δt, gunakan Q = Q̇·Δt. 3) Bila batas terinsulasi sempurna atau Δt sangat singkat, asumsikan Q = 0 (adiabatik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor listrik melepaskan kalor Q̇_out = 0,8 kW ke ruangan selama 30 menit (1800 s), sehingga Q_out = 0,8 × 1800 = 1440 kJ. Latihan: berikan contoh proses adiabatik yang temperaturnya justru naik drastis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan koefisien konduksi, konveksi, atau radiasi (ranah rumpun Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4><p>Menjadi satu dari dua mekanisme transfer energi pada Hukum I Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap proses adiabatik (Q = 0) pasti berarti temperaturnya konstan (ΔT = 0).</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.3; Moran dkk. (2018), Bab 2.4.</p>
  </details>

  <details>
  <summary><h3>B. Kerja (W) dan laju kerja atau daya (Ẇ)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kerja dalam perspektif termodinamika teknik dan membedakannya dari definisi mekanika dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu interaksi energi di batas sistem tergolong kerja mekanis, kerja listrik, atau kalor.</p>
  <h4>Poin bahasan</h4><p>Definisi kerja termodinamika (pengangkatan beban tunggal di luar batas); daya Ẇ = δW/dt (kW); konvensi energi per satuan massa w = W/m (kJ/kg).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja W (kJ) adalah setiap interaksi energi melintasi batas sistem yang tidak digerakkan oleh perbedaan temperatur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji apakah interaksi melintasi batas disebabkan ΔT. 2) Jika bukan karena ΔT, kategorikan sebagai kerja W. 3) Hubungkan daya dan waktu: W = ∫ Ẇ dt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: energi listrik yang mengalir melalui kawat ke dalam resistor pemanas di dalam tangki adalah kerja listrik W_e,in = V·I·Δt (karena tidak digerakkan oleh ΔT). Latihan: hitung kerja listrik total selama 10 menit oleh pemanas 220 V, 10 A (jawab: 1320 kJ).</p>
  <h4>Batas Cakupan</h4><p>Kualitas kerja terhadap kalor dari sudut pandang entropi dibahas pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kalor (3A) sebagai suku interaksi pada neraca energi.</p>
  <h4>Kesalahan umum</h4><p>Menyebut energi listrik yang masuk elemen pemanas sebagai 'kalor listrik' alih-alih kerja listrik W_e.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 2.2; Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.4.</p>
  </details>

  <details>
  <summary><h3>C. Kerja poros (W_sh) pada mesin berputar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya mekanis yang ditransmisikan oleh poros turbin, kompresor, pompa, dan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan torsi T, kecepatan putar n (rpm) atau ω (rad/s), dan daya poros Ẇ_sh.</p>
  <h4>Poin bahasan</h4><p>Rumus Ẇ_sh = T·ω = 2π·n·T/60 (W); konversi ke kW; peran torsi terukur pada dinamometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja poros Ẇ_sh (kW) adalah gaya kali jarak yang bekerja melalui rotasi poros dengan torsi T (N·m) dan kecepatan sudut ω = 2πn/60 (rad/s), sehingga Ẇ_sh = (2πnT)/(60.000) kW.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ubah putaran dari rpm ke rad/s (ω = 2πn/60). 2) Kalikan dengan torsi T (N·m) untuk memperoleh watt. 3) Bagi 1000 untuk memperoleh kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros turbin berputar pada 3000 rpm dengan torsi T = 1200 N·m menghasilkan daya Ẇ_sh = 2π × 3000 × 1200 / 60.000 = 376,99 kW. Latihan: hitung torsi poros motor listrik 15 kW yang berputar pada 1500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kekuatan puntir atau pemilihan bahan poros (ranah Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Menjadi suku utama kerja keluar/masuk pada analisis perangkat putar Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan putaran rpm langsung ke rumus T·ω tanpa mengonversinya ke rad/s.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.5; Borgnakke &amp; Sonntag (2019), Bab 3.3.</p>
  </details>

  <details>
  <summary><h3>D. Kerja listrik, kerja pegas, dan kerja pengaduk</h3></summary>
  <p><strong>Catatan:</strong> Mencatat bentuk-bentuk kerja non-batas yang sering muncul dalam sistem tertutup rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar kerja listrik W_e, kerja pegas W_s, dan pengaruh kerja pengaduk W_paddle dalam neraca energi.</p>
  <h4>Poin bahasan</h4><p>Ẇ_e = V·I (W); W_s = (1/2)k(x_2^2 − x_1^2) (J); sifat ireversibel pengaduk mekanis (selalu masuk ke sistem, tak pernah keluar).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja pegas W_s = ∫ k x dx = (1/2)k(x_2^2 − x_1^2) dengan k dalam N/m; kerja listrik W_e = ∫ V I dt.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi semua mekanisme kerja selain kerja batas gerak. 2) Tulis tanda masing-masing sesuai arah masuk/keluar batas sistem. 3) Jumlahkan menjadi kerja non-batas total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas linear dengan konstanta k = 200 kN/m ditekan sejauh 5 cm (0,05 m) dari posisi bebasnya membutuhkan kerja masuk W_s = 0,5 × 200 × (0,05)^2 = 0,25 kJ. Latihan: hitung energi listrik selama 15 menit dari aki 12 V yang memasok arus 5 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pegas non-linear atau sistem elektromagnetik kompleks.</p>
  <h4>Keterkaitan</h4><p>Dipakai bersama kerja batas gerak pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi sentimeter ke meter saat menghitung (1/2)k x^2.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.5; Moran dkk. (2018), Bab 2.2.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan efisiensi mekanis versus konversi energi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rasio keluaran-masukan perangkat mekanis dari konsep efisiensi termal Hukum II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi mekanis motor, pompa, dan turbin sederhana berdasarkan neraca daya.</p>
  <h4>Poin bahasan</h4><p>Definisi η_mech = Ẇ_out / Ẇ_in; energi hilang akibat gesekan bantalan dan rugi lilitan yang berubah menjadi kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi perangkat mekanis/elektrik didefinisikan sebagai perbandingan daya berguna keluar terhadap daya masuk: η = Ẇ_keluar,berguna / Ẇ_masuk (selalu ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur atau ketahui daya listrik/poros masuk. 2) Ukur daya mekanis/fluida berguna keluar. 3) Hitung η = Ẇ_keluar / Ẇ_masuk; selisih Ẇ_masuk − Ẇ_keluar terbuang sebagai kalor gesekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor listrik menyerap 10 kW dan menyalurkan daya poros 8,8 kW → η = 0,88 (88%), sedangkan 1,2 kW dilepas ke udara sebagai kalor. Latihan: tentukan daya listrik yang dibutuhkan pompa dengan efisiensi 75% untuk menyalurkan daya fluida 6 kW.</p>
  <h4>Batas Cakupan</h4><p>Batas efisiensi termal maksimum Carnot dan entropi dibahas penuh pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar praktis menuju efisiensi isentropik (Buku 62) dan audit energi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan efisiensi mekanis motor (bisa 90%+) dengan efisiensi termal mesin kalor.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.6; Moran dkk. (2018), Bab 2.5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kerja Batas Gerak pada Sistem Tertutup (W_b = ∫ P dV)</h2></summary>
<p><strong>Catatan:</strong> Pada perangkat silinder-piston, ekspansi dan kompresi menghasilkan kerja batas gerak. Bab ini membedah rumus integral P dV, tafsiran luas diagram P–V, dan beberapa lintasan proses standar.</p>

  <details>
  <summary><h3>A. Penurunan kerja batas kuasi-kesetimbangan W_b = ∫ P dV</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan kerja mekanis F ds menjadi integral tekanan terhadap volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat kuasi-kesetimbangan dan menghitung kerja batas pada perubahan volume berhingga.</p>
  <h4>Poin bahasan</h4><p>Hubungan F = P·A dan dV = A·ds; syarat proses kuasi-kesetimbangan (tekanan seragam di seluruh batas); konvensi tanda positif saat ekspansi (dV &gt; 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proses kuasi-kesetimbangan pada sistem tertutup, kerja batas gerak adalah W_b = ∫_1^2 P dV (kJ bila P dalam kPa dan V dalam m^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan proses berlangsung cukup lambat (kuasi-kesetimbangan). 2) Nyatakan tekanan P sebagai fungsi dari V. 3) Integralkan dari V_1 ke V_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ekspansi menimbulkan W_b &gt; 0 (kerja keluar dari sistem); kompresi menimbulkan W_b &lt; 0 (kerja masuk ke sistem). Latihan: jelaskan mengapa ekspansi bebas ke ruang vakum menghasilkan W_b = 0 meski ΔV &gt; 0.</p>
  <h4>Batas Cakupan</h4><p>Bukan untuk aliran fluida melintasi volume kontrol (kerja aliran PV dibahas di Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep kerja Bab 3B ke hukum pertama silinder-piston Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ∫ P dV pada ekspansi bebas (free expansion) yang tidak kuasi-kesetimbangan.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 4.1; Moran dkk. (2018), Bab 2.2.</p>
  </details>

  <details>
  <summary><h3>B. Tafsiran luas di bawah kurva diagram P–V</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan kerja batas sebagai besaran yang bergantung lintasan pada bidang P–V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja batas secara grafis dari kurva linear bertahap dan membandingkan dua lintasan berbeda.</p>
  <h4>Poin bahasan</h4><p>Luas trapesium/persegi panjang di bawah lintasan; efek lintasan berbeda antara titik 1 dan 2 yang sama; luas bersih siklus tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Besaran W_b tepat sama dengan luas daerah di bawah kurva proses pada diagram P–V; untuk siklus tertutup, W_net adalah luas yang dilingkupi lintasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot pasangan titik (V, P) berurutan. 2) Bagi daerah menjadi bentuk geometri sederhana (persegi panjang dan segitiga). 3) Jumlahkan luas bertanda (positif ke kanan, negatif ke kiri).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tekanan naik linear dari 100 kPa (V_1 = 0,2 m^3) ke 300 kPa (V_2 = 0,4 m^3) menghasilkan luas trapesium W_b = 0,5 × (100 + 300) × (0,4 − 0,2) = 40 kJ. Latihan: hitung kerja bersih sebuah siklus persegi panjang antara P = 100–300 kPa dan V = 0,1–0,3 m^3.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas diagram P–V; diagram T–s dan P–h dibahas di Buku 62 dan 63.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi visual perbedaan sifat keadaan versus fungsi lintasan (Bab 2D).</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai absolut luas saat lintasan bergerak ke kiri (kompresi) tanpa memberi tanda negatif.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 2.2; Borgnakke &amp; Sonntag (2019), Bab 3.3.</p>
  </details>

  <details>
  <summary><h3>C. Kerja batas pada proses isokorik dan isobarik</h3></summary>
  <p><strong>Catatan:</strong> Dua kasus integral paling sederhana pada sistem tertutup: volume konstan dan tekanan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja batas pada wadah kaku (V konstan) dan silinder-piston berpemberat bebas (P konstan).</p>
  <h4>Poin bahasan</h4><p>Proses isokorik (V = tetap → W_b = 0); proses isobarik (P = tetap → W_b = P(V_2 − V_1)); aplikasi praktis ketel dan piston tanpa hambatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada isokorik W_b = 0; pada isobarik W_b = P_0(V_2 − V_1) = mP_0(v_2 − v_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah wadah kaku → langsung setel W_b = 0. 2) Cek apakah piston bebas bermassa konstan → keluarkan P_0 dari integral. 3) Kalikan P_0 (kPa) dengan ΔV (m^3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: gas dalam silinder-piston berekspansi pada tekanan konstan P_0 = 200 kPa dari V_1 = 0,10 m^3 ke V_2 = 0,25 m^3 menghasilkan W_b = 200 × (0,25 − 0,10) = 30,00 kJ. Latihan: tentukan kerja batas jika gas didinginkan secara isobarik pada 150 kPa dari 0,40 m^3 ke 0,20 m^3.</p>
  <h4>Batas Cakupan</h4><p>Persamaan keadaan gas ideal untuk menentukan v_2 dibahas lengkap di Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan hubungan kalor isobarik Q = ΔH pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan selalu konstan selama pemanasan dalam tangki kaku.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 4.1; Borgnakke &amp; Sonntag (2019), Bab 3.3.</p>
  </details>

  <details>
  <summary><h3>D. Kerja batas pada proses dengan pegas pembatas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis silinder-piston yang ditahan pegas linear di mana P berubah linear terhadap V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tekanan akhir dan kerja batas gas yang mendorong piston berpembeban pegas linear.</p>
  <h4>Poin bahasan</h4><p>Gaya pegas F_s = k(x − x_0); hubungan linear P = P_0 + (k/A^2)(V − V_0); integral trapesium W_b = [(P_1 + P_2)/2](V_2 − V_1).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena P berubah linear terhadap V, kerja batas pada piston berpegas sama dengan luas trapesium: W_b = (P_1 + P_2)(V_2 − V_1)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan luas penampang piston A dan konstanta pegas k. 2) Hitung tekanan akhir P_2 = P_1 + kΔV/A^2. 3) Hitung W_b sebagai luas trapesium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila P_1 = 200 kPa, V_1 = 0,10 m^3 naik linear ke P_2 = 350 kPa, V_2 = 0,20 m^3 akibat pegas, maka W_b = 0,5 × (200 + 350) × 0,10 = 27,5 kJ. Latihan: hitung kerja yang diserap pegas saja bila tekanan atmosfer di luar piston 100 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pegas non-linear atau gesekan cincin piston.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kerja batas 4A dengan kerja pegas Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus isobarik P_1ΔV pada sistem piston berpegas.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 4.1; Moran dkk. (2018), Bab 2.2.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan rumus kerja batas untuk proses politropik umum</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan formula integral PV^n = C secukupnya sebagai jembatan ke Buku 64 tanpa mengulang derivasi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan formula kerja batas PV^n = C ketika nilai indeks n dan keadaan 1–2 telah diberikan.</p>
  <h4>Poin bahasan</h4><p>Rumus n ≠ 1: W_b = (P_2 V_2 − P_1 V_1)/(1 − n); rumus n = 1 (isotermal gas ideal): W_b = P_1 V_1 ln(V_2/V_1); catatan batas cakupan Buku 64.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk hubungan kuasi-kesetimbangan PV^n = konstan: W_b = (P_2 V_2 − P_1 V_1)/(1 − n) bila n ≠ 1, dan W_b = P_1 V_1 ln(V_2/V_1) bila n = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah n = 1 atau n ≠ 1. 2) Pastikan P dalam kPa dan V dalam m^3. 3) Evaluasi ekspresi langsung tanpa membagi nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara pada P_1 = 100 kPa, V_1 = 0,5 m^3 dikompresi dengan n = 1 ke V_2 = 0,25 m^3 → W_b = 100 × 0,5 × ln(0,5) = −34,66 kJ (tanda minus = kerja masuk!). Latihan: bandingkan hasil tersebut dengan n = 1,4 jika P_2 = 263,9 kPa.</p>
  <h4>Batas Cakupan</h4><p>Derivasi lengkap sifat gas ideal dan proses politropik isentropik/adiabatik berada pada Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan terhadap Buku 64 sembari melengkapi perangkat hitung kerja batas.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai n − 1 di penyebut tanpa menyesuaikan urutan P_2 V_2 − P_1 V_1 sehingga tanda kerja terbalik.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 4.1; Moran dkk. (2018), Bab 2.2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Hukum I untuk Sistem Tertutup dan Proses Siklik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan Hukum I Termodinamika (kekekalan energi) untuk sistem tertutup dalam bentuk perubahan total, bentuk laju, maupun proses siklik lengkap.</p>

  <details>
  <summary><h3>A. Pernyataan prinsip kekekalan energi untuk sistem tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan persamaan neraca energi dasar E_in − E_out = ΔE_system.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan bentuk baku Q − W = ΔU + ΔKE + ΔPE pada beragam skenario sistem tertutup.</p>
  <h4>Poin bahasan</h4><p>Asal empiris percobaan Joule; tidak ada energi yang diciptakan atau dimusnahkan; tiga bentuk ekuivalen: total (kJ), spesifik (kJ/kg), dan laju (kW).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem tertutup selama proses 1→2: Q_{12} − W_{12} = ΔU + ΔKE + ΔPE (dengan konvensi Q masuk positif, W keluar positif).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan batas sistem tertutup dan keadaan 1, 2. 2) Identifikasi semua Q dan W (batas + poros + listrik). 3) Evaluasi ΔE = ΔU + ΔKE + ΔPE. 4) Selesaikan peubah tak diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: sistem tertutup melepaskan kalor 50 kJ (Q = −50 kJ), menerima kerja pengaduk 80 kJ (W_in = 80 kJ), dan menghasilkan kerja batas 20 kJ (W_out = 20 kJ). Kerja bersih keluar W = 20 − 80 = −60 kJ → ΔU = −50 − (−60) = +10,0 kJ! Latihan: cari Q bila ΔU = −120 kJ dan kerja masuk total 45 kJ.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas suku energi aliran massa (dikerjakan pada Bab 7–9).</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh definisi Bab 1–4 menjadi satu persamaan inti.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kerja masuk dan kerja keluar tanpa tanda sehingga menghasilkan ΔU yang salah.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.6; Moran dkk. (2018), Bab 2.5.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk laju (rate form) Hukum I sistem tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk diferensial terhadap waktu Q̇ − Ẇ = dE/dt untuk proses transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju perubahan energi dalam dU/dt ketika laju kalor dan daya listrik diketahui.</p>
  <h4>Poin bahasan</h4><p>Persamaan Q̇ − Ẇ = dU/dt + dKE/dt + dPE/dt; contoh pemanasan transien tangki air dan pendinginan blok logam; integrasi terhadap waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap saat t, selisih laju kalor masuk dan daya keluar sama dengan laju kenaikan energi total sistem: Q̇ − Ẇ = dE/dt (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan semua suku berdimensi daya (kW). 2) Untuk laju konstan, kalikan dengan Δt guna memperoleh kJ. 3) Untuk laju berubah-ubah terhadap t, integralkan dari t_1 ke t_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemanas listrik memasok Ẇ_e,in = 1,5 kW ke dalam tangki air tertutup stasioner yang kehilangan kalor Q̇_out = 0,3 kW → dU/dt = −0,3 − (−1,5) = +1,2 kW! Dalam 100 s, ΔU = +120 kJ. Latihan: hitung waktu yang dibutuhkan untuk menaikkan energi dalam air sebesar 600 kJ pada kondisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sistem tertutup; bentuk laju volume kontrol dibahas pada Bab 9A.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah pengantara menuju proses tak tunak Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan satuan kJ (energi) dan kW (daya) dalam satu persamaan tanpa mengali Δt.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 2.5; Borgnakke &amp; Sonntag (2019), Bab 3.4.</p>
  </details>

  <details>
  <summary><h3>C. Hukum I untuk proses isobarik dan munculnya perubahan entalpi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa kombinasi U + PV muncul secara alami pada pemanasan silinder-piston tekanan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa Q_isobarik = ΔH pada sistem tertutup stasioner tanpa kerja non-batas.</p>
  <h4>Poin bahasan</h4><p>Substitusi W_b = P(V_2 − V_1) ke Q − W_b = U_2 − U_1; pengelompokan (U_2 + P_2 V_2) − (U_1 + P_1 V_1) = H_2 − H_1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sistem tertutup stasioner hanya mengalami kerja batas kuasi-kesetimbangan pada tekanan konstan, maka Q = (U_2 + P_2 V_2) − (U_1 + P_1 V_1) = H_2 − H_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek tiga syarat: sistem tertutup stasioner, hanya kerja batas (W_non-b = 0), dan P = tetap. 2) Bila ketiga syarat terpenuhi, langsung pakai Q = m(h_2 − h_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika uap dalam piston isobarik naik dari h_1 = 2700 kJ/kg ke h_2 = 3100 kJ/kg untuk m = 2 kg, maka Q = 2 × (3100 − 2700) = 800 kJ (sudah mencakup kerja ekspansi!). Latihan: jelaskan mengapa Q ≠ ΔU pada proses isobarik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila terdapat pengaduk atau elemen listrik di dalam batas sistem (karena W_non-b ≠ 0).</p>
  <h4>Keterkaitan</h4><p>Memberikan motivasi langsung bagi definisi formal entalpi H pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Q = ΔH pada tangki kaku (isokorik), padahal di sana Q = ΔU.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 4.2; Moran dkk. (2018), Bab 3.3.</p>
  </details>

  <details>
  <summary><h3>D. Hukum I untuk proses siklik (∮ δQ = ∮ δW)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat ΔE = 0 pada siklus termodinamika yang kembali tepat ke keadaan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kalor bersih atau kerja bersih satu siklus serta mengevaluasi kesetimbangan neraca siklus multi-proses.</p>
  <h4>Poin bahasan</h4><p>Identitas ∮ dE = 0 ⇒ Q_net = W_net (Q_in − Q_out = W_out − W_in); tabel neraca siklus 4 proses (misal Otto/Rankine sederhana).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena energi E adalah sifat keadaan, untuk setiap siklus tertutup berlaku Q_siklus = W_siklus (atau dalam laju: Q̇_in − Q̇_out = Ẇ_out − Ẇ_in).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun tabel dengan kolom: Proses | Q (kJ) | W (kJ) | ΔU (kJ). 2) Isi Q − W = ΔU di setiap baris. 3) Jumlahkan seluruh baris dan verifikasi ΣΔU = 0 sehingga ΣQ = ΣW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah siklus menerima Q_in = 1000 kJ dan membuang Q_out = 650 kJ, maka kerja bersih keluar wajib W_net = 350 kJ (η_th = 35%). Latihan: lengkapi tabel 3 proses dengan data (1→2: Q = 0, W = −50 kJ), (2→3: Q = 200 kJ, W = 40 kJ), (3→1: W = 0, cari Q dan ΔU).</p>
  <h4>Batas Cakupan</h4><p>Batas maksimum η_th dan pernyataan Kelvin–Planck dibahas penuh pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja kajian kasus siklus pembangkit uap pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mesin dengan η_th = 100% sah secara Hukum II hanya karena mematuhi Q_net = W_net.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 2.6; Çengel, Boles, &amp; Kanoğlu (2019), Bab 2.6.</p>
  </details>

  <details>
  <summary><h3>E. Strategi penyelesaian masalah neraca energi sistem tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur sistematis 5-langkah agar tidak ada suku yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal neraca energi multi-interaksi secara rapi dan terverifikasi.</p>
  <h4>Poin bahasan</h4><p>1) Skema &amp; batas; 2) Daftar asumsi; 3) Hukum I; 4) Hubungan sifat/data; 5) Hitung &amp; cek kewajaran tanda serta satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan baku analisis memastikan konsistensi konvensi tanda dan asumsi fisik sebelum angka dimasukkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ceklis lima langkah pada setiap penyelesaian sistem tertutup dan lakukan pengecekan ulang tanda fisik (misal kompresi adiabatik harus menaikkan temperatur).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila soal kompresi adiabatik menghasilkan T_2 &lt; T_1, segera curigai tanda kerja W telah tertukar. Latihan: jalankan kelima langkah pada tangki kaku 10 kg minyak (c = 2,0 kJ/kg·K) yang dipanaskan pemanas 500 W selama 10 menit tanpa rugi kalor.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metodologi pemecahan masalah rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin kerja untuk seluruh bab sistem terbuka (Bab 7–18).</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan angka ke rumus tanpa menggambar skema batas dan menuliskan asumsi.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 1.9; Moran dkk. (2018), Bab 1.7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kalor Jenis, Kapasitas Kalor, dan Energi Dalam Benda Padat–Cair</h2></summary>
<p><strong>Catatan:</strong> Untuk menghitung ΔU dan ΔH secara kuantitatif tanpa selalu membuka tabel lengkap, insinyur mesin menggunakan kalor jenis c_v dan c_p. Bab ini berfokus pada zat tak mampu mampat (padat dan cair) serta perbandingan singkat dengan gas.</p>

  <details>
  <summary><h3>A. Definisi kalor jenis c_v dan c_p secara termodinamika</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan c_v dan c_p sebagai sifat zat (turunan parsial energi dalam dan entalpi), bukan semata-mata rasio Q/ΔT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dan membedakan c_v = (∂u/∂T)_v dan c_p = (∂h/∂T)_p beserta satuannya.</p>
  <h4>Poin bahasan</h4><p>Satuan kJ/(kg·K) atau kJ/(kg·°C); mengapa ΔT dalam K sama dengan ΔT dalam °C; sifat c_p ≥ c_v pada semua zat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalor jenis volume konstan c_v = (∂u/∂T)_v dan tekanan konstan c_p = (∂h/∂T)_p adalah sifat intensif zat yang berlaku pada proses mana pun (bukan hanya isokorik/isobarik bagi gas ideal).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan memakai ΔT (bukan T mutlak) bila satuan kJ/(kg·°C) dan kJ/(kg·K) ditukar. 2) Gunakan c_v untuk perubahan u dan c_p untuk perubahan h.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan temperatur 1 kg air cair sebesar 10°C (atau 10 K) pada 1 atm memerlukan sekitar 41,8 kJ karena c_p ≈ 4,18 kJ/(kg·K). Latihan: jelaskan mengapa c_p selalu lebih besar atau sama dengan c_v pada zat yang memuai saat dipanaskan.</p>
  <h4>Batas Cakupan</h4><p>Penurunan relasi termodinamika c_p − c_v = −T(∂v/∂T)_p^2/(∂v/∂P)_T berada pada materi relasi Maxwell lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan perhitungan ΔU dan ΔH pada Bab 6B–6D.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi selisih temperatur ΔT = 25°C menjadi 298,15 K (salah besar! Seharusnya ΔT = 25 K!).</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 4.3; Moran dkk. (2018), Bab 3.11.</p>
  </details>

  <details>
  <summary><h3>B. Aproksimasi zat tak mampu mampat untuk padat dan cair</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan sifat benda padat dan cair dengan asumsi volume spesifik konstan (v ≈ tetap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Δu dan Δh benda padat maupun cairan menggunakan satu nilai kalor jenis c ≈ c_v ≈ c_p.</p>
  <h4>Poin bahasan</h4><p>Sifat du = c(T)dT dan dh = du + v dP; penyederhanaan Δu ≈ c_avg(T_2 − T_1) dan Δh ≈ Δu + v(P_2 − P_1); kapan suku vΔP dapat diabaikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk zat tak mampu mampat (incompressible), c_p = c_v = c, sehingga Δu = c_avg(T_2 − T_1) dan Δh = c_avg(T_2 − T_1) + v(P_2 − P_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari nilai c rata-rata pada T_avg = (T_1 + T_2)/2. 2) Hitung Δu = c(T_2 − T_1). 3) Jika tekanan naik drastis (misal pompa bertekanan MPa), tambahkan v(P_2 − P_1) pada Δh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: pemanasan balok baja karbon m = 50 kg (c = 0,45 kJ/kg·K) dari 25°C ke 120°C membutuhkan Q = m·c·ΔT = 50 × 0,45 × 95 = 2137,50 kJ. Latihan: hitung vΔP untuk air cair (v = 0,001 m^3/kg) yang tekanannya naik dari 100 kPa ke 5100 kPa (jawab: 5,0 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk zat mendekati titik kritis atau mengalami perubahan fase (mendidih/membeku).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar hitungan kerja pompa adiabatik (Bab 11) dan penukar kalor cair (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku v(P_2 − P_1) saat menghitung kerja pompa air umpan ketel bertekanan tinggi.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 4.5; Borgnakke &amp; Sonntag (2019), Bab 3.6.</p>
  </details>

  <details>
  <summary><h3>C. Ketergantungan kalor jenis terhadap temperatur dan nilai rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas akurasi asumsi c konstan ketika rentang ΔT lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai c pada temperatur rata-rata atau mengintegralkan polinomial c(T) sederhana.</p>
  <h4>Poin bahasan</h4><p>Kurva kenaikan c terhadap T; galat bila memakai c(25°C) untuk rentang 25–600°C; metode integrasi ∫_{T_1}^{T_2} c(T) dT.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan energi dalam eksak diperoleh dari Δu = ∫_{T_1}^{T_2} c_v(T) dT; asumsi c_avg ≈ c((T_1 + T_2)/2) akurat bila c(T) hampir linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek lebar rentang ΔT. 2) Bila ΔT kecil atau c(T) hampir datar, pakai c pada T_avg. 3) Bila tersedia polinomial c(T) = a + bT, integralkan secara analitik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk minyak termal dengan c(T) = 1,80 + 0,002T (kJ/kg·K, T dalam °C), dari 50°C ke 150°C diperoleh Δu = [1,80T + 0,001T^2]_{50}^{150} = 180 + (22,5 − 2,5) = 200 kJ/kg (persis sama dengan c(100°C) × 100 = 2,00 × 100!). Latihan: evaluasi galat jika memakai c(50°C) = 1,90 kJ/kg·K.</p>
  <h4>Batas Cakupan</h4><p>Tabel polinomial NASA lengkap untuk gas pembakaran dirujuk ke Buku 64 dan pustaka Combustion.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian perhitungan pada audit suhu tinggi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai c air atau udara suhu ruang pada proses bersuhu di atas 500°C.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 3.11; NIST Chemistry WebBook.</p>
  </details>

  <details>
  <summary><h3>D. Kesetimbangan termal dua benda dalam wadah terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Hukum I sistem tertutup gabungan untuk menentukan temperatur akhir campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung temperatur kesetimbangan T_f dua material padat/cair berbeda yang disatukan secara adiabatik.</p>
  <h4>Poin bahasan</h4><p>Sistem gabungan Q_tot = 0, W_tot = 0 ⇒ ΔU_1 + ΔU_2 = 0; penerapan pada proses pendinginan celup (quenching) logam di bengkel mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam sistem terisolasi adiabatik berisi benda A dan B: m_A c_A (T_f − T_A) + m_B c_B (T_f − T_B) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan batas sistem mencakup kedua benda sekaligus. 2) Pastikan tidak ada kalor keluar ke lingkungan dan tidak ada perubahan fase. 3) Selesaikan T_f = (m_A c_A T_A + m_B c_B T_B)/(m_A c_A + m_B c_B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 10 kg (c = 0,45 kJ/kg·K, T = 200°C) dicelupkan ke 20 kg air (c = 4,18 kJ/kg·K, T = 25°C) dalam bak terisolasi → T_f = (4,5×200 + 83,6×25)/(4,5 + 83,6) = 2990 / 88,1 = 33,94°C. Latihan: hitung T_f jika air diganti minyak (c = 2,0 kJ/kg·K).</p>
  <h4>Batas Cakupan</h4><p>Wajib diperiksa apakah T_f melampaui titik didih cairan (jika ya, kalor laten penguapan harus dimasukkan!).</p>
  <h4>Keterkaitan</h4><p>Menjadi bentuk tertutup paling dekat dengan ruang pencampur terbuka Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Mengira air selalu menyerap semua kalor tanpa memeriksa apakah sebagian air mulai mendidih pada suhu baja 800°C.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 4.5; Borgnakke &amp; Sonntag (2019), Bab 3.6.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan kaitan Δu, Δh, dan gas ideal (rujukan Buku 64)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan catatan batas cakupan singkat untuk hubungan Δu = c_v ΔT dan Δh = c_p ΔT pada gas ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rumus kalor jenis zat tak mampu mampat (padat/cair) dari gas ideal secara tepat.</p>
  <h4>Poin bahasan</h4><p>Hubungan c_p − c_v = R untuk gas ideal; rasio kalor jenis k = c_p/c_v; penegasan kapan tabel sifat udara/gas lebih akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gas ideal berlaku c_p = c_v + R dan Δh = c_p ΔT, Δu = c_v ΔT (berbeda dari zat tak mampu mampat yang punya c_p ≈ c_v).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi fase zat: padat/cair → c_p ≈ c_v; gas ideal → c_p − c_v = R. 2) Gunakan Buku 64 untuk detail lengkap proses gas ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk udara pada suhu ruang, R = 0,287 kJ/(kg·K), c_p = 1,005 kJ/(kg·K), maka c_v = 1,005 − 0,287 = 0,718 kJ/(kg·K) dan k = 1,40. Latihan: hitung c_v untuk helium jika c_p = 5,193 kJ/(kg·K) dan R = 2,077 kJ/(kg·K).</p>
  <h4>Batas Cakupan</h4><p>Seluruh analisis proses politropik dan gas ideal mendalam berada pada Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menghindari tumpang tindih dengan Buku 64 sekaligus melengkapi perangkat hitung Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan c_v = c_p untuk gas seperti udara atau uap panas lanjut.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 4.4; Moran dkk. (2018), Bab 3.12.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Entalpi dan Kerja Aliran pada Sistem Terbuka</h2></summary>
<p><strong>Catatan:</strong> Ketika fluida melintasi batas volume kontrol, diperlukan kerja aliran Pv untuk mendorong massa masuk atau keluar. Bab ini menurunkan konsep entalpi h = u + Pv dan memetakan seluruh bentuk energi yang dibawa aliran.</p>

  <details>
  <summary><h3>A. Konsep kerja aliran (flow work) W_flow = P·V</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa aliran massa membutuhkan energi dorong Pv selain energi dalam u.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja aliran spesifik w_flow = P·v (kJ/kg) dan laju kerja aliran Ẇ_flow = ṁ P v (kW).</p>
  <h4>Poin bahasan</h4><p>Model elemen fluida yang didorong masuk ke CV oleh fluida di hulu; penurunan gaya F = P·A kali panjang L → P·A·L = P·V; perbedaan fundamental dengan kerja batas W_b.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja aliran spesifik adalah w_flow = P·v (kJ/kg), dengan P tekanan absolut (kPa) dan v volume spesifik (m^3/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan tekanan P absolut dalam kPa. 2) Cari volume spesifik v (m^3/kg) dari sifat fluida. 3) Hitung w_flow = P·v (kJ/kg).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: air cair bertekanan P = 500 kPa dengan v = 0,00105 m^3/kg memiliki kerja aliran spesifik w_flow = 500 × 0,00105 = 0,525 kJ/kg. Latihan: bandingkan w_flow tersebut dengan uap air pada 500 kPa (v ≈ 0,375 m^3/kg, w_flow ≈ 187,5 kJ/kg!).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kerja poros W_sh; kerja aliran selalu melekat pada aliran massa.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan pembentuk definisi entalpi pada 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengira kerja aliran hanya ada di dalam turbin berputar, padahal ia hadir di setiap penampang pipa terbuka.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.2; Moran dkk. (2018), Bab 4.2.</p>
  </details>

  <details>
  <summary><h3>B. Definisi entalpi H = U + PV dan h = u + Pv</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan energi dalam dan kerja aliran menjadi satu sifat keadaan baru yang sangat praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung entalpi spesifik h = u + Pv secara akurat dari data tekanan, volume spesifik, dan energi dalam.</p>
  <h4>Poin bahasan</h4><p>H = U + PV (kJ) dan h = u + Pv (kJ/kg); mengapa H merupakan sifat keadaan (karena U, P, V semuanya sifat keadaan); peran h sebagai energi aliran statik.</p>
  <h4>Definisi &amp; notasi</h4><p>Entalpi spesifik didefinisikan sebagai h = u + Pv (kJ/kg), dengan u (kJ/kg), P (kPa), dan v (m^3/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan u dalam kJ/kg, P dalam kPa, v dalam m^3/kg. 2) Hitung suku Pv (otomatis dalam kJ/kg). 3) Jumlahkan ke u.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: pada air cair dengan u = 500,0 kJ/kg, P = 500 kPa, dan v = 0,00105 m^3/kg, diperoleh h = 500,0 + 0,525 = 500,525 kJ/kg. Latihan: hitung u dari h = 2900 kJ/kg, P = 1000 kPa, dan v = 0,25 m^3/kg (jawab: 2650 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi tabel entalpi jenuh/panas lanjut air dan refrigeran berada pada Buku 63.</p>
  <h4>Keterkaitan</h4><p>Menjadi besaran utama seluruh analisis sistem terbuka Bab 9–18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan gage P_gage saat menghitung h = u + Pv.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 3.5 &amp; 5.2; Borgnakke &amp; Sonntag (2019), Bab 3.5.</p>
  </details>

  <details>
  <summary><h3>C. Energi total fluida mengalir θ = h + ke + pe</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan seluruh energi yang dibawa setiap kilogram fluida saat melintasi permukaan kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dan mengevaluasi energi fluida mengalir spesifik θ = h + V^2/2000 + gz/1000.</p>
  <h4>Poin bahasan</h4><p>Perbandingan e = u + ke + pe (massa diam di dalam CV) terhadap θ = h + ke + pe (massa mengalir menembus CS); makna laju energi aliran ṁθ (kW).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi spesifik fluida yang mengalir melintasi batas adalah θ = u + Pv + V^2/2000 + gz/1000 = h + ke + pe (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil h dari tabel atau rumus sifat. 2) Tambahkan V^2/2000 dan gz/1000. 3) Kalikan dengan ṁ (kg/s) untuk memperoleh daya aliran ṁθ (kW).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uap masuk turbin dengan ṁ = 4 kg/s, h = 3100 kJ/kg, V = 60 m/s, z = 10 m memiliki ke = 1,80 kJ/kg, pe = 0,0981 kJ/kg, sehingga θ = 3101,90 kJ/kg dan ṁθ = 12.407,6 kW. Latihan: hitung persentase kontribusi ke + pe terhadap θ pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan Bernoulli hidrodinamis tanpa gesekan (ranah Mekanika Fluida).</p>
  <h4>Keterkaitan</h4><p>Langsung disubstitusikan ke Persamaan Energi Aliran Tunak (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memakai energi dalam u alih-alih entalpi h pada suku aliran massa masuk/keluar.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.2; Moran dkk. (2018), Bab 4.2.</p>
  </details>

  <details>
  <summary><h3>D. Energi total entalpi (stagnation enthalpy) h_0</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan entalpi stagnasi untuk aliran berkecepatan tinggi di nosel, difuser, dan turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung entalpi stagnasi h_0 = h + V^2/2000 dan menafsirkan artinya saat aliran diperlambat adiabatik hingga diam.</p>
  <h4>Poin bahasan</h4><p>Definisi h_0 = h + ke; konservasi h_0 sepanjang aliran adiabatik tanpa kerja poros (nosel/difuser); kaitannya dengan temperatur stagnasi T_0.</p>
  <h4>Definisi &amp; notasi</h4><p>Entalpi stagnasi didefinisikan sebagai h_0 = h + V^2/2000 (kJ/kg), yaitu entalpi yang dicapai fluida bila dihentikan secara adiabatik tanpa kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung V^2/2000 dalam kJ/kg. 2) Jumlahkan dengan entalpi statik h. 3) Pada nosel/difuser adiabatik, terapkan h_{0,1} = h_{0,2}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara dengan h = 300 kJ/kg yang mengalir pada V = 200 m/s memiliki h_0 = 300 + 200^2/2000 = 320 kJ/kg. Latihan: bila udara tersebut dipercepat sehingga h turun menjadi 275 kJ/kg, hitung kecepatan barunya (jawab: 300 m/s).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kompresibel lanjut (bilangan Mach, gelombang kejut) berada pada Mekanika Fluida / Dinamika Gas.</p>
  <h4>Keterkaitan</h4><p>Mempermudah analisis langsung nosel dan difuser pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira temperatur statik T dan temperatur stagnasi T_0 sama pada aliran gas berkecepatan tinggi.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4 &amp; 17.1; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan keadaan referensi entalpi pada tabel sifat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa nilai absolut h bisa berbeda antar tabel tetapi Δh selalu konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca tidak mencampur nilai h dari dua sumber tabel berkeadaan referensi berbeda.</p>
  <h4>Poin bahasan</h4><p>Keadaan referensi air (cair jenuh 0,01°C → u = 0) dan refrigeran (cair jenuh −40°C → h = 0); keamanan operasi selisih h_2 − h_1.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena hanya selisih entalpi Δh = h_2 − h_1 yang muncul pada neraca energi non-reaktif, konstanta acuan nol dapat dipilih bebas selama dipakai konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Selalu gunakan satu sumber tabel (misal IAPWS-IF97 atau satu buku ajar) untuk seluruh titik keadaan fluida yang sama. 2) Jika terpaksa mengganti tabel, hitung Δh masing-masing secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aliran non-reaktif, jika tabel A menggeser semua nilai h sebesar +100 kJ/kg dibandingkan tabel B, nilai h_2 − h_1 tetap identik. Namun mencampur h_1 dari tabel A dan h_2 dari tabel B menimbulkan galat tepat 100 kJ/kg! Latihan: identifikasi keadaan referensi uap air pada Buku 63.</p>
  <h4>Batas Cakupan</h4><p>Untuk reaksi pembakaran (Bab 17), entalpi pembentukan standar Δh_f° wajib diacu pada 25°C, 1 atm.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat halus ketika membaca properti untuk Bab 11–18.</p>
  <h4>Kesalahan umum</h4><p>Mengambil h_1 dari perangkat lunak daring dan h_2 dari lampiran buku yang beda titik nol.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 3.3; Borgnakke &amp; Sonntag (2019), Bab 3.5.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan kerja aliran PV terhadap kerja batas ∫ P dV</h3></summary>
  <p><strong>Catatan:</strong> Mengakhiri kebingungan antara dua besaran serupa berdimensi kJ/kg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dengan tepat kapan memakai ∫ P dV (tertutup), P·v (kerja aliran), dan −∫ v dP (kerja poros reversibel aliran tunak).</p>
  <h4>Poin bahasan</h4><p>Identitas diferensial d(Pv) = P dv + v dP; makna kerja poros ideal sistem terbuka w_rev = −∫ v dP; perbandingan visual pada diagram P–v.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem tertutup berlaku w_b = ∫ P dv; sedangkan pada aliran tunak reversibel (mengabaikan Δke, Δpe) berlaku w_rev = −∫ v dP (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Sistem tertutup → pakai ∫ P dv (area ke sumbu v). 2) Fluida menembus CS → kerja aliran P·v sudah tertampung dalam entalpi h. 3) Pompa/kompresor ideal aliran tunak → pakai −∫ v dP (area ke sumbu P).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cairan hampir tak mampu mampat (v ≈ 0,001 m^3/kg), ΔP = 1000 kPa memberi kerja pompa ideal w_p = vΔP = 1,0 kJ/kg, jauh lebih kecil daripada kompresi uap karena v uap ratusan kali lebih besar! Latihan: jelaskan secara fisik mengapa pompa air membutuhkan daya jauh lebih kecil daripada kompresor udara pada ΔP dan ṁ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh w_rev = −∫ v dP dari ketaksamaan Clausius berada pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan untuk memahami perhitungan kerja pompa pada Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus w = PΔv = 0 untuk menghitung kerja pompa air lalu salah menyimpulkan pompa tidak butuh daya.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 7.11; Moran dkk. (2018), Bab 6.13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Neraca Massa dan Kontinuitas pada Volume Kontrol</h2></summary>
<p><strong>Catatan:</strong> Sebelum menulis neraca energi sistem terbuka, laju aliran massa wajib seimbang. Bab ini menurunkan persamaan kontinuitas umum, bentuk aliran tunak, serta kasus fluida tak mampu mampat.</p>

  <details>
  <summary><h3>A. Laju aliran massa ṁ dan laju aliran volume V̇</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan rata-rata penampang, luas aliran, dan massa jenis fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ṁ = ρ A V = V̇ / v secara tepat dalam satuan kg/s dan m^3/s.</p>
  <h4>Poin bahasan</h4><p>Kecepatan rata-rata V_avg; hubungan ρ = 1/v; satuan kg/s, m^3/s, dan konversi L/s atau m^3/h.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju aliran massa didefinisikan sebagai ṁ = ρ A V = V̇/v (kg/s), dengan ρ (kg/m^3), A (m^2), V (m/s), dan V̇ = A·V (m^3/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Konversikan diameter pipa d ke meter dan hitung A = π d^2/4. 2) Ubah laju volume bila masih dalam L/min atau m^3/h ke m^3/s. 3) Kalikan dengan ρ (atau bagi v).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: air (ρ = 1000 kg/m^3) mengalir dengan V_1 = 2,0 m/s melalui pipa berdiameter d_1 = 0,10 m → A_1 = π(0,10)^2/4 = 0,007854 m^2 → ṁ = 1000 × 0,007854 × 2,0 = 15,708 kg/s. Latihan: hitung V̇ dalam L/min untuk aliran tersebut (jawab: 942,5 L/min).</p>
  <h4>Batas Cakupan</h4><p>Profil kecepatan non-seragam (laminar/turbulen) dirujuk ke Mekanika Fluida.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan dasar suku ṁ·h pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter d langsung sebagai jari-jari r pada rumus luas lingkaran.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.1; Moran dkk. (2018), Bab 4.1.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip kekekalan massa untuk volume kontrol umum</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan neraca massa transien ∑ ṁ_in − ∑ ṁ_out = dm_CV/dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan neraca massa untuk tangki berisi aliran masuk dan keluar sekaligus.</p>
  <h4>Poin bahasan</h4><p>Suku masuk, suku keluar, dan laju akumulasi massa dm_CV/dt; kondisi aliran tunak dm_CV/dt = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekekalan massa pada volume kontrol menyatakan: ∑ ṁ_in − ∑ ṁ_out = dm_CV/dt (kg/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung semua bukaan masuk dan keluar pada CS. 2) Jika massa di dalam CV bertambah/berkurang terhadap waktu, pertahankan dm_CV/dt. 3) Jika tunak, setel dm_CV/dt = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki penampungan dialiri ṁ_in = 8 kg/s dan dikosongkan melalui pompa ṁ_out = 5 kg/s → dm_CV/dt = +3 kg/s (tangki terisi). Latihan: hitung waktu hingga tangki berkapasitas tambahan 900 kg menjadi penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan reaksi nuklir (konversi massa-energi ΔE = Δmc^2).</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama neraca energi tak tunak pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan V̇_in = V̇_out pada fluida mampu mampat (gas/uap) padahal yang kekal adalah ṁ, bukan V̇!</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.1; Borgnakke &amp; Sonntag (2019), Bab 4.1.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan kontinuitas aliran tunak satu dan banyak saluran</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan neraca massa untuk perangkat aliran tunak satu masuk–satu keluar serta pencampur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan ρ_1 A_1 V_1 = ρ_2 A_2 V_2 pada nosel/turbin dan ∑ ṁ_in = ∑ ṁ_out pada percabangan pipa.</p>
  <h4>Poin bahasan</h4><p>Perangkat 1-in/1-out (ṁ_1 = ṁ_2 = ṁ); perangkat multi-saluran (ruang pencampur, turbin ekstraksi); kehati-hatian perubahan densitas gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada aliran tunak (steady state), ∑ ṁ_in = ∑ ṁ_out; khusus satu saluran masuk dan satu keluar berlaku ρ_1 A_1 V_1 = ρ_2 A_2 V_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi jumlah bukaan masuk dan keluar. 2) Gunakan ṁ_in = ṁ_out untuk mencari kecepatan atau luas penampang yang belum diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: air (ρ konstan) mengalir di pipa d_1 = 0,10 m (V_1 = 2,0 m/s) lalu menyempit ke d_2 = 0,05 m → V_2 = V_1(d_1/d_2)^2 = 2,0 × (2)^2 = 8,00 m/s! Latihan: pada pencampur, dua aliran masuk 3 kg/s dan 4,5 kg/s bergabung menjadi satu keluaran; tentukan ṁ_3.</p>
  <h4>Batas Cakupan</h4><p>Efek kehilangan tekanan akibat penyempitan pipa dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah pertama sebelum menerapkan SFEE pada seluruh perangkat Bab 10–13.</p>
  <h4>Kesalahan umum</h4><p>Memakai rasio diameter d_1/d_2 (bukan kuadratnya!) untuk menghitung perubahan kecepatan pada cairan.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.1; Moran dkk. (2018), Bab 4.1.</p>
  </details>

  <details>
  <summary><h3>D. Aliran tak mampu mampat versus mampu mampat</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas penyederhanaan V̇_1 = V̇_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan kekekalan volume V̇ berlaku dan kapan perubahan volume spesifik v wajib dihitung.</p>
  <h4>Poin bahasan</h4><p>Cairan (ρ ≈ konstan ⇒ V̇_in = V̇_out); gas dan uap (ρ berubah tajam terhadap P dan T ⇒ V̇_in ≠ V̇_out).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan V̇_1 = V̇_2 hanya sah bila densitas fluida tetap (ρ_1 = ρ_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek fase fluida. 2) Bila cair tanpa perubahan suhu ekstrem → boleh pakai V̇_1 = V̇_2. 3) Bila gas/uap → wajib pakai ṁ_1 = ṁ_2 atau A_1 V_1 / v_1 = A_2 V_2 / v_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kompresor udara dengan rasio tekanan 8, volume udara keluar menyusut drastis sehingga V̇_out jauh lebih kecil daripada V̇_in, meskipun ṁ_out = ṁ_in! Latihan: jelaskan mengapa pipa keluar turbin uap selalu jauh lebih besar diameternya daripada pipa masuk.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi bilangan Mach (Ma &lt; 0,3) sebagai syarat aliran gas mendekati tak mampu mampat hanya dicatat singkat.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah hitung ukuran penampang nosel (Bab 10) dan turbin (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan laju volume masuk dan keluar pada kompresor gas atau turbin uap.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.1; Borgnakke &amp; Sonntag (2019), Bab 4.1.</p>
  </details>

  <details>
  <summary><h3>E. Contoh terpadu neraca massa sistem multi-cabang</h3></summary>
  <p><strong>Catatan:</strong> Latihan menyusun persamaan kontinuitas pada penukar kalor dan turbin dengan aliran ekstraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju massa setiap cabang pada sistem uap sederhana dengan satu keran ekstraksi (bleed).</p>
  <h4>Poin bahasan</h4><p>Sistem multi-batas (CV global vs CV per komponen); pemisahan fluida panas dan dingin pada penukar kalor tanpa pencampuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada penukar kalor tidak langsung, neraca massa berlaku terpisah bagi fluida panas (ṁ_h,in = ṁ_h,out) dan fluida dingin (ṁ_c,in = ṁ_c,out).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar batas CV untuk masing-masing fluida jika tidak bercampur. 2) Tulis ṁ_in = ṁ_out per jalur fluida. 3) Verifikasi jumlah aliran cabang turbin sama dengan ṁ_masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin menerima ṁ_1 = 20 kg/s uap; 15% diekstraksi ke pemanas air umpan (ṁ_2 = 3 kg/s) dan sisanya keluar ke kondensor (ṁ_3 = 17 kg/s). Cek: 3 + 17 = 20 kg/s! Latihan: susun neraca massa untuk deaerator pencampur langsung 2 masuk, 1 keluar.</p>
  <h4>Batas Cakupan</h4><p>Model siklus regeneratif lengkap dengan banyak ekstraksi dibahas pada Pembangkit Daya Termal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan skema neraca massa yang langsung dipasangkan ke Bab 13 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan laju massa fluida panas dan dingin menjadi satu persamaan pada penukar kalor pipa ganda.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.1; Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Persamaan Energi Aliran Tunak (SFEE) untuk Perangkat Rekayasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan energi aliran tunak (Steady-Flow Energy Equation / SFEE) — alat kerja utama insinyur termofluida — dan menunjukkan pola penyederhanaannya untuk tiap kelas perangkat.</p>

  <details>
  <summary><h3>A. Penurunan Hukum I untuk volume kontrol umum</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kekekalan energi sistem tertutup dengan suku energi fluida mengalir θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan energi laju umum untuk volume kontrol yang dapat mengalami kondisi tunak maupun tak tunak.</p>
  <h4>Poin bahasan</h4><p>Bentuk lengkap Q̇ − Ẇ_cv + ∑ ṁ_in (h + V^2/2000 + gz/1000)_in − ∑ ṁ_out (h + V^2/2000 + gz/1000)_out = dE_cv/dt.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku Ẇ_cv mewakili daya poros, listrik, atau batas gerak volume kontrol — TIDAK termasuk kerja aliran Pv (karena sudah di dalam h).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan konvensi Q̇ masuk positif dan Ẇ_cv keluar positif. 2) Gunakan entalpi h di setiap saluran masuk/keluar. 3) Gunakan energi dalam u di dalam suku penyimpanan dE_cv/dt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tangki yang sedang diisi, sisi kiri memakai h_in sedangkan sisi kanan dE_cv/dt memakai u_cv! Latihan: identifikasi setiap suku pada persamaan energi umum yang bernilai nol bila tangki diisolasi sempurna dan tidak memiliki poros.</p>
  <h4>Batas Cakupan</h4><p>Penurunan Reynolds Transport Theorem secara vektor dibahas dalam Mekanika Fluida.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 5, Bab 7, dan Bab 8 menjadi persamaan puncak Hukum I.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kembali kerja aliran Pv secara terpisah padahal entalpi h sudah memuatnya.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.3; Moran dkk. (2018), Bab 4.2.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk baku SFEE pada kondisi aliran tunak</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dE_cv/dt = 0 dan dm_cv/dt = 0 sebagai ciri utama operasi tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bentuk laju (kW) dan bentuk spesifik (kJ/kg) dari SFEE untuk perangkat 1-masuk/1-keluar.</p>
  <h4>Poin bahasan</h4><p>Asumsi aliran tunak (sifat lokal konstan terhadap waktu); bentuk laju multi-saluran; bentuk spesifik q − w = (h_2 − h_1) + (V_2^2 − V_1^2)/2000 + g(z_2 − z_1)/1000.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada operasi tunak 1-in/1-out: Q̇ − Ẇ = ṁ[(h_2 − h_1) + (V_2^2 − V_1^2)/2000 + g(z_2 − z_1)/1000] (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi kondisi operasi tunak. 2) Terapkan kontinuitas ṁ_in = ṁ_out = ṁ. 3) Bagi ṁ bila soal meminta kerja atau kalor spesifik (kJ/kg).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah perangkat menerima 100 kW kalor, menghasilkan 250 kW daya, dengan Δke = Δpe = 0 dan ṁ = 5 kg/s, maka h_2 − h_1 = (100 − 250)/5 = −30 kJ/kg. Latihan: tuliskan bentuk SFEE multi-saluran untuk 2 aliran masuk dan 1 aliran keluar.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk fase start-up atau shut-down pembangkit (harus memakai Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan induk bagi Bab 10, 11, 12, 13, 14, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira 'aliran tunak' berarti sifat fluida sama di setiap titik (sifat boleh beda antar posisi 1 dan 2, hanya konstan terhadap waktu!).</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.3; Borgnakke &amp; Sonntag (2019), Bab 4.2.</p>
  </details>

  <details>
  <summary><h3>C. Kondisi batas dan asumsi penyederhanaan standar</h3></summary>
  <p><strong>Catatan:</strong> Membangun disiplin menuliskan alasan setiap suku SFEE yang dicoret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan SFEE secara sah untuk perangkat adiabatik, perangkat tanpa poros, dan perangkat berkecepatan rendah.</p>
  <h4>Poin bahasan</h4><p>Empat pencoretan utama: Q̇ ≈ 0 (adiabatik/waktu tinggal singkat); Ẇ ≈ 0 (tidak ada poros/listrik); Δke ≈ 0; Δpe ≈ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pencoretan suku dalam SFEE harus didukung karakteristik fisik perangkat atau perbandingan orde magnitudo (Bab 2E).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek keberadaan poros/kabel listrik → bila tidak ada, Ẇ = 0. 2) Cek insulasi/rasio luas terhadap volume → bila adiabatik, Q̇ = 0. 3) Cek Δke dan Δpe terhadap Δh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada katup cekik (throttling), tidak ada poros (Ẇ = 0), panjang sangat pendek (Q̇ ≈ 0), dan Δke ≈ Δpe ≈ 0 → tersisa h_2 = h_1! Latihan: sebutkan suku mana saja yang dicoret pada sebuah kondensor uap.</p>
  <h4>Batas Cakupan</h4><p>Pencoretan tidak sah jika laju rugi kalor atau kecepatan keluar merupakan objek yang sedang dihitung.</p>
  <h4>Keterkaitan</h4><p>Mempercepat perumusan model Bab 10–13.</p>
  <h4>Kesalahan umum</h4><p>Mencoret Q̇ = 0 pada kompresor berpendingin sirip air/udara yang jelas membuang kalor signifikan.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.2; Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4.</p>
  </details>

  <details>
  <summary><h3>D. Matriks penyederhanaan SFEE untuk enam perangkat utama</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel referensi cepat dari nosel hingga penukar kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan bentuk SFEE tereduksi untuk nosel, difuser, turbin, kompresor, katup cekik, dan penukar kalor.</p>
  <h4>Poin bahasan</h4><p>Nosel/difuser: Δh + Δke = 0; Turbin/kompresor: −w = Δh (adiabatik); Katup cekik: h_2 = h_1; Ruang pencampur/HX: ∑ ṁ_in h_in = ∑ ṁ_out h_out.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua perangkat rekayasa klasik hanyalah kasus khusus dari satu persamaan induk SFEE.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi fungsi utama perangkat. 2) Pilih baris matriks yang sesuai. 3) Periksa apakah kondisi aktual melanggar asumsi default (misal turbin bocor kalor besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin adiabatik berkecepatan rendah menghasilkan w_t = h_1 − h_2 &gt; 0; kompresor adiabatik membutuhkan w_c,in = h_2 − h_1 &gt; 0. Latihan: tuliskan persamaan tereduksi untuk pemanas listrik udara aliran tunak tanpa rugi kalor.</p>
  <h4>Batas Cakupan</h4><p>Pompa cairan juga memerlukan koreksi vΔP bila tabel air tekan tidak tersedia (Bab 11D).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan langsung untuk seluruh Bab 10–13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan h_2 = h_1 pada turbin karena lupa mencantumkan suku kerja poros Ẇ_t.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan energi aliran multifasa (uap basah)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas penggunaan kualitas uap x saat menghitung h di aliran keluar turbin atau katup cekik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung entalpi campuran cair-uap h = h_f + x·h_fg pada neraca energi tanpa menduplikasi teori tabel uap Buku 63.</p>
  <h4>Poin bahasan</h4><p>Definisi kualitas x = m_uap / m_tot (0 ≤ x ≤ 1); entalpi campuran h = h_f + x(h_g − h_f); pemeriksaan batas fase.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada daerah campuran jenuh (uap basah), entalpi spesifik adalah h = h_f + x·h_fg dengan h_fg = h_g − h_f.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah entalpi hasil SFEE berada di antara h_f dan h_g pada tekanan P_2. 2) Bila ya, hitung x = (h − h_f)/h_fg. 3) Laporkan kualitas uap keluar perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada keluaran turbin P_2 = 10 kPa (h_f = 191,8 kJ/kg, h_fg = 2392,1 kJ/kg), bila SFEE memberi h_2 = 2300 kJ/kg, maka kualitas uap keluar x_2 = (2300 − 191,8)/2392,1 = 0,881 (88,1% uap). Latihan: jelaskan risiko erosi sudu turbin bila x_2 terlalu rendah (&lt; 0,85).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi diagram P–v, T–v, dan tabel uap lengkap berada pada Buku 63.</p>
  <h4>Keterkaitan</h4><p>Sangat krusial untuk analisis turbin (Bab 11), katup cekik (Bab 12), dan pembangkit uap (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengira air berada di fase panas lanjut tanpa mengecek nilai h_g pada tekanan keluaran.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 3.5; Moran dkk. (2018), Bab 3.5.</p>
  </details>

  <details>
  <summary><h3>F. Audit tanda dan kewajaran fisik pada hasil SFEE</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan langkah verifikasi cepat sesudah menghitung Ẇ atau Q̇ dari SFEE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan tanda atau salah baca tabel dengan memeriksa arah perubahan T, P, dan V.</p>
  <h4>Poin bahasan</h4><p>Uji tanda: turbin Ẇ &gt; 0 &amp; h_2 &lt; h_1; kompresor/pompa Ẇ_in &gt; 0 &amp; h_2 &gt; h_1; nosel V_2 &gt; V_1 &amp; h_2 &lt; h_1; difuser V_2 &lt; V_1 &amp; P_2 &gt; P_1.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap hasil SFEE wajib lolos uji tanda arah fisik dan homogenitas satuan (kW atau kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan tanda hasil perhitungan dengan fungsi perangkat. 2) Periksa orde magnitudo (misal daya turbin uap skala MW vs pompa umpan skala kW). 3) Hitung ulang bila tanda berlawanan tanpa alasan fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila perhitungan pompa menghasilkan daya keluar positif atau entalpi keluar lebih kecil dari entalpi masuk, segera periksa kembali arah pengurangan h_2 − h_1. Latihan: evaluasi apakah hasil nosel Δh = +120 kJ/kg dan V_2 &gt; V_1 masuk akal secara fisik.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan entropi/ireversibilitas untuk menilai apakah perangkat nyata mungkin terjadi dibahas di Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar kendali mutu perhitungan sebelum masuk ke bab perangkat spesifik (Bab 10–14).</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil angka negatif atau positif mentah dari kalkulator tanpa menafsirkan arah fisiknya.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.3; Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Analisis Energi Nosel dan Difuser</h2></summary>
<p><strong>Catatan:</strong> Nosel mempercepat aliran fluida dengan mengorbankan entalpi, sedangkan difuser memperlambat aliran untuk menaikkan tekanan dan entalpi. Bab ini menerapkan SFEE tanpa poros pada perangkat konversi entalpi–kinetik.</p>

  <details>
  <summary><h3>A. Fungsi fisik dan bentuk SFEE untuk nosel dan difuser</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan sifat umum tanpa kerja poros dan perubahan elevasi yang sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan h_1 + V_1^2/2000 = h_2 + V_2^2/2000 untuk nosel maupun difuser adiabatik.</p>
  <h4>Poin bahasan</h4><p>Ẇ = 0, Δpe ≈ 0, Q̇ ≈ 0 (waktu tinggal fluida milidetik); perbandingan bentuk penampang konvergen/divergen pada aliran subsonik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada nosel dan difuser adiabatik tunak berlaku kekekalan entalpi stagnasi: h_1 + V_1^2/2000 = h_2 + V_2^2/2000 (kJ/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan tidak ada kerja poros dan rugi kalor signifikan. 2) Susun persamaan h_1 − h_2 = (V_2^2 − V_1^2)/2000. 3) Bila V_1 ≪ V_2, gunakan aproksimasi V_2 ≈ √[2000(h_1 − h_2)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam difuser udara masuk pesawat jet, V_1 besar diubah menjadi V_2 kecil sehingga h_2 &gt; h_1 dan tekanan meningkat sebelum masuk kompresor. Latihan: tuliskan kembali SFEE bila terdapat rugi kalor Q̇_out yang diketahui nilainya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aliran supersonik konvergen-divergen maupun gelombang kejut (ranah Dinamika Gas).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung konsep entalpi stagnasi Bab 7D dan matriks Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Mengira nosel menghasilkan kerja poros karena kecepatan fluida meningkat tajam.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan kecepatan keluar nosel dari penurunan entalpi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan jet keluar dan mengecek apakah V_1 boleh diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan V_2 secara eksak maupun dengan pendekatan V_1 ≈ 0 lalu menghitung galat relatifnya.</p>
  <h4>Poin bahasan</h4><p>Rumus eksak V_2 = √[V_1^2 + 2000(h_1 − h_2)]; konversi m/s; evaluasi galat pengabaian V_1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan Δh = h_1 − h_2 dalam kJ/kg dan V dalam m/s, V_2 = √(V_1^2 + 2000 Δh).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ubah Δh dari kJ/kg ke J/kg dengan mengali 1000. 2) Kalikan 2 dan tambahkan V_1^2. 3) Tarik akar kuadrat untuk memperoleh m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: uap memasuki nosel adiabatik dengan V_1 = 40 m/s dan mengalami penurunan entalpi h_1 − h_2 = 200 kJ/kg → V_2 = √(40^2 + 2×200×1000) = √401.600 = 633,72 m/s. Jika V_1 diabaikan, didapat 632,46 m/s (galat hanya 0,20%!). Latihan: hitung V_2 bila V_1 = 100 m/s dan h_1 − h_2 = 150 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Untuk aliran gas ideal dengan c_p konstan, h_1 − h_2 diganti c_p(T_1 − T_2) (rujukan Buku 64).</p>
  <h4>Keterkaitan</h4><p>Menjadi hitungan dasar dalam perancangan nosel turbin impuls.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor 1000 pada Δh sehingga menghasilkan kecepatan yang jauh terlalu kecil.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Borgnakke &amp; Sonntag (2019), Bab 4.4.</p>
  </details>

  <details>
  <summary><h3>C. Kenaikan temperatur dan entalpi pada difuser subsonik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemulihan tekanan dan kenaikan entalpi saat aliran cepat diperlambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung h_2 (dan T_2 pada fluida dengan c_p diketahui) pada keluaran difuser adiabatik.</p>
  <h4>Poin bahasan</h4><p>Perlambatan V_2 &lt; V_1 ⇒ h_2 &gt; h_1; peran luas penampang keluar A_2 yang membesar; kasus V_2 ≈ 0 (difuser ideal ke stagnasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada difuser adiabatik, h_2 = h_1 + (V_1^2 − V_2^2)/2000 &gt; h_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan laju kalor keluar Q̇_out (jika ada) dimasukkan ke SFEE. 2) Hitung (V_1^2 − V_2^2)/2000. 3) Tambahkan ke h_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara memasuki difuser pada V_1 = 220 m/s, h_1 = 300 kJ/kg dan keluar pada V_2 = 40 m/s → h_2 = 300 + (48.400 − 1600)/2000 = 323,4 kJ/kg. Latihan: bila c_p = 1,005 kJ/(kg·K), hitung kenaikan temperatur udara (jawab: 23,3 K).</p>
  <h4>Batas Cakupan</h4><p>Efisiensi pemulihan tekanan difuser aktual melibatkan gesekan dan analisis entropi (Buku 62).</p>
  <h4>Keterkaitan</h4><p>Mengimbangi pembahasan nosel (10B) dengan arah konversi energi sebaliknya.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan V_1 − V_2 yang dikuadratkan, (V_1 − V_2)^2, alih-alih selisih kuadrat V_1^2 − V_2^2!</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.3; Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4.</p>
  </details>

  <details>
  <summary><h3>D. Kombinasi SFEE dan kontinuitas untuk ukuran penampang A_2</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan neraca energi dengan persamaan massa guna mencari diameter keluar nosel/difuser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan luas penampang keluar A_2 dan rasio A_2/A_1 dari laju massa ṁ, volume spesifik v_2, dan kecepatan V_2.</p>
  <h4>Poin bahasan</h4><p>Penggunaan ṁ = A_1 V_1 / v_1 = A_2 V_2 / v_2; peranan perubahan v_2 yang besar pada gas dan uap.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas penampang keluar diberikan oleh A_2 = ṁ v_2 / V_2 (m^2), dengan ṁ (kg/s), v_2 (m^3/kg), dan V_2 (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari V_2 dari SFEE. 2) Ambil v_2 dari keadaan keluar (P_2, h_2). 3) Hitung A_2 = ṁ v_2 / V_2 dan diameter d_2 = √(4 A_2 / π).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ṁ = 2 kg/s uap keluar nosel pada V_2 = 500 m/s dan v_2 = 0,50 m^3/kg, maka A_2 = 2 × 0,50 / 500 = 0,0020 m^2 (20 cm^2), sehingga d_2 ≈ 5,05 cm. Latihan: hitung A_1 bila V_1 = 50 m/s dan v_1 = 0,15 m^3/kg.</p>
  <h4>Batas Cakupan</h4><p>Bukan perancangan kontur profil dinding nosel (Bell/De Laval) yang memerlukan teori fluida kompresibel.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 8C langsung ke hasil Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap A_2 selalu lebih kecil dari A_1 untuk semua nosel uap (pada supersonik luas justru melebar!).</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>E. Efek rugi kalor kecil terhadap unjuk kerja nosel–difuser</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak pelepasan kalor ke lingkungan terhadap kecepatan keluar nosel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi V_2 ketika laju rugi kalor Q̇_out tidak nol.</p>
  <h4>Poin bahasan</h4><p>SFEE penuh: −Q̇_out = ṁ[(h_2 − h_1) + (V_2^2 − V_1^2)/2000]; membandingkan V_2 aktual dengan V_2 adiabatik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelepasan kalor Q̇_out &gt; 0 mengurangi energi kinetik keluar bila h_2 tetap sama: V_2^2 = V_1^2 + 2000[(h_1 − h_2) − q_out].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kalor spesifik keluar q_out = Q̇_out / ṁ. 2) Kurangkan q_out dari (h_1 − h_2). 3) Ambil akar untuk V_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada nosel Bab 10B (h_1 − h_2 = 200 kJ/kg, V_1 = 40 m/s), jika terjadi rugi kalor q_out = 10 kJ/kg, maka V_2 = √(1600 + 2000×190) = 617,74 m/s (turun 15,98 m/s!). Latihan: hitung persentase penurunan energi kinetik keluar pada kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada neraca energi; tidak menghitung koefisien konveksi dinding nosel.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan perangkat tanpa poros sebelum beralih ke mesin berputar Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan q_out ke sisi (h_1 − h_2) alih-alih mengurangkannya.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.3; Borgnakke &amp; Sonntag (2019), Bab 4.4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Analisis Energi Turbin, Kompresor, dan Pompa</h2></summary>
<p><strong>Catatan:</strong> Mesin-mesin berputar adalah jantung pembangkit daya dan sistem fluida industri. Bab ini menganalisis neraca energi turbin (menghasilkan daya), kompresor (memampatkan gas), dan pompa (menaikkan tekanan cairan).</p>

  <details>
  <summary><h3>A. Turbin adiabatik dan turbin dengan rugi kalor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya poros keluar turbin uap maupun gas dari penurunan entalpi aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Ẇ_t = ṁ(h_1 − h_2) − Q̇_out untuk menentukan daya turbin dan rugi kalor dinding.</p>
  <h4>Poin bahasan</h4><p>Peran turbin sebagai penghasil daya; alasan Δke dan Δpe sering kecil dibanding Δh; kasus turbin non-adiabatik bersuhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk turbin aliran tunak: Ẇ_t = ṁ[(h_1 − h_2) + (V_1^2 − V_2^2)/2000 + g(z_1 − z_2)/1000] − Q̇_out (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah turbin adiabatik (Q̇_out = 0). 2) Hitung Δh = h_1 − h_2 (kJ/kg). 3) Kalikan dengan ṁ (kg/s) dan kurangi Q̇_out bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: turbin uap adiabatik mengalirkan ṁ = 5,0 kg/s uap dari h_1 = 3200 kJ/kg ke h_2 = 2400 kJ/kg → Ẇ_t = 5,0 × (3200 − 2400) = 4000,0 kW (4,0 MW). Jika Q̇_out = 100 kW, daya poros turun menjadi 3900 kW. Latihan: cari h_2 bila daya poros terukur 3500 kW dan turbin adiabatik.</p>
  <h4>Batas Cakupan</h4><p>Efisiensi isentropik turbin (η_T) yang melibatkan entropi dibahas penuh pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Merupakan komponen utama pembangkit daya yang akan diintegrasikan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan h_2 − h_1 (hasil negatif) lalu menafsirkannya sebagai daya yang masuk ke turbin.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>B. Kompresor gas: kebutuhan daya poros dan pendinginan selubung</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perangkat yang mengonsumsi daya mekanis/listrik untuk menaikkan tekanan gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya masuk kompresor Ẇ_c,in = ṁ(h_2 − h_1) + Q̇_out.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kompresor adiabatik versus kompresor berpendingin (jaket air/sirip udara); mengapa pendinginan menurunkan kebutuhan daya tekan; perubahan laju volume gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kompresor aliran tunak (Δke ≈ Δpe ≈ 0): Ẇ_c,in = ṁ(h_2 − h_1) + Q̇_out (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan arah daya (masuk ke sistem). 2) Hitung kenaikan entalpi h_2 − h_1. 3) Tambahkan laju pelepasan kalor Q̇_out ke lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor udara memampatkan ṁ = 0,8 kg/s udara dengan Δh = 180 kJ/kg sambil membuang Q̇_out = 16 kW kalor → Ẇ_c,in = 0,8 × 180 + 16 = 160 kW. Latihan: hitung kebutuhan daya jika kompresor diinsulasi sempurna (Q̇_out = 0) dengan asumsi Δh sama.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan rasio tekanan isentropik dan kerja kompresi bertingkat intercooler dibahas di Buku 62 dan rumpun Turbin–Kompresor.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan turbin (11A) dalam siklus daya dan refrigerasi.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi Q̇_out dari ṁ(h_2 − h_1) padahal kalor keluar berarti kompresor harus menyerap daya ekstra untuk mengimbanginya.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Borgnakke &amp; Sonntag (2019), Bab 4.4.</p>
  </details>

  <details>
  <summary><h3>C. Turbin dengan ekstraksi uap dan multi-saluran</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan neraca energi pada turbin yang menyadap sebagian uap untuk pemanas air umpan atau proses pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya total turbin multi-keluaran dari persamaan Ẇ_t = ṁ_1 h_1 − ṁ_2 h_2 − ṁ_3 h_3.</p>
  <h4>Poin bahasan</h4><p>Kontinuitas ṁ_1 = ṁ_2 + ṁ_3; entalpi ekstraksi h_2 dan keluaran utama h_3; pengurangan daya akibat ekstraksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada turbin adiabatik satu masuk dan dua keluar (ekstraksi): Ẇ_t = ṁ_1 h_1 − ṁ_2 h_2 − ṁ_3 h_3 (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan ṁ_1 = ṁ_2 + ṁ_3. 2) Substitusi entalpi masing-masing titik (h_1, h_2, h_3). 3) Evaluasi daya bersih poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ṁ_1 = 10 kg/s (h_1 = 3200 kJ/kg); ekstraksi ṁ_2 = 2 kg/s (h_2 = 2700 kJ/kg); sisa ṁ_3 = 8 kg/s (h_3 = 2300 kJ/kg) → Ẇ_t = 32.000 − 5400 − 18.400 = 8200 kW. Latihan: bandingkan dengan daya turbin tanpa ekstraksi (jawab: 9000 kW, turun 800 kW).</p>
  <h4>Batas Cakupan</h4><p>Optimasi fraksi ekstraksi siklus regeneratif Rankine dibahas pada Pembangkit Daya Termal.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan neraca massa bercabang Bab 8E dengan SFEE Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ṁ_1 dengan (h_1 − h_3) sehingga lupa memperhitungkan massa yang keluar lebih awal di saluran 2.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.3; Çengel, Boles, &amp; Kanoğlu (2019), Bab 10.6.</p>
  </details>

  <details>
  <summary><h3>D. Pompa cairan tak mampu mampat (w_p = vΔP)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus kerja pompa air umpan yang sangat praktis saat tabel air tekan jarang berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja spesifik ideal pompa w_p = v(P_2 − P_1) dan daya masuk pompa aktual berdasarkan efisiensi mekanis.</p>
  <h4>Poin bahasan</h4><p>Sifat v ≈ v_f(T_1) konstan; rumus Ẇ_p,in = ṁ v(P_2 − P_1) / η_p; kenaikan temperatur kecil cairan akibat gesekan pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk cairan tak mampu mampat dalam aliran tunak adiabatik (Δke = Δpe = 0): w_p,ideal = v(P_2 − P_1) (kJ/kg) dan Ẇ_p,aktual = ṁ v(P_2 − P_1)/η_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil v ≈ v_f pada suhu masuk T_1. 2) Ubah P_1 dan P_2 ke kPa absolut. 3) Hitung w_p = v(P_2 − P_1) dan bagi dengan efisiensi pompa η_p untuk daya poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: pompa air umpan menaikkan tekanan air (v = 0,00101 m^3/kg) dari P_1 = 10 kPa ke P_2 = 8000 kPa (8 MPa) → kerja ideal w_p = 0,00101 × 7990 = 8,07 kJ/kg! Untuk ṁ = 10 kg/s, daya ideal = 80,7 kW; bila η_p = 80%, daya poros masuk = 100,9 kW. Latihan: hitung kerja pompa bila tekanan naik hanya dari 100 kPa ke 500 kPa.</p>
  <h4>Batas Cakupan</h4><p>Masalah kavitasi dan NPSH (Net Positive Suction Head) berada pada rumpun Turbin, Pompa, dan Kompresor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil Bab 7F ke siklus pembangkit uap Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi MPa ke kPa saat menghitung v(P_2 − P_1) sehingga daya pompa meleset 1000 kali.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 7.11 &amp; 10.2; Moran dkk. (2018), Bab 6.13.</p>
  </details>

  <details>
  <summary><h3>E. Rugi gesekan bantalan dan kenaikan temperatur pompa aktual</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ke mana perginya selisih daya (1 − η_p)·Ẇ_p,in pada pompa cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan temperatur fluida akibat inefisiensi hidraulik pompa pada aliran adiabatik.</p>
  <h4>Poin bahasan</h4><p>Energi hilang berubah menjadi energi dalam cairan: Δu = cΔT; perhitungan kenaikan T_out − T_in yang kecil namun terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih daya aktual terhadap ideal pada pompa adiabatik muncul sebagai kenaikan entalpi: w_p,aktual = vΔP + cΔT.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung w_p,aktual = w_p,ideal / η_p. 2) Cari rugi spesifik w_loss = w_p,aktual − w_p,ideal. 3) Taksir kenaikan temperatur ΔT = w_loss / c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa Bab 11D (w_ideal = 8,07 kJ/kg, η_p = 0,80), w_aktual = 10,09 kJ/kg sehingga w_loss = 2,02 kJ/kg. Untuk air (c = 4,18 kJ/kg·K), suhu air naik sekitar ΔT = 2,02 / 4,18 = 0,48°C akibat gesekan internal! Latihan: berapa kenaikan suhu bila katup keluaran pompa tertutup penuh (aliran buntu)?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada hukum kekekalan energi; analisis hidrolika impeler dibahas di mata kuliah Pompa.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan tiga mesin berputar sebelum masuk perangkat ekspansi tanpa poros (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengira inefisiensi pompa 'melenyapkan energi' alih-alih mengubahnya menjadi energi dalam/kalor.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Katup Cekik (Throttling) dan Proses Isentalpik</h2></summary>
<p><strong>Catatan:</strong> Katup cekik, pipa kapiler, dan sumbat berpori menurunkan tekanan fluida secara drastis tanpa menghasilkan kerja poros. Bab ini membahas sifat isentalpik h_2 = h_1 serta implikasinya bagi refrigerasi dan pengukuran kualitas uap.</p>

  <details>
  <summary><h3>A. Mekanisme pencekikan dan penurunan SFEE ke h_2 = h_1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa semua suku energi lain lenyap pada katup cekik berdimensi pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan proses isentalpik h_2 = h_1 dan menyebutkan empat asumsi penyertanya.</p>
  <h4>Poin bahasan</h4><p>Tidak ada poros (Ẇ = 0); jarak sangat pendek (Q̇ ≈ 0); Δpe ≈ 0; Δke ≈ 0 (atau kecepatan kecil sebelum dan sesudah penyempitan).</p>
  <h4>Definisi &amp; notasi</h4><p>Proses pencekikan (throttling) adalah proses aliran tunak ireversibel dengan entalpi tetap: h_2 = h_1 (isentalpik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi perangkat katup ekspansi, pipa kapiler, atau sumbat berpori. 2) Verifikasi tidak ada poros dan insulasi memadai. 3) Tetapkan h_2 = h_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: refrigeran R-134a melewati katup ekspansi dari 800 kPa (h_1 = 95,5 kJ/kg) ke 200 kPa → pada keluaran katup tetap berlaku h_2 = 95,5 kJ/kg (sekarang berupa campuran dingin cair-uap!). Latihan: sebutkan mengapa proses pencekikan tidak pernah dapat dibalik secara spontan (tautan ke Buku 62).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan peningkatan entropi akibat pencekikan berada pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung matriks SFEE Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan turun secara isentropik atau temperatur selalu konstan selama pencekikan.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>B. Efek Joule–Thomson dan perubahan temperatur fluida</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa gas dapat menjadi lebih dingin, lebih panas, atau tetap suhunya saat dicekik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti koefisien Joule–Thomson μ_JT = (∂T/∂P)_h dan temperatur inversi.</p>
  <h4>Poin bahasan</h4><p>Tanda μ_JT &gt; 0 (efek pendinginan saat P turun), μ_JT = 0 (gas ideal: T konstan), dan μ_JT &lt; 0 (pemanasan, misal hidrogen pada suhu ruang).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Joule–Thomson didefinisikan sebagai μ_JT = (∂T/∂P)_h; karena proses pencekikan menurunkan tekanan (ΔP &lt; 0), maka ΔT ≈ μ_JT ΔP.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah fluida adalah gas ideal → langsung simpulkan T_2 = T_1 (karena h = h(T)). 2) Untuk fluida nyata, cek tanda μ_JT pada tabel/diagram T–P. 3) Tentukan apakah terjadi pendinginan atau pemanasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uap air dan udara pada suhu ruang memiliki μ_JT &gt; 0 sehingga temperaturnya turun saat melewati katup; sedangkan hidrogen dan helium pada suhu ruang memiliki μ_JT &lt; 0 sehingga justru sedikit memanas saat dicekik! Latihan: jelaskan mengapa udara ideal memiliki μ_JT = 0.</p>
  <h4>Batas Cakupan</h4><p>Penurunan matematis μ_JT menggunakan sifat gas nyata berada pada relasi termodinamika lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat h_2 = h_1 ke fenomena termal nyata yang sering terlihat di katup gas bertekanan.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua gas pasti membeku/mendingin ketika dilewatkan melalui katup pengurang tekanan.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4 &amp; 12.6; Borgnakke &amp; Sonntag (2019), Bab 4.4.</p>
  </details>

  <details>
  <summary><h3>C. Pencekikan uap basah dan kalorimeter pencekik (throttling calorimeter)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan aplikasi industri klasik: mengukur kualitas uap x_1 pada saluran pipa ketel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kualitas uap x_1 di hulu katup dari pengukuran tekanan dan temperatur uap panas lanjut di hilir.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja kalorimeter pencekik; syarat uap keluaran wajib berada di daerah panas lanjut (superheated); rumus x_1 = (h_2 − h_f1)/h_fg1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan h_1 = h_2 = h(P_2, T_2) pada kondisi panas lanjut, kualitas uap basah hulu adalah x_1 = (h_2 − h_f1)/h_fg1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca P_1 di hulu (tekanan pipa utama). 2) Baca P_2 dan T_2 di hilir (pastikan T_2 &gt; T_sat(P_2)). 3) Ambil h_2 dari tabel superheated. 4) Hitung x_1 = (h_2 − h_f1)/h_fg1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uap bertekanan P_1 = 1000 kPa (h_f = 762,5 kJ/kg, h_fg = 2014,6 kJ/kg) dicekik ke 100 kPa dan terukur T_2 = 120°C (superheated, h_2 = 2716,6 kJ/kg) → x_1 = (2716,6 − 762,5)/2014,6 = 0,970 (97,0% uap kering!). Latihan: jelaskan mengapa alat ini gagal bila uap hulu terlalu basah (misal x_1 = 0,70).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalorimeter pemisah mekanis.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan rumus kualitas Bab 9E dengan sifat isentalpik Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan T_2 saat kondisi hilir masih jenuh (dua fase) sehingga pasangan (P_2, T_2) tidak unik menentukan h_2.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.3; Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4.</p>
  </details>

  <details>
  <summary><h3>D. Pencekikan cairan jenuh pada siklus refrigerasi (flash gas)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis terbentuknya uap kilat (flash gas) ketika cairan bertekanan tinggi melewati katup ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi massa uap x_2 dan temperatur keluar setelah cairan jenuh dicekik ke tekanan evaporator.</p>
  <h4>Poin bahasan</h4><p>Proses flash evaporation; turunnya temperatur secara tajam menuju T_sat(P_2); hilangnya sebagian kapasitas pendinginan akibat uap kilat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada cairan jenuh hulu (h_1 = h_f(P_1)), fraksi uap kilat di hilir adalah x_2 = (h_f1 − h_f2)/h_fg2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil h_1 = h_f(P_1). 2) Di tekanan rendah P_2, ambil h_f2 dan h_fg2. 3) Hitung x_2 = (h_f1 − h_f2)/h_fg2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cairan air jenuh bertekanan tinggi (h_f1 = 762 kJ/kg) dicekik ke 100 kPa (h_f2 = 417 kJ/kg, h_fg2 = 2258 kJ/kg) → x_2 = (762 − 417)/2258 = 0,153 (15,3% langsung menguap menjadi uap kilat!). Latihan: tentukan fraksi cair yang tersisa (jawab: 84,7%).</p>
  <h4>Batas Cakupan</h4><p>Perancangan siklus refrigerasi kompresi uap penuh dibahas pada rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi perangkat ekspansi untuk sistem pendingin.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan turun pada cairan jenuh tidak mengubah suhu sama sekali (padahal suhu langsung jatuh ke T_sat(P_2)!).</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4 &amp; 11.3; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan katup cekik versus turbin ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kehilangan peluang kerja pada katup cekik terhadap pemanfaatan energi oleh turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif dan kuantitatif mengapa industri memilih katup murah dibanding turbin kecil pada aliran rendah.</p>
  <h4>Poin bahasan</h4><p>Katup: h_2 = h_1, Ẇ = 0, biaya murah, tanpa perawatan; Turbin: h_2 &lt; h_1, Ẇ &gt; 0, menghasilkan daya tetapi mahal dan rawan kondensasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua perangkat menurunkan tekanan (P_2 &lt; P_1), tetapi hanya turbin yang mengekstrak daya poros; katup membuang peluang daya tersebut lewat gesekan internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan penurunan tekanan ΔP dan daya potensial ṁΔh. 2) Evaluasi keekonomian apakah skala kW cukup layak untuk memasang turbin pemulih tekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aliran uap kecil 0,1 kg/s, penurunan entalpi 100 kJ/kg hanya bernilai 10 kW — sering lebih ekonomis memakai katup pengurang tekanan (PRV) daripada turbin mini. Pada aliran 50 kg/s (5 MW!), pemasangan turbin back-pressure jauh lebih menguntungkan. Latihan: sebutkan dua keuntungan teknis PRV dibandingkan turbin mini.</p>
  <h4>Batas Cakupan</h4><p>Analisis eksergi kuantitatif berada pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan perangkat ekspansi sebelum beralih ke perpindahan kalor Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap PRV menghemat energi karena 'tidak memakai listrik', padahal ia menurunkan mutu tekanan energi uap.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.3; Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Ruang Pencampur dan Penukar Kalor</h2></summary>
<p><strong>Catatan:</strong> Industri proses dan pembangkit daya penuh dengan peralatan pencampur langsung maupun penukar kalor tidak langsung. Bab ini menyusun neraca massa dan entalpi multi-saluran secara sistematis.</p>

  <details>
  <summary><h3>A. Ruang pencampur adiabatik (kontak langsung)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pencampuran dua aliran fluida yang bersentuhan langsung pada satu tekanan seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung entalpi keluar h_3 atau perbandingan laju massa ṁ_1/ṁ_2 pada ruang pencampur adiabatik.</p>
  <h4>Poin bahasan</h4><p>Contoh keran air mandi panas-dingin dan deaerator pembangkit; Q̇ = 0, Ẇ = 0; kontinuitas ṁ_1 + ṁ_2 = ṁ_3 dan energi ṁ_1 h_1 + ṁ_2 h_2 = ṁ_3 h_3.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ruang pencampur tunak adiabatik 2-masuk/1-keluar: ṁ_1 h_1 + ṁ_2 h_2 = (ṁ_1 + ṁ_2)h_3.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan tekanan semua aliran sama (P_1 = P_2 = P_3). 2) Tulis ṁ_3 = ṁ_1 + ṁ_2. 3) Selesaikan h_3 = (ṁ_1 h_1 + ṁ_2 h_2)/(ṁ_1 + ṁ_2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: aliran panas ṁ_1 = 2 kg/s (h_1 = 300 kJ/kg) dicampur dengan aliran dingin ṁ_2 = 3 kg/s (h_2 = 100 kJ/kg) → h_3 = (600 + 300)/5 = 180,0 kJ/kg. Latihan: tentukan laju massa air dingin (h_2 = 84 kJ/kg) untuk mendinginkan 5 kg/s air panas (h_1 = 335 kJ/kg) agar keluar pada h_3 = 200 kJ/kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pencampuran gas reaktif atau perubahan kelembaban udara psikrometrik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung persamaan multi-saluran Bab 8E dan Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengira temperatur campuran selalu tepat di tengah (T_1 + T_2)/2 padahal laju massa berbeda.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>B. Penukar kalor tidak langsung: dua pilihan volume kontrol</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemilihan batas CV menentukan apakah Q̇ muncul atau saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun neraca energi penukar kalor baik untuk keseluruhan unit (Q̇ = 0) maupun untuk satu sisi fluida saja (Q̇ ≠ 0).</p>
  <h4>Poin bahasan</h4><p>CV global (insulasi luar): ∑ ṁ_in h_in = ∑ ṁ_out h_out; CV per aliran: Q̇_transfer = ṁ_h(h_h,in − h_h,out) = ṁ_c(h_c,out − h_c,in).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada penukar kalor adiabatik luar tanpa pencampuran: ṁ_h(h_{h,1} − h_{h,2}) = ṁ_c(h_{c,2} − h_{c,1}) = Q̇ (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan fluida panas dan dingin tidak bercampur. 2) Hitung Q̇ yang dilepas fluida panas. 3) Samakan dengan Q̇ yang diserap fluida dingin untuk mencari laju massa atau suhu keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: air panas ṁ_h = 4 kg/s (c_p = 4,18 kJ/kg·K) didinginkan dari 80°C ke 50°C → Q̇ = 4 × 4,18 × 30 = 501,60 kW. Bila diserap air dingin dari 20°C ke 45°C, laju massa air dingin yang dibutuhkan ṁ_c = 501,60 / (4,18 × 25) = 4,80 kg/s! Latihan: cari suhu keluar air dingin jika ṁ_c diperbesar menjadi 6,0 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien perpindahan kalor U, LMTD, dan NTU berada pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Memperkuat konsep pemilihan batas sistem Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan Q̇ yang dilepas dan Q̇ yang diserap menjadi nol tanpa menjaga tanda positif/negatif masing-masing sisi.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>C. Kondensor pembangkit daya dan penukar kalor perubahan fase</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondensor uap di mana satu fluida mengembun pada suhu tetap sementara air pendingin memanas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan laju aliran air pendingin ṁ_w yang dibutuhkan kondensor dari laju kondensasi uap ṁ_s.</p>
  <h4>Poin bahasan</h4><p>Kondensasi uap pada P rendah konstan; entalpi masuk uap basah h_1 dan keluar cair jenuh h_2 = h_f(P_1); keterbatasan kenaikan suhu air sungai/menara pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca energi kondensor: ṁ_s(h_{s,1} − h_{s,2}) = ṁ_w c_{p,w}(T_{w,2} − T_{w,1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung beban kalor kondensor Q̇_out = ṁ_s(h_{s,1} − h_{s,2}). 2) Bagi dengan c_{p,w}ΔT_w untuk memperoleh laju massa air pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kondensor menerima 10 kg/s uap (h_1 = 2300 kJ/kg) dan mengembunkannya menjadi cair jenuh (h_2 = 192 kJ/kg) → Q̇_out = 21.080 kW. Bila air pendingin dibatasi ΔT = 10°C, dibutuhkan ṁ_w = 21.080 / (4,18 × 10) ≈ 504,3 kg/s! Latihan: hitung kenaikan temperatur air pendingin bila ṁ_w = 1000 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Analisis perpindahan kalor film kondensasi di permukaan luar tabung di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Langsung memasok angka beban kondensor untuk kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan c_p·ΔT untuk uap yang sedang mengembun padahal temperaturnya konstan selama perubahan fase.</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.3; Çengel, Boles, &amp; Kanoğlu (2019), Bab 10.2.</p>
  </details>

  <details>
  <summary><h3>D. Ruang pencampur dengan rugi kalor ke lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Memperluas model pencampur adiabatik untuk kasus tangki besar tanpa insulasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan suku Q̇_out pada neraca energi pencampur atau penukar kalor tidak terinsulasi.</p>
  <h4>Poin bahasan</h4><p>Persamaan ṁ_1 h_1 + ṁ_2 h_2 = ṁ_3 h_3 + Q̇_out; taksiran rugi lingkungan terhadap energi aliran total.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pencampur atau penukar kalor non-adiabatik: ∑ ṁ_in h_in = ∑ ṁ_out h_out + Q̇_out.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar batas luar mencakup seluruh dinding alat. 2) Tempatkan Q̇_out keluar melewati batas. 3) Selesaikan peubah temperatur/entalpi yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ruang pencampur Bab 13A (total masuk 900 kW) kehilangan kalor Q̇_out = 50 kW ke udara ruangan, maka entalpi keluar turun menjadi h_3 = (900 − 50)/5 = 170 kJ/kg (turun 10 kJ/kg!). Latihan: cari persen rugi kalor jika suhu keluar turun dari 43°C ke 40°C.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung koefisien konveksi bebas luar dinding.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi audit rugi energi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Q̇_out tidak berpengaruh pada aliran berkapasitas kecil.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Borgnakke &amp; Sonntag (2019), Bab 4.4.</p>
  </details>

  <details>
  <summary><h3>E. Aliran pipa-dalam-pipa: aliran searah versus berlawanan arah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat mengapa neraca energi Hukum I identik untuk kedua konfigurasi meski profil T berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa ṁ_h Δh_h = ṁ_c Δh_c berlaku pada konfigurasi parallel-flow maupun counter-flow.</p>
  <h4>Poin bahasan</h4><p>Keduanya mematuhi Hukum I sama persis; perbedaan terletak pada beda temperatur lokal dan luas permukaan yang dibutuhkan (Hukum II / Perpindahan Kalor).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kekekalan energi global penukar kalor tidak bergantung pada arah relatif kedua aliran (searah, berlawanan, atau silang).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan ujung masuk dan keluar masing-masing fluida diberi label tepat. 2) Terapkan ṁ_h(h_{h,in} − h_{h,out}) = ṁ_c(h_{c,out} − h_{c,in}).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baik searah maupun berlawanan arah, pendinginan 4 kg/s air panas dari 80°C ke 50°C oleh 4,80 kg/s air dingin mulai 20°C selalu berakhir pada suhu air dingin 45°C sesuai Hukum I. Latihan: sebutkan mengapa konfigurasi berlawanan arah tetap lebih disukai di industri.</p>
  <h4>Batas Cakupan</h4><p>Analisis efektivitas ε–NTU dan pinch point dibahas di rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan penukar kalor sebelum beralih ke rugi saluran pipa Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira air dingin pada aliran searah dapat keluar lebih panas daripada suhu keluar air panas (melanggar Hukum II).</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Sistem Pipa, Saluran, dan Kerugian Energi Aliran</h2></summary>
<p><strong>Catatan:</strong> Fluida yang dialirkan melalui pipa panjang, katup, dan tikungan mengalami gesekan yang mengubah energi mekanis menjadi energi dalam serta melepas kalor. Bab ini meninjau aliran saluran dari sudut pandang Hukum I.</p>

  <details>
  <summary><h3>A. Pipa lurus panjang dan efek pemanas listrik/kalor dinding</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemanasan fluida mengalir dalam saluran tanpa kerja poros seperti pemanas air instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung temperatur keluar fluida dalam pipa/saluran berdaya listrik Ẇ_e,in atau berfluks kalor Q̇_in.</p>
  <h4>Poin bahasan</h4><p>SFEE saluran: Q̇_in + Ẇ_e,in = ṁ(h_2 − h_1) (Δke, Δpe diabaikan); perbedaan batas sistem dengan vs tanpa elemen pemanas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada saluran tunak horizontal berkecepatan konstan: Ẇ_e,in + Q̇_in − Q̇_out = ṁ(h_2 − h_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi semua sumber kalor/listrik masuk dan rugi keluar. 2) Hitung h_2 = h_1 + (Q̇_net + Ẇ_e,in)/ṁ. 3) Untuk cairan/gas, cari ΔT = Δh/c_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemanas udara listrik 15 kW mengalirkan udara ṁ = 0,5 kg/s (c_p = 1,005 kJ/kg·K) dengan rugi selubung Q̇_out = 1,0 kW → ΔT = (15 − 1)/(0,5 × 1,005) = 27,86°C! Latihan: berapa laju massa air maksimum agar pemanas 3 kW mampu menaikkan suhu air 25°C?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan isolator termal optimum (ranah Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali Bab 1B (batas sistem) dan Bab 9B pada saluran nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira daya listrik pemanas harus diabaikan karena 'hanya ada di dalam pipa'.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Moran dkk. (2018), Bab 4.3.</p>
  </details>

  <details>
  <summary><h3>B. Rugi gesekan pipa sebagai konversi energi mekanis ke energi dalam</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan penurunan tekanan pipa ΔP dengan neraca energi total Hukum I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa energi total dalam pipa adiabatik tetap kekal walaupun tekanan turun drastis.</p>
  <h4>Poin bahasan</h4><p>Bentuk mekanis persamaan energi: ΔP/ρ + Δ(V^2/2) + gΔz + e_mech,loss = 0; konversi rugi gesekan menjadi kenaikan u_2 − u_1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam pipa adiabatik horizontal berdiameter tetap, Hukum I tetap memberi h_2 = h_1; penurunan energi aliran vΔP tepat terkompensasi oleh kenaikan energi dalam Δu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bedakan antara rugi energi mekanis (head loss h_L) dan kekekalan energi total. 2) Hitung kenaikan suhu akibat gesekan pada cairan ΔT ≈ ΔP/(ρ c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air mengalir dalam pipa adiabatik horizontal dan mengalami penurunan tekanan gesekan ΔP = 500 kPa → energi aliran turun 0,50 kJ/kg, sehingga suhu air naik sekitar ΔT = 0,50 / 4,18 ≈ 0,12°C! Latihan: buktikan energi total θ = u + Pv + ke + pe tetap konstan bila Q̇ = Ẇ = 0.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan faktor gesekan Darcy f dan diagram Moody dibahas penuh pada Mekanika Fluida.</p>
  <h4>Keterkaitan</h4><p>Meluruskan salah paham umum bahwa 'gesekan melanggar kekekalan energi'.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku Δu lalu mengira persamaan Bernoulli selalu berlaku pada pipa nyata bergesekan.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; Borgnakke &amp; Sonntag (2019), Bab 4.4.</p>
  </details>

  <details>
  <summary><h3>C. Efek perubahan elevasi pada pemompaan fluida cair</h3></summary>
  <p><strong>Catatan:</strong> Menyertakan kembali suku energi potensial gΔz/1000 pada sistem perpipaan vertikal dan gedung bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya pompa yang dibutuhkan untuk memindahkan cairan setinggi Δz dengan tekanan akhir tertentu.</p>
  <h4>Poin bahasan</h4><p>SFEE penuh cairan: Ẇ_p,in = ṁ[v(P_2 − P_1) + g(z_2 − z_1)/1000 + (V_2^2 − V_1^2)/2000 + e_loss]/η_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Δz = 100 m, suku energi potensial menyumbang gz/1000 = 0,981 kJ/kg (setara ΔP ≈ 981 kPa pada air!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan datum z_1 = 0 di permukaan bawah. 2) Hitung komponen tekanan, elevasi, kecepatan, dan rugi gesekan masing-masing dalam kJ/kg. 3) Jumlahkan dan bagi efisiensi pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa mengangkat ṁ = 10 kg/s air setinggi Δz = 50 m pada tekanan sama dan Δke = 0 (rugi diabaikan) → Ẇ_p,ideal = 10 × (9,81 × 50/1000) = 4,905 kW. Bila η_p = 75%, daya poros = 6,54 kW. Latihan: tambahkan rugi gesekan sebesar 10 m head ke contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan rugi minor siku/katup secara rinci dirujuk ke Mekanika Fluida.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi pengabaian Δpe Bab 2E pada instalasi hidraulik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya pompa gedung tinggi hanya dari ΔP tanpa memasukkan elevasi z_2 − z_1.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.3; Moran dkk. (2018), Bab 4.2.</p>
  </details>

  <details>
  <summary><h3>D. Aliran saluran gas pada sistem ventilasi (HVAC) sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban pemanasan/pendinginan kipas (fan) yang sering diabaikan dalam perhitungan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan entalpi dan suhu udara yang melewati kipas dan saluran udara (duct) berinsulasi.</p>
  <h4>Poin bahasan</h4><p>Kipas sebagai kompresor tekanan rendah; konversi daya motor kipas (yang berada di dalam aliran udara) menjadi kenaikan entalpi udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada saluran udara yang memuat motor kipas di dalam aliran, seluruh daya listrik Ẇ_fan berubah menjadi energi aliran dan energi dalam udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan lokasi motor (di dalam atau di luar duct). 2) Gunakan Ẇ_fan = ṁ c_p ΔT. 3) Evaluasi beban ekstra bagi koil pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas berdaya 2 kW dengan motor di dalam aliran mendorong ṁ = 2 kg/s udara (c_p = 1,005 kJ/kg·K) → udara naik suhunya sebesar ΔT = 2/(2 × 1,005) ≈ 1,0°C! Latihan: berapa tambahan beban pendinginan (kW) jika motor kipas dipindahkan ke luar aliran udara (η_motor = 85%)?</p>
  <h4>Batas Cakupan</h4><p>Proses kelembaban udara (psikrometri) berada pada rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan relevansi praktis Bab 1B (pemilihan batas sistem di sekitar motor kipas).</p>
  <h4>Kesalahan umum</h4><p>Mengira kipas hanya mendorong udara tanpa sedikit pun menaikkan temperaturnya.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4.</p>
  </details>

  <details>
  <summary><h3>E. Rugi kalor pipa distribusi uap jarak jauh</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi penurunan entalpi dan pembentukan kondensat sepanjang jaringan pipa uap industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju rugi kalor Q̇_out per meter pipa dan memeriksa apakah uap berubah menjadi uap basah di ujung hilir.</p>
  <h4>Poin bahasan</h4><p>Penurunan entalpi ṁ(h_1 − h_2) = Q̇_out; peran steam trap (perangkap uap) untuk membuang kondensat tanpa meloloskan uap hidup.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pipa distribusi uap horizontal tunak: Q̇_out = ṁ(h_1 − h_2) (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil entalpi masuk uap h_1. 2) Kurangkan rugi q_out = Q̇_out/ṁ untuk memperoleh h_2. 3) Cek apakah h_2 jatuh di bawah h_g(P_2) → jika ya, hitung fraksi kondensat 1 − x_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2 kg/s uap masuk pipa (h_1 = 2800 kJ/kg) kehilangan total Q̇_out = 100 kW sepanjang jalur 200 m → h_2 = 2800 − 50 = 2750 kJ/kg. Bila h_g pada tekanan keluar adalah 2770 kJ/kg, uap mulai mengembun sebagian! Latihan: hitung fraksi cair bila h_fg = 2000 kJ/kg (jawab: 1,0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan konduksi silinder lapis ganda isolasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterkaitan praktis dengan audit energi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek penurunan kualitas uap saat mendesain jaringan distribusi uap tanpa steam trap.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4; ASME PTC 4-2013.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Proses Aliran Tak Tunak: Pengisian dan Pengosongan Tangki</h2></summary>
<p><strong>Catatan:</strong> Fase start-up, pengisian botol gas bertekanan, dan pengosongan tangki uap tidak dapat dianalisis dengan SFEE karena massa dan energi di dalam volume kontrol berubah terhadap waktu. Bab ini menggunakan neraca energi aliran seragam (USFE).</p>

  <details>
  <summary><h3>A. Model aliran seragam (uniform-flow) untuk proses tak tunak</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan umum volume kontrol dengan mengasumsikan sifat aliran masuk/keluar konstan terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bentuk terintegrasi neraca massa dan energi selama selang waktu Δt.</p>
  <h4>Poin bahasan</h4><p>Asumsi sifat CV seragam secara spasial pada setiap saat; sifat aliran masuk/keluar θ_in dan θ_out konstan; integrasi m_2 − m_1 = m_in − m_out.</p>
  <h4>Definisi &amp; notasi</h4><p>Model aliran seragam (USFE): Q − W + ∑ m_in θ_in − ∑ m_out θ_out = (m_2 e_2 − m_1 e_1)_CV.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Integralkan neraca massa: m_2 − m_1 = m_in − m_out. 2) Integralkan neraca energi dengan θ = h + ke + pe dan e = u + ke + pe. 3) Substitusikan sifat awal (1) dan akhir (2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tangki kaku diam (W = 0, ke = pe = 0), tersisa Q + m_in h_in − m_out h_out = m_2 u_2 − m_1 u_1. Latihan: identifikasi suku mana yang menjadi nol bila tangki diinsulasi sempurna dan tidak ada aliran keluar.</p>
  <h4>Batas Cakupan</h4><p>Pengosongan di mana h_out berubah terus menerus memerlukan bentuk diferensial (15D).</p>
  <h4>Keterkaitan</h4><p>Kembali menggunakan persamaan umum Bab 9A tanpa mencoret dE_cv/dt.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan u_in alih-alih h_in pada suku energi masuk selama proses pengisian.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.5; Moran dkk. (2018), Bab 4.4.</p>
  </details>

  <details>
  <summary><h3>B. Pengisian tangki kaku adiabatik dari keadaan vakum</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hasil mengejutkan Hukum I: temperatur akhir gas di dalam tangki naik menjadi k × T_saluran!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aljabar bahwa u_2 = h_in dan menghitung T_2 = k·T_in untuk gas ideal.</p>
  <h4>Poin bahasan</h4><p>Kondisi awal m_1 = 0, m_out = 0, Q = 0, W = 0; penyederhanaan m_2 h_in = m_2 u_2 ⇒ u_2 = h_in; sumber energi kenaikan T adalah kerja aliran P_in v_in.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tangki kaku adiabatik semula kosong (m_1 = 0) yang diisi dari saluran seragam: u_2 = h_in. Untuk gas ideal berkalor jenis konstan: c_v T_2 = c_p T_in ⇒ T_2 = k·T_in.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan neraca massa m_2 = m_in. 2) Substitusi ke neraca energi → u_2 = h_in. 3) Cari T_2 dari tabel zat (atau k·T_in bila gas ideal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: udara (k = 1,40) dari saluran pada T_in = 300 K (27°C) mengisi tangki kaku vakum terinsulasi → T_2 = 1,40 × 300 = 420,0 K (147°C!) — naik 120°C tanpa pemanas apa pun! Latihan: berapa temperatur akhir jika diisi gas monoatomik helium (k = 1,67) pada 300 K?</p>
  <h4>Batas Cakupan</h4><p>Pada pengisian cepat tangki nyata, rugi kalor ke dinding baja sedikit menurunkan T_2 aktual.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti paling dramatis peran kerja aliran Pv dalam teknik mesin.</p>
  <h4>Kesalahan umum</h4><p>Menebak temperatur akhir tangki vakum pasti sama dengan temperatur saluran (300 K).</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.5; Moran dkk. (2018), Bab 4.4.</p>
  </details>

  <details>
  <summary><h3>C. Pengisian tangki yang semula berisi fluida dengan Q ≠ 0</h3></summary>
  <p><strong>Catatan:</strong> Memperluas analisis pengisian ke tangki yang sudah memiliki tekanan awal P_1 &gt; 0 dan melepas kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa masuk m_in dan kalor dilepas Q_out saat tangki diisi sampai mencapai tekanan P_2.</p>
  <h4>Poin bahasan</h4><p>m_in = m_2 − m_1; persamaan energi m_in h_in − Q_out = m_2 u_2 − m_1 u_1; evaluasi massa awal dan akhir dari tabel/keadaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan Q_out sebagai kalor keluar: Q_out = (m_2 − m_1)h_in − (m_2 u_2 − m_1 u_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung m_1 = V/v_1 dan m_2 = V/v_2. 2) Hitung m_in = m_2 − m_1. 3) Substitusi u_1, u_2, h_in ke neraca energi untuk mencari Q_out atau u_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki 1 m^3 berisi awal m_1 = 2 kg (u_1 = 200 kJ/kg) diisi fluida h_in = 350 kJ/kg hingga m_2 = 5 kg (u_2 = 280 kJ/kg) → m_in = 3 kg; Q_out = 3(350) − (5×280 − 2×200) = 1050 − 1000 = 50 kJ. Latihan: bila tangki terinsulasi (Q_out = 0) dan m_2 = 5 kg, hitung u_2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika katup pengatur tekanan otomatis.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi kasus khusus 15B ke situasi pengisian kompresor nyata.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan masing-masing u_1 dan u_2 dengan m_1 dan m_2 yang berbeda nilainya!</p>
  <p><strong>Sumber:</strong> Moran dkk. (2018), Bab 4.4; Borgnakke &amp; Sonntag (2019), Bab 4.5.</p>
  </details>

  <details>
  <summary><h3>D. Pengosongan tangki kaku (blowdown) dan penurunan temperatur</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kebocoran atau pelepasan gas/uap dari tangki bertekanan ke atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan diferensial d(mu)/dt = h_out dm/dt dan memperkirakan pendinginan gas tersisa.</p>
  <h4>Poin bahasan</h4><p>Karena fluida keluar pada suhu tangki sesaat, h_out = h(t); penyederhanaan du/dm = (h − u)/m = Pv/m; hubungan dengan proses ekspansi adiabatik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengosongan adiabatik tangki kaku: dm_cv = −dm_out dan d(m u) = h dm ⇒ m du = (h − u)dm = Pv dm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan tanda negatif saat massa keluar (dm &lt; 0). 2) Substitusi aproksimasi h_avg ≈ (h_1 + h_2)/2 untuk hitungan cepat, atau integralkan secara eksak untuk gas ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat katup tabung gas LPG/oksigen dibuka cepat, massa gas di dalam berkurang (dm &lt; 0) sehingga du &lt; 0 dan temperatur tangki jatuh tajam — sering menimbulkan embun es di dinding luar tabung! Latihan: jelaskan mengapa pengosongan adiabatik lambat dapat dimodelkan sebagai proses politropik (rujukan Buku 64).</p>
  <h4>Batas Cakupan</h4><p>Penurunan eksak debit choked flow katup buang berada pada Dinamika Gas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dua arah proses transien: pengisian (15B–15C) dan pengosongan (15D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap h_out selalu konstan sama dengan h_1 sepanjang seluruh pengosongan tangki besar.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.5; Moran dkk. (2018), Bab 4.4.</p>
  </details>

  <details>
  <summary><h3>E. Pengisian tangki berpiston (volume berubah dengan batas gerak)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kerja batas W_b = PΔV ke dalam model pengisian tak tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan neraca energi tak tunak pada silinder bertekanan konstan yang sedang dialiri fluida.</p>
  <h4>Poin bahasan</h4><p>Munculnya kerja batas keluar W_b = P(V_2 − V_1); penyederhanaan elegan ke entalpi: m_in h_in + Q = m_2 h_2 − m_1 h_1!</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengisian tekanan konstan tanpa kerja poros: Q + m_in h_in = m_2 h_2 − m_1 h_1 (karena W_b = P(V_2 − V_1) bergabung ke U + PV = H!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tuliskan W_b = P_0(V_2 − V_1). 2) Gabungkan P_0 V_2 ke m_2 u_2 → m_2 h_2 dan P_0 V_1 ke m_1 u_1 → m_1 h_1. 3) Selesaikan Q atau keadaan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder bertekanan konstan semula berisi 1 kg fluida (h_1 = 200 kJ/kg) diisi 2 kg fluida (h_in = 300 kJ/kg) secara adiabatik → m_2 = 3 kg, sehingga h_2 = (1×200 + 2×300)/3 = 266,7 kJ/kg. Latihan: bandingkan hasil ini dengan pengisian tangki kaku (mengapa memakai u_2 di tangki kaku vs h_2 di tangki berpiston?).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan gesekan segel piston.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan menyambungkan kembali kerja batas Bab 4C dan entalpi Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Memakai u_2 alih-alih h_2 pada silinder berpiston tekanan konstan padahal kerja batas W_b sudah memindahkan sebagian energi.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.5; Borgnakke &amp; Sonntag (2019), Bab 4.5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Keselamatan Termal, Tekanan Desain, dan Batas Operasi Perangkat</h2></summary>
<p><strong>Catatan:</strong> Sesuai kendali teknis Teknik Mesin, neraca energi selalu harus dibarengi batas material, tekanan operasi aman, dan perlindungan tekanan berlebih agar perangkat tidak mengalami kegagalan katastrofik.</p>

  <details>
  <summary><h3>A. Lonjakan temperatur pada pengisian dan kompresi adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kenaikan suhu hasil Hukum I (Bab 15B dan 11B) dengan risiko penyalaan diri dan kegagalan segel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai margin keselamatan termal saat gas bertekanan tinggi diisi cepat ke dalam bejana.</p>
  <h4>Poin bahasan</h4><p>Kenaikan suhu T_2 = k T_in pada pengisian cepat; batas suhu elastomer segel NBR/Viton; risiko oksigen bertekanan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Keamanan pengisian cepat mensyaratkan T_2 aktual di bawah suhu kerja maksimum segel/material (MAWT) dan jauh di bawah titik nyala minyak pelumas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung batas atas adiabatik T_2. 2) Bandingkan dengan batas suhu komponen (material bejana, katup, elastomer). 3) Jika melampaui batas, perlambat laju pengisian agar kalor sempat terbuang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengisian cepat oksigen/udara bertekanan ke tangki kosong pada T_in = 300 K (27°C), suhu teoretis puncak dapat mencapai 420 K (147°C) — melampaui batas kontinu beberapa jenis elastomer segel karet umum (~100–120°C)! Latihan: sebutkan dua langkah operasi untuk menekan lonjakan suhu saat pengisian tabung gas.</p>
  <h4>Batas Cakupan</h4><p>Bukan prosedur sertifikasi lengkap ASME BPVC Section VIII; hanya panduan kesadaran termal.</p>
  <h4>Keterkaitan</h4><p>Menautkan langsung hasil hitung Bab 15B ke praktik keselamatan bengkel dan pabrik.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa tekanan P_2 saat mengisi tabung gas tanpa mempedulikan lonjakan temperatur transien.</p>
  <p><strong>Sumber:</strong> ASME BPVC / praktik keselamatan gas industri; Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.5.</p>
  </details>

  <details>
  <summary><h3>B. Tekanan desain, tekanan operasi maksimum (MAWP), dan katup pengaman</h3></summary>
  <p><strong>Catatan:</strong> Memastikan energi masuk ke ketel atau bejana tertutup tidak melampaui kekuatan mekanis dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kegagalan pembuangan kalor (blocked outlet) dengan kenaikan tekanan internal dan kebutuhan pelepasan katup pengaman (PSV).</p>
  <h4>Poin bahasan</h4><p>Definisi MAWP (Maximum Allowable Working Pressure); margin desain terhadap tekanan kerja normal; prinsip pelepasan massa/entalpi oleh relief valve.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila aliran keluar tersumbat saat kalor Q̇_in tetap masuk, laju kenaikan energi dalam dU/dt = Q̇_in memicu kenaikan tekanan cepat menuju MAWP.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi laju masukan energi maksimum Q̇_in,max (kebakaran luar atau kegagalan burner). 2) Taksir laju penguapan ṁ_relief = Q̇_in,max / h_fg pada tekanan set PSV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bejana air mendidih menerima Q̇_in = 2258 kW dengan jalur keluar buntu; pada 100 kPa (h_fg ≈ 2258 kJ/kg), katup pengaman wajib mampu membuang minimal ṁ = 1,0 kg/s uap agar tekanan tidak terus melonjak! Latihan: hitung laju buang minimum PSV jika masukan kalor berlebih sebesar 4516 kW.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ukuran lubang PSV resmi wajib mengikuti standar API 520 / ASME BPVC Section VIII.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Hukum I sistem tertutup/tak tunak (Bab 5B &amp; 15) untuk keselamatan bejana tekan.</p>
  <h4>Kesalahan umum</h4><p>Mengira mematikan pompa sudah cukup menghentikan kenaikan tekanan ketel saat burner masih menyala.</p>
  <p><strong>Sumber:</strong> ASME BPVC Section I/VIII (prinsip umum); Moran dkk. (2018), Bab 4.4.</p>
  </details>

  <details>
  <summary><h3>C. Batas temperatur material pada ketel uap dan turbin gas</h3></summary>
  <p><strong>Catatan:</strong> Menautkan nilai entalpi keluar pembakar/superheater terhadap kekuatan mulur (creep) logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah desain kenaikan entalpi h_max melampaui batas suhu logam baja karbon atau baja paduan.</p>
  <h4>Poin bahasan</h4><p>Degradasi kekuatan tarik baja karbon di atas ~400°C; kebutuhan baja krom-molibden / superalloy nikel pada suhu tinggi; toleransi pengukuran termokopel.</p>
  <h4>Definisi &amp; notasi</h4><p>Temperatur operasi maksimum T_max membatasi entalpi masuk turbin h_3(P_3, T_max) dan sekaligus membatasi daya spesifik maksimum siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil batas suhu T_max sesuai jenis baja/paduan. 2) Cari entalpi maksimum yang diizinkan pada tekanan operasi. 3) Tambahkan margin keselamatan terhadap lonjakan beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ketel pipa air bertekanan 8 MPa, suhu uap keluar superheater tidak bisa dinaikkan sembarangan melewati batas metalurgi tabung (lazimnya ~500–540°C untuk baja paduan feritik) tanpa risiko creep rupture. Latihan: sebutkan dampak kenaikan suhu uap 20°C di atas batas desain terhadap umur pipa.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan Larson–Miller creep maupun metalurgi detail (ranah Material dan Metalurgi).</p>
  <h4>Keterkaitan</h4><p>Memberikan kendala realistis pada desain parameter siklus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Merancang siklus dengan T_3 = 900°C pada boiler baja karbon biasa hanya demi memperbesar Ẇ_t.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 10.3; Moran dkk. (2018), Bab 8.2.</p>
  </details>

  <details>
  <summary><h3>D. Keselamatan kerja isolasi panas dan pencegahan luka bakar permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas suhu permukaan luar isolasi serta kewajiban perlindungan bagi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai peran insulasi pipa bukan hanya menekan rugi energi Q̇_out tetapi juga menjaga suhu sentuh aman.</p>
  <h4>Poin bahasan</h4><p>Temperatur aman sentuh (lazimnya ≤ 60°C untuk logam polos / sesuai standar K3 pabrik); risiko semburan uap bocor bertekanan tinggi; penandaan zona panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi termal melayani dua fungsi sekaligus: menurunkan rugi kalor Q̇_out (Bab 14E) dan menjaga keselamatan termal pekerja di sekitar pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa suhu permukaan luar pipa/katup yang mudah dijangkau tangan. 2) Pastikan jaket isolasi utuh dan tidak basah (isolasi basah kehilangan daya tahan termal!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap 200°C tanpa isolasi tidak hanya membuang ribuan watt kalor per meter tetapi juga menimbulkan luka bakar instan dalam hitungan detik bila tersentuh operator. Latihan: sebutkan risiko keselamatan jika isolasi pipa luar ruangan terkena kebocoran air hujan.</p>
  <h4>Batas Cakupan</h4><p>Standar ketebalan insulasi ekonomis dihitung pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14E dengan aspek keselamatan operasi pabrik.</p>
  <h4>Kesalahan umum</h4><p>Melepas insulasi flens atau katup setelah perbaikan tanpa memasangnya kembali.</p>
  <p><strong>Sumber:</strong> Praktik standar keselamatan K3 industri / ASME PTC 4-2013.</p>
  </details>

  <details>
  <summary><h3>E. Ketidakpastian pengukuran dalam neraca energi lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pengaruh toleransi alat ukur (tekanan, suhu, laju aliran) terhadap ketutupan neraca energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan selisih tak terhitung (unaccounted loss) akibat galat sensor tanpa mengira ada pelanggaran Hukum I.</p>
  <h4>Poin bahasan</h4><p>Toleransi termokopel (±1–2°C), orifice flowmeter (±1–2%), pressure transducer; perambatan galat sederhana pada Q̇ = ṁ c_p ΔT.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ṁ memiliki galat ±2% dan ΔT memiliki galat ±2%, maka ketidakpastian relatif Q̇ kira-kira √(2^2 + 2^2) ≈ ±2,8%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat kelas akurasi setiap instrumen di lapangan. 2) Hitung perambatan galat relatif pada produk ṁ·Δh. 3) Bandingkan residu neraca energi terhadap pita ketidakpastian sebelum menyimpulkan ada kebocoran fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada neraca penukar kalor terukur 500 kW, selisih 10 kW (2%) antara sisi panas dan dingin masih berada di dalam pita ketidakpastian instrumen industri standar (±2,8%). Latihan: hitung ketidakpastian relatif Q̇ bila ΔT sangat kecil (2°C) dan termokopel memiliki galat ±0,5°C (jawab: galat ΔT sendiri sudah 25%!).</p>
  <h4>Batas Cakupan</h4><p>Analisis ketidakpastian lengkap mengikuti ASME PTC 19.1.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal penting sebelum masuk ke audit ketel Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan beda temperatur ΔT sangat kecil pada pengujian lapangan lalu percaya angka Q̇ hingga 4 digit desimal.</p>
  <p><strong>Sumber:</strong> ASME PTC 4-2013; Moran dkk. (2018), Bab 1.7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Audit Energi dan Analisis Rugi Cerobong (Stack Loss) pada Ketel Uap</h2></summary>
<p><strong>Catatan:</strong> Sebagai penerapan industri nyata Hukum I Termodinamika, ketel uap (boiler) dievaluasi lewat dua metode standar: metode langsung (keluaran/masukan) dan metode tidak langsung (pengurangan seluruh rugi, termasuk rugi cerobong).</p>

  <details>
  <summary><h3>A. Neraca energi ketel uap: metode langsung (input–output)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efisiensi ketel dari rasio energi uap bersih terhadap energi bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan η_direct = ṁ_s(h_s − h_fw) / (ṁ_f · HHV) pada data uji operasi ketel.</p>
  <h4>Poin bahasan</h4><p>Energi bahan bakar berbasis nilai kalor atas (HHV) atau bawah (LHV); penegasan basis wajib; pengaruh air umpan (feedwater) dan blowdown.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi metode langsung adalah η_direct = Q̇_steam / Q̇_fuel = [ṁ_s(h_s − h_fw)] / [ṁ_f · HHV] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan basis HHV atau LHV dinyatakan jelas. 2) Hitung Q̇_steam = ṁ_s(h_s − h_fw). 3) Bagi oleh Q̇_fuel = ṁ_f · HHV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: ketel menerima energi bahan bakar Q̇_fuel = 10.000 kW (basis HHV) dan menghasilkan Q̇_steam = 8400 kW → η_direct = 84,0%. Latihan: hitung laju massa uap yang dihasilkan bila h_s − h_fw = 2800 kJ/kg (jawab: 3,0 kg/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci kimia stoikiometri pembakaran (dibahas di rumpun Motor Bakar dan Pembakaran).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung konsep SFEE multi-saluran Bab 9 pada peralatan industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi ketel berbasis LHV (bisa &gt; 95% pada kondensasi!) dengan efisiensi berbasis HHV tanpa mencatat basisnya.</p>
  <p><strong>Sumber:</strong> ASME PTC 4-2013; Çengel, Boles, &amp; Kanoğlu (2019), Bab 15.1.</p>
  </details>

  <details>
  <summary><h3>B. Metode tidak langsung (heat-loss method) dan klasifikasi rugi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan seluruh komponen rugi energi ketel agar insinyur tahu bagian mana yang bisa diperbaiki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi ketel dari η_indirect = 100% − Σ(% rugi) dan menemukan rugi tak terhitung.</p>
  <h4>Poin bahasan</h4><p>Komponen rugi utama: gas buang kering (dry flue gas), uap air hasil pembakaran H_2, kelembaban bahan bakar, pembakaran tak sempurna (CO), radiasi/konveksi selubung, dan rugi tak terhitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan Hukum I: Q̇_fuel = Q̇_steam + Q̇_stack + Q̇_rad + Q̇_unacc, sehingga η_indirect = 100% − (Q̇_stack + Q̇_rad + Q̇_unacc)/Q̇_fuel × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur/hitung setiap pos rugi secara terpisah. 2) Jumlahkan persen rugi. 3) Kurangkan dari 100% untuk memperoleh efisiensi termal ketel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: dari Q̇_fuel = 10.000 kW, diketahui Q̇_steam = 8400 kW, Q̇_stack = 1150 kW (11,5%), dan Q̇_rad = 250 kW (2,5%) → rugi tak terhitung Q̇_unacc = 10.000 − (8400 + 1150 + 250) = 200,0 kW (2,0%). Maka η_indirect = 100 − (11,5 + 2,5 + 2,0) = 84,0% (cocok dengan metode langsung!). Latihan: identifikasi penyebab utama bila Q̇_unacc melonjak di atas 5%.</p>
  <h4>Batas Cakupan</h4><p>Persamaan detail ASME PTC 4 untuk abu dan karbon tak terbakar dirujuk ke standar aslinya.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunggulan diagnostik metode tidak langsung dibanding metode langsung.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih metode langsung dan tidak langsung berarti Hukum I gagal, padahal disebabkan rugi/galat tak terukur.</p>
  <p><strong>Sumber:</strong> ASME PTC 4-2013; Çengel, Boles, &amp; Kanoğlu (2019), Bab 5.4.</p>
  </details>

  <details>
  <summary><h3>C. Anatomi rugi cerobong (stack loss) dan pengaruh udara berlebih</h3></summary>
  <p><strong>Catatan:</strong> Membedah penyebab terbesar kehilangan energi ketel: gas buang bersuhu tinggi dan udara berlebih (excess air).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi kalor gas buang kering Q̇_dg = ṁ_dg c_{p,dg}(T_stack − T_amb).</p>
  <h4>Poin bahasan</h4><p>Mengapa udara berlebih menaikkan ṁ_dg; pengaruh T_stack terhadap stack loss; batas bawah T_stack akibat titik embun asam (acid dew point).</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi gas buang kering proporsional terhadap laju massa gas buang dan selisih temperatur cerobong terhadap udara ambien: Q̇_dg = ṁ_dg c_{p,dg}(T_stack − T_amb).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur T_stack, T_amb, dan kadar O_2 di cerobong. 2) Hitung Q̇_dg dari ṁ_dg c_{p,dg}(T_stack − T_amb). 3) Evaluasi penghematan energi per penurunan 20°C pada T_stack.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ṁ_dg = 6 kg/s, c_{p,dg} = 1,05 kJ/(kg·K), T_stack = 220°C, dan T_amb = 30°C → Q̇_dg = 6 × 1,05 × 190 = 1197 kW. Menurunkan T_stack ke 180°C (lewat economizer!) menghemat 6 × 1,05 × 40 = 252 kW! Latihan: jelaskan bahaya korosi jika T_stack diturunkan di bawah titik embun asam sulfur (~130–140°C untuk bahan bakar bersulfur).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kurva titik embun asam H_2SO_4 secara kimiawi.</p>
  <h4>Keterkaitan</h4><p>Menautkan langsung Hukum I ke peluang penghematan energi industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan udara berlebih hingga 0% tanpa menyadari risiko terbentuknya karbon monoksida (CO) dan ledakan tungku.</p>
  <p><strong>Sumber:</strong> ASME PTC 4-2013; Moran dkk. (2018), Bab 13.3.</p>
  </details>

  <details>
  <summary><h3>D. Pemulihan panas gas buang dengan economizer dan air preheater</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dua penukar kalor hilir ketel yang menangkap kembali sebagian stack loss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan temperatur air umpan pada economizer dengan neraca energi penukar kalor.</p>
  <h4>Poin bahasan</h4><p>Economizer (gas buang → air umpan ketel); air preheater (gas buang → udara pembakaran); peningkatan efisiensi ketel ~1% setiap penurunan ~20°C T_stack.</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca energi economizer: ṁ_dg c_{p,dg}(T_{g,1} − T_{g,2}) = ṁ_fw c_{p,w}(T_{fw,2} − T_{fw,1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung energi panas yang dilepas gas buang. 2) Bagi oleh ṁ_fw c_{p,w} untuk memperoleh kenaikan suhu air umpan. 3) Cek agar air tidak mendidih dini di dalam economizer biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemulihan 252 kW dari contoh 17C dipakai memanaskan ṁ_fw = 3 kg/s air umpan (c_p = 4,18 kJ/kg·K) → ΔT_fw = 252/(3 × 4,18) = 20,1°C! Latihan: hitung persen penghematan bahan bakar relatif bila beban ketel semula 8400 kW.</p>
  <h4>Batas Cakupan</h4><p>Desain sirip tabung economizer terhadap fouling jelaga berada di Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 13B (penukar kalor) dengan Bab 17C (rugi cerobong).</p>
  <h4>Kesalahan umum</h4><p>Menghitung economizer tanpa mengecek apakah suhu keluar gas masih aman di atas titik embun.</p>
  <p><strong>Sumber:</strong> ASME PTC 4-2013; Çengel, Boles, &amp; Kanoğlu (2019), Bab 10.2.</p>
  </details>

  <details>
  <summary><h3>E. Rugi radiasi, konveksi selubung, dan blowdown ketel</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan komponen rugi kecil namun persisten pada audit energi ketel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju rugi energi blowdown Q̇_bd = ṁ_bd(h_f,boiler − h_fw) dari air ketel bertekanan.</p>
  <h4>Poin bahasan</h4><p>Tujuan blowdown (menjaga kadar padatan terlarut/TDS agar tidak berkerak); perbedaan rugi radiasi persentase pada beban penuh vs beban sebagian.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi energi blowdown adalah Q̇_bd = ṁ_bd(h_{f,boiler} − h_{fw}) (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan laju blowdown ṁ_bd sebagai persen dari aliran uap. 2) Ambil entalpi cairan jenuh pada tekanan drum h_{f,boiler}. 3) Kurangkan entalpi air umpan h_fw dan kalikan ṁ_bd.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada laju blowdown 0,10 kg/s dari ketel dengan h_f = 900 kJ/kg dan h_fw = 200 kJ/kg, rugi blowdown adalah Q̇_bd = 0,10 × 700 = 70 kW. Latihan: sebutkan mengapa pemasangan flash tank dapat memulihkan sebagian rugi blowdown tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kimia pengolahan air ketel (softener, RO) di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh komponen audit energi Bab 17 sebelum memasuki kajian kasus penuh Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira blowdown hanya membuang air dingin sehingga mengabaikan entalpi jenuh drum yang tinggi.</p>
  <p><strong>Sumber:</strong> ASME PTC 4-2013; Moran dkk. (2018), Bab 4.3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Neraca Energi Lengkap Pembangkit Uap Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh alat ukur, konvensi tanda, SFEE, dan hukum proses siklik Buku 61 ke dalam satu kajian kasus lengkap pembangkit daya uap empat komponen (pompa, ketel, turbin, kondensor).</p>

  <details>
  <summary><h3>A. Skema siklus empat komponen dan penetapan titik keadaan</h3></summary>
  <p><strong>Catatan:</strong> Menggambar diagram alir lengkap pembangkit uap dan menetapkan empat batas volume kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan titik keadaan 1–4 serta menuliskan asumsi operasi tunak untuk ṁ = 10 kg/s.</p>
  <h4>Poin bahasan</h4><p>Titik 1: keluar kondensor/masuk pompa (h_1 = 192 kJ/kg); Titik 2: keluar pompa/masuk ketel (h_2 = 200 kJ/kg); Titik 3: keluar ketel/masuk turbin (h_3 = 3200 kJ/kg); Titik 4: keluar turbin/masuk kondensor (h_4 = 2300 kJ/kg).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada operasi tunak tertutup, laju massa uap konstan di seluruh komponen: ṁ_1 = ṁ_2 = ṁ_3 = ṁ_4 = 10 kg/s; rugi pipa dan Δke, Δpe diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar skema loop tertutup 1→2→3→4→1. 2) Beri panah Ẇ_p,in, Q̇_in, Ẇ_t,out, dan Q̇_out tepat pada batas tiap alat. 3) Verifikasi seluruh nilai h dalam kJ/kg dari satu referensi tabel yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: data titik keadaan konsisten dengan kondisi tekanan kondensor rendah (~10 kPa) dan tekanan ketel menengah (~8 MPa) tanpa melanggar batas metalurgi Bab 16C. Latihan: gambar batas sistem global yang melingkupi seluruh pembangkit sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan efisiensi isentropik Carnot atau entropi per titik (ranah Buku 62).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 1B, Bab 5D, Bab 8C, dan Bab 9D dalam satu studi kasus.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nomor titik keadaan antara keluar kondensor dan masuk ketel.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 10.2; Moran dkk. (2018), Bab 8.2.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan spesifik dan laju daya pada tiap komponen</h3></summary>
  <p><strong>Catatan:</strong> Mengeksekusi SFEE pada pompa, ketel, turbin, dan kondensor satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung w_p,in, q_in, w_t,out, q_out dalam kJ/kg serta laju dayanya dalam kW (untuk ṁ = 10 kg/s).</p>
  <h4>Poin bahasan</h4><p>Pompa: w_p = h_2 − h_1; Ketel: q_in = h_3 − h_2; Turbin: w_t = h_3 − h_4; Kondensor: q_out = h_4 − h_1.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua persamaan merupakan bentuk spesifik dari SFEE adiabatik (pompa/turbin) dan tanpa poros (ketel/kondensor).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung selisih entalpi tiap alat. 2) Kalikan dengan ṁ = 10 kg/s untuk mendapatkan kW. 3) Verifikasi tanda positif pada arah panah fisik yang diasumsikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: w_p,in = 200 − 192 = 8,0 kJ/kg (Ẇ_p = 80 kW); q_in = 3200 − 200 = 3000,0 kJ/kg (Q̇_in = 30.000 kW); w_t,out = 3200 − 2300 = 900,0 kJ/kg (Ẇ_t = 9000 kW); q_out = 2300 − 192 = 2108,0 kJ/kg (Q̇_out = 21.080 kW). Latihan: hitung back work ratio r_bw = Ẇ_p / Ẇ_t (jawab: 0,89%!).</p>
  <h4>Batas Cakupan</h4><p>Jika efisiensi pompa η_p = 80% diperhitungkan, daya poros pompa naik menjadi 100 kW.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 11A, 11D, dan 13C secara bersama-sama.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan h_3 − h_1 alih-alih h_3 − h_2 saat menghitung kalor masuk ketel.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 10.2; Moran dkk. (2018), Bab 8.2.</p>
  </details>

  <details>
  <summary><h3>C. Uji penutupan neraca energi global siklus (Q_net = W_net)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keakuratan seluruh perhitungan menggunakan identitas siklus tertutup Hukum I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara numerik bahwa Ẇ_net = Q̇_net dan menghitung efisiensi termal siklus η_th.</p>
  <h4>Poin bahasan</h4><p>Ẇ_net = Ẇ_t − Ẇ_p; Q̇_net = Q̇_in − Q̇_out; η_th = Ẇ_net / Q̇_in.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum I siklus wajib menutup tepat dengan residu nol: Ẇ_t − Ẇ_p = Q̇_in − Q̇_out.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung w_net = w_t − w_p. 2) Hitung q_net = q_in − q_out. 3) Cek residu |w_net − q_net| = 0. 4) Hitung η_th = (w_net / q_in) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: w_net = 900,0 − 8,0 = 892,0 kJ/kg (Ẇ_net = 8920 kW); q_net = 3000,0 − 2108,0 = 892,0 kJ/kg (Q̇_net = 8920 kW) → residu = 0,00 kW! Efisiensi termal siklus η_th = 892,0 / 3000,0 = 29,73%. Latihan: hitung ulang η_th bila daya pompa meningkat menjadi 100 kW akibat η_p = 80%.</p>
  <h4>Batas Cakupan</h4><p>Peningkatan η_th melalui analisis eksergi/Carnot dibahas pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran penuh kembali ke Hukum I siklik Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung η_th = Ẇ_t / Q̇_in tanpa mengurangkan daya pompa Ẇ_p.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 10.2; Borgnakke &amp; Sonntag (2019), Bab 9.2.</p>
  </details>

  <details>
  <summary><h3>D. Analisis sensitivitas rugi ketel terhadap efisiensi keseluruhan pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan efisiensi siklus uap (Bab 18C) dengan efisiensi ketel uap (Bab 17B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya listrik bersih terhadap masukan energi bahan bakar total saat efisiensi ketel η_boiler = 84%.</p>
  <h4>Poin bahasan</h4><p>Rantai efisiensi η_overall = η_boiler × η_cycle × η_gen; pelacakan ke mana perginya setiap 100 MW energi bahan bakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan η_boiler = 0,84 dan η_cycle = 0,2973, efisiensi pembangkit sebelum rugi generator adalah η_plant = 0,84 × 0,2973 = 24,97%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung Q̇_fuel = Q̇_in / η_boiler. 2) Hitung rugi ketel Q̇_fuel − Q̇_in. 3) Tentukan η_overall = Ẇ_net / Q̇_fuel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: untuk memasok Q̇_in = 30.000 kW ke uap pada η_boiler = 84%, dibutuhkan energi bahan bakar Q̇_fuel = 30.000 / 0,84 = 35.714 kW! Rugi cerobong/selubung ketel = 5714 kW, buangan kondensor = 21.080 kW, daya bersih = 8920 kW. Cek total: 5714 + 21.080 + 8920 = 35.714 kW! Latihan: hitung tambahan daya bersih bila η_boiler naik menjadi 88%.</p>
  <h4>Batas Cakupan</h4><p>Rugi generator listrik dan transformator gardu berada pada bidang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara utuh audit ketel Bab 17 dengan siklus daya Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Menyebut efisiensi siklus 29,73% sebagai efisiensi bahan-bakar-ke-listrik tanpa mengalikan efisiensi ketel.</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 10.2; ASME PTC 4-2013.</p>
  </details>

  <details>
  <summary><h3>E. Penyusunan ringkasan laporan neraca energi dan rekomendasi teknik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil analisis teknis dalam format laporan ringkas yang siap dibaca manajer teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel neraca energi akhir beserta dua prioritas perbaikan efisiensi yang berlandaskan data.</p>
  <h4>Poin bahasan</h4><p>Tabel rekapitulasi daya masuk–keluar–rugi (kW &amp; %); diagram alir energi (Sankey konseptual); rekomendasi prioritas (penurunan stack loss vs optimasi vakum kondensor).</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan neraca energi rekayasa yang sah wajib mencantumkan basis satuan, konvensi tanda, asumsi, pita ketidakpastian, dan uji penutupan residu nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ringkas hasil dalam satu tabel MW/% berbasis Q̇_fuel = 100%. 2) Tandai pos rugi terbesar (kondensor 59,0% dan ketel 16,0%). 3) Nyatakan batas Hukum II secara singkat sebagai pengantar ke Buku 62.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh rekapitulasi pembangkit: dari Q̇_fuel = 35,71 MW (100%), daya poros bersih = 8,92 MW (25,0%), rugi ketel/cerobong = 5,71 MW (16,0%), dan kalor buangan kondensor = 21,08 MW (59,0%). Rekomendasi utama berbasis Hukum I: pasang economizer untuk menekan rugi cerobong 16%, dan kaji kogenerasi (CHP) untuk memanfaatkan panas buangan kondensor! Latihan: tulis rekomendasi singkat 3 kalimat untuk manajer pabrik.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian 18 bab Buku 61 dan menyerahkan kajian entropi serta batas Carnot kepada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Menjadi sintesis puncak seluruh isi Buku 61.</p>
  <h4>Kesalahan umum</h4><p>Menyarankan 'hapus seluruh pembuangan kalor kondensor agar efisiensi 100%' tanpa menyadari larangan Hukum II (Buku 62).</p>
  <p><strong>Sumber:</strong> Çengel, Boles, &amp; Kanoğlu (2019), Bab 10.2; Moran dkk. (2018), Bab 8.2.</p>
  </details>

</details>
