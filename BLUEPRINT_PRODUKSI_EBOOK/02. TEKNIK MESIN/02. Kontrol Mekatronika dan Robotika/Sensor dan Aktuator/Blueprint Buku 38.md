<h1>Suhu yang Terbaca: RTD, Termokopel, dan Thermistor</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 02. Kontrol Mekatronika dan Robotika | Rumpun Sensor dan Aktuator | Buku 38.</p>

<p><strong>Batas Cakupan:</strong> Skala suhu termodinamik dan ITS-90; mekanisme perpindahan panas pada sensor suhu; RTD platina, nikel, dan tembaga berdasarkan persamaan Callendar-Van Dusen dan kelas toleransi IEC 60751:2022; konfigurasi kabel 2-kawat, 3-kawat, dan 4-kawat; pemanasan sendiri (self-heating) serta antarmuka transmitter RTD; termokopel (efek Seebeck, hukum termoelektrik, karakteristik tipe J/K/N/T/E/S/R/B menurut IEC 60584-1:2013 dan NIST Monograph 175), kompensasi sambungan dingin (CJC), kabel ekstensi/kompensasi, degradasi dan drift, serta proteksi derau/ground loop/burnout; thermistor NTC/PTC (persamaan Beta, Steinhart-Hart, pembagi tegangan, linearisasi analog/digital, dan resolusi ADC); pirometer inframerah non-kontak (Stefan-Boltzmann, emisivitas, D:S, dan jendela optik); pengantar sensor kelembapan terkait suhu (RH, titik embun, kapasitif/resistif); pemasangan mekanik, kedalaman celup, dan desain thermowell; anggaran ketidakpastian pengukuran suhu berdasarkan GUM (JCGM 100:2008); diagnostik, verifikasi lapangan, metodologi pemilihan sistematis, dan lima studi kasus terpadu. TIDAK mengulang teori umum terminologi dan dinamika sensor (milik Buku 37), TIDAK membahas desain rinci PCB penguat/ADC presisi (milik Buku 44), TIDAK membahas kalibrasi laboratorium primer dan akreditasi ISO/IEC 17025 (milik Buku 48), serta tidak membahas sistem berinstrumen keselamatan (SIS/SIL) maupun kontrol proses penuh (Bidang 04 KELISTRIKAN).</p>

<h2>Daftar Bab Buku 38</h2>

