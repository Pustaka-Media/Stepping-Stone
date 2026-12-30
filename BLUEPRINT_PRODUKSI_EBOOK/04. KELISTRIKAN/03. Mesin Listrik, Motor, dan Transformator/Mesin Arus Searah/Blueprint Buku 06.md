<h1>Penggunaan Mesin DC: Katrol, Derek, dan Industri</h1>

<p><strong>Bidang:</strong> 04. KELISTRIKAN &mdash; <strong>Cabang:</strong> 03. Mesin Listrik, Motor, dan Transformator &mdash; <strong>Rumpun:</strong> Mesin Arus Searah &mdash; <strong>Buku:</strong> 06 (No. 99)</p>
<p><strong>Ringkasan Cakupan:</strong> Blueprint ini merancang buku terapan tingkat menengah-lanjut mengenai pemilihan, perancangan sistem penggerak, proteksi, instalasi, komisioning, pemeliharaan, keselamatan kerja, dan evaluasi modernisasi mesin arus searah (DC) pada aplikasi industri nyata: katrol (hoist), derek jembatan dan pelabuhan (crane), lift, rolling mill, konveyor, ekstruder, penggulung (winder), mesin kertas/cetak, traksi listrik, forklift baterai, hingga sistem generator uji dan eksiter DC.</p>

<p><strong>Batas Antar-Buku Rumpun:</strong> Prinsip dasar konstruksi dan komutasi mesin DC dibahas pada Buku 01&ndash;04, sedangkan teori khusus motor penguat terpisah dan magnet permanen (PMDC) dibahas pada Buku 05. Buku 06 berfokus penuh pada aplikasi industri, siklus kerja IEC 60034-1, koordinasi pengereman 4-kuadran, instalasi lapangan, keselamatan, serta analisis biaya siklus hidup.</p>

<h2>Sumber Acuan Utama</h2>
<ul>
  <li><strong>[S1]</strong> Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (5th ed.). McGraw-Hill. <a href="https://elcom-team.com/Subjects/%D8%A2%D9%84%D8%A7%D8%AA%20%D9%83%D9%87%D8%B1%D8%A8%D8%A7%D8%A6%D9%8A%D8%A9%201/%D8%A7%D9%84%D9%83%D8%AA%D8%A8%20%D9%88%20%D8%A7%D9%84%D8%AD%D9%84%D9%88%D9%84/machine-book-(5th-ed)-compressed.pdf">PDF</a></li>
  <li><strong>[S2]</strong> Fitzgerald, A. E., Kingsley, C. Jr., &amp; Umans, S. D. (2003). <em>Electric Machinery</em> (6th ed., International Edition, ISBN 0-07-112193-5). McGraw-Hill. <a href="https://uodiyala.edu.iq/uploads/PDF%20ELIBRARY%20UODIYALA/EL99/Electric%20Machinery.pdf">PDF</a></li>
  <li><strong>[S3]</strong> AVSLD International. <em>IEC 60034-1 Duty Cycles of Operating Electrical Motors (S1&ndash;S10)</em>. <a href="https://avsld.com.sg/iec-duty-cycles/">Tautan</a></li>
  <li><strong>[S4]</strong> ABB. <em>Low Voltage Crane Duty Motors (IEC 60034-1, IS 12615:2018, IEC 60034-18-41)</em>. <a href="https://search.abb.com/library/Download.aspx?DocumentID=9AKK108470A4679&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">PDF</a></li>
  <li><strong>[S5]</strong> IEEE Technology Navigator. <em>DC Motors: Configurations, PWM Drives, Speed/Torque Regulation, and Applications</em>. <a href="https://technav.ieee.org/topic/dc-motors/">Tautan</a></li>
</ul>

<h2>Daftar Bab Buku 06</h2>


