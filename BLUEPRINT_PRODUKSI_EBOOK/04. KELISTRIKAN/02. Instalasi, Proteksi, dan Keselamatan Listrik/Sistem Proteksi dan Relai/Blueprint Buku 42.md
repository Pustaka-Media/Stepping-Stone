<h1>Rele Jarak: Proteksi Saluran Transmisi</h1>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN · Cabang 02. Instalasi, Proteksi, dan Keselamatan Listrik · Rumpun Sistem Proteksi dan Relai · Buku 42 (<code>Blueprint Buku 42.md</code>).</p>

<p><strong>Tujuan Buku:</strong> Menyediakan cetak biru struktur buku teknis yang komprehensif, terukur, dan berbasis standar internasional untuk merancang, menyetel, menguji, menganalisis rekaman gangguan, dan memelihara rele jarak (ANSI 21) pada saluran transmisi tegangan tinggi (SUTT 150 kV) dan tegangan ekstra tinggi (SUTET 500 kV).</p>

<p><strong>Audiens &amp; Prasyarat:</strong> Mahasiswa tingkat akhir teknik elektro, insinyur proteksi gardu induk, dan praktisi komisioning sistem tenaga listrik yang memahami dasar rangkaian arus bolak-balik tiga fasa, fasor, dan komponen simetris.</p>

<p><strong>Batas Cakupan:</strong> Impedance measurement; Zone 1/2/3 reach; mho characteristic; reactance characteristic; aplikasi di SUTT/SUTET. TIDAK membahas pilot protection (belum dialokasikan — kandidat buku baru).</p>

