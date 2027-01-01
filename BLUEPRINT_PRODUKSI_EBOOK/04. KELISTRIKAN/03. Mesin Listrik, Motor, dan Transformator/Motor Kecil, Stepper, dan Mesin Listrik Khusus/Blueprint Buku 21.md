<h1>Mesin Listrik Khusus: Synchro dan Resolver</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Synchro (angle transmission); resolver (position feedback); synchro-resolver conversion; aplikasi radar dan CNC; akurasi tinggi. TIDAK membahas encoder rotary (dibahas di bidang 02 TEKNIK MESIN, rumpun Sensor dan Aktuator).</p>

<details>
<summary><h2>Bab 1: Fondasi Elektromagnetik dan Taksonomi Synchro–Resolver</h2></summary>
<p><strong>Catatan:</strong> Membahas konsep transformator kopling variabel, penamaan ukuran rangka mekanis, serta pemisahan tegas terhadap encoder rotary.</p>
  <details>
  <summary><h3>A. Prinsip Transformator Kopling Variabel pada Sudut Poros</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan modulasi amplitudo pembawa AC sebagai fungsi sudut poros mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bagaimana rotasi poros mengubah gandengan magnetik rotor–stator.</p>
  <h4>Poin bahasan</h4><p>Fluks bersama berubah sinusoidal terhadap sudut mekanis [S2]; eksitasi pembawa 50/60 Hz, 400 Hz, atau 2–20 kHz [S1]; keluaran selubung membawa informasi sudut [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>θ = sudut poros (deg); V_ref = eksitasi acuan (V); K = rasio transformasi; ω = 2πf_ex (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_out(t) = K·V_ref·sin(ωt)·f(θ). Tentukan f_ex, lalu ukur amplop puncak terhadap fasa referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk V_ref = 3,15 V p-p dan K = 0,50, puncak selubung keluaran resolver adalah 1,575 V p-p. Latihan: Hitung puncak selubung jika V_ref = 7,0 V RMS dan K = 0,455 (hasil: 3,185 V RMS).</p>
  <h4>Batas Cakupan</h4><p>Pengantar fisika dasar; belum membahas matriks rotasi 2R-2S maupun rangkaian Scott-T.</p>
  <h4>Keterkaitan</h4><p>Membuka landasan bagi Bab 2 (CX) dan Bab 6 (Resolver).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai tegangan RMS multimeter dengan magnitudo berfasa (0° atau 180°).</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Ukuran Rangka Standar (Size 08 hingga Size 37)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan penomoran diameter luar rangka silinder standar militer dan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi dimensi mekanis luar dari kode Size synchro/resolver.</p>
  <h4>Poin bahasan</h4><p>Diameter luar dalam inci dikalikan 10 lalu dibulatkan ke atas [S2]; bodi baja tahan karat dan bantalan presisi [S6]; kesesuaian dudukan flange servo [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Size = ceil(D_OD_inch × 10); D_OD = diameter luar bodi (inci atau mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur diameter luar rumah silinder; ubah mm ke inci (bagi 25,4); kalikan 10 dan bulatkan ke bilangan bulat atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diameter luar 1,062 inci (27 mm) menghasilkan kode Size 11; diameter 2,250 inci menghasilkan Size 23. Latihan: Tentukan kode Size untuk diameter luar 1,437 inci (hasil: Size 15).</p>
  <h4>Batas Cakupan</h4><p>Hanya konvensi penamaan bodi standar silinder; tipe pancake dibahas pada Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada pemilihan unit radar Size 23 di Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka Size merujuk pada panjang aksial motor bukan diameter luarnya.</p>
  </details>
  <details>
  <summary><h3>C. Keluarga Torque Synchro versus Control Synchro</h3></summary>
  <p><strong>Catatan:</strong> Membedakan transmisi torsi daya mekanis langsung terhadap transmisi sinyal kendali berimpedansi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih keluarga TX/TR atau CX/CT sesuai arsitektur beban.</p>
  <h4>Poin bahasan</h4><p>Torque Transmitter/Receiver (TX/TR) mengalirkan arus daya untuk memutar jarum/beban ringan [S2]; Control Transmitter/Transformer (CX/CT) mengumpankan sinyal galat ke penguat servo [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>TX/TR = keluarga torsi; CX/CT = keluarga kontrol; Z_CT jauh di atas Z_TR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah beban berupa penunjuk ringan (pilih TX–TR) atau servo berdaya tinggi via amplifier (pilih CX–CT).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem antena radar berinersia ratusan kg·m² wajib memakai CX–CT dengan motor penggerak servo, bukan TX–TR langsung. Latihan: Sebutkan 2 alasan impedansi tinggi menguntungkan rantai CX–CT.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada klasifikasi fungsional; analisis torsi TX–TR mendalam di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Memisahkan alur pembahasan Bab 2–4 (kontrol) dan Bab 5 (torsi).</p>
  <h4>Kesalahan umum</h4><p>Memasang TR untuk memutar beban berat hingga memicu selip kutub dan panas berlebih.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Tiga-Kawat Synchro versus Empat-Kawat Resolver</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan belitan stator Y 120° pada synchro terhadap belitan kuadratur 90° pada resolver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan format tegangan saluran S1–S2–S3 dan pasangan sinus–cosinus.</p>
  <h4>Poin bahasan</h4><p>Synchro memiliki 3 belitan stator terpisah 120° listrik [S2]; resolver memiliki 2 belitan stator ortogonal 90° [S2]; perbedaan kawat antarmuka menuntut konversi format [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>S1,S2,S3 = terminal stator synchro; SIN(S1–S3), COS(S2–S4) = terminal resolver.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah pin sinyal stator: 3 kabel (120°) adalah synchro; 4 kabel (dua pasangan 90°) adalah resolver.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada θ = 30°, resolver menghasilkan rasio sin/cos = 0,500/0,866 = 0,577, sedangkan synchro menghasilkan tegangan tiga-saluran bersudut 120°. Latihan: Hitung jumlah konduktor total termasuk eksitasi R1–R2 untuk tiap tipe (5 vs 6 kawat).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan topologi dasar; detail konversi Scott-T dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan RDC/SDC pada Bab 9 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyambung keluaran S1–S2–S3 synchro langsung ke input sinus/cosinus RDC tanpa konverter.</p>
  </details>
  <details>
  <summary><h3>E. Keandalan Lingkungan Ekstrem dan Rentang Suhu Operasi</h3></summary>
  <p><strong>Catatan:</strong> Menilai alasan synchro/resolver unggul pada lingkungan vibrasi, oli, dan suhu ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi kecocokan suhu dan MTBF tinggi perangkat elektromagnetik ini.</p>
  <h4>Poin bahasan</h4><p>Rentang operasi IC/resolver industri -40 °C hingga +125 °C [S1]; tanpa piringan kaca optik rentan kabut/debu [S3]; umur pakai tinggi pada sistem militer dan CNC [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF = Mean Time Between Failures (jam); T_op = suhu operasi kerja (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan rating suhu komponen, tingkat proteksi IP, dan profil getaran terhadap standar lingkungan instalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: AD2S1210 terspesifikasi penuh pada -40 °C s.d. +125 °C sehingga cocok dipasang dekat ruang mesin atau spindel CNC. Latihan: Hitung rentang span termal penuh dalam kelvin (hasil: 165 K).</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas konstruksi atau prinsip kerja encoder rotary (ranah Bidang 02, Sensor dan Aktuator).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pertimbangan aplikasi CNC pada Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan batas suhu tipe bersikat dengan batas suhu varian brushless yang lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Konvensi Polaritas Terminal dan Titik Nol Listrik (Electrical Zero)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan penamaan standar R1–R2 dan S1–S4 guna menjamin konsistensi arah putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kondisi electrical zero untuk kalibrasi awal pemasangan.</p>
  <h4>Poin bahasan</h4><p>Definisi standar titik nol listrik synchro/resolver [S6]; arah putar CCW dilihat dari sisi poros penggerak [S6]; hubungan sefasa R1–R2 dengan saluran S3–S2 [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>EZ = Electrical Zero (θ = 0°); R1,R2 = rotor eksitasi; V_S1-S3 = 0 pada EZ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan eksitasi rendah pada R1–R2, putar poros hingga V_S1-S3 minimum (nol), pastikan V_S3-S2 sefasa terhadap R1–R2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kalibrasi EZ synchro 26 V, tegangan residual S1–S3 turun di bawah 15 mV sementara S3–S2 terbaca 10,2 V sefasa. Latihan: Jelaskan gejala sudut jika S1 dan S3 tertukar (arah pembacaan terbalik).</p>
  <h4>Batas Cakupan</h4><p>Aturan polaritas umum; prosedur kalibrasi menyeluruh ada di Bab 7F.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang saat verifikasi koneksi DSC/DRC pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melakukan EZ hanya dengan mengamati tegangan nol tanpa mengecek fasa 0° vs 180° (bisa meleset 180°).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konstruksi dan Teori Synchro Control Transmitter (CX)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan fisika stator tiga-fasa Y, distribusi fluks rotor, tegangan saluran-ke-saluran, serta impedansi keluaran CX.</p>
  <details>
  <summary><h3>A. Geometri Rotor Kutub Menonjol dan Medan Magnet Bolak-Balik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bentuk inti rotor berbelitan tunggal yang menghasilkan fluks sinusoidal ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memodelkan fluks celah udara rotor terhadap sudut pengamatan stator.</p>
  <h4>Poin bahasan</h4><p>Rotor tipe dumbbell/salient-pole berbelitan tunggal [S2]; arus AC membangkitkan fluks stasioner beramplitudo sinus waktu [S2]; sikat-cincin geser atau transformator putar [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ(α,t) = Φ_m·sin(ωt)·cos(α - θ); Φ_m = fluks puncak (Wb); α = sudut titik stator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan arus eksitasi I_ex dan jumlah lilitan N_r ke persamaan GGL Faraday e = -N·dΦ/dt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus eksitasi 85 mA RMS pada 400 Hz dengan Φ_m = 0,42 mWb dan N_s = 120 lilit menghasilkan GGL stator proporsional terhadap cos(α - θ). Latihan: Jika frekuensi naik 2× pada fluks konstan, berapa kenaikan GGL induksi (hasil: 2×).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan saturasi inti besi dan harmonisa gigi-alur stator.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan saluran pada Subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Mengira rotor CX menghasilkan medan magnet putar tiga-fasa seperti motor induksi.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Tegangan Saluran-ke-Saluran S1–S3, S3–S2, dan S2–S1</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan aljabar tegangan antar-terminal stator CX sebagai fungsi sudut poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketiga tegangan line-to-line pada sembarang sudut poros.</p>
  <h4>Poin bahasan</h4><p>Kopling tiga belitan Y berjarak 120° [S2]; pengurangan fasor fasa-ke-netral menghasilkan tegangan saluran [S6]; faktor √3 tergabung dalam rasio K [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_S1-S3 = K·V_r·sin(θ); V_S3-S2 = K·V_r·sin(θ+120°); V_S2-S1 = K·V_r·sin(θ+240°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan θ, V_r, dan K; evaluasi tiga fungsi sinus bergeser 120°; periksa jumlah ketiga tegangan sama dengan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada θ = 30°, K = 0,455, V_r = 26 V RMS: V_S1-S3 = +5,915 V, V_S3-S2 = +5,915 V, V_S2-S1 = -11,830 V (jumlah = 0). Latihan: Hitung ketiga tegangan pada θ = 90° untuk K·V_r = 11,8 V (hasil: +11,8 V; -5,9 V; -5,9 V).</p>
  <h4>Batas Cakupan</h4><p>Kondisi tanpa beban (open-circuit) dan bentuk gelombang sinusoidal murni.</p>
  <h4>Keterkaitan</h4><p>Masukan langsung ke Control Transformer pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan fasa-ke-netral padahal tabel pengujian standar memakai line-to-line.</p>
  </details>
  <details>
  <summary><h3>C. Polaritas Fasa 0° dan 180° untuk Penentuan Kuadran</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tanda fasa tegangan saluran terhadap sinyal acuan rotor guna menentukan sudut unik 0–360°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan pasangan sudut simetris (mis. 30° vs 210°) melalui polaritas fasa.</p>
  <h4>Poin bahasan</h4><p>Tegangan saluran selalu sefasa (0°) atau berlawanan (180°) terhadap R1–R2 [S6]; pembacaan tiga tanda menentukan satu dari enam sektor 60° [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>sgn(V_ij) = +1 (0°/sefasa) atau -1 (180°/berlawanan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga tegangan saluran dengan R1–R2 pada osiloskop dual-channel; cocokkan kombinasi tanda dengan tabel sektor 60°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di θ = 150°, V_S1-S3 positif (+0,5), V_S3-S2 negatif (-1,0), V_S2-S1 positif (+0,5); pada θ = 330° semua tanda berbalik. Latihan: Tentukan sektor sudut jika V_S1-S3 negatif, V_S3-S2 positif, V_S2-S1 negatif (antara 240°–300°).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan pergeseran fasa intrinsik belitan (biasanya beberapa derajat).</p>
  <h4>Keterkaitan</h4><p>Penting bagi cara kerja demodulator sensitif fasa di Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menentukan sudut poros hanya dari nilai RMS multimeter tanpa acuan fasa.</p>
  </details>
  <details>
  <summary><h3>D. Impedansi Keluaran, Pergeseran Fasa, dan Efek Beban Paralel</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan impedansi seri belitan CX saat dihubungkan ke beberapa CT atau beban diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung penurunan tegangan dan pergeseran fasa akibat beban stator.</p>
  <h4>Poin bahasan</h4><p>Resistansi tembaga dan induktansi bocor stator membentuk Z_s [S6]; beban paralel menurunkan Z_total dan menaikkan arus [S6]; pergeseran fasa mengganggu titik nol [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Z_s = R_s + jωL_s; Δφ = arg(Z_L / (Z_s + Z_L)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan admitansi paralel beban CT; hitung pembagi tegangan kompleks Z_L/(Z_s+Z_L); ambil sudut pergeseran fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua CT masing-masing Z_CT = 400 + j1200 Ω diparalel (Z_L = 200 + j600 Ω) pada CX ber-Z_s = 12 + j28 Ω menghasilkan redaman tegangan ~4,8%. Latihan: Hitung arus total jika tegangan saluran 11,8 V RMS (hasil: ~18,7 mA).</p>
  <h4>Batas Cakupan</h4><p>Analisis rangkaian linier fasor pada satu frekuensi dasar (mis. 400 Hz).</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan penguat atau buffer pada Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Memparalelkan terlalu banyak penerima hingga melebihi rating arus belitan stator CX.</p>
  </details>
  <details>
  <summary><h3>E. Toleransi Rasio Transformasi dan Ketidakseimbangan Magnitudo</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh ketidaksetaraan jumlah lilitan atau celah udara stator terhadap kesalahan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memprediksi besar galat sudut puncak dari persentase selisih tegangan fasa.</p>
  <h4>Poin bahasan</h4><p>Deviasi amplitudo antar-saluran memicu kesalahan harmonisa orde dua [S6]; toleransi tipikal komponen presisi ±0,1% hingga ±0,5% [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Δθ_err ≈ (ΔV / V) · sin(2θ) / 2 (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur puncak maksimum tiap pasangan saluran saat diputar 360°; hitung selisih relatif ΔV/V; konversi galat radian ke menit busur (×3437,75).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketidakseimbangan magnitudo 0,2% (0,002) memicu kesalahan sudut puncak 0,001 rad = 3,44 menit busur pada sudut 45°/135°. Latihan: Berapa toleransi ΔV/V maksimum agar galat tetap di bawah 1 menit busur (hasil: ~0,058%).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan galat kecil orde pertama; faktor ortogonalitas diuraikan di Bab 7B.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pengujian akurasi bangku di Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan uji akurasi di titik 0° menjamin ketepatan rasio di kuadran tengah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Synchro Control Transformer (CT) dan Rantai Kontrol Servo</h2></summary>
<p><strong>Catatan:</strong> Menguraikan penggunaan CT sebagai sensor galat nol pada loop tertutup posisi sudut serta analisis komponen tegangan residu.</p>
  <details>
  <summary><h3>A. Orientasi Rotor Silinder 90° dan Kondisi Nol Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa konstruksi rotor CT berbentuk silinder bulat tergeser 90° terhadap sumbu TR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merumuskan tegangan galat keluaran rotor CT terhadap selisih sudut CX–CT.</p>
  <h4>Poin bahasan</h4><p>Stator CT menerima fluks sudut θ_CX [S2]; rotor silinder menjaga impedansi seragam terhadap posisi [S2]; keluaran nol terjadi tepat saat θ_CT = θ_CX [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_out(CT) = K_CT·V_m·sin(θ_CX - θ_CT)·sin(ωt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan selisih sudut Δθ = θ_CX - θ_CT ke rumus sinus; untuk sudut kecil gunakan pendekatan linear sin(Δθ) ≈ Δθ (rad).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk K_CT·V_m = 22,5 V RMS dan kesalahan penyelarasan Δθ = 0,5°, tegangan galat rotor sebesar 22,5·sin(0,5°) = 0,196 V RMS. Latihan: Tentukan sudut Δθ saat V_out terbaca 1,18 V RMS untuk V_max = 11,8 V RMS (hasil: 5,74°).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tidak ada beban arus berlebih pada terminal rotor R1–R2.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke rangkaian servo loop tertutup pada Subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Memasang rotor CT tanpa offset 90° sehingga sistem mengunci tegak lurus dari target.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Blok Rantai Kontrol CX–CT dan Loop Servo</h3></summary>
  <p><strong>Catatan:</strong> Menyusun arsitektur umpan balik analog mulai dari perintah sudut CX hingga motor koreksi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melacak arah sinyal galat, penguatan amplifier, dan polaritas torsi koreksi.</p>
  <h4>Poin bahasan</h4><p>CX sebagai referensi perintah [S2]; CT mendeteksi selisih posisi poros beban [S2]; demodulator mengubah sinyal AC galat menjadi DC bertanda untuk motor [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>e(t) = θ_cmd - θ_act; V_drive = G_amp · G_v · e(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gradien tegangan CT; kalikan penguatan penguat servo; pastikan tanda fasa menghasilkan umpan balik negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gradien 0,393 V/deg dikali gain penguat 40 V/V memberi 3,93 V kendali motor pada deviasi 0,25°. Latihan: Hitung torsi motor jika konstanta motor K_t = 0,8 N·m/V pada arus proporsional 3,93 V.</p>
  <h4>Batas Cakupan</h4><p>Analisis statik dan gain proporsional dasar; kompensasi PID tidak diperluas di sini.</p>
  <h4>Keterkaitan</h4><p>Konsep pendeteksi nol dipakai ulang pada RDC tracking Tipe-II di Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi fasa amplifier sehingga terjadi umpan balik positif (poros lari kencang).</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi Tegangan Residu (Null Voltage)</h3></summary>
  <p><strong>Catatan:</strong> Membedah tiga komponen penyebab keluaran CT tidak pernah tepat nol volt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memisahkan komponen kuadratur fundamental, harmonisa ganjil, dan derau.</p>
  <h4>Poin bahasan</h4><p>Fundamental kuadratur bergeser 90° dari referensi [S2]; harmonisa ke-3 dan ke-5 akibat nonlinieritas inti besi [S2]; derau elektromagnetik sekitar [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>V_null = sqrt(V_quad^2 + V_harm^2 + V_noise^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tegangan total di titik nol dengan RMS meter, lalu amati bentuk gelombang di osiloskop untuk memilah harmonisa dan kuadratur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Komponen kuadratur 18 mV RMS dan harmonisa ke-3 sebesar 24 mV RMS menghasilkan tegangan residu total √(18²+24²) = 30 mV RMS. Latihan: Jika derau acak 10 mV ditambahkan, hitung V_null baru (hasil: 31,6 mV RMS).</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan sumber internal CT dan nonlinieritas magnetik inti.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh pada batas resolusi servo dan pemilihan penapis demodulator.</p>
  <h4>Kesalahan umum</h4><p>Memutar poros CT mencari nol yang lebih rendah padahal sinyal sisa adalah harmonisa ketiga.</p>
  </details>
  <details>
  <summary><h3>D. Gradien Tegangan Galat (Voltage Gradient) dan Sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besar perubahan volt per derajat atau menit busur di sekitar titik nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung sensitivitas minimum sistem terhadap lantai derau penguat.</p>
  <h4>Poin bahasan</h4><p>Turunan fungsi sinus di sekitar nol mendekati konstanta linear V_max·π/180 [S6]; satuan umum mV/arcmin atau V/deg [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>G_v = (π / 180) · V_max (V RMS/deg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi tegangan maksimum keluaran rotor (saat deviasi 90°) dengan 57,296 rad-to-deg untuk memperoleh gradien per derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk V_max = 11,8 V RMS, gradien sekitar nol adalah 0,206 V/deg atau 3,43 mV/menit busur. Latihan: Hitung gradien dalam mV/arcmin jika V_max = 22,5 V RMS (hasil: 6,54 mV/arcmin).</p>
  <h4>Batas Cakupan</h4><p>Berlaku akurat untuk deviasi sudut kecil di bawah ±15°.</p>
  <h4>Keterkaitan</h4><p>Menentukan spesifikasi SNR penguat pada aplikasi radar Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai CT bertegangan rendah tanpa mengecek apakah sinyal 1 menit busur tenggelam dalam derau.</p>
  </details>
  <details>
  <summary><h3>E. Impedansi Beban Masukan Penguat dan Pergeseran Fasa Rotor</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi aturan pemilihan impedansi masukan penguat servo agar akurasi sudut terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi rasio Z_load terhadap impedansi keluaran rotor CT.</p>
  <h4>Poin bahasan</h4><p>Arus beban berlebih pada rotor menimbulkan reaksi jangkar dan pergeseran sudut nol [S6]; aturan umum Z_load minimal 10× impedansi rotor [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Ratio = |Z_load| / |Z_rotor_CT| minimal 10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek datasheet Z_rotor pada frekuensi kerja; rancang impedansi input op-amp/penguat minimal 10 kali lebih besar; pantau efek kapasitansi kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rotor CT berimpedansi 4 kΩ pada 400 Hz membutuhkan penguat servo berimpedansi masukan minimal 40–50 kΩ agar galat fasa kecil. Latihan: Hitung persentase penurunan tegangan jika Z_load hanya 4 kΩ (hasil: 50% — tidak layak!).</p>
  <h4>Batas Cakupan</h4><p>Membatasi analisis pada tahap depan masukan penguat analog linear.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan topologi penguat instrumentasi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang pembagi resistor bernilai terlalu rendah langsung di terminal R1–R2 CT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Synchro Differential (CDX/TDX) dan Operasi Penjumlahan Sudut</h2></summary>
<p><strong>Catatan:</strong> Membahas unit stator 3-fasa dan rotor 3-fasa untuk mengkompensasi perbedaan dua sudut secara analog langsung.</p>
  <details>
  <summary><h3>A. Konstruksi Stator–Rotor Tiga-Fasa Hubung-Y pada CDX</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kesamaan geometri tiga belitan stator dan rotor pada Control Differential Transmitter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memodelkan hubungan sudut masukan, sudut poros CDX, dan sudut keluaran.</p>
  <h4>Poin bahasan</h4><p>Stator 3-fasa Y menerima sinyal dari CX [S6]; rotor 3-fasa Y memutar sumbu medan secara mekanis [S6]; sudut keluaran merupakan selisih θ_CX - θ_CDX [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_out = θ_CX - θ_CDX (koneksi standar S1–S1, S2–S2, S3–S3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang CX pada stator CDX, hubungkan rotor CDX ke stator CT, lalu uji pergeseran nol dengan memutar kedua poros secara bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila CX berada di 125° dan poros CDX diputar ke 40°, sinyal keluaran rotor CDX merepresentasikan sudut 85° menuju CT. Latihan: Jika CX = 350° dan CDX = 30°, berapa sudut keluaran (hasil: 320°).</p>
  <h4>Batas Cakupan</h4><p>Asumsi belitan seimbang sempurna tanpa beban tambahan di sisi keluaran.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan rantai CX–CT dari Bab 3 menjadi tiga perangkat.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa penambahan CDX meningkatkan arus magnetisasi yang harus ditanggung CX.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Penjumlahan Sudut via Pembalikan Pasangan Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pengubahan fungsi pengurangan menjadi penjumlahan aljabar θ_1 + θ_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menukar terminal S1–S3 dan R1–R3 secara benar tanpa kesalahan polaritas.</p>
  <h4>Poin bahasan</h4><p>Membalik dua fasa stator membalik arah putaran medan [S6]; membalik dua fasa rotor membalik referensi bacaan [S6]; kombinasi menghasilkan penjumlahan sudut [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_out = θ_CX + θ_CDX (tukar S1↔S3 dan R1↔R3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tukar kawat S1 dengan S3 di sisi stator CDX dan R1 dengan R3 di sisi rotor CDX; verifikasi tanda sudut pada 45° dan 90°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sudut target 37° ditambah koreksi roll kapal 12° melalui CDX terbalik menghasilkan sudut elevasi terkoreksi 49°. Latihan: Hitung keluaran jika target 280° dan koreksi roll +95° dalam modulo 360° (hasil: 15°).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada koneksi 3-kawat standar hubung-Y tanpa kabel netral.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada sistem stabilisasi antena kapal di Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Hanya membalik terminal rotor tanpa membalik pasangan stator yang sesuai.</p>
  </details>
  <details>
  <summary><h3>C. Redaman Tegangan Kaskade pada Rantai CX–CDX–CT</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan rasio transformasi gabungan akibat rugi seri tiga tahap magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memprediksi level tegangan efektif aktual di terminal CT.</p>
  <h4>Poin bahasan</h4><p>Setiap tahap transformator memperkenalkan drop tegangan resistif dan bocor fluks [S6]; nilai K_CDX tipikal sekitar 0,90 hingga 0,95 [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>K_total = K_CX · K_CDX · K_CT; V_CT = K_total · V_ref.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan seluruh rasio transformasi datasheet; bandingkan V_CT akhir dengan ambang sensitivitas penguat servo.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan V_ref = 26 V, K_CX = 0,455, dan K_CDX = 0,92, tegangan saluran maksimum masuk CT turun menjadi 10,88 V RMS (bukan 11,83 V). Latihan: Hitung rugi persentase tegangan akibat unit CDX tersebut (hasil: 8%).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan skalar amplitudo untuk beban CT berimpedansi tinggi.</p>
  <h4>Keterkaitan</h4><p>Memperjelas margin SNR saat menambahkan unit diferensial pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyangka CDX bersifat ideal (rasio 1,00) sehingga skala servo menjadi lebih lemah.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Kapasitor Tuning untuk Perbaikan Faktor Daya</h3></summary>
  <p><strong>Catatan:</strong> Merancang kapasitor paralel stator guna menyeimbangkan reaktansi induktif unit diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung nilai kapasitor kompensasi agar arus eksitasi sumber minimal.</p>
  <h4>Poin bahasan</h4><p>Belitan CDX bersifat sangat induktif sehingga menarik arus reaktif tinggi [S6]; kapasitor paralel menurunkan arus total yang ditarik dari CX [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>C_comp = L / (R^2 + (2πf·L)^2) (farad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur R dan L per fasa pada frekuensi kerja f; hitung C_comp resonansi; pilih kapasitor film AC bertegangan rating aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk R = 18 Ω dan L = 120 mH pada 400 Hz (ωL = 301,6 Ω), nilai C_comp ≈ 1,29 µF menekan arus reaktif secara drastis. Latihan: Hitung impedansi ωL pada 60 Hz untuk L yang sama (hasil: 45,2 Ω).</p>
  <h4>Batas Cakupan</h4><p>Hanya tuning pada satu frekuensi fundamental tetap; bukan untuk frekuensi variabel.</p>
  <h4>Keterkaitan</h4><p>Meringankan batas arus pemancar CX pada Subbab 2D.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor elektrolit terpolarisasi pada rangkaian sinyal AC bolak-balik.</p>
  </details>
  <details>
  <summary><h3>E. Studi Penerapan: Koreksi Haluan Kompas pada Radar Kapal</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan penggunaan CDX untuk mengubah sudut sasaran relatif menjadi azimuth sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merangkai aliran sudut dari girokompas dan antena ke indikator arah sejati.</p>
  <h4>Poin bahasan</h4><p>Antena memutar CX relatif terhadap sumbu kapal [S6]; girokompas menggerakkan CDX sesuai heading kapal [S6]; CT/SDC membaca sudut sejati terhadap utara [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_true = (θ_rel + θ_heading) mod 360°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan arah nol haluan kapal ke utara; putar heading +13°; verifikasi pergeseran jarum indikator sejati tanpa mengubah sudut sasaran relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sasaran pada 062° relatif saat kapal menghadap 015° menghasilkan azimuth sejati 077°; bila kapal berbelok ke 028°, nilai menjadi 090°. Latihan: Hitung θ_rel jika θ_true = 010° dan haluan kapal 340° (hasil: 030°).</p>
  <h4>Batas Cakupan</h4><p>Sistem analog klasik; pembanding konversi digital dibahas pada Bab 13C.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori CDX menuju arsitektur radar penuh pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan konvensi arah putar searah jarum jam kompas dengan CCW matematis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Arsitektur Torque Synchro (TX, TR, TDX) dan Dinamika Torsi</h2></summary>
<p><strong>Catatan:</strong> Mengupas sistem pemindahan torsi langsung antar-poros untuk indikator analog dan dial penunjuk jarak jauh.</p>
  <details>
  <summary><h3>A. Mekanisme Torsi Penyelarasan Elektromagnetik TX–TR</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan gaya magnetik yang menyelaraskan sudut rotor penerima agar mengikuti pemancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung besar torsi pemulih berdasarkan selisih sudut poros δ.</p>
  <h4>Poin bahasan</h4><p>Arus sirkulasi mengalir di kabel stator saat θ_TX ≠ θ_TR [S2]; interaksi arus stator dan fluks rotor membangkitkan torsi [S2]; arah torsi memperkecil δ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>T(δ) = T_g · sin(θ_TX - θ_TR); T_g = gradien torsi puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari nilai gradien torsi dari datasheet (oz-in/deg atau mN·m/deg); kalikan sin(δ) untuk deviasi besar atau δ untuk sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan gradien 0,045 oz-in/deg dan deviasi 10°, torsi pemulih mencapai 0,45 oz-in (≈ 3,18 mN·m). Latihan: Hitung torsi pada deviasi 5° untuk gradien yang sama (hasil: 0,225 oz-in).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk penunjuk inersia ringan; bukan penggerak beban mekanis besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontras terhadap rantai kontrol CX–CT di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan TX dapat mendorong banyak beban berat tanpa kenaikan arus stator tajam.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Peredam Inersia (Inertial Damper) pada Torque Receiver</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen roda gila terkopling gesek/fluida yang mencegah osilasi berkepanjangan pada TR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami perbedaan respons transien unit TR berperedam vs unit TX polos.</p>
  <h4>Poin bahasan</h4><p>Persamaan osilator mekanis orde dua pada rotor TR [S2]; roda gila internal menyerap energi kinetik saat terjadi langkah mendadak [S2]; mencegah fenomena spin-away [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>J·θ̈ + c·θ̇ + K_t·sin(δ) = 0; ζ = c / (2·sqrt(J·K_t)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kode model fisik TR (berperedam) vs TX (tanpa peredam); amati overshoot dan settling time terhadap langkah sudut 30°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peningkatan rasio redaman ζ dari 0,15 menjadi 0,65 menurunkan overshoot langkah 30° dari di atas 45% menjadi di bawah 7%. Latihan: Jelaskan gejala jarum indikator bila unit TX keliru dipasang di tempat TR (osilasi lama).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada peredam mekanis internal; redaman listrik servo ada di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan batas akurasi dinamis pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi fisik TX dan TR sehingga penunjuk bergetar atau terus berputar.</p>
  </details>
  <details>
  <summary><h3>C. Koneksi Paralel Multi-Penerima dan Beban Daya TX</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penurunan akurasi serta peningkatan arus saat satu TX memasok beberapa TR sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung kapasitas arus maksimum agar pemancar tidak mengalami panas berlebih.</p>
  <h4>Poin bahasan</h4><p>Arus total TX adalah jumlah arus eksitasi ditambah seluruh arus beban TR paralel [S6]; semakin banyak penerima, drop impedansi saluran meningkat [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>I_TX_total = I_ex + N · I_load_TR maksimal I_rating_TX.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus masing-masing TR pada sudut deviasi maksimum; jumlahkan N unit; sisakan margin keamanan termal minimal 20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang 3 unit TR paralel pada 1 TX menaikkan kesalahan posisi statik rata-rata dari ±0,5° menjadi ±1,2° akibat penurunan tegangan saluran. Latihan: Jika I_rating = 0,8 A, I_ex = 0,2 A, dan I_load = 0,15 A per TR, berapa batas N maksimum (hasil: 4 unit).</p>
  <h4>Batas Cakupan</h4><p>Asumsi panjang kabel antar-penerima relatif sama dan seimbang.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan keunggulan impedansi tinggi rantai CX–CT di Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan indikator cabang baru tanpa memeriksa kapasitas VA pemancar induk.</p>
  </details>
  <details>
  <summary><h3>D. Gesekan Bantalan Statik dan Perhitungan Deadband Sudut</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi ketidakpastian posisi diam akibat gesekan poros terhadap gradien torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung sudut minimum sebelum rotor mulai bergerak mengatasi gesekan.</p>
  <h4>Poin bahasan</h4><p>Bantalan presisi tetap memiliki torsi gesek statik T_f [S6]; posisi berhenti berada dalam rentang deadband ±Δθ ketika torsi listrik tidak melampaui T_f [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Δθ_deadband = T_friction / K_t (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi torsi gesek statik maksimum poros (beban + jarum) dengan gradien torsi per derajat dari datasheet TR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gesekan bantalan 0,02 oz-in pada TR bergradien 0,04 oz-in/deg menghasilkan deadband ketidakpastian posisi ±0,5°. Latihan: Hitung deadband bila gesekan meningkat jadi 0,06 oz-in akibat pelumas mengering (hasil: ±1,5°).</p>
  <h4>Batas Cakupan</h4><p>Kondisi operasi diam pada suhu ruang normal.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari pemeriksaan kerusakan mekanis di Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Mengira penyimpangan jarum ±1° selalu bersumber dari belitan stator yang rusak.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Arus Lebih dan Kondisi Rotor Terkunci (Locked-Rotor)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pengamanan termal dan sekering saat poros TR terhalang mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memprediksi arus gangguan locked-rotor untuk pemilihan sekering pelindung.</p>
  <h4>Poin bahasan</h4><p>Saat δ = 180° atau rotor ditahan paksa, arus stator melonjak berkali-kali lipat [S6]; pemanasan I²R dapat merusak email kelas isolasi belitan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>I_lock ≈ V_ref / |Z_short|; P_loss = I_lock^2 · R_winding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur impedansi rotor terkunci atau baca arus locked-rotor datasheet; pilih sekering slow-blow tepat di atas arus puncak normal transien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus normal 120 mA yang melonjak menjadi 650 mA selama lebih dari 60 s menaikkan disipasi panas hampir 29× lipat melampaui batas isolasi Kelas B (130 °C). Latihan: Hitung rasio daya panas (650/120)² (hasil: 29,3×).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada proteksi tingkat perangkat; standar keselamatan 115 V ada di Bab 17B.</p>
  <h4>Keterkaitan</h4><p>Terkait prosedur uji isolasi megger tegangan aman pada Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Memutar dan menahan poros TR dengan tangan saat daya 115 V AC masih aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konstruksi dan Model Matematis Resolver Kuadratur</h2></summary>
<p><strong>Catatan:</strong> Menguraikan variasi belitan resolver (1R-2S, 2R-2S), desain brushless, multispeed, serta topologi pancake.</p>
  <details>
  <summary><h3>A. Konfigurasi Rotor Tunggal / Stator Kuadratur (1R-2S)</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan bentuk resolver paling umum untuk umpan balik posisi sudut absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merumuskan pasangan tegangan sinus dan cosinus dari eksitasi rotor.</p>
  <h4>Poin bahasan</h4><p>Dua belitan stator dipasang tegak lurus 90° ruang [S2]; tegangan puncak selubung mengikuti sin(θ) dan cos(θ) [S2]; vektor resultan konstan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_sin = K·V_r·sin(θ)·sin(ωt); V_cos = K·V_r·cos(θ)·sin(ωt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi identitas sqrt(V_sin² + V_cos²) = K·V_r konstan untuk seluruh sudut putar 0–360°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada θ = 60°, K = 0,5, V_r = 4 V RMS, diperoleh V_sin = 1,732 V RMS dan V_cos = 1,000 V RMS; resultan = 2,000 V RMS. Latihan: Hitung V_sin dan V_cos pada θ = 225° (hasil: -1,414 V dan -1,414 V RMS).</p>
  <h4>Batas Cakupan</h4><p>Model ideal tanpa pergeseran fasa belitan dan tanpa ketidakseimbangan amplitudo.</p>
  <h4>Keterkaitan</h4><p>Input standar untuk konverter AD2S1210 pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan keluaran sinus/cosinus bergeser fasa waktu 90° (sebenarnya sefasa waktu, beda magnitudo ruang).</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Dua Rotor / Dua Stator (2R-2S) dan Matriks Rotasi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan transformasi koordinat kartesius ke polar menggunakan resolver komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan matriks rotasi 2×2 untuk pemecahan vektor analog.</p>
  <h4>Poin bahasan</h4><p>Pasangan belitan orthogonal pada rotor maupun stator [S6]; digunakan sebagai resolver pemecah vektor (atan(X/Y)) dan magnitudo [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>[V_S1; V_S2] = K·[[cos θ, -sin θ], [sin θ, cos θ]]·[V_R1; V_R2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan tegangan komponen X dan Y ke masukan rotor; putar hingga satu keluaran stator bernilai nol; baca sudut θ dan magnitudo R pada keluaran lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Masukan X = 3,0 V dan Y = 4,0 V menghasilkan titik nol pada θ = arctan(3/4) = 36,87° dengan magnitudo vektor R = 5,0 V. Latihan: Hitung θ dan R jika X = 5,0 V dan Y = 12,0 V (hasil: 22,62° dan 13,0 V).</p>
  <h4>Batas Cakupan</h4><p>Belitan tak terpakai wajib diterminasi sesuai panduan pabrik agar tidak menimbulkan kopling liar.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi konversi format analog dan sejarah komputasi radar.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan belitan rotor kedua mengambang (floating) alih-alih dihubung-singkat melalui resistor kompensasi.</p>
  </details>
  <details>
  <summary><h3>C. Desain Resolver Brushless dengan Transformator Putar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan mekanisme transfer daya magnetik tanpa sikat terhadap model bersikat konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi kompromi daya, pergeseran fasa, dan umur pakai tipe brushless.</p>
  <h4>Poin bahasan</h4><p>Transformator putar (rotary transformer) konsentris dipasang satu poros [S6]; tidak ada kontak mekanis sehingga bebas debu karbon [S6]; konsumsi daya dan phase shift sedikit lebih besar [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>V_rotor_eff = K_RT · V_ex · exp(j·φ_RT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan rasio dan pergeseran fasa transformator putar ke model parameter saat mensimulasikan beban driver eksitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Unit brushless lazim menunjukkan pergeseran fasa 8°–15° dibanding ~2°–4° pada model bersikat, yang harus diakomodasi RDC. Latihan: Sebutkan 2 alasan tipe brushless wajib dipakai di spindel CNC kecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada topologi induktif; tidak membahas slip-ring optik atau kapasitif.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan resolver CNC pada Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Memakai konfigurasi kompensasi fasa unit bersikat untuk pengganti brushless tanpa penyesuaian.</p>
  </details>
  <details>
  <summary><h3>D. Resolver Multispeed (N-Speed) untuk Akurasi Sub-Arcmin</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan desain kutub jamak (8×, 16×, 32×) guna meningkatkan presisi sudut mekanis poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung peningkatan akurasi dan batas resolusi pada resolver N-speed.</p>
  <h4>Poin bahasan</h4><p>Satu putaran mekanis menghasilkan N siklus penuh listrik sinus/cosinus [S6]; kesalahan mekanis terbagi oleh faktor N [S6]; memerlukan saluran 1-speed kasar untuk referensi sektor [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_elec = N · θ_mech; σ_mech = σ_elec / N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi kesalahan listrik maksimum datasheet dengan faktor kecepatan N untuk memperoleh kesalahan mekanis sejati poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resolver 16-speed dengan kesalahan listrik ±16 menit busur hanya menimbulkan kesalahan mekanis ±1 menit busur pada poros. Latihan: Berapa faktor N yang dibutuhkan agar galat listrik 18' turun menjadi 0,5' mekanis (hasil: 36-speed).</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup algoritma penggabungan coarse–fine (dibahas di Bab 13B).</p>
  <h4>Keterkaitan</h4><p>Sangat cocok untuk meja putar indeks presisi dan radar elevasi.</p>
  <h4>Kesalahan umum</h4><p>Memasang resolver multispeed tanpa sensor kasar sehingga posisi awal saat dinyalakan menjadi ambigu.</p>
  </details>
  <details>
  <summary><h3>E. Geometri Pancake (Frameless) untuk Integrasi Poros Berlubang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan bentuk cincin tipis berlubang tengah besar tanpa bodi penutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai aspek pemasangan mekanis dan konsentrisitas celah udara tipe pancake.</p>
  <h4>Poin bahasan</h4><p>Rasio diameter dalam terhadap luar berkisar 0,55–0,80 [S6]; lubang poros memungkinkan jalur kabel RF atau cairan pendingin melintas [S6]; sensitif terhadap ketidaklurusan perakitan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Gap_tol ≈ ±0,02 mm; Rasio D_in/D_out ∈ [0,55, 0,80].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan toleransi runout poros mekanis dan kesesuaian konsentrisitas housing sebelum mengencangkan baut penjepit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resolver pancake berlubang tengah 75 mm di pedestal radar memberi ruang aman bagi bundel kabel daya dan pandu gelombang RF. Latihan: Hitung keliling celah udara rata-rata jika D_mean = 100 mm (hasil: 314,16 mm).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batasan integrasi kelistrikan–mekanis; gambar manufaktur CNC di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kesalahan eksentrisitas pada Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut klem secara tak merata sehingga celah udara menyempit di satu sisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Parameter Akurasi, Sumber Galat, dan Kalibrasi Mekanis</h2></summary>
<p><strong>Catatan:</strong> Menganalisis seluruh kontribusi kesalahan sudut serta metode kalibrasi mekanis dan koreksi digital LUT.</p>
  <details>
  <summary><h3>A. Galat Rasio Transformasi dan Ketidakseimbangan Amplitudo</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kurva galat periodik orde dua akibat perbedaan penguatan kanal sinus dan cosinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung galat puncak sudut dari rasio ketidakseimbangan sinyal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan rasio K_sin vs K_cos menimbulkan galat periodik sin(2θ) [S6]; dapat bersumber dari belitan, kabel, atau gain penguat analog [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>e_amp(θ) = (ΔA / 2) · sin(2θ) (radian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Putar poros perlahan; catat puncak V_sin_max dan V_cos_max; hitung ΔA = (V_sin_max - V_cos_max) / V_rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketidakseimbangan amplitudo 0,5% (0,005) menciptakan kesalahan sudut puncak 0,0025 rad = 8,6 menit busur. Latihan: Berapa batas ΔA maksimum untuk menjaga galat amplitudo di bawah 2 menit busur (hasil: ~0,116%).</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan perbedaan amplitudo murni tanpa komponen pergeseran fasa.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter penting uji Lissajous pada Bab 15E.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengkompensasi galat rasio hanya dengan memutar offset nol mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Galat Ortogonalitas Belitan Stator (Quadrature Error)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan penyimpangan sudut ruang fisik belitan dari 90,00° ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memprediksi pengaruh kesalahan kemiringan alur stator terhadap pola galat.</p>
  <h4>Poin bahasan</h4><p>Kesalahan manufaktur sudut belitan δ_orth memicu bias ditambah gelombang cos(2θ) [S6]; tidak dapat dihilangkan dengan penyesuaian gain belaka [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>e_orth(θ) = (δ_orth / 2) · (1 + cos(2θ)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bentuk galat terukur terhadap fungsi cos(2θ) untuk memisahkannya dari harmonisa eksentrisitas orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyimpangan ruang belitan 6 menit busur menimbulkan variasi periodik puncak-ke-puncak 6' (offset 3' ± 3'). Latihan: Di sudut mana galat ortogonalitas mencapai maksimum (0°, 180°, dan 360°).</p>
  <h4>Batas Cakupan</h4><p>Asumsi frekuensi eksitasi konstan dan inti magnetik linier.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan perlunya lookup table (LUT) 360 titik pada Bab 7F.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kesalahan ortogonalitas ruang dengan pergeseran fasa waktu.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Fasa Eksitasi dan Efek Kapasitansi Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penurunan sinyal demodulasi akibat beda fasa antara referensi dan keluaran stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi batas pergeseran fasa maksimum yang masih ditoleransi RDC.</p>
  <h4>Poin bahasan</h4><p>Demodulator sensitif fasa mengalikan sinyal dengan referensi acuan [S1]; beda fasa Δφ meredam amplitudo oleh cos(Δφ) [S1]; kabel panjang menambah pergeseran fasa pada 10 kHz [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_demod = V_sig · cos(Δφ); e_phase ≈ 0,5·sin(Δφ_quad)·sin(2θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur beda fasa eksitasi-ke-sinyal di osiloskop saat θ = 45°; tambahkan rangkaian kompensasi fasa bila Δφ melebihi batas spesifikasi IC RDC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pergeseran fasa 15° tanpa kompensasi menurunkan efisiensi sinyal demodulasi menjadi cos(15°) = 0,966 (rugi 3,4%). Latihan: Hitung faktor cos(Δφ) jika beda fasa mencapai 30° (hasil: 0,866).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengaruh pergeseran fasa fundamental pembawa.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan perancangan kabel panjang di Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Memasang filter RC berfrekuensi potong terlalu rendah sehingga memicu pergeseran fasa di atas 20°.</p>
  </details>
  <details>
  <summary><h3>D. Galat Eksentrisitas Poros dan Celah Udara Tidak Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ketidaksepusatan rotor terhadap stator dengan gelombang galat orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menilai sensitivitas kesalahan posisi terhadap toleransi pemasangan mekanis.</p>
  <h4>Poin bahasan</h4><p>Eksentrisitas statik/dinamik memodulasi permeansi celah udara [S6]; menghasilkan komponen kesalahan sin(θ) dan cos(θ) [S6]; dominan pada model pancake [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>e_ecc(θ) ∝ (ε / g_0) · sin(θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur runout poros dengan dial indicator saat perakitan; jaga rasio eksentrisitas ε terhadap celah udara nominal g_0 di bawah 5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada celah udara 0,25 mm, pergeseran sumbu 0,025 mm (10%) meningkatkan distorsi gelombang magnetik dan kesalahan sudut secara nyata. Latihan: Jika celah udara diperbesar 2× terhadap ε sama, apa dampaknya (galat turun, sensitivitas sinyal berkurang).</p>
  <h4>Batas Cakupan</h4><p>Asumsi sumbu rotor tetap sejajar (tanpa kemiringan sudut tilt).</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada uji pemasangan pancake Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji runout poros sebelum mengkalibrasi titik nol perangkat lunak.</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Harmonisa dan Ketidakseimbangan Resistansi Kabel</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pengaruh kabel tak simetris serta harmonisa tegangan eksitasi terhadap keakuratan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi ambang THD dan kesetaraan resistansi kawat yang dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Harmonisa ganjil eksitasi dapat menipu detektor nol konvensional [S3]; selisih resistansi kawat menciptakan pembagi tegangan tak seimbang pada belitan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>THD_target maksimal 0,1%; ΔR_cable / Z_stator maksimal 0,2%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur resistansi tiap jalur kabel dari konektor panel ke motor; pastikan nilai identik; cek THD gelombang eksitasi dengan penganalisis spektrum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selisih resistansi kabel 1 Ω pada stator 40 Ω menciptakan ketidakseimbangan beban 2,5% yang memicu kesalahan sudut substansial. Latihan: Berapa batas ΔR_cable maksimum agar ketidakseimbangan tetap di bawah 0,2% pada stator 50 Ω (hasil: 0,1 Ω).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada lintasan analog tegangan rendah hingga sedang.</p>
  <h4>Keterkaitan</h4><p>Menentukan spesifikasi kabel twisted-pair pada Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ukuran kawat berbeda atau sambungan terminal longgar di salah satu fasa stator.</p>
  </details>
  <details>
  <summary><h3>F. Prosedur Kalibrasi Nol Listrik dan Lookup Table (LUT) Digital</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja penyelarasan mekanis EZ dan kompensasi galat sistematik berbasis perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kesalahan total sudut di bawah ±1 menit busur dengan LUT.</p>
  <h4>Poin bahasan</h4><p>Penyelarasan mekanis EZ menggeser titik referensi ke 0° [S6]; pemetaan galat per 1° atau 5° membentuk tabel koreksi invers [S6]; simpan checksum di memori non-volatil.</p>
  <h4>Definisi &amp; notasi</h4><p>θ_corrected = θ_measured - LUT[θ_measured].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang autokolimator/meja indeks referensi; rekam deviasi CW dan CCW; rata-ratakan hysteresis; muat tabel koreksi ke mikrokontroler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LUT 360 titik (tiap 1°) memangkas galat puncak-ke-puncak unit standar dari ±10 menit busur menjadi di bawah ±1 menit busur. Latihan: Hitung kebutuhan memori jika LUT 360 titik memakai integer bertanda 16-bit (hasil: 720 byte).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengoreksi galat sistematik berulang; tidak memperbaiki backlash mekanis longgar.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada studi kasus meja putar CNC di Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kalibrasi LUT tanpa memverifikasi konsistensi arah CW/CCW sistem kontrol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Transformator Scott-T dan Konversi Synchro–Resolver</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan metode transformasi analog dua arah antara format tiga-kawat synchro (120°) dan empat-kawat resolver (90°).</p>
  <details>
  <summary><h3>A. Geometri Belitan Transformator Scott-T (Main dan Teaser)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan lilitan 1 : √3/2 untuk mengubah tegangan tiga-fasa 120° menjadi kuadratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung keluaran sinus dan cosinus dari tiga tegangan saluran synchro.</p>
  <h4>Poin bahasan</h4><p>Belitan main mengambil tegangan S1–S3 dengan center-tap [S3]; belitan teaser menghubungkan S2 ke center-tap dengan rasio √3/2 [S3]; keluaran setara resolver [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>V_sin = V_S1-S3; V_cos = (2/√3)·(V_S2-S3 - 0,5·V_S1-S3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pasangan rasio main 1:1 dan teaser 0,866:1; pastikan polaritas titik dot (•) tepat agar sudut tidak meloncat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Masukan synchro V_max = 11,8 V RMS pada θ = 45° dikonversi Scott-T menjadi V_sin = 8,344 V RMS dan V_cos = 8,344 V RMS. Latihan: Hitung keluaran Scott-T pada θ = 30° untuk V_max = 11,8 V RMS (hasil: 5,90 V dan 10,22 V).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk frekuensi desain transformator (mis. 400 Hz atau pita lebar 50 Hz–10 kHz).</p>
  <h4>Keterkaitan</h4><p>Menjadi tahap input wajib pada SDC tracking di Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengganti belitan teaser berasio 0,866 dengan transformator biasa rasio 1:1.</p>
  </details>
  <details>
  <summary><h3>B. Konversi Balik Resolver ke Synchro (4-Wire ke 3-Wire)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan sintetis tiga-saluran S1–S2–S3 dari masukan kuadratur DRC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merangkai Scott-T terbalik guna mengendalikan CT atau TR warisan dari sumber digital.</p>
  <h4>Poin bahasan</h4><p>DRC menghasilkan V_sin dan V_cos analog [S4]; Scott-T membalik transformasi menjadi tegangan saluran 120° [S4]; digunakan pada simulator radar modern [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_S1-S3 = V_sin; V_S3-S2 = -0,5·V_sin + 0,866·V_cos.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan tegangan resolver pada sisi primer Scott-T; verifikasi bahwa V_S1-S3 + V_S3-S2 + V_S2-S1 = 0 volt di seluruh sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Masukan resolver V_sin = 5,0 V dan V_cos = 8,66 V (θ = 30°) menghasilkan V_S1-S3 = 5,0 V, V_S3-S2 = 5,0 V, dan V_S2-S1 = -10,0 V. Latihan: Hitung ketiga tegangan saluran untuk θ = 0° dengan amplitudo 10 V (hasil: 0 V; +8,66 V; -8,66 V).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan tahap penguat daya bila mengemudikan beban Torque Receiver.</p>
  <h4>Keterkaitan</h4><p>Mendasari antarmuka keluaran modul DSC pada Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Membalik posisi terminal center-tap yang langsung menggeser fase keluaran sebesar 180°.</p>
  </details>
  <details>
  <summary><h3>C. Desain Solid-State Scott-T Tanpa Transformator</h3></summary>
  <p><strong>Catatan:</strong> Membangun sirkuit penjumlah dan pengurang diferensial op-amp berpresisi tinggi di PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih toleransi resistor presisi untuk menekan kesalahan sudut konversi elektronik.</p>
  <h4>Poin bahasan</h4><p>Menghemat berat dan ukuran dibandingkan trafo inti besi pada 60 Hz [S3]; menggunakan penguat diferensial presisi tinggi [S3]; kehilangan isolasi galvanik magnetik [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>V_cos = (V_S32 - V_S21) / sqrt(3); Tol_R maksimal 0,05%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih jaringan resistor presisi thin-film terpadu (0,05% atau lebih baik) dengan pelacakan suhu rendah (di bawah 5 ppm/°C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan rasio resistor presisi 10,00 kΩ dan 17,32 kΩ (toleransi 0,05%) menjaga kesalahan sudut solid-state di bawah 1 menit busur. Latihan: Evaluasi potensi error bila resistor 1% dipakai (rasio bisa meleset 2% sehingga memicu galat besar).</p>
  <h4>Batas Cakupan</h4><p>Cocok untuk lingkungan bebas lonjakan tegangan tanah atau bila dilengkapi isolator terpisah.</p>
  <h4>Keterkaitan</h4><p>Alternatif hemat ruang untuk papan antarmuka CNC dan instrumentasi meja.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor film karbon 1% yang merusak keseimbangan matematis faktor √3.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Galvanik, CMRR, dan Proteksi Lonjakan Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menilai fungsi kritis transformator isolasi dalam memblokir tegangan common-mode dan interferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan spesifikasi CMRR dan batas isolasi tegangan untuk jalur kapal/pabrik.</p>
  <h4>Poin bahasan</h4><p>Modul hibrida terbaru memuat trafo profil rendah 8,9 mm (0,35 inci) untuk 50 Hz–10 kHz [S3]; memutus loop tanah jarak jauh [S3]; meredam lonjakan transien [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>CMRR minimal 80 dB @ 400 Hz; V_iso minimal 500 V RMS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan trafo isolasi tepat di tepi konektor papan; periksa rating dielektrik dan arus bocor kapasitif primer–sekunder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Isolasi galvanik di masukan SDC melindungi logika digital 5 V dari beda potensial tanah puluhan volt antara tiang radar dan ruang konsol. Latihan: Hitung pelemahan sinyal common-mode 10 V jika CMRR = 80 dB (hasil: 1 mV sisa).</p>
  <h4>Batas Cakupan</h4><p>Hanya melindungi terhadap beda potensial listrik; perlindungan petir langsung butuh SPD.</p>
  <h4>Keterkaitan</h4><p>Sinergi dengan panduan ground satu titik di Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Menghapus isolasi transformator pada saluran jarak jauh demi penghematan biaya PCB.</p>
  </details>
  <details>
  <summary><h3>E. Transolver Elektro-Mekanik (CDS) untuk Jembatan 3↔4 Kawat</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan perangkat putar satu sumbu dengan stator 3-fasa dan rotor 2-fasa kuadratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami fungsi ganda transolver sebagai konverter format dan penjumlah sudut.</p>
  <h4>Poin bahasan</h4><p>Berfungsi identik dengan differential resolver (CDS) [S6]; menjembatani sistem warisan synchro 3-kawat ke perangkat resolver 4-kawat secara langsung [S6].</p>
  <h4>Definisi &amp; notasi</h4><plebih dari 3-wire (stator) ↔ 4-wire (rotor); θ_out = θ_in ± θ_shaft.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sambungkan keluaran CX ke stator 3-fasa transolver dan baca tegangan sinus/cosinus di rotor; putar poros untuk menambahkan offset sudut mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu unit transolver Size 15 menggantikan kombinasi trafo Scott-T plus mekanisme gear offset pada konsol navigasi analog. Latihan: Sebutkan 1 kelemahan transolver dibanding solid-state (batas frekuensi dan gesekan bantalan).</p>
  <h4>Batas Cakupan</h4><p>Umumnya beroperasi pada 60 Hz atau 400 Hz; tidak lazim untuk pembawa 10 kHz.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan konversi analog pada Bab 8A–C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan transolver mampu bekerja di frekuensi pembawa 20 kHz tanpa spesifikasi khusus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Prinsip Konversi Synchro/Resolver ke Digital (SDC dan RDC)</h2></summary>
<p><strong>Catatan:</strong> Membandingkan konverter sampling terhadap konverter pelacakan Tipe-II beserta resolusi bit dan toleransi harmonisa.</p>
  <details>
  <summary><h3>A. Konverter Sampling (Successive Approximation) dan Latensinya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kerja penahanan puncak (sample-and-hold) dan keterbatasan kecepatan geraknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung waktu tunggu maksimum siklus pembawa pada topologi sampling.</p>
  <h4>Poin bahasan</h4><p>Harus menangkap sinyal pada puncak gelombang referensi [S3]; latensi tinggi pada frekuensi rendah 400 Hz [S3]; sensitif terhadap spike derau saat sampling [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_wait_max = 1 / f_ref; t_total = t_wait + t_conv.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung periode pembawa T = 1/f_ref; tambahkan waktu konversi ADC (~75 µs) untuk memperoleh batas waktu pembaruan terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada referensi 400 Hz, waktu tunggu puncak maksimal mencapai 2,5 ms ditambah 75 µs konversi (total 2,575 ms). Latihan: Hitung sudut lag posisi saat poros berputar 600 rpm selama 2,5 ms (hasil: 9,0°!).</p>
  <h4>Batas Cakupan</h4><p>Kurang sesuai untuk poros berkecepatan tinggi atau aplikasi servo waktu-nyata.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa industri modern beralih ke topologi tracking Tipe-II di Subbab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengira latensi sampling sama rendahnya pada sinyal 400 Hz dibanding 10 kHz.</p>
  </details>
  <details>
  <summary><h3>B. Konverter Pelacakan (Tracking RDC/SDC) Berbasis Loop Tipe-II</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan blok pengali sinus/cosinus (multiplying DAC), pengurang galat, dan up-down counter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menelusuri cara register sudut φ terus melacak sudut poros aktual θ.</p>
  <h4>Poin bahasan</h4><p>Sinyal input dikalikan cos(φ) dan sin(φ) [S3]; identitas trigonometri menghasilkan sin(θ - φ) [S3]; demodulator dan VCO mendorong counter menuju nol [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>e = sin(θ)·cos(φ) - cos(θ)·sin(φ) = sin(θ - φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji respons sistem dengan mengasumsikan selisih awal θ - φ kecil; verifikasi arah penambahan counter hingga selisih menuju nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat sudut aktual θ = 45,00° dan register φ = 44,50°, galat sesaat adalah sin(0,50°) = +0,00873 V per satuan amplitudo yang mendorong counter naik. Latihan: Tentukan tanda galat jika θ = 120,0° dan φ = 121,2° (hasil: negatif → counter turun).</p>
  <h4>Batas Cakupan</h4><p>Konverter tracking SDC hanya berbeda pada penambahan trafo Scott-T input dibanding RDC [S3].</p>
  <h4>Keterkaitan</h4><p>Dasar operasional IC AD2S1210 pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konverter tracking harus diberi pulsa perintah start-conversion tiap siklus.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Nol Kesalahan Kecepatan Tetap (Zero Velocity Lag)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat matematis dua integrator murni pada loop Tipe-II terhadap sinyal ramp kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami perbedaan galat kecepatan tetap vs galat akselerasi transien.</p>
  <h4>Poin bahasan</h4><p>Loop Tipe-II memiliki dua kutub di titik asal domain-s [S3]; mampu mengikuti kecepatan sudut konstan tanpa tertinggal sudut [S3]; hanya muncul galat saat percepatan [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>G(s) = K / s^2 → e_ss(ramp) = 0; e_ss(accel) = α / K_a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah sumbu bergerak dengan laju tetap (galat ≈ 0) atau berakselerasi tajam (hitung α/K_a untuk batas galat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada laju putar tetap 1.200 rpm (20 rps), RDC tracking Tipe-II mempertahankan galat rata-rata 0° sementara konverter Tipe-I akan tertinggal sudut tetap. Latihan: Jika K_a = 100.000 s^-2 dan α = 500 deg/s², berapa galat percepatan (hasil: 0,005°).</p>
  <h4>Batas Cakupan</h4><p>Berlaku selama kecepatan tidak melampaui batas tracking rate maksimum IC.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis domain-s pada Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan galat nol sempurna meski motor mengalami torsi tumbukan/akselerasi ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Resolusi Bit (10/12/14/16-Bit) dan Nilai 1 LSB Menit Busur</h3></summary>
  <p><strong>Catatan:</strong> Menghitung langkah kuantisasi sudut digital untuk seluruh mode resolusi RDC standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan resolusi bit digital terhadap batas akurasi absolut komponen.</p>
  <h4>Poin bahasan</h4><p>Setiap penambahan 1 bit membagi ukuran langkah sudut menjadi setengahnya [S1]; nilai 1 LSB dalam menit busur diperoleh dari 21.600/2^N [S1].</p>
  <h4>Definisi &amp; notasi</h4><plebih dari 1 LSB = 360° / 2^N = 21.600 / 2^N (arc min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan N = 10, 12, 14, atau 16 ke rumus untuk menentukan resolusi mekanis pada satu putaran penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 10-bit 1 LSB = 21,09'; 12-bit = 5,27'; 14-bit = 1,32'; 16-bit = 0,33' (19,8 detik busur). Latihan: Berapa jumlah hitungan kode digital untuk rotasi tepat 90° pada mode 14-bit (hasil: 4.096 hitungan).</p>
  <h4>Batas Cakupan</h4><p>Hanya resolusi kuantisasi biner; belum termasuk toleransi non-linieritas ±2,5' sensor/IC.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menghitung ketelitian meja CNC pada Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sistem memiliki akurasi ±0,33' hanya karena diset ke mode 16-bit.</p>
  </details>
  <details>
  <summary><h3>E. Penolakan Harmonisa Demodulator dan Bentuk Gelombang Eksitasi</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketahanan loop pelacakan sinkron terhadap distorsi harmonisa dan gelombang tak sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan demodulator sensitif fasa tetap akurat pada gelombang kotak/segitiga.</p>
  <h4>Poin bahasan</h4><p>RDC/SDC tidak terlalu peka terhadap distorsi harmonisa pada sinyal dan referensi [S3]; dapat bekerja dengan gelombang kotak atau segitiga bila diizinkan sensor [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Attenuation_k ≈ 1 / k (untuk harmonisa ganjil k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada pergeseran fasa titik potong nol; gunakan demodulator sinkron murni tanpa filter kasar yang merusak margin fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Harmonisa ke-3 pada sinyal referensi diredam relatif kuat oleh integrasi demodulator sinkron dibanding detektor puncak biasa. Latihan: Sebutkan 1 syarat utama jika ingin memakai gelombang eksitasi kotak (tidak memicu saturasi/bising di resolver).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada toleransi distorsi harmonisa pembawa; derau lonjakan tinggi tetap butuh filter EMI.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori RDC menuju integritas sinyal di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan filter low-pass orde tinggi sebelum RDC sehingga menggeser fasa sinyal terhadap referensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Studi Kasus IC RDC Modern: Arsitektur AD2S1210</h2></summary>
<p><strong>Catatan:</strong> Mengkaji spesifikasi datasheet AD2S1210 Rev. B, buffer eksitasi CN-0192, batas tracking rate, serta alarm diagnostik.</p>
  <details>
  <summary><h3>A. Resolusi Variabel dan Akurasi Grade B/D</h3></summary>
  <p><strong>Catatan:</strong> Meninjau spesifikasi resolusi 10–16 bit dan jaminan akurasi absolut AD2S1210.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung galat sudut total terburuk pada mode resolusi pilihan.</p>
  <h4>Poin bahasan</h4><p>AD2S1210 mendukung resolusi terprogram 10/12/14/16 bit [S1]; akurasi grade B dan D adalah ±2,5 menit busur + 1 LSB [S1]; rentang suhu penuh -40 °C s.d. +125 °C [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Acc_B/D = ±2,5' + 1 LSB; T_op = -40 °C s.d. +125 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih N bit sesuai kebutuhan aplikasi; tambahkan 1 LSB ke batas ±2,5' untuk memperoleh toleransi galat maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mode 14-bit (1 LSB = 1,32'), akurasi total grade B/D adalah ±3,82 menit busur. Latihan: Hitung akurasi total maksimum pada mode 12-bit (1 LSB = 5,27') (hasil: ±7,77').</p>
  <h4>Batas Cakupan</h4><p>Data khusus IC AD2S1210 Rev. B; IC merek lain memiliki tabel toleransi tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan komponen utama pada studi kasus CNC Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Memilih grade rendah lalu berharap akurasi ±1' tanpa kalibrasi tambahan.</p>
  </details>
  <details>
  <summary><h3>B. Osilator Referensi Internal dan Rentang Eksitasi 2–20 kHz</h3></summary>
  <p><strong>Catatan:</strong> Mengatur frekuensi dan amplitudo eksitasi sinus internal sesuai impedansi belitan resolver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menetapkan f_ex agar selaras dengan karakteristik induktif sensor.</p>
  <h4>Poin bahasan</h4><p>Osilator terprogram 2 kHz hingga 20 kHz dalam langkah 250 Hz [S1]; amplitudo nominal keluaran 3,15 V p-p (±27%) [S1]; tanpa memerlukan pembangkit gelombang luar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>f_ex ∈ [2 kHz, 20 kHz]; V_ex = 3,15 V p-p ±27%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek rentang frekuensi kerja datasheet resolver (umumnya 5–10 kHz untuk otomotif/CNC); program register EXC_FREQ di AD2S1210.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memilih f_ex = 10 kHz menghasilkan periode pembawa 100 µs sehingga mempercepat respons loop dibanding 400 Hz (2.500 µs). Latihan: Berapa langkah kenaikan jika frekuensi dinaikkan dari 4 kHz ke 10 kHz dalam resolusi 250 Hz (hasil: 24 langkah).</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk synchro 400 Hz warisan tanpa adaptor eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjadi sinyal masukan bagi tahap buffer CN-0192 di Subbab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menguji resolver 400 Hz dengan eksitasi 10 kHz sehingga arus sangat kecil dan sinyal terdistorsi.</p>
  </details>
  <details>
  <summary><h3>C. Desain penguat Buffer Eksitasi CN-0192 (AD8662)</h3></summary>
  <p><strong>Catatan:</strong> Merancang tahap pengemudi arus diferensial guna mencukupi kebutuhan arus resolver impedansi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merakit rangkaian buffer komplementer hingga 200 mA mengikuti catatan aplikasi CN-0192.</p>
  <h4>Poin bahasan</h4><p>Pin EXC/EXC* RDC berarus terbatas [S5]; catatan aplikasi CN-0192 memakai penguat operasional AD8662 dan transistor dorong-tarik hingga 200 mA [S5]; menjaga tegangan diferensial simetris [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_drive_max = 200 mA; V_diff = V_EXC+ - V_EXC-.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung impedansi minimum resolver pada frekuensi kerja; verifikasi arus puncak I = V_ex / |Z_rotor| tetap di bawah 200 mA dengan margin termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resolver 10 kHz berimpedansi 40 Ω yang disuplai 7 V RMS menarik arus 175 mA, aman di bawah batas 200 mA buffer CN-0192. Latihan: Hitung disipasi daya puncak beban resistif setara 40 Ω pada 175 mA (hasil: 1,225 W).</p>
  <h4>Batas Cakupan</h4><p>Rancangan referensi CN-0192 khusus driver eksitasi linier kelas AB tegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Terkait tata letak PCB pemisahan arus besar di Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan belitan resolver impedansi rendah langsung ke pin EXC IC hingga tegangan terpotong (clipping).</p>
  </details>
  <details>
  <summary><h3>D. Batas Kecepatan Pelacakan (Tracking Rate) vs Resolusi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kompromi antara kecepatan putar poros maksimum dan jumlah bit resolusi yang aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan putaran poros tidak melampaui batas tracking rate IC.</p>
  <h4>Poin bahasan</h4><p>AD2S1210 mencapai tracking rate maksimum 3.125 rps (187.500 rpm) pada mode 10-bit [S1]; kecepatan batas menurun seiring kenaikan resolusi ke 12/14/16-bit [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>v_max(10-bit) = 3.125 rps = 187.500 rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rpm puncak motor (plus margin 30%) terhadap tabel tracking rate maksimum pada mode resolusi dan clock yang dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor spindel 60.000 rpm (1.000 rps) masih aman dilacak oleh mode 10-bit (3.125 rps), tetapi wajib diperiksa pada mode 16-bit. Latihan: Ubah 3.125 rps menjadi rad/s (hasil: 19.635 rad/s).</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi berlaku pada frekuensi clock eksternal standar 8,192 MHz.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas kendali motor berkecepatan tinggi di Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Mengubah mode ke 16-bit saat poros berputar kencang sehingga memicu alarm Loss of Tracking.</p>
  </details>
  <details>
  <summary><h3>E. Sinyal Diagnostik Perangkat Keras: LOS, DOS, dan LOT</h3></summary>
  <p><strong>Catatan:</strong> Menginterpretasikan ketiga indikator kesalahan bawaan untuk deteksi dini gangguan kabel atau saturasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang logika pengaman PLC berdasarkan kombinasi flag LOS, DOS, dan LOT.</p>
  <h4>Poin bahasan</h4><p>LOS (Loss of Signal) aktif bila amplop turun di bawah ambang [S1]; DOS (Degradation of Signal) aktif bila sinyal melebihi ambang klipping atau tidak cocok [S1]; LOT (Loss of Tracking) aktif saat galat loop melampaui batas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>LOS: sqrt(sin²+cos²) di bawah V_LOS; LOT: |θ-φ| melebihi ε_LOT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan pin LOT/DOS ke interupsi mikrokontroler; lakukan polling register fault untuk membedakan kabel putus dari kelebihan tegangan eksitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika salah satu kawat sinus putus saat operasi, vektor amplop jatuh memicu LOS dalam milidetik sehingga kontroler segera mematikan penggerak. Latihan: Jelaskan beda penyebab utama LOS aktif vs DOS aktif (hilang sinyal vs degradasi/klipping).</p>
  <h4>Batas Cakupan</h4><p>Ambang default register harus disesuaikan terhadap rasio transformasi resolver aktual.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pohon keputusan pemecahan masalah Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pin kesalahan perangkat keras dan terus mempercayai data posisi lama saat kabel putus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Konversi Digital ke Synchro/Resolver (DSC dan DRC)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan modul pengubah kata sudut digital menjadi sinyal analog daya rendah hingga menengah bagi CT, TR, CDX, dan TDX.</p>
  <details>
  <summary><h3>A. Pengali Digital Sinus/Cosinus dan Variasi Vektor Radius</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan modulasi referensi AC oleh kode sudut biner dengan konsistensi magnitudo tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami pentingnya kestabilan vektor radius bagi kehalusan torsi servo.</p>
  <h4>Poin bahasan</h4><p>Multiplying DAC membentuk V_ref·sin(θ) dan V_ref·cos(θ) [S4]; modul DSC1705/1706 menekan variasi radius vector hingga ±0,1% [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_sin = V_ref·sin(θ_dig); V_cos = V_ref·cos(θ_dig); ΔR/R maksimal ±0,1%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Putar sudut digital uji 0–360°; ukur akar jumlah kuadrat keluaran analog; pastikan variasi magnitudo tidak melampaui 0,1%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk V_ref = 10 V RMS, variasi radius ±0,1% berarti amplitudo keluaran tetap di dalam 9,99–10,01 V di seluruh kuadran. Latihan: Mengapa variasi radius besar merugikan tampilan radar PPI (lingkaran berubah menjadi elips).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada akurasi konversi digital-ke-analog; bukan desain internal IC DAC.</p>
  <h4>Keterkaitan</h4><p>Mendasari pengujian sweep layar PPI di Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan DAC 8-bit sederhana yang menciptakan tangga tegangan kasar pada beban CT.</p>
  </details>
  <details>
  <summary><h3>B. Tahap Penguat Daya Keluaran (1,3 VA) dan Penguat Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecukupan daya modul DSC/DRC standar terhadap rating beban terpasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memutuskan kapan penguat daya tambahan wajib dipasang.</p>
  <h4>Poin bahasan</h4><p>Kapasitas modul DSC/DRC hibrida umumnya sekitar 1,3 VA [S4]; cukup untuk beberapa Control Transformer, namun terbatas untuk Torque Receiver paralel [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>S_load = V_LL · I_load maksimal 1,3 VA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya semu total VA seluruh beban CT/TR/CDX paralel; tambahkan penguat daya eksternal bila melampaui 1,3 VA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua Control Transformer masing-masing 0,25 VA total hanya menarik 0,50 VA (aman pada modul 1,3 VA), sedangkan satu TR 3 VA wajib memakai booster. Latihan: Hitung arus maksimum keluaran 1,3 VA pada tegangan saluran 11,8 V RMS (hasil: 110,2 mA).</p>
  <h4>Batas Cakupan</h4><p>Rating berlaku pada beban faktor daya tipikal perangkat synchro di suhu ruang.</p>
  <h4>Keterkaitan</h4><p>Terkait beban paralel unit TX/TR pada Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan Torque Receiver berdaya besar langsung ke keluaran DRC tanpa penguat.</p>
  </details>
  <details>
  <summary><h3>C. Transformator Keluaran Scott-T 400 Hz vs Eksternal 60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Membedakan integrasi transformator internal kompak 400 Hz terhadap modul eksternal 60 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih arsitektur isolasi keluaran yang tepat sesuai frekuensi jaringan.</p>
  <h4>Poin bahasan</h4><p>DSC 400 Hz memuat trafo isolasi internal [S4]; pada sistem 60 Hz inti trafo terlalu besar sehingga wajib memakai modul keluaran dan referensi eksternal [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>f = 60 Hz → B_max ∝ V / (f·A); wajib trafo eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi frekuensi jala sistem (60 Hz kapal vs 400 Hz pesawat/radar); pastikan modul trafo keluaran sesuai rating tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghubungkan DSC khusus 400 Hz langsung ke jaringan 60 Hz tanpa trafo eksternal menaikkan rapat fluks inti 6,67× lipat memicu saturasi dan panas. Latihan: Hitung perbandingan rasio 400/60 (hasil: 6,67×).</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan frekuensi daya klasik 60 Hz dan 400 Hz.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan teori Scott-T di Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rating frekuensi minimum saat mengintegrasikan suku cadang DSC di panel 60 Hz.</p>
  </details>
  <details>
  <summary><h3>D. Generator Sudut Uji Terprogram untuk Uji Bangku (ATE) Servo</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan DSC/DRC sebagai sumber referensi sudut dinamis guna menguji respons loop CT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun skenario uji langkah dan ramp terotomatisasi berbasis komputer.</p>
  <h4>Poin bahasan</h4><p>DSC/DRC menggerakkan CT umpan balik servo dalam sistem uji otomatis [S4]; mampu menyuntikkan lompatan sudut mikrodetik tanpa keausan mekanis [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_cmd(t) = θ_0 + ω_t·t → DSC → CT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Program komputer uji agar mengirim urutan langkah 0° → 15°; rekam tegangan keluaran CT dan posisi aktual poros dengan osiloskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji respons langkah servo, DSC melompatkan sudut dari 0° ke 15° dalam waktu di bawah 10 µs untuk mengukur overshoot mekanis antena secara presisi. Latihan: Sebutkan 1 keunggulan uji pakai DSC dibanding memutar pemancar CX dengan tangan.</p>
  <h4>Batas Cakupan</h4><p>Lingkup uji laboratorium; verifikasi lapangan akhir tetap memakai autokolimator.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke protokol pengujian bangku di Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan ground digital komputer ATE dan ground referensi analog AC tanpa isolasi.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Hubung-Singkat dan Manajemen Termal Penguat Analog</h3></summary>
  <p><strong>Catatan:</strong> Merancang pembatas arus keluaran dan luas pendingin guna melindungi tahap daya DRC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung disipasi daya maksimum saat kabel lapangan mengalami korsleting.</p>
  <h4>Poin bahasan</h4><p>Kabel panjang keluar ruang berisiko terkelupas atau korsleting [S4]; pembatas arus linier menjaga keselamatan transistor keluaran [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_diss = (V_supply - V_out_rms) · I_limit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya panas saat V_out = 0 V (hubung singkat penuh); tentukan ukuran heatsink agar suhu sambungan transistor tetap di bawah 125 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembatas arus 200 mA pada suplai ±15 V menghasilkan daya disipasi maksimum 3,0 W per kanal saat terjadi hubung-singkat kawat penuh. Latihan: Hitung arus batas jika disipasi maksimum dibatasi 2,25 W pada rel 15 V (hasil: 150 mA).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk tahap penguat keluaran linier kelas AB.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan prosedur keselamatan kerja Bab 17B.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan pembatas arus pada jalur analog yang menuju tiang luar ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dinamika Loop Servo Tipe-II, Bandwidth, dan Transfer Data Digital</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kestabilan domain-s, settling time, latch INHIBIT, serta antarmuka digital modern.</p>
  <details>
  <summary><h3>A. Fungsi Alih Loop Tertutup Tipe-II dan Konstanta Akselerasi Ka</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan karakteristik penguatan loop dan margin fasa sistem pelacakan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung galat sudut sementara saat poros mengalami percepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Konstanta akselerasi Ka mengatur kekerasan (stiffness) loop Tipe-II [S3]; kompromi antara kecepatan respons dinamis dan penolakan derau [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>H(s) = Ka(1 + τ1·s) / [s²(1 + τ2·s) + Ka(1 + τ1·s)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi nilai percepatan puncak sumbu α (deg/s²) dengan Ka (s^-2) untuk memastikan galat dinamis tetap dalam batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Ka = 100.000 s^-2 dan α = 1.000 deg/s², galat sudut dinamis sementara adalah 0,01° (0,6 menit busur). Latihan: Hitung galat bila percepatan naik 4× menjadi 4.000 deg/s² (hasil: 0,04° = 2,4').</p>
  <h4>Batas Cakupan</h4><p>Model linear di sekitar titik kesetimbangan sebelum saturasi laju.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep nol galat kecepatan dari Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan bandwidth loop terlalu tinggi pada lingkungan derau PWM ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Respon Langkah Kecil versus Langkah Besar (179° Anti-Lockup)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan settling time untuk gangguan kecil 1° terhadap pembalikan arah 179°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi waktu pulih posisi setelah pembalikan sudut tajam saat start-up.</p>
  <h4>Poin bahasan</h4><p>Langkah besar melampaui daerah linier sinus sehingga memicu pembatasan laju VCO [S1]; rangkaian anti-lockup mencegah penguncian salah di 180° [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_settle(1°) ≪ t_settle(179°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji waktu pulih sistem dengan menukar fase masukan secara instan; tunggu hingga flag LOT mati sebelum memakai data posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mode 12-bit dengan f_ex = 10 kHz, settling time langkah 179° berada pada kisaran beberapa milidetik dibanding sub-milidetik untuk langkah 1°. Latihan: Mengapa kondisi 180° tepat disebut titik kesetimbangan tidak stabil (galat sin(180°) = 0).</p>
  <h4>Batas Cakupan</h4><p>Waktu tunak sangat bergantung pada nilai clock dan resolusi bit yang dipilih.</p>
  <h4>Keterkaitan</h4><p>Penting dalam inisialisasi saat daya radar/CNC pertama kali dinyalakan.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan data posisi langsung valid tepat 100 µs setelah daya listrik menyala.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Pin INHIBIT, Latch Transparan, dan Anti-Tear</h3></summary>
  <p><strong>Catatan:</strong> Menjamin pembacaan kata 16-bit serentak tanpa percampuran byte lama dan byte baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merangkai kontrol pin INHIBIT sesuai rekomendasi pabrikan Analog Devices.</p>
  <h4>Poin bahasan</h4><p>Jika byte tinggi berubah tepat di antara dua siklus baca CPU, terjadi lonjakan posisi palsu (torn read) [S3]; pin INHIBIT membekukan latch keluaran [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>INHIBIT → +5 V via resistor 4,7 kΩ (bila tak dipakai).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan INHIBIT sebelum membaca bus paralel 8-bit ganda; bila tidak digunakan, tarik ke rel +5 V melalui resistor 4,7 kΩ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sesuai panduan Chapter III Analog Devices, mem-pull-up INHIBIT lewat 4,7 kΩ mencegah register membeku liar saat operasi bebas. Latihan: Jelaskan lompatan posisi palsu bila nilai berubah dari 0x0FFF ke 0x1000 di tengah pembacaan dua byte.</p>
  <h4>Batas Cakupan</h4><p>Relevan terutama untuk antarmuka paralel terbagi; SPI modern biasanya memiliki latch otomatis.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan protokol SPI pada Subbab 12D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pin kontrol INHIBIT mengambang (floating) di PCB.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka Paralel, SPI Sinkron, dan Emulasi Kuadratur A/B/Z</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pilihan komunikasi digital menuju PLC, DSP, atau kontroler CNC lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rasio pulsa per putaran pada mode emulasi inkremental.</p>
  <h4>Poin bahasan</h4><p>AD2S1210 menyediakan bus paralel 16-bit, antarmuka serial SPI, dan pin emulasi A/B/Z [S1]; memungkinkan retrofit mudah ke pengendali CNC berbasis pulsa [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pulses/rev = 2^(N-2) (siklus A/B; 4× tepi kuadratur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur pin konfigurasi mode; cocokkan parameter Counts Per Revolution (CPR) di perangkat lunak PLC/CNC dengan nilai N bit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mode emulasi 12-bit menghasilkan 1.024 siklus/putaran atau 4.096 tepi kuadratur/putaran. Latihan: Hitung jumlah tepi kuadratur per putaran untuk mode 14-bit (hasil: 16.384 tepi/putaran).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada format keluaran logika; tidak membahas protokol fieldbus EtherCAT.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan RDC ke arsitektur mesin CNC di Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Salah memasukkan angka siklus vs tepi kuadratur sehingga skala langkah sumbu meleset 4×.</p>
  </details>
  <details>
  <summary><h3>E. Pembacaan Register Kecepatan Internal versus Diferensiasi Posisi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kualitas estimasi kecepatan sudut dari loop pelacakan terhadap selisih numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memanfaatkan register kecepatan bertanda RDC untuk mengendalikan peredaman servo.</p>
  <h4>Poin bahasan</h4><p>AD2S1210 mengeluarkan data kecepatan digital bertanda (signed) dari integrator internal [S1]; bebas dari lonjakan derau kuantisasi diferensiasi posisi manual [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>ω_internal = integrator_out (rps atau rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca register VELOCITY secara periodik pada siklus kontrol arus; bandingkan riak derau terhadap hasil Δθ/Δt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diferensiasi posisi 14-bit pada periode sampling 100 µs hanya memiliki resolusi kasar ~130 rpm per hitungan LSB, sedangkan register internal jauh lebih halus. Latihan: Hitung resolusi Δθ/Δt untuk 1 LSB 14-bit (0,022°) dibagi 0,0001 s (hasil: 220 deg/s ≈ 36,7 rpm).</p>
  <h4>Batas Cakupan</h4><p>Batas kecepatan maksimum register tetap mengikuti batas tracking rate IC.</p>
  <h4>Keterkaitan</h4><p>Dimanfaatkan pada kontrol kecepatan spindel CNC Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan sinyal kecepatan secara kasar dari posisi beresolusi rendah pada laju sampling sangat cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Presisi pada Sistem Radar dan Stabilisasi Gimbal</h2></summary>
<p><strong>Catatan:</strong> Mengulas implementasi lapangan synchro dan resolver pada antena putar, pedestal kapal, serta proteksi EMI gelombang mikro.</p>
  <details>
  <summary><h3>A. Transmisi Azimuth Antena Radar Bebas Radiasi Gelombang Mikro</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan ketahanan EMI sinyal analog synchro di sekitar pemancar radar berdaya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang jalur transmisi sudut dari menara antena ke ruang operasi radar.</p>
  <h4>Poin bahasan</h4><p>Sinyal synchro/resolver kebal terhadap korupsi radiasi gelombang mikro [S3]; tidak ada sirkuit optik/digital sensitif yang terpapar di puncak antena [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Link: CX (antena) → kabel perisai → SDC (ruang radar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan unit elektro-mekanik murni di pedestal luar dan letakkan konverter SDC/RDC di dalam rak terperisai ruang operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemasangan synchro pada antena radar laut memungkinkan pengiriman sudut putar menuju SDC tanpa terganggu pancaran RF frekuensi GHz. Latihan: Sebutkan 1 keunggulan utama penempatan SDC di ruang operasi (kemudahan perawatan dan perlindungan termal/EMI).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kekebalan EMI kanal sinyal; sistem pemancar RF di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar arsitektur radar yang diperkenalkan di Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan papan digital RDC tanpa pelindung logam tepat di samping pandu gelombang radar.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Coarse–Fine (1× dan 36×) pada Gimbal Elevasi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sudut kasar absolut 1-speed dan sudut halus multispeed guna akurasi detik busur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan algoritma penyelarasan batas sektor agar tidak terjadi loncatan 10° palsu.</p>
  <h4>Poin bahasan</h4><p>Saluran 1× menentukan nomor sektor kasar k [S6]; saluran 36× memberi ketelitian ekstrem dalam sektor 10° [S6]; penyatuan memerlukan batas transisi teratur [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_abs = k · (360° / N) + θ_fine / N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung indeks sektor k dari posisi kasar; koreksi ambiguitas bila θ_fine dekat 0° atau 360° dengan memeriksa tanda selisih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pasangan 1× dan 36× menghasilkan lebar sektor 10° dan mampu menekan kesalahan sudut gabungan antena radar hingga di bawah 20 detik busur. Latihan: Hitung lebar sektor satu siklus listrik untuk pasangan 1× dan 16× (hasil: 22,5°).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk konfigurasi dua kecepatan mekanis yang terhubung roda gigi presisi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori resolver multispeed dari Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai kasar dan halus langsung tanpa koreksi batas sektor 0°/360°.</p>
  </details>
  <details>
  <summary><h3>C. Stabilisasi Platform Kapal: Integrasi Giroskop dan Gimbal</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan arah pancar berkas radar terhadap gangguan guling (roll) dan angguk (pitch).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melacak latensi dan kompensasi sudut dinamika kapal secara waktu-nyata.</p>
  <h4>Poin bahasan</h4><p>Giroskop menyediakan referensi roll/pitch/heading [S6]; kompensasi dapat dilakukan analog lewat CDX maupun digital setelah RDC [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_beam_abs = θ_ant_rel + θ_ship_heading.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan laju pembaruan sudut kompensasi jauh lebih cepat daripada frekuensi goyangan gelombang laut (0,1–0,3 Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan gangguan pitch hingga ±8°/s, loop resolver 10 kHz mempertahankan sumbu pancar radar stabil dalam toleransi ±0,05°. Latihan: Berapa perpindahan sudut kapal selama keterlambatan 5 ms pada laju 8°/s (hasil: 0,04°).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pada lingkup arsitektur umpan balik sudut; dinamika hidrodinamika kapal di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung konsep koreksi haluan di Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan stempel waktu (time skew) antara data giroskop dan pembacaan gimbal.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka Indikator PPI (Plan Position Indicator)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembangkitan sapuan radial polar X–Y berbasis sinyal DRC/resolver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi simetri lingkaran sapuan radar terhadap toleransi gain kanal.</p>
  <h4>Poin bahasan</h4><p>Tegangan radial r(t) dimodulasi oleh sin(θ) dan cos(θ) [S4]; konsistensi vektor radius ±0,1% mencegah distorsi bentuk elips target [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>X(t) = r(t)·sin(θ); Y(t) = r(t)·cos(θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan ramp jarak sintetis r(t) dari nol ke maksimum; pastikan jari-jari lingkaran di semua kuadran identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan penguatan 1% di kanal Y menyebabkan target pada jarak 100 km terlihat bergeser hingga 1 km pada sumbu vertikal layar. Latihan: Hitung kesalahan posisi target di 50 km jika selisih gain X–Y sebesar 0,5% (hasil: 0,25 km).</p>
  <h4>Batas Cakupan</h4><p>Mencakup konversi koordinat analog/hibrida pada layar radar klasik maupun display uji.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kualitas vektor radius DRC pada Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kesesuaian kalibrasi gain X–Y setelah perbaikan penguat defleksi.</p>
  </details>
  <details>
  <summary><h3>E. Rancangan Kabel Jarak Jauh dan Pembumian Satu Titik</h3></summary>
  <p><strong>Catatan:</strong> Mencegah interferensi loop tanah dan penurunan tegangan kapasitif pada jalur puluhan meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan aturan perisai twisted-pair untuk rentang 10–100 m.</p>
  <h4>Poin bahasan</h4><p>Kapasitansi kabel tipikal ~100 pF/m [S5]; pembumian perisai di kedua ujung menciptakan arus tanah liar 50/60 Hz; wajib single-point ground di rak RDC [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>C_cable ≈ 100 pF/m; Z_c = 1 / (2πf·C_total).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kabel twisted-shielded pair impedansi simetris; hubungkan drain wire ke ground sasis hanya pada sisi rak penerima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur sepanjang 10 m memiliki kapasitansi ~1 nF; pada 10 kHz reaktansinya sekitar 15,9 kΩ sehingga beban bocor harus diperhitungkan. Latihan: Hitung total kapasitansi kabel sepanjang 50 m pada 100 pF/m (hasil: 5 nF).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan serat optik untuk konversi jarak kilometer.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke desain PCB campuran pada Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Membumikan perisai kabel di kedua ujung (menara antena dan ruang konsol).</p>
  </details>
  <details>
  <summary><h3>F. Uji Penerimaan Sistem Radar dan Verifikasi Autokolimator</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur pengujian akhir akurasi statik dan dinamis pedestal antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mencatat deviasi sudut dua arah (CW/CCW) untuk memvalidasi spesifikasi proyek.</p>
  <h4>Poin bahasan</h4><p>Uji titik setiap 15° memakai teodolit/autokolimator referensi [S6]; evaluasi hysteresis mekanis dan error puncak-ke-puncak [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>e_max = max|θ_RDC - θ_ref| maksimal σ_spec.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil data 24 titik CW lalu ulangi CCW; hitung rata-rata error, selisih hysteresis, dan pastikan seluruh titik lolos toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pedestal radar lulus uji bila kesalahan puncak di bawah ±2 menit busur dan hysteresis mekanis di bawah 0,3 menit busur pada seluruh 24 titik. Latihan: Mengapa pengujian hanya di 4 titik kardinal tidak memadai (gagal menangkap galat harmonisa 2θ).</p>
  <h4>Batas Cakupan</h4><p>Prosedur khusus penerimaan akhir radar; pemeliharaan rutin dibahas di Bab 17E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji bangku pada Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menguji akurasi hanya dalam kondisi diam tanpa menguji error pelacakan saat antena berputar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aplikasi pada Mesin CNC, Spindel, dan Meja Putar Indeks</h2></summary>
<p><strong>Catatan:</strong> Membahas keunggulan resolver brushless di lingkungan oli/vibrasi, komutasi FOC motor PMSM, dan keselamatan fungsional.</p>
  <details>
  <summary><h3>A. Ketahanan Resolver terhadap Oli, Coolant, dan Getaran Potong</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemilihan resolver tanpa optik pada mesin perkakas lingkungan berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan ketangguhan fisik segel mekanis terhadap kontaminasi industri.</p>
  <h4>Poin bahasan</h4><p>Tidak memakai piringan kaca rentan retak atau berkabut [S1]; beroperasi mantap pada getaran potong tinggi dan suhu -40 °C s.d. +125 °C [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>IP67/IP68 sealed housing; tanpa komponen optik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelas proteksi selubung, material pelapis konektor kedap cairan, dan rating getaran datasheet sebelum dipasang pada spindel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spindel pemesinan logam dengan semprotan cairan pendingin aktif tetap membaca posisi sudut andal memakai resolver brushless tersegel. Latihan: Sebutkan 2 titik kegagalan umum pemasangan kabel resolver CNC (konektor kendor dan selubung getas kena oli).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi encoder optis/magnetis (ranah Bidang 02).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan ketahanan suhu dasar dari Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan bodi kedap IP67 tetapi membiarkan sambungan konektor kabel terbuka terhadap cipratan coolant.</p>
  </details>
  <details>
  <summary><h3>B. Umpan Balik Posisi Rotor untuk Komutasi Motor FOC/PMSM</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan sudut listrik resolver N-pole ke sudut medan magnet rotor motor sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung konversi sudut mekanis poros menjadi sudut listrik komutasi vektor.</p>
  <h4>Poin bahasan</h4><p>Kontrol berorientasi medan (FOC) menuntut posisi absolut rotor akurat [S1]; resolver multi-kutub menyamai pasangan kutub motor [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>θ_elec = (P / 2) · θ_mech + θ_offset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jumlah kutub P motor; setel offset nol dengan memutar rotor menggunakan arus DC lemah pada fasa U–V; simpan offset ke drive.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor servo CNC 8-kutub (P/2 = 4) dipasangkan resolver 4-speed agar sudut listrik terbaca 1:1 tanpa pembagian perangkat lunak. Latihan: Hitung sudut listrik untuk putaran mekanis 30° pada motor 6-kutub (hasil: 90° listrik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada akuisisi sudut komutasi; algoritma kontrol arus PI/PWM di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan batas tracking rate tinggi AD2S1210 dari Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Salah mengisi konstanta offset nol resolver sehingga motor bergetar atau memacu torsi berlebih tanpa kontrol.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Skala Meja Putar CNC dan Resolusi Tepi Linier</h3></summary>
  <p><strong>Catatan:</strong> Mengubah keluaran sudut 16-bit menjadi jarak langkah busur di tepi meja kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengevaluasi kecukupan resolusi digital terhadap toleransi benda kerja.</p>
  <h4>Poin bahasan</h4><p>Resolusi 16-bit membagi 360° menjadi 65.536 langkah (19,8 detik busur) [S1]; resolusi tepi berbanding lurus dengan radius meja [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Δs = R_table · (2π / 2^N) (mm per LSB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah 1 LSB sudut ke radian lalu kalikan radius meja putar; bandingkan terhadap toleransi pemesinan benda kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada meja putar diameter 500 mm (R = 250 mm), resolusi 16-bit menghasilkan langkah linier tepi meja sekitar 0,024 mm. Latihan: Hitung langkah tepi linier bila diameter meja 1.000 mm pada 16-bit (hasil: 0,048 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya resolusi elektrik; ketelitian akhir tetap dibatasi kelonggaran roda gigi cacing.</p>
  <h4>Keterkaitan</h4><p>Berlandaskan rumus kuantisasi 1 LSB Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resolusi tepi elektrik dengan presisi pemotongan tanpa memperhitungkan backlash mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Termal dan Pergeseran Resistansi Belitan Spindel</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak pemanasan kerja motor terhadap impedansi belitan dan fase sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memastikan rangkaian eksitasi dan batas ambang DOS toleran terhadap perubahan suhu.</p>
  <h4>Poin bahasan</h4><p>Resistansi kawat tembaga naik sekitar 0,393% per °C [S1]; pemanasan spindel 60–90 °C mengubah amplitudo arus eksitasi dan sedikit menggeser fasa [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>R(T) = R_20 · [1 + 0,00393 · (T - 20)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur impedansi dan amplitudo sinyal resolver pada kondisi dingin (20 °C) dan setelah pemanasan kerja penuh (85 °C); atur margin ambang DOS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan suhu 65 °C meningkatkan resistansi tembaga sebesar 25,5% (mis. dari 40 Ω menjadi 50,2 Ω). Latihan: Hitung resistansi baru jika R_20 = 68 Ω dan suhu naik ke 100 °C (hasil: 89,4 Ω).</p>
  <h4>Batas Cakupan</h4><p>Hanya kompensasi elektrik belitan; pemuaian geometris mekanis rumah spindel di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas termal komponen Bab 1E dengan keandalan lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang alarm DOS terlalu ketat pada suhu ruang sehingga memicu false trip saat mesin panas.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Keselamatan Fungsional dan Deteksi Putus Kabel</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sinyal diagnostik LOS/DOS/LOT ke relai keselamatan E-stop CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang respons penghentian terkendali ketika terjadi kerusakan kabel.</p>
  <h4>Poin bahasan</h4><p>Pemutusan kawat umpan balik dapat menyebabkan motor servo melaju liar (runaway) [S1]; diagnostik AD2S1210 memicu interupsi cepat [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Latency fault → E-stop di bawah 10 ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sambungkan jalur kesalahan aktif-rendah ke PLC keselamatan; uji reaksi penghentian dengan mencabut konektor uji pada kecepatan rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Deteksi putus kabel sinus memicu sinyal LOS seketika sehingga inverter memutus torsi dan mengaktifkan rem mekanis sumbu dalam waktu kurang dari 10 ms. Latihan: Jelaskan bahaya menonaktifkan alarm DOS selama jam produksi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada respons deteksi kesalahan sensor; sertifikasi SIL mesin utuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan flag diagnostik Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan alarm perangkat lunak dimatikan (bypass) saat muncul warning DOS berulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Integritas Sinyal, Perisai Kabel, dan Desain PCB Campuran</h2></summary>
<p><strong>Catatan:</strong> Membahas pengelompokan twisted-pair, filter depan anti-EMI, pemisahan ground analog/digital, dan validasi Lissajous.</p>
  <details>
  <summary><h3>A. Topologi Twisted-Pair Berpelindung Tiga Pasangan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan aturan pengelompokan pasangan kawat diferensial untuk menekan kopling magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun spesifikasi kabel standar bagi sinyal eksitasi, sinus, dan cosinus.</p>
  <h4>Poin bahasan</h4><p>Pasangan wajib dipilin terpisah: (EXC+, EXC-), (SIN+, SIN-), (COS+, COS-) [S5]; setiap pasangan dibungkus perisai foil/jalinan [S5].</p>
  <h4>Definisi &amp; notasi</h4><plebih dari 3 × Twisted Shielded Pair (TSP) + overall braid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa diagram kabel agar tidak ada kawat silang antar-pasangan; pertahankan jarak pisah dari kabel daya inverter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengelompokan terpisah membatalkan medan induksi bersama 50/60 Hz dan PWM inverter yang mengimbaskan tegangan diferensial palsu. Latihan: Apa akibatnya bila kawat SIN+ dan COS+ terpilin bersama dalam satu pasangan.</p>
  <h4>Batas Cakupan</h4><p>Aturan umum kabel analog diferensial frekuensi menengah 400 Hz–20 kHz.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan ground satu titik di Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kabel pita datar tak terpilin untuk menyalurkan sinyal mV resolver.</p>
  </details>
  <details>
  <summary><h3>B. Filter RC Pasif Diferensial dan Pencocokan Kanal</h3></summary>
  <p><strong>Catatan:</strong> Merancang filter lolos-rendah depan guna meredam derau switching PWM tanpa menggeser fasa berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung nilai R dan C dengan frekuensi potong minimal 10× frekuensi pembawa.</p>
  <h4>Poin bahasan</h4><p>Filter depan melindungi masukan RDC dari derau frekuensi MHz inverter [S5]; toleransi kapasitor kedua kanal wajib cocok 1% agar simetri tetap terjaga [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>f_c = 1 / (2π · R · C) minimal 10 × f_ex.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan f_c sekitar 100–150 kHz untuk eksitasi 10 kHz; pilih resistor 0,1% dan kapasitor keramik C0G/NP0 toleransi 1%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai R = 1 kΩ dan C = 1,5 nF menghasilkan f_c = 106,1 kHz yang efektif menekan derau PWM dengan pergeseran fasa hanya sekitar 5,4° pada 10 kHz. Latihan: Hitung f_c jika R = 1 kΩ dan C = 10 nF (hasil: 15,9 kHz — terlalu dekat dengan 10 kHz!).</p>
  <h4>Batas Cakupan</h4><p>Hanya filter pasif orde satu; rangkaian aktif lebih kompleks di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas pergeseran fasa yang dibahas di Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor X7R bertoleransi lebar yang mengubah nilai terhadap tegangan dan suhu.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Ground Analog (AGND) dan Digital (DGND) di PCB</h3></summary>
  <p><strong>Catatan:</strong> Menata letak bidang tanah bintang guna mencegah arus balik clock SPI mencemari sinyal mV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang zonasi PCB campuran antara tahap eksitasi daya, input analog, dan digital.</p>
  <h4>Poin bahasan</h4><p>Arus balik 200 mA driver AD8662 dan switching SPI tidak boleh melewati bidang sinyal sinus/cosinus [S5]; satukan AGND/DGND di satu titik bintang tepat di bawah IC RDC [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_noise = I_return_dig × Z_ground.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi PCB menjadi zona daya/driver, zona input analog sensitif, dan zona digital SPI; sambungkan bidang tanah melalui satu jembatan bintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memisahkan arus balik 200 mA dari bidang pengukuran mV menjaga lantai derau tetap di bawah resolusi kuantisasi 16-bit. Latihan: Sebutkan 1 kesalahan layout yang sering muncul pada konektor dekat jalur SPI (jalur clock menyilang di bawah SIN/COS).</p>
  <h4>Batas Cakupan</h4><p>Panduan praktis layout 2–4 lapis; simulasi EM 3D penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melindungi kinerja buffer CN-0192 dari Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menarik jalur sinyal SPI berkecepatan tinggi tepat di bawah pasangan diferensial sinus/cosinus.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Lonjakan ESD/EFT dan Jarak Pisah Kabel Daya VFD</h3></summary>
  <p><strong>Catatan:</strong> Menentukan komponen klem transien dan aturan jalur kabel guna mencegah kerusakan input RDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memasang dioda proteksi berkapasitansi rendah serta jarak pisah fisik yang aman.</p>
  <h4>Poin bahasan</h4><p>Dioda TVS/Schottky membatasi lonjakan tegangan agar masuk ke rel suplai [S5]; pisahkan kabel sinyal resolver minimal 20 cm dari kabel PWM VFD [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pisah fisik minimal 20 cm dari kabel daya 400 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang dioda klem di dekat konektor masukan sebelum filter RC; silangkan jalur sinyal dan daya secara tegak lurus 90° bila terpaksa berpotongan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemisahan fisik 20 cm menekan kopling kapasitif dari dv/dt tinggi kabel motor inverter hingga puluhan desibel. Latihan: Mengapa dioda proteksi berkapasitansi besar tidak cocok di frekuensi 20 kHz (menimbulkan distorsi fasa/amplitudo).</p>
  <h4>Batas Cakupan</h4><p>Perlindungan transien papan elektronik; proteksi sambaran petir eksternal di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga kestabilan sinyal pada mesin CNC Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengikat kabel resolver menempel rapat dengan kabel daya motor tiga-fasa di satu tray yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Integritas Sinyal Menggunakan Pola Lissajous X–Y</h3></summary>
  <p><strong>Catatan:</strong> Mengukur simetri amplitudo, distorsi harmonisa, dan kesesuaian fasa dengan osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mendiagnosis kelainan sinyal dari bentuk lingkaran atau elips tampilan X–Y.</p>
  <h4>Poin bahasan</h4><p>Masukan kanal X = SIN dan Y = COS pada mode X–Y osiloskop [S5]; sistem ideal membentuk lingkaran bulat konsentris sempurna [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran: A_sin = A_cos & Δφ = 0°; Elips: galat fasa/amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan probe diferensial (jangan single-ended grounded); putar poros 360° sambil merekam jejak X–Y dan ukur THD spektrum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bentuk elips miring 45° langsung menunjukkan pergeseran fasa antar-kanal, sedangkan elips tegak/datar menandakan ketidakseimbangan amplitudo rasio. Latihan: Apa bentuk tampilan X–Y jika kabel saluran sinus putus total (garis lurus mendatar pada Y).</p>
  <h4>Batas Cakupan</h4><p>Pengujian visual laboratorium awal sebelum uji akurasi autokolimator.</p>
  <h4>Keterkaitan</h4><p>Mendeteksi kesalahan mekanis dan rasio dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang probe osiloskop ground-klip langsung ke kawat SIN- diferensial sehingga menimbulkan korsleting ke tanah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengukuran, Pengujian Diagnostik, dan Pemecahan Masalah</h2></summary>
<p><strong>Catatan:</strong> Menyediakan panduan sistematis pemeriksaan belitan, isolasi megger tegangan rendah, serta isolasi gangguan lapangan.</p>
  <details>
  <summary><h3>A. Pengujian Resistansi DC dan Isolasi Megger Tegangan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kontinuitas kawat, korsleting antar-lilitan, dan kebocoran isolasi bodi secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih tegangan uji isolasi yang aman bagi email kawat halus resolver.</p>
  <h4>Poin bahasan</h4><p>Uji kesimetrian resistansi kedua belitan stator dalam toleransi ±1% [S6]; isolasi diukur pada 50–100 V DC (jangan memakai megger 1 kV pada resolver sinyal rendah) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>R_iso minimal 100 MΩ @ 50–100 V DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lepas kabel dari RDC; ukur R_rotor, R_sin, dan R_cos dengan ohmmeter presisi; lakukan uji isolasi ke rangka bodi logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembacaan stator 68,2 Ω dan 68,0 Ω serta rotor 42,1 Ω membuktikan belitan simetris dan sehat; R_iso terbaca 500 MΩ pada 100 V DC. Latihan: Jelaskan bahaya menguji resolver CNC dengan megger 1.000 V (menembus lapisan email tipis).</p>
  <h4>Batas Cakupan</h4><p>Pengujian dalam kondisi lepas daya dan kabel terisolasi penuh dari rangkaian elektronik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat sebelum menyambung unit baru atau pasca-banjir/lembab.</p>
  <h4>Kesalahan umum</h4><p>Menguji tahanan isolasi menggunakan megger tegangan tinggi standar motor induksi.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Salah Sambung Kabel dan Pembalikan Polaritas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola kesalahan pembacaan sudut akibat pertukaran pasangan kawat di konektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan gejala sudut terbalik atau loncat 90° langsung ke kawat tertukar.</p>
  <h4>Poin bahasan</h4><p>Tukar SIN dan COS mengubah θ menjadi 90° - θ [S6]; pembalikan polaritas satu fasa membalik arah hitung sudut [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Swap SIN↔COS → θ_out = 90° - θ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Putar poros perlahan +90° CCW; periksa apakah sudut digital naik +90°; bila turun atau melompat kuadran, telusuri urutan pin konektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika nilai sudut terbaca mundur saat poros diputar maju, penyebab tersering adalah polaritas S1–S3 atau SIN+/SIN- terbalik di terminal. Latihan: Tentukan hasil pembacaan saat θ = 30° bila kawat SIN dan COS tertukar (hasil: 60°).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pemasangan awal atau setelah penggantian konektor.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konvensi polaritas standar Bab 1F.</p>
  <h4>Kesalahan umum</h4><p>Langsung memvonis resolver rusak dan menggantinya sebelum memeriksa urutan pin kabel.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Keausan Sikat dan Lonjakan Derau Kontak</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jitter tegangan amplop pada unit synchro/resolver tipe bersikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memisahkan gejala gangguan mekanis sikat dari kerusakan papan elektronik.</p>
  <h4>Poin bahasan</h4><p>Degradasi permukaan cincin geser dan pegas sikat menimbulkan penurunan tegangan sesaat [S2]; tampak jelas pada osiloskop saat putaran lambat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV_spike terdeteksi pada selubung AC saat putar manual pelan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan osiloskop ke keluaran sinyal; putar poros perlahan dengan tangan; perhatikan kedipan atau drop tajam pada puncak amplop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada unit TX tua bersikat, ditemukan drop tegangan tajam 30% berulang tiap 360° yang mengindikasikan satu titik kotor di cincin geser. Latihan: Sebutkan 1 tindakan yang dilarang pada cincin geser (menyemprot pelumas oli berminyak).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi varian bersikat; unit brushless tidak mengalami keausan karbon.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan batas deadband gesekan di Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan minyak pelumas kontak yang justru menarik debu karbon dan memperburuk percikan.</p>
  </details>
  <details>
  <summary><h3>D. Pohon Keputusan (Fault Tree) Alarm LOS, DOS, dan LOT</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur diagnostik cepat dari kombinasi ketiga flag perangkat keras RDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengisolasi sumber masalah (kabel, eksitasi, atau mekanis) dalam beberapa menit.</p>
  <h4>Poin bahasan</h4><p>LOS aktif menunjukkan putusnya kabel atau matinya eksitasi [S1]; DOS aktif menunjukkan klipping/amplitudo melenceng [S1]; LOT aktif saat kecepatan berlebih atau pergeseran fasa ekstrem [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>LOS=1 → cek eksitasi/putus; DOS=1 → cek gain/klipping; LOT=1 → cek rpm/phase.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca kombinasi status pin/register; ukur tegangan di terminal masukan RDC; lacak hulu ke hilir dari catu daya hingga sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila DOS aktif terus-menerus tanpa LOS saat putar penuh, periksa rasio transformasi yang berlebih (klipping) atau perbedaan amplitudo antar-kanal. Latihan: Sebutkan dua kemungkinan penyebab bila ketiga alarm menyala bersamaan (power supply RDC jatuh atau kabel utama lepas).</p>
  <h4>Batas Cakupan</h4><p>Khusus IC keluarga AD2S12xx; nama flag mungkin berbeda pada merek lain.</p>
  <h4>Keterkaitan</h4><p>Implementasi praktis teori Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol reset berulang kali di panel mesin tanpa memeriksa akar sinyal analog.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Bangku Akurasi 24 Titik dengan Meja Indeks</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan protokol kalibrasi ulang dan sertifikasi akurasi sudut pasca-perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengolah data pengukuran CW dan CCW untuk menghitung error puncak-ke-puncak.</p>
  <h4>Poin bahasan</h4><p>Bandingkan pembacaan RDC terhadap meja indeks presisi atau autokolimator di 24 titik tiap 15° [S6]; catat selisih hysteresis arah balik [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>e_i = θ_RDC(i) - θ_ref(i), i = 0°, 15°, ..., 345°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan satu putaran penuh searah jarum jam (CW) catat deviasi, lalu putar balik CCW di titik sama; plot kurva kesalahan terhadap sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rekapitulasi 24 titik menunjukkan error maksimum +2,1' dan -1,8' (total peak-to-peak 3,9') dengan hysteresis rata-rata 0,2'. Latihan: Berapa jarak sudut antar-titik bila ditingkatkan menjadi 36 titik uji (hasil: 10°).</p>
  <h4>Batas Cakupan</h4><p>Pengujian laboratorium suhu ruang; uji thermal soak dilakukan terpisah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi radar Bab 13F dan pembuatan LUT Bab 7F.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya 4 titik kardinal sehingga gagal mendeteksi kesalahan periodik harmonisa kedua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Integrasi Sistem, Standar Uji, dan Keselamatan Kerja</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan spesifikasi kelas presisi, prosedur aman 115 V 400 Hz, redundansi kanal ganda, dan pemeliharaan prediktif.</p>
  <details>
  <summary><h3>A. Klasifikasi Kelas Presisi dan Standar Tegangan Referensi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan toleransi sudut standar industri/militer serta kecocokan tegangan 26 V vs 115 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih kelas presisi dan rating tegangan yang tepat sesuai aplikasi.</p>
  <h4>Poin bahasan</h4><p>Kelas akurasi standar umum mencakup ±1', ±3', ±7', dan ±10' [S6]; standar tegangan referensi meliputi 26 V (Size 08–15) dan 115 V (unit besar) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas: ±1', ±3', ±7', ±10'; V_ref: 26 V / 115 V AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan rating tegangan dan frekuensi pada pelat nama (nameplate) sebelum memberikan daya dari transformator referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Indikator sekunder di panel ruang mesin cukup memakai Size 11 kelas ±7', sementara antena radar penjejak menuntut kelas ±1'. Latihan: Jelaskan risiko fatal memasang unit 26 V ke suplai 115 V (saturasi seketika dan kebakaran belitan).</p>
  <h4>Batas Cakupan</h4><p>Standar penamaan komponen legacy; detail standar militer lengkap merujuk dokumen pabrikan.</p>
  <h4>Keterkaitan</h4><p>Acuan awal pemilihan perangkat pada studi kasus Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur suku cadang berlabel 115 V dengan unit 26 V karena bentuk fisiknya mirip.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Kerja Aman pada Rangkaian Eksitasi 115 V / 400 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kaidah keselamatan kelistrikan tegangan berbahaya pada sistem synchro kapal/pesawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjalankan protokol LOTO dan pengujian isolasi sebelum menyentuh terminal.</p>
  <h4>Poin bahasan</h4><p>Tegangan AC 115 V pada frekuensi 400 Hz berbahaya secara fisiologis bagi tubuh manusia [S6]; wajib isolasi penuh dan prosedur lockout-tagout (LOTO) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO wajib; verifikasi bebas tegangan sebelum inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matikan pemutus sumber; pasang gembok LOTO; ukur tegangan antar-terminal dan ke ground dengan multimeter kategori aman sebelum membongkar kawat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel uji synchro kapal 115 V / 400 Hz wajib dilengkapi tutup akrilik berinterlock dan lampu indikator daya aktif yang jelas. Latihan: Sebutkan 2 perbedaan bahaya antara sirkuit resolver 3,15 V dan synchro 115 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur keselamatan tegangan tinggi transmisi tenaga listrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi payung keselamatan bagi seluruh bab pengujian (Bab 5, 11, 16).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan seluruh kabel synchro seaman kabel sinyal sensor 3–5 V.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Redundansi Kanal Ganda (Dual-Channel Resolver)</h3></summary>
  <p><strong>Catatan:</strong> Merancang perbandingan dua sensor independen untuk aplikasi berisiko tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menetapkan ambang diskrepansi trip yang memicu mode aman sistem.</p>
  <h4>Poin bahasan</h4><p>Dua resolver dan dua IC AD2S1210 terpisah melaporkan posisi paralel ke mikrokontroler pengawas [S1]; deteksi cepat kegagalan tunggal tanpa kehilangan kendali [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>|θ_ch1 - θ_ch2| maksimal ε_trip (ambang selisih aman).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan sumber eksitasi kedua kanal agar tidak ada titik kegagalan tunggal (single point of failure); bandingkan data setiap siklus kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem kemudi atau sumbu kritis menetapkan batas trip 0,5°; selisih mendadak melebihi ambang langsung mengaktifkan mode fail-safe. Latihan: Mengapa memakai satu buffer eksitasi bersama untuk dua kanal merusak tujuan redundansi.</p>
  <h4>Batas Cakupan</h4><p>Hanya level arsitektur sensor; voting tiga kanal (TMR) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan keselamatan fungsional CNC Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kedua jalur kabel kanal pada satu bundel selongsong yang rentan terpotong bersamaan.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Wiring Diagram, Pelabelan, dan Checksum LUT</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ketertelusuran konfigurasi listrik dan parameter firmware untuk pemeliharaan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun catatan revisi sistem guna mencegah kekeliruan saat penggantian suku cadang.</p>
  <h4>Poin bahasan</h4><p>Setiap papan RDC wajib memiliki catatan f_ex, resolusi bit, offset nol, dan checksum LUT [S6]; label permanen R1–R2 dan S1–S4 tahan oli [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi: Model + f_ex + N-bit + Offset + LUT_CRC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cetak label tahan pelarut pada kedua ujung kabel; arsipkan parameter kalibrasi ke server pemeliharaan beserta nomor seri papan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat papan kendali CNC diganti baru, teknisi langsung mengunduh parameter resolusi 14-bit dan checksum tabel LUT asli tanpa kalibrasi ulang meja dari nol. Latihan: Sebutkan 3 parameter wajib ditulis pada kartu log perawatan papan RDC.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada manajemen teknis lapangan; sistem ERP pabrik di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hasil kalibrasi LUT Bab 7F.</p>
  <h4>Kesalahan umum</h4><p>Mengganti modul RDC rusak dengan unit default tanpa menyalin ulang konfigurasi offset nol.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan Prediktif Berbasis Tren Amplitudo dan Flag DOS</h3></summary>
  <p><strong>Catatan:</strong> Memantau perubahan bertahap kesehatan sensor untuk menjadwalkan perbaikan sebelum rusak total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan penurunan tegangan amplop sinyal sebagai indikator awal kelelahan kabel.</p>
  <h4>Poin bahasan</h4><p>Rekam nilai puncak sqrt(sin²+cos²) dan frekuensi kejadian DOS periodik [S1]; degradasi perlahan menandakan kabel lentur mulai retak atau bantalan aus [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tren V_env(t) di bawah 0,90 · V_nom → jadwal inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan statistik amplop mingguan dari register RDC; buat peringatan pemeliharaan dini saat deviasi menyentuh 10% dari nilai awal sehat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penurunan amplitudo bertahap dari 3,15 V ke 2,82 V selama enam bulan memicu inspeksi kabel rantai tarik mesin sebelum terjadi putus total (LOS). Latihan: Hitung batas tegangan peringatan 90% untuk nominal 2,50 V RMS (hasil: 2,25 V RMS).</p>
  <h4>Batas Cakupan</h4><p>Analisis tren sederhana berbasis data operasional RDC.</p>
  <h4>Keterkaitan</h4><p>Mengurangi waktu henti tak terencana dibanding perawatan reaktif.</p>
  <h4>Kesalahan umum</h4><p>Baru mengganti kabel setelah mesin berhenti darurat di tengah proses produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Perbandingan Teknologi, Tren Modern, dan Studi Kasus Sintesis</h2></summary>
<p><strong>Catatan:</strong> Menutup buku dengan matriks keputusan rekayasa, tren demodulasi perangkat lunak DSP/FPGA, dan dua studi kasus desain penuh.</p>
  <details>
  <summary><h3>A. Matriks Keputusan: Synchro vs Resolver vs Multispeed</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jumlah konduktor, ketersediaan IC antarmuka, biaya, dan batas presisi puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur optimal untuk proyek baru maupun retrofit sistem lama.</p>
  <h4>Poin bahasan</h4><p>Synchro (3-kawat stator) kuat di instalasi radar warisan [S2]; resolver (4-kawat) unggul untuk desain baru berkat IC RDC tunggal murah [S1]; multispeed mencapai akurasi detik busur [S6].</p>
  <h4>Definisi &amp; notasi</h4><plebih dari 3-wire (synchro) vs 4-wire (resolver) vs dual-speed.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai 4 kriteria utama: akurasi target, ketersediaan suku cadang, jumlah kabel, dan dukungan IC modern sebelum menetapkan pilihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk perancangan meja putar CNC baru, resolver brushless + AD2S1210 jauh lebih ekonomis dan ringkas dibanding membangun sistem synchro plus Scott-T. Latihan: Sebutkan 1 situasi di mana synchro tetap dipilih dibanding resolver (penggantian langsung sistem radar kapal lama).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan internal keluarga elektromagnetik; tidak membahas encoder optis.</p>
  <h4>Keterkaitan</h4><p>Menyintesis pengetahuan Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih synchro baru untuk mesin modern semata-mata karena kebiasaan desain masa lalu.</p>
  </details>
  <details>
  <summary><h3>B. Demodulasi Digital Berbantuan DSP/FPGA Tanpa IC RDC Khusus</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan tren pembangkitan eksitasi PWM terfilter dan demodulasi koheren di perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami prasyarat kecepatan sampling ADC dan manajemen fasa pada solusi berbasis DSP.</p>
  <h4>Poin bahasan</h4><p>Alternatif IC khusus menggunakan mikrokontroler/DSP dengan ADC cepat [S1]; tetap memerlukan tahap driver arus tinggi eksternal seperti konsep CN-0192 [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>f_sample minimal 8 × f_ex (sampling koheren).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinkronkan pemicu konversi ADC tepat pada puncak gelombang pembawa atau lakukan korelasi sinus/cosinus perangkat lunak setiap siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada frekuensi eksitasi 10 kHz, DSP menjalankan sampling koheren 80–160 kSPS per kanal untuk mengekstrak amplop sudut dengan biaya komponen lebih rendah. Latihan: Hitung periode sampling ADC jika f_sample = 100 kSPS (hasil: 10 µs).</p>
  <h4>Batas Cakupan</h4><p>Konsep arsitektur; implementasi kode assembly/VHDL detail di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Membandingkan solusi fleksibel DSP terhadap kepraktisan IC AD2S1210 di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira penggunaan DSP meniadakan kebutuhan penguat buffer arus eksitasi dan filter depan.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 1: Umpan Balik Azimuth Antena Radar 400 Hz</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan pemilihan CX Size 23, kabel perisai 40 m, trafo Scott-T, dan SDC 14-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa anggaran kesalahan (error budget) total agar memenuhi batas ±2 menit busur.</p>
  <h4>Poin bahasan</h4><p>Memadukan kekuatan EMI analog kabel synchro 400 Hz [S3], isolasi galvanik Scott-T [S3], dan tracking SDC 14-bit (1 LSB = 1,32') [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Target akurasi total maksimal ±2,0' @ 26 V, 400 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan secara RSS (root sum square) galat sensor, trafo Scott-T, kabel, dan kuantisasi SDC; verifikasi hasil di bawah target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gabungan galat CX (±1,0'), Scott-T (±0,4'), dan SDC 14-bit (±1,32') memberi estimasi RSS √(1,0²+0,4²+1,32²) = 1,70 menit busur (lolos batas ±2,0'). Latihan: Hitung RSS jika galat sensor naik menjadi ±1,5' (hasil: 2,04' — melewati batas).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus konseptual tingkat sistem; gambar mekanis pedestal di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori Bab 2, 8, 9, 13, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh error secara linier pesimistis atau melupakan drop tegangan kabel 40 m.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 2: Meja Putar CNC Presisi 10 kHz dengan AD2S1210</h3></summary>
  <p><strong>Catatan:</strong> Merancang rantai lengkap resolver brushless pancake, buffer AD8662, filter RC, dan LUT 360 titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun spesifikasi desain siap rakit untuk resolusi 16-bit dan keterulangan ±0,8'.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan AD2S1210 [S1], buffer arus 200 mA CN-0192 [S5], filter depan f_c ~106 kHz [S5], serta tabel koreksi digital [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Target: 16-bit (19,8"); f_ex = 10 kHz; repeat ±0,8'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan impedansi resolver, validasi arus buffer, hitung R/C filter cocok kanal, pisahkan AGND/DGND, dan jalankan uji 24 titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain meja diameter 500 mm mencapai langkah linier tepi 0,024 mm, proteksi putus kabel LOS instan, dan akurasi pasca-LUT ±0,8 menit busur. Latihan: Sebutkan 2 uji terakhir yang wajib lolos sebelum rilis (uji pola Lissajous dan uji thermal soak).</p>
  <h4>Batas Cakupan</h4><p>Panduan desain sistem kelistrikan; pemrograman NC/G-code di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori Bab 6, 7, 10, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jalur ground arus penggerak 200 mA langsung ke dekat pin referensi analog ADC/RDC.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pra-Rilis dan Jembatan ke Sensor Bidang Lain</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan checklist verifikasi 10 parameter kritis sebelum menyerahkan rancangan ke produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memvalidasi kelengkapan spesifikasi teknis dan batas keselamatan akhir.</p>
  <h4>Poin bahasan</h4><p>Verifikasi mencakup f_ex, V_ex, rasio K, arus driver, perisai kabel, ambang LOS/DOS/LOT, tracking rate, isolasi, ground bintang, dan thermal soak [S1][S5][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist: 10 parameter wajib lulus pra-produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau setiap butir verifikasi dengan bukti hasil pengukuran laboratorium; arsipkan pada berkas dokumentasi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem tidak boleh dirilis bila uji suhu ekstrem (-40 °C hingga +125 °C) belum divalidasi untuk unit aplikasi luar ruang. Latihan: Sebutkan topik sensor posisi digital lanjutan yang dipelajari di Bidang 02 (encoder rotary optis dan magnetis).</p>
  <h4>Batas Cakupan</h4><p>Menutup cakupan Buku 21 dan mengarahkan transisi menuju rumpun motor induksi (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Jembatan resmi penutup rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengujian batas suhu dan keselamatan arus bocor saat jadwal rilis mendesak.</p>
  </details>
</details>

<details>
<summary><h2>Sumber Acuan Utama</h2></summary>
<ul>
<li><strong>[S1]</strong> Analog Devices (2021). <em>AD2S1210: Variable Resolution, 10-Bit to 16-Bit R/D Converter with Reference Oscillator (Rev. B)</em>. Data Sheet. <a href="https://www.analog.com/media/en/technical-documentation/data-sheets/ad2s1210.pdf">https://www.analog.com/media/en/technical-documentation/data-sheets/ad2s1210.pdf</a></li>
<li><strong>[S2]</strong> Analog Devices. <em>Synchro and Resolver Conversion Handbook — Chapter 1: Synchros and Resolvers</em>. Technical Design Handbook. <a href="https://www.analog.com/media/en/training-seminars/design-handbooks/synchro-resolver-conversion/Chapter1.pdf">https://www.analog.com/media/en/training-seminars/design-handbooks/synchro-resolver-conversion/Chapter1.pdf</a></li>
<li><strong>[S3]</strong> Analog Devices. <em>Synchro and Resolver Conversion Handbook — Chapter 3: Synchro and Resolver to Digital Conversion</em>. Technical Design Handbook. <a href="https://www.analog.com/media/en/training-seminars/design-handbooks/synchro-resolver-conversion/Chapter3%20.pdf">https://www.analog.com/media/en/training-seminars/design-handbooks/synchro-resolver-conversion/Chapter3%20.pdf</a></li>
<li><strong>[S4]</strong> Analog Devices. <em>Synchro and Resolver Conversion Handbook — Chapter 4: Digital to Synchro/Resolver Conversion</em>. Technical Design Handbook. <a href="https://www.analog.com/media/en/training-seminars/design-handbooks/synchro-resolver-conversion/Chapter4.pdf">https://www.analog.com/media/en/training-seminars/design-handbooks/synchro-resolver-conversion/Chapter4.pdf</a></li>
<li><strong>[S5]</strong> Analog Devices. <em>CN-0192: Resolver-to-Digital Converter Circuit Note (AD8662 Excitation Buffer)</em>. Reference Design. <a href="https://www.analog.com/media/en/reference-design-documentation/reference-designs/CN0192.pdf">https://www.analog.com/media/en/reference-design-documentation/reference-designs/CN0192.pdf</a></li>
<li><strong>[S6]</strong> Moog Components Group. <em>Synchro and Resolver Engineering Handbook</em>. Engineering Reference. <a href="https://u.dianyuan.com/bbs/u/79/2397721248475496.pdf">https://u.dianyuan.com/bbs/u/79/2397721248475496.pdf</a></li>
</ul>
</details>