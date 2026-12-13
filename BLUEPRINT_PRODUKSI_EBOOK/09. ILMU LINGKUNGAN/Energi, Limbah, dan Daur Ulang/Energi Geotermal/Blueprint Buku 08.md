<h1>Sistem Geotermal: Dry Steam, Flash, dan Binary Cycle</h1>
<h2>Daftar Bab Buku 08</h2>
<p><strong>Batas Cakupan:</strong> Termodinamika konversi energi geotermal, sistem <em>dry steam</em>, <em>single-flash</em>, <em>double-flash</em>, <em>triple-flash</em>, siklus biner (ORC dan Kalina), fluida kerja, sistem hibrida, pemanfaatan langsung (diagram Lindal dan GHP), pengendalian kerak serta korosi, dan studi kasus PLTP Indonesia. TIDAK membahas potensi umum (Buku 07), eksplorasi (Buku 09), konstruksi turbin-generator serta kelistrikan PLN/IPP (Buku 10), maupun regulasi UU 21/2014 dan AMDAL (Buku 11).</p>
<details>
<summary><h2>Bab 1: Kerangka Termodinamika Sistem Konversi Energi Geotermal</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada landasan termodinamika fluida geotermal, peta efisiensi energi dan eksergi, serta klasifikasi sistem konversi berdasarkan suhu dan entalpi reservoir, tanpa mengulas metode eksplorasi geologi maupun detail desain mekanikal turbin.</p>
<details>
<summary><h3>A. Hukum Pertama dan Kedua Termodinamika pada Fluida Geotermal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerapan neraca energi massa terbuka dan produksi entropi pada aliran fluida panas bumi dari kepala sumur hingga penolakan panas ke lingkungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun neraca energi dan laju produksi entropi untuk sistem aliran tunak fluida geotermal guna menentukan batas kerja teoretis maksimum.</p>
<h4>Poin bahasan</h4>
<p>Penerapan Hukum Pertama untuk volume atur aliran tunak (energi kinetik dan potensial diabaikan atas perubahan entalpi); Hukum Kedua dan ketidaksamaan Clausius pada ekspansi turbin nyata.</p>
<h4>Definisi &amp; notasi</h4>
<p>ṁ = laju alir massa fluida geotermal (kg/s); h = entalpi spesifik (kJ/kg).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tuliskan persamaan energi aliran tunak per satuan massa: q − w = Δh = h_keluar − h_masuk. 2) Untuk proses adiabatik pada turbin (q = 0), hitung kerja spesifik aktual: w_t = h₁ − h₂. 3) Hitung laju pembangkitan entropi dari neraca entropi: σ̇ = ṁ(s₂ − s₁) − Σ(Q̇_k / T_k) ≥ 0. 4) Tentukan kerja reversibel maksimum atas lingkungan T₀: w_rev = (h₁ − h₀) − T₀(s₁ − s₀).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uap geotermal masuk turbin pada h₁ = 2.790 kJ/kg dan s₁ = 6,42 kJ/kg·K, keluar ke kondensor pada h₂ = 2.250 kJ/kg dan s₂ = 6,75 kJ/kg·K dengan laju massa ṁ = 40 kg/s pada T₀ = 298,15 K (h₀ = 104,9 kJ/kg, s₀ = 0,367 kJ/kg·K). Latihan: hitung kerja reversibel maksimum w_rev dari keadaan masuk yang sama dan bandingkan dengan w_t.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada aliran tunak satu dimensi dengan fluida air murni atau uap bersih; efek campuran gas tak terkondensasi dibahas pada Bab 3 dan analisis komponen rinci dibahas pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi pembacaan diagram T-s dan h-s pada Subbab 1.B serta evaluasi efisiensi pemanfaatan pada Subbab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan efisiensi siklus geotermal dengan efisiensi Carnot suhu tunggal padahal sumber panas bumi mengalami penurunan suhu kontinu selama pelepasan kalor.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 4 & Lampiran A; Y. A. Çengel & M. A. Boles, Thermodynamics, Ed. 9, McGraw-Hill (2019), Bab 5 & 7.</p>
</details>
<details>
<summary><h3>B. Diagram T-s dan h-s Air-Uap serta Kualitas Uap</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara membaca kurva saturasi air-uap pada diagram temperatur-entropi dan entalpi-entropi untuk melacak proses throttling dan ekspansi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan fase fluida, fraksi kekeringan uap, serta keadaan keluar ekspansi isentropik dan aktual memakai tabel uap serta diagram T-s dan h-s.</p>
<h4>Poin bahasan</h4>
<p>Batas cairan jenuh (x = 0) dan uap jenuh (x = 1) hingga titik kritis air (373,95 °C, 22,06 MPa); garis isobar, isotermal, dan entalpi konstan di kubah basah.</p>
<h4>Definisi &amp; notasi</h4>
<p>x = kualitas uap atau fraksi massa uap dalam campuran dua fasa (tanpa dimensi, 0 ≤ x ≤ 1); h_f, s_f = entalpi dan entropi cairan jenuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan tekanan atau suhu saturasi fluida. 2) Hitung kualitas uap dari entalpi campuran: x = (h − h_f) / h_fg.</p>
<h4>Contoh &amp; latihan</h4>
<p>Fluida dua fasa berada pada tekanan 0,5 MPa (T_sat = 151,86 °C; h_f = 640,2 kJ/kg; h_fg = 2.108,5 kJ/kg; s_f = 1,8607 kJ/kg·K; s_fg = 4,9606 kJ/kg·K) dengan entalpi terukur h = 1.272,75 kJ/kg. Latihan: jika campuran itu mengalami ekspansi isentropik ke tekanan 0.</p>
<h4>Batas Cakupan</h4>
<p>Penggunaan properti air murni IAPWS-95 tanpa koreksi garam terlarut; koreksi brine hipersalin dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep entalpi dari Subbab 1.A dan menjadi alat hitung utama untuk kualitas uap separator di Bab 2 serta Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan persamaan gas ideal untuk uap jenuh di dekat kubah basah yang menyebabkan galat entalpi dan volume spesifik sangat besar.</p>
<p><strong>Sumber:</strong> M. J. Moran et al., Fundamentals of Engineering Thermodynamics, Ed. 9, Wiley (2018), Bab 3; IAPWS Industrial Formulation 1997 for the Thermodynamic Properties of Water and Steam (IAPWS-IF97).</p>
</details>
<details>
<summary><h3>C. Konsep Eksergi dan Kerja Tersedia Maksimum Fluida Geotermal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa ukuran mutu energi termal geotermal melalui eksergi aliran spesifik untuk membedakan potensi pembangkitan listrik antara fluida suhu rendah dan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung eksergi spesifik dan laju aliran eksergi fluida geotermal pada kondisi kepala sumur sebagai tolok ukur potensi konversi listrik.</p>
<h4>Poin bahasan</h4>
<p>Pengertian eksergi fisik aliran tunak atas keadaan mati (dead state) T₀ dan P₀; perbedaan energi termal total dengan fraksi energi yang dapat dikonversi menjadi kerja.</p>
<h4>Definisi &amp; notasi</h4>
<p>e = eksergi aliran spesifik (kJ/kg); Ė = ṁ · e = laju eksergi (kW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan kondisi keadaan mati lingkungan, lazimnya T₀ = 298,15 K dan P₀ = 101,325 kPa (h₀ = 104,9 kJ/kg, s₀ = 0,367 kJ/kg·K). 2) Hitung eksergi spesifik aliran: e = (h − h₀) − T₀(s − s₀). 3) Hitung laju eksergi total masuk sistem konversi: Ė_masuk = ṁ · e.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cairan jenuh dari sumur geotermal bersuhu 240 °C (h = 1.037,3 kJ/kg; s = 2,7015 kJ/kg·K) mengalir dengan laju ṁ = 60 kg/s. Latihan: hitung penurunan eksergi spesifik bila suhu fluida hanya 150 °C (h_f = 632.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memperhitungkan eksergi fisik tanpa eksergi kimiawi gas terlarut atau reaksi mineral; analisis eksergi per komponen disajikan di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Hukum Kedua pada Subbab 1.A dengan definisi efisiensi pemanfaatan pada Subbab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih T₀ yang tidak konsisten antara kondisi penolakan panas kondensor dan perhitungan keadaan mati hingga menghasilkan efisiensi eksergi di atas 100%.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 4; Ibrahim Dincer & Marc A. Rosen, Exergy: Energy, Environment and Sustainable Development, Edisi ke-3, Elsevier (2021), Bab 2.</p>
</details>
<details>
<summary><h3>D. Efisiensi Termal vs Efisiensi Pemanfaatan Eksergi (η_u)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan mendasar antara efisiensi termal Hukum Pertama dan efisiensi pemanfaatan Hukum Kedua sebagai metrik pembanding antar jenis PLTP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung dan membandingkan efisiensi termal serta efisiensi pemanfaatan eksergi dari sistem pembangkit geotermal suhu berbeda secara adil.</p>
<h4>Poin bahasan</h4>
<p>Definisi efisiensi termal bruto dan bersih pada PLTP; mengapa efisiensi termal PLTP (10–20%) tampak lebih rendah dibanding PLTU batu bara (35–42%) namun tetap layak termodinamis.</p>
<h4>Definisi &amp; notasi</h4>
<p>η_th = efisiensi termal (tanpa dimensi atau %); η_u = efisiensi pemanfaatan atau Hukum Kedua (%).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung daya bersih: Ẇ_net = Ẇ_turbin − Σ Ẇ_pompa − Ẇ_kipas. 2) Hitung efisiensi termal: η_th = Ẇ_net / [ṁ_geo · (h_masuk − h_injeksi)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah PLTP menerima laju eksergi kepala sumur Ė_geo = 14.182,2 kW (dari contoh Subbab 1.C) dan melepas panas dari ṁ = 60 kg/s brine dengan penurunan entalpi (h_masuk − h_injeksi) = 1.037,3 − 503,7 = 533,6 kJ/kg, hingga Q̇_masuk = 60 × 533,6 = 32.016 kW. Latihan: hitung ulang η_u jika beban parasitik menara pendingin naik 450 kW.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi terbatas pada batas sistem pembangkit permukaan (wellhead-to-busbar); tidak mencakup rugi panas dalam sumur bor maupun rugi transmisi jaringan listrik.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan metrik kinerja yang akan dipakai guna membandingkan siklus dry steam (Bab 3), flash (Bab 4–5), dan binary (Bab 7–9).</p>
<h4>Kesalahan umum</h4>
<p>Memakai efisiensi termal guna membandingkan kelayakan dua sumber geotermal bersuhu 130 °C dan 280 °C tanpa memperhitungkan batas Carnot atau eksergi.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 4; Mehmet Kanoglu, Yunus A. Çengel, & John M. Cimbala, Fundamentals and Applications of Renewable Energy, McGraw-Hill (2020), Bab 6.</p>
</details>
<details>
<summary><h3>E. Peta Pemilihan Teknologi Konversi Berdasarkan Suhu dan Entalpi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa klasifikasi sistem konversi energi geotermal dari pemanfaatan langsung hingga siklus flash bertingkat berdasarkan kondisi termodinamika fluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan jenis teknologi konversi yang paling sesuai untuk suatu sumber daya geotermal berdasarkan suhu, entalpi, dan dominasi fasa fluida.</p>
<h4>Poin bahasan</h4>
<p>Rentang suhu aplikasi: pemanfaatan langsung (&lt;150 °C), siklus biner ORC/Kalina (90–180 °C), single-flash (180–260 °C), double/triple-flash (&gt;230 °C), dan dry steam pada reservoir dominasi uap (~240 °C jenuh/superheated); peran kandungan gas NCG dan potensi kerak silika dalam memodifikasi pilihan awal.</p>
<h4>Definisi &amp; notasi</h4>
<p>h_res = entalpi fluida reservoir (kJ/kg); T_res = suhu reservoir (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi suhu T_res dan entalpi h_res fluida produksi. 2) Periksa fasa dominan: jika x ≈ 1 pada kepala sumur, pilih dry steam; jika dominasi cair dan T_res &lt; 180 °C, pilih binary cycle. 3) Untuk T_res ≥ 180 °C dominasi cair, evaluasi single-flash vs double-flash dengan memperhitungkan batas saturasi silika dan fraksi NCG (&gt;3–5% berat sering mengarahkan ke binary atau back-pressure).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua lapangan geotermal memiliki data: Lapangan X bersuhu 155 °C (dominasi cair, h = 654 kJ/kg, NCG rendah), sementara Lapangan Y bersuhu 265 °C (dominasi cair, h = 1.160 kJ/kg, silika moderat). Latihan: tentukan pilihan awal untuk Lapangan Z yang memproduksi uap jenuh kering pada 235 °C dengan NCG 1.</p>
<h4>Batas Cakupan</h4>
<p>Pemetaan ini merupakan penyaringan termodinamika awal; studi kelayakan finansial dan aspek regulasi di luar cakupan di buku ini (lihat Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menjadi peta jalan yang menghubungkan prinsip dasar Bab 1 ke pembahasan aliran dua fasa di Bab 2 serta tiap sistem spesifik pada Bab 3 hingga Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan siklus single-flash pada reservoir suhu 140 °C yang berujung pada fraksi uap sangat kecil dan biaya per MWe tidak ekonomis.</p>
<p><strong>Sumber:</strong> H. K. Gupta & S. Roy, Geothermal Energy, Elsevier (2007), Bab 6; R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 1 & 5–8.</p>
</details>
<details>
<summary><h3>F. Metrik Pembanding Kinerja Antar Sistem Konversi Geotermal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa metrik standar industri guna membandingkan kinerja pembangkit dry steam, flash, dan binary.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung serta membandingkan Specific Steam Consumption (SSC), Specific Geofluid Consumption (SGC), dan faktor kapasitas PLTP.</p>
<h4>Poin bahasan</h4>
<p>Definisi SSC (kg uap/kWh), SGC (kg geofluida/kWh), dan faktor kapasitas (CF); rentang wajar tiap siklus (dry steam ~6,8–7,5.</p>
<h4>Definisi &amp; notasi</h4>
<p>SSC = massa uap per kWh bersih; SGC = massa fluida sumur per kWh bersih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) SSC = (3.600 × ṁ_uap) / Ẇ_net. 2) SGC = (3.600 × ṁ_total) / Ẇ_net. 3) Pada sistem flash: SGC = SSC / x_sep.</p>
<h4>Contoh &amp; latihan</h4>
<p>PLTP single-flash Ẇ_net = 30.000 kW memakai ṁ_uap = 62 kg/s dari ṁ_total = 248 kg/s (x_sep = 0,25). SSC = (3.600 × 62) / 30.000 = 7,44 kg/kWh; SGC = 7,44 / 0,25 = 29,76 kg/kWh. Latihan: hitung energi tahunan (GWh) bila CF = 92%.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kinerja konversi energi; biaya per MWh dibahas pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dan menjadi metrik seragam bagi Bab 3–11 serta studi kasus Bab 16–17.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan SGC biner 130 °C langsung dengan SSC dry steam tanpa koreksi entalpi sumber.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 4 & 11; IEA Geothermal, Technology Overview (2023).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Dinamika Aliran Dua Fasa dari Kepala Sumur ke Pemisah</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan di sistem pengumpulan fluida permukaan (gathering system) dari kepala sumur hingga unit pemisah uap-brine, tidak mencakup aliran dalam sumur bor maupun teknik pemboran.</p>
<details>
<summary><h3>A. Karakteristik Aliran Dua Fasa dalam Pipa Alir Permukaan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pola aliran campuran uap dan air bertekanan di pipa pengumpul serta faktor yang memicu getaran dan erosi mekanis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi rezim aliran dua fasa pada pipa pengumpul geotermal dan menghitung kecepatan superfisial tiap fasa.</p>
<h4>Poin bahasan</h4>
<p>Pola aliran horizontal dan miring: stratified, wavy, slug, plug, dan annular flow; bahaya slug flow atas integritas mekanis pipa dan fluktuasi beban separator.</p>
<h4>Definisi &amp; notasi</h4>
<p>j_f = kecepatan superfisial cairan (m/s); j_g = kecepatan superfisial uap (m/s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung luas penampang pipa: A = π · D² / 4. 2) Hitung kecepatan superfisial uap: j_g = (ṁ · x) / (ρ_g · A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pipa pengumpul berdiameter dalam D = 0,40 m (A = 0,1257 m²) mengalirkan campuran dua fasa dengan ṁ = 75 kg/s, kualitas x = 0,25, ρ_g = 3,65 kg/m³, dan ρ_f = 898 kg/m³. Kecepatan superfisial uap j_g = (75 × 0,25) / (3,65 × 0,1257) = 18,75 / 0,4588 = 40,87 m/s. Latihan: hitung diameter pipa baru jika j_g ingin diturunkan menjadi sekitar 28 m/s.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada pipa permukaan tunak satu dimensi; transien palu air (water hammer) saat penutupan katup mendadak di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat bagi perhitungan kehilangan tekanan pipa dua fasa pada Subbab 2.B.</p>
<h4>Kesalahan umum</h4>
<p>Mendesain pipa berdasarkan kecepatan rata-rata homogen saja tanpa memeriksa batas transisi slug flow pada kondisi beban parsial.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.2); M. A. Grant & P. F. Bixley, Geothermal Reservoir Engineering, Ed. 2, Academic Press (2011), Bab 7.</p>
</details>
<details>
<summary><h3>B. Penurunan Tekanan Pipa dan Koreksi Kualitas Uap</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perhitungan rugi tekanan akibat gesekan serta perubahan elevasi pada jalur pipa dua fasa antara sumur dan separator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memperkirakan penurunan tekanan total pada pipa alir dua fasa memakai korelasi pengali dua fasa dan mengevaluasi perubahan fraksi uap.</p>
<h4>Poin bahasan</h4>
<p>Komponen penurunan tekanan: gesekan (friction), gravitasi/elevasi (elevation), dan percepatan (acceleration); pendekatan model homogen vs model aliran terpisah (Lockhart-Martinelli / Friedel).</p>
<h4>Definisi &amp; notasi</h4>
<p>ΔP_total = penurunan tekanan total (kPa); φ_f² = pengali gesekan dua fasa Lockhart-Martinelli.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung gradien gesekan seolah cairan mengalir sendiri: (dP/dL)_f = f_f · [ṁ(1 − x)]² / (2 · D · ρ_f · A²). 2) Tentukan parameter Lockhart-Martinelli X_tt dan pengali φ_f². 3) Hitung gradien gesekan dua fasa: (dP/dL)_tp = φ_f² · (dP/dL)_f. 4) Jumlahkan dengan komponen elevasi ρ_tp · g · Δz dan evaluasi perubahan kualitas uap pada tekanan keluar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu pipa horizontal sepanjang L = 600 m memiliki gradien gesekan fasa cair murni (dP/dL)_f = 0,045 kPa/m. Latihan: hitung perubahan ΔP_f jika diameter pipa diperbesar hingga (dP/dL)_f turun menjadi 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi CFD tiga dimensi pada belokan pipa (elbow) maupun analisis tegangan termal ekspansi pipa (expansion loop).</p>
<h4>Keterkaitan</h4>
<p>Menentukan tekanan masuk aktual sebelum proses optimasi tekanan kepala sumur di Subbab 2.C dan pemisahan di Subbab 2.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan komponen elevasi pada medan vulkanik pegunungan di Indonesia yang sering memiliki beda tinggi puluhan meter antara pad sumur dan gedung turbin.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.2); Graham B. Wallis, One-Dimensional Two-Phase Flow, McGraw-Hill (1969), Bab 2 & 3.</p>
</details>
<details>
<summary><h3>C. Kurva Kemampuan Sumur dan Pemilihan Tekanan Kepala Sumur</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hubungan antara tekanan kepala sumur dan laju alir massa total guna menentukan titik operasi optimum sistem pengumpulan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca kurva deliverabilitas sumur (wellhead deliverability curve) dan menentukan titik kerja tekanan kepala sumur yang memaksimalkan laju alir uap.</p>
<h4>Poin bahasan</h4>
<p>Bentuk khas kurva laju alir massa vs tekanan kepala sumur (WHP); fenomena penurunan laju alir saat WHP dinaikkan mendekati tekanan penutupan maksimum (MDP).</p>
<h4>Definisi &amp; notasi</h4>
<p>WHP = Wellhead Pressure atau tekanan kepala sumur (bar abs atau MPa); MDP = Maximum Discharging Pressure (bar abs).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Plot atau nyatakan kurva empiris sumur ṁ_total(WHP). 2) Untuk setiap kandidat WHP, tentukan kualitas uap x pada kondisi pemisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sumur memiliki data uji produksi: pada WHP = 6 bar abs, ṁ_total = 82 kg/s dengan kualitas pemisah x = 0,24; pada WHP = 9 bar abs, ṁ_total = 68 kg/s dengan x = 0,21; pada WHP = 12 bar abs, ṁ_total = 45 kg/s dengan x = 0,18. Latihan: bandingkan daya potensial jika entalpi spesifik uap pada 6 bar dan 9 bar tiap 2.756 kJ/kg dan 2.774 kJ/kg.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan aliran multifasa dalam lubang sumur (wellbore simulator); data deliverabilitas diperlakukan sebagai masukan terukur.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kinerja sumur dengan proses pencekikan katup (Subbab 2.D) dan perancangan separator (Subbab 2.E).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan tekanan kepala sumur antara sumur bertekanan tinggi dan sumur bertekanan rendah tanpa katup pencekik hingga memicu aliran balik (backflow) di pipa header.</p>
<p><strong>Sumber:</strong> M. A. Grant & P. F. Bixley, Geothermal Reservoir Engineering, Ed. 2, Academic Press (2011), Bab 7; R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 7 (§7.5).</p>
</details>
<details>
<summary><h3>D. Proses Pencekikan (Throttling) Isentalpik pada Katup Kontrol</h3></summary>
<p><strong>Catatan:</strong> Memeriksa termodinamika penurunan tekanan melalui katup pencekik atau pelat orifis tanpa pertukaran kerja dan kalor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung keadaan termodinamika fluida geotermal setelah melewati katup pencekik isentalpik dan menentukan fraksi uap yang terbentuk.</p>
<h4>Poin bahasan</h4>
<p>Asumsi proses isentalpik (h_masuk = h_keluar) pada katup pencekik; mekanisme penguapan spontan (flashing) ketika cairan bertekanan melintasi katup.</p>
<h4>Definisi &amp; notasi</h4>
<p>h₁ = entalpi fluida sebelum katup (kJ/kg); h₂ = entalpi fluida setelah katup (kJ/kg), dengan h₂ = h₁.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan h₂ = h₁. 2) Pada tekanan hilir P₂, baca nilai h_f2 dan h_g2 (serta s_f2, s_g2) dari tabel uap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cairan jenuh bertekanan P₁ = 2,5 MPa (T_sat = 223,99 °C; h₁ = h_f1 = 962,1 kJ/kg; s₁ = 2,5547 kJ/kg·K) dicekik hingga P₂ = 0,6 MPa (T_sat = 158,85 °C; h_f2 = 670,6 kJ/kg; h_fg2 = 2.086,3 kJ/kg; s_f2 = 1,9312 kJ/kg·K; s_fg2 = 4,8288 kJ/kg·K). Latihan: hitung x₂ jika tekanan hilir diturunkan lagi ke 0.</p>
<h4>Batas Cakupan</h4>
<p>Mengabaikan perpindahan panas dari badan katup ke udara sekitar dan efek Joule-Thomson untuk uap sangat superheated.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan proses inti yang menjadi dasar operasi separator di Subbab 2.E dan seluruh siklus flash di Bab 4 serta Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap suhu fluida konstan selama throttling atau mengira proses flashing mengikuti entropi konstan (isentropik) alih-alih entalpi konstan.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.4); Y. A. Çengel & M. A. Boles, Thermodynamics, Ed. 9, McGraw-Hill (2019), Bab 5.</p>
</details>
<details>
<summary><h3>E. Prinsip Kerja Cyclone Separator dan Scrubber Uap</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme pemisahan sentrifugal antara uap dan brine di separator serta pemurnian tetesan cairan di steam scrubber.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan prinsip pemisahan siklon dua fasa dan menghitung kebutuhan laju alir serta kualitas keluaran separator dan scrubber.</p>
<h4>Poin bahasan</h4>
<p>Geometri cyclone separator (masukan tangensial, pusaran sentrifugal, pipa keluaran uap atas, saluran brine bawah); efisiensi pemisahan fasa (&gt;99,9% bebas air).</p>
<h4>Definisi &amp; notasi</h4>
<p>η_sep = efisiensi pemisahan tetesan cair; ṁ_uap = x · ṁ_total = laju alir uap keluar atas (kg/s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan neraca massa total: ṁ_total = ṁ_uap + ṁ_brine. 2) Terapkan pemisahan ideal pada tekanan separator P_sep: ṁ_uap = x_sep · ṁ_total dan ṁ_brine = (1 − x_sep) · ṁ_total. 3) Periksa kecepatan masuk tangensial agar berada di rentang desain siklon (25–45 m/s) guna menghindari re-entrainment tetesan air.</p>
<h4>Contoh &amp; latihan</h4>
<p>Separator menerima ṁ_total = 120 kg/s campuran dua fasa dengan kualitas x_sep = 0,22 pada P_sep = 0,6 MPa. Latihan: hitung ulang ṁ_uap jika x_sep meningkat menjadi 0.</p>
<h4>Batas Cakupan</h4>
<p>Dimensi mekanis tebal dinding bejana tekan ASME dan desain penyangga struktural di luar cakupan; hanya berfokus pada proses pemisahan termodinamika dan alir.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan gathering system Bab 2 dan mengantarkan aliran uap murni ke turbin dry steam (Bab 3) serta turbin flash (Bab 4–5).</p>
<h4>Kesalahan umum</h4>
<p>Mengoperasikan separator melebihi batas kecepatan tangensial desain hingga tetesan brine terangkat kembali ke pipa uap dan merusak sudu turbin.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.2 & §5.3); Paul Kruger & Carel Otte, Geothermal Energy: Resources, Production, Stimulation, Stanford University Press (1973), Bab 7.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Sistem Dry Steam pada Reservoir Dominasi Uap</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan di siklus konversi langsung uap kering (dry steam), mekanika ekspansi turbin uap basah, dan penanganan gas NCG dalam kondensor, tanpa mengulas konstruksi mekanikal rotor turbin secara rinci (Buku 10).</p>
<details>
<summary><h3>A. Karakteristik Fluida Reservoir Dominasi Uap</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sifat termodinamika fluida dari reservoir vapor-dominated yang sangat langka namun paling efisien secara konversi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan kondisi uap jenuh kering dan superheated ringan pada reservoir dominasi uap serta mengimplikasikannya di siklus pembangkit.</p>
<h4>Poin bahasan</h4>
<p>Kelangkaan reservoir dominasi uap secara global (Larderello Italia, The Geysers AS, Kamojang dan Darajat Indonesia); profil tekanan dan suhu khas ~235–245 °C dengan entalpi ~2.780–2.810 kJ/kg.</p>
<h4>Definisi &amp; notasi</h4>
<p>T_sh = derajat superheat = T_uap − T_sat(P) (K atau °C); h_1 = entalpi uap masuk kepala sumur (kJ/kg).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan suhu kepala sumur T_wh dengan T_sat(P_wh). 2) Jika T_wh &gt; T_sat(P_wh), hitung derajat superheat ΔT_sh = T_wh − T_sat(P_wh).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumur uap kering beroperasi pada P_wh = 1,2 MPa (T_sat = 187,99 °C; h_g = 2.784,8 kJ/kg) dengan suhu uap terukur T_wh = 200 °C. Derajat superheat adalah ΔT_sh = 200 − 187,99 = 12,01 °C. Latihan: cek apakah proses throttling ringan ke 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas genesis geologi pembentukan tudung uap (steam cap) yang merupakan cakupan Buku 07 dan Buku 09.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar kondisi masuk bagi siklus konversi langsung dry steam pada Subbab 3.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan uap kering dari kepala sumur selalu bebas dari partikel halus atau kondensat pipa hingga melewatkan pemasangan demister/separator pengaman.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 7 (§7.1–7.2); M. A. Grant & P. F. Bixley, Geothermal Reservoir Engineering, Ed. 2, Academic Press (2011), Bab 9.</p>
</details>
<details>
<summary><h3>B. Konfigurasi dan Termodinamika Siklus Dry Steam Kondensasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa alur proses konversi langsung uap geotermal melalui turbin kondensasi bertekanan rendah beserta neraca massa dan dayanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung daya keluaran turbin, efisiensi termal, dan konsumsi uap spesifik (SSC) di siklus dry steam kondensasi.</p>
<h4>Poin bahasan</h4>
<p>Komponen siklus langsung: sumur produksi, particulate/moisture remover, turbin uap kondensasi, kondensor kontak langsung (direct-contact) atau permukaan (surface), pompa kondensat, menara pendingin, dan sumur injeksi kondensat; keunggulan tekanan kondensor vakum (0,08–0,12 bar abs) atas kenaikan entalpi jatuh.</p>
<h4>Definisi &amp; notasi</h4>
<p>SSC = Specific Steam Consumption = ṁ_uap / Ẇ_t (kg/kWh atau kg/s per MW); P_cond = tekanan kondensor (kPa abs).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan keadaan masuk turbin (h₁, s₁). 2) Tentukan keadaan isentropik keluar pada P_cond: s₂s = s₁, cari x₂s dan h₂s.</p>
<h4>Contoh &amp; latihan</h4>
<p>PLTP dry steam menerima ṁ_uap = 105 kg/s uap pada P₁ = 0,8 MPa (h₁ = 2.769,1 kJ/kg; s₁ = 6,6628 kJ/kg·K) dan berekspansi ke kondensor pada P_cond = 10 kPa (h_f2 = 191,8 kJ/kg; h_fg2 = 2.392,8 kJ/kg; s_f2 = 0,6493 kJ/kg·K; s_fg2 = 7,5009 kJ/kg·K). Latihan: hitung Ẇ_t jika tekanan kondensor naik menjadi 15 kPa.</p>
<h4>Batas Cakupan</h4>
<p>Efisiensi generator listrik dan rugi transformator di luar cakupan (cakupan Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan kinerja dasar sebelum memasukkan koreksi ekspansi uap basah Baumann pada Subbab 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tekanan atmosfer (101,3 kPa) sebagai tekanan keluar turbin kondensasi hingga daya terhitung jauh lebih kecil dari operasi nyata.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 7 (§7.3–7.4); M. J. Moran et al., Fundamentals of Engineering Thermodynamics, Ed. 9, Wiley (2018), Bab 8.</p>
</details>
<details>
<summary><h3>C. Aturan Baumann dan Penurunan Efisiensi akibat Uap Basah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa efek kondensasi tetesan air selama ekspansi uap dalam turbin atas efisiensi mekanis dan ketahanan erosi sudu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan aturan Baumann untuk mengoreksi efisiensi isentropik turbin uap yang beroperasi di daerah dua fasa.</p>
<h4>Poin bahasan</h4>
<p>Pembentukan tetesan air mikroskopis saat uap melintasi garis saturasi (x &lt; 1).</p>
<h4>Definisi &amp; notasi</h4>
<p>η_td = efisiensi isentropik turbin bagian kering (umumnya ~0,85); η_tw = efisiensi isentropik turbin terkoreksi basah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Nyatakan persamaan aturan Baumann: η_tw = η_td · [x₁ + x₂] / 2 (untuk α = 1). 2) Karena x₂ bergantung pada h₂ = h₁ − η_tw(h₁ − h₂s), lakukan iterasi atau substitusikan hubungan x₂ = (h₂ − h_f2) / h_fg2 secara aljabar. 3) Selesaikan persamaan linear untuk h₂ hingga konvergen dan periksa apakah x₂ ≥ 0,85.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan kasus Subbab 3.B dengan h₁ = 2.769,1 kJ/kg (x₁ = 1,0), h₂s = 2.110,1 kJ/kg, h_f2 = 191,8 kJ/kg, h_fg2 = 2.392,8 kJ/kg, dan η_td = 0,85. Latihan: uji ulang perhitungan jika η_td = 0,82.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain mekanis alur drainase kelembapan antar-tingkat maupun pelapisan stellite pada sudu turbin (cakupan Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan perhitungan kerja turbin pada Subbab 3.B dan berlaku pula untuk turbin single-flash di Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai efisiensi kering tetap 85% di seluruh rentang ekspansi basah hingga melebih-lebihkan daya keluaran turbin 5–8%.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.4) & Bab 7; Valdimar K. Jonsson, Geothermal Power Conversion Systems, UNU-GTP Lecture Notes (2004).</p>
</details>
<details>
<summary><h3>D. Dampak Gas Tak Terkondensasi (NCG) dan Sistem Ekstraksi Gas</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pengaruh fraksi gas tak terkondensasi (terutama CO₂ dan H₂S) atas tekanan parsial kondensor dan konsumsi energi ekstraktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung massa gas tak terkondensasi, menentukan kenaikan tekanan total kondensor, serta memilih jenis sistem ekstraksi gas yang hemat energi.</p>
<h4>Poin bahasan</h4>
<p>Komposisi NCG pada uap geotermal (CO₂ 85–95%, H₂S, N₂, CH₄, H₂); Hukum Dalton tentang tekanan parsial dalam kondensor vakum.</p>
<h4>Definisi &amp; notasi</h4>
<p>f_NCG = fraksi massa NCG atas uap masuk turbin (%); ṁ_NCG = f_NCG · ṁ_uap (kg/s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung laju alir massa NCG: ṁ_NCG = f_NCG · ṁ_uap. 2) Untuk SJE dua tingkat, perhitungkan konsumsi uap penggerak (motive steam) sekitar 2–4% dari uap utama per 1% NCG. 3) Untuk pompa vakum mekanis LRVP, hitung daya kompresi isotermal atau politropik: Ẇ_LRVP = (ṁ_NCG · R_NCG · T_c / η_komp) · ln(P_atm / P_cond).</p>
<h4>Contoh &amp; latihan</h4>
<p>Turbin menerima ṁ_uap = 90 kg/s dengan kandungan NCG f_NCG = 2,0% massa (90% CO₂, berat molekul rata-rata M ≈ 42 kg/kmol, hingga R_NCG = 8,314 / 42 = 0,198 kJ/kg·K). Laju massa gas ṁ_NCG = 0,02 × 90 = 1,80 kg/s. Latihan: bandingkan daya parasitik itu dengan pemakaian steam jet ejector yang menyedot 4% uap turbin (3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sistem pengendalian emisi H₂S kimiawi lanjutan (seperti proses Stretford atau LO-CAT) dari sisi regulasi lingkungan (cakupan Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menentukan tekanan balik kondensor aktual yang membatasi optimasi tekanan masuk di Subbab 3.E.</p>
<h4>Kesalahan umum</h4>
<p>Memilih steam jet ejector untuk lapangan dengan kadar NCG tinggi (&gt;4%) hingga lebih dari 15% uap produksi habis hanya untuk menggerakkan ejektor.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 7 (§7.4 & §7.6); Subir K. Sanyal, Geothermal Power Plant Design Considerations, GRC Trans. (2004).</p>
</details>
<details>
<summary><h3>E. Optimasi Tekanan Masuk Turbin pada Lapangan Dry Steam</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kompromi termodinamika antara penurunan laju alir sumur dan kenaikan entalpi jatuh turbin saat menentukan tekanan masuk optimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan tekanan masuk turbin (P_in) yang menghasilkan daya listrik bruto dan bersih maksimum untuk suatu sumur dry steam.</p>
<h4>Poin bahasan</h4>
<p>Pengaruh kenaikan tekanan masuk atas penurunan entalpi keluar turbin vs penurunan laju alir massa dari kurva sumur; pemodelan elips atau polinomial sederhana kurva deliverabilitas uap kering.</p>
<h4>Definisi &amp; notasi</h4>
<p>P_in = tekanan masuk turbin (MPa); ṁ_max = laju alir maksimum saat tekanan mendekati nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan kurva deliverabilitas sumur uap kering berbentuk eliptis: ṁ(P) = ṁ_max · √[1 − (P / P_shut)²]. 2) Untuk tiap kandidat P_in, hitung kerja spesifik turbin Δh_t(P_in) pada P_cond tetap. 3) Hitung daya total Ẇ(P_in) = ṁ(P_in) · Δh_t(P_in) dan identifikasi P_in yang memaksimalkan Ẇ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sumur uap kering memiliki ṁ_max = 35 kg/s dan P_shut = 2,5 MPa dengan entalpi masuk konstan h₁ ≈ 2.790 kJ/kg ke kondensor 10 kPa. Pada P_in = 0,6 MPa: ṁ = 35 × √(1 − 0,24²) = 33,98 kg/s, Δh_t ≈ 495 kJ/kg, hingga Ẇ = 16,82 MW. Latihan: ulangi evaluasi untuk P_in = 1.</p>
<h4>Batas Cakupan</h4>
<p>Optimasi hanya mencakup satu titik waktu; strategi penjadwalan sumur susulan (make-up wells) jangka panjang dibahas dalam manajemen reservoir.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan siklus dry steam Bab 3 dan menjadi analog bagi metode optimasi tekanan pemisah di sistem single-flash di Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan tekanan masuk turbin terlalu tinggi pada awal proyek hingga laju produksi menurun drastis ketika tekanan reservoir turun 20–30% dalam 10 tahun operasi.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 7 (§7.5); M. A. Grant & P. F. Bixley, Geothermal Reservoir Engineering, Ed. 2, Academic Press (2011), Bab 9.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Sistem Single-Flash Steam dan Optimasi Tekanan Pemisah</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada termodinamika siklus single-flash pada reservoir dominasi cair, perhitungan daya bersih, dan perumusan suhu pemisah optimum, tanpa mengulas tahap flash kedua (Bab 5).</p>
<details>
<summary><h3>A. Konfigurasi Dasar Sistem Single-Flash untuk Reservoir Dominasi Air</h3></summary>
<p><strong>Catatan:</strong> Memeriksa urutan proses dan titik-titik keadaan (state points 1 hingga 8) pada pembangkit single-flash standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan diagram alir dan diagram T-s sistem single-flash dari reservoir hingga sumur injeksi beserta fungsi tiap komponennya.</p>
<h4>Poin bahasan</h4>
<p>Penomoran standar keadaan termodinamika: keadaan 1 (cairan jenuh reservoir), 2 (kepala sumur setelah flashing alami dalam sumur), 3 (masuk pemisah), 4 (uap jenuh keluar pemisah), 5 (brine sisa pemisah ke injeksi), 6 (keluar turbin), 7 (kondensat kondensor), dan 8 (air pendingin); perbedaan proses flashing di sumur vs katup kepala sumur.</p>
<h4>Definisi &amp; notasi</h4>
<p>State 1 = kondisi reservoir (cairan terkompresi/jenuh pada T_res); State 4 = uap jenuh pada P_sep (x₄ = 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan kondisi reservoir (h₁ = h_f(T_res)). 2) Asumsikan aliran adiabatik-isentalpik dari reservoir ke separator: h₃ = h₂ = h₁.</p>
<h4>Contoh &amp; latihan</h4>
<p>Reservoir dominasi air berada pada suhu T₁ = 250 °C (cairan jenuh, h₁ = 1.085,7 kJ/kg). Latihan: hitung fraksi brine yang harus diinjeksikan jika laju alir total sumur adalah 150 kg/s.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemanfaatan panas dari brine sisa State 5 untuk pembangkitan tambahan (dibahas di Bab 5 dan Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan konsep throttling dan separator dari Bab 2 ke dalam satu siklus pembangkit utuh yang akan dianalisis lebih lanjut di Subbab 4.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira seluruh laju alir massa sumur (100%) masuk ke turbin uap, padahal di sistem single-flash hanya ~15–25% massa yang menjadi uap penggerak turbin.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.1 & §5.3); H. K. Gupta & S. Roy, Geothermal Energy, Elsevier (2007), Bab 6.</p>
</details>
<details>
<summary><h3>B. Termodinamika Proses Flashing dan Neraca Massa-Energi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penurunan persamaan kerja spesifik total per kilogram geofluida dari kepala sumur di sistem single-flash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung daya turbin bruto, daya parasitik pompa dan menara pendingin, serta konsumsi geofluida spesifik (specific geofluid consumption).</p>
<h4>Poin bahasan</h4>
<p>Hubungan kerja spesifik per kg uap (w_uap = h₄ − h₆) vs kerja spesifik per kg geofluida total (w_geo = x₃ · w_uap); dampak rugi tekanan antara separator dan katup masuk turbin.</p>
<h4>Definisi &amp; notasi</h4>
<p>w_geo = kerja spesifik per kg geofluida total (kJ/kg); ṁ_total = laju alir massa sumur total (kg/s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung fraksi uap separator: x₃ = (h₁ − h₅) / (h₄ − h₅). 2) Hitung entalpi keluar turbin h₆ dengan aturan Baumann pada P_cond.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan Subbab 4.A (T₁ = 250 °C, x₃ = 0,1990 pada P_sep = 0,6 MPa, h₄ = 2.756,8 kJ/kg, s₄ = 6,7600 kJ/kg·K). Uap diekspansi ke kondensor 10 kPa (h_f = 191,8; h_fg = 2.392,8; s_f = 0,6493; s_fg = 7,5009). Latihan: hitung Ẇ_net bila beban parasitik 8%.</p>
<h4>Batas Cakupan</h4>
<p>Menganggap tekanan antara separator dan turbin konstan; kehilangan tekanan pipa uap bersih dapat dimasukkan dengan mengganti h₄ pada kondisi masuk turbin.</p>
<h4>Keterkaitan</h4>
<p>Menjadi model matematika langsung yang digunakan untuk mencari titik optimum suhu separator pada Subbab 4.C dan 4.D.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan Specific Steam Consumption (SSC, per kg uap) dengan Specific Geofluid Consumption (SGC, per kg total fluida sumur).</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.4); Y. A. Çengel & M. A. Boles, Thermodynamics, Ed. 9, McGraw-Hill (2019), Bab 10.</p>
</details>
<details>
<summary><h3>C. Optimasi Numerik Tekanan dan Suhu Pemisah Tunggal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengapa ada satu tekanan pemisah optimum yang memaksimalkan kerja spesifik geofluida w_geo di siklus single-flash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu melakukan optimasi parametrik atas tekanan pemisah P_sep untuk memaksimalkan daya listrik per kilogram geofluida.</p>
<h4>Poin bahasan</h4>
<p>Trade-off termodinamika: menurunkan P_sep memperbesar fraksi uap x₃ tetapi memperkecil penurunan entalpi turbin (h₄ − h₆), sementara menaikkan P_sep melakukan kebalikannya; kurva berbentuk parabola terbalik w_geo atas P_sep atau T_sep.</p>
<h4>Definisi &amp; notasi</h4>
<p>P_sep,opt = tekanan pemisah optimum (MPa atau bar abs); T_sep,opt = suhu saturasi pada P_sep,opt (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan T_res dan P_cond. 2) Variasikan T_sep dalam interval 10 °C antara T_cond dan T_res.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk reservoir T₁ = 250 °C (h₁ = 1.085,7 kJ/kg) dan kondensor T_cond = 45,8 °C (10 kPa), evaluasi tiga titik T_sep: pada T_sep = 120 °C (0,1985 MPa), x₃ = 0,264 dan Δh_t ≈ 405 kJ/kg memberi w_geo ≈ 106,9 kJ/kg; pada T_sep = 150 °C (0,476 MPa), x₃ = 0,214 dan Δh_t ≈ 473 kJ/kg memberi w_geo ≈ 101,2 kJ/kg; pada T_sep = 180 °C (1,002 MPa), x₃ = 0,161 dan Δh_t ≈ 532 kJ/kg memberi w_geo ≈ 85,6 kJ/kg. Latihan: evaluasi titik T_sep = 135 °C untuk memastikan kurva puncak.</p>
<h4>Batas Cakupan</h4>
<p>Optimasi pada subbab ini mengasumsikan laju alir massa sumur konstan atas perubahan P_sep; penggabungan dengan kurva deliverabilitas sumur memodifikasi titik optimum sedikit lebih rendah.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan hasil numerik yang akan dibandingkan dengan rumus pendekatan analitik cepat pada Subbab 4.D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih T_sep optimum hanya dari puncak daya tanpa memeriksa apakah suhu itu menyebabkan pengendapan silika amorf di saluran brine.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.5); Mehmet Kanoglu, Exergy Analysis of a Dual-Level Binary Geothermal Power Plant, Geothermics Vol. 31 (2002).</p>
</details>
<details>
<summary><h3>D. Formulasi Pendekatan Suhu Pemisah Optimum (T_sep ≈ T_rata-rata)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa aturan praktis termodinamika yang memperkirakan suhu pemisah optimum sebagai nilai tengah antara suhu reservoir dan suhu kondensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan dan memakai rumus pendekatan T_sep,opt ≈ (T_res + T_cond) / 2 serta memahami batas akurasinya.</p>
<h4>Poin bahasan</h4>
<p>Penurunan aproksimasi siklus segitiga dengan asumsi panas jenis cairan konstan dan ekspansi ideal; rumus rata-rata aritmetika T_sep,opt ≈ (T_res + T_cond) / 2.</p>
<h4>Definisi &amp; notasi</h4>
<p>T_res = suhu fluida reservoir (°C atau K); T_cond = suhu kondensasi (°C atau K).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung pendekatan aritmetika: T_sep,est = (T_res + T_cond) / 2 (dalam °C). 2) Bandingkan dengan pendekatan geometrik dalam Kelvin: T_sep,geom (K) = √(T_res,K · T_cond,K). 3) Konversikan T_sep,est ke tekanan saturasi P_sep,est sebagai titik awal desain sebelum simulasi uap rinci.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk reservoir T_res = 250 °C (523,15 K) dan kondensor T_cond = 45,8 °C (318,95 K): pendekatan aritmetika memberi T_sep,est = (250 + 45,8) / 2 = 147,9 °C (P_sat ≈ 4,50 bar abs). Latihan: hitung T_sep.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk fluida reservoir yang masuk sebagai cairan jenuh tanpa entalpi berlebih (excess enthalpy) dari tudung uap.</p>
<h4>Keterkaitan</h4>
<p>Menyederhanakan optimasi Subbab 4.C dan akan diperluas menjadi aturan sepertiga untuk double-flash pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan suhu dalam derajat Celsius saat menghitung rata-rata geometrik √(T_res · T_cond), yang secara fisik keliru.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.6); P. Valdimarsson, Geothermal Power Plant Cycles and Main Components, UNU-GTP & Geothermal Training Programme (2011).</p>
</details>
<details>
<summary><h3>E. Manajemen Brine Sisa dan Sistem Injeksi Balik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penanganan aliran brine berjumlah besar (~75–85% massa sumur) yang keluar dari separator di sistem single-flash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung laju alir brine dan kondensat menuju sumur injeksi serta mengevaluasi kebutuhan tekanan pemompaan injeksi.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan volume dan massa brine sisa dengan kondensat uap; hilangnya sebagian massa air ke atmosfer melalui penguapan menara pendingin basah (~70–80% dari aliran uap).</p>
<h4>Definisi &amp; notasi</h4>
<p>ṁ_inj = laju alir massa total yang diinjeksikan kembali (kg/s); ṁ_evap = laju penguapan di menara pendingin (kg/s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung laju brine keluar separator: ṁ_brine = (1 − x₃) · ṁ_total. 2) Hitung sisa kondensat berlebih setelah penguapan menara pendingin: ṁ_blowdown = ṁ_uap − ṁ_evap (lazimnya ~20–30% dari ṁ_uap). 3) Hitung total injeksi balik: ṁ_inj = ṁ_brine + ṁ_blowdown.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari contoh Subbab 4.B (ṁ_total = 200 kg/s, x₃ = 0,1990), diperoleh ṁ_uap = 39,8 kg/s dan ṁ_brine = 160,2 kg/s. Latihan: hitung fraksi pengembalian jika pembangkit memakai air-cooled condenser (ṁ_evap = 0).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan aliran fluida bawah tanah di sekitar sumur injeksi maupun aspek perizinan lingkungan (Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menutup siklus single-flash Bab 4 dan membuka pertanyaan pemanfaatan energi termal tersisa dalam ṁ_brine melalui tahap flash kedua pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur langsung kondensat bersuhu rendah (40 °C) dengan brine bersilika jenuh tanpa evaluasi suhu pencampuran yang dapat memicu polimerisasi silika di pipa injeksi.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.7); H. K. Gupta & S. Roy, Geothermal Energy, Elsevier (2007), Bab 6 & 7.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Sistem Double-Flash dan Triple-Flash Steam</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada peningkatan daya melalui pemisahan uap bertingkat (double-flash dan triple-flash) serta perbandingan teknis-ekonomisnya atas single-flash.</p>
<details>
<summary><h3>A. Prinsip Kerja Sistem Double-Flash Steam</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme ekstraksi uap kedua dari brine sisa separator tekanan tinggi dengan menurunkan tekanan pada flasher tekanan rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguraikan alur proses sistem double-flash serta alasan termodinamika mengapa sistem ini meningkatkan daya bersih 15–25% dibanding single-flash.</p>
<h4>Poin bahasan</h4>
<p>Pemanfaatan brine jenuh State 5 dari separator tekanan tinggi (HP) dengan mencekiknya ke flasher tekanan rendah (LP); pembentukan uap LP (State 7) dengan suhu dan entalpi lebih rendah.</p>
<h4>Definisi &amp; notasi</h4>
<p>P_HP = tekanan pemisah tekanan tinggi (MPa); P_LP = tekanan flasher tekanan rendah (MPa).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung fraksi uap HP: x_HP = (h₁ − h_f,HP) / h_fg,HP. 2) Brine masuk flasher LP memiliki massa relatif (1 − x_HP) dan entalpi h_f,HP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Fluida reservoir 260 °C (h₁ = 1.134,8 kJ/kg) dipisah pada HP P_HP = 0,8 MPa (T = 170,43 °C; h_f,HP = 721,1 kJ/kg; h_fg,HP = 2.048,0 kJ/kg) dan brine-nya di-flash lagi pada LP P_LP = 0,18 MPa (T = 116,93 °C; h_f,LP = 490,7 kJ/kg; h_fg,LP = 2.210,8 kJ/kg). Latihan: hitung laju massa uap HP dan LP jika sumur mengalirkan 150 kg/s.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemulihan panas brine memakai fluida kerja organik (flash-binary hybrid dibahas di Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan langsung dari aliran brine sisa Subbab 4.E dan menjadi dasar perhitungan konfigurasi turbin pada Subbab 5.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan x_LP dengan massa total geofluida ṁ_total alih-alih massa brine sisa (1 − x_HP) · ṁ_total hingga melebih-lebihkan laju uap tahap kedua.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 6 (§6.1–6.3); C. R. Chamorro et al., World Geothermal Power Production Status: Energy, Environmental and Economic Study of High Enthalpy Technologies, Energy Vol. 42 (2012).</p>
</details>
<details>
<summary><h3>B. Konfigurasi Turbin Dual-Admission vs Dua Turbin Terpisah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dua cara memasukkan uap tekanan tinggi dan uap tekanan rendah ke dalam unit ekspansi pada PLTP double-flash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan neraca entalpi pencampuran uap pada turbin dual-admission dengan ekspansi pada dua turbin terpisah.</p>
<h4>Poin bahasan</h4>
<p>Arsitektur turbin tunggal dual-admission (uap HP masuk di tingkat awal, uap LP diinjeksikan di tingkat menengah setelah tekanan ekspansi HP turun menyamai P_LP); pencampuran adiabatik aliran uap basah HP dan uap jenuh LP di ruang pencampuran.</p>
<h4>Definisi &amp; notasi</h4>
<p>h_HP,out = entalpi uap HP setelah ekspansi ke tekanan P_LP (kJ/kg); h_LP = entalpi uap jenuh LP (kJ/kg).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung entalpi uap HP setelah berekspansi dari P_HP ke P_LP: h_HP,out = h_g,HP − η_HP(h_g,HP − h_s,LP). 2) Hitung entalpi campuran adiabatik pada turbin dual-admission: h_mix = (x_HP · h_HP,out + y_LP · h_LP) / (x_HP + y_LP). 3) Hitung kerja tahap LP: w_LP = (x_HP + y_LP) · (h_mix − h_cond).</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan Subbab 5.A (x_HP = 0,2020 pada 0,8 MPa dengan h_g,HP = 2.769,1 kJ/kg; y_LP = 0,0832 pada 0,18 MPa dengan h_LP = 2.701,5 kJ/kg). Latihan: jika seksi LP mengekspansi campuran ke kondensor dengan h_cond = 2.210.</p>
<h4>Batas Cakupan</h4>
<p>Detail desain mekanis katup kontrol masuk dan sudu pencampur di luar cakupan (cakupan Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menyediakan formulasi kerja total yang digunakan untuk optimasi dua variabel tekanan pemisah di Subbab 5.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan perbedaan kelembapan (kualitas uap) saat uap HP basah bertemu uap LP jenuh yang dapat mengubah sifat masuk seksi tekanan rendah.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 6 (§6.3–6.4); Paul Kruger & Carel Otte, Geothermal Energy, Stanford University Press (1973), Bab 7.</p>
</details>
<details>
<summary><h3>C. Optimasi Tekanan Pemisah Pertama dan Kedua</h3></summary>
<p><strong>Catatan:</strong> Memeriksa metode penentuan pasangan suhu dan tekanan pemisah (T_HP, T_LP) yang memaksimalkan keluaran daya spesifik sistem double-flash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan pasangan suhu pemisah optimum di siklus double-flash memakai aturan sepertiga dan evaluasi parametrik.</p>
<h4>Poin bahasan</h4>
<p>Peluang optimasi dua dimensi (T_HP dan T_LP); aturan pendekatan pembagian interval suhu menjadi tiga bagian sama besar antara T_res dan T_cond: ΔT = (T_res − T_cond) / 3.</p>
<h4>Definisi &amp; notasi</h4>
<p>T_HP,opt = suhu pemisah tahap pertama optimum (°C); T_LP,opt = suhu flasher tahap kedua optimum (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung interval suhu: ΔT = (T_res − T_cond) / 3. 2) Estimasi suhu pemisah pertama: T_HP,est = T_res − ΔT = (2·T_res + T_cond) / 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk reservoir T_res = 260 °C dan suhu kondensor T_cond = 45,8 °C: ΔT = (260 − 45,8) / 3 = 71,4 °C. Maka estimasi awal T_HP,est = 260 − 71,4 = 188,6 °C (P_sat ≈ 1,22 MPa) dan T_LP,est = 45,8 + 71,4 = 117,2 °C (P_sat ≈ 0,18 MPa). Latihan: hitung T_HP.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memasukkan kendala biaya pipa uap LP yang diameternya membesar tajam jika P_LP dipilih terlalu dekat dengan tekanan atmosfer.</p>
<h4>Keterkaitan</h4>
<p>Memperluas aturan tengah single-flash dari Subbab 4.D ke dalam dua tahap pemisahan dan menjadi dasar perbandingan efisiensi di Subbab 5.D.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan P_LP hingga kondisi sub-atmosfer (&lt;101,3 kPa) pada flasher terbuka yang berisiko menyedot udara luar dan memicu korosi oksigen serta beban ekstraktor gas.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 6 (§6.4–6.5); P. Valdimarsson, Geothermal Power Plant Cycles and Main Components, UNU-GTP (2011).</p>
</details>
<details>
<summary><h3>D. Perbandingan Kinerja dan Ekonomi Teknis Single-Flash vs Double-Flash</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pertambahan daya bersih atas kompleksitas peralatan, biaya investasi, dan risiko kerak antara siklus single-flash dan double-flash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi kapan tambahan daya dari sistem double-flash secara teknis dan ekonomis layak dibanding single-flash.</p>
<h4>Poin bahasan</h4>
<p>Peningkatan daya spesifik 15–25% dari satu laju alir sumur yang sama (memungkinkan jumlah sumur produksi lebih sedikit); kebutuhan tambahan bejana flasher LP, pipa uap berdiameter besar, turbin dual-admission, dan kondensor lebih besar.</p>
<h4>Definisi &amp; notasi</h4>
<p>ΔẆ_% = [(Ẇ_double − Ẇ_single) / Ẇ_single] × 100%; LCOE = Levelized Cost of Electricity ($/MWh).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung daya optimum single-flash w_single pada T_sep,opt. 2) Hitung daya optimum double-flash w_double pada (T_HP,opt, T_LP,opt).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk reservoir 260 °C (ṁ_total = 150 kg/s, kondensor 10 kPa), optimasi single-flash pada T_sep = 153 °C memberi w_single ≈ 114,5 kJ/kg (Ẇ_single = 17,18 MW), sementara double-flash pada 188 °C / 117 °C memberi w_double ≈ 139,8 kJ/kg (Ẇ_double = 20,97 MW). Latihan: hitung tambahan laju kalor yang harus dibuang menara pendingin jika laju uap total ke kondensor naik 9.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan berfokus pada parameter termodinamika dan implikasi ukuran komponen; analisis pembiayaan proyek dan tarif PPA di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memberikan kerangka keputusan sebelum membahas siklus triple-flash untuk fluida suhu ekstrem di Subbab 5.E dan masalah kerak di Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung keuntungan double-flash hanya dari daya turbin tanpa memasukkan kenaikan biaya menara pendingin dan pompa injeksi.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 6 (§6.5–6.8); C. R. Chamorro et al., Energy Vol. 42 (2012), 10–18.</p>
</details>
<details>
<summary><h3>E. Konsep Sistem Triple-Flash untuk Reservoir Entalpi Sangat Tinggi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perancangan siklus tiga tingkat pemisahan (triple-flash) yang diterapkan pada lapangan bersuhu di atas 280–300 °C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan kondisi sumber daya yang membenarkan penggunaan triple-flash serta menghitung fraksi uap pada ketiga tahapnya.</p>
<h4>Poin bahasan</h4>
<p>Penerapan terbatas pada reservoir sangat panas (&gt;280–320 °C) atau brine hipersalin seperti Salton Sea (AS) dan Nga Awa Purua / Kawerau (Selandia Baru); pembagian tekanan HP, IP (Intermediate Pressure), dan LP.</p>
<h4>Definisi &amp; notasi</h4>
<p>P_HP, P_IP, P_LP = tekanan pemisah tinggi, menengah, dan rendah (MPa); x_HP, x_IP, x_LP = fraksi uap relatif pada tiap tahap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Estimasi suhu tiga tahap dengan pembagian empat interval: ΔT = (T_res − T_cond) / 4. 2) Hitung fraksi uap bertahap: y_HP = x_HP; y_IP = (1 − x_HP) · x_IP; y_LP = (1 − x_HP)(1 − x_IP) · x_LP. 3) Evaluasi apakah tambahan daya sebanding dengan biaya bejana dan perpipaan IP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Reservoir bersuhu T_res = 310 °C (h₁ = 1.401,5 kJ/kg) dengan T_cond = 45 °C memiliki interval ΔT = (310 − 45) / 4 = 66,25 °C, hingga estimasi suhu tahap adalah T_HP ≈ 243,8 °C (3,57 MPa), T_IP ≈ 177,5 °C (0,95 MPa), dan T_LP ≈ 111,3 °C (0,15 MPa). Latihan: hitung sisa massa brine yang keluar menuju sumur injeksi per 100 kg/s fluida masuk.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sistem triple-flash yang dikombinasikan dengan unit bottoming binary (dibahas pada Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan siklus flash bertingkat Bab 5 dan membuka urgensi pengendalian kerak silika akibat penurunan suhu brine yang tajam di Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan konfigurasi triple-flash pada reservoir suhu sedang (&lt;240 °C) di mana tambahan daya &lt;4% tidak mampu menutup biaya modal turbin dan separator IP.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 6 (§6.1 & §6.4); M. A. Grant & P. F. Bixley, Geothermal Reservoir Engineering, Ed. 2, Academic Press (2011), Bab 9.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Pengendalian Kerak Silika, Kalsit, dan Korosi pada Sistem Flash</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada kimia fluida permukaan yang membatasi suhu operasi sistem flash dan cara pencegahannya pada peralatan konversi, bukan kimia eksplorasi reservoir (Buku 09).</p>
<details>
<summary><h3>A. Kelarutan Silika Amorf dan Indeks Saturasi Silika (SSI)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hubungan antara konsentrasi silika terlarut dalam reservoir kuarsa dan ambang pengendapan silika amorf di permukaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung konsentrasi silika setelah proses flashing serta menentukan Indeks Saturasi Silika (SSI) pada suhu brine sisa.</p>
<h4>Poin bahasan</h4>
<p>Kesetimbangan kuarsa di reservoir vs pengendapan silika amorf di pipa permukaan; korelasi kelarutan kuarsa dan silika amorf Fournier & Rowe sebagai fungsi suhu.</p>
<h4>Definisi &amp; notasi</h4>
<p>C_SiO2,res = konsentrasi silika awal di reservoir (mg/kg atau ppm); C_SiO2,brine = konsentrasi silika di brine pasca-flash (ppm).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung konsentrasi silika reservoir dari korelasi kuarsa atau data uji sumur. 2) Hitung konsentrasi silika brine setelah pemisahan fraksi uap x: C_SiO2,brine = C_SiO2,res / (1 − x). 3) Hitung kelarutan silika amorf pada suhu brine T (dalam K): log₁₀ S_am = −731 / T + 4,52 (korelasi Fournier & Rowe). 4) Hitung SSI = C_SiO2,brine / S_am(T).</p>
<h4>Contoh &amp; latihan</h4>
<p>Brine reservoir pada 260 °C mengandung C_SiO2,res = 520 ppm. Setelah proses flashing menghasilkan fraksi uap x = 0,20 pada T_sep = 160 °C (433,15 K), konsentrasi silika di brine naik menjadi C_SiO2,brine = 520 / (1 − 0,20) = 650 ppm. Latihan: hitung SSI jika brine didinginkan lagi ke 120 °C (393.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi Fournier & Rowe berlaku untuk brine salinitas rendah-menengah dan pH mendekati netral; brine sangat asam atau hipersalin membutuhkan koreksi aktivitas ion.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kendala termodinamika langsung yang membatasi suhu flash terendah pada Bab 4 dan Bab 5 serta mendasari metode pH-modification di Subbab 6.D.</p>
<h4>Kesalahan umum</h4>
<p>Memakai konsentrasi silika reservoir awal tanpa membagi dengan (1 − x) hingga meremehkan risiko penyumbatan pipa brine hingga 25%.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.6) & Bab 6 (§6.6); R. O. Fournier & J. J. Rowe, The Solubility of Amorphous Silica in Water at High Temperatures and High Pressures, American Mineralogist Vol. 62 (1977).</p>
</details>
<details>
<summary><h3>B. Pembatasan Suhu Flash Minimum Akibat Kendala Silika</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara mengintegrasikan batas SSI ≤ 1 ke dalam optimasi tekanan pemisah agar pembangkit tidak mengalami penyumbatan kerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan suhu pemisah minimum yang diizinkan oleh kimia silika dan membandingkannya dengan suhu optimum termodinamika murni.</p>
<h4>Poin bahasan</h4>
<p>Konflik antara keinginan menurunkan P_sep untuk menaikkan fraksi uap dan kewajiban menjaga suhu brine di atas suhu saturasi silika amorf; grafik perpotongan kurva daya w_geo(T_sep) dengan garis batas T_silika.</p>
<h4>Definisi &amp; notasi</h4>
<p>T_min,SiO2 = suhu minimum brine agar SSI ≤ 1,0 (°C); ΔT_penalti = T_min,SiO2 − T_sep,opt (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan T_sep,opt termodinamika tanpa kendala (Subbab 4.C). 2) Tentukan T_min,SiO2 dengan menyelesaikan C_SiO2,res / [1 − x(T)] = S_am(T).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada suatu lapangan bersuhu reservoir 280 °C (h₁ = 1.236,8 kJ/kg) dengan silika awal 650 ppm, optimasi termodinamika murni menyarankan T_sep,opt = 160 °C (x = 0,275; C_brine = 897 ppm). Latihan: estimasikan persentase penurunan uap produksi akibat kenaikan T_sep dari 160 °C ke 185 °C.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan kendala silika diatasi murni lewat pemilihan suhu; penggunaan bahan kimia pH-modification dibahas pada Subbab 6.D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori kelarutan Subbab 6.A dengan keputusan desain separator pada Bab 4 dan Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Memilih tekanan separator hanya berdasar perangkat lunak optimasi termodinamika tanpa memasukkan batas SSI hingga pipa injeksi tersumbat dalam hitungan bulan.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 6 (§6.6); Stefán Arnórsson, Isotopic and Chemical Techniques in Geothermal Exploration, Development and Use, IAEA (2000), Bab 13.</p>
</details>
<details>
<summary><h3>C. Presipitasi Kalsit (CaCO₃) Akibat Pelepasan CO₂ Saat Flashing</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme terbentuknya kerak kalsium karbonat ketika tekanan turun dan gas karbon dioksida terlepas dari fase cair.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan reaksi kesetimbangan karbonat selama flashing dan membedakan strategi pengendalian kerak kalsit dari kerak silika.</p>
<h4>Poin bahasan</h4>
<p>Perilaku kelarutan terbalik (retrograde solubility) CaCO₃ atas suhu; pergeseran reaksi Ca²⁺ + 2HCO₃⁻ ↔ CaCO₃(s) + CO₂(g) + H₂O ke kanan saat CO₂ lepas ke fase uap selama flashing.</p>
<h4>Definisi &amp; notasi</h4>
<p>SI_calcite = log₁₀(IAP / K_sp) = indeks saturasi kalsit; IAP = produk aktivitas ion [Ca²⁺][CO₃²⁻].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi tekanan titik gelembung (flash point / bubble point) CO₂ dalam aliran fluida. 2) Di atas titik flash (fase cair tunggal), kenaikan pH belum terjadi hingga CaCO₃ masih terlarut. 3) Begitu flashing dimulai, pelepasan CO₂ menaikkan pH brine 1–2 unit dan mendorong SI_calcite &gt; 0; injeksi inhibitor wajib ditempatkan sebelum titik flash.</p>
<h4>Contoh &amp; latihan</h4>
<p>Fluida sumur bersuhu 220 °C memiliki kalsium 180 ppm, bikarbonat 450 ppm, dan pH awal di reservoir 5,8. Latihan: jelaskan mengapa menaikkan suhu brine justru menurunkan kelarutan CaCO₃.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknologi pembersihan mekanis (reaming/acidizing) dalam sumur produksi secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi spektrum masalah kerak di sistem flash setelah kerak silika di Subbab 6.A–6.B.</p>
<h4>Kesalahan umum</h4>
<p>Menyuntikkan inhibitor kerak kalsit di bagian hilir katup throttling setelah pH sudah melonjak dan kristal CaCO₃ sudah terbentuk.</p>
<p><strong>Sumber:</strong> Stefán Arnórsson, Isotopic and Chemical Techniques in Geothermal Exploration, Development and Use, IAEA (2000), Bab 13; M. A. Grant & P. F. Bixley, Geothermal Reservoir Engineering, Ed. 2, Academic Press (2011), Bab 10.</p>
</details>
<details>
<summary><h3>D. Strategi Inhibisi Kimiawi dan Modifikasi pH Brine</h3></summary>
<p><strong>Catatan:</strong> Memeriksa teknik rekayasa kimia untuk memperlambat laju polimerisasi silika atau mencegah pertumbuhan kerak tanpa mengorbankan suhu flash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan metode modifikasi pH (acidification), pengenceran, dan penambahan inhibitor polimer untuk mengendalikan kerak silika.</p>
<h4>Poin bahasan</h4>
<p>Mekanisme kinetika polimerisasi silika yang sangat sensitif atas pH (laju minimum pada pH 4,5–5,5); metode pH-modification dengan menyuntikkan asam sulfat (H₂SO₄) atau asam klorida (HCl) dosis terukur.</p>
<h4>Definisi &amp; notasi</h4>
<p>t_induksi = waktu tunda sebelum polimerisasi silika amorf dimulai (menit atau jam); pH_target = rentang pH operasi untuk memperlambat kinetika (lazimnya 5,0–5,5).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung waktu tinggal (residence time) brine dari separator hingga formasi sumur injeksi: t_tinggal = V_pipa / Q_brine. 2) Ukur atau estimasi t_induksi polimerisasi pada pH alami brine (misalnya pH 7,2). 3) Jika t_induksi &lt; t_tinggal, hitung kebutuhan dosis H₂SO₄ untuk menurunkan pH brine menjadi ~5,2 agar t_induksi meningkat beberapa kali lipat melebihi t_tinggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jalur pipa brine sepanjang 1.200 m berdiameter 0,35 m (volume V = 115,45 m³) mengalirkan 0,10 m³/s brine pada 125 °C dengan SSI = 1,25. Waktu tinggal pipa adalah t_tinggal = 115,45 / 0,10 = 1.154,5 detik (~19,2 menit). Latihan: hitung laju massa H₂SO₄ (kg/jam) jika dosis yang diperlukan adalah 25 ppm pada laju brine 95 kg/s.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi terbatas pada aspek proses kimia-termodinamika di sistem konversi; desain tangki penyimpanan asam dan K3 bahan berbahaya berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menawarkan solusi rekayasa atas batasan suhu minimum Subbab 6.B dan menuntut pemilihan material tahan korosi yang dibahas di Subbab 6.E.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan pH brine ke bawah 4,0 secara tidak terkontrol yang memang menghentikan kerak silika tetapi memicu korosi cepat pada pipa baja karbon.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 6 (§6.6) & Bab 9 (§9.8); D. L. Gallup, Brine pH Modification Scale Control Technology, GRC Trans. (1996).</p>
</details>
<details>
<summary><h3>E. Korosi H₂S, Klorida, dan Pemilihan Material Sistem Konversi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme korosi fluida geotermal pada pipa, separator, dan penukar kalor serta kriteria pemilihan paduan logamnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi risiko korosi akibat H₂S, CO₂, klorida, dan oksigen terlarut serta memilih material yang sesuai untuk komponen sistem konversi.</p>
<h4>Poin bahasan</h4>
<p>Korosi seragam dan pitting akibat ion klorida (Cl⁻) dan pH rendah; retak korosi tegangan sulfida (Sulfide Stress Cracking / SSC) pada baja berkekuatan tinggi di lingkungan H₂S.</p>
<h4>Definisi &amp; notasi</h4>
<p>CR = Corrosion Rate (mm/tahun atau mpy); PREN = Pitting Resistance Equivalent Number = %Cr + 3,3(%Mo) + 16(%N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi komposisi kimia fluida: pH, [Cl⁻], tekanan parsial H₂S, dan suhu operasi. 2) Untuk komponen baja tahan karat yang terpapar klorida, hitung indeks ketahanan pitting: PREN = %Cr + 3,3(%Mo) + 16(%N). 3) Pastikan material memenuhi batas kekerasan maksimal (≤ 22 HRC untuk baja karbon/paduan rendah di lingkungan H₂S) guna mencegah SSC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Brine geotermal bersuhu 150 °C mengandung 4.500 ppm Cl⁻ dan pH 5,0 dengan jejak H₂S digunakan pada penukar kalor pelat. Baja tahan karat SS 304 (18% Cr, 0% Mo, PREN = 18) rentan atas pitting di atas 60 °C pada kadar klorida tersebut. Latihan: hitung PREN untuk paduan super-austenitik 254 SMO (20% Cr.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metalurgi sudu turbin uap secara rinci (cakupan Buku 10) maupun metode inspeksi NDT berkala.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan kendala kimia di sistem flash Bab 6 dan mempersiapkan pemilihan material penukar kalor siklus biner pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan baja tahan karat standar SS 304 untuk penukar kalor brine berklorida tinggi di atas 60 °C yang menyebabkan kegagalan retak korosi tegangan dalam beberapa bulan.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 8; S. N. Lvov & D. D. Macdonald, Corrosion in Geothermal Systems, dalam Comprehensive Nuclear/Geothermal Materials, Elsevier (2012).</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Prinsip Dasar Siklus Biner dan Organic Rankine Cycle (ORC)</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada arsitektur siklus biner tertutup (ORC), neraca kalor penukar panas primer, titik jepit (pinch point), serta penggunaan recuperator, tanpa mengulas kimia pemilihan fluida kerja secara rinci (Bab 8).</p>
<details>
<summary><h3>A. Kebutuhan Siklus Biner untuk Sumber Daya Suhu Rendah-Sedang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mengapa sumber daya geotermal 90–180 °C tidak ekonomis dengan siklus flash dan memerlukan loop tertutup fluida organik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan alasan termodinamika pemilihan siklus biner ORC pada reservoir suhu rendah-sedang serta keunggulan lingkungan loop tertutupnya.</p>
<h4>Poin bahasan</h4>
<p>Rendahnya fraksi uap (&lt;10%) jika brine 130–160 °C di-flash ke tekanan atmosfer; risiko kebocoran udara pada kondensor sub-atmosfer.</p>
<h4>Definisi &amp; notasi</h4>
<p>T_geo,in = suhu brine masuk penukar kalor primer (°C); T_geo,out = suhu brine keluar menuju injeksi (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung laju kalor yang dilepas brine: Q̇_in = ṁ_brine · c_p,brine · (T_geo,in − T_geo,out). 2) Bandingkan daya potensial jika di-flash ke 1 bar (h_fg ≈ 2.257 kJ/kg) dengan daya ORC pada efisiensi termal η_ORC = 10–14%: Ẇ_ORC = η_ORC · Q̇_in.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumur memproduksi ṁ_brine = 80 kg/s air bertekanan pada T_geo,in = 145 °C (c_p ≈ 4,29 kJ/kg·K). Jika didinginkan hingga T_geo,out = 75 °C di penukar kalor ORC, kalor terserap adalah Q̇_in = 80 × 4,29 × (145 − 75) = 24.024 kW. Latihan: hitung Ẇ_ORC jika T_geo.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan brine dijaga di atas tekanan saturasi memakai pompa sumur (downhole pump) agar tidak terjadi flashing sebelum penukar kalor.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani peta teknologi Subbab 1.E dengan komponen siklus Rankine organik pada Subbab 7.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan brine mengalami flashing dalam jalur pipa sebelum masuk evaporator ORC hingga terbentuk dua fasa yang menurunkan koefisien perpindahan panas dan memicu kerak.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.1–8.2); Sylvain Quoilin et al., Techno-economic Survey of Organic Rankine Cycle (ORC) Systems, Renew. Sustain. Energy Rev. Vol. 22 (2013).</p>
</details>
<details>
<summary><h3>B. Konfigurasi Dasar ORC: Preheater, Evaporator, Turbin, dan Kondensor</h3></summary>
<p><strong>Catatan:</strong> Memeriksa fungsi empat komponen utama siklus Rankine organik serta neraca energi pada setiap titik keadaan fluida kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun neraca massa dan energi lengkap untuk siklus ORC dasar (keadaan 1 hingga 4) guna menentukan laju alir fluida kerja dan daya bersih.</p>
<h4>Poin bahasan</h4>
<p>Proses 1-2: pemompaan fluida kerja cair jenuh dari tekanan kondensor ke tekanan evaporator; proses 2-3: pemanasan lanjut (preheating) dan penguapan (evaporation) di penukar kalor primer.</p>
<h4>Definisi &amp; notasi</h4>
<p>ṁ_wf = laju alir massa fluida kerja organik (kg/s); h_1..h_4 = entalpi spesifik fluida kerja pada titik siklus (kJ/kg).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kerja pompa spesifik: w_p = v₁(P_evap − P_cond) / η_p, lalu h₂ = h₁ + w_p. 2) Hitung laju massa fluida kerja dari neraca kalor evaporator-preheater: ṁ_wf = Q̇_in / (h₃ − h₂). 3) Hitung entalpi keluar turbin: h₄ = h₃ − η_t(h₃ − h₄s). 4) Hitung daya bersih siklus: Ẇ_net,siklus = ṁ_wf[(h₃ − h₄) − (h₂ − h₁)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Siklus ORC memakai isopentana menerima Q̇_in = 24.024 kW dari brine. Pada kondisi kondensor 35 °C (P₁ = 128 kPa), h₁ = 285 kJ/kg; setelah dipompa ke tekanan evaporator P₂ = 950 kPa (T_evap ≈ 112 °C), h₂ = 287,2 kJ/kg. Latihan: hitung efisiensi termal siklus ORC tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Mengabaikan kehilangan tekanan dalam pipa dan penukar kalor serta tidak membahas tipe mekanis turbin aksial vs radial-inflow (cakupan Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menjadi model perhitungan dasar yang akan dikembangkan menjadi siklus superkritik (Subbab 7.C) dan siklus berekuperator (Subbab 7.E).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan kerja pompa fluida kerja di siklus ORC tekanan tinggi (seperti R134a atau propana), di mana BWR dapat mencapai 15–20%.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.2 & §8.5); Piero Colonna et al., Organic Rankine Cycle Power Systems: From the Concept to Current Technology, Applications, and an Outlook to the Future, ASME J. Eng. Gas Turbines Power (2015).</p>
</details>
<details>
<summary><h3>C. Siklus Subkritik vs Siklus Superkritik pada Diagram T-s</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan profil perpindahan kalor antara pendidihan isotermal subkritik dan pemanasan fasa tunggal bertekanan di atas titik kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan keunggulan termodinamika siklus ORC superkritik dalam meminimalkan perbedaan suhu rata-rata di penukar kalor primer.</p>
<h4>Poin bahasan</h4>
<p>Kendala pendidihan isotermal (flat boiling plateau) di siklus subkritik yang membatasi suhu brine keluar; profil kurva pemanasan halus di atas tekanan kritis P_crit yang mengikuti garis pendinginan brine lebih rapat.</p>
<h4>Definisi &amp; notasi</h4>
<p>P_crit, T_crit = tekanan dan suhu kritis fluida kerja; P_r = P_max / P_crit = rasio tekanan tereduksi (P_r &gt.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan P_operasi dengan P_crit fluida kerja. 2) Untuk siklus superkritik (P_max &gt; P_crit), integrasikan atau diskritisasikan profil entalpi-suhu Q(T) sepanjang penukar kalor karena c_p fluida kerja bervariasi tajam di dekat titik pseudokritis. 3) Hitung kerja pompa dengan integrasi ∫v dP karena asumsi cairan tak termampatkan mulai menyimpang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Fluida kerja R245fa memiliki T_crit = 154,01 °C dan P_crit = 3,651 MPa. Untuk brine masuk pada 175 °C, siklus subkritik pada 2,0 MPa (T_sat = 121,8 °C) meninggalkan celah suhu besar antara brine dan fase uap. Latihan: identifikasi apakah isopentana (P_crit = 3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan persamaan keadaan multiparameter Helmholtz secara numerik; data properti dapat diambil dari NIST REFPROP atau CoolProp.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan arsitektur dasar Subbab 7.B dengan analisis titik jepit penukar kalor pada Subbab 7.D.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus pendekatan pompa v₁·ΔP dengan v₁ tetap di siklus superkritik bertekanan sangat tinggi yang menghasilkan kesalahan perhitungan kerja pompa.</p>
<p><strong>Sumber:</strong> Bahaa Saleh et al., Working Fluids for Low-Temperature Organic Rankine Cycles, Energy Vol. 32 (2007), 1210–1221; F. Heberle & D. Brüggemann, Exergy Based Fluid Selection for a Geothermal Organic Rankine Cycle, Appl. Therm. Eng. Vol. 30 (2010).</p>
</details>
<details>
<summary><h3>D. Analisis Titik Jepit (Pinch Point) pada Penukar Kalor Primer</h3></summary>
<p><strong>Catatan:</strong> Memeriksa posisi perbedaan suhu minimum antara aliran brine panas dan fluida kerja organik dalam preheater-evaporator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan letak titik jepit (pinch point) dan menggunakannya untuk membatasi suhu penguapan maksimum serta laju alir fluida kerja.</p>
<h4>Poin bahasan</h4>
<p>Definisi ΔT_pp (pinch-point temperature difference) lazimnya 5–10 °C; lokasi khas titik jepit di siklus subkritik di awal zona penguapan (keadaan cairan jenuh fluida kerja).</p>
<h4>Definisi &amp; notasi</h4>
<p>ΔT_pp = selisih suhu minimum antara brine dan fluida kerja (K atau °C); T_bp = suhu brine pada titik jepit (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan ΔT_pp minimum (misalnya 5 °C). 2) Pada titik cairan jenuh fluida kerja (h_f,wf), suhu brine wajib memenuhi T_bp = T_evap + ΔT_pp.</p>
<h4>Contoh &amp; latihan</h4>
<p>Brine ṁ_brine = 50 kg/s (c_p = 4,25 kJ/kg·K) masuk pada T_geo,in = 150 °C untuk menguapkan isobutana pada T_evap = 100 °C (h_f,wf = 463 kJ/kg, h_g,wf = 673 kJ/kg, dan h₂ = 285 kJ/kg). Latihan: periksa apakah ΔT pada ujung masuk (150 °C vs 100 °C) dan ujung keluar (72.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan kapasitas panas spesifik brine dan cairan organik konstan dalam tiap segmen diskret.</p>
<h4>Keterkaitan</h4>
<p>Menjadi batasan desain termal yang langsung memengaruhi efektivitas recuperator pada Subbab 7.E dan pemilihan fluida di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung neraca kalor total dari T_geo,in hingga T_geo,out tanpa mengecek titik jepit internal hingga kurva suhu brine dan fluida kerja saling berpotongan di tengah penukar kalor.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.2 & §8.5); Sylvain Quoilin et al., Renew. Sustain. Energy Rev. Vol. 22 (2013), 168–186.</p>
</details>
<details>
<summary><h3>E. Peran Recuperator Internal terhadap Efisiensi Termal ORC</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemasangan penukar kalor regeneratif internal untuk memulihkan panas sisa uap superheated keluar turbin pada fluida kering.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung peningkatan efisiensi termal ORC akibat penambahan recuperator dan menganalisis dampaknya pada suhu injeksi brine.</p>
<h4>Poin bahasan</h4>
<p>Fenomena fluida kerja kering (dry fluid) yang keluar dari turbin masih dalam fase uap panas lanjut (superheated); pemanfaatan uap keluar turbin (titik 4) untuk memanaskan awal cairan bertekanan tinggi keluar pompa (titik 2) sebelum masuk preheater.</p>
<h4>Definisi &amp; notasi</h4>
<p>ε_rec = efektivitas recuperator (lazimnya 0,75–0,85); T_4 = suhu keluar turbin (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung entalpi ideal pertukaran panas maksimum pada recuperator atau gunakan efektivitas suhu/entalpi: h_2' = h_2 + ε_rec(h_4 − h(T_2, P_cond)). 2) Dari neraca energi recuperator adiabatik: h_4' = h_4 − (h_2' − h_2). 3) Hitung efisiensi termal baru: η_th,rec = w_net / (h₃ − h_2').</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada contoh Subbab 7.B (h₂ = 287,2 kJ/kg pada 36 °C; h₃ = 487,2 kJ/kg; h₄ = 434,2 kJ/kg pada 72 °C; w_net = 50,8 kJ/kg), tanpa recuperator η_th = 50,8 / (487,2 − 287,2) = 25,4% (terhadap kalor masuk siklus). Latihan: evaluasi dampak kenaikan h_2' atas suhu keluar brine T_geo.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan tekanan sisi uap bertekanan rendah dalam recuperator yang sedikit mengurangi rasio ekspansi turbin.</p>
<h4>Keterkaitan</h4>
<p>Menutup dasar termodinamika ORC Bab 7 dan menjelaskan mengapa sifat kurva saturasi fluida kering di Bab 8 sangat menentukan perlunya recuperator.</p>
<h4>Kesalahan umum</h4>
<p>Memasang recuperator tanpa mengecek batas suhu brine injeksi, padahal pada sumber panas yang tidak dibatasi silika, menaikkan T_geo,out justru mengurangi total panas yang diekstrak dari sumur.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.4); Costante M. Invernizzi, Closed Power Cycles: Thermodynamic Fundamentals and Applications, Springer (2013), Bab 4.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Pemilihan Fluida Kerja (Working Fluid) pada Siklus Biner</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada klasifikasi termodinamika fluida kerja organik, sifat fisik fluida kandidat, kriteria lingkungan-keselamatan, dan campuran zeotropik, bukan fluida amonia-air siklus Kalina (Bab 9).</p>
<details>
<summary><h3>A. Klasifikasi Wet, Isentropic, dan Dry Fluids dari Kemiringan Kurva Saturasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hubungan antara kemiringan garis uap jenuh pada diagram T-s (dT/ds) dan perilaku ekspansi dalam turbin ORC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengklasifikasikan fluida kerja ke dalam tipe wet, isentropic, atau dry serta menentukan kebutuhan superheating atau recuperator bagi tiap tipe.</p>
<h4>Poin bahasan</h4>
<p>Makna tanda turunan (dT/ds)_sat pada kurva uap jenuh: negatif (wet fluid seperti air dan amonia), mendekati tak hingga/vertikal (isentropic fluid seperti R11 dan R134a mendekati zona tertentu), dan positif (dry fluid seperti isopentana, n-pentana, siloksan); implikasi atas erosi tetesan cair di sudu turbin.</p>
<h4>Definisi &amp; notasi</h4>
<p>ξ = (ds/dT)_sat pada kurva uap jenuh (kJ/kg·K²); wet fluid jika ξ &lt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi tanda (ds/dT) sepanjang kurva uap jenuh pada rentang suhu operasi T_cond hingga T_evap. 2) Untuk wet fluid (ξ &lt; 0), pastikan kondisi masuk turbin cukup superheated agar titik keluar turbin tetap memiliki kualitas x₄ ≥ 0,90. 3) Untuk dry fluid (ξ &gt; 0), ekspansi dari uap jenuh kering otomatis berakhir di daerah superheated hingga aman dari erosi tetesan dan ideal dipasangkan dengan recuperator.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan dua fluida saat berekspansi isentropik dari uap jenuh T_evap = 120 °C ke T_cond = 40 °C: untuk air (wet fluid, s_g(120 °C) = 7,13 kJ/kg·K; s_g(40 °C) = 8,26 kJ/kg·K), karena s_g(120) &lt; s_g(40), titik keluar jatuh dalam kubah basah (x ≈ 0,85). Latihan: tentukan tipe fluida jika diketahui s_g(110 °C) = 1.</p>
<h4>Batas Cakupan</h4>
<p>Beberapa fluida dapat berganti perilaku antara rentang suhu rendah dan dekat titik kritis; evaluasi harus dilakukan pada rentang suhu kerja aktual.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan dasar fisik mengapa fluida kering mendominasi aplikasi ORC geotermal dibandingkan fluida basah setelah pembahasan recuperator di Subbab 7.E.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan superheating berlebihan pada dry fluid dengan harapan menaikkan efisiensi, padahal justru memperbesar beban kondensor dan memperkecil efisiensi eksergi.</p>
<p><strong>Sumber:</strong> Piero Colonna et al., ASME J. Eng. Gas Turbines Power Vol. 137 (2015); Costante M. Invernizzi, Closed Power Cycles, Springer (2013), Bab 3.</p>
</details>
<details>
<summary><h3>B. Sifat Termofisika dan Titik Kritis Fluida Kerja Geotermal Populer</h3></summary>
<p><strong>Catatan:</strong> Memeriksa data termofisika fluida kerja komersial utama (alkana rantai pendek dan hidrofluorokarbon/HFO) yang digunakan di PLTP biner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan suhu kritis, tekanan kritis, berat molekul, dan tekanan kondensasi dari kandidat fluida kerja ORC.</p>
<h4>Poin bahasan</h4>
<p>Parameter kritis hidrokarbon: propana (T_crit = 96,7 °C, P_crit = 4,25 MPa), isobutana (T_crit = 134,7 °C, P_crit = 3,63 MPa), n-butana (T_crit = 152,0 °C, P_crit = 3,80 MPa), isopentana (T_crit = 187,2 °C, P_crit = 3,38 MPa), n-pentana (T_crit = 196,6 °C, P_crit = 3,37 MPa); parameter refrigeran sintetis: R134a (101,1 °C, 4,06 MPa), R245fa (154,0 °C, 3,65 MPa), R1233zd(E) (166,5 °C, 3,62 MPa).</p>
<h4>Definisi &amp; notasi</h4>
<p>T_crit = suhu kritis (°C); P_crit = tekanan kritis (MPa).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa bahwa tekanan kondensasi pada T_cond (~35–40 °C) masih sedikit di atas tekanan atmosfer (&gt;0,1 MPa) agar udara tidak bocor masuk sistem (atau rancang bejana vakum bila memakai pentana). 2) Pilih fluida dengan T_crit di sekitar 0,85–1,05 kali suhu brine masuk (dalam skala Kelvin) untuk siklus subkritik optimum, atau T_crit sedikit di bawah T_geo,in untuk siklus superkritik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sumber brine bersuhu T_geo,in = 140 °C (413,15 K) akan dirancang dengan siklus subkritik dan kondensor pada 35 °C. Jika memilih n-pentana (T_nbp = 36,1 °C), tekanan kondensor pada 35 °C berada di bawah 1 atm (~98 kPa) hingga rawan kebocoran udara. Latihan: bandingkan rasio tekanan ekspansi (P_evap/P_cond) antara isobutana dan R245fa pada rentang suhu kerja 35–110 °C.</p>
<h4>Batas Cakupan</h4>
<p>Sifat stabilitas termal di atas 250 °C (untuk siloksan atau toluena) tidak menjadi fokus karena suhu brine geotermal biner umumnya di bawah 200 °C.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan data numerik bagi penyaringan aspek lingkungan-keselamatan pada Subbab 8.C dan pencocokan profil suhu di Subbab 8.D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih fluida dengan titik didih normal terlalu tinggi (misalnya heksana, T_nbp = 68,7 °C) untuk kondensor 35 °C hingga kondensor harus beroperasi di kevakuman dalam dan volume uap keluar turbin membengkak.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.3); Bahaa Saleh et al., Energy Vol. 32 (2007), 1210–1221.</p>
</details>
<details>
<summary><h3>C. Kriteria Lingkungan (ODP, GWP) dan Keselamatan ASHRAE</h3></summary>
<p><strong>Catatan:</strong> Memeriksa batasan regulasi lingkungan global serta klasifikasi toksisitas dan kemudahan terbakar fluida kerja ORC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyaring fluida kerja berdasarkan nilai ODP, GWP, batas stabilitas termal, serta kode keselamatan ASHRAE Standard 34.</p>
<h4>Poin bahasan</h4>
<p>Penghapusan fluida perusak ozon (ODP &gt; 0, seperti R11, R12, R114, R123) oleh Protokol Montreal.</p>
<h4>Definisi &amp; notasi</h4>
<p>ODP = Ozone Depletion Potential (relatif atas R11 = 1); GWP₁₀₀ = Global Warming Potential horizon 100 tahun (relatif atas CO₂ = 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan filter keras: ODP = 0. 2) Evaluasi GWP atas regulasi lokal dan target jejak karbon pembangkit (hitung dampak kebocoran tahunan 1–3% massa inventori fluida). 3) Jika memilih fluida kelas A3 (isopentana, n-pentana, isobutana), wajibkan desain zona tahan ledak (ATEX/NEC Class I Div 1/2), detektor gas hidrokarbon, dan sistem pemadam api otomatis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah PLTP biner berkapasitas 10 MW menyimpan inventori fluida kerja 45.000 kg dengan laju kebocoran tahunan 1,5% (675 kg/tahun). Jika memakai R245fa (GWP = 858, kelas B1), emisi setara karbon tahunannya adalah 675 × 858 / 1.000 = 579,15 ton CO₂-eq/tahun. Latihan: hitung pengurangan ton CO₂-eq selama 25 tahun operasi jika beralih dari R245fa ke R1233zd(E).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas prosedur sertifikasi keselamatan kebakaran fasilitas industri secara detail hukum.</p>
<h4>Keterkaitan</h4>
<p>Menyaring daftar fluida kandidat dari Subbab 8.B sebelum dilakukan optimasi profil suhu penukar kalor di Subbab 8.D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih R245fa untuk proyek baru jangka panjang tanpa mempertimbangkan jadwal phase-down HFC di pasar internasional yang dapat melambungkan harga pengisian ulang fluida.</p>
<p><strong>Sumber:</strong> ASHRAE Standard 34, Designation and Safety Classification of Refrigerants (2022); J. M. Calm & G. C. Hourahan, Physical, Safety, and Environmental Data for Current and Alternative Refrigerants, Refrigeration Science and Technology (2011).</p>
</details>
<details>
<summary><h3>D. Pencocokan Profil Suhu Brine terhadap Kurva Pemanasan Fluida Kerja</h3></summary>
<p><strong>Catatan:</strong> Memeriksa teknik meminimalkan kehilangan eksergi pada penukar kalor dengan menyelaraskan kapasitas panas dan suhu penguapan fluida kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menganalisis profil suhu Q-T penukar kalor primer guna memilih fluida dan tekanan penguapan yang menghasilkan kehancuran eksergi terkecil.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan kurva pendinginan brine (garis lurus miring) dengan kurva pemanasan fluida murni subkritik (patah di titik gelembung); cara mengecilkan rata-rata beda suhu logaritmik tanpa membuat luas penukar kalor membengkak tak ekonomis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ja = bilangan Jakob = c_p,l · (T_evap − T_cond) / h_fg; İ_HX = kehancuran eksergi pada penukar kalor primer (kW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bagi penukar kalor menjadi zona preheater dan evaporator pada diagram Q-T. 2) Hitung laju kehancuran eksergi total penukar kalor: İ_HX = T₀ · [ṁ_wf(s₃ − s₂) − ṁ_brine(s_geo,in − s_geo,out)]. 3) Variasikan fluida kerja dan P_evap untuk mencari titik minimum rasio İ_HX / Q̇_in sambil menjaga ΔT_pp ≥ 5 °C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada brine masuk 160 °C dan keluar 75 °C (Q̇_in = 18.000 kW), fluida A memiliki entalpi penguapan sangat besar pada 110 °C hingga ΔT_rata = 28 °C dan produksi entropi penukar kalor ΔṠ_HX = 3,45 kW/K. Latihan: jelaskan mengapa fluida bertekanan kritis sedikit di bawah suhu brine mampu menekan İ_HX lebih jauh.</p>
<h4>Batas Cakupan</h4>
<p>Analisis berfokus pada pencocokan termodinamika 1-D tanpa memperhitungkan variasi koefisien perpindahan panas konvektif h_conv tiap fluida.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan keterbatasan fluida murni pada diagram Q-T dan membuka motivasi penggunaan campuran zeotropik pada Subbab 8.E.</p>
<h4>Kesalahan umum</h4>
<p>Memilih tekanan penguapan setinggi mungkin tanpa melihat efeknya atas penyempitan suhu keluar brine (T_geo,out naik), yang justru mengurangi total daya listrik yang dihasilkan.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.3–8.5); Sylvain Quoilin et al., Energy Vol. 36 (2011), Thermodynamic and Economic Optimization of ORC.</p>
</details>
<details>
<summary><h3>E. Penggunaan Campuran Zeotropik untuk Mengurangi Ireversibilitas</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemanfaatan campuran dua fluida organik dengan titik didih berbeda agar terjadi peluncuran suhu (temperature glide) saat menguap dan mengembun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan mekanisme luncuran suhu (temperature glide) pada campuran zeotropik dan menghitung dampaknya pada titik jepit evaporator dan kondensor.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan campuran azeotropik (menguap pada suhu konstan) dan campuran zeotropik seperti isobutana/isopentana atau pentana/heksana; luncuran suhu (temperature glide) pada tekanan konstan antara titik gelembung (bubble point) dan titik embun (dew point).</p>
<h4>Definisi &amp; notasi</h4>
<p>ΔT_glide = T_dew − T_bubble pada tekanan tetap (K atau °C); fraksi massa campuran = w₁ / w₂ (misalnya 70% isobutana / 30% isopentana).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan T_bubble dan T_dew campuran pada P_evap dan P_cond. 2) Hitung luncuran suhu ΔT_glide,evap = T_dew,evap − T_bubble,evap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Air pendingin di kondensor naik suhunya dari 25 °C menjadi 35 °C (ΔT_cool = 10 °C). Jika dipakai fluida murni isobutana yang mengembun isotermal pada 40 °C, ΔT ujung masuk hanya 5 °C sementara ujung keluar 15 °C. Latihan: identifikasi kendala perpindahan panas utama yang terjadi ketika komponen lebih volatil menguap lebih dulu dalam evaporator.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi perpindahan massa difusi antar fasa pada penukar kalor pelat untuk campuran multi-komponen.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan fluida kerja organik Bab 8 dan mengantarkan secara alamiah ke campuran biner anorganik amonia-air di siklus Kalina di Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memilih campuran zeotropik dengan ΔT_glide jauh melebihi kenaikan suhu media pendingin hingga suhu bubble point jatuh terlalu rendah dan memperbesar ukuran kondensor.</p>
<p><strong>Sumber:</strong> F. Heberle, M. Preißinger, & D. Brüggemann, Zeotropic Mixtures as Working Fluids in Organic Rankine Cycles for Low-Enthalpy Geothermal Resources, Renewable Energy Vol. 37 (2012); R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 8 (§8.4).</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Siklus Kalina dan Siklus Biner Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada arsitektur siklus Kalina berbasis amonia-air, siklus ORC dua tingkat tekanan (dual-pressure), dan perbandingan kinerjanya atas ORC standar.</p>
<details>
<summary><h3>A. Prinsip Campuran Amonia-Air dan Pendidihan Non-Isotermal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sifat termodinamika larutan amonia-air (NH₃-H₂O) yang menjadi dasar siklus Kalina.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan keunggulan termodinamika pasangan amonia-air dalam menyesuaikan profil suhu brine dan memisahkan uap kaya amonia.</p>
<h4>Poin bahasan</h4>
<p>Sifat kelarutan sempurna NH₃ dalam H₂O dan berat molekul keduanya yang hampir mirip (17,03 vs 18,02 kg/kmol) hingga memungkinkan pemakaian turbin uap konvensional; pendidihan non-isotermal dengan rentang luncuran suhu lebar.</p>
<h4>Definisi &amp; notasi</h4>
<p>X_NH3 = fraksi massa amonia dalam campuran NH₃-H₂O (kg NH₃ / kg campuran); komposisi dasar (basic solution) vs komposisi kerja (working solution).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan neraca massa total dan neraca massa komponen amonia pada setiap pencampur atau pemisah: ṁ_1 + ṁ_2 = ṁ_3 dan ṁ_1·X_1 + ṁ_2·X_2 = ṁ_3·X_3. 2) Gunakan diagram entalpi-komposisi (h-X) atau korelasi termodinamika NH₃-H₂O guna menentukan entalpi fasa cair jenuh dan uap jenuh pada (P, T, X).</p>
<h4>Contoh &amp; latihan</h4>
<p>Aliran larutan dasar ṁ_1 = 20 kg/s dengan fraksi amonia X_1 = 0,45 dicampur dengan aliran uap kaya amonia ṁ_2 = 30 kg/s berkadar X_2 = 0,95. Latihan: hitung laju aliran massa lemah (weak solution) yang harus dikembalikan jika separator memisahkan aliran 50 kg/s (X = 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas diagram fase NH₃-H₂O pada tekanan di atas 10 MPa maupun aplikasi di siklus pendinginan absorpsi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar fluida campuran yang digunakan dalam konfigurasi siklus Kalina KCS-11 dan KCS-34 pada Subbab 9.B.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pipa penukar kalor berbahan kuningan atau tembaga (Cu) di sistem amonia-air yang menyebabkan korosi cepat dan keruntuhan tabung penukar panas.</p>
<p><strong>Sumber:</strong> Alexander I. Kalina, Combined Cycle System with Novel Bottoming Cycle, ASME J. Eng. Gas Turbines Power Vol. 106 (1984); R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.4).</p>
</details>
<details>
<summary><h3>B. Varian Siklus Kalina Geotermal: KCS-11 dan KCS-34</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dua konfigurasi siklus Kalina yang paling banyak diterapkan pada PLTP geotermal suhu rendah hingga sedang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan alur kerja siklus Kalina KCS-11 (suhu sedang) dan KCS-34 (suhu rendah, seperti di Husavik Islandia) beserta peranan tiap alatnya.</p>
<h4>Poin bahasan</h4>
<p>Kalina Cycle System 11 (KCS-11) untuk sumber 120–200 °C dengan separator di hulu turbin dan dua tahap pemulihan panas; Kalina Cycle System 34 (KCS-34) untuk sumber &lt;120 °C memakai dua recuperator suhu tinggi (HTR) dan suhu rendah (LTR) serta separator setelah ekspansi parsial atau sebelum turbin.</p>
<h4>Definisi &amp; notasi</h4>
<p>KCS-11 = Kalina Cycle System 11; KCS-34 = Kalina Cycle System 34.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pada KCS-34, pisahkan campuran dua fasa setelah evaporator di separator: uap kaya amonia (X_v ≈ 0,90–0,95) masuk turbin, sementara cairan lemah (X_l ≈ 0,40–0,50) melepas panas di HTR ke aliran masuk evaporator. 2) Campurkan kembali cairan lemah dari HTR dengan uap keluar turbin sebelum masuk LTR dan kondensor-absorber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sebuah unit KCS-34 bersumber air 121 °C (ṁ_geo = 90 kg/s, seperti pola operasi Husavik), campuran dasar X = 0,82 dipanaskan hingga kondisi dua fasa lalu dipisah di separator menghasilkan 72% fraksi uap kaya amonia (X_v = 0,93) ke turbin dan 28% cairan lemah (X_l = 0,537) ke HTR. Latihan: verifikasi neraca massa amonia: 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas varian KCS-1 atau KCS-6 yang dirancang untuk gas buang turbin gas bersuhu &gt;500 °C.</p>
<h4>Keterkaitan</h4>
<p>Mengimplementasikan prinsip campuran Subbab 9.A dan menuntut analisis peran komponen separator-absorber di Subbab 9.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira siklus Kalina KCS-34 tidak membutuhkan kondensor bertekanan cukup tinggi padahal amonia murni di suhu kondensor tropis (35 °C) memiliki tekanan uap jenuh sekitar 1,35 MPa.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.4); H. A. Mlcak, Design and Start-Up of the 2 MW Kalina Cycle Orkuveita Husavikur Geothermal Power Plant in Iceland, GRC Transactions Vol. 26 (2002).</p>
</details>
<details>
<summary><h3>C. Peran Separator, Recuperator, dan Absorber pada Siklus Kalina</h3></summary>
<p><strong>Catatan:</strong> Memeriksa fungsi termodinamika komponen tambahan di siklus Kalina yang tidak dijumpai di siklus ORC sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menelusuri aliran energi dan komposisi pada separator, HTR, LTR, dan absorber dalam siklus Kalina.</p>
<h4>Poin bahasan</h4>
<p>Fungsi separator mengarahkan uap berentalpi dan berkadar amonia tinggi ke turbin agar rasio ekspansi tinggi dan bebas kelembapan air di sudu akhir; peran HTR memanfaatkan panas sensibel cairan lemah untuk preheating.</p>
<h4>Definisi &amp; notasi</h4>
<p>ṁ_v, ṁ_l = laju massa uap kaya dan cairan lemah keluar separator (kg/s); Q̇_HTR, Q̇_LTR = laju perpindahan kalor recuperator suhu tinggi dan rendah (kW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Neraca energi HTR: ṁ_l(h_l,in − h_l,out) = ṁ_total(h_evap,in − h_LTR,out). 2) Neraca pencampuran sebelum LTR: ṁ_v·h_turb,out + ṁ_l·h_l,out = ṁ_total·h_mix.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam siklus KCS-34 dengan ṁ_total = 30 kg/s, separator menghasilkan ṁ_v = 21 kg/s ke turbin (keluar pada h_turb,out = 1.480 kJ/kg) dan ṁ_l = 9 kg/s cairan lemah (masuk HTR pada 480 kJ/kg dan keluar pada 310 kJ/kg). Latihan: jika di LTR entalpi campuran turun ke 950 kJ/kg dan keluar kondensor pada 180 kJ/kg.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas mekanika penyegelan poros turbin amonia maupun sistem penangkap kebocoran gas amonia (scrubber air).</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan rincian komponen KCS-11/KCS-34 (Subbab 9.B) sebagai pembanding langsung atas kompleksitas siklus ORC dua tekanan pada Subbab 9.D.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan bahwa proses pencampuran uap amonia dan air di absorber melepaskan panas pelarutan yang cukup besar hingga wajib didinginkan secara efektif di kondensor.</p>
<p><strong>Sumber:</strong> O. Arslan, Exergoeconomic Evaluation of Electricity Generation by the Medium Temperature Geothermal Resources Using a Kalina Cycle: Simav Case Study, Int. J. Thermal Sciences Vol. 49 (2010); R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 8.</p>
</details>
<details>
<summary><h3>D. Siklus ORC Dua Tingkat Tekanan (Dual-Pressure ORC)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa alternatif peningkatan kinerja ORC tanpa memakai amonia-air dengan membagi penguapan fluida organik menjadi dua tekanan berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang alur termodinamika siklus dual-pressure ORC dan menghitung peningkatan efisiensi ekserginya dibanding single-pressure ORC.</p>
<h4>Poin bahasan</h4>
<p>Konsep dua level tekanan penguapan (P_HP dan P_LP) untuk mendekati profil pendinginan brine secara bertingkat; konfigurasi dua pompa, dua preheater-evaporator, serta dua turbin (atau turbin dual-admission).</p>
<h4>Definisi &amp; notasi</h4>
<p>P_HP, P_LP = tekanan penguapan tingkat tinggi dan rendah (MPa); ṁ_wf,HP, ṁ_wf,LP = laju massa fluida kerja pada tiap loop (kg/s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Alirkan seluruh brine terlebih dahulu ke evaporator-preheater HP (suhu brine turun dari T_geo,in ke T_mid). 2) Alirkan brine bersuhu T_mid ke evaporator-preheater LP hingga suhu injeksi T_geo,out. 3) Hitung laju alir ṁ_wf,HP dari neraca kalor zona HP dan ṁ_wf,LP dari neraca zona LP. 4) Jumlahkan daya bersih kedua tingkat: Ẇ_net = Ẇ_t,HP + Ẇ_t,LP − Ẇ_p,HP − Ẇ_p,LP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Brine ṁ_brine = 100 kg/s (c_p = 4,30 kJ/kg·K) masuk pada 175 °C dan keluar pada 75 °C (Q̇_total = 43.000 kW). Latihan: hitung persen kenaikan daya dual-pressure ORC atas single-pressure ORC pada contoh tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan kedua tingkat memakai fluida kerja organik yang sama; konfigurasi dua fluida berbeda (cascade ORC) dibahas secara konseptual sebagai pengembangan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pesaing utama siklus Kalina dalam memaksimalkan efisiensi siklus biner dan langsung dibandingkan pada Subbab 9.E.</p>
<h4>Kesalahan umum</h4>
<p>Memilih suhu antara T_mid terlalu dekat dengan T_geo,in hingga fraksi kalor di loop HP terlalu kecil dan tidak sebanding dengan biaya turbin serta pompa HP.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.4); F. Velez et al., A Technical, Economical and Market Review of Organic Rankine Cycles for the Conversion of Low-Grade Heat for Power Generation, Renew. Sustain. Energy Rev. Vol. 16 (2012).</p>
</details>
<details>
<summary><h3>E. Perbandingan Kinerja, Kompleksitas, dan Biaya Modal ORC vs Kalina</h3></summary>
<p><strong>Catatan:</strong> Memeriksa evaluasi menyeluruh antara siklus ORC (single/dual-pressure) dan siklus Kalina dalam konteks aplikasi pembangkit geotermal komersial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan keunggulan dan kelemahan siklus Kalina dibanding dual-pressure ORC dari sisi efisiensi, tekanan operasi, biaya, dan keandalan.</p>
<h4>Poin bahasan</h4>
<p>Klaim awal keunggulan efisiensi Kalina (+15–25% atas ORC dasar) menyusut menjadi hanya 0–5% ketika dibandingkan secara adil dengan dual-pressure atau supercritical ORC pada suhu kondensor tropis; tekanan kerja amonia-air yang lebih tinggi (&gt;3 MPa) menaikkan ketebalan dinding penukar kalor.</p>
<h4>Definisi &amp; notasi</h4>
<p>η_II = efisiensi hukum kedua; CAPEX = Capital Expenditure ($/kW terpasang).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan dua siklus pada kondisi batas identik: T_geo,in, T_geo,out minimum (kendala silika), suhu air/udara pendingin T_cool, dan ΔT_pp penukar kalor sama. 2) Hitung selisih daya bersih ΔẆ_net dan rasio luas total penukar kalor UA_Kalina / UA_ORC. 3) Evaluasi apakah tambahan daya mampu menutupi biaya tambahan peralatan distilasi dan pompa tekanan tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Studi perbandingan pada sumber brine 150 °C dengan suhu pendingin udara 25 °C (iklim tropis Indonesia) menunjukkan: ORC single-pressure memberi efisiensi eksergi η_u = 34%, dual-pressure ORC memberi η_u = 41%, dan Kalina KCS-11 memberi η_u = 42%. Latihan: sebutkan dua kondisi lingkungan di mana siklus Kalina lebih unggul daripada ORC (misalnya suhu air pendingin sangat dingin &lt; 5 °C di wilayah sub-arktik).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas aspek negosiasi lisensi paten teknologi Kalina secara hukum komersial.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan siklus biner murni Bab 9 dan membuka integrasi antara siklus flash dan siklus biner pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan efisiensi siklus Kalina yang dihitung pada suhu pendingin 5 °C dengan data ORC pada suhu pendingin 30 °C hingga menarik kesimpulan keunggulan yang bias.</p>
<p><strong>Sumber:</strong> Ronald DiPippo, Second Law Assessment of Binary Plants Generating Power from Low-Temperature Geothermal Fluids, Geothermics Vol. 33 (2004); S. Ogriseck, Integration of Kalina Cycle in a Combined Heat and Power Plant, Appl. Therm. Eng. Vol. 29 (2009).</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Sistem Hibrida Flash-Binary dan Integrasi Energi</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada kombinasi siklus flash dengan siklus biner (integrated flash-binary & bottoming ORC), hibridisasi geotermal-surya, serta kogenerasi CHP.</p>
<details>
<summary><h3>A. Konfigurasi Integrated Flash-Binary dengan Bottoming ORC pada Brine</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggabungan pembangkit flash konvensional dengan unit siklus biner ORC yang memanfaatkan panas sensibel brine sisa separator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun neraca energi dan menghitung tambahan daya dari unit bottoming ORC yang dipasang pada aliran brine keluar separator flash.</p>
<h4>Poin bahasan</h4>
<p>Pemanfaatan panas sensibel brine State 5 (misalnya 155–180 °C) tanpa menurunkan tekanannya ke flasher kedua hingga risiko flashing silika dan kehilangan tekanan injeksi dapat ditekan; isolasi brine dalam penukar kalor tertutup ORC.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ẇ_flash = daya unit turbin uap flash (kW); Ẇ_bottom = daya unit bottoming ORC (kW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung daya turbin uap flash Ẇ_flash seperti pada Bab 4. 2) Hitung laju kalor tersedia dari brine keluar separator: Q̇_brine = ṁ_brine · c_p · (T_brine,in − T_brine,inj), dengan menjaga T_brine,inj ≥ T_min,SiO2 atau memakai modifikasi pH. 3) Hitung daya unit bottoming ORC: Ẇ_bottom = η_ORC · Q̇_brine. 4) Total daya hibrida: Ẇ_total = Ẇ_flash + Ẇ_bottom.</p>
<h4>Contoh &amp; latihan</h4>
<p>PLTP single-flash memproduksi uap untuk turbin Ẇ_flash = 25.000 kW dan membuang brine ṁ_brine = 180 kg/s pada T_brine,in = 165 °C (c_p = 4,34 kJ/kg·K). Latihan: hitung total daya jika unit bottoming dibatasi hanya boleh mendinginkan brine sampai 120 °C akibat kendala silika.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tata letak perpipaan retrofit di lahan pembangkit maupun dampak tekanan balik pada pompa injeksi secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aliran brine sisa Bab 4 dengan teknologi ORC Bab 7–8 dan menjadi bagian dari sistem kombinasi penuh pada Subbab 10.B.</p>
<h4>Kesalahan umum</h4>
<p>Mendinginkan brine di bottoming ORC terlalu jauh di bawah batas kelarutan silika amorf hingga tabung evaporator ORC tersumbat kerak kaca silika yang sangat sulit dibersihkan.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 9 (§9.3–9.4); M. Yari, Exergetic Analysis of Various Types of Geothermal Power Plants, Renewable Energy Vol. 35 (2010).</p>
</details>
<details>
<summary><h3>B. Pemanfaatan Uap Tekanan Rendah dan Brine Secara Simultan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa arsitektur Geothermal Combined Cycle Unit (GCCU) di mana unit biner menyerap panas baik dari brine maupun uap buang turbin uap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan skema Geothermal Combined Cycle Unit (GCCU) di mana turbin uap back-pressure langsung mengumpankan uap buangnya ke evaporator ORC.</p>
<h4>Poin bahasan</h4>
<p>Konsep GCCU (seperti teknologi Ormat): uap dari separator masuk ke turbin uap back-pressure (tekanan keluar sedikit di atas atmosfer, ~1,1–1,5 bar), lalu uap buangnya masuk ke vaporizer unit ORC tingkat 1 untuk menguapkan fluida organik sementara brine separator menguapkan fluida organik di unit ORC tingkat 2 atau preheater; eliminasi kondensor vakum air-uap dan pengurangan konsumsi air pendingin jika memakai ACC.</p>
<h4>Definisi &amp; notasi</h4>
<p>P_bp = tekanan keluar turbin uap back-pressure (kPa); T_bp = suhu kondensasi uap dalam vaporizer ORC (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung daya turbin uap back-pressure: Ẇ_st = ṁ_uap · (h_sep − h_bp). 2) Hitung kalor laten kondensasi uap buang pada vaporizer OEC: Q̇_vap = ṁ_uap · (h_bp − h_f,bp). 3) Hitung kalor sensibel brine pada preheater/vaporizer brine: Q̇_br = ṁ_brine · c_p · (T_sep − T_inj). 4) Jumlahkan daya kedua unit ORC dan turbin uap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Separator menghasilkan ṁ_uap = 45 kg/s uap jenuh pada 0,8 MPa (h_sep = 2.769,1 kJ/kg) dan ṁ_brine = 135 kg/s pada 170,4 °C. Latihan: hitung total daya yang hilang jika uap buang 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kontrol penyamaan tekanan ketika laju alir NCG tinggi terakumulasi di sisi uap vaporizer ORC (memerlukan venting NCG kontinu).</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar teoretis langsung bagi studi kasus PLTP Sarulla pada Subbab 10.C dan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan NCG dari uap buang menumpuk dalam vaporizer ORC tanpa saluran venting hingga menurunkan koefisien perpindahan panas kondensasi secara drastis.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 9 (§9.3–9.4); L. Bronicki, Innovative Geothermal Power Plants: Fifteen Years of Experience, Proc. WGC (2000).</p>
</details>
<details>
<summary><h3>C. Studi Konsep Siklus Kombinasi (Pola PLTP Sarulla)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerapan nyata konsep GCCU pada proyek pembangkit panas bumi kombinasi berkapasitas ratusan megawatt seperti di Sarulla, Sumatera Utara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menganalisis keunggulan integrasi antara steam turbine dan bottoming/condensing ORC pada skala proyek 3 × 110 MW di Indonesia.</p>
<h4>Poin bahasan</h4>
<p>Arsitektur setiap unit 110 MW (total 330 MW) yang menggabungkan turbin uap back-pressure dengan unit-unit OEC (Organic Energy Converter); pemanfaatan sekaligus uap bertekanan tinggi dan brine panas secara efisien tanpa membuang brine bersuhu tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unit GCCU 110 MW = 1 turbin uap back-pressure + beberapa modul OEC kondensasi uap dan brine; kapasitas total lapangan = 330 MW (3 unit × 110 MW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi pembagian beban antara turbin uap back-pressure (~55–65 MW per blok) dan modul-modul OEC (~45–55 MW per blok). 2) Hitung efisiensi pemanfaatan keseluruhan: η_u,GCCU = (Ẇ_st + Σ Ẇ_OEC) / Ė_geo,total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada satu blok GCCU berkapasitas 110 MW bersih (pola Sarulla), turbin uap back-pressure menghasilkan sekitar 60 MW dengan mengumpankan uap buangnya ke dua atau lebih modul OEC yang menghasilkan ~32 MW, sementara brine panas menggerakkan modul OEC brine menghasilkan ~18 MW (total blok = 60 + 32 + 18 = 110 MW). Latihan: hitung persen kontribusi daya OEC atas total kapasitas blok 110 MW tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Angka pemecahan per modul merupakan ilustrasi konseptual desain GCCU berdasarkan literatur terbuka; rincian kontrak PPA dan konstruksi PLN dibahas di Buku 10/11.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan formulasi Subbab 10.B pada skala industri dan akan dikaji lebih mendalam konteks lapangannya di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengklasifikasikan PLTP tipe GCCU sepenuhnya sebagai pembangkit binary murni tanpa mengakui keberadaan turbin uap back-pressure di sisi hulu.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 9 & 22; Ormat Technologies / Sarulla Operations Ltd., Geothermal Combined Cycle Unit Technical Overview, GRC Transactions (2017).</p>
</details>
<details>
<summary><h3>D. Hibridisasi Geotermal-Surya (Geothermal-Solar Hybrid)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggabungan kolektor surya termal (CSP) dengan siklus geotermal biner atau flash untuk meningkatkan suhu dan daya saat siang hari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung peningkatan keluaran daya ketika energi surya dipakai untuk memanaskan lanjut (superheating) fluida kerja atau menaikkan entalpi brine.</p>
<h4>Poin bahasan</h4>
<p>Komplementaritas alami: efisiensi PLTP geotermal berpendingin udara (ACC) turun pada siang hari saat suhu lingkungan memuncak, tepat ketika radiasi surya mencapai maksimum; dua skema integrasi: pemanasan lanjut brine sebelum flash/evaporator vs pemanasan lanjut uap fluida kerja ORC.</p>
<h4>Definisi &amp; notasi</h4>
<p>Q̇_solar = laju kalor dari kolektor surya (kW); DNI = Direct Normal Irradiance (W/m²).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kalor surya terserap: Q̇_solar = η_col · DNI · A_col. 2) Tambahkan Q̇_solar ke loop fluida kerja atau brine untuk menaikkan suhu masuk turbin dari T_3 ke T_3,hyb. 3) Hitung kenaikan daya ΔẆ_net = Ẇ_hyb − Ẇ_geo_saja dan efisiensi inkremental surya η_inc = ΔẆ_net / Q̇_solar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah PLTP ORC 5 MW mengalami penurunan daya menjadi 4,3 MW pada siang hari terik (suhu udara 35 °C). Latihan: hitung luas kolektor tambahan yang diperlukan jika target kenaikan daya pada siang hari adalah 1.500 kW.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi dengan PLTS fotovoltaik yang hanya menyuplai daya listrik parasitik pompa/kipas tanpa pertukaran termal.</p>
<h4>Keterkaitan</h4>
<p>Menawarkan solusi hibrida atas masalah penurunan kinerja ACC pada cuaca panas (dibahas lebih rinci di Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan panas surya bersuhu sangat tinggi ke brine sebelum separator tanpa memeriksa apakah hal itu malah memicu penguapan dini di penukar kalor surya.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 9 (§9.9); Kevin K. McTigue et al., Hybrid Geothermal-Solar Power Plants, Renewable Energy Vol. 119 (2018).</p>
</details>
<details>
<summary><h3>E. Integrasi Kogenerasi Panas dan Listrik (Combined Heat and Power / CHP)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa skema pembangkitan listrik bersama penyediaan panas proses atau pemanasan distrik dari satu aliran fluida geotermal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang konfigurasi CHP geotermal (seri vs paralel) dan menghitung faktor pemanfaatan energi total (EUF).</p>
<h4>Poin bahasan</h4>
<p>Skema seri (brine keluar dari pembangkit listrik ORC atau separator flash dialirkan ke penukar kalor pemanasan distrik/industri) vs skema paralel (sebagian fluida sumur langsung ke penukar kalor termal); mengapa pemanfaatan panas langsung memiliki efisiensi energi jauh lebih tinggi (~70–90%) daripada konversi listrik (~12–18%).</p>
<h4>Definisi &amp; notasi</h4>
<p>Ẇ_net = daya listrik bersih (kW); Q̇_heat = laju kalor berguna untuk proses/pemanas (kW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung daya listrik bersih Ẇ_net dan laju kalor berguna Q̇_heat = ṁ_brine · c_p · (T_out,ORC − T_out,heat). 2) Hitung EUF = (Ẇ_net + Q̇_heat) / [ṁ_brine · c_p · (T_geo,in − T_ref)]. 3) Hitung eksergi panas berguna Ė_heat = Q̇_heat · [1 − T₀ / T_lm,heat] dan evaluasi η_ex,CHP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aliran brine 60 kg/s (c_p = 4,25 kJ/kg·K) masuk pada 150 °C ke unit ORC yang mengekstrak panas hingga 85 °C (Q̇_ORC = 60 × 4,25 × 65 = 16.575 kW) dan menghasilkan listrik Ẇ_net = 2.000 kW. Latihan: hitung eksergi panas berguna Ė_heat jika suhu rata-rata pemanasan T_lm.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perpipaan distribusi jarak jauh pemanas kota (dibahas di Bab 12).</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan integrasi sistem tenaga Bab 10 dan menjembatani ke teknologi pemanfaatan langsung non-listrik di Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan daya listrik (eksergi murni) dengan panas suhu rendah (eksergi rendah) melalui EUF saja tanpa menyertakan evaluasi efisiensi eksergi hingga mengaburkan nilai ekonomi listrik.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 9 (§9.7); E. Barbier, Geothermal Energy Technology and Current Status: An Overview, Renew. Sustain. Energy Rev. Vol. 6 (2002).</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Sistem Total-Flow, Brine Hipersalin, dan EGS Permukaan</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada teknologi konversi khusus di permukaan untuk aliran dua fasa langsung, brine berkadar garam ekstrem, dan sistem EGS/sCO₂, tidak membahas rekahan hidraulik bawah permukaan (Buku 09).</p>
<details>
<summary><h3>A. Konsep Total-Flow dengan Ekspander Dua Fasa</h3></summary>
<p><strong>Catatan:</strong> Memeriksa ide mengekspansikan seluruh campuran uap dan brine langsung melalui satu mesin ekspander tanpa pemisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan potensi kerja teoretis siklus total-flow dengan siklus flash konvensional serta menjelaskan kendala efisiensi mekanis ekspander dua fasa.</p>
<h4>Poin bahasan</h4>
<p>Hilangnya kerugian pembuangan brine panas pada single-flash karena seluruh fluida (uap + cair) berekspansi dari tekanan kepala sumur ke tekanan kondensor; jenis mesin ekspander dua fasa: helical screw expander, Pelton-type impulse two-phase turbine, dan biphase rotary separator turbine.</p>
<h4>Definisi &amp; notasi</h4>
<p>w_total,is = (h₁ − h₂s) = kerja isentropik total seluruh campuran dua fasa (kJ/kg); η_tf = efisiensi ekspander total-flow.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung entalpi dan entropi campuran masuk ekspander (h₁, s₁). 2) Pada tekanan kondensor P_cond, hitung x₂s = (s₁ − s_f2) / s_fg2 dan h₂s = h_f2 + x₂s · h_fg2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cairan jenuh reservoir bersuhu 220 °C (h₁ = 943,6 kJ/kg; s₁ = 2,5178 kJ/kg·K) masuk ke ekspander total-flow dan berekspansi ke kondensor 15 kPa (T_sat = 53,97 °C; h_f2 = 225,9 kJ/kg; h_fg2 = 2.373,1 kJ/kg; s_f2 = 0,7549; s_fg2 = 7,2536). Latihan: hitung pada efisiensi η_tf berapa mesin total-flow menyamai double-flash (w ≈ 98 kJ/kg).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas dinamika fluida komputasional nosel dua fasa berkecepatan supersonik.</p>
<h4>Keterkaitan</h4>
<p>Menyajikan alternatif langsung bagi pemisahan siklon Bab 2 dan siklus flash Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan efisiensi turbin uap kering 85% saat memodelkan helical screw atau turbin dua fasa hingga menyimpulkan sistem total-flow selalu mengalahkan double-flash.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 9 (§9.5); A. L. Austin, A. W. Lundberg, L. B. Owen, & G. E. Tullis, The LLL Geothermal Energy Program Status Report (Total Flow Concept), Lawrence Livermore Laboratory (1977).</p>
</details>
<details>
<summary><h3>B. Tantangan Konversi Brine Hipersalin (TDS >100.000 ppm)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa modifikasi termodinamika dan kimia fluida akibat kandungan garam terlarut sangat tinggi seperti pada lapangan Salton Sea.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung efek kenaikan titik didih (boiling point elevation) dan penurunan entalpi spesifik pada brine hipersalin atas desain siklus flash.</p>
<h4>Poin bahasan</h4>
<p>Komposisi brine hipersalin (NaCl, KCl, CaCl₂, Fe, Mn, Li, SiO₂ hingga 250.000–300.000 ppm); peningkatan densitas dan penurunan kapasitas panas jenis c_p akibat salinitas tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>TDS = Total Dissolved Solids (ppm atau % berat); BPE = ΔT_bpe = T_sat,brine(P) − T_sat,air(P) (K atau °C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Koreksi massa jenis dan kapasitas panas: c_p,brine ≈ c_p,air · (1 − 0,85 · S_sal) untuk pendekatan awal brine NaCl. 2) Perhitungkan BPE pada setiap flasher: uap yang terbentuk masih mendekati air murni, tetapi suhu brine sisa adalah T_sat,air(P) + BPE hingga mengurangi penurunan suhu efektif dan memperkecil fraksi uap x. 3) Tambahkan faktor keamanan material (titanium atau paduan nikel) pada bagian basah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Brine hipersalin dengan salinitas 20% berat (200.000 ppm NaCl ekuivalen) mengalami proses flashing di separator pada tekanan 0,5 MPa (T_sat air murni = 151,86 °C). Latihan: hitung massa garam padat yang mengalir per detik jika laju alir brine 150 kg/s memiliki TDS 25% berat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proses ekstraksi litium atau mineral berharga dari brine (direct lithium extraction) secara komersial.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan latar belakang mengapa sistem pembersih kerak aktif crystallizer-clarifier diperlukan pada Subbab 11.C.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tabel uap air murni (IAPWS-IF97) tanpa koreksi BPE dan entalpi larutan garam saat mendesain pembangkit brine hipersalin.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 9 (§9.8); D. H. Michaelides, Thermodynamic Properties of Geothermal Brines, GRC Trans. Vol. 5 (1981).</p>
</details>
<details>
<summary><h3>C. Teknologi Crystallizer-Clarifier untuk Pemulihan Uap Tanpa Penyumbatan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sistem pemrosesan brine bertingkat yang sengaja menumbuhkan kristal silika secara terkendali dalam bejana khusus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan alur kerja sistem reactor-clarifier dan crystallizer dalam memisahkan padatan terlarut sebelum brine diinjeksikan kembali.</p>
<h4>Poin bahasan</h4>
<p>Prinsip Flash-Crystallizer: menyemprotkan lumpur benih kristal silika (seed crystals) ke dalam bejana flash hingga silika lewat jenuh langsung menempel pada benih kristal yang tersuspensi alih-alih menempel di dinding pipa; pemisahan lumpur padat (filter cake) di tangki clarifier dan filter press.</p>
<h4>Definisi &amp; notasi</h4>
<p>Seed slurry = lumpur partikel silika resirkulasi untuk memicu nukleasi heterogen; TSS = Total Suspended Solids keluar clarifier (&lt;10–20 ppm).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan neraca massa padatan: laju pengendapan silika terlarut Δṁ_SiO2 = ṁ_brine · (C_in − S_am(T_out)). 2) Pastikan rasio resirkulasi benih kristal mencukupi untuk menyediakan luas permukaan tumbuhnya silika agar tidak terjadi nukleasi pada dinding logam. 3) Kendalikan kadar TSS keluaran clarifier sebelum melewati pompa injeksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah unit double-flash crystallizer mengolah ṁ_brine = 200 kg/s yang didinginkan dari kadar silika terlarut C_in = 720 ppm menuju kelarutan jenuh S_am = 400 ppm pada suhu keluar 105 °C. Latihan: hitung tonase padatan tahunan (faktor kapasitas 90%) yang harus dikelola oleh unit filter press.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemanfaatan komersial atau pembuangan limbah padat filter cake sesuai regulasi B3 (cakupan Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi metode modifikasi pH (Subbab 6.D) sebagai solusi rekayasa utama bagi brine hipersalin dari Subbab 11.B.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan resirkulasi benih kristal (sludge blanket) terlalu dini saat operasi beban rendah hingga kejenuhan silika kembali menumpuk di dinding penukar panas.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 9 (§9.8); J. Featherstone, S. Butler, & E. Bonham, Comparison of Crystallizer Reactor Clarifier and pH Mod Process Technologies Used at the Salton Sea Geothermal Field, Proceedings WGC (1995).</p>
</details>
<details>
<summary><h3>D. Adaptasi Siklus Konversi Permukaan untuk Enhanced Geothermal Systems (EGS)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa desain pembangkit permukaan untuk reservoir panas kering buatan (HDR/EGS) dengan karakteristik penurunan suhu produksi bertahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyesuaikan desain siklus konversi permukaan (umumnya ORC) untuk menghadapi fenomena thermal drawdown pada proyek EGS.</p>
<h4>Poin bahasan</h4>
<p>Profil suhu fluida produksi EGS (lazimnya 150–210 °C, bertekanan tinggi lewat pompa sirkulasi tertutup); fenomena thermal drawdown (penurunan suhu produksi 10–30 °C dalam 10–20 tahun operasi).</p>
<h4>Definisi &amp; notasi</h4>
<p>Thermal drawdown = penurunan suhu fluida produksi ΔT_draw (°C) sepanjang umur proyek; loop injeksi-produksi tertutup = laju alir injeksi ≈ laju alir produksi (make-up water minimal).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi daya desain awal pada T_prod,0 dan daya akhir umur proyek pada T_prod,akhir = T_prod,0 − ΔT_draw. 2) Hitung kehilangan eksergi tersedia akibat drawdown dan perlunya pengendalian bukaan katup turbin (sliding pressure) atau penyesuaian laju alir fluida kerja ORC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proyek EGS memompa 60 kg/s air bertekanan dengan suhu awal T_prod,0 = 185 °C ke unit ORC (T_inj = 80 °C, c_p = 4,32 kJ/kg·K), menghasilkan Q̇_in,0 = 27.216 kW dan daya bersih ~3,67 MW (η = 13,5%). Latihan: tentukan berapa laju alir sirkulasi yang harus dinaikkan jika ingin mempertahankan daya bersih 3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas stimulasi rekahan hidraulik, pemboran berarah, maupun kegempaan terinduksi pada reservoir EGS (cakupan Buku 09 dan 11).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teknologi EGS permukaan dengan pengembangan fluida kerja alternatif sCO₂ pada Subbab 11.E.</p>
<h4>Kesalahan umum</h4>
<p>Merancang pembangkit flash terbuka pada lapangan EGS yang menyebabkan kehilangan 75% air sirkulasi lewat menara pendingin dan memaksa pasokan air eksternal dalam jumlah besar.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 10; Jefferson W. Tester et al., The Future of Geothermal Energy: Impact of Enhanced Geothermal Systems (EGS) on the United States in the 21st Century, MIT Report (2006), Bab 7.</p>
</details>
<details>
<summary><h3>E. Siklus CO₂ Superkritik (sCO₂) pada Sistem Panas Bumi Tertutup</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsep penggunaan karbon dioksida pada kondisi superkritik (baik sebagai fluida kerja siklus Brayton tertutup maupun fluida pembawa panas).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan prinsip kerja siklus Brayton tertutup sCO₂ dengan siklus ORC pada suhu sumber panas bumi sedang hingga tinggi.</p>
<h4>Poin bahasan</h4>
<p>Titik kritis CO₂ yang rendah (T_crit = 31,1 °C, P_crit = 7,38 MPa); keuntungan kepadatan tinggi di dekat titik kritis yang menekan ukuran fisik turbin-kompresor dan menurunkan kerja kompresor secara drastis.</p>
<h4>Definisi &amp; notasi</h4>
<p>sCO₂ = Supercritical Carbon Dioxide (P &gt; 7,38 MPa, T &gt; 31,1 °C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi beda suhu di titik masuk kompresor atas T_crit CO₂ (31,1 °C). 2) Hitung kerja bersih siklus Brayton sCO₂ rekuperatif: w_net = (h₃ − h₄) − (h₂ − h₁), dengan tekanan rendah P₁ ≥ 7,5 MPa dan tekanan tinggi P₂ = 15–25 MPa. 3) Bandingkan rasio daya balik (BWR) atas ORC pada suhu sumber panas sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah siklus Brayton sCO₂ beroperasi antara P₁ = 8,0 MPa (kompresor masuk pada 35 °C, h₁ = 315 kJ/kg) dan P₂ = 20,0 MPa (keluar kompresor h₂ = 345 kJ/kg, masuk turbin setelah pemanas geotermal pada 220 °C dengan h₃ = 625 kJ/kg, keluar turbin pada 135 °C dengan h₄ = 550 kJ/kg). Latihan: jelaskan mengapa kenaikan suhu udara ambien ke 40 °C menaikkan BWR siklus sCO₂ secara tajam.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan difokuskan di siklus termodinamika permukaan; mekanika sekuestrasi karbon di reservoir dalam di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan siklus daya maju Bab 11 dan melengkapi seluruh spektrum konversi listrik sebelum beralih ke pemanfaatan langsung termal di Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan sCO₂ selalu lebih efisien daripada ORC di semua rentang suhu, padahal pada sumber &lt;180 °C di iklim tropis, ORC sering mengungguli sCO₂ karena kompresi sCO₂ kehilangan keunggulan densitas cairnya di atas 35 °C.</p>
<p><strong>Sumber:</strong> Václav Dostál, Michael J. Driscoll, & Pavel Hejzlar, A Supercritical Carbon Dioxide Cycle for Next Generation Nuclear Reactors (bab dasar sCO₂ Brayton), MIT-ANP-TR-100 (2004); Martin O. Saar et al., CO₂-Plume Geothermal (CPG) Systems, Energy Procedia / Stanford Geothermal Workshop (2015).</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Pemanfaatan Langsung Panas Bumi dan Diagram Lindal</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada rekayasa konversi termal langsung non-listrik (direct use) pada rentang 20–150 °C beserta integrasi bertingkat (cascade), tanpa mengulas aspek agronomi atau proses produksi komoditas secara terpisah.</p>
<details>
<summary><h3>A. Klasifikasi Suhu Pemanfaatan Langsung pada Diagram Lindal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa peta spektrum pemanfaatan panas bumi langsung mulai dari budidaya perikanan hingga proses pengeringan industri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan kebutuhan suhu proses termal spesifik memakai Diagram Lindal dan memilih fluida sumber panas yang tepat.</p>
<h4>Poin bahasan</h4>
<p>Sejarah dan struktur Diagram Lindal (Baldur Lindal, 1973) dari 20 °C hingga &gt;180 °C; zona suhu rendah (20–50 °C: kolam renang/balneologi, budidaya ikan air hangat, pencairan salju, pompa kalor).</p>
<h4>Definisi &amp; notasi</h4>
<p>T_supply = suhu pasok air panas sekunder (°C); T_return = suhu air balik setelah melepas kalor (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi suhu proses target T_proc pada Diagram Lindal. 2) Tetapkan beda suhu pendekatan penukar kalor (5–10 °C), hingga T_geo,min ≥ T_proc + 10 °C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah fasilitas pengeringan hasil perkebunan (kopi dan kakao) membutuhkan udara panas 65 °C dengan kapasitas termal Q̇_th = 1.200 kW_th dan faktor beban LF = 0,55. Latihan: hitung laju alir geofluida jika sumber panas hanya bersuhu 75 °C dan suhu keluar tetap 55 °C.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknologi pompa kalor untuk meningkatkan suhu sumber di bawah 30 °C (dibahas khusus di Bab 13).</p>
<h4>Keterkaitan</h4>
<p>Menjadi peta acuan umum yang mendasari perancangan penukar kalor isolasi (Subbab 12.B) dan seluruh aplikasi spesifik di Subbab 12.C–12.E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan fluida geotermal bertekanan dan bersuhu &gt;150 °C langsung untuk kolam pemandian atau pengeringan suhu rendah tanpa penukar kalor isolasi dan pemanfaatan bertingkat.</p>
<p><strong>Sumber:</strong> John W. Lund & Aniko N. Toth, Direct Utilization of Geothermal Energy 2020 Worldwide Review, Geothermics Vol. 90 (2021); World Bank ESMAP, Direct Utilization of Geothermal Resources (2023).</p>
</details>
<details>
<summary><h3>B. Desain Penukar Kalor Pelat (PHE) untuk Isolasi Fluida Korosif</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggunaan penukar kalor perantara antara sirkuit fluida geotermal korosif/berkerak dan sirkuit air bersih pengguna akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan luas perpindahan panas dan metode Log Mean Temperature Difference (LMTD) pada Plate Heat Exchanger (PHE) aplikasi geotermal.</p>
<h4>Poin bahasan</h4>
<p>Mengapa fluida geotermal dilarang mengalir langsung ke radiator bangunan atau koil pengering makanan (risiko kerak, korosi, dan bau H₂S/gas beracun); keunggulan Plate Heat Exchanger (PHE) gasketed titanium atau SS 316L: koefisien U sangat tinggi (3.000–6.000 W/m²·K), mudah dibuka untuk pembersihan kerak mekanis, dan beda suhu pendekatan kecil (2–4 °C).</p>
<h4>Definisi &amp; notasi</h4>
<p>U = koefisien perpindahan panas menyeluruh (W/m²·K); A_hx = luas total pelat perpindahan panas (m²).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Susun aliran berlawanan arah (counter-flow): sisi panas T_h,in ke T_h,out; sisi dingin T_c,in ke T_c,out. 2) Hitung selisih suhu ujung: ΔT₁ = T_h,in − T_c,out dan ΔT₂ = T_h,out − T_c,in. 3) Hitung ΔT_lm = (ΔT₁ − ΔT₂) / ln(ΔT₁ / ΔT₂). 4) Hitung luas penukar kalor: A_hx = Q̇ / (U · F · ΔT_lm), lalu tambahkan faktor pengotoran (fouling factor).</p>
<h4>Contoh &amp; latihan</h4>
<p>PHE titanium aliran berlawanan mengalirkan air panas bumi dari 85 °C ke 50 °C (sisi panas) untuk memanaskan air bersih sirkuit tertutup dari 40 °C ke 78 °C (sisi dingin) dengan beban kalor Q̇ = 1.500 kW = 1.500.000 W. Latihan: hitung ulang luas A_hx jika penumpukan kerak menurunkan U menjadi 2.400 W/m²·K.</p>
<h4>Batas Cakupan</h4>
<p>Desain pelat bertekanan sangat tinggi (&gt;2,5 MPa) atau suhu &gt;180 °C yang memerlukan brazed/welded PHE atau shell-and-tube di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan antarmuka termal aman bagi jaringan pemanas distrik (Subbab 12.C) dan pengeringan agroindustri (Subbab 12.D).</p>
<h4>Kesalahan umum</h4>
<p>Memakai shell-and-tube baja karbon yang sulit dibersihkan mekanis untuk air geotermal berkadar silika atau kalsit tinggi.</p>
<p><strong>Sumber:</strong> John W. Lund & Paul J. Lienau, Geothermal Direct-Use Equipment Overview, Geo-Heat Center Quarterly Bulletin (1997/2009); Frank P. Incropera et al., Fundamentals of Heat and Mass Transfer, Edisi ke-8, Wiley (2017), Bab 11.</p>
</details>
<details>
<summary><h3>C. Sistem Pemanasan Distrik (District Heating) dan Neraca Termal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa arsitektur jaringan distribusi air panas terpusat dari sumur geotermal ke kawasan pemukiman atau komersial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kapasitas jaringan pemanas distrik, rugi panas pipa praisolasi, dan peran unit pemanas puncak (peaking boiler).</p>
<h4>Poin bahasan</h4>
<p>Komponen jaringan: stasiun penukar kalor pusat, jaringan pipa berinsulasi poliuretan (pre-insulated pipes), pompa sirkulasi kecepatan variabel, dan penukar kalor pelanggan; studi kasus sistem pemanas distrik Reykjavik (Islandia) dan Paris Basin.</p>
<h4>Definisi &amp; notasi</h4>
<p>Q̇_peak = beban termal puncak (kW); Q̇_base = kapasitas pasok geotermal dasar (kW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kebutuhan aliran jaringan distribusi: ṁ_dist = Q̇_dist / (c_p · ΔT_dist). 2) Hitung rugi panas jaringan pipa distribusi ganda (pasok + balik): Q̇_loss = 2 · L · U_pipa · (T_rata − T_tanah). 3) Tentukan penurunan suhu sepanjang pipa pasok: ΔT_pipe = Q̇_loss,pasok / (ṁ_dist · c_p).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jaringan pemanas distrik menyuplai Q̇_dist = 4.000 kW pada suhu pasok 80 °C dan balik 50 °C (ΔT_dist = 30 °C, c_p = 4,18 kJ/kg·K), hingga laju aliran air sirkulasi adalah ṁ_dist = 4.000 / (4,18 × 30) = 31,90 kg/s. Latihan: hitung efisiensi distribusi jaringan jika beban pelanggan turun ke 25% pada musim panas sementara rugi panas pipa tetap konstan.</p>
<h4>Batas Cakupan</h4>
<p>Analisis hidraulik kehilangan tekanan gesekan pompa di jaringan bercabang di luar cakupan mendetail.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan aplikasi termal perkotaan beriklim dingin/pegunungan sebelum beralih ke aplikasi agroindustri tropis pada Subbab 12.D.</p>
<h4>Kesalahan umum</h4>
<p>Merancang kapasitas sumur geotermal untuk 100% beban puncak musim dingin yang hanya terjadi beberapa hari per tahun hingga biaya kapital sumur membengkak.</p>
<p><strong>Sumber:</strong> R. Harrison, N. D. Mortimer, & O. B. Smárason, Geothermal Heating: A Handbook of Engineering Economics, Pergamon Press (1990); World Bank ESMAP, Direct Utilization of Geothermal Resources (2023), Bab 2.</p>
</details>
<details>
<summary><h3>D. Aplikasi Pengeringan Agroindustri dan Proses di Wilayah Tropis</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemanfaatan langsung panas bumi yang paling relevan bagi negara beriklim tropis seperti Indonesia, yaitu pengeringan komoditas dan proses industri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung laju penguapan air komoditas serta kebutuhan udara panas dan energi geotermal pada pengering rak atau rotary dryer.</p>
<h4>Poin bahasan</h4>
<p>Kebutuhan panas proses di Indonesia: pengeringan teh, kopi, kopra, cengkeh, kayu, tembakau, serta pasteurisasi susu dan sterilisasi media jamur; konversi air/uap geotermal ke udara panas melalui koil penukar kalor air-ke-udara (fin-tube heat exchanger).</p>
<h4>Definisi &amp; notasi</h4>
<p>ṁ_w = laju penguapan uap air dari produk (kg_air/jam); MC_in, MC_out = kadar air basah awal dan akhir (%).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung massa air yang harus diuapkan dari massa produk basah M_in: ṁ_w = M_in · (MC_in − MC_out) / (100 − MC_out). 2) Hitung kebutuhan kalor total pengering termasuk panas sensibel dan rugi udara keluar dengan efisiensi termal pengering η_dryer (lazimnya 40–60%): Q̇_dryer = (ṁ_w · h_fg,w) / (3.600 · η_dryer). 3) Hitung kebutuhan laju alir udara panas dari T_amb ke T_kering: ṁ_udara = Q̇_dryer / [c_p,udara · (T_kering − T_amb)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Unit pengering kopi geotermal memproses M_in = 1.000 kg/jam biji kopi basah dari kadar air awal MC_in = 50% menjadi MC_out = 12% pada suhu udara pengering 60 °C (udara lingkungan 25 °C, c_p,udara = 1,005 kJ/kg·K). Latihan: hitung berapa liter bahan bakar solar yang dihemat per hari (20 jam operasi) bila nilai kalor solar 36.000 kJ/liter pada efisiensi boiler 80%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kinetika difusi kelembapan internal biji kopi atau kurva pengeringan spesifik tiap varietas tanaman.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori Diagram Lindal (Subbab 12.A) dengan skema pemanfaatan energi bertingkat dari brine sisa PLTP pada Subbab 12.E.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung massa air yang menguap hanya sebagai M_in × (MC_in − MC_out) / 100, yang secara matematis salah karena basis berat total berubah selama pengeringan.</p>
<p><strong>Sumber:</strong> World Bank ESMAP, Direct Utilization of Geothermal Resources (2023), Bab 2; John W. Lund & Aniko N. Toth, Geothermics Vol. 90 (2021).</p>
</details>
<details>
<summary><h3>E. Pemanfaatan Bertingkat (Cascade Utilization) dari Pembangkit Listrik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa integrasi berjenjang aliran panas dari proses bersuhu tinggi ke proses bersuhu lebih rendah hingga mendekati suhu lingkungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang sistem kaskade multi-tahap untuk memaksimalkan nilai tambah termal tanpa mengganggu operasi pembangkit listrik utama.</p>
<h4>Poin bahasan</h4>
<p>Urutan kaskade ideal: Tingkat 1 (Pembangkit listrik flash/ORC: &gt;130 °C) -&gt; Tingkat 2 (Pendinginan absorpsi / sterilisasi / industri: 90–130 °C) -&gt.</p>
<h4>Definisi &amp; notasi</h4>
<p>N_tahap = jumlah tingkatan pemanfaatan berurutan; T_k = suhu masuk dan keluar tiap tahap k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan laju alir brine sisa PLTP (ṁ_brine) dan batas suhu awal T_in,1. 2) Untuk setiap tahap k = 1..N, hitung kalor yang diekstrak Q̇_k = ṁ_brine · c_p · (T_k,in − T_k,out). 3) Pastikan T_k,out tetap di atas ambang saturasi kerak atau gunakan loop air bersih tertutup di hulu jika fluida harus didinginkan jauh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Brine keluar dari separator PLTP atau unit ORC berkapasitas ṁ_brine = 40 kg/s (c_p = 4,22 kJ/kg·K) bersuhu 125 °C (setelah dipastikan aman secara kimiawi atau dilewatkan ke loop air bersih tertutup). Latihan: hitung faktor pemanfaatan energi total jika pembangkit utama menghasilkan 3.500 kW_e dari fluida yang sama (suhu masuk awal 180 °C).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model bisnis pembagian pendapatan antara operator PLTP dan pelaku UMKM penerima panas buangan.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan pemanfaatan langsung Bab 12 dan menjadi jembatan menuju pemanfaatan suhu sangat rendah (&lt;25 °C) memakai pompa kalor di Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil panas dari brine PLTP bersuhu 125 °C dan mendinginkannya ke 35 °C langsung sebelum injeksi pada lapangan kaya silika tanpa penukar kalor isolasi atau pengolahan kimia, yang mengakibatkan penyumbatan sumur injeksi.</p>
<p><strong>Sumber:</strong> Rubio-Maya et al., Cascade Utilization of Low and Medium Enthalpy Geothermal Resources: A Review, Renew. Sustain. Energy Rev. Vol. 52 (2015); John W. Lund & Aniko N. Toth, Geothermics Vol. 90 (2021).</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Pompa Kalor Geotermal (Geothermal Heat Pump / GHP)</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada termodinamika pompa kalor bersumber tanah/air tanah (GHP), perhitungan COP, konfigurasi penukar panas tanah, dan adaptasinya untuk bangunan tropis, bukan tata cara pemboran geoteknik.</p>
<details>
<summary><h3>A. Prinsip Termodinamika dan COP Pompa Kalor Pemanasan vs Pendinginan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bagaimana pompa kalor geotermal memindahkan panas memakai energi listrik jauh lebih kecil daripada kalor yang dipindahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung Coefficient of Performance (COP) pompa kalor pada mode pemanasan dan pendinginan serta membedakannya dari efisiensi termal biasa.</p>
<h4>Poin bahasan</h4>
<p>Pemanfaatan suhu tanah dangkal (kedalaman 10–150 m) yang stabil sepanjang tahun (~suhu rata-rata tahunan setempat, 10–15 °C di iklim sedang atau 25–28 °C di Indonesia); siklus kompresi uap dengan katup pengubah arah (reversing valve) untuk mode pemanasan musim dingin dan pendinginan musim panas.</p>
<h4>Definisi &amp; notasi</h4>
<p>COP_H = Q̇_H / Ẇ_comp = koefisien kinerja pemanasan; COP_C = Q̇_L / Ẇ_comp = koefisien kinerja pendinginan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pada mode pemanasan: Q̇_H = Q̇_tanah + Ẇ_comp, hingga COP_H = Q̇_H / Ẇ_comp = 1 + Q̇_tanah / Ẇ_comp. 2) Pada mode pendinginan: panas ruangan Q̇_L diserap lalu dibuang ke tanah Q̇_tanah = Q̇_L + Ẇ_comp, hingga COP_C = Q̇_L / Ẇ_comp. 3) Batas teoretis Carnot: COP_C,max = T_L / (T_H − T_L) dalam Kelvin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Gedung perkantoran memakai sistem GHP untuk pendinginan ruangan dengan beban Q̇_L = 120 kW_th. Latihan: hitung total laju panas Q̇_tanah yang dibuang ke dalam tanah oleh GHP tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas dinamika kontrol katup ekspansi elektronik maupun pemilihan refrigeran dalam unit pompa kalor.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep konversi termal suhu rendah Bab 12 ke rentang suhu ambien tanah dan menjadi dasar ukuran penukar kalor bawah tanah di Subbab 13.B–13.D.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan efisiensi pompa kalor (COP = 4,0–5,5) seolah melanggar Hukum Pertama Termodinamika (η &gt; 100%), padahal pompa kalor memindahkan kalor lingkungan alih-alih mengonversinya dari kerja murni.</p>
<p><strong>Sumber:</strong> S. P. Kavanaugh & K. Rafferty, Geothermal Heating and Cooling, ASHRAE (2014), Bab 1 & 2; Yunus A. Çengel & Michael A. Boles, Thermodynamics, Edisi ke-9, McGraw-Hill (2019), Bab 11.</p>
</details>
<details>
<summary><h3>B. Konfigurasi Ground-Coupled Vertikal (Borehole) vs Horizontal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa geometri penukar kalor tanah tertutup (closed-loop) baik secara vertikal dalam lubang bor maupun parit horizontal dangkal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan keunggulan termal, kebutuhan lahan, dan biaya instalasi antara konfigurasi loop vertikal dan loop horizontal.</p>
<h4>Poin bahasan</h4>
<p>Borehole Heat Exchanger (BHE) vertikal: pipa U tunggal (single U-tube) atau ganda (double U-tube) HDPE berdiameter 25–40 mm di lubang bor sedalam 50–150 m yang diisi grouting bentonit-grafit konduktif; konfigurasi horizontal: parit dangkal 1,2–2,0 m berbentuk lurus atau gulungan Slinky.</p>
<h4>Definisi &amp; notasi</h4>
<p>BHE = Borehole Heat Exchanger; R_b = tahanan termal lubang bor (m·K/W).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan luas lahan tersedia A_lahan atas panjang total pipa dibutuhkan L_total. 2) Pada loop horizontal, perhitungkan jarak antar-parit minimal 1,5–2,0 m agar tidak terjadi interferensi termal. 3) Pada BHE vertikal, jaga jarak antar-lubang bor minimal 5–6 m untuk operasi jangka panjang dan gunakan grouting berkonduktivitas tinggi (k_grout ≥ 1,5 W/m·K) untuk menekan R_b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bangunan membutuhkan panjang lubang bor vertikal total L_BHE = 600 m (misalnya 6 lubang bor tiap sedalam 100 m dengan jarak antar lubang 6 m). Latihan: sebutkan dampak termal bila jarak antar lubang bor vertikal dipersempit menjadi hanya 2 m pada beban pendinginan penuh.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metode pemboran putar atau pemasangan pipa pondasi bangunan (energy piles) secara struktural.</p>
<h4>Keterkaitan</h4>
<p>Menyajikan geometri tertutup yang dibandingkan dengan sistem terbuka (air tanah/air permukaan) pada Subbab 13.C serta dihitung panjangnya pada Subbab 13.D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pasir kering atau adukan semen biasa berpori sebagai bahan pengisi (grouting) lubang bor hingga tercipta rongga udara yang melambungkan tahanan termal R_b.</p>
<p><strong>Sumber:</strong> S. P. Kavanaugh & K. Rafferty, Geothermal Heating and Cooling, ASHRAE (2014), Bab 3 & 4; Jeffrey D. Spitler, Ground-Source Heat Pump System Research—Past, Present, and Future, HVAC&R Research Vol. 11 (2005).</p>
</details>
<details>
<summary><h3>C. Sistem Groundwater Heat Pump (GWHP) dan Surface-Water</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sistem pompa kalor loop terbuka yang langsung menukar kalor dengan akuifer air tanah atau badan air permukaan (danau/sungai).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi kelayakan sistem GWHP dan SWHP beserta persyaratan hidraulik, penukar kalor perantara, dan sumur injeksinya.</p>
<h4>Poin bahasan</h4>
<p>Mekanisme Groundwater Heat Pump (GWHP): pemompaan air akuifer melalui penukar kalor pelat (PHE) di permukaan lalu pengembalian 100% air melalui sumur injeksi (injection well) agar muka air tanah tidak turun; jarak aman sumur produksi-injeksi untuk menghindari thermal breakthrough.</p>
<h4>Definisi &amp; notasi</h4>
<p>ṁ_gw = laju alir air tanah (L/s atau kg/s); ΔT_gw = selisih suhu air tanah masuk-keluar PHE (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kebutuhan debit air tanah dari beban penukar kalor: Q̇_tanah = ṁ_gw · c_p · ΔT_gw. 2) Periksa daya pompa sumur air tanah Ẇ_pompa = (ρ · g · Q_vol · H_total) / η_p dan pastikan tidak melebihi penghematan daya kompresor. 3) Tempatkan sumur injeksi di hilir aliran alami air tanah (downgradient) dari sumur produksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sistem GWHP membutuhkan pelepasan panas ke akuifer Q̇_tanah = 141,16 kW (dari contoh Subbab 13.A). Latihan: hitung ulang rasio keuntungan bersih jika muka air tanah berada pada kedalaman 90 m (H = 105 m).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas izin pengambilan air tanah dan regulasi sumber daya air daerah.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi alternatif sistem tertutup Subbab 13.B dan menunjukkan pentingnya pemantauan akumulasi panas jangka panjang yang dibahas pada Subbab 13.E.</p>
<h4>Kesalahan umum</h4>
<p>Membuang air keluaran sistem terbuka ke saluran drainase kota alih-alih mengembalikannya ke akuifer melalui sumur injeksi hingga memicu penurunan muka air tanah dan amblesan.</p>
<p><strong>Sumber:</strong> S. P. Kavanaugh & K. Rafferty, Geothermal Heating and Cooling, ASHRAE (2014), Bab 5 & 6; John W. Lund et al., Direct Utilization and Geothermal Heat Pumps, dalam Renewable Energy Sources and Climate Change Mitigation, IPCC (2011).</p>
</details>
<details>
<summary><h3>D. Perhitungan Panjang Lubang Bor Berdasarkan Konduktivitas Termal Tanah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa metode perancangan panjang total lubang bor (BHE) memakai data uji respons termal tanah dan faktor beban bangunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung panjang total lubang bor vertikal yang diperlukan suatu bangunan memakai persamaan tahanan termal ASHRAE.</p>
<h4>Poin bahasan</h4>
<p>Uji Respons Termal (Thermal Response Test / TRT) di lapangan untuk mengukur konduktivitas termal tanah efektif k_s (lazimnya 1,2–3,2 W/m·K) dan suhu tanah tak terganggu T_g; pembagian tiga pulsa beban: beban puncak harian/jam (q_h), beban rata-rata bulanan (q_m), dan ketidakseimbangan beban tahunan (q_a).</p>
<h4>Definisi &amp; notasi</h4>
<p>L_c = panjang total lubang bor untuk mode pendinginan (m); q_a, q_m, q_h = laju panas tahunan, bulanan, dan puncak per jam (W).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan persamaan ASHRAE untuk panjang lubang bor pendinginan: L_c = [q_a·R_ga + q_m·R_gm + q_h·R_gh + q_h·R_b] / [T_f,max − T_g − ΔT_p]. 2) Untuk estimasi awal pradesain cepat, gunakan pendekatan spesifik W/m panjang lubang bor (lazimnya 40–70 W/m tergantung nilai k_s). 3) Pastikan panjang akhir mengakomodasi beban dominan (pemanasan atau pendinginan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu gedung memiliki beban buang panas puncak ke tanah q_h = 140.000 W (140 kW), namun beban rata-rata tahunan terus-menerus hanya q_a = 42.000 W dan bulanan q_m = 70.000 W. Latihan: hitung ulang L_c jika penggunaan grouting grafit menurunkan R_b menjadi 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi numerik fungsi-g (g-functions) Eskilson untuk konfigurasi kisi lubang bor tak beraturan secara detail.</p>
<h4>Keterkaitan</h4>
<p>Mengkuantifikasi ukuran fisik sistem vertikal Subbab 13.B dan menyingkap tantangan ketidakseimbangan panas tahunan q_a di iklim tropis pada Subbab 13.E.</p>
<h4>Kesalahan umum</h4>
<p>Memakai beban puncak q_h saja dengan pendekatan statis sederhana tanpa memperhitungkan pulsa jangka panjang q_a, hingga suhu tanah naik terus dari tahun ke tahun di iklim tropis.</p>
<p><strong>Sumber:</strong> S. P. Kavanaugh & K. Rafferty, Geothermal Heating and Cooling, ASHRAE (2014), Bab 4; ASHRAE Handbook—HVAC Applications, Bab Geothermal Energy (2019).</p>
</details>
<details>
<summary><h3>E. Adaptasi GHP pada Bangunan Komersial Tropis dan Sistem Hibrida</h3></summary>
<p><strong>Catatan:</strong> Memeriksa tantangan khusus penerapan pompa kalor geotermal di daerah khatulistiwa seperti Indonesia yang didominasi beban pendinginan sepanjang tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengatasi masalah penumpukan panas tanah (ground thermal imbalance) pada bangunan tropis melalui desain sistem hibrida atau pemulihan air panas.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan iklim empat musim (panas dibuang saat musim panas, lalu ditarik kembali saat musim dingin hingga neraca tanah seimbang) vs iklim tropis (100% beban pendinginan sepanjang tahun, q_a besar positif ke tanah); risiko kenaikan suhu tanah bertahap 3–6 °C dalam 5–10 tahun yang menurunkan COP.</p>
<h4>Definisi &amp; notasi</h4>
<p>Thermal imbalance = ketidakseimbangan antara panas yang dibuang ke tanah dan yang diserap dari tanah dalam 1 tahun; desuperheater = penukar kalor kecil di sisi keluar kompresor untuk memanaskan air bersih hingga 50–60 °C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung rasio ketidakseimbangan tahunan: IR = (Q_buang_tahunan − Q_serap_tahunan) / Q_buang_tahunan. 2) Untuk menstabilkan suhu tanah (IR menuju 0), kurangi panas ke tanah lewat pemanfaatan air panas desuperheater atau buang beban puncak melalui menara pendingin saat suhu bola basah rendah (malam hari). 3) Hitung penghematan panjang BHE di sistem hibrida berdasarkan fraksi beban yang dialihkan ke menara pendingin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah hotel bintang empat di Jakarta memiliki beban pendinginan tahunan 2.400 MWh_th dengan panas buang ke kondensor ~2.900 MWh_th (tanpa beban pemanasan ruangan, IR = 100%). Latihan: hitung penghematan biaya pemanas air listrik jika 580 MWh_th air panas dipasok oleh desuperheater GHP.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas analisis kelayakan finansial harga tarif listrik komersial PLN atas biaya investasi pemboran lokal.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan pompa kalor Bab 13 dan membawa isu penolakan panas ke pembahasan sistem pendingin PLTP skala besar pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan aturan desain GHP dari Eropa atau Amerika Utara (iklim seimbang) langsung ke kota tropis seperti Jakarta atau Surabaya tanpa unit pembuang panas tambahan.</p>
<p><strong>Sumber:</strong> Y. Man, H. Yang, & J. Wang, Study on Hybrid Ground-Coupled Heat Pump System for Air-Conditioning in Hot-Weather Areas like Hong Kong, Applied Energy Vol. 87 (2010); S. P. Kavanaugh & K. Rafferty, Geothermal Heating and Cooling, ASHRAE (2014), Bab 7.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Penolakan Panas (Heat Rejection) dan Sistem Pendingin Siklus</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada termodinamika penolakan panas di kondensor dan menara pendingin PLTP (basah, kering/ACC, dan hibrida), bukan desain struktural menara beton atau kimia pengolahan air anti-lumut secara mendetail.</p>
<details>
<summary><h3>A. Menara Pendingin Basah vs Kondensor Berpendingin Udara (ACC)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dua teknologi utama penolakan panas PLTP beserta perbandingan efisiensi, kebutuhan air, dan tapak lahannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan prinsip kerja, rentang suhu pendekatan, dan konsumsinya antara wet cooling tower dan Air-Cooled Condenser (ACC).</p>
<h4>Poin bahasan</h4>
<p>Wet cooling tower (mechanical-draft crossflow atau counterflow): membuang panas lewat penguapan sebagian kecil air sirkulasi hingga mampu mendekati suhu bola basah (wet-bulb temperature, T_wb); Air-Cooled Condenser (ACC): membuang panas secara sensibel langsung ke udara memakai kipas besar di bawah bundel pipa bersirip (fin-tube) tanpa konsumsi air.</p>
<h4>Definisi &amp; notasi</h4>
<p>T_wb = suhu bola basah udara (°C); T_db = suhu bola kering udara (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pada sistem basah, tentukan suhu air pendingin keluar menara: T_cw,in = T_wb + Approach, lalu suhu kondensasi T_cond = T_cw,in + ΔT_range + TTD (Terminal Temperature Difference). 2) Pada ACC, tentukan langsung: T_cond = T_db + ITD. 3) Bandingkan tekanan jenuh kondensor P_cond yang dihasilkan keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di lokasi dataran tinggi Jawa Barat pada siang hari, kondisi udara ambien memiliki T_db = 26 °C dan kelembapan relatif 70% hingga T_wb ≈ 21,8 °C. Latihan: tentukan T_cond sistem basah jika T_wb naik menjadi 24 °C pada kelembapan tinggi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kondensor berpendingin air sungai/laut sekali lewat (once-through cooling) karena sangat jarang di lokasi pegunungan vulkanik PLTP.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan parameter batas suhu rendah kondensor yang mengendalikan seluruh perhitungan daya di Bab 3, 4, 5, 7, dan 9.</p>
<h4>Kesalahan umum</h4>
<p>Memilih ACC pada PLTP uap (flash/dry steam) di daerah berkadar NCG tinggi tanpa memeriksa ukuran raksasa saluran vakum udara dan risiko korosi internal pipa bersirip.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 8; J. S. Maulbetsch & M. N. DiFilippo, Cost and Value of Water Use at Combined-Cycle Power Plants, California Energy Commission / EPRI (2006).</p>
</details>
<details>
<summary><h3>B. Dampak Suhu Bola Basah dan Bola Kering terhadap Tekanan Kondensor</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sensitivitas daya listrik bersih PLTP atas fluktuasi suhu udara harian dan musiman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung penurunan daya listrik bersih PLTP akibat kenaikan suhu lingkungan T_wb atau T_db pada jam beban puncak siang hari.</p>
<h4>Poin bahasan</h4>
<p>Variasi suhu harian (diurnal) di Indonesia (misalnya 16 °C malam hari hingga 28 °C siang hari di daerah pegunungan); hubungan eksponensial tekanan uap jenuh P_sat(T_cond) atas suhu kondensasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>ΔẆ_ambien = perubahan daya bersih akibat perubahan suhu udara (°C); sensitivitas termal = (dẆ_net / dT_amb) dalam % per °C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung suhu dan tekanan kondensor pada dua kondisi ambien (malam/dingin vs siang/panas). 2) Hitung ulang kerja ekspansi turbin Δh_t(P_cond) pada kedua tekanan kondensor tersebut. 3) Evaluasi persentase penurunan daya bersih harian dan bandingkan antara siklus flash dan siklus biner ORC.</p>
<h4>Contoh &amp; latihan</h4>
<p>PLTP ORC isopentana beroperasi dengan suhu penguapan T_evap = 110 °C. Pada malam hari (T_db = 18 °C, ITD = 15 °C), T_cond = 33 °C (P_cond = 120 kPa) hingga rasio tekanan turbin P_evap/P_cond = 900 / 120 = 7,5 dan kerja bersih siklus w_net = 54 kJ/kg. Latihan: hitung rasio tekanan jika T_db turun ke 14 °C di dataran tinggi Dieng pada malam hari.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi sistem penyimpanan energi dingin (cold thermal storage) di kondensor.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan fenomena penurunan daya siang hari yang menjadi motivasi sistem hibrida surya (Subbab 10.D) dan pendinginan hibrida (Subbab 14.E).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kapasitas rata-rata tahunan PLTP berpendingin udara hanya memakai suhu tahunan rata-rata tanpa simulasi profil suhu jam-jaman (hourly TMY), yang membuat estimasi produksi energi tahunan (MWh) meleset.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 (§8.5); C. G. Moon et al., Impact of Ambient Temperature on the Performance of Air-Cooled Geothermal Binary Power Plants, Geothermics (2014).</p>
</details>
<details>
<summary><h3>C. Konsumsi Daya Parasitik Kipas dan Pompa Sirkulasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa beban listrik internal yang dihabiskan oleh sistem pendingin untuk membuang panas siklus ke atmosfer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung daya motor kipas menara pendingin/ACC serta daya pompa air sirkulasi dan mengoptimalkan aliran media pendingin.</p>
<h4>Poin bahasan</h4>
<p>Komponen beban parasitik pendinginan: motor kipas aksial menara pendingin atau ACC, pompa sirkulasi air pendingin (cooling water pump) di menara basah, dan pompa kondensat; hukum afinitas kipas (daya kipas sebanding dengan pangkat tiga kecepatan putar atau laju alir udara: Ẇ_fan ∝ Q̇_udara³).</p>
<h4>Definisi &amp; notasi</h4>
<p>Ẇ_fan = daya listrik kipas pendingin (kW); Ẇ_cwp = daya pompa air sirkulasi (kW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung laju alir massa udara pendingin dari neraca panas kondensor: ṁ_udara = Q̇_rej / [c_p,udara · ΔT_udara] (pada ACC) atau dari neraca entalpi udara lembap (pada menara basah). 2) Hitung daya kipas: Ẇ_fan = (V̇_udara · ΔP_fan) / (η_fan · η_motor). 3) Hitung daya pompa sirkulasi: Ẇ_cwp = (ṁ_cw · g · H_cw) / (η_pump · η_motor).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah unit ORC 10 MW_bruto membuang kalor Q̇_rej = 72.000 kW melalui ACC dengan kenaikan suhu udara ΔT_udara = 14 °C (c_p,udara = 1,005 kJ/kg·K; ρ_udara = 1,10 kg/m³). Latihan: memakai hukum kubik kipas (Ẇ ∝ V̇³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemilihan profil sudut sudu kipas FRP atau sistem transmisi gearbox secara mekanikal.</p>
<h4>Keterkaitan</h4>
<p>Menyumbang komponen utama dalam perhitungan beban parasitik yang menentukan daya bersih PLTP pada Bab 4, 7, dan 15.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan laju alir udara ACC secara berlebihan untuk mengejar suhu kondensasi serendah mungkin tanpa menyadari daya kipas melonjak pangkat tiga dan malah menurunkan daya bersih total.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 8; Cooling Technology Institute (CTI), Cooling Tower Performance Standard STD-201 (2017).</p>
</details>
<details>
<summary><h3>D. Kehilangan Air Penguapan pada Menara Pendingin PLTP</h3></summary>
<p><strong>Catatan:</strong> Memeriksa neraca massa air pada menara pendingin basah serta cara menara pendingin PLTP uap bersifat mandiri air.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung laju penguapan air, drift loss, dan blowdown menara pendingin basah serta menentukan kecukupan kondensat uap geotermal.</p>
<h4>Poin bahasan</h4>
<p>Keunikan PLTP dry steam dan flash: kondensat uap dari kondensor kontak langsung atau permukaan dipakai sebagai air penambah (make-up water) menara pendingin tanpa mengambil air sungai atau danau; laju penguapan tipikal ~70–80% dari aliran uap turbin karena kalor laten penguapan air pada suhu rendah (~2.420 kJ/kg) hampir sama dengan kalor kondensasi uap di kondensor.</p>
<h4>Definisi &amp; notasi</h4>
<p>ṁ_evap = laju kehilangan air akibat penguapan (kg/s); ṁ_blowdown = laju pembuangan air untuk menjaga kadar mineral.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Estimasi laju penguapan: ṁ_evap ≈ Q̇_rej / h_fg,air(T_rata) atau pendekatan cepat ṁ_evap ≈ 0,00153 · ṁ_cw · ΔT_range (dengan ΔT dalam °C). 2) Hitung blowdown: ṁ_blowdown = ṁ_evap / (CoC − 1). 3) Hitung total kebutuhan make-up: ṁ_makeup = ṁ_evap + ṁ_blowdown + ṁ_drift. 4) Bandingkan ṁ_makeup dengan aliran kondensat uap turbin ṁ_uap.</p>
<h4>Contoh &amp; latihan</h4>
<p>PLTP single-flash memproses ṁ_uap = 40 kg/s ke kondensor, melepaskan panas Q̇_rej = 84.000 kW ke menara pendingin basah. Laju air sirkulasi adalah ṁ_cw = 2.000 kg/s dengan ΔT_range = 10 °C. Latihan: hitung sisa kondensat yang dapat diinjeksikan kembali pada CoC = 10.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rincian dosis biosida pengontrol Legionella dan bahan kimia anti-korosi air sirkulasi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan neraca injeksi balik pada Subbab 4.E dengan strategi penghematan air di sistem hibrida di Subbab 14.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira PLTP uap membuang 100% kondensatnya ke sumur injeksi pada menara pendingin basah, padahal 70–85% kondensat menguap di menara pendingin.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 (§5.3 & §5.7); SPX Cooling Technologies, Cooling Tower Fundamentals, Edisi ke-2 (2009).</p>
</details>
<details>
<summary><h3>E. Sistem Pendingin Hibrida Basah-Kering untuk Daerah Minim Air</h3></summary>
<p><strong>Catatan:</strong> Memeriksa solusi kompromi antara menara basah yang boros air dan ACC yang turun kinerjanya saat cuaca terik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan cara kerja sistem pendingin hibrida paralel atau seri serta menghitung penghematan air dan pemulihan daya puncak.</p>
<h4>Poin bahasan</h4>
<p>Tiga varian pendingin hibrida: (1) menara pendingin basah-kering (wet-dry tower) untuk penghematan air sekaligus penghindaran kabut uap (plume abatement); (2) sistem paralel ACC utama + wet cooling helper kecil yang dinyalakan hanya saat suhu ambien &gt;25–30 °C (jam puncak siang hari).</p>
<h4>Definisi &amp; notasi</h4>
<p>fraksi_hibrida = porsi beban panas yang ditolak oleh seksi basah saat puncak suhu ambien (%); water_saving = (ṁ_evap,basah − ṁ_evap,hibrida) / ṁ_evap,basah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan suhu ambien ambang T_db,threshold di mana ACC saja tidak lagi mampu menjaga T_cond target. 2) Pada jam di bawah ambang (malam/pagi), operasikan 100% mode kering (konsumsi air = 0). 3) Pada jam di atas ambang (siang hari), aktifkan sel bantu basah untuk menanggung fraksi beban ΔQ̇_bantu hingga T_cond tetap terkunci pada batas desain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah PLTP ORC 15 MW memiliki beban tolak panas Q̇_rej = 100 MW_th. Jika memakai 100% menara basah sepanjang tahun (8.000 jam), penguapan air adalah ~41 kg/s × 3.600 × 8.000 = 1.180.800 ton air/tahun. Latihan: bandingkan kelayakan sistem deluge/semprot langsung ke sirip ACC memakai air sumur mentah vs air kondensat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimasi pengendalian katup pengatur otomatis perpindahan mode kering ke basah.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan penolakan panas Bab 14 dan menyediakan data kehancuran eksergi kondensor untuk analisis termoekonomi di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menyemprotkan air sumur berkadar kesadahan dan klorida tinggi langsung ke sirip aluminium ACC untuk menurunkan suhu siang hari, yang dalam beberapa minggu menghancurkan sirip akibat kerak kalsium dan korosi.</p>
<p><strong>Sumber:</strong> J. S. Maulbetsch & M. N. DiFilippo, Performance, Cost, and Environmental Effects of Saltwater/Hybrid Cooling Towers, EPRI / CEC (2006); R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 8.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Analisis Eksergi dan Optimasi Termoekonomi Sistem Konversi</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada metodologi analisis hukum kedua per komponen pembangkit, identifikasi lokasi inefisiensi terbesar, dan optimasi multi-objektif biaya-daya, tidak membahas akuntansi pajak atau struktur pembiayaan proyek.</p>
<details>
<summary><h3>A. Formulasi Keseimbangan Eksergi Tiap Komponen Siklus</h3></summary>
<p><strong>Catatan:</strong> Memeriksa persamaan neraca eksergi aliran tunak pada separator, katup pencekik, turbin, penukar kalor, pompa, dan kondensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun persamaan laju kehancuran eksergi (exergy destruction) dan efisiensi eksergi untuk setiap komponen utama PLTP.</p>
<h4>Poin bahasan</h4>
<p>Persamaan umum neraca eksergi volume atur: Σ Ė_in − Σ Ė_out − İ = 0 (dengan İ = T₀ · σ̇ ≥ 0); perbedaan antara eksergi hancur (exergy destruction, İ) akibat ireversibilitas internal dan eksergi hilang (exergy loss, Ė_loss) yang dibuang ke lingkungan (seperti brine injeksi atau panas kondensor).</p>
<h4>Definisi &amp; notasi</h4>
<p>İ_k = laju kehancuran eksergi komponen k (kW); Ė_F,k = eksergi bahan bakar (Fuel exergy) komponen k (kW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk turbin: İ_t = Ė_in − Ė_out − Ẇ_t dan ε_t = Ẇ_t / (Ė_in − Ė_out). 2) Untuk katup/separator throttling: İ_sep = Ė_3 − Ė_4 − Ė_5 (kerja = 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada turbin single-flash dengan ṁ_uap = 39,8 kg/s (dari Subbab 4.B), kondisi masuk memiliki e₄ = 789,2 kJ/kg (Ė₄ = 31.410 kW) dan kondisi keluar memiliki e₆ = 205,4 kJ/kg (Ė₆ = 8.175 kW), sementara daya turbin aktual Ẇ_t = 19.480 kW. Latihan: hitung İ_sep jika fluida masuk separator pada Ė₃ = 48.500 kW dan keluar sebagai uap Ė₄ = 31.410 kW serta brine Ė₅ = 15.800 kW.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memperhitungkan eksergi fisik (termal-mekanis) tanpa komponen eksergi kimiawi perubahan komposisi gas atau garam.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan konsep eksergi dasar dari Subbab 1.C menjadi alat diagnostik per komponen yang digunakan untuk memetakan bottleneck pada Subbab 15.B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap panas yang dibuang oleh kondensor ke udara atau menara pendingin sebagai eksergi hancur internal saja tanpa memisahkannya dari eksergi loss eksternal, atau sebaliknya.</p>
<p><strong>Sumber:</strong> A. Bejan, G. Tsatsaronis, & M. Moran, Thermal Design and Optimization, Wiley (1996), Bab 3; Ibrahim Dincer & Marc A. Rosen, Exergy, Edisi ke-3, Elsevier (2021), Bab 2 & 12.</p>
</details>
<details>
<summary><h3>B. Identifikasi Sumber Kehancuran Eksergi Terbesar di Tiap Siklus</h3></summary>
<p><strong>Catatan:</strong> Memeriksa profil distribusi kehilangan dan kehancuran eksergi pada PLTP dry steam, single-flash, double-flash, dan binary.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan komponen mana yang menyumbang kehancuran eksergi terbesar pada tiap jenis sistem konversi dan merumuskan prioritas perbaikannya.</p>
<h4>Poin bahasan</h4>
<p>Pada single-flash: komponen terbesar adalah exergy loss brine injeksi (25–35% eksergi masuk), disusul turbin (12–18%), kondensor (8–12%), dan pipa-separator; pada double-flash: brine loss turun drastis, hingga turbin dan kondensor mendominasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>y_D,k = İ_k / Ė_geo,masuk = rasio kehancuran eksergi komponen k atas eksergi total sumber daya (%).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung İ_k untuk semua komponen k dan Ė_loss untuk semua aliran buangan. 2) Verifikasi penutupan neraca: Ė_geo,masuk = Ẇ_net + Σ İ_k + Σ Ė_loss + Ẇ_parasitik. 3) Hitung kontribusi persentase y_D,k = (İ_k / Ė_geo,masuk) × 100% dan urutkan dari terbesar ke terkecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit eksergi pada PLTP single-flash dengan eksergi kepala sumur Ė_geo = 50.000 kW menghasilkan: Ẇ_net = 17.500 kW (η_u = 35,0%), Ẇ_parasitik = 1.500 kW (3,0%), İ_turbin = 4.200 kW (8,4%), İ_kondensor = 5.100 kW (10,2%), İ_pipa+sep = 2.700 kW (5,4%), dan Ė_loss,brine = 19.000 kW (38,0%). Latihan: hitung ulang sisa Ė_loss.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teknik pembagian biaya eksergi lanjutan (SPECO / exergoeconomic cost balance) hingga tingkat matriks biaya aliran.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan perbandingan efisiensi hukum kedua antar sistem konversi pada Subbab 15.C.</p>
<h4>Kesalahan umum</h4>
<p>Berfokus memodifikasi kondensor atau pompa berbiaya mahal yang hanya menyumbang 2% kehancuran eksergi sambil mengabaikan pembuangan brine bersuhu 165 °C.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 4–8; M. Yari, Exergetic Analysis of Various Types of Geothermal Power Plants, Renewable Energy Vol. 35 (2010).</p>
</details>
<details>
<summary><h3>C. Efisiensi Hukum Kedua (η_II) Antar Sistem Dry Steam, Flash, dan Binary</h3></summary>
<p><strong>Catatan:</strong> Memeriksa rentang capaian nyata efisiensi pemanfaatan eksergi pada pembangkit geotermal komersial di dunia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi tolok ukur efisiensi hukum kedua (η_u atau η_II) untuk menilai apakah desain suatu PLTP sudah optimal atau masih di bawah standar industri.</p>
<h4>Poin bahasan</h4>
<p>Rentang benchmark global (berdasarkan kompilasi DiPippo): Dry steam (50–70% dengan nilai puncak ~65% di Larderello/Darajat), Double-flash (42–55%), Single-flash (30–42%), Binary ORC (25–45% tergantung suhu dan tipe pendingin), dan Kalina (35–48% pada suhu air dingin); mengapa dry steam paling efisien (tidak ada brine sisa bersuhu tinggi yang dibuang).</p>
<h4>Definisi &amp; notasi</h4>
<p>η_II = η_u = Ẇ_net / Ė_masuk = efisiensi pemanfaatan eksergi total pembangkit (%).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung eksergi spesifik masuk dari fluida reservoir/kepala sumur e_in = (h_in − h₀) − T₀(s_in − s₀). 2) Kalikan dengan ṁ_total untuk mendapat Ė_masuk.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua pembangkit beroperasi di wilayah sama (T₀ = 298,15 K): Pembangkit A (dry steam, ṁ = 80 kg/s uap 235 °C, e_in = 980 kJ/kg, Ė_in = 78.400 kW) menghasilkan Ẇ_net = 44.000 kW, memberi η_II = 44.000 / 78.400 = 56,1% (masuk rentang wajar dry steam). Latihan: evaluasi apakah sebuah PLTP binary bersuhu 140 °C (e_in = 76 kJ/kg.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan lintas negara wajib menyertakan perbedaan suhu lingkungan mati T₀ (misalnya 5 °C di Islandia vs 25 °C di Indonesia).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kinerja termodinamika murni dengan faktor biaya investasi pada Subbab 15.D.</p>
<h4>Kesalahan umum</h4>
<p>Menilai bahwa PLTP binary bersuhu 140 °C dengan η_II = 35% berkinerja buruk hanya karena kalah dari PLTP dry steam (η_II = 60%), padahal 35% sudah sangat baik untuk kelas suhu rendah.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 4 & 11–22; J. W. Tester et al., Sustainable Energy: Choosing Among Options, Edisi ke-2, MIT Press (2012), Bab 11.</p>
</details>
<details>
<summary><h3>D. Indikator Biaya Spesifik Energi (LCOE) Berbasis Termodinamika</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggabungan fungsi biaya komponen pembangkit dengan laju produksi listrik untuk memperkirakan biaya pokok pembangkitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun model termoekonomi sederhana yang menghubungkan luas penukar kalor, kapasitas turbin, dan biaya sumur atas LCOE pembangkit.</p>
<h4>Poin bahasan</h4>
<p>Komponen biaya modal PLTP: pengeboran sumur (35–50% biaya total pada lapangan baru), sistem pengumpulan uap, pulau daya (power island: turbin, generator, kondensor, penukar kalor, menara pendingin); fungsi skala biaya peralatan Z_k = Z_ref · (X_k / X_ref)^α (eksponen 0,6–0,8).</p>
<h4>Definisi &amp; notasi</h4>
<p>CAPEX_total = total biaya investasi ($); CRF = Capital Recovery Factor = [i(1+i)^n] / [(1+i)^n − 1].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung CRF untuk tingkat diskonto i dan umur ekonomis n tahun. 2) Hitung energi listrik bersih tahunan: E_tahunan = Ẇ_net (MW) × 8.760 × CF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu PLTP ORC 10 MW_net memiliki biaya sumur dan pipa $18 juta, biaya pembangkit permukaan $22 juta (CAPEX = $40 juta), O&M tahunan $1,4 juta, i = 8% (0,08), n = 25 tahun, dan CF = 0,90. CRF = [0,08 × (1,08)^25] / [(1,08)^25 − 1] = 0,5479 / 5,8485 = 0,09368. Latihan: hitung LCOE baru jika optimasi siklus dengan penambahan biaya pembangkit $2 juta mampu menaikkan Ẇ_net menjadi 11.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pajak penghasilan korporasi, insentif fiskal panas bumi, maupun mekanisme tarif bertingkat (feed-in tariff) regulasi (cakupan Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menyediakan fungsi tujuan ekonomi yang digunakan dalam optimasi multi-objektif pada Subbab 15.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengoptimalkan komponen termodinamika hingga mencapai efisiensi maksimum teoretis (misalnya ΔT_pp = 1 °C) tanpa memperhitungkan lonjakan eksponen luas dan biaya penukar kalor.</p>
<p><strong>Sumber:</strong> A. Bejan, G. Tsatsaronis, & M. Moran, Thermal Design and Optimization, Wiley (1996), Bab 7 & 8; Sylvain Quoilin et al., Energy Vol. 36 (2011), 113–122.</p>
</details>
<details>
<summary><h3>E. Optimasi Multi-Objektif antara Daya Bersih dan Luas Perpindahan Panas</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pencarian front Pareto yang menyeimbangkan keluaran daya listrik bersih maksimum dengan ukuran fisik penukar kalor minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menafsirkan kurva Pareto antara daya bersih (atau η_II) dan rasio UA/Ẇ_net untuk memilih titik desain teknik yang seimbang.</p>
<h4>Poin bahasan</h4>
<p>Konflik dua tujuan di siklus ORC dan hibrida: mengecilkan ΔT_pp dan ITD menaikkan Ẇ_net tetapi melambungkan nilai UA_total (m²·K atau W/K) secara asimtotik; metrik ukuran fisik spesifik: rasio luas penukar kalor per kilowatt bersih (A_total / Ẇ_net dalam m²/kW).</p>
<h4>Definisi &amp; notasi</h4>
<p>UA_total = Σ (Q̇_HX / ΔT_lm) = konduktansi termal total semua penukar kalor (kW/K); A_spesifik = A_total / Ẇ_net (m²/kW).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan dua fungsi objektif: maksimalkan f₁ = Ẇ_net(P_evap, T_cond, ΔT_pp) dan minimalkan f₂ = A_total(P_evap, T_cond, ΔT_pp). 2) Sapu nilai ΔT_pp dari 2 °C hingga 15 °C dan catat pasangan (Ẇ_net, A_total). 3) Pilih titik di sekitar siku kurva di mana laju pertambahan biaya penukar kalor mulai melampaui pendapatan listrik tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada perancangan unit ORC berkapasitas ~5 MW, pengubahan ΔT_pp evaporator dari 12 °C ke 6 °C menaikkan daya bersih +420 kW (+8,4%) dengan tambahan luas penukar kalor +650 m² (biaya tambahan ~$260.000, setara $619/kW tambahan — sangat ekonomis). Latihan: hitung luas spesifik A_spesifik pada titik ΔT_pp = 6 °C jika luas awal pada 12 °C adalah 1.200 m² untuk daya awal 5.000 kW.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan fokus pada interpretasi rekayasa termoekonomi hasil Pareto, bukan pengkodean algoritma NSGA-II secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menutup kerangka analitis Bab 15 dan menjadi bekal untuk mengevaluasi desain nyata PLTP Indonesia pada Bab 16 dan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik ujung front Pareto dengan daya maksimum absolut pada ΔT_pp = 1 °C yang membuat ukuran evaporator dan kondensor tidak layak secara komersial.</p>
<p><strong>Sumber:</strong> F. Heberle & D. Brüggemann, Appl. Therm. Eng. Vol. 30 (2010), 1326–1332; A. Bejan, G. Tsatsaronis, & M. Moran, Thermal Design and Optimization, Wiley (1996), Bab 9.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Studi Kasus Sistem Dry Steam dan Single-Flash di Indonesia</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada karakteristik termodinamika sistem konversi (dry steam & single-flash), parameter operasi fluida, dan tantangan teknis lapangan pada PLTP eksisting di Indonesia, bukan aspek sejarah korporasi atau perizinan (Buku 10 & 11).</p>
<details>
<summary><h3>A. Analisis Sistem Dry Steam pada PLTP Kamojang (235 MW) dan Darajat (270 MW)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dua lapangan dominasi uap kelas dunia di Jawa Barat yang menjadi tulang punggung pengembangan panas bumi Indonesia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan konfigurasi unit, tekanan masuk turbin, dan konsumsi uap spesifik pada PLTP Kamojang dan PLTP Darajat.</p>
<h4>Poin bahasan</h4>
<p>PLTP Kamojang (PGE, total 235 MW: Unit 1 30 MW beroperasi 1983, Unit 2–3 tiap 55 MW, Unit 4 60 MW, dan Unit 5 35 MW dengan sebagian unit berkinerja dry steam / flash terintegrasi); PLTP Darajat (Star Energy Geothermal, total 270 MW: Unit 1 55 MW, Unit 2 95 MW, Unit 3 120 MW).</p>
<h4>Definisi &amp; notasi</h4>
<p>Unit monoblok = 1 unit turbin-generator mandiri; SSC Kamojang/Darajat ≈ 6,8–7,5 kg uap/kWh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kebutuhan aliran uap total untuk kapasitas tertentu memakai SSC lapangan: ṁ_uap (kg/s) = (Ẇ_MW × 1.000 × SSC) / 3.600. 2) Evaluasi rasio efisiensi pemanfaatan η_u atas eksergi uap jenuh ~235 °C (e ≈ 980 kJ/kg).</p>
<h4>Contoh &amp; latihan</h4>
<p>Unit 3 PLTP Darajat berkapasitas 120 MW beroperasi dengan uap kering pada tekanan masuk turbin ~8–10 bar abs dan konsumsi uap spesifik SSC ≈ 6,9 kg/kWh. Laju alir massa uap yang diperlukan ke turbin adalah ṁ_uap = (120.000 × 6,9) / 3.600 = 230 kg/s. Latihan: hitung total kebutuhan laju alir uap untuk keseluruhan kapasitas 270 MW di Darajat dengan asumsi SSC rata-rata 7.</p>
<h4>Batas Cakupan</h4>
<p>Data kapasitas unit mengikuti catatan resmi Kementerian ESDM dan operator; variasi musiman beban atau pemeliharaan terjadwal tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan seluruh teori siklus dry steam Bab 3 pada lapangan nyata Indonesia dan menjadi pembanding atas lapangan single-flash di Subbab 16.B–16.D.</p>
<h4>Kesalahan umum</h4>
<p>Menggeneralisasi bahwa seluruh lapangan panas bumi di Indonesia bertipe dry steam seperti Kamojang dan Darajat, padahal mayoritas lapangan Indonesia bertipe dominasi air (liquid-dominated).</p>
<p><strong>Sumber:</strong> Ditjen EBTKE ESDM, Potensi dan Pemanfaatan Panas Bumi Indonesia (2018/2024); R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 22.</p>
</details>
<details>
<summary><h3>B. Sistem Single-Flash Suhu Tinggi: PLTP Salak (377 MW) dan Wayang Windu (227 MW)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dua lapangan single-flash terbesar di Jawa Barat yang memproduksi fluida dua fasa berentalpi tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguraikan desain sistem pengumpulan dua fasa, tekanan separator, dan pengelolaan brine pada PLTP Gunung Salak dan Wayang Windu.</p>
<h4>Poin bahasan</h4>
<p>PLTP Awibengkok-Salak (Star Energy Geothermal Salak, total 377 MW: 3 × 60 MW dan 3 × 65,5 MW) dengan sistem dominasi cair suhu tinggi (~240–300 °C) dan separator terpusat maupun per klaster; PLTP Wayang Windu (Star Energy Geothermal Wayang Windu, total 227 MW: Unit 1 117 MW dan Unit 2 110 MW — salah satu unit turbin single-flash tunggal terbesar di dunia) pada zona transisi dua fasa/tudung uap berentalpi tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unit 110–117 MW single-cylinder / double-flow = turbin uap single-flash berkapasitas besar; entalpi fluida produksi Wayang Windu ~1.800–2.400 kJ/kg akibat kontribusi zona dominasi uap atas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi perbedaan kualitas uap x_sep pada reservoir air murni Salak (~20–28%) dibanding sumur berentalpi tinggi Wayang Windu (45–80%). 2) Hitung laju brine yang harus diinjeksikan kembali: ṁ_brine = ṁ_uap · (1 − x_sep) / x_sep.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sebuah blok 65,5 MW single-flash di lapangan berkarakteristik Salak dengan tekanan separator 0,65 MPa (h_g = 2.759,6 kJ/kg; h_f = 684,1 kJ/kg) dan SSC turbin ~7,4 kg/kWh, laju alir uap dibutuhkan adalah ṁ_uap = (65.500 × 7,4) / 3.600 = 134,6 kg/s. Latihan: hitung ulang ṁ_brine jika lapangan memiliki zona entalpi lebih tinggi dengan x_sep = 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perubahan bertahap entalpi sumur individu akibat interaksi rekahan geologi lokal.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan implementasi skala masif siklus single-flash Bab 4 dan melengkapi spektrum PLTP Sumatera serta Sulawesi di Subbab 16.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap PLTP Wayang Windu sebagai dry steam murni hanya karena entalpi beberapa sumurnya tinggi, padahal sistem pemrosesannya memakai separator single-flash untuk menangani fraksi brine.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 22; S. K. Sanyal et al., Reservoir Management of the Awibengkok (Salak) and Wayang Windu Geothermal Fields, Proc. WGC (2015).</p>
</details>
<details>
<summary><h3>C. Operasi Single-Flash di Sumatera dan Sulawesi: PLTP Ulubelu (220 MW) dan Lahendong (120,5 MW)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sistem konversi single-flash di luar Pulau Jawa, termasuk integrasi unit biner skala kecil di Lahendong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menganalisis struktur klaster unit 55 MW di Ulubelu dan unit 20 MW di Lahendong serta strategi stabilisasi tekanan pemisahannya.</p>
<h4>Poin bahasan</h4>
<p>PLTP Ulubelu di Lampung (PGE, total 220 MW: 4 × 55 MW Unit 1–4) memakai siklus single-flash pada fluida dominasi cair bersuhu ~260–280 °C; PLTP Lahendong di Sulawesi Utara (PGE, total 120,5 MW: 6 × 20 MW single-flash pada Unit 1–6 plus unit biner ORC 0,5 MW).</p>
<h4>Definisi &amp; notasi</h4>
<p>Standardisasi modul 20 MW / 55 MW = pendekatan desain berulang (standardized plant) untuk mempercepat konstruksi dan mempermudah ketersediaan suku cadang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi beban total sumur pada lapangan berklaster: jumlahkan ṁ_uap dari beberapa separator klaster pada tekanan header yang seragam menuju turbin 20 MW atau 55 MW. 2) Hitung potensi daya tambahan bila brine sisa dari 4 unit Ulubelu (total 220 MW) dilewatkan ke unit bottoming ORC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada PLTP Ulubelu (4 × 55 MW = 220 MW), misalkan tiap unit 55 MW membutuhkan uap ~115 kg/s pada tekanan masuk turbin ~0,6 MPa dengan fraksi uap rata-rata separator x_sep = 0,24. Latihan: hitung kebutuhan laju uap total untuk 6 unit × 20 MW di Lahendong jika SSC rata-rata adalah 8.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proyeksi ekspansi unit baru maupun jaringan transmisi listrik Sumatera/Sulawesi Utara (cakupan Buku 10).</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan keseragaman prinsip single-flash di luar Jawa dan membuka peluang bottoming binary yang dibahas lebih lanjut di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mencampurkan langsung brine dari sumur berkadar pH asam dengan sumur netral bikarbonat dalam satu pipa tanpa uji kompatibilitas kimia yang dapat memicu korosi atau pengendapan mendadak.</p>
<p><strong>Sumber:</strong> PT Pertamina Geothermal Energy Tbk, Laporan Keberlanjutan & Profil Wilayah Kerja Panas Bumi (Ulubelu & Lahendong, 2024/2025); Ditjen EBTKE ESDM, Sebaran PLTP Indonesia.</p>
</details>
<details>
<summary><h3>D. Dampak NCG Tinggi dan Pengendalian Silika pada PLTP Dieng (60 MW) dan Patuha (55 MW)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dua lapangan bersuhu sangat tinggi di Jawa Tengah dan Jawa Barat yang menghadapi tantangan NCG dan polimerisasi silika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi dampak kandungan NCG tinggi atas sistem ekstraksi gas serta strategi pengelolaan silika di PLTP Dieng dan Patuha.</p>
<h4>Poin bahasan</h4>
<p>PLTP Dieng (PT Geo Dipa Energi, Unit 1 60 MW single-flash + Small Scale 10 MW): suhu reservoir sangat tinggi (&gt;300 °C) menyebabkan konsentrasi silika terlarut tinggi dan risiko kerak di pipa brine serta penurunan kapasitas sumur akibat silika-sulfida; PLTP Patuha (PT Geo Dipa Energi, Unit 1 55 MW single-flash): karakteristik fluida dengan kandungan NCG cukup signifikan (~2–3% berat atau lebih pada beberapa sumur) yang menuntut kapasitas sistem ekstraktor gas hibrida (SJE + LRVP) lebih besar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hibrida SJE-LRVP = kombinasi Steam Jet Ejector tahap pertama dan Liquid-Ring Vacuum Pump tahap kedua untuk menghemat konsumsi uap penggerak pada NCG menengah-tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung beban massa NCG masuk kondensor: ṁ_NCG = f_NCG · ṁ_uap. 2) Hitung kehilangan daya ekuivalen akibat pemakaian uap penggerak SJE dibanding pemakaian daya listrik LRVP. 3) Periksa SSI pada suhu brine keluaran separator sesuai metode Subbab 6.A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah unit 55 MW menyerap ṁ_uap = 115 kg/s dengan kadar NCG rata-rata 2,5% berat, hingga sistem vakum harus mengeluarkan ṁ_NCG = 0,025 × 115 = 2,875 kg/s gas dari tekanan kondensor 10 kPa. Latihan: hitung SSI di Dieng jika suhu reservoir 310 °C memberi C_SiO2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas proyek ekspansi Dieng Unit 2 dan Patuha Unit 2 dari sisi pembiayaan maupun pembebasan lahan.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan langsung prinsip NCG (Subbab 3.D) dan kendala kimia silika (Bab 6) pada dua studi kasus PLTP aktif di Indonesia.</p>
<h4>Kesalahan umum</h4>
<p>Memilih tekanan separator terlalu rendah di lapangan bersuhu &gt;300 °C seperti Dieng untuk mengejar fraksi uap maksimum, yang justru memicu pengendapan silika masif di jalur brine dan sumur injeksi.</p>
<p><strong>Sumber:</strong> PT Geo Dipa Energi (Persero), Laporan Tahunan dan Kinerja Operasional PLTP Dieng & Patuha (2023/2024); S. P. Putro et al., Silica Scaling Mitigation Strategy in Dieng Geothermal Field, Proceedings Indonesia International Geothermal Convention & Exhibition (IIGCE).</p>
</details>
<details>
<summary><h3>E. Pelajaran Rekayasa dari Penurunan Tekanan Reservoir pada Lapangan Matang</h3></summary>
<p><strong>Catatan:</strong> Memeriksa adaptasi termodinamika sistem konversi permukaan setelah puluhan tahun beroperasi ketika tekanan kepala sumur menurun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan opsi modifikasi sistem konversi permukaan (derating tekanan, penambahan sumur, atau konversi turbin tekanan rendah) pada lapangan matang.</p>
<h4>Poin bahasan</h4>
<p>Fenomena penurunan tekanan reservoir (pressure drawdown) setelah 15–30 tahun operasi pada lapangan matang seperti Kamojang atau Salak; penyusutan tekanan masuk turbin di bawah nilai desain awal hingga efisiensi nosel menurun.</p>
<h4>Definisi &amp; notasi</h4>
<p>Decline rate = laju penurunan kapasitas produksi uap tahunan (% per tahun, lazimnya 2–4%/tahun tanpa sumur susulan); sliding-pressure operation = penurunan tekanan masuk turbin mengikuti penurunan tekanan sumur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi rasio laju massa uap saat ini atas laju uap desain (ṁ / ṁ_desain). 2) Gunakan hukum Stodola (ellipse law) untuk memperkirakan tekanan masuk turbin baru saat aliran berkurang: P_in,baru ≈ P_in,desain · (ṁ_baru / ṁ_desain) · √(T_in,baru / T_in,desain) pada area nosel tetap. 3) Hitung penurunan daya dan evaluasi kapan modifikasi area nosel menguntungkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Turbin 55 MW awalnya dirancang untuk P_in,desain = 0,80 MPa (8 bar) dengan ṁ_desain = 105 kg/s. Setelah 20 tahun, laju alir uap yang tersisa dari sumur-sumur eksisting turun menjadi 84 kg/s (80% dari desain). Latihan: hitung tekanan masuk baru bila aliran turun menjadi 70% dari kondisi desain.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan numerik reservoir TOUGH2 maupun penjadwalan pengeboran sumur make-up (cakupan Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Menutup studi kasus dry steam dan single-flash Bab 16 sebelum beralih ke sistem double-flash, binary, dan hibrida di Indonesia pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan katup kontrol turbin (governor valve) mencekik uap secara berlebihan pada lapangan yang mulai melemah tekanannya alih-alih menerapkan operasi sliding pressure, hingga membuang eksergi secara percuma.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 7 & 11; M. A. Grant & P. F. Bixley, Geothermal Reservoir Engineering, Ed. 2, Academic Press (2011), Bab 11.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Sistem Double-Flash, Binary, dan Hibrida di Indonesia</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada analisis rekayasa sistem konversi non-single-flash (double-flash, GCCU, binary ORC) pada proyek PLTP modern di Indonesia serta peluang pemanfaatan langsungnya.</p>
<details>
<summary><h3>A. Analisis Konfigurasi Double-Flash di PLTP Muara Laboh (85 MW)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerapan pertama teknologi double-flash skala utilitas modern di Indonesia pada lapangan Muara Laboh, Sumatera Barat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguraikan alasan pemilihan sistem double-flash di PLTP Muara Laboh dan keunggulan ekstraksi energinya dibanding skema single-flash.</p>
<h4>Poin bahasan</h4>
<p>PLTP Muara Laboh Unit 1 (PT Supreme Energy Muara Laboh, 85 MW komersial sejak Desember 2019); kondisi reservoir dominasi air bersuhu menengah-tinggi (~235–260 °C) dengan kadar kimia silika yang memungkinkan tahap flash kedua secara terkendali.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unit 1 Muara Laboh = 85 MW double-flash dual-admission condensing steam turbine; tahap HP & LP = pemisah tekanan tinggi dan flasher tekanan rendah terintegrasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan parameter representatif reservoir 245 °C (h₁ = 1.061,4 kJ/kg) dengan T_cond = 45,8 °C. 2) Terapkan aturan sepertiga (Subbab 5.C) untuk memperoleh suhu pemisah HP (~178 °C, ~0,96 MPa) dan LP (~112 °C, ~0,15 MPa). 3) Hitung x_HP dan y_LP serta perbandingan daya atas single-flash pada laju alir sumur yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menggunakan parameter representatif fluida 245 °C (h₁ = 1.061,4 kJ/kg) pada pola double-flash dengan P_HP = 0,8 MPa (T = 170,4 °C; h_f = 721,1; h_fg = 2.048,0) dan P_LP = 0,16 MPa (T = 113,3 °C; h_f = 475,3; h_fg = 2.221,5): x_HP = (1.061,4 − 721,1) / 2.048,0 = 0,1662, dan y_LP = (1 − 0,1662) × (721,1 − 475,3) / 2.221,5 = 0,0923. Latihan: periksa kelayakan silika pada 113.</p>
<h4>Batas Cakupan</h4>
<p>Parameter termodinamika spesifik yang dipakai merupakan representasi teknik dari tipe lapangan dominasi air double-flash; data operasional internal proprietary tidak diklaim.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung teori double-flash Bab 5 pada studi kasus nyata Indonesia dan dibandingkan dengan pendekatan GCCU Sarulla di Subbab 17.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira PLTP Muara Laboh memakai siklus biner seperti Sarulla, padahal Muara Laboh Unit 1 memakai turbin uap double-flash murni.</p>
<p><strong>Sumber:</strong> PT Supreme Energy Muara Laboh, Profil Proyek PLTP Muara Laboh (85 MW Double-Flash); Ditjen EBTKE ESDM, Laporan Kinerja Panas Bumi Indonesia.</p>
</details>
<details>
<summary><h3>B. Sistem Combined Flash-Binary Skala Besar di PLTP Sarulla (330 MW)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa implementasi Geothermal Combined Cycle Unit (GCCU) berkapasitas terbesar di Indonesia pada WKP Sibual-buali, Sumatera Utara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menganalisis struktur 3 × 110 MW GCCU di PLTP Sarulla dan keunggulan manajemen NCG serta brine-nya.</p>
<h4>Poin bahasan</h4>
<p>PLTP Sarulla (Sarulla Operations Ltd., total 330 MW: Unit SIL-1, NIL-1, NIL-2 tiap 110 MW); alasan pemilihan GCCU (gabungan turbin uap back-pressure + modul OEC ORC): fleksibilitas menghadapi sumber fluida dua fasa dan brine bertekanan serta kadar NCG yang bervariasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>SIL & NIL = Silangkitang dan Namora-I-Langit (dua area reservoir di WKP Sarulla); GCCU 110 MW = blok integrasi turbin uap + modul OEC kondensasi uap dan brine.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi efisiensi pemanfaatan keseluruhan blok GCCU dibanding single-flash pada fluida sumber bersuhu menengah-tinggi dengan kadar NCG sedang-tinggi. 2) Hitung penghematan air akibat penggunaan ACC pada sisi ORC dibanding menara pendingin basah pada turbin uap kondensasi 110 MW.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 1 blok 110 MW dibangun sebagai turbin uap kondensasi single-flash penuh dengan menara pendingin basah, laju penguapan air di menara pendingin mencapai ~170 kg/s (~5,3 juta ton air/tahun per blok), yang mayoritas berasal dari kondensat uap turbin. Latihan: hitung total massa air kondensat yang berhasil dipertahankan untuk injeksi per tahun pada ketiga blok (330 MW) dengan faktor kapasitas 92%.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas aspek konsorsium investor maupun permasalahan teknis sumur individu di area NIL dan SIL.</p>
<h4>Keterkaitan</h4>
<p>Memperdalam studi konsep Subbab 10.C dengan tinjauan neraca air injeksi dan membandingkannya dengan binary modular penuh di Sorik Marapi (Subbab 17.C).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap GCCU selalu lebih murah per kW daripada single-flash pada reservoir berentalpi sangat tinggi dan NCG sangat rendah, padahal keunggulan GCCU paling menonjol saat brine melimpah, NCG moderat-tinggi, atau air injeksi wajib dijaga 100%.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 22; Ormat Technologies, Sarulla 330 MW Geothermal Power Project Technical Case Study (2018).</p>
</details>
<details>
<summary><h3>C. Pengembangan Siklus Biner Modular di PLTP Sorik Marapi (200 MW)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa proyek pembangkit biner ORC skala besar bertahap (modular) di Mandailing Natal, Sumatera Utara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan keunggulan strategi pembangunan bertahap (modular binary ORC) pada PLTP Sorik Marapi dalam mengurangi risiko investasi awal.</p>
<h4>Poin bahasan</h4>
<p>PLTP Sorik Marapi (PT Sorik Marapi Geothermal Power, kapasitas terpasang bertahap mencapai ~200 MW melalui Unit 1–5 sejak 2019–2024); arsitektur unit OEC modular (~15–25 MW per modul ORC atau kombinasi modul yang menyusun kapasitas 33–50 MW per tahap COD).</p>
<h4>Definisi &amp; notasi</h4>
<p>Modular COD = Commercial Operation Date bertahap per blok daya (45 MW, 45 MW, 50 MW, 33 MW, 27 MW); modular ORC = pemasangan beberapa unit pembangkit pabrikasi standar secara paralel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi pengaruh modularitas atas keandalan pembangkit: jika 1 dari N modul ORC mengalami gangguan, ketersediaan kapasitas lapangan tetap (N − 1) / N × 100%. 2) Hitung kebutuhan laju alir kalor total Q̇_in untuk satu blok 45 MW jika efisiensi bersih ORC rata-rata adalah 13,5%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk menggerakkan satu blok biner ORC berkapasitas bersih 45 MW pada efisiensi bersih rata-rata 13,5%, laju kalor yang harus dipindahkan dari fluida panas bumi (uap + brine terpisah) ke dalam penukar kalor ORC adalah Q̇_in = 45.000 / 0,135 = 333.333 kW_th (333,3 MW_th). Latihan: hitung total kalor yang dilepas ke atmosfer melalui kondensor ACC pada blok 45 MW itu (Q̇_rej = Q̇_in − Ẇ_net).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas aspek K3 insiden operasional lapangan atau regulasi ketenagakerjaan (cakupan Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan skala komersial siklus biner Bab 7–8 di Indonesia dan membuka peluang pemasangan unit serupa sebagai bottoming plant di Subbab 17.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pembangkit biner ORC hanya cocok untuk skala kecil (&lt;5 MW), padahal proyek seperti Sorik Marapi dan Ngatamariki membuktikan kelayakan biner ORC hingga ratusan megawatt.</p>
<p><strong>Sumber:</strong> Ditjen EBTKE ESDM, Daftar Pembangkit Listrik Tenaga Panas Bumi Indonesia (2024); ResearchGate / Putriyana et al., Binary Power Plant Potential in Indonesia's Future Geothermal Projects (2022/2026).</p>
</details>
<details>
<summary><h3>D. Potensi Unit Bottoming Binary pada Brine Buang PLTP Eksisting di Indonesia</h3></summary>
<p><strong>Catatan:</strong> Memeriksa peluang teknis penambahan kapasitas listrik nasional tanpa mengebor sumur produksi baru lewat pemanfaatan brine sisa PLTP single-flash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyaring PLTP single-flash eksisting di Indonesia yang paling prospektif untuk dipasangi unit bottoming binary ORC.</p>
<h4>Poin bahasan</h4>
<p>Identifikasi lapangan dengan aliran brine sisa besar pada suhu 150–185 °C (misalnya Salak, Ulubelu, Lahendong, Karaha, Lumut Balai, Rantau Dedap); proyek percontohan binary skala kecil 500 kW di Lahendong oleh BPPT/PGE serta unit binary di berbagai lapangan dunia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Brine bottoming potential = daya bersih tambahan (MW) dari pendinginan brine keluar separator existing hingga batas T_min,SiO2; zero-drilling capacity = tambahan MW tanpa pemboran sumur produksi baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Data untuk setiap PLTP single-flash: laju massa brine ṁ_brine, suhu keluar separator T_sep, dan kadar silika C_SiO2,brine. 2) Tentukan batas aman pendinginan T_min,SiO2 agar SSI ≤ 1,0 (atau ≤ 1,1 dengan perlakuan kimia). 3) Hitung ΔT_aman = T_sep − T_min,SiO2. 4) Hitung potensi daya: Ẇ_pot = ṁ_brine · c_p · ΔT_aman · η_ORC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah PLTP single-flash 55 MW membuang ṁ_brine = 320 kg/s pada T_sep = 165 °C (c_p = 4,34 kJ/kg·K) dengan kadar silika C_brine = 610 ppm. Latihan: hitung potensi penambahan daya jika 50% dari ~3.500 kg/s brine panas PLTP single-flash Indonesia dapat didinginkan 35 °C dengan η_ORC = 11.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas aspek hukum perubahan amandemen kontrak jual beli listrik (PPA) antara IPP dan PLN untuk tambahan kapasitas bottoming.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori hibrida flash-binary (Subbab 10.A) dan kendala silika (Bab 6) dengan realitas infrastruktur PLTP di Indonesia.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung potensi bottoming binary pada seluruh PLTP Indonesia dengan asumsi brine boleh didinginkan sampai 70 °C seperti di Eropa, tanpa mengoreksi batas silika yang tinggi pada reservoir vulkanik Indonesia.</p>
<p><strong>Sumber:</strong> Putriyana et al., Binary Power Plant Potential in Indonesia's Future Geothermal Projects, Proceedings / Journal of Geothermal Research (2022); R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 9.</p>
</details>
<details>
<summary><h3>E. Peluang Pemanfaatan Langsung dan Cascade di Sektor Agroindustri Nusantara</h3></summary>
<p><strong>Catatan:</strong> Memeriksa prospek integrasi panas bumi non-listrik di sekitar WKP Indonesia untuk mendukung hilirisasi pertanian dan pariwisata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan komoditas agroindustri lokal di sekitar wilayah panas bumi Indonesia beserta kebutuhan suhu dan skema penukar kalornya.</p>
<h4>Poin bahasan</h4>
<p>Posisi strategis banyak WKP Indonesia yang berada di dataran tinggi sentra perkebunan (Kamojang/Wayang Windu/Patuha untuk teh & kopi Jawa Barat; Dieng untuk kentang & jamur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Agro-geothermal cluster = kawasan terpadu pengeringan/pengolahan hasil tani di dekat pad sumur atau stasiun injeksi; solar-equivalent saving = jumlah liter BBM/gas LPG yang digantikan oleh panas geotermal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi suhu proses komoditas target (50–90 °C untuk pengeringan kopi/teh/kopra; 95–120 °C untuk sterilisasi atau pendingin absorpsi). 2) Gunakan loop air bersih sekunder lewat PHE (Subbab 12.B) untuk memastikan produk pangan tidak terkontaminasi H₂S atau logam berat. 3) Hitung penghematan biaya bahan bakar tahunan petani/koperasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Koperasi kopi di sekitar WKP Jawa Barat atau Sumatera mengeringkan 500 ton kopi gelondong per musim (memerlukan penguapan ~220 ton air). Latihan: hitung pengurangan emisi CO₂ tahunan dari penghematan 26.700 liter solar itu (faktor emisi solar ≈ 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas aspek perizinan pemanfaatan langsung sesuai PP Panas Bumi (cakupan Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menutup studi kasus Indonesia Bab 17 dengan menggabungkan prinsip Diagram Lindal (Bab 12) dan mengantarkan ke sintesis keputusan teknologi pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengalirkan uap geotermal mentah yang masih mengandung H₂S langsung ke ruang pengering bahan pangan tanpa penukar kalor isolasi.</p>
<p><strong>Sumber:</strong> World Bank ESMAP, Direct Utilization of Geothermal Resources (2023), Bab 2 & Lampiran A; Badan Geologi / Ditjen EBTKE ESDM, Pemanfaatan Langsung Energi Panas Bumi di Indonesia.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Metodologi Pemilihan Teknologi Konversi dan Evaluasi Keberlanjutan</h2></summary>
<p><strong>Catatan:</strong> Membatasi bahasan pada kerangka pengambilan keputusan pemilihan siklus konversi, jejak karbon/air/lahan siklus hidup, keberlanjutan injeksi balik, dan prospek teknologi masa depan, bukan penyusunan dokumen AMDAL formal (Buku 11).</p>
<details>
<summary><h3>A. Matriks Keputusan Pemilihan Siklus Berdasarkan Suhu, NCG, dan Silika</h3></summary>
<p><strong>Catatan:</strong> Memeriksa alur sistematis (decision tree) untuk memilih arsitektur siklus konversi optimum dari data uji sumur awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan matriks keputusan multi-kriteria guna menentukan apakah suatu lapangan baru paling tepat dibangun sebagai dry steam, single-flash, double-flash, ORC, atau GCCU.</p>
<h4>Poin bahasan</h4>
<p>Lima parameter input utama dari uji sumur: (1) fasa dominan dan suhu reservoir T_res, (2) entalpi fluida h_res, (3) kadar NCG (% berat uap), (4) konsentrasi silika dan TDS brine, dan (5) ketersediaan air pendingin serta suhu udara ambien; cabang keputusan: uap kering + NCG &lt;3% ke Dry Steam.</p>
<h4>Definisi &amp; notasi</h4>
<p>Decision matrix = tabel skoring terbobot antar kandidat teknologi; cut-off NCG = batas kadar gas di mana turbin uap kondensasi langsung kehilangan keunggulan ekserginya (~3–5% berat).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Lakukan penyaringan fasa & suhu: T &lt; 175 °C (dominasi cair) langsung mengarah ke ORC/Kalina. 2) Untuk T ≥ 180 °C, hitung SSI pada tekanan flash tahap kedua; jika SSI &gt; 1,1 tanpa modifikasi pH, gugurkan double-flash murni dan bandingkan single-flash vs flash-binary GCCU. 3) Evaluasi penalti daya ekstraktor gas bila NCG &gt; 3% untuk memilih antara turbin kondensasi dengan LRVP atau binary tertutup.</p>
<h4>Contoh &amp; latihan</h4>
<p>Lapangan uji X memiliki data: dominasi cair T_res = 225 °C (h₁ = 967 kJ/kg), kadar NCG dalam uap mencapai 4,5% berat, silika reservoir 390 ppm, dan lokasi berada di pulau kering dengan suhu udara siang 32 °C. Latihan: tentukan pilihan teknologi terbaik untuk Lapangan Y bersuhu 255 °C.</p>
<h4>Batas Cakupan</h4>
<p>Keputusan ini mencakup kelayakan rekayasa proses konversi; kepastian cadangan terbukti (proven reserves) berasal dari studi eksplorasi Buku 09.</p>
<h4>Keterkaitan</h4>
<p>Mensintesis seluruh bab teknologi konversi (Bab 3–11 dan 14–17) ke dalam satu kerangka rekayasa terpadu.</p>
<h4>Kesalahan umum</h4>
<p>Memilih teknologi pembangkit berdasarkan preferensi vendor semata tanpa menyusun matriks kesesuaian kimia fluida dan suhu ambien lokasi.</p>
<p><strong>Sumber:</strong> R. DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5–9; Subir K. Sanyal, Geothermal Power Plant Design Considerations, GRC Transactions (2004).</p>
</details>
<details>
<summary><h3>B. Perbandingan Jejak Karbon Siklus Hidup (Life-Cycle GHG) Antar Sistem</h3></summary>
<p><strong>Catatan:</strong> Memeriksa emisi gas rumah kaca sepanjang umur pembangkit geotermal (konstruksi, operasi pelepasan NCG alami, dan dekomisioning) dibanding pembangkit fosil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung intensitas emisi operasional (g CO₂-eq/kWh) dari pelepasan NCG di sistem terbuka vs sistem loop tertutup.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan emisi siklus terbuka (dry steam dan flash melepaskan CO₂ terlarut dari reservoir melalui menara pendingin/ejektor, rata-rata global ~122 g CO₂/kWh dengan sebaran luas 15–500 g/kWh tergantung geologi lokal) vs siklus biner tertutup (hampir nol emisi operasional karena gas tetap terlarut dalam brine dan diinjeksikan kembali ke reservoir); perbandingan dengan PLTU batu bara (~820–1.000 g CO₂/kWh) dan PLTG gas (~450–490 g CO₂/kWh).</p>
<h4>Definisi &amp; notasi</h4>
<p>EF_op = intensitas emisi gas rumah kaca operasional (g CO₂/kWh); LCA = Life-Cycle Assessment (g CO₂-eq/kWh termasuk konstruksi sumur dan baja).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung emisi operasional dari aliran uap turbin: ṁ_CO2 = ṁ_uap · f_NCG · f_CO2_dalam_NCG. 2) Bagi dengan daya listrik bersih (dalam kW) dan konversi detik ke jam: EF_op (g/kWh) = (ṁ_CO2 [kg/s] × 3.600 × 1.000) / Ẇ_net [kW]. 3) Tambahkan komponen emisi konstruksi/pemboran (~15–35 g CO₂-eq/kWh) untuk memperoleh LCA total.</p>
<h4>Contoh &amp; latihan</h4>
<p>PLTP single-flash menghasilkan Ẇ_net = 50.000 kW dengan laju uap ṁ_uap = 105 kg/s (SSC = 7,56 kg/kWh). Kadar NCG uap adalah 1,2% berat, dan 92% dari massa NCG itu berupa CO₂. Latihan: hitung EF_op jika kadar NCG mencapai 4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas skema perdagangan kredit karbon maupun metode pelaporan inventarisasi GRK nasional (cakupan Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aspek gas NCG dari Subbab 3.D dan 16.D dengan evaluasi dampak lingkungan berkelanjutan.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim bahwa seluruh PLTP flash memiliki emisi operasional nol mutlak tanpa mengukur kadar CO₂ terlarut alami pada fluida reservoir.</p>
<p><strong>Sumber:</strong> IPCC Special Report on Renewable Energy Sources and Climate Change Mitigation (SRREN), Bab 4 Geothermal Energy (2011); O. M. Fridriksson et al., Greenhouse Gases from Geothermal Power Production, World Bank ESMAP (2016).</p>
</details>
<details>
<summary><h3>C. Kebutuhan Lahan dan Konsumsi Air Spesifik (m³/MWh) Tiap Teknologi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa jejak sumber daya fisik (luas tapak lahan dan konsumsi air tawar eksternal) dari berbagai sistem konversi geotermal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan konsumsi air spesifik (m³/MWh) dan intensitas penggunaan lahan antar sistem flash, binary ACC, dan pembangkit energi terbarukan lain.</p>
<h4>Poin bahasan</h4>
<p>Keunggulan kepadatan daya geotermal: membutuhkan lahan ~1–8 m²/MWh per tahun (jauh lebih ringkas dibanding PLTS surya atau PLTB angin) karena seluruh reservoir berada di bawah tanah dan pad sumur dapat dibangun terpusat (directional drilling); konsumsi air tawar eksternal hampir nol pada PLTP flash dengan menara basah (memakai kondensat sendiri) dan nol mutlak pada binary ORC berpendingin ACC.</p>
<h4>Definisi &amp; notasi</h4>
<p>WUE_ext = konsumsi air tawar eksternal spesifik (m³/MWh); WUE_geo = kehilangan massa fluida reservoir lewat penguapan menara pendingin (m³/MWh).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kehilangan penguapan per jam: V̇_evap = (ṁ_evap × 3.600) / ρ_air (m³/jam). 2) Bagi dengan daya bersih (MW) untuk memperoleh WUE_geo (m³/MWh).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari contoh Subbab 14.D, PLTP single-flash dengan daya bersih ~20 MW menguapkan ṁ_evap = 34,71 kg/s air kondensat di menara pendingin (0 kg/s air sungai eksternal). Latihan: hitung total volume air reservoir yang hilang dalam 1 tahun (CF = 90%) pada kasus single-flash 20 MW tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menghitung kebutuhan air sementara selama tahap pemboran sumur eksplorasi dan eksploitasi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi indikator keberlanjutan setelah jejak karbon (Subbab 18.B) dan menghubungkannya dengan kebijakan injeksi balik di Subbab 18.D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan hilangnya uap air di menara pendingin PLTP dengan pengambilan air tawar sungai seperti pada PLTU konvensional.</p>
<p><strong>Sumber:</strong> C. E. Clark et al., Water Use in the Development and Operation of Geothermal Power Plants, Argonne National Laboratory ANL/EVS/R-10/5 (2011); R. DiPippo, Geothermal Power Plants, Ed. 4 (2016), Bab 5 & 8.</p>
</details>
<details>
<summary><h3>D. Integrasi Desain Siklus dengan Strategi Injeksi Balik Berkelanjutan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa keterkaitan timbal balik antara keputusan desain siklus di permukaan (suhu dan tekanan keluar brine) dan kesehatan jangka panjang reservoir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi dampak suhu brine injeksi atas pencegahan pendinginan dini (thermal breakthrough) dan pemeliharaan tekanan reservoir.</p>
<h4>Poin bahasan</h4>
<p>Dilema termodinamika injeksi: mendinginkan brine serendah mungkin di permukaan (untuk memaksimalkan Ẇ_net ORC/double-flash) menaikkan densitas air injeksi (membantu efek thermosiphon alami ke sumur injeksi) tetapi memperbesar risiko pendinginan batuan di sekitar sumur produksi jika jarak injeksi kurang jauh; menjaga suhu injeksi agar tetap di atas ambang polimerisasi silika untuk melindungi permeabilitas formasi sumur injeksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>f_mass_return = ṁ_inj / ṁ_prod = fraksi pemulihan massa fluida reservoir (%); T_inj = suhu brine masuk sumur injeksi (°C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung fraksi pengembalian massa f_mass_return untuk setiap kandidat siklus (umumnya ~70–85% pada flash menara basah vs 100% pada biner ORC/GCCU ACC). 2) Pastikan T_inj memenuhi syarat kimia SSI formasi dan tekanan kepala sumur injeksi P_inj tidak melampaui batas tekanan rekah batuan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah reservoir mendistribusikan laju produksi ṁ_prod = 200 kg/s. Latihan: hitung defisit massa reservoir selama 25 tahun (CF = 90%) pada skema double-flash basah tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi aliran pelacak (tracer test) bawah permukaan maupun penentuan lokasi sumur injeksi secara geologi (cakupan Buku 09).</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan pembahasan manajemen brine (Subbab 4.E) dan neraca air (Subbab 14.D) dalam kerangka keberlanjutan jangka panjang.</p>
<h4>Kesalahan umum</h4>
<p>Mendesain siklus pembangkit hanya untuk memaksimalkan MW tahun ke-1 tanpa memodelkan efek defisit massa injeksi atas penurunan tekanan sumur produksi pada tahun ke-10 hingga ke-25.</p>
<p><strong>Sumber:</strong> M. A. Grant & P. F. Bixley, Geothermal Reservoir Engineering, Ed. 2, Academic Press (2011), Bab 10 & 11; Stefán Arnórsson, Isotopic and Chemical Techniques in Geothermal Exploration, Development and Use, IAEA (2000).</p>
</details>
<details>
<summary><h3>E. Peta Jalan Inovasi Siklus Konversi Geotermal Masa Depan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa arah pengembangan teknologi konversi energi panas bumi generasi baru untuk sumber daya superkritik, brine bermineral, dan fleksibilitas jaringan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi tren inovasi konversi geotermal global dan relevansinya atas pengembangan energi panas bumi Indonesia.</p>
<h4>Poin bahasan</h4>
<p>Pemanfaatan fluida superkritik/superpanas (&gt;374 °C, &gt;22 MPa, seperti proyek IDDP Islandia) yang menghasilkan daya per sumur 5–10 kali lipat sumur hidrotermal konvensional; sistem Closed-Loop Geothermal (CLGS / advanced geothermal systems) tanpa pengambilan fluida reservoir.</p>
<h4>Definisi &amp; notasi</h4>
<p>Superhot/Supercritical Geothermal = fluida di atas titik kritis air (373,95 °C, 22,06 MPa); CLGS = Closed-Loop Geothermal System.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan daya listrik per sumur konvensional (~5 MW/sumur pada 250 °C) dengan potensi sumur superkritik (h &gt; 3.000 kJ/kg, ~30–50 MW/sumur) memakai neraca entalpi-eksergi Bab 1. 2) Evaluasi skema integrasi pra-pendinginan brine pada unit ORC sebelum masuk unit ekstraksi mineral DLE (yang umumnya membutuhkan suhu 60–90 °C).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada skema ko-produksi biner-mineral, brine bertekanan dari sumur bersuhu 175 °C (100 kg/s) terlebih dahulu masuk ke evaporator ORC untuk didinginkan hingga 85 °C dan menghasilkan ~5,2 MW_e listrik bersih. Latihan: identifikasi tantangan material pipa permukaan yang timbul jika fluida sumur bersuhu 420 °C dan tekanan 25 MPa mengandung gas asam HCl.</p>
<h4>Batas Cakupan</h4>
<p>Merupakan tinjauan prospektif berbasis literatur riset terkini; teknologi superhot dan CLGS komersial skala penuh masih dalam tahap demonstrasi.</p>
<h4>Keterkaitan</h4>
<p>Menutup keseluruhan Buku 08 dan menghubungkan perspektif masa depan konversi energi geotermal dengan aspek eksplorasi dalam (Buku 09), teknologi turbin lanjut (Buku 10), dan kebijakan transisi energi (Buku 11).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap PLTP hanya mampu beroperasi sebagai pembangkit beban dasar (baseload) kaku tanpa melihat kemampuan modul ORC dan sistem katup bypass modern untuk menyediakan layanan penyeimbang jaringan (ancillary services).</p>
<p><strong>Sumber:</strong> IEA Geothermal, Annual Report & Future Geothermal Energy Conversion Technologies (2023/2024); Jefferson W. Tester et al., The Future of Geothermal Energy, MIT (2006) & NREL GeoVision Report (2019).</p>
</details>
</details>