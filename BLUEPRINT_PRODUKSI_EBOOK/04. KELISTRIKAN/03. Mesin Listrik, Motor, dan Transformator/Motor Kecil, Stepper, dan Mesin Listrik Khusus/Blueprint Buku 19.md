<h1>Brushless DC (BLDC) Motor: Komutasi Elektronik</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> BLDC principle; Hall effect sensors; electronic commutation (ESC); trapezoidal vs sinusoidal drive; aplikasi drone; EV; hard disk; efisiensi lebih dari 85%. TIDAK membahas PMSM (belum dialokasikan — kandidat buku baru).</p>

<details>
<summary><h2>Bab 1: Pengantar Motor Brushless DC (BLDC) dan Evolusi Komutasi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan arsitektur dasar BLDC, alasan penghapusan sikat mekanis, serta batas cakupan Buku 19 terhadap motor tetangga.</p>
  <details>
  <summary><h3>A. Dari Motor DC Bersikat ke Komutasi Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peralihan fungsi komutator mekanis menuju sakelar semikonduktor tiga fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kehilangan mekanis sikat-komutator pada motor PMDC terhadap komutasi inverter semikonduktor BLDC.</p>
  <h4>Poin bahasan</h4><p>Eliminasi gesekan sikat dan percikan busur listrik [S5]; umur layanan 20.000 jam ke atas dibandingkan 1.000–5.000 jam motor bersikat [S5]; perpindahan rugi tembaga ke stator yang mudah didinginkan [S5]; ketergantungan mutlak pada pengendali elektronik (ESC) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>BLDC = Brushless Direct Current; ESC = Electronic Speed Controller; MTBF = Mean Time Between Failures (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peningkatan umur layanan relatif = L_BLDC / L_BDC; perbandingan efisiensi tipikal motor-saja η_BLDC (85–95%) vs η_BDC (70–85%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor PMDC berumur 3.000 jam pada kipas server 24/7 harus diganti setiap 125 hari (3.000/24), sedangkan BLDC 25.000 jam bertahan 1.042 hari (rasio 8,33×). Latihan: Hitung jumlah penggantian motor PMDC 2.500 jam dibandingkan BLDC 20.000 jam selama operasi 5 tahun (43.800 jam).</p>
  <h4>Batas Cakupan</h4><p>Hanya perbandingan konseptual dan umur pakai; rangkaian H-bridge detail dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Jembatan transisi dari Buku 15 (PMDC) dan Buku 16 (Stepper) menuju arsitektur BLDC.</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor BLDC dapat berputar hanya dengan menghubungkan dua kabel langsung ke baterai DC.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Stator, Rotor Magnet Permanen, dan Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur inti laminasi stator, lilitan tiga fasa, serta magnet rotor NdFeB atau ferit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi fungsi tiap komponen mekanis dan magnetik BLDC beserta pengaruhnya terhadap kerapatan torsi.</p>
  <h4>Poin bahasan</h4><p>Inti stator baja silikon laminasi 0,2–0,35 mm untuk menekan arus eddy [S4]; susunan belitan tiga fasa U–V–W [S1]; magnet rotor permanen NdFeB (N35–N52) dan ferit [S5]; pengaruh celah udara terhadap fluks dan torsi cogging [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>B_g = kerapatan fluks celah udara (T); p = jumlah pasangan kutub rotor; δ = panjang celah udara (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi listrik f_e = (p · n) / 60 Hz dengan n dalam rpm; prosedur inspeksi visual: hitung jumlah slot stator (N_s) dan magnet rotor (2p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor drone 14 kutub (p = 7) berputar pada 9.000 rpm menghasilkan f_e = (7 × 9.000) / 60 = 1.050 Hz. Latihan: Tentukan frekuensi listrik motor BLDC sepeda listrik 46 kutub (p = 23) pada kecepatan roda 300 rpm (hasil: 115 Hz).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain FEA magnetik 3D atau proses manufaktur laminasi stator.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemetaan sensor Hall pada Bab 5 dan belitan bintang/delta pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah kutub (2p) dengan jumlah pasangan kutub (p) saat menghitung frekuensi listrik.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Inrunner vs Outrunner</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan letak rotor di dalam (inrunner) terhadap rotor di luar stator (outrunner) beserta implikasi inersia dan torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tipe inrunner atau outrunner sesuai target kecepatan, torsi, dan ruang pemasangan.</p>
  <h4>Poin bahasan</h4><p>Inrunner berdiameter rotor kecil, inersia rendah, ideal untuk rpm tinggi (di atas 15.000 rpm) [S5]; outrunner memiliki jari-jari magnet lebih besar sehingga lengan torsi lebih panjang tanpa girboks [S5]; pembuangan panas stator lebih cepat pada inrunner karena menempel pada rangka luar [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>J = momen inersia rotor (kg·m²); r_g = jari-jari celah udara (m); T = F · r_g (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio torsi geometris T_out / T_in ≈ (r_out / r_in)² untuk panjang aksial dan rapat gaya tangensial sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika outrunner memiliki r_g = 22 mm dan inrunner r_g = 11 mm pada panjang tumpukan sama, potensi torsi outrunner secara geometris (22/11)² = 4,0× lebih besar. Latihan: Evaluasi apakah spindle CNC 24.000 rpm lebih cocok memakai inrunner atau outrunner beserta alasan inersianya.</p>
  <h4>Batas Cakupan</h4><p>Hanya perbandingan topologi mekanis; perhitungan baling-baling drone dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemilihan rangka motor pada studi kasus hard disk (Bab 18) dan drone (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memasang motor outrunner tanpa jarak bebas di dalam selubung tertutup sehingga casing luar bergesekan.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Efisiensi dan Batas Kerja Standar IEC</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kinerja BLDC dengan klasifikasi efisiensi IEC TS 60034-30-2 dan kelas isolasi IEC 60034-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan efisiensi motor saja terhadap efisiensi sistem inverter+motor dan kelas isolasi termal.</p>
  <h4>Poin bahasan</h4><p>Efisiensi puncak BLDC tipikal 85–95% terjadi pada sekitar 70–80% torsi rating [S5]; standar efisiensi kecepatan variabel IEC TS 60034-30-2 [S4]; batas suhu kelas isolasi B (130 °C), F (155 °C), dan H (180 °C) menurut IEC 60034-1 [S4]; rugi inverter tambahan 3–8% [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>η_motor = P_out / P_in; η_sys = η_motor × η_inv; Kelas B/F/H = batas suhu belitan maksimum (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi efisiensi total: ukur P_dc = V_bus · I_bus dari catu daya dan P_mech = T · ω di poros, lalu hitung η_sys = P_mech / P_dc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika motor BLDC memiliki η_motor = 91% dan ESC memiliki η_inv = 95%, efisiensi sistem menjadi η_sys = 0,91 × 0,95 = 0,8645 (86,45%). Latihan: Motor berdaya poros 1.200 W menarik 1.410 W dari baterai; hitung η_sys dan total rugi daya (hasil: 85,11%, 210 W).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian kalorimetrik laboratorium terakreditasi IEC 60034-2-1.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan verifikasi target efisiensi di atas 85% pada Bab 14 dan studi kasus EV Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengutip efisiensi katalog motor 94% sebagai efisiensi sistem total tanpa memasukkan rugi ESC.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 19 terhadap Motor Stepper dan PMSM</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan demarkasi tegas agar materi Buku 19 tidak bertabrakan dengan Buku 16, 17, 18, dan kandidat PMSM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan BLDC bermodel GGL balik trapesium dari PMSM bermodel sinusoidal serta memilih rujukan yang tepat.</p>
  <h4>Poin bahasan</h4><p>Perbedaan konvensi industri antara BLDC (GGL balik trapesium, komutasi 6-langkah) dan PMSM (GGL balik sinusoidal, eksitasi vektor) [S3]; batasan eksplisit bahwa PMSM tingkat lanjut tidak dibahas sebagai buku tersendiri [S3]; peta keterkaitan dengan Buku 15 (PMDC), Buku 16 (Stepper), Buku 17 (Servo), dan Buku 18 (Universal) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Back-EMF = Gaya Gerak Listrik Balik (V); Trapezoidal = gelombang datar 120° listrik; PMSM = Permanent Magnet Synchronous Motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan arsitektur: (1) periksa bentuk gelombang GGL balik saat diputar tanpa beban; (2) periksa kebutuhan riak torsi dan akustik; (3) tentukan 6-langkah atau sinusoidal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggerak kipas radiator mobil 48 V yang mengutamakan biaya kontroler rendah memakai BLDC 6-langkah trapesium (efisiensi sistem 86%), bukan servo PMSM ber-encoder 17-bit. Latihan: Tentukan tiga ciri yang membedakan aplikasi Buku 19 (BLDC) dari Buku 16 (Stepper open-loop).</p>
  <h4>Batas Cakupan</h4><p>Hanya peta ruang lingkup; pembahasan PMSM mendalam dikecualikan sesuai Batas Cakupan berkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pembatasan seluruh Bab 2–21 agar fokus pada prinsip dan komutasi BLDC.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh motor magnet permanen 3-fasa selalu wajib dikendalikan dengan algoritma PMSM penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Elektromagnetik dan Konstanta Motor (Kv, Ke, Kt, Km)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hubungan fisika antara konstanta kecepatan Kv, konstanta GGL balik Ke, konstanta torsi Kt, dan konstanta motor Km.</p>
  <details>
  <summary><h3>A. Pembentukan Torsi Interaksi Medan Stator dan Rotor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana arus pada pasangan belitan aktif membentuk vektor fluks stator yang menarik rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan syarat sudut 90° listrik untuk menghasilkan torsi maksimum per ampere.</p>
  <h4>Poin bahasan</h4><p>Gaya Lorentz pada konduktor stator berarus di celah udara [S5]; menjaga vektor medan stator sekitar 90° listrik mendahului fluks rotor untuk torsi optimal [S5]; pengaruh pergeseran sudut terhadap penurunan torsi rata-rata [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>T = torsi poros (N·m); δ_e = sudut listrik antara fluks stator dan rotor (°); B = kerapatan fluks (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>T(δ_e) = T_maks · sin(δ_e). Maksimum terjadi saat sin(90°) = 1; pada komutasi 6-langkah, sudut bergoyang dalam jendela ±30° di sekitar 90° (rata-rata nilai sinusnya adalah 3/π ≈ 0,955).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika torsi puncak saat δ_e = 90° adalah 2,0 N·m, pada sudut 60° torsi turun menjadi 2,0 × sin(60°) = 1,732 N·m (turun 13,4%). Latihan: Hitung persentase penurunan torsi ketika sudut komutasi meleset menjadi 45° listrik.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan komponen torsi reluktansi karena rotor diasumsikan surface-mounted magnet.</p>
  <h4>Keterkaitan</h4><p>Landasan fisik mengapa sensor Hall harus dipasang presisi pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira rotor BLDC akan tetap berputar jika sudut stator dikunci tetap pada 0° listrik.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta Kecepatan (Kv) dan Kecepatan Tanpa Beban</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rating Kv dalam rpm/V dan cara memprediksi batas kecepatan tanpa beban dari tegangan bus DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan tanpa beban serta menentukan rentang Kv untuk tegangan baterai tertentu.</p>
  <h4>Poin bahasan</h4><p>Definisi Kv (rpm/V) dalam kondisi tanpa beban [S5]; hubungan linear kecepatan terhadap tegangan catu dikurangi rugi jatuh tegangan I_0·R [S5]; batas tegangan lebih dan bahaya kecepatan melampaui rating bantalan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>K_v = konstanta kecepatan (rpm/V); V_bus = tegangan bus DC (V); n_0 = kecepatan tanpa beban (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>n_0 = K_v · V_bus (ideal); dengan arus tanpa beban I_0 dan resistansi fase-ke-fase R_LL: n_0 = K_v · (V_bus − I_0 · R_LL).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 920 Kv pada baterai LiPo 4S (14,8 V nominal) memiliki n_0 ideal = 920 × 14,8 = 13.616 rpm; jika I_0 = 0,8 A dan R_LL = 0,15 Ω, n_0 nyata = 920 × (14,8 − 0,12) = 13.505,6 rpm. Latihan: Hitung kecepatan tanpa beban motor 1.400 Kv saat dicatu 3S (11,1 V) dan 6S (22,2 V).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan hambatan aerodinamika baling-baling atau beban poros.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan motor drone pada Bab 16 dan e-mobility pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan motor berbeban berat mencapai 100% dari nilai n_0 = Kv × V_bus.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Konstanta GGL Balik (Ke) dan Torsi (Kt)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekuivalensi satuan SI antara Ke (V·s/rad) dan Kt (N·m/A) beserta faktor konversi praktis dari Kv.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi Kv ke Ke dan Kt secara akurat untuk blok trapesium maupun sinusoidal.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi fundamental K_t = K_e dalam satuan SI konsisten [S5]; faktor konversi K_t = 9,5493 / K_v untuk K_v dalam rpm/V (basis BLDC ideal) [S5]; catatan faktor 8,27 / K_v pada pemodelan sinusoidal line-to-line [S6]; kesetaraan daya listrik dan mekanik E · I = T · ω [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>K_t = konstanta torsi (N·m/A); K_e = konstanta GGL balik (V·s/rad); ω = kecepatan sudut (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = (2π · n) / 60; K_t [N·m/A] = 60 / (2π · K_v [rpm/V]) = 9,5493 / K_v; untuk konversi rms sinusoidal 3-fasa: K_t,sin = 8,27 / K_v.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor BLDC 300 Kv memiliki K_t = 9,5493 / 300 = 0,03183 N·m/A; pada arus kerja 10 A torsi yang dihasilkan T = 0,03183 × 10 = 0,3183 N·m. Latihan: Konversikan rating motor 1.000 Kv ke K_t (N·m/A) dan K_e (V/krpm, yaitu 1.000 / 1.000 = 1,0 V/krpm).</p>
  <h4>Batas Cakupan</h4><p>Faktor jenuh magnetik pada arus pulsa sangat tinggi diabaikan.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada perhitungan ukuran motor Bab 15 dan kendali torsi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai K_t berbasis puncak trapesium dengan arus rms tanpa faktor konversi yang benar.</p>
  </details>
  <details>
  <summary><h3>D. Konstanta Motor (Km) dan Independensi Rugi Tembaga terhadap Kv</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa pemilihan Kv untuk rangka stator sama tidak mengubah efisiensi tembaga pada torsi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan konstanta motor Km = Kt / √R untuk membandingkan kualitas motor lintas lilitan.</p>
  <h4>Poin bahasan</h4><p>Hubungan jumlah lilitan N terhadap K_t (sebanding N) dan resistansi R (sebanding N²) [S5]; pembuktian P_cu = I²R konstan pada torsi sama [S5]; definisi figure of merit K_m = K_t / √R [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>K_m = konstanta motor (N·m/√W); R = resistansi belitan (Ω); P_cu = rugi tembaga (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_cu = (T / K_t)² · R = (T / K_m)²; semakin tinggi nilai K_m, semakin kecil panas tembaga pada torsi yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua motor 60 W seukuran sama-sama menghasilkan T = 0,132 N·m; Motor A (300 Kv, K_t = 0,0318 N·m/A, R = 0,50 Ω) menyerap I = 4,15 A dengan P_cu = 4,15² × 0,50 = 8,61 W; Motor B (1.000 Kv, K_t = 0,00955 N·m/A, R = 0,045 Ω) menyerap I = 13,82 A dengan P_cu = 13,82² × 0,045 = 8,59 W (sama secara fisik!). Latihan: Hitung K_m untuk motor ber-K_t = 0,08 N·m/A dan R = 0,64 Ω (hasil: 0,10 N·m/√W).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan penurunan faktor isi kawat (fill factor) akibat tebal isolasi email kawat halus.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan perbandingan katalog sebelum memutuskan rasio girboks di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor Kv rendah dengan asumsi otomatis jauh lebih efisien daripada Kv tinggi pada frame yang identik.</p>
  </details>
  <details>
  <summary><h3>E. Karakteristik Kurva Torsi-Kecepatan dan Titik Daya Puncak</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan linear ideal antara kecepatan, arus, torsi macet (stall), dan daya mekanik poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar kurva T–ω BLDC serta menemukan titik kerja daya mekanik maksimum.</p>
  <h4>Poin bahasan</h4><p>Persamaan tegangan jangkar V = E + I·R [S5]; batas torsi kontinu (termal) vs torsi puncak (demagnetisasi/ESC) [S4]; posisi daya puncak pada setengah kecepatan tanpa beban (n_0 / 2) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_stall = torsi macet teoretis (N·m); P_max = daya mekanik teoretis maksimum (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>n(T) = n_0 · (1 − T / T_stall); P_mech(T) = T · ω_0 · (1 − T / T_stall), maksimum pada T = T_stall / 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan n_0 = 6.000 rpm (ω_0 = 628,3 rad/s) dan T_stall = 1,2 N·m memiliki daya mekanik puncak teoretis P_max = 0,25 × 1,2 × 628,3 = 188,5 W pada 3.000 rpm (0,6 N·m). Latihan: Hitung kecepatan poros ketika motor tersebut dibebani torsi kontinu 0,24 N·m (hasil: 4.800 rpm).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan batasan arus maksimum ESC yang memotong bagian T_stall.</p>
  <h4>Keterkaitan</h4><p>Digunakan saat menghitung percepatan beban EV pada Bab 17 dan kurva efisiensi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan motor secara kontinu di titik daya puncak (50% n_0) yang hanya memiliki efisiensi di bawah 50%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konfigurasi Belitan Tiga Fasa (Wye/Y vs Delta/Δ)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dampak topologi belitan bintang (Y) dan segitiga (Δ) terhadap tegangan, arus, serta kombinasi slot-kutub stator.</p>
  <details>
  <summary><h3>A. Topologi Bintang (Wye/Y) dan Karakteristik Arus Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan tegangan dan arus pada belitan Y dengan titik netral mengambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan dan resistansi fase-ke-fase untuk belitan Y.</p>
  <h4>Poin bahasan</h4><p>Titik bintang (neutral point) internal yang jarang dikeluarkan kecuali untuk sensing back-EMF virtual [S1]; kesamaan arus saluran dengan arus fasa I_L = I_ph [S4]; resistansi terminal ke terminal R_LL = 2 · R_ph [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>R_ph = resistansi satu belitan fasa (Ω); R_LL = resistansi ukur antar dua kabel terminal (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada belitan Y seimbang: V_LL = √3 · V_ph; I_L = I_ph; R_LL = 2 · R_ph (karena dua fasa seri saat diukur DC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran multimeter DC antar kabel U–V motor belitan Y menunjukkan R_LL = 0,36 Ω; maka resistansi per fasa R_ph = 0,36 / 2 = 0,18 Ω. Latihan: Jika motor Y diberi tegangan fasa 12 V puncak sinusoidal, hitung tegangan saluran V_LL (hasil: 20,78 V).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada belitan Y seimbang tanpa harmonik urutan nol.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengukuran parameter motor dengan LCR meter pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembacaan multimeter U–V sebagai resistansi satu fasa R_ph tanpa dibagi dua.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Segitiga (Delta/Δ) dan Arus Sirkulasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis belitan Δ yang umum dipakai pada motor Kv tinggi untuk tegangan baterai rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hubungan resistansi terminal dan arus saluran untuk belitan Δ serta risiko arus sirkulasi.</p>
  <h4>Poin bahasan</h4><p>Pada belitan Δ, V_LL = V_ph dan I_L = √3 · I_ph [S4]; perbandingan K_v(Δ) = √3 · K_v(Y) pada jumlah lilitan kawat sama [S5]; potensi arus sirkulasi internal jika GGL balik mengandung harmonik ke-3 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>I_circ = arus sirkulasi loop tertutup Δ (A); E_3 = komponen harmonik ke-3 GGL balik (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_LL(Δ) = (2/3) · R_ph (karena satu fasa paralel dengan dua fasa seri: R_ph || 2R_ph).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan kawat fasa R_ph = 0,30 Ω yang disambung Δ memiliki resistansi terminal R_LL = (2/3) × 0,30 = 0,20 Ω; bila disambung ulang Y, R_LL menjadi 0,60 Ω (3× lipat!). Latihan: Motor Y ber-rating 500 Kv diubah menjadi Δ; hitung estimasi Kv barunya (hasil: 866 Kv).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur penggulungan ulang manual stator secara bengkel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan pemilihan belitan pada motor drone (Bab 16) dan kipas HVAC.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan arus 1,73× saat mengganti terminasi Y ke Δ tanpa memeriksa rating arus ESC.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Pengukuran Star-Delta untuk Pengujian Motor</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur diagnostik membedakan belitan Y atau Δ tanpa membuka bodi motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan resistansi dan induktansi ekuivalen menggunakan pengukuran terminal 2-kabel.</p>
  <h4>Poin bahasan</h4><p>Pengukuran LCR pada 100 Hz–1 kHz antar U–V, V–W, dan W–U [S4]; deteksi ketidakseimbangan fasa di atas 5% sebagai indikasi hubung singkat antar lilitan [S4]; transformasi impedansi Y–Δ.</p>
  <h4>Definisi &amp; notasi</h4><p>L_LL = induktansi antar dua kabel (μH); Z_ph = impedansi satu fasa (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memodelkan motor dalam simulasi fasa tunggal ekuivalen Y: selalu gunakan R_e = R_LL / 2 dan L_e = L_LL / 2, terlepas dari koneksi fisik internalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran tiga pasang terminal menghasilkan R_UV = 0,242 Ω, R_VW = 0,240 Ω, R_WU = 0,239 Ω; deviasi maksimum = (0,242 − 0,2403)/0,2403 = 0,71% (lulus uji keseimbangan di bawah 5%). Latihan: Jika salah satu pembacaan adalah 0,180 Ω sementara dua lainnya 0,240 Ω, hitung deviasi persennya dan diagnosis kemungkinan kerusakan.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran dilakukan pada suhu ruang 25 °C sebelum kenaikan suhu koefisien tembaga.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada kalibrasi awal ESC dan deteksi gangguan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengukur resistansi motor di bawah 0,1 Ω memakai multimeter 2-kabel biasa sehingga tercampur resistansi probe.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi Slot dan Kutub (Contoh 12N14P dan 9N12P)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh rasio slot stator (N) terhadap kutub magnet rotor (P) pada faktor belitan dan torsi cogging.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi alasan popularitas kombinasi 12N14P pada motor drone dan 3N2P pada CD-ROM/kipas kecil.</p>
  <h4>Poin bahasan</h4><p>Kombinasi 12N14P memberikan faktor belitan tinggi (0,933) dan LCM besar (84) untuk menekan torsi cogging [S5]; kombinasi 9N12P dan 12N10P [S5]; frekuensi cogging berbanding lurus dengan KPK(N, P) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>N_s = jumlah slot stator; P = 2p = jumlah kutub magnet; LCM = kelipatan persekutuan terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah pulsa cogging per putaran mekanis = LCM(N_s, P). Semakin besar LCM, semakin halus putaran kecepatan rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 12N14P memiliki LCM(12, 14) = 84 pulsa cogging per putaran, sedangkan motor 6N4P hanya memiliki LCM(6, 4) = 12 (7× lebih kasar!). Latihan: Hitung LCM untuk konfigurasi 9N12P dan bandingkan kehalusannya terhadap 12N14P.</p>
  <h4>Batas Cakupan</h4><p>Hanya konsep dasar geometri belitan terkonsentrasi; diagram lilitan penuh berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyebab riak torsi mekanis pada Bab 12 dan motor hard disk Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua motor ber-12 slot memiliki jumlah kutub rotor dan karakteristik suara yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Suhu Belitan dan Koefisien Termal Tembaga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kenaikan resistansi kawat stator dan penurunan fluks magnet NdFeB akibat pemanasan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan margin tegangan dan risiko demagnetisasi termal saat motor bekerja penuh.</p>
  <h4>Poin bahasan</h4><p>Koefisien suhu tembaga α_Cu = 0,00393 /°C [S4]; batas suhu kerja magnet NdFeB standar grade N (80 °C), M (100 °C), H (120 °C), SH (150 °C) [S5]; perbedaan batas suhu magnet terhadap kelas isolasi kawat IEC 60034-1 [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>R(T) = resistansi pada suhu T (°C); ΔT = kenaikan suhu (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>R(T) = R_25 · [1 + 0,00393 · (T − 25)]; kehilangan fluks magnet NdFeB tipikal −0,11%/°C hingga −0,12%/°C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan R_25 = 0,10 Ω yang memanas hingga 105 °C (ΔT = 80 K) mengalami kenaikan resistansi menjadi R_105 = 0,10 × [1 + 0,00393 × 80] = 0,1314 Ω (+31,4% rugi tembaga!). Latihan: Hitung kehilangan persentase fluks magnet NdFeB (koefisien −0,12%/°C) saat suhu rotor naik dari 25 °C ke 95 °C (hasil: −8,4%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi CFD aliran udara pendingin.</p>
  <h4>Keterkaitan</h4><p>Penting untuk manajemen termal ESC/EV pada Bab 17 dan derating daya Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kelas isolasi kawat F (155 °C) lalu melupakan bahwa magnet rotor grade N sudah terdemagnetisasi di atas 80 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Gaya Gerak Listrik Balik (Back-EMF) Trapesium vs Sinusoidal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan profil tegangan induksi BLDC trapesium terhadap gelombang sinusoidal murni dan hubungannya dengan bentuk arus.</p>
  <details>
  <summary><h3>A. Asal Fisik Back-EMF Trapesium pada Belitan Terkonsentrasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana distribusi magnet permukaan dan lebar bukaan gigi stator membentuk dataran atas gelombang 120°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gelombang GGL balik trapesium pada osiloskop saat poros diputar pasif.</p>
  <h4>Poin bahasan</h4><p>Hukum induksi Faraday e = −dλ/dt [S5]; bentuk ideal trapesium dengan dataran konstan selama 120° listrik setiap setengah siklus [S1]; keselarasan gelombang arus kotak 120° terhadap dataran GGL balik [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>e_u, e_v, e_w = GGL balik fasa (V); λ = tautan fluks (Wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada zona datar 120°: e(t) = E_pk = K_e · ω; daya sesaat konstan p(t) = e_u·i_u + e_v·i_v = 2 · E_pk · I_pk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan E_pk = 10 V diputar 3.000 rpm dialiri arus kotak 5 A; selama interval 120° ideal, daya elektromagnetik sesaat p(t) = 2 × 10 × 5 = 100 W tanpa riak. Latihan: Tentukan berapa lama durasi satu dataran 120° listrik untuk motor p = 4 pada kecepatan 1.500 rpm (f_e = 100 Hz, T_e = 10 ms → 3,33 ms).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kebulatan sudut transisi akibat fringing fluks di tepi magnet.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan timing komutasi 6-langkah pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menguji bentuk GGL balik memakai multimeter AC biasa alih-alih osiloskop multi-kanal.</p>
  </details>
  <details>
  <summary><h3>B. Profil Back-EMF Sinusoidal dan Harmonisa Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa gelombang nyata di laboratorium cenderung membulat di antara trapesium dan sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan nilai THD GGL balik untuk memilih antara penggerak 6-langkah atau sinusoidal.</p>
  <h4>Poin bahasan</h4><p>Pengaruh magnet ter-skew dan belitan terdistribusi dalam meredam harmonik ke-5 dan ke-7 [S3]; definisi THD (Total Harmonic Distortion) tegangan induksi [S4]; perbandingan kecocokan bentuk gelombang terhadap riak torsi [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>THD = √(V_3² + V_5² + V_7² + ...) / V_1 × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk motor ideal trapesium, komponen harmonik tinggi menghasilkan riak torsi saat disuplai arus sinus murni; sebaliknya, motor sinus menghasilkan riak saat disuplai arus kotak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Analisis FFT menunjukkan V_1 = 12,0 V, V_5 = 1,2 V, dan V_7 = 0,6 V; maka THD = √(1,2² + 0,6²) / 12,0 = 1,342 / 12,0 = 11,18%. Latihan: Tentukan apakah motor dengan THD 2,5% lebih optimal digerakkan dengan arus trapesium atau sinusoidal beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori Fourier tak terbatas atau perancangan filter aktif.</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan akustik pada Bab 11 dan riak torsi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh motor berlabel 'BLDC' di pasaran memiliki gelombang trapesium ber-dataran tajam.</p>
  </details>
  <details>
  <summary><h3>C. Uji Putar Pasif (Spin Test) dengan Osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur standar mengukur K_e, keseimbangan fasa, dan jumlah pasangan kutub tanpa daya inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan spin test aman menggunakan bor listrik atau motor pemutar bantu.</p>
  <h4>Poin bahasan</h4><p>Koneksi probe diferensial/referensi netral buatan (3 resistor 10 kΩ terhubung Y) untuk mengukur tegangan fasa murni [S1]; pengukuran frekuensi f_e dan amplitudo puncak-ke-puncak V_pp [S5]; pencocokan urutan fasa U–V–W terhadap urutan Hall [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_pp = tegangan puncak ke puncak (V); R_star = resistor pembagi netral virtual (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>K_e,LL = V_LL,pk / ω_mech; jumlah pasangan kutub p = (60 · f_e) / n_rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros diputar tepat 1.000 rpm; osiloskop membaca f_e = 66,7 Hz dan V_LL,pk = 8,4 V; maka p = (60 × 66,7)/1.000 = 4 kutub pasang (8 kutub) dan K_e = 8,4 / 104,72 = 0,0802 V·s/rad. Latihan: Tentukan K_v teoretis motor tersebut dalam rpm/V (petunjuk: 1.000 / 8,4 ≈ 119 Kv).</p>
  <h4>Batas Cakupan</h4><p>Batas keselamatan tegangan: pastikan tegangan puncak saat diputar cepat tetap di bawah batas input probe.</p>
  <h4>Keterkaitan</h4><p>Prosedur diagnostik yang digunakan ulang pada praktikum Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menjepit klip ground osiloskop langsung ke salah satu kabel fasa saat inverter tersambung sehingga memicu hubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Bentuk Back-EMF terhadap Pemilihan Strategi Drive</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks keputusan pemasangan bentuk gelombang motor terhadap jenis penggerak ESC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari ketidakcocokan motor–kontroler yang memicu panas berlebih dan dengung.</p>
  <h4>Poin bahasan</h4><p>Pasangan optimal: GGL balik trapesium + 6-langkah (120°) vs GGL balik sinus + sinusoidal/FOC [S3]; dampak kerugian harmonik tembaga dan besi bila tidak cocok [S3]; trade-off biaya MCU dan kebutuhan sensor resolusi tinggi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>120° = jendela konduksi tiap sakelar; 150° = konduksi diperpanjang pseudo-sinusoidal [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks: Biaya terendah + derau toleran → 6-langkah 120°; Suara senyap + riak minimal → Sinusoidal/FOC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggunaan drive 120° pada motor gimbal ber-GGL balik sinus menghasilkan riak torsi frekuensi 6× f_e (600 Hz pada 100 Hz listrik) yang menyebabkan getaran kamera. Latihan: Jelaskan satu keuntungan utama mode trapesium 150° dibanding 120° pada aplikasi sensorless [S1].</p>
  <h4>Batas Cakupan</h4><p>Belum masuk ke implementasi transformasi Clarke/Park (diringkas di Bab 11).</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca ke Bab 8 (trapesium) dan Bab 11 (sinusoidal).</p>
  <h4>Kesalahan umum</h4><p>Menganggap mengganti firmware ke mode sinusoidal otomatis menghilangkan seluruh getaran mekanis rotor tak seimbang.</p>
  </details>
  <details>
  <summary><h3>E. Titik Netral Virtual dan Sinyal Komparator</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara membangun titik referensi tegangan rata-rata tiga fasa untuk deteksi nol (zero-crossing) GGL balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jaringan resistor netral virtual untuk aplikasi tanpa sensor Hall.</p>
  <h4>Poin bahasan</h4><p>Tiga resistor identik (10 kΩ–47 kΩ, toleransi 1%) yang disambung bintang ke terminal U–V–W [S1]; kesamaan tegangan netral virtual dengan V_bus / 2 saat komutasi simetris [S2]; penggunaan pembagi tegangan agar sinyal aman masuk ADC/komparator MCU 3,3 V [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>V_n = (V_U + V_V + V_W) / 3; R_div = resistor pembagi tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_adc = V_phase × R_bawah / (R_atas + R_bawah); pastikan V_adc maksimum ≤ 3,3 V saat V_bus maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk baterai 6S (maks 25,2 V), gunakan R_atas = 68 kΩ dan R_bawah = 10 kΩ sehingga V_adc = 25,2 × 10 / 78 = 3,23 V (aman di bawah 3,3 V). Latihan: Hitung arus disipasi pada R_atas + R_bawah saat fasa sedang HIGH 25,2 V (hasil: 0,323 mA; P = 8,14 mW).</p>
  <h4>Batas Cakupan</h4><p>Sirkuit penapis RC anti-PWM detail dibahas terpisah pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perangkat keras sensorless BEMF di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resistor bernilai terlalu kecil (misal 100 Ω) sehingga membuang daya panas besar dan merusak resistor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sensor Efek Hall dan Pendeteksian Posisi Rotor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fisika sensor Hall digital tiga fasa, penempatan sudut 120° vs 60°, pengkodean 6 sektor, dan penanganan derau sinyal.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Sensor Hall Digital (Open-Drain/Open-Collector)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan deteksi kutub magnet N/S rotor dan alasan penggunaan keluaran open-drain dengan resistor pull-up.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai catu daya dan resistor pull-up yang tepat untuk tiga sensor Hall BLDC.</p>
  <h4>Poin bahasan</h4><p>Efek Hall menghasilkan tegangan proporsional terhadap medan magnet tegak lurus chip [S1]; keluaran digital hysteresis (Schmitt trigger) memisahkan kutub Utara (HIGH) dan Selatan (LOW) [S1]; perlunya resistor pull-up eksternal (4,7 kΩ–10 kΩ) ke V_logic (3,3 V atau 5 V) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_Hall = tegangan keluaran logika; R_pu = resistor pull-up (Ω); B_OP / B_RP = ambang switching magnet (mT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus sink maksimum saat sensor LOW: I_sink = V_logic / R_pu (umumnya dirancang 0,3–1 mA agar cepat tanpa membebani IC Hall).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan V_logic = 3,3 V dan R_pu = 4,7 kΩ, I_sink = 3,3 / 4.700 = 0,702 mA. Jika kapasitansi jalur PCB 50 pF, konstanta waktu naik τ = R_pu · C = 0,235 μs (sangat cepat dibanding f_e kilohertz). Latihan: Hitung daya disipasi pull-up saat ketiga sensor kebetulan LOW pada V_logic = 5 V dan R_pu = 10 kΩ (hasil: 7,5 mW total).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor Hall linier/analog yang dipakai pada kendali posisi sudut halus.</p>
  <h4>Keterkaitan</h4><p>Memberikan sinyal input langsung bagi tabel kebenaran komutasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang resistor pull-up sehingga pembacaan pin MCU selalu terbaca LOW (000) atau mengambang.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan Geometri 120° Listrik vs 60° Listrik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan susunan fisik sensor di stator beserta daftar kode biner Hall valid untuk masing-masing standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan kombinasi status Hall 120° dan 60° serta mengonversi sudut listrik ke mekanis.</p>
  <h4>Poin bahasan</h4><p>Standar 120° listrik menghasilkan 6 status valid (1–6) dan melarang kode 000 serta 111 [S1]; standar 60° listrik memanfaatkan kode 000 dan 111 namun melarang kode tertentu lainnya [S1]; rumus jarak sudut mekanis θ_mech = θ_elec / p [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_elec = sudut listrik (°); θ_mech = sudut mekanis stator (°); p = pasangan kutub.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak antar sensor fisik = 120° / p (atau 60° / p). Contoh untuk 4 pasangan kutub (8 kutub): 120° / 4 = 30° mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor e-bike 16 kutub (p = 8) dengan sensor Hall 120° listrik membutuhkan jarak sudut fisik antar sensor sebesar 120° / 8 = 15° mekanis. Latihan: Jika motor 6 kutub (p = 3) disusun memakai standar 60° listrik, berapa derajat mekanis jarak fisik antara sensor Hall A dan Hall B?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tiga sensor digital; penggunaan encoder kuadratur disinggung di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Dasar pendeteksian kesalahan kabel putus (kode 000/111) pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan firmware kontroler 120° pada motor yang sensor fisiknya disusun pada jarak 60° listrik.</p>
  </details>
  <details>
  <summary><h3>C. Resolusi Sektor 60° dan Estimasi Kecepatan Rotor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi transisi Hall dan keterbatasan pengukuran kecepatan pada putaran sangat lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kecepatan rpm dan resolusi sudut dari interval waktu antar perubahan status Hall.</p>
  <h4>Poin bahasan</h4><p>Setiap siklus listrik memiliki 6 transisi (resolusi 60° listrik per langkah) [S1]; pengukuran periode antar-edge memakai timer input capture MCU [S2]; metode interpolasi sudut di antara dua transisi untuk drive halus [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Δt_edge = waktu antar transisi Hall (s); f_Hall = frekuensi total perubahan 3 sensor (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>n_rpm = 60 / (6 · p · Δt_edge) = 10 / (p · Δt_edge); satu putaran mekanis penuh menghasilkan 6 · p pulsa transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor p = 4 menghasilkan 24 transisi per putaran mekanis; jika timer MCU mencatat Δt_edge = 2,5 ms, maka n = 10 / (4 × 0,0025) = 1.000 rpm. Latihan: Hitung interval Δt_edge untuk motor p = 2 yang berputar cepat pada 12.000 rpm (hasil: 0,417 ms).</p>
  <h4>Batas Cakupan</h4><p>Belum membahas observer sudut kontinu (PLL/Kalman).</p>
  <h4>Keterkaitan</h4><p>Dipakai pada loop kendali kecepatan PID di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membagi nol (Δt = 0 atau timeout) ketika motor diam sehingga perhitungan kecepatan meluap di mikrokontroler.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Penyelarasan Sudut (Zero-Offset Alignment) dan Urutan Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengujian praktis memetakan 6 kombinasi kabel fasa terhadap 6 kombinasi kabel sensor Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan pencarian kombinasi kabel U–V–W dan H_A–H_B–H_C yang menghasilkan arus terendah dan putaran halus.</p>
  <h4>Poin bahasan</h4><p>Sebanyak 3! × 3! = 36 kombinasi pemasangan (dapat disederhanakan menjadi 6 pasangan simetris bila fasa dikunci) [S2]; ciri kombinasi salah: motor bergetar, berdengung, atau menarik arus tanpa beban tinggi [S5]; pencatatan offset sudut dengan osiloskop terhadap gelombang GGL balik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>3! = 6 permutasi fasa; I_0,min = arus tanpa beban terendah sebagai indikator penyelarasan optimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 4 langkah: (1) batasi arus catu daya laboratorium 1 A; (2) kunci urutan Hall; (3) coba 6 permutasi fasa; (4) pilih kombinasi dengan putaran searah target dan arus I_0 terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat diuji pada 24 V tanpa beban, kombinasi (U-V-W) menarik 2,8 A dan tersendat, sedangkan kombinasi (U-W-V) berputar mulus hanya pada 0,45 A (penghematan arus rugi 83,9%). Latihan: Mengapa membatasi arus catu daya sangat wajib saat mencari kombinasi kabel motor BLDC baru?</p>
  <h4>Batas Cakupan</h4><p>Untuk motor dengan EEPROM kontroler yang memiliki auto-learn, prosedur manual tetap menjadi dasar verifikasi.</p>
  <h4>Keterkaitan</h4><p>Prosedur praktis yang sangat krusial pada reparasi e-bike (Bab 17) dan diagnostik (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji coba kombinasi kabel langsung pada baterai LiPo arus tinggi tanpa pembatas arus.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi EMI, Filter RC, dan Kabel Berpelindung</h3></summary>
  <p><strong>Catatan:</strong> Menangani kopling derau switching PWM dari kabel daya fasa menuju jalur sinyal Hall berdaya rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang penapis RC masukan Hall tanpa menyebabkan pergeseran fasa berlebih pada kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Derau dV/dt dari switching MOSFET memicu transisi palsu (glitch) sensor Hall [S1]; pemisahan jalur fisik kabel sinyal dari kabel daya [S4]; perhitungan frekuensi potong RC agar di atas frekuensi maksimum Hall [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>f_c = 1 / (2π · R · C); τ_delay = jeda waktu akibat filter (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasi praktis: atur f_c sekitar 5–10× frekuensi listrik maksimum f_e,max agar derau MHz teredam namun pergeseran fasa sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan f_e,max = 1 kHz dipasangi filter R = 1 kΩ dan C = 10 nF; diperoleh f_c = 1 / (2π × 1000 × 10e-9) = 15,92 kHz, dan pergeseran fasa pada 1 kHz hanya arctan(1/15,92) = 3,59° listrik (aman). Latihan: Hitung pergeseran sudut pada 1 kHz jika kapasitor terlalu besar (C = 100 nF, R = 1 kΩ → f_c = 1,59 kHz, geseran 32,2°!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain PCB EMC empat lapis terperinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proteksi perangkat keras gerbang MOSFET pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor filter terlalu besar hingga menunda sinyal Hall dan membuat motor berjalan tidak sinkron.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tabel Kebenaran Komutasi Enam Langkah (Six-Step)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pemetaan lengkap enam sektor listrik terhadap status sensor Hall, sakelar inverter aktif, dan pembalikan arah putar.</p>
  <details>
  <summary><h3>A. Arsitektur Sakelar Inverter Tiga Fasa (Q1–Q6)</h3></summary>
  <p><strong>Catatan:</strong> Memberi penomoran baku enam MOSFET/IGBT jembatan tiga fasa (High-Side dan Low-Side) untuk tiap lengan U, V, W.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan posisi fisik sakelar Q1–Q6 pada skema inverter dan mencegah shoot-through.</p>
  <h4>Poin bahasan</h4><p>Penamaan standar: Lengan U (Q1 atas, Q2 bawah), Lengan V (Q3 atas, Q4 bawah), Lengan W (Q5 atas, Q6 bawah) [S2]; pada setiap langkah tepat 1 sakelar atas dan 1 sakelar bawah aktif, 1 fasa mengambang (Hi-Z) [S1]; larangan mutlak Q1 & Q2 menyala serentak [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>HS = High-Side (Q1, Q3, Q5); LS = Low-Side (Q2, Q4, Q6); Hi-Z = impedansi tinggi (mengambang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan konduksi: I_HS + I_LS = 0 pada node netral (arus masuk dari fasa aktif pertama, keluar lewat fasa aktif kedua).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Q1 (U-atas) dan Q4 (V-bawah) ON, arus mengalir V_bus → Q1 → Lilitan U → Netral → Lilitan V → Q4 → GND, sementara fasa W mengambang (Hi-Z). Latihan: Sebutkan pasangan sakelar yang mengalirkan arus terbalik dari fasa V ke fasa U.</p>
  <h4>Batas Cakupan</h4><p>Asumsi sakelar ideal; detail dead-time dan driver gate dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi pembacaan tabel enam sektor pada Subbab 6B–6D.</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan kedua sakelar satu lengan bersamaan (shoot-through) yang menghancurkan MOSFET dalam hitungan mikrodetik.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Kebenaran Maju (CW) untuk Sensor Hall 120°</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan urutan baku enam status Hall (5→4→6→2→3→1 atau setara) beserta sakelar dan polaritas fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun array lookup table di mikrokontroler untuk putaran searah jarum jam.</p>
  <h4>Poin bahasan</h4><p>Enam sektor 60° listrik untuk satu siklus 360° [S1][S2]; status fasa U–V–W berpola (+, −, Z) bergiliran [S1]; verifikasi bahwa setiap pergantian sektor hanya memindahkan 1 sakelar saja untuk menekan rugi switching [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kode biner (H_A H_B H_C): 101(5), 100(4), 110(6), 010(2), 011(3), 001(1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sekuens CW contoh: Sektor 1 (101): U+, V−, Wz (Q1+Q4) → Sektor 2 (100): U+, Vz, W− (Q1+Q6) → Sektor 3 (110): Uz, V+, W− (Q3+Q6) → Sektor 4 (010): U−, V+, Wz (Q3+Q2) → Sektor 5 (011): U−, Vz, W+ (Q5+Q2) → Sektor 6 (001): Uz, V−, W+ (Q5+Q4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika motor berada di kode Hall 110 (sektor 3), arus mengalir dari fasa V menuju W (Q3 dan Q6 aktif), sehingga fluks fasa U terlepas (Hi-Z) untuk diukur GGL baliknya. Latihan: Tentukan pasangan sakelar aktif jika sensor berpindah dari 010 ke 011.</p>
  <h4>Batas Cakupan</h4><p>Peta pin konkret bergantung pada definisi urutan fisik kabel pabrikan motor.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung sebagai logika state machine MCU pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai indeks array untuk kode 000 atau 111 tanpa memicu rutinitas penghentian darurat.</p>
  </details>
  <details>
  <summary><h3>C. Pembalikan Arah Putar (CCW) Melalui Komplementer atau Urutan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dua cara membalik arah putaran BLDC: membalik arah tabel state machine atau menukar dua kabel fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan perintah reverse secara elektronik dengan aman tanpa merusak MOSFET.</p>
  <h4>Poin bahasan</h4><p>Membalik arah secara perangkat lunak: menukar polaritas (+) dan (−) pada setiap status Hall yang sama [S2]; membalik urutan sekuens 6→5→4→3→2→1 [S1]; kewajiban menurunkan kecepatan mendekati nol sebelum pembalikan arah [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>CW = Clockwise; CCW = Counter-Clockwise; DIR = pin logika arah (0/1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kode Hall yang sama: bila CW menyalakan (HS_X, LS_Y), maka CCW menyalakan (HS_Y, LS_X).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kode 101 di mana CW menggunakan Q1+Q4 (U+, V−), untuk arah CCW sakelar menjadi Q3+Q2 (V+, U−). Latihan: Tuliskan pasangan sakelar CCW untuk kode Hall 001 (diketahui CW = Q5+Q4).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengereman regeneratif penuh (dibahas pada Bab 13).</p>
  <h4>Keterkaitan</h4><p>Mengontrol dua arah pergerakan pada kendaraan listrik (Bab 17) dan aktuator.</p>
  <h4>Kesalahan umum</h4><p>Membalik flag DIR seketika pada kecepatan penuh sehingga arus balik melonjak dua kali tegangan bus (2·V_bus/R).</p>
  </details>
  <details>
  <summary><h3>D. Jendela Pengamatan Back-EMF pada Fasa Mengambang (Hi-Z)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keterkaitan langsung tiap sektor komutasi terhadap arah kemiringan tegangan fasa mengambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan fasa mana yang dipantau komparator BEMF beserta arah tepinya (rising atau falling).</p>
  <h4>Poin bahasan</h4><p>Pada setiap sektor, tepat satu fasa berstatus Hi-Z yang tegangan induksinya melintasi titik netral V_bus/2 [S1]; pergantian kemiringan naik (+) dan turun (−) secara bergantian di enam sektor [S2]; titik zero-crossing terjadi tepat 30° listrik sebelum batas komutasi berikutnya [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>ZC = Zero-Crossing; Rising Edge = melintas naik melewati V_n; Falling Edge = melintas turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Korelasi: Sektor 1 (U+,V−,Wz) → pantau W; Sektor 2 (U+,Vz,W−) → pantau V; Sektor 3 (Uz,V+,W−) → pantau U; dan berulang bergantian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor 1.000 Hz listrik (periode 1.000 μs), satu sektor berdurasi 166,7 μs; zero-crossing terjadi di tengah sektor (83,3 μs), sehingga MCU harus menunggu tunda 30° = 83,3 μs sebelum pindah ke sektor berikut. Latihan: Hitung durasi tunda 30° listrik bila f_e = 500 Hz (hasil: 166,7 μs).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rangkaian penapis dan blanking time diuraikan di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung dari komutasi sensored menuju sensorless di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang logika interupsi komparator pada fasa yang sedang aktif disuplai alih-alih fasa yang mengambang.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Status Ilegal (Fault State) pada Sensor Hall</h3></summary>
  <p><strong>Catatan:</strong> Merancang prosedur keamanan ketika kode Hall menunjukkan 000 atau 111 pada konfigurasi 120°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memrogram rutinitas fail-safe agar inverter langsung mematikan seluruh gerbang MOSFET saat kabel Hall putus.</p>
  <h4>Poin bahasan</h4><p>Penyebab kode ilegal 000: kabel GND/V_logic putus atau seluruh output tertarik LOW [S2]; penyebab 111: kabel sinyal putus sehingga resistor pull-up menarik HIGH [S1]; aksi proteksi wajib mematikan Q1–Q6 (all-off/coast) dan menyalakan bendera fault [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Fault Flag = bit penanda kesalahan sistem; Coast = semua sakelar OFF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Debounce fault: konfirmasi kode 000/111 bertahan ≥ 3 pembacaan berturut-turut (atau ~50 μs) untuk membedakan gangguan EMI sesaat dari putusnya kabel nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika salah satu sensor Hall terlepas akibat getaran motor, output selalu terbaca 1 (misal kode 111 saat dua lainnya HIGH); rutinitas fault mendeteksinya dan memutus PWM dalam di bawah 100 μs. Latihan: Mengapa tindakan 'brake' (menyalakan semua LS) berisiko tinggi saat terjadi kode ilegal?</p>
  <h4>Batas Cakupan</h4><p>Hanya logika perangkat lunak keamanan dasar; standar SIL/ISO 26262 EV tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan ke bab proteksi ESC (Bab 13) dan pelacakan masalah (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kode 000/111 dalam blok switch-case sehingga sakelar tetap terkunci pada kondisi arus DC tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Arus Bebas (Freewheeling) dan Dioda Tubuh MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalur pelarian arus induktansi belitan setiap kali sakelar komutasi dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi dioda tubuh (body diode) dan perlunya synchronous rectification untuk menekan panas.</p>
  <h4>Poin bahasan</h4><p>Sifat induktor menolak perubahan arus mendadak (v = L·di/dt) [S4]; lonjakan tegangan induktif mengalir balik melalui dioda tubuh MOSFET menuju V_bus [S1]; kerugian daya dioda (V_f · I) dibandingkan konduksi kanal MOSFET (I² · R_ds,on) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_f = tegangan maju dioda tubuh (~0,7–1,0 V); R_ds,on = resistansi kanal aktif MOSFET (mΩ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan rugi freewheeling: P_diode = V_f · I vs P_sync = I² · R_ds,on.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada arus 20 A, rugi pada dioda tubuh (V_f = 0,8 V) adalah 0,8 × 20 = 16,0 W, sedangkan jika diaktifkan synchronous rectification pada MOSFET R_ds,on = 5 mΩ, ruginya hanya 20² × 0,005 = 2,0 W (turun 87,5%!). Latihan: Hitung arus batas di mana rugi synchronous (R_ds,on = 8 mΩ) sama dengan rugi dioda (V_f = 0,8 V) (hasil: 100 A).</p>
  <h4>Batas Cakupan</h4><p>Belum masuk ke pemilihan kapasitor snubber atau layout MOSFET di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung efisiensi switching ESC pada Bab 7 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi panas pada dioda tubuh saat merancang heatsink ESC yang tidak memakai mode synchronous PWM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perangkat Keras Inverter Tiga Fasa dan Driver Gerbang (ESC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkat keras elektronika daya: MOSFET, driver gerbang bootstrap, dead-time, kapasitor bus DC, dan tata letak arus tinggi.</p>
  <details>
  <summary><h3>A. Pemilihan MOSFET: Rating Tegangan, R_ds(on), dan Muatan Gerbang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria teknik memilih MOSFET N-channel jembatan tiga fasa sesuai tegangan baterai dan arus puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung margin tegangan minimum, rugi konduksi, dan kebutuhan pendinginan MOSFET.</p>
  <h4>Poin bahasan</h4><p>Aturan derating tegangan V_DS ≥ 1,5–2,0 × V_bus,max untuk menahan ringing induktif [S4]; rugi konduksi P_cond = I_rms² · R_ds(on) [S5]; trade-off antara R_ds(on) rendah dan muatan gerbang Q_g pada frekuensi PWM tinggi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>V_DS = tegangan drain-source maks (V); Q_g = total gate charge (nC); f_PWM = frekuensi switching (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya penggerak gerbang total (6 MOSFET): P_gate = 6 · Q_g · V_gs · f_PWM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ESC untuk baterai 6S (maks 25,2 V) membutuhkan MOSFET minimal V_DS = 40 V–60 V; bila 6 MOSFET memiliki Q_g = 45 nC, V_gs = 12 V, dan f_PWM = 32 kHz, maka P_gate = 6 × 45e-9 × 12 × 32.000 = 0,104 W. Latihan: Tentukan rating V_DS aman untuk baterai EV 72 V nominal (maks 84 V penuh) dengan margin 1,5× (hasil: ≥ 126 V, pilih kelas 150 V).</p>
  <h4>Batas Cakupan</h4><p>Rugi switching rise/fall penuh dihitung dengan parameter kurva datasheet pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan efisiensi inverter pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih MOSFET ber-rating 30 V untuk baterai 6S (25,2 V) sehingga jebol seketika oleh lonjakan switching.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Bootstrap pada Driver Gerbang High-Side</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tegangan gerbang MOSFET atas dinaikkan di atas V_bus menggunakan dioda dan kapasitor bootstrap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitas kapasitor bootstrap agar tidak habis saat siklus duty cycle tinggi.</p>
  <h4>Poin bahasan</h4><p>MOSFET N-channel sisi atas membutuhkan V_G sekitar 10–12 V di atas tegangan source (V_bus) [S1]; pengisian ulang kapasitor C_boot terjadi saat MOSFET sisi bawah aktif [S1]; batas duty cycle maksimum di bawah 100% (umumnya 95–98%) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>C_boot = kapasitor bootstrap (μF); ΔV_boot = penurunan tegangan yang diizinkan (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_boot ≥ (Q_g + I_q · t_on,max) / ΔV_boot (tambahkan margin 5–10× untuk arus bocor dan kestabilan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Q_g = 45 nC, arus quiescent driver I_q = 100 μA, t_on,max = 1 ms, dan ΔV_boot = 0,5 V: C_boot ≥ (45e-9 + 100e-6 × 0,001) / 0,5 = 0,29 μF → gunakan kapasitor keramik X7R 2,2 μF–4,7 μF. Latihan: Apa yang terjadi pada MOSFET atas jika firmware mengunci PWM pada 100% duty cycle selama 1 detik?</p>
  <h4>Batas Cakupan</h4><p>Untuk aplikasi 100% duty cycle kontinu, dibutuhkan charge pump atau catu daya terisolasi terpisah.</p>
  <h4>Keterkaitan</h4><p>Kritis bagi kestabilan switching Bab 8 (PWM) dan manajemen panas Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor elektrolitik ESR tinggi alih-alih keramik X7R di dekat pin driver bootstrap.</p>
  </details>
  <details>
  <summary><h3>C. Dead-Time dan Pencegahan Shoot-Through</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jeda tunda wajib antara pemadaman satu MOSFET dan penyalaan pasangan sakelarnya dalam satu lengan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai dead-time ideal agar aman dari hubung singkat namun tidak merusak bentuk gelombang.</p>
  <h4>Poin bahasan</h4><p>Keterlambatan penyalaan/pemadaman (t_on/t_off) MOSFET nyata [S1]; penyisipan dead-time (100 ns–1.000 ns) oleh periferal PWM atau IC driver [S2]; efek dead-time terlalu panjang: distorsi tegangan dan rugi dioda tubuh meningkat [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_d = dead-time (ns); t_off,max = waktu padam maksimum datasheet (ns).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_d ≥ (t_off,max − t_on,min) + margin keamanan (tipikal 150–300 ns untuk MOSFET tegangan rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MOSFET memiliki t_off,max = 120 ns dan t_on,min = 30 ns; batas bawah dead-time adalah 90 ns, sehingga dipilih t_d = 250 ns. Pada f_PWM = 24 kHz (periode 41,67 μs), dead-time hanya menyita 2×0,25 / 41,67 = 1,2% periode. Latihan: Hitung persentase waktu mati bila t_d = 1 μs diterapkan pada f_PWM = 100 kHz (hasil: 20% — terlalu besar!).</p>
  <h4>Batas Cakupan</h4><p>Optimalisasi adaptif dead-time berbasis sensor tegangan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada konfigurasi timer PWM mikrokontroler Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengatur dead-time = 0 ns di register timer sehingga memicu ledakan MOSFET di uji coba pertama.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitor Bus DC (Low-ESR) dan Penekanan Riak Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas dan rating arus riak kapasitor bulk yang wajib terpasang sedekat mungkin dengan terminal inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencegah lonjakan tegangan bus akibat induktansi kabel baterai yang panjang.</p>
  <h4>Poin bahasan</h4><p>Induktansi parasitik kabel baterai memicu lonjakan tegangan V = L·di/dt saat arus dipotong [S4]; kapasitor elektrolitik low-ESR + keramik paralel sebagai penyangga pulsa arus PWM [S5]; risiko overheating kapasitor bila arus riak RMS terlampaui [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_cap,rms = arus riak efektif pada kapasitor (A); ESR = Equivalent Series Resistance (mΩ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi riak arus kapasitor 6-langkah (duty D): I_cap,rms ≈ I_load · √(D · (1 − D)), maksimum di D = 0,5 sebesar 0,5 · I_load.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ESC drone arus beban I_load = 40 A di duty 50%, arus riak I_cap,rms ≈ 20 A; kapasitor elektrolitik low-ESR 1.000 μF harus memiliki rating ripple atau dibagi paralel (misal 2× 470 μF/35 V) dengan ESR rendah. Latihan: Hitung lonjakan daya panas P = I² · ESR pada satu kapasitor bila ESR = 25 mΩ dan I_rms = 10 A (hasil: 2,5 W).</p>
  <h4>Batas Cakupan</h4><p>Topologi filter EMI input LC multipel untuk standar otomotif dibahas singkat di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan perangkat keras sebelum uji daya penuh pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang kabel baterai lebih dari 20 cm tanpa menambah bank kapasitor low-ESR tambahan di sisi ESC.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Arus (Shunt Resistor dan Op-Amp/CSA)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan lokasi resistor shunt (low-side tunggal, tiga lengan, dan inline fasa) untuk proteksi arus lebih dan kontrol torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai resistor shunt dan penguatan Current Sense Amplifier (CSA) tanpa panas berlebih.</p>
  <h4>Poin bahasan</h4><p>Resistor shunt presisi 1 mΩ–10 mΩ dengan toleransi 1% [S1]; konfigurasi single-shunt (sederhana) vs 3-shunt (ideal FOC) [S3]; batasan disipasi daya I²·R_shunt pada beban kontinu [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_shunt = resistansi sensor arus (Ω); G = gain penguat CSA (V/V); V_ADC,max = batas penuh ADC (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>G = V_ADC,max / (I_max · R_shunt) (kurangi untuk offset tengah bila arus bolak-balik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk arus puncak 30 A dengan R_shunt = 2 mΩ, tegangan shunt hanya 60 mV; pada ADC 3,3 V gunakan gain CSA G = 50 V/V sehingga keluaran mencapai 3,00 V. Disipasi panas shunt = 30² × 0,002 = 1,8 W (pilih resistor 3 W atau 5 W!). Latihan: Hitung nilai tegangan keluaran CSA pada arus 15 A dengan R_shunt = 5 mΩ dan G = 20 V/V (hasil: 1,50 V).</p>
  <h4>Batas Cakupan</h4><p>Detail isolasi galvanis sensor arus Hall-effect (misal untuk EV tegangan tinggi) di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memberikan sinyal umpan balik proteksi arus lebih pada Bab 13 dan kontrol torsi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kabel GND panjang dari resistor shunt ke ADC sehingga tercampur offset tegangan jatuh tanah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Teknik Modulasi PWM dan Pengendalian Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan skema penyalaan PWM enam langkah, pemilihan frekuensi carrier, dan dampaknya terhadap rugi arus serta derau.</p>
  <details>
  <summary><h3>A. Skema H_PWM–L_ON vs H_ON–L_PWM dan Bipolar PWM</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi pengalihan sinyal PWM pada lengan aktif High-Side dan Low-Side dalam mode 6-langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pola modulasi PWM sesuai kemudahan bootstrap dan riak arus motor.</p>
  <h4>Poin bahasan</h4><p>H_PWM–L_ON menjaga MOSFET bawah menyala penuh 120° sementara atas dipotong PWM [S1]; H_ON–L_PWM memudahkan sensing back-EMF di sisi atas tetapi butuh perhatian kapasitor bootstrap [S2]; PWM komplementer (synchronous) menekan panas dioda tubuh [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>D = duty cycle (0–100%); V_eff = tegangan efektif rata-rata motor ≈ D · V_bus.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_avg = D · V_bus; kecepatan ideal motor berbanding lurus dengan duty cycle (n ≈ D · K_v · V_bus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 1.000 Kv pada bus 24 V dijalankan pada D = 37,5%; tegangan rata-rata V_avg = 0,375 × 24 = 9,0 V sehingga kecepatan tanpa beban ≈ 9.000 rpm. Latihan: Tentukan duty cycle untuk mendapatkan kecepatan tanpa beban 4.500 rpm pada motor 750 Kv dicatu 12 V (hasil: 50%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modulasi SVPWM vektor yang termasuk ranah Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengaturan inti pada register timer PWM mikrokontroler.</p>
  <h4>Kesalahan umum</h4><p>Memilih H_ON–L_PWM pada motor ber-resistansi sangat rendah tanpa mengkompensasi derau pengukuran.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Frekuensi Carrier PWM dan Riak Arus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung hubungan frekuensi PWM terhadap induktansi motor dan ambang pendengaran manusia (20 kHz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan frekuensi PWM optimal antara kebisingan akustik, riak arus, dan panas switching.</p>
  <h4>Poin bahasan</h4><p>Rentang pendengaran manusia hingga 20 kHz menyebabkan motor berdering bila f_PWM = 8–16 kHz [S4]; pemilihan 24–48 kHz untuk operasi senyap atau motor drone ber-induktansi rendah [S5]; peningkatan rugi switching seiring naiknya f_PWM [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔI_pp = riak arus puncak-ke-puncak (A); L_LL = induktansi fase-ke-fase (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan riak arus puncak (di D = 0,5): ΔI_pp ≈ V_bus / (4 · L_LL · f_PWM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor drone memiliki L_LL = 25 μH pada baterai 16 V; pada f_PWM = 16 kHz, ΔI_pp = 16 / (4 × 25e-6 × 16.000) = 10,0 A (terlalu kasar!); saat dinaikkan ke 48 kHz, ΔI_pp turun menjadi 3,33 A. Latihan: Hitung riak arus motor e-bike L_LL = 400 μH pada 48 V dan f_PWM = 20 kHz (hasil: 1,5 A).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek kulit (skin effect) kawat pada frekuensi switching di atas 100 kHz.</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan kinerja akustik dan efisiensi ESC pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan f_PWM = 1 kHz untuk motor drone ber-induktansi mikrohenry sehingga memicu saturasi arus.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Duty Cycle dengan Kecepatan dan Kompensasi Tegangan Baterai</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana penurunan tegangan baterai LiPo saat dikosongkan mengubah kecepatan motor pada duty tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang kompensasi feedforward tegangan bus agar respons kecepatan konsisten.</p>
  <h4>Poin bahasan</h4><p>Penurunan tegangan baterai 4S dari penuh 16,8 V ke kosong 13,2 V (−21,4%) [S5]; penyesuaian D_new = D_cmd × (V_nom / V_meas) agar V_eff stabil [S4]; batasan saturasi duty maksimum saat baterai lemah [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_nom = tegangan referensi nominal (V); V_meas = hasil pembacaan ADC bus DC (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>D_out = clamp(D_ref · V_nom / V_meas, 0, D_max).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat baterai 4S masih 16,8 V, target V_eff = 10,0 V membutuhkan D = 59,5%; ketika baterai turun ke 13,2 V, kompensasi feedforward menaikkan D menjadi 10,0 / 13,2 = 75,8% secara otomatis. Latihan: Hitung kecepatan motor bila tanpa kompensasi duty tetap 60% saat baterai turun dari 16,8 V ke 14,0 V (kecepatan turun 16,7%).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada feedforward bus DC; kontrol loop tertutup PID ada di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan stabilitas respons penerbangan drone (Bab 16) saat baterai melemah.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembagian V_nom / V_meas tanpa menjaga batas bawah V_meas (mencegah error pembagian nol).</p>
  </details>
  <details>
  <summary><h3>D. Soft-Start dan Pembatas Slew Rate Duty Cycle</h3></summary>
  <p><strong>Catatan:</strong> Mencegah arus lonjakan awal (inrush current) yang besar saat motor diperintahkan langsung ke kecepatan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan algoritma ramp duty cycle berbasis timer agar arus start tetap aman bagi ESC.</p>
  <h4>Poin bahasan</h4><p>Saat diam (ω = 0), GGL balik E = 0 sehingga arus start dibatasi hanya oleh I = V_eff / R_LL [S5]; pembatasan laju perubahan dD/dt (ramp rate) per milidetik [S2]; contoh konfigurasi soft-start kipas dan pompa [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_ramp = waktu akselerasi dari 0% ke 100% duty (ms); I_start = arus start awal (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas arus start awal: D_initial ≤ (I_max · R_LL) / V_bus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan R_LL = 0,4 Ω pada V_bus = 24 V memiliki arus stall langsung 60 A; bila ESC dibatasi 15 A, duty awal maksimal D_initial ≤ (15 × 0,4) / 24 = 25% lalu dinaikkan perlahan selama 500 ms. Latihan: Hitung laju kenaikan duty per ms bila motor harus naik dari 0% ke 80% dalam 400 ms (hasil: 0,2%/ms).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan profil torsi akselerasi dinamis berbasis beban inersia.</p>
  <h4>Keterkaitan</h4><p>Bekerja berdampingan dengan proteksi arus lebih pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kenaikan step 0% ke 100% sekaligus pada motor besar hingga memicu tripping proteksi catu daya.</p>
  </details>
  <details>
  <summary><h3>E. Sinyal Input ESC Standar (PWM 50 Hz, OneShot, DShot)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan protokol perintah kecepatan standar yang dipakai pada ESC hobi, drone, dan sistem tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan protokol analog lebar pulsa terhadap protokol digital tahan derau DShot.</p>
  <h4>Poin bahasan</h4><p>PWM servo standar 50 Hz (1.000 μs = 0%, 2.000 μs = 100%) [S5]; protokol digital cepat DShot150/300/600 dengan bit CRC 4-bit anti-error [S5]; kalibrasi titik minimum dan maksimum throttle [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>DShot = Digital Shot; CRC = Cyclic Redundancy Check; frame 16-bit (11 bit throttle + 1 telemetri + 4 CRC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Durasi satu frame DShot600 (600 kbit/s) = 16 / 600.000 = 26,67 μs (jauh lebih cepat dibanding 20.000 μs pada PWM 50 Hz!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PWM 50 Hz, laju pembaruan perintah hanya 50 Hz (jeda 20 ms); pada DShot300 (300 kbit/s), frame 16-bit hanya butuh 53,3 μs sehingga mendukung loop kendali drone hingga 8 kHz. Latihan: Hitung berapa kali lebih cepat DShot600 dibanding PWM 50 Hz dari sisi durasi pengiriman perintah (hasil: 750×).</p>
  <h4>Batas Cakupan</h4><p>Protokol CAN bus/LIN otomotif untuk EV dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Penghubung kendali luar menuju ESC pada studi kasus drone Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan motor drone tanpa melakukan verifikasi arming/disarming bit nol terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Komutasi Sensorless dengan Deteksi Back-EMF Zero-Crossing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas metode menghilangkan sensor Hall melalui deteksi titik potong nol GGL balik, blanking time, dan sekuens start-up buta.</p>
  <details>
  <summary><h3>A. Prinsip Deteksi Titik Potong Nol (Zero-Crossing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tegangan fasa mengambang dibandingkan dengan titik netral virtual V_bus/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung keterkaitan waktu deteksi zero-crossing terhadap sudut tunda 30° listrik komutasi.</p>
  <h4>Poin bahasan</h4><p>Saat satu fasa mengambang (Hi-Z), GGL baliknya melintasi garis tengah V_bus/2 [S1]; komparator analog atau ADC sampel sinkron membaca tanda silang [S2]; keharusan menunda 30° listrik (setengah durasi sektor) sebelum melakukan switching berikutnya [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_sector = durasi satu sektor 60° listrik (μs); t_delay = T_sector / 2 (30° listrik).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_sector diukur dari dua zero-crossing berturut-turut; komutasi berikutnya dijadwalkan tepat pada t_ZC + (T_sector / 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika selang waktu antar zero-crossing adalah 200 μs (berarti T_sector = 200 μs, f_e = 833,3 Hz), maka komutasi wajib dieksekusi tepat 100 μs setelah ZC terdeteksi. Latihan: Hitung frekuensi listrik jika T_sector tercatat 1,2 ms (hasil: 138,9 Hz).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode observer fluks magnetik (di luar cakupan 6-langkah sensorless).</p>
  <h4>Keterkaitan</h4><p>Menggantikan sinyal sensor Hall Bab 5 untuk aplikasi hemat biaya dan ruang.</p>
  <h4>Kesalahan umum</h4><p>Melakukan komutasi seketika pada saat zero-crossing tanpa tunda 30° sehingga torsi turun drastis dan efisiensi anjlok.</p>
  </details>
  <details>
  <summary><h3>B. Blanking Time (Demagnetisasi Arus Fasa)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi lonjakan tegangan palsu (flyback spike) tepat setelah sakelar satu fasa dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan durasi blanking time agar komparator tidak salah mendeteksi ZC di awal sektor.</p>
  <h4>Poin bahasan</h4><p>Setelah MOSFET diputus, arus induktif mengalir singkat lewat dioda tubuh menghasilkan tegangan terpotong mendekati 0 V atau V_bus [S2]; durasi demagnetisasi tergantung arus I dan induktansi L [S1]; penggunaan blanking window perangkat lunak [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>t_demag = waktu peluruhan arus freewheeling (μs); t_blank = jendela pengabaian sinyal komparator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi waktu demagnetisasi: t_demag ≈ (L_LL · I) / V_bus; setel t_blank = 15%–25% dari durasi sektor saat ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan L_LL = 100 μH membawa arus 10 A pada V_bus = 20 V; maka t_demag ≈ (100e-6 × 10) / 20 = 50 μs. Jika T_sector = 300 μs, setel blanking minimal 50–60 μs. Latihan: Apa risikonya jika blanking time dikunci terlalu panjang (misal 60% T_sector)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada PWM 120° standar; mode 150° mempersempit jendela blanking [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi filter penapis noise di Subbab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan interupsi komparator pada 0 μs tepat saat sakelar dimatikan sehingga memicu komutasi liar.</p>
  </details>
  <details>
  <summary><h3>C. Filter RC dan Sinkronisasi Sampel PWM</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cara membaca GGL balik saat MOSFET ON (mengurangi noise switching) vs saat MOSFET OFF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jaringan penapis RC dan memilih titik waktu sampling ADC agar terhindar dari ringing.</p>
  <h4>Poin bahasan</h4><p>Pada mode sampling saat PWM-ON, tegangan netral = V_bus/2 langsung digunakan [S1]; pergeseran fasa filter RC menyebabkan titik ZC terlambat dan harus dikompensasi pada kecepatan tinggi [S2]; proteksi dioda klem untuk input komparator [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>φ_RC = arctan(f_e / f_c); f_c = 1 / (2π · R · C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih f_c penapis BEMF minimal 5–8× lebih tinggi dari f_e,max agar pergeseran fasa φ_RC tetap kecil di bawah 10°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penapis BEMF R = 10 kΩ, C = 2,2 nF memiliki f_c = 7,23 kHz; pada f_e = 1 kHz, keterlambatan sudut hanya arctan(1 / 7,23) = 7,87° listrik (cukup dikompensasi sedikit dengan pengurangan t_delay!). Latihan: Hitung pergeseran fasa tersebut bila f_e melonjak ke 2 kHz (hasil: 15,46° listrik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik sensing virtual grounding tingkat lanjut berbasis FPGA.</p>
  <h4>Keterkaitan</h4><p>Digunakan saat kalibrasi timing advance pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor filter BEMF tanpa menghitung lag fasa pada rpm tinggi sehingga motor 'stall' mendadak.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Start-Up Tiga Tahap (Align, Ramp, Handover)</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah utama sensorless: ketiadaan sinyal back-EMF saat motor diam (ω = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang sekuens start-up terbuka (open-loop) sebelum menyerahkan kendali ke deteksi BEMF.</p>
  <h4>Poin bahasan</h4><p>Tahap 1 Align: aktifkan satu pasangan fasa singkat pada arus rendah untuk mengunci posisi rotor [S2]; Tahap 2 Open-Loop Ramp: putar tabel 6-langkah dengan timer yang makin cepat (acceleration ramp) [S2]; Tahap 3 Handover: beralih ke loop ZC setelah sinyal BEMF melampaui ambang kebal derau [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>t_align = durasi penguncian awal (ms); f_handover = frekuensi listrik peralihan ke closed-loop (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Umumnya peralihan aman terjadi saat kecepatan mencapai 5%–15% rating atau E_pk ≥ 0,5–1,0 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan K_e = 0,02 V·s/rad membutuhkan minimal E_pk = 0,6 V untuk ZC stabil; maka kecepatan handover ω = 0,6 / 0,02 = 30 rad/s (≈ 286,5 rpm). Dengan p = 4, f_handover = (4 × 286,5) / 60 = 19,1 Hz. Latihan: Mengapa tahap Align diperlukan sebelum memulai open-loop ramp?</p>
  <h4>Batas Cakupan</h4><p>Metode IPD (Inductive Position Detection) dengan pulsa pendek untuk start bebas mundur dibahas singkat sebagai opsi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kegagalan start-up sensorless dengan diagnostik Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mempercepat open-loop ramp terlalu cepat pada beban inersia besar sehingga rotor tertinggal dan gagal sync.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Sensorless pada Kecepatan Rendah dan Beban Berubah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria desain objektif kapan wajib memakai sensor Hall atau beralih ke teknik kontrol lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan secara tepat antara arsitektur sensored dan sensorless berdasarkan aplikasi.</p>
  <h4>Poin bahasan</h4><p>Amplitudo BEMF berbanding lurus dengan kecepatan sehingga hilang di dekat 0 rpm [S1]; rentan kehilangan sinkronisasi (desync) saat terjadi beban kejut mendadak di putaran rendah [S5]; aplikasi ideal sensorless: kipas, pompa, drone [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>SNR_BEMF = rasio sinyal GGL balik terhadap derau switching (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi: Beban berubah cepat + start torsi tinggi (EV, e-bike, robotika) → wajib Sensored; Beban kuadratik mulus (kipas, baling-baling) → ideal Sensorless.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skuter listrik yang sering menanjak dari berhenti penuh (0 rpm) dengan beban pengendara 90 kg, sensorless tidak mampu menghasilkan torsi penuh saat start; wajib memakai sensor Hall 120°. Latihan: Berikan dua contoh produk rumah tangga yang berhasil memakai BLDC sensorless secara andal.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas sensorless FOC dengan sliding mode observer.</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan desain studi kasus drone (Bab 16) vs EV (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan kontroler sensorless murah pada kendaraan listrik sehingga roda hanya bergetar mundur-maju di tanjakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kendali Loop Tertutup Kecepatan, Arus, dan Torsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan kendali bertingkat (cascade control) memakai PID kecepatan luar dan pembatas arus dalam.</p>
  <details>
  <summary><h3>A. Arsitektur Cascade Control: Loop Arus Dalam dan Kecepatan Luar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan memisahkan regulasi arus (torsi cepat) dari regulasi kecepatan (lambat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram blok kendali bertingkat dan menetapkan perbandingan bandwidth keduanya.</p>
  <h4>Poin bahasan</h4><p>Loop arus (dalam) bekerja sangat cepat (10–20 kHz) untuk membatasi torsi dan melindungi MOSFET [S3]; loop kecepatan (luar) bekerja lebih lambat (200 Hz–1 kHz) mengeluarkan referensi arus I_ref [S3]; pemisahan bandwidth mencegah osilasi saling ganggu [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>BW_i = bandwidth loop arus (Hz); BW_ω = bandwidth loop kecepatan (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan teknik praktis: BW_i ≥ 5 hingga 10 × BW_ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika loop arus dirancang ber-bandwidth 1.000 Hz, maka loop kecepatan sebaiknya dijaga di bawah 100–200 Hz (misal 150 Hz, rasio 6,67×). Latihan: Sebutkan dua keuntungan memakai loop arus dalam dibanding langsung menyambung PID kecepatan ke duty PWM.</p>
  <h4>Batas Cakupan</h4><p>Analisis diagram Bode dan tempat kedudukan akar penuh berada di luar cakupan buku motor dasar.</p>
  <h4>Keterkaitan</h4><p>Memakai pembacaan arus dari Bab 7E dan kecepatan dari Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengatur konstanta integral loop kecepatan terlalu agresif hingga menyebabkan lonjakan arus melewati rating ESC.</p>
  </details>
  <details>
  <summary><h3>B. Tuning Praktis PI Kecepatan dengan Anti-Windup</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran suku Proporsional (K_p) dan Integral (K_i) beserta perlindungan kejenuhan output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan algoritma PI diskrit dengan clamping anti-windup pada mikrokontroler.</p>
  <h4>Poin bahasan</h4><p>Suku P merespons galat kecepatan seketika; suku I menghilangkan galat keadaan tunak (steady-state error) [S4]; fenomena windup saat output terkunci pada batas duty 100% atau arus maks [S3]; implementasi back-calculation atau clamping sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>e[k] = ω_ref[k] − ω_meas[k]; T_s = periode sampling kontrol (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>u[k] = K_p · e[k] + I[k]; I[k] = clamp(I[k−1] + K_i · T_s · e[k], −I_lim, +I_lim).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan K_p = 0,05, K_i = 0,8, T_s = 0,005 s (200 Hz), dan e = 100 rpm: keluaran proporsional = 5,0 dan tambahan integral per langkah = 0,8 × 0,005 × 100 = 0,4. Latihan: Jelaskan gejala fisik yang terjadi pada motor ketika akumulator integral terus menumpuk saat rotor ditahan macet.</p>
  <h4>Batas Cakupan</h4><p>Suku Derivatif (D) umumnya tidak dipakai pada pembacaan Hall 60° karena memperkuat derau diferensiasi.</p>
  <h4>Keterkaitan</h4><p>Diterapkan dalam pengendali kecepatan konstan pada kipas industri dan spindle.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta K_d tinggi pada sinyal kecepatan Hall yang kasar sehingga output PWM bergetar keras.</p>
  </details>
  <details>
  <summary><h3>C. Kendali Torsi (Arus Konstan) untuk Aplikasi Traksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pedal gas kendaraan listrik sebaiknya memerintahkan arus (torsi) alih-alih kecepatan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang kendali arus konstan menggunakan hubungan T = K_t · I.</p>
  <h4>Poin bahasan</h4><p>Pengendara merasakan respons akselerasi paling natural saat throttle mengontrol torsi [S5]; saat mendaki tanjakan, sistem tidak memaksa lonjakan daya secara tiba-tiba bila kecepatan dibatasi lembut [S4]; proteksi arus kontinu vs arus puncak singkat (boost).</p>
  <h4>Definisi &amp; notasi</h4><p>I_ref = referensi arus (A); T_ref = K_t · I_ref.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan throttle 0–100% (tegangan Hall throttle 0,8–4,2 V pada e-bike) menjadi I_ref antara 0 dan I_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: E-bike ber-motor K_t = 0,8 N·m/A dengan batas arus kontroler I_max = 25 A menghasilkan torsi puncak T_max = 0,8 × 25 = 20 N·m; pada bukaan throttle 40%, I_ref = 10 A (T = 8 N·m). Latihan: Hitung tegangan throttle linier pada bukaan 50% antara rentang 0,8 V hingga 4,2 V (hasil: 2,50 V).</p>
  <h4>Batas Cakupan</h4><p>Fitur regenerasi rem dinamis dibahas terpisah pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti logika berkendara pada studi kasus EV dan e-bike (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memetakan posisi tuas gas e-bike langsung ke duty cycle tetap sehingga ban belakang selip keras saat gas dibuka.</p>
  </details>
  <details>
  <summary><h3>D. Batas Arus Dinamis dan Pembatasan Daya Baterai</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arus fasa motor (I_phase) dari arus yang ditarik dari baterai (I_battery) pada mode buck inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencegah tripping BMS baterai akibat tingginya arus fasa saat duty cycle rendah.</p>
  <h4>Poin bahasan</h4><p>Pada kondisi duty cycle D rendah, berlaku hubungan daya ideal V_bus · I_bat ≈ V_motor · I_phase → I_phase ≈ I_bat / D [S4]; artinya 10 A di baterai bisa berubah menjadi 40 A di fasa motor pada D = 25% [S5]; perlunya batas ganda: batas I_bat (melindungi baterai) dan batas I_phase (melindungi MOSFET/torsi) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_bat = arus keluaran baterai (A); I_phase = arus lilitan fasa (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_phase ≈ I_bat / D (mengabaikan rugi kecil inverter).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika baterai dibatasi BMS pada I_bat = 20 A dan motor sedang merayap di D = 20% (0,2), maka arus fasa ideal dapat mencapai 20 / 0,2 = 100 A! Oleh sebab itu wajib ditambahkan batas perangkat keras I_phase_max (misal 45 A). Latihan: Pada D = 80% dan I_phase = 30 A, berapakah arus baterai yang ditarik (hasil: 24 A)?</p>
  <h4>Batas Cakupan</h4><p>Rugi switching ditambahkan sekitar 3–8% saat estimasi akurat.</p>
  <h4>Keterkaitan</h4><p>Sangat penting bagi perlindungan BMS dan sekring EV di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus di kabel baterai selalu sama persis besarnya dengan arus di kabel fasa motor.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Beban Gesek Statis dan Deadband</h3></summary>
  <p><strong>Catatan:</strong> Menangani fenomena deadzone throttle serta gesekan awal (stiction) pada putaran rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan ambang hysteresis start/stop dan nilai feedforward gesekan Coulomb.</p>
  <h4>Poin bahasan</h4><p>Gaya gesek statis lebih besar dari gesekan kinetis [S4]; penerapan deadband 3%–5% pada input analog agar motor tidak merayap saat tuas dilepas [S4]; penambahan offset feedforward torsi minimum setelah keluar dari deadband.</p>
  <h4>Definisi &amp; notasi</h4><p>DB = deadband (%); I_ff = arus kompensasi gesekan konstan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>If |cmd| < DB: out = 0; else: out = sign(cmd) · (I_ff + scale · (|cmd| − DB)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Potensiometer 12-bit (0–4.095) dengan deadband 5% (0–205) mengunci output motor tepat 0 A selama nilai di bawah 205 sehingga derau ADC ±5 LSB tidak pernah menggerakkan motor. Latihan: Hitung lebar deadband tegangan jika input throttle analog 0–3,3 V diberi deadband 4% di bawah (hasil: 0,132 V).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi backlash roda gigi kompleks.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kehalusan berkendara dan keamanan operasi pada Bab 17 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan deadband pada kendali analog sehingga motor bergetar diam di kecepatan nol saat terhubung catu daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Penggerak Sinusoidal vs Trapesium (Gambaran FOC Dasar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan modulasi trapesium enam langkah terhadap drive sinusoidal 180° dan mengenalkan konsep dasar FOC sebagai konteks.</p>
  <details>
  <summary><h3>A. Perbedaan Gelombang Arus Trapesium 120°, 150°, dan Sinusoidal 180°</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan langsung sudut konduksi, bentuk arus fasa, dan spektrum kebisingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi konduksi berdasarkan kebutuhan efisiensi, biaya MCU, dan suara akustik.</p>
  <h4>Poin bahasan</h4><p>Trapesium 120° paling sederhana namun memicu riak torsi saat perpindahan sektor [S1]; mode 150° pseudo-sinusoidal memperpanjang konduksi untuk menurunkan riak namun mempersempit jendela BEMF [S1]; sinusoidal 180° mengalirkan arus kontinu di ketiga fasa untuk kehalusan gerak [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>120°/150°/180° = sudut listrik konduksi aktif tiap sakelar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan: 120° (2 fasa aktif, 1 Hi-Z) vs 180° (3 fasa aktif kontinu, tanpa Hi-Z).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kipas server rumah sakit yang mensyaratkan derau akustik di bawah 28 dBA, drive trapesium 120° digantikan drive sinusoidal 180° yang meredam harmonik switching torsi 6× f_e secara drastis. Latihan: Jelaskan mengapa mode sinusoidal 180° murni tidak bisa memakai deteksi zero-crossing Hi-Z sederhana seperti 120°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter EMI khusus.</p>
  <h4>Keterkaitan</h4><p>Merangkum perbandingan performa yang mendasari Bab 12 (riak torsi).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan mode 180° tanpa sensor resolusi memadai sehingga posisi arus meleset dari GGL balik.</p>
  </details>
  <details>
  <summary><h3>B. SPWM Tiga Fasa dan Peningkatan Tegangan Bus dengan Injeksi Harmonik ke-3</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana sinusoidal PWM (SPWM) dibentuk dari tabel lookup sinus dan keterbatasan pemanfaatan tegangan bus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan fasa maksimum pada SPWM murni dibandingkan injeksi harmonik ketiga (SVPWM ekuivalen).</p>
  <h4>Poin bahasan</h4><p>SPWM murni memanfaatkan tegangan bus puncak-ke-puncak maksimum hanya 86,6% (√3/2) dari kapasitas jembatan [S3]; penambahan harmonik ke-3 (1/6 amplitudo) atau metode Space Vector PWM menaikkan utilisasi tegangan sebesar +15,47% [S3]; pembatalan alami harmonik ke-3 pada sambungan terminal fase-ke-fase.</p>
  <h4>Definisi &amp; notasi</h4><p>m_a = indeks modulasi (0–1); V_LL,max(SPWM) = (√3/2) · V_bus ≈ 0,866 · V_bus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan SVPWM: V_LL,max = V_bus / √3 · √3 = V_bus (100% linear) — kenaikan √3/1,5 = 1,1547× (+15,47%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada V_bus = 48 V, SPWM murni hanya mampu memberi tegangan line-to-line sinusoidal maks 0,866 × 48 = 41,57 V puncak; dengan SVPWM naik menjadi 48,0 V puncak sehingga kecepatan atas motor naik +15,47%. Latihan: Hitung selisih kecepatan puncak motor 100 Kv jika dialihkan dari SPWM ke SVPWM pada baterai 36 V (hasil: 3.118 vs 3.600 rpm).</p>
  <h4>Batas Cakupan</h4><p>Penurunan algoritma sektor SVPWM penuh hanya diringkas sebagai wawasan arsitektural.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas kapasitas kecepatan kendaraan listrik di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan indeks modulasi SPWM melewati m_a = 1 (overmodulation) tanpa menyadari timbulnya harmonik distorsi.</p>
  </details>
  <details>
  <summary><h3>C. Kebutuhan Sensor Resolusi Tinggi untuk Sinusoidal Drive</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan resolusi sensor Hall 60° (dengan interpolasi) terhadap encoder magnetik/optik 12–14 bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resolusi sudut listrik yang diperlukan agar arus sinusoidal tetap sinkron.</p>
  <h4>Poin bahasan</h4><p>Sinusoidal murni membutuhkan sudut kontinyu minimal resolusi 1–2° listrik [S3]; interpolasi linear dari sensor Hall bekerja baik pada kecepatan stabil namun meleset saat akselerasi cepat [S1]; penggunaan encoder magnetik absolut (AS5600/AS5048A) 12–14 bit pada sistem modern [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Res = 360° / 2^n (n = jumlah bit encoder).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi sudut listrik = p × (360° / 2^n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Encoder magnetik 12-bit (4.096 count) memberi resolusi mekanis 360°/4.096 = 0,0879°; dipasang pada motor p = 7, resolusi sudut listriknya adalah 7 × 0,0879° = 0,615° listrik (sangat halus untuk sinusoidal!). Latihan: Tentukan berapa derajat resolusi listrik encoder 10-bit (1.024 count) pada motor p = 4 (hasil: 1,41° listrik).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan encoder optik inkremental industri kelas servo dipusatkan di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan perangkat umpan balik pada gimbal dan penggerak presisi.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor magnetik absolut terlalu jauh atau miring di luar sumbu poros sehingga menimbulkan galat non-linearitas.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Inti Field-Oriented Control (FOC) sebagai Pembanding</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran intuitif dekomposisi arus tiga fasa menjadi komponen fluks (I_d) dan pembentuk torsi (I_q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan FOC (kerangka d–q) terhadap drive trapesium tanpa tenggelam dalam teori PMSM.</p>
  <h4>Poin bahasan</h4><p>Transformasi Clarke (3-fasa a-b-c → α-β) dan Park (α-β → d-q berputar) [S3]; pemisahan kendali fluks (I_d = 0 untuk magnet permukaan) dan torsi (I_q maksimum) [S3]; keunggulan utama: riak torsi minimal, efisiensi tinggi, dan kebisingan sangat rendah [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>I_d = arus sumbu langsung (fluks); I_q = arus sumbu kuadratur (torsi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Torsi ideal motor rotor silinder: T = (3/2) · p · λ_m · I_q; daya termal diminimalkan dengan menjaga I_d = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila I_q = 10 A dan I_d = 0 A menghasilkan torsi 1,5 N·m, maka adanya komponen arus salah sudut I_d = 5 A meningkatkan arus total menjadi √(10² + 5²) = 11,18 A (+25% rugi panas I²R!) tanpa menambah torsi sama sekali. Latihan: Mengapa FOC membutuhkan dua sensor arus fasa sekaligus (atau tiga shunt), tidak cukup satu?</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan Buku 19, penurunan matriks d–q lengkap untuk PMSM disediakan sebagai kandidat buku tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup komparatif arsitektur drive sebelum masuk ke kualitas gerak (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap FOC hanya berarti gelombang tegangan sinus tanpa umpan balik arus tertutup di kerangka berputar.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Trapesium vs Sinusoidal vs FOC</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh parameter teknik (biaya MCU, sensor, efisiensi, derau, torsi) dalam satu kerangka keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi kontrol BLDC terbaik bagi proyek spesifik beserta justifikasi terukur.</p>
  <h4>Poin bahasan</h4><p>Evaluasi 5 dimensi: biaya BOM, kompleksitas firmware, tingkat riak torsi, kebisingan akustik, dan efisiensi kecepatan tinggi [S1][S3]; studi pemilihan lintas pasar (kipas murah vs e-bike vs drone balap vs alat medis) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>MCU = Microcontroller Unit; BOM = Bill of Materials.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor keputusan berbobot = Σ(w_i · skor_metode_i); bobot disesuaikan kebutuhan produk nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perancang skuter listrik kota memprioritaskan kebisingan rendah dan efisiensi tanjakan, sehingga memilih sinusoidal/FOC meski harga BOM kontroler naik sekitar 15% dibanding 6-langkah trapesium. Latihan: Tentukan strategi komutasi yang paling rasional untuk bor listrik tanpa kabel berbiaya ekonomis dan jelaskan dua alasannya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengambilan keputusan sistem, bukan perbandingan merek chip MCU.</p>
  <h4>Keterkaitan</h4><p>Panduan seleksi awal sebelum merancang ukuran sistem lengkap di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih FOC yang rumit dan mahal untuk aplikasi pompa air murah yang tidak sensitif kebisingan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Riak Torsi, Getaran, dan Akustik Motor BLDC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis sumber getaran mekanis dan suara dengung pada BLDC beserta metode peredaman secara magnetik maupun kendali.</p>
  <details>
  <summary><h3>A. Komponen Riak Torsi Komutasi Enam Langkah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi dan persentase riak torsi bawaan akibat perpindahan arus diskrit setiap 60° listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi riak komutasi 6× f_e dan membedakannya dari torsi cogging mekanis.</p>
  <h4>Poin bahasan</h4><p>Dalam mode 6-langkah ideal, puncak ke puncak torsi berayun sekitar 13,4% (1 − cos 30°) meskipun tanpa cogging [S1][S3]; distorsi tambahan saat arus tidak dapat naik seketika di belitan ber-induktansi besar [S3]; frekuensi riak selalu enam kali frekuensi listrik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_ripple = (T_max − T_min) / T_avg × 100%; f_ripple = 6 · f_e.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk motor dengan p pasangan kutub pada n rpm: f_ripple = 6 · (p · n / 60) = 0,1 · p · n Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor e-bike p = 8 berputar pada 300 rpm (f_e = 40 Hz) menghasilkan riak torsi komutasi pada f_ripple = 6 × 40 = 240 Hz (terdengar seperti dengung rendah saat menanjak). Latihan: Hitung f_ripple untuk motor drone 14 kutub (p = 7) pada 8.000 rpm (hasil: 5.600 Hz).</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis komponen komutasi fundamental; simulasi struktur casing akustik dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dampak langsung pilihan modulasi Bab 11 pada kualitas gerak.</p>
  <h4>Kesalahan umum</h4><p>Mengira dengung 6× f_e adalah kerusakan bantalan mekanis sehingga mengganti bearing tanpa mengecek driver.</p>
  </details>
  <details>
  <summary><h3>B. Torsi Cogging dan Pengaruh Geometri Magnet</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan interaksi tarikan pasif magnet rotor terhadap gigi stator meski tidak ada arus listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali cogging saat memutar poros dengan tangan dan menilai peran LCM(N_s, P).</p>
  <h4>Poin bahasan</h4><p>Cogging muncul karena kecenderungan magnet mencari posisi reluktansi minimum di depan gigi stator [S3]; berkurang tajam dengan kombinasi fractional-slot seperti 12N14P (LCM = 84) atau stator/magnet miring (skewing) [S5]; efek buruk pada gerak lambat gimbal dan HDD [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_cog = torsi tahanan tanpa arus (mN·m); LCM = kelipatan persekutuan terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi cogging saat berputar: f_cog = LCM(N_s, P) · (n / 60) Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor 12N14P (LCM = 84) yang berputar 600 rpm (10 rps), frekuensi cogging adalah 84 × 10 = 840 Hz; pada 9N6P (LCM = 18) hanya 180 Hz (lebih terasa getarannya). Latihan: Mengapa motor hard disk (HDD) harus memiliki torsi cogging serendah mungkin?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi sudut bukaan slot (slot opening) dengan software elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan konfigurasi slot-kutub Bab 3D dan aplikasi HDD Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira cogging dapat dihilangkan dengan menaikkan frekuensi PWM tanpa memodifikasi geometri atau kompensasi arus.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi Riak Komutasi via Modulasi Arus dan Skewing</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan teknik mekanis (skew stator/magnet) terhadap teknik elektronik (arus overlap/sinusoidal) untuk memperhalus gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pendekatan peredaman getaran yang seimbang dengan biaya produksi.</p>
  <h4>Poin bahasan</h4><p>Skewing 1 alur slot meredam harmonik cogging namun sedikit menurunkan GGL balik [S3]; perpanjangan jendela konduksi 150° atau arus sinusoidal menghilangkan lonjakan komutasi tajam [S1][S3]; kontrol arus loop cepat menstabilkan arus selama transisi sektor [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>α_skew = 360° / LCM(N_s, P) (sudut kemiringan optimal penekan harmonik cogging pertama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio pengurangan getaran ditentukan dari turunnya persentase puncak-ke-puncak T_ripple sebelum dan sesudah mitigasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 12N10P (LCM = 60) memiliki sudut skew optimal mekanis α_skew = 360° / 60 = 6,0° untuk meminimalkan cogging fundamental. Latihan: Sebutkan satu pengorbanan teknis saat menerapkan skewing magnet pada produksi massal.</p>
  <h4>Batas Cakupan</h4><p>Pemrograman kompensasi tabel lookup cogging aktif (anti-cogging) hanya disinggung sebagai opsi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perancangan kipas senyap, gimbal, dan EV penumpang.</p>
  <h4>Kesalahan umum</h4><p>Mengganti ESC dengan frekuensi PWM lebih tinggi untuk mengatasi bunyi getaran mekanis rotor yang tidak seimbang.</p>
  </details>
  <details>
  <summary><h3>D. Kebisingan Akustik PWM dan Resonansi Rangka</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sumber bunyi nada tinggi (whine) dari laminasi stator akibat eksitasi frekuensi switching inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggeser frekuensi carrier PWM keluar dari pita pendengaran sensitif untuk operasi senyap.</p>
  <h4>Poin bahasan</h4><p>Gaya magnetostriksi dan gaya tarik radial berfrekuensi f_PWM menggetarkan gigi stator seperti membran speaker [S4]; pita paling peka telinga manusia adalah 1–5 kHz [S4]; menaikkan f_PWM ke 24–48 kHz membuat motor nyaris tak terdengar [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>SPL = Sound Pressure Level (dBA); f_aud = 20 Hz–20 kHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan rugi switching proporsional f_PWM: cek rasio P_sw(48 kHz) / P_sw(16 kHz) ≈ 3,0× sebelum memilih frekuensi ultra-tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memindahkan f_PWM dari 12 kHz (dering melengking keras) ke 24 kHz menyingkirkan nada fundamental dari pendengaran dewasa sambil menjaga rugi switching naik hanya sekitar 2×. Latihan: Mengapa menaikkan f_PWM ke 150 kHz tidak dianjurkan untuk ESC e-bike berarus besar?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengukuran ruang anechoic sesuai ISO 3745.</p>
  <h4>Keterkaitan</h4><p>Bekerja berpasangan dengan pemilihan MOSFET Bab 7A dan frekuensi PWM Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dengung tajam konstan pada rpm berapa pun selalu berasal dari gesekan mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Penyeimbangan Dinamis Rotor pada Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya sentrifugal akibat ketidakseimbangan massa kecil rotor outrunner dan baling-baling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi batas getaran mekanis pada putaran di atas 10.000 rpm.</p>
  <h4>Poin bahasan</h4><p>Gaya sentrifugal F_c = m · e · ω² meningkat kuadratik terhadap kecepatan [S4]; pentingnya balancing dinamis dua bidang pada spindle HDD dan drone balap [S5]; risiko kegagalan dini bearing bila getaran tidak dikendalikan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>m = massa tak seimbang (kg); e = jari-jari eksentrisitas (m); ω = kecepatan sudut (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_c = m · e · (2π · n / 60)².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Massa kotoran kecil m = 0,2 g (2e-4 kg) menempel di pinggir bell outrunner r = 15 mm (0,015 m) pada 20.000 rpm (ω = 2.094 rad/s) menimbulkan gaya F_c = 2e-4 × 0,015 × 2.094² = 13,16 N (setara beban 1,34 kg!). Latihan: Hitung kenaikan gaya sentrifugal jika kecepatan dinaikkan dari 10.000 rpm menjadi 20.000 rpm (hasil: 4× lipat).</p>
  <h4>Batas Cakupan</h4><p>Prosedur balancing laboratorium ISO 1940-1 berada di luar cakupan kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi kualitas gerak pada Bab 12 sebelum perlindungan ESC di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan retak halus atau kotoran di sisi bell outrunner drone saat mendiagnosis getaran hebat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengereman Elektronik, Regeneratif, dan Proteksi Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang mekanisme penghentian motor (coast, plug braking, regenerative braking) serta lapisan proteksi arus, tegangan, dan suhu ESC.</p>
  <details>
  <summary><h3>A. Mode Berhenti: Coast, Dynamic Braking, dan Active Braking</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga respons penghentian putaran motor ketika perintah gas diturunkan ke nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih mode pengereman yang aman sesuai inersia beban dan kapasitas disipasi panas.</p>
  <h4>Poin bahasan</h4><p>Coast: mematikan semua MOSFET (Q1–Q6 OFF) agar roda meluncur bebas [S2]; Dynamic/Short-Brake: menyalakan ketiga MOSFET bawah (Q2, Q4, Q6 ON) untuk membuang energi kinetik menjadi panas belitan stator [S4]; Active/Complementary PWM braking: mengendalikan deselerasi aktif [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>E_k = ½ · J · ω² (energi kinetik rotor/beban, J); P_brake = E_k / t_stop (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada short-brake murni, arus puncak sesaat dibatasi oleh I_brake = (K_e · ω) / R_LL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rotor dengan inersia J = 0,02 kg·m² berputar 100 rad/s menyimpan E_k = 0,5 × 0,02 × 100² = 100 J; jika dihentikan merata dalam 2 detik oleh rem dinamis, daya pengereman rata-rata 50 W. Latihan: Mengapa short-brake mendadak pada kecepatan sangat tinggi berbahaya bagi MOSFET ber-rating arus kecil?</p>
  <h4>Batas Cakupan</h4><p>Sistem pengereman mekanis hidrolik/cakram kendaraan dibahas sebagai komplemen keselamatan saja.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada konfigurasi keselamatan EV (Bab 17) dan drone balap (damped light).</p>
  <h4>Kesalahan umum</h4><p>Menyalakan ketiga MOSFET bawah pada kecepatan puncak EV sehingga seluruh arus balik menumpuk di belitan tanpa kontrol.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Pengereman Regeneratif (Boost Charging ke Baterai)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana inverter tiga fasa berubah menjadi penyearah aktif boost untuk mengembalikan energi ke baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi regeneratif dan memverifikasi batas tegangan aman baterai.</p>
  <h4>Poin bahasan</h4><p>Saat kecepatan tinggi, GGL balik lebih kecil dari V_bus sehingga energi tidak otomatis mengalir balik lewat dioda; mode regen memanfaatkan induktansi belitan sebagai boost converter [S4]; pengembalian efisiensi jarak tempuh tipikal 5–15% di lalu lintas kota [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>η_regen = efisiensi pemulihan energi; V_ovp = ambang batas Over-Voltage Protection baterai (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_recovered = η_regen · ½ · m · (v_1² − v_2²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: E-bike + pengendara bermassa 100 kg mengerem dari 10 m/s (36 km/jam) ke 0 m/s menyimpan E_k = 5.000 J (1,39 Wh); pada efisiensi pemulihan 60%, energi yang kembali ke baterai = 3.000 J (0,83 Wh). Latihan: Mengapa pengereman regeneratif wajib dimatikan otomatis ketika baterai terisi penuh 100% (SOC = 100%)?</p>
  <h4>Batas Cakupan</h4><p>Rangkaian chopper resistor buang (braking resistor) untuk catu daya AC-DC dibahas singkat pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Kritis untuk optimasi jarak tempuh kendaraan listrik (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan regen saat memakai adaptor/catu daya laboratorium biasa sehingga tegangan bus melonjak merusak catu daya.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Arus Lebih (OCP) dan Hubung Singkat (Desat)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dua lapis proteksi arus: software limiting cepat dan hardware comparator latch untuk hubung singkat fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang ambang trip OCP agar MOSFET terlindungi dalam waktu mikrodetik.</p>
  <h4>Poin bahasan</h4><p>Pembacaan shunt atau sensing tegangan V_DS(on) untuk mendeteksi arus puncak abnormal [S1]; ambang proteksi hardware dipasang 120%–150% di atas arus operasi puncak normal [S4]; tindakan pemadaman darurat gerbang (fault latch) dalam di bawah 2 μs [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>OCP = Over-Current Protection; I_trip = ambang pemutusan darurat (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_trip = I_trip · R_shunt · G_csa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ESC dengan arus kontinu 30 A, puncak sesaat 45 A, dan R_shunt = 2 mΩ (G = 20 V/V) menetapkan trip OCP hardware pada I_trip = 60 A → V_trip = 60 × 0,002 × 20 = 2,40 V. Latihan: Mengapa interupsi komparator analog jauh lebih aman daripada polling ADC untuk hubung singkat fasa?</p>
  <h4>Batas Cakupan</h4><p>Standar sekring otomotif tegangan tinggi dirujuk pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain CSA pada Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan loop software lambat (1 kHz) untuk memotong hubung singkat yang sudah membakar silikon dalam 10 μs.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Tegangan Lebih (OVP) dan Tegangan Kurang (UVLO)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi baterai Li-ion/LiPo dari pengosongan berlebih serta melindungi MOSFET dari lonjakan regen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan nilai ambang potong UVLO/OVP berbasis jumlah sel baterai seri.</p>
  <h4>Poin bahasan</h4><p>Batas bawah aman sel LiPo/Li-ion umumnya 3,0–3,2 V/sel (UVLO) untuk mencegah kerusakan kimia permanen [S5]; batas atas OVP di sekitar 4,25–4,30 V/sel [S5]; penerapan hysteresis 0,2–0,3 V/sel agar sistem tidak nyala-mati berulang saat beban turun [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>UVLO = Under-Voltage Lockout; OVP = Over-Voltage Protection; n_s = jumlah sel seri.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_UVLO = n_s · V_cut_sel; V_OVP = n_s · V_max_sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket baterai 10S Li-ion (36 V nominal) disetel UVLO pada 10 × 3,1 V = 31,0 V (lepas di 34,0 V) dan OVP pada 10 × 4,25 V = 42,5 V. Latihan: Hitung ambang UVLO dan OVP untuk baterai drone 6S LiPo (hasil: 18,6 V dan 25,5 V).</p>
  <h4>Batas Cakupan</h4><p>Detail balancing sel BMS dikecualikan dari lingkup penggerak motor.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada baterai drone (Bab 16) dan EV (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memasang ambang UVLO tanpa hysteresis sehingga motor terputus–nyambung cepat saat tegangan baterai memantul naik.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Termal (OTP) dan Derating Daya Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pembacaan sensor termistor NTC di heatsink ESC dan belitan stator untuk mencegah kegagalan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat kurva derating arus linear sebelum mencapai batas pemutusan keras (hard cutoff).</p>
  <h4>Poin bahasan</h4><p>Penggunaan sensor NTC 10 kΩ (B = 3950 K) pada PCB dekat MOSFET dan/atau di dalam gulungan stator [S4]; kurva derating halus dimulai misalnya pada 80 °C menuju 0% arus di 105 °C [S4]; pemutusan mendadak hanya sebagai batas terakhir demi keselamatan pengguna [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>NTC = Negative Temperature Coefficient; T_derate = suhu mulai penurunan arus (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_limit(T) = I_max · (T_cutoff − T) / (T_cutoff − T_derate) untuk T_derate ≤ T ≤ T_cutoff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ESC dengan I_max = 40 A mulai derating di 80 °C dan cutoff di 100 °C; pada suhu heatsink 90 °C, arus otomatis dibatasi menjadi 40 × (100 − 90) / (100 − 80) = 20 A (50%). Latihan: Mengapa derating bertahap jauh lebih aman dibanding pemutusan keras pada drone yang sedang terbang?</p>
  <h4>Batas Cakupan</h4><p>Persamaan Steinhart-Hart penuh disederhanakan ke parameter beta (B).</p>
  <h4>Keterkaitan</h4><p>Menjaga umur komponen yang dibahas di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur suhu heatsink ESC tanpa memantau suhu lilitan motor saat menanjak pelan dengan torsi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Efisiensi di Atas 85% dan Rugi-Rugi Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memecah seluruh rugi daya motor dan inverter untuk memastikan desain nyata mampu memenuhi sasaran efisiensi sistem di atas 85%.</p>
  <details>
  <summary><h3>A. Dekomposisi Rugi Tembaga, Inti Besi, dan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lima komponen kehilangan energi pada motor BLDC beserta ketergantungannya terhadap arus dan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun neraca daya lengkap dari input baterai hingga keluaran poros mekanis.</p>
  <h4>Poin bahasan</h4><p>Rugi tembaga stator P_cu = I²·R (dominan pada torsi tinggi/kecepatan rendah) [S5]; rugi besi inti stator P_fe (histeresis ~ f_e dan arus eddy ~ f_e², dominan pada rpm tinggi) [S4][S5]; rugi gesekan bantalan dan hambatan angin (windage ~ ω³) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_loss,motor = P_cu + P_fe + P_mech; η_motor = P_out / (P_out + P_loss,motor).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_fe ≈ k_h · f_e · B² + k_e · f_e² · B²; efisiensi maksimum terjadi saat rugi tetap/besi ≈ rugi variabel/tembaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 1.000 W poros mengalami P_cu = 55 W, P_fe = 25 W, dan P_mech = 12 W (total rugi 92 W); maka efisiensi motor η_motor = 1.000 / (1.000 + 92) = 91,58%. Latihan: Jika rugi tembaga naik dua kali lipat menjadi 110 W karena beban berat, hitung efisiensi motor baru (hasil: 87,18%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode elemen hingga distribusi arus eddy lokal.</p>
  <h4>Keterkaitan</h4><p>Memperdalam angka klasifikasi IEC dari Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengira efisiensi puncak 92% berlaku sama rata dari kecepatan 5% hingga 100% rating.</p>
  </details>
  <details>
  <summary><h3>B. Rugi Daya Inverter (ESC): Konduksi, Switching, dan Gate Drive</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan energi di dalam PCB ESC agar efisiensi total sistem tetap melampaui 85%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan kenaikan suhu heatsink MOSFET dari parameter datasheet.</p>
  <h4>Poin bahasan</h4><p>Rugi konduksi total jembatan (2 MOSFET seri aktif saat 6-langkah) P_cond = 2 · I_rms² · R_ds(on) [S5]; rugi switching P_sw ≈ ½ · V_bus · I · (t_r + t_f) · f_PWM [S4]; rugi dioda tubuh saat dead-time dan rugi gate drive [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_loss,inv = P_cond + P_sw + P_dt + P_gate + P_ctrl.</p>
  <h4>Rumus &amp; prosedur</h4><p>η_sys = η_motor × η_inv = P_mech / (V_bus · I_bus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 48 V mengalirkan I = 20 A memakai MOSFET R_ds(on) = 4 mΩ (2 sakelar aktif), t_r+t_f = 60 ns, f_PWM = 24 kHz: P_cond = 2 × 400 × 0,004 = 3,2 W; P_sw = 2 × 0,5 × 48 × 20 × 60e-9 × 24.000 = 1,38 W; rugi lain ≈ 0,8 W → P_loss,inv = 5,38 W pada daya 960 W (η_inv = 99,44%!). Latihan: Hitung efisiensi sistem bila motor memiliki η_motor = 88% dan ESC nyata memiliki η_inv = 97% (hasil: 85,36%).</p>
  <h4>Batas Cakupan</h4><p>Rugi resistansi trace PCB dan konektor XT60/XT90 dihitung terpisah saat audit thermal penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain Bab 7 dengan target efisiensi total sistem.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai R_ds(on) suhu 25 °C tanpa faktor pengali 1,5×–1,7× untuk suhu junction 100 °C.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Peta Efisiensi (Efficiency Contour Map)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca kontur efisiensi terhadap sumbu kecepatan (rpm) dan torsi (N·m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rasio transmisi agar titik kerja dominan aplikasi berada di 'pulau efisiensi' di atas 85%.</p>
  <h4>Poin bahasan</h4><p>Pulau efisiensi puncak (85–95%) biasanya berada pada 60–80% kecepatan rating dan 70–80% torsi rating [S5]; efisiensi turun 10–15 poin saat motor hanya dibebani di bawah 20% rating [S5]; penggunaan peta kontur pada siklus berkendara EV [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>ISO/IEC = acuan pelaporan uji titik beban variabel [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi rata-rata berbobot misi: η_avg = Σ(P_out,i · Δt_i) / Σ(P_in,i · Δt_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah motor 500 W memiliki η = 91% di 350 W (jelajah) tetapi hanya 72% di 60 W (beban ringan). Untuk perjalanan 90% waktu di 350 W dan 10% di 60 W, η_avg jauh lebih tinggi (≈ 90,6%) dibanding rata-rata aritmetika polos. Latihan: Mengapa motor yang terlalu besar (oversized) untuk beban ringan justru sering lebih boros energi?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran otomatis dynamometer penuh dirujuk ke Bab 19.</p>
  <h4>Keterkaitan</h4><p>Panduan optimasi efisiensi baterai EV (Bab 17) dan waktu terbang drone (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Merancang rasio gigi berdasarkan daya puncak sesaat, bukan pada titik beban jelajah harian.</p>
  </details>
  <details>
  <summary><h3>D. Timing Advance (Phase Advance) pada Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memajukan sudut komutasi beberapa derajat listrik agar arus kembali sefasa dengan GGL balik di rpm tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat timing advance 5°–20° untuk menaikkan kecepatan dan efisiensi puncak.</p>
  <h4>Poin bahasan</h4><p>Induktansi belitan L membuat arus terlambat mengejar tegangan pada frekuensi listrik tinggi (φ = arctan ωL/R) [S5]; memajukan sudut penyalaan mengkompensasi jeda tersebut [S1]; risiko timing advance berlebihan: arus naik tajam tanpa torsi tambahan dan ESC panas [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_adv = sudut pemajuan komutasi (° listrik); τ_e = L_ph / R_ph.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi sudut keterlambatan arus ideal: θ_lag ≈ arctan(2π · f_e · L_LL / R_LL).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor drone dengan L_LL = 30 μH dan R_LL = 0,15 Ω berputar pada f_e = 1.000 Hz memiliki reaktansi X_L = 2π × 1000 × 30e-6 = 0,188 Ω; sudut tunda induktif arctan(0,188 / 0,15) ≈ 51,5° (ESC memajukan timing 15°–25° secara hati-hati untuk meningkatkan thrust). Latihan: Sebutkan gejala fisik bila timing advance disetel 30° pada motor kecepatan rendah.</p>
  <h4>Batas Cakupan</h4><p>Field-weakening vektor I_d negatif penuh untuk PMSM berada di luar cakupan Buku 19.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada menu konfigurasi ESC drone (Bab 16) dan e-bike berkecepatan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Memasang timing advance maksimum ('High/30°') secara membabi buta pada semua motor hingga menimbulkan desync dan panas.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan Termal dan Pemilihan Heatsink/Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kenaikan suhu junction MOSFET dan rumah motor dari total rugi daya yang telah dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kebutuhan heatsink aluminium atau pendinginan udara paksa.</p>
  <h4>Poin bahasan</h4><p>Model resistansi termal setara hukum Ohm: ΔT = P_loss · R_θJA [S4]; batas suhu junction silikon MOSFET tipikal 150–175 °C (jaga operasi di bawah 110–125 °C) [S4]; penurunan R_θ melalui pasta termal dan kipas [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_j = suhu junction (°C); T_a = suhu ambien (°C); R_θJA = resistansi termal total (°C/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_j = T_a + P_loss · (R_θJC + R_θCS + R_θSA).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu MOSFET membuang P_loss = 4,0 W dengan R_θJC = 1,5 °C/W, isolator R_θCS = 1,0 °C/W, dan heatsink R_θSA = 5,0 °C/W pada suhu ambien T_a = 40 °C → T_j = 40 + 4,0 × 7,5 = 70,0 °C (sangat aman!). Latihan: Hitung suhu junction bila ESC dioperasikan tanpa heatsink (R_θJA = 40 °C/W) pada rugi 3,0 W di ruang 35 °C (hasil: 155 °C — berbahaya!).</p>
  <h4>Batas Cakupan</h4><p>Simulasi perpindahan panas transien/CFD tidak dibahas di tingkat buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup perancangan termal sebelum masuk ke bab sizing sistem (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan MOSFET langsung pada pelat aluminium terground tanpa pad isolator silikon (memicu hubung singkat tab drain).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Metodologi Pemilihan dan Sizing Motor BLDC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun alur perancangan sistematis tujuh langkah dari spesifikasi beban mekanis hingga penentuan motor, girboks, ESC, dan baterai.</p>
  <details>
  <summary><h3>A. Kuantifikasi Beban: Torsi Statis, Dinamis, dan Siklus Kerja</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kebutuhan fisik aplikasi menjadi angka torsi kontinu, torsi puncak, dan kecepatan poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung torsi beban total termasuk gaya gesek, gravitasi, dan percepatan inersia.</p>
  <h4>Poin bahasan</h4><p>Torsi beban terdiri dari torsi konstan/gesek + torsi percepatan J·α [S5]; pemisahan torsi RMS kontinu (penentu panas) dari torsi puncak (penentu arus ESC) [S4]; definisi duty cycle operasi S1–S8 menurut IEC 60034-1 [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_total = T_load + J_total · α; T_rms = √(Σ T_i² · t_i / Σ t_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_rms dihitung dari satu siklus operasi lengkap; gunakan margin keamanan mekanis 1,25×–1,5×.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban bekerja pada 2,0 N·m selama 2 s (akselerasi), 0,8 N·m selama 6 s (jelajah), dan 0 N·m selama 2 s (diam); maka T_rms = √((2²×2 + 0,8²×6 + 0)/10) = √(11,84/10) = 1,088 N·m. Latihan: Hitung daya mekanis yang dibutuhkan jika beban 1,088 N·m tersebut diputar pada 1.500 rpm (hasil: 170,9 W).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada beban rotasi; konversi beban linier sabuk/ulir merujuk prinsip di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Langkah pertama dalam alur sizing tujuh tahap yang memandu Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran motor berdasarkan torsi puncak 1 detik saja atau hanya berdasarkan rata-rata aritmetika tanpa RMS.</p>
  </details>
  <details>
  <summary><h3>B. Keputusan Direct-Drive vs Ber-Girboks (Rasio Reduksi)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan motor sebaiknya terhubung langsung atau memakai planetary/spur gear untuk menghemat ukuran motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memantulkan torsi dan inersia beban melewati rasio girboks N menuju poros motor.</p>
  <h4>Poin bahasan</h4><p>Direct-drive bebas celah (backlash) dan perawatan tetapi butuh motor besar mahal untuk torsi rendah rpm [S5]; girboks rasio N menurunkan torsi motor menjadi 1/N namun menaikkan kecepatan N kali [S5]; efisiensi girboks tipikal 85–95% (planetary) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>N_g = rasio reduksi; η_g = efisiensi girboks; J_ref = J_load / N_g².</p>
  <h4>Rumus &amp; prosedur</h4><p>T_motor = T_load / (N_g · η_g); ω_motor = ω_load · N_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda robot butuh 12 N·m pada 150 rpm; dengan planetary gear N_g = 10 dan η_g = 0,90, motor cukup menghasilkan T_motor = 12 / (10 × 0,90) = 1,33 N·m pada 1.500 rpm (hemat ukuran dan berat drastis!). Latihan: Hitung inersia pantulan beban J_load = 0,05 kg·m² di poros motor melewati girboks rasio 5:1 (hasil: 0,002 kg·m²).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan lentur gigi mekanis berada di ranah Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan motor hub (direct-drive) vs mid-drive pada EV (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi efisiensi girboks η_g saat memantulkan torsi sehingga motor gagal mencapai daya target.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Tegangan Sistem (V_bus) dan Rating Kv Optimal</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan tegangan baterai yang tersedia dengan konstanta Kv motor agar kecepatan target tercapai dengan margin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan nilai Kv yang meninggalkan headroom 15%–25% di atas kecepatan beban maksimum.</p>
  <h4>Poin bahasan</h4><p>Menghindari pemilihan Kv terlalu mepet yang menyebabkan motor tak mampu mencapai rpm target saat baterai turun [S5]; dampak tegangan tinggi (arus kabel kecil, rugi tembaga kabel turun) [S4]; hubungan langsung K_v = (n_max / V_bus,min) × margin [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_bus,min = tegangan baterai hampir kosong (V); Margin = 1,15–1,25.</p>
  <h4>Rumus &amp; prosedur</h4><p>K_v,target = (n_req · 1,2) / V_bus,min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pompa membutuhkan 3.000 rpm di beban penuh dengan baterai 24 V nominal (minimum 21 V); maka K_v,target = (3.000 × 1,2) / 21 = 171,4 rpm/V (pilih motor ~170–180 Kv). Latihan: Hitung K_v,target bila kecepatan kerja 9.000 rpm pada baterai 4S (V_min = 13,2 V, margin 1,2× → hasil: 818 Kv).</p>
  <h4>Batas Cakupan</h4><p>Batas isolasi keselamatan tegangan sentuh di atas 60 V DC dirujuk ke standar lokal/IEC.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan rumus konversi Kv–Ke dari Bab 2B–2C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Kv memakai tegangan baterai penuh 100% sehingga motor melambat ketika baterai turun ke 30%.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Arus Kontinu, Puncak, dan Margin Termal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan arus stator dan memastikannya tidak melampaui rating motor maupun kapasitas termal ESC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan torsi RMS dan torsi puncak menjadi rating ESC dalam Ampere.</p>
  <h4>Poin bahasan</h4><p>Arus kontinu I_cont = T_rms / K_t; arus puncak I_peak = T_peak / K_t [S5]; pemeriksaan rugi tembaga P_cu = I_cont² · R terhadap batas kenaikan suhu pabrikan [S4]; aturan ESC rating kontinu ≥ 1,25 × I_cont [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_cont = arus efektif kontinu (A); I_peak = arus akselerasi/lonjakan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek batas daya panas motor: P_cu,rms = (I_cont)² · R_LL,hot (pakai R saat suhu kerja!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor dengan K_t = 0,25 N·m/A dan T_rms = 2,5 N·m menyerap I_cont = 10 A kontinu; bila torsi lonjakan 5,0 N·m (I_peak = 20 A), pilih ESC ber-rating minimal 15 A kontinu / 25–30 A puncak. Latihan: Tentukan rugi panas belitan jika R_hot = 0,3 Ω pada arus kontinu 10 A (hasil: 30 W).</p>
  <h4>Batas Cakupan</h4><p>Asumsi pendinginan konveksi alami sesuai lembar data pabrikan.</p>
  <h4>Keterkaitan</h4><p>Mengunci keamanan arus sebelum menghitung kapasitas baterai pada Subbab 15E.</p>
  <h4>Kesalahan umum</h4><p>Memilih ESC 20 A untuk motor berarus kontinu 20 A tanpa cadangan termal untuk hari yang panas.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan Kapasitas Baterai dan Estimasi Waktu Operasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya rata-rata misi (termasuk rugi sistem) untuk memilih paket baterai ber-Ah dan C-rating tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu kerja baterai dengan batas pengosongan aman (Depth of Discharge 80%).</p>
  <h4>Poin bahasan</h4><p>Kapasitas energi baterai E_bat = V_nom · Ah (Wh) [S4]; batas DoD 80% untuk umur panjang sel Li-ion/LiPo [S5]; verifikasi C-rating arus maksimum terhadap arus puncak ESC (I_max,bat = C · Ah) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>DoD = Depth of Discharge (0,8); C-rate = kelipatan arus terhadap kapasitas Ah.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_run (jam) = (V_nom · Ah · DoD · η_sys) / P_mech,avg.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor mengonsumsi rata-rata P_mech = 200 W (η_sys = 0,85 → P_in = 235,3 W) dari baterai 36 V 10 Ah (360 Wh, DoD 80% = 288 Wh); waktu operasi t_run = 288 / 235,3 = 1,22 jam (73,4 menit). Latihan: Berapakah C-rating minimum baterai 5 Ah agar aman menyuplai arus puncak ESC sebesar 45 A (hasil: 9C)?</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan penurunan kapasitas baterai pada suhu dingin di bawah 0 °C.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perhitungan endurance drone (Bab 16) dan jarak tempuh EV (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memakai 100% angka Wh tertera pada stiker baterai tanpa memperhitungkan DoD dan rugi inverter.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa (Checklist) Kompatibilitas Akhir Motor–ESC–Baterai</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar audit singkat pra-pembelian komponen agar terhindar dari kesalahan spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi lima kecocokan kritis sebelum memesan atau merakit sistem BLDC.</p>
  <h4>Poin bahasan</h4><p>Verifikasi 5 titik: (1) V_DS MOSFET vs V_bus penuh; (2) I_cont ESC vs I_rms motor; (3) jumlah kabel/sensor Hall 120° vs mode firmware; (4) f_PWM vs induktansi L_LL; (5) dimensi baut/poros mekanis [S1][S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>BOM Check = audit kecocokan parameter kelistrikan dan mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semua 5 parameter harus bernilai LULUS; satu kegagalan fatal wajib memicu pemilihan ulang komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menemukan kombinasi motor L_LL = 20 μH dipasangkan ESC kuno ber-f_PWM = 8 kHz ditolak oleh checklist karena riak arus terlalu tinggi; diganti ESC modern 48 kHz. Latihan: Mengapa pemeriksaan jenis konektor (misal XT60 vs XT30) termasuk bagian dari checklist arus puncak?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komponen penggerak; aspek sertifikasi pasar (CE/UL/SNI) tidak diulas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori Bab 1–14 menuju tiga studi kasus besar Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Membeli motor dan ESC terpisah dari pemasok berbeda tanpa memverifikasi sudut Hall 120° vs 60°.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Aplikasi 1: Sistem Propulsi Drone Quadcopter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh prinsip BLDC sensorless, rating Kv, ESC DShot, dan kurva propeler pada perancangan drone 2 kg.</p>
  <details>
  <summary><h3>A. Perhitungan Gaya Dorong (Thrust) dan Rasio Thrust-to-Weight</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kebutuhan gaya dorong saat melayang (hover) dan manuver puncak pada drone quadcopter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya dorong per motor dari massa total lepas landas.</p>
  <h4>Poin bahasan</h4><p>Berat total W = m · g; rasio thrust-to-weight (TWR) minimal 2:1 untuk drone kamera stabil dan 4:1+ untuk drone akrobatik [S5]; pembagian beban simetris ke 4 motor outrunner [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>TWR = rasio gaya dorong maksimum terhadap berat total; F_hover = W / 4 (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_hover = (m · 9,81) / 4; F_max = TWR · F_hover.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Quadcopter bermassa 2,0 kg (W = 19,62 N) membutuhkan F_hover = 4,905 N per motor (≈ 500 gf); untuk manuver lincah TWR 2:1, tiap motor wajib sanggup menghasilkan F_max = 9,81 N (≈ 1.000 gf) [S5]. Latihan: Hitung F_hover per motor untuk drone heksakopter (6 motor) bermassa total 3,6 kg (hasil: 5,89 N atau 600 gf).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gaya hambat angin samping dan efek tanah (ground effect).</p>
  <h4>Keterkaitan</h4><p>Menerapkan alur sizing Bab 15 pada sistem terbang tanpa sensor Hall.</p>
  <h4>Kesalahan umum</h4><p>Merancang drone hanya tepat di TWR 1:1 sehingga tidak mampu naik atau menahan hembusan angin sedikit pun.</p>
  </details>
  <details>
  <summary><h3>B. Pencocokan Ukuran Baling-Baling terhadap Rating Kv Motor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan diameter/pitch propeler 10 inci terhadap rentang kecepatan dan ukuran stator 2212/2213.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan nilai Kv optimal motor drone pada baterai LiPo 4S (14,8 V).</p>
  <h4>Poin bahasan</h4><p>Baling-baling besar (10–15 inci) cocok dengan Kv rendah (400–900 Kv) agar torsi cukup tanpa panas [S5]; baling-baling kecil (5 inci balap) memakai Kv tinggi (1.700–2.400 Kv) [S5]; aturan daya propeler kubik P ~ ω³ [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>2212 = diameter stator 22 mm, tinggi stator 12 mm; n_max = kecepatan beban penuh propeler (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>K_v ≈ n_max / V_supply (dengan toleransi beban 15–20% di atas nilai nominal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Propeler 10 inci memerlukan sekitar 12.000 rpm di gas penuh pada baterai 4S (14,8 V); sehingga K_v = 12.000 / 14,8 ≈ 811 Kv (pilih motor kelas 2212/2213 ber-rating 800–920 Kv) [S5]. Latihan: Perkirakan kenaikan daya yang dibutuhkan propeler jika kecepatan putar dinaikkan 25% (1,25³ = 1,95× daya!).</p>
  <h4>Batas Cakupan</h4><p>Teori momentum elemen bilah (BEMT) penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi Kv dari Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Memasang propeler 10 inci pada motor 2.300 Kv baterai 4S sehingga arus melonjak dan membakar lilitan dalam detik.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan ESC Drone, Sensorless BEMF, dan DShot600</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa drone modern hampir selalu memakai BLDC sensorless dengan protokol digital DShot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rating arus ESC 4-in-1 serta konfigurasi PWM 48 kHz untuk penerbangan stabil.</p>
  <h4>Poin bahasan</h4><p>Sensor Hall tidak praktis pada motor drone karena berat, kabel tambahan, dan tahanan air/debu [S1]; beban propeler kuadratik mulus sangat cocok bagi deteksi zero-crossing BEMF [S2]; protokol DShot600 menghilangkan kebutuhan kalibrasi throttle analog [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>ESC 4-in-1 = empat jembatan inverter 3-fasa dalam satu papan PCB ringkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas arus ESC: I_ESC ≥ 1,25 × arus full-throttle statis per motor (biasanya 30–45 A untuk kelas 2212–2306).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 2212 920 Kv dengan propeler 1045 menarik arus puncak 18 A pada 4S; pilih ESC 25 A–30 A kontinu (35 A burst) dengan firmware DShot600 dan f_PWM = 48 kHz. Latihan: Sebutkan dua alasan mengapa motor drone dapat memakai mode 'damped light' (active braking).</p>
  <h4>Batas Cakupan</h4><p>Protokol komunikasi flight controller (PID sikap) berada di luar lingkup buku kelistrikan motor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8E (DShot) dan Bab 9 (sensorless BEMF).</p>
  <h4>Kesalahan umum</h4><p>Melupakan arah putar sepasang motor CW dan sepasang CCW sehingga drone langsung terbalik saat lepas landas.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Arus Hover dan Estimasi Waktu Terbang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konsumsi total 4 motor ditambah avionik untuk memperkirakan durasi terbang aktual baterai 4S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu terbang aman dengan cadangan baterai 20%.</p>
  <h4>Poin bahasan</h4><p>Efisiensi dorong tipikal sistem 10 inci sekitar 6–8 gf/W [S5]; penambahan konsumsi daya tetap flight controller, kamera, dan pemancar video (10–25 W) [S5]; batas aman sisa kapasitas 20% agar baterai LiPo tidak menggembung [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>E_usable = V_nom · Ah · 0,80 (Wh); t_hover = E_usable / P_total × 60 (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_total = 4 · P_motor,hover + P_avionics.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiap motor menghasilkan 500 gf hover dengan efisiensi 7 gf/W → P_motor = 500/7 = 71,4 W (total 4 motor = 285,7 W); ditambah avionik 14,3 W → P_total = 300 W. Dengan baterai 4S 5.000 mAh (74 Wh; 80% = 59,2 Wh), t_hover = (59,2 / 300) × 60 = 11,84 menit. Latihan: Hitung arus rata-rata total yang ditarik dari baterai 14,8 V pada kondisi tersebut (hasil: 20,27 A).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan penurunan efisiensi karena bermanuver cepat atau angin kencang.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan perhitungan baterai Bab 15E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu terbang memakai kapasitas 100% tanpa memperhitungkan cadangan pendaratan aman.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Risiko Desync dan Getaran Frame</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi gangguan putus sinkronisasi sensorless saat transisi gas mendadak dari idle ke 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyetel parameter ramp-up power dan pemeriksaan keseimbangan propeler.</p>
  <h4>Poin bahasan</h4><p>Desync terjadi saat timing advance salah atau percepatan melebihi batas deteksi ZC [S1][S2]; penguatan kapasitor low-ESR 470–1.000 μF di input daya ESC untuk menyerap spike pengereman aktif [S4]; verifikasi keseimbangan baling-baling untuk melindungi sensor gyro.</p>
  <h4>Definisi &amp; notasi</h4><p>Low-ESR = kapasitor elektrolitik resistansi seri rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji bangku aman: selalu lepas baling-baling saat menguji arah putar dan desync pertama kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika satu motor drone 4S mengalami desync sesaat di udara akibat lonjakan arus, tegangan bus sempat memantul di atas 28 V sebelum dipotong kapasitor bulk 1.000 μF/35 V low-ESR. Latihan: Sebutkan dua parameter ESC yang wajib diperiksa bila motor gagap (stutter) saat gas dibuka cepat dari 0%.</p>
  <h4>Batas Cakupan</h4><p>Tuning filter notch gyro flight controller berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keselamatan drone dengan diagnostik Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji perintah firmware baru di dalam ruangan dengan baling-baling terpasang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Aplikasi 2: Penggerak Kendaraan Listrik (EV & E-Bike)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas implementasi BLDC berdaya tinggi ber-sensor Hall pada e-bike/skuter listrik serta prinsip dasar sistem traksi EV ringan.</p>
  <details>
  <summary><h3>A. Motor Hub (Direct-Drive & Geared) vs Mid-Drive</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga arsitektur pemasangan motor BLDC pada sepeda dan skuter listrik perkotaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur motor sesuai kontur jalan menanjak, bobot, dan kesederhanaan mekanis.</p>
  <h4>Poin bahasan</h4><p>Direct-drive hub: sunyi, mendukung regen alami, namun kurang torsi di tanjakan curam [S4]; geared hub (planetary): ringan, torsi start besar, namun memakai kopling satu arah (tanpa regen) [S5]; mid-drive: memanfaatkan rantai/gigi sepeda untuk efisiensi tanjakan terbaik [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_wheel = torsi roda penggerak (N·m); v = kecepatan linear kendaraan (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya traksi roda: F_drive = T_wheel / r_wheel; daya mekanis total P = F_drive · v.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: E-bike beroda diameter 0,66 m (r_wheel = 0,33 m) membutuhkan torsi roda T = 33 N·m untuk mendorong gaya traksi 100 N; pada kecepatan 25 km/jam (6,94 m/s), daya mekanis roda = 100 × 6,94 = 694 W. Latihan: Mengapa geared hub dengan kopling bebas (freewheel clutch) tidak dapat melakukan pengereman regeneratif?</p>
  <h4>Batas Cakupan</h4><p>Kendaraan EV penumpang daya 100 kW+ umumnya beralih ke PMSM/IM (dikecualikan sesuai Batas Cakupan).</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemilihan direct-drive vs geared dari Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor hub direct-drive kecil di rute pegunungan terjal hingga belitan terbakar akibat arus rendah kecepatan.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Gaya Tanjakan, Hambat Angin, dan Daya Traksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban fisik kendaraan listrik: hambatan gelinding, gravitasi tanjakan, dan seretan aerodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya motor minimum yang diperlukan untuk mendaki kemiringan tertentu pada kecepatan konstan.</p>
  <h4>Poin bahasan</h4><p>Total gaya hambat F_total = F_roll + F_grade + F_aero [S4]; F_roll = C_rr · m · g [S5]; F_grade = m · g · sin(θ); F_aero = ½ · ρ · C_d · A · v² [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>C_rr ≈ 0,015–0,02 (ban jalan raya); ρ = 1,225 kg/m³; C_d·A ≈ 0,5 m² (pengendara tegak).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_elec = (F_total · v) / η_sys.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengendara + e-bike bermassa 100 kg melaju 20 km/jam (5,56 m/s) di tanjakan 5% (sin θ ≈ 0,05): F_roll = 0,015×100×9,81 = 14,7 N; F_grade = 100×9,81×0,05 = 49,05 N; F_aero = 0,5×1,225×0,5×5,56² = 9,47 N → F_total = 73,2 N; P_mech = 73,2×5,56 = 407 W (dengan η_sys = 0,85 → P_bat = 479 W). Latihan: Hitung daya mekanis yang dibutuhkan jika melaju datar (F_grade = 0) pada kecepatan sama (hasil: 134 W).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya ban transien saat pengereman mendadak di permukaan licin.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung sizing daya kontinu dan baterai EV.</p>
  <h4>Kesalahan umum</h4><p>Hanya memperhitungkan hambatan datar lalu terkejut saat daya motor kurang di tanjakan pendek 6%.</p>
  </details>
  <details>
  <summary><h3>C. Kebutuhan Sensor Hall 120° untuk Torsi Start (0 rpm)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan peran mutlak sensor Hall pada kendaraan yang wajib berhenti-jalan di kemiringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi rangkaian sensor Hall ganda (redundant) serta fitur limping fallback.</p>
  <h4>Poin bahasan</h4><p>Beban kendaraan berubah acak dan membutuhkan torsi penuh sejak kecepatan 0 rpm [S1]; banyak motor hub memasang dua set sensor Hall (utama dan cadangan) untuk kemudahan perbaikan di jalan [S5]; konektor tahan air IP65/IP67 [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>IP65 = terlindung dari debu total dan semprotan air bertekanan rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan: Sensor Hall memberi posisi absolut sektor 60° seketika saat kunci kontak dinyalakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat mulai melaju dari berhenti di tanjakan 8%, motor hub 1.000 W membutuhkan 35 A arus fasa pada 0 rpm; dengan sensor Hall 120°, kontroler menyalurkan torsi maju penuh seketika tanpa gejala mundur-maju. Latihan: Mengapa produsen motor hub EV sering menanamkan 6 kabel Hall cadangan di dalam stator?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sensor Hall digital standar; resolver industri otomotif berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5B dan Bab 5D pada lingkungan otomotif nyata.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan air hujan merembes ke papan PCB sensor Hall yang tidak di-seal silikon sehingga memicu korosi.</p>
  </details>
  <details>
  <summary><h3>D. Kontroler Traksi, Isolasi Galvanis, dan Antarmuka CAN/UART</h3></summary>
  <p><strong>Catatan:</strong> Meninjau perangkat keras tambahan yang membedakan kontroler EV dari ESC hobi murah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi elemen keselamatan kritis: pre-charge resistor, sakelar rem pemutus, dan pengukur arus terisolasi.</p>
  <h4>Poin bahasan</h4><p>Resistor pre-charge membatasi percikan api saat menyambungkan kapasitor bank baterai besar (48–72 V) [S4]; input sakelar rem (e-brake cutoff) memutus gas saat tuas rem ditarik [S4]; komunikasi telemetri kecepatan/SOC lewat UART atau CAN bus [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-charge = pengisian awal kapasitor bus melalui resistor 10–100 Ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konstanta waktu pengisian pre-charge: τ = R_pre · C_bus (tunggu ~5τ sebelum kontaktor utama menutup).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bank kapasitor kontroler EV C_bus = 4.700 μF diisi melalui resistor pre-charge 47 Ω; τ = 47 × 0,0047 = 0,221 s, sehingga setelah ≈ 1,1 detik (5τ) tegangan kapasitor mencapai 99,3% tegangan baterai tanpa percikan busur. Latihan: Apa dampak buruk pada konektor XT90 bila bank kapasitor 4.700 μF disambungkan langsung ke baterai 72 V tanpa pre-charge?</p>
  <h4>Batas Cakupan</h4><p>Protokol otomotif ISO 26262 dan keamanan HV di atas 400 V berada di luar cakupan buku motor kecil.</p>
  <h4>Keterkaitan</h4><p>Memperluas arsitektur perangkat keras ESC Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan sakelar rem pemutus gas (brake cutoff) sehingga motor tetap mendorong saat pengendara mengerem.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Jarak Tempuh dan Efisiensi Sistem Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak tempuh kilometer per pengisian baterai menggunakan satuan Wh/km yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan klaim pabrik terhadap konsumsi energi riil di rute campuran.</p>
  <h4>Poin bahasan</h4><p>Konsumsi energi tipikal e-bike kota 10–18 Wh/km (tergantung kecepatan dan gowesan) [S5]; peningkatan konsumsi akibat gaya aerodinamika ketika kecepatan naik dari 25 ke 45 km/jam [S4]; penghematan kecil 5–10% dari pengereman regeneratif [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Wh/km = konsumsi energi spesifik per kilometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak tempuh (km) = (V_nom · Ah · DoD) / (Wh/km).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baterai 48 V 20 Ah (960 Wh; DoD 80% = 768 Wh) dipakai e-bike dengan konsumsi nyata 16 Wh/km menghasilkan jarak tempuh 768 / 16 = 48 km (dengan regen 8%, mendekati 52 km). Latihan: Jika pengendara melaju lebih agresif sehingga konsumsi naik menjadi 24 Wh/km, berapakah sisa jarak tempuh realistisnya (hasil: 32 km)?</p>
  <h4>Batas Cakupan</h4><p>Pengaruh penurunan kapasitas baterai usia tua (SOH) dibahas secara kualitatif.</p>
  <h4>Keterkaitan</h4><p>Penutup studi kasus EV sebelum beralih ke skala mikro (HDD) di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menilai jarak tempuh hanya dari tegangan (V) baterai tanpa menghitung total Wh = V × Ah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Aplikasi 3: Motor Spindle Hard Disk Drive (HDD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi rekayasa presisi ekstrem BLDC mikro kecepatan konstan 5.400–15.000 rpm pada hard disk komputer.</p>
  <details>
  <summary><h3>A. Arsitektur Spindle Outrunner Ultra-Tipis dan Bantalan FDB</h3></summary>
  <p><strong>Catatan:</strong> Membedah konstruksi mekanis motor spindle HDD ber-profil tipis dengan Fluid Dynamic Bearing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan bantalan fluida dibanding ball bearing pada akurasi putaran piringan.</p>
  <h4>Poin bahasan</h4><p>Desain outrunner mini ber-stator tipis (9N12P atau 12N8P) untuk menjaga ruang casing 2,5/3,5 inci [S5]; penggunaan Fluid Dynamic Bearing (FDB) menekan getaran non-repeatable runout (NRRO) hingga skala nanometer [S5]; tingkat kebisingan sangat rendah di bawah 22 dBA [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>FDB = Fluid Dynamic Bearing; NRRO = Non-Repeatable Runout (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Stabilitas kecepatan putar HDD wajib terjaga pada toleransi di bawah ±0,1% (misal 7.200 ± 7 rpm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Piringan HDD 3,5 inci berputar 7.200 rpm (120 rps) memiliki periode 1 putaran tepat 8,333 ms; selisih kecepatan ±0,1% hanya berarti ±8,3 μs per putaran. Latihan: Mengapa motor HDD hampir selalu memakai konstruksi outrunner dengan magnet menempel pada hub pemegang piringan?</p>
  <h4>Batas Cakupan</h4><p>Sistem aktuator kepala baca (voice coil motor) berada di luar lingkup motor putar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan ekstrim kualitas gerak Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor spindle HDD bekerja dengan kecepatan variabel tinggi seperti motor bor.</p>
  </details>
  <details>
  <summary><h3>B. Komutasi Sensorless Ultra-Senyap Tanpa Sensor Hall</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan ruang dan suhu yang memaksa motor HDD beroperasi penuh secara sensorless.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan cara IC pengendali HDD mengunci sinkronisasi dan beralih ke drive pseudo-sinusoidal.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan sensor Hall menghemat ruang vertikal dan meniadakan kegagalan solder mikro [S1]; start-up buta memakai arus kecil terukur agar piringan halus dan tidak menggores bantalan [S2]; peralihan ke bentuk gelombang sinusoidal/smooth commutation setelah terkunci untuk meminimalkan akustik [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>VCM/Spindle Combo IC = chip driver terintegrasi khusus HDD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Start-up ramp HDD tipikal mencapai kecepatan kerja 7.200 rpm dalam waktu 1,5–3,0 detik secara mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor HDD 12 kutub (p = 6) pada 7.200 rpm memiliki frekuensi listrik f_e = (6 × 7.200) / 60 = 720 Hz; dengan mode 6-langkah akan muncul getaran 4.320 Hz, sehingga chip HDD mengaktifkan transisi arus halus untuk meredamnya. Latihan: Hitung frekuensi listrik spindle server 15.000 rpm bila memakai rotor 4 pasangan kutub (hasil: 1.000 Hz).</p>
  <h4>Batas Cakupan</h4><p>Topologi perangkat lunak tertutup pabrikan HDD hanya dibahas di tingkat prinsip rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep sensorless Bab 9 dan drive halus Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memutar motor spindle HDD copotan langsung memakai tegangan DC baterai sehingga belitan terbakar seketika.</p>
  </details>
  <details>
  <summary><h3>C. Regulasi Kecepatan Presisi dengan PLL Digital</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran Phase-Locked Loop (PLL) dalam mengunci frekuensi GGL balik HDD terhadap kristal referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan kendali kecepatan PLL berbasis fasa dibanding PI biasa.</p>
  <h4>Poin bahasan</h4><p>PI kecepatan hanya merespons kesalahan amplitudo, sedangkan PLL mengunci kesalahan fasa kumulatif terhadap clock kristal [S4]; akurasi jangka panjang setara osilator kuarsa (ppm) [S4]; meredam jitter waktu baca/tulis sektor data magnetik [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>PLL = Phase-Locked Loop; Jitter = simpangan waktu periodik (ns/μs).</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_sync = (2π · f_ref) / (6 · p) (jika referensi disamakan dengan frekuensi transisi ZC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kristal referensi 100 ppm mengunci spindle 5.400 rpm (90 rps), simpangan kecepatan maksimum hanya 5.400 × 100e-6 = ±0,54 rpm! Latihan: Mengapa akurasi kecepatan spindle sangat penting bagi kepadatan penyimpanan sektor pada piringan?</p>
  <h4>Batas Cakupan</h4><p>Rancangan filter loop PLL orde-2 lengkap dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Pengembangan lanjutan dari loop kecepatan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan osilator RC internal murah yang bergeser oleh suhu untuk mengunci kecepatan spindle presisi.</p>
  </details>
  <details>
  <summary><h3>D. Parkir Darurat Kepala Baca Memanfaatkan Back-EMF</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik rekayasa cerdas: saat listrik mati tiba-tiba, inersia piringan bertindak sebagai generator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi kinetik piringan dan menunjukkan bagaimana ia disearahkan untuk parkir aman.</p>
  <h4>Poin bahasan</h4><p>Saat catu 12 V terputus mendadak, motor HDD seketika menjadi generator 3-fasa berputar [S4]; tegangan GGL balik disearahkan lewat dioda tubuh MOSFET ke kapasitor cadangan [S1]; daya singkat tersebut cukup menggerakkan lengan kepala baca keluar dari piringan (retract) agar tidak menabrak media [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Emergency Retract = penarikan darurat kepala baca memakai energi regeneratif.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_avail ≈ η_gen · ½ · J_platter · (ω_init² − ω_min²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Piringan dengan J = 1,2e-4 kg·m² berputar 7.200 rpm (ω = 754 rad/s) menyimpan energi kinetik E = 0,5 × 1,2e-4 × 754² = 34,1 J; kebutuhan parkir darurat hanya sekitar 0,5 J (cadangan energi sangat besar!). Latihan: Jelaskan jalur arus dari stator menuju kapasitor papan HDD saat semua MOSFET dimatikan pada peristiwa mati listrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detail sirkuit penahan daya VCM.</p>
  <h4>Keterkaitan</h4><p>Penerapan nyata konsep freewheeling Bab 6F dan generator Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan tegangan GGL balik saat mematikan piringan yang berputar sangat kencang.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Energi Rendah dan Pengurangan Panas pada Drive 24/7</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak efisiensi BLDC di atas 85% terhadap keandalan penyimpanan pusat data (data center).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan daya tahunan skala ribuan unit HDD ber-efisiensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Daya spindle tipikal HDD modern hanya 2–4 W pada 5.400–7.200 rpm [S5]; penghematan 1 W per drive pada rak data center ber-10.000 drive menghemat 10 kW beban listrik (belum termasuk beban pendinginan AC) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>PUE = Power Usage Effectiveness pusat data (tipikal 1,2–1,5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan tahunan (kWh) = ΔP(kW) × 8.760 jam × PUE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peningkatan efisiensi motor spindle yang memangkas rugi 1,2 W per HDD pada klaster 5.000 drive (PUE = 1,4) menghemat daya = 5.000 × 0,0012 × 8.760 × 1,4 = 73.584 kWh per tahun! Latihan: Mengapa suhu operasi drive yang lebih rendah 5 °C dapat memperpanjang usia bantalan FDB?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada neraca daya motor; efisiensi catu daya server PSU dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian tiga studi kasus nyata (Drone, EV, HDD) dengan fokus efisiensi.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan rugi daya skala watt kecil tidak signifikan pada perangkat yang menyala terus 24/7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pengujian, Pengukuran, dan Diagnostik Gangguan BLDC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pengujian bengkel/laboratorium yang aman mulai dari inspeksi awal, pengukuran osiloskop, hingga pohon pemecahan masalah.</p>
  <details>
  <summary><h3>A. Pengukuran Resistansi Fasa dan Induktansi (LCR Meter)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur pemeriksaan kesehatan lilitan stator menggunakan ohmmeter 4-kabel (Kelvin) dan LCR meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi belitan putus, hubung singkat antar lilitan, serta kebocoran isolasi ke bodi.</p>
  <h4>Poin bahasan</h4><p>Ukur R_UV, R_VW, R_WU dan bandingkan toleransi keseimbangan di bawah 5% [S4]; ukur L_UV, L_VW, L_WU pada 1 kHz (beberapa motor menunjukkan variasi kecil akibat posisi magnet rotor) [S5]; uji isolasi ke rangka logam dengan megaohmmeter [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_iso = resistansi isolasi belitan ke bodi (MΩ, target aman di atas 10 MΩ pada tegangan rendah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Deviasi ketidakseimbangan (%) = (R_max − R_min) / R_avg × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembacaan meter Kelvin 4-kabel menunjukkan R_UV = 0,121 Ω, R_VW = 0,120 Ω, dan R_WU = 0,082 Ω; deviasi = (0,121 − 0,082)/0,108 = 36,1% → indikasi kuat hubung singkat sebagian pada lilitan W–U. Latihan: Mengapa pembacaan induktansi motor rotor silinder sedikit berubah saat poros diputar 30°?</p>
  <h4>Batas Cakupan</h4><p>Uji tegangan impuls lonjakan (surge test) pabrik tidak diulas mendalam.</p>
  <h4>Keterkaitan</h4><p>Memperluas teori konversi terminal dari Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan multimeter biasa (resolusi 0,1 Ω) untuk menilai kesehatan motor drone yang resistansinya 0,03 Ω.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Sinyal Hall dengan Osiloskop atau Logika Analisator</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah ketiga sensor Hall merespons secara simetris 120° dengan lebar pulsa 50% duty cycle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kerusakan satu sensor Hall dari pola gelombang saat poros diputar tangan.</p>
  <h4>Poin bahasan</h4><p>Catat ketiga kanal H_A, H_B, H_C bersamaan pada logic analyzer atau osiloskop 4-kanal [S1]; pastikan urutan pulsa berjarak tepat 120° listrik tanpa celah mati (stuck HIGH/LOW) [S2]; periksa amplitudo tegangan pull-up sesuai spesifikasi MCU [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Duty Hall ideal = 50% ± 5%; Pergeseran fasa antar kanal = 120° listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek integritas: bila salah satu garis datar 0 V atau 3,3 V saat poros diputar penuh satu putaran listrik, sensor terkait mati atau kabelnya putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat diputar perlahan, kanal A dan B berganti naik-turun normal tetapi kanal C datar terus pada 5,0 V; diagnosis: sensor C atau kabel sinyalnya terbuka sehingga resistor pull-up menguncinya HIGH. Latihan: Jika motor memiliki 10 kutub magnet, berapa kali satu sensor Hall berubah dari LOW ke HIGH dalam satu putaran poros mekanis penuh (hasil: 5 kali)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi offset digital Hall analog linier.</p>
  <h4>Keterkaitan</h4><p>Tindak lanjut praktis dari aturan proteksi status ilegal Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menguji sinyal Hall tanpa memasang daya 5 V/3,3 V dan resistor pull-up yang benar lalu menyimpulkan semua sensor rusak.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Bentuk Gelombang PWM, Dead-Time, dan Ringing</h3></summary>
  <p><strong>Catatan:</strong> Memandu pemeriksaan node switching inverter secara aman tanpa memicu hubung singkat probe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca durasi dead-time nyata serta tingkat overshoot tegangan pada node fasa.</p>
  <h4>Poin bahasan</h4><p>Gunakan probe diferensial bertegangan tinggi atau dua probe matematika (CH1−CH2) bila tidak terisolasi [S4]; periksa overshoot switching tidak melampaui 80% rating V_DS MOSFET [S4]; ukur waktu mati nyata (dead-time) antara gerbang atas dan bawah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_overshoot = V_peak − V_bus (V); V_ring = osilasi induktansi parasitik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus: V_peak ≤ 0,80 × V_DS,rating dan tidak ada tumpang tindih penyalaan HS & LS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada baterai 48 V dan MOSFET 80 V (batas aman 80% = 64 V), osiloskop menangkap lonjakan ringing node fasa hingga 71 V → wajib tambahkan resistor gerbang lebih besar atau RC snubber dan kapasitor low-ESR dekat jembatan. Latihan: Mengapa klip ground probe osiloskop biasa dilarang keras dijepitkan ke node switching fasa?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran arus frekuensi radio dengan Rogowski coil dibahas singkat sebagai opsi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi hasil perancangan Bab 7A–7D di dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pegas ground probe panjang (lead buaya 15 cm) sehingga memunculkan ringing palsu pada osiloskop.</p>
  </details>
  <details>
  <summary><h3>D. Pohon Keputusan Diagnosis Gangguan Umum BLDC</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur isolasi masalah sistematis mulai dari motor diam, tersendat, bergetar, hingga overheating.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kerusakan yang berasal dari motor, kabel/konektor, atau kontroler ESC.</p>
  <h4>Poin bahasan</h4><p>Gejala 1 (diam total): cek V_bus, fuse, dan kode fault Hall [S2]; Gejala 2 (getar maju-mundur): cek urutan kabel fasa/Hall atau 1 MOSFET putus/terbuka [S1]; Gejala 3 (putar tersendat pada beban): cek UVLO baterai drop atau arus OCP terlalu rendah [S4]; Gejala 4 (panas cepat tanpa beban): cek timing advance/kombinasi kabel salah [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Troubleshooting Matrix = pemetaan Gejala → Hipotesis → Uji Cepat → Solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip isolasi: uji motor dengan ESC pembanding diketahui baik (known-good), atau uji ESC dengan motor beban ringan lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat tuas gas ditarik, roda e-bike bergetar hebat dan menggerung keras tanpa mau berputar; uji multimeter diode mode menemukan Q1 (lengan U atas) short terhadap V_bus → ESC wajib diganti sebelum merusak baterai. Latihan: Jika motor hanya berputar pelan saat tidak ada beban tetapi langsung mati begitu roda ditahan tangan, sebutkan dua penyebab paling mungkin.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perbaikan tingkat modul dan diagnosis komponen dasar.</p>
  <h4>Keterkaitan</h4><p>Merangkum keahlian diagnostik seluruh buku sebelum proyek penutup Bab 20–21.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti motor baru tanpa memeriksa apakah kabel fasa putus di dalam konektor.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Dynamometer Sederhana dan Evaluasi Efisiensi Nyata</h3></summary>
  <p><strong>Catatan:</strong> Merancang rig uji bangku untuk mengukur daya input DC, torsi poros, kecepatan rpm, dan efisiensi sistem di atas 85%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung η_sys nyata dari pembacaan wattmeter DC, takometer optik, dan load cell lengan torsi.</p>
  <h4>Poin bahasan</h4><p>Pengukuran P_in = V_bus · I_bus lewat power analyzer atau wattmeter [S4]; pengukuran kecepatan n memakai takometer optik stiker reflektif [S5]; pengukuran torsi T = F · L_arm memakai timbangan/load cell [S4]; verifikasi target efisiensi di atas 85% [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>L_arm = panjang lengan torsi (m); F = gaya tekan load cell (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_out = (F · L_arm) · (2π · n / 60); η_sys = (P_out / P_in) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji bangku motor BLDC mencatat V_bus = 24,0 V, I_bus = 10,0 A (P_in = 240 W), kecepatan 3.000 rpm (ω = 314,16 rad/s), dan gaya load cell F = 6,6 N pada lengan L_arm = 0,10 m (T = 0,66 N·m); maka P_out = 0,66 × 314,16 = 207,3 W sehingga η_sys = 207,3 / 240 = 86,39% (melampaui target 85%!). Latihan: Hitung daya mekanis dan efisiensi sistem jika I_bus naik menjadi 11,5 A pada torsi dan kecepatan yang sama (hasil: 75,12%).</p>
  <h4>Batas Cakupan</h4><p>Pengujian dynamometer regeneratif industri otomatis berada di luar lingkup rig bengkel.</p>
  <h4>Keterkaitan</h4><p>Pembuktian empiris dari target efisiensi Bab 14 dan studi kasus Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Memasang pengikat lengan torsi yang tidak tegak lurus (sudut bukan 90°) sehingga menimbulkan galat cosinus pada perhitungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Keselamatan Kerja, EMC, dan Standar Kepatuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan perancangan dan pengujian BLDC memenuhi standar keselamatan kelistrikan, mitigasi gangguan elektromagnetik, dan keselamatan baterai.</p>
  <details>
  <summary><h3>A. Keselamatan Baterai LiPo/Li-ion Arus Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengulas bahaya ledakan termal (thermal runaway), arus hubung singkat ratusan ampere, dan prosedur kerja aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun prosedur penanganan, penyimpanan, dan pemadaman darurat baterai penggerak BLDC.</p>
  <h4>Poin bahasan</h4><p>Paket LiPo/Li-ion mampu menyalurkan arus hubung singkat ratusan ampere dalam sekejap [S5]; risiko tusukan mekanis, pengisian berlebih, dan suhu di atas 60 °C [S5]; kewajiban sekring utama (fuse) dekat kutub positif baterai [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Fuse = pengaman arus lebur lambat/cepat sesuai arus puncak; LiPo Safe Bag = kantong tahan api.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dasar: selalu putus kabel baterai saat memodifikasi kabel fasa atau melakukan penyolderan PCB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baterai LiPo 6S 5.000 mAh dengan resistansi internal total 20 mΩ yang terhubung singkat langsung menghasilkan arus teoretis I_sc = 25,2 / 0,020 = 1.260 A (setara daya panas sesaat > 30 kW!). Latihan: Mengapa baterai Li-ion wajib dipasang sekring di dekat kutub positif, bukan di dekat ESC?</p>
  <h4>Batas Cakupan</h4><p>Rancangan sistem BMS aktif lengkap tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Wajib dipatuhi dalam semua pengujian praktikum drone (Bab 16) dan EV (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menyolder konektor baterai dengan mengupas kedua kabel (+) dan (−) bersamaan tanpa pelindung selongsong heat-shrink.</p>
  </details>
  <details>
  <summary><h3>B. Mitigasi Gangguan Elektromagnetik (EMC/EMI) Kabel Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menekan radiasi frekuensi radio akibat tepi switching cepat (dV/dt) di kabel motor yang bertindak seperti antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan teknik memelintir kabel, ferrite core, dan pemisahan jalur sinyal.</p>
  <h4>Poin bahasan</h4><p>Tepi switching 20–50 ns pada PWM memancarkan harmonik MHz yang mengganggu radio GPS/receiver [S4]; memelintir ketiga kabel fasa bersama (twisted trio) memperkecil luas loop antena magnetik [S4]; pemakaian inti ferit common-mode choke pada kabel sinyal Hall/kontrol [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>EMI = Electromagnetic Interference; Loop Area = luas bidang antara kabel pergi dan pulang arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi radiasi berbanding lurus dengan pengecilan luas loop kabel (kencangkan ikatan/pelintiran).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada drone dengan GPS sensitif, memelintir kabel fasa dan menjaga jarak minimal 5 cm antara modul GPS dan jalur daya ESC memangkas interferensi magnetik dan menjaga akurasi sinyal satelit. Latihan: Sebutkan satu keuntungan memperlambat sedikit waktu naik (rise time) MOSFET melalui penambahan resistor gerbang.</p>
  <h4>Batas Cakupan</h4><p>Pengujian ruang kepatuhan CISPR/FCC resmi berada di luar cakupan bab pengantar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain PCB layout Bab 7 dan filter Hall Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Membentangkan kabel merah (+) dan hitam (−) baterai terpisah membentuk lingkaran lebar di sekeliling rangka logam.</p>
  </details>
  <details>
  <summary><h3>C. Batas Tegangan Aman (ELV) dan Isolasi Sistem EV</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sistem bertegangan ekstra rendah (di bawah 60 V DC) dari sistem bertegangan tinggi berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan perlindungan isolasi ganda, sarung tangan dielektrik, dan deteksi kebocoran wajib diterapkan.</p>
  <h4>Poin bahasan</h4><p>Standar keselamatan membedakan sistem ELV (Extra-Low Voltage, di bawah 60 V DC) seperti e-bike 36–48 V dan drone 4S–6S dari sistem 72 V–800 V DC [S4]; risiko sengatan arus DC yang menyebabkan kejang otot terus-menerus [S4]; label warna oranye baku pada kabel tegangan tinggi EV [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>ELV = Extra-Low Voltage (aman sentuh normal di lingkungan kering); HV = High Voltage.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang batas desain aman pemula: utamakan tegangan proyek di bawah 60 V DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konversi e-bike 48 V nominal (puncak penuh 54,6 V) masih berada di bawah batas 60 V DC ELV, sedangkan paket 72 V (puncak 84 V) sudah memasuki wilayah yang menuntut prosedur pengamanan isolasi ketat. Latihan: Mengapa tegangan penuh baterai 14S Li-ion (58,8 V) perlu dipantau ketat terhadap lonjakan pengereman regeneratif?</p>
  <h4>Batas Cakupan</h4><p>Standar tegangan tinggi kendaraan listrik penumpang penuh (ISO 6469) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Memberikan batas keselamatan bagi pembaca Bab 17 (EV).</p>
  <h4>Kesalahan umum</h4><p>Menyentuh kedua terminal bus DC baterai 72 V–96 V dengan tangan basah sambil menganggap tegangan DC tidak berbahaya.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan Mekanis Benda Berputar Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur pelindung mekanis terhadap poros, kopling, dan baling-baling yang dapat lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar pemeriksaan pengamanan mekanis sebelum uji putar pertama.</p>
  <h4>Poin bahasan</h4><p>Penggunaan pelindung akrilik/polikarbonat saat menguji baling-baling atau roda gila (flywheel) [S5]; pemeriksaan kekencangan mur/baut pengunci (threadlocker sedang) [S4]; menjaga rambut panjang, dasi, dan kabel longgar jauh dari rotor outrunner [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = Lock-Out Tag-Out (memutus sumber energi saat perawatan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan uji pertama: (1) uji tanpa beban/tanpa baling-baling; (2) amati arus I_0; (3) pasang beban dengan pelindung mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baling-baling karbon 10 inci pada 12.000 rpm memiliki kecepatan ujung bilah v = ω · r = 1.256,6 × 0,127 = 159,6 m/s (574,5 km/jam!), sangat berbahaya bila menghantam benda atau tangan. Latihan: Hitung kecepatan ujung bilah baling-baling 5 inci (r = 0,0635 m) pada 25.000 rpm (hasil: 166,2 m/s).</p>
  <h4>Batas Cakupan</h4><p>Hanya keselamatan kerja bengkel/laboratorium dasar.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada seluruh uji dinamometer Bab 19E.</p>
  <h4>Kesalahan umum</h4><p>Menahan rotor yang berputar cepat menggunakan jari atau tang secara langsung untuk mencoba menilai torsinya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Standar IEC Terkait Mesin Listrik dan Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan nomor standar resmi IEC yang menjadi acuan kredibel bagi produk BLDC komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengutip ruang lingkup standar IEC 60034-1, IEC TS 60034-30-2, dan kelas proteksi IP.</p>
  <h4>Poin bahasan</h4><p>IEC 60034-1: rating dasar, siklus kerja S1–S8, dan batas kenaikan suhu kelas isolasi B/F/H [S4]; IEC TS 60034-30-2: klasifikasi efisiensi IE1–IE5 untuk motor berkecepatan variabel termasuk magnet permanen [S4]; IEC 60529: kode perlindungan debu dan air (IP) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>IE = International Efficiency class; IP = Ingress Protection.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dokumentasi produk: catat edisi standar, tegangan nominal, kelas isolasi, dan derajat proteksi IP pada nameplate.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor pompa kolam renang BLDC ber-rating 48 V dilengkapi label kelas isolasi F (155 °C), tugas kontinu S1, dan selubung IP68 sesuai standar IEC terkait [S4]. Latihan: Sebutkan perbedaan fokus antara IEC 60034-1 dan IEC TS 60034-30-2.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi lokal spesifik (SNI/UL/CE) memerlukan verifikasi dokumen terbaru dari lembaga uji terkait.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali klaim efisiensi di Bab 1D dan Bab 14 dengan standar internasional.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan klaim 'IE4' atau 'tahan air' pada lembar spesifikasi tanpa mengetahui syarat pengujian standarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Proyek Integrasi Terpadu: Pengendali & Pengujian BLDC 24 V</h2></summary>
<p><strong>Catatan:</strong> Bab penutup memandu pembaca merakit, menguji, dan memvalidasi satu sistem penggerak BLDC 24 V 250 W ber-efisiensi sistem di atas 85% dari awal hingga tuntas.</p>
  <details>
  <summary><h3>A. Spesifikasi Proyek dan Arsitektur Sistem 24 V 250 W</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan target terukur proyek akhir buku: daya poros kontinu, kecepatan kerja, proteksi, dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dokumen spesifikasi sistem terpadu lengkap sebelum merakit perangkat keras.</p>
  <h4>Poin bahasan</h4><p>Target daya poros kontinu 250 W pada 24 V nominal (baterai 6S atau catu DC arus tinggi) [S4]; motor BLDC 24 V ber-sensor Hall 120° dengan efisiensi katalog sekitar 90% [S5]; target efisiensi total sistem di atas 85% dengan proteksi OCP, UVLO, dan OTP [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_out = 250 W; V_bus = 24 V; I_max ≈ 15 A; Target η_sys > 85%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur arsitektur: Catu 24 V + Fuse 20 A → Kapasitor Bulk Low-ESR → Inverter 3-Fasa (6× MOSFET 60 V) → Motor BLDC 120° Hall → Load Cell Rig.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada target η_sys = 87% dan daya poros 250 W, daya input DC yang ditarik = 250 / 0,87 = 287,4 W (arus 11,97 A pada 24 V). Latihan: Tentukan nilai sekring aman dan rating arus kontinu minimum MOSFET untuk proyek 24 V / 250 W ini (hasil: fuse 15–20 A; MOSFET 60 V, minimal 30 A).</p>
  <h4>Batas Cakupan</h4><p>Proyek ini dibatasi pada tegangan ekstra rendah aman (24 V DC) untuk laboratorium mandiri.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–20 ke dalam satu proyek nyata yang dapat diuji.</p>
  <h4>Kesalahan umum</h4><p>Melangsungkan uji beban penuh tanpa menyusun diagram blok dan titik pengukuran daya sejak awal.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Perangkat Keras dan Pengkabelan Aman</h3></summary>
  <p><strong>Catatan:</strong> Memandu pemasangan MOSFET, driver gerbang, kapasitor low-ESR, resistor shunt, dan konektor sensor Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kontinuitas, resistansi pull-up, dan isolasi sebelum menyalakan catu daya pertama kali.</p>
  <h4>Poin bahasan</h4><p>Pemasangan heatsink dengan pad isolator silikon [S4]; penempatan kapasitor keramik decoupling 100 nF + elektrolitik low-ESR 1.000 μF/35 V di dekat pin V_bus inverter [S4]; penyambungan kabel fasa terpelintir (twisted) terpisah dari jalur Hall [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Smoke Test = uji nyala pertama memakai catu daya berbatas arus (1 A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pra-daya: (1) uji tidak ada hubung singkat V_bus–GND; (2) verifikasi pull-up 4,7 kΩ Hall ke 3,3/5 V; (3) periksa polaritas baterai dua kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat uji awal dengan catu daya dibatasi 1 A pada 24 V, arus diam sistem kontrol terukur hanya 45 mA (1,08 W), menandakan tidak ada hubung singkat di jembatan maupun regulator logika. Latihan: Mengapa sangat disarankan memakai resistor pembatas atau catu daya current-limited pada penyalaan pertama?</p>
  <h4>Batas Cakupan</h4><p>Layout Gerber PCB 4-lapis spesifik tidak disertakan sebagai file biner di blueprint.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin perangkat keras Bab 7 dan keselamatan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyambung baterai LiPo 6S arus besar tanpa melakukan smoke test arus terbatas terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Pemrograman State Machine Komutasi 6-Langkah & Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kerangka logika firmware: pembacaan interupsi Hall, lookup table CW/CCW, PWM komplementer, dan fault handler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan alur firmware terstruktur dengan dead-time aman dan soft-start.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi timer PWM komplementer 24 kHz dengan dead-time 250 ns [S2]; pemetaan interupsi perubahan pin Hall (EXTI) menuju tabel sakelar Q1–Q6 [S1][S2]; integrasi fault handler untuk kode ilegal 000/111, OCP, UVLO, dan OTP [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>EXTI = External Interrupt; ISR = Interrupt Service Routine.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur ISR Hall: Baca (H_A, H_B, H_C) → Cek legalitas (bukan 000/111) → Ambil masker Q1–Q6 sesuai DIR → Perbarui register timer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor 8 kutub (p = 4) berputar 3.000 rpm (f_e = 200 Hz), frekuensi interupsi Hall adalah 6 × 200 = 1.200 Hz (jeda 833 μs antar ISR), sangat ringan bagi MCU modern (menghabiskan di bawah 1% beban CPU!). Latihan: Hitung beban frekuensi interupsi Hall bila kecepatan motor naik ke 6.000 rpm (hasil: 2.400 Hz).</p>
  <h4>Batas Cakupan</h4><p>Kode pseudo bersifat agnostik mikrokontroler (dapat diterjemahkan ke STM32, dsPIC, atau ESP32).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan tabel Bab 6, PWM Bab 8, dan proteksi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang fungsi delay milidetik atau perintah print serial di dalam ISR komutasi Hall sehingga motor tersendat.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Eksperimental: Kurva Efisiensi dan Kenaikan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Melakukan pengambilan data uji bertahap dari beban 20% hingga 100% rating dan memverifikasi suhu tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara kuantitatif apakah sistem proyek mencapai target efisiensi di atas 85%.</p>
  <h4>Poin bahasan</h4><p>Catat V_bus, I_bus, kecepatan rpm, gaya load cell, suhu heatsink ESC, dan suhu casing motor setiap 5 menit hingga tunak [S4]; verifikasi efisiensi total pada 50%, 75%, dan 100% beban [S5]; pastikan tidak ada lonjakan suhu berbahaya [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Steady-State Thermal = perubahan suhu di bawah 1 °C dalam 10 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung di setiap titik beban: P_in = V_bus · I_bus; P_out = T · ω; η_sys = (P_out / P_in) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran beban 100% mencatat V_bus = 23,8 V, I_bus = 12,1 A (P_in = 287,98 W), torsi 0,796 N·m pada 3.000 rpm (P_out = 250,1 W) → η_sys = 86,84%, suhu heatsink stabil di 58 °C (target lulus!). Latihan: Susun skenario jika pada beban 20% (50 W), efisiensi turun menjadi 71% — jelaskan mengapa hal ini tetap normal secara fisika.</p>
  <h4>Batas Cakupan</h4><p>Uji keandalan berjangka 1.000 jam berada di luar cakupan buku pembelajaran.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur dynamometer rig Bab 19E.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pengukuran suhu setelah hanya 1 menit berjalan sehingga melewatkan pemanasan kumulatif sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akhir, Dokumentasi, dan Jembatan ke Topik Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 19 dengan rangkuman capaian kunci, perbandingan rumpun, serta arah belajar ke depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan laporan uji lengkap dan menentukan kelanjutan studi motor listrik berikutnya.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi empat pilar BLDC: konstanta Kv/Ke/Kt/Km, komutasi Hall vs BEMF sensorless, desain inverter 3-fasa, serta optimasi efisiensi di atas 85% [S1][S5]; penegasan batas Buku 19 terhadap buku kandidat PMSM (FOC d–q penuh) [S3]; arah lanjut ke Buku 20 dalam rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan Validasi Akhir = ringkasan spesifikasi, skema, tabel efisiensi, dan analisis gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Empat kriteria kelulusan proyek: (1) putar halus dua arah; (2) semua proteksi teruji aktif; (3) η_sys puncak melampaui 85%; (4) kenaikan suhu stabil aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah memvalidasi sistem BLDC 24 V 250 W ber-efisiensi 86,84% pada proyek akhir ini, pengembang yang membutuhkan kontrol posisi sudut 0,01° tanpa riak torsi untuk lengan robot presisi dapat melangkah ke Buku 17 (Servo Closed-Loop) atau kandidat buku PMSM. Latihan: Tuliskan satu perbaikan desain perangkat keras yang akan menurunkan rugi daya proyek Anda sebesar minimal 1% lagi (misal mengganti MOSFET R_ds,on 8 mΩ menjadi 3 mΩ).</p>
  <h4>Batas Cakupan</h4><p>Menutup ruang lingkup Buku 19 tanpa memasukkan modul PMSM lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keseluruhan perjalanan Bab 1–21 dengan buku tetangga pada rumpun yang sama.</p>
  <h4>Kesalahan umum</h4><p>Mengakhiri proyek tanpa menyimpan dokumentasi tabel kalibrasi, versi firmware, dan hasil pengukuran efisiensi.</p>
  </details>
</details>

<details>
<summary><h2>Sumber Acuan Utama</h2></summary>
<p><strong>Catatan:</strong> Daftar enam sumber primer, catatan aplikasi industri, dan standar internasional yang dirujuk secara konsisten melalui penanda inline <code>[S1]</code>–<code>[S6]</code> di seluruh Bab 1–21.</p>
<ul>
<li><strong>[S1]</strong> Barrera, A. (Texas Instruments — TI Precision Labs: Motor Drivers). <em>Comparison of Commutation Methods</em> (Trapezoidal 120°/150°, Sinusoidal 180°, dan Field-Oriented Control). <a href="https://www.ti.com/content/dam/videos/external-videos/en-us/5/3816841626001/6146059129001.mp4/subassets/comparison_of_commutation_methods.pdf">TI PDF</a></li>
<li><strong>[S2]</strong> Microchip Technology (2026). <em>Introduction to Six-Step Brushless DC (BLDC) Motor Commutation</em>. Developer Help — Motor Control Applications (dsPIC DSCs). <a href="https://developerhelp.microchip.com/xwiki/bin/view/applications/motors/control-algorithms/bldc/timed/">Microchip Developer Help</a></li>
<li><strong>[S3]</strong> Outer Reef Technologies (2021) &amp; Performance Motion Devices (PMD Corp.). <em>FOC vs. Six-Step BLDC Control / Trapezoidal vs. Sinusoidal vs. FOC</em>. <a href="https://outerreeftech.com/blogs/news/why-field-oriented-motor-control-outperforms-all-other-methods">Outer Reef Tech</a> · <a href="https://www.pmdcorp.com/quickbytes/trapezoidal-commutation-vs-sinusoidal-commutation-vs-foc-choosing-the-right-bldc-control-strategy">PMD Corp</a></li>
<li><strong>[S4]</strong> International Electrotechnical Commission (IEC). <em>IEC 60034-1 (Rating and Performance, Thermal Insulation Classes B/F/H) &amp; IEC TS 60034-30-2 (Efficiency Classes of Variable Speed AC/PM Motors)</em>.</li>
<li><strong>[S5]</strong> RFTools (2026) &amp; Greensky Power Engineering Reference. <em>BLDC Motor Basics &amp; Sizing: Kv Rating, Kt/Ke/Km Relationship, Losses, Thermal Limits, and Drone Sizing</em>. <a href="https://rftools.io/blog/bldc-motor-sizing-kv-torque-efficiency/">RFTools</a> · <a href="https://greensky-power.com/brushless-dc-motor-bldc-basics/">Greensky Power</a></li>
<li><strong>[S6]</strong> Source Robotics (2025). <em>Motor Constants KV, Kt, Ke, Km Explained</em> (hubungan konversi sinusoidal 8,27/Kv vs trapesium/SI 9,5493/Kv). <a href="https://source-robotics.com/blogs/blog/motor-constants-kv-kt-ke-km-explained">Source Robotics</a></li>
</ul>
</details>
