<h1>Motor Stepper: Bipolar vs Unipolar</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Stepper motor (1.8&deg;/step, 200 steps/rev); bipolar (H-bridge) vs unipolar (center-tap); driver A4988; microstepping; torque curve; aplikasi CNC dan 3D printer. TIDAK membahas motor PMDC bersikat (Buku 15), motor servo closed-loop (Buku 17), motor AC universal (Buku 18), BLDC (Buku 19), motor linear (Buku 20), maupun synchro/resolver (Buku 21).</p>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN &bull; Cabang 03. Mesin Listrik, Motor, dan Transformator &bull; Rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus &bull; Buku 16.</p>
<p><strong>Ringkasan Arsitektur:</strong> Cetak biru standar produksi yang mengulas perbandingan kelistrikan dan mekanis stepper bipolar vs unipolar, konstruksi hybrid NEMA 17, kurva torsi&ndash;kecepatan dan resonansi, driver A4988 dan kalibrasi V_ref, teori sinus microstepping, transmisi GT2/T8/ball screw, metodologi sizing, profil gerak trapezoid/S-curve, firmware GRBL/Marlin/Klipper, uji bangku, aplikasi printer 3D dan CNC, diagnostik, hingga proyek integrasi meja linier 2-sumbu.</p>
<ul>
<li>Bab 1: Prinsip Kerja dan Klasifikasi Motor Stepper (5 subbab)</li>
<li>Bab 2: Topologi Belitan: Bipolar versus Unipolar (5 subbab)</li>
<li>Bab 3: Konstruksi Stator, Rotor, dan Geometri Gigi (5 subbab)</li>
<li>Bab 4: Sekuens Eksitasi: Wave, Full-Step, dan Half-Step (5 subbab)</li>
<li>Bab 5: Kurva Torsi–Kecepatan dan Resonansi Stepper (5 subbab)</li>
<li>Bab 6: Arsitektur Driver Bipolar dan IC A4988 (5 subbab)</li>
<li>Bab 7: Driver Unipolar, Alternatif Modern, dan Pengaturan Arus (5 subbab)</li>
<li>Bab 8: Microstepping: Teori Sinus, Akurasi, dan Torsi (5 subbab)</li>
<li>Bab 9: Transmisi Mekanis: Belt, Lead Screw, dan Ball Screw (5 subbab)</li>
<li>Bab 10: Metodologi Sizing dan Pemilihan Motor Stepper (5 subbab)</li>
<li>Bab 11: Catu Daya, Kabel, dan Pemasangan Sistem Stepper (5 subbab)</li>
<li>Bab 12: Profil Gerak: Akselerasi Trapezoid dan S-Curve (5 subbab)</li>
<li>Bab 13: Kendali Mikrokontroler dan Firmware Standar (5 subbab)</li>
<li>Bab 14: Pengukuran, Uji Bangku, dan Karakterisasi Stepper (5 subbab)</li>
<li>Bab 15: Aplikasi Printer 3D: Kinematika dan Kualitas Cetak (5 subbab)</li>
<li>Bab 16: Aplikasi Mesin CNC dan Pemosisian Presisi (5 subbab)</li>
<li>Bab 17: Motor Stepper Linier, Geared, dan Waterproof (5 subbab)</li>
<li>Bab 18: Diagnosis Kerusakan, Overheating, dan Perawatan (5 subbab)</li>
<li>Bab 19: Transisi Sistem: Kapan Beralih dari Stepper ke Closed-Loop (5 subbab)</li>
<li>Bab 20: Proyek Integrasi: Sistem Meja Linier CNC 2-Sumbu (6 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Prinsip Kerja dan Klasifikasi Motor Stepper</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gerak diskret langkah demi langkah, struktur dasar tiga tipe stepper, serta batas penerapan open-loop dibandingkan servo.</p>
  <details>
  <summary><h3>A. Konsep Gerak Diskret dan Keunggulan Sistem Open-Loop</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pulsa digital diubah menjadi sudut putar terkuantisasi tanpa sensor posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut putar dan jumlah langkah yang diperlukan untuk memindahkan sumbu sebesar sudut atau jarak tertentu.</p>
  <h4>Poin bahasan</h4><p>Korelasi satu pulsa terhadap satu langkah sudut tetap [S2]; alasan sistem open-loop hemat biaya pada printer 3D dan CNC hobby [S4]; syarat utama agar langkah tidak hilang (torsi beban di bawah pull-out torque) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah (step): perpindahan sudut diskret terkecil mode penuh; langkah hilang (missed step): kondisi rotor gagal mengikuti medan stator sehingga posisi aktual menyimpang dari hitungan pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_total = N_pulsa · θ_step (°); jumlah pulsa N_pulsa = θ_total / θ_step.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 1,8°/step (200 step/rev) menerima 1.250 pulsa penuh sehingga poros berputar 1.250 × 1,8° = 2.250° (tepat 6,25 putaran). Latihan: Hitung jumlah pulsa penuh yang dibutuhkan untuk memutar poros tepat 135°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas umpan balik encoder atau PID (dibahas lengkap pada Buku 17: Motor Servo).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi seluruh buku, khususnya Bab 2 (topologi bipolar vs unipolar) dan Bab 8 (microstepping).</p>
  <h4>Kesalahan umum</h4><p>Mengira motor stepper otomatis tahu posisi awalnya tanpa sakelar limit (homing switch).</p>
  </details>
  <details>
  <summary><h3>B. Tipe Konstruksi: VR, PM, dan Hybrid Stepper Motor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rotor reluktansi variabel, magnet permanen sederhana, dan hybrid bergigi halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keunggulan torsi, resolusi langkah, dan ukuran gigi pada tiga keluarga motor stepper.</p>
  <h4>Poin bahasan</h4><p>Struktur rotor besi lunak tanpa magnet pada Variable Reluctance (VR) [S2]; rotor silinder magnet pada Permanent Magnet (PM) seperti 28BYJ-48 [S6]; penggabungan rotor bermagnet aksial dan gigi baja 50-gigi pada Hybrid NEMA 17 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pitch gigi τ_g = 360° / N_r (°); pada hybrid 2-fasa dengan 50 gigi rotor, θ_step = 360° / (4 × 50) = 1,8°.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ_step = 360° / (m · N_r), dengan m jumlah fasa/setengah-fasa (4 untuk 2-fasa bipolar) dan N_r jumlah gigi rotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rotor hybrid memiliki N_r = 50 gigi dengan stator 2-fasa (200 step/rev, 1,8°/step) [S5]; bila N_r dinaikkan menjadi 100 gigi (varian presisi), sudut langkah penuh mengecil menjadi 360° / (4 × 100) = 0,9° (400 step/rev). Latihan: Hitung sudut langkah motor VR 3-fasa dengan 8 gigi rotor (N_s = 12, N_r = 8).</p>
  <h4>Batas Cakupan</h4><p>Fokus utama buku ini adalah motor hybrid 2-fasa 1,8°/step; motor VR 3-fasa dibahas sebatas perbandingan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1A. Menghubungkan langsung ke geometri kutub stator Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan performa torsi dan presisi motor PM murah 28BYJ-48 dengan motor hybrid NEMA 17.</p>
  </details>
  <details>
  <summary><h3>C. Sudut Langkah 1,8° versus 0,9° dan Akurasi Posisi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan resolusi sudut nominal dari akurasi posisi langkah non-kumulatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan spesifikasi akurasi ±5% langkah penuh tanpa beban dan membuktikan sifat non-kumulatifnya.</p>
  <h4>Poin bahasan</h4><p>Definisi akurasi langkah ±5% full step pada 17HS4401 [S5]; perbedaan mendasar antara galat absolut acak yang tidak menumpuk dibanding missed step [S2]; dampak beban gesek terhadap deviasi posisi diam [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi: jarak sudut antar dua posisi langkah; akurasi (non-cumulative): simpangan maksimum posisi aktual dari posisi ideal tiap langkah penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpangan maksimum sudut pada 1,8°/step ±5% = 1,8° × 0,05 = ±0,09° (tetap ±0,09° baik setelah 1 langkah maupun 10.000 langkah!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah menempuh 50 putaran (10.000 langkah penuh) tanpa beban berlebih, galat posisi motor 1,8° ±5% tetap terbatas ±0,09°, bukan ±900°. Latihan: Hitung simpangan sudut maksimum (dalam derajat) untuk motor 0,9°/step dengan akurasi ±5%.</p>
  <h4>Batas Cakupan</h4><p>Sifat non-kumulatif hanya berlaku selama motor tidak mengalami missed step atau selip kopling mekanis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1B. Terkait dengan akurasi mikrostep pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan toleransi ±5% dengan jumlah langkah total sehingga keliru menilai motor stepper tidak akurat.</p>
  </details>
  <details>
  <summary><h3>D. Torsi Tahan (Holding Torque) dan Torsi Detent</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kemampuan stepper mengunci posisi saat berarus maupun sedikit hambatan magnetik saat mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan holding torque, detent torque, dan torsi kerja dinamis pada spesifikasi NEMA 17.</p>
  <h4>Poin bahasan</h4><p>Holding torque 40 N·cm (0,40 N·m) dan detent torque 2,2 N·cm pada 17HS4401 [S5]; perilaku pegas magnetik saat rotor disimpangkan kecil dari titik setimbang [S2]; mengapa stepper panas meski dalam posisi diam [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Holding torque T_h (N·m): torsi statis maksimum saat kumparan berarus nominal tanpa berputar; detent torque T_d (N·m): torsi tarik magnet permanen tanpa arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan sinusoidal: T(δ) = T_h · sin(N_r · δ), dengan δ sudut simpangan mekanis dari posisi setimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 17HS4401 (T_h = 0,40 N·m, N_r = 50 gigi) [S5], bila beban statis memberi torsi 0,20 N·m, rotor menyimpang sebesar sin(50·δ) = 0,5 → 50·δ = 30° listrik → δ = 0,60° mekanis (sepertiga dari satu full step 1,8°!). Latihan: Hitung simpangan mekanis δ saat beban statis 0,28 N·m pada motor yang sama.</p>
  <h4>Batas Cakupan</h4><p>Model sinus mengabaikan harmonisa gigi halus dan detent torque.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1C. Menjadi dasar analisis kurva torsi–kecepatan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus motor stepper turun menjadi nol saat poros berhenti diam memegang posisi.</p>
  </details>
  <details>
  <summary><h3>E. Peta Cakupan Buku dan Perbedaan terhadap Servo/BLDC</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas bahasan Buku 16 terhadap buku tetangga dalam rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan alur belajar Bab 2–20 dan mengenali kapan wajib berpindah ke motor servo atau BLDC.</p>
  <h4>Poin bahasan</h4><p>Batas cakupan resmi: stepper 1,8°/step, bipolar vs unipolar, driver A4988, microstepping, kurva torsi, CNC &amp; printer 3D [S1][S5]; penegasan pengecualian PMDC (Buku 15), Servo (Buku 17), Universal (Buku 18), dan BLDC (Buku 19) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik peralihan arsitektur: bila aplikasi menuntut efisiensi tinggi di atas 1.000 rpm atau koreksi kesalahan posisi real-time, gunakan servo (Buku 17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur perancangan sumbu stepper: (1) target resolusi &amp; kecepatan → (2) estimasi torsi + margin 2× → (3) pilih bipolar/unipolar &amp;driver → (4) setel V_ref → (5) uji akselerasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Printer 3D kartesian dengan sumbu X/Y ringan dan kecepatan sedang (di bawah 400 rpm) cocok dengan stepper bipolar 17HS4401 + A4988, sedangkan lengan robot industri berkecepatan berubah drastis tanpa boleh kehilangan langkah wajib memakai servo closed-loop. Latihan: Sebutkan dua aplikasi yang cocok bagi stepper dan dua aplikasi yang lebih cocok bagi PMDC (Buku 15).</p>
  <h4>Batas Cakupan</h4><p>Seluruh pembahasan servo PID dan encoder rotary dibahas terpisah pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar ke perbandingan inti Bab 2: Bipolar versus Unipolar.</p>
  <h4>Kesalahan umum</h4><p>Memaksa stepper open-loop beroperasi di atas 1.500 rpm untuk beban yang seharusnya menggunakan servo atau BLDC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Topologi Belitan: Bipolar versus Unipolar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas inti judul buku: perbedaan struktural, kelistrikan, jumlah kabel, dan perbandingan torsi antara konfigurasi bipolar (H-bridge) dan unipolar (center-tap).</p>
  <details>
  <summary><h3>A. Motor Stepper Unipolar (Center-Tap, 5 atau 6 Kabel)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kerja belitan bertitik tengah agar arus hanya perlu disaklar satu arah dengan transistor sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan skema 4 sakelar low-side unipolar dan menjelaskan keterbatasan utilisasi tembaganya.</p>
  <h4>Poin bahasan</h4><p>Belitan center-tap dengan titik tengah dihubungkan ke +V suplai [S6]; kemudahan kendali memakai 4 MOSFET atau IC ULN2003 [S4]; hanya setengah kumparan tiap fasa yang aktif pada satu waktu [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Unipolar: topologi belitan dengan center-tap sehingga arah fluks dibalik dengan menyalakan salah satu paruh belitan secara bergantian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena hanya 50% tembaga slot aktif tiap saat, daya rugi tembaga P_cu pada gaya gerak magnet (MMF) sama menjadi dua kali lebih besar dibanding bipolar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 6-kabel memiliki resistansi setengah-kumparan R_half = 4,0 Ω dan arus rating 1,0 A. Daya panas per fasa aktif = 1,0² × 4,0 = 4,0 W; pada torsi setara di seluruh ruang slot yang sama, pengaktifan penuh dua paruh seri (bipolar) mampu menekan arus menjadi I / √2 = 0,707 A untuk daya panas yang sama. Latihan: Gambarkan perbedaan pengkabelan luar antara motor unipolar 5-kabel dan 6-kabel.</p>
  <h4>Batas Cakupan</h4><p>Motor unipolar 5-kabel tidak dapat diubah menjadi bipolar karena kedua center-tap disatukan di dalam casing.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1. Dibandingkan langsung dengan topologi bipolar di Subbab 2B–2C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengendalikan motor unipolar 5-kabel dengan driver H-bridge bipolar seperti A4988.</p>
  </details>
  <details>
  <summary><h3>B. Motor Stepper Bipolar (4 Kabel, Dual H-Bridge)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemanfaatan 100% belitan tembaga menggunakan pembalikan arah arus penuh oleh jembatan-H.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dua buah H-bridge untuk dua fasa bipolar dan menelusuri empat arah fluks magnet.</p>
  <h4>Poin bahasan</h4><p>Struktur dua kumparan terpisah (A+/A− dan B+/B−) pada motor 4-kabel 17HS4401 [S5]; kewajiban 8 sakelar (dua H-bridge penuh) seperti di dalam A4988 [S1]; peningkatan torsi ~40% (faktor √2) dibanding unipolar seukuran [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Bipolar: topologi belitan tanpa center-tap di mana seluruh panjang kumparan dialiri arus dua arah untuk membalik polaritas kutub stator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada batas pemanasan tembaga sama (I²R tetap): T_bipolar ≈ √2 · T_unipolar ≈ 1,414 · T_unipolar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah motor hybrid frame NEMA 17 menghasilkan holding torque 0,28 N·m dalam mode unipolar (28 N·cm), pemakaian penuh belitan sebagai bipolar (batas panas sama) menaikkan torsi tahan menjadi ≈ 0,28 × 1,414 = 0,40 N·m (40 N·cm — setara 17HS4401!). Latihan: Hitung torsi unipolar perkiraan untuk motor bipolar ber-T_h = 0,60 N·m.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan diasumsikan volume tembaga dan batas disipasi panas casing identik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A. Menjadi dasar rangkaian driver A4988 pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kabel motor 4-kabel secara acak tanpa mengecek pasangan kumparan pakai multimeter.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi 8-Kabel: Seri Bipolar, Paralel Bipolar, dan Unipolar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan fleksibilitas motor hybrid 8-kabel saat disambungkan ke driver tegangan rendah atau tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan resistansi, induktansi, dan rating arus pada sambungan seri versus paralel.</p>
  <h4>Poin bahasan</h4><p>Sambungan seri: R naik 2×, L naik 4× (keuntungan torsi kecepatan rendah, arus kecil) [S2]; sambungan paralel: R turun 1/2×, L tetap 1× (unggul untuk kecepatan tinggi, arus √2×) [S3]; tabel konversi rasio parameter [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>R_c, L_c, I_c: resistansi, induktansi, dan arus rating satu sub-kumparan tunggal motor 8-kabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seri: R_s = 2·R_c, L_s = 4·L_c, I_s = I_c / √2. Paralel: R_p = R_c / 2, L_p = L_c, I_p = √2 · I_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 8-kabel memiliki tiap sub-kumparan R_c = 1,2 Ω, L_c = 1,5 mH, dan I_c = 2,0 A. Saat disambung bipolar seri: R = 2,4 Ω, L = 6,0 mH, I = 1,41 A. Saat disambung bipolar paralel: R = 0,60 Ω, L = 1,5 mH (4× lebih cepat mengisi arus!), I = 2,83 A. Latihan: Tentukan R, L, dan I batas jika sub-kumparan motor 8-kabel memiliki R_c = 2,0 Ω, L_c = 2,0 mH, I_c = 1,0 A.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi paralel menghasilkan arus tinggi yang wajib sesuai batas maksimum driver (mis. A4988 terbatas ±2 A).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A–2B. Dipakai untuk mengoptimalkan performa rpm tinggi pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan dua sub-kumparan dengan polaritas terbalik sehingga fluks saling meniadakan dan torsi mendekati nol.</p>
  </details>
  <details>
  <summary><h3>D. Identifikasi Kabel Motor Stepper Menggunakan Multimeter</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan prosedur praktis memetakan pasangan fasa pada motor 4, 5, 6, dan 8 kabel tanpa datasheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ujung kumparan A+/A−, B+/B−, dan center-tap menggunakan ohmmeter secara cepat.</p>
  <h4>Poin bahasan</h4><p>Pengukuran resistansi untuk mengelompokkan pasangan kumparan (4-kabel) [S6]; identifikasi center-tap pada motor 6-kabel melalui rasio resistansi R vs 2·R [S6]; uji gesek mekanis (putar poros saat dua ujung dihubung-singkat) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji hubung-singkat poros: bila dua ujung yang satu kumparan dihubungkan singkat, memutar poros tangan akan terasa jauh lebih berat/seret.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada motor 6-kabel: R(COM–A1) = R(COM–A2) = R_half, sedangkan R(A1–A2) = 2 · R_half.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran motor 6-kabel menunjukkan kabel putih–merah = 3,5 Ω, putih–biru = 3,5 Ω, dan merah–biru = 7,0 Ω. Maka kabel putih pasti center-tap fasa A, sedangkan merah dan biru adalah ujung penuh fasa A (dapat dipakai bipolar dengan mengisolasi kabel putih!). Latihan: Tentukan hasil pengukuran yang diharapkan pada motor 5-kabel bila R_half = 50 Ω.</p>
  <h4>Batas Cakupan</h4><p>Kabel tak terpakai (center-tap pada motor 6-kabel yang dijadikan bipolar) wajib diisolasi rapat dan tidak boleh digabung.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2C. Kritis sebelum menyambung motor ke driver A4988 (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menyatukan kedua kabel center-tap motor 6-kabel saat mengoperasikannya dengan driver bipolar H-bridge.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Bipolar versus Unipolar untuk Proyek Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria pengambilan keputusan teknis–biaya antara unipolar dan bipolar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih topologi motor yang optimal dari aspek torsi, harga driver, kecepatan, dan kemudahan kendali.</p>
  <h4>Poin bahasan</h4><p>Kelebihan bipolar untuk CNC, printer 3D, dan ruang kompak bertorsi tinggi [S5]; kelebihan unipolar untuk edukasi, aktuator mini murah seperti 28BYJ-48 [S4]; perkembangan harga IC driver bipolar (A4988/DRV8825) yang membuat bipolar semakin dominan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator utama pemilihan: densitas torsi, kompleksitas driver, kebutuhan microstepping halus, dan kecepatan puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio torsi/berat bipolar ≈ 1,41× unipolar pada volume stator yang sama dan batas panas sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sumbu ekstruder printer 3D yang sempit dan membutuhkan dorongan filamen kuat, motor bipolar 4-kabel 17HS4401 + A4988 jauh mengungguli unipolar. Untuk katup kisi AC mini berdaya di bawah 2 W dan kecepatan lambat, unipolar 28BYJ-48 + ULN2003 lebih ekonomis. Latihan: Tentukan pilihan topologi untuk proyek pemutar panel surya mini lambat berbiaya rendah dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motor stepper 3-fasa atau 5-fasa industri.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka pembahasan struktur magnetik Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor unipolar hanya karena menganggap driver bipolar terlalu rumit, padahal modul A4988 hanya butuh dua pin STEP/DIR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konstruksi Stator, Rotor, dan Geometri Gigi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan susunan magnetik internal motor hybrid 2-fasa yang menghasilkan sudut langkah sangat kecil 1,8° dengan torsi tahan besar.</p>
  <details>
  <summary><h3>A. Susunan Kutub Stator dan Belitan Terkonsentrasi 2-Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembagian 8 kutub stator ke dalam fasa A dan fasa B serta pola gigi mikro pada ujung kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri hubungan posisi gigi stator yang bergeser seperempat pitch antar kutub bersebelahan.</p>
  <h4>Poin bahasan</h4><p>Konstruksi 8 kutub utama pada stator hybrid NEMA 17 [S2]; selisih sudut mekanis antar kutub berurutan (45°) yang dikombinasikan pergeseran 1/4 pitch gigi [S3]; arah lilitan berlawanan pada kutub pasangan A+ dan A− [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pitch gigi τ_g = 360° / 50 = 7,2°; pergeseran seperempat pitch = 7,2° / 4 = 1,8° (tepat satu full step!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi gigi kutub stator B bergeser (k + 1/4) · τ_g relatif terhadap gigi rotor saat kutub A sejajar penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor 17HS4401 (50 gigi rotor, τ_g = 7,2°) [S5], ketika gigi kutub A+ tepat segaris dengan gigi rotor (0°), gigi kutub B+ bergeser tepat 1,8° (0,25·τ_g), A− bergeser 3,6° (0,50·τ_g), dan B− bergeser 5,4° (0,75·τ_g). Latihan: Hitung pitch gigi τ_g dan pergeseran 1/4 pitch untuk motor hybrid 100 gigi rotor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pemotongan laminasi CNC pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Melandasi visualisasi eksitasi fasa pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira stator NEMA 17 memiliki 200 kumparan fisik berbeda untuk menghasilkan 200 langkah per putaran.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Rotor Hybrid: Magnet Aksial dan Dua Cangkir Baja Bergigi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana satu magnet silinder aksial membentuk 50 kutub utara di depan dan 50 kutub selatan di belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pergeseran setengah pitch gigi antara cangkir rotor utara (N) dan selatan (S).</p>
  <h4>Poin bahasan</h4><p>Penggunaan magnet permanen silinder termagnetisasi aksial di tengah poros [S2]; dua tumpukan laminasi baja 50 gigi yang diputar tepat 1/2 pitch (3,6°) satu terhadap yang lain [S3]; pengurangan fluks bocor melalui poros baja non-magnetik [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran cangkir N–S: θ_offset = τ_g / 2 = 3,6° untuk motor 50 gigi rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena cangkir S bergeser 3,6° terhadap cangkir N, ketika kutub stator A+ menarik gigi N, kutub stator A− (yang sedang berpolaritas S) juga menarik gigi S secara serempak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah poros baja non-magnetik berdiameter 5 mm menyatukan magnet aksial dengan dua tumpukan 50 gigi. Jika tumpukan depan (N) terpasang pada 0°, tumpukan belakang (S) wajib terpasang tepat pada 3,6° (bukan 0°) agar torsi tarikan N dan S saling menjumlahkan. Latihan: Tentukan sudut pergeseran N–S bila jumlah gigi rotor adalah 100 gigi.</p>
  <h4>Batas Cakupan</h4><p>Pemakaian material NdFeB vs AlNiCo di dalam rotor hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3A. Terhubung dengan torsi detent dan induktansi Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Membongkar rotor hybrid dari stator lalu memasangnya kembali sembarangan sehingga menurunkan kekuatan magnet permanen.</p>
  </details>
  <details>
  <summary><h3>C. Resistansi Fasa, Induktansi, dan Pengaruhnya pada Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dua motor NEMA 17 berdimensi sama bisa memiliki performa kecepatan tinggi yang jauh berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung konstanta waktu listrik τ = L/R dan membandingkan kecepatan potong motor induktansi rendah vs tinggi.</p>
  <h4>Poin bahasan</h4><p>Data 17HS4401: R = 1,5 Ω, L = 2,8 mH, I = 1,7 A [S5]; rumus waktu kenaikan arus di belitan induktif [S2]; hubungan induktansi rendah terhadap kemampuan bekerja di kecepatan langkah tinggi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu listrik τ = L / R (ms); waktu yang diperlukan arus mencapai 63,2% nilai V/R saat sumber DC dihubungkan tanpa chopper.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ = L / R (s). Waktu mencapai arus rating I_r pada suplai tegangan V_bb: t_rise = −(L / R) · ln[1 − (I_r · R) / V_bb].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 17HS4401 (R = 1,5 Ω, L = 2,8 mH, I_r = 1,7 A) [S5], tegangan DC murni V_r = 1,7×1,5 = 2,55 V. Jika disuplai 12 V oleh driver chopper, waktu naik arus ke 1,7 A: t_rise = −(0,0028/1,5)·ln(1 − 2,55/12) = 0,446 ms. Bila disuplai 24 V: t_rise turun menjadi 0,210 ms (2,1× lebih cepat!). Latihan: Hitung t_rise ke 1,7 A jika V_bb = 30 V.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mengabaikan GGL balik (back-EMF) rotor saat berputar kencang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2C. Menjadi kunci pemilihan tegangan suplai CNC di Bab 5 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih stepper berdasarkan resistansi tinggi dan tegangan label 12 V untuk printer 3D kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Inersia Rotor dan Perhitungan Akselerasi Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Mengkaitkan momen inersia rotor J_r dengan torsi percepatan yang dibutuhkan agar tidak selip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung torsi percepatan rotor dan menilai kecocokan rasio inersia beban terhadap rotor.</p>
  <h4>Poin bahasan</h4><p>Nilai J_r = 54 g·cm² (5,4 × 10⁻⁶ kg·m²) pada 17HS4401 [S5]; aturan pencocokan inersia beban (J_L / J_r idealnya ≤ 5–10 untuk stepper open-loop) [S2]; hubungan percepatan sudut α terhadap torsi dinamis [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Momen inersia J (kg·m²): ukuran kelembaman benda terhadap perubahan kecepatan sudut; 1 g·cm² = 10⁻⁷ kg·m².</p>
  <h4>Rumus &amp; prosedur</h4><p>T_acc = (J_r + J_L) · α (N·m); dengan α = Δω / Δt (rad/s²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 17HS4401 (J_r = 5,4 × 10⁻⁶ kg·m²) memutar beban piringan dengan J_L = 1,6 × 10⁻⁵ kg·m² (rasio J_L/J_r = 2,96, aman). Jika dipercepat dari 0 ke 300 rpm (31,4 rad/s) dalam waktu 0,05 s (α = 628 rad/s²), torsi percepatan T_acc = (5,4 + 16,0)×10⁻⁶ × 628 = 0,0134 N·m (13,4 mN·m). Latihan: Hitung T_acc bila waktu percepatan dipersingkat menjadi 0,01 s.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup torsi gesek bantalan dan gaya potong beban CNC.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3C. Terhubung langsung dengan profil akselerasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan akselerasi firmware terlalu agresif tanpa memperhitungkan inersia bed atau spindel berat.</p>
  </details>
  <details>
  <summary><h3>E. Dimensi Standar NEMA (14, 17, 23, 34) dan Pemasangan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Membaca standar ukuran muka pemasangan (mounting face) NEMA serta pola baut M3/M5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi ukuran bingkai NEMA (inci/10) ke milimeter dan memilih seri yang sesuai kebutuhan torsi.</p>
  <h4>Poin bahasan</h4><p>Aturan kode NEMA: angka × 0,1 inci (NEMA 17 = 1,7 inci ≈ 42,3 mm, jarak baut 31,0 mm, poros 5 mm D-cut pada 17HS4401) [S5]; rentang torsi umum NEMA 14 sampai NEMA 34 [S4]; pentingnya lubang bos pemusat (pilot boss) Ø22 mm [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>NEMA frame size: standar dimensi pelat muka dan jarak lubang baut (bukan standar torsi atau arus listrik!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak lubang baut persegi NEMA 17 = 31,0 mm; diameter poros = 5,0 mm dengan bidang rata (D-shaft) untuk baut set.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: NEMA 23 memiliki lebar pelat muka sekitar 2,3 × 25,4 ≈ 57–58 mm (jarak baut 47,1 mm) dan umumnya dipakai pada mesin router CNC kayu ringan–menengah (torsi 1,2–3,0 N·m), sedangkan NEMA 17 (42 mm, 0,25–0,65 N·m) menjadi standar printer 3D desktop. Latihan: Konversi lebar pelat muka nominal NEMA 14 dan NEMA 34 ke milimeter.</p>
  <h4>Batas Cakupan</h4><p>Panjang bodi (misalnya 34, 40, 48, 60 mm) dapat berbeda-beda meski kode NEMA-nya sama.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka bahasan sekuens eksitasi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua motor NEMA 17 memiliki torsi dan rating arus yang sama hanya karena ukuran mukanya identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sekuens Eksitasi: Wave, Full-Step, dan Half-Step</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pola pensaklaran digital fasa A dan B untuk menghasilkan putaran dasar sebelum memasuki teknologi microstepping.</p>
  <details>
  <summary><h3>A. Mode Wave Drive (Satu Fasa Aktif Sekaligus)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis urutan pensaklaran sederhana A+ → B+ → A− → B− dan kelemahan torsinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis tabel 4-langkah wave drive dan menjelaskan mengapa torsinya 30% lebih rendah dari full-step dua fasa.</p>
  <h4>Poin bahasan</h4><p>Pola energi hanya satu kumparan menyala tiap waktu [S6]; torsi tahan turun menjadi T_h / √2 (≈70,7%) dibanding dua fasa aktif [S2]; disipasi daya lebih rendah karena hanya satu kumparan memanas [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Wave drive: metode eksitasi satu fasa penuh (100%–0%–100%–0%) dengan 4 keadaan berulang per siklus listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_wave = T_2fasa / √2 ≈ 0,707 · T_2fasa; P_cu,wave = ½ · P_cu,2fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 17HS4401 (T_2fasa = 0,40 N·m) dijalankan dalam mode wave drive satu fasa, torsi tahannya turun menjadi 0,40 × 0,707 = 0,283 N·m, tetapi rugi panas tembaga turun setengahnya (dari 2 × 1,7² × 1,5 = 8,67 W menjadi 4,34 W). Latihan: Tuliskan urutan logika (A+, A−, B+, B−) untuk membalik arah putaran mode wave drive.</p>
  <h4>Batas Cakupan</h4><p>Jarang dipakai pada CNC/printer 3D karena torsi tidak maksimal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3A. Dibandingkan langsung dengan two-phase-on Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengira mode wave drive menggandakan resolusi sudut dibanding full-step biasa.</p>
  </details>
  <details>
  <summary><h3>B. Mode Full-Step Dua Fasa (Two-Phase On)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan eksitasi serempak dua fasa untuk memaksimalkan torsi tahan pada setiap posisi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel 4 keadaan full-step dua fasa dan menghitung vektor resultan fluks pada sudut 45° listrik.</p>
  <h4>Poin bahasan</h4><p>Urutan baku AB+ → A−B+ → A−B− → AB− [S6]; penjumlahan vektor fluks √(1² + 1²) = √2 menghasilkan 100% torsi rating katalog [S2]; pergeseran posisi setimbang setengah langkah dibanding wave drive [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Resultan vektor torsi: T_res = √(T_A² + T_B²) = √2 · T_1fasa (ketika |I_A| = |I_B| = I_rating).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada I = 1,7 A per fasa di 17HS4401: P_cu,total = 2 · (1,7² · 1,5) = 8,67 W (kondisi diam dua fasa aktif penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vektor fluks bergerak di sudut 45°, 135°, 225°, dan 315° listrik (masing-masing berjarak 90° listrik = 1,8° mekanis). Torsi tahan mencapai nilai penuh katalog 0,40 N·m dengan daya panas 8,67 W. Latihan: Hitung total daya panas dua fasa jika arus diturunkan ke 1,2 A/fasa pada R = 1,5 Ω.</p>
  <h4>Batas Cakupan</h4><p>Pada driver microstepping seperti A4988, mode full-step tetap memakai arus 70,71% I_trip di tiap fasa agar daya panas konstan [S1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A. Menjadi mode dasar pembandingan terhadap half-step Subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus total suplai DC 24 V sama dengan 2 × 1,7 A = 3,4 A; pada driver chopper, daya suplai mengikuti hukum kekekalan daya, bukan sekadar jumlah arus fasa.</p>
  </details>
  <details>
  <summary><h3>C. Mode Half-Step (8 Keadaan, 0,9° per Langkah)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan urutan satu fasa dan dua fasa secara bergantian untuk menggandakan resolusi sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan tabel 8 keadaan half-step dan masalah riak torsi 41% antara langkah ganjil dan genap.</p>
  <h4>Poin bahasan</h4><p>Penggabungan wave drive dan two-phase-on menjadi 400 langkah/putaran (0,9°/step) [S6]; variasi torsi antara 100% (dua fasa) dan 70,7% (satu fasa) jika arus tidak dikoreksi [S2]; penurunan getaran resonansi rendah dibanding full-step [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Riak torsi (torque ripple): fluktuasi persentase torsi antara posisi langkah satu fasa dan posisi dua fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada arus fasa tetap I_r tanpa kompensasi sinus: rasio torsi = 1,00 vs 0,707 (turun 29,3% pada langkah ganjil!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 1,8°/step dalam mode half-step menempuh 400 langkah/rev (0,9°/step). Pada posisi 2-fasa (45° listrik) torsi mencapai 0,40 N·m, tetapi saat berpindah ke posisi 1-fasa (90° listrik) torsi turun ke 0,283 N·m. Latihan: Berapa frekuensi pulsa (Hz) yang dibutuhkan untuk memutar motor half-step pada 150 rpm?</p>
  <h4>Batas Cakupan</h4><p>Driver modern (A4988) secara otomatis menyesuaikan arus fasa (100% / 70,71%) pada half-step sehingga torsi rata [S1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4B. Jembatan langsung menuju microstepping sinus Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan torsi beban pada batas 0,38 N·m untuk mode half-step tak terkompensasi lalu heran motor selip di tiap langkah satu fasa.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Sudut Listrik, Kecepatan Langkah, dan Frekuensi Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Mengkaitkan kecepatan putar (rpm) dengan laju pulsa step (pulses per second / Hz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi satuan rpm ke Hz (dan sebaliknya) untuk berbagai resolusi langkah.</p>
  <h4>Poin bahasan</h4><p>Hubungan dasar f_step = (n / 60) · S_rev · M_micro [S2]; perhitungan periode pulsa T_p = 1 / f_step [S4]; batas laju pulsa maksimum mikrokontroler [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>S_rev: jumlah langkah penuh per putaran (200 untuk 1,8°); M_micro: pembagi microstepping (1, 2, 4, 8, 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_step = (n · S_rev · M_micro) / 60 (Hz); n = (60 · f_step) / (S_rev · M_micro) (rpm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Printer 3D memakai NEMA 17 (200 step/rev) pada microstepping 1/16 (3.200 microstep/rev). Untuk kecepatan 300 rpm, diperlukan laju pulsa f_step = (300 × 3.200) / 60 = 16.000 Hz (periode pulsa 62,5 μs). Latihan: Hitung kecepatan rpm motor bila f_step = 8.000 Hz pada mode 1/8 microstep.</p>
  <h4>Batas Cakupan</h4><p>Arah putar diatur terpisah lewat level logika pin DIR sebelum tepi naik pin STEP.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4C. Dipakai dalam perhitungan laju umpan CNC Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan microstepping 1/32 atau 1/64 pada mikrokontroler lambat 8-bit hingga frekuensi pulsa mentok dan membatasi kecepatan gerak.</p>
  </details>
  <details>
  <summary><h3>E. Pembalikan Arah Putaran dan Keadaan Bebas (Enable/Disable)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan pensaklaran mundur dan konsekuensi mematikan arus penahan melalui pin ENABLE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan posisi terkunci (holding) vs poros bebas (disabled) serta risiko kehilangan langkah.</p>
  <h4>Poin bahasan</h4><p>Pembalikan urutan tabel eksitasi untuk gerak CCW vs CW [S6]; peran pin ENABLE aktif-rendah pada modul A4988 [S1]; peringatan hilangnya referensi posisi saat poros dinonaktifkan pada sumbu vertikal Z [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Mode Disabled (Free-wheel): seluruh MOSFET jembatan-H terbuka sehingga arus fasa nol dan hanya torsi detent kecil (2,2 N·cm) yang menahan poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sumbu Z berulir pitch kecil, torsi beban gravitasi T_g harus lebih kecil dari T_detent (0,022 N·m) agar tidak melorot saat daya mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 17HS4401 pada sumbu Z memiliki T_d = 2,2 N·cm. Bila beban kepala cetak terlalu berat sehingga memicu torsi balik 3,5 N·cm, menonaktifkan driver (ENABLE = HIGH) menyebabkan sumbu Z melorot turun dan kehilangan posisi referensi. Latihan: Sebutkan satu situasi di mana menonaktifkan driver stepper justru menguntungkan.</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah melepas atau menyambung kabel motor stepper saat pin ENABLE aktif dan catu daya menyala.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar ke analisis kurva torsi–kecepatan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mematikan arus driver di tengah proses cetak untuk mendinginkan motor padahal sumbu berisiko bergeser tanpa disadari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kurva Torsi–Kecepatan dan Resonansi Stepper</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penurunan torsi dinamis akibat induktansi dan GGL balik, batas pull-in/pull-out, serta fenomena resonansi mekanis pita tengah.</p>
  <details>
  <summary><h3>A. Kurva Pull-In versus Pull-Out Torque</h3></summary>
  <p><strong>Catatan:</strong> Membedakan zona start–stop langsung tanpa ramp dari zona operasi cepat dengan akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva torsi–kecepatan katalog untuk membedakan titik start langsung dari kecepatan maksimum.</p>
  <h4>Poin bahasan</h4><p>Definisi pull-in (start/stop seketika tanpa kehilangan langkah) [S2]; definisi pull-out (batas torsi maksimum saat sudah berjalan dengan ramp akselerasi) [S3]; area slew range di antara keduanya [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pull-in torque: torsi maksimum di mana motor dapat langsung mulai, berhenti, atau balik arah tanpa ramp. Pull-out torque: batas torsi berjalan kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis desain: T_beban_puncak ≤ 0,5 · T_pull-out(ω_maks) (margin keamanan 2× mencegah missed step).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah motor stepper memiliki pull-out torque 0,30 N·m pada 400 rpm, maka torsi beban puncak aplikasi sebaiknya dibatasi maksimum 0,15 N·m (margin 2×) untuk menyerap lonjakan gesekan atau getaran tanpa kehilangan langkah. Latihan: Jelaskan mengapa motor selalu kehilangan langkah bila langsung diberi pulsa 5.000 Hz dari diam.</p>
  <h4>Batas Cakupan</h4><p>Nilai pasti pull-in/pull-out selalu bergantung pada tegangan suplai, arus driver, dan inersia beban.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4D. Mengarah pada profil akselerasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melihat angka holding torque statis 0,40 N·m lalu berharap motor masih menghasilkan torsi yang sama pada kecepatan 600 rpm.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Torsi Turun Drastis pada Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek gabungan reaktansi induktif ω·L dan GGL balik terhadap penurunan arus fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung impedansi fasa pada frekuensi tinggi dan membuktikan perlunya tegangan chopper tinggi.</p>
  <h4>Poin bahasan</h4><p>Peningkatan impedansi |Z| = √(R² + (2π·f_e·L)²) seiring naiknya kecepatan [S2]; pertumbuhan GGL balik E_b = K_e·ω mengurangi tegangan efektif pengisi arus [S3]; keunggulan menaikkan V_bb dari 12 V ke 24 V [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi listrik f_e = N_r · n / 60 (Hz); pada motor 50 gigi dan 600 rpm, f_e = 50 × 10 = 500 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>|Z| = √(R² + (2π · f_e · L)²); arus puncak tanpa chopper dibatasi I_maks ≈ V / |Z|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 17HS4401 (R = 1,5 Ω, L = 2,8 mH) [S5] berputar 600 rpm (f_e = 500 Hz), reaktansi induktif X_L = 2π × 500 × 0,0028 = 8,80 Ω (hampir 6× lipat resistansi DC!). Impedansi total |Z| = √(1,5² + 8,80²) = 8,92 Ω, sehingga tegangan jauh lebih besar mutlak diperlukan agar arus tetap tercapai. Latihan: Hitung X_L dan |Z| motor yang sama pada 1.200 rpm (f_e = 1.000 Hz).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan sinusoidal memberi gambaran jelas mengapa motor induktansi rendah lebih cepat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3C dan 5A. Dasar pemilihan catu daya 24 V vs 12 V pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan arus rating driver padahal masalah hilangnya torsi di kecepatan tinggi disebabkan tegangan suplai terlalu rendah (12 V).</p>
  </details>
  <details>
  <summary><h3>C. Resonansi Alami Frekuensi Rendah (Low-Speed Resonance)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi alami sistem pegas-massa elektromagnetik rotor yang memicu getaran hebat dan stall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi resonansi alami f_n dan menghindarinya dengan microstepping atau peredaman.</p>
  <h4>Poin bahasan</h4><p>Model rotor sebagai sistem pegas torsi dengan konstanta k = N_r · T_h [S2]; lonjakan amplitudo ayunan rotor saat frekuensi pulsa mendekati f_n (umumnya 50–200 Hz) [S3]; efektivitas microstepping meredam efek loncatan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi mekanis alami f_n (Hz): titik saat eksitasi langkah bertepatan dengan periode ayunan bebas rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_n = [1 / (2π)] · √[(N_r · T_h) / J_total] (Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 17HS4401 tanpa beban (N_r = 50, T_h = 0,40 N·m, J_r = 5,4 × 10⁻⁶ kg·m²) [S5], kekakuan magnetik k = 50 × 0,40 = 20 N·m/rad. Frekuensi resonansi alami f_n = (1/2π) × √(20 / 5,4×10⁻⁶) = 306 Hz (tanpa beban). Bila ditambah inersia beban J_L = 4,5 × 10⁻⁵ kg·m², f_n turun menjadi 100,3 Hz (~30 rpm pada full step!). Latihan: Hitung f_n bila J_total = 2,0 × 10⁻⁵ kg·m².</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas osilasi elastis sabuk timing belt panjang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3D. Menjelaskan mengapa Bab 8 (microstepping) sangat penting.</p>
  <h4>Kesalahan umum</h4><p>Menambah arus motor secara ekstrem saat motor bergetar di kecepatan rendah; hal itu justru menaikkan kekakuan pegas dan tidak selalu menghilangkan resonansi.</p>
  </details>
  <details>
  <summary><h3>D. Instabilitas Pita Tengah (Mid-Band Instability)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali hilangnya torsi mendadak di rentang kecepatan 300–600 rpm akibat jeda fase arus terhadap rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan gejala mid-band instability dari kurangnya tegangan suplai.</p>
  <h4>Poin bahasan</h4><p>Mekanisme umpan balik negatif menjadi positif akibat keterlambatan fase induktansi L/R [S2]; cara mengatasi dengan peredam mekanis, microstepping, atau driver berfitur anti-resonansi [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Mid-band instability: zona kecepatan menengah di mana getaran parametrik menurunkan torsi bersih hingga motor berhenti mendadak (stall).</p>
  <h4>Rumus &amp; prosedur</h4><p>Umumnya muncul di kisaran f_step ≈ 3× hingga 10× frekuensi resonansi dasar f_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor sumbu X printer berputar mulus di 120 rpm dan 800 rpm, tetapi selalu berbunyi kasar dan macet saat melintasi 350–450 rpm. Ini ciri klasik mid-band instability yang dapat diatasi dengan mengaktifkan microstepping 1/16, menambah beban redaman kecil, atau mempercepat ramp melewati zona tersebut. Latihan: Sebutkan dua perbedaan gejala antara stall akibat kurang torsi kecepatan tinggi dan stall akibat mid-band instability.</p>
  <h4>Batas Cakupan</h4><p>Algoritma kompensasi fase elektronik aktif (TMC/industri) hanya disinggung sebagai solusi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5C. Terhubung dengan setting driver Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengganti motor ke ukuran lebih besar tanpa menyadari motor besar berinersia berbeda bisa memindahkan titik resonansi ke kecepatan kerja.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Pengaruh Driver L/R versus Chopper Arus Konstan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kuantitatif keunggulan driver chopper A4988 dibanding resistor seri L/R klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa driver chopper modern memberi torsi jauh lebih tinggi dan panas resistor nol.</p>
  <h4>Poin bahasan</h4><p>Rugi panas besar pada resistor pembatas arus L/R [S2]; keuntungan menyuplai tegangan 10× lipat V_r lalu memotong arus dengan PWM chopper [S1]; efisiensi termal sistem [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Overdrive ratio: perbandingan tegangan suplai driver chopper V_bb terhadap tegangan DC nominal kumparan V_r = I_r · R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio ideal tegangan chopper untuk kinerja cepat: V_bb / V_r ≈ 5 hingga 15× (misalnya 2,55 V motor → 12–24 V driver).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memaksa arus 1,7 A pada 17HS4401 (R = 1,5 Ω, V_r = 2,55 V) dengan suplai 12 V cara L/R klasik, resistor seri harus R_s = (12 − 2,55)/1,7 = 5,56 Ω dan membuang panas 1,7² × 5,56 = 16,1 W per fasa (32,2 W total!). Driver chopper A4988 melakukan hal yang sama hampir tanpa resistor seri panas. Latihan: Hitung daya panas terbuang bila suplai L/R 24 V dipakai pada motor yang sama.</p>
  <h4>Batas Cakupan</h4><p>Driver L/R hanya relevan pada materi sejarah atau motor kecil berarus sangat rendah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menjadi jembatan langsung ke arsitektur A4988 di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyambung motor 17HS4401 langsung ke catu daya 12 V tanpa driver chopper sehingga arus mencapai 8 A dan langsung membakar belitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Arsitektur Driver Bipolar dan IC A4988</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh driver mikrostep paling populer untuk kelas 3D printer dan CNC ringan, yaitu Allegro A4988.</p>
  <details>
  <summary><h3>A. Diagram Blok Internal A4988: Translator, Dual H-Bridge, dan Chopper</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran antarmuka STEP/DIR yang membebaskan mikrokontroler dari tabel urutan fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi seluruh pin utama A4988 (VMOT, VDD, STEP, DIR, MS1–MS3, EN, RST, SLP, 1A–2B).</p>
  <h4>Poin bahasan</h4><p>Spesifikasi resmi A4988: suplai motor V_BB hingga 35 V, arus keluaran hingga ±2 A, logika 3,3 V / 5 V [S1]; translator internal yang otomatis menerjemahkan 1 pulsa STEP menjadi 1 mikrostep [S1]; proteksi UVLO, OCP, dan thermal shutdown [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed off-time current regulator: rangkaian pembanding arus yang memutus MOSFET sejenak tiap kali arus fasa mencapai ambang I_TRIP.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_BB rentang operasi praktis: 8–35 V DC; V_DD: 3,0–5,5 V DC. Jembatan RST dan SLP wajib dihubungkan HIGH agar modul aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skema standar CNC Shield V3, mikrokontroler Arduino hanya mengirim dua sinyal (STEP dan DIR) ke setiap A4988, sedangkan A4988 mengatur 8 MOSFET internal secara otomatis dengan mode proteksi arus pendek. Latihan: Jelaskan perbedaan fungsi pin SLEEP dan ENABLE pada modul A4988.</p>
  <h4>Batas Cakupan</h4><p>Batas arus ±2 A pada IC A4988 mengasumsikan PCB 4-lapis dan pendinginan memadai; modul breakout kecil umumnya dibatasi ≈1,0–1,5 A kontinu dengan heatsink.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2B dan 5E. Dasar penyetelan V_ref Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyambung atau melepas kabel motor pada pin 1A/1B/2A/2B saat VMOT masih terhubung tegangan.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Pengindera Arus (Current Sense) dan Rumus V_REF</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus penyetelan potensiometer V_ref dari resistor sense (R_S) pada papan modul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan V_ref secara tepat untuk berbagai varian resistor sense (0,05 Ω, 0,068 Ω, 0,10 Ω).</p>
  <h4>Poin bahasan</h4><p>Rumus resmi datasheet A4988: I_TRIP(max) = V_REF / (8 × R_S) [S1]; perbedaan nilai R_S pada modul klon pabrikan (R050 = 0,05 Ω, R068 = 0,068 Ω, R100 = 0,10 Ω) [S1]; alasan menargetkan arus 70–85% rating motor agar lebih dingin [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_S (Ω): resistor shunt kecil berpresisi tinggi yang dihubungkan antara kaki source MOSFET bawah dan ground untuk membaca arus fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_REF = 8 · I_TRIP(max) · R_S (V). Catatan: karena mode full-step A4988 menggunakan 70,71% I_TRIP(max), setel I_TRIP = I_rating / 0,707 jika ingin arus RMS penuh di full-step.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 17HS4401 (1,7 A) pada modul A4988 beresistor R100 (0,10 Ω) dengan target konservatif I_TRIP = 1,2 A (agar chip tidak overheat), V_REF = 8 × 1,2 × 0,10 = 0,96 V. Jika modul memakai R050 (0,05 Ω), V_REF harus disetel tepat setengahnya yaitu 0,48 V! Latihan: Hitung V_REF untuk target I_TRIP = 1,0 A pada modul beresistor R068 (0,068 Ω).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran V_REF wajib memakai voltmeter DC antara casing logam trimpot (atau pin REF) terhadap pin GND saat VDD aktif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Kritis untuk keamanan termal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyetel V_REF memakai angka tutorial internet 0,8 V tanpa mengecek apakah papan memakai R050, R068, atau R100.</p>
  </details>
  <details>
  <summary><h3>C. Mode Peluruhan Arus: Slow Decay, Fast Decay, dan Mixed Decay</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalur arus saat MOSFET chopper memutus aliran pada waktu off-time tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peluruhan lambat, cepat, dan campuran serta dampaknya terhadap bentuk gelombang sinus microstepping.</p>
  <h4>Poin bahasan</h4><p>Definisi slow decay (arus bersirkulasi lewat kumparan &amp; MOSFET bawah), fast decay (arus kembali ke suplai lewat dioda/MOSFET diagonal) [S1]; keunggulan otomatis Mixed Decay pada A4988 mengurangi suara bising dan meningkatkan akurasi langkah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Current decay: kecepatan penurunan arus fasa selama jeda off-time regulator chopper.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mixed decay A4988 mengawali off-time dengan fast decay sebagian waktu lalu sisanya slow decay agar arus mengikuti kurva turun sinus dengan akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika gelombang arus fasa microstepping sedang turun tajam dari puncak menuju nol, mode slow decay saja membuat arus 'terlambat turun' sehingga menimbulkan distorsi posisi langkah dan suara kasar. Mode Mixed Decay memaksa arus turun lebih cepat ke ambang target dengan riak minimal. Latihan: Jelaskan mengapa slow decay menghasilkan riak arus lebih kecil dibanding fast decay saat arus sedang naik.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan persentase fast/slow decay pada A4988 bekerja otomatis (fixed internal), tidak dapat diprogram pengguna.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Berhubungan langsung dengan kualitas microstepping Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang arus di motor chopper berbentuk kotak ideal; sebenarnya berbentuk gigi gergaji halus di sekitar referensi.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitor Decoupling VMOT dan Proteksi Lonjakan Catu Daya</h3></summary>
  <p><strong>Catatan:</strong> Melindungi IC A4988 dari lonjakan tegangan balik dan resonansi LC saat power supply baru dicolokkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapasitas dan rating tegangan kapasitor elektrolit paralel VMOT–GND.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi wajib kapasitor elektrolit 100 μF tepat di pin VMOT–GND [S1]; bahaya lonjakan induktif kabel panjang (LC ringing) melebihi batas mutlak 35 V A4988 [S1]; penggunaan kapasitor keramik 0,1 μF di dekat VDD [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>LC ringing: osilasi tegangan berlebih yang dapat melonjak hingga hampir 2× tegangan suplai saat catu daya dicolokkan langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rating tegangan kapasitor elektrolit VMOT minimal ≥ 1,5 × V_BB (misal 35 V atau 50 V untuk suplai 24 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan printer 3D 24 V tanpa kapasitor decoupling mengalami lonjakan sesaat hingga 42 V saat adaptor ditancapkan, langsung menembus batas absolut maksimum A4988 (35 V) dan merusak IC. Pemasangan kapasitor 100 μF / 50 V low-ESR tepat di pin VMOT meredam lonjakan tersebut. Latihan: Pilih rating tegangan minimum kapasitor decoupling untuk suplai 18 V.</p>
  <h4>Batas Cakupan</h4><p>Jangan membalik polaritas kapasitor elektrolit VMOT karena dapat meledak.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Melengkapi aspek perakitan PCB di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan suplai 24 V langsung ke modul A4988 di breadboard tanpa memasang kapasitor 100 μF dekat pin VMOT.</p>
  </details>
  <details>
  <summary><h3>E. Disipasi Panas dan Pendinginan Modul A4988</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi konduksi MOSFET internal dan kapan heatsink + kipas pendingin wajib dipasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan suhu kerja IC A4988 agar tidak memicu thermal shutdown (TSD ~165 °C).</p>
  <h4>Poin bahasan</h4><p>Penggunaan exposed thermal pad QFN 5×5 mm di bawah chip [S1]; sinkronisasi penyearahan (synchronous rectification) untuk menekan rugi daya dibanding dioda [S1]; batas praktis tanpa kipas (~1,0 A) vs dengan heatsink/airflow (~1,5 A) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_DS(on) total satu jembatan-H A4988 (high-side + low-side) tipikal ≈ 0,64 Ω pada 25 °C (dan meningkat saat panas).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_loss,IC ≈ 2 · I_rms² · R_DS(on,panas) (untuk 2 fasa aktif di microstepping, I_rms = I_TRIP / √2 → I_rms² = I_TRIP²/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada I_TRIP = 1,4 A dengan R_DS(on,panas) ≈ 0,85 Ω, daya panas dua jembatan di dalam A4988 adalah P_loss ≈ 2 × (1,4²/2) × 0,85 = 1,67 W! Di papan kecil berukuran 15×20 mm tanpa heatsink, suhu chip langsung melampaui ambang thermal shutdown. Heatsink aluminium + kipas kecil mutlak dibutuhkan. Latihan: Hitung P_loss perkiraan bila I_TRIP diturunkan ke 0,8 A.</p>
  <h4>Batas Cakupan</h4><p>Pemanasan chip juga dipengaruhi lebar jalur tembaga PCB dan suhu ambien di dalam boks kontrol tertutup.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantar ke konfigurasi &amp; penyetelan praktis Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan heatsink aluminium dengan selotip biasa non-termal atau hingga menyentuh pin SMD di sebelah chip.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Driver Unipolar, Alternatif Modern, dan Pengaturan Arus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi spektrum driver dengan membahas ULN2003 untuk unipolar, perbandingan A4988 vs DRV8825 vs TMC2209, serta kalibrasi arus di lapangan.</p>
  <details>
  <summary><h3>A. Pengendali Unipolar dengan ULN2003 dan MOSFET Array</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengkabelan murah 4 kanal Darlington NPN untuk motor unipolar kecil seperti 28BYJ-48.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jatuh tegangan dan batas daya pada ULN2003 serta kapan wajib beralih ke MOSFET N-channel.</p>
  <h4>Poin bahasan</h4><p>Isi internal ULN2003: 7 pasangan Darlington + dioda flyback terintegrasi [S4]; batas arus per kanal 500 mA (batas total disipasi paket) [S4]; efisiensi lebih rendah pada tegangan 5 V akibat jatuh tegangan V_CE(sat) ≈ 1,0 V [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>V_CE(sat) (V): tegangan jatuh kolektor–emitor saat transistor Darlington aktif jenuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi daya total dua fasa aktif ULN2003: P_loss = 2 · V_CE(sat) · I_fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada motor unipolar 5 V dengan arus 0,25 A per fasa dan V_CE(sat) = 1,0 V, tegangan efektif yang sampai ke motor tinggal 5,0 − 1,0 = 4,0 V (hilang 20%!). Menggantinya dengan MOSFET logic-level R_DS(on) = 0,05 Ω menekan jatuh tegangan menjadi hanya 0,0125 V. Latihan: Hitung daya panas pada IC ULN2003 jika 2 kanal bersamaan dilewati 0,40 A (V_CE(sat) = 1,1 V).</p>
  <h4>Batas Cakupan</h4><p>ULN2003 tidak memiliki pembatas arus chopper; tegangan suplai harus cocok langsung dengan rating DC motor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A. Dibandingkan dengan driver bipolar chopper Subbab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengira tiap kanal ULN2003 dapat menarik 500 mA bersamaan secara kontinu tanpa melebihi batas panas paket DIP-16.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan A4988, DRV8825, dan TMC2209</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemampuan arus, resolusi microstep, tegangan maksimum, dan tingkat kebisingan ketiga driver populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih driver bipolar paling tepat berdasarkan anggaran, arus motor, dan kebutuhan senyap.</p>
  <h4>Poin bahasan</h4><p>A4988: 35 V, 1/16 step, ±2 A puncak [S1]; DRV8825: 45 V, 1/32 step, arus lebih tinggi [S4]; TMC2209: mode StealthChop super-senyap, 1/256 interpolasi, dan UART konfigurasi arus tanpa obeng trimpot [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>StealthChop: algoritma chopper tegangan senyap khas seri TMC yang hampir menghilangkan bunyi mendesis motor stepper.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan resolusi 200 step/rev: A4988 (1/16) = 3.200; DRV8825 (1/32) = 6.400; TMC2209 = 51.200 microstep/rev (interpolasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mesin router CNC yang membutuhkan suplai 36 V agar torsi kecepatan tinggi maksimal, A4988 (batas 35 V) tidak aman sehingga DRV8825 (45 V) atau driver eksternal TB6600/DM542 wajib dipilih. Untuk printer 3D di kamar tidur, TMC2209 unggul jauh soal kesenyapan. Latihan: Tentukan driver pilihan untuk suplai 24 V, motor 1,4 A, dengan prioritas utama biaya terendah.</p>
  <h4>Batas Cakupan</h4><p>Detail pemrograman register UART TMC berada di luar ruang lingkup dasar buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6A. Memberi konteks evolusi driver CNC/3D printer.</p>
  <h4>Kesalahan umum</h4><p>Memasang DRV8825 ke soket yang sebelumnya berisi A4988 tanpa memeriksa orientasi pin potensiometer yang terbalik!</p>
  </details>
  <details>
  <summary><h3>C. Prosedur Kalibrasi Arus Aman di Bangku Uji</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan penyetelan V_ref yang aman menggunakan obeng keramik tanpa memicu hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi nilai I_TRIP aktual dan menyesuaikan arus hingga motor terasa hangat nyaman (≤60 °C).</p>
  <h4>Poin bahasan</h4><p>Penggunaan obeng keramik/plastik terisolasi saat menyetel trimpot V_ref bertegangan [S1]; pengurangan arus 20–30% dari rating katalog untuk mengurangi panas printer 3D [S4]; uji putar dan uji tahan tangan ringan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus optimal lapangan: arus terendah yang tetap memberi margin torsi tanpa missed step sambil menjaga suhu casing kurang dari 60 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kalibrasi: ukur R_S → hitung V_ref target → ukur VDD → putar trimpot perlahan → pasang motor → uji gerak &amp; suhu 15 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumbu ekstruder 17HS4401 (1,7 A) pada A4988 R100 awalnya disetel terlalu tinggi V_ref = 1,2 V (1,5 A) hingga IC sering thermal shutdown dan motor mencapai 78 °C. Setelah diturunkan ke V_ref = 0,85 V (1,06 A), motor tetap mencetak tanpa selip dan suhu turun ke 52 °C. Latihan: Hitung persentase penurunan daya panas tembaga saat arus diturunkan dari 1,5 A ke 1,06 A.</p>
  <h4>Batas Cakupan</h4><p>Penyetelan akhir harus selalu diuji pada kecepatan cetak/potong tertinggi yang direncanakan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6B. Berdampak langsung pada umur pakai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai obeng logam tanpa isolasi saat menyetel trimpot yang menyenggol pin VMOT dan langsung membakar driver.</p>
  </details>
  <details>
  <summary><h3>D. Pengkabelan Pin MS1, MS2, MS3 untuk Pemilihan Mode Langkah</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tabel logika pemilih mode langkah pada modul A4988.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur jumper MS1–MS3 pada papan CNC Shield atau RAMPS untuk mode full, 1/2, 1/4, 1/8, dan 1/16.</p>
  <h4>Poin bahasan</h4><p>Lima mode standar A4988: LLL (full), HLL (1/2), LHL (1/4), HHL (1/8), dan HHH (1/16) [S1]; adanya resistor pull-down internal sehingga pin tak terhubung bernilai LOW [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Mode jumper MS1–MS3: konfigurasi tiga bit logika untuk membagi sudut langkah penuh 1,8°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sudut mikrostep θ_m = 1,8° / M_micro (1/16 → 0,1125°/microstep).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang ketiga jumper MS1, MS2, MS3 (HHH) pada soket A4988 mengaktifkan mode 1/16 microstepping (3.200 pulsa/putaran). Bila satu jumper MS3 lepas (HHL), mode turun ke 1/8 sehingga jarak gerak sumbu tiba-tiba menjadi dua kali lebih jauh dari perintah G-code! Latihan: Tentukan ukuran sudut per pulsa dan steps/rev untuk kombinasi jumper LHL (1/4).</p>
  <h4>Batas Cakupan</h4><p>Tabel MS1–MS3 berbeda untuk DRV8825 (1/32 pada HHH).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6A. Langsung dipraktikkan pada Bab 8 (microstepping).</p>
  <h4>Kesalahan umum</h4><p>Lupa memperbarui nilai steps/mm di firmware saat mengubah jumper microstepping pada papan.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Hubung Singkat dan Batas Kesalahan Umum Pengkabelan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali proteksi internal OCP A4988 dan kesalahan kabel yang paling sering membunuh driver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan checklist pra-daya untuk mencegah kerusakan driver saat pertama kali menyalakan sistem.</p>
  <h4>Poin bahasan</h4><p>Proteksi internal short-to-ground dan shorted load pada A4988 [S1]; bahaya memasang modul terbalik 180° di header CNC Shield [S4]; pentingnya memeriksa kabel putus-sambung (intermittent) di rantai drag chain [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Drag chain (cable carrier): rantai fleksibel pelindung kabel pada sumbu bergerak printer 3D/CNC yang rawan menimbulkan kelelahan tekuk tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist 5-poin pra-daya: (1) orientasi chip benar, (2) R_S terverifikasi, (3) V_ref terukur, (4) kapasitor 100 μF terpasang, (5) kontinuitas kabel motor ok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel motor sumbu X yang patah sebagian di dalam drag chain menyebabkan salah satu fasa terbuka sesaat lalu terhubung kembali ketika mesin bergetar, menimbulkan lonjakan busur api yang merusak H-bridge A4988. Pemeriksaan kontinuitas sambil menggoyangkan kabel langsung menemukan titik lemah tersebut. Latihan: Sebutkan dua akibat bila modul A4988 dipasang terbalik 180° pada soket.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemeriksaan visual papan PCB terhadap jembatan solder.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantar langsung ke pembahasan mendalam Bab 8: Microstepping.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan daya utama 24 V pertama kali tanpa memeriksa orientasi pin GND/VMOT modul driver.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Microstepping: Teori Sinus, Akurasi, dan Torsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembagian langkah penuh menjadi mikro-langkah dengan arus sinus–kosinus, serta membedakan peningkatan kehalusan dari batas akurasi torsi.</p>
  <details>
  <summary><h3>A. Prinsip Arus Sinus dan Kosinus Dua Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana modulasi amplitudo arus fasa A dan B menggeser vektor magnetik secara kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar arus referensi kedua fasa pada setiap sudut mikrostep 1/4, 1/8, dan 1/16.</p>
  <h4>Poin bahasan</h4><p>Persamaan arus kuadratur I_A = I_max·cos(θ_e), I_B = I_max·sin(θ_e) [S2]; sifat daya tembaga konstan cos²+sin² = 1 [S3]; tabel persentase trip A4988 untuk 1/16 step [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut listrik mikrostep θ_e (°): pembagian 90° listrik (1 full step) menjadi M sub-bagian sama besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_A(k) = I_TRIP · cos(k · 90° / M); I_B(k) = I_TRIP · sin(k · 90° / M), untuk k = 0..M.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mode 1/4 step (M = 4, tiap langkah = 22,5° listrik) dan I_TRIP = 1,00 A: pada k = 1, I_A = cos(22,5°) = 0,924 A dan I_B = sin(22,5°) = 0,383 A. Total daya fasa = (0,924² + 0,383²)·R = 1,00·R (konstan!). Pada k = 2 (45°), kedua arus tepat 0,707 A (70,71%) [S1]. Latihan: Hitung I_A dan I_B pada k = 3 untuk M = 8 (1/8 step) dengan I_TRIP = 1,2 A.</p>
  <h4>Batas Cakupan</h4><p>A4988 memiliki toleransi error trip ±5% pada level 70,71% dan ±15% pada level 38,27% [S1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4C dan 6B. Melandasi perhitungan torsi inkremental Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengira microstepping 1/16 meningkatkan torsi puncak motor; torsi maksimum justru tetap sama atau sedikit lebih kecil dari dua fasa penuh.</p>
  </details>
  <details>
  <summary><h3>B. Torsi Inkremental Microstep: Mitos Resolusi versus Kenyataan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis mengapa torsi penarik satu mikrostep jauh lebih kecil daripada holding torque penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung torsi inkremental per mikrostep dan menjelaskan mengapa 1/64 tidak menjamin akurasi mekanis 64× lebih baik.</p>
  <h4>Poin bahasan</h4><p>Rumus T_inc = T_h · sin(90° / M) [S2]; nilai torsi inkremental jatuh tajam pada M = 16 (9,8% T_h) dan M = 32 (4,9% T_h) [S3]; dominasi gesekan statis melawan torsi mikrostep kecil [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi inkremental T_inc (N·m): torsi pemulih yang tersedia ketika perintah posisi bergeser hanya satu mikrostep dari posisi diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_inc = T_h · sin(90° / M_micro).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 17HS4401 (T_h = 0,40 N·m) [S5]: pada half-step (M = 2), T_inc = 0,40·sin(45°) = 0,283 N·m (70,7%). Pada 1/16 step (M = 16), T_inc = 0,40·sin(5,625°) = 0,039 N·m (9,8%). Bila gesek sistem 0,05 N·m, beberapa mikrostep awal tidak akan menggerakkan poros sampai akumulasi error melebihi gesekan! Latihan: Hitung T_inc dalam mN·m untuk M = 8 dan M = 32.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fungsi utama microstepping yaitu menghaluskan gerak dan menekan resonansi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8A. Menghubungkan langsung ke pemilihan rasio microstepping Subbab 8D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan microstepping 1/256 untuk menggantikan fungsi girboks reduksi atau ulir lead screw presisi.</p>
  </details>
  <details>
  <summary><h3>C. Peningkatan Kehalusan Gerak, Penekanan Getaran, dan Suara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa alasan terbesar memakai microstepping pada printer 3D adalah peredaman resonansi dan akustik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tingkat kehalusan profil kecepatan dan kebisingan antar mode full, 1/4, dan 1/16.</p>
  <h4>Poin bahasan</h4><p>Transisi arus yang jauh lebih halus mengurangi energi kejut mekanis di tiap langkah [S2]; penurunan amplitudo osilasi pita rendah dan suara dengung casing [S4]; efek salmon skin akibat galat non-linier arus chopper pada A4988 [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Salmon skin: tekstur bergelombang tipis berulang pada dinding cetak 3D akibat ketidakakuratan langkah arus microstep di sekitar persilangan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi kejut langkah tunggal berkurang sebanding dengan 1 / M² saat M diperbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengubah printer 3D dari full-step (M = 1) ke 1/16 (M = 16) memangkas lonjakan torsi impuls per pulsa secara drastis sehingga getaran meja cetak dan bunyi 'tok-tok' berfrekuensi rendah lenyap hampir seluruhnya. Latihan: Jelaskan mengapa pemasangan dioda TL-smoother terkadang dipakai pada driver lama DRV8825.</p>
  <h4>Batas Cakupan</h4><p>Driver modern TMC2209 mengurangi masalah galat persilangan nol secara internal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5C–5D. Penting untuk kualitas permukaan printer 3D (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan akurasi dimensi lubang 0,005 mm semata-mata karena memakai mode 1/16 tanpa menguji backlash mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Resolusi Microstepping Optimal (1/4, 1/8, 1/16, 1/32)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan resolusi posisi, torsi inkremental, dan beban frekuensi pulsa mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih faktor M optimal untuk router CNC, printer 3D, dan pemosisian optik.</p>
  <h4>Poin bahasan</h4><p>Standar praktis printer 3D (1/16) dan router CNC (1/4 atau 1/8) [S4]; batas laju pulsa MCU 8-bit (~16–30 kHz) vs 32-bit (&gt;100 kHz) [S3]; hubungan resolusi linier per mikrostep [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi linier Δx (mm/microstep) = jarak gerak per putaran / (S_rev · M_micro).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sabuk GT2 (2 mm pitch) + puli 20T (40 mm/rev): Δx = 40 / (200 · M).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sumbu X printer 3D GT2 20T (40 mm/rev), mode 1/16 memberi Δx = 40 / 3.200 = 0,0125 mm/pulsa (80 steps/mm). Pada kecepatan cetak 100 mm/s, MCU harus mengeluarkan 8.000 pulsa/s (sangat ringan untuk Arduino 16 MHz!). Latihan: Hitung steps/mm dan f_step pada 150 mm/s bila memakai ulir T8 (lead 8 mm/rev) pada mode 1/8.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan pengaruh kelenturan sabuk GT2 terhadap akurasi nyata.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8B–8C. Dipakai langsung di Bab 15 (printer 3D) dan Bab 16 (CNC).</p>
  <h4>Kesalahan umum</h4><p>Memakai 1/32 atau 1/64 pada CNC besar berkecepatan tinggi dengan controller lama sehingga gerakan patah-patah karena CPU kehabisan waktu.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakakuratan Step-Level dan Pengaruh Error Arus A4988</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak toleransi komparator arus (±5% hingga ±15%) pada keseragaman jarak antar mikrostep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tabel galat trip level A4988 dan memperkirakan penyimpangan sudut kecilnya.</p>
  <h4>Poin bahasan</h4><p>Data resmi error trip A4988: ±5% pada 70,71% I_trip dan ±15% pada 38,27% I_trip [S1]; bagaimana galat tersebut berulang tiap 4 full step [S1]; peran kesesuaian tegangan suplai terhadap kelancaran current-chopping [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Non-linearitas mikrostep: penyimpangan posisi sudut mikrostep terhadap garis ideal lurus akibat ketidaksesuaian arus fasa aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika rasio arus terdistorsi ±15% pada level rendah, posisi mikrostep dapat bergeser hingga ±0,1°–0,2° lokal (tetap non-kumulatif terhadap full-step).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 17HS4401 dengan A4988 mode 1/16, galat posisi terukur di tiap posisi mikrostep 1/16 bisa berayun sedikit karena toleransi komparator arus ±15% di arus kecil [S1], namun setiap tepat kelipatan 16 pulsa (1 full step), error kembali ke akurasi dasar rotor. Latihan: Sebutkan satu alasan mengapa menaikkan suplai dari 12 V ke 24 V bisa sedikit mengurangi atau memperjelas suara riak di mode diam.</p>
  <h4>Batas Cakupan</h4><p>Hanya menganalisis error elektrikal driver, bukan keausan bantalan atau eksentrisitas puli.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mempersiapkan kajian transmisi mekanis Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila mikrostep ke-3 meleset 0,15°, maka setelah 1.000 pulsa kesalahan akan menumpuk menjadi ratusan derajat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Transmisi Mekanis: Belt, Lead Screw, dan Ball Screw</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana putaran diskret motor stepper diubah menjadi gerak linier pada mesin printer 3D, laser engraver, dan CNC.</p>
  <details>
  <summary><h3>A. Penggerak Sabuk (Timing Belt GT2) dan Perhitungan Steps/mm</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konversi putaran stepper ke gerak linier sumbu X/Y berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter steps/mm dan mengevaluasi kekakuan sabuk GT2.</p>
  <h4>Poin bahasan</h4><p>Profil gigi lengkung GT2 (pitch 2 mm) untuk meminimalkan backlash [S4]; kombinasi standar puli 16T atau 20T pada poros 5 mm NEMA 17 [S5]; kelebihan kecepatan tinggi dan biaya rendah pada printer 3D [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak per putaran (mm/rev) = Z_puli · p_belt; dengan Z_puli jumlah gigi puli dan p_belt jarak antar gigi sabuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>steps/mm = (S_rev · M_micro) / (Z_puli · p_belt).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumbu Y memakai motor 200 step/rev, mode 1/16, puli 20T, dan sabuk GT2 (p = 2 mm). Maka jarak per putaran = 20 × 2 = 40 mm/rev dan steps/mm = 3.200 / 40 = 80,00 steps/mm. Latihan: Hitung steps/mm bila puli diganti 16T pada mode 1/16 dan bila memakai sabuk GT3 (pitch 3 mm, 20T) mode 1/8.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ketegangan rangka baja penahan sabuk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8D. Dipakai langsung pada Bab 15 (printer 3D).</p>
  <h4>Kesalahan umum</h4><p>Memasang sabuk GT2 terlalu kendur sehingga timbul backlash nyata saat arah sumbu berbalik mendadak.</p>
  </details>
  <details>
  <summary><h3>B. Ulir Lead Screw (T8 / Trapezoidal) dan Efisiensi Self-Locking</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan pitch vs lead pada ulir T8 multi-start untuk sumbu Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung steps/mm, gaya dorong aksial, dan mengecek apakah ulir bersifat mengunci sendiri (self-locking).</p>
  <h4>Poin bahasan</h4><p>Perbedaan pitch (2 mm) vs lead (8 mm pada T8 4-start) [S4]; efisiensi tipikal ulir baja–kuningan 30–50% [S4]; kelebihan torsi linier besar dan kemampuan menahan sumbu Z printer 3D [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Lead L_s (mm/rev): jarak gerak mur linier per satu putaran penuh poros ulir.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_aksial = (2π · T_motor · η_ulir) / (L_s × 10⁻³) (N); steps/mm = (S_rev · M_micro) / L_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumbu Z memakai ulir T8 (lead 8 mm/rev, η = 0,40) dan motor 17HS4401 pada torsi kerja 0,20 N·m. Gaya dorong linier F_aksial = (2π × 0,20 × 0,40) / 0,008 = 62,8 N (~6,4 kgf!). Pada mode 1/16, steps/mm = 3.200 / 8 = 400 steps/mm. Latihan: Hitung F_aksial dan steps/mm jika ulir diganti lead 2 mm/rev (single-start).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan mur anti-backlash pegas dapat menambah gesekan sedikit.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9A. Kritis untuk sumbu Z printer 3D dan CNC ringan.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka pitch (2 mm) ke firmware padahal yang terpasang adalah ulir T8 4-start (lead 8 mm) sehingga tinggi cetak salah 4 kali lipat.</p>
  </details>
  <details>
  <summary><h3>C. Ball Screw untuk Router CNC Presisi dan Beban Berat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi tinggi (&gt;90%) dan minimnya backlash ball screw terhadap lead screw.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya dorong CNC berbasis ball screw SFU1605 dan mengantisipasi bahaya back-driving.</p>
  <h4>Poin bahasan</h4><p>Konstruksi gotri baja bersirkulasi menekan gesekan luncur menjadi gesekan gulir [S4]; efisiensi &gt;90% pada SFU1605 (lead 5 mm) [S4]; risiko sumbu Z berat turun sendiri saat daya mati (perlu rem/counterweight) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Back-driving: kemampuan gaya gravitasi beban memutar poros motor secara terbalik akibat efisiensi ulir sangat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada efisiensi η = 0,92 dan L_s = 5 mm: F_aksial = (2π · T_motor · 0,92) / 0,005.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CNC memakai NEMA 23 (torsi kerja 1,2 N·m) dan ball screw SFU1605 (lead 5 mm, η = 0,92). Gaya dorong linier sumbu mencapai F_aksial = (2π × 1,2 × 0,92) / 0,005 = 1.387 N (~141 kgf!). Pada mode 1/8, steps/mm = 1.600 / 5 = 320 steps/mm. Latihan: Hitung gaya dorong yang dibutuhkan untuk menahan sumbu Z bermassa 15 kg (abaikan gesek) agar tidak melorot.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kelas akurasi C5 vs C7 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 9B. Dipakai langsung pada Bab 16 (CNC).</p>
  <h4>Kesalahan umum</h4><p>Memakai mur anti-backlash nilon pada mesin router CNC kayu beban berat alih-alih ball screw atau ulir berpelumas kokoh.</p>
  </details>
  <details>
  <summary><h3>D. Reduksi Girboks dan Konsekuensi terhadap Kecepatan &amp; Inersia</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keuntungan rasio reduksi i terhadap peningkatan torsi dan penurunan rasio inersia kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan torsi, resolusi, dan refleksi inersia beban (dibagi i²) setelah girboks dipasang.</p>
  <h4>Poin bahasan</h4><p>Peningkatan torsi sebesar i · η_g [S2]; penurunan inersia terrefleksi beban sebesar 1 / i² [S3]; contoh ekstruder geared (3:1 hingga 5:1) pada printer 3D [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia terrefleksi J_ref = J_beban / i² (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_out = T_motor · i · η_g; n_out = n_motor / i; steps/rev_out = S_rev · M_micro · i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ekstruder printer 3D memakai girboks rasio i = 3,5 dan η_g = 0,88. Motor kecil ber-torsi 0,15 N·m kini menghasilkan torsi dorong filamen 0,15 × 3,5 × 0,88 = 0,462 N·m sambil memotong inersia beban terrefleksi hingga faktor 3,5² = 12,25× lebih ringan. Latihan: Hitung resolusi sudut keluaran jika motor 1,8°/step mode 1/8 dipasang girboks rasio 5:1.</p>
  <h4>Batas Cakupan</h4><p>Hati-hati terhadap backlash bawaan girboks planetary murah pada aplikasi balik arah presisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3D. Menjembatani ke perhitungan beban Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek backlash tambahan dari girboks spur plastik murah saat mengejar resolusi langkah tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Kopling Fleksibel (Jaw/Helical) dan Penyelarasan Poros</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemilihan kopling poros yang meredam ketidaksejajaran kecil tanpa menambah kelenturan puntir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara kopling aluminium helical, jaw (spider), dan rigid pada sumbu Z CNC/3D.</p>
  <h4>Poin bahasan</h4><p>Keunggulan kopling jaw berelastomer poliuretan menahan torsi CNC [S4]; risiko kopling helical fleksibel memegas seperti per (Z-wobble / spring effect) saat beban vertikal naik [S4]; teknik mengencangkan baut set di sisi D-shaft [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Spring effect aksial: pemanjangan/pemendekan elastis kopling pegas saat menerima gaya dorong sumbu Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ulir beban Z, pastikan ujung poros motor dan ujung lead screw ditumpu dengan bantalan dorong agar kopling tidak memikul beban aksial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada printer 3D dengan kopling aluminium helical terpasang menggantung, berat sumbu X/Z meregangkan kopling sejauh 0,15 mm sehingga menghasilkan cacat pola gelombang pada permukaan cetak. Menyatukan bola baja kecil di antara ujung poros motor dan poros ulir di dalam kopling mencegah regangan aksial. Latihan: Mengapa baut set kopling wajib mengunci tepat di permukaan datar D-shaft?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kopling magnetik maupun kopling bellows presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan membuka perhitungan pemilihan motor Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang baut set kopling di bagian bulat poros hingga selip dan meninggalkan goresan yang menyulitkan pembongkaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Metodologi Sizing dan Pemilihan Motor Stepper</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun alur matematis terstruktur untuk menghitung kebutuhan torsi beban, inersia, margin keamanan, hingga memilih ukuran NEMA yang tepat.</p>
  <details>
  <summary><h3>A. Inventarisasi Beban: Gesekan, Gravitasi, dan Gaya Kerja</h3></summary>
  <p><strong>Catatan:</strong> Memecah seluruh gaya eksternal yang harus dilawan oleh motor stepper saat bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan torsi beban statis dan dinamis pada sumbu horizontal maupun vertikal.</p>
  <h4>Poin bahasan</h4><p>Gaya gesek panduan linier F_f = μ · m · g [S4]; gaya gravitasi sumbu vertikal F_g = m · g [S4]; gaya potong ekstra pada router CNC [S4]; konversi gaya linier ke torsi poros motor [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>T_beban = T_gesek + T_gravitasi + T_proses + T_percepatan (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ulir lead L_s (m): T_gaya = (F_total · L_s) / (2π · η); untuk puli jari-jari r (m): T_gaya = F_total · r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gantry horizontal CNC bermassa m = 8,0 kg bergerak di rel linear (μ = 0,03, g = 9,81 m/s²), dengan gaya potong kayu F_cut = 40 N. Total gaya = 0,03×8×9,81 + 40 = 42,35 N. Dengan ball screw L_s = 0,005 m dan η = 0,90, torsi gaya T_gaya = (42,35 × 0,005) / (2π × 0,90) = 0,0374 N·m. Latihan: Hitung T_gaya tambahan bila sumbu yang sama bergerak vertikal mengangkat massa 8 kg.</p>
  <h4>Batas Cakupan</h4><p>Selalu gunakan koefisien gesek statis (μ_s) tertinggi saat memeriksa kondisi start dari diam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9. Langkah pertama prosedur sizing penuh.</p>
  <h4>Kesalahan umum</h4><p>Melupakan komponen gaya potong atau gaya tarikan kabel drag chain saat menghitung kebutuhan torsi CNC.</p>
  </details>
  <details>
  <summary><h3>B. Torsi Percepatan Total dan Rasio Pencocokan Inersia</h3></summary>
  <p><strong>Catatan:</strong> Menghitung torsi tambahan untuk mempercepat massa linier dan inersia rotor/ulir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi massa gerak linier menjadi inersia putar ekuivalen di poros motor.</p>
  <h4>Poin bahasan</h4><p>Rumus inersia linier ekuivalen J_lin = m · (L_s / 2π)² atau J_lin = m · r² [S2]; penambahan inersia poros ulir silinder J_s = ½·m_s·r_s² [S4]; evaluasi rasio J_total_beban / J_rotor [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia linier ekuivalen J_lin (kg·m²): kelembaman massa yang bergerak lurus bila dipandang dari sumbu putar motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_acc = (J_r + J_ulir + J_lin) · α (N·m); α = Δω / Δt (rad/s²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gantry m = 8,0 kg dengan ball screw L_s = 0,005 m memiliki J_lin = 8,0 × (0,005/2π)² = 5,07 × 10⁻⁶ kg·m² (sangat kecil berkat reduksi ulir!). Untuk akselerasi 1.000 mm/s² (α = 1.257 rad/s²) dengan J_r = 5,4 × 10⁻⁶ kg·m², T_acc = (5,4 + 5,07)×10⁻⁶ × 1.257 = 0,0132 N·m. Latihan: Hitung J_lin untuk gantry 2,0 kg menggunakan sabuk GT2 dan puli jari-jari r = 0,00637 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan elastisitas rangka terhadap getaran overshoot.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10A dan 3D. Melengkapi total torsi Subbab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sumbu sabuk GT2 ringan pasti butuh torsi kecil padahal inersia ekuivalen massa besar jauh lebih tinggi dibanding sistem ulir.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Keamanan (Safety Factor) dan Verifikasi Kurva Pull-Out</h3></summary>
  <p><strong>Catatan:</strong> Menentukan margin torsi minimum 1,5× hingga 2,0× pada kecepatan tertinggi aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah motor pilihan aman dari risiko missed step di seluruh rentang kecepatan.</p>
  <h4>Poin bahasan</h4><p>Penetapan faktor keamanan SF = 2,0 untuk sistem open-loop tanpa sensor [S2]; verifikasi terhadap kurva pull-out (bukan holding torque!) [S3]; penurunan batas arus aktual driver (misalnya disetel 80% rating motor) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_perlu = SF · (T_gaya + T_acc) (N·m); nilai wajib berada di bawah kurva T_pull-out(ω_maks).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila hanya T_h diketahui untuk evaluasi awal cepat pada kecepatan rendah (di bawah 150 rpm), pastikan T_perlu ≤ 0,6 · T_h.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari Subbab 10A–10B, T_gaya + T_acc = 0,0374 + 0,0132 = 0,0506 N·m. Dengan SF = 2,0, dibutuhkan T_perlu = 0,101 N·m pada kecepatan kerja tertinggi 300 rpm. NEMA 17 17HS4401 (0,40 N·m holding) masih dapat memadai jika kurva pull-out di 300 rpm dengan suplai 24 V berada di atas 0,12 N·m. Latihan: Tentukan T_perlu bila SF dinaikkan menjadi 2,5 untuk mengantisipasi mata bor tumpul.</p>
  <h4>Batas Cakupan</h4><p>Selalu rujuk kurva torsi–kecepatan resmi pabrikan pada tegangan dan driver yang sama.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10A–10B. Menentukan keputusan akhir ukuran NEMA Subbab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan SF = 1,05 pada stepper open-loop sehingga sedikit hambatan debu langsung memicu missed step.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi Tegangan Suplai dan Induktansi untuk Kecepatan Target</h3></summary>
  <p><strong>Catatan:</strong> Memilih motor dengan kombinasi arus–induktansi terbaik bagi driver tertentu (mis. A4988 vs DM542).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan optimal V_opt ≈ 32·√L untuk memaksimalkan kecepatan puncak motor.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis industri V_opt ≈ 32 · √L (L dalam mH) untuk kurva kecepatan–torsi optimal tanpa overheat [S4]; perbandingan pilihan tegangan 12 V, 24 V, dan 36 V terhadap batas driver A4988 [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>V_opt (V): estimasi batas atas tegangan suplai chopper untuk mencapai torsi kecepatan tinggi maksimum dengan aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_opt ≈ 32 · √L_mH (V); tetap wajib dibatasi V_BB ≤ batas absolut driver (35 V untuk A4988!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 17HS4401 (L = 2,8 mH) [S5], rumus memberi V_opt = 32 × √2,8 = 53,5 V. Artinya pada suplai 24 V (dalam batas aman A4988 35 V), motor masih jauh dari batas jenuh tegangan sehingga peningkatan dari 12 V ke 24 V memberikan kenaikan torsi kecepatan tinggi yang sangat besar. Latihan: Hitung V_opt untuk motor NEMA 23 berinduktansi L = 1,8 mH dan L = 6,5 mH.</p>
  <h4>Batas Cakupan</h4><p>Rumus adalah pedoman heuristik umum bagi motor hybrid 2-fasa; bukan syarat tegangan minimum.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5B dan 6A. Mendasari pilihan adaptor Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor NEMA 23 berinduktansi 8 mH dengan catu daya 12 V sehingga torsi langsung ambruk di atas 120 rpm.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Terhitung: Sizing Lengkap Sumbu X Printer 3D</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan langkah 10A–10D untuk memverifikasi 17HS4401 pada printer 3D Cartesian berkecepatan 120 mm/s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel verifikasi ukuran motor satu halaman yang siap dipakai dalam laporan desain.</p>
  <h4>Poin bahasan</h4><p>Data beban carriage 0,45 kg, puli GT2 20T (40 mm/rev), target 120 mm/s (180 rpm), akselerasi 2.000 mm/s² [S4]; verifikasi 17HS4401 + A4988 pada 24 V [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan sudut puncak ω = 2π · (v_maks / jarak_per_rev) (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>α = a / r_puli (rad/s²); T_acc = (J_r + m · r_puli²) · α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Carriage m = 0,45 kg, r_puli = 0,00637 m, a = 2,0 m/s² → α = 314 rad/s², J_lin = 0,45 × 0,00637² = 1,83 × 10⁻⁵ kg·m². Dengan J_r = 5,4 × 10⁻⁶ kg·m², T_acc = 2,37×10⁻⁵ × 314 = 0,0074 N·m. Ditambah gesek rel ~0,012 N·m, total 0,0194 N·m; dengan SF = 2,0, T_perlu = 0,039 N·m (jauh di bawah kemampuan 17HS4401 0,40 N·m pada 180 rpm!). Latihan: Hitung ulang T_acc jika massa carriage naik menjadi 1,2 kg dan akselerasi 4,0 m/s².</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tegangan sabuk tepat dan bantalan linier berjalan lancar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka bahasan catu daya Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor NEMA 17 60 mm yang sangat berat hanya demi torsi ekstra yang tidak dibutuhkan, padahal memperbesar inersia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Catu Daya, Kabel, dan Pemasangan Sistem Stepper</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan power supply switching (PSU) yang benar untuk driver chopper, perhitungan daya total banyak sumbu, serta peredaman derau kabel.</p>
  <details>
  <summary><h3>A. Menghitung Daya PSU untuk Multi-Motor Chopper Driver</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa arus total PSU jauh lebih kecil dari jumlah arus fasa motor-motor chopper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rating ampere PSU 12 V atau 24 V yang hemat namun aman untuk 3–4 sumbu CNC/printer 3D.</p>
  <h4>Poin bahasan</h4><p>Prinsip konservasi daya pada buck chopper: P_out,motor = 2·I_rms²·R (belitan diam) [S4]; penambahan margin efisiensi driver 80% dan daya mekanis dinamis [S2]; contoh printer 3D 4 motor [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_motor,diam = 2 · (I_TRIP / √2)² · R = I_TRIP² · R (untuk dua fasa microstepping aktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_PSU,rata ≈ (Σ P_motor_total) / (V_PSU · η_driver) + I_elektronik_lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4 buah motor 17HS4401 (R = 1,5 Ω) disetel I_TRIP = 1,2 A di suplai 24 V. Daya tembaga diam tiap motor = 1,2² × 1,5 = 2,16 W; 4 motor = 8,64 W. Dengan daya mekanis + rugi driver (asumsi total 3× lipat = ~26 W), arus rata-rata PSU 24 V hanya ~1,1 A (bukan 4 × 2,4 = 9,6 A!). Tambahkan beban pemanas lain secara terpisah. Latihan: Hitung arus rata-rata PSU 12 V untuk 3 motor NEMA 23 (R = 1,2 Ω, I_TRIP = 2,5 A) dengan faktor daya dinamis 3×.</p>
  <h4>Batas Cakupan</h4><p>Selalu tambahkan arus pemanas bed/nozzle atau spindel di luar hitungan motor stepper.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6B dan 10D. Menjaga keandalan sistem multi-sumbu.</p>
  <h4>Kesalahan umum</h4><p>Membeli PSU raksasa khusus motor saja karena menjumlahkan rating arus fasa semua motor tanpa membagi dengan rasio buck tegangan.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan Catu Daya 24 V dibanding 12 V</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan arus kabel, rugi panas, dan torsi kecepatan tinggi pada kedua standar tegangan populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menimbang trade-off teknis saat bermigrasi dari arsitektur 12 V ke 24 V.</p>
  <h4>Poin bahasan</h4><p>Arus kabel terpangkas 50% pada daya yang sama [S4]; kenaikan tajam torsi pull-out di atas 250 rpm akibat pengisian induktansi lebih cepat [S2]; pemeriksaan batas tegangan 35 V untuk A4988 dan komponen pemanas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio rugi kabel I²R turun menjadi 1/4 saat tegangan suplai dinaikkan dua kali lipat untuk daya yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk P_tetap: I_24V = ½ · I_12V; P_loss_kabel,24V = ¼ · P_loss_kabel,12V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban total sistem 240 W, PSU 12 V mengalirkan 20 A sedangkan PSU 24 V hanya 10 A — panas di konektor terminal papan kontrol turun 75% sekaligus membuat motor 17HS4401 mencapai kecepatan dua kali lebih tinggi tanpa selip. Latihan: Hitung penurunan persen rugi kabel jika tegangan dinaikkan dari 12 V ke 24 V pada daya tetap 120 W.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kipas pendingin, LED, dan heater cartridge sesuai rating 24 V.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11A. Terhubung ke pemilihan kabel Subbab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan PSU ke 36 V pada papan berbasis A4988 (batas 35 V) sehingga driver langsung rusak.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Kabel, Twist Pair, dan Pencegahan EMI</h3></summary>
  <p><strong>Catatan:</strong> Menata jalur kabel motor bipolar berpulsa chopper agar tidak mengacaukan sinyal endstop dan probe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tata kabel stepper yang rapi dengan pasangan terpilin (twisted pair) dan pemisahan jalur sinyal.</p>
  <h4>Poin bahasan</h4><p>Pasangan kabel A+/A− dan B+/B− dipilin terpisah untuk meniadakan medan magnet radiasi [S4]; pemisahan jarak kabel motor dari kabel limit switch/sensor suhu [S4]; pemilihan AWG 22–20 untuk NEMA 17 fleksibel [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Twisted pair: memutar dua kabel arus pergi-pulang secara rapat agar medan magnet saling meniadakan (common-mode rejection).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resistansi kabel bolak-balik AWG 22 ≈ 0,106 Ω/m; untuk panjang 1,5 m (0,16 Ω), masih kecil dibanding R fasa 1,5 Ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal false trigger pada sakelar limit endstop sumbu Z sering disebabkan kabel endstop diikat sejajar bersama kabel motor chopper A4988 sepanjang 80 cm. Memisahkan jalur kabel sejauh &gt;3 cm dan memilin pasangan A+/A− serta B+/B− menghilangkan gangguan tersebut. Latihan: Mengapa kabel fleksibel multi-serabut (silikon/PVC) wajib dipilih untuk kabel drag chain?</p>
  <h4>Batas Cakupan</h4><p>Untuk kabel CNC industri sangat panjang (&gt;5 m), gunakan kabel berpelindung (shielded) yang di-ground di satu sisi panel saja.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6C. Menjamin kestabilan mesin CNC (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kabel A+ dengan B+ menjadi satu pasangan pilinan (salah pasangan kumparan!).</p>
  </details>
  <details>
  <summary><h3>D. Sakelar Limit (Endstop), Homing, dan Keselamatan Daya</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan prosedur homing otomatis agar sistem open-loop memiliki titik nol absolut terulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang posisi sakelar limit NC (Normally Closed) yang aman dari kabel putus.</p>
  <h4>Poin bahasan</h4><p>Mengapa rangkaian NC lebih aman dibanding NO (kabel putus langsung terbaca sebagai trigger berhenti!) [S4]; urutan homing sumbu Z sebelum X/Y pada CNC untuk mencegah tabrakan mata potong [S4]; tombol E-stop memutus VMOT [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Homing: prosedur gerak lambat menuju sakelar referensi untuk menetapkan koordinat (0, 0, 0) saat mesin pertama dinyalakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan homing awal umumnya disetel rendah (5–20 mm/s) dan dilakukan dua kali sentuh (fast approach + slow retract).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin CNC yang memakai endstop Normally Open (NO), kabel putus di tengah gerak tidak terdeteksi hingga gantry menabrak rangka mekanis. Memakai konfigurasi Normally Closed (NC) memicu alarm stop seketika saat kabel putus. Latihan: Susun urutan homing paling aman bagi mesin router CNC kayu 3-sumbu.</p>
  <h4>Batas Cakupan</h4><p>Akurasi pengulangan (repeatability) sakelar mekanis standar ~±0,05 mm; sensor optik/induktif digunakan untuk presisi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1A. Menghubungkan langsung ke profil gerak Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan posisi terakhir sebelum mati lampu tanpa melakukan homing ulang saat daya menyala kembali.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Energi Regeneratif (Back-EMF) Saat Berhenti Mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan tegangan pada rel VMOT saat beberapa motor berinersia tinggi melambat serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang kapasitor penampung atau dioda TVS pada rel daya untuk mencegah tegangan balik merusak driver.</p>
  <h4>Poin bahasan</h4><p>Motor berputar cepat saat daya dilepas atau diputar manual bertindak sebagai generator AC 2-fasa [S2]; lonjakan tegangan balik dapat menyalakan layar LCD printer 3D tanpa USB/PSU [S4]; perlindungan TVS atau kapasitor besar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Back-driving manual: menarik bed/gantry cepat dengan tangan saat motor mati dapat memicu tegangan puncak berbahaya ke pin VMOT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi kinetik tersimpan E_k = ½ · J · ω²; jika tidak terserap, dapat menaikkan tegangan kapasitor ΔV = √(V_0² + 2·E_k/C) − V_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggeser gantry printer 3D secara kasar dengan tangan dalam keadaan mati menghasilkan tegangan balik di atas 25 V yang menyalakan papan kontrol sesaat dan berisiko merusak A4988. Menggeser dengan pelan atau melepas konektor mencegah kerusakan. Latihan: Hitung kenaikan tegangan pada kapasitor C = 470 μF (awalnya 24 V) bila menerima energi regeneratif 0,05 J.</p>
  <h4>Batas Cakupan</h4><p>Pada sistem industri besar digunakan braking resistor aktif (shunt regulator).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan membuka pembahasan kontrol gerak Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mendorong sumbu X/Y mesin cepat-cepat saat daya mati hingga lampu LED board menyala terang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Profil Gerak: Akselerasi Trapezoid dan S-Curve</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas algoritma perangkat lunak penghasil pulsa STEP yang mencegah missed step dan memperhalus pergerakan mekanis.</p>
  <details>
  <summary><h3>A. Mengapa Start–Stop Instan Gagal pada Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara fisika kebutuhan fase akselerasi (ramp-up) dan deselerasi (ramp-down).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kecepatan start maksimum (v_jerk) dari kecepatan jelajah puncak (v_max).</p>
  <h4>Poin bahasan</h4><p>Batas energi langkah tunggal pull-in [S2]; keterbatasan akselerasi mekanis saat perpindahan f_step terlalu curam [S3]; konsep ramp linear dalam library seperti AccelStepper atau firmware GRBL/Marlin [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Start speed v_0 (pulsa/s): kecepatan tertinggi di mana motor dapat langsung berpindah tanpa tahap percepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>v(t) = v_0 + a · t (selama fase percepatan), dengan a akselerasi konstan (pulsa/s² atau mm/s²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila v_max target adalah 150 mm/s dan akselerasi ditetapkan a = 1.500 mm/s², waktu yang diperlukan untuk mencapai kecepatan puncak adalah t_acc = 150 / 1.500 = 0,10 s dan jarak tempuh percepatan s_acc = ½ × 1.500 × 0,10² = 7,5 mm. Latihan: Hitung jarak percepatan dan waktu yang dibutuhkan bila akselerasi diturunkan ke 500 mm/s².</p>
  <h4>Batas Cakupan</h4><p>Profil pendek (jarak kurang dari 2·s_acc) membentuk profil segitiga yang tidak pernah mencapai v_max.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5A dan 10B. Inti dari algoritma trapezoid Subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menyetel akselerasi terlalu tinggi (misal 10.000 mm/s²) untuk gantry berat sehingga motor selalu selip saat berbalik arah.</p>
  </details>
  <details>
  <summary><h3>B. Profil Kecepatan Trapezoid dan Perhitungan Waktu Tempuh</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tiga fase gerak: percepatan konstan, kecepatan konstan (cruise), dan perlambatan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu total tempuh sebuah segmen gerak linier dari jarak, v_max, dan akselerasi.</p>
  <h4>Poin bahasan</h4><p>Perhitungan s_acc = v_max² / (2·a) [S4]; pembedaan profil trapezoid (s &gt; 2·s_acc) dan segitiga (s ≤ 2·s_acc) [S3]; implementasi real-time timer interrupt mikrokontroler [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Profil trapezoid: grafik v(t) berbentuk trapesium yang menjaga akselerasi konstan di awal dan akhir gerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika s &gt; 2·s_acc: t_total = (v_max / a) + (s / v_max). Jika s ≤ 2·s_acc: t_total = 2 · √(s / a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gantry berpindah sejauh s = 120 mm dengan v_max = 100 mm/s dan a = 1.000 mm/s². Karena s_acc = 100²/(2×1.000) = 5 mm (2·s_acc = 10 mm kurang dari 120 mm), profil berbentuk trapezoid dengan t_total = (100/1.000) + (120/100) = 0,10 + 1,20 = 1,30 s. Latihan: Hitung t_total untuk jarak pendek s = 8 mm dengan parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan junction deviation / sudut belok kontinu antar dua segmen.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12A. Bandingkan dengan S-curve di Subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengira waktu gerak total selalu s / v_max sehingga estimasi waktu cetak 3D meleset jauh pada banyak segmen pendek.</p>
  </details>
  <details>
  <summary><h3>C. Profil S-Curve dan Pembatasan Jerk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pembatasan turunan percepatan (jerk) menekan getaran rangka dan ringing printer 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan profil S-curve dibanding trapezoid pada mesin berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Definisi jerk j = da/dt (mm/s³) [S4]; penghilangan lonjakan gaya mendadak pada saat mulai dan akhir percepatan [S4]; pengurangan cacat ghosting/ringing di sudut tajam cetakan 3D [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jerk (j): laju perubahan akselerasi; pada profil trapezoid nilainya tak terhingga di titik sudut peralihan fase.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan kualitatif: trapezoid memiliki akselerasi lompat instan (0 → a), sedangkan S-curve menaikkannya halus (kurva S).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Printer 3D dengan rangka aluminium yang ringan menampilkan bayangan getaran (ghosting) di sisi sudut kotak saat memakai profil trapezoid 3.000 mm/s². Mengaktifkan input shaping atau S-curve acceleration menurunkan lonjakan inersia rangka tanpa memperlambat waktu cetak terlalu banyak. Latihan: Sebutkan satu kekurangan utama profil S-curve pada mikrokontroler 8-bit.</p>
  <h4>Batas Cakupan</h4><p>Implementasi matematis S-curve 7-segmen penuh memerlukan daya komputasi lebih besar dibanding trapezoid.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12B. Sangat relevan pada printer 3D modern (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah jerk klasik fisika (da/dt) dengan parameter 'jerk' di firmware Marlin (yang sebenarnya kecepatan lompat sudut instan).</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Multi-Sumbu: Algoritma Bresenham dan Interpolasi Linier</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana dua atau tiga motor bergerak serempak mencapai titik tujuan diagonal secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri prinsip dasar algoritma garis Bresenham untuk menggerakkan sumbu X dan Y bersamaan.</p>
  <h4>Poin bahasan</h4><p>Penentuan sumbu dominan (langkah terbanyak) sebagai penentu jadwal pulsa [S4]; pembagian pulsa sumbu minor secara merata berbasis akumulator integer tanpa floating-point [S4]; dasar pergerakan lurus diagonal pada G01 G-code [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linier: koordinasi kecepatan antar-sumbu sehingga perbandingan v_X / v_Y selalu sama dengan ΔX / ΔY.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk garis (ΔX, ΔY) dengan ΔX &gt; ΔY: v_X = v_path · (ΔX / √(ΔX²+ΔY²)), v_Y = v_path · (ΔY / √(ΔX²+ΔY²)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perintah diagonal sejauh ΔX = 400 pulsa dan ΔY = 100 pulsa harus tiba bersamaan. Setiap 4 pulsa X, sumbu Y menerima tepat 1 pulsa sehingga garis benar-benar lurus dengan kemiringan 1:4 tanpa melenceng. Latihan: Tentukan perbandingan laju pulsa X dan Y untuk gerak diagonal (ΔX = 30 mm, ΔY = 40 mm) pada kecepatan vektor 50 mm/s.</p>
  <h4>Batas Cakupan</h4><p>Interpolasi melingkar (G02/G03) membagi busur menjadi segmen garis sangat pendek.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12B. Langsung diterapkan pada Bab 16 (CNC).</p>
  <h4>Kesalahan umum</h4><p>Menggerakkan sumbu X dan Y dengan dua perintah blocking terpisah sehingga kepala cetak membentuk huruf 'L' alih-alih garis miring.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian Timer Interrupt dan Pencegahan Jitter Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Memahami pentingnya lebar pulsa minimum STEP (≥1 μs pada A4988) dan konsistensi jeda antar-pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit waktu eksekusi interrupt agar tidak memicu jitter atau hilangnya langkah pada kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi timing A4988: lebar pulsa HIGH/LOW minimum 1 μs, setup time DIR 200 ns [S1]; dampak interrupt lain (serial/display) terhadap keteraturan pulsa [S4]; keunggulan modul hardware timer pada MCU 32-bit [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jitter pulsa: ketidakteraturan selang waktu antar pulsa STEP yang bertindak seperti kejutan percepatan sesaat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kewajiban timing A4988: t_step_high ≥ 1,0 μs, t_step_low ≥ 1,0 μs, t_dir_setup ≥ 0,2 μs.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan 20.000 pulsa/s, jarak antar pulsa adalah 50 μs. Jika interrupt komunikasi serial menahan CPU selama 80 μs, satu pulsa tertunda lalu dikirim berdesakan sehingga motor kehilangan sinkronisasi dan mendadak stall. Latihan: Hitung persentase variasi kecepatan sesaat bila satu interval 50 μs melompat ke 75 μs akibat jitter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman register DMA tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan membuka bagian pemrograman &amp; kendali Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan fungsi delay() atau printf() berat di dalam loop pembangkit pulsa STEP.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kendali Mikrokontroler dan Firmware Standar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghubungan praktis stepper ke papan Arduino/ESP32 serta pengenalan arsitektur firmware CNC (GRBL) dan printer 3D (Marlin/Klipper).</p>
  <details>
  <summary><h3>A. Pengkabelan Dasar Arduino Uno ke Modul A4988</h3></summary>
  <p><strong>Catatan:</strong> Menyusun koneksi logika minimum 5 V/GND, STEP, DIR, serta jembatan RST–SLP untuk uji putar pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai sistem uji motor NEMA 17 pada satu sumbu dengan benar dan aman.</p>
  <h4>Poin bahasan</h4><p>Pemetaan pin: STEP → D3, DIR → D2, ENABLE → D8 (opsional), RST dijembatani ke SLP [S1]; kesamaan referensi GND antara logika 5 V dan suplai motor VMOT [S1]; pemasangan kapasitor 100 μF [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Common Ground: koneksi wajib antara GND mikrokontroler dan GND catu daya motor agar level sinyal logika terbaca akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan penyalaan uji aman: upload kode → sambungkan kabel motor → ukur V_ref (hanya VDD aktif) → nyalakan VMOT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian uji 1-sumbu menggunakan 17HS4401, A4988 (R100, V_ref = 0,80 V), PSU 12 V 3 A, dan Arduino Uno. Program mengirim 200 pulsa dengan durasi 2.000 μs HIGH dan 2.000 μs LOW (periode 4.000 μs) menghasilkan tepat 1 putaran penuh (250 pulsa/s = 75 rpm pada full-step). Latihan: Hitung jeda mikrodetik antar pulsa untuk mencapai 120 rpm pada mode 1/4 step (800 pulsa/rev).</p>
  <h4>Batas Cakupan</h4><p>Pastikan pin 3,3 V ESP32 kompatibel dengan logika VDD A4988 (rentang resmi 3,0–5,5 V) [S1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6A dan 7D. Melandasi kode akselerasi Subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pin RST dan SLP mengambang (floating) sehingga IC A4988 tetap tertidur dan motor sama sekali tidak bergerak.</p>
  </details>
  <details>
  <summary><h3>B. Pembangkitan Pulsa STEP/DIR Tanpa Library vs AccelStepper</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan loop pulsa manual dengan library non-blocking berfitur akselerasi trapezoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang struktur program yang dapat menggerakkan banyak motor sekaligus sambil membaca sensor.</p>
  <h4>Poin bahasan</h4><p>Kelemahan delayMicroseconds() blocking pada sistem multi-sumbu [S4]; keunggulan metode run() non-blocking di AccelStepper [S4]; contoh pengaturan setMaxSpeed() dan setAcceleration() dalam satuan pulsa/s [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Non-blocking code: pola program yang mengecek waktu micros() tanpa menghentikan CPU agar tugas lain tetap responsif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu antar pulsa t_p = 1.000.000 / f_step (μs).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua sumbu motor digerakkan secara paralel dengan `stepperX.run()` dan `stepperY.run()` di dalam `loop()` utama. Ketika batas suhu atau tombol stop ditekan, program merespons dalam hitungan mikrodetik karena tidak terblokir fungsi `delay()`. Latihan: Tentukan nilai `setMaxSpeed()` (pulsa/s) untuk target 180 rpm pada mode 1/8 microstep.</p>
  <h4>Batas Cakupan</h4><p>Library AccelStepper standar di Arduino Uno 16 MHz efektif hingga ~4.000 pulsa/s per motor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13A. Diperluas ke arsitektur firmware CNC Subbab 13C.</p>
  <h4>Kesalahan umum</h4><p>Memanggil `Serial.println()` di dalam loop pembangkit pulsa sehingga laju langkah anjlok drastis.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Firmware CNC: Parameter Inti GRBL</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara kerja pengurai G-code terbuka GRBL dan parameter kalibrasi utamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menyetel parameter `$100`–`$102` (steps/mm), `$110`–`$112` (max rate), dan `$120`–`$122` (acceleration).</p>
  <h4>Poin bahasan</h4><p>Fungsi CNC Shield V3 berbasis GRBL 1.1 pada Arduino Uno [S4]; pemetaan perintah gerak cepat G00, linier G01, dan homing `$H` [S4]; pengaktifan mode laser `$32` dan hard/soft limits [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter GRBL `$100` (X), `$101` (Y), `$102` (Z) menyimpan nilai steps/mm hasil perhitungan Bab 9.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus koreksi kalibrasi aktual: steps/mm_baru = steps/mm_lama × (jarak_perintah / jarak_ukur_aktual).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji sumbu X CNC, diperintahkan gerak 100,0 mm namun kaliper mengukur 99,2 mm dengan setelan `$100 = 320,0`. Nilai baru yang benar: `$100 = 320,0 × (100,0 / 99,2) = 322,58` steps/mm. Latihan: Hitung `$102` baru jika perintah turun Z 50,0 mm menghasilkan gerak terukur 50,8 mm (nilai awal 400,0).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas konfigurasi dasar GRBL 1.1; versi 32-bit FluidNC/grblHAL mengikuti konsep parameter serupa.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9A–9C. Diterapkan penuh pada Bab 16 (CNC).</p>
  <h4>Kesalahan umum</h4><p>Mengubah nilai steps/mm secara drastis untuk menutupi masalah sabuk kendur atau missed step.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Firmware Printer 3D: Marlin dan Klipper</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pemrosesan G-code terpusat di board (Marlin) vs pemrosesan berat di host komputer (Klipper).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan parameter penggerak stepper pada kedua ekosistem utama printer 3D.</p>
  <h4>Poin bahasan</h4><p>Peran board 32-bit modern menjalankan Marlin dengan driver A4988/TMC2209 [S4]; konsep Klipper membagi tugas kalkulasi S-curve/input shaping ke SBC (Raspberry Pi) dan pengiriman pulsa cepat ke MCU [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Input shaping: penyaringan frekuensi getaran rangka mekanis secara digital agar cetak kecepatan tinggi bebas ringing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi Klipper `rotation_distance` (mm/rev) = (S_rev · M_micro) / steps_per_mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sumbu X menggunakan puli GT2 20T (40 mm/rev). Di Marlin ditulis `80 steps/mm` (untuk 1/16), sedangkan di Klipper ditulis `rotation_distance: 40` dan `microsteps: 16` (tidak perlu hitung ulang saat microstepping diubah!). Latihan: Hitung nilai `rotation_distance` Klipper untuk sumbu Z yang memakai ulir T8 4-start (lead 8 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi thermistor pemanas atau bed leveling otomatis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13C. Dipakai langsung pada Bab 15 (printer 3D).</p>
  <h4>Kesalahan umum</h4><p>Menyalin file konfigurasi firmware dari tipe printer berbeda tanpa memverifikasi arah putar motor dan steps/mm.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Arah, Jarak, dan Log Komunikasi G-Code</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan verifikasi gerak langkah demi langkah sebelum memasang mata pisau atau memanaskan nozzle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji keamanan G91/G01 dan membalik arah sumbu lewat perangkat lunak atau penukaran kabel.</p>
  <h4>Poin bahasan</h4><p>Tiga cara membalik arah motor stepper: (1) ubah flag invert di firmware, (2) balik posisi konektor 4-pin 180°, atau (3) tukar polaritas satu kumparan saja (A+ dengan A−) [S6]; penggunaan mode relatif G91 untuk uji aman jarak kecil [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>G90: mode koordinat absolut terhadap titik nol; G91: mode koordinat inkremental relatif terhadap posisi terakhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh uji aman pertama: `G91` lalu `G01 X10 F300` (gerak pelan 10 mm ke kanan pada 300 mm/menit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menguji sumbu Y printer baru, perintah `G01 Y10` justru menggerakkan meja menjauh dari arah positif. Dengan membalik konektor 4-pin 180° (saat daya mati!) atau mengubah parameter `$3` di GRBL, arah sumbu langsung benar tanpa menyolder ulang. Latihan: Mengapa menukar A+ dengan B+ justru membuat motor hanya bergetar di tempat?</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah membalik konektor 4-pin dalam keadaan driver aktif berdaya.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka perbandingan uji bangku di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan uji homing cepat sebelum memverifikasi arah gerak positif tiap sumbu dan fungsi tiap endstop.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengukuran, Uji Bangku, dan Karakterisasi Stepper</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur laboratorium sederhana untuk memverifikasi resistansi, induktansi, torsi tahan, dan batas kecepatan stall suatu motor stepper.</p>
  <details>
  <summary><h3>A. Pengukuran Resistansi (R) dan Induktansi (L) Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur parameter elektrik fasa dengan LCR meter dan metode 4-kawat untuk mengecek spesifikasi katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji keseimbangan simetri antar fasa A dan B serta mendeteksi gulungan rusak.</p>
  <h4>Poin bahasan</h4><p>Toleransi wajar pabrikan ±10% untuk R dan ±20% untuk L pada 17HS4401 [S5]; pengukuran induktansi idealnya dilakukan di frekuensi 1 kHz [S2]; pemeriksaan isolasi kumparan terhadap bodi casing ≥100 MΩ pada 500 V DC [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri fasa: kesamaan nilai resistansi dan induktansi antara kumparan A dan B (deviasi wajar kurang dari 3–5%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus uji 17HS4401: R = 1,35–1,65 Ω; L = 2,24–3,36 mH; R_isolasi ≥ 100 MΩ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran LCR meter pada motor baru menunjukkan fasa A (R = 1,48 Ω, L = 2,75 mH) dan fasa B (R = 1,51 Ω, L = 2,82 mH), keduanya dalam toleransi pabrikan. Sebaliknya, bila fasa A terbaca 0,85 Ω, itu menandakan lilitan terhubung singkat (shorted turns). Latihan: Tentukan rentang lulus R dan L untuk motor berlabel R = 2,0 Ω ±10% dan L = 3,5 mH ±20%.</p>
  <h4>Batas Cakupan</h4><p>Mengukur L dengan multimeter biasa tidak mungkin; gunakan LCR meter portabel.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2D dan 3C. Mendukung diagnosis kerusakan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan 0,15 Ω akibat kabel probe multimeter murah sebagai kerusakan lilitan motor.</p>
  </details>
  <details>
  <summary><h3>B. Uji Holding Torque Sederhana Menggunakan Lengan Timbangan</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi torsi tahan statis NEMA 17 secara akurat dengan lengan pengunci dan timbangan digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur titik terlepasnya (slip) rotor saat berarus nominal untuk mengonfirmasi holding torque.</p>
  <h4>Poin bahasan</h4><p>Rancangan tuas tegak lurus panjang L = 0,10 m dipasang di poros D-shaft [S2]; pencatatan pembacaan gaya maksimum sesaat sebelum rotor 'melompat' satu langkah [S4]; perbandingan terhadap angka katalog 40 N·cm [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_h,ukur = F_maks · L = (m_gram / 1000) · 9,81 · L (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengujian dilakukan dengan kedua fasa diberi arus DC sesuai rating (atau satu fasa dikali √2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan L = 0,10 m dipasang pada 17HS4401 berarus 1,7 A per fasa di posisi full-step. Timbangan mencapai puncak 410 g sebelum rotor melompat ke langkah berikutnya: T_h = 0,410 × 9,81 × 0,10 = 0,402 N·m (40,2 N·cm, tepat sesuai spesifikasi 40 N·cm!). Latihan: Hitung T_h bila lengan L = 0,08 m mencatat massa puncak 350 g.</p>
  <h4>Batas Cakupan</h4><p>Uji statis dilakukan singkat (di bawah 2 menit) agar motor tidak overheat bila suhu ruang panas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1D. Melengkapi uji dinamis Subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur torsi dengan beban terus menarik selama 10 menit hingga suhu lilitan mendongkrak resistansi dan menurunkan hasil uji.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Kurva Pull-Out Kecepatan Tinggi di Bangku Uji</h3></summary>
  <p><strong>Catatan:</strong> Mengukur batas kecepatan maksimum sebelum stall pada berbagai tegangan (12 V vs 24 V) dan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat grafik perbandingan kecepatan stall aktual untuk memilih setelan driver paling optimal.</p>
  <h4>Poin bahasan</h4><p>Metode ramp lambat menaikkan kecepatan hingga terdengar bunyi stall/kehilangan langkah [S2]; pengujian dengan beban gesek terukur atau roda inersia kecil [S3]; pembuktian langsung keunggulan 24 V dibanding 12 V [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan stall tanpa beban: laju pulsa maksimum saat rotor gagal lagi mengikuti putaran medan stator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji 3× berurutan per tegangan dan ambil nilai konservatif 80% sebagai batas kerja aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji bangku 17HS4401 + A4988 pada mode 1/16 menunjukkan batas stall tanpa beban naik dari ~520 rpm pada 12 V menjadi ~980 rpm pada 24 V dengan arus I_TRIP sama 1,2 A. Latihan: Jika kecepatan stall aktual terukur 750 rpm, berapa batas kerja aman 80% (dalam rpm dan pulsa/s pada mode 1/8)?</p>
  <h4>Batas Cakupan</h4><p>Uji tanpa beban memberi batas atas ideal; dengan beban nyata nilainya pasti lebih rendah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5B dan 11B. Verifikasi nyata desain Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencatat kecepatan saat motor masih berbunyi mendengung tapi poros sudah diam sebagai kecepatan maksimum.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Suhu Casing dan Stabilitas Termal 1 Jam</h3></summary>
  <p><strong>Catatan:</strong> Mengonfirmasi bahwa motor dan driver tetap di bawah batas aman setelah mencapai kesetimbangan termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memplot kurva kenaikan suhu ΔT(t) dan mengaitkannya dengan kelas isolasi B (130 °C).</p>
  <h4>Poin bahasan</h4><p>Spesifikasi kenaikan suhu maks 80 °C di atas ambien pada 17HS4401 (rating penuh dua fasa) [S5]; pencatatan suhu permukaan casing motor dan heatsink A4988 tiap 10 menit dengan termometer IR [S4]; penurunan V_ref bila casing &gt; 65–70 °C [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas suhu aman sentuh/kerja rangka plastik cetak 3D: jaga casing motor ≤ 60 °C agar braket PLA tidak melunak!</p>
  <h4>Rumus &amp; prosedur</h4><p>T_lilitan_perkiraan ≈ T_casing + 15 hingga 25 °C; pastikan tetap kurang dari 130 °C (Kelas B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji 1 jam motor ekstruder terpasang di braket plastik PLA, suhu casing mencapai 64 °C (melampaui titik lunak PLA ~55–60 °C!) sehingga braket melengkung dan sabuk mengendur. Menurunkan I_TRIP dari 1,4 A ke 1,0 A menurunkan suhu casing ke 46 °C. Latihan: Hitung estimasi suhu lilitan dalam bila suhu casing stabil di 72 °C pada suhu ruang 30 °C.</p>
  <h4>Batas Cakupan</h4><p>Termometer IR dapat meleset pada logam aluminium mengilap; tempelkan sepotong lakban hitam matte di titik ukur.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7C. Sangat penting pada printer 3D berbraket plastik (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menilai aman/tidaknya suhu hanya setelah motor berjalan 2 menit pertama.</p>
  </details>
  <details>
  <summary><h3>E. Pengamatan Bentuk Gelombang Arus Fasa dengan Osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kualitas regulasi chopper dan bentuk gelombang sinus microstepping menggunakan probe arus atau tegangan R_S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca distorsi riak arus, waktu off-time, dan kesimetrian gelombang kuadratur A–B.</p>
  <h4>Poin bahasan</h4><p>Pembacaan langsung jatuh tegangan kecil melintasi resistor sense R_S [S1]; pengecekan beda fase tepat 90° antara fasa A dan fasa B [S2]; deteksi tanda saturasi/kurang tegangan saat gelombang sinus 'terpotong datar' di kecepatan tinggi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Clipping tegangan: perubahan bentuk arus dari sinus halus menjadi segitiga/datar akibat V_BB tidak lagi mampu melawan X_L + E_b.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_fasa(t) = V_sense(t) / R_S (A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mode 1/16 kecepatan rendah, osiloskop memperlihatkan gelombang arus sinus rapi di kedua kanal dengan selisih fase 90° dan riak gergaji halus di puncaknya. Saat kecepatan dinaikkan tinggi di 12 V, gelombang mengempis jauh di bawah puncak I_TRIP — bukti nyata torsi jatuh. Latihan: Jika R_S = 0,10 Ω dan puncak osiloskop terbaca 115 mV, berapa arus puncak aktual fasa?</p>
  <h4>Batas Cakupan</h4><p>Gunakan probe diferensial atau hati-hati terhadap posisi klip ground osiloskop agar tidak menghung-singkat resistor sense.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka bab aplikasi pertama: Printer 3D (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menjepit klip ground osiloskop ke pin 1A atau 1B output H-bridge sehingga langsung memicu hubung singkat ke ground bumi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Printer 3D: Kinematika dan Kualitas Cetak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep stepper, microstepping, sabuk GT2, dan ulir T8 secara khusus pada arsitektur printer 3D modern.</p>
  <details>
  <summary><h3>A. Arsitektur Cartesian, CoreXY, dan Peran Masing-Masing Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pemetaan gerak motor X/Y/Z/E pada printer 3D Cartesian biasa versus CoreXY.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan inersia rendah CoreXY dan menghitung gerak motor A/B.</p>
  <h4>Poin bahasan</h4><p>Motor independen X dan Y pada Cartesian (bed-slinger) [S4]; gerak diferensial dua motor tetap A dan B pada CoreXY (ΔX = ½(ΔA+ΔB), ΔY = ½(ΔA−ΔB)) [S4]; penurunan massa bergerak Y untuk cetak lebih cepat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>CoreXY: kinematika sabuk paralel dua motor diam yang menggerakkan satu kepala cetak ringan secara diagonal.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔA = ΔX + ΔY; ΔB = ΔX − ΔY.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada printer CoreXY, untuk menggerakkan kepala cetak murni +10 mm ke kanan (ΔX = +10, ΔY = 0), motor A dan B berputar sama-sama +10 mm searah. Untuk bergerak diagonal 45° (ΔX = +10, ΔY = +10), motor A berputar +20 mm sedangkan motor B diam! Latihan: Tentukan arah dan jarak putar motor A &amp; B untuk perintah gerak murni ΔY = −15 mm.</p>
  <h4>Batas Cakupan</h4><p>Keselarasan tegangan kedua sabuk CoreXY wajib identik agar hasil cetak persegi tidak miring.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9A. Mendasari kalibrasi sumbu ekstruder Subbab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan motor stepper saat cetak CoreXY berbentuk jajar genjang padahal penyebabnya tegangan sabuk A dan B tidak seimbang.</p>
  </details>
  <details>
  <summary><h3>B. Ekstruder Direct Drive versus Bowden dan Kalibrasi E-Steps</h3></summary>
  <p><strong>Catatan:</strong> Mengkaitkan torsi pendorong filamen, rasio girboks ekstruder, dan kalibrasi langkah ekstrusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan mengkalibrasi nilai E-steps agar volume plastik terkeluar akurat.</p>
  <h4>Poin bahasan</h4><p>Perbandingan bobot carriage rendah pada Bowden vs kontrol retraksi presisi pada Direct Drive [S4]; kebutuhan torsi tinggi saat mencetak filamen fleksibel TPU [S4]; prosedur kalibrasi tanda 100 mm filamen [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>E-steps (steps/mm): jumlah pulsa stepper yang dibutuhkan untuk mendorong tepat 1 mm filamen ke dalam nozzle.</p>
  <h4>Rumus &amp; prosedur</h4><p>E-steps_teoretis = (S_rev · M_micro · i_gear) / (π · d_roda_pendorong).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ekstruder direct drive memakai motor 1,8°/step, mode 1/16, girboks i = 3, dan roda pendorong diameter efektif d = 7,3 mm. Maka E-steps = (200×16×3) / (π×7,3) = 418,6 steps/mm. Saat uji dorong 100 mm terukur 98,0 mm, E-steps baru = 418,6 × (100/98) = 427,1 steps/mm. Latihan: Hitung E-steps teoretis ekstruder non-geared (i = 1) dengan roda diameter 11,0 mm pada mode 1/16.</p>
  <h4>Batas Cakupan</h4><p>Pastikan nozzle cukup panas dan uji dilakukan pelan (60 mm/menit) agar tidak terjadi slip roda gigi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9D dan 13C. Menjamin akurasi dimensi cetak.</p>
  <h4>Kesalahan umum</h4><p>Memaksa motor ekstruder pancake tipis mendorong filamen kencang pada suhu nozzle terlalu rendah hingga roda gigi menggerus filamen.</p>
  </details>
  <details>
  <summary><h3>C. Sumbu Z Ganda (Dual-Z), Keselarasan Gantry, dan Z-Wobble</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengkabelan dua motor sumbu Z (paralel vs independen) dan menghilangkan garis gelombang vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keuntungan koneksi dual-Z independen dan mengeliminasi cacat Z-wobble.</p>
  <h4>Poin bahasan</h4><p>Koneksi paralel membagi arus dua motor dari satu driver (perlu arus lebih besar) vs dua driver terpisah untuk auto-leveling gantry [S4]; penyebab Z-wobble akibat ulir T8 bengkok dan solusi pemisahan beban aksial [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Z-wobble: pola gelombang periodik berulang tiap 8 mm (sesuai lead ulir T8) pada dinding vertikal hasil cetak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dua motor Z identik disambung paralel pada satu A4988, arus masing-masing motor menjadi ≈ ½ · I_TRIP total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Printer berframe lebar memakai dua motor Z paralel (masing-masing butuh 0,6 A). Agar tidak kehilangan langkah, driver A4988 tunggal disetel I_TRIP = 1,2 A (total), namun lebih baik memakai dua driver terpisah sehingga fitur Z-tilt otomatis aktif. Latihan: Bagaimana membedakan cacat Z-wobble (lead 8 mm) dari cacat suhu bed berdenyut (periode tidak terikat ulir)?</p>
  <h4>Batas Cakupan</h4><p>Menahan ujung atas ulir T8 secara kaku justru memperparah Z-wobble bila poros sedikit melengkung.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9B dan 9E. Berdampak langsung pada kualitas lapisan.</p>
  <h4>Kesalahan umum</h4><p>Menyambung dua motor sumbu Z secara seri lalu bingung ketika torsi kecepatan naik turun melampaui tegangan suplai 12 V.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Layer Shifting: Diagnosis Akar Penyebab</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode penelusuran cepat mengapa lapisan cetakan tiba-tiba bergeser beberapa milimeter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisolasi penyebab pergeseran lapisan (missed step, puli longgar, arus terlalu tinggi/rendah, atau tabrakan nozzle).</p>
  <h4>Poin bahasan</h4><p>Puli grub screw longgar di poros D-shaft sebagai penyebab mekanis tersering [S5]; thermal shutdown driver A4988 karena V_ref ketinggian [S1]; akselerasi/kecepatan travel melebihi kurva pull-out [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Layer shift: pergeseran mendadak koordinat X atau Y pada ketinggian lapisan tertentu yang menetap hingga cetak selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan berurutan: (1) grub screw &amp; tegangan sabuk → (2) suhu IC A4988 → (3) V_ref → (4) akselerasi/jerk → (5) halangan mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Printer selalu mengalami layer shift X sebesar 4 mm tepat setelah cetak berjalan 25 menit pada bagian infill zig-zag cepat. Pengukuran menemukan heatsink A4988 panas ekstrem dan memicu thermal shutdown sesaat. Menurunkan V_ref dari 1,1 V ke 0,85 V dan menambah kipas kotak kontrol menyelesaikan masalah tuntas. Latihan: Bagaimana cara menandai poros dengan spidol permanen untuk langsung membuktikan puli selip?</p>
  <h4>Batas Cakupan</h4><p>Layer shift dapat juga berasal dari kesalahan file G-code yang korup di kartu SD.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6E dan 12A. Bagian dari diagnostik Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan arus driver ketika terjadi layer shift padahal penyebab sebenarnya adalah driver yang kepanasan (thermal shutdown).</p>
  </details>
  <details>
  <summary><h3>E. Optimasi Akustik dan Kebisingan Printer 3D</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan suara bising gerak printer tanpa mengorbankan kualitas maupun kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan mode microstepping, peredam karet NEMA 17, dan pilihan driver untuk printer yang tenang.</p>
  <h4>Poin bahasan</h4><p>Pemasangan peredam getaran karet (stepper damper) menurunkan transmisi suara ke rangka logam [S4]; manfaat microstepping 1/16 dan peningkatan ke driver StealthChop (TMC2209) [S4]; pemisahan resonansi kipas pendingin dari suara motor [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Transmisi getaran struktur: perambatan frekuensi audio 200–2.000 Hz dari stator motor langsung ke pelat aluminium rangka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengurangan bising paling efektif secara berurutan: (1) ganti ke driver TMC senyap → (2) pasang kaki busa/karet → (3) turunkan kecepatan travel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan pelat karet damper pada motor X/Y memang mengurangi suara rangka hingga ~6 dB, tetapi karet yang terlalu lentur bisa sedikit mengurangi ketajaman sudut cetakan. Pindah dari A4988 ke TMC2209 langsung memotong kebisingan lebih jauh tanpa mengorbankan kekakuan mekanis. Latihan: Sebutkan dua risiko apabila mengencangkan sabuk terlalu kuat pada motor yang dipasang karet damper.</p>
  <h4>Batas Cakupan</h4><p>Untuk aplikasi CNC berbeban potong tinggi, karet damper tidak boleh dipakai karena merusak kekakuan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan membuka aplikasi beban berat: Mesin CNC (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memasang stepper damper lunak pada mesin router CNC kayu lalu mengalami getaran mata pisau hebat saat memotong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Mesin CNC dan Pemosisian Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tuntutan berbeda pada mesin CNC: beban gaya potong eksternal, kekakuan mekanis, penggunaan motor ganda gantry, dan perlindungan debu.</p>
  <details>
  <summary><h3>A. Perbedaan Beban CNC versus Printer 3D</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan gaya kontak spindel dengan beban inersia bebas printer 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa mesin CNC memerlukan margin torsi jauh lebih besar dan tidak boleh memakai karet damper.</p>
  <h4>Poin bahasan</h4><p>Gaya potong horisontal/aksial bervariasi dari kayu/aluminium [S4]; beban kejut akibat mata pisau menyentuh mata kayu [S4]; keharusan rangka kaku dan transmisi ulir lead/ball screw dibanding sabuk tipis [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Defleksi sumbu: lenturan fisik rangka atau poros akibat gaya potong yang langsung menjadi galat ukuran benda kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin keamanan torsi CNC dianjurkan SF = 2,0–2,5 (vs 1,5–2,0 pada printer 3D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat memotong kayu lapis 12 mm dengan router 500 W, gaya potong samping dapat melonjak tiba-tiba dari 20 N menjadi 80 N saat mengenai simpul kayu. Tanpa motor bertorsi cukup (biasanya NEMA 23 atau NEMA 17 besar) dan ulir kokoh, sumbu kehilangan langkah dan merusak benda kerja. Latihan: Sebutkan tiga alasan mengapa sabuk GT2 6 mm kurang cocok untuk router CNC pemotong aluminium.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi feed-rate/chipload spindel per jenis logam secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10A dan 9C. Dasar konfigurasi CNC Subbab 16B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan setelan arus hemat dan motor kecil ala printer 3D untuk memotong kayu keras pada kecepatan umpan tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Sinkronisasi Dua Motor Gantry (Dual-Y / A-Slave) dan Auto-Squaring</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengkabelan dua motor sumbu Y agar gantry lebar tidak mengalami puntiran miring (racking).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur mode clone/slave driver pada papan CNC Shield dan melakukan penyikuan (squaring) sumbu.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan dua motor pada gantry lebar (&gt;50 cm) [S4]; keharusan membalik arah salah satu motor karena terpasang saling berhadapan [S4]; penggunaan dua sakelar endstop independen untuk auto-squaring otomatis saat homing [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Racking: distorsi gantry berbentuk jajaran genjang saat salah satu sisi bergerak mendahului sisi lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah motor Y2 selalu berlawanan terhadap Y1 bila kedua poros menghadap ke luar berseberangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Router CNC meja 100×100 cm memakai dua motor NEMA 23 pada sumbu Y dengan driver terpisah. Saat satu motor kehilangan langkah karena mata bor macet, gantry langsung terpuntir miring. Fitur homing dual-endstop otomatis menyikukan kembali gantry setiap mesin dihidupkan. Latihan: Bagaimana cara mengecek ketepatan siku rangka CNC menggunakan metode pengukuran diagonal?</p>
  <h4>Batas Cakupan</h4><p>Pada CNC Shield V3 (GRBL 1.1 standar), pin clone sumbu A hanya meniru pulsa Y tanpa dukungan endstop terpisah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11D dan 13C. Mencegah cacat persegi benda kerja.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik polaritas satu motor Y pada mode dual-motor sehingga gantry langsung terpelintir keras saat uji gerak pertama.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Motor dan Driver untuk CNC Hobby versus Semi-Industri</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik peralihan dari NEMA 17 + A4988 ke NEMA 23 + DM542/TB6600.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang pasangan tegangan–arus driver eksternal untuk router kayu ukuran menengah.</p>
  <h4>Poin bahasan</h4><p>Batas praktis A4988 pada CNC mini PCB/laser (di bawah 30×18 cm) [S1]; kebutuhan driver kotak logam terpisah (DM542/TB6600, 24–48 V, 2–4 A) untuk NEMA 23 [S4]; keamanan isolasi optocoupler input STEP/DIR [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Optocoupler input: isolasi optik pada driver CNC eksternal yang mencegah gangguan listrik dari spindel masuk ke papan kontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh pasangan standar: CNC 3018 (NEMA 17 + A4988 24 V) vs Router 6090 (NEMA 23 2,8 A + DM542 36 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada router pemotong akrilik/kayu 60×90 cm, NEMA 23 (torsi 1,8 N·m, 2,8 A, L = 2,5 mH) dipasangkan dengan driver DM542 dan PSU 36 V memberi percepatan dan torsi tinggi dengan suhu dingin tanpa risiko thermal shutdown seperti modul PCB kecil. Latihan: Jelaskan keuntungan isolasi optocoupler saat kabel spindel router 1,5 kW bersebelahan dengan kabel kontrol.</p>
  <h4>Batas Cakupan</h4><p>Untuk produksi pabrik 24/7 kecepatan tinggi, motor servo closed-loop (Buku 17) lebih dianjurkan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7B dan 10D. Mendukung ketahanan EMI Subbab 16D.</p>
  <h4>Kesalahan umum</h4><p>Memaksa driver modul kecil A4988 menjalankan motor NEMA 23 3 A hingga chip meledak.</p>
  </details>
  <details>
  <summary><h3>D. Mitigasi EMI dari Spindel Router dan Perlindungan Debu</h3></summary>
  <p><strong>Catatan:</strong> Melindungi sinyal pulsa STEP/DIR CNC dari lonjakan derau spindel berdaya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tata letak kotak kontrol CNC yang memisahkan kabel daya spindel dari kabel kontrol stepper.</p>
  <h4>Poin bahasan</h4><p>Gangguan RFI dari sikat router AC atau inverter VFD memicu langkah hantu (phantom steps) [S4]; pemakaian filter ferit, kabel shielded, dan star-grounding [S4]; penyekatan kotak elektronik terhadap debu serbuk kayu/aluminium konduktif [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Star grounding: menghubungkan seluruh jalur ground pengaman ke satu titik baut pusat saja guna mencegah loop arus gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak pemisahan minimum kabel kontrol bertegangan 5 V dari kabel daya spindel: ≥ 10 cm (atau bersilangan tegak lurus 90°).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin CNC tiba-tiba berhenti atau sumbu Z turun liar setiap kali router kayu dinyalakan. Penambahan inti ferit pada kabel daya spindel, penggantian kabel limit ke tipe berpelindung, dan pemisahan jalur kabel 12 cm melenyapkan seluruh false alarm. Latihan: Mengapa debu serpihan aluminium jauh lebih berbahaya dibanding serbuk kayu di dalam kotak driver?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter EMI VFD industri 3-fasa penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11C. Menjaga keandalan jangka panjang mesin CNC.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk gulungan kabel daya spindel dan kabel sinyal STEP/DIR di dalam satu pipa kabel sempit yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Mesin Laser Engraver dan Plotter: Kecepatan Tanpa Gaya Potong</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi prinsip CNC untuk beban ultra-ringan berkecepatan tinggi dengan sabuk GT2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan optimasi sizing mesin laser/plotter dari mesin milling.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan gaya potong kontak membuat akselerasi dan massa carriage menjadi faktor dominan [S4]; pemilihan motor NEMA 17 pendek (induktansi rendah) untuk respon tajam [S5]; pencocokan laju pulsa mikrostep pada kecepatan 300–500 mm/s [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Overscanning: gerak perpanjangan di luar area gambar laser agar kecepatan sumbu sudah stabil saat sinar menyala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak overscan minimum ≈ v_scan² / (2 · a) (sama dengan jarak percepatan trapezoid Bab 12B!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin laser engraver memindai gambar pada kecepatan 250 mm/s dengan akselerasi 2.500 mm/s². Sebelum titik nyala laser, kepala harus diberi ruang percepatan/overscan sejauh s_acc = 250² / (2 × 2.500) = 12,5 mm di kiri dan kanan gambar. Latihan: Hitung jarak overscan yang dibutuhkan bila kecepatan scan naik menjadi 400 mm/s (a = 4.000 mm/s²).</p>
  <h4>Batas Cakupan</h4><p>Keselamatan optik sinar laser berada di luar cakupan buku motor listrik ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantar ke varian khusus stepper Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan motor NEMA 23 berat pada kepala laser engraver hingga tidak mampu mencapai kecepatan pindai tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Motor Stepper Linier, Geared, dan Waterproof</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas variasi mekanis khusus motor stepper 2-fasa yang sering dijumpai di aplikasi dispenser, optik, dan otomasi kompak.</p>
  <details>
  <summary><h3>A. Linear Stepper Motor: Captive, Non-Captive, dan External</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga arsitektur motor stepper yang mengintegrasikan mur ulir langsung di dalam rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tipe linear stepper yang sesuai untuk aktuator katup, pipet otomatis, atau fokus kamera.</p>
  <h4>Poin bahasan</h4><p>Perbedaan poros bergerak tanpa berputar (captive), ulir tembus (non-captive), dan ulir luar (external) [S2]; penghematan ruang karena tidak perlu kopling tambahan [S4]; perhitungan gaya dorong aksial [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Captive linear actuator: motor dengan mekanisme anti-putar internal sehingga poros hanya bergerak maju–mundur secara linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya linier F = (2π · T · η) / L_s (identik dengan Bab 9B, dengan panjang langkah per pulsa = L_s / (S_rev · M)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah aktuator linear stepper 200 step/rev memakai ulir internal lead 1,0 mm/rev. Pada mode full-step, tiap pulsa mendorong poros maju tepat 1,0 / 200 = 0,005 mm (5 μm!), ideal untuk sistem fokus mikroskop atau dispenser tinta presisi. Latihan: Hitung resolusi linier per pulsa bila mode diubah ke 1/4 step.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motor linear maglev berkecepatan tinggi (dibahas pada Buku 20).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9B. Menunjukkan perluasan konsep stepper ke gerak linier.</p>
  <h4>Kesalahan umum</h4><p>Memilih tipe non-captive tanpa memasang rel anti-putar eksternal pada ujung beban sehingga ulir hanya berputar di tempat.</p>
  </details>
  <details>
  <summary><h3>B. Geared Stepper Motor (28BYJ-48 dan Planetary NEMA 17)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis rasio reduksi tepat, backlash girboks, dan koreksi perhitungan langkah per putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani rasio gigi desimal (seperti 63,68395:1 pada 28BYJ-48) tanpa menimbulkan drift sudut.</p>
  <h4>Poin bahasan</h4><p>Anatomi girboks reduksi internal 28BYJ-48 (unipolar 5 V, ≈4.075,77 half-step/rev) [S6]; keunggulan torsi tinggi planetary gearbox logam untuk NEMA 17 (rasio 5:1, 10:1, 27:1) [S4]; cara mengukur backlash nyata [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Backlash sudut: gerak bebas sudut poros keluaran sebelum gigi di dalam kotak reduksi saling menempel saat arah dibalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio sebenarnya = hasil kali rasio setiap pasangan gigi reduksi (misal: (32/9)·(22/11)·(26/9)·(31/10) ≈ 63,684).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Banyak tutorial menulis 28BYJ-48 memiliki 4.096 half-step/rev, padahal rasio girboks nyatanya ~63,684:1 sehingga jumlah sebenarnya ≈ 4.076 langkah/putaran! Setelah 100 putaran, kesalahan asumsi 20 langkah per putaran akan meleset hampir setengah putaran penuh. Latihan: Hitung torsi keluaran NEMA 17 planetary 10:1 (η = 0,85) jika torsi motor awal 0,25 N·m.</p>
  <h4>Batas Cakupan</h4><p>Hati-hati terhadap beban kejut yang dapat mematahkan gigi nilon kecil pada 28BYJ-48.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9D. Relevan untuk robot edukasi dan katup HVAC.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan rasio girboks bulat 64:1 pada 28BYJ-48 untuk aplikasi pelacak bintang atau jam presisi.</p>
  </details>
  <details>
  <summary><h3>C. Stepper Motor Tahan Air/Debu (Rating IP65/IP67)</h3></summary>
  <p><strong>Catatan:</strong> Memahami perlindungan casing, seal poros, dan konektor kedap air untuk lingkungan keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kebutuhan rating IP dan dampak termal akibat tertutup rapatnya casing motor.</p>
  <h4>Poin bahasan</h4><p>Konstruksi o-ring, gland kabel kedap, dan shaft seal pada stepper outdoor/pabrik makanan [S4]; penurunan kapasitas panas (derating) karena aliran udara pendingin hilang [S4]; penambahan gesekan torsi dari seal [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Rating IP65: kedap debu penuh dan tahan semprotan air bertekanan rendah; IP67: tahan rendaman sementara (1 m, 30 menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Motor IP65 tertutup rapat umumnya memerlukan penurunan arus I_TRIP sekitar 10–15% dari versi terbuka standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin pencuci pertanian luar ruang, motor stepper IP65 dipilih dengan kabel langsung keluar melalui gland karet dan dioleskan pelumas anti-korosi pada poros baja tahan karat (stainless steel). Latihan: Sebutkan satu alasan mengapa rating IP65 tetap tidak menjamin aman dari kondensasi uap air di dalam casing bila suhu berubah drastis.</p>
  <h4>Batas Cakupan</h4><p>Untuk aplikasi benar-benar terendam dalam air lama, gunakan motor hidrolik atau segel mekanis khusus.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14D. Melengkapi variasi lingkungan operasi.</p>
  <h4>Kesalahan umum</h4><p>Membuka pelat belakang motor stepper IP65 di lapangan lalu menutupnya kembali tanpa mengganti atau memeriksa gasket o-ring.</p>
  </details>
  <details>
  <summary><h3>D. Stepper Poros Berlubang (Hollow Shaft) dan Dual-Shaft</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan desain poros tembus untuk jalur kabel/laser atau pemasangan encoder tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih varian dual-shaft untuk memasang indikator manual atau encoder deteksi missed-step.</p>
  <h4>Poin bahasan</h4><p>Kegunaan poros belakang (dual-shaft) untuk memasang knob putar manual, rem, atau optical encoder [S4]; kegunaan hollow shaft untuk melewatkan sinar optik, vakum, atau selang udara melalui pusat putar [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Dual-shaft: motor stepper dengan poros baja menonjol di sisi depan maupun belakang casing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penambahan beban encoder di poros belakang sangat kecil (J_enc kurang dari 10⁻⁷ kg·m²) sehingga tidak mengubah dinamika akselerasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin pick-and-place SMT memakai stepper hollow shaft agar saluran isap vakum masuk dari belakang poros dan menarik komponen SMD tepat di ujung depan tanpa selang melilit. Latihan: Sebutkan satu kegunaan praktis poros belakang (dual-shaft) pada sumbu router CNC manual.</p>
  <h4>Batas Cakupan</h4><p>Sistem closed-loop stepper (dengan encoder di dual-shaft) merupakan jembatan menuju Buku 17 (Motor Servo).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3E. Pengantar transisi ke teknologi closed-loop.</p>
  <h4>Kesalahan umum</h4><p>Memasang beban berat besar di kedua ujung poros dual-shaft tanpa menghitung batas beban radial bantalan.</p>
  </details>
  <details>
  <summary><h3>E. Motor Stepper 3-Fasa dan 5-Fasa: Gambaran Perbandingan</h3></summary>
  <p><strong>Catatan:</strong> Mengenal sekilas keunggulan sudut langkah 1,2°/0,72° dan torsi lebih rata pada sistem industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan alasan industri memilih stepper 3-fasa atau 5-fasa dibanding 2-fasa standar.</p>
  <h4>Poin bahasan</h4><p>Sudut langkah 1,2° (3-fasa) dan 0,72° (5-fasa) mengurangi resonansi alami secara drastis [S2]; kehalusan gerak dan efisiensi kecepatan menengah lebih unggul [S3]; keterbatasan harga driver yang jauh lebih mahal dibanding A4988 [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Motor 5-fasa: konfigurasi pentagon/bintang dengan 500 langkah penuh per putaran (0,72°/step).</p>
  <h4>Rumus &amp; prosedur</h4><p>Riak torsi statis motor 5-fasa jauh lebih kecil (~1,9%) dibanding motor 2-fasa uncompensated (~29,3%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin pengujian laboratorium optik yang tidak mentoleransi getaran langkah mikro meski tanpa microstepping kompleks, motor 5-fasa 0,72°/step mampu bergerak sangat mulus, tetapi dengan biaya sistem 4–6× lebih tinggi dari paket 17HS4401 + A4988. Latihan: Bandingkan jumlah langkah penuh per putaran pada motor 2-fasa, 3-fasa (50 gigi), dan 5-fasa (50 gigi).</p>
  <h4>Batas Cakupan</h4><p>Buku ini memusatkan perancangan dan driver pada motor 2-fasa bipolar/unipolar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka pembahasan diagnostik Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengendalikan motor stepper 3-fasa (3 kabel) menggunakan dua modul A4988 2-fasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Diagnosis Kerusakan, Overheating, dan Perawatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur sistematis mencari akar masalah bila stepper hanya bergetar, kehilangan langkah, panas ekstrem, atau bersuara tidak wajar.</p>
  <details>
  <summary><h3>A. Pohon Diagnosis: Motor Hanya Bergetar Tanpa Berputar</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan empat penyebab paling klasik motor stepper 'gemetar di tempat'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki masalah motor bergetar dalam kurang dari 5 menit tanpa membongkar rangka.</p>
  <h4>Poin bahasan</h4><p>Penyebab 1: dua kabel fasa tertukar pasangannya (mis. A+ masuk B+) [S6]; Penyebab 2: satu dari empat kabel putus (hanya 1 fasa aktif) [S4]; Penyebab 3: kecepatan start terlalu tinggi tanpa ramp [S2]; Penyebab 4: beban mekanis macet [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Single-phasing: kondisi motor hanya menerima arus di satu kumparan akibat kabel putus atau konektor longgar sehingga tidak ada arah putar pasti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: matikan daya → ukur resistansi pasangan kabel → turunkan kecepatan uji ke 50 pulsa/s → lepas beban poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah memasang konektor baru, NEMA 17 hanya bergetar maju–mundur di tempat sambil mendengung keras. Uji kontinuitas menemukan dua pin tengah kabel tersilang sehingga fasa A dan B tercampur. Menukar kembali dua kabel tengah langsung membuat motor berputar mulus. Latihan: Bagaimana gejala suara motor jika hanya satu kabel yang terputus di tengah drag chain?</p>
  <h4>Batas Cakupan</h4><p>Jangan membiarkan motor bergetar tertahan lama di arus penuh karena akan memanaskan casing dan driver.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2D dan 14A. Bagian dari diagnostik menyeluruh Subbab 18B.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan trimpot V_ref ke maksimum ketika motor bergetar padahal masalahnya urutan kabel salah.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Missed Step: Mekanis, Termal, atau Elektrikal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode pengujian eliminasi bertahap untuk mengetahui mengapa posisi akhir selalu meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kehilangan langkah akibat torsi kurang, driver kepanasan, atau interferensi pulsa.</p>
  <h4>Poin bahasan</h4><p>Tanda mekanis: meleset selalu di titik posisi fisik tertentu (rel seret/kotor) [S4]; tanda termal: muncul hanya setelah 15–30 menit operasi [S1]; tanda elektrikal: acak mengikuti siklus nyala spindel/beban listrik lain [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Missed step berulang: posisi selalu meleset searah saat kecepatan tinggi; selip kopling: meleset acak kedua arah meski pulsa benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai posisi awal dengan spidol antara poros dan puli, jalankan 20 siklus bolak-balik, lalu periksa kesejajaran tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumbu Y mesin CNC kehilangan langkah 2 mm tiap kali melintasi sisi belakang meja. Saat daya dimatikan dan didorong tangan, terasa hambatan keras di rel belakang akibat serpihan kayu menumpuk di linear bearing. Pembersihan dan pelumasan menyelesaikan masalah. Latihan: Sebutkan satu ciri yang membedakan missed step akibat driver thermal shutdown dari missed step akibat akselerasi berlebih.</p>
  <h4>Batas Cakupan</h4><p>Pengujian wajib menyertakan pemeriksaan kekencangan baut kopling dan puli terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15D. Terhubung ke manajemen termal Subbab 18C.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan steps/mm di firmware untuk mengompensasi langkah yang hilang.</p>
  </details>
  <details>
  <summary><h3>C. Pengelolaan Panas Motor dan Driver pada Operasi Jangka Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa motor stepper normal terasa hangat (45–60 °C) namun berbahaya bila &gt;80 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan penurun arus diam (hold current reduction) dan pendinginan aktif untuk umur panjang.</p>
  <h4>Poin bahasan</h4><p>Batas suhu kelas isolasi B (130 °C) pada 17HS4401 [S5]; praktik baik menurunkan arus 50% saat motor diam (standby current) pada driver modern [S4]; risiko magnet ferit/NdFeB melemah permanen pada suhu di atas 80–120 °C [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Demagnetisasi termal: penurunan permanen fluks magnet rotor akibat paparan suhu ekstrem berkepanjangan sehingga torsi motor menyusut selamanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Menurunkan arus saat diam dari 100% ke 50% menurunkan panas tembaga diam sebesar (0,5)² = 0,25 (hemat panas 75%!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Printer 3D di ruang tertutup (chamber 50 °C) membuat motor ekstruder mencapai 92 °C sehingga melunakkan filamen PLA sebelum masuk nozzle (heat creep / extruder jam). Menambahkan heatsink sirip + kipas kecil dan menurunkan I_TRIP 20% menjaga suhu casing aman di 58 °C. Latihan: Hitung persentase penghematan panas saat arus diam diturunkan dari 1,6 A ke 1,0 A.</p>
  <h4>Batas Cakupan</h4><p>Driver A4988 standar tidak punya fitur penurun arus otomatis saat diam tanpa memanipulasi V_ref eksternal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6E dan 14D. Memperpanjang umur bantalan dan isolasi.</p>
  <h4>Kesalahan umum</h4><p>Memasang kipas pendingin langsung ke permukaan casing tetapi menutup seluruh aliran keluar udara di dalam kotak kontrol.</p>
  </details>
  <details>
  <summary><h3>D. Perawatan Preventif: Pelumasan Ulir, Ketegangan Sabuk, dan Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menyusun jadwal perawatan rutin bulanan agar sistem stepper menjaga akurasi tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan pembersihan, pelumasan, dan pemeriksaan kekencangan mekanis tanpa merusak komponen.</p>
  <h4>Poin bahasan</h4><p>Pelumasan ulir T8/ball screw dengan gemuk litium putih atau oli mesin ringan (bukan pelarut WD-40 murni) [S4]; pengecekan tegangan sabuk GT2 dan keausan gigi puli [S4]; inspeksi rutin konektor 4-pin terhadap oksidasi atau longgar [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Preventive maintenance: tindakan berkala sebelum terjadi kerusakan mendadak atau kehilangan langkah di tengah produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal praktis tiap 200 jam kerja: bersihkan rel/ulir → lumasi tipis → cek baut kopling/puli → cek suhu konektor &amp; kipas driver.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin router CNC kayu, serbuk kayu halus menempel di gemuk kental ulir hingga membentuk pasta abrasif. Membersihkan dengan kain kering lalu melumasi ulang dengan pelumas kering PTFE menjaga kelancaran ulir dan menurunkan arus beban gesek. Latihan: Sebutkan dua alasan mengapa menyemprot WD-40 standar ke bantalan bola dapat merusak bantalan dalam jangka panjang.</p>
  <h4>Batas Cakupan</h4><p>Bantalan bola tertutup (sealed bearing) motor stepper sendiri umumnya tidak memerlukan pelumasan ulang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9 dan 16. Menjaga keandalan jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Mengoleskan gemuk tebal ke sabuk karet GT2 yang justru mempercepat degradasi karet dan menyebabkan selip.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memperbaiki Driver vs Mengganti Motor Stepper</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kriteria ekonomis dan teknis penggantian komponen saat terjadi kegagalan permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyimpulkan apakah kerusakan berasal dari kabel, modul A4988, atau internal motor.</p>
  <h4>Poin bahasan</h4><p>Fakta bahwa motor stepper tidak memiliki sikat sehingga sangat awet (sering &gt;10.000 jam, hanya dibatasi bantalan) [S4]; kerapuhan relatif IC driver dan konektor dibanding stator baja [S1]; prosedur tukar silang (swap test) antar-sumbu untuk isolasi cepat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Swap test: menukar posisi kabel/driver sumbu bermasalah dengan sumbu normal untuk memastikan sumber kerusakan dalam 2 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika masalah berpindah sumbu saat driver ditukar → driver rusak. Jika masalah tetap di motor yang sama → motor/kabel bermasalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumbu X tiba-tiba berhenti bekerja. Setelah daya dimatikan, driver A4988 sumbu X ditukar dengan sumbu Y. Ketika daya dinyalakan, kini sumbu Y yang mati sedangkan X hidup normal. Kesimpulan pasti: modul A4988 sumbu X rusak dan cukup diganti modul baru. Latihan: Jelaskan mengapa swap test wajib selalu dilakukan dalam keadaan daya VMOT dan VDD mati.</p>
  <h4>Batas Cakupan</h4><p>Selalu periksa dulu apakah kabel X juga memiliki kerusakan hubung singkat sebelum memasang driver baru ke sumbu bermasalah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan membuka studi integrasi menyeluruh Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang modul driver baru ke soket yang masih terhubung ke kabel motor terhubung-singkat tanpa pengecekan multimeter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Transisi Sistem: Kapan Beralih dari Stepper ke Closed-Loop</h2></summary>
<p><strong>Catatan:</strong> Bab penutup analitis sebelum proyek akhir ini memetakan batas kinerja stepper open-loop dan pengantar objektif menuju Buku 17 (Motor Servo).</p>
  <details>
  <summary><h3>A. Tiga Batas Utama Stepper Open-Loop</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi efisiensi energi, batas kecepatan puncak, dan ketiadaan verifikasi posisi aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi gejala bahwa suatu aplikasi sudah melampaui kapasitas stepper open-loop.</p>
  <h4>Poin bahasan</h4><p>Arus penuh konstan menyebabkan efisiensi rendah dan panas tinggi pada beban ringan [S2]; penurunan torsi tajam di atas 600–1.000 rpm [S3]; ketidakmampuan mendeteksi atau mengoreksi missed step secara real-time [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kegagalan toleransi: kondisi di mana satu kali missed step mengakibatkan kerugian finansial atau bahaya keselamatan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria evaluasi beralih: (1) kebutuhan kecepatan kontinu &gt; 1.000 rpm, (2) beban kejut tak terduga, (3) efisiensi baterai kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin CNC ukir patung 3D yang berjalan 14 jam nonstop di kayu keras, satu kali missed step pada jam ke-11 langsung membuang bahan kayu mahal. Penambahan encoder umpan balik (closed-loop stepper atau servo) mencegah kerugian tersebut. Latihan: Bandingkan disipasi daya diam motor stepper vs motor servo saat keduanya menahan beban 0 N·m.</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak membahas detail tuning PID encoder (lihat Buku 17).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5 dan 18. Menyiapkan perbandingan kuantitatif Subbab 19B.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah ukuran motor stepper open-loop terus-menerus selalu lebih baik daripada beralih ke servo.</p>
  </details>
  <details>
  <summary><h3>B. Stepper Closed-Loop (Hybrid Servo) sebagai Jembatan Arsitektur</h3></summary>
  <p><strong>Catatan:</strong> Mengenal konsep penambahan encoder magnetik di poros belakang motor stepper NEMA 17/23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat penghematan panas dan koreksi posisi pada motor stepper ber-encoder.</p>
  <h4>Poin bahasan</h4><p>Penggunaan motor bipolar 2-fasa yang sama ditambah encoder magnetik dan kontrol arus dinamis berbasis error posisi [S4]; penurunan konsumsi arus otomatis saat beban ringan [S4]; sinyal alarm saat posisi gagal dikejar [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Closed-loop stepper: motor stepper yang arus fasanya diatur otomatis sesuai selisih posisi aktual encoder terhadap perintah STEP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetap memakai antarmuka STEP/DIR yang kompatibel dengan controller GRBL/Marlin standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti NEMA 23 open-loop pada sumbu X router CNC dengan NEMA 23 closed-loop menurunkan suhu casing motor dari 65 °C menjadi 42 °C pada beban ringan dan menghilangkan kecemasan missed step selama pemotongan cepat. Latihan: Sebutkan dua perbedaan utama antara closed-loop stepper dan AC/DC servo murni.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi PID penuh serta driver servo dibahas khusus pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19A. Memberi opsi peningkatan yang realistis.</p>
  <h4>Kesalahan umum</h4><p>Memasang encoder pada stepper open-loop tanpa driver closed-loop lalu mengira sistem akan otomatis mengoreksi diri.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Biaya versus Kinerja: Unipolar, Bipolar, dan Servo</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan total biaya kepemilikan dan performa tiga kelas aktuator posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan rekomendasi arsitektur berbasis anggaran proyek dan tuntutan kecepatan/presisi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan objektif kelas harga di bawah Rp100 ribu (unipolar 28BYJ-48), kelas Rp200–500 ribu (NEMA 17 + A4988/TMC2209), dan kelas &gt;Rp1 juta (servo/closed-loop) [S4]; ketepatan fungsi masing-masing [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Cost-per-axis: biaya total satu sumbu lengkap (motor + driver + sebagian PSU + kabel + sensor posisi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio kinerja/biaya berfokus pada target spesifikasi nyata, bukan spesifikasi tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek pemutar kamera time-lapse lambat bertenaga baterai 5 V tidak memerlukan servo maupun NEMA 23; motor 28BYJ-48 atau NEMA 17 kecil ber-sleep mode memberi rasio biaya/kinerja terbaik. Sebaliknya, CNC logam profesional wajib melirik servo (Buku 17). Latihan: Buat rekomendasi aktuator untuk alat penggulung kumparan meja otomatis.</p>
  <h4>Batas Cakupan</h4><p>Angka biaya bersifat ilustratif relatif untuk perbandingan kelas rekayasa.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 19B. Menutup diskusi strategis sebelum proyek akhir Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memilih sistem termahal karena mengira spesifikasi tertinggi selalu paling baik untuk proyek sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Standar Dokumentasi Proyek dan Tabel Ringkasan Parameter</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format lembar dokumentasi satu halaman untuk sistem sumbu berbasis stepper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan seluruh parameter elektrik, mekanis, dan firmware agar mudah dipelihara.</p>
  <h4>Poin bahasan</h4><p>Komponen wajib dokumentasi: model motor, R/L/I/T_h, skema kabel warna fasa, nilai R_S dan V_ref driver, jumper microstep, nilai steps/mm, akselerasi, dan log suhu [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline record: catatan parameter awal saat mesin terbukti berjalan baik untuk acuan pemulihan bila terjadi gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist dokumentasi: (1) motor &amp; warna kabel, (2) driver &amp; V_ref, (3) PSU &amp; V_BB, (4) mekanis &amp; steps/mm, (5) hasil uji suhu &amp; stall.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika papan kontrol printer 3D rusak tersambar petir, keberadaan satu halaman catatan (`17HS4401`, R100, V_ref 0,85 V, 1/16, X=80, Y=80, Z=400, E=418,6) memungkinkan pemulihan penuh sistem dalam 30 menit tanpa kalibrasi ulang dari nol. Latihan: Isi daftar 5 parameter firmware wajib yang harus dicadangkan pada mesin CNC GRBL.</p>
  <h4>Batas Cakupan</h4><p>Mendukung kemudahan pemeliharaan lintas teknisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13 dan 14. Diterapkan langsung pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan seluruh kalibrasi mesin hanya di dalam memori EEPROM papan tanpa pernah mencatat cadangannya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Konsep Kunci dan Jembatan ke Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Merekam benang merah bipolar vs unipolar, A4988, dan microstepping sebagai pijakan ke sistem closed-loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kembali perbedaan inti seluruh topik utama Buku 16 dan kesiapan melangkah ke Buku 17.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi keunggulan bipolar 1,41× torsi atas unipolar [S2]; disiplin setelan arus chopper A4988 (V_ref = 8·I·R_S) [S1]; trade-off resolusi vs torsi inkremental microstepping [S3]; arah lanjut ke Buku 17 (Servo Closed-Loop) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kesinambungan rumpun: Buku 15 (PMDC kontinu) → Buku 16 (Stepper open-loop) → Buku 17 (Servo closed-loop) → Buku 19 (BLDC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lima prinsip emas stepper: (1) pilih bipolar bila perlu torsi padat, (2) selalu pakai driver chopper + V_BB tinggi, (3) setel V_ref sesuai R_S nyata, (4) gunakan microstepping untuk kehalusan, (5) pakai ramp akselerasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sumbu berkecepatan 1.200 rpm (di atas batas efektif stepper 17HS4401 24 V) membutuhkan torsi kontinu 0,35 N·m serta koreksi galat posisi kurang dari 0,05° saat beban kejut muncul; pada daya panas diam 2 fasa aktif, stepper dengan arus 1,2 A/fasa dan R = 1,5 Ω mendisipasi P = 2 × (1,2)² × 1,5 = 4,32 W (2,16 W/fasa) terus-menerus, sehingga kondisi ini memenuhi kriteria migrasi ke motor servo closed-loop (Buku 17). Latihan: Hitung selisih daya panas diam (2 fasa aktif) antara stepper 17HS4401 tersebut (I = 1,2 A, R = 1,5 Ω) dan motor servo tanpa beban dengan arus diam 0,1 A pada resistansi ekuivalen 1,5 Ω (petunjuk: P_servo = 2 × 0,1² × 1,5 = 0,03 W; selisih ΔP = 4,29 W).</p>
  <h4>Batas Cakupan</h4><p>Penutup analitis sebelum proyek terpadu Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1–19 menuju proyek integrasi akhir Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan perhitungan torsi pull-out dan V_ref saat merakit proyek akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Proyek Integrasi: Sistem Meja Linier CNC 2-Sumbu</h2></summary>
<p><strong>Catatan:</strong> Bab terakhir ini memandu perancangan penuh dari spesifikasi awal hingga pengujian akhir untuk sebuah meja pemosisian linier X–Y berbasis 17HS4401 dan A4988.</p>
  <details>
  <summary><h3>A. Spesifikasi Target Meja Linier X–Y (200×200 mm)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter kinerja kuantitatif untuk alat pemosisian optik/plotter otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan target beban, resolusi, kecepatan maksimum, dan batas keamanan termal proyek.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi: area kerja 200×200 mm, massa beban 1,2 kg, kecepatan target 120 mm/s, akselerasi 1.000 mm/s², resolusi ≤ 0,02 mm/pulsa, transmisi sabuk GT2 puli 20T, dan suhu casing ≤ 55 °C [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Design Brief: dokumen target awal yang menguji keberhasilan seluruh keputusan pemilihan komponen di langkah berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target steps/mm = 80,00 (0,0125 mm/pulsa ≤ 0,02 mm/pulsa target).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan target 120 mm/s dan jarak per putaran 40 mm (GT2 20T), kecepatan putar maksimum motor adalah n_maks = (120 / 40) × 60 = 180 rpm dan laju pulsa puncak f_step = 120 × 80 = 9.600 pulsa/s (aman untuk Arduino Uno/GRBL!). Latihan: Hitung ulang n_maks dan f_step bila kecepatan target dinaikkan menjadi 200 mm/s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan sistem gerak X–Y tanpa kepala pemanas atau laser.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10 dan 13. Langkah 1 proyek akhir.</p>
  <h4>Kesalahan umum</h4><p>Memulai perakitan rangka tanpa menentukan target massa beban dan kecepatan gerak.</p>
  </details>
  <details>
  <summary><h3>B. Sizing Akhir Motor 17HS4401 dan Verifikasi Torsi–Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kecukupan torsi 17HS4401 dengan margin SF = 2,0 pada akselerasi target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung torsi percepatan, torsi gesek, dan total torsi perlu dibanding kapasitas 17HS4401.</p>
  <h4>Poin bahasan</h4><p>Data terverifikasi 17HS4401 (0,40 N·m, J_r = 5,4 × 10⁻⁶ kg·m², R = 1,5 Ω, L = 2,8 mH) [S5]; perhitungan J_lin massa 1,2 kg pada r_puli = 6,37 mm [S2]; verifikasi kecepatan 180 rpm pada 24 V [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_perlu = SF · (T_gesek + T_acc) (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>J_lin = m · r² = 1,2 × (0,00637)² = 4,87 × 10⁻⁵ kg·m²; α = a / r = 1,0 / 0,00637 = 157,0 rad/s².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Total inersia J_tot = 5,4×10⁻⁶ + 4,87×10⁻⁵ = 5,41×10⁻⁵ kg·m². Torsi percepatan T_acc = 5,41×10⁻⁵ × 157,0 = 0,0085 N·m. Ditambah torsi gesek rel linear (μ = 0,04) sebesar 0,04×1,2×9,81×0,00637 = 0,0030 N·m, total 0,0115 N·m. Dengan SF = 2,0, T_perlu = 0,023 N·m (sangat aman di bawah kapasitas 17HS4401 di 180 rpm!). Latihan: Hitung T_perlu jika akselerasi dinaikkan menjadi 3,0 m/s².</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan gesek tambahan kabel drag chain kaku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 20A. Mengonfirmasi pilihan motor untuk BOM Subbab 20C.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem memerlukan motor raksasa padahal perhitungan membuktikan 17HS4401 sudah memiliki margin besar.</p>
  </details>
  <details>
  <summary><h3>C. Desain Elektrikal, BOM, dan Penyetelan V_REF A4988</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar komponen kelistrikan lengkap: 2× 17HS4401, 2× A4988, PSU 24 V, kapasitor, dan endstop NC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung V_ref optimal dan ukuran PSU untuk meja X–Y dengan margin aman.</p>
  <h4>Poin bahasan</h4><p>Pemilihan modul A4988 beresistor R100 (0,10 Ω) dengan target arus dingin I_TRIP = 1,0 A (V_ref = 0,80 V) [S1]; PSU 24 V / 2,5 A (cadangan aman &gt;2× arus rata-rata) [S4]; 2× kapasitor 100 μF/50 V dan 2× endstop NC [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar BOM kelistrikan terpadu beserta nilai rating komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_REF = 8 × 1,0 × 0,10 = 0,80 V (bila modul R050, gunakan 0,40 V). Daya diam per motor = 1,0² × 1,5 = 1,5 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada V_ref = 0,80 V (I_TRIP = 1,0 A), daya panas tembaga tiap motor turun dari 8,67 W (rating penuh) menjadi hanya 1,5 W (turun 83%!) sambil tetap menghasilkan torsi tahan ≈ 0,40 × (1,0/1,7) = 0,235 N·m (10× lipat di atas T_perlu!). Rugi panas driver A4988 hanya ≈ 0,85 W per chip. Latihan: Tentukan nilai V_ref bila yang tersedia adalah modul R068 (0,068 Ω).</p>
  <h4>Batas Cakupan</h4><p>Pastikan pin MS1–MS3 ketiga-tiganya terpasang jumper HIGH untuk mode 1/16.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 20B dan Bab 6–7. Siap dirakit dan dikonfigurasi di Subbab 20D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kode SMD resistor sense (R100 vs R050) pada kedua modul A4988.</p>
  </details>
  <details>
  <summary><h3>D. Konfigurasi Firmware GRBL dan Kalibrasi Akhir</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan parameter `$100`, `$101`, `$110`, `$111`, `$120`, `$121`, serta homing ke papan kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji akurasi dimensi 100×100 mm dan mengkalibrasi selisih mekanis.</p>
  <h4>Poin bahasan</h4><p>Daftar perintah GRBL: `$100=80`, `$101=80`, `$110=7200` (120 mm/s = 7.200 mm/mnt), `$111=7200`, `$120=1000`, `$121=1000`, `$22=1` (homing aktif) [S4]; verifikasi uji silang dua diagonal persegi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan kecepatan feed GRBL adalah mm/menit (bukan mm/s!): kalikan mm/s × 60.</p>
  <h4>Rumus &amp; prosedur</h4><p>120 mm/s × 60 s/mnt = 7.200 mm/menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah homing `$H` berhasil, mesin diperintahkan menggambar kotak 100×100 mm dengan pena plotter. Pengukuran kaliper menunjukkan X = 99,8 mm, Y = 100,1 mm, dan diagonal keduanya tepat 141,3 mm (siku sangat baik). Koreksi halus `$100 = 80 × (100/99,8) = 80,16` dan `$101 = 80 × (100/100,1) = 79,92`. Latihan: Hitung nilai `$110` dalam mm/mnt jika kecepatan target diubah ke 150 mm/s.</p>
  <h4>Batas Cakupan</h4><p>Pastikan parameter `$20=1` (soft limits) diaktifkan setelah homing terverifikasi agar tidak menabrak ujung rel.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 20C dan 13C. Dilanjutkan ke uji ketahanan Subbab 20E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 120 langsung ke `$110` karena lupa mengonversi mm/s ke mm/menit sehingga mesin bergerak sangat pelan.</p>
  </details>
  <details>
  <summary><h3>E. Uji Ketahanan 1 Jam, Pengukuran Suhu, dan Serah Terima</h3></summary>
  <p><strong>Catatan:</strong> Melakukan pengujian keandalan berulang untuk memastikan nol missed step dan suhu casing aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi protokol uji lulus/gagal akhir untuk meja linier CNC 2-sumbu.</p>
  <h4>Poin bahasan</h4><p>Siklus bolak-balik diagonal 100×100 mm selama 60 menit penuh [S4]; pemeriksaan suhu motor (≤55 °C) dan driver (≤65 °C) tiap 15 menit [S1]; verifikasi akhir kembalinya pena tepat ke titik tanda (0,0) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pengulangan (repeatability test): deviasi posisi kembali ke titik nol setelah ratusan siklus gerak penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus: deviasi kembali ke (0,0) ≤ ±0,1 mm; suhu casing motor ≤ 55 °C; suhu heatsink A4988 ≤ 65 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah 60 menit siklus bolak-balik nonstop (sekitar 800 persegi), titik pena kembali tepat menumpuk di titik awal (deviasi kurang dari 0,05 mm, LULUS), suhu casing kedua 17HS4401 stabil di 43 °C (LULUS), dan heatsink A4988 di 51 °C dengan kipas mini (LULUS). Latihan: Sebutkan satu catatan perawatan preventif yang wajib disertakan di panduan pengguna alat ini.</p>
  <h4>Batas Cakupan</h4><p>Selesai seluruh 20 bab Blueprint Buku 16. Materi motor servo closed-loop dilanjutkan pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Bab 1–20 Blueprint Buku 16.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan proyek meja linier tanpa pernah melakukan uji siklus panjang 1 jam untuk memvalidasi kestabilan termal driver.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Evaluasi Akhir dan Kesiapan Reproduksi</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan paket akhir meja linier X–Y sehingga dapat direplikasi ulang tanpa kalibrasi dari nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum seluruh berkas desain, parameter GRBL, dan log uji termal menjadi satu dossier produksi yang rapi.</p>
  <h4>Poin bahasan</h4><p>Arsip konfigurasi GRBL (`$100`–`$121`) dan skema kabel warna fasa [S4]; pencatatan nilai R_S dan V_ref kedua modul A4988 [S1]; daftar periksa suku cadang cepat habis (sabuk GT2, sekering, modul cadangan) [S5]; rekomendasi jalur belajar menuju closed-loop servo [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dossier produksi: kumpulan dokumen final terverifikasi yang mencakup BOM, wiring, setelan firmware, dan hasil uji ketahanan 1 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek akhir: simpan cadangan parameter GRBL dengan perintah `$$` ke berkas teks bersama foto orientasi modul A4988 dan titik ukur V_ref.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berkas cadangan proyek memuat `17HS4401`, R_S = 0,10 Ω, V_ref = 0,80 V, `$100=80,16`, `$101=79,92`, dan suhu casing 43 °C. Latihan: Susun daftar 4 suku cadang wajib disiapkan agar downtime mesin kurang dari 15 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan sistem kontrol closed-loop PID penuh (lihat Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menutup penuh seluruh rangkaian 20 bab (101 subbab) Blueprint Buku 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan backup nilai kalibrasi `$$` sehingga saat papan Arduino diganti seluruh ukuran sumbu harus diukur ulang.</p>
  </details>
</details>

<details>
<summary><h2>Sumber Acuan Utama</h2></summary>
<p>Seluruh spesifikasi A4988, 17HS4401, teori langkah diskret, microstepping, serta aplikasi CNC dan printer 3D merujuk pada daftar pustaka terverifikasi berikut.</p>
<ul>
  <li><strong>[S1]</strong> Allegro MicroSystems, LLC. (2014). A4988 DMOS Microstepping Driver with Translator and Overcurrent Protection (Datasheet 4988-DS, Rev. 4). Worcester, MA: Allegro MicroSystems.</li>
  <li><strong>[S2]</strong> Acarnley, P. P. (2002). Stepping Motors: A Guide to Theory and Practice (4th ed.). London: Institution of Electrical Engineers (IET).</li>
  <li><strong>[S3]</strong> Kenjo, T., & Sugawara, A. (1994). Stepping Motors and Their Microprocessor Controls (2nd ed.). Oxford: Oxford University Press.</li>
  <li><strong>[S4]</strong> Hughes, A., & Drury, B. (2019). Electric Motors and Drives: Fundamentals, Types and Applications (5th ed.). Oxford: Newnes/Elsevier.</li>
  <li><strong>[S5]</strong> National Electrical Manufacturers Association (NEMA) & 17HS4401 Standard Specification (42×40 mm, 1,8°/step, 1,7 A/fasa, 1,5 Ω, 2,8 mH, 40 N·cm).</li>
  <li><strong>[S6]</strong> Jones, D. W. (1998). Control of Stepping Motors: A Tutorial (University of Iowa Computer Science Technical Guide).</li>
</ul>
</details>
