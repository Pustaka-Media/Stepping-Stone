<h1>Dingin yang Efisien: EER, COP, dan Biaya Operasi</h1>

<h2>Daftar Bab Buku 59</h2>

<p><strong>Batas Cakupan:</strong> Efisiensi dan ekonomi sistem pendingin: metrik efisiensi musiman (SEER/SCOP/CSPF/IPLV/NPLV) — definisi COP siklus dasar dibahas di Buku 49 dan 68 (Konversi Energi dan Termofluida), di sini fokus pada metrik musiman, degradasi lapangan, dan biaya operasi; perbandingan beban penuh (full-load) terhadap beban parsial (part-load); pengaruh koil evaporator/kondensor kotor, kurang isi refrigeran (undercharge), dan kebocoran duct; pemeliharaan rutin (pembersihan koil, filter, sabuk); analisis biaya operasi (kWh dan Rp/tahun); pengantar labelisasi energi (Permen ESDM No. 14 Tahun 2021 / tanda bintang CSPF dan ENERGY STAR); perhitungan masa pengembalian (payback) penggantian unit lama; serta dampak emisi siklus hidup melalui metode TEWI. Buku ini TIDAK membahas protokol pengujian laboratorium penuh dan sertifikasi internasional, audit energi serta manajemen energi bangunan/pabrik secara menyeluruh (rumpun Manajemen Energi dan Utilitas Pabrik), analisis kelayakan investasi aset korporat mendalam (rumpun Manajemen Aset dan Rekayasa Pabrik), maupun struktur tarif listrik industri yang kompleks.</p>

