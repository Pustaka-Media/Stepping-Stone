<h1>Studi Kasus Termal: Dari Radiator Mobil hingga Heat Exchanger Pabrik</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 03. Konversi Energi dan Termofluida | Kelompok Perpindahan Kalor dan Massa | Blueprint Buku 48 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Metode LMTD/NTU dan perhitungan U ada di Buku 42 (Konversi Energi dan Termofluida); di sini penerapan pada peralatan nyata dan analisis kelayakan. Studi kasus terintegrasi: radiator mobil (air-side/finned); kondensor AC rumah; cooling tower plant; penukar panas pada PLTU/PLTGU (bleed, deaerator); regenerator turbine gas; economic insulation pada steam line; troubleshooting fouling; keputusan retrofit agar efisiensi naik — analisis payback; bagaimana membaca datasheet penukar panas. TIDAK membahas detail operasi pembangkit (milik Buku 25–26 (Konversi Energi dan Termofluida)), tidak membahas desain sistem HVAC (milik Buku 54 (Konversi Energi dan Termofluida)), dan tidak membahas fluida termal aplikasi proses kimia (di luar cakupan seri ini).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Bergman et al. (2017)</strong> — Theodore L. Bergman, Adrienne S. Lavine, Frank P. Incropera, dan David P. DeWitt, <em>Incropera's Principles of Heat and Mass Transfer</em>, Edisi ke-8, Wiley, 2017.</li>
<li><strong>Cengel &amp; Ghajar (2020)</strong> — Yunus A. Çengel dan Afshin J. Ghajar, <em>Heat and Mass Transfer: Fundamentals and Applications</em>, Edisi ke-6, McGraw-Hill, 2020.</li>
<li><strong>Shah &amp; Sekulić (2003)</strong> — Ramesh K. Shah dan Dušan P. Sekulić, <em>Fundamentals of Heat Exchanger Design</em>, Wiley, 2003.</li>
<li><strong>Hewitt et al. (1994)</strong> — Geoffrey F. Hewitt, George L. Shires, dan T. R. Bott, <em>Process Heat Transfer</em>, CRC Press, 1994.</li>
</ul>

<h2>Daftar Bab Buku 48</h2>