<details>
<summary><h2>Bab 1: Skala Suhu Internasional dan Dasar Fisika Pengukuran Termal</h2></summary>
<p><strong>Catatan:</strong> Landasan konseptual suhu termodinamik, skala ITS-90, titik tetap definisi, serta perbedaan perpindahan panas pada sensor suhu kontak dan non-kontak.</p>
  <details>
  <summary><h3>A. Konsep Suhu Termodinamik, Kelvin, dan Celcius</h3></summary>
  <p><strong>Catatan:</strong> Membedakan suhu sebagai besaran intensif dari kalor sebagai energi berpindah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konsep suhu termodinamik (T dalam K) dan suhu Celcius (t dalam °C) beserta konversi baku sesuai SI dan ITS-90.</p>
  <h4>Poin bahasan</h4><p>Kesetimbangan termal dan Hukum Nol Termodinamika; suhu sebagai besaran intensif versus energi kalor (ekstensif); definisi kelvin (K) dan derajat Celcius (°C); selisih suhu ΔT = Δt dalam satuan K atau °C; kesalahan penggunaan skala Fahrenheit atau Rankine dalam dokumen rekayasa SI.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu termodinamik T dinyatakan dalam kelvin (K). Suhu Celcius t didefinisikan sebagai t/°C = T/K - 273,15. Selisih suhu ΔT (dalam K) sama secara numerik dengan Δt (dalam °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>T/K = t/°C + 273,15; ΔT(K) = Δt(°C). Langkah konversi: (1) pastikan apakah nilai merupakan suhu absolut atau selisih suhu; (2) tambahkan atau kurangkan 273,15 hanya untuk suhu absolut; (3) jangan menambahkan 273,15 pada nilai sensitivitas seperti Ω/°C atau µV/°C.</p>
  <h4>Contoh &amp; latihan</h4><p>Suhu proses t = 125,0 °C setara dengan T = 398,15 K. Kenaikan suhu Δt = 20,0 °C setara dengan ΔT = 20,0 K (bukan 293,15 K). Latihan: konversikan rentang operasi -40 °C hingga +260 °C ke skala kelvin dan hitung lebar rentang ΔT dalam K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan statistik konstanta Boltzmann atau definisi mikroskopik entropi dalam fisika termal.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi satuan bagi seluruh bab sensor suhu dari Bab 1B hingga Bab 19. Sumber: (Preston-Thomas, 1990; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan 273,15 ketika mengonversi toleransi atau sensitivitas suhu (misalnya mengubah ±0,5 °C menjadi ±273,65 K).</p>
  </details>
  <details>
  <summary><h3>B. Skala Suhu Internasional 1990 (ITS-90) dan Titik Tetap Utama</h3></summary>
  <p><strong>Catatan:</strong> Acuan praktis suhu global yang menjadi basis tabel RTD dan termokopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur skala ITS-90, peran titik tetap pendefinisi, serta alasan penggunaan notasi t90 pada tabel kalibrasi sensor industri.</p>
  <h4>Poin bahasan</h4><p>Sejarah transisi dari IPTS-68 ke ITS-90; rentang definisi ITS-90 dari 0,65 K hingga radiasi Planck suhu tinggi; contoh titik tetap (titik tripel air 0,01 °C, titik leleh galium 29,7646 °C, titik beku timah 231,928 °C, seng 419,527 °C, aluminium 660,323 °C, perak 961,78 °C); konsistensi antara tabel IEC 60751 dan IEC 60584 terhadap ITS-90.</p>
  <h4>Definisi &amp; notasi</h4><p>ITS-90 adalah skala suhu praktis internasional yang menetapkan suhu T90 (K) dan t90 (°C) melalui titik tetap fase murni dan instrumen interpolasi standar seperti termometer resistansi platina standar (SPRT).</p>
  <h4>Rumus &amp; prosedur</h4><p>t90/°C = T90/K - 273,15. Prosedur pengecekan standar: (1) pastikan tabel referensi RTD/termokopel mencantumkan basis ITS-90; (2) hindari mencampur tabel IPTS-68 lama dengan instrumen modern; (3) cantumkan t90 saat melaporkan kalibrasi presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik tripel air, T90 = 273,16 K (t90 = 0,01 °C). Selisih antara IPTS-68 dan ITS-90 sekitar beberapa persepuluh derajat di suhu tinggi sehingga pencampuran tabel dapat memicu bias sistematik. Latihan: identifikasi tiga titik tetap ITS-90 yang paling dekat dengan rentang kerja 0-500 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas realisasi primer sel titik tetap di laboratorium metrologi nasional maupun prosedur SPRT (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menjembatani konsep suhu Bab 1A ke persamaan standar RTD pada Bab 2 dan tabel termokopel ITS-90 pada Bab 7. Sumber: (Preston-Thomas, 1990; Burns et al., 1993).</p>
  <h4>Kesalahan umum</h4><p>Memakai koefisien polinomial IPTS-68 dari buku lama pada transmitter atau PLC modern yang mengacu ITS-90 tanpa koreksi.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Perpindahan Panas pada Sensor Suhu</h3></summary>
  <p><strong>Catatan:</strong> Konduksi, konveksi, dan radiasi menentukan seberapa dekat suhu elemen sensor dengan suhu media sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jalur konduksi, konveksi, dan radiasi yang menyebabkan selisih antara suhu medium proses dan suhu elemen pengindra.</p>
  <h4>Poin bahasan</h4><p>Konduksi melalui selubung (sheath), batang, dan kabel penghubung; konveksi paksa maupun bebas pada batas fluida-selubung; radiasi termal dari dinding pipa panas atau dingin; keseimbangan panas tunak pada ujung probe; konsep resistansi termal antarmuka (pasta termal, celah udara).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat termal pengukuran adalah selisih T_sensor - T_medium yang muncul karena kesetimbangan energi pada elemen sensor dipengaruhi oleh dinding pipa, lingkungan luar, atau radiasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_konv = h * A * (T_fluida - T_probe); Q_kond = k * A_c * (dT/dx); Q_rad = eps * sigma * A * (T_dinding^4 - T_probe^4). Langkah evaluasi: (1) petakan semua sumber panas ke probe; (2) perbesar koefisien h atau luas kontak fluida; (3) perkecil kebocoran konduksi menuju kepala sambungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa gas lambat (h kecil) dengan dinding lebih dingin dari gas, kehilangan panas radiasi dan konduksi batang membuat T_probe turun beberapa derajat di bawah T_gas. Latihan: sebutkan tiga cara meningkatkan kesetimbangan termal pada probe yang dipasang di udara kering.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi CFD rinci aliran fluida di sekitar thermowell maupun perancangan perpindahan panas industri penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analisis pemanasan sendiri RTD (Bab 5), galat kedalaman celup, dan desain thermowell (Bab 15). Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan suhu yang ditampilkan sensor selalu sama dengan suhu inti fluida tanpa mempertimbangkan radiasi dinding dan konduksi batang.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi Sensor Suhu Kontak dan Non-Kontak</h3></summary>
  <p><strong>Catatan:</strong> Gambaran menyeluruh kategori utama sensor suhu untuk penentuan teknologi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan teknologi sensor suhu ke dalam kategori kontak (RTD, termokopel, thermistor, IC semikonduktor) dan non-kontak (pirometer inframerah).</p>
  <h4>Poin bahasan</h4><p>Sensor kontak resistif logam (RTD platina, nikel, tembaga); sensor kontak termoelektrik aktif (termokopel); sensor kontak semikonduktor resistif (NTC/PTC) dan IC bandgap; sensor non-kontak radiometrik (pirometer IR); perbandingan awal rentang suhu, akurasi, linearitas, biaya, dan ketahanan mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor suhu kontak mencapai kesetimbangan termal langsung dengan objek yang diukur. Sensor suhu non-kontak mengukur fluks radiasi elektromagnetik termal yang dipancarkan permukaan objek tanpa sentuhan fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks klasifikasi kualitatif 5 kriteria: (1) rentang ukur (°C); (2) akurasi tipikal (°C); (3) kebutuhan eksitasi (aktif/pasif); (4) kecepatan respons; (5) ketahanan terhadap getaran dan atmosfer kimia.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ruang pendingin -20 hingga +10 °C dengan kebutuhan akurasi tinggi ±0,2 °C, RTD Pt100 atau NTC terkalibrasi lebih cocok daripada termokopel tipe K. Sebaliknya, tungku 1.100 °C memerlukan termokopel atau pirometer IR. Latihan: klasifikasikan lima skenario industri (baterai EV, boiler uap, rol baja panas, inkubator medis, pipa kriogenik) ke jenis sensor paling tepat.</p>
  <h4>Batas Cakupan</h4><p>Sensor IC semikonduktor (misalnya LM35/DS18B20) hanya disinggung sebagai pembanding dan bukan fokus utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan peta buku pada Bab 1 dengan pembahasan mendalam RTD (Bab 2-6), termokopel (Bab 7-10), thermistor (Bab 11-12), dan IR (Bab 13). Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memilih termokopel secara otomatis untuk semua aplikasi suhu rendah hanya karena harganya murah dan tahan banting.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 38 dan Hubungan dengan Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan batas materi agar tidak terjadi tumpang tindih dengan buku lain dalam rumpun Sensor dan Aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan materi yang tercakup di Buku 38 serta membedakannya dari terminologi umum Buku 37, pengkondisi sinyal Buku 44, dan kalibrasi laboratorium Buku 48.</p>
  <h4>Poin bahasan</h4><p>Posisi Buku 38 sebagai buku khusus pengukuran suhu dalam rumpun Sensor dan Aktuator; prasyarat karakteristik statik-dinamik dari Buku 37; pemisahan dari rangkaian penguat/ADC rinci pada Buku 44; pemisahan dari kalibrasi tungku suhu tinggi dan ISO/IEC 17025 pada Buku 48; pemisahan dari termografi listrik penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan adalah kontrak teknis yang menjaga kedalaman pembahasan sensor suhu tanpa mengulang teori dasar instrumentasi umum maupun detail elektronik mikro.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rujukan silang: (1) definisi umum akurasi, linearitas, dan GUM merujuk ke Buku 37; (2) detail karakteristik, standar, dan pemasangan sensor suhu dibahas di Buku 38; (3) desain filter/penguat presisi dirujuk ke Buku 44; (4) sertifikasi kalibrasi dirujuk ke Buku 48.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat membahas jembatan Wheatstone untuk RTD di Bab 4, buku ini fokus pada analisis sensitivitas resistansi dan galat kabel, bukan perancangan PCB penguat instrumentasi. Latihan: identifikasi buku rujukan yang tepat untuk tiga pertanyaan teknis lintas topik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan lengkap GUM (milik Buku 37) maupun detail sistem instrumentasi proses terintegrasi SIS/SIL (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengarahkan pembaca langsung menuju karakteristik RTD pada Bab 2. Sumber: (Fraden, 2016; JCGM 200:2012).</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang rangkaian PCB dingin-kompensasi presisi hanya dari panduan konseptual pemasangan sensor tanpa merujuk buku elektronika terkait.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Kerja dan Karakteristik RTD (Resistance Temperature Detector)</h2></summary>
<p><strong>Catatan:</strong> Fisika resistivitas logam murni, kurva resistansi terhadap suhu (R-T), serta perbandingan elemen Pt100, Pt1000, Ni100, dan Cu10.</p>
  <details>
  <summary><h3>A. Fisika Resistivitas Logam terhadap Suhu</h3></summary>
  <p><strong>Catatan:</strong> Dasar kenaikan resistansi listrik logam murni akibat hamburan fonon termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa resistansi logam murni (terutama platina) meningkat secara teratur dan stabil terhadap kenaikan suhu.</p>
  <h4>Poin bahasan</h4><p>Mekanisme hamburan elektron konduksi oleh getaran kisi (fonon); koefisien suhu resistansi positif (PTC) pada logam; keunggulan platina (stabilitas kimia tinggi, tidak mudah teroksidasi, titik leleh tinggi 1.768 °C, respons mendekati linear); pengaruh pengotor dan tegangan mekanik pada kurva R-T.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien suhu resistansi rata-rata alpha_0 = (R_100 - R_0) / (100 * R_0) dengan satuan Ω/(Ω·°C) atau °C^-1. Untuk platina standar IEC 60751, alpha_0 = 0,00385 °C^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>R(t) ≈ R_0 * (1 + alpha_0 * t) untuk pendekatan linear kasar; alpha_0 = (R(100 °C) - R(0 °C)) / (100 * R(0 °C)). Langkah: (1) catat R_0 pada 0 °C; (2) ukur R pada 100 °C; (3) verifikasi apakah elemen mengikuti kurva IEC 0,00385 atau standar laboratorium 0,00392.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Pt100 standar IEC 60751, R(0 °C) = 100,000 Ω dan R(100 °C) = 138,505 Ω sehingga alpha_0 = (138,505 - 100,000) / (100 * 100) = 0,0038505 °C^-1. Latihan: hitung nilai R(100 °C) untuk elemen Pt500 dengan alpha_0 yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori pita energi kuantum padatan secara matematis maupun rekayasa metalurgi pemurnian platina.</p>
  <h4>Keterkaitan</h4><p>Menggunakan skala t90 dari Bab 1B untuk masuk ke persamaan Callendar-Van Dusen pada Bab 2B. Sumber: (IEC 60751:2022; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sensor platina memiliki alpha_0 = 0,00385 tanpa memeriksa apakah sensor tersebut menggunakan spesifikasi JIS lama atau SPRT 0,00392.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Callendar-Van Dusen Menurut IEC 60751:2022</h3></summary>
  <p><strong>Catatan:</strong> Model matematis resmi yang menjadi spesifikasi baku RTD platina industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi nominal RTD platina (Pt100/Pt1000) pada rentang -200 °C hingga +850 °C menggunakan persamaan Callendar-Van Dusen IEC 60751:2022.</p>
  <h4>Poin bahasan</h4><p>Perubahan utama edisi ketiga IEC 60751:2022 (persamaan menjadi spesifikasi normatif, tabel numerik menjadi informasi pada Annex A); konstanta baku A, B, dan C; bentuk persamaan kuadrat untuk t &gt;= 0 °C dan polinomial orde empat untuk t &lt; 0 °C; pembalikan persamaan (mencari t dari R terukur).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta IEC 60751:2022: A = 3,9083 x 10^-3 °C^-1, B = -5,775 x 10^-7 °C^-2, dan C = -4,183 x 10^-12 °C^-4 (digunakan hanya untuk t &lt; 0 °C; bernilai 0 untuk t &gt;= 0 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk t &gt;= 0 °C: R(t) = R_0 * (1 + A*t + B*t^2). Untuk -200 °C &lt;= t &lt; 0 °C: R(t) = R_0 * [1 + A*t + B*t^2 + C*(t - 100)*t^3]. Langkah inversi (t &gt;= 0 °C): selesaikan persamaan kuadrat B*t^2 + A*t + (1 - R/R_0) = 0 dengan rumus akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Pt100 (R_0 = 100 Ω): R(0 °C) = 100,000 Ω, R(100 °C) = 138,505 Ω, R(200 °C) = 175,856 Ω, dan R(-100 °C) = 60,256 Ω. Untuk Pt1000, R(100 °C) = 1.385,05 Ω. Latihan: hitung R(150 °C) untuk Pt100 dan selisihnya terhadap pendekatan linear 100 * (1 + 0,00385 * 150).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup interpolasi polinomial deviasi SPRT pada ITS-90 untuk kalibrasi primer (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan numerik untuk kelas toleransi (Bab 3A) dan perhitungan galat kabel (Bab 4). Sumber: (IEC 60751:2022; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memakai suku C pada suhu positif (t &gt; 0 °C) atau menghilangkan suku C pada suhu kriogenik di bawah -50 °C sehingga muncul galat besar.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Pt100, Pt500, Pt1000, Ni100, dan Cu10</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan resistansi nominal dan jenis logam berdasarkan sensitivitas dan panjang kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik R_0, sensitivitas Ω/°C, rentang operasi, dan ketahanan terhadap galat kabel antara Pt100, Pt500, Pt1000, Ni100, dan Cu10.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas nominal Pt100 (~0,385 Ω/°C) vs Pt1000 (~3,85 Ω/°C); keunggulan Pt1000 pada sistem daya rendah dan kabel panjang 2-kawat; rentang sempit Ni100 (-60 hingga +180 °C, non-linear lebih besar); penggunaan Cu10 untuk belitan motor/generator (-200 hingga +260 °C, resistansi sangat kecil sehingga rentan galat kabel); kompatibilitas modul PLC/transmitter.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi nominal R_0 adalah nilai resistansi elemen RTD pada 0 °C. Sensitivitas absolut rata-rata S_R = dR/dt ≈ R_0 * alpha_0 dalam satuan Ω/°C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt_err = R_loop / (R_0 * alpha_0). Langkah perbandingan: (1) hitung sensitivitas Ω/°C tiap kandidat; (2) periksa modul pembaca yang tersedia; (3) nilai risiko arus bocor isolasi pada resistansi tinggi (Pt1000 di lingkungan lembap/suhu sangat tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Resistansi kabel total 1,0 Ω menimbulkan galat 1,0 / 0,385 = 2,60 °C pada Pt100, tetapi hanya 1,0 / 3,85 = 0,260 °C pada Pt1000 (sepuluh kali lebih kecil). Latihan: hitung galat yang sama untuk sensor Cu10 (alpha ≈ 0,00427 °C^-1, R_0 = 10 Ω).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail spesifikasi standar pabrikan khusus untuk RTD tembaga atau nikel di luar perbandingan teknis dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemilihan konfigurasi kawat pada Bab 4 dan studi kasus HVAC/motor pada Bab 19. Sumber: (IEC 60751:2022; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memilih Pt1000 untuk suhu sangat tinggi di atas 500 °C dengan kabel insulasi tipis tanpa menyadari bahwa resistansi isolasi yang turun dapat membebani elemen 1000 Ω lebih parah.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi Elemen RTD: Wire-Wound vs Thin-Film</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh struktur fisik elemen pengindra terhadap ukuran, biaya, ketahanan getaran, dan rentang suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konstruksi elemen RTD lilitan kawat (wire-wound) dan film tipis (thin-film) beserta implikasinya pada aplikasi industri.</p>
  <h4>Poin bahasan</h4><p>Elemen wire-wound dalam tabung keramik atau kaca (akurasi sangat tinggi, stabilitas jangka panjang unggul, rentang hingga 850 °C); elemen thin-film deposisi platina pada substrat keramik (ukuran kompak, biaya rendah, tahan getaran lebih baik, waktu respons cepat); fenomena regangan termal (thermal strain) dan hysteresis mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>RTD wire-wound melilitkan kawat platina murni di dalam atau di sekitar penyangga keramik/kaca. RTD thin-film mengendapkan lapisan platina tipis bermotif laser pada substrat alumina.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi konstruksi: (1) jika getaran tinggi dan ruang sempit pada -50 hingga +300 °C, utamakan thin-film; (2) jika memerlukan stabilitas tertinggi, akurasi kelas AA, atau suhu di atas 500 °C, pertimbangkan wire-wound atau thin-film kelas khusus; (3) periksa sertifikat uji getaran sesuai IEC 60751:2022.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada blok bantalan pompa sentrifugal bergetar, RTD thin-film yang terenkapsulasi baik cenderung lebih tahan putus dibanding wire-wound berpenyangga bebas. Latihan: pilih jenis konstruksi untuk tiga titik ukur (pipa uap 550 °C, pipa air dingin 8 °C, dan permukaan motor listrik bergetar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses mikrofabrikasi litografi atau sputtering vakum pada pembuatan chip thin-film.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan spesifikasi ketahanan mekanik dan kelas toleransi pada Bab 3. Sumber: (IEC 60751:2022; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang RTD wire-wound berlilitan kaca rapuh pada titik ukur kompresor bergetar tinggi tanpa peredaman atau pelindung mineral-insulated.</p>
  </details>
  <details>
  <summary><h3>E. Non-Linearitas Intrinsik Kurva R-T dan Kebutuhan Linearisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besarnya penyimpangan kurva Callendar-Van Dusen dari garis lurus ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kesalahan linearisasi jika kurva RTD platina didekati dengan garis lurus tunggal pada rentang suhu lebar.</p>
  <h4>Poin bahasan</h4><p>Tanda negatif pada koefisien B menyebabkan kemiringan dR/dt menurun saat suhu naik; perbandingan sensitivitas pada 0 °C vs 400 °C; metode linearisasi di transmitter/PLC (polinomial CVD inversi atau tabel pencarian/lookup table); dampak terhadap anggaran ketidakpastian.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas lokal RTD platina dR/dt = R_0 * (A + 2*B*t) untuk t &gt;= 0 °C. Galat linearisasi adalah selisih antara suhu hasil aproksimasi garis lurus dan suhu sejati CVD.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_R(t) = R_0 * (A + 2*B*t). Pada t = 0 °C: S_R = 0,3908 Ω/°C; pada t = 200 °C: S_R = 0,3677 Ω/°C. Langkah evaluasi: (1) hitung R(t) eksak di titik tengah rentang; (2) bandingkan dengan interpolasi linear antara ujung rentang; (3) nyatakan deviasi dalam °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rentang 0-200 °C, R_lin(100 °C) = (100,000 + 175,856)/2 = 137,928 Ω, sedangkan R_CVD(100 °C) = 138,505 Ω (selisih +0,577 Ω atau sekitar +1,50 °C). Latihan: hitung deviasi linearisasi di titik 200 °C untuk garis lurus yang ditarik antara 0 °C dan 400 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi algoritma spline kubik pada firmware mikrokontroler (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kebutuhan koreksi sinyal pada Bab 4 dan perbandingan linearitas dengan thermistor pada Bab 11. Sumber: (IEC 60751:2022; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor konversi tetap 0,385 Ω/°C untuk rentang 0-500 °C sehingga pembacaan melenceng beberapa derajat di bagian tengah dan atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kelas Toleransi, Akurasi, dan Pengkodean RTD Industri</h2></summary>
<p><strong>Catatan:</strong> Memahami spesifikasi toleransi AA, A, B, dan C menurut IEC 60751:2022, kode warna kabel, serta persyaratan selubung pelindung.</p>
  <details>
  <summary><h3>A. Kelas Toleransi AA, A, B, dan C Menurut IEC 60751:2022</h3></summary>
  <p><strong>Catatan:</strong> Rumus toleransi resmi dan perbedaan validitas rentang suhu tiap kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas deviasi izin Δt dalam °C untuk RTD kelas AA, A, B, dan C pada suhu kerja tertentu sesuai IEC 60751:2022.</p>
  <h4>Poin bahasan</h4><p>Rumus toleransi kelas AA, A, B, dan C; batas validitas suhu elemen wire-wound vs thin-film per kelas; penegasan bahwa sejak edisi 2008/2022 toleransi berlaku pada termometer rakitan lengkap (bukan elemen saja); makna praktis kelas 1/3 DIN atau 1/10 DIN yang sering dipakai vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi RTD adalah deviasi maksimum yang diizinkan Δt(t) antara suhu terhitung dari resistansi terukur terhadap kurva nominal IEC 60751:2022, dinyatakan dalam ±°C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelas AA: ±(0,10 + 0,0017*|t|); Kelas A: ±(0,15 + 0,002*|t|); Kelas B: ±(0,30 + 0,005*|t|); Kelas C: ±(0,60 + 0,01*|t|). Langkah: (1) pastikan kelas dan tipe elemen (W/F); (2) periksa apakah suhu operasi berada dalam rentang valid kelas tersebut; (3) hitung ±Δt pada suhu operasi aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada t = 100 °C: Kelas AA = ±0,270 °C, Kelas A = ±0,350 °C, Kelas B = ±0,800 °C, Kelas C = ±1,600 °C. Pada t = 250 °C: Kelas AA = ±0,525 °C, Kelas A = ±0,650 °C, Kelas B = ±1,550 °C. Latihan: hitung batas toleransi Kelas A dan B pada t = -50 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode uji penerimaan statistik batch pabrikan secara rinci atau kalibrasi primer (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menyambung kurva nominal Bab 2B menuju anggaran ketidakpastian tipe B pada Bab 16. Sumber: (IEC 60751:2022).</p>
  <h4>Kesalahan umum</h4><p>Memesan RTD Kelas A tetapi menyambungnya secara 2-kawat atau menggunakannya di luar rentang suhu valid kelas A.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Penandaan dan Kode Warna Kabel RTD</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi konfigurasi elemen tunggal, ganda (duplex), dan polaritas pasangan kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca penandaan rakitan RTD sesuai IEC 60751:2022 dan mengenali kode warna standar kabel merah/putih.</p>
  <h4>Poin bahasan</h4><p>Arti penandaan elemen (W/F), rentang suhu valid, jumlah kawat, dan kelas toleransi; kode warna standar IEC untuk 2-kawat (merah-putih), 3-kawat (2 merah + 1 putih), dan 4-kawat (2 merah + 2 putih); identifikasi elemen ganda (duplex) dengan kombinasi kawat berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan kawat dengan warna sama pada RTD 3-kawat atau 4-kawat terhubung ke ujung elemen platina yang sama sehingga membentuk jalur kompensasi atau pengukuran arus-tegangan terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi dengan multimeter: (1) ukur resistansi antar dua kawat sewarna (harus sangat kecil, resistansi kabel saja ~0,1-2 Ω); (2) ukur resistansi antar kawat beda warna (harus mendekati R(t_ruang), misalnya ~109,7 Ω pada 25 °C untuk Pt100); (3) pastikan tidak ada hubung singkat ke selubung logam (insulation resistance &gt; 100 MΩ).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah probe Pt100 3-kawat memiliki 2 kawat merah dan 1 putih. Pengukuran merah-merah terbaca 0,6 Ω, sedangkan merah-putih terbaca 110,3 Ω; maka resistansi elemen murni sekitar 110,3 - 0,6 = 109,7 Ω (~25,0 °C, karena jalur merah-putih juga melintasi 2 kawat yang nilainya sama dengan loop merah-merah). Latihan: rancang langkah pemeriksaan cepat multimeter untuk probe Pt100 duplex 3-kawat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengkodean warna khusus pabrikan non-IEC atau kabel kompensasi termokopel (dibahas pada Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk memasang konfigurasi 2-, 3-, dan 4-kawat pada Bab 4. Sumber: (IEC 60751:2022).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua kawat merah ke terminal input (+) dan (-) secara terbalik sehingga transmitter membaca hubung singkat (suhu di bawah -200 °C).</p>
  </details>
  <details>
  <summary><h3>C. Resistansi Isolasi dan Kekuatan Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sinyal mikrovolt/miliohm RTD bebas dari arus bocor ke tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran resistansi isolasi (IR) dan kekuatan dielektrik pada selubung RTD serta dampak masuknya kelembapan.</p>
  <h4>Poin bahasan</h4><p>Bahan isolasi serbuk MgO (magnesium oksida) yang bersifat higroskopis; standar minimal resistansi isolasi (umumnya &gt;= 100 MΩ pada suhu ruang dan tegangan uji rendah); gejala penurunan IR saat suhu naik; risiko kerusakan akibat tegangan uji megger berlebih pada RTD bertransmisi tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi isolasi adalah tahanan listrik antara sirkuit elemen RTD dan selubung logam pelindung (sheath). Kekuatan dielektrik adalah tegangan maksimum yang dapat ditahan tanpa tembus isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model arus bocor paralel: R_terukur = (R_RTD * R_iso) / (R_RTD + R_iso). Langkah verifikasi: (1) lepaskan sensor dari transmitter; (2) uji IR sesuai batas tegangan yang direkomendasikan IEC 60751 (misalnya 100 V DC untuk elemen standar); (3) catat penurunan tajam IR sebagai indikasi segel kabel bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kelembapan masuk ke Pt1000 sehingga R_iso turun menjadi 100 kΩ pada 100 °C (R_RTD = 1.385 Ω), maka R_terukur turun menjadi 1.366 Ω (galat semu -4,9 °C). Pada Pt100 (138,5 Ω), galat hanya sekitar -0,5 °C. Latihan: hitung R_terukur Pt1000 jika R_iso turun menjadi 50 kΩ pada 0 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian tegangan tinggi keselamatan listrik jaringan daya (Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kepekaan elemen resistansi tinggi dari Bab 2C terhadap derau dan kelembapan di Bab 15. Sumber: (IEC 60751:2022; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menembakkan insulation tester 1.000 V ke probe RTD mini sehingga merusak lapisan insulasi elemen.</p>
  </details>
  <details>
  <summary><h3>D. Stabilitas Jangka Panjang dan Drift Termal RTD</h3></summary>
  <p><strong>Catatan:</strong> Mengukur perubahan resistansi permanen akibat siklus panas dan kontaminasi kisi platina.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan drift termal reversibel dan irreversibel pada RTD serta faktor operasional yang mempercepat penuaan elemen.</p>
  <h4>Poin bahasan</h4><p>Stabilitas tinggi platina dibanding termokopel logam dasar; pengaruh suhu operasi maksimum, laju siklus termal, dan getaran mekanik; batas pergeseran resistansi pada uji ketahanan IEC 60751; kontaminasi ion logam pada suhu di atas 500 °C; penentuan interval kalibrasi ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Drift jangka panjang RTD adalah perubahan permanen nilai R_0 (pada 0 °C) setelah terpapar suhu tinggi atau siklus termal berulang selama periode waktu tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt_drift ≈ (R_0_akhir - R_0_awal) / (R_0_awal * alpha_0). Langkah evaluasi: (1) catat R_0 awal saat komisioning; (2) periksa R_0 pada titik es/kalibrasi ulang periodik; (3) bandingkan Δt_drift terhadap kelas toleransi aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah Pt100 mengalami kenaikan R_0 dari 100,00 Ω menjadi 100,12 Ω setelah 1 tahun operasi pada 400 °C, maka pergeseran nolnya sekitar +0,31 °C (melebihi batas Kelas A di 0 °C). Latihan: rancang catatan tren drift tahunan untuk 4 sensor suhu kritis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik keandalan Weibull atau prosedur akreditasi interval kalibrasi ISO/IEC 17025 (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menyambung spesifikasi kelas toleransi Bab 3A ke pemilihan interval perawatan pada Bab 17. Sumber: (IEC 60751:2022; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menganggap RTD tidak pernah mengalami drift hanya karena lebih stabil dibanding termokopel.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan RTD dalam Lingkungan Khusus: Kriogenik hingga Uap Panas</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian material selubung, kabel, dan batas kelas pada kondisi ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas penerapan RTD pada aplikasi suhu sangat rendah (-200 °C) dan suhu tinggi (hingga +600/+850 °C).</p>
  <h4>Poin bahasan</h4><p>Pemilihan kelas B/C di suhu kriogenik karena kelas AA/A memiliki rentang valid terbatas; bahaya difusi pengotor ke platina di atas 500 °C; pemilihan selubung SS 316L vs Inconel 600; penggunaan kabel PFA/PTFE vs fiberglass/MI (mineral insulated); risiko kondensasi pada segel transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Selubung mineral-insulated (MI) menempatkan kawat penghubung internal RTD di dalam selubung logam padat yang diisi serbuk MgO terkompaksi untuk ketahanan suhu tinggi dan getaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek kompatibilitas: (1) bandingkan suhu proses kontinu dan puncak terhadap rating selubung; (2) verifikasi rentang valid kelas toleransi; (3) pastikan segel transisi kabel ke selubung tidak melampaui suhu rating epoksi/kabel ekstensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran uap panas 480 °C, probe Pt100 dengan selubung SS 316L dan kabel ekstensi PVC biasa akan mengalami pelelehan insulasi kabel jika panjang leher pendingin tidak mencukupi. Latihan: tentukan spesifikasi selubung dan jenis insulasi kabel untuk ruang pembeku -80 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain bejana tekan atau pemilihan bahan tahan korosi metalurgi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan spesifikasi konstruksi Bab 2D dengan rekomendasi pemasangan pada Bab 15. Sumber: (IEC 60751:2022; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memperhatikan batas suhu ujung probe saja sambil melupakan batas suhu segel transisi kabel dan kepala terminal.</p>
  </details>
  <details>
  <summary><h3>F. Membaca Lembar Data RTD Industri secara Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menghindari jebakan spesifikasi tersembunyi antara akurasi elemen dan akurasi rakitan lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi lembar data RTD pabrikan untuk memverifikasi apakah angka akurasi, waktu respons, dan rentang suhu berlaku untuk unit terpasang lengkap.</p>
  <h4>Poin bahasan</h4><p>Perbedaan 'element accuracy' vs 'assembly accuracy'; kondisi aliran uji waktu respons (air 0,4 m/s vs udara 3 m/s); tegangan dan arus eksitasi maksimum yang diizinkan; koefisien disipasi pemanasan sendiri (self-heating mW/°C); kompatibilitas IP code kepala sambungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar data rakitan lengkap (complete assembly datasheet) menyatakan batas kinerja terukur pada terminal keluaran eksternal, bukan hanya pada chip sensor telanjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa 6 poin lembar data RTD: (1) jenis &amp; R_0; (2) kelas &amp; rentang valid; (3) jumlah kawat; (4) waktu respons t_0,5 dan t_0,9 beserta medianya; (5) batas arus eksitasi &amp; self-heating; (6) rating IP &amp; suhu lingkungan kepala sambungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua lembar data sama-sama menulis 't_0,5 = 2 s', tetapi vendor pertama mengujinya di air mengalir 0,4 m/s sedangkan vendor kedua di udara diam; kinerja lapangan keduanya berbeda sangat jauh. Latihan: bandingkan dua contoh spesifikasi RTD Pt100 untuk sistem HVAC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur audit pemasok atau manajemen pengadaan industri.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 3A-3E dan menyiapkan parameter teknis bagi rangkaian pengukuran di Bab 4-5. Sumber: (IEC 60751:2022; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membeli RTD murah tanpa memeriksa apakah klaim waktu respons diuji tanpa thermowell di air mengalir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konfigurasi Kabel RTD: 2-Kawat, 3-Kawat, dan 4-Kawat</h2></summary>
<p><strong>Catatan:</strong> Menghilangkan atau mengompensasi resistansi kabel penghubung agar akurasi elemen RTD dapat terealisasi di sistem pembaca.</p>
  <details>
  <summary><h3>A. Konfigurasi 2-Kawat dan Analisis Galat Resistansi Kabel</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian paling sederhana yang langsung menambahkan tahanan kabel ke hasil ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat suhu akibat resistansi kabel dan perubahan suhu lingkungan pada rangkaian RTD 2-kawat.</p>
  <h4>Poin bahasan</h4><p>Skema rangkaian 2-kawat; penjumlahan seri R_terukur = R_RTD + 2*R_lead; perhitungan galat untuk berbagai ukuran penampang kawat tembaga (AWG/mm^2) dan panjang kabel; perubahan R_lead akibat variasi suhu ruang; situasi ketika 2-kawat masih dapat diterima (kabel sangat pendek atau Pt1000).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada konfigurasi 2-kawat, kedua kabel yang membawa arus eksitasi juga sekaligus menjadi kabel pengukuran tegangan, sehingga resistansi bolak-balik 2*R_lead bergantung langsung pada R_RTD.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_terukur = R_RTD + 2*R_lead; R_lead = rho * L / A_wire; Δt_err = (2 * R_lead) / (R_0 * alpha_0). Langkah: (1) hitung panjang satu arah L; (2) tentukan resistansi per meter kabel; (3) kalikan dua untuk total loop; (4) bagi dengan sensitivitas lokal RTD.</p>
  <h4>Contoh &amp; latihan</h4><p>Kabel dengan R_lead = 0,50 Ω per konduktor (total 1,00 Ω) pada Pt100 menghasilkan galat +1,00 / 0,385 = +2,60 °C. Pada Pt1000, galatnya hanya +0,260 °C. Latihan: hitung panjang maksimum kabel tembaga 0,5 mm^2 (rho ≈ 0,0172 Ω·mm^2/m) agar galat 2-kawat Pt100 tidak melebihi 0,5 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pengimbangan resistansi tetap lewat trimming manual karena tidak mengompensasi drift suhu kabel.</p>
  <h4>Keterkaitan</h4><p>Menggunakan sensitivitas nominal dari Bab 2C untuk menunjukkan batas 2-kawat sebelum beralih ke 3-kawat pada Bab 4B. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya 1 kali panjang kabel (L) alih-alih 2 kali panjang bolak-balik (2L).</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi 3-Kawat dan Prinsip Kompensasi Kabel</h3></summary>
  <p><strong>Catatan:</strong> Standar de facto industri yang mengompensasi resistansi kabel dengan syarat ketiga kawat simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja kompensasi 3-kawat menggunakan jembatan Wheatstone atau dua sumber arus identik serta menghitung galat sisa akibat ketidaksimetrisan kabel.</p>
  <h4>Poin bahasan</h4><p>Rangkaian jembatan Wheatstone 3-kawat; skema sumber arus ganda (dual current source) modern; syarat kesamaan R_L1 = R_L2 = R_L3; sumber ketidaksimetrisan (panjang beda, sambungan terminal teroksidasi, korosi); kapan 3-kawat cukup untuk Kelas B vs kapan wajib naik ke 4-kawat.</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi 3-kawat menambahkan satu kawat ketiga pada sisi yang sama dengan salah satu ujung elemen agar resistansi satu pasang kabel dapat diukur atau diseimbangkan pada lengan jembatan berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk metode sumber arus ganda identik: V_diff = I * (R_RTD + R_L1 - R_L2) = I * R_RTD jika R_L1 = R_L2. Jika tidak simetris: Δt_sisa = |R_L1 - R_L2| / (R_0 * alpha_0). Langkah: (1) pastikan ketiga kawat sama jenis dan panjang; (2) kencangkan semua blok terminal; (3) periksa kesamaan resistansi tiap jalur.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kabel merah-1 memiliki resistansi 0,80 Ω dan kabel merah-2 (akibat terminal longgar) naik menjadi 0,95 Ω, terdapat selisih 0,15 Ω yang menyebabkan galat semu +0,39 °C pada Pt100. Latihan: bandingkan galat tersebut dengan kasus 2-kawat menggunakan kabel yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan regulator sumber arus konstan tingkat transistor (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi utama setelah 2-kawat (Bab 4A) dan dibandingkan terhadap presisi tertinggi 4-kawat pada Bab 4C. Sumber: (Fraden, 2016; IEC 60751:2022).</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel ekstensi campuran beda penampang atau menyambung kawat ketiga dengan kualitas buruk lalu mengira kompensasi 3-kawat tetap sempurna.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi 4-Kawat (Kelvin Sensing) untuk Akurasi Tertinggi</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan total jalur arus eksitasi dan jalur pembacaan tegangan berimpedansi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip pengukuran 4-kawat Kelvin dan menghitung penurunan efek pembebanan ketika voltmeter memiliki impedansi input sangat tinggi.</p>
  <h4>Poin bahasan</h4><p>Dua kawat arus (I+, I-) dan dua kawat tegangan (V+, V-); arus mendekati nol di jalur tegangan berkat impedansi input tinggi (MΩ-GΩ); kebebasan penuh dari ketidaksimetrisan panjang dan suhu kabel; syarat wajib untuk kelas AA/A akurasi tinggi dan laboratorium.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran 4-kawat (Kelvin) mengalirkan arus eksitasi I melalui sepasang kawat luar dan membaca jatuh tegangan V = I * R_RTD langsung pada terminal elemen menggunakan sepasang kawat dalam terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_sense = I * R_RTD * [R_in / (R_in + 2*R_lead + R_RTD)]. Jika R_in &gt;= 10 MΩ dan R_lead &lt;= 10 Ω, galat pembebanan mendekati nol (&lt; 0,001%). Langkah: (1) pastikan terminal V+/V- tersambung langsung sedekat mungkin ke ujung elemen; (2) jangan menyatukan kawat I dan V di tengah jalur panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah Pt100 Kelas AA dipasang sejauh 30 m dengan 4 kawat yang bahkan tidak sama panjang (resistansi masing-masing 1,2 Ω, 1,5 Ω, 1,1 Ω, 1,4 Ω). Karena jalur tegangan berarus hampir nol, pembacaan tetap akurat tanpa bias resistansi kabel. Latihan: hitung jatuh tegangan pada jalur arus 1,5 Ω bila arus eksitasi 1 mA dan pastikan tegangan kepatuhan sumber arus mencukupi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan tegangan diferensial mikrovolt atau penolakan mode bersama (CMRR) rangkaian penguat (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis galat kabel Bab 4A-4B dan terhubung ke antarmuka kelas AA pada Bab 3A. Sumber: (IEC 60751:2022; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keempat kawat ke transmitter dengan men-jumper dua pasang kabel di panel lokal sehingga pengukuran kembali berubah menjadi 2-kawat.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Wheatstone untuk Pengkondisian Awal RTD</h3></summary>
  <p><strong>Catatan:</strong> Model dasar konversi perubahan resistansi kecil menjadi tegangan diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan keluaran jembatan Wheatstone saat RTD mengalami perubahan suhu dan mengenali sifat non-linearitas bawaan jembatan.</p>
  <h4>Poin bahasan</h4><p>Persamaan keseimbangan jembatan; mode defleksi vs mode nol; sensitivitas jembatan V_out terhadap ΔR; non-linearitas bawaan jembatan saat ΔR tidak lagi sangat kecil dibanding R_0; batasan disipasi daya pada resistor lengan jembatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan Wheatstone adalah jaringan empat resistor yang menghasilkan tegangan diferensial V_out = 0 ketika rasio lengan berhadapan sama besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out = V_s * [R_RTD / (R_3 + R_RTD) - R_2 / (R_1 + R_2)]. Jika R_1 = R_2 = R_3 = R_0 dan R_RTD = R_0 + ΔR: V_out = V_s * [ΔR / (4*R_0 + 2*ΔR)]. Langkah: (1) pilih V_s rendah agar arus elemen tidak menyebabkan pemanasan sendiri; (2) periksa non-linearitas di ujung rentang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jembatan setimbang 100 Ω dengan V_s = 1,0 V, ketika Pt100 berada di 100 °C (ΔR = 38,505 Ω), V_out = 1,0 * [38,505 / (400 + 77,01)] = 80,72 mV. Latihan: bandingkan dengan aproksimasi linear V_s * ΔR / (4*R_0) dan hitung persentase selisihnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas jembatan Wheatstone DC statik tanpa desain penguat instrumentasi aktif.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan perubahan resistansi Bab 2B menuju perhitungan disipasi daya dan self-heating pada Bab 5. Sumber: (Bentley, 2005; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memakai tegangan eksitasi jembatan terlalu tinggi (misalnya 5-10 V) pada Pt100 sehingga elemen memanas sendiri beberapa derajat.</p>
  </details>
  <details>
  <summary><h3>E. Efek Termoelektrik Parasit (Thermal EMF) pada Sambungan Kabel</h3></summary>
  <p><strong>Catatan:</strong> Tegangan mikrovolt tak diinginkan yang muncul akibat perbedaan suhu di terminal RTD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme munculnya tegangan termoelektrik parasit pada rangkaian RTD arus rendah dan cara meminimalkannya.</p>
  <h4>Poin bahasan</h4><p>Pertemuan logam tidak sejenis (platina/nikel/tembaga/solder) pada blok terminal; dampak thermal EMF terhadap tegangan sinyal mV RTD pada arus eksitasi kecil; teknik pembalikan arus eksitasi (current reversal) untuk membatalkan EMF parasit; tata letak terminal isotermal.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal EMF parasit adalah tegangan Seebeck yang tidak diinginkan akibat adanya gradien suhu di antara sambungan logam berbeda dalam rangkaian pengukuran resistansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_ukur+ = I * R_RTD + V_EMF; V_ukur- = -I * R_RTD + V_EMF. Dengan pembalikan arus: R_RTD = (V_ukur+ - V_ukur-) / (2*I). Langkah: (1) samakan suhu terminal berpasangan; (2) hindari tiupan udara panas/dingin pada kepala terminal; (3) gunakan arus bolak-balik atau pembalikan arus pada instrumen presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Pt100 dengan arus eksitasi 0,2 mA, sinyal perubahan 1 °C hanya 0,2 mA * 0,385 Ω = 77 µV. Jika muncul thermal EMF parasit 15 µV, timbul bias sekitar 0,19 °C. Latihan: hitung besarnya bias dalam °C jika arus eksitasi dinaikkan menjadi 1,0 mA dengan thermal EMF yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fisika efek Seebeck secara menyeluruh dibahas khusus pada Bab 7 (Termokopel).</p>
  <h4>Keterkaitan</h4><p>Menjembatani tegangan rendah 4-kawat (Bab 4C) dengan batas arus eksitasi pada Bab 5. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan arus eksitasi terlalu rendah untuk menghindari self-heating tanpa menyadari rasio sinyal terhadap thermal EMF ikut memburuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Efek Pemanasan Sendiri (Self-Heating) dan Eksitasi RTD</h2></summary>
<p><strong>Catatan:</strong> Keseimbangan antara kebutuhan sinyal cukup besar terhadap thermal EMF dan pembatasan disipasi daya Joule pada elemen RTD.</p>
  <details>
  <summary><h3>A. Fisika Disipasi Joule dan Koefisien Self-Heating</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kenaikan suhu internal elemen akibat arus pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan suhu self-heating ΔT_sh pada RTD berdasarkan arus eksitasi, resistansi elemen, dan koefisien disipasi termal media.</p>
  <h4>Poin bahasan</h4><p>Daya disipasi Joule P = I^2 * R; definisi konstanta disipasi termal delta (mW/°C atau mW/K) pada media diam vs mengalir; perbedaan delta di udara diam vs air mengalir; pengaruh struktur elemen dan kapsulasi probe terhadap pembuangan panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien disipasi termal (dissipation constant) δ adalah daya listrik (mW) yang diperlukan untuk menaikkan suhu elemen sensor sebesar 1 °C di atas suhu lingkungan media pada kondisi aliran tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>P = I^2 * R_RTD; ΔT_sh = P / δ = (I^2 * R_RTD) / δ. Langkah: (1) peroleh nilai δ dari lembar data sesuai media dan laju aliran; (2) hitung P pada suhu maksimum operasi (karena R paling besar); (3) periksa apakah ΔT_sh jauh lebih kecil dari toleransi yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Pt100 di 100 °C (R = 138,505 Ω) dengan δ = 10 mW/°C: arus eksitasi 1,0 mA menghasilkan P = 0,1385 mW sehingga ΔT_sh = 0,01385 °C. Jika arus diturunkan menjadi 0,2 mA, P = 0,0055 mW dan ΔT_sh = 0,00055 °C. Latihan: hitung ΔT_sh untuk arus 3 mA di udara diam (δ = 2 mW/°C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan konduksi panas transien 3D di dalam lapisan substrat keramik.</p>
  <h4>Keterkaitan</h4><p>Menyambung rangkaian arus eksitasi Bab 4 dengan batas kepekaan thermal EMF Bab 4E. Sumber: (IEC 60751:2022; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka δ dari uji air mengalir untuk menilai self-heating sensor yang sebenarnya dipasang di udara diam.</p>
  </details>
  <details>
  <summary><h3>B. Trade-Off Arus Eksitasi: Self-Heating vs Rasio Sinyal-Derau</h3></summary>
  <p><strong>Catatan:</strong> Menentukan arus eksitasi optimal agar galat total tetap minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai arus eksitasi RTD yang menyeimbangkan galat pemanasan sendiri terhadap penurunan resolusi sinyal dan derau.</p>
  <h4>Poin bahasan</h4><p>Pola ketergantungan kuadratik self-heating terhadap arus (I^2) vs ketergantungan linear sinyal tegangan (I); perbandingan arus tipikal industri (0,1-1,0 mA untuk Pt100; 0,05-0,5 mA untuk Pt1000); dampak pemakaian sumber arus pulsa (pulsed excitation) untuk menghemat daya dan menekan panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus eksitasi optimal adalah rentang arus yang membuat ΔT_sh tetap di bawah ambang anggaran galat (misalnya &lt;= 0,05 °C) sekaligus menghasilkan sinyal tegangan mV memadai di atas lantai derau dan thermal EMF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas atas arus dari self-heating: I_max = sqrt((ΔT_sh_maks * δ) / R_maks). Langkah: (1) tetapkan ΔT_sh_maks (misalnya 10% dari toleransi kelas); (2) hitung I_max di suhu maksimum dan kondisi aliran terburuk; (3) pastikan tegangan I * R_0 dapat dibaca oleh ADC tanpa derau dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Pt1000 di 100 °C (R = 1.385 Ω) pada udara diam (δ = 2 mW/°C) dengan batas ΔT_sh_maks = 0,05 °C: I_max = sqrt((0,05 * 2e-3) / 1385) = 0,269 mA. Latihan: ulangi perhitungan untuk Pt100 pada kondisi batas yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan topologi ADC sigma-delta atau penguat low-noise (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kriteria pemilihan arus eksitasi bagi transmitter suhu (Bab 6) dan studi kasus baterai (Bab 19). Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arus eksitasi standar 1 mA secara langsung pada sensor Pt1000 berukuran mikro di udara diam sehingga timbul galat pemanasan sendiri signifikan.</p>
  </details>
  <details>
  <summary><h3>C. Eksitasi Berpulsa (Pulsed Excitation) pada Sistem Daya Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menekan daya rata-rata dan pemanasan elemen pada datalogger baterai dan IoT industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja eksitasi berpulsa dan menghitung reduksi daya rata-rata serta pemanasan sendiri efektif berdasarkan siklus kerja (duty cycle).</p>
  <h4>Poin bahasan</h4><p>Pengaktifan arus eksitasi hanya selama jendela konversi ADC; pengaruh konstanta waktu termal elemen terhadap puncak suhu sesaat; perhitungan duty cycle D = t_on / T_periode; kompensasi waktu stabilisasi RC kabel sebelum pencuplikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus kerja (duty cycle) D adalah perbandingan waktu arus eksitasi aktif (t_on) terhadap periode pengulangan pengukuran (T_periode).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_avg = D * I_peak^2 * R_RTD; ΔT_sh_avg = P_avg / δ. Langkah: (1) pastikan t_on cukup lama untuk kestabilan elektrik kabel (minimal 5 * tau_RC); (2) pastikan t_on jauh lebih pendek dari konstanta waktu termal sensor; (3) hitung P_avg dan konsumsi energi baterai.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Pt1000 diberi pulsa 1 mA selama 10 ms setiap 1.000 ms (D = 0,01), daya rata-rata turun 100 kali lipat dibanding mode kontinu sehingga ΔT_sh rata-rata praktis dapat diabaikan. Latihan: hitung pengurangan daya jika laju pengukuran dipercepat menjadi 10 Hz dengan t_on = 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman timer mikrokontroler atau protokol komunikasi nirkabel IoT.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis energi dari Bab 5B dan menjadi acuan bagi sensor nirkabel/thermistor (Bab 11). Sumber: (Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membuat pulsa terlalu sempit sehingga tegangan pada kapasitansi kabel panjang belum sempat stabil saat ADC membaca nilai.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Aliran Fluida terhadap Self-Heating</h3></summary>
  <p><strong>Catatan:</strong> Mengapa perubahan kecepatan fluida dapat tampak seperti fluktuasi suhu palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perubahan ΔT_sh ketika kondisi media berubah dari fluida diam menjadi mengalir atau sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan koefisien konveksi h dan konstanta disipasi δ terhadap kecepatan fluida; risiko perubahan pembacaan suhu semu saat pompa berhenti; penggunaan teknik pengujian dua arus (dual-current test) untuk mendeteksi besarnya self-heating di lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji dua arus adalah metode diagnostik untuk memperkirakan self-heating dengan mengukur suhu semu pada arus I_1 dan I_2 = sqrt(2) * I_1 (daya menjadi dua kali lipat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika P_2 = 2 * P_1, maka ΔT_sh(I_1) ≈ T_ukur(I_2) - T_ukur(I_1) sehingga T_sejati ≈ 2*T_ukur(I_1) - T_ukur(I_2). Langkah: (1) catat T pada arus rendah I_1; (2) naikkan arus ke sqrt(2)*I_1 hingga stabil; (3) hitung selisih sebagai estimasi ΔT_sh pada I_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji dua arus di udara diam, pembacaan pada 0,5 mA adalah 25,12 °C dan pada 0,707 mA adalah 25,20 °C; berarti pemanasan sendiri pada 0,5 mA sekitar 0,08 °C dan suhu sebenarnya sekitar 25,04 °C. Latihan: estimasikan T_sejati jika T(0,3 mA) = 40,05 °C dan T(0,424 mA) = 40,10 °C.</p>
  <h4>Batas Cakupan</h4><p>Metode dua arus mengasumsikan suhu medium konstan selama kedua pengukuran dan konstanta δ tetap linear.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep konveksi Bab 1C dengan ketidakpastian pengukuran suhu pada Bab 16. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji dua arus saat suhu proses sedang berubah sehingga selisih pembacaan keliru dianggap sebagai self-heating.</p>
  </details>
  <details>
  <summary><h3>E. Eksperimen Ringkas Penentuan Batas Arus Aman di Bangku Uji</h3></summary>
  <p><strong>Catatan:</strong> Prosedur praktis verifikasi self-heating pada prototipe sensor suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan pengukuran laboratorium sederhana untuk memverifikasi koefisien disipasi termal dan batas arus eksitasi aman RTD.</p>
  <h4>Poin bahasan</h4><p>Penyiapan media referensi stabil (udara diam terkendali atau bak air teraduk); pengukuran bertahap pada 3-4 level arus eksitasi; pencatatan waktu tunggu kestabilan termal; pemplotan ΔT terhadap daya P = I^2*R untuk mengekstrak kemiringan 1/δ.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva self-heating adalah grafik linier kenaikan suhu terukur terhadap daya disipasi listrik (mW) yang kemiringannya sama dengan resistansi termal sensor R_th = 1/δ (°C/mW).</p>
  <h4>Rumus &amp; prosedur</h4><p>R_th = ΔT_sh / P = (T_ukur - T_0) / (I^2 * R). Langkah: (1) pastikan kondisi termal medium tenang; (2) ukur R pada arus terendah sebagai T_0 awal; (3) naikkan arus bertahap dan tunggu kondisi tunak; (4) lakukan regresi linear untuk mendapatkan R_th dan δ = 1/R_th.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji Pt100 dalam udara tenang menghasilkan kenaikan suhu 0,04 °C pada 0,1 mW dan 0,20 °C pada 0,5 mW; kemiringan R_th = 0,40 °C/mW sehingga δ = 2,5 mW/°C. Latihan: tentukan batas arus aman agar ΔT_sh &lt;= 0,02 °C.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk verifikasi rekayasa dasar, bukan penentuan konstanta disipasi terakreditasi ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyediakan parameter nyata bagi anggaran ketidakpastian Bab 16. Sumber: (IEC 60751:2022; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menutup sensor dengan tangan atau meniupkan udara saat uji di udara diam sehingga nilai δ menjadi meleset jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Transmitter RTD, Deteksi Kabel Putus, dan Integrasi Awal</h2></summary>
<p><strong>Catatan:</strong> Penggunaan transmitter suhu 4-20 mA, linearisasi internal, diagnostik putus kawat, serta antarmuka ke sistem kendali.</p>
  <details>
  <summary><h3>A. Head-Mounted vs DIN-Rail RTD Transmitter</h3></summary>
  <p><strong>Catatan:</strong> Pertimbangan pemasangan pengubah sinyal dekat sensor dibanding di dalam panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan dan kelemahan transmitter RTD tipe head-mounted (di kepala probe) dan DIN-rail (di kabinet kontrol).</p>
  <h4>Poin bahasan</h4><p>Pengurangan panjang kabel sensitif miliohm pada head-mounted; proteksi derau EMI dengan konversi dini ke 4-20 mA; kemudahan akses kalibrasi dan perawatan pada DIN-rail; batas suhu lingkungan elektronik head-mounted (-40 hingga +85 °C); pilihan isolasi galvanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Transmitter suhu adalah perangkat yang membaca resistansi RTD, melakukan linearisasi Callendar-Van Dusen, dan mengubahnya menjadi sinyal keluaran standar (misalnya 4-20 mA atau sinyal digital HART).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi lokasi: (1) jika jarak ke PLC &gt; 15 m dan jalur berdekatan dengan kabel motor VFD, utamakan head-mounted; (2) jika suhu sekitar kepala sambungan &gt; 85 °C atau getaran ekstrem, utamakan DIN-rail dengan kabel berpelindung; (3) periksa kebutuhan isolasi untuk menghindari ground loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gudang pabrik dengan jarak sensor-PLC sejauh 60 m melewati jalur kabel daya, head-mounted transmitter 4-20 mA jauh lebih tahan derau daripada menarik kabel Pt100 3-kawat langsung ke PLC. Latihan: pilih tipe transmitter untuk sensor di atas oven bersuhu lingkungan sekitar 95 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan protokol komunikasi digital HART/Fieldbus secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyambung konfigurasi kabel Bab 4 dengan praktik pemasangan dan perlindungan EMI pada Bab 15. Sumber: (Fraden, 2016; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memasang head-mounted transmitter di area panas di atas rating 85 °C sehingga layar dan komponen elektronik mengalami drift atau gagal dini.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Kegagalan Sensor: Open-Circuit dan Short-Circuit (NAMUR NE 43)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sinyal kegagalan kabel dari pembacaan suhu proses ekstrem yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan logika batas arus gagal (upscale/downscale burnout) untuk mendeteksi kabel RTD putus atau hubung singkat secara aman.</p>
  <h4>Poin bahasan</h4><p>Rentang normal 4-20 mA (0-100% span); arus peringatan bawah (&lt;= 3,6 mA) dan atas (&gt;= 21,0 mA) sesuai konvensi NAMUR NE 43; pemilihan mode fail-safe upscale vs downscale sesuai risiko proses; deteksi putusnya masing-masing kawat pada 3/4-kawat.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi diagnostik burnout memaksa keluaran transmitter ke luar rentang ukur normal (misalnya 3,5 mA atau 21,5 mA) ketika rangkaian sensor terdeteksi putus atau hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemetaan aman: (1) jika kegagalan sensor pada pemanas harus segera mematikan elemen pemanas, pilih mode upscale (seolah-olah suhu sangat panas) agar pengendali memutus daya; (2) petakan nilai &lt;= 3,6 mA dan &gt;= 21,0 mA sebagai alarm 'Sensor Fault' di PLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemanas minyak termal, pemilihan fail-safe upscale (&gt;= 21 mA) menyebabkan PLC membaca kondisi lebih-panas palsu dan langsung mematikan burner jika kabel RTD putus. Latihan: tentukan mode fail-safe yang tepat untuk pengendali pendingin chiller.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sistem berinstrumen keselamatan SIL/SIS menurut IEC 61511.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari keandalan sistem dan pemeliharaan awal pada Bab 17. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengonfigurasi PLC untuk membaca 0 mA atau 21 mA sebagai angka suhu valid alih-alih memicu alarm kerusakan sensor.</p>
  </details>
  <details>
  <summary><h3>C. Ranging, Span, dan Efek Turndown pada Transmitter RTD</h3></summary>
  <p><strong>Catatan:</strong> Memahami dampak penyempitan rentang terhadap resolusi sinyal 4-20 mA dan akurasi total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resolusi suhu dan galat konversi analog ketika rentang transmitter (LRV-URV) dipersempit atau diperlebar.</p>
  <h4>Poin bahasan</h4><p>Lower Range Value (LRV) dan Upper Range Value (URV); perhitungan skala linier suhu ke 4-20 mA; perbandingan galat input sensor (°C) vs galat keluaran analog (% span); keuntungan penyempitan span terhadap resolusi ADC PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Span transmitter adalah selisih URV - LRV (°C). Galat total gabungan mengikuti jumlah kuadrat akar dari galat sensor, galat input A/D transmitter, dan galat konversi D/A ke arus loop.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_out = 4 + 16 * [(t - LRV) / (URV - LRV)] (mA). t = LRV + [(I_out - 4) / 16] * (URV - LRV). Langkah: (1) tetapkan LRV dan URV sedikit di luar rentang operasi normal; (2) hitung sensitivitas mA/°C; (3) hitung ketidakpastian gabungan RSS.</p>
  <h4>Contoh &amp; latihan</h4><p>Transmitter 0-100 °C memiliki sensitivitas 0,16 mA/°C, sedangkan 0-400 °C hanya 0,04 mA/°C. Jika pembacaan arus memiliki ketidakpastian 0,016 mA, galat pada rentang 0-100 °C adalah 0,10 °C, sedangkan pada 0-400 °C menjadi 0,40 °C. Latihan: hitung arus keluaran saat suhu 62,5 °C pada transmitter berskala -20 hingga +180 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman penskalaan spesifik merek PLC tertentu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep span dan resolusi dari Buku 37 langsung ke instrumen RTD. Sumber: (IEC 60751:2022; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan rentang default pabrik -200 hingga +850 °C untuk ruang bersih yang hanya beroperasi pada 18-26 °C sehingga resolusi sinyal terbuang.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Galvanik dan Pencegahan Ground Loop</h3></summary>
  <p><strong>Catatan:</strong> Melindungi sinyal RTD dari perbedaan potensial tanah antar gedung atau panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana ground loop mengacaukan pembacaan transmitter suhu dan bagaimana isolasi galvanik memutus jalur arus bocor.</p>
  <h4>Poin bahasan</h4><p>Penyebab ground loop pada sistem RTD dengan selubung terhubung tanah (grounded); isolasi 2-arah (input-output) vs 3-arah (input-output-power); dampak arus DC/AC bocor terhadap pembacaan tegangan kecil; syarat pemasangan barrier intrinsik pada area berbahaya (ringkasan).</p>
  <h4>Definisi &amp; notasi</h4><p>Ground loop adalah lintasan arus tak diinginkan yang terbentuk ketika dua titik pentanahan pada rangkaian sensor dan sistem penerima berada pada potensial tegangan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mitigasi: (1) gunakan probe RTD ungrounded sebagai pilihan utama; (2) pilih transmitter berisolasi galvanik jika terhubung ke banyak instrumen; (3) hubungkan perisai kabel hanya di satu sisi tanah (single-point grounding).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua titik tanah pada ujung pabrik berbeda 1,2 V AC. Jika probe tanpa isolasi terpasang di pipa logam berpentanahan lokal, arus parasit mengganggu sinyal sehingga suhu berosilasi liar beberapa derajat. Latihan: gambarkan secara naratif jalur arus bocor pada sistem dua-ujung pentanahan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi petir, koordinasi isolasi tegangan tinggi, atau sertifikasi Ex i/Ex d lengkap (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pengendalian derau lapangan yang dirinci pada Bab 15. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pelindung kabel (shield) ke tanah di kedua ujung tanpa menyadari hal tersebut justru menciptakan ground loop baru.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Komisioning Singkat Loop RTD</h3></summary>
  <p><strong>Catatan:</strong> Pengujian menyeluruh ujung-ke-ujung dari terminal sensor hingga layar SCADA/PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah uji fungsi loop RTD menggunakan simulator dekade resistansi sebelum sensor dioperasikan.</p>
  <h4>Poin bahasan</h4><p>Verifikasi resistansi isolasi awal; simulasi 3 titik (0%, 50%, 100% span) memakai kotak dekade presisi; pemeriksaan linearisasi dan batas alarm burnout; pencocokan penandaan LRV/URV antara transmitter dan PLC; pencatatan hasil uji komisioning.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji injeksi resistansi (decade box check) adalah prosedur simulasi nilai Ohm sesuai tabel IEC 60751 untuk memisahkan galat transmitter/PLC dari galat elemen sensor fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji 4 tahap: (1) hubungkan resistor dekade di terminal input sesuai tabel R(t) untuk 0%, 50%, 100% span; (2) catat arus loop terukur dan tampilan PLC; (3) lepas satu kawat untuk menguji alarm burnout; (4) pasang kembali RTD asli dan cocokkan pembacaan ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk loop 0-100 °C Pt100, teknisi menyuntikkan 100,00 Ω (0 °C -&gt; 4,00 mA), 119,40 Ω (50 °C -&gt; 12,00 mA), dan 138,51 Ω (100 °C -&gt; 20,00 mA). Jika arus melenceng &gt; toleransi, kalibrasi ulang transmitter. Latihan: tuliskan nilai resistansi uji 0%, 50%, dan 100% untuk loop 0-200 °C Pt100.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi kalibrasi laboratorium atau uji tekanan hidrostatik thermowell.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian RTD (Bab 2-6) sebelum beralih ke fisika dan standar termokopel pada Bab 7. Sumber: (IEC 60751:2022; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyelaraskan nilai suhu di PLC saja untuk menutupi selisih besar akibat konfigurasi jenis kawat yang salah pada transmitter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Prinsip Kerja Termokopel dan Efek Termoelektrik</h2></summary>
<p><strong>Catatan:</strong> Fisika efek Seebeck, hukum rangkaian termokopel, klasifikasi tipe K, J, T, E, N, dan logam mulia R/S/B sesuai IEC 60584-1 dan NIST Monograph 175.</p>
  <details>
  <summary><h3>A. Efek Seebeck dan Mekanisme Pembangkitan GGL Termal</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana gradien suhu sepanjang konduktor berbeda menghasilkan tegangan mikrovolt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal fisik tegangan termoelektrik (GGL Seebeck) dan menegaskan bahwa tegangan timbul di sepanjang gradien suhu kawat, bukan hanya di ujung sambungan.</p>
  <h4>Poin bahasan</h4><p>Sejarah penemuan efek Seebeck; koefisien Seebeck relatif alpha_AB(T) dalam µV/°C; hubungan diferensial dE = (S_A - S_B) * dT; perbedaan sambungan ukur (hot junction) dan sambungan acuan (cold junction); sifat aktif termokopel (tidak memerlukan sumber arus eksitasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan Seebeck E adalah gaya gerak listrik (GGL) terbuka yang dihasilkan oleh pasangan dua logam/paduan berbeda ketika suhu sambungan ukur (t_m) berbeda dari suhu sambungan acuan (t_ref). Koefisien Seebeck S = dE/dt (µV/°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>E = integral_{t_ref}^{t_m} [S_A(t) - S_B(t)] dt. Untuk rentang sempit: ΔE ≈ S_AB * (t_m - t_ref). Langkah: (1) pastikan polaritas kaki positif (+) dan negatif (-); (2) ingat bahwa E = 0 apabila t_m = t_ref.</p>
  <h4>Contoh &amp; latihan</h4><p>Termokopel tipe K memiliki sensitivitas rata-rata sekitar 41 µV/°C di sekitar suhu ruang; selisih suhu 100 °C menghasilkan sekitar 4,1 mV. Latihan: jelaskan mengapa kawat homogen tanpa gradien suhu tidak menyumbang GGL tambahan meskipun bersuhu sangat panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan fisika zat padat teori termodifusi elektron atau efek Peltier/Thomson untuk pendinginan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka utama blok Termokopel (Bab 7-10) yang kontras dengan sensor pasif RTD pada Bab 2. Sumber: (Burns et al., 1993; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Beranggapan tegangan termokopel hanya tercipta di titik las ujung probe sehingga mengabaikan kerusakan/ketidakhomogenan kawat di daerah gradien suhu.</p>
  </details>
  <details>
  <summary><h3>B. Hukum-Hukum Dasar Rangkaian Termokopel</h3></summary>
  <p><strong>Catatan:</strong> Tiga hukum praktis yang memungkinkan penggunaan konektor, kawat ekstensi, dan instrumen pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum logam homogen, logam antara, dan suhu antara untuk menganalisis keabsahan rangkaian sambungan termokopel.</p>
  <h4>Poin bahasan</h4><p>Hukum Rangkaian Homogen (tidak ada GGL pada satu logam homogen meski ada gradien suhu); Hukum Logam Antara (logam ketiga seperti solder atau terminal kuningan tidak mengubah GGL selama kedua ujungnya bersuhu sama); Hukum Suhu Antara (penjumlahan GGL berantai untuk referensi dingin).</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum suhu antara menyatakan bahwa E(t_m, t_ref) = E(t_m, t_c) + E(t_c, t_ref), yang menjadi dasar matematis kompensasi sambungan dingin (CJC).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_tot(t_m, 0 °C) = E_ukur(t_m, t_cjc) + E_tabel(t_cjc, 0 °C). Langkah pemeriksaan sambungan: (1) pastikan terminal logam ketiga berada pada suhu seragam (isotermal); (2) jangan memakai kabel tembaga biasa pada daerah yang memiliki beda suhu; (3) selalu tambahkan GGL dalam satuan mV/µV, bukan langsung menambahkan suhu °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah termokopel tipe K menghasilkan E_ukur = 8,138 mV saat terminal berada di t_cjc = 25 °C (E_tabel(25 °C, 0 °C) ≈ 1,000 mV). Total GGL terhadap 0 °C adalah 8,138 + 1,000 = 9,138 mV (~224 °C). Latihan: jelaskan apa yang terjadi jika konektor kuningan memiliki perbedaan suhu 10 °C antar kedua pinnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gangguan akibat efek penuaan kimia dan ketidakhomogenan paduan akibat suhu tinggi (dibahas di Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar wajib bagi kompensasi sambungan dingin (CJC) pada Bab 8. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Mengompensasi cold junction secara kasar dengan menambahkan angka 25 °C ke hasil konversi mV tanpa menyadari sensitivitas µV/°C tidak linear.</p>
  </details>
  <details>
  <summary><h3>C. Termokopel Logam Dasar: Tipe K, J, T, E, dan N</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik paduan, rentang suhu, sensitivitas, dan atmosfer yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan komposisi paduan, sensitivitas tipikal, rentang ukur, dan batas atmosfer kerja untuk termokopel tipe K, J, T, E, dan N menurut IEC 60584-1 dan NIST Monograph 175.</p>
  <h4>Poin bahasan</h4><p>Tipe K (Ni-Cr / Ni-Al, serbaguna, atmosfer pengoksidasi); Tipe J (Fe / Cu-Ni, rentang lebih rendah, atmosfer reduksi/vakum karena besi cepat teroksidasi &gt; 540 °C); Tipe T (Cu / Cu-Ni, unggul di suhu kriogenik dan lembap); Tipe E (Ni-Cr / Cu-Ni, sensitivitas tertinggi ~76 µV/°C pada 500 °C); Tipe N (Nicrosil / Nisil, tahan stabilitas tinggi dan anti 'green rot').</p>
  <h4>Definisi &amp; notasi</h4><p>Termokopel logam dasar (base-metal) menggunakan paduan non-mulia yang relatif murah dengan sensitivitas tinggi (sekitar 39-76 µV/°C) untuk rentang kriogenik hingga sekitar 1.300 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria seleksi awal: (1) suhu kontinu dan puncak; (2) jenis atmosfer (oksidasi, reduksi, vakum, sulfur); (3) sensitivitas yang dibutuhkan terhadap derau; (4) stabilitas terhadap drift di atas 1.000 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ruang uji kriogenik -150 °C dengan kelembapan tinggi, tipe T jauh lebih tahan korosi dan akurat dibanding tipe J yang kaki besinya mudah berkarat. Untuk tungku 1.150 °C jangka panjang, tipe N lebih tahan drift dibanding tipe K. Latihan: pilih tipe logam dasar paling sesuai untuk tiga aplikasi berbeda (ekstrusi plastik 280 °C, ruang beku -80 °C, dan tungku atmosfer rendah oksigen 1.100 °C).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detail metalurgi paduan proprietary di luar spesifikasi huruf standar IEC/ASTM.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca membandingkan logam dasar terhadap logam mulia (Bab 7D) dan tabel ITS-90 (Bab 7E). Sumber: (IEC 60584-1:2013; Burns et al., 1993).</p>
  <h4>Kesalahan umum</h4><p>Memakai tipe K di atmosfer reduksi bersuhu tinggi sehingga terjadi degradasi 'green rot' yang menggeser pembacaan turun drastis.</p>
  </details>
  <details>
  <summary><h3>D. Termokopel Logam Mulia: Tipe R, S, dan B</h3></summary>
  <p><strong>Catatan:</strong> Sensor suhu sangat tinggi dan transfer standar dengan ketahanan oksidasi unggul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan, rentang suhu, sensitivitas rendah, serta risiko kontaminasi pada termokopel logam mulia tipe R, S, dan B.</p>
  <h4>Poin bahasan</h4><p>Tipe R (Pt-13%Rh / Pt) dan tipe S (Pt-10%Rh / Pt) hingga ~1.768 °C; tipe B (Pt-30%Rh / Pt-6%Rh) hingga ~1.820 °C dengan keunggulan GGL sangat kecil di suhu ruang; sensitivitas rendah (~6-14 µV/°C); biaya tinggi dan kerapuhan fisik; kebutuhan selubung keramik alumina murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Termokopel logam mulia (noble-metal) menggunakan platina dan paduan platina-rhodium untuk pengukuran suhu tinggi presisi dan stabilitas tinggi di atmosfer pengoksidasi atau lembam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan sinyal: pada 1.000 °C, tipe S menghasilkan ~9,587 mV (~10 µV/°C lokal) dibanding tipe K yang ~41,276 mV. Langkah perlindungan: (1) gunakan isolator alumina murni bebas silika; (2) hindari atmosfer reduksi uap logam; (3) perhatikan sensitivitas derau akibat sinyal µV yang kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tungku peleburan kaca 1.500 °C, tipe K akan meleleh atau teroksidasi cepat sehingga tipe R, S, atau B dengan pelindung keramik wajib digunakan. Latihan: jelaskan mengapa tipe B sering dapat dipasang menggunakan kawat tembaga biasa untuk suhu sambungan hingga 50 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas termokopel refraktori wolfram-renium (tipe C/A) di atas 2.000 °C secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyengkapi klasifikasi tipe K-N pada Bab 7C sebelum membahas polinomial standar ITS-90 pada Bab 7E. Sumber: (IEC 60584-1:2013; Burns et al., 1993).</p>
  <h4>Kesalahan umum</h4><p>Memasang termokopel tipe R/S di dalam selubung baja tahan karat langsung pada suhu tinggi tanpa pelindung keramik kedap sehingga ion logam meracuni platina.</p>
  </details>
  <details>
  <summary><h3>E. Polinomial Referensi ITS-90, IEC 60584-1:2013, dan NIST Monograph 175</h3></summary>
  <p><strong>Catatan:</strong> Hubungan matematis baku antara suhu t90 dan tegangan E dalam mikrovolt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan struktur polinomial referensi ITS-90 (maju dan inversi) serta memahami batas kelas toleransi awal termokopel menurut IEC 60584-1:2013.</p>
  <h4>Poin bahasan</h4><p>Bentuk polinomial E(t90) = sum(a_i * t90^i) dengan acuan 0 °C; suku koreksi eksponensial khusus untuk tipe K di atas 0 °C; polinomial inversi t90(E) untuk PLC/mikrokontroler; harmonisasi IEC 60584-1:2013 dengan ASTM E230/E230M dan NIST Monograph 175; Kelas 1 vs Kelas 2 (IEC) dan Standard vs Special (ASTM).</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial referensi ITS-90 adalah fungsi baku yang disetujui secara internasional untuk mengonversi t90 (°C) ke GGL E (µV) dengan referensi sambungan dingin tepat di 0 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>E(t90) = sum_{i=0}^{n} a_i * (t90)^i (dalam µV; dengan tambahan suku eksponensial untuk tipe K &gt; 0 °C). Langkah: (1) pastikan tabel/koefisien berbasis ITS-90 dan referensi 0 °C; (2) periksa rentang validitas tiap segmen polinomial; (3) terapkan toleransi awal kawat baru sesuai Kelas 1 atau Kelas 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada IEC 60584-1:2013, toleransi awal berlaku khusus untuk kawat baru berdiameter 0,13-3,2 mm dan TIDAK mencakup drift selama pemakaian di lapangan. Latihan: identifikasi alasan mengapa tipe K menggunakan rentang polinomial hingga 1.300 °C pada IEC 60584-1:2013.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencetak ulang seluruh ratusan koefisien tabel polinomial NIST Monograph 175 di dalam teks blueprint.</p>
  <h4>Keterkaitan</h4><p>Menyambung skala ITS-90 (Bab 1B) menuju metode kompensasi sambungan dingin pada Bab 8. Sumber: (IEC 60584-1:2013; Burns et al., 1993).</p>
  <h4>Kesalahan umum</h4><p>Mengira toleransi Kelas 1/Kelas 2 IEC 60584-1 menjamin akurasi sensor tetap sama setelah dipakai ribuan jam pada suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Konstruksi Sambungan Ukur: Exposed, Ungrounded, dan Grounded</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh geometri pengelasan ujung sensor terhadap waktu respons termal dan ketahanan mekanik/kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konstruksi fisik ujung las termokopel exposed, grounded, dan ungrounded (insulated) berdasarkan perpindahan panas, ketahanan korosi, dan proteksi mekanik.</p>
  <h4>Poin bahasan</h4><p>Geometri exposed junction (titik las terbuka langsung ke fluida, respons termal tercepat, tanpa proteksi korosi/abrasi); grounded junction (titik las menyatu dengan dinding dalam selubung logam, respons menengah-cepat, terlindung mekanik); ungrounded junction (titik las tertanam dalam serbuk MgO terkompaksi, terlindung penuh dari fluida, respons paling lambat karena resistansi termal tambahan); pemilihan material selubung untuk tekanan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi sambungan ukur adalah tata letak fisik antara titik las termokopel, media isolasi mineral (MgO), dan dinding pelindung logam luar (sheath) yang menentukan kecepatan rambat panas serta daya tahan kimia probe.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan fisik: (1) gas bersih berdinamika cepat dan bertekanan rendah -&gt; exposed; (2) fluida korosif atau bertekanan tinggi yang menuntut waktu respons cepat -&gt; grounded (dengan verifikasi isolasi elektrik di Bab 10B); (3) lingkungan getaran/korosif berat atau sistem multi-kanal sensitif -&gt; ungrounded.</p>
  <h4>Contoh &amp; latihan</h4><p>Probe selubung Inconel 600 diameter 3 mm dengan sambungan grounded mencapai konstanta waktu sekitar beberapa detik di aliran air, sedangkan tipe ungrounded membutuhkan waktu sedikit lebih lama akibat lapisan MgO tipis di antara titik las dan dinding. Latihan: cocokkan ketiga konstruksi fisik tersebut dengan tiga aplikasi: aliran udara bersih berkecepatan tinggi, saluran uap bertekanan tinggi, dan tangki bahan kimia korosif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengelasan mikro ujung kawat. Analisis kelistrikan mengenai ground loop, tegangan common-mode, dan isolasi galvanik diserahkan sepenuhnya ke Bab 10B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain fisik termokopel dengan mitigasi ground loop pada Bab 10B dan dinamika waktu respons thermowell pada Bab 15. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memakai sambungan exposed pada fluida korosif atau bertekanan tinggi hanya demi mendapatkan waktu respons tercepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kompensasi Sambungan Dingin (CJC) dan Kabel Ekstensi</h2></summary>
<p><strong>Catatan:</strong> Mengatasi sumber galat terbesar pada pengukuran termokopel: suhu terminal referensi dan ketidakcocokan kabel penghubung.</p>
  <details>
  <summary><h3>A. Prinsip Cold Junction Compensation (CJC) Perangkat Keras dan Lunak</h3></summary>
  <p><strong>Catatan:</strong> Mewujudkan referensi virtual 0 °C pada blok terminal instrumen modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja CJC menggunakan bak es klasik dibanding kompensasi perangkat lunak modern berbasis sensor RTD/thermistor di terminal blok.</p>
  <h4>Poin bahasan</h4><p>Referensi fisik bak es 0 °C di laboratorium; blok isotermal pada terminal input PLC/DAQ; pembacaan t_cjc menggunakan sensor sekunder (RTD, thermistor, atau IC bandgap); konversi t_cjc -&gt; E_cjc -&gt; penjumlahan dengan E_ukur -&gt; konversi inversi ke t_m; akurasi sensor CJC sebagai batas bawah akurasi sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Cold Junction Compensation (CJC) adalah proses pengukuran suhu blok terminal tempat kabel termokopel berakhir ke logam tembaga instrumen, lalu menambahkan tegangan kompensasi setara agar pembacaan mengacu pada 0 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_komp = E_ukur + E_ref(t_cjc); t_m = f_inv(E_komp). Langkah: (1) ukur t_cjc di dekat pin termokopel; (2) ubah t_cjc ke mV memakai polinomial ITS-90 tipe bersangkutan; (3) tambahkan ke E_ukur; (4) ubah hasil penjumlahan kembali ke °C memakai polinomial inversi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_ukur tidak dikompensasi pada suhu ruang 25 °C (sensitivitas tipe K ~40,5 µV/°C -&gt; E_cjc ≈ 1,0125 mV), pembacaan akan lebih rendah sekitar 25,0 °C dari suhu sebenarnya. Latihan: hitung besarnya kesalahan suhu jika sensor CJC pada terminal melenceng +3 °C karena terkena udara panas catu daya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skematik rangkaian jembatan kompensasi analog op-amp rinci (Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hukum suhu antara pada Bab 7B dan tabel ITS-90 Bab 7E. Sumber: (Fraden, 2016; Burns et al., 1993).</p>
  <h4>Kesalahan umum</h4><p>Memasang kabel termokopel tipe K langsung ke terminal yang sensor CJC-nya sedang berada di dekat kisi pembuangan panas PLC sehingga suhu terminal tidak mewakili t_cjc.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Gradien Termal pada Blok Terminal Isotermal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa perbedaan suhu beberapa derajat antara pin (+) dan sensor CJC merusak hasil ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab gradien suhu pada blok terminal dan menerapkan langkah isolasi termal agar CJC bekerja akurat.</p>
  <h4>Poin bahasan</h4><p>Penyebab gradien (kipas panel, sinar matahari langsung, kedekatan dengan relai/SMPS panas); perbedaan suhu antar kaki (+) dan (-); desain blok terminal massa termal tinggi (isotermal); penutup transparan anti-aliran udara; waktu stabilisasi termal setelah menyambung ulang kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Blok terminal isotermal adalah dudukan terminal dengan konduktivitas termal tinggi dan insulasi terhadap aliran udara luar sehingga suhu semua pin termokopel sama dengan suhu sensor CJC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt_err_cjc ≈ |t_pin - t_cjc| * (S_cjc / S_tm). Untuk gradien di sekitar suhu ruang, selisih 1 °C pada pin menghasilkan sekitar 1 °C bias langsung. Langkah: (1) jauhkan modul TC dari kipas/pemanas; (2) pasang baffle penutup aliran udara; (3) tunggu 10-15 menit stabilisasi setelah panel dibuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran udara hangat dari power supply 24 V mengenai bagian atas modul input TC sehingga pin termokopel bersuhu 34 °C sementara sensor CJC di PCB bawah membaca 29 °C, memicu bias +5 °C permanen. Latihan: usulkan tiga perubahan tata letak kabinet kontrol untuk menekan gradien termal tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi termal CFD di dalam kabinet listrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8A dan terkait langsung dengan praktik instalasi lingkungan di Bab 15. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membuka pintu kabinet panel kontrol sambil melakukan verifikasi kalibrasi akurasi tinggi sehingga angin AC ruangan merusak kesetimbangan blok terminal.</p>
  </details>
  <details>
  <summary><h3>C. Kabel Ekstensi (Extension) vs Kabel Kompensasi (Compensating)</h3></summary>
  <p><strong>Catatan:</strong> Memperpanjang sinyal termokopel ke jarak jauh tanpa menciptakan sambungan parasit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kabel ekstensi (KX, JX, TX) dari kabel kompensasi (VX, U, RCA) beserta batas suhu kerjanya.</p>
  <h4>Poin bahasan</h4><p>Kabel ekstensi (material sama dengan elemen utama, huruf X, misalnya KX untuk tipe K); kabel kompensasi (paduan alternatif lebih murah yang meniru kurva E-T pada rentang sempit, misalnya untuk tipe R/S/B); batas suhu maksimum kabel ekstensi (~0-200 °C); bahaya menyambung kabel tembaga biasa di titik bersuhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kabel ekstensi memiliki komposisi paduan sama dengan termokopel utamanya namun berkelas akurasi/suhu lebih rendah. Kabel kompensasi menggunakan paduan logam berbeda yang hanya cocok pada rentang suhu tertentu (misalnya 0-100 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemasangan: (1) cocokkan huruf tipe kabel (KX untuk K, JX untuk J); (2) pastikan suhu sambungan kepala probe tidak melebihi batas suhu kabel ekstensi/kompensasi; (3) gunakan konektor mini/standar berkaki paduan cocok (bukan terminal blok kuningan biasa bila ada gradien suhu).</p>
  <h4>Contoh &amp; latihan</h4><p>Memperpanjang termokopel tipe K sepanjang 40 m dari oven ke panel memakai kabel tembaga biasa akan memindahkan sambungan dingin ke kepala oven (misalnya 70 °C) dan menyebabkan bias puluhan derajat jika CJC tetap di panel (25 °C). Latihan: jelaskan perbedaan pemilihan kabel untuk tipe K vs tipe S pada jarak 50 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci standar warna kabel ekstensi tiap negara secara menyeluruh selain membandingkan prinsip IEC vs ANSI.</p>
  <h4>Keterkaitan</h4><p>Menyambung hukum logam antara (Bab 7B) ke instalasi jarak jauh dan pengkodean polaritas (Bab 8D). Sumber: (IEC 60584-1:2013; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel ekstensi tipe J untuk termokopel tipe K sehingga tercipta dua sambungan parasit tersembunyi di kepala terminal.</p>
  </details>
  <details>
  <summary><h3>D. Polaritas Kabel dan Perbedaan Kode Warna IEC vs ANSI</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan polaritas terbalik yang membuat pembacaan suhu bergerak ke arah berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan sistem warna kabel termokopel IEC 60584-3 dan ANSI MC96.1 agar tidak salah menyambung kaki (+) dan (-).</p>
  <h4>Poin bahasan</h4><p>Konvensi IEC (selubung &amp; kaki positif sesuai kode tipe, kaki negatif selalu PUTIH); konvensi ANSI (kaki negatif selalu MERAH!); risiko terbaliknya polaritas saat teknisi terbiasa memakai merah sebagai positif listrik DC; uji polaritas praktis memakai pemanas ringan dan multimeter.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada standar IEC 60584-3, konduktor negatif berwarna putih. Sebaliknya, pada standar ANSI MC96.1 (AS), konduktor negatif berwarna merah - berkebalikan dengan kebiasaan umum kelistrikan DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek polaritas: (1) pastikan apakah kabel berstandar IEC atau ANSI; (2) bila ragu, sambungkan kedua ujung ke milivoltmeter dan panaskan titik las ujung probe; (3) pastikan tegangan mV naik positif saat suhu naik; (4) jika turun negatif, tukar kedua kaki.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada termokopel tipe K standar ANSI (kuning/merah), teknisi menghubungkan kabel merah ke terminal (+) karena mengira merah = positif. Hasilnya saat tungku dipanaskan ke 300 °C, layar menunjukkan suhu turun di bawah nol. Latihan: tuliskan warna kaki (+) dan (-) untuk tipe K dan tipe J pada sistem IEC maupun ANSI.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar warna lama Jerman DIN 43710 atau Jepang JIS yang mungkin masih dijumpai di mesin tua.</p>
  <h4>Keterkaitan</h4><p>Menyambung spesifikasi kabel ekstensi Bab 8C menuju deteksi kesalahan pemasangan pada Bab 17. Sumber: (IEC 60584-1:2013; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membalik dua kali (di kepala probe dan di panel) tanpa menyadari gradien suhu antara kedua titik sambungan tetap menciptakan galat ganda.</p>
  </details>
  <details>
  <summary><h3>E. Uji Verifikasi Sistem CJC dengan Kalibrator Termokopel</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa akurasi internal modul pembaca termokopel menggunakan sumber milivolt terkompensasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan verifikasi fungsional akurasi pembacaan CJC pada PLC atau transmitter termokopel menggunakan kalibrator proses.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mode injeksi mV mentah vs mode simulasi suhu TC (dengan CJC aktif); pemeriksaan dengan termokopel berujung tercelup es 0 °C sebagai uji terpadu; penghitungan selisih pembacaan terhadap toleransi modul.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi CJC adalah perbandingan pembacaan suhu instrumen terhadap suhu sebenarnya ketika terminal dijaga stabil di suhu ruang dan diberikan sinyal GGL sesuai standar ITS-90.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat 0 °C: hubungkan probe referensi ke bak es 0 °C; pembacaan instrumen harus 0,0 °C ± toleransi. Jika memakai kalibrator mV murni: V_suntik = E_tabel(t_target) - E_tabel(t_cjc_aktual). Langkah: (1) catat suhu terminal akurat; (2) hitung V_suntik; (3) bandingkan tampilan layar dengan t_target.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mensimulasikan 200 °C tipe K (E = 8,138 mV) saat suhu terminal t_cjc = 25 °C (E ≈ 1,000 mV), kalibrator mV murni disetel ke 8,138 - 1,000 = 7,138 mV. Jika layar membaca 200 °C, CJC bekerja tepat. Latihan: hitung tegangan injeksi untuk simulasi 100 °C tipe K saat suhu terminal 30 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi bersertifikat laboratorium untuk seluruh kurva tipe termokopel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan menyiapkan pembahasan degradasi serta drift termokopel di Bab 9. Sumber: (Burns et al., 1993; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menyuntikkan 8,138 mV memakai kabel tembaga biasa ke input TC ber-CJC aktif sehingga layar membaca ~224 °C dan teknisi keliru menduga instrumen rusak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Degradasi, Drift, dan Batas Operasi Termokopel</h2></summary>
<p><strong>Catatan:</strong> Mengenali mekanisme kerusakan termokopel akibat oksidasi, kontaminasi kimia, ketidakhomogenan paduan, dan getaran.</p>
  <details>
  <summary><h3>A. Degradasi Oksidasi, 'Green Rot', dan Kontaminasi Atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Mengapa atmosfer proses menentukan umur pakai dan kestabilan GGL termokopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jenis degradasi kimia utama pada termokopel (oksidasi selektif, reduksi, belerang, karbon) serta memilih paduan atau pelindung yang tahan.</p>
  <h4>Poin bahasan</h4><p>Oksidasi selektif kromium ('green rot') pada tipe K dalam atmosfer rendah oksigen (800-1.050 °C); oksidasi cepat kaki besi tipe J di atas 540 °C; kerapuhan tipe R/S akibat silika dan logam reduksi; korosi sulfur pada paduan nikel; keuntungan pemakaian tipe N sebagai pengganti tipe K.</p>
  <h4>Definisi &amp; notasi</h4><p>Green rot adalah oksidasi internal selektif kromium pada kaki positif tipe K (Chromel) di lingkungan rendah oksigen sehingga komposisi paduan berubah dan GGL keluaran menyimpang turun drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pencegahan atmosfer: (1) pastikan selubung pelindung kedap gas sesuai suhu puncak; (2) hindari tipe K terbuka pada atmosfer karbon/reduksi di 800-1.050 °C; (3) gunakan tipe N atau logam mulia berkeramik rapat pada kondisi oksidasi/reduksi ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah termokopel tipe K di tungku heat-treatment atmosfer endotermik mengalami deviasi -40 °C setelah beberapa bulan akibat green rot. Penggantian ke tipe N berpelindung Inconel memperpanjang stabilitas operasi secara signifikan. Latihan: identifikasi atmosfer berisiko bagi termokopel tipe J dan tipe S.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi elektrokimia korosi suhu tinggi secara kuantitatif penuh.</p>
  <h4>Keterkaitan</h4><p>Memperdalam batas atmosfer yang diperkenalkan secara ringkas pada Bab 7C-7D. Sumber: (IEC 60584-1:2013; Burns et al., 1993).</p>
  <h4>Kesalahan umum</h4><p>Memakai selubung baja berpori atau retak di tungku atmosfer tereduksi lalu menganggap kesalahan pembacaan disebabkan oleh modul PLC.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakhomogenan Termoelektrik (Inhomogeneity) dan Kedalaman Celup</h3></summary>
  <p><strong>Catatan:</strong> Mengapa menarik atau memindahkan termokopel bekas dapat mengubah hasil pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena inhomogeneity pada kawat termokopel bekas dan dampaknya ketika gradien suhu bergeser.</p>
  <h4>Poin bahasan</h4><p>Perubahan struktur kristal/komposisi lokal sepanjang zona gradien suhu tungku; pengaruh penggeseran kedalaman celup saat kalibrasi ulang; alasan mengapa termokopel yang sudah terdegradasi di lapangan tidak selalu dapat 'dikoreksi' dengan kalibrasi di bak baru; pemeriksaan cepat inhomogeneity.</p>
  <h4>Definisi &amp; notasi</h4><p>Inhomogeneity adalah variasi lokal koefisien Seebeck di sepanjang kawat termokopel akibat paparan suhu tinggi, pengerjaan dingin mekanik, atau kontaminasi yang tidak seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek kualitatif: (1) jaga ujung probe pada suhu tetap; (2) geser sumber panas lokal kecil sepanjang batang kawat; (3) amati lonjakan tegangan mV tak normal yang menandakan lokasi kawat rusak. Tindakan rekayasa: ganti sensor alih-alih mengandalkan koreksi offset.</p>
  <h4>Contoh &amp; latihan</h4><p>Termokopel tipe K yang semula dipasang sedalam 40 cm di tungku 900 °C lalu dilepas dan dikalibrasi di tungku pendek sedalam 15 cm memberikan hasil berbeda puluhan derajat karena zona terdegradasi kini berada di daerah gradien suhu berbeda. Latihan: jelaskan mengapa mengkalibrasi ulang termokopel bekas sering tidak direkomendasikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pemindaian inhomogeneity otomatis tingkat laboratorium metrologi nasional.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan hukum logam homogen (Bab 7B) dan praktik pemeliharaan pada Bab 17. Sumber: (Burns et al., 1993; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan faktor offset kalibrasi tetap pada termokopel tua yang sudah sangat tidak homogen.</p>
  </details>
  <details>
  <summary><h3>C. Efek Ketebalan Kawat (Gauge) terhadap Umur Pakai dan Respons</h3></summary>
  <p><strong>Catatan:</strong> Kompromi mekanik antara kecepatan respons dinamik dan ketahanan oksidasi suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pengaruh diameter kawat termokopel terhadap suhu operasi maksimum yang direkomendasikan dan waktu respons.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kawat tipis (0,13-0,5 mm) vs tebal (1,6-3,2 mm); laju penetrasi oksidasi terhadap luas penampang; rekomendasi batas suhu maksimum per diameter sesuai standar; keterkaitan ketebalan kawat dengan konstanta waktu respons termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter kawat (atau nomor AWG) menentukan rasio luas permukaan terhadap volume elemen, yang secara langsung memengaruhi kecepatan respons sekaligus ketahanan terhadap penipisan akibat oksidasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kira-kira waktu respons orde satu sebanding dengan rasio massa/luas permukaan (sebanding dengan diameter d untuk kawat silinder terbuka). Langkah: (1) pilih kawat tipis untuk uji laboratorium cepat atau gas suhu rendah; (2) pilih kawat tebal atau kabel MI padat untuk tungku kontinu 24/7.</p>
  <h4>Contoh &amp; latihan</h4><p>Kawat tipe K berdiameter 3,2 mm dapat beroperasi lebih lama di 1.100 °C dibanding kawat tipis 0,5 mm yang akan cepat terputus akibat oksidasi permukaan. Latihan: pilih ukuran kawat yang sesuai untuk uji transien knalpot vs tungku kalsinasi kontinu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi metalurgi penarikan kawat presisi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batasan diameter kawat 0,13-3,2 mm pada standar IEC 60584-1 (Bab 7E). Sumber: (IEC 60584-1:2013; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan termokopel kawat halus (fine-gauge) pada tungku kontinu suhu puncak lalu terkejut ketika sensor putus dalam hitungan hari.</p>
  </details>
  <details>
  <summary><h3>D. Kabel Mineral-Insulated (MI) dan Perisai Logam</h3></summary>
  <p><strong>Catatan:</strong> Desain selubung kokoh untuk melindungi pasangan termokopel di lingkungan industri berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur kabel termokopel MI (Mineral-Insulated Metal-Sheathed) beserta keunggulan fleksibilitas, isolasi, dan batas tekuk minimumnya.</p>
  <h4>Poin bahasan</h4><p>Komposisi kawat termokopel + serbuk MgO padat + selubung logam (SS 316, Inconel 600, Nicrosil); keunggulan kedap air/gas dan tahan getaran; aturan jari-jari tekuk minimum (umumnya &gt;= 2-3 kali diameter luar OD); risiko kebocoran kelembapan pada ujung potong yang tidak disegel.</p>
  <h4>Definisi &amp; notasi</h4><p>Termokopel MI adalah rakitan kawat pengindra yang tertanam di dalam bubuk isolasi MgO terkompaksi tinggi di dalam tabung logam fleksibel berdinding mulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan instalasi aman: R_tekuk_min &gt;= 3 * OD (periksa spesifikasi pabrikan). Langkah pemasangan: (1) tekuk dengan alat bending pipa halus tanpa menekuk tajam; (2) segera segel ujung potong kabel MI dengan epoksi/pot seal agar MgO tidak menyerap air; (3) periksa resistansi isolasi pasca pemasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kabel MI diameter 6 mm sebaiknya ditekuk dengan jari-jari minimum sekitar 18 mm. Tekukan tajam dapat memadatkan atau meretakkan serbuk MgO dan membuat kawat menyentuh selubung. Latihan: tentukan jenis selubung MI yang cocok untuk boiler batubara vs pipa minyak bersih.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses manufaktur pengisian serbuk MgO dan swaging tabung logam.</p>
  <h4>Keterkaitan</h4><p>Menyambung kebutuhan perlindungan atmosfer Bab 9A dengan praktik mekanik thermowell pada Bab 15. Sumber: (IEC 60584-1:2013; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel MI terpotong terbuka semalaman di udara lembap sehingga MgO menyerap air dan nilai isolasinya jatuh drastis.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Magnetik dan Anomali Kurva pada Termokopel Tipe J dan K</h3></summary>
  <p><strong>Catatan:</strong> Mengenali daerah suhu dengan perubahan sensitivitas mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keberadaan anomali transisi magnetik (seperti titik Curie besi ~770 °C pada tipe J dan efek pemesanan jangka pendek pada tipe K) yang dapat memicu drift.</p>
  <h4>Poin bahasan</h4><p>Titik Curie pada kaki besi tipe J (~770 °C); efek pengurutan atom jangka pendek (short-range ordering) pada tipe K antara 250-550 °C yang dapat menghasilkan drift reversibel beberapa derajat; alasan pemilihan tipe N untuk menghindari efek ini; implikasi pada pemilihan sensor referensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Short-range ordering adalah penataan ulang atom lokal pada paduan nikel-kromium (tipe K) di sekitar rentang 250-550 °C yang mengubah koefisien Seebeck sementara dan menimbulkan ketidakpastian histeresis siklus pemanasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan presisi: jika aplikasi berada stabil di 250-550 °C dan memerlukan pengulangan sangat ketat tanpa drift siklik, evaluasi RTD Pt100 atau termokopel tipe N alih-alih tipe K.</p>
  <h4>Contoh &amp; latihan</h4><p>Termokopel tipe K yang sering disikluskan di antara suhu ruang dan 450 °C dapat menunjukkan pergeseran kalibrasi beberapa derajat Celsius akibat perubahan short-range ordering. Latihan: jelaskan mengapa tipe J tidak disarankan untuk pengukuran presisi melintasi 770 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika feromagnetisme atau kristallografi paduan secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman keterbatasan kurva tipe K/J sebelum beralih ke antarmuka dan derau pada Bab 10. Sumber: (Burns et al., 1993; IEC 60584-1:2013).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan termokopel tipe K untuk aplikasi presisi ±1 °C di rentang 350-500 °C tanpa mempertimbangkan efek drift pemesanan jangka pendek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Antarmuka Sinyal, Derau, dan Proteksi Termokopel</h2></summary>
<p><strong>Catatan:</strong> Pengelolaan sinyal mikrovolt termokopel dari titik ukur menuju modul akuisisi agar tahan derau elektromagnetik, ground loop, dan kegagalan kabel.</p>
  <details>
  <summary><h3>A. Level Sinyal Mikrovolt dan Impedansi Sumber Termokopel</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sinyal termokopel rentan terhadap atenuasi dan gangguan tegangan parasit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan implikasi sensitivitas mikrovolt per derajat Celcius serta impedansi loop kawat terhadap kebutuhan pengkondisian sinyal termokopel.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tipikal tipe K (~40,5 µV/°C), tipe J (~50–55 µV/°C), dan tipe S (~6–12 µV/°C); impedansi resistif kawat ekstensi panjang; kebutuhan impedansi masukan tinggi pada transmitter/PLC; batas penurunan tegangan akibat arus bias masukan (input bias current).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan termoelektrik keluaran E_tc berada pada rentang milivolt (mV) atau mikrovolt (µV). Impedansi loop R_loop adalah jumlah resistansi kawat positif, kawat negatif, sambungan ukur, dan terminal.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_err = I_bias * R_loop; Δt_err = V_err / S_tc. Langkah pemeriksaan: (1) hitung R_loop berdasarkan panjang dan penampang kawat; (2) periksa spesifikasi I_bias modul input; (3) pastikan V_err jauh di bawah resolusi suhu target.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada termokopel tipe K (S ≈ 40,5 µV/°C) dengan R_loop = 200 Ω dan I_bias = 50 nA, jatuh tegangan parasit sebesar 10 µV memicu bias 0,25 °C. Jika R_loop melonjak ke 2.000 Ω akibat oksidasi terminal, bias naik menjadi 2,47 °C. Latihan: hitung bias suhu untuk tipe S (S ≈ 10 µV/°C) pada kondisi R_loop = 150 Ω dan I_bias = 20 nA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan skematik penguat instrumentasi chopper-stabilized atau filter aktif PCB (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti kompensasi CJC pada Bab 8 dan mempersiapkan strategi pembumian pada Bab 10B. Sumber: (IEC 60584-1:2013; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel ekstensi berpenampang sangat tipis untuk jarak ratusan meter tanpa memeriksa efek arus bias masukan dan impedansi loop maksimum transmitter.</p>
  </details>
  <details>
  <summary><h3>B. Eliminasi Ground Loop dan Tegangan Common-Mode pada Input Termokopel</h3></summary>
  <p><strong>Catatan:</strong> Mitigasi arus sirkulasi bumi dan gangguan potensial common-mode pada rangkaian akuisisi termokopel multi-kanal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mekanisme timbulnya tegangan common-mode dan menerapkan teknik isolasi galvanik serta uji resistansi isolasi untuk mencegah error pembacaan akibat ground loop.</p>
  <h4>Poin bahasan</h4><p>Sumber perbedaan potensial bumi antar struktur proses dan panel kontrol; kegagalan modul DAQ multi-kanal non-isolated ketika menerima beberapa sensor terhubung bumi; pemilihan isolasi galvanik 2-arah vs 3-arah; verifikasi resistansi isolasi terhadap selubung dengan tegangan uji rendah; dampak arus bocor AC/DC pada sinyal mikrovolt.</p>
  <h4>Definisi &amp; notasi</h4><p>Ground loop adalah jalur arus tertutup yang terbentuk ketika sambungan ukur termokopel terhubung ke bumi pada titik proses sekaligus terhubung ke referensi bumi yang berbeda potensial di panel PLC/DAQ, memicu tegangan common-mode (V_cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_cm = V_ground1 - V_ground2. Langkah mitigasi: (1) gunakan probe ungrounded apabila terhubung ke input non-isolated; (2) pasang transmitter atau isolator galvanik jika sambungan grounded dari Bab 7F wajib dipakai; (3) lakukan uji resistansi isolasi elemen terhadap selubung menggunakan megaohmmeter tegangan rendah sesuai spesifikasi sensor; (4) terapkan single-point grounding pada perisai kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beda potensial bumi antara struktur boiler dan panel kontrol mencapai 15 mV dan tidak diisolasi, sinyal tipe K dapat melonjak palsu lebih dari 370 °C atau membuat modul analog jenuh. Penggunaan isolated transmitter memutus jalur arus tersebut. Latihan: rancang arsitektur pembumian dan isolasi kanal untuk tiga termokopel yang terpasang di dekat penggerak VFD dan tangki elektrolisis.</p>
  <h4>Batas Cakupan</h4><p>Definisi fisik konstruksi exposed, grounded, dan ungrounded tidak diulang di sini (merujuk Bab 7F). Tidak membahas pengujian dielektrik tegangan tinggi switchgear atau koordinasi proteksi petir pabrik.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti konstruksi fisik sambungan ukur pada Bab 7F dan fisik selubung pada Bab 9 menuju perlindungan derau kabel pada Bab 10C. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang beberapa termokopel grounded ke satu modul DAQ multi-kanal tanpa isolasi antar-kanal sehingga antar-sensor saling membentuk jalur hubung singkat.</p>
  </details>
  <details>
  <summary><h3>C. Derau Elektromagnetik, Kabel Pilin Berpelindung, dan Pemisahan Jalur</h3></summary>
  <p><strong>Catatan:</strong> Teknik instalasi praktis agar sinyal termokopel tidak tercemar interferensi induktif maupun kapasitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang perutean kabel ekstensi termokopel menggunakan pasangan terpilin (twisted pair), pelindung (shield), dan jarak pisah yang tepat terhadap kabel daya.</p>
  <h4>Poin bahasan</h4><p>Kopel kapasitif dari kabel tegangan tinggi 50/60 Hz; kopel induktif dari arus motor atau inverter VFD; prinsip penolakan derau pada twisted pair; pembumian shield satu ujung (single-point grounding) untuk mencegah arus selubung; pemisahan baki kabel (tray) dan penyeberangan tegak lurus.</p>
  <h4>Definisi &amp; notasi</h4><p>CMRR (Common-Mode Rejection Ratio) adalah ukuran kemampuan penguat atau modul akuisisi menolak tegangan gangguan yang muncul identik pada kedua konduktor termokopel.</p>
  <h4>Rumus &amp; prosedur</h4><p>CMRR(dB) = 20 * log10(A_diff / A_cm). Prosedur instalasi: (1) gunakan kabel ekstensi twisted pair berpelindung foil; (2) bumikan shield hanya di sisi panel penerima; (3) pisahkan jalur dari kabel daya/VFD dan hindari bentangan sejajar jarak jauh; (4) jika terpaksa berpotongan, lakukan secara tegak lurus (90°).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada area dekat motor berkecepatan variabel (VFD), pembumian pelindung di kedua ujung dapat mengalirkan arus penyeimbang 50 Hz yang justru menginduksi lonjakan pembacaan suhu ±5 °C. Mengubahnya menjadi single-point grounding dan memakai input terisolasi menstabilkan sinyal. Latihan: susun daftar periksa 4 butir untuk audit fisik rute kabel termokopel sepanjang 40 m di area kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi medan elektromagnetik rinci maupun desain filter digital FIR/IIR untuk penolakan 50 Hz.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan prinsip impedansi Bab 10A-10B ke fitur keselamatan deteksi putus kabel pada Bab 10D. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel termokopel sejajar dengan kabel keluaran VFD dalam satu pipa konduit logam yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Burnout (Kabel Putus) dan Fail-Safe pada Transmitter Termokopel</h3></summary>
  <p><strong>Catatan:</strong> Cara sistem mendeteksi sambungan termokopel putus agar loop kontrol tidak bereaksi berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme deteksi terbuka (open-thermocouple burnout detection) serta konfigurasi arah keluaran aman (upscale/downscale) sesuai kebutuhan proses.</p>
  <h4>Poin bahasan</h4><p>Gejala pembacaan mengambang (floating) saat sambungan putus; metode arus bias kecil untuk menarik tegangan ke arah saturasi atas atau bawah; pemilihan upscale burnout (menunjukkan suhu tinggi palsu agar pemanas mati) vs downscale burnout (untuk sistem pendingin); pemanfaatan keluaran NAMUR NE 43 (3,6 mA atau 21 mA).</p>
  <h4>Definisi &amp; notasi</h4><p>Burnout detection adalah rangkaian pemantau kontinuitas yang memaksa pembacaan atau sinyal keluaran 4-20 mA menuju nilai alarm di luar rentang normal apabila elemen atau kabel termokopel terputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan fail-safe: (1) jika kegagalan pemanas berpotensi menyebabkan runaway termal, pilih upscale burnout sehingga PID/interlock mematikan pemanas; (2) jika pendingin harus berhenti saat sinyal hilang, sesuaikan ke arah aman proses; (3) pastikan PLC membedakan nilai &lt;3,8 mA atau &gt;20,5 mA sebagai status fault.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah oven pengering memakai kontroler dengan logika pemanas aktif saat suhu terukur lebih rendah dari setpoint. Jika termokopel putus dan disetel downscale (suhu terbaca 0 °C), pemanas justru menyala 100% tanpa henti dan memicu bahaya kebakaran. Latihan: tentukan mode upscale atau downscale untuk tungku peleburan listrik dan ruang beku bahan kimia.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi sistem berinstrumen keselamatan (SIS/SIL) sesuai IEC 61511.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan deteksi kabel putus RTD pada Bab 6 dan menjadi syarat keselamatan pada diagnostik Bab 17. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan arus burnout terlalu besar sehingga mengganggu pembacaan normal ketika resistansi loop termokopel agak tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Transmitter Kepala Termokopel vs Penarikan Kabel Ekstensi Langsung</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi teknis dan ekonomis antara konversi sinyal 4-20 mA di lapangan dibandingkan penarikan kabel kompensasi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penggunaan head-mounted transmitter (4-20 mA/HART) di dekat sensor terhadap penarikan kabel ekstensi termokopel langsung ke ruang kontrol.</p>
  <h4>Poin bahasan</h4><p>Biaya kabel ekstensi paduan khusus vs kabel tembaga standar 2-kawat; risiko munculnya sambungan termoelektrik parasit di kotak persimpangan; penurunan derau dan CJC lebih dekat ke sumber; kemudahan penggantian dan diagnostik; kendala suhu lingkungan tinggi di sekitar kepala sambungan transmitter.</p>
  <h4>Definisi &amp; notasi</h4><p>Head-mounted transmitter adalah modul elektronik ringkas di dalam kepala sambungan sensor yang melakukan CJC lokal, linearisasi polinomial ITS-90, isolasi, dan konversi ke sinyal 4-20 mA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan jarak L_kritis: bandingkan biaya total (L * harga_kabel_ext + risiko_derau) terhadap (harga_transmitter + L * harga_kabel_Cu), dengan syarat suhu ambien kepala sambungan &lt;= batas operasi transmitter (umumnya 85 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak 80 m di area bising kelistrikan, menggunakan transmitter kepala dan kabel tembaga terpilin berpelindung jauh lebih kebal derau dan kerap lebih hemat daripada menarik kabel ekstensi tipe S atau tipe K berspesifikasi tahan panas sepanjang 80 m. Namun, pada kepala tungku bersuhu ambien 130 °C, transmitter harus dipasang di panel terpisah yang lebih sejuk. Latihan: identifikasi tiga parameter yang harus dicek sebelum memasang transmitter di atas thermowell pipa uap panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman perangkat digital HART/Fieldbus secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup rumpun termokopel (Bab 7-10) sebelum berpindah ke sensor semikonduktor thermistor pada Bab 11. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memasang transmitter elektronik tepat di atas kepala probe tungku tanpa perpanjangan leher (nipple/extension) sehingga suhu internal transmitter melebihi batas spesifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Thermistor NTC dan PTC: Fisika Semikonduktor dan Model Matematis</h2></summary>
<p><strong>Catatan:</strong> Karakteristik sensor suhu berbasis keramik semikonduktor dengan sensitivitas tinggi serta model persamaan Beta dan Steinhart-Hart.</p>
  <details>
  <summary><h3>A. Konduksi Semikonduktor pada Oksida Logam Sinter</h3></summary>
  <p><strong>Catatan:</strong> Alasan resistansi thermistor berubah sangat tajam terhadap suhu dibandingkan logam murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme perubahan resistansi akibat eksitasi pembawa muatan termal pada thermistor NTC dan perubahan fase pada thermistor PTC.</p>
  <h4>Poin bahasan</h4><p>Bahan keramik oksida logam transisi (mangan, nikel, kobalt, besi) yang disinter; lonjakan konsentrasi pembawa muatan seiring kenaikan suhu pada NTC; koefisien suhu negatif tinggi (-3% hingga -5%/°C pada 25 °C); pengenalan thermistor PTC (barium titanat) sebagai elemen batas/pengaman arus atau suhu transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermistor (thermally sensitive resistor) adalah resistor semikonduktor yang nilai resistansinya berubah secara sangat tajam dan non-linear terhadap suhu. NTC berarti Negative Temperature Coefficient; PTC berarti Positive Temperature Coefficient.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_relatif = (1 / R) * (dR / dT). Pada 25 °C, thermistor NTC umum memiliki S_relatif sekitar -4,4%/°C, lebih dari sepuluh kali lebih besar dibanding Pt100 (+0,385%/°C).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk NTC 10 kΩ (25 °C) dengan B = 3978 K, resistansi turun dari 33.911 Ω pada 0 °C menjadi 10.000 Ω pada 25 °C dan 3.562,2 Ω pada 50 °C. Latihan: hitung perubahan resistansi rata-rata per °C pada rentang 0-25 °C dan bandingkan dengan Pt100.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses kimia pembuatan serbuk keramik sintering atau fisika statistik Fermi-Dirac secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi RTD logam pada Bab 2 sebelum masuk ke persamaan Beta (Bab 11B) dan Steinhart-Hart (Bab 11C). Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan thermistor NTC memiliki rentang linear lebar seperti Pt100 tanpa memperhitungkan sifat eksponensialnya.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Beta dua Parameter dan Batas Akurasinya</h3></summary>
  <p><strong>Catatan:</strong> Model sederhana hubungan resistansi terhadap suhu untuk rentang kerja sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resistansi atau suhu thermistor NTC menggunakan persamaan Beta serta mengevaluasi galat pemodelan jika diterapkan pada rentang lebar.</p>
  <h4>Poin bahasan</h4><p>Asal-usul parameter Beta (B) dari energi aktivasi semikonduktor; bentuk eksponensial R(T) terhadap suhu absolut T dalam kelvin; definisi suhu referensi T_0 (umumnya 298,15 K atau 25 °C); variasi nilai B terhadap rentang suhu (misalnya B_25/50 vs B_25/85); batas akurasi ±0,5 °C hingga ±1,5 °C pada rentang lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Beta (B atau beta) adalah parameter kemiringan kurva ln(R) terhadap 1/T dengan satuan kelvin (K). Seluruh suhu T dan T_0 dalam rumus Beta wajib menggunakan skala kelvin (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>R(T) = R_0 * exp[B * (1/T - 1/T_0)]; T = 1 / [1/T_0 + (1/B) * ln(R/R_0)]. Langkah: (1) konversi seluruh suhu ke kelvin; (2) periksa pasangan suhu acuan Beta pada lembar data (misalnya B_25/85); (3) hitung R atau T; (4) batasi pemakaian pada rentang dekat T_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan R_0 = 10.000 Ω pada T_0 = 298,15 K (25 °C) dan B = 3978 K, perhitungan menghasilkan R(0 °C) = 33.911 Ω, R(50 °C) = 3.562,2 Ω, dan R(85 °C) = 1.069,7 Ω. Latihan: balikkan rumus untuk menghitung suhu dalam °C apabila resistansi terukur sebesar 5.000 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan sebagai model kalibrasi presisi tinggi di bawah ±0,1 °C pada rentang lebar (gunakan Steinhart-Hart pada Bab 11C).</p>
  <h4>Keterkaitan</h4><p>Menjembatani karakteristik fisik Bab 11A ke model tiga parameter yang lebih akurat pada Bab 11C. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam derajat Celcius langsung ke dalam rumus eksponensial Beta sehingga menghasilkan pembagian nol atau nilai resistansi tidak masuk akal.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Steinhart-Hart dan Identifikasi Tiga Parameter</h3></summary>
  <p><strong>Catatan:</strong> Standar pemodelan empiris presisi tinggi untuk thermistor NTC pada rentang operasi luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien A, B, dan C Steinhart-Hart dari tiga titik kalibrasi (R, T) dan menggunakannya untuk prediksi suhu akurat.</p>
  <h4>Poin bahasan</h4><p>Bentuk klasik 1/T = A + B*ln(R) + C*(ln(R))^3; mengapa suku kuadratik (ln(R))^2 dihilangkan secara empiris oleh Steinhart dan Hart (1968); sistem persamaan linear 3x3 dari tiga titik uji yang tersebar merata di ujung dan tengah rentang; kemampuan mencapai kesalahan pemodelan &lt;0,01 °C pada rentang menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Steinhart-Hart A, B, dan C adalah konstanta empiris unik untuk suatu tipe thermistor yang menghubungkan suhu absolut T (K) dengan logaritma natural resistansi R (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>1/T = A + B * ln(R) + C * (ln(R))^3. Prosedur: (1) siapkan tiga titik kalibrasi (T1, R1), (T2, R2), (T3, R3) dengan T dalam K dan R dalam Ω; (2) bentuk L_i = ln(R_i); (3) selesaikan sistem linear 3x3 untuk [A, B, C]; (4) uji residu pada titik keempat untuk validasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan data tiga titik thermistor 10 kΩ (25.415 Ω pada 5 °C, 10.021 Ω pada 25 °C, dan 6.545 Ω pada 35 °C), diperoleh koefisien A = 1,1384 x 10^-3 K^-1, B = 2,3245 x 10^-4 K^-1, dan C = 9,4890 x 10^-8 K^-3. Latihan: gunakan koefisien tersebut untuk memprediksi suhu saat resistansi terbaca 10.021 Ω dan pastikan kembali ke 298,15 K (25 °C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan empat koefisien (extended Steinhart-Hart) atau kalibrasi laboratorium primer (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan model Beta Bab 11B dan menjadi algoritma pemrosesan sinyal pada Bab 12. Sumber: (Steinhart &amp; Hart, 1968; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memilih tiga titik kalibrasi yang terlalu berdekatan sehingga matriks menjadi hampir singular dan koefisien C mengalami ketidakstabilan numerik.</p>
  </details>
  <details>
  <summary><h3>D. Thermistor PTC Switching dan PTC Linear</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sensor suhu linear dari elemen pengaman berbasis lonjakan resistansi mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan aplikasi thermistor PTC switching (proteksi motor dan pembatas arus) dengan PTC linear (pengukuran suhu).</p>
  <h4>Poin bahasan</h4><p>PTC keramik barium titanat dengan lonjakan resistansi beberapa orde besaran di atas suhu Curie (T_C); penggunaan sebagai pengaman lilitan motor listrik (misalnya standar DIN 44081); PTC silikon/film logam untuk sensor suhu positif yang lebih stabil namun sensitivitas rendah; kurva histeresis pemanasan-pendinginan pada PTC switching.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu Curie (T_C) adalah titik suhu kritis pada PTC keramik saat struktur kristal mengalami transisi fase sehingga resistansi melonjak tajam untuk membatasi arus atau memicu relai proteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi seleksi: gunakan PTC switching apabila kebutuhan utama adalah proteksi ambang tunggal tanpa pembacaan suhu kontinu; gunakan NTC atau RTD apabila dibutuhkan pemantauan kurva suhu kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor induksi berbeban berat, tiga buah PTC switching dengan T_C = 130 °C dipasang seri pada belitan stator. Ketika suhu menembus ambang, resistansi melonjak dari ~100 Ω menjadi &gt;4.000 Ω sehingga relai proteksi langsung memutus kontaktor. Latihan: jelaskan mengapa PTC switching tidak cocok digunakan untuk menampilkan angka suhu ruang 20-35 °C di layar LCD.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain relai proteksi motor atau koordinasi sekering daya tinggi (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi thermistor Bab 11A-11C dan relevan bagi studi kasus motor pada Bab 19. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memakai thermistor PTC switching untuk pengukuran suhu kontinu lalu menganggap lompatan resistansi sebagai kerusakan sensor.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Jangka Panjang, Self-Heating, dan Batas Suhu Operasi</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan faktor penuaan dan pemanasan daya eksitasi pada sensor semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kestabilan jangka panjang (aging drift), batas suhu enkapsulasi, serta galat pemanasan sendiri pada thermistor NTC.</p>
  <h4>Poin bahasan</h4><p>Perbandingan drift NTC enkapsulasi epoksi (~±0,1–0,5 °C/tahun) vs glass-encapsulated (lebih stabil); batas suhu maksimum epoksi (~105–150 °C) vs kaca (&gt;250–300 °C); konstanta disipasi termal δ dalam mW/°C di udara diam vs cairan; kebutuhan pengurangan arus ukur pada rentang suhu rendah (saat R sangat besar).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta disipasi termal δ (mW/°C) menyatakan daya listrik yang dibutuhkan untuk menaikkan suhu elemen thermistor sebesar 1 °C di atas suhu lingkungan dalam kondisi media tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT_sh = P / δ = (I^2 * R) / δ = (V_sensor^2 / R) / δ. Langkah pencegahan: (1) hitung daya maksimum pada kondisi suhu terdingin (resistansi tertinggi) atau tegangan maksimum; (2) pastikan ΔT_sh &lt;= 10% dari akurasi target; (3) pilih enkapsulasi kaca untuk lingkungan lembap atau suhu di atas 125 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah manik NTC mini di udara diam memiliki δ = 1,5 mW/°C. Bila rangkaian pembagi tegangan mendisipasikan daya 0,15 mW pada sensor, pemanasan sendiri mencapai 0,10 °C. Saat sensor dipindah ke aliran air (δ naik menjadi 10 mW/°C), pemanasan sendiri turun menjadi 0,015 °C. Latihan: hitung tegangan maksimum yang diizinkan melintasi NTC 10 kΩ jika batas ΔT_sh adalah 0,05 °C dan δ = 2 mW/°C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian keandalan termal percepatan (accelerated life test) tingkat manufaktur semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan analisis pemanasan sendiri RTD pada Bab 5 dan menjadi prasyarat rangkaian pembagi tegangan pada Bab 12. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memasang thermistor epoksi murah dalam air panas jangka panjang hingga kelembapan menembus lapisan dan menyebabkan drift resistansi permanen.</p>
  </details>
  <details>
  <summary><h3>F. Pertukaran Presisi dan Biaya: Thermistor NTC vs RTD Pt1000</h3></summary>
  <p><strong>Catatan:</strong> Panduan keputusan praktis memilih antara NTC dan Pt1000 pada aplikasi rentang suhu menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan dan kelemahan NTC terkalibrasi terhadap RTD Pt1000 pada aplikasi baterai EV, HVAC, dan peralatan medis.</p>
  <h4>Poin bahasan</h4><p>Biaya satuan elemen dan sirkuit pembaca; sensitivitas lokal tinggi pada NTC vs linearitas dan standar global IEC 60751 pada Pt1000; ketertukaran (interchangeability) tanpa kalibrasi ulang; batas suhu atas (Pt1000 hingga 500+ °C vs NTC umumnya &lt;=150 °C); implikasi resolusi ADC pada mikrokontroler.</p>
  <h4>Definisi &amp; notasi</h4><p>Interchangeability (ketertukaran) adalah kemampuan mengganti satu unit sensor dengan unit baru sejenis tanpa harus memprogram ulang koefisien kalibrasi dan tetap memenuhi toleransi akurasi yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks perbandingan 5 aspek: (1) rentang suhu (°C); (2) toleransi interchangeability; (3) sensitivitas relatif (%/°C); (4) kompatibilitas standar IEC; (5) total biaya sistem (sensor + kalibrasi + pengkondisi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada modul pemantauan sel baterai kendaraan listrik (-30 hingga +80 °C) bervolume produksi jutaan unit, NTC ±1% bernilai ekonomis dan memiliki respons cepat di ruang sempit. Pada kilang minyak yang membutuhkan kompatibilitas lintas vendor tanpa rekalibrasi, RTD Pt100/Pt1000 IEC 60751 lebih disukai. Latihan: susun rekomendasi untuk inkubator laboratorium presisi ±0,1 °C rentang 20-45 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis rantai pasok atau negosiasi harga komponen elektronik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan membandingkan temuan RTD (Bab 2-6) dan thermistor (Bab 11) sebelum implementasi rangkaian pada Bab 12. Sumber: (Fraden, 2016; IEC 60751:2022).</p>
  <h4>Kesalahan umum</h4><p>Mengganti thermistor NTC yang memiliki nilai R25 sama tetapi nilai Beta berbeda dari vendor lain tanpa memperbarui tabel konversi firmware.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi dan Teknik Linearisasi Thermistor</h2></summary>
<p><strong>Catatan:</strong> Strategi praktis mengubah kurva eksponensial thermistor menjadi sinyal terukur yang mudah dibaca oleh sistem kendali atau mikrokontroler.</p>
  <details>
  <summary><h3>A. Rangkaian Pembagi Tegangan dan Pemilihan Resistor Referensi</h3></summary>
  <p><strong>Catatan:</strong> Desain dasar pembacaan resistansi thermistor menggunakan masukan ADC tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai resistor seri R_ref pada pembagi tegangan thermistor untuk memaksimalkan sensitivitas (V/°C) dan menekan pemanasan sendiri.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi NTC di sisi atas (pull-up) vs sisi bawah (pull-down); hubungan rasio ratiometrik terhadap fluktuasi tegangan referensi V_ref; penentuan R_ref optimal di dekat rata-rata geometrik R_min dan R_max; evaluasi daya disipasi maksimum saat R_ntc = R_ref.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran ratiometrik adalah teknik memasok pembagi tegangan sensor dan referensi ADC dari sumber tegangan V_ref yang sama sehingga variasi V_ref saling meniadakan dalam pembacaan digital.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out = V_ref * [R_ntc / (R_ref + R_ntc)]. Untuk memaksimalkan sensitivitas pada suhu pusat T_c, pilih R_ref ≈ R_ntc(T_c) atau rata-rata geometrik sqrt(R_min * R_max). Daya disipasi maksimum pada NTC terjadi tepat ketika R_ntc = R_ref, yaitu P_max = V_ref^2 / (4 * R_ref).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 3,3 V dengan rentang NTC 0 °C (33,9 kΩ) hingga 50 °C (3,56 kΩ), rata-rata geometriknya sekitar 11 kΩ sehingga dipilih R_ref = 10 kΩ (toleransi 0,1%, drift suhu rendah). Daya maksimum pada NTC adalah 3,3^2 / (4 * 10.000) = 0,272 mW. Latihan: hitung tegangan V_out pada 0 °C, 25 °C, dan 50 °C untuk rangkaian tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan tata letak PCB ADC resolusi 24-bit atau buffer op-amp (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Memakai data kurva Beta dari Bab 11B dan menjadi input bagi teknik linearisasi paralel Bab 12B. Sumber: (Fraden, 2016; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memilih resistor referensi toleransi 5% dengan koefisien suhu tinggi untuk membaca thermistor presisi ±0,2 °C.</p>
  </details>
  <details>
  <summary><h3>B. Linearisasi Analog dengan Resistor Paralel dan Seri</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kurva resistansi eksponensial menjadi kurva S mendekati garis lurus di sekitar rentang tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai resistor paralel R_p untuk membentuk titik belok (inflection point) kurva R-T thermistor pada suhu kerja tengah.</p>
  <h4>Poin bahasan</h4><p>Prinsip perubahan kelengkungan saat resistor tetap dipasang paralel terhadap NTC; penentuan suhu tengah T_m; penurunan analitik nilai R_p = R_m * (B - 2*T_m) / (B + 2*T_m); kompromi penurunan sensitivitas total akibat pembebanan paralel; batas rentang linearitas efektif (±15 hingga ±25 °C sekitar T_m).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik belok (inflection point) adalah titik pada kurva resistansi total terhadap suhu di mana turunan kedua d^2R_eq/dT^2 bernilai nol sehingga kurva lokal paling mendekati garis lurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_eq(T) = (R_ntc(T) * R_p) / (R_ntc(T) + R_p); R_p = R(T_m) * (B - 2*T_m) / (B + 2*T_m) dengan T_m dalam kelvin. Langkah: (1) tetapkan T_m tengah rentang kerja; (2) tentukan R(T_m) dan B; (3) hitung R_p; (4) evaluasi galat linearitas di ujung rentang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk NTC 10 kΩ pada T_m = 298,15 K (25 °C) dengan B = 3978 K, diperoleh R_p = 10.000 * (3978 - 596,3) / (3978 + 596,3) = 7.392 Ω (pilih nilai standar 7,5 kΩ presisi). Pada rentang 10-40 °C, deviasi linearitas turun drastis dibanding NTC polos. Latihan: hitung ulang R_p untuk suhu tengah T_m = 50 °C (323,15 K) dan R(50 °C) = 3.562,2 Ω.</p>
  <h4>Batas Cakupan</h4><p>Hanya relevan untuk rentang suhu sempit-menengah; pada rentang lebar gunakan metode digital (Bab 12C).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembagi tegangan Bab 12A dan menjadi pembanding terhadap linearisasi digital Bab 12C. Sumber: (Bentley, 2005; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor paralel R_p jauh lebih kecil dari R_ntc sehingga hampir seluruh rentang resistansi hilang dan sinyal tenggelam dalam derau.</p>
  </details>
  <details>
  <summary><h3>C. Linearisasi Digital: Tabel Pencarian (LUT) dan Steinhart-Hart Tertanam</h3></summary>
  <p><strong>Catatan:</strong> Implementasi konversi digital presisi tinggi pada PLC atau mikrokontroler modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penggunaan tabel pencarian (lookup table) dengan interpolasi linear terhadap evaluasi langsung persamaan Steinhart-Hart pada perangkat lunak tertanam.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan pasangan (ADC/R, T) pada memori flash dengan interpolasi linear antar-baris; efisiensi komputasi tanpa fungsi logaritma natural pada mikrokontroler 8-bit; evaluasi floating-point Steinhart-Hart pada prosesor modern 32-bit; pemilihan langkah tabel berdasarkan target galat maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>LUT (Lookup Table) adalah larik pasangan data terkalibrasi di dalam memori yang digunakan bersama interpolasi garis lurus untuk menaksir suhu di antara dua titik referensi secara cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_interp = T_i + [(T_{i+1} - T_i) * (R - R_i) / (R_{i+1} - R_i)]. Langkah pemilihan metode: (1) periksa ketersediaan unit floating-point (FPU) dan memori; (2) jika RAM/kecepatan terbatas, pakai LUT berjarak 5 °C; (3) jika akurasi &lt;0,05 °C diperlukan, gunakan Steinhart-Hart penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem pemantauan suhu dengan mikrokontroler ARM Cortex-M dapat menjalankan persamaan Steinhart-Hart dalam hitungan mikrodetik dengan akurasi model di bawah 0,02 °C tanpa menyimpan tabel besar. Pada sensor biaya sangat rendah tanpa FPU, LUT 21 titik (0-100 °C per 5 °C) sudah memadai. Latihan: taksir galat interpolasi linear di tengah interval 20-30 °C menggunakan rumus Beta.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode assembly atau arsitektur RTOS secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan persamaan Steinhart-Hart dari Bab 11C pada sistem pembacaan digital. Sumber: (Steinhart &amp; Hart, 1968; Alciatore, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengecekan pembagian nol atau logaritma nilai negatif ketika kabel thermistor putus (R tak hingga) atau hubung singkat (R = 0).</p>
  </details>
  <details>
  <summary><h3>D. Dampak Resolusi ADC dan Derau Kuantisasi pada Rentang Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Mengapa resolusi suhu thermistor tidak merata di seluruh rentang ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi perubahan resolusi suhu per langkah bit ADC (ΔT/LSB) pada suhu rendah dan suhu tinggi.</p>
  <h4>Poin bahasan</h4><p>Kemiringan dV/dT maksimum saat R_ntc = R_ref dan menurun tajam di kedua ujung rentang; perhitungan tegangan per bit V_LSB = V_ref / 2^N; kebutuhan ADC 12-bit hingga 16-bit atau oversampling untuk rentang suhu lebar; risiko saturasi pembacaan pada kondisi ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi suhu efektif (ΔT/LSB) adalah perubahan suhu terkecil yang dapat memindahkan nilai kode digital ADC sebesar satu langkah pada titik suhu tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_LSB = V_ref / 2^N; ΔT_res(T) = V_LSB / |dV_out / dT|. Langkah pemeriksaan: (1) hitung kemiringan |dV_out/dT| di suhu terdingin, tengah, dan terpanas; (2) periksa nilai terburuk ΔT_res; (3) pastikan nilainya minimal 4-10 kali lebih halus daripada akurasi target.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ADC 10-bit (1.024 langkah) dengan rentang 0-120 °C dan R_ref = 10 kΩ, resolusi di sekitar 25 °C sangat baik (&lt;0,1 °C/LSB), tetapi pada suhu 110 °C saat R_ntc turun di bawah 500 Ω, resolusi dapat memburuk melampaui 0,5 °C/LSB sehingga menuntut ADC 12-bit atau pergantian rentang. Latihan: hitung perbandingan V_LSB pada 3,3 V antara ADC 10-bit dan 12-bit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter analog anti-aliasing atau analisis spektrum derau ADC (milik Buku 44).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis pembagi tegangan Bab 12A dan menjadi masukan bagi anggaran ketidakpastian Bab 16. Sumber: (Alciatore, 2018; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menghitung resolusi suhu rata-rata (span / 2^N) untuk rangkaian thermistor non-linear lalu mengklaim resolusi yang sama berlaku di seluruh rentang.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Suhu Permukaan, Baterai, dan Proteksi Mekanik NTC</h3></summary>
  <p><strong>Catatan:</strong> Praktik pemasangan thermistor untuk memperoleh kesetimbangan termal cepat tanpa merusak sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih geometri kemasan (lug, probe silinder, bead berlapis) dan teknik kontak termal untuk aplikasi pengukuran permukaan dan paket baterai.</p>
  <h4>Poin bahasan</h4><p>Penerapan pasta termal (thermal grease) atau bantalan termal untuk menghilangkan celah udara; pemasangan klem atau pegas tekan konstan pada permukaan melengkung; pencegahan tegangan mekanik tarik pada kaki kawat halus; isolasi listrik tipis untuk permukaan bertegangan (misalnya sel baterai EV dan heatsink MOSFET).</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi termal kontak R_th,k adalah hambatan perpindahan panas akibat kekasaran mikro dan kantong udara di antara permukaan objek dan kemasan sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemasangan permukaan: (1) bersihkan permukaan dari oksida/minyak; (2) aplikasikan lapisan tipis pasta termal; (3) berikan tekanan mekanik ringan yang seragam; (4) lindungi kabel 2-3 cm dari sensor dengan pita/isolasi termal agar tidak menarik panas keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran suhu busbar atau casing sel baterai prismatik, memasang manik NTC dengan perekat epoksi konduktif termal dan isolasi kapton menghasilkan konstanta waktu beberapa detik dengan selisih terhadap suhu inti jauh lebih kecil dibanding sensor yang hanya direkatkan selotip biasa. Latihan: uraikan penyebab bias -4 °C saat thermistor lug hanya ditempelkan dengan satu titik lem tipis di ruang berangin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain manajemen termal paket baterai kendaraan listrik secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip perpindahan panas Bab 1C ke objek padat dan mengarahkan ke pembahasan pengukuran tanpa kontak pada Bab 13. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pasta termal terlalu tebal sehingga justru menambah hambatan panas atau membiarkan kaki kawat telanjang menyentuh heatsink bertegangan tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pirometer Inframerah dan Radiometri Suhu Non-Kontak</h2></summary>
<p><strong>Catatan:</strong> Dasar fisika radiasi benda hitam, hukum Stefan-Boltzmann, peran emisivitas, serta batas optik dan lingkungan pada pengukuran suhu tanpa sentuhan.</p>
  <details>
  <summary><h3>A. Radiasi Benda Hitam, Hukum Planck, dan Stefan-Boltzmann</h3></summary>
  <p><strong>Catatan:</strong> Mengapa setiap benda di atas nol mutlak memancarkan energi elektromagnetik yang dapat dibaca sebagai suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara suhu absolut permukaan, distribusi panjang gelombang radiasi, dan daya radiasi total berdasarkan hukum Planck, Wien, dan Stefan-Boltzmann.</p>
  <h4>Poin bahasan</h4><p>Konsep benda hitam ideal (blackbody); pergeseran puncak spektrum menurut hukum Wien (λ_max * T = 2.898 µm·K); fluks daya radiasi total Stefan-Boltzmann; perbedaan pirometer pita lebar (8-14 µm untuk suhu ruang-menengah) dan pita pendek (1-2,5 µm untuk logam panas).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Stefan-Boltzmann sigma = 5,670374 x 10^-8 W/(m^2·K^4). Emisivitas (eps) adalah rasio daya radiasi yang dipancarkan permukaan nyata terhadap benda hitam ideal pada suhu dan panjang gelombang yang sama (0 &lt;= eps &lt;= 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>M = eps * sigma * T^4 (W/m^2); λ_max = 2898 / T (µm, dengan T dalam K). Langkah: (1) pastikan suhu selalu dalam kelvin; (2) periksa pita spektral sensor terhadap puncak radiasi suhu kerja; (3) bedakan radiasi emisi dari pantulan latar belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu permukaan T = 1.000 K (726,85 °C), puncak radiasi berada di λ_max = 2,90 µm. Pada suhu ruang T = 300 K (26,85 °C), puncak bergeser jauh ke inframerah termal λ_max = 9,66 µm sehingga pirometer umum memakai jendela 8-14 µm. Latihan: hitung puncak panjang gelombang radiasi untuk batang baja bersuhu 900 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan fisika kuantum hukum Planck maupun desain sistem kamera termografi pencitraan 2D penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan radiasi pada Bab 1C ke galat emisivitas Bab 13B. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam °C langsung ke persamaan pangkat empat Stefan-Boltzmann.</p>
  </details>
  <details>
  <summary><h3>B. Emisivitas, Reflektivitas, dan Galat Radiometrik</h3></summary>
  <p><strong>Catatan:</strong> Sumber galat paling umum saat mengukur logam mengilap atau permukaan bervariasi dengan sensor inframerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bias suhu tampak (apparent temperature) yang disebabkan oleh pengaturan emisivitas yang tidak sesuai serta menerapkan teknik kompensasi praktis.</p>
  <h4>Poin bahasan</h4><p>Hubungan energi pada permukaan opak: eps + rho = 1 (transmisivitas tau = 0); perbedaan emisivitas logam teroksidasi/cat/karet (~0,85-0,95) vs aluminium/tembaga poles (~0,03-0,10); pengaruh radiasi pantulan dari lampu atau dinding panas; trik selotip hitam/cat matte untuk kalibrasi lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu tampak T_app adalah suhu yang ditampilkan pirometer ketika nilai emisivitas instrumen (eps_set) berbeda dari emisivitas sejati permukaan (eps_true).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan pita lebar (mengabaikan pantulan): T_app = T_true * (eps_true / eps_set)^(1/4). Langkah koreksi: (1) periksa tabel emisivitas sesuai material dan kondisi oksidasi; (2) bila tidak diketahui, tempelkan selotip/cat dengan eps diketahui dan ukur ulang; (3) pada logam mengilap, gunakan panjang gelombang pendek atau sensor kontak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah benda bersuhu sejati T_true = 1.000 K (726,85 °C) dengan emisivitas eps_true = 0,85 dibaca memakai pirometer yang disetel eps_set = 0,95. Nilai suhu tampak yang terbaca adalah T_app = 1.000 * (0,85/0,95)^0,25 = 972,58 K (699,43 °C), atau meleset -27,42 K (-27,42 °C). Latihan: hitung galat yang muncul jika eps_true = 0,50 namun instrumen dibiarkan pada eps_set = 0,95.</p>
  <h4>Batas Cakupan</h4><p>Rumus pangkat seperempat mengabaikan efek pantulan radiasi lingkungan (T_bg) yang sangat dominan pada permukaan emisivitas rendah.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti hukum Stefan-Boltzmann Bab 13A dan memengaruhi pemilihannya pada Bab 13D. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menembakkan pirometer standar (eps = 0,95) ke pipa stainless steel mengilap dan menyimpulkan pipa tersebut dingin padahal sangat panas.</p>
  </details>
  <details>
  <summary><h3>C. Rasio Jarak terhadap Titik Ukur (D:S) dan Field of View</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh area pandang sensor terisi oleh objek target dan bukan latar belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter titik ukur (spot size) minimum berdasarkan rasio Distance-to-Spot (D:S) serta jarak fokus optik sensor.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio optik D:S (misalnya 10:1, 30:1, 50:1); pengertian ukuran titik pada 90% energi radiasi; risiko background averaging ketika objek lebih kecil dari ukuran spot; batas jarak fokus dekat (near-field) untuk model non-fokus vs fokus; pentingnya pemandu laser sebagai indikasi pusat bukan batas penuh lingkaran ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio D:S (Distance-to-Spot) adalah perbandingan antara jarak dari lensa sensor ke permukaan target (D) dan diameter lingkaran area ukur (S) pada jarak fokus tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = D / (D:S). Aturan desain aman: pilih jarak ukur sehingga diameter target aktual &gt;= 1,5 * S (atau minimal &gt;= S) untuk mengompensasi sedikit ketidaktepatan bidikan dan efek tepi lensa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pirometer dengan rasio 12:1 pada jarak 1,2 m memiliki diameter spot 100 mm. Jika digunakan untuk membidik baut berdiameter 25 mm pada jarak tersebut, sebagian besar area pandang justru membaca latar belakang dinding. Untuk baut 25 mm, jarak maksimum tanpa optik fokus khusus adalah &lt;= 300 mm. Latihan: tentukan rasio D:S minimum untuk mengukur rel logam selebar 40 mm dari jarak aman 2,0 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan aberasi lensa optik germanium atau desain aperture internal detektor.</p>
  <h4>Keterkaitan</h4><p>Menjembatani aspek radiometrik Bab 13A-13B ke batasan atmosfer dan kaca jendela pada Bab 13D. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik sinar laser tunggal di tengah adalah satu-satunya bagian yang suhunya sedang diukur oleh pirometer.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Debu, Uap, Jendela Optik, dan Panjang Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Halangan atmosfer dan material transparan yang dapat memblokir atau melemahkan sinyal inframerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dampak kaca biasa, uap air, asap, dan debu terhadap pengukuran inframerah serta memilih jendela optik atau purge udara yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Mengapa kaca jendela biasa tidak transparan pada pita 8-14 µm (berlaku seperti cermin/dinding); kebutuhan jendela CaF2, BaF2, ZnSe, atau germanium sesuai pita gelombang; penyerapan spektral oleh CO2 dan uap air; penggunaan air purge untuk menjaga lensa bersih di area berdebu; pengenalan pirometer dua warna (ratio pyrometer).</p>
  <h4>Definisi &amp; notasi</h4><p>Pirometer rasio (dua warna) menghitung suhu dari perbandingan intensitas radiasi pada dua panjang gelombang berdekatan sehingga relatif kebal terhadap debu parsial atau perubahan emisivitas yang seragam (gray body).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan lingkungan: (1) pastikan tidak ada kaca biasa di depan pirometer 8-14 µm; (2) pasang jendela optik sesuai pita spektral bila ruang bertekanan; (3) gunakan air purge kering bebas minyak untuk pabrik semen/baja; (4) jika debu menebal merata di sepanjang garis pandang, evaluasi pirometer dua warna.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur suhu komponen di dalam oven tertutup melalui kaca pengamat biasa dengan pirometer 8-14 µm hanya akan membaca suhu permukaan kaca itu sendiri, bukan suhu benda di dalam oven. Untuk mengukurnya dari luar diperlukan jendela ZnSe atau probe kontak melalui thermowell. Latihan: identifikasi tiga alasan pirometer 8-14 µm pada konveyor batu bara mengalami penurunan pembacaan secara perlahan setiap minggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan spektrum absorpsi atmosfer rinci untuk pengindraan jauh satelit.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan batas penerapan non-kontak Bab 13A-13C dan menjadi alternatif pada studi kasus tungku Bab 19. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Membersihkan lensa sensor inframerah dengan kain kasar atau pelarut keras yang merusak lapisan anti-refleksi optik.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Pirometer IR vs Sensor Kontak</h3></summary>
  <p><strong>Catatan:</strong> Panduan objektif menentukan batas keunggulan pengukuran tanpa kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan kondisi operasional yang mewajibkan sensor non-kontak serta situasi di mana sensor kontak tetap jauh lebih unggul.</p>
  <h4>Poin bahasan</h4><p>Objek bergerak (rol baja, ban berjalan, cakram rem); objek bertegangan listrik tinggi; suhu ekstrem melampaui batas material kontak (&gt;1.600 °C); target bermassa termal sangat kecil yang terganggu oleh probe; keterbatasan akurasi absolut IR dibanding RTD/termokopel terkalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran non-kontak unggul dalam kecepatan respons dan keamanan jarak, namun memiliki ketidakpastian absolut lebih tinggi akibat ketidakpastian emisivitas dan refleksi lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria keputusan: pilih pirometer IR bila minimal satu syarat berikut terpenuhi (bergerak, bertegangan tinggi, korosif/suhu ekstrem, tidak boleh disentuh) dan ketidakpastian ±1% hingga ±2% pembacaan dapat diterima; pilih kontak (RTD/TC/NTC) untuk fluida tertutup dalam pipa atau target akurasi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memantau suhu gulungan kertas yang melaju 15 m/s, pirometer IR adalah solusi praktis. Untuk mengendalikan suhu cairan pasteurisasi susu pada 72,0 °C ±0,3 °C di dalam pipa stainless steel, RTD Pt100 dalam thermowell higienis wajib digunakan. Latihan: pilih metode pengukuran paling tepat untuk suhu oli trafo dalam tangki tertutup dan suhu klinker keluar dari kiln semen.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup inspeksi kualitatif hot-spot listrik dengan kamera termal pencitraan penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan utama empat keluarga sensor suhu sebelum pengantar sensor kelembapan terkait suhu pada Bab 14. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memakai pirometer genggam sebagai acuan tunggal untuk memvalidasi akurasi termokopel atau RTD terpasang tanpa mengkalibrasi emisivitas dan menguji titik pembanding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengantar Sensor Kelembapan dan Hubungannya dengan Pengukuran Suhu</h2></summary>
<p><strong>Catatan:</strong> Gambaran singkat keterkaitan kelembapan relatif (RH), titik embun, dan kompensasi suhu pada aplikasi HVAC, ruang bersih, dan penyimpanan.</p>
  <details>
  <summary><h3>A. Kelembapan Relatif (RH), Absolut, dan Titik Embun (Dew Point)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pembacaan kelembapan relatif tidak bermakna tanpa data suhu yang menyertainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kelembapan relatif (RH), rasio kelembapan absolut, dan suhu titik embun (dew point) serta menjelaskan ketergantungan RH terhadap suhu.</p>
  <h4>Poin bahasan</h4><p>Tekanan uap jenuh air e_s(T) yang meningkat pesat seiring kenaikan suhu; definisi RH = (e / e_s(T)) * 100%; sifat suhu titik embun (T_d) yang tidak berubah selama tidak ada penambahan/pengurangan uap air; bahaya kondensasi pada peralatan elektronik dan sensor suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelembapan relatif (RH) adalah perbandingan antara tekanan parsial uap air aktual (e) dan tekanan uap air jenuh (e_s) pada suhu yang sama. Titik embun (T_d) adalah suhu saat udara mencapai jenuh (RH = 100%) dan mulai mengembun.</p>
  <h4>Rumus &amp; prosedur</h4><p>RH = (e / e_s(T)) * 100%; pendekatan titik embun Magnus untuk suhu menengah: gamma = ln(RH/100) + (17,625 * t) / (243,04 + t), T_d = (243,04 * gamma) / (17,625 - gamma). Langkah: selalu laporkan RH bersamaan dengan suhu t (°C).</p>
  <h4>Contoh &amp; latihan</h4><p>Udara ruang bersuhu 25 °C dengan RH 50% memiliki titik embun sekitar 13,9 °C. Jika suhu ruangan turun menjadi 15 °C tanpa mengubah kandungan air, RH akan melonjak mendekati 93% dan permukaan dingin akan mudah berembun. Latihan: jelaskan mengapa kelembapan di dalam kotak terminal sensor yang tertutup rapat dapat membentuk air ketika suhu luar turun drastis di malam hari.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi sebagai pengantar lintas besaran yang menyertai sensor suhu; tidak mencakup psikrometrik HVAC penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sensor suhu Bab 2-12 dengan kebutuhan pemantauan kelembapan pada Bab 14B-14E. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan spesifikasi kelembapan ruang penyimpanan sebagai RH 40-60% tanpa mengunci rentang suhu ruangnya.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Kelembapan Kapasitif Polimer dan Integrasi Sensor Suhu</h3></summary>
  <p><strong>Catatan:</strong> Teknologi paling umum untuk pemantauan RH-T gabungan di industri ringan dan HVAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja elemen polimer dielektrik kapasitif serta pentingnya menyatukan elemen suhu di dekat dielektrik untuk kompensasi.</p>
  <h4>Poin bahasan</h4><p>Perubahan permitivitas relatif polimer higroskopis saat menyerap molekul uap air; linieritas cukup baik pada rentang 10-90% RH; koefisien suhu internal elemen kapasitif sehingga memerlukan kompensasi suhu lokal (RTD/NTC/IC bandgap); waktu respons terhadap perubahan langkah RH.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor kelembapan kapasitif mengukur perubahan kapasitansi ΔC akibat penyerapan uap air yang mengubah konstanta dielektrik lapisan polimer tipis.</p>
  <h4>Rumus &amp; prosedur</h4><p>C = eps_0 * eps_r(RH, T) * A / d. Langkah pemeliharaan akurasi: (1) pastikan elemen suhu dan elemen RH berada dalam kesetimbangan termal; (2) hindari paparan embun permanen; (3) beri aliran udara memadai tanpa menumpahkan panas dari PCB transmitter ke sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah transmitter RH-T dinding sering menunjukkan RH terlalu rendah dan suhu +1,5 °C lebih tinggi apabila diletakkan di dekat papan catu daya internal tanpa sekat termal. Pemisahan fisik probe ke luar casing menghilangkan bias tersebut. Latihan: hitung perubahan RH semu jika suhu terukur di dekat elemen RH meleset +2 °C pada kondisi 25 °C dan 50% RH.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fabrikasi MEMS silikon atau sensor kelembapan keramik alumina suhu tinggi secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan prinsip pemanasan sendiri dan kesetimbangan termal Bab 1C ke modul gabungan RH-T. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menutup membran filter PTFE pelindung debu dengan selotip atau cat saat proses pembersihan ruangan sehingga respons kelembapan berhenti.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Kelembapan Resistif dan Psikrometer Bola Basah-Kering</h3></summary>
  <p><strong>Catatan:</strong> Pembanding teknologi klasik dan ekonomis untuk pembacaan kelembapan udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keterbatasan sensor kelembapan resistif terhadap kapasitif serta menjelaskan prinsip kerja psikrometer bola basah dan bola kering.</p>
  <h4>Poin bahasan</h4><p>Prinsip perubahan resistivitas garam higroskopis/polimer konduktif pada sensor resistif (kurang akurat pada RH rendah &lt;20%); psikrometer bola basah (wet-bulb) dan bola kering (dry-bulb) memakai dua termometer kontak (RTD/kaca); kebutuhan aliran udara konstan ~3 m/s pada bola basah dan air suling bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu bola basah (T_wb) adalah suhu terendah yang tercapai akibat pendinginan evaporatif ketika air menguap dari kain basah yang ditiup aliran udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin besar selisih depresi bola basah (T_db - T_wb), semakin rendah kelembapan relatif udara; bila T_db = T_wb, udara berada pada jenuh 100% RH.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada menara pendingin (cooling tower), pemantauan suhu bola basah penting karena menentukan batas terendah suhu air yang dapat didinginkan oleh proses evaporasi. Kesalahan membiarkan sumbu kain mengering membuat T_wb mendekati T_db sehingga RH terbaca 100% palsu. Latihan: sebutkan dua keunggulan sensor kapasitif elektronik dibanding psikrometer untuk ruang bersih farmasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan lengkap persamaan psikrometrik ASHRAE atau higrometer cermin dingin (chilled-mirror).</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi sensor Bab 14B dengan contoh aplikasi nyata RTD/thermistor ganda. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan air keran yang mengandung mineral untuk psikrometer bola basah sehingga endapan garam mengubah laju evaporasi dan menaikkan bias.</p>
  </details>
  <details>
  <summary><h3>D. Kontaminasi Kimia, Histeresis, dan Pemulihan dari Kondensasi</h3></summary>
  <p><strong>Catatan:</strong> Masalah keandalan paling sering pada sensor kelembapan di lingkungan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi zat kontaminan yang merusak elemen sensor kelembapan serta langkah perlindungan dan pemulihan saat terjadi kondensasi.</p>
  <h4>Poin bahasan</h4><p>Efek senyawa organik volatil (VOC), siloksan, pelarut, dan asam terhadap drift dielektrik polimer; histeresis adsorpsi-desorpsi (umumnya ±1-2% RH); pengaruh kondensasi air sementara vs pencucian uap kimia; peran filter sinter logam/PTFE dan prosedur re-conditioning termal ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis kelembapan adalah selisih pembacaan RH pada nilai yang sama saat diukur dari arah kenaikan kelembapan dibandingkan dari arah penurunan kelembapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan pencegahan: (1) periksa kompatibilitas kimia atmosfer terhadap lembar data; (2) pasang filter hidrofobik PTFE pada lingkungan berdebu/percikan; (3) jika terjadi kondensasi, biarkan mengering alami atau gunakan fitur pemanas internal pembersih (bila tersedia).</p>
  <h4>Contoh &amp; latihan</h4><p>Di pabrik pencetakan atau pengecatan dengan uap pelarut tinggi, sensor kapasitif standar mengalami drift positif hingga +10% RH dalam beberapa bulan karena polimer menyerap uap pelarut secara permanen. Latihan: sebutkan dua tindakan preventif sebelum memasang transmitter RH-T di gudang penyimpanan bahan kimia pembersih.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kalibrasi ruang garam jenuh (saturated salt solution) tingkat laboratorium ISO/IEC 17025 (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis drift sensor suhu Bab 9 dan 11E untuk modul terintegrasi RH-T. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Meniupkan udara bertekanan tinggi atau uap panas langsung ke elemen sensor polimer untuk mempercepat pengeringan.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Pengukuran RH-T pada Aplikasi Industri dan HVAC</h3></summary>
  <p><strong>Catatan:</strong> Menjaga fokus buku tetap pada pengukuran suhu dan antarmuka langsungnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kapan modul RH-T standar mencukupi dan kapan diperlukan instrumen kelembapan khusus seperti transmitter titik embun udara bertekanan.</p>
  <h4>Poin bahasan</h4><p>Pemakaian sensor RH-T standar untuk ruang server, gudang farmasi, dan HVAC; kebutuhan sensor titik embun khusus (dew point transmitter) pada pengering udara terkompresi (suhu embun -40 °C hingga -70 °C); keterbatasan sensor kapasitif standar pada suhu di atas 120 °C atau RH mendekati 0%.</p>
  <h4>Definisi &amp; notasi</h4><p>Transmitter titik embun udara bertekanan adalah instrumen khusus berbahan oksida logam atau kapasitif presisi rendah yang mampu mengukur kadar air sangat kecil (ppm_v) dalam sistem pneumatik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan: untuk 20-90% RH dan 0-60 °C, gunakan transmitter RH-T polimer terintegrasi; untuk udara tekan kering (&lt;5% RH), alihkan ke dew-point transmitter khusus yang mengacu pada standar metrologi kelembapan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor RH-T ruang (akurasi ±2% RH) tidak mampu memantau kinerja desiccant dryer udara tekan yang beroperasi pada titik embun -40 °C (setara &lt;0,5% RH pada 20 °C). Latihan: tentukan jenis sensor untuk ruang penyimpanan vaksin (2-8 °C) dan saluran udara instrumen pabrik.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan bahwa buku ini tidak menggantikan referensi khusus sistem HVAC maupun metrologi kelembapan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membawa pembaca menuju aspek mekanik pemasangan seluruh sensor suhu pada Bab 15. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memakai transmitter RH-T murah berakurasi ±3% RH untuk mengukur kelembapan sangat rendah di bawah 2% RH.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemasangan, Kedalaman Celup, dan Desain Thermowell</h2></summary>
<p><strong>Catatan:</strong> Aspek mekanik dan termal penempatan sensor di pipa atau tangki bertekanan agar pembacaan akurat sekaligus aman dari getaran dan erosi.</p>
  <details>
  <summary><h3>A. Galat Konduksi Batang (Stem Effect) dan Kedalaman Celup Minimum</h3></summary>
  <p><strong>Catatan:</strong> Penyebab utama sensor suhu yang akurat secara elektrik tetap membaca salah ketika terpasang di pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat perpindahan panas sirip (fin error) akibat kedalaman celup yang terlalu pendek dan menentukan panjang celup minimum.</p>
  <h4>Poin bahasan</h4><p>Model sirip satu dimensi (1D fin) untuk probe silinder yang menonjol ke luar dinding pipa; parameter mL berdasarkan konveksi h, konduktivitas termal selubung k, diameter, dan panjang L; aturan praktis kedalaman celup minimum (minimal 10 kali diameter untuk cairan dan hingga 20-30 kali untuk gas lambat); pemasangan miring 45° atau pada siku pipa (elbow) untuk pipa berdiameter kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat celup (immersion/stem error) adalah selisih antara suhu fluida sejati (T_f) dan suhu ujung elemen pengindra (T_ujung) akibat kebocoran panas konduksi sepanjang batang probe menuju dinding pipa atau udara luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio galat ujung (asumsi pangkal pada T_dinding): (T_f - T_ujung) / (T_f - T_dinding) = 1 / cosh(mL), dengan m = sqrt((h * P) / (k * A_c)). Langkah: (1) pastikan L sebesar mungkin menembus inti aliran; (2) perbesar h (tempatkan di aliran turbulen); (3) periksa rasio galat agar di bawah akurasi target.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh analisis sirip dengan parameter tak berdimensi mL = 3,0, diperoleh cosh(3,0) = 10,068 sehingga rasio galat mencapai 1 / 10,068 = 9,93%. Jika selisih fluida terhadap dinding 50 °C, ujung sensor terbaca meleset hampir 5,0 °C! Menaikkan kedalaman celup agar mL &gt;= 5,0 menurunkan galat hingga di bawah 1,35%. Latihan: hitung ulang persentase galat jika mL = 4,0 (cosh(4,0) ≈ 27,31).</p>
  <h4>Batas Cakupan</h4><p>Model 1D mengasumsikan koefisien h seragam dan mengabaikan efek radiasi dinding (dibahas pada Bab 1C dan 15E).</p>
  <h4>Keterkaitan</h4><p>Menerapkan fisika perpindahan panas Bab 1C pada geometri thermowell Bab 15B. Sumber: (Doebelin, 2003; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memasang thermowell terlalu pendek di pipa berdiameter kecil sehingga ujung elemen hanya berada di dekat lapisan batas dinding yang lebih dingin.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi, Material, dan Geometri Thermowell</h3></summary>
  <p><strong>Catatan:</strong> Perlindungan mekanik dan kemudahan pemeliharaan tanpa menghentikan proses bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih geometri batang thermowell (lurus, tirus/tapered, bertingkat/stepped) serta material konstruksi sesuai fluida dan kecepatan aliran.</p>
  <h4>Poin bahasan</h4><p>Fungsi utama isolasi tekanan dan memungkinkan pencabutan sensor tanpa pengurasan pipa; perbedaan batang straight (kuat untuk aliran lambat), tapered (kombinasi kekakuan pangkal dan respons ujung cepat), dan stepped (respons sangat cepat untuk gas lambat); pemilihan sambungan ulir (NPT), socket-weld, atau flange; material SS 316L, Monel, Inconel, atau Hastelloy.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermowell adalah selubung logam pejal berlubang (bar-stock atau fabricated) yang dipasang permanen ke dinding pipa/bejana untuk melindungi elemen sensor dari tekanan, aliran, erosi, dan korosi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan geometri: (1) gunakan tapered atau stepped untuk fluida berkecepatan tinggi guna mengurangi fleksibilitas; (2) pastikan lubang dalam (bore) pas dengan diameter selubung sensor untuk meminimalkan celah udara; (3) pilih sambungan flange pada tekanan/suhu tinggi atau media berbahaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran uap panas bertekanan tinggi dan berkecepatan tinggi, thermowell bar-stock bertipe tapered dari baja paduan memberikan ketahanan getaran jauh lebih baik dibanding tipe straight atau tabung las tipis. Latihan: pilih jenis sambungan dan material awal untuk tangki asam korosif bersuhu 90 °C dan pipa air dingin domestik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar uji radiografi pengelasan flange atau kode bejana tekan ASME Section VIII secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar fisik bagi perhitungan getaran aliran pada Bab 15C dan respons dinamik pada Bab 15D. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memakai thermowell las (fabricated welded tube) bertekanan tinggi pada aliran uap cepat yang berisiko patah akibat kelelahan getaran.</p>
  </details>
  <details>
  <summary><h3>C. Getaran Pusaran (Wake Frequency) dan Keselamatan Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Mencegah patahnya thermowell akibat resonansi pelepasan pusaran aliran fluida (vortex shedding).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena vortex shedding di belakang thermowell serta batas rasio frekuensi pusaran terhadap frekuensi pribadi batang.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pelepasan pusaran von Karman bergantian pada sisi thermowell; bilangan Strouhal (St ≈ 0,20-0,22 untuk silinder); risiko resonansi drag (searahan aliran) dan lift (tegak lurus aliran); kebutuhan verifikasi wake frequency calculation (misalnya merujuk kerangka kerja industri ASME PTC 19.3 TW) dan pemasangan collar/helical strakes bila perlu.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi pelepasan pusaran (f_s) adalah laju terbentuknya vorteks fluida di belakang batang thermowell. Resonansi terjadi apabila f_s mendekati frekuensi natural (f_n) thermowell.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_s = St * (v / d). Syarat keselamatan konseptual: pastikan f_s tetap jauh di bawah f_n (dengan margin keamanan ketat sesuai kode rekayasa) dan evaluasi batas tegangan lentur serta tekanan statik.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat aliran air meningkat dua kali lipat pada pipa besar, frekuensi pusaran f_s naik dua kali lipat. Jika thermowell terlalu panjang dan ramping, resonansi dapat mematahkan batang dalam hitungan jam dan memicu kebocoran fluida panas bertekanan. Latihan: hitung f_s secara kasar untuk thermowell berdiameter 20 mm dalam aliran gas berkecepatan 12 m/s (St = 0,21).</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan prinsip fisika dasar; desain akhir dan sertifikasi wake frequency penuh wajib mengikuti perangkat lunak dan dokumen resmi kode ASME PTC 19.3 TW.</p>
  <h4>Keterkaitan</h4><p>Menjembatani geometri Bab 15B ke penundaan respons dinamik Bab 15D. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang thermowell semata-mata demi menekan galat konduksi batang tanpa memeriksa penurunan drastis frekuensi natural dan risiko patah kelelahan.</p>
  </details>
  <details>
  <summary><h3>D. Respons Dinamik Orde Satu, Konstanta Waktu, dan Pengaruh Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana massa logam thermowell dan kontak ujung memperlambat pembacaan perubahan suhu mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pencapaian respons suhu sistem sensor orde satu terhadap perubahan langkah serta mengurangi hambatan termal di dalam lubang thermowell.</p>
  <h4>Poin bahasan</h4><p>Model dinamik orde satu dengan konstanta waktu τ = R_th * C_th; pencapaian 63,2% (1τ), 95,0% (3τ), dan 99,3% (5τ); lonjakan besar τ akibat celah udara diam di antara probe dan dinding dalam thermowell; teknik kontak pegas tekan (spring-loaded) di dasar lubang dan penggunaan pasta/bushing konduktif termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu termal (τ) adalah waktu yang dibutuhkan sensor untuk mencapai 63,21% dari perubahan suhu langkah (step change) pada kondisi laju aliran fluida tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>T(t) = T_awal + (T_akhir - T_awal) * [1 - exp(-t / τ)]. Langkah percepatan respons: (1) gunakan probe spring-loaded agar ujung menyentuh dasar lubang; (2) isi celah tipis dengan pasta termal yang tahan suhu operasi; (3) pilih ujung thermowell stepped jika diizinkan oleh kekuatan mekanik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh thermowell dengan τ = 12 s terhadap lompatan suhu 50 °C ke 100 °C, sensor mencapai 63,21% (81,6 °C) dalam 12 s, 95,02% (97,5 °C) dalam 36 s (3τ), dan 99,33% (99,7 °C) dalam 60 s (5τ). Latihan: hitung berapa detik yang diperlukan agar galat dinamik turun di bawah 5% jika sensor tanpa thermowell memiliki τ = 3 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan model orde dua kompleks untuk lapisan ganda isolator tebal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori dinamik orde satu dari Buku 37 secara khusus pada rakitan thermowell suhu. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor pendek tanpa pegas di dalam thermowell panjang sehingga ujung pengindra menggantung di kantong udara dan melambatkan kontrol PID secara drastis.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Pipa Kecil, Radiasi Dinding, dan Isolasi Kepala Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Solusi pemasangan pada kondisi batas yang sulit seperti pipa berdiameter kecil atau gas bersuhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang orientasi pemasangan sensor pada pipa sempit serta meminimalkan bias radiasi dinding pada saluran gas.</p>
  <h4>Poin bahasan</h4><p>Pemasangan aksial berlawanan arah aliran pada siku pipa (elbow) untuk pipa DN25-DN50; alternatif pembesaran diameter pipa lokal (expander) untuk thermowell; pemasangan pelindung radiasi (radiation shield) pada saluran gas buang panas; insulasi pipa minimal 15-20 cm di sekitar pangkal thermowell untuk menekan stem effect.</p>
  <h4>Definisi &amp; notasi</h4><p>Radiation shield adalah selubung konsentris berlubang atau reflektif yang diletakkan di sekeliling ujung probe gas untuk memutus pertukaran panas radiasi langsung ke dinding pipa yang suhunya berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan instalasi pipa kecil: (1) masukkan sensor melawan arus di titik elbow agar seluruh elemen aktif tercelup; (2) bila tak ada elbow, gunakan kemiringan 45° atau probe permukaan terisolasi rapat sebagai opsi terakhir; (3) bungkus pangkal thermowell dengan insulasi termal pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa gas buang bersuhu 450 °C dengan dinding saluran tanpa insulasi bersuhu 220 °C, termokopel telanjang dapat membaca puluhan derajat lebih rendah akibat radiasi ke dinding. Penambahan insulasi eksternal dinding pipa dan radiation shield mendekatkan pembacaan ke suhu gas sejati. Latihan: gambarlah skema posisi pemasangan thermowell yang benar pada siku pipa DN40 vertikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran suhu gas supersonik atau efek pemulihan stagnasi aerodinamik (recovery factor).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis celup Bab 15A dan menutup aspek mekanik lapangan sebelum perhitungan ketidakpastian Bab 16. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan flens dan pangkal thermowell pipa uap telanjang tanpa insulasi saat musim dingin sehingga konduksi ke udara luar menarik turun pembacaan ujung.</p>
  </details>
  <details>
  <summary><h3>F. Arah Aliran, Pengurasan, dan Isolasi Keselamatan Saat Pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Prosedur pemasangan aman agar thermowell mudah diservis dan tidak menimbulkan jebakan kondensat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tata letak pemasangan sensor yang mencegah penumpukan kantong udara atau kondensat serta memenuhi prinsip keselamatan pelepasan instrumen.</p>
  <h4>Poin bahasan</h4><p>Pemasangan di bagian bawah pipa horizontal atau posisi miring untuk cairan agar ujung selalu tercelup (hindari puncak pipa bila berpotensi ada gelembung udara); penempatan posisi atas untuk uap guna menghindari jebakan kondensat; verifikasi tekanan nol dan lockout/tagout sebelum mencabut thermowell; pemeriksaan plug penutup dan segel ulir.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO (Lockout/Tagout) adalah prosedur isolasi energi mekanik, termal, dan tekanan sebelum teknisi melepaskan atau membuka komponen bertekanan untuk perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa pelepasan aman 4 langkah: (1) pastikan proses aman atau gunakan thermowell tertutup tanpa membuka batas tekanan; (2) dinginkan area kerja dan pakai APD tahan panas; (3) verifikasi tekanan pipa telah nol jika thermowell harus dilepas; (4) periksa keutuhan gasket atau pita ulir saat pemasangan ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran air pendingin yang terisi sebagian, memasang thermowell dari bagian atas membuat ujung probe kerap hanya menyentuh kantong udara di puncak pipa sehingga pembacaan tertinggal jauh dari suhu air sebenarnya. Memindahkan titik pasang ke sisi bawah-tengah (posisi jam 4 atau jam 8) memperbaiki pengukuran. Latihan: tentukan posisi jam yang tepat untuk memasang sensor pada pipa cairan berdebu sedimen.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur keselamatan kerja pabrik (PTW) atau regulasi bejana tekan setempat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan instalasi mekanik Bab 15 ke diagnostik lapangan Bab 17 dan keselamatan dasar Buku 37. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Mencoba melonggarkan thermowell langsung pada pipa uap bertekanan karena mengira yang diputar hanya baut pengunci probe sensor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Ketidakpastian Pengukuran Suhu Berdasarkan GUM</h2></summary>
<p><strong>Catatan:</strong> Penyusunan anggaran ketidakpastian lengkap untuk rantai pengukuran RTD dan termokopel sesuai kerangka JCGM 100:2008.</p>
  <details>
  <summary><h3>A. Identifikasi Seluruh Sumber Ketidakpastian Rantai Suhu</h3></summary>
  <p><strong>Catatan:</strong> Mengurai sumber galat dari elemen pengindra hingga tampilan akhir di sistem kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan seluruh komponen ketidakpastian Tipe A dan Tipe B dalam sistem pengukuran suhu kontak (RTD dan termokopel).</p>
  <h4>Poin bahasan</h4><p>Komponen elemen sensor (kelas toleransi IEC 60751 atau IEC 60584); efek pengkabelan dan ketidakseimbangan 3-kawat; pemanasan sendiri (self-heating); CJC dan ketidaksempurnaan kabel ekstensi pada termokopel; ketidakpastian transmitter/ADC serta drift suhu lingkungan; efek instalasi termal (stem effect dan radiasi); pengulangan pembacaan (Tipe A).</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran ketidakpastian (uncertainty budget) adalah tabel sistematis yang merinci setiap sumber galat, estimasi batas, distribusi probabilitas, pembagi, koefisien sensitivitas, dan kontribusi ketidakpastian baku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model pengukuran umum: t_hasil = t_baca + delta_t_sensor + delta_t_cjc + delta_t_tx + delta_t_inst + delta_t_rep. Langkah: susun diagram blok rantai pengukuran dari media proses sampai tampilan akhir agar tidak ada kontributor dominan yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran termokopel tipe K, sering kali kesalahan terbesar bukan berasal dari resolusi ADC (0,05 °C), melainkan dari toleransi kawat kelas 2 (±2,5 °C) dan akurasi CJC (±1,0 °C). Mengabaikan keduanya menghasilkan angka ketidakpastian yang terlalu optimistis. Latihan: daftarkan enam sumber ketidakpastian utama untuk pengukuran suhu tangki air dengan RTD Pt100 3-kawat.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan kerangka dasar JCGM 100:2008 tanpa mengulang teori statistik umum yang sudah dibahas di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menarik semua sumber galat dari Bab 3, 4, 5, 8, dan 15 menjadi satu anggaran terpadu pada Bab 16B-16C. Sumber: (JCGM 100:2008; IEC 60751:2022).</p>
  <h4>Kesalahan umum</h4><p>Hanya mencantumkan angka akurasi lembar data transmitter (misalnya ±0,1 °C) sebagai akurasi total sistem dan melupakan toleransi elemen sensornya sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Anggaran Ketidakpastian Lengkap RTD Pt100 Kelas A</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan langkah demi langkah ketidakpastian gabungan dan diperluas pada suhu 100 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran ketidakpastian baku (u_i), gabungan (u_c), dan diperluas (U, k = 2) untuk rantai ukur Pt100 Kelas A 4-kawat.</p>
  <h4>Poin bahasan</h4><p>Konversi toleransi IEC 60751 Kelas A pada 100 °C (±0,350 °C, distribusi persegi panjang, pembagi akar 3); kontribusi pemanasan sendiri (0,014 °C); akurasi dan drift transmitter (±0,10 °C, persegi panjang); ketidakpastian pengulangan Tipe A (misalnya 0,04 °C); penggabungan akar jumlah kuadrat (RSS).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian gabungan u_c = sqrt(sum(u_i^2)) untuk komponen tak berkorelasi dengan koefisien sensitivitas c_i = 1. Ketidakpastian diperluas U = k * u_c (dengan k = 2 untuk tingkat kepercayaan sekitar 95%).</p>
  <h4>Rumus &amp; prosedur</h4><p>u_i(rect) = a / sqrt(3); u_c = sqrt(u_sensor^2 + u_sh^2 + u_tx^2 + u_rep^2); U = 2 * u_c. Langkah: (1) pastikan semua komponen berada dalam satuan °C; (2) ubah tiap batas menjadi ketidakpastian baku; (3) kuadratkan dan jumlahkan; (4) kalikan akar jumlah dengan faktor cakupan k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 °C: u_sensor = 0,350 / 1,732 = 0,202 °C; u_tx = 0,100 / 1,732 = 0,058 °C; u_sh = 0,014 / 1,732 = 0,008 °C; u_rep = 0,040 °C. Maka u_c = sqrt(0,202^2 + 0,058^2 + 0,008^2 + 0,040^2) = 0,214 °C, sehingga U (k = 2) = ±0,43 °C (dibulatkan ke 2 angka penting). Latihan: hitung ulang nilai U apabila sensor diganti dengan Pt100 Kelas AA (±0,270 °C pada 100 °C).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan galat celup thermowell dapat diabaikan atau telah diatasi; bila tidak, wajib ditambahkan sebagai komponen tambahan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan toleransi dari Bab 3A dan self-heating Bab 5 untuk dibandingkan dengan anggaran termokopel pada Bab 16C. Sumber: (JCGM 100:2008; IEC 60751:2022).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh batas toleransi secara linear (0,35 + 0,10 + 0,04) atau sebaliknya langsung mengakar-kuadratkan batas mentah tanpa membaginya dengan akar 3 terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Contoh Anggaran Ketidakpastian Lengkap Termokopel Tipe K</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dominasi toleransi paduan dan CJC dalam anggaran termokopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran ketidakpastian termokopel tipe K Kelas 2 pada suhu 200 °C dan mengidentifikasi komponen penyumbang terbesar.</p>
  <h4>Poin bahasan</h4><p>Toleransi kawat IEC 60584-1 Kelas 2 (±2,5 °C pada 200 °C, persegi panjang); kesalahan CJC terminal (±0,8 °C, persegi panjang); kabel ekstensi (±1,5 °C, persegi panjang); pembacaan transmitter (±0,3 °C, persegi panjang); perhitungan kontribusi varians persentase tiap komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi varians komponen ke-i dinyatakan sebagai (u_i^2 / u_c^2) * 100% untuk memandu di mana upaya perbaikan biaya akan memberikan dampak paling besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>u_c = sqrt(u_tc^2 + u_cjc^2 + u_ext^2 + u_tx^2); %kontribusi_i = (u_i^2 / u_c^2) * 100%. Langkah: hitung tiap u_i, evaluasi u_c, dan tentukan dua komponen penyumbang varians terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 200 °C: u_tc = 2,5/1,732 = 1,443 °C; u_ext = 1,5/1,732 = 0,866 °C; u_cjc = 0,8/1,732 = 0,462 °C; u_tx = 0,3/1,732 = 0,173 °C. Hasilnya u_c = 1,754 °C dan U (k = 2) = ±3,5 °C. Kontribusi kawat sensor mencapai 67,7% dan kabel ekstensi 24,4%! Latihan: hitung ulang U apabila sensor dinaikkan ke Kelas 1 (±1,5 °C) dan transmitter dipasang di kepala (menghilangkan kabel ekstensi).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan komponen degradasi/drift jangka panjang akibat atmosfer pereduksi atau kontaminasi.</p>
  <h4>Keterkaitan</h4><p>Menegaskan dampak praktis pemilihan kelas toleransi Bab 7-8 dibandingkan hasil RTD pada Bab 16B. Sumber: (JCGM 100:2008; IEC 60584-1:2013).</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan anggaran besar untuk membeli modul ADC 24-bit presisi tinggi padahal lebih dari 90% ketidakpastian berasal dari kawat sensor dan kabel ekstensi.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Drift Lingkungan, Kalibrasi, dan Ketidakpastian Termowell</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan komponen lapangan yang kerap tidak muncul di lembar data pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketidakpastian kondisi laboratorium ideal terhadap ketidakpastian operasional lapangan yang menyertakan suhu ambien transmitter dan galat instalasi.</p>
  <h4>Poin bahasan</h4><p>Koefisien suhu lingkungan transmitter (misalnya ±0,01%/°C dari span); drift stabilitas tahunan; ketidakpastian galat celup thermowell apabila panjang celup terbatas; perbedaan kondisi kalibrasi kering (dry-block) terhadap cairan aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian lapangan (in-use uncertainty) adalah ketidakpastian total yang telah mempertimbangkan perubahan suhu ambien panel, penuaan sensor sejak kalibrasi terakhir, serta bias perpindahan panas proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>delta_tx_amb = koef_suhu_tx * span * |T_amb - T_ref|. Langkah: tambahkan komponen delta_tx_amb ke anggaran apabila panel kontrol dipasang di luar ruangan yang suhunya jauh menyimpang dari 23 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah transmitter ber-span 0-400 °C dengan koefisien suhu ambien 0,01%/°C span akan mengalami tambahan bias hingga 0,04 °C per °C perubahan suhu ruang. Pada ruang panas 48 °C (+25 °C dari 23 °C), biasnya mencapai ±1,0 °C. Latihan: evaluasi komponen mana yang paling dominan saat suhu ruang panel berfluktuasi musiman ±15 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian validasi ruang lingkungan suhu ekstrem atau akreditasi kalibrasi (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anggaran statik Bab 16B-16C ke realitas operasi lapangan pada Bab 17. Sumber: (JCGM 100:2008; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan bias sistematik instalasi thermowell (-4 °C akibat celup pendek) sebagai ketidakpastian acak simetris tanpa memperbaiki pemasangannya.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan Hasil Pengukuran Suhu dan Aturan Pembulatan</h3></summary>
  <p><strong>Catatan:</strong> Standar komunikasi teknis agar angka ketidakpastian tidak menimbulkan klaim presisi palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaporkan nilai suhu akhir beserta ketidakpastian diperluas U, faktor cakupan k, dan satuan ITS-90 secara baku.</p>
  <h4>Poin bahasan</h4><p>Aturan pembulatan ketidakpastian diperluas menjadi maksimal dua angka penting; penyelarasan jumlah desimal nilai suhu terukur dengan desimal U; kewajiban mencantumkan faktor cakupan k dan tingkat kepercayaan; kejelasan perbedaan antara resolusi layar (0,01 °C) dengan ketidakpastian sejati (±0,43 °C).</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan lengkap hasil pengukuran mencantumkan nilai terbaik, tanda ±, ketidakpastian diperluas U, satuan (°C atau K), basis skala bila relevan (t90), dan nilai faktor cakupan k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format pelaporan baku: t = (nilai ± U) °C (k = 2, tingkat kepercayaan sekitar 95%). Contoh salah: 100,2341 °C ± 0,43 °C. Contoh benar: (100,23 ± 0,43) °C atau (100,2 ± 0,4) °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari anggaran RTD Pt100 pada Bab 16B (U = 0,428 °C), laporan dibulatkan ke atas menjadi U = 0,43 °C. Bila nilai rata-rata bacaan adalah 100,187 °C, laporan resminya menjadi t = (100,19 ± 0,43) °C (k = 2, tingkat kepercayaan sekitar 95%). Latihan: perbaiki penulisan laporan termokopel 203,4567 °C dengan U = 3,508 °C menjadi format baku.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan keputusan kesesuaian (guard banding) dalam sertifikasi laboratorium ILAC-G8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan menjadi prasyarat spesifikasi pemilihan pada Bab 18. Sumber: (JCGM 100:2008; Preston-Thomas, 1990).</p>
  <h4>Kesalahan umum</h4><p>Menampilkan empat angka di belakang koma pada HMI lalu meyakini sistem memiliki akurasi 0,0001 °C padahal ketidakpastian diperluasnya ±0,5 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Diagnostik, Pemeliharaan, dan Verifikasi Lapangan Sensor Suhu</h2></summary>
<p><strong>Catatan:</strong> Langkah sistematis melacak gejala gangguan, menguji integritas elemen di lapangan, serta menyusun jadwal verifikasi ulang.</p>
  <details>
  <summary><h3>A. Pohon Diagnostik Gejala Pembacaan Abnormal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan gangguan elemen sensor, kabel, CJC, atau gangguan proses aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan urutan eliminasi logis untuk menemukan akar masalah ketika pembacaan suhu melonjak, membeku (flatline), atau mengalami offset konstan.</p>
  <h4>Poin bahasan</h4><p>Gejala membaca -200 °C atau 999 °C (open circuit/burnout); gejala membaca konstan tidak bergerak (sinyal beku, short circuit, atau modul hang); gejala melompat tajam periodik (ground loop atau derau VFD); gejala offset tetap (salah tipe sensor, salah konfigurasi kawat, atau CJC rusak).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik diferensial adalah prosedur pengujian bertahap dengan memisahkan elemen sensor dari kabel dan transmitter untuk mengisolasi lokasi kesalahan secara pasti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan 4 langkah isolasi: (1) periksa konsistensi suhu fisik terhadap bacaan pembanding; (2) lepaskan kabel di terminal transmitter dan ukur langsung elemen (R dalam Ω untuk RTD/NTC, mV untuk termokopel); (3) simulasikan sinyal referensi di terminal transmitter; (4) bandingkan nilai transmitter terhadap layar PLC/HMI.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika layar membaca 18 °C lebih tinggi secara konstan sepanjang rentang suhu pada sistem termokopel tipe K, periksa segera apakah kabel ekstensi terbalik polaritas atau apakah modul dikonfigurasi ke tipe J. Latihan: susun dua pemeriksaan pertama ketika pembacaan RTD Pt100 di HMI tiba-tiba menunjukkan 0,0 °C di ruangan bersuhu 28 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan komponen internal PCB transmitter.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pengetahuan mode gagal dari Bab 4, 6, 8, 9, dan 10 menjadi prosedur lapangan terpadu. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti elemen sensor yang mahal tanpa memeriksa apakah gangguan sebenarnya berasal dari terminal longgar atau konfigurasi tipe sensor yang keliru di transmitter.</p>
  </details>
  <details>
  <summary><h3>B. Uji Resistansi dan Isolasi RTD/NTC dengan Multimeter</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan elektrik cepat untuk menilai kesehatan elemen sebelum dibongkar penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji kontinuitas, kesamaan resistansi kawat, dan uji resistansi isolasi pada sensor RTD dan thermistor secara aman.</p>
  <h4>Poin bahasan</h4><p>Urutan pengukuran multimeter antara terminal warna sama (loop pendek ~0-2 Ω) dan beda warna (bandingkan ke tabel R-T); verifikasi cepat resistansi isolasi lapangan (merujuk ambang dan teori higroskopisitas MgO pada Bab 3C); prosedur pelepasan transmitter sebelum uji megger agar komponen elektronik tidak rusak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian resistansi isolasi lapangan (R_ins) adalah verifikasi hambatan antara konduktor internal dan selubung luar untuk memastikan sensor masih memenuhi batas kelayakan Bab 3C sebelum dihubungkan kembali ke loop kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan interpretasi RTD 3-kawat: ukur R_{merah-merah} (harus kecil dan simetris) dan R_{merah-putih} (harus sesuai R(t_amb) + R_kabel). Konfirmasi R_ins terhadap selubung menggunakan tegangan uji rendah (&lt;=100 V DC untuk elemen pasif terlepas dari transmitter).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada RTD Pt100 yang terendam lembap, pengukuran resistansi elemen pada suhu ruang terlihat normal (~109 Ω), tetapi resistansi isolasi ke selubung anjlok menjadi 20 kΩ akibat air masuk. Hal ini menimbulkan jalur bocor yang mengacaukan pembacaan transmitter. Latihan: hitung perkiraan resistansi Pt100 pada suhu ruang 25 °C (menggunakan pendekatan linear) untuk verifikasi cepat multimeter.</p>
  <h4>Batas Cakupan</h4><p>Uji multimeter tidak menggantikan kalibrasi akurasi terhadap standar suhu referensi.</p>
  <h4>Keterkaitan</h4><p>Merujuk standar isolasi MgO Bab 3C, konfigurasi kabel Bab 4, dan kegagalan isolasi Bab 14D. Sumber: (IEC 60751:2022; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji isolasi 500 V ketika transmitter masih tersambung sehingga merusak sirkuit input elektronik secara permanen.</p>
  </details>
  <details>
  <summary><h3>C. Uji Integritas dan Polaritas Termokopel di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Deteksi sambungan putus, polaritas terbalik, serta degradasi lokal pada jalur termokopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kesehatan termokopel menggunakan pengukuran resistansi loop, tegangan milivolt terhadap suhu ambien, dan uji pemanasan lokal.</p>
  <h4>Poin bahasan</h4><p>Pengukuran mV keluaran dan perbandingan dengan tabel ITS-90 pada selisih t_ujung - t_terminal; uji respons arah naik saat ujung dipanaskan tangan atau heat gun (arah turun menandakan polaritas terbalik); tanda-tanda degradasi sambungan bila tegangan melonjak tak menentu saat kabel digoyang ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji polaritas adalah pemeriksaan arah perubahan tegangan mV atau pembacaan layar ketika suhu sambungan ukur dinaikkan di atas suhu terminal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan uji cepat: jika memanaskan ujung probe menyebabkan pembacaan turun menjauh dari suhu ruang, terdapat tepat satu pasangan polaritas terbalik (biasanya di terminal ekstensi atau konektor). Jika suhu ruang terbaca wajar namun naik-turun aneh saat dipanaskan, curigai pembalikan ganda (double reversal).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah termokopel tipe K menunjukkan 25 °C saat dingin, tetapi ketika dimasukkan ke bak air panas 80 °C justru terbaca -30 °C. Ini indikasi klasik kabel kompensasi terpasang terbalik di kotak sambungan. Latihan: jelaskan mengapa resistansi loop yang normal tidak menjamin kawat termokopel bebas dari ketidakseragaman (inhomogeneity).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan ketidakseragaman profil termoelektrik menggunakan pemanas geser laboratorium (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Memakai konsep efek Seebeck dan CJC Bab 7-8 serta batas degradasi Bab 9. Sumber: (IEC 60584-1:2013; Burns et al., 1993).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ohmmeter dengan membiarkan sambungan ukur tetap panas sehingga tegangan Seebeck mengganggu hasil ukur resistansi kawat.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Fungsi dengan Dry-Block Calibrator dan Simulator</h3></summary>
  <p><strong>Catatan:</strong> Pengecekan rutin akurasi ujung-ke-ujung tanpa memindahkan sensor ke laboratorium kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran simulator elektrik (verifikasi transmitter/loop) terhadap dry-block calibrator (verifikasi elemen sensor sekaligus sistem).</p>
  <h4>Poin bahasan</h4><p>Penggunaan calibrator resistansi/mV untuk menguji linearitas transmitter 0%, 50%, 100% span; keterbatasan simulator karena tidak menguji kerusakan fisik elemen atau drift termoelektrik; penggunaan dry-block calibrator portabel dengan insert berlubang pas dan kedalaman celup memadai; pencatatan hasil sebagai data verifikasi (bukan sertifikat terakreditasi kecuali memenuhi syarat).</p>
  <h4>Definisi &amp; notasi</h4><p>Dry-block calibrator adalah pemanas/pendingin blok logam terkendali yang menyediakan ruang referensi portabel untuk memeriksa respons sensor suhu secara langsung di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek 3 titik: (1) uji titik terendah, tengah, dan atas rentang operasi; (2) tunggu stabilitas termal di tiap titik (biasanya 10-15 menit untuk probe dalam blok); (3) catat selisih As-Found; (4) bandingkan terhadap batas penerimaan (tolerance band).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sensor Pt100 diuji di dry-block pada 100,0 °C dan terbaca 100,2 °C (selisih +0,2 °C, berada di dalam batas penerimaan proses ±0,5 °C). Data dicatat untuk memantau tren drift dari tahun ke tahun. Latihan: jelaskan mengapa sensor pendek berukuran 4 cm tidak dapat diverifikasi secara akurat menggunakan dry-block berlubang dalam tanpa koreksi referensi eksternal.</p>
  <h4>Batas Cakupan</h4><p>Prosedur kalibrasi terakreditasi ISO/IEC 17025, bath cair presisi, dan analisis ketertelusuran primer dibahas rinci di Buku 48.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil anggaran ketidakpastian Bab 16 ke praktik pemeliharaan berkelanjutan. Sumber: (JCGM 100:2008; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Mencabut probe dari dry-block sebelum stabilitas termal tercapai dan menyimpulkan sensor mengalami error lambat.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal Verifikasi, Analisis Tren Drift, dan Pencatatan Riwayat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pemeliharaan dari reaktif menjadi preventif berbasis data historis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun interval verifikasi ulang sensor suhu berdasarkan kekritisan proses, suhu operasi, dan riwayat pergeseran (drift).</p>
  <h4>Poin bahasan</h4><p>Pengelompokan sensor kritis (keselamatan/kualitas produk) vs non-kritis (indikasi lokal); pencatatan nilai As-Found dan As-Left tiap periode; penyesuaian interval (perpendek jika drift mendekati batas, perpanjang secara terkendali jika stabil); syarat penggantian otomatis pada termokopel suhu ekstrem yang sudah melewati umur pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval verifikasi berbasis risiko adalah jangka waktu antar-pemeriksaan yang ditetapkan dengan mempertimbangkan laju drift historis, kerasnya lingkungan proses, dan dampak kegagalan pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi interval: jika |As_Found - Referensi| &gt; 70% batas penerimaan secara berulang, perpendek interval sebesar setengahnya atau rencanakan penggantian sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>RTD Pt100 di ruang pendingin stabil (2-8 °C) mungkin cukup diverifikasi setahun sekali, sementara termokopel tipe K di tungku perlakuan panas 1.000 °C sebaiknya diperiksa atau diganti tiap 3-6 bulan untuk mencegah bias produk akibat drift negatif. Latihan: rancang kolom tabel riwayat pemeliharaan minimal untuk 1 sensor suhu kritis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen mutu pabrik ISO 9001 atau audit regulasi penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan mengarahkan pembaca menuju metodologi pemilihan sensor sistematis pada Bab 18. Sumber: (Bentley, 2005; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan satu jadwal seragam 12 bulan untuk seluruh sensor pabrik tanpa membedakan sensor ruang ber-AC dan sensor tungku peleburan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Metodologi Pemilihan Sensor Suhu Secara Sistematis</h2></summary>
<p><strong>Catatan:</strong> Kerangka kerja terstruktur dari spesifikasi proses hingga keputusan akhir RTD, termokopel, thermistor, atau pirometer IR.</p>
  <details>
  <summary><h3>A. Analisis Kebutuhan Proses: Rentang, Akurasi, dan Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Langkah pertama mencegah spesifikasi berlebihan (over-engineering) maupun salah pilih teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan persyaratan proses termal ke dalam daftar parameter kuantitatif terukur untuk penyaringan awal kandidat sensor.</p>
  <h4>Poin bahasan</h4><p>Rentang suhu normal serta suhu puncak darurat (over-temperature); target ketidakpastian total lapangan (bukan hanya akurasi elemen); kecepatan respons dinamik yang diminta (konstanta waktu τ); media ukur (cairan, gas, uap, padatan bergerak) dan keberadaan korosi/getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang operasi normal adalah batas suhu kerja harian proses, sedangkan suhu puncak abnormal adalah suhu tertinggi yang masih mungkin dialami sensor tanpa mengalami kerusakan permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar kebutuhan wajib 6 poin: (1) T_min, T_max, dan T_darurat (°C); (2) ketidakpastian maksimum U_target (°C); (3) batas τ maksimum (s); (4) media dan tekanan/aliran; (5) jarak ke PLC/DAQ (m); (6) kendala keselamatan/area berbahaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada reaktor batch kimia 40-120 °C (uap pembersih sesekali 150 °C) dengan target U &lt;= ±0,5 °C, termokopel tipe K langsung tersingkir karena toleransi dasarnya terlalu lebar, sementara RTD Pt100 Kelas A langsung lolos saringan awal. Latihan: tuliskan 6 parameter kebutuhan wajib untuk pemantauan suhu oli transmisi mesin diesel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan dokumen tender pengadaan formal (RFQ) secara hukum.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh parameter dari Bab 1 hingga Bab 16 menjadi pintu masuk keputusan Bab 18B-18E. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan suhu operasi normal saja tanpa mencantumkan suhu sterilisasi uap (CIP/SIP) sehingga sensor epoksi langsung rusak pada siklus pembersihan pertama.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Keputusan Multi-Kriteria: RTD vs Termokopel vs NTC vs IR</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan terstruktur empat teknologi utama pada kriteria teknis dan biaya total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dan menghitung skor matriks keputusan berbobot untuk memilih teknologi sensor suhu paling tepat pada skenario industri nyata.</p>
  <h4>Poin bahasan</h4><p>Pembobotan kriteria berdasarkan prioritas aplikasi (akurasi, rentang suhu, stabilitas, respons, ketahanan getaran, biaya sistem); perbandingan skor RTD (unggul akurasi/stabilitas -200 hingga 600 °C), termokopel (unggul suhu tinggi/getaran/biaya probe), NTC (unggul sensitivitas/biaya di rentang sempit), dan IR (unggul non-kontak/bergerak).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan berbobot menghitung skor total S = sum(w_i * s_i), dengan jumlah bobot sum(w_i) = 100% dan skala penilaian s_i (misalnya 1 sampai 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_kandidat = sum_{i=1}^{n} (w_i * s_{i,kandidat}). Langkah: (1) tetapkan bobot w_i sebelum memberi nilai agar tidak bias; (2) eliminasi kandidat yang melanggar syarat mutlak (hard constraint); (3) hitung skor total kandidat tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemantauan saluran udara buang tungku 850 °C bergetar, termokopel tipe K atau N mendapat nilai tertinggi karena memenuhi hard constraint suhu dan ketahanan mekanik, sementara NTC dan sebagian RTD standar gugur pada batas suhu atas. Latihan: beri bobot untuk aplikasi ruang pendingin vaksin (2-8 °C) dan hitung perbandingan skor Pt100 vs tipe K.</p>
  <h4>Batas Cakupan</h4><p>Nilai bobot bersifat kontekstual per proyek dan tidak boleh dianggap satu angka tetap untuk semua industri.</p>
  <h4>Keterkaitan</h4><p>Menyaring pilihan sebelum merinci spesifikasi mekanik dan pengkabelan pada Bab 18C. Sumber: (Fraden, 2016; Bentley, 2005).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan harga beli elemen sensor saja ke kolom biaya tanpa menghitung biaya transmitter, kabel ekstensi, kalibrasi, dan penggantian akibat drift.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Total Biaya Kepemilikan (TCO) dan Ketersediaan Suku Cadang</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sensor berharga awal murah terkadang menjadi pilihan paling mahal dalam lima tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan Total Cost of Ownership (TCO) yang mencakup harga pengadaan, instalasi kabel, pemeliharaan, kalibrasi, dan risiko downtime.</p>
  <h4>Poin bahasan</h4><p>Biaya kabel ekstensi paduan vs kabel tembaga dengan transmitter kepala; biaya suku cadang lintas merek (standarisasi IEC 60751 memudahkan substitusi); kerugian produksi akibat drift sensor atau patahnya thermowell; efisiensi inventaris gudang dengan membatasi variasi tipe sensor dalam satu pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>TCO (Total Cost of Ownership) adalah akumulasi seluruh biaya langsung dan tidak langsung selama masa pakai sensor dari pengadaan hingga pembuangan/penggantian.</p>
  <h4>Rumus &amp; prosedur</h4><p>TCO = C_beli + C_kabel_tx + C_instalasi + (N_th * C_kalibrasi_ganti) + C_risiko_downtime. Bandingkan dua opsi pada horizon waktu sama (misalnya 5 tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan kabel ekstensi termokopel khusus sepanjang 100 m ditambah penggantian rutin akibat oksidasi dapat membuat TCO lebih tinggi dibandingkan satu unit RTD Pt100 dengan transmitter 4-20 mA yang hanya butuh kabel tembaga biasa dan stabil selama bertahun-tahun. Latihan: sebutkan tiga faktor non-harga yang harus dipertimbangkan saat memilih antara sensor lokal dan sensor impor bersertifikat.</p>
  <h4>Batas Cakupan</h4><p>Hanya bersifat analisis rekayasa komparatif; bukan analisis finansial akuntansi arus kas terdiskonto penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi matriks teknis Bab 18B dan mengarahkan ke penulisan spesifikasi akhir Bab 18D. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menambah lima jenis sensor berbeda di satu lini produksi sehingga menyulitkan stok suku cadang dan membingungkan teknisi saat penggantian darurat.</p>
  </details>
  <details>
  <summary><h3>D. Membaca dan Memverifikasi Lembar Data (Datasheet) Sensor Suhu</h3></summary>
  <p><strong>Catatan:</strong> Mengenali klaim spesifikasi yang ambigu pada dokumen pabrikan sebelum melakukan pemesanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak spesifikasi kritis dari lembar data sensor suhu dan mengenali detail tersembunyi seperti kondisi uji atau definisi akurasi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan lintas keluarga sensor (RTD, termokopel, NTC, dan pirometer IR) terhadap standar rujukan masing-masing; verifikasi rentang suhu ambien maksimum kepala/kabel/transmitter dan optik IR; kesesuaian kode proteksi IP (IP65/IP67); kecocokan panjang celup, diameter, dan sertifikat material thermowell.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi acuan spesifikasi adalah parameter standar (seperti suhu ruang 23 °C, aliran cairan tertentu, atau eksitasi arus kecil) di mana klaim akurasi lembar data dijamin oleh pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar verifikasi datasheet 5 butir: (1) pastikan standar IEC/kelas toleransi tertulis eksplisit; (2) periksa arus eksitasi maksimum/disipasi; (3) periksa suhu batas kabel dan konektor; (4) pastikan tipe sambungan mekanik dan kode IP sesuai lingkungan; (5) cek dokumen/sertifikat uji yang disertakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lembar data menulis akurasi sensor ±0,1 °C, tetapi catatan kaki kecil menyatakan angka tersebut hanya berlaku pada 0 °C untuk elemen saja (tanpa transmitter dan kabel). Pada suhu 250 °C dengan transmitter terpasang, akurasi sejatinya bisa melampaui ±0,6 °C. Latihan: identifikasi dua informasi penting yang sering hilang dalam katalog penjual umum sensor termokopel.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan akurasi elemen terhadap rakitan khusus RTD dirujuk langsung ke Bab 3F tanpa diulang. Tidak membahas standar pengujian EMC/EMI atau sertifikasi area berbahaya ATEX/IECEx secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan tahapan seleksi Bab 18A-18C sebelum penyusunan dokumen pesanan pada Bab 18E. Sumber: (IEC 60751:2022; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca judul produk atau baris pertama tabel spesifikasi tanpa membaca catatan kaki batas suhu kabel dan kurva derating.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Desain Umum dalam Spesifikasi Sistem Suhu</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman jebakan paling mahal yang perlu dicegah sebelum gambar rekayasa dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit rancangan sistem pengukuran suhu terhadap daftar periksa kesalahan umum sebelum pengadaan dan instalasi fisik.</p>
  <h4>Poin bahasan</h4><p>Mencampur kode warna ANSI dan IEC; membiarkan probe terpasang terlalu pendek; mengabaikan suhu ambien transmitter di atas pipa panas; melupakan proteksi burnout upscale untuk pemanas; menggunakan kabel 2-kawat untuk Pt100 jarak jauh; menyetel emisivitas IR default untuk logam mengilap.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit desain pra-pengadaan (design review) adalah pemeriksaan terstruktur seluruh gambar dan spesifikasi instrumen guna menemukan potensi kesalahan integrasi sebelum biaya instalasi dikeluarkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa audit cepat 6 poin: (1) kecocokan tipe dan warna kabel; (2) jumlah kawat dan panjang kabel; (3) batas suhu ambien elektronik; (4) kedalaman celup dan wake frequency; (5) arah fail-safe burnout; (6) ketidakpastian total lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu proyek oven industri, perubahan kecil saat audit desain yang mengganti kabel 2-kawat menjadi 3-kawat dan memindahkan transmitter menjauh dari atas cerobong berhasil mencegah bias &gt;5 °C dan kerusakan elektronik dini. Latihan: periksa skenario instalasi boiler uap fiktif dan temukan tiga celah desain yang berpotensi memicu kesalahan pengukuran.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan tinjauan keselamatan proses formal (HAZOP).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan langsung diterapkan secara utuh pada lima studi kasus terpadu di Bab 19. Sumber: (Doebelin, 2003; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Melakukan perubahan merek atau tipe sensor di tahap konstruksi tanpa memperbarui konfigurasi input PLC maupun evaluasi kedalaman thermowell.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu Pengukuran Suhu Industri</h2></summary>
<p><strong>Catatan:</strong> Penerapan utuh seluruh konsep buku pada lima skenario nyata lintas disiplin beserta daftar periksa serah terima lapangan.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Pemantauan Suhu Ruang Pendingin dan Rantai Dingin</h3></summary>
  <p><strong>Catatan:</strong> Prioritas akurasi tinggi, kestabilan jangka panjang, dan pengaruh kelembapan/kondensasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sistem pengukuran suhu (2-8 °C) untuk ruang penyimpanan farmasi/pangan lengkap dengan pemilihan sensor, pemasangan, dan ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Pilihan RTD Pt100 Kelas A 4-kawat atau Pt1000 terkalibrasi; pencegahan pengaruh kondensasi dengan proteksi IP65/IP67 dan kabel tahan lembap; penempatan jauh dari hembusan langsung evaporator atau pintu masuk; perhitungan pemanasan sendiri dan anggaran ketidakpastian U &lt;= ±0,3-0,4 °C; pemantauan RH tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai dingin (cold chain) adalah sistem penyimpanan dan distribusi bersuhu terkendali yang menuntut ketertelusuran dan alarm suhu ketat untuk menjaga mutu produk sensitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: (1) pastikan sensor tahan siklus defrost; (2) perhitungkan jeda respons termal agar alarm pintu terbuka singkat tidak memicu alarm palsu terus-menerus (sering dipakai blok buffer termal bila diizinkan); (3) hitung u_c dan U (k = 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ruang 2-8 °C, RTD Pt100 Kelas A (toleransi pada 5 °C sekitar ±0,16 °C) dalam selubung baja tahan karat IP67 dengan transmitter terkalibrasi memberikan ketidakpastian diperluas di bawah ±0,30 °C dan stabilitas bertahun-tahun. Latihan: tentukan posisi terbaik pemasangan dua sensor suhu di dalam ruang pendingin berukuran 4 x 6 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup persyaratan pemetaan termal kualifikasi penuh gudang farmasi (GDP/WHO).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2, 3, 4, 14, dan 16 dalam aplikasi suhu rendah. Sumber: (IEC 60751:2022; JCGM 100:2008).</p>
  <h4>Kesalahan umum</h4><p>Menempelkan sensor langsung di dekat kisi keluaran udara dingin evaporator sehingga layar terbaca terlalu dingin dibanding suhu rata-rata rak produk.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Pengendalian Suhu Boiler dan Pipa Uap Bertekanan</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan antara kekuatan mekanik thermowell, kecepatan respons, dan akurasi kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sensor, thermowell, serta konfigurasi transmitter untuk pengukuran uap panas 250 °C pada pipa bertekanan dan berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Pilihan RTD Pt100 tahan getaran (wire-wound keramik atau mineral-insulated) atau termokopel tipe K/N; thermowell bar-stock tapered dengan sambungan flange; kebutuhan perhitungan wake frequency; pemasangan leher perpanjangan (extension neck) untuk melindungi transmitter kepala dari panas konduksi; arah fail-safe upscale burnout.</p>
  <h4>Definisi &amp; notasi</h4><p>Extension neck (nipple-union-nipple) adalah perpanjangan batang antara thermowell dan kepala sambungan untuk menurunkan suhu ambien di sekitar terminal dan modul elektronik transmitter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan desain: (1) pastikan batas tekanan-suhu flange sesuai rating pipa; (2) verifikasi batas celup dan kecepatan aliran; (3) pastikan suhu kepala transmitter tetap di bawah 85 °C; (4) verifikasi konfigurasi upscale burnout pada loop kendali boiler.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu uap 250 °C, RTD Pt100 Kelas A memiliki toleransi IEC 60751 ±0,650 °C (jauh lebih rapat dari termokopel tipe K Kelas 2 ±2,5 °C), sehingga dipilih Pt100 mineral-insulated 4-kawat dengan probe spring-loaded di dalam thermowell tapered. Latihan: sebutkan dua konsekuensi bila sensor pada boiler uap ini dipasang tanpa pegas tekan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perhitungan kode pipa ASME B31.1 atau sistem proteksi interlock burner.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3, 6, 10D, dan 15 secara bersamaan pada sistem proses energi. Sumber: (IEC 60751:2022; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel PVC standar untuk sambungan dekat thermowell 250 °C sehingga isolasi kabel meleleh dan memicu hubung singkat.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Tungku Perlakuan Panas Suhu Tinggi (1.000 °C)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi keterbatasan RTD dan mengelola drift serta perlindungan selubung termokopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sistem pengukuran suhu tungku 950-1.150 °C dengan pemilihan tipe termokopel, selubung pelindung, dan strategi pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>Pemilihan termokopel tipe N (lebih tahan drift dan oksidasi dibanding tipe K) atau tipe S/R untuk presisi/suhu lebih tinggi; selubung pelindung keramik/Inconel sesuai atmosfer tungku; kabel kompensasi IEC 60584-3 dengan jalur terpisah dari elemen pemanas induksi; jadwal penggantian dan verifikasi berkala akibat penuaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Atmosfer tungku (oksidasi, reduksi, atau vakum) menentukan jenis selubung pelindung dan laju degradasi termoelektrik pada suhu di atas 800 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perawatan: (1) pastikan tipe kabel kompensasi sesuai jenis termokopel; (2) pantau perbandingan dua sensor (utama dan pembanding keamanan) untuk mendeteksi drift dini; (3) terapkan upscale burnout agar elemen pemanas mati saat kawat putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tungku perlakuan panas baja pada 1.050 °C berpindah dari tipe K selubung standar ke tipe N selubung Inconel 600 dengan jadwal inspeksi kuartalan. Langkah ini menekan drift tahunan dan memperpanjang umur pakai sensor. Latihan: jelaskan mengapa RTD Pt100 tidak boleh digunakan pada tungku 1.050 °C meskipun akurasinya unggul di suhu rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol pembakaran multi-zona atau desain refraktori dinding tungku.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh materi termokopel Bab 7, 8, 9, dan 10 pada lingkungan ekstrem. Sumber: (IEC 60584-1:2013; Burns et al., 1993).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan termokopel baru ke kedalaman berbeda dari sensor lama yang sudah menua di zona inhomogen sehingga muncul lonjakan pembacaan tak terduga.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Pemantauan Suhu Paket Baterai Kendaraan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Kompromi biaya, ruang sempit, kecepatan respons, dan isolasi listrik pada volume produksi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan merancang pemasangan thermistor NTC pada permukaan sel baterai lithium-ion dengan mempertimbangkan akurasi, isolasi, dan pengkondisian sinyal.</p>
  <h4>Poin bahasan</h4><p>Rentang operasi -20 hingga +70 °C; pilihan NTC 10 kΩ presisi dengan pembagi tegangan ratiometrik; linearisasi LUT atau Steinhart-Hart pada BMS (Battery Management System); kontak termal rapat dengan pasta/pad konduktif dan isolasi dielektrik tinggi; perlindungan terhadap derau switching inverter.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal runaway adalah kondisi kegagalan berantai kenaikan suhu eksponensial pada sel baterai yang menuntut deteksi dini dan respons sensor yang cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan cepat: (1) pastikan R_ref ≈ R_25 (10 kΩ) untuk sensitivitas optimal di suhu operasi; (2) periksa resolusi ADC BMS di suhu batas atas 60-70 °C; (3) batasi daya self-heating di bawah 0,05 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu modul baterai dilengkapi beberapa sensor NTC berdinding tipis terisolasi di titik terpanas (dekat tab arus tinggi) dan titik terdingin untuk memetakan gradien suhu modul secara real-time dengan biaya satuan minimal. Latihan: hitung perbandingan daya disipasi NTC pada suhu 25 °C (10 kΩ) menggunakan catu 3,3 V vs 5,0 V pada pembagi tegangan dengan R_ref = 10 kΩ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma estimasi SOC/SOH atau desain pemadam api paket baterai.</p>
  <h4>Keterkaitan</h4><p>Menerapkan materi thermistor Bab 11 dan teknik antarmuka digital Bab 12 secara langsung. Sumber: (Steinhart &amp; Hart, 1968; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor hanya pada satu sisi modul jauh dari sambungan terminal sel sehingga lonjakan panas lokal akibat baut kendor tidak terdeteksi tepat waktu.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus 5: Pemantauan Suhu Rol Baja Panas Bergerak</h3></summary>
  <p><strong>Catatan:</strong> Aplikasi klasik pirometer inframerah untuk objek berkecepatan tinggi dengan tantangan emisivitas dan debu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pemasangan pirometer inframerah pada lintasan baja panas bergerak lengkap dengan pemilihan pita spektral, rasio D:S, dan perlindungan lensa.</p>
  <h4>Poin bahasan</h4><p>Pemilihan pirometer pita pendek (1-2,5 µm) atau dua warna untuk mengurangi sensitivitas terhadap perubahan emisivitas oksida logam; perhitungan jarak aman dan ukuran spot terhadap lebar rol; pemasangan jaket pendingin air dan air purge bertekanan untuk menahan panas radiasi dan debu skala besi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaket pendingin air (water-cooled jacket) adalah rumah pelindung bersirkulasi air yang menjaga suhu kerja internal detektor pirometer tetap aman meskipun berada dekat permukaan logam membara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan optik: S = D / (D:S) &lt;= 0,6 * lebar_rol_minimum. Pastikan bidang pandang bebas dari uap semprotan pendingin atau gunakan pirometer rasio apabila halangan debu/uap sulit dihilangkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini pengerolan baja bersuhu 850-1.000 °C selebar 200 mm, pemasangan pirometer rasio dari jarak 1,5 m (D:S = 50:1 menghasilkan spot 30 mm) dengan jaket pendingin dan air purge menjaga stabilitas pembacaan walaupun kerak oksida melintas secara acak. Latihan: hitung diameter spot jika rasio pirometer hanya 15:1 dari jarak 1,5 m dan nilai risikonya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan perpindahan panas metalurgi rolling mill.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan seluruh bahasan radiometri Bab 13 pada proses manufaktur berkecepatan tinggi. Sumber: (Fraden, 2016; Doebelin, 2003).</p>
  <h4>Kesalahan umum</h4><p>Memasang pirometer standar 8-14 µm tanpa jaket pendingin di dekat baja membara hingga suhu badan sensor melampaui 70 °C dan pembacaan bergeser liar.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Commissioning Akhir dan Serah Terima Sistem Suhu</h3></summary>
  <p><strong>Catatan:</strong> Dokumen penutup lapangan yang menyatukan verifikasi fisik, elektrik, keselamatan, dan ketidakpastian sebelum sistem beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa verifikasi serah terima akhir untuk sistem pengukuran suhu industri dari sensor hingga tampilan HMI.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian tag instrumen, tipe sensor (RTD/TC/NTC/IR), dan rentang ukur terhadap P&amp;ID; pemeriksaan kode warna kabel, polaritas, dan pembumian shield satu ujung; uji verifikasi loop 3 titik (0%, 50%, 100%) dan respons burnout upscale/downscale; pencatatan kedalaman celup thermowell, kode IP, dan batas suhu ambien; pengarsipan sertifikat atau hasil As-Found awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Berkas commissioning suhu adalah dokumentasi serah terima yang memuat lembar data sensor, konfigurasi linearisasi transmitter (IEC 60751/60584/Steinhart-Hart), bukti uji loop, mode fail-safe, serta jadwal verifikasi berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 5 langkah serah terima: (1) audit fisik dan mekanik (tag, celup, pegas, insulasi pangkal); (2) audit elektrik (resistansi kawat, polaritas, shield, burnout); (3) uji ujung-ke-ujung dengan simulator atau dry-block pada 3 titik; (4) verifikasi alarm suhu tinggi/rendah dan status fault di PLC/HMI; (5) penandatanganan dokumen beserta jadwal verifikasi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem RTD Pt100 4-kawat 0-200 °C pada pipa uap diuji pada 0, 100, dan 200 °C menggunakan simulator resistansi dengan pembacaan HMI berturut-turut 0,0 °C, 100,1 °C, dan 199,9 °C (deviasi maks 0,1 °C). Uji cabut satu kawat memicu alarm burnout upscale (&gt;20,5 mA) dan mematikan katup pemanas sesuai logika aman. Latihan: lengkapi baris verifikasi emisivitas dan D:S untuk daftar periksa commissioning pirometer IR.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur FAT/SAT pabrik penuh maupun audit kepatuhan sistem berinstrumen keselamatan (SIS/SIL) sesuai IEC 61511.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 38 dengan menyatukan aspek pemilihan (Bab 18), pemasangan (Bab 15), ketidakpastian (Bab 16), dan diagnostik (Bab 17). Sumber: (JCGM 100:2008; Fraden, 2016).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan instalasi selesai hanya karena layar menampilkan angka suhu yang terlihat masuk akal tanpa pernah menguji reaksi alarm kabel putus maupun memverifikasi kesesuaian tipe kurva di transmitter.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>IEC. (2022). <em>IEC 60751:2022 - Industrial platinum resistance thermometers and platinum temperature sensors</em> (ed. ke-3). International Electrotechnical Commission. https://cdn.standards.iteh.ai/samples/102478/eb22a33147f842f7a71ab9db245d92ba/IEC-60751-2022.pdf.</li>
  <li>IEC. (2013). <em>IEC 60584-1:2013 - Thermocouples - Part 1: EMF specifications and tolerances</em> (ed. ke-3). International Electrotechnical Commission. ISBN 978-2-8322-1047-5. https://webstore.iec.ch/en/publication/2521.</li>
  <li>Burns, G. W., Scroger, M. G., Strouse, G. F., Croarkin, M. C., &amp; Guthrie, W. F. (1993). <em>NIST Monograph 175 - Temperature-Electromotive Force Reference Functions and Tables for the Letter-Designated Thermocouple Types Based on the ITS-90</em>. NIST. DOI: 10.6028/nist.mono.175. https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nistmonograph175.pdf.</li>
  <li>Preston-Thomas, H. (1990). The International Temperature Scale of 1990 (ITS-90). <em>Metrologia</em>, 27(1), 3-10. https://www.nist.gov/document/its-90metrologiapdf.</li>
  <li>Steinhart, J. S., &amp; Hart, S. R. (1968). Calibration curves for thermistors. <em>Deep Sea Research and Oceanographic Abstracts</em>, 15, 497-503.</li>
  <li>Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (ed. ke-5). Springer. ISBN 978-3-319-19302-1.</li>
  <li>Bentley, J. P. (2005). <em>Principles of Measurement Systems</em> (ed. ke-4). Pearson Prentice Hall. ISBN 978-0-13-043028-1.</li>
  <li>Doebelin, E. O. (2003). <em>Measurement Systems: Application and Design</em> (ed. ke-5). McGraw-Hill. ISBN 978-0-07-243886-4.</li>
  <li>JCGM. (2008). <em>JCGM 100:2008 - Evaluation of measurement data - Guide to the expression of uncertainty in measurement (GUM)</em>. BIPM. https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf.</li>
  <li>JCGM. (2012). <em>JCGM 200:2012 - International vocabulary of metrology - Basic and general concepts and associated terms (VIM)</em> (ed. ke-3). BIPM. DOI: 10.59161/JCGM200-2012.</li>
  <li>Alciatore, D. G. (2018). <em>Introduction to Mechatronics and Measurement Systems</em> (ed. ke-5). McGraw-Hill Education. ISBN 978-1-259-89234-9.</li>
</ol>
