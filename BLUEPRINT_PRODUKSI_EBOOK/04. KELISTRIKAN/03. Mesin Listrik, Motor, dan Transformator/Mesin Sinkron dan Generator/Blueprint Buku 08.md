<h1>Konstruksi Generator Sinkron: Rotor dan Stator</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Rotor silinder (non-salient, 2-4 kutub); rotor salient (6-8+ kutub); stator laminated core; winding 3 fasa; exciter. TIDAK membahas cooling (dibahas di Buku 12, rumpun Mesin Sinkron dan Generator)</p>

<p><strong>Ringkasan Arsitektur Blueprint:</strong> Blueprint ini memuat 18 bab dan 95 subbab yang tersusun progresif mulai dari fondasi konstruksi dan standar internasional (IEC 60034-1/-3, IEEE C50.12-2025/C50.13-2014), pemilihan topologi rotor silinder vs kutub menonjol, konstruksi baja tempa dan cincin penahan 18Mn18Cr, konstruksi rim/pole body/pole shoe, kumparan medan rotor, belitan peredam (damper winding), inti stator berlaminasi dan penjepitan aksial, teori dan manufaktur belitan stator 3 fasa (batang Roebel), sistem isolasi mika-epoksi tegangan tinggi serta lapisan anti-korona, celah udara dan UMP, rangka/bantalan/poros, penyeimbangan dan toleransi getaran ISO 20816, sistem eksitasi (IEEE 421.1-2021), slip ring dan roda dioda putar, hingga pengujian pabrik (FAT).</p>

