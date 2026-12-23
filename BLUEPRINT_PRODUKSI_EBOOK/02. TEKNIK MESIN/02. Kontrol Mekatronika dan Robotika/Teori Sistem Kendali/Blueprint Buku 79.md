<h1>Kendali Proses Industri: Kaskade, Feedforward, dan Override</h1>

<h2>Daftar Bab Buku 79</h2>

<p><strong>Batas Cakupan:</strong> Struktur loop proses industri: kaskade (master–slave, syarat pemilihan secondary loop), feedforward (disturbance measurement, dynamic feedforward pengantar), ratio control, split-range, selective/override control; decoupling multivariabel pengantar; penalaan loop lapangan (step test, bump test, tuning tab); dokumentasi loop — P&amp;ID loop number, instrumen tag (ANSI/ISA-5.1-2024 pengantar); loop check; diagnosis gangguan loop (stick-slip, stiction sekilas); peran PLC/DCS sebagai pelaksana. TIDAK membahas pemrograman PLC dan interlock (milik rumpun PLC, SCADA, dan Otomasi Pabrik), tidak membahas protokol instrumen pintar (HART — milik Buku 44, Kontrol Mekatronika dan Robotika), dan tidak membahas perancangan P&amp;ID penuh (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Peta Arsitektur Kendali Proses Industri</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan evolusi dari loop umpan balik tunggal menuju struktur multiloop lanjutan (kaskade, feedforward, rasio, split-range, dan override) serta mengunci batas cakupan terhadap otomasi PLC dan protokol instrumen.</p>

  <details>
  <summary><h3>A. Hierarki kendali proses dari loop tunggal ke arsitektur multiloop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan alasan teknis peralihan dari pengendali PID tunggal ke struktur kendali proses majemuk pada pabrik kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Keterbatasan PID tunggal terhadap gangguan dominan dan waktu tunda besar; klasifikasi loop umpan balik, kaskade, feedforward, rasio, split-range, dan override; kriteria kompleksitas-manfaat di lantai pabrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PV (Process Variable), SP (Set Point), OP atau MV (Manipulated Variable), DV (Disturbance Variable), loop SISO (Single-Input Single-Output), serta lapisan kendali regulatori dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kebutuhan peningkatan struktur mengikuti tiga cek berurutan: (1) identifikasi variansi PV terhadap batas mutu, (2) telusuri apakah gangguan terukur sebelum memengaruhi PV, (3) pilih struktur paling sederhana yang menurunkan IAE secara signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penukar panas uap-ke-air, tekanan pasokan uap yang berfluktuasi ±0,8 bar membuat PID suhu tunggal berayun ±3,2 °C; penambahan loop aliran atau tekanan sekunder memangkas ayunan hingga di bawah ±0,6 °C. Latihan: klasifikasikan lima unit utilitas pabrik ke dalam kandidat loop tunggal atau majemuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman ladder diagram PLC ataupun logika interlock keselamatan SIS.</p>

  <h4>Keterkaitan</h4>
  <p>Kerangka pemilihan arsitektur mengacu pada [S1] Bab 1 dan 16 serta [S2] Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang struktur kendali lanjutan pada proses yang sebenarnya hanya gagal akibat salah konfigurasi aksi pengendali (direct/reverse) atau katup yang salah ukuran.</p>
  </details>

  <details>
  <summary><h3>B. Anatomi empat komponen inti pada setiap loop proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi jalur sinyal tertutup dari sensor, pemancar, pengendali, hingga elemen kendali akhir beserta sumber galat masing-masing.</p>

  <h4>Poin bahasan</h4>
  <p>Elemen pengukur primer dan pemancar 4–20 mA; blok pembanding SP–PV; algoritma pengendali di DCS/PLC; pengubah arus-ke-tekanan (I/P) dan katup kendali pneumatik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Span instrumen Δy = y_max − y_min, rentang sinyal baku 4–20 mA, penguatan statis pemancar K_m = 16 mA / Δy, serta aksi katup ATO (Air-to-Open) dan ATC (Air-to-Close).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi pembacaan arus ke nilai teknik dihitung dengan PV = y_min + ((I − 4)/16) × Δy; konsistensi tanda penguatan loop keseluruhan wajib memenuhi syarat K_c × K_v × K_p × K_m > 0 untuk umpan balik negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemancar suhu berentang 0–200 °C menghasilkan arus 13,6 mA sehingga nilai proses terukur tepat 120,0 °C. Latihan: tentukan aksi pengendali (direct atau reverse) bila katup pemanas berjenis fail-closed (ATO).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas komunikasi digital HART maupun fieldbus fondasi yang dibahas di Buku 44.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip instrumentasi loop pada [S1] Bab 9 dan [S2] Lampiran Sensor.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda aksi katup fail-safe saat membalik konfigurasi direct/reverse di DCS sehingga loop menjadi umpan balik positif yang langsung jenuh.</p>
  </details>

  <details>
  <summary><h3>C. Karakteristik gangguan terukur versus gangguan tak terukur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat dinamik dan keterukuran gangguan proses untuk menetapkan strategi penolakan yang paling efisien.</p>

  <h4>Poin bahasan</h4>
  <p>Gangguan beban (load disturbance) pada aliran umpan, suhu ambien, dan tekanan utilitas; sinyal gangguan terukur untuk feedforward; gangguan acak atau lambat yang wajib ditangani umpan balik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor gangguan terukur d_m(t), gangguan tak terukur d_u(t), rasio energi gangguan terhadap laju alir proses, serta ambang keterdeteksian sensor σ_d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengukuran gangguan dianggap layak secara ekonomi bila nisbah sinyal-terhadap-derau memenuhi SNR = Δd_rms / σ_d ≥ 10 dan konstanta waktu sensor gangguan kurang dari seperlima konstanta waktu proses utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fluktuasi suhu umpan masuk reaktor sebesar ±15 °C yang terukur termokopel berpresisi ±0,2 °C memiliki SNR jauh di atas ambang sehingga tepat dijadikan sinyal feedforward. Latihan: pilah tiga gangguan di kolom distilasi berdasarkan keterukurannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan estimator Kalman atau observer ruang keadaan yang berada di Buku 75.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pemilahan gangguan merujuk pada [S1] Bab 15 dan [S3] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sinyal gangguan yang sarat derau frekuensi tinggi langsung ke jalur feedforward tanpa tapis pelewat rendah (low-pass filter).</p>
  </details>

  <details>
  <summary><h3>D. Indeks kinerja kuantitatif untuk evaluasi loop proses</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metrik integral galat dan variansi keluaran untuk membandingkan kinerja sebelum dan sesudah modifikasi arsitektur.</p>

  <h4>Poin bahasan</h4>
  <p>Metrik IAE, ISE, ITAE untuk uji beban tangga; waktu penetapan (settling time), lonjakan maksimum (overshoot), dan rasio peluruhan seperempat; metrik osilasi dan indeks Harris ringkas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat e(t) = SP(t) − PV(t), IAE = ∫|e(t)|dt, ISE = ∫e(t)²dt, ITAE = ∫t|e(t)|dt, serta simpangan baku proses σ_PV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan dua skema kendali secara adil, jalankan gangguan beban bertangga dengan amplitudo identik pada durasi observasi minimal 5τ_p lalu hitung persentase penurunan ΔIAE = (IAE_awal − IAE_baru)/IAE_awal × 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan kaskade pada tangki pemanas menurunkan IAE dari 185 °C·s menjadi 62 °C·s (penurunan 66,5%) tanpa meningkatkan pergerakan total katup secara berlebihan. Latihan: bandingkan keunggulan IAE dan ITAE terhadap osilasi ekor panjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan optimasi kuadratik LQR maupun kontrol prediktif MPC.</p>

  <h4>Keterkaitan</h4>
  <p>Metrik kinerja mengikuti definisi baku di [S1] Bab 12 dan [S4] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menilai keberhasilan penalaan dari overshoot sekecil mungkin sementara mengorbankan kecepatan pemulihan gangguan beban yang lambat.</p>
  </details>

  <details>
  <summary><h3>E. Alur kerja sistematis perancangan dan komisioning loop industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan kerja rekayasa mulai dari pembacaan P&ID hingga serah terima loop dalam mode otomatis di lapangan.</p>

  <h4>Poin bahasan</h4>
  <p>Tahap identifikasi tujuan operasi dan batas keselamatan; pemilihan struktur loop; dokumentasi nomor tag; verifikasi loop check; penalaan lapangan; evaluasi keandalan jangka panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FAT (Factory Acceptance Test), SAT (Site Acceptance Test), loop folder, baseline parameter penalaan, dan daftar periksa serah terima operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan gerbang verifikasi enam tahap berurutan: P&ID beku → I/O loop check → uji langkah terbuka (manual) → penalaan awal → uji gangguan beban tertutup → penguncian dokumentasi di DCS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik pengolahan minyak kelapa sawit memangkas waktu komisioning boiler dari tiga minggu menjadi sepuluh hari karena memisahkan verifikasi arah katup dan loop check sebelum penalaan PID dimulai. Latihan: susun jadwal ringkas komisioning satu loop aliran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur manajemen proyek EPC skala penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 15 (dokumentasi ISA-5.1-2024) dan Bab 16 (loop check); lihat pula [S5] Bab 1–2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke penalaan PID agresif sebelum memeriksa polaritas pemancar, kebocoran udara instrumen, dan rentang bukaan mekanis katup.</p>
  </details>

  <details>
  <summary><h3>F. Batas cakupan buku dan pemetaan lintas buku seri kendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas tegas antara materi struktur loop proses di buku ini dengan buku robotika, ruang keadaan, dan otomasi PLC.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang lingkup buku mencakup kaskade, feedforward, rasio, split-range, override, pengantar decoupling 2×2, penalaan lapangan, ISA-5.1-2024 pengantar, loop check, stiction, dan peran DCS/PLC; pengecualian terhadap pemrograman ladder PLC, HART, dan perancangan P&ID penuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta relasi ke Buku 44 (HART/protokol), Buku 75 (ruang keadaan), serta rumpun PLC, SCADA, dan Otomasi Pabrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap studi kasus di buku ini berhenti pada blok fungsi algoritma kendali (PID, pemilih HSS/LSS, rasio, lead–lag) dan antarmuka sinyal 4–20 mA/tag standar tanpa masuk ke sintaks bahasa pemrograman PLC IEC 61131-3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pembahasan loop kaskade aliran-suhu, buku ini memodelkan hubungan SP sekunder dan batas anti-windup, namun tidak menulis blok kode Structured Text untuk interlock trip pompa. Latihan: petakan tiga tugas rekayasa pabrik ke buku yang tepat dalam seri ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas cakupan mengikat seluruh Bab 1–18 agar tidak terjadi tumpang tindih dengan seri lain.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan metadata katalog seri Teknik Mesin dan taksonomi [S1] serta [S6].</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan perancangan strategi kendali regulatori (DCS function block) dengan rekayasa sistem proteksi keselamatan berstandar SIL.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Dinamika Proses FOPDT dan Pemodelan Gangguan</h2></summary>

<p><strong>Catatan:</strong> Membangun fondasi model transfer fungsi orde satu dengan waktu tunda (FOPDT) sebagai bahasa bersama untuk seluruh perhitungan kaskade, feedforward, dan penalaan lapangan.</p>

  <details>
  <summary><h3>A. Representasi transfer fungsi FOPDT pada sistem termal dan aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan parameter utama model FOPDT (penguatan statis, konstanta waktu, dan waktu tunda) untuk proses industri lazim.</p>

  <h4>Poin bahasan</h4>
  <p>Karakteristik proses berkapasitas tunggal yang teredam; makna fisik K_p, τ_p, dan θ_p; contoh nilai khas pada loop aliran, tekanan, level, dan suhu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G_p(s) = K_p · e^(−θ_p s) / (τ_p s + 1), dengan K_p dalam satuan [ΔPV/ΔOP], τ_p dalam detik atau menit, dan θ_p waktu tunda murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam domain waktu untuk uji tangga u(t) = Δu·H(t), respons dinyatakan oleh y(t) = 0 untuk t < θ_p dan y(t) = K_p·Δu·[1 − e^(−(t−θ_p)/τ_p)] untuk t ≥ θ_p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penukar panas berparameter K_p = 2,4 °C/%, θ_p = 12,0 s, dan τ_p = 48,0 s menghasilkan kenaikan suhu tunak 12,0 °C ketika bukaan katup dinaikkan 5,0%. Latihan: hitung nilai y(t) pada t = 60,0 s setelah langkah 5,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifikasi ruang keadaan MIMO atau identifikasi subruang.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pemodelan merujuk pada [S1] Bab 4–7 dan [S2] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor waktu tunda θ_p pada proses pengangkutan fluida di pipa panjang sehingga prediksi stabilitas PID menjadi terlalu optimistis.</p>
  </details>

  <details>
  <summary><h3>B. Rasio waktu tunda terhadap konstanta waktu (indeks keterkendalian)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan tingkat kesulitan kendali proses berdasarkan nisbah waktu tunda ternormalisasi.</p>

  <h4>Poin bahasan</h4>
  <p>Makna nisbah θ_p / τ_p dan θ_p / (θ_p + τ_p); transisi dari proses mudah dikendalikan hingga proses dominan tunda (lag- vs dead-time-dominant).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio keterkendalian R_c = θ_p / τ_p dan indeks tunda ternormalisasi τ_0 = θ_p / (θ_p + τ_p) dengan rentang 0 < τ_0 < 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R_c = θ_p / τ_p: proses tergolong mudah jika R_c < 0,25, sedang pada 0,25 ≤ R_c ≤ 1,0, dan sulit (dominan tunda) bila R_c > 1,0 sehingga mengisyaratkan manfaat feedforward atau kompensator tunda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model penukar panas kita (θ_p = 12,0 s, τ_p = 48,0 s) memiliki R_c = 0,250 dan τ_0 = 0,200, tepat di ambang transisi mudah–sedang. Latihan: evaluasi indeks keterkendalian bila pipa distribusi diperpanjang hingga θ_p = 60,0 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; perancangan Smith predictor lanjutan tidak diulas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Klasifikasi merujuk pada [S4] Bab 2 dan [S1] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap proses dominan tunda dapat disembuhkan semata-mata dengan memperbesar penguatan proporsional K_c.</p>
  </details>

  <details>
  <summary><h3>C. Proses mengintegrasi versus proses swa-atur (self-regulating)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan respons tangga terbuka tangki level dan proses suhu agar pemilihan strategi penalaan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi self-regulating (mencapai kondisi tunak baru) vs integrating (PV terus naik/turun secara ramp); peran konstanta pengintegrasi K'_p; risiko drift level pada tangki.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses integrating G_i(s) = K'_p · e^(−θ s) / s dengan satuan K'_p [PV / (OP · s)], dibandingkan dengan G_p(s) self-regulating.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tangki berluas penampang A dengan laju alir masuk dikendalikan dan keluar tetap, perubahan tangga ΔF menghasilkan kemiringan dh/dt = ΔF / A sehingga K'_p = 1/A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tangki penyangga berdiameter 2,0 m (A = 3,14 m²) yang menerima tambahan aliran 0,05 m³/s akan mengalami kenaikan permukaan konstan sebesar 0,0159 m/s. Latihan: jelaskan mengapa pengendali proporsional murni masih dapat menstabilkan tangki level.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada proses linear orde satu di sekitar titik kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan utama terdapat pada [S1] Bab 5 dan [S4] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus Ziegler–Nichols kurva reaksi FOPDT mentah pada tangki level integrating tanpa menyadari tidak adanya kondisi tunak terbuka.</p>
  </details>

  <details>
  <summary><h3>D. Model jalur gangguan (G_d) dan perbedaan dinamika terhadap jalur aksi (G_p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan fungsi alih gangguan terpisah untuk mempersiapkan perancangan feedforward yang akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa G_d(s) jarang identik dengan G_p(s); sumber perbedaan waktu tunda antara pipa gangguan dan pipa katup; bentuk persamaan superposisi linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Y(s) = G_p(s)·U(s) + G_d(s)·D(s), dengan G_d(s) = K_d · e^(−θ_d s) / (τ_d s + 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat u = 0 (manual), respons terhadap langkah gangguan Δd menghasilkan K_d = Δy_∞ / Δd, sedangkan τ_d dan θ_d diidentifikasi dengan prosedur FOPDT terpisah dari uji manipulasi katup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penukar panas kita, gangguan suhu umpan memiliki K_d = 1,6 °C/°C, τ_d = 36,0 s, dan θ_d = 18,0 s—lebih cepat merespons secara konstanta waktu tetapi lebih lambat secara tunda dibanding jalur katup uap. Latihan: tulis rasio −G_d(s)/G_p(s).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi linearitas lokal berlaku selama deviasi operasi tidak mengubah koefisien perpindahan panas secara drastis.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan langsung bagi Bab 5 dan Bab 6 mengenai kendali feedforward; lihat [S1] Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan waktu tunda gangguan θ_d selalu sama dengan θ_p sehingga melewatkan kebutuhan blok penunda atau lead–lag.</p>
  </details>

  <details>
  <summary><h3>E. Linearisasi lokal dan dampak ketidaklinearan katup kendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa penguatan proses K_p berubah terhadap beban operasi dan cara memitigasinya.</p>

  <h4>Poin bahasan</h4>
  <p>Penguatan statis sebagai turunan kurva karakteristik beban; interaksi katup quick-opening, linear, dan equal-percentage dengan penurunan tekanan pipa; efek gain scheduling sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K_p(u_0) = ∂f/∂u |_{u_0}, rasio penguatan tertinggi terhadap terendah (gain ratio), dan parameter rangeability katup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika penguatan proses terukur 1,2 pada beban 25% dan 3,6 pada beban 85%, rasio penguatan mencapai 3:1; jika melebihi 2:1, evaluasi penggantian karakteristik trim katup ke equal-percentage.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah katup uap linear pada sistem bertekanan diferensial tinggi menghasilkan K_p terlalu besar di beban rendah sehingga loop mudah berosilasi saat startup; beralih ke trim equal-percentage menstabilkan penguatan efektif. Latihan: hitung deviasi penguatan di dua titik operasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain mekanis bodi katup atau perhitungan kavitasi IEC 60534 lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 17 (diagnosis gangguan katup) dan [S2] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menala PID secara ketat di beban penuh 90% lalu terkejut ketika loop berburu (hunting) parah saat pabrik berjalan pada beban minimum 30%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Kendali Kaskade: Prinsip Master–Slave dan Redaman Gangguan</h2></summary>

<p><strong>Catatan:</strong> Mengurai mekanisme pemisahan dinamika menjadi loop utama (master/primary) dan loop pendukung (slave/secondary) guna menekan gangguan sebelum merambat ke variabel mutu.</p>

  <details>
  <summary><h3>A. Diagram blok dan aliran informasi struktur kaskade</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan hubungan seri antara keluaran pengendali primer dan setpoint pengendali sekunder.</p>

  <h4>Poin bahasan</h4>
  <p>Peran master mengukur variabel kualitas akhir (misalnya suhu produk); peran slave mengukur variabel perantara cepat (aliran atau tekanan); arah umpan balik ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G_{c1}(s) pengendali master, G_{c2}(s) pengendali slave, G_{p2}(s) proses sekunder, G_{p1}(s) proses primer, SP_1 setpoint utama, dan SP_2 = OP_1 setpoint sekunder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi alih loop sekunder tertutup ditulis T_2(s) = [G_{c2} G_{p2}] / [1 + G_{c2} G_{p2}], sehingga beban yang dilihat master berubah dari G_{p2}·G_{p1} menjadi T_2(s)·G_{p1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaktor eksotermis, pengendali suhu jaket (slave) menerima setpoint dari pengendali suhu reaktor (master) sehingga variasi suhu air pendingin diredam langsung di dalam selubung. Latihan: gambar jalur sinyal saat gangguan masuk ke G_{p2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada arsitektur kaskade dua tingkat (single-nested).</p>

  <h4>Keterkaitan</h4>
  <p>Berlandaskan pada [S1] Bab 16 dan [S3] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah setpoint slave langsung oleh operator dalam mode produksi normal tanpa memutus koneksi cascade (mode CAS) dari master.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme redaman gangguan sekunder pada kaskade</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara matematis bagaimana gangguan di dalam loop sekunder ditekan sebelum mengganggu variabel primer.</p>

  <h4>Poin bahasan</h4>
  <p>Analisis rasio respons gangguan tertutup terhadap terbuka; perbandingan amplitudo gangguan pada kaskade vs PID tunggal; pengaruh bandwidth loop sekunder.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan gangguan terhadap keluaran sekunder adalah 1 / [1 + G_{c2}(s) G_{p2}(s)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada frekuensi rendah ketika |G_{c2}(jω) G_{p2}(jω)| ≫ 1, faktor atenuasi gangguan mendekati 1 / |G_{c2} G_{p2}|, sehingga gangguan tekanan hulu katup nyaris tidak terlihat oleh loop suhu primer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan penguatan proporsional slave efektif 4,0 dan penguatan proses sekunder 1,0, lonjakan gangguan tekanan dikurangi ke sekitar 20% dari amplitudo awalnya sebelum sampai ke proses utama. Latihan: jelaskan mengapa gangguan di luar loop sekunder (d_1) tidak diredam oleh slave.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi frekuensi menengah–tinggi terbatas pada pendekatan Bode kualitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan analisis [S1] Bab 16 dan [S4] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang struktur kaskade untuk menahan gangguan yang justru masuk langsung ke variabel primer dan sama sekali tidak melewati proses sekunder.</p>
  </details>

  <details>
  <summary><h3>C. Linearisasi katup dan penghapusan ketidaklinearan aktuator oleh loop sekunder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan tambahan kaskade aliran sebagai linearizer terhadap gesekan dan perubahan ΔP katup.</p>

  <h4>Poin bahasan</h4>
  <p>Bagaimana umpan balik aliran memaksa bukaan katup menyesuaikan diri terhadap perubahan tekanan pipa; pengurangan efek histeresis katup pada loop suhu atau level.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan statis loop aliran tertutup T_2(0) ≈ 1 [m³/h per m³/h SP], terlepas dari fluktuasi ΔP selama katup belum jenuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena SP_2 dinyatakan langsung dalam satuan aliran teknik (misalnya m³/h), non-linearitas karakteristik katup (ΔP berubah atau deadband kecil) dikompensasi otomatis oleh aksi integral G_{c2}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada furnace bahan bakar gas, loop kaskade aliran gas mengompensasi penurunan tekanan header sebesar 25% sehingga suhu ruang bakar stabil tanpa perlu mengubah keluaran pengendali suhu utama. Latihan: analisis kondisi batas saat katup sekunder sudah terbuka 100%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penggantian pegas aktuator atau desain positioner mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 17 (stiction katup) dan [S2] Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap loop sekunder mampu menghilangkan saturasi katup ketika tekanan pasokan memang tidak lagi mencukupi kebutuhan aliran.</p>
  </details>

  <details>
  <summary><h3>D. Contoh klasik kaskade suhu–aliran dan suhu–tekanan di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan penerapan kaskade pada penukar panas, kolom distilasi, dan reaktor berpengaduk.</p>

  <h4>Poin bahasan</h4>
  <p>Kaskade suhu keluaran ke aliran uap; kaskade suhu tray distilasi ke aliran refluks; kaskade level tangki ke aliran keluar; kaskade suhu reaktor ke suhu media pendingin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode tag ISA-5.1 contoh: TC-101 (master) mengirim sinyal RSP ke FC-101 atau PC-101 (slave).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih variabel sekunder yang paling dekat secara fisik dengan sumber gangguan dominan dan memiliki sensor cepat dengan waktu respons minimal lima kali lebih kecil daripada variabel primer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penukar panas uap, memasang PC-101 (tekanan uap) sebagai slave meredam gangguan tekanan header lebih cepat daripada FC-101 ketika densitas uap berubah akibat variasi tekanan pasokan. Latihan: pilih variabel slave terbaik untuk tanur pemanas berbahan bakar minyak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain termodinamika penukar panas ataupun neraca tray distilasi.</p>

  <h4>Keterkaitan</h4>
  <p>Konvensi penomoran terhubung langsung ke Bab 15; rujukan kasus ada di [S1] Bab 16 dan [S2] Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan dua sensor suhu yang keduanya lambat (misalnya suhu produk dan suhu dinding logam tebal) sehingga syarat perbedaan kecepatan kaskade tidak terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Kaskade paralel versus kaskade seri dan evaluasi manfaat ekonomi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan topologi kaskade seri standar dengan konfigurasi paralel khusus serta menghitung kelayakan biaya instrumentasi.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan jalur gangguan pada seri vs paralel; kebutuhan biaya tambahan satu pemancar dan satu saluran I/O; kriteria ROI dari penurunan variansi produk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nisbah penghematan variansi η_var = (σ_awal² − σ_kaskade²) / σ_awal².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaskade layak diimplementasikan apabila pengurangan variansi PV memungkinkan penggeseran titik kerja lebih dekat ke batas spesifikasi mutu atau menghemat energi utilitas melebihi biaya kepemilikan pemancar sekunder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada boiler pabrik, penambahan pemancar tekanan uap sekunder untuk kaskade suhu–tekanan memangkas konsumsi bahan bakar berlebih sekitar 1,2% dengan waktu balik modal di bawah delapan bulan. Latihan: sebutkan syarat teknis agar kaskade seri lebih unggul daripada paralel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perhitungan akuntansi modal NPV/IRR terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan tambahan terdapat pada [S4] Bab 10 dan [S5] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan kaskade rumit tanpa mengukur dulu apakah gangguan sekunder benar-benar merupakan penyumbang terbesar variansi PV.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Syarat Pemilihan Secondary Loop, Anti-Windup, dan Penalaan Kaskade</h2></summary>

<p><strong>Catatan:</strong> Menetapkan aturan praktis pemilihan loop sekunder yang stabil, mekanisme proteksi integral windup saat slave keluar mode kaskade, serta urutan penalaan dari dalam ke luar.</p>

  <details>
  <summary><h3>A. Aturan rasio kecepatan dinamika antara loop primer dan sekunder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan jarak waktu respons antara master dan slave cukup lebar agar kedua loop tidak saling berinteraksi merusak.</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria perbandingan konstanta waktu τ_1 / τ_2; aturan praktis rasio 4:1 hingga 5:1 (ideal ≥ 8:1); gejala osilasi resonansi bila slave terlalu lambat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_1 konstanta waktu dominan proses primer, τ_2 konstanta waktu efektif loop sekunder tertutup (τ_{cl,2}), dan nisbah kecepatan R_s = τ_1 / τ_{cl,2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi R_s = τ_1 / τ_{cl,2} ≥ 4; apabila R_s < 3, jangan menutup loop kaskade dengan penalaan master agresif—percepat respons slave atau kembalikan ke loop tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan τ_outer = 48,0 s dan τ_inner = 6,0 s, rasio kecepatan mencapai 8,0:1 sehingga pemisahan skala waktu sangat aman bagi stabilitas master. Latihan: hitung ulang rasio bila pemancar suhu slave memiliki lag tambahan 12 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis nilai eigen multivariabel penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Aturan baku dari [S1] Bab 16 dan [S4] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel loop slave terlalu lambat dengan alasan menghindari lonjakan sehingga master dan slave mulai berayun bersama pada frekuensi yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Penempatan gangguan dan kausalitas variabel dalam secondary loop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan fisik bahwa setiap perubahan OP_2 benar-benar memengaruhi PV_2 lebih dulu sebelum memengaruhi PV_1.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan sebab-akibat berantai OP_2 → PV_2 → PV_1; kewajiban bahwa gangguan dominan masuk ke dalam blok G_{p2}; larangan loop sekunder yang tidak memiliki hubungan kausal langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai kausal G_{p}(s) = G_{p2}(s) · G_{p1}(s) dengan gangguan sekunder d_2 masuk di antara aktuator dan sensor sekunder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji keterkaitan fisik: (1) pastikan d_2 muncul terukur pada PV_2 sebelum terlihat pada PV_1, (2) pastikan kendali pada PV_2 masih efektif menjaga PV_1 pada kondisi beban puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Level tangki bawah tidak boleh dijadikan slave bagi tekanan gas di tangki atas apabila keduanya tidak dihubungkan oleh aliran yang langsung mengatur tekanan tersebut. Latihan: gambarkan posisi gangguan d_2 pada reaktor berpengaduk dengan jaket uap.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis hanya berlaku untuk pasangan loop tunggal-bersarang.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk langsung pada [S2] Bab 11 dan [S3] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih variabel proses yang berkorelasi secara tidak langsung namun berada di cabang pipa paralel sehingga perintah master tidak mampu mengendalikannya.</p>
  </details>

  <details>
  <summary><h3>C. Proteksi anti-windup dan pelacakan eksternal (external reset feedback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah keluaran pengendali master terus membengkak saat loop sekunder berada dalam mode manual atau katup jenuh.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa integral master mengalami windup saat slave tidak dalam mode CAS atau menyentuh batas tinggi/rendah; teknik tracking (SP_2 → OP_1) di DCS; batasan laju perubahan setpoint.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal status CAS_ACTIVE, nilai batas OP_min ≤ OP_1 ≤ OP_max, dan umpan balik pelacakan TRK_VAL = PV_2 saat mode terputus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan logika pelacakan di DCS: ketika slave berada di mode MAN/AUTO lokal (bukan CAS), paksa keluaran master OP_1 mengikuti nilai PV_2 (atau SP_2 lokal) agar selisih transisi saat kembali ke CAS tepat nol (bumpless).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat operator mengambil alih katup aliran uap pada bukaan 40% selama pembersihan pipa, tanpa tracking eksternal integral master bisa naik ke 100% dan membanting bukaan katup seketika mode CAS diaktifkan kembali. Latihan: jelaskan dua kondisi yang wajib memicu windup clamp di master.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kode interlock pengaman di PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep anti-windup mengikuti [S4] Bab 3 dan [S1] Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan master tetap dalam mode AUTO penuh sementara slave dipindah ke mode MAN tanpa sinyal back-calculation atau status tracking.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur penalaan berurutan dari dalam ke luar (inside-out tuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melaksanakan tahapan uji langkah dan penalaan kaskade yang benar tanpa memicu ketidakstabilan.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah 1: slave AUTO, master MAN; Langkah 2: uji langkah pada SP_2 dan tala slave (biasanya P atau PI cepat); Langkah 3: alihkan slave ke CAS lalu uji langkah pada OP_1; Langkah 4: tala master.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode operasi bertingkat MAN → AUTO → CAS dan model agregat luar G_{eq}(s) = T_2(s) · G_{p1}(s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan penalaan slave dengan respons cepat dan sedikit atau tanpa overshoot (misalnya SIMC τ_{c2} ≈ θ_2 atau pengendali P murni bila offset dapat diserap master); barulah identifikasi G_{eq}(s) dengan uji langkah pada SP_2 saat slave aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penukar panas uap, slave aliran dituning PI dengan τ_{c2} = 3 s hingga stabil; barulah master suhu ditala berdasarkan respons suhu terhadap perubahan setpoint aliran sebesar ±5 m³/h. Latihan: susun urutan mode yang aman saat mengembalikan kaskade setelah perawatan katup.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila kedua loop sudah lulus verifikasi loop check (Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Tersambung dengan Bab 13 dan Bab 14 mengenai uji langkah FOPDT; lihat [S1] Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel parameter master terlebih dahulu sebelum slave dituning, atau menala keduanya secara serentak sehingga sumber osilasi tidak teridentifikasi.</p>
  </details>

  <details>
  <summary><h3>E. Penalaan ulang bila salah satu loop berubah karakteristik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kondisi lapangan yang mengharuskan re-tuning master atau slave setelah perbaikan perangkat.</p>

  <h4>Poin bahasan</h4>
  <p>Dampak penggantian trim katup, pembersihan kerak penukar panas, atau perubahan rentang pemancar terhadap T_2(s); urutan verifikasi cepat pasca-pemeliharaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan penguatan statis relatif ΔK_2 / K_2 dan pergeseran konstanta waktu Δτ_{cl,2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Apabila slave diubah parameter PID-nya atau katup diganti hingga respons loop sekunder berubah > 25%, jalankan uji bump kecil pada SP_2 untuk memastikan T_2(s) tetap jauh lebih cepat sebelum meninjau ulang parameter master.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembersihan kerak (descaling) pada pipa penukar panas menaikkan K_p1 sebesar 40%, sehingga master suhu menjadi terlalu agresif dan mulai berosilasi meski slave aliran tetap sempurna. Latihan: tentukan loop mana yang wajib ditala ulang pada dua skenario perawatan berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perawatan mekanis pembersihan pipa atau pengelasan.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk pada praktik pemeliharaan di [S5] Bab 6 dan [S2] Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menurunkan penguatan proporsional master secara besar-besaran ketika akar masalah sebenarnya adalah stiction baru pada katup slave.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Kendali Feedforward Statis dan Pengukuran Gangguan</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan kompensasi proaktif berbasis neraca massa/energi dan pengukuran gangguan langsung agar koreksi dilakukan sebelum variabel mutu menyimpang.</p>

  <details>
  <summary><h3>A. Filosofi proaktif feedforward melawan sifat reaktif feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan alur kompensasi gangguan sebelum dan sesudah penyimpangan PV terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Feedback menunggu galat e ≠ 0; feedforward mengukur gangguan d dan langsung mengoreksi u; keterbatasan feedforward murni terhadap gangguan tak terukur dan galat model.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Blok kompensator feedforward G_{ff}(s) yang bekerja di luar lintasan umpan balik tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sistem ideal tanpa gangguan tak terukur, perubahan keluaran nol (Y(s) = 0) tercapai bila G_p(s)·G_{ff}(s) + G_d(s) = 0 sehingga diperoleh hukum ideal G_{ff}(s) = −G_d(s) / G_p(s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pemanas air kontinu, jika laju alir masuk melonjak 20%, feedforward langsung menaikkan katup uap 20% lebih awal alih-alih menunggu suhu keluar turun 4 °C terlebih dahulu. Latihan: sebutkan dua alasan mengapa feedforward murni tidak pernah berdiri sendiri di pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya mencakup feedforward berbasis model linear/neraca statis sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar teori merujuk pada [S1] Bab 15 dan [S3] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan loop umpan balik (feedback) dan mengandalkan feedforward murni sehingga setiap ketidakakuratan model menghasilkan offset permanen.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan penguatan feedforward statis dari neraca massa dan energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rumus K_{ff} secara analitik dari persamaan kesetimbangan tunak unit proses.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah penurunan neraca energi tunak pada penukar panas; neraca massa pada tangki pencampuran; konversi penguatan fisik ke satuan sinyal DCS (%/unit gangguan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju alir massa ṁ, kapasitas panas spesifik c_p, suhu masuk T_i, suhu keluar T_o, laju panas Q = ṁ c_p (T_o − T_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari Q = ṁ c_p (T_o − T_i) = K_u · u, isolasi u terhadap variabel gangguan T_i pada T_o = T_{SP}: diperoleh u = [ṁ c_p (T_{SP} − T_i)] / K_u sehingga K_{ff} = −ṁ c_p / K_u.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menggunakan rasio penguatan teridentifikasi K_d = 1,6 °C/°C dan K_p = 2,4 °C/%, diperoleh penguatan feedforward statis K_{ff} = −1,6 / 2,4 = −0,6667 %/°C. Latihan: hitung perubahan bukaan katup uap bila suhu umpan turun mendadak sebesar 9,0 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kehilangan panas ke lingkungan yang tidak berubah cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Penurunan neraca mengikuti [S1] Bab 15 dan [S2] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menetapkan tanda negatif/positif pada K_{ff} sehingga kompensasi feedforward justru memperbesar penyimpangan akibat gangguan.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan dan penempatan sensor gangguan yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin sinyal gangguan yang diumpankan ke G_{ff} mewakili gangguan nyata tanpa waktu tunda pengukuran yang berlebihan.</p>

  <h4>Poin bahasan</h4>
  <p>Posisi pemasangan pemancar hulu; waktu tunda transportasi fluida dari sensor ke unit proses; akurasi kalibrasi nol dan span; pertimbangan keandalan sensor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak pemasangan L, kecepatan fluida v, waktu tunda transportasi θ_trans = L / v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tempatkan sensor gangguan sedekat mungkin ke unit proses namun masih cukup di hulu agar waktu tunda transportasi θ_trans setara atau sedikit lebih besar daripada waktu tunda jalur aktuator θ_p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa umpan berdiameter dalam dengan kecepatan fluida 1,5 m/s dan jarak sensor 27 m ke penukar panas memberikan waktu peringatan 18,0 s—lebih panjang dari θ_p = 12,0 s sehingga kompensasi bisa ditunda secara sengaja sebesar 6,0 s. Latihan: jelaskan risiko bila sensor dipasang terlalu jauh di hulu (θ_trans = 120 s).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode pemasangan mekanis thermowell atau orifice plate secara fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 6 (kompensasi waktu tunda) dan [S5] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai taksiran atau sensor yang sering mengalami fouling berat sehingga sinyal gangguan yang keliru terus mengacaukan bukaan katup.</p>
  </details>

  <details>
  <summary><h3>D. Penyaringan derau dan perlindungan sinyal gangguan buruk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah fluktuasi acak dan kegagalan sensor gangguan mengguncang proses utama.</p>

  <h4>Poin bahasan</h4>
  <p>Penerapan tapis pelewat rendah orde satu (first-order lag filter); pembatasan laju perubahan (rate limiter); mode fallback saat kualitas sinyal pemancar berstatus BAD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tapis G_f(s) = 1 / (τ_f s + 1) dan flag status kualitas sinyal DCS (GOOD/BAD).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih konstanta waktu tapis τ_f antara 0,05τ_d hingga 0,2τ_d agar derau frekuensi tinggi teredam namun respon terhadap gangguan nyata tetap sigap; jika status sinyal menjadi BAD, kunci nilai feedforward ke bias terakhir yang aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal pemancar aliran umpan yang beriak ±2% akibat turbulensi pipa menjadi halus setelah melewati filter τ_f = 2,0 s tanpa memperlambat reaksi feedforward terhadap perubahan beban pabrik. Latihan: tentukan tindakan aman sistem jika kabel sensor suhu gangguan putus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tapis digital wavelet atau estimasi sinyal lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan praktik implementasi di [S4] Bab 5 dan [S1] Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Meneruskan status sinyal sensor gagal (0 mA atau −20 °C palsu) langsung ke penjumlahan feedforward sehingga katup proses membanting ke posisi ekstrem.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria uji kelayakan feedforward statis sebelum masuk dinamis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan kompensasi statis sudah memadai dan kapan perlu ditingkatkan ke blok dinamis lead–lag.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan rasio τ_d / τ_p dan θ_d − θ_p; evaluasi respons lonjakan awal (transient spike) akibat perbedaan kecepatan dua jalur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio konstanta waktu R_τ = τ_d / τ_p dan selisih tunda Δθ = θ_d − θ_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Feedforward statis murni sudah memadai bila 0,7 ≤ τ_d / τ_p ≤ 1,3 dan |θ_d − θ_p| ≤ 0,2τ_p; di luar rentang itu, wajib menambahkan blok dinamis lead–lag dan/atau dead-time.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus penukar panas kita, τ_d / τ_p = 36/48 = 0,75 dan Δθ = 6,0 s (0,125τ_p), sehingga statis sudah cukup baik tetapi penambahan lead–lag dan tunda 6,0 s akan menyempurnakan transien. Latihan: putuskan apakah proses dengan τ_d = 10 s dan τ_p = 60 s memerlukan lead–lag.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bagi sistem orde satu dominan yang dapat diaproksimasi FOPDT.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 6; lihat [S1] Bab 15 dan [S2] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang penalaan lead–lag rumit di lapangan padahal konstanta waktu kedua jalur sudah hampir sama dan hanya K_{ff} yang meleset.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Feedforward Dinamis: Lead–Lag dan Kompensasi Waktu Tunda</h2></summary>

<p><strong>Catatan:</strong> Menguraikan perancangan blok lead–lag dan penunda waktu murni agar aksi koreksi feedforward tiba di proses pada saat dan laju yang tepat.</p>

  <details>
  <summary><h3>A. Bentuk umum fungsi alih lead–lag untuk feedforward FOPDT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan parameter τ_lead dan τ_lag dari rasio model jalur gangguan terhadap jalur manipulasi.</p>

  <h4>Poin bahasan</h4>
  <p>Substitusi model FOPDT G_d dan G_p ke dalam rumus ideal; interpretasi fisik aksi mendahului (lead) dan melambat (lag); syarat kausalitas realisasi fisik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G_{ff}(s) = [−K_d / K_p] · [(τ_p s + 1) / (τ_d s + 1)] · e^(−(θ_d − θ_p)s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan K_{ff} = −K_d / K_p, τ_lead = τ_p, τ_lag = τ_d, dan waktu tunda feedforward θ_{ff} = θ_d − θ_p hanya apabila θ_d ≥ θ_p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan data terverifikasi kita (K_p = 2,4, τ_p = 48,0 s, θ_p = 12,0 s; K_d = 1,6, τ_d = 36,0 s, θ_d = 18,0 s), diperoleh G_{ff}(s) = −0,6667 · (48,0s + 1)/(36,0s + 1) · e^(−6,0s). Latihan: tulis respons awal tepat saat t = θ_{ff} ketika gangguan naik tangga Δd = 10 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi orde tinggi (non-minimum phase inverse).</p>

  <h4>Keterkaitan</h4>
  <p>Penurunan langsung merujuk pada [S1] Bab 15 dan [S3] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi τ_p dan τ_d antara pembilang (lead) dan penyebut (lag) sehingga respons transien malah menjadi dua kali lebih buruk.</p>
  </details>

  <details>
  <summary><h3>B. Penanganan kasus tak kausal ketika waktu tunda proses lebih besar (θ_p > θ_d)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami batasan fisika saat gangguan tiba lebih cepat daripada pengaruh katup kendali.</p>

  <h4>Poin bahasan</h4>
  <p>Arti fisik e^(+(θ_p−θ_d)s) sebagai prediktor masa depan; strategi praktis membuang bagian non-kausal (set θ_{ff} = 0); relokasi sensor gangguan ke hulu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Defisit waktu tunda Δθ_neg = θ_p − θ_d > 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika θ_d < θ_p, realisasi ideal memerlukan prediksi masa depan sehingga secara fisik set θ_{ff} = 0 dan biarkan loop umpan balik menyerap sisa transien awal selama Δθ_neg, atau pindahkan sensor gangguan ke titik yang lebih hulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apabila suhu umpan terukur tepat di leher penukar panas (θ_d = 4 s) sementara katup uap lambat (θ_p = 12 s), set θ_{ff} = 0 dan maksimalkan respon dengan rasio lead/lag moderat. Latihan: berapa meter ke hulu sensor harus dipindah pada laju fluida 2,0 m/s agar θ_d = θ_p?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prediksi beban berbasis deret waktu atau MPC.</p>

  <h4>Keterkaitan</h4>
  <p>Sesuai penjelasan [S1] Bab 15 dan [S4] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai negatif ke blok delay DCS yang akan memicu galat parameter atau diabaikan diam-diam tanpa menyesuaikan ekspektasi kinerja.</p>
  </details>

  <details>
  <summary><h3>C. Pembatasan lonjakan awal (lead-kick) dan rasio maksimum lead/lag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar aksi lead agresif tidak menyebabkan katup jenuh atau menggandakan derau pemancar.</p>

  <h4>Poin bahasan</h4>
  <p>Hitung lonjakan sesaat Δu(0^+) = K_{ff}·(τ_lead / τ_lag)·Δd; aturan praktis membatasi rasio τ_lead / τ_lag; pengaruh terhadap keausan mekanis katup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penguatan dinamis puncak M_lead = τ_lead / τ_lag.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menjaga katup dari sentakan ekstrem dan amplifikasi derau, batasi rasio τ_lead / τ_lag pada rentang 0,2 ≤ τ_lead/τ_lag ≤ 5 (umumnya ≤ 2–3 bila sinyal gangguan agak beriak).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh kita, M_lead = 48,0 / 36,0 = 1,333, sehingga lonjakan awal hanya 1,33 kali nilai statisnya—sangat aman dan halus bagi katup uap. Latihan: evaluasi bahaya jika τ_lead = 120 s dan τ_lag = 10 s pada sinyal berderau 1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau blok orde satu tanpa filter derivatif orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk pada panduan praktis [S4] Bab 5 dan [S5] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan rasio τ_lead/τ_lag tak terbatas pada proses dengan τ_d sangat kecil sehingga aktuator bergerak ekstrem setiap kali gangguan berubah sedikit.</p>
  </details>

  <details>
  <summary><h3>D. Implementasi diskrit lead–lag di blok fungsi DCS/PLC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bentuk persamaan beda atau struktur blok standar yang digunakan pengontrol digital industri.</p>

  <h4>Poin bahasan</h4>
  <p>Waktu pencuplikan T_s; parameter blok LD/LG standar di DCS; bentuk paralel penjumlahan K_ff·[d + (τ_lead − τ_lag) dd/dt] tertapis; inisialisasi bumpless.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran y_ff[k] dan waktu cuplik T_s ≪ min(τ_lead, τ_lag).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan waktu cuplik T_s ≤ 0,1 · min(τ_lead, τ_lag) dan simpan nilai keadaan dalam blok saat mode feedforward dimatikan agar tidak muncul lonjakan ketika dihidupkan kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan τ_lag = 36,0 s, laju eksekusi tugas DCS T_s = 1,0 s sudah memberikan resolusi sangat baik (36 kali lebih cepat dari τ_lag). Latihan: sebutkan dampak bila programmer membiarkan τ_lag = 0 pada blok LD/LG digital.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bahasa pemrograman tertentu seperti IEC 61131-3 ST atau Ladder.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 18 (peran PLC/DCS sebagai pelaksana); lihat [S1] Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan perubahan parameter τ_lead atau τ_lag secara mendadak pada mode otomatis tanpa memverifikasi respons bumpless blok fungsi.</p>
  </details>

  <details>
  <summary><h3>E. Penalaan lapangan (field trimming) parameter feedforward dinamis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan K_{ff}, rasio lead–lag, dan tunda θ_{ff} langsung berdasarkan bentuk penyimpangan PV saat gangguan terjadi.</p>

  <h4>Poin bahasan</h4>
  <p>Diagnosis visual pola gelombang PV (lonjakan searah vs berlawanan arah, terlalu dini vs terlalu lambat); penyesuaian iteratif kecil ±10–20%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda penyimpangan awal ΔPV_awal dan simpangan tunak residual ΔPV_akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati PV saat terjadi perubahan gangguan tangga (feedback tetap MAN): (1) bila PV menyimpang lalu tidak kembali nol, koreksi K_{ff}; (2) bila PV memuncak lalu turun mendahului kondisi tunak, kurangi τ_lead atau perbesar θ_{ff}; (3) bila PV terlambat pulih, naikkan τ_lead.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu keluar penukar panas melonjak +1,5 °C tepat saat suhu umpan turun (over-compensation sementara) lalu kembali tepat 0 °C, berarti K_{ff} sudah akurat tetapi τ_lead terlalu besar atau θ_{ff} terlalu kecil. Latihan: tafsirkan gejala bila PV turun tajam dulu lalu naik perlahan ke 0 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan kondisi pabrik cukup stabil untuk memisahkan gangguan uji.</p>

  <h4>Keterkaitan</h4>
  <p>Pedoman lapangan bersumber dari [S2] Bab 12 dan [S5] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menala feedforward saat loop feedback tetap agresif sehingga sulit membedakan kontribusi koreksi dari feedback dan dari feedforward.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Kombinasi Feedforward–Feedback dalam Operasi Industri</h2></summary>

<p><strong>Catatan:</strong> Menggabungkan ketangkasan proaktif feedforward dengan ketelitian kondisi tunak feedback serta menjaga keamanan sistem saat gangguan besar atau katup jenuh.</p>

  <details>
  <summary><h3>A. Titik penjumlahan sinyal feedforward (additive vs multiplicative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih titik injeksi sinyal feedforward yang tepat di keluaran PID atau sebagai setpoint loop slave.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur penjumlahan u = u_fb + u_ff; struktur perkalian u = u_fb · f(d); penerapan pada kaskade dengan mengumpankan u_ff ke setpoint aliran sekunder.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u_total(t) = u_fb(t) + u_ff(t) dengan bias titik kerja u_ff,0 = 0 pada kondisi nominal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan struktur penjumlahan (additive) untuk gangguan yang tidak mengubah penguatan proses secara proporsional; gunakan perkalian (multiplicative/ratio) bila gangguan secara langsung menskalakan kebutuhan energi seperti laju alir umpan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penukar panas uap, suhu umpan diinjeksikan secara penjumlahan, sedangkan perubahan laju alir umpan utama lebih tepat diinjeksikan secara perkalian ke kebutuhan energi uap. Latihan: gambarkan titik penjumlahan feedforward ketika loop aliran kaskade sudah terpasang.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penggabungan linier dan rasio sederhana tanpa model MIMO penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konfigurasi merujuk pada [S1] Bab 15 dan [S4] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sinyal feedforward mentah yang tidak memiliki pengurangan titik nominal (bias) sehingga keluaran total langsung melompat saat feedforward diaktifkan.</p>
  </details>

  <details>
  <summary><h3>B. Analisis stabilitas loop tertutup dengan feedforward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa blok feedforward di luar lintasan umpan balik tidak mengubah persamaan karakteristik stabilitas.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi alih tertutup Y(s)/D(s) = [G_d + G_p G_{ff}] / [1 + G_p G_c]; invariansi kutub karakteristik terhadap G_{ff}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan karakteristik 1 + G_p(s) G_c(s) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selama G_{ff}(s) sendiri stabil (tidak memiliki kutub di bidang kanan kompleks), penambahan feedforward tidak pernah dapat membuat sistem loop tertutup yang semula stabil menjadi tidak stabil secara linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem penukar panas kita, meski K_{ff} keliru diset dua kali lebih besar, respons tetap tidak berosilasi tak terbatas karena kutub 1 + G_p G_c tidak berubah; hanya puncak lonjakan sementara yang membesar. Latihan: buktikan pernyataan ini dari diagram blok.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku apabila sinyal feedforward tidak mengandung umpan balik tersembunyi dari PV.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian matematis terdapat pada [S1] Bab 15 dan [S3] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal dari variabel yang ikut dipengaruhi katup (PV hilir) masih boleh diperlakukan sebagai gangguan bebas feedforward.</p>
  </details>

  <details>
  <summary><h3>C. Bumpless enable/disable feedforward pada operasi transisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur pengaktifan dan pemutusan jalur feedforward tanpa memicu guncangan proses.</p>

  <h4>Poin bahasan</h4>
  <p>Pengurangan bias awal saat aktivasi (d − d_0); mekanisme tracking pada integral feedback; validasi batas atas/bawah kontribusi feedforward.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_ref = d saat aktivasi dan u_ff = K_{ff} · (d − d_ref).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat feedforward diaktifkan di mode operasi normal, kunci bias keluaran feedback u_fb dengan mengurangi nilai u_ff awal agar total sinyal u = u_fb + u_ff tepat sama sebelum dan sesudah penyambungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika operator menyalakan feedforward saat suhu umpan berada di 65 °C sementara nilai desain awal 50 °C tanpa kompensasi bias, katup uap akan mendadak menyentak −10% dalam satu detik. Latihan: tuliskan syarat logika bumpless transfer untuk tombol ON/OFF feedforward.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain layar grafis HMI DCS secara kosmetik.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 18 (bumpless transfer di DCS) dan [S5] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah status feedforward langsung saat kondisi pabrik sedang startup ekstrem tanpa memastikan status sensor gangguan sehat.</p>
  </details>

  <details>
  <summary><h3>D. Interaksi feedforward dengan batas saturasi katup dan anti-windup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan mekanisme anti-windup feedback tetap bekerja benar ketika u_ff mengambil sebagian besar ruang kerja katup.</p>

  <h4>Poin bahasan</h4>
  <p>Pengurangan ruang gerak efektif feedback; kewajiban clamp pada total u_fb + u_ff (bukan hanya u_fb); pelepasan bias feedforward saat aktuator jenuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u_cmd = clamp(u_fb + u_ff, u_min, u_max) dan galat saturasi e_sat = u_cmd − (u_fb + u_ff).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sambungkan sinyal umpan balik anti-windup (back-calculation) pengendali feedback ke nilai aktual u_cmd setelah penjumlahan dan pembatasan, bukan hanya ke keluaran internal u_fb.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika u_ff meminta +45% dan u_fb berada di +60% (total 105%), katup berhenti di 100%; tanpa umpan balik u_cmd ke feedback, integral feedback tetap terakumulasi hingga gangguan berbalik arah. Latihan: sebutkan dampak jika clamp hanya dipasang di u_ff.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas optimasi MPC untuk penanganan kendala majemuk.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan teknis pada [S4] Bab 3 dan [S1] Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal u_ff mendorong total sinyal ke luar rentang 0–100% sementara pengendali feedback tidak menyadari terjadinya saturasi katup.</p>
  </details>

  <details>
  <summary><h3>E. Studi perbandingan kuantitatif: feedback tunggal vs kaskade vs FF+FB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan keunggulan relatif ketiga arsitektur terhadap berbagai jenis gangguan industri.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan respons terhadap gangguan terukur cepat, gangguan tak terukur lambat, dan perubahan setpoint; panduan pemilihan biaya-manfaat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik komparatif ΔIAE, kompleksitas pemeliharaan, serta ketergantungan pada kesehatan sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks keputusan: bila gangguan berada di dalam aktuator dan terukur cepat, prioritaskan kaskade; bila gangguan di luar loop katup dan terukur jelas, terapkan FF+FB; kombinasikan keduanya untuk unit kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penukar panas uap dengan fluktuasi tekanan header sekaligus fluktuasi aliran umpan, kombinasi kaskade uap + feedforward aliran umpan memangkas variansi suhu akhir hingga lebih dari 80% dibanding PID tunggal. Latihan: pilih struktur optimal untuk kolom pemisah bertekanan tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi komparatif bersifat konseptual dan parameterik berbasis model FOPDT.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 3–7; sejalan dengan [S1] Bab 16 dan [S2] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih feedforward yang membutuhkan tiga sensor mahal padahal gangguan sebenarnya dominan datang dari tekanan pipa yang mudah diselesaikan oleh satu loop kaskade.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kendali Rasio (Ratio Control) dan Pengendalian Aliran Umpan</h2></summary>

<p><strong>Catatan:</strong> Membahas menjaga perbandingan tetap antara dua aliran proses (wild stream dan manipulated stream) pada pencampuran, pembakaran, dan rasio refluks.</p>

  <details>
  <summary><h3>A. Arsitektur rasio tipe perkalian (ratio station) vs tipe pembagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua topologi implementasi kendali rasio di pabrik beserta stabilitas penguatannya.</p>

  <h4>Poin bahasan</h4>
  <p>Wild stream (F_A) dan aliran terkendali (F_B); skema pengali F_{B,SP} = R · F_A menuju pengendali aliran; skema pembagi R_pv = F_B / F_A menuju pengendali rasio.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R = F_B / F_A (rasio target dalam satuan teknik), F_A aliran bebas, F_B aliran manipulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan skema perkalian F_{B,SP} = R · F_A dibanding pembagi karena penguatan loop aliran slave tetap konstan; pada skema pembagi, penguatan proses ∂(F_B/F_A)/∂F_B = 1/F_A berubah tajam saat F_A kecil (risiko pembagian nol).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika aliran utama F_A = 120 m³/h dan rasio target R = 0,35, maka setpoint aliran aditif F_{B,SP} tepat 42,00 m³/h. Latihan: hitung perubahan penguatan skema pembagi ketika F_A turun dari 100 m³/h ke 10 m³/h.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pencampuran multi-komponen (n > 2) berbasis optimasi linear.</p>

  <h4>Keterkaitan</h4>
  <p>Sumber utama dari [S1] Bab 15 dan [S2] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan skema pembagi F_B / F_A tanpa proteksi batas bawah pada F_A sehingga sistem meledak (divide-by-zero) saat startup aliran rendah.</p>
  </details>

  <details>
  <summary><h3>B. Normalisasi faktor rasio terhadap span pemancar aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor rasio ternormalisasi (K_r) agar operator dan blok rasio DCS bekerja dengan satuan yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan antara rasio satuan teknik R dan rasio sinyal persen/ternormalisasi K_r; kesalahan fatal bila mengabaikan perbedaan span dua pemancar aliran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Span pemancar aliran A (S_A) dan span pemancar aliran B (S_B); hubungan K_r = R · (S_A / S_B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung K_r = R · (S_A / S_B) ketika blok rasio beroperasi dalam persen skala (0–100%); selalu verifikasi di layar HMI apakah parameter rasio memakai satuan teknik atau persen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan R = 0,35, span pemancar F_A = 200 m³/h, dan span pemancar F_B = 100 m³/h, faktor rasio ternormalisasi bernilai K_r = 0,35 × (200/100) = 0,700. Latihan: jika seseorang keliru memasukkan 0,35 ke blok persen, berapa aliran aktual F_B yang terjadi?</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi pemancar sudah terkalibrasi linear (akar kuadrat orifice telah diekstraksi).</p>

  <h4>Keterkaitan</h4>
  <p>Berlandaskan pada [S2] Bab 12 dan [S5] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengekstrak akar kuadrat (square-root extractor) pada sinyal pemancar DP orifice sebelum dimasukkan ke blok perkalian rasio.</p>
  </details>

  <details>
  <summary><h3>C. Penyetelan rasio secara kaskade (trim) dari loop komposisi atau suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kendali rasio dengan loop umpan balik lambat (trim) untuk mempertahankan mutu produk.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh rasio udara–bahan bakar dengan oksigen trim dari analyzer gas buang; contoh rasio refluks distilasi dengan komposisi puncak; batas aman rentang trim rasio.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R_eff = R_nominal + ΔR_trim dengan batas pengaman R_min ≤ R_eff ≤ R_max.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang pengendali komposisi atau suhu lambat di atas blok rasio sehingga keluarannya hanya menggeser nilai R di dalam koridor aman (misalnya ±10% dari rasio stoikiometri).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada boiler berbahan bakar gas, analisis O₂ gas buang membatasi koreksi rasio udara–gas dalam rentang ±0,5 terhadap nilai nominal agar pembakaran tetap aman meski analyzer mengalami gangguan sementara. Latihan: tentukan mode aman bila analyzer O₂ gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kimia pembakaran mendalam ataupun standar keselamatan burner NFPA 85.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 3 (kaskade) dan [S1] Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan loop trim mengubah nilai rasio terlalu bebas hingga memicu campuran terlalu miskin udara atau pembentukan jelaga tebal.</p>
  </details>

  <details>
  <summary><h3>D. Cross-limiting (lead–lag selector) pada rasio udara–bahan bakar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan selektor sinyal untuk mencegah kondisi bahan bakar berlebih saat transien kenaikan maupun penurunan beban.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip air-leads-fuel saat beban naik dan fuel-leads-air saat beban turun; kombinasi blok rasio dengan pemilih High Signal Selector (HSS) dan Low Signal Selector (LSS).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SP_udara = max(permintaan_beban, R · F_gas) dan SP_gas = min(permintaan_beban, F_udara / R).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat permintaan panas naik mendadak, HSS memaksa udara naik lebih dulu; saat beban turun mendadak, LSS memaksa gas turun lebih dulu sebelum udara berkurang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika beban naik cepat dari 60% ke 80%, aliran udara langsung menerima setpoint 80% sementara bahan bakar tertahan mengikuti rasio udara aktual yang terukur di lapangan sehingga selalu ada kelebihan udara sesaat. Latihan: telusuri sinyal saat beban turun dari 80% ke 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; implementasi interlock keselamatan pembakaran tetap berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 dengan Bab 10 (selektor HSS/LSS); lihat [S2] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi blok HSS dan LSS sehingga saat kenaikan beban justru bahan bakar mendahului udara dan memicu asap hitam.</p>
  </details>

  <details>
  <summary><h3>E. Kompensasi keterlambatan transportasi dan ketidakselarasan dinamika aliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus ketika aliran terkendali lebih lambat daripada perubahan wild stream sehingga terjadi lonjakan rasio sesaat.</p>

  <h4>Poin bahasan</h4>
  <p>Dampak perbedaan waktu respons pipa panjang; opsi memperlambat perubahan wild stream atau memasang filter/tunda pada sinyal F_A; batas kestabilan rasio dinamis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat rasio dinamis e_R(t) = F_B(t) − R · F_A(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika aliran A dapat berubah lebih cepat daripada kemampuan katup B mengikutinya, batasi laju perubahan (ramp rate) F_A atau tambahkan blok lag kecil pada F_A hanya bila proses pencampuran memiliki volume penyangga cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada unit pencampuran asam–basa berpipa pendek tanpa tangki penyangga, keterlambatan katup basa selama 3 detik menimbulkan lonjakan pH sesaat hingga 2 unit; penggunaan katup respon cepat menghilangkan lonjakan tersebut. Latihan: usulkan dua cara meredam lonjakan rasio pada pompa bervariabel kecepatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kontrol regulatori aliran cairan/gas non-kompresibel sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan tambahan terdapat pada [S4] Bab 10 dan [S1] Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang penundaan besar pada sinyal wild stream F_A yang berakibat aliran aditif terlambat parah selama perubahan beban produksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kendali Split-Range dan Koordinasi Dua Elemen Kendali Akhir</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan pengoperasian dua atau lebih katup kendali menggunakan satu keluaran pengendali tunggal, seperti sistem pemanasan–pendinginan atau katup kecil–besar.</p>

  <details>
  <summary><h3>A. Konsep split-range dan pemetaan linear keluaran pengendali tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan satu sinyal keluaran u (0–100%) ke dua elemen kendali akhir secara terkoordinasi.</p>

  <h4>Poin bahasan</h4>
  <p>Rentang kendali 0–50% dan 50–100%; contoh klasik katup pendingin (0–50%) dan katup pemanas (50–100%); contoh katup uap bertekanan rendah dan bertekanan tinggi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u ∈ [0, 100%] keluaran pengendali, m_1(u) posisi katup 1, m_2(u) posisi katup 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pemanasan–pendinginan simetris tanpa tumpang tindih: m_heat(u) = max(0, 2(u − 50)) dan m_cool(u) = max(0, 2(50 − u)) dalam satuan persen bukaan katup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada keluaran pengendali u = 72%, katup pemanas terbuka tepat 44,0% dan katup pendingin tertutup penuh 0%; pada u = 34%, katup pendingin terbuka 32,0% dan katup pemanas tertutup 0%. Latihan: hitung bukaan kedua katup pada u = 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas optimasi koordinasi tiga aktuator atau kontrol prediksi.</p>

  <h4>Keterkaitan</h4>
  <p>Berlandaskan pada [S1] Bab 16 dan [S2] Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur kedua katup dalam arah yang sama tanpa memperhatikan aksi fail-safe (ATO/ATC) sehingga keduanya membuka penuh bersamaan saat startup.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan deadband vs overlap pada titik pindah (crossover point)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan efisiensi energi (mencegah pemanasan dan pendinginan serentak) dengan kelancaran transisi di sekitar titik silang.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi deadband (celah mati di sekitar 50%) dan overlap (tumpang tindih kecil); dampak terhadap penghematan energi dan osilasi di titik silang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar deadband Δu_db (misalnya 48–52%) atau lebar overlap Δu_ov (misalnya 47–53%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan deadband sempit 2–4% ketika tujuan utama adalah mencegah pemborosan utilitas panas/dingin sekaligus; gunakan overlap kecil hanya bila kedua katup tidak boleh menghentikan aliran total (seperti bypass tekanan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaktor batch, memasang deadband 48–52% mencegah katup uap dan katup air dingin membuka bersama akibat riak sensor suhu ±0,2 °C di sekitar setpoint. Latihan: sebutkan kerugian bila deadband diset terlalu lebar (misalnya 35–65%).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis hanya terbatas pada pemetaan statis linear potongan-demi-potongan.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk pada [S5] Bab 5 dan [S1] Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan celah mati terlalu lebar sehingga suhu berosilasi bebas melintasi pita mati sebelum pengendali kembali mampu mengambil kendali.</p>
  </details>

  <details>
  <summary><h3>C. Koordinasi katup kecil dan katup besar untuk memperluas rangeability</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoperasikan dua katup paralel berbeda ukuran guna menjaga presisi aliran rendah sekaligus kapasitas beban puncak.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan rasio rangeability gabungan; pembagian rentang 0–25% (katup kecil) dan 25–100% (katup besar); pencocokan kemiringan penguatan pada titik transisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas Cv_kecil, Cv_besar, dan rasio kapasitas R_Cv = Cv_besar / Cv_kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menjaga penguatan efektif tetap halus saat berpindah dari katup kecil ke besar, bagi rentang keluaran pengendali u secara proporsional terhadap kapasitas Cv masing-masing katup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Katup kecil berkapasitas Cv = 10 dan katup besar Cv = 90 (total 100) idealnya dipetakan ke u = 0–10% (kecil) dan u = 10–100% (besar) agar laju alir per persen kenaikan u tetap konstan di kedua sisi. Latihan: hitung lonjakan penguatan bila titik potong keliru dipasang di 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran mekanis katup atau tabel penurunan tekanan IEC 60534.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip linearisasi pada [S2] Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi rentang u secara rata 50%/50% untuk katup kecil dan besar sehingga penguatan loop melompat sembilan kali lipat di titik transisi.</p>
  </details>

  <details>
  <summary><h3>D. Kompensasi perbedaan penguatan proses antara dua aktuator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari keharusan mengubah parameter PID terus-menerus ketika kendali berpindah antara sisi pemanasan dan pendinginan.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan entalpi uap vs air dingin; penyesuaian skala pemetaan di DCS; penggunaan gain scheduling dua-wilayah sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan proses wilayah 1 (K_{p1}) dan wilayah 2 (K_{p2}), rasio ketimpangan penguatan R_K = K_{p1} / K_{p2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika R_K > 2, terapkan gain scheduling otomatis di blok PID: gunakan K_{c2} = K_{c1} · (K_{p1} / K_{p2}) ketika u melintasi ambang crossover dengan waktu penapisan pendek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apabila katup uap menaikkan suhu reaktor 3,0 °C/% sedangkan katup air dingin menurunkannya hanya 1,0 °C/%, pengendali yang ditala untuk pendinginan akan membuat sisi pemanasan terlalu agresif; kurangi K_c menjadi sepertiga saat di atas 50%. Latihan: hitung batas stabilitas jika tidak dilakukan penskalaan penguatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua wilayah operasi statis.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 2 (linearisasi) dan [S4] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menala satu set parameter PID kompromi yang akhirnya terasa terlalu lambat di sisi pendinginan dan terlalu liar di sisi pemanasan.</p>
  </details>

  <details>
  <summary><h3>E. Keamanan kegagalan daya/udara (fail-safe) pada split-range</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kondisi aman kedua katup ketika pasokan udara instrumen atau arus sinyal terputus total.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan kombinasi ATO/ATC berdasarkan analisis proses aman; contoh katup pemanas fail-closed (ATO) dan pendingin fail-open (ATC).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Posisi gagal FC (Fail-Closed) dan FO (Fail-Open) serta aksi pengubah I/P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tabel kegagalan: pada kondisi kehilangan udara (0 bar) atau 0 mA, pastikan katup pemanas tertutup penuh (FC) dan katup pendingin terbuka penuh (FO) untuk mencegah pelarian termal reaktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk reaktor eksotermis, katup air dingin dipilih ATC (0% sinyal → 100% buka) sehingga saat DCS mati atau listrik padam, air dingin mengalir maksimum secara pasif. Latihan: susun tabel kebenaran 4-kondisi untuk u = 0%, 50%, 100%, dan gagal udara.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sertifikasi SIL atau perangkat keselamatan berstandar IEC 61511.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip keselamatan loop pada [S1] Bab 10 dan [S5] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kedua katup sebagai fail-closed (FC) tanpa meninjau risiko kenaikan tekanan atau suhu tak terkendali saat mati lampu.</p>
  </details>

  <details>
  <summary><h3>F. Pengujian transisi crossover saat komisioning split-range</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi pergerakan aktual kedua batang katup dan ketiadaan jeda atau hentakan di sepanjang rentang 0–100%.</p>

  <h4>Poin bahasan</h4>
  <p>Uji sapuan manual u pada titik 0%, 25%, 45%, 50%, 55%, 75%, dan 100%; verifikasi posisi fisik (travel indicator) di lapangan; pencatatan kurva bukaan aktual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik uji kalibrasi DCS vs penunjukan batang katup lokal (%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan sapuan naik dan turun dari 0% → 100% → 0% sambil mencatat pembacaan indikator mekanis di kedua katup untuk memastikan titik buka nol, titik silang, dan lebar deadband tepat sesuai spesifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat uji naik 50% → 52%, katup pemanas mulai terangkat bersih pada 52% sementara katup pendingin sudah duduk rapat di 0% sejak 48%. Latihan: identifikasi penyebab jika kedua katup terbuka bersamaan pada u = 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kalibrasi internal positioner cerdas melalui protokol HART.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Bab 16 (loop check); rujukan di [S5] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa pembacaan grafis di layar DCS tanpa menurunkan teknisi ke lapangan untuk memverifikasi dudukan fisik kedua katup.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kendali Selektif, Override, dan Pemilih Sinyal (HSS/LSS)</h2></summary>

<p><strong>Catatan:</strong> Menguraikan koordinasi banyak pengendali pada satu katup tunggal guna melindungi batas operasi aman proses secara otomatis tanpa trip mendadak.</p>

  <details>
  <summary><h3>A. Prinsip pemilih sinyal tinggi (HSS) dan rendah (LSS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan fungsi blok High Signal Selector dan Low Signal Selector untuk memilih perintah katup paling aman.</p>

  <h4>Poin bahasan</h4>
  <p>Satu aktuator, dua atau lebih pengendali paralel (normal + proteksi); logika min/max terhadap arah aksi katup ATO/ATC; perbandingan override vs interlock trip.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u_cmd = max(u_1, u_2) untuk HSS; u_cmd = min(u_1, u_2) untuk LSS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jenis selektor dari arah gagal katup: bila kondisi berbahaya menuntut katup tertutup dan katup berjenis ATO, pilih LSS agar sinyal terkecil selalu menang ketika batas bahaya mendekat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kompresor gas, pengendali aliran normal (FC) dan pengendali tekanan isap minimum (PC) bersama-sama masuk ke blok LSS menuju katup isap ATO; jika tekanan isap turun di bawah 1,8 bar, keluaran PC merosot dan mengambil alih katup. Latihan: pilih HSS atau LSS bila katup berjenis ATC.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti sistem keselamatan berinstrumen (SIS) atau katup pelepas tekanan mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan utama pada [S1] Bab 16 dan [S2] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang HSS pada katup yang justru memerlukan penutupan aman (ATO) sehingga pengendali batas malah gagal mengambil alih saat bahaya tiba.</p>
  </details>

  <details>
  <summary><h3>B. Proteksi anti-windup eksternal pada pengendali yang sedang tidak terpilih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah pengendali siaga (standby) menumpuk integral saat tidak mengendalikan katup secara aktif.</p>

  <h4>Poin bahasan</h4>
  <p>Bahaya reset windup pada pengendali override yang menganggur; penggunaan external reset feedback (ERF) dari keluaran selektor u_cmd; mekanisme pemulihan mulus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal pelacakan bersama u_track = u_cmd yang diumpankan balik ke seluruh pengendali peserta selektor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sambungkan keluaran akhir blok selektor (u_cmd) ke terminal external reset/tracking setiap pengendali yang masuk ke HSS/LSS sehingga nilai integral pengendali yang kalah selalu mengikuti posisi aktual katup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama operasi normal, pengendali tekanan isap (PC) kalah dari pengendali aliran (FC); dengan ERF aktif, keluaran PC hanya berada sedikit di atas u_cmd dan akan mengambil alih halus tepat saat tekanan mendekati ambang 1,8 bar. Latihan: gambarkan akibat bila PC tidak memakai ERF selama dua jam operasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada arsitektur blok PID DCS dengan fitur external reset.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep ERF dijelaskan dalam [S4] Bab 3 dan [S1] Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan batas saturasi internal masing-masing PID (0–100%) alih-alih mengumpankan balik keluaran aktual selektor u_cmd.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan sinyal redundan (median selector 2oo3) untuk sensor kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pemilih median guna menolak pembacaan tunggal menyimpang dari tiga pemancar paralel.</p>

  <h4>Poin bahasan</h4>
  <p>Skema 2-out-of-3 (median select); deteksi penyimpangan (deviation alarm) antar sensor; peningkatan ketersediaan proses tanpa shutdown palsu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PV_sel = median(PV_1, PV_2, PV_3) dan ambang deviasi ΔPV_alm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih nilai tengah dari ketiga pemancar yang sehat; picu alarm diagnostik jika |PV_i − PV_sel| > ΔPV_alm sehingga teknisi dapat mengkalibrasi sensor rusak tanpa menghentikan produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaktor suhu tinggi, jika satu dari tiga termokopel mengalami open-circuit dan melonjak ke nilai maksimum, pemilih median tetap menjaga PV_sel stabil berdasarkan dua termokopel yang sehat. Latihan: apa yang terjadi bila dua pemancar gagal bersamaan ke arah yang sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas arsitektur voting perangkat keras SIS berstandar SIL-3.</p>

  <h4>Keterkaitan</h4>
  <p>Sesuai praktik kendali toleransi gangguan di [S2] Bab 12 dan [S5] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata aritmetika tiga sensor alih-alih median sehingga satu sensor yang melonjak ke 999 °C langsung menggeser PV sebesar sepertiganya.</p>
  </details>

  <details>
  <summary><h3>D. Override bertingkat pada unit industri nyata (pompa, boiler, kompresor)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelaah studi kasus override untuk mencegah kavitasi pompa, tekanan boiler berlebih, dan surge kompresor.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh perlindungan tekanan isap pompa; perlindungan suhu pipa keluar furnace; perlindungan batas tekanan gas buang boiler.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas operasi: kendali mutu/produksi normal → kendali pembatasan kendala (constraint/override) → proteksi trip independen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu atur setpoint pengendali override dengan margin aman di dalam batas trip SIS (misalnya bila trip SIS di 1,5 bar, atur override di 1,8 bar) agar operator dan override punya ruang pulih sebelum shutdown terjadi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pompa umpan boiler dilengkapi LSS antara FC aliran dan PC tekanan isap (SP 2,0 bar, trip SIS 1,2 bar), sehingga fluktuasi tangki pasokan hanya menurunkan laju alir sementara tanpa mematikan boiler. Latihan: tentukan margin yang masuk akal antara override suhu dan trip tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kurva kompresor sentrifugal maupun perancangan anti-surge pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Studi kasus sejajar dengan [S1] Bab 16 dan [S2] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan setpoint pengendali override terlalu rapat atau sama dengan setpoint trip SIS sehingga alarm dan shutdown selalu terjadi bersamaan.</p>
  </details>

  <details>
  <summary><h3>E. Penalaan khusus pengendali override agar transisi tidak memicu hunting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan filosofi penalaan pengendali normal dengan pengendali pengaman batas (override).</p>

  <h4>Poin bahasan</h4>
  <p>Pengendali override harus sedikit lebih cepat namun teredam baik; pencegahan chattering (bolak-balik cepat) antara dua pengendali di sekitar ambang batas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita selektor, waktu integral T_i override, dan indikator status aktif DCS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tala pengendali override dengan respons cepat dan bebas overshoot (misalnya SIMC moderat), serta tambahkan notifikasi status jelas di HMI setiap kali override mengambil alih katup agar operator tahu proses sedang terbatasi kendala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pengendali tekanan isap override berosilasi di sekitar 1,8 bar, LSS akan terus berpindah antara FC dan PC tiap beberapa detik; memperbesar T_i override sedikit menghentikan ayunan peralihan. Latihan: usulkan indikator HMI penting bagi loop override.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada override satu katup dengan dua atau tiga pengendali.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan praktis merujuk pada [S4] Bab 10 dan [S5] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan override aktif diam-diam sepanjang sif tanpa pemberitahuan kepada operator sehingga target produksi terus meleset tanpa disadari.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pengantar Interaksi Multivariabel dan Relative Gain Array (RGA)</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan persoalan dua-masukan dua-keluaran (2×2) yang saling memengaruhi, perhitungan matriks penguatan relatif (RGA), dan aturan pemasangan pasangan kontrol.</p>

  <details>
  <summary><h3>A. Matriks fungsi alih 2×2 dan asal mula interaksi antar loop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan bagaimana perubahan satu katup memengaruhi dua variabel proses sekaligus pada pabrik terintegrasi.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh sistem pencampuran aliran total dan komposisi; kolom distilasi biner (suhu puncak dan dasar); suku kopling silang G_12 dan G_21.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks G(s) = [[G_11, G_12], [G_21, G_22]] dengan keluaran Y = G·U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung respons statis y_1 = K_11 u_1 + K_12 u_2 dan y_2 = K_21 u_1 + K_22 u_2; interaksi tidak dapat diabaikan apabila kedua suku silang K_12 dan K_21 signifikan dibanding suku diagonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem 2×2 dengan matriks statis G = [[1,5; 0,4], [0,6; 1,2]], menaikkan u_1 sebesar 10% ikut menggeser y_2 sebesar 6,0% di luar perubahan y_1 sebesar 15,0%. Latihan: identifikasi pasangan loop mana yang lebih kuat koplingnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar khusus sistem 2×2 statis; analisis MIMO orde tinggi n×n dibahas pada literatur lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar teori dari [S1] Bab 18 dan [S6] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menala kedua loop PID secara terpisah di lapangan seolah-olah keduanya berdiri sendiri padahal keduanya saling berlawanan arah.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan Relative Gain Array (RGA) secara analitik dan matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai λ_11 untuk mengukur nisbah penguatan loop terbuka terhadap loop tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi fisik λ_ij; rumus eksak elemen-elemen RGA 2×2; sifat jumlah baris dan kolom RGA selalu sama dengan satu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RGA = G ⊙ (G^(−1))^T; untuk sistem 2×2, λ_11 = 1 / [1 − (K_12 K_21)/(K_11 K_22)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung determinan det(G) = K_11 K_22 − K_12 K_21, lalu peroleh λ_11 = (K_11 K_22) / det(G), λ_12 = 1 − λ_11, λ_21 = 1 − λ_11, dan λ_22 = λ_11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk G = [[1,5; 0,4], [0,6; 1,2]], diperoleh det(G) = 1,56 sehingga λ_11 = 1,1538 dan λ_12 = −0,1538. Latihan: verifikasi bahwa jumlah setiap baris dan kolom matriks RGA tepat bernilai 1,0000.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada kondisi statis (ω = 0) dan matriks G nonsingular.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep klasik Bristol diulas dalam [S1] Bab 18 dan [S6] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan transpos matriks invers saat menghitung RGA dengan perangkat lunak matriks sehingga elemen luar-diagonal terbalik posisinya.</p>
  </details>

  <details>
  <summary><h3>C. Aturan Bristol untuk pemasangan pasangan (loop pairing) yang aman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan nilai numerik λ_ij untuk memilih pasangan masukan–keluaran terbaik dan menghindari ketidakstabilan struktural.</p>

  <h4>Poin bahasan</h4>
  <p>Arti λ = 1 (tidak ada interaksi), 0 < λ < 1 (interaksi sedang), λ > 1 (penguatan menurun saat loop lain tutup), λ < 0 (pembalikan tanda penguatan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pairing: pilih pasangan dengan nilai λ_ij positif dan paling mendekati 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari keras memasang pasangan pada elemen dengan λ_ij < 0 karena membuka atau menutup salah satu loop akan membalik tanda penguatan loop lainnya dan langsung memicu ketidakstabilan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh tandingan G_neg = [[1,0; 2,0], [1,5; 1,0]], diperoleh λ_11 = −0,5000 sehingga pasangan diagonal (u_1–y_1, u_2–y_2) sangat berbahaya; pasangan silang (u_1–y_2, u_2–y_1) dengan λ_12 = 1,5000 jauh lebih aman. Latihan: periksa apakah pasangan diagonal selalu cocok jika λ_11 = 0,85.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas seleksi pasangan berdasarkan RGA statis tanpa uji Niederlinski lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Aturan pairing merujuk pada [S1] Bab 18 dan [S2] Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang pasangan pada elemen dengan λ negatif hanya karena kedekatan fisik letak pipa di lapangan.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh interaksi pada penalaan dua loop PID (detuning)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dua loop yang berinteraksi kuat harus ditala lebih longgar dibandingkan loop tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Pengecilan bandwidth untuk menghindari perburuan timbal balik; strategi prioritas kecepatan (satu loop cepat, satu loop lambat); uji interaksi tertutup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor detuning α > 1 yang melonggarkan waktu respons tertutup τ_c baru = α · τ_c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat dua loop memiliki λ_11 jauh dari 1 (misalnya > 3), jangan menala keduanya sama cepat; beri prioritas satu loop kritis (mutu utama) tetap responsif sementara loop sekunder ditala 3–5 kali lebih lambat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kolom pemisah kecil, loop tekanan dijaga cepat sedangkan loop suhu baki ditala lebih lembut agar keduanya tidak saling memancing osilasi saat perubahan beban. Latihan: sebutkan dampak jika kedua loop sama-sama memakai penalaan agresif Ziegler–Nichols.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada strategi praktis berbasis PID desentralisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan pedoman penalaan multiloop di [S1] Bab 18 dan [S4] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel ulang satu loop berkali-kali padahal akar osilasi sebenarnya berasal dari loop tetangga yang sedang bergerak terlalu cepat.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan RGA statis dan kapan dinamika frekuensi perlu ditinjau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kasus saat interaksi terlihat jinak di kondisi tunak tetapi berbahaya pada frekuensi operasi tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa RGA statis (s = 0) tidak melihat perbedaan waktu tunda θ_12 vs θ_21; makna konsep RGA satu arah (triangular); pengantar kebutuhan decoupling.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RGA bergantung frekuensi Λ(jω) = G(jω) ⊙ [G(jω)^(−1)]^T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pula apakah matriks G mendekati segitiga (hanya satu dari G_12 atau G_21 yang dominan); pada kondisi tersebut λ_11 = 1 namun interaksi dinamis tetap dapat mengganggu loop kedua selama transien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika aliran utama mengubah suhu sekaligus tekanan tetapi suhu sama sekali tidak mengubah aliran, RGA statis menunjukkan λ_11 = 1,0000 walau gangguan satu arah tetap memerlukan feedforward atau decoupling. Latihan: rangkum dua syarat sebelum mempercayai hasil RGA statis.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar kualitatif; perancangan multivariabel berbasis nilai singular H_∞ di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk pada [S6] Bab 3 dan [S1] Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap λ_11 = 1 otomatis berarti tidak ada interaksi dinamis sama sekali di sepanjang pita frekuensi kerja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Decoupling Statis dan Dinamis Sederhana (Pengantar 2×2)</h2></summary>

<p><strong>Catatan:</strong> Menguraikan pemasangan jaringan decoupler sederhana di antara pengendali PID dan proses 2×2 untuk memisahkan pengaruh silang antar dua loop.</p>

  <details>
  <summary><h3>A. Konsep ideal decoupling dan penurunan matriks decoupler 2×2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan blok pemisah sinyal (decoupler) agar masing-masing PID hanya melihat satu variabel proses bebas interaksi.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur decoupled controller → decoupler D(s) → proses G(s); persamaan tujuan diagonalisasi G(s)·D(s) = diag; hubungan erat dengan filosofi feedforward.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks decoupler D(s) = [[D_11, D_12], [D_21, D_22]] dengan elemen diagonal biasanya diset 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada simplified decoupling 2×2 (D_11 = D_22 = 1), tetapkan syarat suku luar-diagonal nol: G_11 D_12 + G_12 = 0 → D_12 = −G_12 / G_11, dan G_22 D_21 + G_21 = 0 → D_21 = −G_21 / G_22.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk matriks statis G = [[1,5; 0,4], [0,6; 1,2]], diperoleh elemen decoupler statis D_12 = −0,4/1,5 = −0,2667 dan D_21 = −0,6/1,2 = −0,5000. Latihan: hitung hasil perkalian matriks G·D dan amati hilangnya suku luar-diagonal.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada arsitektur pengantar 2×2 linier; tidak membahas decoupling orde tinggi atau MPC.</p>

  <h4>Keterkaitan</h4>
  <p>Penurunan langsung merujuk pada [S1] Bab 18 dan [S2] Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang decoupler pada sistem 2×2 dengan sensitivitas matriks tinggi (condition number besar) yang justru memperparah galat model.</p>
  </details>

  <details>
  <summary><h3>B. Decoupling parsial (satu arah) versus decoupling penuh (dua arah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih struktur decoupling paling ringkas sesuai kekuatan interaksi dan kemudahan pemeliharaan di lapangan.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan hanya satu blok D_12 (atau D_21) sudah cukup; kemudahan pemahaman bagi operator; berkurangnya beban pemeliharaan saat salah satu loop masuk mode manual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Partial decoupling dengan D_21 = 0 atau D_12 = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang decoupling satu arah saja bila satu variabel jauh lebih prioritas atau salah satu kopling silang jauh lebih besar; ini menjaga struktur tetap sederhana dan meminimalkan risiko ketidaksesuaian model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pencampur suhu dan laju alir total, perubahan rasio aliran panas menggeser suhu drastis sementara perubahan laju total ditangani cepat oleh aliran; decoupling satu arah sering sudah memangkas > 70% gangguan silang. Latihan: sebutkan satu keunggulan pemeliharaan decoupling satu arah dibanding penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi hanya pada dua jalur kontrol terpasang.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk pada [S1] Bab 18 dan [S3] Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memaksakan decoupling penuh dua arah ketika satu arah saja sudah mencukupi kebutuhan mutu proses.</p>
  </details>

  <details>
  <summary><h3>C. Syarat kausalitas pada decoupler dinamis lead–lag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan blok decoupler D_12(s) dan D_21(s) dapat direalisasikan secara fisik dengan waktu tunda non-negatif.</p>

  <h4>Poin bahasan</h4>
  <p>Rasio FOPDT pada G_12/G_11; kasus bila θ_12 < θ_11 (tak kausal); pembulatan praktis memakai gain statis ditambah lead–lag.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D_12(s) = −(K_12/K_11) · [(τ_11 s + 1)/(τ_12 s + 1)] · e^(−(θ_12 − θ_11)s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seperti pada feedforward (Bab 6), jika θ_12 < θ_11, set waktu tunda decoupler menjadi nol (θ_D = 0) dan batasi rasio lead/lag pada kisaran aman agar tidak memicu lonjakan aktuator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jalur gangguan silang G_12 memiliki tunda 6 s sementara jalur utama G_11 bertunda 12 s, decoupler dinamis tidak bisa memprediksi masa depan 6 s sehingga cukup memakai lead–lag tanpa penundaan negatif. Latihan: bandingkan kemiripan syarat kausalitas ini dengan Bab 6.B.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas faktorisasi inverse inner-outer MIMO.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan Bab 6 dan [S1] Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan parameter waktu tunda negatif atau derivatif murni tanpa filter di dalam implementasi decoupler digital.</p>
  </details>

  <details>
  <summary><h3>D. Masalah anti-windup dan peralihan mode manual pada sistem ter-decouple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melindungi sistem ketika salah satu dari dua loop dialihkan ke mode manual atau satu katup menyentuh batas 0%/100%.</p>

  <h4>Poin bahasan</h4>
  <p>Apa yang terjadi jika decoupler tetap aktif saat loop 1 dalam mode MAN; kewajiban mematikan/menahan jalur lintas saat saturasi; tracking bumpless.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Status aktif decoupling DECOUP_EN = (AUTO_1 AND AUTO_2) AND (NOT SAT_1) AND (NOT SAT_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan logika proteksi di DCS agar bila salah satu loop keluar dari mode AUTO atau menyentuh batas katup, aksi silang decoupler ditahan atau dimatikan secara halus (bumpless) agar tidak mengacaukan loop yang masih aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apabila operator menaruh loop suhu di MAN pada 50% selama pemeliharaan sementara loop aliran tetap AUTO, decoupler aktif yang terus menggeser katup suhu akan mengganggu kestabilan termal secara tak terduga. Latihan: rancang syarat aktivasi aman bagi DECOUP_EN.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menulis kode PLC; logika disajikan sebagai diagram kondisi fungsional.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan rekomendasi [S4] Bab 10 dan [S1] Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan blok decoupler tetap mengirim sinyal koreksi ke katup yang sedang ditahan jenuh di 100% sehingga loop pasangan terus menyimpang.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi batas praktis decoupler dan kapan beralih ke MPC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi industri ketika pendekatan PID+decoupler mulai kewalahan dan kontrol multivariabel modern patut dipertimbangkan.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah variabel > 3×3; kendala keras (constraints) yang sering berpindah-pindah; ketidakpastian model tinggi; beban pemeliharaan teknisi lapangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas praktis rekayasa PID+decoupler pada sistem 2×2 hingga 3×3 dengan kendala longgar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan PID + decoupler selama jumlah variabel ≤ 2–3 dan kendala katup jarang aktif bersamaan; pertimbangkan eskalasi ke Model Predictive Control (MPC) apabila koordinasi banyak kendala menjadi penentu utama keuntungan pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kolom distilasi dengan lima variabel mutu dan batas daya reboiler yang selalu berubah-ubah jauh lebih rapi ditangani MPC dibanding menumpuk sepuluh blok decoupler manual. Latihan: buat perbandingan singkat PID+decoupler vs MPC dari sisi pemeliharaan.</p>

  <h4>Batas Cakupan</h4>
  <p>MPC hanya disebut sebagai batas atas rujukan dan tidak diturunkan secara matematis di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sesuai pandangan [S1] Bab 18 dan Bab 20 serta [S6] Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun jaring decoupler 4×4 secara manual yang tidak mungkin ditala ulang saat pabrik mengalami pergantian jenis bahan baku.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Penalaan Loop Lapangan: Step Test, Bump Test, dan Identifikasi FOPDT</h2></summary>

<p><strong>Catatan:</strong> Menyajikan panduan praktis memperoleh data respons dinamik nyata langsung dari ruang kendali DCS melalui uji langkah dan bump test yang aman bagi produksi.</p>

  <details>
  <summary><h3>A. Persiapan aman sebelum melakukan uji langkah terbuka di lapangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kondisi proses stabil dan tidak ada bahaya keselamatan atau mutu sebelum menyuntikkan perubahan bukaan katup.</p>

  <h4>Poin bahasan</h4>
  <p>Koordinasi dengan operator sif; pencatatan parameter PID awal sebagai cadangan; pengecekan batas alarm dan kualitas sensor; memastikan gangguan eksternal minimal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi tunak awal (steady-state), amplitudo uji Δu, dan batas keselamatan PV_hi/PV_lo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tidak ada pergeseran PV > 5% span selama sedikitnya 2–3 konstanta waktu sebelum pengujian; mulai uji dari mode MAN dengan perubahan langkah kecil Δu = 3–10% (cukup besar agar melampaui derau sensor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penukar panas suhu keluar 80 °C dengan riak derau ±0,2 °C, langkah uji Δu = +5,0% yang menghasilkan perubahan PV +12,0 °C memberikan nisbah sinyal-terhadap-derau 60:1 sehingga kurva FOPDT sangat jernih. Latihan: buat daftar periksa 5 poin sebelum menekan tombol step di DCS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan izin kerja (permit to work) pabrik berisiko tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Pedoman lapangan bersumber dari [S5] Bab 2 dan [S2] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji langkah besar ±25% pada mode operasi puncak sehingga memicu alarm tinggi dan penolakan dari operator pabrik.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan step test terbuka versus bump test tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jenis uji dinamik sesuai sensitivitas unit terhadap deviasi kondisi tunak.</p>

  <h4>Poin bahasan</h4>
  <p>Step test (satu arah hingga tunak baru) vs bump test/doublet (naik lalu kembali turun); uji di mode MAN vs uji setpoint kecil di mode AUTO.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi pulsa Δt_pulse dan amplitudo ganda (doublet).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan step test terbuka bila proses mengizinkan deviasi sementara hingga 4τ_p; gunakan bump test bolak-balik (up-down) bila menjaga kisaran mutu atau stok tangki sangat krusial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kolom distilasi produk spesifikasi ketat, insinyur melakukan bump test ±2% selama setengah menit lalu mengembalikan bukaan katup agar komposisi tidak keluar batas jual. Latihan: sebutkan kekurangan data bump test apabila pulsa terlalu singkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau identifikasi visual/grafis dasar tanpa PRBS otomatis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk pada [S5] Bab 2 dan [S4] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan pencatatan data terlalu dini sebelum PV mencapai minimal 80–90% nilai tunak baru sehingga estimasi τ_p meleset jauh.</p>
  </details>

  <details>
  <summary><h3>C. Metode dua titik (63,2% dan 28,3%) untuk mengekstrak K_p, τ_p, dan θ_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung parameter FOPDT secara cepat dan konsisten langsung dari grafik tren DCS tanpa perangkat lunak rumit.</p>

  <h4>Poin bahasan</h4>
  <p>Penentuan K_p = Δy_∞ / Δu; pembacaan waktu t_28,3 dan t_63,2 saat respons mencapai 28,3% dan 63,2% dari total perubahan; rumus Sundaresan–Krishnaswamy.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_p = 1,5 · (t_63,2 − t_28,3) dan θ_p = t_63,2 − τ_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur selisih waktu t_28,3 dan t_63,2 sejak saat langkah Δu diberikan, lalu terapkan rumus dua titik untuk mendapatkan τ_p dan θ_p secara objektif (mengurangi bias menggambar garis singgung manual).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari kurva tren penukar panas kita, bila t_28,3 = 28,0 s dan t_63,2 = 60,0 s untuk Δu = 5,0% dan Δy = 12,0 °C, maka K_p = 2,4 °C/%, τ_p = 1,5 × (60,0 − 28,0) = 48,0 s, dan θ_p = 60,0 − 48,0 = 12,0 s. Latihan: hitung ulang bila titik t_28,3 terbaca 30,0 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk proses swa-atur (self-regulating) mendekati orde satu dengan derau rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus merujuk pada [S1] Bab 7 dan [S5] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode garis singgung manual pada sinyal berderau tinggi sehingga lokasi titik belok dan waktu tunda meleset parah.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi arah tren dan pengulangan uji naik–turun untuk deteksi non-linearitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi parameter FOPDT antara langkah naik dan langkah turun guna mendeteksi histeresis atau asimetri beban.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan K_p,naik vs K_p,turun; deteksi deadband mekanis katup pada awal langkah; verifikasi arah umpan balik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio asimetri penguatan K_p,naik / K_p,turun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan minimal satu langkah naik dan satu langkah turun dengan amplitudo serupa; jika penguatan berbeda > 30% atau θ_p saat turun jauh lebih lama, curigai adanya stiction katup atau ketidaklinearan karakteristik proses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika langkah +5% menaikkan suhu +12,0 °C sedangkan langkah −5% hanya menurunkannya −8,0 °C, rata-rata K_p tidak lagi mewakili kondisi lokal secara mulus sehingga perlu penyelidikan katup atau gain scheduling. Latihan: bedakan gejala histeresis katup dengan perubahan beban eksternal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji identifikasi kotak-hitam berorde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 17 (stiction katup) dan [S5] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung percaya pada satu kali langkah uji tunggal tanpa pernah menguji arah baliknya.</p>
  </details>

  <details>
  <summary><h3>E. Pencatatan data tren resolusi memadai dan pembersihan derau dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan laju perekaman tren historis DCS agar detail waktu tunda tidak hilang akibat kompresi data.</p>

  <h4>Poin bahasan</h4>
  <p>Pengaruh exception reporting / deadband kompresi historis; laju cuplik rekomendasi T_samp ≤ θ_p / 5; penyimpanan CSV untuk analisis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju cuplik historis f_s dan parameter deadband kompresi historian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Matikan sementara kompresi deadband historian pada tag uji dan gunakan interval perekaman 1 detik untuk loop cepat (aliran/tekanan) atau 1–5 detik untuk loop lambat (suhu/komposisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada loop aliran dengan waktu tunda 2 detik, mengambil data tren dengan kompresi 15 detik akan mengaburkan bentuk awal respons sehingga τ_p dan θ_p tidak dapat dibaca akurat. Latihan: hitung interval perekaman maksimum untuk proses bertunda 10 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur basis data deret waktu tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan operasional terdapat pada [S5] Bab 2 dan [S4] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan tampilan grafik historis terkompresi yang menyambung garis lurus antartitik jarang sehingga mengira waktu tunda nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Metode Penalaan PID Lapangan (IMC/SIMC, Ziegler–Nichols, Cohen–Coon) dan Tuning Tab</h2></summary>

<p><strong>Catatan:</strong> Membandingkan rumus penalaan analitik klasik dan modern serta memandu pengisian parameter yang tepat di halaman tuning tab DCS dengan memperhatikan bentuk persamaan PID.</p>

  <details>
  <summary><h3>A. Aturan penalaan IMC/SIMC (Skogestad) sebagai standar lapangan modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung parameter PI dan PID yang kokoh terhadap galat model menggunakan satu parameter penyetel intuitif τ_c.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus SIMC PI untuk FOPDT; pemilihan τ_c (cepat vs moderat vs halus); keunggulan SIMC dibanding metode klasik dalam mencegah osilasi agresif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_c konstanta waktu loop tertutup target; K_c = τ_p / [K_p (τ_c + θ_p)], T_i = min(τ_p, 4(τ_c + θ_p)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dengan aturan standar Skogestad τ_c = θ_p untuk keseimbangan kecepatan dan ketahanan; jika ingin lebih halus (minim lonjakan), perbesar τ_c = 2θ_p hingga 3θ_p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model penukar panas kita (K_p = 2,4, τ_p = 48,0 s, θ_p = 12,0 s) dengan τ_c = 12,0 s, diperoleh K_c = 0,8333 %/°C dan T_i = 48,00 s. Latihan: hitung K_c baru jika operator meminta respons lebih halus dengan τ_c = 24,0 s.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk FOPDT; varian integrating dijelaskan secara konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus baku dari [S7] (Skogestad 2003) dan [S1] Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan τ_c mendekati nol demi mengejar respons kilat sehingga ketahanan terhadap variasi beban pabrik langsung runtuh.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan Ziegler–Nichols terbuka dan Cohen–Coon terhadap SIMC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui alasan mengapa metode klasik sering terlalu agresif untuk proses industri kontinu modern.</p>

  <h4>Poin bahasan</h4>
  <p>Asumsi peluruhan seperempat (quarter decay ratio); perbandingan nilai K_c dan T_i ketiga metode pada model FOPDT yang sama; situasi saat respons agresif merugikan katup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ZN PI: K_c = 0,9 τ_p/(K_p θ_p), T_i = 3,33 θ_p; CC PI: K_c = (1/(K_p R))(0,9 + R/12), T_i = θ_p(30+3R)/(9+20R) dengan R = θ_p/τ_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai K_c dan T_i hasil ketiga rumus secara berdampingan pada satu lembar kerja; hindari menerapkan ZN atau CC secara mentah pada loop proses tanpa menurunkan penguatan terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model kita (K_p = 2,4, τ_p = 48,0 s, θ_p = 12,0 s, R = 0,250): SIMC memberi K_c = 0,8333, T_i = 48,00 s; ZN memberi K_c = 1,5000, T_i = 39,96 s; CC memberi K_c = 1,5347, T_i = 26,36 s—hampir dua kali lebih agresif dibanding SIMC. Latihan: jelaskan efek T_i yang lebih kecil pada Cohen–Coon terhadap overshoot.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode osilasi tertutup (ultimate gain) Ziegler–Nichols secara eksperimental berisiko.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan langsung merujuk pada [S1] Bab 12 dan [S4] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan nilai Ziegler–Nichols mentah pada loop suhu besar sehingga menyebabkan lonjakan berulang dan keausan katup uap.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali perbedaan bentuk persamaan PID di DCS (Ideal, Seri, Paralel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari salah ketik parameter akibat perbedaan konvensi satuan penguatan dan waktu integral/derivatif antar vendor DCS.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk ISA/Standar (K_c, T_i, T_d) vs bentuk Seri/Interacting vs bentuk Paralel Independen (K_p, K_i, K_d); perbedaan satuan gain vs proportional band (PB = 100/K_c); menit/repeat vs repeat/menit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PB (%) = 100 / K_c (gain tanpa dimensi); 1 repeat/menit = 60 s/repeat (T_i dalam detik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu baca label satuan pada kolom tuning tab DCS sebelum memasukkan angka: konversi K_c ↔ PB, menit ↔ detik, serta repeats/min ↔ min/repeat; jika vendor memakai bentuk paralel, hitung K_i = K_c / T_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika teknisi menghitung T_i = 48,0 s (0,80 menit/repeat) tetapi kolom DCS meminta satuan repeats/min, angka yang benar adalah 1/0,80 = 1,25 repeats/min—bukan 0,80 atau 48. Latihan: konversikan K_c = 0,80 ke nilai Proportional Band (%).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci merek DCS tertentu secara eksklusif; menyajikan konvensi lintas vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Konvensi satuan dirinci dalam [S4] Bab 3 dan [S5] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka 48 (detik) ke dalam kolom yang sebenarnya bersatuan menit atau repeats/menit sehingga aksi integral melenceng puluhan kali lipat.</p>
  </details>

  <details>
  <summary><h3>D. Struktur dan disiplin pengisian Tuning Tab pada sistem DCS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami fungsi setiap kolom penting di halaman tuning tab agar tidak ada pengaturan tersembunyi yang merusak kinerja loop.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter K_c/PB, T_i, T_d; batas keluaran OP_HL/OP_LL; batas laju OP; mode aksi DIRECT/REVERSE; opsi derivative-on-PV vs on-Error; filter derivatif dan deadband kontrol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tuning sheet standar sebagai arsip parameter dasar (baseline).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mengubah parameter di tuning tab, tangkap layar (screenshot) nilai lama; sesuaikan satu parameter utama per langkah verifikasi dan pastikan opsi derivatif (bila dipakai) bekerja pada PV agar perubahan setpoint tidak memicu derivative kick.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada loop aliran yang berderau, mengaktifkan T_d tanpa filter derivatif membuat katup bergetar konstan di frekuensi tinggi; menjaga T_d = 0 (PI murni) di loop aliran adalah praktik terbaik. Latihan: sebutkan empat kolom wajib periksa di tuning tab selain P, I, dan D.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada parameter regulatori PID standar, bukan konfigurasi perangkat lunak HMI.</p>

  <h4>Keterkaitan</h4>
  <p>Panduan praktis merujuk pada [S5] Bab 4 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah parameter P, I, D sekaligus saat loop sedang goyang tanpa mencatat nilai sebelumnya sehingga tidak bisa kembali ke titik awal.</p>
  </details>

  <details>
  <summary><h3>E. Validasi hasil penalaan dengan uji gangguan beban dan setpoint</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan parameter baru yang dimasukkan benar-benar kokoh terhadap gangguan nyata di lantai pabrik.</p>

  <h4>Poin bahasan</h4>
  <p>Uji perubahan setpoint kecil (±2–5% span); pemantauan respons terhadap gangguan beban alami; pengecekan keausan aktuator (valve travel).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio overshoot (%OS) dan waktu pemulihan (settling time t_s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah parameter baru diterapkan, pantau tren minimal selama 5–10 konstanta waktu pada kondisi beban normal dan catat nilai K_c, T_i, T_d final beserta tanggal serta nama pelaksana di loop folder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Parameter SIMC PI (K_c = 0,8333, T_i = 48,00 s) yang diuji pada kenaikan setpoint +2,0 °C menghasilkan overshoot di bawah 5% dan pergerakan katup halus tanpa ayunan susulan. Latihan: tentukan tanda bahwa loop ditala terlalu ketat pasca-validasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas audit kinerja loop otomatis (CPM) skala pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 16 (serah terima) dan [S5] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan penalaan selesai hanya karena grafik terlihat tenang selama lima menit pertama tanpa pernah menyaksikan satu siklus gangguan beban.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Dokumentasi Loop: Nomor Loop P&ID dan Penandaan Instrumen ANSI/ISA-5.1-2024</h2></summary>

<p><strong>Catatan:</strong> Mengenalkan tata cara membaca nomor loop, huruf penanda fungsi instrumen, serta simbol dasar pada P&ID dan diagram loop berdasarkan edisi terkini ANSI/ISA-5.1-2024.</p>

  <details>
  <summary><h3>A. Pembaruan utama dan lingkup pengantar ANSI/ISA-5.1-2024</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal status terkini standar internasional simbol dan penandaan instrumen kendali proses.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan judul dari Instrumentation Symbols menjadi Instrumentation and Control Symbols and Identification (edisi 2024 menggantikan 2022 dan 2009); pemisahan panduan ke ISA-TR5.1.02 dan TR5.1.03; keseragaman komunikasi rekayasa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar ANSI/ISA-5.1-2024 (ISBN 978-1-64331-250-7) sebagai acuan penamaan tag dan simbol P&ID.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap proyek atau dokumen revisi loop mencantumkan edisi standar yang diacu (termasuk konvensi simbol fungsi DCS dan alarm) agar tidak terjadi salah tafsir antar disiplin mekanikal, proses, dan instrumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengendali suhu berbasis DCS di P&ID digambarkan dengan kotak bertanda lingkaran (shared display/shared control) disertai garis horizontal tunggal yang menandakan aksesibilitas operator di ruang kendali utama. Latihan: sebutkan manfaat pemisahan lampiran ke laporan teknis terpisah pada revisi 2024.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar penandaan dan pembacaan simbol; perancangan P&ID penuh di luar cakupan seri ini.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan primer langsung kepada [S8] (ANSI/ISA-5.1-2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan singkatan buatan sendiri di dokumen lapangan yang tidak sesuai tabel huruf fungsi baku ISA-5.1.</p>
  </details>

  <details>
  <summary><h3>B. Struktur huruf penandaan instrumen (variabel terukur dan huruf fungsi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan kode huruf pada balon instrumen P&ID secara cepat dan akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Huruf pertama (measured/initiating variable): F, L, P, T, A; huruf berikutnya (readout/passive/output): I, R, C, T, V, Y, S; pembeda modifikasi seperti D (differential) atau R (ratio).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format kode fungsional + nomor loop, contoh: TIC-101, FCV-101, FY-101, PDIT-204.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca kode tag dari kiri ke kanan: huruf pertama menyatakan besaran proses (T=suhu, F=aliran, P=tekanan, L=level, A=analisis), lalu huruf berikutnya menyatakan fungsi perangkat (T=pemancar, I=penunjuk, C=pengendali, V=katup, Y=komputasi/konverter).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kode FFC-205 menyatakan Pengendali Rasio Aliran (Flow Ratio Controller) pada loop nomor 205, sedangkan FY-205 adalah blok perhitungan rasio atau konverter I/P pada loop yang sama. Latihan: tafsirkan arti tag PIC-302, PT-302, dan PV-302.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memuat huruf fungsi utama untuk kendali regulatori dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Sesuai tabel identifikasi pada [S8] dan [S2] Lampiran A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan huruf kedua Y (relay/komputasi) dengan V (katup) saat mencari daftar tag di ruang instrumen.</p>
  </details>

  <details>
  <summary><h3>C. Konvensi penomoran loop pada arsitektur kaskade, feedforward, dan rasio</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak keterkaitan beberapa instrumen yang membentuk satu kesatuan strategi kendali melalui nomor loop dan akhiran.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan nomor area/unit diikuti nomor urut loop (misalnya 101 atau 10-101); aturan pemakaian sufiks A/B untuk instrumen kembar; penunjukan garis sinyal elektrik, pneumatik, dan tautan perangkat lunak DCS.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nomor loop unik (contoh: 101), sufiks redundansi (TT-101A/B), dan simbol garis sinyal dashed (elektrik) vs garis bertitik-lingkaran (software link).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membaca skema kaskade di P&ID, ikuti garis tautan perangkat lunak dari keluaran master (misalnya TC-101) menuju port setpoint jarak jauh (RSP) pengendali slave (FC-101 atau FC-102) agar jalur kendali utuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga termokopel pemilih median pada Bab 10.C ditandai TT-401A, TT-401B, dan TT-401C yang seluruhnya masuk ke blok pemilih TY-401 sebelum menuju TC-401. Latihan: beri kode tag yang rapi untuk satu sistem rasio aliran dengan dua pemancar dan satu blok perkalian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengatur skema penomoran pabrik spesifik korporasi tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 3, 5, 8, dan standar [S8].</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sufiks A/B pada sensor redundan sehingga kabel sinyal tertukar saat pemasangan terminal.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan dokumen P&ID, Instrument Index, dan Loop Diagram (ILD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami jenis informasi yang tersimpan pada tiap dokumen rekayasa untuk mempermudah pelacakan gangguan.</p>

  <h4>Poin bahasan</h4>
  <p>P&ID menunjukkan filosofi proses dan keterkaitan loop; Instrument Index mendata rentang, spesifikasi, dan lokasi; Instrument Loop Diagram (ILD) merinci terminal kabel, catu daya, dan kartu I/O DCS.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga lapis dokumentasi loop: P&ID → Index → ILD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan P&ID untuk memahami maksud strategi kendali; rujuk Index untuk mengecek span kalibrasi dan jenis katup ATO/ATC; buka ILD ketika teknisi harus mengukur tegangan 24 VDC atau arus 4–20 mA di kotak simpang (junction box).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada edisi 2024, [S8] menambahkan tabel simbol khusus Loop Instrument Diagrams agar gambar penyambungan kabel terminal dari lapangan ke kartu AI/AO DCS semakin seragam. Latihan: dokumen mana yang pertama dibuka jika pemancar tiba-tiba kehilangan sinyal?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembacaan dan pemanfaatan dokumen, bukan menggambar ulang CAD/P&ID penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan lingkup [S8] dan [S5] Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengonfigurasi rentang pemancar di DCS hanya berbekal gambar P&ID yang tidak mencantumkan angka span kalibrasi.</p>
  </details>

  <details>
  <summary><h3>E. Pengelolaan revisi dokumen as-built pasca-komisioning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga kesesuaian dokumen rekayasa di kantor dengan kondisi kabel dan parameter aktual di lapangan.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep red-lining saat komisioning; pembaruan perubahan span, penggantian katup, atau modifikasi kaskade; risiko bahaya akibat dokumen kedaluwarsa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Status dokumen IFC (Issued for Construction) vs As-Built.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap perubahan lapangan (seperti pembalikan aksi katup atau penambahan blok feedforward) wajib dicoret merah (red-line) di gambar cetak dan diajukan menjadi revisi As-Built sebelum serah terima akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang teknisi malam yang berpedoman pada P&ID lama tanpa keterangan penambahan override tekanan isap berisiko salah mematikan loop saat memburu gangguan aliran. Latihan: sebutkan tiga data tuning yang wajib disinkronkan antara DCS dan loop folder.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perangkat lunak manajemen dokumen korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 16 (loop check); lihat [S5] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda pembaruan gambar As-Built berbulan-bulan setelah pabrik berjalan hingga ingatan perubahan sudah hilang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Prosedur Loop Check dan Komisioning Lapangan</h2></summary>

<p><strong>Catatan:</strong> Merinci pemeriksaan sistematis ujung-ke-ujung (end-to-end) untuk memastikan sinyal sensor, pengkabelan, konfigurasi DCS, dan gerakan katup selaras sebelum loop diotomatiskan.</p>

  <details>
  <summary><h3>A. Tahapan uji kontinuitas, isolasi, dan daya pada kabel instrumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keutuhan fisik jalur kabel sebelum memberikan tegangan atau menghubungkannya ke kartu I/O DCS.</p>

  <h4>Poin bahasan</h4>
  <p>Cek pengkabelan sesuai ILD; uji kontinuitas dan polaritas; uji tahanan isolasi (megger) pada kabel tidak terpasang instrumen; pembumian (grounding) pelindung satu sisi saja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahanan loop kabel, polaritas +/− 24 VDC, dan grounding single-point shield.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan instrumen lapangan dan kartu I/O telah dilepas sebelum uji tegangan tinggi isolasi; hubungkan pelindung kabel (shield) hanya di satu ujung (umumnya sisi ruang kabinet DCS) untuk mencegah arus lingkar (ground loop).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel instrumen yang pelindungnya dibumikan di kedua ujung kerap memunculkan riak 50 Hz yang mengacaukan pembacaan suhu kecil. Latihan: mengapa polaritas 4–20 mA harus diverifikasi sebelum daya dinyalakan?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prosedur verifikasi loop standar; tidak menggantikan standar keselamatan kelistrikan tegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk pada praktik industri [S5] Bab 1 dan [S2] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan uji megger saat kabel masih tersambung ke pemancar pintar sehingga merusak rangkaian elektronik internal.</p>
  </details>

  <details>
  <summary><h3>B. Loop check sinyal masukan (4–20 mA AI) dengan injeksi 5 titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi akurasi pembacaan DCS dari batas bawah hingga batas atas rentang pengukuran pemancar.</p>

  <h4>Poin bahasan</h4>
  <p>Injeksi arus 4, 8, 12, 16, dan 20 mA (0%, 25%, 50%, 75%, 100%) dari terminal lapangan; pencocokan nilai teknik di layar HMI DCS; verifikasi alarm HH/H/L/LL.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat indikasi e_ind = |PV_DCS − PV_referensi| dalam persen span.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suntikkan arus uji memakai kalibrator presisi pada 5 titik merata sambil mengonfirmasi komunikasi radio dengan operator di ruang kendali; pastikan galat di tiap titik ≤ ±0,25% span (atau batas toleransi proyek).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pemancar tekanan 0–10 bar, suntikan 12,0 mA (50%) harus menampilkan tepat 5,00 bar di DCS; bila terbaca 5,4 bar, segera cek kesesuaian span di kartu AI dan di tag DCS. Latihan: hitung nilai PV yang benar saat arus uji 16,0 mA pada span −20 hingga 80 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menguji loop analog 4–20 mA tanpa mengulas diagnostik digital HART.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 15 (dokumen ILD) dan [S5] Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan sinyal langsung di rak kabinet belakang ruang kontrol sehingga kabel dari lapangan ke kabinet sama sekali tidak teruji.</p>
  </details>

  <details>
  <summary><h3>C. Loop check keluaran (4–20 mA AO) dan uji sapuan gerak katup (stroke test)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan perintah persen bukaan dari DCS menghasilkan gerakan fisik batang katup yang tepat dan mulus.</p>

  <h4>Poin bahasan</h4>
  <p>Uji gerak naik dan turun 0–25–50–75–100–75–50–25–0%; verifikasi posisi fail-safe saat sinyal 0 mA/udara terputus; pengecekan deadband dan waktu gerak penuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Travel indicator mekanis (%) vs OP perintah DCS (%), waktu langkah (stroking time).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri perintah OP dari layar HMI DCS dalam mode MAN, lalu petugas lapangan memverifikasi pembacaan skala mekanis di batang katup pada kedua arah naik dan turun untuk mengungkap selisih histeresis sejak dini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat perintah DCS turun dari 50% ke 0% pada katup fail-closed (ATO), batang katup harus duduk rapat di posisi 0% dalam waktu wajar tanpa tersangkut; jika berhenti di 4%, kalibrasi zero positioner wajib diperbaiki. Latihan: mengapa uji gerak dua arah (naik dan turun) wajib dilakukan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pembongkaran atau pelumasan mekanis packing katup.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi baseline deteksi awal gangguan stiction pada Bab 17; lihat [S2] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap katup siap beroperasi hanya karena indikator bukaan di layar HMI berubah dari 0% ke 100%.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi logika arah aksi, tracking, dan bumpless transfer struktur majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji interaksi fungsional antar blok pada kaskade, feedforward, rasio, split-range, dan override sebelum startup.</p>

  <h4>Poin bahasan</h4>
  <p>Uji kering (dry run) perpindahan mode MAN→AUTO→CAS; simulasi gangguan sensor BAD pada feedforward; simulasi ambang batas override dengan sinyal suntikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa uji fungsional logika loop majemuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suntikkan nilai simulasi di pemancar untuk membuktikan: (1) mode CAS kaskade melacak bumpless, (2) blok LSS/HSS berpindah tepat ke pengendali override saat ambang tercapai, (3) split-range mematuhi titik crossover.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji kering override kompresor, teknisi menurunkan sinyal pemancar tekanan isap buatan di bawah 1,8 bar dan memverifikasi langsung bahwa penunjukan di HMI berubah ke status OVERRIDE ACTIVE serta katup mengikuti PC. Latihan: susun satu skenario uji kering untuk loop rasio udara–bahan bakar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguji logika trip darurat SIS yang berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan verifikasi atas Bab 3, 5, 8, 9, dan 10; rujukan prosedur uji fungsional terdapat pada [S5] Bab 1 dan [S10] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Baru menemukan arah pembalikan aksi pengendali override setelah gas bertekanan tinggi benar-benar mengalir di pipa produksi.</p>
  </details>

  <details>
  <summary><h3>E. Lembar tanda tangan serah terima (loop check sheet) dan pencatatan awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan bukti uji yang sah sebagai syarat izin masuk ke tahap penalaan dan produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom identitas tag, tanggal, nomor alat kalibrasi, hasil 5-titik, catatan penyimpangan (punch list kategori A/B), dan tanda tangan disiplin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Status Ready for Startup (RFSU).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan setiap lembar loop check yang selesai ditandatangani ke dalam folder arsip proyek bersama tangkapan layar nilai tuning awal untuk dijadikan rujukan pemeliharaan tahun-tahun mendatang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar temuan kecil seperti penutup kotak simpang retak (punch list B) boleh ditutup setelah startup, sedangkan kesalahan polaritas atau katup macet (punch list A) wajib tuntas sebelum izin produksi diterbitkan. Latihan: kelompokkan tiga temuan lapangan ke kategori A atau B.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengikuti alur umum mutu proyek tanpa mengacu pada formulir internal satu perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 15 dan menyiapkan tahap penalaan Bab 13–14; standar dokumentasi serah terima mengacu pada [S5] Bab 6 dan [S8].</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan komisioning secara lisan tanpa pencatatan sehingga masalah yang sudah diperbaiki berulang kembali di unit kembarnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Diagnosis Gangguan Loop: Stiction, Stick-Slip, dan Osilasi Katup</h2></summary>

<p><strong>Catatan:</strong> Membahas identifikasi awal penyebab osilasi berulang di lantai pabrik—khususnya fenomena stiction (static friction) dan stick-slip—serta pemisahannya dari masalah penalaan PID.</p>

  <details>
  <summary><h3>A. Anatomi mekanis fenomena stiction dan stick-slip pada katup kendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami penyebab fisik gerakan tersendat-sendat pada katup pneumatik dan gejalanya pada tren waktu.</p>

  <h4>Poin bahasan</h4>
  <p>Gesekan statis tinggi di packing/stem; gaya aktuator membangun tekanan hingga melompat mendadak (slip-jump); pengulangan siklus menjadi limit cycle.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Stiction S (deadband + stickband dalam %OP), slip-jump J (%MV), dan deadband murni DB = S − J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali ciri utama pada grafik tren waktu: sinyal keluaran pengendali OP bergerak seperti gelombang segitiga (gigi gergaji), sementara variabel proses PV bergerak menyerupai gelombang persegi atau sinus yang terpotong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah katup uap dengan nilai stiction S = 2,5% dan slip-jump J = 1,2% memiliki deadband efektif 1,3%; setiap kali pengendali mengoreksi perlahan, katup diam lalu melompat 1,2% seketika. Latihan: jelaskan mengapa katup tidak pernah bisa diam tepat di tengah nilai setpoint.</p>

  <h4>Batas Cakupan</h4>
  <p>Ulasan diagnosis tingkat pengantar; tidak membahas perancangan ulang packing atau pegas katup.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep baku mengacu pada [S9] (Choudhury et al. 2005) dan [S5] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira osilasi persegi pada PV akibat stiction disebabkan oleh penguatan proporsional PID yang terlalu besar.</p>
  </details>

  <details>
  <summary><h3>B. Diagram PV–OP (elliptical/parallelogram signature) untuk deteksi stiction</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan grafik fasa silang PV terhadap OP untuk membedakan katup lengket dari gangguan eksternal atau penalaan agresif.</p>

  <h4>Poin bahasan</h4>
  <p>Pola khas elips/lingkaran pada penalaan terlalu agresif; pola jajaran genjang/kandang miring bertepi tajam pada stiction; persyaratan data tertutup yang cukup panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Plot bidang fasa X = OP(t) terhadap Y = PV(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plot minimal 5–10 siklus osilasi pada bidang PV vs OP (dengan sumbu sudah terfilter derau ringan): bila terbentuk pola kotak/jajaran genjang dengan sisi datar di mana OP terus naik/turun sementara PV tetap diam, katup sangat dicurigai mengalami stiction.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Loop level tangki yang berosilasi teratur selama 4 jam menunjukkan plot PV–OP berupa persegi panjang miring selebar 2,5% di sumbu OP; setelah positioner dibersihkan, osilasi hilang total tanpa mengubah parameter PID. Latihan: bandingkan bentuk plot PV–OP untuk osilasi akibat gangguan sinus eksternal.</p>

  <h4>Batas Cakupan</h4>
  <p>Digunakan sebagai alat skrining visual; konfirmasi akhir tetap lewat uji lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Metode visual merujuk langsung pada [S9] dan [S5] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganalisis plot PV–OP memakai data tren terkompresi berat sehingga garis sisi datar akibat stiction tersamarkan menjadi elips palsu.</p>
  </details>

  <details>
  <summary><h3>C. Uji isolasi cepat: mematikan mode otomatis ke manual (open-loop check)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan akar masalah osilasi menjadi gangguan eksternal, stiction katup, atau penalaan PID yang buruk dalam beberapa menit.</p>

  <h4>Poin bahasan</h4>
  <p>Pola respons PV ketika pengendali dipindah ke mode MAN selama 2–3 periode osilasi; tabel keputusan tiga cabang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji isolasi AUTO → MAN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alihkan loop berosilasi ke mode MAN pada nilai OP rata-rata: (1) bila osilasi PV langsung berhenti → masalahnya di PID atau stiction katup; (2) bila osilasi PV tetap lanjut → gangguan datang dari luar (external disturbance).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji isolasi loop suhu kolom, saat mode dipindah ke MAN osilasi suhu tetap berjalan persis pada periode 18 menit—bukti kuat bahwa sumber gangguan berasal dari fluktuasi aliran umpan hulu, bukan PID suhu itu sendiri. Latihan: buat langkah lanjut bila osilasi berhenti di mode MAN.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan pemindahan sementara ke MAN disetujui operator agar tidak melanggar batas keamanan.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik praktis terbaik pada [S5] Bab 3 dan [S4] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan berjam-jam menala ulang loop di mode AUTO padahal osilasi berasal dari pompa atau tangki lain di hulu.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan gejala stiction, backlash mekanis, dan saturasi katup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tiga cacat perangkat keras lapangan paling umum agar tindakan perbaikan tepat sasaran.</p>

  <h4>Poin bahasan</h4>
  <p>Ciri hysteresis/backlash (celah kosong saat balik arah tanpa lonjakan); ciri stiction (lonjakan slip-jump setelah tertahan); ciri saturasi (OP terkunci di 0% atau 100%).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan gerak katup ΔPV terhadap perubahan ΔOP saat pembalikan arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji tangga mikro dalam mode MAN (+0,5%, +0,5%, lalu −0,5%, −0,5%): pada backlash, pembalikan arah tidak langsung menggerakkan PV tetapi kemudian bergerak mulus; pada stiction, PV diam lalu melompat sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Katup bola dengan poros aus memperlihatkan celah mati 3% setiap kali arah putaran berbalik namun bergerak tanpa sentakan sesudahnya—ini merupakan backlash, bukan stiction packing. Latihan: sebutkan dampak penalaan integral yang agresif pada katup yang sudah mengalami stiction.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar diagnostik mekanis non-invasif.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan bahasan [S9] dan [S5] Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengetatkan baut packing kelenjar katup secara berlebihan saat memperbaiki kebocoran ringan sehingga justru menciptakan stiction parah.</p>
  </details>

  <details>
  <summary><h3>E. Strategi mitigasi sementara di ruang kendali sebelum perbaikan fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga proses tetap berjalan aman hingga jadwal perawatan (turnaround) katup tersedia.</p>

  <h4>Poin bahasan</h4>
  <p>Melemahkan aksi integral (memperbesar T_i) untuk memperlambat osilasi; mengganti mode ke kaskade atau P-only sementara; larangan mengandalkan deadband perangkat lunak untuk stiction parah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan periode osilasi sementara T_osc dan pengurangan keausan total katup (valve travel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat bahwa satu-satunya solusi permanen stiction adalah perbaikan mekanis katup/positioner; sementara menunggu jadwal perawatan, perbesar waktu integral T_i secara terukur atau turunkan K_c agar amplitudo siklus melemah dan katup tidak cepat habis terpakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaktor yang harus bertahan dua minggu lagi sebelum shutdown, melonggarkan T_i dari 40 s ke 180 s memangkas laju gerak batang katup hingga separuh meski akurasi sesaat sedikit menurun. Latihan: jelaskan mengapa mengaktifkan aksi derivatif (T_d) justru memperburuk kondisi stiction.</p>

  <h4>Batas Cakupan</h4>
  <p>Tindakan sementara tidak menggantikan kewajiban perawatan mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan operasional terdapat pada [S5] Bab 3 dan [S9].</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan penguatan integral terus-menerus guna memaksa PV menempel ke setpoint sehingga katup terus melompat lebih cepat dan merusak trim.</p>
  </details>

  <details>
  <summary><h3>F. Pelacakan kesehatan loop berkala melalui metrik variansi dan perjalanan katup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kebiasaan pemantauan proaktif untuk mendeteksi gejala awal stiction sebelum menurunkan kualitas produk.</p>

  <h4>Poin bahasan</h4>
  <p>Pemantauan persentase waktu mode AUTO vs MAN; total perjalanan katup harian (total valve travel); jumlah pembalikan arah (reversals); pemetaan prioritas perawatan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks perjalanan katup kumulatif TV = ∑|u[k] − u[k−1]| dan persentase waktu-dalam-otomatis (%Auto).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat laporan mingguan untuk sepuluh loop paling sering digeser operator atau memiliki jumlah pembalikan arah tertinggi; prioritaskan inspeksi lapangan pada loop dengan rasio TV tinggi namun kinerja PV buruk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari audit kuartalan pabrik, tiga loop yang menyumbang 60% keluhan operator ternyata semuanya menunjukkan kenaikan total valve travel sebesar dua kali lipat dalam tiga bulan terakhir. Latihan: susun tiga indikator sederhana untuk kartu kesehatan loop bulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi perangkat lunak manajemen aset (APM) komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan [S5] Bab 6 dan [S1] Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya bereaksi ketika produk sudah keluar spesifikasi tanpa pernah memantau persentase loop yang sengaja dibiarkan operator di mode MAN.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Peran PLC/DCS sebagai Pelaksana, Bumpless Transfer, dan Studi Kasus Terpadu</h2></summary>

<p><strong>Catatan:</strong> Menyatukan seluruh materi buku pada konteks platform pelaksana (DCS dan PLC), mekanisme peralihan mode tanpa hentakan, serta satu studi kasus rekayasa terpadu dari P&ID hingga penalaan.</p>

  <details>
  <summary><h3>A. Pembagian peran praktis antara DCS dan PLC sebagai pelaksana loop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kekuatan masing-masing platform dalam menjalankan strategi kendali proses regulatori kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>DCS unggul pada kontrol analog kontinu terpadu, blok fungsi bawaan (kaskade, LD/LG, override), dan historiografi terintegrasi; PLC unggul pada logika diskrit cepat, sekuens mesin, dan biaya satuan rendah untuk unit terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur pelaksana kontinu (DCS) vs sekuensial/diskrit (PLC) serta antarmuka supervisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih DCS untuk unit proses kontinu besar yang kaya loop kaskade, feedforward, dan alarm terpadu; gunakan PLC (dengan blok PID standar) untuk paket skid utilitas kecil atau mesin bersekuens cepat—bukan menulis ulang seluruh kendali kontinu rumit secara manual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pabrik kilang, penukar panas utama dan kolom distilasi dijalankan oleh blok fungsi DCS, sementara kompresor udara instrumen skid berdiri sendiri dijalankan PLC vendor yang mengirim status lewat jaringan komunikasi. Latihan: sebutkan dua alasan mengapa blok fungsi kaskade lebih mudah dipelihara di DCS.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pemrograman kode PLC Ladder, Structured Text, ataupun arsitektur jaringan SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas cakupan Bab 1.F dengan [S1] Bab 17 dan [S10] Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa sistem PLC diskrit tanpa pustaka anti-windup dan tracking yang matang untuk mengoperasikan jaringan override multivariabel rumit.</p>
  </details>

  <details>
  <summary><h3>B. Siklus eksekusi digital dan pemilihan waktu pencuplikan (scan time)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan periode eksekusi tugas kendali PID cukup cepat terhadap dinamika proses namun tidak membebani prosesor.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep loop scan time T_s; dampak T_s terlalu lambat (penambahan waktu tunda efektif ~T_s/2); panduan pemilihan T_s per jenis variabel proses.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunda tambahan akibat pencuplikan digital θ_samp ≈ T_s / 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan praktis T_s ≤ (0,05 hingga 0,1) · (τ_p + θ_p): biasanya 0,25–0,5 s untuk loop aliran/tekanan gas cepat, 1 s untuk level/tekanan lambat, dan 1–5 s untuk suhu/komposisi besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada loop aliran dengan konstanta waktu 5 detik, mengatur tugas scan DCS menjadi 0,5 s memberikan resolusi halus; membiarkannya di 5 detik menambah tunda tak perlu dan menggerus margin fasa. Latihan: periksa apakah waktu cuplik 2 detik cukup aman untuk loop penukar panas kita (τ_p = 48 s, θ_p = 12 s).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan Real-Time Operating System (RTOS) tingkat rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk pada [S1] Bab 17 dan [S4] Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan seluruh loop suhu lambat pada scan 50 ms secara tidak perlu hingga memboroskan beban CPU kontroler tanpa manfaat kualitas.</p>
  </details>

  <details>
  <summary><h3>C. Mekanisme bumpless transfer dan pelacakan mode (MAN, AUTO, CAS, RSP)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin seluruh pergantian mode kendali oleh operator berlangsung mulus tanpa kejutan pada katup maupun variabel proses.</p>

  <h4>Poin bahasan</h4>
  <p>Mode Manual (MAN), Automatic (AUTO), Cascade/Remote SP (CAS/RSP); inisialisasi SP=PV saat MAN→AUTO; inisialisasi bias integral saat perubahan mode; pelacakan otomatis (tracking) ketika gangguan terjadi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Transisi halus: ΔOP = 0 saat switching mode; SP_track = PV saat mode MAN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan dua opsi standar aktif di seluruh blok PID: (1) Setpoint Tracking (SP mengikuti PV selama di MAN), dan (2) Output Tracking pada master saat slave tidak berada di mode CAS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat operator selesai mengendalikan suhu secara manual pada 78 °C dengan bukaan katup 42%, perpindahan ke AUTO langsung mengambil 78 °C sebagai setpoint dan 42% sebagai keluaran awal—katup tidak bergerak satu milimeter pun. Latihan: jelaskan risiko bila opsi Setpoint Tracking dimatikan saat operator mengalihkan tangki ke AUTO.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual implementasi blok standar lintas vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dengan Bab 4.C dan 7.C; lihat [S4] Bab 3 dan [S10] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan fitur bumpless transfer sehingga setiap kali teknisi menyerahkan loop kembali ke AUTO, katup mendadak membanting ke nilai setpoint usang minggu lalu.</p>
  </details>

  <details>
  <summary><h3>D. Alarm manajemen dasar dan mode pemulihan aman (failback/shedding)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun perilaku otomatis blok kendali saat pemancar berstatus gagal atau tautan komunikasi terputus.</p>

  <h4>Poin bahasan</h4>
  <p>Status kualitas sinyal BAD/UNCERTAIN; perilaku fallback otomatis CAS→AUTO lokal atau AUTO→MAN; pencegahan banjir alarm (alarm flooding) selama gangguan besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode shedding (turun bertingkat secara aman): CAS → AUTO → MAN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang setiap loop majemuk agar mampu turun tingkat secara teratur ketika sensor sekunder atau gangguan gagal: bila sensor feedforward gagal, matikan u_ff sambil biarkan feedback tetap AUTO; bila sensor PV utama gagal, alihkan PID ke MAN tahan posisi terakhir yang aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kaskade suhu–aliran, jika pemancar suhu utama (TT-101) gagal terbaca BAD, master TC-101 otomatis turun ke MAN dan melepas slave FC-101 ke mode AUTO lokal pada setpoint aliran aman terakhir. Latihan: tentukan tindakan shedding untuk loop rasio jika pemancar wild stream F_A gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perancangan sistem alarm menyeluruh berstandar ISA-18.2.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip keandalan operasi di [S5] Bab 4 dan [S10] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengendali tetap memaksa mengejar nilai 0% palsu saat kabel pemancar putus sehingga katup terbuka penuh secara berbahaya.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus terpadu: perancangan penuh unit penukar panas uap industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan seluruh konsep buku—model FOPDT, kaskade, feedforward dinamis, override, ISA-5.1-2024, dan SIMC—pada satu unit nyata.</p>

  <h4>Poin bahasan</h4>
  <p>Spesifikasi unit pemanas fluida proses; identifikasi G_p dan G_d; pemasangan kaskade TC-101 → PC-101 (tekanan uap) plus feedforward suhu umpan TT-102; penambahan override batas tekanan maksimum; tabel tuning akhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tag terpadu: TT-101/TC-101, PT-101/PC-101, TT-102/TY-102, PV-101 (ATO).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti urutan rekayasa 6 langkah dari awal buku: (1) tetapkan tujuan mutu dan batas aman, (2) gambar diagram blok kaskade + FF + override, (3) verifikasi nomor tag ANSI/ISA-5.1-2024, (4) lakukan loop check 5 titik, (5) tala slave lalu master dengan SIMC, (6) validasi uji gangguan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada unit penukar panas acuan buku (K_p = 2,4 °C/%, τ_p = 48,0 s, θ_p = 12,0 s; K_d = 1,6 °C/°C, τ_d = 36,0 s, θ_d = 18,0 s), kaskade PC-101 memangkas gangguan header uap, blok FF dinamis G_ff = −0,6667·(48s+1)/(36s+1)·e^(−6s) menahan ayunan suhu umpan, dan master TC-101 ditala SIMC (K_c = 0,8333 %/°C, T_i = 48,00 s) menghasilkan kendali kokoh dan halus. Latihan: tambahkan blok LSS untuk membatasi suhu kulit pipa agar tidak melampaui 180 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh parameter bersifat ilustratif terpadu untuk memperjelas hubungan antar bab.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis menyeluruh dari Bab 1–17 serta [S1], [S2], [S4], [S5], dan [S8].</p>

  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan seluruh lapisan kaskade, feedforward, dan override secara serentak pada hari pertama tanpa menguji dan menala satu per satu dari lapisan terdalam.</p>
  </details>

  <details>
  <summary><h3>F. Peta jalan pengembangan lanjut dan daftar periksa kesiapan produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup buku dengan ringkasan kesiapan operasional dan arah belajar lanjutan bagi insinyur kendali proses.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar periksa 10-poin serah terima loop regulatori; kapan melangkah ke MPC (Model Predictive Control), kontrol ruang keadaan (Buku 75), atau manajemen aset loop lanjutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar kesiapan produksi loop (Loop Operational Readiness).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menutup proyek peningkatan kendali, pastikan seluruh sepuluh kriteria terpenuhi: P&ID As-Built cocok, loop check selesai, fail-safe teruji, anti-windup dan tracking aktif, parameter SIMC terdokumentasi, uji gangguan lulus, operator terlatih, serta tidak ada stiction aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim teknik pabrik yang menggunakan daftar periksa 10-poin pada akhir proyek mampu menjaga %Auto di atas 92% selama satu tahun pertama operasi tanpa keluhan hunting berarti. Latihan: identifikasi dua loop di tempat kerja Anda yang paling mendesak ditingkatkan ke kaskade atau feedforward.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi penutup buku; tidak masuk ke penurunan teori MPC ataupun ruang keadaan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 1.F serta membuka jalan ke Buku 75 (Ruang Keadaan) dan literatur lanjutan [S6] serta [S1].</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pekerjaan selesai tepat setelah grafik simulasi terlihat baik tanpa mengawal pelatihan operator dan pemeliharaan jangka panjang.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>

<ol>
<li>[S1] Seborg, D. E., Edgar, T. F., Mellichamp, D. A., &amp; Doyle, F. J., III. (2016). <em>Process Dynamics and Control</em> (4th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-28591-5.</li>
<li>[S2] Smith, C. A., &amp; Corripio, A. B. (2005). <em>Principles and Practices of Automatic Process Control</em> (3rd ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-0-471-43190-9.</li>
<li>[S3] Shinskey, F. G. (1996). <em>Process Control Systems: Application, Design, and Tuning</em> (4th ed.). New York: McGraw-Hill. ISBN 978-0-07-057101-3.</li>
<li>[S4] Åström, K. J., &amp; Hägglund, T. (2006). <em>Advanced PID Control</em>. Research Triangle Park, NC: ISA – The Instrumentation, Systems, and Automation Society. ISBN 978-1-55617-942-6.</li>
<li>[S5] Love, J. (2007). <em>Process Automation Handbook: A Guide to Theory and Practice</em>. London: Springer-Verlag. ISBN 978-1-84628-281-2.</li>
<li>[S6] Skogestad, S., &amp; Postlethwaite, I. (2005). <em>Multivariable Feedback Control: Analysis and Design</em> (2nd ed.). Chichester: John Wiley &amp; Sons. ISBN 978-0-470-01168-3.</li>
<li>[S7] Skogestad, S. (2003). Simple analytic rules for model reduction and PID controller tuning. <em>Journal of Process Control</em>, 13(4), 291–309. DOI: 10.1016/S0959-1524(02)00062-8.</li>
<li>[S8] International Society of Automation. (2024). <em>ANSI/ISA-5.1-2024: Instrumentation and Control Symbols and Identification</em>. Research Triangle Park, NC: ISA. ISBN 978-1-64331-250-7.</li>
<li>[S9] Choudhury, M. A. A. S., Thornhill, N. F., &amp; Shah, S. L. (2005). Modelling valve stiction. <em>Control Engineering Practice</em>, 13(5), 641–658. DOI: 10.1016/j.conengprac.2004.05.005.</li>
<li>[S10] Lipták, B. G. (Ed.). (2006). <em>Instrument Engineers' Handbook, Vol. 2: Process Control and Optimization</em> (4th ed.). Boca Raton, FL: CRC Press. ISBN 978-0-8493-1081-2.</li>
</ol>