<p><strong>Sumber Acuan Utama:</strong></p>
<ul>
  <li>IEEE Std C37.113-2015, <em>IEEE Guide for Protective Relay Applications to Transmission Lines</em>.</li>
  <li>IEC 60255-121:2014, <em>Measuring relays and protection equipment — Part 121: Functional requirements for distance protection</em>.</li>
  <li>IEEE Std C37.2-2022, <em>IEEE Standard for Electrical Power System Device Function Numbers, Acronyms, and Contact Designations</em>.</li>
  <li>IEEE Std C37.114-2014, <em>IEEE Guide for Determining Fault Location on AC Transmission and Distribution Lines</em>.</li>
  <li>IEEE Std C37.111-2013 / IEC 60255-24:2013, <em>Common Format for Transient Data Exchange (COMTRADE) for Power Systems</em>.</li>
  <li>IEEE Std C37.110-2007, <em>IEEE Guide for the Application of Current Transformers Used for Protective Relaying Purposes</em>.</li>
  <li>IEEE Std C57.13-2016, <em>IEEE Standard Requirements for Instrument Transformers</em>.</li>
  <li>IEC 61869-2:2012 &amp; IEC 61869-3:2011, <em>Instrument transformers — Additional requirements for current and inductive voltage transformers</em>.</li>
  <li>IEC 62271-100:2021, <em>High-voltage switchgear and controlgear — Alternating-current circuit-breakers</em>.</li>
  <li>IEC 60255-26:2013 &amp; IEC 60255-27:2013, <em>Electromagnetic compatibility and product safety requirements for measuring relays</em>.</li>
  <li>NERC PRC-023-4, PRC-004, &amp; PRC-005, <em>Transmission Relay Loadability, Misoperation Reporting, and Protection System Maintenance</em>.</li>
  <li>SPLN T5.002-1 &amp; Praktik Standar Proteksi Transmisi PLN; PUIL 2020 (Persyaratan Umum Instalasi Listrik).</li>
  <li>Ziegler, G. (2011), <em>Numerical Distance Protection: Principles and Applications</em>, Edisi ke-4, Publicis Publishing.</li>
  <li>Blackburn, J. L. &amp; Domin, T. J. (2014), <em>Protective Relaying: Principles and Applications</em>, Edisi ke-4, CRC Press.</li>
  <li>Horowitz, S. H. &amp; Phadke, A. G. (2014), <em>Power System Relaying</em>, Edisi ke-4, Wiley.</li>
  <li>Anderson, P. M. (1999), <em>Power System Protection</em>, IEEE Press / McGraw-Hill.</li>
  <li>Kundur, P. (1994), <em>Power System Stability and Control</em>, McGraw-Hill.</li>
  <li>Goldsworthy, D. L. (1987), <em>A Linearized Model for MOV-Protected Series Capacitors</em>, IEEE Trans. Power Delivery.</li>
  <li>Takagi, T. dkk. (1982), <em>Development of a New Type Fault Locator Using the One-Terminal Voltage and Current Data</em>, IEEE Trans. PAS.</li>
  <li>CIGRE Technical Brochure 463 (2011) &amp; Technical Brochure 288 (2006).</li>
  <li>Keentel Engineering, <em>Ground Distance Protection Settings Guide</em> (https://keentelengineering.com/ground-distance-protection-settings-guide).</li>
  <li>Jurnal JITET Universitas Lampung, analisis setting rele jarak saluran transmisi (https://journal.eng.unila.ac.id/index.php/jitet/article/download/8003/3700/18416).</li>
</ul>

<h2>Daftar Bab Buku 42</h2>

<details>
<summary><h2>Bab 1: Konsep Dasar Proteksi Jarak (ANSI 21) pada Saluran Transmisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alasan historis dan teknis mengapa saluran transmisi SUTT/SUTET mengandalkan pengukuran impedansi (V/I) dibanding arus lebih semata.</p>
  <details>
  <summary><h3>A. Keterbatasan rele arus lebih pada jaringan transmisi terinterkoneksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ketergantungan arus gangguan terhadap konfigurasi pembangkit yang menyebabkan jangkauan rele arus lebih berubah-ubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada jaringan SUTT 150 kV dan SUTET 500 kV yang bermata jala, arus hubung singkat bervariasi tajam antara kondisi beban puncak dan beban rendah (Sumber: IEEE Std C37.113-2015).</li>
    <li>Rele arus lebih tidak mampu membedakan lokasi gangguan secara tepat ketika dua gardu induk beroperasi paralel dengan sumber lemah dan kuat (Sumber: IEEE Std C37.113-2015).</li>
    <li>Pengukuran impedansi Z = V/I tetap sebanding dengan jarak fisik gangguan terhadap lokasi rele meskipun impedansi sumber berubah (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_f adalah arus gangguan (A); Z_s adalah impedansi sumber (Ω); Z_L adalah impedansi saluran (Ω); k_line adalah rasio jarak gangguan (0–1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan arus gangguan ujung saluran: I_f = E / (Z_s + Z_L). Pada sistem lemah Z_s besar, I_f turun sehingga rele arus lebih dapat gagal menjangkau ujung saluran; sebaliknya Z_ukur = V_r / I_r tetap bernilai Z_L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran 150 kV memiliki Z_L = 12 Ω. Saat pembangkit penuh (Z_s = 4 Ω), arus gangguan ujung adalah (150.000/√3)/16 = 5.413 A. Saat malam (Z_s = 20 Ω), arus turun menjadi (150.000/√3)/32 = 2.706 A (turun 50%), namun impedansi terukur di ujung saluran tetap konstan 12,0 Ω. Latihan 1.1: hitung persentase penurunan arus gangguan bila Z_L = 10 Ω dan Z_s berubah dari 5 Ω ke 15 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koordinasi sekring jaringan distribusi tegangan rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama penggunaan impedansi primer dan sekunder pada Subbab 1.B–1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus gangguan terbesar selalu berlokasi jauh lebih dekat dan dapat dibedakan hanya dengan setelan ampere tetap.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip pengukuran impedansi semu Z = V / I</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hubungan linear antara rasio fasor tegangan-arus pada rel gardu dengan jarak titik gangguan sepanjang penghantar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk gangguan tiga fasa solid tanpa resistansi busur, tegangan lokal V_r = I_r · m · Z_L1 dengan m adalah fraksi jarak gangguan (Sumber: IEC 60255-121:2014).</li>
    <li>Dengan mengukur sudut fasa φ antara V_r dan I_r, rele memetakan titik impedansi (R, X) ke bidang kompleks R-X (Sumber: IEEE Std C37.113-2015).</li>
    <li>Rele jarak memiliki nomor fungsi ANSI 21 (21P untuk fasa dan 21G/21N untuk gangguan tanah) (Sumber: IEEE Std C37.2-2022).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_app = V_r / I_r = R + jX (Ω); m = Z_app / Z_L1 menyatakan posisi gangguan dalam fraksi panjang saluran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengukuran fasor: (1) sampel tegangan dan arus dari VT/CT gardu, (2) ekstraksi fasor fundamental 50 Hz dengan filter DFT, (3) hitung rasio kompleks Z_app = V_r / I_r, (4) periksa apakah titik (R, X) berada di dalam karakteristik trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada SUTT 150 kV sepanjang 40 km dengan impedansi urutan positif z_1 = 0,40 Ω/km ∠ 78°, impedansi total saluran adalah Z_L1 = 16,0 Ω ∠ 78°. Jika rele mengukur Z_app = 9,6 Ω ∠ 78°, lokasi gangguan diperkirakan berada pada m = 9,6 / 16,0 = 0,60 (24 km dari gardu). Latihan 1.2: tentukan jarak gangguan (km) bila Z_L1 = 20 Ω ∠ 80° untuk saluran 50 km dan Z_app terbaca 15 Ω ∠ 80°.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi awal pada subbab ini mengabaikan resistansi gangguan R_f dan infeed paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar konversi rasio CT/VT pada Subbab 1.C dan diagram bidang R-X pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai magnitudo skalar |V|/|I| tanpa memperhitungkan sudut fasa antara tegangan dan arus.</p>
  </details>
  <details>
  <summary><h3>C. Konversi impedansi primer ke impedansi sekunder rele</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi parameter impedansi saluran dari satuan primer (OHM primer) menjadi nilai sekunder yang dimasukkan ke dalam setting rele.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele jarak menerima sinyal sekunder melalui Current Transformer (CT) dan Voltage Transformer (VT/CVT) sehingga setelan harus diskalakan terhadap rasio CT/VT (Sumber: IEEE Std C37.113-2015).</li>
    <li>Rasio konversi impedansi ditentukan oleh perbandingan rasio CT terhadap rasio VT: K_z = CTR / VTR (Sumber: IEC 60255-121:2014).</li>
    <li>Kesalahan penentuan rasio CTR atau VTR berpotensi menggandakan atau memangkas jangkauan proteksi secara fatal (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_sek = Z_pri × (CTR / VTR), dengan CTR = I_pri / I_sek dan VTR = V_pri / V_sek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi: (1) pastikan rasio CT terpasang (mis. 1.200/1 A → CTR = 1.200), (2) pastikan rasio VT/CVT terpasang (mis. 150.000/110 V → VTR = 1.363,6), (3) hitung Z_sek = Z_pri × CTR / VTR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran 150 kV memiliki Z_L1_pri = 16,0 Ω ∠ 78°. Dengan CTR = 1.200/1 = 1.200 dan VTR = 150.000/110 = 1.363,64, maka faktor K_z = 1.200 / 1.363,64 = 0,88. Impedansi sekunder saluran adalah Z_L1_sek = 16,0 × 0,88 = 14,08 Ω ∠ 78°. Latihan 1.3: hitung Z_L1_sek bila Z_L1_pri = 22,5 Ω ∠ 82°, CT 2.000/5 A, dan VT 500.000/110 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kelas akurasi inti CT/CVT (dibahas pada Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada seluruh perhitungan zona 1, 2, dan 3 di Bab 6–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan CTR/VTR terbalik (VTR/CTR) sehingga nilai setting sekunder menjadi keliru besarnya.</p>
  </details>
  <details>
  <summary><h3>D. Komponen urutan simetris dan loop pengukuran impedansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan enam loop pengukuran impedansi standar (3 fasa-ke-fasa dan 3 fasa-ke-tanah) yang dipantau secara serentak oleh rele jarak modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele jarak numerik modern mengevaluasi 6 loop secara paralel: AG, BG, CG (tanah) dan AB, BC, CA (antar-fasa) (Sumber: IEC 60255-121:2014).</li>
    <li>Loop antar-fasa menggunakan selisih tegangan dan selisih arus (misalnya V_AB / (I_A − I_B)) sehingga selalu membaca tepat impedansi urutan positif Z_1 (Sumber: IEEE Std C37.113-2015).</li>
    <li>Loop fasa-ke-tanah memerlukan kompensasi arus urutan nol dengan faktor k_0 agar pembacaan impedansi kembali sama dengan Z_1 (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_loop dan I_loop adalah tegangan serta arus terukur per loop gangguan; Z_1 adalah impedansi urutan positif dan Z_0 adalah impedansi urutan nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek loop: (1) identifikasi jenis gangguan dari detektor starting/fasa selektor, (2) untuk fasa-fasa gunakan ΔV / ΔI, (3) untuk fasa-tanah gunakan V_ph / (I_ph + k_0 · I_res).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saat terjadi gangguan AB di tengah saluran (Z_1 = 8 Ω), selisih tegangan terukur V_AB = 2.400 V ∠ 78° dan selisih arus I_A − I_B = 300 A ∠ 0°. Loop AB menghitung Z_AB = 2.400 / 300 = 8,0 Ω ∠ 78° tanpa perlu faktor kompensasi urutan nol. Latihan 1.4: sebutkan enam nama loop impedansi yang wajib dievaluasi oleh rele jarak 3-fasa penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi lengkap faktor kompensasi tanah k_0 dibahas terpisah pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori simetri Fortescue dengan arsitektur digital rele pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan fasa-netral V_A dibagi arus fasa I_A saja untuk gangguan fasa-ke-tanah tanpa kompensasi k_0.</p>
  </details>
  <details>
  <summary><h3>E. Peran rele jarak dalam arsitektur proteksi SUTT dan SUTET</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan fungsi rele jarak sebagai proteksi utama atau cadangan di samping sistem proteksi unit saluran tanpa membahas skema teleproteksi pilot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di Indonesia (PLN), saluran SUTT 150 kV dan SUTET 500 kV menggunakan rele jarak sebagai proteksi utama maupun cadangan berlapis (Sumber: SPLN).</li>
    <li>Rele jarak memiliki sifat self-contained sehingga tetap bekerja cepat pada 80–85% panjang saluran tanpa bergantung pada saluran komunikasi antar-gardu (Sumber: IEEE Std C37.113-2015).</li>
    <li>Keandalan tinggi dicapai melalui dua rele terpisah (Main 1 dan Main 2) pada saluran tegangan ekstra tinggi (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SUTT = Saluran Udara Tegangan Tinggi (70/150 kV); SUTET = Saluran Udara Tegangan Ekstra Tinggi (275/500 kV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan filosofi proteksi: (1) pastikan apakah saluran memiliki dua set rele Main 1 dan Main 2, (2) tetapkan skema zona bertingkat (Z1, Z2, Z3) mandiri, (3) koordinasikan waktu tunda terhadap saluran tetangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada SUTT 150 kV sepanjang 30 km, Zona 1 instan (0 ms) melindungi 80% saluran (24 km pertama dari gardu lokal) dan 80% dari arah gardu lawan (24 km dari lawan), sehingga terdapat daerah tumpang tindih 60% di tengah dan 20% ujung masing-masing ditangani Zona 2 (±400 ms). Latihan 1.5: berapa persen panjang tengah saluran yang terlindungi instan dari kedua ujung bila masing-masing sisi menyetel Zona 1 sebesar 85%?</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan buku ini, skema teleproteksi/pilot (PUTT, POTT, DCB) tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab pengantar dan membuka pembahasan parameter impedansi saluran pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rele jarak dapat melindungi 100% panjang saluran secara instan tanpa risiko salah jangkau (overreach).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Parameter Listrik dan Impedansi Saluran Transmisi SUTT/SUTET</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perhitungan resistansi, induktansi urutan positif/nol, pengaruh kawat tanah (shield wire), serta faktor SIR yang menentukan performa rele jarak.</p>
  <details>
  <summary><h3>A. Impedansi urutan positif Z_1 per kilometer penghantar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai R_1 dan X_1 penghantar saluran udara berdasarkan ukuran kawat ACSR/AAAC dan jarak geometris antar-fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada saluran udara 150 kV dan 500 kV, reaktansi induktif X_1 jauh lebih besar daripada resistansi R_1 sehingga sudut impedansi saluran (line angle) berkisar 75°–85° (Sumber: IEEE Std C37.113-2015).</li>
    <li>Penggunaan konduktor berkas (bundle conductor, misalnya 2× atau 4× kawat per fasa) menurunkan reaktansi X_1 dan menaikkan kapasitas hantar arus pada SUTET (Sumber: IEC 60255-121:2014).</li>
    <li>Nilai R_1 meningkat mengikuti suhu penghantar saat beban puncak sesuai koefisien suhu aluminium (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>z_1 = r_1 + jx_1 (Ω/km); θ_L = arctan(x_1 / r_1) adalah sudut impedansi saluran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) ambil r_1 dan x_1 per km dari data katalog konduktor dan geometri menara, (2) kalikan panjang saluran L (km), (3) hitung |Z_1| = L · √(r_1² + x_1²) dan θ_L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: SUTT 150 kV sepanjang L = 25 km memiliki r_1 = 0,085 Ω/km dan x_1 = 0,410 Ω/km. Total impedansi saluran adalah R_1 = 2,125 Ω, X_1 = 10,25 Ω, |Z_1| = √(2,125² + 10,25²) = 10,47 Ω, dan sudut saluran θ_L = arctan(10,25/2,125) = 78,29°. Latihan 2.1: hitung |Z_1| dan θ_L untuk SUTET 500 kV sepanjang 80 km dengan r_1 = 0,032 Ω/km dan x_1 = 0,295 Ω/km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kalkulasi lendutan mekanis (sag) kawat menara.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung penentuan reach Zona 1 pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perubahan sudut θ_L antara saluran kabel tanah (θ_L lebih kecil, ±30°–50°) dengan saluran udara (75°–85°).</p>
  </details>
  <details>
  <summary><h3>B. Impedansi urutan nol Z_0 dan pengaruh resistivitas tanah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa impedansi urutan nol jauh lebih besar daripada urutan positif dan sensitif terhadap resistivitas tanah serta keberadaan kawat tanah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus urutan nol kembali melalui bumi dan kawat tanah (shield wire) sehingga menghasilkan induktansi bersama yang tinggi (Sumber: IEEE Std C37.113-2015).</li>
    <li>Rasio |Z_0|/|Z_1| pada saluran udara berkisar antara 2,0 hingga 4,0 tergantung jenis tanah dan jumlah kawat tanah (GSW/OPGW) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Sudut impedansi Z_0 umumnya sedikit lebih kecil daripada sudut Z_1 karena adanya resistansi jalur balik tanah (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>z_0 = r_0 + jx_0 (Ω/km) ditentukan menggunakan persamaan Carson untuk jalur balik bumi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi: (1) gunakan hasil studi perangkat lunak impedansi saluran berdasarkan ρ tanah setempat, (2) verifikasi rasio Z_0/Z_1 (biasanya 2,5–3,5 pada SUTT berkawat tanah baja/OPGW), (3) lakukan uji injeksi/verifikasi lapangan bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: jika suatu SUTT 150 kV memiliki z_1 = 0,085 + j0,410 Ω/km (|z_1| = 0,419 Ω/km) dan hasil studi menunjukkan z_0 = 0,260 + j1,250 Ω/km (|z_0| = 1,277 Ω/km), maka rasio Z_0/Z_1 adalah 1,277 / 0,419 = 3,05 dengan sudut θ_0 = arctan(1,250/0,260) = 78,25°. Latihan 2.2: hitung |z_0| dan rasio Z_0/Z_1 jika z_0 = 0,320 + j1,150 Ω/km dan |z_1| = 0,420 Ω/km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengukuran resistivitas tanah Wenner (lihat Buku 35).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data masukan utama kalkulasi faktor kompensasi tanah k_0 pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan nilai Z_0 sama persis dengan 3 × Z_1 pada seluruh jenis saluran tanpa verifikasi jenis kawat tanah.</p>
  </details>
  <details>
  <summary><h3>C. Kopling mutual urutan nol pada saluran sirkuit ganda (double circuit)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis efek magnetik saluran paralel terhadap akurasi pengukuran jarak gangguan fasa-ke-tanah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada SUTT sirkuit ganda yang berbagi menara, arus urutan nol di sirkit 1 menginduksikan tegangan pada sirkit 2 melalui impedansi mutual Z_0m (Sumber: IEEE Std C37.113-2015).</li>
    <li>Saat kedua sirkit beroperasi paralel, kopling mutual membuat saluran terlihat lebih panjang (underreach) bagi rele (Sumber: IEEE Std C37.113-2015).</li>
    <li>Saat satu sirkit padam dan dibumikan di kedua ujung untuk pemeliharaan, arus induksi berlawanan justru membuat saluran terlihat lebih pendek hingga ~20% sehingga berisiko overreach Zona 1 (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_0m adalah impedansi mutual urutan nol antara dua saluran paralel (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mitigasi mutual coupling: (1) hitung Z_0m dari konfigurasi menara, (2) evaluasi kondisi terburuk saat sirkit paralel padam-dibumikan, (3) turunkan setelan Zona 1 (misal ke 75–80%) bila risiko overreach tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: jika saluran sepanjang 20 km memiliki Z_1 = 8,0 Ω dan kondisi sirkit paralel padam-dibumikan menyebabkan impedansi tampak turun 15% menjadi 6,8 Ω di ujung saluran, maka Zona 1 yang disetel 85% (6,8 Ω) akan tepat mencapai gardu lawan dan berisiko overreach! Setelan Zona 1 harus diturunkan ke 80% × 6,8 = 5,44 Ω (68% dari Z_1 normal). Latihan 2.3: jelaskan perbedaan arah kesalahan pengukuran (underreach vs overreach) antara kondisi sirkit paralel berbeban vs padam-dibumikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengenalkan definisi parameter Z_0m pada pemodelan saluran; penurunan rumus kompensasi mutual k_0m dan dampak underreach/overreach dibahas penuh di Bab 13C–13D. Tidak membahas skema kompensasi arus residual mutual dengan relay terintegrasi khusus komunikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri menara ke keamanan setelan Zona 1 pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hanya data saluran tunggal tanpa memeriksa keberadaan sirkit paralel pada menara yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Rasio impedansi sumber terhadap saluran (SIR) dan dampaknya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung Source-to-Line Impedance Ratio (SIR) guna mengklasifikasikan saluran pendek, menengah, atau panjang serta pengaruhnya terhadap akurasi VT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SIR didefinisikan sebagai perbandingan impedansi sumber di belakang rele terhadap impedansi saluran terlindungi: SIR = Z_s / Z_L (Sumber: IEEE Std C37.113-2015).</li>
    <li>Pada saluran pendek (SIR > 4), tegangan gangguan di bus gardu menjadi sangat kecil sehingga derau pengukuran dan transien CVT sangat memengaruhi akurasi rele (Sumber: IEC 60255-121:2014).</li>
    <li>Rele jarak modern mengelompokkan kelas kinerja transiennya berdasarkan nilai SIR (saluran panjang SIR di bawah 0,5; sedang 0,5–4; pendek di atas 4) (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SIR = |Z_s| / |Z_L| (tanpa satuan). Tegangan terukur di rel saat gangguan ujung saluran adalah V_r = E / (1 + SIR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur klasifikasi saluran: (1) peroleh Z_s minimum dan maksimum dari studi hubung singkat, (2) hitung SIR = Z_s / Z_L, (3) jika SIR tinggi (saluran pendek), waspadai transien CVT dan pertimbangkan pembatasan jangkauan Zona 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran pendek 150 kV (3 km) memiliki Z_L = 1,2 Ω, sedangkan gardu induk memiliki Z_s = 6,0 Ω (sumber kuat relatif sedang). Maka SIR = 6,0 / 1,2 = 5,0. Pada gangguan ujung saluran, tegangan rel jatuh menjadi V_r = 1 / (1 + 5,0) = 16,7% dari tegangan nominal (sekitar 14,4 kV fasa-netral primer atau hanya 10,6 V sekunder). Latihan 2.4: hitung persentase tegangan sisa di rel gardu saat gangguan ujung saluran bila nilai SIR = 9,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi respons frekuensi CVT (dibahas pada Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter evaluasi kinerja dinamis Zona 1 pada Bab 6 dan 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel saluran pendek ber-SIR tinggi hingga 90% tanpa memperhitungkan penurunan tegangan ekstrem di terminal rele.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh kapasitansi shunt saluran panjang terhadap impedansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan arus pengisian kapasitif saluran panjang (SUTET 500 kV) dan mengapa hal itu menggeser impedansi tampak saat beban ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada SUTET 500 kV di atas 150 km, arus pengisian kapasitif shunt (line charging current) dapat mencapai ratusan ampere saat tanpa beban (Sumber: IEEE Std C37.113-2015).</li>
    <li>Arus kapasitif mengurangi arus fasa terukur di ujung pengirim sehingga dapat membuat impedansi tampak sedikit bergeser (Sumber: IEC 60255-121:2014).</li>
    <li>Beban tinggi kapasitif juga memengaruhi kalkulasi resistansi gangguan jarak jauh apabila tidak dikompensasi (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_chg = 2π · f · C_1 · L · (V_LL / √3) adalah arus pengisian per fasa saluran panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek saluran panjang: (1) hitung arus charging I_chg saluran, (2) bandingkan dengan arus beban normal dan arus pickup minimum rele, (3) evaluasi perlunya reaktor shunt di gardu untuk membatasi kenaikan tegangan Ferranti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran SUTET 500 kV sepanjang 200 km memiliki kapasitansi c_1 = 12 nF/km (total C_1 = 2,4 μF). Pada tegangan fasa-netral 288,7 kV (50 Hz), arus pengisian saluran mencapai I_chg = 2π × 50 × 2,4×10⁻⁶ × 288.675 = 217,7 A. Latihan 2.5: hitung arus pengisian kapasitif untuk saluran 150 kV sepanjang 100 km dengan c_1 = 10 nF/km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi koordinasi penutupan reaktor shunt secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan keterbatasan rele jarak pada Bab 16 (power swing & saluran panjang).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus di ujung pengirim dan ujung penerima SUTET 500 kV selalu identik saat saluran tanpa beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Faktor Kompensasi Tanah (k_0) dan Pengukuran Gangguan Fasa-Tanah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penurunan matematis faktor kompensasi urutan nol k_0 agar gangguan satu fasa ke tanah terbaca tepat pada jarak sebenarnya.</p>
  <details>
  <summary><h3>A. Penurunan matematis faktor kompensasi k_0 (atau k_E)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus standar k_0 = (Z_0 − Z_1) / (3 · Z_1) beserta varian format pabrikan (k_N, k_E, R_E/R_L & X_E/X_L).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan satu fasa ke tanah (mis. AG), tegangan fasa A di gardu memenuhi V_A = m · Z_1 · (I_A + k_0 · I_res) dengan I_res = 3·I_0 (Sumber: IEEE Std C37.113-2015).</li>
    <li>Faktor kompensasi k_0 adalah besaran kompleks yang bernilai (Z_0 − Z_1) / (3 · Z_1) (Sumber: IEC 60255-121:2014).</li>
    <li>Beberapa pabrikan rele menggunakan notasi terpisah R_E/R_L = (R_0 − R_1)/(3·R_1) dan X_E/X_L = (X_0 − X_1)/(3·X_1) (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_0 = (Z_0 − Z_1) / (3 · Z_1) = |k_0| ∠ φ_k0; I_res = I_A + I_B + I_C = 3·I_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung k_0: (1) pastikan Z_0 dan Z_1 berada pada satuan yang sama (Ω primer atau Ω/km), (2) hitung selisih vektor (Z_0 − Z_1), (3) bagi dengan 3·Z_1 dalam bentuk kompleks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran memiliki z_1 = 0,08 + j0,40 Ω/km dan z_0 = 0,26 + j1,22 Ω/km. Selisih z_0 − z_1 = 0,18 + j0,82 Ω/km, sedangkan 3·z_1 = 0,24 + j1,20 Ω/km. Maka k_0 = (0,18 + j0,82)/(0,24 + j1,20) ≈ 0,687 ∠ −1,1° (magnitudo 0,687). Format terpisah menghasilkan R_E/R_L = 0,18/0,24 = 0,750 dan X_E/X_L = 0,82/1,20 = 0,683. Latihan 3.1: hitung nilai R_E/R_L dan X_E/X_L bila z_1 = 0,10 + j0,40 Ω/km dan z_0 = 0,34 + j1,30 Ω/km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gangguan tanah ganda lintas saluran (inter-circuit fault).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter kunci saat menghitung reach loop AG, BG, CG pada Bab 6–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai Z_0/Z_1 langsung sebagai nilai k_0 tanpa dikurangi 1 dan dibagi 3.</p>
  </details>
  <details>
  <summary><h3>B. Konversi format k_0 antar-merek rele (SEL, Siemens, ABB/Hitachi, GE)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kesalahan fatal akibat perbedaan definisi formula k_0 di antara perangkat lunak pabrikan rele jarak terkemuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian pabrikan memakai rumus k_0 = (Z_0 − Z_1) / (3 · Z_1) dengan magnitudo dan sudut, sementara lainnya memakai Z_0/Z_1 − 1 (tanpa pembagian 3) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Pabrikan Eropa klasik sering memisahkan parameter riil R_E/R_L dan imajiner X_E/X_L (Sumber: IEC 60255-121:2014).</li>
    <li>Kesalahan memasukkan faktor 3 menyebabkan gangguan tanah terbaca meleset jauh (underreach atau overreach parah) (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_N = (Z_0 / Z_1) − 1 = 3 · k_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi format pabrikan: (1) baca manual teknis rele tepat pada persamaan loop fasa-tanah, (2) uji dengan injeksi sekunder simulasi gangguan AG pada 50% saluran, (3) pastikan rele membaca jarak tepat 50%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: jika suatu saluran memiliki k_0 = 0,667 ∠ 0° (berasal dari Z_0 = 3·Z_1), maka bila dimasukkan ke rele yang meminta definisi k_N = (Z_0/Z_1) − 1, nilainya harus 3 × 0,667 = 2,00 (bukan 0,667!). Latihan 3.2: jika Z_0 = 3,6 · Z_1 dengan sudut sama, hitung nilai k_0 dan k_N.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks file konfigurasi CID/SCL IEC 61850.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3.A untuk kesiapan praktik di gardu induk multi-vendor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin mentah angka setting k_0 dari rele merek lama ke rele merek baru tanpa mencocokkan definisi pembagi 3.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh kesalahan nilai k_0 terhadap akurasi jangkauan Zona 1</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persentase galat jarak bila nilai k_0 yang dimasukkan ke rele meleset akibat ketidakpastian resistivitas tanah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan satu fasa ke tanah solid di mana I_res = I_A, kesalahan pengaturan k_0 langsung menggeser impedansi terukur sebesar m · Z_1 · Δk_0 / (1 + k_0) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Jika k_0 disetel terlalu kecil, rele mengalami underreach; jika disetel terlalu besar, rele berisiko overreach melewati bus lawan (Sumber: IEEE Std C37.113-2015).</li>
    <li>Oleh sebab itu, ketidakpastian Z_0 tanah menjadi salah satu alasan penetapan batas Zona 1 di 80–85% (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m_ukur / m_aktual = (1 + k_0_aktual) / (1 + k_0_set) untuk kasus polaritas sederhana I_res = I_A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis sensitivitas: (1) variasi Z_0 sebesar ±20% untuk mensimulasikan tanah kering vs basah, (2) hitung k_0 minimum dan maksimum, (3) pastikan Zona 1 tidak overreach pada kondisi Z_0 minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: nilai k_0 aktual saluran adalah 0,80 tetapi teknisi salah memasukkan k_0_set = 0,50. Rasio jangkauan terbaca adalah (1 + 0,80)/(1 + 0,50) = 1,80 / 1,50 = 1,20 (artinya gangguan 100% di ujung saluran terlihat pada jarak 120% — underreach 20%!). Latihan 3.3: hitung jarak terukur jika k_0_aktual = 0,60 dan k_0_set = 0,90 pada gangguan di ujung saluran (m_aktual = 1,0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi resistivitas tanah musiman secara geolistrik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat justifikasi margin 15–20% pada Zona 1 di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kesalahan 0,2 pada nilai k_0 hanya berdampak sepele pada akurasi lokasi gangguan.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh resistansi gangguan tanah R_f dan infeed lawan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana resistansi busur dan pohon (R_f) bergabung dengan arus dari gardu lawan sehingga menggeser titik impedansi ke arah sumbu R.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan tanah beresistansi tinggi, tegangan di titik gangguan menjadi V_f = I_f · R_f dengan I_f adalah jumlah arus dari lokal (I_L) dan lawan (I_R) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Dari sisi rele lokal, impedansi tampak menjadi Z_app = m·Z_1 + R_f · (I_f / I_loop) (Sumber: IEC 60255-121:2014).</li>
    <li>Apabila sudut arus gardu lawan berbeda dari gardu lokal akibat aliran beban, rasio (I_f / I_loop) menjadi bilangan kompleks yang memiringkan komponen R_f ke atas atau ke bawah (tilting effect) (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔZ_Rf = R_f · (I_f / I_loop) adalah tambahan impedansi tampak akibat resistansi gangguan (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek dampak R_f: (1) hitung arus total I_f dari kedua ujung, (2) tentukan rasio penguatan (infeed factor) I_f / I_loop, (3) pastikan elemen karakteristik (Mho atau Quadrilateral) sanggup mencakup titik m·Z_1 + ΔZ_Rf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: gangguan tanah di 50% saluran (m·Z_1 = 2 + j8 Ω) memiliki R_f = 5 Ω. Arus lokal I_L = 1.000 A dan arus lawan I_R = 1.000 A (sefasa, I_f = 2.000 A). Maka tambahan impedansi tampak adalah 5 × (2.000 / 1.000) = 10 Ω murni resistif, sehingga Z_app = (2 + 10) + j8 = 12 + j8 Ω — bergeser jauh ke kanan dari garis saluran! Latihan 3.4: hitung Z_app jika R_f = 4 Ω, I_L = 800 A, dan I_R = 2.400 A sefasa pada gangguan di m·Z_1 = 1 + j5 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis lengkap perbandingan Mho vs Quadrilateral terhadap R_f dibahas pada Bab 4 dan 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan lingkaran Mho pada saluran pendek beresistansi gangguan tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira impedansi gangguan resistif 5 Ω hanya menambah tepat 5 Ω pada pembacaan rele jarak lokal.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi polarisasi arah dan tegangan memori</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran tegangan polarisasi sehat/memori agar rele tetap dapat membedakan gangguan arah depan vs belakang saat tegangan fasa gangguan jatuh mendekati nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan tiga fasa tepat di depan bus gardu (close-in three-phase fault), tegangan lokal V_A, V_B, V_C jatuh ke nol sehingga rele kehilangan referensi arah (Sumber: IEEE Std C37.113-2015).</li>
    <li>Rele jarak menggunakan tegangan memori pra-gangguan (memory voltage) yang disimpan dalam filter digital selama beberapa siklus untuk menjaga polarisasi arah (Sumber: IEC 60255-121:2014).</li>
    <li>Untuk gangguan tidak simetris (AG, AB), tegangan fasa sehat (cross-polarization) memberikan referensi arah yang stabil dan memperluas cakupan resistif (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_pol adalah tegangan polarisasi referensi; cross-polarized menggunakan tegangan kuadratur dari fasa sehat (mis. V_BC untuk gangguan AG).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek keamanan close-in fault: (1) pastikan fitur voltage memory aktif (biasanya 16–32 siklus atau 0,32–0,64 s), (2) lakukan uji simulasi gangguan 0 Ω tepat di depan bus, (3) pastikan Zona 1 trip tegas dan gangguan di belakang bus terblokir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saat gangguan 3-fasa solid terjadi 10 m dari trafo tegangan (VT), V_r = 0,2 V sekunder sehingga perhitungan sudut standar tidak stabil. Tegangan memori 110 V ∠ 0° pra-gangguan tetap dipertahankan secara digital selama ≥0,3 s, jauh melampaui waktu kerja Zona 1 (25 ms) sehingga arah gangguan tetap terdeteksi tepat ke depan. Latihan 3.5: sebutkan dua jenis polarisasi tegangan yang dipakai pada rele jarak modern untuk mengatasi close-in fault.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika tambahan Switch-Onto-Fault (SOTF) secara rinci (dibahas pada Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori perbandingan fasa pada karakteristik Mho di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan fitur cross-polarization pada gangguan asimetris sehingga area jangkauan resistif lingkaran Mho menyempit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Karakteristik Mho pada Bidang R-X</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah geometri, persamaan polar, sifat arah alami, serta varian self-polarized, cross-polarized, dan offset Mho pada bidang impedansi kompleks.</p>
  <details>
  <summary><h3>A. Persamaan lingkaran Mho self-polarized dan titik asal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan lingkaran Mho pada bidang R-X yang melewati titik asal (0,0) dan titik reach Z_set.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik Mho adalah sebuah lingkaran pada bidang R-X yang kelilingnya melewati titik asal (0,0) dengan diameter sama dengan vektor impedansi setelan Z_set (Sumber: IEEE Std C37.113-2015).</li>
    <li>Karena lingkaran tidak melingkupi daerah kuadran ketiga (arah belakang), Mho bersifat direksional secara alami (inherently directional) (Sumber: IEC 60255-121:2014).</li>
    <li>Syarat operasi Mho self-polarized berbasis perbandingan fasa adalah sudut antara vektor (Z_set − Z_app) dan Z_app tidak melampaui 90° (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_c = Z_set / 2 (pusat lingkaran); r_mho = |Z_set| / 2 (jari-jari lingkaran); θ_char = sudut karakteristik rele (RCA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menggambar lingkaran Mho: (1) plot titik asal (0,0) dan titik Z_set = |Z_set| ∠ RCA, (2) tentukan titik tengah Z_c = Z_set / 2, (3) tarik lingkaran berjari-jari |Z_set| / 2 melalui titik (0,0) dan Z_set.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: untuk setelan Zona 1 Z_set = 12,0 Ω ∠ 78°, titik pusat berada di Z_c = 6,0 Ω ∠ 78° (R_c = 1,25 Ω, X_c = 5,87 Ω) dengan jari-jari r_mho = 6,0 Ω. Cakupan resistif maksimum di tengah saluran (X = 5,87 Ω) adalah R_max = 1,25 + 6,0 = 7,25 Ω. Latihan 4.1: tentukan koordinat pusat (R_c, X_c) dan jari-jari r_mho untuk lingkaran Mho dengan Z_set = 10,0 Ω ∠ 80°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian karakteristik lensa (lenticular) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur perbandingan dengan karakteristik Quadrilateral pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lebar cakupan resistif maksimum lingkaran Mho sama dengan |Z_set| di dekat titik asal.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi dinamis karakteristik Mho dengan cross-polarization</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana penggunaan tegangan fasa sehat memperluas keliling lingkaran Mho ke belakang melewati titik asal untuk memperlebar cakupan resistif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika gangguan asimetris terjadi ke arah depan, polarisasi fasa sehat membesarkan diameter lingkaran Mho secara dinamis ke belakang menuju titik −k · Z_s (Sumber: IEEE Std C37.113-2015).</li>
    <li>Ekspansi ini memperlebar jangkauan resistif (sumbu R) sehingga rele lebih andal menangkap gangguan pohon atau busur api (Sumber: IEC 60255-121:2014).</li>
    <li>Makin tinggi nilai SIR (sumber relatif lemah), makin besar ekspansi dinamis yang dihasilkan lingkaran Mho terpolarisasi (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_back = −Z_s adalah titik batas ekspansi belakang teoritis untuk cross-polarization penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi ekspansi: (1) periksa tingkat polarisasi yang digunakan pabrikan (mis. 15–100% memori/kuadratur), (2) hitung lebar R maksimum pada 50% saluran, (3) pastikan lingkaran terluas tidak masuk ke daerah beban normal (load encroachment).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran memiliki Z_set = 10 Ω ∠ 80° dan impedansi sumber Z_s = 6 Ω ∠ 80°. Dengan ekspansi penuh Mho terpolarisasi, diameter efektif menjadi 10 + 6 = 16 Ω (jari-jari 8 Ω), sehingga cakupan resistif di dekat pangkal saluran melonjak jauh lebih lebar dibanding Mho self-polarized yang menyempit ke nol di titik (0,0). Latihan 4.2: jelaskan apa yang terjadi pada titik asal (0,0) di bidang R-X ketika lingkaran Mho mengalami ekspansi dinamis ke arah belakang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi detail filter digital memori 16 siklus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori polarisasi Bab 3.E dengan geometri bidang R-X.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan uji injeksi statis di laboratorium akan selalu memperlihatkan bentuk ekspansi dinamis penuh seperti saat gangguan riil.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Offset Mho untuk Zona 3 dan cadangan lokal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penggeseran pusat lingkaran Mho sehingga melingkupi titik asal (0,0) untuk menjamin keamanan trip gangguan dekat bus dan cadangan mundur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Offset Mho menggeser keliling lingkaran melewati belakang titik asal dengan parameter Z_offset di kuadran ketiga (Sumber: IEEE Std C37.113-2015).</li>
    <li>Karakteristik ini tidak lagi direksional penuh sehingga cocok dipakai sebagai starter, Zona 3 cadangan bus lokal, atau pemblokir power swing (Sumber: IEC 60255-121:2014).</li>
    <li>Penambahan offset belakang sebesar 10–25% membantu mendeteksi gangguan tiga fasa tepat di bus tanpa bergantung pada tegangan memori (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter = Z_fwd + Z_rev; pusat lingkaran = (Z_fwd − Z_rev) / 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain Offset Mho: (1) tetapkan jangkauan depan Z_fwd (mis. Zona 3), (2) tetapkan jangkauan belakang Z_rev (mis. 10–25% Z_L1), (3) periksa margin terhadap impedansi beban minimum agar tidak trip saat beban puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: rele Zona 3 memiliki Z_fwd = 30 Ω ∠ 80° dan Z_rev = 6 Ω ∠ 80°. Diameter lingkaran Offset Mho adalah 30 + 6 = 36 Ω (jari-jari 18 Ω), dan pusat lingkaran berada pada (30 − 6)/2 = 12 Ω ∠ 80°. Latihan 4.3: hitung diameter, jari-jari, dan titik pusat Offset Mho bila Z_fwd = 24 Ω ∠ 78° dan Z_rev = 4 Ω ∠ 78°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail skema busbar differential.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perancangan Zona 3 cadangan pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Offset Mho sebagai Zona 1 instan sehingga gangguan tepat di belakang bus ikut memutus saluran yang sehat.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan dan keterbatasan Mho pada beban berat (load encroachment)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis risiko titik impedansi beban puncak masuk ke dalam lingkaran Mho yang lebar terutama pada Zona 3 saluran panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kondisi beban berat dan tegangan rendah, impedansi beban tampak Z_load = V_min² / S_max mendekati titik asal sepanjang sudut faktor daya (Sumber: IEEE Std C37.113-2015).</li>
    <li>Lingkaran Mho Zona 3 yang berdiameter sangat besar dapat menelan titik Z_load dan memicu salah kerja massal (blackout kaskade) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Penambahan pemotong beban (load blinder / lens characteristic) mencegah trip akibat beban tinggi tanpa mengurangi jangkauan gangguan di sepanjang sudut saluran (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_load_min = (0,85 · V_nom)² / (1,2 · S_max) adalah estimasi konservatif impedansi beban minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek load encroachment: (1) hitung Z_load_min pada tegangan minimum 85% dan arus darurat 120%, (2) plot titik Z_load_min pada sudut faktor daya terburuk (mis. 30°), (3) pastikan titik berada di luar batas Mho/blinder dengan margin minimal 20%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran 150 kV membawa daya darurat maksimum S_max = 300 MVA pada tegangan rendah V_min = 130 kV. Impedansi beban tampak minimumnya adalah Z_load = (130)² / 300 = 56,3 Ω primer. Jika Zona 3 memiliki reach 45 Ω ∠ 80° (di mana pada sudut 30° batas lingkarannya hanya 45 × cos(50°) = 28,9 Ω), maka margin terhadap beban masih aman (56,3 > 28,9 Ω). Latihan 4.4: hitung Z_load_min bila saluran 500 kV mengalirkan 1.800 MVA pada tegangan turun menjadi 450 kV.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail penyetelan load blinder dijelaskan terpisah pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri Mho dengan pengamanan kestabilan sistem tenaga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel lingkaran Mho Zona 3 sebesar 300% saluran panjang tanpa memeriksa batas beban maksimum saluran.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh sudut karakteristik rele (RCA) terhadap sensitivitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pemilihan Relay Characteristic Angle (RCA) agar sesuai dengan sudut impedansi saluran θ_L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk memaksimalkan akurasi jangkauan dan cakupan resistif pada ujung saluran, RCA disetel sama atau mendekati sudut impedansi saluran θ_L (Sumber: IEEE Std C37.113-2015).</li>
    <li>Ketidaksesuaian RCA yang besar dapat membuat ujung saluran berada pada sisi melengkung lingkaran Mho sehingga jarak efektif berkurang sebesar faktor cos(RCA − θ_L) (Sumber: IEC 60255-121:2014).</li>
    <li>Rele numerik mengizinkan penyetelan RCA kontinu dalam rentang 30° hingga 90° dengan resolusi 1° (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_eff(θ_L) = Z_set · cos(RCA − θ_L) adalah jarak potong efektif lingkaran Mho di sepanjang garis saluran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek RCA: (1) hitung θ_L = arctan(X_1 / R_1) saluran, (2) setel RCA rele sama dengan θ_L (pembulatan derajat terdekat), (3) evaluasi penurunan reach jika terjadi deviasi sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran memiliki θ_L = 78°, namun teknisi menyetel RCA = 60° dengan Z_set = 15 Ω. Jangkauan efektif tepat di sepanjang garis saluran menyusut menjadi 15 × cos(78° − 60°) = 15 × cos(18°) = 14,27 Ω (berkurang 4,9%). Latihan 4.5: hitung jangkauan efektif jika Z_set = 20 Ω, θ_L = 82°, dan RCA disetel 70°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi sudut torsi maksimum pada rele elektromekanis induksi tua.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup konstruksi Mho dan menjadi pembanding terhadap karakteristik sudut kotak pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai RCA bawaan pabrik 60° secara seragam untuk seluruh saluran SUTT/SUTET yang bersudut 78°–85°.</p>
  </details>
  <details>
  <summary><h3>F. Uji verifikasi kurva Mho pada bidang R-X di laboratorium</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun metode pengujian tembakan titik (shot test) menggunakan alat uji injeksi sekunder (seperti Omicron CMC) sesuai IEC 60255-121:2014.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian karakteristik Mho dilakukan dengan menyuntikkan vektor arus-tegangan pada beberapa sudut (0°, 30°, 60°, RCA, 90°, dll.) melintasi garis batas lingkaran (Sumber: IEC 60255-121:2014).</li>
    <li>Standar IEC 60255-121:2014 memverifikasi toleransi akurasi jangkauan statis (umumnya ±5% pada titik dasar) (Sumber: IEC 60255-121:2014).</li>
    <li>Titik uji wajib mencakup area di dalam batas (95% reach — harus trip) dan di luar batas (105% reach — tidak boleh trip) (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_test_in = 0,95 × Z_batas; Z_test_out = 1,05 × Z_batas (untuk uji toleransi ±5%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur shot test Mho: (1) masukkan setting rele ke perangkat lunak alat uji, (2) tentukan minimal 8–12 titik sudut melingkari keliling Mho, (3) jalankan uji injeksi dan pastikan seluruh titik dalam trip sesuai waktu zona sementara titik luar tidak trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada uji Zona 1 dengan batas Z_1 = 10,0 Ω ∠ 78°, titik uji dalam (95%) pada sudut saluran adalah 9,5 Ω ∠ 78° (wajib trip ≤30 ms) dan titik uji luar (105%) adalah 10,5 Ω ∠ 78° (wajib tidak trip Zona 1). Latihan 4.6: hitung impedansi uji 95% dan 105% untuk verifikasi reach Zona 2 sebesar 18,4 Ω ∠ 80°.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan geometri titik uji teoretis pada kurva mho bidang R-X; prosedur pengujian shot test/ramp test praktis sesuai IEC 60255-121:2014 dibahas penuh di Bab 17B–17C. Tidak membahas detail konfigurasi makro perangkat lunak uji tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori geometri Mho dengan pengujian lapangan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji satu titik di tengah zona untuk menyimpulkan bahwa seluruh keliling lingkaran Mho akurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Karakteristik Reaktansi dan Quadrilateral (Poligonal)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan elemen reaktansi murni dan poligonal/quadrilateral yang mampu menyetel jangkauan reaktif (X) dan resistif (R) secara independen.</p>
  <details>
  <summary><h3>A. Prinsip karakteristik reaktansi murni (reactance element)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa garis batas horizontal X = X_set bebas dari pengaruh resistansi gangguan R_f murni.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik reaktansi murni berupa garis horizontal pada bidang R-X dengan persamaan X ≤ X_set (Sumber: IEEE Std C37.113-2015).</li>
    <li>Secara teoritis, penambahan resistansi gangguan murni R_f hanya menggeser titik ke kanan secara horizontal sehingga tidak mengubah nilai X (Sumber: IEEE Std C37.113-2015).</li>
    <li>Karena karakteristik reaktansi tidak memiliki batas arah alami, elemen ini wajib diawasi (supervised) oleh unit direksional atau starting Mho (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>X_app = |Z_app| · sin(φ) ≤ X_set.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek elemen reaktansi: (1) pastikan selalu dipasangkan dengan unit direksional (blinder arah), (2) hitung X_set = 0,80–0,85 × X_L1 untuk Zona 1, (3) evaluasi risiko kemiringan (tilting) akibat arus infeed.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran memiliki X_L1 = 10 Ω dan disetel Zona 1 X_set = 8,0 Ω. Apabila gangguan terjadi pada jarak 60% (X = 6,0 Ω) dengan resistansi busur sangat besar R_f = 15 Ω (tanpa tilting sudut), titik tetap berada di X = 6,0 Ω ≤ 8,0 Ω sehingga elemen reaktansi tetap trip tepat waktu. Latihan 5.1: sebutkan alasan utama mengapa elemen reaktansi murni tidak dapat berdiri sendiri tanpa pengawasan direksional.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail konstruksi rele reaktansi cangkir induksi tua.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian batas atas (top reactance line) bagi karakteristik Quadrilateral di Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan elemen reaktansi bekerja tanpa batas resistif kanan (blinder) sehingga berisiko trip oleh beban berat bersudut kecil.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi poligonal Quadrilateral (4 sisi independen)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan empat garis pembatas pada karakteristik Quadrilateral: batas reaktansi atas, blinder resistif kanan, garis direksional bawah, dan blinder kiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik Quadrilateral memungkinkan penyetelan independen antara jangkauan reaktif (X_set) dan jangkauan resistif (R_set) (Sumber: IEC 60255-121:2014).</li>
    <li>Bentuk ini sangat unggul pada saluran pendek di mana perbandingan panjang terhadap resistansi gangguan R_f sangat kecil (Sumber: IEEE Std C37.113-2015).</li>
    <li>Pengaturan batas resistif R_set dilakukan terpisah untuk loop fasa (R_ph) dan loop tanah (R_g) agar mampu menangkap gangguan pohon tanpa melanggar batas beban (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>X_set = jangkauan reaktif (Ω); R_ph = batas resistif fasa (Ω); R_g = batas resistif tanah (Ω); θ_dir = sudut kemiringan garis direksional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menggambar poligon Quadrilateral: (1) tarik garis atas pada X = X_set (dengan sedikit kemiringan droop bila perlu), (2) tarik batas kanan sejajar sudut saluran pada jarak R_set dari garis saluran, (3) tarik batas bawah direksional melalui titik asal (mis. −15° hingga −25°), (4) tutup sisi kiri untuk menjaga toleransi sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran pendek 5 km memiliki Z_1 = 0,4 + j2,0 Ω. Zona 1 disetel X_set = 1,6 Ω (80%). Dengan Mho biasa, cakupan resistif hanya sekitar 1 Ω. Dengan Quadrilateral, R_g dapat disetel independen hingga 6,0 Ω (3,75 × X_set) sehingga gangguan pohon 5 Ω di tengah saluran tetap terdeteksi Zona 1. Latihan 5.2: sebutkan keempat sisi pembentuk karakteristik Quadrilateral pada bidang R-X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi detail bentuk heksagonal atau poligon 6 sisi kustom.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif utama bagi lingkaran Mho pada saluran pendek (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel nilai R_g terlalu lebar (lebih dari 5 × X_set) tanpa memeriksa risiko overreach akibat kesalahan sudut CT/VT.</p>
  </details>
  <details>
  <summary><h3>C. Efek kemiringan garis reaktansi atas (reactance tilt angle)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana perbedaan fasa arus gardu lokal dan lawan memiringkan impedansi tampak dan mengapa batas atas Quadrilateral perlu dimiringkan (tilt).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika gardu pengirim mengekspor daya aktif ke gardu lawan, sudut arus gangguan lawan tertinggal sehingga ΔZ_Rf memiliki komponen reaktif negatif (terlihat lebih pendek → overreach) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Sebaliknya, saat menerima daya (impor), ΔZ_Rf memiliki komponen reaktif positif (terlihat lebih panjang → underreach) (Sumber: IEC 60255-121:2014).</li>
    <li>Untuk mencegah overreach pada gangguan resistif ujung saluran, garis reaktansi atas dimiringkan ke bawah (tilt angle θ_tilt, umumnya −3° hingga −7°) (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>X_tilt(R) = X_set − R · tan(|θ_tilt|).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek sudut tilt: (1) periksa arah aliran beban maksimum (ekspor vs impor), (2) hitung sudut deviasi arus infeed (δ_load), (3) aktifkan fitur auto-tilt dinamis atau setel sudut tilt statis negatif 3°–5°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: batas atas Zona 1 X_set = 8,0 Ω diberi kemiringan negatif θ_tilt = −5° (tan 5° = 0,0875). Pada gangguan resistif berjarak R = 10 Ω ke kanan, batas trip reaktif efektif turun menjadi X_eff = 8,0 − 10 × 0,0875 = 7,13 Ω sehingga mencegah overreach menuju gardu lawan saat ekspor daya besar. Latihan 5.3: hitung batas reaktif efektif pada R = 8 Ω jika X_set = 10 Ω dan diberikan sudut tilt negatif −4°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kalkulasi algoritma auto-tilt terpaten tiap pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi akurasi desain Zona 1 pada Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan garis atas Quadrilateral datar sempurna (0°) pada saluran pendek yang mengalirkan daya ekspor tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Batas rasio maksimum R_set / X_set terhadap galat sudut</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas keamanan rasio R_g/X_set agar ketidakakuratan sudut CT/VT (3°–5°) tidak menyebabkan gangguan di luar zona masuk ke poligon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat sudut pengukuran sebesar ε (gabungan CT, VT, dan rele) memutar titik impedansi gangguan luar sebesar sudut ε ke bawah masuk ke Zona 1 (Sumber: IEEE Std C37.113-2015).</li>
    <li>Untuk Zona 1 = 80% dengan galat sudut 3°, rasio maksimum R/X aman berkisar ~3,4 hingga 5,0 (Sumber: IEEE Std C37.113-2015).</li>
    <li>Makin besar jangkauan Zona 1 (mis. 85%) atau makin besar galat sudut (mis. 5°), batas aman R/X makin sempit (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔX_error = R · tan(ε); batas aman agar tidak overreach: X_set + R · tan(ε) ≤ X_L1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung batas R_max: (1) tentukan margin reaktansi tersisa (X_L1 − X_set), (2) estimasi galat sudut total ε (umumnya 3°–5°), (3) hitung R_max = (X_L1 − X_set) / tan(ε).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran memiliki X_L1 = 10,0 Ω dan Zona 1 disetel X_set = 8,0 Ω (margin 2,0 Ω). Dengan galat sudut total ε = 3° (tan 3° = 0,0524), batas resistif maksimum yang tidak overreach saat gangguan di bus lawan adalah R_max = 2,0 / 0,0524 = 38,2 Ω. Namun jika Zona 1 dinaikkan ke 85% (margin 1,5 Ω) dan galat ε = 5° (tan 5° = 0,0875), batas turun tajam menjadi 1,5 / 0,0875 = 17,1 Ω. Latihan 5.4: hitung R_max untuk saluran X_L1 = 12 Ω, Zona 1 = 85% (10,2 Ω), dan galat sudut ε = 4°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi galat sudut akibat saturasi inti CT transien.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas toleransi pengukuran instrumen (Bab 14) dengan geometri Quadrilateral.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlebar R_g hingga maksimum skala rele tanpa memperhitungkan putaran sudut akibat galat CT/VT.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan Mho vs Quadrilateral pada SUTT/SUTET</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kriteria rekayasa yang jelas kapan karakteristik Mho lebih tepat dibandingkan Quadrilateral atau kombinasi paralel keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mho sangat stabil, sederhana, dan ideal pada saluran menengah-panjang di mana impedansi saluran dominan terhadap resistansi gangguan (Sumber: IEEE Std C37.113-2015).</li>
    <li>Quadrilateral jauh lebih unggul pada saluran pendek (SIR tinggi) atau jaringan dengan resistansi gangguan tanah tinggi (hutan/tanah berbatu) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Banyak rele modern memungkinkan penggunaan Mho untuk gangguan fasa (21P) dan Quadrilateral untuk gangguan tanah (21G) secara bersamaan (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>21P = Phase distance element; 21G = Ground distance element.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi karakteristik: (1) hitung SIR dan rasio R_f/Z_L1, (2) jika saluran pendek/rawan gangguan pohon, pilih Quadrilateral minimal untuk 21G, (3) jika saluran panjang dengan beban berat, pertimbangkan Mho terpolarisasi + load blinder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada jaringan 150 kV PLN terdapat 2 segmen: Segmen A panjang 6 km melintasi kebun karet (R_f tinggi → 21G wajib Quadrilateral) dan Segmen B panjang 95 km SUTET 500 kV (SIR rendah, beban berat → 21P/21G memakai Mho dengan load blinder). Latihan 5.5: tentukan pilihan karakteristik terbaik (Mho vs Quadrilateral) untuk saluran distribusi/transmisi pendek 4 km melewati area pepohonan lebat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail karakteristik lensa atau tomahawk khusus kereta listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seri karakteristik bidang R-X dan memulai perhitungan praktis Zona 1, 2, 3 pada Bab 6–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penggunaan satu jenis karakteristik seragam untuk seluruh saluran tanpa meninjau panjang dan lingkungan saluran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perhitungan Reach dan Koordinasi Zona 1 (Instan)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan penentuan jangkauan Zona 1 (80–85% saluran), batas galat pengukuran CT/VT, waktu pemutusan tanpa tunda sengaja, serta pencegahan overreach.</p>
  <details>
  <summary><h3>A. Kriteria standar reach Zona 1 sebesar 80% hingga 85%</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan nilai jangkauan primer dan sekunder Zona 1 agar tidak pernah melewati bus gardu lawan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona 1 beroperasi seketika (tanpa tunda waktu sengaja, 0 ms) sehingga hanya boleh menjangkau 80–85% dari impedansi urutan positif saluran (Sumber: IEEE Std C37.113-2015).</li>
    <li>Margin 15–20% disediakan untuk menyerap akumulasi toleransi CT, VT, perhitungan impedansi saluran, dan kopling mutual (Sumber: IEC 60255-121:2014).</li>
    <li>Pada SUTT pendek atau saluran ber-CVT transien tinggi, batas konservatif 75–80% lebih disarankan (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_1_set = k_Z1 × Z_L1, dengan k_Z1 = 0,80 hingga 0,85.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) pastikan nilai Z_L1 primer akurat, (2) pilih k_Z1 = 0,80 untuk saluran paralel/CVT atau 0,85 untuk saluran tunggal terverifikasi, (3) konversikan ke sekunder memakai K_z = CTR/VTR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran tunggal 150 kV sepanjang 32 km memiliki Z_L1 = 13,4 Ω ∠ 79°. Dengan k_Z1 = 0,80, maka Z_1_pri = 0,80 × 13,4 = 10,72 Ω ∠ 79°. Jika CT 1.200/1 A dan VT 150 kV/110 V (K_z = 0,88), maka Z_1_sek = 10,72 × 0,88 = 9,43 Ω ∠ 79°. Latihan 6.1: hitung Z_1_pri dan Z_1_sek untuk saluran dengan Z_L1 = 18,0 Ω ∠ 80°, k_Z1 = 0,82, CT 1.600/1 A, dan VT 150.000/110 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi skema komunikasi pemutusan instan 100% (pilot protection).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi koordinasi Zona 2 pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel Zona 1 sebesar 100% saluran sehingga gangguan di saluran tetangga ikut trip secara serentak.</p>
  </details>
  <details>
  <summary><h3>B. Analisis anggaran galat gabungan CT, VT, dan parameter saluran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung secara kuantitatif margin keselamatan yang diperlukan agar probabilitas overreach mendekati nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat kumulatif terdiri atas akurasi inti CT (mis. ±3% pada 5P20), akurasi VT/CVT (±3%), toleransi perhitungan impedansi saluran (±5%), dan akurasi rele (±5%) (Sumber: IEC 60255-121:2014).</li>
    <li>Pendekatan akar jumlah kuadrat (RSS) memberikan estimasi realistis sekitar 8–10%, sedangkan penjumlahan aljabar terburuk mencapai 16% (Sumber: IEEE Std C37.113-2015).</li>
    <li>Data verifikasi aktual impedansi saluran (line impedance test) secara signifikan memperkecil ketidakpastian Z_L1 (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ε_RSS = √(ε_CT² + ε_VT² + ε_line² + ε_relay²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung margin: (1) kumpulkan toleransi masing-masing komponen, (2) hitung ε_RSS dan ε_max, (3) pilih k_Z1 ≤ 1 / (1 + ε_RSS + margin_keamanan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: jika ε_CT = 3%, ε_VT = 3%, ε_line = 5%, dan ε_relay = 5%, maka ε_RSS = √(9 + 9 + 25 + 25) = √68 = 8,25% (worst-case linier 16%). Agar tidak overreach dalam kondisi terburuk, k_Z1 aman adalah 1 / 1,16 = 0,86 → dibulatkan konservatif ke 0,80–0,85. Latihan 6.2: hitung ε_RSS jika uji saluran berhasil memangkas ε_line menjadi 2% sementara galat komponen lain tetap sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode uji ukur impedansi saluran saat pemadaman (off-line line test).</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas dasar teknis batas 80–85% dari Subbab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan margin toleransi CT/VT ketika menghitung setelan Zona 1 saluran baru.</p>
  </details>
  <details>
  <summary><h3>C. Waktu kerja Zona 1 dan total fault clearing time (FCT)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan komponen waktu mulai dari terjadinya gangguan hingga busur api di pemutus tenaga (PMT/CB) padam sempurna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu kerja internal rele numerik Zona 1 umumnya 15–30 ms (0,75–1,5 siklus pada 50 Hz) tergantung filter DFT dan transien (Sumber: IEC 60255-121:2014).</li>
    <li>Total Fault Clearing Time (FCT) adalah penjumlahan waktu kerja rele, waktu relai bantu/trip coil (5–10 ms), dan waktu buka PMT (40–60 ms pada 150 kV) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Pada SUTET 500 kV, standar kestabilan sistem umumnya menuntut total FCT di bawah 90–100 ms (Sumber: SPLN).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FCT = t_relay + t_aux + t_CB (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek FCT: (1) catat waktu operasi Zona 1 maksimum dari buku manual rele, (2) tambahkan waktu relai lockout/bantu bila ada, (3) tambahkan waktu buka PMT dari hasil uji serempak breaker analyzer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: suatu bay SUTET 500 kV memiliki t_relay = 20 ms, pengiriman langsung ke koil trip PMT tanpa relai bantu lambat (t_aux = 0 ms), dan waktu buka PMT 2 siklus = 40 ms. Total FCT = 20 + 40 = 60 ms (3 siklus 50 Hz), sangat aman di bawah batas kestabilan 100 ms. Latihan 6.3: hitung total FCT jika t_relay = 28 ms, t_aux = 12 ms, dan waktu buka PMT = 55 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi sudut kritis kestabilan transien pembangkit (CCT).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur penentuan waktu tunda Zona 2 di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan waktu kerja internal rele (20 ms) dengan total waktu pemutusan gangguan di sistem (FCT).</p>
  </details>
  <details>
  <summary><h3>D. Penanganan transient overreach akibat CVT dan komponen DC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana lonjakan transien pada trafo tegangan kapasitif (CVT) menyebabkan tegangan terukur jatuh sesaat dan membuat Zona 1 salah jangkau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada saluran bertegangan tinggi, CVT mengalami osilasi peredaman saat tegangan primer jatuh mendadak akibat gangguan di dekat ujung saluran (Sumber: IEEE Std C37.113-2015).</li>
    <li>Turunnya tegangan fundamental sesaat ini membuat rasio V/I tampak lebih kecil sehingga Zona 1 seolah menjangkau lebih jauh (transient overreach) (Sumber: IEC 60255-121:2014).</li>
    <li>Rele numerik modern menggunakan filter deteksi CVT atau penurunan reach otomatis sementara selama beberapa milidetik pertama (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SIR > 4 memperburuk rasio tegangan osilasi CVT terhadap sinyal fundamental gangguan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mitigasi CVT: (1) identifikasi penggunaan CVT (dibanding VT induktif murni), (2) periksa kurva transient overreach pada manual rele terhadap nilai SIR saluran, (3) aktifkan fitur CVT transient suppression bila tersedia dan pertimbangkan Zona 1 = 80%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran 150 kV pendek (SIR = 6) menggunakan CVT lama. Pada gangguan di 95% saluran (10% di luar batas Zona 1 = 85%), transien CVT menjatuhkan tegangan tampak 15% selama 12 ms pertama. Rele tanpa filter CVT dapat salah membaca impedansi sebagai 0,95 × 0,85 = 0,8075 (80,8%) sehingga Zona 1 salah trip! Dengan fitur filter CVT dan k_Z1 = 0,80, kondisi tersebut teratasi. Latihan 6.4: sebutkan dua faktor yang memperbesar risiko transient overreach CVT.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum penyesuaian faktor keamanan jangkauan Zona 1 pada SIR tinggi; mekanisme transien CVT dan simulasi dinamis dibahas penuh di Bab 14C dan 17D. Detail respons frekuensi CVT dibahas terpisah pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pertimbangan keamanan Zona 1 pada saluran pendek.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel Zona 1 di 85–90% pada saluran ber-SIR tinggi yang memakai CVT pasif tanpa mengaktifkan filter transien.</p>
  </details>
  <details>
  <summary><h3>E. Zona 1 terpisah pada saluran bercabang (teed line) dan kabel campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis penyesuaian jangkauan Zona 1 saat saluran terdiri atas kombinasi SUTT dan kabel bawah tanah (SKTT).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada saluran hibrida SUTT–SKTT, sudut impedansi kabel tanah jauh lebih kecil (~30°–50°) dibanding saluran udara (~78°–85°) sehingga impedansi total dihitung sebagai penjumlahan vektor (Sumber: IEEE Std C37.113-2015).</li>
    <li>Pada saluran bercabang (teed line), arus masuk dari cabang ketiga (infeed) membuat jarak ke gardu setelah percabangan terlihat lebih panjang (underreach) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Untuk mencegah overreach pada skenario cabang mati (outfeed/no-infeed), Zona 1 disetel 80% dari impedansi terkecil menuju gardu terdekat (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_total = Z_SUTT + Z_SKTT (penjumlahan vektor kompleks, bukan penjumlahan magnitudo skalar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung saluran hibrida: (1) hitung Z_SUTT = R_o + jX_o dan Z_SKTT = R_c + jX_c secara terpisah, (2) jumlahkan bagian riil dan imajiner untuk memperoleh Z_total dan θ_eff, (3) tetapkan Zona 1 ≤ 80% dari impedansi cabang terpendek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran 150 kV terdiri dari segmen SUTT 10 km (Z = 0,8 + j4,0 Ω) dan segmen SKTT 5 km (Z = 0,5 + j0,6 Ω). Penjumlahan vektor menghasilkan Z_total = 1,3 + j4,6 Ω (|Z| = 4,78 Ω ∠ 74,2°). Setelan Zona 1 (80%) adalah 3,82 Ω ∠ 74,2°. Latihan 6.5: hitung Z_total dan sudut efektif bila SUTT memiliki Z = 1,0 + j5,0 Ω dan SKTT memiliki Z = 0,6 + j0,8 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aturan pembatasan Zona 1 untuk saluran non-homogen umum; analisis detail perbedaan sudut dan arus charging saluran campuran SUTT–SKTT dibahas penuh di Bab 13E. Tidak membahas kalkulasi arus pengisian kabel panjang XLPE di atas 20 km.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis Zona 1 dan melangkah ke proteksi ujung saluran Zona 2 di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan magnitudo |Z_SUTT| + |Z_SKTT| secara skalar tanpa memperhitungkan perbedaan sudut saluran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perhitungan Reach dan Waktu Tunda Zona 2 (Cadangan Ujung Saluran)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan 100% panjang saluran terlindungi andal sekaligus bertindak sebagai cadangan lokal bagi bus gardu lawan dan sebagian saluran berikutnya.</p>
  <details>
  <summary><h3>A. Kriteria standar jangkauan Zona 2 (120% hingga 150%)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas bawah dan batas atas reach Zona 2 agar mencakup seluruh saluran plus bus lawan tanpa melanggar Zona 1 saluran terpendek berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona 2 wajib menjangkau minimal 120% dari impedansi saluran terlindungi (atau 100% Z_L1 + 50% Z_L2 terpendek) untuk menjamin cakupan 100% saluran meski terjadi ketidakpastian (Sumber: IEEE Std C37.113-2015).</li>
    <li>Batas atas Zona 2 umumnya dibatasi tidak melewati 100% Z_L1 + 80% Z_L2_pendek (batas Zona 1 saluran tetangga terpendek) agar tidak bertabrakan dengan Zona 1 gardu lawan (Sumber: IEC 60255-121:2014).</li>
    <li>Pada kondisi infeed di bus lawan, jangkauan efektif Zona 2 harus diperiksa agar tetap mencapai minimal 120% ujung saluran (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_2_min = max(1,20 × Z_L1, Z_L1 + 0,50 × Z_L2_min); Z_2_max = Z_L1 + 0,80 × Z_L2_min.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung Zona 2: (1) kumpulkan seluruh impedansi saluran yang terhubung ke bus lawan, (2) cari saluran terpendek Z_L2_min, (3) pastikan Z_2 berada di antara 120% Z_L1 dan batas koordinasi Zona 1 lawan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran utama memiliki Z_L1 = 15,0 Ω, dan di bus lawan terdapat dua saluran keluar dengan Z_L2a = 10,0 Ω (terpendek) dan Z_L2b = 25,0 Ω. Kriteria 120% menghasilkan 18,0 Ω; kriteria 100% + 50% Z_L2a menghasilkan 15 + 5 = 20,0 Ω; batas koordinasi 100% + 80% Z_L2a = 15 + 8 = 23,0 Ω. Maka setting optimal Zona 2 dipilih 20,0 Ω (133,3% Z_L1). Latihan 7.1: hitung rentang Z_2_min dan Z_2_max bila Z_L1 = 12 Ω dan Z_L2_min = 6 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail koordinasi dengan rele diferensial transformator di bus lawan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan koordinasi jarak dari Zona 1 (Bab 6) dan menjadi dasar batas Zona 3 (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel Zona 2 melewati 100% saluran tetangga yang sangat pendek sehingga waktu tunda 400 ms bertabrakan dengan Zona 2 lawan.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan waktu tunda (time grading) Zona 2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan waktu tunda t_Z2 agar rele Zona 1 gardu lawan sempat memutus gangguan pada salurannya sebelum Zona 2 gardu lokal bereaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu tunda Zona 2 merupakan penjumlahan waktu FCT Zona 1 saluran lawan ditambah margin keamanan selektivitas (grading margin) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Pada jaringan transmisi modern SUTT/SUTET, waktu tunda Zona 2 umumnya berada di rentang 300 ms hingga 500 ms (0,3–0,5 s, standar umum 0,4 s di PLN) (Sumber: SPLN).</li>
    <li>Untuk saluran yang sangat pendek di mana Zona 2 melompati bus lawan ke beberapa seksi pendek, waktu tunda mungkin perlu dinaikkan agar tetap selektif (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_Z2 = t_Z1_relay + t_CB_lawan + t_reset_relay + t_margin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung waktu tunda: (1) pastikan FCT maksimum gardu lawan (mis. 100 ms), (2) tambahkan waktu reset rele (20–30 ms) dan margin error/keamanan (150–200 ms), (3) bulatkan ke angka standar operasional (umumnya 0,40 s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada gardu lawan, t_Z1_relay = 25 ms, t_CB_lawan = 60 ms, t_reset = 25 ms, dan margin selektivitas ditetapkan 200 ms. Maka t_Z2 = 25 + 60 + 25 + 200 = 310 ms → dibulatkan praktis ke 0,35 s atau 0,40 s. Latihan 7.2: hitung t_Z2 bila gardu lawan memakai PMT tua dengan waktu buka 85 ms, t_relay = 30 ms, t_reset = 30 ms, dan margin 180 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika Zone 2 acceleration (dibahas pada skema pilot terpisah di luar cakupan buku ini).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin selektivitas waktu antar-gardu untuk semua gangguan di 20% ujung saluran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel t_Z2 terlalu cepat (mis. 150 ms) yang mengakibatkan Zona 2 ikut trip saat PMT lawan baru saja mulai membuka kontak.</p>
  </details>
  <details>
  <summary><h3>C. Dampak arus infeed di bus lawan terhadap jangkauan Zona 2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung efek pembesaran impedansi tampak akibat tambahan arus gangguan dari gardu ketiga yang masuk ke bus lawan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika gangguan terjadi pada saluran berikutnya (Z_L2), arus total gangguan adalah jumlah arus dari gardu lokal (I_L1) dan arus infeed lain (I_infeed) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Akibatnya tegangan jatuh di Z_L2 menjadi lebih besar sehingga rele lokal melihat saluran Z_L2 seolah lebih panjang sebesar faktor k_infeed = 1 + (I_infeed / I_L1) (Sumber: IEC 60255-121:2014).</li>
    <li>Saat memeriksa batas maksimum overreach Zona 2, selalu gunakan kondisi infeed minimum; saat memeriksa cakupan ujung saluran, gunakan kondisi infeed maksimum (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_app = Z_L1 + k_infeed · m · Z_L2, dengan k_infeed = (I_L1 + I_infeed) / I_L1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung dengan infeed: (1) peroleh arus kontribusi gardu lokal I_L1 dan total I_total dari studi hubung singkat, (2) hitung k_infeed = I_total / I_L1, (3) pastikan pada kondisi k_infeed maksimum, Zona 2 tidak menembus Zona 1 lawan (bila tanpa infeed pun aman).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Z_L1 = 10 Ω, Z_L2 = 8 Ω. Pada gangguan di 50% Z_L2 (m = 0,5), arus dari lokal I_L1 = 1.500 A dan arus infeed dari pembangkit lokal lawan I_infeed = 1.500 A (k_infeed = 2,0). Impedansi tampak bagi rele lokal menjadi Z_app = 10 + 2,0 × (0,5 × 8) = 10 + 8 = 18 Ω (bukan 14 Ω!). Latihan 7.3: hitung impedansi tampak Z_app bila Z_L1 = 12 Ω, Z_L2 = 10 Ω, m = 0,4, I_L1 = 1.000 A, dan I_infeed = 2.000 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada konsep dasar infeed bus lawan untuk Zona 2; perhitungan k_in/k_out pada saluran tiga terminal dan gardu tap dibahas penuh di Bab 11A–11D. Tidak membahas detail kalkulasi faktor outfeed pada saluran berkapasitas besar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas pengaruh jaringan bermata jala pada perhitungan Zona 2 dan Zona 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koordinasi Zona 2 hanya dengan rumus sederhana Z_L1 + 0,5·Z_L2 tanpa mengecek arus infeed minimum saat salah satu saluran lawan keluar.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Zona 2 terhadap proteksi transformator di bus lawan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan Zona 2 rele jarak tidak salah jangkau menembus sisi tegangan menengah/rendah transformator tenaga gardu lawan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada ujung saluran yang langsung terhubung ke trafo tenaga (bukan bus dengan banyak saluran), Zona 2 disetel agar tidak melampaui 70–80% impedansi transformator (Sumber: IEEE Std C37.113-2015).</li>
    <li>Jika impedansi trafo sangat kecil, jangkauan Zona 2 yang melompat ke sisi sekunder trafo akan menabrak rele arus lebih (OCR) penyulang distribusi (Sumber: IEC 60255-121:2014).</li>
    <li>Koordinasi waktu t_Z2 (400 ms) harus diperiksa terhadap waktu kerja rele diferensial trafo (instan) maupun cadangan OCR trafo (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_trafo_pri = (Z_% / 100) × (V_LL² / S_trafo).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek penetrasi trafo: (1) hitung impedansi trafo dalam Ω primer pada sisi tegangan tinggi, (2) bandingkan Z_2 dengan Z_L1 + 0,8 × Z_trafo_pri, (3) pastikan waktu kerja t_Z2 selektif terhadap proteksi trafo.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: trafo 150/20 kV berdaya 60 MVA memiliki impedansi 12%. Nilai impedansinya di sisi 150 kV adalah Z_trafo = 0,12 × (150² / 60) = 0,12 × 375 = 45,0 Ω. Karena 45 Ω jauh lebih besar dari saluran 150 kV pada umumnya (10–20 Ω), Zona 2 (mis. 18 Ω pada saluran 15 Ω) hanya menembus 3/45 = 6,7% ke dalam belitan trafo — sangat aman! Latihan 7.4: hitung impedansi primer sisi 150 kV untuk trafo 30 MVA dengan Z_% = 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kalkulasi rele diferensial trafo (dibahas pada Blueprint Buku 44).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem transmisi dengan batas proteksi trafo gardu induk.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perhitungan impedansi trafo saat ujung saluran berakhir pada gardu tap-off bertrafo tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi cakupan resistif dan keandalan Zona 2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana batas resistif Zona 2 umumnya disetel lebih lebar dari Zona 1 untuk melindungi gangguan resistif lambat di seluruh saluran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada karakteristik Quadrilateral, jangkauan resistif Zona 2 disetel minimal sama atau sedikit lebih besar daripada Zona 1 untuk menutupi gangguan pohon beresistansi tinggi di 20% ujung saluran (Sumber: IEC 60255-121:2014).</li>
    <li>Batas maksimum R_set Zona 2 tetap wajib dibatasi agar tidak menyentuh daerah beban normal (load encroachment) pada kondisi darurat (Sumber: IEEE Std C37.113-2015).</li>
    <li>Evaluasi koordinasi beban harus selalu memakai sudut faktor daya terburuk (mis. cos φ = 0,85 → 31,8°) (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_load_min = V_min² / S_max; batas aman R_Z2_max ≤ 0,8 × Z_load_min · cos(φ_load).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek batas R_Z2: (1) hitung Z_load_min darurat, (2) tentukan jarak horizontal aman hingga proyeksi beban, (3) pastikan R_Z2 berada di sebelah kiri batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada kondisi darurat, proyeksi resistansi beban minimum bernilai 45 Ω. Dengan margin keamanan 20%, batas resistif maksimum Zona 2 adalah 0,80 × 45 = 36 Ω. Bila Z_2 disetel X = 18 Ω dan R_g = 22 Ω, masih terdapat margin aman 14 Ω terhadap titik beban puncak. Latihan 7.5: hitung batas maksimum R_Z2 bila Z_load_min = 60 Ω pada sudut beban 30° dengan faktor keamanan 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari tumpang tindih dengan bahasan detail Zona 3 pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis pengamanan cadangan jauh Zona 3 di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel batas resistif Zona 2 selebar mungkin tanpa mengecek posisi titik impedansi beban darurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perhitungan Reach dan Waktu Tunda Zona 3 (Cadangan Jauh)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan Zona 3 sebagai cadangan jauh penuh bagi saluran berikutnya beserta mitigasi risiko salah kerja akibat beban berat.</p>
  <details>
  <summary><h3>A. Kriteria reach Zona 3 (100% saluran + 100%–120% saluran terpanjang berikutnya)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan nilai jangkauan cadangan jauh agar seluruh gangguan di gardu tetangga terlindungi apabila proteksi lokal di sana gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona 3 secara klasik disetel untuk mencakup 100% saluran terlindungi ditambah 100% hingga 120% dari saluran tetangga terpanjang di bus lawan (Sumber: IEEE Std C37.113-2015).</li>
    <li>Apabila terdapat arus infeed besar di bus lawan, angka teoritis tanpa batas sering kali menjadi sangat besar sehingga harus dibatasi oleh impedansi beban minimum (loadability) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Banyak utilitas modern menonaktifkan atau mempersempit Zona 3 arah depan demi mencegah kegagalan kaskade (blackout) seperti kasus historis blackout 2003 (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_3_set = Z_L1 + 1,2 × Z_L2_max (tanpa infeed) atau dibatasi Z_3_max ≤ Z_load_aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain Zona 3: (1) identifikasi saluran terpanjang Z_L2_max di bus lawan, (2) hitung nilai ideal Z_L1 + 1,2·Z_L2_max, (3) uji terhadap batas load encroachment NERC/IEEE; bila melanggar, terapkan load blinder atau batasi reach.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran utama Z_L1 = 15 Ω terhubung di bus lawan dengan saluran terpanjang Z_L2_max = 20 Ω. Kebutuhan ideal Zona 3 adalah 15 + (1,2 × 20) = 39 Ω ∠ 79°. Bila impedansi beban minimum darurat adalah 48 Ω, maka 39 Ω masih memiliki margin aman terhadap beban puncak. Latihan 8.1: hitung Z_3_ideal bila Z_L1 = 18 Ω dan Z_L2_max = 35 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail skema System Integrity Protection Scheme (SIPS).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan hierarki pengamanan dari Zona 2 (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus Z_L1 + 1,2·Z_L2_max secara membabi buta pada jaringan saluran panjang tanpa memeriksa batas loadability.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan waktu tunda (time grading) Zona 3</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu tunda Zona 3 agar selalu berada di atas waktu kerja Zona 2 saluran berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu tunda Zona 3 disetel lebih lambat dari waktu kerja Zona 2 ditambah waktu buka PMT dan margin selektivitas (Sumber: IEEE Std C37.113-2015).</li>
    <li>Rentang standar waktu tunda Zona 3 di jaringan SUTT/SUTET adalah 0,8 s hingga 1,5 s (umumnya 1,0 s atau 1,2 s) (Sumber: SPLN).</li>
    <li>Margin waktu antar-zona yang cukup besar (minimal 0,4–0,5 s) melindungi dari variasi reset rele dan waktu buka PMT cadangan (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_Z3 = t_Z2_lawan + t_CB_lawan + t_margin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung waktu Zona 3: (1) pastikan t_Z2 maksimum pada gardu lawan (mis. 0,40 s), (2) tambahkan waktu buka PMT lawan (0,06–0,08 s) dan margin 0,40–0,50 s, (3) bulatkan ke angka standar 1,0–1,2 s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: jika t_Z2_lawan = 0,40 s, t_CB = 0,06 s, dan margin keamanan diambil 0,50 s, maka t_Z3 = 0,40 + 0,06 + 0,50 = 0,96 s → disetel 1,0 s. Latihan 8.2: hitung waktu tunda minimum Zona 3 bila t_Z2_lawan = 0,50 s, t_CB = 0,08 s, dan margin = 0,45 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koordinasi waktu tunda dengan proteksi under-voltage atau over-excitation generator.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin selektivitas temporal tiga lapis (Z1 = 0 s, Z2 = 0,4 s, Z3 = 1,0 s).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel t_Z3 terlalu dekat dengan t_Z2 (mis. 0,5 s vs 0,4 s) sehingga memicu trip serentak.</p>
  </details>
  <details>
  <summary><h3>C. Penerapan Zona 3 arah belakang (reverse zone) sebagai cadangan bus lokal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan membalikkan arah Zona 3 (Offset atau Reverse Zone) untuk melindungi busbar gardu lokal saat proteksi busbar gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona 3 arah belakang (Zone 3R / Zone 4) memantau gangguan pada busbar gardu induk lokal dan transformator terdekat (Sumber: IEEE Std C37.113-2015).</li>
    <li>Jangkauan mundur umumnya disetel 15–25% dari impedansi saluran terlindungi dengan waktu tunda 0,8–1,2 s (Sumber: IEC 60255-121:2014).</li>
    <li>Konfigurasi ini bebas risiko load encroachment arah depan dan tidak membahayakan kestabilan jaringan saat beban ekspor berat (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_3R = 0,20 × Z_L1 ∠ (θ_L + 180°) untuk zona mundur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain Zona 3 reverse: (1) pastikan tidak melebihi batas belakang saluran terpendek di belakang bus (jika bukan bus buntu), (2) gunakan waktu tunda ≥0,8 s agar proteksi busbar utama (instan) tetap prioritas, (3) dokumentasikan di lembar setting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran 150 kV memiliki Z_L1 = 15 Ω ∠ 79°. Zona cadangan mundur disetel 20% × 15 = 3,0 Ω pada sudut 79° + 180° = 259° (kuadran ketiga) dengan waktu tunda 1,0 s. Latihan 8.3: hitung magnitudo dan sudut Z_3R untuk saluran dengan Z_L1 = 22 Ω ∠ 80° menggunakan jangkauan mundur 25%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail skema pemblokiran pilot (blocking zone).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep Offset Mho (Bab 4.C) ke aplikasi praktis gardu induk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel waktu tunda zona mundur terlalu cepat sehingga trip bersamaan dengan gangguan saluran lain di belakang bus.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria loadability Zona 3 dan standar pencegahan blackout</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas daya beban maksimum agar Zona 3 tidak salah kerja pada skenario beban puncak darurat N-1 (150% rating beban).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasca-blackout besar Amerika Utara 2003, standar industri seperti NERC PRC-023 membatasi Zona 3 agar tidak trip pada beban 150% arus termal kontinu saluran pada tegangan 0,85 p.u. (Sumber: IEEE Std C37.113-2015).</li>
    <li>Evaluasi loadability dilakukan pada sudut daya 30° (faktor daya 0,866 lagging) sebagai skenario darurat realistis (Sumber: IEEE Std C37.113-2015).</li>
    <li>Jika lingkaran Zona 3 memotong titik beban tersebut, wajib dipasang load blinder atau karakteristik lenticular (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_load_darurat = 1,5 × I_rating_termal; Z_NERC = (0,85 · V_LL) / (√3 · I_load_darurat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji loadability: (1) hitung Z_NERC pada 0,85 V_nom dan 1,5 I_rating, (2) plot koordinat (Z_NERC ∠ 30°) pada diagram R-X, (3) verifikasi titik tersebut berada di luar batas trip Zona 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran 150 kV berkapasitas termal I_rating = 1.000 A memiliki arus uji darurat 1,5 × 1.000 = 1.500 A. Pada tegangan turun 0,85 × 150 kV = 127,5 kV, impedansi beban uji adalah Z_NERC = 127.500 / (√3 × 1.500) = 49,07 Ω primer. Pada sudut 30°, koordinatnya (42,5 Ω, 24,5 Ω) wajib di luar batas trip Zona 3. Latihan 8.4: hitung nilai Z_NERC untuk saluran 500 kV dengan I_rating = 2.000 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi penjadwalan ulang pembangkit oleh pusat pengatur beban (dispatcher).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan teknis load blinder di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi tegangan turun 85% saat mengecek load encroachment (hanya memakai tegangan nominal 100%).</p>
  </details>
  <details>
  <summary><h3>E. Zona tambahan (Zona 4 dan Zona 5) pada rele numerik modern</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fleksibilitas rele jarak numerik yang menyediakan 4 hingga 5 zona independen untuk kebutuhan cadangan lokal dan deteksi gangguan arah mundur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele numerik modern menurut IEC 60255-121:2014 umumnya memiliki minimal 4 zona jarak (Z1, Z2, Z3 maju, dan Z4 mundur) ditambah satu zona starting/overreach (Sumber: IEC 60255-121:2014).</li>
    <li>Zona 4 arah mundur sering dimanfaatkan sebagai detektor gangguan busbar atau elemen pengawas arus balik pada saluran paralel (Sumber: IEEE Std C37.113-2015).</li>
    <li>Waktu tunda yang tersedia memungkinkan pemisahan jelas antara fungsi cadangan lokal dan cadangan jauh (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z1 = instan depan; Z2 = 0,4 s depan; Z3 = 1,0 s depan; Z4 = 0,8–1,2 s mundur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penamaan zona: (1) pastikan dokumentasi setting menyebutkan arah (forward/reverse) secara eksplisit pada setiap zona, (2) verifikasi logika trip matriks agar Zona 4 terhubung benar ke PMT lokal, (3) simpan cadangan Zona 5 bila tidak dipakai (disabled).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada gardu induk 150 kV modern, rele disetel: Z1 = 80% (0 s, Fwd), Z2 = 125% (0,4 s, Fwd), Z3 = 180% (1,0 s, Fwd dengan load blinder), dan Z4 = 25% (1,0 s, Rev). Keempat zona memberikan perlindungan menyeluruh tanpa konflik. Latihan 8.5: susun tabel singkat berisi arah, estimasi reach (%), dan waktu tunda tipikal untuk Z1, Z2, Z3, dan Z4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika komunikasi pilot yang memakai zona tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seri perhitungan zona inti (Bab 6–8) dan melangkah ke fenomena khusus gangguan & operasi (Bab 9–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan zona cadangan tambahan tanpa menghubungkannya dengan benar ke logika trip/alarm atau salah memilih arah forward/reverse.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kinerja Rele Jarak pada Berbagai Jenis Gangguan Sistem Tenaga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis respons keenam loop pengukuran impedansi saat terjadi gangguan 3-fasa, fasa-ke-fasa, dua fasa ke tanah, serta satu fasa ke tanah.</p>
  <details>
  <summary><h3>A. Gangguan tiga fasa simetris (ABC / ABCG)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa seluruh loop fasa dan tanah bekerja serempak membaca tepat impedansi urutan positif Z_1 pada gangguan tiga fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat gangguan tiga fasa seimbang terjadi pada jarak m, seluruh arus simetris tanpa komponen urutan nol (I_0 = 0) sehingga loop AB, BC, CA maupun AG, BG, CG semuanya mengukur m·Z_1 (Sumber: IEEE Std C37.113-2015).</li>
    <li>Tegangan fasa di titik gangguan jatuh ke nol sehingga untuk gangguan dekat gardu (close-in) diwajibkan adanya tegangan memori (Sumber: IEC 60255-121:2014).</li>
    <li>Rele biasanya memastikan tripping 3-kutub (three-pole trip) karena seluruh fasa mengalami gangguan (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_A + I_B + I_C = 0; Z_AB = Z_BC = Z_CA = m · Z_1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi loop ABC: (1) periksa arus ketiga fasa sama besar dan beda fasa 120°, (2) verifikasi nilai Z_ukur keenam loop identik dengan jarak gangguan m·Z_1, (3) pastikan output trip 3-fasa aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: saluran memiliki Z_1 = 15 Ω ∠ 80° dan gangguan 3-fasa terjadi di 40% saluran (m = 0,4). Tegangan antar-fasa V_AB = 600 V ∠ 80° dan I_A − I_B = 100 A ∠ 0°. Loop AB membaca tepat 600 / 100 = 6,0 Ω ∠ 80° (0,4 × 15 Ω → tepat di dalam Zona 1). Latihan 9.1: jelaskan mengapa komponen faktor kompensasi k_0 tidak memengaruhi pengukuran loop AG saat terjadi gangguan 3-fasa simetris sempurna.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail koordinasi auto-reclose 3-fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kasus acuan paling sederhana sebelum gangguan tidak simetris di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gangguan 3-fasa tidak pernah berbahaya bagi arah rele karena tegangan fasa-fasa pasti tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Gangguan fasa-ke-fasa (AB, BC, CA) tanpa tanah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mengapa loop antar-fasa terganggu membaca tepat m·Z_1 sedangkan loop fasa-tanah dan loop sehat membaca jauh lebih besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan AB solid, tegangan V_A − V_B = m · Z_1 · (I_A − I_B) sehingga loop AB langsung membaca jarak akurat tanpa membutuhkan k_0 (Sumber: IEEE Std C37.113-2015).</li>
    <li>Busur api antar-fasa menambahkan resistansi busur R_arc yang dibagi dua ke dalam impedansi tampak fasa-fasa (m·Z_1 + R_arc/2) (Sumber: IEC 60255-121:2014).</li>
    <li>Loop fasa sehat (CA, BC) membaca nilai impedansi jauh lebih besar di luar batas Zona 1 sehingga selektivitas fasa terjaga (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_AB = (V_A − V_B) / (I_A − I_B) = m · Z_1 + (R_f / 2) untuk gangguan AB dengan resistansi busur R_f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis gangguan AB: (1) pastikan I_res ≈ 0 (tidak melibatkan tanah), (2) cek loop AB menunjukkan nilai terendah mendekati m·Z_1, (3) pastikan loop BC dan CA berada di luar batas trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada gangguan AB di 60% saluran (Z_1 = 10 Ω ∠ 80° → m·Z_1 = 6,0 Ω) dengan resistansi busur R_f = 2,0 Ω, loop AB membaca 6,0 ∠ 80° + 1,0 ∠ 0° Ω (tambahan komponen resistif 1,0 Ω). Latihan 9.2: hitung impedansi tampak loop AB bila gangguan terjadi di 50% saluran (Z_1 = 16 Ω ∠ 75°) dengan R_f = 3,0 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi empiris panjang busur api Warrington secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas keunggulan loop ΔV/ΔI pada gangguan tidak simetris.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai loop AG untuk menilai lokasi gangguan fasa-ke-fasa AB yang tidak menyentuh tanah.</p>
  </details>
  <details>
  <summary><h3>C. Gangguan satu fasa ke tanah (AG, BG, CG)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan akurasi loop fasa-ke-tanah berkompensasi k_0 dan potensi pengaruh arus beban terhadap fasa sehat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan AG, loop AG mengukur V_A / (I_A + k_0 · I_res) yang secara teoritis tepat sama dengan m · Z_1 (Sumber: IEEE Std C37.113-2015).</li>
    <li>Di saluran udara SUTT/SUTET, sekitar 70–85% dari seluruh gangguan merupakan gangguan satu fasa ke tanah akibat sambaran petir atau pohon (Sumber: SPLN).</li>
    <li>Kelebihan rele jarak modern adalah mendukung single-pole tripping pada gangguan AG sehingga dua fasa sehat tetap mengalirkan daya sementara busur tanah padam (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_AG = V_A / (I_A + k_0 · 3·I_0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi gangguan AG: (1) cek kemunculan arus urutan nol 3·I_0 signifikan, (2) verifikasi kompensasi k_0 telah aktif pada rele, (3) pastikan hanya fasa A yang melakukan seleksi fasa untuk single-pole trip (bila diaktifkan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: gangguan AG di 70% saluran (Z_1 = 10 Ω ∠ 78°, k_0 = 0,68) menghasilkan arus fasa I_A = 1.200 A dan arus residual 3·I_0 = 1.000 A (sefasa). Arus kompensasi loop adalah 1.200 + 0,68 × 1.000 = 1.880 A. Tegangan terukur V_A = 7,0 × 1.880 = 13.160 V. Loop AG tepat membaca 13.160 / 1.880 = 7,0 Ω (70%). Latihan 9.3: hitung arus kompensasi loop AG jika I_A = 900 A, 3·I_0 = 750 A, dan k_0 = 0,72.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail koordinasi dead-time auto-reclose 1-kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan secara nyata penurunan faktor k_0 dari Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung impedansi gangguan AG dari V_A / I_A tanpa menambahkan suku k_0 · 3·I_0.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan dua fasa ke tanah (ABG, BCG, CAG)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan interaksi antara loop antar-fasa (AB) dan kedua loop tanah (AG, BG) saat terjadi gangguan ganda dua fasa menyentuh tanah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan ABG, loop AB tetap membaca tepat m · Z_1 karena perbedaan tegangan dan arus kedua fasa meniadakan komponen urutan nol (Sumber: IEEE Std C37.113-2015).</li>
    <li>Resistansi tanah di titik gangguan membuat pembacaan loop AG dan BG sedikit bergeser akibat faktor arus urutan nol (Sumber: IEC 60255-121:2014).</li>
    <li>Rele jarak yang baik memastikan tidak terjadi overreach pada fasa sehat maupun salah identifikasi fasa saat gangguan ABG (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_AB = (V_A − V_B) / (I_A − I_B) tetap independen terhadap resistansi tanah R_g pada gangguan ABG.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi ABG: (1) pastikan logika fasa selektor mengenali dua fasa terganggu (A dan B) serta arus residual 3·I_0, (2) bandingkan hasil pengukuran Z_AB terhadap Z_AG dan Z_BG, (3) pastikan keluaran rele memicu trip 3-fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada gangguan ABG di 50% saluran (m·Z_1 = 6,0 Ω ∠ 78°), loop AB membaca akurat 6,0 Ω ∠ 78° sementara loop AG dan BG mungkin sedikit bergeser menjadi 6,4 Ω akibat resistansi kaki menara 2 Ω. Rele tetap memutus tepat waktu melalui Zona 1 loop AB. Latihan 9.4: mengapa pada gangguan dua fasa ke tanah (ABG) perintah trip wajib 3-kutub dan bukan 1-kutub?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail gangguan cross-country (dua gangguan tanah berbeda fasa di lokasi berbeda).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi seluruh spektrum 10 jenis gangguan hubung singkat sistem tenaga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gangguan dua fasa ke tanah hanya dapat diukur oleh loop tanah (AG/BG) dan mengabaikan loop AB.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan fasa (phase selection) dan pencegahan salah trip fasa sehat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana algoritma rele mencegah loop fasa sehat ikut mengalami overreach selama gangguan asimetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat gangguan AG terjadi, loop antar-fasa AB dan CA serta loop BG/CG tetap terpapar arus beban dan pergeseran tegangan fasa sehat (Sumber: IEEE Std C37.113-2015).</li>
    <li>Tanpa fasa selektor yang handal, loop BG/CG dapat salah membaca jarak terlalu pendek (under-impedance) dan memicu trip 3-fasa pada gangguan yang seharusnya hanya 1-fasa (Sumber: IEC 60255-121:2014).</li>
    <li>Algoritma modern menggunakan perbandingan sudut antara komponen urutan negatif (I_2) dan urutan nol (I_0) untuk mengunci fasa terganggu secara presisi (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔI_2 = arus urutan negatif; ΔI_0 = arus urutan nol. Pada gangguan AG, I_2 dan I_0 berada dalam satu fasa (beda sudut ~0°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji fasa selektor: (1) periksa log rekaman gangguan (fault recorder) apakah fasa yang ditampilkan sesuai arus gangguan terbesar, (2) pastikan sudut I_2 terhadap I_0 terverifikasi di mode injeksi uji, (3) evaluasi jika terjadi trip 3-kutub tak diinginkan pada gangguan 1-fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada gangguan BG di saluran 150 kV, arus urutan negatif I_2 dan arus urutan nol I_0 pada fasa referensi A berbeda sudut sekitar −120°, sedangkan pada referensi fasa B sudut keduanya hampir 0°. Fasa selektor langsung mengunci fasa B sehingga hanya loop BG yang diizinkan trip 1-kutub. Latihan 9.5: sebutkan dampak operasional bagi sistem SUTET 500 kV jika fasa selektor gagal dan memutus 3-fasa pada gangguan 1-fasa sementara.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail algoritma neural-network eksperimental untuk fasa selektor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keenam loop pengukuran ke aplikasi pemutusan 1-kutub SUTET.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua loop yang masuk batas Zona 1 saat gangguan 1-fasa pasti mengalami gangguan fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perbandingan Kinerja Rele Jarak Statis, Elektromekanis, dan Numerik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melacak evolusi perangkat keras rele jarak dari tipe elektromekanis dan statis analog menuju platform numerik modern berbasis mikroprosesor.</p>
  <details>
  <summary><h3>A. Rele jarak elektromekanis (mangkuk induksi dan beam balance)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meninjau prinsip torsi magnetik pada rele Mho elektromekanis klasik beserta keterbatasan beban VA CT/VT yang tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele elektromekanis klasik menggunakan mekanisme cangkir induksi (induction cup) untuk menghasilkan torsi operasi dan torsi penahan yang sebanding dengan fasa tegangan-arus (Sumber: IEEE Std C37.113-2015).</li>
    <li>Konsumsi daya beban (burden) pada sekunder CT dan VT relatif besar (puluhan VA) sehingga menuntut ukuran inti CT/VT yang besar (Sumber: IEEE Std C37.113-2015).</li>
    <li>Keterbatasan mekanis mencakup keausan bantalan, tidak adanya pencatat gangguan internal (disturbance recorder), dan kebutuhan pemeliharaan kalibrasi berkala (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T_net = K_1 · V · I · cos(φ − θ) − K_2 · V² − K_s adalah persamaan torsi dasar rele Mho elektromekanis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeliharaan aset lama: (1) pastikan kalibrasi pegas dan kontak fisik sesuai jadwal, (2) evaluasi rencana peremajaan ke rele numerik saat beban CT sudah kritis, (3) simpan data setelan tap/torsi asli sebelum pengujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: apabila sebuah rele elektromekanis membebani sekunder CT 1 A sebesar S_b = 10 VA, maka impedansi beban tambahan pada kabel sekunder adalah Z_b = 10 / 1² = 10 Ω (jauh lebih besar dari rele numerik yang hanya 0,1 VA atau 0,1 Ω!). Latihan 10.1: hitung impedansi beban sekunder Z_b (Ω) untuk rele CT 5 A yang memiliki rating burden 15 VA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail perbaikan mekanis jewel bearing rele antik.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan konteks transisi teknologi bagi tim pemeliharaan gardu induk lama.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti CT rasio baru yang memiliki rating VA kecil namun tetap memasangnya ke rele elektromekanis ber-burden besar.</p>
  </details>
  <details>
  <summary><h3>B. Rele jarak statis (analog elektronik) dan era pembanding fasa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan kecepatan operasi dan fleksibilitas karakteristik pada rele statis generasi 1970–1990-an.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele statis menggantikan mekanisme torsi mekanis dengan rangkaian pembanding fasa (phase comparator) dan amplitudo elektronik berbasis transistor/op-amp (Sumber: IEEE Std C37.113-2015).</li>
    <li>Waktu kerja membaik drastis dan burden CT/VT turun signifikan dibanding tipe elektromekanis (Sumber: IEC 60255-121:2014).</li>
    <li>Kelemahannya meliputi pergeseran nilai komponen analog (drift) akibat suhu serta kerentanan terhadap interferensi elektromagnetik gardu bila tanpa perisai memadai (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Phase comparator membandingkan durasi koinsidensi dua sinyal masukan; sudut koinsidensi ≥90° menghasilkan perintah trip.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek aset statis: (1) periksa kestabilan catu daya DC bantu (110 V DC), (2) lakukan pengujian berkala pergeseran batas kurva Mho/Quad terhadap suhu ruang, (3) pastikan tidak ada kapasitor elektrolit papan daya yang menua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada pembanding fasa 90° untuk Mho, dua sinyal S_1 = V_r dan S_2 = I_r · Z_set − V_r dibandingkan sudutnya. Tepat pada keliling lingkaran Mho, sudut antara S_1 dan S_2 bernilai tepat 90° (durasi tumpang tindih 5 ms pada 50 Hz). Di dalam lingkaran, sudutnya >90° sehingga rele trip. Latihan 10.2: berapa milidetik durasi koinsidensi untuk sudut 90° pada frekuensi 50 Hz vs 60 Hz?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan papan sirkuit op-amp analog.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip komparator analog dengan algoritma numerik modern di Subbab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji tegangan DC bantu minimum pada gardu tua yang memakai rele statis.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur rele jarak numerik modern (DSP dan DFT)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedah proses akuisisi data, filter anti-aliasing, konversi ADC, dan ekstraksi fasor fundamental melalui Discrete Fourier Transform (DFT).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele numerik modern menyampel sinyal VT/CT pada laju tinggi (umumnya 16–64 sampel per siklus 50 Hz) lalu mengekstraksi fasor fundamental menggunakan DFT 1 siklus atau setengah siklus (Sumber: IEC 60255-121:2014).</li>
    <li>Burden sekunder pada CT/VT sangat kecil (di bawah 0,2 VA per fasa) sehingga memperbesar margin anti-saturasi CT (Sumber: IEEE Std C37.113-2015).</li>
    <li>Keunggulan utama mencakup pemantauan diri sendiri (self-supervision), perekam gangguan (COMTRADE), pengukur lokasi gangguan (fault locator), serta dukungan IEC 61850 (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f_s = N_s × f_0 adalah laju pencuplikan (Hz), dengan N_s jumlah sampel per siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi fitur digital: (1) pastikan pengaturan frekuensi sistem tepat 50 Hz (bukan 60 Hz), (2) periksa aktifnya alarm watchdog/self-supervision ke SCADA, (3) unduh dan verifikasi format COMTRADE pasca-gangguan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: sebuah rele numerik dengan laju pencuplikan N_s = 32 sampel/siklus pada jaringan 50 Hz bekerja pada frekuensi sampling f_s = 32 × 50 = 1.600 Hz (interval antar-sampel Δt = 0,625 ms). Filter anti-aliasing analog sebelum ADC harus meredam frekuensi di atas frekuensi Nyquist f_N = 1.600 / 2 = 800 Hz. Latihan 10.3: hitung interval waktu antar-sampel (ms) dan frekuensi Nyquist jika rele menggunakan 64 sampel/siklus pada 50 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail penulisan kode bahasa C/FPGA internal pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan analisis rekaman gangguan dan fault locator pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rele numerik tidak perlu diuji berkala karena sudah memiliki fitur self-supervision.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi terintegrasi pendukung (50/51, 50BF, 25, 79, FL)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meninjau fungsi proteksi dan otomasi tambahan yang umumnya ditanamkan bersama fungsi 21 dalam satu perangkat IED rele jarak modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IED (Intelligent Electronic Device) rele jarak menyatukan fungsi 21 bersama cadangan arus lebih (50/51), pengawasan putus VT (VTFF/60), Switch-Onto-Fault (SOTF), auto-reclose (79), dan synchrocheck (25) (Sumber: IEEE Std C37.2-2022).</li>
    <li>Integrasi multi-fungsi menghemat ruang panel dan pengkabelan tetapi menuntut kehati-hatian agar satu kegagalan perangkat tidak melumpuhkan proteksi (diatasi dengan skema Main 1 + Main 2) (Sumber: IEC 60255-121:2014).</li>
    <li>Fungsi fault locator (FL) memanfaatkan algoritma impedansi dua ujung atau satu ujung untuk mempermudah tim pemeliharaan menemukan titik gangguan SUTT (Sumber: IEEE Std C37.113-2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ANSI 60 = Voltage balance / VT fuse failure; ANSI 25 = Synchrocheck; ANSI 79 = Auto-reclose; ANSI 50BF = Breaker failure.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit fungsi IED: (1) periksa daftar fungsi yang diaktifkan (enabled) vs dinonaktifkan (disabled) agar sesuai filosofi PLN, (2) pastikan VTFF memblokir Zona 1–3 agar tidak salah trip saat sekring VT putus, (3) pastikan setting 50BF terkoordinasi dengan PMT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: ketika sekring sekunder VT fasa A putus mendadak saat beban penuh 600 A, tegangan V_A jatuh ke 0 V sehingga rele jarak membaca Z = 0 Ω (seolah gangguan 3-fasa tepat di bus!). Fungsi VTFF (60) mendeteksi penurunan tegangan tanpa adanya lonjakan arus gangguan (ΔI ≈ 0) lalu langsung memblokir fungsi 21 dalam waktu beberapa milidetik. Latihan 10.4: jelaskan bagaimana fungsi VTFF membedakan antara putus sekring VT dengan gangguan hubung singkat nyata di saluran.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mendata fungsi 60/VTFF sebagai blok internal arsitektur IED; logika deteksi V_2/I_2 dan contoh kasus sekering putus dibahas penuh di Bab 14D. Detail logika 79 (auto-reclose) dan 50BF (breaker failure) tidak menggantikan buku khusus relai arus lebih/sistem proteksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab perbandingan teknologi rele jarak sebelum masuk ke pengujian dan fenomena lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan fungsi VT Fuse Failure (60) saat komisioning yang menyebabkan saluran sehat trip akibat sekring VT kendur.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan rele jarak dan prinsip Main 1 vs Main 2 (duplikasi)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan filosofi redundansi pada saluran SUTET 500 kV dan SUTT 150 kV vital menggunakan dua perangkat IED berbeda prinsip atau pabrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk menghindari kegagalan mode bersama (common-mode failure) akibat cacat firmware, utilitas sering memilih dua pabrikan berbeda untuk Main 1 dan Main 2 (Sumber: SPLN).</li>
    <li>Masing-masing sistem proteksi (Main 1 dan Main 2) idealnya disuplai oleh inti CT terpisah, jalur kabel sekunder terpisah, catu daya DC baterai terpisah, dan koil trip PMT terpisah (TC1 dan TC2) (Sumber: IEEE Std C37.113-2015).</li>
    <li>Setelan dasar Zona 1, 2, dan 3 antara Main 1 dan Main 2 harus diselaraskan agar tidak menimbulkan ambiguitas analisis pasca-gangguan (Sumber: IEC 60255-121:2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TC1 dan TC2 adalah Trip Coil 1 dan Trip Coil 2 pada pemutus tenaga (PMT) tegangan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek independensi Main 1/Main 2: (1) pastikan tidak berbagi inti CT yang sama, (2) verifikasi suplai DC berasal dari MCB baterai yang terpisah, (3) pastikan pengujian salah satu unit (mis. Main 1) tetap membiarkan Main 2 aktif melindungi saluran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: apabila keandalan satu unit rele adalah 99,5% (probabilitas gagal 0,005), pemasangan dua sistem independen penuh (Main 1 dan Main 2) menurunkan probabilitas kedua sistem gagal bersamaan menjadi 0,005 × 0,005 = 0,000025 (keandalan gabungan 99,9975%). Latihan 10.5: sebutkan tiga sumber atau jalur fisik yang wajib dipisahkan antara sistem proteksi Main 1 dan Main 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi probabilitas reliability block diagram skala jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan detail CT/CVT pada Bab 14 dan pengujian lapangan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan Main 1 dan Main 2 ke satu MCB suplai DC 110 V tunggal sehingga satu kegagalan DC melumpuhkan kedua sistem proteksi sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Efek Infeed dan Outfeed pada Saluran Multi-Terminal dan Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis deviasi pengukuran impedansi tampak oleh rele jarak akibat kontribusi arus antara pada gardu tap, bus paralel, dan saluran tiga terminal.</p>
  <details>
  <summary><h3>A. Mekanisme Underreach Akibat Efek Infeed pada Gardu Tengah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung impedansi tampak pada rele jarak ketika terjadi kontribusi arus gangguan dari sumber kedua di antara lokasi rele dan titik gangguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus infeed I_infeed yang masuk dari bus B menaikkan jatuh tegangan segmen BC sehingga impedansi tampak Z_app menjadi lebih besar dari impedansi aktual Z_AB + Z_BC. (Sumber: IEEE Std C37.113-2015, Klausul 5.4)</li>
    <li>Faktor infeed k_in = (I_A + I_infeed) / I_A bernilai lebih besar dari 1 dan menyebabkan Zona 2 serta Zona 3 mengalami underreach apabila disetel tanpa faktor koreksi. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Nilai k_in berubah dinamis tergantung konfigurasi pembangkitan dan status pemutus tenaga (PMT) pada gardu B sehingga setting harus dievaluasi pada skenario infeed maksimum dan minimum. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_app = impedansi tampak pada rele A (Ω); I_A = arus gangguan dari terminal A (A); I_infeed = arus kontribusi bus tengah B (A); k_in = faktor infeed tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z_app = Z_AB + (1 + I_infeed / I_A) · Z_BC = Z_AB + k_in · Z_BC. Prosedur: (1) hitung Z_AB dan Z_BC, (2) jalankan simulasi hubung singkat pada ujung C untuk memperoleh rasio I_infeed / I_A maksimum dan minimum, (3) tentukan reach Zona 2/3 dan periksa agar tidak melampaui Zona 1 saluran berikutnya saat I_infeed = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saluran AB memiliki Z_AB = 8∠80° Ω, BC memiliki Z_BC = 6∠80° Ω. Saat gangguan di ujung C, I_A = 2.000 A dan I_infeed = 1.500 A (sefase). Maka k_in = (2.000 + 1.500) / 2.000 = 1,75 dan Z_app = 8 + 1,75 × 6 = 18,5∠80° Ω, lebih besar 32,1% dari impedansi seri 14 Ω. Latihan: Tentukan Z_app pada bus A jika I_A = 1.800 A, I_infeed = 2.700 A, Z_AB = 10∠78° Ω, dan Z_BC = 5∠78° Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perhitungan efek infeed untuk zona cadangan rele jarak tanpa membahas skema teleproteksi atau pilot protection lintas gardu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perhitungan jangkauan Bab 7–8 ke analisis saluran kompleks multi-terminal pada Subbab 11B–11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi N-1 saat sumber infeed B padam, yang membuat Zona 2 yang dikompensasi infeed menjadi overreach dan memicu trip tidak selektif.</p>
  </details>
  <details>
  <summary><h3>B. Efek Outfeed dan Potensi Overreach Zona Jarak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi outfeed ketika arus mengalir keluar dari bus antara dan menghitung risiko overreach pada rele jarak terminal pengirim.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Outfeed terjadi apabila arus mengalir meninggalkan bus antara B menuju beban besar atau sumber paralel sehingga arus pada segmen gangguan I_BC lebih kecil daripada I_A. (Sumber: IEEE Std C37.113-2015, Klausul 5.4.2)</li>
    <li>Karena rasio I_BC / I_A kurang dari 1, impedansi tampak Z_app mengecil di bawah impedansi geometris Z_AB + Z_BC dan berisiko menyebabkan overreach Zona 1. (Sumber: Horowitz, S. H. & Phadke, A. G., 2014, Power System Relaying, Ed. 4)</li>
    <li>Evaluasi outfeed wajib dilakukan pada konfigurasi saluran cincin dan saluran tiga terminal dengan salah satu ujung terhubung ke beban industri besar atau transformator tegangan rendah. (Sumber: Anderson, P. M., 1999, Power System Protection)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_outfeed = arus yang keluar dari bus antara menuju cabang lain (A); k_out = I_BC / I_A = 1 − I_outfeed / I_A (bernilai antara 0 dan 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z_app = Z_AB + k_out · Z_BC. Langkah: (1) identifikasi skenario beban puncak atau loop balik pada bus B, (2) hitung rasio I_outfeed / I_A, (3) verifikasi bahwa reach Zona 1 di A tetap di bawah Z_app minimum untuk gangguan eksternal di bus C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan Z_AB = 7∠80° Ω, Z_BC = 9∠80° Ω, I_A = 2.400 A, dan I_outfeed = 600 A (sefase), arus I_BC = 1.800 A sehingga k_out = 0,75. Impedansi tampak Z_app = 7 + 0,75 × 9 = 13,75∠80° Ω dibandingkan impedansi fisik 16∠80° Ω (mengecil 14,1%). Latihan: Jika reach Zona 1 disetel 85% dari 16 Ω = 13,6 Ω, evaluasi margin keamanan terhadap Z_app = 13,75 Ω tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi diferensial arus saluran tiga terminal maupun logika komunikasi antar-gardu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep infeed pada Subbab 11A sebelum membahas saluran tiga terminal dan saluran tap transformator.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka impedansi tampak selalu lebih besar daripada impedansi saluran fisik pada semua konfigurasi jaringan bercabang.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Jarak pada Saluran Tiga Terminal (Three-Terminal Lines)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan strategi penyetelan Zona 1, Zona 2, dan Zona 3 untuk saluran transmisi tiga terminal (konfigurasi huruf T).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada saluran tiga terminal A–T–B dan T–C, Zona 1 di terminal A tidak boleh melampaui terminal terdekat (B atau C) pada kondisi tanpa infeed maupun dengan outfeed terburuk. (Sumber: IEEE Std C37.113-2015, Klausul 5.4.3)</li>
    <li>Zona 2 di terminal A harus mencakup terminal terjauh pada kondisi infeed maksimum dari terminal ketiga tanpa melanggar koordinasi waktu Zona 2 saluran keluar dari bus tersebut. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
    <li>Jika impedansi salah satu kaki sangat pendek dibandingkan dua kaki lainnya, rele jarak tanpa komunikasi sulit melindungi seluruh saluran secara instan sehingga dibutuhkan perhatian khusus pada koordinasi zona waktu. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_AT, Z_BT, Z_CT = impedansi masing-masing kaki menuju titik percabangan T (Ω); Z_reach,1 = batas jangkauan Zona 1 (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z_reach,1(A) = 0,80 × min(Z_AT + Z_TB, Z_AT + Z_TC) pada kondisi outfeed terburuk. Z_reach,2(A) ≥ 1,20 × max(Z_AT + k_in,B · Z_TC, Z_AT + k_in,C · Z_TB).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kaki AT = 6 Ω, TB = 4 Ω, TC = 12 Ω (sudut sama 80°). Tanpa infeed, jalur terpendek AB = 10 Ω sehingga Z_reach,1(A) = 0,80 × 10 = 8 Ω (hanya mencakup 44,4% jalur AC sepanjang 18 Ω). Bila saat gangguan di C terdapat infeed I_B = I_A (k_in = 2), maka Z_app = 6 + 2 × 12 = 30 Ω sehingga Z_reach,2(A) minimal 1,20 × 30 = 36 Ω. Latihan: Hitung Z_reach,1(B) untuk data saluran T yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas penyetelan berbasis impedansi lokal Zona 1/2/3; tidak membahas skema permissive overreaching transfer trip (POTT) atau direct transfer trip (DTT).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 11A–11B pada topologi SUTT tiga terminal yang umum pada sistem interkoneksi regional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel Zona 1 berdasarkan panjang jalur terjauh sehingga langsung overreach ke bus terminal terdekat ketika sumber ketiga sedang keluar.</p>
  </details>
  <details>
  <summary><h3>D. Saluran dengan Gardu Tap Transformator (Tapped Transformer Line)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas jangkauan Zona 1 dan Zona 2 rele jarak agar tidak trip saat terjadi gangguan di sisi tegangan rendah transformator tap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformator tap memiliki impedansi bocor Z_T yang cukup besar dalam ohm primer sisi tegangan tinggi, sehingga biasanya Zona 1 tidak menjangkau melewati bus sekunder transformator tap. (Sumber: IEEE Std C37.113-2015, Klausul 5.4.4)</li>
    <li>Impedansi transformator tap Z_T(Ω) pada sisi HV dihitung dengan Z_T = (Z_pu × V_HV²) / S_base sehingga mudah dibandingkan langsung dengan Z_L1 saluran. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Pada transformator tap berdaya besar dengan reaktansi kecil, Zona 1 yang disetel 80–85% Z_L1 dapat menjangkau sebagian belitan transformator apabila titik tap dekat dengan gardu sumber. (Sumber: IEC 60255-121:2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_T,HV = impedansi transformator tap dirujuk ke sisi tegangan tinggi (Ω); Z_pu = impedansi persen dalam per-unit; S_base = daya pengenal transformator (MVA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z_T,HV = (Z_pu · V_HV,kV²) / S_MVA. Syarat selektivitas Zona 1: Z_reach,1(A) ≤ 0,80 × (Z_AT + Z_T,HV) apabila tap terhubung tanpa PMT sisi HV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SUTT 150 kV sepanjang 20 km (Z_L1 = 8 Ω) memiliki gardu tap pada km ke-4 (Z_AT = 1,6 Ω) dengan trafo 30 MVA, 150/20 kV, Z = 10%. Maka Z_T,HV = (0,10 × 150²) / 30 = 75 Ω. Jarak total ke bus 20 kV adalah 1,6 + 75 = 76,6 Ω sehingga Z_reach,1 = 0,80 × 8 = 6,4 Ω aman tidak menjangkau gangguan 20 kV. Latihan: Ulangi perhitungan untuk trafo 100 MVA, Z = 8% pada km ke-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi diferensial transformator (ANSI 87T) maupun rele Buchholz yang dibahas pada buku terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca ke koordinasi proteksi saluran paralel pada Subbab 11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi impedansi persen transformator dari basis daya trafo ke basis ohm tegangan tinggi sebelum membandingkannya dengan setting Zona 1.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Pemutus Tenaga Terbuka (Weak Infeed & Sequential Tripping)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis urutan trip berurutan (sequential tripping) pada saluran paralel atau radial dengan perbedaan arus gangguan signifikan antar-ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika gangguan terjadi pada ujung 15% saluran di dekat terminal A, Zona 1 di A trip instan sedangkan Zona 2 di B belum trip sehingga saluran terbuka satu sisi dan distribusi arus berubah seketika. (Sumber: Horowitz, S. H. & Phadke, A. G., 2014, Power System Relaying, Ed. 4)</li>
    <li>Setelah PMT di terminal A terbuka, arus infeed atau arus paralel berpindah jalur sehingga rele jarak di B melihat perubahan impedansi tampak sebelum menyelesaikan tunda waktu Zona 2. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Waktu pemutusan total gangguan ujung saluran tanpa teleproteksi sama dengan waktu Zona 2 di terminal jauh ditambah waktu buka PMT (sekitar 350–450 ms). (Sumber: IEEE Std C37.113-2015, Klausul 4.2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_clear,seq = waktu pembersihan gangguan berurutan (ms); t_Z2 = waktu tunda Zona 2 (ms); t_CB = waktu buka pemutus tenaga (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>t_clear,seq = t_Z2 + t_CB. Periksa agar t_clear,seq tidak melampaui Critical Clearing Time (CCT) stabilitas transien generator terdekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika rele B memiliki t_Z2 = 350 ms, waktu operasi rele 25 ms, dan waktu buka PMT SF6 150 kV sebesar 50 ms, maka gangguan di 90% saluran dari B diputus terminal A dalam 75 ms namun baru terisolasi penuh pada t = 350 + 25 + 50 = 425 ms. Latihan: Tentukan batas maksimum t_Z2 jika CCT sistem sebesar 380 ms dengan waktu PMT 60 ms dan rele 20 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema percepatan zona dengan sinyal komunikasi seperti PUTT/POTT/DCB.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari topologi saluran bercabang menuju saluran berkompensasi seri di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh panjang saluran selalu terisolasi instan hanya karena kedua ujung dipasang rele jarak Zona 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Proteksi Jarak pada Saluran Transmisi Berkompensasi Seri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan dampak kapasitor seri dan protektor tegangan lebih (MOV) terhadap pengukuran impedansi tampak, fenomena inversi tegangan, dan strategi mitigasi rele jarak.</p>
  <details>
  <summary><h3>A. Pengaruh Kapasitor Seri terhadap Impedansi Tampak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung reduksi impedansi reaktif saluran oleh kompensasi seri tetap dan pergeseran titik gangguan pada bidang R-X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitor seri menyuntikkan reaktansi negatif −jX_C sehingga impedansi listrik efektif saluran menjadi Z_eff = R_L + j(X_L − X_C). (Sumber: IEEE Std C37.113-2015, Klausul 5.7)</li>
    <li>Tingkat kompensasi seri k_c = X_C / X_L pada saluran SUTET umumnya berkisar antara 30% hingga 70% untuk meningkatkan batas stabilitas daya dan menurunkan jatuh tegangan. (Sumber: CIGRE Technical Brochure 288, 2006)</li>
    <li>Penggunaan kompensasi seri dapat memindahkan titik gangguan di luar saluran seolah-olah masuk ke Zona 1 rele jarak apabila kapasitor belum di-bypass saat gangguan. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>X_C = reaktansi kapasitif seri pada frekuensi nominal (Ω); k_c = derajat kompensasi seri (%); Z_eff = impedansi efektif terkompensasi (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>X_C = 1 / (2 · π · f · C); k_c = (X_C / X_L) × 100%; Z_eff = R_L + j(1 − k_c/100) · X_L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saluran SUTET 500 kV memiliki Z_L = 4 + j40 Ω dan dipasang bank kapasitor seri X_C = 20 Ω (k_c = 50%). Ketika kapasitor aktif, impedansi total menjadi Z_eff = 4 + j20 Ω (reaktansi berkurang separuh). Apabila Zona 1 disetel 80% × 40 Ω = 32 Ω, gangguan di luar ujung saluran tetap terbaca hanya 20 Ω sehingga memicu overreach parah. Latihan: Hitung kapasitas C dalam µF untuk X_C = 20 Ω pada frekuensi 50 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain bank kapasitor seri, harmonik subsinkron (SSR), maupun kontrol TCSC.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan inversi tegangan dan inversi arus pada Subbab 12B–12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel jangkauan Zona 1 berbasis panjang fisik saluran X_L tanpa mengevaluasi skenario kapasitor aktif maupun ter-bypass.</p>
  </details>
  <details>
  <summary><h3>B. Fenomena Inversi Tegangan (Voltage Inversion)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kondisi ketika tegangan di lokasi rele berbalik fasa hampir 180 derajat saat terjadi gangguan di dekat kapasitor seri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inversi tegangan terjadi apabila reaktansi dari sumber ke titik gangguan didominasi oleh −jX_C sehingga V_relay = I_F · (jX_L1 − jX_C) berbalik arah terhadap arus gangguan I_F. (Sumber: IEEE Std C37.113-2015, Klausul 5.7.2)</li>
    <li>Karena tegangan terukur berbalik fasa sementara arus gangguan tetap induktif terhadap sumber, elemen direksional rele jarak biasa dapat salah menilai gangguan maju sebagai gangguan mundur. (Sumber: Horowitz, S. H. & Phadke, A. G., 2014, Power System Relaying, Ed. 4)</li>
    <li>Rele jarak modern memakai tegangan memori (memory-polarized mho) atau polarisasi tegangan fasa sehat agar arah gangguan tetap benar selama durasi inversi tegangan. (Sumber: IEC 60255-121:2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>X_S = reaktansi sumber (Ω); X_L1 = reaktansi segmen saluran di antara rele dan kapasitor (Ω); V_relay = tegangan di titik rele (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat terjadinya inversi tegangan pada gangguan tepat di sisi beban kapasitor: X_C > X_L1 dan secara sistem total X_S + X_L1 > X_C agar arus total tetap induktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan X_S = 18 Ω, X_L1 = 6 Ω, dan X_C = 14 Ω. Arus gangguan masih induktif karena X_S + X_L1 − X_C = +10 Ω. Namun tegangan di lokasi rele adalah I_F · j(6 − 14) = −j8 · I_F sehingga berbalik fasa 180° dari kondisi normal. Latihan: Tentukan batas maksimum X_C agar tidak terjadi inversi tegangan pada saluran dengan X_L1 = 6 Ω dan X_S = 18 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis transien elektromagnetik (EMTP/PSCAD) detail gelombang berjalan akibat lonjakan kapasitor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan polarisasi tegangan memori dari Bab 4 menjadi sangat krusial pada saluran berkompensasi seri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan self-polarized mho pada saluran transmisi dengan kompensasi seri di ujung gardu.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Inversi Arus (Current Inversion)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan inversi arus dari inversi tegangan serta menganalisis dampaknya terhadap elemen arah dan impedansi rele jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inversi arus terjadi ketika reaktansi kapasitif total di jalur gangguan melampaui jumlah reaktansi sumber dan saluran (X_C > X_S + X_L1) sehingga arus gangguan bersifat kapasitif mendahului tegangan. (Sumber: IEEE Std C37.113-2015, Klausul 5.7.3)</li>
    <li>Pada kondisi inversi arus, polarisasi tegangan memori saja tidak mampu mencegah salah arah karena vektor arus I_F sendiri sudah berbalik fasa hampir 180 derajat. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Dalam praktik transmisi nyata, inversi arus jarang berlangsung lama karena operasi MOV (Metal Oxide Varistor) atau celah sela (spark gap) segera membatasi tegangan dan mem-bypass kapasitor. (Sumber: CIGRE Technical Brochure 288, 2006)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_loop = impedansi total loop sumber ke titik gangguan (Ω); X_loop = bagian imajiner Z_loop (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi inversi arus: X_loop = X_S + X_L1 − X_C kurang dari nol. Periksa juga pada arus beban/gangguan rendah saat MOV belum menghantar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada saluran dengan sumber lemah X_S = 5 Ω, X_L1 = 4 Ω, dan kapasitor seri X_C = 14 Ω, reaktansi total adalah X_loop = 5 + 4 − 14 = −5 Ω (bersifat kapasitif murni). Sudut arus gangguan melompat hampir 180° mendahului tegangan sumber sehingga proteksi jarak konvensional gagal mengenali gangguan internal. Latihan: Hitung nilai X_S minimum agar inversi arus tidak terjadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada identifikasi batas reaktansi sistem; tidak mencakup perancangan energi disipasi MOV.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 12B sebelum masuk ke pengaruh nonlinearitas MOV pada Subbab 12D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan inversi arus dengan inversi tegangan dan mengira kedua fenomena dapat diatasi hanya dengan memori tegangan.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Metal Oxide Varistor (MOV) terhadap Impedansi Linearisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perubahan impedansi efektif paralel kapasitor-MOV sebagai fungsi arus gangguan saat MOV mulai menghantar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MOV dipasang paralel dengan kapasitor seri untuk membatasi tegangan lebih saat arus gangguan besar; akibatnya impedansi kombinasi berubah secara nonlinear terhadap amplitudo arus. (Sumber: IEEE Std C37.113-2015, Klausul 5.7.4)</li>
    <li>Pendekatan model Goldsworthy menyatakan bahwa di atas arus ambang MOV, impedansi efektif kapasitor-MOV mengecil resistif-kapasitif seiring kenaikan arus hubung singkat. (Sumber: Goldsworthy, D. L., 1987, IEEE Trans. Power Delivery)</li>
    <li>Perubahan impedansi efektif ini membuat rele jarak melihat posisi gangguan bergerak melintasi batas kuadran R-X selama beberapa siklus pertama gangguan. (Sumber: Anderson, P. M., 1999, Power System Protection)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_eq(I) = impedansi ekuivalen paralel kapasitor dan MOV (Ω); I_pu = arus gangguan terhadap arus proteksi MOV (I_pr).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada model linierisasi Goldsworthy untuk I_pu > 0,98: R_eq = X_C · (0,0745 + 0,49 · e^(−0,243 · I_pu) − 35,0 · e^(−5,0 · I_pu)), sedangkan X_eq = X_C · (0,1010 − 0,005749 · I_pu + 2,088 · e^(−0,8566 · I_pu)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kapasitor X_C = 20 Ω dan arus gangguan I_pu = 3,0 (tiga kali arus proteksi MOV), maka bagian resistif ekuivalen kira-kira meningkat sementara reaktansi kapasitif efektif X_eq turun jauh di bawah 20 Ω menuju sekitar 4,9 Ω sehingga mereduksi efek overreach kapasitor. Latihan: Jelaskan perbedaan impedansi tampak saat arus gangguan kecil (I_pu = 0,8) versus arus gangguan besar (I_pu = 4,0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan pendekatan ekuivalen frekuensi fundamental; tidak melakukan simulasi EMT domain waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perangkat proteksi primer kapasitor seri dengan strategi penyetelan rele jarak di Subbab 12E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kapasitor seri selalu bernilai −jX_C penuh ketika terjadi hubung singkat dekat gardu dengan arus puluhan kA.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Penyetelan Zona Jarak pada Saluran Berkompensasi Seri</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang batas reach Zona 1 dan Zona 2 yang aman terhadap skenario kapasitor aktif maupun bypass penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyetelan Zona 1 umumnya dibatasi sekitar 80–85% dari impedansi efektif terkompensasi (X_L − X_C) untuk mencegah overreach saat gangguan eksternal dengan kapasitor aktif. (Sumber: IEEE Std C37.113-2015, Klausul 5.7.5)</li>
    <li>Jika derajat kompensasi tinggi (k_c mendekati atau di atas 50%), reach Zona 1 yang diperpendek meninggalkan bagian saluran tengah tanpa proteksi instan lokal. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Zona 2 wajib diverifikasi pada skenario kapasitor ter-bypass penuh (X_C = 0) agar tetap mampu mencapai 100% panjang saluran plus margin 20%. (Sumber: IEC 60255-121:2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_reach,1 = jangkauan aman Zona 1 (Ω); Z_reach,2 = jangkauan minimum Zona 2 (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z_reach,1 ≤ 0,80 × (X_L − X_C). Z_reach,2 ≥ 1,20 × X_L (memeriksa saat kapasitor bypass).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saluran memiliki X_L = 50 Ω dan X_C = 20 Ω (k_c = 40%). Reach Zona 1 aman ditetapkan 0,80 × (50 − 20) = 24 Ω (hanya 48% panjang fisik saluran ketika kapasitor bypass). Sementara Zona 2 disetel minimal 1,20 × 50 = 60 Ω agar menjamin cakupan 100% saat kapasitor sedang bypass. Latihan: Evaluasi cakupan Zona 1 dalam persen panjang fisik saluran jika k_c = 60% dan X_L = 50 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika komunikasi pemercepat trip maupun adaptive relaying berbasis status bypass otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan saluran terkompensasi sebelum beralih ke impedansi busur dan kopling mutual di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan skenario kapasitor bypass saat memverifikasi kecukupan reach Zona 2 untuk ujung saluran jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Impedansi Busur, Resistansi Tanah, dan Kopling Mutual Saluran Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas faktor non-ideal lintasan gangguan berupa busur listrik, resistansi pijakan menara, dan induksi magnetik urutan nol antar-sirkuit sejajar.</p>
  <details>
  <summary><h3>A. Model Resistansi Busur Listrik (Persamaan Warrington)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung resistansi busur listrik pada gangguan fasa-fasa maupun fasa-tanah menggunakan rumus empiris Warrington.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Busur listrik bersifat resistif murni dan sefase dengan arus gangguan sehingga menggeser titik impedansi tampak ke arah sumbu +R pada bidang R-X. (Sumber: IEEE Std C37.113-2015, Klausul 5.3)</li>
    <li>Rumus Warrington yang umum digunakan menyatakan R_arc = 28.710 × L_arc / I_F^1,4 (dalam satuan meter dan ampere, dengan panjang busur L_arc). (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Pada angin kencang, panjang busur L_arc dapat meregang hingga beberapa kali jarak isolator sehingga nilai R_arc meningkat cepat terhadap waktu dan dapat keluar dari karakteristik mho. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_arc = resistansi busur listrik (Ω); L_arc = panjang busur udara (m); I_F = nilai efektif arus gangguan (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R_arc = (28.710 · L_arc) / (I_F ^ 1,4). Untuk memperhitungkan efek pemanjangan akibat angin pada waktu t, beberapa utilitas mengalikan L_arc dengan faktor (1 + v_angin · t / L_0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gangguan fasa-fasa pada SUTT 150 kV dengan jarak sela isolator L_arc = 1,8 m dan arus I_F = 4.000 A menghasilkan I_F^1,4 ≈ 110.356. Maka R_arc = (28.710 × 1,8) / 110.356 ≈ 0,468 Ω. Jika I_F turun menjadi 1.000 A, R_arc melonjak menjadi 3,26 Ω (nyaris 7 kali lipat). Latihan: Hitung R_arc pada gangguan fasa-tanah dengan L_arc = 3,5 m (SUTET 500 kV) dan I_F = 2.500 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk busur udara terbuka frekuensi daya; tidak mencakup busur internal GIS atau model dinamis Mayr/Cassie.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penetapan lebar resistif (R_reach) karakteristik quadrilateral yang dibahas pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung R_arc sebagai angka konstan kecil tanpa memeriksa kondisi arus gangguan minimum yang membuat busur beresistansi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Resistansi Pijakan Menara (Tower Footing Resistance) dan Gangguan Tanah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh resistansi pentanahan menara serta kawat tanah (shield wire) terhadap impedansi tampak gangguan fasa-tanah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus gangguan satu fasa ke tanah mengalir melalui resistansi pijakan menara R_tf secara paralel dengan impedansi loop kawat tanah (shield wire) di kedua sisi menara. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
    <li>Karena kawat tanah menyediakan jalur balik paralel, resistansi efektif gangguan tanah R_G,eff umumnya lebih kecil daripada R_tf tunggal di menara terisolasi. (Sumber: Anderson, P. M., 1999, Power System Protection)</li>
    <li>Pada gangguan tanah jarak jauh dengan arus infeed dari terminal lawan, resistansi gangguan R_F yang terlihat rele mengalami amplifikasi oleh faktor arus (I_F / I_A) dan dapat menimbulkan kemiringan reaktansi palsu (reactance tilting). (Sumber: IEEE Std C37.113-2015, Klausul 5.3.2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_tf = resistansi kaki menara tunggal (Ω); R_F = resistansi total titik gangguan (Ω); Z_app = impedansi tampak dengan pergeseran arus lawan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z_app = Z_L1 + (I_F / I_A) · R_F. Bila terdapat perbedaan sudut δ antara I_F dan I_A (akibat aliran daya awal), suku (I_F / I_A) · R_F menghasilkan komponen imajiner positif (underreach) atau negatif (overreach).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saluran memiliki Z_L1 = 10∠80° Ω, R_F = 15 Ω, dan saat gangguan I_F / I_A = 2,0∠−15° (beban mengalir dari A ke B). Maka pergeseran impedansi adalah 2,0∠−15° × 15 = 28,98 − j7,76 Ω. Komponen −j7,76 Ω menurunkan reaktansi tampak sehingga rele di ujung pengirim berpotensi mengalami overreach. Latihan: Hitung pergeseran apabila sudut I_F / I_A menjadi +15° (ujung penerima).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengukuran tahanan pentanahan fall-of-potential yang diuraikan pada buku pembumian.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan karakteristik quadrilateral Bab 5 dengan kebutuhan kompensasi sudut kemiringan (tilting) pada gangguan tanah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap resistansi gangguan tanah selalu bergeser murni secara horizontal sepanjang sumbu +R tanpa mempengaruhi komponen sumbu jX.</p>
  </details>
  <details>
  <summary><h3>C. Kopling Mutual Urutan Nol pada Saluran Transmisi Ganda (Double Circuit)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kesalahan pengukuran impedansi gangguan fasa-tanah akibat kopling magnetik urutan nol Z_0m antar-dua sirkuit sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua sirkuit transmisi pada menara yang sama memiliki impedansi mutual urutan nol Z_0m yang sering mencapai 50% hingga 70% dari impedansi urutan nol diri Z_0. (Sumber: IEEE Std C37.113-2015, Klausul 5.5)</li>
    <li>Jika kedua sirkuit beroperasi paralel dengan arus urutan nol searah, tegangan induksi mutual menaikkan impedansi tampak sehingga rele jarak mengalami underreach. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Sebaliknya, apabila sirkuit kedua dipadamkan dan ditanahkan pada kedua ujung (maintenance grounding), arus induksi mengalir berlawanan arah sehingga menurunkan impedansi tampak dan memicu overreach. (Sumber: IEC 60255-121:2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_0m = impedansi mutual urutan nol antar-sirkuit (Ω); I_0,par = arus urutan nol pada sirkuit paralel (A); k_0m = faktor kompensasi mutual = Z_0m / (3 · Z_1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>V_A = I_A · Z_1 + I_0 · (Z_0 − Z_1) + I_0,par · Z_0m. Oleh karena itu Z_app = Z_1 · [1 + (k_0m · I_0,par) / (I_A + 3 · k_0 · I_0)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SUTT ganda 150 kV memiliki Z_1 = 6∠80° Ω, Z_0 = 18∠75° Ω, dan Z_0m = 10∠75° Ω. Pada gangguan fasa-tanah di ujung sirkuit 1 dengan kedua sirkuit paralel aktif, I_0 = 1.000 A dan I_0,par = 800 A. Tegangan induksi mutual tambahan adalah 800 × 10 = 8.000 V, menaikkan impedansi tampak signifikan dan mendorong rele underreach sekitar 25–30%. Latihan: Tentukan nilai faktor k_0m dari data tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas saluran ganda berbeda level tegangan (hybrid corridor) maupun perhitungan matriks Carson terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan faktor k_0 Bab 3 dengan praktik pemodelan SUTT ganda Indonesia pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan kompensasi mutual k_0m pada rele numerik tanpa memverifikasi polaritas CT sirkuit paralel yang menyebabkan salah ukur berlipat ganda.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Arus Mutual pada Rele Jarak Numerik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan masukan arus netral paralel (I_N,par) pada rele jarak untuk menjaga akurasi lokasi gangguan fasa-tanah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele jarak numerik modern menyediakan terminal input arus keempat untuk menerima arus residual 3I_0 dari sirkuit paralel guna mengoreksi pengukuran impedansi fasa-tanah secara real-time. (Sumber: IEC 60255-121:2014)</li>
    <li>Untuk mencegah salah operasi saat gangguan eksternal atau saat sirkuit paralel dimatikan, kompensasi mutual hanya aktif apabila rasio |I_0,par| terhadap arus gangguan memenuhi syarat batas tertentu. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Jika kedua saluran ganda terhubung ke bus yang berbeda (split bus) atau panjang sejajar hanya sebagian segmen saluran, penerapan kompensasi mutual penuh justru dapat menimbulkan kesalahan baru. (Sumber: IEEE Std C37.113-2015, Klausul 5.5.2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_m = faktor setting kompensasi mutual = Z_0m / (3 · Z_1) atau dalam format rasio (R_m/R_1, X_m/X_1); I_E,par = 3·I_0,par = arus netral sirkuit paralel (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_comp = I_ph + k_0 · I_E + k_m · I_E,par. Pengujian injeksi sekunder memverifikasi bahwa saat I_E,par diinjeksi dengan sudut sefase I_E, nilai impedansi tampak turun sesuai model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan Z_1 = 0,8 + j4,0 Ω, Z_0m = 1,6 + j8,0 Ω, diperoleh k_m = (1,6 + j8,0) / (3 × (0,8 + j4,0)) = 0,667 sudut 0°. Apabila saat gangguan fasa-tanah I_ph = 2.000 A, I_E = 1.800 A, dan I_E,par = 1.200 A (dengan k_0 = 0,667), maka arus terkompensasi I_comp = 2.000 + 0,667×1.800 + 0,667×1.200 = 4.000 A. Latihan: Hitung kesalahan jika kabel I_E,par terbalik polaritas sehingga terbaca −1.200 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas metode kompensasi lokal berbasis masukan arus; tidak membahas solusi berbasis komunikasi antar-gardu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Subbab 13C ke prosedur pengujian injeksi sekunder pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan parameter k_m bernilai aktif ketika hanya 30% panjang saluran yang berjalan pada menara bersama.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Saluran Campuran Udara dan Kabel Tanah (Overhead-Cable Mixed Line)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis lonjakan perbedaan sudut impedansi serta arus kapasitif charging pada saluran campuran SUTT–SKTT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kabel tanah memiliki reaktansi jauh lebih kecil daripada saluran udara serta sudut impedansi sekitar 50–65° dibanding 75–85° pada SUTT. (Sumber: IEEE Std C37.113-2015, Klausul 5.6)</li>
    <li>Impedansi total saluran campuran merupakan penjumlahan vektor Z_total = Z_overhead + Z_cable sehingga titik karakteristik pada bidang R-X membentuk garis patah (knee point). (Sumber: CIGRE Technical Brochure 463, 2011)</li>
    <li>Arus pengisian kapasitif kabel tanah yang tinggi memengaruhi sensitivitas gangguan fasa-tanah serta menurunkan akurasi fault locator konvensional. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_OHL = impedansi segmen saluran udara (Ω); Z_UG = impedansi segmen kabel tanah (Ω); θ_total = sudut impedansi hasil penjumlahan vektor (derajat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z_total = (R_OHL + R_UG) + j(X_OHL + X_UG); θ_total = arctan((X_OHL + X_UG) / (R_OHL + R_UG)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saluran 150 kV terdiri atas SUTT 12 km (Z_OHL = 1,2 + j4,8 Ω) dan SKTT 3 km (Z_UG = 0,24 + j0,36 Ω). Maka Z_total = 1,44 + j5,16 Ω = 5,36∠74,4° Ω, turun dari sudut SUTT murni 76,0°. Pada gangguan dekat transisi, beda sudut fasa ini dapat mendorong titik gangguan keluar dari zona mho sempit. Latihan: Hitung sudut θ_total apabila porsi kabel ditambah menjadi 10 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi diferensial saluran kabel tanah (87L) maupun penentuan lokasi gangguan TDR offline.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan saluran non-homogen sebelum memasuki akurasi sensor CT/CVT di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan impedansi per km kabel tanah dengan panjang saluran campuran atau memakai sudut saluran udara murni untuk seluruh segmen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kinerja Trafo Arus (CT) dan Trafo Tegangan Kapasitif (CVT) terhadap Pengukuran Jarak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis sumber kesalahan pengukuran dari transformator instrumen sekunder termasuk saturasi transien CT, fluks sisa, dan respons transien CVT.</p>
  <details>
  <summary><h3>A. Saturasi Trafo Arus (CT) pada Gangguan Arus Tinggi dan Komponen DC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak saturasi inti besi CT terhadap distorsi gelombang arus sekunder dan risiko maloperasi rele jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen DC meluruh (offset DC) pada arus hubung singkat dekat gardu memiliki konstanta waktu X/(ωR) hingga 80–120 ms yang dapat menjenuhkan inti CT jauh sebelum puncak simetris tercapai. (Sumber: IEEE Std C37.110-2007, Klausul 5)</li>
    <li>Saat CT jenuh, arus sekunder terpotong (clipping) sehingga nilai efektif fundamental turun drastis dan impedansi tampak terhitung lebih besar (underreach). (Sumber: IEC 61869-2:2012)</li>
    <li>Pemilihan kelas proteksi CT (misalnya 5P20 atau PX/TPY) serta beban sekunder rendah menjadi syarat mutlak menjaga akurasi Zona 1 instan. (Sumber: IEEE Std C57.13-2016)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ALF = Accuracy Limit Factor (misal 20); K_td = faktor dimensi transien akibat komponen DC; τ_p = konstanta waktu DC sistem primer = L/R (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan jenuh lutut (knee point voltage) minimum yang dibutuhkan untuk mencegah saturasi transien kira-kira V_k ≥ I_F,sec · (R_ct + R_lead + R_burden) · (1 + X/R) untuk skenario penuh tanpa remanensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gangguan dekat gardu menghasilkan arus sekunder I_F,sec = 20 A pada CT rasio 1.200/1 A dengan resistansi total loop R_tot = 2,5 Ω dan X/R sistem = 12. Untuk menghindari saturasi total dibutuhkan tegangan jenuh V_k ≈ 20 × 2,5 × (1 + 12) = 650 V. Apabila CT hanya memiliki V_k = 300 V, saturasi akan terjadi dalam waktu kurang dari setengah siklus. Latihan: Hitung V_k yang diperlukan jika beban kabel sekunder dikurangi sehingga R_tot = 1,5 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat aplikasi CT untuk rele jarak; tidak membahas metode manufaktur inti CT maupun uji dielektrik pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas sinyal arus sekunder dengan keandalan perhitungan fasor Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap CT kelas 5P20 tidak akan pernah jenuh selama arus gangguan di bawah 20 kali arus nominal, tanpa menghitung efek komponen DC dan remanensi.</p>
  </details>
  <details>
  <summary><h3>B. Fluks Sisa (Remanence) pada CT dan Efeknya saat Reclosing</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penyusutan waktu-ke-jenuh (time-to-saturation) akibat fluks magnetik sisa setelah gangguan sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fluks sisa dapat mencapai 60%–80% kerapatan fluks jenuh pada CT inti tertutup apabila pemutus tenaga membuka pada arus asimetris besar. (Sumber: IEEE Std C37.110-2007, Klausul 4.3)</li>
    <li>Jika gangguan berulang terjadi saat auto-reclose dengan polaritas offset DC searah remanensi, CT jenuh dalam beberapa milidetik pertama dan menyebabkan keterlambatan trip Zona 1. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Penggunaan CT ber-celah udara (kelas TPZ atau TPY menurut IEC 61869-2) menekan fluks sisa menjadi di bawah 10% sehingga kinerja saat reclosing lebih konsisten. (Sumber: IEC 61869-2:2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K_rem = faktor remanensi = B_rem / B_sat (%); t_sat = waktu menuju saturasi sejak inisiasi gangguan (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Margin fluks efektif tersedia menjadi (1 − K_rem). Oleh sebab itu faktor kebutuhan ukuran inti meningkat sebanding dengan 1 / (1 − K_rem).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah CT memiliki remanensi K_rem = 0,60 (60%). Ruang fluks yang tersisa untuk arus gangguan searah remanensi hanya 40%, sehingga ukuran inti efektif yang dibutuhkan naik menjadi 1 / (1 − 0,60) = 2,5 kali lipat dibandingkan CT tanpa remanensi. Latihan: Bandingkan faktor kenaikan inti untuk CT kelas TPY dengan K_rem maksimum 0,10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur demagnetisasi lapangan menggunakan alat uji sekunder.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 14A dalam evaluasi desain proteksi saluran ber-auto-reclose.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran auto-reclose pada gangguan temporer yang memicu saturasi dini pada percobaan reclose gagal.</p>
  </details>
  <details>
  <summary><h3>C. Respons Transien Trafo Tegangan Kapasitif (CVT) saat Gangguan Dekat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis timbulnya tegangan transien palsu (subsidence transient) pada keluaran CVT dan risikonya terhadap overreach Zona 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan dekat gardu, energi yang tersimpan di pembagi kapasitif dan reaktor kompensasi CVT meluruh menghasilkan tegangan osilasi teredam rendah selama 10–40 ms. (Sumber: IEEE Std C37.113-2015, Klausul 5.8)</li>
    <li>Tegangan transien palsu yang terbaca lebih kecil dari tegangan nyata sementara arus tetap besar membuat rasio V/I tampak kecil sehingga memicu overreach sementara pada Zona 1. (Sumber: IEC 60255-121:2014)</li>
    <li>Nilai Source Impedance Ratio (SIR) yang tinggi memperparah risiko overreach karena tegangan gangguan sebenarnya sudah sangat kecil sehingga transien CVT mendominasi pengukuran. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SIR = Source Impedance Ratio = Z_S / Z_L1 (tak berdimensi); f_sub = frekuensi osilasi transien CVT (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika SIR > 4 hingga 10, banyak pabrikan rele jarak menyarankan pengurangan reach Zona 1 (sekitar 70–75% Z_L1) atau penambahan tunda waktu singkat (20–40 ms) pada mode CVT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saluran pendek 150 kV memiliki Z_L1 = 2,0 Ω dan impedansi sumber Z_S = 18 Ω sehingga SIR = 18 / 2,0 = 9,0. Saat gangguan di ujung saluran, tegangan primer nominal yang tersisa hanya 1/(1+9) = 10% tegangan nominal (~8,66 kV fasa-tanah). Transien CVT sebesar 5% nominal langsung menggeser pembacaan Zona 1 melampaui ujung saluran. Latihan: Tentukan nilai SIR bila panjang saluran diperpanjang sehingga Z_L1 = 12 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian peredam ferorezonansi internal CVT maupun spesifikasi manufaktur IEC 61869-5.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas jangkauan Zona 1 Bab 6 dengan verifikasi kondisi SIR sistem tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel Zona 1 85% tanpa tunda pada saluran pendek ber-SIR tinggi yang memakai CVT lama dengan redaman transien lemah.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Kegagalan Tegangan Sekunder (VT Fuse Failure / Loss of Potential)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami logika blokir rele jarak ketika MCB tegangan sekunder terbuka atau sekering VT putus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hilangnya tegangan sekunder VT sementara arus beban tetap mengalir terbaca oleh rele jarak sebagai impedansi sangat kecil di dekat titik asal bidang R-X, yang langsung memicu trip palsu Zona 1. (Sumber: IEEE Std C37.113-2015, Klausul 4.7)</li>
    <li>Logika VT Fuse Failure (60/LOP) mendeteksi munculnya tegangan urutan negatif/nol (3V_0 atau V_2) tanpa perubahan arus urutan negatif/nol (3I_0 atau I_2) yang sebanding. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Jika gangguan tegangan terjadi pada seluruh tiga fasa sekaligus (MCB 3-fasa trip), rele menggunakan penurunan mendadak tegangan urutan positif (ΔV_1) tanpa perubahan mendadak arus (ΔI_1) serta kontak bantu MCB VT. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔV_1, ΔI_1 = perubahan tegangan dan arus urutan positif antar-siklus; V_2, I_2 = komponen urutan negatif; LOP = Loss of Potential.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat aktivasi blokir LOP 1/2 fasa: (V_2 > 0,15 · V_n ATAU 3·V_0 > 0,15 · V_n) DAN (I_2 < 0,10 · I_n DAN 3·I_0 < 0,10 · I_n). Saat LOP aktif, seluruh zona rele jarak (21) diblokir dan alarm dikirim ke SCADA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beban normal mengalir I_load = 400 A simetris (I_2 = 0,01 A). Putusnya sekering fasa R menjatuhkan V_R ke nol sehingga 3V_0 muncul sebesar 33% V_n sementara arus tidak berubah. Rele mengenali kondisi ini sebagai LOP dalam waktu kurang dari 15 ms dan memblokir trip Zona 1. Latihan: Mengapa syarat arus I_2 tetap harus diperiksa sebelum mengaktifkan blokir LOP?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail wiring panel distribusi tegangan sekunder 110 V antar-bay.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi seluruh elemen impedansi dari Bab 4–8 terhadap kegagalan pasokan tegangan instrumen.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan kontak bantu MCB VT tanpa logika perhitungan V_2/I_2 internal sehingga sekering lepas tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Rasio, Pergeseran Sudut Fasa, dan Beban Sekunder CT/VT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung akumulasi galat rasio dan sudut fasa rangkaian sekunder serta pengaruhnya pada posisi impedansi terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan rasio CT (±1% s.d. ±5%) dan VT (±0,5% s.d. ±1%) ditambah kesalahan sudut fasa secara langsung menggeser magnitudo dan sudut vektor Z_app = V_sec / I_sec. (Sumber: IEC 61869-2:2012; IEC 61869-3:2011)</li>
    <li>Beban kabel penghantar panjang pada sistem sekunder 5 A menghasilkan rugi daya I²R sebesar 25 kali lebih besar dibandingkan sistem sekunder 1 A. (Sumber: IEEE Std C57.13-2016)</li>
    <li>Rangkaian sekunder CT harus ditanahkan tepat di satu titik saja untuk mencegah arus sirkulasi tanah yang mendistorsi arus residual 3I_0. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_sec = impedansi sekunder = Z_pri · (CTR / VTR) (Ω); ε_tot = galat total gabungan CT dan VT (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas galat terburuk: ε_Z,max ≈ |ε_VT| + |ε_CT|. Rugi daya kabel sekunder: P_lead = I_n² · (2 · ρ · L / A) untuk lintasan bolak-balik fasa-netral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel tembaga 2,5 mm² (ρ = 0,0178 Ω·mm²/m) sepanjang 100 m dari switchyard ke ruang rele memiliki R_loop = 2 × 0,0178 × 100 / 2,5 = 1,424 Ω. Pada arus nominal 5 A, beban kabel = 5² × 1,424 = 35,6 VA (melebihi batas CT 30 VA). Pada arus nominal 1 A, beban hanya 1² × 1,424 = 1,42 VA. Latihan: Hitung penampang kabel minimum untuk menjaga beban kabel 5 A di bawah 10 VA pada jarak 100 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian sekunder proteksi jarak; tidak membahas metode pengujian kalibrasi rasio di pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat verifikasi lapangan pada Bab 17 (Pengujian Injeksi Sekunder).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dua titik pentanahan pada rangkaian sekunder CT (di marshalling kiosk dan di panel rele) yang mengakibatkan pembagian arus gangguan tanah.</p>
  </details>
  <details>
  <summary><h3>F. Pemilihan Filter Anti-Aliasing dan Estimasi Fasor Numerik pada Kondisi Transien</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran filter analog low-pass dan algoritma DFT satu siklus/setengah siklus dalam meredam distorsi transien CT/CVT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Filter anti-aliasing analog memotong komponen harmonik di atas setengah frekuensi pencuplikan Nyquist sebelum konversi analog-ke-digital (ADC). (Sumber: Horowitz, S. H. & Phadke, A. G., 2014, Power System Relaying, Ed. 4)</li>
    <li>Algoritma Discrete Fourier Transform (DFT) satu siklus penuh menolak harmonik orde tinggi dan mengurangi dampak komponen DC meluruh, khususnya bila dipadukan dengan filter mimic atau cosine filter. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Pada sistem tegangan ekstra tinggi (500 kV), jendela pengukuran adaptif menyeimbangkan kecepatan trip Zona 1 (~12–20 ms) terhadap kekebalan transien gelombang berjalan. (Sumber: IEC 60255-121:2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f_s = frekuensi sampling ADC (Hz); f_N = frekuensi Nyquist = f_s / 2 (Hz); N = jumlah sampel per siklus frekuensi dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi magnitudo fundamental DFT 1 siklus: X_1 = (2 / N) · Σ x[k] · e^(−j · 2πk / N) untuk k = 0 sampai N−1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rele jarak numerik pada sistem 50 Hz mencuplik dengan f_s = 3.200 Hz sehingga N = 64 sampel/siklus dan frekuensi Nyquist f_N = 1.600 Hz. Filter anti-aliasing analog disetel pada frekuensi potong sekitar 600–800 Hz agar harmonik orde tinggi tidak terlipat (aliasing) ke frekuensi dasar 50 Hz saat terjadi transien CT/CVT. Latihan: Tentukan N dan f_N apabila sistem 60 Hz menggunakan f_s = 3.840 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada peredaman transien CT/CVT oleh filter anti-aliasing dan DFT; perbandingan arsitektur perangkat keras/burden VA antar-generasi rele sudah dibahas di Bab 10C.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi mutu sinyal Bab 14 sebelum masuk ke stabilitas sistem dan ayunan daya pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan waktu operasi rele numerik berbasis jendela 1 siklus dengan rele elektromagnetis tanpa memperhitungkan jeda konvergensi filter saat gangguan jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Power Swing Blocking (PSB) dan Out-of-Step Tripping (OST)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pergerakan impedansi tampak selama ayunan daya sistem, pembedaan laju gerak impedansi terhadap gangguan asli, serta desain zona blokir dan pemisahan jaringan.</p>
  <details>
  <summary><h3>A. Pergerakan Impedansi Tampak Selama Ayunan Daya Dua Mesin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan lintasan impedansi tampak di bidang R-X ketika sudut fasa antar-dua sumber generator berosilasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ayunan daya terjadi setelah gangguan besar, lepasnya pembangkit, atau penutupan saluran sehingga sudut daya δ antara dua sumber berubah dinamis. (Sumber: IEEE Std C37.113-2015, Klausul 4.6)</li>
    <li>Apabila amplitudo tegangan kedua sumber sama (|E_A| = |E_B|), lintasan impedansi tampak membentuk garis lurus tegak lurus yang memotong tepat titik tengah impedansi total Z_total = Z_SA + Z_L + Z_SB. (Sumber: Kundur, P., 1994, Power System Stability and Control)</li>
    <li>Ayunan daya yang dalam dapat melintas masuk ke Zona 3, Zona 2, bahkan Zona 1 rele jarak sehingga memicu trip berantai (cascading outage) apabila tidak diblokir. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>δ = sudut daya antar-tegangan internal generator E_A dan E_B (derajat); k = |E_A| / |E_B| = rasio tegangan sumber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk k = 1: Z_app = (Z_total / 2) · [1 − j · cot(δ / 2)] − Z_SA. Saat δ = 180°, impedansi melintasi pusat elektris (electrical center) pada Z_total / 2 − Z_SA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem dua mesin memiliki Z_SA = 10∠85° Ω, Z_L = 30∠85° Ω, dan Z_SB = 10∠85° Ω sehingga Z_total = 50∠85° Ω. Pada sudut δ = 90°, cot(45°) = 1 sehingga Z_app = 25∠85° · (1 − j1) − 10∠85° = 15∠85° − j25∠85° (magnitudo √(15² + 25²) = 29,15 Ω dengan sudut 85° − arctan(25/15) = 25,96° dari titik asal). Saat δ = 180°, Z_app jatuh tepat di 15∠85° Ω (di tengah saluran Zona 1). Latihan: Hitung Z_app pada δ = 120°.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan model dua mesin setara; analisis ayunan multi-mesin penuh memerlukan simulasi stabilitas transien RMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perancangan blinder luar/dalam PSB pada Subbab 15B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ayunan daya hanya terjadi pada saluran interkoneksi 500 kV padahal saluran 150 kV radial-bermesin juga dapat mengalami osilasi.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Deteksi Ayunan Daya (Blinder Ganda dan Laju Perubahan Impedansi)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tunda waktu transisi Δt antara karakteristik blinder luar dan dalam untuk membedakan ayunan daya dari hubung singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan hubung singkat, vektor impedansi tampak melompat seketika dari titik beban ke dalam zona proteksi dalam waktu kurang dari satu siklus. (Sumber: IEEE Std C37.113-2015, Klausul 4.6.2)</li>
    <li>Selama ayunan daya, vektor impedansi bergerak lebih lambat melintasi selisih antara blinder luar dan blinder dalam (ΔZ) sehingga memerlukan waktu transisi Δt yang terukur. (Sumber: Horowitz, S. H. & Phadke, A. G., 2014, Power System Relaying, Ed. 4)</li>
    <li>Rele jarak numerik umumnya menggunakan batas tunda Δt_set sekitar 20–60 ms (tergantung frekuensi ayunan maksimum 3–7 Hz) untuk mengaktifkan blokir PSB. (Sumber: IEC 60255-121:2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_out, R_in = batas resistif blinder luar dan blinder dalam (Ω); f_slip = frekuensi selip maksimum ayunan daya (Hz); Δt_PSB = waktu transisi terukur (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi waktu lintas blinder: Δt = [(δ_in − δ_out) / 360°] × (1 / f_slip). Syarat PSB: apabila Δt > Δt_set, blokir zona jarak diaktifkan; apabila Δt ≤ Δt_set, diklasifikasikan sebagai gangguan asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sudut lintasan antara blinder luar (δ_out = 90°) dan blinder dalam (δ_in = 120°) adalah Δδ = 30°. Untuk frekuensi selip tercepat f_slip = 4 Hz, waktu lintas minimum adalah Δt = (30 / 360) × (1 / 4) = 0,0208 s = 20,8 ms. Oleh karena itu Δt_set dipilih di bawah angka tersebut, misalnya 15–18 ms. Latihan: Hitung Δt jika selisih sudut Δδ diperlebar menjadi 45° pada f_slip = 5 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma continuous impedance rate-of-change (dZ/dt) milik pabrikan tertentu secara tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil geometri bidang R-X Subbab 15A ke dalam parameter pengaturan PSB rele.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel Δt_set terlalu besar sehingga ayunan daya cepat (4–6 Hz) salah diklasifikasikan sebagai gangguan dan menyebabkan trip palsu.</p>
  </details>
  <details>
  <summary><h3>C. Unblocking Logika PSB Saat Terjadi Gangguan di Tengah Ayunan Daya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan logika pelepasan blokir (unblocking) agar rele jarak tetap memutus gangguan fasa-tanah atau fasa-fasa asli selama ayunan berlangsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ayunan daya tiga fasa merupakan fenomena simetris yang hanya mengandung arus urutan positif (I_1) tanpa komponen urutan negatif (I_2) atau urutan nol (I_0). (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Bila gangguan asimetris (1-fasa-tanah atau 2-fasa) muncul saat PSB aktif, kemunculan I_2 atau 3I_0 seketika membuka blokir (unblock) agar zona jarak kembali bekerja normal. (Sumber: IEEE Std C37.113-2015, Klausul 4.6.3)</li>
    <li>Untuk gangguan tiga fasa simetris selama ayunan daya, rele mendeteksi percepatan perubahan sudut/magnitudo impedansi mendadak atau tidak simetrisnya kelanjutan lintasan dZ/dt. (Sumber: Anderson, P. M., 1999, Power System Protection)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_2 / I_1 = rasio arus urutan negatif terhadap urutan positif; PSB_release = sinyal pelepasan blokir internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi unblock gangguan asimetris: (PSB aktif) DAN (3·I_0 > 0,10 · I_n ATAU I_2 > 0,10 · I_n ATAU I_2 / I_1 > 0,08). Setelah aktif, blokir zona yang dipilih dibuka seketika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika ayunan daya sedang berlangsung (PSB aktif), terjadi sambaran petir yang memicu gangguan fasa S ke tanah dengan arus I_F = 3.200 A (3I_0 = 3.200 A, I_2 = 1.067 A). Rele segera melepaskan blokir PSB dalam waktu kurang dari 10 ms dan memutus gangguan melalui Zona 1. Latihan: Mengapa pemeriksaan rasio I_2 / I_1 berguna dibandingkan hanya ambang mutlak I_2?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika unblock lokal rele jarak tanpa membahas skema Special Protection Scheme (SPS).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin bahwa perlindungan keandalan Subbab 15B tidak mengorbankan keamanan saat gangguan ganda terjadi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan PSB memblokir Zona 1 secara permanen tanpa logika unblock urutan negatif/nol pada saluran berisiko petir tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Fungsi Power Swing Blocking (PSB) dan Out-of-Step Tripping (OST)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan suatu gardu harus menahan trip (PSB) dan kapan harus sengaja memisahkan jaringan (OST) saat lepas sinkronisme.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PSB bertugas mencegah pemutusan tidak perlu saat ayunan daya masih stabil dan berpotensi pulih sendiri. (Sumber: IEEE Std C37.113-2015, Klausul 4.6.4)</li>
    <li>OST (ANSI 78) bertugas memutus saluran secara terkendali di titik pemisahan (island separation point) ketika generator sudah kehilangan sinkronisme (δ melampaui 180°) agar area terisolasi dapat bertahan. (Sumber: Kundur, P., 1994, Power System Stability and Control)</li>
    <li>Untuk mengurangi stres dielektrik pemutus tenaga akibat beda tegangan hingga 2×V_n pada δ = 180°, OST sering disetel agar trip dilakukan setelah impedansi keluar dari blinder dalam (trip-on-the-way-out). (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trip-on-the-way-in = pemutusan saat sudut menuju 180°; Trip-on-the-way-out = pemutusan setelah melewati 180° saat beda tegangan menurun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan pemulihan puncak lintas kutub PMT pada sudut δ: V_rec = 2 · E · sin(δ / 2). Pada δ = 180° tegangan bernilai 2·E; pada δ = 240° (atau −120°) turun menjadi 1,73·E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jaringan 500 kV (E_ph-n = 288,7 kV RMS), memutus PMT tepat pada δ = 180° membebankan tegangan beda fasa sebesar 2 × 288,7 = 577,4 kV RMS antar-kontak. Menunggu hingga lintasan keluar di δ = 270° menurunkan tegangan menjadi 2 × 288,7 × sin(135°) = 408,2 kV RMS (turun 29,3%). Latihan: Hitung tegangan lintas kutub PMT jika trip dilakukan pada δ = 300°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan strategi pertahanan under-frequency load shedding (UFLS) pasca-islanding.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan koordinasi proteksi stabilitas sebelum membahas fitur Load Blinder dan SOTF pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan OST pada setiap gardu sepanjang saluran interkoneksi sehingga pulau kelistrikan terbentuk di titik acak yang defisit beban atau pembangkit.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan Zona yang Diblokir PSB dan Batas Waktu Pemulihan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan zona jarak mana saja (Z1, Z2, Z3) yang diblokir oleh PSB serta penetapan timer reset aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Umumnya PSB memblokir Zona 1, Zona 2, dan Zona 3 secara selektif; namun beberapa utilitas membiarkan Zona 1 tetap bebas jika ayunan daya stabil tidak pernah menyentuh Zona 1 berdasarkan studi sistem. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
    <li>Timer pembatas (PSB hold/reset timer) sekitar 1,5–2,5 detik digunakan agar jika terjadi ayunan lambat tanpa keluar atau macet di dalam zona, proteksi tidak terblokir selamanya. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Pengaturan PSB harus diselaraskan dengan hasil studi stabilitas transien (transient stability study) milik operator sistem. (Sumber: IEEE Std C37.113-2015, Klausul 4.6)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_PSB,max = batas durasi blokir PSB sebelum reset/unblock otomatis (s); t_reset = waktu tunda pelepasan blokir setelah impedansi keluar dari blinder luar (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih t_PSB,max > waktu 1 periode ayunan stabil paling lambat (misal 1,5–2,0 s untuk f_slip = 0,5–0,7 Hz) dan koordinasikan dengan batas termal saluran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Studi sistem menunjukkan ayunan daya terendah terjadi pada frekuensi 0,6 Hz (periode 1,67 s) dengan ayunan maksimal masuk ke Zona 2 selama 0,65 s. Menetapkan t_PSB,max = 1,5 s memastikan ayunan stabil terblokir penuh sementara gangguan macet di zona tetap memiliki jalan cadangan. Latihan: Evaluasi apakah t_PSB,max = 0,5 s memadai untuk ayunan berfrekuensi 0,6 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan PSS (Power System Stabilizer) di sisi eksitasi generator.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan stabilitas dinamis sebelum memasuki fitur-fitur pendukung rele jarak di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel t_PSB,max = 0 (blokir tak terbatas) sehingga rele tidak pernah memutus gangguan simetris berkepanjangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Load Blinder, Switch-On-To-Fault (SOTF), dan Fault Locator</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fitur pendukung utama di dalam rele jarak numerik yang meningkatkan keamanan terhadap beban berat, pemutusan cepat saat energisasi, dan pencarian titik gangguan.</p>
  <details>
  <summary><h3>A. Pencegahan Load Encroachment dengan Karakteristik Load Blinder</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung impedansi beban minimum darurat dan merancang sudut serta batas resistif load blinder agar Zona 3 tidak trip saat beban puncak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban berat dengan tegangan turun (misalnya 0,85 p.u.) memperkecil magnitudo impedansi beban Z_load sehingga berisiko masuk ke lingkaran Zona 2 atau Zona 3 mho besar (load encroachment). (Sumber: NERC PRC-023-4 / IEEE Std C37.113-2015, Klausul 4.4)</li>
    <li>Load blinder memotong area bidang R-X di sekitar sumbu resistif dengan batas magnitudo resistif R_load serta sudut beban maksimum θ_load (±30° s.d. ±45°). (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Sesuai panduan keandalan NERC PRC-023, batas loadability saluran diupayakan sekurang-kurangnya 150% rating darurat saluran pada tegangan 0,85 p.u. dan faktor daya 0,85. (Sumber: IEEE Std C37.113-2015, Klausul 4.4.2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_load,min = impedansi beban minimum pada kondisi darurat (Ω); R_blinder = batas resistif potong load blinder (Ω); θ_load = sudut faktor daya beban maksimum (derajat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z_load,min = (V_min,kV)² / (√3 · V_min,kV · I_emerg) = V_min,kV / (√3 · I_emerg). Biasanya R_blinder disetel 0,80–0,85 × Z_load,min dengan margin aman terhadap batas resistif gangguan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saluran 150 kV memiliki rating darurat I_emerg = 1.200 A. Pada tegangan jatuh V_min = 0,85 × 150 = 127,5 kV, impedansi beban minimum adalah Z_load,min = 127.500 / (√3 × 1.200) = 61,34 Ω primer. Dengan sudut beban maksimum ±30°, R_blinder disetel 0,85 × 61,34 × cos(30°) = 45,15 Ω primer. Latihan: Tentukan Z_load,min dan R_blinder bila arus darurat naik menjadi 1.600 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain skema load shedding otomatis tingkat sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas jangkauan Zona 3 Bab 8 dengan keamanan operasi harian saat beban puncak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel R_blinder lebih kecil daripada resistansi busur gangguan ujung saluran sehingga Zona 3 gagal mendeteksi gangguan tanah resistif tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Logika dan Aplikasi Switch-On-To-Fault (SOTF)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme pemutusan instan saat pemutus tenaga ditutup ke saluran yang masih berstatus hubung singkat atau grounding kerja tertinggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika PMT ditutup pada saluran yang masih memiliki klem pentanahan kerja (grounding clamp), tegangan bus turun tajam mendekati nol dan arus gangguan mengalir tinggi tanpa tegangan memori valid. (Sumber: IEEE Std C37.113-2015, Klausul 4.8)</li>
    <li>Logika SOTF mengaktifkan trip instan tanpa tunda waktu (umumnya melalui Zona 2/Zona 3 tak berarah atau elemen arus lebih tinggi I>>) selama jendela waktu aktif sekitar 200–500 ms pasca-penutupan PMT. (Sumber: IEC 60255-121:2014)</li>
    <li>Aktivasi SOTF dapat dipicu oleh kontak bantu penutupan PMT (manual close / CB open-to-close) atau deteksi otomatis saluran mati (dead line detection: tegangan dan arus di bawah ambang). (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_SOTF = durasi jendela aktif SOTF setelah penutupan PMT (ms); DLD = Dead Line Detection (indikator saluran tidak bertegangan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Logika tipikal: SOTF_active = (Manual_Close OR DLD_active) diperpanjang selama t_SOTF (misal 300 ms). SOTF_trip = SOTF_active AND (Z2_start OR Z3_start OR I_inst_pickup).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah SUTT 150 kV selesai dipelihara, tetapi satu klem grounding lupa dilepas di dekat gardu. Saat PMT ditutup, tegangan jatuh di bawah 10% V_n dan arus mencapai 6 kA. Karena jendela SOTF aktif selama 300 ms, rele langsung mengirim sinyal trip dalam 20 ms tanpa menunggu tunda Zona 2 sebesar 350 ms. Latihan: Mengapa tegangan memori tidak dapat diandalkan saat penutupan ke gangguan dekat gardu?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur operasional izin kerja (Permit-to-Work) dan LOTO di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi gangguan dekat gardu dengan polarisasi memori Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal Manual_Close tersangkut aktif (stuck high) sehingga Zona 2 berubah menjadi trip instan permanen.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja Fault Locator Satu Ujung (Single-Ended Impedance Algorithm)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung estimasi jarak titik gangguan (km atau %) menggunakan algoritma reaktansi sederhana, Takagi, dan modifikasi Takagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma reaktansi sederhana membagi reaktansi tampak Im(V/I) dengan reaktansi satuan saluran X_1' sehingga sangat mudah namun peka terhadap kesalahan sudut akibat infeed dan resistansi gangguan. (Sumber: IEEE Std C37.114-2014, Klausul 4.2)</li>
    <li>Algoritma Takagi memanfaatkan arus tambahan (superimposed fault current ΔI = I_F − I_pre) untuk mengeliminasi pengaruh sudut arus gangguan lawan pada kondisi resistansi gangguan R_F. (Sumber: Takagi, T. dkk., 1982, IEEE Trans. PAS)</li>
    <li>Pada gangguan fasa-tanah, kompensasi urutan nol k_0 yang akurat mutlak diperlukan karena kesalahan 10% pada Z_0 dapat menggeser lokasi gangguan hingga beberapa kilometer. (Sumber: IEEE Std C37.114-2014, Klausul 4.3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m = jarak fraksional titik gangguan dari rele (0 s.d. 1 p.u.); ΔI = arus tambahan (I_F − I_pre); I_F* = konjugat kompleks arus gangguan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Takagi: m = Im(V_relay · ΔI*) / Im(Z_L1 · I_relay · ΔI*). Jarak fisik d (km) = m × L_total (km).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SUTT 40 km memiliki Z_L1 = 4 + j16 Ω. Saat gangguan fasa-fasa, V_relay = 10∠60° kV, I_relay = 1,25∠−20° kA, sehingga Z_app = 8∠80° Ω = 1,39 + j7,88 Ω. Dengan metode reaktansi sederhana: m = 7,88 / 16 = 0,4925 → jarak d = 0,4925 × 40 = 19,7 km dari gardu pengirim. Latihan: Jika resistansi busur dan infeed menggeser Im(Z_app) menjadi 9,2 Ω, berapa persen kesalahan lokasi gangguan yang timbul?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fault locator satu ujung berbasis impedansi; tidak membahas fault locator dua ujung tersinkronisasi GPS atau traveling wave.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai parameter saluran Bab 2 dan k_0 Bab 3 untuk fungsi diagnostik operasi saluran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan satuan ohm primer dan ohm sekunder saat memasukkan parameter panjang dan impedansi saluran ke fitur fault locator.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Rele Jarak dengan Auto-Reclose (AR / ANSI 79)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami interaksi sinyal trip Zona 1 dan Zona 2 dengan fungsi penutupan ulang otomatis satu fasa (1-pole) maupun tiga fasa (3-pole).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mayoritas gangguan pada SUTT (sekitar 70%–85%) bersifat temporer seperti sambaran petir atau sentuhan ranting sehingga auto-reclose meningkatkan kontinuitas penyaluran daya. (Sumber: IEEE Std C37.113-2015, Klausul 4.9)</li>
    <li>Umumnya hanya trip Zona 1 instan (tanpa gangguan multikfasa bila mode 1-pole) yang memicu auto-reclose, sedangkan trip Zona 2/Zona 3 atau SOTF memblokir auto-reclose (lockout). (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Waktu mati (dead time) auto-reclose harus lebih lama daripada waktu pemadaman busur sekunder (~0,3–0,5 s pada 150 kV dan ~0,8–1,2 s pada 500 kV). (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_dead = waktu mati antara bukaan PMT dan perintah tutup ulang (s); t_reclaim = waktu pemulihan setelah AR berhasil (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan 1-pole AR tipikal: Gangguan 1-fasa → Trip Zona 1 fasa terganggu → tunggu t_dead → perintah Close PMT → jika sukses bertahan melewati t_reclaim (misal 10–30 s), AR siap kembali; jika gagal, Final Trip 3-fasa dan Lockout.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SUTT 150 kV mengalami gangguan fasa R-tanah temporer. Zona 1 trip pada t = 25 ms, PMT membuka pada t = 75 ms, AR menghitung t_dead = 0,8 s lalu menutup kembali PMT pada t = 0,875 s. Gangguan telah hilang sehingga sistem pulih penuh tanpa pemadaman pelanggan. Latihan: Mengapa trip akibat SOTF wajib langsung mengunci (lockout) auto-reclose?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian synchrocheck (ANSI 25) secara rinci untuk penutupan ulang tiga fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan selektif Zona 1 Bab 6 dengan keandalan pasca-gangguan jaringan transmisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan auto-reclose berulang pada saluran campuran kabel tanah (SKTT) yang gangguannya hampir selalu permanen.</p>
  </details>
  <details>
  <summary><h3>E. Supervisi Arus Lebih Minimum dan Deteksi Arah Gangguan Dekat Bus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan rele jarak hanya bekerja saat arus gangguan melampaui ambang sensitivitas dan memiliki arah yang benar pada gangguan tepat di rel busbar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen pengawas arus minimum (minimum current fault detector I_min) mencegah pembagian V/I menghasilkan nilai acak tak terhingga ketika arus mendekati nol saat beban kosong. (Sumber: IEC 60255-121:2014)</li>
    <li>Untuk gangguan tepat di depan rel busbar (close-in 3-phase fault), tegangan V_ph mendekati nol sehingga polarisasi memori mutlak diperlukan guna menentukan arah maju atau mundur. (Sumber: IEEE Std C37.113-2015, Klausul 4.3)</li>
    <li>Penyetelan I_min umumnya berada sekitar 0,10–0,20 × I_n (atau di bawah arus gangguan minimum saluran terjauh dengan margin aman). (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_min = arus ambang aktivasi pengukur impedansi (A); t_mem = durasi retensi tegangan memori pra-gangguan (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat I_min: I_min ≤ I_F,min / 1,5. Pada kondisi gangguan dekat bus, rele membandingkan sudut I_F terhadap tegangan memori V_mem selama jendela t_mem (umumnya 50–100 ms hingga beberapa siklus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada CT rasio 1.000/1 A, arus gangguan minimum ujung saluran jauh adalah 600 A primer (0,6 A sekunder). Batas I_min harus disetel paling tinggi 0,6 / 1,5 = 0,4 A sekunder (umum dipilih 0,15–0,20 A sekunder). Latihan: Apa dampak jika I_min disetel terlalu tinggi di atas 0,8 A sekunder pada kasus tersebut?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi kegagalan pemutus tenaga (breaker failure / 50BF).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian fitur pengaman internal rele sebelum memasuki pengujian laboratorium pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang I_min terlalu rendah mendekati derau ADC sehingga rele berulang kali melakukan pickup palsu saat gangguan kecil sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengujian Injeksi Sekunder Rele Jarak Menurut IEC 60255-121</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan prosedur pengujian injeksi sekunder untuk verifikasi reach statis, kurva karakteristik bidang R-X, waktu tunda zona, dan fitur dinamis rele jarak.</p>
  <details>
  <summary><h3>A. Persiapan Rangkaian Uji Injeksi Sekunder dan Keselamatan Kerja</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan alat uji injeksi tiga fasa, isolasi terminal CT/VT, serta verifikasi keamanan sebelum pengujian di gardu induk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebelum injeksi sekunder, rangkaian arus CT dari switchyard wajib di-short circuit pada test block terlebih dahulu agar tidak timbul tegangan tinggi berbahaya akibat rangkaian sekunder terbuka. (Sumber: IEEE Std C37.113-2015, Klausul 7; PUIL 2020)</li>
    <li>Rangkaian trip menuju koil pemutus tenaga (PMT) dan bus transfer proteksi harus diisolasi agar injeksi pengujian tidak memicu pemadaman saluran berbeban. (Sumber: IEC 60255-121:2014)</li>
    <li>Penguji wajib mencocokkan nilai setting aktif, rasio CT/VT, serta konfigurasi logika biner I/O terhadap dokumen setting resmi (Relay Setting Sheet) terbaru. (Sumber: IEEE Std C37.113-2015, Klausul 7.2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Test block = blok uji pemutus dan penghubung singkat rangkaian sekunder; I_test, V_test = besaran arus dan tegangan injeksi sekunder.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan isolasi aman: (1) verifikasi izin kerja/PTW, (2) isolasi jalur trip PMT, (3) hubung singkat sisi CT ke lapangan dan putus ke rele, (4) putus jalur VT lapangan ke rele, (5) hubungkan kabel injeksi alat uji dengan polaritas terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel saluran 150 kV dengan CT 1.200/1 A dan VT 150.000/100 V, faktor konversi impedansi sekunder ke primer adalah K_Z = CTR / VTR = 1.200 / 1.500 = 0,8. Apabila alat uji menginjeksikan Z_sec = 4,0 Ω, maka impedansi tersebut setara dengan Z_pri = 4,0 / 0,8 = 5,0 Ω primer. Latihan: Tentukan faktor K_Z untuk CT 2.000/5 A dan VT 500.000/110 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian injeksi primer (primary injection) transformator arus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan parameter fisik Bab 1–16 ke verifikasi perangkat keras aktual di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memutus kabel terminal arus CT sebelum memastikan tuas shorting pada test block sudah tertutup sempurna.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian Akurasi Reach Statis (Pick-up / Boundary Testing) Zona 1–3</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan uji pencarian batas (search test / ramp test) pada beberapa sudut bidang R-X untuk memverifikasi ketepatan jangkauan impedansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji reach statis memverifikasi bahwa batas operasi karakteristik rele sesuai dengan nilai setting pada berbagai sudut uji (misal 0°, 30°, 60°, sudut saluran θ_L, 90°, dan 120°). (Sumber: IEC 60255-121:2014, Klausul 6.3)</li>
    <li>Menurut IEC 60255-121, toleransi akurasi jangkauan statis rele jarak numerik umumnya berada dalam kisaran ±5% dari nilai setting pada kondisi referensi. (Sumber: IEC 60255-121:2014)</li>
    <li>Pengujian dilakukan minimal pada satu loop fasa-fasa (misal R-S) dan satu loop fasa-tanah (misal R-N) untuk turut memvalidasi kebenaran faktor kompensasi tanah k_0. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ε_reach = persentase galat reach terukur = [(Z_meas − Z_set) / Z_set] × 100%; toleransi standar ≤ ±5%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ramp: Tetapkan arus konstan I_test (misal 2–5 A untuk CT 1 A), kurangi tegangan V_test secara bertahap dari titik luar zona menuju titik dalam hingga kontak trip/start berubah status, lalu catat Z_meas = V_trip / I_test.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setting reach Zona 1 pada sudut saluran 78° adalah 6,40 Ω sekunder. Hasil uji ramp menunjukkan titik pick-up berada di 6,28 Ω sekunder. Galat terukur ε_reach = [(6,28 − 6,40) / 6,40] × 100% = −1,875%, memenuhi batas toleransi ±5%. Latihan: Evaluasi apakah hasil uji 6,78 Ω memenuhi batas toleransi IEC 60255-121.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguraikan uji reach kondisi tunak (steady-state); uji transien dinamis dibahas pada Subbab 17D.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi validasi kurva mho/quadrilateral dari Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya satu sudut (misalnya sudut saluran) sehingga kesalahan setting batas resistif R_reach tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Waktu Operasi Zona (Time-Distance / Shot Testing)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi waktu tunda trip Zona 1, Zona 2, dan Zona 3 menggunakan metode shot test pada beberapa titik di dalam dan di luar batas zona.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Shot test menyuntikkan keadaan gangguan secara mendadak (step change) dari kondisi pra-gangguan normal (pre-fault) ke titik impedansi uji tetap dan mengukur waktu hingga kontak trip menutup. (Sumber: IEC 60255-121:2014, Klausul 6.4)</li>
    <li>Titik uji standar umumnya mencakup 50%, 95%, dan 105% dari masing-masing batas jangkauan zona (di dalam dan tepat di luar batas) untuk memastikan selektivitas tepi zona. (Sumber: IEEE Std C37.113-2015, Klausul 7.3)</li>
    <li>Waktu operasi Zona 1 di tengah zona (~50% reach) diharapkan sekitar 15–30 ms, sedangkan titik 95% dapat sedikit lebih lambat akibat filter konvergensi fasor. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_trip = waktu operasi rele terukur (ms); t_set = waktu tunda setting zona (ms); state pre-fault = tegangan nominal, arus beban kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan shot: (1) injeksikan kondisi pre-fault selama 0,5–1,0 detik, (2) lompatkan ke titik gangguan uji (misal 95% Z1), (3) ukur selisih waktu dari awal gangguan hingga penutupan output binary trip, (4) ulangi pada 105% Z1 untuk memastikan waktu berubah ke t_Z2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian SUTT 150 kV (Z1 = 6,4 Ω, t1 = 0 ms; Z2 = 9,6 Ω, t2 = 350 ms) menghasilkan t_trip = 22 ms pada shot 3,2 Ω (50% Z1), 34 ms pada shot 6,08 Ω (95% Z1), dan 371 ms pada shot 6,72 Ω (105% Z1). Transisi waktu tepat berada di batas Z1. Latihan: Apa penyebab paling mungkin jika shot 105% Z1 tetap trip dalam 25 ms?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas waktu mekanis buka pemutus tenaga (breaker timing test).</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi koordinasi waktu bertingkat dari Bab 6–8 pada perangkat fisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan shot test langsung dari kondisi tegangan/arus nol tanpa state pre-fault sehingga elemen memori tegangan dan arah tidak aktif secara realistis.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Dinamis SIR Tinggi, Transien CVT, dan Pemutusan Arah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketahanan rele jarak terhadap gangguan dekat bus (zero voltage) serta gangguan ber-SIR tinggi dan gangguan arah mundur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji gangguan arah mundur (reverse fault test) memverifikasi bahwa elemen direksional menahan trip Zona 1 dan Zona 2 saat sudut arus berbalik 180° dari arah saluran lindung. (Sumber: IEC 60255-121:2014, Klausul 6.5)</li>
    <li>Uji close-in fault dilakukan dengan memberikan state pre-fault normal lalu menurunkan tegangan gangguan mendekati 0 V untuk membuktikan keefektifan memori tegangan. (Sumber: IEEE Std C37.113-2015, Klausul 7.4)</li>
    <li>Pengujian berbasis SIR tinggi mensimulasikan tegangan gangguan sangat kecil untuk memeriksa apakah Zona 1 mengalami overreach dinamis akibat filter pengukuran. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SIR_test = rasio Z_S / Z_L1 simulasi; V_test,fault = V_nominal / (1 + SIR_test).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memodelkan gangguan tepat di ujung Zona 1 pada nilai SIR tertentu, hitung V_test = V_n / (1 + SIR) dan I_test = V_test / Z_reach.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk tegangan sekunder VT V_n = 57,74 V (fasa-netral) dan Z_reach = 5,0 Ω pada uji SIR = 10, tegangan gangguan di ujung zona adalah V_test = 57,74 / 11 = 5,25 V dengan arus I_test = 5,25 / 5,0 = 1,05 A. Uji dilakukan pada sudut saluran untuk memastikan Zona 1 tidak overreach. Latihan: Hitung V_test dan I_test untuk SIR = 4 dengan parameter yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan simulasi state sequencer alat uji standar; pengujian gelombang EMTP/RTDS penuh berada di luar lingkup lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menvalidasi keandalan polarisasi memori Bab 4 dan mitigasi SIR tinggi Bab 14C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji batas SIR tinggi hanya dengan arus besar dan tegangan tinggi sehingga tidak merepresentasikan keterbatasan resolusi ADC tegangan kecil.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Fungsi PSB, Load Blinder, SOTF, dan VT Fuse Failure</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi fungsi pengaman tambahan rele jarak agar bekerja tepat sesuai logika setting yang dirancang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Power Swing Blocking (PSB) menggunakan sekuens impedansi yang bergerak lambat melintasi blinder luar dan dalam lalu memastikan kontak trip Zona 1/2 tertahan. (Sumber: IEC 60255-121:2014, Klausul 6.7)</li>
    <li>Uji VT Fuse Failure (LOP) memutus tegangan satu fasa (atau menurunkan ke nol) tanpa mengubah arus beban dan memastikan alarm LOP aktif serta Zona 21 terblokir. (Sumber: IEEE Std C37.113-2015, Klausul 7.5)</li>
    <li>Uji SOTF mengaktifkan input biner manual close (atau state saluran mati) lalu menyuntikkan gangguan Zona 2 dan memastikan waktu trip berubah menjadi instan. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δt_ramp = durasi gerak impedansi uji dari blinder luar ke blinder dalam (ms); LOP_alarm = sinyal biner alarm kehilangan tegangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji PSB dua tahap: (1) gerak lambat (Δt_ramp > Δt_set) → harap tidak trip (PSB aktif); (2) gerak lambat lalu sisipkan komponen gangguan fasa-tanah (I_2 / 3I_0) → harap unblock dan trip cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Δt_set = 20 ms, injeksikan lintasan ayunan daya dari 12 Ω menuju 3 Ω selama 150 ms (Δt_ramp ≈ 60 ms). Rele mengaktifkan LED PSB dan menahan trip Zona 1/2. Kemudian uji kedua dengan memicu gangguan fasa R-tanah di tengah lintasan; rele langsung unblock dan trip dalam 28 ms. Latihan: Mengapa uji unblock gangguan asimetris selama PSB sangat penting dilakukan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian skema teleproteksi komunikasi lintas gardu.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi secara langsung fitur-fitur Bab 14D, Bab 15, dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi PSB berfungsi hanya dengan melihat parameter aktif di layar tanpa pernah menyuntikkan lintasan gerak impedansi uji.</p>
  </details>
  <details>
  <summary><h3>F. Penyusunan Laporan Komisioning dan Kriteria Lulus/Gagal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan hasil pengujian secara tertelusur sebagai dasar persetujuan energisasi saluran transmisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laporan pengujian wajib mencantumkan nomor seri rele, versi firmware, checksum/nama berkas setting, nomor sertifikat kalibrasi alat uji, serta tanggal pelaksanaan. (Sumber: IEC 60255-121:2014)</li>
    <li>Setiap deviasi hasil uji di atas ±5% untuk reach atau di atas toleransi waktu pabrikan harus dicatat sebagai ketidaksesuaian dan diselidiki sebelum saluran dioperasikan. (Sumber: IEEE Std C37.113-2015, Klausul 7.6)</li>
    <li>Hasil uji referensi awal (as-left baseline) disimpan untuk perbandingan tren degradasi saat pemeliharaan berkala lima tahunan. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>As-found = hasil uji sebelum penyesuaian; As-left = hasil uji akhir setelah penyesuaian; Checksum = kode verifikasi integritas berkas setting.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format tabel uji minimal mencakup: Parameter Uji | Nilai Setting | Nilai Terukur | Deviasi (%) | Status (Lulus/Gagal) | Keterangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam uji Zona 2 fasa-tanah didapatkan Z_set = 10,0 Ω dan Z_meas = 10,32 Ω (+3,2%, Lulus); t_set = 350 ms dan t_meas = 368 ms (+18 ms, Lulus terhadap toleransi ±5% atau +30 ms). Berkas setting dan hasil uji ditandatangani penguji serta pengawas proteksi. Latihan: Sebutkan 3 tindakan korektif jika uji fasa-tanah meleset +18% sementara fasa-fasa akurat +1%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur manajemen aset CMMS tingkat perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahapan verifikasi sebelum beralih ke analisis rekaman pasca-gangguan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencatatan versi firmware dan checksum setting sehingga sulit melacak perubahan pasca-gangguan di kemudian hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Analisis Rekaman COMTRADE dan Evaluasi Pasca-Gangguan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan pembacaan berkas gangguan standar IEEE C37.111 (COMTRADE), rekonstruksi lintasan impedansi pada bidang R-X, dan audit unjuk kerja rele jarak.</p>
  <details>
  <summary><h3>A. Struktur Berkas Standar COMTRADE (IEEE C37.111 / IEC 60255-24)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami komponen berkas konfigurasi (.cfg), data sampel (.dat), dan header (.hdr) pada rekaman gangguan rele jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berkas .cfg berisi informasi stasiun, frekuensi sistem, daftar kanal analog (arus/tegangan) serta kanal digital (start, trip, AR), laju pencuplikan, dan faktor skala konversi. (Sumber: IEEE Std C37.111-2013 / IEC 60255-24:2013)</li>
    <li>Berkas .dat menyimpan nilai mentah sampel dalam format ASCII atau biner berurutan waktu dengan resolusi stempel waktu mikrodetik. (Sumber: IEEE Std C37.111-2013)</li>
    <li>Rele jarak modern menyimpan minimal beberapa ratus milidetik data pra-gangguan (pre-fault) agar insinyur dapat memverifikasi tegangan referensi dan aliran beban sebelum gangguan. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>COMTRADE = Common Format for Transient Data Exchange; kanal analog (I_R, I_S, I_T, V_R, V_S, V_T); kanal digital (status kontak biner).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi nilai mentah ASCII/biner ke nilai primer: X_rek = (a · X_raw + b) · rasio_CT/VT, dengan konstanta skala a dan offset b tercantum pada berkas .cfg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada berkas .cfg tercatat kanal arus fasa R memiliki a = 0,0025 dan b = 0. Apabila pada puncak gangguan file .dat menunjukkan nilai mentah X_raw = 2.400, maka arus sesaat primer sebesar 0,0025 × 2.400 = 6,0 kA puncak (≈ 4,24 kA RMS). Latihan: Sebutkan 4 kanal digital paling penting yang wajib direkam rele jarak saat terjadi trip.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi berkas rekaman untuk proteksi jarak; tidak membahas pemrograman parser COMTRADE biner.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sumber data primer untuk rekonstruksi bidang R-X pada Subbab 18B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis rekaman tanpa memeriksa apakah stempel waktu antar-gardu sudah tersinkronisasi NTP/PTP/GPS.</p>
  </details>
  <details>
  <summary><h3>B. Rekonstruksi Lintasan Impedansi (Impedance Trajectory) pada Bidang R-X</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan ulang pergerakan vektor Z_app dari kondisi pra-gangguan hingga pembukaan pemutus tenaga menggunakan perangkat lunak analisis gangguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekonstruksi lintasan impedansi menampilkan posisi titik beban awal, lompatan transien awal gangguan, titik stabil gangguan di dalam zona, hingga pergerakan ke luar zona saat busur padam. (Sumber: IEEE Std C37.113-2015, Klausul 8.2)</li>
    <li>Perbandingan antara lintasan impedansi rekaman dan karakteristik poligon/mho setting langsung memperlihatkan apakah gangguan berada jauh di dalam zona atau di area batas (marginal). (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Pada gangguan ber-CT jenuh, lintasan impedansi tampak melompat keluar-masuk batas karakteristik mengikuti setengah siklus gelombang yang terdistorsi. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_traj(t) = lintasan impedansi tampak sebagai fungsi waktu jendela DFT (Ω); t_fault = waktu awal inisiasi gangguan (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahapan evaluasi: (1) tandai t = 0 saat kenaikan arus mendadak, (2) identifikasi jenis gangguan dari fasa tegangan turun dan arus naik, (3) plot Z_app pada sudut fasa fundamental siklus ke-1 dan ke-2 setelah gangguan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekaman gangguan SUTT 150 kV menunjukkan kondisi pre-fault Z_load = 85∠22° Ω. Pada t = 0 ms terjadi lonjakan arus fasa S dan penurunan tegangan fasa S hingga 28% V_n; pada t = 20 ms impedansi stabil di 4,2∠78° Ω (di dalam Zona 1 = 6,4∠78° Ω) dan trip terbit pada t = 24 ms. Latihan: Ciri visual apa pada lintasan R-X yang membedakan ayunan daya dari hubung singkat?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan jaringan sistem penuh pada aplikasi simulasi dinamis.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teori karakteristik Bab 4–5 pada rekaman nyata lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil titik impedansi pada siklus pertama penuh tanpa memperhatikan komponen DC meluruh yang belum terfilter sempurna.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi Gangguan Ber-Resistansi Tinggi dan Kegagalan Konvergensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiagnosis gangguan pohon, layang-layang, atau kebakaran semak dari karakteristik arus dan resistansi tampak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gangguan vegetasi atau tanah lunak biasanya menunjukkan amplitudo arus gangguan sedang hingga kecil dengan bentuk gelombang mengandung harmonik orde ganjil (ketiga dan kelima). (Sumber: IEEE Std C37.113-2015, Klausul 8.3)</li>
    <li>Pada bidang R-X, gangguan ber-resistansi tinggi jatuh jauh di sebelah kanan batas R_reach Zona 1 sehingga baru dapat terdeteksi oleh proteksi arus lebih tanah berwaktu (51N/DEF) atau Zona 3. (Sumber: Anderson, P. M., 1999, Power System Protection)</li>
    <li>Rekaman berdurasi panjang memperlihatkan pertumbuhan bertahap arus gangguan (incipient fault) sebelum berubah menjadi hubung singkat permanen. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HIF = High-Impedance Fault; THD = Total Harmonic Distortion arus gangguan (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ciri analisis COMTRADE: periksa rasio R_app / X_app; apabila R_app jauh lebih besar dari X_app dan terdapat gelombang terpotong saat tegangan melintasi nol (arcing ignition), klasifikasikan sebagai gangguan resistif tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekaman gangguan SUTT 150 kV menunjukkan I_F = 450 A fasa R-tanah dengan 3I_0 = 450 A, X_app = 5,1 Ω, namun R_app = 28,4 Ω. Karena batas resistif Zona 1 hanya 12 Ω, rele jarak tidak trip dan gangguan dibersihkan oleh rele backup tanah 51N dalam waktu 0,85 s. Latihan: Jelaskan mengapa memperlebar R_reach Zona 1 secara ekstrem berbahaya bagi load encroachment.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma deteksi HIF berbasis pembelajaran mesin atau jaringan saraf.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan resistansi busur dan tanah Bab 13 melalui bukti rekaman operasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan rele jarak 'gagal bekerja' sebelum memeriksa apakah titik impedansi sebenarnya berada di luar poligon resistif R_reach.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Waktu Pemutusan Total (Clearing Time) dan Kinerja PMT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa waktu mulai dari inisiasi gangguan hingga arus benar-benar padam di semua tiga fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Total waktu pembersihan gangguan (total fault clearing time) adalah penjumlahan waktu operasi rele, waktu kerja rele bantu/trip coil (bila ada), serta waktu buka dan pemadaman busur PMT. (Sumber: IEEE Std C37.113-2015, Klausul 8.4)</li>
    <li>Pada sistem 150 kV, waktu pemutusan total Zona 1 umumnya berkisar 60–90 ms; waktu di atas 120 ms mengindikasikan kelambatan mekanis PMT atau kontak rele bantu. (Sumber: IEC 62271-100:2021)</li>
    <li>Jika arus pada satu fasa masih mengalir setelah dua fasa lain padam, perlu segera dievaluasi kemungkinan gangguan mekanisme pole-stuck atau kegagalan pemutus tenaga (breaker failure). (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_clear = t_relay + t_aux + t_CB (ms); t_CB = selisih waktu dari perintah trip terbit hingga pemadaman arus zero-crossing terakhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur dari file COMTRADE: (1) t_fault = awal lonjakan arus, (2) t_trip_out = aktifnya kanal digital Trip, (3) t_arc_ext = arus kembali ke nol. Hitung t_relay = t_trip_out − t_fault dan t_CB = t_arc_ext − t_trip_out.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekaman menunjukkan t_fault = 0 ms, t_trip_out = 26 ms, dan arus ketiga fasa padam sempurna pada t_arc_ext = 78 ms. Maka t_relay = 26 ms, t_CB = 52 ms, dan total waktu pembersihan t_clear = 78 ms (sangat baik untuk sistem 150 kV). Latihan: Apabila arus baru padam pada t = 165 ms sementara t_trip_out = 26 ms, subsistem mana yang harus segera diperiksa?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi rekaman listrik; tidak membahas analisis gas SF6 atau inspeksi kontak mekanik internal PMT.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas CCT stabilitas Bab 11E dengan kinerja peralatan gardu yang terukur aktual.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap waktu pemutusan gangguan hanya sama dengan waktu kerja rele tanpa memasukkan jeda buka mekanis PMT.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi Audit Unjuk Kerja Proteksi (Correct / Misoperation / Failure)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkategorikan setiap kejadian trip atau gagal trip sesuai standar pelaporan keandalan proteksi sistem tenaga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi benar (Correct Operation) berarti rele mendeteksi gangguan internal pada zona dan waktu yang semestinya serta menahan trip pada gangguan eksternal. (Sumber: IEEE Std C37.113-2015, Klausul 8.5)</li>
    <li>Maloperasi (Unwanted Operation / False Trip) mencakup trip tanpa gangguan atau trip di luar zona selektivitas (overreach), yang paling sering disebabkan salah setting, saturasi CT, atau kegagalan VT. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
    <li>Kegagalan operasi (Failure to Trip) merupakan kondisi paling kritis yang mengharuskan audit segera terhadap suplai DC, jalur trip coil, dan parameter k_0/reach. (Sumber: NERC PRC-004)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dependability = kemampuan selalu bekerja saat gangguan internal; Security = kemampuan menahan trip saat tidak ada gangguan internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung indikator tahunan: Correctness (%) = [N_correct / (N_correct + N_misop + N_fail)] × 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama satu tahun pada unit transmisi tercatat 48 operasi benar, 1 trip salah akibat VT fuse failure belum terblokir, dan 1 gagal trip lambat akibat CT jenuh. Nilai correctness = [48 / (48 + 1 + 1)] × 100% = 96,0%. Evaluasi akar masalah (RCA) segera difokuskan pada kedua kejadian tersebut. Latihan: Mengapa satu kejadian 'failure to trip' umumnya dinilai lebih berbahaya daripada satu kejadian 'overreach'?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyusunan audit regulasi grid nasional secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca ke prosedur pemeliharaan preventif dan troubleshooting di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup laporan kejadian gangguan sebagai 'petir biasa' tanpa mengecek alasan mengapa rele Zona 2 trip lebih cepat atau terlambat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pemeliharaan Preventif dan Troubleshooting Rele Jarak di Gardu Induk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan jadwal pemeliharaan berkala, pemeriksaan integritas suplai DC dan rangkaian sekunder, serta matriks pemecahan masalah gangguan umum rele jarak.</p>
  <details>
  <summary><h3>A. Jadwal Pemeliharaan Berkala dan Self-Supervision Rele Numerik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan fitur diagnostik mandiri (watchdog) rele numerik untuk mengoptimalkan siklus pemeliharaan berbasis kondisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele jarak numerik melakukan pemeriksaan mandiri berkelanjutan terhadap ADC, memori RAM/ROM, suplai daya internal, dan koil watchdog setiap detik. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Sinyal alarm 'Relay Fail' atau 'Watchdog' harus selalu dihubungkan ke RTU/SCADA agar gangguan perangkat keras terdeteksi sebelum terjadi hubung singkat sistem. (Sumber: IEC 60255-121:2014)</li>
    <li>Karena self-supervision mencakup lebih dari 90% komponen elektronik internal, interval pengujian injeksi sekunder menyeluruh dapat disesuaikan menjadi setiap 4–6 tahun dengan verifikasi visual/pengukuran tahunan. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Watchdog = kontak normal-closed/open pendeteksi kegagalan CPU internal rele; MTBF = Mean Time Between Failures.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus pemeliharaan tipikal: (1) bulanan/triwulanan: baca log alarm dan cek arus/tegangan beban online; (2) tahunan: inspeksi visual terminal, cek tegangan DC, dan uji trip fungsional saat padam; (3) 4–6 tahunan: uji injeksi sekunder menyeluruh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemeriksaan online rutin menunjukkan pembacaan arus sekunder fasa R = 0,42 A, S = 0,42 A, T = 0,41 A dan 3I_0 = 0,01 A (seimbang), serta tegangan DC baterai 112,4 V. Apabila suatu hari 3I_0 tiba-tiba naik menjadi 0,15 A padahal beban simetris, segera curigai sambungan CT longgar atau pentanahan ganda. Latihan: Mengapa kontak watchdog saja belum cukup mendeteksi kesalahan rasio CT atau koil trip PMT putus?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan komponen internal papan elektronik (board-level repair) rele.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan laporan komisioning Bab 17 dengan operasi siklus hidup aset gardu induk.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan alarm self-supervision aktif berminggu-minggu tanpa mengganti modul power supply atau baterai cadangan jam internal.</p>
  </details>
  <details>
  <summary><h3>B. Pemeriksaan Rangkaian Catu Daya DC dan Pengawasan Koil Trip (TCS)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keandalan tegangan suplai 110 VDC atau 220 VDC serta kesinambungan jalur trip menuju pemutus tenaga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian besar kegagalan operasi sistem proteksi pada saat kritis berasal dari putusnya jalur trip, tegangan DC turun di bawah batas minimum, atau kegagalan MCB DC. (Sumber: IEEE Std C37.113-2015, Klausul 7.6)</li>
    <li>Trip Circuit Supervision (TCS / ANSI 74) memantau kontinuitas koil trip PMT baik saat pemutus tenaga posisi tertutup (closed) maupun terbuka (open). (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Batas tegangan kerja normal suplai DC baterai gardu umumnya berada pada kisaran 85%–110% tegangan nominal (misal 93,5–121 V untuk sistem 110 VDC). (Sumber: IEC 60255-27:2013)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TCS = Trip Circuit Supervision (pemantau kontinuitas koil trip); V_DC = tegangan sistem baterai stasiun (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengukuran preventif: ukur (1) V_DC pada terminal rele saat beban diam, (2) V_DC saat uji trip aktual (pastikan tidak drop di bawah 85% nominal), (3) resistansi isolasi jalur DC terhadap tanah (> 10 MΩ untuk panel baru).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel rele jarak 110 VDC menunjukkan tegangan diam 111 V, tetapi saat tombol trip ditekan tegangan jatuh menjadi 78 V (70,9% nominal) sehingga koil trip gagal menarik kait PMT. Investigasi menemukan konektor sekering DC mengalami korosi dengan resistansi kontak 1,8 Ω pada arus trip 18 A. Latihan: Hitung jatuh tegangan pada resistansi kontak 1,8 Ω tersebut saat arus koil trip sebesar 18 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manajemen pemeliharaan baterai timbal-asam atau charger gardu induk.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 19A sebagai titik periksa paling rawan kegagalan tersembunyi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kontinuitas rangkaian trip hanya dengan multimeter tanpa melakukan uji trip fungsional nyata ke PMT saat jadwal pemadaman.</p>
  </details>
  <details>
  <summary><h3>C. Troubleshooting Polaritas CT/VT dan Kesalahan Sudut Fasa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiagnosis kesalahan pengawatan sekunder CT atau VT melalui pembacaan fasor beban online pada layar rele.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polaritas CT yang terbalik 180° membuat rele jarak melihat arah daya mengalir berlawanan dari kenyataan dan memicu kegagalan arah (misoperation) saat gangguan. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Urutan fasa tegangan atau arus yang tertukar (misalnya R-T-S bukan R-S-T) menghancurkan kebenaran pengukuran loop fasa-fasa serta menghasilkan nilai urutan negatif I_2 dan V_2 besar pada kondisi beban normal. (Sumber: IEEE Std C37.113-2015, Klausul 7.2)</li>
    <li>Verifikasi fasor beban (in-service load check) terhadap aliran daya MW dan MVAR SCADA menjadi uji konfirmasi wajib setiap kali panel baru dinyalakan. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>φ_load = sudut antara tegangan V_ph dan arus I_ph pada kondisi ekspor/impor beban aktif dan reaktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek cepat: (1) pastikan V_RS, V_ST, V_TR seimbang dengan selisih sudut 120° positif (R→S→T), (2) pastikan arus ekspor MW menghasilkan sudut φ berada di kuadran I/IV (−90° s.d. +90°), (3) pastikan rasio I_2/I_1 dan V_2/V_1 di bawah 5% saat beban seimbang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat SUTT 150 kV mengekspor 80 MW dan 20 MVAR (cos φ = 0,97 lag, φ ≈ +14°), layar rele justru menampilkan I_R tertinggal 194° dari V_R (daya terbaca −80 MW). Ini memastikan seluruh polaritas kabel S1/S2 CT terpasang terbalik atau setting arah CT dalam menu rele keliru. Latihan: Apa indikasi di layar rele apabila hanya satu kabel fasa S pada CT yang terbalik polaritasnya?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnosis sinyal sekunder di panel rele; tidak membahas pembongkaran fisik terminal CT di switchyard.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan verifikasi teori urutan fasa dan fasor Bab 2 dengan inspeksi awal pasca-komisioning.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan energisasi penuh saluran tanpa terlebih dahulu menjadwalkan pemeriksaan fasor beban (load check) saat arus beban minimal 5–10% nominal.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan Masalah Maloperasi Berulang (Intermittent False Trip)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun alur sistematis investigasi kasus trip tanpa gangguan yang sering terjadi secara sporadis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trip sporadis tanpa indikasi gangguan jaringan sering dipicu oleh isolasi kabel DC/biner yang menurun (DC ground fault), getaran mekanis kontak bantu, atau interferensi elektromagnetik (EMI) dari switchyard. (Sumber: IEC 60255-26:2013)</li>
    <li>Pengecekan log SOE (Sequence of Events) dan rekaman COMTRADE membantu membedakan antara sinyal pickup internal elemen 21 dan sinyal trip liar yang masuk dari input biner eksternal. (Sumber: IEEE Std C37.113-2015, Klausul 8.5)</li>
    <li>Penggunaan kabel berpelindung (shielded twisted pair) yang ditanahkan satu sisi serta pemisahan jalur kabel arus/tegangan dari kabel daya mengurangi kopling EMI. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SOE = Sequence of Events (rekaman urutan kejadian berstempel milidetik); EMI = Electromagnetic Interference.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah RCA sistematis: (1) periksa log SOE dan COMTRADE, (2) verifikasi apakah elemen 21 benar-benar start, (3) ukur tegangan/resistansi tanah sistem DC, (4) periksa kondisi fisik terminal dan getaran panel, (5) evaluasi riwayat perubahan setting terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bay 150 kV mengalami trip Zona 1 setiap kali pemisah (DS) bay tetangga dioperasikan. Pengecekan COMTRADE menunjukkan arus/tegangan sistem normal sempurna, tetapi kanal biner 'Direct Trip' menyala sesaat selama 8 ms. Ternyata kabel biner sepanjang 120 m berjalan tanpa shield berdampingan dengan kabel kontrol DS sehingga tegangan induksi memicu input optocoupler. Latihan: Sebutkan 2 cara perangkat keras atau setting untuk menyaring pulsa liar berdurasi singkat pada input biner.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit perangkat lunak SCADA di pusat pengatur beban.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis rekaman Bab 18 dengan tindakan pemeliharaan korektif permanen.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti unit rele jarak baru tanpa mengecek kemungkinan kebocoran tanah DC atau gangguan pada pengawatan eksternal panel.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Berkas Setting, Backup, dan Pembaruan Firmware</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan tata kelola keamanan dokumen setting dan prosedur pembaruan firmware agar perubahan tidak menimbulkan kegagalan baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap perubahan setting atau pembaruan firmware wajib melalui persetujuan manajemen perubahan (Management of Change / MoC) dan diikuti uji injeksi fungsional terbatas pada bagian yang terpengaruh. (Sumber: NERC PRC-005 / IEEE Std C37.113-2015)</li>
    <li>Salinan cadangan berkas setting lengkap (format asli perangkat lunak pabrikan beserta cetak PDF) disimpan di repositori terpusat dan terlabel versi serta tanggal aktif. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
    <li>Penggantian modul rele lama dengan unit cadangan (spare) mengharuskan pencocokan kompatibilitas kartu I/O, rasio CT input (1 A atau 5 A), serta rating tegangan catu daya DC. (Sumber: IEC 60255-121:2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MoC = Management of Change; Checksum/CRC = nilai hash verifikasi kesamaan berkas setting.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pembaruan: (1) backup setting lama, (2) unduh catatan rilis firmware, (3) pastikan kompatibilitas perangkat keras, (4) unggah firmware dan pulihkan setting, (5) jalankan uji shot Zona 1/2 dan verifikasi kontak I/O.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum menaikkan jangkauan Zona 2 dari 120% menjadi 135% akibat perubahan konfigurasi gardu baru, insinyur menyimpan berkas v1.4, membuat berkas v1.5 dengan catatan alasan teknis, lalu melakukan uji shot di batas 95% dan 105% Zona 2 baru setelah disetujui koordinator proteksi. Latihan: Apa risiko langsung apabila kartu input arus 1 A secara tidak sengaja dipasang di panel CT berasio sekunder 5 A?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar keamanan siber OT (IEC 62443) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan tata kelola yang baik sebelum pembaca menerapkan seluruh rumus ke studi kasus Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengedit parameter setting secara langsung di panel depan gardu tanpa memperbarui dokumen master dan arsip komputer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Perhitungan Setting Lengkap SUTT 150 kV dan SUTET 500 kV</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh prinsip perhitungan ke dalam dua studi kasus nyata lengkap dari data saluran primer hingga tabel setting sekunder siap uji.</p>
  <details>
  <summary><h3>A. Data Sistem dan Konversi Impedansi Primer-Sekunder SUTT 150 kV</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun basis perhitungan impedansi saluran, rasio CT/VT, dan faktor konversi untuk studi kasus SUTT 150 kV sirkuit ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Studi kasus SUTT 150 kV ini memodelkan saluran penghubung Gardu A ke Gardu B sepanjang 32 km dengan saluran lanjutan terpendek B–C sepanjang 18 km dan terpanjang B–D sepanjang 45 km. (Sumber: SPLN T5.002-1 / Praktik Standar Transmisi 150 kV Indonesia; Jurnal JITET Universitas Lampung; IEEE Std C37.113-2015)</li>
    <li>Data konduktor ACSR Hawk/Zebra memberikan parameter tipikal Z_1' = 0,08 + j0,40 Ω/km dan Z_0' = 0,24 + j1,20 Ω/km pada suhu operasi nominal. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Rasio CT ditetapkan 1.200/1 A dan rasio VT 150.000/110 V sehingga seluruh setting rele dihitung secara konsisten dalam ohm sekunder. (Sumber: IEC 60255-121:2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K_Z = faktor konversi primer ke sekunder = CTR / VTR; V_nom,ph-ph = 150 kV; L_AB = 32 km; L_BC = 18 km; L_BD = 45 km.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>CTR = 1.200 / 1 = 1.200; VTR = 150.000 / 110 = 1.363,64; K_Z = 1.200 / 1.363,64 = 0,8800. Impedansi primer AB: Z_1,AB = 32 × (0,08 + j0,40) = 2,56 + j12,80 Ω = 13,05∠78,69° Ω.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan K_Z = 0,8800, impedansi sekunder saluran AB adalah Z_1,AB(sec) = 0,88 × (2,56 + j12,80) = 2,25 + j11,26 Ω = 11,49∠78,69° Ω. Sedangkan Z_0,AB(pri) = 32 × (0,24 + j1,20) = 7,68 + j38,40 Ω sehingga faktor kompensasi tanah k_0 = (Z_0 − Z_1)/(3·Z_1) = (5,12 + j25,60) / (7,68 + j38,40) = 0,667∠0°. Latihan: Hitung Z_1,BC(sec) dan Z_1,BD(sec) untuk saluran lanjutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan impedansi per km seragam di sepanjang koridor udara tanpa segmen kabel tanah.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan metode Bab 2, Bab 3, dan Bab 14E ke satu studi kasus terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rasio VT 150/0,10 kV saat di lapangan terpasang 150/0,11 kV sehingga seluruh setting meleset 10%.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Zona 1, Zona 2, Zona 3, dan Batas Resistif SUTT 150 kV</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung lengkap seluruh jangkauan reaktif, waktu tunda, batas resistif quadrilateral, serta load blinder untuk Gardu A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona 1 disetel 80% dari Z_1,AB untuk menjamin selektivitas aman terhadap galat CT/VT serta efek transien CVT. (Sumber: IEEE Std C37.113-2015, Klausul 4.2; Keentel Engineering Ground Distance Protection Settings Guide)</li>
    <li>Zona 2 disetel menggunakan nilai maksimum yang aman antara 120% Z_1,AB dan 100% Z_1,AB + 50% Z_1,BC tanpa melampaui ujung Zona 1 saluran B–C. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
    <li>Zona 3 disetel mencakup 100% Z_1,AB + 120% Z_1,BD (saluran terpanjang berikutnya) sambil diverifikasi terhadap batas impedansi beban darurat saluran. (Sumber: NERC PRC-023-4 / IEEE Std C37.113-2015)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_BC,pri = 18 × (0,08 + j0,40) = 1,44 + j7,20 Ω (7,34 Ω); Z_BD,pri = 45 × (0,08 + j0,40) = 3,60 + j18,00 Ω (18,36 Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z1 = 0,80 × Z_AB = 10,44 Ω pri (9,19 Ω sec), t1 = 0 ms. Z2 = max(1,20 × 13,05; 13,05 + 0,50 × 7,34) = max(15,66; 16,72) = 16,72 Ω pri (14,71 Ω sec), t2 = 350 ms. Z3 = 13,05 + 1,20 × 18,36 = 35,08 Ω pri (30,87 Ω sec), t3 = 1.000 ms.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk beban darurat 1.000 A pada tegangan 0,85 × 150 = 127,5 kV, Z_load,min = 127.500 / (√3 × 1.000) = 73,61 Ω pri (64,78 Ω sec). Karena Zona 3 hanya 30,87 Ω sec, terdapat margin beban lebih dari 2× lipat. Batas resistif Load Blinder disetel aman 0,80 × 64,78 × cos(30°) = 44,9 Ω sec. Latihan: Evaluasi apakah Zona 2 sebesar 16,72 Ω pri melampaui batas Zona 1 saluran BC (0,80 × 7,34 = 5,87 Ω → total 18,92 Ω pri).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan kompensasi infeed gardu B maupun kopling mutual sirkuit kedua dalam perhitungan awal ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan langsung rumus Bab 6, Bab 7, Bab 8, dan Bab 16A dalam satu rangkaian kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi apakah Zona 2 melewati Zona 1 saluran pendek B–C sehingga berisiko melanggar koordinasi waktu.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Kopling Mutual dan Verifikasi Setting Quadrilateral SUTT 150 kV</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan parameter kompensasi mutual urutan nol serta batas resistif gangguan fasa-fasa dan fasa-tanah pada studi kasus 150 kV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk saluran ganda se-menara dengan Z_0m' = 0,16 + j0,70 Ω/km sepanjang 32 km, nilai impedansi mutual total Z_0m = 5,12 + j22,40 Ω (≈ 58% dari Z_0). (Sumber: IEEE Std C37.113-2015, Klausul 5.5)</li>
    <li>Batas resistif R_reach,ph-ph disetel mempertimbangkan resistansi busur Warrington minimum serta margin aman dari kurva beban, sedangkan R_reach,ph-g lebih lebar guna menangani resistansi menara. (Sumber: IEC 60255-121:2014)</li>
    <li>Setiap parameter R_reach dan X_reach diverifikasi dalam satuan ohm sekunder agar siap dimasukkan ke perangkat lunak konfigurasi rele. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_0m = Z_0m / (3 · Z_1); R_reach,1(ph-g) = batas resistif gangguan fasa-tanah Zona 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>k_0m = (5,12 + j22,40) / [3 × (2,56 + j12,80)] = 22,98∠77,1° / 39,16∠78,7° = 0,587∠−1,6°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di zona 1 (X1 = 9,01 Ω sec), tetapkan batas resistif fasa-fasa R1_ph = 4,5 Ω sec (50% X1) dan batas resistif fasa-tanah R1_g = 9,0 Ω sec (100% X1, setara 10,2 Ω primer untuk menangani busur + pijakan menara). Verifikasi terhadap beban: R_load,blinder = 44,9 Ω sec jauh lebih besar dari R1_g. Latihan: Tentukan nilai R2_g jika rasio R2_g / X2 ditetapkan 0,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kedua sirkuit terhubung pada bus yang sama di kedua ujung gardu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 13C–13D langsung ke angka setting panel SUTT 150 kV.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan R_reach terlalu kecil (misal 1 Ω sec) pada SUTT ber-pijakan menara tinggi sehingga gangguan tanah gagal masuk Zona 1.</p>
  </details>
  <details>
  <summary><h3>D. Data Sistem dan Konversi Impedansi Studi Kasus SUTET 500 kV</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun parameter saluran ekstra tinggi 500 kV sepanjang 120 km dengan konduktor bundle empat dan rasio CT/VT gardu induk EHV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran SUTET 500 kV umumnya memakai konduktor bundle empat (4×ACSR Dove/Gannet) sehingga resistansi dan reaktansi per km jauh lebih rendah dibandingkan SUTT 150 kV. (Sumber: IEEE Std C37.113-2015; Praktik Transmisi 500 kV)</li>
    <li>Parameter tipikal saluran 500 kV: Z_1' = 0,022 + j0,285 Ω/km (sudut θ_L ≈ 85,6°) dan Z_0' = 0,210 + j0,950 Ω/km (rasio Z_0/Z_1 ≈ 3,4). (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Rasio CT ditetapkan 2.000/1 A dan rasio VT/CVT 500.000/110 V sehingga faktor konversi impedansi K_Z = 2.000 / 4.545,45 = 0,4400. (Sumber: IEC 60255-121:2014)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L_EF = 120 km; V_nom = 500 kV; K_Z = 0,4400; θ_L = 85,59°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z_1,EF(pri) = 120 × (0,022 + j0,285) = 2,64 + j34,20 Ω = 34,30∠85,59° Ω. Z_1,EF(sec) = 0,44 × (2,64 + j34,20) = 1,16 + j15,05 Ω = 15,09∠85,59° Ω.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung faktor kompensasi tanah k_0 saluran 500 kV: Z_0,EF(pri) = 120 × (0,210 + j0,950) = 25,20 + j114,00 Ω. Maka k_0 = (22,56 + j79,80) / (7,92 + j102,60) = 82,93∠74,2° / 102,91∠85,6° = 0,806∠−11,4°. Sudut negatif ini cukup besar sehingga rele wajib mendukung k_0 kompleks (magnitude & angle). Latihan: Hitung kesalahan magnitudo jika sudut k_0 diabaikan dan dianggap 0°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pengaruh kapasitansi shunt saluran panjang (efek Ferranti / arus charging) pada perhitungan kompensasi gelombang berjalan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan perbedaan karakteristik sudut dan rasio Z_0/Z_1 antara SUTT 150 kV dan SUTET 500 kV.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka k_0 skalar nyata (misal 0,67 sudut 0°) pada saluran 500 kV yang selisih sudut Z_0 dan Z_1-nya melampaui 10 derajat.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan Zona 1–3, PSB, dan Load Blinder SUTET 500 kV</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung setting zona proteksi, blinder ayunan daya, dan batas beban maksimum saluran 500 kV termasuk pertimbangan CVT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan saluran panjang 120 km dan sumber kuat (SIR rendah), Zona 1 dapat disetel 80% Z_1,EF tanpa penalti redaman besar; namun evaluasi transien CVT tetap diverifikasi. (Sumber: IEEE Std C37.113-2015, Klausul 5.8)</li>
    <li>Karena kapasitas penyaluran SUTET 500 kV mencapai ribuan MVA, jarak impedansi beban darurat sangat dekat ke batas Zona 3 sehingga Load Blinder bersifat wajib. (Sumber: NERC PRC-023-4)</li>
    <li>Blinder luar dan dalam PSB disetel melingkupi Zona 3 tanpa menyentuh daerah beban normal maupun darurat. (Sumber: Ziegler, G., 2011, Numerical Distance Protection, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_emerg = 3.000 A pada V_min = 0,85 × 500 = 425 kV; Z_load,min = 425.000 / (√3 × 3.000) = 81,79 Ω pri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z1 = 0,80 × 15,09 = 12,07 Ω sec (t1 = 0 ms). Z2 = 1,25 × 15,09 = 18,86 Ω sec (t2 = 400 ms). Z3 = 1,80 × 15,09 = 27,16 Ω sec (t3 = 1.000 ms). Z_load,min(sec) = 0,44 × 81,79 = 35,99 Ω sec.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tegangan 0,85 p.u. dan sudut beban maksimum 30°, komponen resistif beban minimum adalah R_load = 35,99 × cos(30°) = 31,17 Ω sec. Agar tidak terjadi load encroachment, R_blinder ditetapkan 0,80 × 31,17 = 24,9 Ω sec. Blinder PSB luar ditempatkan di sekitar 23,5 Ω sec dan blinder dalam di 19,5 Ω sec dengan t_PSB = 20 ms. Latihan: Evaluasi apakah Zona 3 (27,16 Ω sec) aman bila tidak memakai Load Blinder.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyetelan saluran lanjutan diasumsikan 80% panjang saluran utama; verifikasi akhir memerlukan data topologi gardu tetangga aktual.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 6–8, Bab 14C, Bab 15, dan Bab 16A pada studi kasus tegangan ekstra tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas resistif load blinder yang lebih lebar daripada blinder PSB luar sehingga ayunan daya terblokir atau beban terpotong.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Tabel Setting Siap Uji dan Verifikasi Akhir Komisioning</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan setting final SUTT 150 kV dan SUTET 500 kV dalam format lembar kerja siap injeksi sekunder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dokumentasi setting final wajib menyertakan satuan eksplisit (ohm sekunder, ms, derajat) serta tanggal referensi studi hubung singkat. (Sumber: IEC 60255-121:2014)</li>
    <li>Perbandingan langsung parameter 150 kV vs 500 kV memperjelas peran faktor K_Z, sudut k_0 kompleks, dan keketatan batas load blinder pada sistem EHV. (Sumber: IEEE Std C37.113-2015)</li>
    <li>Sebelum masuk ke operasi normal, seluruh angka pada tabel ini diverifikasi satu per satu melalui uji ramp/shot Bab 17 dan load check Bab 19C. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setting sheet = lembar resmi parameter proteksi; Checklist uji = daftar verifikasi akurasi ±5% IEC 60255-121.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkuman verifikasi: (1) SUTT 150 kV: K_Z = 0,880, Z1 = 9,19 Ω (0 ms), Z2 = 14,71 Ω (350 ms), Z3 = 30,87 Ω (1.000 ms), k_0 = 0,667∠0°, R_blinder = 44,9 Ω; (2) SUTET 500 kV: K_Z = 0,440, Z1 = 12,07 Ω (0 ms), Z2 = 18,86 Ω (400 ms), Z3 = 27,16 Ω (1.000 ms), k_0 = 0,806∠−11,4°, R_blinder = 24,9 Ω.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguji injeksi sekunder di Gardu EHV 500 kV memasukkan Z1 = 12,07 Ω∠85,6° sebagai target ramp test; hasil yang dapat diterima berada di antara 11,47 Ω hingga 12,67 Ω (±5%). Latihan: Tentukan rentang lulus uji ramp ±5% untuk Zona 2 SUTT 150 kV (14,71 Ω sec) dan Zona 3 SUTET 500 kV (27,16 Ω sec).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti studi hubung singkat resmi utilitas; angka hanya berlaku untuk konfigurasi saluran referensi pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 20 bab Blueprint Rele Jarak dari teori dasar hingga lembar uji lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan tabel setting tanpa mencantumkan apakah angka tertera dalam ohm primer atau ohm sekunder.</p>
  </details>
</details>
