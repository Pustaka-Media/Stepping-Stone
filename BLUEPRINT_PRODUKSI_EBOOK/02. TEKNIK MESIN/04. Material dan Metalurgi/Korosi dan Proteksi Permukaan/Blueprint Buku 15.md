<h1>Laju Korosi: Mengukur dan Memprediksi</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 04. Material dan Metalurgi | Kelompok Korosi dan Proteksi Permukaan | Blueprint Buku 15 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Satuan laju korosi (mm per tahun, mpy); uji perendaman (ASTM G31); uji kabut garam (ISO 9227/ASTM B117); kurva polarisasi dan impedansi elektrokimia (EIS) pengantar; perhitungan risiko dan ekstrapolasi data; faktor lingkungan: suhu, pH, ion klorida, dan aliran. TIDAK membahas elektrokimia dasar (milik Buku 14 (Material dan Metalurgi)), dan tidak membahas mekanisme korosi spesifik (milik Buku 16 (Material dan Metalurgi) sampai Buku 19 (Material dan Metalurgi)).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Revie &amp; Uhlig (2008)</strong> — R. Winston Revie dan Herbert H. Uhlig, <em>Corrosion and Corrosion Control: An Introduction to Corrosion Science and Engineering</em>, Edisi ke-4, Wiley, 2008.</li>
<li><strong>Jones (1996)</strong> — Denny A. Jones, <em>Principles and Prevention of Corrosion</em>, Edisi ke-2, Prentice Hall, 1996.</li>
<li><strong>ASTM G31 (2021)</strong> — ASTM International, <em>ASTM G31-21: Standard Guide for Laboratory Immersion Corrosion Testing of Metals</em>, ASTM, 2021.</li>
<li><strong>ISO 9227 (2022)</strong> — ISO, <em>ISO 9227:2022: Corrosion Tests in Artificial Atmospheres — Salt Spray Tests</em>, ISO, 2022.</li>
</ul>

<h2>Daftar Bab Buku 15</h2>