<details>
<summary><h2>Bab 1: Kerangka Evaluasi Studi Kasus Termal Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun alur audit termal lapangan dari pembacaan <em>datasheet</em> hingga identifikasi <em>bottleneck</em> utama peralatan penukar panas.</p>
<details>
<summary><h3>A. Cara Membaca Datasheet Penukar Panas Industri</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengidentifikasi parameter wajib pada lembar spesifikasi (<em>TEMA/process datasheet</em>) sebelum menilai kinerja alat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi parameter wajib pada lembar spesifikasi (<em>TEMA/process datasheet</em>) sebelum menilai kinerja alat.</p>
<h4>Poin bahasan</h4><p>Datasheet penukar panas industri memisahkan <strong>kondisi proses</strong> (<code>ṁ</code>, <code>T_in</code>, <code>T_out</code>, <code>p</code>, <code>Δp_max</code>), <strong>beban panas <code>Q</code></strong>, <strong>resistansi</strong> <em>fouling</em> <strong><code>R_f</code></strong>, <strong>koefisien <code>U</code> bersih vs kotor</strong>, dan <strong>margin luas permukaan</strong> (<em>overdesign</em> <code>%</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>Q = ṁ_h c_p,h (T_h,in − T_h,out) = ṁ_c c_p,c (T_c,out − T_c,in) = U · A · F · ΔT_lm</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi neraca panas sisi panas dan dingin (<code>selisih &lt; 3%</code>). 2. Bandingkan nilai <code>U_service</code> (<em>fouled</em>) terhadap <code>U_clean</code>. 3. Periksa batas <code>Δp_allowable</code> untuk kedua aliran.</p>
<h4>Contoh &amp; latihan</h4><p>Datasheet mencantumkan <code>Q = 1,2 MW</code>, <code>A = 45 m²</code>, <code>F·ΔT_lm = 28 °C</code>, <code>U_clean = 1150 W/m²·K</code>, <code>U_service = 952 W/m²·K</code>: kapasitas aktual <code>Q_act = 952 × 45 × 28 = 1,20 MW</code> (pas tanpa <em>margin</em> ekstra!). Latihan: hitung persen <em>overdesign</em> bila <code>A = 54 m²</code>. Jawaban: <code>20%</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi datasheet; penurunan rumus LMTD/NTU ada di Buku 42.</p>
<h4>Keterkaitan</h4><p>Pembuka seluruh studi kasus Bab 2–17.</p>
<h4>Kesalahan umum</h4><p>Membeli penukar panas hanya melihat nilai <code>U_clean</code> katalog tanpa menyertakan faktor <em>fouling</em> <code>R_f</code>.</p>
</details>
<details>
<summary><h3>B. Verifikasi Neraca Panas dari Data Pengukuran Lapangan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyaring kesalahan sensor laju alir atau termometer sebelum menyimpulkan penukar panas mengalami penurunan kinerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyaring kesalahan sensor laju alir atau termometer sebelum menyimpulkan penukar panas mengalami penurunan kinerja.</p>
<h4>Poin bahasan</h4><p>Dalam audit lapangan, selisih antara panas yang dilepas sisi panas (<code>Q_h</code>) dan diserap sisi dingin (<code>Q_c</code>) sering terjadi akibat kebocoran udara, isolasi rusak, atau salah kalibrasi sensor. Audit dianggap sah bila selisih <code>&lt; 5–10%</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>%Error = |Q_h − Q_c| / Q_avg × 100%</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan bacaan stabil <code>T_in, T_out, ṁ</code> di keempat port. 2. Hitung <code>Q_h</code> dan <code>Q_c</code> terpisah. 3. Periksa instrumen apabila <code>%Error &gt; 10%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sisi air panas memberi <code>Q_h = 420 kW</code>, sisi air dingin <code>Q_c = 398 kW</code>: <code>Q_avg = 409 kW</code>, galat neraca <code>22/409 = 5,4%</code> (cukup andal!). Latihan: hitung galat bila <code>Q_c = 320 kW</code>. Jawaban: <code>27,0%</code> (sensor/aliran wajib dicek dulu).</p>
<h4>Batas Cakupan</h4><p>Khusus neraca termal kondisi tunak; tidak mencakup rugi panas transien saat <em>start-up</em>.</p>
<h4>Keterkaitan</h4><p>Standar kualitas data untuk Bab 10 (<em>troubleshooting fouling</em>).</p>
<h4>Kesalahan umum</h4><p>Langsung membongkar penukar panas mahal padahal selisih suhu hanya disebabkan oleh termokopel meleset <code>3 °C</code>.</p>
</details>
<details>
<summary><h3>C. Identifikasi Resistansi Dominan (<em>Controlling Resistance</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan sisi mana (fluida panas, dinding, <em>fouling</em>, atau fluida dingin) yang paling menahan aliran panas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan sisi mana (fluida panas, dinding, <em>fouling</em>, atau fluida dingin) yang paling menahan aliran panas.</p>
<h4>Poin bahasan</h4><p>Persamaan resistansi total <code>1/(UA) = 1/(η_o h_o A_o) + R_w + R_f + 1/(h_i A_i)</code> selalu didominasi oleh <strong>koefisien <code>h</code> paling kecil</strong> (biasanya gas/udara). Menaikkan <code>h</code> sisi air tidak banyak membantu bila sisi udara masih mengendalikan!</p>
<h4>Definisi &amp; notasi</h4><p>Persentase kendali: <code>%R_k = R_k / R_total × 100%</code> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung tiap suku resistansi dalam satuan <code>K/W</code> atau <code>m²·K/W</code>. 2. Temukan suku dengan porsi <code>&gt; 60%</code>. 3. Fokuskan modifikasi sirip atau kecepatan aliran di sisi dominan tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Radiator mobil: <code>R_air_side = 0,012 m²·K/W</code> (<code>85%</code>), <code>R_coolant = 0,0015</code> (<code>11%</code>), <code>R_wall = 0,0006</code> (<code>4%</code>). Mempercepat pompa air <code>2×</code> hanya memangkas resistansi total sekitar <code>3%</code>, sedangkan menambah sirip udara memangkas drastis! Latihan: hitung porsi <code>R_wall</code> jika tebal aluminium digandakan menjadi <code>0,0012</code>. Jawaban: <code>8,2%</code>.</p>
<h4>Batas Cakupan</h4><p>Prinsip universal optimasi penukar panas.</p>
<h4>Keterkaitan</h4><p>Langsung diterapkan pada radiator (Bab 2) dan kondensor AC (Bab 3).</p>
<h4>Kesalahan umum</h4><p>Menghabiskan biaya besar mempercepat aliran air dalam pipa ketika sisi udara luar jelas mendominasi <code>&gt; 80%</code>.</p>
</details>
<details>
<summary><h3>D. Pemilihan Faktor Keamanan (<em>Margin</em> Desain) yang Wajar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghindari <em>overdesign</em> berlebihan yang justru memperlambat kecepatan aliran dan mempercepat endapan (<em>fouling</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari <em>overdesign</em> berlebihan yang justru memperlambat kecepatan aliran dan mempercepat endapan (<em>fouling</em>).</p>
<h4>Poin bahasan</h4><p>Menambah <code>50%</code> luas permukaan tanpa alasan sering membuat kecepatan fluida di dalam <em>tube</em> jatuh terlalu lambat, sehingga partikel lumpur mudah mengendap dan menurunkan nilai <code>h</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Margin luas permukaan umum industri: <strong><code>10–25%</code></strong> (setelah memperhitungkan <code>R_f</code> realistis) (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung luas bersih <code>A_clean</code>. 2. Tambahkan <code>R_f</code> sesuai panduan TEMA. 3. Pilih ukuran standar terdekat dengan <em>overdesign</em> <code>10–25%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Alat berkebutuhan bersih <code>A = 20 m²</code>, kotor <code>A = 26 m²</code>: memilih <code>28–30 m²</code> (<em>margin</em> <code>8–15%</code>) optimal. Memilih <code>45 m²</code> justru menurunkan kecepatan <code>v</code> hingga <code>42%</code> dan memicu sedimentasi. Latihan: cek persen <em>overdesign</em> jika memilih <code>30 m²</code> dibanding <code>26 m²</code>. Jawaban: <code>15,4%</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada peralatan proses baru; penilaian <em>retrofit</em> dibahas di Bab 12.</p>
<h4>Keterkaitan</h4><p>Melengkapi verifikasi datasheet Bab 1/A.</p>
<h4>Kesalahan umum</h4><p>Menumpuk faktor keamanan ganda (<code>R_f</code> besar + margin luas <code>50%</code> + asumsi <code>ΔT</code> terburuk).</p>
</details>
<details>
<summary><h3>E. Indeks Evaluasi Kelayakan Ekonomi Energi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghubungkan penghematan kilowatt panas dengan penghematan biaya bahan bakar tahunan dan <em>simple payback</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan penghematan kilowatt panas dengan penghematan biaya bahan bakar tahunan dan <em>simple payback</em>.</p>
<h4>Poin bahasan</h4><p>Di industri, perubahan termal harus diterjemahkan ke <strong>uang dan waktu balik modal</strong>. Penghematan bahan bakar tahunan = <code>Q_hemat (kW) × jam_operasi × tarif_energi / η_boiler</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Payback (tahun) = Biaya_Investasi / Penghematan_Tahunan</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung penghematan daya panas aktual dalam <code>kW</code>. 2. Kalikan dengan jam operasi tahunan (misal <code>8000 jam/tahun</code>). 3. Bagi biaya proyek dengan penghematan rupiah/dolar per tahun.</p>
<h4>Contoh &amp; latihan</h4><p>Peningkatan efisiensi menghemat <code>100 kW</code> panas bahan bakar (<code>8000 jam/tahun</code>, efisiensi boiler <code>0,85</code>, tarif <code>Rp1.200/kWh_th</code>): penghematan = <code>(100/0,85) × 8000 × 1200 ≈ Rp1,13 miliar/tahun</code>. Investasi <code>Rp1,5 miliar</code> balik modal dalam <strong><code>1,33 tahun</code></strong>. Latihan: hitung <em>payback</em> bila investasi <code>Rp2,26 miliar</code>. Jawaban: <code>2,0 tahun</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis kelayakan awal (<em>simple payback</em>); metode NPV/IRR rinci berada di bidang Ekonomi Teknik.</p>
<h4>Keterkaitan</h4><p>Digunakan konsisten pada Bab 8 (isolasi uap) dan Bab 12 (<em>retrofit</em>).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan efisiensi boiler <code>η_boiler</code> saat mengonversi panas yang dihemat menjadi biaya bahan bakar.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Studi Kasus 1: Radiator Mobil (Air-Side &amp; Finned Tube)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sistem pembuangan panas mesin mobil berdaya puluhan kilowatt menggunakan sirip aluminium kompak di aliran udara kendaraan.</p>
<details>
<summary><h3>A. Neraca Panas Mesin ke Sistem Pendingin Cair</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menaksir porsi energi bahan bakar yang wajib dibuang oleh radiator mobil pada beban puncak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir porsi energi bahan bakar yang wajib dibuang oleh radiator mobil pada beban puncak.</p>
<h4>Poin bahasan</h4><p>Sekitar <strong><code>30%</code></strong> energi kimia bahan bakar berubah menjadi tenaga poros, <code>35%</code> lolos ke gas buang, dan <strong><code>~30%</code></strong> sisanya masuk ke cairan pendingin (<em>coolant</em>) yang wajib dibuang radiator.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_rad ≈ (0,8 hingga 1,0) × P_poros_max</code> (patokan praktis otomotif) (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan daya poros maksimum mesin pada tanjakan/beban berat. 2. Gunakan rasio ~<code>0,8–1,0×</code> untuk taksiran awal beban radiator. 3. Hitung debit <em>coolant</em> dari <code>ΔT_cool ≈ 6–10 °C</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Mesin mobil <code>100 kW</code> saat mendaki beban penuh membutuhkan radiator pembuangan sekitar <code>Q_rad ≈ 85 kW</code>. Dengan campuran air–glikol (<code>c_p = 3500 J/kg·K</code>) dan <code>ΔT = 8 °C</code>, debit <em>coolant</em> <code>ṁ = 85.000 / (3500 × 8) = 3,04 kg/s</code> (<code>~175 LPM</code>). Latihan: hitung <code>ṁ</code> jika <code>ΔT = 10 °C</code>. Jawaban: <code>2,43 kg/s</code>.</p>
<h4>Batas Cakupan</h4><p>Taksiran beban penuh otomotif; siklus mesin pembakaran dalam ada di Buku 13–24.</p>
<h4>Keterkaitan</h4><p>Aplikasi langsung neraca energi Bab 1/B.</p>
<h4>Kesalahan umum</h4><p>Merancang radiator hanya untuk kecepatan jelajah santai <code>80 km/jam</code> tanpa mengecek kondisi tanjakan lambat.</p>
</details>
<details>
<summary><h3>B. Dominasi Resistansi Sisi Udara dan Peran <em>Louvered Fins</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa radiator mobil memakai sirip aluminium bergelombang tipis dengan celah berlubang (<em>louvered</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa radiator mobil memakai sirip aluminium bergelombang tipis dengan celah berlubang (<em>louvered</em>).</p>
<h4>Poin bahasan</h4><p>Karena udara memiliki <code>h</code> kecil (<code>~50–150 W/m²·K</code> vs <em>coolant</em> <code>&gt; 3000 W/m²·K</code>), luas permukaan sisi udara diperbesar <strong><code>8–12×</code></strong> dibanding sisi air memakai sirip tipis (<code>0,1 mm</code>) ber-<em>louver</em> untuk memecah lapisan batas termal secara berkala.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio luas <code>A_air / A_coolant ≈ 8–12</code>; efektivitas tipikal <code>ε ≈ 0,45–0,65</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung luas total sisi udara radiator. 2. Periksa efek <em>louver</em> (menaikkan <code>h</code> <code>2×</code> namun menaikkan <code>Δp</code>). 3. Cek risiko tersumbat serangga/lumpur bila <em>fin pitch</em> terlalu rapat (<code>&lt; 1,5 mm</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Radiator <code>600 × 400 × 32 mm</code> (volume inti <code>7,68 L</code>) memiliki luas sisi udara total <code>~8 m²</code>! Pada <code>h_eff = 100 W/m²·K</code>, <code>η_0 = 0,85</code>, dan <code>ΔT_lm = 45 °C</code>, kapasitas buang <code>Q ≈ 0,85 × 100 × 8 × 45 = 30,6 kW</code> (atau lebih tinggi saat laju kencang <code>h = 250</code>). Latihan: hitung <code>Q</code> bila <code>h_eff = 250 W/m²·K</code>. Jawaban: <code>~76,5 kW</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme peningkatan sisi udara; perhitungan <code>η_f</code> sirip dasar ada di Buku 47.</p>
<h4>Keterkaitan</h4><p>Contoh klasik <em>controlling resistance</em> Bab 1/C.</p>
<h4>Kesalahan umum</h4><p>Memakai jarak sirip <code>0,8 mm</code> untuk kendaraan <em>off-road</em> berlumpur hingga radiator cepat buntu.</p>
</details>
<details>
<summary><h3>C. Kinerja Radiator Saat Macet vs Melaju Kencang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan peran kipas elektrik terhadap aliran udara <em>ram-air</em> pada kecepatan rendah dan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan peran kipas elektrik terhadap aliran udara <em>ram-air</em> pada kecepatan rendah dan tinggi.</p>
<h4>Poin bahasan</h4><p>Saat melaju <code>100 km/jam</code>, tekanan <em>ram-air</em> mendorong ribuan <code>m³/jam</code> udara melewati kisi tanpa bantuan kipas. Saat <strong>macet</strong>, kipas elektrik mutlak menyala untuk menjaga aliran <code>v_face ≈ 3–5 m/s</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_rad = ṁ_air c_p,air (T_air,out − T_air,in)</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji beban terburuk saat diam (<em>idle</em>) atau menanjak pelan (<code>T_amb = 40 °C</code>). 2. Pastikan kipas dan <em>shroud</em> menutup penuh inti radiator. 3. Pastikan termostat membuka penuh pada <code>~88–95 °C</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas mengalirkan <code>Q = 0,8 m³/s</code> (<code>ṁ ≈ 0,92 kg/s</code>) pada <code>T_amb = 40 °C</code> dan beban <code>Q_rad = 30 kW</code>: udara keluar radiator naik <code>ΔT = 30.000 / (0,92 × 1005) = 32,4 °C</code> (<code>T_out = 72,4 °C</code>). Latihan: berapa <code>T_out</code> bila debit turun separuh saat selubung <em>shroud</em> rusak? Jawaban: <code>104,8 °C</code> (<em>overheating</em>!).</p>
<h4>Batas Cakupan</h4><p>Sistem pendingin mesin bertekanan (<code>~1,1–1,5 bar</code> menaikkan titik didih <em>coolant</em> ke <code>~120 °C</code>).</p>
<h4>Keterkaitan</h4><p>Menjelaskan pentingnya <em>fan shroud</em> pencegah <em>bypass</em> udara.</p>
<h4>Kesalahan umum</h4><p>Melepas <em>fan shroud</em> atau menaruh pelat nomor besar tepat di depan kisi radiator.</p>
</details>
<details>
<summary><h3>D. Dampak Penumpukan Kotoran Eksternal dan Korosi Internal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis mengapa mobil tua mudah <em>overheat</em> di tanjakan meski mesin tidak mengalami kerusakan mekanis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis mengapa mobil tua mudah <em>overheat</em> di tanjakan meski mesin tidak mengalami kerusakan mekanis.</p>
<h4>Poin bahasan</h4><p>Kotoran serangga/debu di luar sirip menaikkan <code>Δp_air</code> sehingga debit udara turun drastis; kerak kapur dari air keran di dalam pipa (<code>k ≈ 1 W/m·K</code>) menciptakan lapisan isolator tebal.</p>
<h4>Definisi &amp; notasi</h4><p>Lapisan kerak kapur <code>0,5 mm</code> (<code>R_f = 0,0005 m²·K/W</code>) dapat memangkas <code>U</code> keseluruhan sebesar <code>20–30%</code> (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi visual kisi luar radiator terhadap lumpur dan sirip bengkok. 2. Lakukan pembilasan (<em>flushing</em>) kerak internal bila memakai air non-deionisasi. 3. Gunakan selalu <em>coolant</em> EGW dengan inhibitor.</p>
<h4>Contoh &amp; latihan</h4><p>Kenaikan <code>R_f</code> dan penurunan aliran udara <code>25%</code> menurunkan kapasitas buang radiator dari <code>85 kW</code> menjadi <code>~58 kW</code>—cukup saat jalan datar tetapi langsung <em>overheat</em> saat menanjak panjang. Latihan: mengapa tutup radiator bertekanan penting? Jawaban: menaikkan titik didih cairan sekitar <code>15–20 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Dasar <em>troubleshooting</em> otomotif praktis.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 10 (<em>troubleshooting fouling</em>).</p>
<h4>Kesalahan umum</h4><p>Hanya mengganti termostat berkali-kali padahal kisi radiator luar sudah tersumbat lumpur.</p>
</details>
<details>
<summary><h3>E. Tumpukan Penukar Panas (<em>Cooling Module</em>: Kondensor + Radiator)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung penalti suhu udara masuk radiator akibat dipasang di belakang kondensor AC dan <em>intercooler</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penalti suhu udara masuk radiator akibat dipasang di belakang kondensor AC dan <em>intercooler</em>.</p>
<h4>Poin bahasan</h4><p>Pada mobil modern, udara segar pertama kali melewati <strong>kondensor AC</strong> (suhu udara naik <code>10–15 °C</code>) sebelum mencapai radiator mesin. Artinya, <code>ΔT</code> efektif radiator langsung menyusut!</p>
<h4>Definisi &amp; notasi</h4><p><code>T_in,rad = T_amb + Q_kond / (ṁ_air c_p,air)</code> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan beban panas AC (<code>~6–10 kW</code>) saat siang terik. 2. Hitung kenaikan suhu udara melewati kondensor. 3. Rancang radiator memakai nilai <code>T_in,rad</code> yang lebih tinggi tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Udara luar <code>38 °C</code>, debit <code>0,8 m³/s</code> (<code>ṁ = 0,92 kg/s</code>), beban kondensor AC <code>9 kW</code>: udara masuk radiator memanas <code>ΔT = 9000 / 925 = 9,7 °C</code> menjadi <strong><code>47,7 °C</code></strong>! Latihan: berapa <code>ΔT</code> yang hilang dari radiator bila <em>coolant</em> rata-rata <code>95 °C</code>? Jawaban: turun dari <code>57 °C</code> ke <code>47,3 °C</code> (<code>−17%</code> kapasitas!).</p>
<h4>Batas Cakupan</h4><p>Tinjauan interaksi tumpukan depan mobil; rincian AC di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dengan Bab 3 (kondensor AC).</p>
<h4>Kesalahan umum</h4><p>Menguji radiator sendirian di udara <code>38 °C</code> tanpa memperhitungkan panas buang kondensor AC di depannya.</p>
</details>
<details>
<summary><h3>F. Peran Tangki Ekspansi dan Tutup Bertekanan Radiator</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kenaikan titik didih <em>coolant</em> akibat tekanan sistem <code>1,1–1,5 bar</code> serta fungsi tangki cadangan (<em>overflow</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kenaikan titik didih <em>coolant</em> akibat tekanan sistem <code>1,1–1,5 bar</code> serta fungsi tangki cadangan (<em>overflow</em>).</p>
<h4>Poin bahasan</h4><p>Pada tekanan atmosfer (<code>1,0 bar</code>), air mendidih di <code>100 °C</code>. Dengan menutup sistem pada tekanan kerja <strong><code>~1,2–1,5 bar gauge</code></strong> (<code>2,2–2,5 bar abs</code>), titik didih <em>coolant</em> naik menjadi <strong><code>~122–127 °C</code></strong>, mencegah gelembung uap lokal di dinding silinder.</p>
<h4>Definisi &amp; notasi</h4><p>Campuran <code>EGW 50/50</code> pada <code>1,5 bar gauge</code> mendidih hingga <strong><code>~130 °C</code></strong> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi karet tutup radiator dan pegas pelepas tekanan. 2. Cek apakah tangki ekspansi bebas udara terjebak (<em>airlock</em>). 3. Jangan pernah membuka tutup radiator saat mesin masih panas bertekanan!</p>
<h4>Contoh &amp; latihan</h4><p>Radiator mobil yang bocor kecil pada segel tutup kehilangan tekanan sehingga air mendidih di <code>100 °C</code> dan meluap habis meski kisi siripnya masih bersih! Latihan: mengapa berbahaya membuka tutup radiator panas? Jawaban: penurunan tekanan mendadak membuat air superpanas langsung menyembur menjadi uap (<em>flash boiling</em>).</p>
<h4>Batas Cakupan</h4><p>Aspek keselamatan dan keandalan pendingin otomotif.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 2/C–D.</p>
<h4>Kesalahan umum</h4><p>Menurunkan tekanan rating tutup radiator untuk &#x27;mengurangi beban selang&#x27; hingga mesin sering mendidih.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Studi Kasus 2: Kondensor AC Rumah (Split Unit)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis penukar panas luar ruangan pada AC rumah tangga (<em>air-cooled condenser</em>) beserta pengaruh suhu lingkungan tropis.</p>
<details>
<summary><h3>A. Neraca Panas Kondensor pada Siklus Kompresi Uap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung total panas yang wajib dibuang unit <em>outdoor</em> AC berdasarkan kapasitas pendinginan dalam ruangan dan COP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung total panas yang wajib dibuang unit <em>outdoor</em> AC berdasarkan kapasitas pendinginan dalam ruangan dan COP.</p>
<h4>Poin bahasan</h4><p>Unit <em>outdoor</em> tidak hanya membuang panas yang diserap dari kamar (<code>Q_evap</code>), tetapi juga <strong>seluruh daya listrik kompresor (<code>W_comp</code>)</strong>. Oleh karena itu, <code>Q_kond = Q_evap + W_comp</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_kond = Q_evap · (1 + 1 / COP)</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Konversi kapasitas AC (<code>PK</code> atau <code>BTU/h</code>) ke <code>kW</code>. 2. Hitung <code>W_comp = Q_evap / COP</code>. 3. Jumlahkan untuk memperoleh beban buang kondensor <code>Q_kond</code>.</p>
<h4>Contoh &amp; latihan</h4><p>AC rumah <code>1 PK</code> (<code>9000 BTU/h ≈ 2,64 kW</code>) dengan <code>COP = 3,3</code>: daya kompresor <code>W_comp = 0,80 kW</code>, sehingga kondensor luar wajib membuang <strong><code>Q_kond = 3,44 kW</code></strong>. Latihan: hitung <code>Q_kond</code> untuk AC <code>2 PK</code> (<code>5,28 kW</code>) dengan <code>COP = 3,2</code>. Jawaban: <code>6,93 kW</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar beban termal kondensor; desain siklus refrigerasi lengkap ada di Buku 54.</p>
<h4>Keterkaitan</h4><p>Menyokong audit unit AC luar ruang.</p>
<h4>Kesalahan umum</h4><p>Menyamakan beban buang kondensor <code>Q_kond</code> dengan kapasitas dingin ruangan <code>Q_evap</code>.</p>
</details>
<details>
<summary><h3>B. Proses Desuperheating, Kondensasi, dan Subcooling</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan tiga zona perpindahan panas refrigeran di sepanjang pipa tembaga bersirip aluminium.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan tiga zona perpindahan panas refrigeran di sepanjang pipa tembaga bersirip aluminium.</p>
<h4>Poin bahasan</h4><p>Refrigeran masuk kondensor sebagai uap panas lanjut (<em>superheated vapor</em>, <code>~75–90 °C</code>), melepas panas laten saat mengembun pada suhu konstan (<code>T_cond ≈ 45–55 °C</code>), lalu didinginkan sedikit (<em>subcooled</em> <code>3–5 °C</code>) sebelum katup ekspansi.</p>
<h4>Definisi &amp; notasi</h4><p>Sekitar <strong><code>75–85%</code></strong> total panas dilepas pada zona <strong>kondensasi dua fasa</strong> (<code>h_in</code> sangat tinggi) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek posisi ketiga zona pada profil suhu <code>T(x)</code>. 2. Sadari bahwa sisi <strong>udara luar</strong> tetap menjadi resistansi dominan. 3. Pastikan ada cukup <em>subcooling</em> agar tidak muncul kilat uap (<em>flash gas</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Dari <code>Q_kond = 3,44 kW</code>, sekitar <code>2,75 kW</code> dilepas pada suhu konstan <code>50 °C</code> sementara udara masuk <code>35 °C</code> dan keluar <code>43 °C</code>. Beda suhu rata-rata efektifnya sekitar <code>ΔT_lm = 10,5 °C</code>. Latihan: hitung luas udara efektif jika <code>U_eff = 60 W/m²·K</code>. Jawaban: <code>~5,46 m²</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup analisis penurunan tekanan dua fasa refrigeran rinci.</p>
<h4>Keterkaitan</h4><p>Memperlihatkan beda kondensasi suhu konstan dibanding pendinginan satu fasa radiator.</p>
<h4>Kesalahan umum</h4><p>Menghitung LMTD kondensor hanya memakai suhu masuk uap panas lanjut <code>85 °C</code> alih-alih suhu kondensasi <code>50 °C</code>.</p>
</details>
<details>
<summary><h3>C. Dampak Suhu Lingkungan Panas terhadap COP dan Tekanan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung lonjakan konsumsi listrik kompresor saat unit <em>outdoor</em> ditempatkan di ruang sempit yang panas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lonjakan konsumsi listrik kompresor saat unit <em>outdoor</em> ditempatkan di ruang sempit yang panas.</p>
<h4>Poin bahasan</h4><p>Setiap kenaikan suhu udara masuk kondensor sebesar <strong><code>5 °C</code></strong> memaksa suhu kondensasi naik <code>~5 °C</code>, yang menaikkan tekanan buang kompresor dan <strong>menurunkan COP sekitar <code>10–15%</code></strong> (tagihan listrik naik!).</p>
<h4>Definisi &amp; notasi</h4><p>Sirkulasi ulang udara panas (<em>recirculation</em>) di balkon sempit sering menaikkan <code>T_in</code> sebesar <code>8–12 °C</code> (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jaga jarak bebas depan unit <em>outdoor</em> minimal <code>1 m</code> dan belakang <code>20–30 cm</code>. 2. Hindari mengarahkan hembusan panas unit satu ke <em>intake</em> unit lain. 3. Pasang atap peneduh berventilasi di atas <em>outdoor</em>.</p>
<h4>Contoh &amp; latihan</h4><p>AC <code>1 PK</code> (<code>Q_evap = 2,64 kW</code>) pada <code>T_amb = 35 °C</code> (<code>COP = 3,3</code>) menarik <code>0,80 kW</code>. Jika terjebak di udara panas <code>45 °C</code> (<code>COP ≈ 2,5</code>), daya melonjak ke <strong><code>1,06 kW</code></strong> (<code>+32%</code> boros listrik!). Latihan: hitung tambahan energi selama <code>8 jam/hari</code> sebulan. Jawaban: <code>~62,4 kWh/bulan</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis kualitatif–kuantitatif lapangan unit split.</p>
<h4>Keterkaitan</h4><p>Menghubungkan penempatan unit luar dengan efisiensi energi.</p>
<h4>Kesalahan umum</h4><p>Memasang banyak unit <em>outdoor</em> saling berhadapan di lorong tertutup tanpa ventilasi keluar.</p>
</details>
<details>
<summary><h3>D. Pengaruh Fouling Sirip Debu dan Pencucian Rutin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung penghematan listrik setelah membersihkan kisi aluminium kondensor yang tersumbat debu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penghematan listrik setelah membersihkan kisi aluminium kondensor yang tersumbat debu.</p>
<h4>Poin bahasan</h4><p>Debu yang menempel di kisi kondensor menurunkan debit udara sekaligus mengisolasi sirip. Pembersihan berkala setiap <code>3–6 bulan</code> mengembalikan <code>T_cond</code> ke nilai rancangan dan memotong beban kompresor.</p>
<h4>Definisi &amp; notasi</h4><p>Kenaikan <code>T_cond</code> sebesar <code>6 °C</code> akibat kotoran umumnya menaikkan daya listrik kompresor <strong><code>12–18%</code></strong> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pantau lonjakan arus listrik (<em>ampere</em>) dan tekanan <em>discharge</em> kompresor. 2. Bersihkan kisi memakai semprotan air bertekanan sedang searah sirip (jangan menekuk <em>fin</em>). 3. Bandingkan <code>T_out − T_in</code> sebelum dan sesudah cuci.</p>
<h4>Contoh &amp; latihan</h4><p>Unit <em>outdoor</em> kotor mengonsumsi <code>0,95 kW</code> (normal <code>0,80 kW</code>). Cuci berkala menghemat <code>0,15 kW × 240 jam/bulan = 36 kWh/bulan</code> (<code>≈ Rp54.000/bulan</code> pada tarif <code>Rp1.500/kWh</code>). Latihan: berapa bulan balik modal biaya cuci <code>Rp100.000</code>? Jawaban: <code>&lt; 2 bulan</code>!</p>
<h4>Batas Cakupan</h4><p>Perawatan praktis utilitas rumah tangga/komersial.</p>
<h4>Keterkaitan</h4><p>Sejalan dengan Bab 10 (<em>troubleshooting fouling</em>).</p>
<h4>Kesalahan umum</h4><p>Mengira AC kurang dingin selalu karena habis freon padahal kisi kondensor luar sudah tertutup kerak debu.</p>
</details>
<details>
<summary><h3>E. Perbandingan Kondensor Microchannel vs Pipa Bulat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan efisiensi, bobot refrigeran, dan kemudahan perawatan dua konstruksi kondensor AC modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan efisiensi, bobot refrigeran, dan kemudahan perawatan dua konstruksi kondensor AC modern.</p>
<h4>Poin bahasan</h4><p>Kondensor <strong>microchannel aluminium</strong> memiliki luas kontak rapat, menurunkan muatan refrigeran <code>30–40%</code>, dan lebih tahan korosi galvanik (satu bahan), namun lebih sulit dibersihkan jika tersumbat debu berminyak di area dapur.</p>
<h4>Definisi &amp; notasi</h4><p>Pipa bulat tembaga + sirip aluminium masih populer karena mudah diperbaiki (<em>brazing</em>) bila bocor (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi risiko penyumbatan debu lingkungan sekitar. 2. Bandingkan biaya perbaikan kebocoran. 3. Pilih sesuai prioritas efisiensi kompak vs kemudahan servis.</p>
<h4>Contoh &amp; latihan</h4><p>Pengurangan volume internal <em>microchannel</em> menurunkan muatan refrigeran dari <code>1,0 kg</code> menjadi <code>0,65 kg</code> (<code>−35%</code>) sekaligus memotong tebal inti dari <code>38 mm</code> ke <code>20 mm</code>. Latihan: sebutkan kelemahan utama <em>microchannel</em> saat terjadi kebocoran jarum. Jawaban: sulit dilas di lapangan sehingga umumnya diganti satu unit.</p>
<h4>Batas Cakupan</h4><p>Komparasi desain teknologi komersial.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus AC rumah menuju <em>cooling tower</em> pabrik Bab 4.</p>
<h4>Kesalahan umum</h4><p>Mencuci kondensor <em>microchannel</em> memakai pembersih asam kuat yang melubangi saluran tipis aluminium.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Studi Kasus 3: Cooling Tower Pabrik (Menara Pendingin)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembuangan panas pabrik skala megawatt yang memanfaatkan penguapan sebagian air (<em>evaporative cooling</em>).</p>
<details>
<summary><h3>A. Prinsip Pendinginan Evaporatif dan Batas Suhu Bola Basah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa <em>cooling tower</em> mampu mendinginkan air <strong>lebih rendah</strong> daripada suhu udara kering lingkungan (<code>T_wb</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa <em>cooling tower</em> mampu mendinginkan air <strong>lebih rendah</strong> daripada suhu udara kering lingkungan (<code>T_wb</code>).</p>
<h4>Poin bahasan</h4><p>Berbeda dari radiator kering yang dibatasi oleh suhu bola kering (<code>T_db</code>), <strong>cooling tower</strong> menguapkan <code>1–2%</code> air panas ke aliran udara. Karena kalor laten penguapan amat besar (<code>~2400 kJ/kg</code>), batas bawah fisik air keluar adalah <strong>suhu bola basah (<code>T_wb</code>)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><strong>Range</strong> = <code>T_w,in − T_w,out</code>; <strong>Approach</strong> = <code>T_w,out − T_wb</code> (tipikal <code>3–5 °C</code>) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur <code>T_db</code> dan <code>T_wb</code> udara luar. 2. Hitung <em>range</em> dari beban panas proses (<code>Q / ṁ c_p</code>). 3. Evaluasi <em>approach</em> untuk menilai kesehatan menara.</p>
<h4>Contoh &amp; latihan</h4><p>Air masuk <code>T_w,in = 37 °C</code>, keluar <code>T_w,out = 30 °C</code>, udara luar <code>T_db = 33 °C</code>, <code>T_wb = 26 °C</code>: <em>Range</em> = <code>7 °C</code>, <em>Approach</em> = <code>4 °C</code>. Air berhasil turun <code>3 °C</code> <strong>di bawah</strong> suhu udara kering <code>33 °C</code>! Latihan: hitung <em>approach</em> jika <code>T_w,out = 32 °C</code>. Jawaban: <code>6 °C</code> (kinerja menurun).</p>
<h4>Batas Cakupan</h4><p>Pengantar aplikasi termal pabrik; psikrometrika rinci dibahas di Buku 54.</p>
<h4>Keterkaitan</h4><p>Kontras menarik terhadap pendinginan kering Bab 2–3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan suhu bola kering <code>T_db</code> alih-alih <code>T_wb</code> untuk merancang batas kapasitas <em>cooling tower</em>.</p>
</details>
<details>
<summary><h3>B. Perhitungan Kehilangan Air: Evaporasi, Drift, dan Blowdown</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menaksir kebutuhan air pengganti (<em>make-up water</em>) harian agar sistem pendingin pabrik tidak kering atau berkerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir kebutuhan air pengganti (<em>make-up water</em>) harian agar sistem pendingin pabrik tidak kering atau berkerak.</p>
<h4>Poin bahasan</h4><p>Tiga sumber kehilangan air: <strong>evaporasi (<code>E</code>)</strong> yang membuang panas, <strong>drift (<code>D</code>)</strong> tetesan terbawa angin (<code>&lt; 0,02%</code>), dan <strong>blowdown (<code>B</code>)</strong> yang sengaja dibuang agar mineral terlarut tidak menumpuk terlalu pekat.</p>
<h4>Definisi &amp; notasi</h4><p><code>E ≈ 0,00085 × V̇_circ × Range</code> (°F) atau <strong><code>E ≈ Q_load / h_fg</code></strong>; <strong><code>B = E / (COC − 1)</code></strong>, <code>COC</code> = <em>cycles of concentration</em> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung laju penguapan <code>E = Q / h_fg</code>. 2. Tetapkan batas <code>COC</code> sesuai kualitas air (lazim <code>3–6</code>). 3. Jumlahkan <code>Make-up = E + B + D</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Cooling tower berbeban <code>Q = 2,4 MW</code> (<code>h_fg = 2400 kJ/kg</code>): evaporasi <strong><code>E = 1,0 kg/s</code> (<code>3,6 m³/jam</code>)</strong>. Pada <code>COC = 4</code>, <em>blowdown</em> <code>B = 3,6 / (4 − 1) = 1,2 m³/jam</code>. Abaikan <em>drift</em> kecil → kebutuhan air <em>make-up</em> <strong><code>4,8 m³/jam</code></strong>. Latihan: hitung <code>B</code> jika <code>COC</code> dinaikkan ke <code>6</code>. Jawaban: <code>0,72 m³/jam</code> (lebih hemat air).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas detail pengolahan kimia inhibitor kerak/biocide.</p>
<h4>Keterkaitan</h4><p>Parameter biaya operasional tersembunyi pada fasilitas pabrik.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan <em>blowdown</em> dan membiarkan <code>COC</code> melonjak hingga seluruh pipa dipenuhi kerak kalsium.</p>
</details>
<details>
<summary><h3>C. Rasio Cairan terhadap Gas (<code>L/G</code>) dan Daya Kipas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami kompromi antara ukuran menara, debit udara kipas, dan kinerja pendekatan suhu (<em>approach</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami kompromi antara ukuran menara, debit udara kipas, dan kinerja pendekatan suhu (<em>approach</em>).</p>
<h4>Poin bahasan</h4><p>Menaikkan aliran udara kipas (menurunkan rasio <strong><code>L/G</code></strong>) mempermudah tercapainya <em>approach</em> kecil, namun menaikkan daya listrik kipas secara kubik (<code>∝ N³</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Rasio <code>L/G</code> lazim pada menara <em>induced-draft</em> counterflow berkisar <strong><code>0,8–1,5 kg_air/kg_udara</code></strong> (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>L</code> dari <code>Q / (c_p · Range)</code>. 2. Pilih <code>L/G</code> target dan hitung <code>G</code>. 3. Evaluasi pemakaian VFD pada kipas saat beban pabrik atau suhu malam turun.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>L = 80 kg/s</code> dengan <code>L/G = 1,0</code>, dibutuhkan udara <code>G = 80 kg/s</code> (<code>~68 m³/s</code>). Memasang VFD untuk menurunkan kipas <code>20%</code> saat malam dingin memotong daya kipas sebesar <strong><code>49%</code></strong>! Latihan: hitung <code>G</code> jika <code>L/G = 1,25</code>. Jawaban: <code>64 kg/s</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis kinerja dasar; rincian kurva Merkel dibahas di literatur khusus <em>cooling tower</em>.</p>
<h4>Keterkaitan</h4><p>Aplikasi hukum afinitas kipas pada skala megawatt.</p>
<h4>Kesalahan umum</h4><p>Menjalankan seluruh kipas menara pada <code>100% rpm</code> sepanjang malam ketika <code>T_wb</code> turun tajam.</p>
</details>
<details>
<summary><h3>D. Risiko Kebuntuan <em>Fill</em> dan Pertumbuhan Biofilm (<em>Legionella</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali dampak kerusakan <em>packing/fill</em> terhadap efisiensi serta kewajiban sanitasi air menara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali dampak kerusakan <em>packing/fill</em> terhadap efisiensi serta kewajiban sanitasi air menara.</p>
<h4>Poin bahasan</h4><p>Lembaran <em>fill</em> meningkatkan luas kontak air–udara. Bila tertutup lumpur, lumut, atau kerak, air mengalir pintas (<em>channeling</em>) tanpa menguap optimal dan <em>approach</em> melonjak. Air hangat (<code>25–45 °C</code>) juga berisiko menumbuhkan bakteri <em>Legionella</em> bila tanpa <em>biocide</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Pantau kenaikan <em>approach</em> <code>&gt; 2 °C</code> sebagai sinyal awal penyumbatan <em>fill</em> atau nozel semprot (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Inspeksi pola semprotan nozel distribusi air agar merata. 2. Cek kebersihan lembaran <em>fill</em> dan <em>drift eliminator</em>. 3. Terapkan program <em>biocide</em> berkala.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <em>fill</em> kotor menaikkan <em>approach</em> dari <code>4 °C</code> menjadi <code>7 °C</code>, maka suhu air pendingin ke kondensor <em>chiller</em> ikut naik <code>+3 °C</code>, memboroskan daya listrik <em>chiller</em> sekitar <strong><code>6–9%</code></strong>. Latihan: apa fungsi <em>drift eliminator</em>? Jawaban: menangkap tetesan air agar tidak terbang mencemari lingkungan.</p>
<h4>Batas Cakupan</h4><p>Aspek keselamatan dan perawatan lingkungan industri.</p>
<h4>Keterkaitan</h4><p>Menautkan kinerja termal dengan K3 pabrik.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perawatan <em>biocide</em> dan <em>fill</em> pada menara di samping saluran udara masuk gedung.</p>
</details>
<details>
<summary><h3>E. Pemilihan <em>Counterflow</em> vs <em>Crossflow</em> di Lahan Terbatas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan dua arah aliran udara terhadap air jatuh pada instalasi atap gedung maupun pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan dua arah aliran udara terhadap air jatuh pada instalasi atap gedung maupun pabrik.</p>
<h4>Poin bahasan</h4><p><strong>Counterflow</strong> (udara naik melawan air jatuh) umumnya lebih kompak dan efisien untuk ruang sempit. <strong>Crossflow</strong> (udara melintas horizontal) memudahkan pembersihan bak atas dan punya rugi tekanan udara lebih rendah.</p>
<h4>Definisi &amp; notasi</h4><p>Keduanya dapat mencapai <em>approach</em> <code>3–5 °C</code> bila dirawat dengan benar (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi luas lahan tersedia dan batas beban atap. 2. Pertimbangkan kemudahan perawatan nozel/bak. 3. Pastikan jarak bebas <em>intake</em> dari uap buang (<em>recirculation</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada area pabrik padat, desain <em>counterflow</em> berdimensi tapak <code>15–20%</code> lebih kecil untuk kapasitas <code>Q = 5 MW</code> dibanding <em>crossflow</em> setara. Latihan: jenis mana yang umumnya memiliki tekanan pompa angkat lebih rendah? Jawaban: <em>crossflow</em> dengan distribusi gravitasi terbuka.</p>
<h4>Batas Cakupan</h4><p>Panduan seleksi konseptual.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus utilitas air menuju pembangkit daya Bab 5–6.</p>
<h4>Kesalahan umum</h4><p>Memasang <em>cooling tower</em> di bawah cerobong uap buang atau di sisi bangunan tanpa sirkulasi angin.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Studi Kasus 4: Penukar Panas pada PLTU/PLTGU (Bleed &amp; Deaerator)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas peran krusial <em>feedwater heater</em> (<em>bleed steam</em>) dan <em>deaerator</em> dalam menaikkan efisiensi siklus daya uap tanpa membahas operasi turbin rinci.</p>
<details>
<summary><h3>A. Konsep Pemanas Air Pengisi (<em>Feedwater Heater</em>) Tertutup</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa menyedot sedikit uap dari turbin (<em>bleed steam</em>) justru menaikkan efisiensi termal total PLTU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa menyedot sedikit uap dari turbin (<em>bleed steam</em>) justru menaikkan efisiensi termal total PLTU.</p>
<h4>Poin bahasan</h4><p>Menyedot uap ekstraksi bertekanan menengah untuk memanaskan air umpan sebelum masuk boiler menaikkan <strong>suhu rata-rata penambahan kalor</strong> dan mengurangi kalor laten yang terbuang sia-sia di kondensor laut.</p>
<h4>Definisi &amp; notasi</h4><p><code>ṁ_bleed (h_steam − h_drain) = ṁ_fw c_p (T_fw,out − T_fw,in)</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan kenaikan suhu air umpan (<code>ΔT_fw</code>). 2. Ambil selisih entalpi uap ekstraksi sampai menjadi kondensat cair. 3. Selesaikan fraksi massa uap ekstraksi <code>y = ṁ_bleed / ṁ_fw</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Air umpan <code>100 kg/s</code> dipanaskan <code>ΔT = 40 °C</code> (<code>Q = 100 × 4,2 × 40 = 16,8 MW</code>). Bila uap ekstraksi melepas <code>Δh = 2100 kJ/kg</code>, maka <code>ṁ_bleed = 16.800 / 2100 = 8,0 kg/s</code> (<code>8%</code> fraksi ekstraksi). Latihan: hitung <code>ṁ_bleed</code> jika <code>ΔT = 50 °C</code>. Jawaban: <code>10,0 kg/s</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada neraca panas penukar panasnya; detail turbin dan siklus Rankine ada di Buku 25–26.</p>
<h4>Keterkaitan</h4><p>Aplikasi nyata <em>shell-and-tube</em> bertekanan tinggi.</p>
<h4>Kesalahan umum</h4><p>Mengira mengambil uap dari turbin untuk memanaskan air boiler pasti merugikan efisiensi pabrik.</p>
</details>
<details>
<summary><h3>B. Indikator Kinerja <em>Terminal Temperature Difference</em> (TTD)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan dua parameter suhu lapangan sederhana (<code>TTD</code> dan <code>DCA</code>) untuk mendiagnosis kerusakan <em>feedwater heater</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan dua parameter suhu lapangan sederhana (<code>TTD</code> dan <code>DCA</code>) untuk mendiagnosis kerusakan <em>feedwater heater</em>.</p>
<h4>Poin bahasan</h4><p><strong><code>TTD</code></strong> = <code>T_sat,steam − T_fw,out</code> (normal <code>1–3 °C</code>). Jika <code>TTD</code> naik ke <code>8–12 °C</code>, artinya terjadi <em>fouling</em> tabung, gas tak terkondensasi menumpuk, atau level kondensat terlalu tinggi menutupi tabung.</p>
<h4>Definisi &amp; notasi</h4><p><strong><code>DCA</code></strong> (<em>Drain Cooler Approach</em>) = <code>T_drain,out − T_fw,in</code> (normal <code>5–8 °C</code>) (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>T_sat</code> dari tekanan uap <em>bleed</em> di sisi <em>shell</em>. 2. Kurangkan <code>T_fw,out</code> untuk memperoleh <code>TTD</code>. 3. Bandingkan dengan nilai dasar (<em>baseline</em>) komisioning.</p>
<h4>Contoh &amp; latihan</h4><p>Tekanan <em>bleed</em> memberi <code>T_sat = 200 °C</code>, air umpan keluar tercatat <code>190 °C</code>: <strong><code>TTD = 10 °C</code></strong> (seharusnya <code>2 °C</code>!). Kehilangan <code>8 °C</code> ini dapat menurunkan efisiensi PLTU sekitar <code>0,15–0,25%</code> (<em>heat rate</em> memburuk). Latihan: hitung <code>DCA</code> jika <code>T_drain = 162 °C</code> dan <code>T_fw,in = 155 °C</code>. Jawaban: <code>7 °C</code> (normal).</p>
<h4>Batas Cakupan</h4><p>Diagnostik sederhana berbasis instrumen yang sudah terpasang.</p>
<h4>Keterkaitan</h4><p>Menautkan operasi PLTU dengan <em>troubleshooting</em> Bab 10.</p>
<h4>Kesalahan umum</h4><p>Membiarkan <code>TTD</code> naik bertahun-tahun karena unit masih mampu menghasilkan daya penuh.</p>
</details>
<details>
<summary><h3>C. Peran <em>Deaerator</em> sebagai Penukar Panas Kontak Langsung</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami bagaimana <em>deaerator</em> membuang gas oksigen terlarut (<code>O_2</code>) sambil memanaskan air umpan hingga tepat jenuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana <em>deaerator</em> membuang gas oksigen terlarut (<code>O_2</code>) sambil memanaskan air umpan hingga tepat jenuh.</p>
<h4>Poin bahasan</h4><p>Berbeda dari <em>heater</em> tertutup berpipa, <strong>deaerator</strong> adalah penukar panas kontak langsung (<em>open FWH</em>) tempat air disemprotkan bertemu uap panas. Sambil memanaskan air ke <code>T_sat</code>, gas korosif <code>O_2</code> dan <code>CO_2</code> terlepas keluar lewat <em>vent</em> hingga <code>&lt; 7 ppb</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ṁ_steam = ṁ_fw,in · (h_sat − h_fw,in) / (h_steam − h_sat)</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan tabel uap pada tekanan kerja <em>deaerator</em> (misal <code>5–8 bar</code>). 2. Hitung kebutuhan uap agar air mencapai titik jenuh <code>h_sat</code>. 3. Pastikan jalur <em>vent</em> uap kecil tetap terbuka.</p>
<h4>Contoh &amp; latihan</h4><p>Air <code>90 kg/s</code> masuk pada <code>110 °C</code> (<code>h ≈ 462 kJ/kg</code>), dipanaskan ke jenuh <code>159 °C</code> (<code>6 bar</code>, <code>h_sat = 670 kJ/kg</code>) memakai uap <code>h = 2760 kJ/kg</code>: <code>ṁ_s = 90 × (670 − 462)/(2760 − 670) = 8,96 kg/s</code>. Latihan: mengapa <em>vent</em> deaerator tidak boleh ditutup penuh? Jawaban: agar gas <code>O_2</code> yang sudah lepas tidak terjebak dan kembali larut.</p>
<h4>Batas Cakupan</h4><p>Fokus pada neraca panas dan deaerasi termal; kimia <em>oxygen scavenger</em> di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 5/A dengan tipe kontak langsung.</p>
<h4>Kesalahan umum</h4><p>Menutup katup <em>vent</em> kecil deaerator demi menghemat uap sehingga pipa boiler cepat keropos berkarat.</p>
</details>
<details>
<summary><h3>D. Kondensor Permukaan PLTU dan Pengaruh Suhu Air Laut</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis dampak kenaikan <code>1–2 °C</code> suhu air pendingin laut terhadap vakum kondensor dan daya turbin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis dampak kenaikan <code>1–2 °C</code> suhu air pendingin laut terhadap vakum kondensor dan daya turbin.</p>
<h4>Poin bahasan</h4><p>Kondensor PLTU bekerja pada vakum dalam (<code>~0,05–0,08 bar</code>, <code>T_cond ≈ 33–42 °C</code>). Kenaikan suhu air laut masuk langsung menaikkan <code>T_cond</code> dan tekanan balik turbin, memangkas keluaran megawatt pembangkit.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_cond ≈ ṁ_sw c_p,sw ΔT_sw</code> (lazim <code>ΔT_sw = 7–10 °C</code>) (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung debit air laut sangat besar yang dibutuhkan untuk beban ratusan megawatt. 2. Pantau <em>cleanliness factor</em> tabung titanium terhadap <em>biofouling</em> kerang/lumut.</p>
<h4>Contoh &amp; latihan</h4><p>PLTU <code>300 MW_e</code> membuang panas kondensor <code>Q ≈ 420 MW_th</code>. Dengan <code>ΔT_sw = 8 °C</code> (<code>c_p = 4000 J/kg·K</code>), debit air laut mencapai <strong><code>13.125 kg/s</code> (<code>~13 m³/s</code>!)</strong>. Latihan: hitung kenaikan <code>ΔT_sw</code> jika pompa air laut turun kapasitas ke <code>10 m³/s</code>. Jawaban: <code>10,5 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar beban termal kondensor pembangkit besar.</p>
<h4>Keterkaitan</h4><p>Skala terbesar penukar panas <em>shell-and-tube</em> dalam Buku 48.</p>
<h4>Kesalahan umum</h4><p>Memakai nilai <code>c_p</code> air tawar murni tanpa koreksi kecil air laut dan mengabaikan <em>biofouling</em>.</p>
</details>
<details>
<summary><h3>E. Pemilihan Material Tabung terhadap Korosi Air Pendingin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan tembaga–nikel, baja tahan karat, dan titanium untuk tabung kondensor laut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan tembaga–nikel, baja tahan karat, dan titanium untuk tabung kondensor laut.</p>
<h4>Poin bahasan</h4><p><strong>Titanium</strong> memiliki konduktivitas lebih rendah dari tembaga, tetapi sangat kebal korosi air laut sehingga dindingnya bisa dibuat amat tipis (<code>0,5–0,7 mm</code>), menghasilkan <code>U</code> kompetitif dengan umur <code>&gt; 30 tahun</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Hambatan dinding <code>t / k</code> tetap kecil selama dinding tabung tipis (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi salinitas dan keberadaan pasir abrasif. 2. Hitung <code>t / k</code> untuk membandingkan kandidat. 3. Pilih material tahan erosi agar bebas kebocoran air laut masuk ke air boiler ultra-murni.</p>
<h4>Contoh &amp; latihan</h4><p>Tabung titanium <code>t = 0,5 mm</code> (<code>k = 21 W/m·K</code>) memberi <code>R_w = 2,38×10⁻⁵ m²·K/W</code>, hanya sekitar <code>6–8%</code> dari resistansi total <code>R_tot ≈ 3,5×10⁻⁴ m²·K/W</code>! Latihan: mengapa kebocoran sekecil apa pun di kondensor laut berbahaya? Jawaban: garam klorida merusak pipa boiler dan sudu turbin.</p>
<h4>Batas Cakupan</h4><p>Ringkasan seleksi material aplikasi daya.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus PLTU menuju regenerator turbin gas Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menolak titanium hanya karena angka konduktivitasnya <code>k</code> tampak lebih kecil daripada kuningan.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Studi Kasus 5: Regenerator / Rekuperator Turbin Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji pemanfaatan panas gas buang bersuhu tinggi (<code>500–600 °C</code>) untuk memanaskan udara tekan sebelum ruang bakar.</p>
<details>
<summary><h3>A. Konsep Penghematan Bahan Bakar dengan Rekuperator</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung penurunan kebutuhan bahan bakar ruang bakar ketika udara masuk telah dipanaskan awal oleh gas buang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penurunan kebutuhan bahan bakar ruang bakar ketika udara masuk telah dipanaskan awal oleh gas buang.</p>
<h4>Poin bahasan</h4><p>Udara keluar kompresor turbin gas bersuhu <code>~250–350 °C</code>, sementara gas buang turbin masih sangat panas (<code>~500–600 °C</code>). Memasang <strong>rekuperator</strong> memindahkan panas tersebut ke udara tekan sehingga bahan bakar ruang bakar terpangkas <strong><code>20–35%</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Efektivitas: <strong><code>ε = (T_air,out − T_air,in) / (T_gas,in − T_air,in)</code></strong> (lazim <code>ε = 0,75–0,88</code>) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil <code>T_air,in</code> (keluar kompresor) dan <code>T_gas,in</code> (keluar turbin). 2. Evaluasi <code>T_air,out = T_air,in + ε(T_gas,in − T_air,in)</code>. 3. Hitung penghematan panas bahan bakar <code>Q_rec = ṁ_air c_p (T_air,out − T_air,in)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin mikro <code>ṁ_air = 1,0 kg/s</code>, <code>T_air,in = 250 °C</code>, <code>T_gas,in = 580 °C</code>, <code>ε = 0,80</code>: udara naik menjadi <code>T_air,out = 250 + 0,8(330) = 514 °C</code>, menghemat <strong><code>Q_rec ≈ 277 kW</code></strong> panas bahan bakar (<code>c_p = 1,05 kJ/kg·K</code>)! Latihan: hitung <code>T_air,out</code> jika <code>ε = 0,70</code>. Jawaban: <code>481 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar konsep regenerasi; siklus Brayton penuh dibahas di Buku 25–26.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung metrik efektivitas <code>ε</code> dari Buku 42.</p>
<h4>Kesalahan umum</h4><p>Memasang rekuperator pada turbin berasio tekan amat tinggi di mana <code>T_air,in</code> sudah mendekati atau melampaui <code>T_gas,in</code>.</p>
</details>
<details>
<summary><h3>B. Kompromi Efektivitas (<code>ε</code>) terhadap Penurunan Tekanan (<code>Δp</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa mengejar <code>ε = 0,95</code> justru dapat menurunkan daya listrik bersih turbin gas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa mengejar <code>ε = 0,95</code> justru dapat menurunkan daya listrik bersih turbin gas.</p>
<h4>Poin bahasan</h4><p>Menaikkan <code>ε</code> menuntut luas permukaan jauh lebih besar (<code>NTU</code> melonjak eksponensial!), yang sekaligus memperbesar rugi tekanan sisi udara dan sisi gas buang. Setiap <code>1%</code> rugi tekanan total memangkas daya bersih turbin <strong><code>~1–1,5%</code></strong>!</p>
<h4>Definisi &amp; notasi</h4><p>Rentang kompromi optimal umumnya <code>ε = 0,80–0,87</code> dengan total rugi <code>Δp/p &lt; 3–4%</code> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan penghematan bahan bakar terhadap penalti daya kompresor akibat <code>Δp</code>. 2. Evaluasi ukuran dan berat fisik inti rekuperator. 3. Pilih titik puncak <em>net efficiency</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Menaikkan <code>ε</code> dari <code>0,85</code> (<code>NTU ≈ 5,7</code>) ke <code>0,92</code> (<code>NTU ≈ 11,5</code>) menggandakan luas dan biaya logam paduan panas sekaligus menaikkan <code>Δp</code> hampir <code>2×</code>! Latihan: hitung perbandingan <code>NTU</code> kasar untuk <code>C_r = 1</code> (<code>NTU = ε / (1 − ε)</code>). Jawaban: <code>11,5 / 5,67 = 2,03×</code>.</p>
<h4>Batas Cakupan</h4><p>Keseimbangan termo–hidrolik pada aliran gas–gas.</p>
<h4>Keterkaitan</h4><p>Menunjukkan batas praktis desain <code>ε</code> tinggi.</p>
<h4>Kesalahan umum</h4><p>Hanya memaksimalkan efektivitas <code>ε</code> tanpa memasukkan rugi tekanan sisi gas buang.</p>
</details>
<details>
<summary><h3>C. Beda Rekuperator (Statis) vs Regenerator (Berputar)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan penukar panas pelat statis dengan roda keramik/logam berputar pada instalasi gas buang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan penukar panas pelat statis dengan roda keramik/logam berputar pada instalasi gas buang.</p>
<h4>Poin bahasan</h4><p><strong>Rekuperator</strong> memisahkan dua aliran gas secara permanen lewat dinding tipis (bebas bocor silang). <strong>Regenerator putar</strong> (<em>rotary wheel</em>) memakai matriks penyimpan panas yang berputar bergantian—sangat kompak tetapi rentan kebocoran kecil antar-aliran.</p>
<h4>Definisi &amp; notasi</h4><p>Kebocoran silang (<em>carryover + seal leakage</em>) pada roda putar umumnya <code>2–5%</code> (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan rekuperator pelat pada turbin gas bertekanan tinggi (<code>p_air ≫ p_gas</code>). 2. Gunakan regenerator putar (<em>air preheater</em> Ljungström) pada boiler PLTU bertekanan rendah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada PLTU batu bara, <em>air preheater</em> putar menurunkan suhu gas buang dari <code>350 °C</code> ke <code>130 °C</code>, menaikkan efisiensi boiler sekitar <code>8–10%</code>! Latihan: mengapa roda putar jarang dipakai pada turbin gas <code>15 bar</code>? Jawaban: segel putar sulit menahan selisih tekanan <code>14 bar</code> tanpa kebocoran besar.</p>
<h4>Batas Cakupan</h4><p>Komparasi arsitektur gas–gas industri.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 5 (PLTU) dan Bab 6 (turbin gas).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan risiko korosi titik embun asam sulfat saat mendinginkan gas buang boiler terlalu rendah (<code>&lt; 120 °C</code>).</p>
</details>
<details>
<summary><h3>D. Tantangan Tegangan Termal dan Pemilihan Material</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali mengapa rekuperator sering retak di sisi panas akibat <em>start-up</em> dan <em>shut-down</em> cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali mengapa rekuperator sering retak di sisi panas akibat <em>start-up</em> dan <em>shut-down</em> cepat.</p>
<h4>Poin bahasan</h4><p>Sisi masuk gas buang (<code>600 °C</code>) dan sisi masuk udara (<code>250 °C</code>) menciptakan gradien suhu <code>&gt; 300 °C</code> pada satu inti tipis. Pada mesin berulang kali nyala–mati, kelelahan termal (<em>thermal fatigue</em>) adalah penyebab kegagalan utama.</p>
<h4>Definisi &amp; notasi</h4><p>Material umum: baja tahan karat austenitik <code>347/310S</code> (<code>≤ 700 °C</code>) atau paduan nikel <em>Inconel</em> (<code>&gt; 700 °C</code>) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Batasi laju pemanasan awal saat <em>start-up</em>. 2. Rancang sambungan fleksibel (<em>expansion joint/bellows</em>). 3. Gunakan material tahan oksidasi suhu tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat baja tahan karat sepanjang <code>1 m</code> yang dipanaskan <code>ΔT = 400 °C</code> (<code>α ≈ 17×10⁻⁶ /K</code>) memuai <strong><code>6,8 mm</code></strong>! Jika dijepit kaku, tegangan internal langsung melampaui batas luluh. Latihan: hitung pemuaian untuk pelat sepanjang <code>1,5 m</code>. Jawaban: <code>10,2 mm</code>.</p>
<h4>Batas Cakupan</h4><p>Aspek keandalan mekanis suhu tinggi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan <em>retrofit</em> dan inspeksi Bab 12.</p>
<h4>Kesalahan umum</h4><p>Mengelas kaku pelat panas ke rangka dingin tanpa celah ekspansi termal.</p>
</details>
<details>
<summary><h3>E. Pemanfaatan Panas Buang PLTGU (HRSG Ringkas)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan peran pemanasan udara rekuperator dengan <em>Heat Recovery Steam Generator</em> (HRSG) pada PLTGU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan peran pemanasan udara rekuperator dengan <em>Heat Recovery Steam Generator</em> (HRSG) pada PLTGU.</p>
<h4>Poin bahasan</h4><p>Pada <strong>PLTGU</strong> (<em>combined cycle</em>), gas buang turbin gas (<code>~580 °C</code>) tidak dikembalikan ke ruang bakar, melainkan dipakai merebus air menjadi uap penggerak turbin uap sekunder. Efisiensi total pembangkit pun melonjak dari <code>~38%</code> ke <strong><code>&gt; 60%</code></strong>!</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_HRSG = ṁ_gas c_p,gas (T_gas,in − T_stack)</code> (dengan batas <code>T_stack ≈ 90–120 °C</code>) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung panas gas buang tersedia sampai batas <em>stack</em>. 2. Rancang susunan pipa <em>superheater–evaporator–economizer</em>. 3. Jaga <em>pinch point</em> di sekitar <code>8–12 °C</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Gas buang <code>ṁ = 400 kg/s</code> didinginkan dari <code>580 °C</code> ke <code>100 °C</code> (<code>c_p = 1,1 kJ/kg·K</code>): panas terserap HRSG <strong><code>211 MW_th</code></strong>—cukup memutar turbin uap tambahan <code>~70 MW_e</code> tanpa bahan bakar ekstra! Latihan: hitung <code>Q</code> bila <code>T_stack</code> naik menjadi <code>140 °C</code>. Jawaban: <code>193,6 MW_th</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar neraca panas HRSG; desain siklus gabungan penuh di Buku 25–26.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus pembangkit daya.</p>
<h4>Kesalahan umum</h4><p>Menurunkan <code>T_stack</code> di bawah titik embun asam gas buang demi mengejar beberapa persen panas ekstra.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Studi Kasus 6: Sistem Pemulihan Panas Limbah (WHR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemanfaatan panas buang suhu sedang–rendah (<code>80–300 °C</code>) dari kompresor, oven, atau air limbah industri.</p>
<details>
<summary><h3>A. Audit Sumber Panas Limbah di Pabrik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan suhu, debit, dan jadwal ketersediaan panas buang sebelum membeli penukar panas <em>waste heat recovery</em> (WHR).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan suhu, debit, dan jadwal ketersediaan panas buang sebelum membeli penukar panas <em>waste heat recovery</em> (WHR).</p>
<h4>Poin bahasan</h4><p>Banyak proyek WHR gagal bukan karena salah hitung <code>U</code>, melainkan karena <strong>jadwal tidak sinkron</strong> (sumber panas hanya ada siang hari, kebutuhan air panas ada malam hari) atau suhu terlalu dekat sehingga <code>ΔT</code> tidak ekonomis.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai energi exergi turun drastis pada suhu rendah: fokuskan prioritas awal pada <strong><code>T &gt; 120 °C</code></strong> dan operasi kontinu <code>&gt; 4000 jam/tahun</code> (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat suhu, debit, dan jam operasi sumber panas &amp; beban panas. 2. Hitung rasio sinkronisasi waktu. 3. Prioritaskan sumber suhu tinggi yang bersih dan dekat.</p>
<h4>Contoh &amp; latihan</h4><p>Pabrik tekstil membuang air panas <code>65 °C</code> (<code>5 kg/s</code>) selama <code>6000 jam/tahun</code> untuk memanaskan air masuk <code>25 °C</code>. Dengan <code>ε = 0,70</code>, panas terpulihkan <code>Q = 0,7 × 5 × 4,18 × 40 = 585 kW</code> (<code>3,51 GWh/tahun</code>). Latihan: hitung bila suhu masuk air dingin <code>30 °C</code>. Jawaban: <code>512 kW</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis kelayakan tahap pra-desain.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 1/E (ekonomi energi) dengan aplikasi pabrik.</p>
<h4>Kesalahan umum</h4><p>Merancang <em>heat exchanger</em> WHR mahal untuk sumber panas intermiten yang hanya beroperasi <code>2 jam/hari</code>.</p>
</details>
<details>
<summary><h3>B. Pemulihan Panas Kompresor Udara untuk Air Panas Proses</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bahwa <code>~80–90%</code> daya listrik kompresor udara industri sebenarnya berakhir menjadi panas yang dapat dipanen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa <code>~80–90%</code> daya listrik kompresor udara industri sebenarnya berakhir menjadi panas yang dapat dipanen.</p>
<h4>Poin bahasan</h4><p>Pada kompresor sekrup berpendingin oli, minyak panas (<code>~80–90 °C</code>) dapat dialirkan melalui <em>plate heat exchanger</em> tambahan untuk memanaskan air umpan boiler atau air mandi/pencucian pabrik.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_panen ≈ (0,70 hingga 0,85) × P_kompresor</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil rating daya poros kompresor. 2. Pasang PHE <em>double-wall</em> bila air dipakai untuk sanitasi agar aman dari kontaminasi oli. 3. Pertahankan katup <em>bypass</em> termal agar oli tidak terlalu dingin (<code>&gt; 65 °C</code>, cegah kondensasi uap air di oli).</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor <code>75 kW</code> menghasilkan potensi panas <code>~56 kW</code> (<code>75%</code>). Beroperasi <code>6000 jam/tahun</code>, ia memulihkan <code>336 MWh_th/tahun</code>—setara menghemat <code>~35.000 m³</code> gas alam per tahun! Latihan: hitung panas untuk kompresor <code>150 kW</code> (<code>75%</code>). Jawaban: <code>112,5 kW</code>.</p>
<h4>Batas Cakupan</h4><p>Aplikasi WHR paling cepat balik modal di pabrik manufaktur.</p>
<h4>Keterkaitan</h4><p>Menjelaskan sinergi utilitas pabrik.</p>
<h4>Kesalahan umum</h4><p>Mendinginkan oli kompresor terlalu rendah (<code>&lt; 60 °C</code>) sehingga uap air mengembun di dalam tangki oli dan merusak bantalan.</p>
</details>
<details>
<summary><h3>C. Economizer pada Cerobong Boiler Industri</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung penghematan gas/batu bara dari pemasangan <em>economizer</em> pemanas air umpan boiler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penghematan gas/batu bara dari pemasangan <em>economizer</em> pemanas air umpan boiler.</p>
<h4>Poin bahasan</h4><p>Setiap penurunan suhu gas buang boiler sebesar <strong><code>20–22 °C</code></strong> melalui <em>economizer</em> umumnya menaikkan efisiensi pembakaran boiler sekitar <strong><code>1%</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δη_boiler ≈ (T_flue,in − T_flue,out) / 21 °C</code> (pendekatan praktis untuk bahan bakar gas/minyak) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur suhu cerobong saat beban nominal. 2. Pastikan <code>T_flue,out</code> tetap di atas titik embun (gas alam <code>~60 °C</code>; bahan bakar bersulfur <code>~130–150 °C</code>). 3. Hitung penghematan bahan bakar tahunan.</p>
<h4>Contoh &amp; latihan</h4><p>Boiler <code>5 MW_th</code> menurunkan gas cerobong dari <code>230 °C</code> menjadi <code>146 °C</code> (<code>ΔT = 84 °C</code>): efisiensi naik <code>~4%</code>, menghemat <code>200 kW</code> bahan bakar kontinu. Pada <code>7000 jam/tahun</code> (<code>Rp1.000/kWh</code>), hemat <strong><code>Rp1,4 miliar/tahun</code></strong>. Latihan: berapa kenaikan suhu air umpan (<code>ṁ = 2 kg/s</code>) dari <code>200 kW</code>? Jawaban: <code>~23,9 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada neraca panas cerobong; desain korosi bersulfur di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 5–6 pada skala boiler pabrik.</p>
<h4>Kesalahan umum</h4><p>Memasang <em>economizer</em> berpipa baja karbon pada boiler batu bara bersulfur dengan suhu keluar <code>100 °C</code> hingga pipa habis terkorosi.</p>
</details>
<details>
<summary><h3>D. Penggunaan <em>Plate Heat Exchanger</em> (PHE) untuk Cairan Limbah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menilai keunggulan koefisien <code>U</code> tinggi dan kemudahan pembongkaran PHE pada pemulihan panas air limbah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai keunggulan koefisien <code>U</code> tinggi dan kemudahan pembongkaran PHE pada pemulihan panas air limbah.</p>
<h4>Poin bahasan</h4><p>Pelat bergelombang (<em>chevron</em>) menciptakan turbulensi tinggi bahkan pada kecepatan rendah sehingga <strong><code>U</code> mencapai <code>3–5×</code> lebih tinggi</strong> daripada <em>shell-and-tube</em> biasa dan dapat dibuka dibersihkan dengan mudah.</p>
<h4>Definisi &amp; notasi</h4><p><code>U_PHE ≈ 3000–6000 W/m²·K</code> untuk aplikasi air–ke–air bersih (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan air limbah disaring dari serat/partikel kasar (<code>&gt; 1–2 mm</code>) agar celah pelat <code>3–5 mm</code> tidak tersumbat. 2. Gunakan rangka baut agar jumlah pelat mudah ditambah di masa depan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk beban <code>Q = 585 kW</code>, <code>ΔT_lm = 12 °C</code>: dengan <em>shell-and-tube</em> (<code>U = 1200</code>) butuh <code>40,6 m²</code>, sedangkan PHE (<code>U = 4000</code>) hanya butuh <strong><code>12,2 m²</code></strong> (jejak lantai jauh lebih kecil!). Latihan: sebutkan batas tekanan/suhu utama PHE bergasket. Jawaban: sekitar <code>16–25 bar</code> dan <code>150–180 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Pemilihan tipe penukar panas untuk proyek WHR.</p>
<h4>Keterkaitan</h4><p>Berpasangan dengan Bab 10 (pembersihan <em>fouling</em>).</p>
<h4>Kesalahan umum</h4><p>Memakai PHE bercelah rapat untuk air limbah penuh serat kain tanpa saringan awal.</p>
</details>
<details>
<summary><h3>E. Pertimbangan <em>Thermal Storage</em> untuk Beban Tidak Sinkron</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan tangki air panas terisolasi (<em>buffer tank</em>) untuk menjembatani selisih jadwal sumber dan pemakai panas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan tangki air panas terisolasi (<em>buffer tank</em>) untuk menjembatani selisih jadwal sumber dan pemakai panas.</p>
<h4>Poin bahasan</h4><p>Ketika panas limbah tersedia melimpah di siang hari tetapi dibutuhkan pada pagi/malam, tangki penyimpan berisolasi menyimpan energi panas <code>Q_store = m c_p ΔT</code> agar potensi WHR tidak terbuang.</p>
<h4>Definisi &amp; notasi</h4><p><code>V_tank = E_simpan / (ρ c_p ΔT_guna)</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung total energi panas yang terjadi saat beban pemakai kosong (<code>kWh</code>). 2. Tentukan rentang suhu operasi tangki <code>ΔT_guna</code>. 3. Hitung volume tangki dan tambahkan isolasi tebal.</p>
<h4>Contoh &amp; latihan</h4><p>Menyimpan energi <code>200 kWh</code> (<code>720 MJ</code>) dengan beda suhu kerja <code>ΔT = 25 °C</code> memerlukan volume air <code>V = 720.000 / (4,18 × 25) = 6890 L</code> (<code>~6,9 m³</code>). Latihan: hitung volume bila <code>ΔT_guna = 40 °C</code>. Jawaban: <code>4,3 m³</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar konsep penyangga energi termal.</p>
<h4>Keterkaitan</h4><p>Solusi terhadap temuan audit jadwal Bab 7/A.</p>
<h4>Kesalahan umum</h4><p>Membatalkan proyek WHR menguntungkan hanya karena puncak produksi dan kebutuhan tidak terjadi pada jam yang sama persis.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Studi Kasus 7: Isolasi Ekonomis pada Pipa Uap (Steam Line)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis ketebalan isolasi optimum pada pipa uap pabrik dengan menyeimbangkan biaya pembelian isolasi terhadap biaya panas yang hilang.</p>
<details>
<summary><h3>A. Menghitung Rugi Panas Pipa Uap Telanjang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memperlihatkan besarnya kerugian energi dan bahaya keselamatan kerja pada pipa uap yang tidak terisolasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperlihatkan besarnya kerugian energi dan bahaya keselamatan kerja pada pipa uap yang tidak terisolasi.</p>
<h4>Poin bahasan</h4><p>Pipa uap <code>DN100</code> (<code>D_o = 114 mm</code>) bersuhu <code>180 °C</code> tanpa isolasi kehilangan panas sekitar <strong><code>600–800 W</code> per meter panjang</strong> melalui konveksi alami dan radiasi! Sepanjang <code>100 m</code>, itu setara membuang <code>~70 kW</code> bahan bakar terus-menerus.</p>
<h4>Definisi &amp; notasi</h4><p><code>q&#x27; = (h_conv + h_rad) · π D_o (T_s − T_a)</code> (dalam <code>W/m</code>) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur diameter luar <code>D_o</code>, panjang <code>L</code>, dan suhu permukaan <code>T_s</code>. 2. Hitung <code>h_tot = h_conv + h_rad</code> (untuk pipa panas baja tua, <code>h_tot ≈ 15–22 W/m²·K</code>). 3. Kalikan dengan <code>L</code> dan jam operasi tahunan.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa <code>D_o = 0,114 m</code>, <code>T_s = 180 °C</code>, <code>T_a = 30 °C</code>, <code>h_tot = 18 W/m²·K</code>: <strong><code>q&#x27; = 18 × π × 0,114 × 150 = 967 W/m</code></strong>! Untuk <code>50 m</code> selama <code>8000 jam/tahun</code>, hilang <code>387 MWh/tahun</code> (<code>≈ Rp464 juta/tahun</code>!). Latihan: berapa <code>q&#x27;</code> bila <code>T_s = 120 °C</code> (<code>h_tot = 14</code>)? Jawaban: <code>~451 W/m</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pipa lurus; kehilangan katup/flensa dibahas di subbab 8/D.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung konduksi silinder, konveksi, dan radiasi.</p>
<h4>Kesalahan umum</h4><p>Membiarkan <code>2–3 meter</code> pipa dekat flensa/katup telanjang dengan anggapan &#x27;cuma sedikit&#x27;.</p>
</details>
<details>
<summary><h3>B. Konsep Ketebalan Isolasi Ekonomis (<em>Economic Thickness</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menemukan ketebalan isolasi optimum tempat jumlah biaya tahunan energi terbuang dan cicilan biaya isolasi mencapai minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan ketebalan isolasi optimum tempat jumlah biaya tahunan energi terbuang dan cicilan biaya isolasi mencapai minimum.</p>
<h4>Poin bahasan</h4><p>Menambah isolasi dari <code>0</code> ke <code>50 mm</code> memangkas rugi panas <strong><code>~90%</code></strong> (balik modal dalam hitungan bulan!). Menambah dari <code>100 mm</code> ke <code>200 mm</code> hanya memangkas sedikit panas ekstra sementara biaya jaket aluminium dan pemasangan terus naik.</p>
<h4>Definisi &amp; notasi</h4><p>Total biaya tahunan: <code>C_tot(t) = C_energi(t) + C_isolasi_tahunan(t)</code> → minimum di <code>dC_tot/dt = 0</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rugi panas <code>q&#x27;(t)</code> untuk <code>t = 25, 50, 75, 100 mm</code>. 2. Ubah tiap penghematan menjadi nilai uang tahunan. 3. Bandingkan dengan biaya amortisasi isolasi + jaket pelindung.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pipa <code>DN100</code> (<code>180 °C</code>), <em>rockwool</em> (<code>k = 0,045 W/m·K</code>): telanjang <code>967 W/m</code>, tebal <code>25 mm</code> <code>~120 W/m</code>, tebal <code>50 mm</code> <code>~75 W/m</code>, tebal <code>100 mm</code> <code>~47 W/m</code>. Lonjakan terbesar jelas di <code>0 → 50 mm</code> (<code>−92%</code>!). Latihan: mengapa <code>200 mm</code> jarang ekonomis? Jawaban: biaya tambahan isolasi &amp; jaket melampaui nilai penghematan <code>~15 W/m</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kasus khusus <em>critical radius</em> yang hanya terjadi pada pipa super tipis (<code>r_o &lt; k/h</code>).</p>
<h4>Keterkaitan</h4><p>Penerapan analisis biaya optimum Bab 1/E.</p>
<h4>Kesalahan umum</h4><p>Menerapkan tebal isolasi sama untuk pipa <code>80 °C</code> dan pipa uap superpanas <code>400 °C</code>.</p>
</details>
<details>
<summary><h3>C. Batas Suhu Permukaan Aman Sentuh (<em>Personnel Protection</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memastikan suhu luar jaket aluminium isolasi selalu aman disentuh operator sesuai standar keselamatan kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan suhu luar jaket aluminium isolasi selalu aman disentuh operator sesuai standar keselamatan kerja.</p>
<h4>Poin bahasan</h4><p>Meski secara ekonomi ketebalan tipis mungkin cukup, regulasi K3 (misal OSHA/ASTM C1055) umumnya membatasi suhu luar maksimum <strong><code>≤ 60 °C</code></strong> pada pipa yang dapat terjangkau tangan manusia guna mencegah luka bakar.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat K3: <code>T_surface,outer ≤ 60 °C</code> (terutama pada logam pelindung konduktif) (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>T_surface</code> luar untuk ketebalan isolasi ekonomis. 2. Bila <code>&gt; 60 °C</code>, tebalkan isolasi hingga lolos batas K3. 3. Cek kondisi tanpa angin (<em>worst-case</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Isolasi <code>25 mm</code> pada uap <code>220 °C</code> mungkin sudah memangkas panas <code>85%</code>, tetapi suhu luar jaket masih <code>~72 °C</code> (berisiko melepuh!). Menaikkan tebal ke <code>50 mm</code> menurunkannya aman ke <strong><code>~50 °C</code></strong>. Latihan: mengapa jaket aluminium mengilap bersuhu sedikit lebih tinggi dari cat matte? Jawaban: emisivitas rendah mengurangi pembuangan radiasi.</p>
<h4>Batas Cakupan</h4><p>Standar keselamatan industri dasar.</p>
<h4>Keterkaitan</h4><p>Melengkapi kriteria ekonomi Bab 8/B.</p>
<h4>Kesalahan umum</h4><p>Hanya mengejar waktu balik modal terpendek sambil mengabaikan risiko luka bakar operator.</p>
</details>
<details>
<summary><h3>D. Isolasi Katup dan Flensa Menggunakan Jaket Lepas-Pasang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur besarnya energi yang bocor dari satu buah <em>gate valve</em> atau pasang flensa yang sengaja dibiarkan telanjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur besarnya energi yang bocor dari satu buah <em>gate valve</em> atau pasang flensa yang sengaja dibiarkan telanjang.</p>
<h4>Poin bahasan</h4><p>Sebagai aturan praktis, satu pasang flensa telanjang kehilangan panas setara <strong><code>~0,6–1,0 m</code></strong> pipa telanjang, dan satu <em>gate valve</em> setara <strong><code>~1,2–1,8 m</code></strong> pipa telanjang. Jaket kain isolasi <em>velcro</em> (<em>removable blanket</em>) memungkinkan perawatan tanpa merusak isolasi.</p>
<h4>Definisi &amp; notasi</h4><p>Investasi jaket katup lepas-pasang lazimnya balik modal dalam <strong><code>3–12 bulan</code></strong> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah katup dan pasang flensa telanjang di seluruh pabrik memakai kamera IR. 2. Gunakan panjang ekuivalen pipa telanjang untuk menaksir rugi <code>kW</code>. 3. Prioritaskan ukuran terbesar dan suhu tertinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Sepuluh buah <em>gate valve</em> <code>DN100</code> (<code>180 °C</code>) telanjang setara <code>15 m</code> pipa telanjang (<code>15 × 967 W ≈ 14,5 kW</code>). Selama <code>8000 jam/tahun</code> (<code>Rp1.200/kWh</code>), kerugian mencapai <strong><code>Rp139 juta/tahun</code></strong>! Latihan: sebutkan alasan utama teknisi enggan mengisolasi katup secara permanen. Jawaban: sulit dibuka saat kebocoran gasket/servis.</p>
<h4>Batas Cakupan</h4><p>Peluang penghematan cepat paling sering terlewat di pabrik.</p>
<h4>Keterkaitan</h4><p>Menautkan audit termal kamera IR dengan penghematan energi.</p>
<h4>Kesalahan umum</h4><p>Mengisolasi rapi seluruh pipa lurus sambil meninggalkan puluhan katup uap telanjang.</p>
</details>
<details>
<summary><h3>E. Dampak Isolasi Basah (<em>Corrosion Under Insulation</em>, CUI)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan bagaimana air hujan yang menyusup merusak kinerja termal <em>rockwool</em> sekaligus memicu korosi pipa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana air hujan yang menyusup merusak kinerja termal <em>rockwool</em> sekaligus memicu korosi pipa.</p>
<h4>Poin bahasan</h4><p>Konduktivitas air (<code>0,6 W/m·K</code>) <strong><code>~15×</code> lebih buruk</strong> daripada <em>rockwool</em> kering (<code>0,04 W/m·K</code>). Isolasi yang basah tidak hanya memboroskan panas, tetapi juga memerangkap air di permukaan pipa baja memicu <strong>CUI</strong> yang tak terlihat.</p>
<h4>Definisi &amp; notasi</h4><p>Jaket aluminium/stainless harus dirangkai tumpang tindih ke bawah (<em>overlapping shingle</em>) dan disegel <em>sealant</em> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan kamera IR untuk mendeteksi bercak panas tidak normal pada isolasi luar ruang (tanda air masuk). 2. Perbaiki segel sambungan jaket dan hindari <em>rockwool</em> menumpuk air di titik rendah. 3. Lakukan inspeksi ketebalan pipa berkala pada zona rentan CUI (<code>50–175 °C</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>10 m</code> isolasi pipa <code>DN100</code> basah jenuh sehingga <code>k_eff</code> naik <code>5×</code>, rugi panas melonjak dari <code>750 W</code> menjadi <strong><code>~3,5 kW</code></strong>—sekaligus berisiko memicu kebocoran pipa akibat korosi. Latihan: rentang suhu mana yang paling rawan CUI pada baja karbon? Jawaban: <code>~50–175 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Isu integritas mekanis &amp; perawatan isolasi luar ruang.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus pipa uap menuju pemodelan <em>fouling</em> Bab 9–10.</p>
<h4>Kesalahan umum</h4><p>Memasang sambungan jaket logam menghadap ke atas sehingga menampung air hujan masuk ke dalam isolasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Katalog Mekanisme Fouling dan Pemodelannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan enam mekanisme pengotoran penukar panas agar pembaca mampu memilih strategi pencegahan yang tepat.</p>
<details>
<summary><h3>A. Enam Kategori Fouling dalam Industri</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan <em>scaling</em>, <em>particulate</em>, <em>biological</em>, <em>chemical reaction</em>, <em>corrosion</em>, dan <em>freezing fouling</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan <em>scaling</em>, <em>particulate</em>, <em>biological</em>, <em>chemical reaction</em>, <em>corrosion</em>, dan <em>freezing fouling</em>.</p>
<h4>Poin bahasan</h4><p>Tidak semua kotoran diatasi dengan cara sama: <strong>scaling</strong> (kerak kalsium) dilarutkan asam/inhibitor; <strong>biofouling</strong> (lumut/kerang) dicegah klorinasi/biocide; <strong>particulate</strong> (lumpur) dicegah dengan kecepatan alir cukup dan filter; <strong>coking</strong> dicegah dengan menjaga suhu dinding.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_tot = 1/U_dirty = 1/U_clean + R_f,h + R_f,c</code> (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil sampel endapan saat pembongkaran untuk uji lab. 2. Klasifikasikan jenis <em>fouling</em> dominannya. 3. Rancang solusi pencegahan tepat sasaran (bukan sekadar memperbesar <em>margin</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Alat bersih <code>U_clean = 2000 W/m²·K</code> (<code>R_clean = 0,0005</code>). Setelah <em>scaling</em> <code>R_f = 0,0003 m²·K/W</code>, <code>R_dirty = 0,0008</code> → <code>U_dirty</code> anjlok menjadi <strong><code>1250 W/m²·K</code></strong> (<code>−37,5%</code> kapasitas!). Latihan: hitung <code>U_dirty</code> bila <code>R_f = 0,0005</code>. Jawaban: <code>1000 W/m²·K</code> (<code>−50%</code>).</p>
<h4>Batas Cakupan</h4><p>Pengantar klasifikasi <em>fouling</em>; kimia pengolahan air rinci di bidang Teknik Kimia.</p>
<h4>Keterkaitan</h4><p>Dasar Bab 10 (<em>troubleshooting fouling</em>).</p>
<h4>Kesalahan umum</h4><p>Menggunakan bahan kimia pelarut kerak kapur untuk membersihkan endapan minyak/coking.</p>
</details>
<details>
<summary><h3>B. Kurva Pertumbuhan Fouling: Linear vs Asimtotik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa ketebalan kerak sering mendatar pada suatu nilai stabil akibat keseimbangan deposisi dan penggerusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa ketebalan kerak sering mendatar pada suatu nilai stabil akibat keseimbangan deposisi dan penggerusan.</p>
<h4>Poin bahasan</h4><p>Model Kern–Seaton memisahkan laju pengotoran menjadi <strong>laju pengendapan <code>φ_d</code></strong> dikurangi <strong>laju pelepasan/penggerusan <code>φ_r</code></strong> oleh tegangan geser aliran. Saat keduanya sama, <code>R_f(t)</code> mendatar di nilai asimtotik <strong><code>R_f*</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_f(t) = R_f* · (1 − e^(−t / τ_f))</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot nilai <code>R_f</code> terukur terhadap waktu operasi (minggu/bulan). 2. Kenali apakah kurva melandai (asimtotik) atau menanjak terus (linear). 3. Jadwalkan pembersihan sebelum kapasitas melanggar batas minimum proses.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>R_f* = 0,0004 m²·K/W</code> dengan konstanta waktu <code>τ_f = 60 hari</code>, maka setelah <code>60 hari</code> <code>R_f = 0,00025</code>, dan setelah <code>180 hari</code> sudah mencapai <code>95%</code> dari batas asimtotik (<code>0,00038</code>). Latihan: berapa <code>R_f</code> saat <code>t = 0</code>? Jawaban: <code>0</code> (bersih).</p>
<h4>Batas Cakupan</h4><p>Model empiris umum; sangat dipengaruhi kecepatan aliran dan suhu dinding.</p>
<h4>Keterkaitan</h4><p>Menjelaskan hubungan kecepatan aliran dan jadwal <em>cleaning</em>.</p>
<h4>Kesalahan umum</h4><p>Menganggap penumpukan kerak pasti berhenti sendiri untuk semua jenis fluida tanpa pembersihan.</p>
</details>
<details>
<summary><h3>C. Pengaruh Kecepatan Aliran dan Suhu Dinding terhadap <em>Fouling</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan mengapa menjaga kecepatan <code>v</code> di atas <code>1,0–1,5 m/s</code> pada air pendingin sangat menekan laju <em>fouling</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan mengapa menjaga kecepatan <code>v</code> di atas <code>1,0–1,5 m/s</code> pada air pendingin sangat menekan laju <em>fouling</em>.</p>
<h4>Poin bahasan</h4><p>Kecepatan aliran lebih tinggi memperbesar <strong>tegangan geser dinding</strong> yang menyapu endapan lunak sebelum sempat mengeras. Sebaliknya, suhu dinding terlalu tinggi mempercepat kristalisasi garam (<em>inverse solubility</em> <code>CaCO_3</code>) dan <em>coking</em> minyak.</p>
<h4>Definisi &amp; notasi</h4><p>Target kecepatan minimum air pendingin di dalam <em>tube</em>: <strong><code>v ≥ 1,2 m/s</code></strong> (batas atas erosi <code>~2,5–3,0 m/s</code> untuk tembaga) (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek kecepatan aktual fluida di tiap <em>pass</em> <em>tube</em> atau celah PHE. 2. Bila <code>&lt; 0,8 m/s</code>, pertimbangkan menambah jumlah <em>pass</em>. 3. Hindari zona mati (<em>dead zone</em>) bersuhu tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Air pendingin yang melambat dari <code>1,8 m/s</code> menjadi <code>0,6 m/s</code> dapat mempercepat laju deposisi lumpur hingga <strong><code>3–4×</code></strong> lipat! Latihan: mengapa terlalu kencang (<code>&gt; 3,5 m/s</code> di pipa tembaga) berbahaya? Jawaban: memicu korosi erosi pada permukaan logam.</p>
<h4>Batas Cakupan</h4><p>Pedoman perancangan hidrolik anti-fouling.</p>
<h4>Keterkaitan</h4><p>Menjelaskan kelemahan <em>overdesign</em> berlebihan pada Bab 1/D.</p>
<h4>Kesalahan umum</h4><p>Menurunkan jumlah <em>pass</em> demi menekan <code>Δp</code> pompa hingga air mengalir terlalu lambat dan cepat berlumpur.</p>
</details>
<details>
<summary><h3>D. Penjadwalan Pembersihan Optimum Berdasarkan Biaya</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyeimbangkan biaya pembersihan (<em>downtime</em> + kimia) terhadap pemborosan bahan bakar/listrik akibat <em>fouling</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeimbangkan biaya pembersihan (<em>downtime</em> + kimia) terhadap pemborosan bahan bakar/listrik akibat <em>fouling</em>.</p>
<h4>Poin bahasan</h4><p>Mencuci penukar panas setiap minggu terlalu mahal biaya henti produksinya; tidak mencucinya setahun membuat konsumsi energi meroket. Terdapat interval pembersihan optimum <strong><code>t_opt</code></strong> yang meminimalkan total biaya rata-rata per bulan.</p>
<h4>Definisi &amp; notasi</h4><p>Bandingkan grafik biaya rata-rata <code>(C_clean + ∫ C_energi(t) dt) / t</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung biaya satu kali pembersihan (<code>C_clean</code>). 2. Hitung laju kenaikan biaya energi harian akibat naiknya <code>R_f(t)</code>. 3. Cari nilai <code>t_opt</code> minimum.</p>
<h4>Contoh &amp; latihan</h4><p>Jika biaya cuci <code>Rp20 juta</code> dan pemborosan energi harian tumbuh rata-rata <code>Rp0,4 juta/hari</code> (linear kasar <code>0,5 × k × t</code>), maka cuci optimum jatuh sekitar <code>t_opt = √(2 × 20 / 0,4) = 10</code> (tergantung skala satuan hari/minggu — contoh <code>10 minggu ≈ 2,5 bulan</code>). Latihan: apa efek jika biaya energi naik <code>2×</code>? Jawaban: jadwal cuci harus lebih sering (<code>÷√2</code>).</p>
<h4>Batas Cakupan</h4><p>Konsep dasar optimasi perawatan berbasis kondisi (<em>condition-based maintenance</em>).</p>
<h4>Keterkaitan</h4><p>Menyokong keputusan pemeliharaan di Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menunggu penukar panas benar-benar buntu total sebelum menjadwalkan pembersihan.</p>
</details>
<details>
<summary><h3>E. Dampak Ganda Fouling: Turunnya <code>U</code> dan Naiknya <code>Δp</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung bagaimana kerak mempersempit diameter dalam pipa sehingga memaksa pompa bekerja jauh lebih berat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung bagaimana kerak mempersempit diameter dalam pipa sehingga memaksa pompa bekerja jauh lebih berat.</p>
<h4>Poin bahasan</h4><p>Lapisan kerak setebal <code>t_f</code> memperkecil diameter efektif <code>D_eff = D_i − 2 t_f</code>. Karena rugi gesek pipa berbanding terbalik dengan <strong><code>D⁵</code></strong> (pada debit tetap <code>Q</code>), kerak tipis <code>10%</code> diameter saja sudah <strong>melipatgandakan rugi tekanan pompa</strong>!</p>
<h4>Definisi &amp; notasi</h4><p><code>Δp_dirty / Δp_clean ≈ (D_i / D_eff)^5</code> (pada <code>Q</code> dan <code>f</code> tetap) (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur kenaikan <code>Δp</code> di samping penurunan <code>U</code>. 2. Cek apakah penyempitan akibat kerak mempercepat kenaikan beban listrik pompa. 3. Jangan terkecoh mengira <code>Δp</code> tinggi berarti aliran makin kencang!</p>
<h4>Contoh &amp; latihan</h4><p>Pipa <code>D_i = 20 mm</code> dilapisi kerak tebal <code>t_f = 1 mm</code> (<code>D_eff = 18 mm</code>, rasio <code>0,90</code>): rugi tekanan naik menjadi <code>(1/0,9)^5 = 1,69×</code> (<code>+69%</code>!). Latihan: hitung kenaikan <code>Δp</code> jika tebal kerak mencapai <code>2 mm</code> (<code>D_eff = 16 mm</code>). Jawaban: <strong><code>3,05×</code> lipat</strong>!</p>
<h4>Batas Cakupan</h4><p>Fokus pada gejala hidrolik <em>fouling</em>.</p>
<h4>Keterkaitan</h4><p>Menjadi tanda deteksi dini paling tajam di Bab 10.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan lonjakan <code>Δp</code> pompa karena suhu proses sementara masih tercapai lewat katup <em>bypass</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Troubleshooting Fouling dan Penurunan Kinerja Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun panduan diagnostik langkah demi langkah saat penukar panas di pabrik gagal mencapai suhu target.</p>
<details>
<summary><h3>A. Pohon Keputusan Awal: Fouling vs Aliran vs Kebocoran</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan cepat tiga akar masalah paling umum dari gejala suhu dan tekanan di keempat port penukar panas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan cepat tiga akar masalah paling umum dari gejala suhu dan tekanan di keempat port penukar panas.</p>
<h4>Poin bahasan</h4><p>Jika <code>U_act</code> turun drastis dan <code>Δp</code> naik → <strong>fouling / sumbatan</strong>. Jika <code>Q_h ≠ Q_c</code> atau <code>T_out</code> salah satu sisi tidak berubah → <strong>bypass internal / salah posisi katup</strong>. Jika <code>U_act</code> normal tetapi beban gagal → <strong>aliran kurang atau <code>T_in</code> bergeser</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Indikator utama: <em>Cleanliness Factor</em> <code>CF = U_actual / U_design_clean</code> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek neraca panas <code>Q_h</code> vs <code>Q_c</code> (Bab 1/B). 2. Bandingkan <code>U_actual</code> terhadap <code>U_clean</code>. 3. Amati tren <code>Δp</code> sebelum memutuskan membongkar alat.</p>
<h4>Contoh &amp; latihan</h4><p>Alat mencatat <code>CF = 0,62</code> (<code>U</code> turun <code>38%</code>) dan <code>Δp</code> sisi air naik <code>+60%</code> → diagnosis paling kuat adalah <strong>fouling sisi air</strong>, bukan salah instrumen. Latihan: bila <code>U</code> normal tetapi <code>T_h,out</code> kepanasan akibat <code>T_c,in</code> naik <code>+5 °C</code>, apakah perlu dicuci? Jawaban: tidak, masalah ada di utilitas pendingin hulu.</p>
<h4>Batas Cakupan</h4><p>Prosedur diagnostik lapangan; tidak menggantikan inspeksi NDT kebocoran tabung.</p>
<h4>Keterkaitan</h4><p>Menerapkan metrik <em>fouling</em> Bab 9.</p>
<h4>Kesalahan umum</h4><p>Membongkar paksa penukar panas setiap kali suhu keluar meleset tanpa mengecek <code>Q_h</code>, <code>Q_c</code>, dan <code>T_in</code>.</p>
</details>
<details>
<summary><h3>B. Deteksi Bypass Internal pada Sekat (<em>Pass Partition</em>) dan Baffle</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali gejala penukar panas yang tampak kotor di angka suhu meski baru selesai dicuci bersih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali gejala penukar panas yang tampak kotor di angka suhu meski baru selesai dicuci bersih.</p>
<h4>Poin bahasan</h4><p>Pada <em>shell-and-tube</em>, gasket <strong>pass partition</strong> yang sobek atau sekat yang terkorosi membuat fluida panas langsung melompat dari ruang masuk ke keluar tanpa pernah melewati pipa tabung! Hasilnya <code>Δp</code> justru <strong>turun</strong> sementara kinerja anjlok.</p>
<h4>Definisi &amp; notasi</h4><p>Tanda khas <em>internal bypass</em>: <code>U_eff</code> rendah <strong>dan <code>Δp</code> lebih rendah</strong> dari desain (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan <code>Δp</code> terukur dengan <code>Δp</code> bersih desain. 2. Bila keduanya (<code>U</code> dan <code>Δp</code>) turun bersamaan, curigai <em>bypass</em>. 3. Lakukan uji tekanan (<em>hydrotest</em>) antar-ruang saat <em>shutdown</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah dicuci kimia, <code>U</code> hanya kembali <code>65%</code> dan <code>Δp</code> malah turun dari <code>40 kPa</code> menjadi <code>18 kPa</code>. Inspeksi menemukan gasket sekat kepala lepas sehingga <code>~35%</code> aliran langsung memotong kompas! Latihan: mengapa cuci kimia berulang gagal memperbaiki kasus ini? Jawaban: masalahnya mekanis, bukan kerak.</p>
<h4>Batas Cakupan</h4><p>Diagnostik mekanis penukar panas <em>shell-and-tube</em>.</p>
<h4>Keterkaitan</h4><p>Melengkapi pohon keputusan Bab 10/A.</p>
<h4>Kesalahan umum</h4><p>Mengulang pembersihan kimia mahal berkali-kali padahal <code>Δp</code> jelas menunjukkan adanya <em>bypass</em>.</p>
</details>
<details>
<summary><h3>C. Metode Pembersihan: Mekanis vs Kimia (CIP)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih teknik pembersihan paling aman dan efektif berdasarkan jenis kerak serta konstruksi alat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih teknik pembersihan paling aman dan efektif berdasarkan jenis kerak serta konstruksi alat.</p>
<h4>Poin bahasan</h4><p><strong>CIP kimia</strong> (<em>clean-in-place</em>) memakai asam lemah/alkali tanpa membongkar alat—cepat dan cocok untuk PHE maupun <em>scaling</em> kapur. <strong>Mekanis</strong> (<em>hydro-jetting</em> tekanan tinggi atau sikat putar) wajib bila pipa sudah buntu penuh lumpur keras.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan kompatibilitas bahan kimia (misal hindari asam klorida <code>HCl</code> pada baja tahan karat <code>304/316</code> atau titanium tertentu!) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi jenis kotoran (uji sampel). 2. Cek kompatibilitas material tabung/gasket terhadap bahan kimia. 3. Bilas tuntas dan netralisasi pasca-CIP.</p>
<h4>Contoh &amp; latihan</h4><p>Kerak <code>CaCO_3</code> tipis (<code>0,5 mm</code>) di dalam PHE baja tahan karat <code>316</code> dibersihkan memakai larutan asam sitrat atau <em>sulfamic acid</em> terkendali (aman dari korosi klorida) selama <code>2–4 jam</code>, mengembalikan <code>CF</code> dari <code>0,65</code> ke <strong><code>0,96</code></strong>. Latihan: mengapa <code>HCl</code> berbahaya bagi pipa SS316? Jawaban: memicu <em>pitting</em> dan <em>stress corrosion cracking</em>.</p>
<h4>Batas Cakupan</h4><p>Tinjauan operasional pembersihan; prosedur keselamatan kimia mengikuti MSDS.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti klasifikasi Bab 9/A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <em>hydro-jetting</em> bertekanan berlebihan yang melubangi pipa tipis atau merusak gasket.</p>
</details>
<details>
<summary><h3>D. Deteksi Kantong Udara (<em>Air Binding</em>) dan Kondensat Menggenang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengatasi penurunan kapasitas mendadak akibat gas tak terkondensasi atau <em>steam trap</em> rusak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatasi penurunan kapasitas mendadak akibat gas tak terkondensasi atau <em>steam trap</em> rusak.</p>
<h4>Poin bahasan</h4><p>Pada pemanas uap, <strong><code>steam trap</code> yang macet tertutup</strong> menahan air kondensat di dasar alat, merendam sebagian besar tabung sehingga luas kondensasi aktif anjlok. Pada sisi air, kantong udara di titik tertinggi menghentikan aliran lokal.</p>
<h4>Definisi &amp; notasi</h4><p>Gejala <em>waterlogging</em>: suhu air keluar turun, suara palu air (<em>water hammer</em>), dan <code>TTD</code> melonjak tajam (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa suhu masuk–keluar <em>steam trap</em> memakai termometer IR. 2. Pastikan katup <em>air vent</em> di titik tertinggi sisi air terbuka saat pengisian awal. 3. Bersihkan saringan (<em>strainer</em>) di depan <em>steam trap</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah <em>heat exchanger</em> uap kehilangan <code>40%</code> kapasitas setelah perawatan pipa. Pemeriksaan IR menemukan pipa kondensat dingin (<code>55 °C</code>, seharusnya <code>120 °C</code>)—hanya karena <em>steam trap</em> tersumbat kerak las. Penggantian memulihkan <code>100%</code> kapasitas dalam <code>30 menit</code>. Latihan: gejala apa bila <em>steam trap</em> macet <em>terbuka</em>? Jawaban: uap hidup lolos terbuang boros.</p>
<h4>Batas Cakupan</h4><p>Diagnostik utilitas paling sering ditemui di pabrik.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 5/B (<code>TTD</code>) dengan pemeliharaan harian.</p>
<h4>Kesalahan umum</h4><p>Menyalahkan ukuran penukar panas padahal setengah tabungnya sedang terendam air kondensat.</p>
</details>
<details>
<summary><h3>E. Pemantauan Tren <code>R_f(t)</code> dengan Dashboard Sederhana</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membangun pencatatan mingguan <code>U_actual</code> dan <code>R_f</code> agar jadwal pembersihan bersifat prediktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun pencatatan mingguan <code>U_actual</code> dan <code>R_f</code> agar jadwal pembersihan bersifat prediktif.</p>
<h4>Poin bahasan</h4><p>Mencatat satu angka <code>R_f(t) = 1/U_act − 1/U_clean</code> setiap minggu memungkinkan insinyur memprediksi <strong>kapan</strong> batas kinerja akan terlampaui sehingga suku cadang dan tim cuci dapat disiapkan saat <em>shutdown</em> terencana.</p>
<h4>Definisi &amp; notasi</h4><p><code>U_act = Q / (A · F · ΔT_lm)</code> dihitung otomatis dari data SCADA/logsheet (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat spreadsheet atau skrip menghitung <code>Q</code>, <code>ΔT_lm</code>, <code>U_act</code>, dan <code>R_f</code>. 2. Plot tren mingguan terhadap waktu. 3. Pasang peringatan dini saat <code>CF &lt; 0,75</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <em>baseline</em> bersih <code>U = 1500 W/m²·K</code>, nilai <code>CF = 0,75</code> tercapai di <code>U = 1125</code> (<code>R_f = 0,00022 m²·K/W</code>). Jika <code>R_f</code> tumbuh <code>0,00002</code> per minggu, pencucian terencana jatuh pada minggu ke-<code>11</code>. Latihan: hitung sisa waktu aman jika <code>R_f</code> saat ini <code>0,00016</code>. Jawaban: <code>~3 minggu</code>.</p>
<h4>Batas Cakupan</h4><p>Praktik terbaik pemeliharaan prediktif pabrik.</p>
<h4>Keterkaitan</h4><p>Menyatukan Bab 1/A, Bab 9/B, dan Bab 10/A.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan satu pemeriksaan sesaat tanpa melihat laju penurunan kinerja dari bulan ke bulan.</p>
</details>
<details>
<summary><h3>F. Penggunaan Kamera IR untuk Mendeteksi Tabung Buntu Sebagian</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan distribusi suhu eksternal di tutup dan badan penukar panas untuk mengenali aliran tidak merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan distribusi suhu eksternal di tutup dan badan penukar panas untuk mengenali aliran tidak merata.</p>
<h4>Poin bahasan</h4><p>Pada kondisi sehat, profil suhu di sepanjang tutup (<em>bonnet</em>) atau barisan pelat PHE tampak seragam. Bercak dingin tajam menandakan aliran terhenti lokal akibat <strong>lumpur, udara terjebak, atau tabung sudah disumbat</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan emisivitas permukaan seragam (gunakan pita hitam matte di logam mengilap seperti dijelaskan di Buku 47) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pindai penukar panas dari ujung masuk ke keluar saat beban penuh. 2. Tandai setiap anomali <code>ΔT &gt; 10 °C</code> antar-zona simetris. 3. Verifikasi dengan pengukuran termokopel kontak.</p>
<h4>Contoh &amp; latihan</h4><p>Pada PHE <code>60</code> pelat, kamera IR menemukan <code>15</code> pelat paling belakang jauh lebih dingin (<code>32 °C</code> vs <code>68 °C</code> di depan)—tanda klasik <strong>maldistribusi aliran</strong> atau saringan parsial tersumbat di saluran ujung! Latihan: mengapa logam baja tahan karat polos harus diberi pita referensi? Jawaban: emisivitas rendah memantulkan suhu ruangan palsu.</p>
<h4>Batas Cakupan</h4><p>Diagnostik visual cepat tanpa menghentikan pabrik.</p>
<h4>Keterkaitan</h4><p>Menautkan teknik kamera IR Buku 47 ke audit pabrik Buku 48.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan sisi pipa benar-benar dingin hanya dari pantulan kamera IR pada baja mengilap.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Peningkatan Kinerja Tanpa Mengganti Unit (Debottlenecking)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas trik hemat biaya untuk memerah kapasitas tambahan dari penukar panas yang sudah ada sebelum memutuskan investasi unit baru.</p>
<details>
<summary><h3>A. Mengubah Aliran Menjadi <em>Pure Counterflow</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan keuntungan <code>ΔT_lm</code> ketika koneksi pipa aliran masuk yang semula <em>parallel flow</em> dibalik menjadi <em>counterflow</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan keuntungan <code>ΔT_lm</code> ketika koneksi pipa aliran masuk yang semula <em>parallel flow</em> dibalik menjadi <em>counterflow</em>.</p>
<h4>Poin bahasan</h4><p>Jika penukar panas lama terpasang keliru sebagai <strong>parallel flow</strong>, membalik arah aliran sisi dingin saja menjadi <strong>counterflow</strong> meningkatkan faktor koreksi <code>F</code> dan <code>ΔT_lm</code>, sering menambah kapasitas <strong><code>10–25%</code></strong> hanya dengan biaya modifikasi pipa pendek!</p>
<h4>Definisi &amp; notasi</h4><p>Pada <em>cross/multi-pass</em>, susunan <em>countercurrent</em> selalu memberi <code>F</code> dan <code>ε</code> paling tinggi (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek arah masuk–keluar di keempat port pipa lapangan. 2. Bandingkan nilai <code>ΔT_lm</code> aktual vs <em>counterflow</em>. 3. Evaluasi biaya membalik dua sambungan pipa.</p>
<h4>Contoh &amp; latihan</h4><p>Pemanas <code>T_h: 90 → 60 °C</code>, <code>T_c: 30 → 55 °C</code>: <em>parallel flow</em> memberi <code>ΔT_lm = 22,1 °C</code>; membalik ke <em>counterflow</em> langsung melompatkannya ke <strong><code>ΔT_lm = 32,4 °C</code></strong> (<code>+46,6%</code> kapasitas potensial!). Latihan: apakah membalik aliran menaikkan <code>Δp</code> pompa? Jawaban: tidak sama sekali.</p>
<h4>Batas Cakupan</h4><p>Solusi <em>debottlenecking</em> termurah di dunia.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori Buku 42 dengan audit lapangan.</p>
<h4>Kesalahan umum</h4><p>Mengira sambungan pipa bolak-balik tidak berpengaruh selama kedua fluida sama-sama masuk dan keluar.</p>
</details>
<details>
<summary><h3>B. Penambahan Pelat pada <em>Gasketed Plate Heat Exchanger</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memanfaatkan fleksibilitas rangka baut PHE untuk menaikkan kapasitas hanya dengan menyelipkan pelat baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan fleksibilitas rangka baut PHE untuk menaikkan kapasitas hanya dengan menyelipkan pelat baru.</p>
<h4>Poin bahasan</h4><p>Berbeda dari <em>shell-and-tube</em> yang ukurannya terkunci permanen, <strong>PHE</strong> sering dirancang dengan rangka lebih panjang sehingga dapat ditambah <strong><code>10–30%</code> pelat ekstra</strong> tanpa membeli rangka atau pondasi baru.</p>
<h4>Definisi &amp; notasi</h4><p><code>A_baru = A_lama × (N_baru − 2) / (N_lama − 2)</code> (pelat ujung adiabatik tidak dihitung) (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur sisa ruang panjang pada baut pengikat rangka PHE. 2. Pastikan ukuran nosel port masih memadai untuk laju alir baru. 3. Tambahkan pelat dan sesuaikan panjang pengencangan.</p>
<h4>Contoh &amp; latihan</h4><p>PHE <code>42</code> pelat (<code>40</code> pelat aktif, <code>A = 20 m²</code>) ditambah <code>10</code> pelat baru menjadi <code>52</code> pelat (<code>50</code> aktif): luas bertambah <strong><code>+25%</code></strong> menjadi <code>25 m²</code> dengan biaya jauh di bawah membeli unit kedua! Latihan: hitung luas baru bila ditambah <code>20</code> pelat aktif. Jawaban: <code>30 m²</code> (<code>+50%</code>).</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk <em>gasketed PHE</em>, bukan <em>brazed PHE</em> las permanen.</p>
<h4>Keterkaitan</h4><p>Keunggulan pemeliharaan &amp; ekspansi dari Bab 7/D.</p>
<h4>Kesalahan umum</h4><p>Membeli unit PHE kedua yang mahal sebelum memeriksa apakah rangka lama masih punya ruang tambah pelat.</p>
</details>
<details>
<summary><h3>C. Pemasangan <em>Tube Insert</em> (<em>Turbulator / Twisted Tape</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menaikkan koefisien konveksi <code>h_i</code> pada aliran fluida kental laminar di dalam pipa <em>shell-and-tube</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaikkan koefisien konveksi <code>h_i</code> pada aliran fluida kental laminar di dalam pipa <em>shell-and-tube</em>.</p>
<h4>Poin bahasan</h4><p>Pada fluida kental (oli pelumas, sirup, aspal) yang terjebak pada aliran laminar (<code>Re &lt; 2100</code>), menyisipkan pita terpilin (<strong>twisted tape</strong>) menciptakan pusaran sekunder yang dapat menaikkan <code>h_i</code> hingga <strong><code>2–3×</code></strong>, meski menaikkan <code>Δp</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Peningkatan <code>h_i</code> sebanding dengan penalti <code>Δp</code> pompa (<code>2–4×</code>); sangat efektif bila sisi <em>tube</em> adalah <em>controlling resistance</em> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan aliran sisi <em>tube</em> memang laminar dan mendominasi resistansi total. 2. Periksa sisa <em>head</em> pompa untuk menanggung tambahan <code>Δp</code>. 3. Uji satu <em>bundle</em> dulu untuk mengecek risiko <em>fouling</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Pendingin oli laminar memiliki <code>h_i = 150 W/m²·K</code> (<code>80%</code> hambatan total) dan <code>h_o = 2000</code>. Pemasangan <em>twisted tape</em> menaikkan <code>h_i</code> menjadi <code>350 W/m²·K</code>, memangkas resistansi total sekitar <strong><code>45%</code></strong> (<code>U</code> naik hampir <code>2×</code>). Latihan: apakah <em>insert</em> cocok untuk air berkerak? Jawaban: tidak, justru mudah menyangkut kotoran dan sulit dibersihkan.</p>
<h4>Batas Cakupan</h4><p>Teknik <em>heat transfer enhancement</em> untuk fluida bersih kental.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung prinsip <em>controlling resistance</em> Bab 1/C.</p>
<h4>Kesalahan umum</h4><p>Memasang <em>turbulator</em> pada aliran air yang sudah turbulen tinggi sehingga hanya memboroskan listrik pompa.</p>
</details>
<details>
<summary><h3>D. Pemasangan Dua Unit Lama Secara Seri atau Paralel</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengoptimalkan pemanfaatan unit cadangan atau bekas untuk meningkatkan beban total atau menurunkan rugi tekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengoptimalkan pemanfaatan unit cadangan atau bekas untuk meningkatkan beban total atau menurunkan rugi tekanan.</p>
<h4>Poin bahasan</h4><p>Pasang <strong>paralel</strong> bila tujuan utamanya <em>menurunkan <code>Δp</code></em> dan menampung debit besar. Pasang <strong>seri</strong> bila tujuan utamanya <em>mencapai perubahan suhu jauh</em> (<code>temperature cross</code>) atau mempertahankan kecepatan tinggi anti-<em>fouling</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Pada 2 unit identik paralel: <code>Δp</code> turun hingga <code>~1/4</code> (saat <code>Q</code> total tetap) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek apakah kendala utama adalah <em>batas <code>Δp</code> pompa</em> (pilih paralel) atau <em>suhu keluar kurang dekat</em> (pilih seri). 2. Periksa batas tekanan desain bila disusun seri.</p>
<h4>Contoh &amp; latihan</h4><p>Dua penukar panas masing-masing berkapasitas <code>Δp = 60 kPa</code> pada <code>Q = 10 kg/s</code> bila disambung paralel menerima <code>20 kg/s</code> total tetap pada <code>Δp = 60 kPa</code> (masing-masing <code>10 kg/s</code>). Bila disambung seri pada <code>10 kg/s</code>, <code>Δp</code> menjadi <code>120 kPa</code>. Latihan: konfigurasi mana cocok untuk mengatasi <em>temperature cross</em>? Jawaban: seri.</p>
<h4>Batas Cakupan</h4><p>Strategi <em>revamping</em> aset pabrik yang sudah ada.</p>
<h4>Keterkaitan</h4><p>Menyiapkan analisis investasi <em>retrofit</em> Bab 12.</p>
<h4>Kesalahan umum</h4><p>Menyambung paralel untuk beban rendah sehingga kecepatan dalam tabung jatuh di bawah <code>0,5 m/s</code> dan memicu endapan.</p>
</details>
<details>
<summary><h3>E. Evaluasi Risiko Peningkatan Kecepatan terhadap Getaran Tabung</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mencegah kegagalan tabung patah akibat getaran terimbas aliran (<em>flow-induced vibration</em>) saat debit dinaikkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kegagalan tabung patah akibat getaran terimbas aliran (<em>flow-induced vibration</em>) saat debit dinaikkan.</p>
<h4>Poin bahasan</h4><p>Menaikkan laju alir <code>Q</code> di sisi <em>shell</em> sebesar <code>25%</code> untuk memperbesar <code>U</code> meningkatkan gaya dinamik fluida (<code>∝ v²</code>) sebesar <strong><code>+56%</code></strong>. Pada pipa panjang tipis, hal ini bisa memicu resonansi getaran tabung yang menghancurkan sekat.</p>
<h4>Definisi &amp; notasi</h4><p>Periksa kriteria getaran (<em>vortex shedding</em> / <em>fluidelastic instability</em>) menurut standar TEMA (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kenaikan kecepatan silang di sisi <em>shell</em>. 2. Pastikan masih di bawah batas getaran vendor datasheet. 3. Pertimbangkan <em>anti-vibration bars</em> bila mendekati batas.</p>
<h4>Contoh &amp; latihan</h4><p>Kecepatan sisi <em>shell</em> naik dari <code>1,0 m/s</code> ke <code>1,3 m/s</code> → gaya fluida <code>∝ v²</code> naik <strong><code>+69%</code></strong>. Sebelum mengizinkan <em>debottlenecking</em>, wajib verifikasi bentang <em>baffle spacing</em> maksimum. Latihan: apakah menambah beban sisi <em>tube</em> lebih aman dari risiko getaran? Jawaban: umumnya ya, dibanding sisi <em>shell</em>.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan keamanan mekanis pada <em>debottlenecking</em>.</p>
<h4>Keterkaitan</h4><p>Menutup kajian modifikasi tanpa ganti unit.</p>
<h4>Kesalahan umum</h4><p>Menaikkan debit aliran sisi <em>shell</em> jauh melampaui rating desain tanpa mengecek batas getaran tabung.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Keputusan Retrofit dan Analisis Payback</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu pembaca memutuskan secara objektif kapan cukup mencuci, kapan <em>retrofit</em> parsial, dan kapan wajib mengganti unit penukar panas.</p>
<details>
<summary><h3>A. Matriks Keputusan: Cuci vs Retrofit vs Ganti Baru</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyandingkan biaya modal (<em>CAPEX</em>), biaya operasi (<em>OPEX</em>), dan masa pakai sisa pada tiga opsi perbaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyandingkan biaya modal (<em>CAPEX</em>), biaya operasi (<em>OPEX</em>), dan masa pakai sisa pada tiga opsi perbaikan.</p>
<h4>Poin bahasan</h4><p><strong>Cuci/servis</strong> optimal bila struktur sehat dan <em>CF</em> pulih <code>&gt; 90%</code>. <strong>Retrofit</strong> (tambah pelat, <em>insert</em>, isolasi, <em>counterflow</em>) terbaik bila aset masih layak namun <em>bottleneck</em> jelas. <strong>Ganti baru</strong> (misal dari <em>shell-and-tube</em> tua ke PHE atau WHR baru) bila korosi parah atau efisiensi melompat jauh.</p>
<h4>Definisi &amp; notasi</h4><p>Kriteria industri umum: proyek efisiensi energi menarik bila <strong><code>Simple Payback ≤ 2–3 tahun</code></strong> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung biaya dasar tanpa tindakan (<em>status quo</em>). 2. Bandingkan penghematan tahunan tiap opsi terhadap <code>CAPEX</code>-nya. 3. Sertakan nilai risiko <em>downtime</em> bila alat tua bocor mendadak.</p>
<h4>Contoh &amp; latihan</h4><p>Unit lama tua berpotensi bocor (<code>downtime</code> <code>Rp200 juta/kejadian</code>) vs unit PHE baru <code>Rp400 juta</code> yang menghemat energi <code>Rp180 juta/tahun</code>: <em>payback</em> murni energi <code>2,22 tahun</code> (makin pendek bila risiko <em>downtime</em> dihitung!). Latihan: hitung <em>payback</em> bila penghematan naik ke <code>Rp250 juta/tahun</code>. Jawaban: <code>1,6 tahun</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar evaluasi investasi rekayasa.</p>
<h4>Keterkaitan</h4><p>Menerapkan rumus Bab 1/E pada keputusan nyata.</p>
<h4>Kesalahan umum</h4><p>Memilih opsi termurah (<em>cuci berulang</em>) selamanya pada unit yang tabungnya sudah banyak disumbat (<em>plugged</em> <code>&gt; 15%</code>).</p>
</details>
<details>
<summary><h3>B. Analisis Pengaruh <em>Tube Plugging</em> terhadap Kinerja</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan batas maksimum jumlah pipa bocor yang boleh disumbat (<em>plugged</em>) sebelum wajib <em>retubing</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas maksimum jumlah pipa bocor yang boleh disumbat (<em>plugged</em>) sebelum wajib <em>retubing</em>.</p>
<h4>Poin bahasan</h4><p>Setiap tabung bocor pada <em>shell-and-tube</em> disumbat kedua ujungnya. Menyumbat <code>5%</code> tabung mengurangi luas <code>A</code> sebesar <code>5%</code> sekaligus menaikkan kecepatan fluida di tabung sisa sebesar <code>~5,3%</code> (dan <code>Δp</code> naik <strong><code>~11%</code></strong>!).</p>
<h4>Definisi &amp; notasi</h4><p><code>Δp_baru / Δp_lama ≈ [1 / (1 − p)]²</code>, dengan <code>p</code> fraksi tabung disumbat (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat jumlah dan persentase tabung yang sudah di-<em>plug</em>. 2. Hitung kenaikan <code>Δp</code> pompa dan penurunan luas <code>A</code>. 3. Rencanakan <em>retubing</em> atau ganti <em>bundle</em> saat <code>p</code> mencapai <code>10–15%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Unit <code>200</code> tabung telah disumbat <code>30</code> tabung (<code>p = 0,15</code>): luas turun <code>15%</code> dan <strong><code>Δp</code> naik <code>(1/0,85)² = 1,38×</code> (<code>+38%</code>!)</strong>. Latihan: hitung kenaikan <code>Δp</code> bila <code>p = 0,20</code> (<code>40</code> tabung). Jawaban: <strong><code>1,56×</code> (<code>+56%</code>)</strong>.</p>
<h4>Batas Cakupan</h4><p>Kriteria standar integritas <em>shell-and-tube</em> pabrik.</p>
<h4>Keterkaitan</h4><p>Menjembatani keandalan mekanis dengan keputusan <em>retubing</em>.</p>
<h4>Kesalahan umum</h4><p>Terus menyumbat tabung bocor hingga <code>30%</code> tanpa menyadari kecepatan erosi di sisa tabung makin parah.</p>
</details>
<details>
<summary><h3>C. Studi Kasus Retrofit: Mengganti <em>Shell-and-Tube</em> Tua ke PHE</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengevaluasi keuntungan termal, ruang lantai, dan penghematan pemompaan pada penggantian unit pendingin pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi keuntungan termal, ruang lantai, dan penghematan pemompaan pada penggantian unit pendingin pabrik.</p>
<h4>Poin bahasan</h4><p>Mengganti <em>shell-and-tube</em> ber-<code>U = 900 W/m²·K</code> yang berkerak parah dengan PHE baja tahan karat <code>U = 3500 W/m²·K</code> dapat menurunkan pendekatan suhu (<code>approach</code>) dari <code>10 °C</code> menjadi <strong><code>3 °C</code></strong>, menghemat beban <em>chiller</em> atau energi uap secara permanen.</p>
<h4>Definisi &amp; notasi</h4><p>Evaluasi wajib mencakup baik penghematan <strong>energi termal</strong> maupun perubahan <strong>energi pompa</strong> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung penghematan tahunan dari penurunan <code>approach</code> suhu. 2. Kurangkan selisih biaya perawatan gasket PHE terhadap pembersihan lama. 3. Hitung <em>simple payback</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Proyek penggantian menelan <code>Rp350 juta</code>, menghemat uap/energi <code>Rp210 juta/tahun</code>, tambahan perawatan gasket <code>Rp10 juta/tahun</code> (hemat bersih <code>Rp200 juta/tahun</code>): <em>payback</em> <strong><code>1,75 tahun</code></strong>. Latihan: hitung penghematan kumulatif bersih selama <code>5 tahun</code>. Jawaban: <code>Rp650 juta</code>.</p>
<h4>Batas Cakupan</h4><p>Tinjauan kelayakan penggantian tipe alat.</p>
<h4>Keterkaitan</h4><p>Aplikasi langsung perbandingan Bab 7/D.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan biaya penggantian gasket karet PHE setiap beberapa tahun dalam OPEX.</p>
</details>
<details>
<summary><h3>D. Sensitivitas Payback terhadap Tarif Energi dan Jam Operasi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan mengapa proyek yang tidak layak di pabrik <code>1 shift</code> dapat sangat menguntungkan di pabrik <code>24/7</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan mengapa proyek yang tidak layak di pabrik <code>1 shift</code> dapat sangat menguntungkan di pabrik <code>24/7</code>.</p>
<h4>Poin bahasan</h4><p>Karena penghematan energi berbanding lurus dengan <strong>jam operasi tahunan</strong> dan <strong>harga bahan bakar</strong>, analisis sensitivitas wajib menguji skenario pesimis (<code>−20%</code> tarif/jam) dan optimis (<code>+20%</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>Payback ∝ 1 / (jam_operasi × tarif_energi)</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <em>payback</em> kasus dasar. 2. Uji ulang pada <code>−20%</code> jam operasi (beban turun). 3. Pastikan proyek tetap masuk akal di skenario konservatif.</p>
<h4>Contoh &amp; latihan</h4><p>Proyek <em>economizer</em> dengan <em>payback</em> <code>1,5 tahun</code> pada operasi <code>8000 jam/tahun</code> (<code>24/7</code>) berubah menjadi <strong><code>6,0 tahun</code></strong> pada pabrik <code>1 shift</code> (<code>2000 jam/tahun</code>)! Latihan: berapa <em>payback</em> bila operasi <code>4000 jam/tahun</code> (<code>2 shift</code>)? Jawaban: <code>3,0 tahun</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis risiko bisnis untuk proposal teknis.</p>
<h4>Keterkaitan</h4><p>Mempertajam kualitas rekomendasi kepada manajemen.</p>
<h4>Kesalahan umum</h4><p>Menyajikan satu angka <em>payback</em> tunggal seolah jam operasi pabrik tidak pernah turun.</p>
</details>
<details>
<summary><h3>E. Menyusun Proposal Retrofit Satu Halaman bagi Manajemen</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merangkum temuan audit teknis menjadi rekomendasi eksekutif singkat berbasis angka biaya dan risiko.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum temuan audit teknis menjadi rekomendasi eksekutif singkat berbasis angka biaya dan risiko.</p>
<h4>Poin bahasan</h4><p>Manajemen memutuskan cepat bila proposal menyajikan lima hal dalam satu halaman: (1) masalah saat ini &amp; kerugian per tahun; (2) solusi terpilih; (3) total <code>CAPEX</code> &amp; jadwal <em>shutdown</em>; (4) penghematan bersih &amp; <em>payback</em>; dan (5) risiko bila ditunda.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan metrik gabungan: <code>kW</code> hemat, <code>ton CO₂/tahun</code> turun, dan <code>Payback</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis ringkasan masalah dalam 2 kalimat berangka. 2. Tampilkan tabel perbandingan 3 opsi (Status Quo, Perbaikan Kecil, Retrofit). 3. Cantumkan jadwal eksekusi dan pengukuran pasca-proyek (<em>M&amp;V</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Menambahkan estimasi emisi: menghemat <code>100 kW</code> panas gas alam selama <code>8000 jam/tahun</code> (<code>800 MWh_th/tahun</code>, faktor <code>~0,20 kg CO₂/kWh</code>) memangkas <strong><code>160 ton CO₂/tahun</code></strong>. Latihan: hitung emisi yang dihindari pada <code>50 kW</code> selama <code>6000 jam/tahun</code>. Jawaban: <code>60 ton CO₂/tahun</code>.</p>
<h4>Batas Cakupan</h4><p>Keterampilan komunikasi rekayasa profesional.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian studi kasus ekonomi–teknik.</p>
<h4>Kesalahan umum</h4><p>Mengirim laporan 40 halaman penuh grafik LMTD tanpa angka rupiah penghematan di halaman pertama.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Integrasi Pinpoint / Pinch Analysis Dasar — Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ide besar <em>Pinch Analysis</em> secara ringkas agar pabrik tidak memanaskan dan mendinginkan fluida secara boros.</p>
<details>
<summary><h3>A. Ide Dasar Integrasi Panas antar-Aliran Proses</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bagaimana menyatukan aliran proses panas dan dingin menghemat baik bahan bakar boiler maupun beban <em>cooling tower</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bagaimana menyatukan aliran proses panas dan dingin menghemat baik bahan bakar boiler maupun beban <em>cooling tower</em>.</p>
<h4>Poin bahasan</h4><p>Alih-alih mendinginkan aliran <code>A</code> (<code>150 → 50 °C</code>) memakai air <em>cooling tower</em> lalu memanaskan aliran <code>B</code> (<code>30 → 130 °C</code>) memakai uap boiler, tukarkan panas keduanya langsung lewat satu penukar panas <strong>proses-ke-proses</strong>!</p>
<h4>Definisi &amp; notasi</h4><p>Penghematan ganda: setiap <code>1 MW</code> panas terintegrasi menghemat <code>1 MW</code> pemanas <strong>dan</strong> <code>1 MW</code> pendingin (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Daftar semua aliran yang perlu didinginkan (<em>hot streams</em>) dan dipanaskan (<em>cold streams</em>). 2. Cari pasangan aliran dengan suhu tumpang tindih. 3. Pilih pendekatan minimum <code>ΔT_min</code> (<code>10–20 °C</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Aliran <code>A</code> melepas <code>500 kW</code> (<code>150 → 50 °C</code>) dan aliran <code>B</code> butuh <code>500 kW</code> (<code>30 → 130 °C</code>). Satu penukar panas <code>ΔT = 20 °C</code> langsung menghemat <strong><code>500 kW</code> uap + <code>500 kW</code> air pendingin</strong>! Latihan: berapa <em>utility</em> eksternal tersisa? Jawaban: <strong><code>0 kW</code></strong> (integrasi sempurna).</p>
<h4>Batas Cakupan</h4><p>Pengantar konseptual; desain <em>Heat Exchanger Network</em> (HEN) penuh dibahas di Teknik Kimia.</p>
<h4>Keterkaitan</h4><p>Memperluas wawasan WHR Bab 7 ke level seluruh pabrik.</p>
<h4>Kesalahan umum</h4><p>Merancang tiap penukar panas secara terisolasi tanpa memeriksa apakah ada aliran tetangga yang sedang butuh panas.</p>
</details>
<details>
<summary><h3>B. Memahami Konsep <em>Pinch Point</em> dan <code>ΔT_min</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali titik suhu kritis (<em>pinch</em>) tempat jarak kurva panas dan dingin paling sempit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali titik suhu kritis (<em>pinch</em>) tempat jarak kurva panas dan dingin paling sempit.</p>
<h4>Poin bahasan</h4><p><strong><code>ΔT_min</code></strong> menentukan kompromi antara ukuran penukar panas (<code>CAPEX</code>) dan kebutuhan utilitas luar (<code>OPEX</code>). Makin kecil <code>ΔT_min</code> (misal <code>5 °C</code>), makin irit energi tetapi luas permukaan <code>A</code> melonjak tajam.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan emas <em>Pinch</em>: jangan mentransfer panas <strong>melintasi</strong> titik <em>pinch</em>; jangan memakai pemanas di bawah <em>pinch</em>; jangan memakai pendingin di atas <em>pinch</em> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan <code>ΔT_min</code> sesuai kelas industri (cairan <code>10–20 °C</code>, gas <code>20–40 °C</code>). 2. Identifikasi suhu <em>pinch</em> dari kurva komposit. 3. Audit apakah ada penukar panas melanggar 3 aturan emas.</p>
<h4>Contoh &amp; latihan</h4><p>Menurunkan <code>ΔT_min</code> dari <code>20 °C</code> ke <code>10 °C</code> memangkas kebutuhan uap luar tetapi dapat menggandakan luas penukar panas di dekat <em>pinch</em> (karena <code>ΔT_lm</code> terpotong separuh!). Latihan: apakah boleh mendinginkan aliran di atas suhu <em>pinch</em> memakai air <em>cooling tower</em>? Jawaban: dilarang karena langsung menaikkan kebutuhan uap di atas <em>pinch</em>.</p>
<h4>Batas Cakupan</h4><p>Pengantar intuisi <em>Pinch Analysis</em> bagi insinyur mesin.</p>
<h4>Keterkaitan</h4><p>Sejalan dengan <em>pinch point</em> HRSG Bab 6/E.</p>
<h4>Kesalahan umum</h4><p>Memasang pendingin air pada aliran panas bersuhu tinggi yang seharusnya memanaskan aliran proses dingin.</p>
</details>
<details>
<summary><h3>C. Menghitung Potensi Pemulihan Maksimum Dua Aliran</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengevaluasi batas panas maksimum yang dapat ditukarkan dua aliran berkapasitas <code>C = ṁ c_p</code> berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi batas panas maksimum yang dapat ditukarkan dua aliran berkapasitas <code>C = ṁ c_p</code> berbeda.</p>
<h4>Poin bahasan</h4><p>Bila kapasitas panas kedua aliran tidak sama (<code>C_h ≠ C_c</code>), sisi dengan <strong><code>C_min</code></strong> akan mengalami perubahan suhu terbesar dan mengunci batas maksimum energi yang bisa dipindahkan.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_max = C_min · (T_h,in − T_c,in − ΔT_min)</code> (batas praktis pendekatan <code>ΔT_min</code>) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>C_h = ṁ_h c_p,h</code> dan <code>C_c = ṁ_c c_p,c</code>. 2. Tentukan <code>C_min</code>. 3. Evaluasi <code>Q_max</code> untuk menjaga <code>ΔT ≥ ΔT_min</code> di ujung penukar panas.</p>
<h4>Contoh &amp; latihan</h4><p>Aliran panas <code>C_h = 10 kW/K</code> (<code>160 → 60 °C</code>, beban <code>1000 kW</code>), aliran dingin <code>C_c = 6 kW/K</code> (<code>40 → 140 °C</code>, beban <code>600 kW</code>), <code>ΔT_min = 10 °C</code>: <code>C_min = 6</code>, suhu dingin keluar maksimum <code>150 °C</code> (<code>660 kW</code>), sehingga kebutuhan <code>600 kW</code> terpenuhi penuh dan <code>400 kW</code> sisa panas dibuang. Latihan: berapa suhu akhir aliran panas setelah melepas <code>600 kW</code>? Jawaban: <code>100 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis cepat berpasangan (<em>pairwise</em>).</p>
<h4>Keterkaitan</h4><p>Menyokong audit WHR Bab 7/A.</p>
<h4>Kesalahan umum</h4><p>Mengharapkan aliran <code>C_c = 6 kW/K</code> dapat menyerap seluruh <code>1000 kW</code> tanpa melewati suhu masuk aliran panas <code>160 °C</code>.</p>
</details>
<details>
<summary><h3>D. Mengapa Penalti Keamanan dan Jarak Pipa Membatasi Integrasi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mempertimbangkan risiko kontaminasi silang, keandalan, dan biaya pipa panjang sebelum menggabungkan dua aliran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempertimbangkan risiko kontaminasi silang, keandalan, dan biaya pipa panjang sebelum menggabungkan dua aliran.</p>
<h4>Poin bahasan</h4><p>Meski secara termodinamika menghemat energi, menggabungkan dua aliran pabrik yang terpisah <code>200 meter</code> atau berisiko meledak bila bocor tidak selalu layak secara operasional. <strong>Isolasi fluida</strong> dan <strong>kemudahan</strong> <em>start-up</em> tetap diutamakan.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan fluida perantara (<em>run-around loop</em>) bila kedua aliran tidak boleh berdekatan secara keselamatan (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek jarak fisik dan kompatibilitas kimia bila terjadi kebocoran tabung. 2. Evaluasi apakah salah satu unit sering berhenti (<em>shutdown</em> terpisah). 3. Batasi integrasi pada pasangan stabil dan aman.</p>
<h4>Contoh &amp; latihan</h4><p>Pabrik farmasi/makanan yang berjarak <code>150 m</code> antar-gedung lebih memilih <em>run-around loop</em> air–glikol tertutup daripada menarik pipa bahan proses langsung melintasi area pabrik. Latihan: apa kelemahan termal <em>run-around loop</em>? Jawaban: menambah dua kali beda suhu pendekatan (<code>2 × ΔT_min</code>).</p>
<h4>Batas Cakupan</h4><p>Pertimbangan praktis dunia nyata di atas teori termodinamika murni.</p>
<h4>Keterkaitan</h4><p>Melengkapi evaluasi risiko Bab 12.</p>
<h4>Kesalahan umum</h4><p>Mengintegrasikan panas antar-reaktor beracun dan air minum hanya menggunakan PHE bergasket tunggal.</p>
</details>
<details>
<summary><h3>E. Peta Peran Insinyur Mekanikal dalam Proyek Efisiensi Pabrik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menegaskan kolaborasi antara insinyur proses, insinyur mekanikal, dan tim pemeliharaan dalam eksekusi proyek termal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegaskan kolaborasi antara insinyur proses, insinyur mekanikal, dan tim pemeliharaan dalam eksekusi proyek termal.</p>
<h4>Poin bahasan</h4><p>Insinyur proses memetakan kebutuhan suhu dan integrasi (<em>pinch</em>); insinyur mekanikal memvalidasi <em>datasheet</em>, <code>Δp</code>, material, getaran, dan isolasi; tim pemeliharaan menjaga <code>CF</code>, <em>steam trap</em>, dan jadwal cuci.</p>
<h4>Definisi &amp; notasi</h4><p>Sinergi lintas disiplin memastikan angka penghematan desain benar-benar terwujud di tagihan listrik/gas (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan data bersama dari operator dan SCADA. 2. Lakukan audit validasi lapangan sebelum modifikasi. 3. Lakukan pengukuran <em>M&amp;V</em> pasca-eksekusi.</p>
<h4>Contoh &amp; latihan</h4><p>Proyek integrasi panas yang dikawal hingga <em>M&amp;V</em> (<code>measurement &amp; verification</code>) selama 3 bulan membuktikan penghematan nyata sesuai kalkulasi awal. Latihan: sebutkan satu data dasar yang wajib direkam <em>sebelum</em> proyek dimulai. Jawaban: <em>baseline</em> konsumsi bahan bakar/listrik per ton produk.</p>
<h4>Batas Cakupan</h4><p>Penutup tinjauan integrasi panas pabrik.</p>
<h4>Keterkaitan</h4><p>Menyiapkan studi perbandingan skala Bab 14–16.</p>
<h4>Kesalahan umum</h4><p>Melaksanakan proyek <em>retrofit</em> tanpa merekam <em>baseline</em> energi sebelumnya sehingga keberhasilan gagal dibuktikan.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Perbandingan Lintas Skala: Dari Watt ke Megawatt</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan seluruh peralatan Buku 47 dan Buku 48 dalam satu tabel skala daya untuk membangun intuisi angka rekayasa.</p>
<details>
<summary><h3>A. Rentang Daya, Luas Permukaan, dan Koefisien <code>U</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghafal patokan orde besaran (<em>order of magnitude</em>) <code>U</code> untuk mengecek kewajaran hitungan cepat di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghafal patokan orde besaran (<em>order of magnitude</em>) <code>U</code> untuk mengecek kewajaran hitungan cepat di lapangan.</p>
<h4>Poin bahasan</h4><p>Patokan emas: <strong>udara alami</strong> (<code>5–25 W/m²·K</code>), <strong>udara paksa / radiator</strong> (<code>40–150</code>), <strong>gas–gas rekuperator</strong> (<code>20–80</code>), <strong>air–air</strong> <em>shell-and-tube</em> (<code>800–2000</code>), <strong>air–air PHE</strong> (<code>3000–6000</code>), dan <strong>kondensasi uap</strong> (<code>3000–15.000</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Jika hasil hitungan memberi <code>U = 50.000</code> untuk udara ke udara, pasti terjadi salah satuan atau salah input (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kenali kedua fluida yang berinteraksi. 2. Bandingkan <code>U</code> hasil hitungan/datasheet dengan rentang kewajaran. 3. Selidiki segera bila meleset <code>&gt; 2×</code> dari rentang normal.</p>
<h4>Contoh &amp; latihan</h4><p>Perbandingan skala: <em>heat sink</em> LED <code>50 W</code> (<code>A ≈ 0,1 m²</code>, <code>U ≈ 10</code>); radiator mobil <code>85 kW</code> (<code>A ≈ 8 m²</code>, <code>U ≈ 100</code>); kondensor PLTU <code>420 MW</code> (<code>A ≈ 20.000 m²</code>, <code>U ≈ 2500</code>). Latihan: apakah <code>U = 1800 W/m²·K</code> wajar untuk penukar panas udara–ke–udara? Jawaban: tidak (sekitar <code>30×</code> terlalu tinggi).</p>
<h4>Batas Cakupan</h4><p>Alat pengecekan kewajaran instan untuk insinyur.</p>
<h4>Keterkaitan</h4><p>Menjembatani Buku 47 (skala W) dan Buku 48 (skala kW–MW).</p>
<h4>Kesalahan umum</h4><p>Menerima mentah-mentah angka <code>U</code> keluaran spreadsheet tanpa memeriksa kewajaran fisiknya.</p>
</details>
<details>
<summary><h3>B. Rasio Daya terhadap Volume (<em>Power Density</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bagaimana kebutuhan kekompakan mendorong lahirnya <em>compact heat exchanger</em> di kendaraan dan pesawat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bagaimana kebutuhan kekompakan mendorong lahirnya <em>compact heat exchanger</em> di kendaraan dan pesawat.</p>
<h4>Poin bahasan</h4><p>Kondensor PLTU memakai tabung lebar (<code>~25 mm</code>) dengan kerapatan luas <code>~50–100 m²/m³</code>. Sebaliknya, radiator mobil memakai sirip rapat dengan kerapatan <strong><code>~1000–2500 m²/m³</code></strong> karena ruang kap mesin amat terbatas!</p>
<h4>Definisi &amp; notasi</h4><p>Definisi standar penukar panas kompak (<em>compact HX</em>): <strong><code>β = A / V ≥ 700 m²/m³</code></strong> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung luas total permukaan perpindahan panas dibagi volume inti (<code>β</code>). 2. Gunakan <em>compact HX</em> untuk aplikasi bergerak dan udara. 3. Gunakan tabung lebar pada fluida kotor/berkerak.</p>
<h4>Contoh &amp; latihan</h4><p>Radiator mobil bervolume inti <code>7,68 L</code> (<code>0,00768 m³</code>) dengan luas udara <code>8 m²</code> memiliki kerapatan <strong><code>β = 1042 m²/m³</code></strong> (<code>compact HX</code> sejati!). Latihan: apakah penukar panas <em>shell-and-tube</em> <code>β = 80 m²/m³</code> tergolong kompak? Jawaban: tidak.</p>
<h4>Batas Cakupan</h4><p>Memahami alasan arsitektur setiap industri memilih tipe penukar panas berbeda.</p>
<h4>Keterkaitan</h4><p>Kontras menarik antara Bab 2 (radiator) dan Bab 5 (PLTU).</p>
<h4>Kesalahan umum</h4><p>Memasang penukar panas ultra-kompak bercelah <code>1 mm</code> untuk air sungai berlumpur.</p>
</details>
<details>
<summary><h3>C. Skala Perubahan Gaya dan Biaya Pemompaan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan porsi daya parasitik (<em>fan/pump power</em>) terhadap total panas yang dipindahkan pada berbagai skala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan porsi daya parasitik (<em>fan/pump power</em>) terhadap total panas yang dipindahkan pada berbagai skala.</p>
<h4>Poin bahasan</h4><p>Pada peralatan yang dirancang baik, daya listrik kipas atau pompa hanya berkisar <strong><code>1–5%</code></strong> dari daya panas yang dipindahkan (<em>thermal-to-pumping ratio</em> <code>20:1 hingga 100:1</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Rasio kinerja termo-hidrolik: <strong><code>Q_thermal / P_pump</code></strong> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>Q_thermal</code> dalam kW dan <code>P_pump/fan</code> dalam kW. 2. Evaluasi rasionya. 3. Bila rasio <code>&lt; 10:1</code>, desain kemungkinan memiliki hambatan <code>Δp</code> terlalu tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Radiator mobil membuang <code>85 kW</code> panas dengan kipas elektrik <code>0,8 kW</code> + pompa air <code>0,5 kW</code> (<code>total 1,3 kW</code> → rasio <code>65:1</code>). Pendingin elektronik <code>100 W</code> dengan kipas <code>2 W</code> → rasio <code>50:1</code>. Latihan: hitung rasio jika <code>Q = 500 kW</code> dan pompa <code>25 kW</code>. Jawaban: <code>20:1</code> (masih wajar).</p>
<h4>Batas Cakupan</h4><p>Metrik audit cepat efisiensi sistem aktif.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 6/B dan Bab 4/C.</p>
<h4>Kesalahan umum</h4><p>Memilih desain bersirip ultra-rapat yang memangkas ukuran tetapi melipatgandakan konsumsi daya kipas.</p>
</details>
<details>
<summary><h3>D. Skala Waktu Respons (<em>Thermal Time Constant</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan berapa cepat suhu stabil tercapai dari <em>die</em> chip (<code>ms</code>) hingga boiler pabrik (<code>jam</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan berapa cepat suhu stabil tercapai dari <em>die</em> chip (<code>ms</code>) hingga boiler pabrik (<code>jam</code>).</p>
<h4>Poin bahasan</h4><p>Massa termal menentukan kecepatan respons sistem terhadap perubahan beban: <em>die</em> silikon (<code>ms</code>), <em>heat sink</em> elektronik (<code>menit</code>), mesin mobil (<code>10–15 menit</code>), hingga <em>steam drum</em> dan turbin PLTU (<code>jam</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Sama seperti Bab 15 Buku 47, konstanta waktu <code>τ_th = C_th · R_th</code> meningkat tajam seiring skala massa (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sesuaikan durasi uji komisioning dengan skala <code>τ_th</code> peralatan. 2. Rancang pengaman otomatis cepat untuk sistem ber-<code>τ</code> pendek. 3. Kelola laju pemanasan (<em>ramp-up</em>) untuk sistem ber-<code>τ</code> panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Kondensor AC rumah mencapai suhu tunak dalam <code>~15 menit</code>, sedangkan sistem air <em>cooling tower</em> berkolam besar membutuhkan <code>1–2 jam</code> setelah beban pabrik naik penuh. Latihan: mengapa PLTU tidak boleh dinyalakan dari dingin ke penuh dalam <code>10 menit</code>? Jawaban: gradien suhu besar memicu tegangan termal retak pada dinding tebal.</p>
<h4>Batas Cakupan</h4><p>Perspektif lintas skala waktu termal.</p>
<h4>Keterkaitan</h4><p>Menghubungkan transien Buku 47 ke operasi pabrik Buku 48.</p>
<h4>Kesalahan umum</h4><p>Menilai keberhasilan uji coba boiler besar berdasarkan data pembacaan <code>10 menit</code> pertama.</p>
</details>
<details>
<summary><h3>E. Pelajaran Universal: Hukum Kekekalan Energi Selalu Menang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menegaskan bahwa skala <code>10 W</code> dan <code>500 MW</code> sama-sama tunduk pada neraca energi dan analisis resistansi seri yang identik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegaskan bahwa skala <code>10 W</code> dan <code>500 MW</code> sama-sama tunduk pada neraca energi dan analisis resistansi seri yang identik.</p>
<h4>Poin bahasan</h4><p>Baik pada prosesor ponsel maupun pembangkit listrik, setiap kegagalan pendinginan selalu kembali ke satu dari tiga hal: <strong>beban panas melebihi asumsi</strong>, <strong>resistansi dominan tersumbat/diabaikan</strong>, atau <strong>aliran pembuang panas kurang</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q = ṁ c_p ΔT = U A F ΔT_lm</code> tidak mengenal perbedaan skala ukuran (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai setiap masalah baru dengan neraca energi makro. 2. Temukan <em>controlling resistance</em>. 3. Cek satuan dan kewajaran orde besaran <code>U</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pola berpikir yang sama saat menyelidiki <em>bypass</em> udara pada casing catu daya <code>150 W</code> langsung dipakai menyelidiki <em>bypass</em> sekat pada penukar panas kilang <code>15 MW</code>. Latihan: sebutkan tiga hal yang selalu dicek pertama saat suhu keluar kepanasan. Jawaban: beban <code>Q</code>, aliran <code>ṁ</code>, dan suhu masuk pendingin <code>T_c,in</code>.</p>
<h4>Batas Cakupan</h4><p>Sintesis filosofi rekayasa termal.</p>
<h4>Keterkaitan</h4><p>Merangkum seluruh rangkaian Buku 47–48.</p>
<h4>Kesalahan umum</h4><p>Mencari penjelasan rumit sebelum memeriksa neraca energi dasar <code>Q = ṁ c_p ΔT</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Pendekatan Komputasi Sederhana untuk Audit Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun alur otomatisasi perhitungan LMTD, <code>U_actual</code>, <code>R_f</code>, dan tebal isolasi ekonomis memakai skrip Python atau spreadsheet.</p>
<details>
<summary><h3>A. Skrip Audit <code>Q</code>, <code>ΔT_lm</code>, <code>U_act</code>, dan <code>CF</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengotomasi pembacaan logsheet mingguan penukar panas untuk mendeteksi tren <em>fouling</em> lebih cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengotomasi pembacaan logsheet mingguan penukar panas untuk mendeteksi tren <em>fouling</em> lebih cepat.</p>
<h4>Poin bahasan</h4><p>Satu fungsi Python pendek menerima <code>m_h, cp_h, T_hin, T_hout, m_c, cp_c, T_cin, T_cout, A, F, U_clean</code>, lalu mencetak <code>Q_h</code>, <code>Q_c</code>, <code>%error</code>, <code>ΔT_lm</code>, <code>U_act</code>, <code>CF</code>, dan <code>R_f</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Tambahkan pengaman logaritma saat <code>ΔT_1 == ΔT_2</code> (gunakan limit <code>ΔT_lm = ΔT_1</code> agar bebas <code>ZeroDivisionError</code>) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>ΔT_1 = T_hin − T_cout</code> dan <code>ΔT_2 = T_hout − T_cin</code>. 2. Validasi <code>ΔT_1 &gt; 0</code> dan <code>ΔT_2 &gt; 0</code>. 3. Hitung <code>U_act</code> dan <code>CF = U_act / U_clean</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Input uji <code>T_h: 90 → 60</code>, <code>T_c: 30 → 55</code> (<em>counterflow</em>): <code>ΔT_1 = 35 °C</code>, <code>ΔT_2 = 30 °C</code> → <code>ΔT_lm = 32,44 °C</code>. Bila <code>Q = 600 kW</code>, <code>A = 20 m²</code>, <code>F = 0,95</code>: <code>U_act = 973 W/m²·K</code>. Latihan: apa arti jika program melempar <code>ΔT_2 &lt;= 0</code>? Jawaban: data suhu salah atau terjadi <em>temperature cross</em> tak mungkin.</p>
<h4>Batas Cakupan</h4><p>Skrip audit kinerja 1D; bukan simulasi CFD.</p>
<h4>Keterkaitan</h4><p>Otomasi perhitungan Bab 10/E.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji error <code>%Error</code> neraca panas di dalam skrip sehingga data sensor rusak langsung dipakai.</p>
</details>
<details>
<summary><h3>B. Pemodelan Kurva Biaya Isolasi Ekonomis di Python</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuat tabel dan grafik <code>C_energi(t)</code>, <code>C_isolasi(t)</code>, dan <code>C_total(t)</code> untuk menentukan tebal isolasi terbaik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuat tabel dan grafik <code>C_energi(t)</code>, <code>C_isolasi(t)</code>, dan <code>C_total(t)</code> untuk menentukan tebal isolasi terbaik.</p>
<h4>Poin bahasan</h4><p>Dengan melooping ketebalan standar pasaran (<code>t = 0, 25, 40, 50, 65, 75, 100, 125 mm</code>), skrip mencari titik minimum total biaya tahunan sekaligus mengecek batas K3 <strong><code>T_surface ≤ 60 °C</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan rumus resistansi silinder radial <code>ln(r_2 / r_1) / (2 π k)</code> untuk lapisan isolasi (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan radius pipa <code>r_1</code>, suhu uap, tarif energi, dan umur investasi. 2. Iterasi perhitungan rugi panas <code>q&#x27;(t)</code> hingga <code>T_surface</code> konvergen. 3. Pilih ketebalan terkecil yang meminimalkan <code>C_tot</code> dan lolos <code>T_s ≤ 60 °C</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk pipa <code>DN100</code> (<code>180 °C</code>), skrip menampilkan titik biaya minimum tepat di <strong><code>t = 50–65 mm</code></strong> (<code>payback &lt; 6 bulan</code> dibanding pipa telanjang). Latihan: bagaimana kurva berubah jika tarif gas naik <code>2×</code>? Jawaban: titik minimum bergeser ke ketebalan isolasi lebih besar (<code>75–100 mm</code>).</p>
<h4>Batas Cakupan</h4><p>Alat bantu pemilihan tebal isolasi standar pabrikan.</p>
<h4>Keterkaitan</h4><p>Otomasi studi kasus Bab 8/B–C.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus pelat datar <code>t / k</code> untuk pipa kecil sehingga melebih-lebihkan rugi panas isolasi tebal.</p>
</details>
<details>
<summary><h3>C. Simulasi Sederhana Tren <code>R_f(t)</code> dan Jadwal Cuci Optimal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan minggu pencucian terbaik dengan memprediksi kurva biaya energi kumulatif terhadap biaya pembersihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan minggu pencucian terbaik dengan memprediksi kurva biaya energi kumulatif terhadap biaya pembersihan.</p>
<h4>Poin bahasan</h4><p>Menggunakan <em>curve fitting</em> eksponensial Kern–Seaton pada data historis <code>R_f(t)</code>, skrip menampilkan grafik proyeksi kapan <code>CF</code> menyentuh <code>0,75</code> serta mengoptimalkan interval cuci <code>t_opt</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>C_avg(t) = [C_clean + ∫₀^t c_loss(τ) dτ] / t</code> (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masukkan data <code>(minggu, R_f)</code> dari 6 bulan terakhir. 2. Estimasi laju pertumbuhan. 3. Cari minimum fungsi biaya rata-rata <code>C_avg(t)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Simulasi menunjukkan memajukan jadwal cuci dari <code>6 bulan</code> menjadi <code>3 bulan</code> memangkas biaya energi tahunan sebesar <code>Rp90 juta</code> dengan tambahan biaya cuci hanya <code>Rp25 juta</code> (hemat bersih <strong><code>Rp65 juta/tahun</code></strong>). Latihan: mengapa cuci terlalu sering juga merugi? Jawaban: biaya <em>downtime</em> dan kimia melampaui penghematan energi.</p>
<h4>Batas Cakupan</h4><p>Pendukung keputusan perawatan berbasis data.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 9/D dan Bab 10/E.</p>
<h4>Kesalahan umum</h4><p>Meneruskan jadwal cuci tahunan kaku meski kualitas air pendingin memburuk.</p>
</details>
<details>
<summary><h3>D. Kalkulator Kebutuhan Air Make-Up <em>Cooling Tower</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung evaporasi, <em>blowdown</em>, dan estimasi tagihan air bulanan untuk berbagai nilai <code>COC</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung evaporasi, <em>blowdown</em>, dan estimasi tagihan air bulanan untuk berbagai nilai <code>COC</code>.</p>
<h4>Poin bahasan</h4><p>Skrip singkat membandingkan kebutuhan air pada <code>COC = 2, 3, 4, 5, 6</code> sehingga manajemen langsung melihat potensi penghematan air saat pengolahan kimia ditingkatkan.</p>
<h4>Definisi &amp; notasi</h4><p><code>Make-up = E · [COC / (COC − 1)]</code> (abaikan <em>drift</em> kecil) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Input beban panas <code>Q_MW</code> dan jam operasi bulanan. 2. Evaluasi <code>E = Q / h_fg</code>. 3. Cetak tabel perbandingan <em>make-up</em> terhadap <code>COC</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menara <code>5 MW</code> (<code>E = 7,5 m³/jam</code>): menaikkan <code>COC</code> dari <code>2</code> (<code>make-up 15,0 m³/jam</code>) menjadi <code>5</code> (<code>make-up 9,38 m³/jam</code>) menghemat <strong><code>5,62 m³/jam</code></strong> (<code>~4.000 m³/bulan</code> air bersih!). Latihan: mengapa menaikkan <code>COC</code> dari <code>5</code> ke <code>10</code> tidak banyak lagi menghemat? Jawaban: kurva makin mendatar (<code>9,38 → 8,33 m³/jam</code>).</p>
<h4>Batas Cakupan</h4><p>Alat audit utilitas air pabrik.</p>
<h4>Keterkaitan</h4><p>Otomasi studi kasus Bab 4/B.</p>
<h4>Kesalahan umum</h4><p>Melupakan biaya tambahan bahan kimia <em>water treatment</em> saat memaksimalkan <code>COC</code>.</p>
</details>
<details>
<summary><h3>E. Validasi Silang Datasheet Vendor dengan Cek Dimensi Otomatis</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memeriksa konsistensi angka di dalam lembar spesifikasi vendor sebelum menandatangani pembelian (<em>PO</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa konsistensi angka di dalam lembar spesifikasi vendor sebelum menandatangani pembelian (<em>PO</em>).</p>
<h4>Poin bahasan</h4><p>Dengan mengetik ulang angka <code>ṁ, c_p, T_in, T_out, A, U, F, ΔT_lm</code> dari PDF vendor ke dalam skrip pengecek, galat ketik, salah asumsi <code>F</code>, atau <em>margin</em> tersembunyi segera terungkap dalam hitungan detik.</p>
<h4>Definisi &amp; notasi</h4><p>Toleransi kecocokan <code>Q_duty</code> dan <code>U·A·F·ΔT_lm</code> wajib di bawah <strong><code>2%</code></strong> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi neraca <code>Q_h = Q_c</code>. 2. Hitung ulang <code>ΔT_lm</code> dan <code>U_service</code>. 3. Cek apakah <code>1/U_dirty − 1/U_clean</code> tepat sama dengan total <code>R_f</code> yang dijanjikan.</p>
<h4>Contoh &amp; latihan</h4><p>Cek cepat menemukan sebuah penawaran vendor menulis <code>U_clean = 1200</code>, <code>U_dirty = 1100</code>, dan <code>R_f = 0,0004</code>—padahal <code>1/1200 + 0,0004 = 0,001233</code> → <code>U_dirty</code> seharusnya <strong><code>811</code></strong>, bukan <code>1100</code> (cacat besar!). Latihan: sebutkan dampak jika cacat ini lolos pembelian. Jawaban: alat kekurangan luas sebesar <code>35%</code> saat beroperasi.</p>
<h4>Batas Cakupan</h4><p>Perlindungan teknis sebelum pembelian aset modal.</p>
<h4>Keterkaitan</h4><p>Menutup siklus audit sejak Bab 1/A.</p>
<h4>Kesalahan umum</h4><p>Menandatangani pembelian penukar panas mahal tanpa menghitung ulang angka <code>U_dirty</code> vendor.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Studi Kasus Terintegrasi: Audit Sistem Termal Pabrik Minuman</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkai seluruh pelajaran Buku 48 dalam satu skenario audit pabrik nyata yang memadukan boiler, PHE, dan <em>cooling tower</em>.</p>
<details>
<summary><h3>A. Profil Energi dan Titik Pemborosan Utama Pabrik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan konsumsi energi termal pabrik minuman (<code>pasteurizer</code>, boiler uap, <em>chiller</em>, dan <em>cooling tower</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan konsumsi energi termal pabrik minuman (<code>pasteurizer</code>, boiler uap, <em>chiller</em>, dan <em>cooling tower</em>).</p>
<h4>Poin bahasan</h4><p>Sebuah pabrik minuman ringan beroperasi <code>6000 jam/tahun</code> memakai boiler gas <code>3 MW_th</code> (suhu cerobong <code>235 °C</code>), dua <em>pasteurizer</em> PHE ber-<code>CF</code> rendah, <code>30 m</code> pipa uap <code>DN100</code> telanjang, dan <em>cooling tower</em> ber-<code>COC = 2,5</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Audit terpadu mengelompokkan peluang menjadi: <em>no-cost</em> (perbaikan operasional), <em>low-cost</em> (isolasi &amp; cuci), dan <em>high-cost</em> (<em>retrofit</em> / WHR) (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan tagihan gas, listrik, dan air 12 bulan terakhir. 2. Lakukan survei kamera IR pada seluruh ruang boiler dan produksi. 3. Urutkan peluang berdasarkan <em>payback</em> terpendek.</p>
<h4>Contoh &amp; latihan</h4><p>Total potensi penghematan teridentifikasi: isolasi pipa &amp; katup (<code>~35 kW</code>), cuci <em>pasteurizer</em> (<code>~80 kW</code>), <em>economizer</em> boiler (<code>~150 kW</code>), serta optimasi <code>COC</code> air pendingin. Latihan: peluang mana yang wajib dieksekusi pertama? Jawaban: isolasi pipa/katup dan perbaikan <em>steam trap</em> (<em>payback</em> <code>&lt; 6 bulan</code>).</p>
<h4>Batas Cakupan</h4><p>Skenario sintetis realistis berbasis pola audit industri makanan/minuman.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 4, 7, 8, 10, dan 12.</p>
<h4>Kesalahan umum</h4><p>Langsung mengusulkan pembelian boiler baru sebelum menutup kebocoran energi murah.</p>
</details>
<details>
<summary><h3>B. Eksekusi Paket 1: Isolasi Pipa Uap &amp; Perbaikan Steam Trap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung penghematan cepat dari paket perbaikan berbiaya rendah (<em>quick wins</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penghematan cepat dari paket perbaikan berbiaya rendah (<em>quick wins</em>).</p>
<h4>Poin bahasan</h4><p>Memasang isolasi <code>50 mm</code> <em>rockwool</em> pada <code>30 m</code> pipa <code>DN100</code> telanjang (<code>180 °C</code>) memangkas rugi dari <code>~29 kW</code> ke <code>~2,3 kW</code> (hemat <code>26,7 kW</code>). Memasang 4 jaket katup lepas-pasang menghemat tambahan <code>~5,8 kW</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Total hemat <code>32,5 kW</code> panas kontinu ÷ <code>η_boiler 0,85</code> = <strong><code>38,2 kW</code> bahan bakar</strong> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang jaket aluminium bertumpuk ke bawah pada area rawan hujan. 2. Ganti 2 <em>steam trap</em> macet terbuka yang ditemukan uji IR. 3. Verifikasi suhu luar <code>&lt; 55 °C</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Selama <code>6000 jam/tahun</code> (<code>Rp1.000/kWh</code>), penghematan mencapai <strong><code>Rp229 juta/tahun</code></strong>. Dengan biaya proyek <code>Rp65 juta</code>, <em>simple payback</em> hanya <strong><code>3,4 bulan</code></strong>! Latihan: berapa penghematan per bulan? Jawaban: <code>~Rp19,1 juta/bulan</code>.</p>
<h4>Batas Cakupan</h4><p>Paket berisiko rendah dan pengembalian modal tercepat.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbaikan <em>steam trap</em> saat membalut pipa baru.</p>
</details>
<details>
<summary><h3>C. Eksekusi Paket 2: Pemulihan Panas Pasteurizer (PHE Regenerasi)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan bagaimana menaikkan efisiensi regenerasi PHE pada mesin pasteurisasi dari <code>70%</code> menjadi <code>85%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana menaikkan efisiensi regenerasi PHE pada mesin pasteurisasi dari <code>70%</code> menjadi <code>85%</code>.</p>
<h4>Poin bahasan</h4><p>Pada pasteurisasi minuman (<code>20 °C → 90 °C → 20 °C</code>), produk panas yang baru keluar dipakai memanaskan awal produk dingin yang masuk lewat zona regenerasi PHE. Menambah pelat regenerasi memangkas <strong>beban uap sekaligus beban</strong> <em>chiller</em>!</p>
<h4>Definisi &amp; notasi</h4><p>Setiap <code>10%</code> kenaikan efisiensi regenerasi memangkas kebutuhan uap dan pendinginan secara sebanding (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek sisa ruang rangka PHE <em>pasteurizer</em>. 2. Bersihkan kerak protein/gula memakai CIP. 3. Tambahkan pelat aktif untuk menaikkan regenerasi dari <code>70%</code> ke <code>85%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada laju <code>10.000 L/jam</code> (<code>2,78 kg/s</code>, <code>ΔT = 70 °C</code>, beban penuh <code>813 kW</code>): regenerasi <code>70%</code> menyisakan beban uap <code>244 kW</code>; pada <code>85%</code> sisa beban uap turun menjadi <strong><code>122 kW</code></strong> (hemat <code>122 kW</code> uap + <code>122 kW</code> dingin!). Latihan: berapa persen penurunan beban uap? Jawaban: tepat <strong><code>50%</code></strong> (<code>122/244</code>).</p>
<h4>Batas Cakupan</h4><p>Contoh klasik sinergi Bab 11/B dan Bab 13/A.</p>
<h4>Keterkaitan</h4><p>Aplikasi paling bernilai di industri makanan/minuman.</p>
<h4>Kesalahan umum</h4><p>Mendinginkan minuman panas langsung memakai <em>chiller</em> listrik mahal tanpa zona regenerasi PHE.</p>
</details>
<details>
<summary><h3>D. Eksekusi Paket 3: Economizer Boiler &amp; Optimasi COC</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung penghematan bahan bakar cerobong dan penghematan air <em>cooling tower</em> pada tahap kedua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penghematan bahan bakar cerobong dan penghematan air <em>cooling tower</em> pada tahap kedua.</p>
<h4>Poin bahasan</h4><p>Pemasangan <em>economizer</em> menurunkan suhu cerobong boiler gas dari <code>235 °C</code> ke <code>150 °C</code> (<code>ΔT = 85 °C</code>, hemat <code>~4%</code> bahan bakar ≈ <code>120 kW</code>). Menaikkan <code>COC</code> <em>cooling tower</em> dari <code>2,5</code> ke <code>4,5</code> memangkas air <em>blowdown</em> secara drastis.</p>
<h4>Definisi &amp; notasi</h4><p>Jaga <code>T_flue,out</code> jauh di atas titik embun gas alam (<code>~60 °C</code>) dan pantau konduktivitas air menara (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan sisa tekanan <em>draft</em> fan boiler memadai untuk rugi <code>economizer</code>. 2. Pasang <em>blowdown</em> otomatis berbasis sensor konduktivitas. 3. Pantau <code>approach</code> menara.</p>
<h4>Contoh &amp; latihan</h4><p>Penghematan gas <em>economizer</em> (<code>120 kW × 6000 jam × Rp1.000</code>) = <strong><code>Rp720 juta/tahun</code></strong>. Dengan investasi <code>Rp900 juta</code>, <em>payback</em> <strong><code>1,25 tahun</code></strong>. Latihan: hitung total penghematan gabungan Paket 1 + Paket 3 per tahun. Jawaban: <strong><code>Rp949 juta/tahun</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Paket investasi menengah–besar yang layak didanai dari hasil penghematan Paket 1.</p>
<h4>Keterkaitan</h4><p>Menyatukan Bab 4/B dan Bab 7/C.</p>
<h4>Kesalahan umum</h4><p>Mengejar <code>economizer</code> sebelum mengevaluasi apakah boiler beroperasi pada tekanan dan rasio udara–bahan bakar optimal.</p>
</details>
<details>
<summary><h3>E. Rangkuman Prioritas Eksekusi dan Pelacakan M&amp;V</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyusun urutan implementasi bertahap berikut target verifikasi penghematan tiga bulan pasca-proyek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan implementasi bertahap berikut target verifikasi penghematan tiga bulan pasca-proyek.</p>
<h4>Poin bahasan</h4><p>Urutan terbaik: (1) Bulan 1: Paket 1 (isolasi &amp; <em>trap</em>, <em>payback</em> <code>3,4 bln</code>); (2) Bulan 2–3: Paket 2 (CIP &amp; tambah pelat PHE); (3) Bulan 4–8: Paket 3 (<em>economizer</em> &amp; <code>COC</code> otomatis). Seluruh penghematan dipantau lewat rasio <strong><code>kWh_th / ton_produk</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Pengukuran pasca-proyek (<em>M&amp;V</em>) membandingkan intensitas energi aktual terhadap <em>baseline</em> ternormalisasi beban produksi (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Dokumentasikan angka <em>baseline</em> per bulan. 2. Eksekusi paket berurutan sesuai <em>cash flow</em>. 3. Audit ulang 3 bulan pasca-proyek untuk memvalidasi penghematan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelum audit, intensitas energi pabrik <code>320 kWh_th/ton</code>. Setelah ketiga paket selesai, turun ke <code>~255 kWh_th/ton</code> (<strong>hemat <code>~20%</code> energi termal total pabrik</strong>!). Latihan: mengapa memakai satuan <code>kWh/ton</code> bukan <code>kWh</code> mentah? Jawaban: agar tidak bias oleh naik-turun volume produksi bulanan.</p>
<h4>Batas Cakupan</h4><p>Pola manajemen energi pabrik berkelas dunia.</p>
<h4>Keterkaitan</h4><p>Penutup studi kasus terintegrasi menuju Bab 17–18.</p>
<h4>Kesalahan umum</h4><p>Menilai proyek penghematan energi hanya dari tagihan total bulan lalu tanpa menormalisasi volume produksi.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Audit Diagnostik: Lima Kesalahan Fatal Proyek Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kasus kegagalan nyata di industri agar pembaca tidak mengulang kesalahan yang sama pada peralatan baru maupun <em>retrofit</em>.</p>
<details>
<summary><h3>A. Kasus 1: Memakai Nilai <code>U_clean</code> untuk Membeli Alat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memperlihatkan kekurangan kapasitas <code>30–40%</code> dalam beberapa bulan pertama akibat tidak memasukkan <code>R_f</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperlihatkan kekurangan kapasitas <code>30–40%</code> dalam beberapa bulan pertama akibat tidak memasukkan <code>R_f</code>.</p>
<h4>Poin bahasan</h4><p>Pembeli memilih unit <code>10 m²</code> berdasarkan <code>U_clean = 2000 W/m²·K</code> untuk beban <code>400 kW</code> (<code>ΔT_lm = 20 °C</code>). Begitu muncul kerak tipis <code>R_f = 0,0003</code>, <code>U</code> anjlok ke <code>1250</code> sehingga alat hanya mampu mentransfer <strong><code>250 kW</code> (<code>62,5%</code> target!)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu rancang memakai <code>U_service</code> (<em>fouled</em>) + <em>margin</em> <code>10–25%</code> (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek kolom <code>R_f</code> pada datasheet penawaran. 2. Hitung ulang <code>U_dirty</code> secara mandiri. 3. Pastikan <code>A_provided ≥ A_dirty</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk tetap mencapai <code>400 kW</code> saat kotor (<code>U_dirty = 1250</code>, <code>ΔT_lm = 20</code>), luas seharusnya <strong><code>16 m²</code></strong>—kekurangan <code>6 m²</code> sejak hari pertama pembelian! Latihan: hitung luas bila <code>margin</code> <code>15%</code> ditambahkan. Jawaban: <code>18,4 m²</code>.</p>
<h4>Batas Cakupan</h4><p>Audit terhadap kesalahan Bab 1/A.</p>
<h4>Keterkaitan</h4><p>Kesalahan spesifikasi nomor satu pada pengadaan industri.</p>
<h4>Kesalahan umum</h4><p>Memilih penawaran vendor termurah tanpa menyadari vendor tersebut mengeset <code>R_f = 0</code>.</p>
</details>
<details>
<summary><h3>B. Kasus 2: Salah Membaca Suhu Lingkungan &amp; <em>Recirculation</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung penalti kapasitas akibat menaruh kondensor/<em>cooling tower</em> di ruang tertutup panas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penalti kapasitas akibat menaruh kondensor/<em>cooling tower</em> di ruang tertutup panas.</p>
<h4>Poin bahasan</h4><p>Kondensor yang diuji pada <code>T_amb = 32 °C</code> ternyata beroperasi di ruang atap berdinding beton dengan udara resirkulasi <code>44 °C</code>. Kehilangan <code>12 °C</code> beda suhu langsung memotong kapasitas buang hingga <strong><code>~35%</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Tambahkan jarak bebas sirkulasi dan ukur <code>T_amb,lokal</code> di puncak musim kemarau (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek tata letak fisik terhadap dinding, atap, dan buangan udara unit sebelah. 2. Rancang memakai suhu maksimum lokasi (<code>99th percentile</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Radiator/kondensor ber-<code>T_cond = 55 °C</code>: beda suhu turun dari <code>23 °C</code> (<code>55 − 32</code>) menjadi hanya <code>11 °C</code> (<code>55 − 44</code>)—kapasitas terpangkas lebih dari <strong>separuh</strong>! Latihan: berapa kenaikan <code>T_cond</code> agar tetap mampu membuang panas penuh? Jawaban: melonjak hingga <code>67 °C</code> (kompresor <em>trip</em>!).</p>
<h4>Batas Cakupan</h4><p>Audit terhadap kesalahan Bab 2/E dan Bab 3/C.</p>
<h4>Keterkaitan</h4><p>Berlaku pada radiator, AC, dan <em>cooling tower</em>.</p>
<h4>Kesalahan umum</h4><p>Menggunakan suhu cuaca BMKG malam hari untuk mendesain unit yang berjalan di atap seng siang hari.</p>
</details>
<details>
<summary><h3>C. Kasus 3: Mengabaikan <em>Steam Trap</em> dan Titik Embun Asam</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan dua kesalahan klasik pada sistem uap dan gas buang boiler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan dua kesalahan klasik pada sistem uap dan gas buang boiler.</p>
<h4>Poin bahasan</h4><p>Pada sisi pemanas uap, <em>steam trap</em> rusak menenggelamkan tabung hingga kapasitas anjlok. Pada sisi gas buang <em>economizer</em>, mendinginkan gas bersulfur di bawah titik embun (<code>~135 °C</code>) menghasilkan asam sulfat yang melubangi pipa baja dalam <code>1 tahun</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Periksa kondisi <em>trap</em> secara berkala dan jaga batas bawah <code>T_stack</code> aman material (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Audit seluruh <em>steam trap</em> tiap <code>6 bulan</code>. 2. Gunakan material tahan asam (<em>stainless/glass-lined</em>) hanya bila ingin mengambil panas di bawah titik embun.</p>
<h4>Contoh &amp; latihan</h4><p>Penurunan <code>T_stack</code> boiler batu bara dari <code>145 °C</code> ke <code>105 °C</code> hanya menghemat <code>~1,8%</code> bahan bakar tetapi memicu biaya ganti <em>economizer</em> korosi ratusan juta rupiah setiap tahun. Latihan: bahan bakar mana yang relatif aman terhadap suhu rendah (<code>~60 °C</code>)? Jawaban: gas alam rendah sulfur (dengan <em>condensing boiler</em> khusus).</p>
<h4>Batas Cakupan</h4><p>Audit terhadap kesalahan Bab 7/C dan Bab 10/D.</p>
<h4>Keterkaitan</h4><p>Menekankan keseimbangan antara efisiensi dan umur material.</p>
<h4>Kesalahan umum</h4><p>Mengejar rekor suhu cerobong terendah menggunakan pipa baja karbon biasa.</p>
</details>
<details>
<summary><h3>D. Kasus 4: Mengira <em>Bypass</em> Internal adalah Kerak</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mencegah pemborosan biaya pencucian kimia berulang pada kerusakan gasket mekanis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah pemborosan biaya pencucian kimia berulang pada kerusakan gasket mekanis.</p>
<h4>Poin bahasan</h4><p>Operator menyimpulkan penukar panas kotor karena <code>T_out</code> turun, lalu memesan pencucian kimia tiga kali berturut-turut tanpa hasil—padahal <code>Δp</code> terukur jauh lebih rendah dari normal akibat gasket sekat robek.</p>
<h4>Definisi &amp; notasi</h4><p>Wajib bandingkan tren <code>U</code> <strong>dan</strong> <code>Δp</code> berpasangan sebelum mengorder pembersihan (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek <code>Δp</code> sebelum membongkar. 2. Bila <code>Δp</code> turun bersamaan dengan <code>U</code>, jadwalkan inspeksi mekanis gasket/sekat.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga kali cuci kimia menghabiskan <code>Rp60 juta</code> tanpa hasil; satu kali ganti gasket sekat seharga <code>Rp4 juta</code> langsung mengembalikan <code>100%</code> kapasitas alat. Latihan: sebutkan ciri pembeda utama antara kerak dan <em>bypass</em>. Jawaban: kerak menaikkan <code>Δp</code>, <em>bypass</em> menurunkan <code>Δp</code>.</p>
<h4>Batas Cakupan</h4><p>Audit terhadap kesalahan Bab 10/B.</p>
<h4>Keterkaitan</h4><p>Menghemat biaya perawatan pabrik secara drastis.</p>
<h4>Kesalahan umum</h4><p>Hanya memantau suhu tanpa memasang pengukur tekanan <code>Δp</code> di kedua sisi alat.</p>
</details>
<details>
<summary><h3>E. Kasus 5: Mengabaikan Efek Pengurangan Diameter pada <code>Δp</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa kerak tipis <code>2 mm</code> di dalam pipa kecil langsung membuat pompa gagal memenuhi debit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa kerak tipis <code>2 mm</code> di dalam pipa kecil langsung membuat pompa gagal memenuhi debit.</p>
<h4>Poin bahasan</h4><p>Pipa <code>20 mm</code> dengan kerak <code>2 mm</code> kehilangan <strong><code>36%</code> luas penampang</strong> dan mengalami lonjakan rugi gesek hingga <strong><code>3×</code> lipat</strong>. Akibatnya pompa bergeser jauh ke kiri kurva, debit anjlok, dan panas makin memburuk (lingkaran setan!).</p>
<h4>Definisi &amp; notasi</h4><p><code>Δp_dirty / Δp_clean ≈ (D_i / D_eff)^5</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa arus listrik motor pompa saat <em>fouling</em> terjadi. 2. Segera jadwalkan pembersihan bila debit mulai turun di bawah kecepatan minimum anti-endapan.</p>
<h4>Contoh &amp; latihan</h4><p>Bila debit air pendingin turun <code>30%</code> akibat kerak, bukan hanya <code>R_f</code> yang naik, tetapi <code>h_i ∝ v^0,8</code> ikut turun <code>25%</code> dan <code>ΔT_air</code> membesar! Latihan: hitung rasio luas <code>(D_eff / D_i)²</code> untuk <code>D_i = 20 mm, t_f = 2 mm</code>. Jawaban: <code>0,64</code> (<code>−36%</code>).</p>
<h4>Batas Cakupan</h4><p>Audit terhadap kesalahan Bab 9/E.</p>
<h4>Keterkaitan</h4><p>Menjelaskan fenomena <em>snowballing</em> pada penurunan kinerja penukar panas.</p>
<h4>Kesalahan umum</h4><p>Menganggap kerak tipis <code>1–2 mm</code> tidak berpengaruh terhadap kinerja hidrolik pompa.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Kompetensi Akhir, dan Peta Jalan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum keseluruhan seri manajemen termal aplikasi nyata dari elektronik watt hingga pembangkit megawatt.</p>
<details>
<summary><h3>A. Peta Penguasaan Buku 48: Audit hingga Keputusan Retrofit</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyatukan seluruh metode evaluasi peralatan nyata ke dalam satu siklus kerja rekayasa 5 tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan seluruh metode evaluasi peralatan nyata ke dalam satu siklus kerja rekayasa 5 tahap.</p>
<h4>Poin bahasan</h4><p>Lima tahap baku: <strong>(1) Audit Data</strong> (neraca <code>Q_h ≈ Q_c</code>); <strong>(2) Diagnosis</strong> (<code>U_act</code>, <code>CF</code>, <code>Δp</code>, <em>controlling resistance</em>); <strong>(3) Solusi Murah</strong> (cuci, <em>steam trap</em>, isolasi, <em>counterflow</em>); <strong>(4) Evaluasi Retrofit</strong> (<code>CAPEX</code>, <code>OPEX</code>, <em>payback</em>); dan <strong>(5) Pemantauan M&amp;V</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Siklus kerja ini berlaku universal untuk radiator, kondensor AC, <em>cooling tower</em>, maupun <em>heat exchanger</em> pabrik (Hewitt et al., 1994).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai selalu dari tahap 1 sebelum mengeluarkan uang di tahap 4. 2. Dokumentasikan tiap asumsi dan hasil verifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Mengikuti 5 tahap berurutan mencegah kesalahan umum membeli peralatan baru ketika masalah sebenarnya cukup diatasi oleh cuci CIP atau perbaikan <em>baffle</em> murah. Latihan: sebutkan tahap yang paling sering dilompati proyek gagal. Jawaban: Tahap 1 (verifikasi data &amp; neraca) dan Tahap 5 (M&amp;V).</p>
<h4>Batas Cakupan</h4><p>Sintesis puncak Buku 48.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 1–17 dalam satu kerangka operasional.</p>
<h4>Kesalahan umum</h4><p>Memulai proyek perbaikan langsung dari pengajuan penawaran vendor baru.</p>
</details>
<details>
<summary><h3>B. Keterkaitan Buku 48 dengan Seluruh Cabang Konversi Energi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menempatkan Buku 48 dalam peta jalan kurikulum Cabang Konversi Energi dan Termofluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan Buku 48 dalam peta jalan kurikulum Cabang Konversi Energi dan Termofluida.</p>
<h4>Poin bahasan</h4><p>Buku 48 memanfaatkan teori penukar panas <strong>Buku 42</strong>, mendampingi manajemen termal elektronik <strong>Buku 47</strong>, serta melayani kebutuhan terapan pembangkit daya (<strong>Buku 25–26</strong>) dan refrigerasi/HVAC (<strong>Buku 54</strong>) tanpa mengambil alih teori desain intinya.</p>
<h4>Definisi &amp; notasi</h4><p>Peta rujuk silang resmi: Buku 42 (LMTD/NTU) → <strong>Buku 48 (Studi Kasus &amp; Kelayakan)</strong> ↔ Buku 47 (Elektronik) / Buku 25–26 (PLTU/PLTGU) / Buku 54 (HVAC) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kembali ke Buku 42 bila membutuhkan penurunan rumus <code>F</code> atau <code>ε-NTU</code>. 2. Lanjut ke Buku 54 untuk desain beban pendingin ruang dan psikrometrika.</p>
<h4>Contoh &amp; latihan</h4><p>Saat mengaudit kondensor AC gedung, Buku 48 menilai <code>Q_kond</code>, kebersihan sirip, dan COP lapangan, sementara Buku 54 merancang beban pendingin ruangan dan saluran udara <em>ducting</em>. Latihan: buku mana yang membahas konduksi numerik 2D/3D? Jawaban: <strong>Buku 46</strong>.</p>
<h4>Batas Cakupan</h4><p>Navigasi resmi seri Termofluida.</p>
<h4>Keterkaitan</h4><p>Menutup kelompok <em>Perpindahan Kalor dan Massa</em>.</p>
<h4>Kesalahan umum</h4><p>Mencoba merancang siklus turbin uap lengkap hanya bermodalkan neraca <em>feedwater heater</em> Buku 48.</p>
</details>
<details>
<summary><h3>C. Daftar Periksa Cepat Sebelum Membeli Penukar Panas Baru</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyediakan 6 pertanyaan final untuk memastikan <em>datasheet</em> pembelian bebas jebakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan 6 pertanyaan final untuk memastikan <em>datasheet</em> pembelian bebas jebakan.</p>
<h4>Poin bahasan</h4><p>Enam cek wajib: (1) Apakah neraca <code>Q_h = Q_c</code> cocok <code>&lt; 2%</code>? (2) Apakah <code>R_f</code> realistis sudah masuk di <code>U_dirty</code>? (3) Apakah <code>overdesign</code> wajar (<code>10–25%</code>)? (4) Apakah kecepatan <code>v ≥ 1,2 m/s</code> (air)? (5) Apakah <code>Δp</code> masuk batas pompa? (6) Apakah akses pembersihan/servis mudah?</p>
<h4>Definisi &amp; notasi</h4><p>Kepatuhan 6 cek ini mencegah kerugian biaya modal dan masalah operasi jangka panjang (Shah &amp; Sekulić, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa tiap poin langsung di PDF penawaran vendor. 2. Minta klarifikasi tertulis untuk setiap nilai yang janggal.</p>
<h4>Contoh &amp; latihan</h4><p>Checklist singkat ini sanggup menangkap cacat klasik seperti <code>U_clean = U_dirty</code>, kecepatan terlalu rendah <code>0,4 m/s</code>, maupun kekurangan <em>margin</em> luas. Latihan: mengapa akses ruang tarik <em>bundle</em> perlu dicek di <em>layout</em> pabrik? Jawaban: agar pipa dapat ditarik keluar saat inspeksi dan <em>retubing</em>.</p>
<h4>Batas Cakupan</h4><p>Panduan praktis pembelian rekayasa.</p>
<h4>Keterkaitan</h4><p>Konsolidasi pelajaran Bab 1, 9, 12, dan 17.</p>
<h4>Kesalahan umum</h4><p>Membeli penukar panas <em>shell-and-tube</em> lalu meletakkannya mepet tembok sehingga <em>tube bundle</em> mustahil ditarik.</p>
</details>
<details>
<summary><h3>D. Standar Pengukuran Keberhasilan Pasca-Retrofit (M&amp;V)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjamin angka penghematan pada proposal benar-benar tercatat pada meteran energi perusahaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin angka penghematan pada proposal benar-benar tercatat pada meteran energi perusahaan.</p>
<h4>Poin bahasan</h4><p>Setelah modifikasi selesai, pantau <code>Q_actual</code>, <code>Δp</code>, <code>CF</code>, dan konsumsi energi spesifik (<code>kWh/ton</code>) minimal <strong><code>3 bulan</code></strong> di berbagai tingkat beban. Bandingkan hasil terhadap <em>baseline</em> ternormalisasi.</p>
<h4>Definisi &amp; notasi</h4><p>Keberhasilan proyek terukur bila penghematan aktual berada dalam rentang <code>±15%</code> dari prediksi awal (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kalibrasi ulang sensor suhu/aliran sebelum uji penerimaan. 2. Catat data selama kondisi produksi stabil. 3. Laporkan <em>actual payback</em> kepada manajemen.</p>
<h4>Contoh &amp; latihan</h4><p>Bila prediksi awal menghemat <code>Rp200 juta/tahun</code> dan data M&amp;V 3 bulan menunjukkan laju <code>Rp185 juta/tahun</code>, proyek dinyatakan <strong>berhasil</strong> dan siap dijadikan rujukan pabrik cabang lain. Latihan: mengapa perlu dinormalisasi terhadap suhu lingkungan luar? Jawaban: agar penurunan suhu musim hujan tidak diklaim keliru sebagai penghematan alat.</p>
<h4>Batas Cakupan</h4><p>Standar tata kelola proyek efisiensi energi.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Bab 12/E dan Bab 16/E.</p>
<h4>Kesalahan umum</h4><p>Melupakan evaluasi pasca-proyek sehingga tidak pernah tahu apakah modifikasi benar-benar menghemat uang.</p>
</details>
<details>
<summary><h3>E. Proyek Akhir: Studi Kasus Audit Termal Mandiri</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengajak pembaca menyusun satu laporan audit termal lengkap untuk peralatan nyata di rumah, bengkel, atau pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengajak pembaca menyusun satu laporan audit termal lengkap untuk peralatan nyata di rumah, bengkel, atau pabrik.</p>
<h4>Poin bahasan</h4><p>Pilih satu sistem nyata (radiator kendaraan, AC <em>split</em>, pemanas air, atau <em>heat exchanger</em> pabrik). Lakukan pengukuran suhu masuk–keluar, hitung neraca panas, identifikasi resistansi dominan, susun 2 opsi perbaikan (murah &amp; <em>retrofit</em>), dan estimasi <em>payback</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan akhir memenuhi standar Buku 48: data terukur sahih, konversi SI penuh, cek kewajaran nilai <code>U</code>, dan skrip perhitungan Python Bab 15 (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat spesifikasi alat &amp; kondisi operasi puncak. 2. Evaluasi <code>U_act</code> atau <code>COP</code> lapangan. 3. Sajikan rekomendasi satu halaman bergaya Bab 12/E.</p>
<h4>Contoh &amp; latihan</h4><p>Sebagai contoh sederhana di rumah: ukur <code>T_in</code> dan <code>T_out</code> udara pada unit <em>outdoor</em> AC sebelum dan sesudah mencuci kisi kondensor, lalu bandingkan arus ampere listriknya. Latihan: sebutkan manfaat langsung proyek akhir ini. Jawaban: mengubah rumus perpindahan panas menjadi keterampilan diagnosis dan penghematan nyata.</p>
<h4>Batas Cakupan</h4><p>Evaluasi pencapaian akhir buku.</p>
<h4>Keterkaitan</h4><p>Menutup tuntas Blueprint Buku 48.</p>
<h4>Kesalahan umum</h4><p>Menyusun laporan audit akhir tanpa mencantumkan estimasi penghematan energi dan waktu balik modal.</p>
</details>
</details>
