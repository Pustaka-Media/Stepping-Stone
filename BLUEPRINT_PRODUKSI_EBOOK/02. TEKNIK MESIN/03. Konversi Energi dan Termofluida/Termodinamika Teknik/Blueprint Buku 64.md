<h1>Gas Ideal dan Proses Politropik</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 03. Konversi Energi dan Termofluida | Kelompok Termodinamika Teknik | Blueprint Buku 64 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Termodinamika gas ideal: persamaan Pv = RT; kalor jenis cv dan cp serta k = cp/cv; proses politropik (Pv^n = C: isokorik, isobarik, isotermal, isentropik); gas monoatomik versus diatomik; campuran gas ideal (mass/mole fraction, berat molekul, R campuran); analisis gas pembakaran pengantar. TIDAK membahas gas nyata dan faktor kompresibilitas Z penuh (Buku 63), tidak membahas termodinamika statistik dan fungsi partisi (di luar 12 bidang: fisika statistik lanjutan), dan tidak membahas termokimia serta reaksi kimia (Buku 69–71).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Cengel et al. (2019)</strong> — Yunus A. Çengel, Michael A. Boles, dan Mehmet Kanoğlu, <em>Thermodynamics: An Engineering Approach</em>, Edisi ke-9, McGraw-Hill, 2019.</li>
<li><strong>Moran et al. (2018)</strong> — Michael J. Moran, Howard N. Shapiro, Daisie D. Boettner, dan Margaret B. Bailey, <em>Fundamentals of Engineering Thermodynamics</em>, Edisi ke-9, Wiley, 2018.</li>
<li><strong>Borgnakke &amp; Sonntag (2019)</strong> — Claus Borgnakke dan Richard E. Sonntag, <em>Fundamentals of Thermodynamics</em>, Edisi ke-10, Wiley, 2019.</li>
<li><strong>NIST (2023)</strong> — National Institute of Standards and Technology, <em>NIST Chemistry WebBook, SRD 69: Thermophysical Properties of Fluid Systems</em>, NIST, 2023.</li>
</ul>

<h2>Daftar Bab Buku 64</h2>