<details>
<summary><h2>Bab 1: Satuan Laju Korosi dan Konversi Rekayasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menyatakan laju penipisan logam secara universal dalam <code>mm/tahun</code>, <code>mpy</code>, dan kerapatan arus <code>μA/cm²</code>.</p>
<details>
<summary><h3>A. Satuan <code>mm/tahun</code> dan <code>mpy</code> (<em>Mils Per Year</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengonversi laju korosi antara sistem metrik (<code>mm/tahun</code>) dan imperial (<code>mpy</code>) untuk membandingkan katalog material.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi laju korosi antara sistem metrik (<code>mm/tahun</code>) dan imperial (<code>mpy</code>) untuk membandingkan katalog material.</p>
<h4>Poin bahasan</h4><p>Laju korosi seragam dinyatakan sebagai ketebalan logam yang hilang per tahun: <strong><code>mm/tahun</code></strong> (SI) atau <strong><code>mpy</code></strong> (<em>thousandths of an inch per year</em>). Nilai <strong><code>1 mm/tahun ≈ 39,37 mpy</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>mpy = 39,37 × (mm/tahun)</code>; <code>mm/tahun = 0,0254 × mpy</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil nilai laju penetrasi dalam <code>mm/tahun</code> atau <code>mpy</code>. 2. Kalikan <code>39,37</code> (ke <code>mpy</code>) atau <code>0,0254</code> (ke <code>mm/tahun</code>). 3. Cek kategorinya (<code>&lt; 0,02</code> sangat baik, <code>&gt; 1</code> buruk).</p>
<h4>Contoh &amp; latihan</h4><p>Pipa baja karbon yang menipis <strong><code>0,25 mm/tahun</code></strong> setara dengan <strong><code>9,84 mpy</code></strong>. Selama <code>20 tahun</code>, total penipisan seragamnya mencapai <strong><code>5,0 mm</code></strong>! Latihan: berapa <code>mm/tahun</code> untuk logam dengan laju <code>20 mpy</code>? Jawaban: <code>0,508 mm/tahun</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus korosi seragam; korosi lokal (<em>pitting</em>) diukur dengan kedalaman sumuran maksimum.</p>
<h4>Keterkaitan</h4><p>Satuan dasar seluruh perhitungan Bab 2–18.</p>
<h4>Kesalahan umum</h4><p>Membandingkan angka <code>mpy</code> dari brosur AS langsung dengan batas <code>mm/tahun</code> di standar proyek.</p>
</details>
<details>
<summary><h3>B. Rumus Kehilangan Berat Menjadi Laju Penetrasi (<code>CR</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung laju korosi dalam <code>mm/tahun</code> dan <code>mpy</code> dari selisih massa kupon uji <code>ΔW</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju korosi dalam <code>mm/tahun</code> dan <code>mpy</code> dari selisih massa kupon uji <code>ΔW</code>.</p>
<h4>Poin bahasan</h4><p>Pada uji perendaman, kehilangan massa <strong><code>W</code></strong> dibagi luas permukaan <strong><code>A</code></strong>, waktu paparan <strong><code>t</code></strong>, dan densitas logam <strong><code>D</code></strong> menghasilkan laju penipisan rata-rata.</p>
<h4>Definisi &amp; notasi</h4><p><code>CR (mm/tahun) = (87.600 · W) / (D · A · t)</code> (<code>W</code> dalam <code>g</code>, <code>D</code> <code>g/cm³</code>, <code>A</code> <code>cm²</code>, <code>t</code> <code>jam</code>) (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Timbang massa awal dan akhir setelah pembersihan produk korosi (<code>W</code> dalam gram). 2. Pastikan <code>A</code> (<code>cm²</code>), <code>D</code> (<code>g/cm³</code>), dan <code>t</code> (<code>jam</code>). 3. Hitung <code>CR</code> dan konversi ke <code>mpy</code> bila perlu (<code>K = 3,45 × 10^6</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Kupon baja (<code>D = 7,86 g/cm³</code>, <code>A = 20 cm²</code>) kehilangan <strong><code>0,15 g</code></strong> selama <strong><code>720 jam</code></strong> (<code>30 hari</code>): <strong><code>CR = (87.600 × 0,15) / (7,86 × 20 × 720) = 0,116 mm/tahun</code></strong> (<code>4,57 mpy</code>). Latihan: berapa <code>CR</code> bila waktu uji hanya <code>360 jam</code> dengan kehilangan massa sama? Jawaban: <code>0,232 mm/tahun</code> (<code>2×</code> lipat).</p>
<h4>Batas Cakupan</h4><p>Hanya sahih bila korosi menyebar merata di seluruh luas <code>A</code>.</p>
<h4>Keterkaitan</h4><p>Rumus paling sering dipakai pada uji perendaman Bab 2.</p>
<h4>Kesalahan umum</h4><p>Lupa mengonversi satuan waktu <code>hari</code> menjadi <code>jam</code> saat memakai konstanta <code>87.600</code>.</p>
</details>
<details>
<summary><h3>C. Hukum Faraday dan Konversi <code>i_corr</code> ke <code>mm/tahun</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengubah rapat arus korosi elektrokimia (<code>μA/cm²</code>) menjadi laju kehilangan ketebalan fisik (<code>mm/tahun</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah rapat arus korosi elektrokimia (<code>μA/cm²</code>) menjadi laju kehilangan ketebalan fisik (<code>mm/tahun</code>).</p>
<h4>Poin bahasan</h4><p>Menurut <strong>hukum Faraday</strong>, setiap <code>1 mol</code> elektron membawa muatan <code>96.485 C</code>. Dengan memasukkan <strong>berat ekuivalen (<code>EW</code>)</strong> dan densitas <strong><code>ρ</code></strong>, arus <code>i_corr</code> langsung diubah ke laju korosi.</p>
<h4>Definisi &amp; notasi</h4><p><code>CR (mm/tahun) = 0,00327 × (i_corr · EW) / ρ</code> (<code>i_corr</code> dalam <code>μA/cm²</code>) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung berat ekuivalen <code>EW = M / n</code> (untuk paduan gunakan fraksi massa). 2. Masukkan <code>i_corr</code> (<code>μA/cm²</code>) dan <code>ρ</code> (<code>g/cm³</code>). 3. Evaluasi <code>CR</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk baja karbon (<code>EW = 27,92</code>, <code>ρ = 7,86 g/cm³</code>), <strong><code>1 μA/cm²</code></strong> setara <strong><code>0,0116 mm/tahun</code></strong> (<code>0,457 mpy</code>). Jadi bila <strong><code>i_corr = 15 μA/cm²</code></strong>, maka <strong><code>CR = 0,174 mm/tahun</code></strong>! Latihan: berapa <code>i_corr</code> baja bila terukur <code>CR = 0,58 mm/tahun</code>? Jawaban: <code>50 μA/cm²</code>.</p>
<h4>Batas Cakupan</h4><p>Menghubungkan data potensiostat (Tafel/LPR/EIS) ke umur pakai pipa.</p>
<h4>Keterkaitan</h4><p>Kunci pembacaan metode elektrokimia Bab 6–9.</p>
<h4>Kesalahan umum</h4><p>Memasukkan <code>i_corr</code> dalam <code>A/cm²</code> ke rumus yang memakai konstanta <code>0,00327</code> (<code>μA/cm²</code>).</p>
</details>
<details>
<summary><h3>D. Perhitungan Berat Ekuivalen (<code>EW</code>) untuk Paduan Logam</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan nilai <code>EW</code> paduan seperti baja tahan karat <code>SS 304</code> dan kuningan berdasarkan fraksi massa unsurnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan nilai <code>EW</code> paduan seperti baja tahan karat <code>SS 304</code> dan kuningan berdasarkan fraksi massa unsurnya.</p>
<h4>Poin bahasan</h4><p>Pada paduan, setiap unsur larut dengan valensi berbeda (<code>Fe^2+</code>, <code>Cr^3+</code>, <code>Ni^2+</code>). <strong>Berat ekuivalen paduan</strong> dihitung dari kebalikan jumlah <code>(f_i · n_i / W_i)</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>EW = 1 / Σ (n_i · f_i / M_i)</code> (ASTM G102 / Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil fraksi massa <code>f_i</code> setiap unsur utama (<code>&gt; 1%</code>). 2. Tentukan valensi oksidasi <code>n_i</code> tiap unsur. 3. Hitung jumlah <code>n_i f_i / M_i</code> lalu ambil kebalikannya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <strong><code>SS 304</code></strong> (<code>70% Fe^2+</code>, <code>19% Cr^3+</code>, <code>9% Ni^2+</code>): <code>Σ = 0,70(2/55,85) + 0,19(3/52,0) + 0,09(2/58,69) = 0,02507 + 0,01096 + 0,00307 = 0,03910</code>, sehingga <strong><code>EW = 25,58</code></strong>! Latihan: bandingkan dengan besi murni (<code>EW = 27,92</code>). Jawaban: <code>SS 304</code> memiliki <code>EW</code> lebih rendah karena kontribusi <code>Cr^3+</code> bervalensi tiga.</p>
<h4>Batas Cakupan</h4><p>Unsur minor (<code>&lt; 1%</code>) umumnya dapat diabaikan tanpa mengubah <code>EW</code> secara berarti.</p>
<h4>Keterkaitan</h4><p>Meningkatkan ketelitian konversi Faraday Bab 1/C untuk paduan.</p>
<h4>Kesalahan umum</h4><p>Mengira <code>EW</code> baja tahan karat selalu sama dengan besi murni <code>27,92</code>.</p>
</details>
<details>
<summary><h3>E. Klasifikasi Rekayasa Laju Korosi (Fontana / Industri)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menilai apakah suatu laju korosi <code>mm/tahun</code> dapat diterima untuk desain komponen dengan <em>corrosion allowance</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah suatu laju korosi <code>mm/tahun</code> dapat diterima untuk desain komponen dengan <em>corrosion allowance</em>.</p>
<h4>Poin bahasan</h4><p>Laju korosi diklasifikasikan secara praktis: <strong>sangat baik</strong> (<code>&lt; 0,02 mm/thn</code>), <strong>baik</strong> (<code>0,02–0,10</code>), <strong>cukup</strong> (<code>0,10–0,50</code>), <strong>buruk</strong> (<code>0,50–1,0</code>), dan <strong>tidak diterima</strong> (<code>&gt; 1,0 mm/thn</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Tebal cadangan korosi: <code>CA = CR × Umur_Desain × Faktor_Keamanan</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan umur layanan desain (misal <code>20 tahun</code>). 2. Pilih <code>CR</code> maksimal yang masuk akal untuk harga pelat baja. 3. Bandingkan dengan ketebalan tambahan <code>CA</code> (biasanya <code>1,5–6 mm</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk pipa berumur <code>20 tahun</code> dengan <code>CR = 0,15 mm/tahun</code>, <em>corrosion allowance</em> minimum adalah <strong><code>3,0 mm</code></strong> (biasanya dibulatkan ke <strong><code>3,2 mm</code> atau <code>1/8 inci</code></strong>). Latihan: apakah baja <code>CR = 0,80 mm/tahun</code> ekonomis untuk umur <code>20 tahun</code>? Jawaban: tidak, butuh <code>CA = 16 mm</code> (terlalu tebal dan berat).</p>
<h4>Batas Cakupan</h4><p>Korosi sumuran lokal membutuhkan pendekatan faktor penetrasi (<em>pitting factor</em>) di Bab 11.</p>
<h4>Keterkaitan</h4><p>Acuan keputusan cepat di seluruh evaluasi data Buku 15.</p>
<h4>Kesalahan umum</h4><p>Menerima <code>CR = 0,3 mm/tahun</code> pada komponen tipis <code>0,5 mm</code> seperti pelat penukar kalor.</p>
</details>
<details>
<summary><h3>F. Satuan Kehilangan Massa per Luas per Waktu (<code>g/(m²·hari)</code> dan <code>mdd</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengonversi laju korosi berbasis massa (<code>mdd</code> atau <code>g/m²·hari</code>) menjadi laju penetrasi <code>mm/tahun</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi laju korosi berbasis massa (<code>mdd</code> atau <code>g/m²·hari</code>) menjadi laju penetrasi <code>mm/tahun</code>.</p>
<h4>Poin bahasan</h4><p>Pada uji laboratorium atmosfer atau standar lama seperti <code>ISO 9227</code> (kupon referensi <code>CR4</code>!), kehilangan logam sering dilaporkan sebagai <strong><code>g/(m²·hari)</code></strong> atau <strong><code>mdd</code></strong> (<code>mg/(dm²·hari)</code>). Densitas <strong><code>ρ</code></strong> wajib dimasukkan untuk mengubahnya ke <code>mm/tahun</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>mm/tahun = 0,365 × [g/(m²·hari)] / ρ = 0,0365 × mdd / ρ</code> (<code>ρ</code> dalam <code>g/cm³</code>) (ISO 9227, 2022).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Konversi <code>mg/dm²·hari</code> ke <code>g/m²·hari</code> (<code>1 mdd = 0,1 g/m²·hari</code>). 2. Kalikan <code>0,365</code> (jumlah hari <code>365 / 1000</code>). 3. Bagi dengan densitas <code>ρ</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kupon baja referensi <code>CR4</code> (<code>ρ = 7,86 g/cm³</code>) kehilangan <strong><code>70 g/m²</code></strong> dalam <code>48 jam</code> (<code>2 hari</code>) = <strong><code>35 g/(m²·hari)</code></strong>, setara laju <strong><code>CR = 0,365 × 35 / 7,86 = 1,63 mm/tahun</code></strong>! Latihan: berapa <code>mpy</code>-nya? Jawaban: <code>1,63 × 39,37 = 64,2 mpy</code>.</p>
<h4>Batas Cakupan</h4><p>Menghubungkan langsung kalibrasi <code>ISO 9227</code> dengan satuan <code>CR</code> standar.</p>
<h4>Keterkaitan</h4><p>Melengkapi sistem konversi satuan Bab 1/A–C.</p>
<h4>Kesalahan umum</h4><p>Mengonversi <code>g/(m²·hari)</code> menjadi <code>mm/tahun</code> tanpa membagi densitas logam <code>ρ</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Uji Perendaman Laboratorium (ASTM G31)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur standar uji kehilangan berat (<em>weight loss</em>) dari persiapan kupon hingga pembersihan produk korosi.</p>
<details>
<summary><h3>A. Pemilihan Ukuran Kupon dan Rasio Volume Larutan terhadap Luas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mencegah habisnya oksigen atau pencemaran ion logam di dalam gelas uji dengan mematuhi rasio <code>V / A</code> minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah habisnya oksigen atau pencemaran ion logam di dalam gelas uji dengan mematuhi rasio <code>V / A</code> minimum.</p>
<h4>Poin bahasan</h4><p>Menurut <strong><code>ASTM G31</code></strong>, rasio minimum volume larutan uji terhadap luas permukaan sampel adalah <strong><code>0,20 mL/mm²</code></strong> (<code>20 mL/cm²</code>, atau <code>40 mL/cm²</code> bila korosi cepat!).</p>
<h4>Definisi &amp; notasi</h4><p><code>V_min = 0,20 × A</code> (<code>mL</code> terhadap <code>mm²</code>) (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung total luas permukaan kupon (kedua muka + sisi tepi + lubang gantung). 2. Kalikan <code>20 mL/cm²</code>. 3. Siapkan minimal <code>2–3</code> kupon replikat per kondisi.</p>
<h4>Contoh &amp; latihan</h4><p>Kupon uji <code>50 × 25 × 3 mm</code> memiliki total luas <strong><code>A ≈ 29,5 cm²</code></strong>. Volume larutan minimum adalah <strong><code>29,5 × 20 = 590 mL</code></strong> (praktis dipakai <code>600–1000 mL</code>). Latihan: apa akibat jika hanya memakai <code>100 mL</code> larutan? Jawaban: pH larutan cepat bergeser dan ion logam jenuh sehingga hasil <code>CR</code> salah rendah.</p>
<h4>Batas Cakupan</h4><p>Prosedur lengkap untuk uji <em>immersion</em> laboratorium atmosfer atau berreflux.</p>
<h4>Keterkaitan</h4><p>Dasar desain eksperimen uji berat Bab 2–3.</p>
<h4>Kesalahan umum</h4><p>Menghitung luas kupon hanya dari satu sisi muka saja.</p>
</details>
<details>
<summary><h3>B. Persiapan Permukaan, Penimbangan Awal, dan Penandaan Sampel</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjamin keterulangan data melalui kekasaran seragam, pencucian pelarut, dan ketelitian timbangan analitik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin keterulangan data melalui kekasaran seragam, pencucian pelarut, dan ketelitian timbangan analitik.</p>
<h4>Poin bahasan</h4><p>Kupon diampelas hingga <em>finish</em> <strong><code>#120</code> atau <code>#600</code></strong>, dibersihkan minyak dengan aseton/etanol, dikeringkan, lalu ditimbang pada timbangan analitik berketelitian <strong><code>0,1 mg</code> (<code>0,0001 g</code>)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Target galat timbang <code>&lt; 1%</code> terhadap total massa hilang <code>ΔW</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Beri kode identifikasi (cap tekan) sebelum penimbangan. 2. Pegang kupon hanya memakai pinset/sarung tangan bersih. 3. Catat dimensi fisik dengan kaliper <code>0,01 mm</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika sampel hanya kehilangan <code>ΔW = 5 mg</code> (<code>0,0050 g</code>), timbangan <code>0,1 mg</code> masih memberi galat baca <code>2%</code>, sedangkan timbangan dapur <code>0,1 g</code> sama sekali tidak dapat mendeteksi korosi! Latihan: mengapa kupon diuji dalam posisi vertikal atau miring, bukan rebah datar? Jawaban: agar produk korosi tidak menumpuk di satu sisi saja.</p>
<h4>Batas Cakupan</h4><p>Simpan kupon dalam desikator bila tidak langsung direndam.</p>
<h4>Keterkaitan</h4><p>Menjamin mutu data awal sebelum paparan.</p>
<h4>Kesalahan umum</h4><p>Menyentuh kupon bersih dengan tangan telanjang atau meletakkannya di dasar gelas.</p>
</details>
<details>
<summary><h3>C. Penentuan Durasi Uji Minimum (<code>t = 2000 / CR</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung lama perendaman minimum agar laju korosi sementara di awal pengujian tidak mendominasi hasil rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung lama perendaman minimum agar laju korosi sementara di awal pengujian tidak mendominasi hasil rata-rata.</p>
<h4>Poin bahasan</h4><p>Banyak logam mengalami laju korosi sangat tinggi pada jam-jam pertama lalu melambat stabil. <strong><code>ASTM G31</code></strong> memberi rumus praktis durasi uji minimum <strong><code>t (jam) = 2000 / (mpy)</code></strong> (atau <code>~50 / (mm/tahun)</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>t_min (jam) = 50 / CR (mm/tahun) = 2000 / CR (mpy)</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Estimasi order <code>CR</code> dari literatur atau uji awal. 2. Hitung <code>t_min</code>. 3. Bila sangat lambat (<code>&lt; 0,02 mm/thn</code>), minimal lakukan uji <code>7–30 hari</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Logam yang diperkirakan berkarat pada <strong><code>0,25 mm/tahun</code> (<code>~10 mpy</code>)</strong> membutuhkan durasi uji minimal <strong><code>t = 2000 / 10 = 200 jam</code></strong> (<code>≈ 8,3 hari</code>)! Latihan: mengapa uji <code>24 jam</code> tidak layak untuk baja tahan karat di air tawar (<code>0,01 mm/thn</code>)? Jawaban: laju korosi sesaat dan massa hilang terlalu kecil untuk diukur akurat.</p>
<h4>Batas Cakupan</h4><p>Rumus empiris panduan; proyek kritis sering menguji <code>30–90 hari</code>.</p>
<h4>Keterkaitan</h4><p>Menghindari kesalahan ekstrapolasi data pendek di Bab 11.</p>
<h4>Kesalahan umum</h4><p>Melakukan uji perendaman <code>6 jam</code> lalu mengalikannya <code>1460×</code> untuk memprediksi umur <code>10 tahun</code>.</p>
</details>
<details>
<summary><h3>D. Pembersihan Produk Korosi (<em>Descaling</em>) dan Koreksi <em>Blank</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghilangkan karat menempel tanpa melarutkan logam dasar menggunakan prosedur <em>ASTM G1</em> dan kupon <em>blank</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan karat menempel tanpa melarutkan logam dasar menggunakan prosedur <em>ASTM G1</em> dan kupon <em>blank</em>.</p>
<h4>Poin bahasan</h4><p>Setelah uji selesai, kerak karat dibersihkan secara mekanis (sikat non-logam) dan/atau kimia (<strong>larutan Clarke</strong> untuk baja: <code>HCl + Sb_2O_3 + SnCl_2</code>). Kupon <strong>blank</strong> yang belum terkorosi ikut dicuci untuk mengukur kehilangan logam akibat cairan pembersih!</p>
<h4>Definisi &amp; notasi</h4><p><code>W_korosi = (W_awal − W_akhir) − W_blank</code> (ASTM G31, 2021; Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bilas dan keringkan kupon. 2. Celupkan singkat dalam larutan pembersih khusus tiap logam (<code>1–5 menit</code>). 3. Ulangi penimbangan hingga grafik massa terhadap siklus celup mendatar.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>W_awal − W_akhir = 0,180 g</code> tetapi kupon <em>blank</em> ikut kehilangan <code>0,012 g</code> saat dicuci asam, maka massa korosi sejati adalah <strong><code>0,168 g</code></strong> (<code>6,7%</code> koreksi!). Latihan: mengapa <em>Clarke solution</em> mengandung <code>Sb_2O_3</code> dan <code>SnCl_2</code>? Jawaban: sebagai inhibitor untuk melindungi besi dasar agar tidak ikut larut.</p>
<h4>Batas Cakupan</h4><p>Merujuk tabel cairan pembersih spesifik tiap paduan pada <code>ASTM G1</code>.</p>
<h4>Keterkaitan</h4><p>Tahap paling krusial untuk mencegah hasil <code>CR</code> tergelembung palsu.</p>
<h4>Kesalahan umum</h4><p>Mencuci kupon baja berkarat dalam <code>HCl</code> pekat tanpa inhibitor sampai mengilap (logam dasar ikut hilang!).</p>
</details>
<details>
<summary><h3>E. Replikasi Sampel dan Pelaporan Statistik Uji Perendaman</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengolah data minimal <code>3</code> kupon identik untuk melaporkan rata-rata, simpangan baku, dan anomali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengolah data minimal <code>3</code> kupon identik untuk melaporkan rata-rata, simpangan baku, dan anomali.</p>
<h4>Poin bahasan</h4><p>Data satu kupon tunggal rawan galat. Uji standar menggunakan minimal <strong><code>n = 3</code> kupon replikat</strong>; bila sebaran relatif (<code>CV = SD / rata-rata</code>) melebihi <strong><code>15–20%</code></strong>, periksa anomali atau celah pemasangan.</p>
<h4>Definisi &amp; notasi</h4><p><code>x̄ = (Σ x_i) / n</code>; <code>SD = √[Σ (x_i − x̄)^2 / (n − 1)]</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>CR</code> tiap kupon replikat. 2. Hitung rata-rata <code>x̄</code> dan simpangan baku <code>SD</code>. 3. Laporkan sebagai <code>x̄ ± SD</code> beserta inspeksi visual permukaan.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga kupon menghasilkan <code>0,11; 0,12; 0,12 mm/tahun</code>: rata-rata <strong><code>0,117 ± 0,006 mm/tahun</code></strong> (<code>CV = 5%</code>, sangat baik!). Sebaliknya bila <code>0,10; 0,11; 0,35</code>, kupon ketiga kemungkinan mengalami <strong>korosi celah</strong> di pengait! Latihan: bolehkah data <code>0,35</code> dihapus tanpa alasan fisik? Jawaban: tidak, harus diperiksa secara mikroskopis terlebih dahulu.</p>
<h4>Batas Cakupan</h4><p>Dasar reliabilitas data sebelum masuk pemodelan statistik Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup siklus uji <em>immersion</em> <code>ASTM G31</code>.</p>
<h4>Kesalahan umum</h4><p>Melaporkan angka <code>CR</code> hingga 4 desimal tanpa menyebutkan jumlah sampel <code>n</code> atau <code>SD</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Uji Kabut Garam (ISO 9227 dan ASTM B117)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan prosedur, kendali ruang kabut garam, dan batas interpretasi uji percepatan untuk pelapis dan logam.</p>
<details>
<summary><h3>A. Prinsip <em>Neutral Salt Spray</em> (<code>NSS</code>) pada <code>ISO 9227</code> / <code>ASTM B117</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami parameter baku ruang kabut garam netral (<code>5% NaCl</code>, <code>35 °C</code>, <code>pH 6,5–7,2</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami parameter baku ruang kabut garam netral (<code>5% NaCl</code>, <code>35 °C</code>, <code>pH 6,5–7,2</code>).</p>
<h4>Poin bahasan</h4><p>Uji <strong>Neutral Salt Spray (NSS)</strong> menyemprotkan kabut halus larutan <strong><code>NaCl 50 g/L (5%)</code></strong> secara kontinu pada suhu ruang uji <strong><code>35 ± 2 °C</code></strong> untuk mengevaluasi konsistensi mutu <em>coating</em> dan <em>plating</em> secara cepat.</p>
<h4>Definisi &amp; notasi</h4><p>Laju kumpul kabut: <code>1,5 ± 0,5 mL/jam</code> per area corong <code>80 cm²</code>; <code>pH 6,5–7,2</code> (ISO 9227, 2022).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Siapkan <code>NaCl</code> murni bebas yodium/tembaga dalam air demineralisasi (<code>κ &lt; 20 μS/cm</code>). 2. Verifikasi <code>pH</code> dan laju kumpul kabut harian. 3. Pastikan sudut rak panel <strong><code>15–30°</code></strong> dari vertikal.</p>
<h4>Contoh &amp; latihan</h4><p>Uji panel baja bercat epoksi selama <strong><code>1000 jam</code></strong> (<code>≈ 42 hari</code>) di ruang NSS untuk lolos spesifikasi industri otomotif/kelautan. Latihan: mengapa panel tidak boleh diletakkan tegak <code>0°</code> atau mendatar <code>90°</code>? Jawaban: agar kabut jatuh merata tanpa tetesan menggenang permanen atau jatuh dari rak atas ke rak bawah.</p>
<h4>Batas Cakupan</h4><p>Juga ada varian <em>AASS</em> (asam asetat) dan <em>CASS</em> (asam asetat + tembaga) untuk <em>plating</em> krom/nikel.</p>
<h4>Keterkaitan</h4><p>Uji mutu cepat paling terkenal di industri pelapisan logam.</p>
<h4>Kesalahan umum</h4><p>Menggunakan garam dapur beryodium atau air keran untuk mengisi tangki kabut garam.</p>
</details>
<details>
<summary><h3>B. Varian Uji: <code>NSS</code>, <code>AASS</code>, dan <code>CASS</code> pada <code>ISO 9227</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih varian uji kabut garam yang sesuai dengan jenis lapisan pelindung yang diuji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih varian uji kabut garam yang sesuai dengan jenis lapisan pelindung yang diuji.</p>
<h4>Poin bahasan</h4><p>Selain <strong>NSS</strong> netral, <strong><code>ISO 9227</code></strong> mendefinisikan <strong>AASS</strong> (<em>Acetic Acid Salt Spray</em>, <code>pH 3,1–3,3</code>, <code>35 °C</code>) dan <strong>CASS</strong> (<em>Copper-Accelerated</em>, <code>pH 3,1–3,3</code>, <code>50 °C</code> + <code>CuCl_2</code>) yang jauh lebih agresif.</p>
<h4>Definisi &amp; notasi</h4><p>Agresivitas kualitatif: <code>NSS &lt; AASS &lt; CASS</code> (ISO 9227, 2022).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>NSS</code> untuk cat organik, baja galvanis, dan konversi fosfat/kromat. 2. Gunakan <code>AASS</code>/<code>CASS</code> untuk <em>plating</em> dekoratif <code>Ni-Cr</code> dan aluminium anodisasi.</p>
<h4>Contoh &amp; latihan</h4><p>Lapisan krom dekoratif pada bemper mobil yang butuh <code>&gt; 1000 jam</code> di <code>NSS</code> dapat dievaluasi hanya dalam <strong><code>16–48 jam</code></strong> menggunakan uji <strong><code>CASS</code></strong> pada <code>50 °C</code>! Latihan: mengapa <code>CASS</code> tidak cocok untuk menguji baja karbon telanjang? Jawaban: terlalu agresif sehingga semua sampel cepat larut tanpa pembeda kualitas.</p>
<h4>Batas Cakupan</h4><p>Pemilihan standar wajib disepakati antara pemasok dan pelanggan sebelum pengujian.</p>
<h4>Keterkaitan</h4><p>Memperluas cakupan <code>ISO 9227</code> di luar uji netral biasa.</p>
<h4>Kesalahan umum</h4><p>Mencampur hasil jam uji <code>CASS</code> dengan spesifikasi jam uji <code>NSS</code>.</p>
</details>
<details>
<summary><h3>C. Metode Goresan (<em>Scribe</em>) dan Evaluasi <em>Creepage</em> pada Cat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur ketahanan pelapis organik terhadap perambatan karat dari sebuah cacat buatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur ketahanan pelapis organik terhadap perambatan karat dari sebuah cacat buatan.</p>
<h4>Poin bahasan</h4><p>Untuk panel bercat, sering dibuat <strong>goresan standar</strong> (<em>scribe</em>) menembus hingga logam dasar. Setelah paparan, diukur lebar rata-rata pelepuhan/karat merambat (<em>creepage</em>) dari tepi goresan.</p>
<h4>Definisi &amp; notasi</h4><p>Batas umum spesifikasi: lebar <em>creepage</em> total <code>&lt; 2–4 mm</code> pasca <code>500–1000 jam</code> (ISO 9227, 2022).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gores cat secara seragam hingga terlihat logam mengilap. 2. Lindungi keempat tepi belakang panel dengan pita tahan air. 3. Ukur lebar karat terkelupas rata-rata setelah uji.</p>
<h4>Contoh &amp; latihan</h4><p>Panel bercat A hanya mengalami <em>creepage</em> <strong><code>1,2 mm</code></strong> pada <code>1000 jam</code>, sedangkan panel B mencapai <strong><code>6,5 mm</code></strong> → cat A memiliki adhesi basah dan perlindungan primer jauh lebih unggul! Latihan: mengapa keempat tepi belakang panel harus disegel sebelum uji? Jawaban: agar karat tepi tidak merusak evaluasi bidang utama.</p>
<h4>Batas Cakupan</h4><p>Penilaian derajat melepuh (<em>blistering</em>) merujuk <code>ISO 4628</code> / <code>ASTM D714</code>.</p>
<h4>Keterkaitan</h4><p>Penghubung praktis ke uji kualitas <em>coating</em> industri.</p>
<h4>Kesalahan umum</h4><p>Hanya mencatat <em>persen karat permukaan</em> tanpa membuat <em>scribe</em> pada cat tebal modern.</p>
</details>
<details>
<summary><h3>D. Kalibrasi Korosivitas Ruang Uji dengan Kupon Baja Referensi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memastikan ruang uji kabut garam benar-benar menghasilkan intensitas korosi sesuai standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan ruang uji kabut garam benar-benar menghasilkan intensitas korosi sesuai standar.</p>
<h4>Poin bahasan</h4><p>Dua ruang uji yang tampak memiliki <code>35 °C</code> dan <code>5% NaCl</code> tetap dapat memberi hasil berbeda! <strong><code>ISO 9227</code></strong> mewajibkan uji kalibrasi berkala memakai <strong>kupon baja referensi <code>CR4</code></strong> (<code>48 jam</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Target kehilangan massa kupon <code>CR4</code> pada <code>48 jam NSS</code>: <strong><code>70 ± 20 g/m²</code></strong> (ISO 9227, 2022).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Letakkan kupon baja referensi di beberapa sudut ruang uji. 2. Jalankan <code>48 jam</code> nonstop. 3. Verifikasi <code>Δm/A</code> jatuh di dalam rentang <code>50–90 g/m²</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika kupon baja referensi hanya kehilangan <strong><code>32 g/m²</code></strong> (<code>&lt; 50 g/m²</code>), ruang uji terlalu <em>lemah</em> (misalnya nosel kabut tersumbat), sehingga hasil lulus pelanggan menjadi tidak sah! Latihan: mengapa variasi posisi sudut penting dicek? Jawaban: mendeteksi <em>dead zone</em> kabut di dalam chamber.</p>
<h4>Batas Cakupan</h4><p>Kewajiban akreditasi laboratorium uji korosi (<code>ISO/IEC 17025</code>).</p>
<h4>Keterkaitan</h4><p>Menjamin konsistensi antar-laboratorium.</p>
<h4>Kesalahan umum</h4><p>Tidak pernah menjalankan kupon referensi dan hanya mengandalkan pembacaan termometer ruang uji.</p>
</details>
<details>
<summary><h3>E. Keterbatasan Utama: Mengapa Jam Kabut Garam ≠ Tahun di Lapangan!</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghindari salah kaprah paling umum di industri yang mengonversi <code>1000 jam NSS</code> secara kaku menjadi <code>X tahun</code> umur pakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari salah kaprah paling umum di industri yang mengonversi <code>1000 jam NSS</code> secara kaku menjadi <code>X tahun</code> umur pakai.</p>
<h4>Poin bahasan</h4><p>Kabut garam menyemprot larutan <strong>basah kontinu tanpa siklus kering, tanpa UV, dan tanpa polutan <code>SO_2</code></strong>. Karena mekanisme korosi berbeda dari atmosfer nyata, <strong><code>ISO 9227</code> hanya cocok sebagai uji perbandingan mutu (<code>QC</code>), bukan prediksi umur lapangan langsung!</strong></p>
<h4>Definisi &amp; notasi</h4><p>Peringatan eksplisit standar: <em>tidak ada faktor konversi universal jam NSS → tahun</em> (ISO 9227, 2022).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan NSS untuk membandingkan <code>batch</code> cat A vs B atau mendeteksi cacat persiapan permukaan. 2. Untuk prediksi umur luar ruang, gunakan <strong>uji siklik (<code>CCT</code>)</strong> dan data lapangan.</p>
<h4>Contoh &amp; latihan</h4><p>Cat seng kaya (<em>zinc-rich primer</em>) sering <strong>gagal lebih cepat</strong> daripada cat epoksi biasa di <code>NSS</code> kontinu meski jauh lebih awet di laut nyata karena tidak ada siklus pengeringan untuk membentuk lapisan pelindung seng karbonat! Latihan: mengapa uji siklik (<em>Cyclic Corrosion Test</em>) lebih realistis? Jawaban: meniru pergantian basah–kering–lembap seperti cuaca asli.</p>
<h4>Batas Cakupan</h4><p>Menjadi peringatan utama bagi insinyur pembelian dan spesifikasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan perbandingan dengan uji atmosfer nyata di Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menulis klaim pemasaran: <em>&#x27;Lulus 500 jam salt spray = tahan karat 10 tahun di pantai&#x27;</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Uji Paparan Atmosfer, Siklik, dan Standar Korosivitas ISO 9223</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode evaluasi laju korosi jangka panjang di lingkungan luar ruang nyata dan klasifikasi korosivitas atmosfer.</p>
<details>
<summary><h3>A. Klasifikasi Korosivitas Atmosfer (<code>C1</code>–<code>CX</code>) pada <code>ISO 9223</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengelompokkan tingkat keganasan atmosfer dari sangat rendah (<code>C1</code>) hingga ekstrem (<code>CX</code>) berdasarkan laju korosi tahun pertama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan tingkat keganasan atmosfer dari sangat rendah (<code>C1</code>) hingga ekstrem (<code>CX</code>) berdasarkan laju korosi tahun pertama.</p>
<h4>Poin bahasan</h4><p><strong><code>ISO 9223</code></strong> menetapkan enam kelas korosivitas atmosfer berdasarkan laju kehilangan logam kupon standar tahun pertama: <strong><code>C1</code></strong> (dalam ruang kering), <strong><code>C2</code></strong>, <strong><code>C3</code></strong> (kota), <strong><code>C4</code></strong> (industri/pantai), <strong><code>C5</code></strong> (sangat tinggi), dan <strong><code>CX</code></strong> (lepas pantai ekstrem).</p>
<h4>Definisi &amp; notasi</h4><p>Baja karbon tahun 1: <code>C2</code> (<code>1,3–25 μm</code>), <code>C3</code> (<code>25–50 μm</code>), <code>C4</code> (<code>50–80 μm</code>), <code>C5</code> (<code>80–200 μm</code>) (ISO 9227, 2022; Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan kategori lokasi proyek berdasarkan jarak ke pantai, kelembapan, dan polusi. 2. Gunakan tabel <code>ISO 9223</code> untuk memilih ketebalan cat/galvanis di <code>ISO 12944</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Struktur jembatan <strong><code>500 m</code> dari pantai</strong> masuk kategori <strong><code>C4–C5</code></strong> (<code>50–200 μm/tahun</code> pada baja telanjang!). Tanpa proteksi, pelat baja <code>10 mm</code> kehilangan hingga <code>~2 mm</code> dalam <code>10 tahun</code>. Latihan: kategori apakah gudang ber-AC kering? Jawaban: <strong><code>C1</code></strong> (<code>&lt; 1,3 μm/tahun</code>).</p>
<h4>Batas Cakupan</h4><p>Angka laju atmosfer jangka panjang akan melambat sesuai hukum pangkat Bab 11.</p>
<h4>Keterkaitan</h4><p>Jembatan antara uji percepatan Bab 3 dan desain lapangan.</p>
<h4>Kesalahan umum</h4><p>Memakai laju korosi kategori <code>C2</code> pedalaman untuk merancang dermaga tepi laut.</p>
</details>
<details>
<summary><h3>B. Faktor <em>Time of Wetness</em> (TOW) dan Deposit Klorida/Sulfur</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali tiga parameter cuaca utama yang mengendalikan laju korosi atmosfer: <code>TOW</code>, <code>Cl^-</code>, dan <code>SO_2</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali tiga parameter cuaca utama yang mengendalikan laju korosi atmosfer: <code>TOW</code>, <code>Cl^-</code>, dan <code>SO_2</code>.</p>
<h4>Poin bahasan</h4><p>Korosi atmosfer hanya berjalan aktif selama permukaan logam <strong>basah</strong> (<em>Time of Wetness</em>, <strong><code>TOW</code></strong>: jumlah jam per tahun ketika <code>T &gt; 0 °C</code> dan <code>RH &gt; 80%</code>). Kehadiran garam <strong><code>Cl^-</code></strong> dan <strong><code>SO_2</code></strong> mempercepatnya tajam.</p>
<h4>Definisi &amp; notasi</h4><p>Kelas deposisi <code>Cl^-</code>: <code>S0</code> (<code>≤ 3</code>) hingga <code>S3</code> (<code>300–1500 mg/m²·hari</code>) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur <code>RH</code> dan suhu tahunan untuk menghitung <code>TOW</code> (<code>τ1–τ5</code>). 2. Pasang <em>wet candle</em> untuk mengukur laju deposisi garam laut (<code>Cl^-</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Di kota tropis pesisir (<code>RH</code> rata-rata <code>&gt; 80%</code> sepanjang malam), <strong><code>TOW</code></strong> dapat mencapai <strong><code>4000–6000 jam/tahun</code></strong> (<code>τ4–τ5</code>), dua hingga tiga kali lipat iklim sedang kering! Latihan: mengapa angin pantai yang kering tetap berbahaya? Jawaban: garam menumpuk di permukaan dan segera menyerap uap air (<em>deliquescence</em>) begitu <code>RH</code> naik.</p>
<h4>Batas Cakupan</h4><p>Model fungsi dosis–respons penuh merujuk <code>ISO 9223</code>.</p>
<h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa korosi di Indonesia/Aceh pesisir tergolong tinggi.</p>
<h4>Kesalahan umum</h4><p>Menilai tingkat korosivitas hanya dari curah hujan tahunan tanpa melihat kelembapan malam dan garam.</p>
</details>
<details>
<summary><h3>C. Uji Korosi Siklik (<em>Cyclic Corrosion Testing</em>, <code>CCT</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami keunggulan siklus basah–kering–lembap dalam meniru perilaku karat nyata dibanding kabut garam statis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami keunggulan siklus basah–kering–lembap dalam meniru perilaku karat nyata dibanding kabut garam statis.</p>
<h4>Poin bahasan</h4><p>Uji <em>Cyclic Corrosion Testing</em> (<strong><code>CCT</code></strong>) menggabungkan tahap <strong>semprot garam</strong>, <strong>pengeringan</strong>, dan <strong>kelembapan tinggi (<code>&gt; 95% RH</code>)</strong> secara bergantian dalam satu siklus harian.</p>
<h4>Definisi &amp; notasi</h4><p>Contoh siklus: <code>4 jam</code> semprot garam → <code>2 jam</code> kering <code>60 °C</code> → <code>2 jam</code> lembap <code>50 °C</code> (ISO 9227, 2022).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih standar siklus sesuai industri (misal <code>VDA 621-415</code> atau <code>GMW 14872</code> otomotif). 2. Lakukan evaluasi berkala tiap <code>10–20</code> siklus.</p>
<h4>Contoh &amp; latihan</h4><p>Pada uji <code>CCT</code>, lapisan karat baja membentuk <strong>struktur rapat mirip karat lapangan asli</strong> sehingga korelasi peringkat cat terhadap uji lapangan <code>3–5 tahun</code> jauh melampaui <code>NSS</code> biasa! Latihan: apa kelemahan <code>CCT</code> dibanding <code>NSS</code>? Jawaban: peralatan lebih mahal dan waktu siklus lebih rumit dikendalikan.</p>
<h4>Batas Cakupan</h4><p>Standar otomotif dan struktur kelautan modern semakin mengutamakan <code>CCT</code>.</p>
<h4>Keterkaitan</h4><p>Solusi kompromi antara kecepatan <code>NSS</code> dan realisme atmosfer.</p>
<h4>Kesalahan umum</h4><p>Mengira semua laboratorium uji korosi otomatis memiliki kemampuan <code>CCT</code>.</p>
</details>
<details>
<summary><h3>D. Pemasangan Rak Uji Luar Ruang (<em>Atmospheric Exposure Rack</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan orientasi sudut (<code>30–45°</code>) dan ketinggian rak lapangan agar sesuai standar pengujian internasional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan orientasi sudut (<code>30–45°</code>) dan ketinggian rak lapangan agar sesuai standar pengujian internasional.</p>
<h4>Poin bahasan</h4><p>Sampel dipasang miring menghadap <strong>khatulistiwa</strong> (atau arah angin laut dominan) pada sudut <strong><code>30–45°</code></strong> dengan isolator keramik/PTFE untuk mencegah <strong>korosi galvanik</strong> dengan rangka baja!</p>
<h4>Definisi &amp; notasi</h4><p>Isolasi wajib: <em>washer</em> &amp; <em>bushing</em> PTFE/nilon; jarak antar-kupon <code>≥ 2 cm</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang rak di lokasi yang merepresentasikan kondisi servis. 2. Gunakan <code>4</code> set kupon untuk ditarik bertahap (<code>6 bulan, 1 tahun, 2 tahun, 5 tahun</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan menarik sampel pada <strong><code>4</code> titik waktu berbeda</strong>, kita dapat memplot <strong>kurva kinetika penurunan laju korosi</strong> dan mendapatkan eksponen <strong><code>n</code></strong> hukum pangkat (Bab 11)! Latihan: mengapa kupon perlu diletakkan menghadap arah datangnya angin laut pada lokasi pantai? Jawaban: untuk menangkap skenario paparan klorida terburuk (<em>worst-case</em>).</p>
<h4>Batas Cakupan</h4><p>Acuan standar lokasi luar ruang merujuk <code>ISO 8565</code> / <code>ASTM G50</code>.</p>
<h4>Keterkaitan</h4><p>Penghubung eksperimen lapangan ke model ekstrapolasi Bab 11.</p>
<h4>Kesalahan umum</h4><p>Memasang kupon tembaga atau aluminium langsung dengan baut baja pada rangka besi rak uji.</p>
</details>
<details>
<summary><h3>E. Perbedaan Korosi Sisi Atas (<em>Skyward</em>) vs Sisi Bawah (<em>Groundward</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis mengapa sisi bawah pelat baja luar ruang sering berkarat lebih parah daripada sisi atasnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis mengapa sisi bawah pelat baja luar ruang sering berkarat lebih parah daripada sisi atasnya.</p>
<h4>Poin bahasan</h4><p>Sisi atas (<strong>skyward</strong>) sering dicuci bersih oleh air hujan dan cepat dikeringkan matahari. Sebaliknya, sisi bawah (<strong>groundward</strong>) <strong>menyimpan garam dan embun jauh lebih lama</strong> sehingga laju korosinya lebih tinggi!</p>
<h4>Definisi &amp; notasi</h4><p>Rasio tipikal <em>groundward / skyward</em> pada baja luar ruang: <strong><code>1,2–2,0×</code></strong> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Timbang kehilangan massa total dan periksa kedalaman karat di kedua sisi secara terpisah. 2. Prioritaskan perlindungan lebih baik di bagian kolong jembatan/tangki yang terlindung hujan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pelat atap dan rangka jembatan, garam laut yang menempel di bagian kolong yang <strong>tidak pernah tercuci hujan</strong> memicu korosi <strong><code>~1,8×</code> lebih cepat</strong> daripada sisi atas! Latihan: mengapa pencucian air tawar berkala (<em>freshwater washdown</em>) pada struktur pantai sangat efektif? Jawaban: melarutkan garam sebelum memicu siklus basah.</p>
<h4>Batas Cakupan</h4><p>Wawasan penting inspeksi visual struktur baja terbuka.</p>
<h4>Keterkaitan</h4><p>Menjelaskan ketimpangan ketebalan karat pada pelat lapangan.</p>
<h4>Kesalahan umum</h4><p>Mengira bagian logam yang ternaungi atap pasti lebih awet daripada yang terkena hujan langsung.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Kupon Korosi Lapangan dan Pemantauan Inline Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara memasang kupon uji dan probe elektrik langsung di dalam pipa pabrik aktif untuk memantau korosi <em>real-time</em>.</p>
<details>
<summary><h3>A. Pemasangan <em>Strip Coupon</em> di Dalam Pipa (<em>Flush</em> vs <em>Centerline</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih posisi kedalaman kupon di dalam pipa agar mewakili kondisi aliran dinding atau fluida utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih posisi kedalaman kupon di dalam pipa agar mewakili kondisi aliran dinding atau fluida utama.</p>
<h4>Poin bahasan</h4><p>Kupon uji (<em>corrosion coupon</em>) dipasang melalui <em>access fitting</em> ke dalam pipa bertekanan. Posisi <strong><code>flush</code></strong> menempel rata dinding bawah pipa (mendeteksi air mengendap/<em>under-deposit</em>), sedangkan posisi <strong><code>centerline</code></strong> memantau aliran utama.</p>
<h4>Definisi &amp; notasi</h4><p>Laju dihitung sama dengan <code>ASTM G31</code>: <code>CR = (87.600 W)/(D A t)</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang kupon <em>strip</em> menghadap arah aliran fluida. 2. Gunakan <em>holder</em> berisolasi PTFE agar tidak terkopling galvanik dengan dinding pipa. 3. Tarik dan analisis tiap <code>30–90 hari</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pipa minyak–air berkecepatan lambat, kupon <strong><code>flush</code> di posisi jam 6</strong> (bawah) dapat menunjukkan laju korosi <strong><code>10×</code> lebih besar</strong> daripada kupon di posisi jam 12 (atas) karena adanya lapisan air terpisah (<em>water cut</em>)! Latihan: apa kelemahan kupon dibanding probe elektronik? Jawaban: kupon hanya memberi data <strong>rata-rata tertunda</strong> setelah ditarik, tidak <em>real-time</em>.</p>
<h4>Batas Cakupan</h4><p>Prosedur penarikan bertekanan (<em>hot retrieval</em>) memerlukan alat khusus dan pelatihan K3.</p>
<h4>Keterkaitan</h4><p>Metode <em>gold standard</em> validasi program inhibitor di pabrik migas.</p>
<h4>Kesalahan umum</h4><p>Memasang kupon di posisi jam 12 pada pipa horizontal untuk memantau korosi air.</p>
</details>
<details>
<summary><h3>B. Probe <em>Electrical Resistance</em> (ER)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung laju korosi secara kontinu dengan mengukur kenaikan tahanan listrik elemen logam yang menipis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju korosi secara kontinu dengan mengukur kenaikan tahanan listrik elemen logam yang menipis.</p>
<h4>Poin bahasan</h4><p>Probe <strong>ER</strong> mengukur perubahan <strong>tahanan listrik <code>R = ρ L / A</code></strong> pada kawat/pelat tipis yang terpapar fluida. Ketika logam terkorosi, luas penampang <strong><code>A</code> mengecil</strong> sehingga <strong><code>R</code> naik</strong> secara proporsional!</p>
<h4>Definisi &amp; notasi</h4><p><code>t_kehilangan = t_awal · (1 − R_0 / R)</code> (dengan kompensasi suhu elemen referensi) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pantau grafik penipisan logam (<code>μm</code> atau <code>mils</code>) terhadap waktu. 2. Kemiringan grafik langsung memberikan laju korosi <code>CR</code> (<code>mm/tahun</code>). 3. Gunakan di <strong>fluida non-konduktif</strong> (minyak, gas, uap).</p>
<h4>Contoh &amp; latihan</h4><p>Jika elemen ER setebal <code>250 μm</code> kehilangan <strong><code>25 μm</code></strong> dalam <strong><code>30 hari</code></strong>, laju korosi adalah <strong><code>0,30 mm/tahun</code></strong>. Karena memiliki elemen referensi tertutup, fluktuasi suhu fluida terkompensasi otomatis. Latihan: mengapa probe ER unggul dibanding LPR pada pipa minyak mentah? Jawaban: ER <strong>tidak memerlukan elektrolit konduktif</strong>!</p>
<h4>Batas Cakupan</h4><p>Kurang peka terhadap korosi <em>pitting</em> terlokalisasi yang sangat kecil.</p>
<h4>Keterkaitan</h4><p>Pasangan pemantauan <em>inline</em> utama bersama kupon dan LPR.</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>CR</code> dari satu titik pembacaan ER tunggal tanpa mengambil kemiringan waktu.</p>
</details>
<details>
<summary><h3>C. Probe <em>Linear Polarization Resistance</em> (LPR) <em>Online</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memantau laju korosi seketika (<em>instantaneous</em>) dalam sistem air pendingin dan ketel menggunakan probe <code>2–3</code> elektrode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memantau laju korosi seketika (<em>instantaneous</em>) dalam sistem air pendingin dan ketel menggunakan probe <code>2–3</code> elektrode.</p>
<h4>Poin bahasan</h4><p>Probe <strong>LPR</strong> menerapkan pulsa tegangan kecil <strong><code>±10 mV</code></strong> setiap beberapa menit dan mengukur arus respons untuk menghitung <strong><code>R_p</code></strong> dan <strong><code>CR</code></strong> secara langsung dalam hitungan menit!</p>
<h4>Definisi &amp; notasi</h4><p><code>i_corr = B / R_p</code>; <code>CR = 0,00327 (i_corr EW / ρ)</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang hanya pada fluida <strong>berkonduktivitas cukup</strong> (air pendingin, air terproduksi). 2. Cocokkan angka <code>CR</code> LPR dengan kupon berat setiap <code>3 bulan</code> untuk kalibrasi faktor <code>B</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Ketika pompa injeksi inhibitor mati pada sistem menara pendingin, pembacaan probe LPR melonjak dari <strong><code>0,03 mm/tahun</code> ke <code>0,45 mm/tahun</code> hanya dalam 30 menit</strong>! Latihan: apa yang terjadi jika probe LPR dipakai di pipa gas kering? Jawaban: tidak bekerja karena tidak ada elektrolit penghubung antar-elektrode.</p>
<h4>Batas Cakupan</h4><p>Prinsip elektrokimia LPR dibahas terperinci di Bab 7.</p>
<h4>Keterkaitan</h4><p>Alat deteksi dini kegagalan dosis bahan kimia.</p>
<h4>Kesalahan umum</h4><p>Memercayai nilai absolut <code>CR</code> dari probe LPR tanpa kalibrasi terhadap kupon berat lapangan.</p>
</details>
<details>
<summary><h3>D. Pemantauan Ketebalan Ultrasonik (<em>UT</em>) dan <em>Corrosion Mapping</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur penipisan dinding pipa aktual dari luar tanpa menghentikan operasi pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur penipisan dinding pipa aktual dari luar tanpa menghentikan operasi pabrik.</p>
<h4>Poin bahasan</h4><p>Alat <strong>UT</strong> menembakkan gelombang ultrasonik menembus dinding pipa dan mengukur waktu pantul (<em>time-of-flight</em>). Dengan membandingkan ketebalan <code>t_1</code> dan <code>t_2</code> pada selang waktu <strong><code>Δt</code></strong>, diperoleh laju korosi dinding aktual.</p>
<h4>Definisi &amp; notasi</h4><p><code>CR = (t_1 − t_2) / Δt</code>; <code>Sisa_Umur = (t_aktual − t_min) / CR</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan titik uji permanen (<em>TML / CML</em>) agar pengukuran berikutnya tepat di lokasi sama. 2. Koreksi kecepatan suara terhadap suhu dinding pipa. 3. Hitung sisa umur aman sebelum <code>t_min</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah pipa memiliki <code>t_awal = 10,0 mm</code>, <code>t_2 = 8,8 mm</code> setelah <strong><code>4 tahun</code></strong>, dan batas tebal minimum <strong><code>t_min = 6,0 mm</code></strong>: <strong><code>CR = 1,2 / 4 = 0,30 mm/tahun</code></strong>, sehingga sisa umur <strong><code>(8,8 − 6,0) / 0,30 = 9,3 tahun</code></strong>! Latihan: mengapa <code>UT</code> titik tunggal bisa melewatkan korosi lokal? Jawaban: sumuran kecil di antara titik <code>TML</code> tidak terbaca (perlu <em>grid scanning</em>).</p>
<h4>Batas Cakupan</h4><p>Dasar inspeksi berbasis risiko (<em>RBI</em>, Bab 13).</p>
<h4>Keterkaitan</h4><p>Alat verifikasi akhir penipisan nyata dinding aset.</p>
<h4>Kesalahan umum</h4><p>Membandingkan pembacaan <code>UT</code> baru terhadap ketebalan <em>nominal katalog</em> alih-alih <code>t_awal</code> aktual.</p>
</details>
<details>
<summary><h3>E. Rekonsiliasi Kupon vs ER vs LPR vs UT</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan kelebihan dan keterbatasan keempat metode pemantauan industri untuk menentukan strategi hibrida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kelebihan dan keterbatasan keempat metode pemantauan industri untuk menentukan strategi hibrida.</p>
<h4>Poin bahasan</h4><p>Tidak ada satu metode sempurna: <strong>kupon</strong> murah &amp; akurat secara fisik, <strong>ER</strong> bekerja di semua media, <strong>LPR</strong> tercepat mendeteksi transien kimia, dan <strong>UT</strong> mengukur dinding pipa asli secara langsung.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks pemilihan: media konduktif → <code>LPR + Kupon</code>; non-konduktif → <code>ER + Kupon</code>; verifikasi dinding → <code>UT</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan LPR/ER sebagai alarm dini harian. 2. Gunakan kupon sebagai kalibrator triwulanan. 3. Gunakan UT pada inspeksi tahunan untuk verifikasi sisa umur.</p>
<h4>Contoh &amp; latihan</h4><p>Jika probe LPR menunjukkan <code>0,05 mm/tahun</code> tetapi kupon <em>flush</em> menunjukkan <code>0,35 mm/tahun</code>, berarti kemungkinan ada <strong>serangan lokal / deposit</strong> yang tidak tertangkap faktor <code>B</code> LPR! Latihan: metode mana yang paling tepat untuk mendeteksi kegagalan <em>heat exchanger</em> air pendingin dalam <code>1 jam</code>? Jawaban: <strong>LPR</strong>.</p>
<h4>Batas Cakupan</h4><p>Menutup metode pengukuran fisik lapangan sebelum masuk metode elektrokimia Bab 6–9.</p>
<h4>Keterkaitan</h4><p>Integrasi praktis untuk Bab 13 (Risk &amp; Life Prediction).</p>
<h4>Kesalahan umum</h4><p>Mengandalkan satu alat pemantau tunggal untuk melindungi aset bernilai tinggi.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Kurva Polarisasi Potensiodinamik dan Metode Ekstrapolasi Tafel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara memperoleh <code>i_corr</code> dan <code>E_corr</code> secara presisi dari pemindaian kurva polarisasi di laboratorium.</p>
<details>
<summary><h3>A. Prosedur Pemindaian Potensiodinamik (<em>Tafel Scan</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menetapkan rentang potensial dan laju pindai (<code>scan rate</code>) yang aman agar kurva tidak terdistorsi arus kapasitif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan rentang potensial dan laju pindai (<code>scan rate</code>) yang aman agar kurva tidak terdistorsi arus kapasitif.</p>
<h4>Poin bahasan</h4><p>Pemindaian Tafel menggeser potensial dari sekitar <strong><code>E_corr − 250 mV</code></strong> hingga <strong><code>E_corr + 250 mV</code></strong> pada laju pindai lambat (<strong><code>0,167–1,0 mV/s</code></strong>) untuk menjaga kondisi kuasi-tunak.</p>
<h4>Definisi &amp; notasi</h4><p>Laju pindai standar <code>ASTM G5</code>: <code>0,167 mV/s</code> (<code>0,6 V/jam</code>) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tunggu OCP stabil (lihat Buku 14 Bab 16). 2. Mulai pindai dari katodik ke anodik (<code>-250 → +250 mV</code> vs OCP). 3. Rekam data <code>E</code> dan <code>log |i|</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika pemindaian dilakukan terlalu cepat (<code>20 mV/s</code>), arus pengisian kapasitansi <em>double layer</em> (<code>I_cap = C_dl · dE/dt</code>) membengkakkan arus terukur sehingga <strong><code>i_corr</code> tampak <code>2–3×</code> terlalu tinggi</strong>! Latihan: mengapa pemindaian dimulai dari sisi katodik dulu? Jawaban: agar permukaan logam tidak teroksidasi berat sebelum melewati <code>E_corr</code>.</p>
<h4>Batas Cakupan</h4><p>Memakai sel tiga elektrode yang sudah diperkenalkan pada Buku 14.</p>
<h4>Keterkaitan</h4><p>Langkah eksperimen untuk memperoleh data Bab 6/B.</p>
<h4>Kesalahan umum</h4><p>Memindai pada <code>10–50 mV/s</code> untuk mengejar waktu singkat di laboratorium.</p>
</details>
<details>
<summary><h3>B. Cara Melakukan Ekstrapolasi Tafel yang Valid</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan nilai <code>i_corr</code> dari perpotongan garis lurus cabang anodik dan katodik pada plot <code>E</code> vs <code>log |i|</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan nilai <code>i_corr</code> dari perpotongan garis lurus cabang anodik dan katodik pada plot <code>E</code> vs <code>log |i|</code>.</p>
<h4>Poin bahasan</h4><p><strong>Ekstrapolasi Tafel</strong> menarik garis lurus pada daerah linier cabang anodik dan/atau katodik minimal sejauh <strong><code>±50–100 mV</code> dari <code>E_corr</code></strong> hingga memotong garis horizontal <code>E_corr</code> untuk membaca <strong><code>i_corr</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>i_corr</code> dibaca di titik potong <code>(log i_corr, E_corr)</code>; kemudian dihitung <code>CR</code> Faraday (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hindari daerah melengkung <code>±50 mV</code> tepat di sekitar <code>E_corr</code>. 2. Pastikan cabang linier membentang minimal <strong><code>1</code> dekade arus</strong>. 3. Baca <code>i_corr</code> lalu hitung <code>β_a</code> dan <code>β_c</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sampel baja karbon di asam (<code>β_a = 65 mV/dek</code>, <code>β_c = 120 mV/dek</code>), perpotongan kedua garis Tafel tepat di <code>E_corr = −0,48 V</code> vs SCE menghasilkan <strong><code>i_corr = 42 μA/cm²</code></strong>, setara <strong><code>CR = 0,49 mm/tahun</code></strong>. Latihan: bila cabang anodik tidak linier akibat pasifitas, cabang mana yang dipakai? Jawaban: <strong>cabang katodik</strong> saja yang diekstrapolasi ke <code>E_corr</code>!</p>
<h4>Batas Cakupan</h4><p>Waspadai jatuh tegangan <code>IR</code> yang melengkungkan garis di arus tinggi.</p>
<h4>Keterkaitan</h4><p>Metode laboratorium utama penentu <code>i_corr</code> dan <code>B</code>.</p>
<h4>Kesalahan umum</h4><p>Menarik garis lurus Tafel terlalu dekat (<code>±20 mV</code>) dengan <code>E_corr</code>.</p>
</details>
<details>
<summary><h3>C. Keterbatasan Ekstrapolasi Tafel pada Kendali Difusi &amp; Pasifitas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali pola grafik yang tidak boleh dipaksa menggunakan garis lurus Tafel standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali pola grafik yang tidak boleh dipaksa menggunakan garis lurus Tafel standar.</p>
<h4>Poin bahasan</h4><p>Metode Tafel mengasumsikan kedua reaksi berada dalam <strong>kendali aktivasi murni</strong>. Bila cabang katodik mendatar/tegak akibat <strong>difusi oksigen (<code>i_L</code>)</strong> atau cabang anodik mengalami <strong>pasifitas</strong>, kurva tidak lagi linier.</p>
<h4>Definisi &amp; notasi</h4><p>Kendali difusi oksigen: gunakan <code>i_corr ≈ i_L</code> langsung (bukan ekstrapolasi Tafel!) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa kemiringan <code>β</code> hasil fitting. 2. Bila <code>|β_c| &gt; 250 mV/dekade</code>, curigai kendali difusi oksigen. 3. Bila <code>|β_a|</code> besar dan mendatar, curigai pasifitas atau efek <code>IR</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja di air laut tenang, cabang katodik membentuk bahu vertikal pada <strong><code>i_L ≈ 12 μA/cm²</code></strong>: langsung pakai nilai arus limit itu sebagai perkiraan <code>i_corr</code> (<strong><code>0,14 mm/tahun</code></strong>)! Latihan: mengapa ekstrapolasi Tafel sering merusak sampel untuk uji ulang? Jawaban: polarisasi anodik <code>+250 mV</code> melarutkan dan mengubah kekasaran permukaan logam.</p>
<h4>Batas Cakupan</h4><p>Untuk pemantauan tak merusak, gunakan LPR (Bab 7) atau EIS (Bab 8–9).</p>
<h4>Keterkaitan</h4><p>Menghindari kesalahan analisis perangkat lunak <em>auto-fit</em> potensiostat.</p>
<h4>Kesalahan umum</h4><p>Memencet tombol <em>auto Tafel fit</em> pada grafik lengkung tanpa memeriksa daerah liniernya secara visual.</p>
</details>
<details>
<summary><h3>D. Kurva Polarisasi Potensiodinamik Siklik (<code>ASTM G61</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menilai kerentanan logam pasif terhadap korosi <em>pitting</em> dan <em>crevice</em> melalui pembalikan arah pindai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kerentanan logam pasif terhadap korosi <em>pitting</em> dan <em>crevice</em> melalui pembalikan arah pindai.</p>
<h4>Poin bahasan</h4><p>Pada <strong>polarisasi siklik</strong>, potensial dipindai naik melewati <strong><code>E_pit</code></strong> hingga arus mencapai batas (misal <code>1 mA/cm²</code>), lalu arah pindai <strong>dibalik turun</strong> untuk mencari potensial repasivasi <strong><code>E_rp</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Kriteria risiko: <strong>histeresis positif</strong> (<code>i_balik &gt; i_maju</code>) → rentan <em>pitting</em> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat <code>E_corr</code>, <code>E_pit</code> (saat arus naik tajam), dan <code>E_rp</code> (saat kurva balik memotong kurva maju). 2. Bandingkan <code>E_rp</code> terhadap <code>E_corr</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sampel <code>SS 304</code> di <code>3,5% NaCl</code> (<code>25 °C</code>) menunjukkan <code>E_corr = −0,08 V</code>, <code>E_pit = +0,24 V</code>, dan kurva balik memotong jauh di bawah di <strong><code>E_rp = −0,12 V</code> vs SCE</strong> (<code>E_rp &lt; E_corr</code> → <strong>sangat rentan pitting!</strong>). Latihan: bagaimana tampilan kurva balik jika logam kebal <em>pitting</em>? Jawaban: kurva balik berada <strong>di sebelah kiri</strong> kurva maju (histeresis negatif).</p>
<h4>Batas Cakupan</h4><p>Uji kuantitatif kepekaan sumuran standar <code>ASTM G61</code>.</p>
<h4>Keterkaitan</h4><p>Melengkapi konsep pasifitas Buku 14 Bab 13 dengan metode uji nyata.</p>
<h4>Kesalahan umum</h4><p>Menilai ketahanan <em>pitting</em> hanya dari <code>E_pit</code> tanpa memeriksa nilai <code>E_rp</code>.</p>
</details>
<details>
<summary><h3>E. Perbandingan Laju Korosi Tafel vs Kehilangan Berat (<code>ASTM G31</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa hasil elektrokimia <code>i_corr</code> bisa berbeda dari hasil timbang <code>ASTM G31</code> hingga faktor <code>1,5–2×</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa hasil elektrokimia <code>i_corr</code> bisa berbeda dari hasil timbang <code>ASTM G31</code> hingga faktor <code>1,5–2×</code>.</p>
<h4>Poin bahasan</h4><p>Uji Tafel adalah <strong>potret sesaat</strong> pada menit pertama–kedua, sedangkan <code>ASTM G31</code> adalah <strong>rata-rata jangka panjang</strong> (hari–bulan). Jika karat membentuk lapisan pelindung seiring waktu, <code>CR_G31</code> lebih rendah daripada <code>CR_Tafel</code>!</p>
<h4>Definisi &amp; notasi</h4><p>Faktor perbandingan umum: <code>0,5 ≤ CR_Tafel / CR_G31 ≤ 2,0</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung keduanya pada kondisi larutan dan suhu persis sama. 2. Bila selisih <code>&gt; 3×</code>, cek apakah ada korosi lokal, jatuh <code>IR</code>, atau <em>chemical dissolution</em> non-elektrokimia.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja karbon di air laut, uji Tafel hari ke-1 memberi <strong><code>0,25 mm/tahun</code></strong>, sedangkan uji perendaman <code>30 hari</code> memberi <strong><code>0,12 mm/tahun</code></strong> karena lapisan karat <code>FeOOH</code> menghambat difusi <code>O_2</code>. Latihan: apa makna jika <code>CR_G31</code> jauh <em>lebih besar</em> daripada <code>CR_Tafel</code>? Jawaban: mungkin terjadi korosi intergranular/rontok butir atau kesalahan pembersihan <em>blank</em>.</p>
<h4>Batas Cakupan</h4><p>Validasi silang wajib pada proyek riset korosi serius.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dan Bab 6 secara kritis.</p>
<h4>Kesalahan umum</h4><p>Mengharapkan <code>CR_Tafel</code> dan <code>CR_G31</code> identik sampai 3 angka di belakang koma.</p>
</details>
<details>
<summary><h3>F. Evaluasi <em>Potentiostatic Hold</em> untuk Verifikasi Arus Tunak</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan uji potensial konstan (<em>potentiostatic</em>) untuk memverifikasi stabilitas arus pasif atau laju disolusi pada <code>E</code> tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan uji potensial konstan (<em>potentiostatic</em>) untuk memverifikasi stabilitas arus pasif atau laju disolusi pada <code>E</code> tetap.</p>
<h4>Poin bahasan</h4><p>Berbeda dari pindaian dinamis Tafel, uji <em><strong>potentiostatic hold</strong></em> menahan tegangan tetap pada satu nilai <code>E</code> (misal <code>+0,1 V</code> vs SCE) selama beberapa jam untuk memantau apakah arus <strong><code>i(t)</code></strong> <strong>meluruh stabil</strong> (pasif) atau <strong>melonjak naik</strong> (<em>pitting</em>!).</p>
<h4>Definisi &amp; notasi</h4><p>Indikator pasifitas stabil: <code>i(t)</code> turun dan mendatar <code>&lt; 1–10 μA/cm²</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan potensial uji konstan. 2. Plot <code>i</code> terhadap waktu <code>t</code> (<code>1–24 jam</code>). 3. Lonjakan arus tajam tiba-tiba menandakan <strong>inisiasi pitting lokal</strong>.</p>
<h4>Contoh &amp; latihan</h4><p>Dua baja tahan karat ditahan pada <code>+0,20 V</code> vs SCE di larutan klorida: arus <strong><code>SS 316</code></strong> meluruh mulus ke <code>0,8 μA/cm²</code> selama <code>6 jam</code>, sedangkan <strong><code>SS 304</code></strong> melonjak mendadak ke <strong><code>800 μA/cm²</code></strong> pada menit ke-42 akibat lubang <em>pitting</em>! Latihan: mengapa uji ini melengkapi kurva potensiodinamik? Jawaban: menangkap fenomena <strong>waktu induksi</strong> <em>pitting</em> yang terlewat pada pindaian cepat.</p>
<h4>Batas Cakupan</h4><p>Pengantar uji <em>chronoamperometry</em> dalam penelitian korosi.</p>
<h4>Keterkaitan</h4><p>Melengkapi uji Tafel dan siklik Bab 6.</p>
<h4>Kesalahan umum</h4><p>Mengira tidak munculnya <em>pitting</em> selama <code>10 menit</code> pindai menjamin logam kebal dalam paparan <code>24 jam</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Metode Linear Polarization Resistance (LPR) dan Persamaan Stern–Geary</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rumus kuantitatif Stern–Geary untuk mengubah tahanan polarisasi <code>R_p</code> menjadi laju korosi tak merusak.</p>
<details>
<summary><h3>A. Penurunan Singkat Persamaan Stern–Geary (<code>i_corr = B / R_p</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung konstanta proporsionalitas <strong><code>B</code></strong> dari kemiringan Tafel <code>β_a</code> dan <code>β_c</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung konstanta proporsionalitas <strong><code>B</code></strong> dari kemiringan Tafel <code>β_a</code> dan <code>β_c</code>.</p>
<h4>Poin bahasan</h4><p>Dengan melinierkan persamaan Butler–Volmer di jendela sempit <strong><code>±10 mV</code></strong> sekitar <code>E_corr</code>, diperoleh hubungan berbanding terbalik antara <code>i_corr</code> dan kemiringan kurva <strong><code>R_p = (ΔE / Δi)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>i_corr = B / R_p</code>; <code>B = (β_a · β_c) / [2,303 (β_a + β_c)]</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur kemiringan <code>β_a</code> dan <code>β_c</code> (dalam <code>mV/dekade</code>). 2. Hitung konstanta <code>B</code> (<code>mV</code>). 3. Bagi <code>B</code> dengan <code>R_p</code> (<code>Ω·cm²</code>) untuk memperoleh <code>i_corr</code> (<code>mA/cm²</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>β_a = 60 mV/dek</code> dan <code>β_c = 120 mV/dek</code>: <strong><code>B = (60 × 120) / [2,303 × 180] = 17,4 mV</code></strong>. Dengan <code>R_p = 1000 Ω·cm²</code>, diperoleh <strong><code>i_corr = 17,4 / 1000 = 0,0174 mA/cm² = 17,4 μA/cm²</code></strong> (<code>≈ 0,20 mm/tahun</code> untuk baja!). Latihan: berapa <code>B</code> bila <code>β_a = β_c = 120 mV/dek</code>? Jawaban: <strong><code>26,05 mV</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada korosi seragam dengan gangguan kecil <code>|ΔE| ≤ 15 mV</code>.</p>
<h4>Keterkaitan</h4><p>Jantung teoretis probe LPR industri Bab 5/C.</p>
<h4>Kesalahan umum</h4><p>Lupa faktor <code>2,303</code> pada rumus <code>B</code> atau mencampur satuan <code>V</code> dengan <code>mV</code>.</p>
</details>
<details>
<summary><h3>B. Nilai Konstanta <code>B</code> pada Kendali Difusi Oksigen</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyesuaikan konstanta <code>B</code> saat reaksi katodik dibatasi difusi (<code>β_c → ∞</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan konstanta <code>B</code> saat reaksi katodik dibatasi difusi (<code>β_c → ∞</code>).</p>
<h4>Poin bahasan</h4><p>Ketika reaksi katodik dikendalikan penuh oleh difusi oksigen (<code>β_c → ∞</code>), persamaan Stern–Geary menyederhana menjadi <strong><code>B = β_a / 2,303</code></strong> — hampir sama dengan nilai default <strong><code>B = 26 mV</code></strong> untuk sistem baja aktif!</p>
<h4>Definisi &amp; notasi</h4><p><code>lim_{β_c→∞} B = β_a / 2,303</code> (contoh <code>β_a = 60 mV</code> → <code>B = 26,05 mV</code>) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah <code>β_c</code> sangat besar/vertikal. 2. Gunakan <code>B = 26 mV</code> (aktif) atau <code>B = 52 mV</code> (pasif) hanya sebagai estimasi awal sebelum uji Tafel/kupon.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk baja karbon di air laut netral (<code>β_a ≈ 60 mV/dek</code>, <code>β_c → ∞</code>), <strong><code>B = 60 / 2,303 = 26,05 mV</code></strong>. Jika <code>R_p = 2000 Ω·cm²</code>, maka <code>i_corr = 13,0 μA/cm²</code> (<strong><code>0,15 mm/tahun</code></strong>). Latihan: mengapa menggunakan <code>B = 26 mV</code> untuk baja di semua kondisi dapat meleset hingga <code>2×</code>? Jawaban: karena <code>β_a</code> dan <code>β_c</code> berubah tergantung <code>pH</code> dan inhibitor.</p>
<h4>Batas Cakupan</h4><p>Kalibrasi silang dengan <code>ASTM G31</code> direkomendasikan bila akurasi <code>&lt; 20%</code> dibutuhkan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 7/A untuk air netral dan air laut.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai <code>B</code> tetap <code>26 mV</code> tanpa mencatat asumsinya pada laporan uji.</p>
</details>
<details>
<summary><h3>C. Koreksi Tahanan Larutan (<code>R_s</code>) pada Pengukuran <code>R_p</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghilangkan galat <code>R_s</code> yang menyembunyikan laju korosi sebenarnya di elektrolit encer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan galat <code>R_s</code> yang menyembunyikan laju korosi sebenarnya di elektrolit encer.</p>
<h4>Poin bahasan</h4><p>Nilai tahanan yang terukur langsung dari pindaian LPR sebenarnya adalah <strong><code>R_p,terukur = R_p + R_s</code></strong>. Pada air tawar atau beton berresistivitas tinggi, <strong><code>R_s</code></strong> bisa sama besar atau lebih besar dari <code>R_p</code>!</p>
<h4>Definisi &amp; notasi</h4><p><code>R_p,sejati = R_p,terukur − R_s</code> (ASTM G59 / Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur <code>R_s</code> menggunakan <code>EIS</code> frekuensi tinggi atau <em>current interrupt</em>. 2. Kurangkan <code>R_s</code> dari <code>R_p,terukur</code>. 3. Baru hitung <code>i_corr = B / R_p,sejati</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>R_p,terukur = 1200 Ω·cm²</code> dan <code>R_s = 800 Ω·cm²</code>, maka <strong><code>R_p,sejati = 400 Ω·cm²</code></strong>. Tanpa koreksi <code>R_s</code>, laju korosi terhitung <strong><code>3×</code> lebih rendah</strong> daripada kenyataan! Latihan: kapan <code>R_s</code> dapat diabaikan? Jawaban: di elektrolit sangat konduktif seperti air laut (<code>R_s &lt; 10 Ω·cm²</code> vs <code>R_p &gt; 1000 Ω·cm²</code>).</p>
<h4>Batas Cakupan</h4><p>Paling akurat dikoreksi langsung menggunakan teknik EIS (Bab 8–9).</p>
<h4>Keterkaitan</h4><p>Menghubungkan polarisasi ohmik (Buku 14 Bab 6) ke ketelitian LPR.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan <code>R_s</code> saat melakukan uji LPR pada air suling atau air hujan.</p>
</details>
<details>
<summary><h3>D. Prosedur Standar Uji LPR (<code>ASTM G59</code>) dan Validasi Linieritas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memastikan rentang pindai <code>±10 mV</code> benar-benar berada pada segmen garis lurus dengan <code>R² &gt; 0,98</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan rentang pindai <code>±10 mV</code> benar-benar berada pada segmen garis lurus dengan <code>R² &gt; 0,98</code>.</p>
<h4>Poin bahasan</h4><p>Dalam uji <strong><code>ASTM G59</code></strong>, potensial dipindai dari <code>E_corr − 20 mV</code> hingga <code>E_corr + 20 mV</code> (biasanya <code>0,167 mV/s</code>), lalu regresi linier dihitung pada rentang <code>±10 mV</code> di dekat <code>E_corr</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_p = slope(E terhadap i)</code> pada <code>|E − E_corr| ≤ 10 mV</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot <code>E</code> (sumbu Y) vs <code>i</code> (sumbu X) pada skala <strong>linier</strong>. 2. Periksa simetri kurva di sekitar <code>E_corr</code>. 3. Hitung kemiringan dan cek <code>R² ≥ 0,98</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika arus berubah dari <code>−5,0 μA/cm²</code> (di <code>−10 mV</code>) menjadi <code>+5,0 μA/cm²</code> (di <code>+10 mV</code>), maka <strong><code>R_p = 0,020 V / 10^-5 A/cm² = 2000 Ω·cm²</code></strong>. Latihan: apa makna jika garis lurus tidak melewati titik <code>(0, E_corr)</code>? Jawaban: OCP masih bergeser (<em>drift</em>) atau laju pindai terlalu cepat.</p>
<h4>Batas Cakupan</h4><p>Pengukuran cepat ini dapat diulang tiap <code>30–60 menit</code> pada sampel sama.</p>
<h4>Keterkaitan</h4><p>Memungkinkan pelacakan evolusi <code>CR(t)</code> sepanjang waktu.</p>
<h4>Kesalahan umum</h4><p>Menganalisis kurva LPR pada sumbu <code>log |i|</code> seperti grafik Tafel.</p>
</details>
<details>
<summary><h3>E. Kelebihan dan Keterbatasan LPR untuk Pemantauan Rutin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merangkum situasi ideal penerapan LPR dibanding metode kupon dan Tafel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum situasi ideal penerapan LPR dibanding metode kupon dan Tafel.</p>
<h4>Poin bahasan</h4><p><strong>Kelebihan:</strong> cepat (<code>&lt; 5 menit</code>), tak merusak (<em>non-destructive</em>), langsung memberi <code>CR</code> <em>real-time</em>. <strong>Keterbatasan:</strong> hanya akurat untuk korosi <strong>seragam</strong>, butuh elektrolit konduktif, dan bergantung pada nilai <code>B</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Target ideal: <code>R_s &lt;&lt; R_p</code>, korosi seragam, <code>C_dl</code> stabil (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan LPR untuk evaluasi efektivitas inhibitor dari jam ke jam. 2. Gunakan <code>EIS</code> bila sistem memiliki lapisan cat tebal atau resistivitas larutan tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Saat menambahkan inhibitor organik, probe LPR menunjukkan kenaikan <strong><code>R_p</code></strong> dari <code>500</code> ke <code>15.000 Ω·cm²</code> dalam <code>2 jam</code> (<strong>efisiensi inhibisi <code>96,7%</code></strong>)! Latihan: dapatkah LPR memprediksi kapan sumuran <em>pitting</em> <code>SS 316</code> akan menembus pipa? Jawaban: tidak, karena <code>i_corr</code> rata-rata tampak rendah meski satu titik lokal menembus cepat.</p>
<h4>Batas Cakupan</h4><p>Pengantar menuju spektroskopi impedansi (EIS) di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup bab LPR sebelum masuk arus bolak-balik AC.</p>
<h4>Kesalahan umum</h4><p>Memakai LPR untuk menguji mutu lapisan cat epoksi tebal yang bersifat isolator.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Pengantar Impedansi Elektrokimia (EIS): Konsep dan Rangkaian Ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan <em>Electrochemical Impedance Spectroscopy</em> (EIS) untuk memisahkan tahanan larutan <code>R_s</code>, tahanan korosi <code>R_ct</code>, dan kapasitansi <em>double layer</em>.</p>
<details>
<summary><h3>A. Prinsip Dasar Gangguan Sinusoidal AC (<code>Z = E / I</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa sinyal AC kecil berbagai frekuensi mampu memisahkan proses cepat dan lambat di permukaan logam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa sinyal AC kecil berbagai frekuensi mampu memisahkan proses cepat dan lambat di permukaan logam.</p>
<h4>Poin bahasan</h4><p><strong>EIS</strong> menerapkan gelombang tegangan sinus sangat kecil (<strong><code>5–10 mV rms</code></strong>) di atas <code>E_corr</code> pada rentang frekuensi lebar (<strong><code>100 kHz</code> hingga <code>10 mHz</code></strong>). Respon arus dan <strong>pergeseran fase <code>φ</code></strong> menghasilkan impedansi kompleks <strong><code>Z(ω)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Z(ω) = Z&#x27; + j Z&#x27;&#x27;</code>; <code>|Z| = ΔE / ΔI</code>; <code>tan φ = Z&#x27;&#x27; / Z&#x27;</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan amplitudo cukup kecil (<code>5–10 mV</code>) agar sistem tetap <strong>linier</strong>. 2. Tunggu kondisi tunak sebelum memindai frekuensi rendah (<code>&lt; 0,1 Hz</code>). 3. Cek stabilitas sistem.</p>
<h4>Contoh &amp; latihan</h4><p>Pada resistor murni (<code>R</code>), arus sefase dengan tegangan (<code>φ = 0°</code>). Pada kapasitor murni (<code>C</code>), arus mendahului tegangan <code>90°</code> (<code>φ = −90°</code>). Permukaan logam berkarat selalu berada di antaranya (<strong><code>0°</code> hingga <code>−90°</code></strong>). Latihan: mengapa frekuensi <code>100 kHz</code> tidak butuh waktu lama dibanding <code>10 mHz</code>? Jawaban: <code>1</code> siklus <code>10 mHz</code> saja memakan waktu <code>100 detik</code>!</p>
<h4>Batas Cakupan</h4><p>Pengolahan matematis mendalam <em>Kramers–Kronig</em> dirujuk secara singkat di Bab 9.</p>
<h4>Keterkaitan</h4><p>Dasar pembacaan plot Nyquist dan Bode Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menggunakan amplitudo <code>100 mV</code> pada EIS sehingga merusak asumsi linieritas.</p>
</details>
<details>
<summary><h3>B. Rangkaian Ekuivalen Randles (<code>R_s</code>, <code>R_ct</code>, <code>C_dl</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghubungkan setiap komponen listrik rangkaian Randles dengan elemen fisik nyata pada antarmuka logam–larutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan setiap komponen listrik rangkaian Randles dengan elemen fisik nyata pada antarmuka logam–larutan.</p>
<h4>Poin bahasan</h4><p>Model paling sederhana korosi logam telanjang adalah <strong>rangkaian Randles</strong>: <strong><code>R_s</code></strong> (tahanan elektrolit) dirangkai seri dengan pasangan paralel <strong><code>R_ct</code></strong> (tahanan transfer muatan / korosi) dan <strong><code>C_dl</code></strong> (kapasitansi <em>double layer</em>).</p>
<h4>Definisi &amp; notasi</h4><p><code>Z = R_s + R_ct / (1 + j ω R_ct C_dl)</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pada <strong>frekuensi sangat tinggi</strong> (<code>ω → ∞</code>), kapasitor <code>C_dl</code> hubung singkat → <code>Z = R_s</code>. 2. Pada <strong>frekuensi sangat rendah</strong> (<code>ω → 0</code>), kapasitor terbuka → <code>Z = R_s + R_ct</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika pada <code>100 kHz</code> terbaca <code>Z = 20 Ω·cm²</code> dan pada <code>10 mHz</code> terbaca <code>Z = 2020 Ω·cm²</code>, maka <strong><code>R_s = 20 Ω·cm²</code></strong> dan <strong><code>R_ct = 2000 Ω·cm²</code></strong>! Latihan: komponen mana yang langsung berbanding terbalik dengan laju korosi? Jawaban: <strong><code>R_ct</code></strong> (semakin besar <code>R_ct</code>, semakin lambat korosi).</p>
<h4>Batas Cakupan</h4><p>Untuk cat organik ditambahkan komponen <code>C_coat</code> dan <code>R_pore</code>.</p>
<h4>Keterkaitan</h4><p>Model fondasi seluruh interpretasi EIS Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menukar nilai <code>R_s</code> dengan <code>R_ct</code> pada pembacaan impedansi frekuensi rendah.</p>
</details>
<details>
<summary><h3>C. <em>Constant Phase Element</em> (<code>CPE</code>) untuk Permukaan Nyata</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa logam kasar berkarat tidak membentuk setengah lingkaran sempurna melainkan tertekan (<em>depressed semicircle</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa logam kasar berkarat tidak membentuk setengah lingkaran sempurna melainkan tertekan (<em>depressed semicircle</em>).</p>
<h4>Poin bahasan</h4><p>Pada permukaan logam industri yang kasar, berpori, atau tidak seragam, kapasitor ideal <code>C_dl</code> digantikan oleh <em>Constant Phase Element</em> (<strong><code>CPE</code></strong>) dengan eksponen <strong><code>n</code></strong> (<code>0 &lt; n ≤ 1</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>Z_CPE = 1 / [Q (j ω)^n]</code> (<code>n = 1</code> kapasitor ideal; <code>n = 0</code> resistor murni) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa bentuk busur lingkaran di plot Nyquist. 2. Bila pusat lingkaran jatuh di bawah sumbu X, ganti <code>C_dl</code> dengan <code>CPE</code>. 3. Laporkan nilai <code>n</code> (biasanya <code>0,75–0,95</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Permukaan baja dipoles halus menghasilkan <code>n ≈ 0,95</code>, sedangkan baja berkarat kasar menghasilkan <strong><code>n ≈ 0,78</code></strong>. Latihan: elemen listrik apa yang diwakili oleh <code>n = 0,5</code>? Jawaban: impedansi <strong>difusi Warburg</strong>!</p>
<h4>Batas Cakupan</h4><p>Pengenalan konseptual; rumus konversi <code>CPE → C_eff</code> (Brug/Hsu–Mansfeld) berada di literatur lanjutan.</p>
<h4>Keterkaitan</h4><p>Meningkatkan kualitas <em>fitting</em> data EIS laboratorium.</p>
<h4>Kesalahan umum</h4><p>Memaksa fitting kapasitor ideal (<code>n = 1</code>) pada sampel berpori yang melenceng jauh.</p>
</details>
<details>
<summary><h3>D. Impedansi Difusi Warburg (<code>Z_W</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali ciri khas kendali difusi oksigen atau ion di frekuensi rendah pada grafik EIS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali ciri khas kendali difusi oksigen atau ion di frekuensi rendah pada grafik EIS.</p>
<h4>Poin bahasan</h4><p>Ketika reaksi korosi dibatasi oleh laju difusi oksigen menuju logam, muncul <strong>ekor garis lurus bersudut <code>45°</code></strong> di daerah frekuensi rendah pada plot Nyquist yang disebut <strong>impedansi Warburg (<code>Z_W</code>)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Z_W = σ ω^(−1/2) (1 − j)</code> (sudut fase <code>−45°</code>) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Amati ekor lurus di sisi kanan bawah frekuensi rendah (<code>&lt; 1 Hz</code>). 2. Ukur sudut kemiringannya terhadap sumbu real (<code>≈ 45°</code>). 3. Simpulkan bahwa difusi ikut mengendalikan reaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Baja karbon di air laut tenang sering menampilkan <strong>setengah lingkaran kecil</strong> diikuti <strong>ekor <code>45°</code></strong> di bawah <code>0,1 Hz</code>, mengonfirmasi kendali difusi oksigen! Latihan: apa yang terjadi pada ekor Warburg jika larutan diaduk kuat? Jawaban: lapisan difusi menipis sehingga ekor <code>45°</code> menyusut dan berubah menjadi busur terbatas.</p>
<h4>Batas Cakupan</h4><p>Selaras dengan kendali difusi diagram Evans pada Buku 14.</p>
<h4>Keterkaitan</h4><p>Bukti diagnostik kuat dari pengujian AC.</p>
<h4>Kesalahan umum</h4><p>Mengira garis lurus <code>45°</code> di frekuensi rendah adalah derau (<em>noise</em>) instrumen.</p>
</details>
<details>
<summary><h3>E. Keunggulan Unik EIS untuk Sistem Pelapis (<em>Coating</em>) Berisolasi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa EIS mampu menilai kualitas cat jauh sebelum mata telanjang melihat karat pertama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa EIS mampu menilai kualitas cat jauh sebelum mata telanjang melihat karat pertama.</p>
<h4>Poin bahasan</h4><p>Cat organik sehat bertindak sebagai <strong>kapasitor berimpedansi sangat tinggi (<code>|Z| &gt; 10^8–10^10 Ω·cm²</code>)</strong> yang tidak bisa diukur LPR biasa. Saat air merembes masuk, <strong><code>|Z|</code></strong> di frekuensi rendah (<code>0,01 Hz</code>) turun beberapa dekade!</p>
<h4>Definisi &amp; notasi</h4><p>Kriteria cepat cat organik: <code>|Z|_0,01Hz &gt; 10^8 Ω·cm²</code> (sangat baik); <code>&lt; 10^6 Ω·cm²</code> (gagal!) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur EIS panel bercat dari minggu ke minggu selama perendaman. 2. Pantau penurunan <code>|Z|</code> pada <code>0,01 Hz</code> dan kenaikan kapasitansi cat <code>C_coat</code>. 3. Prediksi kegagalan sebelum karat terlihat.</p>
<h4>Contoh &amp; latihan</h4><p>Cat epoksi baru memiliki <code>|Z|_0,01Hz = 5 × 10^9 Ω·cm²</code>. Setelah <code>4 minggu</code> direndam air garam, nilai tersebut anjlok ke <strong><code>2 × 10^6 Ω·cm²</code></strong> meski permukaan cat masih tampak mulus — tanda air sudah menembus pori! Latihan: mengapa <code>C_coat</code> naik saat air meresap ke dalam cat? Jawaban: karena konstanta dielektrik air (<code>ε_r ≈ 80</code>) jauh lebih besar daripada polimer cat (<code>ε_r ≈ 3–5</code>).</p>
<h4>Batas Cakupan</h4><p>Analisis <em>breakpoint frequency</em> cat dibahas pada buku proteksi permukaan.</p>
<h4>Keterkaitan</h4><p>Aplikasi industri paling berharga dari EIS.</p>
<h4>Kesalahan umum</h4><p>Menggunakan LPR DC untuk menguji cat epoksi baru yang bertahanan gigaohm.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Membaca Plot Nyquist dan Plot Bode pada EIS</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan praktis membaca grafik Nyquist dan Bode untuk mengekstrak <code>R_s</code>, <code>R_ct</code>, dan jumlah konstanta waktu.</p>
<details>
<summary><h3>A. Anatomi Plot Nyquist (<code>−Z&#x27;&#x27;</code> vs <code>Z&#x27;</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengekstrak nilai <code>R_s</code> dan <code>R_ct</code> langsung dari perpotongan sumbu real plot Nyquist.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengekstrak nilai <code>R_s</code> dan <code>R_ct</code> langsung dari perpotongan sumbu real plot Nyquist.</p>
<h4>Poin bahasan</h4><p><strong>Plot Nyquist</strong> memetakan bagian imajiner negatif (<strong><code>−Z&#x27;&#x27;</code></strong>) terhadap bagian real (<strong><code>Z&#x27;</code></strong>). Setiap proses fisik muncul sebagai satu <strong>setengah lingkaran</strong>, dengan frekuensi <strong>tinggi di kiri</strong> dan <strong>rendah di kanan</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Perpotongan kiri <code>= R_s</code>; diameter setengah lingkaran <code>= R_ct</code>; puncak <code>f_max = 1 / (2 π R_ct C_dl)</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan skala sumbu X dan Y <strong>sama</strong> (<em>aspect ratio</em> <code>1:1</code>) agar lingkaran tidak tampak lonjong palsu. 2. Baca <code>R_s</code> di ujung kiri. 3. Hitung diameter lingkaran sebagai <code>R_ct</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika setengah lingkaran memotong sumbu <code>Z&#x27;</code> di <strong><code>15 Ω·cm²</code></strong> (kiri) dan <strong><code>1515 Ω·cm²</code></strong> (kanan), maka <strong><code>R_s = 15 Ω·cm²</code></strong> dan <strong><code>R_ct = 1500 Ω·cm²</code></strong>. Jika puncak berada di <strong><code>f = 10 Hz</code></strong>, maka <strong><code>C_dl = 1/(2π×10×1500) = 10,6 μF/cm²</code></strong>. Latihan: nilai <code>C_dl</code> baja telanjang umumnya berada di kisaran berapa? Jawaban: <strong><code>10–100 μF/cm²</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Plot Nyquist tidak menampilkan angka frekuensi langsung pada sumbunya.</p>
<h4>Keterkaitan</h4><p>Dipasangkan selalu dengan plot Bode Bab 9/B.</p>
<h4>Kesalahan umum</h4><p>Mencetak plot Nyquist dengan skala sumbu X dan Y berbeda sehingga mengubah sudut Warburg <code>45°</code>.</p>
</details>
<details>
<summary><h3>B. Anatomi Plot Bode (<code>log |Z|</code> dan <code>φ</code> vs <code>log f</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membaca besaran <code>R_s</code>, <code>R_s + R_ct</code>, dan jumlah konstanta waktu langsung terhadap sumbu frekuensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca besaran <code>R_s</code>, <code>R_s + R_ct</code>, dan jumlah konstanta waktu langsung terhadap sumbu frekuensi.</p>
<h4>Poin bahasan</h4><p><strong>Plot Bode</strong> memplot <strong><code>log |Z|</code></strong> dan <strong>sudut fase <code>φ</code></strong> terhadap <strong><code>log f</code></strong>. Tidak seperti Nyquist, seluruh rentang frekuensi terlihat jelas sehingga daerah kapasitif, resistif, dan cacat cat mudah dideteksi.</p>
<h4>Definisi &amp; notasi</h4><p>Dataran tinggi frekuensi (<code>|Z| = R_s</code>), miring <code>−1</code> (kapasitor), dataran rendah (<code>|Z| = R_s + R_ct</code>) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>R_s</code> di dataran horizontal paling kanan (<code>f</code> tinggi). 2. Baca <code>R_s + R_ct</code> di dataran horizontal paling kiri (<code>f</code> rendah). 3. Hitung jumlah <strong>puncak sudut fase</strong> untuk mengetahui jumlah lapisan/proses.</p>
<h4>Contoh &amp; latihan</h4><p>Jika plot Bode menampilkan <strong>satu puncak fase</strong> di <code>f = 15 Hz</code> (<code>φ = −72°</code>), sistem dimodelkan satu rangkaian Randles. Jika muncul <strong>dua puncak fase</strong> (misal <code>10 kHz</code> dan <code>1 Hz</code>), artinya ada <strong>lapisan cat/oksida terpisah</strong> di atas reaksi korosi logam! Latihan: mengapa plot Bode selalu harus disajikan berdampingan dengan Nyquist? Jawaban: karena plot Bode memperlihatkan jelas frekuensi rendah dan puncak ganda yang kadang tersembunyi di Nyquist.</p>
<h4>Batas Cakupan</h4><p>Standar pelaporan makalah ilmiah dan laporan uji korosi.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembacaan Nyquist Bab 9/A.</p>
<h4>Kesalahan umum</h4><p>Hanya menyertakan plot Nyquist sehingga pembaca tidak tahu di frekuensi berapa lingkaran berhenti.</p>
</details>
<details>
<summary><h3>C. Validasi Kualitas Data dengan Uji <em>Kramers–Kronig</em> (<code>KK</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memeriksa apakah data EIS yang diukur bebas dari <em>drift</em> waktu, non-linieritas, atau gangguan eksternal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa apakah data EIS yang diukur bebas dari <em>drift</em> waktu, non-linieritas, atau gangguan eksternal.</p>
<h4>Poin bahasan</h4><p>Agar dapat di-<em>fit</em> dengan rangkaian listrik ekuivalen, data EIS wajib memenuhi syarat <strong>linier, kausal, dan stabil</strong> — diverifikasi menggunakan transformasi <strong>Kramers–Kronig</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Residual <code>KK</code> ideal: <code>&lt; 1–2%</code> di seluruh spektrum frekuensi (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan fitur <em>KK transform</em> di perangkat lunak EIS. 2. Periksa plot residual terhadap frekuensi. 3. Buang atau ulangi pengukuran frekuensi sangat rendah bila residual melonjak <code>&gt; 5%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika residual <em>KK</em> melonjak hingga <code>8%</code> di bawah <code>0,05 Hz</code>, biasanya sampel mengalami <strong>korosi cepat atau perubahan OCP</strong> selama pengukuran <code>10 menit</code> di frekuensi rendah! Latihan: solusi apa yang bisa dilakukan? Jawaban: tunggu OCP lebih stabil atau batasi frekuensi terendah di <code>0,05–0,1 Hz</code>.</p>
<h4>Batas Cakupan</h4><p>Pencegahan <em>overfitting</em> data berkualitas buruk.</p>
<h4>Keterkaitan</h4><p>Menjamin integritas hasil <em>fitting</em> Bab 9/D.</p>
<h4>Kesalahan umum</h4><p>Memaksa fitting rangkaian 7 komponen pada data yang gagal uji <em>Kramers–Kronig</em>.</p>
</details>
<details>
<summary><h3>D. Prinsip Memilih Rangkaian Ekuivalen yang Jujur (<em>Parsimony</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghindari perangkap menambahkan terlalu banyak resistor–kapasitor semata-mata agar kurva cocok secara matematis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari perangkap menambahkan terlalu banyak resistor–kapasitor semata-mata agar kurva cocok secara matematis.</p>
<h4>Poin bahasan</h4><p>Setiap elemen listrik yang ditambahkan pada model EIS <strong>wajib memiliki padanan fisik nyata</strong> (larutan, cat, pori, film pasif, <em>double layer</em>, difusi). Pilih model <strong>paling sederhana</strong> dengan galat <code>χ²</code> wajar.</p>
<h4>Definisi &amp; notasi</h4><p>Indikator kecocokan baik: nilai galat relatif tiap elemen <code>&lt; 10–15%</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai dari rangkaian Randles sederhana (<code>R_s(Q R_ct)</code>). 2. Tambahkan konstanta waktu kedua <em>hanya</em> jika plot Bode menunjukkan 2 puncak fase jelas. 3. Periksa ketidakpastian tiap parameter hasil <em>fit</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Menambahkan <code>4</code> pasang <code>RC</code> berhasil menurunkan galat kurva menjadi <code>0,1%</code>, tetapi ketidakpastian parameter <code>R_4</code> membengkak ke <code>±450%</code> — artinya model <em><strong>overfitted</strong></em> dan tak bermakna fisik! Latihan: kapan <code>R_ct</code> dari EIS sama nilainya dengan <code>R_p</code> dari LPR? Jawaban: pada logam telanjang tanpa difusi atau film adsorpsi di <code>f → 0</code>.</p>
<h4>Batas Cakupan</h4><p>Keahlian penting analisis data elektrokimia modern.</p>
<h4>Keterkaitan</h4><p>Menautkan kembali EIS ke konversi Faraday <code>mm/tahun</code>.</p>
<h4>Kesalahan umum</h4><p>Memakai rangkaian rumit demi angka <code>χ²</code> kecil padahal tidak tahu arti fisik elemennya.</p>
</details>
<details>
<summary><h3>E. Konversi <code>R_ct</code> EIS Menjadi Laju Korosi <code>mm/tahun</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengubah nilai <code>R_ct</code> (hasil <em>fitting</em> EIS) ke <code>i_corr</code> dan <code>mm/tahun</code> memakai rumus Stern–Geary dan Faraday.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah nilai <code>R_ct</code> (hasil <em>fitting</em> EIS) ke <code>i_corr</code> dan <code>mm/tahun</code> memakai rumus Stern–Geary dan Faraday.</p>
<h4>Poin bahasan</h4><p>Setelah nilai <code>R_ct</code> (dalam <code>Ω·cm²</code>) diperoleh dan terpisah dari <code>R_s</code>, konversi ke laju korosi mengikuti jalur identik LPR: <strong><code>i_corr = B / R_ct</code></strong>, lalu dikalikan faktor Faraday.</p>
<h4>Definisi &amp; notasi</h4><p><code>CR (mm/tahun) = 0,00327 × (B / R_ct) × (EW / ρ)</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <code>R_ct</code> sudah dinormalisasi terhadap luas sampel (<code>Ω·cm²</code>). 2. Masukkan <code>B</code> dalam <code>mV</code> untuk memperoleh <code>i_corr</code> dalam <code>μA/cm²</code> (atau konversi <code>mA→μA</code>). 3. Hitung <code>CR</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sampel baja karbon (<code>EW = 27,92</code>, <code>ρ = 7,86 g/cm³</code>, <code>B = 26 mV</code>) memiliki <code>R_ct = 2600 Ω·cm²</code>: <strong><code>i_corr = 26 / 2600 = 0,010 mA/cm² = 10 μA/cm²</code></strong>, sehingga <strong><code>CR = 0,116 mm/tahun</code></strong>! Latihan: bagaimana <code>CR</code> berubah jika inhibitor menaikkan <code>R_ct</code> ke <code>26.000 Ω·cm²</code>? Jawaban: turun <code>10×</code> menjadi <strong><code>0,0116 mm/tahun</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Hanya valid untuk logam telanjang atau area logam aktif yang diketahui luasnya.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian metode elektrokimia Bab 6–9.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan luas permukaan <code>A</code> (<code>cm²</code>) pada <code>R_ct</code> (<code>Ω</code>) sebelum menghitung <code>i_corr</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Faktor Lingkungan: Suhu, pH, Klorida, dan Kecepatan Alir</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi bagaimana empat variabel operasi utama menggeser laju korosi terukur dari nilai referensi laboratorium.</p>
<details>
<summary><h3>A. Model Empiris Pengaruh Suhu (Sistem Tertutup vs Terbuka)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung faktor pengali laju korosi akibat perubahan suhu operasi dengan membedakan sistem terbuka dan tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor pengali laju korosi akibat perubahan suhu operasi dengan membedakan sistem terbuka dan tertutup.</p>
<h4>Poin bahasan</h4><p>Dalam <strong>sistem asam atau tertutup</strong>, kenaikan suhu mempercepat laju korosi secara eksponensial (<strong>Arrhenius</strong>). Dalam <strong>air berudara terbuka</strong>, korosi memuncak di <strong><code>~80 °C</code></strong> lalu turun akibat lepasnya oksigen.</p>
<h4>Definisi &amp; notasi</h4><p><code>CR(T) = CR_0 · exp[−(E_a / R)(1/T − 1/T_0)]</code> (kendali aktivasi tertutup) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi tipe sistem (tertutup vs terbuka). 2. Pada sistem tertutup, gunakan <code>E_a</code> dari uji <code>2</code> suhu berbeda. 3. Pada air terbuka <code>&gt; 80 °C</code>, gunakan data eksperimen langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pipa asam tertutup (<code>E_a = 45 kJ/mol</code>), <code>CR</code> di <code>25 °C</code> adalah <code>0,20 mm/tahun</code>. Ketika suhu naik ke <code>55 °C</code>, <code>CR</code> melonjak <strong><code>5,0×</code> lipat menjadi <code>1,0 mm/tahun</code></strong>! Latihan: berapa faktor pengali jika <code>T</code> turun ke <code>15 °C</code>? Jawaban: sekitar <code>0,54×</code> (<code>0,11 mm/tahun</code>).</p>
<h4>Batas Cakupan</h4><p>Dasar termodinamika-kinetika suhu dibahas pada Buku 14.</p>
<h4>Keterkaitan</h4><p>Koreksi wajib saat memindahkan data lab <code>25 °C</code> ke pabrik <code>60 °C</code>.</p>
<h4>Kesalahan umum</h4><p>Menerapkan laju korosi <code>25 °C</code> mentah-mentah ke pipa panas <code>70 °C</code>.</p>
</details>
<details>
<summary><h3>B. Koreksi Laju Korosi terhadap <code>pH</code> dan Keasaman Karbonat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memprediksi lonjakan laju korosi baja saat <code>pH</code> air turun di bawah <code>4</code> atau mengandung gas <code>CO_2</code> terlarut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi lonjakan laju korosi baja saat <code>pH</code> air turun di bawah <code>4</code> atau mengandung gas <code>CO_2</code> terlarut.</p>
<h4>Poin bahasan</h4><p>Pada <code>pH 5–9</code> air netral, <code>CR</code> baja relatif datar. Saat <code>pH</code> jatuh di bawah <strong><code>4,5</code></strong>, reaksi evolusi hidrogen mengambil alih dan menaikkan <strong><code>CR</code></strong> secara tajam per penurunan satu unit <code>pH</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan koreksi asam kuat: <code>pH</code> turun <code>1</code> unit (<code>[H^+] × 10</code>) menaikkan <code>CR</code> drastis (<code>~3–10×</code>) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur <code>pH</code> aktual pada suhu operasi (bukan <code>pH</code> sampel dingin). 2. Cek apakah asam berasal dari <code>CO_2</code> (asam lemah terbuffer) atau <code>HCl/H_2SO_4</code> (asam kuat).</p>
<h4>Contoh &amp; latihan</h4><p>Pada pipa air produksi migas ber-<code>CO_2</code> (<em>sweet corrosion</em>), menaikkan <code>pH</code> dari <code>4,5</code> ke <code>5,8</code> melalui stabilisasi bikarbonat dapat memangkas <code>CR</code> dari <strong><code>2,5 mm/tahun</code> menjadi <code>&lt; 0,5 mm/tahun</code></strong>! Latihan: mengapa <code>pH</code> sampel yang diukur terbuka di laboratorium sering berbeda dari <code>pH</code> dalam pipa bertekanan? Jawaban: karena <code>CO_2</code> keluar ke udara saat sampel diambil.</p>
<h4>Batas Cakupan</h4><p>Model prediksi penuh de Waard–Milliams untuk <code>CO_2</code> dibahas di literatur migas.</p>
<h4>Keterkaitan</h4><p>Variabel utama model prediksi risiko Bab 13.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan <code>pH</code> permukaan terhadap <code>pH</code> fluida curah.</p>
</details>
<details>
<summary><h3>C. Korelasi Kadar Klorida (<code>Cl^-</code>) terhadap Risiko Penetrasi Lokal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan ambang konsentrasi klorida dan suhu (<em>Critical Pitting Temperature</em>, CPT) bagi paduan tahan korosi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan ambang konsentrasi klorida dan suhu (<em>Critical Pitting Temperature</em>, CPT) bagi paduan tahan korosi.</p>
<h4>Poin bahasan</h4><p>Kenaikan kadar <strong><code>Cl^-</code></strong> jarang menaikkan korosi seragam baja tahan karat secara nyata, namun menurunkan <strong><code>E_pit</code></strong> dan suhu kritis <em>pitting</em> (<strong>CPT</strong>) hingga terjadi kebocoran lubang mendadak!</p>
<h4>Definisi &amp; notasi</h4><p>Batas praktis <code>SS 304</code>: <code>&lt; 200 ppm Cl^-</code> (<code>25 °C</code>); <code>SS 316</code>: <code>&lt; 1000 ppm Cl^-</code> (<code>25 °C</code>) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur <code>Cl^-</code> maksimum (termasuk risiko evaporasi/konsentrasi di permukaan panas). 2. Bandingkan suhu operasi terhadap CPT paduan.</p>
<h4>Contoh &amp; latihan</h4><p><code>SS 316L</code> memiliki <strong>CPT sekitar <code>15–25 °C</code></strong> di air laut pekat, sedangkan <em>Super Duplex 2507</em> memiliki <strong>CPT <code>&gt; 75 °C</code></strong>. Latihan: mengapa evaporasi air pendingin pada sisi panas tabung <code>SS 304</code> sangat berbahaya? Jawaban: air <code>50 ppm Cl^-</code> dapat memekat menjadi <code>&gt; 5000 ppm Cl^-</code> tepat di bawah kerak panas!</p>
<h4>Batas Cakupan</h4><p>Standar uji CPT merujuk <code>ASTM G48</code> (ferric chloride).</p>
<h4>Keterkaitan</h4><p>Melengkapi evaluasi <em>chloride</em> untuk Buku 16.</p>
<h4>Kesalahan umum</h4><p>Mengira <code>CR</code> rata-rata <code>0,01 mm/tahun</code> pada <code>SS 304</code> di larutan <code>1000 ppm Cl^-</code> berarti bebas bocor.</p>
</details>
<details>
<summary><h3>D. Pengaruh Kecepatan Alir (<code>v</code>) dan <em>Wall Shear Stress</em> (<code>τ_w</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung hubungan pangkat <code>CR ∝ v^n</code> pada aliran fluida cepat serta batas kritis kecepatan erosi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung hubungan pangkat <code>CR ∝ v^n</code> pada aliran fluida cepat serta batas kritis kecepatan erosi.</p>
<h4>Poin bahasan</h4><p>Ketika korosi dikendalikan difusi massa oksigen atau pengupasan lapisan pelindung, laju korosi naik mengikuti hukum pangkat kecepatan <strong><code>CR = k · v^n</code></strong> (<code>n ≈ 0,5–0,8</code> untuk turbulen).</p>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser dinding: <code>τ_w = f · ρ v^2 / 8</code> (batas <em>Cu-Ni</em>: <code>v ≤ 2–3 m/s</code>) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan rata-rata <code>v = Q / A</code> di dalam pipa (periksa juga siku/reduser di mana kecepatan lokal naik!). 2. Cek apakah <code>v</code> melewati <em>erosional velocity</em> standar (<code>API RP 14E</code> untuk migas).</p>
<h4>Contoh &amp; latihan</h4><p>Pada pipa baja dalam air laut beroksigen (<code>n = 0,7</code>), menaikkan kecepatan dari <strong><code>0,5 m/s</code> ke <code>2,0 m/s</code></strong> (<code>4×</code> lipat) menaikkan laju korosi <strong><code>4^0,7 = 2,64×</code> lipat</strong>! Latihan: di bagian pipa mana korosi aliran paling parah terjadi? Jawaban: di <strong>siku</strong> (<em>elbow</em>), <strong>tee</strong>, dan <strong>hilir katup</strong> yang turbulensinya tinggi.</p>
<h4>Batas Cakupan</h4><p>Uji laboratorium aliran memakai <em>Rotating Cylinder Electrode</em> (RCE) atau <em>flow loop</em>.</p>
<h4>Keterkaitan</h4><p>Menghubungkan desain hidrolika pipa ke umur aset.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek kecepatan rata-rata pipa lurus tanpa memantau turbulensi lokal siku.</p>
</details>
<details>
<summary><h3>E. Merancang Matriks Uji Sensitivitas Multi-Faktor</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengatur percobaan laboratorium agar pengaruh <code>T</code>, <code>pH</code>, <code>Cl^-</code>, dan <code>v</code> terpetakan efisien tanpa puluhan uji acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur percobaan laboratorium agar pengaruh <code>T</code>, <code>pH</code>, <code>Cl^-</code>, dan <code>v</code> terpetakan efisien tanpa puluhan uji acak.</p>
<h4>Poin bahasan</h4><p>Daripada mengubah seluruh variabel sekaligus, gunakan desain eksperimen <strong>matriks <code>2^k</code> (faktorial)</strong> untuk langsung mengukur efek utama dan interaksi antar-faktor lingkungan.</p>
<h4>Definisi &amp; notasi</h4><p>Faktorial <code>2^3</code> (misal <code>T × pH × Cl^-</code>): hanya <code>8</code> kombinasi kondisi uji (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan level rendah (<code>-</code>) dan tinggi (<code>+</code>) yang mencakup seluruh rentang operasi pabrik. 2. Jalankan <code>8</code> kondisi dengan replikat. 3. Hitung efek interaksi terbesar.</p>
<h4>Contoh &amp; latihan</h4><p>Menguji <code>T</code> (<code>30</code> vs <code>60 °C</code>), <code>pH</code> (<code>4</code> vs <code>7</code>), dan <code>Cl^-</code> (<code>100</code> vs <code>5000 ppm</code>) dengan matriks <code>2^3</code> langsung membuktikan bahwa <strong>kombinasi <code>60 °C + 5000 ppm Cl^-</code></strong> melampaui efek penjumlahan masing-masing faktor (<em>sinergi</em>). Latihan: berapa banyak uji yang dibutuhkan jika menambahkan 1 faktor lagi (kecepatan <code>v</code>)? Jawaban: <code>2^4 = 16</code> kondisi.</p>
<h4>Batas Cakupan</h4><p>Pengantar efisiensi pengujian laboratorium industri.</p>
<h4>Keterkaitan</h4><p>Menjembatani bab eksperimen ke pemodelan ekstrapolasi Bab 11.</p>
<h4>Kesalahan umum</h4><p>Mengubah <code>T</code> dan <code>pH</code> bersamaan dalam satu uji sehingga tidak tahu mana penyebab lonjakan <code>CR</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Ekstrapolasi Data Waktu Panjang dan Pitting Factor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara memprediksi penipisan selama <code>10–30 tahun</code> dari data uji <code>1–5 tahun</code> tanpa terjebak asumsi linier naif.</p>
<details>
<summary><h3>A. Model Hukum Pangkat (<em>Power Law</em>) untuk Korosi Atmosfer dan Tanah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memprediksi kehilangan ketebalan total <code>C(t)</code> pada tahun ke-<code>t</code> menggunakan parameter <code>A</code> dan eksponen <strong><code>n</code></strong>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi kehilangan ketebalan total <code>C(t)</code> pada tahun ke-<code>t</code> menggunakan parameter <code>A</code> dan eksponen <strong><code>n</code></strong>.</p>
<h4>Poin bahasan</h4><p>Sebagian besar logam di atmosfer atau tanah melambat seiring waktu karena lapisan karat menghalangi difusi oksigen. Ketebalan hilang mengikuti <strong>hukum pangkat <code>C(t) = A · t^n</code></strong> (<code>n &lt; 1</code> melambat; <code>n = 1</code> linier).</p>
<h4>Definisi &amp; notasi</h4><p><code>C(t) = A · t^n</code> ⇒ <code>log C = log A + n log t</code> (<code>A</code> kehilangan tahun ke-1) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil data minimal <code>3</code> titik waktu (misal <code>1, 2, 5 tahun</code>). 2. Plot <code>log C</code> vs <code>log t</code> untuk memperoleh garis lurus. 3. Baca <code>A</code> (intersep <code>t = 1</code>) dan <code>n</code> (kemiringan).</p>
<h4>Contoh &amp; latihan</h4><p>Baja karbon di atmosfer kota memiliki <code>A = 40 μm</code> (tahun ke-1) dan <code>n = 0,65</code>. Prediksi <code>20 tahun</code>: <strong><code>C(20) = 40 × 20^0,65 = 280 μm</code> (<code>0,28 mm</code>)</strong>, jauh lebih rendah dari prediksi linier naif <code>40 × 20 = 800 μm</code>! Latihan: logam apa yang terkenal punya <code>n</code> sangat kecil (<code>0,4–0,5</code>) di udara? Jawaban: <strong>baja pelapukan</strong> (<em>weathering steel</em> / Corten).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada korosi atmosfer/tanah di mana karat melekat stabil.</p>
<h4>Keterkaitan</h4><p>Alat utama prediksi umur panjang jembatan dan menara transmisi.</p>
<h4>Kesalahan umum</h4><p>Mengalikan laju korosi tahun pertama dengan <code>30</code> tahun secara linier.</p>
</details>
<details>
<summary><h3>B. Regresi Log–Log dan Cek Batas Validitas Ekstrapolasi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan seberapa jauh data waktu pendek boleh diekstrapolasi dengan aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan seberapa jauh data waktu pendek boleh diekstrapolasi dengan aman.</p>
<h4>Poin bahasan</h4><p>Kaidah konservatif statistik menyatakan bahwa ekstrapolasi sebaiknya tidak melampaui <strong><code>3–5×</code></strong> durasi data terlama yang dimiliki! Misalnya data <code>2 tahun</code> cukup aman memprediksi hingga <code>6–10 tahun</code>, tetapi berisiko untuk <code>50 tahun</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Batas aman ekstrapolasi praktis: <code>t_pred ≤ 4 · t_maks_uji</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek rentang waktu data lapangan yang tersedia. 2. Hitung ketidakpastian eksponen <code>n</code>. 3. Tandai setiap prediksi jangka panjang di luar <code>5× t_maks</code> sebagai <em>estimasi kasar yang wajib diverifikasi inspeksi</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika kesalahan kecil mengubah <code>n</code> dari <code>0,60</code> ke <code>0,75</code>, prediksi <code>30 tahun</code> (<code>A = 50 μm</code>) berubah dari <strong><code>385 μm</code> menjadi <code>641 μm</code></strong> (<strong>selisih <code>66%</code>!</strong>). Latihan: bagaimana cara terbaik mengecilkan galat <code>n</code>? Jawaban: menambah durasi paparan uji lapangan (<code>t_maks</code> lebih besar).</p>
<h4>Batas Cakupan</h4><p>Peringatan statistik kunci untuk insinyur aset.</p>
<h4>Keterkaitan</h4><p>Mencegah rasa aman palsu dari angka model regresi.</p>
<h4>Kesalahan umum</h4><p>Mengekstrapolasi uji laboratorium <code>30 hari</code> (<code>0,08 tahun</code>) langsung untuk memprediksi umur <code>50 tahun</code> (<code>625×</code> lipat!).</p>
</details>
<details>
<summary><h3>C. Faktor Penetrasi Sumuran (<em>Pitting Factor</em>, <code>PF</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur tingkat bahaya korosi lokal dibandingkan korosi seragam menggunakan rasio kedalaman maksimum terhadap rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur tingkat bahaya korosi lokal dibandingkan korosi seragam menggunakan rasio kedalaman maksimum terhadap rata-rata.</p>
<h4>Poin bahasan</h4><p>Korosi sumuran dapat melubangi pipa meski kehilangan berat total <code>&lt; 1%</code>! <strong><code>ASTM G46</code></strong> mendefinisikan <em>pitting factor</em> <strong><code>PF = p_max / p_avg</code></strong> (<code>p_max</code> kedalaman sumuran terdalam, <code>p_avg</code> penetrasi rata-rata dari berat).</p>
<h4>Definisi &amp; notasi</h4><p><code>PF = p_max / p_avg</code> (<code>PF = 1</code> seragam sempurna; <code>PF &gt; 5</code> korosi lokal berbahaya!) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>p_avg</code> dari kehilangan massa kupon. 2. Ukur kedalaman sumuran terdalam <code>p_max</code> menggunakan <em>pit depth gauge</em> atau mikroskop fokus. 3. Hitung rasio <code>PF</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa kehilangan berat setara <strong><code>p_avg = 0,10 mm</code></strong>, namun satu sumuran terdalam menembus <strong><code>p_max = 1,20 mm</code></strong>: maka <strong><code>PF = 1,20 / 0,10 = 12</code></strong>! Artinya laju penembusan kebocoran aktual <code>12×</code> lebih cepat daripada prediksi kupon berat. Latihan: berapa <code>PF</code> korosi seragam ideal? Jawaban: <strong><code>PF = 1,0</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Identifikasi mekanisme sumuran dibahas terperinci di Buku 16.</p>
<h4>Keterkaitan</h4><p>Jembatan penting dari laju seragam ke prediksi kebocoran pipa.</p>
<h4>Kesalahan umum</h4><p>Mengira pipa baja aman hanya karena kehilangan massa kupon rendah tanpa memeriksa kedalaman lubang.</p>
</details>
<details>
<summary><h3>D. Prediksi Kedalaman Sumuran Maksimum dengan Distribusi <em>Gumbel</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan secara konseptual mengapa sumuran terdalam di pipa panjang selalu lebih dalam daripada di kupon uji kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara konseptual mengapa sumuran terdalam di pipa panjang selalu lebih dalam daripada di kupon uji kecil.</p>
<h4>Poin bahasan</h4><p>Pada area luas (misal <code>1 km</code> pipa), peluang ditemukannya cacat ekstrem jauh lebih besar daripada pada kupon <code>20 cm²</code>. <strong>Statistik nilai ekstrem (Gumbel)</strong> memprediksi <strong><code>p_max</code></strong> seiring bertambahnya luas permukaan!</p>
<h4>Definisi &amp; notasi</h4><p><code>p_max(A) = μ + β ln(A / A_ref)</code> (pertumbuhan logaritmik terhadap luas) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bagi permukaan kupon/pipa menjadi <code>N</code> blok sama besar. 2. Catat hanya <strong>1 sumuran terdalam</strong> di tiap blok. 3. Pasangkan ke distribusi nilai ekstrem Gumbel untuk ekstrapolasi ke luas aset penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>10</code> blok sampel kecil memiliki <code>μ = 0,8 mm</code> dan <code>β = 0,25 mm</code>, maka pada aset berluas <strong><code>1000×</code> lebih besar</strong>, sumuran terdalam yang mungkin muncul mencapai <strong><code>0,8 + 0,25 ln(1000) = 2,53 mm</code></strong> (<code>3×</code> lebih dalam dari rata-rata blok!). Latihan: mengapa kupon kecil sering meremehkan kedalaman lubang pipa sebenarnya? Jawaban: karena efek ukuran sampel nilai ekstrem.</p>
<h4>Batas Cakupan</h4><p>Konsep statistik nilai ekstrem pengantar untuk <em>integrity engineering</em>.</p>
<h4>Keterkaitan</h4><p>Dasar penentuan lokasi inspeksi kritis Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menganggap sumuran terdalam di sampel <code>5 cm²</code> mewakili seluruh dinding tangki <code>500 m²</code>.</p>
</details>
<details>
<summary><h3>E. Pertumbuhan Kedalaman Sumuran terhadap Waktu (<code>p = k t^0,33</code>–<code>t^0,5</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memodelkan laju penembusan sumuran yang melambat secara parabolik/kubik pada dinding pipa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan laju penembusan sumuran yang melambat secara parabolik/kubik pada dinding pipa.</p>
<h4>Poin bahasan</h4><p>Seperti korosi seragam, pertumbuhan kedalaman sumuran di lingkungan berair sering mengikuti <strong><code>p = k · t^m</code></strong> dengan <strong><code>m ≈ 0,33</code> hingga <code>0,50</code></strong> (eksponen <code>1/3</code> klasik Godard untuk aluminium di air!).</p>
<h4>Definisi &amp; notasi</h4><p><code>p(t) = k · t^0,33</code> (aturan kubik klasik <em>pitting</em> aluminium) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan inspeksi berulang pada waktu <code>t_1</code> dan <code>t_2</code>. 2. Tentukan eksponen <code>m</code> aktual (konservatif bila memakai <code>m = 0,5</code> atau linier <code>m = 1</code> jika data belum ada).</p>
<h4>Contoh &amp; latihan</h4><p>Bila sumuran pada pelat aluminium mencapai kedalaman <strong><code>1,0 mm</code> dalam <code>1 tahun</code></strong>, maka menurut hukum <strong><code>t^0,33</code></strong>, untuk mencapai kedalaman <strong><code>2,0 mm</code></strong> dibutuhkan waktu <strong><code>2^3 = 8 tahun</code></strong> (bukan <code>2 tahun</code>!)! Latihan: mengapa model <code>t^0,33</code> melambat begitu drastis? Jawaban: karena produk korosi menyumbat mulut sumuran dan menghambat difusi.</p>
<h4>Batas Cakupan</h4><p>Gunakan hati-hati pada pipa migas yang alirannya menyapu mulut sumuran (<code>m → 1</code>).</p>
<h4>Keterkaitan</h4><p>Melengkapi hukum pangkat Bab 11/A khusus korosi lokal.</p>
<h4>Kesalahan umum</h4><p>Menggunakan eksponen <code>0,33</code> untuk pipa berkecepatan tinggi yang berisiko mengalami <code>m ≈ 1</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Statistik, Ketidakpastian, dan Keandalan Data Korosi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan setiap angka laju korosi dan prediksi umur dilengkapi batas kepercayaan dan propagasi galat.</p>
<details>
<summary><h3>A. Propagasi Ketidakpastian pada Laju Korosi Kehilangan Berat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung toleransi relatif (<code>u_CR / CR</code>) dari ketidakpastian timbangan <code>ΔW</code>, luas <code>A</code>, dan waktu <code>t</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung toleransi relatif (<code>u_CR / CR</code>) dari ketidakpastian timbangan <code>ΔW</code>, luas <code>A</code>, dan waktu <code>t</code>.</p>
<h4>Poin bahasan</h4><p>Karena <strong><code>CR = K W / (D A t)</code></strong>, ketidakpastian relatif gabungan dihitung memakai metode <em>root-sum-square</em> (RSS) dari setiap variabel pengukuran.</p>
<h4>Definisi &amp; notasi</h4><p><code>u_CR / CR = √[(u_W/W)^2 + (u_A/A)^2 + (u_t/t)^2 + (u_D/D)^2]</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi galat relatif masing-masing parameter (<code>u_W/W</code> sering mendominasi bila <code>W</code> kecil!). 2. Gabungkan secara RSS. 3. Laporkan <code>CR ± u_CR</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>u_W/W = 4%</code>, <code>u_A/A = 1%</code>, <code>u_t/t = 0,5%</code>, dan <code>u_D/D = 0,5%</code>: <strong><code>u_CR / CR = √(16 + 1 + 0,25 + 0,25) = 4,18%</code></strong>. Latihan: cara paling cepat menekan ketidakpastian <code>CR</code>? Jawaban: memperpanjang waktu uji sehingga <strong><code>W</code> lebih besar</strong> dan <code>u_W/W</code> menyusut!</p>
<h4>Batas Cakupan</h4><p>Analisis ketidakpastian dasar pengukuran laboratorium.</p>
<h4>Keterkaitan</h4><p>Meningkatkan mutu pelaporan uji Bab 2 dan Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menyajikan angka <code>CR = 0,12483 mm/tahun</code> (lima desimal) dari timbangan dengan galat <code>±5%</code>.</p>
</details>
<details>
<summary><h3>B. Rata-Rata, Median, dan <em>Percentile</em> ke-95 dalam Data Inspeksi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih metrik ringkasan yang aman ketika data ketebalan dinding miring (<em>skewed</em>) akibat korosi lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih metrik ringkasan yang aman ketika data ketebalan dinding miring (<em>skewed</em>) akibat korosi lokal.</p>
<h4>Poin bahasan</h4><p>Jika <code>95%</code> pipa masih tebal <code>10 mm</code> namun <code>5%</code> titik sudah menipis ke <code>5 mm</code>, nilai rata-rata terlihat aman (<code>9,75 mm</code>) padahal pipa hampir bocor! Gunakan <strong>persentil atas <code>P90</code> atau <code>P95</code></strong> untuk laju korosi konservatif.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk desain sisa umur konservatif: gunakan <code>CR_desain = P95(CR)</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat histogram sebaran <code>CR</code> dari seluruh titik TML/inspeksi. 2. Bandingkan rata-rata vs median vs <code>P95</code>. 3. Bila distribusi miring ke kanan, gunakan <code>P95</code> untuk perhitungan sisa umur.</p>
<h4>Contoh &amp; latihan</h4><p>Dari <code>20</code> titik inspeksi, <code>18</code> titik menunjukkan <code>0,10 mm/tahun</code>, tetapi <code>2</code> titik menunjukkan <strong><code>0,40</code> dan <code>0,50 mm/tahun</code></strong>: rata-rata hanya <code>0,135 mm/tahun</code>, sedangkan <strong><code>P95</code> sebesar <code>0,40 mm/tahun</code></strong>! Latihan: mengapa memakai nilai rata-rata saja berbahaya pada penentuan jadwal inspeksi berikutnya? Jawaban: mengabaikan titik terkorosi terparah yang akan bocor pertama kali.</p>
<h4>Batas Cakupan</h4><p>Standar analisis data <em>in-line inspection</em> (ILI) pipa.</p>
<h4>Keterkaitan</h4><p>Landasan kuantitatif perhitungan risiko Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menghitung sisa umur satu jalur pipa <code>50 km</code> hanya dari nilai <em>mean</em> ketebalan.</p>
</details>
<details>
<summary><h3>C. Distribusi Log-Normal dan Weibull untuk Data Umur Kegagalan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memodelkan probabilitas kebocoran pipa seiring waktu menggunakan distribusi umur keandalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan probabilitas kebocoran pipa seiring waktu menggunakan distribusi umur keandalan.</p>
<h4>Poin bahasan</h4><p>Data laju korosi lapangan hampir selalu mengikuti distribusi <strong>Log-Normal</strong> (selalu positif, berekor kanan), sedangkan umur hingga kebocoran pertama sering dimodelkan dengan <strong>distribusi Weibull</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi kegagalan Weibull: <code>F(t) = 1 − exp[−(t / η)^β]</code> (<code>β &gt; 1</code> laju gagal meningkat/aus) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot data umur komponen yang sudah gagal pada kertas Weibull. 2. Baca parameter bentuk <strong><code>β</code></strong> (<code>β &gt; 1</code> berarti korosi/keausan progresif). 3. Baca umur karakteristik <code>η</code> (<code>63,2%</code> gagal).</p>
<h4>Contoh &amp; latihan</h4><p>Pada populasi pipa dengan <code>β = 3</code> dan <code>η = 20 tahun</code>, probabilitas kebocoran di tahun ke-<strong><code>10</code></strong> adalah <strong><code>F(10) = 1 − exp(−0,5^3) = 11,8%</code></strong>. Latihan: apa makna fisik bila <code>β &lt; 1</code>? Jawaban: kegagalan dini (<em>infant mortality</em>), biasanya akibat cacat las atau salah material awal!</p>
<h4>Batas Cakupan</h4><p>Pengenalan keandalan statistik untuk perawatan aset.</p>
<h4>Keterkaitan</h4><p>Digunakan untuk menghitung <em>Probability of Failure</em> (PoF) di Bab 13.</p>
<h4>Kesalahan umum</h4><p>Memakai distribusi Normal simetris yang secara matematis memungkinkan angka laju korosi negatif.</p>
</details>
<details>
<summary><h3>D. Interval Kepercayaan (<code>95% CI</code>) pada Data Replikat Kecil</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung rentang ketidakpastian rata-rata menggunakan distribusi <em>Student-t</em> ketika sampel <code>n = 3–5</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rentang ketidakpastian rata-rata menggunakan distribusi <em>Student-t</em> ketika sampel <code>n = 3–5</code>.</p>
<h4>Poin bahasan</h4><p>Pada pengujian laboratorium dengan sedikit sampel (<code>n = 3</code>), gunakan faktor <strong><code>t_(0,975; n−1)</code></strong> (<code>t = 4,303</code> untuk <code>n = 3</code>!) — bukan <code>z = 1,96</code> — agar batas kepercayaan <strong><code>95%</code></strong> tidak terlalu optimistis.</p>
<h4>Definisi &amp; notasi</h4><p><code>CI_95% = x̄ ± t_(0,975; n−1) · (SD / √n)</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>x̄</code> dan <code>SD</code> dari <code>n</code> kupon. 2. Ambil nilai <code>t</code> dari tabel derajat bebas <code>df = n − 1</code>. 3. Laporkan batas atas sebagai angka terburuk konservatif.</p>
<h4>Contoh &amp; latihan</h4><p>Dari <code>3</code> kupon (<code>x̄ = 0,12 mm/thn</code>, <code>SD = 0,02 mm/thn</code>, <code>t = 4,303</code>): margin galat = <strong><code>4,303 × (0,02/√3) = ±0,050 mm/thn</code></strong>, sehingga <code>CI_95%</code> adalah <strong><code>0,07–0,17 mm/tahun</code></strong>! Latihan: mengapa margin galat mengecil cepat saat <code>n</code> dinaikkan dari <code>3</code> ke <code>5</code>? Jawaban: karena <code>t</code> turun dari <code>4,30</code> ke <code>2,78</code> sekaligus <code>√n</code> membesar.</p>
<h4>Batas Cakupan</h4><p>Perbedaan penting uji <em>lab kecil</em> vs survei <em>lapangan besar</em>.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 2/E secara statistik formal.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>z = 1,96</code> untuk <code>n = 3</code> kupon laboratorium.</p>
</details>
<details>
<summary><h3>E. Mendeteksi <em>Outlier</em> Fisik vs <em>Outlier</em> Kesalahan Uji</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan lonjakan angka korosi yang merupakan kegagalan pengukuran terhadap peringatan bahaya korosi lokal asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan lonjakan angka korosi yang merupakan kegagalan pengukuran terhadap peringatan bahaya korosi lokal asli.</p>
<h4>Poin bahasan</h4><p>Sebelum menghapus satu titik data ekstrem (<em>outlier</em>), selalu lakukan <strong>inspeksi fisik</strong> permukaan sampel atau pipa: apakah lonjakan berasal dari kebocoran tepi <em>epoxy</em> (galat uji) atau memang <strong>inisiasi pitting asli</strong>?</p>
<h4>Definisi &amp; notasi</h4><p>Aturan emas: <em>jangan pernah membuang data korosi tinggi tanpa bukti cacat eksperimen fisik</em> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek uji statistik (<em>Grubbs/IQR</em>). 2. Periksa foto mikroskopis permukaan kupon terkait. 3. Bila memang korosi asli, laporkan terpisah dan investigasi penyebabnya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>5</code> sampel baja tahan karat di larutan klorida, <code>4</code> sampel menunjukkan <code>0,01 mm/thn</code>, tetapi <code>1</code> sampel menunjukkan <code>0,18 mm/thn</code> dengan sumuran di <em>tengah</em> permukaan (bukan tepi <em>mounting</em>). Itu adalah <strong>peringatan valid bahwa kondisi sudah berada di ambang pitting</strong>! Latihan: mengapa menghapus data <code>0,18</code> sangat fatal? Jawaban: mengaburkan probabilitas kebocoran nyata di pabrik.</p>
<h4>Batas Cakupan</h4><p>Prinsip etika dan keselamatan rekayasa korosi.</p>
<h4>Keterkaitan</h4><p>Penutup pengolahan statistik sebelum masuk Bab 13 (Risk &amp; Remaining Life).</p>
<h4>Kesalahan umum</h4><p>Menghapus titik data tertinggi secara otomatis hanya agar grafik terlihat rapi.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Perhitungan Risiko (RBI), Sisa Umur, dan Corrosion Allowance</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan angka <code>CR</code> dan probabilitas kegagalan ke dalam manajemen aset dan <em>Risk-Based Inspection</em> (RBI).</p>
<details>
<summary><h3>A. Perhitungan <em>Remaining Life</em> (Sisa Umur Aset)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung tahun tersisa sebelum dinding bejana atau pipa menyentuh tebal minimum izin <strong><code>t_min</code></strong>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tahun tersisa sebelum dinding bejana atau pipa menyentuh tebal minimum izin <strong><code>t_min</code></strong>.</p>
<h4>Poin bahasan</h4><p>Sisa umur dihitung dari cadangan tebal yang tersedia (<strong><code>t_aktual − t_min</code></strong>) dibagi laju korosi konservatif (<strong><code>CR</code></strong>). Interval inspeksi berikutnya umumnya ditetapkan pada <strong>setengah dari sisa umur</strong> (<code>half-life rule</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>RL = (t_aktual − t_min) / CR</code>; <code>T_inspeksi = min(RL / 2, batas_kode)</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan <code>t_min</code> dari perhitungan tekanan desain (<code>ASME B31.3</code> / <code>VIII</code>). 2. Ambil <code>t_aktual</code> minimum dari data UT terbaru. 3. Bagi selisihnya dengan <code>CR</code> konservatif.</p>
<h4>Contoh &amp; latihan</h4><p>Bejana tekan memiliki <code>t_aktual = 14,5 mm</code>, <code>t_min = 10,5 mm</code>, dan <code>CR = 0,25 mm/tahun</code>: <strong><code>RL = (14,5 − 10,5)/0,25 = 16 tahun</code></strong>. Menurut aturan <em>half-life</em>, jadwal inspeksi internal berikutnya ditetapkan paling lambat <strong><code>8 tahun</code> lagi</strong>! Latihan: berapa <code>RL</code> jika <code>CR</code> melonjak menjadi <code>0,50 mm/tahun</code> akibat perubahan proses? Jawaban: turun separuh menjadi <strong><code>8 tahun</code></strong> (inspeksi <code>4 tahun</code>).</p>
<h4>Batas Cakupan</h4><p>Standar industri merujuk <code>API 510</code> (bejana), <code>API 570</code> (pipa), dan <code>API 653</code> (tangki).</p>
<h4>Keterkaitan</h4><p>Aplikasi finansial dan keselamatan langsung dari laju korosi.</p>
<h4>Kesalahan umum</h4><p>Membagi <code>t_aktual</code> penuh dengan <code>CR</code> tanpa mengurangkan <code>t_min</code> tekanan.</p>
</details>
<details>
<summary><h3>B. Matriks Risiko: <em>Probability of Failure</em> × <em>Consequence of Failure</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan prioritas inspeksi aset menggunakan perkalian peluang gagal dan dampak kegagalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan prioritas inspeksi aset menggunakan perkalian peluang gagal dan dampak kegagalan.</p>
<h4>Poin bahasan</h4><p>Dalam <strong>RBI</strong> (<em>API 580/581</em>), <strong>Risiko = <code>PoF × CoF</code></strong>. Pipa tipis bertekanan rendah pembawa air pendingin memiliki <code>CoF</code> kecil; pipa gas beracun <code>H_2S</code> bertekanan tinggi memiliki <code>CoF</code> katastropik meski <code>PoF</code> sama!</p>
<h4>Definisi &amp; notasi</h4><p><code>Risk = PoF(CR, t, umur) × CoF(fluida, tekanan, keselamatan, lingkungan, biaya)</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>PoF</code> (skala <code>1–5</code>) dari rasio kehilangan tebal terhadap cadangan. 2. Evaluasi <code>CoF</code> (skala <code>A–E</code>) dari toksisitas, mudah terbakar, dan biaya henti produksi. 3. Plot pada matriks <code>5 × 5</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dua pipa sama-sama memiliki <code>RL = 5 tahun</code> (<code>PoF</code> tinggi). Pipa A membawa <strong>air hujan</strong> (<code>CoF</code> rendah → risiko <em>sedang</em>), pipa B membawa <strong>gas <code>LPG</code></strong> (<code>CoF</code> ekstrem → risiko <em>kritis</em>!). Maka <strong>pipa B wajib diinspeksi dan diperbaiki lebih dulu</strong>. Latihan: apa kelemahan jadwal inspeksi berbasis kalender tetap? Jawaban: menghabiskan anggaran pada aset berisiko rendah dan kurang menjaga aset berisiko tinggi.</p>
<h4>Batas Cakupan</h4><p>Pengenalan konseptual kerangka <code>API 580/581</code>.</p>
<h4>Keterkaitan</h4><p>Menghubungkan data teknis korosi ke keputusan manajemen puncak.</p>
<h4>Kesalahan umum</h4><p>Menentukan prioritas perbaikan pipa semata-mata berdasarkan angka <code>CR</code> tertinggi.</p>
</details>
<details>
<summary><h3>C. Optimasi <em>Corrosion Allowance</em> (CA) vs Pemilihan Paduan Tahan Korosi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan biaya siklus hidup antara memakai baja karbon tebal ber-<em>CA</em> terhadap paduan <code>SS 316</code> / <em>duplex</em> tipis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan biaya siklus hidup antara memakai baja karbon tebal ber-<em>CA</em> terhadap paduan <code>SS 316</code> / <em>duplex</em> tipis.</p>
<h4>Poin bahasan</h4><p>Untuk <code>CR ≤ 0,2–0,3 mm/tahun</code>, baja karbon ditambah <em>corrosion allowance</em> <strong><code>3–6 mm</code></strong> umumnya paling murah. Bila <code>CR &gt; 0,5 mm/tahun</code>, biaya tebal baja dan risiko kebocoran mendorong transisi ke <strong>paduan tahan korosi (CRA)</strong> atau <strong>coating</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai sekarang total: <code>NPV_total = CapEx + Σ OpEx_t / (1 + r)^t</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung biaya awal (<code>CapEx</code>) baja karbon + <code>CA</code> + jadwal ganti. 2. Bandingkan dengan <code>CapEx</code> tinggi tapi <code>OpEx</code> rendah milik <code>CRA</code>. 3. Pilih opsi dengan <code>NPV</code> terendah pada umur <code>20 tahun</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>CR = 1,0 mm/tahun</code> selama <code>20 tahun</code>, baja karbon membutuhkan <code>CA = 20 mm</code> (hampir mustahil dilas murah) atau diganti <code>3×</code> selama masa pakai. Memasang <strong><code>SS 316L</code></strong> sekali jalan umumnya <strong><code>30–50%</code> lebih hemat</strong> secara total siklus hidup! Latihan: mengapa proyek berumur pendek <code>3 tahun</code> sering tetap memilih baja karbon meski <code>CR = 0,8 mm/tahun</code>? Jawaban: karena <code>CA = 3 mm</code> sudah cukup untuk <code>3 tahun</code> tanpa perlu <code>CRA</code> mahal.</p>
<h4>Batas Cakupan</h4><p>Analisis tekno-ekonomi standar proyek EPC.</p>
<h4>Keterkaitan</h4><p>Menghubungkan angka laju korosi langsung ke pemilihan material.</p>
<h4>Kesalahan umum</h4><p>Hanya membandingkan harga beli awal pipa tanpa menghitung biaya penggantian dan <em>downtime</em>.</p>
</details>
<details>
<summary><h3>D. Evaluasi <em>Short-Term</em> vs <em>Long-Term Corrosion Rate</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengetahui kapan harus memakai laju korosi jangka pendek (terbaru) dibanding jangka panjang (sejak awal pasang).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan harus memakai laju korosi jangka pendek (terbaru) dibanding jangka panjang (sejak awal pasang).</p>
<h4>Poin bahasan</h4><p><strong><code>CR_LT</code></strong> dihitung dari <code>t_awal</code> hingga inspeksi terbaru; <strong><code>CR_ST</code></strong> dihitung antara dua inspeksi terakhir saja. Lonjakan <strong><code>CR_ST &gt;&gt; CR_LT</code></strong> adalah sinyal dini bahwa kondisi proses baru saja memburuk!</p>
<h4>Definisi &amp; notasi</h4><p><code>CR_LT = (t_awal − t_n) / ΔT_total</code>; <code>CR_ST = (t_{n−1} − t_n) / ΔT_akhir</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kedua angka setiap selesai inspeksi berkala. 2. Gunakan <code>max(CR_ST, CR_LT)</code> untuk menghitung sisa umur konservatif bila ada tren kenaikan. 3. Investigasi perubahan proses bila <code>CR_ST &gt; 1,5 × CR_LT</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa <code>10 mm</code> baru diuji pada tahun ke-5 (<code>9,0 mm</code>) dan tahun ke-7 (<code>7,8 mm</code>): <strong><code>CR_LT = 2,2/7 = 0,31 mm/tahun</code></strong>, sedangkan <strong><code>CR_ST = 1,2/2 = 0,60 mm/tahun</code></strong> (<strong>hampir <code>2×</code> lebih cepat!</strong>). Latihan: angka mana yang wajib dipakai memprediksi sisa umur? Jawaban: <strong><code>CR_ST = 0,60 mm/tahun</code></strong> agar tidak terlambat mengantisipasi kebocoran.</p>
<h4>Batas Cakupan</h4><p>Praktik standar <code>API 570</code> pada perpipaan pabrik aktif.</p>
<h4>Keterkaitan</h4><p>Mendeteksi percepatan korosi akibat perubahan kualitas bahan baku.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan lonjakan korosi baru dengan hanya merata-ratakannya sejak tahun pemasangan.</p>
</details>
<details>
<summary><h3>E. Membuat Kurva Pelaporan <em>Integrity Operating Window</em> (IOW)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menetapkan batas operasi aman (<code>T</code>, <code>pH</code>, <code>Cl^-</code>, <code>v</code>) di ruang kendali agar laju korosi tidak meledak di luar kendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas operasi aman (<code>T</code>, <code>pH</code>, <code>Cl^-</code>, <code>v</code>) di ruang kendali agar laju korosi tidak meledak di luar kendali.</p>
<h4>Poin bahasan</h4><p><strong>Integrity Operating Window (IOW)</strong> menerjemahkan temuan laju korosi menjadi batas alarm jelas bagi operator pabrik (misal <code>pH ≥ 5,5</code>, <code>DO &lt; 20 ppb</code>, <code>v ≤ 2,5 m/s</code>) agar kerusakan dapat dicegah secara real-time.</p>
<h4>Definisi &amp; notasi</h4><p>Tiga tingkat batas IOW: <em>Informational</em>, <em>Standard</em>, dan <em>Critical</em> (API 584 / Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Petakan parameter mana yang paling sensitif dari uji Bab 10. 2. Tetapkan ambang alarm dan tindakan koreksi operator. 3. Catat berapa jam pabrik keluar dari batas IOW (<em>excursion</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem boiler, <code>DO</code> ditargetkan <code>&lt; 7 ppb</code>. Jika naik ke <code>30 ppb</code> selama <strong><code>48 jam</code></strong> (<em>IOW excursion</em>), sistem langsung menaikkan dosis <em>oxygen scavenger</em> dan memberi tanda <em>follow-up inspection</em>! Latihan: mengapa IOW jauh lebih murah daripada inspeksi pasca-kejadian? Jawaban: mencegah kerusakan <em>sebelum</em> logam menipis.</p>
<h4>Batas Cakupan</h4><p>Penutup manajemen aset sebelum masuk studi kasus Bab 14–18.</p>
<h4>Keterkaitan</h4><p>Mengubah data laboratorium menjadi perlindungan operasi harian.</p>
<h4>Kesalahan umum</h4><p>Menyimpan laporan hasil uji korosi hanya di lemari tanpa menerjemahkannya ke batas operasi ruang kendali.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Studi Kasus Pengolahan Data Uji Perendaman (ASTM G31)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntun pembaca langkah demi langkah menghitung laju korosi, koreksi <em>blank</em>, statistik, dan sisa umur dari satu dataset nyata.</p>
<details>
<summary><h3>A. Dataset Uji Perendaman 30 Hari Baja Karbon dengan dan Tanpa Inhibitor</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyiapkan data massa awal, akhir, luas, dan <em>blank</em> untuk dua kelompok sampel uji (<code>n = 3</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan data massa awal, akhir, luas, dan <em>blank</em> untuk dua kelompok sampel uji (<code>n = 3</code>).</p>
<h4>Poin bahasan</h4><p>Sebanyak <code>3</code> kupon baja karbon (<code>ρ = 7,86 g/cm³</code>, <code>A = 25,0 cm²</code>) direndam selama <strong><code>720 jam</code></strong> (<code>30 hari</code>) pada <code>40 °C</code>. Satu kelompok tanpa inhibitor, satu kelompok memakai inhibitor <code>100 ppm</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Kupon <em>blank</em> kehilangan <code>W_blank = 0,0080 g</code> akibat pembersihan asam Clarke (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa kelengkapan data <code>W_awal</code>, <code>W_akhir</code>, <code>W_blank</code>, <code>A</code>, <code>t</code>, dan <code>ρ</code>. 2. Pastikan seluruh sampel tidak mengalami korosi celah di lubang gantung.</p>
<h4>Contoh &amp; latihan</h4><p>Tanpa inhibitor, kehilangan massa terkoreksi ketiga kupon adalah <strong><code>0,382; 0,410; 0,398 g</code></strong> (rata-rata <strong><code>0,397 g</code></strong>). Dengan inhibitor <code>100 ppm</code>, nilainya hanya <strong><code>0,031; 0,035; 0,033 g</code></strong> (rata-rata <strong><code>0,033 g</code></strong>). Latihan: berapa rasio kehilangan massa sebelum dibagi rumus? Jawaban: turun <strong><code>12×</code> lipat</strong>!</p>
<h4>Batas Cakupan</h4><p>Contoh dataset sintetis realistis untuk latihan perhitungan mandiri.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh langkah Bab 1, Bab 2, dan Bab 12.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangkan <code>W_blank = 0,0080 g</code> terutama pada kelompok berinhibitor (galat mencapai <strong><code>24%</code>!</strong>).</p>
</details>
<details>
<summary><h3>B. Perhitungan <code>CR</code> (<code>mm/tahun</code> &amp; <code>mpy</code>) serta Efisiensi Inhibisi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung rata-rata dan simpangan baku laju korosi kedua kelompok sampel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rata-rata dan simpangan baku laju korosi kedua kelompok sampel.</p>
<h4>Poin bahasan</h4><p>Dengan konstanta <strong><code>K = 87.600</code></strong> (<code>mm/tahun</code>), penyebut <code>D · A · t = 7,86 × 25,0 × 720 = 141.480</code>. Setiap <code>1 gram</code> kehilangan massa setara <code>0,6192 mm/tahun</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>CR = 0,6192 × W_korosi</code>; <code>IE% = [(CR_0 − CR_inh) / CR_0] × 100%</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>CR</code> tiap kupon replikat. 2. Hitung <code>x̄</code> dan <code>SD</code>. 3. Evaluasi <code>IE%</code> beserta konversi ke <code>mpy</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kelompok kontrol: <strong><code>0,246 ± 0,009 mm/tahun</code></strong> (<code>9,68 mpy</code>). Kelompok inhibitor: <strong><code>0,0204 ± 0,0012 mm/tahun</code></strong> (<code>0,80 mpy</code>). Efisiensi inhibisi <strong><code>IE% = [(0,246 − 0,0204)/0,246] × 100% = 91,7%</code></strong>! Latihan: berapa kategori korosi masing-masing menurut skala Bab 1/E? Jawaban: kontrol = <em>cukup</em>, inhibitor = <em>baik/sangat baik</em>.</p>
<h4>Batas Cakupan</h4><p>Dampak koreksi <em>blank</em> terlihat paling jelas pada sampel yang laju korosinya rendah.</p>
<h4>Keterkaitan</h4><p>Validasi langsung rumus Bab 1/B dan Bab 2/D.</p>
<h4>Kesalahan umum</h4><p>Membulatkan <code>0,0204</code> terlalu dini menjadi <code>0,02</code> sebelum menghitung <code>IE%</code>.</p>
</details>
<details>
<summary><h3>C. Evaluasi <code>CI_95%</code> dan Pengecekan Kecukupan Durasi Uji</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memverifikasi apakah uji <code>720 jam</code> memenuhi aturan <code>ASTM G31</code> untuk kedua kelompok sampel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi apakah uji <code>720 jam</code> memenuhi aturan <code>ASTM G31</code> untuk kedua kelompok sampel.</p>
<h4>Poin bahasan</h4><p>Menggunakan <strong><code>t_min = 50 / CR</code></strong>, kita mengecek apakah <code>720 jam</code> cukup panjang sekaligus menghitung <strong><code>CI_95%</code></strong> memakai <code>t_(0,975; 2) = 4,303</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>t_min = 50 / CR</code>; <code>CI_95% = x̄ ± 4,303 (SD / √3)</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>t_min</code> untuk kontrol dan inhibitor. 2. Evaluasi batas atas <code>CI_95%</code> sebagai laju konservatif.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kontrol (<code>0,246 mm/thn</code>), <code>t_min = 203 jam</code> (<strong><code>720 jam</code> sangat cukup!</strong>). Untuk inhibitor (<code>0,0204 mm/thn</code>), <code>t_min = 2451 jam</code> (<code>102 hari</code>!) — artinya uji <code>30 hari</code> hanya bersifat awal dan perlu uji lanjutan <code>90–100 hari</code>! <code>CI_95%</code> kontrol = <strong><code>0,224–0,268 mm/thn</code></strong>. Latihan: mengapa <code>t_min</code> inhibitor jauh lebih lama? Jawaban: karena kehilangan massa sangat kecil.</p>
<h4>Batas Cakupan</h4><p>Kritis untuk pelaporan profesional yang jujur terhadap batas data.</p>
<h4>Keterkaitan</h4><p>Menautkan Bab 2/C dan Bab 12/D.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu durasi uji <code>30 hari</code> otomatis cukup untuk semua laju korosi.</p>
</details>
<details>
<summary><h3>D. Proyeksi Sisa Umur dan <em>Corrosion Allowance</em> Pipa</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerjemahkan hasil <code>CR</code> laboratorium ke keputusan desain tebal pipa <code>20 tahun</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan hasil <code>CR</code> laboratorium ke keputusan desain tebal pipa <code>20 tahun</code>.</p>
<h4>Poin bahasan</h4><p>Menggunakan batas atas konservatif <code>CI_95%</code> kelompok inhibitor (<code>0,0234 mm/thn</code>) vs kontrol (<code>0,268 mm/thn</code>), kita menghitung kebutuhan <strong><code>CA</code></strong> untuk umur <code>20 tahun</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>CA = CR_konservatif × 20 tahun</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil batas atas <code>CI_95%</code>. 2. Kalikan <code>20 tahun</code>. 3. Bandingkan dengan <em>corrosion allowance</em> standar (<code>3,0 mm</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Tanpa inhibitor (<code>0,268 mm/thn</code>): <strong><code>CA = 5,36 mm</code></strong> (butuh pipa jauh lebih tebal!). Dengan inhibitor (<code>0,0234 mm/thn</code>): <strong><code>CA = 0,47 mm</code></strong> (sehingga <code>CA</code> standar <strong><code>1,5–3,0 mm</code></strong> sudah sangat aman!). Latihan: risiko apa yang wajib diperhitungkan jika mengandalkan inhibitor penuh? Jawaban: skenario <strong>kegagalan pompa injeksi inhibitor</strong> selama operasi.</p>
<h4>Batas Cakupan</h4><p>Contoh analisis tekno-ekonomi desain pipa.</p>
<h4>Keterkaitan</h4><p>Menghubungkan data lab langsung ke keputusan Bab 13.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>CA = 0,5 mm</code> saja tanpa cadangan bila sewaktu-waktu pasokan inhibitor terputus.</p>
</details>
<details>
<summary><h3>E. Pengecekan Visual Permukaan dan Potensi <em>Pitting</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menutup studi kasus dengan verifikasi apakah serangan bersifat merata atau terdapat lubang lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup studi kasus dengan verifikasi apakah serangan bersifat merata atau terdapat lubang lokal.</p>
<h4>Poin bahasan</h4><p>Angka <code>CR = 0,020 mm/tahun</code> tidak bermakna jika ditemukan satu lubang <em>pitting</em> sedalam <code>0,3 mm</code> akibat kurang dosis inhibitor!</p>
<h4>Definisi &amp; notasi</h4><p><code>PF = p_max / p_avg</code> (pemeriksaan wajib sebelum menyetujui inhibitor) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Amati seluruh permukaan kupon di bawah stereomikroskop (<code>10–40×</code>). 2. Ukur kedalaman sumuran terdalam bila ada. 3. Pastikan <code>PF ≈ 1–2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika pada kupon berinhibitor (<code>p_avg = 0,0017 mm</code> selama <code>30 hari</code>) ditemukan satu lubang sedalam <code>0,05 mm</code>, maka <strong><code>PF = 29</code></strong> — pertanda dosis <strong><code>100 ppm</code> kurang cukup</strong> dan inhibitor anodik justru memicu bahaya! Latihan: tindakan segera apa yang direkomendasikan? Jawaban: naikkan dosis inhibitor atau ganti ke inhibitor campuran/katodik yang lebih aman.</p>
<h4>Batas Cakupan</h4><p>Penutup komprehensif studi kasus <code>ASTM G31</code>.</p>
<h4>Keterkaitan</h4><p>Mengaitkan Buku 15 kembali ke bahaya kurang dosis inhibitor (Buku 14 Bab 12).</p>
<h4>Kesalahan umum</h4><p>Menyetujui pemakaian inhibitor hanya dari angka kehilangan berat rata-rata tanpa melihat kuponnya.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus Pengukuran Elektrokimia: Tafel, LPR, dan EIS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyandingkan hasil tiga metode elektrokimia pada sampel baja karbon yang sama untuk melatih verifikasi silang.</p>
<details>
<summary><h3>A. Data Eksperimen Gabungan pada Baja Karbon (<code>3,5% NaCl</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyiapkan dataset pengukuran paralel <code>Tafel</code>, <code>LPR</code>, dan <code>EIS</code> pada satu sel tiga elektrode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan dataset pengukuran paralel <code>Tafel</code>, <code>LPR</code>, dan <code>EIS</code> pada satu sel tiga elektrode.</p>
<h4>Poin bahasan</h4><p>Kupon baja karbon <code>1,0 cm²</code> (<code>EW = 27,92</code>, <code>ρ = 7,86 g/cm³</code>) direndam dalam <strong><code>3,5% NaCl</code></strong> pada <code>25 °C</code> berudara. Setelah OCP stabil (<code>−0,680 V</code> vs SCE), dilakukan uji <strong>EIS</strong>, <strong>LPR</strong>, lalu <strong>Tafel</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan wajib: <em>non-destructive</em> dulu (<code>OCP → EIS → LPR</code>), baru <em>destructive</em> (<code>Tafel</code>) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jangan menjalankan pemindaian Tafel terlebih dahulu karena merusak permukaan untuk EIS/LPR. 2. Gunakan suhu dan waktu paparan yang konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Hasil ukur: <strong>EIS</strong> (<code>R_s = 12 Ω·cm²</code>, <code>R_ct = 1850 Ω·cm²</code>), <strong>LPR</strong> (<code>R_p,tot = 1880 Ω·cm²</code>), <strong>Tafel</strong> (<code>β_a = 62 mV/dek</code>, <code>β_c</code> vertikal difusi di <code>i_L ≈ 14,5 μA/cm²</code>). Latihan: mengapa <code>R_p,tot</code> LPR (<code>1880</code>) sedikit lebih tinggi dari <code>R_ct</code> EIS (<code>1850</code>)? Jawaban: karena <code>R_p,tot</code> masih memuat <strong><code>R_s = 12 Ω·cm²</code></strong> plus efek difusi kecil!</p>
<h4>Batas Cakupan</h4><p>Contoh verifikasi silang ideal di laboratorium elektrokimia.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 6–9.</p>
<h4>Kesalahan umum</h4><p>Menjalankan uji Tafel <code>+250 mV</code> dulu lalu mengukur LPR dan EIS di sampel rusak yang sama.</p>
</details>
<details>
<summary><h3>B. Menghitung <code>i_corr</code> dan <code>CR</code> dari Ketiga Metode Secara Terpisah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan angka <code>mm/tahun</code> yang dihasilkan EIS, LPR, dan Tafel dari dataset Bab 15/A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan angka <code>mm/tahun</code> yang dihasilkan EIS, LPR, dan Tafel dari dataset Bab 15/A.</p>
<h4>Poin bahasan</h4><p>Dari <code>β_a = 62 mV/dek</code> dan kendali difusi katodik (<code>β_c → ∞</code>), konstanta Stern–Geary adalah <strong><code>B = 62 / 2,303 = 26,9 mV</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>i_corr = B / R</code>; <code>CR = 0,0116 × i_corr (μA/cm²)</code> untuk baja (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Koreksi <code>R_p,sejati = 1880 − 12 = 1868 Ω·cm²</code>. 2. Hitung <code>i_corr</code> untuk EIS dan LPR. 3. Bandingkan dengan <code>i_L</code> Tafel.</p>
<h4>Contoh &amp; latihan</h4><p><strong>EIS:</strong> <code>26,9/1850 = 14,54 μA/cm²</code> (<strong><code>0,169 mm/thn</code></strong>). <strong>LPR:</strong> <code>26,9/1868 = 14,40 μA/cm²</code> (<strong><code>0,167 mm/thn</code></strong>). <strong>Tafel (<code>i_L</code>):</strong> <code>14,5 μA/cm²</code> (<strong><code>0,168 mm/thn</code></strong>)! Ketiganya sepakat dalam selisih <strong><code>&lt; 1,5%</code></strong>! Latihan: mengapa kesepakatan ini sangat jarang serapat <code>1,5%</code> di lapangan nyata? Jawaban: di lapangan ada deposit, fluktuasi aliran, dan variasi <code>B</code>.</p>
<h4>Batas Cakupan</h4><p>Menunjukkan konsistensi teoretis ketiga metode bila eksperimen dilakukan benar.</p>
<h4>Keterkaitan</h4><p>Bukti nyata saling melengkapi antara AC dan DC.</p>
<h4>Kesalahan umum</h4><p>Menggunakan konstanta <code>B = 52 mV</code> untuk baja aktif sehingga menggandakan <code>CR</code> palsu.</p>
</details>
<details>
<summary><h3>C. Mendeteksi Anomali Tahanan Larutan Tinggi pada Dataset Kedua</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan kasus air tawar berkonduktivitas rendah di mana LPR meleset tajam tanpa bantuan EIS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kasus air tawar berkonduktivitas rendah di mana LPR meleset tajam tanpa bantuan EIS.</p>
<h4>Poin bahasan</h4><p>Pada air tawar (<code>R_s = 1500 Ω·cm²</code>, <code>R_ct = 1000 Ω·cm²</code>), <strong>EIS</strong> tetap memisahkan keduanya dengan mudah, sementara <strong>LPR tanpa koreksi <code>R_s</code></strong> membaca <code>2500 Ω·cm²</code>!</p>
<h4>Definisi &amp; notasi</h4><p>Galat LPR tanpa koreksi <code>R_s</code>: <code>1 − R_ct / (R_ct + R_s)</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selalu periksa rasio <code>R_s / R_ct</code> menggunakan EIS frekuensi tinggi. 2. Bila <code>R_s &gt; 10% R_ct</code>, wajib aktifkan koreksi <code>IR</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada data air tawar tersebut, LPR mentah melaporkan <strong><code>0,125 mm/tahun</code></strong>, padahal nilai sejati dari EIS adalah <strong><code>0,312 mm/tahun</code></strong> (<strong>meremehkan laju korosi sebesar <code>60%</code>!</strong>). Latihan: bagaimana cara mengukur <code>R_s</code> dalam <code>5 detik</code> tanpa melakukan sapuan penuh EIS? Jawaban: cukup ukur impedansi pada <strong>satu frekuensi tinggi (<code>10–100 kHz</code>)</strong>.</p>
<h4>Batas Cakupan</h4><p>Pelajaran penting untuk pengujian air minum, air hujan, atau beton.</p>
<h4>Keterkaitan</h4><p>Menegaskan alasan utama insinyur korosi memakai EIS.</p>
<h4>Kesalahan umum</h4><p>Memercayai keluaran LPR pada air murni tanpa mengecek nilai <code>R_s</code>.</p>
</details>
<details>
<summary><h3>D. Menilai Keadaan Awal Cat Organik Menggunakan Bode <code>|Z|_0,01Hz</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menafsirkan penurunan impedansi cat dari hari ke-1 hingga hari ke-60 sebelum bintik karat terlihat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan penurunan impedansi cat dari hari ke-1 hingga hari ke-60 sebelum bintik karat terlihat.</p>
<h4>Poin bahasan</h4><p>Panel bercat epoksi <code>150 μm</code> dipantau memakai EIS tiap <code>2 minggu</code>. Grafik Bode mencatat <strong><code>|Z|_0,01Hz</code></strong> dan sudut fase <code>φ</code> di frekuensi tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Ambang evaluasi: <code>&gt; 10^8 Ω·cm²</code> (protektif); <code>10^6–10^8</code> (degradasi); <code>&lt; 10^6</code> (gagal) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pantau tren <code>log |Z|</code> di <code>0,01 Hz</code>. 2. Cari kemunculan puncak fase kedua di frekuensi rendah (tanda delaminasi awal).</p>
<h4>Contoh &amp; latihan</h4><p>Hari ke-1: <strong><code>3 × 10^9 Ω·cm²</code></strong> (1 puncak fase, murni kapasitif). Hari ke-30: <strong><code>8 × 10^7 Ω·cm²</code></strong> (air mulai menembus). Hari ke-60: <strong><code>9 × 10^5 Ω·cm²</code></strong> (2 puncak fase — korosi di bawah cat sudah aktif meski belum tampak dari luar!). Latihan: mengapa cat ini lebih baik langsung ditolak pada hari ke-60? Jawaban: uji sudah membuktikan kegagalan penghalang sebelum masuk produksi.</p>
<h4>Batas Cakupan</h4><p>Penghubung praktis menuju pengujian kualitas <em>coating</em>.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 8/E dan Bab 9/B.</p>
<h4>Kesalahan umum</h4><p>Menunggu cat mengelupas atau berkarat merah baru menyimpulkan kualitasnya gagal.</p>
</details>
<details>
<summary><h3>E. Menyusun Laporan Uji Elektrokimia yang Terverifikasi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memastikan seluruh parameter konteks (suhu, gas, <code>pH</code>, luas, <code>RE</code>, <code>B</code>, <code>R_s</code>) ikut dicantumkan di laporan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan seluruh parameter konteks (suhu, gas, <code>pH</code>, luas, <code>RE</code>, <code>B</code>, <code>R_s</code>) ikut dicantumkan di laporan.</p>
<h4>Poin bahasan</h4><p>Angka <code>CR</code> elektrokimia tanpa metadata kondisi uji <strong>tidak dapat dibandingkan maupun diulang</strong>. Laporan wajib memuat: komposisi larutan, <code>T</code>, <code>pH</code>, aerasi, <code>A_WE</code>, <code>RE</code>, <code>scan rate</code>, <code>R_s</code>, <code>B</code>, dan <code>EW/ρ</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Checklist pelaporan standar: <code>ASTM G5 / G59 / G102</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cantumkan grafik mentah (<code>Nyquist + Bode</code> atau <code>Tafel</code>) beserta kurva hasil <em>fitting</em>. 2. Tuliskan semua asumsi (<code>EW</code>, <code>B</code>, <code>R_s</code>). 3. Berikan perbandingan terhadap batas <code>ASTM G31</code> bila tersedia.</p>
<h4>Contoh &amp; latihan</h4><p>Menulis <strong><code>&#x27;CR = 0,169 mm/thn (EIS, 3,5% NaCl berudara, 25 °C, pH 6,8, R_s = 12 Ω·cm², B = 26,9 mV, n = 3)&#x27;</code></strong> memungkinkan laboratorium lain memverifikasi ulang hasil dengan selisih minimal! Latihan: mengapa mencantumkan jenis elektrode referensi (<code>SCE</code> vs <code>Ag/AgCl</code>) mutlak wajib? Jawaban: agar nilai <code>E_corr</code> tidak salah baca ratusan milivolt.</p>
<h4>Batas Cakupan</h4><p>Standar mutu pelaporan riset maupun konsultan korosi.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus elektrokimia Bab 15.</p>
<h4>Kesalahan umum</h4><p>Hanya menempelkan satu tabel angka <code>i_corr</code> tanpa grafik atau kondisi pengujian.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Desain Program Pengujian Korosi dari Nol</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur memilih kombinasi uji laboratorium dan lapangan yang paling efisien sesuai anggaran dan waktu.</p>
<details>
<summary><h3>A. Tahap 1: Menentukan Tujuan Uji (QC vs Seleksi Material vs Prediksi Umur)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyesuaikan standar pengujian berdasarkan pertanyaan rekayasa yang ingin dijawab.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan standar pengujian berdasarkan pertanyaan rekayasa yang ingin dijawab.</p>
<h4>Poin bahasan</h4><p>Tidak semua proyek membutuhkan uji mahal: <strong>QC rutin coating</strong> cukup memakai <strong><code>ISO 9227</code></strong>, <strong>seleksi cepat paduan/inhibitor</strong> memakai <strong><code>LPR</code>/<code>Tafel</code></strong>, dan <strong>prediksi umur layanan</strong> wajib memakai <strong><code>ASTM G31</code> + data lapangan</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Pemetaan: QC → <code>NSS</code>; Screening → <code>LPR/EIS</code>; Umur → <code>ASTM G31 + Kupon/UT</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis satu kalimat pertanyaan utama proyek. 2. Pilih metode tercepat dan termurah yang <em>valid</em> menjawab pertanyaan tersebut. 3. Hindari memakai <code>NSS</code> untuk memprediksi umur!</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah pabrik cat ingin memverifikasi konsistensi <code>batch</code> produksi bulanan: <strong><code>ISO 9227 NSS 500 jam</code></strong> sudah sangat tepat dan ekonomis. Namun untuk menilai ketahanan pipa gas <code>CO_2</code> selama <code>20 tahun</code>, wajib dipakai <strong>autoklaf <code>ASTM G31</code> + pemodelan + kupon lapangan</strong>! Latihan: metode apa untuk menyaring <code>10</code> kandidat inhibitor dalam <code>2 hari</code>? Jawaban: <strong>LPR</strong> (<code>ASTM G59</code>) lalu konfirmasi <code>2</code> terbaik dengan <code>ASTM G31</code>.</p>
<h4>Batas Cakupan</h4><p>Kerangka keputusan manajemen proyek pengujian.</p>
<h4>Keterkaitan</h4><p>Menghindari pemborosan anggaran pengujian.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>ISO 9227</code> untuk memilih material pipa air asam panas.</p>
</details>
<details>
<summary><h3>B. Tahap 2: Menentukan Jumlah Sampel, Kontrol, dan Durasi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kebutuhan jumlah kupon, blank, dan jadwal tarik sampel untuk memenuhi kekuatan statistik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kebutuhan jumlah kupon, blank, dan jadwal tarik sampel untuk memenuhi kekuatan statistik.</p>
<h4>Poin bahasan</h4><p>Program uji yang baik selalu menyertakan <strong>minimal <code>n = 3</code> replikat</strong>, <strong>sampel kontrol (tanpa proteksi)</strong>, <strong>kupon blank</strong> untuk pembersihan, dan jika memprediksi umur, minimal <strong><code>3</code> titik waktu tarik</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Total kupon minimum untuk <code>1</code> kondisi × <code>3</code> waktu = <code>3 × 3 + 2 blank = 11 kupon</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah kombinasi kondisi (<code>Bab 10/E</code>). 2. Kalikan <code>3</code> replikat. 3. Tambahkan kupon kontrol dan <em>blank</em> serta cadangan <code>10%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Uji validasi <code>2</code> inhibitor pada <code>1</code> suhu untuk <code>3</code> titik waktu (<code>7, 30, 90 hari</code>) membutuhkan <code>(2 + 1 kontrol) × 3 waktu × 3 replikat + 3 blank = </code><strong><code>30 kupon</code></strong>. Latihan: mengapa kupon <em>kontrol</em> tidak boleh dihilangkan? Jawaban: tanpa kontrol, tidak mungkin membuktikan apakah inhibitor benar bekerja atau ruang uji yang memang tidak korosif.</p>
<h4>Batas Cakupan</h4><p>Penting untuk penyusunan proposal anggaran dan <em>bill of quantities</em> lab.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dan Bab 12 ke perencanaan nyata.</p>
<h4>Kesalahan umum</h4><p>Hanya memesan <code>1</code> kupon per kondisi tanpa <em>blank</em> atau kontrol.</p>
</details>
<details>
<summary><h3>C. Tahap 3: Kesalahan Desain Uji yang Paling Sering Terjadi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali lima kesalahan fatal pengujian korosi sebelum eksperimen dijalankan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali lima kesalahan fatal pengujian korosi sebelum eksperimen dijalankan.</p>
<h4>Poin bahasan</h4><p>Lima perangkap utama: <strong>(1)</strong> rasio volume larutan terlalu kecil, <strong>(2)</strong> logam uji tidak diisolasi dari rak/pengait, <strong>(3)</strong> suhu dan <code>O_2</code> tidak dikendalikan, <strong>(4)</strong> tidak ada koreksi <em>blank</em>, dan <strong>(5)</strong> mengabaikan korosi lokal (<em>PF</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Checklist pencegahan pra-uji <code>ASTM G31</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa isolasi PTFE pada seluruh penggantung kupon. 2. Hitung rasio <code>V/A ≥ 20 mL/cm²</code>. 3. Pastikan termostat dan aerasi bekerja stabil sebelum hari ke-1.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>1</code> kupon tembaga dan <code>1</code> kupon baja direndam <strong>bersama dalam satu gelas kecil</strong>, ion <code>Cu^2+</code> terlarut langsung mengendap di baja dan melipatgandakan korosi baja secara palsu! Latihan: aturan apa yang wajib dipakai saat menguji beberapa jenis logam berbeda? Jawaban: <strong>pisahkan satu jenis paduan per wadah/gelas uji</strong>!</p>
<h4>Batas Cakupan</h4><p>Menyelamatkan waktu dan biaya dari uji ulang.</p>
<h4>Keterkaitan</h4><p>Daftar periksa wajib sebelum masuk lab.</p>
<h4>Kesalahan umum</h4><p>Merendam kupon baja, tembaga, dan aluminium sekaligus dalam satu tangki uji kecil.</p>
</details>
<details>
<summary><h3>D. Tahap 4: Memadukan Data Uji Percepatan dengan Pemantauan Nyata</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merancang strategi validasi berkelanjutan sejak tahap desain awal hingga operasi tahun ke-5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang strategi validasi berkelanjutan sejak tahap desain awal hingga operasi tahun ke-5.</p>
<h4>Poin bahasan</h4><p>Praktik terbaik industri adalah melakukan uji laboratorium sebelum proyek dibangun (<strong>screening</strong>), memasang <strong>kupon/LPR/ER</strong> sejak pabrik mulai beroperasi (<strong>monitoring</strong>), lalu memvalidasi dengan <strong>UT</strong> tiap <code>1–2 tahun</code> (<strong>audit dinding</strong>).</p>
<h4>Definisi &amp; notasi</h4><p>Siklus tertutup: <em>Uji Lab → Desain CA → Monitoring Inline → Inspeksi UT → Pembaruan Model</em> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan seluruh data uji awal sebagai <em>baseline</em>. 2. Bandingkan pembacaan <code>CR</code> kupon tahun ke-1 dengan prediksi lab. 3. Perbarui <code>RL</code> dan <code>IOW</code> secara berkala.</p>
<h4>Contoh &amp; latihan</h4><p>Pabrik awalnya merancang <code>CA = 3,0 mm</code> berdasarkan prediksi lab <code>0,15 mm/tahun</code> (<code>20 tahun</code>). Pada tahun ke-2, <strong>kupon &amp; UT</strong> menunjukkan aktual hanya <strong><code>0,08 mm/tahun</code></strong>, sehingga masa operasi aman diperpanjang dan jadwal ganti pipa dapat ditunda dengan dasar kuat! Latihan: apa manfaat finansial dari siklus tertutup ini? Jawaban: menghindari penggantian dini yang mahal sekaligus mencegah kebocoran tak terduga.</p>
<h4>Batas Cakupan</h4><p>Menutup siklus hidup rekayasa korosi.</p>
<h4>Keterkaitan</h4><p>Integrasi seluruh metode Buku 15.</p>
<h4>Kesalahan umum</h4><p>Menghentikan pemantauan korosi setelah pabrik selesai lolos <em>commissioning</em>.</p>
</details>
<details>
<summary><h3>E. Tahap 5: Memahami Keterbatasan Umum Semua Uji Korosi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyadari faktor kejutan lapangan (biofouling, siklus transien, cacat las) yang jarang tertangkap uji lab.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari faktor kejutan lapangan (biofouling, siklus transien, cacat las) yang jarang tertangkap uji lab.</p>
<h4>Poin bahasan</h4><p>Air laut asli mengandung <strong>bakteri dan biofilm (MIC)</strong> yang tidak ada di larutan <code>3,5% NaCl</code> buatan lab; pabrik asli mengalami <em>start-up/shutdown</em>, gelombang panas, dan cacat las yang mempercepat kerusakan lokal.</p>
<h4>Definisi &amp; notasi</h4><p>Selisih klasik: air laut alami vs <code>3,5% NaCl</code> murni karena aktivitas biologis (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Beri faktor keamanan desain (<em>safety factor</em>) yang wajar saat memindahkan hasil <code>NaCl</code> murni ke air laut alami. 2. Gunakan uji lapangan bila waktu memungkinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>SS 316</code> di air laut alami hangat, <strong><code>E_corr</code> dapat naik <code>+200 mV</code></strong> (<em>ennoblement</em>) akibat koloni biofilm sehingga <em>pitting</em> muncul jauh lebih cepat dibanding di laboratorium <code>3,5% NaCl</code> steril! Latihan: mengapa pengujian memakai air lokasi asli (<em>site water</em>) lebih akurat? Jawaban: menyertakan seluruh mikroba, mineral, dan pengotor aktual.</p>
<h4>Batas Cakupan</h4><p>Korosi mikrobiologis (MIC) dibahas rinci pada buku mekanisme korosi lanjutan.</p>
<h4>Keterkaitan</h4><p>Kewaspadaan akhir sebelum kesimpulan Buku 15.</p>
<h4>Kesalahan umum</h4><p>Menyamakan larutan <code>3,5% NaCl</code> laboratorium steril dengan air laut hidup di pelabuhan.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Tren Modern: Sensor Nirkabel, Data Analytics, dan Digital Twin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan arah perkembangan terkini pengukuran dan prediksi laju korosi di era industri modern.</p>
<details>
<summary><h3>A. Sensor <em>Inline</em> Nirkabel dan Pemantauan Korosi Kontinu (IIoT)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali pergeseran dari pengambilan data kupon manual menuju jaringan sensor UT/ER/LPR nirkabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali pergeseran dari pengambilan data kupon manual menuju jaringan sensor UT/ER/LPR nirkabel.</p>
<h4>Poin bahasan</h4><p>Sensor ketebalan ultrasonik permanen nirkabel (<em>wireless UT</em>) dan probe ER/LPR pintar kini mengirim data tiap <code>1–60 menit</code> ke ruang kendali tanpa memerlukan akses pekerja ke area berbahaya atau perancah tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Manfaat utama: deteksi <em>IOW excursion</em> real-time dan tren <code>CR_ST</code> otomatis (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang sensor nirkabel pada titik rawan berisiko tinggi (<code>CoF</code> besar). 2. Integrasikan pembacaan dengan sistem kontrol suhu/pH/dosis inhibitor.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kilang minyak, sensor UT nirkabel di siku pipa panas berhasil mendeteksi lonjakan <code>CR</code> saat terjadi perubahan kualitas minyak mentah <strong><code>3 bulan</code> lebih cepat</strong> daripada jadwal inspeksi manual tahunan! Latihan: apa tantangan pemasangan sensor UT pada pipa bersuhu <code>350 °C</code>? Jawaban: membutuhkan <em>waveguide</em> pendingin agar elektronik sensor tidak rusak.</p>
<h4>Batas Cakupan</h4><p>Tinjauan tren teknologi pemantauan industri.</p>
<h4>Keterkaitan</h4><p>Evolusi modern dari metode UT/ER/LPR Bab 5.</p>
<h4>Kesalahan umum</h4><p>Memasang ratusan sensor nirkabel mahal pada pipa berisiko rendah tanpa rencana tindak lanjut data.</p>
</details>
<details>
<summary><h3>B. Pengenalan <em>Machine Learning</em> untuk Prediksi Laju Korosi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami peran model berbasis data dalam menggabungkan <code>pH</code>, <code>T</code>, <code>Cl^-</code>, <code>v</code>, dan data inspeksi historis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami peran model berbasis data dalam menggabungkan <code>pH</code>, <code>T</code>, <code>Cl^-</code>, <code>v</code>, dan data inspeksi historis.</p>
<h4>Poin bahasan</h4><p>Algoritma seperti <em>Random Forest</em> dan jaringan saraf tiruan dapat mempelajari pola non-linier laju korosi dari ribuan data inspeksi pabrik. Namun model <strong>wajib tetap dibatasi hukum fisika</strong> (<em>physics-informed</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Prinsip validasi: pisahkan data latih dan data uji (<em>cross-validation</em>) (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bersihkan data historis dari <em>outlier</em> salah ukur. 2. Bandingkan prediksi <em>ML</em> terhadap model empiris baku (seperti <code>ISO 9223</code>). 3. Jangan memakainya di luar rentang data latih.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah model berbasis data yang hanya dilatih pada suhu <code>20–50 °C</code> <strong>gagal total</strong> memprediksi korosi di <code>95 °C</code> karena tidak mengetahui titik balik kelarutan oksigen! Latihan: mengapa model <em>ML</em> tidak boleh menggantikan inspeksi fisik sepenuhnya? Jawaban: karena keterbatasan kualitas data dan kejutan mekanisme lokal baru.</p>
<h4>Batas Cakupan</h4><p>Pengenalan konseptual; implementasi kode ML berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Pengayaan prediksi risiko Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menganggap model AI dapat memperbaiki data input ketebalan pipa yang sejak awal penuh galat.</p>
</details>
<details>
<summary><h3>C. Konsep <em>Digital Twin</em> Integritas Aset Pipa dan Tangki</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyatukan peta 3D aset, data inspeksi UT, pembacaan IOW, dan model <code>CR</code> dalam satu model digital hidup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan peta 3D aset, data inspeksi UT, pembacaan IOW, dan model <code>CR</code> dalam satu model digital hidup.</p>
<h4>Poin bahasan</h4><p><em><strong>Digital twin</strong></em> memvisualisasikan distribusi tebal dinding sisa (<code>RL</code>) secara warna 3D di seluruh jalur pipa, otomatis memperbarui warna risiko ketika kondisi proses bergeser.</p>
<h4>Definisi &amp; notasi</h4><p>Masukan utama: geometri 3D + data UT + sensor <code>T/pH/v/O_2</code> + model <code>CR</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Petakan setiap segmen pipa ke ID unik dan lokasi titik <code>TML</code>. 2. Tautkan model sisa umur Bab 13/A. 3. Prioritaskan perbaikan pada segmen berwarna merah.</p>
<h4>Contoh &amp; latihan</h4><p>Operator anjungan lepas pantai dapat langsung melihat di layar segmen pipa mana yang akan menembus <code>t_min</code> dalam <code>&lt; 2 tahun</code> jika debit air laut dinaikkan <code>20%</code>! Latihan: data dasar apa yang harus akurat terlebih dahulu sebelum membangun <em>digital twin</em>? Jawaban: <strong>metadata aset</strong> dan <strong>baseline ketebalan UT terkalibrasi</strong>.</p>
<h4>Batas Cakupan</h4><p>Gambaran sistem pengelolaan aset modern.</p>
<h4>Keterkaitan</h4><p>Sintesis seluruh aliran data pengukuran Buku 15.</p>
<h4>Kesalahan umum</h4><p>Membangun visualisasi 3D canggih di atas basis data korosi yang tidak pernah diperbarui.</p>
</details>
<details>
<summary><h3>D. Keterbatasan Otomasi dan Peran Tak Tergantikan Insinyur Korosi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menegaskan pentingnya pertimbangan fisis manusia dalam menilai kegagalan lokal dan keamanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegaskan pentingnya pertimbangan fisis manusia dalam menilai kegagalan lokal dan keamanan.</p>
<h4>Poin bahasan</h4><p>Sensor dan perangkat lunak sangat kuat dalam melacak <strong>tren seragam</strong>, namun penilaian terhadap mekanisme lokal rumit (<em>MIC</em>, <em>SCC</em>, cacat las, interpretasi <em>kupon</em> mikroskopis) tetap membutuhkan <strong>keahlian insinyur korosi</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Pendekatan seimbang: <em>otomasi data + verifikasi fisik + keahlian elektrokimia</em> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan alarm otomatis sebagai pemicu investigasi, bukan pengganti analisis. 2. Lakukan audit lapangan rutin pada area sulit terpantau sensor.</p>
<h4>Contoh &amp; latihan</h4><p>Probe LPR otomatis memberi laporan <em>&#x27;hijau/aman&#x27;</em> (<code>0,03 mm/thn</code>), namun inspeksi manusia menemukan karat celah aktif di bawah <em>gasket flange</em> yang terisolasi dari probe! Latihan: mengapa kedua pendekatan harus berjalan berdampingan? Jawaban: sensor melihat titik lokalnya; manusia memahami konteks keseluruhan sistem.</p>
<h4>Batas Cakupan</h4><p>Perspektif profesional untuk pembaca.</p>
<h4>Keterkaitan</h4><p>Menyiapkan penutup sintesis Bab 18.</p>
<h4>Kesalahan umum</h4><p>Mempercayai status lampu hijau <em>dashboard</em> tanpa pernah melihat kondisi fisik pipa.</p>
</details>
<details>
<summary><h3>E. Standar Utama Internasional yang Wajib Dikuasai</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyediakan daftar referensi cepat standar <code>ASTM</code>, <code>ISO</code>, dan <code>API</code> paling sering dikutip di industri korosi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan daftar referensi cepat standar <code>ASTM</code>, <code>ISO</code>, dan <code>API</code> paling sering dikutip di industri korosi.</p>
<h4>Poin bahasan</h4><p>Kredibilitas setiap laporan pengukuran korosi bertumpu pada kepatuhan terhadap standar baku internasional: <strong><code>ASTM G1/G31</code></strong> (kupon), <strong><code>ASTM G5/G59/G61/G102</code></strong> (elektrokimia), <strong><code>ISO 9227/9223</code></strong> (kabut garam &amp; atmosfer), dan <strong><code>API 580/581</code></strong> (RBI).</p>
<h4>Definisi &amp; notasi</h4><p>Rujukan inti: <code>ASTM G31 (2021)</code>, <code>ISO 9227 (2022)</code>, <code>ASTM G102</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selalu sebutkan <strong>nomor dan tahun edisi standar</strong> di bagian metodologi laporan. 2. Pastikan laboratorium menggunakan edisi terbaru yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Mencantumkan <code>ASTM G31-21</code> dan <code>ASTM G1</code> membuat data uji kehilangan berat dapat diterima di audit kualitas pelanggan maupun sertifikasi lintas negara. Latihan: standar mana yang menjadi rujukan utama <em>pembersihan produk korosi</em> setelah uji perendaman? Jawaban: <strong><code>ASTM G1</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Acuan praktis dunia kerja bagi insinyur material dan inspeksi.</p>
<h4>Keterkaitan</h4><p>Rangkuman rujukan standar sepanjang Buku 15.</p>
<h4>Kesalahan umum</h4><p>Menulis <em>&#x27;sesuai uji standar&#x27;</em> tanpa menyebutkan kode standar <code>ASTM</code>/<code>ISO</code> yang dipakai.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis Pengukuran Laju Korosi dan Jembatan ke Buku Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh peta metode ukur dan mengarahkan pembaca menuju buku mekanisme korosi spesifik (Buku 16–19).</p>
<details>
<summary><h3>A. Peta Perbandingan Cepat Seluruh Metode Pengukuran Buku 15</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merangkum kecepatan, jenis informasi, keunggulan, dan batas masing-masing metode ukur dalam satu panduan keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum kecepatan, jenis informasi, keunggulan, dan batas masing-masing metode ukur dalam satu panduan keputusan.</p>
<h4>Poin bahasan</h4><p>Enam pilar pengukuran buku ini: <strong><code>ASTM G31</code> / Kupon</strong> (fisik terakurat), <strong><code>ISO 9227</code></strong> (QC pelapis cepat), <strong>Tafel</strong> (<code>i_corr</code> &amp; <code>β</code>), <strong>LPR</strong> (<code>CR</code> <em>real-time</em> air), <strong>EIS</strong> (cat &amp; <code>R_s</code> tinggi), dan <strong>UT</strong> (dinding pipa aktual).</p>
<h4>Definisi &amp; notasi</h4><p>Urutan keandalan umur pakai: <code>UT / Kupon Panjang &gt; ASTM G31 &gt; EIS / LPR &gt; Tafel &gt; NSS</code> (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih metode sesuai jenis media (konduktif vs non-konduktif vs cat). 2. Gunakan selalu kombinasi minimal <code>2</code> metode yang saling memverifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mengevaluasi cat epoksi di air laut: gunakan <strong><code>EIS</code></strong> (kuantitatif <em>barrier</em>) + <strong><code>CCT/NSS</code></strong> (QC <em>creepage</em>). Untuk air pendingin pabrik: <strong><code>LPR</code></strong> (<em>real-time</em>) + <strong><code>Kupon</code></strong> (kalibrasi). Latihan: metode mana yang <em>tidak</em> membedakan <code>R_s</code> dari <code>R_p</code>? Jawaban: <strong>LPR</strong> standar tanpa kompensasi <code>IR</code>.</p>
<h4>Batas Cakupan</h4><p>Sintesis seluruh metode Bab 2–9.</p>
<h4>Keterkaitan</h4><p>Lembar contekan strategis insinyur korosi.</p>
<h4>Kesalahan umum</h4><p>Memakai satu metode favorit untuk semua masalah korosi yang berbeda.</p>
</details>
<details>
<summary><h3>B. Lima Aturan Emas Validasi Angka Laju Korosi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyediakan daftar periksa akhir agar tidak ada angka laju korosi salah atau menyesatkan yang masuk ke laporan desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan daftar periksa akhir agar tidak ada angka laju korosi salah atau menyesatkan yang masuk ke laporan desain.</p>
<h4>Poin bahasan</h4><p>Sebelum menandatangani laporan: <strong>(1)</strong> cek satuan (<code>mm/thn</code> vs <code>mpy</code>), <strong>(2)</strong> cek koreksi <em>blank</em> atau <code>R_s</code>, <strong>(3)</strong> cek <code>CI_95%</code> / <code>SD</code>, <strong>(4)</strong> cek risiko korosi lokal (<code>PF</code>), dan <strong>(5)</strong> cek apakah model waktu ekstrapolasi realistis.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus kontrol akhir: <code>CR_mm = 0,0254 CR_mpy = 0,00327 i_corr EW / ρ</code> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi kesesuaian orde angka (<code>0,01</code> vs <code>0,1</code> vs <code>1,0</code>). 2. Pastikan <code>E_corr</code> menyebut elektrode referensi. 3. Pastikan jadwal inspeksi mengikuti aturan <em>half-life</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam audit laporan, terbaca <strong><code>i_corr = 10 μA/cm²</code></strong> baja karbon menghasilkan <strong><code>CR = 1,16 mm/tahun</code></strong>: salah <strong><code>10×</code> lipat</strong>! Nilai benarnya adalah <strong><code>0,116 mm/tahun</code></strong>. Latihan: kesalahan satuan apa yang menyebabkan angka meleset <code>1000×</code>? Jawaban: memasukkan <code>mA/cm²</code> atau <code>A/cm²</code> ke konstanta <code>μA/cm²</code>.</p>
<h4>Batas Cakupan</h4><p>Uji sanity cepat untuk mencegah salah desain fatal.</p>
<h4>Keterkaitan</h4><p>Menyatukan ketelitian matematis di seluruh bab.</p>
<h4>Kesalahan umum</h4><p>Meloloskan laporan hasil ekspor lunak tanpa uji hitung ulang manual <code>1</code> sampel.</p>
</details>
<details>
<summary><h3>C. Jembatan dari Buku 15 ke Jenis Korosi Spesifik (Buku 16–19)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan bagaimana data laju korosi dan <code>PF</code> menjadi titik masuk mempelajari mekanisme korosi lokal di buku berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana data laju korosi dan <code>PF</code> menjadi titik masuk mempelajari mekanisme korosi lokal di buku berikutnya.</p>
<h4>Poin bahasan</h4><p>Buku 15 memberi alat <strong>mengukur</strong> dan <strong>memprediksi</strong>. Ketika ditemukan <strong><code>PF &gt;&gt; 1</code></strong> atau kegagalan mendadak di bawah <code>CR</code> seragam rendah, pembaca melanjutkan ke <strong>Buku 16–19</strong> untuk memahami mekanisme spesifiknya (<em>pitting, crevice, intergranular, SCC, erosi</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Pola transisi: <code>CR seragam</code> (Buku 15) → <code>PF &gt; 5</code> ⇒ investigasi mekanisme lokal (Buku 16–19) (Revie &amp; Uhlig, 2008).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat bentuk fisik serangan (merata, lubang, retak bercabang, atau alur arus). 2. Bawa data <code>E_corr, E_pit, E_rp, T, pH, Cl^-</code> ke buku mekanisme spesifik.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah tabung penukar kalor menunjukkan <code>CR</code> berat hanya <code>0,02 mm/thn</code>, namun retak melingkar tajam di dekat las saat beban tarik — gejala khas <strong>Stress Corrosion Cracking (SCC)</strong> yang dibahas di <strong>Buku 16–19</strong>! Latihan: uji elektrokimia apa dari Buku 15 yang mendeteksi potensi <em>pitting</em>? Jawaban: <strong>polarisasi potensiodinamik siklik (<code>ASTM G61</code>)</strong>.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang mekanisme rinci korosi lokal di buku ini.</p>
<h4>Keterkaitan</h4><p>Peta navigasi resmi rumpun Korosi dan Proteksi Permukaan.</p>
<h4>Kesalahan umum</h4><p>Berhenti pada angka <code>CR</code> rendah tanpa menyelidiki risiko retak atau lubang lokal.</p>
</details>
<details>
<summary><h3>D. Jembatan Menuju Proteksi Permukaan dan Proteksi Katodik (Buku 20–22)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan cara memanfaatkan angka <code>CR</code> terukur untuk merancang sistem proteksi paling ekonomis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan cara memanfaatkan angka <code>CR</code> terukur untuk merancang sistem proteksi paling ekonomis.</p>
<h4>Poin bahasan</h4><p>Angka <code>CR</code> yang akurat menentukan ketebalan cat, umur anoda korban, dan kebutuhan arus paksa (<strong>Buku 22</strong>). Tanpa data laju korosi awal, desain proteksi akan <strong>terlalu boros atau gagal terlalu dini</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Rangkaian seri lengkap: <em>Elektrokimia (<code>14</code>) → Laju (<code>15</code>) → Jenis (<code>16–19</code>) → Proteksi (<code>20–22</code>)</em> (Jones, 1996).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sediakan <code>CR</code> dan <code>i_corr</code> lingkungan asli sebagai input desain proteksi. 2. Gunakan kembali metode <code>EIS</code> / <code>Kupon</code> / <code>UT</code> untuk memverifikasi efektivitas proteksi setelah terpasang.</p>
<h4>Contoh &amp; latihan</h4><p>Desain proteksi katodik pipa baja membutuhkan nilai rapat arus desain (<code>mA/m²</code>) yang diturunkan langsung dari laju korosi oksigen di lingkungan tersebut! Latihan: uji apa dari Buku 15 yang paling cocok memverifikasi mutu pelapis epoksi baru? Jawaban: <strong><code>EIS</code></strong> dan <strong><code>CCT</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Menjaga kesinambungan kurikulum Material dan Metalurgi.</p>
<h4>Keterkaitan</h4><p>Menjelaskan nilai praktis seluruh materi Buku 14–15.</p>
<h4>Kesalahan umum</h4><p>Merancang sistem proteksi tanpa mengukur laju korosi awal (<em>baseline</em>).</p>
</details>
<details>
<summary><h3>E. Evaluasi Kompetensi Akhir Mandiri</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menguji penguasaan terpadu seluruh perhitungan konversi, <code>ASTM G31</code>, Stern–Geary, EIS, dan sisa umur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji penguasaan terpadu seluruh perhitungan konversi, <code>ASTM G31</code>, Stern–Geary, EIS, dan sisa umur.</p>
<h4>Poin bahasan</h4><p>Lulusan Buku 15 mampu <strong>menghitung <code>CR</code> dari kehilangan berat &amp; Faraday</strong>, <strong>menentukan <code>i_corr</code> dari Tafel, LPR, dan EIS</strong>, <strong>memperhitungkan <code>R_s</code>, blank, dan <code>CI_95%</code></strong>, serta <strong>menetapkan sisa umur dan jadwal inspeksi</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Tiga rumus inti: <code>CR = 87.600 W/(DAt)</code>, <code>i_corr = B/R_p</code>, <code>RL = (t_akt − t_min)/CR</code> (ASTM G31, 2021).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kerjakan konversi <code>0,20 mm/thn</code> → <code>mpy</code> → <code>i_corr</code> baja. 2. Hitung <code>RL</code> dari data <code>UT</code>. 3. Evaluasi kecukupan durasi uji <code>t_min</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kupon baja dengan <code>CR = 0,20 mm/tahun</code>: setara <strong><code>7,87 mpy</code></strong>, arus <strong><code>i_corr = 17,2 μA/cm²</code></strong>, durasi uji minimal <code>ASTM G31</code> <strong><code>t_min = 250 jam</code></strong> (<code>10,4 hari</code>), dan pada dinding <code>t_akt = 12 mm, t_min = 8 mm</code> memberi <strong>sisa umur <code>20 tahun</code></strong> (inspeksi <code>half-life</code> <code>10 tahun</code>)! Latihan: berapa <code>R_p</code> terukur bila <code>B = 26 mV</code> dan <code>R_s = 10 Ω·cm²</code>? Jawaban: <code>26/0,0172 + 10 = 1522 Ω·cm²</code>.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh materi Buku 15.</p>
<h4>Keterkaitan</h4><p>Menyimpulkan keterpaduan 18 bab.</p>
<h4>Kesalahan umum</h4><p>Menghitung sisa umur pipa tanpa membedakan korosi seragam vs faktor <em>pitting</em> <code>PF</code>.</p>
</details>
</details>