<details>
<summary><h2>Bab 1: Fondasi Konstruksi Generator Sinkron dan Standar Desain</h2></summary>
<p><strong>Catatan:</strong> Tinjauan menyeluruh elemen mekanis-elektromagnetik generator sinkron beserta standar internasional IEC 60034 dan IEEE C50 yang menjadi acuan konstruksi.</p>
  <details>
  <summary><h3>A. Arsitektur Dasar Generator Sinkron Tiga Fasa</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan fungsi komponen utama: rotor medan, stator jangkar, celah udara, rangka, bantalan, dan sistem eksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran fisik tiap subsistem generator sinkron dan aliran konversi energi mekanis menjadi listrik tiga fasa (Sumber: IEC 60034-1:2022; Fitzgerald et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan peran antara rotor (penghasil medan magnet DC) dan stator (penghasil GGL induksi AC tiga fasa).</li><li>Jalur fluks magnetik utama melalui kutub rotor, celah udara, gigi stator, dan kuk stator.</li><li>Peran bantalan (*bearing*) dan poros dalam menahan torsi elektromagnetik dan beban aksial/radial.</li><li>Integrasi sistem eksitasi sebagai penyuplai arus DC ke kumparan medan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Generator sinkron, stator, rotor, celah udara ($g$), torsi elektromagnetik ($T_e$), daya nyata ($S$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan dasar daya semu tiga fasa: $S = \sqrt{3}\,V_{LL}\,I_L$, dan daya mekanis poros $P_m = T_e\,\omega_m$ dengan $\omega_m = 2\pi n_s / 60$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah generator sinkron tiga fasa berkapasitas $S = 100\text{ MVA}$ dengan faktor daya $0{,}85$ lagging berputar pada $n_s = 3.000\text{ rpm}$ ($\omega_m = 314{,}16\text{ rad/s}$). Daya aktif keluarannya $P = 85\text{ MW}$. Dengan efisiensi $\eta = 98{,}5\%$, daya mekanis poros adalah $P_m = 85 / 0{,}985 = 86{,}29\text{ MW}$, sehingga torsi poros $T_e = 86{,}29 \times 10^6 / 314{,}16 \approx 274{,}68\text{ kN}\cdot\text{m}$. <strong>Latihan:</strong> Hitung torsi poros generator $50\text{ MVA}$, PF $0{,}8$, efisiensi $98\%$, pada kecepatan $1.500\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pendinginan udara, hidrogen, maupun air deionisasi (dibahas di Buku 12, rumpun Mesin Sinkron dan Generator).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta awal sebelum pemilihan topologi rotor pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menukar fungsi rotor dan stator seperti pada generator DC kecil sehingga salah memahami jalur daya utama.</p>
  </details>
  <details>
  <summary><h3>B. Standar Internasional IEC 60034-1 dan IEC 60034-3:2020</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup IEC 60034-3 Ed. 7.0 (2020) untuk generator turbo 10 MVA ke atas dan sinkron kondensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketentuan umum IEC 60034-1 dari persyaratan khusus generator turbin uap/gas pada IEC 60034-3:2020 (Sumber: IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Cakupan daya ≥ 10 MVA untuk generator turbin uap dan gas serta kompensator sinkron.</li><li>Ketentuan tambahan edisi 2020: persyaratan arus lebih rotor, sinkronisasi, dan pengaruh harmonisa stator pada kemampuan beban tak seimbang.</li><li>Diagram kapabilitas $P$–$Q$ dan batas kenaikan suhu belitan pada kelas isolasi B/F/H.</li><li>Klasifikasi tipe konstruksi pemasangan (IM) menurut IEC 60034-7:2020.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IEC 60034-3:2020, MCR (Maximum Continuous Rating), $S_n$, $P_n$, $\cos\varphi_n$, diagram $P$–$Q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi arus nominal stator: $I_n = \frac{S_n}{\sqrt{3}\,V_n}$. Periksa bahwa arus kontinu tidak melebihi batas kelas termal pada temperatur lingkungan referensi $40^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator turbin gas $125\text{ MVA}$, $13{,}8\text{ kV}$, 50 Hz memiliki arus nominal $I_n = \frac{125 \times 10^6}{\sqrt{3} \times 13{,}8 \times 10^3} \approx 5.229{,}6\text{ A}$. Jika standar mengharuskan ketahanan hubung singkat dan margin termal 5% pada kondisi tertentu, arus desain konduktor minimumnya $5.229{,}6 \times 1{,}05 = 5.491{,}1\text{ A}$. <strong>Latihan:</strong> Hitung arus nominal stator generator $62{,}5\text{ MVA}$, $11\text{ kV}$, tiga fasa.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain penukar panas hidrogen/udara di luar cakupan (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar spesifikasi material dan toleransi pada Bab 3, Bab 8, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan standar mesin industri umum IEC 60034-1 tanpa mengecek klausul khusus IEC 60034-3 untuk unit ≥ 10 MVA.</p>
  </details>
  <details>
  <summary><h3>C. Standar IEEE C50.12-2025 dan IEEE C50.13-2014</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan standar Amerika Utara untuk generator kutub menonjol hidro dan rotor silinder turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perbedaan lingkup antara IEEE C50.12-2025 (salient-pole ≥ 5 MVA) dan IEEE C50.13-2014 (cylindrical-rotor ≥ 10 MVA) (Sumber: IEEE C50.12-2025; IEEE C50.13-2014).</p>
  <h4>Poin bahasan</h4><ul><li>IEEE C50.12-2025: edisi aktif terbaru (terbit September 2025) untuk generator/motor hidro kutub menonjol 5 MVA ke atas.</li><li>IEEE C50.13-2014: acuan historis rotor silinder 2 dan 4 kutub 10 MVA ke atas (status inactive-reserved sejak Maret 2025).</li><li>Perbedaan persyaratan kemampuan beban lebih dan batas *overspeed* mekanis (hidro umumnya hingga 180–200% kecepatan nominal).</li><li>Kesesuaian dengan NEMA MG 1 untuk generator rotor silinder di bawah 10 MVA.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IEEE C50.12-2025, IEEE C50.13-2014, *overspeed ratio*, *runaway speed*, MVA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan *overspeed* desain rotor: $n_{\text{over}} = k_{\text{os}} \cdot n_s$. Untuk generator turbin uap/gas umumnya $k_{\text{os}} = 1{,}20$ (durasi 2 menit), sedangkan turbin air bisa mencapai $k_{\text{os}} = 1{,}80$ atau lebih.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator hidro 12 kutub 50 Hz ($n_s = 500\text{ rpm}$) dengan faktor *runaway speed* $k_{\text{os}} = 1{,}85$ harus tahan uji mekanis hingga $n_{\text{over}} = 1{,}85 \times 500 = 925\text{ rpm}$. Sebaliknya, generator turbin uap 2 kutub ($3.000\text{ rpm}$) dengan $k_{\text{os}} = 1{,}20$ diuji pada $3.600\text{ rpm}$. <strong>Latihan:</strong> Tentukan kecepatan uji *overspeed* generator hidro 10 kutub 50 Hz bila rasio *runaway* adalah $1{,}75$.</p>
  <h4>Batas Cakupan</h4><p>Aspek proteksi relai listrik dibahas pada rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa konstruksi mekanis Bab 3 dan Bab 5 sangat berbeda.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan faktor *overspeed* 120% milik turbin uap pada generator hidro yang mengalami *runaway speed* jauh lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Termal dan Kelas Isolasi (IEC 60034-1)</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan kelas isolasi B, F, dan H serta implikasinya terhadap pemilihan material konduktor dan resin stator/rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas suhu maksimum belitan dan kenaikan suhu yang diizinkan menurut kelas isolasi (Sumber: IEC 60034-1:2022; Stone et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Kelas B ($130^\circ\text{C}$), Kelas F ($155^\circ\text{C}$), dan Kelas H ($180^\circ\text{C}$) berdasarkan titik panas (*hot-spot*).</li><li>Strategi desain umum: konstruksi menggunakan material Kelas F tetapi dioperasikan pada batas kenaikan suhu Kelas B (*Class F insulated, Class B rise*) untuk memperpanjang umur isolasi.</li><li>Batas kenaikan suhu rotor berdasarkan metode resistansi.</li><li>Hubungan laju penuaan isolasi dengan kenaikan suhu berlebih (aturan Montsinger/Arrhenius).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kelas isolasi, $T_{\text{max}}$, $T_{\text{amb}}$ ($40^\circ\text{C}$), $\Delta T$, margin *hot-spot*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu maksimum yang diizinkan: $T_{\text{allow}} = T_{\text{amb}} + \Delta T_{\text{rise}} + \Delta T_{\text{hs}}$. Contoh: untuk Kelas F dengan kenaikan suhu diukur resistansi $\Delta T_{\text{rise}} = 105\text{ K}$ dan margin *hot-spot* $10\text{ K}$: $40 + 105 + 10 = 155^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator berisolasi Kelas F dioperasikan pada kenaikan suhu Kelas B ($\Delta T_{\text{rise}} = 80\text{ K}$) di ruang bersuhu lingkungan $40^\circ\text{C}$. Suhu rata-rata belitan adalah $40 + 80 = 120^\circ\text{C}$, menyisakan margin termal $155 - 120 = 35\text{ K}$ (dikurangi *hot-spot* sekitar $10\text{ K}$ menjadi $25\text{ K}$ cadangan umur isolasi). <strong>Latihan:</strong> Hitung suhu rata-rata belitan Kelas H ($\Delta T_{\text{rise}} = 125\text{ K}$) bila suhu lingkungan naik menjadi $45^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Metode pendinginan untuk membuang panas tersebut dibahas tuntas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar spesifikasi resin dan mika pada Bab 6 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu maksimum $155^\circ\text{C}$ pada Kelas F adalah suhu yang boleh dibaca langsung pada permukaan luar laminasi stator.</p>
  </details>
  <details>
  <summary><h3>E. Alur Manufaktur dan Pengendalian Kualitas Generator Besar</h3></summary>
  <p><strong>Catatan:</strong> Gambaran tahapan pabrikasi paralel rotor, inti stator, batang stator, hingga perakitan akhir dan uji pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan milestone manufaktur kritis dan titik inspeksi kualitas (hold point) generator sinkron (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Penempaan (*forging*) dan pengujian ultrasonik (UT) poros rotor silinder.</li><li>Pemotongan laser/punching laminasi stator dan uji rugi inti (*EL-CID*).</li><li>Pabrikasi batang Roebel dan impregnasi vakum-tekanan (VPI).</li><li>Perakitan akhir, pengukuran celah udara keliling, dan pengujian rutin pabrik (FAT).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hold point, UT (Ultrasonic Testing), VPI (Vacuum Pressure Impregnation), EL-CID, FAT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor deviasi celah udara keliling: $\delta_{\%} = \frac{|g_i - g_{\text{avg}}|}{g_{\text{avg}}} \times 100\%$ (target konstruksi presisi umumnya $\le 5\%$ untuk mencegah gaya tarik magnetik tak seimbang).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Hasil pengukuran celah udara di 4 kuadran stator memberikan nilai $g = [24{,}2,\;25{,}0,\;25{,}8,\;25{,}0]\text{ mm}$. Rata-ratanya $g_{\text{avg}} = 25{,}0\text{ mm}$ dan deviasi maksimum $|25{,}8 - 25{,}0| / 25{,}0 \times 100\% = 3{,}2\%$ (masih memenuhi batas $\le 5\%$). <strong>Latihan:</strong> Hitung deviasi persentase maksimum jika 4 pembacaan celah udara adalah $[19{,}0,\;20{,}5,\;21{,}0,\;19{,}5]\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengujian detail dirangkum pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks industri bagi seluruh detail desain pada Bab 3 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan penumpukan inti stator sebelum verifikasi kerusakan isolasi antar-laminasi (*interlaminar insulation*).</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Kecepatan Sinkron, Jumlah Kutub, dan Pemilihan Topologi Rotor</h2></summary>
<p><strong>Catatan:</strong> Analisis hubungan frekuensi jaringan, jumlah kutub, diameter/panjang rotor, dan kriteria rekayasa dalam memilih rotor silinder versus kutub menonjol.</p>
  <details>
  <summary><h3>A. Persamaan Kecepatan Sinkron dan Frekuensi Sistem 50 Hz / 60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Hubungan fundamental antara jumlah kutub $p$ dan kecepatan putar sinkron $n_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan putar sinkron dan menentukan pasangan kutub yang sesuai dengan penggerak mula (Sumber: Chapman, 2012; IEC 60034-1:2022).</p>
  <h4>Poin bahasan</h4><ul><li>Tabel kecepatan sinkron standar untuk 50 Hz ($3.000, 1.500, 1.000, 750, 600, 500\text{ rpm}$) dan 60 Hz ($3.600, 1.800, 1.200, 900, 720, 600\text{ rpm}$).</li><li>Kesesuaian penggerak mula: turbin uap/gas kecepatan tinggi vs mesin diesel kecepatan menengah vs turbin air kecepatan rendah.</li><li>Konversi frekuensi listrik ke kecepatan sudut mekanis dan listrik.</li><li>Pengaruh rasio kecepatan terhadap ukuran fisik dan jumlah bahan aktif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan sinkron ($n_s$, rpm), frekuensi listrik ($f$, Hz), jumlah kutub ($p$), pasangan kutub ($P = p/2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$n_s = \frac{120\,f}{p}, \qquad f = \frac{p\,n_s}{120}, \qquad \omega_e = \frac{p}{2}\,\omega_m$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah PLTA di Indonesia beroperasi pada frekuensi sistem $f = 50\text{ Hz}$ dengan turbin Francis berkecepatan optimum $n_s = 375\text{ rpm}$. Jumlah kutub rotor yang dibutuhkan adalah $p = \frac{120 \times 50}{375} = 16\text{ kutub}$ (8 pasang kutub). <strong>Latihan:</strong> Tentukan kecepatan sinkron generator 6 kutub untuk sistem 50 Hz dan sistem 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali *governor* frekuensi primer/sekunder.</p>
  <h4>Keterkaitan</h4><p>Menentukan langsung pilihan konstruksi Bab 3 (2–4 kutub) atau Bab 5 (6–8+ kutub).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka pasangan kutub ($P$) ke dalam rumus $n_s = 120f/p$ sehingga kecepatan yang diperoleh dua kali lipat dari seharusnya.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Daya Keluaran ($D^2L$) dan Dimensi Utama</h3></summary>
  <p><strong>Catatan:</strong> Hubungan koefisien keluaran Esson antara daya semu, diameter dalam stator $D$, panjang inti $L$, dan kecepatan putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan dimensi utama $D^2L$ generator sinkron dari beban magnetik ($B_{\text{avg}}$) dan beban listrik ($ac$) (Sumber: Boldea, 2016; Pyrhönen et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi beban magnetik spesifik ($B_{\text{avg}}$, Tesla) dan beban listrik spesifik ($ac$, A/m).</li><li>Konstanta keluaran $C_0 = 11\,k_w\,B_{\text{avg}}\,ac \times 10^{-3}$ (dalam kVA·min/m³).</li><li>Perbandingan rasio aspek $L/D$: generator turbo panjang dan ramping ($L/D = 3$–$6$) vs generator hidro pendek dan lebar ($L/D = 0{,}2$–$0{,}8$).</li><li>Batasan kecepatan keliling (*tip speed*) akibat tegangan sentrifugal material rotor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diameter dalam stator ($D$, m), panjang efektif inti ($L$, m), $B_{\text{avg}}$ (T), $ac$ (A/m), konstanta keluaran $C_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$S = C_0\,D^2\,L\,n_s \quad (\text{kVA}), \qquad v_t = \frac{\pi\,D_r\,n_s}{60} \quad (\text{m/s})$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk generator turbo 2 kutub ($3.000\text{ rpm}$) dengan diameter rotor $D_r = 1{,}1\text{ m}$, kecepatan keliling permukaan rotor adalah $v_t = \frac{\pi \times 1{,}1 \times 3.000}{60} = 172{,}8\text{ m/s}$. Untuk generator dengan $D = 1{,}2\text{ m}$, $L = 4{,}5\text{ m}$, dan $C_0 = 6{,}5\text{ kVA}\cdot\text{min/m}^3$, daya kira-kira $S = 6{,}5 \times 1{,}2^2 \times 4{,}5 \times 3.000 \approx 126.360\text{ kVA} \approx 126{,}4\text{ MVA}$. <strong>Latihan:</strong> Hitung kecepatan keliling rotor berdiameter $0{,}95\text{ m}$ pada putaran $3.600\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Detail desain pendinginan untuk menaikkan $ac$ dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas diameter rotor silinder di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter rotor terlalu besar pada putaran 3.000 rpm sehingga melampaui batas kekuatan tarik baja tempa.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Pemilihan Rotor Silinder vs Kutub Menonjol</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan rekayasa mekanis, elektromagnetik, biaya manufaktur, dan aplikasi antara kedua topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan topologi rotor optimum berdasarkan kecepatan, daya, inersia, dan kebutuhan beban (Sumber: Kundur, 1994; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Rotor silinder (2–4 kutub): celah udara seragam, kekuatan mekanis tinggi, $X_d \approx X_q$, untuk turbin uap/gas.</li><li>Rotor kutub menonjol (≥ 6 kutub): celah udara tidak seragam, diameter besar untuk momen inersia $J$ tinggi, $X_d > X_q$, untuk hidro dan diesel.</li><li>Pengecualian praktis: generator diesel berkecepatan tinggi 1.500 rpm (4 kutub) sering memakai rotor kutub menonjol kompak.</li><li>Perbandingan kemudahan perbaikan kumparan medan di lapangan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Topologi rotor, *salient pole*, *non-salient*, reaktansi sumbu $d$–$q$ ($X_d, X_q$), momen inersia ($J$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio saliensi: $\xi = X_d / X_q$. Pada rotor silinder $\xi \approx 1{,}0$–$1{,}1$; pada rotor kutub menonjol umumnya $\xi \approx 1{,}4$–$2{,}0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator hidro memiliki $X_d = 1{,}12\text{ p.u.}$ dan $X_q = 0{,}68\text{ p.u.}$ sehingga rasio saliensi $\xi = 1{,}12 / 0{,}68 = 1{,}65$. Generator turbin uap dengan $X_d = 1{,}90\text{ p.u.}$ dan $X_q = 1{,}82\text{ p.u.}$ memiliki $\xi = 1{,}04$ (hampir isotropis). <strong>Latihan:</strong> Hitung rasio saliensi mesin dengan $X_d = 1{,}35\text{ p.u.}$ dan $X_q = 0{,}85\text{ p.u.}$ lalu tentukan kemungkinan tipe rotornya.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan transien sistem tenaga tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Membuka perbandingan teknis terperinci pada Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $X_d = X_q$ saat menghitung daya keluaran maksimum generator hidro kutub menonjol.</p>
  </details>
  <details>
  <summary><h3>D. Peran Momen Inersia ($J$) dan Konstanta Inersia ($H$)</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh massa dan distribusi radius rotor terhadap kestabilan frekuensi saat terjadi gangguan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi kinetik tersimpan dan konstanta inersia $H$ dari geometri rotor silinder maupun kutub menonjol (Sumber: Kundur, 1994; Grainger & Stevenson, 1994).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi konstanta inersia $H$ (dalam detik) dan $GD^2$ / $WR^2$.</li><li>Rentang tipikal $H$: generator turbin uap (2,5–6 s), turbin gas (3–8 s), generator hidro (1,5–4 s).</li><li>Strategi desain hidro: memperbesar diameter rim untuk menambah inersia tanpa menambah panjang aksial.</li><li>Implikasi $J$ terhadap ukuran poros dan beban bantalan dorong (*thrust bearing*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Momen inersia ($J$, $\text{kg}\cdot\text{m}^2$), konstanta inersia ($H$, s), energi kinetik ($E_k$, MJ).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$E_k = \frac{1}{2} J\,\omega_m^2, \qquad H = \frac{E_k}{S_{\text{base}}} = \frac{J\,\omega_m^2}{2\,S_{\text{base}}}$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Rotor generator $50\text{ MVA}$ berputar pada $1.500\text{ rpm}$ ($\omega_m = 157{,}08\text{ rad/s}$) memiliki momen inersia $J = 12.000\text{ kg}\cdot\text{m}^2$. Energi kinetik tersimpan $E_k = 0{,}5 \times 12.000 \times (157{,}08)^2 = 148{,}05\text{ MJ}$, sehingga konstanta inersia $H = 148{,}05 / 50 = 2{,}96\text{ s}$. <strong>Latihan:</strong> Hitung konstanta inersia $H$ generator $80\text{ MVA}$, $n_s = 3.000\text{ rpm}$, dengan $J = 5.500\text{ kg}\cdot\text{m}^2$.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan frekuensi otomatis sistem grid di luar cakupan konstruksi mekanis.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan konstruksi rim baja berat pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $n_s$ dalam satuan rpm langsung ke rumus $E_k = \frac{1}{2} J \omega_m^2$ tanpa mengonversinya ke rad/s.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Topologi Rotor terhadap Karakteristik Torsi dan Rugi Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan distribusi fluks celah udara dan rugi *pole-face* antara rotor slot terdistribusi dan kutub menonjol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh harmonisa slot stator terhadap rugi arus eddy permukaan rotor (Sumber: Pyrhönen et al., 2014; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan fluks mendekati sinusoidal pada rotor silinder vs fluks bertingkat pada kutub menonjol.</li><li>Timbulnya rugi arus eddy permukaan rotor akibat bukaan slot stator (*tooth ripple loss*).</li><li>Pemanfaatan *pole shoe* bertirus (*chamfered*) dan pemiringan slot (*skewing*) untuk meredam harmonisa.</li><li>Kebutuhan pelindung/baji konduktif untuk arus urutan negatif saat beban tak seimbang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tooth ripple, *pole-face loss*, *skewing*, arus urutan negatif ($I_2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi riak slot yang dirasakan permukaan rotor: $f_r = Q_s \cdot \frac{n_s}{60}$, dengan $Q_s$ jumlah slot stator.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator 2 kutub ($3.000\text{ rpm}$, atau $50\text{ putaran/s}$) memiliki stator dengan $Q_s = 54$ slot. Permukaan rotor mengalami pulsa fluks riak slot pada frekuensi $f_r = 54 \times 50 = 2.700\text{ Hz}$. <strong>Latihan:</strong> Hitung frekuensi riak slot pada rotor 4 kutub ($1.500\text{ rpm}$) dengan stator $Q_s = 72$ slot.</p>
  <h4>Batas Cakupan</h4><p>Analisis medan elemen hingga (FEA) 3D hanya disinggung secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke desain baji rotor (Bab 3) dan damper winding (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arus urutan negatif $I_2$ saat memilih material baji (*wedge*) rotor silinder.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Rotor Silinder (Non-Salient Pole) 2–4 Kutub: Forging, Slot, dan Wedge</h2></summary>
<p><strong>Catatan:</strong> Konstruksi detail rotor turbo: baja tempa monolitik, geometri slot radial, baji penahan, alur peredam, dan lubang inspeksi poros.</p>
  <details>
  <summary><h3>A. Material Baja Tempa Monolitik (Forged Alloy Steel)</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan komposisi kimia dan perlakuan panas baja tempa rotor 2 dan 4 kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat mekanis-magnetik baja tempa rotor silinder (mis. NiCrMoV) dan pengendalian cacat dalam (Sumber: Klempner & Kerszenbaum, 2017; IEEE C50.13-2014).</p>
  <h4>Poin bahasan</h4><ul><li>Paduan baja karbon-nikel-kromium-molibdenum-vanadium (NiCrMoV) dengan kekuatan luluh tinggi ($\ge 600$–$800\text{ MPa}$).</li><li>Kebutuhan permeabilitas magnetik tinggi pada bagian inti rotor.</li><li>Proses *vacuum degassing* dan perlakuan panas (*quench & temper*) untuk mencegah retak serpih hidrogen.</li><li>Inspeksi bore (*borehole inspection*) dan pengujian ultrasonik 100% volume.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>NiCrMoV, kekuatan luluh ($\sigma_y$), permeabilitas relatif ($\mu_r$), *borehole*, NDT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor keamanan luluh dasar pada beban sentrifugal: $SF_y = \sigma_y / \sigma_{\text{max}}$. Desain generator turbo umumnya menjaga $SF_y \ge 1{,}5$ pada kecepatan *overspeed* 120%.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Bila tegangan maksimum akar gigi rotor pada 120% kecepatan adalah $\sigma_{\text{max}} = 440\text{ MPa}$ dan baja tempa NiCrMoV memiliki kekuatan luluh $\sigma_y = 720\text{ MPa}$, faktor keamanan luluh adalah $SF_y = 720 / 440 = 1{,}64$ (memenuhi syarat $\ge 1{,}5$). <strong>Latihan:</strong> Hitung kekuatan luluh minimum baja tempa yang diperlukan agar $SF_y = 1{,}5$ bila tegangan kerja pada *overspeed* adalah $480\text{ MPa}$.</p>
  <h4>Batas Cakupan</h4><p>Proses metalurgi peleburan baja dibahas di Bidang 02 Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan tegangan slot dan wedge pada subbab C–E.</p>
  <h4>Kesalahan umum</h4><p>Memakai baja karbon biasa yang tidak memiliki ketangguhan impak rendah-suhu untuk poros rotor kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Slot Rotor: Bagian Bergigi vs Kutub Padat</h3></summary>
  <p><strong>Catatan:</strong> Tata letak slot radial yang menempati sekitar dua pertiga keliling rotor dan menyisakan satu pertiga sebagai pusat kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pembagian sudut slot rotor agar menghasilkan MMF mendekati sinusoidal tanpa menjenuhkan gigi (Sumber: Boldea, 2016; Pyrhönen et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Zona slot sekitar $60\%$–$70\%$ keliling per pasang kutub (biasanya $2/3$ keliling terisi slot).</li><li>Zona kutub padat (*pole center*) sekitar $30\%$–$40\%$ untuk menyalurkan fluks utama tanpa saturasi.</li><li>Jumlah slot rotor tipikal ($24, 28, 32, 36$ slot untuk 2 kutub) yang tidak boleh kelipatan buruk terhadap slot stator.</li><li>Slot sempit tambahan di pusat kutub untuk menyamakan kekakuan lentur sumbu $d$ dan $q$ (*inertia slot* / *cross-slot*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Slot rotor ($Q_r$), *pole arc*, *cross-slot* / *symmetry slot*, saturasi gigi rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 2 kutub dengan sudut slot aktif $\theta_s = 120^\circ$ per kutub ($240^\circ$ total terisi slot), lebar sudut pusat kutub sisa adalah $\theta_p = 180^\circ - 120^\circ = 60^\circ$ per kutub.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Rotor silinder 2 kutub berdiameter $D_r = 1{,}0\text{ m}$ (keliling $\pi D_r = 3{,}142\text{ m}$) memiliki 28 slot yang dibagi dalam 2 kutub (14 slot/kutub) dan menempati 2/3 keliling. Panjang busur zona slot per kutub adalah $\frac{1}{3} \times 3{,}142 = 1{,}047\text{ m}$, sehingga jarak keliling antar slot (*slot pitch* rata-rata) adalah $1{,}047 / 14 \approx 74{,}8\text{ mm}$. <strong>Latihan:</strong> Hitung *slot pitch* rata-rata pada rotor 2 kutub berdiameter $1{,}2\text{ m}$ dengan 32 slot total yang menempati 65% keliling.</p>
  <h4>Batas Cakupan</h4><p>Pengurangan getaran harmonik *double-frequency* akibat *cross-slot* dibahas lebih lanjut di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi bentuk MMF medan dan lebar baji di Subbab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Membuat rotor 2 kutub tanpa *cross-slot* sehingga kekakuan lentur tidak simetris dan memicu getaran $2f$.</p>
  </details>
  <details>
  <summary><h3>C. Geometri Slot Radial, Dovetail, dan Konsentrasi Tegangan Akar Gigi</h3></summary>
  <p><strong>Catatan:</strong> Bentuk profil slot (lurus, trapesium, stepped) dan mitigasi konsentrasi tegangan pada dasar gigi (*tooth root*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya sentrifugal per slot dan memahami pengaruh radius *fillet* akar gigi rotor (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan profil slot paralel (gigi meruncing ke dalam) vs slot bertingkat (*sub-slot*).</li><li>Radius *fillet* pada pangkal slot untuk menekan faktor konsentrasi tegangan ($K_t$).</li><li>Tegangan tarik maksimum di bagian paling sempit akar gigi rotor.</li><li>Toleransi permesinan presisi tinggi pada dinding slot agar kumparan tidak bergeser saat putaran nominal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya sentrifugal ($F_c$), radius efektif massa ($r_c$), massa tembaga + isolasi + baji ($m$), $K_t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya sentrifugal per satuan panjang slot: $F_c' = m'\,r_c\,\omega_m^2$ (N/m), dengan $\omega_m = 2\pi n_s / 60$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Satu slot rotor 2 kutub ($3.000\text{ rpm}$, $\omega_m = 314{,}16\text{ rad/s}$) memuat tembaga, isolasi, dan baji dengan massa per meter $m' = 18\text{ kg/m}$ pada radius pusat massa $r_c = 0{,}42\text{ m}$. Gaya sentrifugal per meter panjang slot adalah $F_c' = 18 \times 0{,}42 \times (314{,}16)^2 = 746{,}1\text{ kN/m}$. <strong>Latihan:</strong> Hitung gaya sentrifugal per meter slot jika massa total $m' = 22\text{ kg/m}$, $r_c = 0{,}38\text{ m}$, pada putaran $1.500\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan elemen hingga elastis-plastis nonlinier tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi beban langsung bagi desain baji penahan di Subbab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut tajam tanpa radius *fillet* di dasar slot yang memicu inisiasi retak lelah.</p>
  </details>
  <details>
  <summary><h3>D. Baji Penahan Rotor (Slot Wedges) dan Jalur Arus Urutan Negatif</h3></summary>
  <p><strong>Catatan:</strong> Peran ganda baji slot sebagai penahan mekanis gaya sentrifugal dan jalur konduktif arus peredam urutan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan geser pada bahu baji (*wedge shoulder*) dan memilih material baji yang tepat (Sumber: Klempner & Kerszenbaum, 2017; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Material baji: paduan aluminium (konduktivitas listrik tinggi, ringan), baja non-magnetik/magnetik, atau perunggu berkekuatan tinggi.</li><li>Bentuk alur bahu (*dovetail* atau *T-head*) dan panjang segmen baji.</li><li>Pemisahan peran: baji ujung (*end wedge*) sering menggunakan bahan konduktivitas tinggi sebagai penghubung *damper*.</li><li>Fenomena *fretting* dan keausan kontak antara baji dan dinding slot akibat ekspansi termal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan geser ($\tau$), luas bidang geser bahu baji ($A_s$), *dovetail*, *fretting*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan geser rata-rata pada kedua bahu baji per satuan panjang: $\tau = \frac{F_c'}{2\,t_s}$, dengan $t_s$ ketebalan leher/bahu baji yang menahan geser.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dengan beban sentrifugal per meter $F_c' = 746{,}1\text{ kN/m}$ dan ketebalan geser masing-masing bahu baji $t_s = 12\text{ mm} = 0{,}012\text{ m}$, tegangan geser rata-rata adalah $\tau = \frac{746.100}{2 \times 0{,}012} \approx 31{,}09\text{ MPa}$. <strong>Latihan:</strong> Hitung tegangan geser bahu baji bila $F_c' = 600\text{ kN/m}$ dan ketebalan geser bahu $t_s = 10\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Detail simulasi pemanasan lokal akibat harmonisa $I_2^2 t$ disinggung di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan perancangan *retaining ring* pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengganti baji aluminium/tembaga ujung dengan baja resistivitas tinggi sehingga pemanasan lokal akibat arus urutan negatif melonjak.</p>
  </details>
  <details>
  <summary><h3>E. Lubang Pendinginan Internal pada Sub-Slot (Aspek Geometri Struktural)</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan keberadaan alur sub-slot sebagai fitur geometris rotor dan pengaruhnya terhadap penampang akar gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengurangan luas penampang beban mekanis pada akar gigi akibat alur sub-slot (Sumber: Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk geometri sub-slot di dasar slot tembaga sebagai saluran aksial.</li><li>Pengaruh kedalaman sub-slot terhadap jarak radial ke sumbu poros dan tegangan *hoop*.</li><li>Penurunan kekakuan lentur poros akibat pengurangan momen inersia penampang.</li><li>Batas toleransi kekasaran permukaan untuk mencegah konsentrasi tegangan fatik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sub-slot, penampang efektif gigi ($A_g$), tegangan tarik rata-rata gigi ($\sigma_t$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi penampang akibat pelebaran alur bawah: $A_{\text{eff}} = w_{\text{gigi,min}} \cdot L_{\text{slot}}$. Kenaikan tegangan sebanding dengan $1 / A_{\text{eff}}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Lebar minimum akar gigi awal adalah $40\text{ mm}$. Bila ditambahkan alur bawah yang mengurangi lebar efektif menjadi $34\text{ mm}$ untuk gaya tarik yang sama, tegangan tarik rata-rata akar gigi naik sebesar $(40/34 - 1) \times 100\% = +17{,}6\%$. <strong>Latihan:</strong> Hitung persentase kenaikan tegangan akar gigi jika lebar efektif berkurang dari $48\text{ mm}$ menjadi $42\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis perpindahan panas, aliran udara/hidrogen, dan penurunan tekanan di dalam saluran sub-slot TIDAK dibahas di buku ini (dibahas tuntas di Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan geometri badan rotor sebelum masuk ke ujung kumparan pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memperdalam alur sub-slot tanpa menghitung ulang tegangan luluh di akar gigi.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Konstruksi Rotor 2 Kutub vs 4 Kutub</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan proporsi fisik, kekuatan mekanis, dan distribusi beban antara rotor 3.000 rpm dan 1.500 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan parameter dimensi, gaya sentrifugal, dan jumlah slot antara generator turbin 2 kutub dan 4 kutub (Sumber: IEC 60034-3:2020; Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Rotor 2 kutub ($3.000\text{ rpm}$, turbin uap fosil/gas): diameter lebih kecil (0,9–1,3 m), gaya sentrifugal sangat tinggi.</li><li>Rotor 4 kutub ($1.500\text{ rpm}$, turbin nuklir/uap daya besar): diameter jauh lebih besar (1,5–2,0 m), panjang aksial relatif lebih pendek.</li><li>Perbandingan kecepatan keliling pada daya yang sama ($S > 1.000\text{ MVA}$ lebih ekonomis pada 4 kutub).</li><li>Konsekuensi berat tempa (*forging*) dan kebutuhan fasilitas pengangkutan (*shipping envelope*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rotor 2 kutub, rotor 4 kutub, percepatan sentrifugal ($a_c = \omega_m^2 r$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio percepatan sentrifugal pada radius yang sama: $\frac{a_{c,2p}}{a_{c,4p}} = \left(\frac{3.000}{1.500}\right)^2 = 4$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada radius $r = 0{,}5\text{ m}$, rotor 2 kutub ($3.000\text{ rpm}$) mengalami percepatan sentrifugal $a_c = (314{,}16)^2 \times 0{,}5 = 49.348\text{ m/s}^2 \approx 5.030\,g$. Untuk rotor 4 kutub ($1.500\text{ rpm}$) pada radius $r = 0{,}8\text{ m}$, $a_c = (157{,}08)^2 \times 0{,}8 = 19.739\text{ m/s}^2 \approx 2.012\,g$ (kurang dari setengahnya walau berdiameter jauh lebih besar). <strong>Latihan:</strong> Hitung percepatan sentrifugal dalam satuan $g$ ($9{,}81\text{ m/s}^2$) pada radius $0{,}6\text{ m}$ di putaran $3.600\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas siklus termodinamika turbin nuklir atau uap.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke analisis *retaining ring* Bab 4 yang sangat dipengaruhi nilai $a_c$.</p>
  <h4>Kesalahan umum</h4><p>Memilih rotor 2 kutub untuk unit daya ultra-besar di atas 1.200 MVA tanpa memperhatikan batas diameter baja tempa dan panjang kritis poros.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Cincin Penahan (Retaining Rings), End-Winding Rotor, dan Tegangan Sentrifugal</h2></summary>
<p><strong>Catatan:</strong> Konstruksi dan integritas mekanis komponen paling kritis pada rotor silinder: *retaining ring* penahan ujung kumparan medan.</p>
  <details>
  <summary><h3>A. Fungsi dan Geometri Cincin Penahan (Retaining Rings / End Bells)</h3></summary>
  <p><strong>Catatan:</strong> Struktur silinder berkekuatan tinggi yang menahan belitan ujung (*end-turn*) rotor terhadap gaya sentrifugal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja *retaining ring*, metode penguncian (*spindle-mounted* vs *body-mounted*), dan risiko kegagalannya (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Beban yang ditahan: massa sendiri *retaining ring* ditambah gaya sentrifugal seluruh *end-winding* dan blok isolasi.</li><li>Konfigurasi *body-mounted* (dipasang susut pada badan rotor) vs *spindle-mounted* (menumpu pada poros).</li><li>Komponen *centering ring* / *end disc* di sisi ujung luar.</li><li>Pengaruh celah ekspansi aksial agar tembaga dapat memuai tanpa merusak cincin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Retaining ring, *shrink fit*, *body-mounted*, *hoop stress* ($\sigma_\theta$), *centering ring*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan *hoop* (tangen) akibat massa sendiri cincin berdinding tipis: $\sigma_{\theta,\text{self}} = \rho\,r_m^2\,\omega_m^2$ (dengan $\rho$ massa jenis baja $\approx 7.900\text{ kg/m}^3$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> *Retaining ring* baja non-magnetik ($\rho = 7.900\text{ kg/m}^3$) dengan radius rata-rata $r_m = 0{,}52\text{ m}$ berputar pada $3.000\text{ rpm}$ ($\omega_m = 314{,}16\text{ rad/s}$). Tegangan *hoop* akibat massa cincin sendiri adalah $\sigma_{\theta,\text{self}} = 7.900 \times (0{,}52)^2 \times (314{,}16)^2 \approx 210{,}9\text{ MPa}$ (belum termasuk beban tembaga *end-winding*). <strong>Latihan:</strong> Hitung $\sigma_{\theta,\text{self}}$ untuk cincin beradius rata-rata $0{,}48\text{ m}$ pada putaran $3.600\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik pendinginan area *end-winding* dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung beban sentrifugal Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi massa *retaining ring* sendiri saat menghitung tegangan *hoop* total.</p>
  </details>
  <details>
  <summary><h3>B. Material 18Mn18Cr vs 18Mn5Cr dan Korosi Tegangan (SCC)</h3></summary>
  <p><strong>Catatan:</strong> Evolusi paduan baja austenitik non-magnetik untuk mencegah *Stress Corrosion Cracking* (SCC) dan mengurangi rugi fluks bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan ketahanan korosi tegangan baja 18Mn18Cr terhadap generasi lama 18Mn5Cr (Sumber: IEEE C50.13-2014; Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa harus non-magnetik: mencegah bocornya fluks kutub ke arah aksial yang menimbulkan panas dan menurunkan efisiensi.</li><li>Kelemahan historis 18Mn5Cr (rentan retak SCC bila terpapar kelembapan/air).</li><li>Keunggulan 18Mn18Cr (kandungan kromium tinggi + pengerjaan dingin/*cold expansion* menghasilkan $\sigma_y > 1.000\text{ MPa}$ dan tahan SCC).</li><li>Pentingnya inspeksi berkala dye-penetrant (PT) dan ultrasonik pada cincin lama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>18Mn18Cr, 18Mn5Cr, SCC (*Stress Corrosion Cracking*), *cold expansion*, austenitik non-magnetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas tegangan kerja maksimum umumnya dibatasi $\sigma_{\text{total}} \le 0{,}65\,\sigma_y$ pada kecepatan nominal dan $\le 0{,}85\,\sigma_y$ pada *overspeed* 120%.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Cincin penahan 18Mn18Cr dengan $\sigma_y = 1.150\text{ MPa}$ memiliki batas tegangan izin nominal $0{,}65 \times 1.150 = 747{,}5\text{ MPa}$ dan batas *overspeed* $0{,}85 \times 1.150 = 977{,}5\text{ MPa}$. <strong>Latihan:</strong> Tentukan batas tegangan nominal dan *overspeed* untuk material cincin dengan $\sigma_y = 1.000\text{ MPa}$.</p>
  <h4>Batas Cakupan</h4><p>Kimia korosi metalurgi lanjutan dibahas di Bidang 07/02.</p>
  <h4>Keterkaitan</h4><p>Menentukan jadwal inspeksi non-destruktif pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kondensasi air terjadi di dalam casing saat generator diam (standby) pada unit yang masih memakai cincin 18Mn5Cr.</p>
  </details>
  <details>
  <summary><h3>C. Pemasangan Susut (Shrink-Fit) dan Perhitungan Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Metode perakitan cincin penahan pada dudukan badan rotor dengan pemanasan terkontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung toleransi interferensi termal dan temperatur pemanasan untuk perakitan *shrink-fit* yang aman (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip *shrink fit*: diameter dalam cincin dibuat sedikit lebih kecil dari diameter luar dudukan rotor (*interferensi*).</li><li>Pemanasan induksi seragam (umumnya $220$–$280^\circ\text{C}$) agar tidak mengubah sifat pengerjaan dingin baja.</li><li>Menjaga kontak tekan tetap positif bahkan saat rotor berputar pada *overspeed* 120% (tidak boleh lepas duduk).</li><li>Penggunaan pasak (*locking ring / bayonet / snap ring*) untuk mencegah pergeseran aksial.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Interferensi ($\Delta d$), koefisien muai termal ($\alpha$), kenaikan suhu ($\Delta T$), *bayonet lock*.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\Delta d_{\text{panas}} = \alpha\,d\,\Delta T$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> *Retaining ring* berdiameter dalam $d = 1.000\text{ mm}$ ($\alpha = 16 \times 10^{-6}/\text{K}$) membutuhkan pemuaian radial/diametral minimum $2{,}8\text{ mm}$ (interferensi + kelonggaran pasang). Kenaikan suhu minimum yang dibutuhkan adalah $\Delta T = \frac{2{,}8}{16 \times 10^{-6} \times 1.000} = 175\text{ K}$. Bila suhu ruang $25^\circ\text{C}$, cincin harus dipanaskan hingga $200^\circ\text{C}$. <strong>Latihan:</strong> Hitung pemuaian diametral cincin $d = 1.150\text{ mm}$ ($\alpha = 16 \times 10^{-6}/\text{K}$) saat dipanaskan dari $25^\circ\text{C}$ ke $245^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pemanasan spesifik bergantung instruksi OEM.</p>
  <h4>Keterkaitan</h4><p>Mencegah pergeseran aksial yang dijelaskan pada Subbab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Memanaskan *retaining ring* melebihi suhu batas OEM ($>300^\circ\text{C}$) sehingga kekuatan luluh akibat *cold work* menurun permanen.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi End-Winding Rotor dan Blok Penjarak Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Penataan lengkungan tembaga di luar panjang inti slot dan dukungan mekanis blok penjarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penyusunan *end-turn* dan blok isolasi agar tahan terhadap pemuaian termal dan gaya sentrifugal (Sumber: Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Susunan kumparan konsentris berlapis yang membentuk keranjang silinder.</li><li>Blok penjarak insulasi (*insulating spacer blocks*) dari laminasi kaca-epoksi (G10/FR4) atau Nomex.</li><li>Cincin isolasi dalam (*inner insulating liner*) yang memisahkan *end-winding* dari dinding dalam *retaining ring*.</li><li>Masalah klasik: fenomena *copper dusting* (serbuk tembaga akibat gesekan mikro saat siklus start-stop).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>End-winding, *spacer block*, *insulating liner*, *copper dusting*, siklus start-stop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemuaian aksial bebas tembaga relatif terhadap baja rotor: $\Delta L_{\text{rel}} = (\alpha_{\text{Cu}} - \alpha_{\text{Fe}})\,L_h\,\Delta T$. Dengan $\alpha_{\text{Cu}} \approx 16{,}5 \times 10^{-6}/\text{K}$ dan $\alpha_{\text{Fe}} \approx 11{,}5 \times 10^{-6}/\text{K}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk setengah panjang aktif belitan rotor $L_h = 2{,}5\text{ m}$ dan kenaikan suhu operasi $\Delta T = 70\text{ K}$, pemuaian relatif tembaga terhadap baja rotor adalah $\Delta L_{\text{rel}} = (16{,}5 - 11{,}5) \times 10^{-6} \times 2{,}5 \times 70 = 0{,}875\text{ mm}$ di tiap sisi ujung. <strong>Latihan:</strong> Hitung pemuaian relatif di tiap ujung jika $L_h = 3{,}0\text{ m}$ dan $\Delta T = 85\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis kelelahan siklik *low-cycle fatigue* dibahas hanya pada level konsep.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pemilihan isolasi medan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengunci *end-winding* terlalu kaku tanpa celah luncur sehingga pemuaian termal menekan *retaining ring* atau menekuk konduktor.</p>
  </details>
  <details>
  <summary><h3>E. Rugi Fluks Bocor dan Pemanasan End-Region</h3></summary>
  <p><strong>Catatan:</strong> Interaksi fluks bocor ujung kumparan dengan cincin penahan dan pelat ujung inti stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak elektromagnetik celah ujung dan peran fluks perisai (*flux shield*) pada bagian ujung (Sumber: Pyrhönen et al., 2014; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Terbentuknya fluks aksial di ujung mesin terutama saat generator beroperasi under-excited (leading PF).</li><li>Pemanasan lokal pada ujung *retaining ring* dan gigi terluar inti stator.</li><li>Peran cincin penahan non-magnetik dan pelat tembaga *flux shield* pada stator.</li><li>Hubungan dengan pembatasan daya reaktif pada sisi *leading* diagram kapabilitas $P$–$Q$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>End-region leakage flux, *leading power factor*, *flux shield*, *copper screen*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi arus eddy lokal sebanding dengan kuadrat rapat fluks aksial dan kuadrat frekuensi: $P_e \propto f^2\,B_{\text{ax}}^2\,t^2 / \rho_e$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika operasi under-excited menyebabkan rapat fluks bocor aksial $B_{\text{ax}}$ naik sebesar $25\%$ (dari $0{,}20\text{ T}$ ke $0{,}25\text{ T}$), maka rugi arus eddy lokal pada gigi ujung meningkat dengan faktor $(1{,}25)^2 = 1{,}5625$, atau naik $+56{,}25\%$. <strong>Latihan:</strong> Hitung persentase kenaikan rugi arus eddy lokal bila $B_{\text{ax}}$ meningkat sebesar $40\%$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan sistem pendinginan ujung inti stator dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan *stepped core* pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan generator jauh ke daerah *leading* tanpa memantau suhu gigi ujung stator (*end-core RTD*).</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Rotor Kutub Menonjol (Salient Pole) 6–8+ Kutub: Rim, Pole Body, dan Pole Shoe</h2></summary>
<p><strong>Catatan:</strong> Konstruksi detail generator sinkron kecepatan rendah hingga menengah (PLTA dan PLTD): spider, rim laminasi, bodi kutub, sepatu kutub, dan pengikatan mekanis.</p>
  <details>
  <summary><h3>A. Arsitektur Rangka Rotor (Spider / Hub) dan Rim Laminasi</h3></summary>
  <p><strong>Catatan:</strong> Susunan hub tengah, jari-jari (*spokes*), dan cincin rim berlaminasi pada generator hidro berdiameter besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konstruksi *floating rim* (laminated rim) pada generator kutub menonjol diameter besar (Sumber: IEEE C50.12-2025; Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Penggunaan *rotor spider* (hub + lengan jari-jari) untuk menghubungkan poros ke rim.</li><li>Konstruksi *floating rim* dari ribuan segmen baja lembaran tipis yang ditumpuk tumpang tindih (*staggered*) dan dikunci baut tembus (*through-bolts*).</li><li>Keuntungan rim laminasi: mengurangi risiko cacat tempa besar dan memudahkan perakitan di lokasi PLTA.</li><li>Penggunaan *radial keys* agar rim tetap konsentris saat memuai akibat gaya sentrifugal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rotor spider, *floating rim*, *radial key*, *through-bolt*, segmen laminasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi radial bebas cincin rim saat berputar: $\Delta r = \frac{\sigma_\theta\,r}{E}$ (dengan modulus Young baja $E \approx 200\text{ GPa}$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Rim baja generator hidro beradius $r = 3{,}0\text{ m}$ mengalami tegangan *hoop* $\sigma_\theta = 100\text{ MPa}$ saat berputar. Ekspansi radialnya adalah $\Delta r = \frac{100 \times 10^6 \times 3{,}0}{200 \times 10^9} = 0{,}0015\text{ m} = 1{,}5\text{ mm}$. <strong>Latihan:</strong> Hitung ekspansi radial rim beradius $2{,}4\text{ m}$ pada tegangan *hoop* $120\text{ MPa}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas saluran udara pendingin di dalam jari-jari spider (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi dudukan fisik bagi bodi kutub pada Subbab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengunci rim ke spider secara kaku tanpa *radial key* geser sehingga terjadi tegangan tekuk berlebihan akibat pemuaian sentrifugal.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Pole Body (Inti Kutub) dan Pole Shoe (Sepatu Kutub)</h3></summary>
  <p><strong>Catatan:</strong> Desain inti kutub berlaminasi dan lengkungan sepatu kutub untuk membentuk gelombang tegangan sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan profil *pole body* dan *pole shoe* serta metode laminasi dan pengepakan pelat baja (Sumber: Pyrhönen et al., 2014; IEEE C50.12-2025).</p>
  <h4>Poin bahasan</h4><ul><li>Laminasi *pole body* baja karbon ketebalan 1–2 mm untuk menekan rugi arus eddy permukaan.</li><li>Pelat ujung tebal (*end plates / pole clamping plates*) di sisi depan dan belakang yang dikencangkan baut.</li><li>Bentuk sepatu kutub melengkung eksentris (*chamfered pole shoe*) agar celah udara lebih lebar di tepi kutub.</li><li>Rasio busur kutub terhadap jarak kutub (*pole arc to pole pitch ratio* $\alpha_i \approx 0{,}65$–$0{,}72$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pole body, *pole shoe*, *pole pitch* ($\tau_p$), *pole arc* ($b_p$), rasio $\alpha_i = b_p / \tau_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak kutub: $\tau_p = \frac{\pi\,D}{p}$, dan rasio busur kutub $\alpha_i = \frac{b_p}{\tau_p}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator hidro 12 kutub memiliki diameter dalam stator $D = 4{,}8\text{ m}$. Jarak kutub adalah $\tau_p = \frac{\pi \times 4{,}8}{12} = 1{,}257\text{ m}$. Untuk rasio busur kutub $\alpha_i = 0{,}70$, lebar busur sepatu kutub adalah $b_p = 0{,}70 \times 1{,}257 = 0{,}880\text{ m}$. <strong>Latihan:</strong> Hitung $\tau_p$ dan $b_p$ untuk generator 8 kutub berdiameter $D = 3{,}2\text{ m}$ dengan $\alpha_i = 0{,}68$.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan kurva B-H material baja spesifik disinggung di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan desain kumparan medan di Bab 6 dan *damper winding* di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sepatu kutub dengan celah udara seragam datar yang menghasilkan harmonisa fluks ke-3 dan ke-5 terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Metode Pengikatan Kutub pada Rim (Dovetail, T-Head, dan Baut)</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme mekanis untuk menyalurkan gaya sentrifugal kutub dan kumparan medan ke rim rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban sentrifugal satu kutub beserta kumparannya dan mengevaluasi tegangan sambungan *dovetail* (Sumber: IEEE C50.12-2025; Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Sambungan *dovetail* tunggal atau ganda (*double dovetail*) dengan pasak tirus (*tapered keys*).</li><li>Sambungan *T-head* (palu) untuk generator dengan gaya sentrifugal sangat besar.</li><li>Sambungan baut radial (*bolted-on pole*) pada generator kecepatan menengah (mis. genset diesel 1.500 rpm).</li><li>Kemudahan pencabutan satu kutub tanpa membongkar keseluruhan rotor (*individual pole removal*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dovetail, *T-head*, *tapered key*, gaya sentrifugal kutub ($F_{c,\text{pole}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$F_{c,\text{pole}} = m_{\text{pole}}\cdot r_{\text{cg}}\cdot \omega_m^2$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Satu kutub lengkap (inti + sepatu + tembaga) bermassa $m_{\text{pole}} = 450\text{ kg}$ memiliki pusat massa pada radius $r_{\text{cg}} = 1{,}8\text{ m}$ dan berputar pada $500\text{ rpm}$ ($\omega_m = 52{,}36\text{ rad/s}$). Gaya sentrifugal yang ditahan sambungan *dovetail* adalah $F_{c,\text{pole}} = 450 \times 1{,}8 \times (52{,}36)^2 \approx 2.220{,}7\text{ kN} \approx 2{,}22\text{ MN}$. <strong>Latihan:</strong> Hitung gaya sentrifugal satu kutub bermassa $320\text{ kg}$, $r_{\text{cg}} = 1{,}5\text{ m}$, pada $600\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis retak fatik ulir baut radial tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan desain rim pada Subbab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sambungan *bolted-on* biasa pada generator hidro berdiameter besar dengan kecepatan *runaway* tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Penyokong Kumparan Antar-Kutub (Inter-Pole Coil Supports / V-Blocks)</h3></summary>
  <p><strong>Catatan:</strong> Blok penyangga mekanis untuk menahan komponen tangensial gaya sentrifugal kumparan medan pada kutub menonjol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan timbulnya komponen gaya tangensial pada kumparan kutub menonjol dan cara menahannya dengan *coil support* (Sumber: IEEE C50.12-2025).</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa kumparan pada sisi miring kutub mengalami gaya menjauhi sumbu kutub (komponen tangensial).</li><li>Konstruksi *V-block* atau *wedge support* dari baja/aluminium berinsulasi di antara dua kutub bersebelahan.</li><li>Perlindungan isolasi samping kumparan terhadap tekanan kontak lokal.</li><li>Pengaruh gaya tangensial terhadap kemungkinan melendutnya kumparan saat *runaway speed*.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya tangensial ($F_t$), *inter-pole coil support*, *V-block*, sudut antar-kutub ($\gamma = 360^\circ/p$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Komponen gaya tangensial per sisi kumparan kira-kira: $F_t = F_c \cdot \sin\left(\frac{\pi}{p}\right)$ (menurun saat jumlah kutub $p$ semakin besar).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator 6 kutub ($\pi/6 = 30^\circ$, $\sin 30^\circ = 0{,}50$) memiliki gaya sentrifugal sisi kumparan $F_c = 400\text{ kN}$. Komponen tangensial yang mendorong kumparan ke ruang antar-kutub mencapai $F_t = 400 \times 0{,}50 = 200\text{ kN}$ (sangat besar sehingga wajib memakai *coil support*). <strong>Latihan:</strong> Hitung gaya tangensial jika jumlah kutub diperbesar menjadi 12 kutub dengan $F_c = 400\text{ kN}$.</p>
  <h4>Batas Cakupan</h4><p>Aliran udara antar-kutub dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri kutub Bab 5 dengan perakitan kumparan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan *inter-pole coil support* pada generator 6 atau 8 kutub berkecepatan tinggi sehingga sisi kumparan mengembang dan menyentuh kutub sebelah.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Poros Vertikal (Hidro) vs Poros Horizontal (Diesel/Kaplan)</h3></summary>
  <p><strong>Catatan:</strong> Implikasi orientasi poros terhadap konstruksi rotor, bantalan dorong, dan tata letak gedung pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan beban mekanis utama antara konfigurasi poros vertikal (*umbrella/suspended*) dan poros horizontal (Sumber: IEEE C50.12-2025; IEC 60034-7:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Poros vertikal tipe *suspended* (bantalan dorong di atas rotor) vs *umbrella* (bantalan dorong di bawah rotor).</li><li>Beban aksial total pada bantalan dorong vertikal = berat rotor generator + berat runner turbin + gaya dorong hidrolik.</li><li>Konfigurasi horizontal untuk genset diesel/gas menengah (bantalan jurnal/rol di dua ujung).</li><li>Kebutuhan pelumasan *jacking oil* saat start awal pada poros vertikal berat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Poros vertikal, *umbrella*, *suspended*, bantalan dorong (*thrust bearing*), *guide bearing*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total beban statis vertikal bantalan dorong: $W_{\text{tot}} = (m_{\text{gen}} + m_{\text{turb}})\,g + F_{\text{hyd}}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Unit PLTA vertikal memiliki massa rotor generator $180\text{ ton}$, runner & poros turbin $95\text{ ton}$, dan gaya dorong hidrolik ke bawah $F_{\text{hyd}} = 450\text{ kN}$. Beban aksial total yang ditopang bantalan dorong adalah $(180 + 95) \times 1.000 \times 9{,}81 + 450.000 = 3.147{,}75\text{ kN} \approx 3{,}15\text{ MN}$. <strong>Latihan:</strong> Hitung beban aksial total bantalan dorong bila $m_{\text{gen}} = 120\text{ ton}$, $m_{\text{turb}} = 60\text{ ton}$, dan $F_{\text{hyd}} = 300\text{ kN}$.</p>
  <h4>Batas Cakupan</h4><p>Detail sistem minyak pelumas hidrolik berada di luar cakupan kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan desain rangka dan dudukan bantalan di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menentukan kapasitas bantalan dorong hanya berdasarkan berat rotor generator tanpa memperhitungkan berat turbin dan gaya dorong air.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Kumparan Medan Rotor (Field Winding): Konduktor, Isolasi, dan Impedansi Termal</h2></summary>
<p><strong>Catatan:</strong> Desain dan fabrikasi belitan medan DC pada rotor silinder maupun kutub menonjol: strip tembaga, isolasi antar-lilitan, sambungan kutub, dan ketahanan mekanis.</p>
  <details>
  <summary><h3>A. Konduktor Strip Tembaga Padat dan Berongga (Hollow Copper)</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan penampang strip tembaga untuk menahan arus eksitasi tinggi dan tekanan mekanis radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan luas penampang dan kebutuhan rapat arus pada konduktor kumparan medan rotor (Sumber: Boldea, 2016; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Penggunaan *edge-wound flat copper strip* untuk efisiensi ruang slot (*space factor*) tinggi.</li><li>Penambahan perak (*silver-bearing copper*, ~0,08–0,12% Ag) untuk meningkatkan ketahanan mulur (*creep resistance*) terhadap gaya sentrifugal dan termal.</li><li>Penggunaan strip tembaga berongga (*hollow conductor*) pada unit daya besar untuk jalur geometris aliran media internal.</li><li>Nilai kerapatan arus tipikal medan rotor ($J_f \approx 3$–$6\text{ A/mm}^2$ pada konstruksi konvensional).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konduktor strip (*flat strip*), *silver-bearing copper*, *space factor*, rapat arus ($J_f$, $\text{A/mm}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Luas penampang konduktor medan: $A_f = I_f / J_f$, dan rugi tembaga rotor $P_{\text{Cu},f} = I_f^2\,R_f(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kumparan medan rotor membawa arus DC nominal $I_f = 1.200\text{ A}$ dengan rapat arus desain $J_f = 4{,}0\text{ A/mm}^2$. Luas penampang strip tembaga yang dibutuhkan adalah $A_f = 1.200 / 4{,}0 = 300\text{ mm}^2$ (misalnya strip ukuran $30\text{ mm} \times 10\text{ mm}$). <strong>Latihan:</strong> Hitung luas penampang strip tembaga dan rugi $I^2 R$ jika $I_f = 850\text{ A}$, $J_f = 3{,}4\text{ A/mm}^2$, dan $R_f = 0{,}18\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan aliran fluida dan koefisien konveksi di dalam *hollow conductor* dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan dimensi isolasi pada Subbab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tembaga anil lunak biasa tanpa perak pada rotor turbo 3.000 rpm sehingga terjadi deformasi mulur permanen pada lilitan.</p>
  </details>
  <details>
  <summary><h3>B. Isolasi Antar-Lilitan (Turn-to-Turn) dan Isolasi Tanah (Slot Armor)</h3></summary>
  <p><strong>Catatan:</strong> Sistem isolasi komposit untuk menahan tegangan eksitasi, getaran mekanis, dan suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi material isolasi antar-lilitan dan *slot liner* sesuai kelas termal (Sumber: Stone et al., 2014; IEC 60034-18-31:2012).</p>
  <h4>Poin bahasan</h4><ul><li>Isolasi antar-lilitan (*turn insulation*): laminasi Nomex/Mica/Glass-epoxy tipis tahan tekan.</li><li>Isolasi ke tanah (*slot cell / groundwall*): *slot armor* berbentuk U dari komposit kaca-epoksi (G11) atau Nomex.</li><li>Kerentanan hubungan singkat antar-lilitan (*shorted turns*) akibat gesekan mekanis dan *copper dusting*.</li><li>Kebutuhan kekuatan tekan tinggi karena tiap lilitan menanggung beban sentrifugal lilitan di bawahnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Turn-to-turn insulation, *slot armor*, *shorted turn*, kekuatan dielektrik (kV/mm), tekanan kontak (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan GGL magnetomotor akibat hubung singkat sebagian lilitan: $\frac{\Delta \text{MMF}}{\text{MMF}} = \frac{N_{\text{short}}}{N_{\text{tot}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Satu kutub rotor memiliki $N_{\text{tot}} = 120$ lilitan dan arus eksitasi $I_f = 900\text{ A}$ ($\text{MMF} = 108.000\text{ A-t}$). Jika terjadi hubung singkat pada $N_{\text{short}} = 6$ lilitan, MMF kutub tersebut turun $6/120 = 5\%$ (hilang $5.400\text{ A-t}$), menimbulkan ketidakseimbangan magnetik dan getaran 1X. <strong>Latihan:</strong> Hitung persentase kehilangan MMF bila 4 dari 160 lilitan pada satu kutub mengalami hubung singkat.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik *flux probe* untuk deteksi *shorted turns* dibahas ringkas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan ketahanan termal pada Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan isolasi kertas-epoksi tipis tanpa ketahanan abrasi pada zona *end-turn* yang sering bergeser saat *start-stop*.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Kumparan Kutub Menonjol (Strip-on-Edge vs Multi-Layer)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan lilitan kawat bundar/segi empat berlapis banyak vs kumparan pita tembaga berdiri (*strip-on-edge*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi dan jumlah lilitan kumparan medan kutub menonjol pada suhu operasi (Sumber: Pyrhönen et al., 2014; IEEE C50.12-2025).</p>
  <h4>Poin bahasan</h4><ul><li>Kumparan *strip-on-edge* (daya menengah–besar): hanya 1 lapis melilit inti kutub, kontak mekanis sangat kokoh.</li><li>Kumparan *multi-layer rectangular wire* (daya kecil–menengah): lebih banyak lilitan dengan arus eksitasi lebih kecil.</li><li>Kerah isolasi atas dan bawah (*top & bottom insulating collars*) untuk jarak rambat (*creepage distance*).</li><li>Pengepresan kumparan (*coil baking & pressing*) agar tidak longgar saat berputar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Strip-on-edge, *insulating collar*, *mean length of turn* ($L_{mt}$), resistivitas tembaga ($\rho_{\text{Cu}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resistansi DC medan pada suhu $T$: $R_f(T) = R_f(20^\circ\text{C})\,[1 + \alpha_{\text{Cu}}(T - 20)]$, dengan $\alpha_{\text{Cu}} = 0{,}00393/\text{K}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kumparan medan memiliki resistansi dingin $R_f(20^\circ\text{C}) = 0{,}25\,\Omega$. Saat beroperasi pada suhu rata-rata $T = 100^\circ\text{C}$ ($\Delta T = 80\text{ K}$), resistansinya naik menjadi $R_f(100^\circ\text{C}) = 0{,}25 \times [1 + 0{,}00393 \times 80] = 0{,}25 \times 1{,}3144 = 0{,}3286\,\Omega$. <strong>Latihan:</strong> Hitung resistansi kumparan medan pada $115^\circ\text{C}$ jika resistansi terukur pada $25^\circ\text{C}$ adalah $0{,}40\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Pembuangan panas antar-lilitan dengan sirip pendingin dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan desain *pole body* Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Merancang tegangan eksitasi *ceiling voltage* memakai resistansi dingin $20^\circ\text{C}$ sehingga exciter gagal mencukupi tegangan saat rotor panas.</p>
  </details>
  <details>
  <summary><h3>D. Sambungan Antar-Kutub (Pole-to-Pole Jumpers) dan Lead Bores</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi penghubung seri antar-kumparan kutub serta jalur kabel DC melewati poros berongga ke slip ring atau dioda putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sambungan mekanis-listrik antar-kutub dan saluran kabel aksial poros (*bore lead*) (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Sambungan *pole-to-pole jumper* dari tembaga fleksibel berlapis (*braided/laminated copper*) untuk meredam getaran.</li><li>Metode penyambungan: pematrian perak (*silver brazing*) dengan kontrol kualitas ultrasonik/visual.</li><li>Konstruksi *radial terminal stud* dan *axial bore lead* di dalam poros rotor silinder.</li><li>Segel kedap gas (khusus desain tertutup) pada titik keluarnya stud terminal rotor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pole-to-pole jumper, *silver brazing*, *radial stud*, *bore lead*, ekspansi diferensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan jatuh kontak maksimum pada tiap sambungan diupayakan sangat rendah ($< 5\text{ mV}$ pada arus nominal). Rugi satu sambungan: $P_j = I_f^2 \cdot R_j$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada arus medan $I_f = 1.500\text{ A}$, satu sambungan *jumper* dengan resistansi kontak buruk $R_j = 15\,\mu\Omega$ menghasilkan rugi daya lokal $P_j = (1.500)^2 \times 15 \times 10^{-6} = 33{,}75\text{ W}$ di satu titik kecil yang dapat melelehkan solder lunak. <strong>Latihan:</strong> Hitung rugi daya lokal pada sambungan bila $I_f = 1.000\text{ A}$ dan $R_j = 25\,\mu\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain sikat dan dioda putar dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kumparan medan dengan sistem eksitasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sambungan *jumper* batang kaku tanpa lengkungan fleksibel sehingga patah lelah akibat ekspansi termal siklik.</p>
  </details>
  <details>
  <summary><h3>E. Gaya Sentrifugal dan Tekanan Radial Kumparan dalam Slot</h3></summary>
  <p><strong>Catatan:</strong> Distribusi gaya tekan antar-lapis konduktor di dalam slot rotor silinder dan deformasi kompresi isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan radial rata-rata pada lapisan isolasi terdalam di dalam slot rotor (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Tekanan meningkat kumulatif dari lilitan teratas (dekat baji) menuju lilitan terbawah (dekat dasar slot).</li><li>Batas kekuatan tekan isolasi komposit pada suhu operasi (umumnya hingga 50–100 MPa).</li><li>Risiko pergeseran kumparan (*coil migration*) saat kecepatan rotor dinaikkan/diturunkan.</li><li>Fungsi lapisan pengganjal keras (*filler strips*) di bawah baji untuk distribusi beban merata.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tekanan radial ($p_r$), *coil migration*, *filler strip*, gaya sentrifugal kumulatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan pada baji akibat seluruh tumpukan tembaga selebar slot $w_s$: $p_w = \frac{F_c'}{w_s}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah slot rotor memiliki lebar bersih $w_s = 32\text{ mm} = 0{,}032\text{ m}$ dan beban sentrifugal total kumparan per meter panjang $F_c' = 640\text{ kN/m}$. Tekanan kontak rata-rata pada baji dan lapisan isolasi atas adalah $p_w = \frac{640.000}{0{,}032} = 20{,}0\text{ MPa}$. <strong>Latihan:</strong> Hitung tekanan rata-rata bila $F_c' = 720\text{ kN/m}$ dan lebar slot $w_s = 36\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan viskoelastis jangka panjang isolasi di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis mekanis slot pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasang isolasi terlalu tipis di bawah baji sehingga tekanan lokal melampaui kekuatan tekan material.</p>
  </details>
  <details>
  <summary><h3>F. Pengukuran Impedansi AC dan Induktansi Medan ($L_f$)</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik listrik kumparan medan dan responsnya terhadap perubahan tegangan eksitasi (konstanta waktu $\tau_{d0}'$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung induktansi dan konstanta waktu rangkaian medan rotor untuk perancangan eksitasi (Sumber: Kundur, 1994; IEEE Std 115-2019).</p>
  <h4>Poin bahasan</h4><ul><li>Induktansi diri medan sangat besar ($L_f$ orde henry) sehingga membatasi kecepatan perubahan arus.</li><li>Peran konstanta waktu transien hubung terbuka sumbu-$d$ ($\tau_{d0}' = L_f / R_f$).</li><li>Deteksi dini *shorted turn* melalui uji jatuh tegangan AC (*AC impedance test / pole drop test*) saat rotor diam.</li><li>Kebutuhan resistor pelepas medan (*field discharge resistor*) saat sakelar medan dibuka.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Induktansi medan ($L_f$, H), konstanta waktu ($\tau_{d0}'$, s), energi magnetik ($E_m$, J), *pole drop test*.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\tau_{d0}' = \frac{L_f}{R_f}, \qquad E_m = \frac{1}{2} L_f\,I_f^2$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kumparan medan generator besar memiliki induktansi $L_f = 1{,}8\text{ H}$ dan resistansi panas $R_f = 0{,}30\,\Omega$. Konstanta waktu medan adalah $\tau_{d0}' = 1{,}8 / 0{,}30 = 6{,}0\text{ s}$. Pada arus nominal $I_f = 1.000\text{ A}$, energi magnetik yang tersimpan mencapai $E_m = 0{,}5 \times 1{,}8 \times (1.000)^2 = 900\text{ kJ}$. <strong>Latihan:</strong> Hitung $\tau_{d0}'$ dan $E_m$ jika $L_f = 2{,}4\text{ H}$, $R_f = 0{,}40\,\Omega$, dan $I_f = 800\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi stabilitas regulator tegangan otomatis (AVR) dibahas pada rumpun sistem tenaga.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan proteksi *field discharge* pada Bab 16 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Memutus rangkaian DC medan secara langsung tanpa resistor pelepas sehingga memicu tegangan lonjakan induktif ribuan volt.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Belitan Peredam (Damper / Amortisseur Winding) dan Stabilitas Elektromagnetik</h2></summary>
<p><strong>Catatan:</strong> Konstruksi batang dan cincin hubung singkat peredam pada sepatu kutub menonjol maupun ekuivalen baji konduktif pada rotor silinder.</p>
  <details>
  <summary><h3>A. Fungsi Elektromagnetik Belitan Peredam (Amortisseur Winding)</h3></summary>
  <p><strong>Catatan:</strong> Peran peredaman ayunan rotor (*hunting*), arus urutan negatif, dan pembatasan tegangan lebih saat gangguan tak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tiga fungsi utama *damper winding* dalam operasi transien dan beban tak seimbang (Sumber: Kundur, 1994; Chapman, 2012).</p>
  <h4>Poin bahasan</h4><ul><li>Meredam osilasi mekanis rotor di sekitar kecepatan sinkron (*hunting*) dengan membangkitkan torsi induksi asinkron.</li><li>Menyediakan jalur impedansi rendah bagi arus urutan negatif ($I_2$) sehingga menekan pemanasan rotor.</li><li>Menekan lonjakan tegangan transien pada fasa sehat saat terjadi hubung singkat satu fasa ke tanah.</li><li>Meningkatkan kemampuan *asynchronous starting* pada motor/kompensator sinkron.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Damper / *amortisseur winding*, *hunting*, slip ($s$), arus urutan negatif ($I_2$), reaktansi subtransien ($X_d'', X_q''$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi arus yang diinduksikan ke batang peredam akibat arus urutan negatif stator: $f_{\text{damper}} = 2\,f_s$ ($100\text{ Hz}$ pada sistem 50 Hz; $120\text{ Hz}$ pada 60 Hz).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator 50 Hz melayani beban satu fasa tak seimbang yang menghasilkan komponen arus urutan negatif $I_2 = 0{,}08\text{ p.u.}$ Arus induksi pada belitan peredam berosilasi pada frekuensi $f_{\text{damper}} = 2 \times 50 = 100\text{ Hz}$. <strong>Latihan:</strong> Tentukan frekuensi arus induksi pada batang peredam untuk sistem 60 Hz bila terjadi beban tak seimbang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain *power system stabilizer* (PSS) pada kontrol eksitasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konstruksi *pole shoe* Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan belitan peredam pada generator hidro terhubung ke jaringan tak seimbang atau beban industri satu fasa besar.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Batang Peredam dan Cincin Hubung Singkat (End Rings)</h3></summary>
  <p><strong>Catatan:</strong> Susunan batang tembaga/kuningan di dalam lubang sepatu kutub dan sambungan cincin ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konfigurasi *connected* (terhubung antar-kutub) vs *non-connected damper winding* (Sumber: IEEE C50.12-2025; Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Batang bulat/oval tembaga atau paduan tembaga-kuningan yang dimasukkan ke slot sepatu kutub.</li><li>Cincin ujung (*short-circuiting segments*) di sisi depan dan belakang kutub yang dibrazing perak.</li><li>Tipe *non-connected*: cincin hanya menghubungkan batang dalam satu kutub (mudah melepas kutub tunggal).</li><li>Tipe *connected*: cincin tiap kutub disambung dengan pelat fleksibel sehingga lebih efektif meredam komponen sumbu-$q$ ($X_q''$ rendah).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Damper bar, *short-circuiting segment*, *connected vs non-connected damper*, rasio $X_q''/X_d''$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan jarak sudut antar batang peredam (*damper slot pitch*): $\tau_d = \frac{b_p}{n_d}$, dipilih tidak sama persis dengan jarak slot stator untuk menekan torsi riak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sepatu kutub selebar busur $b_p = 600\text{ mm}$ dipasangi $n_d = 8$ batang peredam. Jarak antar batang peredam kira-kira $\tau_d = 600 / 8 = 75\text{ mm}$. Jika jarak slot stator adalah $65\text{ mm}$, rasio $\tau_d / \tau_s = 1{,}15$ (membantu menghindari resonansi riak slot). <strong>Latihan:</strong> Hitung jarak batang peredam jika lebar busur sepatu kutub $720\text{ mm}$ dan dipasang 9 batang.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan komposisi paduan brazing detail mengikuti standar manufaktur.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan analisis reaktansi subtransien pada Subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan jarak batang peredam identik dengan jarak slot stator sehingga memicu dengung magnetik dan getaran frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalen Peredam pada Rotor Silinder (Wedge dan Rotor Body)</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana rotor silinder turbin tanpa batang peredam terpisah tetap meredam arus urutan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan jalur arus eddy pada badan baja tempa dan baji slot rotor silinder saat gangguan tak simetris (Sumber: IEC 60034-3:2020; Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Badan rotor tempa padat bersifat konduktif sehingga otomatis berfungsi sebagai sangkar peredam alami.</li><li>Peningkatan kemampuan $I_2^2 t$ melalui pemasangan baji aluminium/tembaga di bawah *retaining ring* (*end-turn amortisseur*).</li><li>Jalur arus bolak-balik $2f$ yang mengalir aksial di baji lalu melingkar lewat *retaining ring*.</li><li>Risiko percikan mikro dan *pitting* akibat kontak tidak merata antara baji dan dinding slot.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Solid rotor damping, kemampuan $I_2^2 t$, *negative sequence current*, *contact pitting*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasan kemampuan transien beban tak seimbang IEC 60034-3: $\int I_2^2\,dt \le K$, dengan nilai $K$ tipikal sekitar $8$–$30\text{ s}$ (tergantung ukuran generator).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator turbo memiliki batas ketahanan $I_2^2 t = 10\text{ s}$. Jika terjadi gangguan fasa-ke-fasa yang menghasilkan arus urutan negatif $I_2 = 0{,}50\text{ p.u.}$, waktu operasi maksimum yang diizinkan sebelum kerusakan termal rotor adalah $t_{\text{max}} = 10 / (0{,}50)^2 = 40\text{ s}$. <strong>Latihan:</strong> Hitung waktu izin maksimum untuk generator dengan $K = 8\text{ s}$ bila $I_2 = 0{,}80\text{ p.u.}$</p>
  <h4>Batas Cakupan</h4><p>Setelan relai proteksi 46 (*negative sequence*) dibahas di rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis baji rotor Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontak listrik antara baji dan dinding slot setelah perakitan ulang yang dapat menimbulkan titik panas saat $I_2$ mengalir.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Damper terhadap Reaktansi Subtransien ($X_d'', X_q''$)</h3></summary>
  <p><strong>Catatan:</strong> Hubungan geometri dan resistansi batang peredam terhadap besarnya arus hubung singkat awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh desain *damper winding* terhadap nilai $X_d''$ dan arus puncak hubung singkat (Sumber: Kundur, 1994; IEEE Std 115-2019).</p>
  <h4>Poin bahasan</h4><ul><li>Kehadiran batang peredam berimpedansi rendah menurunkan $X_d''$ dan $X_q''$.</li><li>Semakin rendah $X_d''$, semakin tinggi arus hubung singkat subtransien awal ($I'' = E/X_d''$).</li><li>Konsekuensi mekanis: gaya elektromagnetik pada *end-winding* stator sebanding dengan kuadrat arus hubung singkat.</li><li>Kompromi desain antara efisiensi peredaman dan pembatasan arus gangguan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Reaktansi subtransien ($X_d'', X_q''$), arus hubung singkat ($I''$), konstanta waktu $\tau_d''$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus hubung singkat simetris awal (p.u.) dari kondisi tanpa beban: $I'' = \frac{E_0}{X_d''}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Penambahan *damper winding* konduktivitas tinggi menurunkan $X_d''$ generator dari $0{,}25\text{ p.u.}$ menjadi $0{,}20\text{ p.u.}$ Untuk tegangan internal $E_0 = 1{,}0\text{ p.u.}$, arus hubung singkat awal naik dari $4{,}0\text{ p.u.}$ menjadi $5{,}0\text{ p.u.}$, sehingga gaya elektromagnetik ($\propto I^2$) meningkat sebesar $(5/4)^2 = 1{,}5625$ kali (+56,25%). <strong>Latihan:</strong> Hitung kenaikan persentase gaya elektromagnetik puncak jika $X_d''$ turun dari $0{,}22\text{ p.u.}$ ke $0{,}18\text{ p.u.}$</p>
  <h4>Batas Cakupan</h4><p>Perhitungan arus asimetris penuh dibahas pada studi sistem tenaga.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan pengikatan kuat *end-winding* stator pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengubah material batang peredam dari kuningan ke tembaga murni tanpa mengevaluasi kenaikan arus hubung singkat stator.</p>
  </details>
  <details>
  <summary><h3>E. Stres Termal dan Ekspansi Mekanis Batang Peredam</h3></summary>
  <p><strong>Catatan:</strong> Masalah keretakan sambungan *brazing* akibat pemuaian termal tidak seragam pada batang peredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pemuaian aksial batang peredam tembaga relatif terhadap sepatu kutub baja (Sumber: IEEE C50.12-2025).</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan koefisien muai termal antara tembaga ($16{,}5 \times 10^{-6}/\text{K}$) dan baja ($11{,}5 \times 10^{-6}/\text{K}$).</li><li>Efek *thermal cycling* saat start-up asinkron atau beban tak seimbang berulang.</li><li>Kelonggaran lubang sepatu kutub untuk mencegah penguncian batang yang dapat mematahkan cincin ujung.</li><li>Inspeksi visual retak rambut pada titik sambungan *segment* saat *overhaul*.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi termal relatif ($\Delta L_{\text{rel}}$), *thermal cycling*, *brazing crack*.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\Delta L_{\text{rel}} = (\alpha_{\text{Cu}} - \alpha_{\text{Fe}})\,L_b\,\Delta T$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Batang peredam tembaga sepanjang $L_b = 1{,}6\text{ m}$ pada sepatu kutub baja mengalami lonjakan suhu $\Delta T = 90\text{ K}$ saat gangguan transien. Pemuaian relatif terhadap baja adalah $\Delta L_{\text{rel}} = (16{,}5 - 11{,}5) \times 10^{-6} \times 1{,}6 \times 90 = 0{,}72\text{ mm}$. <strong>Latihan:</strong> Hitung pemuaian relatif batang peredam kuningan ($\alpha = 19 \times 10^{-6}/\text{K}$) sepanjang $1{,}2\text{ m}$ untuk $\Delta T = 75\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi perpindahan panas konveksi udara di sekitar sepatu kutub dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan subsistem rotor sebelum masuk ke inti stator pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengunci mati kedua ujung batang peredam ke pelat ujung baja tanpa ruang muai aksial.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Inti Stator Berlaminasi (Laminated Core): Material Baja Silikon dan Pengurangan Rugi Besi</h2></summary>
<p><strong>Catatan:</strong> Karakteristik baja listrik berorientasi butir vs non-orientasi, isolasi antar-laminasi, dan perhitungan rugi histeresis serta arus eddy.</p>
  <details>
  <summary><h3>A. Pemilihan Baja Listrik (Grain-Oriented vs Non-Oriented)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan sifat magnetik lembaran baja silikon untuk segmen inti stator generator besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kelas baja silikon (NGO vs CGO) dan ketebalan laminasi yang optimal bagi efisiensi inti stator (Sumber: Pyrhönen et al., 2014; IEC 60404-8).</p>
  <h4>Poin bahasan</h4><ul><li>Baja *Non-Grain-Oriented* (NGO) untuk stator mesin berputar kecil–menengah karena arah fluks berputar.</li><li>Baja *Grain-Oriented* (GO/CGO) pada segmen inti turbo sangat besar untuk menekan rugi besi di kuk belakang (*back iron*).</li><li>Kandungan silikon tipikal (2,5–3,5%) untuk menaikkan resistivitas listrik dan menekan rugi eddy.</li><li>Ketebalan laminasi standar: $0{,}35\text{ mm}$ atau $0{,}50\text{ mm}$ pada sistem 50/60 Hz.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>NGO, CGO, baja silikon (FeSi), rapat fluks jenuh ($B_{\text{sat}}$), rugi spesifik inti (W/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemisahan total rugi besi (*core loss*): $P_{\text{Fe}} = P_h + P_e = k_h f B_m^n + k_e f^2 B_m^2 t^2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Inti stator bermassa $m_{\text{core}} = 45.000\text{ kg}$ memakai baja silikon dengan rugi spesifik $p_{1,5/50} = 2{,}4\text{ W/kg}$ pada fluks $1{,}5\text{ T}$ dan frekuensi $50\text{ Hz}$. Total rugi besi kira-kira $P_{\text{Fe}} = 45.000 \times 2{,}4 = 108\text{ kW}$. Jika diganti laminasi lebih baik dengan $p_{1,5/50} = 1{,}9\text{ W/kg}$, rugi besi turun menjadi $85{,}5\text{ kW}$ (hemat $22{,}5\text{ kW}$ kontinu). <strong>Latihan:</strong> Hitung total rugi besi inti stator bermassa $32\text{ ton}$ dengan rugi spesifik $2{,}2\text{ W/kg}$.</p>
  <h4>Batas Cakupan</h4><p>Proses metalurgi penggilingan dingin baja di pabrik baja tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar dimensi gigi dan kuk stator pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk inti stator memakai baja karbon biasa yang tidak dilaminasi sehingga rugi arus eddy membakar inti.</p>
  </details>
  <details>
  <summary><h3>B. Rugi Histeresis dan Rugi Arus Eddy (Persamaan Steinmetz)</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme fisika kerugian energi di dalam inti stator yang terekspos medan magnet bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dampak perubahan frekuensi dan ketebalan laminasi terhadap rugi arus eddy dan histeresis (Sumber: Chapman, 2012; Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Rugi histeresis ($P_h$): berbanding lurus dengan frekuensi $f$ dan pangkat Steinmetz $B_m^{1{,}6\text{–}2{,}0}$.</li><li>Rugi arus eddy ($P_e$): berbanding lurus dengan kuadrat ketebalan laminasi $t^2$, $f^2$, dan $B_m^2$.</li><li>Mengapa penurunan ketebalan dari $0{,}50\text{ mm}$ ke $0{,}35\text{ mm}$ memangkas rugi eddy lebih dari separuh.</li><li>Tambahan rugi berlebih (*excess/anomalous loss*) akibat pergerakan dinding domain magnetik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rugi histeresis ($P_h$), rugi eddy ($P_e$), ketebalan laminasi ($t$), eksponen Steinmetz ($n$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio rugi eddy untuk dua ketebalan laminasi $t_1$ dan $t_2$: $\frac{P_{e2}}{P_{e1}} = \left(\frac{t_2}{t_1}\right)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika ketebalan laminasi diturunkan dari $t_1 = 0{,}50\text{ mm}$ menjadi $t_2 = 0{,}35\text{ mm}$ pada material, frekuensi, dan fluks yang sama, maka rasio rugi arus eddy adalah $(0{,}35 / 0{,}50)^2 = 0{,}49$ (turun sebesar $51\%$). <strong>Latihan:</strong> Hitung persentase pengurangan rugi eddy bila ketebalan laminasi diturunkan dari $0{,}65\text{ mm}$ menjadi $0{,}50\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan *minor loop* harmonisa tingkat tinggi disinggung konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa ketebalan lapisan isolasi (*interlaminar coating*) sangat kritis di Subbab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira menurunkan ketebalan laminasi akan ikut menurunkan rugi histeresis secara kuadratik.</p>
  </details>
  <details>
  <summary><h3>C. Lapisan Isolasi Antar-Laminasi (Interlaminar Coating C4/C5/C6)</h3></summary>
  <p><strong>Catatan:</strong> Jenis pelapisan permukaan tipis untuk mengisolasi tiap lembar baja dan mencegah hubung singkat antar-laminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kelas pelapisan isolasi laminasi IEC/ASTM dan pengaruhnya terhadap faktor tumpuk inti (Sumber: IEC 60404-8; Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Lapisan anorganik-organik kelas C5 (*insulating varnish* tahan suhu tinggi dan tahan tekanan tekan tinggi).</li><li>Ketebalan pelapisan sangat tipis ($2$–$5\,\mu\text{m}$ per sisi) agar *stacking factor* ($k_{\text{stack}}$) tetap $\ge 0{,}94$–$0{,}96$.</li><li>Bahaya geram (*burrs*) sisa pemotongan yang menembus isolasi dan menyebabkan *hot-spot* pelelehan inti (*core burning*).</li><li>Pengujian tahanan permukaan Franklin setelah pemotongan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Interlaminar insulation, *stacking factor* ($k_{\text{stack}}$), *burr*, *core burning*, uji Franklin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panjang bersih besi efektif: $L_{\text{Fe}} = k_{\text{stack}} \cdot L_{\text{core}}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Tumpukan inti stator memiliki panjang paket bersih (tanpa saluran ventilasi) $L_{\text{core}} = 3{,}20\text{ m}$ dan faktor tumpuk $k_{\text{stack}} = 0{,}95$. Panjang besi magnetik efektif adalah $L_{\text{Fe}} = 0{,}95 \times 3{,}20 = 3{,}04\text{ m}$. Jika $k_{\text{stack}}$ turun ke $0{,}90$, rapat fluks pada baja naik sekitar $5{,}6\%$. <strong>Latihan:</strong> Hitung panjang besi efektif bila panjang paket total $2{,}80\text{ m}$ dan faktor tumpuk $0{,}94$.</p>
  <h4>Batas Cakupan</h4><p>Rincian proses kimia *curing* cat di pabrik baja tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan uji *EL-CID* pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembersihan *burr* di tepi gigi laminasi sehingga terjadi hubung singkat lokal yang melelehkan inti.</p>
  </details>
  <details>
  <summary><h3>D. Rapat Fluks Desain di Gigi dan Kuk Stator (Back Iron)</h3></summary>
  <p><strong>Catatan:</strong> Penentuan lebar gigi stator dan tinggi kuk belakang agar tidak mengalami saturasi magnetik berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rapat fluks rata-rata pada kuk belakang stator ($B_y$) dan gigi stator ($B_t$) dari fluks per kutub (Sumber: Pyrhönen et al., 2014; Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Rentang rapat fluks desain tipikal: celah udara ($0{,}7$–$0{,}95\text{ T}$), gigi stator ($1{,}6$–$1{,}85\text{ T}$), kuk belakang ($1{,}2$–$1{,}55\text{ T}$).</li><li>Konsekuensi saturasi kuk: kenaikan arus eksitasi nonlinier dan peningkatan rugi besi serta getaran $2f$.</li><li>Kebutuhan tebal kuk lebih besar pada generator 2 kutub dibanding 4/6/8 kutub.</li><li>Perhitungan tinggi kuk efektif ($h_y$) dan lebar minimum gigi ($w_t$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fluks per kutub ($\Phi_p$, Wb), tinggi kuk ($h_y$, m), rapat fluks kuk ($B_y$, T), rapat fluks gigi ($B_t$, T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena fluks per kutub terbagi dua melewati kuk belakang: $B_y = \frac{\Phi_p}{2\,h_y\,L_{\text{Fe}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator memiliki fluks per kutub $\Phi_p = 0{,}60\text{ Wb}$ dan panjang besi efektif $L_{\text{Fe}} = 2{,}5\text{ m}$. Bila tinggi kuk belakang stator adalah $h_y = 0{,}085\text{ m}$ ($85\text{ mm}$), rapat fluks di kuk adalah $B_y = \frac{0{,}60}{2 \times 0{,}085 \times 2{,}5} \approx 1{,}41\text{ T}$ (aman di kisaran desain $1{,}2$–$1{,}55\text{ T}$). <strong>Latihan:</strong> Hitung tinggi kuk minimum $h_y$ agar $B_y \le 1{,}45\text{ T}$ bila $\Phi_p = 0{,}48\text{ Wb}$ dan $L_{\text{Fe}} = 2{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Optimasi FEA nonlinier kurva saturasi lanjutan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menentukan dimensi luar stator yang ditopang rangka pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor pembagi 2 pada rumus rapat fluks kuk stator sehingga ukuran kuk dirancang dua kali lebih tebal atau dua kali terlalu tipis.</p>
  </details>
  <details>
  <summary><h3>E. Efek Frekuensi Tinggi dan Rugi Beban Tambahan (Stray Load Loss)</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan rugi tambahan akibat harmonisa fluks slot, saturasi gigi, dan arus eddy pada konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sumber utama *stray load loss* di inti stator dan cara konstruksi menurunkannya (Sumber: IEC 60034-2-1; Pyrhönen et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Komponen *stray load loss*: rugi permukaan gigi stator, rugi arus eddy di pelat penekan ujung, dan rugi konduktor di slot.</li><li>Pengaruh jarak celah udara ($g$) terhadap pelemahan harmonisa slot.</li><li>Penggunaan baja non-magnetik pada *clamping plate* ujung inti.</li><li>Hubungan *stray load loss* dengan kenaikan suhu lokal gigi saat beban penuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Stray load loss ($P_{LL}$), harmonisa ruang, pelat penekan non-magnetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebagai pendekatan evaluasi efisiensi: total rugi beban = $P_{\text{Cu}} + P_{LL}$, di mana pada generator besar $P_{LL}$ umumnya sekitar $0{,}2$–$0{,}5\%$ daya nominal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator $200\text{ MVA}$ (PF $0{,}85$, $P = 170\text{ MW}$) memiliki *stray load loss* sekitar $0{,}3\%$ dari daya nyata nominal, yaitu $P_{LL} = 0{,}003 \times 200.000 = 600\text{ kW}$. Jika pelat penekan ujung dirancang non-magnetik sehingga menekan $P_{LL}$ sebesar $15\%$, penghematan rugi mencapai $90\text{ kW}$. <strong>Latihan:</strong> Hitung estimasi *stray load loss* pada generator $120\text{ MVA}$ bila porsinya $0{,}25\%$ daya nominal.</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji efisiensi kalorimetrik dibahas di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke desain mekanis penjepitan inti di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai baja karbon biasa sebagai *finger plate* penekan ujung inti pada generator turbo daya besar sehingga terjadi panas berlebih.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Geometri Slot Stator, Penumpukan Inti (Core Stacking), dan Penjepitan Aksial</h2></summary>
<p><strong>Catatan:</strong> Detail mekanis pembuatan inti stator: bentuk slot terbuka, segmen tumpang tindih, batang kunci (*keybar*), penjepitan aksial, dan *stepped end-core*.</p>
  <details>
  <summary><h3>A. Bentuk Slot Stator Terbuka vs Semi-Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Alasan konstruksi slot terbuka (*open slot*) selalu mendominasi generator sinkron tegangan menengah dan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off antara slot terbuka (kemudahan pasang *form-wound bar*) dan faktor Carter celah udara (Sumber: Boldea, 2016; Pyrhönen et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Slot terbuka wajib untuk memasang batang stator pre-insulated (*form-wound Roebel bar*) tanpa merusak isolasi.</li><li>Konsekuensi slot terbuka: celah udara efektif bertambah besar (faktor Carter $k_c > 1$).</li><li>Penggunaan baji magnetik (*magnetic slot wedge*) pada beberapa mesin untuk mengurangi riak fluks tanpa menutup slot.</li><li>Rasio lebar slot terhadap tinggi slot untuk menjaga kekakuan gigi dan ruang isolasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Open slot, *form-wound bar*, faktor Carter ($k_c$), *magnetic slot wedge*, lebar slot ($b_s$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan faktor Carter sederhana: $k_c \approx \frac{\tau_s}{\tau_s - \gamma\,g}$, dengan $\gamma = \frac{(b_s/g)^2}{5 + b_s/g}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator memiliki *slot pitch* $\tau_s = 60\text{ mm}$, lebar slot terbuka $b_s = 25\text{ mm}$, dan celah udara fisik $g = 25\text{ mm}$ ($b_s/g = 1{,}0$). Maka $\gamma = \frac{1^2}{5 + 1} = 0{,}167$, dan $k_c \approx \frac{60}{60 - 0{,}167 \times 25} = \frac{60}{55{,}83} = 1{,}075$. <strong>Latihan:</strong> Hitung faktor Carter jika $\tau_s = 50\text{ mm}$, $b_s = 20\text{ mm}$, dan $g = 10\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis riak harmonisa *slot-opening* mendalam dibahas pada teori mesin lanjut.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan konstruksi batang stator pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih slot terlalu lebar pada celah udara sempit tanpa mengecek lonjakan faktor Carter dan pemanasan permukaan kutub rotor.</p>
  </details>
  <details>
  <summary><h3>B. Penumpukan Segmen Laminasi (Core Stacking) dan Overlapping</h3></summary>
  <p><strong>Catatan:</strong> Metode penyusunan segmen baja berbentuk busur (*segmental punching*) untuk stator berdiameter besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pola sambungan *half-lap* / tumpang tindih segmen dan penentuan jumlah segmen per lingkaran (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Stator besar tidak dicetak satu lingkaran utuh melainkan dari segmen busur (mis. 6, 9, 12, atau 18 segmen/lapis).</li><li>Pola susun tumpang tindih (*staggered overlap*) agar garis celah antar-segmen tidak segaris secara aksial.</li><li>Jumlah segmen per lapis harus cocok dengan pembagian jumlah slot stator agar sambungan berada di tengah gigi atau dasar kuk.</li><li>Penggunaan mandrel pemandu slot selama proses penumpukan untuk kelurusan lubang slot.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Segmental lamination, *staggered overlap*, *butt joint*, kelurusan slot (*slot alignment*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah slot per segmen: $q_{\text{seg}} = Q_s / N_{\text{seg}}$ (harus bilangan bulat).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Stator generator memiliki $Q_s = 72$ slot dan dirancang memakai $N_{\text{seg}} = 12$ segmen laminasi per lapisan. Setiap segmen memuat tepat $72 / 12 = 6$ slot dengan sudut busur $360^\circ / 12 = 30^\circ$. <strong>Latihan:</strong> Tentukan pilihan jumlah segmen yang menghasilkan bilangan bulat untuk stator dengan $Q_s = 54$ slot dan sudut tiap segmennya.</p>
  <h4>Batas Cakupan</h4><p>Desain cetakan (*punching die*) baja di bengkel tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menentukan titik penempatan *keybar* pada Subbab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan celah *butt joint* dua lapis berturut-turut di sudut yang sama sehingga menurunkan kekakuan cincin dan menambah arus eksitasi.</p>
  </details>
  <details>
  <summary><h3>C. Batang Kunci Inti (Keybars / Building Bars) dan Dovetail Stator</h3></summary>
  <p><strong>Catatan:</strong> Struktur penghubung mekanis antara laminasi inti stator dan rangka luar (*stator frame*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran *keybar* dalam menyalurkan torsi reaksi nominal dan hubung singkat ke rangka (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Profil *dovetail keybar* yang mengunci alur pada punggung luar tiap segmen laminasi.</li><li>Penyaluran torsi reaksi nominal dan torsi puncak hubung singkat (bisa 5–10× torsi nominal).</li><li>Pemasangan *keybar* dengan *spring mount* (pegas daun) pada generator 2 kutub besar untuk mengisolasi getaran magnetik $2f$ ($100/120\text{ Hz}$) dari pondasi.</li><li>Jumlah *keybar* biasanya kelipatan jumlah segmen laminasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keybar, *dovetail*, *spring bar / resilient mount*, torsi reaksi hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya tangensial rata-rata pada ringkaran *keybar* (radius $R_k$) akibat torsi puncak $T_{\text{sc}}$: $F_t = \frac{T_{\text{sc}}}{R_k}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator 2 kutub memiliki torsi nominal $T_n = 300\text{ kN}\cdot\text{m}$ dan torsi hubung singkat puncak $T_{\text{sc}} = 6 \times 300 = 1.800\text{ kN}\cdot\text{m}$. Jika inti stator ditumpu pada radius *keybar* $R_k = 1{,}25\text{ m}$, total gaya tangensial pada *keybar* adalah $F_t = 1.800 / 1{,}25 = 1.440\text{ kN}$. Dengan $18$ *keybar*, beban rata-rata per *keybar* adalah $80\text{ kN}$. <strong>Latihan:</strong> Hitung beban tangensial per *keybar* jika $T_{\text{sc}} = 1.200\text{ kN}\cdot\text{m}$, $R_k = 1{,}0\text{ m}$, dan terdapat $12$ *keybar*.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dinamika rangka lengkap disinggung di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mencegah resonansi rangka stator pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan torsi hubung singkat saat mendesain jumlah dan pengelasan *keybar* ke *stator frame*.</p>
  </details>
  <details>
  <summary><h3>D. Tekanan Penjepitan Aksial Inti (Core Clamping & Finger Plates)</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme pengencangan tumpukan laminasi agar tidak bergetar (*laminations flutter*) selama masa operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sistem *through-bolts*, *clamping plates*, dan *finger plates* untuk menjaga kekencangan inti (Sumber: Klempner & Kerszenbaum, 2017; IEEE C50.13-2014).</p>
  <h4>Poin bahasan</h4><ul><li>Target tekanan penjepitan aksial inti tipikal: $1{,}0$–$2{,}0\text{ MPa}$ merata di seluruh permukaan gigi dan kuk.</li><li>Peran *finger plates* (pelat jari non-magnetik) untuk menyalurkan gaya tekan hingga ke ujung gigi stator.</li><li>Konstruksi *through-bolts* yang terisolasi dari inti agar tidak membentuk loop arus hubung singkat.</li><li>Risiko inti kendor (*loose core*): getaran ujung gigi, pengikisan isolasi laminasi, dan *iron dusting*.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Core clamping, *finger plate*, *through-bolt*, *iron dusting*, tekanan tekan aksial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total gaya jepit aksial yang dibutuhkan: $F_{\text{clamp}} = p_{\text{clamp}} \cdot A_{\text{core}}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika luas penampang permukaan inti stator (kuk + gigi) adalah $A_{\text{core}} = 1{,}4\text{ m}^2$ dan tekanan penjepitan desain adalah $p_{\text{clamp}} = 1{,}5\text{ MPa}$, maka gaya jepit aksial total yang harus diberikan oleh *through-bolts* adalah $F_{\text{clamp}} = 1{,}5 \times 10^6 \times 1{,}4 = 2{,}1\text{ MN}$. <strong>Latihan:</strong> Hitung gaya jepit total jika luas inti $1{,}8\text{ m}^2$ dan tekanan desain $1{,}2\text{ MPa}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik penarikan baut hidrolik mengikuti prosedur spesifik pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjamin hasil uji ketat inti (*knife test*) pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengisolasi *through-bolt* di kedua ujung sehingga terbentuk loop arus tertutup yang membakar baut dan inti.</p>
  </details>
  <details>
  <summary><h3>E. Stepped End-Core dan Pengurangan Rugi Fluks Aksial Ujung</h3></summary>
  <p><strong>Catatan:</strong> Pemotongan bertingkat ujung inti stator untuk menjauhkan baja laminasi dari fluks bocor ujung kumparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan geometri *stepped core* dan *tooth slotting* sebagai mitigasi panas ujung gigi stator (Sumber: Klempner & Kerszenbaum, 2017; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Ujung terluar tumpukan laminasi dipotong mundur secara bertingkat membentuk tangga (*conical/stepped profile*).</li><li>Membelah gigi terluar menjadi dua bagian (*tooth split/slot*) untuk memperkecil lintasan arus eddy.</li><li>Menurunkan kepadatan fluks aksial masuk tegak lurus ke laminasi ujung.</li><li>Melengkapi peran pelat perisai fluks tembaga (*copper flux shield*) yang dibahas pada Bab 4.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Stepped end-core, *tooth slotting*, *fringing flux*, *eddy current path*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengurangan lebar gigi akibat dibelah dua ($w' = w/2$) menekan rugi arus eddy permukaan kira-kira dengan faktor $(1/2)^2 = 1/4$ (turun 75%).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Rugi arus eddy awal pada ujung gigi selebar $w = 30\text{ mm}$ adalah $P_e = 1{,}6\text{ kW}$. Jika gigi ujung tersebut diberi belahan tengah sehingga lebar efektif tiap belahan menjadi $15\text{ mm}$, rugi arus eddynya turun menjadi sekitar $1{,}6 \times (15/30)^2 = 0{,}4\text{ kW}$. <strong>Latihan:</strong> Hitung faktor penurunan rugi eddy jika lebar gigi ujung dibagi menjadi 3 bagian sama besar.</p>
  <h4>Batas Cakupan</h4><p>Pendinginan ujung inti stator dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Saling melengkapi dengan desain *retaining ring* Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemotongan bertingkat pada ujung inti unit besar sehingga batas operasi daya reaktif *leading* menjadi sangat sempit.</p>
  </details>
  <details>
  <summary><h3>F. Saluran Ventilasi Radial (Radial Ducts — Aspek Struktur Mekanis)</h3></summary>
  <p><strong>Catatan:</strong> Keberadaan pengganjal baja (*I-beam spacers*) yang memisahkan paket-paket laminasi dan pengaruhnya pada panjang aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang bruto inti stator dari jumlah paket laminasi dan spasi *duct* mekanis (Sumber: Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan inti menjadi paket-paket tipis (umumnya 40–60 mm) dengan pengganjal (*spacer fingers*).</li><li>Pengaruh lebar total celah *duct* terhadap panjang bruto stator ($L_{\text{gross}}$) vs panjang efektif besi ($L_{\text{Fe}}$).</li><li>Tanggung jawab mekanis *spacer*: menyalurkan tekanan penjepitan aksial penuh tanpa bengkok.</li><li>Keterbatasan: tidak boleh memicu getaran akustik pada ujung gigi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ventilation duct spacer, panjang bruto ($L_{\text{gross}}$), panjang besi bersih ($L_{\text{net}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$L_{\text{gross}} = N_p\,l_p + (N_p - 1)\,w_d$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah inti stator terdiri atas $N_p = 30$ paket laminasi masing-masing setebal $l_p = 50\text{ mm}$, dipisahkan oleh $29$ celah spasi masing-masing selebar $w_d = 10\text{ mm}$. Panjang bruto inti adalah $L_{\text{gross}} = (30 \times 50) + (29 \times 10) = 1.790\text{ mm} = 1{,}79\text{ m}$ (sementara panjang besi bersihnya $1.500 \times k_{\text{stack}}$). <strong>Latihan:</strong> Hitung panjang bruto inti bila terdapat $40$ paket setebal $45\text{ mm}$ dengan celah spasi $8\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Dinamika fluida, laju aliran udara/hidrogen, dan analisis termal saluran ventilasi TIDAK dibahas di buku ini (dibahas tuntas di Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menutup konstruksi inti stator sebelum masuk ke teori belitan 3 fasa Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang besi efektif $L_{\text{Fe}}$ memakai $L_{\text{gross}}$ tanpa mengurangkan lebar total spasi *duct*.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Teori Belitan Stator 3 Fasa: Pitch, Distribusi, dan Faktor Belitan</h2></summary>
<p><strong>Catatan:</strong> Perancangan skema belitan stator tiga fasa: jumlah slot per kutub per fasa, *short-pitching*, faktor distribusi, faktor belitan, dan peredaman harmonisa.</p>
  <details>
  <summary><h3>A. Jumlah Slot per Kutub per Fasa ($q$) dan Belitan Integer vs Fractional</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan alur stator ke tiga fasa yang simetris 120° listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter dasar belitan stator tiga fasa ($q$, $\alpha$, $\tau_s$) dari jumlah slot $Q_s$ dan kutub $p$ (Sumber: Pyrhönen et al., 2014; Chapman, 2012).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi $q = \frac{Q_s}{3\,p}$ (umumnya $q = 2$–$5$ pada rotor silinder dan bisa pecahan pada hidro).</li><li>Sudut listrik antar-slot berdekatan: $\alpha = \frac{180^\circ}{3q} = \frac{180^\circ \cdot p}{Q_s}$.</li><li>Belitan *integral-slot* (simetris penuh) vs *fractional-slot* (efektif menekan harmonisa gigi dan mempermudah standarisasi stator).</li><li>Syarat simetri belitan tiga fasa agar tegangan ketiga fasa seimbang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Slot per kutub per fasa ($q$), sudut slot listrik ($\alpha$, derajat listrik), *integral-slot*, *fractional-slot*.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$q = \frac{Q_s}{m\,p} \; (m=3), \qquad \alpha = \frac{180^\circ\,p}{Q_s}$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator 4 kutub ($p = 4$) tiga fasa memiliki stator dengan $Q_s = 48$ slot. Jumlah slot per kutub per fasa adalah $q = \frac{48}{3 \times 4} = 4$ (belitan *integral-slot*), dan sudut listrik antar slot adalah $\alpha = \frac{180^\circ \times 4}{48} = 15^\circ$ listrik. <strong>Latihan:</strong> Hitung $q$ dan $\alpha$ untuk generator 6 kutub dengan $Q_s = 72$ slot.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan aturan bintang slot lanjutan untuk *fractional-slot* ganda hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung perhitungan faktor distribusi di Subbab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Memilih jumlah slot stator yang tidak habis dibagi 3 untuk generator tiga fasa simetris.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Distribusi ($k_d$) untuk Harmonisa Fundamental dan Ke-$n$</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh penyebaran kumparan satu fasa ke dalam $q$ slot berurutan terhadap magnitudo GGL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor distribusi $k_{dn}$ untuk harmonisa ke-1, ke-3, ke-5, dan ke-7 (Sumber: Fitzgerald et al., 2014; Pyrhönen et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa belitan terdistribusi lebih unggul dari belitan terpusat (*concentrated*): mengurangi harmonisa dan meratakan panas di keliling stator.</li><li>Rumus faktor distribusi untuk fundamental ($n = 1$) dan harmonisa ke-$n$.</li><li>Nilai tipikal $k_{d1}$ berada di kisaran $0{,}955$–$0{,}966$.</li><li>Dampak signifikan faktor distribusi dalam menekan harmonisa ruang orde tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor distribusi ($k_{dn}$), orde harmonisa ($n$), jumlah slot per kutub per fasa ($q$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$k_{dn} = \frac{\sin\left(n\,q\,\alpha/2\right)}{q\,\sin\left(n\,\alpha/2\right)}$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk belitan dengan $q = 4$ dan $\alpha = 15^\circ$ listrik ($q\alpha/2 = 30^\circ$, $\alpha/2 = 7{,}5^\circ$), faktor distribusi fundamental adalah $k_{d1} = \frac{\sin 30^\circ}{4\,\sin 7{,}5^\circ} = \frac{0{,}500}{4 \times 0{,}1305} \approx 0{,}9577$. Untuk harmonisa ke-5 ($n=5$), $k_{d5} = \frac{\sin 150^\circ}{4\,\sin 37{,}5^\circ} = \frac{0{,}500}{4 \times 0{,}6088} \approx 0{,}2053$. <strong>Latihan:</strong> Hitung $k_{d1}$ untuk generator dengan $q = 3$ dan $\alpha = 20^\circ$ listrik.</p>
  <h4>Batas Cakupan</h4><p>Analisis deret Fourier MMF stator lengkap hanya pada level aplikasi.</p>
  <h4>Keterkaitan</h4><p>Digabung dengan faktor langkah (*pitch factor*) pada Subbab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut mekanis slot sebagai pengganti sudut listrik $\alpha$ pada mesin dengan $p > 2$.</p>
  </details>
  <details>
  <summary><h3>C. Belitan Langkah Pendek (Short-Pitch / Fractional-Pitch) dan Faktor $k_p$</h3></summary>
  <p><strong>Catatan:</strong> Pemendekan rentang kumparan dari 180° listrik untuk mengeliminasi atau menekan harmonisa ke-5 dan ke-7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor langkah $k_{pn}$ dan menentukan *coil pitch* optimum (Sumber: Chapman, 2012; Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi *coil span* ($y$) vs *pole pitch* ($\tau_p = Q_s/p$) dan sudut *chording* ($\beta = 180^\circ - y_{\text{elec}}$).</li><li>Keuntungan *short-pitch*: menurunkan harmonisa ke-5 ($5/6$ *pitch* menekan ~96% ke-5/ke-7) dan menghemat panjang tembaga *end-winding*.</li><li>Menghilangkan harmonisa ke-5 tepat pada *coil pitch* $4/5 = 80\%$ ($\beta = 36^\circ$ listrik).</li><li>Batas praktis: *pitch* umumnya dipilih di rentang $0{,}80$–$0{,}86$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor langkah ($k_{pn}$), sudut *chording* ($\beta$), *coil span* ($y$), *short-pitch*.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$k_{pn} = \cos\left(\frac{n\,\beta}{2}\right)$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator 4 kutub $Q_s = 48$ slot memiliki *pole pitch* $48/4 = 12$ slot ($180^\circ$). Jika digunakan *coil span* $y = 10$ slot ($5/6$ *pitch*), maka sudut *chording* $\beta = 2 \times 15^\circ = 30^\circ$ listrik. Faktor langkah fundamental $k_{p1} = \cos(15^\circ) = 0{,}9659$, sedangkan untuk harmonisa ke-5 adalah $k_{p5} = \cos(75^\circ) = 0{,}2588$, dan ke-7 adalah $k_{p7} = \cos(105^\circ) = -0{,}2588$. <strong>Latihan:</strong> Hitung $k_{p1}$ dan $k_{p5}$ untuk *coil pitch* $y = 4/5$ ($\beta = 36^\circ$ listrik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas harmonisa akibat *inverter/converter*.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan faktor belitan total pada Subbab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai belitan langkah penuh (*full-pitch*) pada generator besar sehingga biaya tembaga ujung meningkat dan harmonisa tegangan lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Belitan Total ($k_w$) dan Persamaan GGL Induksi Tiga Fasa</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi $k_w = k_d \cdot k_p$ untuk menghitung tegangan fasa RMS generator sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung GGL induksi RMS per fasa dan menentukan jumlah lilitan seri per fasa $N_{ph}$ (Sumber: Fitzgerald et al., 2014; IEC 60034-1:2022).</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan fundamental GGL induksi sinusoidal per fasa: $E_{ph} = 4{,}44\,f\,N_{ph}\,\Phi_p\,k_{w1}$.</li><li>Menentukan hubungan $N_{ph}$ dengan jumlah batang per slot dan jalur paralel ($a$).</li><li>Perbandingan koneksi bintang (Y) vs delta ($\Delta$): generator besar hampir selalu terhubung bintang (Y) agar titik netral dapat dibumikan.</li><li>Alasan menyingkirkan harmonisa ke-3 melalui koneksi bintang tanpa netral beban (saling meniadakan antar fasa).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor belitan ($k_{w1} = k_{d1} k_{p1}$), GGL fasa ($E_{ph}$, V), jumlah lilitan seri per fasa ($N_{ph}$), fluks kutub ($\Phi_p$, Wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$E_{ph} = 4{,}44\,f\,N_{ph}\,\Phi_p\,k_{w1}, \qquad V_{LL} = \sqrt{3}\,E_{ph} \; (\text{untuk Y})$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator 50 Hz terhubung Y memiliki $N_{ph} = 110$ lilitan seri per fasa, fluks per kutub $\Phi_p = 0{,}35\text{ Wb}$, dan faktor belitan $k_{w1} = 0{,}925$. GGL per fasa adalah $E_{ph} = 4{,}44 \times 50 \times 110 \times 0{,}35 \times 0{,}925 = 7.906{,}0\text{ V}$, sehingga tegangan *line-to-line* $V_{LL} = \sqrt{3} \times 7.906{,}0 \approx 13{,}69\text{ kV}$. <strong>Latihan:</strong> Hitung $V_{LL}$ (koneksi Y) generator 50 Hz dengan $N_{ph} = 96$, $\Phi_p = 0{,}32\text{ Wb}$, dan $k_{w1} = 0{,}920$.</p>
  <h4>Batas Cakupan</h4><p>Pembumian netral generator dibahas pada rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4><p>Menentukan tegangan desain isolasi stator pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan $E_{ph}$ dengan $\sqrt{3}$ saat membandingkan dengan tegangan *line-to-line* generator koneksi bintang.</p>
  </details>
  <details>
  <summary><h3>E. Rangkaian Paralel (Parallel Paths, $a$) dan Belitan Ganda Lapis</h3></summary>
  <p><strong>Catatan:</strong> Penerapan belitan *double-layer* dengan beberapa jalur paralel per fasa untuk menyesuaikan arus dan tegangan stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kombinasi jumlah jalur paralel $a$ dan *turn per coil* pada stator daya besar (Sumber: Boldea, 2016; Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Belitan dua lapis (*double-layer*): setiap slot berisi satu sisi atas (*top bar*) dan satu sisi bawah (*bottom bar*).</li><li>Manfaat jalur paralel ($a = 2, 3, 4, \dots$): menurunkan ukuran penampang tiap batang sehingga mudah dibentuk.</li><li>Syarat simetri: jumlah pasangan kutub atau grup fasa harus habis dibagi $a$.</li><li>Penghindaran arus sirkulasi antar-jalur paralel akibat ketidakseimbangan celah udara.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Double-layer winding, jalur paralel ($a$), arus per batang ($I_{\text{bar}} = I_L / a$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$I_{\text{bar}} = \frac{I_L}{a}, \qquad N_{ph} = \frac{Q_s \cdot z_s}{6\,a} \; (z_s = \text{konduktor/slot})$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator tiga fasa memiliki arus fasa stator $I_L = 6.000\text{ A}$ yang dibagi ke dalam $a = 2$ jalur paralel per fasa. Setiap batang stator hanya mengalirkan arus $I_{\text{bar}} = 6.000 / 2 = 3.000\text{ A}$. Jika tiap slot memuat $z_s = 2$ konduktor (single-turn double-layer bar) dan $Q_s = 48$ slot, maka $N_{ph} = (48 \times 2)/(6 \times 2) = 8$ lilitan seri/fasa. <strong>Latihan:</strong> Hitung arus per batang dan $N_{ph}$ bila $I_L = 4.800\text{ A}$, $a = 3$, $Q_s = 72$, dan $z_s = 2$.</p>
  <h4>Batas Cakupan</h4><p>Proteksi arus sirkulasi belitan fasa terpisah (*split-phase differential*) dibahas di rumpun proteksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bentuk fisik batang Roebel pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $a$ yang tidak membagi simetris kutub magnet sehingga muncul arus sirkulasi internal bahkan saat tanpa beban.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Konstruksi Batang Stator (Stator Bars), Transposisi Roebel, dan Hubungan End-Winding</h2></summary>
<p><strong>Catatan:</strong> Fabrikasi konduktor stator bertegangan tinggi: pembagian untai (*strands*), transposisi Roebel, penyangga *end-winding*, dan sambungan ujung.</p>
  <details>
  <summary><h3>A. Konduktor Beruntai (Sub-Conductors / Strands) dan Efek Kulit</h3></summary>
  <p><strong>Catatan:</strong> Alasan batang stator berarus besar tidak dibuat dari satu balok tembaga pejal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kedalaman kulit (*skin depth*) pada tembaga 50/60 Hz dan kebutuhan subdivisi untai (Sumber: Pyrhönen et al., 2014; Stone et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Fenomena *skin effect* dan *proximity effect* akibat fluks bocor melintang di dalam slot.</li><li>Tebal untai tembaga standar umumnya hanya $1{,}5$–$3{,}0\text{ mm}$ yang diisolasi tipis antar-untai (email/Nomex/glass).</li><li>Peningkatan rasio resistansi AC terhadap DC ($K_R = R_{ac}/R_{dc}$) jika konduktor terlalu tinggi.</li><li>Posisi terpanas akibat fluks bocor berada pada batang atas (*top bar*) di dekat mulut slot.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sub-conductor / *strand*, *skin depth* ($\delta$), efek proksimitas, rasio $K_R = R_{ac}/R_{dc}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedalaman kulit pada tembaga: $\delta = \sqrt{\frac{2\,\rho}{\omega\,\mu_0}}$. Pada suhu operasi $75^\circ\text{C}$ ($\rho \approx 2{,}1 \times 10^{-8}\,\Omega\cdot\text{m}$) dan $50\text{ Hz}$, $\delta \approx 10{,}3\text{ mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada frekuensi $50\text{ Hz}$ dan resistivitas tembaga $\rho = 2{,}1 \times 10^{-8}\,\Omega\cdot\text{m}$, kedalaman kulit $\delta = \sqrt{\frac{2 \times 2{,}1 \times 10^{-8}}{2\pi(50)(4\pi \times 10^{-7})}} \approx 10{,}3\text{ mm}$. Dengan memecah batang menjadi untai setebal $2{,}0\text{ mm}$ (sekitar $0{,}19\,\delta$), rugi arus eddy internal turun drastis. <strong>Latihan:</strong> Hitung kedalaman kulit tembaga pada frekuensi $60\text{ Hz}$ dengan $\rho = 2{,}1 \times 10^{-8}\,\Omega\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail perpindahan panas antar-untai dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kebutuhan transposisi Roebel pada Subbab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai batang tembaga tunggal setinggi 50 mm tanpa pembagian untai sehingga arus hanya menumpuk di sisi atas dan membakar isolasi.</p>
  </details>
  <details>
  <summary><h3>B. Transposisi Roebel 360° dan 540°</h3></summary>
  <p><strong>Catatan:</strong> Teknik penukaran posisi radial untai konduktor sepanjang inti slot untuk menyamakan GGL induksi antar-untai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan transposisi Roebel 360° dan 540° serta fungsinya menekan arus sirkulasi (Sumber: Klempner & Kerszenbaum, 2017; Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Transposisi Roebel $360^\circ$: setiap untai menempati seluruh posisi radial dari atas ke bawah slot tepat satu kali sepanjang inti aktif (meniadakan arus sirkulasi fluks slot).</li><li>Transposisi Roebel $540^\circ$ (digunakan pada generator turbo sangat panjang): ikut mengompensasi fluks bocor ujung (*end-winding leakage flux*).</li><li>Isolasi pemisah antar-dua kolom untai (*stack separator*) agar tidak terjadi hubung singkat internal.</li><li>Toleransi presisi penekukan agar *strand-to-strand short* dapat dicegah selama pengepresan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Transposisi Roebel, sudut transposisi ($360^\circ$, $540^\circ$), *stack separator*, *circulating current*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah langkah transposisi total untuk *full transposition* $360^\circ$ sebanding dengan jumlah untai genap $N_{\text{strand}}$ dalam dua kolom paralel; panjang satu *step* $l_{\text{step}} = L_{\text{core}} / N_{\text{strand}}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah batang Roebel dalam inti stator sepanjang $L_{\text{core}} = 3{,}6\text{ m}$ menggunakan $N_{\text{strand}} = 24$ untai dan transposisi $360^\circ$. Panjang satu langkah penukaran posisi adalah $l_{\text{step}} = 3.600 / 24 = 150\text{ mm}$. <strong>Latihan:</strong> Hitung panjang satu langkah transposisi untuk inti sepanjang $4{,}2\text{ m}$ dengan $28$ untai (transposisi $360^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Mesin penekuk Roebel otomatis di pabrik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode pengikatan mekanis *end-winding* di Subbab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan transposisi tidak penuh pada generator panjang sehingga arus sirkulasi memicu panas lokal di salah satu ujung batang.</p>
  </details>
  <details>
  <summary><h3>C. Penyangga End-Winding Stator dan Gaya Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Sistem penopang keranjang ujung belitan stator (*bracing/lashing*) terhadap gaya elektromagnetik besar saat gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip penahan *end-winding* terhadap gaya Lorentz radial dan tangensial saat hubung singkat terminal (Sumber: Klempner & Kerszenbaum, 2017; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Gaya elektromagnetik antar-batang ujung sebanding dengan kuadrat arus puncak hubung singkat ($F \propto I_{\text{peak}}^2$).</li><li>Komponen penopang: cincin penopang fiberglass (*support rings*), *surge rings*, *conformable resin felt*, dan tali pengikat (*glass-cord lashing*).</li><li>Kebutuhan menghindari frekuensi resonansi alami keranjang *end-winding* di sekitar $2f$ ($100/120\text{ Hz}$).</li><li>Bahaya keausan gesek (*abrasion*) dan retak lelah isolasi bila *end-winding* kendor (*end-winding looseness*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>End-winding bracing, *surge ring*, *lashing*, gaya Lorentz ($F \propto I^2$), uji *bump test*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan gaya Lorentz saat hubung singkat terhadap kondisi beban nominal: $\frac{F_{\text{sc}}}{F_n} = \left(\frac{I_{\text{peak,sc}}}{I_n}\right)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika arus puncak asimetris hubung singkat mencapai $8\times$ arus nominal ($I_{\text{peak,sc}} / I_n = 8$), maka gaya elektromagnetik pada *end-winding* melonjak menjadi $8^2 = 64\times$ gaya beban nominal. <strong>Latihan:</strong> Hitung rasio gaya hubung singkat terhadap gaya nominal jika rasio arus puncak gangguan adalah $10\times$.</p>
  <h4>Batas Cakupan</h4><p>Uji *modal/bump test* lanjutan dirangkum pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan besarnya $X_d''$ pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengikat *end-winding* hanya dengan tali pengikat tipis tanpa *support ring* kaku sehingga keranjang melesat rusak saat hubung singkat luar.</p>
  </details>
  <details>
  <summary><h3>D. Baji Slot Stator (Stator Slot Wedges) dan Ripple Spring</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme penguncian batang di dalam slot stator untuk mencegah getaran magnetik $2f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi *ripple spring* dan baji slot dalam menjaga kerapatan batang terhadap dinding slot (Sumber: Stone et al., 2014; IEC 60034-27-2:2023).</p>
  <h4>Poin bahasan</h4><ul><li>Gaya tarik magnetik pulsasi $2f$ mendorong batang stator bergetar menghantam dinding slot (*slot vibration*).</li><li>Penggunaan baji laminasi kaca-epoksi (atau *magnetic wedge* opsional) untuk menahan batang.</li><li>Pemasangan *ripple spring* (pegas gelombang non-konduktif atau semikonduktif) di bawah baji agar tekanan tetap terjaga walau isolasi menyusut seiring umur.</li><li>Deteksi *loose wedge* dengan uji ketuk (*wedge tightness test / tap test*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ripple spring, *slot wedge*, *wedge tightness*, gaya pulsasi $2f$, *side packing*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi gaya magnetik utama pada batang di dalam slot: $f_m = 2\,f_s$ ($100\text{ Hz}$ untuk sistem 50 Hz; $120\text{ Hz}$ untuk 60 Hz).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada stator 50 Hz, batang di dalam slot mengalami gaya radial berdenyut pada $f_m = 100\text{ Hz}$. Selama $1$ tahun operasi kontinu ($3{,}15 \times 10^7\text{ s}$), batang mengalami $3{,}15 \times 10^9$ siklus beban (lebih dari 3 miliar siklus getar). <strong>Latihan:</strong> Hitung jumlah siklus gaya magnetik $2f$ selama $1$ tahun operasi pada sistem 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Ambang evaluasi getaran *wedge* mengikuti pedoman OEM.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyebab mekanis utama kerusakan lapisan semikonduktif yang dibahas pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan baji kendor beroperasi bertahun-tahun hingga mengikis habis lapisan anti-korona slot.</p>
  </details>
  <details>
  <summary><h3>E. Sambungan Ujung Batang (Series Connections), Phase Rings, dan Terminal Bus</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi *brazing* antar-batang atas dan bawah, *connection rings* (bus ring), serta bushing terminal utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penyambungan *series loop*, *parallel group ring*, dan bushing tegangan tinggi generator (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Sambungan *clip/braze* di ujung dua batang (*knuckle/series connection*) menggunakan perak *brazing* dan ditutup *insulating cap/box*.</li><li>*Circuit rings* (cincin fasa dan netral) di bagian belakang stator untuk mengumpulkan jalur paralel.</li><li>Bushing terminal stator (*high-voltage stand-off bushings*) yang tahan arus ribuan ampere dan tegangan nominal.</li><li>Isolasi jarak udara dan jarak rambat (*clearance & creepage*) antar *phase ring* berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Series connection, *phase ring*, *brazing clip*, *insulating box*, *main terminal bushing*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapat arus pada cincin fasa dan bushing utama umumnya dirancang konservatif ($J \approx 1{,}5$–$3{,}0\text{ A/mm}^2$ untuk konduktor bus tanpa pendingin cair langsung).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Cincin fasa generator mengalirkan arus nominal $I = 4.500\text{ A}$ dengan rapat arus desain $J = 2{,}5\text{ A/mm}^2$. Luas penampang tembaga minimum cincin fasa adalah $A = 4.500 / 2{,}5 = 1.800\text{ mm}^2$. <strong>Latihan:</strong> Hitung luas penampang minimum *bus ring* bila $I = 3.200\text{ A}$ dan $J = 2{,}0\text{ A/mm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Saluran *isolated phase bus duct* (IPB) di luar generator tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan belitan stator ke luar rangka pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuat sambungan *braze* tanpa verifikasi kerapatan penuh sehingga menimbulkan titik panas lokal pada arus penuh.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Sistem Isolasi Belitan Stator Tegangan Tinggi, Perlindungan Korona, dan Peluruhan Dielektrik</h2></summary>
<p><strong>Catatan:</strong> Struktur isolasi modern berbasis mika-epoksi (*groundwall*), metode impregnasi VPI vs *Resin-Rich*, lapisan semikonduktif anti-korona, dan mekanisme penuaan.</p>
  <details>
  <summary><h3>A. Arsitektur Isolasi Groundwall Berbasis Mika-Epoksi</h3></summary>
  <p><strong>Catatan:</strong> Komposisi pita mika dan resin termoset yang menahan tegangan nominal 6,6 kV hingga 27 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketebalan nominal isolasi *groundwall* berdasarkan tegangan fasa-ke-tanah dan kekuatan dielektrik desain (Sumber: Stone et al., 2014; IEC 60034-18-32:2022).</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa mika (*muscovite/phlogopite*) dipilih: ketahanan luar biasa terhadap peluahan sebagian (*partial discharge / PD*) dan suhu tinggi.</li><li>Peran *backing material* (kertas kaca/film polyester) dan resin epoksi/poliester.</li><li>Tegangan listrik desain kerja tipikal di dalam *groundwall*: sekitar $2{,}5$–$3{,}5\text{ kV/mm}$ (rms) untuk umur $\ge 25$–$30$ tahun.</li><li>Pentingnya meniadakan rongga udara (*void-free*) karena udara mudah tembus pada medan listrik tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Groundwall insulation, pita mika, medan listrik desain ($E_d$, kV/mm), *void*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan ketebalan isolasi *groundwall* satu sisi: $t_{\text{gw}} = \frac{V_{LL}/\sqrt{3}}{E_d}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator tegangan nominal $V_{LL} = 13{,}8\text{ kV}$ memiliki tegangan fasa-ke-tanah $V_{ph} = 13{,}8 / \sqrt{3} = 7{,}97\text{ kV}$. Dengan medan listrik kerja desain $E_d = 2{,}8\text{ kV/mm}$, ketebalan minimum isolasi *groundwall* per sisi adalah $t_{\text{gw}} = 7{,}97 / 2{,}8 \approx 2{,}85\text{ mm}$ (umumnya dibulatkan $3{,}0$–$3{,}2\text{ mm}$ termasuk margin mekanis). <strong>Latihan:</strong> Hitung perkiraan ketebalan *groundwall* untuk generator $18\text{ kV}$ dengan $E_d = 3{,}0\text{ kV/mm}$.</p>
  <h4>Batas Cakupan</h4><p>Kimia polimer sintesis resin epoksi dibahas di Bidang 07 Kimia.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat pemilihan metode impregnasi pada Subbab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Merancang ketebalan isolasi memakai tegangan *line-to-line* penuh secara keliru atau mengabaikan batas rongga udara.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Proses VPI (Vacuum Pressure Impregnation) vs Resin-Rich</h3></summary>
  <p><strong>Catatan:</strong> Dua filosofi manufaktur utama untuk membentuk sistem isolasi *groundwall* padat bebas rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan dan keterbatasan metode *Global VPI*, *Individual Bar VPI*, dan *Resin-Rich* (Sumber: Stone et al., 2014; IEC 60034-18-32:2022).</p>
  <h4>Poin bahasan</h4><ul><li>*Resin-Rich*: pita mika sudah mengandung resin penuh sebelum lilit; batang ditekan-panas (*hot-pressed*) dalam cetakan besi satu per satu. Keunggulan: mudah mengganti satu batang saat perbaikan.</li><li>*Global VPI*: seluruh stator terpasang penuh dimasukkan ke tangki vakum-tekanan lalu dicelup resin. Keunggulan: ikatan mekanis sangat kokoh dan tahan kelembapan.</li><li>Kekurangan *Global VPI*: sangat sulit melepas satu batang yang rusak tanpa merusak batang tetangga.</li><li>Pemilihan umum: unit sangat besar (>100 MVA) umumnya *Resin-Rich* atau *Individual Bar VPI*.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>VPI, *Global VPI*, *Resin-Rich*, *hot-press curing*, *repairability*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator kualitas impregnasi: faktor disipasi (*tan delta*) awal rendah ($\tan\delta_0 < 1\%$) dan kenaikan *tip-up* kecil ($\Delta\tan\delta \le 0{,}5\%$ antara $0{,}2\,U_n$ dan $0{,}6\,U_n$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Hasil uji *tan delta* pada batang *Resin-Rich* menunjukkan $\tan\delta = 0{,}75\%$ pada $0{,}2\,U_n$ dan $1{,}05\%$ pada $0{,}6\,U_n$. Nilai *tip-up* adalah $\Delta\tan\delta = 1{,}05 - 0{,}75 = 0{,}30\%$ (lulus kriteria kualitas baik $\le 0{,}5\%$). <strong>Latihan:</strong> Hitung nilai *tip-up* bila $\tan\delta$ pada $0{,}2\,U_n$ adalah $0{,}90\%$ dan pada $0{,}6\,U_n$ adalah $1{,}65\%$, lalu tentukan status mutunya.</p>
  <h4>Batas Cakupan</h4><p>Detail jadwal waktu vakum dan suhu oven pabrik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Diukur secara berkala melalui uji dielektrik Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih *Global VPI* untuk generator besar tanpa memperhitungkan biaya dan waktu perbaikan *re-winding* di masa depan.</p>
  </details>
  <details>
  <summary><h3>C. Lapisan Anti-Korona Slot (Semiconductive Paint / Slot Corona Protection)</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian medan listrik di antara permukaan luar batang dan dinding inti stator baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi lapisan konduktif/semikonduktif pada bagian slot untuk mencegah *slot discharge* (Sumber: IEC 60034-27-2:2023; Stone et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Tanpa lapisan semikonduktif, celah udara mikro antara isolasi dan gigi baja mengalami tegangan tinggi sehingga memicu korona (*slot discharge*).</li><li>Pita/cat berbasis karbon (resistivitas permukaan sekitar $1$–$10\text{ k}\Omega/\text{sq}$) menyamakan potensial permukaan luar batang ke potensial tanah (inti stator).</li><li>Batas perpanjangan lapisan slot: keluar sedikit di luar ujung inti stator sebelum disambung ke lapisan *stress grading*.</li><li>Bahaya keausan gesek saat batang bergetar (*loose bar*) yang menghancurkan lapisan karbon.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Slot Corona Protection (SCP), resistivitas permukaan ($\Omega/\text{sq}$), *slot discharge*, korona.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian tegangan kapasitif seri antara udara ($\varepsilon_r = 1$) dan isolasi mika ($\varepsilon_r \approx 4$): medan listrik di celah udara $4\times$ lebih besar daripada di dalam mika.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika isolasi mika ($\varepsilon_r = 4$) setebal $3{,}0\text{ mm}$ memiliki celah udara tipis $0{,}1\text{ mm}$ tanpa SCP, medan listrik pada udara mencapai $E_{\text{air}} \approx \frac{\varepsilon_r V}{\varepsilon_r d_{\text{air}} + d_{\text{gw}}} = \frac{4 \times 7.970}{4(0{,}1) + 3{,}0} \approx 9{,}38\text{ kV/mm}$ (jauh melampaui kekuatan tembus udara $\approx 2{,}1\text{ kV/mm}$ rms!). <strong>Latihan:</strong> Hitung $E_{\text{air}}$ untuk $V_{ph} = 6{,}35\text{ kV}$, $d_{\text{gw}} = 2{,}5\text{ mm}$ ($\varepsilon_r = 4$), dan celah udara $0{,}15\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik perbaikan cat semikonduktif di lapangan mengikuti manual OEM.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke lapisan *stress grading* di luar slot pada Subbab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Mengecat terlalu rendah resistivitasnya (terlalu konduktif seperti logam) sehingga menimbulkan arus sirkulasi pemanas pada lapisan SCP.</p>
  </details>
  <details>
  <summary><h3>D. Lapisan Pengatur Tegangan Ujung (End-Arm Stress Grading Tape)</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan material silikon karbida (SiC) nonlinier di titik keluar batang dari ujung inti stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja *stress grading tape* berbasis SiC untuk melandaikan gradien tegangan listrik di ujung slot (Sumber: Stone et al., 2014; IEC 60034-27-1:2017).</p>
  <h4>Poin bahasan</h4><ul><li>Konsentrasi medan listrik tertinggi muncul tepat di titik tempat lapisan SCP berakhir di luar inti stator.</li><li>Penggunaan pita silikon karbida (SiC) yang resistivitasnya turun otomatis saat medan listrik meningkat (*nonlinear field-dependent conductivity*).</li><li>Panjang *overlap* antara pita SCP dan pita SiC sekitar 25–50 mm.</li><li>Mencegah *surface tracking* dan kilatan busur permukaan (*end-winding flashover*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>End-arm stress grading, silikon karbida (SiC), konduktivitas nonlinier, *surface tracking*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panjang zona *stress grading* bertambah seiring tegangan nominal generator (umumnya $100$–$250\text{ mm}$ untuk tegangan $11$–$24\text{ kV}$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Tanpa *stress grading*, gradien tegangan ujung bisa terkonsentrasi pada pita sepanjang $10\text{ mm}$ sehingga mencapai $7{,}97\text{ kV} / 10\text{ mm} = 0{,}80\text{ kV/mm}$ permukaan (rawan korona). Dengan *stress grading* efektif sepanjang $150\text{ mm}$, rata-rata gradien turun drastis menjadi $7{,}97 / 150 \approx 0{,}053\text{ kV/mm}$. <strong>Latihan:</strong> Hitung rata-rata gradien tegangan permukaan untuk generator $16{,}5\text{ kV}$ ($V_{ph} = 9{,}53\text{ kV}$) dengan panjang *stress grading* $200\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi elemen hingga medan listrik ujung tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Bekerja sama dengan SCP Subbab 12.C untuk menekan PD pada uji Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memotong pendek pita *stress grading* atau menutupinya dengan cat isolasi biasa tanpa memeriksa kontinuitas *overlap* dengan lapisan SCP.</p>
  </details>
  <details>
  <summary><h3>E. Mekanisme Peluruhan Isolasi (TEAM: Thermal, Electrical, Ambient, Mechanical)</h3></summary>
  <p><strong>Catatan:</strong> Empat faktor stres utama yang menyebabkan penuaan dan kegagalan isolasi stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala fisik penuaan isolasi stator akibat kombinasi stres termal, listrik, lingkungan, dan mekanis (Sumber: Stone et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>**Termal (T):** delaminasi resin akibat suhu berlebih, menyebabkan pemisahan pita mika dan rongga udara.</li><li>**Elektrikal (E):** erosi dielektrik akibat *partial discharge* (PD) internal maupun permukaan (*white powder*).</li><li>**Ambient (A):** kontaminasi oli, debu konduktif, atau kelembapan yang menurunkan resistansi isolasi ($IR$ & $PI$).</li><li>**Mekanis (M):** getaran $2f$ akibat baji kendor atau benturan gaya hubung singkat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model penuaan TEAM, delaminasi, *white powder*, *polarization index* ($PI$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Indeks polarisasi: $PI = \frac{R_{10\text{ min}}}{R_{1\text{ min}}}$. Menurut pedoman IEEE 43, untuk isolasi Kelas F/H modern nilai $PI \ge 2{,}0$ menunjukkan kondisi kering dan sehat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Hasil uji Megger pada stator $13{,}8\text{ kV}$ mencatat tahanan isolasi $R_{1\text{ min}} = 450\text{ M}\Omega$ dan $R_{10\text{ min}} = 1.080\text{ M}\Omega$. Indeks polarisasi adalah $PI = 1.080 / 450 = 2{,}40$ (lulus kriteria baik $\ge 2{,}0$). <strong>Latihan:</strong> Hitung $PI$ jika $R_{1\text{ min}} = 800\text{ M}\Omega$ dan $R_{10\text{ min}} = 1.360\text{ M}\Omega$ lalu evaluasi kondisinya.</p>
  <h4>Batas Cakupan</h4><p>Koreksi suhu eksponensial detail IEEE 43 hanya dibahas ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemantauan kondisi PD pada Subbab 12.F dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $PI$ saat belitan masih terhubung ke kabel daya atau arrester surja sehingga pembacaan tampak terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>F. Peluahan Sebagian (Partial Discharge / PD) pada Belitan Stator</h3></summary>
  <p><strong>Catatan:</strong> Konsep fisika PD internal, slot discharge, dan end-winding PD sesuai standar IEC 60034-27.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga pola utama *partial discharge* berdasarkan fase tegangan (PRPD) dan standar pengukurannya (Sumber: IEC 60034-27-1:2017; IEC 60034-27-2:2023).</p>
  <h4>Poin bahasan</h4><ul><li>*Internal void PD*: pola simetris antara setengah siklus positif dan negatif (tanda penuaan termal/delaminasi).</li><li>*Slot discharge*: pola asimetris kuat dengan amplitudo negatif jauh lebih besar (tanda kerusakan SCP/batang kendor).</li><li>*End-winding / phase-to-phase PD*: muncul di luar slot akibat debu, oli, atau jarak antar-fasa sempit.</li><li>Kapasitor kopling (*coupling capacitor* standar $80\text{ pF}$–$1\text{ nF}$) pada pemantauan *on-line* IEC 60034-27-2:2023.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Partial Discharge (PD), PRPD (*Phase-Resolved PD*), *coupling capacitor*, *trend monitoring*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator tren yang lebih bermakna dari nilai absolut tunggal: laju pertumbuhan PD tahunan. Kenaikan $Q_m$ lebih dari $2\times$ dalam $1$–$2$ tahun menandakan percepatan degradasi aktif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pemantauan PD *on-line* mencatat amplitudo $Q_m$ tahun pertama $150\text{ mV}$, tahun kedua $180\text{ mV}$, dan tahun ketiga $390\text{ mV}$. Rasio tahun ke-3 terhadap tahun ke-1 adalah $390 / 150 = 2{,}6\times$ (melewati ambang peringatan pertumbuhan $2\times$, perlu inspeksi visual saat *outage* berikutnya). <strong>Latihan:</strong> Hitung rasio pertumbuhan PD jika pembacaan naik dari $120\text{ mV}$ ke $264\text{ mV}$.</p>
  <h4>Batas Cakupan</h4><p>Detail kalibrasi elektronik alat ukur PD dibahas di rumpun Instrumentasi Pengukuran.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan isolasi stator sebelum masuk ke celah udara pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menilai kondisi isolasi hanya dari satu kali bacaan absolut PD tanpa membandingkan tren historis dan pola PRPD.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Celah Udara (Air Gap), Bentuk Kutub, dan Distribusi Fluks Magnetik</h2></summary>
<p><strong>Catatan:</strong> Peran celah udara sebagai pusat konversi energi elektromagnetik: penentuan ukuran $g$, *Short-Circuit Ratio* (SCR), harmonisa fluks, dan gaya tarik magnetik tak seimbang (UMP).</p>
  <details>
  <summary><h3>A. Penentuan Lebar Celah Udara ($g$) dan Dampaknya pada MMF</h3></summary>
  <p><strong>Catatan:</strong> Kompromi rekayasa antara celah udara lebar (stabilitas & rugi rendah) vs celah udara sempit (kebutuhan eksitasi kecil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan MMF celah udara ($F_g$) dari rapat fluks maksimum $B_g$ dan lebar efektif celah udara (Sumber: Fitzgerald et al., 2014; Pyrhönen et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Celah udara generator turbo besar sangat lebar ($50$–$150\text{ mm}$) untuk menekan reaktansi sinkron dan rugi *pole-face*.</li><li>Celah udara generator hidro lebih kecil secara proporsional ($10$–$40\text{ mm}$).</li><li>Mayoritas MMF medan ($75\%$–$90\%$) dihabiskan hanya untuk mendorong fluks melintasi celah udara.</li><li>Pengaruh faktor Carter ($k_c$) terhadap panjang celah udara efektif $g_{\text{eff}} = k_c \cdot g$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lebar celah udara ($g$), celah efektif ($g_{\text{eff}}$), rapat fluks puncak ($B_g$), permeabilitas vakum ($\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$F_g = \frac{B_g\,g_{\text{eff}}}{\mu_0} \approx 795.775\,B_g\,g_{\text{eff}} \quad (\text{A-t/kutub})$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator memiliki celah udara fisik $g = 40\text{ mm} = 0{,}040\text{ m}$, faktor Carter $k_c = 1{,}08$ ($g_{\text{eff}} = 0{,}0432\text{ m}$), dan rapat fluks puncak $B_g = 0{,}85\text{ T}$. Kebutuhan MMF celah udara per kutub adalah $F_g = \frac{0{,}85 \times 0{,}0432}{4\pi \times 10^{-7}} \approx 29.221\text{ A-t}$. <strong>Latihan:</strong> Hitung $F_g$ bila $g = 25\text{ mm}$, $k_c = 1{,}06$, dan $B_g = 0{,}80\text{ T}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan penurunan MMF di baja jenuh tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan hubungan langsung lebar celah udara dengan nilai SCR pada Subbab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai lebar celah udara fisik tanpa mengalikan faktor Carter pada stator *open slot*.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Celah Udara dengan Short-Circuit Ratio (SCR) dan Reaktansi $X_d$</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pelebaran celah udara menurunkan $X_d$ dan meningkatkan kemampuan stabilitas tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung *Short-Circuit Ratio* (SCR) dari reaktansi sinkron $X_d$ atau kurva OCC/SCC (Sumber: Kundur, 1994; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi SCR: rasio arus medan untuk tegangan nominal tanpa beban ($I_{f,nl}$) terhadap arus medan untuk arus nominal hubung singkat ($I_{f,sc}$).</li><li>Hubungan pendekatan: $\text{SCR} \approx 1 / X_d\text{ (p.u., unsaturated)}$.</li><li>Rentang tipikal SCR: generator turbo modern ($0{,}45$–$0{,}65$), generator hidro ($0{,}9$–$1{,}2$).</li><li>Semakin lebar celah udara, semakin tinggi SCR dan semakin besar ukuran/biaya kumparan medan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Short-Circuit Ratio (SCR), reaktansi sinkron sumbu-$d$ ($X_d$), kurva OCC & SCC.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\text{SCR} = \frac{I_{f,nl}}{I_{f,sc}} \approx \frac{1}{X_{d,\text{sat}}}$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Hasil uji pabrik menunjukkan arus medan yang dibutuhkan untuk menghasilkan tegangan nominal tanpa beban adalah $I_{f,nl} = 420\text{ A}$, dan untuk arus hubung singkat nominal adalah $I_{f,sc} = 700\text{ A}$. Nilai $\text{SCR} = 420 / 700 = 0{,}60$, yang setara dengan $X_d \approx 1/0{,}60 = 1{,}67\text{ p.u.}$ <strong>Latihan:</strong> Hitung nilai SCR dan perkiraan $X_d$ (p.u.) jika $I_{f,nl} = 360\text{ A}$ dan $I_{f,sc} = 400\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Studi kestabilan dinamis sistem daya dibahas pada rumpun sistem tenaga.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan desain kumparan medan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menuntut nilai SCR terlalu tinggi ($>0{,}8$) pada generator turbo besar tanpa mempertimbangkan kenaikan drastis berat rotor dan rugi eksitasi.</p>
  </details>
  <details>
  <summary><h3>C. Unbalanced Magnetic Pull (UMP) akibat Eksentrisitas Rotor</h3></summary>
  <p><strong>Catatan:</strong> Timbulnya gaya tarik radial raksasa bila rotor tidak tepat berada di tengah lubang stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkiraan kenaikan gaya tarik magnetik tak seimbang (UMP) akibat eksentrisitas statis atau dinamis (Sumber: Boldea, 2016; Pyrhönen et al., 2014).</p>
  <h4>Poin bahasan</h4><ul><li>Eksentrisitas statis: sumbu rotor sejajar namun bergeser tetap dari pusat stator.</li><li>Eksentrisitas dinamis: pusat rotor berputar mengelilingi pusat stator (akibat poros bengkok atau keausan bantalan).</li><li>Efek umpan balik positif: UMP menarik rotor lebih dekat ke sisi celah yang sempit sehingga memperparah defleksi.</li><li>Batas toleransi konsentrisitas celah udara keliling umumnya $\le 5\%$–$10\%$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Unbalanced Magnetic Pull (UMP), eksentrisitas statis/dinamis ($e$), tekanan Maxwell ($p_m = B^2/2\mu_0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan tarik magnetik Maxwell: $p_m = \frac{B_g^2}{2\mu_0}$. Karena $B_g \propto 1/g$, penurunan celah udara sebesar $10\%$ meningkatkan tekanan tarik lokal sebesar $(1/0{,}9)^2 \approx 1{,}235$ (+23,5%).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika rapat fluks celah udara nominal adalah $B_g = 0{,}85\text{ T}$, tekanan tarik magnetik normal adalah $p_m = \frac{0{,}85^2}{2 \times 4\pi \times 10^{-7}} \approx 287{,}5\text{ kPa}$ ($0{,}29\text{ MPa}$). Bila satu sisi celah menyempit $15\%$ ($g' = 0{,}85g$), tekanan tarik di sisi tersebut melonjak menjadi $287{,}5 / (0{,}85)^2 \approx 397{,}9\text{ kPa}$ (+38,4%). <strong>Latihan:</strong> Hitung tekanan tarik Maxwell normal untuk $B_g = 0{,}90\text{ T}$.</p>
  <h4>Batas Cakupan</h4><p>Solusi analitis UMP penuh mempertimbangkan *damper* hanya pada buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat batas kekakuan rangka dan bantalan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyetel posisi rotor hanya berdasarkan mata atau satu titik ukur tanpa memverifikasi 4 kuadran (atas, bawah, kiri, kanan).</p>
  </details>
  <details>
  <summary><h3>D. Bentuk Profil Sepatu Kutub untuk Meminimalkan Harmonisa</h3></summary>
  <p><strong>Catatan:</strong> Penerapan celah udara bertingkat/eksentris pada generator kutub menonjol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan perbandingan $g_{\text{max}}/g_{\text{min}}$ pada sepatu kutub dengan kandungan harmonisa tegangan (Sumber: Pyrhönen et al., 2014; IEEE C50.12-2025).</p>
  <h4>Poin bahasan</h4><ul><li>Celah udara minimum ($g_{\text{min}}$) tepat di tengah kutub dan melebar bertahap hingga ujung sepatu kutub ($g_{\text{max}}$).</li><li>Rasio tipikal $g_{\text{max}}/g_{\text{min}} \approx 1{,}5$–$2{,}5$ menghasilkan kurva fluks mendekati sinusoidal.</li><li>Menekan harmonisa ruang ke-3, ke-5, dan ke-7 serta menekan *Total Harmonic Distortion* (THD) tegangan tanpa beban.</li><li>Pengaruh langsung terhadap penurunan *pole-face loss* pada rotor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Celah udara eksentris, $g_{\text{max}}/g_{\text{min}}$, *harmonic distortion* (THD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Target tipikal *telephone influence factor* (TIF) dan THD tegangan line-to-line tanpa beban menurut IEEE/IEC: umumnya $\text{THD} < 2\%$–$3\%$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika generator kutub menonjol memiliki celah udara tengah kutub $g_{\text{min}} = 14\text{ mm}$ dan dirancang dengan rasio $g_{\text{max}}/g_{\text{min}} = 2{,}0$, maka celah udara di tepi sepatu kutub dibuat $g_{\text{max}} = 28\text{ mm}$. <strong>Latihan:</strong> Tentukan $g_{\text{max}}$ untuk $g_{\text{min}} = 18\text{ mm}$ dengan rasio desain $1{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Optimasi kurva profil sepatu kutub berbasis FEA tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan *pole shoe* Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kelengkungan tepi sepatu kutub sehingga tegangan tanpa beban memiliki distorsi gelombang datar (*flat-topped*).</p>
  </details>
  <details>
  <summary><h3>E. Alat dan Metode Pengukuran Celah Udara Keliling (Air-Gap Monitoring)</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran mekanis (*feeler gauge* / *telescopic wedge*) dan sensor kapasitif *on-line*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur inspeksi konsentrisitas celah udara dan memverifikasi batas keberterimaan (Sumber: IEEE C50.12-2025; Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Pengukuran statis menggunakan *feeler gauge* atau baji ukur plastik bertingkat di sisi *drive end* (DE) dan *non-drive end* (NDE).</li><li>Pencatatan pada 4 atau 8 posisi sudut keliling ($0^\circ, 45^\circ, 90^\circ, \dots$).</li><li>Pemantauan celah udara *on-line* berbasis sensor kapasitif pada generator hidro besar untuk mendeteksi ovalitas stator/rotor saat panas.</li><li>Tindakan koreksi dengan menggeser *soleplate* / dudukan bantalan (*shimming*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Feeler gauge, ovalitas stator, *sensor kapasitif air-gap*, *shimming*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indeks ovalitas: $\text{Ovalitas} = \frac{D_{\text{max}} - D_{\text{min}}}{D_{\text{avg}}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pengukuran diameter dalam stator hidro memberikan $D_{\text{max}} = 4.804\text{ mm}$ dan $D_{\text{min}} = 4.796\text{ mm}$ ($D_{\text{avg}} = 4.800\text{ mm}$). Nilai ovalitas adalah $\frac{8}{4.800} \times 100\% = 0{,}167\%$ (sangat presisi). <strong>Latihan:</strong> Hitung indeks ovalitas jika $D_{\text{max}} = 3.206\text{ mm}$ dan $D_{\text{min}} = 3.194\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Integrasi data sensor ke sistem SCADA dibahas pada rumpun sistem kontrol.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari pemeriksaan komisioning pabrik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengukur celah udara hanya pada satu sisi ujung inti sehingga gagal mendeteksi poros yang miring (*angular misalignment*).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Rangka (Frame), Dudukan Bantalan, Poros, dan Kekakuan Mekanis</h2></summary>
<p><strong>Catatan:</strong> Struktur mekanis utama penopang seluruh komponen elektromagnetik: rangka baja las, bantalan jurnal/dorong, isolasi bantalan, dan sambungan poros.</p>
  <details>
  <summary><h3>A. Konstruksi Rangka Stator (Welded Steel Frame) dan Pelat Kaki</h3></summary>
  <p><strong>Catatan:</strong> Desain rangka luar dari pelat baja las berusuk untuk menahan berat inti, torsi hubung singkat, dan menjaga kekakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur rangka *inner/outer frame* dan kriteria kekakuan penopang pondasi (Sumber: Klempner & Kerszenbaum, 2017; IEC 60034-7:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Rangka luar (*outer wrapper*) dari pelat baja rol yang diperkuat rusuk radial (*ribs*) untuk kekakuan torsi.</li><li>Konstruksi *split frame* (terbagi 2 atau 4 segmen) pada generator hidro berdiameter besar demi memudahkan transportasi.</li><li>Desain *soleplate* dan baut jangkar pondasi beton untuk menyalurkan torsi hubung singkat.</li><li>Kebutuhan pelindung tahan tekanan pada rangka generator besar (konsep mekanis selubung kedap).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Welded steel frame, *ribs*, *split frame*, *soleplate*, torsi hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan geser baut jangkar pondasi akibat torsi hubung singkat: $F_{\text{anchor}} = \frac{T_{\text{sc}}}{w_{\text{base}}}$ (dengan $w_{\text{base}}$ jarak antar baris kaki pondasi).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator memiliki torsi puncak hubung singkat $T_{\text{sc}} = 1.600\text{ kN}\cdot\text{m}$ dan jarak melintang antar baris baut jangkar $w_{\text{base}} = 3{,}2\text{ m}$. Gaya vertikal tarik/tekan tambahan pada tiap sisi kaki pondasi adalah $F_{\text{anchor}} = 1.600 / 3{,}2 = 500\text{ kN}$. <strong>Latihan:</strong> Hitung gaya pada tiap baris baut kaki bila $T_{\text{sc}} = 900\text{ kN}\cdot\text{m}$ dan $w_{\text{base}} = 2{,}5\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Desain pondasi beton bertulang dibahas pada Bidang 10 Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menopang langsung *keybar* stator dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kaki rangka terlalu tipis tanpa rusuk penguat sehingga mengalami deformasi saat gangguan hubung singkat.</p>
  </details>
  <details>
  <summary><h3>B. Jenis Bantalan: Journal Bearing (Sleeve) vs Roller Bearing</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan jenis bantalan berdasarkan kecepatan putar, berat rotor, dan umur pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik bantalan jurnal (*hydrodynamic sleeve bearing*) dan bantalan gelinding (*rolling element bearing*) (Sumber: Klempner & Kerszenbaum, 2017; IEC 60034-14:2026).</p>
  <h4>Poin bahasan</h4><ul><li>Generator daya kecil–menengah ($< 5$–$10\text{ MVA}$): sering menggunakan *ball/roller bearing*.</li><li>Generator besar ($\ge 10\text{ MVA}$) dan turbo: wajib menggunakan *sleeve / journal bearing* berlapis babbitt (*white metal*).</li><li>Keuntungan *sleeve bearing*: umur pakai teoretis tak terbatas selama lapisan film oli terjaga dan kemampuan redaman getaran tinggi.</li><li>Geometri bantalan *elliptical* atau *tilting-pad* untuk mencegah instabilitas *oil whirl/whip* pada putaran 3.000/3.600 rpm.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sleeve / journal bearing, *babbitt*, *tilting-pad*, *oil whirl*, *hydrodynamic lubrication*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan beban bantalan spesifik rata-rata: $p_b = \frac{W_b}{L_b \cdot D_j}$ (batas aman *sleeve bearing* babbitt umumnya $1{,}0$–$2{,}0\text{ MPa}$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Satu bantalan jurnal menanggung setengah berat rotor sebesar $W_b = 200\text{ kN}$. Jika diameter jurnal poros $D_j = 0{,}35\text{ m}$ dan panjang bantalan $L_b = 0{,}38\text{ m}$, tekanan spesifik rata-ratanya adalah $p_b = \frac{200.000}{0{,}35 \times 0{,}38} \approx 1{,}50\text{ MPa}$ (berada di kisaran aman). <strong>Latihan:</strong> Hitung tekanan spesifik bantalan bila $W_b = 280\text{ kN}$, $D_j = 0{,}40\text{ m}$, dan $L_b = 0{,}45\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan viskositas dan pendingin oli pelumas berada di luar cakupan kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menentukan stabilitas dinamik poros pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan *cylindrical plain sleeve* tanpa desain *tilting-pad* atau *lemon bore* pada rotor turbo ringan berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Isolasi Bantalan (Bearing Insulation) dan Arus Poros (Shaft Currents)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah arus sirkulasi induktif melalui poros, bantalan, dan rangka yang merusak permukaan babbitt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyebab arus poros magnetik dan skema isolasi bantalan sisi non-drive end (Sumber: IEEE Std 115-2019; Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Asimetri magnetik (mis. sambungan segmen laminasi atau celah udara tak merata) menginduksikan tegangan aksial kecil di sepanjang poros ($V_{\text{shaft}}$).</li><li>Bila kedua bantalan terhubung ke tanah, loop tertutup *poros–bantalan–rangka–bantalan* mengalirkan arus besar yang mengikis babbitt (*electro-erosion / fluting*).</li><li>Solusi wajib: memasang bantalan berinsulasi pada sisi **NDE** (*non-drive end*) dan sikat pembumian poros (*shaft grounding brush*) pada sisi **DE** (*drive end*).</li><li>Pengujian tahanan isolasi bantalan saat perawatan (minimum beberapa ratus k$\Omega$ atau sesuai OEM).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Shaft voltage, *shaft current*, *bearing insulation*, *shaft grounding brush*, *fluting*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tegangan poros hanya $V_{\text{shaft}} = 2\text{ V}$ tetapi resistansi loop tanpa isolasi sangat rendah ($R_{\text{loop}} = 5\text{ m}\Omega$), arus sirkulasi bisa mencapai $I_{\text{shaft}} = 2 / 0{,}005 = 400\text{ A}$!</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dengan tegangan poros $V_{\text{shaft}} = 1{,}5\text{ V}$ dan resistansi loop $R_{\text{loop}} = 0{,}006\,\Omega$, arus poros tanpa isolasi mencapai $I = 250\text{ A}$. Jika dipasang isolasi bantalan NDE sebesar $R_{\text{ins}} = 100\text{ k}\Omega$, arus turun drastis menjadi $15\,\mu\text{A}$ (aman). <strong>Latihan:</strong> Hitung arus poros bila $V_{\text{shaft}} = 3{,}0\text{ V}$ dan $R_{\text{loop}} = 10\text{ m}\Omega$ tanpa isolasi.</p>
  <h4>Batas Cakupan</h4><p>Deteksi *voltage probe* gelombang poros tinggi hanya dibahas ringkas.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan pengujian rutin Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghubung singkat isolasi bantalan NDE secara tidak sengaja lewat pipa oli pelumas baja atau kabel sensor RTD yang tidak terisolasi.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi Poros, Kopling (Coupling), dan Torsi Transien</h3></summary>
  <p><strong>Catatan:</strong> Penyaluran torsi nominal dan puncak gangguan dari turbin ke generator melalui kopling flens.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan geser torsi nominal pada poros padat dan faktor keamanan kopling flens (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Kopling kaku (*rigid bolted flange coupling*) untuk menghubungkan rotor turbin dan generator besar.</li><li>Baut kopling pas presisi (*fitted/reamed bolts*) untuk memastikan *runout* minimal.</li><li>Risiko torsi kejut hubung singkat dan sinkronisasi salah fasa (*out-of-phase synchronization*).</li><li>Radius *fillet* lebar pada transisi perubahan diameter poros (*stepped shaft*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Poros (*shaft*), *rigid coupling*, tegangan geser torsi ($\tau_t$), momen inersia polar ($J_p$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan geser torsi maksimum pada permukaan poros pejal berdiameter $d$: $\tau_t = \frac{16\,T}{\pi\,d^3}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Poros pejal baja berdiameter $d = 0{,}40\text{ m}$ menyalurkan torsi nominal $T = 280\text{ kN}\cdot\text{m}$. Tegangan geser torsi nominal di permukaan poros adalah $\tau_t = \frac{16 \times 280.000}{\pi \times (0{,}40)^3} \approx 22{,}28\text{ MPa}$ (jauh di bawah batas luluh geser baja agar aman terhadap torsi hubung singkat $5$–$8\times$). <strong>Latihan:</strong> Hitung $\tau_t$ untuk poros berdiameter $0{,}35\text{ m}$ dengan torsi $T = 200\text{ kN}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis torsi transien multi-massa (*subsynchronous resonance*) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat analisis kecepatan kritis pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kelurusan (*laser alignment*) kopling sehingga menimbulkan beban tekuk siklik yang mematahkan baut kopling.</p>
  </details>
  <details>
  <summary><h3>E. Penghantar Terminal, Kotak Sambungan, dan Penyekatan Lingkungan (IP Rating)</h3></summary>
  <p><strong>Catatan:</strong> Perlindungan fisik bagian aktif dan titik sambungan terhadap debu, air, dan sentuhan tak sengaja menurut IEC 60034-5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kode proteksi *Ingress Protection* (IP) yang sesuai untuk rangka dan kotak terminal generator (Sumber: IEC 60034-5:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Arti dua digit kode IP (mis. IP23 untuk ruang indoor berventilasi; IP54/IP55 untuk lingkungan berdebu/lembap).</li><li>Kotak terminal fase utama (*line terminal box*) dan kotak netral (*neutral terminal box*) dengan ruang CT proteksi.</li><li>Perlindungan pemanas anti-kondensasi (*space heater*) saat generator tidak beroperasi.</li><li>Akses inspeksi (*inspection hatches*) pada ujung rangka (*end-shields*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IP rating (IEC 60034-5), *space heater*, kotak terminal fase/netral, *end-shield*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya pemanas *space heater* umum dipilih agar suhu internal mesin tetap $5$–$10\text{ K}$ di atas titik embun (*dew point*) ruang pembangkit saat mesin *standby*.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika generator indoor memerlukan daya *space heater* rata-rata $3{,}0\text{ kW}$ yang terbagi dalam 4 unit pemanas identik pada tegangan $230\text{ V}$, maka daya tiap pemanas adalah $750\text{ W}$ dengan arus nominal masing-masing $750 / 230 \approx 3{,}26\text{ A}$. <strong>Latihan:</strong> Hitung arus nominal tiap pemanas jika total daya $4{,}8\text{ kW}$ dibagi menjadi 6 unit pada tegangan $240\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas saluran udara/air pendingin dari rangka luar (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan struktur mekanis sebelum masuk ke dinamika rotor pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan *space heater* mati saat musim hujan/standby sehingga kelembapan merusak isolasi stator dan memicu SCC pada cincin penahan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Penyeimbangan Rotor (Balancing), Kecepatan Kritis, dan Toleransi Getaran</h2></summary>
<p><strong>Catatan:</strong> Dinamika mekanis putaran rotor: kecepatan kritis lentur, penyeimbangan multi-bidang, pemetaan harmonisa getaran, dan batas standar ISO 20816 / IEC 60034-14.</p>
  <details>
  <summary><h3>A. Kecepatan Kritis Lentur Poros dan Zona Operasi Aman</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan rotor kaku (*stiff rotor*) vs rotor lentur (*flexible rotor*) saat melewati putaran resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkiraan kecepatan kritis pertama poros dan margin pemisahan dari kecepatan nominal (Sumber: Klempner & Kerszenbaum, 2017; ISO 21940-11).</p>
  <h4>Poin bahasan</h4><ul><li>Rotor kaku: kecepatan kritis pertama ($n_{c1}$) berada jauh di atas kecepatan operasi ($n_{c1} > 1{,}25\,n_s$).</li><li>Rotor lentur (umum pada generator turbo 2 kutub): $n_{c1}$ berada di bawah $n_s$ (mis. $1.100$–$1.400\text{ rpm}$) sehingga poros wajib melewatinya cepat saat *run-up*.</li><li>Aturan pemisahan aman (*separation margin*): tidak boleh ada kecepatan kritis berada dalam rentang $\pm 15\%$–$20\%$ dari kecepatan operasi $n_s$.</li><li>Pendekatan Rayleigh-Dunkerley untuk memperkirakan defleksi statis dan $n_{c1}$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan kritis ($n_{c1}$, rpm), *stiff vs flexible rotor*, *separation margin*, defleksi statis ($\delta_{\text{st}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan kasar kecepatan kritis pertama dari defleksi statis maksimum poros: $n_{c1} \approx \frac{30}{\pi}\sqrt{\frac{g}{\delta_{\text{st}}}} \approx \frac{29{,}9}{\sqrt{\delta_{\text{st (m)}}}}$ (rpm).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Rotor turbo memiliki defleksi statis lentur tengah poros $\delta_{\text{st}} = 0{,}50\text{ mm} = 0{,}00050\text{ m}$. Perkiraan kecepatan kritis pertamanya adalah $n_{c1} \approx \frac{29{,}9}{\sqrt{0{,}00050}} \approx 1.337\text{ rpm}$. Karena kecepatan operasi adalah $3.000\text{ rpm}$, rasio $n_s / n_{c1} = 2{,}24$ (rotor lentur yang aman melewati $n_{c1}$ saat akselerasi). <strong>Latihan:</strong> Hitung perkiraan $n_{c1}$ jika defleksi statis poros adalah $0{,}25\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan dinamika rotor multi-bantalan fleksibel (Campbell diagram lengkap) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menentukan prosedur *balancing* pada Subbab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Mendesain generator yang kecepatan kritis pertamanya jatuh tepat di dekat $3.000\text{ rpm}$ (atau $2.800$–$3.200\text{ rpm}$).</p>
  </details>
  <details>
  <summary><h3>B. Penyeimbangan Statis dan Dinamis Multi-Bidang (ISO 21940-11)</h3></summary>
  <p><strong>Catatan:</strong> Metode menghilangkan ketidakseimbangan massa (*unbalance*) pada kecepatan rendah dan kecepatan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa tak seimbang izin (*permissible residual unbalance*) berdasarkan kelas kualitas keseimbangan ISO G2.5 (Sumber: ISO 21940-11:2016).</p>
  <h4>Poin bahasan</h4><ul><li>Ketidakseimbangan statis (1 bidang) vs dinamis/kopel (2 bidang atau lebih pada rotor panjang).</li><li>Kelas kualitas ISO tipikal untuk rotor generator turbin/besar: **G2.5** (atau G1.0 untuk unit presisi sangat tinggi).</li><li>Teknik *high-speed balancing* dalam terowongan vakum (*balance bunker*) untuk rotor lentur agar melengkung seimbang pada putaran kerja.</li><li>Pemasangan bobot koreksi (*balance weights*) pada alur *balancing ring* di kedua ujung badan rotor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Unbalance ($U$, $\text{g}\cdot\text{mm}$), eksentrisitas izin ($e_{\text{per}}$, $\mu\text{m}$), kelas kualitas G (*G2.5*).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$e_{\text{per}} = \frac{G}{\omega_m} \; (\text{mm},\;\text{dengan } G \text{ mm/s}), \qquad U_{\text{per}} = m_{\text{rotor}} \cdot e_{\text{per}}$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Rotor generator bermassa $m = 20.000\text{ kg}$ berputar pada $n_s = 3.000\text{ rpm}$ ($\omega_m = 314{,}16\text{ rad/s}$) dengan syarat kelas **G2.5** ($G = 2{,}5\text{ mm/s}$). Eksentrisitas izin adalah $e_{\text{per}} = \frac{2{,}5}{314{,}16} = 0{,}00796\text{ mm} = 7{,}96\,\mu\text{m}$. Total *residual unbalance* izin adalah $U_{\text{per}} = 20.000\text{ kg} \times 7{,}96\,\mu\text{m} = 159.200\text{ g}\cdot\text{mm}$. <strong>Latihan:</strong> Hitung $e_{\text{per}}$ dan $U_{\text{per}}$ untuk rotor bermassa $15.000\text{ kg}$ pada $1.500\text{ rpm}$ dengan kelas **G2.5**.</p>
  <h4>Batas Cakupan</h4><p>Kalkulasi sudut fasa metode *influence coefficient* hanya diringkas.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemenuhan batas getaran pada Subbab 15.D.</p>
  <h4>Kesalahan umum</h4><p>Melakukan *balancing* rotor turbo lentur hanya pada kecepatan rendah ($<500\text{ rpm}$) tanpa verifikasi *high-speed balancing*.</p>
  </details>
  <details>
  <summary><h3>C. Getaran Elektromagnetik Dua Kali Frekuensi ($2f$) dan Cross-Slot</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan getaran mekanis 1X (akibat *unbalance*) dari getaran elektromagnetik $2f$ (100/120 Hz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab getaran 1X dan 2X pada generator sinkron dua kutub (Sumber: Klempner & Kerszenbaum, 2017; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>Getaran $2f$ ($100\text{ Hz}$ pada 50 Hz) disebabkan dua sumber: kekakuan poros tidak simetris antara sumbu $d$ dan $q$ (gravitasi) serta tarikan magnetik keliling inti stator (*ovalization*).</li><li>Solusi pada rotor 2 kutub: menambahkan *cross-slot / inertia slots* di kutub padat agar kekakuan lentur $I_{xx} \approx I_{yy}$.</li><li>Solusi pada stator 2 kutub: memasang *keybar* pegas (*resilient spring mounting*) untuk meredam transmisi getaran ke pondasi.</li><li>Diagnosa praktis: getaran 2X yang langsung hilang seketika saat sakelar eksitasi dibuka (*field trip*) pasti berasal dari gaya magnetik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Getaran 1X, getaran 2X ($2f$), *cross-slot*, *ovalization*, uji *excitation off*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi getaran elektromagnetik kutub: $f_{2f} = 2\,f_s$ ($100\text{ Hz}$ pada jaringan 50 Hz; $120\text{ Hz}$ pada jaringan 60 Hz).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator 2 kutub 50 Hz ($3.000\text{ rpm}$) memiliki frekuensi putar dasar $f_{1X} = 3.000 / 60 = 50\text{ Hz}$. Jika spektrum FFT getaran menunjukkan puncak dominan pada $100\text{ Hz}$ yang turun dari $4{,}5\text{ mm/s}$ ke $0{,}8\text{ mm/s}$ begitu eksitasi dimatikan, maka $82{,}2\%$ amplitudo kecepatan getaran tersebut bersumber dari tarikan elektromagnetik (setara penurunan energi sekitar $96{,}8\%$) stator/rotor. <strong>Latihan:</strong> Tentukan frekuensi 1X dan 2X (dalam Hz) untuk generator 4 kutub 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Analisis spektral diagnostik mendalam dibahas pada rumpun pemeliharaan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kembali pentingnya *cross-slot* yang disebut pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan getaran 2X elektromagnetik dengan menambahkan beban *balancing* rotor (tidak akan pernah berhasil).</p>
  </details>
  <details>
  <summary><h3>D. Standar Batas Getaran Mesin (ISO 20816-2/-3 dan IEC 60034-14:2026)</h3></summary>
  <p><strong>Catatan:</strong> Kriteria kuantitatif getaran bantalan (*bearing housing*) dan poros (*shaft vibration*) untuk penerimaan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan zona batas getaran ISO 20816 (Zona A/B/C/D) pada generator besar (Sumber: ISO 20816-2; IEC 60034-14:2026).</p>
  <h4>Poin bahasan</h4><ul><li>Zona A: mesin baru dikomisioning; Zona B: operasi kontinu jangka panjang tanpa batas.</li><li>Zona C: peringatan, perlu perbaikan terjadwal; Zona D: berbahaya, trip segera.</li><li>Perbedaan pengukuran kecepatan getaran rumah bantalan ($v_{\text{rms}}$, mm/s) vs perpindahan relatif poros ($S_{\text{p-p}}$, $\mu\text{m}$) memakai *proximity probe*.</li><li>Batas tipikal getaran kecepatan rumah bantalan generator turbo pada ISO 20816-2 umumnya di bawah $2{,}8$–$4{,}5\text{ mm/s}$ (Zona A/B).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ISO 20816, IEC 60034-14:2026, $v_{\text{rms}}$ (mm/s), $S_{\text{p-p}}$ ($\mu\text{m}$), *proximity probe*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi cepat hubungan amplitudo puncak-ke-puncak ($d_{\text{p-p}}$, $\mu\text{m}$) ke kecepatan RMS (mm/s) untuk gelombang sinusoidal frekuensi $f$: $v_{\text{rms}} = \frac{\pi\,f\,d_{\text{p-p}}}{\sqrt{2} \times 1.000}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sensor pada rumah bantalan generator 50 Hz ($3.000\text{ rpm}$) membaca getaran sinusoidal 1X sebesar $d_{\text{p-p}} = 30\,\mu\text{m}$. Kecepatan getaran RMS adalah $v_{\text{rms}} = \frac{\pi \times 50 \times 30}{1{,}4142 \times 1.000} \approx 3{,}33\text{ mm/s}$ (masuk kisaran operasional normal/peringatan ringan tergantung ukuran unit). <strong>Latihan:</strong> Hitung $v_{\text{rms}}$ (mm/s) untuk getaran sinusoidal 1X pada frekuensi $50\text{ Hz}$ dengan $d_{\text{p-p}} = 20\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Ambang trip spesifik selalu mengikuti manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar kelulusan uji putar pabrik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung angka getaran poros ($\mu\text{m}$ p-p) dengan tabel batas rumah bantalan (mm/s rms).</p>
  </details>
  <details>
  <summary><h3>E. Toleransi Kelurusan Poros (Shaft Alignment) dan Axial Float</h3></summary>
  <p><strong>Catatan:</strong> Penyelarasan sumbu poros terhadap penggerak mula serta penyediaan kelonggaran muai aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas *offset* dan *angularity* kopling serta ruang *axial float* pada kondisi panas (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Metode *laser alignment* untuk mengukur *parallel offset* dan *angular misalignment* pada kopling.</li><li>Kompensasi *thermal growth* (pertumbuhan tinggi dudukan bantalan turbin uap saat panas dibandingkan dingin).</li><li>Konsep *thermal axial float*: satu bantalan (*thrust/locating bearing*) mengunci posisi aksial sementara bantalan lain bebas bergeser.</li><li>Konsekuensi salah *alignment*: getaran 1X/2X tinggi dan keausan bantalan/kopling dini.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Laser alignment, *parallel offset*, *angular misalignment*, *thermal growth*, *axial float*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan tinggi rumah bantalan akibat pemuaian panas: $\Delta h = \alpha_{\text{Fe}}\,h\,\Delta T$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dudukan bantalan baja setinggi $h = 1{,}2\text{ m}$ ($\alpha = 11{,}5 \times 10^{-6}/\text{K}$) memanas dari $25^\circ\text{C}$ menjadi $75^\circ\text{C}$ ($\Delta T = 50\text{ K}$). Pertumbuhan tinggi vertikal dudukan adalah $\Delta h = 11{,}5 \times 10^{-6} \times 1.200 \times 50 = 0{,}69\text{ mm}$ yang harus dikompensasi saat penyelarasan dingin. <strong>Latihan:</strong> Hitung *thermal growth* vertikal dudukan setinggi $1{,}5\text{ m}$ untuk kenaikan suhu $\Delta T = 40\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Instruksi pengencangan baut pondasi lengkap mengikuti dokumen instalasi.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan mekanis-dinamis sebelum masuk ke sistem eksitasi pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyelaraskan poros turbin-generator hingga $0{,}00\text{ mm}$ pada suhu ruang dingin tanpa memperhitungkan *thermal growth* turbin.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Sistem Eksitasi (Exciter): DC, Brushless AC, dan Eksitasi Statis</h2></summary>
<p><strong>Catatan:</strong> Arsitektur suplai arus DC ke kumparan medan generator menurut klasifikasi IEEE 421.1-2021: tipe berputar (DC/AC brushless) dan statis (thyristor).</p>
  <details>
  <summary><h3>A. Klasifikasi Sistem Eksitasi menurut IEEE 421.1-2021</h3></summary>
  <p><strong>Catatan:</strong> Tiga keluarga besar sistem eksitasi: Tipe DC (komutator), Tipe AC (alternator eksiter + rectifier), dan Tipe ST (statis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan struktur daya dan respons dinamis sistem eksitasi tipe DC, AC, dan ST sesuai IEEE 421.1-2021 (Sumber: IEEE 421.1-2021).</p>
  <h4>Poin bahasan</h4><ul><li>**Tipe DC:** generator DC berputar yang dihubungkan melalui sikat dan slip ring (teknologi klasik).</li><li>**Tipe AC (Rotating):** alternator eksiter AC dengan penyearah diam atau berputar (*brushless*).</li><li>**Tipe ST (Static):** daya diambil langsung dari terminal generator lewat transformator eksitasi dan penyearah thyristor (*SCR bridge*).</li><li>Parameter kunci IEEE 421.1: *ceiling voltage*, *ceiling current*, dan *excitation system nominal response*.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IEEE 421.1-2021, Tipe DC, Tipe AC, Tipe ST, *ceiling voltage* ($V_{\text{ceil}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio tegangan puncak eksitasi (*ceiling voltage ratio*): $k_{\text{ceil}} = \frac{V_{\text{ceil}}}{V_{fn}}$, umumnya dirancang $1{,}6$–$2{,}5\times$ tegangan medan nominal berbeban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator memiliki tegangan eksitasi nominal berbeban penuh $V_{fn} = 320\text{ V}$ dan membutuhkan rasio *ceiling* $k_{\text{ceil}} = 2{,}0$ untuk mempercepat pemulihan tegangan saat gangguan. Sistem eksitasi harus mampu memasok tegangan puncak $V_{\text{ceil}} = 2{,}0 \times 320 = 640\text{ V}$. <strong>Latihan:</strong> Hitung $k_{\text{ceil}}$ jika $V_{fn} = 280\text{ V}$ dan $V_{\text{ceil}} = 616\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Desain algoritma PID/PSS pada AVR dibahas di rumpun kontrol sistem tenaga.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta pemilihan konstruksi eksiter pada subbab B–F.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua generator besar memakai *brushless exciter* tanpa memeriksa kebutuhan respons cepat (*field forcing*) sistem grid.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Eksiter AC Tanpa Sikat (Brushless Exciter)</h3></summary>
  <p><strong>Catatan:</strong> Alternator eksiter dengan kutub medan diam di stator dan jangkar AC berputar di poros yang sama dengan generator utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan aliran daya dari *Pilot Exciter* (PMG) menuju *Main Exciter*, *Rotating Rectifier*, dan medan utama (Sumber: IEEE 421.1-2021; Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Komponen terpadu di poros yang sama: PMG (*Permanent Magnet Generator*), stator/rotor eksiter utama, dan roda dioda (*rectifier wheel*).</li><li>Eliminasi penuh sikat karbon dan *slip ring* pada rotor utama → perawatan sangat rendah.</li><li>Frekuensi operasi eksiter AC sering dibuat lebih tinggi (mis. $100$–$250\text{ Hz}$) agar ukuran fisik kompak dan riak DC halus.</li><li>Keterbatasan: tidak dapat mengakses arus/tegangan medan utama secara langsung untuk *field discharge resistor* konvensional.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Brushless exciter, PMG (*Permanent Magnet Generator*), *inverted AC machine*, *rectifier wheel*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi keluaran jangkar eksiter AC berjumlah kutub $p_e$ pada kecepatan poros $n_s$: $f_e = \frac{p_e\,n_s}{120}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator 4 kutub ($n_s = 1.500\text{ rpm}$) memakai eksiter *brushless* 12 kutub ($p_e = 12$). Frekuensi tegangan AC yang masuk ke roda dioda putar adalah $f_e = \frac{12 \times 1.500}{120} = 150\text{ Hz}$ (tiga kali lipat frekuensi jaringan sehingga riak penyearah jauh lebih halus). <strong>Latihan:</strong> Hitung frekuensi jangkar eksiter AC 8 kutub yang terpasang pada poros generator 2 kutub ($3.000\text{ rpm}$).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan blok *transfer function* eksiter AC1A/AC7B tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Detail roda dioda putar dilanjutkan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membalik polaritas sambungan medan stator eksiter *brushless* saat perbaikan sehingga tegangan terminal gagal terbangun.</p>
  </details>
  <details>
  <summary><h3>C. Pilot Exciter (PMG) dan Kemandirian Daya Eksitasi</h3></summary>
  <p><strong>Catatan:</strong> Generator magnet permanen kecil sebagai sumber daya awal *black-start* yang tidak bergantung suplai luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan PMG berbanding *self-excited* saat gangguan hubung singkat dekat terminal generator (Sumber: IEEE 421.1-2021).</p>
  <h4>Poin bahasan</h4><ul><li>Konstruksi rotor magnet permanen (NdFeB atau SmCo/Alnico) pada ujung poros terluar.</li><li>Menjamin suplai daya AVR tetap penuh bahkan ketika tegangan terminal generator utama anjlok mendekati nol saat hubung singkat.</li><li>Memungkinkan start mandiri (*self-starting / black-start*) tanpa membutuhkan baterai besar.</li><li>Risiko demagnetisasi magnet permanen bila terkena panas berlebih atau hubung singkat berkepanjangan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>PMG, *permanent magnet* (NdFeB/SmCo), *self-excited*, *black-start*, *field forcing*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya keluaran PMG umumnya cukup kecil ($\sim 1$–$3\%$ dari daya eksitasi utama) karena hanya menyuplai medan stator eksiter AC.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Generator utama membutuhkan daya eksitasi DC sebesar $P_f = 450\text{ kW}$. Jika eksiter AC utama memiliki penguatan daya sekitar $20\times$ (daya medan eksiter $\sim 5\%$ daya keluarannya), maka daya minimum PMG adalah $450 / 20 = 22{,}5\text{ kW}$ (dengan margin desain biasanya dipilih sekitar $30\text{ kW}$). <strong>Latihan:</strong> Hitung kebutuhan daya PMG jika daya eksitasi utama $600\text{ kW}$ dan penguatan daya eksiter AC adalah $25\times$.</p>
  <h4>Batas Cakupan</h4><p>Rincian manufaktur magnet tanah jarang di luar cakupan kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber daya bagi *brushless exciter* Subbab 16.B.</p>
  <h4>Kesalahan umum</h4><p>Menyetel tegangan *self-excitation* tanpa PMG pada unit pembangkit terisolasi (*islanded*) yang rawan gagal bangun tegangan.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Eksitasi Statis (Static Excitation / ST1A)</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan transformator eksitasi dan jembatan penyearah thyristor (*controlled rectifier*) yang dihubungkan via *slip ring*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan keluaran DC jembatan thyristor tiga fasa dan sudut penyalaan $\alpha$ (Sumber: IEEE 421.1-2021; Kundur, 1994).</p>
  <h4>Poin bahasan</h4><ul><li>Keunggulan utama: respons sangat cepat (konstanta waktu hampir nol) sehingga ideal untuk stabilitas jaringan besar.</li><li>Kemampuan *negative field forcing* (inverter mode) untuk menurunkan tegangan dengan cepat saat terjadi *load rejection*.</li><li>Konstruksi *excitation transformer* (tipe kering *cast-resin*) yang menyadap daya langsung dari terminal generator.</li><li>Kebutuhan sistem *field flashing* (baterai DC) saat start awal karena tegangan terminal belum ada.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Static excitation, jembatan thyristor (SCR), sudut penyalaan ($\alpha$), *field flashing*, *negative forcing*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan DC rata-rata jembatan thyristor tiga fasa penuh (tanpa komutasi overlap): $V_{dc} = 1{,}35\,V_{LL,\text{sec}}\,\cos\alpha$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Transformator eksitasi memiliki tegangan sekunder *line-to-line* $V_{LL,\text{sec}} = 500\text{ V}$. Saat beban nominal dengan sudut penyalaan $\alpha = 60^\circ$ ($\cos 60^\circ = 0{,}50$), tegangan DC eksitasi adalah $V_{dc} = 1{,}35 \times 500 \times 0{,}50 = 337{,}5\text{ V}$. Saat gangguan ($\alpha \to 0^\circ$), tegangan langsung melompat hingga $675\text{ V}$ (*field forcing*). <strong>Latihan:</strong> Hitung $V_{dc}$ bila $V_{LL,\text{sec}} = 420\text{ V}$ pada $\alpha = 45^\circ$ dan $\alpha = 15^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian *snubber* dan logika pemicu thyristor dibahas di elektronika daya.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan *slip ring* dan sikat karbon pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan rangkaian *field flashing* saat desain eksitasi statis sehingga generator gagal membangun tegangan dari nol.</p>
  </details>
  <details>
  <summary><h3>E. Eksiter DC Konvensional dan Batas Komutasi</h3></summary>
  <p><strong>Catatan:</strong> Tinjauan singkat eksiter DC berputar pada pembangkit lama serta keterbatasannya pada unit daya besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas kecepatan komutasi dan perawatan sikat pada eksiter DC generasi lama (Sumber: IEEE 421.1-2021; Chapman, 2012).</p>
  <h4>Poin bahasan</h4><ul><li>Komutator segmen tembaga-mika yang cepat aus pada kecepatan putar tinggi ($3.000\text{ rpm}$).</li><li>Sering digerakkan lewat *reduction gearbox* untuk menurunkan kecepatan putar eksiter DC.</li><li>Perawatan berkala: debu karbon, *commutator sparking*, dan penyesuaian pegas sikat.</li><li>Tren retrofit: penggantian eksiter DC lama ke sistem eksitasi statis modern atau *brushless*.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>DC exciter, komutator, *reduction gearbox*, *commutation sparking*, retrofit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan daya eksitasi seiring ukuran generator: pada unit besar ($>100\text{ MVA}$), daya medan bisa melebihi $500$–$1.500\text{ kW}$ yang melampaui batas praktis satu komutator DC tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah generator tua $60\text{ MVA}$ membutuhkan eksitasi DC $300\text{ V}$, $800\text{ A}$ ($P_f = 240\text{ kW}$). Jika eksiter DC memiliki efisiensi $88\%$, daya mekanis yang diserap dari ujung poros adalah $240 / 0{,}88 = 272{,}7\text{ kW}$ (rugi panas $32{,}7\text{ kW}$ di sekitar komutator). <strong>Latihan:</strong> Hitung daya mekanis dan rugi panas eksiter DC jika $P_f = 180\text{ kW}$ dan efisiensi $90\%$.</p>
  <h4>Batas Cakupan</h4><p>Desain belitan jangkar DC lengkap dibahas pada rumpun Mesin Arus Searah.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding historis bagi eksiter *brushless* dan statis.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan eksiter DC langsung ke $3.000\text{ rpm}$ tanpa *gearbox* sehingga sikat cepat habis dan timbul *flashover* komutator.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Kebutuhan Daya Eksitasi dan Field Discharge</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi perbandingan keandalan, biaya perawatan, dan kemampuan pelepasan energi medan antar sistem eksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi yang diserap resistor pelepas medan (*field discharge resistor*) saat *field breaker trip* (Sumber: IEEE 421.1-2021; Kundur, 1994).</p>
  <h4>Poin bahasan</h4><ul><li>Tabel perbandingan objektif: respons dinamis (ST terbaik), perawatan sikat (AC *brushless* terbaik), kemudahan *crowbar/discharge* (ST dan DC terbaik).</li><li>Nilai resistansi *field discharge resistor* ($R_{\text{fd}}$) biasanya dipilih $3$–$5\times$ resistansi kumparan medan ($R_f$).</li><li>Kompromi pemilihan $R_{\text{fd}}$: terlalu besar → tegangan induktif puncak melampaui batas isolasi rotor; terlalu kecil → peluruhan fluks terlalu lambat saat gangguan dalam.</li><li>Peran *de-excitation* cepat pada sistem eksitasi statis (operasi inverter $\alpha \approx 135^\circ$–$150^\circ$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Field discharge resistor ($R_{\text{fd}}$), tegangan puncak ($V_{\text{peak}} = I_f R_{\text{fd}}$), *de-excitation*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan sesaat pada terminal medan saat sakelar terbuka: $V_{\text{peak}} = I_f\,R_{\text{fd}}$, dengan konstanta waktu peluruhan baru $\tau_{\text{fd}} = \frac{L_f}{R_f + R_{\text{fd}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kumparan medan ($L_f = 2{,}0\text{ H}$, $R_f = 0{,}25\,\Omega$) mengalirkan arus $I_f = 1.000\text{ A}$. Jika dipasang resistor pelepas $R_{\text{fd}} = 1{,}0\,\Omega$ ($4\,R_f$), maka tegangan puncak sesaat saat trip adalah $V_{\text{peak}} = 1.000 \times 1{,}0 = 1.000\text{ V}$ (aman untuk isolasi rotor) dan konstanta waktu peluruhan turun dari $8{,}0\text{ s}$ menjadi $2{,}0 / 1{,}25 = 1{,}6\text{ s}$. <strong>Latihan:</strong> Hitung $V_{\text{peak}}$ dan konstanta waktu peluruhan bila $R_{\text{fd}} = 1{,}25\,\Omega$, $L_f = 2{,}5\text{ H}$, $R_f = 0{,}25\,\Omega$, dan $I_f = 800\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi sakelar DC *field breaker* lengkap mengikuti manual proteksi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem eksitasi dengan proteksi *rectifier wheel* di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membuka sakelar medan pada kondisi *field forcing* tanpa resistor pelepas sehingga memicu tembus isolasi kumparan medan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Slip Ring, Sikat Karbon, Dioda Putar (Rotating Rectifier), dan Proteksi Overvoltage</h2></summary>
<p><strong>Catatan:</strong> Antarmuka mekanis-elektrik transfer daya DC ke rotor yang berputar: desain *collector ring*, kepadatan arus sikat, roda dioda putar, dan proteksi lonjakan.</p>
  <details>
  <summary><h3>A. Konstruksi Slip Ring (Collector Rings) dan Material Paduan</h3></summary>
  <p><strong>Catatan:</strong> Cincin baja tempa beralur heliks yang dipasang di luar bantalan NDE pada sistem eksitasi statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemilihan material, alur heliks permukaan, dan metode penyekatan *slip ring* (Sumber: Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Material umum: baja karbon-paduan atau baja tahan karat keras untuk ketahanan aus tinggi pada kecepatan keliling $50$–$80\text{ m/s}$.</li><li>Alur heliks (*spiral grooves*) di permukaan kontak untuk mencegah bantal udara (*air cushion*) dan mendistribusikan keausan sikat merata.</li><li>Tukar polaritas berkala (mis. tiap *overhaul*) karena cincin kutub negatif dan positif mengalami laju aus elektrokimia berbeda.</li><li>Pemasangan di dalam selubung terpisah (*collector enclosure*) agar debu karbon tidak mencemari isolasi stator.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Slip ring / *collector ring*, alur heliks, kecepatan keliling ($v_s$), polaritas keausan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan keliling permukaan *slip ring*: $v_s = \frac{\pi\,d_{\text{sr}}\,n_s}{60}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> *Slip ring* berdiameter $d_{\text{sr}} = 0{,}45\text{ m}$ dipasang pada rotor 2 kutub ($n_s = 3.000\text{ rpm}$). Kecepatan keliling kontak geser sikat karbon mencapai $v_s = \frac{\pi \times 0{,}45 \times 3.000}{60} = 70{,}7\text{ m/s}$ (sekitar $254\text{ km/jam}$!). <strong>Latihan:</strong> Hitung kecepatan keliling *slip ring* berdiameter $0{,}50\text{ m}$ pada putaran $1.500\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan filter udara debu karbon pada *collector box* dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi permukaan kontak bagi sikat karbon pada Subbab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan permukaan *slip ring* licin tanpa alur heliks pada putaran 3.000 rpm sehingga sikat terangkat akibat bantalan udara.</p>
  </details>
  <details>
  <summary><h3>B. Sikat Karbon (Carbon Brushes), Pemegang Sikat, dan Rapat Arus</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan grade sikat elektro-grafit, tekanan pegas, dan perhitungan jumlah sikat paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah sikat karbon yang diperlukan per polaritas dan rugi gesek mekanisnya (Sumber: Klempner & Kerszenbaum, 2017; IEC 60136).</p>
  <h4>Poin bahasan</h4><ul><li>Sikat elektro-grafit murni beresistansi rendah dengan koefisien gesek kecil ($\mu \approx 0{,}15$–$0{,}25$).</li><li>Rapat arus desain tipikal pada sikat elektro-grafit: $J_b \approx 8$–$12\text{ A/cm}^2$ (tidak boleh terlalu rendah karena menyebabkan *dusting* dan tidak boleh terlalu tinggi karena *overheating*).</li><li>Tekanan pegas pemegang sikat konstan (*constant-force spring*) sekitar $18$–$25\text{ kPa}$ ($0{,}18$–$0{,}25\text{ kgf/cm}^2$).</li><li>Rugi tegangan jatuh kontak gabungan kedua kutub (*positive + negative brush drop*): $\Delta V_b \approx 2{,}0\text{ V}$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sikat elektro-grafit, rapat arus sikat ($J_b$, $\text{A/cm}^2$), tegangan jatuh sikat ($\Delta V_b$), *brush dusting*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah sikat minimum per kutub: $N_b = \frac{I_f}{J_b \cdot A_b}$, dan rugi listrik total kedua kutub: $P_{\text{elec,b}} = \Delta V_b \cdot I_f$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Arus eksitasi nominal adalah $I_f = 2.400\text{ A}$. Jika tiap sikat karbon memiliki luas kontak $A_b = 32\text{ mm} \times 40\text{ mm} = 12{,}8\text{ cm}^2$ dengan rapat arus desain $J_b = 10\text{ A/cm}^2$, maka kapasitas satu sikat adalah $128\text{ A}$. Jumlah sikat minimum per kutub adalah $2.400 / 128 = 18{,}75 \to 20$ sikat (dibagi merata keliling cincin). Rugi listrik kontak kedua kutub $\approx 2{,}0 \times 2.400 = 4{,}8\text{ kW}$. <strong>Latihan:</strong> Hitung jumlah sikat minimum per kutub untuk $I_f = 1.600\text{ A}$, luas sikat $10\text{ cm}^2$, dan $J_b = 10\text{ A/cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Jadwal penggantian sikat mengikuti jam operasi pembangkit.</p>
  <h4>Keterkaitan</h4><p>Bekerja berpasangan dengan *slip ring* Subbab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Melepas terlalu banyak sikat saat perawatan (*running short*) tanpa menyadari lonjakan rapat arus pada sikat tersisa.</p>
  </details>
  <details>
  <summary><h3>C. Roda Dioda Putar (Rotating Rectifier Wheel) dan Gaya Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Pemasangan dioda daya, *heatsink* berputar, dan sekering cepat (*fast-acting fuse*) pada eksiter *brushless*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban gaya sentrifugal pada komponen dioda putar dan memahami topologi jembatan 3 fasa *N+1* (Sumber: IEEE 421.1-2021; Boldea, 2016).</p>
  <h4>Poin bahasan</h4><ul><li>Susunan jembatan penyearah tiga fasa gelombang penuh (*6-pulse bridge*) dengan beberapa dioda paralel per lengan untuk redundansi.</li><li>Orientasi pemasangan dioda terhadap sumbu poros: mencegah tekanan sentrifugal menarik lepas kawat internal semikonduktor (*stud-mount / disc-type*).</li><li>Sekering berkecepatan tinggi (*HRC rotating fuse*) untuk mengisolasi satu dioda yang gagal hubung singkat (*shorted diode*).</li><li>Konfigurasi redundansi $N+1$: generator tetap dapat beroperasi penuh bila satu dioda putus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rotating rectifier wheel, jembatan 3 fasa paralel, sekering cepat, redundansi $N+1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Percepatan sentrifugal pada radius pemasangan dioda $r_d$: $a_c = \omega_m^2\,r_d$, sehingga gaya pada satu paket dioda bermassa $m_d$ adalah $F_d = m_d\,r_d\,\omega_m^2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Satu unit dioda *disc-type* beserta *heatsink* bermassa $m_d = 0{,}25\text{ kg}$ dipasang pada radius $r_d = 0{,}30\text{ m}$ roda eksiter generator 4 kutub ($1.500\text{ rpm}$, $\omega_m = 157{,}08\text{ rad/s}$). Gaya sentrifugal yang menekan dudukan dioda adalah $F_d = 0{,}25 \times 0{,}30 \times (157{,}08)^2 \approx 1.850{,}6\text{ N}$ (sekitar $189\text{ kgf}$!). <strong>Latihan:</strong> Hitung gaya sentrifugal paket dioda bermassa $0{,}20\text{ kg}$ pada radius $0{,}25\text{ m}$ di putaran $3.000\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Karakteristik semikonduktor silikon dioda daya dibahas di Elektronika Daya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan eksiter *brushless* pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda dengan orientasi baut/kaki yang tidak dirancang untuk percepatan sentrifugal ratusan hingga ribuan $g$.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Tegangan Lebih Rotor (Crowbar / Surge Suppressor / Varistor)</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme pengaman isolasi kumparan medan dan dioda putar terhadap lonjakan tegangan balik (*reverse overvoltage*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran *varistor* (MOV), *RC snubber*, dan *crowbar* pada roda dioda putar (Sumber: IEEE 421.1-2021).</p>
  <h4>Poin bahasan</h4><ul><li>Sumber lonjakan tegangan balik pada rotor: hubung singkat terminal generator (*slipping pole*), sinkronisasi salah fasa, atau *commutation notch*.</li><li>Pemasangan *metal-oxide varistor* (MOV) atau rangkaian *thyristor crowbar* berputar yang terhubung paralel di sisi DC roda dioda.</li><li>Rangkaian *RC snubber* paralel pada tiap dioda untuk meredam transien penyakelaran (*reverse recovery*).</li><li>Batas tegangan balik puncak berulang (*PIV / $V_{\text{RRM}}$*) dioda umumnya dipilih $\ge 2{,}5$–$3{,}0\times$ tegangan puncak jangkar eksiter.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>MOV / varistor, *crowbar circuit*, *RC snubber*, *Peak Inverse Voltage* (PIV / $V_{\text{RRM}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rating tegangan balik minimum dioda: $V_{\text{RRM}} \ge k_s \cdot \sqrt{2}\,V_{LL,\text{exc}}$, dengan faktor keamanan $k_s \approx 2{,}5$–$3{,}0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika tegangan keluaran *line-to-line* nominal jangkar eksiter AC adalah $V_{LL,\text{exc}} = 300\text{ V}$, tegangan puncaknya adalah $\sqrt{2} \times 300 = 424{,}3\text{ V}$. Dengan faktor keamanan $k_s = 2{,}8$, dioda putar harus memiliki rating tegangan balik minimum $V_{\text{RRM}} \ge 2{,}8 \times 424{,}3 \approx 1.188\text{ V}$ (dipilih standar komersial $1.600\text{ V}$ atau $1.800\text{ V}$). <strong>Latihan:</strong> Hitung $V_{\text{RRM}}$ minimum bila $V_{LL,\text{exc}} = 400\text{ V}$ dan $k_s = 3{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Setelan relai deteksi gangguan tanah rotor (*64R / 64F*) dibahas di rumpun proteksi.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan *rotating rectifier* Subbab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai dioda dengan margin $V_{\text{RRM}}$ tipis ($<1{,}5\times$) sehingga langsung jebol saat terjadi *loss of synchronism*.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Dioda Putus dan Deteksi Gangguan Tanah Rotor</h3></summary>
  <p><strong>Catatan:</strong> Metode *non-contact* untuk mengetahui kesehatan dioda putar dan tahanan isolasi rotor saat mesin berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip deteksi harmonisa riak arus eksiter untuk mengidentifikasi *open/shorted rotating diode* (Sumber: IEEE 421.1-2021; IEEE Std 115-2019).</p>
  <h4>Poin bahasan</h4><ul><li>Saat satu dioda putar putus (*open diode*), muncul harmonisa riak tak seimbang pada arus medan stator eksiter.</li><li>Sensor *pickup coil* magnetik di dekat roda dioda dapat membaca anomali pulsa setiap putaran poros.</li><li>Uji *stroboscope* inspeksi visual saat mesin berputar (untuk unit lama dengan jendela inspeksi).</li><li>Deteksi gangguan tanah rotor (*brushless rotor earth fault*) melalui *slip ring* uji sementara atau telemetri nirkabel modern.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diode failure monitor, *ripple detection*, *pickup coil*, *telemetri rotor*, gangguan tanah rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jembatan 6-pulsa normal berfrekuensi $f_e$, frekuensi riak DC dominan adalah $6\,f_e$. Bila 1 dioda putus, muncul komponen riak asimetris kuat pada frekuensi dasar $1\,f_e$ dan $2\,f_e$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada eksiter AC 12 kutub ($1.500\text{ rpm}$, $f_e = 150\text{ Hz}$), frekuensi riak normal dioda sehat adalah $6 \times 150 = 900\text{ Hz}$. Jika satu dioda putus, sensor pemantau akan mendeteksi lonjakan harmonisa tidak normal pada $150\text{ Hz}$ ($1\,f_e$). <strong>Latihan:</strong> Tentukan frekuensi riak normal ($6\,f_e$) dan frekuensi anomali utama ($1\,f_e$) untuk eksiter AC 8 kutub pada putaran $3.000\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Detail telemetri RF nirkabel berada di luar cakupan konstruksi mekanis.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan eksitasi sebelum masuk ke pengujian akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan generator dengan satu dioda putus bertahun-tahun tanpa menjadwalkan penggantian hingga memicu kegagalan beruntun.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Pengujian Mekanis-Elektrik Konstruksi, Inspeksi PD, dan Komisioning Pabrik (FAT)</h2></summary>
<p><strong>Catatan:</strong> Verifikasi mutu akhir konstruksi rotor dan stator sebelum dikirim atau dioperasikan: uji dielektrik, uji inti, uji tanpa beban/hubung singkat, *overspeed*, dan *checklist* akhir.</p>
  <details>
  <summary><h3>A. Pengujian Tahanan Isolasi (IR/PI) dan Tegangan Tinggi (Hi-Pot AC/DC)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi integritas isolasi *groundwall* stator dan kumparan medan rotor terhadap tegangan uji pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan uji *power-frequency withstand* (Hi-Pot AC) belitan stator baru menurut IEC 60034-1 (Sumber: IEC 60034-1:2022; IEEE Std 43-2013).</p>
  <h4>Poin bahasan</h4><ul><li>Uji *Megger* ($IR$ dan $PI$) wajib lulus terlebih dahulu sebelum uji tegangan tinggi (*Hi-Pot*).</li><li>Rumus tegangan uji *withstand* AC frekuensi daya pabrik untuk belitan stator baru: $V_{\text{test,AC}} = 2\,U_n + 1\text{ kV}$ (durasi 1 menit).</li><li>Batas kenaikan arus bocor selama uji *step-voltage* DC untuk pemeliharaan lapangan.</li><li>Pengujian tegangan uji terpisah untuk belitan medan rotor (umumnya $10\,U_{fn}$ minimum $1.500\text{ V}$, maksimum $3.500$–$5.000\text{ V}$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hi-Pot AC, $2U_n + 1\text{ kV}$, *step-voltage*, *insulation resistance* ($IR$), *polarization index* ($PI$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$V_{\text{test,AC (stator baru)}} = 2\,U_n + 1\text{ kV} \quad (\text{rms, 50/60 Hz, 1 menit})$$</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk generator sinkron baru bertegangan nominal $U_n = 13{,}8\text{ kV}$, tegangan uji Hi-Pot AC pabrik selama 1 menit adalah $V_{\text{test}} = (2 \times 13{,}8) + 1 = 28{,}6\text{ kV}$ (rms). Untuk uji ulang pemeliharaan lapangan (*maintenance test*), biasanya diturunkan menjadi $65\%$–$75\%$ nilai uji baru ($\approx 18{,}6$–$21{,}5\text{ kV}$). <strong>Latihan:</strong> Hitung tegangan uji Hi-Pot AC pabrik untuk generator baru $11\text{ kV}$ dan $20\text{ kV}$.</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan *high-voltage testing* dan *grounding stick* wajib mengikuti standar K3 kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan desain isolasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji Hi-Pot AC sebesar $2U_n + 1\text{ kV}$ penuh pada belitan stator tua berusia 20 tahun tanpa mempertimbangkan risiko kerusakan prematur.</p>
  </details>
  <details>
  <summary><h3>B. Uji Rugi Inti Stator (Core Loss / Ring Flux Test) dan EL-CID</h3></summary>
  <p><strong>Catatan:</strong> Deteksi titik panas akibat hubung singkat antar-laminasi stator setelah proses penumpukan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan prinsip uji fluks cincin penuh (*rated flux core loop test*) dan uji arus rendah *EL-CID* (Sumber: IEEE Std 115-2019; Klempner & Kerszenbaum, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Uji *ring flux*: melilit kabel besar mengitari kuk stator dan mengalirkan arus AC agar fluks mencapai $100\%$ nominal, lalu dipindai kamera termografik (*IR camera*).</li><li>Kriteria keberterimaan termal *ring flux*: tidak ada *hot-spot* lokal lebih dari $5$–$10\text{ K}$ di atas suhu rata-rata inti.</li><li>Uji *EL-CID* (*Electromagnetic Core Imperfection Detector*): beroperasi hanya pada $4\%$ fluks nominal, aman dan tidak perlu melepas batang stator saat pemeliharaan.</li><li>Uji ketat laminasi (*knife test*) secara acak di seluruh gigi untuk memastikan tidak ada *loose core*.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Core loop test, *EL-CID*, *hot-spot*, kamera termal IR, *knife test*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Menghitung kira-kira jumlah lilitan kabel pembangkit fluks untuk uji *ring flux*: $V_{\text{exc}} = 4{,}44\,f\,N_{\text{loop}}\,B_y\,A_y$, dengan $A_y = h_y \cdot L_{\text{Fe}}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kuk belakang stator memiliki luas penampang besi efektif $A_y = 0{,}25\text{ m}^2$ dan diuji pada fluks target $B_y = 1{,}4\text{ T}$ pada $50\text{ Hz}$. Tegangan induksi per lilitan adalah $V_{\text{turn}} = 4{,}44 \times 50 \times 1{,}4 \times 0{,}25 = 77{,}7\text{ V/lilit}$. Jika menggunakan $N_{\text{loop}} = 8$ lilitan kabel, tegangan suplai yang diperlukan kira-kira $8 \times 77{,}7 \approx 621{,}6\text{ V}$. <strong>Latihan:</strong> Hitung tegangan per lilitan dan tegangan suplai untuk $A_y = 0{,}18\text{ m}^2$, $B_y = 1{,}3\text{ T}$, $50\text{ Hz}$, dan $N_{\text{loop}} = 6$ lilitan.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi instrumen *Chattock coil* EL-CID berada di rumpun pengujian.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi kualitas penumpukan inti Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji *knife test* dan *EL-CID* sebelum memasukkan batang stator baru sehingga cacat inti tersembunyi di balik belitan.</p>
  </details>
  <details>
  <summary><h3>C. Uji Partial Discharge (Off-Line & On-Line) serta Tan Delta</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi kondisi dielektrik *void*, *slot discharge*, dan kontaminasi permukaan belitan stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan hasil uji *tan delta*, *tip-up*, dan *partial discharge* sesuai IEC 60034-27 (Sumber: IEC 60034-27-1:2017; IEC 60034-27-3:2015).</p>
  <h4>Poin bahasan</h4><ul><li>Uji *tan delta* ($\Delta\tan\delta$) pada tegangan bertahap ($0{,}2, 0{,}4, 0{,}6, 0{,}8, 1{,}0\,U_n$).</li><li>Uji *off-line PD* (IEC 60034-27-1): mengukur *PD inception voltage* (PDIV), *PD extinction voltage* (PDEV), dan muatan tampak ($Q_m$, pC/nC).</li><li>Pencatatan *baseline* sidik jari PRPD saat generator baru (FAT) untuk dibandingkan selama masa pakai.</li><li>Uji *bump test* pada keranjang *end-winding* untuk memastikan frekuensi alami jauh dari $100/120\text{ Hz}$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tan delta, *tip-up*, PDIV, PDEV, muatan tampak ($Q_m$, pC), *bump test*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat tipikal bebas resonansi *end-winding* dari *bump test*: hindari pita $\pm 10\%$–$15\%$ di sekitar $2f$ (yakni hindari $85$–$115\text{ Hz}$ untuk mesin 50 Hz).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Hasil *bump test* pada keranjang *end-winding* generator 50 Hz mencatat frekuensi alami dominan pada $f_n = 128\text{ Hz}$. Margin pemisahan terhadap frekuensi gaya magnetik $2f = 100\text{ Hz}$ adalah $\frac{128 - 100}{100} \times 100\% = +28\%$ (lulus aman di luar pita terlarang $\pm 15\%$). <strong>Latihan:</strong> Evaluasi apakah frekuensi alami *end-winding* $112\text{ Hz}$ aman untuk generator 60 Hz ($2f = 120\text{ Hz}$) dengan batas margin $\pm 15\%$.</p>
  <h4>Batas Cakupan</h4><p>Peralatan uji injeksi PD dibahas di rumpun Instrumentasi Pengukuran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi konstruksi isolasi Bab 12 dan *bracing* Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tidak merekam *baseline* PD *off-line* dan *bump test* saat pabrikasi sehingga tidak ada pembanding saat *overhaul*.</p>
  </details>
  <details>
  <summary><h3>D. Uji Karakteristik Tanpa Beban (OCC), Hubung Singkat (SCC), dan Overspeed</h3></summary>
  <p><strong>Catatan:</strong> Pengujian putar wajib pabrik (IEEE Std 115) untuk memvalidasi desain magnetik dan kekuatan mekanis rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan dan parameter keluaran dari uji OCC, SCC, *heat-run*, dan *overspeed* (Sumber: IEEE Std 115-2019; IEC 60034-3:2020).</p>
  <h4>Poin bahasan</h4><ul><li>*Open-Circuit Characteristic* (OCC): mengukur kurva saturasi tegangan terminal vs arus medan pada putaran nominal tanpa beban.</li><li>*Short-Circuit Characteristic* (SCC): mengukur arus stator vs arus medan saat terminal dihubung singkat tiga fasa (garis lurus).</li><li>Penentuan langsung nilai SCR, $X_d$, dan pemisahan rugi mekanis/gesek (*friction & windage*) serta rugi inti.</li><li>Uji *overspeed* mekanis (120% selama 2 menit untuk turbo; hingga 180–200% untuk hidro sesuai IEC/IEEE) diikuti inspeksi getaran ulang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>OCC, SCC, *heat-run*, *overspeed test*, *friction & windage loss*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari grafik OCC dan SCC yang diukur, reaktansi sinkron tak jenuh diperoleh dari: $X_{d,\text{unsat}} = \frac{V_{nl,\text{air-gap}}}{\sqrt{3}\,I_{sc}}$ pada nilai arus medan $I_f$ yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada arus medan uji $I_f = 200\text{ A}$, garis celah udara kurva OCC menunjukkan tegangan line-to-line $V_{nl} = 10{,}4\text{ kV}$ ($V_{ph} = 6.004\text{ V}$) dan kurva SCC menghasilkan arus hubung singkat $I_{sc} = 1.500\text{ A}$. Reaktansi sinkron tak jenuh per fasa adalah $X_{d,\text{unsat}} = 6.004 / 1.500 \approx 4{,}00\,\Omega$. <strong>Latihan:</strong> Hitung $X_{d,\text{unsat}}$ (dalam Ohm) bila pada $I_f = 250\text{ A}$, $V_{nl} = 12{,}0\text{ kV}$ dan $I_{sc} = 1.800\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Pengujian respons transien *load rejection* penuh di lokasi PLTU/PLTA tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi perhitungan SCR dan $X_d$ dari Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji *overspeed* tanpa pengawasan getaran *on-line* dan tanpa memeriksa ulang *runout* poros setelah pengujian.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Akhir Konstruksi (Mechanical-Electrical FAT Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Rekapitulasi gerbang verifikasi akhir sebelum generator dinyatakan lulus pabrikasi dan siap dikemas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun *checklist* kelulusan terintegrasi yang mencakup rotor, stator, isolasi, celah udara, bantalan, getaran, dan eksitasi (Sumber: IEC 60034-1:2022; IEC 60034-3:2020; IEEE C50.12-2025).</p>
  <h4>Poin bahasan</h4><ul><li>Pemeriksaan dokumen NDT: UT baja tempa poros rotor, PT *retaining ring* 18Mn18Cr, dan uji *brazing* sambungan *jumper/bar*.</li><li>Pemeriksaan inti stator: uji *EL-CID* / *ring flux*, *knife test*, dan verifikasi isolasi *through-bolt*.</li><li>Pemeriksaan belitan: tahanan DC tiap fasa seimbang ($\le 1$–$2\%$ deviasi), IR/PI, Hi-Pot, *tan delta*, PD baseline, dan *bump test*.</li><li>Pemeriksaan mekanis-putar: celah udara 4–8 kuadran ($\le 5\%$ deviasi), isolasi bantalan NDE, *balancing* G2.5, getaran ISO 20816, dan *overspeed*.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>FAT (*Factory Acceptance Test*), NDT, keseimbangan resistansi fasa, *sign-off sheet*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Deviasi keseimbangan resistansi fasa stator: $\delta_R = \frac{R_{\text{max}} - R_{\text{min}}}{R_{\text{avg}}} \times 100\%$ (umumnya $\le 1\%$–$2\%$ pada suhu referensi sama).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pengukuran resistansi DC belitan stator pada suhu $25^\circ\text{C}$ menghasilkan $R_U = 12{,}42\text{ m}\Omega$, $R_V = 12{,}38\text{ m}\Omega$, dan $R_W = 12{,}46\text{ m}\Omega$ ($R_{\text{avg}} = 12{,}42\text{ m}\Omega$). Deviasi maksimumnya adalah $\frac{12{,}46 - 12{,}38}{12{,}42} \times 100\% = 0{,}64\%$ (lulus kriteria keseimbangan $\le 1\%$). <strong>Latihan:</strong> Hitung deviasi persentase keseimbangan resistansi fasa jika $R = [15{,}00,\;15{,}18,\;15{,}06]\text{ m}\Omega$ dan evaluasi statusnya terhadap batas $1\%$.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengemasan tahan lembap (*nitrogen purge / desiccant*) hanya disebut sebagai penutup logistik.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh verifikasi teknis dari Bab 1 hingga Bab 17 sebelum serah terima ke tahap pendinginan (Buku 12) dan operasi pembangkit.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani *FAT release* sementara deviasi resistansi fasa stator $> 2\%$ atau isolasi bantalan NDE belum diverifikasi bebas hubung singkat.</p>
  </details>
</details>

<section id="daftar-pustaka">
<h2>Daftar Pustaka</h2>
<ul>
  <li>IEC — <em>IEC 60034-1:2022</em>: Rotating electrical machines — Part 1: Rating and performance.</li>
  <li>IEC — <em>IEC 60034-2-1</em>: Rotating electrical machines — Part 2-1: Standard methods for determining losses and efficiency from tests.</li>
  <li>IEC — <em>IEC 60034-3:2020 (Ed. 7.0)</em>: Rotating electrical machines — Part 3: Specific requirements for synchronous generators driven by steam turbines or combustion gas turbines and for synchronous compensators.</li>
  <li>IEC — <em>IEC 60034-5:2020</em>: Rotating electrical machines — Part 5: Degrees of protection provided by the integral design of rotating electrical machines (IP code).</li>
  <li>IEC — <em>IEC 60034-7:2020</em>: Rotating electrical machines — Part 7: Classification of types of construction, mounting arrangements and terminal box position (IM Code).</li>
  <li>IEC — <em>IEC 60034-14:2026</em>: Rotating electrical machines — Part 14: Mechanical vibration of certain machines with shaft heights 56 mm and higher.</li>
  <li>IEC — <em>IEC 60034-18-31:2012</em>: Rotating electrical machines — Part 18-31: Functional evaluation of insulation systems — Test procedures for form-wound windings.</li>
  <li>IEC — <em>IEC 60034-18-32:2022</em>: Rotating electrical machines — Part 18-32: Functional evaluation of insulation systems — Test procedures for form-wound windings — Electrical evaluation.</li>
  <li>IEC — <em>IEC 60034-27-1:2017</em>: Rotating electrical machines — Part 27-1: Off-line partial discharge measurements on the winding insulation.</li>
  <li>IEC — <em>IEC 60034-27-2:2023 (Ed. 1.0)</em>: Rotating electrical machines — Part 27-2: On-line partial discharge measurements on the stator winding insulation.</li>
  <li>IEC — <em>IEC 60034-27-3:2015</em>: Rotating electrical machines — Part 27-3: Dielectric dissipation factor measurement on stator winding insulation of rotating electrical machines.</li>
  <li>IEC — <em>IEC 60136</em>: Dimensions of brushes and brush-holders for electrical machinery.</li>
  <li>IEC — <em>IEC 60404-8</em>: Magnetic materials — Part 8: Specifications for individual materials.</li>
  <li>IEEE — <em>IEEE Std C50.12-2025</em>: IEEE Standard for Salient-Pole 50 Hz and 60 Hz Synchronous Generators and Generator/Motors for Hydraulic Turbine Applications Rated 5 MVA and Above.</li>
  <li>IEEE — <em>IEEE Std C50.13-2014</em>: IEEE Standard for Cylindrical-Rotor 50 Hz and 60 Hz Synchronous Generators Rated 10 MVA and Above (referensi historis; inactive-reserved sejak 2025).</li>
  <li>IEEE — <em>IEEE Std 43-2013</em>: IEEE Recommended Practice for Testing Insulation Resistance of Electric Machinery.</li>
  <li>IEEE — <em>IEEE Std 115-2019</em>: IEEE Guide for Test Procedures for Synchronous Machines.</li>
  <li>IEEE — <em>IEEE Std 421.1-2021</em>: IEEE Standard Definitions for Excitation Systems for Synchronous Machines.</li>
  <li>ISO — <em>ISO 20816-2</em>: Mechanical vibration — Measurement and evaluation of machine vibration — Part 2: Land-based gas turbines, steam turbines and generators in excess of 40 MW.</li>
  <li>ISO — <em>ISO 21940-11:2016</em>: Mechanical vibration — Rotor balancing — Part 11: Procedures and tolerances for rotors with rigid behaviour.</li>
  <li>Boldea, I. (2016). <em>Synchronous Generators</em> (2nd ed.). CRC Press.</li>
  <li>Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (5th ed.). McGraw-Hill.</li>
  <li>Fitzgerald, A. E., Kingsley, C., &amp; Umans, S. D. (2014). <em>Electric Machinery</em> (7th ed.). McGraw-Hill.</li>
  <li>Grainger, J. J., &amp; Stevenson, W. D. (1994). <em>Power System Analysis</em>. McGraw-Hill.</li>
  <li>Klempner, G., &amp; Kerszenbaum, I. (2017). <em>Handbook of Large Turbo-Generator Operation and Maintenance</em> (3rd ed.). Wiley-IEEE Press.</li>
  <li>Kundur, P. (1994). <em>Power System Stability and Control</em>. McGraw-Hill.</li>
  <li>Pyrhönen, J., Jokinen, T., &amp; Hrabovcová, V. (2014). <em>Design of Rotating Electrical Machines</em> (2nd ed.). Wiley.</li>
  <li>Stone, G. C., Culbert, I., Boulter, E. A., &amp; Dhirani, H. (2014). <em>Electrical Insulation for Rotating Machines</em> (2nd ed.). Wiley-IEEE Press.</li>
</ul>
</section>
