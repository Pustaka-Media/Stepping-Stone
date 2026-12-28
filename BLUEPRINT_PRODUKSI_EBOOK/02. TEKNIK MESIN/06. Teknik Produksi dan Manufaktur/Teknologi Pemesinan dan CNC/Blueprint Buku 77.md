<h1>Pemesinan Berkecepatan Tinggi: Teknik Modern dan Produktivitas</h1>
<h2>Daftar Bab Buku 77</h2>
<p><strong>Bidang:</strong> 02. TEKNIK MESIN &nbsp;|&nbsp; <strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur &nbsp;|&nbsp; <strong>Rumpun:</strong> Teknologi Pemesinan dan CNC &nbsp;|&nbsp; <strong>Identitas:</strong> Blueprint Buku 77.md</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas pemesinan berkecepatan tinggi (HSM/HSC), arsitektur spindel dan penggerak sumbu cepat, antarmuka toolholder DIN 69893 HSK, keseimbangan rotor ISO 21940-11 (G2.5), dinamika chatter dan diagram Stability Lobe (Altintas), milling trokoidal dan slicing, CAM adaptif/NURBS/look-ahead, HFM dan plunge milling, pendinginan kering/MQL/kriogenik, aplikasi material aluminium/baja keras/dinding tipis/ISO S, 5-sumbu simultan, mikro-milling, integritas permukaan, otomasi, K3, dan ekonomi produksi. Umur pahat Taylor dibahas di <em>Blueprint Buku 75.md</em> dan metalurgi material alat potong ISO 513 dibahas di <em>Blueprint Buku 76.md</em>.</p>
<p><strong>Sumber Utama:</strong> [S-1] sampai [S-6] tercantum lengkap pada bagian Daftar Pustaka dan Sumber Primer di akhir dokumen.</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Pemesinan Berkecepatan Tinggi (HSM/HSC)</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membedakan definisi historis Salomon dengan praktik industri HSM/HSC modern pada berbagai kelompok material ISO.</p>
  <details>
  <summary><h3>A. Asal-usul kurva Salomon dan zona pemotongan berkecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menelaah hipotesis historis penurunan gaya/temperatur terhadap realitas termal modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep asli kurva Salomon dan membedakannya dari karakteristik temperatur aktual pada pemotongan logam modern [S-1].</p>
  <h4>Poin bahasan</h4><p>Paten Carl Salomon (1931); pergeseran dari rezim konvensional ke transisi dan HSM; perbandingan klaim penurunan suhu terhadap uji empiris pada aluminium, baja, dan titanium [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>v<sub>c</sub></em>: kecepatan potong (m/menit); <em>T<sub>c</sub></em>: temperatur antarmuka pahat-geram (°C); rezim HSM: kecepatan potong jauh di atas nilai konvensional sesuai material [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi rezim HSM berdasarkan material: aluminium (500–3.000 m/menit), baja karbon (250–600 m/menit), paduan titanium (60–150 m/menit) [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan <em>v<sub>c</sub></em> konvensional Al 6061 (200 m/menit) vs HSM (1.500 m/menit) untuk pahat karbida; hitung kenaikan RPM pada diameter 16 mm (3.979 vs 29.842 rpm). Latihan: tentukan apakah <em>v<sub>c</sub></em> = 180 m/menit pada Ti-6Al-4V tergolong HSM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derivasi rumus umur pahat Taylor (lihat Blueprint Buku 75.md) atau pemilihan grade karbida rinci (lihat Blueprint Buku 76.md).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: parameter dasar <em>v<sub>c</sub></em>, <em>f<sub>z</sub></em>, <em>a<sub>p</sub></em>, <em>a<sub>e</sub></em>. Melanjutkan ke Subbab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva Salomon menjamin suhu selalu turun drastis di semua logam; pada baja dan paduan nikel, suhu tetap naik mendekati batas pelunakan.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan HSM, HSC, HPC, dan HFM di lingkungan produksi</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan strategi pemesinan modern menurut tujuan laju pelepasan material dan kehalusan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fokus teknis HSM (High-Speed Machining), HSC (High-Speed Cutting), HPC (High-Performance Cutting), dan HFM (High-Feed Milling) [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Matriks parameter <em>v<sub>c</sub></em>, <em>a<sub>p</sub></em>, <em>a<sub>e</sub></em>, dan <em>f<sub>z</sub></em>; aplikasi roughing vs finishing; implikasi pada daya spindel dan kekakuan mesin [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>HSC: fokus <em>v<sub>c</sub></em> tinggi, <em>a<sub>e</sub></em> dan <em>a<sub>p</sub></em> kecil; HPC: fokus MRR maksimum dengan <em>a<sub>p</sub></em> dan <em>a<sub>e</sub></em> besar; HFM: <em>a<sub>p</sub></em> dangkal dengan <em>f<sub>z</sub></em> sangat tinggi [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p><em>Q</em> = (<em>a<sub>p</sub></em> × <em>a<sub>e</sub></em> × <em>v<sub>f</sub></em>) / 1.000 (cm³/menit). Pilih strategi menurut target: MRR tinggi (HPC/HFM) atau ketelitian geometri dan beban termal rendah (HSC) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan <em>Q</em> pada roughing baja P20 antara HSC (<em>a<sub>p</sub></em>=1, <em>a<sub>e</sub></em>=2, <em>v<sub>f</sub></em>=8.000 → 16 cm³/menit) dan HFM (<em>a<sub>p</sub></em>=1,2, <em>a<sub>e</sub></em>=25, <em>v<sub>f</sub></em>=4.500 → 135 cm³/menit). Latihan: pilih strategi untuk finishing rongga cetakan tipis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman CAM multi-sumbu spesifik.</p>
  <h4>Keterkaitan</h4><p>Mengacu Subbab 1.A; berlanjut ke Subbab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan HSM dengan kecepatan spindel maksimum semata tanpa menyesuaikan strategi kedalaman potong dan pemakanan.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik pembentukan geram pada kecepatan potong tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis transisi dari geram kontinu menuju geram tersegmen (saw-tooth) akibat pelunakan termal lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mekanisme pita geser adiabatik dan efeknya pada gaya potong serta pengangkutan panas geram [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Deformasi geser berkecepatan tinggi; geram kontinu vs tersegmen (saw-tooth); proporsi panas terbawa geram pada rezim HSM [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>γ̇</em>: laju regangan geser (s⁻¹); geram tersegmen: geram dengan puncak dan lembah akibat ketidakstabilan termoplastik lokal [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati fraksi panas geram: pada pemesinan konvensional ~60–75% terbawa geram, pada HSM dapat meningkat hingga 80–90% tergantung konduktivitas termal material [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: analisis perubahan warna geram baja karbon menjadi biru-ungu saat <em>v<sub>c</sub></em> naik dari 180 ke 420 m/menit sebagai indikasi energi panas terbawa geram. Latihan: jelaskan mengapa Ti-6Al-4V cepat membentuk geram tersegmen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elemen hingga (FEM) Johnson-Cook secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 1.A; mendasari kebutuhan pelumasan dan kontrol panas Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menilai pemesinan berhasil hanya dari tidak adanya asap tanpa mengevaluasi warna dan morfologi geram.</p>
  </details>
  <details>
  <summary><h3>D. Keuntungan produktivitas, kualitas permukaan, dan akurasi termal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung manfaat terukur HSM pada waktu siklus, kekasaran permukaan, dan distorsi benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan siklus produksi, pengurangan gaya potong radial, serta penurunan waktu pemolesan manual (polishing) [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Penurunan gaya potong akibat tebal geram kecil; penurunan kekasaran <em>R<sub>a</sub></em>; pengurangan distorsi dinding tipis; pengurangan waktu proses sekunder [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>a</sub></em>: kekasaran rata-rata aritmetis (µm); <em>t<sub>c</sub></em>: waktu siklus pemotongan (menit); <em>F<sub>r</sub></em>: gaya radial (N) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi penghematan waktu siklus: Δ<em>t</em> = <em>t</em><sub>konv</sub> − <em>t</em><sub>HSM</sub> − <em>t</em><sub>polish_hemat</sub>; verifikasi terhadap biaya depresiasi spindel berkecepatan tinggi [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rongga cetakan baja H13 membutuhkan 6 jam konvensional + 4 jam poles manual; dengan HSC menjadi 3,5 jam + 0,5 jam poles (hemat 6 jam total). Latihan: hitung rasio penghematan waktu pada produksi batch 10 unit.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan biaya unit lengkap dan analisis BEP mesin dibahas khusus pada Bab 20.</p>
  <h4>Keterkaitan</h4><p>Merangkum motivasi ekonomi Bab 1; berlanjut ke Subbab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan waktu potong kasar tanpa memperhitungkan eliminasi jam kerja pemolesan manual.</p>
  </details>
  <details>
  <summary><h3>E. Batas kelayakan dan risiko penerapan HSM di lantai pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kondisi di mana HSM tidak menguntungkan atau justru membahayakan spindel dan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas teknis seperti daya spindel, dinamika kontroler CNC, dan kekakuan penjepitan benda kerja [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Kesesuaian mesin lama vs mesin khusus HSM; bahaya gaya sentrifugal; ketidakmampuan kontroler membaca blok G-code kecil; evaluasi batch kecil [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>n<sub>max</sub></em>: kecepatan spindel maksimum (rpm); <em>t<sub>blok</sub></em>: waktu pemrosesan blok NC (ms/blok) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kelayakan dasar: <em>v<sub>f</sub></em> yang dibutuhkan tidak boleh melebihi kapasitas <em>look-ahead</em> kontroler (panjang segmen dibagi waktu proses blok) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan kontur bersegmen 0,2 mm pada <em>v<sub>f</sub></em> = 6.000 mm/menit (100 mm/s) menuntut 500 blok/detik (≤2 ms/blok). Latihan: tentukan apakah kontroler berwaktu 8 ms/blok mampu mengeksekusi lintasan tersebut tanpa tersendat.</p>
  <h4>Batas Cakupan</h4><p>Detail optimasi NC dan look-ahead dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 1; mengantar ke persyaratan mesin perkakas di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasang pahat HSC pada mesin milling tua berdaya kecil tanpa memeriksa batas rpm bantalan dan waktu pemrosesan blok NC.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Arsitektur Mesin Perkakas dan Spindel Berkecepatan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen kritis mesin HSM: spindel berpendingin aktif, motor linear, struktur peredam getaran, dan manajemen termal.</p>
  <details>
  <summary><h3>A. Desain spindel motor terintegrasi (built-in motorized spindle)</h3></summary>
  <p><strong>Catatan:</strong> Membahas konstruksi spindel langsung tanpa sabuk atau roda gigi untuk mengurangi getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik spindel belt-driven, gear-driven, dan built-in motor spindle untuk aplikasi di atas 12.000 rpm [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Keunggulan keseimbangan dinamik built-in motor; rentang torsi vs daya puncak; pendinginan stator oli/glikol; ekspansi termal aksial poros [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>P</em>: daya spindel (kW); <em>T</em>: torsi (N·m); <em>n</em>: putaran spindel (rpm) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p><em>T</em> = (9.549 × <em>P</em>) / <em>n</em> (N·m). Pada daya tetap, menaikkan putaran 2× memangkas torsi tersedia sebesar 50% [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spindel 22 kW pada 15.000 rpm hanya memberi torsi <em>T</em> = 14,0 N·m, dibanding 70,0 N·m pada 3.000 rpm. Latihan: hitung torsi tersedia spindel 18 kW pada 24.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian inverter frekuensi variabel (VFD) listrik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1; menjadi prasyarat sistem pencekaman Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan torsi roughing berat dari spindel HSC berputar 24.000 rpm yang sebenarnya dirancang untuk gaya potong kecil.</p>
  </details>
  <details>
  <summary><h3>B. Bantalan hibrida keramik (Si3N4) dan pelumasan udara-oli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemilihan bantalan rol sudut kontak untuk kecepatan ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis keunggulan bola silikon nitrida (Si<sub>3</sub>N<sub>4</sub>) dan sistem pelumasan air-oil mist pada nilai <em>d<sub>m</sub>·n</em> tinggi [S-2].</p>
  <h4>Poin bahasan</h4><p>Massa jenis rendah bola keramik untuk menekan gaya sentrifugal; kekakuan kontak; faktor kecepatan <em>d<sub>m</sub>·n</em>; pencegahan keausan prematur [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>d<sub>m</sub></em>: diameter rata-rata bantalan (mm); <em>d<sub>m</sub>·n</em>: indeks kecepatan bantalan (mm·rpm) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas operasi khas: bantalan baja konvensional dengan gemuk (~0,5–0,8×10⁶ mm·rpm) vs hibrida keramik pelumasan udara-oli (1,5–2,5×10⁶ mm·rpm) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan <em>d<sub>m</sub></em> = 70 mm pada 24.000 rpm menghasilkan <em>d<sub>m</sub>·n</em> = 1,68×10⁶ mm·rpm sehingga mewajibkan hibrida keramik dan udara-oli. Latihan: hitung <em>d<sub>m</sub>·n</em> untuk <em>d<sub>m</sub></em> = 55 mm pada 30.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan umur lelah L10h bantalan secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 2.A; mendasari kontrol termal Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan siklus pemanasan (warm-up) terlalu singkat setelah mesin berhenti semalaman sehingga preload bantalan tidak stabil.</p>
  </details>
  <details>
  <summary><h3>C. Sistem penggerak sumbu: ballscrew kecepatan tinggi vs motor linear</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akselerasi, backlash, dan kecepatan gerak meja pada sumbu X-Y-Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kinerja ballscrew berpendingin inti versus motor linear untuk percepatan 0,8–2,0 g [S-1].</p>
  <h4>Poin bahasan</h4><p>Kecepatan kritis putaran ballscrew; inersia gerak; akselerasi maksimum; panas gesek mur; ketahanan motor linear terhadap gaya tarik magnetik [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>a</em>: akselerasi sumbu (m/s² atau g, 1 g ≈ 9,81 m/s²); <em>v<sub>rapid</sub></em>: kecepatan gerak cepat (m/menit) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak akselerasi minimum: <em>s</em> = <em>v</em>² / (2<em>a</em>). Dengan <em>v</em> = 10 m/menit (0,167 m/s) dan <em>a</em> = 1 g (9,81 m/s²), <em>s</em> = 1,42 mm [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung jarak yang dibutuhkan untuk mencapai <em>v<sub>f</sub></em> = 20 m/menit (0,333 m/s) pada mesin <em>a</em> = 0,5 g (4,91 m/s²) → <em>s</em> = 11,3 mm. Latihan: bandingkan waktu tempuh langkah 50 mm antara 0,5 g dan 1,5 g.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma servo PID motor linear.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 1.E (kinerja blok pendek); berlanjut ke Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Membeli mesin dengan <em>v<sub>rapid</sub></em> sangat tinggi tetapi akselerasi rendah sehingga pada rongga sempit kecepatan puncak tidak pernah tercapai.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi pertumbuhan termal dan stabilitas rangka mesin</h3></summary>
  <p><strong>Catatan:</strong> Menangani pergeseran titik nol sumbu Z akibat pemanasan spindel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur warm-up spindel dan membaca spesifikasi kompensasi termal otomatis pada rangka besi cor vs beton polimer [S-2].</p>
  <h4>Poin bahasan</h4><p>Koefisien ekspansi termal baja/besi cor; pergeseran aksial Z (10–40 µm tanpa kompensasi); material peredam getaran mineral casting (epoxy granite) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Δ<em>L</em> = <em>α</em> × <em>L</em> × Δ<em>T</em>: perubahan panjang poros (m) akibat kenaikan suhu Δ<em>T</em> (°C) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pergeseran spindel baja panjang efektif <em>L</em> = 300 mm (<em>α</em> = 12×10⁻⁶ /°C) pada Δ<em>T</em> = 10 °C: Δ<em>L</em> = 36 µm [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih Δ<em>L</em> = 36 µm menghasilkan langkah undakan terlihat jelas pada sambungan permukaan cetakan presisi. Latihan: rancang siklus warm-up bertahap 15 menit dari 3.000 rpm ke rpm kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi laser interferometer sumbu geometris penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain mekanik Bab 2 ke keandalan pencekaman Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengukur datum Z saat spindel masih dingin lalu langsung menjalankan finishing presisi setelah spindel panas.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran kekakuan statis dan dinamis struktur mesin HSM</h3></summary>
  <p><strong>Catatan:</strong> Memahami indeks kekakuan rangka dan rasio redaman terhadap akurasi kontur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan kurva kepatuhan (compliance) dan nilai kekakuan ujung pahat sebagai syarat awal pencegahan chatter [S-5].</p>
  <h4>Poin bahasan</h4><p>Definisi kekakuan statis <em>k</em> (N/µm); frekuensi pribadi rangka vs spindel; rasio redaman <em>ζ</em>; titik lemah sambungan kolom-meja [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>k</em> = <em>F</em> / <em>δ</em> (N/µm); <em>ζ</em>: rasio redaman tanpa dimensi [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Defleksi statis pahat: <em>δ</em> = <em>F</em> / <em>k</em>. Jika gaya radial 200 N dan kekakuan total 20 N/µm, maka defleksi 10 µm [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin gantry kecil dengan <em>k</em> = 40 N/µm terdefleksi 5 µm pada gaya 200 N vs mesin C-frame ringan <em>k</em> = 10 N/µm (20 µm). Latihan: tentukan batas gaya radial bila toleransi dinding ±8 µm.</p>
  <h4>Batas Cakupan</h4><p>Analisis diagram stability lobe lengkap dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 2; menjadi fondasi analisis dinamika toolholder Bab 3 dan chatter Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap berat mesin saja menjamin bebas getaran tanpa memeriksa titik lemah di antarmuka spindel-pemegang pahat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Antarmuka Spindel, Toolholder HSK, dan Keseimbangan Rotor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan pemegang pahat DIN 69893 HSK, shrink-fit/hidrolik, serta kalkulasi ketidakseimbangan sisa ISO 21940-11 (G2.5).</p>
  <details>
  <summary><h3>A. Konstruksi tirus berongga DIN 69893 (HSK) vs steep taper (BT/CAT)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan kontak ganda muka-dan-tirus HSK pada putaran ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kekakuan radial dan stabilitas aksial HSK-A/E/F terhadap BT40/CAT40 saat gaya sentrifugal membesarkan rongga spindel [S-6].</p>
  <h4>Poin bahasan</h4><p>Efek pelebaran tirus sentrifugal (bellmouthing) pada steep taper; kontak ganda (tirus 1:10 + muka flensa) HSK; perbedaan Form A, B, C, E, dan F DIN 69893 [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>HSK (<em>Hohlschaftkegel</em>): pemegang tirus berongga 1:10 dengan kontak flensa serentak; Form E dan F bersifat simetris tanpa alur penggerak untuk rpm ekstrem [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kesesuaian antarmuka: BT40 standar ≤10.000 rpm; BT40 dual-contact hingga ~15.000–20.000 rpm; HSK-A63 hingga ~25.000 rpm; HSK-E40/E32 untuk 30.000–45.000 rpm [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengapa HSK-E40 tanpa alur penggerak lebih seimbang dan simetris dibandingkan HSK-A63 pada spindel 36.000 rpm cetakan mikro. Latihan: pilih varian DIN 69893 untuk penggantian pahat otomatis pada 28.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pemegang pahat bubut (VDI/CAPTO).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2; mendasari kalkulasi keseimbangan Subbab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebersihan bidang muka flensa HSK sehingga serbuk kecil merusak kontak ganda dan memicu run-out tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Sistem pencekaman pahat: shrink-fit, chuck hidrolik, dan collet presisi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan run-out radial (TIR), torsi cengkam, dan kemampuan redaman tiap pemegang pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sistem pencekaman optimal berdasarkan tuntutan TIR ≤ 3 µm, torsi potong, dan akses rongga sempit [S-4].</p>
  <h4>Poin bahasan</h4><p>Shrink-fit induksi (profil ramping, kekakuan tinggi); chuck hidrolik (redaman getaran baik); collet ER presisi (fleksibel namun risiko eksentrisitas mur) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>TIR (<em>Total Indicator Reading</em>): deviasi total run-out radial (µm) diukur pada jarak 3×<em>D</em> atau 4×<em>D</em> dari ujung pencekam [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan umur pahat terhadap run-out: setiap kenaikan TIR sebesar 10 µm dapat memangkas umur pahat endmill solid karbida hingga 40–50% akibat beban tidak merata antar gigi [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan profil luar shrink-fit Ø20 mm terhadap chuck ER32 untuk menjangkau kantong cetakan berdinding dalam 4×<em>D</em>. Latihan: tentukan batas maksimum TIR untuk endmill Ø2 mm 4-flute pada <em>f<sub>z</sub></em> = 0,015 mm/gigi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian pemanas induksi shrink-fit.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 3.A; memengaruhi ketidakseimbangan perakitan Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tangkai pahat kotor atau berminyak saat pemasangan shrink-fit sehingga selip atau memicu keretakan selongsong.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip keseimbangan statis vs dinamis dua bidang pada rakitan pahat</h3></summary>
  <p><strong>Catatan:</strong> Memahami sumber eksentrisitas massa pada lima komponen rakitan pemegang pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kontribusi ketidakseimbangan dari tirus, flensa, pull stud, collet/mur, serta alur pahat itu sendiri [S-4].</p>
  <h4>Poin bahasan</h4><p>Ketidakseimbangan statis (1 bidang) vs dinamis/kopel (2 bidang) pada rasio panjang <em>L/D</em> besar; peran baut pengimbang dan cincin balancing [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>U</em> = <em>m<sub>u</sub></em> × <em>r</em> (g·mm): besarnya ketidakseimbangan; <em>L/D</em>: rasio panjang proyeksi terhadap diameter [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika rasio proyeksi pemegang pendek (<em>L</em>/<em>D</em> kurang dari 0,5), balancing 1 bidang memadai; untuk proyeksi panjang (HSM), wajib balancing 2 bidang dinamis [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: massa 0,2 g di radius 30 mm pada mur ER menimbulkan <em>U</em> = 6,0 g·mm yang membesar menjadi gaya sentrifugal tinggi pada 20.000 rpm. Latihan: identifikasi tiga komponen yang paling sering memicu selisih saat bongkar-pasang ulang.</p>
  <h4>Batas Cakupan</h4><p>Standar getaran rumah bantalan ISO 20816 tidak dibahas rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan numerik ISO 21940-11 Subbab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menyeimbangkan toolholder kosong tanpa memasang pull stud, collet, mur, dan pahat aktual yang akan berputar bersama.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan ketidakseimbangan sisa yang diizinkan (ISO 21940-11 G2.5)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung <em>U<sub>per</sub></em> dan eksentrisitas spesifik <em>e<sub>per</sub></em> sebagai pengganti ISO 1940-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung toleransi ketidakseimbangan sisa yang diizinkan <em>U<sub>per</sub></em> dalam g·mm dan gaya sentrifugal <em>F<sub>c</sub></em> pada kecepatan kerja aktual [S-4].</p>
  <h4>Poin bahasan</h4><p>Transisi ISO 1940-1:2003 ke ISO 21940-11:2016; pengertian grade G (mm/s); pengaruh massa rakitan dan kuadrat kecepatan putar terhadap gaya bantalan [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>G</em>: kelas kualitas keseimbangan (mm/s); <em>m</em>: massa rakitan rotor (kg); <em>n</em>: kecepatan layanan maksimum (rpm); <em>e<sub>per</sub></em>: eksentrisitas spesifik (µm = g·mm/kg) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p><em>U<sub>per</sub></em> = (9.549 × <em>G</em> × <em>m</em>) / <em>n</em> (g·mm); <em>e<sub>per</sub></em> = (9.549 × <em>G</em>) / <em>n</em> (µm); gaya sentrifugal <em>F</em> = <em>U<sub>per</sub></em> × <em>ω</em>² / 10⁶ (N), dengan <em>ω</em> = 2<em>πn</em>/60 [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rakitan <em>m</em> = 1,2 kg, grade G2.5 pada <em>n</em> = 20.000 rpm menghasilkan <em>e<sub>per</sub></em> = 1,19 µm dan <em>U<sub>per</sub></em> = 1,43 g·mm; pada <em>ω</em> = 2.094 rad/s gaya sisa 6,3 N. Latihan: hitung ulang <em>U<sub>per</sub></em> jika rakitan yang sama diputar pada 30.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Pembagian toleransi ke bidang A/B dan kesalahan alat ukur Δ<em>U</em> (ISO 21940-14) diuraikan ringkas di Subbab 3.E.</p>
  <h4>Keterkaitan</h4><p>Mengacu Subbab 3.C; krusial sebelum eksekusi spindel di atas 12.000 rpm.</p>
  <h4>Kesalahan umum</h4><p>Membaca label 'G2.5' pada katalog pemasok tanpa mencantumkan kecepatan putar acuan (rpm) dan massa rakitan aktual.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi dua bidang koreksi dan ketidakpastian pengukuran (ΔU)</h3></summary>
  <p><strong>Catatan:</strong> Membagi batas ketidakseimbangan ke bidang koreksi depan-belakang dan memeriksa kapasitas mesin balancing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pembagian beban toleransi ke dua bidang koreksi dan memastikan galat alat ukur balancing masih dalam batas wajar [S-4].</p>
  <h4>Poin bahasan</h4><p>Distribusi proporsional jarak pusat massa ke bantalan; syarat galat gabungan Δ<em>U</em> (akurasi mandrel, keterulangan balik 180°); pencatatan lembar setup [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>U<sub>per,A</sub></em> = <em>U<sub>per</sub></em> × <em>L<sub>B</sub></em> / <em>L</em>; <em>U<sub>per,B</sub></em> = <em>U<sub>per</sub></em> × <em>L<sub>A</sub></em> / <em>L</em>; Δ<em>U</em>: kesalahan pengukuran sisa (g·mm) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah praktis ISO 21940-11: kesalahan pengukuran di bawah 10% dari <em>U<sub>per</sub></em> dapat diabaikan; bila lebih besar, kurangkan margin keamanan dari toleransi kerja [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rakitan <em>U<sub>per</sub></em> = 2,0 g·mm dengan <em>L<sub>A</sub></em> = 40 mm, <em>L<sub>B</sub></em> = 60 mm, <em>L</em> = 100 mm memberi <em>U<sub>per,A</sub></em> = 1,2 g·mm dan <em>U<sub>per,B</sub></em> = 0,8 g·mm. Latihan: evaluasi apakah mesin balancing dengan Δ<em>U</em> = 0,3 g·mm layak memverifikasi <em>U<sub>per</sub></em> = 1,4 g·mm.</p>
  <h4>Batas Cakupan</h4><p>Prosedur servis mekanik internal mesin balancing tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 3.D; mendukung Subbab 3.F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan toleransi mandrel uji yang telah aus sehingga angka pembacaan tampak hijau namun rakitan asli tetap bergetar.</p>
  </details>
  <details>
  <summary><h3>F. Protokol inspeksi berkala dan manajemen keselamatan toolholder HSM</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist pra-operasi untuk mencegah lepasnya komponen pada kecepatan ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa visual, run-out, keretakan korosi, dan batas rpm terendah dari seluruh komponen rakitan [S-4][S-6].</p>
  <h4>Poin bahasan</h4><p>Tanda bahaya gaya sentrifugal; pemeriksaan goresan/fretting pada tirus; aturan komponen 'rantai terlemah'; penyimpanan di rak khusus berpenutup [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip rantai terlemah: <em>n<sub>izin</sub></em> = min(<em>n<sub>spindel</sub></em>, <em>n<sub>holder</sub></em>, <em>n<sub>collet</sub></em>, <em>n<sub>pahat</sub></em>) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa TIR di ujung pahat setelah perakitan; bila TIR melebihi 5 µm untuk HSC presisi, bongkar, bersihkan tirus dan putar orientasi pahat 180° lalu ukur ulang [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: holder berlabel 30.000 rpm tetapi pahat berdiameter besar berlabel 18.000 rpm membatasi putaran program maksimum pada 18.000 rpm. Latihan: buat tabel inspeksi 5 poin sebelum shift mesin 24.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar desain pintu pelindung polikarbonat ISO 23125 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 3; mengantar ke geometri alat potong HSM di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kecepatan maksimum spindel tanpa memeriksa rating rpm maksimum pabrikan alat potong (cutter).</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Geometri dan Desain Alat Potong Khusus HSM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti fitur geometri khusus pahat solid karbida dan insert indeks untuk menahan beban dinamis kecepatan tinggi.</p>
  <details>
  <summary><h3>A. Pengaruh jumlah alur (flute) dan variabel sudut heliks (variable helix)</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan frekuensi hantaman gigi untuk memutus resonansi harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jumlah flute serta geometri variable pitch/helix untuk menekan getaran chatter dan memaksimalkan pemakanan meja [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Perbandingan 2, 3, 4, 5, hingga 7 flute; sudut heliks 30°–50°; mekanisme gangguan harmonik pada variable pitch dan variable helix [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>z</em>: jumlah gigi potong (flute); <em>λ</em>: sudut heliks (°); <em>f<sub>z</sub></em>: pemakanan per gigi (mm/gigi) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p><em>v<sub>f</sub></em> = <em>n</em> × <em>z</em> × <em>f<sub>z</sub></em> (mm/menit). Pada <em>a<sub>e</sub></em> kecil (≤20% <em>D<sub>c</sub></em>), ruang geram kecil sudah cukup sehingga pahat multi-flute (5–7 flute) dapat menggandakan <em>v<sub>f</sub></em> [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: endmill Ø12 mm 6-flute pada <em>n</em> = 10.000 rpm, <em>f<sub>z</sub></em> = 0,08 mm/gigi memberi <em>v<sub>f</sub></em> = 4.800 mm/menit, dibanding 3.200 mm/menit untuk 4-flute. Latihan: pilih jumlah flute untuk slotting dalam pada aluminium lengket.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan grade substrat dan pelapisan PVD/CVD dibahas di Blueprint Buku 76.md.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3; terhubung ke teori stabilitas chatter Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan endmill 6-flute untuk alur penuh (slotting) aluminium sehingga geram tersumbat dan mematahkan pahat.</p>
  </details>
  <details>
  <summary><h3>B. Penipisan geram radial (radial chip thinning) pada keterlibatan kecil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kompensasi pemakanan agar ketebalan geram aktual <em>h<sub>ex</sub></em> tidak jatuh ke zona rubbing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus kompensasi <em>f<sub>z</sub></em> saat <em>a<sub>e</sub></em> kurang dari 50% diameter pahat agar produktivitas dan umur pahat optimal [S-3].</p>
  <h4>Poin bahasan</h4><p>Beda antara <em>f<sub>z</sub></em> terprogram dengan tebal geram maksimum <em>h<sub>ex</sub></em>; fenomena rubbing dan work hardening jika <em>h<sub>ex</sub></em> terlalu tipis; batas aman kompensasi [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>a<sub>e</sub></em>: kedalaman potong radial (mm); <em>D<sub>c</sub></em>: diameter pahat (mm); <em>h<sub>ex</sub></em>: tebal geram maksimum aktual (mm) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk <em>a<sub>e</sub></em> kurang dari 0,5 <em>D<sub>c</sub></em>: <em>h<sub>ex</sub></em> ≈ <em>f<sub>z</sub></em> × 2√[(<em>a<sub>e</sub></em>/<em>D<sub>c</sub></em>) − (<em>a<sub>e</sub></em>/<em>D<sub>c</sub></em>)²], sehingga <em>f<sub>z</sub></em> = <em>h<sub>ex</sub></em> / (2√[(<em>a<sub>e</sub></em>/<em>D<sub>c</sub></em>) − (<em>a<sub>e</sub></em>/<em>D<sub>c</sub></em>)²]) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>D<sub>c</sub></em> = 10 mm, <em>a<sub>e</sub></em> = 1 mm (10% <em>D<sub>c</sub></em>), target <em>h<sub>ex</sub></em> = 0,06 mm memberi faktor pengali 1/0,6 = 1,67 sehingga <em>f<sub>z</sub></em> = 0,10 mm/gigi [S-3]. Latihan: hitung <em>f<sub>z</sub></em> untuk <em>a<sub>e</sub></em> = 0,5 mm (5% <em>D<sub>c</sub></em>).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup geometri chip thickness bola (ballnose) 3D yang dibahas pada Subbab 4.C.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pemrograman milling trokoidal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan <em>a<sub>e</sub></em> ke 5% <em>D<sub>c</sub></em> tanpa menaikkan <em>f<sub>z</sub></em> sehingga pahat menggosok permukaan dan cepat aus.</p>
  </details>
  <details>
  <summary><h3>C. Diameter efektif (D_eff) pada ballnose dan bullnose cutter 3D</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi putaran spindel untuk pahat ujung bola agar kecepatan potong aktual tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter potong efektif <em>D<sub>eff</sub></em> berdasarkan kedalaman aksial <em>a<sub>p</sub></em> dan kemiringan permukaan [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Zona kecepatan nol di puncak pusat ballnose; strategi kemiringan pahat (lead/tilt angle 10°–15°) pada 5-sumbu; perbandingan ballnose vs bullnose/torus [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>D<sub>eff</sub></em>: diameter potong efektif (mm); <em>R</em>: jari-jari ujung bola (mm); <em>a<sub>p</sub></em>: kedalaman aksial (mm) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada permukaan datar tegak lurus sumbu: <em>D<sub>eff</sub></em> = 2√(<em>a<sub>p</sub></em> × (<em>D<sub>c</sub></em> − <em>a<sub>p</sub></em>)) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ballnose <em>D<sub>c</sub></em> = 10 mm pada finishing <em>a<sub>p</sub></em> = 0,2 mm memiliki <em>D<sub>eff</sub></em> = 2,80 mm (hanya 28% dari nominal), sehingga untuk <em>v<sub>c</sub></em> = 200 m/menit diperlukan <em>n</em> = 22.736 rpm. Latihan: hitung <em>D<sub>eff</sub></em> pada <em>a<sub>p</sub></em> = 0,5 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan lintasan toolpath CAM 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 4.B; terhubung langsung ke strategi finishing cetakan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memprogram RPM ballnose berdasarkan diameter nominal <em>D<sub>c</sub></em> saat <em>a<sub>p</sub></em> sangat dangkal sehingga kecepatan potong aktual terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>D. Pahat pemakanan tinggi (high-feed cutter) dan sudut masuk kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengubah arah dominan gaya potong dari radial menjadi aksial menuju bantalan spindel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis distribusi gaya pada sudut potong utama <em>κ<sub>r</sub></em> = 10°–17° untuk mengurangi defleksi pada overhang panjang [S-3].</p>
  <h4>Poin bahasan</h4><p>Mekanisme pengalihan gaya radial ke aksial; kelebihan pada rasio <em>L/D</em> besar; keterbatasan pada profil dinding tegak lurus 90° [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>κ<sub>r</sub></em>: sudut potong utama (<em>entering angle</em>, °); <em>h<sub>ex</sub></em> ≈ <em>f<sub>z</sub></em> × sin(<em>κ<sub>r</sub></em>) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan <em>κ<sub>r</sub></em> = 15° (sin 15° ≈ 0,259), target <em>h<sub>ex</sub></em> = 0,25 mm memungkinkan <em>f<sub>z</sub></em> = 0,97 mm/gigi [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roughing rongga dalam <em>L/D</em> = 5 menggunakan high-feed cutter Ø32 mm 4-insert pada <em>v<sub>f</sub></em> = 6.000 mm/menit tanpa getaran radial. Latihan: bandingkan <em>f<sub>z</sub></em> untuk <em>κ<sub>r</sub></em> = 45° vs 12° pada target <em>h<sub>ex</sub></em> = 0,2 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas finishing dinding vertikal dengan sudut 90°.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 4.B dan mendasari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai high-feed cutter untuk meratakan sudut dinding 90° tanpa menyiapkan pahat square shoulder sebagai proses lanjut.</p>
  </details>
  <details>
  <summary><h3>E. Alur pemecah geram (chipbreaker) dan rasio kekuatan inti pahat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kekakuan batang pahat ramping terhadap momen lentur pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi rasio diameter inti (core diameter) terhadap kedalaman flute serta peran chip splitter pada pemotongan aksial dalam [S-3].</p>
  <h4>Poin bahasan</h4><p>Kekakuan lentur sebanding <em>d<sub>core</sub></em>⁴; fungsi pemecah geram aksial (knurled/corrugated edge); pilihan neck relief untuk menghindari gesekan tangkai [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>I</em> = π<em>d<sub>core</sub></em>⁴/64 (mm⁴): momen inersia penampang inti pahat [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Peningkatan diameter inti sebesar 10% (misal dari 60% menjadi 66% <em>D<sub>c</sub></em>) meningkatkan kekakuan lentur sebesar (1,10)⁴ ≈ 1,46 (+46%) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pemesinan dinding tinggi <em>a<sub>p</sub></em> = 2×<em>D<sub>c</sub></em> dengan <em>a<sub>e</sub></em> = 0,08×<em>D<sub>c</sub></em>, endmill berinti tebal dan chip splitter mencegah geram melingkar panjang yang tersangkut di rongga. Latihan: hitung kenaikan kekakuan bila <em>d<sub>core</sub></em> naik dari 7,0 mm ke 8,4 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses penggerindaan ulang (regrinding) pahat.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 4; mengantar ke dinamika getaran dan chatter di Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih endmill dengan flute terlalu dalam untuk aplikasi trokoidal ber-<em>a<sub>e</sub></em> kecil sehingga mengorbankan kekakuan pahat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Mekanika Dinamis dan Defleksi Pahat pada Putaran Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan gaya potong periodik, defleksi lentur pahat ramping, dan ketelitian dinding tipis.</p>
  <details>
  <summary><h3>A. Gaya potong periodik dan eksitasi frekuensi lintasan gigi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi tumbukan gigi terhadap frekuensi pribadi struktur pahat-spindel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi eksitasi gigi (tooth passing frequency) serta harmoniknya dalam pemotongan terputus HSM [S-5].</p>
  <h4>Poin bahasan</h4><p>Gaya tangensial, radial, dan aksial; sifat periodik pemotongan milling; frekuensi harmonik ke-<em>k</em>; risiko resonansi saat <em>f<sub>t</sub></em> mendekati <em>f<sub>n</sub></em> [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>f<sub>t</sub></em> = (<em>n</em> × <em>z</em>) / 60 (Hz): frekuensi lintasan gigi; <em>f<sub>n</sub></em>: frekuensi pribadi (Hz) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek resonansi dasar: hindari operasi terus-menerus ketika <em>f<sub>n</sub></em> / <em>f<sub>t</sub></em> bernilai bulat dekat mode lentur utama pahat [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pahat 4-flute berputar pada 18.000 rpm menghasilkan <em>f<sub>t</sub></em> = 1.200 Hz. Jika <em>f<sub>n</sub></em> = 2.400 Hz, terjadi eksitasi harmonik ke-2. Latihan: hitung <em>f<sub>t</sub></em> untuk pahat 5-flute pada 14.400 rpm.</p>
  <h4>Batas Cakupan</h4><p>Teori kestabilan regeneratif (SLD) diuraikan penuh di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4; menjadi prasyarat Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa frekuensi dasar spindel (<em>n</em>/60) tanpa mengalikan jumlah flute <em>z</em>.</p>
  </details>
  <details>
  <summary><h3>B. Model balok kantilever untuk defleksi ujung pahat (tool deflection)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kelenturan elastis pahat panjang untuk menjaga toleransi kelurusan dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung defleksi radial ujung pahat akibat gaya potong radial pada pemotongan aksial dalam [S-1].</p>
  <h4>Poin bahasan</h4><p>Hukum lentur balok kantilever; pengaruh pangkat tiga panjang tonjolan (<em>L</em>³); efek diameter efektif inti karbida (<em>E</em> ≈ 600 GPa) vs HSS (<em>E</em> ≈ 200 GPa) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>δ</em> = (<em>F<sub>r</sub></em> × <em>L</em>³) / (3 × <em>E</em> × <em>I</em>) (mm); <em>E</em>: modulus elastisitas (MPa); <em>I</em>: momen inersia penampang (mm⁴) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena <em>δ</em> ∝ <em>L</em>³/<em>d</em>⁴, menambah overhang 25% meningkatkan defleksi hampir 2× (1,25³ = 1,95×); beralih dari HSS ke karbida memangkas defleksi sekitar 3× [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: endmill karbida <em>d<sub>core</sub></em> = 8 mm (<em>I</em> = 201 mm⁴, <em>E</em> = 600.000 MPa), <em>L</em> = 40 mm, <em>F<sub>r</sub></em> = 150 N mengalami <em>δ</em> = 0,0265 mm (26,5 µm). Latihan: hitung defleksi bila <em>L</em> dipotong menjadi 30 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kelenturan sambungan collet atau bantalan spindel.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 4.E; krusial untuk toleransi dinding tipis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pahat menonjol 10–15 mm lebih panjang dari kedalaman rongga yang sebenarnya dibutuhkan.</p>
  </details>
  <details>
  <summary><h3>C. Dampak kesalahan posisi (step-over & taper) akibat lentur pahat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya bentuk tirus (taper) pada dinding vertikal dan cara mengkompensasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi profil miring dinding vertikal akibat defleksi elastis dan merancang strategi spring pass [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Beda defleksi pada climb milling (mendorong menjauhi dinding) vs conventional milling (menarik ke dalam); efek spring pass (lintasan akhir tanpa tambahan <em>a<sub>e</sub></em>) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>taper</em> = |<em>δ<sub>bawah</sub></em> − <em>δ<sub>atas</sub></em>| (µm); <em>spring pass</em>: lintasan ulang pada koordinat akhir yang sama untuk menghilangkan sisa elastis [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur ketebalan dinding di puncak dan pangkal dengan mikrometer; bila dinding bawah lebih tebal 20 µm akibat defleksi radial, jadwalkan 1 kali spring pass pada <em>v<sub>f</sub></em> finishing [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roughing dinding aluminium tinggi 40 mm meninggalkan kemiringan 0,03 mm yang terpotong habis oleh satu lintasan spring pass ringan. Latihan: jelaskan mengapa arah climb milling lebih aman bagi toleransi dinding tipis.</p>
  <h4>Batas Cakupan</h4><p>Kompensasi geometri CAD miring untuk cetakan kompleks tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 5.B; diterapkan pada strategi dinding tipis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan beberapa kali spring pass berlebihan pada material austenitik (baja tahan karat) sehingga memicu work hardening parah.</p>
  </details>
  <details>
  <summary><h3>D. Energi spesifik pemotongan dan perhitungan daya spindel (Kienzle ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan parameter HSM tidak melampaui daya puncak atau torsi spindel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan daya potong <em>P<sub>c</sub></em> dan efisiensi transmisi mesin <em>η</em> berdasarkan gaya potong spesifik <em>k<sub>c</sub></em> [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Nilai <em>k<sub>c</sub></em> untuk kelompok ISO P, M, K, N, S, H; pengaruh tebal geram tipis terhadap kenaikan <em>k<sub>c</sub></em>; pemeriksaan margin daya 80% [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>P<sub>c</sub></em> = (<em>a<sub>p</sub></em> × <em>a<sub>e</sub></em> × <em>v<sub>f</sub></em> × <em>k<sub>c</sub></em>) / (60 × 10⁶ × <em>η</em>) (kW); <em>k<sub>c</sub></em>: gaya potong spesifik (N/mm²) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya aktual dan bandingkan terhadap daya kontinu spindel (S1) bukan hanya daya puncak sesaat (S6) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: milling aluminium N (<em>k<sub>c</sub></em> = 800 N/mm²), <em>a<sub>p</sub></em> = 15 mm, <em>a<sub>e</sub></em> = 2 mm, <em>v<sub>f</sub></em> = 5.000 mm/menit, <em>η</em> = 0,85 membutuhkan <em>P<sub>c</sub></em> = 2,35 kW. Latihan: hitung <em>P<sub>c</sub></em> untuk baja P (<em>k<sub>c</sub></em> = 2.100 N/mm²) pada parameter sama.</p>
  <h4>Batas Cakupan</h4><p>Penurunan empiris konstanta Kienzle <em>k<sub>c1.1</sub></em> dan eksponen <em>m<sub>c</sub></em> dibahas di Blueprint Buku 75.md.</p>
  <h4>Keterkaitan</h4><p>Mengacu Subbab 2.A; dipakai pada verifikasi siklus HPC/trokoidal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan <em>k<sub>c</sub></em> saat tebal geram turun sangat tipis (efek ukuran / size effect).</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh gaya sentrifugal terhadap kestabilan sudut dan daya motor</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa tegangan tarik dalam tubuh pahat putar dan rugi angin (windage).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi gaya sentrifugal massa sisipan insert dan baut pengunci pada pemegang pahat berdiameter besar di kecepatan ekstrem [S-4].</p>
  <h4>Poin bahasan</h4><p>Tegangan sentrifugal proporsional <em>n</em>²; risiko terlemparnya insert mekanik pada rpm terlalu tinggi; preferensi pahat solid karbida atau desain insert pengunci baji ganda [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>F<sub>sent</sub></em> = <em>m<sub>ins</sub></em> × <em>r</em> × <em>ω</em>² (N), dengan <em>ω</em> = 2<em>πn</em>/60 (rad/s) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kenaikan gaya saat rpm naik 2×: <em>F<sub>sent</sub></em> naik 4× [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insert bermassa 12 g (0,012 kg) pada radius <em>r</em> = 25 mm (0,025 m) pada <em>n</em> = 20.000 rpm (<em>ω</em> = 2.094 rad/s) mengalami gaya tarik keluar 1.315 N. Latihan: hitung gaya sentrifugal pada 30.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain elemen hingga (FEA) celah kantong insert.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 5; melengkapi keamanan toolholder Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan face mill berinsert berdiameter besar di atas batas kecepatan aman yang tertera di bodi cutter.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Teori Chatter, FRF, dan Diagram Stability Lobe (SLD)</h2></summary>
<p><strong>Catatan:</strong> Bab inti dinamika HSM: memanfaatkan sweet spot putaran tinggi bebas chatter dengan analisis FRF dan metode Altintas.</p>
  <details>
  <summary><h3>A. Mekanisme getaran tereksitasi sendiri (regenerative chatter)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan getaran paksa (forced) dari getaran regeneratif yang merusak permukaan dan pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pergeseran fase gelombang permukaan antar gigi berurutan yang memicu pertumbuhan amplitudo getaran [S-5].</p>
  <h4>Poin bahasan</h4><p>Pola gelombang permukaan (surface waviness); modulasi tebal geram dinamis; suara melengking khas chatter; perbedaan terhadap getaran akibat ketidakseimbangan rotor [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>ε</em>: pergeseran fase antara gelombang saat ini dan lintasan gigi sebelumnya (rad); chatter: getaran diri (self-excited) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek diagnostik frekuensi: bila frekuensi puncak spektrum suara/akselerometer sama persis dengan <em>f<sub>t</sub></em> = <em>n·z</em>/60, itu getaran paksa; bila bergeser sedikit di atas frekuensi pribadi <em>f<sub>n</sub></em>, itu chatter [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: endmill 4-flute pada 12.000 rpm (<em>f<sub>t</sub></em> = 800 Hz) memunculkan bunyi nada tinggi di 1.680 Hz yang dekat <em>f<sub>n</sub></em> = 1.620 Hz → chatter regeneratif. Latihan: sebutkan dua gejala visual chatter pada dinding benda kerja.</p>
  <h4>Batas Cakupan</h4><p>Model non-linear gesekan pahat tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 5.A; dasar analisis FRF Subbab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan kecepatan potong secara refleks saat chatter terjadi, padahal menaikkan rpm menuju sweet spot sering kali lebih efektif.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Frequency Response Function (FRF) dengan impact hammer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan uji ketuk (tap testing) untuk memperoleh kekakuan dinamis ujung pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang prosedur pengujian tap testing menggunakan palu impak berinstrumentasi dan akselerometer piezo untuk memperoleh kurva FRF [S-5].</p>
  <h4>Poin bahasan</h4><p>Peralatan palu impak, akselerometer massa rendah, penganalisis FFT; fungsi bagian riil (real) dan imajiner (imaginary) FRF; ekstraksi <em>f<sub>n</sub></em>, <em>k</em>, dan <em>ζ</em> [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>FRF <em>G(ω)</em> = <em>X(ω)</em> / <em>F(ω)</em> (m/N); <em>ω<sub>n</sub></em>: frekuensi pribadi sudut (rad/s); <em>ζ</em>: rasio redaman [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengujian: ketuk ujung pahat di arah X lalu Y (rata-rata 3–5 ketukan), pastikan koherensi sinyal ≥0,95 pada pita frekuensi dominan, lalu ekstrak puncak negatif bagian riil FRF [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil tap testing ujung pahat Ø12 mm memberi <em>f<sub>n</sub></em> = 1.450 Hz, <em>k</em> = 15 N/µm, <em>ζ</em> = 0,035. Latihan: jelaskan mengapa kabel atau massa akselerometer terlalu berat dapat menggeser <em>f<sub>n</sub></em> pahat kecil.</p>
  <h4>Batas Cakupan</h4><p>Analisis modal eksperimental seluruh rangka mesin tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pembuatan diagram SLD di Subbab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji ketuk saat pahat berada jauh dari suhu atau torsi pencekaman kerja aktual.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi dan pembacaan Diagram Stability Lobe (SLD)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan batas kedalaman potong aksial bebas chatter (<em>a<sub>p,lim</sub></em>) terhadap putaran spindel (<em>n</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan zona stabil, zona tidak stabil, dan puncak sweet spot pada diagram Stability Lobe metode Altintas [S-5].</p>
  <h4>Poin bahasan</h4><p>Sumbu horizontal (rpm) vs vertikal (<em>a<sub>p,lim</sub></em>); batas stabilitas kritis tanpa syarat (<em>b<sub>lim,min</sub></em>); orde lobe <em>k</em> = 0, 1, 2; pelebaran lobus di kecepatan tinggi [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>a<sub>p,lim</sub></em>: kedalaman aksial kritis bebas chatter (mm); <em>k</em> = 0, 1, 2, … : nomor indeks lobe stabilitas [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan puncak stabilitas (sweet spot) orde lobe <em>k</em>: <em>n<sub>sweet</sub></em> ≈ (60 × <em>f<sub>c</sub></em>) / (<em>z</em> × (<em>k</em> + 1)) dengan <em>f<sub>c</sub></em> ≈ frekuensi pribadi dominan (Hz) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk <em>f<sub>c</sub></em> = 1.600 Hz dan <em>z</em> = 4 flute, puncak lobe berada di <em>k</em>=0 → 24.000 rpm, <em>k</em>=1 → 12.000 rpm, <em>k</em>=2 → 8.000 rpm [S-5]. Latihan: hitung lokasi <em>k</em>=1 dan <em>k</em>=2 jika <em>f<sub>c</sub></em> = 2.000 Hz dan <em>z</em> = 5.</p>
  <h4>Batas Cakupan</h4><p>Formulasi matriks nilai eigen Fourier orde nol Altintas hanya disajikan secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Mengacu Subbab 6.B; berlanjut ke pemilihan parameter praktis Subbab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan spindel tepat di lembah kurva stabilitas sehingga kedalaman potong yang aman turun drastis.</p>
  </details>
  <details>
  <summary><h3>D. Strategi pergeseran RPM menuju sweet spot di lantai produksi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan penyesuaian kecepatan spindel sederhana tanpa harus memiliki software SLD mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan prosedur penyesuaian putaran spindel berbasis frekuensi bunyi chatter untuk segera kembali ke kondisi stabil [S-5].</p>
  <h4>Poin bahasan</h4><p>Aturan cepat penyesuaian rpm dari frekuensi audio; penyesuaian <em>f<sub>z</sub></em> proporsional agar <em>h<sub>ex</sub></em> konstan; dokumentasi sweet spot ke kartu setup mesin [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>n<sub>baru</sub></em> = (60 × <em>f<sub>chatter</sub></em>) / (<em>z</em> × <em>k<sub>bulat</sub></em>) (rpm), memilih bilangan bulat <em>k<sub>bulat</sub></em> yang menempatkan <em>n<sub>baru</sub></em> dalam batas daya dan rating pahat [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: rekam frekuensi dominan chatter via aplikasi spektrum audio, bagi dengan <em>z</em>, kalikan 60, lalu pilih kelipatan bulat terdekat yang aman bagi kecepatan potong material [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: chatter terukur 1.850 Hz pada pahat 4-flute; 60×1.850/4 = 27.750; untuk <em>k</em>=2 didapat <em>n<sub>baru</sub></em> = 13.875 rpm (vs lembah awal di 11.500 rpm). Latihan: cari dua pilihan <em>n<sub>baru</sub></em> untuk <em>f<sub>chatter</sub></em> = 1.500 Hz, <em>z</em> = 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kontrol aktif spindel berbasis sensor waktu nyata (real-time AVC).</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 6.C; mendukung strategi roughing cepat Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan putaran spindel tanpa memeriksa ulang batas <em>v<sub>c</sub></em> maksimum yang dapat ditoleransi lapisan pahat.</p>
  </details>
  <details>
  <summary><h3>E. Efek kekakuan overhang dan metode peredaman pasif/variabel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cara memperluas zona stabil selain menggeser rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh pemendekan overhang, toolholder peredam (tuned mass damper), dan pahat variable pitch pada pergeseran kurva SLD [S-3][S-5].</p>
  <h4>Poin bahasan</h4><p>Pergeseran <em>f<sub>n</sub></em> ke kanan saat overhang dipendekkan; peningkatan <em>b<sub>lim,min</sub></em> lewat redaman internal; pelemahan modulasi fase lewat jarak gigi tidak seragam [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>b<sub>lim,min</sub></em> ≈ −1 / (2 × <em>K<sub>s</sub></em> × Re[<em>G</em>]<sub>min</sub>): batas kedalaman stabil absolut [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dampak: memendekkan <em>L</em> menaikkan <em>k</em> dan menggeser lobe ke rpm lebih tinggi; menambah redaman <em>ζ</em> mengangkat seluruh lantai batas stabilitas <em>b<sub>lim,min</sub></em> [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beralih dari overhang 60 mm ke 45 mm dan menggunakan endmill variable helix menaikkan kedalaman potong bebas chatter pada baja cetakan dari 2 mm menjadi 6 mm. Latihan: pilih tindakan pertama jika spindel sudah mentok di rpm maksimum.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain internal peredam hidrolik aktif.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 6; menjadi landasan aplikasi praktis trokoidal Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membeli toolholder peredam mahal namun tetap membiarkan baut penjepit meja atau ragum benda kerja kendur.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Milling Trokoidal dan Strategi Slicing Berkecepatan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik engagement radial rendah (ae ≤ 20% Dc) dengan kedalaman aksial besar (ap ≤ 2×Dc) untuk alur dan kantong.</p>
  <details>
  <summary><h3>A. Prinsip fisika arc of engagement konstan dan pengurangan panas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa lintasan melingkar mengungguli slotting lurus konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan gaya radial rendah, keterlibatan satu gigi pada satu waktu, dan waktu pendinginan udara panjang pada milling trokoidal [S-3].</p>
  <h4>Poin bahasan</h4><p>Perbandingan sudut kontak 180° (slotting penuh) vs 25°–60° (trokoidal); efek pendinginan antar gigitan saat pahat keluar potong ~50% waktu; peningkatan <em>a<sub>p</sub></em> [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>a<sub>e</sub></em>: kedalaman radial (mm); <em>a<sub>p</sub></em>: kedalaman aksial (mm); <em>φ<sub>c</sub></em>: sudut busur kontak (°) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang panduan Sandvik Coromant: <em>a<sub>e</sub></em> maks ≤ 0,20 × <em>D<sub>c</sub></em>; <em>a<sub>p</sub></em> hingga 2 × <em>D<sub>c</sub></em>; rasio diameter pahat terhadap lebar alur <em>D<sub>c</sub></em> ≤ 0,70 × <em>W<sub>slot</sub></em>; langkah maju (step-over) <em>w</em> maks ≤ 0,10 × <em>D<sub>c</sub></em> [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuat alur lebar 20 mm kedalaman 24 mm pada baja paduan: gunakan endmill <em>D<sub>c</sub></em> = 12 mm (60% lebar alur), <em>a<sub>p</sub></em> = 24 mm (2×<em>D<sub>c</sub></em>), step-over <em>w</em> = 1,0 mm. Latihan: tentukan batas maksimum <em>D<sub>c</sub></em> untuk alur selebar 16 mm.</p>
  <h4>Batas Cakupan</h4><p>Pemrograman makro G-code manual dibahas ringkas di Subbab 7.D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4 dan Bab 6; menjadi dasar adaptive clearing Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter pahat mendekati 90% lebar alur sehingga ruang keluar geram sempit dan sudut kontak melonjak drastis.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan kecepatan pusat pahat (vf) vs kecepatan tepi potong (vfm)</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi pemakanan saat pahat bergerak di busur dalam dan busur luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbedaan <em>v<sub>f</sub></em> pusat pahat dan <em>v<sub>fm</sub></em> di keliling pahat agar beban gigi tetap stabil [S-3].</p>
  <h4>Poin bahasan</h4><p>Over-feeding pada lintasan cekung (sudut dalam) vs under-feeding pada lintasan cembung; fungsi koreksi otomatis kontroler CNC (<em>center-point vs periphery</em>) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>v<sub>f</sub></em>: pemakanan pusat pahat (mm/menit); <em>v<sub>fm</sub></em>: pemakanan tepi potong aktual (mm/menit); <em>R<sub>path</sub></em>: radius lintasan pusat pahat (mm) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lintasan cekung (dalam): <em>v<sub>f</sub></em> = <em>v<sub>fm</sub></em> × (<em>R<sub>path</sub></em> / (<em>R<sub>path</sub></em> + <em>D<sub>c</sub></em>/2)); atau pada fitur kontur dalam dengan radius benda kerja <em>R<sub>w</sub></em>: <em>v<sub>f</sub></em> = <em>v<sub>fm</sub></em> × (<em>R<sub>w</sub></em> − <em>D<sub>c</sub></em>/2) / <em>R<sub>w</sub></em> [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pahat <em>D<sub>c</sub></em> = 10 mm memotong dinding dalam berjari-jari <em>R<sub>w</sub></em> = 15 mm dengan target <em>v<sub>fm</sub></em> = 3.000 mm/menit: pusat pahat wajib diturunkan menjadi <em>v<sub>f</sub></em> = 3.000 × (15−5)/15 = 2.000 mm/menit [S-3]. Latihan: hitung <em>v<sub>f</sub></em> jika <em>R<sub>w</sub></em> = 8 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interpolasi spline 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 4.B; terhubung ke optimasi pojok Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memprogram <em>v<sub>f</sub></em> seragam pada pusat pahat saat memasuki radius sudut kecil sehingga beban gigi melonjak dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>C. Teknik slicing untuk semi-roughing sudut dan pojok sempit</h3></summary>
  <p><strong>Catatan:</strong> Memecah sisa material tebal di pojok kantong dengan irisan aksial penuh ber-<em>a<sub>e</sub></em> kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode slicing dengan gerakan masuk-keluar melengkung (roll-in/roll-out) pada sudut dalam untuk mencegah lonjakan beban mendadak [S-3].</p>
  <h4>Poin bahasan</h4><p>Penggunaan radius roll-in/roll-out sebesar 50% <em>D<sub>c</sub></em>; urutan gerakan G1 lurus ber-<em>a<sub>e</sub></em> = 0,1×<em>D<sub>c</sub></em>; alternatif plunge milling bila sudut kantong kurang dari 60° [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>radm</em>: radius pemrograman roll-in/out; <em>radw</em>: radius awal benda kerja; <em>α<sub>corner</sub></em>: sudut pojok (°) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus slicing sudut: roll-in (<em>radm</em> = 0,5×<em>D<sub>c</sub></em>) → G1 dengan <em>a<sub>e</sub></em> = 0,1×<em>D<sub>c</sub></em> → roll-out (<em>radm</em> = 0,5×<em>D<sub>c</sub></em>) → gerak cepat ke posisi potong berikut [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: semi-roughing sudut 90° setelah face mill Ø50 mm meninggalkan radius 25 mm menuju radius akhir 8 mm memakai endmill Ø12 mm (<em>a<sub>e</sub></em> = 1,2 mm/irisan). Latihan: tentukan apakah sudut dalam 45° sebaiknya di-slicing atau plunge milling.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas EDM sinker untuk sudut tajam mendekati 0 mm.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 7.A; berlanjut ke perbandingan trokoidal vs adaptif Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memotong sisa material sudut menggunakan lintasan garis lurus menabrak dinding tanpa kurva roll-in.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan efisiensi trokoidal spiral kontinu vs busur balik cepat</h3></summary>
  <p><strong>Catatan:</strong> Memilih tipe jalur trokoidal yang meminimalkan waktu potong kosong (air-cutting).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi efisiensi siklus spiral kontinu (50% waktu keluar potong) dibanding siklus masuk-potong-tarik-cepat pada alur lebar [S-3].</p>
  <h4>Poin bahasan</h4><p>Alur sempit (kurang dari 2×<em>D<sub>c</sub></em>) cocok dengan spiral kontinu; alur lebar dioptimalkan dengan micro-lift dan gerak balik G0/feed tinggi di udara [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>η<sub>cut</sub></em>: rasio waktu potong efektif terhadap total waktu siklus (%) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika lebar alur ≥2×<em>D<sub>c</sub></em>, alihkan ke lintasan satu arah (climb only) dengan mikro-angkat Z (0,1–0,2 mm) dan <em>v<sub>f,return</sub></em> ≥ 3–5×<em>v<sub>f,cut</sub></em> untuk menekan waktu kosong [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada alur 30 mm memakai endmill Ø12 mm, spiral kontinu menghabiskan setengah lintasan di udara; pengaktifan kembali cepat menurunkan waktu siklus sekitar 30%. Latihan: pilih jenis jalur untuk alur lebar 15 mm dengan endmill Ø10 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengkodean manual makro Fanuc variabel #100.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 7.A; berlanjut ke fitur CAM Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai gerak balik G0 tepat menyentuh lantai alur tanpa mikro-angkat Z sehingga menyisakan goresan bekas pahat.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi trokoidal pada titanium, inconel, dan baja keras</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan parameter trokoidal pada material ISO S dan ISO H yang peka panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan parameter awal <em>a<sub>e</sub></em>, <em>a<sub>p</sub></em>, dan <em>f<sub>z</sub></em> trokoidal untuk paduan sulit mesin dengan tetap menjaga ketahanan pahat [S-3].</p>
  <h4>Poin bahasan</h4><p>Kendala konduktivitas termal rendah Ti-6Al-4V dan pengerasan kerja Inconel 718; peran angin kering/MQL/emulsi tekanan tinggi dalam evakuasi geram vertikal [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q</em> = <em>a<sub>p</sub></em> × <em>a<sub>e</sub></em> × <em>v<sub>f</sub></em> / 1.000 (cm³/menit) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameter awal panduan: <em>a<sub>e</sub></em> = 0,06–0,10×<em>D<sub>c</sub></em> untuk ISO S/H (lebih kecil dibanding baja karbon 0,10–0,20×<em>D<sub>c</sub></em>), <em>a<sub>p</sub></em> = 1,5–2×<em>D<sub>c</sub></em>, mulai <em>f<sub>z</sub></em> = 0,06–0,10 mm/gigi lalu naikkan bertahap [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ti-6Al-4V dengan endmill Ø12 mm 5-flute (<em>v<sub>c</sub></em> = 95 m/menit → <em>n</em> = 2.520 rpm), <em>a<sub>e</sub></em> = 0,8 mm, <em>a<sub>p</sub></em> = 20 mm, <em>f<sub>z</sub></em> = 0,08 mm → <em>v<sub>f</sub></em> = 1.008 mm/menit, <em>Q</em> = 16,1 cm³/menit dengan umur pahat stabil. Latihan: sesuaikan <em>a<sub>e</sub></em> bila pahat mengalami bunyi berderit.</p>
  <h4>Batas Cakupan</h4><p>Detail komposisi kimia grade karbida ISO S/H dibahas di Blueprint Buku 76.md.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 7; bersambung ke strategi pemrograman CAM Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan geram panjang terperangkap di dasar alur dalam sehingga terpotong ulang (recutting) dan merusak tepi pahat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Pemrograman CAM Adaptif, NURBS, dan Look-Ahead CNC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan strategi toolpath adaptif di perangkat lunak CAM dengan kinerja pemrosesan blok pada kontroler CNC.</p>
  <details>
  <summary><h3>A. Algoritma dynamic/adaptive clearing berbasis sudut kontak konstan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga beban pemotongan seragam di seluruh geometri kantong tak beraturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi parameter engagement angle, optimal load, dan transition feed pada strategi adaptive clearing di CAM [S-3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan offset paralel biasa (beban melonjak di pojok) vs adaptive clearing (busur kontak dijaga konstan); pengaturan minimal cutting radius dan micro-lift [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>θ<sub>eng</sub></em>: sudut kontak pahat-benda kerja maksimum yang dijaga konstan (°) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan optimal load <em>a<sub>e</sub></em> dari target <em>θ<sub>eng</sub></em> menggunakan <em>a<sub>e</sub></em> = (<em>D<sub>c</sub></em>/2) × (1 − cos(<em>θ<sub>eng</sub></em>)). Pada <em>θ<sub>eng</sub></em> = 45°, <em>a<sub>e</sub></em> ≈ 0,146 × <em>D<sub>c</sub></em> [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk <em>D<sub>c</sub></em> = 12 mm dan target sudut kontak ≤40°, <em>a<sub>e</sub></em> = 6 × (1 − 0,766) = 1,40 mm. Latihan: hitung <em>a<sub>e</sub></em> pada target sudut kontak 30°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan merek perangkat lunak CAM komersial secara promosional.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7; menjadi input bagi post-processor Subbab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan opsi offset biasa untuk rongga dalam dengan kecepatan HSM sehingga pahat patah tepat saat menabrak pojok 90°.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi segmen garis (G1) vs busur (G2/G3) dan kurva NURBS</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kepadatan titik NC yang membuat gerakan mesin tersendat-sendat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih toleransi chordal, arc fitting, atau interpolasi spline/NURBS guna mempertahankan kehalusan kontur pada pemakanan tinggi [S-1].</p>
  <h4>Poin bahasan</h4><p>Ledakan jumlah blok pada G1 bersegmen pendek; pengurangan ukuran file dengan G2/G3; keunggulan kurva NURBS (G05.1/G06.2) untuk kelengkungan kontinu C2 [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>ε<sub>chord</sub></em>: toleransi penyimpangan tali busur (mm); G05.1/AICC: fitur kontrol kontur presisi tinggi pada Fanuc/kontroler sejenis [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan kasar panjang segmen <em>L<sub>s</sub></em> terhadap jari-jari kurva <em>R</em>: <em>L<sub>s</sub></em> ≈ 2√(2<em>Rε<sub>chord</sub></em>). Memperlonggar <em>ε<sub>chord</sub></em> dari 0,001 mm ke 0,01 mm memperpanjang segmen 3,16× [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva <em>R</em> = 10 mm dengan toleransi <em>ε<sub>chord</sub></em> = 0,005 mm memberi segmen <em>L<sub>s</sub></em> ≈ 0,63 mm. Pada <em>v<sub>f</sub></em> = 6.000 mm/menit (100 mm/s), kontroler memproses 159 blok/detik. Latihan: hitung blok/detik bila <em>ε<sub>chord</sub></em> = 0,001 mm.</p>
  <h4>Batas Cakupan</h4><p>Sintaks spesifik kontroler Siemens Sinumerik vs Heidenhain dibahas ringkas sebatas prinsip.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 1.E; mendasari pengaturan smoothing Subbab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menyetel toleransi CAM ke 0,0005 mm untuk roughing sehingga kontroler tersedak (data starvation) dan melambat drastis.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen look-ahead, smoothing, dan pembatas jerk kontroler CNC</h3></summary>
  <p><strong>Catatan:</strong> Menyetel keseimbangan antara kecepatan siklus dan akurasi sudut tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan mode toleransi kontroler (roughing vs finishing) agar akselerasi dan jerk tidak merusak kualitas permukaan [S-1].</p>
  <h4>Poin bahasan</h4><p>Konsep blok look-ahead (100–1.000 blok); jerk (turunan percepatan) sebagai pemicu getaran rangka; kompromi sudut membulat (corner rounding) vs waktu siklus [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>j</em> = d<em>a</em>/d<em>t</em> (m/s³): jerk (hentakan akselerasi); <em>N<sub>LA</sub></em>: kapasitas jumlah blok look-ahead [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 3 profil toleransi jelas: roughing (toleransi longgar 0,05–0,10 mm, kecepatan maksimum), semi-finishing (0,02 mm), dan finishing (0,005–0,010 mm, prioritas akurasi) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengaktifkan mode high-speed smoothing pada cetakan bebas mengurangi waktu finishing 18% sekaligus menghilangkan garis sambungan tersendat (dwell marks). Latihan: kapan corner rounding harus dinonaktifkan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan parameter servo internal pabrik kontroler.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8.B; relevan bagi aplikasi 5-sumbu Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mode sudut tajam (exact stop G61) aktif di seluruh program kontur HSC.</p>
  </details>
  <details>
  <summary><h3>D. Strategi masuk potong aman: helical ramping dan smooth lead-in</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penusukan vertikal (plunging) lurus yang merusak ujung tengah pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jalur masuk heliks dan garis singgung busur untuk mengawali pemotongan kantong tertutup pada kecepatan HSM [S-3].</p>
  <h4>Poin bahasan</h4><p>Sudut ramp maksimum (1°–3° untuk baja/titanium, hingga 5°–10° untuk aluminium); diameter heliks optimal (1,2–1,8×<em>D<sub>c</sub></em>); transisi singgung ke dinding potong [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>α<sub>ramp</sub></em>: sudut penurunan heliks (°); <em>p<sub>hel</sub></em> = π × <em>D<sub>hel</sub></em> × tan(<em>α<sub>ramp</sub></em>) (mm/putaran) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih diameter lubang masuk heliks <em>D<sub>hel</sub></em> sehingga pusat ujung pahat terlepas dari tumpukan geram; gunakan <em>v<sub>f,ramp</sub></em> sebesar 50–70% dari <em>v<sub>f</sub></em> potong samping [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: endmill Ø10 mm turun dengan <em>D<sub>hel</sub></em> = 16 mm (lintasan pusat 6 mm) dan sudut ramp 2°: pitch aksial per putaran = π × 6 × tan(2°) = 0,66 mm. Latihan: hitung jumlah putaran untuk mencapai kedalaman 12 mm.</p>
  <h4>Batas Cakupan</h4><p>Pengeboran lubang awal (predrilling) khusus dibahas pada operasi konvensional.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 7.A; mencegah kerusakan ujung pahat awal.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan plunge lurus Z pada endmill solid karbida non-center-cutting di rongga baja keras.</p>
  </details>
  <details>
  <summary><h3>E. Validasi tumbukan, simulasi beban material, dan verifikasi G-code</h3></summary>
  <p><strong>Catatan:</strong> Memastikan program berkecepatan tinggi bebas tabrakan dan lonjakan beban tak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan protokol simulasi pelepasan material (MRR graph) dan deteksi holder collision sebelum menyalakan siklus di mesin [S-1].</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan grafik MRR terhadap lonjakan ekstrem; verifikasi jarak bebas holder ke dinding miring; strategi uji dry-run dan pengurangan override awal [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>MRR<sub>peak</sub></em>: puncak sesaat laju pelepasan material (cm³/menit) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit 3 tahap: (1) deteksi tabrakan shank/holder, (2) pangkas atau turunkan feed pada lonjakan MRR lebih dari 130% target, (3) jalankan dry-run blok awal di atas benda kerja [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simulasi mengungkap lonjakan MRR 2,4× pada satu sudut sempit yang belum terbaca saat setup; perbaikan menambahkan step-down lokal di pojok tersebut. Latihan: buat checklist verifikasi post-processor 4 poin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur post-processor berbasis XML/JavaScript.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 8; mengantar ke HFM dan plunge milling di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan program HSM baru langsung dengan rapid 100% dan pintu tidak terkunci penuh.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: High-Feed Milling (HFM), Plunge Milling, dan Pemesinan Roughing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas strategi pelepasan volume material sangat besar untuk roughing cepat sebelum proses HSC finishing.</p>
  <details>
  <summary><h3>A. Mekanika High-Feed Milling pada kantong dangkal dan sedang</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan <em>a<sub>p</sub></em> dangkal dengan <em>f<sub>z</sub></em> ekstrem untuk mengarahkan gaya ke sumbu spindel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter optimal HFM dan membandingkan MRR-nya terhadap face milling dan endmill konvensional [S-3].</p>
  <h4>Poin bahasan</h4><p>Sudut masuk 10°–17°; pembagian beban aksial terhadap bantalan Z; efektivitas pada benda kerja ber-overhang panjang dan kekakuan meja terbatas [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>a<sub>p</sub></em>: kedalaman potong aksial dangkal (0,5–2,0 mm); <em>f<sub>z</sub></em>: pemakanan per gigi tinggi (0,8–2,5 mm/gigi) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p><em>Q</em> = (<em>a<sub>p</sub></em> × <em>a<sub>e</sub></em> × <em>n</em> × <em>z</em> × <em>f<sub>z</sub></em>) / 1.000 (cm³/menit) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cutter HFM Ø40 mm 4-insert pada <em>v<sub>c</sub></em> = 180 m/menit (1.432 rpm), <em>a<sub>p</sub></em> = 1,2 mm, <em>a<sub>e</sub></em> = 28 mm, <em>f<sub>z</sub></em> = 1,2 mm menghasilkan <em>v<sub>f</sub></em> = 6.874 mm/menit dan <em>Q</em> = 231 cm³/menit. Latihan: hitung <em>Q</em> jika <em>a<sub>p</sub></em> diturunkan menjadi 0,8 mm.</p>
  <h4>Batas Cakupan</h4><p>Geometri sudut masuk dan kompensasi <em>h<sub>ex</sub></em> dasar telah dijelaskan di Subbab 4.D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 8; dibandingkan langsung dengan trokoidal Subbab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan <em>a<sub>p</sub></em> melebihi radius efektif insert HFM sehingga sudut potong efektif berubah mendekati 90° dan gaya radial meledak.</p>
  </details>
  <details>
  <summary><h3>B. Plunge milling untuk rongga sangat dalam (overhang ekstrem)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pemotongan kantilever lentur menjadi beban tekan murni aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode plunge milling ketika rasio <em>L/D</em> melebihi 4–5 dan getaran radial menggagalkan milling samping [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Kekakuan aksial spindel jauh lebih besar dibanding kekakuan radial; langkah maju step-over 0,5–0,7×<em>D<sub>c</sub></em>; kebutuhan finishing dinding sisa scallop [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>a<sub>e,plunge</sub></em>: langkah geser radial antar penusukan (mm); <em>h<sub>scallop</sub></em>: tinggi tonjolan sisa antar lintasan (mm) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan step-over radial dari batas lebar insert dan target sisa bahan agar operasi semi-finishing berikutnya tetap ringan [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rongga cetakan kedalaman 180 mm dengan cutter Ø32 mm (<em>L/D</em> = 5,6): plunge milling bertahap mengangkat 90% volume tanpa chatter sebelum diselesaikan dengan endmill ballnose. Latihan: sebutkan batas kelemahan plunge milling terhadap permukaan akhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup deep-hole gun drilling.</p>
  <h4>Keterkaitan</h4><p>Alternatif khusus pada Subbab 7.C untuk sudut dalam sempit kurang dari 60°.</p>
  <h4>Kesalahan umum</h4><p>Melakukan plunge milling tanpa evakuasi geram vertikal atau semprotan udara kuat sehingga geram terjepit di dasar.</p>
  </details>
  <details>
  <summary><h3>C. Strategi roughing bertingkat (rest roughing) untuk memangkas waktu</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pahat besar terlebih dahulu lalu mengecil bertahap hanya pada area sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan rest roughing bertingkat (misal Ø40 → Ø16 → Ø8) dengan manajemen stok seragam sebelum finishing HSC [S-1].</p>
  <h4>Poin bahasan</h4><p>Konsep model stok sisa (rest material); mencegah pengerjaan ulang di udara; manfaat stok finishing seragam 0,2–0,4 mm bagi umur pahat HSC [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>t<sub>stock</sub></em>: sisa ketebalan material seragam yang disisakan untuk tahap finishing (mm) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio ukuran pahat berturut-turut: jaga rasio penurunan diameter di kisaran 1:2 hingga 1:2,5 agar sisa pojok tidak mematahkan pahat kecil [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roughing cetakan bumper memakai HFM Ø50 mm (stok 0,5 mm), lalu rest roughing Ø20 mm, kemudian Ø10 mm sebelum ballnose Ø6 mm. Latihan: tentukan bahaya melompat langsung dari Ø50 mm ke Ø6 mm.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan algoritma pemodelan stok internal software CAM tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjembatani roughing Bab 9 ke finishing cetakan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan stok sudut tidak rata 3 mm pada area tertentu yang tiba-tiba ditabrak pahat finishing berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Matriks pemilihan: trokoidal vs HFM vs face milling konvensional</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi roughing optimal berdasarkan bentuk kantong, daya mesin, dan kekakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketiga strategi utama berdasarkan parameter MRR, keausan pahat, gaya radial, dan kapasitas daya spindel [S-3].</p>
  <h4>Poin bahasan</h4><p>Kantong terbuka lebar (face mill/HFM); alur sempit & dinding dalam (trokoidal); overhang ekstrem (plunge/HFM); bahan sangat keras ISO H (trokoidal/HFM ringan) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pemilihan multi-variabel: MRR, <em>L/D</em>, <em>W<sub>slot</sub></em>/<em>D<sub>c</sub></em>, daya spindel, dan risiko chatter [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan saring: bila <em>W<sub>slot</sub></em> kurang dari 2×<em>D<sub>c</sub></em> → pilih trokoidal; bila <em>L/D</em> lebih dari 4 dan terbuka → pilih HFM/plunge; bila terbuka dan mesin kaku berdaya tinggi → pilih face mill atau HFM [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roughing blok aluminium terbuka 300×200 mm kedalaman 10 mm paling cepat memakai face mill berkecepatan tinggi; alur kunci 14×22 mm pada baja paling aman memakai trokoidal. Latihan: pilihkan strategi untuk 3 skenario rongga berbeda.</p>
  <h4>Batas Cakupan</h4><p>Analisis biaya per cm³ lengkap dibahas di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 7 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu strategi tunggal (misal selalu trokoidal) untuk semua bentuk rongga termasuk bidang datar terbuka lebar.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen evakuasi geram volume besar pada roughing cepat</h3></summary>
  <p><strong>Catatan:</strong> Menangani tumpukan geram puluhan kilogram per jam di ruang kerja mesin tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang strategi pembuangan geram (conveyor, banjir emulsi, semprotan udara tekan) untuk mencegah recutting dan kebakaran geram logam ringan [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Kecepatan pembangkitan geram HSM; risiko penyumbatan auger; perbedaan evakuasi aluminium basah vs magnesium/titanium kering; peran nozel tekanan tinggi [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>ṁ<sub>chip</sub></em> = <em>Q</em> × <em>ρ</em> / 1.000 (kg/menit): laju massa geram [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung laju massa geram untuk pemastian kapasitas konveyor: aluminium <em>ρ</em> = 2,7 g/cm³ pada <em>Q</em> = 500 cm³/menit menghasilkan 1,35 kg/menit (81 kg/jam) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemotongan kantong dalam dengan semprotan udara tekan 6 bar dari dua sisi menjaga dasar alur bersih tanpa recutting. Latihan: hitung produksi geram baja (<em>ρ</em> = 7,85 g/cm³) dalam 1 jam pada <em>Q</em> = 180 cm³/menit.</p>
  <h4>Batas Cakupan</h4><p>Sistem pengolahan limbah pendingin dibahas lebih lanjut di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9; mendasari kontrol termal Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kantong tertutup tergenang tumpukan geram aluminium halus saat mengerjakan alur berkecepatan tinggi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Pendinginan, Pemesinan Kering, MQL, dan Cryogenic pada HSM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah risiko kejutan termal pada pendingin banjir dan keunggulan alternatif kering, udara tekan, MQL, serta kriogenik.</p>
  <details>
  <summary><h3>A. Bahaya kejutan termal (thermal shock) pendingin banjir pada milling HSM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya retak sisir (comb cracks) saat cairan dingin menghantam pahat panas terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis siklus pemanasan-pendinginan berulang pada ujung karbida saat pemesinan terputus menggunakan emulsi banjir (flood coolant) [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Retak tegak lurus sisi potong (comb cracks); perbedaan pemesinan kontinu (bubut) vs terputus (milling); kapan emulsi tetap dibutuhkan (material lengket/titanium) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>σ<sub>th</sub></em> ∝ <em>E</em> × <em>α</em> × Δ<em>T</em>: tegangan termal siklik akibat perubahan suhu mendadak [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan praktis: hindari flood coolant konvensional pada milling baja karbon/baja keras kecepatan tinggi; pilih pemesinan kering atau semprotan udara tekan [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insert karbida pada baja cetakan H13 retak setelah 12 menit dengan flood coolant, namun bertahan 45 menit saat diganti semprotan udara tekan. Latihan: jelaskan mengapa pengeboran dalam tetap membutuhkan cairan.</p>
  <h4>Batas Cakupan</h4><p>Kimia formulasi cairan pendingin sintetik tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 9; mendasari perbandingan strategi Subbab 10.B–10.D.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan cairan banjir secara refleks pada semua operasi milling berkecepatan tinggi tanpa memeriksa jenis material.</p>
  </details>
  <details>
  <summary><h3>B. Pemesinan kering (dry machining) dan hembusan udara dingin/tekan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan geram sebagai pembuang panas utama dengan bantuan nozel udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kondisi aman pemesinan kering serta syarat evakuasi geram dengan udara tekan atau vortex tube [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Kesesuaian dengan baja karbon, baja keras, besi cor; keterbatasan pada aluminium murni (risiko built-up edge/BUE); konsumsi energi kompresor dan kebisingan [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>v<sub>air</sub></em>: kecepatan aliran udara nozel; <em>P<sub>air</sub></em>: tekanan pasokan (umumnya 5–7 bar) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan arah nozel membidik titik keluar geram dari alur, bukan semata membombardir bodi pemegang pahat [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: finishing rongga baja cetakan 52 HRC dengan pahat AlTiN memakai dua nozel udara kering 6 bar bebas retak termal. Latihan: identifikasi alasan mengapa aluminium lunak cenderung menempel pada flute saat kering.</p>
  <h4>Batas Cakupan</h4><p>Standar filter debu udara bengkel dibahas singkat pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Alternatif langsung terhadap Subbab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Menutup nozel udara saat proses kering pada rongga dalam sehingga geram halus menumpuk dan membakar ujung pahat.</p>
  </details>
  <details>
  <summary><h3>C. Minimum Quantity Lubrication (MQL) internal vs eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menekan gesekan dengan kabut minyak nabati atau ester dalam debit sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi efektivitas MQL pada pemesinan aluminium dan baja paduan serta membedakan jalur pasokan internal through-spindle [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Debit MQL 5–50 mL/jam; pelumasan tipis bebas limbah banjir; keunggulan jalur through-spindle dibanding nozel luar pada <em>L/D</em> besar; isu keselamatan inhalasi kabut [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>MQL (<em>Minimum Quantity Lubrication</em>): sistem pelumasan kuantitas minimum berbasis aerosol minyak (mL/jam) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan volume limbah: flood coolant mensirkulasi 10–30 L/menit dan memerlukan pengolahan limbah berkala, sedangkan MQL mengonsumsi kurang dari 50 mL/jam yang habis teruapkan bersama geram [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: milling aluminium dirgantara memakai MQL ester nabati 20 mL/jam menghasilkan geram kering bersih bernilai daur ulang tinggi tanpa BUE. Latihan: hitung pemakaian minyak MQL dalam 1 shift 8 jam pada debit 25 mL/jam.</p>
  <h4>Batas Cakupan</h4><p>Desain pompa piezoelektrik internal MQL tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 10.B; bersambung ke pendinginan kriogenik Subbab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan MQL eksternal tanpa sistem penyedot kabut (mist collector) di ruang tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan tekanan tinggi (HPCoolant) dan kriogenik (LN2/CO2)</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan suhu ekstrem pada paduan tahan panas (Inconel dan Titanium).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan peran coolant tekanan tinggi (70–100 bar) untuk mematahkan geram dan pendinginan kriogenik LN<sub>2</sub>/CO<sub>2</sub> untuk menunda keausan difusi [S-2].</p>
  <h4>Poin bahasan</h4><p>Tekanan tinggi menembus zona antarmuka geram-pahat (chip lifting effect); pendinginan kriogenik nitrogen cair (−196 °C) atau CO<sub>2</sub> superkritis; pertimbangan biaya dan keselamatan kriogenik [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>P<sub>HPC</sub></em>: tekanan cairan (bar); LN<sub>2</sub>: nitrogen cair (−196 °C) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan evaluasi biaya-manfaat: apakah kenaikan umur pahat 2–3× pada Ti-6Al-4V atau Inconel 718 mampu menutup investasi unit HPC atau tangki CO<sub>2</sub>/LN<sub>2</sub> [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemotongan slot titanium dengan HPC 70 bar melalui lubang tengah pahat memotong geram menjadi serpihan pendek dan meningkatkan <em>v<sub>c</sub></em> aman sebesar 25–40%. Latihan: sebutkan satu risiko keselamatan operator saat menangani LN<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain bejana tekan kriogenik berstandar ASME.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10; relevan untuk aplikasi kedirgantaraan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai pendingin tekanan tinggi pada rongga cetakan tanpa penyekat anti-cipratan dan filter mikro 5 µm.</p>
  </details>
  <details>
  <summary><h3>E. Matriks keputusan pendinginan berdasarkan kelompok ISO dan keamanan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemilihan pendinginan yang tepat, ekonomis, dan aman bagi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel keputusan kering vs udara vs MQL vs flood vs HPC/kriogenik untuk kelompok ISO P, M, K, N, S, dan H [S-2].</p>
  <h4>Poin bahasan</h4><p>Keseimbangan aspek teknis (umur pahat, <em>R<sub>a</sub></em>), lingkungan (limbah emulsi), dan K3 (debu besi cor, percikan api titanium, inhalasi kabut) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pemilihan: material ISO, jenis operasi (roughing/finishing), rasio <em>L/D</em>, dan risiko K3 [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih opsi termurah yang aman: kering/udara untuk ISO K & H; MQL untuk ISO N & beberapa P; flood/HPC untuk ISO M & S (kecuali ada bukti uji kering/kriogenik lebih baik) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: besi cor kelabu (ISO K) di-milling kering dengan penghisap debu, sedangkan baja tahan karat (ISO M) menggunakan emulsi konsentrasi tepat. Latihan: tentukan metode pendinginan terbaik untuk H13 50 HRC.</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan tanggap darurat lengkap dirangkum pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 10; mengantar ke aplikasi material aluminium dan paduan ringan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencampur geram aluminium dan magnesium pada tangki cairan emulsi tanpa ventilasi pelepasan gas hidrogen.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Pemesinan Berkecepatan Tinggi pada Aluminium dan Paduan Ringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi HSM pada struktur dirgantara aluminium (6061, 7075) serta magnesium dengan fokus laju pelepasan material ekstrem.</p>
  <details>
  <summary><h3>A. Karakteristik potong aluminium seri 6xxx dan 7xxx pada vc tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan gaya potong rendah aluminium untuk memaksimalkan kecepatan spindel dan MRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rentang parameter awal <em>v<sub>c</sub></em>, <em>f<sub>z</sub></em>, dan jumlah flute (2–3 flute dipoles) untuk pemesinan cepat Al 6061-T6 dan Al 7075-T6 [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Sifat lengket (built-up edge) aluminium lunak; keunggulan alur besar dipoles (mirror-finished flute); sudut garuk positif tinggi (15°–20°); risiko melayang atau lepas akibat gaya vakum [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>v<sub>c</sub></em>: 500–3.000 m/menit (tergantung daya dan batas rpm spindel); <em>Q</em>: laju pelepasan material (cm³/menit) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung putaran dan pemakanan: <em>n</em> = (1.000 × <em>v<sub>c</sub></em>) / (π × <em>D<sub>c</sub></em>); pastikan <em>Q</em> tidak melebihi kapasitas daya kontinu spindel <em>P<sub>c</sub></em> [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: endmill Ø16 mm 3-flute dipoles pada Al 7075-T6, <em>v<sub>c</sub></em> = 1.000 m/menit → <em>n</em> = 19.894 rpm; <em>f<sub>z</sub></em> = 0,12 mm/gigi → <em>v<sub>f</sub></em> = 7.162 mm/menit; <em>a<sub>p</sub></em> = 24 mm, <em>a<sub>e</sub></em> = 4 mm → <em>Q</em> = 688 cm³/menit [S-1]. Latihan: hitung <em>P<sub>c</sub></em> jika <em>k<sub>c</sub></em> = 750 N/mm² dan <em>η</em> = 0,85.</p>
  <h4>Batas Cakupan</h4><p>Detail komposisi pelapisan DLC/ZrN dibahas di Blueprint Buku 76.md.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 10; terkait aplikasi dinding tipis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pahat 4-flute atau 6-flute berlapis AlTiN kasar pada aluminium sehingga geram menempel dan melebur di dalam alur.</p>
  </details>
  <details>
  <summary><h3>B. Kontrol distorsi akibat tegangan sisa (residual stress) pelat aluminium</h3></summary>
  <p><strong>Catatan:</strong> Menangani melengkungnya komponen besar setelah 90% volume blok digerus habis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan roughing simetris dua sisi dan siklus stress-relieving untuk meminimalkan pelengkungan (warping) benda kerja [S-2].</p>
  <h4>Poin bahasan</h4><p>Sumber tegangan sisa pada pelat rol vs pelat stretched (-T651); strategi roughing seimbang (atas-bawah bergantian); pelepasan penjepitan sementara sebelum finishing akhir [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>ε<sub>res</sub></em>: regangan sisa internal setelah pengerolan atau perlakuan panas; <em>T651</em>: kode paduan pelepas tegangan tarik [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 4 langkah: (1) gunakan material pelepas tegangan (misal 7075-T651); (2) gerus rongga sisi A dan B secara bertahap menyisakan stok 1–2 mm; (3) kendurkan klem untuk membiarkan benda rileks; (4) jepit ulang tanpa gaya lentur lalu jalankan finishing [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangka sayap UAV panjang 600 mm yang digerus satu sisi hingga tipis melengkung 1,8 mm saat dilepas dari ragum; roughing seimbang dua sisi menurunkannya di bawah 0,15 mm. Latihan: sebutkan perbedaan 6061-T6 terhadap 6061-T651.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proses perlakuan panas aging di tungku.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 11.A; mendasari desain pencekaman vakum Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggerus satu sisi sampai tuntas ke ukuran akhir baru membalik pelat untuk mengerjakan sisi sebaliknya.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan built-up edge (BUE) dan kualitas permukaan cermin</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan tepi potong tajam agar permukaan akhir tidak buram atau robek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala BUE pada aluminium serta memilih kombinasi pelumasan MQL, kecepatan potong, dan sudut garuk yang tepat [S-2].</p>
  <h4>Poin bahasan</h4><p>Temperatur kritis pembentukan BUE; pengaruh kekasaran alur pahat; peran pendinginan MQL vs emulsi konsentrasi tepat (7–10%) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>BUE (<em>Built-Up Edge</em>): tumpukan lapisan logam benda kerja yang mengeras dan menempel di tepi potong [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) periksa apakah <em>v<sub>c</sub></em> terlalu rendah dan naikkan ke atas 400–600 m/menit; (2) pastikan pahat dipoles dengan sudut garuk tinggi; (3) aktifkan MQL atau aliran udara-emulsi terarah [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dinding kantong Al 6061 terlihat kusam berbintik pada <em>v<sub>c</sub></em> = 180 m/menit dengan emulsi lemah 3%; menaikkan <em>v<sub>c</sub></em> ke 650 m/menit dan konsentrasi ke 8% langsung menghasilkan permukaan mengilap. Latihan: jelaskan efek BUE terhadap akurasi dimensi lubang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemolesan kimia atau anodizing pasca-mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10.C; relevan untuk kosmetik produk konsumen.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan <em>v<sub>c</sub></em> saat melihat permukaan kasar akibat BUE sehingga justru memperparah penempelan aluminium.</p>
  </details>
  <details>
  <summary><h3>D. Pemesinan kecepatan tinggi magnesium dan protokol anti-kebakaran</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan keselamatan wajib untuk mencegah penyalaan geram magnesium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan parameter pemesinan aman dan prosedur penanggulangan kebakaran Kelas D saat memproses paduan magnesium (AZ91D/AZ31) [S-2].</p>
  <h4>Poin bahasan</h4><p>Suhu penyalaan geram halus; larangan keras memadamkan api magnesium dengan air atau emulsi air tercemar; kewajiban APAR Kelas D dan penghisap basah/kering khusus [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Api Kelas D: kebakaran logam reaktif (Mg, Ti, Na); <em>f<sub>z,min</sub></em>: pemakanan minimum agar geram tidak terlalu halus seperti serbuk [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) jaga ketajaman pahat dan <em>f<sub>z</sub></em> memadai agar geram cukup tebal (tidak menjadi debu); (2) gunakan minyak potong khusus atau pemesinan kering dengan pembersihan rutin; (3) siapkan APAR Kelas D (serbuk NaCl/grafit) dekat mesin [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insiden penyalaan geram magnesium sering dipicu pahat tumpul yang menggosok dengan <em>f<sub>z</sub></em> sangat tipis hingga memercikkan panas. Latihan: mengapa menyiram air pada api magnesium justru memicu ledakan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pemrosesan kimia peleburan magnesium.</p>
  <h4>Keterkaitan</h4><p>Melengkapi risiko K3 Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tumpukan geram magnesium menumpuk berjam-jam di dasar mesin tanpa disapu ke wadah logam tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi waktu siklus komponen dirgantara (monolithic structural parts)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan MRR tinggi dan transisi pahat cepat untuk memangkas biaya per komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan total waktu siklus komponen struktural aluminium dari balok padat hingga siap perakitan [S-1].</p>
  <h4>Poin bahasan</h4><p>Rasio buy-to-fly tinggi (sering kali 10:1 hingga 20:1); optimasi penggantian pahat otomatis (ATC); pemanfaatan roughing dan finishing dalam satu kali setup [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio buy-to-fly: perbandingan massa balok awal terhadap massa komponen akhir jadi [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p><em>η<sub>mat</sub></em> = (1 − <em>m<sub>akhir</sub></em> / <em>m<sub>awal</sub></em>) × 100% adalah fraksi massa yang harus dilepas menjadi geram [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok aluminium 20 kg dikerjakan menjadi braket 2 kg (buy-to-fly 10:1) sehingga 18 kg (~6.667 cm³) harus dihilangkan; pada <em>Q</em> rata-rata 350 cm³/menit, waktu roughing efektif hanya ~19 menit. Latihan: hitung waktu roughing untuk <em>Q</em> = 500 cm³/menit.</p>
  <h4>Batas Cakupan</h4><p>Analisis ekonomi mesin lengkap dibahas di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 11; bersambung ke aplikasi cetakan baja keras Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya berfokus menaikkan kecepatan spindel saat memotong sementara mengabaikan waktu idle ATC dan setup manual.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: HSC pada Baja Cetakan dan Hard Milling (45–65 HRC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemesinan akhir baja perkakas yang sudah dikeraskan (H13, D2, SKD11) untuk menggantikan EDM sinker.</p>
  <details>
  <summary><h3>A. Penggantian proses EDM sinker dengan hard milling berkecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kapan HSC baja keras lebih menguntungkan daripada pemesinan pelepasan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan waktu total, kualitas permukaan, dan ketiadaan lapisan recast pada hard milling versus EDM sinker [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Hilangnya proses pembuatan elektroda tembaga/grafit; ketiadaan lapisan putih keras rapuh (recast layer); keterbatasan hard milling pada sudut dalam sangat tajam/rusuk sempit [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>HRC: skala kekerasan Rockwell C; <em>recast layer</em>: lapisan logam leleh ulang getas hasil percikan EDM [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) periksa radius pojok minimum rongga dan rasio kedalaman <em>L/D</em>; (2) bila <em>L/D</em> ≤ 5–6 dan radius ≥ 0,5 mm, prioritaskan hard milling HSC; (3) sisakan EDM hanya untuk rusuk sempit/sudut tajam ekstrem [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan injeksi baja H13 (50 HRC) sebelumnya memerlukan 18 jam EDM + poles manual 6 jam; dengan hard milling HSC tuntas dalam 7 jam + poles 1 jam. Latihan: sebutkan fitur geometri cetakan yang tetap memerlukan EDM.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengaturan arus pulsa dan dielektrik mesin EDM.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 11; terkait penggunaan ballnose Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan endmill mikro sangat panjang (<em>L/D</em> lebih dari 8) untuk mengikis sudut dalam yang jauh lebih ekonomis dengan EDM.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan parameter finishing baja keras dengan ballnose dan torus</h3></summary>
  <p><strong>Catatan:</strong> Menentukan <em>a<sub>p</sub></em>, step-over <em>a<sub>e</sub></em>, dan strategi lintasan untuk kekasaran <em>R<sub>a</sub></em> ≤ 0,4 µm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tinggi tonjolan sisa (scallop/cusp height) sebagai fungsi jari-jari pahat <em>R</em> dan langkah geser <em>a<sub>e</sub></em> [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Perhitungan tinggi scallop; pengaruh kecepatan efektif <em>D<sub>eff</sub></em> (Subbab 4.C); strategi lintasan Z-level (dinding curam) vs 3D offset/parallel (permukaan landai) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>h<sub>cusp</sub></em>: tinggi puncak gelombang sisa antar lintasan ballnose (mm); <em>R</em>: jari-jari bola pahat (mm) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan permukaan datar: <em>h<sub>cusp</sub></em> ≈ <em>R</em> − √(<em>R</em>² − (<em>a<sub>e</sub></em>/2)²) ≈ <em>a<sub>e</sub></em>² / (8<em>R</em>) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: finishing bola <em>R</em> = 5 mm (Ø10 mm) dengan step-over <em>a<sub>e</sub></em> = 0,20 mm menghasilkan <em>h<sub>cusp</sub></em> ≈ 0,04 / 40 = 0,001 mm (1,0 µm). Latihan: hitung <em>a<sub>e</sub></em> maksimum agar <em>h<sub>cusp</sub></em> ≤ 0,5 µm memakai bola <em>R</em> = 4 mm.</p>
  <h4>Batas Cakupan</h4><p>Detail rumus <em>D<sub>eff</sub></em> merujuk langsung ke Subbab 4.C.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 4.C dan Subbab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu strategi parallel lurus tunggal untuk seluruh cetakan sehingga dinding tegak 85° memiliki jarak garis kasar.</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas sudut kontak pada sambungan lintasan (steep and shallow)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseragaman beban dan kualitas visual di area perbatasan dinding curam dan landai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemisahan sudut batas (threshold angle 30°–45°) antara kontur Z-level dan lintasan 3D radial/parallel [S-1].</p>
  <h4>Poin bahasan</h4><p>Celah permukaan di zona transisi; overlap halus 2–3 mm; strategi sudut kemiringan pahat (tilt) pada mesin 5-sumbu untuk menghindari titik kecepatan nol ujung bola [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>α<sub>split</sub></em>: sudut kemiringan pembagi area curam vs landai (°) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: gunakan Z-level (constant Z) untuk kemiringan lebih dari 40°, dan parallel/scallop konstan untuk kemiringan ≤ 40° dengan overlap 1–2 mm [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan cetakan lensa dengan kubah tengah landai dan dinding luar 75° di-finishing menggunakan transisi <em>α<sub>split</sub></em> = 38° sehingga tidak ada bekas perpindahan mencolok. Latihan: mengapa lintasan Z-level buruk di area landai 5°?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma triangulasi STL pada software CAM.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 12.B; mengantar ke pencegahan kejut termal Subbab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan batas transisi tepat di garis kosmetik utama produk tanpa overlap atau blending.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan kering/udara dan manajemen panas pada baja keras</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan keuletan tepi potong dengan memanfaatkan pelunakan termal lokal geram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pendinginan udara kering tanpa emulsi pada hard milling baja 45–65 HRC untuk mencegah keretakan termal [S-2].</p>
  <h4>Poin bahasan</h4><p>Panas gesek melunakkan zona geser tipis di depan pahat; bahaya pendingin cair memicu micro-cracking; pentingnya aliran udara kuat untuk mencegah geram membara menempel ulang [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>σ<sub>th</sub></em>: tegangan termal siklik; geram membara: warna merah-oranye sebagai indikasi panas terbuang lewat geram [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) pastikan kabin tertutup rapat; (2) matikan flood coolant dan aktifkan nozel udara tekan 6 bar; (3) arahkan nozel untuk menghembus geram menjauh dari rongga dalam; (4) pantau tanda keausan sisi secara berkala [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: finishing baja D2 (60 HRC) memakai endmill AlTiN dengan udara tekan kering bertahan 60 menit stabil dibanding 14 menit dengan banjir emulsi. Latihan: sebutkan syarat utama kabin mesin saat memotong baja keras kering.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan menyeluruh MQL/LN2/HPC telah dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mengacu Subbab 10.A–10.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira percikan geram merah berarti parameter terlalu cepat lalu menyemprotkan emulsi dingin secara tiba-tiba.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pencapaian toleransi ketat cetakan tanpa pemolesan berat</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan akurasi thermal mesin, run-out holder, dan stok seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang daftar periksa finishing cetakan (warm-up, TIR ≤ 3 µm, rest roughing, dan tool wear offset) untuk hasil siap perakitan [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Stok akhir seragam 0,1–0,2 mm; pengukuran benda kerja in-machine probe sebelum melepas klem; pergantian pahat preventif sebelum ujung aus tumpul [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>t<sub>life,safe</sub></em>: batas waktu/jarak tempuh penggantian pahat preventif sebelum muncul lonjakan gaya [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kontrol kualitas: (1) warm-up spindel 15–20 menit; (2) verifikasi TIR ≤ 3 µm; (3) jalankan semi-finishing menyisakan stok merata 0,15 mm; (4) finishing dengan pahat baru khusus [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu cetakan besar memerlukan 400 m lintasan finishing; pahat diganti terencana setiap 180 m agar tidak terjadi garis langkah perubahan ukuran di tengah rongga. Latihan: buat kriteria kapan probe in-machine wajib dijalankan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi CMM laboratorium luar mesin.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 12; bersambung ke strategi dinding tipis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pahat yang sudah dipakai roughing untuk menjalankan lintasan akhir permukaan kosmetik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Pemesinan Dinding Tipis (Thin-Wall) dan Komponen Lentur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani tantangan getaran lokal dan defleksi benda kerja berketebalan dinding kurang dari 2 mm pada struktur ringan.</p>
  <details>
  <summary><h3>A. Strategi step-down bertahap (waterline/staggered milling) dinding tipis</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan bagian bawah benda kerja yang masih tebal sebagai penyangga alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan pemotongan bertingkat agar zona yang sedang dipotong selalu didukung massa kaku di bawahnya [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Perbandingan penggerusan satu sisi sampai dasar (dinding bergetar parah) vs pola tangga bergantian (sisi kiri lalu kanan per kedalaman kecil) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>t<sub>wall</sub></em>: ketebalan dinding akhir (mm); rasio tinggi-tebal <em>H/t<sub>wall</sub></em> [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: bila <em>H/t<sub>wall</sub></em> lebih dari 10, bagi kedalaman menjadi tingkat (<em>z-band</em>) dengan tinggi 3–5×<em>t<sub>wall</sub></em>; selesaikan kiri-kanan sampai ukuran akhir pada pita atas sebelum turun ke pita di bawahnya [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dinding aluminium tinggi 40 mm tebal 1,5 mm (rasio 26,7) dikerjakan dalam 4 pita tinggi 10 mm sehingga dasar yang belum terpotong selalu menopang pita aktif. Latihan: susun urutan pita untuk dinding tinggi 30 mm tebal 1,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis modal pelat shell FEA penuh.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5.B–5.C; terkait Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menggerus salah satu sisi dinding tipis sampai kedalaman penuh lalu baru menggerus sisi sebelahnya.</p>
  </details>
  <details>
  <summary><h3>B. Arah climb milling dan pengaturan gaya potong radial minimal</h3></summary>
  <p><strong>Catatan:</strong> Memilih lintasan potong yang mendorong benda kerja secara konsisten ke arah yang stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh climb milling, sudut heliks tinggi, dan kedalaman radial kecil terhadap defleksi dinding lentur [S-3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan vektor gaya climb vs conventional pada ketebalan geram keluar mendekati nol; penggunaan endmill sudut heliks 45° atau pemotong ujung tajam [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>F<sub>n</sub></em>: gaya normal tegak lurus bidang dinding tipis (N) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi gaya normal <em>F<sub>n</sub></em> dengan: (1) tajamkan sudut garuk; (2) kecilkan <em>a<sub>e</sub></em> finishing menjadi 0,05–0,15 mm; (3) pilih climb milling seragam agar tebal geram akhir tipis [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beralih dari insert tumpul ke endmill tajam 3-flute sudut heliks 45° dengan <em>a<sub>e</sub></em> = 0,1 mm menghilangkan suara mendengung pada sirip pendingin tebal 1,2 mm. Latihan: jelaskan mengapa pahat tumpul melipatgandakan gaya dorong radial.</p>
  <h4>Batas Cakupan</h4><p>Geometri alat potong rinci sudah dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 13.A; bersambung ke pencekaman pendukung Subbab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai pemakanan terlalu kecil di bawah ketebalan geram minimum sehingga dinding justru terdorong dan menggosok.</p>
  </details>
  <details>
  <summary><h3>C. Sistem pencekaman khusus: meja vakum, rahang lunak, dan lilin/resin</h3></summary>
  <p><strong>Catatan:</strong> Menahan komponen tipis secara merata tanpa meninggalkan bekas jepitan atau deformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pencekaman pendukung untuk komponen lembaran, kantong terbuka, dan rusuk lentur [S-1].</p>
  <h4>Poin bahasan</h4><p>Pencekaman ragum biasa (memicu lentur jepit/springback); meja vakum (distribusi gaya merata); soft jaws berprofil kontur; bahan pengisi sementara (low-melting alloy/lilin) untuk rusuk tipis [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>F<sub>vac</sub></em> = Δ<em>P</em> × <em>A<sub>eff</sub></em> (N): gaya cengkam vakum berdasarkan beda tekanan Δ<em>P</em> dan luas efektif seal [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya vakum dengan Δ<em>P</em> = 0,8 bar (80.000 Pa): pelat seluas 0,05 m² memberi gaya normal 4.000 N; dengan koefisien gesek <em>μ</em> = 0,25, gaya geser aman ≈ 1.000 N sebelum faktor keamanan [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen pelat tipis 2 mm yang terus terlepas di ragum mekanis ditahan stabil menggunakan fixture vakum beralur O-ring disertai gaya potong radial kecil. Latihan: hitung gaya normal vakum pada area 0,02 m² dan Δ<em>P</em> = 0,75 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian pompa vakum industri.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menjepit dinding tipis dengan torsi ragum berlebih sehingga setelah dilepas ketebalan dinding berubah oval/cekung.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran dinding tipis dan kompensasi defleksi lokal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ketebalan aktual memenuhi toleransi di bagian puncak, tengah, dan pangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur pengukuran non-destruktif (mikrometer bola/ultrasonik) dan penyesuaian offset radius pahat [S-1].</p>
  <h4>Poin bahasan</h4><p>Bahaya tekanan rahang mikrometer berlebih yang melenturkan dinding; penggunaan pengukur ketebalan ultrasonik untuk rongga tertutup; koreksi <em>D</em>-offset bertahap [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>t<sub>ukur</sub></em>: ketebalan aktual terukur (mm); Δ<em>t</em> = <em>t<sub>ukur</sub></em> − <em>t<sub>target</sub></em> [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila dinding puncak lebih tebal +0,04 mm dibanding pangkal, lakukan kompensasi radius pahat bertahap atau satu kali spring pass ringan (Subbab 5.C) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip titanium 1,20 ± 0,05 mm diukur di 3 ketinggian; puncak terukur 1,26 mm akibat defleksi benda kerja → offset dikurangi 0,03 mm per sisi untuk pita atas. Latihan: sebutkan kelebihan alat ukur ultrasonik pada dinding kantong dalam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemindaian 3D laser CMM eksternal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13.A–13.C.</p>
  <h4>Kesalahan umum</h4><p>Menekan tuas ratchet mikrometer dengan keras sehingga pembacaan dinding tipis lebih kecil dari ukuran sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Reduksi getaran harmonik benda kerja menggunakan peredam pasif</h3></summary>
  <p><strong>Catatan:</strong> Menambah massa dan redaman sementara pada struktur dinding lentur ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik bantalan karet/busa, penjepit pegas, atau tab penyangga (tabs/bridges) guna menahan getaran dinding selama finishing [S-1].</p>
  <h4>Poin bahasan</h4><p>Penambahan penyangga tab yang dipotong akhir; selimut peredam elastomer di sisi belakang dinding; pengecekan frekuensi bunyi sebelum dan sesudah peredaman [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>f<sub>n,wall</sub></em>: frekuensi pribadi lentur dinding benda kerja (Hz) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih langkah mitigasi berurutan: (1) pakai pola tangga (Subbab 13.A); (2) pasang tab/penopang sementara pada titik paling lentur; (3) geser putaran spindel menjauhi harmonik dinding (Subbab 6.D) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempelkan lapisan pita peredam viskoelastis di sisi belakang dinding rumah elektronik aluminium menghapus bunyi chatter nyaring tanpa mengubah parameter potong. Latihan: rancang lokasi 3 tab penyangga untuk pelat tipis persegi panjang.</p>
  <h4>Batas Cakupan</h4><p>Kontrol aktif aktuator piezo di benda kerja tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 13; mengantar ke aplikasi paduan titanium/nikel Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan potongan akhir pelat terlepas bebas menabrak endmill yang masih berputar di kecepatan tinggi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Pemesinan Berkecepatan Tinggi Titanium dan Superalloy (ISO S)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengadaptasi strategi engagement kecil dan kontrol termal ketat untuk Ti-6Al-4V serta Inconel 718.</p>
  <details>
  <summary><h3>A. Hambatan metalurgi ISO S: konduktivitas rendah dan work hardening</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa parameter HSM aluminium menghancurkan pahat saat dipakai di titanium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis distribusi panas (80% tertahan di pahat pada Ti-6Al-4V) dan kecenderungan pengerasan kerja Inconel 718 [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal rendah Ti-6Al-4V (~6,7 W/m·K vs Al ~160 W/m·K); reaktivitas kimia dengan pahat; lapisan keras akibat rubbing di bawah <em>h<sub>ex</sub></em> minimum [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>k<sub>th</sub></em>: konduktivitas termal material benda kerja (W/m·K); <em>work hardening</em>: kenaikan kekerasan permukaan akibat deformasi plastis berulang [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip dasar ISO S: jaga <em>v<sub>c</sub></em> sedang-terkontrol (bukan ultra-tinggi), kurangi <em>a<sub>e</sub></em> (6–12% <em>D<sub>c</sub></em>), pertahankan <em>h<sub>ex</sub></em> stabil di atas batas rubbing, dan gunakan pendinginan konsisten [S-2][S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Inconel 718, lintasan kedua yang menggosok area bekas pengerasan kerja akan mengalami keausan takik (notch wear) seketika. Latihan: bandingkan risiko panas antara aluminium dan titanium pada <em>v<sub>c</sub></em> = 200 m/menit.</p>
  <h4>Batas Cakupan</h4><p>Grade karbida dan keramik SiAlON rinci dibahas di Blueprint Buku 76.md.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 13; terkait strategi trokoidal Subbab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai parameter kecepatan potong baja karbon untuk memotong titanium karena menyangka semua logam tahan panas kuat dipotong cepat.</p>
  </details>
  <details>
  <summary><h3>B. Parameter trokoidal dan dynamic milling khusus Ti-6Al-4V</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kedalaman aksial penuh dengan busur kontak pendek untuk umur pahat panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan potong, pemakanan kompensasi penipisan geram, dan <em>MRR</em> pada roughing cepat titanium [S-3].</p>
  <h4>Poin bahasan</h4><p>Rentang <em>v<sub>c</sub></em> 60–120 m/menit (solid karbida); <em>a<sub>e</sub></em> = 0,06–0,10×<em>D<sub>c</sub></em>; <em>a<sub>p</sub></em> = 1,5–2×<em>D<sub>c</sub></em>; kompensasi <em>f<sub>z</sub></em> (Subbab 4.B) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>Q</em> = <em>a<sub>p</sub></em> × <em>a<sub>e</sub></em> × <em>v<sub>f</sub></em> / 1.000 (cm³/menit) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyetelan: (1) kunci <em>a<sub>e</sub></em> = 0,08×<em>D<sub>c</sub></em>; (2) hitung <em>f<sub>z</sub></em> kompensasi untuk target <em>h<sub>ex</sub></em> = 0,05–0,07 mm; (3) pilih <em>v<sub>c</sub></em> awal 80 m/menit; (4) evaluasi keausan sisi tiap 10 menit [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ti-6Al-4V memakai endmill Ø12 mm 5-flute (<em>v<sub>c</sub></em> = 80 m/menit → 2.122 rpm), <em>a<sub>e</sub></em> = 1,0 mm, <em>a<sub>p</sub></em> = 20 mm, <em>f<sub>z</sub></em> = 0,09 mm → <em>v<sub>f</sub></em> = 955 mm/menit, <em>Q</em> = 19,1 cm³/menit. Latihan: hitung ulang <em>Q</em> jika <em>v<sub>c</sub></em> dinaikkan ke 100 m/menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembubutan benang titanium.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Subbab 7.E dan Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Memilih <em>a<sub>e</sub></em> besar (50% <em>D<sub>c</sub></em>) pada alur titanium sehingga panas terkumpul dan membakar sudut pahat dalam 2 menit.</p>
  </details>
  <details>
  <summary><h3>C. Pemesinan berkecepatan tinggi Inconel 718 dengan keramik SiAlON</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan panas tinggi untuk melunakkan superalloy nikel secara terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rezim pemotongan Inconel memakai karbida (25–50 m/menit) versus keramik SiAlON (200–400 m/menit) beserta syarat kekakuan mesin [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Pemanasan lunak lokal pada <em>v<sub>c</sub></em> tinggi; larangan emulsi dingin pada keramik; penggunaan insert bundar (round insert) untuk mengurangi keausan takik (notch wear) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>notch wear</em>: keausan cekungan tajam di garis batas kedalaman potong <em>a<sub>p</sub></em> [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila menggunakan insert bundar keramik, variasikan <em>a<sub>p</sub></em> antar lintasan (depth-of-cut shifting) agar garis batas kerja tidak selalu jatuh di titik tepi yang sama [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roughing cakram turbin Inconel 718 memakai cutter keramik SiAlON bundar Ø12 mm pada <em>v<sub>c</sub></em> = 280 m/menit memangkas waktu siklus dari 45 menit menjadi 12 menit. Latihan: sebutkan syarat kekakuan spindel untuk keramik SiAlON.</p>
  <h4>Batas Cakupan</h4><p>Komposisi fasa mikro SiAlON dibahas di Blueprint Buku 76.md.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 10.A (hindari kejutan termal).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan <em>v<sub>c</sub></em> keramik SiAlON karena takut percikan api sehingga suhu tidak cukup melunakkan Inconel dan insert pecah.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen risiko kebakaran geram titanium dan pembersihan mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan bahaya nyala spontan geram titanium halus di ruang mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan protokol pendinginan, pengumpulan geram, dan kesiapan APAR Kelas D saat memproses paduan titanium [S-2].</p>
  <h4>Poin bahasan</h4><p>Penyalaan akibat gesekan kering pada pemakanan tipis; larangan mencampur geram titanium dengan baja atau oli kotor mudah terbakar; standar penyimpanan drum logam tertutup [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu penyalaan geram halus titanium lebih rendah dibanding blok padat; APAR Kelas D wajib tersedia [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) utamakan pendinginan emulsi/HPC atau udara terarah terkendali; (2) hindari rubbing pahat tumpul; (3) bersihkan geram setiap pergantian shift; (4) simpan terpisah di wadah logam berlabel dan bertutup [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat finishing kering dengan endmill kecil, geram titanium sehalus benang cepat memercik jika ada penumpukan di sudut kantong tanpa hembusan udara. Latihan: sebutkan perbedaan penanganan kebakaran geram titanium vs kebakaran oli mesin.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan limbah B3 pabrik dirangkum pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 11.D dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan APAR air atau CO<sub>2</sub> biasa untuk memadamkan kobaran api geram titanium.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pemantauan keausan cepat dan pencegahan kerusakan benda mahal</h3></summary>
  <p><strong>Catatan:</strong> Melindungi komponen kedirgantaraan bernilai tinggi dari cacat mendadak akibat pahat patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang batas penggantian pahat berbasis waktu/lintasan konservatif dan pemantauan beban arus spindel pada komponen ISO S [S-1].</p>
  <h4>Poin bahasan</h4><p>Tanda lonjakan beban spindel (spindle load meter); nilai batas keausan <em>VB</em> = 0,2–0,3 mm; pencatatan umur pahat historis per batch bahan [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>I<sub>spindel</sub></em>: persentase beban arus/torsi spindel pada layar CNC (%) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan ambang alarm beban: bila arus spindel naik lebih dari 15–20% dari nilai awal pahat baru pada lintasan identik, hentikan dan inspeksi tepi potong segera [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: casing mesin jet Inconel senilai puluhan juta rupiah menggunakan pemantauan lonjakan beban spindel otomatis yang menghentikan siklus bila torsi melewati 118% baseline. Latihan: jelaskan mengapa komponen ISO S tidak boleh menunggu pahat patah baru diganti.</p>
  <h4>Batas Cakupan</h4><p>Sistem sensor getaran IoT industri penuh dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 14; mengantar ke pemesinan 5-sumbu simultan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan seluruh batch titanium dengan satu pahat tanpa menetapkan batas waktu/lintasan penggantian.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Pemesinan HSM 5-Sumbu Simultan dan Permukaan Bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi kemiringan pahat (tilt/lead), kelancaran gerak sumbu putar, serta barrel cutter untuk produktivitas tinggi.</p>
  <details>
  <summary><h3>A. Penggunaan sudut lead dan tilt untuk menghindari titik nol ballnose</h3></summary>
  <p><strong>Catatan:</strong> Memiringkan pahat 10°–20° agar sisi potong aktif selalu memiliki kecepatan potong tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan diameter efektif <em>D<sub>eff</sub></em> dan kualitas permukaan ketika ballnose dimiringkan terhadap normal permukaan [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Sudut <em>lead</em> (condong ke arah gerak) vs <em>tilt</em> (condong ke samping); hilangnya zona gesek pusat bola; pengurangan gaya tekan aksial; peningkatan umur pahat [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>β<sub>lead</sub></em>: sudut kemiringan arah gerak (°); <em>α<sub>tilt</sub></em>: sudut kemiringan lateral (°) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan kemiringan 15° pada ballnose <em>R</em> = 5 mm (Ø10 mm), titik kontak bergeser keluar sehingga <em>D<sub>eff</sub></em> meningkat drastis dibanding operasi vertikal <em>a<sub>p</sub></em> = 0,2 mm [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada finishing sudut turbin, kemiringan <em>β<sub>lead</sub></em> = 15° membuat kecepatan potong titik kontak naik lebih dari 2× dan menghilangkan goresan buram di puncak kontur. Latihan: pilih arah kemiringan untuk menghindari tabrakan holder pada dinding dalam.</p>
  <h4>Batas Cakupan</h4><p>Kinematika matriks transformasi 5-sumbu penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 4.C dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan sudut tilt berubah-ubah terlalu ekstrem sehingga sumbu putar A/C melambat drastis dan meninggalkan garis dwell.</p>
  </details>
  <details>
  <summary><h3>B. Pahat barrel/circle-segment untuk step-over lebar dan finishing kilat</h3></summary>
  <p><strong>Catatan:</strong> Memakai radius kurva sisi sangat besar (R50–R1.000 mm) guna memangkas waktu finishing hingga 80%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tinggi scallop dan waktu siklus finishing antara ballnose konvensional versus barrel cutter / tangent barrel [S-3].</p>
  <h4>Poin bahasan</h4><p>Geometri segmen lingkaran (conical, lens, oval, tangent barrel); syarat ketat akurasi sudut 5-sumbu; ketergantungan pada kekakuan sumbu putar [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>eff</sub></em>: jari-jari lengkung sisi barrel cutter (mm), sering kali 50–1.000 mm dibanding <em>R</em> = 5–10 mm pada ballnose [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan rumus pendekatan <em>h<sub>cusp</sub></em> ≈ <em>a<sub>e</sub></em>² / (8<em>R<sub>eff</sub></em>), menaikkan <em>R<sub>eff</sub></em> dari 5 mm (ballnose) ke 250 mm (barrel) memungkinkan step-over <em>a<sub>e</sub></em> naik √50 ≈ 7,1× untuk kekasaran sama [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: finishing bilah impeller dengan target <em>h<sub>cusp</sub></em> = 2 µm memerlukan <em>a<sub>e</sub></em> = 0,28 mm pada ballnose Ø10 mm (<em>R</em>=5 mm), sedangkan barrel cutter <em>R<sub>eff</sub></em> = 250 mm cukup dengan <em>a<sub>e</sub></em> = 2,0 mm (waktu turun ~85%) [S-3]. Latihan: hitung <em>a<sub>e</sub></em> untuk <em>R<sub>eff</sub></em> = 100 mm dan target <em>h<sub>cusp</sub></em> = 1 µm.</p>
  <h4>Batas Cakupan</h4><p>Pemrograman CAM khusus circle-segment tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 12.B dan 15.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan barrel cutter pada mesin 5-sumbu dengan akurasi sudut putar rendah sehingga menimbulkan garis undakan antar lintasan.</p>
  </details>
  <details>
  <summary><h3>C. Dinamika sumbu putar (A/B/C), RTCP, dan kecepatan umpan invers waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kecepatan ujung pahat konstan ketika sumbu linear dan putar bergerak bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran RTCP/TCPM (G43.4) dan mode umpan invers waktu (G93) guna mencegah lonjakan pemakanan di mesin 5-sumbu [S-1].</p>
  <h4>Poin bahasan</h4><p>Kompensasi titik pusat pahat real-time (RTCP); bahaya mode G94 pada gerak rotasi murni; stabilitas kecepatan G93 (1/menit); batas rpm sumbu meja trunnion [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>RTCP (<em>Rotated Tool Center Point</em>): kompensasi otomatis titik kontak ujung pahat; G93: mode feedrate invers waktu (<em>F</em> = 1 / waktu_blok_menit) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada blok gerak gabungan XYZ + A/C sejauh jarak ujung pahat Δ<em>s</em> dengan target <em>v<sub>f</sub></em>, nilai G93 adalah <em>F</em> = <em>v<sub>f</sub></em> / Δ<em>s</em> (menit⁻¹) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok sejauh 2,0 mm dengan target kecepatan ujung pahat 1.000 mm/menit membutuhkan <em>F</em> = 500 menit⁻¹ pada mode G93 agar waktu tempuh tepat 0,002 menit (0,12 s). Latihan: mengapa G94 gagal menjaga <em>v<sub>f</sub></em> konstan saat sumbu A berputar?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi kinematik pivot mesin 5-sumbu dibahas ringkas di Subbab 15.F.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 8.C (look-ahead CNC).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas kecepatan sudut (°/menit) sumbu meja trunnion sehingga motor rotasi menjadi leher botol siklus.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan tabrakan (collision avoidance) dan deteksi singularitas</h3></summary>
  <p><strong>Catatan:</strong> Menangani gerakan berbalik cepat 180° saat sumbu pahat melewati titik kutub (pole/singularity).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali zona singularitas pada mesin tipe head-head maupun trunnion dan menyusun strategi penghindaran di CAM [S-1].</p>
  <h4>Poin bahasan</h4><p>Konsep titik singularitas (<em>A</em> = 0° atau <em>B</em> = 0°); lonjakan kecepatan sumbu C 180° seketika; strategi tilt kecil 1°–2° menjauhi kutub; verifikasi holder dan bodi meja [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Singularitas: konfigurasi sumbu di mana satu derajat kebebasan rotasi kehilangan keunikan arah [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) identifikasi arah normal permukaan sejajar sumbu rotasi primer; (2) beri sedikit sudut tilt penyangga atau aktifkan linearisasi singularitas di post-processor; (3) periksa simulasi penuh model 3D mesin [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan datar sedikit cekung tepat di bawah sumbu C membuat meja berputar 180° dalam 0,3 detik dan meninggalkan bekas melingkar; memberi batas tilt minimal 3° menghilangkannya. Latihan: sebutkan dua komponen yang paling sering tertabrak pada setup 5-sumbu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain simulasi kinematik berbasis OpenGL.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8.E dan 15.C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mensimulasikan pahat terhadap benda kerja tanpa memuat model 3D ragum, meja putar, dan rumah spindel.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan pemesinan 3+2 indexed vs 5-sumbu simultan untuk produktivitas</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi tersederhana yang tetap menjamin kekakuan dan akses geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kapan penguncian sumbu putar (3+2) lebih cepat, lebih kaku, dan lebih aman daripada gerak 5-sumbu simultan [S-1].</p>
  <h4>Poin bahasan</h4><p>Rem sumbu putar terkunci pada 3+2 memberi kekakuan tinggi; pemrograman lebih sederhana dan aman dari singularitas; 5-sumbu simultan wajib hanya untuk permukaan terpuntir kontinu [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>3+2 (<em>positional 5-axis</em>): orientasi sumbu putar dikunci selama pemotongan 3 sumbu berlangsung [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan keputusan: jika fitur dapat dijangkau dari satu arah orientasi tetap dengan pahat lebih pendek, pilih 3+2; pakai 5-sumbu simultan hanya bila dinding melengkung majemuk (impeller, blisk, cetakan bebas) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kantong miring pada manifold otomotif dikerjakan 2× lebih cepat dengan 3+2 memakai endmill pendek kaku dibanding 5-sumbu simultan. Latihan: pilihkan 3+2 atau simultan untuk pembuatan lubang miring 45°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem paletisasi otomatis untuk mesin 5-sumbu.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 15.C–15.D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan 5-sumbu simultan pada fitur prisma miring sederhana sehingga kehilangan kekakuan rem sumbu putar.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi akurasi pivot dan kompensasi kesalahan kinematik 5-sumbu</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sambungan lintasan dari berbagai sudut tetap presisi dalam kisaran mikron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji verifikasi pivot dengan bola referensi (master ball) dan probe sentuh sebelum memproduksi komponen presisi tinggi [S-1].</p>
  <h4>Poin bahasan</h4><p>Konsep kesalahan offset pusat rotasi (pivot error); pengaruh ekspansi termal spindel pada posisi 5-sumbu; kalibrasi rutin mingguan/bulanan [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>e<sub>pivot</sub></em>: deviasi pusat rotasi aktual terhadap nilai teoretis kontroler (µm) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: (1) pasang bola referensi di atas meja; (2) ukur koordinat pusat bola dengan probe pada sudut A=0° dan A=±45°/90°; (3) perbarui parameter kinematik bila selisih melebihi toleransi produk [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan offset pivot 40 µm menciptakan garis undakan sangat jelas saat pahat berpindah dari pemotongan sisi A=+30° ke A=−30°. Latihan: kapan pengecekan bola referensi wajib diulang?</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi ballbar ISO 10791-6 lengkap tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 15; mengantar ke pemesinan mikro Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kalibrasi pabrik mesin 5-sumbu berlaku selamanya tanpa verifikasi ulang setelah tabrakan ringan atau perubahan musim.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Mikro-Pemesinan (Micro-Milling) Berkecepatan Ekstrem</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani pemotongan dengan diameter pahat di bawah 1 mm pada kecepatan spindel 30.000–60.000 rpm.</p>
  <details>
  <summary><h3>A. Efek ukuran (size effect) dan ketebalan geram minimum (h_min)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pemotongan tidak terjadi bila pemakanan lebih kecil dari radius tepi pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan antara radius tepi potong (<em>r<sub>n</sub></em>), ketebalan geram minimum (<em>h<sub>min</sub></em>), dan fenomena plowing/rubbing pada endmill mikro [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Skala diameter 0,1–1,0 mm; <em>r<sub>n</sub></em> tetap (~2–5 µm) tidak mengecil sebanding diameter; transisi pemotongan geser ke plowing/elastik [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>h<sub>min</sub></em> ≈ (0,25–0,40) × <em>r<sub>n</sub></em> (µm): ketebalan geram minimum untuk terjadinya penyayatan stabil [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan <em>f<sub>z</sub></em> (setelah efek penipisan geram radial) lebih besar dari <em>h<sub>min</sub></em>. Dengan <em>r<sub>n</sub></em> = 3 µm, target <em>h<sub>ex</sub></em> aman berada di atas 1,5 µm [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikro-endmill Ø0,4 mm dengan <em>r<sub>n</sub></em> = 3 µm yang dijalankan pada <em>f<sub>z</sub></em> = 0,001 mm hanya menggosok permukaan hingga cepat patah; menaikkan ke <em>f<sub>z</sub></em> = 0,004 mm menghasilkan geram bersih. Latihan: hitung batas bawah <em>h<sub>min</sub></em> untuk <em>r<sub>n</sub></em> = 4 µm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proses fabrikasi MEMS atau laser femtosecond.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan <em>f<sub>z</sub></em> menjadi terlalu mikroskopis karena takut mematahkan pahat kecil, yang justru memicu gesekan dan patah lelah.</p>
  </details>
  <details>
  <summary><h3>B. Tuntutan run-out sub-mikron dan spindel 40.000–100.000 rpm</h3></summary>
  <p><strong>Catatan:</strong> Mengapa run-out 3 µm sudah cukup menghancurkan beban seimbang pada pahat 2-flute Ø0,5 mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketimpangan beban gigi akibat run-out radial TIR terhadap pemakanan per gigi <em>f<sub>z</sub></em> pada pemesinan mikro [S-4].</p>
  <h4>Poin bahasan</h4><p>Pemilihan spindel udara/bantalan keramik ultra-cepat; pemegang HSK-E25/E32; verifikasi keseimbangan G1.0; efek TIR ≥ <em>f<sub>z</sub></em> (hanya satu gigi yang bekerja) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ketimpangan beban ≈ TIR / <em>f<sub>z</sub></em> [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat emas mikro-milling: TIR wajib kurang dari 0,3–0,5 × <em>f<sub>z</sub></em> (umumnya ≤1–2 µm di ujung pahat) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada <em>f<sub>z</sub></em> = 4 µm/gigi, bila TIR = 5 µm maka satu gigi memotong 8 µm (beban ganda hingga patah) sementara gigi kedua menggosok di udara. Latihan: tentukan batas TIR untuk operasi <em>f<sub>z</sub></em> = 6 µm/gigi.</p>
  <h4>Batas Cakupan</h4><p>Rincian rumus ISO 21940-11 merujuk langsung ke Subbab 3.D.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 3.B dan 3.D.</p>
  <h4>Kesalahan umum</h4><p>Mengukur run-out di tangkai collet bukan di dekat ujung potong pahat mikro.</p>
  </details>
  <details>
  <summary><h3>C. Sensor pemantauan putus pahat (laser tool setter & acoustic emission)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi patahnya pahat Ø0,2 mm yang tidak terdengar maupun terlihat di balik kaca mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan siklus pemeriksaan panjang pahat otomatis dengan laser non-kontak serta prinsip pemantauan emisi akustik [S-1].</p>
  <h4>Poin bahasan</h4><p>Ketidakmampuan probe mekanik kontak (dapat mematahkan pahat mikro); sensor laser sinar mikro; pemantauan suara ultrasonik (AE) selama proses [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>AE (<em>Acoustic Emission</em>): gelombang elastis frekuensi tinggi (100 kHz–1 MHz) akibat retak/pemotongan mikro [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan cek laser otomatis setiap pergantian fitur kritis atau tiap 5–10 menit pemotongan; tetapkan toleransi patah ±5–10 µm panjang Z [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikro-endmill Ø0,3 mm patah di lubang ke-12 dari 100 lubang; laser tool setter menghentikan siklus segera setelah lubang ke-15 sehingga tidak merusak 85 lubang sisanya. Latihan: jelaskan mengapa probe sentuh pegas berbahaya untuk pahat Ø0,2 mm.</p>
  <h4>Batas Cakupan</h4><p>Integrasi sistem IIoT pabrik dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Baru memeriksa kondisi pahat mikro di akhir seluruh batch setelah ratusan komponen gagal.</p>
  </details>
  <details>
  <summary><h3>D. Strategi jalur potong dan kedalaman aksial dangkal untuk mikro-pahat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar gaya lentur tidak mematahkan batang pahat yang rapuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan parameter awal <em>a<sub>p</sub></em> (5–15% <em>D<sub>c</sub></em>), <em>a<sub>e</sub></em> (30–50% <em>D<sub>c</sub></em> atau trokoidal), dan lintasan masuk bertahap untuk mikro-milling [S-3].</p>
  <h4>Poin bahasan</h4><p>Beda strategi makro vs mikro (tidak bisa <em>a<sub>p</sub></em> = 2×<em>D<sub>c</sub></em> pada bahan keras); penggunaan pendinginan kabut halus MQL agar tekanan air tidak mematahkan pahat [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>L<sub>flute</sub></em>: panjang alur bebas efektif; rasio <em>a<sub>p</sub></em>/<em>D<sub>c</sub></em> [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman awal untuk baja keras dengan Ø0,5 mm: <em>a<sub>p</sub></em> = 0,03–0,05 mm, masuk heliks sangat landai (0,5°–1°), dan semprotan kabut halus tekanan rendah [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikro-kantong pada cetakan konektor elektronik Ø0,5 mm menggunakan <em>a<sub>p</sub></em> = 0,04 mm dengan laju konstan tanpa berhenti dan MQL lembut. Latihan: mengapa semprotan banjir bertekanan tinggi dapat melenturkan pahat Ø0,2 mm?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proses mikro-EDM.</p>
  <h4>Keterkaitan</h4><p>Adaptasi khusus dari Bab 7 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengaplikasikan rasio <em>a<sub>p</sub></em> = 2×<em>D<sub>c</sub></em> dari milling trokoidal makro langsung ke endmill Ø0,3 mm.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan, penyimpanan, dan inspeksi optik alat potong mikro</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan tepi potong bahkan sebelum pahat terpasang di spindel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur penanganan pinset/bantalan, pembersihan ultrasonik, dan verifikasi mikroskop optik 100× pada perkakas mikro [S-1].</p>
  <h4>Poin bahasan</h4><p>Kerapuhan ekstrem akibat sentuhan jari atau meja baja; kode warna ukuran; pencatatan umur pahat per menit atau jumlah lubang [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbesaran optik inspeksi mikro: 50×–200× untuk mengidentifikasi chipping sub-10 µm [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) angkat hanya bagian tangkai; (2) periksa tepi potong di bawah mikroskop sebelum pemasangan; (3) dokumentasikan hasil run-out dan nomor lot pahat [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: endmill Ø0,25 mm yang terjatuh 2 cm ke meja logam kehilangan sudut ujungnya yang hanya terlihat melalui mikroskop 100×. Latihan: buat checklist 4 poin penerimaan pahat mikro baru.</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 16; mengantar ke kualitas permukaan dan integritas Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi manajemen perkakas Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh ujung potong mikro dengan kain lap kasar atau jari telanjang untuk memastikan ketajamannya.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Integritas Permukaan, Kekasaran, dan Kontrol Kualitas HSM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah dampak kecepatan tinggi terhadap kekasaran <em>R<sub>a</sub></em>/<em>R<sub>z</sub></em>, tegangan sisa, dan inspeksi geometris.</p>
  <details>
  <summary><h3>A. Parameter kekasaran permukaan (Ra, Rz) dan hubungannya dengan fz dan ae</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi tekstur permukaan dari kinematika jejak pahat secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kekasaran teoretis <em>R<sub>t</sub></em>/<em>R<sub>a</sub></em> pada face/peripheral milling dan menjelaskan mengapa hasil aktual selalu lebih tinggi [S-1].</p>
  <h4>Poin bahasan</h4><p>Rumus kekasaran kinematik; pengaruh getaran, run-out, BUE, dan gesekan balik tepi belakang; beda profil <em>R<sub>a</sub></em> (rata-rata) vs <em>R<sub>z</sub></em> (puncak-lembah) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>R<sub>a</sub></em>: kekasaran rata-rata aritmetis (µm); <em>R<sub>z</sub></em>: rata-rata tinggi puncak ke lembah (µm); <em>f<sub>z</sub></em>: pemakanan per gigi (mm/gigi) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan peripheral milling ujung lurus: <em>h<sub>cusp</sub></em> ≈ <em>f<sub>z</sub></em>² / (4<em>D<sub>c</sub></em>); untuk ballnose: <em>h<sub>cusp</sub></em> ≈ <em>a<sub>e</sub></em>² / (8<em>R</em>) [S-1][S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada face milling dengan insert wiper atau ballnose <em>R</em>=5 mm, menggandakan <em>a<sub>e</sub></em> akan melipatgandakan <em>h<sub>cusp</sub></em> menjadi 4× lebih besar. Latihan: hitung rasio perubahan <em>h<sub>cusp</sub></em> jika <em>a<sub>e</sub></em> diturunkan 50%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metrologi interferometri optik nanometer.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 12.B; dasar evaluasi cacat Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>R<sub>a</sub></em> rendah otomatis berarti bebas dari goresan dalam lokal (yang sebenarnya hanya tertangkap nilai <em>R<sub>z</sub></em> atau <em>R<sub>max</sub></em>).</p>
  </details>
  <details>
  <summary><h3>B. Integritas lapisan bawah permukaan: tegangan sisa dan white layer</h3></summary>
  <p><strong>Catatan:</strong> Menilai kerusakan metalurgi tak terlihat pada komponen kritis dirgantara dan medis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tegangan sisa tekan (menguntungkan umur lelah) dari tegangan tarik/white layer (berbahaya memicu retak lelah) pada HSM [S-2].</p>
  <h4>Poin bahasan</h4><p>Dominasi efek mekanis (menekan) vs termal (menarik); penyebab timbulnya white layer pada baja keras dan titanium dengan pahat aus; uji mikro-kekerasan penampang [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>white layer</em>: lapisan putih keras-getas hasil transformasi termal cepat di permukaan akibat pahat tumpul [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Mitigasi kerusakan integritas: (1) batasi keausan <em>VB</em> ≤ 0,2 mm untuk komponen kritis lelah; (2) jaga pendinginan stabil dan <em>h<sub>ex</sub></em> tidak rubbing; (3) audit metalografi berkala saat kualifikasi proses baru [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen poros turbin titanium yang tampak mengilap secara visual ditolak inspeksi karena pahat aus meninggalkan lapisan putih 15 µm bertegangan tarik. Latihan: jelaskan mengapa tegangan sisa tekan meningkatkan umur lelah komponen.</p>
  <h4>Batas Cakupan</h4><p>Pengujian difraksi sinar-X (XRD) tidak dibahas secara rinci.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 14 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan komponen kritis hanya berdasarkan kekasaran visual <em>R<sub>a</sub></em> tanpa memantau batas keausan pahat akhir.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi in-machine probing untuk kompensasi ukuran real-time</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sensor sentuh di spindel untuk menghemat waktu bongkar-pasang ke CMM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang siklus pengukuran dalam mesin (in-process probing) guna mengoreksi offset aus pahat dan posisi datum otomatis [S-1].</p>
  <h4>Poin bahasan</h4><p>Pengukuran datum awal sebelum roughing; pengukuran dinding/lubang pasca semi-finishing; pembaruan otomatis tabel tool wear offset; batasan akurasi termal mesin [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>δ<sub>offset</sub></em> = (<em>d<sub>target</sub></em> − <em>d<sub>ukur</sub></em>) / 2: penyesuaian offset radius pahat dari selisih diameter lubang [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 3 tahap: (1) ukur datum saat mesin stabil termal; (2) lakukan semi-finishing dengan stok 0,1 mm; (3) probe dimensi kritis, koreksi wear offset bila selisih lebih dari 5 µm, lalu jalankan finishing [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang bantalan Ø50 H7 (+0,025/0) terukur 49,990 mm setelah semi-finishing; probe mengoreksi offset radius pahat sebesar +0,005 mm untuk finishing akurat di tengah toleransi. Latihan: mengapa hasil probe tidak boleh menggantikan CMM sepenuhnya?</p>
  <h4>Batas Cakupan</h4><p>Sintaks makro siklus probing pabrikan tertentu (Renishaw/Blum) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 12.E dan Subbab 15.F.</p>
  <h4>Kesalahan umum</h4><p>Mengukur dimensi menggunakan mesin itu sendiri untuk memverifikasi kesalahan geometris rangka mesin yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Analisis burr (gram sisa tepi) dan strategi deburring terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi atau menghilangkan proses pengikiran manual di akhir produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jenis burr (rollover, Poisson, tear) pada HSM dan menyusun strategi penghindaran lewat urutan lintasan atau chamfering otomatis [S-1].</p>
  <h4>Poin bahasan</h4><p>Pengaruh arah keluar pahat terhadap ukuran burr; keutamaan climb milling; pemakaian chamfer mill terprogram langsung di mesin (in-machine deburring) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Burr: tonjolan sisa logam tipis plastis di tepi benda kerja hasil proses pemotongan [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) atur lintasan sehingga pahat keluar memotong menuju stok yang masih ada bila memungkinkan; (2) ganti pahat sebelum tepi aus membulat; (3) tambahkan operasi chamfer 0,1–0,3 mm langsung setelah finishing [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti lintasan melintasi tepi luar dengan jalur keluar menyudut dan menambahkan operasi chamfer mill Ø6 mm memangkas 10 menit kerja deburring tangan per part. Latihan: sebutkan dampak pahat aus terhadap tinggi burr.</p>
  <h4>Batas Cakupan</h4><p>Teknologi deburring kimia/elektrokimia tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Membayar operator tambahan untuk mengikir burr yang sebenarnya bisa dicegah dengan sedikit perubahan jalur keluar CAM.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi kartu proses (setup sheet) standar HSM untuk keterulangan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kualitas batch ke-10 tetap setara dengan batch pertama meski berganti operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format lembar setup standar yang memuat seluruh parameter kritis HSM: holder, balancing, TIR, overhang, <em>v<sub>c</sub></em>, <em>f<sub>z</sub></em>, dan batas umur pahat [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Elemen wajib setup sheet HSM; foto penempatan klem dan nozel udara; catatan sweet spot rpm; tanda tangan verifikasi pra-operasi [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>L<sub>out</sub></em>: panjang tonjolan pahat terukur dari muka hidung holder (mm) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan lembar setup mengunci 5 parameter tak boleh diubah sembarangan: tipe holder, <em>L<sub>out</sub></em> maks, grade balancing (G2.5@rpm), batas TIR maks, dan jenis pendinginan [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan chatter pada batch ulangan terungkap terjadi karena operator kedua memasang overhang 12 mm lebih panjang dari kartu setup. Latihan: buat kolom ringkas 6 baris untuk kartu setup satu operasi trokoidal.</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 17; mengantar ke otomasi dan monitoring cerdas Bab 18.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 3.F dan 6.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis kode G-code dan diameter pahat tanpa mencatat panjang overhang serta tipe pemegang pahat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Otomasi, Pemantauan Kondisi, dan Industri 4.0 pada HSM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan sensor beban, sistem palet otomatis, dan pemeliharaan prediktif pada sel pemesinan kecepatan tinggi.</p>
  <details>
  <summary><h3>A. Pemantauan getaran dan beban spindel waktu nyata (real-time)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi awal chatter, aus pahat, atau ketidakseimbangan sebelum kerusakan fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemasangan sensor akselerometer, akuisisi data arus motor, serta pengaturan ambang alarm otomatis pada CNC [S-1][S-5].</p>
  <h4>Poin bahasan</h4><p>Pemantauan sinyal RMS getaran; spektrum FFT untuk identifikasi frekuensi chatter; ambang batas peringatan (warning) vs stop darurat (abort) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>RMS (<em>Root Mean Square</em>): nilai akar rata-rata kuadrat amplitudo getaran (m/s² atau g) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kalibrasi ambang: rekam baseline RMS selama 3 siklus normal dengan pahat baru, set peringatan pada +30% dan henti aman pada +60% atau saat lonjakan puncak mendadak [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor pada bantalan spindel mendeteksi kenaikan harmonik frekuensi bola bantalan sebelum terjadi kemacetan spindel berbiaya ratusan juta rupiah. Latihan: bedakan kenaikan RMS bertahap (aus pahat) vs lonjakan tiba-tiba (pahat patah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan firmware mikrokontroler sensor.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 6 dan Bab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Memasang ambang alarm terlalu ketat sehingga produksi terus berhenti palsu (false positive) dan membuat operator mematikan sensor.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian pemakanan adaptif (adaptive feed control)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur <em>v<sub>f</sub></em> otomatis berdasarkan beban spindel aktual secara langsung di mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis cara kerja sistem kontrol adaptif dalam menaikkan kecepatan saat potong ringan dan mengerem saat beban lonjak di sudut [S-1].</p>
  <h4>Poin bahasan</h4><p>Kelebihan untuk roughing stok cor/tempa tidak rata; penghematan waktu siklus 10–25%; batasan risiko penurunan terlalu rendah hingga memicu rubbing [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>v<sub>f,adapt</sub></em>: pemakanan aktual hasil koreksi batas beban torsi target (%) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan koridor pengaman: batas bawah <em>v<sub>f,min</sub></em> = 50% (mencegah rubbing) dan batas atas <em>v<sub>f,max</sub></em> = 130% dari program nominal [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemotongan blok tempa titanium yang ketebalan permukaannya tidak merata dipercepat 18% oleh adaptive feed control tanpa mematahkan pahat. Latihan: kapan adaptive feed harus dimatikan (finishing vs roughing)?</p>
  <h4>Batas Cakupan</h4><p>Algoritma kontrol PID internal tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 18.A.</p>
  <h4>Kesalahan umum</h4><p>Memakai adaptive feed control tanpa batas bawah aman pada baja tahan karat sehingga memicu work hardening saat stok menebal.</p>
  </details>
  <details>
  <summary><h3>C. Otomasi pergantian palet (APC) dan produksi tanpa awak (lights-out)</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan jam efektif spindel hingga di atas 6.000 jam per tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi peran sistem palet otomatis (APC), magasin pahat kapasitas besar, dan manajemen pahat duplikat (sister tooling) [S-1].</p>
  <h4>Poin bahasan</h4><p>Peningkatan rasio waktu potong terhadap waktu henti setup; fungsi sister tooling otomatis saat umur pahat habis; syarat evakuasi geram dan pendingin otomatis [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>OEE (<em>Overall Equipment Effectiveness</em>) = Ketersediaan × Kinerja × Kualitas [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jam spindel tahunan: operasi 1 shift manual (~1.600 jam/tahun) vs sel APC lights-out 3 shift (~5.500–6.500 jam/tahun) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang magasin 120 pahat dan palet 6 stasiun memungkinkan mesin menyelesaikan batch akhir pekan secara otonom dengan pergantian sister tool otomatis. Latihan: hitung dampak kenaikan Ketersediaan dari 50% ke 80% pada OEE.</p>
  <h4>Batas Cakupan</h4><p>Perancangan sel robotika industri multi-mesin tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 17.E dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan lights-out tanpa pemantauan patah pahat dan kapasitas bak penampung geram yang memadai.</p>
  </details>
  <details>
  <summary><h3>D. Konsep digital twin dan simulasi prediktif sebelum pemesinan nyata</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan uji coba (trial-and-error) berisiko tinggi dari mesin fisik ke ruang simulasi digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan manfaat model digital twin (kinematika mesin, gaya potong, dinamika SLD, dan prediksi stok) untuk mengurangi waktu setup komponen perdana [S-1].</p>
  <h4>Poin bahasan</h4><p>Verifikasi waktu siklus aktual vs prediksi kontroler; prediksi gaya dan defleksi sepanjang lintasan; integrasi database alat potong standar ISO 13399 [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Digital twin: representasi virtual tersinkronisasi dari mesin perkakas fisik beserta kondisi pahat dan benda kerja [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penerapan bertahap: (1) bangun model 3D kinematik akurat mesin dan ragum; (2) masukkan data aktual toolholder dan SLD; (3) uji coba dan optimasi waktu siklus di komputer sebelum mesin berputar [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: produsen cetakan memangkas waktu uji coba pertama (prove-out) di mesin 5-sumbu dari 4 jam menjadi 35 menit melalui verifikasi digital twin penuh. Latihan: sebutkan dua data penting agar prediksi waktu siklus akurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur cloud server industri.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 8.E dan Bab 15.D.</p>
  <h4>Kesalahan umum</h4><p>Membangun simulasi digital tanpa memperbarui nilai akselerasi dan batas jerk aktual mesin di lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan prediktif spindel dan pencatatan riwayat umur bantalan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan tak terduga pada komponen paling mahal di mesin HSM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal pemantauan tren getaran, suhu bantalan, dan arus motor sebagai dasar penjadwalan penggantian bantalan terencana [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Pengaruh ketidakseimbangan toolholder dan tabrakan ringan terhadap umur bantalan; pemantauan laju kebocoran pendingin spindel dan sistem udara-oli [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>MTBF</em>: waktu rata-rata antar kegagalan (jam); tren suhu bantalan Δ<em>T</em> terhadap baseline [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat data bulanan pada kecepatan tetap tanpa beban (misal 15.000 rpm selama 10 menit): suhu rumah bantalan, getaran RMS, dan arus diam; jadwalkan servis bila getaran naik lebih dari 2× baseline [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan bertahap getaran pada spindel 24.000 rpm terdeteksi 3 minggu sebelum bantalan terkunci sehingga penggantian dilakukan saat libur akhir pekan tanpa merusak jadwal pelanggan. Latihan: sebutkan 3 kebiasaan buruk yang paling cepat merusak bantalan HSM.</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 18; mengantar ke keselamatan kerja K3 Bab 19.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 2.B dan Bab 3.F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bunyi dengung halus baru pada spindel hanya karena hasil toleransi benda kerja kebetulan masih masuk batas.</p>
  </details>
</details>
<details>
<summary><h2>Bab 19: Keselamatan Kerja (K3) dan Mitigasi Risiko Energi Putar Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menegaskan aturan keselamatan wajib menghadapi energi kinetik spindel ekstrem, serpihan panas, debu halus, dan kebisingan.</p>
  <details>
  <summary><h3>A. Energi kinetik rotasi dan standar kaca pengaman kabin mesin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besarnya energi kinetik toolholder yang terlempar jika penguncian gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya gaya sentrifugal ekstrem dan pentingnya integritas polikarbonat pelindung kabin mesin HSM [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Degradasi polikarbonat oleh cairan pendingin dan umur pakai (disarankan ganti berkala sesuai manual pabrik); larangan mem-bypass interlock pintu; batas rpm aman [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>E<sub>k</sub></em> = ½ × <em>I<sub>rot</sub></em> × <em>ω</em>² (Joule): energi kinetik rotasi rakitan pemegang pahat [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena <em>E<sub>k</sub></em> proporsional <em>ω</em>², menaikkan kecepatan putar dari 10.000 ke 30.000 rpm meningkatkan energi bahaya sebesar 9× lipat [S-1][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelepasan serpihan pahat karbida pada 30.000 rpm setara dengan proyektil berkecepatan tinggi sehingga kaca retak/keruh wajib segera diganti sebelum mesin dipakai kembali. Latihan: hitung rasio energi kinetik antara 12.000 dan 24.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Standar uji tembak kaca pabrikan (ISO 23125) tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3.F dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengganjal sakelar interlock pintu agar bisa mengintip pemotongan berkecepatan tinggi secara langsung.</p>
  </details>
  <details>
  <summary><h3>B. Perlindungan pernapasan terhadap kabut pendingin, MQL, dan debu mikro</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan paparan jangka panjang aerosol minyak dan partikel logam/komposit halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kebutuhan ekstraktor kabut (mist collector) dan filter HEPA lokal sesuai jenis operasi HSM [S-2].</p>
  <h4>Poin bahasan</h4><p>Risiko inhalasi kabut emulsi/MQL di ruang tertutup; debu konduktif/abrasif grafit dan CFRP; jeda pembersihan sebelum membuka pintu kabin mesin [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>PEL/NAB: batas pajanan udara tempat kerja; filter HEPA: penyaring partikel efisiensi sangat tinggi [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) pastikan mist collector menyala sebelum siklus MQL/emulsi dimulai; (2) beri jeda 15–30 detik setelah siklus selesai sebelum membuka pintu penuh; (3) periksa indikator penyumbatan filter tiap minggu [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan unit mist collector efisiensi tinggi menghilangkan bau kabut oli di sekitar sel CNC Aluminium dan mencegah lantai menjadi licin. Latihan: sebutkan perbedaan bahaya debu besi cor vs kabut MQL.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji spirometri medis pekerja.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 10.C dan Bab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Membuka pintu kabin tepat saat spindel berhenti sementara awan kabut oli pekat masih memenuhi bagian dalam ruang mesin.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi kebisingan frekuensi tinggi dan perlindungan pendengaran</h3></summary>
  <p><strong>Catatan:</strong> Menangani kebisingan nyaring lintasan gigi tinggi yang merusak pendengaran operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tingkat kebisingan (dBA) pemotongan HSM/chatter dan menetapkan kewajiban APD telinga serta perawatan peredam kabin [S-1].</p>
  <h4>Poin bahasan</h4><p>Paparan nada frekuensi tinggi 1–4 kHz pada <em>f<sub>t</sub></em> tinggi; kebisingan kompresor nozel udara kering; batas pajanan 85 dBA untuk shift 8 jam [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>dBA: skala tingkat tekanan suara terbobot-A; NRR: peringkat pengurangan kebisingan alat pelindung telinga [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila pengukuran noise meter di dekat posisi operator melebihi 85 dBA terus-menerus, wajibkan earplug/earmuff terverifikasi dan periksa kebocoran karet segel pintu kabin [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti nozel udara standar dengan nozel peredam bising menurunkan kebisingan di samping mesin HSM sebesar 6–8 dBA sekaligus menghemat konsumsi udara tekan. Latihan: hitung pengurangan energi suara jika kebisingan turun 3 dBA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar desain akustik ruangan pabrik penuh.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan chatter nyaring berjam-jam tanpa mengenakan pelindung pendengaran maupun mengoreksi rpm.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan ergonomis, bahaya tepi tajam, dan penanganan geram panas</h3></summary>
  <p><strong>Catatan:</strong> Mencegah luka sayat, luka bakar, dan cedera punggung saat operasi bongkar-pasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan aman pembersihan geram spiral panas, pelepasan pahat tumpul/panas, serta pencegahan tersangkut sarung tangan pada poros berputar [S-1].</p>
  <h4>Poin bahasan</h4><p>Larangan keras mengenakan sarung tangan di dekat spindel/komponen berputar; pemakaian sarung tangan tahan sayat saat memasang/melepas pahat diam; penggunaan pengait geram [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>APD: alat pelindung diri; pengait geram (chip hook): alat bantu pembersihan jarak aman [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemisahan: (1) saat spindel berputar atau manual setup dekat sumbu aktif → lepas sarung tangan dan ikat rambut/pakaian longgar; (2) saat membersihkan geram diam atau mengganti pahat terlepas → gunakan sarung tangan tahan sayat dan kuas/vakum [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: luka bakar dan sayat sering terjadi saat operator menarik geram panas baja keras dengan tangan kosong atau lap tipis; penggunaan kait logam dan vakum menghilangkannya. Latihan: sebutkan bahaya meniup geram dengan pistol udara bertekanan tinggi ke arah wajah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelatihan ergonomi pengangkatan derek/hoist.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 11.D dan 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sarung tangan kain biasa saat membersihkan pahat atau meja ketika spindel masih dalam mode jog aktif.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa tanggap darurat dan keselamatan kebakaran Kelas D</h3></summary>
  <p><strong>Catatan:</strong> Memastikan operator siap bertindak benar dalam 10 detik pertama saat insiden terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol darurat untuk tabrakan spindel, pelepasan pahat, dan penyalaan geram magnesium/titanium [S-2].</p>
  <h4>Poin bahasan</h4><p>Tombol E-stop darurat; lokasi dan cara pakai APAR Kelas D (serbuk kering logam) vs CO<sub>2</sub>/ABC; isolasi energi LOTO saat inspeksi pasca-tabrakan [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO (<em>Lockout/Tagout</em>): prosedur penguncian sumber daya listrik/udara selama perbaikan atau inspeksi [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah saat kebakaran geram logam: (1) tekan E-stop dan tutup pintu kabin untuk membatasi oksigen bila aman; (2) gunakan hanya APAR Kelas D untuk menimbun bara (jangan semprot air!); (3) biarkan dingin penuh di dalam wadah logam sebelum dibersihkan [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simulasi tanggap darurat triwulanan melatih seluruh operator mengenali posisi tuas pemutus listrik utama dan tabung APAR Kelas D dalam hitungan detik. Latihan: buat peta lokasi 4 titik keamanan di sekeliling mesin HSM.</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 19; mengantar ke analisis biaya dan produktivitas Bab 20.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 11.D dan 14.D.</p>
  <h4>Kesalahan umum</h4><p>Mencabut steker atau memadamkan api logam reaktif menggunakan air yang justru memicu reaksi eksotermik hebat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 20: Ekonomi, Produktivitas, dan Justifikasi Investasi HSM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung biaya per bagian, titik impas investasi mesin HSM, dan metrik efektivitas produksi nyata.</p>
  <details>
  <summary><h3>A. Struktur biaya per bagian (cost per part) pada proses HSM vs konvensional</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kelayakan finansial meski harga mesin dan perkakas HSM lebih mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total biaya produksi satu unit komponen dengan memisahkan biaya mesin, tenaga kerja, perkakas, dan proses sekunder [S-1].</p>
  <h4>Poin bahasan</h4><p>Rumus biaya per bagian; tarif per jam mesin (machine hour rate); penghematan besar akibat eliminasi EDM atau pemolesan manual; biaya penolakan cacat (scrap rate) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>C<sub>part</sub></em> = (<em>C<sub>m</sub></em> × <em>t<sub>total</sub></em>) + (<em>C<sub>t</sub></em> × <em>t<sub>cut</sub></em> / <em>T</em>) + <em>C<sub>sec</sub></em> (USD atau Rp/unit) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi seluruh rantai proses: bandingkan total biaya mulai dari balok bahan hingga komponen lulus QC akhir, bukan hanya harga per biji insert karbida [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perkakas HSM lebih mahal 40% per buah tetapi memotong waktu siklus dari 40 menit menjadi 18 menit dan menghapus 15 menit poles manual pada tarif mesin Rp400.000/jam → hemat biaya total ~Rp225.000/unit. Latihan: hitung penghematan per batch 200 unit.</p>
  <h4>Batas Cakupan</h4><p>Model optimasi kecepatan potong biaya minimum Taylor telah dibahas lengkap di Blueprint Buku 75.md.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1.D dan Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih perkakas termurah per buah tanpa memperhitungkan dampaknya terhadap waktu siklus mesin dan jam kerja poles manual.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan payback period dan BEP investasi spindel/mesin HSM</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan pembelian mesin HSM baru, toolholder HSK, atau perangkat lunak CAM adaptif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung periode pengembalian modal (payback period) dan titik impas volume produksi untuk peningkatan teknologi pemesinan [S-1].</p>
  <h4>Poin bahasan</h4><p>Biaya investasi awal (CAPEX: mesin, fondasi, chiller, CAM, toolholder, pelatihan); arus kas penghematan tahunan bersih (OPEX); utilisasi mesin [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>Payback</em> = Investasi Awal / Penghematan Bersih Tahunan (tahun) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji skenario konservatif: hitung payback pada tingkat utilisasi 60% maupun 80% untuk memastikan investasi tetap aman saat order melandai [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: upgrade paket software CAM adaptif + toolholder shrink-fit seharga Rp250 juta yang menghemat 1,5 jam/hari (375 jam/tahun) dengan tarif Rp400.000/jam menghasilkan penghematan Rp150 juta/tahun → payback ≈ 1,67 tahun. Latihan: hitung payback bila penghematan 2 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Analisis nilai sekarang bersih (NPV) dan perpajakan korporasi tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 20.A.</p>
  <h4>Kesalahan umum</h4><p>Membeli mesin HSM berkapasitas besar lalu membiarkannya hanya bekerja 3 jam sehari dengan beban setup konvensional.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur dan memangkas waktu non-produktif (setup, ATC, pemrograman)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip bahwa penghematan terbesar sering kali berada di luar waktu potong aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis komposisi waktu siklus total (cutting vs air-cut vs setup vs ATC) guna menemukan potensi perbaikan terbesar [S-1].</p>
  <h4>Poin bahasan</h4><p>Penerapan prinsip SMED (Single-Minute Exchange of Die) pada fixture; presetting pahat di luar mesin (offline tool presetter); pemanfaatan quick-change zero-point clamping [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>η<sub>spindle</sub></em> = (<em>t<sub>cut</sub></em> / <em>t<sub>total_shift</sub></em>) × 100%: rasio pemanfaatan spindel efektif [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi leher botol: jika mesin hanya memotong 30% dari jam shift, memangkas waktu setup 50% jauh lebih menguntungkan daripada menaikkan <em>v<sub>c</sub></em> sebesar 15% [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem zero-point clamping memangkas waktu bongkar-pasang ragum antar job dari 25 menit menjadi 3 menit (hemat 22 menit setiap pergantian produk). Latihan: hitung kenaikan jam potong per hari jika ada 4 kali pergantian job.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan sistem Kanban pabrik secara luas.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan anggaran besar untuk menaikkan kecepatan potong 10% sambil membiarkan mesin berhenti 2 jam per hari menunggu program CAM.</p>
  </details>
  <details>
  <summary><h3>D. Analisis konsumsi energi spesifik (SEC) pada pemesinan berkecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menilai efisiensi listrik spindel, chiller, kompresor udara, dan pompa pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi spesifik per cm³ material yang dilepas (<em>SEC</em>) serta manfaat pemendekan waktu siklus terhadap beban dasar (base load) mesin [S-1].</p>
  <h4>Poin bahasan</h4><p>Komponen daya tetap (chiller, kontroler, hidrolik, mist collector) vs daya variabel (pemotongan); efisiensi penghematan daya melalui waktu siklus lebih singkat [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>SEC</em> = <em>E<sub>total</sub></em> / <em>V<sub>removed</sub></em> (kWh/cm³ atau J/mm³): konsumsi energi spesifik [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Meskipun daya potong naik saat HSM, karena waktu nyala pompa/chiller berkurang drastis akibat siklus lebih cepat, total <em>SEC</em> sering kali turun 15–30% [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin dengan base load 5 kW + daya potong 3 kW selama 30 menit mengonsumsi 4,0 kWh; jika HSM menaikkan daya potong ke 5 kW tetapi selesai dalam 18 menit, total energi hanya 3,0 kWh (hemat 25%). Latihan: hitung penghematan listrik per 1.000 part.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit tarif harmonik jaringan listrik PLN/industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 20.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemesinan cepat selalu boros listrik tanpa memperhitungkan energi tetap peralatan pendukung per jam.</p>
  </details>
  <details>
  <summary><h3>E. Metrik KPI bulanan dan budaya peningkatan berkelanjutan bengkel HSM</h3></summary>
  <p><strong>Catatan:</strong> Menjaga performa sel HSM tetap optimal dalam jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dasbor 5 indikator kunci (KPI) bengkel HSM: OEE, scrap rate, biaya pahat per jam, waktu setup rata-rata, dan MTBF spindel [S-1].</p>
  <h4>Poin bahasan</h4><p>Tinjauan rutin kartu setup; evaluasi ulang sweet spot dan parameter setiap hadir generasi pahat baru; pelatihan berkelanjutan operator [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>KPI: <em>Key Performance Indicator</em> terukur yang dipantau berkala per mesin [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit bulanan: bandingkan aktual vs target tiap KPI, pilih satu penghambat utama (Pareto), terapkan uji terkontrol satu variabel, lalu kunci di SOP terbaru [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemantauan bulanan menemukan 1 mesin HSM mengalami scrap 2,5% akibat keterlambatan penggantian collet aus; penetapan jadwal ganti preventif memotong scrap di bawah 0,4%. Latihan: tentukan target realistis untuk 3 KPI awal bengkel baru.</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 20; mengantar ke peta jalan implementasi praktis Bab 21.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 18 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan data produksi berbulan-bulan di spreadsheet tanpa pernah menindaklanjuti penyimpangan utama.</p>
  </details>
</details>
<details>
<summary><h2>Bab 21: Peta Jalan Implementasi dan Studi Kasus Terpadu HSM</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum langkah bertahap transisi dari bengkel konvensional menuju HSM serta matriks troubleshooting terpadu.</p>
  <details>
  <summary><h3>A. Tahap audit kesiapan mesin, toolholder, dan kompetensi tim</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan langkah pertama sebelum membeli peralatan baru atau menaikkan parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan audit kesiapan 5 aspek (spindel, kontroler CNC, toolholder/balancing, perangkat CAM, dan pemahaman K3/operator) sebelum menerapkan HSM [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Checklist kemampuan rpm/torsi/akselerasi; uji waktu proses blok NC; evaluasi kondisi TIR dan balance grade; identifikasi kesenjangan pelatihan tim [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>Readiness score</em>: penilaian kesiapan teknis per area untuk menentukan prioritas investasi bertahap [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan audit: (1) periksa data teknis spindel dan batas <em>d<sub>m</sub>·n</em>; (2) ukur TIR tiap holder utama; (3) uji kemampuan look-ahead kontroler dengan program kontur uji; (4) dokumentasikan gap pelatihan [S-1][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah bengkel menengah mendapati mesin lamanya belum mendukung 20.000 rpm, tetapi dengan upgrade software CAM adaptif dan holder shrink-fit sudah mampu memangkas waktu roughing 35%. Latihan: susun 4 prioritas audit untuk mesin vertikal 12.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengadaan mesin impor atau pembiayaan leasing.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 20; mendasari Subbab 21.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli paket pahat HSM mahal tanpa memastikan kontroler mesin sanggup membaca segmen pendek tanpa tersendat.</p>
  </details>
  <details>
  <summary><h3>B. Rencana uji coba terkontrol (pilot project) pada satu komponen unggulan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan manfaat HSM secara nyata dengan risiko gangguan produksi minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang protokol uji coba 30 hari pada satu komponen bernilai tinggi atau memiliki antrean terpanjang di bengkel [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Pengumpulan data baseline waktu siklus dan umur pahat; penerapan parameter konservatif terlebih dahulu lalu optimasi bertahap; pelibatan operator sejak awal [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p><em>Baseline</em>: catatan waktu, biaya, dan cacat terukur dari metode lama sebagai pembanding objektif [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal 4 minggu: M1 (pengukuran baseline & simulasi CAM); M2 (uji coba aman & cek keausan); M3 (optimasi sweet spot & kompensasi <em>f<sub>z</sub></em>); M4 (penguncian setup sheet & evaluasi ROI) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pilot project pada rumah pompa aluminium memangkas waktu siklus dari 52 menit menjadi 21 menit dalam 3 minggu dan segera diadopsi ke 12 komponen serupa. Latihan: sebutkan 3 alasan memilih komponen yang tepat untuk pilot project.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manajemen perubahan organisasi lintas departemen.</p>
  <h4>Keterkaitan</h4><p>Terkait Subbab 21.A.</p>
  <h4>Kesalahan umum</h4><p>Menguji HSM pertama kali pada komponen pesanan mendesak bertenggat sempit dan bernilai bahan sangat mahal.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus terpadu: cetakan injeksi baja H13 (52 HRC)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan strategi HFM, rest roughing, ballnose HSC, dan pendinginan udara tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur proses lengkap pembuatan rongga cetakan H13 52 HRC dari roughing hingga finishing siap rakit [S-2][S-3].</p>
  <h4>Poin bahasan</h4><p>Urutan operasi: HFM roughing (sebelum keras atau lunak) → perlakuan panas → rest roughing karbida/trokoidal → semi-finishing → finishing ballnose/barrel HSC kering udara tekan [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p><em>t<sub>stock</sub></em>: sisa stok bertahap; <em>h<sub>cusp</sub></em>: target puncak scallop ≤ 1 µm [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun lembar parameter tiap operasi (<em>D<sub>c</sub></em>, <em>v<sub>c</sub></em>, <em>f<sub>z</sub></em>, <em>a<sub>p</sub></em>, <em>a<sub>e</sub></em>, pendinginan, holder) lalu hitung perkiraan waktu total tiap tahap [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rongga cetakan 200×150×60 mm dikerjakan roughing lunak (2,5 jam) + hard semi-finish (1,5 jam) + hard HSC finish ballnose Ø6/Ø4 mm (3 jam) dengan udara tekan kering dan TIR ≤ 3 µm. Latihan: tentukan kapan EDM lokal masih diperlukan untuk rusuk 0,4 mm.</p>
  <h4>Batas Cakupan</h4><p>Prosedur perlakuan panas vakum H13 tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 9, 10, 12, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan tahap semi-finishing seragam sehingga beban ballnose kecil di pojok tiba-tiba melebihi batas patah.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus terpadu: braket struktural dirgantara Al 7075-T651</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan roughing adaptif ber-MRR ekstrem, manajemen tegangan sisa, dan dinding tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun strategi pemesinan cepat braket dirgantara dinding 1,5 mm dari balok padat dengan toleransi kelurusan ketat [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan pelat T651; roughing dua sisi bertahap; milling trokoidal/adaptif dengan MQL atau emulsi terarah; pola tangga dinding tipis; inspeksi probing [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio buy-to-fly; <em>H/t<sub>wall</sub></em>: rasio tinggi terhadap ketebalan dinding [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah terpadu: (1) pastikan bahan T651; (2) roughing sisi A & B berimbang; (3) finishing bertingkat (pita 8–10 mm) dengan endmill 3-flute dipoles tajam; (4) verifikasi ketebalan dengan mikrometer bola/ultrasonik [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: balok 14 kg dipotong menjadi braket 1,3 kg dalam waktu total 48 menit dengan defleksi akhir di bawah 0,08 mm tanpa chatter. Latihan: mengapa strategi roughing simetris penting sebelum melepas klem akhir?</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi mutu dirgantara AS9100 penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 7, 8, 11, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pahat 5-flute untuk rongga aluminium dalam yang cepat tersumbat geram.</p>
  </details>
  <details>
  <summary><h3>E. Matriks troubleshooting cepat gejala kegagalan HSM di lantai produksi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum diagnosis instan masalah paling umum beserta koreksi prioritasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis 5 gejala utama HSM (chatter, pahat patah tiba-tiba, permukaan kasar, ukuran meleset/taper, dan geram tersumbat) dan memilih tindakan perbaikan pertama [S-3][S-4][S-5].</p>
  <h4>Poin bahasan</h4><p>Akar masalah mekanis/dinamik vs parameter vs CAM; aturan koreksi satu variabel dalam satu waktu; pembaruan kartu setup setelah masalah teratasi [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p><em>Root cause</em>: penyebab utama yang memicu gejala berulang pada proses pemesinan [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol 4 langkah: (1) identifikasi gejala dan lokasi kejadian (awal potong, sudut dalam, dinding tipis); (2) periksa kondisi fisik (klem, overhang, TIR, nozel udara); (3) terapkan satu koreksi teknis spesifik sesuai matriks; (4) dokumentasikan hasilnya [S-4][S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh matriks cepat: <em>chatter</em> → geser rpm ke sweet spot atau pendekkan overhang [S-5]; <em>taper dinding</em> → cek defleksi <em>L</em>³/<em>d</em>⁴ & tambahkan spring pass; <em>pahat patah di sudut</em> → turunkan sudut kontak & aktifkan kompensasi feed pusat <em>v<sub>f</sub></em> [S-3]. Latihan: tentukan tindakan pertama bila permukaan aluminium terlihat kusam berbintik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbaikan elektronik board kontroler CNC.</p>
  <h4>Keterkaitan</h4><p>Penutup akhir seluruh seri rumpun Teknologi Pemesinan dan CNC (Buku 75, 76, dan 77).</p>
  <h4>Kesalahan umum</h4><p>Mengubah 3–4 parameter sekaligus saat terjadi kegagalan sehingga tidak pernah diketahui perbaikan mana yang sebenarnya berhasil.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Sumber Primer</h2>
<ol>
<li><strong>[S-1]</strong> Groover, M. P. (2020). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (ed. ke-7). Hoboken, NJ: John Wiley &amp; Sons. (Definisi HSM/HSC, gaya potong dan daya spindel, kontroler CNC, dan ekonomi pemesinan).</li>
<li><strong>[S-2]</strong> Kalpakjian, S., &amp; Schmid, S. R. (2020). <em>Manufacturing Engineering and Technology</em> (ed. ke-8). Pearson. (Bantalan hibrida keramik, stabilitas termal, pendinginan kering/MQL/kriogenik, integritas permukaan, dan K3 pemesinan logam reaktif).</li>
<li><strong>[S-3]</strong> Sandvik Coromant. (t.t.). <em>Slicing and trochoidal milling</em>. Knowledge Base — Milling. Diakses dari <a href="https://www.sandvik.coromant.com/en-us/knowledge/milling/milling-holes-cavities-pockets/slicing-trochoidal-milling">https://www.sandvik.coromant.com/en-us/knowledge/milling/milling-holes-cavities-pockets/slicing-trochoidal-milling</a>.</li>
<li><strong>[S-4]</strong> ISO / Vibromera / Sandvik Coromant. (2016). <em>ISO 21940-11:2016 (pengganti ISO 1940-1:2003) — Toleransi keseimbangan rotor kaku dan kelas G</em>; serta <em>Tool balancing and RPM</em>. Diakses dari <a href="https://vibromera.eu/id/glossary/iso-21940-11/">https://vibromera.eu/id/glossary/iso-21940-11/</a> dan <a href="https://www.sandvik.coromant.com/en-gb/knowledge/machine-tooling-solutions/tooling-considerations/balancing-and-rpm">https://www.sandvik.coromant.com/en-gb/knowledge/machine-tooling-solutions/tooling-considerations/balancing-and-rpm</a>.</li>
<li><strong>[S-5]</strong> Zatarain, M., Alvarez, J., Bediaga, I., &amp; Dombóvári, Z. (2014). <em>Stability lobe diagrams (Altintas et al. comparison) — Implicit subspace iteration</em>. ResearchGate. Diakses dari <a href="https://www.researchgate.net/figure/Stability-lobe-diagrams-obtained-in-Altintas-et-al-33-compared-to-the-implicit_fig3_272813869">https://www.researchgate.net/figure/Stability-lobe-diagrams-obtained-in-Altintas-et-al-33-compared-to-the-implicit_fig3_272813869</a>.</li>
<li><strong>[S-6]</strong> Falcon Toolings / DIN 69893. (t.t.). <em>HSK Tool Holders &amp; DIN 69893 (Form A/B/C/E/F)</em>. Diakses dari <a href="https://www.falcontoolings.com/hsk-din-69893-shank-detail.php">https://www.falcontoolings.com/hsk-din-69893-shank-detail.php</a>.</li>
</ol>