<details>
<summary><h2>Bab 1: Konversi Metrik Efisiensi: COP, EER, dan kW/TR</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menyatukan bahasa metrik efisiensi instan dari berbagai katalog pabrikan (SI dan IP) agar pembaca dapat membandingkan chiller dan unit split secara adil sebelum memasuki metrik musiman.</p>

  <details>
  <summary><h3>A. Posisi Metrik Efisiensi dalam Rantai Termodinamika dan Ekonomi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1A berfokus pada posisi metrik efisiensi dalam rantai termodinamika dan ekonomi dalam kerangka konversi metrik efisiensi: cop, eer, dan kw/tr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan kinerja instan unit pendingin dengan biaya listrik tahunan dan batas cakupan seri.</p>
  <h4>Poin bahasan</h4><p>Perbedaan COP siklus ideal (Buku 49/68) dengan COP unit nyata; komponen daya listrik total (kompresor, kipas, pompa); hierarki metrik instan vs musiman; pengaruh iklim tropis terhadap beban aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>COP (W/W) = efisiensi sistem tanpa dimensi; EER_IP (BTU/(W·h)) = rasio kapasitas BTU/h terhadap daya W; kW/TR = daya listrik per ton refrigerasi (1 TR = 3,51685 kW); rujukan Stoecker &amp; Jones (1982).</p>
  <h4>Rumus &amp; prosedur</h4><p>EER_IP = 3,41214 × COP; kW/TR = 3,51685 / COP = 12,0 / EER_IP; langkah 1) identifikasi batas sistem, 2) samakan satuan SI, 3) hitung metrik padanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller berlabel COP = 5,50 setara dengan EER_IP = 18,77 BTU/(W·h) dan kW/TR = 0,639. Latihan: konversikan AC split standar COP = 3,20 dan inverter COP = 4,60 ke EER_IP dan kW/TR (kunci: 10,92 / 1,099 dan 15,70 / 0,765).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi siklus Carnot maupun siklus kompresi uap dasar dari Buku 49 dan Buku 68.</p>
  <h4>Keterkaitan</h4><p>Prasyarat dari Buku 49 dan 68; mengantar langsung ke subbab 1B tentang batasan titik peringkat nominal.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan EER katalog IP langsung dengan COP katalog SI tanpa faktor konversi 3,41214.</p>
  </details>

  <details>
  <summary><h3>B. Konversi Cepat antara Satuan SI dan Satuan Imperial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1B berfokus pada konversi cepat antara satuan si dan satuan imperial dalam kerangka konversi metrik efisiensi: cop, eer, dan kw/tr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan galat perbandingan katalog antar-merek akibat perbedaan sistem satuan.</p>
  <h4>Poin bahasan</h4><p>Faktor konversi 1 BTU/h = 0,293071 W; 1 TR = 12.000 BTU/h = 3,51685 kW; 1 PK pasar AC Indonesia (≈ 9.000 BTU/h); konsistensi titik uji suhu udara.</p>
  <h4>Definisi &amp; notasi</h4><p>PK = sebutan daya komersial kapasitas pendinginan di Indonesia; BTU/h = satuan laju kalor IP; W_th vs W_el = daya termal vs daya listrik; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_kW = Q_BTUh / 3.412,14; P_el = Q_kW / COP; langkah 1) ekstrak kapasitas termal, 2) konversi ke kW, 3) verifikasi daya listrik terpasang pada pelat nama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: AC 2 PK berkapasitas 18.000 BTU/h = 5,275 kW termal; pada COP = 3,20 kebutuhan daya listrik = 1,65 kW. Latihan: hitung kebutuhan daya unit 12.000 BTU/h pada EER 11,5 BTU/(W·h) (kunci: 1,04 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian ruang kalorimetri ISO 5151 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab 1A; menjadi fondasi konversi kapasitas untuk Bab 2 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 1 PK pada AC split selalu berarti konsumsi daya listrik motor tepat 746 W.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Daya Bantu (Parasitic Power) pada COP Sistem</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1C berfokus pada dampak daya bantu (parasitic power) pada cop sistem dalam kerangka konversi metrik efisiensi: cop, eer, dan kw/tr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan COP kompresor dari COP sistem total yang memasukkan kipas, pompa, dan menara pendingin.</p>
  <h4>Poin bahasan</h4><p>Konsumsi daya pompa air dingin (CHWP), pompa air kondensor (CWP), dan kipas menara pendingin; porsi beban bantu terhadap total daya pabrik pendingin; efisiensi motor dan VFD.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_komp = Q_e / W_komp; COP_sis = Q_e / (W_komp + W_CHWP + W_CWP + W_fan); kW/TR_plant = efisiensi menyeluruh pabrik; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>W_total = W_komp + ΣW_aux; COP_sis = Q_e / W_total; langkah 1) inventarisasi seluruh beban listrik pendinginan, 2) jumlahkan pada kondisi beban yang sama, 3) bandingkan COP_komp vs COP_sis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller 500 TR (1.758,4 kW) dengan W_komp = 320 kW (COP 5,50) dan daya bantu total 110 kW memiliki W_total = 430 kW sehingga COP_sis = 4,09 (0,860 kW/TR). Latihan: hitung penurunan COP_sis bila daya bantu naik menjadi 140 kW (kunci: 3,82).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang kurva pompa hidrolik maupun perpipaan air dingin secara rinci.</p>
  <h4>Keterkaitan</h4><p>Memperdalam subbab 1A; dipakai ulang pada audit biaya operasi pabrik chiller di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim efisiensi pabrik pendingin 0,60 kW/TR hanya dari brosur chiller tanpa memasukkan daya pompa dan menara pendingin.</p>
  </details>

  <details>
  <summary><h3>D. Kondisi Peringkat Standar vs Kondisi Iklim Tropis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1D berfokus pada kondisi peringkat standar vs kondisi iklim tropis dalam kerangka konversi metrik efisiensi: cop, eer, dan kw/tr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa angka EER/COP pada brosur berbeda jauh dari kinerja lapangan Indonesia.</p>
  <h4>Poin bahasan</h4><p>Suhu bola kering luar ruang standar (35 °C) dan suhu air dingin (6,7/12,2 °C); dampak kelembapan tinggi pada beban laten; kenaikan suhu kondensasi saat siang hari tropis.</p>
  <h4>Definisi &amp; notasi</h4><p>T_db = suhu bola kering (°C); T_wb = suhu bola basah (°C); SHR = rasio kalor sensibel terhadap total; LWT/EWT = suhu air keluar/masuk; rujukan McQuiston et al. (2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔCOP/ΔT_c ≈ −2% hingga −3% per +1 K kenaikan suhu kondensasi; langkah 1) catat suhu uji pabrikan, 2) bandingkan dengan desain lokal, 3) terapkan faktor koreksi kondisi kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan suhu kondensasi +6 K akibat cuaca panas dan koil kotor menurunkan COP dari 5,50 ke sekitar 4,78 (+15% daya listrik). Latihan: estimasi daya tambahan pada unit 100 kW saat suhu kondensasi naik 6 K (kunci: +15,0 kW menjadi 115,0 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas psikrometri udara lembap secara mendalam (lihat Buku 51).</p>
  <h4>Keterkaitan</h4><p>Menjembatani metrik instan Bab 1 ke kebutuhan metrik musiman pada Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka EER uji T1 (35 °C) secara kaku untuk memproyeksikan biaya listrik bangunan pantai lembap.</p>
  </details>

  <details>
  <summary><h3>E. Membaca Lembar Spesifikasi Pabrikan Secara Kritis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1E berfokus pada membaca lembar spesifikasi pabrikan secara kritis dalam kerangka konversi metrik efisiensi: cop, eer, dan kw/tr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali celah informasi umum pada katalog AC dan chiller sebelum mengambil keputusan pengadaan.</p>
  <h4>Poin bahasan</h4><p>Daftar parameter wajib: kapasitas sensibel/total, daya input maksimum, kondisi suhu referensi, tingkat beban uji, dan jenis refrigeran; perbedaan peringkat AHRI, Eurovent, dan ISO.</p>
  <h4>Definisi &amp; notasi</h4><p>P_rated = daya terukur kondisi nominal (kW); MCA/MOCP = batas arus listrik; GWP = potensi pemanasan global; rujukan Silberstein et al. (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist 4 langkah: 1) cocokkan kapasitas total dan sensibel, 2) verifikasi standar uji tertulis, 3) cek daya bantu tercakup/tidak, 4) hitung ulang kW/TR dan COP secara mandiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua katalog menulis 100 TR namun satu menggunakan EWT kondensor 29,4 °C dan lainnya 32,2 °C sehingga tidak dapat dibandingkan langsung. Latihan: susun tabel koreksi untuk dua unit AC 2 PK dengan referensi suhu berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian sertifikasi laboratorium pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan menjadi dasar verifikasi data sebelum masuk ke metrik musiman Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih unit semata berdasarkan angka COP tertinggi tanpa memeriksa syarat suhu kondensor dan evaporasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Efisiensi Musiman: SEER, SCOP, dan CSPF</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggeser fokus dari satu titik beban penuh ke kinerja terintegrasi sepanjang musim operasi dengan mengacu pada kerangka ISO 16358-1 dan metrik musiman internasional.</p>

  <details>
  <summary><h3>A. Mengapa Efisiensi Satu Titik Gagal Mewakili Operasi Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2A berfokus pada mengapa efisiensi satu titik gagal mewakili operasi tahunan dalam kerangka efisiensi musiman: seer, scop, dan cspf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ketidaksesuaian antara peringkat beban penuh dan jam kerja aktual pada suhu parsial.</p>
  <h4>Poin bahasan</h4><p>Distribusi jam suhu luar ruang (temperature bin); proporsi kecil operasi 100% beban; dampak siklus hidup-mati (on/off cycling) pada AC non-inverter; keunggulan modulasi inverter.</p>
  <h4>Definisi &amp; notasi</h4><p>n_j = jumlah jam pada bin suhu t_j (h); L_c(t_j) = beban pendinginan gedung pada t_j (W); EER(t_j) = efisiensi instan bin-j; rujukan ISO 16358-1 (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>CSPF = CSTL / CSEC = Σ[L_c(t_j)·n_j] / Σ[P_el(t_j)·n_j]; langkah 1) susun bin suhu, 2) hitung beban tiap bin, 3) jumlahkan kalor dan energi tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: AC 2 PK beroperasi 2.400 jam/tahun pada beban rata-rata 70% menghasilkan total pendinginan 8.862 kWh_th; unit CSPF 5,4 hanya memakai 1.641,1 kWh listrik vs unit CSPF 3,1 sebesar 2.858,7 kWh. Latihan: hitung penghematan energi bila CSPF naik dari 3,1 ke 4,5 (kunci: 889,4 kWh/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tabel koefisien bin iklim global untuk seluruh zona subtropis.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari batasan Bab 1D; mengantar ke struktur ISO 16358-1 pada subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan beban tahunan langsung dengan EER 100% beban untuk AC inverter.</p>
  </details>

  <details>
  <summary><h3>B. Struktur Perhitungan CSPF Menurut ISO 16358-1</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2B berfokus pada struktur perhitungan cspf menurut iso 16358-1 dalam kerangka efisiensi musiman: seer, scop, dan cspf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan parameter utama CSPF yang menjadi basis pelabelan efisiensi AC di ASEAN dan Indonesia.</p>
  <h4>Poin bahasan</h4><p>Definisi CSTL, CSEC, dan faktor degradasi siklik C_D; titik uji penuh T1 (35 °C) dan beban setengah (50%); perbedaan perlakuan unit kapasitas tetap vs variabel (inverter).</p>
  <h4>Definisi &amp; notasi</h4><p>CSTL = Cooling Seasonal Total Load (Wh); CSEC = Cooling Seasonal Energy Consumption (Wh); C_D = koefisien degradasi siklik (default 0,25 pada unit tetap); rujukan ISO 16358-1 (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>PLF = 1 − C_D·(1 − X); EER_cyk = EER_kont × PLF; langkah 1) tentukan tipe kompresor, 2) hitung faktor beban parsial X, 3) integrasikan tiap bin suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit kapasitas tetap dengan C_D = 0,25 pada faktor beban X = 0,40 mengalami PLF = 0,85, artinya efisiensi turun 15% akibat siklus hidup-mati. Latihan: hitung PLF pada X = 0,60 dengan C_D = 0,25 (kunci: 0,90).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kerangka hitung rekayasa, bukan SOP akreditasi laboratorium uji ISO 16358.</p>
  <h4>Keterkaitan</h4><p>Meneruskan subbab 2A; dipakai pada pembahasan label bintang energi Indonesia di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koefisien degradasi siklik C_D sehingga kinerja AC non-inverter tampak terlalu optimistis.</p>
  </details>

  <details>
  <summary><h3>C. SEER, SEER2, dan SCOP pada Pasar Amerika Utara dan Eropa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2C berfokus pada seer, seer2, dan scop pada pasar amerika utara dan eropa dalam kerangka efisiensi musiman: seer, scop, dan cspf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan metrik musiman internasional agar pembaca tidak mencampuradukkan angka katalog lintas wilayah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan satuan SEER/SEER2 (BTU/(W·h)) dan CSPF/SCOP (W/W); perubahan tekanan statis uji pada SEER2; konteks pompa kalor pemanasan pada SCOP (ISO 16358-2).</p>
  <h4>Definisi &amp; notasi</h4><p>SEER = Seasonal Energy Efficiency Ratio (BTU/(W·h)); SCOP = Seasonal Coefficient of Performance (W/W); rujukan ASHRAE (2021) dan ISO 16358-3 (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi pendekatan: SEER ≈ 3,412 × CSPF (dengan catatan perbedaan distribusi bin suhu iklim); langkah 1) identifikasi standar asal, 2) konversi satuan hanya untuk estimasi kasar, 3) jangan menggabungkan data lintas iklim tanpa koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit berlabel CSPF 5,4 (W/W) secara dimensional setara ≈ 18,4 BTU/(W·h), namun nilai SEER2 resminya dapat berbeda akibat profil suhu dan tekanan statis saluran. Latihan: bandingkan secara kritis AC Eropa SCOP 4,2 dengan AC tropis CSPF 4,8.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas regulasi bangunan Eropa EN 14825 secara pasal per pasal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab 2B dengan peta perbandingan metrik global.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus konversi 3,412 secara mutlak untuk mengubah angka SEER AS menjadi nilai label bintang ESDM.</p>
  </details>

  <details>
  <summary><h3>D. Mengapa Inverter Unggul pada Metrik Musiman</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2D berfokus pada mengapa inverter unggul pada metrik musiman dalam kerangka efisiensi musiman: seer, scop, dan cspf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan modulasi frekuensi kompresor dengan efisiensi beban parsial dan berkurangnya kerugian siklik.</p>
  <h4>Poin bahasan</h4><p>Penurunan rasio tekanan kondensasi-evaporasi saat beban turun; luas koil relatif yang lebih besar terhadap laju aliran refrigeran; eliminasi arus kejut start-stop.</p>
  <h4>Definisi &amp; notasi</h4><p>f_VFD = frekuensi kerja motor (Hz); η_inv = efisiensi rangkaian daya inverter; Q_min/Q_half/Q_full = titik kapasitas uji; rujukan ISO 16358-1 (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada rentang 40%–70% beban, inverter mempertahankan operasi kontinu tanpa rugi start-stop; langkah 1) plot kurva COP vs rasio beban, 2) identifikasi zona efisiensi puncak, 3) sesuaikan kapasitas terpasang agar bekerja di zona tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang kelas dengan beban rata-rata 55% lebih diuntungkan oleh AC inverter CSPF 5,4 (1.641,1 kWh/tahun) dibanding unit tetap CSPF 3,1 (2.858,7 kWh/tahun) — hemat 42,6%. Latihan: jelaskan kapan keunggulan inverter mengecil (misalnya ruang server beban konstan 95%–100%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi elektronika daya PWM maupun kontrol motor BLDC (di luar seri).</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan pemilihan unit di Bab 5 dan analisis payback di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang AC inverter berkapasitas sangat kebesaran sehingga tetap sering mengalami siklus mati-hidup di bawah kapasitas minimumnya.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan CSPF pada Bangunan Komersial Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2E berfokus pada keterbatasan cspf pada bangunan komersial kompleks dalam kerangka efisiensi musiman: seer, scop, dan cspf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas penerapan CSPF sebagai metrik perbandingan alat, bukan prediksi tagihan listrik absolut.</p>
  <h4>Poin bahasan</h4><p>Pengaruh pola hunian, ventilasi udara segar, radiasi surya kaca, dan kebiasaan set-point penghuni; selisih antara model bin standar dan data meteran kWh aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>TCSPF = Total CSPF yang memasukkan daya siaga (standby); E_siaga = konsumsi mode tidak aktif (Wh); rujukan ISO 16358-3 (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan CSPF dua kandidat untuk menyaring alat, lalu lakukan simulasi beban lokal untuk proyeksi tagihan; langkah 1) verifikasi profil jam operasi, 2) tambahkan beban energi kipas bantu, 3) beri margin ketidakpastian 10%–15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengguna menyetel suhu ruang 18 °C pada bangunan tanpa isolasi dapat membuat konsumsi listrik nyata melampaui estimasi label CSPF hingga 30%–40%. Latihan: sebutkan 3 variabel operasional gedung yang tidak tercakup pada label CSPF.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan simulasi energi gedung dinamis (EnergyPlus/IESVE).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka transisi menuju metrik chiller AHRI 550/590 pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan penghematan tagihan listrik tepat sama dengan persentase kenaikan angka CSPF brosur.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: IPLV dan NPLV untuk Sistem Chiller (AHRI 550/590)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas tuntas metrik beban parsial standar AHRI 550/590 untuk chiller komersial dan industri, termasuk cara menghitung bobot aritmetika vs harmonik dan batas pemakaiannya pada pabrik multi-chiller.</p>

  <details>
  <summary><h3>A. Arti Fisik dan Asal Pembobotan IPLV</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3A berfokus pada arti fisik dan asal pembobotan iplv dalam kerangka iplv dan nplv untuk sistem chiller (ahri 550/590).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami distribusi waktu beban 100%, 75%, 50%, dan 25% pada rumus IPLV.</p>
  <h4>Poin bahasan</h4><p>Koefisien bobot 0,01 (100%), 0,42 (75%), 0,45 (50%), dan 0,12 (25%); asumsi chiller tunggal berpendingin air dengan LWT 6,7 °C (44 °F) dan penurunan suhu air kondensor sesuai suhu bola basah.</p>
  <h4>Definisi &amp; notasi</h4><p>A, B, C, D = efisiensi pada titik beban 100%, 75%, 50%, dan 25%; IPLV = Integrated Part Load Value; rujukan AHRI 550/590 (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila A, B, C, D dalam COP atau EER: IPLV = 0,01A + 0,42B + 0,45C + 0,12D. Bila dalam kW/TR (rata-rata harmonik): 1/IPLV = 0,01/A + 0,42/B + 0,45/C + 0,12/D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller A (fixed-speed screw) dengan titik COP (5,4; 5,8; 5,2; 4,1) memiliki IPLV = 5,32 (0,661 kW/TR). Latihan: hitung IPLV untuk Chiller B (VFD centrifugal) dengan COP (5,6; 7,2; 8,8; 7,5) (kunci: 7,94 COP atau 0,443 kW/TR).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas prosedur uji witness laboratorium AHRI secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mengadaptasi prinsip musiman Bab 2 ke skala chiller sentral.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata aritmetika langsung pada angka kW/TR (sehingga menghasilkan nilai IPLV yang keliru).</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan Verifikasi IPLV vs NPLV</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3B berfokus pada perbedaan verifikasi iplv vs nplv dalam kerangka iplv dan nplv untuk sistem chiller (ahri 550/590).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan IPLV standar harus diganti dengan NPLV untuk kondisi operasi lokasi proyek.</p>
  <h4>Poin bahasan</h4><p>Syarat kondisi standar IPLV vs parameter proyek non-standar (suhu air kondensor masuk EWT lebih tinggi di iklim tropis, LWT lebih rendah untuk proses pabrik, atau faktor fouling berbeda).</p>
  <h4>Definisi &amp; notasi</h4><p>NPLV = Non-Standard Part Load Value; EWT_c = suhu air kondensor masuk (°C); LWT_e = suhu air dingin keluar (°C); rujukan AHRI 550/590 (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pembobotan tetap identik (0,01/0,42/0,45/0,12), namun keempat titik uji (A–D) dievaluasi pada kondisi suhu lokal; langkah 1) tetapkan LWT dan EWT lokal, 2) minta kurva pabrikan pada titik tersebut, 3) hitung NPLV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik kimia memerlukan LWT = 4 °C dan air menara pendingin masuk 31 °C di Jakarta; menggunakan IPLV standar (6,7 °C / 29,4 °C) melebih-lebihkan efisiensi aktual chiller. Latihan: sebutkan dua parameter desain tropis yang memicu pemakaian NPLV.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci simulasi termal menara pendingin secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Memperluas subbab 3A untuk realitas operasi iklim tropis dan industri.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai IPLV katalog AS langsung untuk evaluasi tender chiller di Indonesia tanpa meminta nilai NPLV.</p>
  </details>

  <details>
  <summary><h3>C. Uji Konsistensi Harmonik antara kW/TR dan COP</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3C berfokus pada uji konsistensi harmonik antara kw/tr dan cop dalam kerangka iplv dan nplv untuk sistem chiller (ahri 550/590).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keakuratan data tender menggunakan konversi harmonik vs bobot aritmetika.</p>
  <h4>Poin bahasan</h4><p>Hubungan matematis terbalik antara COP dan kW/TR; pentingnya ketelitian 3 angka desimal pada kW/TR; deteksi salah ketik pada tabel submittal vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>η_harmonik = 1 / Σ(w_i / x_i); w_i = bobot beban (0,01; 0,42; 0,45; 0,12); rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ubah tiap titik kW/TR ke COP = 3,51685 / (kW/TR), 2) hitung IPLV dalam COP, 3) konversi balik ke kW/TR = 3,51685 / IPLV_COP dan cocokkan dengan klaim harmonik vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chiller B dengan kW/TR = (0,628; 0,488; 0,400; 0,469) menghasilkan IPLV harmonik = 0,443 kW/TR, persis cocok dengan 3,51685 / 7,94 = 0,443. Latihan: cek apakah tabel vendor yang mengklaim IPLV 0,41 kW/TR dari data tersebut valid atau keliru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi ketidakpastian alat ukur daya kelas 0,2.</p>
  <h4>Keterkaitan</h4><p>Menjamin integritas angka sebelum masuk ke proyeksi biaya listrik Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka IPLV kW/TR brosur vendor tanpa melakukan rekonsiliasi harmonik dari 4 titik beban.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan Chiller Fixed-Speed vs VFD pada Profil IPLV</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3D berfokus pada perbandingan chiller fixed-speed vs vfd pada profil iplv dalam kerangka iplv dan nplv untuk sistem chiller (ahri 550/590).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik mengapa VFD mendominasi bobot beban 50% dan 75%.</p>
  <h4>Poin bahasan</h4><p>Peran koefisien 0,42 (75%) dan 0,45 (50%) yang menyumbang 87% nilai IPLV; efek penurunan kecepatan impeller sentrifugal dan relief tekanan kondensor pada beban parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>P_fan/pump ∝ N^3 (hukum afinitas sebagai analogi); ΔP_lift = kenaikan tekanan jenuh kondensor terhadap evaporator; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pisahkan penghematan akibat beban parsial dan akibat air kondensor lebih dingin, 2) hitung selisih energi tahunan Chiller B vs A, 3) bandingkan dengan profil jam beban riil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk beban 500 TR (1.758,4 kW), 3.000 jam/tahun, faktor beban 0,65 (3.428.929 kWh_th/tahun), Chiller A (IPLV 5,32) menghabiskan 644.293 kWh/tahun sedangkan Chiller B (IPLV 7,94) hanya 431.855 kWh/tahun — hemat 212.438 kWh/tahun. Latihan: hitung selisih biaya pada tarif Rp1.500/kWh (kunci: Rp318.657.386/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas stabilitas lonjakan (surge) kompresor sentrifugal secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus kuantitatif utama yang dilanjutkan ke perhitungan payback di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan keunggulan VFD tetap sama besarnya pada pabrik proses yang selalu berjalan konstan 95%–100% beban.</p>
  </details>

  <details>
  <summary><h3>E. Penerapan IPLV/NPLV pada Pabrik Multi-Chiller</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3E berfokus pada penerapan iplv/nplv pada pabrik multi-chiller dalam kerangka iplv dan nplv untuk sistem chiller (ahri 550/590).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyesuaian logika pembobotan saat dua atau lebih chiller bekerja paralel atau bertingkat.</p>
  <h4>Poin bahasan</h4><p>Distribusi beban antar-chiller (sequencing/staging); efisiensi tinggi pada kombinasi satu chiller VFD dan satu fixed-speed; mengapa penjumlahan kW seluruh chiller dibagi TR total lebih akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>PLR_total = beban pabrik / kapasitas total; n_aktif = jumlah chiller beroperasi; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) susun matriks bin beban pabrik, 2) tentukan jadwal staging (1 vs 2 chiller aktif), 3) hitung kW/TR pabrik = ΣkW_aktif / ΣTR_aktif per bin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat beban pabrik 45% (450 TR dari dua chiller 500 TR), menyalakan 1 chiller pada 90% beban sering lebih efisien daripada 2 chiller masing-masing 45% beban bila pompa ikut berjalan ganda. Latihan: buat aturan staging sederhana untuk 3 chiller identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kendali PLC staging secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab 3A–3D dengan konteks sistem sentral nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai IPLV satu chiller tunggal untuk memodelkan pabrik tiga chiller tanpa memperhitungkan titik pindah (cut-in/cut-out) pompa.</p>
  </details>

  <details>
  <summary><h3>F. Batas Penerapan IPLV pada Evaluasi Tender</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3F berfokus pada batas penerapan iplv pada evaluasi tender dalam kerangka iplv dan nplv untuk sistem chiller (ahri 550/590).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan klausul evaluasi tender agar vendor tidak mengoptimalkan angka IPLV di atas kebutuhan riil.</p>
  <h4>Poin bahasan</h4><p>Risiko &#x27;gaming&#x27; titik 50% dan 75% yang mengorbankan kinerja beban penuh 100%; kewajiban melampirkan kurva penuh 100%–25% dan daya bantu; kesesuaian profil iklim gedung.</p>
  <h4>Definisi &amp; notasi</h4><p>kW_full = daya pada 100% beban (memengaruhi biaya beban puncak kVA/WBP); E_tot = total kWh tahunan; rujukan AHRI 550/590 (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: 1) buat profil jam beban spesifik proyek, 2) beri bobot kW beban puncak dan kWh tahunan, 3) verifikasi NPLV dan garansi deviasi performa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gedung rumah sakit beroperasi 8.760 jam/tahun dengan variasi beban sempit memerlukan bobot beban tinggi lebih besar daripada gedung perkantoran 5 hari kerja. Latihan: usulkan modifikasi bobot 100/75/50/25% untuk data center.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun dokumen hukum pengadaan (RFP) lengkap.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menyambung ke analisis profil full-load vs part-load pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan pemenang tender chiller hanya berdasarkan nilai IPLV tunggal tanpa memeriksa kapasitas dan daya puncak 100%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Operasi Beban Penuh vs Beban Parsial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanika perpindahan kalor dan daya kompresor ketika beban pendinginan berubah dari 100% hingga 20% sepanjang hari.</p>

  <details>
  <summary><h3>A. Profil Beban Harian dan Tahunan Bangunan vs Proses</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4A berfokus pada profil beban harian dan tahunan bangunan vs proses dalam kerangka operasi beban penuh vs beban parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kurva beban ruang komersial yang fluktuatif dari beban proses industri yang datar.</p>
  <h4>Poin bahasan</h4><p>Faktor beban (load factor) harian; puncak siang hari vs beban malam; perbedaan hotel, kantor, pusat perbelanjaan, dan gudang pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>LF = beban rata-rata / beban puncak; PLR = Part Load Ratio = Q_aktual / Q_nominal; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan beban per jam selama 24 jam, 2) klasifikasikan ke dalam bin 10% PLR, 3) hitung LF tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gedung perkantoran memiliki LF ≈ 0,55–0,65 dengan puncak singkat pukul 13.00–15.00, sedangkan ruang server memiliki LF ≈ 0,85–0,95. Latihan: hitung LF dari data beban 4 blok 6 jam: (40, 80, 90, 50) TR pada unit 100 TR (kunci: 0,65).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perhitungan beban pendinginan detail (CLTD/RTS) per elemen dinding.</p>
  <h4>Keterkaitan</h4><p>Memakai hasil Bab 3 dan mendasari pemilihan kapasitas di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitas desain puncak untuk menghitung jam operasi tahunan seolah sistem selalu bekerja 100%.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme Pengaturan Kapasitas (Capacity Control)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4B berfokus pada mekanisme pengaturan kapasitas (capacity control) dalam kerangka operasi beban penuh vs beban parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi metode pengaturan kapasitas pada beban parsial.</p>
  <h4>Poin bahasan</h4><p>Siklus hidup-mati (on/off), hot-gas bypass, slide valve pada kompresor sekrup, inlet guide vane (IGV) pada sentrifugal, dan VFD.</p>
  <h4>Definisi &amp; notasi</h4><p>HGBP = hot-gas bypass (membuang kerja kompresor); IGV = sudu pengarah masuk; VFD = Variable Frequency Drive; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan efisiensi parsial umumnya: VFD &gt; IGV/slide valve &gt; multi-step/on-off &gt; hot-gas bypass; langkah 1) identifikasi mekanisme kontrol, 2) cek daya listrik pada PLR 50% dan 25%, 3) tandai metode boros.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: metode hot-gas bypass pada PLR 50% masih mengonsumsi hampir 85%–95% daya beban penuh karena kompresor tetap memompa massa refrigeran tinggi. Latihan: jelaskan mengapa VFD mengurangi konsumsi daya jauh lebih tajam pada PLR 50%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendesain katup bypass maupun diagram kendali PID kompresor.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyebab fisik perbedaan kurva Chiller A vs B di Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hot-gas bypass sebagai metode utama pengaturan beban panjang alih-alih perlindungan anti-freeze jangka pendek.</p>
  </details>

  <details>
  <summary><h3>C. Kurva Part-Load Factor (PLF) dan Rasio Daya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4C berfokus pada kurva part-load factor (plf) dan rasio daya dalam kerangka operasi beban penuh vs beban parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan membangun kurva koreksi daya parsial EIR-f(PLR) yang lazim dipakai pada pemodelan energi.</p>
  <h4>Poin bahasan</h4><p>Bentuk parabola/kubik konsumsi daya terhadap PLR; titik efisiensi optimum (sweet spot) di sekitar 60%–80% beban untuk chiller sentrifugal; penalti daya pada beban sangat rendah (&lt;25%).</p>
  <h4>Definisi &amp; notasi</h4><p>EIR = Energy Input Ratio = 1/COP; f_PLR = fraksi daya listrik pada beban PLR tertentu; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_el(PLR) = P_full × [a + b·PLR + c·PLR^2]; langkah 1) ambil 4–5 titik kurva vendor, 2) periksa konsumsi tanpa beban (konstanta a), 3) plot COP vs PLR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit dengan konstanta daya tanpa beban a = 0,15 tetap mengonsumsi 15% daya penuh saat beban mendekati nol jika terus beroperasi. Latihan: bandingkan efisiensi relatif di PLR 25% untuk kurva a = 0,10 vs a = 0,25.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi regresi nonlinier perangkat lunak simulasi.</p>
  <h4>Keterkaitan</h4><p>Mendukung evaluasi strategi staging di subbab 3E dan analisis energi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan daya listrik selalu berbanding lurus 1:1 dengan persentase beban pendinginan.</p>
  </details>

  <details>
  <summary><h3>D. Dampak Oversizing terhadap Efisiensi dan Kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4D berfokus pada dampak oversizing terhadap efisiensi dan kelembapan dalam kerangka operasi beban penuh vs beban parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kerugian energi dan ketidaknyamanan akibat pemilihan kapasitas berlebih.</p>
  <h4>Poin bahasan</h4><p>Siklus pendek (short-cycling); penurunan waktu kontak koil dingin sehingga penghilangan kelembapan (dehumidifikasi) memburuk; kenaikan biaya modal awal.</p>
  <h4>Definisi &amp; notasi</h4><p>t_on = durasi nyala per siklus (menit); SHR_aktual = rasio sensibel aktual; rujukan McQuiston et al. (2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan kapasitas terpasang dengan beban puncak terukur, 2) hitung margin oversizing, 3) evaluasi efek kelembapan ruang dan rugi siklik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: AC 2 PK dipasang pada ruang berbeban 1 PK (oversizing 100%) akan sering mati-hidup sehingga RH ruang naik di atas 65% walau suhu terasa dingin. Latihan: usulkan dua langkah koreksi pada sistem yang sudah terlanjur kebesaran.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sistem dehumidifikasi desikan terpisah.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan efisiensi musiman Bab 2 dengan kualitas udara dalam ruang.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan &#x27;faktor aman&#x27; 30%–50% berulang kali di setiap tahap perhitungan beban sehingga unit menjadi jauh kebesaran.</p>
  </details>

  <details>
  <summary><h3>E. Efek Relief Suhu Air Kondensor pada Beban Parsial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4E berfokus pada efek relief suhu air kondensor pada beban parsial dalam kerangka operasi beban penuh vs beban parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kontribusi suhu lingkungan luar yang lebih rendah terhadap penurunan daya kompresor.</p>
  <h4>Poin bahasan</h4><p>Peningkatan efisiensi ganda saat beban turun dan suhu bola basah luar turun; batas minimum suhu air kondensor masuk untuk kestabilan ekspansi dan pelumasan.</p>
  <h4>Definisi &amp; notasi</h4><p>T_lift = T_cond − T_evap (K); EWT_min = batas minimum air masuk kondensor (°C); rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap penurunan 1 K pada suhu air kondensor masuk biasanya menghemat 2%–3% daya kompresor; langkah 1) cek batas EWT_min vendor, 2) kendalikan kipas menara pendingin berbasis pendekatan suhu (approach), 3) pantau kestabilan superheat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan EWT kondensor dari 30 °C ke 26 °C pada beban 60% dapat memangkas daya kompresor sekitar 8%–12% tanpa mengganti chiller. Latihan: hitung penghematan daya tahunan 10% pada beban kompresor 200 kW selama 2.500 jam (kunci: 50.000 kWh/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendalian kimia air menara pendingin maupun risiko Legionella.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan menjadi jembatan menuju degradasi koil dan pemeliharaan di Bab 6–9.</p>
  <h4>Kesalahan umum</h4><p>Menjaga suhu air kondensor tetap tinggi (mis. 32 °C) secara artifisial sepanjang tahun meskipun cuaca malam sudah sejuk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pengaruh Degradasi Lapangan: Koil Kondensor Kotor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis secara kuantitatif bagaimana fouling, debu, dan kerak pada kondensor menaikkan tekanan buang dan melonjakkan biaya listrik sistem pendingin.</p>

  <details>
  <summary><h3>A. Mekanisme Kenaikan Resistansi Termal pada Kondensor</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5A berfokus pada mekanisme kenaikan resistansi termal pada kondensor dalam kerangka pengaruh degradasi lapangan: koil kondensor kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara lapisan kotoran (fouling) dan kenaikan suhu kondensasi.</p>
  <h4>Poin bahasan</h4><p>Resistansi termal konduksi lapisan debu/kerak; penurunan koefisien perpindahan kalor keseluruhan U; penyempitan jalur aliran udara pada sirip (fin) kondensor berpendingin udara.</p>
  <h4>Definisi &amp; notasi</h4><p>R_f = faktor fouling (m^2·K/W); U_kotor = 1 / (1/U_bersih + R_f); ΔT_c = kenaikan suhu kondensasi (K); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_rej = U·A·LMTD; bila U turun akibat R_f, selisih suhu LMTD wajib naik agar kalor buangan tetap sama; langkah 1) ukur T_cond dan T_ambient, 2) hitung kondensor approach (T_cond − T_amb), 3) bandingkan dengan baseline bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kondensor bersih memiliki approach 8–10 K; penumpukan debu dan minyak menaikkan approach menjadi 15–18 K (+6–8 K kenaikan T_cond). Latihan: hitung kenaikan tekanan jenuh R410A saat suhu kondensasi naik dari 45 °C ke 51 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika kimia pembentukan kerak kalsium karbonat di air pendingin.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip T_lift pada Bab 4E ke skenario degradasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan koil hanya saat unit sudah memicu alarm high-pressure cut-out.</p>
  </details>

  <details>
  <summary><h3>B. Dampak Kenaikan Suhu Kondensasi terhadap Daya dan Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5B berfokus pada dampak kenaikan suhu kondensasi terhadap daya dan kapasitas dalam kerangka pengaruh degradasi lapangan: koil kondensor kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi penalti energi listrik akibat kenaikan tekanan buang kompresor.</p>
  <h4>Poin bahasan</h4><p>Peningkatan kerja kompresi spesifik Δh_comp; penurunan kapasitas refrigerasi akibat peningkatan kualitas uap setelah ekspansi; kenaikan rasio kompresi.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_kotor ≈ COP_bersih × (1 − k·ΔT_c); nilai k tipikal 0,025/K untuk kompresi uap; rujukan Stoecker &amp; Jones (1982).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan daya dasar P_base, 2) ukur kenaikan ΔT_c, 3) estimasi daya baru P_kotor = P_base × (1 + k·ΔT_c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit 100 kW dengan kenaikan suhu kondensasi ΔT_c = +6 K mengalami lonjakan daya sekitar +15% menjadi 115,0 kW (+15,0 kW beban tambahan). Latihan: hitung tambahan biaya listrik selama 2.500 jam pada tarif Rp1.500/kWh (kunci: Rp56.250.000/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kelelahan mekanis katup kompresor secara detail.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan indikator termal di subbab 5A dengan dampak finansial Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan kapasitas pendinginan yang terjadi bersamaan dengan lonjakan daya listrik.</p>
  </details>

  <details>
  <summary><h3>C. Fouling pada Kondensor Berpendingin Air (Shell-and-Tube)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5C berfokus pada fouling pada kondensor berpendingin air (shell-and-tube) dalam kerangka pengaruh degradasi lapangan: koil kondensor kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fouling kerak mineral dan biofilm pada chiller air dari debu pada AC split.</p>
  <h4>Poin bahasan</h4><p>Indikasi penurunan laju alir air pendingin vs kenaikan approach kondensor; peran kualitas air make-up dan blowdown; manfaat sikat otomatis (automatic tube brushing).</p>
  <h4>Definisi &amp; notasi</h4><p>R_f_air = resistansi fouling sisi air (m^2·K/W); ΔP_air = beda tekanan melintasi kondensor (kPa); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pantau approach = T_sat_cond − LWT_cond secara harian, 2) periksa ΔT_air dan ΔP_air, 3) jadwalkan pembersihan tabung bila approach naik &gt; 1,5–2,0 K di atas baseline.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller 500 TR yang membiarkan approach naik dari 1,0 K ke 3,0 K kehilangan efisiensi sekitar 4%–6% terus-menerus. Latihan: identifikasi apakah approach tinggi disertai ΔT_air rendah (fouling) atau ΔT_air tinggi (aliran air kurang).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci formulasi bahan kimia biosida dan inhibitor korosi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab 5A untuk aplikasi chiller industri dan gedung bertingkat.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kerak telah hilang hanya dari tampilan luar menara pendingin tanpa memeriksa suhu approach pipa kondensor.</p>
  </details>

  <details>
  <summary><h3>D. Sirip Bengkok dan Resirkulasi Udara Panas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5D berfokus pada sirip bengkok dan resirkulasi udara panas dalam kerangka pengaruh degradasi lapangan: koil kondensor kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur dampak penyumbatan geometris dan tata letak unit luar terhadap kinerja kondensor.</p>
  <h4>Poin bahasan</h4><p>Penurunan laju aliran udara akibat sirip aluminium terlipat; resirkulasi udara buang pada pemasangan unit berhimpitan di lorong sempit; penggunaan sisir sirip (fin comb).</p>
  <h4>Definisi &amp; notasi</h4><p>V_dot = laju alir udara kondensor (m^3/s); T_e_amb = suhu udara masuk aktual (°C); rujukan Silberstein et al. (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur suhu udara masuk tepat di permukaan koil (bukan suhu bayangan), 2) bandingkan dengan suhu luar bebas, 3) periksa arah angin dan jarak bebas sesuai katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: resirkulasi udara panas dapat membuat udara masuk koil 5–8 °C lebih panas dari udara lingkungan, setara penalti energi 12%–20%. Latihan: buat sketsa koreksi baffle pemisah udara buang untuk balkon apartemen sempit.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan simulasi CFD eksternal fasad gedung.</p>
  <h4>Keterkaitan</h4><p>Memperluas diagnosa non-fouling di sekitar unit kondensor luar ruang.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk beberapa unit outdoor saling berhadapan sehingga udara buang unit A masuk langsung ke isapan unit B.</p>
  </details>

  <details>
  <summary><h3>E. Penetapan Ambang Pembersihan Berbasis Biaya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5E berfokus pada penetapan ambang pembersihan berbasis biaya dalam kerangka pengaruh degradasi lapangan: koil kondensor kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan interval cuci koil optimum yang menyeimbangkan biaya pemeliharaan dan pemborosan listrik.</p>
  <h4>Poin bahasan</h4><p>Kurva penurunan efisiensi linier/eksponensial terhadap waktu; perbandingan biaya cuci koil vs tambahan kWh akibat menunda pemeliharaan; lingkungan berdebu tinggi (pabrik semen, pinggir jalan raya).</p>
  <h4>Definisi &amp; notasi</h4><p>C_cuci = biaya satu kali servis (Rp); C_energi_ekstra = biaya kelebihan kWh (Rp/bulan); rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan cuci koil saat akumulasi pemborosan energi mulai mendekati biaya pembersihan; langkah 1) hitung kW ekstra per bulan, 2) bandingkan dengan tarif jasa cuci, 3) kunci jadwal preventif (mis. 3 atau 6 bulan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: biaya cuci koil AC 2 PK Rp150.000 jauh lebih murah dibanding pemborosan listrik akibat approach naik 6 K selama 12 bulan. Latihan: tentukan titik impas hari pembersihan bila pemborosan harian sebesar Rp2.500/hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas harga satuan kontrak jasa pemeliharaan gedung secara nasional.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menjadi rujukan jadwal perawatan di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan jadwal cuci koil seragam 1 tahun sekali untuk seluruh lingkungan tanpa memandang tingkat debu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Degradasi Evaporator, Filter, dan Kebocoran Duct</h2></summary>

<p><strong>Catatan:</strong> Bab ini memeriksa sisi beban dan distribusi udara: filter kotor, koil evaporator tersumbat, serta kebocoran saluran udara yang memaksa sistem bekerja lebih lama untuk beban yang sama.</p>

  <details>
  <summary><h3>A. Efek Filter dan Koil Evaporator Kotor pada Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6A berfokus pada efek filter dan koil evaporator kotor pada aliran udara dalam kerangka degradasi evaporator, filter, dan kebocoran duct.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme penurunan debit udara (CFM) dan suhu evaporasi akibat hambatan sisi udara.</p>
  <h4>Poin bahasan</h4><p>Kenaikan jatuh tekanan statis ΔP pada filter tersumbat; penurunan suhu permukaan koil hingga berisiko pembekuan (icing); turunnya laju perpindahan kalor sensibel.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP_filter = beda tekanan melintasi filter (Pa); CFM = debit udara (ft^3/min atau L/s); T_evap = suhu evaporasi (°C); rujukan McQuiston et al. (2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_s = ρ·c_p·V_dot·ΔT_air; saat V_dot turun, T_evap turun sehingga COP merosot dan risiko liquid floodback meningkat; langkah 1) ukur ΔP filter, 2) cek ΔT udara melintasi koil, 3) periksa tanda embun beku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: filter tersumbat dapat menurunkan debit udara 20%–30% dan menjatuhkan suhu evaporasi 3–5 K, menurunkan efisiensi kompresor sekitar 6%–12%. Latihan: hitung kehilangan kapasitas bila V_dot turun dari 500 L/s ke 375 L/s sementara ΔT tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci standar efisiensi filtrasi HEPA rumah sakit (lihat standar khusus ruang bersih).</p>
  <h4>Keterkaitan</h4><p>Melengkapi sisi kondensor Bab 5 dengan degradasi sisi evaporator.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan isi refrigeran ketika penyebab sebenarnya koil ber-es adalah filter dan blower evaporator kotor.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Kapasitas Sensibel dan Dampak Kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6B berfokus pada penurunan kapasitas sensibel dan dampak kelembapan dalam kerangka degradasi evaporator, filter, dan kebocoran duct.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran nisbah kalor sensibel (SHR) ketika aliran udara evaporator menyempit.</p>
  <h4>Poin bahasan</h4><p>Udara dingin yang terlalu lambat mengalir mengalami pendinginan berlebih di bawah titik embun; porsi laten meningkat namun kenyamanan suhu tercapai lebih lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>SHR = Q_sensibel / Q_total; ADP = Apparatus Dew Point (°C); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur suhu DB dan WB udara masuk/keluar koil, 2) hitung penurunan entalpi dan suhu sensibel, 3) evaluasi apakah SHR bergeser tidak wajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan debit udara memicu udara suplai sangat dingin (8 °C) di dekat koil namun distribusi jauh tetap panas. Latihan: sebutkan dua gejala fisik yang membedakan evaporator kotor dari undercharge refrigeran.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembahasan diagnosis superheat mendalam pada Buku 58.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi batas cakupan terhadap Buku 58 sambil menyoroti dampak energi.</p>
  <h4>Kesalahan umum</h4><p>Menyetel kecepatan kipas ke mode &#x27;low&#x27; permanen di iklim lembap panas tanpa mengecek risiko pembekuan koil.</p>
  </details>

  <details>
  <summary><h3>C. Mekanika Energi Kebocoran Duct (Duct Leakage)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6C berfokus pada mekanika energi kebocoran duct (duct leakage) dalam kerangka degradasi evaporator, filter, dan kebocoran duct.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi lonjakan daya listrik dan jam kerja akibat udara suplai bocor ke plafon atau ruang tak dikondisikan.</p>
  <h4>Poin bahasan</h4><p>Fraksi kebocoran suplai (supply leakage) dan balik (return leakage); masuknya udara panas-lembap dari plenum plafon melalui bocor sisi hisap; kehilangan efisiensi sistem distribusi.</p>
  <h4>Definisi &amp; notasi</h4><p>f_leak = fraksi debit udara yang hilang (0–1); V_dot_gross = V_dot_net / (1 − f_leak); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung kebutuhan daya pendinginan bersih ruang, 2) bagi dengan (1 − f_leak) untuk mendapat kapasitas kotor yang harus diproduksi AHU, 3) hitung persentase kenaikan daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran duct suplai 20% (f_leak = 0,20) menuntut debit udara 1/0,80 = 1,25× lipat (+25% beban pasok dan tambahan daya kipas/pendinginan yang besar). Latihan: hitung faktor pengali pasok bila kebocoran mencapai 30% (kunci: 1,43×).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode pengujian Blower Door maupun Duct Blaster secara sertifikatif.</p>
  <h4>Keterkaitan</h4><p>Memperluas fokus degradasi unit menjadi degradasi sistem distribusi udara.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebocoran duct di atas plafon gypsum tidak merugikan karena udara &#x27;tetap berada di dalam gedung&#x27;.</p>
  </details>

  <details>
  <summary><h3>D. Kebocoran Energi pada Isolasi Duct yang Rusak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6D berfokus pada kebocoran energi pada isolasi duct yang rusak dalam kerangka degradasi evaporator, filter, dan kebocoran duct.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur tambahan beban kalor konduksi ketika jaket isolasi duct sobek, basah, atau tipis.</p>
  <h4>Poin bahasan</h4><p>Perbedaan suhu antara plenum atap (bisa mencapai 38–42 °C) dan udara suplai (13–15 °C); kondensasi permukaan yang merusak isolasi fiberglass; kerugian delta-T sepanjang jalur panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_gain = U_duct·A_duct·(T_plenum − T_udara); k_ins = konduktivitas termal isolasi (W/(m·K)); rujukan McQuiston et al. (2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) inspeksi visual sambungan dan vapor barrier, 2) ukur kenaikan suhu antara suplai AHU dan diffuser terjauh, 3) hitung beban kalor hilang Q_gain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan suhu udara suplai 2 °C sepanjang duct 25 m pada debit 2.000 L/s menambah beban pendinginan sekitar 4,8 kW (≈ 1,37 TR). Latihan: identifikasi penyebab utama isolasi duct basah dan solusi vapor barrier.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan desain ketebalan isolasi kriogenik maupun pipa uap panas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kehilangan massa udara (subbab 6C) dengan kehilangan termal (subbab 6D).</p>
  <h4>Kesalahan umum</h4><p>Menutup bagian isolasi basah dengan lakban baru tanpa mengganti material isolasi yang sudah kehilangan nilai R.</p>
  </details>

  <details>
  <summary><h3>E. Efisiensi Sabuk (Belt), Bearing, dan Penyetelan Blower</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6E berfokus pada efisiensi sabuk (belt), bearing, dan penyetelan blower dalam kerangka degradasi evaporator, filter, dan kebocoran duct.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kerugian transmisi mekanis pada kipas AHU/FCU dan cara pemulihannya.</p>
  <h4>Poin bahasan</h4><p>Slippage V-belt yang kendur; rugi energi akibat ketidaksejajaran puli (misalignment); keunggulan sabuk bergerigi (cogged belt) dibanding V-belt polos; dampak keausan bearing.</p>
  <h4>Definisi &amp; notasi</h4><p>η_belt = daya poros kipas / daya poros motor (≈ 0,92–0,97); rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa ketegangan sabuk dengan pengukur defleksi, 2) cek kesejajaran puli dengan laser/straightedge, 3) ukur arus motor sebelum dan sesudah penyetelan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sabuk aus dengan selip membuang 5%–10% daya motor secara kontinu sebagai panas dan suara decit; pada motor 15 kW selama 3.000 jam, kerugian 7% mencapai 3.150 kWh/tahun. Latihan: bandingkan biaya penggantian ke cogged belt terhadap nilai hemat energi tahunan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis getaran frekuensi tinggi maupun penyeimbangan dinamis (lihat rumpun perawatan mesin).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan menjadi dasar daftar periksa perawatan rutin Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan V-belt secara berlebihan sehingga mempercepat kerusakan bearing motor dan kipas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pengaruh Kurang Isi Refrigeran (Undercharge) dan Overcharge</h2></summary>

