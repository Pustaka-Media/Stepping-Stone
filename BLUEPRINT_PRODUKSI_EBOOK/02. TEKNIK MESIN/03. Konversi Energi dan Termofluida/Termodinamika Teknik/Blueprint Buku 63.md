<h1>Cairan yang Berubah Fase: Zat Murni dan P-v-T</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 03. Konversi Energi dan Termofluida | Kelompok Termodinamika Teknik | Blueprint Buku 63 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Termodinamika zat murni: diagram P-v, T-v, P-T; sifat uap dan cair jenuh; tabel uap (superheated dan saturated); kualitas uap x; cairan terkompresi (subcooled); diagram T-s dan h-s (Mollier); persamaan van der Waals pengantar versus gas ideal; persamaan kubik (Redlich–Kwong, Soave) sekilas; Maxwell relations untuk sifat; uap air sebagai contoh utama. TIDAK membahas detail tabulasi uap superheated (di luar 12 bidang: data standar industri), tidak membahas fluida kriogenik khusus (belum dialokasikan — kandidat buku baru), dan tidak membahas formulasi properti gas mixtures (belum dialokasikan — kandidat buku baru).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Cengel et al. (2019)</strong> — Yunus A. Çengel, Michael A. Boles, dan Mehmet Kanoğlu, <em>Thermodynamics: An Engineering Approach</em>, Edisi ke-9, McGraw-Hill, 2019.</li>
<li><strong>Moran et al. (2018)</strong> — Michael J. Moran, Howard N. Shapiro, Daisie D. Boettner, dan Margaret B. Bailey, <em>Fundamentals of Engineering Thermodynamics</em>, Edisi ke-9, Wiley, 2018.</li>
<li><strong>Borgnakke &amp; Sonntag (2019)</strong> — Claus Borgnakke dan Richard E. Sonntag, <em>Fundamentals of Thermodynamics</em>, Edisi ke-10, Wiley, 2019.</li>
<li><strong>IAPWS (2008)</strong> — IAPWS, <em>Revised Release on the IAPWS Industrial Formulation 1997 for the Thermodynamic Properties of Water and Steam (IF97)</em>, International Association for the Properties of Water and Steam, 2008.</li>
</ul>

<h2>Daftar Bab Buku 63</h2>

