<h1>Prinsip Motor Induksi: Rotor Sangkar</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> Hukum Faraday; rotating magnetic field; slip s = (n_s - n)/n_s; squirrel cage rotor; reluctance motor. TIDAK membahas slip ring motor (belum dialokasikan — kandidat buku baru).</p>

<details>
<summary><h2>Bab 1: Fondasi Elektromagnetik dan Sejarah Motor Induksi Sangkar</h2></summary>
<p><strong>Catatan:</strong> Membahas hukum induksi Faraday, hukum Lenz, serta keunggulan konstruksi rotor sangkar dalam penggerak industri global.</p>
  <details>
  <summary><h3>A. Hukum Faraday dan Pembangkitan GGL Induksi Rotor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya tegangan induksi di batang rotor akibat pemotongan garis fluks stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami dasar fisika konversi energi tanpa sikat pada motor asinkron.</p>
  <h4>Poin bahasan</h4><p>Motor induksi memperoleh arus rotor dari induksi elektromagnetik [S1]; pangsa konsumsi listrik motor tiga-fasa sekitar 40% energi listrik global [S1]; hukum Faraday e = -dΦ/dt.</p>
  <h4>Definisi &amp; notasi</h4><p>e = -N · dΦ/dt (V); Φ = fluks magnetik (Wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju perubahan fluks celah udara relatif terhadap batang rotor; tentukan arah arus dengan aturan tangan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila fluks sebesar 12 mWb memotong konduktor rotor selama 2 ms, GGL sesaat rata-rata adalah 6,0 V per lilitan. Latihan: Hitung GGL jika waktu pemotongan turun menjadi 1,5 ms (hasil: 8,0 V).</p>
  <h4>Batas Cakupan</h4><p>Pengantar teori induksi; bukan motor sinkron bermagnet permanen.</p>
  <h4>Keterkaitan</h4><p>Fondasi bagi pembentukan gaya Lorentz pada Subbab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengira rotor sangkar memerlukan catu daya DC terpisah agar berputar.</p>
  </details>
  <details>
  <summary><h3>B. Hukum Lenz dan Gaya Lorentz Penghasil Torsi Putar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan arah gaya tangensial rotor yang selalu berusaha mengejar medan magnet putar stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memprediksi arah putaran poros motor dari polaritas fluks dan arus batang.</p>
  <h4>Poin bahasan</h4><p>Arus induksi rotor menciptakan medan lawan sesuai hukum Lenz [S2]; interaksi arus dan fluks menghasilkan gaya Lorentz F = B·I·L [S2]; torsi menggerakkan rotor searah RMF [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>F = B · I · L (N); T = F · r (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan arah fluks B radial, arah arus aksial I di batang rotor, lalu gunakan kaidah tangan kiri untuk mencari gaya tangensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang rotor sepanjang 0,25 m berarus 180 A dalam medan 0,8 T mengalami gaya tangensial 36 N per batang. Latihan: Hitung torsi 1 batang bila jari-jari rotor r = 0,10 m (hasil: 3,6 N·m).</p>
  <h4>Batas Cakupan</h4><p>Asumsi fluks dan arus tegak lurus satu sama lain pada titik puncak gelombang.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan torsi elektromagnetik di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rotor mengejar medan hingga melampaui kecepatan sinkron pada mode motor.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Motor Induksi Disebut Mesin Asinkron</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan syarat fisik kecepatan rotor selalu lebih rendah dari kecepatan sinkron saat bermotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan mengapa slip nol menghasilkan torsi elektromagnetik nol.</p>
  <h4>Poin bahasan</h4><p>Kecepatan rotor selalu sedikit di bawah kecepatan sinkron [S1]; bila n = n_s, tidak ada pemotongan fluks sehingga arus rotor nol [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>n < n_s (mode motor); s = (n_s - n) / n_s lebih dari 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pembacaan takometer poros (n) dengan kecepatan sinkron nominal (n_s) untuk memvalidasi operasi motorik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 4-kutub 50 Hz (n_s = 1.500 rpm) yang berputar pada 1.455 rpm memiliki slip 0,03 (3%). Latihan: Hitung torsi elektromagnetik bila rotor dipaksa ideal tepat 1.500 rpm tanpa beban (hasil: 0 N·m).</p>
  <h4>Batas Cakupan</h4><p>Hanya mode motorik; mode pengereman dan generator asinkron dibahas sekilas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju analisis slip mendalam di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyangka motor induksi beban nol mampu berputar tepat 1.500 rpm pada 50 Hz (selalu ada rugi angin/gesek kecil).</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan dan Keterbatasan Konstruksi Rotor Sangkar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan tinggi, biaya rendah, dan keterbatasan pengaturan kecepatan tanpa VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi kecocokan rotor sangkar dibanding tipe rotor belitan.</p>
  <h4>Poin bahasan</h4><p>Hampir 90% motor induksi industri bertipe rotor sangkar [S2]; konstruksi kokoh tanpa sikat/cincin geser [S1]; tidak dapat menyisipkan resistor eksternal di rotor [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>TIDAK ada slip ring pada rotor sangkar (hubung-singkat permanen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau apakah beban menuntut start sangat lembut dengan resistor rotor luar atau cukup DOL/soft starter/VFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor pompa sentrifugal dan kompresor pabrik memakai rotor sangkar karena bebas perawatan sikat karbon selama puluhan tahun. Latihan: Sebutkan 2 kelemahan utama rotor sangkar klasik (arus start tinggi dan sulit atur kecepatan tanpa inverter).</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas motor slip-ring / wound-rotor (belum dialokasikan — kandidat buku baru).</p>
  <h4>Keterkaitan</h4><p>Penegasan batas cakupan utama seluruh Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasang resistor start seri pada poros rotor sangkar yang tercor permanen.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi Umum Aplikasi Industri dan Komersial</h3></summary>
  <p><strong>Catatan:</strong> Memetakan penggunaan motor sangkar pada pompa, kipas, konveyor, kompresor, dan mesin perkakas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengelompokkan jenis beban torsi konstan vs torsi kuadratik.</p>
  <h4>Poin bahasan</h4><p>Aplikasi mencakup penggerak industri berat, HVAC, pengolahan air, dan peralatan rumah tangga [S1]; efisiensi kelas IE1–IE4 menjadi standar global [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Beban kuadratik: T ∝ n²; Beban konstan: T = konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kurva torsi-kecepatan beban mekanis terhadap karakteristik start motor sangkar NEMA/IEC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa dan fan termasuk beban torsi kuadratik yang cocok memakai desain motor IEC standar dengan torsi start sedang. Latihan: Klasifikasikan konveyor berbeban penuh dan kompresor torak (beban torsi konstan).</p>
  <h4>Batas Cakupan</h4><p>Pengantar karakteristik beban; perhitungan energi detail ada di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Acuan pemilihan kelas desain sangkar di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor torsi start rendah untuk memutar penghancur batu berbeban penuh.</p>
  </details>
  <details>
  <summary><h3>F. Peta Konvensi Notasi, Frekuensi 50/60 Hz, dan Sistem Satuan SI</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan simbol standar f, p, n_s, n, ω_s, s, V_LL, dan I_L di seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjaga konsistensi satuan rpm vs rad/s dan tegangan saluran vs fasa.</p>
  <h4>Poin bahasan</h4><p>Frekuensi jala standar 50 Hz (Indonesia/Eropa) dan 60 Hz (Amerika) [S2]; semua daya mekanis dalam watt (W) atau kilowatt (kW) sesuai SI.</p>
  <h4>Definisi &amp; notasi</h4><p>1 hp = 745,7 W; ω = 2π·n / 60 (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi seluruh data pelat nama hp ke kW dan rpm ke rad/s sebelum memasukkan ke persamaan torsi mekanis T = P/ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 10 hp pada 1.440 rpm setara 7,457 kW dengan ω = 150,8 rad/s sehingga torsi poros 49,45 N·m. Latihan: Konversi kecepatan 1.000 rpm ke rad/s (hasil: 104,72 rad/s).</p>
  <h4>Batas Cakupan</h4><p>Standar satuan SI; konversi NEMA inci/lb disebut hanya saat merujuk kode rangka.</p>
  <h4>Keterkaitan</h4><p>Digunakan konsisten hingga Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai rpm langsung ke rumus P = T · ω tanpa konversi faktor 2π/60.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konstruksi Stator dan Pembentukan Medan Magnet Putar (RMF)</h2></summary>
<p><strong>Catatan:</strong> Membahas inti laminasi baja silikon, belitan terdistribusi 120°, serta pembuktian matematis vektor medan putar konstan.</p>
  <details>
  <summary><h3>A. Inti Laminasi Baja Silikon dan Penekanan Rugi Arus Eddy</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketebalan lembaran baja berisolasi email untuk menekan kerugian magnetik inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan inti stator tidak dibuat dari balok besi pejal.</p>
  <h4>Poin bahasan</h4><p>Inti stator tersusun dari laminasi baja silikon tipis guna membatasi arus eddy [S1]; alur semi-tertutup menampung kumparan tembaga [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_e ∝ f² · B_m² · t² (t = tebal laminasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perbandingan rugi arus eddy bila ketebalan pelat baja diperkecil dari 1,0 mm menjadi 0,5 mm pada frekuensi tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperkecil tebal laminasi dari 1,0 mm ke 0,5 mm memangkas rugi arus eddy hingga 4× lipat (faktor 0,25). Latihan: Jika frekuensi operasi naik dari 50 Hz ke 100 Hz, berapa kali lipat rugi eddy meningkat (hasil: 4×).</p>
  <h4>Batas Cakupan</h4><p>Rugi histeresis diuraikan lebih lanjut pada analisis efisiensi Bab 11.</p>
  <h4>Keterkaitan</h4><p>Landasan mekanis rumah stator sebelum melilit tiga-fasa.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kerugian inti dapat dihilangkan seluruhnya dengan memperbesar kawat tembaga.</p>
  </details>
  <details>
  <summary><h3>B. Susunan Belitan Tiga-Fasa Terdistribusi 120° Listrik</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan peletakan kumparan fasa R–S–T di dalam alur stator untuk mendekati gelombang sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung sudut listrik antar-alur dan faktor distribusi belitan.</p>
  <h4>Poin bahasan</h4><p>Tiga belitan fasa bergeser 120° listrik di sepanjang keliling stator [S1]; belitan terdistribusi mengurangi harmonisa ruang dibanding kumparan terpusat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_slot_elec = (P / 2) · (360° / S).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jumlah alur stator S dan jumlah kutub P; hitung sudut listrik per alur dan slot per kutub per fasa (q = S / (3P)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Stator 36 alur, 4 kutub memiliki sudut alur 20° listrik dan q = 3 alur per kutub per fasa. Latihan: Hitung q untuk stator 24 alur dengan 4 kutub (hasil: 2 alur/kutub/fasa).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri belitan tiga-fasa simetris; motor satu-fasa dibahas terpisah di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi bentuk medan magnet putar di Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara sudut mekanis alur fisik dan sudut listrik multipolar.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian Vektor Medan Magnet Putar (RMF) Amplitudo Konstan</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan tiga fluks bolak-balik tiga-fasa untuk membuktikan resultante 1,5 Φ_m yang berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan nilai fluks konstan Φ_res = 1,5 Φ_m pada tiga sudut waktu utama.</p>
  <h4>Poin bahasan</h4><p>Energi seimbang tiga-fasa menghasilkan medan magnet putar (RMF) beramplitudo tetap [S1]; berputar mulus tanpa denyut pada kecepatan sinkron [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_res(t) = 1,5 · Φ_m ∠ ωt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penjumlahan fasor pada ωt = 0°, 60°, dan 90°; buktikan panjang vektor selalu 1,5·Φ_m dan sudutnya bertambah sesuai ωt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila fluks puncak per fasa Φ_m = 4,0 mWb, maka magnitudo resultante RMF selalu tetap 1,5 × 4,0 = 6,0 mWb sepanjang 360°. Latihan: Hitung posisi sudut resultante RMF pada saat ωt = 120° (hasil: 120°).</p>
  <h4>Batas Cakupan</h4><p>Asumsi tegangan suplai tiga-fasa seimbang sempurna dan bebas harmonisa.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci mengapa rotor sangkar mampu berputar mandiri (self-starting).</p>
  <h4>Kesalahan umum</h4><p>Mengira magnitudo resultante medan tiga-fasa adalah 3 Φ_m (terlupa faktor proyeksi cosinus 120°).</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Sinkron n_s sebagai Fungsi Frekuensi dan Kutub</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus klasik n_s = 120f/P untuk berbagai pasangan kutub pada 50 Hz dan 60 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung kecepatan putar RMF tanpa kesalahan jumlah kutub vs pasang kutub.</p>
  <h4>Poin bahasan</h4><p>Kecepatan sinkron bergantung langsung pada frekuensi suplai f dan jumlah kutub P [S1]; pada 50 Hz motor 4-kutub berkecepatan 1.500 rpm [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>n_s = 120 · f / P (rpm); ω_s = 4π · f / P (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jumlah kutub P (2, 4, 6, 8) dari pelat nama; substitusi f = 50 Hz atau 60 Hz ke rumus n_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 50 Hz: 2-kutub = 3.000 rpm; 4-kutub = 1.500 rpm; 6-kutub = 1.000 rpm; 8-kutub = 750 rpm. Latihan: Hitung n_s motor 6-kutub pada jaringan 60 Hz (hasil: 1.200 rpm).</p>
  <h4>Batas Cakupan</h4><p>Kecepatan teoritis medan magnet; kecepatan poros aktual selalu lebih rendah akibat slip.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung definisi slip pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan jumlah pasang kutub (p = P/2) ke dalam rumus 120f/P sehingga hasil meleset dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>E. Pembalikan Arah Putar dengan Menukar Dua Fasa Suplai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pertukaran urutan fasa R–S–T menjadi R–T–S terhadap arah rotasi RMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merancang rangkaian kontaktor forward–reverse motor sangkar tiga-fasa.</p>
  <h4>Poin bahasan</h4><p>Menukar dua dari tiga kabel fasa stator membalik urutan fasa menjadi negatif [S2]; arah putaran RMF seketika berbalik [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan ABC → CW; Urutan ACB → CCW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tukar kawat L1 dan L2 di terminal stator; pastikan interlock mekanis/listrik antar-kontaktor maju dan mundur aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pertukaran dua saluran daya pada motor konveyor membalik arah aliran barang tanpa memodifikasi internal rotor sangkar. Latihan: Apakah menukar seluruh tiga kabel (A→B, B→C, C→A) membalik arah putar (tidak — urutan tetap siklis).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk motor tiga-fasa; pembalikan motor satu-fasa butuh belitan bantu.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada diagram kontrol kendali industri di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan kontaktor maju dan mundur bersamaan tanpa interlock hingga memicu hubung singkat antar-fasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konsep Slip, Frekuensi Rotor, dan Interaksi Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Mengulas definisi slip s = (n_s - n)/n_s, frekuensi arus rotor f_r = s·f, serta hubungannya dengan reaktansi bocor.</p>
  <details>
  <summary><h3>A. Definisi Matematis Slip (s) dan Persentase Slip</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi perbedaan kecepatan relatif antara RMF stator dan poros mekanis rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan nilai slip mulai dari start (s = 1) hingga beban penuh (s = 0,01–0,05).</p>
  <h4>Poin bahasan</h4><p>Slip beban nominal motor induksi umumnya berkisar 0,01 hingga 0,05 (1%–5%) [S1]; saat diam n = 0 maka s = 1 [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>s = (n_s - n) / n_s; n = (1 - s) · n_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kecepatan poros n memakai takometer; hitung n_s dari f dan P; masukkan ke persamaan slip dan nyatakan dalam persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 4-kutub 50 Hz (n_s = 1.500 rpm) yang berputar 1.440 rpm memiliki slip s = (1500 - 1440)/1500 = 0,04 (4%). Latihan: Hitung kecepatan poros jika slip motor 6-kutub 50 Hz sebesar 2,5% (hasil: 975 rpm).</p>
  <h4>Batas Cakupan</h4><p>Hanya mode motorik (0 maksimal  s maksimal  1); nilai negatif terjadi saat menjadi generator induksi.</p>
  <h4>Keterkaitan</h4><p>Variabel paling sentral pada rangkaian ekuivalen Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membagi selisih kecepatan dengan n aktual bukan dengan kecepatan sinkron n_s.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Arus dan GGL Induksi di Dalam Rotor (f_r = s·f)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan proporsionalitas frekuensi gelombang rotor terhadap kecepatan relatif pemotongan fluks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung perubahan frekuensi rotor dari kondisi diam hingga kecepatan nominal.</p>
  <h4>Poin bahasan</h4><p>Pada saat start (s = 1), frekuensi rotor sama dengan frekuensi jala stator [S2]; pada beban nominal, f_r hanya 0,5–2,5 Hz [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>f_r = s · f (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan fraksi slip s dengan frekuensi catu stator f untuk mendapatkan frekuensi arus yang mengalir pada batang sangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jaringan 50 Hz dan slip 4% (s = 0,04), frekuensi arus rotor hanyalah 2,0 Hz sehingga rugi inti rotor sangat kecil saat operasi normal. Latihan: Berapa f_r saat motor direm lawan arah (plugging, s = 1,95) pada 50 Hz (hasil: 97,5 Hz).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan komponen harmonisa ruang gigi stator yang menginduksi frekuensi tinggi tambahan.</p>
  <h4>Keterkaitan</h4><p>Menentukan besar reaktansi rotor di Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi arus rotor tetap 50 Hz ketika motor berputar normal.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan Reaktansi Bocor dan GGL Rotor terhadap Slip</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rumus E_2 = s·E_20 dan X_2 = s·X_20 beserta pengaruhnya pada faktor daya rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memodelkan impedansi sirkuit rotor pada kondisi diam versus kondisi jalan.</p>
  <h4>Poin bahasan</h4><p>Tegangan induksi rotor dan reaktansi bocor keduanya proporsional terhadap slip s [S1]; saat start reaktansi besar sehingga arus rotor tertinggal jauh [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_2 = s · E_20; X_2 = s · X_20; Z_2 = sqrt(R_2² + (s·X_20)²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai locked-rotor (s = 1) sebagai acuan E_20 dan X_20; skalakan keduanya dengan s pada kondisi beban aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila E_20 = 120 V dan X_20 = 2,0 Ω pada diam, saat slip s = 0,03 diperoleh E_2 = 3,6 V dan X_2 = 0,06 Ω. Latihan: Hitung impedansi Z_2 pada s = 0,03 jika R_2 = 0,20 Ω (hasil: 0,209 Ω).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek kulit (skin effect) yang menaikkan R_2 saat frekuensi rotor tinggi (dibahas Bab 4D).</p>
  <h4>Keterkaitan</h4><p>Mendasari transformasi rotor ke sisi stator pada Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan reaktansi bocor X_20 dengan slip s saat menghitung arus rotor berputar.</p>
  </details>
  <details>
  <summary><h3>D. Sudut Faktor Daya Rotor dan Respons Dinamis terhadap Beban</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kenaikan beban mekanis menaikkan slip, arus, dan torsi secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menelusuri keseimbangan mekanisme umpan balik mandiri pada motor induksi.</p>
  <h4>Poin bahasan</h4><p>Beban bertambah memperlambat rotor → s naik → E_2 dan I_2 naik → torsi memulih hingga setimbang [S1]; sudut faktor daya rotor φ_2 = arctan(s·X_20/R_2) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>cos(φ_2) = R_2 / sqrt(R_2² + (s·X_20)²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan cos(φ_2) dari s = 0,01 menuju s = 1,00 untuk melihat mengapa faktor daya saat start sangat rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan R_2 = 0,20 Ω dan X_20 = 1,0 Ω, saat s = 0,04 faktor daya rotor tinggi (0,981), namun saat start (s = 1) anjlok ke 0,196. Latihan: Hitung cos(φ_2) saat s = 0,20 (hasil: 0,707).</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan faktor daya internal cabang rotor; belum mencakup arus magnetisasi stator.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan rendahnya torsi start relatif terhadap arus start tinggi di Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor daya rendah saat start disebabkan oleh kurangnya ukuran kabel catu daya.</p>
  </details>
  <details>
  <summary><h3>E. Metode Pengukuran Slip Praktis di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan takometer optik, stroboskop, serta pembacaan frekuensi arus jala menggunakan clamp meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih teknik pengukuran kecepatan dan slip tanpa mengganggu operasi mesin.</p>
  <h4>Poin bahasan</h4><p>Takometer laser/optik langsung membaca rpm poros [S2]; stroboskop mengukur kecepatan selisih secara visual [S2]; keduanya mudah dibandingkan dengan n_s.</p>
  <h4>Definisi &amp; notasi</h4><p>s_ukur = (n_s - n_ukur) / n_s × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempelkan stiker reflektif pada poros; catat pembacaan takometer 3×; periksa frekuensi suplai aktual dengan multimeter sebelum menghitung slip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jaringan terukur 49,8 Hz (n_s aktual 4-kutub = 1.494 rpm) dan poros 1.448 rpm, slip sebenarnya adalah 3,08%. Latihan: Berapa galat estimasi slip bila tetap mengasumsikan n_s = 1.500 rpm (3,47% — meleset 0,39%).</p>
  <h4>Batas Cakupan</h4><p>Uji lapangan non-intrusif; tidak memerlukan pembongkaran penutup motor.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk estimasi pembebanan motor di audit energi Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung slip memakai frekuensi nominal 50 Hz tanpa mengukur frekuensi aktual generator/inverter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konstruksi Fisik dan Elektromagnetik Rotor Sangkar</h2></summary>
<p><strong>Catatan:</strong> Mengupas material batang aluminium/tembaga, cincin ujung hubung-singkat, kemiringan alur (skew), dan efek kulit.</p>
  <details>
  <summary><h3>A. Geometri Batang Rotor, Die-Casting Aluminium, dan End-Ring</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proses pengecoran sangkar aluminium dan pengelasan batang tembaga berdaya besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan konstruksi sangkar aluminium cor vs batang tembaga brazing.</p>
  <h4>Poin bahasan</h4><p>Batang konduktor aluminium atau tembaga dipasang pada alur aksial inti laminasi dan dihubung-singkat cincin ujung [S1]; tanpa isolasi kawat karena tegangan rendah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_Al ≈ 2,82×10^-8 Ω·m; ρ_Cu ≈ 1,68×10^-8 Ω·m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan konduktivitas, biaya produksi massal (die-cast Al untuk motor kecil/menengah), dan ketahanan termal (Cu untuk motor besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor sangkar daya di bawah 100 kW umumnya memakai aluminium die-cast massal yang ekonomis, sedangkan motor tegangan tinggi memakai batang tembaga las perak. Latihan: Berapa rasio resistivitas aluminium terhadap tembaga (hasil: 1,68×).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi sangkar tunggal; sangkar ganda diuraikan pada Bab 4E.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bentuk alur rotor dengan karakteristik torsi di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batang rotor sangkar wajib dilapisi isolasi email tebal seperti kawat stator.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Kemiringan Alur Rotor (Skewing) terhadap Derau dan Cogging</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan batang sangkar tidak sejajar sempurna terhadap sumbu poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai keuntungan pemangkasan dengung magnetik dan pencegahan penguncian gigi.</p>
  <h4>Poin bahasan</h4><p>Alur rotor sengaja diberi sedikit kemiringan (skew) [S2]; mengurangi dengung magnetik (hum) agar operasi senyap [S2]; mencegah kecenderungan penguncian magnetik (magnetic locking/cogging) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>α_skew ≈ 1 pitch alur stator = 360° / S_stator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut kemiringan mekanis ideal sebesar satu langkah alur stator agar harmonisa gigi saling meniadakan secara aksial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada stator 36 alur, kemiringan alur rotor mendekati 10° mekanis berhasil meredam lonjakan torsi riak gigi saat start. Latihan: Sebutkan 1 efek samping kecil bila skew terlalu besar (sedikit menurunkan induktansi kopling dan efisiensi puncak).</p>
  <h4>Batas Cakupan</h4><p>Umum diterapkan pada motor induksi kecil–menengah; motor sangat besar kadang memakai rotor lurus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri mekanis dengan kualitas akustik NVH.</p>
  <h4>Kesalahan umum</h4><p>Memasang kembali inti rotor pengganti dengan pasangan jumlah alur yang memicu resonansi gigi.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Rasio Jumlah Alur Stator dan Rotor (S1 vs S2)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kombinasi alur yang menyebabkan torsi parasit, getaran aksial, dan suara melengking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan aturan praktis pemilihan selisih S1–S2.</p>
  <h4>Poin bahasan</h4><p>Kombinasi S1 = S2 menimbulkan magnetic locking kuat saat start [S2]; aturan umum menghindari selisih kelipatan kutub P atau angka genap tertentu [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hindari: S1 = S2; S1 - S2 = ±P, ±2P.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek daftar selisih alur stator dan rotor sebelum memilih suku cadang inti pengganti agar terbebas dari getaran dan crawling.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 4-kutub 36 alur stator lazim dipasangkan 28 atau 34 alur rotor (hindari 32 atau 40 karena selisih tepat ±4 = ±P). Latihan: Evaluasi apakah pasangan S1 = 24, S2 = 20 aman untuk motor 4-kutub (kurang aman, selisih = P).</p>
  <h4>Batas Cakupan</h4><p>Aturan desain inti laminasi tingkat pabrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan crawling pada kurva torsi Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semakin dekat jumlah alur rotor dan stator akan menghasilkan torsi semakin halus.</p>
  </details>
  <details>
  <summary><h3>D. Efek Kulit (Deep-Bar Effect) pada Saat Start</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kenaikan resistansi efektif rotor otomatis pada frekuensi tinggi 50 Hz ketika start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung kedalaman penetrasi arus di batang rotor dalam (deep-bar).</p>
  <h4>Poin bahasan</h4><p>Saat start (s = 1, f_r = 50 Hz), fluks bocor mendorong arus ke bagian atas batang [S2]; memperbesar R_2 efektif untuk torsi start tinggi [S2]; saat normal (f_r ~2 Hz) arus merata sehingga rugi rendah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>δ = sqrt(2ρ / (ω · μ_0 · μ_r)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung skin depth δ pada 50 Hz dan 2 Hz; bandingkan dengan tinggi radial batang rotor untuk melihat intensitas efek kulit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada aluminium (ρ = 2,82×10^-8 Ω·m) dan f = 50 Hz, skin depth δ ≈ 12 mm; pada 2 Hz melebar menjadi ~60 mm sehingga seluruh penampang batang terpakai efisien. Latihan: Jika frekuensi start 60 Hz, apakah δ mengecil (ya, ~11 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk batang konduktor persegi/trapesium tinggi (desain IEC/NEMA Kelas B/C).</p>
  <h4>Keterkaitan</h4><p>Penjelasan fisika di balik peningkatan performa start tanpa slip-ring.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resistansi AC rotor bernilai identik antara kondisi diam dan kondisi jalan nominal.</p>
  </details>
  <details>
  <summary><h3>E. Topologi Sangkar Ganda (Double-Cage Rotor) untuk Torsi Start Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sangkar luar beresistansi tinggi dan sangkar dalam berinduktansi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami pembagian peran kedua sangkar dari momen start hingga beban penuh.</p>
  <h4>Poin bahasan</h4><p>Sangkar luar (kuningan/perunggu kecil) mendominasi saat start karena reaktansi rendah [S2]; sangkar dalam (tembaga besar) membawa arus utama saat jalan normal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>R_outer > R_inner; X_inner ≫ X_outer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis impedansi paralel kedua sangkar pada s = 1 (dominan luar) vs s = 0,03 (dominan dalam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain sangkar ganda memampukan torsi start mencapai 200%–250% torsi nominal dengan arus start terkendali di sekitar 4,5–5,5× arus nominal. Latihan: Jelaskan sangkar mana yang menanggung panas terbesar saat start berulang (sangkar luar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rotor belitan ber-slip-ring eksternal.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung klasifikasi desain NEMA/IEC pada Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Memakai motor sangkar ganda pada aplikasi start-stop ekstrem tanpa memantau pemanasan sangkar luar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rangkaian Ekuivalen Per-Fasa Steinmetz Motor Induksi</h2></summary>
<p><strong>Catatan:</strong> Menurunkan model T-network standar IEEE per-fasa untuk perhitungan arus, torsi, daya, dan efisiensi keadaan tunak.</p>
  <details>
  <summary><h3>A. Elemen Stator dan Cabang Magnetisasi Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Memetakan resistansi belitan R_1, reaktansi bocor X_1, rugi inti R_c, dan reaktansi magnetisasi X_m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami mengapa arus magnetisasi motor induksi jauh lebih besar daripada transformator.</p>
  <h4>Poin bahasan</h4><p>Model ekuivalen Steinmetz per-fasa direkomendasikan IEEE [S1]; celah udara motor membuat arus magnetisasi mencapai 25%–50% arus beban penuh [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Z_1 = R_1 + jX_1; Y_m = 1/R_c - j(1/X_m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan rangkaian seri stator menuju simpul paralel inti/magnetisasi; periksa urutan besarnya X_m terhadap X_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor induksi tipikal memiliki arus tanpa beban ~35% I_rated akibat keengganan celah udara, jauh di atas transformator daya (~1%–2%). Latihan: Mengapa faktor daya motor induksi beban ringan selalu rendah (arus magnetisasi induktif dominan).</p>
  <h4>Batas Cakupan</h4><p>Model keadaan tunak sinusoidal seimbang per-fasa (hubung-Y ekuivalen).</p>
  <h4>Keterkaitan</h4><p>Langkah awal menyusun model lengkap dengan cabang rotor di Subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cabang magnetisasi X_m ketika menghitung faktor daya motor beban ringan.</p>
  </details>
  <details>
  <summary><h3>B. Rujukan Cabang Rotor ke Stator dan Resistansi Beban R_2'(1-s)/s</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan rugi tembaga rotor R_2' dan daya mekanis keluaran dalam satu variabel slip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan pemecahan R_2'/s = R_2' + R_2'(1-s)/s secara aljabar.</p>
  <h4>Poin bahasan</h4><p>Resistansi efektif rotor bergantung pada slip s [S1]; merepresentasikan rugi tembaga rotor ditambah konversi daya mekanis [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>R_2' / s = R_2' + R_2' · ((1 - s) / s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi seluruh impedansi rotor dengan rasio lilitan efektif kuadrat; pisahkan komponen rugi (R_2') dari beban mekanis (R_2'(1-s)/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk R_2' = 0,25 Ω dan s = 0,04, resistansi total rotor adalah 6,25 Ω yang terdiri atas 0,25 Ω rugi tembaga dan 6,00 Ω daya mekanis. Latihan: Hitung daya mekanis per fasa jika arus rotor rujukan I_2' = 18 A (hasil: 1.944 W/fasa).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan rasio transformasi stator-rotor tetap konstan di seluruh rentang slip.</p>
  <h4>Keterkaitan</h4><p>Mendasari aliran daya celah udara di Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Mengira resistansi beban mekanis bernilai R_2'/s langsung (lupa mengurangkan rugi R_2').</p>
  </details>
  <details>
  <summary><h3>C. Penyederhanaan Rangkaian Ekuivalen IEEE (L-Network)</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan cabang magnetisasi ke depan guna mempercepat perhitungan tangan dan estimasi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai kapan pendekatan L-network cukup akurat dibanding model T-network penuh.</p>
  <h4>Poin bahasan</h4><p>Pada motor daya sedang/besar, jatuh tegangan pada Z_1 kecil sehingga X_m dapat digeser ke terminal input [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>I_2' ≈ V_1 / sqrt((R_1 + R_2'/s)² + (X_1 + X_2')²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung magnitudo arus I_2' dan arus total I_1 = I_0 + I_2' secara fasor; bandingkan selisih hasil terhadap model T eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk motor 15 kW, galat perhitungan arus penuh memakai L-network biasanya kurang dari 2% dibanding T-network eksak. Latihan: Mengapa pendekatan L-network kurang tepat pada motor fraksional kecil (kurang dari 0,5 kW — karena R_1 relatif besar).</p>
  <h4>Batas Cakupan</h4><p>Untuk motor mikro/kecil tetap disarankan memakai model T-network lengkap.</p>
  <h4>Keterkaitan</h4><p>Mempermudah penurunan persamaan torsi Thevenin di Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus L-network tanpa memeriksa rasio jatuh tegangan I_1·Z_1 terhadap V_1.</p>
  </details>
  <details>
  <summary><h3>D. Ekuivalen Thevenin Stator (V_th, R_th, X_th)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sisi kiri celah udara menjadi satu sumber tegangan seri guna mengisolasi variabel slip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung parameter Thevenin secara cepat untuk analisis torsi puncak.</p>
  <h4>Poin bahasan</h4><p>Mengisolasi cabang rotor mempermudah pencarian slip kritis s_max dan torsi maksimum T_max secara tertutup [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>V_th = V_1 · jX_m / (R_1 + j(X_1 + X_m)); Z_th = Z_1 // jX_m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pembagi tegangan dan paralel kompleks antara Z_1 dan jX_m (sering kali R_c diabaikan dalam rumus torsi Thevenin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila V_1 = 230 V, R_1 = 0,4 Ω, X_1 = 1,2 Ω, dan X_m = 32 Ω, diperoleh V_th ≈ 221,7 V, R_th ≈ 0,37 Ω, X_th ≈ 1,16 Ω. Latihan: Hitung penurunan persentase V_th terhadap V_1 (hasil: 3,6%).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan standar mengabaikan rugi besi R_c di dalam Z_th.</p>
  <h4>Keterkaitan</h4><p>Masukan wajib rumus torsi-slip pada Bab 6B dan 6C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan terminal V_1 langsung di dalam rumus torsi puncak tanpa koreksi V_th.</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi Parameter melalui Uji DC, No-Load, dan Locked-Rotor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prosedur uji standar IEEE/IEC untuk mengekstrak R_1, R_2', X_1, X_2', dan X_m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan data hasil ukur laboratorium langsung ke parameter rangkaian Steinmetz.</p>
  <h4>Poin bahasan</h4><p>Penelitian IEEE menyoroti pentingnya identifikasi parameter terminal untuk pemantauan kondisi dan pemeliharaan prediktif [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>R_1 = V_dc / (2·I_dc) (hubung-Y); X_m ≈ V_NL / I_NL - X_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan (1) uji resistansi DC stator, (2) uji beban nol tegangan nominal untuk cabang magnetisasi, (3) uji rotor terkunci tegangan rendah untuk Z_sc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran hubung-Y dengan V_dc = 12 V dan I_dc = 15 A memberi R_1 = 0,40 Ω per fasa (sebelum koreksi suhu kerja). Latihan: Sebutkan pembagian standar X_1 vs X_2' pada motor NEMA Kelas B (X_1 = 0,4·X_total; X_2' = 0,6·X_total).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ekstraksi parameter stasioner; estimasi online berbantuan pengamat di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali pada prosedur uji diagnostik Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji locked-rotor pada tegangan penuh 400 V dalam waktu lama hingga membakar belitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aliran Daya, Torsi Elektromagnetik, dan Kurva Torsi–Slip</h2></summary>
<p><strong>Catatan:</strong> Membahas konversi daya P_ag : P_rcu : P_conv, persamaan torsi puncak, tegangan kuadratik, dan fenomena crawling.</p>
  <details>
  <summary><h3>A. Pembagian Daya Celah Udara (P_ag : P_rcu : P_conv = 1 : s : 1-s)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rasio klasik daya dari stator ke rotor hingga daya mekanis poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melacak aliran daya dan seluruh kerugian dari input listrik hingga output poros.</p>
  <h4>Poin bahasan</h4><p>Daya celah udara P_ag terbagi proporsional menjadi rugi tembaga rotor s·P_ag dan daya mekanis konversi (1-s)·P_ag [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_ag = 3·I_2'²·(R_2'/s); P_rcu = s·P_ag; P_conv = (1-s)·P_ag.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan rugi stator (tembaga + inti) dari P_in untuk memperoleh P_ag; kalikan s untuk P_rcu dan (1-s) untuk P_conv; kurangkan rugi gesek/angin untuk P_out.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika P_ag = 20 kW dan slip s = 0,03, maka rugi tembaga rotor = 600 W dan daya konversi = 19,4 kW. Latihan: Jika rugi mekanis gesek/angin 400 W, hitung P_out poros (hasil: 19,0 kW).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi beban tambahan (stray load loss) untuk perhitungan dasar.</p>
  <h4>Keterkaitan</h4><p>Menghitung efisiensi sistem penuh di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira efisiensi rotor dapat melampaui (1 - s) pada kondisi tunak motorik.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Torsi Elektromagnetik sebagai Fungsi Slip</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kurva torsi lengkap mulai dari s = 1 (start) hingga s = 0 (sinkron).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung besar torsi pada sembarang titik kecepatan dan tegangan.</p>
  <h4>Poin bahasan</h4><p>Torsi elektromagnetik berbanding lurus dengan kuadrat tegangan Thevenin V_th² [S1]; ditentukan langsung oleh parameter R_2'/s [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_em = (3·V_th² / ω_s) · (R_2'/s) / [(R_th + R_2'/s)² + (X_th + X_2')²].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan V_th, ω_s, R_th, X_th, R_2', X_2' pada deret slip s = 1,0 hingga 0,01 untuk memetakan profil torsi-kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk P_ag = 20 kW pada motor 4-kutub 50 Hz (ω_s = 157,08 rad/s), torsi elektromagnetik adalah 20.000/157,08 = 127,32 N·m. Latihan: Hitung torsi poros jika daya mekanis P_conv = 19,4 kW dan n = 1.455 rpm (hasil: 127,32 N·m).</p>
  <h4>Batas Cakupan</h4><p>Asumsi frekuensi konstan dan parameter tidak berubah terhadap suhu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman batas stabilitas dan titik breakdown pada Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ω poros untuk membagi P_ag (seharusnya ω_s membagi P_ag, atau ω membagi P_conv).</p>
  </details>
  <details>
  <summary><h3>C. Torsi Maksimum (Breakdown Torque) dan Slip Kritis s_max</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa besar torsi puncak independen terhadap nilai resistansi rotor R_2'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung slip tempat terjadinya torsi maksimum untuk analisis beban kejut.</p>
  <h4>Poin bahasan</h4><p>T_max dicapai saat R_2'/s = sqrt(R_th² + (X_th+X_2')²) [S2]; mengubah R_2' menggeser posisi slip s_max tanpa mengubah puncak T_max [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>s_max = R_2' / sqrt(R_th² + (X_th + X_2')²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung s_max dan T_max; pastikan torsi puncak motor minimal 200%–250% dari torsi beban penuh nominal agar tidak mudah stalling.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila R_th = 0,4 Ω, X_th + X_2' = 2,5 Ω, dan R_2' = 0,3 Ω, maka s_max = 0,3 / 2,53 = 0,1186 (11,9% slip). Latihan: Apa dampak menggandakan R_2' menjadi 0,6 Ω terhadap s_max (naik 2× menjadi 23,7%, T_max tetap).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada parameter konstan tanpa memperhitungkan saturasi inti pada arus tinggi.</p>
  <h4>Keterkaitan</h4><p>Penting saat merancang kapasitas beban lonjakan mesin industri.</p>
  <h4>Kesalahan umum</h4><p>Mengira torsi maksimum motor dapat diperbesar hanya dengan menaikkan resistansi batang rotor.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Torsi terhadap Penurunan Tegangan (T ∝ V²)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung anjloknya kemampuan start motor saat terjadi drop tegangan jala-jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai dampak jatuh tegangan 10%–20% terhadap keberhasilan start beban berat.</p>
  <h4>Poin bahasan</h4><p>Torsi berbanding kuadrat terhadap tegangan terminal [S1]; penurunan tegangan saat start arus tinggi memperburuk akselerasi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_new / T_nom = (V_new / V_nom)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tegangan jatuh di terminal motor pada saat inrush; kuadratkan rasio tegangan per-unit untuk mendapatkan sisa torsi aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penurunan tegangan suplai sebesar 10% (0,90 p.u.) memangkas torsi start dan torsi puncak menjadi 0,90² = 0,81 (turun 19%!). Latihan: Berapa sisa torsi start jika tegangan jatuh 20% akibat kabel panjang (hasil: 64%).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan sedikit pengaruh saturasi inti magnetik pada kondisi tegangan berlebih.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran kabel distribusi dan dampak metode soft-starting di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan tegangan 10% hanya menurunkan torsi sebesar 10% secara linier.</p>
  </details>
  <details>
  <summary><h3>E. Harmonisa Ruang, Crawling, dan Daerah Operasi Stabil/Tak Stabil</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lereng stabil di kanan torsi puncak terhadap lereng tak stabil di kiri puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mendeteksi gejala motor terjebak berputar lambat di sekitar 1/7 kecepatan sinkron (crawling).</p>
  <h4>Poin bahasan</h4><p>Harmonisa ke-7 ruang stator membentuk medan putar lambat n_s/7 yang dapat memicu lekukan torsi parasit [S2]; daerah operasi stabil berada di s kurang dari s_max.</p>
  <h4>Definisi &amp; notasi</h4><p>n_crawl ≈ n_s / 7 (harmonisa ke-7 searah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kurva torsi motor selalu melampaui kurva torsi beban di seluruh rentang kecepatan 0 hingga nominal agar tidak tersangkut di 1/7 n_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 4-kutub 50 Hz (1.500 rpm) yang mengalami crawling akan terdengar berdengung keras dan tertahan di kecepatan sekitar 214 rpm. Latihan: Hitung kecepatan medan harmonisa ke-5 (berlawanan arah) untuk n_s = 1.500 rpm (hasil: -300 rpm).</p>
  <h4>Batas Cakupan</h4><p>Solusi crawling dilakukan lewat belitan fractional-pitch dan skewing alur Bab 4B.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kurva karakteristik mekanis sebelum memasuki metode starting Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memaksa motor bekerja lama di zona slip tinggi sebelah kiri torsi puncak hingga terbakar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Metode Starting Motor Induksi Rotor Sangkar</h2></summary>
<p><strong>Catatan:</strong> Membandingkan arus lonjakan 5–8× nominal serta seluruh teknik pengasutan: DOL, Star-Delta, Autotransformer, dan Soft Starter.</p>
  <details>
  <summary><h3>A. Pengasutan Langsung (Direct-On-Line / DOL) dan Arus Inrush</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengasutan tegangan penuh serta dampaknya terhadap drop tegangan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi batas daya motor yang aman dioperasikan dengan starter DOL.</p>
  <h4>Poin bahasan</h4><p>Motor sangkar menarik arus start tipikal 5 hingga 8 kali arus nominal saat dihubungkan langsung ke jala [S1]; dapat memicu kedip tegangan (voltage dip) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>I_start_DOL ≈ (5–8) × I_rated; T_start = T_full.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kapasitas kVA transformator suplai dan batas drop tegangan bus (umumnya maksimal 10–15%) sebelum mengizinkan DOL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 7,5 kW berarus nominal 15 A menarik arus lonjakan 90–120 A selama 1–3 detik saat start DOL. Latihan: Hitung drop tegangan bus jika arus 100 A melewati impedansi sumber 0,15 Ω (hasil: 15 V).</p>
  <h4>Batas Cakupan</h4><p>Umum dipakai untuk motor kecil (di bawah 5–11 kW tergantung kekakuan jaringan listrik).</p>
  <h4>Keterkaitan</h4><p>Pembanding dasar terhadap metode arus tereduksi di Subbab 7B–D.</p>
  <h4>Kesalahan umum</h4><p>Memasang DOL pada motor besar 90 kW di jaringan lemah hingga mematikan peralatan elektronik lain.</p>
  </details>
  <details>
  <summary><h3>B. Starter Bintang–Segitiga (Star–Delta / Y–Δ)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan faktor pengurangan 1/3 pada arus saluran dan torsi start dengan peralihan kontaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan rating tegangan motor sesuai untuk koneksi segitiga pada tegangan jala.</p>
  <h4>Poin bahasan</h4><p>Koneksi bintang saat start menurunkan tegangan fasa menjadi 1/√3 sehingga arus dan torsi turun menjadi tepat 1/3 nilai DOL [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_start_Y = (1/3) · I_start_DOL; T_start_Y = (1/3) · T_start_DOL.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan motor berlabel 400 V Δ / 690 V Y untuk jaringan 400 V; atur timer transisi setelah motor mencapai 75–85% kecepatan nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila arus DOL = 180 A dan torsi DOL = 150 N·m, start bintang hanya menarik 60 A dengan torsi start 50 N·m. Latihan: Jika motor hanya berlabel 400 V Y / 230 V Δ, bolehkah memakai Y–Δ di jaringan 400 V (tidak, belitan akan terbakar!).</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok untuk beban torsi start ringan (pompa/fan) yang sanggup berakselerasi dengan torsi 33%.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan transisi mulus soft starter pada Subbab 7D.</p>
  <h4>Kesalahan umum</h4><p>Memakai starter Star–Delta pada motor kompresor berbeban penuh sehingga gagal berakselerasi di posisi Y.</p>
  </details>
  <details>
  <summary><h3>C. Starter Autotransformer (Tap 50%, 65%, 80%)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pilihan torsi dan arus start yang fleksibel melalui transformator penurun tegangan sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rasio pengurangan arus saluran berdasarkan persentase tap K.</p>
  <h4>Poin bahasan</h4><p>Menurunkan tegangan terminal ke K·V_nom menurunkan arus saluran dan torsi start sebesar K² [S2]; menghindari lonjakan transien open-transition dengan rangkaian Korndorfer.</p>
  <h4>Definisi &amp; notasi</h4><p>I_line = K² · I_DOL; T_start = K² · T_DOL.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih tap K terendah yang masih sanggup menggerakkan beban (mis. K = 0,65 → 42% torsi & arus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tap 65% (K = 0,65), arus jala dan torsi start sama-sama turun menjadi 0,65² = 42,25% dari nilai DOL. Latihan: Hitung persentase arus dan torsi start pada tap 80% (hasil: 64%).</p>
  <h4>Batas Cakupan</h4><p>Biaya fisik lebih mahal dan panel besar; mulai digantikan soft starter elektronik.</p>
  <h4>Keterkaitan</h4><p>Mengisi celah fleksibilitas antara Star–Delta tetap (33%) dan DOL (100%).</p>
  <h4>Kesalahan umum</h4><p>Menahan autotransformer aktif terlalu lama di posisi start hingga kumparan mengalami panas berlebih.</p>
  </details>
  <details>
  <summary><h3>D. Soft Starter Berbasis Thyristor (SCR) Pengatur Sudut Tembak</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan tegangan stator secara bertahap (voltage ramp) guna menghilangkan hentakan mekanis dan kedip arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami trade-off penurunan arus start versus penurunan torsi start pada soft starter.</p>
  <h4>Poin bahasan</h4><p>Soft starter menaikkan tegangan suplai secara perlahan menggunakan thyristor [S1]; mengurangi arus start dengan konsekuensi pengurangan torsi start [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>V_rms(α) = V_max · sqrt(1 - α/π + sin(2α)/(2π)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur tegangan awal (initial voltage 30%–50%), waktu ramp (5–20 s), dan batas arus (current limit); aktifkan kontaktor bypass setelah mencapai kecepatan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membatasi arus start pada 3,5× I_rated (dibanding 6× DOL) menurunkan lonjakan arus, namun torsi awal ikut turun menjadi sekitar (3,5/6)² ≈ 34%. Latihan: Sebutkan manfaat kontaktor bypass setelah ramp selesai (menghilangkan rugi panas konduksi SCR).</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat mengatur kecepatan kontinu motor di bawah nominal secara efisien.</p>
  <h4>Keterkaitan</h4><p>Mengantar kebutuhan kendali frekuensi variabel penuh di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan soft starter untuk aplikasi derek yang membutuhkan torsi penuh 100% dari diam.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Metode Starting dan Torsi Minimum Beban</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan komparatif rasio arus, rasio torsi, biaya panel, dan kecocokan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan metode start paling ekonomis dan aman dari spesifikasi jaringan serta beban.</p>
  <h4>Poin bahasan</h4><p>DOL termurah untuk daya kecil; Y–Δ optimal beban ringan menengah; soft starter ideal untuk pompa anti-water-hammer; VFD paling fleksibel [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Margin akselerasi: T_motor(n) > T_load(n) + 15%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tumpangkan kurva torsi starter terhadap kurva torsi beban; pastikan tidak pernah bersinggungan selama fase akselerasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggantian DOL ke soft starter pada pompa gedung bertingkat menghilangkan benturan hidrolik (water hammer) dan menurunkan tagihan beban puncak. Latihan: Tentukan pilihan terbaik untuk kipas 37 kW dengan batas arus jala ketat (Y–Δ atau soft starter).</p>
  <h4>Batas Cakupan</h4><p>Keputusan teknis awal; spesifikasi proteksi MCB/TOR di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Bertransisi menuju kendali kecepatan VFD pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih metode starting termurah tanpa memeriksa kurva torsi awal beban aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kendali Kecepatan dengan Variable Frequency Drive (VFD)</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip V/f konstan, penyesuaian torsi kecepatan rendah, pelemahan medan, serta harmonisa inverter.</p>
  <details>
  <summary><h3>A. Prinsip Rasio Tegangan terhadap Frekuensi Konstan (V/f)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga rapat fluks celah udara tetap nominal di seluruh rentang kecepatan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjelaskan alasan penurunan frekuensi wajib diikuti penurunan tegangan proporsional.</p>
  <h4>Poin bahasan</h4><p>Variabel frekuensi drive mengendalikan tegangan dan frekuensi sekaligus untuk pengaturan kecepatan paling fleksibel [S1]; menjaga fluks Φ ∝ V/f tetap konstan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ ∝ V / f = konstan (untuk f maksimal  f_base).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio nominal (mis. 400 V / 50 Hz = 8 V/Hz); terapkan profil linier ke frekuensi kerja target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 400 V / 50 Hz yang dioperasikan pada 25 Hz membutuhkan tegangan VFD sekitar 200 V agar inti stator tidak jenuh. Latihan: Hitung tegangan VFD pada frekuensi 35 Hz (hasil: 280 V).</p>
  <h4>Batas Cakupan</h4><p>Berlaku di daerah torsi konstan di bawah frekuensi dasar f_base.</p>
  <h4>Keterkaitan</h4><p>Konsep utama penggerak modern menggantikan katup pencekik aliran.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan frekuensi ke 20 Hz sambil tetap memberi tegangan 400 V (memicu saturasi inti berat).</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Voltage Boost pada Frekuensi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi dominasi jatuh tegangan resistansi stator I·R_1 saat kecepatan mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kebutuhan sedikit penambahan tegangan agar torsi awal tetap kuat.</p>
  <h4>Poin bahasan</h4><p>Di bawah 5–10 Hz, reaktansi mengecil sehingga drop resistansi I·R_1 memangkas fluks efektif [S2]; VFD menambahkan boost tegangan beberapa persen [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_out(f) = V_boost + k · f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan boost moderat (2%–6%) hanya bila beban gagal start; pantau arus tanpa beban agar motor tidak cepat panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 5 Hz (teori 40 V), jatuh tegangan I·R_1 sebesar 12 V dapat memotong fluks hingga 30% sehingga boost +12 V memulihkan torsi start. Latihan: Sebutkan risiko menyetel V_boost terlalu tinggi (saturasi inti dan trip arus lebih).</p>
  <h4>Batas Cakupan</h4><p>Metode skalar V/f sederhana; kontrol vektor FOC berada di luar cakupan inti buku ini.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kemampuan torsi kecepatan rendah di atas soft starter.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan voltage boost secara berlebihan hingga motor berdengung keras dan panas saat diam.</p>
  </details>
  <details>
  <summary><h3>C. Daerah Pelemahan Medan (Field Weakening) di Atas Frekuensi Dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengoperasikan motor melebihi 50/60 Hz pada tegangan puncak maksimum konstan (daya konstan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung penurunan torsi maksimum seiring kenaikan frekuensi melebihi f_base.</p>
  <h4>Poin bahasan</h4><p>Di atas f_base, tegangan terpentok batas sumber 400 V sehingga fluks turun ∝ 1/f [S2]; motor beroperasi di zona daya konstan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>T ∝ 1 / f; P = konstan (untuk f > f_base).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi batas kecepatan mekanis bantalan dan keseimbangan rotor sebelum menjalankan motor di atas 60–100 Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 400 V / 50 Hz torsi 100 N·m bila dipacu ke 75 Hz pada 400 V hanya menghasilkan torsi nominal sekitar 66,7 N·m. Latihan: Hitung daya konstan pada 100 Hz jika torsi turun menjadi 50 N·m (daya tetap sama seperti di 50 Hz).</p>
  <h4>Batas Cakupan</h4><p>Harus mematuhi batas frekuensi aman mekanis pabrikan motor.</p>
  <h4>Keterkaitan</h4><p>Penting bagi aplikasi spindel kecepatan tinggi dan penggulung kabel.</p>
  <h4>Kesalahan umum</h4><p>Memaksa beban torsi penuh di kecepatan 80 Hz tanpa memperbesar kapasitas daya motor.</p>
  </details>
  <details>
  <summary><h3>D. Efek Pendinginan Kipas Internal pada Kecepatan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan debit udara pendingin kipas seporos saat motor diputar lambat oleh VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan kebutuhan kipas eksternal (forced ventilation) untuk operasi kontinu pelan.</p>
  <h4>Poin bahasan</h4><p>Kipas poros mendinginkan sebanding dengan kubik/linier kecepatan [S2]; operasi beban torsi penuh kontinu di bawah 25–30 Hz berisiko overheating [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Derating termal wajib bila f kontinu kurang dari 25 Hz (kipas IC411).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sensor termistor PTC belitan atau pasang kipas independen kecepatan tetap (IC416) untuk operasi beban berat di bawah 50% speed.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor kipas standar 50 Hz yang diputar pada 15 Hz dengan arus beban nominal mengalami penurunan aliran udara drastis sehingga suhu belitan melonjak. Latihan: Sebutkan 1 alternatif aman bagi operasi torsi penuh di 10 Hz (motor inverter-duty ber-forced cooling).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas termal pendinginan mandiri; sistem pendingin cair di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kelas isolasi termal di Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan motor standar terus-menerus pada 10 Hz torsi nominal tanpa pendinginan paksa.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Gelombang PWM Inverter: dv/dt dan Arus Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tegangan pantul ujung kabel panjang serta perlindungan isolasi motor inverter-duty.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi kebutuhan reaktor keluaran, filter dv/dt, atau bantalan terisolasi.</p>
  <h4>Poin bahasan</h4><p>Pulsa PWM switching cepat memicu lonjakan tegangan refleksi di kabel panjang dan merusak email belitan standar [S1]; arus poros merusak bantalan bola (fluting).</p>
  <h4>Definisi &amp; notasi</h4><p>V_peak_reflection maksimal  2 × V_dc_bus (kabel panjang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi jarak kabel motor tanpa filter (umumnya di bawah 25–50 m); pasang reaktor AC atau filter dv/dt untuk jarak lebih jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bus DC inverter 565 V (dari jala 400 V AC) dapat memantul hingga lebih dari 1.100 V puncak pada kabel panjang tak terfilter, melampaui isolasi motor lama. Latihan: Hitung tegangan bus DC puncak dari sumber 3-fasa 400 V RMS (hasil: 400×√2 ≈ 565,7 V).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perlindungan sisi motor; desain filter harmonisa sisi jala IEEE 519 diringkas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan perawatan penting pada aplikasi VFD modern.</p>
  <h4>Kesalahan umum</h4><p>Memasang VFD modern pada motor bekas tua tanpa memeriksa rating isolasi inverter-duty.</p>
  </details>
  <details>
  <summary><h3>F. Penghematan Energi Hukum Afinitas pada Pompa dan Kipas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan kubik daya P ∝ n³ yang mendasari ROI pemasangan VFD pada beban fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung besar penghematan kWh saat laju alir diturunkan 20% memakai VFD.</p>
  <h4>Poin bahasan</h4><p>Hukum afinitas menunjukkan daya turun pangkat tiga terhadap rasio kecepatan poros [S2]; jauh lebih hemat dibanding pencekikan katup/damper mekanis [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_2 / P_1 = (n_2 / n_1)³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio kecepatan baru terhadap nominal; pangkatkan tiga untuk mendapatkan persentase daya listrik yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan kecepatan pompa dari 50 Hz ke 40 Hz (rasio 0,80) memangkas kebutuhan daya mekanis menjadi 0,80³ = 51,2% (hemat 48,8% energi!). Latihan: Hitung sisa daya bila kecepatan kipas diturunkan menjadi 70% nominal (hasil: 34,3%).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk beban sentrifugal tanpa head statik dominan.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada perhitungan audit energi industri di Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum kubik pada beban konveyor torsi konstan (daya hanya turun linier ∝ n).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Motor Reluktansi Sinkron (SynRM) dan Varian Sangkar Line-Start</h2></summary>
<p><strong>Catatan:</strong> Membandingkan rotor sangkar murni terhadap prinsip reluktansi serta hibrida line-start synchronous reluctance motor.</p>
  <details>
  <summary><h3>A. Konsep Reluktansi Magnetik dan Perbedaan Sumbu d–q</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kecenderungan rotor menyelaraskan sumbu jalur fluks termudah terhadap medan stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memodelkan torsi reluktansi dari rasio saliensi L_d/L_q tanpa arus rotor.</p>
  <h4>Poin bahasan</h4><p>Torsi reluktansi timbul akibat perbedaan permeansi magnetik sumbu d (langsung) dan q (kuadratur) [S3]; tanpa belitan atau magnet permanen di rotor [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>T_rel = (3/2) · (P/2) · (L_d - L_q) · i_d · i_q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa desain penghalang fluks (flux barrier) laminasi rotor untuk memaksimalkan selisih L_d terhadap L_q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena tidak ada rugi tembaga I²R di rotor, motor reluktansi sinkron memiliki efisiensi lebih tinggi dibanding motor induksi kelas sama [S3]. Latihan: Apa yang terjadi pada torsi reluktansi bila rotor dibuat bulat sempurna tanpa saliensi (L_d = L_q → torsi = 0).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisika dasar sesuai batas cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Memperluas perspektif melampaui rotor sangkar asinkron murni.</p>
  <h4>Kesalahan umum</h4><p>Mengira motor reluktansi dapat menghasilkan torsi awal sinkron sendiri tanpa sangkar atau inverter.</p>
  </details>
  <details>
  <summary><h3>B. Motor Reluktansi Sinkron Start-Mandiri (Line-Start SynRM)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sangkar aluminium asinkron dan penghalang fluks reluktansi dalam satu rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melacak dua fase operasi: akselerasi asinkron lalu penguncian sinkron (pull-in).</p>
  <h4>Poin bahasan</h4><p>Menambahkan sangkar tupai ke rotor reluktansi sinkron menghasilkan motor reluktansi start-langsung (line-started) [S3]; tidak butuh inverter untuk menyala [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Tahap 1: s lebih dari 0 (torsi sangkar); Tahap 2: s = 0 (torsi reluktansi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi momen inersia beban; pastikan torsi asinkron sangkar sanggup mempercepat rotor mendekati 95% n_s agar dapat mengunci ke sinkron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Line-start SynRM menggantikan motor induksi pompa konstan untuk memangkas rugi tembaga rotor hingga mendekati nol saat operasi tunak 1.500 rpm. Latihan: Jelaskan gejala bila beban inersia terlalu besar (rotor gagal mengunci sinkron dan terus bergetar).</p>
  <h4>Batas Cakupan</h4><p>Batas pembahasan sesuai cakupan 'reluctance motor' pada deskripsi Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain sangkar Bab 4 dengan teknologi efisiensi tinggi IE4/IE5.</p>
  <h4>Kesalahan umum</h4><p>Mengira motor reluktansi sangkar bekerja tepat pada kecepatan sinkron saat beban melebihi torsi pull-out.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Performa: Induksi Sangkar vs SynRM vs PMSM</h3></summary>
  <p><strong>Catatan:</strong> Menimbang biaya rotor, jangkauan pelemahan medan, efisiensi, serta kebutuhan kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun matriks pemilihan motor berdasarkan prioritas biaya dan efisiensi.</p>
  <h4>Poin bahasan</h4><p>Biaya SynRM lebih tinggi dibanding induksi namun lebih rendah dari motor magnet permanen (PM) [S3]; rentang field-weakening sedikit lebih sempit dari motor induksi [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya: Induksi < SynRM < PMSM; Efisiensi: Induksi < SynRM maksimal  PMSM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya awal pembelian, ketersediaan VFD, dan ketergantungan pada material logam tanah jarang (rare-earth magnet).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SynRM menawarkan solusi efisiensi tinggi bebas magnet neodymium yang stabil terhadap risiko harga bahan baku tambang [S3]. Latihan: Sebutkan 1 kelemahan SynRM dibanding induksi sangkar pada kontrol skalar (membutuhkan sinkronisasi kecepatan/VFD khusus).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kualitatif dan parametrik tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan pengadaan teknologi motor modern di industri.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua motor SynRM otomatis bisa menggantikan motor induksi DOL tanpa modifikasi sangkar.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan Sinkronisasi Kecepatan dan Faktor Daya SynRM</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa SynRM murni membutuhkan inverter berarus magnetisasi lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi dampak rasio saliensi ξ = L_d/L_q terhadap faktor daya terminal.</p>
  <h4>Poin bahasan</h4><p>Faktor daya maksimum SynRM dibatasi oleh rasio saliensi (ξ-1)/(ξ+1) [S3]; memerlukan sinkronisasi kecepatan elektronik pada versi tanpa sangkar [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>PF_max = (ξ - 1) / (ξ + 1); ξ = L_d / L_q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai PF_max dari rasio saliensi rotor; pilih rating arus VFD sedikit lebih besar bila faktor daya lebih rendah dari motor induksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk rasio saliensi ξ = 6, faktor daya maksimum teoritis adalah (6-1)/(6+1) = 0,714. Latihan: Berapa rasio saliensi minimum agar faktor daya mampu mencapai 0,80 (hasil: ξ = 9).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batasan karakteristik elektromagnetik dasar SynRM.</p>
  <h4>Keterkaitan</h4><p>Terkait pertimbangan ukuran kapasitas kVA inverter di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitas arus inverter hanya berdasarkan kW motor tanpa memperhitungkan faktor daya SynRM.</p>
  </details>
  <details>
  <summary><h3>E. Switched Reluctance Motor (SRM) Sekilas sebagai Pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur kutub ganda menonjol SRM berarus pulsa terhadap SynRM berstator sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali perbedaan mendasar suara akustik, kontroler, dan konstruksi inti.</p>
  <h4>Poin bahasan</h4><p>SRM memakai stator dan rotor berkutub menonjol yang dialiri pulsa DC berurutan; tidak memakai suplai AC tiga-fasa sinusoidal seperti motor induksi atau SynRM [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi: kutub menonjol ganda + sakelar asimetris H-bridge.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bentuk gelombang arus eksitasi dan kebutuhan sensor posisi rotor untuk membedakan SRM dari motor induksi sangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Riak torsi dan kebisingan akustik SRM secara alami lebih tinggi dibanding motor sangkar sehingga kurang lazim untuk penggerak HVAC gedung. Latihan: Sebutkan 1 perbedaan utama suplai SRM vs motor induksi (pulsa DC vs AC 3-fasa).</p>
  <h4>Batas Cakupan</h4><p>Hanya pembanding ringkas; analisis lengkap SRM berada di luar cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan varian reluktansi sebelum klasifikasi NEMA/IEC di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan terminal SRM langsung ke jaringan listrik AC 3-fasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Klasifikasi Desain NEMA/IEC dan Karakteristik Pelat Nama</h2></summary>
<p><strong>Catatan:</strong> Menguraikan kode desain A, B, C, D, kelas rangka mekanis, faktor layanan (SF), dan kode huruf arus start.</p>
  <details>
  <summary><h3>A. Desain NEMA/IEC Kelas A, B, C, dan D</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bentuk kurva torsi–kecepatan dan besaran slip nominal untuk berbagai tipe sangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih kelas desain motor yang tepat sesuai sifat torsi awal beban.</p>
  <h4>Poin bahasan</h4><p>Desain B paling umum di industri (torsi start normal, arus terkendali); Desain C bertorsi start tinggi untuk kompresor; Desain D berslip tinggi (5–13%) untuk beban kejut flywheel [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Slip nominal: B (1–3%), C (1–5%), D (5–13%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kebutuhan torsi breakaway beban; pilih Desain B untuk pompa/fan, Desain C untuk konveyor penuh, Desain D untuk mesin press.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin press logam beroda gila memakai motor Desain D agar kecepatan sedikit turun saat benturan pukulan sehingga energi roda gila terlepas mulus. Latihan: Kelas desain mana yang paling sesuai untuk pompa sentrifugal (Desain B).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada standar kode desain Amerika (NEMA) dan padanan IEC 60034.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan bentuk alur batang sangkar dari Bab 4D–E.</p>
  <h4>Kesalahan umum</h4><p>Memakai motor Desain D berslip tinggi untuk operasi kontinu efisien tinggi (rugi I²R besar).</p>
  </details>
  <details>
  <summary><h3>B. Membaca Data Pelat Nama (Nameplate) Motor Induksi</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan seluruh besaran kritis: kW, V/Δ-Y, A, Hz, rpm, cos φ, efisiensi, IP, dan isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengekstrak seluruh parameter perhitungan dari pelat nama fisik motor.</p>
  <h4>Poin bahasan</h4><p>Data wajib pelat nama menurut IEC 60034 meliputi tegangan, koneksi bintang/segitiga, arus nominal, frekuensi, dan faktor daya [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_in = sqrt(3) · V_LL · I_L · cos(φ); η = P_out / P_in.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya input elektrik dari nilai V, I, cos φ pelat nama; verifikasi konsistensi terhadap rating P_out mekanis dan efisiensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 400 V, 18,5 A, cos φ = 0,85, P_out = 9,5 kW memiliki P_in = 1,732 × 400 × 18,5 × 0,85 = 10,89 kW dan efisiensi 87,2%. Latihan: Hitung arus nominal motor 15 kW, 400 V, η = 0,90, cos φ = 0,86 (hasil: 27,98 A).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan operasi pada tegangan dan frekuensi nominal sesuai pelat nama.</p>
  <h4>Keterkaitan</h4><p>Langkah pertama sebelum menghitung ukuran kabel dan proteksi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya input listrik dengan melupakan faktor √3 atau faktor daya cos φ.</p>
  </details>
  <details>
  <summary><h3>C. Kode Huruf KVA Terkunci (Locked-Rotor Code Letter)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besar arus lonjakan maksimum per kW/hp berdasarkan kode huruf A hingga V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memperkirakan kebutuhan kapasitas pengasutan trafo dari satu huruf kode pelat nama.</p>
  <h4>Poin bahasan</h4><p>Huruf kode NEMA mengkategorikan rentang kVA/hp saat rotor terkunci (mis. Kode G = 5,6–6,29 kVA/hp) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_LR = (S_LR_total) / (sqrt(3) · V_LL).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai kVA/hp tertinggi dari rentang huruf kode; kalikan daya motor; bagi dengan √3·V_LL untuk estimasi arus start maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 10 hp 460 V dengan kode huruf G (maks 6,29 kVA/hp) memiliki S_LR maks 62,9 kVA sehingga arus start sekitar 79 A. Latihan: Jika motor 20 hp memiliki kode yang sama, berapa arus start maksimumnya (hasil: ~158 A).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pengasutan tegangan penuh DOL di frekuensi nominal.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi koordinasi relai arus lebih di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira kode huruf G lebih kecil arusnya dibanding kode B (urutannya naik dari A ke V).</p>
  </details>
  <details>
  <summary><h3>D. Service Factor (SF), Siklus Tugas (Duty Cycle S1–S8), dan Ketinggian</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi izin pembebanan berlebih sementara serta derating di lokasi dataran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung kapasitas aman motor untuk operasi kontinu (S1) vs terputus-putus (S3).</p>
  <h4>Poin bahasan</h4><p>SF = 1,15 mengizinkan pembebanan hingga 115% sementara pada kondisi suhu ruang standar [S2]; di atas 1.000 m dpl udara menipis sehingga butuh derating termal.</p>
  <h4>Definisi &amp; notasi</h4><p>P_aman_alt = P_nom × [1 - 0,01 · (H - 1000) / 100].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kelas duty cycle (S1 kontinu, S2 jangka pendek, S3 intermiten); terapkan faktor derating bila lokasi pemasangan di atas 1.000 m atau lebih dari 40 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 100 kW dipasang di pegunungan 2.000 m dpl mengalami derating sekitar 10% sehingga beban kontinu aman turun menjadi ~90 kW. Latihan: Berapa batas daya kontinu aman jika SF = 1,0 di suhu ruang 40 °C (tepat 100% nominal).</p>
  <h4>Batas Cakupan</h4><p>Aturan umum IEC/NEMA untuk pendinginan udara alami maupun kipas standar.</p>
  <h4>Keterkaitan</h4><p>Penting bagi proyek tambang atau stasiun pompa di dataran tinggi.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan service factor 1,15 sebagai izin menaikkan beban permanen harian di lingkungan panas.</p>
  </details>
  <details>
  <summary><h3>E. Tingkat Proteksi Selubung (IP Code) dan Metode Pemasangan (IM)</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan kode dua digit ketahanan debu/air (IP54, IP55, IP65) dan orientasi dudukan (IM B3, B5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mencocokkan konstruksi fisik motor terhadap lokasi pemasangan luar ruang atau basah.</p>
  <h4>Poin bahasan</h4><p>Digit pertama IP menyatakan proteksi benda padat/debu; digit kedua menyatakan proteksi masuknya air [S2]; IM B3 dudukan kaki horizontal, IM B5 flange.</p>
  <h4>Definisi &amp; notasi</h4><p>IP55: tahan debu & semprotan air bertekanan rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih minimal IP55 untuk instalasi pabrik luar ruang beratap dan pastikan lubang buang kondensasi menghadap ke bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor IP23 berventilasi terbuka hanya layak dipasang di ruang bersih ber-AC, sedangkan area pencucian pabrik membutuhkan IP55 atau IP66. Latihan: Apa arti digit pertama 6 pada kode IP65 (kedap debu total).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada standar kode mekanis penamaan umum; tidak mencakup klasifikasi anti-ledak Ex d/e.</p>
  <h4>Keterkaitan</h4><p>Mendasari keandalan lingkungan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor kaki horizontal (IM B3) dalam posisi poros vertikal tanpa memeriksa jenis bantalan dorong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Rugi-Rugi Daya, Kelas Efisiensi IE1–IE4, dan Manajemen Termal</h2></summary>
<p><strong>Catatan:</strong> Membahas pemisahan rugi tembaga, inti, mekanis, serta stray load loss beserta kelas efisiensi IEC 60034-30-1 dan kelas isolasi.</p>
  <details>
  <summary><h3>A. Pemetaan Lima Komponen Rugi Daya Motor Induksi</h3></summary>
  <p><strong>Catatan:</strong> Merinci rugi tembaga stator, rugi inti, rugi tembaga rotor, rugi gesek/angin, dan stray load loss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung neraca rugi untuk mengevaluasi peluang peningkatan efisiensi.</p>
  <h4>Poin bahasan</h4><p>Rugi total P_loss = P_scu + P_core + P_rcu + P_fw + P_stray [S2]; motor modern meredam rugi inti lewat baja silikon mutu tinggi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>η = P_out / (P_out + P_loss) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh lima komponen rugi dalam watt; bandingkan persentase dominan pada beban ringan (inti) vs beban penuh (tembaga).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 10 kW dengan P_scu = 420 W, P_core = 180 W, P_rcu = 310 W, P_fw = 110 W, dan P_stray = 90 W memiliki P_loss = 1.110 W dan efisiensi 90,0%. Latihan: Hitung efisiensi jika P_rcu dipangkas 50% menjadi 155 W (hasil: 91,3%).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan rugi stasioner; rugi tambahan harmonisa inverter dibahas di Bab 8E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aliran daya Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan stray load loss yang pada motor besar bisa menyumbang 1%–1,5% dari daya keluaran.</p>
  </details>
  <details>
  <summary><h3>B. Standar Efisiensi Internasional IE1, IE2, IE3, dan IE4</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelas efisiensi standar global beserta strategi penurunan rugi manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai dampak finansial penggantian motor tua IE1 ke IE3/IE4.</p>
  <h4>Poin bahasan</h4><p>Standar efisiensi internasional mengklasifikasikan motor tiga-fasa ke dalam kelas IE1 hingga IE4 [S1]; efisiensi puncak lazim dicapai pada 75%–100% beban nominal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP = P_out · (1/η_1 - 1/η_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih daya input antara motor lama (IE1) dan baru (IE3/IE4); kalikan jam operasi per tahun untuk estimasi penghematan kWh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 30 kW berjalan 6.000 jam/tahun bila ditingkatkan dari η = 89% (IE1) ke 93,6% (IE3) menghemat 1,66 kW atau ~9.940 kWh/tahun. Latihan: Hitung penghematan kWh bila berjalan 4.000 jam/tahun (hasil: ~6.627 kWh).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perbandingan teknis energi; analisis NPV lengkap ada di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Rujukan utama kebijakan pengadaan motor hemat energi.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor semata-mata dari harga beli awal terendah tanpa menghitung biaya listrik seumur hidup.</p>
  </details>
  <details>
  <summary><h3>C. Kelas Isolasi Termal (B, F, H) dan Umur Pakai Belitan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas suhu titik panas (hot-spot) isolasi dan aturan kenaikan suhu 10 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjaga umur pakai isolasi belitan terhadap lonjakan suhu beban dan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Batas suhu kelas B = 130 °C, F = 155 °C, H = 180 °C [S2]; menurut aturan Arrhenius, tiap kenaikan 10 °C di atas batas nominal memotong umur isolasi separuhnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Life_rel = 2^(-(T - T_rated) / 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur suhu casing + margin hot-spot (atau baca RTD/PTC internal); bandingkan dengan rating pelat nama (lazim Class F dengan kenaikan suhu Class B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor Class B (130 °C) yang terus beroperasi di 150 °C (+20 °C) mengalami penurunan umur pakai menjadi tinggal 25% dari umur desain. Latihan: Berapa sisa umur relatif bila suhu melebihi batas sebesar 30 °C (hasil: 12,5%).</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan penuaan termal rata-rata; kegagalan isolasi akibat dv/dt dibahas di Bab 8E.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan derating kipas kecepatan rendah di Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Membebani motor Class F hingga 155 °C terus-menerus tanpa menyisakan margin lonjakan start.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Kenaikan Suhu Belitan dengan Metode Resistansi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur suhu rata-rata kumparan tembaga secara langsung dari perubahan resistansi sebelum dan sesudah operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung kenaikan suhu ΔT tanpa harus membongkar stator motor.</p>
  <h4>Poin bahasan</h4><p>Resistansi tembaga berubah linier terhadap suhu dengan konstanta T_k = 234,5 °C (untuk Cu) [S2]; lebih akurat daripada termometer inframerah casing luar.</p>
  <h4>Definisi &amp; notasi</h4><p>T_2 = (R_2 / R_1) · (234,5 + T_1) - 234,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur resistansi dingin R_1 dan suhu ruang T_1; jalankan motor hingga stabil termal; matikan lalu ukur cepat R_2 untuk menghitung T_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila R_1 = 2,00 Ω pada 25 °C dan setelah beban penuh naik menjadi R_2 = 2,52 Ω, maka suhu rata-rata belitan T_2 = 92,5 °C (kenaikan 67,5 K). Latihan: Hitung T_2 jika R_2 = 2,40 Ω pada T_1 = 25 °C (hasil: 76,9 °C).</p>
  <h4>Batas Cakupan</h4><p>Khusus konduktor tembaga murni; aluminium memakai konstanta 225 °C.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada uji penerimaan panas dan investigasi overheating Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira suhu permukaan sirip luar (mis. 65 °C) sama dengan suhu titik panas internal belitan.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Pendinginan IC411 (TEFC), IC416, dan Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pendinginan sirip ber-kipas poros terhadap pendinginan paksa independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih metode pendinginan sesuai profil kecepatan VFD dan lingkungan berdebu.</p>
  <h4>Poin bahasan</h4><p>IC411 (TEFC — Totally Enclosed Fan Cooled) paling populer untuk industri [S2]; IC416 memakai kipas motor terpisah untuk pendinginan penuh di kecepatan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Sirip bersih + ruang udara bebas minimal 1/4 diameter kipas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan penutup kipas belakang tidak terhalang dinding; jadwalkan pembersihan debu berminyak pada sirip pendingin secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan debu semen tebal 3 mm pada sirip rangka IC411 bertindak sebagai isolator panas dan sanggup menaikkan suhu belitan 15–20 °C. Latihan: Sebutkan 1 alasan kipas IC416 wajib pada ekstruder plastik kecepatan rendah.</p>
  <h4>Batas Cakupan</h4><p>Hanya pendinginan udara permukaan; motor berjaket air di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas suhu kelas isolasi Subbab 11C.</p>
  <h4>Kesalahan umum</h4><p>Melepas penutup kipas belakang (fan cowl) sehingga aliran udara tidak terarah menyapu sirip bodi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Proteksi Kelistrikan, Pemilihan Kabel, dan Rangkaian Kontrol</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan ukuran kabel, pemutus sirkuit (MCCB/MCB), kontaktor kategori AC-3, relai beban lebih termal (TOR), dan termistor.</p>
  <details>
  <summary><h3>A. Pemilihan Ukuran Kabel dan Verifikasi Jatuh Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan penampang konduktor Cu/Al sesuai kuat hantar arus (KHA) dan batas jatuh tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung luas penampang kabel aman untuk operasi kontinu dan saat start.</p>
  <h4>Poin bahasan</h4><p>KHA kabel minimal 125% arus nominal motor (praktik standar kelistrikan); batas jatuh tegangan jalan maksimal 3%–5% agar torsi terjaga [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV_3φ = sqrt(3) · I · L · (R·cos φ + X·sin φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung I_desain = 1,25 × I_rated; pilih ukuran penampang dari tabel KHA; verifikasi jatuh tegangan saat jalan dan saat start DOL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 18,5 A berjarak 40 m memakai kabel Cu 4 mm² (R ≈ 4,6 Ω/km) mengalami drop tegangan jalan sekitar 5,0 V (~1,25% dari 400 V). Latihan: Hitung arus minimum desain KHA untuk motor 24 A (hasil: 30 A).</p>
  <h4>Batas Cakupan</h4><p>Asumsi pemasangan di udara terbuka standar 30 °C; koreksi pengelompokan kabel perlu ditambahkan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan sensitivitas torsi V² di Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Memilih penampang kabel hanya dari arus nominal tanpa memeriksa drop tegangan jarak jauh.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Kontaktor Kategori AC-3 dan Pemutus Sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kategori pemutusan AC-1 (resistif) vs AC-3 (start/stop motor sangkar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih kontaktor dan MCCB/MPCB yang tahan arus lonjakan start tanpa tripping palsu.</p>
  <h4>Poin bahasan</h4><p>Kontaktor AC-3 dirancang memutus arus beban induktif dan menahan arus start hingga 6–8× I_rated [S1]; proteksi hubung singkat memakai kurva magnetik tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rating kontaktor AC-3 minimal minimal  I_rated motor pada 400 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan rating kW/ampere kategori AC-3 pada pelat kontaktor; verifikasi koordinasi Tipe 1 atau Tipe 2 bersama pemutus sirkuit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 15 kW 400 V (28 A) membutuhkan kontaktor AC-3 minimal 32 A, bukan kontaktor AC-1 yang cepat hangus kontaknya. Latihan: Sebutkan perbedaan kontaktor AC-3 vs AC-4 (AC-4 untuk inching/plugging berat berulang).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem tegangan rendah 400/690 V; switchgear tegangan menengah di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada panel starting Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang MCB kurva B rumah tangga untuk motor industri sehingga selalu trip saat arus start.</p>
  </details>
  <details>
  <summary><h3>C. Thermal Overload Relay (TOR) dan Kelas Trip (10, 20, 30)</h3></summary>
  <p><strong>Catatan:</strong> Menyetel ambang proteksi arus lebih agar memutus sebelum isolasi terbakar namun mengizinkan start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih kelas trip TOR sesuai lamanya waktu akselerasi beban.</p>
  <h4>Poin bahasan</h4><p>Kelas 10 trip dalam maksimal 10 s pada 600% arus (motor standar); Kelas 20/30 untuk beban inersia berat seperti fan besar atau penghancur batu [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Setting I_TOR = 1,00 × I_rated (pada posisi saluran utama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel dial arus TOR tepat pada arus nominal pelat nama motor; pada rangkaian Star–Delta (di dalam segitiga), setel 0,58 × I_rated.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada starter Y–Δ untuk motor berarus saluran 50 A, bila TOR dipasang di cabang belitan segitiga, penyetelannya adalah 50 / √3 ≈ 28,9 A. Latihan: Berapa waktu trip maksimal TOR Kelas 10 pada beban 6× I_rated (10 detik).</p>
  <h4>Batas Cakupan</h4><p>Proteksi termal beban lebih; tidak menggantikan fungsi pemutus hubung singkat.</p>
  <h4>Keterkaitan</h4><p>Melindungi terhadap kondisi locked-rotor dan beban macet.</p>
  <h4>Kesalahan umum</h4><p>Menyetel dial TOR di atas 125% arus nominal hingga belitan terbakar sebelum relai trip.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Kegagalan Fasa (Single-Phasing) dan Ketidakseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan arus √3 kali pada dua fasa tersisa saat satu fasa suplai terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang deteksi phase-failure/phase-imbalance guna mencegah kerusakan cepat stator.</p>
  <h4>Poin bahasan</h4><p>Jika 1 fasa putus saat motor berjalan berbeban, motor terus berputar namun dua fasa lain menarik arus ~1,73× lebih besar; kondisi diam tidak bisa start sendiri [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_2fasa ≈ sqrt(3) · I_nominal (bila beban tetap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan TOR diferensial peka hilang fasa atau relai pengawas tegangan (phase failure relay) yang memutus koil kontaktor instan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 20 A kehilangan satu fasa pada beban penuh memaksa dua fasa sehat memikul arus mendekati 35 A dan sangat cepat merusak belitan. Latihan: Mengapa motor diam yang kehilangan 1 fasa hanya berdengung panas (RMF berubah menjadi medan bolak-balik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gangguan suplai jaringan; ketidakseimbangan belitan internal dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Terkait keandalan jaringan pabrik tiga-fasa.</p>
  <h4>Kesalahan umum</h4><p>Memasang tiga sekering pisau terpisah tanpa pengawas putus fasa pada motor berharga mahal.</p>
  </details>
  <details>
  <summary><h3>E. Sensor Suhu Internal PTC, PT100, dan Perlindungan Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pemantauan suhu langsung di ujung belitan stator untuk mengatasi gangguan non-listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan keunggulan sensor termal internal terhadap relai arus luar.</p>
  <h4>Poin bahasan</h4><p>TOR hanya mengira suhu dari arus, gagal mendeteksi kipas patah atau saluran udara buntu; termistor PTC/PT100 mengukur suhu aktual isolasi secara langsung [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PTC trip tajam di dekat T_nom (mis. 130 °C / 150 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan ketiga PTC fasa seri ke relai pemantau khusus; atur alarm PT100 pada 120 °C dan trip pada 135 °C untuk isolasi Class F.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat lubang kipas tersumbat kantong plastik, arus motor tetap normal sehingga TOR diam, tetapi PTC internal langsung memicu trip aman sebelum terbakar. Latihan: Mengapa PTC lebih unggul daripada TOR untuk operasi VFD kecepatan rendah.</p>
  <h4>Batas Cakupan</h4><p>Pemasangan sensor suhu internal dilakukan sejak manufaktur atau saat rewinding.</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap wajib motor inverter-duty Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menguji PTC dengan multimeter tegangan tinggi yang dapat merusak elemen semikonduktor sensor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Operasi pada Tegangan Tidak Seimbang dan Kualitas Daya</h2></summary>
<p><strong>Catatan:</strong> Menganalisis komponen urutan negatif, lonjakan rugi panas akibat ketidakseimbangan kecil, serta koreksi faktor daya.</p>
  <details>
  <summary><h3>A. Definisi Persentase Ketidakseimbangan Tegangan (NEMA VUF)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung deviasi tegangan maksimum terhadap rata-rata tiga fasa suplai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memantau kualitas jaringan sesuai ambang izin maksimal standar industri.</p>
  <h4>Poin bahasan</h4><p>Standar NEMA membatasi ketidakseimbangan tegangan kontinu di bawah 1%–2% dan mewajibkan derating di atas 1% (berhenti di atas 5%) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>VUF (%) = (max|V_i - V_avg| / V_avg) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur ketiga tegangan saluran V_AB, V_BC, V_CA; hitung rata-rata; cari selisih absolut terbesar lalu bagi rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran 392 V, 400 V, dan 408 V memiliki rata-rata 400 V dan deviasi maks 8 V sehingga VUF = 2,0%. Latihan: Hitung VUF untuk pembacaan 385 V, 400 V, dan 403 V (rata-rata 396 V; deviasi maks 11 V → 2,78%).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan praktis lapangan NEMA; metode simetris Fortescue dibahas ringkas di Subbab 13B.</p>
  <h4>Keterkaitan</h4><p>Menentukan perlunya faktor derating sebelum merencanakan pembebanan.</p>
  <h4>Kesalahan umum</h4><p>Menyangka selisih tegangan 8 V pada jala 400 V (2%) tidak berpengaruh signifikan pada motor.</p>
  </details>
  <details>
  <summary><h3>B. Efek Medan Urutan Negatif dan Lonjakan Rugi Panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ketidakseimbangan tegangan 2% memicu ketidakseimbangan arus 12%–20%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami slip urutan negatif mendekati 2 sehingga impedansi negatif sangat kecil.</p>
  <h4>Poin bahasan</h4><p>Komponen urutan negatif berputar mundur melawan rotor (slip = 2 - s ≈ 2) [S2]; impedansi urutan negatif kira-kira hanya 1/6 impedansi nominal sehingga arus negatif melonjak [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP_loss (%) ≈ 2 × (VUF%)²; Derating @ 2% ≈ 0,95.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung estimasi kenaikan rugi panas belitan dengan pendekatan kuadrat 2×(VUF%)²; turunkan beban sesuai kurva derating NEMA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketidakseimbangan tegangan 3% dapat menaikkan kerugian panas sekitar 2×3² = 18% dan memangkas umur isolasi belitan drastis. Latihan: Berapa estimasi tambahan rugi panas bila VUF mencapai 4% (hasil: ~32%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi tegangan suplai sinusoidal murni tanpa harmonisa berat.</p>
  <h4>Keterkaitan</h4><p>Mendasari kebutuhan inspeksi sambungan busbar longgar di panel distribusi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketidakseimbangan beban satu fasa di transformator yang memasok motor tiga-fasa.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Faktor Daya dengan Kapasitor Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas kVAR bank kapasitor untuk menaikkan cos φ dari 0,75 menuju 0,95.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan batas aman kVAR agar tidak terjadi eksitasi diri saat daya diputus.</p>
  <h4>Poin bahasan</h4><p>Motor induksi selalu bersifat induktif akibat arus magnetisasi [S1]; kompensasi kapasitor lokal diletakkan paralel di motor untuk memangkas arus saluran.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_c = P_in · (tan φ_1 - tan φ_2) (kVAR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kVAR kebutuhan untuk target cos φ = 0,95; batasi Q_c maksimal 90% dari daya reaktif tanpa beban Q_NL agar bebas self-excitation.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 20 kW (input 22 kW) dengan cos φ awal 0,80 (tan = 0,75) dinaikkan ke 0,95 (tan = 0,329) membutuhkan Q_c = 22×0,421 = 9,26 kVAR. Latihan: Hitung Q_c jika target cos φ = 0,92 (tan = 0,426 → 7,13 kVAR).</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh memasang kapasitor langsung di sisi keluaran VFD.</p>
  <h4>Keterkaitan</h4><p>Terkait penurunan tagihan denda kVARh pada audit energi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor kompensasi terlalu besar sehingga motor membangkitkan tegangan lebih sendiri saat dimatikan.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Harmonisa Jaringan terhadap Rugi Inti dan Torsi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh harmonisa ke-5 (negatif) dan ke-7 (positif) dari beban penyearah sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai perlunya filter harmonisa atau derating termal pada pabrik padat inverter.</p>
  <h4>Poin bahasan</h4><p>Harmonisa ke-5 menghasilkan torsi pengereman mundur sedangkan ke-7 menimbulkan torsi riak maju; keduanya menaikkan rugi inti dan panas stator [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>THD_V target maksimal  5% (standar kualitas daya IEEE 519).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur THD tegangan di busbar motor memakai power quality analyzer; periksa kenaikan suhu tanpa beban bila THD_V melampaui 5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jaringan ber-THD tegangan 8% akibat puluhan beban non-linier dapat menurunkan efisiensi motor hingga 1%–2% dan meningkatkan kebisingan dengung. Latihan: Sebutkan arah putaran medan harmonisa ke-5 dan ke-7 (ke-5 mundur, ke-7 maju).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dampak sisi motor; desain filter aktif sisi jala di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan kualitas daya pada Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor kompensasi biasa tanpa reaktor detuned di jaringan berharmonisa tinggi (risiko resonansi).</p>
  </details>
  <details>
  <summary><h3>E. Operasi pada Frekuensi Berbeda (Motor 50 Hz pada 60 Hz & Sebaliknya)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan kecepatan, tegangan ideal, daya, dan batas keamanan saat lintas frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyesuaikan operasi motor impor 60 Hz pada jaringan 50 Hz di Indonesia secara aman.</p>
  <h4>Poin bahasan</h4><p>Untuk menjaga fluks tetap nominal saat f berubah, rasio V/f wajib dijaga konstan [S1]; bila tegangan tetap, operasi 60 Hz di 50 Hz menjenuhkan inti.</p>
  <h4>Definisi &amp; notasi</h4><p>V_new = V_old · (f_new / f_old); n_new = n_old · (f_new / f_old).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perbandingan tegangan ideal terhadap tegangan aktual; batasi arus dan beban bila rasio V/f naik melampaui 110%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 460 V / 60 Hz bila dipakai pada 50 Hz sebaiknya diberi tegangan 460×(50/60) ≈ 383 V (sangat dekat dengan jaringan 380–400 V Indonesia!). Latihan: Hitung kecepatan sinkron motor 4-kutub 60 Hz (1.800 rpm) saat dijalankan di 50 Hz (1.500 rpm).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk penyesuaian frekuensi daya tetap 50↔60 Hz.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna bagi insinyur pemeliharaan mesin impor.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor 400 V / 60 Hz langsung pada tegangan 400 V / 50 Hz tanpa mengecek arus magnetisasi berlebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengereman (Braking) Motor Induksi Rotor Sangkar</h2></summary>
<p><strong>Catatan:</strong> Membahas metode penghentian cepat motor: plugging, injeksi arus DC, pengereman regeneratif, dan rem mekanis.</p>
  <details>
  <summary><h3>A. Pengereman Lawan Arah (Plugging / Counter-Current Braking)</h3></summary>
  <p><strong>Catatan:</strong> Membalik dua fasa stator saat motor berputar untuk menghasilkan torsi perlambatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung slip plugging (s lebih dari 1) dan batas panas rotor yang timbul.</p>
  <h4>Poin bahasan</h4><p>Pembalikan dua fasa membuat slip melompat menjadi 2 - s (mendekati 2,0) [S2]; torsi pengereman sangat besar namun arus dan panas ekstrem [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>s_plug = 2 - s ≈ 2; E_heat ≈ 3 × (0,5·J·ω_s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang sakelar kecepatan nol (zero-speed switch) wajib untuk memutus daya tepat saat kecepatan mencapai nol agar tidak berputar mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika motor 1.440 rpm (s = 0,04) di-plugging pada 50 Hz, slip melonjak menjadi 1,96 sehingga frekuensi arus rotor mencapai 98 Hz. Latihan: Berapa kali lipat energi panas rotor saat plugging dibanding energi kinetik awal (3×).</p>
  <h4>Batas Cakupan</h4><p>Jarang dipakai berulang kali pada rotor sangkar standar karena panas tinggi.</p>
  <h4>Keterkaitan</h4><p>Membutuhkan kontaktor kategori AC-4 (rujuk Bab 12B).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang zero-speed switch sehingga motor berhenti lalu langsung berputar kencang ke arah berlawanan.</p>
  </details>
  <details>
  <summary><h3>B. Pengereman Injeksi Arus Searah (DC Injection Braking)</h3></summary>
  <p><strong>Catatan:</strong> Memutus suplai AC lalu mengalirkan arus DC rendah ke dua fasa stator membentuk medan diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung besar arus DC injeksi agar pengereman mulus tanpa membakar stator.</p>
  <h4>Poin bahasan</h4><p>Arus DC pada stator menghasilkan medan stasioner; rotor sangkar yang masih berputar memotong medan sehingga arus pusar mengerem poros tanpa risiko berputar balik [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_dc ≈ (1,5–2,5) × I_rated; V_dc = I_dc · R_dc_eq.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunggu waktu mati singkat (dead-time) setelah kontaktor AC lepas; aktifkan suplai DC terbatas selama beberapa detik hingga poros diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan arus nominal 10 A dan resistansi antar-terminal 1,2 Ω diberi injeksi 20 A DC pada tegangan 24 V DC selama 4 detik untuk berhenti halus. Latihan: Sebutkan 1 keunggulan utama DC injection dibanding plugging (tidak mungkin berputar balik).</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan torsi penahan posisi (holding torque) saat poros sudah benar-benar diam.</p>
  <h4>Keterkaitan</h4><p>Sering terintegrasi di dalam soft starter dan VFD modern.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan arus DC tetap mengalir lama setelah motor berhenti sehingga stator cepat panas.</p>
  </details>
  <details>
  <summary><h3>C. Pengereman Regeneratif (n > n_s) dan Resistor Rem VFD</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengembalian energi kinetik ke bus DC inverter saat poros dipaksa melebihi kecepatan sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan kebutuhan braking chopper dan resistor pengereman pada VFD.</p>
  <h4>Poin bahasan</h4><p>Saat beban (mis. derek turun) memutar poros lebih cepat dari RMF, slip menjadi negatif dan motor bekerja sebagai generator mengembalikan energi ke VFD [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>E_kin = 0,5 · J · (ω_1² - ω_2²); P_brake = E_kin / t_stop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi kinetik beban; bila daya perlambatan melebihi kapasitas kapasitor bus DC inverter, pasang braking resistor eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghentikan beban berinersia J = 2 kg·m² dari 1.500 rpm (157,1 rad/s) ke nol dalam 2 detik membuang energi 24,67 kJ (daya rata-rata 12,3 kW). Latihan: Hitung energi kinetik jika kecepatan awal separuhnya (hasil: 6,17 kJ).</p>
  <h4>Batas Cakupan</h4><p>Prinsip dasar pengembalian energi; detail generator asinkron penuh ada di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mencegah trip overvoltage bus DC pada VFD Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyetel waktu deselerasi sangat cepat pada beban inersia besar tanpa resistor pengereman.</p>
  </details>
  <details>
  <summary><h3>D. Rem Cakram Elektromagnetik Fail-Safe pada Poros</h3></summary>
  <p><strong>Catatan:</strong> Memadukan motor sangkar dengan rem pegas yang terbuka saat dialiri arus dan mengunci saat listrik padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan keselamatan beban gantung (hoist/lift) ketika catu daya terputus.</p>
  <h4>Poin bahasan</h4><p>Rem mekanis memegang poros pada kecepatan nol dan saat listrik mati (spring-applied, electrically released); tidak memanaskan belitan stator [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>T_brake_rating minimal  (1,5–2,0) × T_rated motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan kendali koil rem dengan sinyal keluaran 'motor run' kontaktor/VFD agar motor tidak melawan rem terkunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor derek 50 N·m memakai rem fail-safe 100 N·m agar beban aman tertahan walau daya pabrik padam mendadak. Latihan: Mengapa DC injection tidak boleh dipakai sebagai rem pengaman derek (torsi tahan diamnya nol!).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integrasi elektrik; perawatan kampas rem mekanis mengikuti manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode pengereman listrik Subbab 14A–C.</p>
  <h4>Kesalahan umum</h4><p>Melepas interlock listrik koil rem sehingga motor berakselerasi saat rem mekanis masih menjepit.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Metode Pengereman dan Pemilihan Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan memilih teknik pengereman berdasarkan waktu henti, biaya, dan frekuensi siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih metode pengereman paling sesuai bagi mesin perkakas, derek, maupun sentrifus.</p>
  <h4>Poin bahasan</h4><p>Plugging (cepat, panas), DC injection (mulus, tanpa balik), regeneratif (hemat energi), rem mekanis (mampu menahan posisi diam) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria: frekuensi stop, inersia beban, kebutuhan holding torque.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi beban panas siklus pengereman berulang; kombinasikan VFD regeneratif dengan rem mekanis untuk derek modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin gergaji kayu industri memakai DC injection untuk menghentikan pisau dalam 3 detik, sedangkan elevator wajib memakai rem fail-safe plus VFD. Latihan: Pilih metode terbaik untuk menurunkan muatan berat menuruni bukit secara kontinu (regeneratif).</p>
  <h4>Batas Cakupan</h4><p>Panduan pemilihan tingkat sistem mekanis–elektrik.</p>
  <h4>Keterkaitan</h4><p>Menutup topik pengendalian gerak dinamis sebelum generator induksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih metode pengereman hanya dari waktu henti terpendek tanpa menghitung kapasitas panas motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Generator Induksi Rotor Sangkar dan Operasi Slip Negatif</h2></summary>
<p><strong>Catatan:</strong> Membahas transisi mode motor ke generator saat n > n_s, kebutuhan daya reaktif, serta aplikasi mikrohidro/angin.</p>
  <details>
  <summary><h3>A. Karakteristik Operasi pada Slip Negatif (n > n_s)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembalikan arah aliran daya aktif dari poros mekanis menuju jala-jala listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung slip negatif dan daya elektrik yang dibangkitkan rotor sangkar.</p>
  <h4>Poin bahasan</h4><p>Jika penggerak mula (turbin) memutar rotor melebihi kecepatan sinkron, s menjadi negatif sehingga resistansi R_2'(1-s)/s bernilai negatif (menyuplai daya) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>s = (n_s - n) / n_s kurang dari 0; P_gen = (1-s)·P_ag kurang dari 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kecepatan turbin saat terhubung ke jaringan; pastikan putaran dijaga pada kisaran 102%–105% kecepatan sinkron untuk daya nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 4-kutub 50 Hz (1.500 rpm) yang diputar turbin air hingga 1.545 rpm memiliki slip s = -0,03 (-3%) dan beroperasi sebagai generator induksi. Latihan: Hitung slip saat diputar 1.560 rpm pada 50 Hz (hasil: -0,04).</p>
  <h4>Batas Cakupan</h4><p>Mode tersambung jaringan (grid-connected) maupun eksitasi mandiri terbatas.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan konsep aliran daya Bab 6A ke kuadran negatif.</p>
  <h4>Kesalahan umum</h4><p>Mengira generator induksi dapat mengatur frekuensi jaringan sendiri saat terhubung paralel.</p>
  </details>
  <details>
  <summary><h3>B. Kebutuhan Daya Reaktif Magnetisasi dari Jaringan atau Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa generator induksi tetap menyerap VAR meski menyuplai watt ke beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung kapasitas kapasitor eksitasi untuk mode berdiri sendiri (SEIG).</p>
  <h4>Poin bahasan</h4><p>Karena tidak memiliki belitan medan DC, rotor sangkar membutuhkan arus reaktif untuk membentuk fluks celah udara [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_needed = I_m² · X_m (kVAR induktif diserap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem terhubung jaringan, daya reaktif ditarik otomatis dari jala; pada sistem pulau (off-grid), pasang bank kapasitor paralel di terminal stator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator induksi 15 kW di pedesaan memerlukan sekitar 6–8 kVAR kapasitor eksitasi agar mampu membangkitkan tegangan sendiri tanpa jaringan PLN. Latihan: Apa yang terjadi pada tegangan jika kapasitor dilepas saat mode off-grid (tegangan langsung jatuh ke nol).</p>
  <h4>Batas Cakupan</h4><p>Analisis dasar; regulasi tegangan elektronik ELC diringkas di Subbab 15D.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterkaitan antara X_m Bab 5A dan stabilitas tegangan generator.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengoperasikan generator induksi terisolasi tanpa kapasitor eksitasi awal maupun magnetisasi sisa.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Self-Excited Induction Generator (SEIG) pada Beban Off-Grid</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat fluks sisa (remanent magnetism) di inti rotor untuk memulai proses eksitasi diri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa perpotongan kurva magnetisasi inti dengan garis kapasitif untuk menentukan tegangan kerja.</p>
  <h4>Poin bahasan</h4><p>Tegangan bangkit dari fluks sisa rotor yang berputar melintasi bank kapasitor; berhenti naik saat inti besi mencapai titik saturasi magnetik [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_build = titik potong kurva V(I_m) dengan X_c = 1/(ωC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan rotor diputar pada kecepatan nominal dan cek keberadaan magnetisme sisa sebelum mengharapkan tegangan terminal muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila motor sangkar disimpan bertahun-tahun hingga kehilangan magnetisasi sisa, eksitasi singkat baterai 12 V ke stator memulihkan kemampuan SEIG. Latihan: Mengapa tegangan SEIG turun tajam saat beban induktif besar dihubungkan (reaktif beban mencuri arus eksitasi).</p>
  <h4>Batas Cakupan</h4><p>Aplikasi pembangkit daya kecil terpencil; bukan pengganti alternator sinkron utilitas besar.</p>
  <h4>Keterkaitan</h4><p>Sangat populer untuk proyek energi terbarukan mikrohidro skala desa.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan frekuensi SEIG konstan tanpa pengendali beban atau governor turbin.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Mikrohidro dan Turbin Angin Kecepatan Tetap</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan penggunaan motor sangkar standar sebagai generator murah, tangguh, dan minim perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi kebutuhan pengatur beban elektronik (ELC) pada mikrohidro.</p>
  <h4>Poin bahasan</h4><p>Penggunaan motor induksi sangkar sebagai generator memangkas biaya pembelian dan menghilangkan kebutuhan sinkronoskop rumit saat paralel jaringan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_total = P_consumer + P_dump_load = konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang ELC yang mengalihkan kelebihan daya ke beban pemanas air (dump load) saat pemakaian beban listrik desa turun agar frekuensi tetap stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Turbin mikrohidro 10 kW memutar motor sangkar 11 kW; saat rumah mematikan lampu 3 kW, ELC otomatis menyerap 3 kW di ballast load menjaga frekuensi ~50 Hz. Latihan: Sebutkan 1 keuntungan mekanis motor sangkar dibanding alternator sinkron di sungai terpencil (tahan lonjakan dan bebas sikat).</p>
  <h4>Batas Cakupan</h4><p>Membahas sistem skala kecil di bawah 50–100 kW.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata transisi motor ke generator dalam satu mesin yang sama.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan generator induksi langsung ke beban desa yang naik-turun tanpa ballast load.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Overspeed dan Kehilangan Jaringan (Islanding)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pengamanan pemutus sirkuit ketika jaringan listrik utama padam saat turbin berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mencegah risiko tegangan liar dan kerusakan mekanis akibat runaway speed turbin.</p>
  <h4>Poin bahasan</h4><p>Kehilangan beban jaringan secara mendadak membuat turbin tanpa governor berakselerasi melampaui batas mekanis bantalan dan rotor sangkar [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Trip cepat pada over-frequency (lebih dari 52 Hz) dan under/over-voltage.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relai proteksi anti-islanding dan katup penutup air darurat ketika tegangan jala hilang mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Generator mikrohidro 1.500 rpm dapat melaju hingga lebih dari 2.500 rpm dalam hitungan detik bila beban terlepas mendadak tanpa rem atau penutup aliran. Latihan: Sebutkan 2 risiko utama islanding tidak terkendali (kerusakan peralatan dan bahaya sengatan bagi teknisi PLN).</p>
  <h4>Batas Cakupan</h4><p>Prinsip proteksi dasar generator skala kecil.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan operasi 4-kuadran mesin induksi sangkar.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan relai under-voltage sehingga generator tetap menyuplai kabel jaringan yang sedang diperbaiki.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Perbandingan Mode Motor vs Generator Induksi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan persamaan aliran daya, tanda slip, faktor daya, dan arus antara kedua mode kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pembacaan meter listrik pada kedua mode tanpa kebingungan tanda.</p>
  <h4>Poin bahasan</h4><p>Slip positif menyerap watt; slip negatif menghasilkan watt; keduanya tetap menyerap VAR magnetisasi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Motor: s lebih dari 0, P lebih dari 0; Generator: s kurang dari 0, P kurang dari 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau arah daya aktif kW dan sudut fasa arus terhadap tegangan terminal guna memastikan mode operasi aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada meter energi dua arah (bidirectional), transisi dari motor ke generator terlihat dari berubahnya tanda watt dari positif ke negatif sementara kVAR tetap positif. Latihan: Jika P_in berubah tanda menjadi negatif, apakah arus magnetisasi stator ikut berubah arah (tidak, tetap tertinggal/induktif).</p>
  <h4>Batas Cakupan</h4><p>Sintesis konseptual untuk memantapkan pemahaman model Steinmetz.</p>
  <h4>Keterkaitan</h4><p>Menutup bab konversi energi dua arah sebelum pengujian diagnostik Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira arah daya reaktif ikut berbalik saat motor bertransisi menjadi generator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Laboratorium, Diagnostik, dan Pemeliharaan Prediktif</h2></summary>
<p><strong>Catatan:</strong> Menyediakan panduan pemeriksaan isolasi megger, indeks polarisasi, analisis getaran, serta deteksi batang rotor retak (MCSA).</p>
  <details>
  <summary><h3>A. Pengujian Tahanan Isolasi (IR) dan Indeks Polarisasi (PI)</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan kelembaban dan penuaan isolasi belitan stator dengan megger 500–1.000 V DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rasio PI = R_10min / R_1min untuk menentukan kesiapan pengoperasian motor.</p>
  <h4>Poin bahasan</h4><p>Uji megger motor tegangan rendah 400 V memakai 500 V DC (standar IEEE 43); nilai PI minimal 2,0 menandakan isolasi kering dan baik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>PI = R_isolasi(10 menit) / R_isolasi(1 menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lepas seluruh kabel VFD/kapasitor; ukur tahanan isolasi tiap fasa ke ground pada menit ke-1 dan menit ke-10; koreksi ke suhu 40 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil ukur R_1min = 80 MΩ dan R_10min = 200 MΩ memberi PI = 2,5 (kondisi baik dan kering siap jalan). Latihan: Jika R_1min = 15 MΩ dan R_10min = 18 MΩ, hitung PI (hasil: 1,2 — belitan lembab/kotor, wajib dikeringkan!).</p>
  <h4>Batas Cakupan</h4><p>Khusus belitan stator motor; jangan menguji megger dengan modul elektronik VFD masih tersambung.</p>
  <h4>Keterkaitan</h4><p>Langkah wajib pasca-penyimpanan lama atau banjir sebelum menyalakan motor.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji megger 1.000 V saat kabel kontrol/VFD masih menempel di terminal motor.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Spektrum Arus Motor (MCSA) untuk Deteksi Batang Retak</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pita samping (sideband) frekuensi slip di sekitar 50 Hz guna mendeteksi kerusakan sangkar tanpa membongkar motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung lokasi frekuensi sideband f_b = (1 ± 2s)·f untuk diagnosa rotor.</p>
  <h4>Poin bahasan</h4><p>Batang sangkar yang retak atau putus menciptakan asimetri medan magnet yang memodulasi arus stator pada pita samping ±2·s·f [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>f_sideband = (1 ± 2s) · f (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam arus stator berbeban penuh memakai clamp meter CT resolusi tinggi dan FFT; periksa lonjakan amplitudo di pita samping (1-2s)f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 50 Hz berbeban penuh dengan slip 3% (s = 0,03) akan menunjukkan puncak sideband batang retak pada 47 Hz dan 53 Hz. Latihan: Hitung lokasi pita samping untuk f = 50 Hz dan s = 0,02 (hasil: 48 Hz dan 52 Hz).</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan beban minimal 70%–80% agar arus rotor cukup kuat menampakkan sinyal.</p>
  <h4>Keterkaitan</h4><p>Metode diagnostik non-intrusif modern bagi motor kritis berdaya besar.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji MCSA dalam kondisi motor tanpa beban (puncak sideband tenggelam dalam derau).</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Getaran dan Kerusakan Bantalan Bola</h3></summary>
  <p><strong>Catatan:</strong> Membedakan spektrum getaran ketidakseimbangan poros, ketidaklurusan (misalignment), dan cacat bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membaca amplitudo kecepatan getaran RMS (mm/s) sesuai ambang standar ISO 10816/20816.</p>
  <h4>Poin bahasan</h4><p>Ketidakseimbangan dominan di 1× RPM; misalignment di 2× RPM; cacat bantalan bola memicu frekuensi tinggi tak harmonik (BPFO/BPFI) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>f_rot = RPM / 60 (Hz); evaluasi mm/s RMS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang akselerometer di arah horizontal, vertikal, dan aksial pada rumah bantalan; bandingkan nilai RMS dengan zona sehat standar ISO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 1.500 rpm (25 Hz) dengan lonjakan tajam di 50 Hz (2× RPM) arah aksial menandakan kopling kurang sejajar (misalignment). Latihan: Ubah putaran 3.000 rpm ke frekuensi fundamental getaran dalam Hz (hasil: 50 Hz).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi gejala getaran dasar lapangan.</p>
  <h4>Keterkaitan</h4><p>Pelengkap analisis arus listrik untuk pemeliharaan prediktif terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengukur getaran hanya pada casing plastik kipas bukan pada duduk bantalan besi pejal.</p>
  </details>
  <details>
  <summary><h3>D. Termografi Inframerah pada Terminal, Kabel, dan Rumah Motor</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi sambungan baut kendor, beban tidak seimbang, dan titik panas inti secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memindai perbedaan suhu (ΔT) antara ketiga fasa terminal kotak sambung.</p>
  <h4>Poin bahasan</h4><p>Koneksi terminal longgar menaikkan resistansi kontak I²R yang terlihat terang sebagai hotspot pada kamera termal tanpa mematikan produksi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT lebih dari 15 °C antar-fasa → jadwal perbaikan segera.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai boks terminal, kabel utama, dan sirip pendingin saat beban stabil; bandingkan warna suhu antar-fasa L1–L2–L3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terminal fasa L2 yang terbaca 82 °C sementara L1 dan L3 berada di 45 °C (ΔT = 37 °C) mengindikasikan baut sepatu kabel kendur atau korosi. Latihan: Mengapa pembacaan suhu cat kilap aluminium mentah perlu dikoreksi emisivitas (emisivitas rendah memantulkan radiasi sekitar).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran permukaan luar; tidak melihat langsung suhu belitan terdalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji resistansi termal Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Menilai kondisi sehat motor hanya dari suhu rangka tanpa membandingkan perbedaan suhu antar-kabel.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal Pemeliharaan Preventif dan Pelumasan Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist berkala harian, bulanan, dan tahunan serta batas pengisian gemuk (grease).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghindari kerusakan bantalan akibat pelumasan berlebih (over-greasing).</p>
  <h4>Poin bahasan</h4><p>Over-greasing menaikkan gesekan fluida internal, suhu bantalan, serta berisiko merusak segel dan bocor mengotori belitan stator [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Isi gemuk sekitar 1/3 hingga 1/2 volume rongga bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bersihkan nipple pelumas sebelum memompa; gunakan jenis gemuk sesuai rekomendasi pabrik (jangan mencampur basis sabun berbeda); jalankan katup buang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 4-kutub 1.500 rpm yang bekerja kontinu biasanya membutuhkan pelumasan ulang tiap 4.000–8.000 jam sesuai ukuran bantalan dan suhu. Latihan: Sebutkan 2 risiko memompa gemuk berlebihan ke dalam bantalan bola (overheating dan kebocoran ke belitan).</p>
  <h4>Batas Cakupan</h4><p>Panduan pemeliharaan mekanis dasar motor induksi industri.</p>
  <h4>Keterkaitan</h4><p>Menjaga umur pakai tinggi konstruksi kokoh rotor sangkar.</p>
  <h4>Kesalahan umum</h4><p>Mencampur dua jenis gemuk berbeda basis pengental tanpa membersihkan sisa gemuk lama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Audit Energi, Efisiensi Beban Parsial, dan Ekonomi Operasi</h2></summary>
<p><strong>Catatan:</strong> Membahas estimasi faktor beban, kurva efisiensi beban parsial, kalkulasi biaya listrik kWh, serta analisis ROI VFD.</p>
  <details>
  <summary><h3>A. Karakteristik Efisiensi pada Beban Parsial (25%–100%)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan efisiensi dan anjloknya faktor daya ketika motor terlalu besar (oversized).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghindari kebiasaan memilih daya motor jauh di atas kebutuhan beban aktual.</p>
  <h4>Poin bahasan</h4><p>Motor induksi efisien tinggi pada beban 60%–100% [S1]; di bawah 40% beban, rugi tetap inti dan gesekan mendominasi sehingga efisiensi dan cos φ jatuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Oversizing factor lebih dari 2 → efisiensi dan PF anjlok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur daya aktual beban menggunakan power analyzer; bandingkan terhadap P_out nominal pelat nama untuk mengetahui persen pembebanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 37 kW yang hanya menarik beban 7 kW (19% load) bekerja jauh di luar titik efisiensi puncak dengan faktor daya dapat turun di bawah 0,45. Latihan: Berapa persen beban optimal untuk efisiensi terbaik motor industri umumnya (75%–85%).</p>
  <h4>Batas Cakupan</h4><p>Hanya motor kecepatan tetap; analisis VFD ada di Subbab 17D.</p>
  <h4>Keterkaitan</h4><p>Mendasari rekomendasi penggantian motor (right-sizing) pada pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan margin keamanan daya 2× lipat pada setiap pembelian motor baru.</p>
  </details>
  <details>
  <summary><h3>B. Metode Estimasi Faktor Beban Berbasis Slip dan Arus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung persentase beban motor yang sedang berjalan tanpa memasang wattmeter rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menggunakan rasio slip aktual terhadap slip pelat nama untuk estimasi cepat.</p>
  <h4>Poin bahasan</h4><p>Pada rentang normal, torsi dan daya mekanis mendekati proporsional terhadap slip s [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Load_factor ≈ s_ukur / s_rated = (n_s - n_ukur) / (n_s - n_rated).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur putaran poros n_ukur dan frekuensi aktual jala; hitung rasio slip terhadap data pelat nama untuk menaksir persen beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 4-kutub 50 Hz (n_rated = 1.450 rpm → s_rated = 50 rpm) yang berputar 1.475 rpm (slip 25 rpm) diperkirakan berbeban 50%. Latihan: Taksir faktor beban jika n_ukur = 1.460 rpm pada motor yang sama (hasil: 80%).</p>
  <h4>Batas Cakupan</h4><p>Kurang akurat di bawah beban 25% karena pengaruh tegangan suplai dan rugi tanpa beban.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teknik pengukuran slip Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan rasio arus terukur terhadap arus nominal selalu linier sama dengan persen beban (keliru di beban ringan karena arus magnetisasi).</p>
  </details>
  <details>
  <summary><h3>C. Kalkulasi Biaya Listrik Tahunan dan Konsep Life-Cycle Cost</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa biaya energi listrik jauh melampaui harga beli awal motor selama umur pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun perbandingan biaya total kepemilikan (TCO) selama 10 tahun operasi.</p>
  <h4>Poin bahasan</h4><p>Sepanjang umur operasional 10–15 tahun, lebih dari 95% biaya total motor berasal dari listrik, bukan harga beli awal (kurang dari 3%) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya_kWh/thn = (P_out / η) × Load × Jam_operasi × Tarif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung konsumsi energi tahunan dua kandidat motor (IE1 vs IE4); kalikan tarif listrik per kWh untuk melihat periode balik modal (payback).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 22 kW berjalan 6.000 jam/tahun dengan tarif Rp1.500/kWh menghabiskan biaya listrik lebih dari Rp210 juta per tahun, jauh di atas harga belinya. Latihan: Hitung selisih biaya listrik tahunan jika η naik dari 89% ke 93% (hemat ~Rp9,5 juta/tahun).</p>
  <h4>Batas Cakupan</h4><p>Analisis finansial sederhana tanpa memperhitungkan inflasi tarif atau nilai diskon.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan pengadaan kelas IE3/IE4 Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Memutuskan mengganti atau membeli motor hanya berdasarkan selisih harga awal Rp1–2 juta.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Payback Pemasangan VFD pada Beban Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengembalian investasi (ROI) penggantian katup throttle pompa menjadi VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan hukum afinitas kubik untuk menentukan lamanya waktu balik modal.</p>
  <h4>Poin bahasan</h4><p>VFD memberikan penghematan masif pada pompa/kipas berbeban berubah-ubah [S1]; hukum kubik memangkas daya drastis saat debit turun sedikit.</p>
  <h4>Definisi &amp; notasi</h4><p>Payback (tahun) = Harga_VFD / Penghematan_Biaya_Tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun profil jam operasi per persentase debit (mis. 100%, 80%, 60%); hitung kWh terhemat dibanding katup tetap; bagi biaya investasi VFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kipas 45 kW yang diturunkan rata-rata ke 80% putaran menghemat hampir 49% energi (~22 kW); pada tarif industri, investasi VFD umumnya kembali dalam 1–2 tahun. Latihan: Jika biaya VFD Rp60 juta dan hemat Rp40 juta/tahun, berapa payback-nya (1,5 tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguntungkan untuk pompa yang selalu bekerja 100% kapasitas penuh tanpa variasi debit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hukum afinitas Bab 8F ke studi bisnis nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ROI VFD memakai penghematan kubik padahal sistem memiliki head statik tinggi (hemat jauh lebih kecil).</p>
  </details>
  <details>
  <summary><h3>E. Strategi Rewinding vs Penggantian Motor Baru Kelas IE3</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan motor rusak lebih ekonomis digulung ulang vs dibeli baru berstandar IE3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memakai ambang daya dan penurunan efisiensi rewinding untuk mengambil keputusan.</p>
  <h4>Poin bahasan</h4><p>Rewinding yang kurang hati-hati memanaskan inti besi berlebih dan menurunkan efisiensi 1%–3% [S2]; untuk motor kecil di bawah 15 kW, beli baru umumnya lebih untung.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan umum: kurang dari 15 kW ganti baru; lebih dari 15 kW evaluasi kualitas rewinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya rewinding plus rugi efisiensi ekstra per tahun terhadap harga unit IE3 baru beserta masa pakai tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 7,5 kW terbakar yang digulung ulang seharga 60% harga motor IE3 baru dengan penurunan efisiensi 2% biasanya rugi secara TCO dalam kurang dari 2 tahun. Latihan: Sebutkan 1 cara mencegah kerusakan laminasi saat rewinding (batasi suhu oven pembersih isolasi di bawah 370 °C).</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis industri umum; mempertimbangkan ketersediaan stok lokal.</p>
  <h4>Keterkaitan</h4><p>Menyintesis pengetahuan efisiensi Bab 11 dan ekonomi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penggulungan ulang berulang kali pada motor tua berdaya kecil tanpa evaluasi rugi inti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Motor Induksi Satu-Fasa dan Konversi Terbatas dari Sangkar Tiga-Fasa</h2></summary>
<p><strong>Catatan:</strong> Menguraikan teori medan putar ganda pada motor satu-fasa serta aplikasi kapasitor start/run di rumah tangga.</p>
  <details>
  <summary><h3>A. Teori Medan Putar Ganda (Double Revolving Field Theory)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa satu belitan stator satu-fasa tidak mampu membangkitkan torsi start sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguraikan medan bolak-balik menjadi dua medan putar berlawanan arah sama besar.</p>
  <h4>Poin bahasan</h4><p>Medan pulsasi stator tunggal terpecah menjadi dua komponen ½Φ_m maju dan ½Φ_m mundur; pada diam (s = 1) torsi keduanya tepat saling meniadakan (nol) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>s_forward = s; s_backward = 2 - s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih torsi maju (T_f) dikurangi torsi mundur (T_b); buktikan T_net = 0 saat n = 0 tetapi bernilai positif begitu poros didorong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat poros motor satu-fasa diputar sedikit oleh tangan atau belitan bantu hingga 200 rpm, torsi maju langsung mendominasi dan motor berakselerasi mandiri. Latihan: Hitung nilai slip mundur bila slip maju s = 0,04 (hasil: 1,96).</p>
  <h4>Batas Cakupan</h4><p>Penjelasan prinsip tambahan untuk melengkapi pemahaman motor sangkar rumah tangga.</p>
  <h4>Keterkaitan</h4><p>Pembanding terhadap RMF tiga-fasa alami Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengira motor induksi satu-fasa bisa langsung berputar hanya dengan satu kumparan utama tanpa belitan bantu.</p>
  </details>
  <details>
  <summary><h3>B. Split-Phase, Capacitor-Start, dan Capacitor-Run (PSC)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penambahan pergeseran fasa arus lewat belitan bantu resistif atau kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali alasan motor kapasitor-start memiliki torsi awal paling besar.</p>
  <h4>Poin bahasan</h4><p>Belitan bantu digeser 90° ruang; penambahan kapasitor seri menggeser fasa arus mendekati 90° listrik untuk meniru medan putar dua-fasa sementara [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut arus I_main vs I_aux ≈ 30° (split-phase) vs ~80–90° (capacitor-start).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa diagram koneksi sakelar sentrifugal yang memutus belitan bantu saat kecepatan mencapai 75%–80% nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor kompresor kulkas/AC memakai kapasitor-start untuk menghasilkan torsi awal tinggi 250%–350% lalu memutusnya setelah berputar. Latihan: Mengapa sakelar sentrifugal macet tertutup cepat membakar belitan bantu (kawat bantu tipis tak tahan arus kontinu).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada motor daya kecil di bawah 2–3 kW.</p>
  <h4>Keterkaitan</h4><p>Terkait aplikasi HVAC dan pompa rumah tangga.</p>
  <h4>Kesalahan umum</h4><p>Mengganti kapasitor run kontinu dengan kapasitor start elektrolit yang meledak bila terpasang terus.</p>
  </details>
  <details>
  <summary><h3>C. Shaded-Pole Motor pada Kipas Pendingin Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cincin tembaga pendek (shading ring) di sebagian kutub stator untuk menciptakan fluks tunda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai keuntungan konstruksi ultra-murah terhadap keterbatasan torsi dan efisiensi.</p>
  <h4>Poin bahasan</h4><p>Arus induksi di cincin tembaga menunda fasa fluks di bagian kutub tertutup sehingga membentuk pergeseran medan sederhana tanpa sakelar atau kapasitor [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi tipikal: 15%–35%; torsi start rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan arah putaran dari sisi kutub tak tertutup menuju sisi kutub bercincin tembaga (tidak dapat dibalik secara elektrik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kipas pendingin panel elektronik dan exhaust fan kecil memakai shaded-pole karena murah, bebas sikat, dan tidak membutuhkan perawatan. Latihan: Sebutkan 1 kelemahan shaded-pole sehingga tak cocok untuk pompa (torsi start dan efisiensi sangat rendah).</p>
  <h4>Batas Cakupan</h4><p>Khusus aplikasi daya fraksional sangat kecil (di bawah 50 W).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keluarga kecil motor sangkar satu-fasa.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membalik arah putaran kipas shaded-pole hanya dengan menukar kabel L dan N.</p>
  </details>
  <details>
  <summary><h3>D. Menjalankan Motor Tiga-Fasa di Jaringan Satu-Fasa (Steinmetz Cap)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai kapasitor geser fasa darurat untuk mengoperasikan motor tiga-fasa kecil di rumah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai penurunan daya (derating ~70%–80%) pada konfigurasi Steinmetz darurat.</p>
  <h4>Poin bahasan</h4><p>Kapasitor terhubung antara fasa tak terpakai dan salah satu jalur jala menciptakan fasa semu ketiga; torsi start turun tajam dan hanya layak bagi beban ringan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>C ≈ 50–70 µF per kW (pada 230 V, 50 Hz, koneksi Δ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan motor berlabel 230 V Δ / 400 V Y; hubungkan segitiga lalu pasang kapasitor AC film kontinu bertegangan minimal 400–450 V AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 1,5 kW 230 V Δ yang dijalankan darurat di rumah memerlukan kapasitor ~75–100 µF dengan daya keluaran aman turun menjadi ~1,0 kW. Latihan: Sebutkan alternatif jauh lebih baik dibanding kapasitor Steinmetz (VFD input 1-fasa output 3-fasa).</p>
  <h4>Batas Cakupan</h4><p>Solusi darurat daya kecil (maksimal 2,2 kW); bukan rekomendasi permanen industri.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pengetahuan koneksi delta dan faktor daya.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor berdaya besar memakai kapasitor Steinmetz lalu membebani hingga arus nominal tiga-fasa penuh.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Motor Tiga-Fasa vs Satu-Fasa Sangkar</h3></summary>
  <p><strong>Catatan:</strong> Menimbang torsi awal, riak torsi, efisiensi, ukuran fisik, dan batas daya praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memutuskan kapan wajib memasang suplai tiga-fasa di fasilitas kerja.</p>
  <h4>Poin bahasan</h4><p>Motor tiga-fasa jauh lebih halus, lebih ringan per kW, lebih efisien, dan memiliki torsi start alami tanpa kapasitor atau sakelar sentrifugal [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas praktis 1-fasa: maksimal 2,2 kW (rumah tangga/bengkel kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya tambahan penarikan daya tiga-fasa terhadap penghematan keandalan dan efisiensi motor untuk beban di atas 2–3 kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin kompresor bengkel 3 kW tiga-fasa memiliki arus lebih rendah, ukuran lebih ringkas, dan bebas risiko gagal start akibat kapasitor kering. Latihan: Mengapa motor tiga-fasa hampir selalu dipilih untuk semua peralatan industri di atas 3 kW.</p>
  <h4>Batas Cakupan</h4><p>Penutup perbandingan fasa sebelum standar keselamatan dan aplikasi khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan rumah tangga dengan standar industri Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pemakaian motor satu-fasa 5 kW yang memicu kedip tegangan hebat setiap kali start.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Standar Keselamatan Kerja, Area Berbahaya, dan Pemasangan Mekanis</h2></summary>
<p><strong>Catatan:</strong> Membahas prosedur LOTO, pembumian rangka motor, keselarasan kopling poros, dan pertimbangan dasar area berbahaya.</p>
  <details>
  <summary><h3>A. Prosedur Lockout-Tagout (LOTO) dan Pengaman Terminal</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan urutan aman pemutusan energi listrik sebelum inspeksi atau pemeliharaan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan verifikasi nol tegangan agar terhindar dari start mendadak dan sengatan listrik.</p>
  <h4>Poin bahasan</h4><p>Keselamatan kerja kelistrikan mewajibkan isolasi sumber daya, pemasangan gembok LOTO, pengosongan kapasitor VFD, dan pengujian bebas tegangan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO wajib sebelum membuka boks terminal atau kopling poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matikan MCCB/isolator, gembok dengan kunci pribadi, tunggu 5–10 menit bila terhubung VFD, lalu ukur tegangan antar-fasa dan ke tanah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemeliharaan konveyor pabrik, kunci LOTO memastikan operator di ruang kontrol tidak dapat menyalakan motor saat teknisi sedang menyetel kopling. Latihan: Mengapa perlu menunggu beberapa menit sebelum menyentuh kabel motor dari VFD (kapasitor bus DC masih bermuatan tinggi).</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan umum; standar spesifik mengikuti regulasi K3/PUIL setempat.</p>
  <h4>Keterkaitan</h4><p>Melindungi seluruh pekerjaan pengujian Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan tombol Stop hijau/merah di panel lokal tanpa memutus isolator dan memasang gembok.</p>
  </details>
  <details>
  <summary><h3>B. Pembumian Rangka (Grounding) dan Proteksi Arus Bocor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan terminal pembumian bodi motor ke sistem PE untuk mencegah tegangan sentuh berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan resistansi jalur pentanahan cukup rendah agar pemutus cepat bekerja saat gangguan bodi.</p>
  <h4>Poin bahasan</h4><p>Kegagalan isolasi stator terhadap bodi besi menciptakan potensi sengatan fatal jika rangka tidak dibumikan dengan konduktor PE berukuran memadai [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>R_PE kontinu rendah; sekrup ground terkunci kencang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang kabel kuning-hijau dari terminal ground kotak sambung ke busbar PE panel; tambahkan bonding strap bila duduk di atas dudukan karet anti-getar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor pompa yang terpasang di atas mounting karet getar tetap wajib disambung kabel PE agar saat lilitan bocor ke rangka, MCB langsung trip. Latihan: Jelaskan bahaya memakai rangka pipa besi berkarat sebagai pengganti kabel pembumian khusus.</p>
  <h4>Batas Cakupan</h4><p>Pentanahan pelindung peralatan; desain grid pembumian gardu di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terkait keselamatan pengoperasian di area basah/lembab.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sambungan jumper pembumian eksternal setelah mengecat ulang kaki rangka motor.</p>
  </details>
  <details>
  <summary><h3>C. Penyelarasan Poros (Shaft Alignment) dan Ketegangan Sabuk</h3></summary>
  <p><strong>Catatan:</strong> Menekan gaya radial/aksial berlebih pada bantalan melalui penyetelan kopling presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali batas toleransi offset paralel dan sudut (angular) memakai laser/dial indicator.</p>
  <h4>Poin bahasan</h4><p>Misalignment poros mempercepat keausan bantalan, memicu panas, getaran 2× RPM, dan boros energi akibat gesekan tambahan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Offset paralel ideal maksimal  0,05 mm; sudut maksimal  0,05 mm/100 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dial indicator atau alat laser alignment; tambahkan shim baja tahan karat presisi di bawah kaki motor hingga nilai horizontal/vertikal masuk toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengencangan baut kaki tanpa memeriksa kaki pincang (soft foot) melengkungkan rangka stator dan menaikkan getaran bantalan drastis. Latihan: Sebutkan 1 akibat menarik sabuk V-belt terlalu kencang pada puli motor (beban radial berlebih mematahkan bantalan atau poros).</p>
  <h4>Batas Cakupan</h4><p>Panduan mekanis dasar perakitan motor di lapangan.</p>
  <h4>Keterkaitan</h4><p>Mencegah gejala getaran yang didiagnosis pada Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menyelaraskan kopling poros hanya menggunakan penggaris besi datar untuk motor berkecepatan tinggi 3.000 rpm.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Dasar Area Berbahaya (Gas/Debu Mudah Terbakar)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konsep motor tahan ledakan (Ex d) dan keamanan meningkat (Ex e) untuk pabrik migas/kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami larangan penggunaan motor standar biasa di zona gas atau debu mudah menyala.</p>
  <h4>Poin bahasan</h4><p>Percikan listrik atau suhu permukaan panas motor biasa dapat menyulut gas/debu eksplosif; motor bersertifikasi Ex dirancang menahan atau mencegah penyalaan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ex d: Flameproof; Ex e: Increased Safety; Zona 0/1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan sertifikat zona berbahaya area pabrik terhadap kelas suhu (T1–T6) dan kelompok gas (IIA/IIB/IIC) pada pelat nama motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang pompa bensin atau gudang tepung memerlukan motor bersertifikat Ex d agar ledakan internal kecil tidak merambat keluar memicu kebakaran ruang. Latihan: Apakah motor IP65 standar aman dipakai di zona gas mudah meledak (tidak — IP hanya tahan debu/air, bukan ledakan).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan prinsip klasifikasi; sertifikasi detail mengacu standar IEC 60079.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan kode proteksi fisik IP di Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penandaan IP55/IP65 berarti motor otomatis aman dipasang di area berbahaya gas.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pemeriksaan Pra-Komisioning (Pre-Commissioning Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan verifikasi mekanis, listrik, arah putar, dan pengaman sebelum start perdana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjalankan urutan uji aman untuk memastikan motor baru siap bekerja tanpa masalah.</p>
  <h4>Poin bahasan</h4><p>Langkah standar mencakup cek putaran poros bebas dengan tangan, uji IR/PI, torsi baut terminal, cek grounding, penyetelan TOR, dan tes arah putar tanpa beban [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>8 langkah wajib sebelum pengoperasian berbeban penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai awal tegangan, arus tanpa beban, suhu, dan getaran sebagai data dasar (baseline) bagi pemeliharaan prediktif masa depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selalu uji arah putar sesaat (bump test) tanpa beban kopling terlebih dahulu agar pompa atau kompresor tidak rusak akibat terputar mundur. Latihan: Sebutkan 3 data baseline paling penting untuk dicatat saat hari pertama komisioning (arus tanpa beban, getaran RMS, dan suhu bantalan/IR).</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa umum industri untuk motor sangkar 400 V.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan praktis penutup instalasi sebelum proyek sintesis Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghidupkan motor baru berbeban penuh tanpa melepas kopling untuk tes arah putaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Desain, Pemecahan Masalah, dan Sintesis Penutup</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh materi motor sangkar dalam dua studi kasus rekayasa menyeluruh dan matriks keputusan sistem.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Perhitungan Lengkap Motor Pompa Industri 30 kW</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan pembacaan pelat nama, rangkaian ekuivalen, torsi, arus start, ukuran kabel, dan proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjalankan alur lengkap dari spesifikasi fluida hingga spesifikasi panel kontrol motor.</p>
  <h4>Poin bahasan</h4><p>Memadukan konsep slip (Bab 3), aliran daya (Bab 6), pemilihan soft starter (Bab 7), ukuran kabel/TOR (Bab 12), dan efisiensi IE3 (Bab 11) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Target: P_out = 30 kW, 400 V, 50 Hz, 4-kutub, IE3 (93,6%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus nominal, tentukan arus start tereduksi (3,5×), pilih kontaktor AC-3 dan penampang kabel, serta verifikasi efisiensi dan penghematan tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 30 kW, η = 0,936, cos φ = 0,86, diperoleh I_rated = 53,9 A; memakai kabel Cu 25 mm², kontaktor AC-3 65 A, dan soft starter bypass. Latihan: Hitung torsi nominal poros bila kecepatan penuh 1.470 rpm (hasil: 194,9 N·m).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus tingkat sistem kelistrikan; perhitungan hidrolik pipa di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyintesis perhitungan inti Bab 1 hingga Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran kontaktor dan kabel hanya dari daya output mekanis tanpa membagi efisiensi dan cos φ.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Retrofit Kipas Cooling Tower dengan VFD</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi penghematan energi hukum afinitas, kebutuhan filter dv/dt, dan mitigasi pendinginan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang transisi aman dari starter DOL menuju kendali frekuensi variabel hemat energi.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan hukum afinitas kubik (Bab 8F), derating pendinginan (Bab 8D), panjang kabel (Bab 8E), dan payback ROI (Bab 17D) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Target: Kipas 45 kW, variasi putaran 60%–100%, kabel 45 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung profil penghematan kWh tahunan; tentukan batas frekuensi minimum aman (mis. 25 Hz); pasang reaktor keluaran untuk melindungi isolasi kabel 45 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penurunan putaran kipas ke 75% selama malam hari memangkas daya menjadi 42,2% dari nominal sehingga payback VFD tercapai dalam 1,4 tahun. Latihan: Sebutkan 2 perlindungan wajib jika motor lama bukan tipe inverter-duty (reaktor/filter dv/dt dan PTC suhu).</p>
  <h4>Batas Cakupan</h4><p>Analisis rekayasa dan finansial tingkat ringkas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknologi VFD Bab 8 dengan audit energi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pemasangan reaktor keluaran pada kabel motor panjang yang memicu tembus isolasi.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Cepat Troubleshooting Gejala Utama Motor Sangkar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pemetaan gejala (gagal start, dengung, trip cepat, panas berlebih) ke akar masalah dan solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengisolasi kerusakan kelistrikan vs mekanis secara terstruktur di lapangan.</p>
  <h4>Poin bahasan</h4><p>Gejala gagal start → hilang fasa/tegangan rendah/TOR trip; panas berlebih → beban lebih/kipas buntu/ketidakseimbangan tegangan; getaran → misalignment/batang retak [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Alur: Gejala → Ukur V/I/R/Getaran → Akar Masalah → Tindakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemeriksaan termudah dan teraman terlebih dahulu (tegangan bus, kesetimbangan arus 3-fasa, kondisi mekanis poros) sebelum membongkar motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor berdengung keras tanpa berputar dengan arus melonjak tinggi pada 2 fasa saja langsung mengarah pada kondisi hilang fasa (single-phasing). Latihan: Sebutkan 2 kemungkinan penyebab motor tetap panas meski arus terukur normal (sirip kotor/kipas rusak atau suhu ruang lebih dari 45 °C).</p>
  <h4>Batas Cakupan</h4><p>Panduan diagnosis tingkat pemeliharaan harian.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh metode uji Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti motor baru ketika sumber masalah sebenarnya adalah satu fasa MCB yang kendor.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Keputusan Akhir: Sangkar vs SynRM vs Motor Khusus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi, biaya, kemudahan kontrol, dan ketersediaan suku cadang lintas rumpun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan pilihan teknologi motor selaras dengan prioritas operasional jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Rotor sangkar tetap menjadi tulang punggung 90% industri berkat keandalan dan harga terbaik [S2]; SynRM unggul pada efisiensi bebas magnet [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria: biaya awal, TCO listrik, kebutuhan start, kontrol kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau apakah beban membutuhkan operasi kontinu hemat energi (IE4/SynRM+VFD) atau penggerak tangguh sederhana (IE3 sangkar DOL/soft starter).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pompa air darurat yang hanya menyala 50 jam/tahun, motor sangkar IE2/IE3 sederhana jauh lebih ekonomis dibanding investasi SynRM+VFD. Latihan: Kapan motor sangkar tidak lagi memadai dan membutuhkan kandidat buku baru slip-ring (saat beban butuh torsi start ekstrem dengan arus sangat kecil dan pengatur resistor rotor luar).</p>
  <h4>Batas Cakupan</h4><p>Mengukuhkan batas cakupan terhadap motor slip-ring (kandidat buku baru).</p>
  <h4>Keterkaitan</h4><p>Menjembatani kembali menuju buku-buku lanjutan di rumpun Motor dan Generator Induksi.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan teknologi terbaru berbiaya tinggi untuk aplikasi intermiten berjam kerja sangat rendah.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kompetensi Akhir dan Jembatan ke Buku 23</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan checklist verifikasi penguasaan konsep inti rotor sangkar serta arah studi lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi kesiapan teknis sebelum melanjutkan ke pemodelan lanjutan dan desain motor induksi.</p>
  <h4>Poin bahasan</h4><p>Checklist meliputi RMF, slip, rangkaian Steinmetz, torsi-slip, starting, VFD, SynRM dasar, proteksi, MCSA, dan audit energi [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>10 kompetensi inti prinsip motor induksi rotor sangkar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pemahaman diri dengan mengerjakan kembali satu hitungan utuh dari Bab 5 (Steinmetz), Bab 6 (torsi), Bab 8 (V/f), dan Bab 17 (payback VFD).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insinyur yang menguasai seluruh 10 kompetensi mampu membaca pelat nama, memodelkan performa, memilih starter/proteksi aman, dan mendiagnosis gangguan dasar di pabrik. Latihan: Sebutkan topik yang sengaja dikecualikan untuk buku baru tersendiri (motor induksi slip-ring / wound-rotor).</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 22 pada rumpun Motor dan Generator Induksi.</p>
  <h4>Keterkaitan</h4><p>Membuka transisi menuju Blueprint Buku 23.md pada estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi keamanan kelistrikan (LOTO, PE, isolasi) saat menerapkan teori ke praktik pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Sumber Acuan Utama</h2></summary>
<ul>
<li><strong>[S1]</strong> IEEE Technology Navigator. <em>Induction Motor: Construction, Slip, Equivalent Circuit, Starting, and Efficiency Classes IE1–IE4</em>. Technical Overview. <a href="https://technav.ieee.org/topic/induction-motor/">https://technav.ieee.org/topic/induction-motor/</a></li>
<li><strong>[S2]</strong> NIT Educational Reference. <em>Chapter 34: Three-Phase Induction Motor — Squirrel-Cage Rotor, Skewing, Torque-Slip, and Starting</em>. Textbook Chapter. <a href="https://nit-edu.org/wp-content/uploads/2021/09/Ch-34-Induction-motor.pdf">https://nit-edu.org/wp-content/uploads/2021/09/Ch-34-Induction-motor.pdf</a></li>
<li><strong>[S3]</strong> IEEE Conference Archive (FTN UNS). <em>Induction, Permanent Magnet or Synchronous Reluctance Motor: Comparison and Line-Started Reluctance Motors</em>. Technical Paper. <a href="https://ieee.ftn.uns.ac.rs/jch-ns/arch_2001/7.PDF">https://ieee.ftn.uns.ac.rs/jch-ns/arch_2001/7.PDF</a></li>
</ul>
</details>