<p><strong>Catatan:</strong> Bab ini menautkan penyimpangan massa refrigeran dari spesifikasi pabrikan langsung pada penurunan efisiensi energi (COP), bukan sekadar prosedur diagnosis lapangan yang sudah diulas di Buku 58.</p>

  <details>
  <summary><h3>A. Mekanisme Penurunan COP akibat Undercharge</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7A berfokus pada mekanisme penurunan cop akibat undercharge dalam kerangka pengaruh kurang isi refrigeran (undercharge) dan overcharge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kekurangan massa refrigeran meningkatkan superheat, suhu buang, dan konsumsi energi per TR.</p>
  <h4>Poin bahasan</h4><p>Berkurangnya permukaan basah (wetted area) evaporator; penurunan tekanan isap dan densitas uap masuk kompresor; meningkatnya jam kerja unit untuk memenuhi set-point.</p>
  <h4>Definisi &amp; notasi</h4><p>x_charge = rasio massa aktual terhadap nominal; ΔCOP = penurunan efisiensi relatif; rujukan Silberstein et al. (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan kapasitas aktual vs nominal, 2) hubungkan kenaikan superheat dengan kenaikan rasio kompresi, 3) konversi penurunan efisiensi ke tambahan kWh/tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: studi kinerja menunjukkan kekurangan refrigeran 15%–20% pada sistem DX dengan pipa kapiler dapat menurunkan efisiensi energi sekitar 10%–20% sekaligus meningkatkan risiko panas berlebih kompresor. Latihan: hitung tambahan biaya listrik tahunan jika konsumsi unit 2 PK naik 15% dari 2.000 kWh menjadi 2.300 kWh pada Rp1.445/kWh (kunci: Rp433.500/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang prosedur deteksi kebocoran nitrogen/sniffer detail dari Buku 58.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan aspek mekanis Buku 58 dengan perspektif efisiensi biaya Buku 59.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem yang masih terasa &#x27;agak dingin&#x27; tidak mengalami pemborosan listrik akibat undercharge.</p>
  </details>

  <details>
  <summary><h3>B. Perilaku Undercharge pada Sistem TXV vs Kapiler/Orifice</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7B berfokus pada perilaku undercharge pada sistem txv vs kapiler/orifice dalam kerangka pengaruh kurang isi refrigeran (undercharge) dan overcharge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sensitivitas efisiensi energi antara alat ekspansi tetap dan katup ekspansi termostatik.</p>
  <h4>Poin bahasan</h4><p>TXV berusaha mempertahankan superheat konstan sehingga menyembunyikan undercharge ringan hingga subcooling habis; sistem orifice langsung mengalami lonjakan superheat dan turun kapasitas.</p>
  <h4>Definisi &amp; notasi</h4><p>SH = superheat evaporator (K); SC = subcooling kondensor (K); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi jenis alat ekspansi sebelum menilai efisiensi, 2) pada TXV pantau SC sebagai indikator awal efisiensi, 3) pada kapiler pantau SH dan ΔT udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: undercharge 10% pada unit TXV mungkin hanya menurunkan kapasitas sedikit sementara subcooling anjlok dari 7 K ke 1,5 K sehingga memicu flash gas di katup. Latihan: jelaskan risiko energi ketika flash gas masuk ke katup ekspansi.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang pemilihan ukuran orifice maupun pegas TXV (lihat Buku 52).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan variasi hasil audit efisiensi pada jenis unit yang berbeda.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan metode pengisian refrigeran berbasis superheat untuk sistem yang dilengkapi TXV dan receiver.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Overcharge terhadap Daya Listrik dan Tekanan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7C berfokus pada dampak overcharge terhadap daya listrik dan tekanan kerja dalam kerangka pengaruh kurang isi refrigeran (undercharge) dan overcharge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi lonjakan daya akibat menumpuknya refrigeran cair di dalam kondensor.</p>
  <h4>Poin bahasan</h4><p>Penurunan volume kondensasi uap yang tersedia; kenaikan tekanan kondensasi dan arus listrik motor kompresor; risiko slugging cair saat start.</p>
  <h4>Definisi &amp; notasi</h4><p>I_aktual = arus listrik terukur (A); I_RLA = Rated Load Amps (A); rujukan Silberstein et al. (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur subcooling dan tekanan kondensasi, 2) periksa arus motor terhadap RLA, 3) ukur kembali COP setelah kelebihan refrigeran ditarik (recovery) ke nilai spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: overcharge 15% pada AC split sering menaikkan subcooling di atas 12 K dan menaikkan konsumsi daya kompresor sekitar 8%–12% tanpa memberi tambahan kapasitas berarti. Latihan: hitung pemborosan daya tahunan akibat kelebihan arus 10% pada chiller 100 kW selama 3.000 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas SOP pemulihan (recovery) dan pemurnian refrigeran secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan undercharge (7A–7B) dengan risiko pengisian berlebih.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan refrigeran ekstra &#x27;supaya lebih dingin&#x27; ketika unit sebenarnya sudah terisi penuh.</p>
  </details>

  <details>
  <summary><h3>D. Peran Panjang Pipa dan Koreksi Muatan Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7D berfokus pada peran panjang pipa dan koreksi muatan tambahan dalam kerangka pengaruh kurang isi refrigeran (undercharge) dan overcharge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung muatan refrigeran yang tepat untuk unit split/VRF berjalur pipa panjang.</p>
  <h4>Poin bahasan</h4><p>Muatan pabrik hanya berlaku hingga panjang pipa standar (mis. 5 m atau 7,5 m); kebutuhan tambahan gram/meter berdasarkan diameter pipa cairan.</p>
  <h4>Definisi &amp; notasi</h4><p>m_tambahan = (L_aktual − L_standar) × q_g_per_m; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur panjang pipa aktual satu arah, 2) kurangi panjang standar pabrikan, 3) kalikan dengan faktor g/m dari buku instalasi dan timbang menggunakan timbangan digital.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa cairan 3/8 inci dengan kebutuhan tambahan 30 g/m pada instalasi 18 m (standar pabrik 5 m) memerlukan tambahan (18 − 5) × 30 = 390 g refrigeran. Latihan: hitung total muatan bila berat dasar unit 1,10 kg (kunci: 1,49 kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung desain kecepatan aliran minyak dan riser pipa (di luar cakupan).</p>
  <h4>Keterkaitan</h4><p>Mencegah undercharge dan overcharge sejak tahap instalasi awal.</p>
  <h4>Kesalahan umum</h4><p>Memperkirakan tambahan muatan hanya dengan menebak tekanan isap tanpa menimbang gram sesuai panjang pipa.</p>
  </details>

  <details>
  <summary><h3>E. Dampak Udara Tak Terkondensasi (Non-Condensable Gas)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7E berfokus pada dampak udara tak terkondensasi (non-condensable gas) dalam kerangka pengaruh kurang isi refrigeran (undercharge) dan overcharge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penalti tekanan dan daya akibat vakum yang tidak memadai saat instalasi atau servis.</p>
  <h4>Poin bahasan</h4><p>Akumulasi udara/nitrogen di bagian atas kondensor; kenaikan tekanan total tanpa menaikkan suhu jenuh refrigeran (hukum Dalton); penurunan luas aktif perpindahan kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>P_total = P_refrigeran + P_NCG; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek selisih suhu jenuh dari tekanan kondensasi vs suhu pipa keluar kondensor saat unit mati, 2) jika P_total melebihi tekanan jenuh suhu ruang, indikasi NCG kuat, 3) lakukan recovery, vakum dalam, dan pengisian ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keberadaan NCG dapat menaikkan tekanan buang 1–2 bar di atas nilai jenuh normal sehingga menaikkan daya kompresor 8%–15%. Latihan: jelaskan mengapa membuang gas sedikit dari katup atas untuk &#x27;mengeluarkan udara&#x27; melanggar etika lingkungan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas SOP deep vacuum 500 micron secara rinci (lihat Buku 58).</p>
  <h4>Keterkaitan</h4><p>Melengkapi sumber kehilangan efisiensi berbasis fluida kerja di dalam sistem tertutup.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan cuaca panas padahal kenaikan tekanan buang disebabkan adanya udara sisa akibat vakum terburu-buru.</p>
  </details>

  <details>
  <summary><h3>F. Mengintegrasikan Rekaman Muatan ke Audit Energi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7F berfokus pada mengintegrasikan rekaman muatan ke audit energi dalam kerangka pengaruh kurang isi refrigeran (undercharge) dan overcharge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun log riwayat penambahan refrigeran untuk mendeteksi kebocoran kronis dan pemborosan energi.</p>
  <h4>Poin bahasan</h4><p>Tracking massa top-up tahunan (kg/tahun); korelasi antara penurunan kinerja COP dan riwayat kebocoran; hubungan langsung dengan perhitungan emisi langsung TEWI di Bab 19.</p>
  <h4>Definisi &amp; notasi</h4><p>L_rate = (Σm_topup / m_nominal) / n_tahun; rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat setiap pengisian dengan tanggal dan massa (gram), 2) hitung laju kebocoran tahunan, 3) prioritaskan perbaikan permanen sebelum pengisian ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller bermuatan 100 kg yang ditambah 12 kg setiap tahun memiliki laju kebocoran 12%/tahun, jauh di atas praktik baik (&lt; 5%/tahun) dan memboroskan biaya gas maupun listrik. Latihan: buat kolom minimum pada logbook pemeliharaan refrigeran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pelaporan inventaris gas rumah kaca nasional.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menghubungkan topik kebocoran dengan perhitungan TEWI pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengisian ulang (top-up) berkala tiap 6 bulan sebagai &#x27;biaya operasional normal&#x27; tanpa mencari titik bocor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pemilihan Kapasitas dan Teknologi Unit Pendingin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun panduan kuantitatif pemilihan antara unit tetap, inverter, VRV/VRF, dan chiller sentral agar memenuhi target efisiensi sepanjang umur pakai.</p>

  <details>
  <summary><h3>A. Matriks Kesesuaian Teknologi terhadap Skala Beban</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8A berfokus pada matriks kesesuaian teknologi terhadap skala beban dalam kerangka pemilihan kapasitas dan teknologi unit pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pilihan teknologi pendingin yang paling ekonomis berdasarkan kapasitas, profil beban, dan jam kerja.</p>
  <h4>Poin bahasan</h4><p>Rentang kapasitas split (0,5–2,5 PK), ducted/package (3–20 TR), VRF/VRV (5–60 TR), air-cooled chiller (20–300 TR), dan water-cooled chiller (&gt;150 TR).</p>
  <h4>Definisi &amp; notasi</h4><p>TR = Ton of Refrigeration (3,51685 kW); E_density = densitas beban (W/m^2); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung beban puncak dan profil jam kerja, 2) saring teknologi berdasarkan batas ruang dan ketersediaan air, 3) bandingkan biaya siklus hidup (LCC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kantor kecil 150 m^2 dengan beban 20 kW cenderung lebih efisien memakai VRF atau multi-split inverter dibanding chiller sentral akibat biaya pompa dan perawatan tetap yang tinggi. Latihan: tentukan kandidat awal untuk mal 40.000 m^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa struktur dudukan menara pendingin.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metrik Bab 1–4 pada tahap pemilihan konsep awal.</p>
  <h4>Kesalahan umum</h4><p>Memilih chiller berpendingin air untuk gedung kecil tanpa memperhitungkan biaya operasional dan pemeliharaan water treatment.</p>
  </details>

  <details>
  <summary><h3>B. Konfigurasi Modular untuk Efisiensi Beban Rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8B berfokus pada konfigurasi modular untuk efisiensi beban rendah dalam kerangka pemilihan kapasitas dan teknologi unit pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur keuntungan membagi beban besar menjadi beberapa modul paralel.</p>
  <h4>Poin bahasan</h4><p>Pengurangan beban minimum (turndown ratio); redundansi parsial saat servis; penghematan energi pada operasi malam/akhir pekan.</p>
  <h4>Definisi &amp; notasi</h4><p>TR_ratio = kapasitas total / kapasitas minimum satu modul; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) temukan beban minimum gedung (mis. malam hari), 2) pastikan kapasitas modul terkecil ≤ beban minimum tersebut, 3) hitung kW pada kondisi beban minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua chiller 250 TR memungkinkan sistem turun ke 25% dari 250 TR (62,5 TR), jauh lebih fleksibel daripada satu chiller 500 TR yang mulai tidak efisien di bawah 125 TR. Latihan: bandingkan keandalan dan efisiensi 2×250 TR vs 3×170 TR.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur redundansi N+1 standar Tier data center secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Mendukung aturan staging multi-chiller pada subbab 3E.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu unit raksasa hanya karena harga beli per TR terlihat paling murah tanpa memperhitungkan biaya beban rendah.</p>
  </details>

  <details>
  <summary><h3>C. Air-Cooled vs Water-Cooled Chiller di Iklim Lembap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8C berfokus pada air-cooled vs water-cooled chiller di iklim lembap dalam kerangka pemilihan kapasitas dan teknologi unit pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang penghematan listrik chiller berpendingin air terhadap konsumsi air dan perawatan menara pendingin.</p>
  <h4>Poin bahasan</h4><p>Perbedaan suhu kondensasi (dry-bulb vs wet-bulb); efisiensi tipikal air-cooled (0,9–1,2 kW/TR) vs water-cooled (0,55–0,75 kW/TR); biaya air make-up dan bahan kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>C_air = volume air make-up × tarif air (Rp/m^3); CoC = Cycles of Concentration menara pendingin; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan total biaya listrik (chiller + pompa + fan), 2) tambahkan biaya air dan chemical treatment untuk water-cooled, 3) hitung biaya tahunan bersih keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada gedung berbeban 500 TR dengan operasi 3.000 jam/tahun, selisih 0,35 kW/TR menghemat listrik sekitar 340.000 kWh/tahun, namun wajib dikurangi biaya air evaporasi dan jasa water treatment. Latihan: identifikasi kondisi kota kering/mahal air yang membuat air-cooled lebih unggul.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang kimia blowdown dan pengendalian mikrobiologi air.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan aspek daya bantu Bab 1C ke keputusan arsitektur pabrik pendingin.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kW/TR chiller saja antara air-cooled dan water-cooled tanpa memasukkan konsumsi pompa air kondensor dan kipas cooling tower.</p>
  </details>

  <details>
  <summary><h3>D. Heat Recovery dan Pemanfaatan Kalor Buang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8D berfokus pada heat recovery dan pemanfaatan kalor buang dalam kerangka pemilihan kapasitas dan teknologi unit pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi potensi efisiensi total saat kalor kondensor dimanfaatkan untuk air panas domestik.</p>
  <h4>Poin bahasan</h4><p>Konsep desuperheater atau heat-recovery chiller pada hotel, rumah sakit, dan pabrik makanan; penurunan kerja pemanas air listrik/gas dan menara pendingin.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_gabungan = (Q_cool + Q_heat) / W_el; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan profil kebutuhan dingin dan panas yang berlangsung bersamaan, 2) hitung porsi kalor kondensor yang dapat diserap, 3) evaluasi pengurangan beban boiler/heater.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hotel bintang 4 yang memanfaatkan heat recovery dari chiller sentral untuk pemanas awal air panas tamu 50 °C dapat memangkas kebutuhan energi water heater secara signifikan sekaligus menurunkan beban menara pendingin. Latihan: jelaskan mengapa sistem ini kurang efektif pada gedung kantor biasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang tangki stratifikasi maupun penukar kalor pelat secara detail (lihat Buku 41).</p>
  <h4>Keterkaitan</h4><p>Memperluas definisi efisiensi ke sistem termal terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh kalor buang kondensor bisa digunakan tanpa memeriksa kesamaan waktu (coincidence) beban panas dan dingin.</p>
  </details>

  <details>
  <summary><h3>E. Strategi Retrofitting vs Penggantian Penuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8E berfokus pada strategi retrofitting vs penggantian penuh dalam kerangka pemilihan kapasitas dan teknologi unit pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah cukup memasang VFD/perbaikan kontrol pada unit lama atau harus mengganti total.</p>
  <h4>Poin bahasan</h4><p>Umur teknis sisa kompresor; ketersediaan suku cadang dan jenis refrigeran (R22 phase-out); efisiensi struktural koil dan penukar kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>T_sisa = sisa umur pakai ekonomis (tahun); η_uplift = kenaikan efisiensi setelah retrofit (%); rujukan Silberstein et al. (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) audit kondisi mekanis dan riwayat kerusakan unit, 2) cek status regulasi refrigeran, 3) bandingkan biaya retrofit + kWh sisa umur terhadap biaya ganti baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang VFD eksternal pada chiller R22 berusia 18 tahun sering kali tidak ekonomis dibanding mengganti ke chiller baru ber-IPLV tinggi dengan refrigeran ramah lingkungan. Latihan: susun kriteria kapan retrofit tetap layak dilakukan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kajian kelayakan investasi korporat multi-proyek (lihat rumpun Manajemen Aset).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar menuju strategi pemeliharaan rutin Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menginvestasikan biaya retrofit besar pada unit tua yang sudah mengalami degradasi kompresor berat dan kebocoran kronis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Pemeliharaan Rutin untuk Menjaga Efisiensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan program pemeliharaan preventif berbasis efisiensi energi—bukan sekadar mencegah kerusakan mendadak—mencakup pembersihan koil, filter, sabuk, dan kalibrasi sensor.</p>

  <details>
  <summary><h3>A. Daftar Periksa Pemeliharaan Harian, Bulanan, dan Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9A berfokus pada daftar periksa pemeliharaan harian, bulanan, dan tahunan dalam kerangka pemeliharaan rutin untuk menjaga efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ritme inspeksi terstruktur yang mengikat kondisi operasi dengan efisiensi.</p>
  <h4>Poin bahasan</h4><p>Parameter harian (log suhu/tekanan/arus/approach); tugas bulanan (filter udara, V-belt, drain pan); tugas kuartalan/tahunan (cuci koil kimia/air, uji isolasi motor, kalibrasi sensor).</p>
  <h4>Definisi &amp; notasi</h4><p>Approach_c = T_sat_cond − T_lwt_cond; Approach_e = T_lwt_evap − T_sat_evap; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan baseline bersih saat komisioning, 2) buat log digital atau lembar periksa, 3) picu tindakan servis berdasarkan deviasi angka (condition-based), bukan hanya tanggal kalender.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencatat approach kondensor chiller setiap pagi memungkinkan tim menemukan gejala kerak ketika COP baru turun 2%, jauh sebelum memicu alarm tekanan tinggi. Latihan: rancang jadwal periksa 1 bulan untuk 10 unit AC split kantor.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan manual keselamatan listrik dan LOTO pabrik.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan temuan Bab 5–7 menjadi rutinitas operasional yang dapat dieksekusi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan lembar log harian di lemari arsip tanpa pernah membandingkan tren angkanya terhadap baseline.</p>
  </details>

  <details>
  <summary><h3>B. Teknik Pembersihan Koil yang Efektif Tanpa Merusak Sirip</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9B berfokus pada teknik pembersihan koil yang efektif tanpa merusak sirip dalam kerangka pemeliharaan rutin untuk menjaga efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan praktik pembersihan mekanis dan kimia yang memulihkan U-value tanpa menimbulkan korosi.</p>
  <h4>Poin bahasan</h4><p>Arah semprotan air tegak lurus sirip dari sisi berlawanan arah aliran debu (backflush); batas tekanan jet washer agar sirip aluminium tidak rebah; pemilihan coil cleaner pH netral vs basa/asam.</p>
  <h4>Definisi &amp; notasi</h4><p>pH = derajat keasaman cairan pembersih; P_semprot = tekanan air pompa cuci (bar); rujukan Silberstein et al. (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) matikan daya dan lindungi papan PCB, 2) semprot balik debu kering terlebih dahulu, 3) aplikasikan cleaner sesuai dosis dan bilas tuntas dengan air bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggunaan cairan pembersih asam kuat berulang tanpa pembilasan menyeluruh dapat merusak lapisan hidrofilik sirip evaporator dan mempercepat kebocoran halus pipa tembaga. Latihan: jelaskan risiko mencuci koil tanpa mematikan arus listrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci manajemen limbah kimia pencucian koil skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar operasional untuk mencegah penalti 15% daya dari Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan jet washer bertekanan tinggi dari sudut miring sehingga puluhan baris sirip aluminium terlipat dan menghalangi udara.</p>
  </details>

  <details>
  <summary><h3>C. Manajemen Filter Udara dan Jatuh Tekanan Optimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9C berfokus pada manajemen filter udara dan jatuh tekanan optimum dalam kerangka pemeliharaan rutin untuk menjaga efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoptimalkan jadwal penggantian/pencucian filter berdasarkan beda tekanan (ΔP) dan daya kipas.</p>
  <h4>Poin bahasan</h4><p>Kenaikan daya kipas seiring tersumbatnya filter; perbedaan filter cuci ulang (pre-filter) dan filter buang (bag/MERV); keseimbangan kualitas udara (IAQ) vs konsumsi kWh.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP_awal / ΔP_akhir = jatuh tekanan awal/ganti (Pa); MERV = Minimum Efficiency Reporting Value; rujukan McQuiston et al. (2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pasang manometer diferensial (magnehelic) melintasi bank filter, 2) catat ΔP saat filter baru, 3) ganti/cuci saat ΔP mencapai batas rekomendasi pabrikan (biasanya 1,5–2× ΔP awal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membiarkan filter AHU melampaui ΔP 250 Pa menurunkan debit pasok dan menaikkan jam kerja pendingin ruangan secara tersembunyi. Latihan: tentukan nilai ΔP pemicu cuci untuk filter ber-ΔP bersih 60 Pa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sistem filtrasi ruang operasi rumah sakit.</p>
  <h4>Keterkaitan</h4><p>Mencegah degradasi evaporator dan debit udara yang dianalisis pada Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai MERV sangat tinggi pada AHU lama tanpa memverifikasi kemampuan tekanan statis motor blowernya.</p>
  </details>

  <details>
  <summary><h3>D. Perawatan Transmisi Sabuk dan Komponen Berputar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9D berfokus pada perawatan transmisi sabuk dan komponen berputar dalam kerangka pemeliharaan rutin untuk menjaga efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga efisiensi transmisi mekanis dari motor listrik ke impeller kipas AHU/cooling tower.</p>
  <h4>Poin bahasan</h4><p>Inspeksi retak, glasir (glazing), dan ketegangan sabuk; pelumasan bearing sesuai dosis gemuk; penggunaan tension gauge dan laser alignment.</p>
  <h4>Definisi &amp; notasi</h4><p>F_defleksi = gaya uji defleksi sabuk; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) matikan dan kunci sumber daya (LOTO), 2) periksa keausan alur puli dan ketegangan sabuk, 3) bersihkan debu karet dari rumah blower.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puli yang tidak sejajar sebesar 2° mempercepat keausan sisi sabuk dan memboroskan daya gesekan tambahan secara kontinu. Latihan: sebutkan dua tanda awal sabuk mulai selip saat AHU dijalankan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan analisis vibrasi spektrum penuh.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemulihan efisiensi mekanis dari Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menambah gemuk bearing terlalu banyak sehingga suhu bearing naik dan merusak seal.</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi Sensor Suhu, Tekanan, dan Arus untuk Kendali Efisien</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9E berfokus pada kalibrasi sensor suhu, tekanan, dan arus untuk kendali efisien dalam kerangka pemeliharaan rutin untuk menjaga efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana pergeseran sensor (sensor drift) memicu pemborosan energi sistem otomatis.</p>
  <h4>Poin bahasan</h4><p>Akibat sensor suhu ruang yang membaca +2 °C terlalu tinggi (overcooling terus-menerus); drift sensor suhu air dingin (CHWST) terhadap reset set-point; kalibrasi menggunakan termometer referensi tertelusur.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_sensor = T_baca − T_referensi (K); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur titik yang sama menggunakan instrumen kalibrasi terpercaya, 2) hitung selisih ε_sensor, 3) terapkan offset atau ganti sensor bila di luar toleransi (±0,5 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor suhu ruang yang melenceng +1,5 °C menyebabkan AC bekerja ekstra dingin di bawah target nyaman dan dapat memboroskan energi listrik 9%–12%. Latihan: hitung potensi pemborosan bila satu lantai gedung perkantoran mengalami overcooling 2 °C selama 1 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur jaringan komunikasi sensor BACnet/Modbus.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan menyiapkan data ukur bersih untuk analisis biaya operasi di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengubah set-point termostat menjadi lebih dingin untuk mengompensasi sensor rusak tanpa mengkalibrasinya terlebih dahulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pengukuran dan Instrumentasi Efisiensi di Lapangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teknik pengukuran daya listrik, aliran, dan suhu di lapangan agar perhitungan COP dan EER aktual memiliki ketidakpastian yang terkendali.</p>

  <details>
  <summary><h3>A. Pengukuran Daya Listrik Nyata (True Power kW) vs Arus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10A berfokus pada pengukuran daya listrik nyata (true power kw) vs arus dalam kerangka pengukuran dan instrumentasi efisiensi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa perkalian tegangan dan arus saja gagal menghitung biaya listrik aktual.</p>
  <h4>Poin bahasan</h4><p>Perbedaan daya nyata (kW), daya semu (kVA), dan faktor daya (cos φ); peran harmonisa VFD terhadap pembacaan clamp meter murah; pentingnya power analyzer True RMS.</p>
  <h4>Definisi &amp; notasi</h4><p>P_3fasa = √3 × V_LL × I_L × PF / 1.000 (kW); PF = Power Factor; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan power analyzer 3-fasa True RMS, 2) ukur V_LL, I_L, PF, dan kW secara serempak, 3) catat profil selama minimal 15–60 menit pada kondisi tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor chiller 380 V menarik 180 A dengan PF = 0,88 menghasilkan daya nyata √3 × 380 × 180 × 0,88 / 1.000 = 104,3 kW (bukan 118,5 kVA). Latihan: hitung kesalahan energi bila PF = 0,80 diabaikan pada pengukuran motor 380 V, 100 A (kunci: 65,8 kVA vs 52,7 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas instalasi transformator arus (CT) tegangan menengah PLN.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data input daya kW yang sahih untuk Bab 1 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai arus (Ampere) saja dari clamp meter tanpa memeriksa tegangan dan faktor daya saat mengevaluasi COP.</p>
  </details>

  <details>
  <summary><h3>B. Mengukur Kapasitas Pendinginan Sisi Air (Chiller)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10B berfokus pada mengukur kapasitas pendinginan sisi air (chiller) dalam kerangka pengukuran dan instrumentasi efisiensi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas aktual Q_e dari debit air dingin dan selisih suhu masuk-keluar.</p>
  <h4>Poin bahasan</h4><p>Pemasangan termometer celup/thermowell berketelitian ±0,1 °C; pengukuran debit menggunakan ultrasonic flow meter clamp-on; jarak lurus pipa bebas turbulensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_e = m_dot × c_p × (T_in − T_out) (kW); c_p air ≈ 4,186 kJ/(kg·K); rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan panjang pipa lurus 10D hulu dan 5D hilir untuk ultrasonic flow meter, 2) ukur T_in dan T_out dengan sensor terkalibrasi silang (paired), 3) hitung Q_e = V_dot × ρ × c_p × ΔT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller dengan debit air dingin 45 L/s (45 kg/s) dan ΔT = 5,2 K menghasilkan Q_e = 45 × 4,186 × 5,2 = 979,5 kW (278,5 TR). Latihan: hitung dampak galat 0,2 K pada ΔT 5,0 K (kunci: galat kapasitas 4,0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci metode penentuan viskositas larutan glikol konsentrasi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar verifikasi lapangan terhadap angka IPLV/NPLV Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu air dingin hanya menempelkan sensor di luar isolasi pipa tanpa pasta termal dan perlindungan udara luar.</p>
  </details>

  <details>
  <summary><h3>C. Mengukur Kapasitas Sisi Udara (DX/Split/AHU)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10C berfokus pada mengukur kapasitas sisi udara (dx/split/ahu) dalam kerangka pengukuran dan instrumentasi efisiensi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan selisih entalpi dan debit udara untuk menaksir kapasitas nyata unit ekspansi langsung.</p>
  <h4>Poin bahasan</h4><p>Kesulitan mengukur debit udara homogen; metode traverse kecepatan udara dengan anemometer atau hood flow; pengukuran DB dan WB di sisi suplai dan balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_total = m_dot_a × (h_return − h_supply) (kW); rujukan McQuiston et al. (2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur luas penampang kisi udara bersih dan lakukan grid traverse kecepatan, 2) hitung m_dot_a = ρ_a × A × v_rata, 3) baca entalpi udara balik dan suplai pada bagan psikrometrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit AHU dengan aliran udara 1,8 kg/s dan penurunan entalpi 14 kJ/kg menghasilkan kapasitas 25,2 kW (≈ 7,17 TR). Latihan: sebutkan mengapa ΔT sensibel saja tidak cukup untuk mengestimasi kapasitas di iklim lembap Indonesia.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang terowongan uji nozel udara standar laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menutup celah verifikasi kapasitas bagi unit DX yang tidak memiliki aliran air dingin.</p>
  <h4>Kesalahan umum</h4><p>Mengambil satu titik pengukuran kecepatan udara di tengah grille dan mengalikannya langsung dengan luas kotor grille.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Ketidakpastian dalam Uji Efisiensi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10D berfokus pada analisis ketidakpastian dalam uji efisiensi lapangan dalam kerangka pengukuran dan instrumentasi efisiensi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pita kesalahan COP agar klaim penghematan tidak melebihi batas ketelitian alat ukur.</p>
  <h4>Poin bahasan</h4><p>Propagasi galat relatif dari sensor suhu, aliran, dan daya; alasan mengapa ΔT kecil (low delta-T) memperbesar ketidakpastian kapasitas air secara drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>δCOP/COP = √[(δQ/Q)^2 + (δP/P)^2]; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi toleransi tiap instrumen, 2) hitung galat relatif ΔT = δΔT / ΔT, 3) gabungkan secara kuadrat untuk menentukan pita keyakinan COP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika ΔT = 2,0 K dan toleransi pasangan sensor ±0,2 K, maka ketidakpastian kapasitas saja sudah ±10%, membuat klaim &#x27;hemat 3%&#x27; tidak bermakna secara statistik. Latihan: hitung galat relatif ΔT bila ΔT = 5,5 K dan toleransi ±0,2 K (kunci: ±3,6%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan distribusi statistik Monte Carlo kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas klaim saat menguji efektivitas retrofit di Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka COP lapangan hingga 3 angka di belakang koma (mis. 5,482) padahal ketidakpastian sensor mencapai ±8%.</p>
  </details>

  <details>
  <summary><h3>E. Logging Data dan Periode Baseline yang Representatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10E berfokus pada logging data dan periode baseline yang representatif dalam kerangka pengukuran dan instrumentasi efisiensi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kampanye pengambilan data minimal agar mewakili variasi cuaca dan hunian.</p>
  <h4>Poin bahasan</h4><p>Interval perekaman (mis. 5–15 menit); durasi minimal 1–2 minggu untuk menangkap hari kerja dan akhir pekan; penyaringan data transien saat start-up.</p>
  <h4>Definisi &amp; notasi</h4><p>n_sampel = jumlah titik data tunak; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan periode baseline sebelum perbaikan, 2) rekam suhu luar dan kWh bersamaan untuk normalisasi cuaca, 3) buang data saat chiller baru dinyalakan 15 menit pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan kWh bulan Maret (musim hujan) dengan bulan Mei (puncak panas) tanpa normalisasi suhu luar akan menyesatkan penilaian keberhasilan servis koil. Latihan: usulkan pasangan parameter minimum untuk data logger efisiensi AC komersial.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol pengukuran dan verifikasi IPMVP lengkap (lihat rumpun Manajemen Energi).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan memasok data tervalidasi ke Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan pembersihan koil hanya dari satu pembacaan daya sesaat pada pagi hari.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Analisis Profil Energi dan Benchmarking Gedung</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun indikator intensitas konsumsi energi (IKE/EUI) khusus sistem pendingin agar pengelola dapat membandingkan kinerja antar-gedung secara objektif.</p>

  <details>
  <summary><h3>A. Indeks Konsumsi Energi (IKE) Pendinginan vs Total</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11A berfokus pada indeks konsumsi energi (ike) pendinginan vs total dalam kerangka analisis profil energi dan benchmarking gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan konsumsi listrik HVAC dari beban pencahayaan dan peralatan kantor.</p>
  <h4>Poin bahasan</h4><p>Intensitas Energi Gedung (kWh/(m^2·tahun)); porsi tipikal sistem pendingin pada bangunan tropis (45%–60% total listrik); sub-metering panel chiller/AC.</p>
  <h4>Definisi &amp; notasi</h4><p>IKE_HVAC = E_HVAC_tahunan / Luas_Lantai_BerAC (kWh/(m^2·tahun)); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pisahkan pembacaan kWh sub-meter pendingin, 2) bagi dengan luas lantai bersih yang dikondisikan, 3) bandingkan antar-lantai atau antar-bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gedung kantor 10.000 m^2 dengan konsumsi pendingin 900.000 kWh/tahun memiliki IKE_HVAC = 90 kWh/(m^2·tahun). Latihan: hitung porsi HVAC jika total listrik gedung 1.800.000 kWh/tahun (kunci: 50%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas audit energi menyeluruh bangunan/pabrik (rumpun Manajemen Energi).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan pengukuran Bab 10 ke analisis biaya Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan IKE total gedung 24 jam (rumah sakit) dengan gedung kantor 8 jam tanpa normalisasi jam operasi.</p>
  </details>

  <details>
  <summary><h3>B. Normalisasi Iklim dengan Cooling Degree Days (CDD)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11B berfokus pada normalisasi iklim dengan cooling degree days (cdd) dalam kerangka analisis profil energi dan benchmarking gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan bias cuaca panas-dingin saat membandingkan tagihan listrik dua tahun berbeda.</p>
  <h4>Poin bahasan</h4><p>Definisi suhu dasar CDD (mis. 18 °C atau 22 °C); perhitungan CDD harian; hubungan regresi sederhana antara kWh pendinginan bulanan dan CDD.</p>
  <h4>Definisi &amp; notasi</h4><p>CDD = Σ max(0, T_rata_harian − T_base) (K·hari); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil data suhu harian rata-rata lokal, 2) hitung CDD bulanan, 3) plot kWh vs CDD untuk melihat gradien sensitivitas cuaca dan beban dasar (baseload).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika bulan April lebih panas 15% (CDD naik 15%), kenaikan listrik 10% pada AC inverter mungkin masih menandakan peningkatan efisiensi per derajat beban. Latihan: hitung CDD untuk 3 hari dengan suhu rata-rata 28 °C, 29 °C, dan 26 °C pada T_base = 22 °C (kunci: 17 K·hari).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi kelembapan laten berbasis Cooling Degree Hours detail.</p>
  <h4>Keterkaitan</h4><p>Memperkuat akurasi benchmarking pada subbab 11A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan performa teknis memburuk hanya karena tagihan bulan kemarau lebih tinggi dari bulan hujan.</p>
  </details>

  <details>
  <summary><h3>C. Indikator kWh/TR·jam dan Efisiensi Pabrik Chiller</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11C berfokus pada indikator kwh/tr·jam dan efisiensi pabrik chiller dalam kerangka analisis profil energi dan benchmarking gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kinerja terintegrasi chiller, pompa, dan menara pendingin dalam satu angka harian.</p>
  <h4>Poin bahasan</h4><p>Pembagian kelas kinerja pabrik chiller berpendingin air: sangat efisien (&lt; 0,65 kW/TR_plant), baik (0,65–0,80), cukup (0,80–1,00), perlu perhatian (&gt; 1,00).</p>
  <h4>Definisi &amp; notasi</h4><p>kW/TR_plant = (kW_chiller + kW_CHWP + kW_CWP + kW_CTfan) / TR_aktual; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) integrasikan energi listrik seluruh komponen pabrik pendingin selama 24 jam, 2) integrasikan energi termal TR·jam yang dihasilkan, 3) hitung rasio rata-rata tertimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik pendingin yang menghasilkan 3.000 TR·jam dengan total konsumsi 2.250 kWh memiliki efisiensi rata-rata 0,75 kW/TR_plant. Latihan: klasifikasikan pabrik yang menghabiskan 3.300 kWh untuk beban yang sama (kunci: 1,10 kW/TR — perlu perhatian).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pedoman operasional gedung hijau bersertifikat penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan daya bantu Bab 1C dengan angka pemantauan rutin.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengevaluasi kW/TR chiller saja sementara pompa air dingin berjalan terus pada kecepatan penuh tanpa VFD.</p>
  </details>

  <details>
  <summary><h3>D. Deteksi Beban Dasar (Baseload) dan Operasi di Luar Jam Kerja</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11D berfokus pada deteksi beban dasar (baseload) dan operasi di luar jam kerja dalam kerangka analisis profil energi dan benchmarking gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pemborosan energi akibat AC atau pompa yang menyala saat gedung kosong.</p>
  <h4>Poin bahasan</h4><p>Analisis kurva beban malam hari (pukul 22.00–06.00) dan hari libur; peran penjadwalan otomatis (time scheduling) dan sensor hunian.</p>
  <h4>Definisi &amp; notasi</h4><p>E_idle = P_idle × t_kosong (kWh/tahun); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tinjau profil kW per jam pada hari Minggu/libur, 2) identifikasi unit yang tidak seharusnya hidup, 3) hitung biaya tahunan operasi kosong tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu AHU 10 kW yang tertinggal menyala semalam (12 jam/hari × 250 hari) memboroskan 30.000 kWh/tahun atau Rp45.000.000/tahun pada tarif Rp1.500/kWh. Latihan: susun prioritas pemeriksaan untuk menurunkan beban malam gedung.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendesain sistem otomasi gedung (BMS) terpadu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi efisiensi fisik dengan disiplin operasional.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan efisiensi kompresor atas tagihan listrik tinggi padahal penyebab utamanya jadwal operasional yang dibiarkan menyala 24 jam.</p>
  </details>

  <details>
  <summary><h3>E. Prioritas Perbaikan Berdasarkan Rasio Penghematan per Biaya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11E berfokus pada prioritas perbaikan berdasarkan rasio penghematan per biaya dalam kerangka analisis profil energi dan benchmarking gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan tindakan efisiensi dari tanpa biaya (no-cost), biaya rendah, hingga investasi modal.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan tindakan: set-point &amp; jadwal (no-cost), cuci koil/filter/kalibrasi sensor (low-cost), pemasangan VFD &amp; penggantian unit (high-cost).</p>
  <h4>Definisi &amp; notasi</h4><p>SPB = Biaya Awal / Penghematan Tahunan (tahun); rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) urutkan seluruh peluang efisiensi dari SPB terpendek, 2) jalankan tindakan no-cost dan low-cost terlebih dahulu untuk menurunkan beban dasar, 3) evaluasi investasi modal besar setelahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan set-point suhu kantor dari 21 °C ke 24 °C (no-cost) biasanya memangkas listrik 10%–18% seketika sebelum membeli unit inverter baru. Latihan: kelompokkan 5 temuan audit ke kategori no-cost, low-cost, dan capital.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun matriks risiko finansial portofolio korporat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan menjadi pengantar perhitungan biaya operasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli unit berteknologi baru sambil tetap mempertahankan set-point 19 °C dan kebocoran duct lama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Analisis Biaya Operasi Tahunan (kWh dan Rupiah)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah seluruh angka COP, CSPF, dan IPLV menjadi estimasi biaya listrik tahunan yang transparan dan mudah dibandingkan oleh pemilik aset maupun manajemen teknis.</p>

  <details>
  <summary><h3>A. Persamaan Dasar Energi Listrik Tahunan Sistem Pendingin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12A berfokus pada persamaan dasar energi listrik tahunan sistem pendingin dalam kerangka analisis biaya operasi tahunan (kwh dan rupiah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan kWh/tahun dari kapasitas nominal, faktor beban, jam operasi, dan efisiensi musiman.</p>
  <h4>Poin bahasan</h4><p>Perbedaan energi termal (kWh_th) dan energi listrik (kWh_el); pengaruh jumlah hari kerja efektif dalam setahun; batas estimasi menggunakan nilai tunggal IPLV/CSPF.</p>
  <h4>Definisi &amp; notasi</h4><p>E_el = (Q_nominal × LF × t_operasi) / η_musiman (kWh/tahun); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi kapasitas ke kW termal, 2) kalikan faktor beban (LF) dan jam kerja tahunan, 3) bagi dengan CSPF atau IPLV (dalam satuan COP).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller 500 TR (1.758,4 kW), LF = 0,65, dan 3.000 jam/tahun menghasilkan beban termal 3.428.929 kWh_th/tahun; pada IPLV 5,32 membutuhkan 644.293 kWh/tahun. Latihan: hitung kWh/tahun bila IPLV naik ke 7,94 (kunci: 431.855 kWh/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tarif energi listrik multi-blok tegangan tinggi secara rinci.</p>
  <h4>Keterkaitan</h4><p>Memakai hasil konversi Bab 1 dan nilai IPLV Bab 3 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan kapasitas nominal kW langsung dengan jam operasi 8.760 tanpa faktor beban dan jam efektif.</p>
  </details>

  <details>
  <summary><h3>B. Simulasi Biaya Operasi AC Split Rumah dan Kantor Kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12B berfokus pada simulasi biaya operasi ac split rumah dan kantor kecil dalam kerangka analisis biaya operasi tahunan (kwh dan rupiah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tagihan listrik tahunan AC non-inverter lama vs inverter hemat energi.</p>
  <h4>Poin bahasan</h4><p>Asumsi jam pakai 8 jam/hari × 300 hari/tahun = 2.400 jam; penggunaan tarif dasar listrik rumah tangga contoh (Rp1.445/kWh); sensitivitas terhadap kenaikan jam nyala.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya_tahunan = E_el × Tarif (Rp/tahun); rujukan Permen ESDM No. 14 (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung E_old dan E_new menggunakan CSPF masing-masing, 2) hitung selisih kWh/tahun, 3) kalikan dengan tarif efektif pengguna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: AC 2 PK (5,275 kW), 2.400 jam/tahun, LF = 0,70 menghabiskan 2.858,7 kWh/tahun pada CSPF 3,1 dan 1.641,1 kWh/tahun pada CSPF 5,4 — menghemat 1.217,6 kWh atau Rp1.759.430/tahun pada tarif Rp1.445/kWh. Latihan: hitung penghematan bila jam pakai naik menjadi 12 jam/hari (3.600 jam/tahun) (kunci: Rp2.639.145/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan tarif resmi PLN yang dapat berubah mengikuti regulasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus dasar bagi perhitungan payback AC split di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek faktor beban (0,70) sehingga mengasumsikan kompresor selalu berjalan 100% sepanjang 8 jam.</p>
  </details>

  <details>
  <summary><h3>C. Simulasi Biaya Operasi Chiller Sentral Skala Gedung</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12C berfokus pada simulasi biaya operasi chiller sentral skala gedung dalam kerangka analisis biaya operasi tahunan (kwh dan rupiah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan perbandingan ekonomi tahunan antara chiller sekrup kecepatan tetap dan sentrifugal VFD.</p>
  <h4>Poin bahasan</h4><p>Komponen penghematan kWh tahunan; sensitivitas terhadap jam operasi tahunan (perkantoran 3.000 jam vs rumah sakit/hotel 6.000–8.000 jam).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔBiaya = (E_el_A − E_el_B) × Tarif (Rp/tahun); rujukan AHRI 550/590 (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung konsumsi listrik Chiller A dan B dari bab 3D, 2) masukkan tarif komersial ilustratif (Rp1.500/kWh), 3) lakukan uji sensitivitas pada jam kerja berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 500 TR, 3.000 jam/tahun, tarif Rp1.500/kWh, Chiller A menghabiskan Rp966.439.896/tahun vs Chiller B Rp647.782.509/tahun, menghemat Rp318.657.386/tahun. Latihan: estimasi penghematan jika jam kerja naik menjadi 6.000 jam/tahun (kunci: sekitar Rp637 juta/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya beban puncak (demand charge kVA) maupun penalti faktor daya PLN.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil rekayasa Bab 3D dengan evaluasi investasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu tarif rata-rata tanpa memeriksa apakah beban puncak siang masuk dalam periode waktu beban puncak (WBP).</p>
  </details>

  <details>
  <summary><h3>D. Menambahkan Biaya Pemeliharaan dan Air ke Biaya Operasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12D berfokus pada menambahkan biaya pemeliharaan dan air ke biaya operasi dalam kerangka analisis biaya operasi tahunan (kwh dan rupiah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi komponen listrik dengan biaya perawatan preventif, suku cadang, dan air make-up.</p>
  <h4>Poin bahasan</h4><p>Total biaya operasi (OPEX) = listrik + jasa perawatan + penggantian filter/sabuk + air &amp; kimia cooling tower; perbedaan OPEX air-cooled vs water-cooled.</p>
  <h4>Definisi &amp; notasi</h4><p>OPEX_total = C_listrik + C_servis + C_air_kimia + C_suku_cadang; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) estimasi biaya servis per unit/tahun, 2) untuk water-cooled tambahkan biaya air make-up dan bahan kimia, 3) susun tabel perbandingan OPEX lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem water-cooled 500 TR dapat menghemat listrik ratusan juta per tahun dibanding air-cooled, tetapi biaya water treatment dan air make-up tetap harus dicantumkan agar perbandingan adil. Latihan: identifikasi pos OPEX yang sering terlupa pada evaluasi tender.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci kontrak layanan penuh (full-maintenance contract).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan dampak Bab 8C dan Bab 9 ke perhitungan finansial.</p>
  <h4>Kesalahan umum</h4><p>Menghitung OPEX hanya dari tagihan listrik semata saat membandingkan unit air-cooled dengan water-cooled.</p>
  </details>

  <details>
  <summary><h3>E. Analisis Sensitivitas terhadap Kenaikan Tarif Listrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12E berfokus pada analisis sensitivitas terhadap kenaikan tarif listrik dalam kerangka analisis biaya operasi tahunan (kwh dan rupiah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai ketahanan penghematan biaya operasi jika tarif listrik naik selama umur pakai 10–15 tahun.</p>
  <h4>Poin bahasan</h4><p>Eskalasi tarif tahunan (mis. 0%, 3%, 5%/tahun); proyeksi selisih biaya kumulatif selama 10 tahun; pengurangan risiko finansial bagi gedung jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>C_t = C_1 × (1 + g)^(t−1); g = laju kenaikan tarif tahunan; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung penghematan tahun ke-1, 2) proyeksikan untuk skenario tarif tetap vs naik 3%–5%/tahun, 3) jumlahkan penghematan kumulatif 10 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penghematan Rp318,7 juta/tahun pada eskalasi tarif 0% bernilai Rp3,19 miliar selama 10 tahun; pada eskalasi 4%/tahun nilai nominal kumulatif meningkat menjadi sekitar Rp3,83 miliar. Latihan: hitung nilai kumulatif 5 tahun dari penghematan AC Rp1.759.430/tahun pada tarif tetap (kunci: Rp8.797.150).</p>
  <h4>Batas Cakupan</h4><p>Tidak membuat proyeksi makroekonomi tarif energi pemerintah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi jembatan menuju evaluasi siklus hidup di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tarif listrik akan selalu stagnan selama 15 tahun umur pakai chiller.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kerugian Energi akibat Degradasi Gabungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan skenario lapangan ketika beberapa masalah terjadi bersamaan — misalnya koil kotor, undercharge, dan kebocoran duct — untuk menunjukkan efek pengganda terhadap tagihan listrik.</p>

  <details>
  <summary><h3>A. Model Interaksi Multi-Degradasi dalam Sistem Nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13A berfokus pada model interaksi multi-degradasi dalam sistem nyata dalam kerangka kerugian energi akibat degradasi gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa penalti daya dari beberapa cacat operasi tidak selalu cukup dijumlahkan secara linier.</p>
  <h4>Poin bahasan</h4><p>Interaksi non-linier antara kenaikan T_cond (kondensor kotor), penurunan T_evap (filter kotor), dan jam kerja berlebih (kebocoran duct); efek berantai pada kapasitas bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>η_eff = η_base × (1 − d_1) × (1 − d_2) × (1 − d_3); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi semua faktor degradasi aktif, 2) terapkan koefisien penalti masing-masing secara multiplikatif untuk estimasi awal, 3) verifikasi terhadap konsumsi kWh aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem dengan degradasi kondensor kotor (-13%), filter kotor (-8%), dan undercharge ringan (-10%) memiliki efisiensi relatif 0,87 × 0,92 × 0,90 = 0,72 (turun 28%!). Latihan: hitung daya yang dibutuhkan untuk beban sama jika daya dasar 100 kW (kunci: 138,8 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim bahwa faktor multiplikatif eksak menggantikan model fisik termodinamika.</p>
  <h4>Keterkaitan</h4><p>Menyatukan temuan terpisah dari Bab 5, Bab 6, dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase kerugian kecil secara sembarangan tanpa mengecek apakah kapasitas unit masih cukup menahan suhu ruang.</p>
  </details>

  <details>
  <summary><h3>B. Simulasi Gabungan: Kondensor Kotor + Kebocoran Duct</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13B berfokus pada simulasi gabungan: kondensor kotor + kebocoran duct dalam kerangka kerugian energi akibat degradasi gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lonjakan energi saat unit memproduksi udara berlebih dengan efisiensi mesin yang turun.</p>
  <h4>Poin bahasan</h4><p>Efek ganda: daya naik akibat T_cond meningkat (+15% pada +6 K) dikalikan debit pasok naik akibat duct bocor 20% (1,25×); batas maksimum beban motor.</p>
  <h4>Definisi &amp; notasi</h4><p>P_total = P_base × m_cond × m_duct; rujukan McQuiston et al. (2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung pengali daya akibat kenaikan suhu kondensasi, 2) hitung pengali kapasitas akibat kebocoran duct, 3) kalikan kedua pengali dan cek apakah melewati kapasitas nominal unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengali kondensor kotor 1,15 dikalikan pengali kebocoran duct 1,25 menghasilkan kebutuhan daya teoretis 1,44× daya dasar (dari 100 kW membengkak ke 143,8 kW). Latihan: hitung rasio pengali untuk kondensor kotor +4 K (≈ 1,10×) dan duct bocor 15% (1,18×) (kunci: 1,29×).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan penurunan suhu evaporasi transien akibat beban ruang meningkat.</p>
  <h4>Keterkaitan</h4><p>Memakai hasil Python Bab 5B dan 6C secara terintegrasi.</p>
  <h4>Kesalahan umum</h4><p>Hanya menambal kebocoran duct tanpa membersihkan koil kondensor sehingga lonjakan tekanan tetap terjadi.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Degradasi terhadap Umur Pakai Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13C berfokus pada dampak degradasi terhadap umur pakai kompresor dalam kerangka kerugian energi akibat degradasi gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan biaya tersembunyi akibat pemanasan berlebih lilitan motor dan oli pelumas.</p>
  <h4>Poin bahasan</h4><p>Kenaikan suhu buang (discharge temperature) pada undercharge dan kondensor kotor; degradasi minyak pelumas dan isolasi motor; biaya kegagalan dini kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>T_discharge &gt; batas aman ≈ 115–125 °C (bergantung refrigeran); rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur suhu pipa buang dekat kompresor, 2) korelasikan dengan tekanan kondensasi dan superheat isap, 3) evaluasi risiko kegagalan dini bila berjalan di zona merah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor yang bekerja terus-menerus pada suhu kondensasi +6 K dan superheat tinggi mengalami tekanan dan panas jauh di atas desain, memangkas umur pakai dan meningkatkan biaya perbaikan besar. Latihan: sebutkan dua penyebab utama suhu buang melampaui 120 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji laboratorium penuaan minyak ester (POE).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kerugian efisiensi dengan biaya pemeliharaan korektif.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit bekerja pada suhu buang ekstrem asalkan ruangan masih terasa dingin.</p>
  </details>

  <details>
  <summary><h3>D. Prioritas Perbaikan saat Anggaran Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13D berfokus pada prioritas perbaikan saat anggaran terbatas dalam kerangka kerugian energi akibat degradasi gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan langkah pemulihan degradasi gabungan dari rasio manfaat/biaya tertinggi.</p>
  <h4>Poin bahasan</h4><p>Membandingkan biaya perbaikan kebocoran duct, cuci koil/filter, dan perbaikan titik bocor refrigeran; prinsip &#x27;quick wins&#x27; untuk memangkas tagihan cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>ROI_servis = Penghematan Energi 12 Bulan / Biaya Perbaikan; rujukan Silberstein et al. (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur dan catat kontribusi kW tiap masalah, 2) estimasi biaya perbaikan masing-masing, 3) eksekusi yang memiliki masa kembali modal terpendek terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cuci koil dan filter membutuhkan biaya kecil dan langsung memulihkan daya +15%–20%, sehingga selalu didahulukan sebelum pembongkaran plafon untuk perbaikan duct besar. Latihan: urutkan 3 tindakan perbaikan (cuci koil, tambah refrigeran tanpa cari bocor, tambal duct besar) dari terbaik ke terburuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun anggaran pemeliharaan multi-tahun korporat.</p>
  <h4>Keterkaitan</h4><p>Mendukung kerangka keputusan Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Memilih mengganti unit baru secara terburu-buru padahal penyebab boros adalah koil kotor dan duct lepas di plafon.</p>
  </details>

  <details>
  <summary><h3>E. Memulihkan Kinerja dan Verifikasi Pasca-Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13E berfokus pada memulihkan kinerja dan verifikasi pasca-perbaikan dalam kerangka kerugian energi akibat degradasi gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tindakan perbaikan benar-benar mengembalikan konsumsi daya ke garis dasar.</p>
  <h4>Poin bahasan</h4><p>Pengukuran sebelum-sesudah (pre/post measurement) pada kondisi beban sebanding; dokumentasi foto koil sebelum-sesudah dan angka kW, ΔT, approach.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP_pulih = P_sebelum − P_sesudah (kW); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) rekam data pra-servis saat unit beroperasi tunak, 2) jalankan perbaikan menyeluruh, 3) ukur ulang parameter identik setelah suhu stabil minimal 30 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila cuci kondensor menurunkan suhu kondensasi 6 K, penurunan daya nyata sekitar 12%–15% pada power analyzer membuktikan efektivitas pekerjaan servis. Latihan: sebutkan 3 data minimal yang wajib dicantumkan kontraktor dalam berita acara servis efisiensi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur verifikasi IPMVP formal penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus diagnosis-perbaikan-verifikasi Bab 10 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menerima laporan servis hanya berisi kalimat &#x27;unit sudah dicuci dan dingin&#x27; tanpa satu pun angka suhu atau arus listrik.</p>
  </details>

  <details>
  <summary><h3>F. Studi Kasus Mini: Pemulihan Sistem 100 kW</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13F berfokus pada studi kasus mini: pemulihan sistem 100 kw dalam kerangka kerugian energi akibat degradasi gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan lembar kerja ringkas dari kondisi awal boros hingga pemulihan penuh.</p>
  <h4>Poin bahasan</h4><p>Data awal: kondensor kotor (+6 K), duct bocor 20%, filter tersumbat; urutan intervensi bertahap; perbandingan kWh sebelum dan sesudah pemulihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan (%) = (P_awal − P_akhir) / P_awal × 100%; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat kondisi awal dan hitung beban daya, 2) hilangkan sumber kerugian satu per satu, 3) verifikasi daya akhir mendekati baseline 100 kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan beban dari 143,8 kW kembali ke sekitar 100 kW menghemat 43,8 kW; selama 2.500 jam/tahun penghematan mencapai 109.500 kWh atau Rp164.250.000/tahun pada Rp1.500/kWh. Latihan: hitung penghematan jika kebocoran duct baru berhasil ditekan dari 20% menjadi 10%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian teknis lapangan site-specific.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman kuantitatif paruh kedua sebelum masuk ke topik labelisasi energi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi beban ruangan saat membandingkan daya sebelum dan sesudah perbaikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Set-Point, Kontrol Otomatis, dan Perilaku Pengguna</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyoroti penghematan energi besar tanpa mengganti perangkat keras melalui penentuan suhu set-point yang rasional, jadwal mati-hidup, dan kendali pintar.</p>

  <details>
  <summary><h3>A. Aturan Praktis Kenaikan Set-Point Suhu Ruang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14A berfokus pada aturan praktis kenaikan set-point suhu ruang dalam kerangka set-point, kontrol otomatis, dan perilaku pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi penghematan energi untuk setiap kenaikan 1 °C set-point suhu ruangan.</p>
  <h4>Poin bahasan</h4><p>Rentang kenyamanan termal tropis (24–26 °C pada RH 50%–60%); penurunan beban transmisi dinding dan penurunan rasio kompresi.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE/ΔT_set ≈ −5% hingga −8% per +1 °C kenaikan suhu ruang; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) evaluasi suhu set-point aktual ruangan, 2) naikkan bertahap 0,5–1 °C sambil memantau keluhan kenyamanan, 3) batasi rentang remoter/termostat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan suhu ruang kantor dari 21 °C ke 24 °C (+3 °C) berpotensi memangkas konsumsi listrik pendinginan sekitar 15%–22% tanpa biaya modal sama sekali. Latihan: estimasi penghematan minimal pada tagihan AC Rp100 juta/tahun bila suhu dinaikkan 2 °C (gunakan 6%/°C, kunci: Rp12 juta/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas indeks kenyamanan termal PMV/PPD secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi tindakan no-cost utama dari Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menyetel AC di ruang rapat ke 16 °C dengan harapan ruangan cepat dingin padahal laju pendinginan awal kompresor tetap sama.</p>
  </details>

  <details>
  <summary><h3>B. Reset Suhu Air Dingin (CHWST Reset) pada Beban Parsial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14B berfokus pada reset suhu air dingin (chwst reset) pada beban parsial dalam kerangka set-point, kontrol otomatis, dan perilaku pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghemat daya kompresor chiller saat beban luar ruangan menurun dengan menaikkan LWT evaporator.</p>
  <h4>Poin bahasan</h4><p>Kaitan suhu evaporasi lebih tinggi dengan kenaikan COP; syarat batas dehumidifikasi (jangan melampaui suhu titik embun koil); pemicu reset berbasis suhu luar atau bukaan katup AHU.</p>
  <h4>Definisi &amp; notasi</h4><p>T_lift = T_cond − T_evap; kenaikan CHWST +1 K menghemat sekitar 2%–3% daya kompresor; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan suhu air dingin desain (mis. 6,7 °C), 2) saat beban turun &lt; 70%, naikkan bertahap ke 8–9 °C, 3) pantau kelembapan ruang agar tetap ≤ 60% RH.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan CHWST dari 6,7 °C ke 8,7 °C (+2 K) pada jam pagi dan sore hari dapat menghemat daya kompresor chiller sekitar 4%–6% secara aman bila RH tetap terkendali. Latihan: sebutkan satu ruangan di gedung yang tidak aman diberi reset CHWST tinggi tanpa kontrol kelembapan.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang logika pemrograman DDC/BAS reset otomatis.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan konsep relief suhu air kondensor di Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan CHWST terlalu tinggi di iklim lembap pantai sehingga ruangan terasa gerah dan berisiko tumbuh jamur.</p>
  </details>

  <details>
  <summary><h3>C. Penjadwalan (Scheduling) dan Pre-Cooling Gedung</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14C berfokus pada penjadwalan (scheduling) dan pre-cooling gedung dalam kerangka set-point, kontrol otomatis, dan perilaku pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoptimalkan waktu nyala dan mati sistem pendingin untuk menghindari beban puncak dan jam kosong.</p>
  <h4>Poin bahasan</h4><p>Manfaat mematikan chiller 30–60 menit sebelum jam pulang kantor (coasting) memanfaatkan inersia termal gedung; risiko pre-cooling berlebihan.</p>
  <h4>Definisi &amp; notasi</h4><p>t_coast = durasi pendinginan sisa setelah kompresor mati (menit); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan jam masuk dan keluar penghuni, 2) uji mematikan kompresor 30 menit lebih awal sambil membiarkan kipas tetap jalan, 3) verifikasi kenaikan suhu ruang ≤ 1–1,5 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mematikan unit chiller 45 menit lebih awal pada kantor 8 jam mengurangi waktu operasi harian hampir 9% tanpa mengorbankan kenyamanan saat jam pulang. Latihan: hitung kWh yang dihemat pada chiller 200 kW bila waktu mati dipercepat 0,5 jam/hari × 250 hari (kunci: 25.000 kWh/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem penyimpanan energi termal es (ice thermal storage) penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penurunan beban dasar malam di Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan AC ruang rapat kosong sejak pukul 07.00 pagi hanya untuk rapat yang baru dimulai pukul 13.00.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh Infiltrasi Pintu Terbuka dan Tirai Udara</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14D berfokus pada pengaruh infiltrasi pintu terbuka dan tirai udara dalam kerangka set-point, kontrol otomatis, dan perilaku pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur pemborosan energi akibat pintu kaca yang sering terbuka atau tidak menggunakan air curtain.</p>
  <h4>Poin bahasan</h4><p>Masuknya udara luar panas dan lembap langsung membebani kapasitas laten dan sensibel; peran door closer dan tirai udara (air curtain) pada toko/restoran.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_inf = m_dot_inf × (h_luar − h_dalam); rujukan McQuiston et al. (2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) amati durasi pintu terbuka per jam, 2) pasang penutup pintu otomatis atau tirai udara berkecepatan memadai, 3) hitung penurunan beban AC setelah perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada toko ritel di iklim lembap, membiarkan pintu depan terbuka sepanjang hari dapat memaksa AC bekerja 30%–50% lebih berat dan gagal mencapai set-point 24 °C. Latihan: jelaskan mengapa air curtain tidak efektif jika dipasang di luar garis kusen pintu yang berangin kencang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendesain aliran jet CFD tirai udara industri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kebiasaan operasional pengguna dengan beban laten ruang.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitas AC dua kali lebih besar untuk melawan panas dari pintu yang sengaja diganjal terbuka.</p>
  </details>

  <details>
  <summary><h3>E. Edukasi Penghuni dan Batasan Pengendali Termostat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14E berfokus pada edukasi penghuni dan batasan pengendali termostat dalam kerangka set-point, kontrol otomatis, dan perilaku pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kebijakan tata kelola suhu ruang agar penghematan tidak dibatalkan oleh perilaku penghuni.</p>
  <h4>Poin bahasan</h4><p>Pembatasan rentang suhu pada termostat digital (mis. 23–26 °C); penutupan tirai jendela di sisi barat saat sore hari; sosialisasi penggunaan kipas angin pendamping (air movement).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_nyaman ≈ +1,5 hingga +2,0 °C terasa lebih sejuk dengan kecepatan udara ruang 0,5–0,8 m/s; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan kebijakan suhu gedung tertulis, 2) kunci rentang minimum pada termostat area publik, 3) libatkan kipas sirkulasi berdaya rendah (30–50 W) untuk kenyamanan tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengombinasikan set-point AC 26 °C dengan kipas sirkulasi 40 W sering terasa sama sejuknya dengan AC 24 °C tanpa kipas, namun memangkas listrik AC secara nyata. Latihan: susun satu halaman panduan ringkas penghematan AC untuk karyawan kantor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas psikologi perilaku organisasi secara teoretis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka pembahasan kebijakan labelisasi energi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan remote control AC terbuka bebas di area umum sehingga suhu sering diputar ke batas minimum 16 °C.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pengantar Labelisasi Energi: SNI, Tanda Hemat Energi, dan ENERGY STAR</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar praktis membaca label efisiensi resmi di Indonesia (Permen ESDM No. 14 Tahun 2021) dan pembanding internasional ENERGY STAR tanpa menggantikan dokumen sertifikasi penuh.</p>

  <details>
  <summary><h3>A. Kerangka Regulasi SKEM dan Label Tanda Hemat Energi di Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15A berfokus pada kerangka regulasi skem dan label tanda hemat energi di indonesia dalam kerangka pengantar labelisasi energi: sni, tanda hemat energi, dan energy star.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami tujuan Standar Kinerja Energi Minimum (SKEM) dan sistem bintang pada kemasan AC.</p>
  <h4>Poin bahasan</h4><p>Landasan hukum Permen ESDM No. 14 Tahun 2021 (yang mencabut Permen ESDM No. 57 Tahun 2017 untuk AC); kewajiban Sertifikat Hemat Energi dari LSPro terakreditasi KAN.</p>
  <h4>Definisi &amp; notasi</h4><p>SKEM = batas minimum efisiensi wajib edar; Tanda Bintang 1–5 = tingkat hemat energi relatif produk; rujukan Permen ESDM No. 14 (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa keaslian stiker Label Tanda Hemat Energi pada unit/kemasan, 2) baca angka CSPF (bukan hanya jumlah bintang), 3) bandingkan kapasitas pendinginan (BTU/h atau kW) dengan ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua AC yang sama-sama berlabel bintang tinggi dapat memiliki perbedaan angka CSPF signifikan — selalu pakai angka CSPF sebagai input hitungan kWh Bab 12. Latihan: jelaskan fungsi SKEM bagi konsumen dan pemerintah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas prosedur pengajuan sertifikasi LSPro atau pasal sanksi hukum secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus CSPF ISO 16358-1 dari Bab 2B ke label konsumen Indonesia.</p>
  <h4>Kesalahan umum</h4><p>Memilih AC hanya dari banyaknya gambar bintang tanpa membandingkan angka CSPF dan kapasitas ruang.</p>
  </details>

  <details>
  <summary><h3>B. Cara Membaca Parameter Teknis pada Stiker Label AC</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15B berfokus pada cara membaca parameter teknis pada stiker label ac dalam kerangka pengantar labelisasi energi: sni, tanda hemat energi, dan energy star.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak data wajib dari label efisiensi untuk perhitungan biaya operasi tahunan.</p>
  <h4>Poin bahasan</h4><p>Informasi utama pada label: merek/model, tipe (inverter/non-inverter), kapasitas pendinginan (BTU/h dan W), konsumsi daya listrik (W), nilai CSPF, dan estimasi konsumsi energi.</p>
  <h4>Definisi &amp; notasi</h4><p>CSPF_label = nilai efisiensi musiman terdaftar (W/W); P_rated = daya uji T1 (W); rujukan Permen ESDM No. 14 (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) verifikasi kecocokan nomor model pada stiker dengan unit fisik, 2) hitung ulang estimasi kWh menggunakan jam pakai aktual Anda sendiri, 3) catat selisih daya dengan unit pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: angka estimasi kWh/tahun pada label memakai jam operasi standar uji; jika rumah Anda hanya menyalakan AC 6 jam/hari, sesuaikan proporsional terhadap jam aktual. Latihan: sebutkan 4 informasi wajib pada Label Tanda Hemat Energi AC.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan salinan grafis resmi stiker kementerian.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data input langsung bagi rumus Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan estimasi biaya listrik label secara kaku untuk penggunaan komersial 16 jam/hari.</p>
  </details>

  <details>
  <summary><h3>C. Mengenal Label ENERGY STAR dan Pembanding Global</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15C berfokus pada mengenal label energy star dan pembanding global dalam kerangka pengantar labelisasi energi: sni, tanda hemat energi, dan energy star.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan skema sukarela ENERGY STAR (AS) dan standar regional lain dari regulasi wajib Indonesia.</p>
  <h4>Poin bahasan</h4><p>Status ENERGY STAR sebagai label sukarela berkinerja atas; metrik utama berbasis SEER2/EER2 (AS); perbandingan singkat dengan label NEA Singapura dan MEPS Australia.</p>
  <h4>Definisi &amp; notasi</h4><p>SEER2 = Seasonal Energy Efficiency Ratio edisi uji terbaru (BTU/(W·h)); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali negara asal standar uji pada brosur produk impor, 2) jangan mencampur skor bintang lintas negara secara langsung, 3) utamakan label resmi nasional untuk produk edar lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: produk impor dengan klaim ENERGY STAR tetap harus memenuhi SKEM dan Label Tanda Hemat Energi resmi saat diperdagangkan di wilayah Indonesia. Latihan: jelaskan perbedaan antara label wajib (MEPS/SKEM) dan label sukarela (ENERGY STAR).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persyaratan teknis penuh setiap versi spesifikasi ENERGY STAR.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab 15A–15B dengan perspektif label internasional.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka bintang pada brosur luar negeri otomatis setara dengan jumlah bintang label ESDM.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari Jebakan Pemasaran dan Klaim &#x27;Hemat 70%&#x27;</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15D berfokus pada menghindari jebakan pemasaran dan klaim &#x27;hemat 70%&#x27; dalam kerangka pengantar labelisasi energi: sni, tanda hemat energi, dan energy star.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi klaim iklan AC hemat energi secara objektif berbasis perhitungan teknik.</p>
  <h4>Poin bahasan</h4><p>Perbedaan klaim penghematan vs unit tua 15 tahun lalu (tidak setara), vs unit baru standar, atau hanya aktif pada mode &#x27;Eco&#x27; yang membatasi kapasitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat_relatif = (1 − CSPF_lama / CSPF_baru) × 100%; rujukan ISO 16358-1 (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) minta dasar pembanding klaim iklan (baseline unit apa?), 2) uji selisih memakai CSPF aktual kedua unit, 3) abaikan klaim yang tidak menyertakan kondisi suhu dan jam kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan CSPF dari 3,1 ke 5,4 secara matematis menghasilkan penghematan (1 − 3,1/5,4) = 42,6%, bukan 70% seperti kerap tertulis di materi promosi mode eco terbatas. Latihan: hitung penghematan maksimum teoretis bila CSPF naik dari 3,5 ke 5,0 (kunci: 30,0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi hukum periklanan konsumen.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi jembatan menuju standar efisiensi minimum di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai klaim penghematan di brosur iklan tanpa mengecek basis pembandingnya.</p>
  </details>

  <details>
  <summary><h3>E. Peran Labelisasi dalam Pengadaan Gedung dan Proyek</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15E berfokus pada peran labelisasi dalam pengadaan gedung dan proyek dalam kerangka pengantar labelisasi energi: sni, tanda hemat energi, dan energy star.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan syarat efisiensi minimum (CSPF/IPLV) secara jelas ke dalam dokumen spesifikasi teknis pengadaan.</p>
  <h4>Poin bahasan</h4><p>Menulis ambang angka terukur (bukan sekadar &#x27;hemat energi&#x27;); mewajibkan bukti sertifikat uji sah; evaluasi gabungan harga beli dan estimasi kWh 5–10 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Min_CSPF / Min_IPLV = ambang penerimaan tender; rujukan Permen ESDM No. 14 (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan ambang minimum CSPF/IPLV untuk tiap kelas kapasitas, 2) wajibkan lampiran lembar data resmi 4 titik beban untuk chiller, 3) beri bobot biaya siklus hidup dalam penilaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti frasa kabur &#x27;AC harus hemat energi&#x27; menjadi &#x27;AC split inverter dengan CSPF ≥ 5,0 dan bersertifikat Label Tanda Hemat Energi resmi&#x27; membuat penawaran dapat diaudit secara adil. Latihan: susun satu paragraf syarat efisiensi teknis untuk pengadaan 20 unit AC split 1,5 PK.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen lelang pengadaan barang/jasa pemerintah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan label energi dengan keputusan investasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan kriteria pemenang pengadaan murni dari harga beli terendah tanpa syarat CSPF/IPLV minimum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Standar Efisiensi dan Kode Bangunan Hijau (Ringkasan Teknis)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum peran kode bangunan hemat energi seperti ASHRAE 90.1 dan SNI 6390 sebagai rujukan ambang efisiensi sistem tata udara.</p>

  <details>
  <summary><h3>A. Pengantar ASHRAE 90.1 sebagai Acuan Efisiensi Global</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16A berfokus pada pengantar ashrae 90.1 sebagai acuan efisiensi global dalam kerangka standar efisiensi dan kode bangunan hijau (ringkasan teknis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali struktur tabel batas efisiensi minimum peralatan HVAC pada ASHRAE 90.1.</p>
  <h4>Poin bahasan</h4><p>Peran ambang minimum beban penuh (COP/EER) dan beban parsial (IPLV/SEER); pembaruan berkala edisi setiap 3 tahun; pembedaan air-cooled dan water-cooled chiller.</p>
  <h4>Definisi &amp; notasi</h4><p>Path A (optimasi beban penuh) vs Path B (optimasi IPLV beban parsial); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) klasifikasikan jenis dan kapasitas peralatan, 2) pilih Path A atau Path B sesuai profil iklim/beban gedung, 3) cocokkan nilai katalog terhadap tabel edisi standar yang disyaratkan proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gedung perkantoran berjam beban parsial tinggi biasanya lebih cocok mematuhi Path B (fokus IPLV lebih ketat dengan sedikit kelonggaran pada 100% beban penuh). Latihan: jelaskan kapan Path A lebih relevan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin seluruh tabel angka ASHRAE 90.1 edisi berhak cipta.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi IPLV Bab 3F dengan konteks kode bangunan internasional.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai ambang edisi lama (mis. 2007) untuk proyek bangunan baru yang mensyaratkan kepatuhan edisi terbaru.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Efisiensi Sistem Tata Udara dalam Konteks SNI 6390</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16B berfokus pada konsep efisiensi sistem tata udara dalam konteks sni 6390 dalam kerangka standar efisiensi dan kode bangunan hijau (ringkasan teknis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip umum konservasi energi sistem tata udara pada bangunan gedung di Indonesia.</p>
  <h4>Poin bahasan</h4><p>Ruang lingkup konservasi energi sisi beban, pemilihan peralatan efisien, isolasi duct/pipa, dan efisiensi pompa/kipas; sinergi dengan SNI 6389 selubung bangunan.</p>
  <h4>Definisi &amp; notasi</h4><p>OTTV = Overall Thermal Transfer Value (selubung bangunan sebagai penentu beban puncak); rujukan Stoecker &amp; Jones (1982).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tekan beban panas masuk dari selubung bangunan terlebih dahulu, 2) pilih peralatan dengan efisiensi memenuhi standar nasional, 3) pastikan isolasi dan kendali berjalan benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan panas matahari masuk melalui kaca barat menggunakan shading/film membuat kapasitas chiller yang diperlukan lebih kecil sehingga biaya modal maupun listrik turun permanen. Latihan: sebutkan 3 subsistem tata udara yang memengaruhi kepatuhan efisiensi bangunan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pasal per pasal SNI 6390 secara hukum maupun mengutip angka tabel spesifik yang tidak terverifikasi di sini.</p>
  <h4>Keterkaitan</h4><p>Menjaga kesesuaian konteks lokal Indonesia bersama Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan chiller sangat efisien pada bangunan berkaca penuh tanpa perlindungan panas matahari.</p>
  </details>

  <details>
  <summary><h3>C. Desain Beban Puncak vs Beban Parsial dalam Kode Hijau</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16C berfokus pada desain beban puncak vs beban parsial dalam kode hijau dalam kerangka standar efisiensi dan kode bangunan hijau (ringkasan teknis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sertifikasi bangunan hijau menilai simulasi tahunan, bukan hanya brosur nominal.</p>
  <h4>Poin bahasan</h4><p>Konsep baseline building vs proposed building; peran pemodelan energi tahunan untuk menghitung persentase penghematan biaya listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan (%) = (Biaya_baseline − Biaya_proposed) / Biaya_baseline × 100%; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bangun model baseline sesuai efisiensi minimum kode, 2) terapkan peningkatan efisiensi usulan (inverter, VFD, CHWST reset), 3) laporkan selisih energi tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bangunan usulan yang mengombinasikan chiller IPLV tinggi, pompa VFD, dan isolasi baik dapat menekan konsumsi energi HVAC 18%–30% di bawah model baseline. Latihan: sebutkan dua kesalahan umum saat membandingkan model proposed dengan baseline.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem poin sertifikasi GREENSHIP atau LEED secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjembatani standar peralatan Bab 15–16 ke analisis siklus hidup Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengubah asumsi jam operasional antara model baseline dan model proposed sehingga klaim penghematan tidak sahih.</p>
  </details>

  <details>
  <summary><h3>D. Peran Komisioning (Commissioning) dalam Menjaga Kepatuhan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16D berfokus pada peran komisioning (commissioning) dalam menjaga kepatuhan dalam kerangka standar efisiensi dan kode bangunan hijau (ringkasan teknis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa desain efisien gagal mencapai angka standar tanpa pengujian serah terima.</p>
  <h4>Poin bahasan</h4><p>Kesenjangan performa (performance gap) antara dokumen desain dan operasi nyata; verifikasi balance air/udara, set-point kontrol, dan sensor sebelum serah terima.</p>
  <h4>Definisi &amp; notasi</h4><p>TAB = Testing, Adjusting, and Balancing; rujukan McQuiston et al. (2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) siapkan daftar periksa fungsi (functional performance test), 2) uji laju aliran air dan udara terhadap gambar desain, 3) dokumentasikan hasil sebagai baseline pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup air dingin yang terbalik atau sensor suhu yang belum terkalibrasi saat serah terima bisa menghapus setengah penghematan desain chiller baru sejak hari pertama operasi. Latihan: sebutkan 3 item wajib saat uji komisioning efisiensi AC/chiller.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci protokol komisioning ASHRAE Guideline 0 secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain standar (Bab 16) dengan praktik pengukuran (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan gedung baru hanya berdasarkan uji nyala &#x27;mesin hidup dan udara dingin&#x27; tanpa verifikasi debit dan daya listrik.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Kepatuhan Efisiensi untuk Pemilik Aset</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16E berfokus pada ringkasan kepatuhan efisiensi untuk pemilik aset dalam kerangka standar efisiensi dan kode bangunan hijau (ringkasan teknis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar periksa satu halaman bagi pemilik bangunan sebelum menyetujui pembelian sistem.</p>
  <h4>Poin bahasan</h4><p>Lima pertanyaan kunci: apakah kapasitas wajar (tidak oversize)? Apakah CSPF/IPLV/NPLV terverifikasi? Apakah daya bantu tercakup? Apakah jadwal perawatan terdefinisi? Apakah ada data baseline komisioning?</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist verifikasi 5 pilar efisiensi; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa setiap item sebelum penandatanganan PO, 2) minta klarifikasi tertulis bila ada data hilang, 3) arsipkan sebagai dasar kontrak pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menanyakan angka NPLV kondisi tropis sebelum membeli chiller dapat mencegah kesalahan spesifikasi bernilai ratusan juta rupiah sepanjang umur pakai. Latihan: sesuaikan 5 pertanyaan tersebut untuk pembelian AC split rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan tinjauan hukum kontrak konstruksi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka analisis finansial payback di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui perubahan merek unit di lapangan (value engineering) hanya berdasar harga lebih murah tanpa mengecek ulang IPLV/CSPF.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Perhitungan Payback Penggantian Unit Lama</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara menghitung masa pengembalian modal (Simple Payback Period) dan nilai bersih sederhana untuk memutuskan kapan mengganti AC atau chiller tua dengan unit berefisiensi tinggi.</p>

  <details>
  <summary><h3>A. Rumus Simple Payback Period (SPB) Penggantian Unit</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17A berfokus pada rumus simple payback period (spb) penggantian unit dalam kerangka perhitungan payback penggantian unit lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa tahun yang dibutuhkan agar penghematan listrik menutup selisih investasi awal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan biaya penggantian penuh vs selisih biaya (incremental cost) bila unit lama memang sudah rusak dan harus diganti; peran penghematan OPEX tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>SPB = Investasi_bersih / Penghematan_Tahunan (tahun); rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung selisih biaya modal (unit efisien dikurangi unit standar/sisa nilai unit lama), 2) hitung penghematan listrik dan perawatan per tahun dari Bab 12, 3) bagi investasi dengan penghematan tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih biaya investasi AC 2 PK inverter hemat energi Rp4.500.000 dengan penghematan listrik Rp1.759.430/tahun menghasilkan SPB = 2,56 tahun. Latihan: hitung SPB untuk Chiller B vs A dengan selisih CAPEX Rp1,2 miliar dan penghematan Rp318.657.386/tahun (kunci: 3,77 tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan evaluasi DCF/IRR korporat penuh (milik rumpun Manajemen Aset).</p>
  <h4>Keterkaitan</h4><p>Mengubah seluruh hasil finansial Bab 12 menjadi angka keputusan investasi.</p>
  <h4>Kesalahan umum</h4><p>Memakai seluruh harga beli unit baru sebagai pembilang ketika unit lama sudah rusak berat dan tetap harus diganti dengan unit baru.</p>
  </details>

  <details>
  <summary><h3>B. Memperhitungkan Biaya Pembongkaran dan Nilai Sisa (Salvage Value)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17B berfokus pada memperhitungkan biaya pembongkaran dan nilai sisa (salvage value) dalam kerangka perhitungan payback penggantian unit lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyempurnakan angka investasi awal dengan memasukkan biaya instalasi ulang dan hasil jual unit bekas.</p>
  <h4>Poin bahasan</h4><p>Biaya derek/rigging, pembuangan aman (recovery refrigeran), modifikasi pipa/duct; pengurangan nilai rongsokan/jual bekas unit lama yang masih berfungsi.</p>
  <h4>Definisi &amp; notasi</h4><p>CAPEX_bersih = Harga_baru + Biaya_bongkar_pasang − Nilai_sisa_lama; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) daftar seluruh biaya pendukung instalasi, 2) tambahkan estimasi biaya recovery refrigeran sesuai standar, 3) kurangi nilai jual kembali unit lama yang realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika penggantian chiller membutuhkan biaya modifikasi pipa Rp150 juta dan nilai jual bekas Rp80 juta, CAPEX bersih bertambah Rp70 juta di atas selisih harga unit. Latihan: hitung dampak perubahan CAPEX tersebut pada SPB chiller Bab 17A (kunci: naik sekitar 0,22 tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perlakuan akuntansi penyusutan aset tetap (depresiasi).</p>
  <h4>Keterkaitan</h4><p>Menjaga realisme angka pembilang pada rumus Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya rigging, listrik baru, dan pipa sehingga proyek penggantian membengkak melebihi anggaran.</p>
  </details>

  <details>
  <summary><h3>C. Keterbatasan Simple Payback dan Pengenalan LCC Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17C berfokus pada keterbatasan simple payback dan pengenalan lcc sederhana dalam kerangka perhitungan payback penggantian unit lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa SPB saja tidak cukup bila dua pilihan memiliki umur pakai berbeda.</p>
  <h4>Poin bahasan</h4><p>SPB mengabaikan arus kas setelah modal kembali, nilai waktu uang (diskonto), dan perbedaan biaya pemeliharaan jangka panjang; pengantar Life Cycle Cost (LCC) sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>LCC_sederhana = CAPEX + Σ[OPEX_t / (1 + r)^t]; r = tingkat diskonto; rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan SPB sebagai saringan cepat, 2) untuk keputusan besar (&gt; Rp100 juta), hitung LCC 10–15 tahun dengan tingkat diskonto wajar, 3) pilih alternatif dengan LCC terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit AC murah dengan SPB cepat namun berumur pakai 6 tahun bisa memiliki LCC 12 tahun lebih mahal dibanding unit inverter tahan 12 tahun karena harus dibeli dua kali. Latihan: sebutkan dua kelemahan utama metode Simple Payback.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan analisis pemodelan pajak maupun pendanaan utang/leasing.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metrik payback Bab 17A dengan pandangan siklus hidup penuh.</p>
  <h4>Kesalahan umum</h4><p>Menolak proyek penggantian chiller berumur 15 tahun dengan SPB 3,8 tahun padahal biaya perawatannya sudah tidak masuk akal.</p>
  </details>

  <details>
  <summary><h3>D. Sensitivitas Payback terhadap Jam Kerja dan Tarif Listrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17D berfokus pada sensitivitas payback terhadap jam kerja dan tarif listrik dalam kerangka perhitungan payback penggantian unit lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana jam operasi menentukan kelayakan ekonomi penggantian unit.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tajam antara ruang rapat yang hanya dipakai 2 jam/hari vs rumah sakit/data center 24 jam/hari; pengaruh kenaikan tarif listrik tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>SPB_sens = CAPEX / (ΔE_per_jam × t_operasi × Tarif); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) buat tabel matriks SPB terhadap variasi jam operasi (1.500, 3.000, 6.000 jam/tahun), 2) tandai batas waktu kelayakan manajemen (mis. ≤ 4 tahun), 3) fokuskan dana penggantian pada unit berjam kerja tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih harga chiller Rp1,2 miliar dengan SPB 3,77 tahun pada 3.000 jam/tahun membaik drastis menjadi hanya 1,88 tahun pada fasilitas 6.000 jam/tahun! Latihan: hitung SPB AC 2 PK Rp4.500.000 jika hanya dipakai 1.200 jam/tahun (kunci: 5,12 tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membuat simulasi Monte Carlo probabilistik.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis sensitivitas Bab 12E dengan keputusan penggantian aset.</p>
  <h4>Kesalahan umum</h4><p>Mengganti semua AC gedung sekaligus padahal unit di ruang tamu jarang sekali dinyalakan.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus Keputusan Penggantian AC Split &amp; Chiller Tua</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17E berfokus pada studi kasus keputusan penggantian ac split &amp; chiller tua dalam kerangka perhitungan payback penggantian unit lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan panduan alur keputusan lengkap dari kondisi awal hingga rekomendasi eksekusi.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: verifikasi data unit lama; Tahap 2: cek apakah perbaikan murah cukup; Tahap 3: hitung penghematan dan SPB penggantian; Tahap 4: pertimbangkan risiko refrigeran (R22/R410A) dan ketersediaan suku cadang.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan berbasis skor gabungan: SPB + sisa umur teknis + risiko refrigeran; rujukan Silberstein et al. (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kumpulkan data kWh dan riwayat servis 2 tahun, 2) bandingkan biaya peremajaan vs ganti baru, 3) susun rekomendasi bertahap per prioritas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller R22 berumur 17 tahun dengan koil bocor dan COP turun 25% lebih layak segera diganti dengan unit baru berefisiensi tinggi ketimbang terus ditambal dengan gas langka berharga mahal. Latihan: buat kerangka rekomendasi 3 poin untuk manajemen gedung.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun studi kelayakan investasi formal tingkat direksi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka pembahasan dampak lingkungan Bab 18–19.</p>
  <h4>Kesalahan umum</h4><p>Menunda penggantian unit tua yang sudah boros listrik selama bertahun-tahun hanya untuk menghemat kas kecil tahun ini.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Dampak Lingkungan Siklus Hidup: GWP dan Kebocoran Refrigeran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggeser lensa dari rupiah ke emisi karbon (kg CO2-ekuivalen), menjelaskan mengapa konsumsi listrik (emisi tidak langsung) dan kebocoran refrigeran (emisi langsung) harus dihitung bersama.</p>

  <details>
  <summary><h3>A. ODP, GWP, dan Pergeseran Regulasi Refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18A berfokus pada odp, gwp, dan pergeseran regulasi refrigeran dalam kerangka dampak lingkungan siklus hidup: gwp dan kebocoran refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan potensi perusakan ozon (ODP) dan potensi pemanasan global (GWP) dalam memilih refrigeran.</p>
  <h4>Poin bahasan</h4><p>Konteks Protokol Montreal dan Amandemen Kigali; contoh nilai GWP 100-tahun (AR4): R22 = 1.810, R410A = 2.088, R134a = 1.430, R32 = 675, R290/CO2 ≈ 3/1.</p>
  <h4>Definisi &amp; notasi</h4><p>GWP = Global Warming Potential relatif terhadap CO2 (horizon 100 tahun); ODP = Ozone Depletion Potential; rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat jenis dan massa muatan refrigeran (m dalam kg), 2) identifikasi nilai GWP berdasarkan laporan IPCC acuan (AR4/AR5/AR6 secara konsisten), 3) kalikan keduanya untuk mengetahui potensi bahaya jika seluruh muatan terlepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1 kg R410A (GWP 2.088) yang terlepas ke atmosfer setara pemanasan lebih dari 2 ton gas CO2 — setara 3× lipat dampak 1 kg R32 (GWP 675). Latihan: hitung setara CO2 jika 5 kg R410A terlepas seluruhnya (kunci: 10.440 kg CO2e).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi mudah terbakar ASHRAE 34 (A2L/A3) secara mendalam (lihat Buku 50).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar kuantitatif menuju metode TEWI pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan nilai GWP dari laporan AR4 dan AR5 dalam satu tabel perbandingan tanpa penjelasan.</p>
  </details>

  <details>
  <summary><h3>B. Emisi Langsung akibat Kebocoran Operasi dan Akhir Umur</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18B berfokus pada emisi langsung akibat kebocoran operasi dan akhir umur dalam kerangka dampak lingkungan siklus hidup: gwp dan kebocoran refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi dampak kebocoran kronis tahunan dan pelepasan gas saat unit dibuang tanpa recovery.</p>
  <h4>Poin bahasan</h4><p>Tiga sumber emisi langsung: kebocoran mikro saat operasi, kegagalan katastropik/servis, dan sisa gas yang tidak ditarik saat dekomisioning; nilai recovery standar (α = 0,70 untuk &lt;100 kg, 0,95 untuk sistem besar).</p>
  <h4>Definisi &amp; notasi</h4><p>E_direct = GWP × m × (L × n + (1 − α)) (kg CO2e); rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan laju kebocoran tahunan L (fraksi/tahun), 2) hitung total kebocoran selama n tahun umur pakai, 3) tambahkan fraksi tidak terpulihkan (1 − α) pada akhir umur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: AC R410A (GWP 2.088, m = 1,20 kg, n = 10 tahun, L = 5%/tahun, α = 0,70) menghasilkan emisi langsung 2.088 × 1,20 × (0,50 + 0,30) = 2.004,5 kg CO2e. Latihan: hitung emisi langsung untuk unit R32 (GWP 675, m = 0,96 kg) dengan parameter sama (kunci: 518,4 kg CO2e).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode verifikasi karbon untuk pasar perdagangan emisi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan logbook top-up Bab 7F langsung dengan jejak karbon.</p>
  <h4>Kesalahan umum</h4><p>Melupakan fraksi kehilangan akhir umur pakai (1 − α) saat membuang AC rusak tanpa alat recovery.</p>
  </details>

  <details>
  <summary><h3>C. Emisi Tidak Langsung dari Konsumsi Listrik Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18C berfokus pada emisi tidak langsung dari konsumsi listrik jaringan dalam kerangka dampak lingkungan siklus hidup: gwp dan kebocoran refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jejak karbon operasional yang berasal dari pembangkit listrik PLN/jaringan lokal.</p>
  <h4>Poin bahasan</h4><p>Peran faktor emisi jaringan (β dalam kg CO2e/kWh); perbedaan negara berbasis batu bara (tinggi) vs hidro/nuklir (rendah); dampak efisiensi CSPF/IPLV pada emisi karbon.</p>
  <h4>Definisi &amp; notasi</h4><p>E_indirect = E_annual × β × n (kg CO2e); rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil E_annual (kWh/tahun) dari Bab 12, 2) tentukan faktor emisi jaringan listrik lokal β, 3) kalikan dengan umur operasi n tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan β ilustratif 0,78 kg CO2e/kWh selama 10 tahun, AC R410A lama (2.858,7 kWh/tahun) memicu 22.297,9 kg CO2e emisi tidak langsung, sedangkan AC R32 inverter (1.641,1 kWh/tahun) hanya 12.800,7 kg CO2e. Latihan: hitung emisi tidak langsung jika jaringan beralih ke energi bersih dengan β = 0,30 kg CO2e/kWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan faktor emisi grid nasional terbaru yang dirilis tiap tahun oleh kementerian terkait.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keterkaitan erat antara penghematan Rupiah dan penurunan emisi karbon.</p>
  <h4>Kesalahan umum</h4><p>Berfokus 100% pada penggantian refrigeran ber-GWP rendah sementara mengabaikan efisiensi listrik yang buruk.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan Porsi Emisi Langsung vs Tidak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18D berfokus pada perbandingan porsi emisi langsung vs tidak langsung dalam kerangka dampak lingkungan siklus hidup: gwp dan kebocoran refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan efisiensi listrik mendominasi total dampak dan kapan kebocoran menjadi ancaman utama.</p>
  <h4>Poin bahasan</h4><p>Analisis rasio E_direct / TEWI pada jaringan listrik berbasis fosil vs energi terbarukan; kasus khusus rak pendingin supermarket yang memiliki laju kebocoran tinggi (10%–15%/tahun).</p>
  <h4>Definisi &amp; notasi</h4><p>Share_direct = E_direct / (E_direct + E_indirect) × 100%; rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung kedua komponen emisi, 2) bandingkan persentasenya, 3) fokuskan mitigasi pada komponen penyumbang terbesar terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada AC R410A (10 tahun, L=5%, β=0,78), emisi langsung hanya 8,2% (2.004,5 kg) sedangkan emisi listrik mencapai 91,8% (22.297,9 kg)! Pada unit R32, porsi emisi langsung menyusut ke 3,9%. Latihan: hitung porsi emisi langsung jika laju kebocoran R410A melonjak menjadi 15%/tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan studi LCA ISO 14040 penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan interpretasi strategis pada perhitungan TEWI di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira beralih dari R410A ke R32 dengan mengorbankan COP tetap selalu lebih ramah lingkungan di jaringan listrik berbasis batu bara.</p>
  </details>

  <details>
  <summary><h3>E. Dampak Servis Tanpa Recovery terhadap Lingkungan dan Hukum</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18E berfokus pada dampak servis tanpa recovery terhadap lingkungan dan hukum dalam kerangka dampak lingkungan siklus hidup: gwp dan kebocoran refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsekuensi pelepasan sengaja refrigeran (venting) saat pembongkaran atau perbaikan unit.</p>
  <h4>Poin bahasan</h4><p>Kewajiban praktik recovery &amp; recycling; kehilangan nilai tambah gas daur ulang; etika profesi teknisi refrigerasi.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔEmisi_vent = GWP × m × α (kg CO2e); rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) siapkan tabung recovery dan mesin recovery sebelum membuka rangkaian, 2) tarik gas hingga tekanan negatif yang disyaratkan, 3) kirim gas kotor ke fasilitas reklamasi resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melepas sengaja 10 kg R410A ke udara saat membongkar unit rusak membuang setara 20,88 ton CO2 — setara mengemudi mobil bensin sejauh puluhan ribu kilometer. Latihan: sebutkan 3 peralatan minimum untuk menjalankan prosedur recovery.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketentuan pidana lingkungan per negara secara pasal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kompetensi teknisi lapangan dengan tanggung jawab iklim.</p>
  <h4>Kesalahan umum</h4><p>Memotong pipa tembaga saat membongkar AC bekas dan membiarkan seluruh refrigeran menguap ke atmosfer.</p>
  </details>

  <details>
  <summary><h3>F. Mengurangi Muatan Refrigeran (Low-Charge Design)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18F berfokus pada mengurangi muatan refrigeran (low-charge design) dalam kerangka dampak lingkungan siklus hidup: gwp dan kebocoran refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau strategi desain modern yang memperkecil volume muatan demi menekan risiko kebocoran.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan penukar kalor microchannel; pemendekan jalur pipa cairan; penggunaan sistem sekunder (chilled water / brine) dibanding sistem DX jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>q_charge = m_refrigeran / Q_nominal (kg/kW); rujukan Stoecker (1998).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) evaluasi rasio kg/kW sistem usulan, 2) pertimbangkan arsitektur pipa pendek atau microchannel, 3) hitung penurunan potensi emisi langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengurangi muatan sistem dari 1,20 kg ke 0,96 kg (penurunan 20% seperti pada R32 vs R410A) secara langsung memangkas 20% potensi emisi kebocoran bahkan sebelum memperhitungkan perbedaan GWP. Latihan: bandingkan risiko lingkungan sistem DX panjang 100 m dengan sistem air dingin pada gedung bertingkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi header penukar kalor microchannel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan membuka integrasi penuh pada metode TEWI/LCCP di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih unit berjalur pipa sangat panjang tanpa memperhitungkan tambahan biaya dan risiko kebocoran muatan gas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Evaluasi Total Equivalent Warming Impact (TEWI) dan LCCP</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan penerapan praktis rumus TEWI (dan pengantar singkat LCCP) untuk membandingkan dua desain sistem pendingin secara adil dari sisi iklim.</p>

  <details>
  <summary><h3>A. Merumuskan TEWI Secara Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19A berfokus pada merumuskan tewi secara konsisten dalam kerangka evaluasi total equivalent warming impact (tewi) dan lccp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan seluruh emisi langsung dan tidak langsung menjadi satu metrik perbandingan yang dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Syarat utama perbandingan TEWI: beban pendinginan, lokasi iklim, jam kerja, dan umur sistem harus identik (equal duty and function).</p>
  <h4>Definisi &amp; notasi</h4><p>TEWI = [GWP·m·(L·n + (1 − α))] + [E_annual·β·n] (kg CO2e); rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) samakan duty dan umur pakai n, 2) masukkan asumsi GWP, m, L, α, E_annual, dan β dalam satu tabel transparan, 3) jumlahkan komponen langsung dan tidak langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: AC 2 PK R410A lama (CSPF 3,1) memiliki TEWI total 24.302,4 kg CO2e, sedangkan unit R32 inverter baru (CSPF 5,4) turun ke 13.319,1 kg CO2e (penurunan 45,2%!). Latihan: hitung selisih penurunan TEWI dalam kg CO2e per tahun (kunci: 1.098,3 kg CO2e/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim angka TEWI sebagai nilai jejak karbon absolut yang bebas ketidakpastian.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh rumus dari Bab 18B–18C.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan TEWI sebuah AC rumah dengan kulkas komersial yang memiliki fungsi dan siklus kerja berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Memahami Perbedaan TEWI vs LCCP</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19B berfokus pada memahami perbedaan tewi vs lccp dalam kerangka evaluasi total equivalent warming impact (tewi) dan lccp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan analisis sederhana TEWI sudah memadai dan kapan perlu diperluas ke LCCP.</p>
  <h4>Poin bahasan</h4><p>Cakupan tambahan LCCP (Life Cycle Climate Performance): emisi pembuatan komponen (baja/tembaga/aluminium), produksi dan transportasi refrigeran, serta pembongkaran akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>LCCP = TEWI + Emisi_manufaktur + Emisi_kimia_ref + Emisi_EOL; rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan TEWI untuk perbandingan teknis cepat di tingkat proyek, 2) ketahui bahwa pada sebagian besar sistem listrik berjam pakai tinggi, TEWI sudah mencakup &gt;85%–90% dampak total LCCP, 3) rujuk studi LCCP bila membandingkan material unit sangat berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi dua unit AC split seukuran yang berbeda refrigeran dan CSPF, ranking hasil perbandingan TEWI hampir selalu konsisten dengan LCCP. Latihan: sebutkan 2 sumber emisi tambahan yang masuk ke LCCP namun tidak ada di TEWI.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun inventaris LCA Cradle-to-Grave lengkap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas metodologis dari subbab 19A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perhitungan TEWI yang sederhana hanya karena menganggap tidak punya data lengkap emisi tambang baja pabrik.</p>
  </details>

  <details>
  <summary><h3>C. Uji Sensitivitas TEWI terhadap Laju Kebocoran dan Faktor Grid</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19C berfokus pada uji sensitivitas tewi terhadap laju kebocoran dan faktor grid dalam kerangka evaluasi total equivalent warming impact (tewi) dan lccp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kestabilan kesimpulan lingkungan jika asumsi lapangan meleset.</p>
  <h4>Poin bahasan</h4><p>Variasi laju kebocoran L (2%, 5%, 10%/tahun); variasi faktor emisi listrik β (mis. 0,25 vs 0,78 kg CO2e/kWh); penentuan pita ketidakpastian atas-bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>TEWI_rentang = [TEWI_rendah, TEWI_tinggi]; rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jalankan hitungan skenario optimistis (L rendah, β rendah) dan pesimistis (L tinggi, β tinggi), 2) cek apakah pemenang perbandingan berubah, 3) laporkan dalam bentuk rentang, bukan satu angka mutlak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika β turun drastis akibat dekarbonisasi jaringan listrik (mis. ke 0,10 kg CO2e/kWh), porsi emisi langsung naik tajam sehingga pemilihan refrigeran GWP sangat rendah menjadi penentu utama. Latihan: hitung ulang TEWI R410A vs R32 bila β = 0,20 kg CO2e/kWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan optimasi stokastik multiparameter.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin ketidakpastian sebagaimana diterapkan pada Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan pengadaan bernilai besar berdasarkan selisih TEWI 1%–2% yang berada di dalam pita galat asumsi.</p>
  </details>

  <details>
  <summary><h3>D. Menyatukan Rupiah dan Emisi dalam Keputusan Pengadaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19D berfokus pada menyatukan rupiah dan emisi dalam keputusan pengadaan dalam kerangka evaluasi total equivalent warming impact (tewi) dan lccp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana efisiensi tinggi umumnya memberikan kemenangan ganda (biaya turun dan emisi turun).</p>
  <h4>Poin bahasan</h4><p>Konflik potensial antara harga beli awal murah dan total biaya/emisi siklus hidup; matriks evaluasi 3 kriteria (CAPEX, LCC, TEWI).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor gabungan berbasis bobot proyek; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) sajikan tabel berdampingan: CAPEX, biaya listrik 10 tahun, SPB, dan TEWI 10 tahun, 2) hitung biaya per ton CO2 yang dihindari, 3) komunikasikan ke pengambil keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian AC R410A lama ke R32 inverter tidak hanya menekan biaya listrik Rp1,76 juta/tahun (SPB 2,56 tahun), tetapi juga mencegah emisi 10,98 ton CO2e selama 10 tahun! Latihan: susun tabel keputusan 2 kolom untuk manajemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penetapan harga pajak karbon resmi negara.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aspek ekonomi Bab 17 dengan aspek iklim Bab 18–19.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan investasi efisiensi energi murni sebagai &#x27;biaya CSR lingkungan&#x27; tanpa memperlihatkan penghematan listriknya.</p>
  </details>

  <details>
  <summary><h3>E. Strategi Operasi Hijau Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19E berfokus pada strategi operasi hijau berkelanjutan dalam kerangka evaluasi total equivalent warming impact (tewi) dan lccp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum langkah praktis untuk menekan biaya sekaligus jejak karbon selama umur pakai unit.</p>
  <h4>Poin bahasan</h4><p>Menjaga kebersihan koil dan filter (tekan kWh); mencegah dan mencatat kebocoran (tekan emisi langsung); reset set-point rasional; recovery 100% saat perbaikan/buang.</p>
  <h4>Definisi &amp; notasi</h4><p>4 Pilar Pengendalian TEWI Lapangan; rujukan AIRAH (2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jadikan log kebocoran dan kWh sebagai KPI bersama tim teknis, 2) evaluasi tren tiap kuartal, 3) rencanakan peremajaan unit tua bertahap sebelum terjadi kegagalan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan laju kebocoran tahunan chiller dari 10% menjadi 3% sekaligus menjaga approach kondensor bersih dapat memangkas puluhan ton CO2e setiap tahun. Latihan: pilih dua tindakan paling cepat berdampak di tempat kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen kebijakan ESG perusahaan penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19 dan mengantar menuju sintesis akhir di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira kepatuhan lingkungan selesai begitu unit ber-GWP rendah selesai dibeli tanpa menjaga perawatannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis, Peta Jalan Implementasi, dan Latihan Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh konsep efisiensi musiman, degradasi, ekonomi, dan TEWI menjadi satu alur kerja audit-keputusan yang dapat langsung dipraktikkan di lapangan.</p>

  <details>
  <summary><h3>A. Peta Alur Kerja Efisiensi Sistem Pendingin End-to-End</h3></summary>
  <p><strong>Catatan:</strong> Subbab 20A berfokus pada peta alur kerja efisiensi sistem pendingin end-to-end dalam kerangka sintesis, peta jalan implementasi, dan latihan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum rangkaian kerja dari pembacaan brosur hingga pemantauan pasca-pemasangan.</p>
  <h4>Poin bahasan</h4><p>Urutan 6 tahap: 1) standarisasi metrik (COP/EER/kW/TR), 2) pilih metrik musiman tepat (CSPF/IPLV/NPLV), 3) tekan beban ruang &amp; set-point, 4) rawat koil/filter/duct, 5) ukur kWh &amp; hitung SPB, 6) hitung TEWI.</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkuman rumus inti lintas bab (1–19); rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan bagan alir 6 tahap untuk menilai proyek baru maupun sistem eksisting, 2) cek apakah tiap tahap sudah dilengkapi data nyata (bukan asumsi liar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penerapan alur 6 tahap pada bangunan kantor eksisting memastikan penghematan no-cost (set-point) dieksekusi sebelum keputusan investasi chiller baru diambil. Latihan: petakan satu masalah AC di lingkungan Anda ke tahap 1–6.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci manajemen proyek konstruksi HVAC skala besar.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Buku 59 dalam satu kerangka operasional.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke tahap pembelian perangkat baru sebelum melewati tahap evaluasi degradasi dan jadwal operasi.</p>
  </details>

  <details>
  <summary><h3>B. Kasus Terpadu 1: Evaluasi Penggantian AC Split Kantor (20 Unit)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 20B berfokus pada kasus terpadu 1: evaluasi penggantian ac split kantor (20 unit) dalam kerangka sintesis, peta jalan implementasi, dan latihan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kemampuan pembaca menghitung kWh, Rupiah, SPB, dan TEWI untuk proyek skala kecil-menengah.</p>
  <h4>Poin bahasan</h4><p>Skenario 20 unit AC 2 PK lama (R410A, CSPF 3,1) vs baru (R32, CSPF 5,4); jam pakai 2.400 jam/tahun; tarif Rp1.445/kWh; selisih CAPEX Rp90 juta (20 × Rp4,5 juta).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengalian linier metrik satuan (Bab 12B, 17A, 19A); rujukan Permen ESDM No. 14 (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung kWh dan Rupiah total 20 unit lama vs baru, 2) hitung SPB gabungan, 3) hitung pengurangan emisi TEWI total selama 10 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penghematan total 20 unit mencapai 24.352 kWh/tahun (≈ Rp35.188.600/tahun), SPB tetap 2,56 tahun, dan penurunan TEWI 10 tahun mencapai 219,7 ton CO2e. Latihan: hitung ulang SPB bila harga beli selisih naik 15%.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan faktor diversitas beban antar-ruangan kantor.</p>
  <h4>Keterkaitan</h4><p>Menskala-besarkan studi kasus Bab 12B/17A/19A menjadi paket keputusan realistis.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan biaya instalasi pipa dan listrik baru bila tegangan atau daya terpasang berubah.</p>
  </details>

  <details>
  <summary><h3>C. Kasus Terpadu 2: Tender Chiller 500 TR Gedung Komersial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 20C berfokus pada kasus terpadu 2: tender chiller 500 tr gedung komersial dalam kerangka sintesis, peta jalan implementasi, dan latihan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensimulasikan proses evaluasi dua tawaran chiller dari sisi IPLV, daya puncak, dan siklus hidup.</p>
  <h4>Poin bahasan</h4><p>Chiller A (fixed-speed, IPLV 5,32) vs Chiller B (VFD, IPLV 7,94); 3.000 jam/tahun; selisih harga Rp1,2 miliar; evaluasi kewajiban meminta NPLV kondisi tropis.</p>
  <h4>Definisi &amp; notasi</h4><p>Harmonik kW/TR, ΔBiaya, SPB (Bab 3C, 12C, 17A); rujukan AHRI 550/590 (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) verifikasi ulang IPLV harmonik kedua penawar, 2) hitung kWh dan biaya listrik tahunan, 3) evaluasi SPB dan ketahanan pada jam operasi lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penghematan Rp318,7 juta/tahun menghasilkan SPB 3,77 tahun yang sangat menarik untuk aset berumur pakai 15–20 tahun, dengan catatan kinerja pada kondisi EWT lokal telah diverifikasi lewat NPLV. Latihan: tulis 3 pertanyaan teknis klarifikasi tender kepada kedua vendor.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya pompa, menara pendingin, dan kontrak servis khusus.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3, Bab 12, Bab 16, dan Bab 17 dalam skenario dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Menerima klaim penghematan brosur vendor tanpa melakukan konversi ulang dan rekonsiliasi harmonik.</p>
  </details>

  <details>
  <summary><h3>D. Daftar Periksa Audit Mandiri 10 Poin bagi Praktisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 20D berfokus pada daftar periksa audit mandiri 10 poin bagi praktisi dalam kerangka sintesis, peta jalan implementasi, dan latihan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan instrumen saku cepat untuk menginspeksi efisiensi sistem pendingin yang sedang berjalan.</p>
  <h4>Poin bahasan</h4><p>Sepuluh butir cek: suhu set-point, jadwal mati-hidup, ΔP filter, approach kondensor, kebocoran duct, tanda undercharge/overcharge, tegangan sabuk, kalibrasi sensor, log refrigeran, dan meteran kWh.</p>
  <h4>Definisi &amp; notasi</h4><p>Skoring kondisi sederhana: Baik / Perlu Servis / Kritis; rujukan ASHRAE (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) lakukan inspeksi lapangan 1 jam dengan termometer IR dan clamp meter, 2) isi skor 10 poin, 3) prioritaskan perbaikan untuk semua item berstatus &#x27;Kritis&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menemukan approach kondensor &gt; 15 K dan pintu depan tanpa penutup otomatis sering kali langsung memberi potensi penghematan &gt; 20% tanpa investasi besar. Latihan: uji daftar periksa 10 poin ini pada satu ruang AC di sekitar Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit energi tersertifikasi tingkat 2 atau 3 (ASHRAE Level II/III).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan praktis dari buku ke pekerjaan pemeliharaan harian.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi efisiensi hanya dari suhu dingin udara keluar diffuser tanpa mengecek daya listrik dan suhu kondensor.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Rujukan Primer dan Arah Bacaan Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 20E berfokus pada ringkasan rujukan primer dan arah bacaan lanjutan dalam kerangka sintesis, peta jalan implementasi, dan latihan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca ke buku tetangga dalam seri Stepping Stone dan standar primer untuk pendalaman.</p>
  <h4>Poin bahasan</h4><p>Peta lanjut: termodinamika siklus dasar (Buku 49 &amp; 68), refrigeran alternatif A2L/A3 (Buku 50), psikrometri (Buku 51), katup ekspansi (Buku 52), refrigerasi absorpsi (Buku 57), diagnosis lapangan (Buku 58).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar sumber inti: ASHRAE (2021), ISO 16358-1 (2013), AHRI 550/590 (2020), Permen ESDM No. 14 (2021), AIRAH (2012), Stoecker &amp; Jones (1982), Stoecker (1998), McQuiston et al. (2005), Silberstein et al. (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan kebutuhan topik lanjutan (desain vs operasi vs audit gedung), 2) rujuk edisi terbaru standar resmi saat menerapkan pada proyek nyata, 3) verifikasi angka tarif dan faktor emisi listrik terkini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur yang ingin mendalami diagnosis superheat, subcooling, dan kebocoran dapat langsung melompat ke Buku 58; pembaca yang mengevaluasi pendingin tenaga panas buang dapat membaca Buku 57. Latihan: pilih satu standar resmi untuk dibaca bab pengantarnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat salinan penuh dokumen standar berhak cipta.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 59 secara rapi dan terhubung dengan seri.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan angka faktor emisi atau tarif listrik statis dari buku tanpa mengecek pembaruan regulasi setempat.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>AHRI. (2020). <em>AHRI Standard 550/590 (I-P): Performance Rating of Water-Chilling and Heat Pump Water-Heating Packages Using the Vapor Compression Cycle</em>. Arlington, VA: Air-Conditioning, Heating, and Refrigeration Institute.</li>