<details>
<summary><h2>Bab 1: Konsep Zat Murni dan Postulat Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan definisi zat murni, fase materi, dan syarat berapa sifat intensif independen untuk mengunci keadaan termodinamika.</p>
<details>
<summary><h3>A. Definisi Zat Murni dan Campuran Homogen</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan zat murni dari campuran bereaksi atau multi-fase yang komposisi kimianya berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan zat murni dari campuran bereaksi atau multi-fase yang komposisi kimianya berbeda.</p>
<h4>Poin bahasan</h4><p><strong>Zat murni</strong> memiliki komposisi kimia tetap dan homogen di seluruh bagiannya, meski hadir dalam dua fase sekaligus (misal campuran air cair dan uap air). Sebaliknya, udara cair dan udara uap berbeda komposisi <code>O_2</code>/<code>N_2</code> sehingga bukan zat murni selama berubah fase.</p>
<h4>Definisi &amp; notasi</h4><p>Contoh zat murni teknik: <code>H_2O</code>, <code>N_2</code>, <code>CO_2</code>, <code>R-134a</code>, dan udara kering (selama fase gas) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa komposisi kimia di tiap fase. 2. Pastikan kedua fase identik secara rumus molekul. 3. Bila sama, seluruh tabel sifat zat murni berlaku sah.</p>
<h4>Contoh &amp; latihan</h4><p>Campuran es + air cair (<code>100% H_2O</code> di kedua fase) adalah <strong>zat murni</strong> dengan <code>T = 0 °C</code> pada <code>101,3 kPa</code>. Latihan: apakah minyak + air merupakan zat murni? Jawaban: tidak, karena tidak larut dan komposisi kedua fasa berbeda.</p>
<h4>Batas Cakupan</h4><p>Fokus pada zat murni tunggal; campuran gas ideal dibahas pada Buku 64.</p>
<h4>Keterkaitan</h4><p>Fondasi seluruh pembacaan tabel uap Bab 4–7.</p>
<h4>Kesalahan umum</h4><p>Menganggap campuran air dan uap air bukan zat murni hanya karena berwujud dua fase.</p>
</details>
<details>
<summary><h3>B. Tiga Fase Utama dan Transisi Energi Laten</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan perubahan susunan molekul dan energi pada proses peleburan, penguapan, dan sublimasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan perubahan susunan molekul dan energi pada proses peleburan, penguapan, dan sublimasi.</p>
<h4>Poin bahasan</h4><p>Saat zat menerima kalor pada tekanan tetap di dekat transisi fase, seluruh energi digunakan memutus gaya antar-molekul (<strong>kalor laten</strong>), bukan menaikkan kecepatan kinetik sehingga <strong>suhu tetap konstan</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Panas sensibel: <code>Q = m c_p ΔT</code>; panas laten penguapan: <code>Q = m h_fg</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi fase awal dan akhir. 2. Pisahkan segmen pemanasan sensibel dari segmen perubahan fase laten. 3. Jumlahkan keduanya untuk total kalor.</p>
<h4>Contoh &amp; latihan</h4><p>Air <code>1 kg</code> pada <code>100 kPa</code>: memanaskan cair dari <code>25 °C</code> ke <code>100 °C</code> membutuhkan <code>Q_s = 313 kJ</code>, sedangkan menguapkannya pada <code>100 °C</code> membutuhkan <strong><code>Q_l = 2257 kJ</code></strong> (<code>7,2×</code> lebih besar!). Latihan: hitung kalor laten untuk <code>2,5 kg</code> air pada <code>100 kPa</code>. Jawaban: <code>5643 kJ</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar fisika fase; entalpi rinci diambil dari tabel uap di Bab 4.</p>
<h4>Keterkaitan</h4><p>Dasar kurva <code>T–v</code> Bab 2.</p>
<h4>Kesalahan umum</h4><p>Mengira air yang sedang mendidih terus naik suhunya di atas <code>100 °C</code> pada tekanan atmosfer.</p>
</details>
<details>
<summary><h3>C. Postulat Keadaan (<em>State Postulate</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan jumlah minimum sifat intensif independen yang cukup untuk mengunci seluruh sifat termodinamika lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan jumlah minimum sifat intensif independen yang cukup untuk mengunci seluruh sifat termodinamika lain.</p>
<h4>Poin bahasan</h4><p>Untuk <strong>zat murni kompresibel sederhana</strong> (tanpa efek listrik, magnet, gerak, dan gravitasi), cukup <strong><code>2</code> sifat intensif independen</strong> untuk menetapkan seluruh keadaan secara unik.</p>
<h4>Definisi &amp; notasi</h4><p>Di dalam <strong>kubah jenuh</strong> (campuran cair–uap), <code>T</code> dan <code>P</code> <strong>saling bergantung</strong> (<code>P = P_sat(T)</code>), sehingga butuh pasangan <strong><code>(P, x)</code></strong> atau <strong><code>(T, v)</code></strong> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek apakah sistem berada di satu fase (maka <code>(P, T)</code> independen). 2. Bila di dua fase jenuh, ganti salah satu dengan <code>x</code>, <code>v</code>, <code>u</code>, <code>h</code>, atau <code>s</code>. 3. Cari seluruh sifat sisanya di tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Menyebut &#x27;uap air jenuh pada <code>100 °C</code> dan <code>101,3 kPa</code>&#x27; belum cukup mengunci keadaan karena <code>T</code> dan <code>P</code> tidak independen! Menambah <strong><code>x = 0,6</code></strong> baru mengunci <code>v</code>, <code>u</code>, <code>h</code>, dan <code>s</code> secara tunggal. Latihan: apakah <code>(P = 200 kPa, h = 2800 kJ/kg)</code> cukup mengunci keadaan uap? Jawaban: ya, karena <code>h</code> independen terhadap <code>P</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada kesetimbangan termodinamika kuasi-statik.</p>
<h4>Keterkaitan</h4><p>Aturan emas sebelum membuka tabel uap Bab 4–6.</p>
<h4>Kesalahan umum</h4><p>Mencari keadaan campuran dua fase hanya bermodalkan <code>T</code> dan <code>P</code> tanpa kualitas uap <code>x</code>.</p>
</details>
<details>
<summary><h3>D. Sifat Ekstensif vs Intensif dan Besaran Spesifik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan sifat bergantung massa dari sifat per satuan massa agar konsisten dengan tabel uap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan sifat bergantung massa dari sifat per satuan massa agar konsisten dengan tabel uap.</p>
<h4>Poin bahasan</h4><p><strong>Sifat ekstensif</strong> (<code>V</code>, <code>U</code>, <code>H</code>, <code>S</code>) bertambah sebanding massa <code>m</code>. <strong>Sifat intensif</strong> (<code>T</code>, <code>P</code>, <code>ρ</code>) tidak bergantung massa. Membagi sifat ekstensif dengan <code>m</code> menghasilkan <strong>sifat spesifik</strong> (<code>v</code>, <code>u</code>, <code>h</code>, <code>s</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>v = V / m</code> (<code>m³/kg</code>); <code>u = U / m</code> (<code>kJ/kg</code>); <code>h = u + P v</code> (<code>kJ/kg</code>) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca sifat spesifik dari tabel. 2. Kalikan dengan massa <code>m</code> untuk besaran total sistem tertutup atau <code>ṁ</code> untuk daya aliran. 3. Jaga konsistensi satuan (<code>kPa × m³ = kJ</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah tangki <code>V = 0,5 m³</code> berisi <code>2 kg</code> zat ber-<code>u = 1800 kJ/kg</code> pada <code>P = 400 kPa</code>: <code>v = 0,25 m³/kg</code>, <code>h = 1800 + 400(0,25) = 1900 kJ/kg</code>, dan energi dalam total <code>U = 2 × 1800 = 3600 kJ</code>. Latihan: hitung entalpi total <code>H</code>. Jawaban: <code>3800 kJ</code>.</p>
<h4>Batas Cakupan</h4><p>Sistem satuan SI dipakai konsisten sepanjang buku.</p>
<h4>Keterkaitan</h4><p>Notasi baku untuk seluruh Bab 2–18.</p>
<h4>Kesalahan umum</h4><p>Mengalikan <code>P (Pa)</code> dengan <code>v (m³/kg)</code> lalu langsung menambahkannya ke <code>u (kJ/kg)</code> tanpa konversi <code>1000</code>.</p>
</details>
<details>
<summary><h3>E. Tekanan Absolut, Tekanan Gauge, dan Tekanan Jenuh</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memastikan seluruh pembacaan tabel uap menggunakan tekanan absolut <code>P_abs</code>, bukan tekanan <em>gauge</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan seluruh pembacaan tabel uap menggunakan tekanan absolut <code>P_abs</code>, bukan tekanan <em>gauge</em>.</p>
<h4>Poin bahasan</h4><p>Semua tabel uap standar (IF97, Cengel, Moran) disusun berdasarkan <strong>tekanan absolut</strong>. Jika manometer di pabrik membaca <code>P_gauge = 4 bar</code>, maka tekanan masuk tabel wajib <strong><code>P_abs = P_gauge + P_atm ≈ 5 bar</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_abs = P_gauge + P_atm</code>; pada vakum: <code>P_abs = P_atm − P_vac</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi jenis pembacaan instrumen (<em>gauge</em>, <em>vacuum</em>, atau <em>absolute</em>). 2. Konversi ke <code>kPa</code> atau <code>MPa</code> absolut. 3. Gunakan <code>P_abs</code> saat membaca tabel <code>T_sat</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Ketel uap mencatat <code>P_gauge = 700 kPa</code> (<code>P_atm = 100 kPa</code>): masuk tabel pada <strong><code>P_abs = 800 kPa</code></strong> (<code>T_sat = 170,4 °C</code>), bukan <code>700 kPa</code> (<code>165,0 °C</code>). Latihan: hitung <code>P_abs</code> kondensor bervakum <code>93 kPa</code> (<code>P_atm = 101 kPa</code>). Jawaban: <code>8 kPa</code>.</p>
<h4>Batas Cakupan</h4><p>Konversi satuan dasar tekanan rekayasa.</p>
<h4>Keterkaitan</h4><p>Wajib dilakukan sebelum masuk ke seluruh tabel uap.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pembacaan manometer <em>gauge</em> langsung ke tabel sifat uap.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Diagram P-v, T-v, dan P-T untuk Zat Murni</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi visual tentang kubah jenuh (<em>vapor dome</em>), garis isotermal, isobarik, titik kritis, dan titik tripel.</p>
<details>
<summary><h3>A. Diagram <code>T–v</code> dan Pembentukan Kubah Jenuh</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggambar dan membaca lima wilayah fase pada diagram suhu terhadap volume spesifik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggambar dan membaca lima wilayah fase pada diagram suhu terhadap volume spesifik.</p>
<h4>Poin bahasan</h4><p>Ketika air dipanaskan pada tekanan tetap <code>P</code>, kurva melewati daerah <strong>cair terkompresi</strong> (<em>compressed liquid</em>), menyentuh garis cair jenuh (<strong><code>f</code></strong>), mendatar di sepanjang <strong>campuran jenuh</strong> (<code>f → g</code>), lalu menanjak lagi di daerah <strong>uap panas lanjut</strong> (<em>superheated vapor</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Garis batas kiri = <em>saturated liquid line</em>; kanan = <em>saturated vapor line</em>; puncaknya = <strong>titik kritis</strong> (<code>22,06 MPa</code>, <code>373,95 °C</code> untuk air) (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gambar kubah lengkung <code>T–v</code>. 2. Tarik garis isobarik mendaki kiri → mendatar di dalam kubah → mendaki kanan. 3. Tandai <code>T_sat</code> tepat di bagian mendatar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>100 kPa</code>, <code>v_f = 0,001043 m³/kg</code> dan <code>v_g = 1,694 m³/kg</code> (<strong>volume membesar <code>1624×</code> saat mendidih!</strong>). Pada <code>10 MPa</code>, selisihnya menyempit tajam (<code>0,001452</code> vs <code>0,01803 m³/kg</code>, hanya <code>12×</code>). Latihan: berapa <code>v_g − v_f</code> air pada titik kritis? Jawaban: tepat <strong><code>0</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Visualisasi utama zat yang memuai saat mendidih.</p>
<h4>Keterkaitan</h4><p>Pasangan langsung diagram <code>P–v</code> Bab 2/B.</p>
<h4>Kesalahan umum</h4><p>Menggambar garis tekanan tetap miring di dalam kubah jenuh pada diagram <code>T–v</code>.</p>
</details>
<details>
<summary><h3>B. Diagram <code>P–v</code> dan Garis Suhu Konstan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami kemiringan kurva isotermal pada diagram <code>P–v</code> untuk menentukan kerja batas (<code>∫ P dv</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami kemiringan kurva isotermal pada diagram <code>P–v</code> untuk menentukan kerja batas (<code>∫ P dv</code>).</p>
<h4>Poin bahasan</h4><p>Pada diagram <strong><code>P–v</code></strong>, garis suhu konstan <strong>menurun</strong> dari kiri atas menuju kanan bawah, mendatar di dalam kubah jenuh, lalu menurun lagi seperti kurva hiperbola gas ideal di daerah <em>superheated</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Luas di bawah kurva proses pada diagram <code>P–v</code> mewakili <strong>kerja batas (<code>w_b = ∫ P dv</code>)</strong> sistem tertutup (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tandai tekanan dan volume awal–akhir. 2. Pastikan arah panah proses (ekspansi → kerja positif). 3. Hitung luas di bawah kurva (untuk isobarik <code>w_b = P Δv</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Air <code>1 kg</code> menguap penuh isobarik pada <code>P = 100 kPa</code> dari <code>v_f = 0,001 m³/kg</code> ke <code>v_g = 1,694 m³/kg</code>: kerja ekspansi <strong><code>w_b = 100 × 1,693 = 169,3 kJ/kg</code></strong>. Latihan: hitung kerja ekspansi <code>0,5 kg</code> air pada proses sama. Jawaban: <code>84,7 kJ</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada proses kuasi-statik sistem tertutup.</p>
<h4>Keterkaitan</h4><p>Melengkapi diagram <code>T–v</code> Bab 2/A.</p>
<h4>Kesalahan umum</h4><p>Tertukar arah garis konstan antara diagram <code>T–v</code> (isobar naik ke kanan) dan <code>P–v</code> (isoterm turun ke kanan).</p>
</details>
<details>
<summary><h3>C. Diagram Fase <code>P–T</code> dan Perilaku Anomali Air</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali kurva sublimasi, lebur, dan penguapan serta keunikan kemiringan kurva lebur air.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kurva sublimasi, lebur, dan penguapan serta keunikan kemiringan kurva lebur air.</p>
<h4>Poin bahasan</h4><p>Pada diagram <strong><code>P–T</code></strong>, ketiga daerah fase dipisahkan oleh tiga garis. Untuk hampir semua zat, garis lebur condong ke kanan; khusus <strong>air</strong> (yang memuai saat membeku!), garis leburnya condong sedikit <strong>ke kiri</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Titik tripel air: <strong><code>T_tr = 0,01 °C</code> (<code>273,16 K</code>), <code>P_tr = 0,6117 kPa</code></strong> (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot pasangan <code>(P, T)</code> pada diagram fase. 2. Cek apakah berada di bawah titik tripel (sublimasi langsung padat ↔ uap). 3. Cek apakah melampaui titik kritis (<em>supercritical</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Karena <code>P_tr = 0,6117 kPa</code>, proses <em>freeze-drying</em> makanan menurunkan tekanan di bawah <code>0,6 kPa</code> agar es langsung menyublim menjadi uap tanpa mencair! Latihan: apa wujud air pada <code>P = 0,3 kPa</code> dan <code>T = 5 °C</code>? Jawaban: uap (gas).</p>
<h4>Batas Cakupan</h4><p>Peta wujud zat makroskopik.</p>
<h4>Keterkaitan</h4><p>Menjelaskan konsep <em>supercritical boiler</em> pada subbab 2/D.</p>
<h4>Kesalahan umum</h4><p>Mengira titik beku air selalu <code>0 °C</code> pada semua tekanan sangat tinggi.</p>
</details>
<details>
<summary><h3>D. Titik Kritis dan Fluida Superkritis</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami kondisi di atas titik kritis tempat batas antara cairan dan gas menghilang sepenuhnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami kondisi di atas titik kritis tempat batas antara cairan dan gas menghilang sepenuhnya.</p>
<h4>Poin bahasan</h4><p>Saat <code>P &gt; P_cr</code> (<code>22,06 MPa</code> untuk air), tidak terjadi proses pendidihan mendatar maupun gelembung uap; densitas fluida berubah mulus dari padat seperti cair menjadi encer seperti gas (<strong>fluida superkritis</strong>).</p>
<h4>Definisi &amp; notasi</h4><p>Parameter kritis air: <code>T_cr = 373,95 °C</code>, <code>P_cr = 22,064 MPa</code>, <code>v_cr = 0,003106 m³/kg</code> (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan <code>P</code> dan <code>T</code> dengan nilai kritis zat. 2. Bila <code>P &gt; P_cr</code>, gunakan tabel <em>supercritical</em> (tidak ada <code>x</code> maupun <code>T_sat</code>!).</p>
<h4>Contoh &amp; latihan</h4><p>PLTU <em>ultra-supercritical</em> beroperasi pada <code>28–30 MPa</code> dan <code>600 °C</code> sehingga efisiensi termal melampaui <code>45%</code> tanpa drum pemisah uap–air. Latihan: berapa <code>T_cr</code> untuk <code>CO_2</code>? Jawaban: sekitar <code>31,0 °C</code> (<code>7,38 MPa</code>).</p>
<h4>Batas Cakupan</h4><p>Pengantar konsep; aplikasi PLTU superkritis di Buku 25–26.</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan batas atas kubah jenuh.</p>
<h4>Kesalahan umum</h4><p>Mencari nilai <code>h_fg</code> atau kualitas uap <code>x</code> pada tekanan <code>25 MPa</code> di atas titik kritis air.</p>
</details>
<details>
<summary><h3>E. Permukaan <code>P–v–T</code> 3D sebagai Peta Induk</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghubungkan proyeksi diagram <code>P–v</code>, <code>T–v</code>, dan <code>P–T</code> dari satu permukaan 3D utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan proyeksi diagram <code>P–v</code>, <code>T–v</code>, dan <code>P–T</code> dari satu permukaan 3D utuh.</p>
<h4>Poin bahasan</h4><p>Ketiga diagram 2D di atas hanyalah proyeksi ortogonal dari <strong>permukaan 3D <code>P–v–T</code></strong>: pandangan samping menghasilkan <code>P–T</code>, pandangan depan menghasilkan <code>P–v</code>, dan pandangan atas menghasilkan <code>T–v</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Di daerah padat–cair–uap pada <code>P–T</code>, garis triple terlihat sebagai satu <strong>titik</strong> padahal di 3D berupa <strong>garis lurus</strong> mendatar (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bayangkan arah pandang mata terhadap sumbu ketiga. 2. Pastikan transisi titik–ke–garis konsisten saat berpindah antar-diagram.</p>
<h4>Contoh &amp; latihan</h4><p>Saat mengecek perubahan dari <code>(200 kPa, 100 °C)</code> ke <code>(200 kPa, 200 °C)</code>, jalur meluncur pada bidang <code>P = konstan</code> di permukaan 3D melewati dataran kubah <code>120,2 °C</code> menuju daerah <em>superheated</em>. Latihan: wujud awal dan akhir contoh tersebut? Jawaban: awal cair terkompresi, akhir uap panas lanjut.</p>
<h4>Batas Cakupan</h4><p>Konsep visualisasi spasial; tidak menuntut penggambaran 3D manual.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh Bab 2 menuju perhitungan <code>x</code> Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mengira titik tripel hanya satu nilai <code>v</code> tunggal padahal volume campurannya membentang dari es hingga uap.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Kualitas Uap (x) dan Sifat Campuran Cair–Uap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguasai cara menghitung massa, volume, energi dalam, entalpi, dan entropi pada daerah dua fase jenuh menggunakan kualitas uap <code>x</code>.</p>
<details>
<summary><h3>A. Definisi Kualitas Uap (<code>x</code>) dan Rentang Nilainya</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung fraksi massa uap di dalam campuran cair–uap jenuh pada kesetimbangan termodinamika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung fraksi massa uap di dalam campuran cair–uap jenuh pada kesetimbangan termodinamika.</p>
<h4>Poin bahasan</h4><p><strong>Kualitas uap (<code>x</code>)</strong> adalah rasio massa uap (<code>m_g</code>) terhadap massa total campuran (<code>m_f + m_g</code>). Nilainya hanya bermakna <strong>di dalam kubah jenuh</strong> dengan rentang <strong><code>0 ≤ x ≤ 1</code></strong> (<code>0</code> = cair jenuh, <code>1</code> = uap jenuh).</p>
<h4>Definisi &amp; notasi</h4><p><code>x = m_g / (m_f + m_g)</code>; kelembapan (<em>moisture</em>) = <code>1 − x</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan sistem memang berada di dua fase jenuh. 2. Bagi massa uap dengan massa total. 3. Nyatakan dalam desimal (<code>0–1</code>) atau persen.</p>
<h4>Contoh &amp; latihan</h4><p>Tangki berisi <code>0,2 kg</code> air cair jenuh dan <code>1,8 kg</code> uap jenuh (<code>m_tot = 2,0 kg</code>): kualitas uap <strong><code>x = 1,8 / 2,0 = 0,90</code> (<code>90%</code>)</strong>. Latihan: hitung <code>m_f</code> dan <code>m_g</code> untuk <code>5 kg</code> campuran dengan <code>x = 0,35</code>. Jawaban: <code>m_f = 3,25 kg</code>, <code>m_g = 1,75 kg</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak pernah berlaku untuk cair terkompresi atau uap panas lanjut.</p>
<h4>Keterkaitan</h4><p>Alat hitung wajib untuk seluruh Bab 3–7.</p>
<h4>Kesalahan umum</h4><p>Menyebut kualitas uap <code>x = 1,2</code> untuk uap panas lanjut atau <code>x = −0,1</code> untuk cair dingin.</p>
</details>
<details>
<summary><h3>B. Rumus Rata-Rata Properti Campuran (<code>y = y_f + x · y_fg</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung <code>v</code>, <code>u</code>, <code>h</code>, dan <code>s</code> campuran jenuh secara cepat dari data tabel <code>f</code> dan <code>g</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <code>v</code>, <code>u</code>, <code>h</code>, dan <code>s</code> campuran jenuh secara cepat dari data tabel <code>f</code> dan <code>g</code>.</p>
<h4>Poin bahasan</h4><p>Karena sifat ekstensif bersifat aditif, setiap sifat spesifik campuran jenuh <code>y</code> berada secara linier di antara nilai cair jenuh <code>y_f</code> dan uap jenuh <code>y_g</code> mengikuti rasio <strong><code>x</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>y = y_f + x · y_fg = (1 − x) y_f + x y_g</code>, dengan <code>y_fg = y_g − y_f</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>y_f</code>, <code>y_g</code>, dan <code>y_fg</code> pada <code>T</code> atau <code>P</code> jenuh. 2. Kalikan <code>y_fg</code> dengan <code>x</code>. 3. Jumlahkan dengan <code>y_f</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Uap pada <code>100 °C</code>: <code>h_f = 419,17 kJ/kg</code>, <code>h_fg = 2256,4 kJ/kg</code>. Untuk <code>x = 0,80</code>: <strong><code>h = 419,17 + 0,8(2256,4) = 2224,3 kJ/kg</code></strong>. Latihan: hitung <code>h</code> bila <code>x = 0,25</code>. Jawaban: <code>983,3 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku identik untuk <code>v</code>, <code>u</code>, <code>h</code>, dan <code>s</code> (tetapi tidak untuk <code>T</code> atau <code>P</code>!).</p>
<h4>Keterkaitan</h4><p>Inti perhitungan seluruh soal tangki dan turbin uap basah.</p>
<h4>Kesalahan umum</h4><p>Menggunakan fraksi <strong>volume</strong> alih-alih fraksi <strong>massa</strong> <code>x</code> saat menghitung <code>h</code> atau <code>u</code>.</p>
</details>
<details>
<summary><h3>C. Menentukan <code>x</code> Balik dari Sifat <code>v</code>, <code>u</code>, <code>h</code>, atau <code>s</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membalik rumus linear campuran untuk menemukan apakah suatu keadaan berada di dalam kubah jenuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membalik rumus linear campuran untuk menemukan apakah suatu keadaan berada di dalam kubah jenuh.</p>
<h4>Poin bahasan</h4><p>Jika diketahui <code>(P, v)</code> atau <code>(T, h)</code>, bandingkan nilai properti tersebut terhadap <code>y_f</code> dan <code>y_g</code>. Jika <strong><code>y_f ≤ y ≤ y_g</code></strong>, sistem pasti dua fase jenuh dan <code>x</code> langsung didapat.</p>
<h4>Definisi &amp; notasi</h4><p><code>x = (y − y_f) / y_fg</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>y_f</code> dan <code>y_g</code> pada <code>P</code> atau <code>T</code> soal. 2. Jika <code>y &lt; y_f</code> → cair terkompresi; jika <code>y &gt; y_g</code> → <em>superheated</em>. 3. Jika di antaranya, hitung <code>x</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Air pada <code>200 kPa</code> (<code>v_f = 0,001061</code>, <code>v_g = 0,8858 m³/kg</code>) memiliki <code>v = 0,40 m³/kg</code>. Karena <code>v_f &lt; v &lt; v_g</code>, wujudnya campuran dua fase dengan <strong><code>x = (0,40 − 0,001061)/(0,8858 − 0,001061) = 0,451</code> (<code>45,1%</code>)</strong>. Latihan: bagaimana wujud bila <code>v = 1,2 m³/kg</code>? Jawaban: uap panas lanjut (<em>superheated</em>).</p>
<h4>Batas Cakupan</h4><p>Langkah diagnostik fase nomor satu dalam termodinamika.</p>
<h4>Keterkaitan</h4><p>Keterampilan inti penggunaan tabel uap Bab 4.</p>
<h4>Kesalahan umum</h4><p>Langsung mencari nilai <code>v</code> di tabel uap panas lanjut tanpa mengecek apakah <code>v ≤ v_g</code>.</p>
</details>
<details>
<summary><h3>D. Jebakan Fraksi Volume Uap vs Fraksi Massa (<code>x</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan betapa jauhnya perbedaan antara persentase volume yang tampak terisi uap dan kualitas massa <code>x</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan betapa jauhnya perbedaan antara persentase volume yang tampak terisi uap dan kualitas massa <code>x</code>.</p>
<h4>Poin bahasan</h4><p>Karena massa jenis air cair ratusan kali lebih besar dari uap, campuran dengan <strong><code>x = 0,10</code> (<code>10%</code> massa uap)</strong> sering terlihat seolah <strong><code>99%</code> ruang tangki dipenuhi uap</strong>!</p>
<h4>Definisi &amp; notasi</h4><p><code>V_g / V_tot = (x v_g) / [x v_g + (1 − x) v_f]</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung volume cair <code>V_f = m_f v_f</code> dan volume uap <code>V_g = m_g v_g</code>. 2. Bandingkan rasio <code>V_g / V_tot</code> terhadap <code>x</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Air pada <code>100 kPa</code> (<code>v_f = 0,001043</code>, <code>v_g = 1,694 m³/kg</code>) dengan <strong><code>x = 0,01</code> (<code>1%</code> massa uap!)</strong>: <code>V_g = 0,01694</code>, <code>V_f = 0,00103</code>, sehingga <strong>fraksi volume uap = <code>94,3%</code></strong>! Latihan: hitung fraksi volume uap untuk <code>x = 0,50</code>. Jawaban: <code>99,94%</code>.</p>
<h4>Batas Cakupan</h4><p>Wawasan fisis sangat penting pada ketel uap dan pipa dua fasa.</p>
<h4>Keterkaitan</h4><p>Melengkapi subbab 3/A.</p>
<h4>Kesalahan umum</h4><p>Melihat kaca penduga (<em>sight glass</em>) tangki separuh penuh air lalu mengira kualitas uapnya <code>x = 0,5</code>.</p>
</details>
<details>
<summary><h3>E. Proses Isochorik pada Tangki Kaku Berisi Campuran Jenuh</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis apa yang terjadi saat tangki tertutup kaku (<code>v = konstan</code>) berisi air dua fase dipanaskan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis apa yang terjadi saat tangki tertutup kaku (<code>v = konstan</code>) berisi air dua fase dipanaskan.</p>
<h4>Poin bahasan</h4><p>Saat tangki dipanaskan, <code>P</code> dan <code>T</code> naik. Bila <code>v &lt; v_cr</code>, batas cair bergeser ke kanan hingga seluruh ruang penuh <strong>cair</strong>; bila <code>v &gt; v_cr</code>, batas uap bergeser ke kiri hingga seluruh uap menjadi <strong>kering (<code>x = 1</code>)</strong> lalu <em>superheated</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Pada proses kaku: <strong><code>v_2 = v_1 = V / m</code></strong> tetap konstan selama tidak ada kebocoran (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>v_1 = V / m</code>. 2. Bandingkan dengan <code>v_cr</code> (<code>0,003106 m³/kg</code> untuk air). 3. Cari <code>T_2</code> atau <code>P_2</code> di mana <code>v_g(T_2) = v_1</code> atau <code>v_f(T_2) = v_1</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Tangki kaku <code>1 m³</code> berisi <code>2 kg</code> air (<code>v = 0,5 m³/kg &gt; v_cr</code>). Saat dipanaskan hingga <code>x_2 = 1</code>, seluruh cairan menguap tepat ketika <code>v_g = 0,5 m³/kg</code> (<code>P_2 ≈ 380 kPa</code>, <code>T_2 ≈ 142 °C</code>). Latihan: apakah permukaan cair di tangki akan <em>naik</em> atau <em>turun</em> bila <code>v = 0,002 m³/kg &lt; v_cr</code>? Jawaban: naik hingga penuh cairan!</p>
<h4>Batas Cakupan</h4><p>Analisis proses klasik diagram <code>T–v</code>.</p>
<h4>Keterkaitan</h4><p>Penutup konsep dua fase menuju pembacaan tabel Bab 4–6.</p>
<h4>Kesalahan umum</h4><p>Mengira memanaskan campuran cair–uap selalu membuat seluruh air menguap menjadi gas.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Membaca Tabel Uap Jenuh dan Uap Panas Lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih navigasi cepat dan interpolasi linier pada tabel sifat air berdasarkan formulasi standar IAPWS-IF97.</p>
<details>
<summary><h3>A. Struktur Tabel Jenuh (Basis Suhu vs Basis Tekanan)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih tabel masuk yang paling efisien sesuai besaran diketahui (<code>T</code> atau <code>P</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih tabel masuk yang paling efisien sesuai besaran diketahui (<code>T</code> atau <code>P</code>).</p>
<h4>Poin bahasan</h4><p>Tabel jenuh selalu terbit berpasangan: <strong>Tabel Temperatur</strong> (bilangan bulat <code>T</code>, mencari <code>P_sat</code>) dan <strong>Tabel Tekanan</strong> (bilangan bulat <code>P</code>, mencari <code>T_sat</code>). Keduanya berisi data fisik identik.</p>
<h4>Definisi &amp; notasi</h4><p>Standar rujukan modern sifat air industri: <strong>IAPWS-IF97</strong> (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bila soal memberi <code>T</code> bulat (misal <code>120 °C</code>), buka Tabel Temperatur. 2. Bila memberi <code>P</code> bulat (misal <code>500 kPa</code>), buka Tabel Tekanan. 3. Pastikan semua satuan (<code>kPa</code> vs <code>MPa</code>, <code>kJ/kg</code>) terbaca tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>T = 120 °C</code>, Tabel Temperatur langsung memberi <code>P_sat = 198,67 kPa</code>, <code>h_f = 503,81</code>, <code>h_fg = 2202,1</code>, <code>h_g = 2706,0 kJ/kg</code>. Latihan: berapa <code>h_fg</code> pada <code>T = 120 °C</code> jika dihitung <code>h_g − h_f</code>? Jawaban: <code>2202,2 kJ/kg</code> (selisih pembulatan <code>0,1</code>).</p>
<h4>Batas Cakupan</h4><p>Fokus pada air (<code>H_2O</code>); tata cara identik untuk refrigeran <code>R-134a</code> atau amonia.</p>
<h4>Keterkaitan</h4><p>Pintu masuk utama seluruh perhitungan siklus daya Buku 25–26.</p>
<h4>Kesalahan umum</h4><p>Salah menyalin kolom <code>u_fg</code> padahal yang diminta <code>h_fg</code>.</p>
</details>
<details>
<summary><h3>B. Navigasi Tabel Uap Panas Lanjut (<em>Superheated Vapor</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan kondisi uap di sebelah kanan kubah jenuh menggunakan pasangan independen <code>(P, T)</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kondisi uap di sebelah kanan kubah jenuh menggunakan pasangan independen <code>(P, T)</code>.</p>
<h4>Poin bahasan</h4><p>Uap berstatus <strong>superheated</strong> bila salah satu syarat terpenuhi: <strong><code>T &gt; T_sat(P)</code></strong>, <strong><code>P &lt; P_sat(T)</code></strong>, <strong><code>v &gt; v_g</code></strong>, <strong><code>u &gt; u_g</code></strong>, <strong><code>h &gt; h_g</code></strong>, atau <strong><code>s &gt; s_g</code></strong>. Nilai <code>T − T_sat</code> disebut <strong>derajat superheat</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΔT_sh = T − T_sat(P)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek posisi fase terlebih dahulu. 2. Masuk ke blok tekanan <code>P</code> yang sesuai di Tabel Superheated. 3. Baca baris suhu <code>T</code> untuk memperoleh <code>v, u, h, s</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Uap pada <code>P = 1,0 MPa</code> (<code>T_sat = 179,9 °C</code>) dan <code>T = 300 °C</code> adalah <em>superheated</em> dengan <code>ΔT_sh = 120,1 °C</code>. Dari tabel terbaca <code>v = 0,25799 m³/kg</code>, <code>h = 3051,6 kJ/kg</code>, <code>s = 7,1246 kJ/kg·K</code>. Latihan: apakah uap <code>1,0 MPa</code> pada <code>150 °C</code> bersifat <em>superheated</em>? Jawaban: tidak, melainkan cair terkompresi (<code>150 &lt; 179,9 °C</code>).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup region uap amat panas di atas <code>1300 °C</code>.</p>
<h4>Keterkaitan</h4><p>Digunakan luas pada turbin uap dan <em>superheater</em> boiler.</p>
<h4>Kesalahan umum</h4><p>Membaca nilai blok <code>P = 0,1 MPa</code> padahal soal menyebut <code>1,0 MPa</code>.</p>
</details>
<details>
<summary><h3>C. Teknik Interpolasi Linier Satu Arah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung sifat zat di antara dua baris tabel secara presisi ketika nilai <code>T</code> atau <code>P</code> tidak bulat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sifat zat di antara dua baris tabel secara presisi ketika nilai <code>T</code> atau <code>P</code> tidak bulat.</p>
<h4>Poin bahasan</h4><p>Ketika nilai target <code>x</code> terletak di antara <code>x_1</code> dan <code>x_2</code>, nilai sifat <code>y</code> diaproksimasi secara garis lurus memakai rasio fraksi posisi <code>f = (x − x_1)/(x_2 − x_1)</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>y = y_1 + [(x − x_1)/(x_2 − x_1)] · (y_2 − y_1)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil baris bawah <code>(x_1, y_1)</code> dan atas <code>(x_2, y_2)</code>. 2. Hitung fraksi posisi <code>f ∈ (0, 1)</code>. 3. Hitung <code>y = y_1 + f(y_2 − y_1)</code> dan cek bahwa <code>y</code> jatuh di antara <code>y_1</code> dan <code>y_2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Mencari <code>h</code> uap <code>1,0 MPa</code> pada <code>T = 275 °C</code> di antara <code>250 °C</code> (<code>2943,1 kJ/kg</code>) dan <code>300 °C</code> (<code>3051,6 kJ/kg</code>): <code>f = 25/50 = 0,5</code> → <strong><code>h = 2943,1 + 0,5(108,5) = 2997,4 kJ/kg</code></strong>. Latihan: hitung <code>h</code> pada <code>T = 260 °C</code>. Jawaban: <code>2964,8 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Akurat untuk selisih baris tabel yang rapat; di dekat titik kritis kurva sangat melengkung.</p>
<h4>Keterkaitan</h4><p>Keterampilan numerik paling sering dipakai dalam ujian maupun audit teknik.</p>
<h4>Kesalahan umum</h4><p>Salah tanda saat melakukan interpolasi ketika nilai <code>y</code> menurun sementara <code>x</code> naik (misal <code>h_fg</code>).</p>
</details>
<details>
<summary><h3>D. Interpolasi Ganda (Bilinier) pada Tabel Superheated</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan sifat zat saat baik tekanan <code>P</code> maupun suhu <code>T</code> jatuh di antara baris dan blok tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan sifat zat saat baik tekanan <code>P</code> maupun suhu <code>T</code> jatuh di antara baris dan blok tabel.</p>
<h4>Poin bahasan</h4><p>Untuk pasangan <code>(P, T)</code> tak bulat, lakukan <strong>3 kali interpolasi linier</strong>: (1) interpolasi <code>T</code> di blok <code>P_1</code>; (2) interpolasi <code>T</code> di blok <code>P_2</code>; lalu (3) interpolasi <code>P</code> di antara kedua hasil tersebut.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan interpolasi (<code>T</code> dulu atau <code>P</code> dulu) memberikan hasil identik secara matematis (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan dua blok <code>P_1, P_2</code> yang mengapit <code>P</code>. 2. Cari <code>y(P_1, T)</code> dan <code>y(P_2, T)</code>. 3. Interpolasikan keduanya terhadap <code>P</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Mencari <code>h(0,9 MPa, 275 °C)</code> di antara <code>P_1 = 0,8 MPa</code> (<code>h = 3001,9</code>) dan <code>P_2 = 1,0 MPa</code> (<code>h = 2997,4</code>): karena <code>0,9</code> tepat di tengah, <strong><code>h ≈ 2999,7 kJ/kg</code></strong>. Latihan: hitung <code>h(0,85 MPa, 275 °C)</code>. Jawaban: <code>3000,8 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Alternatif modern cepat: gunakan pustaka Python <code>CoolProp</code> atau <code>iapws</code> (Bab 15).</p>
<h4>Keterkaitan</h4><p>Melengkapi interpolasi tunggal Bab 4/C.</p>
<h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika <code>50/50</code> padahal <code>P</code> lebih dekat ke salah satu blok.</p>
</details>
<details>
<summary><h3>E. Cairan Terkompresi (<em>Compressed / Subcooled Liquid</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menangani cairan bertekanan tinggi (<code>T &lt; T_sat(P)</code>) menggunakan aproksimasi cair jenuh yang sangat akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani cairan bertekanan tinggi (<code>T &lt; T_sat(P)</code>) menggunakan aproksimasi cair jenuh yang sangat akurat.</p>
<h4>Poin bahasan</h4><p>Sifat cairan hampir <strong>tidak peka terhadap tekanan</strong>! Oleh karena itu, ketika tabel cair terkompresi tidak tersedia (umum di bawah <code>5 MPa</code>), cukup gunakan nilai <strong>cair jenuh pada suhu <code>T</code> yang sama</strong> — dengan koreksi opsional pada entalpi <code>h</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>v ≈ v_f(T)</code>, <code>u ≈ u_f(T)</code>, <code>s ≈ s_f(T)</code>, dan <strong><code>h ≈ h_f(T) + v_f(T) [P − P_sat(T)]</code></strong> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>T &lt; T_sat(P)</code>. 2. Ambil <code>v_f, u_f, s_f, h_f</code> pada <strong>suhu <code>T</code></strong>, bukan pada tekanan <code>P</code>! 3. Tambahkan suku <code>v_f (P − P_sat)</code> pada <code>h</code> bila <code>P</code> tinggi (<code>&gt; 1 MPa</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Air cair <code>T = 40 °C</code>, <code>P = 5 MPa</code> (<code>v_f = 0,001008 m³/kg</code>, <code>h_f = 167,5 kJ/kg</code>, <code>P_sat = 7,4 kPa</code>): <strong><code>h ≈ 167,5 + 0,001008(4992,6) = 172,5 kJ/kg</code></strong> (selisih <code>5 kJ/kg</code>, akurat <code>&lt; 0,1%</code>!). Latihan: mengapa <strong>dilarang</strong> membaca <code>h_f</code> pada tekanan <code>5 MPa</code>? Jawaban: <code>h_f(5 MPa)</code> bersuhu <code>264 °C</code> (<code>1154 kJ/kg</code> — meleset <code>1000 kJ/kg</code>!).</p>
<h4>Batas Cakupan</h4><p>Koreksi penting untuk kerja pompa air boiler (<code>w_p = v_f ΔP</code>).</p>
<h4>Keterkaitan</h4><p>Melengkapi seluruh 3 region utama air.</p>
<h4>Kesalahan umum</h4><p>Mengambil data cair terkompresi dari baris <code>P</code> alih-alih baris <code>T</code>.</p>
</details>
<details>
<summary><h3>F. Contoh Interpolasi Terbalik: Mencari <code>T</code> dari <code>(P, h)</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan suhu uap panas lanjut ketika nilai yang diketahui adalah pasangan <code>(P, h)</code> atau <code>(P, s)</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan suhu uap panas lanjut ketika nilai yang diketahui adalah pasangan <code>(P, h)</code> atau <code>(P, s)</code>.</p>
<h4>Poin bahasan</h4><p>Dalam perhitungan turbin aktual dan <em>throttling</em>, nilai <code>h_2</code> atau <code>s_2</code> didapat terlebih dahulu, lalu kita membalik interpolasi di dalam blok tekanan <code>P_2</code> untuk menemukan suhu <strong><code>T_2</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_2 = T_a + [(h_2 − h_a)/(h_b − h_a)] · (T_b − T_a)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masuk ke blok tekanan <code>P_2</code>. 2. Cari dua baris <code>h_a &lt; h_2 &lt; h_b</code>. 3. Interpolasikan <code>T</code> secara linier.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>P_2 = 0,2 MPa</code>, diketahui <code>h_2 = 2800 kJ/kg</code>. Di tabel, <code>150 °C</code> memberi <code>2769,1</code> dan <code>200 °C</code> memberi <code>2870,7</code>: <strong><code>T_2 = 150 + [(2800 − 2769,1)/101,6] × 50 = 165,2 °C</code></strong>. Latihan: cari <code>T_2</code> jika <code>h_2 = 2820 kJ/kg</code>. Jawaban: <code>175,0 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Keterampilan wajib saat menutup soal ekspansi turbin atau katup pencekik.</p>
<h4>Keterkaitan</h4><p>Melengkapi interpolasi maju Bab 4/C.</p>
<h4>Kesalahan umum</h4><p>Mengira tabel hanya bisa dibaca dari <code>(P, T)</code> menuju <code>h</code>, bukan sebaliknya.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Diagram T-s dan Diagram h-s (Mollier)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguasai dua diagram energi–entropi utama yang dipakai sehari-hari dalam analisis turbin, pompa, kompresor, dan nosel uap.</p>
<details>
<summary><h3>A. Diagram <code>T–s</code> dan Makna Luas Daerah di Bawah Kurva</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membaca proses reversibel, isentropik, dan isothermal langsung sebagai bentuk geometris pada diagram <code>T–s</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca proses reversibel, isentropik, dan isothermal langsung sebagai bentuk geometris pada diagram <code>T–s</code>.</p>
<h4>Poin bahasan</h4><p>Untuk proses reversibel secara internal, kalor per satuan massa sama dengan <strong><code>q_rev = ∫ T ds</code></strong>. Oleh karena itu, garis <strong>isentropik</strong> tampak <strong>vertikal lurus</strong> (<code>s = konstan</code>) dan garis <strong>isotermal</strong> tampak <strong>mendatar lurus</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δs = ∫ δq_rev / T</code>; pada kubah jenuh: <code>s_fg = h_fg / T_sat</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gambar kubah <code>T–s</code>. 2. Tarik garis vertikal turun untuk ekspansi turbin isentropik (<code>s_2s = s_1</code>). 3. Cek apakah titik akhir jatuh di dalam kubah (uap basah) atau di luar (<em>superheated</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Uap pada <code>100 °C</code> (<code>373,15 K</code>) memiliki <code>h_fg = 2256,4 kJ/kg</code>: maka <code>s_fg = 2256,4 / 373,15 = 6,047 kJ/kg·K</code>. Latihan: hitung luas persegi di bawah garis penguapan <code>100 °C</code> dari <code>s_f</code> ke <code>s_g</code>. Jawaban: tepat <code>2256,4 kJ/kg</code> (<code>= h_fg</code>).</p>
<h4>Batas Cakupan</h4><p>Dasar visualisasi seluruh siklus Rankine dan refrigerasi.</p>
<h4>Keterkaitan</h4><p>Pasangan langsung diagram Mollier <code>h–s</code> Bab 5/B.</p>
<h4>Kesalahan umum</h4><p>Mengira garis proses isentropik pada turbin nyata tetap vertikal lurus meski ada rugi gesek (<code>s_2 &gt; s_1</code>).</p>
</details>
<details>
<summary><h3>B. Diagram <code>h–s</code> (Mollier) untuk Ekspansi Turbin Uap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan diagram Mollier untuk membaca cepat kerja turbin (<code>Δh</code>), derajat <em>superheat</em>, dan kualitas uap keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan diagram Mollier untuk membaca cepat kerja turbin (<code>Δh</code>), derajat <em>superheat</em>, dan kualitas uap keluar.</p>
<h4>Poin bahasan</h4><p>Pada <strong>diagram Mollier (<code>h–s</code>)</strong>, selisih vertikal antar-titik langsung memberikan <strong>kerja turbin (<code>w_t = h_1 − h_2</code>)</strong>. Garis tekanan tetap melandai ke kanan atas, dan garis <code>x</code> konstan berjajar rapi di sisi bawah kubah.</p>
<h4>Definisi &amp; notasi</h4><p>Efisiensi isentropik turbin: <code>η_t = (h_1 − h_2) / (h_1 − h_2s)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tandai titik masuk <code>(P_1, T_1)</code> di zona <em>superheated</em>. 2. Tarik garis vertikal turun ke isobar <code>P_2</code> untuk memperoleh <code>h_2s</code> dan <code>x_2s</code>. 3. Hitung <code>h_2 = h_1 − η_t(h_1 − h_2s)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Uap <code>h_1 = 3200 kJ/kg</code>, turun isentropik ke <code>h_2s = 2300 kJ/kg</code> (<code>w_s = 900 kJ/kg</code>). Dengan <code>η_t = 0,85</code>, kerja aktual <strong><code>w_t = 765 kJ/kg</code></strong> dan <code>h_2 = 2435 kJ/kg</code>. Latihan: arah mana titik <code>2</code> bergeser dibanding <code>2s</code>? Jawaban: ke kanan-atas (<code>h_2 &gt; h_2s</code> dan <code>s_2 &gt; s_1</code>).</p>
<h4>Batas Cakupan</h4><p>Fokus pada ekspansi uap; jarang memuat daerah cair penuh.</p>
<h4>Keterkaitan</h4><p>Jembatan praktis menuju analisis turbin uap Buku 25.</p>
<h4>Kesalahan umum</h4><p>Membaca <code>h_2s</code> pada garis suhu konstan alih-alih garis tekanan keluar <code>P_2</code>.</p>
</details>
<details>
<summary><h3>C. Proses Isentalpik (<em>Throttling</em>) pada Katup Ekspansi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa pencekikan uap atau refrigeran melewati katup tidak mengubah entalpi (<code>h_2 = h_1</code>) meski suhu turun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa pencekikan uap atau refrigeran melewati katup tidak mengubah entalpi (<code>h_2 = h_1</code>) meski suhu turun.</p>
<h4>Poin bahasan</h4><p>Dalam proses <strong>throttling</strong> adiabatik tanpa kerja poros, persamaan energi aliran tunak menyusut menjadi <strong><code>h_2 = h_1</code></strong> (garis mendatar pada diagram Mollier!). Entropi selalu naik (<code>s_2 &gt; s_1</code>) akibat ireversibilitas gesekan.</p>
<h4>Definisi &amp; notasi</h4><p><code>h_2 = h_1</code> (umumnya kualitas uap <code>x</code> meningkat tajam atau uap makin kering) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil nilai <code>h_1</code> di hulu katup. 2. Pindah secara mendatar ke isobar <code>P_2</code> di hilir. 3. Baca suhu <code>T_2</code> atau kualitas <code>x_2</code> di hilir.</p>
<h4>Contoh &amp; latihan</h4><p>Uap kering jenuh <code>1,0 MPa</code> (<code>h_1 = 2777 kJ/kg</code>) dicekik ke <code>0,2 MPa</code> (<code>h_g = 2706 kJ/kg</code>): karena <code>2777 &gt; 2706</code>, uap keluar menjadi <strong>uap panas lanjut (<code>T_2 ≈ 154 °C</code>)</strong>! Latihan: mengapa katup pencekik biasa dipakai pada <em>calorimeter</em> pengukur kualitas uap? Jawaban: karena sedikit <em>moisture</em> langsung menguap sehingga <code>(P_2, T_2)</code> mudah diukur.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada katup ekspansi, pipa kapiler, dan <em>orifice</em> terisolasi.</p>
<h4>Keterkaitan</h4><p>Kontras terhadap proses isentropik turbin Bab 5/B.</p>
<h4>Kesalahan umum</h4><p>Mengira katup pencekik adalah proses isentropik (<code>s_2 = s_1</code>).</p>
</details>
<details>
<summary><h3>D. Batas Kualitas Uap Minimum di Keluaran Turbin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa uap keluar turbin uap wajib dijaga pada <code>x_2 ≥ 0,88–0,90</code> demi keselamatan sudu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa uap keluar turbin uap wajib dijaga pada <code>x_2 ≥ 0,88–0,90</code> demi keselamatan sudu.</p>
<h4>Poin bahasan</h4><p>Tetesan air cair berkecepatan ratusan <code>m/s</code> di tingkat akhir turbin menumbuk ujung sudu seperti peluru kecil (<strong>water droplet erosion</strong>), menggerus logam dan memangkas efisiensi turbin.</p>
<h4>Definisi &amp; notasi</h4><p>Batas umum industri: <strong><code>x_2 ≥ 0,88</code></strong> (<code>moisture ≤ 12%</code>) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>x_2</code> aktual di ujung ekspansi turbin. 2. Bila <code>&lt; 0,88</code>, naikkan suhu <em>superheat</em> masuk atau tambahkan pemanasan ulang (<em>reheat</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>h_2 = 2300 kJ/kg</code> pada <code>10 kPa</code> (<code>h_f = 192</code>, <code>h_fg = 2392</code>), maka <code>x_2 = (2300 − 192)/2392 = 0,881</code> (pas di ambang aman!). Latihan: bagaimana <code>reheat</code> memperbaiki <code>x_2</code>? Jawaban: menggeser titik mulai ekspansi jauh ke kanan (entropi lebih tinggi).</p>
<h4>Batas Cakupan</h4><p>Alasan praktis penggunaan <em>superheater</em> dan <em>reheater</em> di PLTU.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kualitas uap Bab 3 dengan desain PLTU.</p>
<h4>Kesalahan umum</h4><p>Menaikkan tekanan boiler tinggi tanpa menaikkan suhu masuk sehingga keluaran turbin terlalu basah.</p>
</details>
<details>
<summary><h3>E. Penggunaan <code>T–s</code> untuk Membedakan Proses Reversibel &amp; Ireversibel</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memverifikasi hukum kedua termodinamika secara visual melalui kemiringan garis ke kanan (<code>Δs_gen ≥ 0</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi hukum kedua termodinamika secara visual melalui kemiringan garis ke kanan (<code>Δs_gen ≥ 0</code>).</p>
<h4>Poin bahasan</h4><p>Pada proses adiabatik sejati, entropi sistem terisolasi atau fluida kerja <strong>tidak boleh menurun</strong> (<code>s_2 ≥ s_1</code>). Proses yang bergerak ke kiri secara adiabatik mustahil terjadi di alam.</p>
<h4>Definisi &amp; notasi</h4><p><code>s_gen = Δs_sistem − Σ(Q_k / T_k) ≥ 0</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot titik awal dan akhir pada <code>T–s</code>. 2. Untuk proses adiabatik, cek <code>s_2 − s_1 ≥ 0</code>. 3. Besar pergeseran ke kanan sebanding dengan rugi ireversibilitas (<code>T_0 s_gen</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Kompresor adiabatik dengan <code>s_1 = 6,80</code> dan klaim <code>s_2 = 6,65 kJ/kg·K</code> jelas <strong>mustahil</strong> (<code>s_gen = −0,15 &lt; 0</code>). Latihan: apakah <code>s_2 &lt; s_1</code> boleh terjadi bila kompresor <em>didinginkan</em> (melepas kalor)? Jawaban: ya, karena kalor keluar membawa entropi keluar.</p>
<h4>Batas Cakupan</h4><p>Filter verifikasi kelayakan fisik setiap analisis siklus.</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan diagram energi–entropi.</p>
<h4>Kesalahan umum</h4><p>Mengira entropi fluida tidak boleh turun dalam kondisi apa pun termasuk saat didinginkan.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Faktor Kompresibilitas (Z) dan Perilaku Gas Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani daerah uap dekat kubah jenuh dan gas bertekanan tinggi dengan gas ideal melalui faktor koreksi <code>Z</code>.</p>
<details>
<summary><h3>A. Definisi Faktor Kompresibilitas (<code>Z = P v / (R T)</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur secara kuantitatif seberapa jauh penyimpangan gas nyata terhadap model gas ideal (<code>Z = 1</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur secara kuantitatif seberapa jauh penyimpangan gas nyata terhadap model gas ideal (<code>Z = 1</code>).</p>
<h4>Poin bahasan</h4><p>Ketika molekul gas berdekatan pada tekanan tinggi atau suhu rendah, gaya tarik–tolak antar-molekul merusak persamaan <code>P v = R T</code>. <strong>Faktor kompresibilitas <code>Z</code></strong> menampung penyimpangan itu secara langsung.</p>
<h4>Definisi &amp; notasi</h4><p><code>Z = P v / (R T) = v_aktual / v_ideal</code> (gas ideal memiliki <strong><code>Z = 1</code></strong>) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>Z</code> jika <code>P, v, T</code> diketahui. 2. Atau cari <code>Z</code> dari diagram tereduksi untuk menghitung <code>v = Z R T / P</code>. 3. Anggap gas ideal aman bila <code>|Z − 1| &lt; 0,03</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Uap air pada <code>P = 10 MPa</code>, <code>T = 500 °C</code> (<code>773 K</code>, <code>R = 0,4615 kJ/kg·K</code>): tabel memberi <code>v = 0,03281 m³/kg</code>, sehingga <code>Z = (10.000 × 0,03281)/(0,4615 × 773) = 0,920</code> (galat <code>8%</code> bila dianggap gas ideal!). Latihan: berapa <code>Z</code> uap air pada <code>10 kPa</code>, <code>500 °C</code>? Jawaban: <code>~1,000</code> (ideal sempurna).</p>
<h4>Batas Cakupan</h4><p>Khusus penyimpangan gas nyata; proses politropik gas ideal ada di Buku 64.</p>
<h4>Keterkaitan</h4><p>Kriteria ilmiah kapan harus beralih dari <code>Pv = RT</code> ke tabel uap.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>Pv = RT</code> untuk uap air bertekanan tinggi tepat di sekitar kubah jenuh.</p>
</details>
<details>
<summary><h3>B. Prinsip Keadaan Bersesuaian (<em>Corresponding States</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa seluruh gas berbeda membentuk satu kurva universal ketika dinormalisasi terhadap titik kritisnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa seluruh gas berbeda membentuk satu kurva universal ketika dinormalisasi terhadap titik kritisnya.</p>
<h4>Poin bahasan</h4><p>Jika tekanan dan suhu dibagi nilai kritis masing-masing zat, terbentuk <strong>tekanan tereduksi <code>P_R = P / P_cr</code></strong> dan <strong>suhu tereduksi <code>T_R = T / T_cr</code></strong>. Seluruh gas memiliki nilai <code>Z</code> hampir sama pada <code>(P_R, T_R)</code> identik.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_R = P / P_cr</code>, <code>T_R = T / T_cr</code> (<code>T</code> dan <code>T_cr</code> wajib dalam <strong>kelvin</strong>!) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil <code>T_cr (K)</code> dan <code>P_cr (MPa)</code> dari tabel konstanta kritis. 2. Hitung <code>T_R</code> dan <code>P_R</code>. 3. Baca <code>Z</code> pada bagan kompresibilitas umum (<em>Nelson–Obert</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Nitrogen (<code>T_cr = 126,2 K</code>, <code>P_cr = 3,39 MPa</code>) pada <code>300 K</code> dan <code>6,78 MPa</code>: <code>T_R = 2,38</code>, <code>P_R = 2,0</code> → <code>Z ≈ 0,99</code> (nyaris ideal meski bertekanan <code>68 bar</code>!). Latihan: hitung <code>P_R</code> dan <code>T_R</code> untuk air pada <code>22,06 MPa</code>, <code>374 °C</code>. Jawaban: <code>P_R = 1,0</code>, <code>T_R = 1,0</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan umum akurat ~<code>2–5%</code> untuk gas non-polar sederhana.</p>
<h4>Keterkaitan</h4><p>Alat hebat saat tabel sifat spesifik gas tertentu tidak tersedia.</p>
<h4>Kesalahan umum</h4><p>Menghitung rasio <code>T_R = T / T_cr</code> memakai derajat Celsius alih-alih kelvin.</p>
</details>
<details>
<summary><h3>C. Kapan Gas Nyata Berperilaku seperti Gas Ideal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali dua kondisi universal di mana model gas ideal sangat akurat tanpa bagan <code>Z</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali dua kondisi universal di mana model gas ideal sangat akurat tanpa bagan <code>Z</code>.</p>
<h4>Poin bahasan</h4><p>Gas nyata mendekati perilaku ideal (<code>Z → 1</code>) pada dua kondisi: <strong>(1) tekanan amat rendah (<code>P_R ≪ 1</code>)</strong> terlepas dari suhunya, dan <strong>(2) suhu amat tinggi (<code>T_R &gt; 2</code>)</strong> kecuali pada tekanan ekstrem.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk air pada <code>P &lt; 100 kPa</code> atau <code>T &gt; 700 °C</code>, galat gas ideal umumnya di bawah <code>1%</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek <code>P_R</code> dan <code>T_R</code>. 2. Bila <code>P_R &lt; 0,1</code> atau <code>T_R &gt; 2</code>, gunakan <code>Pv = RT</code> dengan tenang. 3. Bila dekat titik kritis (<code>P_R ≈ 1, T_R ≈ 1</code>), wajib pakai tabel atau EOS kubik.</p>
<h4>Contoh &amp; latihan</h4><p>Udara ruang (<code>P = 0,1 MPa</code>, <code>T = 300 K</code>) terhadap titik kritis udara (<code>3,77 MPa</code>, <code>132,5 K</code>): <code>P_R = 0,027</code> dan <code>T_R = 2,26</code> → <code>Z = 0,9997</code>. Latihan: apakah uap refrigeran R-134a di kondensor <code>1 MPa</code> (<code>P_cr = 4,06 MPa</code>, <code>P_R = 0,25</code>) boleh dianggap ideal? Jawaban: tidak, dekat kubah jenuh (<code>Z ≈ 0,80–0,85</code>).</p>
<h4>Batas Cakupan</h4><p>Menjembatani Buku 63 (zat murni) dan Buku 64 (gas ideal).</p>
<h4>Keterkaitan</h4><p>Mendasari pemilihan model pada perangkat lunak simulasi.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan semua gas pada suhu ruang bersifat ideal meski disimpan di tabung <code>200 bar</code>.</p>
</details>
<details>
<summary><h3>D. Volume Spesifik Pseudo-Tereduksi (<code>v_R</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung tekanan <code>P</code> atau suhu <code>T</code> ketika pasangan yang diketahui justru <code>(v, T)</code> atau <code>(v, P)</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tekanan <code>P</code> atau suhu <code>T</code> ketika pasangan yang diketahui justru <code>(v, T)</code> atau <code>(v, P)</code>.</p>
<h4>Poin bahasan</h4><p>Ketika <code>P</code> tidak diketahui, kita tidak dapat langsung menghitung <code>P_R</code>. Solusinya memakai <strong><code>v_R = v_actual / (R T_cr / P_cr)</code></strong> agar kurva dapat langsung dibaca di bagan kompresibilitas umum tanpa iterasi panjang.</p>
<h4>Definisi &amp; notasi</h4><p><code>v_R = v / (R T_cr / P_cr)</code> (bukan dibagi <code>v_cr</code>!) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung penyebut <code>R T_cr / P_cr</code> dalam <code>m³/kg</code>. 2. Evaluasi <code>v_R</code>. 3. Cari perpotongan garis <code>v_R</code> dan <code>T_R</code> pada bagan Nelson–Obert.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>N_2</code> (<code>R = 0,2968</code>, <code>T_cr = 126,2 K</code>, <code>P_cr = 3390 kPa</code>), nilai <code>R T_cr / P_cr = 0,01105 m³/kg</code>. Bila <code>v = 0,0221 m³/kg</code>, maka <code>v_R = 2,0</code>. Latihan: mengapa <code>v_R</code> tidak memakai <code>v_cr</code>? Jawaban: agar <code>Z_cr</code> tiap gas yang berbeda (<code>0,23–0,29</code>) tidak merusak kesesuaian kurva.</p>
<h4>Batas Cakupan</h4><p>Metode pembacaan grafis bebas iterasi.</p>
<h4>Keterkaitan</h4><p>Melengkapi bagan <code>Z</code> Bab 6/B.</p>
<h4>Kesalahan umum</h4><p>Membagi volume spesifik <code>v</code> dengan <code>v_cr</code> saat membaca garis <code>v_R</code> di bagan Nelson–Obert.</p>
</details>
<details>
<summary><h3>E. Makna Fisis <code>Z &lt; 1</code> versus <code>Z &gt; 1</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghubungkan tanda penyimpangan <code>Z</code> dengan dominansi gaya tarik atau gaya tolak antar-molekul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan tanda penyimpangan <code>Z</code> dengan dominansi gaya tarik atau gaya tolak antar-molekul.</p>
<h4>Poin bahasan</h4><p>Ketika <strong><code>Z &lt; 1</code></strong>, gaya tarik antar-molekul mendominasi sehingga volume aktual lebih <strong>kecil</strong> (lebih mudah dimampatkan) daripada gas ideal. Saat <strong><code>Z &gt; 1</code></strong> (tekanan amat tinggi), volume molekul sendiri dan gaya tolak mendominasi.</p>
<h4>Definisi &amp; notasi</h4><p>Pada <code>P_R &gt; 5</code>, hampir semua gas memiliki <code>Z &gt; 1</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa lokasi titik pada sumbu <code>P_R</code>. 2. Di area tekanan sedang (<code>0,5–3</code>), perkirakan <code>Z &lt; 1</code>. 3. Di tekanan sangat tinggi (<code>&gt; 5</code>), perkirakan <code>Z &gt; 1</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada penyimpanan gas alam terkompresi (<code>CNG</code>, <code>200 bar</code>, <code>T = 300 K</code>), metana memiliki <code>Z ≈ 0,83</code>—artinya <strong>tangki CNG menampung <code>~20%</code> lebih banyak gas</strong> daripada prediksi gas ideal! Latihan: hitung rasio massa aktual terhadap ideal untuk <code>Z = 0,83</code>. Jawaban: <code>1 / 0,83 = 1,20×</code>.</p>
<h4>Batas Cakupan</h4><p>Intuisi fisis penting pada desain tangki gas bertekanan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan persamaan keadaan kubik Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mengira gas bertekanan tinggi selalu lebih sulit dimampatkan (<code>Z &gt; 1</code>) pada semua tekanan.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Persamaan Keadaan van der Waals dan Kubik (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan keadaan analitik yang mengoreksi gas ideal dengan memperhitungkan gaya tarik dan volume molekul.</p>
<details>
<summary><h3>A. Persamaan Keadaan van der Waals</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami makna fisik dua konstanta koreksi <code>a</code> (gaya tarik) dan <code>b</code> (volume terlarang molekul).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami makna fisik dua konstanta koreksi <code>a</code> (gaya tarik) dan <code>b</code> (volume terlarang molekul).</p>
<h4>Poin bahasan</h4><p>Johannes van der Waals memperbaiki <code>P v = R T</code> dengan mengurangi volume bebas sebesar <strong><code>b</code></strong> (<code>v − b</code>) dan menambah suku tekanan internal <strong><code>a / v²</code></strong> akibat tarik-menarik antar-molekul.</p>
<h4>Definisi &amp; notasi</h4><p><code>(P + a / v²)(v − b) = R T</code>; konstanta dari titik kritis: <code>a = 27 R² T_cr² / (64 P_cr)</code>, <code>b = R T_cr / (8 P_cr)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung konstanta <code>a</code> dan <code>b</code> dari <code>T_cr</code> dan <code>P_cr</code>. 2. Evaluasi langsung <code>P</code> bila <code>(v, T)</code> diketahui. 3. Selesaikan polinomial kubik bila mencari <code>v</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk air (<code>R = 0,4615</code>, <code>T_cr = 647,1 K</code>, <code>P_cr = 22.064 kPa</code>): <code>a = 1,705 kPa·m⁶/kg²</code> dan <code>b = 0,001692 m³/kg</code>. Latihan: hitung suku <code>a / v²</code> pada <code>v = 1,0 m³/kg</code>. Jawaban: <code>1,705 kPa</code> (amat kecil pada tekanan rendah).</p>
<h4>Batas Cakupan</h4><p>Pengantar konseptual persamaan keadaan analitik pertama.</p>
<h4>Keterkaitan</h4><p>Melengkapi keterbatasan bagan <code>Z</code> Bab 6.</p>
<h4>Kesalahan umum</h4><p>Mencampur konstanta <code>a</code> dan <code>b</code> dalam basis molar dengan volume spesifik <code>v</code> berbasis massa.</p>
</details>
<details>
<summary><h3>B. Persamaan Redlich–Kwong (RK) — Sekilas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali perbaikan akurasi van der Waals melalui ketergantungan suhu <code>1 / √T</code> pada suku tarik-menarik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali perbaikan akurasi van der Waals melalui ketergantungan suhu <code>1 / √T</code> pada suku tarik-menarik.</p>
<h4>Poin bahasan</h4><p>Persamaan <strong>Redlich–Kwong (1949)</strong> menyempurnakan suku tarik <code>a / v²</code> menjadi <strong><code>a / [√T · v (v + b)]</code></strong>, jauh meningkatkan ketelitian prediksi volume gas pada tekanan tinggi.</p>
<h4>Definisi &amp; notasi</h4><p><code>P = R T / (v − b) − a / [√T · v (v + b)]</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>a</code> dan <code>b</code> dari parameter kritis. 2. Substitusikan <code>T</code> dalam kelvin. 3. Gunakan untuk rentang gas superkritis dan bertekanan tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada banyak hidrokarbon non-polar, RK memangkas galat <code>v</code> di daerah tekanan tinggi dari <code>~10%</code> (van der Waals) menjadi <strong><code>~2–3%</code></strong>. Latihan: apa kelemahan utama RK pada campuran polar/cair? Jawaban: kurang akurat menghitung tekanan uap cair.</p>
<h4>Batas Cakupan</h4><p>Tinjauan pengantar EOS kubik generasi kedua.</p>
<h4>Keterkaitan</h4><p>Menuju varian Soave (SRK) di subbab 7/C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan RK untuk memprediksi sifat air cair dengan akurasi sekelas tabel IAPWS-IF97.</p>
</details>
<details>
<summary><h3>C. Soave–Redlich–Kwong (SRK) dan Faktor Asentrik (<code>ω</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami peran faktor asentrik Pitzer (<code>ω</code>) dalam memperbaiki prediksi tekanan uap zat non-sferis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami peran faktor asentrik Pitzer (<code>ω</code>) dalam memperbaiki prediksi tekanan uap zat non-sferis.</p>
<h4>Poin bahasan</h4><p><strong>Soave (1972)</strong> mengganti <code>1 / √T</code> menjadi fungsi <strong><code>α(T_R, ω)</code></strong> yang dikalibrasi terhadap tekanan uap aktual zat. Persamaan <strong>SRK</strong> menjadi salah satu standar paling populer di industri minyak dan gas.</p>
<h4>Definisi &amp; notasi</h4><p><code>P = R T / (v − b) − a α(T_R, ω) / [v (v + b)]</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Siapkan <code>T_cr</code>, <code>P_cr</code>, dan faktor asentrik <code>ω</code>. 2. Evaluasi <code>α</code> dari <code>T_R</code> dan <code>ω</code>. 3. Selesaikan akar kubik terbesar (uap) atau terkecil (cair).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk metana hampir sferis <code>ω ≈ 0,011</code>, sedangkan air yang sangat polar memiliki <code>ω ≈ 0,344</code>. Makin besar <code>ω</code>, makin melenceng molekul dari bola ideal. Latihan: berapa <code>ω</code> untuk gas mulia seperti argon? Jawaban: mendekati <code>0</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar tingkat dasar; tidak membahas kesetimbangan uap–cair (VLE) campuran penuh.</p>
<h4>Keterkaitan</h4><p>Menutup seri EOS kubik pengantar.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan bentuk molekul saat memakai model tekanan uap zat polar.</p>
</details>
<details>
<summary><h3>D. Bentuk Kubik dalam <code>Z</code> dan Tiga Akar Real di Dalam Kubah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami makna ketiga akar real persamaan kubik ketika suhu berada di bawah <code>T_cr</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami makna ketiga akar real persamaan kubik ketika suhu berada di bawah <code>T_cr</code>.</p>
<h4>Poin bahasan</h4><p>Ketika ditulis sebagai polinomial derajat tiga terhadap <code>Z</code> (atau <code>v</code>), di bawah suhu kritis (<code>T &lt; T_cr</code>) muncul <strong>tiga akar real</strong>: akar <strong>terkecil</strong> mewakili cairan, akar <strong>terbesar</strong> mewakili uap, dan akar tengah tidak stabil secara fisis.</p>
<h4>Definisi &amp; notasi</h4><p><code>Z³ + c_2 Z² + c_1 Z + c_0 = 0</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Susun koefisien polinomial kubik. 2. Selesaikan dengan <code>numpy.roots()</code>. 3. Pilih akar terbesar untuk fase uap atau terkecil untuk cair.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>numpy.roots()</code> mengembalikan <code>[0,05, 0,22, 0,78]</code> pada <code>T &lt; T_cr</code>, maka <code>Z_f = 0,05</code> (cair) dan <code>Z_g = 0,78</code> (uap), sedangkan <code>0,22</code> dibuang. Latihan: berapa jumlah akar real pada <code>T &gt; T_cr</code>? Jawaban: hanya <strong><code>1</code></strong> akar real.</p>
<h4>Batas Cakupan</h4><p>Konsep dasar penggunaan solver numerik pada EOS kubik.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan <em>Maxwell relations</em> Bab 8.</p>
<h4>Kesalahan umum</h4><p>Memilih akar tengah yang tidak fisis sebagai jawaban volume uap.</p>
</details>
<details>
<summary><h3>E. Perbandingan Akurasi: Ideal vs vdW vs RK/SRK vs Tabel IF97</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyusun panduan memilih model sifat fluida sesuai kebutuhan akurasi dan kecepatan komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun panduan memilih model sifat fluida sesuai kebutuhan akurasi dan kecepatan komputasi.</p>
<h4>Poin bahasan</h4><p>Model <strong>gas ideal</strong> tercepat untuk gas bertekanan rendah; <strong>vdW</strong> baik untuk pengajaran konsep; <strong>RK/SRK</strong> standar simulasi proses migas; dan <strong>IAPWS-IF97 / CoolProp</strong> adalah standar emas berakurasi <code>&lt; 0,01%</code> untuk uap air.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak ada satu persamaan sederhana pun yang paling unggul di seluruh aplikasi (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek zat dan kondisi <code>(P, T)</code>. 2. Gunakan IF97/tabel untuk air dan uap. 3. Gunakan gas ideal hanya setelah memverifikasi <code>|Z − 1| &lt; 3%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menghitung efisiensi turbin PLTU berdaya <code>300 MW</code>, deviasi <code>1%</code> entalpi berarti <code>3 MW</code>! Karena itu, industri pembangkit wajib memakai formulasi standar <strong>IAPWS-IF97</strong>, bukan SRK apalagi gas ideal. Latihan: model mana paling tepat untuk udara ruangan? Jawaban: gas ideal (<code>Pv = RT</code>).</p>
<h4>Batas Cakupan</h4><p>Panduan praktis pemilihan model sifat.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju hubungan termodinamika Bab 8.</p>
<h4>Kesalahan umum</h4><p>Membangun kalkulator PLTU memakai persamaan van der Waals yang galatnya tinggi.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Relasi Maxwell dan Turunan Parsial Termodinamika</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan empat relasi Maxwell sebagai alat penghubung sifat yang tidak dapat diukur (<code>s</code>) dengan sifat yang mudah diukur (<code>P, v, T</code>).</p>
<details>
<summary><h3>A. Diferensial Eksak dan Kriteria Euler (Reciprocity)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan syarat matematis mengapa sifat termodinamika memungkinkan lahirnya relasi Maxwell.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan syarat matematis mengapa sifat termodinamika memungkinkan lahirnya relasi Maxwell.</p>
<h4>Poin bahasan</h4><p>Setiap sifat keadaan (<code>u, h, a, g</code>) merupakan <strong>diferensial eksak</strong>: <code>dz = M dx + N dy</code> selalu memenuhi kesamaan turunan silang <strong><code>(∂M/∂y)_x = (∂N/∂x)_y</code></strong>. Sifat lintas-jalur seperti <code>Q</code> dan <code>W</code> tidak memenuhi syarat ini.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk fungsi halus <code>z(x, y)</code>: <code>∂²z / (∂y ∂x) = ∂²z / (∂x ∂y)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis persamaan diferensial sifat dasar. 2. Identifikasi koefisien <code>M</code> dan <code>N</code>. 3. Samakan turunan parsial silangnya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari <code>du = T ds − P dv</code>, diperoleh koefisien <code>M = T</code> dan <code>N = −P</code>, sehingga <code>(∂T/∂v)_s = −(∂P/∂s)_v</code>—itulah <strong>relasi Maxwell pertama</strong>. Latihan: mengapa kerja <code>δw = P dv</code> bukan diferensial eksak? Jawaban: karena nilainya bergantung pada lintasan proses.</p>
<h4>Batas Cakupan</h4><p>Fokus pada empat relasi inti; manipulasi Jacobians lanjut di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Fondasi penurunan persamaan sifat zat nyata.</p>
<h4>Kesalahan umum</h4><p>Menurunkan relasi Maxwell dari <code>δq</code> atau <code>δw</code> yang bukan fungsi keadaan.</p>
</details>
<details>
<summary><h3>B. Empat Relasi Maxwell Utama</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghafal dan menerapkan keempat relasi Maxwell dari potensi <code>u, h, a, g</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghafal dan menerapkan keempat relasi Maxwell dari potensi <code>u, h, a, g</code>.</p>
<h4>Poin bahasan</h4><p>Keempat relasi berasal dari <code>du = Tds − Pdv</code>, <code>dh = Tds + vdP</code>, <code>da = −sdT − Pdv</code> (Helmholtz), dan <code>dg = −sdT + vdP</code> (Gibbs). Dua relasi terakhir paling sering dipakai karena berbasis <code>T, v</code> dan <code>T, P</code> yang mudah diukur.</p>
<h4>Definisi &amp; notasi</h4><p>1) <code>(∂T/∂v)_s = −(∂P/∂s)_v</code>; 2) <code>(∂T/∂P)_s = (∂v/∂s)_P</code>; 3) <code>(∂P/∂T)_v = (∂s/∂v)_T</code>; 4) <strong><code>(∂v/∂T)_P = −(∂s/∂P)_T</code></strong> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih relasi Maxwell yang menyamakan turunan entropi terhadap variabel mudah diukur (<code>P, v, T</code>). 2. Ganti turunan <code>s</code> dengan turunan <code>P, v, T</code> dari EOS atau tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Menggunakan relasi ke-4 pada gas ideal (<code>v = RT/P</code> → <code>(∂v/∂T)_P = R/P</code>), langsung diperoleh <code>(∂s/∂P)_T = −R/P</code> → integrasi isotermal memberi <strong><code>Δs = −R ln(P_2 / P_1)</code></strong>! Latihan: evaluasi <code>Δs</code> untuk <code>N_2</code> (<code>R = 0,2968</code>) saat <code>P</code> naik <code>2×</code> isotermal. Jawaban: <code>−0,206 kJ/kg·K</code>.</p>
<h4>Batas Cakupan</h4><p>Alat penghitung perubahan entropi zat murni dari persamaan <code>P–v–T</code>.</p>
<h4>Keterkaitan</h4><p>Kaitan langsung ke persamaan Clapeyron Bab 9.</p>
<h4>Kesalahan umum</h4><p>Tertukar tanda negatif pada relasi Maxwell ke-1 dan ke-4.</p>
</details>
<details>
<summary><h3>C. Persamaan <code>T ds</code> untuk Energi Dalam dan Entalpi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan rumus umum <code>du</code>, <code>dh</code>, dan <code>ds</code> yang berlaku baik bagi zat cair, gas nyata, maupun gas ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan rumus umum <code>du</code>, <code>dh</code>, dan <code>ds</code> yang berlaku baik bagi zat cair, gas nyata, maupun gas ideal.</p>
<h4>Poin bahasan</h4><p>Dengan mensubstitusikan relasi Maxwell ke-3 dan ke-4 ke dalam <code>ds(T, v)</code> dan <code>ds(T, P)</code>, diperoleh perubahan entropi hanya dari <strong><code>c_v</code>, <code>c_p</code>, dan turunan <code>P–v–T</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>du = c_v dT + [T(∂P/∂T)_v − P] dv</code>; <code>dh = c_p dT + [v − T(∂v/∂T)_P] dP</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung suku koreksi gas nyata di dalam tanda kurung siku. 2. Untuk gas ideal, suku dalam kurung siku tepat bernilai <strong><code>0</code></strong> (<code>du = c_v dT</code>, <code>dh = c_p dT</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Buktikan untuk gas ideal <code>Pv = RT</code>: <code>T(∂P/∂T)_v − P = T(R/v) − P = P − P = 0</code>! Latihan: berapa nilai <code>[v − T(∂v/∂T)_P]</code> untuk gas ideal? Jawaban: tepat <strong><code>0</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Menjelaskan secara matematis mengapa <code>u</code> dan <code>h</code> gas ideal hanya bergantung pada <code>T</code>.</p>
<h4>Keterkaitan</h4><p>Jembatan teoretis langsung ke Buku 64 (Gas Ideal).</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>dh = c_p dT</code> untuk cairan yang ditekan tinggi di pompa (mengabaikan suku <code>v dP</code>).</p>
</details>
<details>
<summary><h3>D. Perbedaan <code>c_p − c_v</code> untuk Zat Murni Umum</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuktikan mengapa <code>c_p</code> selalu lebih besar atau sama dengan <code>c_v</code> untuk seluruh zat nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan mengapa <code>c_p</code> selalu lebih besar atau sama dengan <code>c_v</code> untuk seluruh zat nyata.</p>
<h4>Poin bahasan</h4><p>Dengan menggabungkan persamaan <code>ds(T, v)</code> dan <code>ds(T, P)</code>, diperoleh selisih <strong><code>c_p − c_v</code></strong> dalam bentuk koefisien muai volume <code>β</code> dan kompresibilitas isotermal <code>κ</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>c_p − c_v = v T β² / κ</code>, dengan <code>β = (1/v)(∂v/∂T)_P</code> dan <code>κ = −(1/v)(∂v/∂P)_T</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Karena <code>v, T, κ &gt; 0</code> dan <code>β² ≥ 0</code>, maka selalu <strong><code>c_p ≥ c_v</code></strong>. 2. Untuk cair/padat (<code>β</code> kecil), <code>c_p ≈ c_v</code>. 3. Untuk gas ideal, <code>β = 1/T, κ = 1/P</code> → <code>c_p − c_v = R</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada air cair bersuhu <code>4 °C</code> (densitas maksimum!), <strong><code>β = 0</code></strong> sehingga tepat pada suhu tersebut <strong><code>c_p = c_v</code></strong>. Latihan: cek <code>c_p − c_v</code> gas ideal <code>O_2</code> (<code>R = 0,2598 kJ/kg·K</code>). Jawaban: <code>0,2598 kJ/kg·K</code>.</p>
<h4>Batas Cakupan</h4><p>Bukti elegan kesetaraan hubungan Mayer untuk zat murni.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan <code>k = c_p / c_v</code> pada Buku 64.</p>
<h4>Kesalahan umum</h4><p>Mengira <code>c_p − c_v = R</code> berlaku untuk air cair dan uap jenuh.</p>
</details>
<details>
<summary><h3>E. Koefisien Joule–Thomson (<code>μ_JT</code>) dan Pendinginan Gas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan kapan pencekikan katup (<em>throttling</em>) menurunkan suhu gas dan kapan justru memanaskannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kapan pencekikan katup (<em>throttling</em>) menurunkan suhu gas dan kapan justru memanaskannya.</p>
<h4>Poin bahasan</h4><p>Dalam proses isentalpik (<code>h = konstan</code>), perubahan suhu terhadap penurunan tekanan diukur oleh <strong>koefisien Joule–Thomson <code>μ_JT = (∂T/∂P)_h</code></strong>. Untuk gas ideal, <code>μ_JT = 0</code>; untuk gas nyata di bawah suhu inversi, <strong><code>μ_JT &gt; 0</code></strong> (gas mendingin saat dicekik!).</p>
<h4>Definisi &amp; notasi</h4><p><code>μ_JT = (∂T/∂P)_h = (1 / c_p) [T(∂v/∂T)_P − v]</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi tanda <code>μ_JT</code>. 2. Bila <code>μ_JT &gt; 0</code>, penurunan tekanan (<code>dP &lt; 0</code>) menghasilkan pendinginan (<code>dT &lt; 0</code>). 3. Bila <code>μ_JT &lt; 0</code> (seperti <code>H_2</code> di suhu ruang), gas justru memanas!</p>
<h4>Contoh &amp; latihan</h4><p>Refrigeran R-134a melewati katup ekspansi (<code>μ_JT &gt; 0</code>) turun dari <code>40 °C</code> menjadi <code>−5 °C</code>. Sebaliknya, hidrogen pada suhu ruang berada <em>di atas</em> suhu inversinya (<code>202 K</code>) sehingga memanas saat bocor lewat katup! Latihan: berapa <code>μ_JT</code> untuk gas ideal? Jawaban: tepat <strong><code>0</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Pengantar mekanisme kriogenik &amp; katup ekspansi.</p>
<h4>Keterkaitan</h4><p>Menjelaskan fenomena <em>throttling</em> Bab 5/C secara analitik.</p>
<h4>Kesalahan umum</h4><p>Mengira semua gas yang mengembang lewat katup pasti mengalami penurunan suhu.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Persamaan Clapeyron dan Estimasi Kalor Laten</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan relasi Maxwell ke-3 untuk mengaitkan kemiringan kurva <code>P–T</code> jenuh dengan entalpi penguapan <code>h_fg</code> tanpa kalorimeter.</p>
<details>
<summary><h3>A. Penurunan Persamaan Clapeyron dari Relasi Maxwell</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kalor laten <code>h_fg</code> murni dari data tekanan uap, suhu, dan perubahan volume spesifik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kalor laten <code>h_fg</code> murni dari data tekanan uap, suhu, dan perubahan volume spesifik.</p>
<h4>Poin bahasan</h4><p>Di dalam kubah jenuh, tekanan hanya bergantung pada suhu (<code>P = P_sat(T)</code>). Memasukkan <code>s_fg = h_fg / T</code> ke relasi Maxwell ke-3 langsung menghasilkan <strong>persamaan Clapeyron</strong> yang eksak.</p>
<h4>Definisi &amp; notasi</h4><p><code>(dP/dT)_sat = h_fg / (T · v_fg)</code> (berlaku eksak untuk semua perubahan fase!) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan kemiringan <code>dP/dT</code> kurva jenuh pada suhu <code>T (K)</code>. 2. Baca selisih volume <code>v_fg = v_g − v_f</code>. 3. Hitung <code>h_fg = T · v_fg · (dP/dT)_sat</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Air pada <code>100 °C</code> (<code>373,15 K</code>), <code>v_fg = 1,672 m³/kg</code>, <code>dP/dT ≈ 3,61 kPa/K</code>: <strong><code>h_fg = 373,15 × 1,672 × 3,61 = 2252 kJ/kg</code></strong> (cocok <code>&lt; 0,2%</code> dengan tabel <code>2256,4 kJ/kg</code>!). Latihan: mengapa <code>dP/dT</code> garis lebur air bernilai <em>negatif</em>? Jawaban: karena es lebih ringan dari cair sehingga <code>v_f − v_s &lt; 0</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku eksak untuk peleburan, penguapan, dan sublimasi.</p>
<h4>Keterkaitan</h4><p>Bukti terindah kekuatan praktis relasi Maxwell Bab 8.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>T</code> dalam derajat Celsius pada rumus Clapeyron.</p>
</details>
<details>
<summary><h3>B. Aproksimasi Clausius–Clapeyron untuk Tekanan Rendah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memperkirakan tekanan uap jenuh <code>P_sat(T)</code> hanya dari satu titik acuan dan nilai <code>h_fg</code> konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan tekanan uap jenuh <code>P_sat(T)</code> hanya dari satu titik acuan dan nilai <code>h_fg</code> konstan.</p>
<h4>Poin bahasan</h4><p>Pada tekanan rendah di mana <code>v_g ≫ v_f</code> dan uap mendekati gas ideal (<code>v_g ≈ R T / P</code>), persamaan Clapeyron terintegrasi menjadi bentuk eksponensial sederhana <strong>Clausius–Clapeyron</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ln(P_2 / P_1)_sat ≈ (h_fg / R) (1/T_1 − 1/T_2)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih titik referensi <code>(P_1, T_1)</code> (misal titik didih normal <code>101,3 kPa, 373,15 K</code>). 2. Masukkan <code>h_fg</code> dan <code>R</code> (satuan seragam!). 3. Hitung <code>P_2</code> pada suhu target <code>T_2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Titik didih air di puncak gunung (<code>P_2 = 70 kPa</code>, <code>R = 0,4615</code>, <code>h_fg = 2256 kJ/kg</code>): <code>ln(70/101,3) = −0,370</code>, menghasilkan <strong><code>T_2 ≈ 363,1 K</code> (<code>90,0 °C</code>)</strong>! Latihan: berapa <code>T_sat</code> air di <code>P_2 = 50 kPa</code>? Jawaban: sekitar <code>81 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Akurat pada rentang suhu terbatas di tekanan rendah jauh dari titik kritis.</p>
<h4>Keterkaitan</h4><p>Rumus cepat memperkirakan tekanan uap bila tabel belum tersedia.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Clausius–Clapeyron di dekat titik kritis tempat <code>v_f</code> tidak dapat diabaikan.</p>
</details>
<details>
<summary><h3>C. Aplikasi pada Perubahan Fase Padat–Cair (Regelasi Es)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung seberapa besar tekanan tinggi menurunkan titik lebur es.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung seberapa besar tekanan tinggi menurunkan titik lebur es.</p>
<h4>Poin bahasan</h4><p>Karena air memuai saat membeku (<code>v_air &lt; v_es</code>), menaikkan tekanan pada es menurunkan titik leburnya sedikit (~<code>0,0074 °C</code> per atm). Ini menjelaskan perilaku lapisan es di bawah tekanan ekstrem.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΔT_m = ΔP · T_m (v_f − v_s) / h_sf</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masukkan <code>v_f = 0,001000</code>, <code>v_s = 0,001091 m³/kg</code>, <code>h_sf = 333,7 kJ/kg</code>. 2. Hitung pergeseran suhu <code>ΔT_m</code> untuk <code>ΔP</code> tertentu.</p>
<h4>Contoh &amp; latihan</h4><p>Menaikkan tekanan sebesar <code>ΔP = 10 MPa</code> (<code>100 bar</code>) menurunkan titik lebur es sekitar <code>ΔT_m = 10.000 × 273,15(−0,000091)/333,7 = −0,74 °C</code> (<code>T_m ≈ −0,74 °C</code>). Latihan: berapa <code>ΔT_m</code> untuk <code>ΔP = 1 MPa</code>? Jawaban: <code>−0,074 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Menjelaskan anomali garis lebur diagram <code>P–T</code> Bab 2/C.</p>
<h4>Keterkaitan</h4><p>Kaitan langsung teori Maxwell dengan sifat fisis air.</p>
<h4>Kesalahan umum</h4><p>Mengharapkan titik beku es turun drastis puluhan derajat hanya karena tekanan sepatu biasa.</p>
</details>
<details>
<summary><h3>D. Menaksir <code>h_fg</code> Zat Baru dari Grafik Tekanan Uap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan kemiringan grafik <code>ln(P_sat)</code> terhadap <code>1/T</code> untuk mengekstrak entalpi penguapan zat pendingin baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kemiringan grafik <code>ln(P_sat)</code> terhadap <code>1/T</code> untuk mengekstrak entalpi penguapan zat pendingin baru.</p>
<h4>Poin bahasan</h4><p>Plot <code>ln(P_sat)</code> vs <code>1/T</code> pada tekanan rendah membentuk garis lurus dengan kemiringan <strong><code>−h_fg / R</code></strong>. Teknik ini lazim dipakai kimiawan dan insinyur untuk mengkarakterisasi fluida kerja baru.</p>
<h4>Definisi &amp; notasi</h4><p><code>slope = d(ln P_sat) / d(1/T) = −h_fg / R</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur 2–5 titik <code>(T, P_sat)</code> di laboratorium. 2. Plot <code>ln(P_sat)</code> vs <code>1/T (K⁻¹)</code>. 3. Kalikan negatif kemiringannya dengan <code>R</code> untuk memperoleh <code>h_fg</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika dua titik memberi <code>ln(P_2/P_1) = 1,2</code> dan <code>1/T_1 − 1/T_2 = 0,0003 K⁻¹</code>, maka <code>h_fg / R = 4000 K</code>. Untuk fluida bermassa molar <code>M = 102 g/mol</code> (<code>R = 0,0815</code>), diperoleh <strong><code>h_fg ≈ 326 kJ/kg</code></strong>. Latihan: mengapa plot memakai <code>1/T</code> bukan <code>T</code>? Jawaban: agar hubungan eksponensial berubah menjadi garis lurus.</p>
<h4>Batas Cakupan</h4><p>Metode karakterisasi eksperimental fluida kerja.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori dengan data tabel NIST/REFPROP.</p>
<h4>Kesalahan umum</h4><p>Lupa mengonversi <code>R_u = 8,314</code> ke <code>R = R_u / M</code> sebelum menafsirkan <code>h_fg</code> per kg.</p>
</details>
<details>
<summary><h3>E. Batas Validitas Persamaan Clapeyron Dekat Titik Kritis</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyadari bahwa saat <code>T → T_cr</code>, baik <code>h_fg</code> maupun <code>v_fg</code> sama-sama menuju nol dengan rasio tetap berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari bahwa saat <code>T → T_cr</code>, baik <code>h_fg</code> maupun <code>v_fg</code> sama-sama menuju nol dengan rasio tetap berhingga.</p>
<h4>Poin bahasan</h4><p>Di titik kritis, <code>h_fg = 0</code> dan <code>v_fg = 0</code>, sehingga rasio <code>0/0</code> tetap terdefinisi dan bersesuaian dengan kemiringan akhir kurva <code>P–T</code> di ujung kubah jenuh.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk air tepat di titik kritis, <code>(dP/dT)_cr ≈ 265 kPa/K</code> (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hindari menggunakan aproksimasi Clausius–Clapeyron di atas <code>P_R &gt; 0,5</code>. 2. Gunakan formulasi IAPWS-IF97 langsung untuk daerah kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>370 °C</code> (hanya <code>4 °C</code> di bawah <code>T_cr</code>), <code>h_fg</code> tinggal <code>559 kJ/kg</code> (turun dari <code>2256</code> di <code>100 °C</code>!) dan <code>v_fg</code> tinggal <code>0,0025 m³/kg</code>. Latihan: apa yang terjadi pada <code>h_fg</code> saat <code>T = 373,95 °C</code>? Jawaban: tepat <strong><code>0 kJ/kg</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Menutup paruh pertama teori sifat zat murni.</p>
<h4>Keterkaitan</h4><p>Transisi menuju aplikasi proses tertutup dan terbuka Bab 10–14.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai <code>h_fg</code> atmosfer (<code>2256 kJ/kg</code>) untuk analisis boiler bertekanan tinggi <code>18 MPa</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Hukum Pertama Sistem Tertutup dengan Perubahan Fase</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan neraca energi <code>Q − W = ΔU</code> pada tangki kaku dan perangkat silinder–piston yang memuat air atau refrigeran dua fase.</p>
<details>
<summary><h3>A. Neraca Energi pada Tangki Kaku Berisi Uap Basah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kalor yang masuk atau keluar selama pemanasan isokorik (<code>W = 0</code>) pada campuran cair–uap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kalor yang masuk atau keluar selama pemanasan isokorik (<code>W = 0</code>) pada campuran cair–uap.</p>
<h4>Poin bahasan</h4><p>Karena dinding tangki tidak bergerak (<code>v_2 = v_1</code>), kerja batas bernilai nol. Seluruh kalor yang dipindahkan langsung mengubah energi dalam total <strong><code>Q = m(u_2 − u_1)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q − W = ΔU</code>; untuk <code>V = konstan</code>: <code>Q = m (u_2 − u_1)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cari <code>v_1</code> dan <code>u_1</code> di keadaan awal. 2. Gunakan <code>v_2 = v_1</code> bersama sifat kedua untuk mengunci keadaan <code>2</code>. 3. Hitung <code>Q = m(u_2 − u_1)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Tangki kaku <code>m = 2 kg</code> berisi uap <code>100 kPa</code>, <code>x_1 = 0,5</code> (<code>u_1 = 1461 kJ/kg</code>, <code>v_1 = 0,8475 m³/kg</code>) dipanaskan hingga <code>x_2 = 1</code> (<code>v_g ≈ 0,8475</code> → <code>P_2 ≈ 210 kPa</code>, <code>u_2 ≈ 2531 kJ/kg</code>): <strong><code>Q = 2(2531 − 1461) = 2140 kJ</code></strong>. Latihan: hitung tanda <code>Q</code> jika tangki didinginkan hingga <code>x_2 = 0,2</code>. Jawaban: negatif (kalor dilepas ke lingkungan).</p>
<h4>Batas Cakupan</h4><p>Khusus sistem tertutup kaku; aliran masuk–keluar dibahas di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menggabungkan proses isokorik Bab 3/E dengan hukum pertama.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>Δh</code> alih-alih <code>Δu</code> pada perhitungan tangki kaku tertutup (<code>W = 0</code>).</p>
</details>
<details>
<summary><h3>B. Perangkat Silinder–Piston Tanpa Gesekan (Isobarik)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan mengapa kalor pada pemanasan isobarik langsung sama dengan perubahan entalpi <strong><code>Q = m(h_2 − h_1)</code></strong>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan mengapa kalor pada pemanasan isobarik langsung sama dengan perubahan entalpi <strong><code>Q = m(h_2 − h_1)</code></strong>.</p>
<h4>Poin bahasan</h4><p>Saat piston bebas bergerak pada tekanan tetap <code>P</code>, kerja batas <code>W_b = m P(v_2 − v_1)</code> bergabung otomatis dengan <code>m(u_2 − u_1)</code> membentuk <strong><code>Q = ΔU + Δ(PV) = m(h_2 − h_1)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_isobarik = m (h_2 − h_1)</code>; <code>W_b = m P (v_2 − v_1)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan tidak ada pegas atau ganjalan (<em>stops</em>) sehingga <code>P_2 = P_1</code>. 2. Baca <code>h_1</code> dan <code>h_2</code> dari tabel. 3. Hitung <code>Q</code> dan <code>W_b</code> terpisah bila diminta.</p>
<h4>Contoh &amp; latihan</h4><p>Silinder–piston berisi <code>1 kg</code> air cair jenuh pada <code>200 kPa</code> (<code>h_f = 504,7</code>, <code>v_f = 0,00106</code>) dipanaskan hingga uap jenuh (<code>h_g = 2706,3</code>, <code>v_g = 0,8858</code>): <strong><code>Q = 2201,6 kJ</code></strong>, kerja batas <strong><code>W_b = 200(0,8847) = 176,9 kJ</code></strong>. Latihan: hitung <code>ΔU</code> dari <code>Q − W_b</code>. Jawaban: <code>2024,7 kJ</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada proses kuasi-statik tekanan konstan.</p>
<h4>Keterkaitan</h4><p>Memperlihatkan asal fisik besaran entalpi <code>h = u + Pv</code>.</p>
<h4>Kesalahan umum</h4><p>Mengira kerja batas <code>W_b = 0</code> pada silinder–piston yang menguap bebas di tekanan konstan.</p>
</details>
<details>
<summary><h3>C. Silinder–Piston dengan Ganjalan (<em>Stops</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis proses dua tahap: ekspansi isobarik hingga menyentuh ganjalan lalu pemanasan isokorik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis proses dua tahap: ekspansi isobarik hingga menyentuh ganjalan lalu pemanasan isokorik.</p>
<h4>Poin bahasan</h4><p>Selama piston belum menempel ganjalan atas, tekanan tetap <code>P_1</code>. Begitu piston mentok di <code>V_max</code>, volume terkunci tetap (<code>v_3 = v_max</code>) sehingga tekanan melonjak naik sesuai sifat tabel.</p>
<h4>Definisi &amp; notasi</h4><p><code>W_total = P_1 (V_stops − V_1) + 0</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi kerja hanya selama fase <code>V</code> berubah (<code>V_1 → V_stops</code>). 2. Setelah menyentuh ganjalan, gunakan <code>v_3 = v_stops</code> untuk mencari <code>P_3</code> atau <code>T_3</code>. 3. Hitung <code>Q = m(u_3 − u_1)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Air <code>2 kg</code> (<code>V_1 = 0,2 m³</code>, <code>P_1 = 200 kPa</code>) memuai hingga ganjalan di <code>V_stops = 0,8 m³</code>, lalu dipanaskan terus hingga <code>P_3 = 500 kPa</code>: kerja total <strong><code>W = 200(0,8 − 0,2) = 120 kJ</code></strong> (tidak ada kerja saat <code>2 → 3</code>!). Latihan: berapa <code>v_3</code> di akhir? Jawaban: <code>0,40 m³/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Tahap gabungan isobarik–isokorik.</p>
<h4>Keterkaitan</h4><p>Penerapan logika transisi fase pada perangkat mekanis.</p>
<h4>Kesalahan umum</h4><p>Mengalikan <code>P_3</code> akhir dengan <code>(V_stops − V_1)</code> saat menghitung kerja batas.</p>
</details>
<details>
<summary><h3>D. Pendinginan Uap Panas Lanjut Menjadi Cairan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Melacak perubahan wujud berurutan dari <em>superheated</em> → jenuh → dua fase → cair terkompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melacak perubahan wujud berurutan dari <em>superheated</em> → jenuh → dua fase → cair terkompresi.</p>
<h4>Poin bahasan</h4><p>Pada pendinginan isobarik, entalpi terus menurun seiring perpindahan dari blok <em>superheated</em> melewati <code>h_g</code>, meluncur di kubah jenuh (<code>x</code> mengecil), melewati <code>h_f</code>, hingga cair dingin.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_lepas = m (h_1 − h_2)</code> (untuk tekanan konstan) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tandai titik awal <code>(P_1, T_1)</code> dan akhir <code>(P_2, T_2)</code> pada sketsa <code>T–v</code>. 2. Hitung kalor sensibel uap, kalor laten kondensasi, dan sensibel cair. 3. Periksa totalnya terhadap <code>h_1 − h_2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Uap <code>1 kg</code> pada <code>500 kPa, 250 °C</code> (<code>h_1 = 2961 kJ/kg</code>) didinginkan menjadi cair <code>500 kPa, 40 °C</code> (<code>h_2 ≈ 168 kJ/kg</code>): total kalor dilepas <strong><code>Q = 2793 kJ</code></strong>. Latihan: berapa porsi kalor laten kondensasi (<code>h_fg = 2108 kJ/kg</code>) terhadap total? Jawaban: <code>75,5%</code>.</p>
<h4>Batas Cakupan</h4><p>Sangat relevan untuk audit kondensor dan <em>steam heating</em>.</p>
<h4>Keterkaitan</h4><p>Menguatkan penggabungan tabel <em>superheated</em>, jenuh, dan <em>subcooled</em>.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan porsi <em>subcooling</em> atau <em>desuperheating</em> saat menghitung beban kondensor nyata.</p>
</details>
<details>
<summary><h3>E. Penggunaan Kerja Pegas Linear pada Piston</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kerja batas ketika piston terhubung pegas (<code>P</code> berubah linier terhadap <code>V</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kerja batas ketika piston terhubung pegas (<code>P</code> berubah linier terhadap <code>V</code>).</p>
<h4>Poin bahasan</h4><p>Pada piston berpegas linier, lintasan pada diagram <code>P–v</code> berupa <strong>garis lurus miring</strong>. Luas trapesium di bawah garis langsung memberi kerja batas eksak tanpa integral rumit.</p>
<h4>Definisi &amp; notasi</h4><p><code>W_b = ½ (P_1 + P_2)(V_2 − V_1)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan <code>P_1, V_1</code> dan <code>P_2, V_2</code> dari konstanta pegas <code>k</code>. 2. Evaluasi luas trapesium <code>½(P_1 + P_2)ΔV</code>. 3. Cari <code>u_2</code> di tabel untuk menghitung <code>Q</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Piston memuai dari <code>(200 kPa, 0,1 m³)</code> ke <code>(400 kPa, 0,3 m³)</code> melawan pegas linier: kerja batas <strong><code>W_b = 0,5 × (200 + 400) × (0,3 − 0,1) = 60 kJ</code></strong>. Latihan: hitung <code>W_b</code> jika <code>P_2 = 500 kPa</code> pada volume akhir sama. Jawaban: <code>70 kJ</code>.</p>
<h4>Batas Cakupan</h4><p>Kasus khusus <em>quasi-static</em> tekanan linear.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 10/B–C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>P_2 (V_2 − V_1)</code> tanpa merata-ratakan <code>P_1</code> dan <code>P_2</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Hukum Pertama Volume Kendali untuk Aliran Uap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan energi aliran tunak (<code>SFEE</code>) pada komponen pembangkit uap: boiler, turbin, kondensor, pompa, dan nozel.</p>
<details>
<summary><h3>A. Boiler dan Penukar Panas Aliran Tunak</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kebutuhan kalor boiler atau beban pendinginan kondensor dari selisih entalpi masuk dan keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kebutuhan kalor boiler atau beban pendinginan kondensor dari selisih entalpi masuk dan keluar.</p>
<h4>Poin bahasan</h4><p>Pada peralatan tanpa kerja poros (<code>Ẇ = 0</code>) dan kecepatan rendah (<code>Δke ≈ 0</code>), persamaan energi aliran tunak menyusut menjadi <strong><code>Q̇ = ṁ (h_out − h_in)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q̇_in = ṁ (h_2 − h_1)</code> (satuan <code>kW</code> bila <code>ṁ</code> dalam <code>kg/s</code> dan <code>h</code> dalam <code>kJ/kg</code>) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>h_in</code> dan <code>h_out</code> dari tabel sifat air. 2. Kalikan selisihnya dengan laju aliran massa <code>ṁ</code>. 3. Verifikasi tanda (<code>+</code> untuk boiler, <code>−</code> untuk kondensor).</p>
<h4>Contoh &amp; latihan</h4><p>Boiler menerima air <code>20 kg/s</code> pada <code>h_1 = 200 kJ/kg</code> dan mengeluarkan uap <em>superheated</em> pada <code>h_2 = 3200 kJ/kg</code>: laju kalor <strong><code>Q̇ = 20 × 3000 = 60.000 kW</code> (<code>60 MW_th</code>)</strong>. Latihan: hitung <code>ṁ</code> yang diperlukan agar <code>Q̇ = 90 MW_th</code>. Jawaban: <code>30 kg/s</code>.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan rugi panas dinding luar boiler untuk perhitungan ideal.</p>
<h4>Keterkaitan</h4><p>Dasar siklus daya PLTU Buku 25–26.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>Δu</code> alih-alih <code>Δh</code> pada perangkat aliran kontinu (melupakan kerja alir <code>Pv</code>).</p>
</details>
<details>
<summary><h3>B. Turbin Uap Adiabatik dan Efisiensi Isentropik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung daya poros turbin uap aktual dari selisih entalpi masuk dan keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung daya poros turbin uap aktual dari selisih entalpi masuk dan keluar.</p>
<h4>Poin bahasan</h4><p>Karena permukaan luar turbin terisolasi baik dan laju massa besar, kalor bocor <code>Q̇ ≈ 0</code>. Seluruh daya mekanik berasal dari penurunan entalpi uap <strong><code>Ẇ_t = ṁ (h_1 − h_2)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Ẇ_t = ṁ (h_1 − h_2) = η_t · ṁ (h_1 − h_2s)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan <code>h_1</code> dan <code>s_1</code> masuk turbin. 2. Cari <code>h_2s</code> pada <code>P_2</code> dengan <code>s_2s = s_1</code>. 3. Kalikan kerja ideal dengan <code>η_t</code> untuk memperoleh daya aktual dan <code>h_2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin menerima <code>15 kg/s</code> uap <code>h_1 = 3300 kJ/kg</code> dengan <code>h_2s = 2200 kJ/kg</code> dan <code>η_t = 0,88</code>: daya poros <strong><code>Ẇ_t = 15 × 0,88 × 1100 = 14.520 kW</code> (<code>14,52 MW</code>)</strong>. Latihan: hitung entalpi keluar aktual <code>h_2</code>. Jawaban: <code>2332 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Model turbin adiabatik steady; tidak mencakup ekstraksi <em>bleed</em> ganda.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung diagram Mollier Bab 5/B.</p>
<h4>Kesalahan umum</h4><p>Membagi <code>(h_1 − h_2s)</code> dengan <code>η_t</code> alih-alih mengalikannya.</p>
</details>
<details>
<summary><h3>C. Pompa Air Umpan Boiler (<code>w_p = v_f ΔP</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan mengapa kerja pompa air jauh lebih kecil daripada kerja kompresor gas pada rasio tekanan sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan mengapa kerja pompa air jauh lebih kecil daripada kerja kompresor gas pada rasio tekanan sama.</p>
<h4>Poin bahasan</h4><p>Karena cairan hampir <strong>tidak termampatkan</strong> (<code>v_f</code> amat kecil dan konstan), integral kerja aliran reversibel <code>∫ v dP</code> menyusut menjadi <strong><code>w_p,s = v_f (P_2 − P_1)</code></strong>—hanya sekitar <code>1–2%</code> dari kerja turbin uap!</p>
<h4>Definisi &amp; notasi</h4><p><code>Ẇ_p = ṁ v_f (P_2 − P_1) / η_p</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil <code>v_f</code> pada suhu air masuk pompa (misal <code>0,001008 m³/kg</code>). 2. Hitung <code>ΔP</code> dalam <code>kPa</code> agar langsung memberi <code>kJ/kg</code>. 3. Bagi dengan efisiensi isentropik pompa <code>η_p</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Air <code>10 kg/s</code> dipompa dari <code>10 kPa</code> ke <code>10.000 kPa</code> (<code>10 MPa</code>) dengan <code>v_f = 0,00101 m³/kg</code> dan <code>η_p = 0,80</code>: daya pompa <strong><code>Ẇ_p = 10 × 0,00101 × 9990 / 0,80 = 126 kW</code></strong> (hanya ~<code>1%</code> dari turbin <code>14 MW</code>!). Latihan: hitung <code>w_p,s</code> dalam <code>kJ/kg</code>. Jawaban: <code>10,1 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk fluida cair inkompresibel; tidak berlaku untuk kompresi uap atau gas.</p>
<h4>Keterkaitan</h4><p>Menjelaskan keunggulan besar siklus Rankine dibanding Brayton dalam rasio kerja balik.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi dengan <code>η_p</code> untuk pompa (berlawanan arah dari turbin yang dikali <code>η_t</code>).</p>
</details>
<details>
<summary><h3>D. Nozel Uap Adiabatik dan Kecepatan Keluar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengonversi penurunan entalpi uap menjadi energi kinetik pancaran berkecepatan supersonik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi penurunan entalpi uap menjadi energi kinetik pancaran berkecepatan supersonik.</p>
<h4>Poin bahasan</h4><p>Di dalam nozel adiabatik tanpa kerja poros, selisih entalpi <code>h_1 − h_2</code> tepat berubah menjadi kenaikan energi kinetik <strong><code>½ (V_2² − V_1²)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>V_2 = √(V_1² + 2000 (h_1 − h_2))</code>, dengan <code>h</code> dalam <strong><code>kJ/kg</code></strong> dan <code>V</code> dalam <code>m/s</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan faktor konversi <strong><code>2000</code></strong> (<code>1 kJ/kg = 1000 m²/s²</code>). 2. Bila <code>V_1</code> kecil, abaikan <code>V_1²</code>. 3. Cek <code>x_2</code> bila keluar di daerah jenuh.</p>
<h4>Contoh &amp; latihan</h4><p>Uap masuk lambat (<code>V_1 ≈ 0</code>) mengalami penurunan entalpi <code>h_1 − h_2 = 200 kJ/kg</code>: <strong><code>V_2 = √(2000 × 200) = 632 m/s</code></strong>! Latihan: hitung <code>V_2</code> bila <code>Δh = 50 kJ/kg</code>. Jawaban: <code>316 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan dinamika gelombang kejut supersonik; rincian aliran kompresibel di Buku 10–11.</p>
<h4>Keterkaitan</h4><p>Jembatan ke desain nozel turbin impuls Pelton/de Laval.</p>
<h4>Kesalahan umum</h4><p>Melupakan faktor <code>1000</code> saat mengubah <code>kJ/kg</code> ke <code>J/kg</code> di dalam tanda akar.</p>
</details>
<details>
<summary><h3>E. Pencampuran Ruang Terbuka (<em>Mixing Chamber</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyelesaikan suhu atau kualitas uap hasil pencampuran dua aliran air/uap pada tekanan sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan suhu atau kualitas uap hasil pencampuran dua aliran air/uap pada tekanan sama.</p>
<h4>Poin bahasan</h4><p>Pada ruang pencampur adiabatik tanpa kerja poros (seperti <em>deaerator</em> atau pemanas air mandi), berlaku serentak kekekalan massa <strong><code>ṁ_3 = ṁ_1 + ṁ_2</code></strong> dan kekekalan entalpi <strong><code>ṁ_3 h_3 = ṁ_1 h_1 + ṁ_2 h_2</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>h_3 = (ṁ_1 h_1 + ṁ_2 h_2) / (ṁ_1 + ṁ_2)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cari <code>h_1</code> dan <code>h_2</code> pada tekanan pencampuran <code>P</code>. 2. Hitung <code>h_3</code> rata-rata tertimbang massa. 3. Tentukan fase <code>3</code> dari tabel pada tekanan <code>P</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Uap <code>1 kg/s</code> (<code>h_1 = 2700 kJ/kg</code>) dicampur dengan air dingin <code>4 kg/s</code> (<code>h_2 = 100 kJ/kg</code>): <strong><code>h_3 = (2700 + 400) / 5 = 620 kJ/kg</code></strong> (seluruh uap mengembun menjadi air panas <code>~148 °C</code> pada <code>5 bar</code>). Latihan: hitung <code>h_3</code> bila massa uap naik menjadi <code>2 kg/s</code>. Jawaban: <code>967 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Tekanan ketiga port dianggap seragam.</p>
<h4>Keterkaitan</h4><p>Konsep langsung dari <em>deaerator</em> PLTU (Buku 48).</p>
<h4>Kesalahan umum</h4><p>Merata-ratakan suhu <code>T_1</code> dan <code>T_2</code> secara langsung padahal salah satu aliran sedang berwujud uap!</p>
</details>
<details>
<summary><h3>F. Katup Ekspansi dan Pemulihan Tekanan (<em>Flash Vessel</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerapkan persamaan energi aliran tunak pada katup pengurang tekanan uap (<em>PRV</em>) adiabatik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan energi aliran tunak pada katup pengurang tekanan uap (<em>PRV</em>) adiabatik.</p>
<h4>Poin bahasan</h4><p>Pada <em>Pressure Reducing Valve</em> (PRV), uap bertekanan tinggi diturunkan tekanannya menuju tekanan proses tanpa kerja poros (<code>Ẇ = 0</code>) dan tanpa kalor (<code>Q̇ = 0</code>), sehingga entalpi tetap <strong><code>h_2 = h_1</code></strong> dan uap menjadi lebih kering atau sedikit <em>superheated</em>.</p>
<h4>Definisi &amp; notasi</h4><p><code>h_2 = h_1</code> dengan <code>s_2 &gt; s_1</code> (proses ireversibel) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil <code>h_1</code> di hulu PRV. 2. Gunakan <code>P_2</code> dan <code>h_2 = h_1</code> di hilir. 3. Baca <code>T_2</code> atau <code>x_2</code> di tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Uap jenuh kering <code>1,0 MPa</code> (<code>h_1 = 2777,1 kJ/kg</code>) diturunkan lewat PRV ke <code>0,3 MPa</code> (<code>h_g = 2724,9 kJ/kg</code>): uap keluar tetap <strong>superheated</strong> (<code>T_2 ≈ 158 °C</code>, <code>ΔT_sh ≈ 24 °C</code>)! Latihan: mengapa pabrik besar lebih suka memakai turbin <em>back-pressure</em> daripada PRV? Jawaban: karena menghasilkan listrik gratis sambil menurunkan tekanan uap.</p>
<h4>Batas Cakupan</h4><p>Fokus pada sifat termodinamika PRV; ukuran katup mekanis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi daftar komponen aliran tunak Bab 11.</p>
<h4>Kesalahan umum</h4><p>Menghitung PRV sebagai proses isentropik seolah mampu menurunkan suhu setinggi turbin.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Refrigeran dan Fluida Kerja Selain Air</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan keterampilan tabel sifat zat murni yang sama pada refrigeran <code>R-134a</code>, amonia (<code>NH_3</code>), dan <code>CO_2</code>.</p>
<details>
<summary><h3>A. Kesamaan Struktur Tabel <code>R-134a</code> dengan Tabel Air</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membiasakan pembaca berpindah dari air (<code>H_2O</code>) ke fluida bertitik didih rendah (<code>R-134a</code>) tanpa kebingungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membiasakan pembaca berpindah dari air (<code>H_2O</code>) ke fluida bertitik didih rendah (<code>R-134a</code>) tanpa kebingungan.</p>
<h4>Poin bahasan</h4><p>Tabel <code>R-134a</code> memiliki format persis sama: <strong>jenuh (basis <code>T</code> dan <code>P</code>)</strong>, <strong>uap panas lanjut</strong>, dan <strong>cair terkompresi</strong>. Perbedaan utamanya hanyalah skala suhu kerja (<code>−40 °C hingga +100 °C</code>) dan nilai entalpi yang lebih kecil.</p>
<h4>Definisi &amp; notasi</h4><p>Pada <code>R-134a</code>, <code>h_fg ≈ 150–215 kJ/kg</code> (sekitar <code>1/10</code> dari air <code>~2257 kJ/kg</code>) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek titik referensi entropi/entalpi nol tabel (biasanya <code>h_f = 0</code> di <code>−40 °C</code> untuk ASHRAE). 2. Jangan pernah mencampur dua tabel berbeda datum dalam satu siklus!</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>R-134a</code> jenuh <code>T = 0 °C</code>: <code>P_sat = 293,0 kPa</code>, <code>h_f = 51,9 kJ/kg</code>, <code>h_g = 250,5 kJ/kg</code> (<code>h_fg = 198,6 kJ/kg</code>). Untuk menyerap <code>Q = 5 kW</code> di evaporator, butuh <strong><code>ṁ = 5 / 198,6 = 0,0252 kg/s</code></strong>. Latihan: hitung <code>ṁ</code> jika <code>Q = 10 kW</code>. Jawaban: <code>0,0504 kg/s</code>.</p>
<h4>Batas Cakupan</h4><p>Aplikasi sifat refrigeran dasar; desain siklus AC/HVAC penuh di Buku 54.</p>
<h4>Keterkaitan</h4><p>Menguatkan keterampilan tabel Bab 4 ke zat murni lain.</p>
<h4>Kesalahan umum</h4><p>Mencampur nilai entalpi dari tabel berdatum <code>0 °C</code> (IIR) dengan tabel berdatum <code>−40 °C</code> (ASHRAE).</p>
</details>
<details>
<summary><h3>B. Perubahan Kualitas <code>x</code> pada Katup Ekspansi Refrigeran</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung fraksi <em>flash vapor</em> yang langsung terbentuk saat refrigeran cair tekanan tinggi dicekik ke evaporator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung fraksi <em>flash vapor</em> yang langsung terbentuk saat refrigeran cair tekanan tinggi dicekik ke evaporator.</p>
<h4>Poin bahasan</h4><p>Saat <code>R-134a</code> cair jenuh pada kondensor (<code>P_high</code>) melewati katup ekspansi menuju tekanan rendah (<code>P_low</code>), sebagian cairan seketika menguap (<strong>flash gas</strong>) sambil mendinginkan sisa cairan ke <code>T_evap</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>x_4 = (h_3 − h_f,low) / h_fg,low</code> (karena <code>h_4 = h_3</code>) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil <code>h_3 = h_f(P_high)</code> (atau <em>subcooled</em> di <code>T_3</code>). 2. Pindah ke tekanan evaporator <code>P_low</code>. 3. Hitung <code>x_4</code> dari <code>h_f</code> dan <code>h_fg</code> di <code>P_low</code>.</p>
<h4>Contoh &amp; latihan</h4><p><code>R-134a</code> cair jenuh <code>T_3 = 40 °C</code> (<code>h_3 = 108,3 kJ/kg</code>) dicekik ke <code>T_4 = −10 °C</code> (<code>h_f = 38,5</code>, <code>h_fg = 205,7 kJ/kg</code>): <strong><code>x_4 = (108,3 − 38,5)/205,7 = 0,339</code> (<code>33,9%</code> langsung jadi gas!)</strong>. Latihan: mengapa <em>subcooling</em> sebelum katup menguntungkan? Jawaban: menurunkan <code>h_3</code> dan <code>x_4</code> sehingga kapasitas serap panas evaporator meningkat.</p>
<h4>Batas Cakupan</h4><p>Menjelaskan kerja katup ekspansi kulkas dan AC.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung <em>throttling</em> Bab 5/C.</p>
<h4>Kesalahan umum</h4><p>Mengira seluruh cairan masuk evaporator berada pada <code>x = 0</code>.</p>
</details>
<details>
<summary><h3>C. Amonia (<code>NH_3</code>) dan Keunggulan Kalor Laten Tinggi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan kebutuhan laju massa amonia (<code>R-717</code>) terhadap <code>R-134a</code> pada pabrik es dan <em>cold storage</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kebutuhan laju massa amonia (<code>R-717</code>) terhadap <code>R-134a</code> pada pabrik es dan <em>cold storage</em>.</p>
<h4>Poin bahasan</h4><p><strong>Amonia (<code>NH_3</code>)</strong> memiliki kalor laten sangat tinggi (<code>h_fg ≈ 1200–1350 kJ/kg</code>) sehingga laju massa yang disirkulasikan hanya sekitar <strong><code>1/6</code> dari <code>R-134a</code></strong>, meski beracun sehingga terbatas pada sistem industri tertutup.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai <code>h_fg</code> tinggi memangkas ukuran pipa cair dan daya pemompaan refrigeran (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan nilai <code>h_fg</code> pada suhu evaporator yang sama (<code>−10 °C</code>). 2. Evaluasi keselamatan toksisitas vs efisiensi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk beban dingin <code>100 kW</code> pada <code>−10 °C</code>: <code>R-134a</code> (<code>h_fg ≈ 206</code>) butuh <code>0,485 kg/s</code>, sedangkan <code>NH_3</code> (<code>h_fg ≈ 1296</code>) hanya butuh <strong><code>0,077 kg/s</code></strong>. Latihan: sebutkan dampak lingkungan <code>GWP</code> amonia (<code>R-717</code>). Jawaban: <strong><code>GWP = 0</code> dan <code>ODP = 0</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Perbandingan teknis fluida kerja industri.</p>
<h4>Keterkaitan</h4><p>Kontras terhadap <code>R-134a</code> Bab 12/A.</p>
<h4>Kesalahan umum</h4><p>Memakai pipa tembaga pada instalasi amonia (amonia cepat mengkorosi tembaga bila ada sedikit air!).</p>
</details>
<details>
<summary><h3>D. Refrigeran <code>CO_2</code> (<code>R-744</code>) dan Siklus Transkritis</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa <code>CO_2</code> sering beroperasi di atas titik kritisnya (<code>31,0 °C</code>, <code>7,38 MPa</code>) pada iklim tropis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa <code>CO_2</code> sering beroperasi di atas titik kritisnya (<code>31,0 °C</code>, <code>7,38 MPa</code>) pada iklim tropis.</p>
<h4>Poin bahasan</h4><p>Karena suhu kritis <code>CO_2</code> hanya <strong><code>31,0 °C</code></strong>, saat suhu udara luar mencapai <code>35 °C</code> tidak terjadi kondensasi mendatar di sisi panas. Sebagai gantinya, digunakan <strong>gas cooler</strong> di wilayah fluida superkritis!</p>
<h4>Definisi &amp; notasi</h4><p><code>P_cr(CO_2) = 7,377 MPa</code>, <code>T_cr(CO_2) = 30,98 °C</code> (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan suhu lingkungan pembuang panas dengan <code>31 °C</code>. 2. Bila <code>&gt; 31 °C</code>, perlakukan sisi buang panas sebagai pendinginan gas bertekanan tinggi tanpa nilai <code>T_sat</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>P = 9,0 MPa</code> (di atas <code>P_cr</code>), <code>CO_2</code> didinginkan mulus dari <code>100 °C</code> ke <code>35 °C</code> tanpa perubahan fase mendadak sebelum dicekik ke evaporator <code>3,5 MPa</code> (<code>0 °C</code>). Latihan: sebutkan keunggulan lingkungan <code>CO_2</code>. Jawaban: alami, tidak beracun, tidak mudah terbakar, <code>GWP = 1</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar aplikasi fluida superkritis nyata.</p>
<h4>Keterkaitan</h4><p>Menghubungkan titik kritis Bab 2/D ke teknologi refrigerasi mutakhir.</p>
<h4>Kesalahan umum</h4><p>Mencari suhu kondensasi <code>T_sat</code> untuk <code>CO_2</code> pada tekanan <code>9 MPa</code>.</p>
</details>
<details>
<summary><h3>E. Memilih Fluida Kerja untuk <em>Organic Rankine Cycle</em> (ORC)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa panas limbah suhu rendah (<code>90–150 °C</code>) lebih baik memakai fluida organik daripada air.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa panas limbah suhu rendah (<code>90–150 °C</code>) lebih baik memakai fluida organik daripada air.</p>
<h4>Poin bahasan</h4><p>Air memiliki titik didih terlalu tinggi pada tekanan sedang dan <code>v_g</code> raksasa pada tekanan rendah. Fluida organik (seperti <code>R-245fa</code> atau <em>pentane</em>) memungkinkan ekspansi turbin kompak yang bahkan tetap <strong>kering (<code>x &gt; 1</code>)</strong> sepanjang ekspansi (<em>dry fluid</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Pada <em>dry fluid</em>, garis uap jenuh <code>s_g</code> di diagram <code>T–s</code> condong <strong>ke kanan</strong> sehingga ekspansi turun menjauhi kubah basah! (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek kemiringan garis <code>s_g</code> fluida (<code>ds/dT &gt; 0</code> = <em>dry fluid</em>). 2. Pastikan <code>T_sumber &lt; T_cr</code> atau sesuaikan tekanan siklus. 3. Hitung efisiensi termal sederhana.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sumber panas <code>120 °C</code>, air hanya menghasilkan uap <code>~2 bar</code> bervolume besar, sedangkan <code>R-245fa</code> langsung menghasilkan tekanan kompak <strong><code>~19 bar</code></strong> tanpa erosi tetesan air di turbin! Latihan: sebutkan satu keunggulan <em>dry fluid</em> bagi sudu turbin. Jawaban: bebas erosi tetesan cair (<em>moisture</em> nol).</p>
<h4>Batas Cakupan</h4><p>Pengantar pilihan fluida kerja di luar air.</p>
<h4>Keterkaitan</h4><p>Menutup kajian zat murni alternatif menuju eksperimen dan komputasi.</p>
<h4>Kesalahan umum</h4><p>Menggunakan air biasa untuk memanen panas limbah bersuhu <code>85 °C</code> pada pembangkit mini.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Pendekatan Eksperimen dan Pengukuran Sifat Fase</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode praktis di laboratorium/pabrik untuk mengukur kualitas uap, memverifikasi tabel, dan mencegah kesalahan baca tekanan.</p>
<details>
<summary><h3>A. Throttling Calorimeter untuk Mengukur Kualitas Uap Tinggi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan nilai <code>x_1</code> pada pipa uap basah dengan mencekiknya ke zona <em>superheated</em> di tekanan atmosfer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan nilai <code>x_1</code> pada pipa uap basah dengan mencekiknya ke zona <em>superheated</em> di tekanan atmosfer.</p>
<h4>Poin bahasan</h4><p>Tidak mungkin mengetahui kualitas uap hanya dari <code>(P_1, T_1)</code> di pipa jenuh. Dengan mengambil sampel kecil dan mencekiknya adiabatik ke tekanan atmosfer (<code>P_2 ≈ 100 kPa</code>), uap berubah menjadi <strong>superheated</strong> sehingga <strong><code>h_1 = h_2(P_2, T_2)</code></strong> langsung terukur!</p>
<h4>Definisi &amp; notasi</h4><p><code>x_1 = [h_2(P_2, T_2) − h_f1] / h_fg1</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur <code>P_1</code> di pipa utama. 2. Ukur <code>P_2</code> dan <code>T_2</code> di ruang ekspansi calorimeter. 3. Pastikan <code>T_2 &gt; T_sat(P_2)</code> (minimal <code>+5 °C</code> <em>superheat</em>). 4. Hitung <code>x_1</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa uap <code>P_1 = 1,0 MPa</code> (<code>h_f1 = 762,5</code>, <code>h_fg1 = 2014,6 kJ/kg</code>) dicekik ke <code>P_2 = 100 kPa</code>, terbaca <code>T_2 = 115 °C</code> (<code>h_2 = 2706,6 kJ/kg</code>): <strong><code>x_1 = (2706,6 − 762,5)/2014,6 = 0,965</code> (<code>96,5%</code>)</strong>. Latihan: apa batas alat ini? Jawaban: hanya bekerja bila uap cukup kering (<code>x_1 ≥ ~0,94–0,95</code>).</p>
<h4>Batas Cakupan</h4><p>Aplikasi lapangan elegan dari proses isentalpik Bab 5/C.</p>
<h4>Keterkaitan</h4><p>Solusi nyata keterbatasan postulat keadaan Bab 1/C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <em>throttling calorimeter</em> saat uap sangat basah (<code>x_1 = 0,70</code>) sehingga <code>T_2</code> tetap tertahan di <code>100 °C</code>.</p>
</details>
<details>
<summary><h3>B. Separating Calorimeter untuk Uap Sangat Basah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menimbang secara fisik air cair yang dipisahkan dari uap untuk mengukur kualitas rendah (<code>x &lt; 0,90</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menimbang secara fisik air cair yang dipisahkan dari uap untuk mengukur kualitas rendah (<code>x &lt; 0,90</code>).</p>
<h4>Poin bahasan</h4><p>Ketika kualitas uap terlalu rendah untuk <em>throttling calorimeter</em>, aliran dilewatkan ke ruang pemisah mekanis yang menampung air cair (<code>m_f</code>) sementara uap kering (<code>m_g</code>) dikondensasikan dan ditimbang terpisah.</p>
<h4>Definisi &amp; notasi</h4><p><code>x = m_g / (m_g + m_f)</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan air terpisah selama interval waktu tetap (<code>m_f</code>). 2. Kumpulkan kondensat uap keluar (<code>m_g</code>). 3. Hitung <code>x</code> langsung dari definisi.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam <code>5 menit</code>, terkumpul <code>m_f = 0,8 kg</code> air cair dan <code>m_g = 3,2 kg</code> kondensat uap: <strong><code>x = 3,2 / 4,0 = 0,80</code> (<code>80%</code>)</strong>. Latihan: mengapa alat ini sering dirangkai seri dengan <em>throttling calorimeter</em>? Jawaban: untuk menangkap sisa sedikit kelembapan yang lolos dari pemisah mekanis.</p>
<h4>Batas Cakupan</h4><p>Metode pengukuran mekanis dasar.</p>
<h4>Keterkaitan</h4><p>Melengkapi subbab 13/A.</p>
<h4>Kesalahan umum</h4><p>Menimbang <code>m_f</code> tanpa memastikan pipa keluaran uap bebas kebocoran atau kehilangan panas besar.</p>
</details>
<details>
<summary><h3>C. Verifikasi Akurasi Termometer pada Titik Beku &amp; Didih</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Melakukan kalibrasi cepat dua titik menggunakan campuran es–air dan air mendidih pada tekanan lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan kalibrasi cepat dua titik menggunakan campuran es–air dan air mendidih pada tekanan lokal.</p>
<h4>Poin bahasan</h4><p>Campuran es murni dan air suling selalu berada di <code>0,0 °C</code>. Titik didih air dikoreksi terhadap <strong>tekanan barometer lokal</strong> (mengingat tiap penurunan <code>1 kPa</code> menurunkan titik didih sekitar <code>0,28 °C</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>T_boil ≈ 100 °C − 0,28 × (101,3 − P_atm_kPa)</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Celupkan probe ke bubur es–air, catat penyimpangan dari <code>0,0 °C</code>. 2. Cek <code>P_atm</code> lokal dan hitung <code>T_boil</code> referensi. 3. Uji probe di uap air mendidih.</p>
<h4>Contoh &amp; latihan</h4><p>Di kota dataran tinggi bertekanan <code>P_atm = 91,3 kPa</code> (<code>−10 kPa</code>), air mendidih pada <strong><code>~97,2 °C</code></strong>, bukan <code>100,0 °C</code>. Latihan: berapa titik didih air di dataran tinggi <code>81,3 kPa</code>? Jawaban: <code>~94,4 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Praktik kalibrasi laboratorium sederhana.</p>
<h4>Keterkaitan</h4><p>Menautkan Clausius–Clapeyron Bab 9/B ke pengukuran.</p>
<h4>Kesalahan umum</h4><p>Menganggap termometer rusak karena membaca <code>97 °C</code> saat mencelupkannya ke air mendidih di pegunungan.</p>
</details>
<details>
<summary><h3>D. Mengatasi Kesalahan <em>Head</em> Kolom Kondensat pada Manometer</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengoreksi bacaan sensor tekanan uap yang dipasang di bawah pipa utama melalui pipa sifon berisi air.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengoreksi bacaan sensor tekanan uap yang dipasang di bawah pipa utama melalui pipa sifon berisi air.</p>
<h4>Poin bahasan</h4><p>Untuk melindungi sensor tekanan dari panas uap langsung, dipasang <strong>pipa sifon (pigtail)</strong> berisi air dingin setinggi <code>Δz</code>. Berat kolom air tersebut menambah tekanan bacaan sebesar <strong><code>ρ g Δz</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_pipe = P_gauge_sensor − ρ g Δz</code> (bila sensor di bawah pipa) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur beda ketinggian <code>Δz</code> antara sumbu pipa uap dan diafragma sensor. 2. Hitung koreksi hidrostatik <code>ρ g Δz</code> (<code>~9,8 kPa/m</code>). 3. Kurangkan dari bacaan sensor.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor tekanan dipasang <code>2 m</code> di bawah pipa uap membaca <code>520 kPa</code>: koreksi kolom air <code>19,6 kPa</code>, sehingga tekanan uap asli <strong><code>500,4 kPa</code></strong>. Latihan: apakah koreksi ini penting pada pipa uap <code>10 MPa</code>? Jawaban: sangat kecil (<code>&lt; 0,2%</code>), tetapi krusial pada kondensor vakum atau uap tekanan rendah!</p>
<h4>Batas Cakupan</h4><p>Detail praktis instrumentasi tekanan uap.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 1/E.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan beda tinggi <code>3 m</code> pada pipa uap tekanan rendah <code>100 kPa</code> (galat <code>30%</code>!).</p>
</details>
<details>
<summary><h3>E. Membaca Anomali Data pada Pengujian Titik Jenuh</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali sinyal adanya gas tak terkondensasi (udara) di dalam bejana uap jenuh dari ketidakcocokan <code>P</code> dan <code>T</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali sinyal adanya gas tak terkondensasi (udara) di dalam bejana uap jenuh dari ketidakcocokan <code>P</code> dan <code>T</code>.</p>
<h4>Poin bahasan</h4><p>Pada zat murni jenuh, pasangan <code>(P, T)</code> wajib jatuh <strong>tepat</strong> di kurva <code>P_sat(T)</code>. Apabila pada <code>P_total = 200 kPa</code> termometer hanya membaca <code>110 °C</code> (bukan <code>120,2 °C</code>), hampir pasti <strong>ada udara bocor</strong> di dalam sistem (<code>P_tot = P_uap + P_udara</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Hukum Dalton: <code>P_total = P_steam(T) + P_air</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan <code>T_ukur</code> terhadap <code>T_sat(P_ukur)</code>. 2. Bila <code>T_ukur &lt; T_sat</code>, hitung tekanan parsial uap sebenarnya <code>P_sat(T_ukur)</code>. 3. Selisihnya adalah tekanan parsial udara terjebak!</p>
<h4>Contoh &amp; latihan</h4><p>Autoklaf/pemanas membaca <code>P = 200 kPa</code> tetapi suhu hanya <code>110 °C</code> (<code>P_sat = 143,3 kPa</code>). Artinya terdapat <strong><code>56,7 kPa</code> tekanan udara</strong> terjebak yang menghambat sterilisasi dan perpindahan panas! Latihan: berapa <code>T_sat</code> seharusnya pada <code>200 kPa</code> murni? Jawaban: <code>120,2 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Diagnostik nyata sterilisasi uap dan <em>condenser</em> pabrik.</p>
<h4>Keterkaitan</h4><p>Menyambung sifat zat murni dengan hukum Dalton gas ideal (Buku 64).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan autoklaf sudah cukup panas (<code>120 °C</code>) hanya dari pembacaan jarum tekanan <code>2 bar</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Studi Kasus Terpadu: Sistem Uap dan Tangki Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan pembacaan tabel, interpolasi, diagram <code>T–s</code>/<code>h–s</code>, dan hukum pertama dalam tiga kasus perhitungan lengkap.</p>
<details>
<summary><h3>A. Studi Kasus 1: Ukuran Tangki Air Panas &amp; Kualitas Uap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung perubahan tekanan, suhu, dan massa tiap fase ketika tangki kaku air didinginkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan tekanan, suhu, dan massa tiap fase ketika tangki kaku air didinginkan.</p>
<h4>Poin bahasan</h4><p>Tangki kaku <code>V = 2 m³</code> berisi uap jenuh pada <code>P_1 = 500 kPa</code> (<code>v_g = 0,3748 m³/kg</code>, <code>u_g = 2560,7 kJ/kg</code>). Tangki didinginkan hingga <code>P_2 = 100 kPa</code> (<code>v_f = 0,001043</code>, <code>v_g = 1,694</code>, <code>u_f = 417,4</code>, <code>u_fg = 2088,2</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Tetapkan massa konstan <code>m = V / v_1</code> dan volume tetap <code>v_2 = v_1</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung massa total <code>m</code>. 2. Hitung <code>x_2</code> dari <code>v_2 = 0,3748 m³/kg</code>. 3. Hitung <code>u_2</code> dan total kalor dilepas <code>Q = m(u_2 − u_1)</code>.</p>
<h4>Contoh &amp; latihan</h4><p><code>m = 2 / 0,3748 = 5,336 kg</code>. Di <code>100 kPa</code>: <strong><code>x_2 = (0,3748 − 0,001043)/(1,694 − 0,001043) = 0,221</code></strong> (<code>22,1%</code> uap, <code>4,16 kg</code> telah mengembun!). <code>u_2 = 417,4 + 0,221(2088,2) = 878,9 kJ/kg</code>. Kalor keluar <strong><code>Q = 5,336(878,9 − 2560,7) = −8974 kJ</code></strong>. Latihan: hitung massa air cair yang terbentuk. Jawaban: <code>4,16 kg</code>.</p>
<h4>Batas Cakupan</h4><p>Sintesis Bab 2, 3, 4, dan 10.</p>
<h4>Keterkaitan</h4><p>Contoh prototipikal sistem tertutup.</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>Q</code> memakai <code>h</code> alih-alih <code>u</code> pada tangki kaku.</p>
</details>
<details>
<summary><h3>B. Studi Kasus 2: Evaluasi Turbin Uap 10 MW pada PLTU Kecil</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung laju massa uap yang dibutuhkan serta kualitas uap keluar untuk sebuah turbin bertekanan menengah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju massa uap yang dibutuhkan serta kualitas uap keluar untuk sebuah turbin bertekanan menengah.</p>
<h4>Poin bahasan</h4><p>Turbin adiabatik (<code>η_t = 0,85</code>) menerima uap <code>P_1 = 4,0 MPa</code>, <code>T_1 = 400 °C</code> (<code>h_1 = 3214,5</code>, <code>s_1 = 6,7714</code>) dan membuang pada <code>P_2 = 10 kPa</code> (<code>h_f = 191,8</code>, <code>h_fg = 2392,1</code>, <code>s_f = 0,6492</code>, <code>s_fg = 7,4996</code>). Target daya <strong><code>10 MW</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Cek baik kebutuhan debit <code>ṁ</code> maupun batas erosi <code>x_2 ≥ 0,88</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cari <code>x_2s</code> dari <code>s_2s = s_1</code>. 2. Hitung <code>h_2s</code> dan kerja ideal <code>w_s</code>. 3. Hitung <code>w_t = η_t w_s</code>, <code>ṁ = 10.000 / w_t</code>, dan cek <code>x_2</code> aktual.</p>
<h4>Contoh &amp; latihan</h4><p><code>x_2s = (6,7714 − 0,6492)/7,4996 = 0,8163</code> → <code>h_2s = 2144,5 kJ/kg</code> (<code>w_s = 1070 kJ/kg</code>). Kerja aktual <code>w_t = 0,85(1070) = 909,5 kJ/kg</code>, <code>h_2 = 2305,0 kJ/kg</code>, <strong><code>ṁ = 11,0 kg/s</code></strong>. Kualitas aktual <strong><code>x_2 = (2305 − 191,8)/2392,1 = 0,883</code></strong> (tepat aman di atas <code>0,88</code>!). Latihan: berapa <code>w_t</code> jika <code>η_t = 0,80</code>? Jawaban: <code>856 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Sintesis Bab 4, 5, dan 11.</p>
<h4>Keterkaitan</h4><p>Latihan standar insinyur pembangkit.</p>
<h4>Kesalahan umum</h4><p>Lupa mengecek <code>x_2</code> aktual (hanya mengecek <code>x_2s = 0,816</code> lalu panik padahal ireversibilitas mengeringkan uap ke <code>0,883</code>!).</p>
</details>
<details>
<summary><h3>C. Studi Kasus 3: Penyimpanan Gas Alam Terkompresi (CNG) 200 bar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan estimasi massa metana dalam tabung CNG memakai gas ideal vs faktor kompresibilitas <code>Z</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan estimasi massa metana dalam tabung CNG memakai gas ideal vs faktor kompresibilitas <code>Z</code>.</p>
<h4>Poin bahasan</h4><p>Tabung CNG <code>V = 0,10 m³</code> diisi metana (<code>R = 0,5183 kJ/kg·K</code>, <code>T_cr = 190,6 K</code>, <code>P_cr = 4,60 MPa</code>) hingga <code>P = 20 MPa</code> (<code>200 bar</code>) pada <code>T = 300 K</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Hitung <code>P_R = P / P_cr</code> dan <code>T_R = T / T_cr</code> untuk mengonfirmasi deviasi nyata (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung massa ideal <code>m_id = P V / (R T)</code>. 2. Cari <code>Z</code> pada <code>(P_R, T_R)</code>. 3. Hitung massa nyata <code>m_act = m_id / Z</code>.</p>
<h4>Contoh &amp; latihan</h4><p><code>m_id = (20.000 × 0,10)/(0,5183 × 300) = 12,86 kg</code>. Pada <code>P_R = 4,35</code> dan <code>T_R = 1,57</code>, bagan memberi <strong><code>Z ≈ 0,83</code></strong>, sehingga massa aktual <strong><code>m_act = 12,86 / 0,83 = 15,49 kg</code></strong> (<code>+20,4%</code> lebih banyak dari prediksi ideal!). Latihan: berapa energi simpan ekstra bila kalor bakar <code>50 MJ/kg</code>? Jawaban: <code>+131,5 MJ</code>.</p>
<h4>Batas Cakupan</h4><p>Sintesis Bab 6 (gas nyata).</p>
<h4>Keterkaitan</h4><p>Contoh dampak ekonomi nyata koreksi <code>Z</code>.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan <code>Z</code> pada desain stasiun pengisian CNG sehingga salah menghitung volume cadangan.</p>
</details>
<details>
<summary><h3>D. Perbandingan Daya Kompresi Gas Ideal vs Uap Nyata</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengevaluasi galat perhitungan daya kompresor <code>R-134a</code> bila disederhanakan memakai rumus gas ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi galat perhitungan daya kompresor <code>R-134a</code> bila disederhanakan memakai rumus gas ideal.</p>
<h4>Poin bahasan</h4><p>Di dekat kubah jenuh, faktor kompresibilitas <code>R-134a</code> jatuh ke <code>Z ≈ 0,82</code>. Menggunakan rumus <code>k/(k−1) R T</code> gas ideal sering menghasilkan galat <code>10–20%</code> terhadap selisih entalpi tabel <code>h_2 − h_1</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk seluruh uap refrigeran, selalu gunakan <strong><code>Ẇ = ṁ (h_2 − h_1)</code></strong> dari tabel atau <code>CoolProp</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>w_s = h_2s − h_1</code> dari tabel <code>R-134a</code>. 2. Bandingkan dengan rumus gas ideal isentropik. 3. Amati selisih akibat deviasi <code>Z &lt; 1</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kompresi <code>R-134a</code> dari <code>0,2 MPa</code> (<code>T = −10 °C</code>) ke <code>1,0 MPa</code>: tabel memberi <code>w_s ≈ 32 kJ/kg</code>, sedangkan taksiran gas ideal kasar meleset beberapa <code>kJ/kg</code> (setara <code>10–15%</code> ukuran motor listrik kompresor). Latihan: mengapa udara pada rasio tekan sama justru akurat memakai gas ideal? Jawaban: karena <code>T_R &gt; 2</code> dan <code>P_R &lt; 0,3</code> (<code>Z ≈ 1</code>).</p>
<h4>Batas Cakupan</h4><p>Memperkuat batas cakupan antara Buku 63 dan Buku 64.</p>
<h4>Keterkaitan</h4><p>Transisi menuju Bab 15 (komputasi Python).</p>
<h4>Kesalahan umum</h4><p>Menyelesaikan seluruh soal siklus AC memakai rumus <code>c_p ΔT</code> gas ideal.</p>
</details>
<details>
<summary><h3>E. Audit Dimensi dan Tanda Kerja pada Ketiga Kasus</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerapkan cek kewajaran satuan (<code>kPa·m³ = kJ</code>, <code>kg/s × kJ/kg = kW</code>) dan konvensi tanda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan cek kewajaran satuan (<code>kPa·m³ = kJ</code>, <code>kg/s × kJ/kg = kW</code>) dan konvensi tanda.</p>
<h4>Poin bahasan</h4><p>Konvensi tanda baku termodinamika: <strong><code>Q</code> masuk positif (<code>+</code>)</strong>, <strong><code>W</code> keluar positif (<code>+</code>)</strong>. Pada turbin <code>Ẇ &gt; 0</code>; pada pompa/kompresor daya dibutuhkan <code>Ẇ_in &gt; 0</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh sifat spesifik energi (<code>u, h</code>) konsisten dalam <strong><code>kJ/kg</code></strong> dan <code>s</code> dalam <strong><code>kJ/kg·K</code></strong> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek <code>P</code> dalam <code>kPa</code> bila dikali <code>v</code> dalam <code>m³/kg</code>. 2. Cek <code>T</code> wajib dalam <strong>kelvin</strong> untuk rumus <code>Z</code>, Clapeyron, dan entropi. 3. Pastikan arah tanda kalor/kerja masuk akal secara fisik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus tangki didinginkan (14/A), nilai <code>Q = −8974 kJ</code> (negatif = kalor keluar). Pada kasus turbin (14/B), <code>w_t = +909,5 kJ/kg</code> (positif = kerja dihasilkan). Latihan: berapa nilai <code>1 MPa × 0,01 m³</code> dalam <code>kJ</code>? Jawaban: <strong><code>10 kJ</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Kendali mutu perhitungan termodinamika.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus manual menuju komputasi Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mencampur <code>MPa</code> dengan <code>kJ/kg</code> sehingga meleset tepat <code>1000×</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Komputasi Sifat Zat Murni dengan Python (CoolProp / iapws)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pustaka Python modern untuk menggantikan interpolasi ganda manual yang lambat dan rawan salah ketik.</p>
<details>
<summary><h3>A. Mengambil Sifat Air Standar IF97 dengan <code>iapws</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung <code>v, u, h, s, x</code> air dan uap dalam satu baris kode Python berakurasi <code>&lt; 0,01%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <code>v, u, h, s, x</code> air dan uap dalam satu baris kode Python berakurasi <code>&lt; 0,01%</code>.</p>
<h4>Poin bahasan</h4><p>Pustaka <strong><code>iapws</code></strong> mengimplementasikan penuh standar <strong>IAPWS-IF97</strong>. Cukup masukkan dua sifat independen (misal <code>P</code> dalam <code>MPa</code> dan <code>T</code> dalam <code>K</code>), seluruh sifat lain langsung tersedia tanpa interpolasi manual!</p>
<h4>Definisi &amp; notasi</h4><p>Contoh: <code>s = IAPWS97(P=1.0, T=573.15)</code> menghasilkan <code>s.h = 3051,6 kJ/kg</code> (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang <code>pip install iapws</code>. 2. Konversi input ke <code>MPa</code> dan <code>K</code>. 3. Verifikasi satu titik terhadap tabel cetak buku teks untuk memastikan satuan benar.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>(P = 0,9 MPa, T = 275 °C = 548,15 K)</code> yang sebelumnya butuh 3 interpolasi manual di Bab 4/D, <code>IAPWS97(P=0.9, T=548.15).h</code> langsung mengembalikan <strong><code>2999,6 kJ/kg</code></strong> dalam <code>&lt; 1 ms</code>! Latihan: apa dua sifat untuk memanggil uap jenuh <code>x = 0,8</code> pada <code>0,5 MPa</code>? Jawaban: <code>IAPWS97(P=0.5, x=0.8)</code>.</p>
<h4>Batas Cakupan</h4><p>Alat bantu komputasi; tidak menggantikan pemahaman kubah jenuh dan postulat keadaan.</p>
<h4>Keterkaitan</h4><p>Mempercepat seluruh perhitungan Bab 4, 5, 11, dan 14.</p>
<h4>Kesalahan umum</h4><p>Memasukkan suhu dalam <code>°C</code> atau tekanan dalam <code>kPa</code> ke <code>IAPWS97()</code> yang menuntut <code>K</code> dan <code>MPa</code>.</p>
</details>
<details>
<summary><h3>B. Multi-Fluida Kerja Menggunakan <code>CoolProp</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengakses sifat lebih dari 100 zat murni (<code>Water</code>, <code>R134a</code>, <code>Ammonia</code>, <code>CO2</code>, <code>Nitrogen</code>) dengan satu API seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengakses sifat lebih dari 100 zat murni (<code>Water</code>, <code>R134a</code>, <code>Ammonia</code>, <code>CO2</code>, <code>Nitrogen</code>) dengan satu API seragam.</p>
<h4>Poin bahasan</h4><p>Pustaka <strong><code>CoolProp</code></strong> (<code>PropsSI</code>) memakai satuan <strong>SI murni (<code>Pa</code>, <code>K</code>, <code>J/kg</code>, <code>m³/kg</code>)</strong>. Satu fungsi <code>PropsSI(&#x27;H&#x27;, &#x27;P&#x27;, P, &#x27;T&#x27;, T, &#x27;R134a&#x27;)</code> menggantikan puluhan halaman lampiran buku teks.</p>
<h4>Definisi &amp; notasi</h4><p>Satuan <code>CoolProp</code>: <code>P</code> dalam <code>Pa</code>, <code>T</code> dalam <code>K</code>, <code>H/U</code> dalam <code>J/kg</code>, <code>S</code> dalam <code>J/kg·K</code>, <code>Q</code> = kualitas uap <code>x</code> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang <code>pip install CoolProp</code>. 2. Pastikan seluruh input dikonversi ke SI murni (<code>×1000</code> untuk <code>kPa → Pa</code>). 3. Bagi hasil <code>H/U/S</code> dengan <code>1000</code> untuk kembali ke <code>kJ/kg</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Evaluasi <code>PropsSI(&#x27;H&#x27;,&#x27;T&#x27;,273.15,&#x27;Q&#x27;,1,&#x27;R134a&#x27;) / 1000</code> memberi entalpi uap jenuh <code>R-134a</code> di <code>0 °C</code> secara instan dan cocok dengan datum IIR. Latihan: sebutkan nama parameter <code>CoolProp</code> untuk kualitas uap <code>x</code>. Jawaban: <strong><code>&#x27;Q&#x27;</code></strong> (hati-hati, bukan kalor!).</p>
<h4>Batas Cakupan</h4><p>Standar terbuka modern simulasi termodinamika.</p>
<h4>Keterkaitan</h4><p>Menyatukan semua fluida kerja Bab 12 dalam satu alat.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa parameter <code>&#x27;Q&#x27;</code> pada <code>CoolProp</code> berarti kualitas uap (<code>0–1</code>), bukan laju kalor.</p>
</details>
<details>
<summary><h3>C. Memplot Kurva Kubah Jenuh <code>T–s</code> dan <code>P–v</code> Otomatis</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghasilkan grafik diagram fase berpresisi tinggi lengkap dengan titik keadaan siklus di Python.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan grafik diagram fase berpresisi tinggi lengkap dengan titik keadaan siklus di Python.</p>
<h4>Poin bahasan</h4><p>Dengan melooping suhu dari <code>T_min</code> ke <code>T_cr</code> sambil mengambil sifat pada <code>x = 0</code> dan <code>x = 1</code>, Python menggambar kubah jenuh mulus lalu menumpuk titik keadaan <code>(1, 2, 3, 4)</code> siklus Rankine atau AC di atasnya.</p>
<h4>Definisi &amp; notasi</h4><p>Sumbu <code>P–v</code> hampir selalu memakai <strong>skala logaritmik (<code>plt.loglog()</code>)</strong> karena <code>v_g</code> ratusan kali lebih besar dari <code>v_f</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat array <code>T</code> dari <code>T_tr</code> hingga <code>T_cr − 0,5</code>. 2. Ambil <code>s_f, s_g</code> (atau <code>v_f, v_g</code>). 3. Plot keduanya dan sambungkan titik proses siklus.</p>
<h4>Contoh &amp; latihan</h4><p>Pada plot <code>P–v</code> air, memakai sumbu linear membuat garis cair jenuh menempel rapat di sumbu <code>y</code> tak terlihat. Mengubahnya ke <code>log–log</code> langsung memunculkan kubah simetris rapi! Latihan: mengapa titik akhir loop berhenti <code>0,5 K</code> sebelum <code>T_cr</code>? Jawaban: menghindari ketidakstabilan numerik tepat di singularitas titik kritis.</p>
<h4>Batas Cakupan</h4><p>Visualisasi otomatis untuk laporan desain.</p>
<h4>Keterkaitan</h4><p>Memperkaya pemahaman visual Bab 2 dan Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menggambar diagram <code>P–v</code> skala linear untuk rentang tekanan <code>10 kPa</code> hingga <code>10 MPa</code>.</p>
</details>
<details>
<summary><h3>D. Menyelesaikan Akar Kubik EOS dengan <code>numpy.roots()</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengevaluasi volume spesifik dan faktor <code>Z</code> dari persamaan van der Waals atau SRK secara numerik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi volume spesifik dan faktor <code>Z</code> dari persamaan van der Waals atau SRK secara numerik.</p>
<h4>Poin bahasan</h4><p>Dengan menyusun koefisien polinomial derajat tiga terhadap <code>Z</code>, satu panggilan <code>np.roots([1, c2, c1, c0])</code> langsung mengembalikan ketiga akar berikut pemisahan fase cair–uap.</p>
<h4>Definisi &amp; notasi</h4><p>Ambil hanya akar <strong>real positif</strong> (<code>abs(r.imag) &lt; 1e-8</code> dan <code>r.real &gt; B</code>) (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung parameter tak berdimensi <code>A</code> dan <code>B</code>. 2. Panggil <code>np.roots()</code>. 3. Filter akar real positif; terkecil = cair, terbesar = uap.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>np.roots()</code> memberi <code>[0.852, 0.112, 0.036]</code>, maka <code>Z_vap = 0,852</code> dan <code>Z_liq = 0,036</code>. Latihan: bila keluar dua akar kompleks konjugat dan satu akar real <code>0,91</code>, apa artinya? Jawaban: kondisi fluida satu fase (uap <em>superheated</em> atau <em>supercritical</em>).</p>
<h4>Batas Cakupan</h4><p>Implementasi komputasi Bab 7/D.</p>
<h4>Keterkaitan</h4><p>Alternatif ringkas untuk memahami kerja internal simulator proses.</p>
<h4>Kesalahan umum</h4><p>Mengambil akar dengan bagian imajiner tanpa memfilter <code>np.isreal()</code>.</p>
</details>
<details>
<summary><h3>E. Validasi Silang Otomatis Menggunakan Relasi Fundamental</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memastikan tidak ada kesalahan satuan dengan mengecek identitas <code>h = u + Pv</code> dan <code>s_fg = h_fg / T</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan tidak ada kesalahan satuan dengan mengecek identitas <code>h = u + Pv</code> dan <code>s_fg = h_fg / T</code>.</p>
<h4>Poin bahasan</h4><p>Menambahkan tiga baris <code>assert</code> (<code>h - (u + P*v) &lt; 1e-2</code>, <code>x</code> dalam <code>[0, 1]</code>, dan <code>s_gen &gt;= 0</code>) secara otomatis mendeteksi kekeliruan input atau salah satuan pada skrip termodinamika.</p>
<h4>Definisi &amp; notasi</h4><p>Identitas eksak <code>h = u + P v</code> wajib dipenuhi seluruh zat murni di setiap titik fase (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek <code>abs(h - (u + P*v))</code> pada setiap hasil properti. 2. Cek hukum kedua <code>s_2 &gt;= s_1</code> untuk proses adiabatik. 3. Pastikan <code>T</code> dalam <code>K</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika satu <code>assert</code> gagal dengan selisih <code>1000×</code>, hampir pasti <code>P</code> masih dalam <code>Pa</code> alih-alih <code>kPa</code>. Latihan: tulis satu <code>assert</code> untuk mengecek <code>s_fg = h_fg / T</code>. Jawaban: <code>assert abs(s_fg - h_fg / T_K) &lt; 0.01</code>.</p>
<h4>Batas Cakupan</h4><p>Kebiasaan kendali mutu perangkat lunak rekayasa.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju kesalahan klasik Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menyalin keluaran skrip Python langsung ke laporan tanpa satu pun cek identitas dasar.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Kesalahan Umum dan Strategi Menghindarinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum lima kesalahan klasik paling sering merusak perhitungan zat murni beserta contoh koreksi angkanya.</p>
<details>
<summary><h3>A. Salah Menggunakan <code>P_gauge</code> di Tabel Uap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memperlihatkan besarnya pergeseran suhu jenuh bila tekanan <em>gauge</em> langsung dipakai masuk tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperlihatkan besarnya pergeseran suhu jenuh bila tekanan <em>gauge</em> langsung dipakai masuk tabel.</p>
<h4>Poin bahasan</h4><p>Pada tekanan rendah (<code>100–300 kPa</code>), perbedaan <code>P_gauge</code> dan <code>P_abs</code> sangat besar. Memasukkan <code>P_gauge = 100 kPa</code> memberi <code>T_sat = 99,6 °C</code>, padahal tekanan sebenarnya <code>P_abs = 201 kPa</code> (<code>T_sat = 120,4 °C</code>!).</p>
<h4>Definisi &amp; notasi</h4><p>Selalu tambahkan <code>P_atm ≈ 101,3 kPa</code> untuk mengubah <em>gauge</em> menjadi <em>absolute</em> (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Garis bawahi kata &#x27;gauge&#x27; atau &#x27;vakum&#x27; di soal. 2. Konversi dulu ke <code>P_abs</code>. 3. Baru buka tabel uap.</p>
<h4>Contoh &amp; latihan</h4><p>Selisih <code>20,8 °C</code> di atas langsung membalik status air bersuhu <code>110 °C</code>: dikira <em>superheated</em>, padahal sebenarnya <strong>cair terkompresi</strong>! Latihan: berapa <code>P_abs</code> jika manometer vakum membaca <code>80 kPa</code> (<code>P_atm = 101 kPa</code>)? Jawaban: <code>21 kPa</code>.</p>
<h4>Batas Cakupan</h4><p>Audit kesalahan Bab 1/E.</p>
<h4>Keterkaitan</h4><p>Kesalahan nomor satu di pabrik maupun ujian.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan <code>P_atm</code> ketika soal tidak menuliskan kata &#x27;absolut&#x27;.</p>
</details>
<details>
<summary><h3>B. Memakai <code>h_f(P)</code> Alih-Alih <code>h_f(T)</code> untuk Cair Terkompresi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur kesalahan raksasa <code>~1000 kJ/kg</code> akibat mengambil sifat cairan dari baris tekanan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur kesalahan raksasa <code>~1000 kJ/kg</code> akibat mengambil sifat cairan dari baris tekanan tinggi.</p>
<h4>Poin bahasan</h4><p>Sifat cairan terutama bergantung pada <strong>suhu <code>T</code></strong>, bukan tekanan <code>P</code>. Mengambil <code>h_f</code> pada <code>P = 10 MPa</code> mengambil entalpi air panas mendidih <code>311 °C</code> (<code>1408 kJ/kg</code>) padahal air sebenarnya dingin <code>40 °C</code> (<code>168 kJ/kg</code>)!</p>
<h4>Definisi &amp; notasi</h4><p><code>h(P, T) ≈ h_f(T) + v_f(T) [P − P_sat(T)]</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi <code>T &lt; T_sat(P)</code>. 2. Tutup kolom tekanan, buka Tabel Temperatur pada suhu <code>T</code>. 3. Tambahkan koreksi <code>v_f ΔP</code> bila perlu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada air <code>40 °C, 10 MPa</code>: nilai benar <code>~177,6 kJ/kg</code>, nilai keliru <code>h_f(10 MPa) = 1408 kJ/kg</code> (galat <strong><code>+1230 kJ/kg</code>!</strong>). Latihan: berapa suku koreksi <code>v_f (P − P_sat)</code> pada kasus ini? Jawaban: <code>~10,1 kJ/kg</code>.</p>
<h4>Batas Cakupan</h4><p>Audit kesalahan Bab 4/E.</p>
<h4>Keterkaitan</h4><p>Kesalahan paling fatal pada perhitungan pompa boiler.</p>
<h4>Kesalahan umum</h4><p>Membaca baris <code>P</code> karena kebiasaan membuka tabel tekanan untuk uap panas lanjut.</p>
</details>
<details>
<summary><h3>C. Menerapkan <code>Pv = RT</code> di Dekat Kubah Jenuh</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan deviasi <code>Z &lt; 1</code> ketika gas ideal dipaksakan pada uap air bertekanan tinggi atau refrigeran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan deviasi <code>Z &lt; 1</code> ketika gas ideal dipaksakan pada uap air bertekanan tinggi atau refrigeran.</p>
<h4>Poin bahasan</h4><p>Pada refrigeran <code>R-134a</code> di kondensor maupun uap air <code>10 MPa</code>, jarak antar-molekul sangat dekat sehingga <code>Z</code> jatuh ke <strong><code>0,80–0,92</code></strong>. Rumus gas ideal meleset tajam dan merusak prediksi ukuran tangki/turbin.</p>
<h4>Definisi &amp; notasi</h4><p>Periksa <code>P_R</code> dan <code>T_R</code>; wajib pakai tabel bila <code>P_R &gt; 0,1</code> dan <code>T_R &lt; 2</code> (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek posisi titik terhadap kubah jenuh. 2. Gunakan tabel uap / <code>CoolProp</code> untuk air dan refrigeran. 3. Simpan <code>Pv = RT</code> untuk udara, <code>N_2</code>, <code>O_2</code> bertekanan rendah.</p>
<h4>Contoh &amp; latihan</h4><p>Uap <code>R-134a</code> pada <code>1 MPa, 40 °C</code> memiliki <code>Z ≈ 0,80</code> (galat gas ideal <strong><code>+25%</code></strong>!). Latihan: apakah udara ruangan <code>101 kPa, 27 °C</code> aman memakai <code>Pv = RT</code>? Jawaban: sangat aman (<code>Z ≈ 1,000</code>).</p>
<h4>Batas Cakupan</h4><p>Audit kesalahan Bab 6/A–C.</p>
<h4>Keterkaitan</h4><p>Penegasan batas antara Buku 63 dan Buku 64.</p>
<h4>Kesalahan umum</h4><p>Menghitung volume tangki <code>R-134a</code> memakai <code>Pv = RT</code>.</p>
</details>
<details>
<summary><h3>D. Mengabaikan Batas <code>0 ≤ x ≤ 1</code> pada Kualitas Uap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mencegah kesalahan interpretasi saat rumus <code>x = (y − y_f)/y_fg</code> mengeluarkan angka di luar <code>[0, 1]</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kesalahan interpretasi saat rumus <code>x = (y − y_f)/y_fg</code> mengeluarkan angka di luar <code>[0, 1]</code>.</p>
<h4>Poin bahasan</h4><p>Apabila rumus memberi <code>x = 1,15</code>, artinya zat <strong>bukan campuran dua fase</strong> melainkan <strong>uap panas lanjut</strong> (<em>superheated</em>); bila <code>x = −0,08</code>, artinya <strong>cair terkompresi</strong> (<em>subcooled</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Kualitas <code>x</code> tidak terdefinisi di luar kubah jenuh (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek selalu apakah <code>y_f ≤ y ≤ y_g</code> <em>sebelum</em> memakai rumus <code>x</code>. 2. Bila melampaui batas, segera pindah ke tabel region yang tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>P = 200 kPa</code> (<code>h_g = 2706,3 kJ/kg</code>), bila diketahui <code>h = 2900 kJ/kg</code>, rumus memberi <code>x = 1,09</code> (tidak sah!). Pindah ke Tabel Superheated → <strong><code>T ≈ 215 °C</code></strong>. Latihan: apa wujud jika <code>h = 300 kJ/kg</code> pada <code>200 kPa</code> (<code>h_f = 504,7</code>)? Jawaban: cair terkompresi (<code>T ≈ 71,7 °C</code>).</p>
<h4>Batas Cakupan</h4><p>Audit kesalahan Bab 3/A–C.</p>
<h4>Keterkaitan</h4><p>Langkah penentu region paling praktis.</p>
<h4>Kesalahan umum</h4><p>Memasukkan angka <code>x = 1,09</code> ke rumus <code>s = s_f + x s_fg</code>.</p>
</details>
<details>
<summary><h3>E. Salah Konversi Satuan <code>°C</code> vs <code>K</code> dan <code>kPa</code> vs <code>MPa</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merangkum daftar singkat pemeriksaan satuan agar seluruh perhitungan bebas kesalahan orde <code>1000×</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum daftar singkat pemeriksaan satuan agar seluruh perhitungan bebas kesalahan orde <code>1000×</code>.</p>
<h4>Poin bahasan</h4><p>Aturan mutlak: selisih suhu (<code>ΔT</code>) boleh <code>°C</code> atau <code>K</code> (identik!), tetapi <strong>suhu tunggal</strong> pada rasio (<code>T_R</code>, <code>Pv=RT</code>, Clapeyron, <code>s_fg = h_fg/T</code>) <strong>wajib kelvin (<code>°C + 273,15</code>)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>1 MPa = 1000 kPa = 10 bar</code>; <code>1 kPa·m³ = 1 kJ</code> (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ubah seluruh tekanan ke <code>kPa</code> (atau <code>MPa</code> untuk <code>IAPWS97</code>). 2. Ubah seluruh suhu absolut ke <code>K</code>. 3. Pastikan <code>h</code> dan <code>u</code> dalam <code>kJ/kg</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Menghitung <code>T_R</code> air pada <code>100 °C</code> terhadap <code>T_cr = 374 °C</code>: rasio keliru <code>100/374 = 0,267</code>, sedangkan rasio benar <strong><code>373,15/647,1 = 0,577</code></strong> (meleset lebih dari <code>2×</code>!). Latihan: konversi <code>2,5 MPa</code> ke <code>bar</code> dan <code>kPa</code>. Jawaban: <code>25 bar</code> / <code>2500 kPa</code>.</p>
<h4>Batas Cakupan</h4><p>Pencegahan galat unit dasar.</p>
<h4>Keterkaitan</h4><p>Berlaku di seluruh seri Termodinamika.</p>
<h4>Kesalahan umum</h4><p>Memasukkan <code>T = 25 °C</code> langsung ke rumus <code>Z = Pv/(RT)</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Aplikasi Sifat Zat Murni dalam Rekayasa Sehari-Hari</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan seluruh konsep <code>P–v–T</code> dan kubah jenuh dengan empat fenomena dan alat rumah tangga/industri yang akrab.</p>
<details>
<summary><h3>A. Panci Presto (<em>Pressure Cooker</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan secara kuantitatif mengapa panci bertekanan mempercepat waktu memasak hingga <code>3×</code> lebih cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara kuantitatif mengapa panci bertekanan mempercepat waktu memasak hingga <code>3×</code> lebih cepat.</p>
<h4>Poin bahasan</h4><p>Dengan menahan tekanan uap pada <strong><code>~200 kPa abs</code></strong> (<code>~1 bar gauge</code>), titik didih air naik dari <code>100 °C</code> menjadi <strong><code>~120 °C</code></strong>. Kenaikan <code>20 °C</code> mempercepat reaksi pelunakan jaringan makanan secara eksponensial.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_abs = 101,3 + P_katup</code> → baca <code>T_sat</code> dari tabel air (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan beban katup pelepas tekanan (lazim <code>80–100 kPa gauge</code>). 2. Jumlahkan dengan <code>P_atm</code>. 3. Baca suhu didih <code>T_sat</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>P_gauge = 100 kPa</code> (<code>P_abs = 201,3 kPa</code>), air mendidih tepat di <strong><code>120,4 °C</code></strong>. Latihan: berapa suhu didih bila katup dirancang <code>50 kPa gauge</code>? Jawaban: <strong><code>~111,6 °C</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Aplikasi harian langsung dari kurva <code>P_sat(T)</code>.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 1/E dan Bab 2/C.</p>
<h4>Kesalahan umum</h4><p>Mengira panci presto memasak lebih cepat karena uapnya lebih &#x27;kering&#x27; bukan karena <code>T_sat</code> naik.</p>
</details>
<details>
<summary><h3>B. Kavitasi pada Pompa Air Akibat Tekanan Turun di Bawah <code>P_sat</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengaitkan tekanan jenuh air dengan fenomena terbentuk dan pecahnya gelembung uap di mata impeler pompa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaitkan tekanan jenuh air dengan fenomena terbentuk dan pecahnya gelembung uap di mata impeler pompa.</p>
<h4>Poin bahasan</h4><p>Saat tekanan lokal di sisi hisap pompa jatuh di bawah <strong><code>P_sat(T)</code></strong> air (misal <code>7,4 kPa</code> pada <code>40 °C</code>), air <strong>mendidih dingin</strong> membentuk gelembung uap (<strong>kavitasi</strong>). Saat gelembung pecah di area bertekanan tinggi, gelombang kejut menggerus logam impeler!</p>
<h4>Definisi &amp; notasi</h4><p>Syarat aman bebas kavitasi: <strong><code>NPSH_a &gt; NPSH_r</code></strong> (dengan <code>NPSH_a</code> memuat <code>(P_suction − P_sat)/(ρg)</code>) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>P_sat</code> pada suhu air <em>terpanas</em> yang mungkin terjadi. 2. Pastikan tekanan hisap absolut selalu jauh di atas <code>P_sat</code>. 3. Naikkan elevasi tangki pasok bila air sangat panas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada air <code>20 °C</code>, <code>P_sat</code> hanya <code>2,3 kPa</code>. Saat memompa air panas <code>80 °C</code>, <code>P_sat</code> melonjak <strong><code>20×</code></strong> menjadi <strong><code>47,4 kPa</code></strong>—sangat rentan kavitasi jika tangki tidak ditinggikan! Latihan: berapa <code>P_sat</code> air di <code>100 °C</code>? Jawaban: <code>101,3 kPa</code> (wajib ada tekanan lebih!).</p>
<h4>Batas Cakupan</h4><p>Penjelasan termodinamika fenomena kavitasi pompa.</p>
<h4>Keterkaitan</h4><p>Kaitan langsung ke rumpun Turbin, Pompa, dan Kompresor (Buku 73–76).</p>
<h4>Kesalahan umum</h4><p>Merancang pompa air panas <code>85 °C</code> dengan posisi hisap di bawah pompa seolah memompa air dingin.</p>
</details>
<details>
<summary><h3>C. Pengeringan Beku (<em>Freeze-Drying</em> / Liofilisasi)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memanfaatkan wilayah sublimasi di bawah titik tripel (<code>0,6117 kPa</code>) untuk mengawetkan makanan dan vaksin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan wilayah sublimasi di bawah titik tripel (<code>0,6117 kPa</code>) untuk mengawetkan makanan dan vaksin.</p>
<h4>Poin bahasan</h4><p>Dengan membekukan produk di bawah <code>0 °C</code> lalu memvakum ruang di bawah tekanan tripel (<code>~0,05–0,2 kPa</code>), es langsung <strong>menyublim menjadi uap air</strong> tanpa melewati fase cair sehingga struktur dan nutrisi tetap utuh.</p>
<h4>Definisi &amp; notasi</h4><p>Titik tripel air: <code>T_tr = 0,01 °C</code>, <code>P_tr = 0,6117 kPa</code> (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bekukan produk padat. 2. Tarik vakum kuat <code>&lt; 0,5 kPa</code>. 3. Berikan sedikit panas lembut untuk menyuplai entalpi sublimasi (<code>h_ig ≈ 2834 kJ/kg</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menyublimkan <code>1 kg</code> es dari makanan, dibutuhkan panas laten sublimasi sekitar <strong><code>2834 kJ</code></strong> (<code>h_if + h_fg = 334 + 2500</code>). Latihan: apa yang terjadi bila pompa vakum gagal sehingga tekanan naik ke <code>2 kPa</code>? Jawaban: es akan mencair (merusak tekstur produk!).</p>
<h4>Batas Cakupan</h4><p>Aplikasi nyata wilayah padat–uap diagram <code>P–T</code> Bab 2/C.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kegunaan praktis konsep titik tripel.</p>
<h4>Kesalahan umum</h4><p>Mengira pengeringan beku cukup dilakukan di dalam <em>freezer</em> biasa bertekanan atmosfer.</p>
</details>
<details>
<summary><h3>D. Kapasitas Uap dalam Tangki <em>Flash Steam</em> Industri</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung persentase uap kilat (<em>flash steam</em>) yang muncul saat kondensat panas diturunkan tekanannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persentase uap kilat (<em>flash steam</em>) yang muncul saat kondensat panas diturunkan tekanannya.</p>
<h4>Poin bahasan</h4><p>Ketika kondensat jenuh dari <em>heat exchanger</em> (<code>8 bar</code>, <code>h_f = 721 kJ/kg</code>) dilepas ke tangki tekanan atmosfer (<code>1 bar</code>, <code>h_f = 419</code>, <code>h_fg = 2257</code>), kelebihan entalpi seketika menguapkan sebagian cairan menjadi <strong>flash steam</strong> yang bisa dimanfaatkan ulang!</p>
<h4>Definisi &amp; notasi</h4><p><code>%Flash = (h_f,high − h_f,low) / h_fg,low × 100%</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>h_f</code> pada tekanan tinggi. 2. Baca <code>h_f</code> dan <code>h_fg</code> pada tekanan rendah tangki <em>flash</em>. 3. Hitung fraksi massa uap kilat yang terbentuk.</p>
<h4>Contoh &amp; latihan</h4><p>Kondensat <code>8 bar</code> → <code>1 bar</code>: <strong><code>%Flash = (721 − 419) / 2257 = 13,4%</code></strong>! Jika debit kondensat <code>1000 kg/jam</code>, tersedia <code>134 kg/jam</code> uap <code>1 bar</code> gratis untuk memanaskan air umpan! Latihan: berapa <code>%Flash</code> bila turun dari <code>8 bar</code> ke <code>2 bar</code> (<code>h_f = 505</code>, <code>h_fg = 2202</code>)? Jawaban: <code>9,8%</code>.</p>
<h4>Batas Cakupan</h4><p>Aplikasi industri langsung dari proses isentalpik Bab 5/C.</p>
<h4>Keterkaitan</h4><p>Sinergi audit energi pabrik (Buku 48).</p>
<h4>Kesalahan umum</h4><p>Membuang <em>flash steam</em> berharga ke udara terbuka alih-alih memanfaatkannya kembali.</p>
</details>
<details>
<summary><h3>E. Tangki LPG (<em>Liquid Petroleum Gas</em>) Propana</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa jarum manometer tabung LPG tidak turun meski gas hampir habis selama masih ada cairan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa jarum manometer tabung LPG tidak turun meski gas hampir habis selama masih ada cairan.</p>
<h4>Poin bahasan</h4><p>Di dalam tabung LPG, propana berada dalam <strong>keseimbangan dua fase jenuh</strong>. Selama masih tersisa cairan di dasar tabung, tekanan di dalamnya dikunci tepat pada <strong><code>P_sat(T_ruang)</code></strong> (<code>~8–10 bar</code> pada <code>25–30 °C</code>)—hanya bergantung suhu, bukan volume sisa!</p>
<h4>Definisi &amp; notasi</h4><p>Pada kondisi dua fase jenuh: <code>P = P_sat(T)</code> (independen terhadap kualitas <code>x</code>) (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Timbang massa total tabung untuk mengetahui sisa isi LPG (<code>m_sisa = m_tot − m_kosong</code>). 2. Jangan memakai pengukur tekanan untuk mengukur isi tabung dua fase.</p>
<h4>Contoh &amp; latihan</h4><p>Tabung LPG penuh (<code>90%</code> cair) dan hampir kosong (<code>5%</code> cair) pada suhu kamar <code>27 °C</code> memiliki tekanan <strong>persis sama</strong> (<code>P_sat</code>!). Tekanan baru anjlok ketika tetes cairan terakhir habis menguap. Latihan: mengapa tabung gas berembun dingin saat dipakai deras? Jawaban: penguapan menyerap kalor laten <code>h_fg</code> dari dinding tabung.</p>
<h4>Batas Cakupan</h4><p>Contoh paling populer dari Postulat Keadaan Bab 1/C.</p>
<h4>Keterkaitan</h4><p>Penutup aplikasi harian Buku 63.</p>
<h4>Kesalahan umum</h4><p>Membeli regulator bermeter tekanan lalu mengira tabung hampir habis hanya karena suhu malam turun dingin.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Kompetensi Akhir, dan Transisi ke Buku 64</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh peta sifat zat murni dan menyiapkan transisi mulus menuju <strong>Gas Ideal dan Proses Politropik (Buku 64)</strong>.</p>
<details>
<summary><h3>A. Peta Pengambilan Keputusan Penentuan Sifat Zat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyusun alur keputusan 4 langkah untuk menentukan model sifat paling tepat pada setiap masalah termodinamika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun alur keputusan 4 langkah untuk menentukan model sifat paling tepat pada setiap masalah termodinamika.</p>
<h4>Poin bahasan</h4><p>Langkah baku: (1) identifikasi zat &amp; cek <code>P_abs, T (K)</code>; (2) cek apakah dekat kubah jenuh (<code>P_R, T_R</code>); (3) pilih <strong>tabel/IF97/<code>CoolProp</code></strong> (zat berubah fase / <code>Z ≠ 1</code>) atau <strong><code>Pv = RT</code></strong> (gas jauh dari kubah); (4) terapkan hukum pertama + cek <code>s_gen ≥ 0</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan ini merangkum seluruh isi Bab 1–17 dalam satu diagram alur mental (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek region fase dulu sebelum memilih rumus. 2. Gunakan interpolasi atau <code>CoolProp</code> untuk presisi tinggi. 3. Jalankan audit satuan Bab 16/E.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk air pada <code>2 MPa, 300 °C</code> → <code>IAPWS97</code>; untuk udara pada <code>0,1 MPa, 300 K</code> → gas ideal (<code>Z ≈ 1</code>); untuk <code>R-134a</code> di kondensor → <code>CoolProp</code>. Latihan: model mana dipakai untuk oksigen di <code>100 kPa, 400 K</code>? Jawaban: gas ideal.</p>
<h4>Batas Cakupan</h4><p>Sintesis puncak Buku 63.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 1–17.</p>
<h4>Kesalahan umum</h4><p>Langsung memakai rumus favorit tanpa memeriksa posisi fase zat terlebih dahulu.</p>
</details>
<details>
<summary><h3>B. Rangkuman Lima Persamaan Emas Buku 63</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengumpulkan lima hubungan paling penting untuk dicatat di lembar referensi cepat insinyur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengumpulkan lima hubungan paling penting untuk dicatat di lembar referensi cepat insinyur.</p>
<h4>Poin bahasan</h4><p>Lima persamaan emas: (1) <code>y = y_f + x y_fg</code>; (2) <code>h ≈ h_f(T) + v_f(T)(P − P_sat)</code>; (3) <code>Z = Pv/(RT)</code>; (4) <code>(dP/dT)_sat = h_fg/(T v_fg)</code>; dan (5) <code>h = u + Pv</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Kelima persamaan berlaku konsisten dalam sistem SI (<code>kPa, m³, kJ, kg, K</code>) (Moran et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan menguasai arti fisis dan batas berlaku tiap persamaan. 2. Uji dengan minimal 1 contoh berangka tiap persamaan.</p>
<h4>Contoh &amp; latihan</h4><p>Dari kelima persamaan itu saja, seorang insinyur mampu menghitung tangki uap, daya turbin, pompa boiler, kalor laten zat baru, hingga penyimpanan CNG. Latihan: persamaan mana yang khusus dipakai di dalam kubah jenuh? Jawaban: <code>y = y_f + x y_fg</code> dan Clapeyron.</p>
<h4>Batas Cakupan</h4><p>Lembar ringkasan kompetensi inti.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar kuat untuk Buku 64.</p>
<h4>Kesalahan umum</h4><p>Menghafal persamaan tanpa menghafal syarat berlakunya.</p>
</details>
<details>
<summary><h3>C. Batas Cakupan Buku 63 terhadap Buku 64 dan Buku Lanjutan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menegaskan batas bahasan buku ini agar tidak tumpang tindih dengan buku gas ideal maupun termokimia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegaskan batas bahasan buku ini agar tidak tumpang tindih dengan buku gas ideal maupun termokimia.</p>
<h4>Poin bahasan</h4><p>Buku 63 <strong>tidak</strong> membahas proses politropik gas ideal (<code>Pv^n = C</code>), kapasitas panas <code>c_v/c_p</code> monoatomik–diatomik, maupun campuran gas ideal (<strong>milik Buku 64</strong>). Buku ini juga tidak membahas fluida kriogenik khusus atau reaksi pembakaran (<strong>Buku 69–71</strong>).</p>
<h4>Definisi &amp; notasi</h4><p>Peta seri Termodinamika Teknik: <strong>Buku 63 (Zat Murni &amp; P-v-T)</strong> → <strong>Buku 64 (Gas Ideal &amp; Politropik)</strong> → Hukum I/II &amp; Siklus Daya/Refrigerasi (Borgnakke &amp; Sonntag, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Beralih ke Buku 64 ketika memodelkan udara mesin otto/diesel atau kompresor gas ideal. 2. Kembali ke Buku 63 setiap kali bekerja dengan uap air atau refrigeran.</p>
<h4>Contoh &amp; latihan</h4><p>Saat menganalisis <em>turbocharger</em> udara (<code>Z ≈ 1</code>), gunakan Buku 64; saat menganalisis turbin uap PLTU (<code>Z</code> turun tajam), wajib kembali ke Buku 63. Latihan: buku mana yang membahas campuran gas ideal fraksi massa/mol? Jawaban: <strong>Buku 64</strong>.</p>
<h4>Batas Cakupan</h4><p>Navigasi resmi kelompok <em>Termodinamika Teknik</em>.</p>
<h4>Keterkaitan</h4><p>Transisi langsung ke Buku 64.</p>
<h4>Kesalahan umum</h4><p>Mencampur asumsi <code>c_p = konstan</code> gas ideal untuk daerah uap basah.</p>
</details>
<details>
<summary><h3>D. Jembatan Konseptual Menuju Gas Ideal (Buku 64)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bagaimana seluruh teori umum zat murni Buku 63 menyederhana drastis di wilayah <code>Z → 1</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bagaimana seluruh teori umum zat murni Buku 63 menyederhana drastis di wilayah <code>Z → 1</code>.</p>
<h4>Poin bahasan</h4><p>Begitu <code>Z → 1</code> (<code>P_R ≪ 1</code> atau <code>T_R &gt; 2</code>), suku koreksi relasi Maxwell menjadi nol: <strong><code>du = c_v(T) dT</code></strong>, <strong><code>dh = c_p(T) dT</code></strong>, <strong><code>c_p − c_v = R</code></strong>, dan <strong><code>Pv = RT</code></strong>. Tidak lagi butuh tabel dua dimensi <code>(P, T)</code>!</p>
<h4>Definisi &amp; notasi</h4><p>Kesederhanaan inilah yang memungkinkan persamaan analitik proses politropik <code>P v^n = konstan</code> di Buku 64 (Cengel et al., 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buktikan setiap kali <code>Z ≈ 1</code>, perubahan energi tidak lagi bergantung pada tekanan. 2. Lanjut pelajari <code>k = c_p / c_v</code> di Buku 64.</p>
<h4>Contoh &amp; latihan</h4><p>Pada gas ideal, entalpi udara <code>300 K</code> di <code>1 bar</code> dan <code>10 bar</code> bernilai <strong>sama persis</strong> (<code>~300,2 kJ/kg</code>). Latihan: apakah sifat <code>s</code> gas ideal juga bebas dari tekanan? Jawaban: <strong>tidak!</strong> <code>Δs = ∫ c_p dT/T − R ln(P_2/P_1)</code> tetap bergantung pada tekanan.</p>
<h4>Batas Cakupan</h4><p>Penghubung matematis mulus ke Buku 64.</p>
<h4>Keterkaitan</h4><p>Meneruskan hasil Maxwell Bab 8/C–D.</p>
<h4>Kesalahan umum</h4><p>Mengira entropi gas ideal hanya bergantung pada <code>T</code> seperti halnya <code>u</code> dan <code>h</code>.</p>
</details>
<details>
<summary><h3>E. Proyek Mini Akhir: Analisis Siklus Rankine Sederhana</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengajak pembaca menggabungkan empat proses zat murni (pompa, boiler, turbin, kondensor) menggunakan <code>iapws</code>/<code>CoolProp</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengajak pembaca menggabungkan empat proses zat murni (pompa, boiler, turbin, kondensor) menggunakan <code>iapws</code>/<code>CoolProp</code>.</p>
<h4>Poin bahasan</h4><p>Bangun skrip Python singkat untuk siklus Rankine sederhana: <code>P_boiler = 8 MPa</code>, <code>T_turb_in = 500 °C</code>, <code>P_cond = 10 kPa</code> (<code>η_t = 0,85</code>, <code>η_p = 0,80</code>). Hitung <code>w_p</code>, <code>q_in</code>, <code>w_t</code>, <code>x_out</code>, <code>η_termal</code>, dan plot diagram <code>T–s</code>-nya.</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi seluruh 4 titik menggunakan <code>assert h - (u + P*v) &lt; 1e-2</code> dan cek <code>x_out ≥ 0,88</code> (IAPWS, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung titik <code>1</code> (cair jenuh <code>10 kPa</code>) → <code>2</code> (pompa) → <code>3</code> (boiler) → <code>4</code> (turbin). 2. Hitung <code>η_th = (w_t − w_p) / q_in</code>. 3. Gambar kubah jenuh <code>T–s</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sebagai angka cek: untuk siklus ideal (<code>η_t = η_p = 100%</code>), diperoleh <code>w_t ≈ 1250 kJ/kg</code>, <code>w_p ≈ 8 kJ/kg</code>, <code>q_in ≈ 3196 kJ/kg</code>, dan efisiensi termal <strong><code>η_th ≈ 38,9%</code></strong>. Latihan: bagaimana efisiensi berubah bila <code>P_cond</code> diturunkan ke <code>5 kPa</code>? Jawaban: naik mendekati <code>~41%</code>.</p>
<h4>Batas Cakupan</h4><p>Evaluasi akhir terpadu Buku 63.</p>
<h4>Keterkaitan</h4><p>Menutup tuntas Blueprint Buku 63.</p>
<h4>Kesalahan umum</h4><p>Melupakan kerja pompa atau menganggap <code>h_2 = h_1</code> saat mengaudit efisiensi siklus.</p>
</details>
</details>