<details>
<summary><h2>Bab 1: Persamaan Keadaan Gas Ideal dan Konstanta Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan hukum gas ideal dalam basis massa dan molar serta batas validitasnya dibandingkan gas nyata.</p>
<details>
<summary><h3>A. Hukum Gas Ideal: Basis Massa dan Basis Molar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengonversi dengan lancar antara bentuk massa (<code>P V = m R T</code>) dan bentuk molar (<code>P V = N R_u T</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi dengan lancar antara bentuk massa (<code>P V = m R T</code>) dan bentuk molar (<code>P V = N R_u T</code>).</p>
<h4>Poin bahasan</h4><p>Model <strong>gas ideal</strong> memperlakukan molekul sebagai partikel titik tanpa gaya tarik antar-molekul. Konstanta gas spesifik <strong><code>R</code></strong> berbeda tiap gas (<code>R = R_u / M</code>), sedangkan konstanta gas universal <strong><code>R_u</code></strong> bernilai sama untuk semua gas.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_u = 8,31447 kJ/(kmol·K)</code>; <code>P v = R T</code>; <code>R = R_u / M</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil massa molar <code>M</code> (<code>kg/kmol</code>). 2. Hitung <code>R = 8,3145 / M</code>. 3. Pastikan <code>T</code> dalam <strong>kelvin</strong> dan <code>P</code> absolut (<code>kPa</code> bila <code>V</code> dalam <code>m³</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk udara kering (<code>M = 28,97 kg/kmol</code>): <code>R = 8,3145 / 28,97 = 0,2870 kJ/(kg·K)</code>. Di <code>100 kPa</code>, <code>300 K</code>: <strong><code>v = (0,287 × 300)/100 = 0,861 m³/kg</code></strong> (<code>ρ = 1,161 kg/m³</code>). Latihan: hitung <code>R</code> untuk metana (<code>M = 16,04</code>). Jawaban: <code>0,5184 kJ/(kg·K)</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus gas jauh dari titik kritis (<code>Z ≈ 1</code>); penyimpangan gas nyata ada di Buku 63.</p>
<h4>Keterkaitan</h4><p>Persamaan dasar seluruh Bab 2–18.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>R = 0,287</code> untuk gas selain udara atau memasukkan suhu dalam <code>°C</code>.</p>
</details>
<details>
<summary><h3>B. Rasio Keadaan Tanpa Mencari Massa (<code>P_1 V_1 / T_1 = P_2 V_2 / T_2</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung salah satu sifat akhir gas ideal dalam sistem tertutup secara cepat menggunakan hukum gas gabungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung salah satu sifat akhir gas ideal dalam sistem tertutup secara cepat menggunakan hukum gas gabungan.</p>
<h4>Poin bahasan</h4><p>Selama massa <code>m</code> tetap di dalam tangki atau silinder tertutup, hasil bagi <code>P V / T</code> selalu bernilai <strong>konstan</strong>. Metode rasio ini menghilangkan kebutuhan mencari nilai <code>m</code> maupun <code>R</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_1 V_1 / T_1 = P_2 V_2 / T_2</code> (<code>P</code> absolut, <code>T</code> kelvin) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Konversi semua suhu ke kelvin dan tekanan ke absolut. 2. Identifikasi variabel konstan (bila ada) untuk dicoret. 3. Selesaikan variabel akhir yang dicari.</p>
<h4>Contoh &amp; latihan</h4><p>Ban mobil bersuhu <code>25 °C</code> (<code>298 K</code>) bertekanan <em>gauge</em> <code>200 kPa</code> (<code>P_abs = 301 kPa</code>) memanas di aspal ke <code>55 °C</code> (<code>328 K</code>, <code>V</code> tetap): <code>P_2,abs = 301 × (328/298) = 331,3 kPa</code> → <strong><code>P_2,gauge = 230,3 kPa</code></strong>. Latihan: berapa <code>P_2,gauge</code> jika memanas ke <code>85 °C</code> (<code>358 K</code>)? Jawaban: <code>260,6 kPa</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus massa tetap (sistem tertutup).</p>
<h4>Keterkaitan</h4><p>Digunakan terus pada seluruh proses Bab 4–8.</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>P_2 = P_1 × (55 / 25)</code> memakai derajat Celsius.</p>
</details>
<details>
<summary><h3>C. Massa Jenis Gas Ideal dan Efek Ketinggian</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan ketergantungan densitas <code>ρ</code> terhadap tekanan dan suhu untuk analisis aerodinamika dan mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan ketergantungan densitas <code>ρ</code> terhadap tekanan dan suhu untuk analisis aerodinamika dan mesin.</p>
<h4>Poin bahasan</h4><p>Dengan mengganti <code>v = 1 / ρ</code> ke <code>P v = R T</code>, diperoleh <strong><code>ρ = P / (R T)</code></strong>. Kenaikan suhu udara <code>30 °C</code> saja langsung menurunkan kerapatan udara sebesar <code>~10%</code>!</p>
<h4>Definisi &amp; notasi</h4><p><code>ρ = P / (R T)</code> (satuan <code>kg/m³</code> bila <code>P</code> dalam <code>kPa</code> dan <code>R</code> dalam <code>kJ/kg·K</code>) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan <code>P</code> dan <code>T</code> lokal. 2. Bagi <code>P</code> dengan <code>R T</code>. 3. Bandingkan dengan kondisi standar (<code>101,3 kPa, 288 K</code> → <code>ρ = 1,225 kg/m³</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Di bandara panas (<code>T = 40 °C = 313 K</code>, <code>P = 100 kPa</code>), densitas udara <code>ρ = 100 / (0,287 × 313) = 1,113 kg/m³</code> (<code>−9,1%</code> dibanding standar!). Ini membuat daya angkat sayap dan daya mesin <em>naturally aspirated</em> turun. Latihan: hitung <code>ρ</code> gas <code>CO_2</code> (<code>R = 0,1889</code>) di <code>100 kPa, 300 K</code>. Jawaban: <code>1,765 kg/m³</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk udara kering; udara lembap sedikit lebih ringan karena <code>M_H2O = 18 &lt; 29</code>.</p>
<h4>Keterkaitan</h4><p>Terkait dengan koreksi elevasi <em>heat sink</em> Buku 47.</p>
<h4>Kesalahan umum</h4><p>Menganggap udara selalu berdensitas <code>1,2 kg/m³</code> di ketinggian <code>3000 m</code>.</p>
</details>
<details>
<summary><h3>D. Ringkasan Batas Validitas Gas Ideal (<code>Z ≈ 1</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merangkum cek cepat <code>P_R</code> dan <code>T_R</code> sebelum mengaplikasikan rumus Buku 64 pada gas bertekanan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum cek cepat <code>P_R</code> dan <code>T_R</code> sebelum mengaplikasikan rumus Buku 64 pada gas bertekanan tinggi.</p>
<h4>Poin bahasan</h4><p>Sebagai aturan praktis: model gas ideal aman (galat <code>&lt; 2–3%</code>) bila <strong><code>P_R &lt; 0,1</code></strong> atau <strong><code>T_R &gt; 2</code></strong>. Untuk udara, <code>N_2</code>, <code>O_2</code>, <code>H_2</code>, dan <code>He</code> di atas suhu ruang dan di bawah <code>~30 bar</code>, gas ideal sangat akurat.</p>
<h4>Definisi &amp; notasi</h4><p>Rincian faktor kompresibilitas <code>Z</code> penuh berada di <strong>Buku 63</strong> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa <code>P</code> dan <code>T</code> terhadap <code>P_cr</code> dan <code>T_cr</code>. 2. Bila <code>|Z − 1| &gt; 0,03</code>, beralihlah ke tabel/EOS Buku 63.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk helium (<code>T_cr = 5,2 K</code>, <code>P_cr = 0,23 MPa</code>) pada <code>300 K</code>, <code>T_R = 57,7</code> — bahkan di <code>100 bar</code> helium masih berperilaku sangat ideal! Latihan: sebutkan satu gas di suhu ruang yang <em>tidak</em> aman dianggap ideal pada <code>15 bar</code>. Jawaban: <code>R-134a</code> atau propana (dekat kubah jenuh).</p>
<h4>Batas Cakupan</h4><p>Pengingat batas cakupan dari Buku 63.</p>
<h4>Keterkaitan</h4><p>Menjaga disiplin pemodelan sebelum masuk ke <code>c_v, c_p</code> Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menerapkan proses politropik gas ideal pada uap air jenuh di turbin PLTU.</p>
</details>
<details>
<summary><h3>E. Volume Molar Standar dan Normal (<code>STP</code> vs <code>NTP</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan konvensi <code>STP</code> dan <code>NTP</code> agar tidak keliru mengonversi <code>Nm³/jam</code> ke <code>kg/s</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan konvensi <code>STP</code> dan <code>NTP</code> agar tidak keliru mengonversi <code>Nm³/jam</code> ke <code>kg/s</code>.</p>
<h4>Poin bahasan</h4><p>Industri gas sering mencatat debit dalam <code>Nm³/h</code> (<em>Normal</em>, <code>0 °C, 101,3 kPa</code> → <strong><code>v_m = 22,41 L/mol</code></strong>) atau <code>Sm³/h</code> (<em>Standard</em>, <code>15–20 °C, 101,3 kPa</code> → <strong><code>v_m ≈ 23,6–24,0 L/mol</code></strong>). Selalu cek definisi suhu acuan vendor!</p>
<h4>Definisi &amp; notasi</h4><p><code>Ṅ (kmol/s) = V̇_N (Nm³/s) / 22,414</code>; <code>ṁ = Ṅ · M</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek definisi suhu referensi (<code>0 °C</code> vs <code>15 °C</code> vs <code>25 °C</code>). 2. Hitung laju molar <code>Ṅ</code>. 3. Kalikan dengan massa molar <code>M</code> untuk <code>ṁ</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Debit udara <code>224,1 Nm³/jam</code> (<code>0,06226 Nm³/s</code>) setara laju molar <code>0,00278 kmol/s</code>, sehingga massa <strong><code>ṁ = 0,00278 × 28,97 = 0,0805 kg/s</code></strong> (<code>290 kg/jam</code>). Latihan: berapa volume 1 kmol gas ideal pada <code>25 °C</code> (<code>298,15 K</code>) dan <code>101,325 kPa</code>? Jawaban: <strong><code>24,47 m³</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Konversi praktis industri kompresor dan pipa gas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 1/A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>22,4 L/mol</code> untuk gas pada suhu ruang <code>25 °C</code> (<code>24,5 L/mol</code> — meleset <code>9%</code>).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Energi Dalam, Entalpi, dan Kalor Jenis (c_v, c_p, k)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas sifat energi gas ideal (<code>u(T), h(T)</code>), hubungan Mayer <code>c_p − c_v = R</code>, dan rasio kalor jenis <code>k</code>.</p>
<details>
<summary><h3>A. Ketergantungan <code>u</code> dan <code>h</code> Hanya pada Suhu <code>T</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa perubahan energi dalam dan entalpi gas ideal sama sekali tidak bergantung pada tekanan <code>P</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa perubahan energi dalam dan entalpi gas ideal sama sekali tidak bergantung pada tekanan <code>P</code>.</p>
<h4>Poin bahasan</h4><p>Dari hasil relasi Maxwell (Buku 63), untuk gas ideal <strong><code>du = c_v(T) dT</code></strong> dan <strong><code>dh = c_p(T) dT</code></strong>. Artinya, untuk perubahan suhu sama, <code>Δu</code> gas ideal identik entah prosesnya isokorik, isobarik, atau politropik!</p>
<h4>Definisi &amp; notasi</h4><p><code>Δu = ∫ c_v(T) dT ≈ c_v,avg ΔT</code>; <code>Δh = ∫ c_p(T) dT ≈ c_p,avg ΔT</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek apakah <code>ΔT</code> kecil (<code>&lt; 200 K</code> → boleh <code>c_v, c_p</code> konstan). 2. Untuk <code>ΔT</code> besar, pakai <strong><code>c_avg</code></strong> pada suhu rata-rata <code>T_avg = (T_1 + T_2)/2</code> atau tabel gas ideal <code>u(T), h(T)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara (<code>c_v ≈ 0,718</code>, <code>c_p ≈ 1,005 kJ/kg·K</code>) dipanaskan dari <code>300 K</code> ke <code>500 K</code> (<code>ΔT = 200 K</code>): <strong><code>Δu = 143,6 kJ/kg</code></strong> dan <strong><code>Δh = 201,0 kJ/kg</code></strong>—berlaku untuk <em>semua</em> lintasan proses! Latihan: hitung <code>ΔU</code> dan <code>ΔH</code> untuk <code>2 kg</code> udara pada <code>ΔT = 100 K</code>. Jawaban: <code>143,6 kJ</code> dan <code>201,0 kJ</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus gas ideal; tidak berlaku untuk zat berubah fase.</p>
<h4>Keterkaitan</h4><p>Fondasi hukum pertama seluruh proses Bab 4–8.</p>
<h4>Kesalahan umum</h4><p>Hanya berani memakai <code>Δu = c_v ΔT</code> pada proses volume konstan.</p>
</details>
<details>
<summary><h3>B. Hubungan Mayer (<code>c_p − c_v = R</code>) dan Rasio <code>k = c_p / c_v</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan <code>c_p</code> dan <code>c_v</code> secara langsung dari nilai <code>R</code> dan rasio kalor jenis <code>k</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan <code>c_p</code> dan <code>c_v</code> secara langsung dari nilai <code>R</code> dan rasio kalor jenis <code>k</code>.</p>
<h4>Poin bahasan</h4><p>Karena <code>h = u + Pv = u + RT</code>, menurunkan kedua sisi terhadap <code>T</code> langsung menghasilkan <strong>hubungan Mayer: <code>c_p − c_v = R</code></strong>. Bersama definisi <strong><code>k = c_p / c_v</code></strong>, keduanya saling mengunci secara aljabar.</p>
<h4>Definisi &amp; notasi</h4><p><code>c_v = R / (k − 1)</code>; <code>c_p = k R / (k − 1)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan nilai baku <code>k</code> pada <code>300 K</code> (udara <code>1,40</code>, helium/argon <code>1,667</code>, <code>CO_2</code> <code>1,289</code>). 2. Hitung <code>c_v</code> dan <code>c_p</code> langsung dari <code>R</code> dan <code>k</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk udara (<code>R = 0,287</code>, <code>k = 1,40</code>): <strong><code>c_v = 0,287 / 0,40 = 0,7175 kJ/kg·K</code></strong>, <strong><code>c_p = 1,4 × 0,7175 = 1,0045 kJ/kg·K</code></strong>. Latihan: hitung <code>c_v</code> dan <code>c_p</code> untuk argon (<code>R = 0,2081</code>, <code>k = 5/3 = 1,667</code>). Jawaban: <code>c_v = 0,312</code>, <code>c_p = 0,520 kJ/kg·K</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada basis massa maupun molar (<code>c̄_p − c̄_v = R_u</code>).</p>
<h4>Keterkaitan</h4><p>Menentukan nilai eksponen isentropik <code>k</code> pada Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>k = 1,40</code> untuk semua gas termasuk helium (<code>1,67</code>) dan metana (<code>1,30</code>).</p>
</details>
<details>
<summary><h3>C. Gas Monoatomik vs Diatomik vs Poliatomik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghubungkan derajat kebebasan gerak molekul (translasi, rotasi, vibrasi) dengan besar nilai <code>c̄_v</code> dan <code>k</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan derajat kebebasan gerak molekul (translasi, rotasi, vibrasi) dengan besar nilai <code>c̄_v</code> dan <code>k</code>.</p>
<h4>Poin bahasan</h4><p>Molekul <strong>monoatomik</strong> (<code>He, Ar</code>) hanya punya <code>3</code> derajat kebebasan translasi (<code>c̄_v = 3/2 R_u</code>, <strong><code>k = 5/3 ≈ 1,67</code></strong>). Molekul <strong>diatomik</strong> (<code>N_2, O_2</code>, udara) pada suhu ruang menambah <code>2</code> rotasi (<code>c̄_v = 5/2 R_u</code>, <strong><code>k = 7/5 = 1,40</code></strong>). Molekul <strong>poliatomik</strong> (<code>CO_2, CH_4</code>) punya nilai <code>k</code> lebih rendah (<code>~1,2–1,33</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Teorema ekipartisi klasik: <code>c̄_v = (f / 2) R_u</code>; <code>k = (f + 2) / f</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi jumlah atom per molekul gas. 2. Gunakan <code>f = 3</code> (monoatomik) atau <code>f = 5</code> (diatomik suhu sedang) untuk estimasi cepat <code>c_v</code> dan <code>k</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk helium (<code>f = 3</code>): <code>c̄_v = 1,5 × 8,3145 = 12,47 kJ/kmol·K</code> (<code>k = 1,667</code>). Untuk <code>N_2</code> (<code>f = 5</code>): <code>c̄_v = 2,5 × 8,3145 = 20,79 kJ/kmol·K</code> (<code>k = 1,40</code>). Latihan: pada suhu sangat tinggi (<code>&gt; 1000 K</code>), mode vibrasi gas diatomik aktif—apakah <code>k</code> naik atau turun? Jawaban: <strong>turun</strong> mendekati <code>~1,29</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar kualitatif tanpa termodinamika statistik penuh.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa <code>c_p</code> udara turun perlahan ke <code>k ≈ 1,33</code> di dalam ruang bakar mesin.</p>
<h4>Kesalahan umum</h4><p>Mengharapkan nilai <code>k</code> udara tetap <code>1,40</code> pada suhu gas buang <code>1500 K</code>.</p>
</details>
<details>
<summary><h3>D. Variasi <code>c_p(T)</code> Polinomial pada Suhu Tinggi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan korelasi polinomial NASA/Cengel ketika suhu berubah jauh (<code>ΔT &gt; 300 K</code>) seperti di turbin gas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan korelasi polinomial NASA/Cengel ketika suhu berubah jauh (<code>ΔT &gt; 300 K</code>) seperti di turbin gas.</p>
<h4>Poin bahasan</h4><p>Pada gas diatomik dan poliatomik, <strong><code>c_p(T)</code> meningkat terhadap suhu</strong> akibat aktifnya mode vibrasi. Mengasumsikan <code>c_p</code> konstan (<code>300 K</code>) pada rentang <code>300 → 1500 K</code> menimbulkan galat energi <strong><code>~8–15%</code></strong>!</p>
<h4>Definisi &amp; notasi</h4><p><code>c̄_p(T) = a + b T + c T² + d T³</code> (<code>T</code> dalam kelvin) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan rentang suhu <code>T_1</code> dan <code>T_2</code>. 2. Bila <code>ΔT</code> besar, evaluasi <code>c_p</code> pada <code>T_avg</code> (metode <em>cold-air</em> vs <em>hot-air</em>) atau integrasikan polinomial/tabel <code>h(T)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara pada <code>300 K</code> memiliki <code>c_p = 1,005</code>, namun pada <code>1000 K</code> naik ke <strong><code>1,142 kJ/kg·K</code></strong> (<code>+13,6%</code>!), dan <code>k</code> turun dari <code>1,40</code> ke <strong><code>1,336</code></strong>. Latihan: berapa <code>c_p,avg</code> kasar antara <code>300 K</code> dan <code>1000 K</code> (<code>T_avg = 650 K</code>)? Jawaban: <code>~1,063 kJ/kg·K</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus gas ideal pada suhu sedang–tinggi; tidak membahas disosiasi kimia (<code>&gt; 2500 K</code>).</p>
<h4>Keterkaitan</h4><p>Menyiapkan analisis ketelitian siklus daya Bab 14.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>c_p = 1,005</code> untuk menghitung panas ruang bakar turbin gas pada <code>1400 K</code>.</p>
</details>
<details>
<summary><h3>E. Tiga Pilihan Metode Evaluasi <code>Δu</code> dan <code>Δh</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih metode paling sesuai antara <em>constant specific heat</em>, <em>average specific heat</em>, dan tabel <code>u(T), h(T)</code> eksak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih metode paling sesuai antara <em>constant specific heat</em>, <em>average specific heat</em>, dan tabel <code>u(T), h(T)</code> eksak.</p>
<h4>Poin bahasan</h4><p>Ada tiga tingkat akurasi: (1) <strong>paling cepat</strong> (<code>c_p</code> tetap pada <code>300 K</code>, <em>cold-air standard</em>); (2) <strong>cukup akurat</strong> (<code>c_avg</code> pada suhu rata-rata); dan (3) <strong>paling akurat</strong> (tabel udara <code>u(T), h(T)</code> atau integrasi polinomial di Python).</p>
<h4>Definisi &amp; notasi</h4><p>Selisih hasil antara metode (2) dan (3) umumnya di bawah <strong><code>0,5–1%</code></strong> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk sketsa awal / <code>ΔT &lt; 150 K</code> → metode (1). 2. Untuk desain tangan <code>ΔT</code> besar → metode (2). 3. Untuk audit profesional/Python → metode (3).</p>
<h4>Contoh &amp; latihan</h4><p>Memanaskan udara <code>300 K → 800 K</code>: metode (1) memberi <code>Δh = 502,5 kJ/kg</code>; tabel eksak memberi <strong><code>Δh = 523,9 kJ/kg</code></strong> (galat <code>4,1%</code>); metode (2) (<code>c_avg</code> di <code>550 K ≈ 1,040</code>) memberi <code>520,0 kJ/kg</code> (galat <code>&lt; 0,8%</code>!). Latihan: metode mana dipakai untuk studi banding awal mesin? Jawaban: <em>cold-air standard</em> (1).</p>
<h4>Batas Cakupan</h4><p>Panduan kepraktisan hitung teknik.</p>
<h4>Keterkaitan</h4><p>Berlaku pada seluruh Bab 4–14.</p>
<h4>Kesalahan umum</h4><p>Menggunakan metode (1) pada rentang suhu lebar lalu mengklaim ketelitian <code>0,1%</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Konsep Umum Proses Politropik (P v^n = konstan)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan satu keluarga persamaan <code>P v^n = konstan</code> yang menyatukan seluruh proses gas ideal klasik.</p>
<details>
<summary><h3>A. Eksponen Politropik <code>n</code> dan Lima Proses Khusus</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali lima nilai istimewa <code>n</code> yang mewakili isobarik, isotermal, isentropik, isokorik, dan politropik umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali lima nilai istimewa <code>n</code> yang mewakili isobarik, isotermal, isentropik, isokorik, dan politropik umum.</p>
<h4>Poin bahasan</h4><p>Persamaan <strong><code>P v^n = C</code></strong> memetakan seluruh proses gas ideal kuasi-statik: <strong><code>n = 0</code></strong> (isobarik), <strong><code>n = 1</code></strong> (isotermal), <strong><code>n = k</code></strong> (isentropik), <strong><code>n = ∞</code></strong> (isokorik), dan <strong><code>1 &lt; n &lt; k</code></strong> (kompresi berpendingin nyata).</p>
<h4>Definisi &amp; notasi</h4><p><code>P_1 v_1^n = P_2 v_2^n</code> (berlaku dengan <code>V</code> total bila massa tetap) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi proses dari soal (kalimat &#x27;tekanan tetap&#x27;, &#x27;adiabatik reversibel&#x27;, atau nilai <code>n</code> tertentu). 2. Pilih rumus hubungan <code>T–P–v</code> yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Udara (<code>k = 1,40</code>) dikompresi dalam kompresor berjaket air pendingin umumnya mengikuti <strong><code>n ≈ 1,25–1,35</code></strong> (lebih kecil dari <code>k = 1,40</code> namun lebih besar dari isotermal <code>n = 1</code>). Latihan: proses apa yang diwakili <code>n = 0</code>? Jawaban: tekanan konstan (<strong>isobarik</strong>).</p>
<h4>Batas Cakupan</h4><p>Basis matematis seluruh Bab 4–8.</p>
<h4>Keterkaitan</h4><p>Menyatukan lima proses berbeda dalam satu kerangka.</p>
<h4>Kesalahan umum</h4><p>Mengira eksponen <code>n</code> selalu harus lebih besar dari <code>1</code> (padahal <code>n = 0</code> atau negatif pun sah secara matematis).</p>
</details>
<details>
<summary><h3>B. Hubungan <code>T–P–v</code> untuk Proses Politropik Gas Ideal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengonversi rasio tekanan, volume, dan suhu antar-titik <code>1</code> dan <code>2</code> dengan lancar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi rasio tekanan, volume, dan suhu antar-titik <code>1</code> dan <code>2</code> dengan lancar.</p>
<h4>Poin bahasan</h4><p>Dengan menggabungkan <code>P v^n = C</code> dan <code>P v = R T</code>, diperoleh tiga pasangan hubungan universal yang menjadi tulang punggung seluruh analisis siklus daya.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_2 / T_1 = (P_2 / P_1)^[(n−1)/n] = (v_1 / v_2)^(n−1)</code> dan <code>P_2 / P_1 = (v_1 / v_2)^n</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>T</code> dalam <strong>kelvin</strong> dan <code>P</code> absolut. 2. Identifikasi rasio yang diketahui (<code>v_1/v_2</code> = rasio kompresi <code>r</code>, atau <code>P_2/P_1</code> = rasio tekan <code>r_p</code>). 3. Evaluasi variabel akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>T_1 = 300 K</code> dimampatkan dengan rasio volume <code>r = 8</code> pada <code>n = 1,3</code>: <code>P_2 / P_1 = 8^1,3 = 14,93</code>, dan <strong><code>T_2 = 300 × 8^0,3 = 560 K</code></strong> (<code>287 °C</code>). Latihan: hitung <code>T_2</code> bila <code>n = 1,4</code> (isentropik). Jawaban: <strong><code>689 K</code></strong> (<code>416 °C</code>).</p>
<h4>Batas Cakupan</h4><p>Khusus gas ideal dengan <code>n</code> konstan sepanjang proses.</p>
<h4>Keterkaitan</h4><p>Dipakai langsung di Bab 8 (politropik) dan Bab 14 (mesin Otto/Brayton).</p>
<h4>Kesalahan umum</h4><p>Memakai <code>(v_2 / v_1)^(n−1)</code> (terbalik!) sehingga suhu gas turun saat dimampatkan.</p>
</details>
<details>
<summary><h3>C. Kurva Kemiringan <code>P–v</code> untuk Berbagai Nilai <code>n</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memvisualisasikan mengapa garis isentropik (<code>n = k</code>) selalu lebih curam daripada garis isotermal (<code>n = 1</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvisualisasikan mengapa garis isentropik (<code>n = k</code>) selalu lebih curam daripada garis isotermal (<code>n = 1</code>).</p>
<h4>Poin bahasan</h4><p>Turunan kurva pada diagram <code>P–v</code> adalah <strong><code>dP/dv = −n (P / v)</code></strong>. Artinya, makin besar nilai <code>n</code>, makin <strong>curam</strong> kurva proses melewati titik awal <code>(P_1, v_1)</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan kecuraman saat ekspansi dari titik sama: isobarik (<code>0</code>) → isotermal (<code>1</code>) → politropik (<code>1,3</code>) → isentropik (<code>1,4</code>) → isokorik (<code>∞</code>) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot titik awal <code>1</code> pada <code>P–v</code>. 2. Gambar kurva sesuai kecuraman relatif nilai <code>n</code>. 3. Bandingkan luas di bawah kurva untuk menilai kerja batas terbesar!</p>
<h4>Contoh &amp; latihan</h4><p>Pada <strong>ekspansi</strong> dari <code>V_1</code> ke <code>2 V_1</code>, kurva isotermal (<code>n = 1</code>) berada <em>di atas</em> isentropik (<code>n = 1,4</code>) sehingga menghasilkan <strong>kerja lebih besar</strong>. Sebaliknya, pada <strong>kompresi</strong>, kurva isotermal berada <em>di bawah</em> isentropik sehingga membutuhkan <strong>kerja paling kecil</strong>! Latihan: proses mana memberi kerja ekspansi <em>terbesar</em> (selain isobarik)? Jawaban: isotermal (<code>n = 1</code>).</p>
<h4>Batas Cakupan</h4><p>Intuisi geometris paling bernilai pada diagram <code>P–v</code>.</p>
<h4>Keterkaitan</h4><p>Menjelaskan manfaat <em>intercooling</em> kompresor Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menggambar kurva kompresi isentropik lebih landai daripada kurva isotermal.</p>
</details>
<details>
<summary><h3>D. Menentukan Nilai Eksponen <code>n</code> dari Data Eksperimen</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung eksponen politropik nyata dari dua pasang pengukuran <code>(P_1, V_1)</code> dan <code>(P_2, V_2)</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung eksponen politropik nyata dari dua pasang pengukuran <code>(P_1, V_1)</code> dan <code>(P_2, V_2)</code>.</p>
<h4>Poin bahasan</h4><p>Dengan melogaritmakan <code>P_1 V_1^n = P_2 V_2^n</code>, nilai <code>n</code> langsung keluar dari rasio logaritma tekanan terhadap volume. Teknik ini dipakai langsung pada uji kompresor dan indikator mesin.</p>
<h4>Definisi &amp; notasi</h4><p><code>n = ln(P_2 / P_1) / ln(V_1 / V_2)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil data bersih <code>(P_1, V_1)</code> dan <code>(P_2, V_2)</code> dari sensor. 2. Hitung <code>ln(P_2/P_1)</code> dan <code>ln(V_1/V_2)</code>. 3. Bagi keduanya untuk memperoleh <code>n</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor menekan udara dari <code>(100 kPa, 0,10 m³)</code> ke <code>(600 kPa, 0,025 m³)</code>: <strong><code>n = ln(6) / ln(4) = 1,792 / 1,386 = 1,292</code></strong> (berpendingin efektif karena <code>&lt; 1,40</code>). Latihan: hitung <code>n</code> bila <code>(P_2 = 800 kPa, V_2 = 0,02 m³)</code>. Jawaban: <code>ln(8)/ln(5) = 1,292</code>.</p>
<h4>Batas Cakupan</h4><p>Alternatif akurat: regresi linear <code>ln P</code> terhadap <code>ln V</code> dari banyak titik data.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori politropik dengan pengujian laboratorium.</p>
<h4>Kesalahan umum</h4><p>Salah membalik <code>ln(V_2 / V_1)</code> sehingga menghasilkan eksponen <code>n</code> bernilai negatif.</p>
</details>
<details>
<summary><h3>E. Makna Perpindahan Kalor Saat <code>n</code> Berada Antara <code>1</code> dan <code>k</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan apakah kalor <em>masuk</em> atau <em>keluar</em> selama kompresi maupun ekspansi politropik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah kalor <em>masuk</em> atau <em>keluar</em> selama kompresi maupun ekspansi politropik.</p>
<h4>Poin bahasan</h4><p>Pada <strong>kompresi</strong> gas ideal: jika <code>1 &lt; n &lt; k</code>, kalor <strong>keluar</strong> (didinginkan agar kerja lebih hemat). Jika <code>n &gt; k</code>, kalor justru <strong>masuk</strong> dari luar sehingga suhu melampaui adiabatik!</p>
<h4>Definisi &amp; notasi</h4><p>Tanda kalor: <code>q = c_v [(k − n)/(1 − n)] (T_2 − T_1)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek posisi <code>n</code> terhadap <code>1</code> dan <code>k</code>. 2. Evaluasi tanda pecahan <code>(k − n)/(1 − n)</code> bersama tanda <code>ΔT</code>. 3. Verifikasi secara fisik.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresi udara (<code>k = 1,4</code>) dari <code>300 K</code> ke <code>500 K</code> (<code>ΔT = +200 K</code>) dengan <code>n = 1,3</code>: <code>q = 0,718 × [(1,4 − 1,3)/(1 − 1,3)] × 200 = −47,9 kJ/kg</code> (<strong>kalor keluar</strong> <code>47,9 kJ/kg</code>). Latihan: cek <code>q</code> saat <code>n = k = 1,4</code>. Jawaban: tepat <strong><code>0 kJ/kg</code></strong> (adiabatik!).</p>
<h4>Batas Cakupan</h4><p>Menyatukan hukum pertama dan kurva <code>P–v</code> politropik.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 8 secara analitik.</p>
<h4>Kesalahan umum</h4><p>Mengira semua proses kompresi politropik bersifat adiabatik tanpa perpindahan kalor.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Proses Isokorik (Volume Konstan, n = ∞)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis pemanasan dan pendinginan gas ideal di dalam tangki kaku atau ruang bakar pada volume tetap.</p>
<details>
<summary><h3>A. Kerja Batas, Kalor, dan Perubahan Energi Dalam</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung seluruh besaran energi pada tangki kaku berisi gas ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung seluruh besaran energi pada tangki kaku berisi gas ideal.</p>
<h4>Poin bahasan</h4><p>Pada volume konstan (<code>V_2 = V_1</code>), <strong>kerja batas bernilai nol (<code>W_b = 0</code>)</strong>. Seluruh kalor yang masuk langsung menaikkan energi dalam gas sebesar <strong><code>Q = m c_v (T_2 − T_1)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_2 / P_1 = T_2 / T_1</code>; <code>W_b = 0</code>; <code>Q = ΔU = m c_v (T_2 − T_1)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cari <code>T_2</code> dari rasio tekanan <code>P_2/P_1</code>. 2. Hitung massa <code>m = P_1 V / (R T_1)</code> bila belum diketahui. 3. Evaluasi <code>Q = m c_v (T_2 − T_1)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Tangki kaku <code>V = 1 m³</code> berisi udara <code>100 kPa, 300 K</code> (<code>m = 1,161 kg</code>) dipanaskan hingga <code>P_2 = 250 kPa</code>: <code>T_2 = 750 K</code>, maka <strong><code>Q = 1,161 × 0,718 × 450 = 375 kJ</code></strong>. Latihan: hitung <code>Q</code> bila dipanaskan hanya ke <code>200 kPa</code> (<code>600 K</code>). Jawaban: <code>250 kJ</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem tertutup kaku; tidak berlaku pada <em>nozzle</em> atau aliran terbuka.</p>
<h4>Keterkaitan</h4><p>Dasar proses pembakaran pada siklus Otto Bab 14/A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>c_p</code> alih-alih <code>c_v</code> untuk menghitung kalor pada tangki kaku.</p>
</details>
<details>
<summary><h3>B. Perubahan Entropi Proses Isokorik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung <code>Δs</code> gas ideal saat suhu dan tekanan naik pada volume tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <code>Δs</code> gas ideal saat suhu dan tekanan naik pada volume tetap.</p>
<h4>Poin bahasan</h4><p>Pada <code>v_2 = v_1</code>, suku <code>R ln(v_2/v_1)</code> bernilai nol sehingga perubahan entropi gas ideal hanya bergantung pada <strong><code>c_v ln(T_2 / T_1)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δs = c_v ln(T_2 / T_1) = c_v ln(P_2 / P_1)</code> (untuk <code>c_v</code> konstan) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>T</code> dalam kelvin. 2. Evaluasi <code>ln(T_2 / T_1)</code>. 3. Kalikan dengan <code>c_v</code> (dan massa <code>m</code> untuk <code>ΔS</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh tangki <code>300 → 750 K</code> (<code>c_v = 0,718</code>): <strong><code>Δs = 0,718 × ln(2,5) = 0,658 kJ/kg·K</code></strong> (<code>ΔS = 0,764 kJ/K</code>). Latihan: apakah garis isokorik lebih curam daripada garis isobarik pada diagram <code>T–s</code>? Jawaban: <strong>ya</strong>, karena <code>c_v &lt; c_p</code> (<code>dT/ds = T/c_v &gt; T/c_p</code>).</p>
<h4>Batas Cakupan</h4><p>Penerapan persamaan <code>T ds</code> untuk <code>dv = 0</code>.</p>
<h4>Keterkaitan</h4><p>Kontras visual terhadap isobarik Bab 5 pada diagram <code>T–s</code>.</p>
<h4>Kesalahan umum</h4><p>Memasukkan <code>Δs = c_p ln(T_2/T_1)</code> untuk proses volume tetap.</p>
</details>
<details>
<summary><h3>C. Aplikasi pada Tangki Gas Bertekanan dan Keselamatan Api</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menaksir lonjakan tekanan berbahaya pada tabung gas (<code>O_2</code>, <code>N_2</code>, atau udara) saat terpapar panas kebakaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir lonjakan tekanan berbahaya pada tabung gas (<code>O_2</code>, <code>N_2</code>, atau udara) saat terpapar panas kebakaran.</p>
<h4>Poin bahasan</h4><p>Pada volume tetap, tekanan absolut naik sebanding dengan suhu absolut (<code>T</code> dalam K). Lonjakan suhu ekstrem dapat melampaui batas tekanan pecah (<em>burst pressure</em>) silinder tanpa adanya pengaman <em>rupture disc</em>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_2 = P_1 × (T_2 / T_1)</code> (asumsi gas tetap ideal) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tekanan awal tabung dan suhu ruang. 2. Masukkan suhu skenario kebakaran (misal <code>600 °C = 873 K</code>). 3. Verifikasi rating katup pelepas tekanan (<em>PRV</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Tabung nitrogen <code>15 MPa</code> pada <code>27 °C</code> (<code>300 K</code>) yang terpapar api hingga <code>627 °C</code> (<code>900 K</code>) melonjak tekanannya <strong><code>3×</code> lipat</strong> menjadi <strong><code>45 MPa</code></strong> (<code>450 bar</code>)! Latihan: berapa tekanan pada <code>327 °C</code> (<code>600 K</code>)? Jawaban: <code>30 MPa</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan keamanan dasar penyimpanan gas.</p>
<h4>Keterkaitan</h4><p>Penerapan hukum Gay-Lussac (<code>n = ∞</code>).</p>
<h4>Kesalahan umum</h4><p>Menaksir lonjakan <code>P</code> memakai <code>°C</code> sehingga salah memprediksi kenaikan <code>23×</code>.</p>
</details>
<details>
<summary><h3>D. Proses Pemasukan Kalor Siklus Otto Ideal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kenaikan suhu dan tekanan puncak saat campuran udara–bahan bakar terbakar cepat pada TMA (<em>TDC</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kenaikan suhu dan tekanan puncak saat campuran udara–bahan bakar terbakar cepat pada TMA (<em>TDC</em>).</p>
<h4>Poin bahasan</h4><p>Pada model siklus Otto ideal, pembakaran diasumsikan terjadi seketika pada volume tetap (<code>V_3 = V_2</code>). Semua kalor bakar <code>q_in</code> menaikkan <code>T_3</code> dan <code>P_3</code> secara tajam.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_3 = T_2 + q_in / c_v</code>; <code>P_3 = P_2 (T_3 / T_2)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai dari suhu akhir kompresi <code>T_2</code>. 2. Tambahkan <code>q_in / c_v</code>. 3. Hitung tekanan puncak <code>P_3</code> untuk analisis kekuatan mekanis silinder.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>T_2 = 600 K</code>, <code>P_2 = 1,8 MPa</code>, dan <code>q_in = 1000 kJ/kg</code> (<code>c_v = 0,718</code>): <code>T_3 = 600 + 1393 = 1993 K</code>, dan <strong><code>P_3 = 1,8 × (1993/600) = 5,98 MPa</code></strong> (<code>~60 bar</code>). Latihan: hitung <code>T_3</code> jika <code>q_in = 718 kJ/kg</code>. Jawaban: <code>1600 K</code>.</p>
<h4>Batas Cakupan</h4><p>Model udara standar dingin; pembakaran kimia penuh ada di Buku 69–71.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan siklus udara standar Bab 14/A.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>c_p</code> untuk menghitung kenaikan suhu <code>T_3</code> pada proses ruang bakar isokorik.</p>
</details>
<details>
<summary><h3>E. Perbedaan <code>ΔU</code> dan <code>ΔH</code> pada Pemanasan Isokorik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bahwa meski <code>Q = ΔU</code>, besaran <code>ΔH = m c_p ΔT</code> tetap berubah tidak nol pada tangki kaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa meski <code>Q = ΔU</code>, besaran <code>ΔH = m c_p ΔT</code> tetap berubah tidak nol pada tangki kaku.</p>
<h4>Poin bahasan</h4><p>Karena tekanan ikut naik saat dipanaskan (<code>ΔP &gt; 0</code>), suku <code>V ΔP</code> tidak nol sehingga <strong><code>ΔH = ΔU + V ΔP = k · ΔU</code></strong> selalu lebih besar <code>k</code> kali lipat daripada <code>ΔU</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΔH / ΔU = c_p / c_v = k</code> (selalu berlaku bagi gas ideal!) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>ΔU = Q = m c_v ΔT</code>. 2. Kalikan <code>ΔU</code> dengan <code>k</code> untuk memperoleh <code>ΔH</code>. 3. Verifikasi selisihnya tepat sama dengan <code>m R ΔT = V ΔP</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk udara (<code>k = 1,4</code>) yang dipanaskan dengan <code>Q = ΔU = 375 kJ</code> di tangki kaku, perubahan entalpinya adalah <strong><code>ΔH = 1,4 × 375 = 525 kJ</code></strong> (selisih <code>150 kJ</code> tepat sama dengan <code>V ΔP = 1 × 150 = 150 kJ</code>!). Latihan: cek <code>ΔH / ΔU</code> untuk helium. Jawaban: <code>1,667</code>.</p>
<h4>Batas Cakupan</h4><p>Memperjelas makna aljabar sifat <code>h</code> dibanding kalor <code>Q</code>.</p>
<h4>Keterkaitan</h4><p>Penutup proses isokorik menuju isobarik Bab 5.</p>
<h4>Kesalahan umum</h4><p>Mengira <code>ΔH = 0</code> atau <code>ΔH = ΔU</code> pada tangki kaku.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Proses Isobarik (Tekanan Konstan, n = 0)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis pemanasan dan pendinginan gas ideal pada tekanan tetap di silinder bebas maupun ruang bakar turbin gas.</p>
<details>
<summary><h3>A. Kerja Batas, Kalor, dan Hubungannya dengan Entalpi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kalor <code>Q</code> dan kerja ekspansi <code>W_b</code> pada gas ideal yang memuai bebas pada tekanan tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kalor <code>Q</code> dan kerja ekspansi <code>W_b</code> pada gas ideal yang memuai bebas pada tekanan tetap.</p>
<h4>Poin bahasan</h4><p>Pada <code>P = konstan</code>, sebagian kalor menaikkan <code>U</code> (<code>1/k</code> bagian) dan sisanya keluar menjadi kerja ekspansi <strong><code>W_b = P ΔV = m R ΔT</code></strong> (<code>(k−1)/k</code> bagian). Total kalor tepat sama dengan <strong><code>Q = m c_p ΔT</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q = ΔH = m c_p (T_2 − T_1)</code>; <code>W_b = m R (T_2 − T_1) = P(V_2 − V_1)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cari <code>T_2</code> dari rasio volume <code>V_2 / V_1</code>. 2. Hitung <code>Q = m c_p ΔT</code>. 3. Hitung <code>W_b = m R ΔT</code> dan verifikasi <code>Q − W_b = ΔU</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>1 kg</code> (<code>k = 1,4</code>, <code>c_p = 1,005</code>) dipanaskan isobarik dari <code>300 K</code> ke <code>600 K</code>: <strong><code>Q = 301,5 kJ</code></strong>, kerja ekspansi <strong><code>W_b = 0,287 × 300 = 86,1 kJ</code></strong> (<code>28,6%</code>!), dan <code>ΔU = 215,4 kJ</code> (<code>71,4%</code>). Latihan: berapa porsi kerja <code>W_b / Q</code> untuk gas monoatomik helium (<code>k = 1,667</code>)? Jawaban: <strong><code>40%</code></strong> (<code>(k−1)/k = 0,40</code>).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada silinder–piston bebas gesekan maupun <em>heat exchanger</em> ideal.</p>
<h4>Keterkaitan</h4><p>Dasar proses ruang bakar siklus Brayton dan Diesel.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>c_v</code> saat menghitung kalor pada proses tekanan konstan.</p>
</details>
<details>
<summary><h3>B. Hukum Charles (<code>V_1 / T_1 = V_2 / T_2</code>) dan Ekspansi Termal Gas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menaksir perubahan volume balon atau gas buang cerobong saat dipanaskan pada tekanan atmosfer tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir perubahan volume balon atau gas buang cerobong saat dipanaskan pada tekanan atmosfer tetap.</p>
<h4>Poin bahasan</h4><p>Pada tekanan tetap, volume gas ideal berbanding lurus dengan suhu absolut <code>T (K)</code>. Menggandakan suhu absolut tepat menggandakan volume gas!</p>
<h4>Definisi &amp; notasi</h4><p><code>V_2 / V_1 = T_2 / T_1</code> (<code>T</code> dalam kelvin) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ubah <code>T_1</code> dan <code>T_2</code> ke kelvin. 2. Evaluasi rasio <code>T_2 / T_1</code>. 3. Kalikan dengan <code>V_1</code> untuk memperoleh <code>V_2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara masuk ruang bakar pada <code>300 K</code> (<code>V = 1 m³</code>) dan keluar cerobong pada <code>900 K</code> di tekanan atmosfer tetap: volumenya membengkak <strong><code>3×</code> lipat menjadi <code>3 m³</code></strong>! Latihan: berapa suhu agar volume balon <code>27 °C</code> (<code>300 K</code>) menyusut menjadi <code>80%</code>? Jawaban: <code>240 K</code> (<code>−33 °C</code>).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada sistem tertutup maupun aliran kontinu bertekanan tetap.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa pipa gas buang panas jauh lebih lebar dari pipa udara masuk.</p>
<h4>Kesalahan umum</h4><p>Menerapkan hukum Charles memakai <code>°C</code>.</p>
</details>
<details>
<summary><h3>C. Perubahan Entropi Proses Isobarik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung <code>Δs</code> gas ideal pada tekanan konstan dan membandingkannya dengan proses isokorik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <code>Δs</code> gas ideal pada tekanan konstan dan membandingkannya dengan proses isokorik.</p>
<h4>Poin bahasan</h4><p>Karena <code>dP = 0</code>, suku <code>−R ln(P_2/P_1)</code> hilang sehingga <strong><code>Δs = c_p ln(T_2 / T_1)</code></strong>. Karena <code>c_p &gt; c_v</code>, untuk <code>ΔT</code> sama, kenaikan entropi isobarik lebih <strong>besar</strong> dibanding isokorik.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δs = c_p ln(T_2 / T_1) = c_p ln(v_2 / v_1)</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi <code>ln(T_2 / T_1)</code> dengan <code>T</code> kelvin. 2. Kalikan dengan <code>c_p</code>. 3. Periksa kemiringan kurva di <code>T–s</code> (<code>T/c_p &lt; T/c_v</code>, lebih landai!).</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>300 → 600 K</code> isobarik: <strong><code>Δs = 1,005 × ln(2) = 0,697 kJ/kg·K</code></strong> (dibanding isokorik <code>0,718 × ln(2) = 0,498 kJ/kg·K</code>). Latihan: hitung <code>Δs</code> jika <code>T</code> turun dari <code>600 K</code> ke <code>300 K</code>. Jawaban: <code>−0,697 kJ/kg·K</code>.</p>
<h4>Batas Cakupan</h4><p>Penerapan langsung persamaan <code>T ds</code> untuk <code>dP = 0</code>.</p>
<h4>Keterkaitan</h4><p>Penting untuk membedakan kurva <code>P</code> dan <code>v</code> pada diagram <code>T–s</code>.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis isobarik lebih curam daripada isokorik di diagram <code>T–s</code>.</p>
</details>
<details>
<summary><h3>D. Pemanasan Isobarik pada Ruang Bakar Turbin Gas (Aliran Terbuka)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung laju kebutuhan bahan bakar ruang bakar pada tekanan konstan tanpa kerja poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju kebutuhan bahan bakar ruang bakar pada tekanan konstan tanpa kerja poros.</p>
<h4>Poin bahasan</h4><p>Pada volume kendali ruang bakar turbin gas (<em>flow device</em>, <code>P_out ≈ P_in</code>), kalor masuk seimbang langsung dengan perubahan entalpi <strong><code>Q̇_in = ṁ c_p (T_3 − T_2)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ṁ_f · LHV = ṁ_air c_p (T_3 − T_2)</code> (pendekatan udara standar) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung beban panas <code>Q̇_in = ṁ_air c_p ΔT</code>. 2. Bagi dengan nilai kalor bawah bahan bakar (<code>LHV</code>, misal <code>43.000 kJ/kg</code> jet fuel). 3. Peroleh laju konsumsi bahan bakar <code>ṁ_f</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin gas mengalirkan <code>ṁ = 20 kg/s</code> udara, dipanaskan isobarik dari <code>600 K</code> ke <code>1300 K</code> (<code>c_p,avg = 1,12 kJ/kg·K</code>): <code>Q̇_in = 20 × 1,12 × 700 = 15,68 MW</code>. Dengan <code>LHV = 43 MJ/kg</code>, butuh bahan bakar <strong><code>ṁ_f = 0,365 kg/s</code></strong>. Latihan: hitung rasio <em>air-to-fuel</em> (<code>AFR</code>). Jawaban: <code>54,8 : 1</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan udara standar; reaksi pembakaran rinci di Buku 69–71.</p>
<h4>Keterkaitan</h4><p>Menyiapkan analisis siklus Brayton Bab 14/B.</p>
<h4>Kesalahan umum</h4><p>Memasukkan <code>W_b = m R ΔT</code> ke persamaan ruang bakar aliran terbuka (kerja alir sudah terkandung di <code>Δh</code>).</p>
</details>
<details>
<summary><h3>E. Perbandingan Rasio Kerja <code>W_b / Q</code> Lintas Jenis Gas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memperlihatkan mengapa helium atau argon menghasilkan porsi kerja ekspansi isobarik lebih besar dari udara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperlihatkan mengapa helium atau argon menghasilkan porsi kerja ekspansi isobarik lebih besar dari udara.</p>
<h4>Poin bahasan</h4><p>Fraksi kalor yang berubah menjadi kerja ekspansi isobarik adalah <strong><code>W_b / Q = R / c_p = (k − 1) / k</code></strong>. Gas monoatomik (<code>k = 1,67</code>) mengubah <code>40%</code> kalor jadi kerja, sedangkan gas poliatomik (<code>k = 1,28</code>) hanya <code>22%</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>W_b / Q = (k − 1) / k</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>k</code> gas kerja. 2. Evaluasi <code>(k − 1)/k</code>. 3. Bandingkan porsi <code>ΔU / Q = 1 / k</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada udara (<code>k = 1,40</code>), <code>W_b / Q = 0,286</code> (<code>28,6%</code>). Pada <code>CO_2</code> (<code>k = 1,29</code>), <code>W_b / Q = 0,225</code> (<code>22,5%</code>). Latihan: gas mana yang membuang paling banyak kalor menjadi energi dalam <code>ΔU</code>? Jawaban: gas poliatomik (<code>CO_2</code>, <code>77,5%</code>).</p>
<h4>Batas Cakupan</h4><p>Menutup proses isobarik menuju isotermal Bab 6.</p>
<h4>Keterkaitan</h4><p>Menghubungkan struktur molekul Bab 2/C ke kinerja mekanis.</p>
<h4>Kesalahan umum</h4><p>Mengira semua gas ideal menghasilkan porsi kerja ekspansi isobarik yang sama.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Proses Isotermal (Suhu Konstan, n = 1)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis kompresi dan ekspansi suhu tetap (<code>P v = konstan</code>) di mana seluruh kerja tepat diimbangi oleh perpindahan kalor.</p>
<details>
<summary><h3>A. Hukum Boyle (<code>P_1 V_1 = P_2 V_2</code>) dan Kerja Batas Logaritmik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kerja ekspansi atau kompresi gas ideal ketika suhu dijaga konstan selama proses berlangsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kerja ekspansi atau kompresi gas ideal ketika suhu dijaga konstan selama proses berlangsung.</p>
<h4>Poin bahasan</h4><p>Karena <code>T = konstan</code>, maka <strong><code>ΔU = 0</code> dan <code>ΔH = 0</code></strong>! Akibatnya, seluruh kerja batas yang dilakukan gas tepat sama dengan kalor yang diserap dari tandon panas: <strong><code>Q = W_b</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>W_b = Q = P_1 V_1 ln(V_2 / V_1) = m R T ln(P_1 / P_2)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>T_2 = T_1</code> dan proses kuasi-statik. 2. Evaluasi <code>ln(V_2/V_1)</code> atau <code>ln(P_1/P_2)</code> (periksa tanda!). 3. Kalikan dengan <code>m R T</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>1 kg</code> pada <code>300 K</code> dimampatkan isotermal dari <code>100 kPa</code> ke <code>500 kPa</code>: <strong><code>W_b = Q = 1 × 0,287 × 300 × ln(100/500) = −138,6 kJ</code></strong> (kerja <em>masuk</em> <code>138,6 kJ</code>, kalor <em>keluar</em> <code>138,6 kJ</code>). Latihan: hitung kerja bila ditekan ke <code>1000 kPa</code>. Jawaban: <code>−198,3 kJ</code>.</p>
<h4>Batas Cakupan</h4><p>Proses ideal lambat yang membutuhkan pendinginan terus-menerus.</p>
<h4>Keterkaitan</h4><p>Standar acuan efisiensi kompresor gas ideal (<strong>efisiensi isotermal</strong>).</p>
<h4>Kesalahan umum</h4><p>Lupa tanda negatif ketika memampatkan gas (<code>ln(P_1/P_2) &lt; 0</code>).</p>
</details>
<details>
<summary><h3>B. Perbandingan Kerja Kompresi Isotermal vs Isentropik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuktikan secara numerik mengapa kompresi isotermal adalah batas kerja <em>minimum</em> bagi kompresor gas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan secara numerik mengapa kompresi isotermal adalah batas kerja <em>minimum</em> bagi kompresor gas.</p>
<h4>Poin bahasan</h4><p>Menjaga gas tetap dingin sepanjang kompresi (<code>n = 1</code>) mencegah volume membengkak akibat kenaikan suhu sehingga memangkas kerja kompresor secara drastis dibanding adiabatik (<code>n = 1,4</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>w_iso = R T_1 ln(r_p)</code> vs <code>w_isen = [k/(k−1)] R T_1 (r_p^[(k−1)/k] − 1)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kedua kerja pada rasio tekanan <code>r_p = P_2 / P_1</code> yang sama. 2. Bandingkan persen penghematan kerja pada kompresi bertingkat (<em>intercooling</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>300 K</code> dikompresi dengan <code>r_p = 8</code>: isotermal butuh <strong><code>179,1 kJ/kg</code></strong>, sedangkan isentropik butuh <strong><code>244,6 kJ/kg</code></strong> (<code>+36,6%</code> lebih boros!). Latihan: berapa penghematan maksimum jika rasio tekan <code>r_p = 10</code>? Jawaban: <code>~41%</code> lebih hemat di isotermal (<code>198 vs 280 kJ/kg</code>).</p>
<h4>Batas Cakupan</h4><p>Motivasi utama kompresor multi-tahap berpendingin (<em>intercooler</em> Bab 13).</p>
<h4>Keterkaitan</h4><p>Membandingkan Bab 6 dan Bab 7 secara langsung.</p>
<h4>Kesalahan umum</h4><p>Mengira efisiensi isotermal sama dengan efisiensi isentropik pada kompresor pabrik.</p>
</details>
<details>
<summary><h3>C. Perubahan Entropi Proses Isotermal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung <code>Δs</code> gas ideal saat suhu konstan tetapi tekanan dan volume berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <code>Δs</code> gas ideal saat suhu konstan tetapi tekanan dan volume berubah.</p>
<h4>Poin bahasan</h4><p>Pada <code>T = konstan</code>, suku <code>c_p ln(T_2/T_1)</code> lenyap sehingga <strong><code>Δs = −R ln(P_2 / P_1) = R ln(V_2 / V_1)</code></strong>. Verifikasi cepat: <code>T Δs = m R T ln(V_2/V_1) = Q</code>!</p>
<h4>Definisi &amp; notasi</h4><p><code>Δs = −R ln(P_2 / P_1) = R ln(v_2 / v_1)</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek rasio <code>P_2 / P_1</code> (saat ditekan, <code>P_2 &gt; P_1</code> → <code>Δs &lt; 0</code>). 2. Kalikan <code>−R</code> dengan <code>ln(P_2/P_1)</code>. 3. Verifikasi <code>Q = m T Δs</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh kompresi <code>100 → 500 kPa</code> di <code>300 K</code>: <strong><code>Δs = −0,287 × ln(5) = −0,462 kJ/kg·K</code></strong>. Cek silang: <code>T Δs = 300(−0,462) = −138,6 kJ/kg = q</code>! Latihan: hitung <code>Δs</code> untuk ekspansi <code>500 → 100 kPa</code>. Jawaban: <code>+0,462 kJ/kg·K</code>.</p>
<h4>Batas Cakupan</h4><p>Identik untuk sistem tertutup maupun aliran tunak isotermal.</p>
<h4>Keterkaitan</h4><p>Bukti langsung kesetaraan <code>q_rev = T Δs</code>.</p>
<h4>Kesalahan umum</h4><p>Mengira <code>Δs = 0</code> pada proses isotermal karena suhunya tidak berubah!</p>
</details>
<details>
<summary><h3>D. Mengapa Isotermal Sulit Dicapai di Mesin Berkecepatan Tinggi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan keterbatasan perpindahan panas yang membuat kompresor piston cepat lebih dekat ke adiabatik (<code>n ≈ 1,35</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan keterbatasan perpindahan panas yang membuat kompresor piston cepat lebih dekat ke adiabatik (<code>n ≈ 1,35</code>).</p>
<h4>Poin bahasan</h4><p>Sebuah kompresor yang berputar <code>1500 rpm</code> menyelesaikan langkah tekan dalam <strong><code>~20 milidetik</code></strong>! Dalam waktu sesingkat itu, panas hampir tidak sempat keluar melewati dinding silinder sehingga suhu gas tetap melonjak naik.</p>
<h4>Definisi &amp; notasi</h4><p>Pendekatan praktis mendekati isotermal: gunakan <strong>2–3 tahap kompresi</strong> dengan <em>intercooler</em> antar-tahap (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan waktu siklus tekan dengan konstanta waktu konduksi dinding. 2. Gunakan sirip pendingin luar dan <em>intercooler</em> untuk mendekati kurva isotermal.</p>
<h4>Contoh &amp; latihan</h4><p>Meski tak mungkin isotermal murni, membagi kompresi <code>r_p = 9</code> menjadi dua tahap (<code>r_p = 3</code> tiap tahap) dengan pendinginan kembali ke <code>T_1</code> memangkas kerja total sangat mendekati nilai isotermal. Latihan: berapa rasio tekan optimal dua tahap? Jawaban: <strong><code>√r_p = 3</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Wawasan fisis penting dalam desain mesin nyata.</p>
<h4>Keterkaitan</h4><p>Jembatan ke Bab 13 (<em>multi-stage compression</em>).</p>
<h4>Kesalahan umum</h4><p>Mengira merendam silinder kompresor berkecepatan tinggi di air dingin membuatnya otomatis isotermal <code>n = 1</code>.</p>
</details>
<details>
<summary><h3>E. Kerja Sistem Terbuka vs Tertutup pada Isotermal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan fakta unik bahwa khusus proses <strong>isotermal</strong>, kerja aliran terbuka tepat sama dengan kerja sistem tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan fakta unik bahwa khusus proses <strong>isotermal</strong>, kerja aliran terbuka tepat sama dengan kerja sistem tertutup.</p>
<h4>Poin bahasan</h4><p>Karena <code>P v = konstan</code>, maka <code>Δ(Pv) = 0</code>. Oleh sebab itu, integral <strong><code>−∫ v dP</code></strong> (aliran tunak) bernilai <strong>identik</strong> dengan <strong><code>+∫ P dv</code></strong> (sistem tertutup)!</p>
<h4>Definisi &amp; notasi</h4><p><code>w_open,iso = w_closed,iso = R T ln(P_1 / P_2)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>R T ln(P_1 / P_2)</code>. 2. Hasilnya sah dipakai baik untuk silinder–piston maupun kompresor aliran kontinu isotermal.</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>300 K</code> dimampatkan dari <code>100</code> ke <code>500 kPa</code>: kerja <em>tertutup</em> <code>138,6 kJ/kg</code>, kerja <em>terbuka</em> juga <strong><code>138,6 kJ/kg</code></strong> (berbeda dari isentropik di mana terbuka <code>k</code> kali lebih besar!). Latihan: apakah <code>w_open = w_closed</code> berlaku pada proses isentropik? Jawaban: tidak (<code>w_open = k × w_closed</code>).</p>
<h4>Batas Cakupan</h4><p>Fakta khusus yang membedakan <code>n = 1</code> dari seluruh nilai <code>n</code> lainnya.</p>
<h4>Keterkaitan</h4><p>Penutup proses isotermal menuju isentropik Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mengalikan kerja kompresor isotermal aliran terbuka dengan faktor <code>k</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Proses Isentropik (Adiabatik Reversibel, n = k)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguasai proses acuan paling penting untuk turbin, kompresor, nozel, dan langkah tekan/ekspansi mesin otto–diesel.</p>
<details>
<summary><h3>A. Penurunan Persamaan Isentropik (<code>P v^k = konstan</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghubungkan syarat <code>ds = 0</code> dengan hubungan <code>T–P–v</code> untuk gas ideal ber-<code>k</code> konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan syarat <code>ds = 0</code> dengan hubungan <code>T–P–v</code> untuk gas ideal ber-<code>k</code> konstan.</p>
<h4>Poin bahasan</h4><p>Dengan menetapkan <strong><code>Δs = 0</code></strong> pada persamaan <code>T ds</code> dan <code>c_v, c_p</code> konstan, diperoleh tiga relasi isentropik klasik yang menjadi acuan kinerja ideal seluruh mesin gas.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_2 / T_1 = (P_2 / P_1)^[(k−1)/k] = (v_1 / v_2)^(k−1)</code> dan <code>P_2 / P_1 = (v_1 / v_2)^k</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan proses adiabatik <strong>dan</strong> reversibel (bila ireversibel, pakai <code>η_isen</code>). 2. Evaluasi suhu dan tekanan akhir dalam kelvin dan tekanan absolut.</p>
<h4>Contoh &amp; latihan</h4><p>Udara (<code>k = 1,4</code>, <code>T_1 = 300 K</code>) dimampatkan isentropik dengan rasio tekan <code>r_p = 10</code>: <strong><code>T_2s = 300 × 10^(0,4/1,4) = 579,2 K</code></strong> (<code>306 °C</code>). Latihan: hitung <code>T_2s</code> untuk helium (<code>k = 1,667</code>) pada <code>r_p = 10</code>. Jawaban: <strong><code>753,6 K</code></strong> (jauh lebih panas!).</p>
<h4>Batas Cakupan</h4><p>Berlaku akurat bila <code>k</code> relatif konstan (<code>ΔT</code> moderat).</p>
<h4>Keterkaitan</h4><p>Acuan dasar seluruh efisiensi isentropik Bab 12.</p>
<h4>Kesalahan umum</h4><p>Menyebut semua proses adiabatik sebagai isentropik padahal gesekan dan <em>throttling</em> menaikkan entropi.</p>
</details>
<details>
<summary><h3>B. Kerja Sistem Tertutup (<code>w_b</code>) vs Aliran Tunak (<code>w_open</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan dengan tegas kerja batas silinder–piston dan kerja poros turbin/kompresor pada proses isentropik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan dengan tegas kerja batas silinder–piston dan kerja poros turbin/kompresor pada proses isentropik.</p>
<h4>Poin bahasan</h4><p>Untuk sistem tertutup (<code>Q = 0</code>): <strong><code>w_b = u_1 − u_2 = c_v (T_1 − T_2)</code></strong>. Untuk aliran tunak (<code>Q = 0</code>): <strong><code>w_open = h_1 − h_2 = c_p (T_1 − T_2)</code></strong>. Perhatikan bahwa <strong><code>w_open = k · w_b</code></strong>!</p>
<h4>Definisi &amp; notasi</h4><p><code>w_b = R(T_1 − T_2)/(k − 1)</code>; <code>w_open = k R(T_1 − T_2)/(k − 1)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi jenis perangkat (piston tertutup → <code>c_v</code>, turbin/kompresor → <code>c_p</code>). 2. Hitung <code>T_2s</code>. 3. Kalikan <code>(T_1 − T_2s)</code> dengan <code>c_v</code> atau <code>c_p</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>300 K → 579,2 K</code> (<code>ΔT = 279,2 K</code>): kerja kompresi <em>piston</em> = <code>0,718 × 279,2 = 200,5 kJ/kg</code>; kerja <em>kompresor aliran</em> = <code>1,005 × 279,2 = 280,6 kJ/kg</code> (<strong><code>1,4×</code> lebih besar!</strong>). Latihan: cek rasio <code>280,6 / 200,5</code>. Jawaban: tepat <strong><code>1,40</code> (<code>= k</code>)</strong>.</p>
<h4>Batas Cakupan</h4><p>Perbedaan wajib dipahami sebelum menganalisis siklus Otto vs Brayton.</p>
<h4>Keterkaitan</h4><p>Menjelaskan hubungan <code>−∫ v dP = k ∫ P dv</code>.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>c_v ΔT</code> untuk menghitung daya poros kompresor sentrifugal atau turbin gas.</p>
</details>
<details>
<summary><h3>C. Tekanan Tereduksi (<code>P_r</code>) dan Volume Tereduksi (<code>v_r</code>) Akurat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan tabel gas ideal untuk menghitung proses isentropik eksak saat <code>c_p(T)</code> berubah drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan tabel gas ideal untuk menghitung proses isentropik eksak saat <code>c_p(T)</code> berubah drastis.</p>
<h4>Poin bahasan</h4><p>Ketika <code>ΔT</code> amat besar (<code>300 → 1500 K</code>), rumus <code>T_2/T_1 = (P_2/P_1)^[(k−1)/k]</code> kurang presisi karena <code>k</code> berubah. Tabel gas ideal menyediakan fungsi <strong><code>P_r(T)</code></strong> dan <strong><code>v_r(T)</code></strong> yang mengintegrasikan variasi <code>c_p(T)</code> secara eksak.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_r2 / P_r1 = P_2 / P_1</code> dan <code>v_r2 / v_r1 = v_2 / v_1</code> (khusus proses isentropik!) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>P_r1</code> (atau <code>v_r1</code>) pada <code>T_1</code>. 2. Kalikan dengan rasio <code>P_2/P_1</code> (atau <code>V_2/V_1</code>) untuk mendapat <code>P_r2</code> (atau <code>v_r2</code>). 3. Cari <code>T_2</code> dan <code>h_2</code> di tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>300 K</code> (<code>P_r1 = 1,386</code>) dikompresi isentropik <code>r_p = 10</code>: <code>P_r2 = 13,86</code>, yang di tabel udara cocok pada <strong><code>T_2s ≈ 574 K</code></strong> (dibanding <code>579,2 K</code> memakai <code>k = 1,4</code> tetap — selisih <code>5 K</code>). Latihan: apakah rasio <code>P_r2 / P_r1 = P_2 / P_1</code> berlaku untuk proses isobarik? Jawaban: <strong>tidak</strong>, hanya untuk isentropik.</p>
<h4>Batas Cakupan</h4><p>Metode paling akurat untuk analisis turbin gas suhu tinggi.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 2/E tentang ketergantungan suhu.</p>
<h4>Kesalahan umum</h4><p>Mengira <code>P_r</code> di tabel udara sama dengan tekanan tereduksi kritis <code>P_R = P / P_cr</code> di Buku 63.</p>
</details>
<details>
<summary><h3>D. Efisiensi Isentropik Turbin dan Kompresor Gas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung suhu dan kerja aktual mesin gas nyata dengan memperhitungkan ireversibilitas gesekan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung suhu dan kerja aktual mesin gas nyata dengan memperhitungkan ireversibilitas gesekan.</p>
<h4>Poin bahasan</h4><p>Untuk turbin gas: <strong><code>η_t = (T_1 − T_2) / (T_1 − T_2s)</code></strong> (selalu <code>&lt; 1</code>, <code>T_2 &gt; T_2s</code>). Untuk kompresor: <strong><code>η_c = (T_2s − T_1) / (T_2 − T_1)</code></strong> (selalu <code>&lt; 1</code>, <code>T_2 &gt; T_2s</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>η_t = w_t,act / w_t,s</code>; <code>η_c = w_c,s / w_c,act</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung selalu titik ideal isentropik <code>T_2s</code> terlebih dahulu. 2. Terapkan <code>η_t</code> (kali) atau <code>η_c</code> (bagi) untuk memperoleh <code>T_2</code> aktual. 3. Pastikan <code>s_2 &gt; s_1</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor (<code>η_c = 0,85</code>) memampatkan udara <code>300 K</code> ke <code>T_2s = 579,2 K</code>: kenaikan ideal <code>279,2 K</code>, kenaikan aktual <strong><code>279,2 / 0,85 = 328,5 K</code></strong> → <strong><code>T_2 = 628,5 K</code></strong> (<code>355 °C</code>)! Latihan: hitung kerja aktual bila <code>c_p = 1,005</code>. Jawaban: <strong><code>330,1 kJ/kg</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada turbin/kompresor adiabatik gas ideal.</p>
<h4>Keterkaitan</h4><p>Digunakan terus pada siklus Brayton Bab 14/B.</p>
<h4>Kesalahan umum</h4><p>Mengalikan <code>ΔT_s</code> kompresor dengan <code>η_c</code> sehingga kerja aktual tampak lebih kecil dari ideal!</p>
</details>
<details>
<summary><h3>E. Perhitungan Hubungan Isentropik untuk <code>k</code> Tinggi vs Rendah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan kenaikan suhu dan efisiensi siklus untuk gas monoatomik (<code>He</code>) vs poliatomik (<code>CO_2</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kenaikan suhu dan efisiensi siklus untuk gas monoatomik (<code>He</code>) vs poliatomik (<code>CO_2</code>).</p>
<h4>Poin bahasan</h4><p>Karena eksponen <code>(k − 1) / k</code> membesar bersama <code>k</code>, untuk rasio tekan <code>r_p</code> yang sama, gas monoatomik seperti <strong>helium (<code>k = 1,67</code>)</strong> memanas jauh lebih tajam dibanding udara (<code>1,40</code>) dan <strong><code>CO_2</code> (<code>1,29</code>)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai <code>(k − 1)/k</code>: <code>CO_2 = 0,225</code>, udara <code>= 0,286</code>, helium <code>= 0,400</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>(k − 1)/k</code> tiap gas. 2. Evaluasi <code>r_p^[(k−1)/k]</code> pada rasio tekan seragam. 3. Amati konsekuensinya pada efisiensi siklus Otto/Brayton.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rasio tekan <code>r_p = 5</code> (<code>T_1 = 300 K</code>): suhu akhir <code>CO_2</code> hanya <code>431 K</code>, udara <code>475 K</code>, dan helium mencapai <strong><code>571 K</code></strong>! Inilah alasan siklus Brayton helium berpotensi amat efisien pada rasio tekan rendah. Latihan: gas mana punya efisiensi Otto paling tinggi pada <code>r = 8</code>? Jawaban: helium (<code>η = 1 − r^(1−k) = 75%</code>).</p>
<h4>Batas Cakupan</h4><p>Wawasan pemilihan fluida kerja turbin gas siklus tertutup.</p>
<h4>Keterkaitan</h4><p>Menautkan struktur molekul Bab 2/C ke Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai rasio suhu udara untuk memprediksi kompresor <code>CO_2</code> atau helium.</p>
</details>
<details>
<summary><h3>F. Representasi Proses Isentropik pada Diagram <code>h–s</code> (Mollier) Gas Ideal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memvisualisasikan perbedaan penurunan entalpi isentropik vs aktual pada diagram <code>h–s</code> untuk gas ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvisualisasikan perbedaan penurunan entalpi isentropik vs aktual pada diagram <code>h–s</code> untuk gas ideal.</p>
<h4>Poin bahasan</h4><p>Pada diagram <code>h–s</code> gas ideal, garis isotermal merupakan <strong>garis horizontal</strong> (karena <code>h = h(T)</code>), proses isentropik adalah <strong>garis vertikal</strong> (<code>Δs = 0</code>), dan proses adiabatik aktual selalu bergeser ke <strong>kanan</strong> (<code>Δs &gt; 0</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>(∂h/∂s)_P = T</code>; jarak vertikal <code>Δh</code> antara dua tekanan konstan membesar seiring naiknya <code>T</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tarik garis vertikal turun dari <code>(P_1, T_1)</code> ke <code>P_2</code> untuk menemukan <code>h_2s</code>. 2. Geser titik keluar aktual ke kanan sepanjang <code>P_2</code> menuju <code>h_2a &gt; h_2s</code>. 3. Baca rugi gesekan sebagai selisih tinggi vertikal <code>h_2a − h_2s</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada turbin gas (<code>T_1 = 1200 K</code>, <code>P_1 = 800 kPa</code>) ke <code>100 kPa</code> (<code>k = 1,35</code>): penurunan vertikal isentropik <strong><code>Δh_s = 1,10 × (1200 − 700,4) = 549,6 kJ/kg</code></strong>. Dengan <code>η_T = 0,85</code>, titik aktual keluar di <strong><code>h_2a</code></strong> yang <code>82,4 kJ/kg</code> lebih tinggi dari <code>h_2s</code> (<code>Δs = +0,113 kJ/kg·K</code>). Latihan: mengapa garis isobar menyebar ke kanan atas? Jawaban: karena kemiringannya sama dengan <code>T</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada diagram <code>h–s</code> gas ideal bertekanan rendah-menengah.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 7 ke analisis entropi Bab 11 dan turbin Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis isotermal gas ideal miring seperti uap basah pada diagram <code>h–s</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Proses Politropik Umum dengan Eksponen Antara dan Lainnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini merampungkan rumus kerja, kalor, dan entropi untuk nilai eksponen politropik <code>n</code> sembarang (<code>n ≠ 1</code>).</p>
<details>
<summary><h3>A. Rumus Umum Kerja Batas Sistem Tertutup (<code>n ≠ 1</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kerja batas eksak <code>∫ P dv</code> untuk ekspansi atau kompresi politropik di dalam silinder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kerja batas eksak <code>∫ P dv</code> untuk ekspansi atau kompresi politropik di dalam silinder.</p>
<h4>Poin bahasan</h4><p>Dengan mengintegrasikan <code>P = C v^(−n)</code> dari <code>v_1</code> ke <code>v_2</code>, diperoleh satu rumus serbaguna yang otomatis mencakup isobarik (<code>n = 0</code>) dan isentropik (<code>n = k</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>W_b = (P_2 V_2 − P_1 V_1) / (1 − n) = m R (T_2 − T_1) / (1 − n)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>n ≠ 1</code> (bila <code>n = 1</code>, gunakan <code>ln()</code> Bab 6!). 2. Cari <code>T_2</code> atau <code>P_2 V_2</code>. 3. Substitusikan dengan urutan tanda yang tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>1 kg</code> (<code>300 K</code>) dimampatkan politropik (<code>n = 1,3</code>, <code>r_p = 8</code>) hingga <code>T_2 = 485 K</code>: <strong><code>W_b = 1 × 0,287 × (485 − 300) / (1 − 1,3) = −177,0 kJ</code></strong>. Latihan: cek kerja jika <code>n = 0</code> (<code>P_2 = P_1</code>). Jawaban: <code>m R (T_2 − T_1) = P(V_2 − V_1)</code> (tepat!).</p>
<h4>Batas Cakupan</h4><p>Hanya untuk <code>n ≠ 1</code> dan massa konstan.</p>
<h4>Keterkaitan</h4><p>Generalisasi Bab 4, 5, dan 7.</p>
<h4>Kesalahan umum</h4><p>Mencoba memasukkan <code>n = 1</code> ke rumus <code>(P_2 V_2 − P_1 V_1)/(1 − n)</code> (pembagian nol!).</p>
</details>
<details>
<summary><h3>B. Rumus Umum Kerja Aliran Tunak (<code>w_open = −∫ v dP</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kerja poros kompresor atau ekspander gas kontinu yang didinginkan (<code>n &lt; k</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kerja poros kompresor atau ekspander gas kontinu yang didinginkan (<code>n &lt; k</code>).</p>
<h4>Poin bahasan</h4><p>Pada proses politropik aliran tunak (tanpa perubahan <code>Δke, Δpe</code>), integral kerja reversibel <strong><code>−∫ v dP</code></strong> bernilai tepat <strong><code>n</code> kali</strong> kerja batas sistem tertutup!</p>
<h4>Definisi &amp; notasi</h4><p><code>w_open = [n / (n − 1)] R (T_1 − T_2) = [n / (n − 1)] R T_1 [1 − (P_2/P_1)^((n−1)/n)]</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan perangkat berupa aliran kontinu (kompresor/turbin). 2. Gunakan pengali <code>n / (n − 1)</code>. 3. Hitung <code>w_open</code> dan bandingkan dengan kasus isentropik <code>n = k</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh kompresi udara <code>300 K</code>, <code>r_p = 8</code>, <code>n = 1,3</code>: <strong><code>w_open = 1,3 × (−177,0) = −230,1 kJ/kg</code></strong> (lebih hemat dari isentropik <code>−244,6 kJ/kg</code> berkat pendinginan silinder!). Latihan: hitung penghematan persen akibat pendinginan <code>n = 1,3</code> vs <code>n = 1,4</code>. Jawaban: <code>5,9%</code>.</p>
<h4>Batas Cakupan</h4><p>Digunakan langsung untuk menilai performa kompresor industri berpendingin.</p>
<h4>Keterkaitan</h4><p>Melengkapi perbandingan Bab 6/E dan Bab 7/B.</p>
<h4>Kesalahan umum</h4><p>Melupakan faktor pengali <code>n</code> di depan <code>(P_2 V_2 − P_1 V_1)/(1 − n)</code> untuk kompresor aliran tunak.</p>
</details>
<details>
<summary><h3>C. Perpindahan Kalor dan Kalor Jenis Politropik (<code>c_n</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kalor <code>Q</code> langsung lewat satu konsep sederhana <em>kalor jenis politropik</em> <code>c_n</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kalor <code>Q</code> langsung lewat satu konsep sederhana <em>kalor jenis politropik</em> <code>c_n</code>.</p>
<h4>Poin bahasan</h4><p>Dari hukum pertama <code>q = Δu + w_b</code>, faktor suhu dapat dikeluarkan sehingga seolah proses politropik memiliki <strong>kalor jenis efektif <code>c_n</code></strong> konstan sepanjang proses.</p>
<h4>Definisi &amp; notasi</h4><p><code>q = c_n (T_2 − T_1)</code>, dengan <strong><code>c_n = c_v [(k − n) / (1 − n)]</code></strong> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi <code>c_n</code> dari <code>c_v, k, n</code>. 2. Cek kasus uji: <code>n = 0 → c_n = k c_v = c_p</code>; <code>n = k → c_n = 0</code> (adiabatik). 3. Kalikan <code>c_n</code> dengan <code>ΔT</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kompresi udara <code>n = 1,3</code> (<code>k = 1,4</code>, <code>c_v = 0,718</code>): <code>c_n = 0,718 × (0,1 / −0,3) = −0,239 kJ/kg·K</code>. Untuk <code>ΔT = +185 K</code>, kalor <strong><code>q = −44,2 kJ/kg</code></strong> (kalor dibuang!). Latihan: verifikasi dengan <code>Δu + w_b</code> (<code>132,8 − 177,0</code>). Jawaban: <strong><code>−44,2 kJ/kg</code></strong> (identik!).</p>
<h4>Batas Cakupan</h4><p>Konsep elegan penyatu seluruh perpindahan kalor gas ideal.</p>
<h4>Keterkaitan</h4><p>Ringkasan analitik Bab 3–8.</p>
<h4>Kesalahan umum</h4><p>Mengira kalor jenis negatif <code>c_n &lt; 0</code> tidak mungkin terjadi (artinya suhu naik meski kalor keluar akibat kerja tekan!).</p>
</details>
<details>
<summary><h3>D. Perubahan Entropi pada Proses Politropik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung <code>Δs</code> untuk sembarang proses <code>P v^n = C</code> menggunakan suhu dan eksponen <code>n</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <code>Δs</code> untuk sembarang proses <code>P v^n = C</code> menggunakan suhu dan eksponen <code>n</code>.</p>
<h4>Poin bahasan</h4><p>Dengan memasukkan <code>v_2/v_1 = (T_2/T_1)^[1/(1−n)]</code> ke rumus <code>Δs(T, v)</code>, perubahan entropi gas ideal dapat ditulis ringkas langsung memakai <strong><code>c_n</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δs = c_n ln(T_2 / T_1) = c_v [(k − n)/(1 − n)] ln(T_2 / T_1)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>c_n</code> dari subbab 8/C. 2. Evaluasi <code>ln(T_2 / T_1)</code> dengan <code>T</code> kelvin. 3. Periksa tanda <code>Δs</code> sesuai arah kalor <code>q</code> (proses reversibel).</p>
<h4>Contoh &amp; latihan</h4><p>Pada kompresi <code>300 → 485 K</code>, <code>n = 1,3</code> (<code>c_n = −0,239</code>): <strong><code>Δs = −0,239 × ln(485/300) = −0,115 kJ/kg·K</code></strong> (negatif karena kalor dibuang keluar!). Latihan: cek <code>Δs</code> saat <code>n = k = 1,4</code>. Jawaban: tepat <strong><code>0</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada proses politropik reversibel internal.</p>
<h4>Keterkaitan</h4><p>Menyatukan semua rumus entropi Bab 4–7.</p>
<h4>Kesalahan umum</h4><p>Mengira <code>Δs &gt; 0</code> selalu terjadi meski gas sedang didinginkan saat dimampatkan.</p>
</details>
<details>
<summary><h3>E. Tabel Rangkuman Lima Proses Gas Ideal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggabungkan seluruh rumus <code>T–P–v</code>, <code>w_b</code>, <code>w_open</code>, <code>q</code>, dan <code>Δs</code> ke dalam satu matriks referensi cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan seluruh rumus <code>T–P–v</code>, <code>w_b</code>, <code>w_open</code>, <code>q</code>, dan <code>Δs</code> ke dalam satu matriks referensi cepat.</p>
<h4>Poin bahasan</h4><p>Satu tabel lima baris (<code>n = 0, 1, k, ∞, umum</code>) memudahkan pemilihan rumus instan tanpa kesalahan mencampur <code>c_v</code>, <code>c_p</code>, <code>ln</code>, atau <code>(1 − n)</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Cek selalu batas konsistensi: <code>q − w_b = Δu</code> (tertutup) dan <code>q − w_open = Δh</code> (aliran tunak) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi tipe sistem (tertutup vs terbuka). 2. Identifikasi nilai <code>n</code>. 3. Hitung <code>q</code> dan <code>w</code>, lalu cek silang memakai hukum pertama.</p>
<h4>Contoh &amp; latihan</h4><p>Saat memeriksa jawaban tugas, uji selalu <code>q − w_b</code> apakah tepat sama dengan <code>c_v (T_2 − T_1)</code>. Jika cocok <code>&lt; 0,5%</code>, seluruh hitungan dijamin konsisten. Latihan: untuk proses <code>n = 1</code>, berapa <code>q − w_b</code>? Jawaban: tepat <strong><code>0</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Penutup teori proses tunggal gas ideal.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan campuran gas ideal Bab 9–11.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus <code>w_b</code> pada perangkat terbuka tanpa mengganti ke <code>w_open</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Campuran Gas Ideal: Fraksi Massa, Fraksi Mol, dan Sifat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas model gas ideal dari satu gas tunggal menjadi campuran non-bereaksi seperti udara kering dan gas buang pembakaran.</p>
<details>
<summary><h3>A. Fraksi Massa (<code>mf_i</code>) dan Fraksi Mol (<code>y_i</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengonversi komposisi campuran gas antara basis massa dan basis jumlah molekul (volume).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi komposisi campuran gas antara basis massa dan basis jumlah molekul (volume).</p>
<h4>Poin bahasan</h4><p><strong>Fraksi massa</strong> <code>mf_i = m_i / m_tot</code> dan <strong>fraksi mol</strong> <code>y_i = N_i / N_tot</code> keduanya selalu berjumlah tepat <strong><code>1</code></strong> (<code>100%</code>). Untuk gas ideal, fraksi mol <strong>identik dengan fraksi volume (<code>V_i / V_tot</code>)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Σ mf_i = 1</code>; <code>Σ y_i = 1</code>; <code>mf_i = (y_i · M_i) / M_mix</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Susun tabel berisi kolom komponen, <code>y_i</code>, <code>M_i</code>, <code>y_i M_i</code>. 2. Jumlahkan kolom <code>y_i M_i</code> untuk memperoleh <code>M_mix</code>. 3. Bagi tiap baris dengan <code>M_mix</code> untuk <code>mf_i</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara kering sederhana (<code>79%</code> mol <code>N_2</code>, <code>21%</code> mol <code>O_2</code>): <code>M_mix = 0,79(28,01) + 0,21(32,00) = 28,85 kg/kmol</code>. Fraksi massa <code>N_2</code> = <code>22,13/28,85 = 76,7%</code>, dan <code>O_2</code> = <code>23,3%</code>. Latihan: mengapa <code>mf_O2</code> (<code>23,3%</code>) lebih besar dari <code>y_O2</code> (<code>21%</code>)? Jawaban: karena molekul <code>O_2</code> (<code>32</code>) lebih berat dari <code>N_2</code> (<code>28</code>).</p>
<h4>Batas Cakupan</h4><p>Khusus campuran gas ideal tidak bereaksi.</p>
<h4>Keterkaitan</h4><p>Dasar analisis gas buang pembakaran Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menganggap komposisi <code>21% O_2</code> di udara juga merupakan <code>21%</code> fraksi massa.</p>
</details>
<details>
<summary><h3>B. Massa Molar Semu (<code>M_m</code>) dan Konstanta Gas Campuran (<code>R_m</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memperlakukan campuran gas ideal seolah satu zat gas ideal tunggal dengan <code>M_m</code> dan <code>R_m</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperlakukan campuran gas ideal seolah satu zat gas ideal tunggal dengan <code>M_m</code> dan <code>R_m</code>.</p>
<h4>Poin bahasan</h4><p>Setelah <strong><code>M_m = Σ y_i M_i</code></strong> didapat, seluruh rumus gas ideal (<code>Pv = R_m T</code>, <code>ρ = P/(R_m T)</code>) langsung berlaku mulus memakai <strong><code>R_m = R_u / M_m</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>M_m = Σ y_i M_i = 1 / Σ (mf_i / M_i)</code>; <code>R_m = R_u / M_m = Σ mf_i R_i</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bila diketahui basis mol, hitung <code>M_m = Σ y_i M_i</code> lalu <code>R_m = R_u / M_m</code>. 2. Bila diketahui basis massa, lebih cepat hitung <code>R_m = Σ mf_i R_i</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Campuran <code>50%</code> massa <code>N_2</code> (<code>R = 0,2968</code>) dan <code>50%</code> massa <code>CO_2</code> (<code>R = 0,1889</code>): <strong><code>R_m = 0,5(0,2968) + 0,5(0,1889) = 0,2429 kJ/kg·K</code></strong> (<code>M_m = 34,23 kg/kmol</code>). Latihan: hitung <code>M_m</code> jika basisnya <code>50%</code> <em>mol</em> masing-masing. Jawaban: <code>0,5(28,01 + 44,01) = 36,01 kg/kmol</code>.</p>
<h4>Batas Cakupan</h4><p>Menyederhanakan perhitungan campuran gas dalam satu nilai efektif.</p>
<h4>Keterkaitan</h4><p>Langsung dipakai di Bab 10 dan Bab 14.</p>
<h4>Kesalahan umum</h4><p>Merata-ratakan <code>M_i</code> langsung memakai fraksi massa <code>mf_i</code> alih-alih fraksi mol <code>y_i</code>.</p>
</details>
<details>
<summary><h3>C. Hukum Dalton (Tekanan Parsial) dan Hukum Amagat (Volume Parsial)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami cara kerja tekanan parsial dan kontribusinya dalam campuran gas ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami cara kerja tekanan parsial dan kontribusinya dalam campuran gas ideal.</p>
<h4>Poin bahasan</h4><p>Menurut <strong>Hukum Dalton</strong>, tekanan total campuran adalah jumlah tekanan masing-masing gas seolah ia sendiri memenuhi seluruh volume <code>V</code> pada <code>T</code> sama: <strong><code>P_i = y_i · P_total</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_total = Σ P_i</code>; <code>V_total = Σ V_i</code> (eksak untuk campuran gas ideal) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung fraksi mol <code>y_i</code>. 2. Kalikan dengan <code>P_total</code> untuk memperoleh tekanan parsial <code>P_i</code>. 3. Ingat <code>P_i</code> digunakan dalam menghitung perubahan entropi komponen <code>i</code>!</p>
<h4>Contoh &amp; latihan</h4><p>Pada udara <code>101,3 kPa</code> (<code>21%</code> mol <code>O_2</code>, <code>78% N_2</code>, <code>1% Ar</code>): <strong><code>P_O2 = 21,3 kPa</code></strong>, <code>P_N2 = 79,0 kPa</code>, <code>P_Ar = 1,0 kPa</code>. Latihan: berapa tekanan parsial uap air bila kelembapan udara memiliki <code>y_H2O = 0,02</code> pada <code>100 kPa</code>? Jawaban: <code>2,0 kPa</code>.</p>
<h4>Batas Cakupan</h4><p>Konsep penting untuk psikrometrika (Buku 54) dan titik embun gas buang.</p>
<h4>Keterkaitan</h4><p>Menautkan Bab 9 dengan entropi pencampuran Bab 11.</p>
<h4>Kesalahan umum</h4><p>Menghitung tekanan parsial memakai fraksi massa <code>mf_i</code> alih-alih fraksi mol <code>y_i</code>.</p>
</details>
<details>
<summary><h3>D. Sifat Energi Campuran (<code>c_v,m</code>, <code>c_p,m</code>, <code>k_m</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kalor jenis efektif campuran gas ideal untuk seluruh proses termodinamika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kalor jenis efektif campuran gas ideal untuk seluruh proses termodinamika.</p>
<h4>Poin bahasan</h4><p>Pada basis <strong>massa</strong>, sifat campuran adalah rata-rata tertimbang fraksi massa: <strong><code>c_p,m = Σ mf_i c_p,i</code></strong>. Pada basis <strong>molar</strong>, ia rata-rata tertimbang fraksi mol: <strong><code>c̄_p,m = Σ y_i c̄_p,i</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>c_v,m = Σ mf_i c_v,i</code>; <code>c_p,m = Σ mf_i c_p,i</code>; <code>k_m = c_p,m / c_v,m</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan selalu <code>mf_i</code> untuk <code>c_p (kJ/kg·K)</code> dan <code>y_i</code> untuk <code>c̄_p (kJ/kmol·K)</code>. 2. Cek bahwa <strong><code>c_p,m − c_v,m = R_m</code></strong> tetap terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Gas buang sederhana (<code>mf_N2 = 0,72</code>, <code>mf_CO2 = 0,18</code>, <code>mf_H2O = 0,10</code>): dengan <code>c_p</code> (<code>1,04; 0,85; 1,87</code>), diperoleh <strong><code>c_p,m = 0,72(1,04) + 0,18(0,85) + 0,10(1,87) = 1,089 kJ/kg·K</code></strong>. Latihan: mengapa <code>H_2O</code> yang hanya <code>10%</code> massa menaikkan <code>c_p,m</code> cukup besar? Jawaban: karena <code>c_p</code> uap air hampir <code>2×</code> lebih tinggi daripada <code>N_2</code> dan <code>CO_2</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku pada campuran cair tak ideal.</p>
<h4>Keterkaitan</h4><p>Langsung diterapkan pada analisis gas pembakaran Bab 10.</p>
<h4>Kesalahan umum</h4><p>Mengalikan <code>c_p</code> dalam satuan <code>kJ/kg·K</code> dengan fraksi mol <code>y_i</code>.</p>
</details>
<details>
<summary><h3>E. Hukum Pencampuran Adiabatik Dua Aliran Gas Berbeda</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan suhu akhir campuran ketika dua gas ideal bersuhu dan berjenis berbeda dicampur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan suhu akhir campuran ketika dua gas ideal bersuhu dan berjenis berbeda dicampur.</p>
<h4>Poin bahasan</h4><p>Pada pencampuran adiabatik tanpa kerja poros (misal aliran masuk turbin gas), jumlah perubahan entalpi seluruh gas sama dengan nol: <strong><code>ṁ_1 c_p1 (T_m − T_1) + ṁ_2 c_p2 (T_m − T_2) = 0</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_m = (ṁ_1 c_p1 T_1 + ṁ_2 c_p2 T_2) / (ṁ_1 c_p1 + ṁ_2 c_p2)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kapasitas laju panas <code>C_1 = ṁ_1 c_p1</code> dan <code>C_2 = ṁ_2 c_p2</code>. 2. Ambil rata-rata suhu tertimbang <code>C</code>. 3. Pastikan <code>T_m</code> jatuh di antara <code>T_1</code> dan <code>T_2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Aliran helium (<code>1 kg/s</code>, <code>c_p = 5,19</code>, <code>T_1 = 600 K</code>) dicampur dengan udara (<code>5 kg/s</code>, <code>c_p = 1,005</code>, <code>T_2 = 300 K</code>): <code>C_He = 5,19</code>, <code>C_air = 5,025</code> → <strong><code>T_m = (5,19×600 + 5,025×300)/10,215 = 452,4 K</code></strong>! Latihan: mengapa <code>1 kg/s</code> helium seimbang dengan <code>5 kg/s</code> udara? Jawaban: karena <code>c_p</code> helium <code>~5×</code> lebih besar dari udara.</p>
<h4>Batas Cakupan</h4><p>Sistem aliran terbuka adiabatik; untuk tangki tertutup gunakan <code>c_v</code>!</p>
<h4>Keterkaitan</h4><p>Menutup dasar campuran menuju gas pembakaran Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus rata-rata <code>T</code> tanpa memasukkan perbedaan <code>c_p</code> kedua gas.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Gas Pembakaran Pengantar dan Campuran Udara-Bahan Bakar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan analisis gas buang ideal dari pembakaran hidrokarbon sederhana tanpa menghitung reaksi kimia mendalam.</p>
<details>
<summary><h3>A. Rasio Udara-Bahan Bakar (<code>AF</code>) dan Udara Lebih (<em>Excess Air</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung perbandingan massa udara terhadap bahan bakar yang diperlukan untuk pembakaran stoikiometrik maupun berlebih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perbandingan massa udara terhadap bahan bakar yang diperlukan untuk pembakaran stoikiometrik maupun berlebih.</p>
<h4>Poin bahasan</h4><p>Rasio udara-bahan bakar <strong><code>AF</code></strong> didefinisikan sebagai <strong><code>m_udara / m_bb</code></strong>. Udara berlebih dinyatakan sebagai persen di atas kebutuhan stoikiometrik (misalnya <code>120%</code> udara teoretis berarti <code>20%</code> <em>excess air</em>).</p>
<h4>Definisi &amp; notasi</h4><p><code>AF = m_udara / m_bb = (N_udara M_udara) / (N_bb M_bb)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis kesetimbangan massa atom C, H, O. 2. Hitung <code>N_O2</code> stoikiometrik. 3. Kalikan dengan <code>4,76</code> untuk udara kering (<code>79% N_2</code>, <code>21% O_2</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Pembakaran stoikiometrik metana <code>CH_4 + 2(O_2 + 3,76 N_2) → CO_2 + 2 H_2O + 7,52 N_2</code>: <code>m_udara = 2 × 4,76 × 28,97 = 275,8 kg</code>, <code>m_bb = 16,04 kg</code>, sehingga <strong><code>AF_s = 17,2 kg udara/kg CH_4</code></strong>. Latihan: berapa <code>AF</code> untuk <code>20%</code> udara lebih? Jawaban: <code>1,20 × 17,2 = 20,64 kg/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kinetika pembakaran atau disosiasi NOx (Buku 69–71).</p>
<h4>Keterkaitan</h4><p>Menghubungkan campuran gas ideal Bab 9 ke gas buang turbin gas dan boiler.</p>
<h4>Kesalahan umum</h4><p>Menggunakan fraksi mol langsung sebagai <code>AF</code> berbasis massa tanpa mengalikan massa molar.</p>
</details>
<details>
<summary><h3>B. Komposisi Gas Buang Kering (<em>Orsat</em>) dan Basah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan fraksi mol gas buang dengan uap air (<em>wet basis</em>) dan tanpa uap air (<em>dry basis</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan fraksi mol gas buang dengan uap air (<em>wet basis</em>) dan tanpa uap air (<em>dry basis</em>).</p>
<h4>Poin bahasan</h4><p>Alat ukur emisi <em>Orsat</em> menyerap uap air terlebih dahulu sehingga melaporkan komposisi <strong>kering</strong> (<code>CO_2</code>, <code>O_2</code>, <code>N_2</code>, <code>CO</code>). Untuk menghitung entalpi gas buang total, uap air <strong><code>H_2O</code></strong> wajib dimasukkan kembali.</p>
<h4>Definisi &amp; notasi</h4><p><code>y_i,dry = N_i / (N_total − N_H2O)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan mol seluruh produk gas buang. 2. Kurangi mol <code>H_2O</code> untuk basis kering. 3. Bagi masing-masing komponen dengan total basis kering.</p>
<h4>Contoh &amp; latihan</h4><p>Dari produk metana stoikiometrik (<code>1 CO_2 + 2 H_2O + 7,52 N_2 = 10,52 mol</code> basah), basis kering adalah <code>8,52 mol</code>. Maka <strong><code>y_CO2,dry = 1/8,52 = 11,7%</code></strong> dan <strong><code>y_CO2,wet = 1/10,52 = 9,5%</code></strong>. Latihan: berapa <code>y_N2,dry</code>? Jawaban: <code>7,52/8,52 = 88,3%</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis reaksi stoikiometrik lengkap ada pada buku termokimia (Buku 69–71).</p>
<h4>Keterkaitan</h4><p>Dasar penentuan sifat gas buang pada siklus daya.</p>
<h4>Kesalahan umum</h4><p>Mencampurkan angka persen emisi kering dengan entalpi basis basah.</p>
</details>
<details>
<summary><h3>C. Titik Embun Uap Air dalam Gas Buang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan suhu kondensasi awal uap air di cerobong asap atau <em>heat recovery steam generator</em> (HRSG).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan suhu kondensasi awal uap air di cerobong asap atau <em>heat recovery steam generator</em> (HRSG).</p>
<h4>Poin bahasan</h4><p>Kondensasi dimulai ketika suhu gas buang turun hingga suhu jenuh pada tekanan parsial uap air <strong><code>P_v = y_H2O,wet · P_gas</code></strong>. Korosi asam sulfat dapat terjadi di atas suhu ini bila bahan bakar mengandung sulfur.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_dp = T_sat(P_v)</code> dengan <code>P_v = y_H2O,wet · P_total</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>y_H2O,wet</code> dari komposisi produk. 2. Kalikan dengan <code>P_total</code> (biasanya <code>101,3 kPa</code>). 3. Baca <code>T_sat</code> pada tabel uap air (Buku 63).</p>
<h4>Contoh &amp; latihan</h4><p>Gas buang metana stoikiometrik memiliki <code>y_H2O,wet = 2/10,52 = 0,190</code>. Pada <code>101,3 kPa</code>, <code>P_v = 19,3 kPa</code>, sehingga <strong><code>T_dp ≈ 59,3 °C</code></strong>. Latihan: apakah <code>T_dp</code> naik atau turun bila udara lebih dinaikkan? Jawaban: turun karena <code>y_H2O</code> semakin encer.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas titik embun asam sulfat (korosi sulfur industri).</p>
<h4>Keterkaitan</h4><p>Mengaitkan hukum Dalton Bab 9 dengan tabel uap Buku 63.</p>
<h4>Kesalahan umum</h4><p>Mengira titik embun uap air di cerobong selalu <code>100 °C</code>.</p>
</details>
<details>
<summary><h3>D. Kalor Jenis Efektif dan Massa Molar Gas Buang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan <code>M_m</code>, <code>R_m</code>, <code>c_p,m</code>, dan <code>k_m</code> gas buang agar dapat dimodelkan sebagai satu gas ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan <code>M_m</code>, <code>R_m</code>, <code>c_p,m</code>, dan <code>k_m</code> gas buang agar dapat dimodelkan sebagai satu gas ideal.</p>
<h4>Poin bahasan</h4><p>Pada banyak perhitungan rekayasa turbin gas, gas buang pembakaran <em>lean</em> (<code>excess air</code> besar) didominasi oleh <strong><code>N_2</code></strong> sehingga <code>M_m</code> dan <code>k_m</code> mendekati udara, tetapi <strong><code>c_p,m</code></strong> sedikit lebih tinggi akibat <code>H_2O</code> dan <code>CO_2</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>M_m = Σ y_i M_i</code>; <code>R_m = R_u / M_m</code>; <code>c_p,m = Σ mf_i c_p,i</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>M_m</code> dari fraksi mol basah. 2. Konversi <code>y_i</code> ke <code>mf_i</code>. 3. Hitung <code>c_p,m</code> pada suhu rata-rata gas buang.</p>
<h4>Contoh &amp; latihan</h4><p>Campuran <code>y_N2 = 0,72</code>, <code>y_CO2 = 0,09</code>, <code>y_H2O = 0,19</code> memberi <code>M_m = 0,72(28,01) + 0,09(44,01) + 0,19(18,02) = 27,55 kg/kmol</code>, sehingga <strong><code>R_m = 8,3145/27,55 = 0,3018 kJ/(kg·K)</code></strong>. Latihan: bandingkan dengan <code>R_udara = 0,2870</code>. Jawaban: <code>5,2%</code> lebih besar.</p>
<h4>Batas Cakupan</h4><p>Khusus model gas ideal pada tekanan rendah-menengah.</p>
<h4>Keterkaitan</h4><p>Dipakai ulang pada Bab 16 (Siklus Brayton).</p>
<h4>Kesalahan umum</h4><p>Memakai <code>c_p = 1,005 kJ/(kg·K)</code> untuk gas buang bersuhu <code>1000 K</code> tanpa koreksi.</p>
</details>
<details>
<summary><h3>E. Estimasi Suhu Gas Buang pada Pemulihan Panas Sederhana</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung laju perpindahan kalor keluar dari gas buang menuju air umpan ketel tanpa merinci mekanisme perpindahan panas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju perpindahan kalor keluar dari gas buang menuju air umpan ketel tanpa merinci mekanisme perpindahan panas.</p>
<h4>Poin bahasan</h4><p>Penurunan suhu gas buang dari <code>T_in</code> ke <code>T_out</code> melepas daya termal sebesar <strong><code>Q̇ = ṁ_gas c_p,m (T_in − T_out)</code></strong> asalkan <code>T_out &gt; T_dp</code> agar tidak terjadi kondensasi.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q̇_gas = ṁ_gas c_p,m (T_in − T_out)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>T_out</code> di atas titik embun. 2. Gunakan <code>c_p,m</code> rata-rata. 3. Hitung laju kalor dalam <code>kW</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Gas buang <code>12 kg/s</code> (<code>c_p,m = 1,12 kJ/kg·K</code>) didinginkan dari <code>520 °C</code> ke <code>160 °C</code>: <strong><code>Q̇ = 12 × 1,12 × 360 = 4838 kW</code></strong>. Latihan: berapa laju air (<code>c_p = 4,18</code>) yang dapat dipanaskan <code>ΔT = 60 °C</code>? Jawaban: <code>4838 / (4,18×60) = 19,3 kg/s</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak menghitung luas penukar kalor (lihat mata kuliah Perpindahan Panas).</p>
<h4>Keterkaitan</h4><p>Menutup pengantar gas pembakaran sebelum masuk entropi Bab 11.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan batas titik embun sehingga rumus kehilangan komponen laten kondensasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Entropi Gas Ideal dan Entropi Pencampuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan perubahan entropi gas ideal pada kalor jenis konstan maupun berubah terhadap suhu serta entropi pencampuran.</p>
<details>
<summary><h3>A. Dua Persamaan Perubahan Entropi (<code>T-v</code> dan <code>T-P</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung <code>Δs</code> gas ideal dari kombinasi <code>T, v</code> atau <code>T, P</code> menggunakan asumsi kalor jenis konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <code>Δs</code> gas ideal dari kombinasi <code>T, v</code> atau <code>T, P</code> menggunakan asumsi kalor jenis konstan.</p>
<h4>Poin bahasan</h4><p>Dengan menggabungkan <code>T ds = du + P dv</code> dan <code>T ds = dh − v dP</code> bersama <code>Pv = RT</code>, diperoleh dua bentuk eksak untuk <strong><code>s_2 − s_1</code></strong> pada <code>c_v</code> dan <code>c_p</code> konstan.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δs = c_v ln(T_2/T_1) + R ln(v_2/v_1) = c_p ln(T_2/T_1) − R ln(P_2/P_1)</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih bentuk <code>T-v</code> jika volume diketahui, atau <code>T-P</code> jika tekanan diketahui. 2. Pastikan <code>T</code> dalam kelvin. 3. Periksa tanda <code>Δs</code> terhadap arah kalor/gesekan.</p>
<h4>Contoh &amp; latihan</h4><p>Udara (<code>c_p = 1,005</code>, <code>R = 0,287</code>) dipanaskan dari <code>300 K, 100 kPa</code> ke <code>600 K, 200 kPa</code>: <strong><code>Δs = 1,005 ln(2) − 0,287 ln(2) = 0,4977 kJ/(kg·K)</code></strong>. Latihan: berapa <code>Δs</code> jika <code>P</code> tetap <code>100 kPa</code>? Jawaban: <code>1,005 ln(2) = 0,6966 kJ/(kg·K)</code>.</p>
<h4>Batas Cakupan</h4><p>Bentuk kalor jenis variabel dibahas di Bab 14.</p>
<h4>Keterkaitan</h4><p>Landasan entropi untuk proses isentropik Bab 7 dan efisiensi Bab 13.</p>
<h4>Kesalahan umum</h4><p>Tertukar tanda plus dan minus di depan suku <code>R ln(...)</code>.</p>
</details>
<details>
<summary><h3>B. Rasio Tekanan Relatif dan Volume Relatif (<code>P_r</code>, <code>v_r</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan fungsi entropi standar <code>s°(T)</code> untuk proses isentropik akurat ketika <code>c_p</code> bergantung suhu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan fungsi entropi standar <code>s°(T)</code> untuk proses isentropik akurat ketika <code>c_p</code> bergantung suhu.</p>
<h4>Poin bahasan</h4><p>Pada proses isentropik (<code>Δs = 0</code>), suku <code>s°(T_2) − s°(T_1) = R ln(P_2/P_1)</code> melahirkan definisi tekanan relatif <strong><code>P_r = exp(s°/R)</code></strong> yang mempercepat perhitungan tabel udara.</p>
<h4>Definisi &amp; notasi</h4><p><code>(P_2/P_1)_s = P_r2 / P_r1</code> dan <code>(v_2/v_1)_s = v_r2 / v_r1</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>P_r1</code> pada <code>T_1</code>. 2. Hitung <code>P_r2 = P_r1 (P_2/P_1)</code>. 3. Interpolasikan <code>T_2</code> dari tabel udara.</p>
<h4>Contoh &amp; latihan</h4><p>Ekspansi isentropik udara panas di silinder dari <code>T_1 = 1400 K</code> (<code>v_r1 = 5,42</code>) dengan rasio volume <code>r = 8</code>: <strong><code>v_r2 = 8 × 5,42 = 43,36</code></strong>, yang di tabel udara menghasilkan <strong><code>T_2 ≈ 690 K</code></strong> (lebih tinggi dari prediksi <code>k = 1,4</code> sebesar <code>610 K</code> karena <code>k</code> turun di suhu tinggi!). Latihan: kapan <code>P_r</code> tidak boleh dipakai? Jawaban: saat proses tidak isentropik.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk proses isentropik gas ideal.</p>
<h4>Keterkaitan</h4><p>Menyiapkan penggunaan tabel udara Bab 14.</p>
<h4>Kesalahan umum</h4><p>Memakai rasio <code>P_r2/P_r1</code> pada proses politropik atau adiabatik ireversibel.</p>
</details>
<details>
<summary><h3>C. Entropi Pencampuran Dua Gas Ideal Berbeda</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuktikan bahwa pencampuran adiabatik gas berbeda pada suhu dan tekanan sama selalu menaikkan entropi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa pencampuran adiabatik gas berbeda pada suhu dan tekanan sama selalu menaikkan entropi.</p>
<h4>Poin bahasan</h4><p>Ketika sekat antara dua gas berbeda pada <code>(T, P)</code> sama dibuka, masing-masing gas berekspansi ke tekanan parsialnya <code>P_i = y_i P</code>, menghasilkan <strong><code>ΔS_mix &gt; 0</code></strong> meskipun suhu akhir tidak berubah.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΔS_mix = −R_u Σ N_i ln(y_i)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan jumlah mol <code>N_i</code> tiap gas. 2. Hitung fraksi mol <code>y_i</code>. 3. Karena <code>y_i &lt; 1</code>, nilai <code>ln(y_i)</code> negatif sehingga <code>ΔS_mix</code> selalu positif.</p>
<h4>Contoh &amp; latihan</h4><p><code>1 kmol O_2</code> dicampur dengan <code>3 kmol N_2</code> pada <code>25 °C, 1 atm</code>: <code>y_O2 = 0,25</code>, <code>y_N2 = 0,75</code>, sehingga <strong><code>ΔS_mix = −8,3145[1 ln(0,25) + 3 ln(0,75)] = 18,70 kJ/K</code></strong>. Latihan: berapa <code>ΔS_mix</code> jika kedua ruang berisi gas <code>N_2</code> identik? Jawaban: <code>0 kJ/K</code> (paradoks Gibbs).</p>
<h4>Batas Cakupan</h4><p>Khusus campuran gas ideal pada <code>T, P</code> awal seragam.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 9 dengan analisis Hukum Kedua.</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>ΔS_mix &gt; 0</code> untuk dua volume gas identik pada <code>T</code> dan <code>P</code> sama.</p>
</details>
<details>
<summary><h3>D. Kerja Minimum Pemisahan Campuran Gas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung batas bawah teoretis energi untuk memisahkan udara menjadi komponen murninya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung batas bawah teoretis energi untuk memisahkan udara menjadi komponen murninya.</p>
<h4>Poin bahasan</h4><p>Pemisahan campuran gas ideal secara reversibel isotermal pada <code>T_0</code> membutuhkan kerja minimum <strong><code>W_min = T_0 ΔS_mix</code></strong>. Semakin kecil fraksi mol komponen yang ingin dipisahkan, semakin besar kerja per molnya.</p>
<h4>Definisi &amp; notasi</h4><p><code>w_min = −R_u T_0 Σ y_i ln(y_i)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>ΔS_mix</code> per kmol campuran. 2. Kalikan dengan suhu lingkungan <code>T_0</code> dalam kelvin. 3. Bandingkan dengan kerja aktual pabrik pemisah udara.</p>
<h4>Contoh &amp; latihan</h4><p>Pemisahan <code>1 kmol</code> udara (<code>0,21 O_2</code>, <code>0,79 N_2</code>) pada <code>T_0 = 300 K</code> membutuhkan <code>Δs_mix = 4,273 kJ/(kmol·K)</code>, sehingga <strong><code>w_min = 300 × 4,273 = 1282 kJ/kmol</code></strong>. Latihan: berapa <code>kWh</code> per kmol? Jawaban: <code>1282 / 3600 = 0,356 kWh/kmol</code>.</p>
<h4>Batas Cakupan</h4><p>Batas teoretis; sistem kriogenik nyata membutuhkan energi <code>3–6×</code> lebih tinggi.</p>
<h4>Keterkaitan</h4><p>Menunjukkan biaya energi dari ireversibilitas pencampuran.</p>
<h4>Kesalahan umum</h4><p>Menghitung efisiensi pemisahan di atas <code>100%</code> akibat salah satuan <code>kJ/kmol</code> vs <code>kJ/kg</code>.</p>
</details>
<details>
<summary><h3>E. Pembangkitan Entropi dalam Proses Politropik Gas Ideal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menilai apakah suatu proses politropik memerlukan pembuangan kalor atau justru terjadi akibat gesekan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah suatu proses politropik memerlukan pembuangan kalor atau justru terjadi akibat gesekan.</p>
<h4>Poin bahasan</h4><p>Pada proses politropik tanpa gesekan dengan <code>n &lt; k</code>, kalor mengalir masuk saat ekspansi (<code>q &gt; 0</code>); bila proses berlangsung <strong>adiabatik</strong> namun memiliki <code>n &lt; k</code> saat ekspansi, maka ada gesekan dan <strong><code>s_gen &gt; 0</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>s_gen = Δs_sistem − ∫(δq / T_b)</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>Δs</code> sistem dari keadaan <code>1</code> dan <code>2</code>. 2. Hitung perpindahan kalor <code>q</code> dan bagi <code>T_b</code>. 3. Pastikan <code>s_gen ≥ 0</code> agar memenuhi Hukum Kedua.</p>
<h4>Contoh &amp; latihan</h4><p>Ekspansi adiabatik udara (<code>T_1 = 900 K, P_1 = 800 kPa</code>) ke <code>T_2 = 580 K, P_2 = 100 kPa</code> memberi <code>Δs = 1,005 ln(580/900) − 0,287 ln(100/800) = −0,441 + 0,597 = +0,156 kJ/(kg·K) = s_gen</code>. Latihan: mungkinkah <code>s_gen</code> negatif pada proses adiabatik? Jawaban: tidak mungkin.</p>
<h4>Batas Cakupan</h4><p>Konsep fundamental audit termodinamika (Hukum Kedua).</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan menuju efisiensi isentropik Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua proses <code>s_2 &gt; s_1</code> pasti menerima kalor dari luar.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Ekspansi dan Kompresi Adiabatik Multi-Tahap (Intercooling)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghematan kerja kompresor melalui pendinginan antar-tahap (<em>intercooling</em>) serta pemanasan ulang (<em>reheating</em>) pada turbin.</p>
<details>
<summary><h3>A. Mengapa Kompresi Multi-Tahap Menghemat Kerja?</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan keuntungan termodinamika menurunkan suhu gas di antara dua tahap kompresor menggunakan diagram <code>P-v</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan keuntungan termodinamika menurunkan suhu gas di antara dua tahap kompresor menggunakan diagram <code>P-v</code>.</p>
<h4>Poin bahasan</h4><p>Pada kompresor aliran tunak, kerja spesifik sebanding dengan luas <code>∫ v dP</code>. Pendinginan gas ke suhu awal <code>T_1</code> di antara tahap mengecilkan volume spesifik <strong><code>v</code></strong>, sehingga total luas <strong><code>∫ v dP</code></strong> berkurang tajam.</p>
<h4>Definisi &amp; notasi</h4><p><code>w_comp = ∫_1^2 v dP</code> (untuk proses internal reversibel) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gambar jalur kompresi satu tahap pada <code>P-v</code>. 2. Sisipkan garis isobarik pendinginan ke kiri menuju kurva isotermal <code>T_1</code>. 3. Amati area yang terhemat.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresi udara <code>100 → 900 kPa</code> dari <code>300 K</code> (<code>k = 1,4</code>): satu tahap butuh <strong><code>w = 263,4 kJ/kg</code></strong>, sedangkan dua tahap dengan <em>intercooling</em> sempurna (<code>P_int = 300 kPa</code>) hanya butuh <strong><code>2 × 111,2 = 222,4 kJ/kg</code></strong> (hemat <code>15,4%</code>!). Latihan: kurva ideal apa yang menjadi batas minimum kerja kompresi? Jawaban: kompresi isotermal (<code>n = 1</code>).</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan <em>intercooler</em> bebas jatuh tekanan pada model dasar.</p>
<h4>Keterkaitan</h4><p>Menerapkan proses politropik Bab 7–8 pada industri udara bertekanan.</p>
<h4>Kesalahan umum</h4><p>Mengira pendinginan antar-tahap mengurangi laju aliran massa gas.</p>
</details>
<details>
<summary><h3>B. Rasio Tekanan Optimal Antar-Tahap (<code>P_int = √(P_1 P_3)</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan tekanan antara optimal agar kerja total kompresor dua tahap maupun <code>N</code> tahap menjadi minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan tekanan antara optimal agar kerja total kompresor dua tahap maupun <code>N</code> tahap menjadi minimum.</p>
<h4>Poin bahasan</h4><p>Untuk kompresi <code>N</code> tahap dengan <em>intercooling</em> sempurna kembali ke <code>T_1</code> dan eksponen politropik <strong><code>n</code></strong> sama, kerja minimum dicapai saat <strong>rasio tekanan tiap tahap sama</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_int = √(P_1 P_3)</code> (2 tahap); <code>r_p,tahap = (P_akhir / P_awal)^(1/N)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio tekanan total <code>r_p,tot = P_akhir / P_awal</code>. 2. Tarik akar pangkat <code>N</code>. 3. Terapkan <code>r_p,tahap</code> identik pada setiap tahap.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menaikkan tekanan udara dari <code>1 bar</code> ke <code>64 bar</code> dengan <code>3</code> tahap: <strong><code>r_p,tahap = 64^(1/3) = 4</code></strong>, sehingga tekanan antara adalah <strong><code>4 bar</code></strong> dan <strong><code>16 bar</code></strong>. Latihan: berapa <code>P_int</code> untuk <code>2</code> tahap dari <code>1</code> ke <code>16 bar</code>? Jawaban: <code>√16 = 4 bar</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku bila semua tahap memiliki <code>T_masuk</code> dan <code>n</code> yang sama.</p>
<h4>Keterkaitan</h4><p>Dipakai pada desain kompresor gas dan turbin gas <em>intercooled</em>.</p>
<h4>Kesalahan umum</h4><p>Membagi selisih tekanan secara aritmetika (<code>(1+64)/2 = 32,5 bar</code>) alih-alih geometris.</p>
</details>
<details>
<summary><h3>C. Beban Kalor yang Harus Dibuang oleh <em>Intercooler</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan laju pelepasan kalor di penukar panas antar-tahap agar suhu kembali ke <code>T_1</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan laju pelepasan kalor di penukar panas antar-tahap agar suhu kembali ke <code>T_1</code>.</p>
<h4>Poin bahasan</h4><p>Setelah tahap pertama menaikkan suhu udara ke <code>T_2</code>, <em>intercooler</em> isobarik membuang energi sebesar <strong><code>Q̇_ic = ṁ c_p (T_2 − T_1)</code></strong> ke air pendingin atau udara sekitar.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q̇_ic = ṁ c_p (T_2 − T_1)</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>T_2</code> keluar tahap 1. 2. Gunakan <code>ΔT = T_2 − T_1</code>. 3. Kalikan dengan <code>ṁ c_p</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>ṁ = 2 kg/s</code>, <code>T_1 = 300 K</code>, dan <code>T_2 = 410,6 K</code> (<code>P_int = 300 kPa</code>), beban kalor <em>intercooler</em> adalah <strong><code>Q̇_ic = 2 × 1,005 × 110,6 = 222,3 kW</code></strong>. Latihan: mengapa angka ini hampir sama dengan kerja kompresor <code>222,3 kW</code>? Jawaban: pada aliran tunak adiabatik, <code>w = c_p (T_2 − T_1)</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas dimensi sirip atau <em>fouling factor</em> penukar panas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan proses isobarik Bab 5 ke kompresor bertahap.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>c_v</code> untuk menghitung beban kalor <em>intercooler</em> aliran terbuka.</p>
</details>
<details>
<summary><h3>D. Ekspansi Multi-Tahap dengan Pemanasan Ulang (<em>Reheating</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung tambahan daya turbin gas bila gas dipanaskan ulang ke <code>T_max</code> di antara dua tahap ekspansi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tambahan daya turbin gas bila gas dipanaskan ulang ke <code>T_max</code> di antara dua tahap ekspansi.</p>
<h4>Poin bahasan</h4><p>Kebalikan dari <em>intercooling</em>, <em>reheating</em> pada turbin menaikkan suhu dan volume spesifik <strong><code>v</code></strong> sebelum tahap kedua sehingga memperbesar <strong><code>∫ v dP</code></strong> keluaran kerja turbin.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_int,opt = √(P_tinggi P_rendah)</code> untuk ekspansi 2 tahap identik (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan tekanan optimal <code>P_int</code>. 2. Hitung kerja ekspansi kedua tahap secara terpisah. 3. Jumlahkan total kerja turbin.</p>
<h4>Contoh &amp; latihan</h4><p>Udara (<code>k = 1,4</code>) diekspansi dari <code>1200 K, 900 kPa</code> ke <code>100 kPa</code>: <code>1</code> tahap menghasilkan <code>561,9 kJ/kg</code>, sedangkan <code>2</code> tahap dengan <em>reheat</em> ke <code>1200 K</code> di <code>300 kPa</code> menghasilkan <strong><code>2 × 324,8 = 649,6 kJ/kg</code></strong> (naik <code>15,6%</code>). Latihan: apakah <em>reheat</em> menaikkan efisiensi termal tanpa <em>regenerator</em>? Jawaban: biasanya sedikit turun karena suhu gas buang meningkat.</p>
<h4>Batas Cakupan</h4><p>Analisis pengantar sebelum siklus Brayton Bab 16.</p>
<h4>Keterkaitan</h4><p>Pasangan simetris dari <em>intercooling</em>.</p>
<h4>Kesalahan umum</h4><p>Mengira <em>reheating</em> selalu menaikkan efisiensi siklus turbin gas sederhana.</p>
</details>
<details>
<summary><h3>E. Pengaruh Efisiensi Isentropik terhadap Suhu Keluar Multi-Tahap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengoreksi suhu keluar tiap tahap akibat rugi-rugi aerodinamika kompresor atau turbin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengoreksi suhu keluar tiap tahap akibat rugi-rugi aerodinamika kompresor atau turbin.</p>
<h4>Poin bahasan</h4><p>Pada kompresor aktual dengan efisiensi isentropik <code>η_C &lt; 1</code>, suhu keluar <code>T_2a</code> selalu lebih tinggi dari <code>T_2s</code>, yang berarti beban <em>intercooler</em> sekaligus kerja aktual meningkat sebesar <strong><code>1 / η_C</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_2a = T_1 + (T_2s − T_1) / η_C</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>T_2s</code> isentropik. 2. Bagi kenaikan suhu dengan <code>η_C</code>. 3. Hitung ulang beban <em>intercooler</em> memakai <code>T_2a</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tahap 1 (<code>T_1 = 300 K</code>, <code>T_2s = 410,6 K</code>), jika <code>η_C = 0,80</code>: <strong><code>T_2a = 300 + 110,6/0,80 = 438,3 K</code></strong>. Beban <em>intercooler</em> naik <code>25%</code> dibanding kasus ideal! Latihan: mengapa <code>η_C</code> memengaruhi tahap 2 hanya bila <em>intercooling</em> tidak sempurna? Jawaban: karena <em>intercooling</em> sempurna mereset suhu masuk tahap 2 kembali ke <code>T_1</code>.</p>
<h4>Batas Cakupan</h4><p>Definisi efisiensi isentropik lebih rinci dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju analisis perangkat aliran tunak nyata.</p>
<h4>Kesalahan umum</h4><p>Mengalikan <code>ΔT_s</code> dengan <code>η_C</code> (membuat kerja kompresor aktual lebih kecil dari ideal).</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Sistem Terbuka: Nosel, Difuser, Turbin, dan Kompresor Gas Ideal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hukum kekekalan energi dan efisiensi isentropik pada komponen aliran tunak utama bermedium gas ideal.</p>
<details>
<summary><h3>A. Nosel Gas Ideal Subsonik dan Kecepatan Keluar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kecepatan keluar gas ideal dari nosel adiabatik menggunakan penurunan entalpi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kecepatan keluar gas ideal dari nosel adiabatik menggunakan penurunan entalpi.</p>
<h4>Poin bahasan</h4><p>Nosel mempercepat gas dengan mengorbankan tekanan dan suhu. Pada aliran tunak adiabatik tanpa kerja poros, <strong><code>h_1 + V_1^2/2 = h_2 + V_2^2/2</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>V_2 = √(V_1^2 + 2 c_p (T_1 − T_2))</code> (<code>c_p</code> dalam <code>J/kg·K</code>) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Konversi <code>c_p</code> dari <code>kJ/kg·K</code> ke <strong><code>J/kg·K</code></strong> (kalikan <code>1000</code>). 2. Hitung <code>ΔT = T_1 − T_2</code>. 3. Ambil akar kuadrat hasil energi kinetik.</p>
<h4>Contoh &amp; latihan</h4><p>Udara (<code>c_p = 1005 J/kg·K</code>) masuk nosel dengan <code>V_1 = 20 m/s</code>, <code>T_1 = 500 K</code> dan keluar pada <code>T_2 = 420 K</code>: <strong><code>V_2 = √(400 + 2×1005×80) = 401,5 m/s</code></strong>. Latihan: berapa galat bila <code>V_1 = 20 m/s</code> diabaikan? Jawaban: <code>V_2 = 401,0 m/s</code> (galat hanya <code>0,12%</code>).</p>
<h4>Batas Cakupan</h4><p>Khusus aliran 1D; analisis <em>choked flow</em> (<code>M = 1</code>) dirinci di mekanika fluida kompresibel.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pemodelan <em>jet propulsion</em> dan nosel turbin.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan <code>1000</code> saat memakai <code>c_p = 1,005 kJ/kg·K</code> di dalam rumus kecepatan.</p>
</details>
<details>
<summary><h3>B. Difuser Gas Ideal dan Kenaikan Tekanan (<em>Pressure Recovery</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan suhu dan tekanan keluar difuser yang memperlambat aliran gas berkecepatan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan suhu dan tekanan keluar difuser yang memperlambat aliran gas berkecepatan tinggi.</p>
<h4>Poin bahasan</h4><p>Difuser adalah kebalikan nosel: memperlambat gas untuk menaikkan suhu statis <strong><code>T_2</code></strong> dan tekanan <strong><code>P_2</code></strong>. Suhu akhir ketika kecepatan turun ke nol disebut <strong>suhu stagnasi <code>T_0</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_2 = T_1 + (V_1^2 − V_2^2)/(2 c_p)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>c_p</code> dalam <code>J/kg·K</code>. 2. Hitung kenaikan suhu <code>ΔT = (V_1^2 − V_2^2)/(2 c_p)</code>. 3. Jika adiabatik isentropik, hitung <code>P_2 = P_1 (T_2/T_1)^(k/(k−1))</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara <code>250 m/s</code> pada <code>220 K, 30 kPa</code> masuk difuser pesawat hingga keluar di <code>50 m/s</code>: <code>ΔT = (62500−2500)/2010 = 29,85 K</code>, sehingga <strong><code>T_2 = 249,9 K</code></strong>. Jika isentropik (<code>k = 1,4</code>): <strong><code>P_2 = 30 × (249,9/220)^3,5 = 46,9 kPa</code></strong>. Latihan: ke mana hilangnya energi kinetik? Jawaban: berubah menjadi entalpi statis.</p>
<h4>Batas Cakupan</h4><p>Model 1D; rugi gelombang kejut supersonik di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Dasar <em>inlet</em> mesin jet dan difuser kompresor sentrifugal.</p>
<h4>Kesalahan umum</h4><p>Menghitung difuser dengan asumsi <code>T_2 &lt; T_1</code>.</p>
</details>
<details>
<summary><h3>C. Turbin Gas Ideal dan Efisiensi Isentropik (<code>η_T</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan daya poros aktual turbin gas menggunakan efisiensi isentropik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan daya poros aktual turbin gas menggunakan efisiensi isentropik.</p>
<h4>Poin bahasan</h4><p>Turbin mengekspansi gas bertekanan tinggi untuk menghasilkan daya poros <strong><code>Ẇ_T</code></strong>. Efisiensi isentropik membandingkan kerja aktual terhadap kerja isentropik pada rasio tekanan yang sama.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_T = (T_1 − T_2a) / (T_1 − T_2s)</code> (kalor jenis konstan) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>T_2s = T_1 (P_2/P_1)^((k−1)/k)</code>. 2. Kalikan penurunan suhu isentropik dengan <code>η_T</code>. 3. Hitung <code>Ẇ_T = ṁ c_p (T_1 − T_2a)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Gas buang (<code>c_p = 1,15</code>, <code>k = 1,33</code>) masuk turbin <code>1400 K, 1200 kPa</code> dan keluar <code>100 kPa</code> (<code>η_T = 0,88</code>): <code>T_2s = 1400 × (1/12)^0,248 = 755,8 K</code>, sehingga <strong><code>T_2a = 1400 − 0,88(644,2) = 833,1 K</code></strong>. Daya untuk <code>10 kg/s</code> adalah <strong><code>6,52 MW</code></strong>. Latihan: apakah <code>T_2a</code> lebih panas atau lebih dingin dari <code>T_2s</code>? Jawaban: lebih panas karena rugi gesekan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas aerodinamika sudu turbin secara rinci.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada siklus Brayton Bab 16.</p>
<h4>Kesalahan umum</h4><p>Membagi <code>(T_1 − T_2s)</code> dengan <code>η_T</code> sehingga efisiensi turbin seolah melampaui <code>100%</code>.</p>
</details>
<details>
<summary><h3>D. Kompresor Gas Ideal dan Efisiensi Isentropik (<code>η_C</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kebutuhan daya aktual kompresor gas menggunakan efisiensi isentropik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kebutuhan daya aktual kompresor gas menggunakan efisiensi isentropik.</p>
<h4>Poin bahasan</h4><p>Kompresor memerlukan daya luar <strong><code>Ẇ_C</code></strong> untuk menaikkan tekanan gas. Rugi-rugi gesekan memaksa kerja aktual lebih besar daripada kerja isentropik, sehingga <strong><code>η_C = w_s / w_a</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_C = (T_2s − T_1) / (T_2a − T_1)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>T_2s = T_1 (P_2/P_1)^((k−1)/k)</code>. 2. Hitung <code>T_2a = T_1 + (T_2s − T_1)/η_C</code>. 3. Hitung <code>Ẇ_C = ṁ c_p (T_2a − T_1)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara (<code>k = 1,4</code>) <code>300 K, 100 kPa</code> dikompresi ke <code>600 kPa</code> (<code>r_p = 6</code>) dengan <code>η_C = 0,82</code>: <code>T_2s = 300 × 6^0,2857 = 500,6 K</code>, sehingga <strong><code>T_2a = 300 + 200,6/0,82 = 544,6 K</code></strong>. Kerja aktual: <strong><code>245,8 kJ/kg</code></strong>. Latihan: berapa daya untuk <code>8 kg/s</code>? Jawaban: <code>1,97 MW</code>.</p>
<h4>Batas Cakupan</h4><p>Asumsi kompresor adiabatik; pendinginan <em>intercooler</em> ada di Bab 12.</p>
<h4>Keterkaitan</h4><p>Pasangan langsung dengan turbin Bab 13/C pada mesin turbin gas.</p>
<h4>Kesalahan umum</h4><p>Menggunakan definisi <code>η_C = w_a / w_s</code> yang tertukar dengan definisi turbin.</p>
</details>
<details>
<summary><h3>E. Efek <em>Throttling</em> (Joule–Thomson) pada Gas Ideal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuktikan bahwa katup pencekik (<em>throttling</em>) tidak mengubah suhu gas ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa katup pencekik (<em>throttling</em>) tidak mengubah suhu gas ideal.</p>
<h4>Poin bahasan</h4><p>Pada gas ideal, entalpi <strong><code>h</code></strong> semata-mata fungsi suhu (<code>h = h(T)</code>). Karena proses <em>throttling</em> bersifat isentalpik (<strong><code>h_2 = h_1</code></strong>), maka suhu gas ideal keluar katup <strong>tidak berubah</strong> (<code>T_2 = T_1</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>μ_JT = (∂T / ∂P)_h = 0</code> (eksak untuk gas ideal) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ingat <code>h_2 = h_1</code> pada katup adiabatik. 2. Karena <code>dh = c_p dT</code>, maka <code>T_2 = T_1</code>. 3. Namun entropi tetap naik: <code>Δs = −R ln(P_2/P_1) &gt; 0</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara (<code>R = 0,287</code>) dicekik dari <code>600 kPa, 300 K</code> ke <code>100 kPa</code>: suhu tetap <strong><code>300 K</code></strong>, tetapi <strong><code>Δs = −0,287 ln(1/6) = +0,514 kJ/(kg·K)</code></strong>! Latihan: mengapa gas refrigeran nyata justru mendingin saat dicekik? Jawaban: karena <code>μ_JT &gt; 0</code> akibat gaya tarik antar-molekul.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku pada gas nyata dekat kubah jenuh (Buku 63).</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas fundamental model gas ideal dibanding gas nyata.</p>
<h4>Kesalahan umum</h4><p>Mengira <em>throttling</em> menurunkan suhu gas ideal seperti ekspansi turbin.</p>
</details>
<details>
<summary><h3>F. Ruang Pencampur dan Penukar Kalor Gas Ideal Adiabatik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung suhu akhir pada ruang pencampuran dua aliran udara atau penukar kalor gas-ke-gas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung suhu akhir pada ruang pencampuran dua aliran udara atau penukar kalor gas-ke-gas.</p>
<h4>Poin bahasan</h4><p>Pada penukar kalor gas-ke-gas adiabatik tanpa kerja poros, aliran panas melepas entalpi tepat sebesar yang diserap aliran dingin: <strong><code>ṁ_h c_p,h (T_h1 − T_h2) = ṁ_c c_p,c (T_c2 − T_c1)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_c2 = T_c1 + [C_h / C_c] (T_h1 − T_h2)</code> dengan <code>C = ṁ c_p</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kapasitas panas aliran <code>C_h</code> dan <code>C_c</code>. 2. Terapkan neraca entalpi total. 3. Pastikan <code>T_c2 ≤ T_h1</code> agar tidak melanggar Hukum Kedua.</p>
<h4>Contoh &amp; latihan</h4><p>Gas panas (<code>2 kg/s</code>, <code>c_p = 1,10</code>, <code>T_h1 = 700 K</code>) mendingin ke <code>450 K</code> sambil memanaskan udara (<code>3 kg/s</code>, <code>c_p = 1,005</code>, <code>T_c1 = 300 K</code>): <code>Q̇ = 2×1,10×250 = 550 kW</code>, sehingga <strong><code>T_c2 = 300 + 550/(3×1,005) = 482,4 K</code></strong>. Latihan: apakah <code>T_c2 = 482,4 K &gt; T_h2 = 450 K</code> mungkin terjadi? Jawaban: ya, pada penukar kalor aliran berlawanan (<em>counter-flow</em>).</p>
<h4>Batas Cakupan</h4><p>Analisis termodinamika global; efektivitas <code>ε-NTU</code> dibahas pada Perpindahan Panas.</p>
<h4>Keterkaitan</h4><p>Melengkapi perangkat aliran tunak Bab 13 untuk regenerator Bab 16.</p>
<h4>Kesalahan umum</h4><p>Mengira suhu keluar udara dingin tidak boleh melampaui suhu keluar gas panas pada <em>counter-flow</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Kalor Jenis Bergantung Suhu dan Fungsi Gas Ideal (Tabel Udara)</h2></summary>
<p><strong>Catatan:</strong> Bab ini meningkatkan akurasi pemodelan pada rentang suhu lebar (<code>300–2000 K</code>) memakai polinomial <code>c_p(T)</code> dan tabel udara.</p>
<details>
<summary><h3>A. Polinomial Empiris <code>c̄_p(T)</code> dan Integrasi Energi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung perubahan entalpi <code>Δh</code> dan energi dalam <code>Δu</code> ketika kalor jenis berubah tajam terhadap suhu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan entalpi <code>Δh</code> dan energi dalam <code>Δu</code> ketika kalor jenis berubah tajam terhadap suhu.</p>
<h4>Poin bahasan</h4><p>Pada rentang <code>300–1500 K</code>, eksitasi mode vibrasi menaikkan <strong><code>c_p</code></strong> udara sekitar <code>~20%</code> (<code>1,005 → 1,21 kJ/kg·K</code>). Karena itu <code>Δh</code> dihitung dengan mengintegrasikan polinomial <strong><code>c_p(T)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>c̄_p(T) = a + bT + cT^2 + dT^3</code>; <code>Δh = ∫_{T_1}^{T_2} c_p(T) dT</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Integralkan tiap suku polinomial terhadap <code>T</code>. 2. Evaluasi di batas atas <code>T_2</code> dan bawah <code>T_1</code>. 3. Gunakan <code>Δu = Δh − R(T_2 − T_1)</code> bila dibutuhkan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk udara dari <code>300 K</code> ke <code>1200 K</code>, memakai <code>c_p,300 = 1,005</code> memberi <code>Δh = 904,5 kJ/kg</code>, sedangkan integrasi polinomial (atau tabel) memberi <strong><code>977,4 kJ/kg</code></strong> (selisih <code>8,1%</code>!). Latihan: mengapa <code>c_p</code> rata-rata <code>c_p(T_avg)</code> jauh lebih baik dari <code>c_p(300 K)</code>? Jawaban: karena <code>c_p</code> naik hampir linier di rentang tengah.</p>
<h4>Batas Cakupan</h4><p>Koefisien polinomial spesifik tiap gas merujuk lampiran tabel termodinamika.</p>
<h4>Keterkaitan</h4><p>Menghilangkan galat asumsi <em>cold-air standard</em> pada suhu tinggi.</p>
<h4>Kesalahan umum</h4><p>Memakai nilai <code>c_p</code> pada suhu ruangan <code>300 K</code> untuk gas buang <code>1500 K</code>.</p>
</details>
<details>
<summary><h3>B. Pembacaan Tabel Sifat Gas Ideal (<code>u</code>, <code>h</code>, <code>s°</code>, <code>P_r</code>, <code>v_r</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengekstrak energi dalam, entalpi, dan fungsi entropi dari tabel udara standar secara efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengekstrak energi dalam, entalpi, dan fungsi entropi dari tabel udara standar secara efisien.</p>
<h4>Poin bahasan</h4><p>Tabel udara gas ideal merangkum integral <code>u(T)</code>, <code>h(T)</code>, dan <strong><code>s°(T)</code></strong> terhadap suhu <code>T</code> dalam kelvin, membebaskan insinyur dari integrasi polinomial manual.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δh = h(T_2) − h(T_1)</code>; <code>Δs = s°(T_2) − s°(T_1) − R ln(P_2/P_1)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masuk dengan suhu <code>T</code> dalam kelvin. 2. Lakukan interpolasi linier bila <code>T</code> berada di antara dua baris. 3. Ambil <code>P_r</code> atau <code>v_r</code> hanya bila proses isentropik.</p>
<h4>Contoh &amp; latihan</h4><p>Dari <code>T_1 = 300 K</code> (<code>h_1 = 300,19 kJ/kg</code>) ke <code>T_2 = 1000 K</code> (<code>h_2 = 1046,04 kJ/kg</code>): <strong><code>Δh = 745,85 kJ/kg</code></strong>. Latihan: hitung <code>Δu</code> pada rentang yang sama memakai <code>R = 0,287</code>. Jawaban: <code>745,85 − 0,287(700) = 544,95 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada tekanan rendah-menengah di mana <code>Z ≈ 1</code>.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan akurasi seluruh perhitungan Bab 11–16.</p>
<h4>Kesalahan umum</h4><p>Memasukkan suhu dalam <code>°C</code> saat membuka tabel yang berindeks kelvin.</p>
</details>
<details>
<summary><h3>C. Pendekatan <em>Cold-Air Standard</em> vs <em>Air-Standard</em> Variabel</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan trade-off kecepatan dan ketelitian antara <code>c_p</code> konstan pada <code>25 °C</code> dan tabel udara variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan trade-off kecepatan dan ketelitian antara <code>c_p</code> konstan pada <code>25 °C</code> dan tabel udara variabel.</p>
<h4>Poin bahasan</h4><p>Asumsi <em>cold-air standard</em> menetapkan <code>c_p = 1,005 kJ/(kg·K)</code> dan <code>k = 1,4</code> untuk seluruh siklus. Metode ini sangat cepat untuk pemahaman kualitatif tetapi melebih-lebihkan efisiensi siklus daya.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δh_rata = c_p(T_avg) · (T_2 − T_1)</code> sebagai kompromi cepat (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Estimasi suhu rata-rata <code>T_avg = (T_1 + T_2)/2</code>. 2. Evaluasi <code>c_p</code> dan <code>k</code> pada <code>T_avg</code>. 3. Bandingkan hasil dengan tabel variabel penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rasio kompresi <code>r = 8</code> (<code>T_1 = 300 K</code>), <em>cold-air</em> (<code>k = 1,4</code>) memberi efisiensi Otto <strong><code>56,5%</code></strong>, sedangkan tabel udara variabel (suhu puncak tinggi di mana <code>k</code> turun ke <code>~1,33</code>) memberi sekitar <strong><code>52–53%</code></strong>. Latihan: mengapa <code>k</code> mengecil saat suhu naik? Jawaban: karena <code>c_v</code> naik dan rasio <code>(c_v + R)/c_v</code> mendekati <code>1</code>.</p>
<h4>Batas Cakupan</h4><p>Pemilihan metode bergantung pada tahap desain (sketsa awal vs verifikasi).</p>
<h4>Keterkaitan</h4><p>Memberi pedoman kapan tabel udara wajib dipakai pada Bab 15–16.</p>
<h4>Kesalahan umum</h4><p>Melaporkan efisiensi <em>cold-air standard</em> sebagai target performa mesin nyata.</p>
</details>
<details>
<summary><h3>D. Ketergantungan Eksponen Isentropik <code>k(T)</code> terhadap Suhu</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis bagaimana turunnya <code>k(T)</code> dari <code>1,40</code> ke <code>1,30</code> memengaruhi suhu puncak kompresi dan ekspansi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis bagaimana turunnya <code>k(T)</code> dari <code>1,40</code> ke <code>1,30</code> memengaruhi suhu puncak kompresi dan ekspansi.</p>
<h4>Poin bahasan</h4><p>Saat suhu udara naik dari <code>300 K</code> ke <code>1600 K</code>, <code>k = 1 + R/c_v(T)</code> turun bertahap dari <strong><code>1,40</code></strong> menuju <strong><code>1,30</code></strong>. Pada gas buang pembakaran kaya <code>CO_2/H_2O</code>, <code>k</code> bahkan dapat menyentuh <code>1,28</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>k(T) = c_p(T) / [c_p(T) − R]</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>c_p(T)</code> pada suhu operasi. 2. Kurangi dengan <code>R</code> untuk memperoleh <code>c_v(T)</code>. 3. Bagi <code>c_p(T)</code> dengan <code>c_v(T)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>1500 K</code>, udara memiliki <code>c_p ≈ 1,210 kJ/(kg·K)</code> dan <code>R = 0,287</code>, sehingga <code>c_v = 0,923</code> dan <strong><code>k = 1,210 / 0,923 = 1,311</code></strong>. Latihan: apakah gas <code>k = 1,31</code> memanas lebih tinggi atau lebih rendah saat dikompresi? Jawaban: lebih rendah karena eksponen <code>(k−1)/k</code> mengecil.</p>
<h4>Batas Cakupan</h4><p>Khusus gas ideal non-reaktif.</p>
<h4>Keterkaitan</h4><p>Menjelaskan selisih angka antara kompresor udara dingin dan turbin gas panas.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>k = 1,40</code> untuk proses ekspansi turbin gas bersuhu <code>1400 K</code>.</p>
</details>
<details>
<summary><h3>E. Persamaan Interpolasi Energi untuk Campuran pada Suhu Tinggi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung perubahan entalpi campuran gas pembakaran dengan menggabungkan tabel gas individu (<code>N_2, O_2, CO_2, H_2O</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan entalpi campuran gas pembakaran dengan menggabungkan tabel gas individu (<code>N_2, O_2, CO_2, H_2O</code>).</p>
<h4>Poin bahasan</h4><p>Untuk akurasi tinggi pada analisis pembakaran atau turbin gas, <strong><code>Δh_campuran</code></strong> dihitung dengan menjumlahkan <code>Δh_i(T_1 → T_2)</code> masing-masing komponen berdasarkan fraksi massa atau molnya.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δh̄_m = Σ y_i [h̄_i(T_2) − h̄_i(T_1)]</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>h̄_i</code> di <code>T_1</code> dan <code>T_2</code> untuk setiap spesies. 2. Hitung selisih <code>Δh̄_i</code>. 3. Timbang dengan fraksi mol <code>y_i</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>0,8 N_2 + 0,2 CO_2</code> dipanaskan <code>300 → 1000 K</code>: <code>Δh̄_N2 ≈ 21.460 kJ/kmol</code>, <code>Δh̄_CO2 ≈ 33.400 kJ/kmol</code>, sehingga <strong><code>Δh̄_m = 0,8(21.460) + 0,2(33.400) = 23.848 kJ/kmol</code></strong>. Latihan: mengapa <code>CO_2</code> menyerap kalor <code>56%</code> lebih banyak per mol? Jawaban: karena molekul triatomik memiliki lebih banyak mode vibrasi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kalor pembentukan reaksi (Buku 69–71).</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan sifat termal gas ideal sebelum masuk ke siklus mesin Bab 15–16.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan kenaikan <code>c_p</code> antara molekul diatomik dan triatomik.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Analisis Udara-Standar untuk Siklus Otto dan Diesel (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan proses isokorik, isobarik, dan isentropik ke dalam model siklus motor bakar torak.</p>
<details>
<summary><h3>A. Empat Proses Siklus Otto Ideal (Bensin)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan langkah hisap, kompresi, pembakaran isokorik, ekspansi, dan buang ke dalam diagram <code>P-v</code> dan <code>T-s</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan langkah hisap, kompresi, pembakaran isokorik, ekspansi, dan buang ke dalam diagram <code>P-v</code> dan <code>T-s</code>.</p>
<h4>Poin bahasan</h4><p>Siklus Otto ideal memodelkan motor bensin melalui dua proses <strong>isentropik</strong> (kompresi <code>1–2</code>, ekspansi <code>3–4</code>) dan dua proses <strong>isokorik</strong> (pemasukan kalor <code>2–3</code>, pembuangan kalor <code>4–1</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>r = V_1 / V_2</code> (rasio kompresi); <code>q_in = c_v (T_3 − T_2)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>T_2 = T_1 r^(k−1)</code>. 2. Cari <code>T_3 = T_2 + q_in/c_v</code>. 3. Hitung <code>T_4 = T_3 / r^(k−1)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>r = 9</code>, <code>k = 1,4</code>, <code>T_1 = 300 K</code>, dan <code>q_in = 1200 kJ/kg</code> (<code>c_v = 0,718</code>): <code>T_2 = 300 × 9^0,4 = 722,5 K</code>, <strong><code>T_3 = 722,5 + 1671 = 2394 K</code></strong>, dan <code>T_4 = 994 K</code>. Latihan: mengapa <code>P_3</code> sangat tinggi? Jawaban: karena kalor masuk pada volume konstan (<code>V_2</code> kecil).</p>
<h4>Batas Cakupan</h4><p>Model udara-standar; analisis motor bakar rinci ada pada mata kuliah Motor Bakar.</p>
<h4>Keterkaitan</h4><p>Aplikasi langsung proses isokorik Bab 4 dan isentropik Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>q_in</code> pada siklus Otto menggunakan <code>c_p</code> alih-alih <code>c_v</code>.</p>
</details>
<details>
<summary><h3>B. Efisiensi Termal Siklus Otto dan Batas <em>Knocking</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan rumus efisiensi <code>η_Otto</code> dan menjelaskan mengapa rasio kompresi mesin bensin dibatasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan rumus efisiensi <code>η_Otto</code> dan menjelaskan mengapa rasio kompresi mesin bensin dibatasi.</p>
<h4>Poin bahasan</h4><p>Efisiensi siklus Otto ideal hanya bergantung pada rasio kompresi <strong><code>r</code></strong> dan rasio kalor jenis <strong><code>k</code></strong>: semakin tinggi <code>r</code>, semakin besar efisiensi, tetapi risiko <em>auto-ignition</em> (<em>knocking</em>) membatasinya di <code>r ≈ 8–12</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_Otto = 1 − 1 / r^(k−1)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masukkan <code>r</code> dan <code>k = 1,4</code>. 2. Evaluasi <code>1 − r^(−0,4)</code>. 3. Bandingkan efisiensi pada <code>r = 8</code> vs <code>r = 12</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>k = 1,4</code>: pada <code>r = 8</code> diperoleh <strong><code>η_Otto = 56,5%</code></strong>, sedangkan pada <code>r = 10</code> diperoleh <strong><code>60,2%</code></strong> dan pada <code>r = 12</code> diperoleh <strong><code>63,0%</code></strong>. Latihan: mengapa laju kenaikan efisiensi melambat pada <code>r</code> besar? Jawaban: karena turunan kurva <code>1 − r^(−0,4)</code> semakin landai.</p>
<h4>Batas Cakupan</h4><p>Efisiensi mesin nyata jauh lebih rendah (<code>25–38%</code>) akibat gesekan dan rugi kalor.</p>
<h4>Keterkaitan</h4><p>Menunjukkan dampak langsung nilai <code>k</code> terhadap performa mesin.</p>
<h4>Kesalahan umum</h4><p>Mengira efisiensi siklus Otto bergantung pada jumlah kalor masuk <code>q_in</code>.</p>
</details>
<details>
<summary><h3>C. Empat Proses Siklus Diesel Ideal dan Rasio <em>Cut-off</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan pemasukan kalor <strong>isobarik</strong> (<code>2–3</code>) pada motor Diesel dibandingkan isokorik pada motor Otto.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan pemasukan kalor <strong>isobarik</strong> (<code>2–3</code>) pada motor Diesel dibandingkan isokorik pada motor Otto.</p>
<h4>Poin bahasan</h4><p>Pada siklus Diesel, bahan bakar disemprotkan ke udara terkompresi sangat panas (<code>r = 15–22</code>) sehingga kalor masuk pada <strong>tekanan konstan</strong> dari <code>V_2</code> hingga <code>V_3</code>. Rasio <strong><code>r_c = V_3 / V_2</code></strong> disebut <em>cut-off ratio</em>.</p>
<h4>Definisi &amp; notasi</h4><p><code>r_c = V_3 / V_2 = T_3 / T_2</code>; <code>q_in = c_p (T_3 − T_2)</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>T_2 = T_1 r^(k−1)</code>. 2. Cari <code>T_3 = r_c · T_2</code>. 3. Hitung <code>q_in = c_p (T_3 − T_2)</code> dan <code>T_4 = T_3 (r_c/r)^(k−1)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Mesin Diesel dengan <code>r = 18</code>, <code>r_c = 2</code>, <code>T_1 = 300 K</code>, <code>k = 1,4</code>: <code>T_2 = 300 × 18^0,4 = 953,3 K</code>, <strong><code>T_3 = 1906,6 K</code></strong>, dan <code>T_4 = 791,4 K</code>. Latihan: berapa <code>q_in</code>? Jawaban: <code>1,005 × 953,3 = 958,1 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Model pengantar; siklus Dual (gabungan) hanya disebut sebagai pengembangan.</p>
<h4>Keterkaitan</h4><p>Aplikasi proses isobarik Bab 5 dan isentropik Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>c_v</code> untuk menghitung <code>q_in</code> pada siklus Diesel ideal.</p>
</details>
<details>
<summary><h3>D. Perbandingan Efisiensi Otto vs Diesel</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan paradoks mengapa Diesel lebih efisien di dunia nyata meskipun <code>η_Otto &gt; η_Diesel</code> pada <code>r</code> sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan paradoks mengapa Diesel lebih efisien di dunia nyata meskipun <code>η_Otto &gt; η_Diesel</code> pada <code>r</code> sama.</p>
<h4>Poin bahasan</h4><p>Pada rasio kompresi <strong><code>r</code></strong> yang sama, siklus Otto selalu lebih efisien daripada Diesel karena faktor <strong><code>[(r_c^k − 1)/(k(r_c − 1))] &gt; 1</code></strong>. Namun di praktik, Diesel mampu berjalan pada <code>r = 18–22</code> tanpa <em>knocking</em>, mengungguli bensin (<code>r ≈ 10</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>η_Diesel = 1 − (1 / r^(k−1)) · [(r_c^k − 1) / (k(r_c − 1))]</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung faktor koreksi <code>r_c</code>. 2. Evaluasi <code>η_Diesel</code> pada <code>r = 18, r_c = 2</code>. 3. Bandingkan dengan <code>η_Otto</code> pada <code>r = 10</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>r = 18</code>, <code>r_c = 2</code>, <code>k = 1,4</code>: faktor <code>r_c</code> bernilai <code>(2^1,4 − 1)/(1,4×1) = 1,171</code>, sehingga <strong><code>η_Diesel = 1 − (1/3,178)×1,171 = 63,2%</code></strong> (melampaui Otto <code>r = 10</code> sebesar <code>60,2%</code>!). Latihan: menjadi apakah <code>η_Diesel</code> jika <code>r_c → 1</code>? Jawaban: sama persis dengan <code>η_Otto</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus model udara-standar dingin.</p>
<h4>Keterkaitan</h4><p>Melatih analisis komparatif berbasis parameter tak berdimensi.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan Otto selalu lebih efisien dari Diesel dalam aplikasi kendaraan nyata.</p>
</details>
<details>
<summary><h3>E. Tekanan Efektif Rata-Rata (<em>Mean Effective Pressure</em>, MEP)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung ukuran kerja bersih per satuan volume langkah silinder sebagai metrik kepadatan daya mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ukuran kerja bersih per satuan volume langkah silinder sebagai metrik kepadatan daya mesin.</p>
<h4>Poin bahasan</h4><p><strong>Mean Effective Pressure (MEP)</strong> adalah tekanan konstan fiktif yang bila bekerja sepanjang volume langkah <code>V_1 − V_2</code> menghasilkan kerja bersih <strong><code>W_net</code></strong> yang sama dengan siklus penuh.</p>
<h4>Definisi &amp; notasi</h4><p><code>MEP = w_net / (v_1 − v_2)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>w_net = η · q_in</code>. 2. Hitung <code>v_1 = R T_1 / P_1</code> dan <code>v_2 = v_1 / r</code>. 3. Bagi <code>w_net</code> dengan <code>(v_1 − v_2)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dari siklus Otto Bab 15/A (<code>r = 9</code>, <code>η = 58,5%</code>, <code>q_in = 1200 kJ/kg</code>, <code>P_1 = 100 kPa</code>, <code>T_1 = 300 K</code>): <code>w_net = 702 kJ/kg</code>, <code>v_1 = 0,861 m³/kg</code>, <code>v_1 − v_2 = 0,765 m³/kg</code>, sehingga <strong><code>MEP = 702/0,765 = 917 kPa</code></strong>. Latihan: apa arti fisis MEP lebih tinggi? Jawaban: torsi dan daya lebih besar untuk ukuran mesin sama.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup <em>brake MEP</em> (BMEP) akibat gesekan mekanis.</p>
<h4>Keterkaitan</h4><p>Metrik kunci evaluasi siklus motor torak.</p>
<h4>Kesalahan umum</h4><p>Membagi <code>w_net</code> dengan <code>v_1</code> total alih-alih volume langkah <code>(v_1 − v_2)</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Analisis Udara-Standar untuk Siklus Brayton (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan mesin turbin gas pembangkit listrik maupun propulsi jet melalui siklus Brayton ideal dan regenerasi.</p>
<details>
<summary><h3>A. Siklus Brayton Ideal dan Rasio Tekanan (<code>r_p</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan empat komponen aliran tunak turbin gas: kompresor, ruang bakar, turbin, dan pembuangan isobarik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan empat komponen aliran tunak turbin gas: kompresor, ruang bakar, turbin, dan pembuangan isobarik.</p>
<h4>Poin bahasan</h4><p>Siklus Brayton ideal terdiri dari kompresi isentropik (<code>1–2</code>), pemasukan kalor <strong>isobarik</strong> (<code>2–3</code>), ekspansi isentropik (<code>3–4</code>), dan pelepasan kalor isobarik (<code>4–1</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>r_p = P_2 / P_1</code>; <code>η_Brayton = 1 − 1 / r_p^((k−1)/k)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan rasio tekanan <code>r_p</code>. 2. Hitung <code>T_2 = T_1 r_p^((k−1)/k)</code> dan <code>T_4 = T_3 / r_p^((k−1)/k)</code>. 3. Evaluasi <code>η_Brayton</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>r_p = 10</code> dan <code>k = 1,4</code>: <code>r_p^0,2857 = 1,931</code>, sehingga <strong><code>η_Brayton = 1 − 1/1,931 = 48,2%</code></strong>. Jika <code>T_1 = 300 K</code> dan <code>T_3 = 1400 K</code>, maka <code>T_2 = 579,2 K</code> dan <code>T_4 = 725,1 K</code>. Latihan: hitung <code>q_in</code>! Jawaban: <code>1,005(1400 − 579,2) = 824,9 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Model pengantar; turbin gas industri dan jet dibahas lebih jauh di Buku Turbin/Energi.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 13 (kompresor &amp; turbin) ke dalam satu siklus utuh.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rasio volume <code>r</code> alih-alih rasio tekanan <code>r_p</code> pada rumus efisiensi.</p>
</details>
<details>
<summary><h3>B. Rasio Kerja Balik (<em>Back Work Ratio</em>, BWR)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa porsi besar daya turbin gas dipakai langsung untuk memutar kompresornya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa porsi besar daya turbin gas dipakai langsung untuk memutar kompresornya.</p>
<h4>Poin bahasan</h4><p>Berbeda dengan siklus uap Rankine (di bawah <code>2%</code>), kompresi gas membutuhkan volume spesifik besar sehingga turbin gas memiliki <em><strong>back work ratio</strong></em> <code>w_C / w_T</code> sebesar <strong><code>40–70%</code></strong>!</p>
<h4>Definisi &amp; notasi</h4><p><code>BWR = w_C / w_T</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>w_C = c_p (T_2 − T_1)</code>. 2. Hitung <code>w_T = c_p (T_3 − T_4)</code>. 3. Bagi <code>w_C</code> dengan <code>w_T</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dari data Bab 16/A (<code>T_1 = 300</code>, <code>T_2 = 579,2</code>, <code>T_3 = 1400</code>, <code>T_4 = 725,1 K</code>): <code>w_C = 280,6 kJ/kg</code>, <code>w_T = 678,3 kJ/kg</code>, sehingga <strong><code>BWR = 280,6 / 678,3 = 41,4%</code></strong>. Latihan: apa dampak jika <code>η_C</code> dan <code>η_T</code> turun ke <code>0,80</code>? Jawaban: BWR melonjak drastis dan daya bersih bisa anjlok lebih dari separuh.</p>
<h4>Batas Cakupan</h4><p>Daya bersih dihitung dengan <code>w_net = w_T − w_C</code>.</p>
<h4>Keterkaitan</h4><p>Menekankan betapa sensitifnya turbin gas terhadap efisiensi komponen Bab 13.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan daya kompresor saat menaksir daya listrik generator turbin gas.</p>
</details>
<details>
<summary><h3>C. Rasio Tekanan Optimum untuk Kerja Bersih Maksimum</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan <code>r_p,opt</code> yang memaksimalkan <code>w_net</code> untuk batas suhu <code>T_1</code> dan <code>T_3</code> tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan <code>r_p,opt</code> yang memaksimalkan <code>w_net</code> untuk batas suhu <code>T_1</code> dan <code>T_3</code> tertentu.</p>
<h4>Poin bahasan</h4><p>Jika <code>r_p</code> terlalu kecil, suhu turbin tinggi tetapi ekspansi dangkal; jika <code>r_p</code> terlalu besar, <code>T_2</code> mendekati <code>T_3</code> sehingga <code>q_in</code> dan <code>w_net</code> kembali nol. Puncaknya berada pada <strong><code>T_2 = T_4 = √(T_1 T_3)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>r_p,opt = (T_3 / T_1)^(k / [2(k−1)])</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio suhu <code>T_3 / T_1</code>. 2. Pangkatkan dengan <code>1,75</code> (untuk <code>k = 1,4</code>). 3. Cek bahwa <code>T_2</code> dan <code>T_4</code> bernilai sama.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>T_1 = 300 K</code> dan <code>T_3 = 1200 K</code> (<code>T_3/T_1 = 4</code>, <code>k = 1,4</code>): <strong><code>r_p,opt = 4^1,75 = 11,31</code></strong>, dengan <code>T_2 = T_4 = 600 K</code>! Latihan: berapa <code>w_net</code> maksimumnya? Jawaban: <code>1,005[(1200−600)−(600−300)] = 301,5 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada siklus Brayton ideal sederhana tanpa regenerasi.</p>
<h4>Keterkaitan</h4><p>Dasar optimasi awal perancangan turbin gas.</p>
<h4>Kesalahan umum</h4><p>Menganggap <code>w_net</code> terus meningkat tanpa batas seiring kenaikan <code>r_p</code>.</p>
</details>
<details>
<summary><h3>D. Regenerasi Siklus Brayton dan Efektivitas Regenerator</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung peningkatan efisiensi termal saat gas buang panas (<code>T_4</code>) memanaskan udara keluar kompresor (<code>T_2</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung peningkatan efisiensi termal saat gas buang panas (<code>T_4</code>) memanaskan udara keluar kompresor (<code>T_2</code>).</p>
<h4>Poin bahasan</h4><p>Ketika <code>T_4 &gt; T_2</code>, sebagian energi gas buang dapat dipulihkan menggunakan penukar kalor <strong>regenerator</strong>, sehingga kebutuhan bahan bakar <strong><code>q_in</code></strong> turun tanpa mengubah <code>w_net</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ε_reg = (T_5 − T_2) / (T_4 − T_2)</code>; <code>η_reg,ideal = 1 − (T_1/T_3) r_p^((k−1)/k)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>T_4 &gt; T_2</code> (syarat regenerasi). 2. Hitung <code>T_5</code> menggunakan efektivitas <code>ε_reg</code>. 3. Hitung ulang <code>q_in = c_p (T_3 − T_5)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>r_p = 6</code>, <code>T_1 = 300 K</code>, <code>T_3 = 1400 K</code>: <code>T_2 = 500,6 K</code>, <code>T_4 = 839,1 K</code>. Dengan <code>ε_reg = 0,80</code>: <strong><code>T_5 = 500,6 + 0,80(338,5) = 771,4 K</code></strong>, sehingga <code>w_net = 362,1 kJ/kg</code>, <code>q_in,reg = 631,7 kJ/kg</code>, dan efisiensi naik dari <code>40,1%</code> ke <strong><code>57,3%</code></strong> (<code>362,1/631,7</code>)! Latihan: mengapa regenerasi tidak dipakai pada <code>r_p</code> sangat tinggi (<code>r_p = 30</code>)? Jawaban: karena <code>T_2</code> bisa melampaui <code>T_4</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup <em>combined cycle</em> (Brayton + Rankine).</p>
<h4>Keterkaitan</h4><p>Menunjukkan nilai ekonomi pemulihan panas gas ideal.</p>
<h4>Kesalahan umum</h4><p>Memasang regenerator secara matematis ketika <code>T_2 &gt; T_4</code>.</p>
</details>
<details>
<summary><h3>E. Pengaruh Efisiensi Kompresor dan Turbin Nyata pada Brayton</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung penurunan efisiensi siklus akibat ketidakefisienan aerodinamika komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penurunan efisiensi siklus akibat ketidakefisienan aerodinamika komponen.</p>
<h4>Poin bahasan</h4><p>Dengan memasukkan <code>η_C &lt; 1</code> dan <code>η_T &lt; 1</code>, suhu <code>T_2a</code> naik dan <code>T_4a</code> turun dibandingkan kasus isentropik, sehingga <strong><code>w_net</code></strong> menyusut jauh lebih cepat daripada persentase penurunan <code>η_C</code> maupun <code>η_T</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_nyata = (w_T,a − w_C,a) / [c_p (T_3 − T_2a)]</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>T_2a</code> dari <code>η_C</code>. 2. Hitung <code>T_4a</code> dari <code>η_T</code>. 3. Hitung <code>w_net,a</code> dan <code>q_in,a</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada data Bab 16/A (<code>r_p = 10</code>, <code>T_1 = 300</code>, <code>T_3 = 1400 K</code>), jika <code>η_C = 0,82</code> dan <code>η_T = 0,86</code>: <code>T_2a = 640,5 K</code>, <code>T_4a = 819,6 K</code>, sehingga <code>w_C = 342,2</code>, <code>w_T = 583,3</code>, <code>w_net = 241,1 kJ/kg</code>, dan <strong><code>η_nyata = 241,1/763,3 = 31,6%</code></strong> (turun dari <code>48,2%</code>!). Latihan: mengapa efisiensi turun <code>16,6</code> poin? Jawaban: karena BWR melonjak menjadi <code>58,7%</code>.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan jatuh tekanan di ruang bakar.</p>
<h4>Keterkaitan</h4><p>Menutup keterkaitan analisis ideal ke mesin industri nyata.</p>
<h4>Kesalahan umum</h4><p>Mengalikan <code>η_Brayton</code> langsung dengan <code>η_C × η_T</code> sebagai pintasan.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Penyimpangan Gas Ideal: Efek Suhu Tinggi dan Tekanan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur mengenali secara kuantitatif kapan model gas ideal mulai gagal dan harus beralih ke model gas nyata.</p>
<details>
<summary><h3>A. Peta Validitas Faktor Kompresibilitas (<code>Z = Pv/RT</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan batas <code>P_r</code> dan <code>T_r</code> agar galat hukum gas ideal tidak melebihi <code>1–2%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas <code>P_r</code> dan <code>T_r</code> agar galat hukum gas ideal tidak melebihi <code>1–2%</code>.</p>
<h4>Poin bahasan</h4><p>Faktor kompresibilitas <strong><code>Z</code></strong> mengukur rasio volume nyata terhadap volume gas ideal. Gas ideal akurat (<code>Z ≈ 1</code>) ketika tekanan tereduksi <strong><code>P_r &lt;&lt; 1</code></strong> atau suhu tereduksi <strong><code>T_r &gt;&gt; 2</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_r = P / P_cr</code>; <code>T_r = T / T_cr</code>; galat <code>= |Z − 1| / Z</code> (Cengel et al., 2019; NIST, 2023).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cari <code>P_cr</code> dan <code>T_cr</code> gas. 2. Hitung <code>P_r</code> dan <code>T_r</code>. 3. Bila <code>P_r &lt; 0,1</code> atau <code>T_r &gt; 2</code> (pada <code>P_r</code> sedang), model gas ideal umumnya aman.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk udara (<code>T_cr = 132,5 K</code>, <code>P_cr = 3,77 MPa</code>), di <code>300 K</code> dan <code>100 kPa</code>: <code>T_r = 2,26</code>, <code>P_r = 0,027</code> (<strong><code>Z = 0,9997</code></strong>). Sebaliknya pada <code>150 K</code> dan <code>5 MPa</code> (<code>T_r = 1,13</code>, <code>P_r = 1,33</code>), <code>Z</code> jatuh ke <strong><code>~0,70</code></strong>! Latihan: bolehkah memakai gas ideal untuk <code>CO_2</code> di <code>30 °C, 7 MPa</code>? Jawaban: tidak, karena <code>CO_2</code> sudah sangat dekat titik kritisnya (<code>31 °C, 7,38 MPa</code>).</p>
<h4>Batas Cakupan</h4><p>Perhitungan chart <code>Z</code> dan persamaan kubik penuh ada di Buku 63.</p>
<h4>Keterkaitan</h4><p>Menghubungkan batas akhir buku ini kembali ke Buku 63.</p>
<h4>Kesalahan umum</h4><p>Menganggap suhu ruangan <code>25 °C</code> menjamin semua gas selalu ideal pada tekanan tinggi.</p>
</details>
<details>
<summary><h3>B. Penyimpangan pada Tekanan Tinggi (Gaya Antar-Molekul &amp; Volume Molekul)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan secara fisis mengapa <code>Z &lt; 1</code> pada tekanan menengah dan <code>Z &gt; 1</code> pada tekanan sangat tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara fisis mengapa <code>Z &lt; 1</code> pada tekanan menengah dan <code>Z &gt; 1</code> pada tekanan sangat tinggi.</p>
<h4>Poin bahasan</h4><p>Pada tekanan menengah, gaya <strong>tarik</strong> antar-molekul menekan gas lebih rapat sehingga <code>Z &lt; 1</code>. Pada tekanan sangat tinggi (<code>P_r &gt; 5</code>), <strong>volume fisik</strong> molekul sendiri mulai dominan sehingga <code>Z &gt; 1</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Koreksi kualitatif van der Waals: <code>(P + a/v^2)(v − b) = R T</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan suku atraksi <code>a/v^2</code> dan suku volume <code>b</code>. 2. Evaluasi apakah densitas sebenarnya lebih besar (<code>Z &lt; 1</code>) atau lebih kecil (<code>Z &gt; 1</code>) daripada ideal.</p>
<h4>Contoh &amp; latihan</h4><p>Gas nitrogen di <code>300 K, 20 MPa</code> memiliki <code>Z ≈ 1,03</code> (sedikit <em>stiffer</em> daripada ideal). Jika tangki <code>0,1 m³</code> diisi <code>N_2</code> pada <code>20 MPa</code>, massa aktual <code>21,8 kg</code> versus prediksi ideal <strong><code>22,5 kg</code></strong> (selisih <code>3%</code>). Latihan: bagaimana pengaruh <code>Z &gt; 1</code> terhadap penyimpanan hidrogen <code>70 MPa</code>? Jawaban: tangki <code>H_2</code> menyimpan jauh lebih sedikit massa daripada prediksi ideal (<code>Z ≈ 1,45</code>!).</p>
<h4>Batas Cakupan</h4><p>Tidak menurunkan konstanta <code>a, b</code> gas nyata (dibahas di Buku 63).</p>
<h4>Keterkaitan</h4><p>Menjelaskan risiko salah ukur kapasitas tangki CNG atau <code>H_2</code>.</p>
<h4>Kesalahan umum</h4><p>Mengira hukum gas ideal selalu meremehkan tekanan pada tangki bertekanan sangat tinggi.</p>
</details>
<details>
<summary><h3>C. Efek Disosiasi Molekul pada Suhu Ekstrem (<code>T &gt; 2000 K</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengidentifikasi mengapa <code>c_p</code> dan tekanan gas ruang bakar dapat menyimpang akibat pecahnya ikatan kimia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi mengapa <code>c_p</code> dan tekanan gas ruang bakar dapat menyimpang akibat pecahnya ikatan kimia.</p>
<h4>Poin bahasan</h4><p>Pada suhu di atas <strong><code>2000 K</code></strong>, molekul seperti <code>CO_2</code> dan <code>H_2O</code> mulai terdisosiasi menjadi <code>CO</code>, <code>O_2</code>, dan <code>H_2</code> secara endotermik, yang menyerap energi dan menurunkan suhu puncak nyala dibanding prediksi gas ideal beku (<em>frozen</em>).</p>
<h4>Definisi &amp; notasi</h4><p><code>CO_2 ⇌ CO + ½ O_2</code> (kesetimbangan kimia pada <code>T &gt; 2000 K</code>) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah suhu puncak perhitungan melebihi <code>2000 K</code>. 2. Bila ya, beri catatan bahwa suhu aktual akan lebih rendah akibat disosiasi.</p>
<h4>Contoh &amp; latihan</h4><p>Perhitungan adiabatik <em>frozen</em> metana-udara stoikiometrik menghasilkan <code>T_ad ≈ 2320 K</code>, namun disosiasi menurunkan suhu aktual menjadi sekitar <strong><code>2220 K</code></strong> (<code>ΔT ≈ −100 K</code>). Latihan: apakah disosiasi terjadi saat gas sudah mengembang dan mendingin di <code>1000 K</code>? Jawaban: hampir nol, reaksi kembali bergabung.</p>
<h4>Batas Cakupan</h4><p>Termokimia dan kesetimbangan kimia rinci dibahas di Buku 69–71.</p>
<h4>Keterkaitan</h4><p>Memberi peringatan batas suhu atas bagi pemodelan gas ideal ruang bakar.</p>
<h4>Kesalahan umum</h4><p>Menggunakan tabel gas ideal tunggal tanpa catatan disosiasi di atas <code>2500 K</code>.</p>
</details>
<details>
<summary><h3>D. Pengaruh Kelembapan dan Kondensasi pada Model Udara Kering</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan kapan udara lembap boleh diperlakukan sebagai udara kering versus harus dimodelkan terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kapan udara lembap boleh diperlakukan sebagai udara kering versus harus dimodelkan terpisah.</p>
<h4>Poin bahasan</h4><p>Selama tidak terjadi kondensasi dan suhu di bawah <code>~50 °C</code> pada tekanan atmosfer, <code>y_H2O &lt; 0,03</code> sehingga <code>R</code> berubah kurang dari <code>1,5%</code>. Saat udara mendingin melewati <strong>titik embun</strong>, model gas ideal satu komponen langsung gagal.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_v,sat(T) = y_H2O,max · P_total</code> (batas kondensasi) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung tekanan parsial uap air <code>P_v</code>. 2. Bandingkan dengan <code>P_sat(T)</code>. 3. Jika <code>P_v ≥ P_sat</code>, uap air mengembun dan melepas kalor laten.</p>
<h4>Contoh &amp; latihan</h4><p>Udara pada <code>35 °C</code> (<code>P_sat = 5,63 kPa</code>) dengan <code>RH = 80%</code> memiliki <code>P_v = 4,50 kPa</code> (<code>y_H2O = 4,4%</code>). Bila didinginkan ke <code>20 °C</code> (<code>P_sat = 2,34 kPa</code>), hampir setengah uap air mengembun! Latihan: mengapa kompresor udara lembap memiliki <em>moisture trap</em>? Jawaban: karena kenaikan <code>P</code> menaikkan <code>P_v</code> melewati <code>P_sat</code> di <em>intercooler</em>.</p>
<h4>Batas Cakupan</h4><p>Psikrometrika lengkap (diagram psikrometrik, <em>cooling coil</em>) dibahas di Buku 54.</p>
<h4>Keterkaitan</h4><p>Mengaitkan hukum Dalton Bab 9 dengan kondensasi praktis di industri.</p>
<h4>Kesalahan umum</h4><p>Menganggap udara yang dimampatkan hingga <code>10 bar</code> tetap menyimpan uap air sebanyak saat <code>1 bar</code>.</p>
</details>
<details>
<summary><h3>E. Checklist Cepat Pemilihan Model: Ideal vs Tabel vs Gas Nyata</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyediakan prosedur keputusan 3 langkah sebelum memulai setiap perhitungan termodinamika gas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan prosedur keputusan 3 langkah sebelum memulai setiap perhitungan termodinamika gas.</p>
<h4>Poin bahasan</h4><p>Pemilihan model yang tepat menghemat waktu komputasi tanpa mengorbankan akurasi rekayasa: cek <strong><code>P_r/T_r</code></strong>, cek <strong>rentang <code>ΔT</code></strong>, lalu cek <strong>keberadaan uap dekat jenuh atau reaksi</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan keputusan: <code>Z ≈ 1</code> (ideal), <code>ΔT &gt; 200 K</code> (<code>c_p(T)</code>/tabel), <code>P_r ≥ 0,2</code> (gas nyata) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji <code>P_r</code> dan <code>T_r</code> terhadap titik kritis. 2. Uji lebar suhu <code>ΔT</code> (di atas <code>200 K</code> pakai tabel). 3. Pastikan tidak ada kondensasi atau disosiasi.</p>
<h4>Contoh &amp; latihan</h4><p>Udara di ruang bakar (<code>1,5 MPa</code>, <code>300 → 1400 K</code>): <code>P_r = 0,40</code> namun <code>T_r &gt; 2,2</code> sehingga <strong><code>Z ≈ 1,00</code></strong>, tetapi <code>ΔT = 1100 K</code>, jadi pilihan tepat adalah <strong>gas ideal + tabel udara</strong>. Latihan: model apa untuk uap air <code>10 MPa, 450 °C</code>? Jawaban: tabel uap <em>superheated</em> (Buku 63).</p>
<h4>Batas Cakupan</h4><p>Rangkuman praktis untuk seluruh pengguna Buku 64.</p>
<h4>Keterkaitan</h4><p>Jembatan akhir sebelum validasi eksperimen di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>c_p</code> konstan pada semua soal tanpa mengecek <code>P_r</code>, <code>T_r</code>, dan lebar <code>ΔT</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Pengukuran, Ketidakpastian, dan Integrasi Pemodelan Gas Ideal</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menghubungkan perhitungan analitis gas ideal dengan praktik pengukuran laboratorium dan propagasi galat.</p>
<details>
<summary><h3>A. Pengukuran Tekanan Absolut, <em>Gauge</em>, dan Suhu Gas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghindari kesalahan sistematis pembacaan instrumen saat memvalidasi hukum gas ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari kesalahan sistematis pembacaan instrumen saat memvalidasi hukum gas ideal.</p>
<h4>Poin bahasan</h4><p>Hampir semua manometer pabrik membaca tekanan <em><strong>gauge</strong></em> (<code>P_abs = P_gauge + P_atm</code>), sedangkan termokopel mengukur suhu <strong><code>T</code></strong> dalam <code>°C</code>. Satu kesalahan <code>10 kPa</code> pada <code>P_atm</code> di dataran tinggi langsung menggeser perhitungan densitas udara sebesar <code>10%</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_abs = P_gauge + P_atm</code>; <code>T(K) = T(°C) + 273,15</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca barometer lokal untuk <code>P_atm</code>. 2. Tambahkan ke <code>P_gauge</code>. 3. Konversi suhu ke kelvin dengan ketelitian <code>0,1 K</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Di Bandung (<code>P_atm ≈ 92 kPa</code>), tangki terbaca <code>P_gauge = 100 kPa</code> pada <code>27 °C</code>: nilai sebenarnya <strong><code>P_abs = 192 kPa</code></strong> (bukan <code>201,3 kPa</code>), memberi galat <code>4,8%</code> bila memakai <code>101,3 kPa</code> baku! Latihan: mengapa <code>P_atm</code> kurang berpengaruh pada tangki <code>5 MPa</code>? Jawaban: karena <code>9 kPa</code> hanya <code>0,18%</code> dari <code>5000 kPa</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi sensor metrologi rinci.</p>
<h4>Keterkaitan</h4><p>Mengaitkan Bab 1 ke praktik pengujian nyata.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>P_atm = 101,3 kPa</code> seragam di semua lokasi dataran tinggi.</p>
</details>
<details>
<summary><h3>B. Propagasi Ketidakpastian pada Densitas dan Kerja Gas Ideal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung toleransi hasil akhir (<code>Δρ/ρ</code>) dari ketidakpastian sensor <code>P</code> dan <code>T</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung toleransi hasil akhir (<code>Δρ/ρ</code>) dari ketidakpastian sensor <code>P</code> dan <code>T</code>.</p>
<h4>Poin bahasan</h4><p>Karena <strong><code>ρ = P / (R T)</code></strong>, galat relatif kuadrat pada densitas adalah jumlah kuadrat galat relatif tekanan dan suhu (dalam <strong>kelvin</strong>).</p>
<h4>Definisi &amp; notasi</h4><p><code>u_ρ / ρ = √[(u_P / P)^2 + (u_T / T)^2]</code> (<code>T</code> dalam kelvin) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>u_T / T</code> memakai <code>T</code> dalam <strong>kelvin</strong>. 2. Hitung rasio <code>u_P / P</code>. 3. Gabungkan secara <em>root-sum-square</em> (RSS).</p>
<h4>Contoh &amp; latihan</h4><p>Sensor <code>P = 200 ± 2 kPa</code> (<code>1%</code>) dan <code>T = 300 ± 1,5 K</code> (<code>0,5%</code>): <strong><code>u_ρ / ρ = √(0,01^2 + 0,005^2) = 1,12%</code></strong>. Latihan: berapa <code>u_ρ</code> absolut bila <code>ρ = 2,32 kg/m³</code>? Jawaban: <code>±0,026 kg/m³</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis ketidakpastian dasar (metode RSS linier).</p>
<h4>Keterkaitan</h4><p>Penting untuk pelaporan uji performa kompresor dan turbin.</p>
<h4>Kesalahan umum</h4><p>Membagi ketidakpastian suhu <code>±1,5 °C</code> dengan <code>27 °C</code> alih-alih <code>300 K</code>.</p>
</details>
<details>
<summary><h3>C. Verifikasi Eksponen Politropik <code>n</code> dari Data Uji <code>P-V</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengekstrak nilai <code>n</code> aktual kompresor atau silinder motor dari pasangan data <code>(P_i, V_i)</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengekstrak nilai <code>n</code> aktual kompresor atau silinder motor dari pasangan data <code>(P_i, V_i)</code>.</p>
<h4>Poin bahasan</h4><p>Dengan melog-kan <code>P V^n = C</code>, diperoleh persamaan garis lurus <strong><code>ln P = ln C − n ln V</code></strong>. Kemiringan (<em>slope</em>) negatif garis regresi langsung memberikan nilai eksponen politropik <strong><code>n</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>n = − slope(ln P terhadap ln V)</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil minimal <code>4</code> titik data <code>(P, V)</code> dalam satu langkah kompresi. 2. Plot <code>ln P</code> terhadap <code>ln V</code>. 3. Hitung kemiringan garis regresi linier dan koefisien <code>R²</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dua titik <code>(100 kPa, 1,0 m³)</code> dan <code>(520 kPa, 0,28 m³)</code> memberi <code>ln(5,2)/ln(1/0,28) = 1,649 / 1,273 = </code><strong><code>1,295</code></strong>. Artinya kompresor memiliki pendinginan mantel air yang baik (<code>1 &lt; n &lt; 1,4</code>). Latihan: apa makna jika <code>R² &lt; 0,98</code>? Jawaban: nilai <code>n</code> tidak konstan sepanjang langkah (mungkin akibat kebocoran katup).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan sinyal transduser tekanan frekuensi tinggi.</p>
<h4>Keterkaitan</h4><p>Validasi eksperimental terhadap teori Bab 3 dan Bab 8.</p>
<h4>Kesalahan umum</h4><p>Melakukan regresi linier langsung pada grafik <code>P</code> vs <code>V</code> yang melengkung.</p>
</details>
<details>
<summary><h3>D. Studi Kasus Terpadu: Sistem Udara Bertekanan Pabrik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengintegrasikan seluruh konsep buku—gas ideal, kompresi dua tahap, <em>intercooling</em>, dan entropi—dalam satu perhitungan desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengintegrasikan seluruh konsep buku—gas ideal, kompresi dua tahap, <em>intercooling</em>, dan entropi—dalam satu perhitungan desain.</p>
<h4>Poin bahasan</h4><p>Sebuah pabrik membutuhkan <code>1,5 kg/s</code> udara <code>900 kPa</code> dari kondisi ruang <code>100 kPa, 300 K</code>. Kita membandingkan kompresi satu tahap (<code>η_C = 0,82</code>) versus dua tahap berpendingin antara (<code>P_int = 300 kPa</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>P_hemat = Ẇ_1tahap − Ẇ_2tahap</code>; penghematan biaya listrik <code>= P_hemat · t_op · tarif</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>Ẇ_1tahap</code>. 2. Hitung <code>Ẇ_2tahap</code> dan beban <em>intercooler</em>. 3. Evaluasi penghematan daya dalam <code>kW</code> dan <code>kWh/tahun</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Satu tahap (<code>η_C = 0,82</code>): <strong><code>Ẇ_1 = 481,9 kW</code></strong>. Dua tahap (<code>P_int = 300 kPa</code>, <code>T_2a = 434,9 K</code>): <code>Ẇ_2 = 2 × 1,5 × 1,005 × 134,9 = </code><strong><code>406,7 kW</code></strong> (hemat <strong><code>75,2 kW</code></strong> atau <code>15,6%</code>!). Pada operasi <code>6000 jam/tahun</code>, penghematan listrik mencapai <strong><code>451.200 kWh/tahun</code></strong>. Latihan: berapa beban kalor total <em>intercooler</em>? Jawaban: <code>203,4 kW</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis ekonomi pengembalian investasi (<em>payback</em>) dilakukan terpisah.</p>
<h4>Keterkaitan</h4><p>Menyintesis Bab 1, 7, 11, 12, dan 13 menjadi keputusan rekayasa.</p>
<h4>Kesalahan umum</h4><p>Membandingkan dua skenario dengan <code>η_C</code> berbeda tanpa menuliskan asumsinya.</p>
</details>
<details>
<summary><h3>E. Rekonsiliasi Energi dan Audit Akhir Perhitungan Gas Ideal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memastikan setiap perhitungan proyek gas ideal menutup neraca massa, energi, dan Hukum Kedua sebelum dilaporkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap perhitungan proyek gas ideal menutup neraca massa, energi, dan Hukum Kedua sebelum dilaporkan.</p>
<h4>Poin bahasan</h4><p>Tiga pemeriksaan wajib menutup setiap solusi rekayasa: <strong>neraca massa</strong> (<code>Σ ṁ_in = Σ ṁ_out</code>), <strong>neraca energi</strong> (<code>Q − W = ΔE</code>), dan <strong>Hukum Kedua</strong> (<code>S_gen ≥ 0</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>Σ ṁ_in = Σ ṁ_out</code>; <code>Q − W = ΔU</code> (atau <code>ΔH</code>); <code>S_gen ≥ 0</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek satuan absolut (<code>K</code> dan <code>kPa</code>). 2. Cek apakah <code>Δh = Δu + R ΔT</code> konsisten. 3. Pastikan tidak ada efisiensi di atas <code>100%</code> atau <code>S_gen &lt; 0</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada audit sebuah laporan kompresor, terbaca <code>q = −100 kJ/kg</code>, <code>w_in = 200 kJ/kg</code>, <code>Δh = +120 kJ/kg</code>: neraca energi gagal karena <code>−100 + 200 = +100 ≠ +120</code> (<strong>selisih <code>20 kJ/kg</code>!</strong>). Latihan: sebutkan dua penyebab paling mungkin! Jawaban: kesalahan satuan <code>°C/K</code> atau salah membaca laju massa <code>ṁ</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh perhitungan gas ideal dalam Buku 64.</p>
<h4>Keterkaitan</h4><p>Penutup kualitas sebelum melangkah ke Siklus Termodinamika dan Turbin.</p>
<h4>Kesalahan umum</h4><p>Berhenti segera setelah memperoleh satu angka dari kalkulator tanpa uji silang Hukum I dan II.</p>
</details>
</details>