<li>AIRAH. (2012). <em>Best Practice Guidelines: Methods of Calculating Total Equivalent Warming Impact (TEWI)</em>. Melbourne: Australian Institute of Refrigeration, Air Conditioning and Heating.</li>
<li>ASHRAE. (2021). <em>2021 ASHRAE Handbook — Fundamentals (SI Edition)</em>. Peachtree Corners, GA: American Society of Heating, Refrigerating and Air-Conditioning Engineers. ISBN 978-1-947192-90-4.</li>
<li>ISO. (2013). <em>ISO 16358-1: Air-cooled air conditioners and air-to-air heat pumps — Testing and calculating methods for seasonal performance factors — Part 1: Cooling seasonal performance factor</em>. Geneva: International Organization for Standardization.</li>
<li>Kementerian Energi dan Sumber Daya Mineral RI. (2021). <em>Peraturan Menteri ESDM Nomor 14 Tahun 2021 tentang Penerapan Standar Kinerja Energi Minimum untuk Peralatan Pemanfaat Energi</em>. Jakarta: JDIH ESDM.</li>
<li>McQuiston, F. C., Parker, J. D., &amp; Spitler, J. D. (2005). <em>Heating, Ventilating, and Air Conditioning: Analysis and Design</em> (6th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-0-471-47015-1.</li>
<li>Silberstein, E., Obrzut, J., Tomczyk, J., Whitman, B., &amp; Johnson, B. (2021). <em>Refrigeration &amp; Air Conditioning Technology</em> (9th ed.). Boston, MA: Cengage Learning. ISBN 978-0-357-12227-3.</li>
<li>Stoecker, W. F. (1998). <em>Industrial Refrigeration Handbook</em>. New York: McGraw-Hill. ISBN 978-0-07-061623-3.</li>
<li>Stoecker, W. F., &amp; Jones, J. W. (1982). <em>Refrigeration and Air Conditioning</em> (2nd ed.). New York: McGraw-Hill. ISBN 978-0-07-061619-6.</li>
</ul>