<details>
<summary><h2>Bab 1: Klasifikasi Beban Industri dan Posisi Mesin DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan karakteristik mekanis beban industri serta alasan historis dan teknis penggunaan motor DC pada aplikasi torsi awal tinggi.</p>
  <details>
  <summary><h3>A. Taksonomi beban torsi konstan, torsi linier, dan daya konstan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan profil torsi-kecepatan beban mekanis terhadap kemampuan motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan mesin industri ke dalam kelompok beban torsi konstan, variabel, atau daya konstan.</p>
  <h4>Poin bahasan</h4><p>Profil beban pengangkat vertikal (hoist dan derek) bertorsi konstan [S3]; beban kipas dan pompa sentrifugal sebanding kuadrat kecepatan [S1]; beban mesin penggulung (winder) berdaya konstan pada rentang kecepatan lebar [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_L = torsi beban (N·m); ω = kecepatan sudut poros (rad/s); P_m = T_L · ω = daya mekanis (W); α = eksponen karakteristik beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Modelkan beban dengan T_L(ω) = T_0 + k · ω^α; cek rasio daya pada kecepatan minimum dan maksimum sebelum menetapkan tipe penguatan motor DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Hoist 5 ton menarik beban pada kecepatan drum tetap sehingga T_L = 420 N·m dari 0 hingga 12 rad/s, menghasilkan daya puncak P_m = 420 × 12 = 5.040 W. Latihan: hitung daya pada ω = 25 rad/s untuk beban penggulung berdaya konstan jika T_L = 120 N·m pada ω = 15 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elemen hingga struktur rangka derek maupun dinamika getaran poros.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan topologi motor DC seri, shunt, kompon, dan penguat terpisah di Bab 2 sampai Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor berkarakteristik torsi turun untuk aplikasi pompa atau mengabaikan daya puncak selama fase akselerasi.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan kebutuhan industri ke tipe eksitasi motor DC</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tipe penguatan medan dengan kekakuan kecepatan dan torsi asut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan aplikasi derek, konveyor, rolling mill, dan traksi ke tipe eksitasi DC yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Motor DC seri unggul pada torsi awal tinggi untuk traksi dan pengangkatan [S5]; motor shunt menjaga kecepatan hampir tetap untuk mesin perkakas [S1]; motor kompon menggabungkan torsi asut tinggi dan batas kecepatan tanpa beban [S5]; motor penguat terpisah mendukung kendali empat kuadran presisi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_a = arus jangkar (A); I_f = arus medan (A); Φ = fluks per kutub (Wb); K_m = konstanta konstruksi mesin (N·m/(A·Wb)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi empat kriteria: rasio torsi asut terhadap nominal (T_start/T_n), toleransi regulasi kecepatan (Δω/ω_0), kebutuhan pengereman regeneratif, dan risiko lepas beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Derek pelabuhan membutuhkan T_start = 2,4 × T_n dan batas regulasi saat kait kosong; motor seri berisiko melaju tak terkendali saat tanpa beban sehingga dipilih kompon kumulatif atau penguat terpisah terkendali. Latihan: tentukan tipe motor paling aman untuk konveyor batu bara yang bisa tiba-tiba kosong.</p>
  <h4>Batas Cakupan</h4><p>Detail rangkaian internal stator dan hukum komutasi sudah dibahas pada Buku 01 sampai Buku 05 dan tidak diulang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk studi derek (Bab 5), rolling mill (Bab 8), dan traksi (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Memakai motor seri murni pada beban sabuk yang berisiko putus dan melepaskan beban sepenuhnya.</p>
  </details>
  <details>
  <summary><h3>C. Konversi besaran mekanis translasi ke rotasi poros motor</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan torsi, kecepatan, dan inersia ekuivalen di poros motor melalui rasio gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merujuk massa, gaya linier, dan inersia beban dari drum atau roda ke poros motor DC.</p>
  <h4>Poin bahasan</h4><p>Persamaan torsi ekuivalen di poros motor melalui kotak roda gigi ber-efisiensi η_g [S1]; refleksi momen inersia beban sebesar kuadrat rasio gigi [S2]; perhitungan kecepatan putar motor dari kecepatan angkat v.</p>
  <h4>Definisi &amp; notasi</h4><p>r_d = jari-jari drum (m); i = ω_m / ω_d = rasio reduksi gigi; η_g = efisiensi transmisi; J_eq = J_m + J_L / i² + m·(r_d / i)² (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung ω_d = v / r_d. Langkah 2: ω_m = i · ω_d. Langkah 3: T_m = (F · r_d) / (i · η_g). Langkah 4: hitung J_eq di poros motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban m = 1.200 kg (F = 1.200 × 9,81 = 11.772 N) diangkat pada v = 0,8 m/s oleh drum r_d = 0,25 m melalui gearbox i = 20, η_g = 0,85. Maka ω_d = 3,2 rad/s, ω_m = 64 rad/s (611 rpm), dan T_m = (11.772 × 0,25) / (20 × 0,85) = 173,1 N·m. Latihan: hitung inersia translasi terrefleksi m·(r_d/i)² untuk parameter tersebut (0,1875 kg·m²).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan kekuatan gigi roda gigi (AGMA/ISO 6336) maupun keausan bantalan.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada hampir seluruh perhitungan sizing hoist (Bab 5), lift (Bab 7), dan crane gantry (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Membagi inersia dengan i alih-alih i², atau mengalikan T_m dengan η_g alih-alih membaginya.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi efisiensi sistem gerak elektromekanis menyeluruh</h3></summary>
  <p><strong>Catatan:</strong> Menghitung neraca daya dari terminal suplai DC hingga gaya berguna di beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun rantai efisiensi konverter, motor DC, gearbox, dan drum pengangkat.</p>
  <h4>Poin bahasan</h4><p>Pembedaan rugi tetap dan rugi variabel motor DC [S1]; efisiensi sistem seri sebagai hasil kali η tiap subsistem [S2]; dampak beban parsial terhadap efisiensi nyata di lapangan [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>η_tot = η_drv · η_m · η_g · η_d; P_in = P_out / η_tot (W); P_loss = P_in − P_out (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun diagram aliran daya (Sankey) pada titik beban nominal dan 50% beban; hitung konsumsi energi per siklus angkat E_sik = ∫ P_in(t) dt.</p>
  <h4>Contoh &amp; latihan</h4><p>Derek memerlukan daya angkat berguna P_out = 18 kW. Dengan η_drv = 0,95, η_m = 0,88, η_g = 0,86, maka η_tot = 0,719 dan P_in = 18 / 0,719 = 25,03 kW (rugi 7,03 kW). Latihan: hitung penghematan daya masuk jika gearbox ditingkatkan ke η_g = 0,92.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit tarif listrik PLN maupun analisis harmonisa sisi AC di atas 50 Hz.</p>
  <h4>Keterkaitan</h4><p>Berlanjut pada perhitungan penghematan energi regeneratif di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan efisiensi nominal motor pada kondisi beban 25% di mana rugi inti mendominasi.</p>
  </details>
  <details>
  <summary><h3>E. Kesesuaian standar industri IEC 60034-1 dan IEEE untuk mesin beban berat</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan kerangka standar rating, kenaikan suhu, dan kelas isolasi pada motor industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca parameter utama pelat nama motor DC industri berbasis IEC 60034-1.</p>
  <h4>Poin bahasan</h4><p>Definisi siklus kerja S1 hingga S10 IEC 60034-1 [S3]; batasan suhu ambien standar 40 °C dan ketinggian ≤ 1.000 m dpl [S4]; pilihan kelas isolasi F atau H untuk aplikasi derek berfrekuensi start tinggi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>S1–S10 = kode duty cycle; CDF = cyclic duration factor (%); IVIC = Impulse Voltage Insulation Class; IP = derajat proteksi selubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kecocokan empat kode pelat nama terhadap kondisi lokasi: duty cycle aktual, frekuensi start per jam (60/150/300 start/jam), suhu ambien, serta kelas proteksi IP terhadap debu/air.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor derek dipilih dengan rating S3 40%, kelas isolasi H (batas kenaikan 125 K untuk operasi kelas F atau margin panas ekstra), dan proteksi IP55 untuk area pelabuhan terbuka [S3][S4]. Latihan: sebutkan perbedaan praktis antara motor S1 15 kW dan S3 40% 15 kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur uji pabrik rutin satu per satu di luar relevansi pemilihan beban.</p>
  <h4>Keterkaitan</h4><p>Diterapkan lebih rinci pada Bab 13 (analisis siklus kerja dan termal).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan rating daya S3 25% sebagai daya kontinu S1 yang memicu panas berlebih pada konveyor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Operasi Empat Kuadran pada Penggerak Industri DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep motoring dan pengereman pada kedua arah putaran untuk beban aktif maupun pasif.</p>
  <details>
  <summary><h3>A. Pemetaan torsi dan kecepatan pada kuadran I sampai IV</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan arah aliran daya antara jala-jala listrik dan poros beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kuadran kerja mekanisme angkat, gerak maju-mundur, dan deselerasi beban.</p>
  <h4>Poin bahasan</h4><p>Kuadran I (maju motoring, +ω/+T), II (maju pengereman/regenerasi, +ω/−T), III (mundur motoring, −ω/−T), IV (mundur pengereman/regenerasi, −ω/+T) [S5]; aplikasi jembatan H dan dual converter untuk operasi 4Q [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_m = T · ω (W); jika P_m > 0 mode motoring; jika P_m < 0 mode generator/pengereman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan bidang ω-T, tandai arah gaya gravitasi dan arah gerak aktual beban untuk mengidentifikasi apakah daya diserap atau dikembalikan ke suplai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada hoist saat menurunkan muatan berat 8 ton pada kecepatan konstan ω = −50 rad/s, motor wajib menahan gaya gravitasi dengan torsi ke atas T = +220 N·m sehingga P_m = −11.000 W (kuadran IV). Latihan: tentukan kuadran saat hoist mengangkat kosong dan mulai melambat menuju batas atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rangkaian pulsa gerbang thyristor untuk sudut penyalaan α tertentu.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi analisis pengereman derek (Bab 5), lift (Bab 7), dan pengereman regeneratif (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan beban berat terjadi di kuadran III padahal beban menarik motor sehingga torsi berlawanan arah gerak.</p>
  </details>
  <details>
  <summary><h3>B. Beban aktif vs beban pasif pada gerak industri</h3></summary>
  <p><strong>Catatan:</strong> Membedakan beban yang mampu memutar balik motor secara mandiri dan yang selalu menghambat gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan apakah suatu beban membutuhkan kendali 1Q, 2Q, atau 4Q.</p>
  <h4>Poin bahasan</h4><p>Beban pasif (konveyor datar, kipas, pompa) selalu membutuhkan T searah ω [S1]; beban aktif (hoist, lift, kereta tambang menuruni lereng) menyimpan energi potensial gravitasi [S3]; kebutuhan interlock rem mekanis gagal-aman untuk beban aktif [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>E_pot = m · g · h (J); P_grav = m · g · v (W); E_kin = 0,5 · J_eq · ω² (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dengan memutus catu jangkar secara hipotetis: jika beban dapat mempercepat poros karena gravitasi atau inersia besar, beban wajib memakai drive 4Q dan rem mekanis spring-applied.</p>
  <h4>Contoh &amp; latihan</h4><p>Derek mengangkat peti 2.000 kg setinggi 15 m menyimpan E_pot = 2.000 × 9,81 × 15 = 294,3 kJ; jika jatuh bebas dalam 10 s daya rata-ratanya 29,43 kW. Latihan: klasifikasikan meja putar las ringan dan winch kapal jangkar sebagai beban aktif atau pasif.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis keamanan kabel sling baja ataupun faktor keamanan pengait.</p>
  <h4>Keterkaitan</h4><p>Menentukan arsitektur rem di Bab 15 dan proteksi jatuh beban di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasang drive 1-kuadran murah pada winch tanpa memperhitungkan kecepatan turun tak terkendali.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan transien akselerasi dan deselerasi poros</h3></summary>
  <p><strong>Catatan:</strong> Menghitung torsi dinamis dan waktu tempuh akselerasi pada profil trapesium kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung torsi puncak percepatan dan waktu asut/henti motor DC industri.</p>
  <h4>Poin bahasan</h4><p>Persamaan dinamika gerak rotasi [S1]; pemisahan torsi beban statis T_L dan torsi inersia J_eq·dω/dt [S2]; profil kecepatan trapesium pada siklus kerja S4/S5 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>T_em = T_L + J_eq · (dω / dt); t_acc = J_eq · Δω / (T_em − T_L) (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan T_em maksimum yang diizinkan arus batas I_lim. Langkah 2: hitung percepatan sudut α = (T_em − T_L) / J_eq. Langkah 3: hitung t_acc dan jarak tempuh θ = 0,5 · α · t_acc².</p>
  <h4>Contoh &amp; latihan</h4><p>Kereta troli derek memiliki J_eq = 2,5 kg·m², T_L = 40 N·m, dan T_em = 140 N·m selama asut ke ω = 120 rad/s. Maka α = (140 − 40) / 2,5 = 40 rad/s² dan t_acc = 120 / 40 = 3,0 s. Latihan: hitung t_acc jika beban menanjak sehingga T_L naik menjadi 90 N·m.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan redaman viskos nonlinear atau kekakuan pegas poros (resonansi torsional).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan pemanasan start pada siklus S4/S5 di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan T_L saat menghitung waktu akselerasi sehingga prediksi waktu start terlalu singkat.</p>
  </details>
  <details>
  <summary><h3>D. Batas komutasi dan arus puncak selama transien empat kuadran</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan arus transien agar tidak memicu percikan sikat (flashover).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan batas arus jangkar puncak selama akselerasi dan pembalikan torsi.</p>
  <h4>Poin bahasan</h4><p>Kenaikan komutasi reaktansi proporsional terhadap I_a dan ω [S1]; risiko pelemahan fluks berlebih di zona daya konstan saat pembalikan cepat [S2]; batas tipikal arus singkat motor industri DC 2,0–2,5 × I_n [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_lim = batas arus penggerak (A); di_a/dt = laju perubahan arus jangkar (A/s); V_a = E_a + I_a R_a + L_a di_a/dt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi referensi arus loop dalam pada I_lim ≤ 2,0 × I_n untuk tugas reguler; kurangi batas arus (current tapering) pada kecepatan tinggi di atas kecepatan dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 440 V, I_n = 100 A memiliki batas komutasi 220 A pada kecepatan dasar dan 160 A pada 2 × ω_base. Jika drive menyuplai 220 A saat ω = 2 × ω_base, komutator rawan flashover. Latihan: tentukan batas arus yang aman di 1,5 × ω_base jika penurunan linier.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan geometri sikat karbon maupun penyetelan kutub bantu (interpoles) secara fisik.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan kendali arus kaskade pada Bab 14 dan pemeliharaan komutator Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mematikan ramp rate arus ketika berpindah dari kuadran I ke kuadran IV pada beban berinersia tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Diagram kecepatan-torsi siklus kerja penuh untuk mesin industri</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan fase asut, jalan stabil, deselerasi, dan istirahat ke satu kurva waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tabel titik kerja (t, ω, T, I_a) selama satu siklus mesin industri lengkap.</p>
  <h4>Poin bahasan</h4><p>Siklus S4 dengan start berpengaruh termal [S3]; siklus S5 dengan pengereman elektrik tiap siklus [S3]; verifikasi apakah seluruh titik kerja berada di dalam kurva aman motor dan drive [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_sik = t_acc + t_run + t_dec + t_rest (s); I_rms = √(Σ I_k² · t_k / t_sik) (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan tiap segmen waktu ke arus I_k berdasarkan Φ saat segmen itu, hitung nilai I_rms, lalu bandingkan dengan I_n motor untuk rating termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu siklus tekan-balik berlangsung 20 s: asut 2 s pada 180 A, jalan 6 s pada 90 A, rem elektrik 2 s pada 150 A, istirahat 10 s pada 0 A. Maka I_rms = √((180²×2 + 90²×6 + 150²×2)/20) = √((64800 + 48600 + 45000)/20) = √7920 = 89,0 A. Latihan: hitung ulang I_rms jika t_rest dikurangi menjadi 4 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan perubahan pendinginan kipas self-cooled saat motor berputar pelan atau diam.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung analisis kenaikan suhu termal di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata aritmatika arus alih-alih akar kuadrat rata-rata (RMS) untuk mengecek panas tembaga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Penerapan Motor DC Seri pada Beban Berat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah keunggulan torsi asut tinggi motor DC seri, kendali hambatan asut, serta bahaya lepas beban di lapangan.</p>
  <details>
  <summary><h3>A. Karakteristik torsi kuadratik terhadap arus pada daerah tak jenuh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa motor DC seri menjadi pilihan klasik untuk penggerak awal berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perbandingan torsi motor seri saat arus jangkar berubah di bawah dan di atas titik jenuh.</p>
  <h4>Poin bahasan</h4><p>Fluks medan Φ sebanding arus jangkar I_a pada motor seri tak jenuh [S1]; torsi elektromagnetik sebanding I_a² sebelum inti jenuh [S5]; transisi menuju hubungan linier T ∝ I_a ketika inti magnet jenuh penuh [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ = c_f · I_a (tak jenuh); T_em = K_m · Φ · I_a ≈ K_s · I_a² (N·m); ω = (V_a − I_a(R_a + R_s)) / (K_m · Φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua kondisi: jika I_a kurang dari 0,8 × I_n gunakan pendekatan kuadratik; di atas I_n gunakan kurva magnetisasi aktual Φ(I_a) dari datasheet untuk menghindari estimasi torsi terlalu besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor seri menarik I_a = 40 A menghasilkan T = 80 N·m pada daerah tak jenuh. Jika arus naik menjadi 60 A (1,5×), torsi teoritis tak jenuh adalah 80 × 1,5² = 180 N·m; dengan saturasi fluks 15%, torsi nyata ≈ 180 × 0,85 = 153 N·m. Latihan: hitung kecepatan relatif saat arus turun dari 40 A ke 20 A dengan asumsi abaikan jatuh tegangan resistif.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kurva B-H baja silikon laminasi secara mikroskopis.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai dasar pemilihan motor seri untuk derek (Bab 5) dan lokomotif listrik (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan T ∝ I_a² tetap berlaku pada arus asut 300% padahal kutub medan sudah jenuh.</p>
  </details>
  <details>
  <summary><h3>B. Pencegahan bahaya runaway saat beban terlepas mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lonjakan kecepatan motor seri ketika arus turun mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang proteksi mekanis dan elektrik terhadap kondisi tanpa beban pada motor DC seri.</p>
  <h4>Poin bahasan</h4><p>Ketika T_L → 0, arus I_a dan fluks Φ turun drastis sehingga ω melonjak menuju nilai destruktif [S1]; larangan transmisi sabuk atau kopling yang mudah putus [S5]; penggunaan relai kecepatan lebih (overspeed relay) dan kopling langsung/gigi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ω ≈ V_t / (K_m · c_f · I_a); gaya sentrifugal rotor F_c ∝ ω².</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajibkan dua lapis proteksi: (1) sambungan mekanis kaku (roda gigi tertutup) yang tidak mungkin terputus mendadak; (2) relai kecepatan lebih mekanis/elektronik yang memutus kontaktor utama di 115%–125% kecepatan maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kecepatan nominal motor seri adalah 900 rpm pada I_a = 50 A, maka saat beban hilang dan arus sisa rugi gesek turun ke 5 A (tanpa saturasi), kecepatan teoritis mendekati 900 × (50/5) = 9.000 rpm — jauh melampaui batas mekanis komutator. Latihan: sebutkan mengapa motor kompon lebih aman saat kabel konveyor berpotensi putus.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tegangan luluh baja kawat pengikat (banding wire) jangkar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan motor seri dengan pilihan motor kompon di Bab 4 dan standar keselamatan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menguji motor DC seri di bengkel dengan catu tegangan penuh tanpa beban mekanis terpasang.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan resistor asut bertingkat (drum controller) motor seri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai hambatan tiap tahap asut untuk membatasi arus puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan nilai resistor R_1, R_2, ... untuk membatasi arus asut motor DC seri di kisaran 1,5–2,0 × I_n.</p>
  <h4>Poin bahasan</h4><p>Fungsi resistor asut seri membatasi lonjakan arus saat E_a = 0 [S1]; penurunan bertahap saat kecepatan dan E_a naik [S5]; standar konstruksi grid resistor besi cor atau baja tahan karat untuk derek.</p>
  <h4>Definisi &amp; notasi</h4><p>R_tot,start = V_t / I_max; R_ext = R_tot,start − (R_a + R_s); I_min/I_max = γ (rasio batas bawah/atas arus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung R_tot = V_t / I_max. Langkah 2: kurangi hambatan internal R_m = R_a + R_s untuk mendapat hambatan luar total. Langkah 3: bagi bertahap menggunakan progresi geometrik saat I_a turun ke I_min sebelum mem-bypass tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor seri 250 V, R_a + R_s = 0,4 Ω, batas arus asut I_max = 125 A. Maka R_tot = 250 / 125 = 2,0 Ω, sehingga hambatan luar total R_ext = 2,0 − 0,4 = 1,6 Ω. Latihan: berapa daya sesaat pada resistor luar saat tepat dinyalakan (I²·R_ext = 125² × 1,6 = 25 kW)?</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi pendinginan konveksi kotak grid resistor di ruang kontrol derek.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengontrol klasik derek di Bab 5 sebelum diganti chopper PWM di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus resistor asut motor shunt tanpa mempertimbangkan perubahan fluks Φ saat I_a berayun.</p>
  </details>
  <details>
  <summary><h3>D. Pengereman plugging dan dinamis khusus motor DC seri</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan prosedur pembalikan jangkar dan pembalikan lilitan medan saat pengereman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih konfigurasi pengereman plugging atau dinamis yang aman pada motor DC seri.</p>
  <h4>Poin bahasan</h4><p>Syarat pengereman dinamis seri: lilitan medan wajib dibalik polaritasnya agar arus pengereman memperkuat fluks bukan mendemagnetisasi kutub [S1]; penggunaan resistor pembatas plugging sekitar 1,5–2 × R_start [S2]; bahaya self-excitation tidak terkendali pada resistansi terlalu rendah [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_plug = (V_t + E_a) / (R_a + R_s + R_plug); I_dyn = E_a / (R_a + R_s + R_dyn).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk plugging, balik koneksi jangkar saja dan sisipkan R_plug agar I_plug ≤ 2,0 × I_n saat E_a ≈ V_t. Untuk pengereman dinamis, lepaskan suplai, balik terminal medan relatif terhadap jangkar, dan hubungkan R_dyn.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor seri 220 V, R_a + R_s = 0,3 Ω sedang berputar dengan E_a = 200 V. Saat plugging dengan batas arus 150 A, maka R_tot = (220 + 200) / 150 = 2,8 Ω sehingga R_plug = 2,8 − 0,3 = 2,5 Ω. Latihan: hitung arus jika operator keliru mem-bypass R_plug saat plugging (420 / 0,3 = 1.400 A!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengereman regeneratif via jembatan IGBT pada lokomotif modern (dibahas di Bab 11 dan 15).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada desain sistem keamanan derek Bab 5 dan rem darurat Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan langsung motor seri ke resistor pengereman tanpa membalik polaritas kumparan medan.</p>
  </details>
  <details>
  <summary><h3>E. Pengaturan kecepatan motor seri dengan diverter medan dan jangkar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan metode pelemahan medan (field diverter) dan pengalihan arus jangkar (armature diverter).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan kecepatan motor seri menggunakan resistor diverter paralel.</p>
  <h4>Poin bahasan</h4><p>Resistor paralel di lilitan medan (field diverter) mengurangi I_f untuk menaikkan kecepatan di atas nominal [S1]; resistor paralel di jangkar (armature diverter) memberi torsi rendah stabil pada kecepatan sangat lambat (creeping speed) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_f = I_a · R_div / (R_s + R_div); R_div = R_s · I_f / (I_a − I_f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menaikkan kecepatan pada beban stabil, pasang R_div paralel dengan kumparan seri dan batasi pengurangan fluks minimal 60%–70% nominal agar torsi tidak jatuh terlalu tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor seri memiliki R_s = 0,2 Ω. Untuk membagi 25% arus melalui field diverter (I_f = 0,75 I_a), maka R_div = 0,2 × 0,75 / 0,25 = 0,6 Ω. Latihan: hitung persentase kenaikan kecepatan kira-kira jika fluks turun 20% dengan jatuh tegangan diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi kecepatan elektronik menggunakan DC chopper PWM (lihat Bab 14).</p>
  <h4>Keterkaitan</h4><p>Tersambung dengan pengoperasian kecepatan rendah penempatan beban derek presisi di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang field diverter bernilai terlalu kecil sehingga memicu pelemahan fluks berlebih dan kecepatan liar.</p>
  </details>
  <details>
  <summary><h3>F. Studi kasus kegagalan motor seri pada winch tambang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis akar masalah kerusakan sikat dan overspeed akibat salah penyetelan diverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan diagnosis lapangan berbasis log arus dan tanda fisik komutator motor DC seri.</p>
  <h4>Poin bahasan</h4><p>Jejak percikan sikat akibat arus puncak plugging tanpa jeda nol [S2]; deformasi segmen komutator akibat kecepatan lebih saat kabel baja kendor [S4]; evaluasi retrofit penggerak PWM dan rem mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT = selisih kenaikan suhu (°C); ω_max = batas kecepatan aman (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa: (1) tanda leleh tepi segmen komutator, (2) catatan nilai resistor R_plug aktual vs pelat desain, (3) keselarasan limit switch beban kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah winch 30 kW, 440 V mencatat trip overspeed di 1.450 rpm (rating 900 rpm) saat menurunkan kait kosong. Pemeriksaan menunjukkan field diverter macet pada 50% bypass dan rem mekanis selip 3 mm. Solusi: reset diverter dan ganti kampas rem serta pasang relai overspeed 1.125 rpm. Latihan: usulkan rasio batas overspeed terhadap rating normal (1,25×).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian metalurgi retak poros menggunakan ultrasonik.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar teknik troubleshooting di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti sikat karbon yang aus cepat tanpa mencari penyebab overspeed atau arus plugging.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penerapan Motor DC Shunt dan Kompon di Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan aplikasi motor DC kecepatan relatif konstan serta kompromi kompon kumulatif dan diferensial.</p>
  <details>
  <summary><h3>A. Stabilitas kecepatan motor shunt pada mesin perkakas dan konveyor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan regulasi kecepatan motor shunt di bawah perubahan beban bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung regulasi kecepatan (speed regulation) motor DC shunt industri.</p>
  <h4>Poin bahasan</h4><p>Fluks Φ relatif konstan karena belitan medan terhubung paralel langsung ke tegangan suplai [S1]; penurunan kecepatan linier kecil akibat jatuh tegangan I_a R_a [S5]; kecocokan untuk mesin bubut, blower, dan pompa berkecepatan stabil [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>SR = ((ω_nl − ω_fl) / ω_fl) × 100%; ω = (V_t − I_a R_a) / (K_m · Φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ω pada beban nol (I_a ≈ I_a0) dan beban penuh (I_a = I_n), lalu evaluasi nilai SR terhadap toleransi kualitas proses manufaktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt memiliki kecepatan tanpa beban 1.500 rpm dan beban penuh 1.425 rpm. Maka SR = ((1.500 − 1.425) / 1.425) × 100% = 5,26%. Latihan: hitung ω_fl baru jika R_a meningkat 12% karena kenaikan suhu belitan 30 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis umpan balik kecepatan tertutup dengan encoder (lihat Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap kinerja motor seri (Bab 3) dan kompon di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek reaksi jangkar yang dapat sedikit melemahkan fluks dan menaikkan kecepatan beban penuh.</p>
  </details>
  <details>
  <summary><h3>B. Kompon kumulatif vs diferensial untuk aplikasi beban kejut</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku fluks resultan ketika belitan seri membantu atau melawan belitan shunt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan mengapa industri hampir selalu memilih kompon kumulatif daripada diferensial.</p>
  <h4>Poin bahasan</h4><p>Kompon kumulatif: fluks total Φ = Φ_sh + Φ_s memberi torsi asut lebih tinggi dari shunt sekaligus menjaga batas kecepatan tanpa beban [S5]; kompon diferensial: Φ = Φ_sh − Φ_s dapat menyebabkan ketidakstabilan kecepatan naik saat beban bertambah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_cum = Φ_sh + c_s · I_a; Φ_diff = Φ_sh − c_s · I_a; T = K_m · Φ · I_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kurva T-ω: untuk mesin pres (punch press) atau kompresor torak, wajib kompon kumulatif agar kecepatan sedikit turun (droop) dan roda gila (flywheel) melepas energi kinetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin press logam memakai motor kompon kumulatif: saat beban kejut terjadi, kecepatan turun 12% sehingga roda gila J = 45 kg·m² melepas energi kinetik untuk memotong pelat, menjaga arus puncak motor turun 35%. Latihan: jelaskan risiko jika terminal belitan seri terbalik menjadi kompon diferensial saat dinyalakan berbeban penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanis roda gila baja tuang.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada aplikasi lift klasik (Bab 7) dan mesin press industri (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menukar ujung kumparan seri saat perbaikan ulang (rewinding) sehingga motor berubah menjadi diferensial berbahaya.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan pembagian fluks dan torsi pada motor kompon kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kontribusi relatif amper-lilit medan shunt dan seri terhadap kinerja motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan proporsi fluks seri pada beban nominal untuk mencapai regulasi kecepatan target.</p>
  <h4>Poin bahasan</h4><p>Peran belitan short-shunt dan long-shunt [S1]; pengaruh derajat kompounding (under-, flat-, over-compounded) terhadap karakteristik mesin industri [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>MMF_tot = N_f · I_f + N_s · I_a (A·t); faktor kompounding α_c = (N_s · I_a) / (N_f · I_f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio MMF seri terhadap shunt (biasanya 15%–35% pada beban penuh) untuk memprediksi kenaikan torsi asut tanpa mengorbankan kestabilan tanpa beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor kompon memiliki N_f · I_f = 2.400 A·t dan N_s = 12 lilit. Pada beban penuh I_a = 50 A, MMF_s = 600 A·t sehingga MMF_tot = 3.000 A·t (+25% dibanding shunt murni). Latihan: hitung MMF total saat arus asut dibatasi 100 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan saturasi kurva magnetisasi ketika MMF melampaui titik lutut besi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman desain penggerak kompon pada mesin cetak dan gunting pelat di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan arus I_f dan I_a secara langsung tanpa mengalikannya dengan jumlah lilit masing-masing.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi putus medan (field loss) pada motor shunt dan kompon</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lonjakan kecepatan akibat hilangnya eksitasi paralel saat tegangan jangkar aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang interlock relai arus medan pada starter motor shunt dan kompon.</p>
  <h4>Poin bahasan</h4><p>Ketika I_f → 0 akibat kabel putus atau sikat/terminal longgar, fluks tinggal fluks residu dan kecepatan melonjak tinggi [S1]; pemasangan field-loss relay (FLR) seri pada belitan medan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_trip,FLR ≈ 0,65–0,75 × I_f,min (arus medan minimum pada kondisi pelemahan maksimum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel FLR di bawah arus medan minimum kerja (saat rheostat maksimum) namun cukup tinggi di atas arus bocor agar trip terjadi cepat saat rangkaian medan terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor shunt memiliki rentang I_f dari 2,0 A (kecepatan dasar) hingga 1,0 A (kecepatan maksimum). Setelan FLR yang aman adalah 0,70 A sehingga tidak false-trip di kecepatan tinggi tetapi segera memutus kontaktor jangkar jika kawat medan putus. Latihan: mengapa sekering terpisah pada cabang medan tidak boleh tanpa FLR?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan skema wiring diagram PLC keselamatan tingkat SIL.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan panduan keselamatan kerja Bab 20 dan Bab 14 (kendali elektronik).</p>
  <h4>Kesalahan umum</h4><p>Memasang relai termal biasa hanya di suplai total sehingga putusnya cabang medan kecil tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan efisiensi dan perawatan shunt vs seri vs kompon</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks keputusan teknis untuk tim pemeliharaan dan pengadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih tipe motor DC berdasarkan profil biaya awal, perawatan, dan kinerja beban.</p>
  <h4>Poin bahasan</h4><p>Pengaruh jumlah lilitan tembaga dan kompleksitas sambungan terminal terhadap keandalan [S2]; perbandingan rugi tembaga medan dan kestabilan operasi [S1]; tren penggantian oleh motor penguat terpisah atau AC VFD [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>η = P_out / (P_out + P_Cu + P_Fe + P_rot); P_Cu = I_a² R_a + I_f² R_f + I_a² R_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tiga kandidat pada titik beban rata-rata tahunan (bukan hanya beban puncak) untuk menghitung total rugi energi listrik per tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk konveyor 15 kW yang bekerja 4.000 jam/tahun, motor shunt dengan η = 89% mengonsumsi 67.416 kWh/tahun, sedangkan motor kompon lama dengan η = 86% mengonsumsi 69.767 kWh/tahun (selisih 2.351 kWh/tahun). Latihan: jika tarif Rp 1.500/kWh, hitung penghematan biaya listrik per tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan analisis depresiasi pajak aset perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mendukung studi retrofit dan biaya siklus hidup di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga beli motor tanpa menghitung selisih konsumsi energi jangka panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Aplikasi Mesin DC pada Katrol dan Hoist</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada sistem angkat vertikal tunggal: mekanika drum, kecepatan merayap, rem mekanis, dan kendali beban gantung.</p>
  <details>
  <summary><h3>A. Dinamika pengangkatan dan penurunan beban vertikal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kebutuhan daya dan torsi saat mengangkat naik vs menahan turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung torsi dan arus motor hoist pada mode angkat naik dan turun beban penuh.</p>
  <h4>Poin bahasan</h4><p>Pada pengangkatan naik, efisiensi transmisi η_g memperbesar torsi motor yang diperlukan [S1]; pada penurunan beban berat, efisiensi mekanis membantu menahan beban sehingga torsi motor yang dikembalikan ke poros lebih kecil [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>T_up = (m·g·r_d) / (i·η_g); T_down = (m·g·r_d·η_g) / i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua nilai torsi untuk mengecek apakah daya motor cukup untuk siklus naik dan apakah resistor pengereman/regenerasi cukup untuk menahan daya siklus turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Hoist mengangkat m = 3.000 kg dengan r_d = 0,2 m, i = 25, η_g = 0,80. Saat naik: T_up = (3.000×9,81×0,2)/(25×0,80) = 294,3 N·m. Saat turun: T_down = (3.000×9,81×0,2×0,80)/25 = 188,4 N·m. Latihan: hitung rasio T_up / T_down (1/η_g² = 1,5625).</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis koefisien gesek bantalan puli majemuk (sheave) pada konfigurasi 4-fall atau 8-fall.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk desain crane jembatan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus T_up yang sama saat menurunkan beban sehingga memperkirakan kapasitas rem terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Sistem puli majemuk (reeving) dan efeknya terhadap ukuran motor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan reduksi torsi drum melalui jumlah tali penggantung (n_fall).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung gaya tarik tali, kecepatan putar drum, dan torsi motor untuk reeving majemuk.</p>
  <h4>Poin bahasan</h4><p>Penggunaan n_fall tali membagi gaya beban menjadi m·g / n_fall namun mengalikan kecepatan linier tali menjadi n_fall · v_load [S3]; pengaruh efisiensi tiap puli pada gaya tarik aktual [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_rope = m·g / (n_fall · η_pulley); v_rope = n_fall · v_load; T_d = F_rope · r_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jumlah fall dari kapasitas beban aman tali baja terlebih dahulu, kemudian hitung kecepatan drum dan rasio gearbox untuk mencocokkan kecepatan nominal motor DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Hoist 10 ton menggunakan reeving 4-fall (η_pulley = 0,94) pada kecepatan angkat beban 0,15 m/s dengan r_d = 0,25 m. Gaya tali F_rope = (10.000×9,81)/(4×0,94) = 26.090 N, v_rope = 0,6 m/s, ω_d = 2,4 rad/s. Latihan: hitung daya di poros drum (F_rope · v_rope = 15,65 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar uji tarik kawat baja EN 12385.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan drum dan transmisi pada Bab 1 dan derek gantry Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membagi gaya dengan n_fall namun lupa mengalikan kecepatan tali dengan n_fall.</p>
  </details>
  <details>
  <summary><h3>C. Kendali kecepatan merayap (creeping/inching) untuk pemosisian presisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode mendapatkan 10% kecepatan nominal tanpa kehilangan stabilitas beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang mode creeping pada hoist DC menggunakan armature diverter atau PWM.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan kecepatan lambat saat pengangkatan awal (slack take-up) dan pendaratan beban rapuh [S4]; perbandingan kerugian panas armature diverter tradisional vs kontroler DC chopper/SCR [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>ω_creep ≈ 0,05–0,15 × ω_n; R_div pada mode armature diverter menentukan rasio pembagian arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan drive modern, setel loop kecepatan tertutup ke referensi ω_creep dengan proteksi batas torsi; pada motor seri klasik, kombinasikan tahap resistansi tinggi dan diverter jangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Hoist berkecepatan angkat 12 m/menit memerlukan kecepatan creeping 1,2 m/menit (10%). Pada motor DC 1.200 rpm, target putar poros adalah 120 rpm dengan arus eksitasi penuh agar torsi tetap 100% nominal. Latihan: sebutkan mengapa pendinginan paksa (force-cooled blower IC416) dibutuhkan bila mode creeping berlangsung lebih dari 3 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma anti-ayunan berbasis kamera visi.</p>
  <h4>Keterkaitan</h4><p>Tersambung dengan kontrol kecepatan presisi crane pabrik baja di Bab 6 dan 8.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kipas pendingin menempel di poros (IC411) pada operasi creeping lama yang membuat motor panas berlebih.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi rem mekanis gagal-aman (fail-safe brake) dengan arus motor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan waktu pelepasan dan penutupan rem elektromagnetik agar beban tidak melorot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun sekuens interlock pembukaan rem spring-applied saat start dan penguncian saat berhenti.</p>
  <h4>Poin bahasan</h4><p>Rem spring-applied electromagnetically released (normal tertutup saat tanpa listrik) [S3]; syarat pre-torque (torsi motor membangun dulu sebelum rem lepas) agar beban tidak turun sejenak [S4]; penundaan pelepasan listrik rem saat terjadi pemutusan daya darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>T_brake ≥ (1,5–2,0) × T_load,max; t_pretorque ≈ 0,15–0,35 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah start: energize medan → ramp arus jangkar ke torsi tahan → buka rem saat I_a ≥ I_hold. Langkah stop: turunkan kecepatan ke nol → tutup rem → putus arus jangkar setelah delay 100–200 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Torsi beban statis hoist di poros motor adalah 250 N·m. Dengan faktor keamanan 1,8, torsi rem minimum yang dipilih adalah T_brake = 1,8 × 250 = 450 N·m. Latihan: apa yang terjadi jika rem dibuka sebelum arus jangkar terbangun pada beban penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi kumparan penyearah rem DC atau celah udara kampas.</p>
  <h4>Keterkaitan</h4><p>Wajib dipenuhi bersama sistem penggerak empat kuadran di Bab 2 dan keselamatan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memasang perintah buka rem paralel langsung dengan perintah start drive tanpa verifikasi torsi tahan.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi batas atas-bawah (limit switch) dan beban lebih hoist</h3></summary>
  <p><strong>Catatan:</strong> Merancang lapis perlindungan elektrik independen dari pengontrol utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan fungsi limit switch operasional, limit switch darurat, dan load cell overload.</p>
  <h4>Poin bahasan</h4><p>Limit switch atas-bawah dua tahap (slow-down dan emergency cut-off) [S4]; proteksi beban lebih pada nilai 105%–110% SWL (Safe Working Load) untuk mencegah pengangkatan beban di luar kapasitas; penggunaan rangkaian hard-wired independen dari PLC/drive.</p>
  <h4>Definisi &amp; notasi</h4><p>SWL = kapasitas angkat aman (ton atau kN); I_ovl ≈ 1,10 × I_n,angkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang limit switch tahap 1 untuk memaksa perlambatan menuju 15% kecepatan dan tahap 2 pemutus mekanis langsung ke kontaktor utama; uji fungsi tiap awal shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Hoist berkapasitas SWL 5 ton memiliki sel beban yang disetel peringatan pada 5,0 ton dan memutus perintah naik pada 5,5 ton (110%), namun tetap mengizinkan perintah turun agar operator dapat meletakkan beban dengan aman. Latihan: mengapa sinyal overload tidak boleh memutus perintah turun?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian beban statis sertifikasi dinas ketenagakerjaan (125% SWL).</p>
  <h4>Keterkaitan</h4><p>Berlanjut pada integrasi multi-gerak derek di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan limit switch hanya sebagai input lunak PLC sehingga kegagalan program menghilangkan proteksi fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aplikasi Mesin DC pada Derek Jembatan, Gantry, dan Pelabuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas koordinasi tiga sumbu derek (hoist, trolley, bridge), dinamika perjalanan horizontal, serta spesifikasi motor crane duty.</p>
  <details>
  <summary><h3>A. Kebutuhan torsi dan daya mekanisme travel (bridge dan trolley)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya hambat gelinding dan gaya inersia untuk perpindahan horizontal derek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan daya motor DC untuk mekanisme bridge dan trolley derek EOT.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari hoist vertikal, beban utama travel berasal dari hambatan gelinding (rolling resistance) roda baja di rel dan torsi percepatan massa total [S4]; beban angin luar ruangan untuk gantry dan derek pelabuhan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_roll = μ_r · (m_crane + m_load) · g (N); F_acc = (m_crane + m_load) · a (N); P = (F_roll + F_acc + F_wind) · v / η_g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya total pada kondisi kecepatan puncak dengan percepatan rencana (biasanya a = 0,15–0,4 m/s²) dan tambahkan gaya angin bila dipasang di luar ruangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Trolley dan beban bermassa total 12.000 kg bergerak pada v = 0,5 m/s dengan μ_r = 0,015 dan a = 0,25 m/s² (η_g = 0,85). Maka F_roll = 0,015 × 12.000 × 9,81 = 1.765,8 N; F_acc = 12.000 × 0,25 = 3.000 N; P_m = (4.765,8 × 0,5)/0,85 = 2.803 W. Latihan: hitung gaya hambat angin tambahan bila area frontal 4 m² dengan tekanan angin 250 N/m².</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung defleksi gelagar baja (girder) maupun gaya miring (skewing) roda rel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis sumbu vertikal hoist dari Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien gesek luncur μ = 0,3 alih-alih koefisien gelinding roda baja μ_r ≈ 0,01–0,02.</p>
  </details>
  <details>
  <summary><h3>B. Spesifikasi motor crane duty (IEC 60034-1 S3/S4/S5 dan start/jam)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pola kerja derek pelabuhan ke parameter pemilihan frame motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kode duty cycle, CDF, dan jumlah start per jam untuk motor derek.</p>
  <h4>Poin bahasan</h4><p>Karakteristik motor derek ABB dan standar IEC 60034-1: rentang CDF 25%, 40%, 60%, 100% [S4]; kemampuan 60, 150, hingga 300 start per jam [S4]; pentingnya mencantumkan inersia motor dan inersia beban pada S4/S5 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>CDF = (t_run / t_sik) × 100%; Z = jumlah start per jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jumlah siklus per jam dari target produktivitas bongkar-muat, hitung rasio waktu aktif CDF, lalu pilih kelas S3 (start jarang), S4 (start sering memengaruhi panas), atau S5 (start plus pengereman elektrik).</p>
  <h4>Contoh &amp; latihan</h4><p>Derek peti kemas bekerja 240 detik per siklus (96 detik aktif motor, 144 detik diam/tunggu) dengan 150 start/jam dan pengereman elektrik aktif. Maka CDF = 96/240 = 40%, sehingga dipilih spesifikasi S5 40% dengan rating 150 start/jam dan isolasi kelas H [S3][S4]. Latihan: sebutkan perbedaan spesifikasi pelat nama antara S3 40% dan S4 40%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi efisiensi kelas IS 12615:2018 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan perhitungan arus RMS termal di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan energi disipasi pengereman elektrik saat memilih rating S3 alih-alih S5.</p>
  </details>
  <details>
  <summary><h3>C. Sinkronisasi penggerak ganda (dual-motor drive) pada jembatan derek bentang lebar</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kemiringan (skewing) girder ketika dua motor DC menggerakkan sisi rel berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang strategi pembagian beban dan penyelarasan posisi dua motor bridge.</p>
  <h4>Poin bahasan</h4><p>Risiko perbedaan karakteristik kecepatan-torsi memicu gaya tekan samping pada flensa roda [S4]; strategi master-slave droop atau umpan balik torsi bersama pada drive DC [S5]; deteksi selisih posisi menggunakan encoder absolut kiri-kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Δx = x_L − x_R (mm); koreksi kecepatan v_corr = K_p · Δx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur satu motor sebagai master kecepatan dan motor kedua sebagai slave torsi atau terapkan droop kecepatan 3%–5% agar beban merata secara alami tanpa saling tarik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan derek bentang 28 m membatasi perbedaan posisi ujung rel maksimum Δx = 20 mm. Bila salah satu roda aus 0,5% diameter, perbedaan kecepatan 0,5% pada v = 1,0 m/s menimbulkan Δx = 20 mm dalam 4 detik jika tanpa koreksi encoder. Latihan: sebutkan mengapa motor DC seri lebih sulit disinkronkan tanpa torsi droop.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis kontrol anti-sway optik untuk muatan berayun.</p>
  <h4>Keterkaitan</h4><p>Memperluas topik pembagian beban ke rolling mill multi-stand di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua motor DC terpisah dengan perintah kecepatan kaku tanpa kompensasi beda diameter roda.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen energi pengereman dan catu DC bersama pada derek pelabuhan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan energi potensial turunnya kontainer untuk disalurkan ke gerak gantry atau grid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penghematan daya bersih dengan DC bus bersama (common DC bus).</p>
  <h4>Poin bahasan</h4><p>Hubungan antar-drive hoist dan gantry lewat common DC bus sehingga energi regeneratif kuadran IV hoist memasok akselerasi kuadran I trolley/gantry [S5]; penggunaan chopper rem dan resistor cadangan bila tidak ada beban penyerap.</p>
  <h4>Definisi &amp; notasi</h4><p>P_net = P_hoist + P_trolley + P_bridge; E_saved = E_regen · η_conv.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat grafik overlay siklus waktu hoist dan gantry untuk melihat seberapa besar tumpang tindih antara fase turun hoist dan fase akselerasi travel.</p>
  <h4>Contoh &amp; latihan</h4><p>Derek menurunkan kontainer mengembalikan 60 kW selama 12 s (720 kJ) sementara gantry berakselerasi menyerap 40 kW selama 10 s (400 kJ). Melalui common DC bus, 400 kJ langsung termanfaatkan dan hanya 320 kJ yang dibuang ke resistor atau dikembalikan ke jala-jala. Latihan: hitung persentase penghematan energi pada fase tersebut (55,6%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan filter LCL sisi aktif front-end (AFE) jaringan listrik pelabuhan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar mendalam analisis pengereman regeneratif di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor buang terpisah pada tiap drive tanpa mengecek potensi pemanfaatan silang antar-sumbu.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan lingkungan laut, debu konduktif, dan isolasi pulsa</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan konstruksi motor derek terhadap korosi garam, debu baja, dan lonjakan tegangan drive.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih derajat proteksi IP, pemanas anti-kondensasi, dan kelas isolasi IVIC.</p>
  <h4>Poin bahasan</h4><p>Pengaruh kelembapan garam pelabuhan dan debu pabrik baja terhadap kebocoran isolasi komutator [S4]; pentingnya pemanas ruang (space heater) saat motor diam [S4]; ketahanan isolasi impuls IVIC kelas C menurut IEC 60034-18-41 untuk drive switching cepat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>IP54/IP55 = derajat proteksi debu/percikan; R_ins = resistansi isolasi (MΩ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajibkan space heater menyala otomatis saat motor berhenti (interlock kontaktor terbalik), gunakan cat epoksi kelas maritim, dan jadwalkan pengukuran resistansi isolasi berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor derek luar ruangan 110 kW dipasang dengan space heater 300 W untuk menjaga suhu belitan 5 °C di atas titik embun selama jeda malam hari sehingga resistansi isolasi terjaga di atas 100 MΩ. Latihan: mengapa space heater wajib dimatikan saat motor mulai berputar penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengecatan ISO 12944 kategori C5-M secara kimia.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan strategi pemeliharaan preventif di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ruang dalam motor tanpa pemanas saat derek berhenti di dermaga lembap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aplikasi Mesin DC pada Lift dan Elevator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar kenyamanan percepatan, penyeimbang bobot (counterweight), serta keselamatan pengereman pada sistem lift penumpang dan barang.</p>
  <details>
  <summary><h3>A. Optimasi bobot penyeimbang (counterweight) untuk meminimalkan daya motor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih beban maksimum saat kabin kosong maupun penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan massa counterweight optimal guna memangkas ukuran motor dan konsumsi energi.</p>
  <h4>Poin bahasan</h4><p>Counterweight standar disetel sebesar massa kabin kosong ditambah 40%–50% kapasitas beban angkut nominal [S3]; penurunan torsi puncak dan arus asut secara drastis dibanding hoist tanpa penyeimbang [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>m_cw = m_cab + k · m_load,max (k = 0,40–0,50); Δm_max = max(m_cab + m_load,max − m_cw, m_cw − m_cab).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya tidak seimbang maksimum baik saat kabin penuh naik maupun kabin kosong turun untuk menentukan batas daya motor 4Q dan ukuran rem.</p>
  <h4>Contoh &amp; latihan</h4><p>Lift memiliki m_cab = 900 kg dan kapasitas m_load,max = 800 kg dengan k = 0,50. Maka m_cw = 900 + 400 = 1.300 kg. Selisih beban maksimum adalah ±400 kg (dibanding 1.700 kg tanpa counterweight — penghematan torsi statis 76,5%). Latihan: hitung selisih beban saat kabin terisi tepat 50% (0 kg, titik seimbang ideal).</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis berat rantai kompensasi (compensation chain) pada gedung super tinggi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan evolusi desain beban aktif dari hoist (Bab 5) menuju sistem transportasi vertikal manusia.</p>
  <h4>Kesalahan umum</h4><p>Memasang counterweight sama dengan massa kabin kosong saja sehingga kabin penuh menarik daya penuh.</p>
  </details>
  <details>
  <summary><h3>B. Kurva kenyamanan gerak S-curve dan batas jerk penumpang</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan turunan percepatan (jerk) agar penumpang tidak merasakan hentakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang profil kecepatan trapesium-halus (S-curve) dan menghitung durasi akselerasi.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara percepatan a (tipikal 0,8–1,2 m/s²), batas jerk j (tipikal 0,6–1,0 m/s³), dan kenyamanan penumpang [S5]; kemampuan kendali torsi halus motor DC penguat terpisah dalam membentuk kurva arus linier [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>j = da/dt (m/s³); profil S-curve membatasi lonjakan torsi mendadak saat mulai dan mendekati lantai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan kecepatan jelajah v_max, batas percepatan a_max, dan batas jerk j_max; pastikan waktu tempuh antar-lantai pendek tercapai tanpa melampaui batas kenyamanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Lift bergerak menuju v_max = 2,0 m/s dengan a_max = 1,0 m/s² dan batas jerk j = 1,0 m/s³. Waktu ramp percepatan naik adalah 1,0 / 1,0 = 1,0 s dan waktu total mencapai v_max (2 ramp + konstan) adalah 1,0 + 1,0 + 1,0 = 3,0 s. Latihan: berapa jarak tempuh selama fase akselerasi penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar arsitektur kabin maupun akustik ruang mesin EN 81-20.</p>
  <h4>Keterkaitan</h4><p>Tersambung dengan tuning loop PI kecepatan dan arus di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai ramp kecepatan linier murni (trapesium tajam) yang menyebabkan lonjakan torsi di awal dan akhir gerak.</p>
  </details>
  <details>
  <summary><h3>C. Kontrol leveling presisi di lantai dan penahan torsi statis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara motor DC menghentikan kabin rata dengan ambang pintu lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang akurasi berhenti ±3 mm melalui kombinasi encoder dan penggerak 4Q.</p>
  <h4>Poin bahasan</h4><p>Motor DC menjaga torsi nol-kecepatan (zero-speed holding) sementara rem mekanis menutup [S5]; umpan balik encoder resolusi tinggi untuk mendeteksi posisi lantai [S2]; menghindari roll-back saat pintu dibuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Δh ≤ ±3 mm; θ_err = Δh / r_sheave (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan kecepatan ke creeping saat sensor lantai aktif, pertahankan torsi seimbang terhadap counterweight saat v = 0, tutup rem mekanis, baru matikan arus jangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Puli traksi lift berdiameter 0,50 m (r = 0,25 m) dilengkapi encoder 1.024 PPR dengan kuadratur (4.096 hitungan/putaran). Resolusi posisi kabin adalah (2π × 0,25) / 4.096 = 0,38 mm per pulsa — cukup untuk mengendalikan toleransi ±3 mm. Latihan: hitung jumlah pulsa yang terukur untuk pergeseran 3 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor magnetik zona pintu (door zone switch).</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan teknik creeping hoist di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mematikan arus motor DC bersamaan dengan sinyal penutupan rem yang memiliki jeda mekanis 150 ms.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan arus regeneratif dan operasi darurat baterai (ARD)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kondisi kabin penuh turun atau kabin kosong naik serta pemadaman listrik gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya regeneratif dan kapasitas baterai darurat ARD untuk mengevakuasi penumpang.</p>
  <h4>Poin bahasan</h4><p>Pengereman regeneratif terjadi saat kabin penuh turun atau kabin kosong naik (4Q) [S5]; sistem Automatic Rescue Device (ARD) memakai baterai DC menggerakkan motor ke arah beban lebih ringan untuk menghemat energi.</p>
  <h4>Definisi &amp; notasi</h4><p>E_ARD = P_rescue · t_rescue / η_sys (Wh); arah gerak darurat dipilih sesuai selisih m_cab+load vs m_cw.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat listrik padam, rem terkunci, sensor beban menentukan arah gerak paling ringan, lalu catu baterai mengalirkan tegangan rendah ke jangkar untuk membawa kabin ke lantai terdekat dengan kecepatan rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kabin tidak seimbang 300 kg bergerak pada kecepatan evakuasi 0,15 m/s memerlukan daya mekanis 300×9,81×0,15 = 441,5 W. Untuk operasi 120 detik dengan efisiensi 0,65, energi baterai yang dibutuhkan adalah (441,5×120)/(3.600×0,65) = 22,6 Wh. Latihan: hitung kapasitas minimum baterai 48 V dalam Ah dengan faktor cadangan 2×.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji keselamatan governor dan rem cakar mekanis (safety gear).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan pengereman regeneratif di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan energi kabin yang turun penuh sehingga tegangan DC link naik tak terkendali.</p>
  </details>
  <details>
  <summary><h3>E. Transisi lift motor DC klasik (Ward-Leonard) ke modernisasi drive statis</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan retrofit motor-generator set lama menjadi SCR/IGBT digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penghematan daya dan ruang mesin saat memodernisasi lift DC lama.</p>
  <h4>Poin bahasan</h4><p>Sistem Ward-Leonard memakai tiga mesin berputar yang menimbulkan rugi tanpa beban tinggi dan bising [S2]; penggantian dengan konverter 4Q solid-state memangkas rugi siaga hingga 50%–70% [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>E_standby = P_idle · t_idle (kWh/tahun); Payback = C_retrofit / ΔC_energy (tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur daya siaga rata-rata M-G set saat lift menunggu panggilan di lobi, kalikan dengan jam tunggu tahunan, lalu bandingkan dengan daya siaga drive statis modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem Ward-Leonard lama menarik daya siaga 4,5 kW selama 5.000 jam/tahun (22.500 kWh), sedangkan drive SCR 4Q modern hanya 0,3 kW (1.500 kWh). Penghematan siaga mencapai 21.000 kWh/tahun. Latihan: hitung nilai penghematan tahunan pada tarif listrik komersial Rp 1.700/kWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas opsi penggantian total ke motor traksi gearless PMAC.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan studi retrofit dan analisis siklus hidup di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengganti drive statis namun membiarkan motor DC tua berisolasi rapuh tanpa uji tegangan tembus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aplikasi Mesin DC pada Rolling Mill dan Industri Logam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kebutuhan torsi kejut tinggi, pelemahan medan rentang lebar, dan sinkronisasi kecepatan antar-stand pada pabrik baja.</p>
  <details>
  <summary><h3>A. Profil torsi dampak (impact loading) saat billet baja masuk rol</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lonjakan torsi seketika dan penurunan kecepatan sesaat (impact speed drop).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung puncak torsi dan energi pelepasan inersia saat baja memasuki celah rol.</p>
  <h4>Poin bahasan</h4><p>Beban sangat impulsif saat kepala billet menyentuh rol penekan [S2]; kebutuhan kapasitas overload arus 200%–250% selama beberapa detik [S5]; respon cepat loop arus jangkar menjaga kualitas ketebalan pelat.</p>
  <h4>Definisi &amp; notasi</h4><p>T_roll = F_roll · L_arm (N·m); Δω_drop = penurunan kecepatan transien selama billet masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan torsi puncak rol, periksa waktu pemulihan kecepatan motor terhadap jarak antar-stand agar pita baja tidak membentuk tekukan (loop) atau putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Stand rolling mill menerima beban kejut T_roll = 18.000 N·m yang membuat kecepatan turun sementara dari 600 rpm ke 570 rpm (drop 5%) dalam 0,4 detik sebelum loop arus menaikkan torsi motor dari 6.000 N·m ke puncak 22.000 N·m. Latihan: berapa persentase cadangan torsi overload motor terhadap nominal 10.000 N·m?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan metalurgi gaya tekan rol (persamaan Sims/Orowan).</p>
  <h4>Keterkaitan</h4><p>Contoh lanjutan dari manajemen torsi dinamis Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyetel waktu respons loop kecepatan terlalu agresif tanpa batas arus sehingga memicu trip berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Operasi daya konstan dengan pelemahan medan rentang 1:3 hingga 1:4</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perpaduan kendali tegangan jangkar dan arus medan sesuai ketebalan baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan titik operasi rolling mill pada bidang torsi konstan vs daya konstan.</p>
  <h4>Poin bahasan</h4><p>Tahap pelat tebal (roughing) butuh torsi sangat tinggi di bawah kecepatan dasar (kendali V_a) [S1]; tahap pelat tipis (finishing) butuh kecepatan tinggi dengan torsi lebih rendah (field weakening) [S5]; batas tegangan maksimum komutator antar-segmen.</p>
  <h4>Definisi &amp; notasi</h4><p>P_m = T_max · ω_base = T(ω) · ω (konstan untuk ω ≥ ω_base); Φ = Φ_base · (ω_base / ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan kurva torsi dan daya terhadap kecepatan dari 0 hingga ω_max; verifikasi tegangan jangkar konstan di zona pelemahan medan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor mill 1.000 kW memiliki kecepatan dasar 300 rpm (T = 31.831 N·m) dan rentang pelemahan medan hingga 900 rpm (3:1). Pada 900 rpm, torsi maksimum yang tersedia turun menjadi 31.831 / 3 = 10.610 N·m sementara daya tetap 1.000 kW. Latihan: hitung torsi tersedia pada 600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail topologi penyearah 12-pulsa untuk meminimalisasi harmonisa.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori penguat terpisah dari Buku 05 ke skala megawatt.</p>
  <h4>Kesalahan umum</h4><p>Melemahkan arus medan terlalu rendah hingga melampaui batas komutasi fisik motor.</p>
  </details>
  <details>
  <summary><h3>C. Pengaturan tegangan pita (tension control) dan sinkronisasi multi-stand</h3></summary>
  <p><strong>Catatan:</strong> Menjaga tegangan tarik pita baja tetap konstan di antara stand yang berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rasio kecepatan antar-stand untuk menjaga aliran massa logam konstan.</p>
  <h4>Poin bahasan</h4><p>Hukum kekekalan aliran massa (mass flow) pada rolling mill tandem: h_1 · v_1 = h_2 · v_2 [S5]; peran sensor looper atau sel beban untuk mengoreksi arus jangkar secara halus.</p>
  <h4>Definisi &amp; notasi</h4><p>h_1 · v_1 = h_2 · v_2; T_tens = σ_tens · A · r_reel (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan keliling tiap stand dari rasio reduksi ketebalan, kemudian tambahkan umpan balik koreksi tegangan tarik ±1%–3%.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketebalan baja direduksi dari h_1 = 8,0 mm (v_1 = 2,0 m/s) menjadi h_2 = 5,0 mm pada stand berikutnya. Agar volume aliran massa tetap sama tanpa menekuk atau memutus pita, kecepatan stand 2 wajib v_2 = 2,0 × (8,0 / 5,0) = 3,2 m/s. Latihan: hitung kecepatan stand 3 jika ketebalan dikurangi lagi menjadi 3,2 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis kontrol ketebalan otomatis (AGC) hidraulik.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan sinkronisasi ganda pada derek jembatan (Bab 6) dan mesin kertas (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengatur kecepatan stand 2 sama dengan stand 1 sehingga pita baja menumpuk dan tergulung.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan paksa dan proteksi termal motor mill berdaya besar</h3></summary>
  <p><strong>Catatan:</strong> Menangani beban panas tinggi dari operasi arus besar di kecepatan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan kebutuhan laju aliran udara pendingin blower eksternal untuk motor mill.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan pendinginan terpisah (forced ventilation IC06/IC37) karena kecepatan rendah tidak mampu memutar kipas internal cukup efektif [S4]; filtrasi udara untuk menahan debu besi konduktif (mill scale) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_air = P_loss / (ρ_air · c_p · ΔT_air) (m³/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total rugi daya P_loss pada kondisi beban penuh, pilih ΔT_air maksimum (umumnya 15–20 K), lalu hitung laju aliran udara m³/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor rolling mill 1.200 kW dengan efisiensi 94% menghasilkan rugi P_loss = 1.200 × (0,06/0,94) = 76,6 kW. Dengan ρ_air·c_p ≈ 1.200 J/(m³·K) dan ΔT_air = 18 K, aliran udara minimum adalah Q_air = 76.600 / (1.200 × 18) = 3,55 m³/s. Latihan: tambahkan margin keamanan 20% untuk filter yang mulai kotor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan saluran ducting beton bawah tanah ruang motor.</p>
  <h4>Keterkaitan</h4><p>Berlanjut pada analisis termal dan derating Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan udara ruang pabrik tanpa saringan halus yang membawa debu oksida besi ke dalam komutator.</p>
  </details>
  <details>
  <summary><h3>E. Pengereman balik arah cepat pada reversing blooming mill</h3></summary>
  <p><strong>Catatan:</strong> Membalik arah putar rol dalam hitungan detik untuk lintasan bolak-balik billet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan arsitektur dual converter 4Q dan kebutuhan daya puncak pembalikan arah.</p>
  <h4>Poin bahasan</h4><p>Penggunaan dual converter anti-paralel untuk membalik arah jangkar dalam 1–2 detik [S5]; keterbatasan pembalikan medan yang terlalu lambat akibat induktansi L_f besar [S2]; penguatan pondasi dan kopling penahan torsi balik.</p>
  <h4>Definisi &amp; notasi</h4><p>T_rev = J_eq · (2 · ω_0) / t_rev (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung torsi pengereman dan percepatan balik dari Δω = 2ω_0 dan waktu siklus balik target t_rev; pastikan puncak arus tidak melampaui 2,5 × I_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Rotor dan rol memiliki J_eq = 400 kg·m² berputar pada ω_0 = 20 rad/s dan harus dibalik menjadi −20 rad/s dalam t_rev = 2,5 s. Maka T_rev = 400 × 40 / 2,5 = 6.400 N·m (di luar rugi gesek). Latihan: berapa daya mekanis puncak saat awal pembalikan (6.400 × 20 = 128 kW)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi kumparan kompensasi (compensating winding) stator secara detail.</p>
  <h4>Keterkaitan</h4><p>Contoh ekstrem aplikasi 4Q dari Bab 2 dan manajemen energi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan energi sesaat selama fase pembalikan sehingga pemutus arus suplai utama sering trip.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aplikasi Mesin DC pada Konveyor, Ekstruder, dan Mesin Industri Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mencakup profil aplikasi manufaktur kontinu: konveyor bermuatan berubah, ekstruder torsi tinggi, mesin press, penggulung, dan mesin perkakas.</p>
  <details>
  <summary><h3>A. Konveyor sabuk bermuatan berat dan perhitungan daya tanjakan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan torsi angkut datar, gesekan roller, dan komponen elevasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya dan torsi start motor DC untuk konveyor miring.</p>
  <h4>Poin bahasan</h4><p>Beban torsi konstan sepanjang kecepatan operasional [S1]; tambahan komponen beban aktif gravitasi jika kemiringan lebih dari 10° [S3]; penggunaan soft-start untuk mencegah sabuk selip dan putus.</p>
  <h4>Definisi &amp; notasi</h4><p>P_m = (μ · (m_belt + m_mat) · g · cos θ + m_mat · g · sin θ) · v / η_g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dua kasus: start pada beban penuh (T_start ≥ 1,6 × T_n) dan kondisi operasi kontinu pada kapasitas maksimum (rating S1).</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor sepanjang 50 m dengan kemiringan naik 12°, kecepatan 1,5 m/s, massa material aktif 2.000 kg (sin 12° = 0,208, cos 12° = 0,978), μ = 0,03, η_g = 0,88. Komponen gravitasi saja adalah 2.000 × 9,81 × 0,208 × 1,5 / 0,88 = 6.956 W. Latihan: sebutkan mengapa konveyor menanjak wajib dipasang backstop mekanis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tegangan tarik karet sabuk DIN 22101.</p>
  <h4>Keterkaitan</h4><p>Menerapkan model beban torsi konstan dari Bab 1 ke aplikasi pabrik semen dan pertambangan.</p>
  <h4>Kesalahan umum</h4><p>Melupakan komponen massa sabuk saat menghitung gaya gesek rol pembawa.</p>
  </details>
  <details>
  <summary><h3>B. Ekstruder plastik dan karet berkecepatan variabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebutuhan torsi tinggi stabil di seluruh rentang putaran sekrup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih motor DC penguat terpisah dengan pendingin blower eksternal untuk ekstruder.</p>
  <h4>Poin bahasan</h4><p>Beban ekstruder bersifat torsi konstan di seluruh rentang kecepatan [S3]; saat awal start dingin, viskositas plastik tinggi memicu lonjakan torsi [S5]; pendinginan paksa IC416 wajib pada kecepatan rendah kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>T_ext ≈ konstan; P_ext ∝ ω; rentang pengaturan kecepatan tipikal 1:10 hingga 1:20.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan motor rating S1 ber-blower eksternal dan interlock suhu barel agar motor tidak dapat di-start sebelum plastik mencapai titik leleh.</p>
  <h4>Contoh &amp; latihan</h4><p>Ekstruder 45 kW pada 1.500 rpm (T = 286,5 N·m) dijalankan pada 300 rpm (20% kecepatan) untuk polimer kental. Motor tetap harus memberikan T = 286,5 N·m sehingga arus jangkar tetap 100% nominal meskipun daya mekanis hanya 9 kW. Latihan: jelaskan mengapa motor self-cooled berisiko terbakar pada titik kerja ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan geometri zona kompresi sekrup ekstrusi.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan analisis termal kecepatan rendah di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya turun menjadi 9 kW berarti arus jangkar turun menjadi 20%.</p>
  </details>
  <details>
  <summary><h3>C. Mesin press dan gunting pelat dengan kombinasi roda gila</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis fungsi komponen slip motor kompon bersama flywheel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung energi lepas roda gila selama langkah tekan singkat.</p>
  <h4>Poin bahasan</h4><p>Karakteristik droop motor kompon kumulatif memungkinkan roda gila melepaskan energi kinetik pada saat pukulan [S1]; meredam lonjakan arus di jaringan pabrik [S5]; pemulihan kecepatan selama fase diam antar-pukulan.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE_fly = 0,5 · J_fly · (ω_1² − ω_2²); droop kecepatan ideal 8%–15%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi yang dibutuhkan untuk satu langkah potong logam, lalu pilih momen inersia J_fly agar ω turun tidak lebih dari 12% sehingga motor mengisi ulang energi secara bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gila memiliki J_fly = 20 kg·m² berputar pada ω_1 = 30 rad/s. Saat pukulan kecepatan turun 10% menjadi ω_2 = 27 rad/s. Energi mekanis yang dilepas adalah ΔE = 0,5 × 20 × (900 − 729) = 1.710 J. Latihan: jika waktu pemulihan 2 s, berapa daya rata-rata pengisian ulang dari motor (855 W)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tegangan sentrifugal pada jari-jari roda gila.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung sifat kompon kumulatif dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor berkarakteristik kecepatan sangat kaku sehingga seluruh arus puncak pukulan ditanggung langsung oleh motor.</p>
  </details>
  <details>
  <summary><h3>D. Penggulung gulungan (winder/unwinder) berdaya konstan</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan tegangan tarik pita sementara diameter gulungan membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung rasio rentang pelemahan medan dari diameter inti hingga gulungan penuh.</p>
  <h4>Poin bahasan</h4><p>Pada kecepatan linier pita v konstan, saat diameter gulungan D membesar, ω harus turun sebanding 1/D sementara torsi naik sebanding D (daya konstan) [S5]; kecocokan alami dengan daerah pelemahan medan motor DC.</p>
  <h4>Definisi &amp; notasi</h4><p>D_ratio = D_max / D_min; ω_max / ω_min = D_ratio; T_max / T_min = D_ratio.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sensor diameter ultrasonik atau hitung D = v / (π · n) untuk memperbarui referensi arus medan I_f secara kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Gulungan film memiliki D_min = 0,20 m dan D_max = 0,80 m (rasio 4:1) pada tegangan tarik 150 N dan kecepatan 2 m/s (P = 300 W). Kecepatan putar turun dari 191 rpm ke 47,7 rpm sementara torsi naik dari 15 N·m ke 60 N·m. Latihan: hitung rasio pengurangan arus medan yang diperlukan jika tidak ada gearbox.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi inersia dinamis gulungan selama akselerasi cepat.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan aplikasi mesin kertas pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengontrol winder hanya dengan tegangan jangkar konstan tanpa menyesuaikan arus medan terhadap perubahan diameter.</p>
  </details>
  <details>
  <summary><h3>E. Pompa dan blower industri berkecepatan variabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan efisiensi penghematan energi dibanding katup pencekik (throttling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan hukum afinitas untuk menghitung penghematan daya saat kecepatan diturunkan.</p>
  <h4>Poin bahasan</h4><p>Beban torsi kuadratik terhadap kecepatan (T ∝ ω²) dan daya kubik (P ∝ ω³) [S1]; efisiensi pengaturan kecepatan motor DC dibandingkan peredaman mekanis damper/katup [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_2 / Q_1 = ω_2 / ω_1; P_2 / P_1 = (ω_2 / ω_1)³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan laju aliran rata-rata harian yang dibutuhkan proses, lalu hitung perbandingan konsumsi energi motor DC variabel terhadap motor kecepatan tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Blower 50 kW pada 100% aliran diturunkan ke 80% aliran menggunakan kendali kecepatan DC. Daya mekanis teoritis turun menjadi 50 × 0,8³ = 25,6 kW (penghematan 48,8%). Latihan: hitung daya pada 60% aliran (10,8 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis kurva kavitasi pompa sentrifugal (NPSH).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding karakteristik beban kubik terhadap beban torsi konstan di bab-bab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan penghematan energi kubik pada aplikasi pompa perpindahan positif (positive displacement) yang sebenarnya bertorsi konstan.</p>
  </details>
  <details>
  <summary><h3>F. Mesin perkakas bubut dan frais dengan kendali lebar</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan rentang kecepatan lebar motor DC penguat terpisah untuk penyayatan logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan gaya potong pahat terhadap batas arus jangkar dan torsi motor spindel.</p>
  <h4>Poin bahasan</h4><p>Operasi kasar (roughing) butuh torsi besar di kecepatan rendah; operasi halus (finishing) butuh kecepatan potong tinggi di torsi kecil [S1]; presisi regulasi kecepatan mencegah bekas getaran (chatter) pada benda kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>P_cut = F_cut · v_cut; MRR = laju pembuangan geram (cm³/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kurva batas daya motor spindel mencakup kedua titik uji: pemakanan berat diameter besar dan kecepatan tinggi diameter kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Spindel bubut memotong baja dengan gaya F_cut = 1.800 N pada kecepatan potong v_cut = 2,5 m/s. Daya potong yang dibutuhkan adalah 4,5 kW; dengan efisiensi transmisi sabuk-gigi 0,82, daya poros motor minimum adalah 5,49 kW. Latihan: berapa torsi spindel jika diameter benda kerja 0,12 m?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas servo sumbu CNC linear berbasis motor sinkron PM.</p>
  <h4>Keterkaitan</h4><p>Melengkapi katalog industri manufaktur umum pada paruh pertama buku.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor berdaya cukup di kecepatan tinggi namun kehabisan torsi saat penyayatan diameter besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Aplikasi Mesin DC pada Industri Kertas, Tekstil, dan Pencetakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kebutuhan sinkronisasi kecepatan sangat presisi (draw control) pada lini produksi lembaran kontinu.</p>
  <details>
  <summary><h3>A. Persyaratan akurasi regulasi kecepatan antar-bagian (sectional drive)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana selisih kecepatan kecil merusak lembaran kertas basah atau kain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung toleransi regulasi kecepatan (draw) untuk bagian basah hingga pengering mesin kertas.</p>
  <h4>Poin bahasan</h4><p>Pengaturan kecepatan diferensial (draw) sekitar 0,1%–2% antar-seksi [S5]; respon dinamis motor DC ber-umpan balik tachometer/encoder tinggi [S2]; stabilitas jangka panjang terhadap drift panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Draw (%) = ((v_2 − v_1) / v_1) × 100%; toleransi regulasi ±0,02%–0,1% dari kecepatan nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sinyal referensi master tunggal yang didistribusikan ke tiap seksi dengan faktor pengali draw digital.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagian press berjalan pada v_1 = 600 m/menit dan bagian pengering disetel draw +0,8% sehingga v_2 = 604,8 m/menit. Jika terjadi drift 0,5%, tarikan berlebih akan merobek kertas basah. Latihan: hitung selisih kecepatan dalam m/menit akibat drift 0,1%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem kontrol kelembapan uap silinder pengering.</p>
  <h4>Keterkaitan</h4><p>Penerapan presisi tinggi dari kendali kecepatan tertutup Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai umpan balik tegangan jangkar tanpa sensor poros untuk seksi yang membutuhkan akurasi 0,05%.</p>
  </details>
  <details>
  <summary><h3>B. Regenerasi energi pada bagian pembuka gulungan (unwinder)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana motor DC pada unwinder bertindak sebagai generator penahan tegangan pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya listrik yang dihasilkan kembali oleh unwinder pada lini cetak.</p>
  <h4>Poin bahasan</h4><p>Unwinder terus menarik ke belakang (torsi berlawanan arah putar) sehingga berada di kuadran II atau IV sepanjang produksi [S5]; penggunaan common DC bus untuk menyalurkan daya regeneratif ke seksi penggerak utama.</p>
  <h4>Definisi &amp; notasi</h4><p>P_regen = F_tens · v · η_m · η_g (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan rating arus regeneratif drive unwinder cukup untuk menahan tegangan tarik pita terbesar pada kecepatan produksi maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini percetakan menarik kertas dengan tegangan 600 N pada kecepatan 8 m/s (480 m/menit). Daya pengereman mekanis adalah 4.800 W; dengan efisiensi gabungan 0,85, daya listrik yang dikembalikan ke DC bus adalah 4.080 W. Latihan: berapa energi terbuang per jam jika dibuang ke resistor rem tanpa DC bus bersama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor ultrasonik tepi pita (web guide).</p>
  <h4>Keterkaitan</h4><p>Contoh konkret aplikasi pengereman regeneratif dari Bab 2 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rem cakram pneumatik untuk menahan tegangan gulungan kecepatan tinggi sehingga panas dan aus cepat.</p>
  </details>
  <details>
  <summary><h3>C. Penggerak mesin cetak offset dan rotogravure</h3></summary>
  <p><strong>Catatan:</strong> Menjaga registrasi warna presisi selama akselerasi dan deselerasi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kesesuaian respons torsi motor DC terhadap akurasi registrasi cetak.</p>
  <h4>Poin bahasan</h4><p>Mencegah pergeseran warna antar-silinder saat kecepatan berubah [S5]; torsi awal mulus untuk menghindari bekas garis (banding) pada cetakan; keandalan pengoperasian 24 jam nonstop (S1).</p>
  <h4>Definisi &amp; notasi</h4><p>e_reg = deviasi posisi keliling silinder (mm); target tipikal ≤ ±0,05 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan ramp percepatan halus dan periksa kekakuan kopling mekanis antar-silinder cetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder cetak berdiameter 0,30 m (keliling 942,5 mm) menoleransi kesalahan registrasi ±0,05 mm, yang setara deviasi sudut ±0,019° (±0,00033 rad). Latihan: hitung resolusi minimum encoder untuk memantau 10× lebih halus dari batas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kimia tinta maupun sistem pengeringan UV.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kelompok aplikasi sinkronisasi pita kontinu.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan backlash gearbox ketika menghubungkan encoder ke sisi motor alih-alih sisi silinder.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh debu serat dan zat kimia pada motor DC tekstil dan kertas</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan proteksi selubung motor terhadap serat mudah terbakar dan uap korosif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan desain ventilasi dan jadwal pembersihan debu serat pada komutator.</p>
  <h4>Poin bahasan</h4><p>Bahaya penumpukan serat kapas/kertas pada sikat dan celah udara yang memicu kebakaran percikan [S4]; penggunaan motor TEFC/IP55 atau udara bertekanan bersih dari luar ruang produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>P_cool = aliran pendinginan terfiltrasi; risiko percikan sikat pada lingkungan berdebu mudah terbakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih penutup IP55 dengan saluran udara luar (ducted air) berfilter ganda; lakukan inspeksi penumpukan debu di rumah sikat secara mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang pengering kertas memiliki suhu ambien 45 °C dan kelembapan 85% RH; motor DC berisolasi F memerlukan derating beban sekitar 5% dan pemantauan suhu bantalan di bawah 85 °C [S3][S4]. Latihan: sebutkan mengapa motor DC sikat tidak boleh dipasang di area pelarut tinta mudah meledak tanpa sertifikasi tahan ledakan (Ex).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar klasifikasi zona ATEX/IECEx secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan keselamatan kerja Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menghisap udara pendingin langsung dari sekitar mesin pencabik kapas tanpa saringan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi komparatif motor DC vs motor AC VFD untuk lini kertas modern</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kerangka objektif kapan mempertahankan motor DC lama dan kapan beralih ke AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menimbang biaya pemeliharaan sikat terhadap investasi penggantian mekanis dan drive.</p>
  <h4>Poin bahasan</h4><p>Keunggulan kontrol torsi nol-kecepatan dan keandalan drive DC yang sudah terpasang [S5]; biaya penggantian sikat dan pembersihan komutator tahunan; efisiensi penggerak AC modern untuk proyek lini baru.</p>
  <h4>Definisi &amp; notasi</h4><p>TCO = C_capex + C_energy + C_maint (selama 10 tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total biaya kepemilikan 10 tahun untuk opsi (a) pertahankan DC + retrofit drive digital, vs (b) ganti total ke motor AC + VFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini kertas memiliki 12 motor DC sehat dengan biaya perawatan sikat Rp 6 juta/motor/tahun (Rp 72 juta/tahun). Mengganti total ke AC memerlukan Rp 1,8 miliar, sedangkan retrofit drive DC digital hanya Rp 480 juta. Dalam jangka 5 tahun, retrofit drive DC sering kali jauh lebih ekonomis selama kondisi isolasi motor baik. Latihan: sebutkan dua kondisi fisik motor yang memaksa penggantian total ke AC.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung nilai depresiasi perpajakan peralatan pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan keputusan retrofit di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengganti motor DC yang masih sehat tanpa menganalisis sisa umur isolasi dan ketersediaan suku cadang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Aplikasi Mesin DC pada Traksi Listrik dan Transportasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lokomotif, kereta rel listrik (KRL), trem, serta kendaraan industri bertenaga baterai (forklift dan golf cart).</p>
  <details>
  <summary><h3>A. Kurva traksi kecepatan-gaya tarik kereta dan lokomotif DC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebutuhan gaya tarik maksimum saat start dan penurunan bertahap di kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung gaya traksi awal dan daya maksimum lokomotif DC.</p>
  <h4>Poin bahasan</h4><p>Keunggulan klasik motor DC seri untuk traksi: torsi sangat tinggi saat berhenti (0 rpm) dan daya mendekati konstan pada rentang laju menengah [S5]; batasan adhesi antara roda baja dan rel baja [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>F_t,max = μ_adh · m_adh · g (N); P_trac = F_t · v (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan gaya traksi elektrik dari kurva torsi motor dengan batas adhesi μ_adh (umumnya 0,20–0,30 pada rel kering) agar roda tidak selip.</p>
  <h4>Contoh &amp; latihan</h4><p>Lokomotif bermassa adhesi 80 ton dengan μ_adh = 0,25 memiliki batas gaya tarik maksimum F_t,max = 0,25 × 80.000 × 9,81 = 196,2 kN. Pada kecepatan 12 m/s (43,2 km/jam), daya traksi di rel mencapai 2,35 MW. Latihan: hitung gaya tarik batas saat rel basah (μ_adh turun ke 0,15).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pensinyalan otomatis kereta maupun suspensi bogie.</p>
  <h4>Keterkaitan</h4><p>Penerapan skala besar motor DC seri dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan batas arus motor melebihi batas adhesi sehingga roda hanya berputar selip dan merusak rel.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi seri-paralel dua dan empat motor traksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik klasik menggandakan efisiensi asut pada kereta listrik DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan rugi resistor asut antara konfigurasi seri penuh dan paralel penuh.</p>
  <h4>Poin bahasan</h4><p>Pada awal start, motor dihubungkan seri sehingga tiap motor menerima separuh tegangan suplai dan rugi resistor jauh lebih kecil [S1]; saat kecepatan meningkat, konfigurasi dialihkan ke paralel untuk mencapai tegangan dan kecepatan penuh [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi start seri ≈ 1/2 dari rugi start paralel pada profil akselerasi identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan transisi jembatan (bridge transition) agar tidak ada jeda kehilangan torsi saat berpindah dari hubungan seri ke paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua motor traksi berating 750 V pada jaringan catenary 750 V dihubungkan seri saat start (masing-masing menerima hingga 375 V pada kecepatan setengah) lalu dialihkan paralel pada kecepatan penuh (masing-masing menerima 750 V). Hal ini memangkas energi hilang di resistor asut hingga 50%! Latihan: hitung arus jaringan total saat seri vs paralel jika tiap motor menarik I_a = 200 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol chopper IGBT modern (dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan arsitektur historis armada KRL klasik di dunia dan Indonesia.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tegangan motor tanpa membedakan koneksi seri 2 motor vs paralel 2 motor.</p>
  </details>
  <details>
  <summary><h3>C. Pengereman regeneratif dan rheostatik pada kereta listrik</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan energi kinetik kereta saat deselerasi atau menuruni lereng panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung energi pengereman yang tersedia saat kereta melambat.</p>
  <h4>Poin bahasan</h4><p>Pada jalur menanjak-menurun, motor DC menjadi generator yang menyerap energi kinetik/potensial [S5]; kelebihan energi dikirim ke catenary DC (regeneratif) jika ada kereta lain menyerap, atau dialihkan ke resistor atap (rheostatik) agar tegangan saluran tidak melonjak.</p>
  <h4>Definisi &amp; notasi</h4><p>E_kin = 0,5 · m_train · (v_1² − v_2²) (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi kinetik total yang harus diserap selama deselerasi, kurangi rugi aerodinamika/gesekan, lalu periksa apakah substation atau resistor atap mampu menerimanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kereta bermassa 200 ton melambat dari 20 m/s (72 km/jam) ke berhenti (0 m/s). Energi kinetiknya adalah E_kin = 0,5 × 200.000 × 400 = 40 MJ (11,1 kWh). Jika waktu rem 25 detik, daya pengereman rata-rata mencapai 1,6 MW. Latihan: bila 70% diserap sistem regeneratif, berapa energi terbuang ke resistor rem?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain gardu penyearah traksi bolak-balik (reversible substation).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan manajemen energi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mematikan pengereman rheostatik saat catenary kehilangan daya penyerap sehingga tegangan kereta melonjak tajam.</p>
  </details>
  <details>
  <summary><h3>D. Kendaraan listrik industri bertenaga baterai (forklift, AGV, dan troli tambang)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aplikasi motor DC tegangan rendah 24 V–80 V dengan kendali chopper PWM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengestimasi kapasitas baterai (Ah) untuk satu shift operasional forklift listrik.</p>
  <h4>Poin bahasan</h4><p>Karakteristik motor seri atau PMDC tegangan rendah (24 V, 48 V, 80 V) untuk forklift gudang [S5]; efisiensi tinggi chopper PWM frekuensi 5–20 kHz menggantikan resistor asut [S5]; manfaat pengereman regeneratif memperpanjang jarak tempuh per pengisian.</p>
  <h4>Definisi &amp; notasi</h4><p>C_bat (Ah) = (E_shift / (V_bat · η_sys · DoD)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi per siklus angkat-jalan forklift, kalikan jumlah siklus per shift, lalu bagi dengan tegangan baterai dan kedalaman pengosongan maksimum (DoD ≈ 0,80).</p>
  <h4>Contoh &amp; latihan</h4><p>Forklift 48 V membutuhkan energi bersih 14 kWh per shift 8 jam dengan efisiensi sistem 0,82 dan DoD maksimum 0,80. Kapasitas baterai minimum adalah 14.000 / (48 × 0,82 × 0,80) = 444,6 Ah (pilih standar 48 V / 500 Ah). Latihan: hitung jam kerja tersisa jika kapasitas aktual baterai menurun menjadi 80% akibat usia.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen BMS sel litium-ion secara kimia.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan traksi rel daya besar ke kendaraan baterai tegangan rendah.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitas baterai tanpa memperhitungkan batas DoD 80% sehingga umur pakai baterai cepat turun.</p>
  </details>
  <details>
  <summary><h3>E. Sistem catu daya kontak (catenary/third rail) dan proteksi surja traksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kualitas tegangan saluran DC traksi yang berfluktuasi lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi batas toleransi tegangan dan fungsi arrester surja pada motor traksi.</p>
  <h4>Poin bahasan</h4><p>Standar tegangan catenary DC nominal 750 V atau 1.500 V dengan variasi umum −30% hingga +20%; transien surja akibat pelepasan pantograf; penggunaan filter LC dan surge arrester di input motor [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_min ≈ 0,7 × V_n; V_max ≈ 1,2 × V_n (fluktuasi akibat kereta lain berakselerasi atau mengerem).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan desain isolasi motor dan batas tegangan semikonduktor drive memiliki margin aman di atas tegangan puncak +20% plus lonjakan transient.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan traksi nominal 1.500 V DC, tegangan di pantograf dapat turun hingga 1.050 V saat beban puncak dan naik hingga 1.800 V saat ada kereta lain mengerem regeneratif. Latihan: mengapa komponen konverter biasanya diberi rating tegangan 2.500–3.300 V?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan geometri mekanis suspensi pantograf.</p>
  <h4>Keterkaitan</h4><p>Berakhir pada transisi ke analisis sistem catu dan keandalan Bab 14 dan 16.</p>
  <h4>Kesalahan umum</h4><p>Mendesain motor dan drive hanya untuk tegangan 1.500 V tepat tanpa margin surja saluran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Generator DC dan Sistem Catu Daya Industri Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan generator DC di industri modern: pengujian mesin, eksitasi alternatif, dan sistem daya cadangan tegangan DC.</p>
  <details>
  <summary><h3>A. Generator DC sebagai dinamometer uji beban motor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengubah mesin DC menjadi beban terkontrol untuk menguji motor lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung torsi poros dan daya resirkulasi pada sistem uji back-to-back (Hopkinson).</p>
  <h4>Poin bahasan</h4><p>Generator DC dipasang satu poros dengan motor uji untuk menyerap daya mekanis [S1]; kalibrasi rugi daya mekanis dan elektrik untuk akurasi pengukuran efisiensi [S2]; penghematan listrik tinggi dengan uji regeneratif back-to-back.</p>
  <h4>Definisi &amp; notasi</h4><p>T_m = P_gen / (η_gen · ω) (N·m); P_net = daya tambahan hanya sebesar total rugi dua mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur arus medan generator beban untuk mengubah torsi pengereman secara halus tanpa mengganggu sumber mekanis utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor uji 50 kW diputar pada 1.500 rpm (157,1 rad/s) membebani generator DC efisiensi 88%. Daya listrik yang dihasilkan generator adalah 44 kW dan torsi poros terukur 50.000 / 157,1 = 318,3 N·m. Latihan: jika daya listrik tersebut dikembalikan ke DC bus suplai motor uji, berapa daya bersih yang harus dipasok jala-jala PLN (12 kW jika rugi total 12 kW)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamometer eddy-current maupun transduser torsi piezoelektrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip generator DC Buku 02 ke ruang uji laboratorium industri.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efisiensi generator saat menghitung torsi poros motor hanya dari pembacaan wattmeter listrik.</p>
  </details>
  <details>
  <summary><h3>B. Generator DC penguat terpisah untuk pengelasan busur dan pelapisan logam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebutuhan kurva tegangan-arus menurun tajam (drooping) untuk stabilitas busur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan karakteristik generator las DC (constant current) vs pelapisan listrik (low-voltage high-current).</p>
  <h4>Poin bahasan</h4><p>Aplikasi elektroplating menuntut tegangan sangat rendah (6–24 V) namun arus ribuan ampere [S1]; mesin las busur butuh karakteristik tegangan jatuh cepat saat terjadi hubung singkat elektroda [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_t = E_0 − k_d · I_a (karakteristik jatuh tegangan terkendali).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan generator kompon diferensial atau kontrol arus tertutup agar lonjakan arus saat elektroda menyentuh benda kerja tetap aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanki elektroplating tembaga membutuhkan 12 V DC pada arus 2.500 A. Daya listrik DC yang diperlukan adalah 12 × 2.500 = 30 kW; dengan rugi sikat jatuh tegangan 2 V total, rugi panas sikat sendiri mencapai 2 × 2.500 = 5 kW! Latihan: mengapa industri elektroplating modern beralih ke penyearah switching frekuensi tinggi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi kimia oksidasi-reduksi elektrolit tangki.</p>
  <h4>Keterkaitan</h4><p>Contoh spesialisasi non-mekanis mesin DC industri.</p>
  <h4>Kesalahan umum</h4><p>Memakai generator shunt biasa untuk pengelasan busur sehingga arus singkat merusak belitan jangkar.</p>
  </details>
  <details>
  <summary><h3>C. Sistem eksiter DC putar (rotating exciter) pada generator sinkron besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran historis dan cadangan mesin DC sebagai pemasok arus medan pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kapasitas daya eksiter DC berdasarkan kebutuhan arus medan alternator.</p>
  <h4>Poin bahasan</h4><p>Generator DC penguat terpisah satu poros memasok arus eksitasi DC melalui cincin selip ke rotor alternator [S1]; regulasi tegangan jala-jala melalui pengaturan arus medan kecil milik eksiter [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_exc = V_f · I_f (kW), biasanya 0,5%–2% dari daya semu MVA alternator utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tegangan ceiling eksiter (umumnya 1,5–2,0 × V_f nominal) untuk memaksa arus medan naik cepat saat terjadi gangguan jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Alternator 20 MVA memerlukan daya eksitasi nominal 120 kW (240 V, 500 A). Jika ceiling ratio ditetapkan 1,8, maka eksiter harus mampu memberikan tegangan singkat hingga 432 V selama gangguan. Latihan: sebutkan keunggulan eksiter brushless AC dibanding eksiter DC bersikat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan AVR IEEE tipe ST1A.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju buku Mesin Sinkron dan Generator (Buku 07).</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus sikat eksiter berkapasitas kecil sehingga mengabaikan perawatan keausan karbonnya.</p>
  </details>
  <details>
  <summary><h3>D. Pemulihan energi sistem tegangan DC bus pabrik dan penyimpan energi</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan generator DC pengereman dengan bank superkapasitor atau baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kapasitas kapasitor yang dibutuhkan untuk menyerap lonjakan energi pengereman.</p>
  <h4>Poin bahasan</h4><p>Penggunaan ultrakapasitor untuk menyimpan energi puncak deselerasi hoist/derek dalam 10–30 detik dan melepasnya kembali saat akselerasi [S5]; menstabilkan tegangan DC link pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>E_cap = 0,5 · C · (V_max² − V_min²) (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan energi satu siklus penurunan beban derek, tetapkan jendela tegangan aman kapasitor (misal 650 V ke 450 V), lalu hitung kapasitansi C.</p>
  <h4>Contoh &amp; latihan</h4><p>Hoist menghasilkan energi regeneratif bersih 180 kJ tiap kali menurunkan beban. Jika bus DC diizinkan naik dari V_min = 500 V ke V_max = 650 V, maka kapasitansi yang dibutuhkan adalah C = (2 × 180.000) / (650² − 500²) = 360.000 / 172.500 = 2,09 F. Latihan: hitung energi tersimpan jika tegangan maksimum dibatasi 600 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian balancer sel superkapasitor.</p>
  <h4>Keterkaitan</h4><p>Meneruskan konsep penyimpanan energi ke Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor elektrolit kecil standar yang langsung meledak akibat tegangan berlebih saat pengereman.</p>
  </details>
  <details>
  <summary><h3>E. Batasan operasi generator DC modern dan kriteria peralihan ke elektronika daya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan tegas kapan generator DC masih relevan secara teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi trade-off efisiensi, kebisingan, dan suku cadang generator DC vs penyearah solid-state.</p>
  <h4>Poin bahasan</h4><p>Rugi gesek sikat dan perawatan mekanis membuat generator DC kalah efisien dari penyearah IGBT/SCR untuk konversi AC-ke-DC statis [S5]; generator DC tetap berguna pada sistem uji torsi dua arah sederhana dan aplikasi retro.</p>
  <h4>Definisi &amp; notasi</h4><p>η_rect ≈ 0,96–0,98 vs η_MG ≈ 0,80–0,85.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih rugi listrik tahunan dan biaya pemeliharaan sikat terhadap biaya modal penggantian ke konverter statis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pasokan DC kontinu 100 kW selama 6.000 jam/tahun, sistem M-G set (η = 0,82) mengonsumsi 731.707 kWh, sementara penyearah solid-state (η = 0,97) hanya 618.557 kWh (hemat 113.150 kWh/tahun). Latihan: hitung penghematan biaya pada tarif Rp 1.500/kWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar harmonisa IEEE 519 sisi suplai AC penyearah.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok aplikasi mesin DC sebagai generator sebelum masuk ke analisis termal Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengganti M-G set yang berfungsi menyimpan inersia kejut tanpa menambahkan filter/kapasitor pada drive solid-state baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Siklus Kerja, Analisis Termal, dan Derating Motor Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan profil beban intermiten industri dengan perhitungan arus ekuivalen RMS, konstanta waktu termal, dan faktor derating lingkungan.</p>
  <details>
  <summary><h3>A. Penerapan sepuluh kode siklus kerja IEC 60034-1 (S1 sampai S10)</h3></summary>
  <p><strong>Catatan:</strong> Memilih kode duty cycle akurat sesuai profil operasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan profil beban nyata ke kode S1 hingga S10 beserta parameter pelengkapnya.</p>
  <h4>Poin bahasan</h4><p>Definisi lengkap IEC 60034-1: S1 kontinu, S2 waktu pendek, S3 periodik intermiten, S4 periodik dengan start, S5 periodik dengan rem elektrik, S6 kontinu beban intermiten, S7/S8 kontinu perubahan beban/kecepatan, S9/S10 non-periodik dan beban diskrit [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>CDF = t_load / (t_load + t_rest); J_m dan J_load wajib dinyatakan pada kode S4, S5, S7, S8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek apakah motor mencapai keseimbangan suhu. Langkah 2: cek apakah ada waktu istirahat. Langkah 3: cek apakah panas start/rem elektrik dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin press beroperasi 2 s akselerasi, 5 s tekan, 3 s diam berulang terus dengan inersia beban besar. Karena tidak mencapai keseimbangan termal dan arus start dominan, kode yang benar adalah S4 70% dengan nilai J_m dan J_load tercantum di pelat nama [S3]. Latihan: tentukan kode untuk pompa air yang jalan konstan 10 jam penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur uji laboratorium verifikasi kurva kenaikan suhu IEEE Std 113.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan pengantar singkat dari Bab 1 dan Bab 6 ke seluruh mesin DC industri.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan energi disipasi pengereman elektrik sehingga memilih S4 padahal siklus sebenarnya adalah S5.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan arus ekuivalen RMS (I_rms) dan verifikasi beban termal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus kontinu ekivalen yang menghasilkan panas tembaga sama dengan siklus intermiten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung I_rms untuk siklus beban bertingkat termasuk fase diam tanpa pendinginan.</p>
  <h4>Poin bahasan</h4><p>Panas rugi tembaga sebanding kuadrat arus (I²·R) [S1]; pada fase diam (ω = 0) kipas poros berhenti sehingga waktu istirahat dihitung bobot pendinginan lebih rendah (k_cool ≈ 0,3–0,5 untuk self-cooled) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>I_rms = √( Σ(I_k² · t_k) / (Σ t_run + k_cool · Σ t_rest) ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan arus tiap segmen aktif, kurangi bobot waktu diam jika motor self-cooled (k_cool = 0,4) atau pakai k_cool = 1,0 jika ber-blower eksternal IC416.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor self-cooled bekerja 30 s pada 120 A, 30 s pada 60 A, lalu diam 60 s (k_cool = 0,5). Maka I_rms = √((120²×30 + 60²×30) / (60 + 0,5×60)) = √((432000 + 108000)/90) = √6000 = 77,5 A. Latihan: hitung ulang I_rms jika motor memakai blower eksternal (k_cool = 1,0 → 67,1 A).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perubahan resistansi belitan akibat koefisien suhu tembaga.</p>
  <h4>Keterkaitan</h4><p>Alat utama pemeriksaan ukuran motor untuk Bab 5, 6, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata linier arus sehingga menghasilkan nilai jauh di bawah arus pemanasan RMS sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Model termal orde-1 dan estimasi waktu hidup isolasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kenaikan dan penurunan suhu eksponensial serta hukum Arrhenius isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung suhu puncak belitan pada siklus kerja pendek S2.</p>
  <h4>Poin bahasan</h4><p>Konstanta waktu termal pemanasan τ_h berbeda dari pendinginan τ_c ketika kipas mati [S3]; aturan praktis penurunan umur isolasi menjadi separuh setiap kenaikan suhu 10 °C di atas batas kelas (hukum Montsinger/Arrhenius).</p>
  <h4>Definisi &amp; notasi</h4><p>θ(t) = θ_ss · (1 − e^(−t/τ_h)); L = L_0 · 2^(−(θ − θ_rated)/10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi suhu akhir di titik puncak siklus; pastikan tidak melampaui batas kenaikan kelas isolasi (105 K untuk kelas F pada metode kenaikan suhu resistansi di ambien 40 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor memiliki θ_ss = 120 K dan τ_h = 40 menit. Setelah beroperasi S2 selama 30 menit dari kondisi dingin, kenaikan suhu adalah 120 × (1 − e^(−30/40)) = 120 × 0,5276 = 63,3 K. Latihan: berapa kira-kira sisa umur isolasi relatif jika motor dipaksa bekerja terus 10 °C di atas batas kelasnya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan termal jaringan lumped multi-node stator-rotor.</p>
  <h4>Keterkaitan</h4><p>Mendukung penetapan setelan proteksi beban lebih termal di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konstanta waktu termal kumparan tembaga (menit) dengan blok besi stator (jam) pada arus kejut pendek.</p>
  </details>
  <details>
  <summary><h3>D. Derating ketinggian lokasi, suhu ambien, dan kecepatan rendah</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan daya nominal pelat nama dengan kondisi instalasi lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung daya efektif motor DC pada ambien di atas 40 °C atau ketinggian di atas 1.000 m dpl.</p>
  <h4>Poin bahasan</h4><p>Standar IEC 60034-1 mengasumsikan ambien ≤ 40 °C dan ketinggian ≤ 1.000 m dpl [S4]; udara tipis mengurangi kapasitas kalor pendinginan (derating tipikal ~0,5%–1% tiap 100 m di atas 1.000 m); ambien tinggi mengurangi margin ΔT belitan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_eff = P_n · k_amb · k_alt · k_speed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan daya nominal dengan faktor derating suhu ambien, ketinggian, dan aliran udara kecepatan rendah sebelum membandingkan dengan kebutuhan daya beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor derek 40 kW dipasang di tambang dataran tinggi 2.500 m dpl (derating ketinggian 15% → k_alt = 0,85) dengan suhu ambien ruang mesin 45 °C (k_amb = 0,95). Daya kontinu efektifnya turun menjadi 40 × 0,85 × 0,95 = 32,3 kW. Latihan: hitung ulang jika lokasi di tepi laut 40 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derating kelembapan garam maritim (sudah di Bab 6).</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak validasi spesifikasi pengadaan motor di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor rating standar pada lokasi 2.500 m dpl tanpa derating sehingga cepat trip termal.</p>
  </details>
  <details>
  <summary><h3>E. Sensor suhu tertanam (PTC, NTC, PT100) dan koordinasi trip</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pemantauan suhu langsung belitan dengan pengaman penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis sensor suhu yang sesuai untuk proteksi alarm dan trip.</p>
  <h4>Poin bahasan</h4><p>PT100/RTD memberikan kurva linier kontinu untuk pemantauan tren panas [S4]; PTC melonjak resistansinya drastis di suhu ambang (trip digital); lokasi pemasangan sensor terbaik pada lilitan bantu (interpoles) dan kepala kumparan jangkar/medan.</p>
  <h4>Definisi &amp; notasi</h4><p>R_PT100(T) = 100 · (1 + 0,00385 · T) Ω (pendekatan linier 0–150 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan alarm pada suhu batas −15 °C dan trip pada batas maksimum kelas isolasi (misal 155 °C untuk kelas F).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor PT100 pada belitan medan membaca resistansi 146,2 Ω. Menggunakan pendekatan linier, suhu terukur adalah ((146,2/100) − 1) / 0,00385 = 120 °C. Latihan: apakah suhu 120 °C masih aman untuk isolasi kelas F (batas 155 °C)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi slip-ring nirkabel pemantauan suhu rotor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sistem proteksi elektronik di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasang sensor PTC di casing luar motor yang lambat merespons panas inti belitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Elektronika Daya dan Kendali Kecepatan Modern untuk Mesin DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konverter penyearah SCR dan chopper DC-DC PWM beserta strategi loop kendali kaskade untuk beban industri.</p>
  <details>
  <summary><h3>A. Pemilihan konverter SCR (1-fasa/3-fasa) vs chopper PWM IGBT</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi, riak arus, dan dinamika konverter DC industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih topologi konverter yang sesuai dengan daya motor dan kebutuhan presisi.</p>
  <h4>Poin bahasan</h4><p>Konverter SCR 3-fasa jembatan penuh ekonomis untuk daya puluhan kW hingga megawatt [S5]; chopper IGBT frekuensi 5–20 kHz menghasilkan riak arus sangat rendah dan respon cepat untuk aplikasi servo/baterai [S5]; faktor bentuk (form factor) arus SCR memengaruhi panas motor.</p>
  <h4>Definisi &amp; notasi</h4><p>V_d = (3√2 / π) · V_LL · cos α ≈ 1,35 · V_LL · cos α (penyearah 3-fasa jembatan penuh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tegangan DC maksimum V_d0 pada α = 0°, pastikan melebihi tegangan nominal motor, lalu periksa kebutuhan choke perata riak bila FF lebih dari 1,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyearah 3-fasa 400 V AC menghasilkan V_d0 = 1,35 × 400 = 540 V DC. Untuk memasok motor DC 440 V, sudut penyalaan nominal adalah cos α = 440 / 540 = 0,815 → α ≈ 35,4°. Latihan: hitung tegangan output rata-rata saat sudut penyalaan dimundurkan ke α = 60° (270 V).</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis spektrum harmonisa arus AC orde 5, 7, 11, 13.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perangkat keras modern pengganti resistor asut Bab 3 dan Ward-Leonard Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai penyearah 1-fasa setengah terkendali (FF tinggi) tanpa memeriksa kenaikan panas motor DC baterai.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur jembatan ganda 4Q (dual converter) tanpa dan dengan arus sirkulasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme peralihan jembatan maju dan mundur saat membalik torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan logika switching circulating-current vs circulating-current-free.</p>
  <h4>Poin bahasan</h4><p>Dual converter menggunakan dua jembatan anti-paralel terhubung ke jangkar [S5]; mode tanpa arus sirkulasi (non-circulating) memakai dead-time singkat (2–5 ms) saat arus melintasi nol untuk menghemat induktor; mode dengan arus sirkulasi memberi respon kontinu di sekitar torsi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>t_dead ≈ 2–5 ms (deteksi arus nol sebelum memicu jembatan lawan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sinyal arus nol terkonfirmasi sebelum mengaktifkan pulsa jembatan berlawanan agar tidak terjadi hubung singkat antar-fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dual converter 3-fasa tanpa arus sirkulasi, waktu mati 3 ms mencegah konduksi silang antar-thyristor jembatan positif dan negatif saat pembalikan torsi cepat di rolling mill. Latihan: sebutkan kerugian utama jika memilih mode dengan arus sirkulasi kontinu (memerlukan reaktor besar dan menambah rugi panas).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan gelombang arus instan per thyristor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain 4Q Bab 2 ke perangkat keras drive nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengubah jembatan maju ke mundur secara instan tanpa verifikasi zero-current sehingga memutus sekering cepat semikonduktor.</p>
  </details>
  <details>
  <summary><h3>C. Struktur kendali kaskade: loop dalam arus dan loop luar kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan pemisahan bandwidth loop arus cepat dan loop kecepatan lebih lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan hierarki PI kontroler serta batas saturasi arus jangkar.</p>
  <h4>Poin bahasan</h4><p>Loop arus dalam (bandwidth tinggi, waktu respons beberapa ms) menjaga torsi dan melindungi motor dari arus lebih [S5]; loop kecepatan luar (PI dengan anti-windup) mengeluarkan referensi arus I_ref [S5]; kompensasi anti-windup selama akselerasi.</p>
  <h4>Definisi &amp; notasi</h4><p>I_ref = sat(K_p,ω · e_ω + K_i,ω · ∫ e_ω dt, ±I_lim).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tala (tune) loop arus terlebih dahulu dengan mengunci poros atau membatasi kecepatan, baru tala loop kecepatan dengan bandwidth 5–10× lebih rendah dari loop arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor dengan konstanta waktu elektrik τ_e = 15 ms ditala dengan bandwidth loop arus ~100 Hz (respons ~3 ms). Maka bandwidth loop kecepatan aman ditetapkan sekitar 10–15 Hz agar kedua loop tidak saling berosilasi. Latihan: mengapa anti-windup mutlak diperlukan saat hoist berakselerasi penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis stabilitas akar posisi (root locus) domain diskrit z.</p>
  <h4>Keterkaitan</h4><p>Dasar penyetelan presisi pada lift (Bab 7), rolling mill (Bab 8), dan mesin kertas (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menala penguatan proporsional loop kecepatan terlalu tinggi sebelum loop arus stabil.</p>
  </details>
  <details>
  <summary><h3>D. Pilihan sensor umpan balik kecepatan dan akurasi regulasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan armature voltage feedback, tachometer DC, dan encoder inkremental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih sensor umpan balik sesuai target akurasi regulasi kecepatan proses.</p>
  <h4>Poin bahasan</h4><p>Armature voltage feedback (estimasi ω ≈ (V_a − I_a R_a)/K_e): murah tanpa sensor poros, akurasi ±1%–3% [S5]; tachometer analog: ±0,1%–0,5%; encoder optik/magnetik: ±0,01%–0,05% [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>ω_est = (V_a − I_a · R_a) / K_e (rad/s); kompensasi IR drop sangat sensitif terhadap suhu R_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih armature voltage feedback hanya untuk kipas/pompa; gunakan encoder inkremental kuadratur untuk derek presisi, lift, dan lini kertas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor dengan R_a = 0,2 Ω pada arus 100 A mengalami jatuh tegangan 20 V (di tegangan nominal 400 V). Jika suhu menaikkan R_a 25% menjadi 0,25 Ω, kesalahan kompensasi IR drop sebesar 5 V memicu kesalahan estimasi kecepatan 1,25%. Latihan: tentukan sensor umpan balik untuk aplikasi draw mesin kertas berakurasi 0,05%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kabel shielded dan grounding anti-noise encoder.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan leveling lift Bab 7 dan sinkronisasi mesin kertas Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai armature voltage feedback pada hoist dengan beban berubah cepat yang membutuhkan leveling presisi.</p>
  </details>
  <details>
  <summary><h3>E. Field-weakening otomatis dan koordinasi batas tegangan jangkar</h3></summary>
  <p><strong>Catatan:</strong> Mengatur perpindahan halus antara zona torsi konstan dan daya konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mekanisme loop pengatur tegangan EMF yang mengurangi arus medan di atas kecepatan dasar.</p>
  <h4>Poin bahasan</h4><p>Saat ω melewati ω_base, V_a mencapai batas nominal sementara loop medan menurunkan I_f untuk menjaga E_a ≈ V_a,n [S5]; proteksi batas minimum arus medan I_f,min agar tidak melampaui batas komutasi atau kecepatan mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>V_a,max = nominal motor; I_f ≥ I_f,min (batas aman pelemahan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan regulator medan berbasis tegangan EMF hanya saat ω ≥ ω_base; pasang batas bawah perangkat keras untuk arus medan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor berkecepatan dasar 1.000 rpm (V_a = 440 V, I_f = 4,0 A) dinaikkan ke 2.000 rpm. Regulator otomatis menjaga E_a = 440 V dan memangkas I_f menjadi sekitar 2,0 A (dengan memperhitungkan saturasi magnetik bisa sedikit di atas 1,7 A). Latihan: apa akibatnya jika beban mendadak berat ketika motor sedang bekerja di I_f = 2,0 A?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi nonlinearitas kurva magnetisasi berbasis lookup table.</p>
  <h4>Keterkaitan</h4><p>Penerapan kendali pelemahan medan untuk rolling mill (Bab 8) dan winder (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan arus medan dikurangi di bawah kecepatan dasar sehingga torsi asut anjlok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengereman Elektrik dan Efisiensi Energi Regeneratif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan pengereman dinamis, plugging, dan regeneratif secara kuantitatif serta menghitung pengembalian investasi unit regeneratif.</p>
  <details>
  <summary><h3>A. Analisis perbandingan energi pada pengereman dinamis, plugging, dan regeneratif</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ke mana energi kinetik dan potensial beban mengalir di tiap metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih metode pengereman paling hemat dan aman sesuai frekuensi siklus mesin.</p>
  <h4>Poin bahasan</h4><p>Pengereman dinamis membuang energi di resistor luar [S1]; plugging mengambil energi tambahan dari suplai sehingga disipasi panas paling besar (hingga 3× energi kinetik) [S2]; pengereman regeneratif mengembalikan energi ke bus DC atau jala-jala AC [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>E_dyn = E_k · (R_brk / (R_a + R_brk)); E_plug ≈ 3 · E_k (total panas); E_regen ≈ E_k · η_tot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung disipasi energi per siklus kalikan jumlah siklus per jam untuk mengevaluasi beban termal resistor vs keuntungan finansial regeneratif.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban berinersia menyimpan E_k = 100 kJ. Pada pengereman dinamis hampir 100 kJ menjadi panas di R_brk dan R_a; pada plugging total panas mencapai ~300 kJ; pada regeneratif (η_tot = 0,80) sekitar 80 kJ dikembalikan ke suplai. Latihan: sebutkan metode pengereman yang paling tepat untuk crane pelabuhan 20 siklus/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika kampas rem cakram hidraulik.</p>
  <h4>Keterkaitan</h4><p>Sintesis dari konsep pengereman pada Bab 2, 3, 5, 6, 7, dan 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan plugging berulang-ulang di siklus tinggi tanpa memperhitungkan panas ekstra tiga kali lipat pada jangkar.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan ukuran resistor pengereman dinamis (nilai Ω dan rating daya)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan hambatan dan daya kontinu/puncak resistor agar tidak putus terbakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai R_brk (Ω) dan daya rata-rata P_brk,avg (W) dari profil beban.</p>
  <h4>Poin bahasan</h4><p>Nilai R_brk ditentukan agar arus pengereman awal I_brk,0 tidak melebihi 1,5–2,0 × I_n [S2]; daya kontinu resistor dihitung dari energi per siklus dibagi waktu total siklus, bukan daya sesaat puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>R_brk = (E_a / I_brk,max) − R_a; P_avg = E_cycle / t_cycle (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan arus puncak pengereman aman. Langkah 2: hitung R_brk minimum. Langkah 3: hitung daya rata-rata kontinu dan verifikasi rating pulsa pendek (peak power rating).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 400 V, R_a = 0,4 Ω dengan E_a = 380 V dan batas I_brk,max = 120 A memerlukan R_a + R_brk ≥ 380/120 = 3,17 Ω → pilih R_brk = 2,8 Ω (I_brk,0 = 380/3,2 = 118,8 A). Jika E_cycle = 60 kJ tiap 60 s, maka P_avg = 1.000 W (pilih resistor minimal 1,5 kW untuk margin suhu). Latihan: hitung ulang I_brk,0 jika R_brk = 3,0 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang tata letak ventilasi kabinet panel resistor.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung pada derek dan hoist (Bab 5–6) serta motor seri (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Memilih resistor berdaya sama dengan daya puncak sesaat sehingga biaya dan ukuran membengkak sepuluh kali lipat, atau sebaliknya terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Syarat elektrik agar pengereman regeneratif bekerja stabil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi tegangan dan polaritas yang memungkinkan daya mengalir balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengecek kondisi E_a lebih besar dari V_t (atau inversi sudut penyalaan SCR) untuk regenerasi.</p>
  <h4>Poin bahasan</h4><p>Pada catu DC konstan, regenerasi hanya terjadi bila EMF balik E_a melampaui tegangan terminal V_t (atau pada jembatan SCR saat α > 90° dengan arah arus tetap) [S5]; risiko commutation failure jika jala-jala AC mendadak padam saat regenerasi.</p>
  <h4>Definisi &amp; notasi</h4><p>I_regen = (E_a − V_t) / R_a (bila E_a > V_t); V_d = 1,35 · V_LL · cos α (bernilai negatif untuk α > 90°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi jendela operasi tegangan jaringan, ketersediaan resistor pengaman darurat (crowbar/chopper) saat listrik PLN padam, dan koordinasi pemutus cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor dengan E_a = 420 V dan R_a = 0,5 Ω diturunkan tegangan suplai choppernya menjadi V_t = 380 V. Arus regeneratif yang mengalir kembali ke DC link adalah (420 − 380) / 0,5 = 80 A (daya balik 380 × 80 = 30,4 kW). Latihan: mengapa arus regeneratif akan berubah menjadi arus motoring jika V_t dinaikkan ke 440 V?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pencegahan commutation failure inverter jembatan penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori SCR Bab 14 ke aplikasi lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya bisa mengalir balik pada penyearah dioda biasa tanpa jembatan pembalik atau resistor rem.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan penghematan energi dan payback period sistem regeneratif</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan finansial retrofit unit regeneratif pada derek dan lift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung energi tahunan yang dipulihkan dan waktu balik modal (simple payback).</p>
  <h4>Poin bahasan</h4><p>Evaluasi jumlah siklus turun bermuatan per hari, hari kerja setahun, efisiensi pemulihan, dan tarif listrik industri [S5]; dampak pengurangan panas ruang panel mesin terhadap biaya AC/ventilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>E_year = E_regen,cycle · N_cycles/day · D_year (kWh/tahun); Payback = C_invest / (E_year · Tarif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan profil operasional terukur aktual (logger arus), bukan asumsi beban penuh 100% di setiap siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Derek pabrik bekerja 120 siklus/hari selama 300 hari/tahun (36.000 siklus/tahun) dengan energi regeneratif bersih 1,2 kWh/siklus → 43.200 kWh/tahun. Pada tarif Rp 1.500/kWh penghematannya Rp 64,8 juta/tahun. Jika biaya tambah modul regeneratif Rp 195 juta, simple payback ≈ 3,0 tahun. Latihan: hitung ulang payback jika tarif listrik naik ke Rp 1.800/kWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan nilai bunga diskonto NPV atau insentif pajak energi hijau.</p>
  <h4>Keterkaitan</h4><p>Mendukung studi kelayakan ekonomi di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh siklus selalu membawa beban maksimum sehingga menggelembungkan proyeksi penghematan.</p>
  </details>
  <details>
  <summary><h3>E. Sistem manajemen daya puncak (peak shaving) di industri beban siklis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan flywheel atau superkapasitor bersama mesin DC untuk meratakan beban PLN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mekanisme pengurangan biaya daya puncak (demand charge) lewat penyimpanan lokal.</p>
  <h4>Poin bahasan</h4><p>Integrasi energi regeneratif hoist dan rolling mill mengurangi daya puncak sesaat yang ditarik dari gardu induk [S5]; penurunan tagihan kVA maksimum bulanan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_grid,peak = P_load,peak − P_storage,discharge.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi durasi puncak (tipikal 5–20 detik) dari rekaman power analyzer, lalu sesuaikan ukuran kapasitor atau flywheel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik memiliki 4 derek yang sesekali berakselerasi bersamaan memicu puncak 450 kW selama 10 s (daya rata-rata pabrik hanya 180 kW). Dengan buffer DC bus bersama + superkapasitor yang memasok 200 kW puncak tersebut, tarikan puncak dari jaringan turun menjadi 250 kW. Latihan: sebutkan dampak positifnya terhadap jatuh tegangan lampu pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan skema tarif denda kVARh PLN.</p>
  <h4>Keterkaitan</h4><p>Melengkapi topik DC bus bersama dari Bab 6 dan 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya fokus pada penghematan kWh total tanpa menghitung potensi penghematan biaya demand charge.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sistem Proteksi Elektrik, Mekanis, dan Pengamanan Beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci koordinasi pengaman jangkar, medan, hubung singkat, kecepatan lebih, dan urutan interlock aman pada mesin DC industri.</p>
  <details>
  <summary><h3>A. Proteksi arus lebih dan hubung singkat (MCCB, fuse semikonduktor, dan OLR)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi proteksi termal beban lebih dari proteksi hubung singkat berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kurva trip dan nilai I²t fuse semikonduktor untuk melindungi drive DC.</p>
  <h4>Poin bahasan</h4><p>Sekering ultra-fast (aR/gR) untuk melindungi SCR/IGBT dari lonjakan hubung singkat di bawah 10 ms [S5]; relai beban lebih termal untuk melindungi belitan motor dari panas berlebih kontinu [S4]; pentingnya rating pemutusan DC (DC breaking capacity) pada MCCB.</p>
  <h4>Definisi &amp; notasi</h4><p>I²t_fuse kurang dari I²t_SCR (syarat koordinasi termal semikonduktor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa datasheet rating I²t SCR/IGBT terlebih dahulu, pilih fuse ultra-fast ber-I²t leleh lebih kecil, lalu pasang relai termal elektronik terkalibrasi sesuai I_n motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Thyristor drive memiliki batas I²t = 18.000 A²s. Fuse ultra-fast dipilih dengan total clearing I²t = 11.500 A²s pada tegangan operasi sehingga aman memutus arus gangguan sebelum sambungan silikon meleleh. Latihan: mengapa MCB/MCCB standar AC tidak aman dipakai memutus arus gangguan DC tegangan tinggi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis busur api (arc flash) NFPA 70E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengamanan perangkat keras drive di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai sekering lambat standar AC untuk melindungi drive SCR sehingga thyristor rusak lebih dulu saat hubung singkat.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi putus medan (field-loss relay) dan interlock eksitasi wajib</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kondisi runaway akibat hilangnya fluks medan pada penguat terpisah dan shunt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan logika penguncian kontaktor jangkar terhadap arus medan aktual.</p>
  <h4>Poin bahasan</h4><p>Arus medan harus aktif dan melampaui ambang aman sebelum jangkar boleh diberi tegangan [S1]; deteksi putus kabel medan, sikat longgar, atau kegagalan penyearah medan dalam waktu di bawah 100 ms [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_FLR,trip ≈ 0,65–0,75 × I_f,min; t_trip ≤ 100 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan kontak NO dari relai FLR seri dengan koil kontaktor utama jangkar dan sinyal enable drive.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor penguat terpisah memiliki arus medan 3,0 A pada kecepatan dasar dan 1,2 A saat pelemahan maksimum. Ambang trip FLR disetel pada 0,85 A (~71% I_f,min) sehingga tidak salah trip namun cepat memutus jika jalur medan terbuka. Latihan: apa yang terjadi jika kontak FLR di-bypass saat komisioning dan lupa dikembalikan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas redundansi sensor Hall dua kanal tingkat SIL 3.</p>
  <h4>Keterkaitan</h4><p>Menyatukan aturan proteksi medan dari Bab 4 dan Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sensor FLR di sisi tegangan AC suplai penyearah medan alih-alih sisi arus DC aktual belitan.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi kecepatan lebih (overspeed) elektrik dan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjaga integritas mekanis komutator dan rotor terhadap kerusakan gaya sentrifugal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang proteksi dua lapis untuk mencegah rotor meledak akibat kecepatan berlebih.</p>
  <h4>Poin bahasan</h4><p>Gaya sentrifugal naik sebanding kuadrat kecepatan (F_c ∝ ω²) [S2]; lapis pertama: alarm dan trip dari pembacaan encoder/tachometer di drive; lapis kedua: sakelar sentrifugal mekanis langsung di poros motor yang memutus kontaktor utama secara hard-wired.</p>
  <h4>Definisi &amp; notasi</h4><p>ω_alarm = 1,10 × ω_max; ω_trip = 1,15–1,25 × ω_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kedua lapis saat komisioning tanpa beban dengan menaikkan referensi kecepatan secara terkendali hingga trip aktif (dengan motor terlepas dari beban berbahaya).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor derek memiliki kecepatan kerja maksimum 1.200 rpm. Batas alarm drive disetel 1.320 rpm (110%), trip elektronik 1.440 rpm (120%), dan sakelar sentrifugal mekanis pada 1.500 rpm (125%). Latihan: berapa persentase kenaikan gaya sentrifugal pada 1.500 rpm dibanding 1.200 rpm ((1,25)² − 1 = +56,25%)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung batas tegangan tarik segmen tembaga komutator.</p>
  <h4>Keterkaitan</h4><p>Wajib pada motor seri (Bab 3), derek (Bab 5–6), dan lift (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu sumber sinyal encoder saja sehingga saat kopling encoder patah, kecepatan tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi gangguan tanah (ground fault) pada belitan jangkar dan medan</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kegagalan isolasi debu karbon yang menumpuk di komutator menuju rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan relai arus sisa / pemantau isolasi pada sistem DC terapung atau ditanahkan.</p>
  <h4>Poin bahasan</h4><p>Penumpukan debu karbon konduktif di sikat sering menyebabkan kebocoran isolasi bertahap ke bodi motor [S4]; deteksi kebocoran tanah dini mencegah hubung singkat dua titik yang merusak stator dan rotor.</p>
  <h4>Definisi &amp; notasi</h4><p>I_gf,alarm ≈ 30–100 mA (deteksi dini); R_ins,min ≥ 1 MΩ per kV tegangan operasi + 1 MΩ (panduan praktis IEEE 43).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau arus keseimbangan antara terminal positif dan negatif jangkar; catat nilai resistansi isolasi megger secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 440 V memiliki nilai standar minimum resistansi isolasi praktis 1,44 MΩ; tim perawatan menetapkan ambang peringatan pada 5 MΩ dan mewajibkan pengeringan/pembersihan jika turun di bawah 2 MΩ. Latihan: mengapa debu karbon tidak boleh dibersihkan dengan semprotan udara bertekanan tinggi ke dalam belitan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan standar pengujian tegangan tinggi hipot DC/AC.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan prosedur pemeliharaan preventif di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mereset trip ground fault berulang kali tanpa mengukur resistansi isolasi belitan terhadap rangka.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi penghentian darurat (E-stop kategori 0 dan kategori 1)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pemutusan listrik seketika vs pengereman terkendali sebelum rem mekanis mengunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kategori E-stop tepat untuk mesin derek, konveyor, dan rolling mill.</p>
  <h4>Poin bahasan</h4><p>Stop kategori 0 (uncontrolled stop): putus daya instan dan kunci rem mekanis (untuk bahaya sengatan listrik atau putus kabel); stop kategori 1 (controlled stop): perlambatan elektrik cepat terkendali lalu putus daya saat berhenti (untuk menghindari ayunan keras beban derek atau kerusakan mekanis) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori 0: t_cut ≈ seketika; Kategori 1: t_stop ≤ batas waktu aman sebelum energi diputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti penilaian risiko mesin (ISO 12100 / IEC 60204-1) untuk menentukan mana tombol E-stop yang memutus langsung dan mana yang melakukan deselerasi darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada hoist yang sedang mengangkat beban cair panas, menekan E-stop kategori 0 seketika akan menghentak keras rem mekanis dan menumpahkan beban. Maka dirancang E-stop kategori 1 yang mengerem elektrik maksimum selama 1,5 s sebelum rem mekanis mengunci penuh. Latihan: kapan kategori 0 tetap mutlak wajib?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan desain rangkaian safety relay dual-channel kategori 4.</p>
  <h4>Keterkaitan</h4><p>Mendukung standar keselamatan kerja Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan seluruh tombol E-stop sebagai input lunak PLC tanpa memutus koil kontaktor daya.</p>
  </details>
  <details>
  <summary><h3>F. Proteksi mekanis kopling geser (torque limiter) terhadap macet mendadak (jamming)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi poros dan gearbox dari lonjakan torsi destruktif saat beban tersangkut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan nilai slip kopling mekanis di atas torsi puncak akselerasi namun di bawah batas patah poros.</p>
  <h4>Poin bahasan</h4><p>Ketika benda asing mengganjal konveyor atau rolling mill, respon elektronik bisa terlambat menahan energi inersia rotor [S2]; penggunaan shear pin atau friction torque limiter memisahkan rotor dari beban secara aman.</p>
  <h4>Definisi &amp; notasi</h4><p>T_slip ≈ (1,2–1,3) × T_peak,operasi dan ≤ 0,8 × T_yield,poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang sensor kedekatan (proximity switch) di sisi beban kopling agar saat kopling selip atau pin patah, drive segera mematikan motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros transmisi memiliki torsi puncak akselerasi 500 N·m dan batas luluh mekanis 950 N·m. Kopling geser disetel selip pada 650 N·m (1,3× torsi operasi dan 68% batas luluh). Latihan: apa risiko jika baut shear pin yang patah diganti dengan baut baja berkekuatan lebih tinggi di lapangan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kelelahan fatik logam poros bertakik.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan proteksi menyeluruh sebelum masuk ke topik pengkabelan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengganti shear pin standar dengan baut baja keras sehingga merusak gigi gearbox saat terjadi macet berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Instalasi, Pengkabelan Daya, dan Integrasi Panel Penggerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu praktik lapangan penarikan kabel daya, pembumian, filtrasi EMI, dan penataan panel untuk sistem motor DC industri.</p>
  <details>
  <summary><h3>A. Pemilihan penampang kabel jangkar dan medan berdasarkan kuat hantar arus dan jatuh tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran kabel sesuai PUIL/IEC dan memastikan jatuh tegangan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ukuran penampang kabel daya jangkar agar ΔV tetap di bawah 2%–3%.</p>
  <h4>Poin bahasan</h4><p>Perhitungan kapasitas hantar arus kontinu (KHA) dengan koreksi suhu ambien dan pengelompokan kabel [S4]; verifikasi jatuh tegangan DC dua arah (pergi + pulang = 2L); penggunaan kabel serabut fleksibel untuk koneksi motor derek.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV_DC = 2 · L · I_a · ρ_Cu / A (V); ΔV% = (ΔV_DC / V_n) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih penampang berdasarkan syarat KHA terlebih dahulu, lalu cek ulang ΔV%; ambil ukuran terbesar di antara keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 440 V, I_a = 150 A berjarak L = 40 m dari panel drive (ρ_Cu = 0,021 Ω·mm²/m pada 75 °C). Dengan target ΔV ≤ 2% (8,8 V), maka A ≥ (2 × 40 × 150 × 0,021) / 8,8 = 28,6 mm² → pilih kabel 35 mm² atau 50 mm² sesuai KHA suhu ruang panel. Latihan: hitung jatuh tegangan aktual jika memakai kabel 50 mm² (5,04 V atau 1,15%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tabel lengkap PUIL 2020 untuk instalasi bawah tanah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat praktis sebelum komisioning Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus 1×L (bukan 2×L) untuk menghitung jatuh tegangan saluran DC pergi-pulang.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan kabel tahan lentur (festoon/cable reel) pada derek bergerak</h3></summary>
  <p><strong>Catatan:</strong> Menangani kelelahan mekanis konduktor akibat pergerakan bolak-balik jembatan dan troli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan spesifikasi kabel instalasi tetap vs kabel bergerak terus-menerus.</p>
  <h4>Poin bahasan</h4><p>Konduktor tembaga kelas 5/6 (sangat lentur) dengan selubung karet/poliuretan tahan oli dan UV [S4]; pembatasan jari-jari tekuk minimum (bending radius); sistem penopang festoon atau drum penggulung bermotor.</p>
  <h4>Definisi &amp; notasi</h4><p>R_bend,min ≈ (6–10) × D_outer (tergantung spesifikasi kabel bergerak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan kabel daya jangkar berarus besar dari kabel sinyal encoder pada lintasan festoon berbeda untuk mengurangi induksi interferensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Derek gantry dengan jarak tempuh 60 m menggunakan kabel festoon berdiameter luar 28 mm. Jari-jari tekuk minimum puli festoon tidak boleh kurang dari 8 × 28 = 224 mm agar serabut tembaga tidak patah fatik dalam 6 bulan. Latihan: sebutkan gejala awal putusnya satu urat kabel medan pada sistem festoon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem rel konduktor tertutup (conductor bar/busbar derek).</p>
  <h4>Keterkaitan</h4><p>Spesifik untuk aplikasi crane Bab 5–6.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel NYY kaku standar pada lintasan troli derek yang cepat patah akibat tekukan berulang.</p>
  </details>
  <details>
  <summary><h3>C. Pembumian (grounding), ikatan ekuipotensial, dan penekanan interferensi EMI</h3></summary>
  <p><strong>Catatan:</strong> Mencegah gangguan pembacaan encoder dan kerusakan kontroler PLC oleh switching drive.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun praktik pemisahan kabel daya/sinyal dan pembumian shield satu sisi/dua sisi.</p>
  <h4>Poin bahasan</h4><p>Komutasi sikat DC dan switching IGBT/SCR memancarkan derau elektromagnetik frekuensi tinggi [S5]; pemisahan jarak minimal 20–30 cm antara jalur kabel daya dan sinyal analog/encoder; penggunaan kabel twisted-pair shielded.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_ground ≤ 1–5 Ω (sesuai persyaratan keselamatan dan pabrikan drive).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan rangka motor, bodi panel, dan inti transformator terikat ke busbar PE tunggal; arahkan silang kabel daya dan sinyal pada sudut 90° bila terpaksa berpotongan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembacaan encoder lift mengalami lonjakan hitungan palsu tiap kali kontaktor utama menutup. Pemisahan kabel encoder sejauh 30 cm dari kabel daya jangkar dan pemasangan RC snubber di koil kontaktor menghilangkan gangguan tersebut sepenuhnya. Latihan: mengapa sinyal analog ±10 V tachometer lebih rentan terhadap noise dibanding encoder diferensial RS-422?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur uji EMC CISPR 11 ruang anechoic.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan sistem kendali loop tertutup Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan kabel daya jangkar dan kabel encoder dalam satu pipa konduit logam yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Penataan pendinginan dan jarak bebas (clearance) panel drive DC</h3></summary>
  <p><strong>Catatan:</strong> Menjaga suhu komponen semikonduktor dan papan kontrol di bawah batas maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung kebutuhan kipas ventilasi panel drive berdasarkan total disipasi panas.</p>
  <h4>Poin bahasan</h4><p>Efisiensi drive SCR/IGBT sekitar 96%–98% tetap menghasilkan panas ribuan watt pada daya besar [S5]; jarak bebas atas-bawah heatsink untuk aliran konveksi vertikal; proteksi filter udara terhadap debu pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>P_panel = (1 − η_drv) · P_rated + P_aux (W); Q_fan = 3,1 · P_panel / ΔT_K (m³/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh rugi daya modul drive, trafo kontrol, dan relai; tetapkan ΔT ruang dalam panel terhadap suhu ruang mesin (misal 10 K).</p>
  <h4>Contoh &amp; latihan</h4><p>Panel berisi drive DC 150 kW (η = 0,97 → rugi 4.500 W) ditambah rugi trafo dan relai 500 W (total 5.000 W). Untuk menjaga kenaikan suhu dalam panel ΔT = 10 K, laju aliran udara minimum adalah Q_fan = 3,1 × 5.000 / 10 = 1.550 m³/jam. Latihan: kapan panel memerlukan pendingin AC tertutup (heat exchanger/panel chiller) alih-alih kipas filter?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan busbar tembaga dinamis hubung singkat.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan jangka panjang instalasi Bab 14 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor pengereman besar di dalam panel tertutup tepat di atas papan sirkuit elektronik.</p>
  </details>
  <details>
  <summary><h3>E. Keselarasan mekanis (shaft alignment) dan pemasangan pondasi motor DC</h3></summary>
  <p><strong>Catatan:</strong> Mencegah beban radial berlebih dan kerusakan cepat bantalan serta sikat komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan toleransi penyelarasan kopling dan memeriksa gejala vibrasi pemasangan.</p>
  <h4>Poin bahasan</h4><p>Ketidaksejajaran poros (angular dan paralel) memicu getaran yang membuat sikat karbon melompat (brush bouncing) dan menimbulkan percikan komutator [S2]; pemasangan pondasi kaku dan pengencangan baut sesuai torsi spesifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi tipikal kopling fleksibel: offset paralel ≤ 0,05–0,10 mm; angular ≤ 0,05 mm/100 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dial indicator atau laser shaft alignment setelah motor dan gearbox terpasang permanen di baseplate dan lakukan pemeriksaan ulang setelah uji panas (thermal growth).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 75 kW menunjukkan percikan berat di sisi komutator hanya ketika beban penuh. Pengukuran laser mendapati ketidaksejajaran paralel 0,35 mm yang memicu getaran 6,2 mm/s pada poros. Setelah disejajarkan ke 0,04 mm, getaran turun ke 1,4 mm/s dan percikan hilang. Latihan: sebutkan dampak getaran terhadap umur pakai bantalan rol poros.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode analisis spektrum FFT getaran multi-sumbu.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju uji jalan komisioning di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang kopling langsung tanpa pengecekan offset karena menganggap kopling karet akan menyerap seluruh kesalahan posisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Komisioning, Pengujian Penerimaan, dan Verifikasi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan daftar periksa bertahap mulai dari pengujian tanpa tegangan hingga uji beban penuh dan serah terima (FAT/SAT).</p>
  <details>
  <summary><h3>A. Pemeriksaan prategangan dan uji resistansi isolasi (cold checks)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keamanan fisik dan kualitas isolasi sebelum listrik pertama kali dimasukkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan urutan verifikasi dingin dan menafsirkan indeks polarisasi (PI).</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan torsi baut terminal, kebersihan ruang komutator dari serpihan baut, arah bebas putaran rotor secara manual [S2]; uji resistansi isolasi megger pada tegangan uji tepat (500 V atau 1.000 V DC) sambil melepaskan koneksi papan kontrol drive.</p>
  <h4>Definisi &amp; notasi</h4><p>PI = R_10min / R_1min (target sehat ≥ 2,0 untuk belitan kelas F/H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: isolasi motor dari drive. Langkah 2: ukur R_ins jangkar-ground, medan-ground, dan jangkar-medan. Langkah 3: hitung PI untuk memastikan belitan bebas kelembapan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 440 V baru diuji 1.000 V DC menghasilkan R_1min = 180 MΩ dan R_10min = 414 MΩ. Maka PI = 414 / 180 = 2,3 (isolasi kering dan sehat). Latihan: tindakan apa yang wajib diambil jika R_1min hanya 0,8 MΩ?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji tegangan impuls surge comparison pabrikan.</p>
  <h4>Keterkaitan</h4><p>Gerbang keamanan wajib sebelum uji bertegangan Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji megger 1.000 V saat kabel motor masih terhubung ke terminal IGBT/SCR drive sehingga merusak elektronik.</p>
  </details>
  <details>
  <summary><h3>B. Uji tanpa beban, verifikasi arah putar, dan penguatan awal medan</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi logika kontrol, polaritas sensor, dan kebenaran urutan eksitasi secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan prosedur bump test dan verifikasi polaritas tachometer/encoder.</p>
  <h4>Poin bahasan</h4><p>Uji terpisah suplai medan terlebih dahulu (pastikan arus I_f sesuai pelat nama dan FLR aktif) [S2]; uji putaran awal jangkar pada tegangan rendah (10%–20% V_n) untuk memeriksa arah putar dan tanda umpan balik kecepatan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_bump ≈ 0,10–0,20 × V_n; verifikasi tanda +/− feedback terhadap referensi kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan umpan balik kecepatan ber-tanda positif saat motor berputar arah maju sebelum menutup loop kecepatan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tegangan jangkar uji dinaikkan ke 40 V, poros berputar maju namun pembacaan tachometer menunjukkan angka negatif. Jika loop kecepatan ditutup dalam kondisi ini, drive akan memacu motor menuju kecepatan penuh tak terkendali! Polaritas kabel tachometer wajib dibalik sebelum uji lanjut. Latihan: sebutkan syarat awal wajib sebelum tombol enable jangkar diaktifkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur autotuning spesifik merek drive tertentu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penyetelan kendali kaskade dari Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung memberikan referensi 100% kecepatan saat uji coba pertama tanpa memeriksa polaritas feedback.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian bertahap di bawah beban (25%, 50%, 75%, 100%) dan peta panas</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi kesesuaian performa termal, arus, dan kualitas komutasi pada beban nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencatat parameter kunci beban bertahap dan memeriksa stabilitas suhu bantalan serta belitan.</p>
  <h4>Poin bahasan</h4><p>Pengukuran arus I_a, tegangan V_a, arus medan I_f, kecepatan ω, getaran, dan suhu komutator/bantalan di setiap tingkat beban [S2]; inspeksi visual percikan sikat (skala komutasi IEC/IEEE) selama operasi 100% beban.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_bearing ≤ batas pabrikan (alarm umum 80–85 °C); keseimbangan arus sikat tiap lengan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahan setiap tingkat beban hingga suhu bantalan dan rangka stabil; rekam pencitraan termografi inframerah sambungan kabel dan komutator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban 100% hoist 10 ton, terukur I_a = 142 A (rating 150 A), I_f = 3,1 A, suhu bantalan depan stabil di 68 °C, dan percikan sikat berada di tingkat 1¼ (sangat baik). Sambungan busbar R1 terlihat 92 °C pada kamera termal sehingga baut segera dikencangkan ulang. Latihan: berapa persentase margin arus yang tersedia di bawah rating nominal (5,3%)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian uji tipe di ruang anechoic.</p>
  <h4>Keterkaitan</h4><p>Dasar penyusunan laporan FAT/SAT di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji beban penuh selama 2 menit saja lalu menganggap motor aman secara termal.</p>
  </details>
  <details>
  <summary><h3>D. Uji fungsional seluruh sistem proteksi dan skenario darurat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa FLR, limit switch, overload, rem gagal-aman, dan E-stop benar-benar bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang matriks skenario uji trip buatan (simulated fault) sebelum serah terima.</p>
  <h4>Poin bahasan</h4><p>Pengujian nyata pemutusan sinyal medan (simulasi FLR) pada tegangan rendah [S2]; uji jatuh tegangan/listrik padam untuk membuktikan rem spring-applied mengunci beban tanpa melorot [S4]; uji limit switch tahap 1 dan 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak berhenti darurat d_stop ≤ batas aman jalur mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan tiap gangguan satu per satu, catat waktu trip aktual, dan konfirmasi tidak ada autostart ulang saat daya kembali normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam uji pemadaman listrik simulasi pada hoist membawa beban 100%, rem mekanis menutup penuh dalam 180 ms dengan penurunan posisi beban tercatat hanya 12 mm — jauh di bawah batas aman 50 mm. Latihan: mengapa interlock anti-restart otomatis wajib diuji saat listrik kembali menyala?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi pihak ketiga K3 pesawat angkat.</p>
  <h4>Keterkaitan</h4><p>Verifikasi lapangan seluruh desain proteksi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya memverifikasi proteksi lewat tampilan layar parameter tanpa memutus kabel/sinyal pemicu nyata.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi baseline serah terima (FAT/SAT) dan catatan pemeliharaan awal</h3></summary>
  <p><strong>Catatan:</strong> Membangun arsip data rujukan untuk memantau degradasi mesin selama masa pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun lembar data baseline komisioning motor DC dan drive.</p>
  <h4>Poin bahasan</h4><p>Pencatatan data pelat nama lengkap, nilai megger awal, spektrum getaran awal, foto termografi, berkas cadangan parameter drive, serta gambar wiring as-built terbaru [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Arsip wajib: nilai baseline R_ins, I_a0, I_f, vib_mm/s, suhu bantalan, dan backup parameter drive.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan salinan fisik di ruang panel dan salinan digital pada server perawatan agar teknisi piket memiliki pembanding saat terjadi gangguan 2 tahun kemudian.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua tahun pasca komisioning, arus tanpa beban motor derek naik dari baseline 8,5 A menjadi 14,2 A. Karena data baseline tersimpan rapi, tim langsung mencurigai kerusakan bantalan mekanis sebelum poros macet total. Latihan: sebutkan empat parameter minimum yang harus masuk lembar baseline motor DC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format kontrak garansi hukum vendor.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi pemeliharaan prediktif Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengubah parameter drive saat komisioning tanpa menyimpan cadangan terbaru maupun memperbarui dokumen cetak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pemeliharaan Preventif, Diagnostik Komutator, dan Troubleshooting</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan diri pada keandalan operasional harian mesin DC: perawatan sikat karbon, perawatan permukaan komutator, dan analisis gejala gangguan.</p>
  <details>
  <summary><h3>A. Pemilihan grade sikat karbon dan pengelolaan keausan serta tekanan pegas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan kepadatan arus, kekerasan sikat, dan kualitas lapisan patina komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa tekanan pegas pemegang sikat dan menghitung perkiraan jadwal penggantian sikat.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian grade sikat (elektrografit, metal-grafit, resin-bonded) dengan arus dan kecepatan keliling komutator [S2]; tekanan pegas seragam (tipikal 18–25 kPa atau 180–250 g/cm²); bahaya sikat macet di brush holder.</p>
  <h4>Definisi &amp; notasi</h4><p>P_brush = F_spring / A_brush (kPa); batas penggantian umumnya ketika panjang sikat sisa 1/3 dari panjang awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tekanan seluruh pegas sikat dengan spring scale, pastikan perbedaan antar-sikat tidak lebih dari 10%, dan ganti seluruh set jika beda panjang atau grade.</p>
  <h4>Contoh &amp; latihan</h4><p>Sikat karbon memiliki penampang 20 mm × 30 mm (6 cm²). Gaya tekan pegas terukur 1,2 kgf (11,77 N), menghasilkan tekanan 11,77 / 0,0006 = 19,6 kPa (berada di rentang ideal 18–25 kPa). Latihan: sebutkan akibat jika tekanan pegas terlalu lemah (percikan listrik akibat loncatan sikat) vs terlalu kuat (aus mekanis dan panas gesek berlebih).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan proses manufaktur serbuk grafit.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan jangka panjang mesin yang diulas di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Mencampur dua merek atau grade sikat berbeda pada satu cincin komutator.</p>
  </details>
  <details>
  <summary><h3>B. Inspeksi visual permukaan komutator dan pembubutan ulang (turning/undercutting)</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis warna patina sehat vs tanda threading, bar burning, atau flat spot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan tindakan korektif berdasarkan pola cacat permukaan segmen tembaga komutator.</p>
  <h4>Poin bahasan</h4><p>Patina sehat berwarna cokelat mengilap merata (cuprous oxide) [S2]; gejala threading (alur tajam akibat kontaminasi/arus rendah); bar burning merata pada kelipatan jumlah pasang kutub menandakan gangguan belitan jangkar; proses pemotongan mika (undercutting) 1–1,5 mm setelah pembubutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Runout (eksentrisitas) maksimum permukaan komutator umumnya ≤ 0,02–0,04 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi warna dan goresan tiap 3 bulan; bila runout melebihi 0,05 mm atau terjadi alur dalam, bubut dengan mata intan halus, undercut mika, lalu bersihkan serbuk tembaga di sela segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator menunjukkan bekas terbakar hitam pada setiap segmen ke-12 tepat sejajar jarak kutub. Pengukuran resistansi antar-segmen (drop test) mendapati sambungan riser kendor pada koil nomor 12. Perbaikan solder riser diikuti pembubutan halus memulihkan operasi normal. Latihan: mengapa mika di antara segmen tembaga tidak boleh menonjol rata dengan permukaan tembaga?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mesin bubut CNC in-situ komutator raksasa.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan troubleshooting percikan di Bab 19.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan amplas kasar berbahan emeri konduktif di atas komutator yang justru meninggalkan butiran keras pengrusak tembaga.</p>
  </details>
  <details>
  <summary><h3>C. Matriks diagnostik gejala lapangan: panas berlebih, getaran, dan percikan berat</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alur pencarian akar masalah sistematis dari gejala terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan gejala gangguan elektrik maupun mekanis ke kandidat penyebab utama.</p>
  <h4>Poin bahasan</h4><p>Gejala percikan berat: posisi netral sikat bergeser, sikat terlalu pendek, atau gangguan interpoles [S2]; gejala motor terlalu panas tanpa arus lebih: blower kotor atau beban creeping lama [S4]; gejala kecepatan naik liar: fluks lemah atau salah setel FLR.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola eliminasi: cek beban mekanis → cek eksitasi I_f → cek keseimbangan arus I_a → cek kualitas sinyal drive.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi kondisi daya suplai dan suhu sekitar terlebih dahulu sebelum membongkar motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor konveyor trip termal tiap 2 jam padahal arus jangkar terukur stabil di 90% nominal. Termografi menunjukkan suhu badan motor 115 °C sementara angin keluar kipas hampir nol. Pembongkaran penutup menemukan jaring hisap tersumbat debu produk 85%. Latihan: buat dua hipotesis penyebab jika motor bergetar hanya saat berbeban listrik tetapi halus saat dilepas daya (coast down).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan manual troubleshooting kode error pabrikan drive tertentu.</p>
  <h4>Keterkaitan</h4><p>Rujukan cepat operator dan teknisi pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Langsung memesan motor baru atau mengganti papan kontrol tanpa menguji hambatan lilitan dan aliran pendingin.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran resistansi isolasi berkala dan pencatatan tren penuaan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan data historis untuk menjadwalkan pengeringan/rewinding sebelum mogok mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoreksi bacaan resistansi isolasi terhadap suhu belitan aktual (koreksi 40 °C).</p>
  <h4>Poin bahasan</h4><p>Resistansi isolasi turun kira-kira separuh setiap kenaikan suhu belitan 10 °C [S2]; pencatatan tren tahunan jauh lebih informatif dibanding satu kali bacaan tunggal; pencegahan kegagalan mendadak lini produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>R_40 = R_T · 2^((T − 40)/10) (pendekatan koreksi suhu ke referensi 40 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengukuran rutin saat motor dalam jadwal shutdown terencana, catat suhu belitan aktual, konversikan ke basis 40 °C, lalu plot tren grafik tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bacaan megger saat belitan masih hangat 60 °C menunjukkan 40 MΩ. Setelah dikoreksi ke suhu referensi 40 °C, nilainya setara 40 × 2^((60−40)/10) = 40 × 4 = 160 MΩ (masih sangat baik). Latihan: mengapa bacaan megger pada motor panas terlihat jauh lebih rendah daripada saat motor dingin?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan standar lengkap IEEE 43-2013 untuk mesin tegangan menengah.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan baseline komisioning dari Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka megger musim panas setelah berhenti operasi langsung dengan angka baseline musim dingin saat motor dingin.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan prediktif berbasis getaran dan pemantauan arus (MCSA)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kerusakan bantalan dan kelonggaran mekanis jauh sebelum terjadi macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca ambang batas keparahan getaran ISO 20816-3 pada motor industri.</p>
  <h4>Poin bahasan</h4><p>Pemantauan nilai RMS kecepatan getaran (mm/s) di sumbu horizontal, vertikal, dan aksial [S4]; anomali arus jangkar beriak tidak seragam yang menandakan kerusakan segmen komutator atau kumparan terbuka; korelasi dengan jadwal pelumasan bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 20816-3 (grup mesin sedang): ≤ 2,3 mm/s (baik), 2,3–4,5 mm/s (cukup/pantau), di atas 4,5 mm/s (waspada/tindakan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur getaran bulanan di titik rumah bantalan depan dan belakang, catat tren, dan jadwalkan penggantian bantalan ketika naik lebih dari 2× baseline.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor derek 55 kW menunjukkan kenaikan getaran dari baseline 1,3 mm/s menjadi 5,1 mm/s dalam dua bulan terakhir dengan bunyi desing frekuensi tinggi di sisi penggerak. Inspeksi menemukan kurang pelumasan yang memicu keausan lintasan bola bantalan. Latihan: sebutkan mengapa pelumasan gemuk (grease) berlebihan juga dapat membuat bantalan cepat panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma AI machine learning untuk klasifikasi cacat bantalan.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus keandalan operasi sebelum topik keselamatan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kenaikan getaran bertahap selama nilai RMS belum menyentuh batas trip mematikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Keselamatan Kerja Listrik, LOTO, dan Standar Kepatuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum protokol keselamatan jiwa dan peralatan wajib saat bekerja di sekitar mesin DC berdaya besar dan sistem angkat berat.</p>
  <details>
  <summary><h3>A. Prosedur Lockout-Tagout (LOTO) pada sistem DC dengan sumber ganda</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penyalaan tak sengaja dari suplai AC, DC bus, kapasitor, dan energi potensial beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun urutan LOTO lengkap termasuk pengosongan kapasitor dan penopangan beban gantung.</p>
  <h4>Poin bahasan</h4><p>Bahaya sumber energi majemuk: tegangan jangkar, tegangan medan terpisah, pemanas ruang (space heater), dan muatan tersisa di kapasitor DC bus [S4]; bahaya energi mekanis beban derek yang menggantung atau counterweight lift.</p>
  <h4>Definisi &amp; notasi</h4><p>V_safe ≤ 50 V DC (ambang verifikasi zero-energy sebelum menyentuh bagian aktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: matikan drive → buka pemutus daya utama & suplai medan/heater → pasang gembok & label → tunggu waktu discharge kapasitor → ukur tegangan nol (test-before-touch) → turunkan/ganjal beban mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi hendak mengganti sikat karbon pada motor rolling mill 440 V. Ia memutus kontaktor jangkar tetapi lupa memutus suplai pemanas ruang 230 V AC dan muatan kapasitor DC bus 620 V yang butuh 5 menit untuk kosong. Uji tegangan nol wajib berhasil mendeteksi bahaya ini sebelum tangan masuk ke kompartemen. Latihan: sebutkan prinsip 'satu orang, satu gembok, satu kunci'.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi resmi K3 Listrik Kementerian Ketenagakerjaan.</p>
  <h4>Keterkaitan</h4><p>Wajib diterapkan sebelum seluruh prosedur pemeliharaan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya menekan tombol emergency stop atau mengandalkan kunci pengaman panel tanpa mengunci MCCB dengan gembok fisik.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya tegangan sentuh DC, busur api (arc flash), dan pemilihan APD</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan karakteristik bahaya fisiologis arus DC dibanding AC serta energi panas busur api.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi zona bahaya dan memilih alat pelindung diri (APD) yang tepat.</p>
  <h4>Poin bahasan</h4><p>Arus DC mampu menimbulkan busur api kontinu yang sulit padam sendiri karena tidak memiliki titik potong nol (zero-crossing) seperti AC; bahaya percikan logam cair saat mengukur arus jangkar berdaya besar; penggunaan sarung tangan isolasi, face shield, dan pakaian tahan busur (FR) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori APD sesuai energi insiden (cal/cm²); larangan keras melepas sambungan medan berbeban tinggi secara terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan alat ukur (multimeter/tang ampere DC) ber-rating kategori CAT III/CAT IV sesuai tegangan kerja; jaga jarak aman sesuai label batas arc flash panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Penanganan kesalahan saat teknisi mencoba mencabut sekering beban arus DC 300 A secara langsung memicu busur api berkelanjutan yang membakar panel dan tangan. Sekering hanya boleh ditarik setelah pemutus daya utama terbuka dan tegangan terverifikasi nol. Latihan: mengapa arus DC menimbulkan busur api lebih awet pada sakelar dibanding arus AC bertegangan RMS sama?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan perhitungan energi insiden IEEE 1584.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur kerja aman di seluruh sistem kelistrikan industri.</p>
  <h4>Kesalahan umum</h4><p>Bekerja di dekat terminal bertegangan 440 V DC menggunakan obeng besi biasa tanpa isolasi gagang.</p>
  </details>
  <details>
  <summary><h3>C. Keselamatan pengoperasian derek dan pencegahan jatuh beban</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan aturan operasional harian untuk mencegah kecelakaan fatal di bawah muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi daftar periksa keselamatan harian pra-operasi derek DC.</p>
  <h4>Poin bahasan</h4><p>Larangan keras berdiri atau melintas di bawah beban menggantung; uji fungsi limit switch atas sebelum mengangkat muatan pertama tiap shift [S4]; verifikasi tidak ada suara gesekan rem atau kabel sling berserabut putus.</p>
  <h4>Definisi &amp; notasi</h4><p>SWL = Safe Working Load; larangan tegas mem-bypass limit switch atau load cell.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji angkat pendek (test lift) setinggi 10–20 cm lalu berhenti untuk membuktikan rem mekanis mampu menahan beban penuh sebelum melanjutkan pengangkatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator derek mengangkat cetakan logam 4 ton setinggi 15 cm, menahan sebentar untuk mengecek rem, kemudian menemukan beban turun pelan 2 cm/detik akibat kampas rem terkena oli. Pengangkatan segera dibatalkan dan unit diberi tag rusak. Latihan: sebutkan dua bahaya fatal akibat mem-bypass limit switch atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar rigger dan teknik pengikatan sling.</p>
  <h4>Keterkaitan</h4><p>Mendukung praktik keselamatan spesifik Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan operasional derek ketika sensor overload terus berbunyi karena menganggap sensor sensitif berlebihan.</p>
  </details>
  <details>
  <summary><h3>D. Pengamanan area berputar dan perlindungan kebisingan/debu sikat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah bahaya belitan pakaian pada poros terbuka dan paparan debu karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kelengkapan pelindung mekanis (machine guarding) di sekitar motor DC.</p>
  <h4>Poin bahasan</h4><p>Semua poros berputar, kopling, dan roda gigi wajib memiliki penutup pengaman kokoh (interlocked guard) [S4]; pemakaian masker debu P2/N95 saat membersihkan ruang komutator berdebu karbon grafit.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang kebisingan umum kerja 85 dBA untuk paparan 8 jam; IP2X minimum untuk mencegah masuknya jari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah melepas tutup pengaman kopling untuk melihat tanda warna putaran saat motor sedang berjalan; gunakan lampu stroboskopik bila perlu inspeksi visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim perawatan memasang ulang motor pompa tetapi membiarkan penutup kopling terbuka selama uji 24 jam. Pihak K3 segera menghentikan operasi karena melanggar standar guarding ISO 14120. Latihan: sebutkan risiko pernapasan jika teknisi membersihkan debu sikat tanpa alat penyedot vakum dan masker.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ergonomi penanganan motor berat dengan hoist bengkel.</p>
  <h4>Keterkaitan</h4><p>Menutup standar keselamatan fisik area mesin.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sarung tangan kain saat mendekati poros yang sedang berputar (risiko terseret lilitan).</p>
  </details>
  <details>
  <summary><h3>E. Kepatuhan terhadap standar nasional dan internasional (PUIL, IEC, IEEE)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan peta rujukan hukum dan teknis bagi perancang maupun pengelola pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menautkan aspek desain mesin DC dengan standar referensi yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pemetaan rujukan utama: IEC 60034-1 untuk rating dan siklus kerja [S3], IEC 60034-18-41 untuk isolasi impuls drive [S4], buku rujukan IEEE dan standar keselamatan instalasi listrik nasional [S1][S2]; pentingnya arsip bukti inspeksi berkala untuk audit asuransi dan K3.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan desain → verifikasi komisioning → dokumentasi perawatan → audit berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel matriks kepatuhan tiap unit mesin utama yang mencantumkan nomor seri, standar acuan, tanggal uji terakhir, dan jadwal uji berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik menyiapkan audit tahunan K3 dan asuransi kebakaran dengan menunjukkan arsip uji megger tahunan, sertifikat uji beban derek 125% SWL, serta dokumen LOTO terbaru untuk seluruh 18 unit motor DC utama. Latihan: sebutkan satu manfaat finansial kepatuhan keselamatan terhadap premi asuransi pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan nasihat hukum litigasi kecelakaan kerja.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks keputusan jangka panjang di Bab 21 dan 22.</p>
  <h4>Kesalahan umum</h4><p>Menganggap standar teknis cukup dilihat saat pembelian awal tanpa diverifikasi ulang setelah modifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Modernisasi, Retrofit, dan Biaya Siklus Hidup Sistem DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur dan manajer pabrik mengambil keputusan objektif antara merawat, memodernisasi drive DC, atau beralih ke sistem AC VFD.</p>
  <details>
  <summary><h3>A. Analisis biaya siklus hidup (LCC) sistem penggerak DC industri</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan seluruh komponen biaya selama 10–15 tahun operasi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung porsi biaya investasi awal, energi listrik, dan pemeliharaan pada LCC.</p>
  <h4>Poin bahasan</h4><p>Pada motor industri berjam kerja tinggi, biaya listrik mendominasi 80%–90% LCC dibandingkan biaya beli awal (~5%–10%) dan perawatan (~5%–10%) [S3]; dampak besar efisiensi sistem terhadap profitabilitas pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>LCC = C_ic + C_in + C_e + C_o + C_m + C_s + C_env − C_d (model Hydraulic Institute/DOE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung biaya energi tahunan tiap kandidat pada profil beban aktual (bukan hanya beban puncak) lalu jumlahkan selama horizon 10 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor konveyor 30 kW berjalan 6.000 jam/tahun dengan tarif Rp 1.500/kWh. Biaya listrik per tahun mencapai Rp 300 juta+, sedangkan harga beli motor baru hanya ~Rp 45 juta. Peningkatan efisiensi 3% saja menghemat sekitar Rp 9 juta/tahun (Rp 90 juta dalam 10 tahun). Latihan: mengapa harga beli murah dengan efisiensi rendah justru merugikan dalam LCC?</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan pemodelan pajak korporasi dan inflasi suku bunga kompleks.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan perhitungan efisiensi dari Bab 1, 4, 7, 10, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih pemasok motor hanya dari harga pembelian terendah tanpa menghitung konsumsi listrik 10 tahun.</p>
  </details>
  <details>
  <summary><h3>B. Retrofit drive DC digital vs mempertahankan kontroler analog/Ward-Leonard</h3></summary>
  <p><strong>Catatan:</strong> Menilai peningkatan presisi, diagnosa gangguan, dan efisiensi dengan tetap mempertahankan motor DC lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi skenario ideal untuk retrofit drive digital (drop-in replacement).</p>
  <h4>Poin bahasan</h4><p>Jika motor DC fisik masih memiliki isolasi sehat dan suku cadang sikat tersedia, mengganti drive analog/M-G set dengan drive SCR/IGBT digital memangkas biaya hingga 60% dibanding ganti total ke AC [S5]; kemudahan diagnostik log alarm dan komunikasi Modbus/Profinet.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan modal = C_full_AC_swap − C_DC_drive_retrofit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kondisi megger, sisa ketebalan komutator, dan ketersediaan suku cadang sebelum memutuskan retrofit drive saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rolling mill memiliki motor DC 250 kW dengan sisa umur komutator lebih dari 10 tahun. Penggantian total ke sistem AC VFD memerlukan Rp 2,2 miliar dan downtime 14 hari (termasuk modifikasi pondasi dan gearbox), sedangkan retrofit drive DC digital hanya Rp 650 juta dengan downtime 4 hari. Latihan: sebutkan dua tanda fisik bahwa motor DC sebaiknya tidak di-retrofit lagi melainkan diganti total.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail protokol pemetaan register Modbus/Profibus.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan evaluasi modernisasi lift Bab 7 dan mesin kertas Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang drive DC digital canggih pada motor yang isolasinya sudah rapuh dan bantalan hampir pecah.</p>
  </details>
  <details>
  <summary><h3>C. Migrasi ke motor AC VFD atau PMSM: kriteria teknis dan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas ketika beralih ke AC adalah keputusan terbaik jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi kompatibilitas dimensi frame, torsi kecepatan rendah, dan biaya modifikasi mekanis.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan sikat karbon pada motor AC/PMSM memangkas waktu henti pemeliharaan secara drastis pada lingkungan ekstrem [S5]; tantangan utama migrasi: kecocokan tinggi poros/baut dasar, kebutuhan pendinginan kecepatan rendah, dan ketersediaan fitur regeneratif 4Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kelayakan migrasi: kondisi fisik motor lama + ketersediaan suku cadang + biaya downtime tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemetaan dimensi mekanis (tinggi pusat poros H, diameter poros D, dan jarak lubang baut) antara motor DC lama dengan frame IEC AC pengganti.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 37 kW di pabrik semen sering berhenti mendadak akibat debu abrasif mengikis komutator setiap 6 minggu. Pergantian ke motor AC TEFC IP55 + VFD dengan adaptor pelat dasar menghilangkan seluruh waktu henti perawatan sikat (hemat 80 jam produksi/tahun). Latihan: mengapa VFD pada beban hoist tetap membutuhkan resistor rem atau unit Active Front End?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan desain detail kontrol vektor (FOC) motor induksi AC.</p>
  <h4>Keterkaitan</h4><p>Memberikan perspektif objektif lintas teknologi di akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Mengganti motor DC dengan motor induksi standar tanpa memeriksa kemampuan torsi penuh di kecepatan 10%.</p>
  </details>
  <details>
  <summary><h3>D. Strategi manajemen suku cadang kritis dan umur pakai komponen</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan risiko waktu henti panjang (unplanned downtime) akibat langkanya komponen lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelompokkan suku cadang ke kategori kritis (fast-moving vs insurance spares).</p>
  <h4>Poin bahasan</h4><p>Suku cadang cepat habis: sikat karbon, pegas sikat, fuse semikonduktor, filter udara; suku cadang asuransi: modul thyristor, papan kontrol utama, bantalan khusus, atau motor cadangan siap pakai untuk lini utama [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>ROP (Reorder Point) = konsumsi rata-rata × lead time + safety stock.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit waktu tunggu (lead time) suku cadang impor tiap tahun; pertimbangkan retrofit bertahap bila pabrikan drive resmi mengumumkan status obsolete/end-of-life.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lini produksi bergantung pada 1 motor derek utama dengan lead time impor drive DC 16 minggu dan biaya rugi downtime Rp 100 juta/hari. Menyimpan 1 unit modul drive cadangan senilai Rp 120 juta terbayar lunas jika mencegah 2 hari saja berhenti produksi. Latihan: komponen mana yang wajib disimpan minimal 2× set di gudang pemeliharaan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem perangkat lunak CMMS berbasis cloud.</p>
  <h4>Keterkaitan</h4><p>Menjaga kelangsungan operasional pemeliharaan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menunggu komponen drive langka rusak total baru mulai mencari pengganti di pasar.</p>
  </details>
  <details>
  <summary><h3>E. Pemulihan dan rekondisi motor DC (rewinding, VPI, dan balancing)</h3></summary>
  <p><strong>Catatan:</strong> Memahami standar kualitas bengkel rekondisi agar performa motor pulih mendekati baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun spesifikasi penerimaan setelah perbaikan besar (overhaul) motor DC.</p>
  <h4>Poin bahasan</h4><p>Penggunaan proses Vacuum Pressure Impregnation (VPI) untuk menjamin ketahanan kelembapan dan panas kelas F/H; balancing dinamis rotor (kelas ISO G2.5) setelah rewinding; pengujian beban penuh dan verifikasi posisi netral sikat sebelum dikirim kembali [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kualitas bengkel: ukur R_a dan R_f sebelum-sesudah, uji megger & PI, serta laporan balancing rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minta dokumentasi foto selama proses pengikatan koil, kurva kenaikan suhu pengeringan oven, serta sertifikat balancing rotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 90 kW selesai di-rewind tetapi mulai bergetar hebat saat dipasang kembali. Investigasi menemukan bengkel melewatkan proses balancing dinamis rotor setelah mengganti kawat tembaga dan resin VPI. Balancing ulang menurunkan getaran dari 7,4 mm/s ke 1,2 mm/s. Latihan: mengapa pemeriksaan ulang posisi netral sikat mutlak diperlukan pasca perbaikan kutub stator?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pencetakan kawat persegi tembaga.</p>
  <h4>Keterkaitan</h4><p>Menutup bab manajemen aset sebelum sintesis studi kasus Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Menerima motor hasil perbaikan hanya dari bukti berputar tanpa beban selama 5 menit di bengkel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 22: Studi Kasus Terpadu dan Panduan Praktis Perancangan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh tahapan buku ke dalam empat studi kasus lengkap lintas industri dan satu daftar periksa desain terpadu.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Perancangan ulang hoist derek bengkel 15 ton</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan mekanika drum, reeving, pemilihan motor S4/S5, rem mekanis, dan drive 4Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan seluruh tahapan sizing dan verifikasi keamanan hoist dari data awal hingga spesifikasi pengadaan.</p>
  <h4>Poin bahasan</h4><p>Input kasus: beban 15 ton, tinggi angkat 10 m, kecepatan 6 m/menit (0,1 m/s), reeving 4-fall, η_pulley = 0,94, η_gear = 0,85, r_d = 0,25 m [S3][S4]; verifikasi torsi angkat naik, torsi tahan turun, rem gagal-aman, dan batas overload.</p>
  <h4>Definisi &amp; notasi</h4><p>F_rope = m·g / (4 × 0,94); P_m = (F_rope · v_rope) / η_g; T_brake ≥ 1,8 × T_load.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya tali, kecepatan drum, rasio gearbox ke motor 1.200 rpm, daya motor kontinu ekivalen S4 40%, ukuran resistor pengereman, dan torsi rem.</p>
  <h4>Contoh &amp; latihan</h4><p>F_rope = (15.000 × 9,81) / (4 × 0,94) = 39.136 N; v_rope = 4 × 0,1 = 0,4 m/s; P_drum = 39.136 × 0,4 = 15,65 kW; daya poros motor P_m = 15,65 / 0,85 = 18,42 kW → pilih motor crane duty 22 kW S4 40% 1.200 rpm dengan T_n = 175 N·m dan rem mekanis 315 N·m minimum [S3][S4]. Latihan: hitung rasio gearbox yang dibutuhkan (ω_d = 0,4 / 0,25 = 1,6 rad/s = 15,28 rpm → i = 1.200 / 15,28 ≈ 78,5).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan perhitungan defleksi tali atau kekuatan kait tempa.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 1, 2, 5, 13, 15, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor efisiensi gearbox dan puli sehingga memilih motor 15 kW yang langsung kepanasan saat beban penuh.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Evaluasi sistem traksi forklift gudang 48 V</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konsumsi energi per siklus, ukuran motor PMDC/seri, dan kapasitas baterai shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang anggaran energi lengkap untuk kendaraan angkut gudang bertenaga baterai.</p>
  <h4>Poin bahasan</h4><p>Profil shift: 80 siklus angkat-jalan per hari dengan jarak tempuh 120 m per siklus, kemiringan ramp 5%, chopper PWM 10 kHz, efisiensi keseluruhan 0,80 [S5]; target cadangan baterai akhir shift ≥ 20%.</p>
  <h4>Definisi &amp; notasi</h4><p>E_total = N_cycles · (E_travel + E_lift + E_aux) / η_sys; Ah = E_total / (V_bat · DoD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi satu siklus tipikal, kalikan 80 siklus, tambahkan 15% rugi akselerasi/berhenti, lalu tentukan ukuran baterai Ah standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu siklus membutuhkan energi mekanis 0,12 kWh, maka 80 siklus = 9,6 kWh; dengan efisiensi sistem 0,80 dan cadangan DoD 0,80 pada baterai 48 V, kapasitas minimum adalah 9.600 / (48 × 0,80 × 0,80) = 312,5 Ah → pilih baterai 48 V / 350 Ah. Latihan: hitung tambahan waktu operasi jika pengereman regeneratif memulihkan 12% energi gerak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas waktu pengisian cepat (opportunity charging) baterai litium.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 11, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rating kapasitas C5 baterai seolah-olah bisa dikuras hingga 0% tanpa merusak sel.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Analisis kegagalan field loss dan retrofit drive pada lini kertas</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis insiden overspeed akibat putusnya kabel medan dan merancang solusi permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun laporan analisis akar masalah (RCA) dan rencana retrofit pengaman.</p>
  <h4>Poin bahasan</h4><p>Kronologi: kabel fleksibel menuju kutub medan patah fatik di dekat klem terminal; FLR lama terlambat bekerja karena disetel terlalu rendah (30% I_f) [S2]; perbaikan mencakup relai FLR dual-threshold, sensor overspeed poros, dan penggantian drive ke digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu trip total = t_deteksi + t_kontaktor (target ≤ 100 ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan metode 5-Why untuk menelusuri alasan fisik (getaran kabel), alasan kontrol (salah setelan FLR), dan alasan organisasi (tidak ada jadwal inspeksi terminal).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 75 kW melonjak dari 1.000 rpm ke 1.920 rpm dalam 1,8 s sebelum operator menekan E-stop karena FLR disetel pada 0,6 A padahal arus medan minimum kerja adalah 1,8 A. Rekomendasi final: setel ulang FLR ke 1,3 A (72%), pasang sakelar sentrifugal 1.250 rpm, dan ganti kabel dengan serabut kelas 6 ber-strain relief. Latihan: tuliskan satu rekomendasi pemeliharaan berkala untuk mencegah terulangnya putus kawat terminal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan klaim asuransi kerusakan properti pabrik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 4, 10, 16, 19, dan 20.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyambung kembali kabel medan yang putus tanpa mengevaluasi kesalahan setelan proteksi FLR.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus 4: Perbandingan finansial retrofit DC vs migrasi AC pada ekstruder 110 kW</h3></summary>
  <p><strong>Catatan:</strong> Menghitung LCC 10 tahun dan memandu keputusan investasi akhir manajemen pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun ringkasan teknis dan ekonomi yang siap dipresentasikan ke pengambil keputusan.</p>
  <h4>Poin bahasan</h4><p>Bandingkan tiga opsi: (1) pertahankan eksisting, (2) retrofit drive DC digital (Rp 320 juta), (3) migrasi penuh motor AC IP55 + VFD (Rp 890 juta); faktor penentu: waktu henti tahunan, ketersediaan suku cadang, dan penghematan energi [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>NPV sederhana / simple payback dibandingkan terhadap masa pakai operasional 10 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan Capex, Opex energi, Opex perawatan, dan downtime untuk mempermudah keputusan transparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Opsi (2) retrofit DC digital menghemat perawatan Rp 35 juta/tahun dan downtime Rp 60 juta/tahun dibanding eksisting (total hemat Rp 95 juta/tahun → payback 3,37 tahun). Opsi (3) migrasi AC menghemat Rp 140 juta/tahun (termasuk hapus perawatan sikat & naik efisiensi 2%) → payback 6,36 tahun. Selama motor DC masih sehat, opsi (2) lebih menarik secara finansial jangka menengah. Latihan: kapan opsi (3) menjadi pemenang mutlak?</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan proyeksi inflasi harga tembaga dan kurs valuta asing.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 9, 13, 21.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya kehilangan produksi selama downtime instalasi saat membandingkan Capex dua opsi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa induk (master checklist) perancangan dan audit sistem mesin DC</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ringkasan operasional terpadu dari tahap spesifikasi awal hingga serah terima akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan satu daftar periksa terstruktur untuk mengaudit proyek baru maupun instalasi lama.</p>
  <h4>Poin bahasan</h4><p>Tujuh gerbang verifikasi: (1) profil beban & mekanika transmisi, (2) tipe motor & siklus kerja IEC 60034-1 [S3][S4], (3) arsitektur drive & umpan balik [S5], (4) pengereman & manajemen energi, (5) proteksi elektrik/mekanis lengkap, (6) instalasi & pendinginan panel, (7) komisioning, LOTO, & arsip baseline [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Status tiap gerbang: Lulus / Perlu Perbaikan / Tidak Berlaku (dengan catatan alasan tertulis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa sebelum menerbitkan pesanan pembelian (PO), sebelum memberi tegangan pertama kali, dan selama audit tahunan K3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada audit proyek derek baru, 6 dari 7 gerbang lulus namun gerbang (5) mencatat ketiadaan sakelar sentrifugal mekanis dan gerbang (6) mencatat kabel encoder satu jalur dengan kabel jangkar. Proyek ditahan sementara untuk perbaikan sebelum izin operasi diterbitkan. Latihan: pilih satu aplikasi di fasilitas Anda dan nilai kesiapannya memakai tujuh gerbang di atas.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa bersifat ringkasan lintas bab dan wajib disertai rincian teknis bab rujukan.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 06 dan menyiapkan pijakan menuju Mesin Sinkron dan Generator (Buku 07).</p>
  <h4>Kesalahan umum</h4><p>Menandatangani izin operasi hanya berdasarkan uji putar singkat tanpa melengkapi daftar periksa proteksi dan baseline.</p>
  </details>
</details>
