<h1>Termodinamika Terapan: Studi Kasus Mesin, Kulkas, dan Pembangkit</h1>

<h2>Daftar Bab Buku 72</h2>

<p><strong>Batas Cakupan:</strong> Studi kasus terintegrasi termodinamika terapan: motor bensin (analisis siklus aktual), PLTU (superheat dan reheat 95,50 MW), kulkas rumah tangga R-134a (dengan pipa kapiler), pompa kalor geothermal, penukar panas dan boiler dari sisi eksergi, pengantar PLTGU dan kogenerasi CHP, refrigerasi komersial, diagnosis efisiensi rendah, pembacaan diagram h–s dan T–s pabrikan, serta kapan memakai analisis hukum pertama versus hukum kedua. Buku ini memakai hasil teori siklus dari Buku 66–68 serta data peralatan dari Buku 25, 36, dan 49 tanpa menurunkan ulang persamaan siklus ideal. TIDAK membahas perancangan mekanis perangkat (milik rumpun Turbin, Pompa, dan Kompresor), kinetika pembakaran rinci (milik Buku 69), maupun desain penuh sistem pembangkit uap/refrigerasi.</p>

<details>
<summary><h2>Bab 1: Kerangka Kerja Studi Kasus Termodinamika Terapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan metodologi evaluasi kinerja terpadu untuk mesin kalor, pembangkit daya, kulkas, dan pompa kalor tanpa menurunkan ulang teori siklus dasar.</p>

  <details>
  <summary><h3>A. Posisi Buku dalam Rumpun Termodinamika Teknik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Posisi Buku dalam Rumpun Termodinamika Teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara buku teori siklus dan buku studi kasus perangkat nyata.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan hasil siklus Otto, Rankine, dan kompresi uap dari Buku 66–68 serta data operasional peralatan dari Buku 25, 36, dan 49.</p>
  <h4>Definisi &amp; notasi</h4><p>η_th = W_net / Q_in; COP_R = Q_L / W_in; COP_HP = Q_H / W_in; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih buku rujukan siklus yang sesuai, 2) tetapkan batas sistem perangkat, 3) dokumentasikan data uji lapangan yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: studi kasus PLTU langsung mengimpor struktur titik keadaan 1–6 dari Buku 66 dan berfokus pada evaluasi rugi turbin, boiler, dan heat rate. Latihan: sebutkan perbedaan sasaran analisis antara Buku 66 dan Buku 72.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ulang persamaan siklus ideal maupun mendesain mekanis sudu atau bantalan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 66–71 menuju aplikasi sintesis termodinamika.</p>
  <h4>Kesalahan umum</h4><p>Menyalin ulang penurunan siklus Rankine atau Otto ideal sehingga mengulang isi Buku 66.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan Hukum Pertama vs Hukum Kedua</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pemilihan Hukum Pertama vs Hukum Kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kapan analisis neraca energi cukup dan kapan analisis eksergi wajib digunakan.</p>
  <h4>Poin bahasan</h4><p>Hukum pertama menghitung kuantitas energi (MW, kW); hukum kedua melokalisasi degradasi mutu energi (kW ireversibilitas) dan batas efisiensi Carnot.</p>
  <h4>Definisi &amp; notasi</h4><p>İ = T_0 · Ṡ_gen; η_II = η_th / η_Carnot; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) buat neraca energi untuk memverifikasi kelengkapan data ukur, 2) hitung η_Carnot pada suhu reservoir, 3) terapkan analisis eksergi untuk menentukan prioritas perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: boiler PLTU dengan efisiensi energi 88% tampak baik, tetapi analisis hukum kedua mengungkap ireversibilitas perpindahan kalor 66,31 MW (untuk Q̇ = 198,91 MW, T_s = 1.800 K, T_b = 600 K, T_0 = 300 K). Latihan: jelaskan mengapa kondensor sering membuang kalor besar tetapi destruksi ekserginya kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi termoelekonomi penuh dengan biaya kapital peralatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan pengambilan keputusan di seluruh studi kasus Bab 4–17.</p>
  <h4>Kesalahan umum</h4><p>Menilai efisiensi pembangkit hanya dari persentase energi tanpa memeriksa suhu sumber kalor.</p>
  </details>

  <details>
  <summary><h3>C. Membaca Diagram h–s (Mollier) dan T–s Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Membaca Diagram h–s (Mollier) dan T–s Pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kurva kondisi operasi pada lembar data pabrikan ke titik keadaan termodinamika.</p>
  <h4>Poin bahasan</h4><p>Identifikasi garis tekanan konstan, kurva uap jenuh, kualitas uap x, dan deviasi garis ekspansi aktual terhadap garis vertikal isentropik.</p>
  <h4>Definisi &amp; notasi</h4><p>η_T = (h_3 − h_4a) / (h_3 − h_4s); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot titik masuk (P, T) pada diagram h–s, 2) tarik garis vertikal ke P keluar untuk memperoleh h_4s, 3) plot h_4a aktual untuk membaca efisiensi dan kualitas keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada diagram Mollier, ekspansi turbin HP dari h_3 = 3.475,1 kJ/kg menuju h_4a = 2.780,0 kJ/kg langsung menunjukkan kerja spesifik 695,1 kJ/kg. Latihan: sebutkan arti fisik apabila kemiringan garis ekspansi aktual pada diagram h–s bergerak ke kanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma digital penyusunan tabel sifat fluida (EOS numerik).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembaca untuk membaca data PLTU (Bab 6) dan refrigerasi (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Membaca entalpi keluar turbin pada titik isentropik lalu menganggapnya sebagai kondisi nyata.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Data Ukur dan Ketidakpastian Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Verifikasi Data Ukur dan Ketidakpastian Lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi suhu, tekanan, dan laju massa sebelum masuk ke model termodinamika.</p>
  <h4>Poin bahasan</h4><p>Audit penutupan neraca massa (mass closure), penutupan neraca energi (energy balance closure), serta pengaruh drift sensor termokopel dan transduser tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih(%) = |Σṁ_in − Σṁ_out| / Σṁ_in × 100%; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek satuan tekanan (absolut vs gauge), 2) konversi suhu ke Kelvin untuk rasio isentropik dan entropi, 3) tandai titik ukur yang menyimpang lebih dari 5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tekanan hisap kompresor R-134a terbaca gauge 1,9 bar, tekanan absolutnya adalah 2,9 bar (dengan P_atm = 1,0 bar) sebelum mencari entalpi tabel jenuh. Latihan: jelaskan dampak memakai tekanan gauge langsung pada perhitungan rasio kompresi.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci prosedur kalibrasi metrologi laboratorium sesuai ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan seluruh perhitungan kasus di Bab 4–17.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan tekanan gauge dan absolut dalam satu perhitungan sifat fluida.</p>
  </details>

  <details>
  <summary><h3>E. Definisi Keadaan Referensi (Dead State) Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Definisi Keadaan Referensi (Dead State) Konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan T_0 dan P_0 lingkungan secara seragam agar perbandingan antar-kasus sah.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu lingkungan tropis (30–35 °C) terhadap kerja maksimum dan kinerja kondensor dibandingkan kondisi referensi standar 25 °C (298,15 K).</p>
  <h4>Definisi &amp; notasi</h4><p>ψ = (h − h_0) − T_0(s − s_0); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat suhu udara/air pendingin lokal sebagai T_0, 2) hitung h_0 dan s_0 sekali untuk seluruh studi kasus, 3) jaga T_0 konsisten saat membandingkan opsi modifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada T_0 = 298,15 K, laju pembangkitan entropi 0,45 kW/K pada penukar panas langsung setara dengan destruksi eksergi İ = 298,15 × 0,45 = 134,2 kW. Latihan: hitung kenaikan İ bila T_0 naik ke 308,15 K untuk Ṡ_gen yang sama (kunci: 138,7 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan eksergi kimia multi-komponen reaksi pembakaran.</p>
  <h4>Keterkaitan</h4><p>Mengikat analisis eksergi Bab 12–15 pada satu acuan lingkungan.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nilai T_0 antar-komponen dalam satu neraca eksergi pabrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Motor Bensin Aktual: Analisis Termodinamika Siklus Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengevaluasi kesenjangan antara model siklus Otto ideal dan unjuk kerja aktual motor bensin empat langkah di lapangan.</p>

  <details>
  <summary><h3>A. Parameter Dasar Motor Bensin (Rasio Kompresi 9)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Parameter Dasar Motor Bensin (Rasio Kompresi 9).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kinerja acuan siklus Otto ideal untuk menjadi tolok ukur diagnosis motor bensin.</p>
  <h4>Poin bahasan</h4><p>Geometri volume langkah, rasio kompresi r = 9, asumsi udara standar dingin (k = 1,4, c_v = 0,718 kJ/(kg·K)), dan pemasukan kalor spesifik.</p>
  <h4>Definisi &amp; notasi</h4><p>η_Otto = 1 − 1 / r^(k−1); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung efisiensi ideal pada r = 9, 2) tentukan T_2 dan T_3 dari pemasukan kalor q_in = 1.600 kJ/kg, 3) catat kerja neto ideal sebagai pembanding uji aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan r = 9, T_1 = 300 K, dan k = 1,4, diperoleh η_Otto = 58,5%, T_2 = 722,5 K, T_3 = 2.950,9 K, T_4 = 1.225,3 K, dan kerja neto ideal w_ideal = 935,6 kJ/kg. Latihan: jelaskan mengapa suhu aktual silinder jauh lebih rendah daripada 2.950,9 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanis poros engkol, nok, atau sistem pengapian elektronik.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan awal sebelum membahas rugi aktual pada subbab 2B–2E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi termal mobil bensin nyata mendekati angka 58,5%.</p>
  </details>

  <details>
  <summary><h3>B. Rugi Pembakaran Tak Sempurna dan Waktu Pengapian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Rugi Pembakaran Tak Sempurna dan Waktu Pengapian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur dampak pergeseran sudut pengapian dan pembakaran non-instan terhadap kerja indikator.</p>
  <h4>Poin bahasan</h4><p>Faktor diagram (η_ind / η_Otto ≈ 0,82), rugi pembakaran lambat di dekat TMA, dan penyesuaian waktu pengapian terhadap ketukan (knocking).</p>
  <h4>Definisi &amp; notasi</h4><p>w_act = (η_ind / η_Otto) · w_ideal; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan luasan diagram P–V aktual terhadap ideal, 2) hitung faktor penyimpangan diagram, 3) kuantifikasi kehilangan kerja spesifik akibat pembakaran tak ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan faktor diagram 0,82 terhadap siklus acuan 935,6 kJ/kg, kerja indikator aktual turun menjadi w_act = 767,2 kJ/kg (kehilangan 168,4 kJ/kg). Latihan: sebutkan gejala termodinamika yang muncul jika waktu pengapian dimundurkan terlalu jauh.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kinetika kimia rinci pembentukan oksida nitrogen (NOx).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ideal (2A) dengan diagnosis performa lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh kerugian daya motor bensin hanya disebabkan oleh gesekan mekanis.</p>
  </details>

  <details>
  <summary><h3>C. Rugi Pemompaan (Pumping Loss) pada Beban Parsial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Rugi Pemompaan (Pumping Loss) pada Beban Parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai penalti energi akibat katup throttle saat motor beroperasi di bawah beban penuh.</p>
  <h4>Poin bahasan</h4><p>Lingkaran negatif pada diagram P–V langkah buang–hisap, kevakuman manifold hisap, dan mengapa efisiensi motor bensin merosot pada kecepatan rendah di perkotaan.</p>
  <h4>Definisi &amp; notasi</h4><p>MEP_pump = W_pump / V_d; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur tekanan absolut manifold hisap saat beban parsial, 2) hitung beda tekanan terhadap tekanan buang, 3) identifikasi potensi penurunan efisiensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kondisi idle atau macet, tekanan manifold hisap turun jauh di bawah atmosfer sehingga piston bekerja ekstra menyedot campuran udara–bahan bakar dan efisiensi efektif bisa turun di bawah 20%. Latihan: jelaskan mengapa motor tanpa throttle memiliki rugi pemompaan lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail aerodinamika saluran intake manifold.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis kerugian termodinamika (2B) pada siklus empat langkah.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan luas lingkaran negatif langkah hisap–buang saat membaca diagram P–V.</p>
  </details>

  <details>
  <summary><h3>D. Neraca Kalor Global Motor Bensin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Neraca Kalor Global Motor Bensin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan ke mana 100% energi kimia bahan bakar terdistribusi selama operasi tunak.</p>
  <h4>Poin bahasan</h4><p>Pembagian khas: daya poros efektif, kalor terbuang ke sistem pendingin air/radiator, entalpi gas buang, serta radiasi dan gesekan minyak pelumas.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_bb = Ẇ_b + Q̇_cool + Q̇_exh + Q̇_misc; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur konsumsi bahan bakar per jam, 2) hitung daya rem (brake power) pada dinamometer, 3) tutup neraca dengan laju kalor pendingin dan gas buang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bahan bakar bermuatan energi 100 kW, tipikalnya hanya sekitar 28–32 kW menjadi daya poros, sementara 30–35 kW dibuang melalui gas buang dan 25–30 kW ke radiator. Latihan: sebutkan strategi rekayasa utama untuk memulihkan sebagian energi gas buang.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi sirip radiator atau kapasitas pompa air mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kinerja indikator (2B) dengan neraca energi kendaraan utuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi yang terserap air radiator merupakan kerugian kecil dibanding gesekan ban.</p>
  </details>

  <details>
  <summary><h3>E. Diagnosis Efisiensi Rendah dan Deteksi Knocking</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Diagnosis Efisiensi Rendah dan Deteksi Knocking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa penyebab penurunan efisiensi motor bensin berdasarkan gejala termodinamika.</p>
  <h4>Poin bahasan</h4><p>Indikasi campuran terlalu kaya (CO tinggi), rasio kompresi turun akibat keausan ring piston, filter udara tersumbat, dan overheating ruang bakar.</p>
  <h4>Definisi &amp; notasi</h4><p>BSFC = ṁ_f / Ẇ_b (g/kWh); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pantau tren kenaikan BSFC terhadap acuan pabrikan, 2) cek tekanan kompresi tiap silinder, 3) periksa suhu gas buang dan pembacaan sensor oksigen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: naiknya BSFC dari 260 g/kWh menjadi 310 g/kWh menandakan penurunan efisiensi efektif sebesar 16,1% akibat pembakaran tidak optimal atau kebocoran kompresi. Latihan: bedakan gejala suhu gas buang terlalu tinggi pada campuran kurus versus pengapian terlambat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan manual servis bengkel resmi pabrikan kendaraan.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus motor bensin dan mengantar ke studi kasus PLTU (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan BSFC tinggi semata-mata karena kualitas bensin tanpa memeriksa kebocoran kompresi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pembangkit Listrik Tenaga Uap (PLTU): Analisis Superheat dan Reheat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis neraca energi dan parameter kinerja utama PLTU skala 95,5 MW menggunakan data titik keadaan uap superheat dan reheat.</p>

  <details>
  <summary><h3>A. Pemetaan Titik Keadaan Siklus Rankine Reheat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pemetaan Titik Keadaan Siklus Rankine Reheat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel properti enam titik keadaan dari pompa umpan hingga keluaran turbin tekanan rendah.</p>
  <h4>Poin bahasan</h4><p>Aliran massa uap 50 kg/s, pompa (h_1 = 191,8 → h_2 = 196,8 kJ/kg), turbin HP (h_3 = 3.475,1 → h_4 = 2.780,0 kJ/kg), dan turbin LP pasca-reheat (h_5 = 3.480,0 → h_6 = 2.260,0 kJ/kg).</p>
  <h4>Definisi &amp; notasi</h4><p>w_p = h_2 − h_1; w_hp = h_3 − h_4; w_lp = h_5 − h_6; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) verifikasi keenam nilai entalpi pada tekanan dan suhu operasi, 2) hitung kerja spesifik tiap perangkat, 3) pastikan konvensi tanda kerja keluar positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data di atas diperoleh w_p = 5,0 kJ/kg, w_hp = 695,1 kJ/kg, dan w_lp = 1.220,0 kJ/kg, sehingga kerja turbin total mencapai 1.915,1 kJ/kg. Latihan: hitung laju kalor yang ditambahkan di boiler utama dan pemanas ulang (reheater) (kunci: q_b1 = 3.278,3 kJ/kg; q_rh = 700,0 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci tata letak perpipaan atau penopang ekspansi termal ruang turbin.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar numerik untuk perhitungan efisiensi dan heat rate pada subbab 3B–3E.</p>
  <h4>Kesalahan umum</h4><p>Melupakan entalpi pemanas ulang q_rh pada penyebut efisiensi termal PLTU.</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi Termal, Daya Neto, dan Back Work Ratio</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Efisiensi Termal, Daya Neto, dan Back Work Ratio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kinerja termal global unit PLTU serta proporsi daya yang dikonsumsi pompa umpan.</p>
  <h4>Poin bahasan</h4><p>Definisi kerja neto w_net, daya neto megawatt, efisiensi termal hukum pertama, dan perbandingan kerja pompa terhadap kerja turbin (BWR).</p>
  <h4>Definisi &amp; notasi</h4><p>η_th = (w_hp + w_lp − w_p) / (q_b1 + q_rh); BWR = w_p / (w_hp + w_lp); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung w_net = 1.915,1 − 5,0 = 1.910,1 kJ/kg, 2) kalikan dengan ṁ = 50 kg/s untuk memperoleh daya MW, 3) hitung η_th dan BWR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit PLTU menghasilkan daya neto Ẇ_net = 95,50 MW dari masukan kalor q_in = 3.978,3 kJ/kg (Q̇_in = 198,91 MW), sehingga η_th = 48,01% dan BWR hanya 0,26%. Latihan: jelaskan mengapa BWR PLTU jauh lebih rendah daripada BWR PLTG.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung pemakaian daya listrik bantu (auxiliary load) kipas dan penggiling batu bara.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perhitungan titik keadaan (3A) ke evaluasi efisiensi sistem.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan daya pompa air umpan saat menutup neraca kerja neto secara presisi.</p>
  </details>

  <details>
  <summary><h3>C. Manfaat Superheat dan Reheat terhadap Kualitas Uap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Manfaat Superheat dan Reheat terhadap Kualitas Uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai bagaimana pemanasan lanjut dan pemanasan ulang melindungi sudu akhir turbin LP dari erosi tetesan air.</p>
  <h4>Poin bahasan</h4><p>Kenaikan suhu rata-rata penyerapan kalor boiler, penurunan kadar air uap di keluaran turbin LP, dan batas temperatur metalurgi pipa superheater.</p>
  <h4>Definisi &amp; notasi</h4><p>x_6 = (h_6 − h_f6) / h_fg6; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan posisi titik 6 pada diagram h–s dengan dan tanpa reheat, 2) pastikan kualitas uap keluar tetap tinggi (lazimnya di atas 88%–90%), 3) evaluasi kenaikan kerja turbin LP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa reheat, ekspansi lanjutan hingga tekanan kondensor membawa uap jauh ke daerah basah yang memicu erosi mekanis sudu turbin LP akibat tumbukan droplet air berkecepatan tinggi. Latihan: sebutkan kendala material yang membatasi suhu uap masuk turbin HP di atas 600 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi paduan baja feritik/austenitik pipa boiler.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembacaan diagram h–s (1C) dengan desain operasi PLTU.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu uap tanpa memperhatikan batas mulur (creep) pipa superheater.</p>
  </details>

  <details>
  <summary><h3>D. Heat Rate dan Perbandingan terhadap Batas Carnot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Heat Rate dan Perbandingan terhadap Batas Carnot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan efisiensi termal ke satuan operasi pembangkit (kJ/kWh) serta menilai potensi perbaikan hukum kedua.</p>
  <h4>Poin bahasan</h4><p>Konversi langsung 3.600 kJ/kWh dibagi η_th, perbandingan terhadap efisiensi Carnot (T_H = 873,15 K, T_L = 303,15 K), dan efisiensi hukum kedua unit.</p>
  <h4>Definisi &amp; notasi</h4><p>HR = 3.600 / η_th; η_II = η_th / η_Carnot; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung HR dari efisiensi siklus, 2) hitung η_Carnot = 1 − T_L/T_H, 3) evaluasi η_II sebagai indikator seberapa dekat unit terhadap batas fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: efisiensi termal siklus 48,01% setara dengan heat rate 7.498 kJ/kWh; terhadap batas Carnot 65,3%, efisiensi hukum keduanya mencapai 73,5%. Latihan: hitung kenaikan efisiensi siklus yang dibutuhkan untuk menurunkan heat rate menjadi 7.200 kJ/kWh (kunci: η_th = 50,0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan efisiensi pembakaran boiler (dibahas terpisah pada Buku 69).</p>
  <h4>Keterkaitan</h4><p>Menyatukan evaluasi energi dan eksergi untuk pembangkit uap.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan heat rate siklus turbin dengan heat rate neto seluruh pembangkit (termasuk rugi boiler dan listrik bantu).</p>
  </details>

  <details>
  <summary><h3>E. Diagnosis Penurunan Kinerja Vakum Kondensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Diagnosis Penurunan Kinerja Vakum Kondensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur sensitivitas daya keluaran PLTU terhadap kenaikan tekanan kondensor di musim panas atau saat fouling pipa.</p>
  <h4>Poin bahasan</h4><p>Dampak penurunan vakum akibat suhu air pendingin naik atau kerak biologis di pipa kondensor terhadap entalpi keluar turbin LP dan konsumsi bahan bakar.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔẆ = ṁ · Δh_6; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pantau selisih tekanan vakum aktual terhadap kurva desain, 2) cek kenaikan suhu air pendingin masuk dan keluar, 3) hitung potensi kehilangan daya MW akibat kenaikan h_6.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap kenaikan entalpi keluar h_6 sebesar 40 kJ/kg akibat memburuknya vakum kondensor pada aliran 50 kg/s langsung memangkas daya turbin sebesar 2,0 MW. Latihan: sebutkan dua penyebab umum hilangnya vakum kondensor selain fouling pipa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sistem pompa vakum ejektor atau menara pendingin.</p>
  <h4>Keterkaitan</h4><p>Menutup kasus PLTU dan memberi landasan diagnosis sebelum masuk ke studi kasus kulkas (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan aliran uap boiler untuk mengejar MW tanpa memperbaiki vakum kondensor yang buruk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kulkas Rumah Tangga: Siklus Kompresi Uap Aktual</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengevaluasi unjuk kerja lemari pendingin domestik berpendingin R-134a termasuk kerugian di kompresor dan katup pipa kapiler.</p>

  <details>
  <summary><h3>A. Neraca Energi Empat Titik Keadaan R-134a</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Neraca Energi Empat Titik Keadaan R-134a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas pendinginan, kerja kompresor, dan beban kondensor pada siklus kulkas rumah tangga.</p>
  <h4>Poin bahasan</h4><p>Laju aliran refrigeran 0,05 kg/s, titik keadaan evaporator keluar h_1 = 239,2 kJ/kg, kompresor keluar aktual h_2a = 284,5 kJ/kg, serta kondensor keluar dan evaporator masuk h_3 = h_4 = 95,5 kJ/kg.</p>
  <h4>Definisi &amp; notasi</h4><p>q_L = h_1 − h_4; w_c = h_2a − h_1; q_H = h_2a − h_3; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot siklus aktual pada diagram P–h, 2) hitung q_L, w_c, dan q_H, 3) kalikan dengan laju massa 0,05 kg/s untuk daya kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diperoleh q_L = 143,7 kJ/kg, w_c = 45,3 kJ/kg, dan q_H = 189,0 kJ/kg; pada ṁ = 0,05 kg/s menghasilkan Q̇_L = 7,18 kW, Ẇ_c = 2,27 kW, dan Q̇_H = 9,45 kW (unit besar/komersial pembanding). Latihan: verifikasi hukum kekekalan energi Q̇_L + Ẇ_c = Q̇_H.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak kabel listrik termostat maupun mekanisme pintu kulkas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan parameter dasar untuk evaluasi COP pada subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Memakai efisiensi isentropik kompresor terbalik saat menghitung h_2a dari h_2s.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan COP Aktual dan Sensitivitas Suhu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Perhitungan COP Aktual dan Sensitivitas Suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai bagaimana perubahan suhu ruangan dan evaporator menggeser koefisien kinerja kulkas.</p>
  <h4>Poin bahasan</h4><p>Rasio pendinginan terhadap daya listrik kompresor serta penurunan tajam COP bila selisih suhu kondensor–evaporator melebar.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_R = q_L / w_c; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung COP_R dari data subbab 4A, 2) bandingkan dengan batas Carnot pada rentang suhu yang sama, 3) evaluasi efek penempatan kulkas di dekat dinding panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data subbab 4A, diperoleh COP_R = 143,7 / 45,3 = 3,17. Jika suhu ruang dapur naik sehingga tekanan kondensor meningkat dan w_c naik menjadi 52,0 kJ/kg, COP turun drastis ke 2,76. Latihan: sebutkan dampak membiarkan bunga es tebal di evaporator terhadap kerja kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan refrigeran hidrokarbon R-600a secara kimiawi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis titik keadaan (4A) menuju evaluasi komponen ekspansi.</p>
  <h4>Kesalahan umum</h4><p>Mengira kulkas dengan COP 3,17 melanggar hukum kekekalan energi karena angkanya melebihi 1.</p>
  </details>

  <details>
  <summary><h3>C. Ekspansi Isentalpik pada Pipa Kapiler</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Ekspansi Isentalpik pada Pipa Kapiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran pipa kapiler berdiameter kecil dalam menurunkan tekanan refrigeran tanpa kerja poros.</p>
  <h4>Poin bahasan</h4><p>Model throttling adiabatik h_3 = h_4, pembentukan flash gas saat melewati kapiler, dan ketidakmampuan kapiler menyesuaikan aliran secara aktif terhadap perubahan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>h_4 = h_3; x_4 = (h_4 − h_f4) / h_fg4; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konfirmasi bahwa tidak ada kerja maupun kalor signifikan di kapiler, 2) samakan entalpi masuk dan keluar, 3) catat kualitas uap awal masuk evaporator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: entalpi cairan jenuh kondensor h_3 = 95,5 kJ/kg langsung diteruskan ke tekanan evaporator sebagai campuran dua fasa sehingga hanya fraksi cairan (1 − x_4) yang menyerap kalor laten di ruang beku. Latihan: jelaskan keuntungan biaya dan kelemahan kendali pipa kapiler dibanding katup ekspansi termostatik (TXV).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan penurunan tekanan dua fasa sepanjang panjang pipa kapiler.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori katup cekik (Buku 65 Bab 8) ke aplikasi domestik.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan suhu refrigeran turun tanpa sebagian cairan berubah menjadi uap di pipa kapiler.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh Subcooling dan Superheat pada Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pengaruh Subcooling dan Superheat pada Kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek pendinginan lanjut cairan di kondensor dan pemanasan lanjut uap sebelum masuk kompresor.</p>
  <h4>Poin bahasan</h4><p>Subcooling menambah efek pendinginan q_L tanpa menambah kerja kompresor; superheat melindungi kompresor dari liquid slugging namun dapat menaikkan suhu keluar kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Δq_L = h_3_lama − h_3_baru; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur suhu cairan sebelum kapiler dibandingkan suhu jenuh kondensor, 2) ukur suhu hisap kompresor dibandingkan suhu jenuh evaporator, 3) pastikan tidak ada superheat berlebih di jalur hisap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tambahan subcooling 5 °C pada sisi cair menaikkan q_L dan langsung menurunkan fraksi flash gas di evaporator tanpa menuntut daya kompresor tambahan. Latihan: sebutkan bahaya fisik jika refrigeran masuk ke kompresor masih berupa campuran uap–cair.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penukar kalor garis cair–isap (suction-line heat exchanger) rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis komponen kulkas (4A–4C).</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan superheat saluran hisap secara berlebihan tanpa isolasi pipa.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Diagnosis Efisiensi Kulkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Daftar Periksa Diagnosis Efisiensi Kulkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan gejala operasional kulkas boros listrik ke akar penyebab termodinamika.</p>
  <h4>Poin bahasan</h4><p>Kondensor berdebu (tekanan kepala naik), kekurangan refrigeran (undercharge), kelebihan refrigeran, dan kebocoran karet pintu (infiltrasi beban kalor).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus kerja (duty cycle) = t_on / (t_on + t_off); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur rasio waktu menyala kompresor, 2) periksa suhu pipa kondensor dan hembusan kipas, 3) bandingkan arus listrik aktual terhadap papan nama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kondensor kotor di bagian belakang kulkas menghambat pelepasan kalor q_H sehingga suhu kondensasi naik, COP turun, dan duty cycle kompresor melonjak dari 40% menjadi 75%. Latihan: jelaskan mengapa membersihkan kisi kondensor menurunkan konsumsi kWh harian secara nyata.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur pengelasan pipa tembaga dan pemulihan refrigeran sesuai regulasi lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus kulkas dan beralih ke pompa kalor geothermal (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menambah muatan refrigeran tanpa memeriksa dahulu kebersihan kondensor dan kebocoran sistem.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pompa Kalor Geothermal: Pemanas Ruangan Efisiensi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis keuntungan termodinamika sumber panas tanah bersuhu stabil pada pompa kalor geothermal dibanding pompa kalor udara luar.</p>

  <details>
  <summary><h3>A. Karakteristik Suhu Tanah Stabil vs Udara Luar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Karakteristik Suhu Tanah Stabil vs Udara Luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sumber tanah dangkal (10 °C) memberi rentang kerja kompresor lebih ringan sepanjang musim.</p>
  <h4>Poin bahasan</h4><p>Perbedaan profil suhu lingkungan harian dan musiman terhadap suhu tanah pada kedalaman lubang bor atau loop horizontal.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_lift = T_H − T_L; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat suhu sumber panas T_L dan suhu pasok pemanas T_H, 2) hitung ΔT_lift dalam Kelvin, 3) bandingkan fluktuasi ΔT_lift terhadap sistem air-source.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada T_L = 10 °C (283,15 K) dan T_H = 40 °C (313,15 K), beda suhu angkatnya hanya 30,0 K sehingga rasio tekanan kompresor tetap rendah dan stabil. Latihan: sebutkan dua jenis konfigurasi penukar panas tanah (ground loop).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan konduktivitas termal tanah transien 3D maupun desain pengeboran sumur.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perbandingan COP Carnot dan aktual pada subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan suhu tanah jangka panjang bila beban pemanasan tidak seimbang sepanjang tahun.</p>
  </details>

  <details>
  <summary><h3>B. Evaluasi COP Aktual, Batas Carnot, dan Efisiensi Hukum Kedua</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Evaluasi COP Aktual, Batas Carnot, dan Efisiensi Hukum Kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan daya listrik kompresor dan sumber kalor tanah dari target pemanasan 12,6 kW.</p>
  <h4>Poin bahasan</h4><p>Hubungan Q̇_H = Q̇_src + Ẇ_in, definisi COP pompa kalor, serta ukuran seberapa dekat sistem nyata terhadap pompa kalor reversibel.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_Carnot,HP = T_H / (T_H − T_L); η_II = COP_HP / COP_Carnot,HP; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung daya listrik Ẇ_in = Q̇_H / COP_HP, 2) tentukan kalor tanah terserap Q̇_src = Q̇_H − Ẇ_in, 3) hitung COP_Carnot dan η_II.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk beban pemanas 12,6 kW pada COP_HP = 4,2, daya listriknya hanya 3,00 kW dan sisanya 9,60 kW diserap dari tanah; terhadap COP_Carnot = 10,44 (T_L = 283,15 K, T_H = 313,15 K), efisiensi hukum keduanya mencapai 40,2%. Latihan: hitung penghematan daya listrik dibanding pemanas listrik resistif 100% (kunci: 9,60 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan daya listrik pompa sirkulasi fluida ground-loop ke COP musiman.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep COP pendinginan (Bab 4B) menuju aplikasi pemanasan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu Celsius di dalam rumus COP_Carnot = T_H / (T_H − T_L).</p>
  </details>

  <details>
  <summary><h3>C. Dampak Suhu Pasok Pemanas terhadap Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Dampak Suhu Pasok Pemanas terhadap Efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan keunggulan pemanas lantai bersuhu rendah (35–40 °C) dibanding radiator konvensional (60–70 °C).</p>
  <h4>Poin bahasan</h4><p>Sensitivitas COP_Carnot terhadap kenaikan T_H pada suhu tanah T_L tetap dan korelasinya terhadap ukuran radiator bangunan.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_Carnot,HP = 1 / (1 − T_L/T_H); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan ΔT_lift untuk sistem lantai hangat vs radiator tinggi, 2) evaluasi kenaikan daya kompresor per derajat kenaikan T_H, 3) pilih terminal panas bersuhu serendah mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila T_H dinaikkan dari 40 °C (313,15 K) ke 60 °C (333,15 K) pada T_L = 10 °C, COP_Carnot langsung merosot dari 10,44 menjadi 6,66 (turun 36,2%). Latihan: sebutkan strategi arsitektural bangunan untuk menurunkan suhu pasok pemanas.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang tata letak pipa lantai pemanas (hydronic manifold).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan hukum kedua (1B) dengan keputusan desain suhu distribusi panas.</p>
  <h4>Kesalahan umum</h4><p>Memasang pompa kalor geothermal efisiensi tinggi ke radiator lama bersuhu tinggi tanpa menghitung ulang COP.</p>
  </details>

  <details>
  <summary><h3>D. Neraca Energi Musiman dan Faktor Kinerja SPF</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Neraca Energi Musiman dan Faktor Kinerja SPF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan COP titik desain pabrikan dengan faktor kinerja musiman aktual sepanjang tahun.</p>
  <h4>Poin bahasan</h4><p>Pengaruh variasi beban bangunan, daya pompa sirkulasi brine, dan energi cadangan (backup heater) saat puncak beban dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>SPF = ΣQ_H,musim / Σ(W_comp + W_pump + W_aux); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jumlahkan energi pemanas yang dibutuhkan sepanjang musim, 2) jumlahkan seluruh konsumsi listrik kompresor dan pompa, 3) hitung SPF tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem dengan COP katalog 4,2 dapat memiliki SPF aktual sekitar 3,5–3,8 setelah memperhitungkan konsumsi pompa sirkulasi fluida tanah dan variasi beban parsial. Latihan: jelaskan mengapa memperbesar kapasitas pompa kalor secara berlebihan justru dapat menurunkan SPF.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan simulasi energi bangunan jam-per-jam (energy modeling perangkat lunak).</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus geothermal dan mengantar menuju evaluasi eksergi penukar panas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan penghematan listrik berdasarkan COP titik uji puncak tanpa memasukkan daya pompa sirkulasi.</p>
  </details>

  <details>
  <summary><h3>E. Operasi Reversibel Mode Pemanasan dan Pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Operasi Reversibel Mode Pemanasan dan Pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran katup pembalik arah (four-way reversing valve) agar satu unit melayani musim dingin dan panas.</p>
  <h4>Poin bahasan</h4><p>Pertukaran fungsi kondensor dan evaporator antara bangunan dan tanah serta peluang penyimpanan kalor musiman di dalam tanah.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_tanah,buang = Q̇_beban_ruang + Ẇ_comp; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) lacak arah aliran refrigeran pada mode pemanasan, 2) balik arah pada mode pendinginan, 3) evaluasi keseimbangan tahunan kalor yang diambil dan dibuang ke tanah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di iklim tropis atau gedung perkantoran berbeban pendinginan dominan, kalor yang dibuang ke tanah pada mode pendinginan lebih besar daripada beban pemanasan sehingga keseimbangan termal tanah wajib dimonitor. Latihan: sebutkan manfaat menggabungkan pemanasan air domestik (desuperheater) ke mode pendinginan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme aktuasi solenoid internal katup empat arah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pompa kalor (Bab 5) dengan konsep pendinginan kulkas (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penumpukan panas bertahap di dalam tanah pada gedung yang hampir selalu memakai mode pendinginan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Penukar Panas dari Sisi Eksergi dan Efisiensi Hukum Kedua</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengevaluasi mutu perpindahan kalor pada penukar panas industri dengan mengukur destruksi eksergi akibat beda suhu terhingga dan jatuh tekanan.</p>

  <details>
  <summary><h3>A. Neraca Eksergi Penukar Panas Aliran Berlawanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Neraca Eksergi Penukar Panas Aliran Berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju destruksi eksergi dari perubahan entropi dua aliran fluida.</p>
  <h4>Poin bahasan</h4><p>Meskipun penukar panas terisolasi sempurna (η_I ≈ 100%), perpindahan kalor melintasi ΔT terhingga selalu membangkitkan entropi Ṡ_gen dan menghancurkan eksergi İ.</p>
  <h4>Definisi &amp; notasi</h4><p>Ṡ_gen = ṁ_h(s_h2 − s_h1) + ṁ_c(s_c2 − s_c1); İ = T_0 · Ṡ_gen; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan neraca energi sisi panas dan dingin seimbang, 2) hitung Δs tiap aliran menggunakan tabel fluida, 3) kalikan total Ṡ_gen dengan T_0 lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penukar panas industri dengan laju pembangkitan entropi Ṡ_gen = 0,45 kW/K di lingkungan T_0 = 298,15 K, destruksi ekserginya mencapai İ = 134,2 kW. Latihan: jelaskan mengapa η_I ≈ 100% dapat menyesatkan saat menilai penukar panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi perpindahan kalor konveksi dan ukuran pipa (lihat rumpun Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep dead state (1E) ke perangkat penukar panas nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penukar panas terisolasi baik tidak memiliki kerugian termodinamika apa pun.</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi Hukum Kedua (Rasional) Penukar Panas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Efisiensi Hukum Kedua (Rasional) Penukar Panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan eksergi yang berhasil diterima aliran dingin terhadap eksergi yang dilepas aliran panas.</p>
  <h4>Poin bahasan</h4><p>Definisi efisiensi rasional eksergi η_II = ΔĖx_dingin / (−ΔĖx_panas) sebagai indikator kedekatan terhadap proses reversibel.</p>
  <h4>Definisi &amp; notasi</h4><p>η_II = [ṁ_c(ψ_c2 − ψ_c1)] / [ṁ_h(ψ_h1 − ψ_h2)]; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung perubahan eksergi aliran dingin (positif), 2) hitung penurunan eksergi aliran panas, 3) bagi keduanya untuk memperoleh η_II.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila aliran panas kehilangan eksergi 400 kW sementara aliran dingin hanya menerima 265,8 kW (sisanya İ = 134,2 kW hancur), maka η_II = 66,5%. Latihan: sebutkan syarat agar η_II penukar panas mendekati 100%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek ekonomi luas permukaan heat exchanger (LMTD vs biaya).</p>
  <h4>Keterkaitan</h4><p>Memperluas perhitungan destruksi eksergi (6A) menjadi indikator persentase.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perbandingan Q̇_dingin / Q̇_panas sebagai efisiensi hukum kedua.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Beda Suhu Minimum (Pinch Point) terhadap Ireversibilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Dampak Beda Suhu Minimum (Pinch Point) terhadap Ireversibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana mempersempit pendekatan suhu (approach temperature) menekan destruksi eksergi.</p>
  <h4>Poin bahasan</h4><p>Trade-off antara penurunan destruksi eksergi (ΔT kecil) dan lonjakan luas permukaan perpindahan kalor yang diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>İ = T_0 · Q̇ · (1/T_c − 1/T_h); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot profil suhu T vs Q̇ untuk kedua aliran, 2) identifikasi lokasi ΔT terkecil (pinch point), 3) evaluasi perubahan İ bila ΔT dipersempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan 1.000 kW kalor dari fluida 500 K ke 300 K (T_0 = 300 K) menghasilkan destruksi eksergi 400 kW, sedangkan dari 350 K ke 300 K hanya 142,9 kW. Latihan: sebutkan alasan industri jarang mendesain ΔT pendekatan di bawah 3–5 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis jaringan penukar panas (Pinch Analysis pabrik penuh).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan akar fisik ireversibilitas termal yang dihitung di 6A.</p>
  <h4>Kesalahan umum</h4><p>Memakai uap bertekanan sangat tinggi hanya untuk memanaskan air hangat 60 °C.</p>
  </details>

  <details>
  <summary><h3>D. Kontribusi Jatuh Tekanan (Gesekan) terhadap Destruksi Eksergi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Kontribusi Jatuh Tekanan (Gesekan) terhadap Destruksi Eksergi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan kerugian eksergi akibat beda suhu dari kerugian akibat gesekan fluida di dalam pipa.</p>
  <h4>Poin bahasan</h4><p>Pada aliran gas bertekanan rendah, penurunan tekanan ΔP menyumbang kenaikan entropi −R ln(P_2/P_1) yang signifikan terhadap konsumsi daya kipas.</p>
  <h4>Definisi &amp; notasi</h4><p>Ṡ_gen,P = −ṁ · R · ln(P_2 / P_1) (gas ideal); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur jatuh tekanan ΔP di kedua sisi fluida, 2) hitung porsi Ṡ_gen akibat tekanan, 3) bandingkan dengan porsi Ṡ_gen akibat ΔT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pendingin udara tekanan rendah, jika ΔP terlalu tinggi akibat kerak debu (fouling), daya kipas naik drastis sehingga rugi mekanisnya menyamai rugi termal. Latihan: jelaskan efek pengurangan kecepatan aliran terhadap rugi termal vs rugi tekanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung koefisien gesekan Moody pipa secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis eksergi termal (6A–6C) dengan komponen hidrolik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jatuh tekanan saat menilai penukar panas gas–gas bertekanan rendah.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus Audit Eksergi Boiler vs Kondensor PLTU</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Studi Kasus Audit Eksergi Boiler vs Kondensor PLTU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan besar destruksi eksergi pada boiler (ΔT besar) dan kondensor (Q̇ besar, ΔT kecil).</p>
  <h4>Poin bahasan</h4><p>Data PLTU Bab 3: boiler mentransfer Q̇ = 198,91 MW dari gas 1.800 K ke air/uap rata-rata 600 K (T_0 = 300 K), dibandingkan pelepasan kalor kondensor mendekati suhu lingkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ṡ_gen,boiler = Q̇ · (1/600 − 1/1.800); İ_boiler = T_0 · Ṡ_gen,boiler; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung Ṡ_gen boiler, 2) kalikan T_0 = 300 K untuk memperoleh İ dalam MW, 3) bandingkan terhadap potensi kerja nyata yang masih tersisa pada uap kondensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: destruksi eksergi boiler mencapai Ṡ_gen = 221,0 kW/K atau İ = 66,31 MW (sekitar 33,3% dari masukan kalor!), jauh lebih besar daripada eksergi yang terbuang di kondensor. Latihan: jelaskan mengapa menaikkan suhu rata-rata penyerapan kalor boiler jauh lebih efektif daripada mencoba memanfaatkan air kondensor bersuhu 35 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan ireversibilitas reaksi kimia pembakaran bahan bakar di ruang bakar.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kasus PLTU (Bab 3) dengan metodologi eksergi penukar panas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menargetkan penghematan utama PLTU hanya pada pemanfaatan air hangat kondensor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Turbin Gas dan Pembangkit Tenaga Siklus Gabungan (Pengantar Kasus)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan pembacaan data pabrikan untuk membandingkan kinerja turbin gas sederhana dan manfaat pemulihan kalor buang (HRSG).</p>

  <details>
  <summary><h3>A. Membaca Lembar Data Kinerja Turbin Gas Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Membaca Lembar Data Kinerja Turbin Gas Industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak parameter rasio tekanan, suhu gas buang, efisiensi termal, dan laju aliran gas dari katalog pabrikan.</p>
  <h4>Poin bahasan</h4><p>Identifikasi rating ISO (15 °C, 101,3 kPa), heat rate, dan sensitivitas penurunan daya (derating) di iklim tropis 35 °C.</p>
  <h4>Definisi &amp; notasi</h4><p>W_net = m_g · q_in · η_th; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat suhu ambient desain ISO versus lokasi pabrik, 2) baca rasio tekanan dan suhu gas buang (TIT/EGT), 3) periksa kurva koreksi derating.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin gas yang dinilai 50 MW pada kondisi ISO 15 °C dapat mengalami penurunan daya sebesar 10%–14% saat beroperasi di lingkungan tropis 35 °C akibat udara lebih renggang. Latihan: jelaskan dua alasan termodinamika mengapa udara panas menurunkan kinerja turbin gas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme pendinginan film sudu turbin atau sistem bakar dry low-NOx.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan data kasus pembangkit gas sebelum evaluasi kombinasi uap.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitas ISO katalog secara mentah untuk lokasi pembangkit di daerah pantai tropis.</p>
  </details>

  <details>
  <summary><h3>B. Peluang Pemulihan Kalor Gas Buang melalui HRSG</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Peluang Pemulihan Kalor Gas Buang melalui HRSG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung potensi energi termal yang tersisa pada gas buang turbin gas bersuhu 500–580 °C.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mutu eksergi gas buang turbin gas (tinggi, mampu memproduksi uap bertekanan) dibanding air pendingin kondensor PLTU (rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_HRSG = ṁ_g · c_pg · (T_in − T_stack); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur laju massa dan suhu gas buang masuk HRSG, 2) tentukan suhu cerobong minimum (hindari kondensasi asam), 3) hitung kalor termal tersedia Q̇_HRSG.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gas buang 100 kg/s (c_p = 1,10 kJ/(kg·K)) didinginkan dari 540 °C ke 140 °C di HRSG melepas Q̇ = 44,0 MW kalor termal untuk menggerakkan siklus uap bawah. Latihan: sebutkan risiko korosi bila suhu gas cerobong diturunkan terlalu rendah pada bahan bakar berbelerang.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang konfigurasi drum uap multi-tekanan (HP/IP/LP HRSG).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip PLTU (Bab 3) dan turbin gas (7A).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suhu titik embun asam saat menetapkan target suhu keluar cerobong HRSG.</p>
  </details>

  <details>
  <summary><h3>C. Neraca Gabungan Efisiensi PLTGU (Siklus Kombinasi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Neraca Gabungan Efisiensi PLTGU (Siklus Kombinasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai lonjakan efisiensi gabungan ketika turbin gas dan siklus uap dirangkai seri.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan daya kedua siklus terhadap satu sumber bahan bakar utama pada turbin gas.</p>
  <h4>Definisi &amp; notasi</h4><p>η_CC = (Ẇ_GT + Ẇ_ST) / Q̇_in,GT; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung daya turbin gas, 2) hitung daya turbin uap dari kalor HRSG, 3) bagi daya total terhadap energi bahan bakar awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika turbin gas 50 MW beroperasi pada η_GT = 36% (Q̇_in = 138,9 MW) dan siklus uap HRSG menambah 25 MW tanpa tambahan bahan bakar, efisiensi gabungan melonjak ke 75 / 138,9 = 54,0%. Latihan: jelaskan mengapa efisiensi PLTGU mampu melampaui batas praktis PLTU tunggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaanoptimasi tekanan uap HRSG secara analitik.</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan integrasi dua siklus dari Buku 66 tanpa mengulang penurunannya.</p>
  <h4>Kesalahan umum</h4><p>Menghitung efisiensi gabungan sebagai rata-rata aritmetika efisiensi turbin gas dan turbin uap.</p>
  </details>

  <details>
  <summary><h3>D. Diagnosis Efisiensi Rendah Akibat Fouling Kompresor GT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Diagnosis Efisiensi Rendah Akibat Fouling Kompresor GT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala penurunan efisiensi kompresor aksial turbin gas akibat debu dan partikel garam.</p>
  <h4>Poin bahasan</h4><p>Kenaikan suhu keluar kompresor, penurunan rasio tekanan, serta jadwal pencucian kompresor (online/offline washing).</p>
  <h4>Definisi &amp; notasi</h4><p>η_C = (T_2s − T_1) / (T_2a − T_1); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan T_2a aktual terhadap T_2a bersih pada rasio tekanan yang sama, 2) pantau penurunan daya keluaran, 3) jadwalkan pencucian sebelum kehilangan daya melampaui ambang ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penumpukan kerak halus pada sudu kompresor menurunkan η_C dari 86% menjadi 83%, memaksa turbin memakai sebagian daya lebih besar hanya untuk memutar kompresor. Latihan: sebutkan manfaat filtrasi udara masuk berlapis di pembangkit pesisir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur mekanis pembersihan kimia offline sudu kompresor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis sistem pembangkit (Bab 3E dan 7A).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan laju bahan bakar terus-menerus untuk mengkompensasi penurunan daya akibat kompresor kotor.</p>
  </details>

  <details>
  <summary><h3>E. Peran Turbin Gas sebagai Pemikul Beban Puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Peran Turbin Gas sebagai Pemikul Beban Puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan fleksibilitas operasi turbin gas sederhana (open cycle) versus PLTU uap besar.</p>
  <h4>Poin bahasan</h4><p>Waktu start-up cepat, biaya kapital per kW, efisiensi beban parsial, dan pemilihan teknologi sesuai profil beban jaringan listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya bahan bakar per kWh = (HR / 3.600) × harga energi/kWh; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan jam operasi tahunan (peak vs base load), 2) bandingkan heat rate masing-masing unit, 3) pilih teknologi paling sesuai profil operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit beban puncak yang hanya beroperasi 400 jam/tahun lebih diuntungkan oleh waktu start-up cepat turbin gas meskipun efisiensi termalnya lebih rendah dari PLTU. Latihan: sebutkan alasan termodinamika mengapa PLTU besar lambat merespons perubahan beban mendadak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema pasar tarif listrik dan kontrak jual beli daya (PPA).</p>
  <h4>Keterkaitan</h4><p>Menutup tinjauan pembangkit termal sebelum beralih ke mesin diesel dan kogenerasi (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Memilih unit berdasarkan efisiensi puncak semata tanpa mempertimbangkan pola jam operasi tahunan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Studi Kasus Motor Diesel dan Sistem Kogenerasi (CHP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis keuntungan rasio kompresi tinggi pada motor diesel serta pemanfaatan ganda listrik–panas dalam sistem kogenerasi.</p>

  <details>
  <summary><h3>A. Evaluasi Efisiensi Motor Diesel vs Motor Bensin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Evaluasi Efisiensi Motor Diesel vs Motor Bensin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan termodinamika pengapian kompresi tanpa katup throttle pada beban parsial.</p>
  <h4>Poin bahasan</h4><p>Rasio kompresi tinggi (16–20), pembakaran tekanan konstan pendekatan (cut-off ratio), dan minimnya pumping loss pada beban ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>η_Diesel = 1 − [1 / r^(k−1)] · [(r_c^k − 1) / (k(r_c − 1))]; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan r tipikal diesel vs bensin, 2) perhatikan penalti faktor cut-off ratio r_c, 3) bandingkan efisiensi aktual pada beban 25%–75%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun r_c &gt; 1 mengurangi efisiensi dibanding siklus Otto pada r sama, kemampuan diesel beroperasi pada r = 18 tanpa knocking membuat efisiensi efektifnya tetap jauh melampaui motor bensin terutama di beban parsial. Latihan: jelaskan mengapa motor bensin tidak bisa memakai rasio kompresi 18.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain injektor bahan bakar common-rail tekanan ultra-tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi studi kasus motor bensin (Bab 2) dengan mesin pengapian kompresi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan efisiensi motor diesel selalu lebih rendah dari Otto karena rumus cut-off ratio.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Kogenerasi (CHP) dan Faktor Pemanfaatan Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Konsep Kogenerasi (CHP) dan Faktor Pemanfaatan Energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur peningkatan drastis pemanfaatan energi bahan bakar saat kalor buang mesin dimanfaatkan langsung.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara efisiensi listrik tunggal (η_el ≈ 38%–42%) dan faktor pemanfaatan energi total (EUF ≈ 75%–85%) pada pabrik atau rumah sakit.</p>
  <h4>Definisi &amp; notasi</h4><p>EUF = (Ẇ_el + Q̇_panas) / Q̇_bahan_bakar; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung daya listrik yang dibangkitkan, 2) ukur kalor berguna yang dipulihkan dari gas buang dan jaket air pendingin, 3) jumlahkan keduanya sebelum dibagi energi bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: genset diesel/gas 1.000 kW dengan η_el = 40% (masukan bahan bakar 2.500 kW) yang memulihkan 1.000 kW kalor air panas/uap mencapai EUF = 2.000 / 2.500 = 80%. Latihan: jelaskan mengapa kogenerasi lebih bernilai di fasilitas dengan kebutuhan panas dan listrik serentak.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan studi kelayakan finansial investasi pipa distribusi panas pabrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan neraca kalor motor (Bab 2D) dengan pemanfaatan kalor tingkat lanjut.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai listrik (kW) dan kalor (kW) tanpa melaporkan keduanya secara terpisah pada analisis hukum kedua.</p>
  </details>

  <details>
  <summary><h3>C. Neraca Eksergi Sistem Kogenerasi vs Pembangkitan Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Neraca Eksergi Sistem Kogenerasi vs Pembangkitan Terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa menggabungkan pembangkitan listrik dan panas lebih hemat bahan bakar daripada boiler + listrik PLN terpisah.</p>
  <h4>Poin bahasan</h4><p>Perbandingan penghematan energi primer (PES) dan pengurangan destruksi eksergi dibanding memakai bahan bakar gas langsung hanya untuk air hangat.</p>
  <h4>Definisi &amp; notasi</h4><p>PES = 1 − 1 / (η_el/η_el,ref + η_th/η_th,ref); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan efisiensi acuan listrik jaringan dan boiler terpisah, 2) masukkan η_el dan η_th unit CHP, 3) hitung penghematan energi primer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dibandingkan pembangkit terpisah (η_el,ref = 40%) dan boiler (η_th,ref = 85%), unit CHP dengan η_el = 38% dan η_th = 42% menghasilkan PES = 1 − 1/(0,95 + 0,494) = 30,8%. Latihan: jelaskan makna fisik nilai PES negatif pada unit CHP yang tidak cocok beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci skema sertifikasi kogenerasi efisiensi tinggi di regulasi energi Uni Eropa.</p>
  <h4>Keterkaitan</h4><p>Memperluas analisis eksergi (Bab 6) ke sistem energi terpadu.</p>
  <h4>Kesalahan umum</h4><p>Membangun unit CHP di lokasi yang tidak memiliki kebutuhan panas stabil sepanjang hari.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi Pendingin Absorpsi (Trigenerasi / CCHP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Integrasi Pendingin Absorpsi (Trigenerasi / CCHP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan kalor buang bersuhu 80–120 °C untuk menggerakkan mesin pendingin absorpsi air–LiBr.</p>
  <h4>Poin bahasan</h4><p>Konversi panas buang menjadi air dingin (chilled water) untuk AC gedung perkantoran atau industri makanan di iklim tropis.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_abs = Q̇_dingin / Q̇_panas_penggerak; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan suhu kalor buang mencukupi untuk generator absorpsi, 2) hitung kapasitas air dingin berdasarkan COP_abs ≈ 0,7 (single-effect), 3) cek kebutuhan menara pendingin tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kalor buang 1.000 kW dari unit CHP di gedung tropis dapat menggerakkan chiller absorpsi single-effect (COP = 0,70) untuk menghasilkan 700 kW kapasitas pendinginan tanpa kompresor listrik besar. Latihan: sebutkan mengapa chiller absorpsi membutuhkan menara pendingin lebih besar dari chiller kompresi uap biasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva kristalisasi larutan LiBr–air secara kimiawi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem pendingin (Bab 4) dengan kogenerasi (Bab 8B).</p>
  <h4>Kesalahan umum</h4><p>Memasang chiller absorpsi di lokasi yang sudah memiliki pasokan listrik murah tanpa kalor buang.</p>
  </details>

  <details>
  <summary><h3>E. Diagnosis Beban Termal Tidak Seimbang pada Sistem CHP</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Diagnosis Beban Termal Tidak Seimbang pada Sistem CHP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kerugian ketika produksi listrik dipaksa tinggi saat kebutuhan panas proses rendah.</p>
  <h4>Poin bahasan</h4><p>Dumping kalor ke radiator darurat (dump radiator), operasi mode islanding versus paralel jaringan PLN, dan penggunaan tangki penyimpan panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio panas-ke-listrik (HPR) = Q̇_panas / Ẇ_el; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot profil kebutuhan listrik dan panas per jam, 2) bandingkan HPR beban terhadap HPR unit CHP, 3) evaluasi kapasitas tangki penyangga termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pabrik hanya butuh 300 kW panas saat mesin CHP menghasilkan 1.000 kW kalor buang, sebanyak 700 kW terpaksa dibuang ke udara sehingga EUF anjlok dari 80% menjadi hanya 52%. Latihan: sebutkan dua strategi untuk meratakan selisih HPR sepanjang hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang logika PLC perpindahan beban generator.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus CHP dan mengantar menuju analisis refrigerasi komersial (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan unit CHP berdasarkan beban listrik penuh sambil mengabaikan pembuangan kalor ke udara.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Evaluasi Sistem Refrigerasi Komersial dan Chiller Gedung</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas studi kasus kulkas domestik (Bab 4) ke sistem chiller gedung dan pendingin ruang beku (cold storage) dengan diagnosis kinerja aktual.</p>

  <details>
  <summary><h3>A. Indikator Kinerja Chiller: COP, EER, dan kW/TR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Indikator Kinerja Chiller: COP, EER, dan kW/TR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara presisi satuan katalog pendinginan industri yang sering tercampur antar-pabrikan.</p>
  <h4>Poin bahasan</h4><p>Hubungan 1 ton refrigerasi (TR) = 3,517 kW, konversi kW/TR terhadap COP, serta standar titik beban parsial IPLV.</p>
  <h4>Definisi &amp; notasi</h4><p>COP = 3,517 / (kW/TR); EER = 3,412 × COP; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca konsumsi daya total chiller (kW) dan kapasitas (TR), 2) hitung kW/TR, 3) konversi ke COP tanpa satuan untuk dibandingkan dengan batas Carnot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chiller sentrifugal modern dengan efisiensi 0,60 kW/TR memiliki COP = 3,517 / 0,60 = 5,86 (sangat efisien pada beban penuh). Latihan: hitung COP sebuah AC split dengan konsumsi 1,0 kW untuk kapasitas 3,517 kW (kunci: 3,52).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan beban pendinginan dinding gedung (cooling load ASHRAE).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter kulkas domestik (Bab 4) ke skala komersial.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi dua chiller ketika satu memakai kW/TR (lebih kecil lebih baik) dan satunya COP (lebih besar lebih baik).</p>
  </details>

  <details>
  <summary><h3>B. Chiller Berpendingin Udara vs Berpendingin Air</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Chiller Berpendingin Udara vs Berpendingin Air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan selisih suhu kondensasi dan kebutuhan daya kompresor antara air-cooled dan water-cooled chiller.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan air-cooled pada suhu bola kering udara luar versus water-cooled pada suhu bola basah melalui menara pendingin (cooling tower).</p>
  <h4>Definisi &amp; notasi</h4><p>T_kond,air-cooled lebih tinggi dari T_kond,water-cooled; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat suhu bola kering dan bola basah lokasi gedung, 2) bandingkan suhu kondensasi kedua tipe chiller, 3) masukkan konsumsi daya pompa dan kipas menara pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu udara 34 °C (bola kering) dan bola basah 27 °C, water-cooled chiller dapat beroperasi dengan suhu kondensasi sekitar 36–38 °C, sedangkan air-cooled mencapai 45–48 °C sehingga COP air-cooled turun nyata. Latihan: sebutkan syarat ketersediaan air dan lahan yang diperlukan oleh water-cooled chiller.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengolahan air kimia anti-Legionella menara pendingin.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep ΔT_lift (Bab 5A) ke pemilihan sistem AC gedung.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kW/TR chiller saja tanpa memasukkan daya pompa air kondensor dan kipas cooling tower.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Penurunan Suhu Evaporasi pada Cold Storage</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Dampak Penurunan Suhu Evaporasi pada Cold Storage.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai penalti energi drastis ketika suhu ruang beku disetel lebih rendah dari kebutuhan produk.</p>
  <h4>Poin bahasan</h4><p>Kenaikan volume spesifik uap refrigeran di saluran isap, penurunan laju aliran massa kompresor, dan lonjakan daya per unit pendinginan.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔCOP ≈ 2%–4% per 1 °C kenaikan T_evap; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan suhu target penyimpanan produk yang benar, 2) hitung ulang COP bila T_evap dinaikkan 2–3 °C, 3) monitor ketebalan bunga es pada koil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyetel cold storage ikan beku pada −25 °C padahal standar kebutuhan cukup −18 °C memaksa rasio tekanan kompresor melonjak dan memboroskan energi listrik secara signifikan setiap jam. Latihan: jelaskan efek fisik menurunnya suhu evaporasi terhadap rapat massa gas isap kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci tata letak panel insulasi poliuretan ruang cold storage.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi sensitivitas ΔT_lift pada pendinginan suhu rendah.</p>
  <h4>Kesalahan umum</h4><p>Memasang set point serendah mungkin sebagai margin aman tanpa menyadari lonjakan konsumsi listrik.</p>
  </details>

  <details>
  <summary><h3>D. Katup Ekspansi Termostatik (TXV) vs Pipa Kapiler</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Katup Ekspansi Termostatik (TXV) vs Pipa Kapiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kontrol superheat aktif pada sistem komersial dengan restriksi pasif pipa kapiler.</p>
  <h4>Poin bahasan</h4><p>Kemampuan TXV dan katup ekspansi elektronik (EEV) menjaga superheat stabil saat beban berubah drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_SH = T_keluar_evap − T_jenuh(P_evap); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur suhu pipa keluaran evaporator dengan termometer kontak, 2) konversi tekanan isap ke suhu jenuh, 3) periksa apakah ΔT_SH berada di rentang aman 5–8 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika pintu cold storage dibuka berulang kali sehingga beban panas melonjak, TXV membuka lebih lebar agar permukaan evaporator tetap optimal tanpa membiarkan cairan masuk ke kompresor. Latihan: jelaskan risiko bila ΔT_SH terbaca mendekati 0 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman kontrol PID pada katup ekspansi elektronik (EEV).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis pipa kapiler (Bab 4C) dengan perangkat skala besar.</p>
  <h4>Kesalahan umum</h4><p>Mengubah setelan sekrup TXV tanpa mengukur suhu pipa dan tekanan evaporator secara bersamaan.</p>
  </details>

  <details>
  <summary><h3>E. Diagnosis Fouling Kondensor dan Udara Non-Kondensasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Diagnosis Fouling Kondensor dan Udara Non-Kondensasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penalti daya kompresor akibat kerak kapur air atau kebocoran udara ke dalam sistem refrigerasi.</p>
  <h4>Poin bahasan</h4><p>Tekanan kepala (head pressure) terlalu tinggi, kenaikan suhu buang kompresor, dan gejala udara terjebak pada kondensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Approach_kond = T_kondensasi − T_air_keluar_kond; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung approach temperature kondensor harian, 2) bandingkan dengan data komisioning awal, 3) jadwalkan pembersihan tabung atau purging gas non-kondensasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: naiknya approach kondensor dari 2 °C menjadi 6 °C menandakan lapisan kerak tebal di tabung penukar panas yang mendorong kenaikan konsumsi daya chiller hingga belasan persen. Latihan: jelaskan mengapa gas tak terkondensasi (seperti udara/nitrogen) menumpuk di bagian atas kondensor dan menghambat perpindahan kalor.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci metode pembersihan mekanis sikat tabung atau asam kimiawi.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian studi kasus pendinginan sebelum beralih ke sintesis eksergi pabrik (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan suhu air pasok menara pendingin sementara tabung kondensor tetap penuh kerak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Audit Eksergi Terpadu Pabrik dan Sistem Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum cara menyusun neraca eksergi pabrik secara utuh untuk memetakan komponen penyumbang kerugian terbesar.</p>

  <details>
  <summary><h3>A. Diagram Grassmann (Aliran Eksergi) vs Sankey (Energi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Diagram Grassmann (Aliran Eksergi) vs Sankey (Energi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan visualisasi aliran kuantitas energi terhadap visualisasi penurunan mutu kerja berguna.</p>
  <h4>Poin bahasan</h4><p>Diagram Sankey selalu tertutup (energi kekal), sedangkan diagram Grassmann menyusut karena setiap proses nyata menghancurkan eksergi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ėx_in = Ėx_produk + Ėx_buang + İ_total; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung eksergi aliran masuk bahan bakar/listrik, 2) tentukan destruksi eksergi İ tiap unit, 3) gambar lebar panah proporsional terhadap MW eksergi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada diagram Sankey PLTU, kondensor tampak sebagai kebocoran terbesar, sedangkan pada diagram Grassmann boiler justru menjadi blok penyusut terbesar akibat İ = 66,31 MW (Bab 6E). Latihan: jelaskan mengapa diagram Grassmann lebih berguna bagi insinyur optimasi efisiensi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak grafis untuk menggambar diagram aliran otomatis.</p>
  <h4>Keterkaitan</h4><p>Mensintesis konsep eksergi Bab 1B, 1E, dan 6 menjadi alat komunikasi manajemen.</p>
  <h4>Kesalahan umum</h4><p>Mengira lebar panah yang menyusut pada diagram Grassmann menandakan adanya kehilangan energi ke udara luar.</p>
  </details>

  <details>
  <summary><h3>B. Indikator Rasio Destruksi Eksergi (y_D)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Indikator Rasio Destruksi Eksergi (y_D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan prioritas investasi perbaikan menggunakan peringkat persentase destruksi eksergi per komponen.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio destruksi eksergi terhadap masukan eksergi bahan bakar total maupun terhadap destruksi total pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>y_D,k = İ_k / Ėx_F,tot; y_D,k* = İ_k / İ_tot; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) daftar nilai İ seluruh perangkat utama, 2) urutkan dari terbesar ke terkecil (diagram Pareto), 3) fokuskan studi perbaikan pada dua atau tiga peringkat teratas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila destruksi eksergi total sistem 100 MW dengan boiler 66,31 MW dan turbin 18,0 MW, maka y_D* boiler adalah 66,3% dan turbin 18,0%. Latihan: jelaskan mengapa komponen dengan y_D* di bawah 2% jarang layak menjadi target retrofit mahal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kepekaan biaya kapital (exergoeconomic factor f).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemetaan eksergi (10A) dengan pengambilan keputusan pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan anggaran retrofit besar untuk memperbaiki komponen yang hanya menyumbang sedikit destruksi eksergi.</p>
  </details>

  <details>
  <summary><h3>C. Destruksi Eksergi yang Dapat Dihindari vs Tak Dapat Dihindari</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Destruksi Eksergi yang Dapat Dihindari vs Tak Dapat Dihindari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kerugian akibat keterbatasan desain saat ini dari kerugian mutlak hukum alam dan batas material.</p>
  <h4>Poin bahasan</h4><p>Konsep avoidable vs unavoidable exergy destruction untuk menetapkan target penghematan yang realistis.</p>
  <h4>Definisi &amp; notasi</h4><p>İ_total = İ_avoidable + İ_unavoidable; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan spesifikasi teknologi terbaik yang tersedia saat ini (mis. η_T = 92%, ΔT_min = 5 K), 2) hitung İ_unavoidable, 3) kurangi dari İ aktual untuk memperoleh potensi nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: boiler pembakaran bahan bakar fosil memiliki İ_unavoidable besar karena batas suhu metalurgi dan reaksi kimia ireversibel; potensi penghematan realistis terletak pada pengurangan udara berlebih dan pemanasan awal udara bakar. Latihan: sebutkan contoh destruksi eksergi avoidable pada kompresor pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan optimasi exergoeconomic lanjutan berbasis matriks biaya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peringkat rasio y_D (10B) agar target perbaikan tetap realistis.</p>
  <h4>Kesalahan umum</h4><p>Menuntut manajemen mencapai efisiensi hukum kedua 100% yang mustahil secara teknologi dan ekonomi.</p>
  </details>

  <details>
  <summary><h3>D. Peran Insulasi dan Pencegahan Kebocoran Uap/Udara Tekan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Peran Insulasi dan Pencegahan Kebocoran Uap/Udara Tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai eksergi terbuang akibat kebocoran kecil pada pipa uap bertekanan atau jaringan udara tekan.</p>
  <h4>Poin bahasan</h4><p>Karena udara tekan dibuat dari listrik murni (mutu eksergi 100%), setiap kebocoran pipa menyia-nyiakan daya listrik kompresor secara langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>İ_bocor = ṁ_bocor · ψ_fluida; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) lakukan inspeksi ultrasonik kebocoran udara tekan dan jebakan uap (steam trap), 2) estimasi laju massa bocor, 3) hitung eksergi dan biaya listrik tahunannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kehilangan 10 kW daya listrik akibat kebocoran udara tekan selama 8.000 jam operasi per tahun membuang 80.000 kWh energi bermutu tinggi. Latihan: bandingkan urgensi menambal kebocoran uap 10 bar versus kebocoran air hangat 40 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas SOP pengoperasian alat deteksi kebocoran ultrasonik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan temuan pemeliharaan praktis dengan konsep mutu eksergi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebocoran udara tekan kecil tidak merugikan karena udaranya gratis dan tidak beracun.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun Rekomendasi Audit Energi dan Eksergi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Menyusun Rekomendasi Audit Energi dan Eksergi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan teknis yang memadukan kelengkapan data hukum pertama dan ketajaman diagnosis hukum kedua.</p>
  <h4>Poin bahasan</h4><p>Struktur laporan: ringkasan eksekutif, neraca energi/eksergi baseline, daftar peluang perbaikan (tanpa biaya, biaya rendah, investasi modal), dan estimasi penghematan kWh.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode pengembalian (Payback) = Biaya Investasi / Penghematan Tahunan; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) validasi penutupan neraca baseline, 2) prioritaskan perbaikan dengan payback cepat dan dampak eksergi besar, 3) cantumkan asumsi tarif energi dan jam operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbaikan vakum kondensor dan pembersihan kerak penukar panas umumnya memiliki waktu balik modal singkat dibanding penggantian unit turbin baru. Latihan: sebutkan tiga parameter wajib yang harus dicantumkan di samping setiap angka penghematan kWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar sertifikasi auditor energi ISO 50002 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian evaluasi eksergi sebelum masuk ke metode diagnostik dan perbandingan lintas kasus (Bab 11–20).</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan rekomendasi penghematan tanpa menyertakan kondisi beban acuan (baseline) yang jelas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Diagnosis Penyebab Efisiensi Rendah pada Sistem Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyistematiskan akar penyebab penurunan efisiensi yang berulang di mesin, kulkas, dan pembangkit.</p>

  <details>
  <summary><h3>A. Matriks Gejala vs Akar Masalah Termodinamika</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Matriks Gejala vs Akar Masalah Termodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan anomali pembacaan sensor dengan mekanisme rugi energi yang mendasarinya.</p>
  <h4>Poin bahasan</h4><p>Pola gejala: suhu keluar terlalu tinggi, tekanan buang meningkat, konsumsi daya naik untuk keluaran tetap, dan penurunan ΔT fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi(%) = (Nilai_aktual − Nilai_desain) / Nilai_desain × 100%; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan seluruh pembacaan operasi dengan kurva komisioning awal, 2) kelompokkan deviasi menurut komponen (pompa, turbin, HX, kompresor), 3) lakukan uji isolasi untuk memastikan akar masalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi tekanan kondensor naik dan subcooling turun pada chiller hampir selalu menunjuk ke masalah kondensor kotor atau kurang aliran air pendingin. Latihan: jelaskan arti naiknya suhu gas buang boiler bersamaan dengan turunnya produksi uap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pakar kecerdasan buatan (machine learning predictive maintenance).</p>
  <h4>Keterkaitan</h4><p>Menyatukan daftar periksa diagnosis dari Bab 2E, 3E, 4E, dan 9E.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan perbaikan besar hanya dari satu indikator sensor tanpa memeriksa keterkaitan antar-titik.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Kinerja Akibat Kebocoran Internal (Bypass)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Penurunan Kinerja Akibat Kebocoran Internal (Bypass).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek katup bocor, seal labirin turbin aus, dan katup bypass penukar panas yang tidak rapat.</p>
  <h4>Poin bahasan</h4><p>Aliran fluida yang memintas area kerja menurunkan kerja poros berguna atau mengurangi efektivitas pertukaran kalor secara senyap.</p>
  <h4>Definisi &amp; notasi</h4><p>Ẇ_hilang = ṁ_bypass · Δh_efektif; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek suhu pipa hilir katup isolasi/bypass menggunakan kamera termal atau termometer kontak, 2) bandingkan aliran terukur terhadap keluaran termal aktual, 3) kuantifikasi rugi MW/kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup bypass economizer atau feedwater heater yang merembes sebesar 5% dari aliran total langsung menaikkan beban bahan bakar boiler secara kontinu tanpa menimbulkan alarm getaran. Latihan: sebutkan cara sederhana mendeteksi steam trap yang macet terbuka (blow-through).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengelasan perbaikan katup bertekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis komponen berputar (Bab 7D) dengan jalur pipa statis.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan katup bypass yang jarang disentuh saat mencari penyebab naiknya konsumsi bahan bakar.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Operasi di Luar Titik Desain (Off-Design)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Dampak Operasi di Luar Titik Desain (Off-Design).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penurunan efisiensi tajam ketika perangkat beroperasi jauh di bawah beban nominalnya.</p>
  <h4>Poin bahasan</h4><p>Kurva efisiensi turbin, kompresor, dan pompa yang melandai tajam pada beban parsial 30%–50%, serta peran penggerak kecepatan variabel (VFD).</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum afinitas: Ẇ ∝ N^3 (pompa/kipas); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur fraksi beban operasi harian terhadap kapasitas desain, 2) bandingkan konsumsi daya dengan katup throttle vs VFD, 3) pertimbangkan pembagian unit (staging).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengurangi laju aliran kipas pendingin menjadi 80% memakai VFD secara teoretis menurunkan kebutuhan daya menjadi sekitar 0,8^3 = 51,2% dibanding membiarkannya penuh lalu dicekik damper. Latihan: sebutkan alasan dua chiller kecil sering lebih hemat daripada satu chiller raksasa di gedung berbeban fluktuatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas harmonik listrik yang ditimbulkan inverter VFD.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip beban parsial motor (Bab 2C) dan pompa kalor (Bab 5D).</p>
  <h4>Kesalahan umum</h4><p>Mendesain kapasitas mesin dua kali lipat kebutuhan puncak dengan alasan berjaga-jaga.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Degradasi Mekanis vs Degradasi Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Analisis Degradasi Mekanis vs Degradasi Termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kerugian akibat keausan gesek mekanis (suara, getaran, suhu bantalan) dari kerugian termodinamika fluida.</p>
  <h4>Poin bahasan</h4><p>Pemisahan efisiensi isentropik fluida (η_is) terhadap efisiensi mekanis/elektrik poros dan motor.</p>
  <h4>Definisi &amp; notasi</h4><p>η_total = η_is · η_mek · η_el; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung η_is dari entalpi masuk dan keluar fluida saja, 2) ukur daya listrik masukan motor, 3) hitung selisihnya sebagai rugi mekanis–elektrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suhu keluar kompresor tetap sesuai desain tetapi arus listrik motor naik 8%, masalahnya kemungkinan berada pada bantalan aus, sabuk V kendur, atau gangguan motor listrik — bukan katup refrigeran. Latihan: sebutkan manfaat mengukur daya listrik dan sifat fluida secara serentak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spektrum getaran bantalan (FFT vibration analysis).</p>
  <h4>Keterkaitan</h4><p>Menghindari salah diagnosis antara kerusakan termal dan kerusakan mekanis.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan masalah siklus fluida ketika efisiensi motor penggerak sebenarnya yang menurun.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Perbaikan Melalui Uji Pasca-Retrofit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Validasi Perbaikan Melalui Uji Pasca-Retrofit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan penghematan energi aktual setelah pembersihan, penambalan bocor, atau penggantian komponen.</p>
  <h4>Poin bahasan</h4><p>Pengukuran sebelum–sesudah (pre–post) pada kondisi beban, suhu lingkungan, dan tekanan yang telah dinormalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan terkoreksi = (Kons_pre − Kons_post) × faktor koreksi cuaca/beban; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat kondisi baseline minimal satu periode penuh sebelum perbaikan, 2) ulangi pengukuran dengan sensor yang sama setelah perbaikan, 3) normalisasi beda suhu lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan konsumsi listrik AC bulan hujan (dingin) setelah servis terhadap bulan kemarau (panas) sebelum servis akan melebih-lebihkan efektivitas servis secara keliru. Latihan: sebutkan acuan protokol internasional untuk pengukuran dan verifikasi penghematan energi (IPMVP).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian perhitungan statistik regresi berganda M&amp;V.</p>
  <h4>Keterkaitan</h4><p>Menutup bab diagnosis sistematis sebelum membahas studi komparatif dan sintetis (Bab 12–20).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim keberhasilan perbaikan hanya dari tagihan listrik bulanan mentah tanpa koreksi produksi dan cuaca.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Keterbatasan Model Ideal dan Transisi ke Sistem Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah asumsi penyederhanaan yang paling sering meleset saat menerapkan buku ajar ke pabrik dan mesin aktual.</p>

  <details>
  <summary><h3>A. Batas Validitas Asumsi Udara Standar Dingin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Batas Validitas Asumsi Udara Standar Dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan asumsi k = 1,4 dan c_p konstan masih aman dan kapan variasi sifat gas suhu tinggi wajib digunakan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh kenaikan c_p dan penurunan rasio k pada gas pembakaran 800–2.000 K terhadap perhitungan efisiensi motor dan turbin gas.</p>
  <h4>Definisi &amp; notasi</h4><p>k(T) = c_p(T) / [c_p(T) − R]; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa rentang suhu maksimum dalam siklus, 2) bila ΔT melampaui 300 K, gunakan tabel sifat udara atau korelasi c_p(T), 3) bandingkan galat terhadap asumsi dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada motor bensin dengan T_3 mencapai 2.950,9 K (model ideal Bab 2A), asumsi c_v konstan 0,718 kJ/(kg·K) melebih-lebihkan suhu puncak dan efisiensi termal secara signifikan dibanding model c_v(T) variabel. Latihan: sebutkan arah perubahan nilai k udara ketika suhunya naik dari 300 K ke 1.500 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan polinomial NASA untuk entalpi reaksi gas pembakaran.</p>
  <h4>Keterkaitan</h4><p>Mengkoreksi asumsi penyederhanaan Bab 2A agar selaras dengan kondisi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai c_p = 1,005 kJ/(kg·K) untuk gas buang turbin gas pada suhu 1.400 K.</p>
  </details>

  <details>
  <summary><h3>B. Efek Kondisi Transien Start-Up dan Shutdown</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Efek Kondisi Transien Start-Up dan Shutdown.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan selisih kinerja harian nyata dibandingkan perhitungan tunak pada katalog pabrikan.</p>
  <h4>Poin bahasan</h4><p>Kehilangan energi untuk memanaskan massa logam boiler/pipa, pembakaran purge sebelum nyala, dan penurunan efisiensi selama pemanasan awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_startup = Σ(m_logam · c_logam · ΔT); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat durasi dan jumlah siklus start-up per minggu, 2) hitung konsumsi bahan bakar tambahan selama masa transien, 3) masukkan ke perhitungan efisiensi tahunan rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembangkit uap yang sering dimatikan dan dinyalakan (cycling) mengalami efisiensi rata-rata bulanan lebih rendah daripada efisiensi tunak 48,01% (Bab 3B) akibat kehilangan panas pemanasan logam dan purge. Latihan: jelaskan mengapa beban dasar kontinu memberi efisiensi tahunan terbaik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen tegangan termal retak lelah pada drum boiler.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas aliran tunak (Buku 65 Bab 16) dengan operasi pembangkit nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan efisiensi titik desain tunak langsung dengan jam operasi tanpa memasukkan rugi start-up.</p>
  </details>

  <details>
  <summary><h3>C. Ketidakidealan Fluida Kerja Nyata dan Kontaminan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Ketidakidealan Fluida Kerja Nyata dan Kontaminan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai bagaimana pelumas terbawa refrigeran, gas terlarut di air boiler, atau abu di gas buang menggeser sifat termodinamika.</p>
  <h4>Poin bahasan</h4><p>Pengaruh minyak pelumas kompresor pada titik didih refrigeran dan dampak kerak silika pada perpindahan kalor boiler.</p>
  <h4>Definisi &amp; notasi</h4><p>Δh_nyata ≠ Δh_murni; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa kemurnian fluida kerja dari hasil uji laboratorium rutin, 2) identifikasi apakah kontaminan mengganggu perpindahan kalor atau korosi, 3) lakukan filtrasi/blowdown terjadwal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebagian kecil minyak pelumas yang lolos ke evaporator chiller membentuk lapisan film pada dinding pipa sehingga menghambat pendidihan refrigeran dan memaksa suhu evaporasi turun. Latihan: sebutkan alasan air umpan boiler wajib mengalami proses demineralisasi dan deaerasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia pengolahan air boiler (pH, fosfat, oksigen scavenger).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis fouling fisik (Bab 9E) dengan efek kontaminasi fluida.</p>
  <h4>Kesalahan umum</h4><p>Membaca tabel uap atau R-134a murni tanpa menyadari penurunan performa akibat fluida terkontaminasi.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh Iklim Tropis dan Ketinggian Lokasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pengaruh Iklim Tropis dan Ketinggian Lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan ekspektasi daya dan efisiensi peralatan impor terhadap kondisi atmosfer lokal.</p>
  <h4>Poin bahasan</h4><p>Suhu lingkungan tinggi, kelembapan relatif tinggi (bola basah), dan penurunan tekanan udara pada lokasi pegunungan.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ = P / (R · T); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur tekanan barometrik dan suhu desain lokasi aktual, 2) hitung penurunan rapat massa udara dibanding kondisi ISO, 3) terapkan kurva koreksi derating pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selain suhu 35 °C yang menurunkan kerapatan udara, lokasi instalasi di ketinggian 1.000 m dpl (P ≈ 89,9 kPa) langsung memangkas aliran massa udara isapan mesin diesel atau turbin gas sekitar 11%. Latihan: jelaskan efek kelembapan tinggi terhadap kinerja menara pendingin di pesisir Indonesia.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci persamaan psikrometrik lengkap untuk udara lembap (dibahas pada rumpun Tata Udara).</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi derating turbin gas (Bab 7A) ke semua peralatan berpendingin udara.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan spesifikasi daya mesin standar permukaan laut 15 °C untuk proyek di dataran tinggi tropis.</p>
  </details>

  <details>
  <summary><h3>E. Kapan Memerlukan Simulasi Numerik atau CFD</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Kapan Memerlukan Simulasi Numerik atau CFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui batas kapan analisis siklus 0D/1D cukup dan kapan pemodelan 3D diperlukan.</p>
  <h4>Poin bahasan</h4><p>Analisis siklus global cocok untuk neraca energi/eksergi, sedangkan distribusi suhu lokal, titik panas ruang bakar, dan separasi aliran sudu membutuhkan CFD.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan 0D/1D vs 3D kontinu; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) selesaikan model termodinamika 0D/1D terlebih dahulu sebagai batas atas/bawah, 2) identifikasi apakah masalah bersifat geometri lokal, 3) hanya gunakan simulasi 3D bila diperlukan secara teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menentukan penghematan daya dari perbaikan vakum kondensor cukup memakai diagram h–s dalam hitungan menit, sementara mendesain ulang sudut baffle header kondensor agar tidak ada zona mati udara memerlukan simulasi CFD. Latihan: sebutkan dua risiko mengandalkan simulasi CFD tanpa validasi neraca energi dasar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pengoperasian perangkat lunak CFD maupun penyusunan mesh numerik.</p>
  <h4>Keterkaitan</h4><p>Menutup diskusi keterbatasan model ideal dan mengantar ke studi perbandingan antar-teknologi (Bab 13–20).</p>
  <h4>Kesalahan umum</h4><p>Membuang waktu berminggu-minggu membangun simulasi CFD rumit untuk soal yang dapat dijawab dengan neraca entalpi sederhana.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Perbandingan Energi dan Eksergi Antar-Sistem Konversi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyandingkan motor bensin, diesel, PLTU, PLTGU, kulkas, dan pompa kalor pada satu tabel evaluasi bersama.</p>

  <details>
  <summary><h3>A. Matriks Kinerja Lintas Teknologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Matriks Kinerja Lintas Teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi hukum pertama, efisiensi hukum kedua, dan rentang suhu kerja keenam sistem.</p>
  <h4>Poin bahasan</h4><p>Pola umum: sistem dengan selisih suhu besar dan sedikit tahap konversi mencapai efisiensi hukum kedua tertinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>η_II = η_I / η_batas; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) susun tabel berisi jenis sistem, suhu puncak, η_I/COP, dan η_II, 2) identifikasi pemborosan terbesar tiap teknologi, 3) catat domain aplikasi paling tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PLTU (Bab 3) mencapai η_I = 48,01% dan η_II = 73,5%, sedangkan pompa kalor geothermal (Bab 5) mencapai COP = 4,2 dengan η_II = 40,2%. Latihan: jelaskan mengapa kedua nilai η_II tersebut tidak berarti kualitas rekayasa pompa kalor buruk.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan indeks dampak lingkungan siklus hidup (LCA).</p>
  <h4>Keterkaitan</h4><p>Menyintesis hasil Bab 2–9 ke dalam satu kerangka perbandingan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka COP pompa kalor secara langsung dengan efisiensi termal mesin kalor.</p>
  </details>

  <details>
  <summary><h3>B. Peran Kerugian Perpindahan Kalor vs Kerugian Gesekan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Peran Kerugian Perpindahan Kalor vs Kerugian Gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan apakah rugi utama suatu sistem berasal dari ΔT besar atau dari rugi hidrolik/mekanis.</p>
  <h4>Poin bahasan</h4><p>Dominasi ireversibilitas termal pada boiler/penukar panas dibandingkan dominasi rugi mekanis/ekspansi pada turbin, kompresor, dan katup kapiler.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio İ_termal / İ_total; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilah destruksi eksergi tiap perangkat ke kategori termal, kimia, atau mekanis, 2) tentukan kategori terbesar, 3) sesuaikan strategi perbaikan teknisnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada PLTU, boiler mendominasi kerugian termal/kimia (66,31 MW dari ΔT 1.800 K ke 600 K), sedangkan pada motor bensin kerugian terbesar terbagi pada gas buang dan pendinginan. Latihan: sebutkan strategi paling tepat untuk menekan rugi mekanis kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemisahan ireversibilitas endogen vs eksogen lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dan Bab 10 menjadi klasifikasi praktis.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperhalus permukaan pipa boiler akan menghilangkan destruksi eksergi terbesar di boiler.</p>
  </details>

  <details>
  <summary><h3>C. Kesesuaian Mutu Energi Sumber terhadap Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Kesesuaian Mutu Energi Sumber terhadap Beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip pencocokan eksergi (exergy matching) agar sumber panas suhu tinggi tidak dibuang untuk pemanasan suhu rendah.</p>
  <h4>Poin bahasan</h4><p>Mengapa membakar gas alam 1.800 K hanya untuk air mandi 45 °C sangat tidak efisien secara hukum kedua dibandingkan memakai pompa kalor atau panas buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor Carnot = 1 − T_0 / T_beban; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung faktor Carnot beban panas yang dibutuhkan, 2) bandingkan dengan faktor Carnot sumber energi, 3) pilih sumber yang paling sepadan suhunya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air hangat 50 °C (323,15 K) di lingkungan 25 °C (298,15 K) hanya memiliki faktor Carnot 0,077 (7,7%), jauh di bawah gas alam. Latihan: jelaskan mengapa kogenerasi (Bab 8B) memperbaiki pencocokan eksergi fasilitas.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang jaringan pemanas distrik antar-gedung perkotaan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat dasar keputusan pemilihan teknologi energi (Bab 1B).</p>
  <h4>Kesalahan umum</h4><p>Memilih pemanas listrik resistif untuk beban air hangat skala besar padahal suhu tanah mendukung pompa kalor.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Sensitivitas Harga Bahan Bakar dan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Analisis Sensitivitas Harga Bahan Bakar dan Listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh perubahan tarif energi terhadap kelayakan ekonomi retrofit efisiensi.</p>
  <h4>Poin bahasan</h4><p>Konversi penghematan termal (MW atau kW) dan jam operasi tahunan menjadi penghematan biaya operasional langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat/tahun = ΔẆ × jam_operasi × tarif_energi; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung penghematan kW atau bahan bakar per jam, 2) kalikan jam operasi tahunan aktual, 3) uji skenario kenaikan tarif energi 10%–20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbaikan efisiensi pompa kalor geothermal atau pembersihan kondensor chiller yang menghemat rata-rata 5 kW selama 4.000 jam/tahun menghasilkan penghematan 20.000 kWh/tahun. Latihan: sebutkan mengapa jam operasi beban penuh sangat menentukan waktu balik modal retrofit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas nilai waktu uang (NPV/IRR) mendalam atau skema insentif pajak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter teknis (Bab 10E) ke pertimbangan operasional.</p>
  <h4>Kesalahan umum</h4><p>Memakai asumsi operasi 8.760 jam/tahun penuh pada peralatan yang hanya menyala siang hari.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi Emisi Karbon Terkait Konsumsi Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Evaluasi Emisi Karbon Terkait Konsumsi Bahan Bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan penurunan heat rate pembangkit atau kenaikan COP menjadi penurunan emisi CO2.</p>
  <h4>Poin bahasan</h4><p>Faktor emisi listrik jaringan dibandingkan bahan bakar langsung untuk menghitung penghematan karbon tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Emisi = Energi_input × EF (kg CO2/kWh); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung penghematan energi primer dari perbaikan siklus, 2) kalikan dengan faktor emisi bahan bakar atau jaringan, 3) dokumentasikan hasil reduksi ton CO2/tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penghematan heat rate PLTU sebesar 298 kJ/kWh (turun dari 7.498 ke 7.200 kJ/kWh, Bab 3D) langsung memangkas konsumsi bahan bakar spesifik sebesar 4,0% beserta emisinya. Latihan: jelaskan mengapa pompa kalor listrik di jaringan berbasis PLTU masih perlu dihitung faktor emisinya secara hati-hati.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akuntansi karbon ISO 14064 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menutup sintesis perbandingan lintas teknologi (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim pompa kalor listrik selalu bebas emisi tanpa memperhitungkan sumber pembangkit listrik jaringan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Integrasi Panas Buang Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menggabungkan prinsip penukar panas, boiler, dan chiller dalam satu fasilitas industri.</p>

  <details>
  <summary><h3>A. Pemetaan Aliran Panas Panas-Dingin Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pemetaan Aliran Panas Panas-Dingin Pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar suhu masuk, suhu target, dan kapasitas laju kalor seluruh aliran proses.</p>
  <h4>Poin bahasan</h4><p>Inventarisasi aliran panas (perlu didinginkan) dan aliran dingin (perlu dipanaskan) sebelum memilih penukar panas pemulih.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇ = ṁ · c_p · |T_in − T_out|; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat suhu sumber dan target tiap aliran proses, 2) hitung laju beban kalor kW masing-masing, 3) urutkan dari suhu tertinggi ke terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gas buang pengering 160 °C dan air proses panas 85 °C dapat dipasangkan untuk memanaskan air umpan masuk boiler dari 28 °C. Latihan: sebutkan dua kendala praktis bila sumber panas dan pengguna panas terpisah jauh secara jarak.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan algoritma tabel masalah Pinch Analysis penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan neraca energi penukar panas (Bab 6) ke skala pabrik.</p>
  <h4>Kesalahan umum</h4><p>Membuang panas proses lewat menara pendingin sambil terus membakar bahan bakar untuk memanaskan air dingin di gedung sebelahnya.</p>
  </details>

  <details>
  <summary><h3>B. Economizer Gas Buang Boiler</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Economizer Gas Buang Boiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan kalor sisa gas buang cerobong untuk memanaskan awal air umpan boiler.</p>
  <h4>Poin bahasan</h4><p>Kenaikan efisiensi termal boiler sekitar 1% untuk setiap penurunan suhu gas buang 20–25 °C dengan tetap menjaga batas kondensasi asam.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_eco = ṁ_air · c_p · (T_air,out − T_air,in); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur suhu gas buang keluar boiler, 2) periksa suhu minimum titik embun asam bahan bakar, 3) hitung potensi kenaikan suhu air umpan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memanaskan air umpan boiler dari 60 °C ke 90 °C menggunakan gas buang mengurangi beban bahan bakar boiler secara langsung tanpa mengubah tekanan uap. Latihan: sebutkan tanda kerusakan korosi jika suhu logam economizer turun di bawah titik embun uap air.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas material pipa bersirip tahan asam sulfat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan pemulihan panas HRSG (Bab 7B).</p>
  <h4>Kesalahan umum</h4><p>Memasang economizer terlalu besar hingga gas buang mengembun dan merusak dinding cerobong.</p>
  </details>

  <details>
  <summary><h3>C. Desuperheater sebagai Pemanas Air Domestik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Desuperheater sebagai Pemanas Air Domestik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil kalor panas lanjut keluaran kompresor refrigerasi untuk menyediakan air hangat gratis.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan suhu buang kompresor (70–90 °C) pada sistem AC atau cold storage sebelum fluida masuk kondensor utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_ds = ṁ_r · (h_2a − h_2&#x27;); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur suhu gas panas keluar kompresor, 2) hitung entalpi panas lanjut yang dapat dilepas hingga mendekati suhu jenuh, 3) hubungkan ke tangki air panas terisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di hotel atau rumah sakit tropis, desuperheater pada chiller sekaligus memanaskan air mandi dan meringankan beban kipas menara pendingin. Latihan: jelaskan mengapa desuperheater tidak boleh menurunkan tekanan uap refrigeran terlalu drastis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema plumbing katup pencampur anti-scald air panas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem refrigerasi komersial (Bab 9) dengan pemulihan panas.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan potensi air panas gratis dari sistem chiller yang menyala 24 jam sehari.</p>
  </details>

  <details>
  <summary><h3>D. Penyimpanan Energi Termal untuk Perataan Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Penyimpanan Energi Termal untuk Perataan Beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tangki air dingin (TES) atau tangki air panas terisolasi untuk memisahkan waktu produksi dan pemakaian.</p>
  <h4>Poin bahasan</h4><p>Strategi memindahkan operasi chiller ke jam tarif listrik murah malam hari atau meratakan lonjakan beban puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_simpan = m · c_p · ΔT_tangki; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan total energi termal beban puncak (kWh_th), 2) hitung volume tangki dari ΔT operasi aman, 3) periksa stratifikasi suhu dan kualitas isolasi tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki air dingin bervolume 50 m^3 dengan ΔT = 6 °C mampu menyimpan energi pendinginan sekitar 50.000 × 4,186 × 6 / 3.600 = 348,8 kWh_th. Latihan: sebutkan keuntungan pengurangan suhu kondensasi chiller saat beroperasi pada malam hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain difuser aliran stratifikasi dalam tangki TES.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perataan beban CHP (Bab 8E) dan chiller (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi termal harian dinding tangki penyimpanan akibat isolasi basah atau rusak.</p>
  </details>

  <details>
  <summary><h3>E. Kendala Tata Letak, Kontrol, dan Pengoperasian Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Kendala Tata Letak, Kontrol, dan Pengoperasian Aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin modifikasi pemulihan panas tidak mengorbankan stabilitas proses utama maupun keselamatan operator.</p>
  <h4>Poin bahasan</h4><p>Penggunaan katup bypass otomatis saat sistem pemulih panas dirawat, perlindungan tekanan lebih (PRV), dan isolasi pipa panas.</p>
  <h4>Definisi &amp; notasi</h4><p>SOP keamanan LOTO dan uji kebocoran; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) rancang jalur bypass darurat untuk setiap penukar panas pemulih, 2) pastikan perlindungan tekanan lebih memenuhi kode, 3) latih operator menghadapi skenario gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: economizer gas buang wajib dilengkapi bypass air dan saluran pembuangan udara agar tidak terjadi kejutan uap (steam flashing) saat laju air umpan mendadak turun. Latihan: sebutkan alasan pemulihan panas tidak boleh menghambat arus produksi utama pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis bahaya proses HAZOP formal pabrik.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus integrasi pabrik sebelum beralih ke kesalahan umum (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua unit proses secara kaku tanpa katup isolasi dan jalur bypass pemeliharaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Tafsir Lazim dalam Termodinamika Terapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoreksi kekeliruan konseptual dan kesalahan satuan yang paling sering muncul saat menyelesaikan studi kasus industri.</p>

  <details>
  <summary><h3>A. Salah Tafsir Efisiensi Termal vs Efisiensi Hukum Kedua</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Salah Tafsir Efisiensi Termal vs Efisiensi Hukum Kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kerancuan antara batas kelestarian energi dan batas mutu Carnot.</p>
  <h4>Poin bahasan</h4><p>Alasan efisiensi mesin kalor 48% bisa sangat baik secara rekayasa, sementara efisiensi boiler 90% justru dapat memiliki destruksi eksergi besar.</p>
  <h4>Definisi &amp; notasi</h4><p>η_I vs η_II; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah alat tersebut memproses kerja atau memindahkan kalor, 2) sertakan batas Carnot sebagai pembanding mutlak, 3) laporkan keduanya berdampingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kasus boiler PLTU (Bab 6E) menunjukkan rugi energi cerobong kecil tetapi destruksi eksergi 66,31 MW akibat perbedaan suhu 1.800 K ke 600 K. Latihan: berikan satu contoh perangkat yang memiliki η_I ≈ 100% namun η_II sangat rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filsafat hukum kedua dalam kosmologi.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang kerangka kerja Bab 1B agar tidak salah tafsir.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim pembangkit PLTU membuang 52% energi secara &#x27;ceroboh&#x27; tanpa memahami batas Carnot.</p>
  </details>

  <details>
  <summary><h3>B. Mencampur Tekanan Gauge/Absolut dan Suhu Celsius/Kelvin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Mencampur Tekanan Gauge/Absolut dan Suhu Celsius/Kelvin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sumber galat perhitungan paling fatal pada gas ideal dan rumus efisiensi Carnot.</p>
  <h4>Poin bahasan</h4><p>Aturan wajib penggunaan tekanan absolut (P_abs = P_gauge + P_atm) dan suhu mutlak Kelvin pada seluruh rasio dan fungsi logaritma.</p>
  <h4>Definisi &amp; notasi</h4><p>T(K) = T(°C) + 273,15; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) beri label eksplisit &#x27;abs&#x27; atau &#x27;g&#x27; pada setiap data tekanan, 2) konversi suhu ke Kelvin sebelum masuk rumus rasio/entropi, 3) lakukan uji kewajaran besaran hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung COP Carnot pompa kalor geothermal memakai suhu Celsius (40 / (40 − 10) = 1,33) memberi jawaban keliru dibanding nilai benar Kelvin (313,15 / 30 = 10,44). Latihan: hitung galat yang terjadi bila tekanan vakum kondensor dimasukkan sebagai angka negatif ke tabel uap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi satuan imperial BTU/lb atau psia secara panjang lebar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin verifikasi data ukur (Bab 1D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan ΔT dalam °C dan K berarti suhu tunggal di dalam rumus juga boleh memakai °C.</p>
  </details>

  <details>
  <summary><h3>C. Mengabaikan Perubahan Kualitas Uap dan Fasa Campuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Mengabaikan Perubahan Kualitas Uap dan Fasa Campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan menganggap fluida dua fasa sebagai cairan atau uap tunggal.</p>
  <h4>Poin bahasan</h4><p>Penggunaan h = h_f + x · h_fg pada daerah jenuh serta kewajiban memeriksa suhu vs T_sat sebelum memilih tabel sifat fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>0 ≤ x ≤ 1 (daerah jenuh); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek posisi titik pada diagram P–v atau T–s terlebih dahulu, 2) pastikan apakah fluida berada di daerah cair terkompresi, campuran, atau panas lanjut, 3) pilih tabel yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada keluaran turbin LP PLTU (titik 6) atau pipa kapiler kulkas (titik 4), fluida selalu berada pada daerah dua fasa sehingga suhu saja tidak cukup menentukan entalpi. Latihan: sebutkan dua sifat bebas yang dibutuhkan untuk menentukan titik keadaan uap basah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fenomena kesetimbangan termodinamika metastabil (supersaturated steam).</p>
  <h4>Keterkaitan</h4><p>Memastikan ketepatan pembacaan diagram Bab 1C dan 3C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai T_sat saja ke rumus fluida panas lanjut untuk uap basah.</p>
  </details>

  <details>
  <summary><h3>D. Menyamakan Efisiensi Katalog Titik Tunggal dengan Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Menyamakan Efisiensi Katalog Titik Tunggal dengan Tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari klaim penghematan berlebihan akibat mengabaikan beban parsial dan cuaca.</p>
  <h4>Poin bahasan</h4><p>Beda antara COP katalog/ISO dan SPF/IPLV musiman serta dampak start-up/shutdown.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja tahunan = ΣEnergi berguna / ΣEnergi input; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tanyakan rentang jam beban parsial fasilitas, 2) gunakan profil IPLV atau data pencatatan logger, 3) hitung penghematan dari distribusi beban riil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor bensin dan chiller sentrifugal bekerja pada efisiensi sangat berbeda saat beban 30% dibanding beban 100%. Latihan: jelaskan alasan unit inverter unggul pada profil beban gedung yang fluktuatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci metode simulasi beban energi tahunan ASHRAE 90.1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5D, 7E, dan 12B ke pelaporan manajemen.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan daya nominal penuh dengan efisiensi puncak sepanjang 24 jam penuh.</p>
  </details>

  <details>
  <summary><h3>E. Salah Menetapkan Batas Volume Atur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Salah Menetapkan Batas Volume Atur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah keluar atau masuknya suku daya/kalor secara keliru dalam neraca energi.</p>
  <h4>Poin bahasan</h4><p>Dampak memindahkan garis batas sistem (misalnya apakah motor listrik atau kipas cooling tower termasuk dalam perhitungan).</p>
  <h4>Definisi &amp; notasi</h4><p>ΣĖ_in − ΣĖ_out = dE_CV/dt; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gambar garis putus-putus batas sistem pada skema pipa, 2) daftarkan seluruh aliran massa, kalor, dan kerja yang memotong garis tersebut, 3) hitung tanpa mencampurkan peralatan di luar garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat melaporkan efisiensi chiller, memasukkan daya pompa kondensor dan kipas menara pendingin memberi angka efisiensi sistem (system kW/TR) yang jauh lebih jujur dibanding hanya menghitung kompresor chiller. Latihan: gambar batas sistem untuk penukar panas tunggal versus sistem kogenerasi CHP.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman jaringan aliran fluida otomatis.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman disiplin analisis sebelum masuk ke panduan kerja lapangan (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi dua pabrik berbeda padahal salah satunya tidak memasukkan daya peralatan bantu ke dalam batas sistem.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Panduan Kerja Lapangan: Pengukuran dan Instrumentasi Kasus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu pembaca menghubungkan teori termodinamika dengan pengukuran sensor aktual di ruang mesin dan pembangkit.</p>

  <details>
  <summary><h3>A. Pemilihan Titik Ukur Suhu dan Tekanan Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pemilihan Titik Ukur Suhu dan Tekanan Kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi pemasangan sensor minimum agar neraca energi siklus dapat dihitung utuh.</p>
  <h4>Poin bahasan</h4><p>Penempatan thermowell dan pressure tap pada saluran masuk/keluar pompa, turbin, kondensor, evaporator, dan kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Δh = f(P, T); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan seluruh titik keadaan yang dibutuhkan pada diagram siklus, 2) identifikasi sensor yang sudah tersedia di panel kontrol, 3) pasang sensor sementara portabel untuk titik yang hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji cepat chiller gedung, minimal empat suhu air (chilled/condenser in–out) dan laju aliran air diperlukan untuk menghitung kapasitas pendinginan aktual Q̇ = ṁ·c_p·ΔT. Latihan: jelaskan mengapa sensor suhu pipa harus diberi isolasi di bagian luar saat diukur dengan termometer kontak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kekuatan mekanis thermowell terhadap getaran vorteks.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan data masukan yang sah bagi prosedur verifikasi Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu permukaan luar pipa tanpa isolasi lalu memasukkannya sebagai suhu fluida dalam pipa.</p>
  </details>

  <details>
  <summary><h3>B. Pengukuran Laju Aliran Massa dan Volume</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pengukuran Laju Aliran Massa dan Volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelebihan dan batas flowmeter orifice, elektromagnetik, dan ultrasonik clamp-on dalam audit energi.</p>
  <h4>Poin bahasan</h4><p>Konversi laju volume (m^3/h atau GPM) menjadi laju massa (kg/s) memakai massa jenis aktual fluida pada suhu operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>ṁ = ρ(P, T) · V̇; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek syarat panjang pipa lurus sebelum dan sesudah sensor, 2) baca laju aliran volume dan konversi ke kg/s dengan rapat massa sesuai suhu aktual, 3) bandingkan konsistensi dengan kurva pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: flowmeter ultrasonik portabel sangat praktis untuk audit air dingin atau air umpan tanpa perlu memotong pipa maupun menghentikan operasi pabrik. Latihan: hitung selisih rapat massa air pada 20 °C versus 90 °C dan pengaruhnya pada perhitungan ṁ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan persamaan Bernoulli untuk kalibrasi pelat orifice ISO 5167.</p>
  <h4>Keterkaitan</h4><p>Melengkapi instrumen suhu dan tekanan (16A).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan laju aliran liter/menit air panas 90 °C dengan rapat massa 1.000 kg/m^3 tanpa koreksi suhu.</p>
  </details>

  <details>
  <summary><h3>C. Pengukuran Daya Listrik dan Kerja Poros</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pengukuran Daya Listrik dan Kerja Poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperoleh nilai Ẇ_in dan Ẇ_out yang tepat menggunakan power analyzer atau torsi meter.</p>
  <h4>Poin bahasan</h4><p>Pemisahan daya listrik aktif (kW) dari daya semu (kVA), faktor daya (cos φ), serta efisiensi motor penggerak.</p>
  <h4>Definisi &amp; notasi</h4><p>P_el = √3 · V_LL · I · cos φ; Ẇ_poros = η_motor · P_el; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur daya aktif dalam kW (bukan sekadar arus Ampere), 2) catat faktor daya motor, 3) kalikan efisiensi motor pada beban aktual untuk memperoleh daya poros mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai tang ampere saja tanpa faktor daya dapat menghasilkan kesalahan estimasi daya kompresor hingga 15%–25% terutama saat motor beroperasi di bawah beban penuh. Latihan: jelaskan perbedaan daya listrik kW masukan kompresor versus daya fluida ṁ·Δh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instalasi trafo arus (CT) pada panel tegangan menengah.</p>
  <h4>Keterkaitan</h4><p>Menutup kebutuhan pengukuran parameter utama (suhu, tekanan, aliran, daya).</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya motor selalu sama dengan angka kilowatt yang tercetak pada papan nama (nameplate).</p>
  </details>

  <details>
  <summary><h3>D. Logging Data Otomatis dan Pemilihan Kondisi Stabil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Logging Data Otomatis dan Pemilihan Kondisi Stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring rekaman data logger per menit agar perhitungan tunak tidak tercemar lonjakan transien.</p>
  <h4>Poin bahasan</h4><p>Identifikasi jendela waktu stabil (steady-state window) selama minimal 30–60 menit setelah beban mesin konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan baku suhu ≤ 0,5 °C selama periode uji; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) rekam seluruh sensor secara serentak (synchronized logging), 2) buang periode start-up atau perubahan beban mendadak, 3) rata-ratakan hanya pada jendela waktu yang datar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rata-rata data kompresor kulkas yang mencakup momen defrost otomatis akan menghasilkan COP semu yang tidak mencerminkan operasi pendinginan normal. Latihan: sebutkan manfaat pengambilan sampel serentak antar-sensor dibandingkan mencatat manual berkeliling ruang mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol komunikasi industri Modbus atau SCADA.</p>
  <h4>Keterkaitan</h4><p>Menguatkan validitas asumsi aliran tunak (Bab 1D dan 12B).</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai tekanan pagi hari dengan nilai suhu siang hari dalam satu baris perhitungan entalpi.</p>
  </details>

  <details>
  <summary><h3>E. Keselamatan Kerja Saat Pengambilan Data Ruang Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Keselamatan Kerja Saat Pengambilan Data Ruang Mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan disiplin K3 dasar ketika mengukur peralatan bersuhu tinggi, bertekanan, dan bertegangan listrik.</p>
  <h4>Poin bahasan</h4><p>Penggunaan APD tahan panas/bising, jarak aman terhadap poros berputar, dan kehati-hatian pada kebocoran uap atau refrigeran.</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki pengendalian risiko K3; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali bahaya permukaan panas, tekanan tinggi, dan listrik panel sebelum mendekat, 2) minta pendampingan operator berlisensi ruang mesin, 3) dilarang membuka koneksi bertekanan saat sistem beroperasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uap panas lanjut yang bocor dari sambungan flens bertekanan tinggi tidak selalu terlihat mata telanjang sehingga wajib dideteksi menggunakan kamera termal atau prosedur jarak aman. Latihan: sebutkan tiga alat pelindung diri wajib saat mengaudit ruang turbin atau boiler.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen izin kerja aman (PTW) dan standar K3 lokal perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup panduan pengukuran lapangan sebelum masuk ke sintesis dokumentasi (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Melepas isolasi pipa panas atau membuka panel listrik bertegangan tanpa izin dan pendampingan operator.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Format Pelaporan dan Template Evaluasi Studi Kasus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan tata letak standar untuk mendokumentasikan analisis termodinamika secara rapi, dapat diaudit ulang, dan siap dipresentasikan.</p>

  <details>
  <summary><h3>A. Struktur Ringkasan Eksekutif Teknis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Struktur Ringkasan Eksekutif Teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hasil perhitungan energi, eksergi, dan rekomendasi utama secara ringkas bagi pengambil keputusan.</p>
  <h4>Poin bahasan</h4><p>Satu halaman ringkasan: identitas fasilitas, baseline konsumsi energi, temuan kehilangan terbesar, serta daftar rekomendasi prioritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Format tabel KPI (η_I, η_II, HR/COP, kWh/tahun); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) mulai dari kesimpulan kuantitatif utama, 2) sajikan angka penghematan beserta asumsi utamanya, 3) tutup dengan langkah tindak lanjut terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: manajemen pembangkit lebih cepat menyetujui jadwal pembersihan kondensor ketika langsung melihat potensi pemulihan 2,0 MW daya hilang (Bab 3E) dalam satu tabel KPI. Latihan: sebutkan tiga kesalahan umum saat menulis ringkasan eksekutif untuk pembaca non-teknis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik desain grafis presentasi korporat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan laporan audit (Bab 10E) ke komunikasi pemangku kepentingan.</p>
  <h4>Kesalahan umum</h4><p>Memenuhi halaman pertama laporan dengan penurunan rumus panjang tanpa menyampaikan angka hasil utama.</p>
  </details>

  <details>
  <summary><h3>B. Penyusunan Tabel Titik Keadaan yang Dapat Diaudit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Penyusunan Tabel Titik Keadaan yang Dapat Diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mewajibkan pencatatan sumber sifat fluida, tekanan, suhu, entalpi, entropi, dan eksergi tiap titik secara seragam.</p>
  <h4>Poin bahasan</h4><p>Setiap baris tabel memuat nomor titik, fasa fluida, P (kPa abs), T (°C/K), h (kJ/kg), s (kJ/(kg·K)), kualitas x (bila dua fasa), dan ṁ (kg/s).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar verifikasi penelusuran tabel sifat; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) susun kolom konsisten di semua studi kasus, 2) bedakan angka terukur (sensor) dari angka dihitung (tabel sifat), 3) lampirkan tautan atau nama versi tabel fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabel enam titik PLTU (Bab 3A) memampukan insinyur lain memeriksa ulang hasil η_th = 48,01% dan BWR = 0,26% dalam hitungan menit tanpa menebak-nebak asumsi. Latihan: tambahkan kolom kualitas uap x dan eksergi spesifik ψ pada format tabel PLTU.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format penyimpanan basis data SQL sensor.</p>
  <h4>Keterkaitan</h4><p>Menjamin transparansi seluruh perhitungan studi kasus Bab 2–9.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka hasil akhir daya MW tanpa mencantumkan tabel titik keadaan yang mendasarinya.</p>
  </details>

  <details>
  <summary><h3>C. Visualisasi Diagram Siklus P–h, T–s, dan h–s</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Visualisasi Diagram Siklus P–h, T–s, dan h–s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan posisi titik terukur dan ideal secara grafis untuk mempermudah diagnosis visual.</p>
  <h4>Poin bahasan</h4><p>Aturan pelabelan sumbu, satuan, garis isotermal/isobarik referensi, serta perbandingan garis putus-putus (ideal) vs garis tegas (aktual).</p>
  <h4>Definisi &amp; notasi</h4><p>Plot titik keadaan aktual vs isentropik; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gambar kurva kubah jenuh sebagai acuan fasa, 2) plot seluruh titik keadaan terukur berurutan dengan panah arah aliran, 3) beri sorotan pada segmen penyimpangan terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: plotting siklus R-134a aktual kulkas (Bab 4A) langsung memperlihatkan adanya penyimpangan kompresor non-isentropik dan posisi campuran dua fasa setelah pipa kapiler. Latihan: jelaskan arti jarak horizontal antara titik aktual dan isentropik pada diagram T–s turbin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas panduan penggunaan perangkat lunak plotting Python matplotlib secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pembacaan diagram pabrikan (Bab 1C) dengan pelaporan teknis.</p>
  <h4>Kesalahan umum</h4><p>Menggambar diagram T–s tanpa melabeli satuan dan nilai tekanan tiap garis proses.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Otomatis dengan Lembar Hitung / Skrip Python</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Verifikasi Otomatis dengan Lembar Hitung / Skrip Python.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi risiko kesalahan hitung manual dan pembulatan berantai menggunakan perhitungan terprogram.</p>
  <h4>Poin bahasan</h4><p>Pemisahan blok parameter masukan (input), perhitungan utama (core equations), dan pemeriksaan penutupan neraca (assertion checks).</p>
  <h4>Definisi &amp; notasi</h4><p>Assertion: |Q̇_in + Ẇ_in − Q̇_out − Ẇ_out| kurang dari toleransi; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) simpan seluruh data masukan dalam satu blok variabel bernama jelas, 2) tulis pengecekan otomatis neraca energi dan efisiensi (0–100%), 3) jalankan ulang saat data uji diperbarui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh angka kasus motor bensin, PLTU, kulkas, geothermal, dan eksergi boiler dalam buku ini dapat diverifikasi ulang secara otomatis memakai skrip pendek kurang dari 50 baris. Latihan: sebutkan dua keuntungan memisahkan blok input dari blok rumus utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan sintaks pemrograman Python dari nol.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi angka di seluruh buku dan proyek nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus secara manual dengan kalkulator saku berulang kali saat data sensor berubah.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Tinjauan Sejawat (Peer Review)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Daftar Periksa Tinjauan Sejawat (Peer Review).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan saringan akhir sebelum laporan evaluasi termodinamika diserahkan kepada klien atau manajemen.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kelengkapan satuan, konsistensi dead state T_0, penutupan neraca massa/energi, kewajaran efisiensi hukum kedua, dan kejelasan rekomendasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 10 butir verifikasi mandiri; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) minta rekan insinyur memeriksa ulang asumsi utama tanpa melihat kesimpulan terlebih dahulu, 2) uji apakah seluruh angka penting dapat direproduksi dari tabel titik keadaan, 3) arsipkan versi final.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan sejawat sering langsung menemukan kesalahan konversi °C ke K atau lupa memasukkan daya pompa sirkulasi ke dalam total sistem sebelum laporan tercetak. Latihan: susun tiga pertanyaan uji kritis paling penting saat meninjau audit energi chiller.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit eksternal terakreditasi ISO 50001.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pelaporan teknis sebelum masuk ke studi kasus lintas-bidang (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengirim laporan audit energi tanpa pemeriksaan silang oleh rekan atau peninjau teknis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Lintas-Disiplin dan Sistem Energi Masa Depan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana prinsip analisis kasus yang sama diterapkan pada sistem energi baru seperti pompa kalor industri dan siklus organik Rankine (ORC).</p>

  <details>
  <summary><h3>A. Siklus Rankine Organik (ORC) untuk Kalor Suhu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Siklus Rankine Organik (ORC) untuk Kalor Suhu Rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metodologi PLTU pada pemanfaatan kalor buang industri atau panas bumi entalpi rendah (90–150 °C).</p>
  <h4>Poin bahasan</h4><p>Alasan fluida kerja organik ber-titik didih rendah dipilih menggantikan air serta batas efisiensi Carnot suhu rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>η_th,ORC = (w_t − w_p) / q_in; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat suhu sumber kalor rendah yang tersedia, 2) hitung batas Carnot agar ekspektasi efisiensi tetap realistis, 3) evaluasi kapasitas daya kW listrik neto.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sumber panas buang industri 120 °C (393,15 K) di lingkungan 30 °C (303,15 K) hanya memiliki batas Carnot 22,9%, sehingga efisiensi ORC aktual sekitar 10%–14% sudah merupakan pencapaian rekayasa yang baik. Latihan: jelaskan mengapa air biasa tidak cocok untuk sumber kalor 110 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat kimia keselamatan mudah terbakar fluida hidrokarbon ORC.</p>
  <h4>Keterkaitan</h4><p>Memperluas studi kasus PLTU (Bab 3) ke pemanfaatan kalor buang suhu rendah.</p>
  <h4>Kesalahan umum</h4><p>Menargetkan efisiensi listrik 40% dari pembangkit ORC yang hanya mendapat kalor 120 °C.</p>
  </details>

  <details>
  <summary><h3>B. Pompa Kalor Industri Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pompa Kalor Industri Suhu Tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai peluang menggantikan boiler gas/listrik bersuhu proses 80–120 °C menggunakan pompa kalor listrik.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan suhu angkat ΔT_lift tinggi, pemilihan refrigeran alami (NH3, CO2, air), dan pemulihan panas buang proses 40–60 °C.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_HP = T_H / (T_H − T_L) × η_II; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi sumber kalor buang hangat pabrik, 2) hitung ΔT_lift menuju suhu proses yang diinginkan, 3) bandingkan biaya energi listrik COP aktual versus bahan bakar boiler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan suhu air buangan 50 °C menjadi uap/air panas 100 °C memiliki ΔT_lift = 50 K dengan COP Carnot = 7,46; jika η_II = 45%, COP aktual mencapai 3,36 (lebih hemat dibanding pemanas listrik langsung). Latihan: sebutkan dua industri makanan/minuman yang cocok memakai pompa kalor industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kompresor piston tekanan tinggi untuk uap air.</p>
  <h4>Keterkaitan</h4><p>Memperluas studi kasus pompa kalor geothermal (Bab 5) ke aplikasi manufaktur.</p>
  <h4>Kesalahan umum</h4><p>Memakai pompa kalor industri tanpa mengidentifikasi sumber kalor buang hangat sebagai sisi evaporatornya.</p>
  </details>

  <details>
  <summary><h3>C. Pemanfaatan Panas Buang PLTU untuk Desalinasi Air</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pemanfaatan Panas Buang PLTU untuk Desalinasi Air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan kogenerasi air bersih dan listrik (power–water cogeneration) di wilayah pesisir.</p>
  <h4>Poin bahasan</h4><p>Integrasi uap ekstraksi tekanan rendah dari turbin PLTU ke unit distilasi multi-efek (MED) untuk memproduksi air tawar.</p>
  <h4>Definisi &amp; notasi</h4><p>GOR (Gain Output Ratio) = m_distilat / m_uap_penggerak; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan kebutuhan air bersih lokal di dekat PLTU pesisir, 2) hitung pengorbanan daya turbin akibat ekstraksi uap rendah, 3) bandingkan terhadap kebutuhan listrik proses osmosis balik (RO).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan uap ekstraksi bertekanan rendah yang sudah menghasilkan sebagian besar kerja di turbin HP/IP meningkatkan pemanfaatan eksergi total sistem pesisir. Latihan: sebutkan perbedaan bentuk energi penggerak utama antara desalinasi MED dan RO.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci kimia anti-kerak membran osmosis balik maupun evaporator MED.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip kogenerasi (Bab 8B) ke pemanfaatan sumber daya air.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrak uap hidup tekanan tinggi boiler langsung untuk desalinasi tanpa melewati turbin terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Pendinginan Distrik dan Keseimbangan Termal Perkotaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pendinginan Distrik dan Keseimbangan Termal Perkotaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis keuntungan skala ekonomi menggabungkan beban AC beberapa gedung dalam satu pabrik chiller terpusat.</p>
  <h4>Poin bahasan</h4><p>Perataan puncak beban (diversity factor), efisiensi chiller sentrifugal berkapasitas besar, dan penurunan beban panas lingkungan lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>COP_distrik = Q̇_total_gedung / ΣẆ_total; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jumlahkan profil beban pendinginan seluruh gedung per jam untuk melihat faktor keragaman, 2) ukur rugi perpindahan kalor dan daya pompa jaringan pipa distribusi, 3) bandingkan terhadap AC terpisah tiap gedung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perkantoran memuncak pada siang hari sedangkan hotel memuncak malam hari, sehingga chiller terpusat bekerja lebih stabil pada zona efisiensi puncaknya. Latihan: sebutkan satu tantangan utama pembiayaan jaringan pipa terisolasi bawah tanah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan pulau panas perkotaan (urban heat island) mikro-iklim.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi chiller komersial (Bab 9) ke skala kawasan perkotaan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan daya pompa distribusi air dingin jarak jauh saat menghitung efisiensi sistem pendingin distrik.</p>
  </details>

  <details>
  <summary><h3>E. Elektrifikasi Termal dan Integrasi Energi Terbarukan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Elektrifikasi Termal dan Integrasi Energi Terbarukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai bagaimana fluktuasi tenaga surya dan angin mengubah peran penyimpanan termal dan sistem pembangkit konvensional.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan kelebihan listrik terbarukan siang hari ke tangki penyimpan panas/dingin (Power-to-Heat) untuk menggantikan bahan bakar fosil.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi konversi bersih sistem terintegrasi; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi jam surplus listrik terbarukan, 2) hubungkan ke pompa kalor atau pemanas dengan tangki TES, 3) evaluasi penurunan emisi dan fleksibilitas jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyimpan panas siang hari dari listrik surya berlebih melalui pompa kalor (COP lebih dari 3) jauh lebih efisien dibanding membuang energi surya (curtailment). Latihan: sebutkan perbedaan antara menyimpan energi sebagai listrik di baterai versus sebagai air dingin di tangki TES.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas elektronika daya inverter maupun manajemen jaringan pintar (smart grid).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh studi kasus termodinamika menuju arah transisi energi.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi tinggi hanya berarti mengejar beban konstan tanpa mempertimbangkan fleksibilitas energi terbarukan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Analisis Risiko Teknis, Keandalan, dan Batas Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau batasan operasional nyata agar upaya mengejar efisiensi termodinamika tidak memicu kerusakan dini atau bahaya keselamatan.</p>

  <details>
  <summary><h3>A. Batas Suhu Metalurgi vs Dorongan Efisiensi Carnot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Batas Suhu Metalurgi vs Dorongan Efisiensi Carnot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konflik klasik antara menaikkan suhu masuk turbin/boiler demi efisiensi dan menjaga umur pakai komponen logam.</p>
  <h4>Poin bahasan</h4><p>Fenomena mulur (creep) baja boiler/sudu turbin serta percepatan oksidasi korosi suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Umur creep sensitif terhadap kenaikan kecil suhu logam; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ketahui batas suhu operasi maksimum kontinu material, 2) pantau suhu logam pipa menggunakan sensor skin thermocouple, 3) cegah lonjakan suhu di atas ambang desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan suhu logam pipa superheater sedikit melampaui batas desain secara terus-menerus dapat memangkas umur pakai pipa dari puluhan tahun menjadi jauh lebih singkat. Latihan: sebutkan cara menjaga efisiensi tinggi tanpa melebihi batas suhu metalurgi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan mekanika retak (fracture mechanics) umur komponen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan superheat PLTU (Bab 3C) dengan kendala keandalan.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu uap atau gas bakar melebihi spesifikasi pabrikan hanya untuk mengejar angka heat rate rendah.</p>
  </details>

  <details>
  <summary><h3>B. Risiko Erosi dan Kavitasi pada Fase Transisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Risiko Erosi dan Kavitasi pada Fase Transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bahaya droplet air pada sudu akhir turbin uap dan gelembung uap runtuh pada pompa air umpan.</p>
  <h4>Poin bahasan</h4><p>Hubungan kualitas uap rendah (x kurang dari 0,88) dengan erosi sudu, serta hubungan NPSH dengan kavitasi pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>NPSH_tersedia lebih besar dari NPSH_diperlukan; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pantau kualitas uap keluar turbin LP pada beban parsial, 2) cek tekanan isap pompa air panas terhadap tekanan uap jenuh air, 3) pastikan margin NPSH mencukupi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa air umpan PLTU bersuhu tinggi, penurunan tekanan kecil di sisi hisap bisa memicu pendidihan lokal (kavitasi) yang mengikis impeler dengan cepat. Latihan: jelaskan mengapa kavitasi lebih sering terjadi saat air yang dipompa semakin panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang profil hidrodinamika impeler pompa sentrifugal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori uap jenuh (Bab 3C) dengan keandalan pompa dan turbin.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan tekanan tangki deaerator tanpa memeriksa margin NPSH pompa umpan boiler.</p>
  </details>

  <details>
  <summary><h3>C. Trade-Off Efisiensi vs Kemudahan Pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Trade-Off Efisiensi vs Kemudahan Pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai mengapa desain sederhana yang andal terkadang lebih baik daripada sistem multi-tahap rumit.</p>
  <h4>Poin bahasan</h4><p>Dampak waktu henti tak terduga (unplanned downtime) terhadap total penghematan tahunan sebuah pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketersediaan (Availability) = MTBF / (MTBF + MTTR); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan potensi penghematan MW terhadap kompleksitas perawatan komponen tambahan, 2) hitung kerugian produksi akibat satu hari shutdown, 3) pilih tingkat integrasi yang seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan banyak pemulih panas kompleks yang sulit dibersihkan dari kerak bisa membuat waktu henti tahunan meningkat sehingga keuntungan efisiensi teoretis tergerus. Latihan: sebutkan alasan aksesibilitas pembersihan tabung sangat penting saat memilih tipe penukar panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori pemeliharaan berbasis keandalan (RCM) penuh.</p>
  <h4>Keterkaitan</h4><p>Memberi pertimbangan praktis pada rekomendasi retrofit Bab 10E dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketersediaan suku cadang dan jadwal pembersihan saat menyetujui retrofit efisiensi tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Batas Emisi dan Regulasi Lingkungan Hidup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Batas Emisi dan Regulasi Lingkungan Hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan optimasi termodinamika di dalam batasan baku mutu emisi gas buang dan suhu air buangan.</p>
  <h4>Poin bahasan</h4><p>Konflik penurunan NOx versus efisiensi pembakaran suhu tinggi serta batas suhu maksimum pembuangan air pendingin ke laut/sungai.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang baku mutu emisi lingkungan resmi; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi regulasi baku mutu emisi lokal yang berlaku, 2) pantau NOx, SOx, CO, dan partikulat bersamaan dengan efisiensi boiler, 3) sesuaikan setelan udara berlebih di jendela optimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: terlalu menekan udara berlebih demi efisiensi boiler dapat memicu kenaikan CO dan jelaga pembakaran tidak sempurna yang melanggar baku mutu udara. Latihan: jelaskan dampak pembuangan air kondensor terlalu panas terhadap ekosistem perairan sekitar.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci nomor pasal regulasi lingkungan spesifik tiap daerah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan evaluasi efisiensi dan emisi (Bab 13E).</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan efisiensi pembakaran boiler tanpa memantau lonjakan emisi CO atau NOx.</p>
  </details>

  <details>
  <summary><h3>E. Pengelolaan Margin Desain dan Ketahanan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Pengelolaan Margin Desain dan Ketahanan Sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan seberapa besar cadangan kapasitas yang sehat tanpa menjatuhkan sistem ke zona efisiensi buruk.</p>
  <h4>Poin bahasan</h4><p>Pemilihan kombinasi multi-unit (misalnya 3×50% atau 2×60%) untuk menyeimbangkan keandalan cadangan dan efisiensi beban parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kapasitas = Energi aktual / (Kapasitas terpasang × jam); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) evaluasi profil beban minimum, rata-rata, dan puncak, 2) hindari satu unit tunggal berkapasitas berlebih besar, 3) rancang sistem modular agar selalu ada unit yang beroperasi dekat titik optimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gedung yang memakai dua chiller 500 TR jauh lebih tahan gangguan dan lebih hemat listrik di beban malam hari dibanding satu chiller tunggal 1.000 TR. Latihan: sebutkan dampak margin desain berlebih pada konsumsi listrik pompa dan kipas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan keandalan jaringan listrik N−1.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan keandalan sebelum masuk ke sintesis akhir buku (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan faktor keamanan berulang-ulang di setiap tahap perhitungan hingga kapasitas akhir membengkak dua kali lipat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis Akhir dan Pertanyaan Terbuka Termodinamika Terapan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur pikir terpadu dari seluruh studi kasus buku serta mengkaji arah menuju kajian rekayasa lanjutan.</p>

  <details>
  <summary><h3>A. Peta Alur Keputusan Evaluasi Sistem Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Peta Alur Keputusan Evaluasi Sistem Termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan panduan visual langkah-demi-langkah dari data mentah lapangan hingga keputusan perbaikan.</p>
  <h4>Poin bahasan</h4><p>Urutan kerja baku: penetapan batas sistem → validasi data ukur → analisis hukum pertama → analisis hukum kedua (eksergi) → identifikasi penyebab rugi → verifikasi ekonomi &amp; risiko.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur 6 tahap terpadu; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ikuti keenam tahap secara berurutan tanpa melompati verifikasi data, 2) pastikan satuan absolut diterapkan konsisten, 3) dokumentasikan seluruh asumsi pada laporan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menerapkan enam tahap ini memungkinkan insinyur berpindah lancar antara mengevaluasi motor bensin 100 kW, kulkas 7,18 kW, hingga PLTU 95,50 MW dengan pola pikir ilmiah yang seragam. Latihan: jelaskan mengapa analisis eksergi selalu dilakukan setelah neraca energi tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pedoman perancangan mekanis detail pada buku perangkat.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali seluruh Bab 1–19 menjadi satu kerangka utuh.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung menghitung optimasi sebelum memverifikasi kebenaran data ukur di lapangan.</p>
  </details>

  <details>
  <summary><h3>B. Rangkuman Angka Kunci Seluruh Studi Kasus Buku</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Rangkuman Angka Kunci Seluruh Studi Kasus Buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan lembar contekan cepat parameter terverifikasi dari lima kasus inti buku ini.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi motor bensin (η_Otto = 58,5%, w_act = 767,2 kJ/kg), PLTU (95,50 MW, η_th = 48,01%, HR = 7.498 kJ/kWh, η_II = 73,5%), kulkas R-134a (COP = 3,17, Q̇_L = 7,18 kW), pompa kalor geothermal (COP = 4,2, η_II = 40,2%), dan eksergi boiler (İ = 66,31 MW).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh angka diverifikasi skrip numerik Python; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan angka-angka ini sebagai tolok ukur kewajaran (sanity check) proyek baru, 2) perhatikan perbedaan asumsi kondisi batas tiap kasus, 3) cocokkan nilai ekstrem terhadap batas Carnot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila seorang mahasiswa menghitung efisiensi PLTU sebesar 75% pada suhu uap 600 °C, perbandingan cepat dengan batas Carnot 65,3% langsung mengungkap adanya kekeliruan hitung. Latihan: sebutkan besaran wajar COP untuk kulkas rumah tangga dan pompa kalor geothermal.</p>
  <h4>Batas Cakupan</h4><p>Tidak dimaksudkan sebagai angka desain universal tanpa penyesuaian data lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan verifikasi cepat bagi pembaca dari Bab 2–6.</p>
  <h4>Kesalahan umum</h4><p>Menghafal angka efisiensi akhir tanpa mengingat kondisi batas suhu dan tekanan yang menyertainya.</p>
  </details>

  <details>
  <summary><h3>C. Jembatan Menuju Desain Perangkat dan Siklus Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Jembatan Menuju Desain Perangkat dan Siklus Lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca pada literatur dan buku lanjutan sesuai kebutuhan proyek spesifik mereka.</p>
  <h4>Poin bahasan</h4><p>Transisi dari studi kasus termodinamika (Buku 72) ke desain sudu turbin/impeler pompa (rumpun Turbin, Pompa, dan Kompresor), simulasi siklus penuh (Buku 66–68), serta pembakaran rinci (Buku 69).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta bacaan lanjutan berbasis disiplin; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan apakah tantangan proyek berikutnya bersifat termodinamika sistem, mekanika fluida, perpindahan kalor, atau metalurgi, 2) pilih buku lanjutan yang sesuai, 3) pertahankan konsistensi satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah menemukan boiler menyumbang destruksi eksergi 66,31 MW (Bab 6E), insinyur yang ingin mendalami pengurangan ireversibilitas pembakaran dapat melanjutkan ke Buku 69. Latihan: petakan tiga topik di luar cakupan Buku 72 beserta bidang ilmu terkaitnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang materi teknis buku lanjutan tersebut di bab penutup ini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali batas cakupan yang ditetapkan pada Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Mencari rumus dimensi ketebalan dinding bejana tekan atau sudut sudu turbin di dalam buku studi kasus termodinamika.</p>
  </details>

  <details>
  <summary><h3>D. Tantangan Terbuka Rekayasa Energi Abad ke-21</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Tantangan Terbuka Rekayasa Energi Abad ke-21.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan persoalan riset aktif di bidang konversi energi yang menuntut penguasaan termodinamika kuat.</p>
  <h4>Poin bahasan</h4><p>Peningkatan efisiensi pembangkit hidrogen/amonia rendah karbon, pompa kalor suhu ultra-tinggi di atas 150 °C, penyimpanan energi termal berdurasi panjang, dan refrigeran generasi baru berpotensi pemanasan global (GWP) rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator efisiensi, biaya, dan dampak iklim; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) analisis setiap teknologi baru terlebih dahulu dengan batas Carnot dan neraca eksergi, 2) uji klaim efisiensi pemasaran terhadap hukum pertama dan kedua, 3) perhatikan ketersediaan material dan skala industri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: klaim mesin kalor atau sistem penyimpanan baru yang menjanjikan efisiensi melebihi batas Carnot pada suhu operasinya dapat langsung ditolak secara ilmiah melalui prinsip dasar buku ini. Latihan: sebutkan dua keunggulan dan satu tantangan termodinamika penggunaan CO2 superkritik sebagai fluida kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spekulasi teknologi energi tanpa dukungan hukum fisika terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Mengkaji arah inovasi masa depan di atas fondasi klasik termodinamika.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai klaim penghematan energi revolusioner di media tanpa memeriksa neraca massa, energi, dan batas Carnot.</p>
  </details>

  <details>
  <summary><h3>E. Latihan Proyek Mini Audit Energi Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Latihan Proyek Mini Audit Energi Mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup buku dengan penugasan terpadu untuk mengaudit satu sistem nyata di lingkungan rumah, kampus, atau industri.</p>
  <h4>Poin bahasan</h4><p>Pilihan objek proyek: AC split/chiller gedung, kulkas komersial, genset diesel, atau pemanas air rumah tangga lengkap dengan pengukuran lapangan dan laporan standar Bab 17.</p>
  <h4>Definisi &amp; notasi</h4><p>Rubrik verifikasi: batas sistem, tabel data, hitung η_I/COP &amp; η_II, 2 rekomendasi; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih satu peralatan yang aman diakses dan memiliki data nameplate jelas, 2) ukur parameter suhu/arus/beban pada kondisi stabil, 3) susun laporan evaluasi ringkas lengkap dengan analisis ketidakpastian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek mini mengukur suhu udara masuk–keluar AC split dan daya listriknya mampu melatih mahasiswa menghitung COP nyata serta menilai dampak membersihkan filter udara kotor. Latihan: susun satu halaman rencana pengukuran aman sebelum memulai proyek di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Dilarang membongkar panel bertegangan atau sambungan refrigeran bertekanan tanpa izin dan teknisi bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh pembelajaran Bab 1–19 menjadi pengalaman rekayasa nyata.</p>
  <h4>Kesalahan umum</h4><p>Melaksanakan pengukuran listrik atau pipa panas sendiri tanpa mematuhi prosedur keselamatan kerja dasar (Bab 16E).</p>
  </details>

  <details>
  <summary><h3>F. Etika Profesional dan Kejujuran Pelaporan Angka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada Etika Profesional dan Kejujuran Pelaporan Angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan tanggung jawab insinyur dalam melaporkan data ketidakpastian, batas asumsi, dan potensi penghematan secara jujur.</p>
  <h4>Poin bahasan</h4><p>Transparansi saat data lapangan tidak lengkap, penolakan terhadap manipulasi baseline energi, dan kejujuran dalam membedakan estimasi teoretis dari hasil uji terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode etik rekayasa dan verifikasi transparan; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan secara eksplisit setiap asumsi yang digunakan dalam perhitungan, 2) tampilkan rentang ketidakpastian hasil penghematan, 3) hindari klaim kepastian mutlak pada proyek yang belum diuji pasca-retrofit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencantumkan bahwa angka efisiensi PLTU 48,01% berlaku pada beban desain tunak tanpa memperhitungkan daya listrik bantu melindungi pembaca dari salah interpretasi. Latihan: sebutkan dua bentuk konflik kepentingan yang harus dihindari oleh auditor energi independen.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kode etik resmi persatuan insinyur profesional nasional.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 72 dengan standar integritas rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan atau memilih jendela data tertentu semata agar hasil proyek tampak lebih menguntungkan secara finansial.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Borgnakke, C., &amp; Sonntag, R. E. (2019). <em>Fundamentals of Thermodynamics</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-49496-6.</li>
<li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (9th ed.). New York: McGraw-Hill Education. ISBN 978-1-259-82267-4 (edisi SI: ISBN 978-981-315-787-3).</li>
<li>Moran, M. J., Shapiro, H. N., Boettner, D. D., &amp; Bailey, M. B. (2018). <em>Fundamentals of Engineering Thermodynamics</em> (9th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-39138-8.</li>
</ul>
