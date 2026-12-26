<h1>Blueprint Buku 45: Bejana dan Perpipaan: Inspeksi Aset Statik dan Sisa Umur</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas inspeksi teknis dan asesmen sisa umur (<em>remaining life</em>) aset statik penahan tekanan: bejana tekan (<em>API 510</em>), perpipaan proses (<em>API 570</em>), tangki timbun di atas tanah (<em>API 653</em>), mekanisme kerusakan utama, perhitungan tebal minimum (<em>t_min</em>), laju korosi, <em>MAWP</em> ulang, <em>Fitness-For-Service</em> (<em>API 579-1/ASME FFS-1</em>) Level 1-2, serta prioritas perbaikan versus lanjut operasi. Tata kelola risiko program <em>RBI/IOW</em> (<em>API RP 580/581/584</em>) dibahas di Buku 44, dan evaluasi ekonomi modal jangka panjang (<em>LCC/TCO</em>) di Buku 43.</p>

<h2>Daftar Rujukan Utama</h2>
<ol>
  <li>API. (2022). <em>API 510: Pressure Vessel Inspection Code: In-service Inspection, Rating, Repair, and Alteration</em> (ed. ke-11). Washington, DC: American Petroleum Institute.</li>
  <li>API. (2024). <em>API 570: Piping Inspection Code: In-service Inspection, Rating, Repair, and Alteration of Piping Systems</em> (ed. ke-5). Washington, DC: American Petroleum Institute.</li>
  <li>API. (2014). <em>API 653: Tank Inspection, Repair, Alteration, and Reconstruction</em> (ed. ke-5, dengan Addendum). Washington, DC: American Petroleum Institute.</li>
  <li>API & ASME. (2021). <em>API 579-1/ASME FFS-1: Fitness-For-Service</em> (ed. Desember 2021). Washington, DC: American Petroleum Institute & ASME.</li>
</ol>

<h2>Daftar Bab Buku 45</h2>

<details>
<summary><h2>Bab 1: Peta Jalan Inspeksi Aset Statik dan Sisa Umur</h2></summary>
<p><strong>Catatan:</strong> Bab 1 mencakup 6 subbab (A s.d. F) dengan fokus pada Peta Jalan Inspeksi Aset Statik dan Sisa Umur: Membedakan ruang lingkup kode inspeksi untuk bejana tekan, perpipaan, dan tangki timbun hingga Menyediakan navigasi cepat seluruh materi dari mekanisme kerusakan hingga glosarium dan sintesis.</p>
<details>
<summary><h3>A. Tiga Pilar Kode Inspeksi In-Service (API 510, 570, 653)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.A: Membedakan ruang lingkup kode inspeksi untuk bejana tekan, perpipaan, dan tangki timbun. Batas: Peta pengantar kode inspeksi aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ruang lingkup kode inspeksi untuk bejana tekan, perpipaan, dan tangki timbun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>API 510</code>: bejana tekan (<em>pressure vessel</em>) berdesain ASME Sec. VIII dan perangkat pelepas tekanan.</li>
    <li><code>API 570</code>: sistem perpipaan logam proses (<em>process piping</em>) berdesain ASME B31.3.</li>
    <li><code>API 653</code>: tangki timbun di atas tanah (<em>aboveground storage tank</em>) berdesain API 650/12C.</li>
    <li>Peran pelengkap <code>API 579-1/ASME FFS-1</code> ketika ditemukan cacat di luar batas kode.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan aset: <code>Bejana -&gt; API 510</code>, <code>Pipa -&gt; API 570</code>, <code>Tangki -&gt; API 653</code>, <code>Evaluasi Cacat -&gt; API 579-1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Klasifikasikan jenis peralatan statik. (2) Pilih kode inspeksi induk yang berlaku. (3) Eskalasi ke API 579-1 bila temuan berada di bawah batas minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik memiliki <code>20</code> bejana tekan, <code>150</code> sirkuit pipa, dan <code>10</code> tangki timbun (<code>180</code> aset). Porsi aset perpipaan = <code>150/180 × 100% ≈ 83,3%</code>, bejana <code>11,1%</code>, dan tangki <code>5,6%</code>. Latihan: Kode mana yang mengatur evaluasi penurunan pondasi tangki? Jawaban: <code>API 653</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta pengantar kode inspeksi aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari peta cakupan pada awal buku dan menjadi landasan menuju Subbab 1.B. Merujuk API 510 (2022) Bagian 1, API 570 (2024) Bagian 1, dan API 653 (2014) Bagian 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan ketebalan <em>API 510</em> untuk mengevaluasi dinding tangki timbun atmosferik.</p>
</details>
<details>
<summary><h3>B. Konsep Corrosion Allowance, Minimum Thickness (t_min), dan MAWP</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.B: Memahami hubungan antara ketebalan nominal, jatah korosi, tebal minimum struktural, dan tekanan izin. Batas: Terminologi inti ketebalan dan tekanan izin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami hubungan antara ketebalan nominal, jatah korosi, tebal minimum struktural, dan tekanan izin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$t_{\text{actual}}$: ketebalan dinding terukur saat inspeksi.</li>
    <li>$t_{\text{min}}$: ketebalan minimum wajib agar aman menahan tekanan dan beban mekanik.</li>
    <li><em>Corrosion Allowance</em> (<em>CA</em>): tambahan tebal awal sebagai cadangan korosi.</li>
    <li><em>MAWP</em> (<em>Maximum Allowable Working Pressure</em>): tekanan maksimum aman pada kondisi terkorosi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Margin Korosi} = t_{\text{actual}} - t_{\text{min}}$ (harus <code>&gt;= 0</code> untuk operasi normal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan $t_{\text{actual}}$ hasil <em>UT</em> dengan $t_{\text{min}}$ desain. (2) Hitung sisa margin korosi. (3) Hitung ulang <em>MAWP</em> bila aset akan dioperasikan pada tekanan lebih rendah (<em>derating</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bejana memiliki tebal awal <code>16,0 mm</code> (<code>CA = 3,0 mm</code>, <code>t_min = 13,0 mm</code>). Setelah 10 tahun, tebal terukur <code>14,2 mm</code>. Sisa margin korosi = <code>14,2 - 13,0 = 1,2 mm</code> (<code>40%</code> dari <em>CA</em> awal). Latihan: Berapa milimeter logam yang sudah hilang? Jawaban: <code>16,0 - 14,2 = 1,8 mm</code> (<code>60%</code> <em>CA</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Terminologi inti ketebalan dan tekanan izin.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.A dan menjadi landasan menuju Subbab 1.C. Merujuk API 510 (2022) Bagian 3 & 7 dan API 570 (2024) Bagian 3 & 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan <em>nominal thickness</em> pipa dengan tebal minimum sehingga jadwal penggantian salah besar.</p>
</details>
<details>
<summary><h3>C. Mengapa Perhitungan Sisa Umur (Remaining Life) Tidak Boleh Terpisah dari Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.C: Menunjukkan bagaimana akurasi pengukuran menentukan apakah jadwal inspeksi berikutnya aman. Batas: Konsep dasar perhitungan <em>remaining life</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana akurasi pengukuran menentukan apakah jadwal inspeksi berikutnya aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa umur = margin ketebalan dibagi laju korosi.</li>
    <li>Aturan setengah sisa umur (<em>half-life rule</em>) untuk menentukan interval inspeksi kode.</li>
    <li>Sensitivitas tinggi sisa umur terhadap lonjakan laju korosi kecil.</li>
    <li>Pentingnya data historis multi-titik untuk keandalan tren.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$RL = \frac{t_{\text{actual}} - t_{\text{min}}}{r_{\text{korosi}}}$ (dalam tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur ketebalan aktual di titik kritis. (2) Hitung laju korosi konservatif. (3) Bagi sisa margin dengan laju korosi untuk memperoleh <em>RL</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana memiliki <code>t_actual = 12,0 mm</code>, <code>t_min = 9,0 mm</code> (margin <code>3,0 mm</code>), dan laju korosi <code>0,30 mm/tahun</code>. <code>RL = 3,0 / 0,30 = 10,0 tahun</code>. Dengan aturan setengah sisa umur, interval inspeksi = <code>10,0 / 2 = 5,0 tahun</code>. Latihan: Jika laju korosi ternyata <code>0,60 mm/tahun</code>, berapa <code>RL</code> barunya? Jawaban: <code>3,0 / 0,60 = 5,0 tahun</code> (interval <code>2,5 tahun</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep dasar perhitungan <em>remaining life</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.B dan menjadi landasan menuju Subbab 1.D. Merujuk API 510 (2022) Bagian 7.1 dan API 570 (2024) Bagian 7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan inspeksi ulang pada tahun ke-<code>10</code> tepat saat dinding menyentuh <code>t_min</code>.</p>
</details>
<details>
<summary><h3>D. Perbedaan Inspeksi Rutin Berbasis Kode vs Asesmen FFS</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.D: Memahami alur eskalasi dari aturan standar sederhana menuju evaluasi rekayasa kuantitatif. Batas: Posisi <em>FFS</em> terhadap kode inspeksi rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami alur eskalasi dari aturan standar sederhana menuju evaluasi rekayasa kuantitatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inspeksi kode: membandingkan tebal terukur terhadap <code>t_min</code> seragam.</li>
    <li>Jika $t_{\text{actual}} \ge t_{\text{min}}$: lanjut operasi normal sesuai interval.</li>
    <li>Jika $t_{\text{actual}} &lt; t_{\text{min}}$ atau ada retak/deformasi: eskalasi ke <em>API 579-1/ASME FFS-1</em>.</li>
    <li>Keputusan akhir: <em>Run as-is</em>, <em>Rerate</em>, <em>Repair</em>, atau <em>Replace</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur: <code>Inspeksi -&gt; Cek t_min -&gt; Lolos (Normal) / Gagal (API 579-1 FFS) -&gt; Keputusan</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lakukan pengukuran dan dokumentasi cacat. (2) Uji terhadap batas kode <code>API 510/570/653</code>. (3) Jika gagal, kumpulkan dimensi rinci cacat untuk analisis <em>FFS</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil inspeksi pipa menemukan <code>1</code> area lokal di bawah <code>t_min</code> (<code>4,8 mm</code> vs <code>5,2 mm</code>). Alih-alih langsung <em>shutdown</em> dan potong <code>6 m</code> pipa seharga <code>Rp120 juta</code>, evaluasi <em>FFS Level 1</em> (<code>Rp15 juta</code>) membuktikan pipa masih kuat menahan tekanan kerja normal hingga <em>turnaround</em>. Latihan: Berapa penghematan bersih sementara? Jawaban: <code>120 - 15 = Rp105 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Posisi <em>FFS</em> terhadap kode inspeksi rutin.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.C dan menjadi landasan menuju Subbab 1.E. Merujuk API 579-1/ASME FFS-1 (2021) Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pipa di bawah <code>t_min</code> terus beroperasi tanpa perhitungan <em>FFS</em> tertulis.</p>
</details>
<details>
<summary><h3>E. Peran Authorized Inspector (AI) dan Owner-User Engineer</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.E: Menjelaskan pembagian wewenang persetujuan dalam inspeksi, perbaikan, dan <em>rerating</em>. Batas: Wewenang dan sertifikasi inspeksi aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pembagian wewenang persetujuan dalam inspeksi, perbaikan, dan <em>rerating</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Authorized Inspector</em> (API 510/570/653): memverifikasi kepatuhan kode dan hasil <em>NDT</em>.</li>
    <li><em>Pressure Equipment Engineer</em>: menghitung <em>t_min</em>, <em>MAWP</em>, dan asesmen <em>FFS</em>.</li>
    <li><em>Welding Specialist</em>: menyetujui <em>WPS/PQR</em> dan prosedur perbaikan las.</li>
    <li>Kewajiban dokumentasi dan tanda tangan pengesahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan tanggung jawab: <code>Inspeksi (AI) + Rekayasa (Engineer) + Perbaikan (Welding) -&gt; Persetujuan Pemilik</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan personel memegang sertifikasi berlaku. (2) Lakukan tinjauan bersama sebelum pekerjaan las. (3) Simpan tanda tangan pengesahan pada berkas riwayat aset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sertifikasi API berlaku <code>3 tahun</code>. Dari <code>8</code> inspektor pabrik, <code>6</code> masih aktif dan <code>2</code> habis masa berlaku dalam <code>3 bulan</code>. Kesiapan aktif = <code>6/8 = 75%</code>. Latihan: Jika biaya <em>recertification</em> <code>Rp15 juta/orang</code>, berapa anggaran untuk <code>2</code> inspektor? Jawaban: <code>2 × 15 = Rp30 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Wewenang dan sertifikasi inspeksi aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.D dan menjadi landasan menuju Subbab 1.F. Merujuk API 510 (2022) Bagian 4 dan API 570 (2024) Bagian 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan perbaikan las pada bejana tekan tanpa persetujuan <em>Authorized Inspector</em>.</p>
</details>
<details>
<summary><h3>F. Peta Jalur Belajar Buku 45 (Bab 2 hingga Bab 18)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.F: Menyediakan navigasi cepat seluruh materi dari mekanisme kerusakan hingga glosarium dan sintesis. Batas: Panduan navigasi internal Buku 45.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan navigasi cepat seluruh materi dari mekanisme kerusakan hingga glosarium dan sintesis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bab 2-4 (Mekanisme & Data Dasar): korosi merata/lokal/erosi/retak, perhitungan laju korosi & <em>CML</em>, serta dokumentasi & ketebalan minimum.</li>
    <li>Bab 5-8 (Tiga Kode Inspeksi & FFS): inspeksi bejana tekan (<em>API 510</em>), inspeksi perpipaan (<em>API 570</em>), inspeksi tangki timbun (<em>API 653</em>), serta pengantar <em>API 579-1/ASME FFS-1</em>.</li>
    <li>Bab 9-11 (Asesmen Lanjutan & Latihan): <em>FFS Level 1 & 2</em> untuk kehilangan logam dan <em>pitting</em>, latihan perhitungan terpadu, serta studi kasus lapangan.</li>
    <li>Bab 12-18 (Perbaikan, Keputusan & Sintesis): metode perbaikan & <em>rerating</em>, prioritas perbaikan vs lanjut operasi, <em>pressure test</em> & keselamatan, audit cepat kesiapan, aset tua & modifikasi, kode pendukung, serta glosarium & sintesis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur buku terbagi dalam empat blok: Mekanisme & Data (<code>Bab 2-4</code>), Kode & FFS (<code>Bab 5-8</code>), Asesmen & Latihan (<code>Bab 9-11</code>), serta Perbaikan, Keputusan & Sintesis (<code>Bab 12-18</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Buka Bab 2-4 untuk dasar korosi dan <code>t_min</code>. (2) Rujuk Bab 5-7 sesuai jenis aset. (3) Gunakan Bab 8-10 saat menemukan cacat di bawah batas kode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika insinyur menemukan penipisan lokal pada <em>shell</em> bejana tekan, periksa Bab <code>5</code> (<em>API 510</em>) lalu Bab <code>9</code> (<em>FFS Level 1-2</em>). Latihan: Total ada berapa bab pada Blok Kode & FFS? Jawaban: <code>8 - 5 + 1 = 4 bab</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan navigasi internal Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.E dan menjadi landasan menuju Subbab 2.A. Merujuk API 510 (2022), API 570 (2024), API 653 (2014), dan API 579-1 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membuka prosedur las perbaikan sebelum mengevaluasi apakah cacat dapat diterima lewat <em>FFS</em>.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Mekanisme Kerusakan Utama pada Peralatan Statik</h2></summary>
<p><strong>Catatan:</strong> Bab 2 mencakup 5 subbab (A s.d. E) dengan fokus pada Mekanisme Kerusakan Utama pada Peralatan Statik: Mengenali ciri khas penipisan merata pada bejana, pipa, dan tangki baja karbon hingga Mengenali kegagalan non-penipisan akibat beban siklik atau interaksi fluida korosif.</p>
<details>
<summary><h3>A. Korosi Merata (General Metal Loss) dan Penipisan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.A: Mengenali ciri khas penipisan merata pada bejana, pipa, dan tangki baja karbon. Batas: Mekanisme penipisan merata pada aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali ciri khas penipisan merata pada bejana, pipa, dan tangki baja karbon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehilangan tebal relatif rata pada area luas permukaan dinding.</li>
    <li>Contoh: korosi asam lemah, korosi atmosferik tanpa cat, korosi $\text{CO}_2$ seragam.</li>
    <li>Mudah dipantau menggunakan <em>UT thickness</em> berkala.</li>
    <li>Rumus ketebalan rata-rata efektif ($t_{\text{am}}$) pada evaluasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variasi tebal: simpangan standar pengukuran rendah dan rasio $t_{\text{min\_ukur}}/t_{\text{rata}} \ge 0,85$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur ketebalan pada kisi teratur (<em>grid</em>). (2) Hitung nilai rata-rata dan minimum lokal. (3) Bandingkan terhadap <em>t_min</em> desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Enam titik <em>UT</em> pada satu <em>shell</em> memberi hasil <code>10,2; 10,4; 10,3; 10,1; 10,5; 10,3 mm</code>. Rata-rata = <code>10,3 mm</code>, minimum = <code>10,1 mm</code>, rasio <code>10,1/10,3 ≈ 0,98</code> (sangat seragam). Latihan: Jika tebal awal <code>12,0 mm</code> dalam <code>5 tahun</code>, berapa laju korosi rata-ratanya? Jawaban: <code>(12,0 - 10,3)/5 = 0,34 mm/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme penipisan merata pada aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 1.F dan menjadi landasan menuju Subbab 2.B. Merujuk API 579-1/ASME FFS-1 (2021) Part 4 dan API 510 (2022) Bagian 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh penipisan bersifat merata padahal terdapat alur erosi dalam di bagian bawah pipa.</p>
</details>
<details>
<summary><h3>B. Korosi Lokal (Localized Metal Loss) dan Pitting</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.B: Menjelaskan risiko tinggi kehilangan logam terpusat dan lubang korosi dalam. Batas: Mekanisme korosi lokal dan <em>pitting</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan risiko tinggi kehilangan logam terpusat dan lubang korosi dalam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik: area tipis berukuran kecil dengan sisa ketebalan normal di sekitarnya.</li>
    <li><em>Pitting</em> dalam berpotensi menembus dinding (<em>pinhole leak</em>) meski rata-rata dinding masih tebal.</li>
    <li>Evaluasi terpisah antara kekuatan struktural (<em>burst</em>) dan risiko bocor lokal.</li>
    <li>Kebutuhan <em>UT grid scanning</em> atau <em>radiography</em> profil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman <em>pit</em>: $d_{\text{pit}} = t_{\text{nom}} - t_{\text{min,pit}}$ dan rasio $d_{\text{pit}} / t_{\text{nom}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan <em>scanning NDT</em> pada area rawan <em>deposit/under-deposit</em>. (2) Ukur kedalaman dan diameter tiap <em>pit</em> serta jarak antar-<em>pit</em>. (3) Evaluasi dengan <em>API 579-1 Part 5/6</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa bertebal awal <code>8,0 mm</code> tampak sehat (<code>7,5 mm</code> rata-rata), namun <em>C-scan</em> menemukan <em>pit</em> sedalam <code>3,6 mm</code> (<code>t_tersisa = 4,4 mm</code>). Kehilangan lokal = <code>3,6/8,0 = 45%</code>! Latihan: Jika <em>pit</em> tumbuh dengan laju <code>0,6 mm/thn</code>, berapa tahun sebelum tembus total? Jawaban: <code>4,4 / 0,6 ≈ 7,3 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme korosi lokal dan <em>pitting</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.A dan menjadi landasan menuju Subbab 2.C. Merujuk API 579-1/ASME FFS-1 (2021) Part 5 & 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat hanya angka tebal rata-rata <code>7,5 mm</code> dan membuang pembacaan terendah <code>4,4 mm</code> sebagai 'outlier alat'.</p>
</details>
<details>
<summary><h3>C. Erosi dan Korosi-Erosi (FAC) pada Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.C: Mengenali pola penggerusan dinding pipa akibat partikel padat atau turbulensi aliran dua fasa. Batas: Mekanisme erosi dan <em>FAC</em> pada perpipaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola penggerusan dinding pipa akibat partikel padat atau turbulensi aliran dua fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lokasi utama: <em>elbow</em> radius pendek, <em>T-junction</em>, <em>reducer</em>, hilir katup <em>control</em>.</li>
    <li>Pengaruh tajam kecepatan aliran dan perubahan arah.</li>
    <li>Pengenalan <em>Flow-Accelerated Corrosion</em> (FAC) pada jalur uap basah dan <em>boiler feedwater</em>.</li>
    <li>Batas kecepatan alir (<em>erosional velocity</em>) sesuai praktik industri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan batas erosi (konsep API RP 14E): $v_e = c / \sqrt{\rho}$ (dalam satuan konsisten).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi titik turbulensi tinggi pada gambar isometrik. (2) Lakukan pemindaian <em>UT grid</em> khusus pada sisi luar (<em>extrados</em>) siku. (3) Turunkan kecepatan atau ganti material bila laju erosi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dinding luar siku <em>elbow</em> kehilangan <code>2,4 mm</code> dalam <code>2 tahun</code> (<code>1,2 mm/thn</code>), sementara pipa lurus di sebelahnya hanya kehilangan <code>0,2 mm</code> (<code>0,1 mm/thn</code>). Laju erosi lokal <code>12×</code> lebih cepat. Latihan: Bila sisa tebal di atas <code>t_min</code> tinggal <code>1,8 mm</code>, berapa sisa umur siku tersebut? Jawaban: <code>1,8 / 1,2 = 1,5 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme erosi dan <em>FAC</em> pada perpipaan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.B dan menjadi landasan menuju Subbab 2.D. Merujuk API 570 (2024) Bagian 5 & 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang titik ukur ketebalan di sisi dalam (<em>intrados</em>) siku padahal erosi terbesar terjadi di sisi luar (<em>extrados</em>).</p>
</details>
<details>
<summary><h3>D. Kerusakan Suhu Tinggi, Creep, dan Oksidasi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.D: Mengenali batas suhu di mana baja karbon mulai mengalami deformasi merangkak (<em>creep</em>). Batas: Pengenalan kerusakan suhu tinggi dan <em>creep</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali batas suhu di mana baja karbon mulai mengalami deformasi merangkak (<em>creep</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambang <em>creep</em> baja karbon umumnya di atas <code>370-400 °C</code> dan <em>low-alloy</em> lebih tinggi.</li>
    <li>Ciri visual: pembengkakan pipa (<em>bulging</em>), pengelupasan kerak oksida (<em>scaling</em>), dan retak mikro.</li>
    <li>Dampak besar kenaikan suhu <code>15-25 °C</code> yang memangkas umur <em>creep</em> hingga separuhnya.</li>
    <li>Kebutuhan pengukuran diameter/lingkar (<em>creep strapping</em>) dan replika metalografi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis: kenaikan <code>15 °C</code> di zona <em>creep</em> sering memangkas umur sisa hingga <code>~50%</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pantau suhu permukaan menggunakan <em>thermography</em> atau <em>tube skin thermocouple</em>. (2) Ukur pembengkakan diameter pipa pemanas secara berkala. (3) Eskalasi ke evaluasi <em>API 579-1 Part 10</em> bila terdeteksi <em>creep</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tabung <em>heater</em> yang dirancang untuk umur <code>100.000 jam</code> (<code>11,4 tahun</code>) pada <code>520 °C</code> mengalami <em>overheating</em> lokal hingga <code>535 °C</code> (<code>+15 °C</code>), memangkas umur sisa menjadi sekitar <code>50.000 jam</code> (<code>5,7 tahun</code>). Latihan: Berapa tahun umur yang hilang akibat kenaikan <code>15 °C</code> tersebut? Jawaban: <code>11,4 - 5,7 = 5,7 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan kerusakan suhu tinggi dan <em>creep</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.C dan menjadi landasan menuju Subbab 2.E. Merujuk API 579-1/ASME FFS-1 (2021) Part 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memantau tabung <em>furnace</em> hanya dengan <em>UT thickness</em> tanpa mengecek suhu kulit dan pembengkakan diameter.</p>
</details>
<details>
<summary><h3>E. Retak Lelah (Fatigue), Getaran, dan Kerusakan Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.E: Mengenali kegagalan non-penipisan akibat beban siklik atau interaksi fluida korosif. Batas: Mekanisme retak lelah dan getaran pada perpipaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kegagalan non-penipisan akibat beban siklik atau interaksi fluida korosif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Vibration fatigue</em> sering menyerang <em>small-bore piping</em> (<code>&lt;= 2 inch</code>) di dekat pompa/kompresor.</li>
    <li><em>Thermal fatigue</em> akibat siklus panas-dingin cepat pada <em>nozzle</em>.</li>
    <li>Retak lingkungan (<em>SCC, HIC</em>) pada sambungan las tanpa <em>PWHT</em>.</li>
    <li>Pentingnya penguatan penyangga (<em>bracing</em>) dan uji deteksi retak (<em>WFMT/PAUT</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kegagalan sambungan cabang kecil: sebagian besar bocor <em>piping</em> kelelahan terjadi pada cabang <code>&lt;= DN50</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa getaran tinggi pada sambungan <em>small-bore</em> dan <em>vent/drain</em>. (2) Tambahkan <em>gusset/brace</em> pada cabang bergetar. (3) Uji las rawan dengan <em>MT/PT/PAUT</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>20</code> kejadian kebocoran pipa di unit kompresor dalam 5 tahun, <code>14</code> terjadi pada <em>small-bore drain</em> (<code>14/20 = 70%</code>) akibat <em>vibration fatigue</em>. Latihan: Bila program <em>bracing</em> memangkas kasus ini sebesar <code>80%</code>, berapa kasus yang tersisa? Jawaban: <code>14 × (1 - 0,80) = 2,8</code> (~<code>3</code> kasus).</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme retak lelah dan getaran pada perpipaan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.D dan menjadi landasan menuju Subbab 3.A. Merujuk API 570 (2024) Bagian 5.5 & 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pipa <em>drain</em> kecil tanpa penyangga bergetar keras di samping <em>discharge</em> kompresor.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Laju Korosi, CML, dan Perhitungan Ketebalan Minimum</h2></summary>
<p><strong>Catatan:</strong> Bab 3 mencakup 5 subbab (A s.d. E) dengan fokus pada Laju Korosi, CML, dan Perhitungan Ketebalan Minimum: Menghitung <code>t_min</code> untuk <em>cylindrical shell</em> dan <em>ellipsoidal head</em> bertekanan internal hingga Menentukan tekanan kerja maksimum baru apabila aset dibiarkan menipis di bawah desain awal.</p>
<details>
<summary><h3>A. Menghitung Ketebalan Minimum Bejana Tekan (ASME Sec. VIII Div. 1)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.A: Menghitung <code>t_min</code> untuk <em>cylindrical shell</em> dan <em>ellipsoidal head</em> bertekanan internal. Batas: Rumus dasar <code>t_min</code> bejana tekan bertekanan dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung <code>t_min</code> untuk <em>cylindrical shell</em> dan <em>ellipsoidal head</em> bertekanan internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus silinder (<em>circumferential stress</em>): $t = \frac{PR}{SE - 0,6P}$.</li>
    <li>Rumus <em>2:1 ellipsoidal head</em>: $t = \frac{PD}{2SE - 0,2P}$.</li>
    <li>Makna variabel: $P$ tekanan desain, $R$ jari-jari dalam, $S$ tegangan izin, $E$ efisiensi las.</li>
    <li>Syarat validitas: dinding tipis ($t \le 0,5R$ atau $P \le 0,385SE$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{min,shell}} = \frac{P R}{S E - 0,6 P}$ (semua satuan konsisten, misalnya <code>MPa</code> dan <code>mm</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil <code>P</code>, <code>R</code>, <code>S</code>, <code>E</code> dari <em>U-1 form</em> atau <em>datasheet</em>. (2) Substitusi ke rumus dengan satuan konsisten. (3) Tambahkan <em>corrosion allowance</em> bila menghitung tebal awal desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana silinder: <code>P = 1,5 MPa</code>, <code>R = 600 mm</code>, <code>S = 138 MPa</code>, <code>E = 1,0</code>. Pembilang = <code>1,5 × 600 = 900</code>. Penyebut = <code>138 × 1,0 - 0,6 × 1,5 = 137,1</code>. Maka <code>t_min = 900 / 137,1 ≈ 6,56 mm</code>. Latihan: Jika efisiensi las turun menjadi <code>E = 0,85</code>, berapa <code>t_min</code>-nya? Jawaban: <code>900 / (117,3 - 0,9) = 900 / 116,4 ≈ 7,73 mm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus dasar <code>t_min</code> bejana tekan bertekanan dalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 2.E dan menjadi landasan menuju Subbab 3.B. Merujuk API 510 (2022) Bagian 7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai diameter luar/dalam tertukar atau lupa memasukkan faktor efisiensi sambungan las <code>E</code>.</p>
</details>
<details>
<summary><h3>B. Menghitung Ketebalan Minimum Perpipaan (ASME B31.3)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.B: Menghitung <code>t_min</code> pipa lurus berdasarkan tekanan dalam dan faktor <em>Y</em> suhu. Batas: Perhitungan <code>t_min</code> pipa proses sesuai ASME B31.3 / API 570.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung <code>t_min</code> pipa lurus berdasarkan tekanan dalam dan faktor <em>Y</em> suhu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dasar: $t_m = \frac{P D}{2(SEW + PY)}$.</li>
    <li>Makna variabel: $D$ diameter luar, $W$ faktor reduksi las suhu tinggi, $Y$ koefisien (lazim <code>0,4</code> untuk baja feritik <code>&lt; 482 °C</code>).</li>
    <li>Batas minimum struktural (<em>structural minimum thickness</em>) untuk mencegah tekuk mekanik.</li>
    <li>Perbedaan antara ketebalan nominal jadwal pipa (<em>schedule</em>) dan ketebalan terjamin (<em>87,5%</em> toleransi pabrik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{min,pipa}} = \frac{P D}{2(S E W + P Y)}$ (satuan konsisten <code>MPa</code> dan <code>mm</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil <code>P</code>, <code>D</code> (OD), <code>S</code>, <code>E</code>, <code>W</code>, <code>Y</code>. (2) Hitung tebal tekanan <code>t</code>. (3) Bandingkan dengan batas <em>structural minimum</em> pipa dan pilih yang lebih besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa <code>DN150</code> (<code>D = 168,3 mm</code>), <code>P = 2,0 MPa</code>, <code>S = 138 MPa</code>, <code>E = 1,0</code>, <code>W = 1,0</code>, <code>Y = 0,4</code>. Pembilang = <code>2,0 × 168,3 = 336,6</code>. Penyebut = <code>2 × (138 + 0,8) = 277,6</code>. <code>t_min = 336,6 / 277,6 ≈ 1,21 mm</code>. (Catatan: secara struktural sering dipasang batas minimum lebih tinggi, misal <code>2,8 mm</code>). Latihan: Berapa tebal terjamin pipa <code>Sch 40</code> baru (<code>7,11 mm</code>) setelah toleransi pabrik <code>12,5%</code>? Jawaban: <code>0,875 × 7,11 ≈ 6,22 mm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan <code>t_min</code> pipa proses sesuai ASME B31.3 / API 570.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.A dan menjadi landasan menuju Subbab 3.C. Merujuk API 570 (2024) Bagian 7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai tebal katalog <code>7,11 mm</code> sebagai tebal awal tanpa memperhitungkan toleransi manufaktur <code>12,5%</code>.</p>
</details>
<details>
<summary><h3>C. Menghitung Laju Korosi Jangka Panjang, Pendek, dan Statistik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.C: Mengolah rangkaian data <em>UT</em> menjadi laju korosi yang akurat dan konservatif. Batas: Perhitungan laju korosi dari data historis <em>UT</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengolah rangkaian data <em>UT</em> menjadi laju korosi yang akurat dan konservatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$r_{\text{long}}$: dari <em>baseline</em> awal ke pembacaan terbaru.</li>
    <li>$r_{\text{short}}$: dari pembacaan sebelumnya ke terbaru.</li>
    <li>Kapan menggunakan laju statistik (95th percentile) untuk grup pipa panjang.</li>
    <li>Memilih nilai paling konservatif bila tren memperlihatkan percepatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{long}} = \frac{t_0 - t_n}{T_n - T_0}$ dan $r_{\text{short}} = \frac{t_{n-1} - t_n}{T_n - T_{n-1}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa konsistensi lokasi <em>CML</em>. (2) Hitung <code>r_long</code> dan <code>r_short</code>. (3) Abaikan noise negatif kecil (<code>&lt; 0,1 mm</code>) akibat toleransi alat ukur <em>UT</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data <em>CML-04</em>: <code>10,0 mm</code> (2016), <code>9,2 mm</code> (2021), <code>7,7 mm</code> (2026). <code>r_long = (10,0 - 7,7)/10 = 0,23 mm/thn</code>; <code>r_short = (9,2 - 7,7)/5 = 0,30 mm/thn</code>. Kenaikan laju = <code>(0,30 - 0,23)/0,23 ≈ +30,4%</code>, sehingga <code>0,30 mm/thn</code> dipakai untuk <em>RL</em>. Latihan: Jika <code>t_min = 5,3 mm</code>, berapa <code>RL</code>-nya? Jawaban: <code>(7,7 - 5,3)/0,30 = 8,0 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan laju korosi dari data historis <em>UT</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.B dan menjadi landasan menuju Subbab 3.D. Merujuk API 510 (2022) Bagian 7.1 dan API 570 (2024) Bagian 7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghasilkan laju korosi 'negatif' palsu lalu menganggap pipa sedang menebal sendiri.</p>
</details>
<details>
<summary><h3>D. Menghitung Sisa Umur (RL) dan Interval Inspeksi Kode</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.D: Mengonversi laju korosi menjadi jadwal inspeksi maksimum menurut <em>API 510/570</em>. Batas: Penentuan interval inspeksi standar kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi laju korosi menjadi jadwal inspeksi maksimum menurut <em>API 510/570</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus sisa umur <em>RL</em> = <code>(t_actual - t_min) / r_korosi</code>.</li>
    <li>Aturan kode <code>API 510</code> (bejana): interval internal maks = <code>min(0,5 × RL, 10 tahun)</code>.</li>
    <li>Aturan kode <code>API 570</code> (pipa Kelas 1): interval maks = <code>min(0,5 × RL, 5 tahun)</code>.</li>
    <li>Penerapan inspeksi lebih ketat saat <code>RL &lt; 4 tahun</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{next,510}} = \min(0{,}5 \times RL, 10\text{ thn})$ dan $T_{\text{next,570-C1}} = \min(0{,}5 \times RL, 5\text{ thn})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung <code>RL</code> tiap titik <em>CML</em> dalam satu sirkuit. (2) Ambil <code>RL</code> terkecil sebagai pengendali (<em>governing</em>). (3) Terapkan batas setengah <em>RL</em> dan batas maksimum kelas kode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu pipa Kelas 1 memiliki <code>RL</code> terendah <code>7,0 tahun</code>. Setengah <em>RL</em> = <code>3,5 tahun</code>. Karena <code>3,5 &lt; 5</code>, interval wajib adalah <code>3,5 tahun</code>. Jika <code>RL</code> adalah <code>14 tahun</code>, <code>0,5 × 14 = 7 tahun</code>, namun dibatasi kode Kelas 1 menjadi <code>5 tahun</code>. Latihan: Jika <code>RL = 3,0 tahun</code>, berapa interval setengah <em>RL</em>-nya? Jawaban: <code>1,5 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan interval inspeksi standar kode.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.C dan menjadi landasan menuju Subbab 3.E. Merujuk API 510 (2022) Bagian 6.5 dan API 570 (2024) Bagian 6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata <em>RL</em> seluruh sirkuit pipa alih-alih titik <em>CML</em> terlemah.</p>
</details>
<details>
<summary><h3>E. Menghitung Ulang MAWP Saat Kondisi Terkorosi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.E: Menentukan tekanan kerja maksimum baru apabila aset dibiarkan menipis di bawah desain awal. Batas: Perhitungan <em>MAWP</em> kondisi terkorosi sesuai API 510.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tekanan kerja maksimum baru apabila aset dibiarkan menipis di bawah desain awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membalik rumus <code>t_min</code> untuk memecahkan variabel $P$ (<em>MAWP</em>).</li>
    <li>Mengurangi <em>thickness</em> terukur dengan <code>2 × kehilangan korosi ekspektasi</code> hingga inspeksi berikutnya.</li>
    <li>Menyesuaikan ulang pengaturan <em>safety valve</em> (<em>PSV</em>) bila <em>MAWP</em> diturunkan.</li>
    <li>Pencatatan resmi <em>derating</em> pada <em>nameplate</em> atau dokumen <em>rerating</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$MAWP = \frac{S E t_{\text{proj}}}{R + 0,6 t_{\text{proj}}}$ (untuk <em>cylindrical shell</em> API 510).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Proyeksikan tebal di inspeksi berikutnya: $t_{\text{proj}} = t_{\text{actual}} - 2(r \times T_{\text{next}})$ sesuai syarat kode bila berlaku. (2) Hitung <code>MAWP</code> dengan $t_{\text{proj}}$. (3) Pastikan <code>PSV</code> disetel <code>&lt;= MAWP</code> baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana silinder: <code>S = 138 MPa</code>, <code>E = 1,0</code>, <code>R = 600 mm</code>, <code>t_proj = 6,0 mm</code>. Pembilang = <code>138 × 1,0 × 6,0 = 828</code>. Penyebut = <code>600 + 0,6 × 6,0 = 603,6</code>. <code>MAWP = 828 / 603,6 ≈ 1,37 MPa</code>. Latihan: Jika <code>PSV</code> lama masih disetel pada <code>1,50 MPa</code>, apa yang wajib dilakukan? Jawaban: Setel ulang <code>PSV &lt;= 1,37 MPa</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan <em>MAWP</em> kondisi terkorosi sesuai API 510.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.D dan menjadi landasan menuju Subbab 4.A. Merujuk API 510 (2022) Bagian 7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan <em>MAWP</em> di atas kertas namun membiarkan <em>set pressure</em> katup pengaman (<em>PSV</em>) tetap pada nilai lama yang lebih tinggi.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Dokumentasi Inspeksi, Riwayat Aset, dan Pengukuran Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mencakup 5 subbab (A s.d. E) dengan fokus pada Dokumentasi Inspeksi, Riwayat Aset, dan Pengukuran Lapangan: Menghimpun seluruh dokumen dasar konstruksi hingga laporan inspeksi terkini di satu tempat hingga Menjamin keselamatan kerja, akses, dan kesiapan alat sebelum teknisi turun ke lokasi.</p>
<details>
<summary><h3>A. Membangun Dossier Teknis Aset Statik (Equipment File)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.A: Menghimpun seluruh dokumen dasar konstruksi hingga laporan inspeksi terkini di satu tempat. Batas: Standar berkas riwayat aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghimpun seluruh dokumen dasar konstruksi hingga laporan inspeksi terkini di satu tempat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dokumen awal: <em>U-1 form</em> / sertifikat pabrik, gambar <em>as-built</em>, kalkulasi desain, laporan <em>hydrotest</em>.</li>
    <li>Dokumen operasi: riwayat <em>process upset</em>, <em>MOC</em>, daftar <em>IOW</em>.</li>
    <li>Dokumen inspeksi: gambar isometrik <em>CML</em>, tren ketebalan, laporan <em>NDT</em>, foto.</li>
    <li>Dokumen perbaikan: <em>WPS/PQR</em>, catatan <em>PWHT</em>, hasil <em>re-inspection</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kelengkapan <em>dossier</em>: <code>(Jumlah dokumen tersedia / Jumlah wajib) × 100%</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Audit kelengkapan dokumen tiap aset kritis. (2) Digitalisasi dokumen kertas lama menjadi <em>PDF searchable</em>. (3) Tautkan ke nomor <em>Asset Tag</em> di <em>IDMS</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu unit memiliki <code>20</code> bejana tekan; masing-masing butuh <code>6</code> dokumen wajib (<code>120</code> dokumen). Jika <code>108</code> dokumen sudah lengkap digital, kelengkapan = <code>108/120 = 90%</code>. Latihan: Berapa dokumen yang perlu dilengkapi dari arsip? Jawaban: <code>120 - 108 = 12 dokumen</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar berkas riwayat aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 3.E dan menjadi landasan menuju Subbab 4.B. Merujuk API 510 (2022) Bagian 7.8 dan API 570 (2024) Bagian 7.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyimpan laporan perbaikan las lama sehingga saat inspeksi berikutnya asal-usul tambalan tidak diketahui.</p>
</details>
<details>
<summary><h3>B. Penandaan Gambar Isometrik dan Pengambilan Data CML yang Konsisten</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.B: Memastikan pengukuran ketebalan tahun ini berada persis di titik yang sama dengan 5 tahun lalu. Batas: Prosedur konsistensi pengambilan titik <em>CML</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan pengukuran ketebalan tahun ini berada persis di titik yang sama dengan 5 tahun lalu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penomoran unik tiap titik <em>CML</em> pada gambar isometrik (contoh: <code>P-101-01A/B/C/D</code> sesuai arah jam).</li>
    <li>Penandaan fisik dengan cat tahan suhu atau pelat <em>tag</em> pada insulasi.</li>
    <li>Pengambilan 4 kuadran (<code>12, 3, 6, 9</code>) pada siku dan <em>horizontal pipe</em> (bagian bawah paling rawan air).</li>
    <li>Pencatatan posisi foto referensi untuk inspektor berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan posisi: pergeseran titik ukur <code>&gt; 50 mm</code> pada area erosi dapat memalsukan tren korosi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bawa gambar isometrik terbaru saat turun ke lapangan. (2) Bersihkan cat lepas/karat di titik <em>CML</em>. (3) Catat nilai minimum dari pemindaian area kecil di sekitar titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>piping circuit</em> berisi <code>15</code> <em>elbow</em> yang masing-masing diukur pada <code>4</code> kuadran (<code>15 × 4 = 60</code> titik) ditambah <code>20</code> titik lurus (<code>80</code> titik total). Porsi titik pada siku = <code>60/80 = 75%</code>. Latihan: Bila <code>1</code> inspektor mengukur <code>20</code> titik/jam, berapa jam untuk menyelesaikan satu sirkuit? Jawaban: <code>80 / 20 = 4 jam</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur konsistensi pengambilan titik <em>CML</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.A dan menjadi landasan menuju Subbab 4.C. Merujuk API 570 (2024) Bagian 5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur di titik berbeda setiap tahun sehingga hasil <em>UT</em> berfluktuasi naik turun tanpa arti.</p>
</details>
<details>
<summary><h3>C. Mengatasi Kesalahan Pengukuran UT Akibat Cat, Suhu, dan Kerak</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.C: Menjaga akurasi ketebalan dinding saat mengukur melalui lapisan cat atau pipa panas. Batas: Kendali mutu pengukuran <em>UT</em> lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga akurasi ketebalan dinding saat mengukur melalui lapisan cat atau pipa panas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan <em>multiple-echo UT</em> untuk mengabaikan ketebalan lapisan cat.</li>
    <li>Koreksi kecepatan suara pada baja panas (<code>+1%</code> tebal semu setiap kenaikan ~<code>55 °C</code> tanpa kompensasi).</li>
    <li>Penggunaan <em>high-temperature couplant</em> di atas <code>100 °C</code>.</li>
    <li>Kalibrasi blok tangga (<em>step wedge</em>) sebelum dan sesudah sesi kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat suhu perkiraan: <code>Δt/t ≈ +0,01</code> per <code>55 °C</code> di atas suhu kalibrasi jika tidak dikompensasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Catat suhu permukaan pipa saat pengukuran. (2) Pilih mode <em>echo-to-echo</em> bila ada cat tipis. (3) Lakukan verifikasi kalibrasi di awal dan akhir shift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa bersuhu <code>220 °C</code> (<code>+195 °C</code> di atas kalibrasi <code>25 °C</code>) diukur terbaca <code>10,35 mm</code>. Faktor koreksi suhu ≈ <code>195/55 × 1% ≈ 3,5%</code> lebih tinggi. Tebal sebenarnya ≈ <code>10,35 / 1,035 = 10,00 mm</code> (selisih <code>0,35 mm</code>). Latihan: Bila laju korosi <code>0,35 mm/thn</code>, berapa tahun kesalahan sisa umur akibat lupa koreksi suhu? Jawaban: <code>1,0 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kendali mutu pengukuran <em>UT</em> lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.B dan menjadi landasan menuju Subbab 4.D. Merujuk API 510 (2022) Bagian 5.7 dan API 570 (2024) Bagian 5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur pipa <code>200 °C</code> memakai <em>probe</em> suhu ruang sehingga bacaan membengkak dan menutupi penipisan nyata.</p>
</details>
<details>
<summary><h3>D. Menyiapkan Laporan Inspeksi yang Siap Diaudit</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.D: Memastikan laporan lapangan memuat fakta, ukuran, foto, kesimpulan, dan tenggat inspeksi berikutnya. Batas: Standar kualitas pelaporan inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan laporan lapangan memuat fakta, ukuran, foto, kesimpulan, dan tenggat inspeksi berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas lengkap: <em>Asset Tag</em>, kode acuan, tanggal, nama & nomor sertifikat inspektor.</li>
    <li>Ringkasan temuan: perbandingan <code>t_actual</code> vs <code>t_min</code>, <em>RL</em>, dan <em>MAWP</em>.</li>
    <li>Foto jelas berskala untuk setiap cacat atau area perbaikan.</li>
    <li>Rekomendasi tindakan tegas dan <em>next inspection due date</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan laporan: <code>8/8</code> blok informasi wajib terisi sebelum tanda tangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan templat laporan baku per kode (<code>API 510/570/653</code>). (2) Lampirkan tabel <em>UT</em> dan foto beranotasi. (3) Verifikasi ulang angka <em>RL</em> dan <em>due date</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>50</code> laporan yang diperiksa <em>Chief Inspector</em>, <code>45</code> lengkap pada pengajuan pertama (<code>90%</code>) dan <code>5</code> dikembalikan karena kurang foto atau lupa mencantumkan <em>next due date</em>. Latihan: Bila koreksi memakan <code>1 jam/laporan</code>, berapa total waktu kerja ulang? Jawaban: <code>5 × 1 = 5 jam</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar kualitas pelaporan inspeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.C dan menjadi landasan menuju Subbab 4.E. Merujuk API 510 (2022) Bagian 7.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kesimpulan 'kondisi baik' tanpa mencantumkan angka <code>t_actual</code>, <code>t_min</code>, dan tanggal inspeksi berikutnya.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Sebelum Melaksanakan Inspeksi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.E: Menjamin keselamatan kerja, akses, dan kesiapan alat sebelum teknisi turun ke lokasi. Batas: Persiapan teknis dan K3 sebelum inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin keselamatan kerja, akses, dan kesiapan alat sebelum teknisi turun ke lokasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Izin kerja (<em>PTW</em>), <em>LOTO</em>, dan uji gas (<em>confined space</em> untuk internal).</li>
    <li>Akses aman: <em>scaffolding</em>, pencahayaan, dan pembersihan permukaan.</li>
    <li>Kesiapan <em>NDT</em>: sertifikasi alat, kalibrasi, <em>couplant</em>, dan gambar <em>CML</em>.</li>
    <li>Persetujuan cakupan inspeksi dengan tim operasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan kerja: <code>100%</code> syarat K3 dan akses wajib selesai sebelum <em>confined space entry</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tinjau gambar <em>CML</em> dan riwayat cacat hari sebelumnya. (2) Verifikasi izin kerja dan uji gas di lokasi. (3) Lakukan kalibrasi alat sebelum mulai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu <em>turnaround</em> menjadwalkan <code>10</code> inspeksi internal bejana; <code>8</code> selesai pembersihan/uji gas tepat waktu (<code>80%</code>), sementara <code>2</code> tertunda <code>4 jam</code>. Latihan: Berapa total jam tunggu tim inspeksi akibat <code>2</code> bejana belum siap? Jawaban: <code>2 × 4 = 8 jam</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan teknis dan K3 sebelum inspeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.D dan menjadi landasan menuju Subbab 5.A. Merujuk API 510 (2022) Bagian 5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Masuk ke bejana tekan tanpa memastikan isolasi <em>blinding</em> terpasang dan kadar oksigen aman.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Inspeksi Bejana Tekan (API 510)</h2></summary>
<p><strong>Catatan:</strong> Bab 5 mencakup 5 subbab (A s.d. E) dengan fokus pada Inspeksi Bejana Tekan (API 510): Membedakan tujuan dan batas frekuensi maksimum tiap jenis inspeksi bejana tekan hingga Memastikan katup pengaman bekerja pada tekanan setel yang tepat sebagai benteng terakhir keselamatan.</p>
<details>
<summary><h3>A. Jenis Inspeksi API 510: Internal, On-Stream, dan Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.A: Membedakan tujuan dan batas frekuensi maksimum tiap jenis inspeksi bejana tekan. Batas: Jadwal dan jenis inspeksi wajib bejana tekan API 510.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tujuan dan batas frekuensi maksimum tiap jenis inspeksi bejana tekan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>External Inspection</em>: visual kondisi cat, insulasi, fondasi, <em>grounding</em>, <em>support</em>; maks tiap <code>5 tahun</code>.</li>
    <li><em>Internal Inspection</em>: pemeriksaan menyeluruh permukaan dalam, las, <em>nozzle</em>, <em>tray</em>; maks tiap <code>min(0,5 RL, 10 thn)</code>.</li>
    <li><em>On-Stream Inspection</em>: pengganti internal dengan <em>NDT</em> eksternal bila syarat kode terpenuhi.</li>
    <li><em>Pressure-Relieving Devices</em> (PSV): inspeksi & kalibrasi berkala sesuai <em>API RP 576</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kode API 510: Eksternal <code>&lt;= 5 tahun</code>; Internal <code>&lt;= 10 tahun</code> (atau <code>0,5 × RL</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih jenis inspeksi sesuai kode dan riwayat korosi. (2) Hitung tanggal jatuh tempo terdekat. (3) Ajukan kajian teknis bila mengganti internal dengan <em>on-stream</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana baru memiliki <em>RL</em> <code>24 tahun</code> (<code>0,5 × RL = 12 tahun</code>). Berdasarkan kode <code>API 510</code>, jadwal internal maksimumnya tetap dibatasi <code>10 tahun</code>, dan jadwal eksternal <code>5 tahun</code>. Latihan: Berapa kali inspeksi eksternal minimal terjadi dalam <code>10 tahun</code>? Jawaban: <code>10 / 5 = 2 kali</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Jadwal dan jenis inspeksi wajib bejana tekan API 510.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 4.E dan menjadi landasan menuju Subbab 5.B. Merujuk API 510 (2022) Bagian 6.4-6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan inspeksi eksternal 5 tahunan karena merasa inspeksi internal baru akan dilakukan di tahun ke-10.</p>
</details>
<details>
<summary><h3>B. Area Kritis Pemeriksaan Bejana Tekan (Nozzle, Head, Las, Skirt)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.B: Menentukan titik paling rawan korosi dan retak pada saat inspeksi bejana tekan. Batas: Titik fokus inspeksi internal bejana tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan titik paling rawan korosi dan retak pada saat inspeksi bejana tekan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertemuan <em>nozzle-to-shell</em> dan leher <em>nozzle</em> (rawan korosi, erosi, dan retak).</li>
    <li><em>Knuckle radius</em> pada <em>torispherical/ellipsoidal head</em> (konsentrasi tegangan tinggi).</li>
    <li>Sambungan las longitudinal dan sirkumferensial serta <em>weld overlay</em>.</li>
    <li>Area kontak <em>skirt/saddle support</em> dan bagian bawah tempat air menggenang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fokus cakupan: prioritaskan pemeriksaan retak pada area konsentrasi tegangan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bersihkan deposit pada area las dan dasar bejana. (2) Lakukan <em>visual</em> + <em>UT/WFMT</em> pada <em>nozzle</em>, <em>knuckle</em>, dan garis batas fasa cair-uap. (3) Dokumentasikan setiap <em>blister</em>, <em>pit</em>, atau <em>crack</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu <em>separator</em> memiliki <code>12</code> <em>nozzle</em>, <code>2</code> <em>head</em>, dan <code>4</code> <em>saddle support</em>. Waktu inspeksi internal <code>6 jam</code> dibagi: <code>2,5 jam</code> <em>nozzle</em>, <code>2 jam</code> las/<em>head</em>, dan <code>1,5 jam</code> <em>support</em>/dasar. Porsi waktu <em>nozzle</em> = <code>2,5/6 × 100% ≈ 41,7%</code>. Latihan: Berapa menit rata-rata per <em>nozzle</em>? Jawaban: <code>150 / 12 = 12,5 menit</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Titik fokus inspeksi internal bejana tekan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.A dan menjadi landasan menuju Subbab 5.C. Merujuk API 510 (2022) Bagian 5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa bagian tengah dinding <em>shell</em> yang mulus sementara mengabaikan <em>nozzle</em> bawah dan area kontak <em>saddle</em>.</p>
</details>
<details>
<summary><h3>C. Evaluasi Penipisan Lokal dan Pitting pada Dinding Bejana</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.C: Menggunakan aturan rata-rata ketebalan API 510 saat terjadi korosi lokal terbatas. Batas: Aturan evaluasi <em>pitting</em> sederhana API 510.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan aturan rata-rata ketebalan API 510 saat terjadi korosi lokal terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep panjang perata-rataan (<em>averaging length</em> $L$): berdasarkan diameter dan <code>t_min</code>.</li>
    <li>Penggunaan tebal rata-rata sepanjang $L$ asalkan ketebalan terkecil masih di atas batas aman tertentu.</li>
    <li>Aturan <em>widely scattered pits</em> API 510 yang dapat diabaikan bila memenuhi batas kedalaman dan jarak.</li>
    <li>Eskalasi ke <em>API 579-1</em> bila area tipis melebihi batas aturan sederhana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat <em>scattered pits</em> API 510: kedalaman sisa <code>&gt;= 0,5 × t_min</code> dan luas total tidak melebihi batas kode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur diameter dan kedalaman tiap <em>pit</em> serta jarak antar-<em>pit</em>. (2) Uji terhadap tiga syarat <em>scattered pits</em> API 510. (3) Jika tidak memenuhi, lanjutkan ke <em>FFS Part 6</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bejana dengan <code>t_min = 10,0 mm</code>, ditemukan <em>pit</em> tunggal sedalam <code>4,0 mm</code> (tebal sisa <code>6,0 mm</code>). Karena <code>6,0 mm &gt;= 0,5 × 10,0 = 5,0 mm</code>, syarat kedalaman masih terpenuhi; lanjutkan cek luas dan jarak. Latihan: Bila tebal sisa hanya <code>4,5 mm</code>, apakah lolos syarat <code>0,5 × t_min</code>? Jawaban: Tidak (<code>4,5 &lt; 5,0 mm</code>, wajib perbaikan atau <em>FFS</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan evaluasi <em>pitting</em> sederhana API 510.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.B dan menjadi landasan menuju Subbab 5.D. Merujuk API 510 (2022) Bagian 7.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan <em>pit</em> dalam hanya karena luasnya kecil padahal tebal sisanya sudah di bawah <code>0,5 × t_min</code>.</p>
</details>
<details>
<summary><h3>D. Perbaikan, Alterasi, dan Rerating Bejana Tekan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.D: Membedakan perbaikan biasa (<em>repair</em>), perubahan desain (<em>alteration</em>), dan perubahan tekanan/suhu (<em>rerating</em>). Batas: Pengelolaan <em>repair, alteration, dan rerating</em> API 510.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan perbaikan biasa (<em>repair</em>), perubahan desain (<em>alteration</em>), dan perubahan tekanan/suhu (<em>rerating</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Repair</em>: mengembalikan bejana ke kondisi aman sesuai desain asli (misalnya <em>weld build-up</em> atau ganti pelat).</li>
    <li><em>Alteration</em>: perubahan fisik yang memengaruhi kemampuan menahan tekanan (misalnya tambah <em>nozzle</em> besar).</li>
    <li><em>Rerating</em>: mengubah <em>MAWP</em> atau suhu desain (naik atau turun).</li>
    <li>Kewajiban <em>PWHT</em> / uji tekanan (<em>hydrotest</em>) atau <em>alternative NDE</em> sesuai persetujuan <em>AI</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki verifikasi: <code>Alteration &amp; Rerating</code> wajib menyertakan kalkulasi ulang desain dan pengesahan <em>Engineer + AI</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Klasifikasikan jenis pekerjaan (<em>repair/alteration/rerating</em>). (2) Siapkan prosedur las teruji (<em>WPS/PQR</em>). (3) Lakukan <em>NDE</em> dan <em>pressure test</em> sesuai kode setelah selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pekerjaan <em>rerating</em> menurunkan <em>MAWP</em> dari <code>20 bar</code> ke <code>16 bar</code> (turun <code>20%</code>) agar bejana yang menipis tetap aman selama <code>4 tahun</code> lagi. Setelan <code>PSV</code> wajib disesuaikan ke <code>&lt;= 16 bar</code>. Latihan: Jika biaya <em>rerating</em> + setel ulang <code>PSV</code> adalah <code>Rp25 juta</code> dibanding ganti bejana baru <code>Rp1,2 miliar</code>, berapa persen biayanya? Jawaban: <code>25/1.200 × 100% ≈ 2,1%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan <em>repair, alteration, dan rerating</em> API 510.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.C dan menjadi landasan menuju Subbab 5.E. Merujuk API 510 (2022) Bagian 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah <em>nozzle</em> baru pada <em>shell</em> bejana tekan dan menyebutnya 'perbaikan kecil' tanpa kalkulasi <em>reinforcement</em>.</p>
</details>
<details>
<summary><h3>E. Inspeksi dan Kalibrasi Pressure-Relieving Devices (PSV)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.E: Memastikan katup pengaman bekerja pada tekanan setel yang tepat sebagai benteng terakhir keselamatan. Batas: Inspeksi dan uji katup pengaman terkait bejana tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan katup pengaman bekerja pada tekanan setel yang tepat sebagai benteng terakhir keselamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan <em>PSV</em> dengan keselamatan bejana (<em>API 510</em>) dan <em>API RP 576</em>.</li>
    <li>Pemeriksaan pra-uji (<em>as-found pop test</em>) untuk melihat apakah katup lengket (<em>stuck</em>) atau meleset.</li>
    <li>Penentuan interval kalibrasi berdasarkan kondisi fluida (bersih vs <em>fouling</em>/korosif).</li>
    <li>Pemasangan segel pengaman setelah pengujian lulus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi <em>set pressure</em>: lazimnya <code>±3%</code> (untuk <code>PSV &gt; 4,8 bar</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lepas <em>PSV</em> saat <em>shutdown</em> (atau pasang <em>isolation/spare</em>). (2) Lakukan <em>as-found test</em> dan catat hasilnya. (3) Bersihkan, <em>lapping</em>, kalibrasi ulang, dan pasang segel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>PSV</em> bertekanan setel <code>20,0 bar</code>, batas toleransi <code>±3%</code> adalah <code>19,4 - 20,6 bar</code>. Jika <em>as-found test</em> terbuka pada <code>21,4 bar</code>, deviasinya <code>+1,4 bar</code> (<code>+7,0%</code>, gagal uji). Latihan: Berapa batas toleransi bawah untuk <em>PSV</em> setel <code>10,0 bar</code>? Jawaban: <code>10,0 × 0,97 = 9,7 bar</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Inspeksi dan uji katup pengaman terkait bejana tekan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.D dan menjadi landasan menuju Subbab 6.A. Merujuk API 510 (2022) Bagian 6.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membongkar dan membersihkan <em>PSV</em> sebelum menjalankan <em>as-found test</em> sehingga kehilangan data kegagalan.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Inspeksi Perpipaan Proses (API 570)</h2></summary>
<p><strong>Catatan:</strong> Bab 6 mencakup 5 subbab (A s.d. E) dengan fokus pada Inspeksi Perpipaan Proses (API 570): Mengelompokkan jalur pipa proses agar frekuensi inspeksi sesuai tingkat bahayanya hingga Memilih metode perbaikan yang sah secara kode untuk kebocoran atau penipisan lokal pipa.</p>
<details>
<summary><h3>A. Klasifikasi Pipa Kelas 1, 2, 3, dan 4 Berdasarkan Risiko</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.A: Mengelompokkan jalur pipa proses agar frekuensi inspeksi sesuai tingkat bahayanya. Batas: Klasifikasi dan interval kode pipa API 570.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan jalur pipa proses agar frekuensi inspeksi sesuai tingkat bahayanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Class 1</em>: layanan paling berbahaya (mudah meledak, beracun, atau fatal tinggi).</li>
    <li><em>Class 2</em>: mayoritas pipa proses standar di kilang/pabrik kimia.</li>
    <li><em>Class 3</em>: pipa mudah terbakar namun tidak menguap/jauh dari sumber bahaya utama.</li>
    <li><em>Class 4</em>: utilitas bertekanan rendah dan tidak berbahaya (air, udara, uap rendah).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval kode <em>API 570</em> (<code>UT</code>/Visual): Kelas 1 (<code>5 / 5 thn</code>), Kelas 2 (<code>10 / 5 thn</code>), Kelas 3 (<code>10 / 10 thn</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Klasifikasikan tiap <em>piping circuit</em> menurut sifat fluida dan lokasi. (2) Tetapkan jadwal inspeksi sesuai kelas tertinggi bila fluida campuran. (3) Tinjau ulang kelas bila ada perubahan proses.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>200</code> sirkuit pipa, terdapat <code>30</code> Kelas 1 (<code>15%</code>), <code>110</code> Kelas 2 (<code>55%</code>), <code>40</code> Kelas 3 (<code>20%</code>), dan <code>20</code> Kelas 4 (<code>10%</code>). Inspeksi <em>UT</em> Kelas 1 dilakukan tiap <code>5 tahun</code>, sedangkan Kelas 2-3 tiap <code>10 tahun</code>. Latihan: Dalam siklus <code>10 tahun</code>, berapa kali <code>30</code> sirkuit Kelas 1 diinspeksi <em>UT</em>? Jawaban: <code>30 × (10/5) = 60 kali</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi dan interval kode pipa API 570.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 5.E dan menjadi landasan menuju Subbab 6.B. Merujuk API 570 (2024) Bagian 6.3-6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pipa gas H2S ke dalam Kelas 4 karena ukurannya kecil.</p>
</details>
<details>
<summary><h3>B. Area Prioritas Khusus API 570: Injection Point dan Dead-Leg</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.B: Memusatkan inspeksi pada titik pencampuran bahan kimia dan cabang buntu berisiko tinggi. Batas: Pengawasan titik khusus <em>API 570</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memusatkan inspeksi pada titik pencampuran bahan kimia dan cabang buntu berisiko tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Injection Point</em>: area masuknya air, inhibitor, atau aditif (turbulensi dan korosi lokal sangat tinggi).</li>
    <li>Batas zona <em>injection point</em>: <code>3× diameter</code> ke hulu (atau <code>12 inch</code>) hingga perubahan arah kedua / <code>25 ft</code> ke hilir.</li>
    <li><em>Dead-Leg</em>: cabang pipa yang jarang/tidak dialiri sehingga menumpuk air, sedimen, dan produk korosi.</li>
    <li>Rekomendasi jangka panjang: potong/hilangkan <em>dead-leg</em> yang tidak terpakai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan jarak <em>injection point</em>: <code>3D</code> hulu hingga <code>25 ft</code> (<code>7,6 m</code>) atau siku kedua hilir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Inventarisasi seluruh <em>injection point</em> dan <em>dead-leg</em> pada <em>P&ID</em>. (2) Lakukan pemindaian <em>UT/RT</em> lebih rapat di zona tersebut. (3) Tandai <em>dead-leg</em> tidak aktif untuk eliminasi saat <em>turnaround</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pipa <code>DN200</code> (<code>D = 200 mm</code>), batas hulu zona <em>injection point</em> adalah <code>3 × 200 = 600 mm</code> (pakai <code>max(600, 300) = 600 mm</code>). Jika ditemukan <code>15</code> <em>dead-leg</em> dan <code>6</code> dapat dipotong permanen saat <em>shutdown</em>, jumlah titik rawan berkurang <code>40%</code>. Latihan: Berapa sisa <em>dead-leg</em> yang harus tetap dipantau? Jawaban: <code>15 - 6 = 9 titik</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengawasan titik khusus <em>API 570</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.A dan menjadi landasan menuju Subbab 6.C. Merujuk API 570 (2024) Bagian 5.5.2-5.5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan titik <em>CML</em> <code>20 meter</code> dari titik injeksi kimia sehingga korosi lokal di zona campur tidak terdeteksi.</p>
</details>
<details>
<summary><h3>C. Inspeksi Penyangga Pipa, CUI, dan Sambungan Flensa/Baut</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.C: Memeriksa elemen eksternal yang sering memicu kebocoran atau kegagalan mekanik pipa. Batas: Inspeksi eksternal elemen pendukung pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa elemen eksternal yang sering memicu kebocoran atau kegagalan mekanik pipa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi <em>pipe support</em>, <em>hanger</em>, dan area kontak <em>pipe-to-support</em> (korosi celah).</li>
    <li>Inspeksi <em>CUI</em> pada pipa berinsulasi di rentang suhu kritis.</li>
    <li>Kesesuaian baut, mur, dan <em>gasket</em> (tanda kebocoran <em>weeping</em> atau baut berkarat parah).</li>
    <li>Pengecekan kelenturan (<em>spring hanger</em>) dan pergeseran termal pipa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas perhatian: <code>pipe shoe</code> terlepas, baut korosi berkurang <code>&gt; 25%</code>, atau <em>jacketing</em> robek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lakukan inspeksi visual berjalan sepanjang <em>pipe rack</em>. (2) Angkat pipa bila aman untuk mengecek area kontak <em>support</em>. (3) Jadwalkan penggantian baut dan perbaikan insulasi segera.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada inspeksi <em>pipe rack</em> <code>500 m</code>, ditemukan <code>20</code> <em>support</em>: <code>16</code> dalam kondisi baik (<code>80%</code>) dan <code>4</code> mengalami korosi celah di titik kontak (<code>20%</code>). Latihan: Jika biaya pemasangan <em>composite wear pad</em> <code>Rp2 juta/titik</code>, berapa biaya perbaikan <code>4</code> <em>support</em> tersebut? Jawaban: <code>4 × 2 = Rp8 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Inspeksi eksternal elemen pendukung pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.B dan menjadi landasan menuju Subbab 6.D. Merujuk API 570 (2024) Bagian 5.5.4-5.5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya fokus pada ketebalan badan pipa sambil membiarkan baut flensa berkarat parah hingga patah.</p>
</details>
<details>
<summary><h3>D. Inspeksi Pipa Tertanam (Buried Piping) dan Proteksi Katodik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.D: Mengelola risiko pipa di bawah tanah yang tidak dapat diperiksa secara visual. Batas: Inspeksi pipa tertanam sesuai API 570.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelola risiko pipa di bawah tanah yang tidak dapat diperiksa secara visual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode tidak langsung: pengukuran potensi proteksi katodik (<em>pipe-to-soil potential</em>) dan <em>holiday survey</em>.</li>
    <li>Penggalian selektif (<em>excavation</em>) di titik risiko tinggi atau perlintasan jalan.</li>
    <li>Interval inspeksi tergantung efektivitas <em>coating</em> dan resistivitas tanah.</li>
    <li>Dokumentasi peta jalur pipa tertanam (<em>as-built</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria proteksi baja karbon tertanam: potensi umumnya lebih negatif dari <code>-850 mV</code> vs <code>Cu/CuSO4</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pantau potensi proteksi katodik secara berkala. (2) Tandai area dengan potensi lemah atau <em>coating</em> rusak. (3) Lakukan penggalian inspeksi (<em>bell-hole</em>) dan <em>UT</em> di titik terburuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran potensi di <code>10</code> titik uji pipa tertanam menemukan <code>8</code> titik di bawah <code>-850 mV</code> (terlindungi) dan <code>2</code> titik hanya <code>-650 mV</code> (kurang terlindungi, <code>20%</code>). Dua titik tersebut diprioritaskan untuk inspeksi galian dan perbaikan <em>rectifier</em>. Latihan: Berapa persen pipa uji yang sudah memenuhi syarat proteksi? Jawaban: <code>8/10 = 80%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Inspeksi pipa tertanam sesuai API 570.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.C dan menjadi landasan menuju Subbab 6.E. Merujuk API 570 (2024) Bagian 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pipa tertanam sepenuhnya karena tidak terlihat dari permukaan tanah.</p>
</details>
<details>
<summary><h3>E. Teknik Perbaikan Sementara vs Permanen Perpipaan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.E: Memilih metode perbaikan yang sah secara kode untuk kebocoran atau penipisan lokal pipa. Batas: Pemilihan metode perbaikan pipa <em>API 570</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode perbaikan yang sah secara kode untuk kebocoran atau penipisan lokal pipa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permanen: potong dan ganti <em>spool</em> pipa (<em>cut-out</em>), <em>weld overlay</em> sesuai prosedur.</li>
    <li>Sementara: <em>welded full encirclement sleeve</em>, <em>engineered leak clamp</em>, atau <em>composite wrap</em> (ASME PCC-2).</li>
    <li>Batas umur perbaikan sementara (umumnya hingga <em>turnaround</em> berikutnya).</li>
    <li>Dokumentasi lokasi perbaikan sementara agar tidak dilupakan selamanya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan kode: perbaikan sementara <em>wajib</em> memiliki tanggal kedaluwarsa dan rencana penggantian permanen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Verifikasi sisa ketebalan di sekitar area perbaikan sebelum mengelas (<em>burn-through check</em>). (2) Gunakan desain <em>clamp/wrap</em> tersertifikasi bila dilakukan <em>on-stream</em>. (3) Jadwalkan penggantian permanen pada <em>turnaround</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya pemasangan <em>composite wrap</em> <em>on-stream</em> <code>Rp25 juta</code> memungkinkan lini beroperasi terus selama <code>18 bulan</code> hingga <em>turnaround</em>, menghindari <em>unplanned shutdown</em> senilai <code>Rp400 juta</code>. Penghematan kotor = <code>Rp375 juta</code>. Latihan: Jika penggantian permanen <em>spool</em> saat <em>turnaround</em> berbiaya <code>Rp40 juta</code>, berapa biaya total gabungan? Jawaban: <code>25 + 40 = Rp65 juta</code> (jauh di bawah <code>Rp400 juta</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan metode perbaikan pipa <em>API 570</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.D dan menjadi landasan menuju Subbab 7.A. Merujuk API 570 (2024) Bagian 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan <em>temporary clamp</em> tetap terpasang selama 10 tahun tanpa pernah dijadwalkan ganti permanen.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Inspeksi Tangki Timbun Atas Tanah (API 653)</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mencakup 5 subbab (A s.d. E) dengan fokus pada Inspeksi Tangki Timbun Atas Tanah (API 653): Menjelaskan interval maksimum inspeksi tangki timbun sesuai kode <em>API 653</em> hingga Memilih metode perbaikan pelat lantai/dinding serta aturan uji air pasca-perbaikan.</p>
<details>
<summary><h3>A. Jenis dan Jadwal Inspeksi Tangki (Rutin, Eksternal, Internal)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.A: Menjelaskan interval maksimum inspeksi tangki timbun sesuai kode <em>API 653</em>. Batas: Jadwal inspeksi tangki timbun <em>API 653</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan interval maksimum inspeksi tangki timbun sesuai kode <em>API 653</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Routine In-Service</em>: visual bulanan kondisi rembesan, <em>shell</em>, fondasi, <em>drain</em>.</li>
    <li><em>External Inspection</em>: tiap <code>min(RCA/4N, 5 tahun)</code> oleh <em>API 653 Inspector</em>.</li>
    <li><em>Internal Inspection</em>: fokus pada pelat dasar (<em>floor</em>), <em>annular plate</em>, <em>shell</em> bawah, atap.</li>
    <li>Perhitungan <em>interval</em> internal berbasis laju korosi pelat dasar dan <em>risk-based</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval eksternal API 653: $T_{\text{ext}} = \min(RCA / (4N), 5\text{ thn})$ (dengan $N$ laju korosi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jadwalkan pemeriksaan visual bulanan oleh operator. (2) Lakukan inspeksi eksternal formal tiap maksimal 5 tahun. (3) Tentukan jadwal internal berdasarkan sisa umur pelat dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki timbun berkapasitas <code>10.000 m³</code> menjalani <code>12</code> inspeksi rutin bulanan, <code>1</code> eksternal per <code>5 tahun</code>, dan <code>1</code> internal per <code>10 tahun</code>. Dalam siklus <code>20 tahun</code>, terjadi <code>240</code> rutin, <code>4</code> eksternal, dan <code>2</code> internal. Latihan: Bila sisa umur pelat dasar <code>12 tahun</code>, berapa interval internal maksimum? Jawaban: <code>12 tahun</code> (tergantung batas kode/regulasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Jadwal inspeksi tangki timbun <em>API 653</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 6.E dan menjadi landasan menuju Subbab 7.B. Merujuk API 653 (2014) Bagian 6.3-6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan inspeksi bulanan area <em>chime</em> (pertemuan <em>shell</em> dan lantai) tempat air hujan paling sering menggenang.</p>
</details>
<details>
<summary><h3>B. Evaluasi Pelat Dinding (Shell) dan Ketebalan Minimum Tangki</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.B: Menghitung tebal minimum <em>course</em> dinding tangki berdasarkan tekanan hidrostatik cairan. Batas: Perhitungan <em>t_min</em> dinding tangki <em>API 653</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tebal minimum <em>course</em> dinding tangki berdasarkan tekanan hidrostatik cairan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus <code>t_min</code> dinding tangki untuk <code>course</code> bawah dan atas.</li>
    <li>Tergantung tinggi cairan ($H$), <em>specific gravity</em> ($G$), diameter ($D$), dan tegangan izin ($S$).</li>
    <li>Batas minimum mutlak <code>2,54 mm</code> (<code>0,10 inch</code>) sesuai kode.</li>
    <li>Koreksi bila tangki tidak pernah diisi penuh (<em>safe fill height</em> diturunkan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{min}} = \frac{4,9 D (H - 0,3) G}{S E}$ (satuan SI: <code>D, H</code> dalam m; <code>S</code> dalam MPa; <code>t</code> dalam mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan <code>D</code>, <code>H</code> (tinggi di atas titik terkorosi), <code>G</code>, <code>S</code>, dan <code>E</code>. (2) Bandingkan dengan tebal terukur <em>UT</em>. (3) Bila tipis, hitung ulang <em>safe fill height</em> atau jadwalkan perbaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki <code>D = 20 m</code>, <code>H = 10,3 m</code> (<code>H-0,3 = 10 m</code>), <code>G = 0,85</code>, <code>S = 160 MPa</code>, <code>E = 0,85</code>. Pembilang = <code>4,9 × 20 × 10 × 0,85 = 833</code>. Penyebut = <code>160 × 0,85 = 136</code>. <code>t_min = 833 / 136 ≈ 6,13 mm</code>. Latihan: Jika tinggi cairan diturunkan sehingga <code>H - 0,3 = 8 m</code>, berapa <code>t_min</code> barunya? Jawaban: <code>6,13 × 0,8 = 4,90 mm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan <em>t_min</em> dinding tangki <em>API 653</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.A dan menjadi landasan menuju Subbab 7.C. Merujuk API 653 (2014) Bagian 4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tinggi <em>total</em> tangki (<code>H</code>) yang salah atau memakai <code>G = 1,0</code> padahal cairan lebih berat (<code>G = 1,2</code>).</p>
</details>
<details>
<summary><h3>C. Inspeksi Pelat Dasar (Bottom Plate) dan MFL Floor Scanning</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.C: Mendeteksi korosi sisi tanah (<em>underside corrosion</em>) yang tidak terlihat dari dalam tangki. Batas: Inspeksi pelat dasar tangki timbun <em>API 653</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi korosi sisi tanah (<em>underside corrosion</em>) yang tidak terlihat dari dalam tangki.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa korosi sisi tanah (<em>soil-side</em>) menjadi penyebab utama kebocoran tangki.</li>
    <li>Penggunaan <em>MFL</em> (<em>Magnetic Flux Leakage</em>) untuk pemindaian cepat hampir seluruh lantai.</li>
    <li>Verifikasi lanjut (<em>prove-up</em>) menggunakan <em>UT</em> pada setiap indikasi <em>MFL</em>.</li>
    <li>Perhitungan sisa umur <em>bottom plate</em> (<code>MRT</code> - <em>minimum remaining thickness</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$RL_{\text{floor}} = \frac{RT_{\text{bc}} - MRT_{\text{or}}}{StPr + UPr}$ (konsep API 653 laju atas + bawah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bersihkan lantai tangki (<em>sandblasting/cleaning</em>). (2) Jalankan <em>MFL scan</em> lalu <em>UT prove-up</em> pada area indikasi. (3) Hitung ketebalan tersisa di akhir interval (<em>MRT</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelat dasar awal <code>6,0 mm</code> menunjukkan kehilangan <em>soil-side</em> <code>1,5 mm</code> dan <em>product-side</em> <code>0,5 mm</code> dalam <code>10 tahun</code> (<code>r_tot = 0,20 mm/thn</code>, tebal sisa <code>4,0 mm</code>). Dengan batas minimum <code>MRT = 2,5 mm</code>, sisa umur = <code>(4,0 - 2,5) / 0,20 = 7,5 tahun</code>. Latihan: Jika laju korosi tanah berlipat menjadi <code>0,30 mm/thn</code> (total <code>0,35 mm/thn</code>), berapa sisa umurnya? Jawaban: <code>1,5 / 0,35 ≈ 4,3 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Inspeksi pelat dasar tangki timbun <em>API 653</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.B dan menjadi landasan menuju Subbab 7.D. Merujuk API 653 (2014) Bagian 4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai lantai tangki aman hanya dengan <em>visual</em> dari atas tanpa pemindaian <em>MFL</em> untuk korosi sisi tanah.</p>
</details>
<details>
<summary><h3>D. Evaluasi Penurunan Fondasi (Tank Settlement Survey)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.D: Memeriksa kelurusan keliling tangki agar tidak terjadi tekuk dinding atau putus las lantai. Batas: Survei dan evaluasi <em>settlement</em> tangki <em>API 653</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelurusan keliling tangki agar tidak terjadi tekuk dinding atau putus las lantai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga jenis penurunan: seragam (<em>uniform</em>), miring bidang (<em>planar tilt</em>), dan tidak merata (<em>out-of-plane</em>).</li>
    <li>Pengukuran elevasi menggunakan <em>total station/laser level</em> di sekeliling <em>shell</em>.</li>
    <li>Evaluasi <em>out-of-plane settlement</em> yang paling berbahaya memicu tegangan lentur tinggi.</li>
    <li>Pemeriksaan <em>edge settlement</em> di dekat <em>annular plate</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas penurunan miring/lokal dihitung menggunakan <em>out-of-plane deflection</em> ($S_i - 0,5(S_{i-1}+S_{i+1})$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil minimal <code>8</code> titik elevasi merata di keliling tangki (<code>keliling &lt;= 30 ft</code> per titik). (2) Plot grafik elevasi terhadap sudut derajat. (3) Evaluasi <em>tilt</em> dan <em>cosine fit</em> sesuai <em>API 653 Annex B</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki berdiameter <code>30 m</code> (keliling <code>π × 30 ≈ 94,2 m</code>). Dengan jarak titik ukur maksimum <code>9 m</code>, jumlah minimum titik elevasi adalah <code>ceil(94,2 / 9) = 11</code> titik (dibulatkan ke <code>12</code> titik genap tiap <code>30°</code>). Latihan: Bila <code>1</code> sisi turun <code>80 mm</code> dibanding rata-rata, berapa kemiringan kasarnya terhadap diameter <code>30.000 mm</code>? Jawaban: <code>80 / 30.000 ≈ 0,27%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Survei dan evaluasi <em>settlement</em> tangki <em>API 653</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.C dan menjadi landasan menuju Subbab 7.E. Merujuk API 653 (2014) Annex B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan retaknya <em>concrete ringwall</em> dan celah menganga di bawah <em>shell</em> tangki.</p>
</details>
<details>
<summary><h3>E. Perbaikan Tangki: Patch Plate, Re-bottom, dan Hydrotest</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.E: Memilih metode perbaikan pelat lantai/dinding serta aturan uji air pasca-perbaikan. Batas: Perbaikan struktural dan pengujian tangki <em>API 653</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode perbaikan pelat lantai/dinding serta aturan uji air pasca-perbaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Lap-welded patch plate</em> untuk kerusakan lokal terbatas pada lantai atau dinding bawah.</li>
    <li><em>Flush-welded insert plate</em> untuk perbaikan struktural penuh pada dinding.</li>
    <li>Pemasangan lantai ganda (<em>new floor over old floor</em>) bila korosi tanah meluas.</li>
    <li>Uji vakum (<em>vacuum box</em>) pada las lantai dan <em>hydrotest</em> penuh bila terjadi <em>major repair</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio biaya <em>patch</em> vs <em>re-bottom</em>: bila <code>&gt; 30%</code> area lantai tipis, opsi <em>re-bottom</em> sering lebih ekonomis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Petakan seluruh indikasi <em>MFL</em> pada gambar lantai. (2) Bandingkan biaya banyak <em>patch plate</em> terhadap penggantian lantai penuh. (3) Lakukan <em>vacuum box test</em> dan <em>hydrotest</em> sesuai syarat kode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lantai tangki memiliki luas <code>314 m²</code> (<code>D=20 m</code>). Perbaikan <code>15</code> <em>patch plate</em> @ <code>Rp12 juta</code> = <code>Rp180 juta</code>, sedangkan <em>re-bottom</em> penuh = <code>Rp450 juta</code>. Rasio = <code>180/450 = 40%</code>. Jika diprediksi <code>10</code> titik lagi muncul 3 tahun mendatang (<code>Rp120 juta</code>), <em>re-bottom</em> lebih aman jangka panjang. Latihan: Berapa biaya total skenario <em>patch</em> berulang tersebut? Jawaban: <code>180 + 120 = Rp300 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbaikan struktural dan pengujian tangki <em>API 653</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.D dan menjadi landasan menuju Subbab 8.A. Merujuk API 653 (2014) Bagian 9 & 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambal pelat dasar tangki di atas <em>floor</em> lama yang masih berisi genangan uap hidrokarbon tanpa pengujian gas ketat.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Pengantar Fitness-For-Service (API 579-1/ASME FFS-1)</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mencakup 5 subbab (A s.d. E) dengan fokus pada Pengantar Fitness-For-Service (API 579-1/ASME FFS-1): Memahami eskalasi evaluasi cacat dari saringan cepat Level 1 menuju analisis elemen hingga Level 3 hingga Menjelaskan pentingnya memasukkan proyeksi kehilangan logam selama masa operasi yang diminta.</p>
<details>
<summary><h3>A. Tujuan dan Struktur Tiga Level Asesmen FFS</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.A: Memahami eskalasi evaluasi cacat dari saringan cepat Level 1 menuju analisis elemen hingga Level 3. Batas: Konsep tiga tingkat asesmen <em>API 579-1/ASME FFS-1</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami eskalasi evaluasi cacat dari saringan cepat Level 1 menuju analisis elemen hingga Level 3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Level 1</em>: perhitungan tangan/spreadsheet cepat, sangat konservatif, untuk inspektor/insinyur lapangan.</li>
    <li><em>Level 2</em>: lebih rinci dan akurat, butuh data beban/material lebih lengkap, mengurangi penolakan palsu.</li>
    <li><em>Level 3</em>: pemodelan numerik lanjut (<em>FEA</em> / mekanika retak rinci) oleh spesialis senior.</li>
    <li>Aturan: bila gagal di Level 1 bukan berarti alat rusak, hanya berarti perlu naik ke Level 2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan biaya dan keakuratan: <code>Level 1 (cepat, konservatif) -&gt; Level 2 (menengah) -&gt; Level 3 (mahal, paling akurat)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Mulai selalu dari <em>Level 1</em> bila data tersedia. (2) Jika lulus, dokumentasikan dan lanjutkan operasi. (3) Jika gagal, naik ke <em>Level 2</em> atau pilih <em>repair/rerate</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>20</code> temuan cacat pipa di bawah <code>t_min</code>, <code>14</code> lulus <em>Level 1</em> (<code>70%</code>), <code>4</code> lulus setelah dinaikkan ke <em>Level 2</em> (<code>20%</code>), dan hanya <code>2</code> (<code>10%</code>) yang benar-benar harus dipotong/diperbaiki. Latihan: Berapa persen temuan yang terhindar dari perbaikan darurat? Jawaban: <code>18/20 = 90%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep tiga tingkat asesmen <em>API 579-1/ASME FFS-1</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 7.E dan menjadi landasan menuju Subbab 8.B. Merujuk API 579-1/ASME FFS-1 (2021) Part 1 & 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mematikan unit untuk mengganti pipa hanya karena gagal saringan sangat konservatif <em>Level 1</em>.</p>
</details>
<details>
<summary><h3>B. Konsep Remaining Strength Factor (RSF) dan Allowable RSFa</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.B: Memahami indeks kekuatan sisa komponen bercacat terhadap kondisi sehat tanpa cacat. Batas: Konsep <em>RSF</em> dan perhitungan <em>derating</em> tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami indeks kekuatan sisa komponen bercacat terhadap kondisi sehat tanpa cacat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>RSF</em>: rasio beban batas (<em>limit load</em>) komponen rusak terhadap komponen baru utuh.</li>
    <li>Nilai ambang batas izin <em>RSFa</em> standar pada <em>API 579-1</em> umumnya <code>0,90</code> (maksimal kehilangan <code>10%</code> kekuatan).</li>
    <li>Jika <code>RSF &gt;= RSFa</code>: aman beroperasi pada <em>MAWP</em> semula.</li>
    <li>Jika <code>RSF &lt; RSFa</code>: wajib <em>rerate</em> tekanan turun (<code>MAWP_baru = MAWP × RSF / RSFa</code>) atau perbaiki.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$MAWP_r = MAWP \times \left(\frac{RSF}{RSF_a}\right)$ untuk kondisi $RSF &lt; RSF_a$ (dengan $RSF_a = 0{,}90$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung <code>RSF</code> komponen bercacat menggunakan rumus bagian terkait. (2) Bandingkan dengan <code>RSFa = 0,90</code>. (3) Jika kurang, hitung tekanan kerja diturunkan <code>MAWP_r</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bejana memiliki <code>MAWP = 20 bar</code> dan hasil <em>FFS</em> memberi <code>RSF = 0,81</code> (<code>&lt; 0,90</code>). Tekanan izin diturunkan menjadi <code>MAWP_r = 20 × (0,81 / 0,90) = 18,0 bar</code>. Latihan: Jika <code>RSF = 0,92</code>, apakah tekanan perlu diturunkan? Jawaban: Tidak (<code>0,92 &gt;= 0,90</code>, aman di <code>20 bar</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep <em>RSF</em> dan perhitungan <em>derating</em> tekanan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.A dan menjadi landasan menuju Subbab 8.C. Merujuk API 579-1/ASME FFS-1 (2021) Part 2 Annex 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>RSF = 0,85</code> otomatis mengharuskan <em>scrap</em> padahal aset masih bisa beroperasi aman setelah <em>derating</em> tekanan.</p>
</details>
<details>
<summary><h3>C. Pemetaan Jenis Cacat ke Bagian (Part) API 579-1</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.C: Menunjukkan <em>Part</em> yang tepat pada standar <em>API 579-1/ASME FFS-1</em> sesuai bentuk kerusakan lapangan. Batas: Pemetaan jenis kerusakan terhadap <em>Part</em> <em>API 579-1</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan <em>Part</em> yang tepat pada standar <em>API 579-1/ASME FFS-1</em> sesuai bentuk kerusakan lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Part 3</em>: skrining patah getas (<em>brittle fracture</em>).</li>
    <li><em>Part 4</em>: kehilangan logam merata (<em>general metal loss</em>).</li>
    <li><em>Part 5</em>: kehilangan logam lokal (<em>local metal loss</em> / LTA).</li>
    <li><em>Part 6</em>: kerusakan <em>pitting</em>; <em>Part 9</em>: cacat mirip retak (<em>crack-like flaws</em>).</li>
    <li><em>Part 10</em>: evaluasi komponen di rentang <em>creep</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan tepat: <code>Cacat Aktual -&gt; Part Spesifik API 579-1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Klasifikasikan geometri cacat hasil <em>NDT</em>. (2) Pilih <em>Part</em> yang sesuai (jangan pakai <em>Part 4</em> untuk <em>crack</em>). (3) Verifikasi syarat batas geometris sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inspektor menemukan area penipisan lokal berukuran <code>100 × 60 mm</code> pada <em>shell</em> berdiameter <code>1.200 mm</code> -> gunakan <code>Part 5</code> (<em>Local Metal Loss</em>). Untuk deretan lubang kecil tersebar -> <code>Part 6</code> (<em>Pitting</em>). Latihan: Jika ditemukan indikasi retak las <code>15 mm</code>, <em>Part</em> mana yang wajib dipakai? Jawaban: <code>Part 9</code> (<em>Crack-like Flaws</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan jenis kerusakan terhadap <em>Part</em> <em>API 579-1</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.B dan menjadi landasan menuju Subbab 8.D. Merujuk API 579-1/ASME FFS-1 (2021) Daftar Isi / Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi indikasi retak las dengan rumus kehilangan logam <em>Part 4</em> atau <em>Part 5</em>.</p>
</details>
<details>
<summary><h3>D. Kebutuhan Data Geometri dan Material Sebelum Memulai FFS</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.D: Memastikan analisis <em>FFS</em> tidak berhenti akibat kurangnya data ukuran cacat atau ketangguhan logam. Batas: Persyaratan data masukan untuk <em>FFS</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan analisis <em>FFS</em> tidak berhenti akibat kurangnya data ukuran cacat atau ketangguhan logam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data cacat: panjang ($s$), lebar ($c$), kedalaman sisa ($t_{\text{mm}}$), jarak dari las/nozzle.</li>
    <li>Profil ketebalan (<em>critical thickness profile</em> / CTP) sepanjang arah aksial dan keliling.</li>
    <li>Data desain: <code>MAWP</code>, suhu operasi/desain, <code>D</code>, <code>t_nom</code>, <code>FCA</code> (<em>future corrosion allowance</em>).</li>
    <li>Konfirmasi material (<em>U-1 form</em> atau <em>PMI</em>) dan tegangan izin <code>S</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kelengkapan data <em>FFS</em>: <code>100%</code> dimensi kritis terukur sebelum perhitungan dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Minta teknisi <em>NDT</em> mengambil peta <em>grid</em> di seluruh area tipis sampai batas dinding sehat. (2) Cantumkan jarak ke sambungan las terdekat. (3) Masukkan perkiraan korosi masa depan (<em>FCA</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>LTA</em> sepanjang <code>120 mm</code>, teknisi membuat <em>grid</em> tiap <code>20 mm</code> sehingga memperoleh <code>7</code> titik aksial × <code>5</code> baris keliling = <code>35</code> titik ukur. Latihan: Jika <code>t_min</code> diketahui <code>8,0 mm</code> dan <code>FCA</code> untuk 4 tahun adalah <code>0,8 mm</code>, berapa batas tebal minimum yang dipakai saat evaluasi? Jawaban: <code>8,0 + 0,8 = 8,8 mm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Persyaratan data masukan untuk <em>FFS</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.C dan menjadi landasan menuju Subbab 8.E. Merujuk API 579-1/ASME FFS-1 (2021) Part 4 & 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima satu angka kedalaman terendah tanpa peta panjang dan lebar area tipis sehingga <em>FFS</em> tidak bisa dihitung.</p>
</details>
<details>
<summary><h3>E. Pertimbangan Future Corrosion Allowance (FCA) dalam Umur FFS</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.E: Menjelaskan pentingnya memasukkan proyeksi kehilangan logam selama masa operasi yang diminta. Batas: Integrasi laju korosi masa depan (<em>FCA</em>) dalam <em>FFS</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pentingnya memasukkan proyeksi kehilangan logam selama masa operasi yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>FFS</em> menilai kelayakan bukan hanya <em>hari ini</em>, melainkan sampai tanggal inspeksi berikutnya.</li>
    <li>Hitung <code>FCA = r_korosi × T_rencana</code>.</li>
    <li>Kurangkan <code>FCA</code> dari tebal terukur sebelum mengevaluasi <code>RSF</code>.</li>
    <li>Hasil <em>FFS</em> selalu mencantumkan batas masa berlaku (misalnya 'aman hingga 2029').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{eval}} = t_{\text{ukur}} - FCA$ dengan $FCA = r \times T_{\text{next}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan periode waktu operasi yang diinginkan ($T_{\text{next}}$). (2) Hitung <code>FCA</code> memakai laju korosi konservatif. (3) Jalankan perhitungan <em>FFS</em> dengan $t_{\text{eval}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Area lokal terukur <code>7,5 mm</code>, laju korosi <code>0,25 mm/tahun</code>, dan target operasi <code>4 tahun</code> hingga <em>turnaround</em>. <code>FCA = 0,25 × 4 = 1,0 mm</code>. Tebal evaluasi untuk <em>FFS</em> adalah <code>7,5 - 1,0 = 6,5 mm</code>. Latihan: Jika target operasi diperpanjang menjadi <code>6 tahun</code>, berapa tebal evaluasinya? Jawaban: <code>7,5 - 1,5 = 6,0 mm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi laju korosi masa depan (<em>FCA</em>) dalam <em>FFS</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.D dan menjadi landasan menuju Subbab 9.A. Merujuk API 579-1/ASME FFS-1 (2021) Part 2 & 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <em>FFS</em> dengan <code>FCA = 0</code> pada sistem yang masih aktif mengalami korosi.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: FFS Level 1 & 2: Kehilangan Logam dan Pitting</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mencakup 5 subbab (A s.d. E) dengan fokus pada FFS Level 1 & 2: Kehilangan Logam dan Pitting: Menilai apakah ketebalan rata-rata <em>shell</em> atau pipa memenuhi syarat aman terhadap tekanan desain hingga Memastikan seluruh perhitungan <em>FFS</em> ditandatangani, terdokumentasi, dan terhubung ke jadwal inspeksi.</p>
<details>
<summary><h3>A. Evaluasi Kehilangan Logam Merata (Part 4 Level 1)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.A: Menilai apakah ketebalan rata-rata <em>shell</em> atau pipa memenuhi syarat aman terhadap tekanan desain. Batas: Prosedur <em>Part 4 Level 1</em> <em>API 579-1</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah ketebalan rata-rata <em>shell</em> atau pipa memenuhi syarat aman terhadap tekanan desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan profil ketebalan sepanjang jarak perata-rataan (<em>length of averaging</em> $L$).</li>
    <li>Hitung tebal rata-rata terukur ($t_{\text{am}}$) dikurangi <code>FCA</code>.</li>
    <li>Syarat lolos: $t_{\text{am}} - FCA \ge t_{\text{min}}$ dan tebal terendah absolut <code>t_mm - FCA &gt;= 0,5 t_min</code>.</li>
    <li>Jika gagal pada salah satu syarat, naik ke <em>Part 5 (LTA)</em> atau <em>Level 2</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter $L = Q \sqrt{D t_{\text{min}}}$ (dengan faktor $Q$ berdasarkan rasio tebal tersisa $R_t$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur <em>CTP</em> aksial dan keliling. (2) Hitung $t_{\text{am}}$ pada panjang $L$. (3) Uji dua kriteria kelulusan Level 1 (<em>rata-rata</em> dan <em>minimum absolut</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada <code>t_min = 8,0 mm</code>, <code>FCA = 0,5 mm</code>: <code>t_am = 9,0 mm</code> (<code>9,0 - 0,5 = 8,5 &gt;= 8,0</code>, LOLOS) dan <code>t_mm = 7,2 mm</code> (<code>7,2 - 0,5 = 6,7 &gt;= 0,5×8,0 = 4,0</code>, LOLOS). Latihan: Jika <code>t_mm = 4,2 mm</code> dan <code>FCA = 0,5 mm</code>, apakah syarat minimum absolut lolos? Jawaban: Tidak (<code>3,7 &lt; 4,0 mm</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur <em>Part 4 Level 1</em> <em>API 579-1</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 8.E dan menjadi landasan menuju Subbab 9.B. Merujuk API 579-1/ASME FFS-1 (2021) Part 4 Section 4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan aset hanya karena rata-rata tinggi padahal titik tertipisnya sudah di bawah setengah <code>t_min</code>.</p>
</details>
<details>
<summary><h3>B. Evaluasi Kehilangan Logam Lokal / LTA (Part 5 Level 1)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.B: Menggunakan kurva saringan cepat untuk area tipis lokal yang diapit logam tebal sehat. Batas: Metode <em>Part 5 Level 1</em> untuk area kehilangan logam lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan kurva saringan cepat untuk area tipis lokal yang diapit logam tebal sehat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi geometri: panjang aksial cacat ($s$), lebar keliling ($c$), dan rasio ketebalan sisa $R_t = (t_{\text{mm}} - FCA) / t_c$.</li>
    <li>Parameter panjang tak berdimensi $\lambda = \frac{1,285 s}{\sqrt{D t_c}}$.</li>
    <li>Membandingkan pasangan $(\lambda, R_t)$ terhadap kurva batas aman <em>Part 5 Level 1</em>.</li>
    <li>Keuntungan: logam sehat di sekitarnya menopang area tipis lokal (<em>arching effect</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_t = \frac{t_{\text{mm}} - FCA}{t_c}$ dan $\lambda = \frac{1,285 s}{\sqrt{D t_c}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung <code>R_t</code> dan <code>λ</code> dari profil <em>CTP</em>. (2) Periksa apakah titik berada di atas kurva aman <em>Level 1</em>. (3) Jika di bawah, hitung <em>RSF</em> dengan metode <em>Level 2</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Silinder <code>D = 1.000 mm</code>, <code>t_c = 10,0 mm</code>, area tipis <code>s = 100 mm</code>, <code>t_mm - FCA = 6,5 mm</code>. <code>R_t = 6,5 / 10,0 = 0,65</code>. <code>λ = 1,285 × 100 / sqrt(1.000 × 10) = 128,5 / 100 = 1,285</code>. Titik ini siap diplot pada kurva <em>Part 5</em>. Latihan: Jika panjang area tipis berlipat menjadi <code>200 mm</code>, berapa nilai <code>λ</code>-nya? Jawaban: <code>2,57</code> (dua kali lebih besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode <em>Part 5 Level 1</em> untuk area kehilangan logam lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.A dan menjadi landasan menuju Subbab 9.C. Merujuk API 579-1/ASME FFS-1 (2021) Part 5 Section 5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur <code>s</code> hanya dari area tertipis dan lupa memasukkan bagian lereng yang juga berada di bawah <code>t_c</code>.</p>
</details>
<details>
<summary><h3>C. Peningkatan Akurasi dengan Metode Level 2 (Folias Factor)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.C: Menghitung <em>RSF</em> yang lebih akurat menggunakan faktor <em>Folias</em> ($M_t$) dan profil ketebalan aktual. Batas: Perhitungan <em>RSF</em> <em>Level 2</em> dengan faktor <em>Folias</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung <em>RSF</em> yang lebih akurat menggunakan faktor <em>Folias</em> ($M_t$) dan profil ketebalan aktual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Level 2</em> menggunakan integrasi profil <em>CTP</em> yang membagi area tipis menjadi potongan tipis.</li>
    <li>Rumus faktor <em>Folias</em> untuk silinder: $M_t = \sqrt{1 + 0,48 \lambda^2}$ (untuk bentuk pendekatan).</li>
    <li>Menghitung <em>RSF</em> untuk setiap jendela panjang cacat dan mencari nilai minimumnya.</li>
    <li>Mengurangi konservatisme berlebih dibanding <em>Level 1</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$RSF = \frac{R_t}{1 - \frac{1}{M_t}(1 - R_t)}$ dengan $M_t = \sqrt{1 + 0,48 \lambda^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung <code>R_t</code> dan <code>λ</code> untuk cacat. (2) Hitung faktor <code>M_t</code>. (3) Hitung <code>RSF</code> lalu bandingkan dengan <code>RSFa = 0,90</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <code>R_t = 0,65</code> dan <code>λ = 1,285</code>: <code>M_t = sqrt(1 + 0,48 × 1,651) = sqrt(1,793) ≈ 1,339</code>. Penyebut = <code>1 - (1/1,339)(0,35) = 1 - 0,261 = 0,739</code>. <code>RSF = 0,65 / 0,739 ≈ 0,880</code> (<code>&lt; 0,90</code>, perlu sedikit <em>derating</em> tekanan <code>0,88/0,90 = 97,8%</code>). Latihan: Bila <code>R_t = 0,75</code> dengan <code>M_t = 1,339</code>, berapa <code>RSF</code>-nya? Jawaban: <code>0,75 / (1 - 0,25/1,339) = 0,75 / 0,813 ≈ 0,922</code> (LOLOS!).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan <em>RSF</em> <em>Level 2</em> dengan faktor <em>Folias</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.B dan menjadi landasan menuju Subbab 9.D. Merujuk API 579-1/ASME FFS-1 (2021) Part 5 Section 5.4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai <code>λ</code> dalam satuan campuran (<code>mm</code> dan <code>m</code>) sehingga <code>M_t</code> meleset jauh.</p>
</details>
<details>
<summary><h3>D. Evaluasi Kerusakan Pitting (Part 6 Level 1)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.D: Menilai kumpulan lubang korosi yang saling berdekatan memakai bagan standar <em>API 579-1 Part 6</em>. Batas: Evaluasi <em>pitting</em> lapangan menggunakan <em>Part 6</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kumpulan lubang korosi yang saling berdekatan memakai bagan standar <em>API 579-1 Part 6</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan bagan <em>pitting</em> terdekat (Grade 1 hingga Grade 8) berdasarkan kepadatan dan ukuran.</li>
    <li>Syarat batas: kedalaman sisa di dasar <em>pit</em> tetap harus mencegah kebocoran lokal.</li>
    <li>Pembedaan <em>pitting</em> merata luas vs <em>pitting</em> terbatas di area sempit.</li>
    <li>Kapan harus langsung memperbaiki (misalnya <em>pit</em> sudah menembus <code>&gt; 80%</code> tebal dinding).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persentase kedalaman <em>pit</em>: $\%d = (d_{\text{pit}} / t_{\text{nom}}) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Buat foto berskala area <em>pitting</em> yang paling parah. (2) Ukur kedalaman <em>pit</em> terdalam dengan <em>pit gauge</em>. (3) Bandingkan dengan bagan referensi <em>Part 6</em> dan batas <em>MAWP</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dinding setebal <code>10,0 mm</code> mengalami <em>pitting</em> dengan kedalaman terdalam <code>3,5 mm</code> (<code>35%</code> kehilangan tebal lokal; sisa <code>6,5 mm</code>). Dengan batas aman lokal dan <em>FCA</em> <code>0,5 mm</code>, sisa ketebalan efektif adalah <code>6,0 mm</code> (<code>60%</code>). Latihan: Jika laju pertumbuhan <em>pit</em> <code>0,5 mm/tahun</code>, berapa tahun sebelum mencapai <code>80%</code> kehilangan (<code>sisa 2,0 mm</code>)? Jawaban: <code>(6,5 - 2,0) / 0,5 = 9,0 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi <em>pitting</em> lapangan menggunakan <em>Part 6</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.C dan menjadi landasan menuju Subbab 9.E. Merujuk API 579-1/ASME FFS-1 (2021) Part 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur hanya kedalaman <em>pit</em> dangkal di pinggir tanpa menggunakan <em>pit gauge</em> pada lubang terdalam.</p>
</details>
<details>
<summary><h3>E. Ringkasan Dokumentasi Laporan Keputusan FFS</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.E: Memastikan seluruh perhitungan <em>FFS</em> ditandatangani, terdokumentasi, dan terhubung ke jadwal inspeksi. Batas: Pelaporan dan tata kelola hasil <em>FFS</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh perhitungan <em>FFS</em> ditandatangani, terdokumentasi, dan terhubung ke jadwal inspeksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isi wajib laporan: skenario cacat, data input, asumsi <code>FCA</code>, hasil <code>RSF</code> vs <code>RSFa</code>, dan batas waktu berlaku.</li>
    <li>Tanda tangan pembuat (<em>Engineer</em>) dan peninjau (<em>Reviewer/AI</em>).</li>
    <li>Pencatatan di <em>dossier</em> aset agar tim operasi mematuhi batas tekanan (<em>MAWP_r</em>).</li>
    <li>Penetapan tanggal inspeksi verifikasi ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masa berlaku laporan: hanya sah selama kondisi proses tidak melewati batas asumsi <code>MAWP/T/FCA</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Rangkum hasil dalam 1 halaman eksekutif di bagian depan. (2) Lampirkan peta <em>CTP</em>, foto, dan lembar hitung. (3) Daftarkan batas <em>MAWP_r</em> baru ke ruang kontrol bila ada <em>derating</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan <em>FFS</em> menyimpulkan aset aman beroperasi pada <code>18 bar</code> hingga <em>turnaround</em> <code>2029</code> (<code>3 tahun</code>). Tim operasi memperbarui batas <em>DCS</em> dan <em>PSV</em>, sedangkan tim inspeksi menjadwalkan <em>UT</em> ulang di tahun ke-<code>1,5</code> (setengah masa berlaku). Latihan: Kapan tanggal inspeksi verifikasi tengah periode bila disetujui Januari 2026? Jawaban: Juli 2027.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelaporan dan tata kelola hasil <em>FFS</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.D dan menjadi landasan menuju Subbab 10.A. Merujuk API 579-1/ASME FFS-1 (2021) Part 1 & 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil <em>FFS</em> sebagai berkas Excel tanpa tanda tangan pengesahan dan tanpa batas masa berlaku.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Latihan Perhitungan Terpadu Inspeksi dan Sisa Umur</h2></summary>
<p><strong>Catatan:</strong> Bab 10 mencakup 5 subbab (A s.d. E) dengan fokus pada Latihan Perhitungan Terpadu Inspeksi dan Sisa Umur: Melatih rangkaian perhitungan penuh bejana tekan dari desain hingga tanggal inspeksi berikutnya hingga Menggabungkan hasil teknis <em>FFS</em> dengan pertimbangan waktu dan biaya perbaikan terencana.</p>
<details>
<summary><h3>A. Latihan 1: Menghitung t_min, RL, dan Interval API 510</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.A: Melatih rangkaian perhitungan penuh bejana tekan dari desain hingga tanggal inspeksi berikutnya. Batas: Latihan terpadu bejana tekan <em>API 510</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih rangkaian perhitungan penuh bejana tekan dari desain hingga tanggal inspeksi berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: hitung <code>t_min</code> silinder.</li>
    <li>Langkah 2: hitung laju korosi <code>r_short</code> vs <code>r_long</code>.</li>
    <li>Langkah 3: hitung <em>remaining life</em> <code>RL</code>.</li>
    <li>Langkah 4: tentukan interval <code>min(0,5 × RL, 10 thn)</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{min}} = \frac{PR}{SE - 0,6P}$, $RL = \frac{t_{\text{actual}} - t_{\text{min}}}{r}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung <code>t_min</code>. (2) Ambil laju korosi terbesar. (3) Hitung <code>RL</code> dan terapkan batas kode <em>API 510</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana: <code>P = 1,2 MPa</code>, <code>R = 500 mm</code>, <code>S = 138 MPa</code>, <code>E = 1,0</code>. Tebal awal <code>10,0 mm</code> (2016), ukur <code>8,8 mm</code> (2021), ukur <code>7,3 mm</code> (2026). <strong>Jawaban:</strong> <code>t_min = 600 / (138 - 0,72) = 4,37 mm</code>. <code>r_long = 2,7/10 = 0,27 mm/thn</code>; <code>r_short = 1,5/5 = 0,30 mm/thn</code>. Memakai <code>0,30 mm/thn</code>: <code>RL = (7,3 - 4,37)/0,30 ≈ 9,77 tahun</code>. Interval API 510 = <code>min(4,88; 10) ≈ 4,9 tahun</code>. Latihan mandiri: Kapan tahun inspeksi berikutnya dari 2026? Jawaban: <code>2030</code> (dibulatkan ke bawah).</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan terpadu bejana tekan <em>API 510</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 9.E dan menjadi landasan menuju Subbab 10.B. Merujuk API 510 (2022) Bagian 6.5 & 7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembulatan ke atas <code>2031</code> melampaui batas setengah <em>RL</em> (<code>4,88 tahun</code>).</p>
</details>
<details>
<summary><h3>B. Latihan 2: Menghitung t_min dan Toleransi Pipa Baru ASME B31.3</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.B: Melatih pengecekan kecukupan ketebalan pipa jadwal standar termasuk toleransi pabrik <code>12,5%</code>. Batas: Latihan evaluasi ketebalan pipa <em>API 570 / ASME B31.3</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pengecekan kecukupan ketebalan pipa jadwal standar termasuk toleransi pabrik <code>12,5%</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung <code>t_min</code> tekanan dalam.</li>
    <li>Hitung tebal bersih pipa baru <code>0,875 × t_nom</code>.</li>
    <li>Hitung sisa <em>corrosion allowance</em> aktual.</li>
    <li>Tentukan umur desain pada laju korosi diketahui.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{awal,ef}} = 0,875 \times t_{\text{nom}}$ dan $CA_{\text{ef}} = t_{\text{awal,ef}} - t_{\text{min}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung <code>t_min</code> tekanan. (2) Kalikan <code>t_nom</code> dengan <code>0,875</code>. (3) Bagi sisa <code>CA_ef</code> dengan laju korosi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa <code>DN200</code> (<code>D = 219,1 mm</code>, <code>Sch 40</code>, <code>t_nom = 8,18 mm</code>), <code>P = 3,0 MPa</code>, <code>S = 138 MPa</code>, <code>E = 1,0</code>, <code>W = 1,0</code>, <code>Y = 0,4</code>. <strong>Jawaban:</strong> <code>t_min = (3,0 × 219,1) / [2 × (138 + 1,2)] = 657,3 / 278,4 ≈ 2,36 mm</code>. <code>t_awal,ef = 0,875 × 8,18 ≈ 7,16 mm</code>. <code>CA_ef = 7,16 - 2,36 = 4,80 mm</code>. Latihan mandiri: Pada laju korosi <code>0,40 mm/thn</code>, berapa umur desainnya? Jawaban: <code>4,80 / 0,40 = 12,0 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan evaluasi ketebalan pipa <em>API 570 / ASME B31.3</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.A dan menjadi landasan menuju Subbab 10.C. Merujuk API 570 (2024) Bagian 7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan toleransi manufaktur pipa sehingga mengira <code>CA</code> tersedia <code>5,82 mm</code>.</p>
</details>
<details>
<summary><h3>C. Latihan 3: Menghitung Sisa Umur Pelat Dasar Tangki API 653</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.C: Melatih kombinasi laju korosi sisi produk dan sisi tanah pada tangki timbun. Batas: Latihan pelat dasar tangki <em>API 653</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih kombinasi laju korosi sisi produk dan sisi tanah pada tangki timbun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan kehilangan tebal sisi atas vs sisi bawah.</li>
    <li>Penjumlahan laju korosi total.</li>
    <li>Perhitungan sisa umur menuju <code>MRT</code>.</li>
    <li>Keputusan jadwal perbaikan lantai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$RL = (t_{\text{sisa}} - MRT) / (r_{\text{atas}} + r_{\text{bawah}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung <code>r_atas</code> dan <code>r_bawah</code>. (2) Jumlahkan keduanya. (3) Bagi margin di atas <code>MRT</code> dengan total laju.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelat dasar awal <code>8,0 mm</code>, umur <code>12 tahun</code>. Korosi atas = <code>0,6 mm</code> (<code>0,05 mm/thn</code>), korosi tanah = <code>2,4 mm</code> (<code>0,20 mm/thn</code>), sisa tebal <code>5,0 mm</code>, <code>MRT = 2,5 mm</code>. <strong>Jawaban:</strong> <code>r_tot = 0,25 mm/thn</code>; <code>RL = (5,0 - 2,5) / 0,25 = 10,0 tahun</code>. Latihan mandiri: Jika proteksi katodik memangkas <code>r_bawah</code> menjadi <code>0,05 mm/thn</code>, berapa <code>RL</code> barunya? Jawaban: <code>2,5 / (0,05 + 0,05) = 25,0 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan pelat dasar tangki <em>API 653</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.B dan menjadi landasan menuju Subbab 10.D. Merujuk API 653 (2014) Bagian 4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sisa umur memakai laju korosi sisi produk saja sambil melupakan korosi sisi tanah.</p>
</details>
<details>
<summary><h3>D. Latihan 4: Menghitung RSF dan MAWP_r Menggunakan FFS Level 2</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.D: Melatih keputusan <em>derating</em> tekanan ketika komponen memiliki <em>RSF</em> di bawah <code>0,90</code>. Batas: Latihan asesmen <em>FFS Level 2</em> dan <em>derating</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih keputusan <em>derating</em> tekanan ketika komponen memiliki <em>RSF</em> di bawah <code>0,90</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung <code>λ</code> dan <code>M_t</code>.</li>
    <li>Menghitung <code>RSF</code> komponen.</li>
    <li>Menghitung <code>MAWP_r</code> bila <code>RSF &lt; 0,90</code>.</li>
    <li>Menentukan tekanan setel baru <code>PSV</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$RSF = \frac{R_t}{1 - (1 - R_t)/M_t}$ dan $MAWP_r = MAWP \times (RSF / 0,90)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung <code>M_t</code> dari <code>λ</code>. (2) Hitung <code>RSF</code>. (3) Jika <code>&lt; 0,90</code>, hitung <code>MAWP_r</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana <code>MAWP = 15 bar</code>, <code>R_t = 0,60</code>, <code>λ = 1,50</code>. <strong>Jawaban:</strong> <code>M_t = sqrt(1 + 0,48 × 2,25) = sqrt(2,08) ≈ 1,442</code>. <code>RSF = 0,60 / (1 - 0,40/1,442) = 0,60 / 0,723 ≈ 0,830</code> (<code>&lt; 0,90</code>). Maka <code>MAWP_r = 15 × (0,830 / 0,90) ≈ 13,8 bar</code>. Latihan mandiri: Berapa batas tekanan setel maksimum baru untuk <code>PSV</code>? Jawaban: <code>&lt;= 13,8 bar</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan asesmen <em>FFS Level 2</em> dan <em>derating</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.C dan menjadi landasan menuju Subbab 10.E. Merujuk API 579-1/ASME FFS-1 (2021) Part 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil <code>RSF = 0,830</code> sebagai gagal total tanpa mengecek opsi penurunan tekanan <code>1,2 bar</code>.</p>
</details>
<details>
<summary><h3>E. Latihan 5: Menghitung Penghematan Ekonomi Keputusan FFS vs Ganti Cepat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.E: Menggabungkan hasil teknis <em>FFS</em> dengan pertimbangan waktu dan biaya perbaikan terencana. Batas: Latihan integrasi nilai bisnis <em>FFS</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan hasil teknis <em>FFS</em> dengan pertimbangan waktu dan biaya perbaikan terencana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan biaya <em>unplanned shutdown</em> darurat vs perbaikan di jadwal <em>turnaround</em>.</li>
    <li>Memasukkan biaya studi rekayasa <em>FFS</em> dan pemantauan tambahan.</li>
    <li>Menghitung rasio manfaat terhadap biaya (<em>B/C</em>).</li>
    <li>Menjaga keselamatan tetap sebagai syarat mutlak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$B/C = \frac{C_{\text{darurat}} - C_{\text{TA}}}{C_{\text{FFS}} + C_{\text{monitor}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung selisih biaya perbaikan darurat vs terencana. (2) Bagi dengan biaya asesmen <em>FFS</em> plus <em>NDT</em> tambahan. (3) Pastikan risiko sisa tetap dalam batas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan pipa darurat hari ini = <code>Rp450 juta</code> (termasuk <em>downtime</em>). Jika ditunda hingga <em>turnaround</em> <code>12 bulan</code> lagi, biaya terencana = <code>Rp90 juta</code> (selisih <code>Rp360 juta</code>). Biaya <em>FFS</em> = <code>Rp30 juta</code> dan <em>UT</em> triwulanan = <code>Rp15 juta</code> (total <code>Rp45 juta</code>). <strong>Jawaban:</strong> <code>B/C = 360 / 45 = 8,0</code>. Latihan mandiri: Berapa penghematan bersih proyek? Jawaban: <code>360 - 45 = Rp315 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan integrasi nilai bisnis <em>FFS</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.D dan menjadi landasan menuju Subbab 11.A. Merujuk API 579-1/ASME FFS-1 (2021) Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <em>FFS</em> yang mahal pada komponen kecil berharga <code>Rp5 juta</code> yang mudah diganti saat beroperasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Studi Kasus Lapangan Aset Statik</h2></summary>
<p><strong>Catatan:</strong> Bab 11 mencakup 5 subbab (A s.d. E) dengan fokus pada Studi Kasus Lapangan Aset Statik: Menerapkan alur <em>API 570 + FFS</em> pada siku pipa erosi yang ditemukan saat <em>on-stream UT</em> hingga Merangkum prinsip pengambilan keputusan praktis dari seluruh studi kasus lapangan.</p>
<details>
<summary><h3>A. Studi Kasus 1: Penipisan Lokal di Siku Keluar Separator</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.A: Menerapkan alur <em>API 570 + FFS</em> pada siku pipa erosi yang ditemukan saat <em>on-stream UT</em>. Batas: Studi kasus siku pipa erosi <em>API 570</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan alur <em>API 570 + FFS</em> pada siku pipa erosi yang ditemukan saat <em>on-stream UT</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran <em>grid UT</em> di area <em>extrados</em> siku.</li>
    <li>Temuan tebal lokal <code>4,2 mm</code> (<code>t_min = 4,5 mm</code>).</li>
    <li>Keputusan <em>composite wrap</em> sementara yang disahkan hingga <em>turnaround</em>.</li>
    <li>Penggantian permanen dengan siku berbahan tahan erosi / <em>long-radius</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan umur pakai dengan mengganti siku <em>short-radius</em> (<code>1D</code>) ke <em>long-radius</em> (<code>1,5D</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Petakan seluruh area tipis dengan <em>C-scan</em>. (2) Pasang perbaikan sementara tersertifikasi. (3) Rencanakan <em>upgrade</em> geometri saat <em>shutdown</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti <em>elbow</em> radius pendek ke radius panjang memangkas laju erosi dari <code>1,2 mm/tahun</code> menjadi <code>0,4 mm/tahun</code> (turun <code>66,7%</code>). Latihan: Bila margin korosi awal <code>3,2 mm</code>, berapa kenaikan sisa umurnya? Jawaban: Dari <code>2,7 tahun</code> menjadi <code>8,0 tahun</code> (<code>3×</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus siku pipa erosi <em>API 570</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 10.E dan menjadi landasan menuju Subbab 11.B. Merujuk API 570 (2024) Bagian 5 & 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti siku tipis dengan desain identik tanpa mengatasi penyebab turbulensi alirannya.</p>
</details>
<details>
<summary><h3>B. Studi Kasus 2: Korosi Pitting pada Dasar Bejana Pengering Udara</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.B: Menangani genangan air kondensat pada dasar <em>air receiver tank</em>. Batas: Studi kasus korosi dasar bejana tekan <em>API 510</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani genangan air kondensat pada dasar <em>air receiver tank</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Temuan <em>pitting</em> sedalam <code>3,5 mm</code> pada area dasar bertebal <code>10,0 mm</code>.</li>
    <li>Evaluasi <em>scattered pits API 510</em> dan <em>coating</em> internal.</li>
    <li>Perbaikan <em>auto-drain trap</em> agar air tidak menggenang lagi.</li>
    <li>Penerapan inspeksi rutin fungsi <em>drain</em> bulanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengendalian akar masalah: menghilangkan genangan air memangkas laju korosi dasar <code>&gt; 80%</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bersihkan karat dan ukur seluruh <em>pit</em>. (2) Verifikasi tebal sisa vs <code>0,5 × t_min</code>. (3) Aplikasikan <em>epoxy lining</em> dan perbaiki <em>drain trap</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bejana <code>t_min = 7,0 mm</code>, tebal sisa dasar <em>pit</em> adalah <code>6,5 mm</code> (<code>&gt; 0,5 × 7,0 = 3,5 mm</code>). Setelah <em>weld build-up</em> dan <em>epoxy lining</em> (<code>Rp35 juta</code>), umur bejana diperpanjang <code>10 tahun</code> (vs beli baru <code>Rp350 juta</code>). Latihan: Berapa persen biaya perbaikan dibanding beli baru? Jawaban: <code>35/350 = 10%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus korosi dasar bejana tekan <em>API 510</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.A dan menjadi landasan menuju Subbab 11.C. Merujuk API 510 (2022) Bagian 7.4 & 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelas ulang <em>pit</em> di dasar tangki tetapi membiarkan <em>auto-drain</em> tetap rusak.</p>
</details>
<details>
<summary><h3>C. Studi Kasus 3: Korosi Sisi Tanah Pelat Dasar Tangki Solar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.C: Menerapkan kombinasi <em>MFL</em>, <em>UT prove-up</em>, dan <em>re-bottom</em> pada tangki penyimpanan. Batas: Studi kasus korosi bawah pelat tangki <em>API 653</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kombinasi <em>MFL</em>, <em>UT prove-up</em>, dan <em>re-bottom</em> pada tangki penyimpanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Temuan <code>25</code> indikasi <em>MFL</em> dengan kehilangan <code>&gt; 50%</code> di zona tepi.</li>
    <li>Verifikasi akar masalah: air hujan masuk melalui celah <em>chime seal</em>.</li>
    <li>Keputusan <em>re-bottom</em> dan pemasangan <em>drip ring</em> baru.</li>
    <li>Uji <em>vacuum box</em> dan <em>hydrotest</em> penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efektivitas perbaikan <em>seal</em>: mencegah air merembes ke bawah lantai menghemat umur puluhan tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Petakan seluruh indikasi <em>MFL</em> dalam gambar CAD. (2) Bandingkan biaya <em>patch</em> vs <em>re-bottom</em>. (3) Perbaiki <em>drainage</em> dan <em>seal</em> sekeliling tangki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya <em>re-bottom</em> <code>Rp600 juta</code> menambah umur tangki <code>20 tahun</code> (<code>Rp30 juta/tahun</code>), menghindari risiko pencemaran tanah senilai <code>Rp3 miliar</code>. Latihan: Berapa kali lipat potensi kerugian pencemaran dibanding biaya <em>re-bottom</em>? Jawaban: <code>3.000 / 600 = 5,0×</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus korosi bawah pelat tangki <em>API 653</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.B dan menjadi landasan menuju Subbab 11.D. Merujuk API 653 (2014) Bagian 4.4 & 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti lantai tangki tanpa memperbaiki kemiringan bantalan pasir dan <em>seal</em> tepi.</p>
</details>
<details>
<summary><h3>D. Studi Kasus 4: Keputusan Derating Bejana Lama vs Ganti Baru</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.D: Menunjukkan bagaimana <em>rerating</em> tekanan menghemat modal besar ketika proses tidak lagi butuh tekanan desain asli. Batas: Studi kasus <em>derating/rerating</em> bejana tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana <em>rerating</em> tekanan menghemat modal besar ketika proses tidak lagi butuh tekanan desain asli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bejana dirancang <code>25 bar</code> pada tahun 1995, namun operasi aktual kini hanya <code>12 bar</code>.</li>
    <li>Evaluasi <em>MAWP</em> baru pada <code>16 bar</code> sesuai kondisi korosi aktual.</li>
    <li>Penyetelan ulang <code>PSV</code> dan pencatatan <em>nameplate</em> baru.</li>
    <li>Memperpanjang masa pakai aman <code>12 tahun</code> tanpa belanja modal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin operasi baru: <code>MAWP_r - P_ops = 16 - 12 = 4 bar</code> (<code>33%</code> di atas tekanan kerja).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Konfirmasi kebutuhan tekanan proses ke depan bersama operasi. (2) Hitung ulang <em>MAWP</em> dari ketebalan saat ini. (3) Ubah setelan <code>PSV</code> dan terbitkan dokumen <em>rerating</em> resmi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan <code>MAWP</code> dari <code>25 bar</code> ke <code>16 bar</code> memangkas <code>t_min</code> yang dibutuhkan sekitar <code>36%</code>, sehingga sisa umur naik dari <code>2 tahun</code> menjadi <code>12 tahun</code> (<code>6×</code> lebih panjang). Latihan: Jika pembelian bejana baru berbiaya <code>Rp1,5 miliar</code>, berapa modal yang berhasil ditunda? Jawaban: <code>Rp1,5 miliar</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus <em>derating/rerating</em> bejana tekan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.C dan menjadi landasan menuju Subbab 11.E. Merujuk API 510 (2022) Bagian 7.3 & 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mengganti bejana dengan desain <code>25 bar</code> padahal unit selamanya hanya membutuhkan <code>12 bar</code>.</p>
</details>
<details>
<summary><h3>E. Studi Kasus 5: Sintesis Pelajaran dari Empat Aset Statik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.E: Merangkum prinsip pengambilan keputusan praktis dari seluruh studi kasus lapangan. Batas: Sintesis pembelajaran studi kasus aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum prinsip pengambilan keputusan praktis dari seluruh studi kasus lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akurasi data <em>grid/MFL</em> mencegah salah diagnosis.</li>
    <li>Perbaikan selalu harus disertai pengendalian akar masalah korosi/erosi.</li>
    <li><em>Rerating</em> dan perbaikan sementara tersertifikasi adalah opsi sah yang menghemat modal.</li>
    <li>Dokumentasi rapi memudahkan siklus inspeksi berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target kualitas: <code>100%</code> kasus perbaikan menutup akar penyebab (<em>root cause</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Verifikasi hasil ukur sebelum memilih solusi. (2) Pertimbangkan 4 opsi (<em>run, rerate, repair, replace</em>). (3) Catat semua keputusan di <em>dossier</em> aset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 4 studi kasus, pendekatan berbasis kode dan <em>FFS</em> menghindari biaya tak perlu sebesar <code>Rp1,8 miliar</code> dengan total biaya inspeksi/rekayasa <code>Rp150 juta</code> (rasio manfaat <code>12×</code>). Latihan: Berapa persen penghematan dari total biaya <code>Rp1,95 miliar</code> skenario penggantian penuh? Jawaban: <code>1.800 / 1.950 × 100% ≈ 92,3%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis pembelajaran studi kasus aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.D dan menjadi landasan menuju Subbab 12.A. Merujuk API 510 (2022), API 570 (2024), API 653 (2014), dan API 579-1 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbaiki kerusakan berulang kali tanpa menyentuh sumber korosi atau erosi utamanya.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Metode Perbaikan, Pengelasan, dan Rerating</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mencakup 5 subbab (A s.d. E) dengan fokus pada Metode Perbaikan, Pengelasan, dan Rerating: Memilih metode perbaikan permanen yang paling aman dan ekonomis sesuai luas kerusakan hingga Menjamin perubahan <em>MAWP</em> atau suhu desain memenuhi seluruh syarat teknis dan keselamatan.</p>
<details>
<summary><h3>A. Pemilihan Repair: Weld Build-Up, Insert Plate, dan Cut-Out</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.A: Memilih metode perbaikan permanen yang paling aman dan ekonomis sesuai luas kerusakan. Batas: Seleksi metode perbaikan permanen aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode perbaikan permanen yang paling aman dan ekonomis sesuai luas kerusakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Weld build-up</em>: untuk <em>pitting</em> kecil atau kehilangan tebal dangkal di area terbatas.</li>
    <li><em>Flush-welded insert plate</em>: untuk area korosi sedang-luas pada dinding bejana atau tangki.</li>
    <li><em>Pipe spool cut-out</em>: penggantian penuh segmen pipa yang rusak.</li>
    <li>Kesesuaian prosedur las (<em>WPS/PQR</em>) dengan material dasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas praktis: jika area perbaikan <code>&gt; 20-30%</code> panel, <em>insert plate</em> atau ganti segmen lebih ekonomis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Petakan batas luas kerusakan dan cek tebal logam sehat di sekitarnya. (2) Pilih metode perbaikan permanen sesuai kode. (3) Pastikan juru las bersertifikat sesuai <em>WPS</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>pipe spool</em> sepanjang <code>3 m</code> memiliki <code>6</code> lubang <em>pitting</em> berjarak dekat. Biaya <em>weld build-up</em> dan <em>NDE</em> <code>Rp24 juta</code>, sedangkan <em>cut-out</em> ganti <em>spool</em> baru <code>Rp18 juta</code>. Ganti penuh hemat <code>Rp6 juta</code> (<code>25%</code>) sekaligus bebas tegangan sisa tambalan. Latihan: Berapa biaya rata-rata per <em>pit</em> jika tetap ditambal? Jawaban: <code>24 / 6 = Rp4 juta/pit</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Seleksi metode perbaikan permanen aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 11.E dan menjadi landasan menuju Subbab 12.B. Merujuk API 510 (2022) Bagian 8.1 dan API 570 (2024) Bagian 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambal berulang kali satu segmen pipa tipis yang sebenarnya lebih murah dan aman diganti utuh.</p>
</details>
<details>
<summary><h3>B. Hot Tapping dan Perbaikan On-Stream (Risiko Burn-Through)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.B: Menjelaskan syarat keamanan pengelasan saat pipa masih bertekanan dan berisi fluida mengalir. Batas: Keselamatan pengelasan <em>on-stream</em> dan <em>hot tap</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat keamanan pengelasan saat pipa masih bertekanan dan berisi fluida mengalir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua risiko utama: <em>burn-through</em> (dinding terlalu tipis tembus saat dilas) dan <em>hydrogen cracking</em> (laju pendinginan cepat oleh aliran fluida).</li>
    <li>Batas minimum tebal aman las <em>on-stream</em> umumnya <code>&gt;= 4,8 mm</code> (<code>0,1875 inch</code>) atau sesuai analisis panas.</li>
    <li>Wajib memastikan aliran fluida kontinu untuk membuang panas pengelasan.</li>
    <li>Penggunaan elektroda <em>low-hydrogen</em> dan <em>preheat</em> terkendali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat tebal <em>burn-through</em>: $t_{\text{aktual}} \ge t_{\text{aman,las}}$ (umumnya <code>4,8-6,4 mm</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lakukan <em>UT scanning</em> ketat di sepanjang jalur las yang direncanakan. (2) Pastikan aliran fluida tidak berhenti atau terjebak udara. (3) Terapkan prosedur las <em>in-service</em> tersertifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jalur las <em>branch sleeve</em> sepanjang <code>400 mm</code> diukur tiap <code>25 mm</code> (<code>17</code> titik). Semua titik berada di antara <code>5,2 - 6,8 mm</code> (<code>&gt; 4,8 mm</code>, aman dari <em>burn-through</em>). Latihan: Bila <code>2</code> titik hanya <code>3,9 mm</code>, berapa persen jalur yang gagal syarat? Jawaban: <code>2/17 × 100% ≈ 11,8%</code> (dilarang las di titik tersebut).</p>
  <h4>Batas Cakupan</h4>
  <p>Keselamatan pengelasan <em>on-stream</em> dan <em>hot tap</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.A dan menjadi landasan menuju Subbab 12.C. Merujuk API 570 (2024) Bagian 8.2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelas pipa berisi gas mudah terbakar di area korosi yang ketebalannya belum dipindai <em>UT</em>.</p>
</details>
<details>
<summary><h3>C. Composite Wrap dan Engineered Leak Clamp</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.C: Mengevaluasi solusi perbaikan non-las sementara untuk mengendalikan penipisan atau kebocoran kecil. Batas: Aplikasi <em>composite wrap</em> sebagai perbaikan sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi solusi perbaikan non-las sementara untuk mengendalikan penipisan atau kebocoran kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Composite wrap</em> (serat kaca/karbon + resin epoksi) untuk memulihkan kekuatan penahan tekanan pipa tipis.</li>
    <li>Desain wajib mengacu pada <em>ASME PCC-2</em> atau <em>ISO 24817</em>.</li>
    <li>Batas suhu operasi resin dan ketahanan kimia fluida.</li>
    <li>Kewajiban inspeksi berkala dan jadwal penggantian permanen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Umur desain <em>composite wrap</em>: umumnya <code>2-5 tahun</code> (sementara) hingga jadwal <em>turnaround</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan persiapan permukaan (<em>surface blasting</em> Sa 2,5) sesuai spesifikasi pabrikan. (2) Hitung jumlah lapisan serat berdasarkan tekanan dan diameter. (3) Pasang <em>tag</em> tanggal kedaluwarsa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan pipa <code>DN150</code> bocor kecil memakai <em>composite wrap</em> membutuhkan <code>8</code> lapisan serat dengan tebal <code>1,2 mm/lapis</code> -> total tebal lapisan <code>9,6 mm</code>. Jika waktu <em>curing</em> <code>24 jam</code> pada suhu ruang, pipa dapat beroperasi aman kembali dalam <code>1 hari</code>. Latihan: Jika biaya <em>wrap</em> <code>Rp30 juta</code> dibanding <em>shutdown</em> darurat <code>Rp300 juta</code>, berapa persen biayanya? Jawaban: <code>30/300 = 10%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi <em>composite wrap</em> sebagai perbaikan sementara.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.B dan menjadi landasan menuju Subbab 12.D. Merujuk API 570 (2024) Bagian 8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang lilitan komposit pada pipa berkarat basah tanpa <em>surface preparation</em> sehingga ikatan lepas.</p>
</details>
<details>
<summary><h3>D. Prosedur Perlakuan Panas Pasca-Las (PWHT) dan Hardness Check</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.D: Menjelaskan kapan <em>PWHT</em> wajib untuk menurunkan tegangan sisa las dan mencegah retak <em>SCC</em>. Batas: Pengendalian <em>PWHT</em> dan uji kekerasan pasca-las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan <em>PWHT</em> wajib untuk menurunkan tegangan sisa las dan mencegah retak <em>SCC</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan <em>PWHT</em>: melepaskan tegangan sisa pengelasan dan melunakkan zona <em>HAZ</em>.</li>
    <li>Wajib untuk material tebal, layanan amina/kaustik/H2S basah sesuai kode.</li>
    <li>Verifikasi keberhasilan menggunakan grafik termokopel dan uji kekerasan (<em>hardness</em> <code>&lt; 200-237 HB</code> tergantung layanan).</li>
    <li>Pengecualian terbatas menggunakan teknik <em>temper-bead welding</em> bila <em>PWHT</em> tak memungkinkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kekerasan khas layanan asam (<em>wet H2S</em>): maksimal <code>200 HB</code> (atau <code>22 HRC</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pasang termokopel terkalibrasi di zona las dan catat laju pemanasan/holding/pendinginan. (2) Lakukan uji kekerasan portabel setelah dingin. (3) Dokumentasikan grafik <em>PWHT</em> di <em>dossier</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil uji kekerasan pada <em>HAZ</em> las perbaikan tanpa <em>PWHT</em> menunjukkan <code>265 HB</code>, jauh di atas batas <code>200 HB</code> (<code>+32,5%</code>). Setelah <em>PWHT</em> <code>620 °C</code> selama <code>2 jam</code>, kekerasan turun menjadi <code>185 HB</code> (aman). Latihan: Berapa penurunan persentase kekerasannya? Jawaban: <code>(265 - 185)/265 × 100% ≈ 30,2%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengendalian <em>PWHT</em> dan uji kekerasan pasca-las.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.C dan menjadi landasan menuju Subbab 12.E. Merujuk API 510 (2022) Bagian 8.1.6 dan API 570 (2024) Bagian 8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan <em>PWHT</em> pada perbaikan bejana layanan amina demi menghemat <code>1 hari</code> jadwal <em>shutdown</em>.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Sebelum Melaksanakan Rerating Tekanan/Suhu</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.E: Menjamin perubahan <em>MAWP</em> atau suhu desain memenuhi seluruh syarat teknis dan keselamatan. Batas: Persyaratan teknis <em>rerating</em> bejana/pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin perubahan <em>MAWP</em> atau suhu desain memenuhi seluruh syarat teknis dan keselamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa kecukupan tebal <em>shell, head, flange rating,</em> dan <em>nozzle</em> pada kondisi baru.</li>
    <li>Lakukan <em>pressure test</em> ulang (bila <em>rerating</em> menaikkan tekanan).</li>
    <li>Sesuaikan <em>set pressure PSV</em> dan batas <em>DCS/IOW</em>.</li>
    <li>Pasang <em>rerating nameplate</em> resmi di samping pelat asli.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin uji: bila <em>rerating</em> naik, <em>hydrotest</em> umumnya <code>1,3 × MAWP_baru</code> × rasio tegangan suhu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung ulang seluruh komponen penahan tekanan. (2) Verifikasi <em>rating</em> flensa (Class 150/300/600). (3) Perbarui dokumen <em>U-1/dossier</em> dan pelat identitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana dinaikkan <em>MAWP</em>-nya dari <code>10 bar</code> menjadi <code>12 bar</code> (<code>+20%</code>). Uji hidrostatik baru wajib dijalankan pada <code>1,3 × 12 = 15,6 bar</code> (asumsi rasio tegangan <code>1,0</code>). Latihan: Berapa kenaikan tekanan uji dibanding uji lama <code>13 bar</code>? Jawaban: <code>15,6 - 13,0 = +2,6 bar</code> (<code>+20%</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Persyaratan teknis <em>rerating</em> bejana/pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.D dan menjadi landasan menuju Subbab 13.A. Merujuk API 510 (2022) Bagian 8.2 dan API 570 (2024) Bagian 8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan <em>MAWP</em> bejana tanpa mengecek batas <em>pressure-temperature rating</em> flensa.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Prioritas Perbaikan Versus Lanjut Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab 13 mencakup 5 subbab (A s.d. E) dengan fokus pada Prioritas Perbaikan Versus Lanjut Operasi: Menyediakan kerangka keputusan objektif saat aset statik mengalami degradasi hingga Menutup proses keputusan dengan jejak persetujuan lintas fungsi yang transparan.</p>
<details>
<summary><h3>A. Matriks Keputusan Empat Opsi: Run, Rerate, Repair, Replace</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.A: Menyediakan kerangka keputusan objektif saat aset statik mengalami degradasi. Batas: Kerangka keputusan 4 opsi integritas aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan kerangka keputusan objektif saat aset statik mengalami degradasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Run as-is</em>: memenuhi kode atau lolos <em>FFS</em> dengan <em>RSF >= 0,90</em>.</li>
    <li><em>Rerate/Derate</em>: lolos <em>FFS</em> pada tekanan/suhu lebih rendah yang masih diterima proses.</li>
    <li><em>Repair</em>: cacat lokal, struktur sehat, biaya perbaikan jauh di bawah ganti baru.</li>
    <li><em>Replace</em>: degradasi luas, <em>RL</em> pendek, biaya perbaikan <code>&gt; 50-60%</code> aset baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan rasio biaya: bila $C_{\text{repair}} / C_{\text{replace}} &gt; 0{,}60$, pertimbangkan kuat ganti baru (<em>replace</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Verifikasi kelayakan teknis keselamatan (tidak dapat ditawar). (2) Bandingkan biaya dan masa pakai sisa keempat opsi. (3) Dokumentasikan alasan keputusan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki kecil memiliki estimasi perbaikan total <code>Rp320 juta</code> vs beli tangki baru <code>Rp500 juta</code> (<code>320/500 = 64% &gt; 60%</code>). Opsi <strong>Replace</strong> lebih menguntungkan karena memberi umur desain baru <code>20 tahun</code>. Latihan: Jika biaya perbaikan hanya <code>Rp100 juta</code> (<code>20%</code>) untuk menambah umur <code>8 tahun</code>, opsi mana yang lebih logis? Jawaban: <strong>Repair</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kerangka keputusan 4 opsi integritas aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 12.E dan menjadi landasan menuju Subbab 13.B. Merujuk API 510 (2022) Bagian 7-8 dan API 579-1 (2021) Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memilih <em>Repair</em> tambal sulam meski total biayanya sudah melebihi <code>70%</code> harga beli baru.</p>
</details>
<details>
<summary><h3>B. Menilai Risiko Operasi Bersyarat (Conditional Operation)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.B: Menetapkan kontrol ketat bila aset diizinkan lanjut beroperasi sementara sambil menunggu <em>turnaround</em>. Batas: Kontrol keselamatan pada operasi bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan kontrol ketat bila aset diizinkan lanjut beroperasi sementara sambil menunggu <em>turnaround</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wajib didukung perhitungan <em>FFS</em> tertulis dan disahkan <em>Chief Inspector/AI</em>.</li>
    <li>Pembatasan tekanan/suhu operasi (<em>IOW</em> sementara).</li>
    <li>Peningkatan frekuensi pemantauan (<em>UT</em> bulanan/triwulanan atau <em>leak box</em>).</li>
    <li>Rencana tanggap darurat dan isolasi bila terjadi rembesan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Durasi operasi bersyarat: wajib memiliki tanggal batas akhir (<em>sunset date</em>) yang tegas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terbitkan dokumen <em>conditional operation</em> resmi. (2) Aktifkan batas tekanan sementara dan jadwal <em>UT</em> ekstra. (3) Tutup dokumen dengan perbaikan permanen pada <em>turnaround</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pipa diizinkan beroperasi bersyarat selama <code>12 bulan</code> dengan inspeksi <em>UT</em> tiap <code>3 bulan</code> (<code>4</code> kali uji @ <code>Rp3 juta = Rp12 juta</code>). Bila laju korosi melonjak <code>&gt; 50%</code> dari asumsi, <em>shutdown</em> otomatis dipicu. Latihan: Berapa total biaya pemantauan ekstra dibanding <em>unplanned shutdown</em> <code>Rp300 juta</code>? Jawaban: <code>12 / 300 × 100% = 4%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol keselamatan pada operasi bersyarat.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.A dan menjadi landasan menuju Subbab 13.C. Merujuk API 579-1/ASME FFS-1 (2021) Part 1-2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui lanjut operasi bersyarat tanpa memasang jadwal pemantauan <em>UT</em> tambahan.</p>
</details>
<details>
<summary><h3>C. Menghitung Skor Prioritas Perbaikan pada Turnaround</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.C: Mengurutkan puluhan pekerjaan perbaikan aset statik saat waktu dan tenaga las terbatas. Batas: Prioritas eksekusi perbaikan saat <em>turnaround</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan puluhan pekerjaan perbaikan aset statik saat waktu dan tenaga las terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kriteria utama: keselamatan/K3 (wajib), risiko kebocoran (<code>PoF × CoF</code>), dan kesiapan material/jalur kritis.</li>
    <li>Pemisahan pekerjaan <em>mandatory</em> (gagal kode/FFS) vs <em>discretionary</em> (pencegahan jangka panjang).</li>
    <li>Penggunaan analisis <em>Pareto</em> untuk mengamankan jalur kritis <em>turnaround</em>.</li>
    <li>Cadangan waktu (<em>buffer</em>) untuk temuan kejutan (<em>discovery work</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi cadangan <em>turnaround</em>: siapkan <code>15-20%</code> jam las untuk temuan kejutan pasca-pembukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Dahulukan <code>100%</code> pekerjaan <em>mandatory</em> keselamatan. (2) Urutkan sisanya berdasarkan skor penurunan risiko per jam las. (3) Sisakan <em>buffer</em> tenaga untuk <em>discovery work</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jadwal <em>turnaround</em> menyediakan <code>1.000 jam</code> tukang las. Sebanyak <code>650 jam</code> dialokasikan ke item <em>mandatory</em> (<code>65%</code>), <code>150 jam</code> ke pencegahan <em>discretionary</em> (<code>15%</code>), dan <code>200 jam</code> (<code>20%</code>) sebagai cadangan <em>discovery</em>. Latihan: Bila temuan kejutan ternyata butuh <code>180 jam</code>, apakah cadangan mencukupi? Jawaban: Ya, masih sisa <code>20 jam</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Prioritas eksekusi perbaikan saat <em>turnaround</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.B dan menjadi landasan menuju Subbab 13.D. Merujuk API 510 (2022) Bagian 6-8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi <code>100%</code> jadwal <em>turnaround</em> tanpa cadangan waktu sehingga temuan korosi baru langsung membuat proyek molor.</p>
</details>
<details>
<summary><h3>D. Menghindari Perbaikan Berlebihan (Over-Repair) pada Aset Tua</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.D: Menyeimbangkan standar keandalan dengan sisa umur ekonomis pabrik. Batas: Penyelarasan skala perbaikan terhadap sisa umur bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyeimbangkan standar keandalan dengan sisa umur ekonomis pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan menghabiskan biaya perbaikan <code>20 tahun</code> pada lini produksi yang akan ditutup <code>3 tahun</code> lagi.</li>
    <li>Kesesuaian spesifikasi perbaikan dengan <em>horizon</em> bisnis unit.</li>
    <li>Tetap dilarang menurunkan standar keselamatan K3 meskipun sisa umur pabrik pendek.</li>
    <li>Koordinasi erat dengan tim perencanaan strategis pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas investasi: sesuaikan umur desain perbaikan terhadap <code>min(umur teknis, sisa umur bisnis)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek rencana horizon operasi unit dari manajemen. (2) Pilih opsi perbaikan aman yang paling proporsional dengan horizon tersebut. (3) Pastikan tetap memenuhi batas <em>safety</em> penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit lama akan dipensiunkan dalam <code>3 tahun</code>. Mengganti penuh penukar panas seharga <code>Rp600 juta</code> (<em>umur 20 tahun</em>) tidak ekonomis dibanding <em>plugging</em> tabung + perbaikan lokal <code>Rp80 juta</code> yang aman bertahan <code>5 tahun</code>. Penghematan bersih = <code>520 juta</code>. Latihan: Berapa biaya per tahun kedua opsi terhadap horizon <code>3 tahun</code>? Jawaban: <code>600/3 = Rp200 juta/thn</code> vs <code>80/3 ≈ Rp26,7 juta/thn</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelarasan skala perbaikan terhadap sisa umur bisnis.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.C dan menjadi landasan menuju Subbab 13.E. Merujuk API 510 (2022) Bagian 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang perbaikan mahal berumur panjang pada aset yang sudah dijadwalkan <em>decommissioning</em>.</p>
</details>
<details>
<summary><h3>E. Ringkasan Pengesahan Keputusan Akhir Perbaikan vs Operasi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.E: Menutup proses keputusan dengan jejak persetujuan lintas fungsi yang transparan. Batas: Tata kelola pengesahan keputusan integritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup proses keputusan dengan jejak persetujuan lintas fungsi yang transparan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persetujuan tiga pihak: <em>Authorized Inspector/Integrity</em>, <em>Operations Manager</em>, dan <em>Plant Manager</em>.</li>
    <li>Ringkasan satu lembar: masalah, evaluasi kode/<em>FFS</em>, pilihan opsi, biaya, dan batas waktu berlaku.</li>
    <li>Tautan ke <em>work order</em> perbaikan atau jadwal <em>re-inspection</em>.</li>
    <li>Arsip permanen dalam <em>asset dossier</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target disiplin: <code>100%</code> keputusan aset <em>High</em> memiliki tanda tangan persetujuan resmi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun lembar keputusan 1 halaman. (2) Verifikasi kesesuaian dengan <em>IOW</em> dan <em>PSV</em>. (3) Unggah versi bertanda tangan ke <em>IDMS</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>15</code> keputusan perbaikan/<em>rerating</em> besar tahun ini, <code>15</code> memiliki persetujuan tertulis tiga pihak (<code>100%</code>), dengan rata-rata waktu tinjau <code>2 hari kerja</code>. Latihan: Berapa total hari kerja untuk <code>15</code> keputusan bila dikerjakan berurutan? Jawaban: <code>15 × 2 = 30 hari kerja</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola pengesahan keputusan integritas.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.D dan menjadi landasan menuju Subbab 14.A. Merujuk API 510 (2022) Bagian 4 & 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui penundaan perbaikan besar hanya lewat persetujuan lisan di lapangan.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Uji Tekanan (Pressure Testing) dan Keselamatan Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab 14 mencakup 5 subbab (A s.d. E) dengan fokus pada Uji Tekanan (Pressure Testing) dan Keselamatan Kerja: Memahami bahaya besar energi tersimpan pada uji pneumatik dibanding uji air (<em>hydrotest</em>) hingga Memastikan seluruh <em>blind</em>, katup, instrumen, dan <em>PSV</em> kembali normal sebelum mesin dijalankan.</p>
<details>
<summary><h3>A. Hydrostatic Test vs Pneumatic Test: Kapan dan Risikonya</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.A: Memahami bahaya besar energi tersimpan pada uji pneumatik dibanding uji air (<em>hydrotest</em>). Batas: Pemilihan metode uji tekanan dan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bahaya besar energi tersimpan pada uji pneumatik dibanding uji air (<em>hydrotest</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Hydrostatic test</em> (air): fluida hampir tak termampatkan; bila pecah, tekanan jatuh seketika.</li>
    <li><em>Pneumatic test</em> (udara/nitrogen): gas termampatkan menyimpan energi ledak tinggi (sangat berbahaya).</li>
    <li>Tekanan uji lazim: <code>1,3 × MAWP</code> (hydrotest) dan <code>1,1 × MAWP</code> (pneumatic) sesuai kode konstruksi.</li>
    <li>Uji pneumatik hanya dipakai bila <em>hydrotest</em> tak mungkin (misal beban berat pondasi atau sisa air merusak katalis).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan energi tersimpan: uji pneumatik dapat menyimpan <code>~100-500×</code> energi ledak lebih besar dari <em>hydrotest</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Selalu utamakan <em>hydrostatic test</em>. (2) Jika wajib pneumatik, terapkan zona aman eksklusi, <em>NDT</em> ketat terlebih dahulu, dan persetujuan manajemen puncak. (3) Naikan tekanan bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bejana <code>MAWP = 10 bar</code> diuji <em>hydrotest</em> pada <code>1,3 × 10 = 13,0 bar</code>, sedangkan <em>pneumatic</em> pada <code>1,1 × 10 = 11,0 bar</code>. Latihan: Jika rasio tegangan izin suhu ruang terhadap suhu desain adalah <code>1,15</code>, berapa tekanan <em>hydrotest</em> terkoreksinya? Jawaban: <code>1,3 × 10 × 1,15 = 14,95 bar</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan metode uji tekanan dan keselamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 13.E dan menjadi landasan menuju Subbab 14.B. Merujuk API 510 (2022) Bagian 8.1.7 dan API 570 (2024) Bagian 8.2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai udara bertekanan pabrik untuk 'uji bocor cepat' pipa baru tanpa zona aman dan tanpa prosedur pneumatik resmi.</p>
</details>
<details>
<summary><h3>B. Pencegahan Patah Getas Saat Hydrotest (Suhu Air Uji)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.B: Memastikan suhu logam selama uji tekanan cukup hangat untuk menghindari patah getas mendadak. Batas: Pencegahan <em>brittle fracture</em> saat uji tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan suhu logam selama uji tekanan cukup hangat untuk menghindari patah getas mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu logam minimum uji (<em>minimum test temperature</em>) terkait <em>MDMT</em> material.</li>
    <li>Pedoman umum: suhu air uji minimal <code>17 °C</code> (<code>30 °F</code>) di atas <em>MDMT</em> (untuk baja karbon tebal tertentu).</li>
    <li>Risiko uji di malam hari atau cuaca dingin pada baja tebal tua.</li>
    <li>Pengecekan suhu kulit logam dengan termometer kontak sebelum tekanan dinaikkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan suhu aman (ASME/API): $T_{\text{uji}} \ge MDMT + 17^\circ\text{C}$ (bila berlaku).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa nilai <em>MDMT</em> pada <em>U-1 form</em> dan ketebalan dinding. (2) Ukur suhu air dan permukaan logam. (3) Tunda uji atau hangatkan air bila suhu terlalu rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana memiliki <em>MDMT</em> <code>-5 °C</code> dan mensyaratkan margin <code>+17 °C</code>, sehingga suhu uji minimum = <code>-5 + 17 = 12 °C</code>. Jika suhu malam hari <code>10 °C</code>, uji wajib ditunda atau air dipanaskan. Latihan: Berapa selisih kurang suhu yang harus dinaikkan? Jawaban: <code>12 - 10 = 2 °C</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencegahan <em>brittle fracture</em> saat uji tekanan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.A dan menjadi landasan menuju Subbab 14.C. Merujuk API 510 (2022) Bagian 5.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaksanakan <em>hydrotest</em> subuh menggunakan air dingin pada bejana baja karbon tebal tanpa mengecek <em>MDMT</em>.</p>
</details>
<details>
<summary><h3>C. Substitusi Uji Tekanan dengan NDE Alternatif</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.C: Memahami syarat ketat ketika <em>NDE</em> (seperti <em>RT/PAUT</em> <code>100%</code>) dipakai menggantikan <em>pressure test</em>. Batas: Syarat alternatif <em>NDE</em> pengganti uji tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami syarat ketat ketika <em>NDE</em> (seperti <em>RT/PAUT</em> <code>100%</code>) dipakai menggantikan <em>pressure test</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persetujuan tertulis wajib dari <em>Pressure Equipment Engineer</em> dan <em>Authorized Inspector</em>.</li>
    <li>Umumnya dipakai pada perbaikan <em>tie-in</em> pipa atau sambungan akhir (<em>closure weld</em>).</li>
    <li>Kewajiban pemeriksaan volumetrik (<code>RT/UT</code>) plus permukaan (<code>MT/PT</code>).</li>
    <li>Pencatatan pengecualian di laporan perbaikan akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi pengganti: <code>100% volumetrik (RT/PAUT) + 100% permukaan (MT/PT)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Dokumentasikan alasan teknis mengapa <em>hydrotest</em> tidak praktis. (2) Lakukan <em>NDE</em> berlapis pada las penutup. (3) Dapatkan tanda tangan pengesahan <em>Engineer + AI</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggantian segmen <em>tie-in</em> pipa menghindari pengisian air <code>20 m³</code> dan pengeringan <code>2 hari</code> dengan menjalankan <em>RT + MT 100%</em> seharga <code>Rp12 juta</code> (vs biaya <em>hydrotest + drying</em> <code>Rp50 juta</code>). Penghematan = <code>Rp38 juta</code> (<code>76%</code>). Latihan: Bila ada <code>3</code> sambungan <em>tie-in</em>, berapa total penghematannya? Jawaban: <code>3 × 38 = Rp114 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat alternatif <em>NDE</em> pengganti uji tekanan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.B dan menjadi landasan menuju Subbab 14.D. Merujuk API 510 (2022) Bagian 8.1.7 dan API 570 (2024) Bagian 8.2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan <em>hydrotest</em> begitu saja hanya demi mengejar jadwal tanpa menggantinya dengan <em>NDE</em> berlapis.</p>
</details>
<details>
<summary><h3>D. Keselamatan Kerja Saat Pengisian, Venting, dan Pembuangan Air Uji</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.D: Mencegah kegagalan vakum dan kelebihan beban fondasi saat mengisi dan mengosongkan tangki/bejana. Batas: Keselamatan struktur saat pengisian/pengosongan uji air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kegagalan vakum dan kelebihan beban fondasi saat mengisi dan mengosongkan tangki/bejana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu buka <em>high-point vent</em> saat mengisi air agar tidak ada udara terjebak.</li>
    <li>Selalu buka <em>vent</em> saat menguras air agar tangki/bejana tidak kolaps akibat tekanan vakum.</li>
    <li>Verifikasi kapasitas beban fondasi dan <em>pipe support</em> untuk menopang berat air (<code>1.000 kg/m³</code>).</li>
    <li>Pengelolaan pembuangan air uji yang mungkin mengandung residu hidrokarbon/inhibitor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban air tambahan: $m_{\text{air}} = V_{\text{bejana}} \times 1.000\text{ kg/m}^3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa kapasitas <em>pipe support</em> (<em>spring hanger</em> dikunci sementara bila perlu). (2) Pastikan <em>vent</em> atas terbuka lebar saat <em>filling</em> dan <em>draining</em>. (3) Uji kualitas air buangan sebelum dilepas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pipa gas <code>DN400</code> sepanjang <code>100 m</code> (luas penampang ≈ <code>0,126 m²</code>, volume <code>12,6 m³</code>) saat diisi air akan menanggung berat air <code>12,6 ton</code> (<code>126 kg/m</code>). Jika <em>support</em> hanya dirancang untuk gas ringan, pipa bisa melendut! Latihan: Berapa berat air untuk <code>50 m</code> pipa tersebut? Jawaban: <code>6,3 ton</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Keselamatan struktur saat pengisian/pengosongan uji air.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.C dan menjadi landasan menuju Subbab 14.E. Merujuk API 510 (2022) Bagian 5.8 dan API 653 (2014) Bagian 12.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguras air <em>hydrotest</em> dari tangki besar dengan seluruh lubang <em>vent</em> atas masih tertutup rapat.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Akhir Pengembalian Operasi (PSSR)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.E: Memastikan seluruh <em>blind</em>, katup, instrumen, dan <em>PSV</em> kembali normal sebelum mesin dijalankan. Batas: Gerbang akhir keselamatan <em>PSSR</em> pasca-uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh <em>blind</em>, katup, instrumen, dan <em>PSV</em> kembali normal sebelum mesin dijalankan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencabutan seluruh <em>spade/blind</em> pengujian sesuai <em>blind list</em>.</li>
    <li>Pemasangan kembali <em>PSV</em> dengan segel kalibrasi aktif.</li>
    <li>Pengeringan sisa air uji untuk mencegah korosi dan <em>water hammer</em>.</li>
    <li>Tanda tangan <em>Pre-Startup Safety Review</em> (<em>PSSR</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan <em>PSSR</em>: <code>100%</code> <em>blind</em> tercatat dicabut dan <code>PSV</code> terverifikasi terbuka jalur masuknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cocokkan <em>blind list</em> baris demi baris. (2) Cek jalur isolasi di bawah <em>PSV</em> terkunci terbuka (<em>car seal open</em>). (3) Lakukan <em>leak check</em> tekanan rendah dengan fluida kerja saat <em>startup</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada daftar <em>12</em> <em>blind</em> uji tekanan, <code>12</code> dicabut dan diverifikasi dua orang (<code>100%</code>). Satu <em>blind</em> yang tertinggal dapat memblokir aliran dan memicu <em>overpressure</em>. Latihan: Berapa persen kelengkapan jika <code>1</code> <em>blind</em> belum diverifikasi? Jawaban: <code>11/12 × 100% ≈ 91,7%</code> (dilarang <em>startup</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Gerbang akhir keselamatan <em>PSSR</em> pasca-uji.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.D dan menjadi landasan menuju Subbab 15.A. Merujuk API 510 (2022) Bagian 5-8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai <em>startup</em> sebelum memeriksa apakah katup isolasi <em>PSV</em> sudah dikembalikan ke posisi terbuka.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Daftar Periksa Audit Cepat Kesiapan Inspeksi Aset Statik</h2></summary>
<p><strong>Catatan:</strong> Bab 15 mencakup 5 subbab (A s.d. E) dengan fokus pada Daftar Periksa Audit Cepat Kesiapan Inspeksi Aset Statik: Memverifikasi legalitas sertifikasi tim serta kelengkapan gambar dan <em>U-1 form</em> hingga Menggabungkan hasil keempat audit cepat menjadi satu indeks kesiapan inspeksi pabrik.</p>
<details>
<summary><h3>A. Audit 1: Kelengkapan Sertifikat Inspektor dan Dossier Aset</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.A: Memverifikasi legalitas sertifikasi tim serta kelengkapan gambar dan <em>U-1 form</em>. Batas: Audit kesiapan dokumen dan sertifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi legalitas sertifikasi tim serta kelengkapan gambar dan <em>U-1 form</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masa berlaku sertifikasi <code>API 510/570/653</code> dan personel <code>NDT</code>.</li>
    <li>Kelengkapan <em>as-built isometric</em> dan <em>U-1 form</em> untuk aset kritis.</li>
    <li>Arsip laporan perbaikan las dan grafik <em>PWHT</em>.</li>
    <li>Ketersediaan <em>hardcopy/digital</em> siap saji saat inspeksi regulator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor audit: <code>(Jumlah aset dengan dossier lengkap / Total aset sampel) × 100%</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek tanggal kedaluwarsa sertifikat seluruh personel. (2) Uji sampel <code>10</code> <em>dossier</em> aset kritis. (3) Buat daftar kekurangan untuk dilengkapi sebelum audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari sampel <code>10</code> <em>dossier</em> bejana, <code>9</code> lengkap (<code>90%</code>) dan <code>1</code> kehilangan grafik <em>PWHT</em> perbaikan 5 tahun lalu. Latihan: Jika ada <code>40</code> bejana dan proporsi serupa, perkiraan berapa <em>dossier</em> yang perlu ditelusuri? Jawaban: <code>10% × 40 = 4 dossier</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit kesiapan dokumen dan sertifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 14.E dan menjadi landasan menuju Subbab 15.B. Merujuk API 510 (2022) Bagian 4 & 7.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru menyadari sertifikat <em>API 510</em> inspektor sudah kedaluwarsa seminggu sebelum audit eksternal.</p>
</details>
<details>
<summary><h3>B. Audit 2: Akurasi Perhitungan t_min, RL, dan Interval Kode</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.B: Memeriksa ulang sampel hitungan ketebalan minimum dan sisa umur agar bebas galat rumus. Batas: Audit silang kalkulasi teknis <em>t_min</em> dan <em>RL</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa ulang sampel hitungan ketebalan minimum dan sisa umur agar bebas galat rumus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan nilai <code>P, R/D, S, E</code> dengan <em>datasheet</em>.</li>
    <li>Pemilihan laju korosi konservatif (<code>max(r_long, r_short)</code>).</li>
    <li>Kesesuaian pembatasan interval (<code>0,5 × RL</code> vs batas maksimum kode).</li>
    <li>Pengecekan satuan konsisten (<code>MPa/mm</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target akurasi hitung: <code>100%</code> sampel lolos tanpa galat aritmetika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung ulang manual <code>5</code> bejana dan <code>5</code> pipa menggunakan kalkulator. (2) Bandingkan dengan angka di <em>IDMS</em>. (3) Koreksi segera bila selisih <code>&gt; 5%</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>10</code> sampel perhitungan, <code>1</code> pipa memakai <code>r_long = 0,2</code> padahal <code>r_short = 0,4</code> sehingga jadwal inspeksinya terlalu panjang <code>2×</code>. Akurasi awal <code>9/10 = 90%</code>; setelah dikoreksi menjadi <code>100%</code>. Latihan: Jika <em>RL</em> semula dihitung <code>10 tahun</code>, berapa <em>RL</em> benarnya? Jawaban: <code>5 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit silang kalkulasi teknis <em>t_min</em> dan <em>RL</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.A dan menjadi landasan menuju Subbab 15.C. Merujuk API 510 (2022) Bagian 7.1 dan API 570 (2024) Bagian 7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan rumus Excel lama yang referensinya bergeser tanpa pernah diuji manual.</p>
</details>
<details>
<summary><h3>C. Audit 3: Kepatuhan Batas Inspeksi dan Tindak Lanjut Overdue</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.C: Mengecek apakah ada jadwal inspeksi kode yang terlewat tanpa <em>deferral</em> resmi. Batas: Audit kepatuhan jadwal inspeksi kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek apakah ada jadwal inspeksi kode yang terlewat tanpa <em>deferral</em> resmi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar <em>overdue inspection</em> untuk <em>bejana, pipa, tangki,</em> dan <em>PSV</em>.</li>
    <li>Kelengkapan tanda tangan <em>deferral</em> untuk setiap penundaan.</li>
    <li>Status penutupan perbaikan sementara (<em>temporary clamp/wrap</em>).</li>
    <li>Rekonsiliasi jadwal dengan kalender <em>turnaround</em> berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target kepatuhan: <code>0</code> <em>unapproved overdue</em> pada aset Kelas 1 dan bejana kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ekspor seluruh aset dengan <code>due date &lt; hari ini</code>. (2) Pisahkan yang punya izin <em>deferral</em> sah dan yang belum. (3) Eskalasi setiap item tak berizin ke manajemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>200</code> jadwal aset statik, <code>4</code> melewati tanggal jatuh tempo (<code>2%</code>). Sebanyak <code>3</code> memiliki dokumen <em>deferral</em> sah, dan <code>1</code> terlewat tanpa dokumen (<code>0,5%</code>, langsung diprioritaskan minggu ini). Latihan: Berapa persen jadwal yang sepenuhnya patuh (tepat waktu + <em>deferral</em> sah)? Jawaban: <code>199/200 = 99,5%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit kepatuhan jadwal inspeksi kode.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.B dan menjadi landasan menuju Subbab 15.D. Merujuk API 510 (2022) Bagian 6 dan API 570 (2024) Bagian 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan <code>temporary repair</code> melewati tanggal kedaluwarsanya tanpa jadwal penggantian permanen.</p>
</details>
<details>
<summary><h3>D. Audit 4: Kualitas Kalibrasi Alat UT dan Eksekusi CML Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.D: Memverifikasi keandalan pengukuran lapangan melalui pemeriksaan fisik langsung. Batas: Audit observasi lapangan <em>UT/CML</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keandalan pengukuran lapangan melalui pemeriksaan fisik langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek stiker kalibrasi tahunan dan <em>step wedge check</em> harian alat <em>UT</em>.</li>
    <li>Verifikasi fisik tanda <em>CML</em> pada <code>5</code> siku pipa acak.</li>
    <li>Kesesuaian pemakaian <em>couplant</em> suhu tinggi pada jalur panas.</li>
    <li>Keterbacaan foto dan catatan cacat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target kesesuaian lapangan: <code>100%</code> alat terkalibrasi dan <code>&gt;= 95%</code> <em>CML</em> teridentifikasi jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ikuti tim inspeksi selama <code>1 jam</code> di lapangan (<em>field observation</em>). (2) Cek prosedur kalibrasi dan pembersihan permukaan. (3) Beri umpan balik konstruktif langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>20</code> <em>CML</em> yang dicek fisik, <code>18</code> memiliki tanda jelas (<code>90%</code>) dan <code>2</code> catnya pudar sehingga inspektor sempat ragu lokasinya. Latihan: Jika pengecatan ulang <code>1</code> tanda butuh <code>5 menit</code>, berapa waktu memperbaiki <code>2</code> titik? Jawaban: <code>10 menit</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit observasi lapangan <em>UT/CML</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.C dan menjadi landasan menuju Subbab 15.E. Merujuk API 570 (2024) Bagian 5.6-5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membaca laporan <em>UT</em> di kantor tanpa pernah melihat cara pengambilan data di lapangan.</p>
</details>
<details>
<summary><h3>E. Audit 5: Skor Kesiapan Akhir dan Rencana Perbaikan Kuartalan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.E: Menggabungkan hasil keempat audit cepat menjadi satu indeks kesiapan inspeksi pabrik. Batas: Sintesis hasil audit kesiapan aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan hasil keempat audit cepat menjadi satu indeks kesiapan inspeksi pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skor gabungan dari: Dokumen/Sertifikat, Kalkulasi, Kepatuhan Jadwal, dan Lapangan.</li>
    <li>Prioritas perbaikan pada domain skor terendah.</li>
    <li>Penetapan <em>PIC</em> dan tenggat <code>30-60 hari</code>.</li>
    <li>Pemantauan tren peningkatan dari kuartal ke kuartal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks Kesiapan = <code>(S1 + S2 + S3 + S4) / 4</code> (target <code>&gt;= 95%</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung skor 4 domain audit. (2) Susun daftar aksi korektif singkat. (3) Tinjau kemajuan pada rapat integritas berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skor audit: Dokumen <code>90%</code>, Kalkulasi <code>100%</code>, Kepatuhan <code>99,5%</code>, Lapangan <code>90%</code>. Indeks kesiapan = <code>(90+100+99,5+90)/4 ≈ 94,9%</code>. Target <code>97%</code> dicapai dengan melengkapi <em>dossier</em> dan pengecatan ulang <em>CML</em>. Latihan: Berapa poin persen kenaikan yang dibutuhkan dari <code>94,9%</code> ke <code>97,0%</code>? Jawaban: <code>+2,1 poin persen</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis hasil audit kesiapan aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.D dan menjadi landasan menuju Subbab 16.A. Merujuk API 510 (2022), API 570 (2024), dan API 653 (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan tindak lanjut setelah skor audit terbit tanpa menyelesaikan temuan minor.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Pengelolaan Aset Tua, Rerating, dan Kode Pendukung</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mencakup 5 subbab (A s.d. E) dengan fokus pada Pengelolaan Aset Tua, Rerating, dan Kode Pendukung: Mengelola bejana dan pipa yang telah beroperasi melewati umur desain awal <code>20-25 tahun</code> hingga Menyusun peta jalan inspeksi multi-tahun agar anggaran dan waktu <em>turnaround</em> dapat diprediksi.</p>
<details>
<summary><h3>A. Strategi Pemantauan Aset Mendekati Akhir Umur Desain</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.A: Mengelola bejana dan pipa yang telah beroperasi melewati umur desain awal <code>20-25 tahun</code>. Batas: Pengelolaan umur lanjut (<em>life extension</em>) aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelola bejana dan pipa yang telah beroperasi melewati umur desain awal <code>20-25 tahun</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Umur desain bukan tanggal kedaluwarsa otomatis; aset bisa lanjut bila kondisi fisik sehat.</li>
    <li>Peningkatan fokus pada mekanisme terkait umur: <em>creep, fatigue, CUI,</em> dan kerapuhan las.</li>
    <li>Evaluasi ulang sisa umur dan <em>FFS</em> menyeluruh sebagai dasar <em>life extension</em>.</li>
    <li>Perbandingan biaya <em>life extension</em> terhadap ganti baru (Buku 43).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi <em>life extension</em>: wajib memverifikasi <code>t_actual</code>, <em>damage mechanisms</em>, dan uji material bila perlu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lakukan inspeksi menyeluruh (<em>baseline reset</em>) pada tahun ke-20. (2) Evaluasi setiap cacat dengan <em>API 579-1</em>. (3) Susun rencana pemantauan diperketat untuk <code>5-10 tahun</code> berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bejana berumur <code>25 tahun</code> memiliki <code>t_actual = 11,0 mm</code> (<code>t_min = 8,0 mm</code>) dan laju korosi <code>0,15 mm/thn</code>. Sisa umurnya = <code>(11,0 - 8,0)/0,15 = 20 tahun</code> lagi! Latihan: Berdasarkan aturan <em>API 510</em>, berapa interval inspeksi internal maksimumnya? Jawaban: <code>min(10; 10) = 10 tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan umur lanjut (<em>life extension</em>) aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 15.E dan menjadi landasan menuju Subbab 16.B. Merujuk API 510 (2022) Bagian 6-7 dan API 579-1 (2021) Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti bejana tua yang dindingnya masih sangat tebal hanya karena telah melewati <code>20 tahun</code>.</p>
</details>
<details>
<summary><h3>B. Verifikasi Material Aset Lama dengan PMI (Positive Material Identification)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.B: Mencegah kesalahan identifikasi paduan logam saat memperbaiki atau mengevaluasi aset tanpa sertifikat. Batas: Verifikasi material lapangan dengan <em>PMI</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan identifikasi paduan logam saat memperbaiki atau mengevaluasi aset tanpa sertifikat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan alat <em>XRF</em> atau <em>OES</em> portabel untuk membaca komposisi kimia paduan.</li>
    <li>Pengecekan sambungan las, <em>flange</em>, <em>nozzle</em>, dan <em>bolt</em> di layanan korosif.</li>
    <li>Menangkap kasus tertukarnya baja karbon dengan <em>low-alloy</em> (<code>Cr-Mo</code>) atau <em>SS 304/316</em>.</li>
    <li>Integrasi dengan pedoman <em>API RP 578</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan uji: <code>100%</code> komponen paduan pada perbaikan/penggantian baru di sistem kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bersihkan permukaan logam dari cat dan oksida. (2) Tembak dengan <em>XRF</em> selama beberapa detik untuk bacaan <code>%Cr, %Mo, %Ni</code>. (3) Beri tanda warna lulus <em>PMI</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat <em>turnaround</em>, uji <em>PMI</em> pada <code>40</code> baut/flensa sistem hidrogen menemukan <code>2</code> baut baja karbon biasa (<code>5%</code>) yang salah pasang di jalur <code>5Cr-0,5Mo</code>. Koreksi mencegah potensi kegagalan parah. Latihan: Jika biaya <em>PMI</em> <code>Rp250.000/titik</code>, berapa biaya total untuk <code>40</code> titik? Jawaban: <code>40 × 0,25 = Rp10 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi material lapangan dengan <em>PMI</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.A dan menjadi landasan menuju Subbab 16.C. Merujuk API 570 (2024) Bagian 5.5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang baut pengganti dari gudang pada jalur suhu tinggi tanpa verifikasi <em>grade</em> material.</p>
</details>
<details>
<summary><h3>C. Inspeksi dan Perbaikan Sistem Isolasi Termal dan Coating</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.C: Menjaga penghalang fisik pertama agar korosi atmosferik dan <em>CUI</em> tidak meluas. Batas: Pemeliharaan preventif <em>coating</em> dan insulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga penghalang fisik pertama agar korosi atmosferik dan <em>CUI</em> tidak meluas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbaikan cepat <em>jacketing</em> penyok, sambungan tanpa <em>sealant</em>, dan <em>caulking</em> retak.</li>
    <li>Prioritas cat ulang (<em>recoating</em>) saat kerusakan lapisan mencapai <code>~10%</code> sebelum karat dalam menyebar.</li>
    <li>Pemilihan sistem <em>coating</em> tahan suhu tinggi untuk layanan di bawah insulasi.</li>
    <li>Jadwal inspeksi visual rutin pasca-musim hujan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi biaya cat: <em>spot touch-up</em> di <code>&lt; 10%</code> kerusakan jauh lebih murah dibanding <em>full blasting</em> di <code>&gt; 40%</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Petakan area <em>coating</em> yang terkelupas atau berkarat tiap tahun. (2) Perbaiki <em>jacketing</em> bocor segera setelah ditemukan. (3) Gunakan <em>coating</em> sesuai suhu kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan <em>coating</em> lokal (<code>Rp30 juta</code>) pada <code>10%</code> permukaan tangki mencegah penyebaran karat yang 5 tahun lagi butuh <em>full blasting + recoat</em> senilai <code>Rp250 juta</code>. Penghematan kotor = <code>Rp220 juta</code>. Latihan: Berapa rasio biayanya? Jawaban: <code>250 / 30 ≈ 8,3×</code> lebih mahal bila ditunda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeliharaan preventif <em>coating</em> dan insulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.B dan menjadi landasan menuju Subbab 16.D. Merujuk API 570 (2024) Bagian 5.5.5 dan API 653 (2014) Bagian 6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda perbaikan atap <em>jacketing</em> insulasi yang bocor hingga pipa di dalamnya mengalami korosi tembus.</p>
</details>
<details>
<summary><h3>D. Perbedaan Kode Konstruksi Baru vs Kode Inspeksi In-Service</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.D: Memahami kapan merujuk <em>ASME Sec. VIII / B31.3 / API 650</em> versus <em>API 510 / 570 / 653</em>. Batas: Pembedaan kode konstruksi dan kode inspeksi <em>in-service</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kapan merujuk <em>ASME Sec. VIII / B31.3 / API 650</em> versus <em>API 510 / 570 / 653</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode konstruksi: berlaku untuk pembuatan pabrikasi aset baru.</li>
    <li>Kode inspeksi <em>in-service</em>: berlaku setelah aset mulai beroperasi di pabrik.</li>
    <li>Aturan kode inspeksi tetap merujuk rumus desain dasar kode konstruksi untuk <code>t_min</code> dan material.</li>
    <li>Penerapan prinsip <em>code reconciliation</em> saat aset lama dibangun memakai edisi lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan: <code>Baru -&gt; ASME VIII / B31.3 / API 650</code>; <code>Beroperasi -&gt; API 510 / 570 / 653</code>; <code>Cacat -&gt; API 579-1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan kode konstruksi asli saat mengecek tegangan izin <code>S</code> atau desain <em>nozzle</em> baru. (2) Gunakan kode <em>in-service</em> untuk interval, <em>repair</em>, dan <em>rerating</em>. (3) Catat edisi kode yang dipakai pada laporan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tangki dibangun tahun 1998 memakai <em>API 650</em>. Saat diinspeksi pada tahun 2026, seluruh aturan <em>minimum thickness</em>, <em>settlement</em>, dan perbaikan mengacu pada <strong><code>API 653</code></strong>. Latihan: Jika ada perbaikan las pada bejana <em>ASME VIII</em>, kode inspeksi apa yang mengaturnya? Jawaban: <strong><code>API 510</code></strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembedaan kode konstruksi dan kode inspeksi <em>in-service</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.C dan menjadi landasan menuju Subbab 16.E. Merujuk API 510 (2022) Bagian 1, API 570 (2024) Bagian 1, dan API 653 (2014) Bagian 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan syarat penolakan cacat pabrikasi baru secara kaku pada bejana tua yang masih aman menurut <em>API 579-1</em>.</p>
</details>
<details>
<summary><h3>E. Mempersiapkan Rencana Inspeksi Jangka Panjang (5-10 Tahun)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.E: Menyusun peta jalan inspeksi multi-tahun agar anggaran dan waktu <em>turnaround</em> dapat diprediksi. Batas: Perencanaan jangka panjang inspeksi aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun peta jalan inspeksi multi-tahun agar anggaran dan waktu <em>turnaround</em> dapat diprediksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi semua aset yang jatuh tempo per tahun untuk 5-10 tahun ke depan.</li>
    <li>Meratakan beban kerja (<em>leveling</em>) agar anggaran tidak melonjak di satu tahun saja.</li>
    <li>Integrasi dengan jadwal <em>turnaround</em> besar dan pengadaan <em>spare part</em>.</li>
    <li>Pembaruan tahunan tiap kali hasil inspeksi baru masuk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pemerataan: deviasi beban inspeksi antar-tahun diusahakan <code>&lt;= 20%</code> (di luar tahun <em>TA</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Plot tanggal jatuh tempo seluruh aset statik pada <em>timeline</em> 10 tahun. (2) Geser inspeksi <em>on-stream</em> untuk meratakan biaya. (3) Masukkan ke rencana anggaran tahunan (<em>CAPEX/OPEX</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan meratakan <code>60</code> inspeksi pipa <em>on-stream</em> yang menumpuk di tahun ke-5 menjadi <code>20</code> per tahun selama 3 tahun, biaya kontraktor <em>NDT</em> tahunan lebih stabil (<code>Rp100 juta/thn</code> vs lonjakan <code>Rp300 juta</code>). Latihan: Berapa persen penurunan puncak anggaran? Jawaban: <code>(300 - 100)/300 × 100% ≈ 66,7%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perencanaan jangka panjang inspeksi aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.D dan menjadi landasan menuju Subbab 17.A. Merujuk API 510 (2022) Bagian 6 dan API 570 (2024) Bagian 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru menghitung anggaran inspeksi setahun sekali tanpa melihat lonjakan jadwal <em>turnaround</em> 3 tahun mendatang.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Digitalisasi Data Inspeksi dan Manajemen Pengetahuan</h2></summary>
<p><strong>Catatan:</strong> Bab 17 mencakup 5 subbab (A s.d. E) dengan fokus pada Digitalisasi Data Inspeksi dan Manajemen Pengetahuan: Mengubah lembar Excel ketebalan yang tersebar menjadi basis data tren korosi terpusat hingga Membangun arsip pelajaran lapangan (<em>lessons learned</em>) agar pengalaman senior tidak hilang.</p>
<details>
<summary><h3>A. Pengelolaan Peta CML dan Tren Ketebalan di IDMS</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.A: Mengubah lembar Excel ketebalan yang tersebar menjadi basis data tren korosi terpusat. Batas: Digitalisasi basis data <em>CML/UT</em> pada <em>IDMS</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah lembar Excel ketebalan yang tersebar menjadi basis data tren korosi terpusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penautan gambar isometrik digital dengan titik <em>CML</em> aktif.</li>
    <li>Perhitungan otomatis <code>r_long</code>, <code>r_short</code>, <code>RL</code>, dan <code>next due date</code>.</li>
    <li>Peringatan dini saat laju korosi melonjak melebihi ambang.</li>
    <li>Akses cepat riwayat lengkap untuk auditor dan <em>AI</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi administrasi: $\%\text{Otomasi} = (N_{\text{CML digital}} / N_{\text{CML tot}}) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Impor seluruh data <em>UT</em> historis dengan nomor <em>CML</em> baku. (2) Validasi rumus <code>t_min</code> di sistem <em>IDMS</em>. (3) Hentikan pemakaian <em>spreadsheet</em> terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik memindahkan <code>1.200</code> titik <em>CML</em> dari <code>15</code> berkas Excel ke satu <em>IDMS</em> terpusat (<code>100%</code>). Waktu pencarian data <em>turnaround</em> turun dari <code>8 jam</code> menjadi <code>15 menit</code> (hemat <code>96,9%</code>). Latihan: Bila ada <code>24</code> permintaan data per tahun, berapa jam kerja yang dihemat? Jawaban: <code>24 × 7,75 = 186 jam/tahun</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Digitalisasi basis data <em>CML/UT</em> pada <em>IDMS</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 16.E dan menjadi landasan menuju Subbab 17.B. Merujuk API 510 (2022) Bagian 7.8 dan API 570 (2024) Bagian 7.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan data <em>UT</em> terbaru hanya di laptop kontraktor <em>NDT</em> tanpa disinkronkan ke <em>IDMS</em> pabrik.</p>
</details>
<details>
<summary><h3>B. Penamaan Berkas Foto, Peta Cacat, dan Laporan NDT</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.B: Menstandarkan tata nama berkas agar bukti fisik mudah ditemukan bertahun-tahun kemudian. Batas: Standar dokumentasi visual aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menstandarkan tata nama berkas agar bukti fisik mudah ditemukan bertahun-tahun kemudian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format baku: <code>[Unit]_[Tag]_[Metode]_[Tanggal].[ext]</code>.</li>
    <li>Penyertaan penggaris skala dan penanda arah aliran pada foto cacat.</li>
    <li>Pemisahan folder <em>as-found</em> (sebelum perbaikan) dan <em>as-left</em> (setelah perbaikan).</li>
    <li>Pencadangan berkas di server terpusat dengan akses terkendali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target keterlacakan: <code>100%</code> foto temuan kritis dapat dibuka dalam <code>&lt; 1 menit</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan aturan penamaan berkas pada prosedur <em>NDT</em>. (2) Verifikasi penamaan sebelum serah terima laporan kontraktor. (3) Lakukan sampling arsip tiap semester.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari <code>100</code> foto temuan <em>turnaround</em>, <code>94</code> mengikuti format penamaan baku (<code>94%</code>) dan <code>6</code> masih bernama <code>IMG_001.jpg</code>. Latihan: Jika waktu mencari dan mengganti nama <code>1</code> foto tak berlabel adalah <code>3 menit</code>, berapa waktu yang terbuang untuk <code>6</code> foto? Jawaban: <code>18 menit</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar dokumentasi visual aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.A dan menjadi landasan menuju Subbab 17.C. Merujuk API 510 (2022) Bagian 7.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima laporan <em>NDT</em> dengan foto tanpa label lokasi sehingga tidak jelas diambil di bejana mana.</p>
</details>
<details>
<summary><h3>C. Pelaporan Bulanan KPI Integritas Aset Statik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.C: Menyajikan status kesehatan bejana, pipa, dan tangki secara ringkas bagi manajemen pabrik. Batas: Pelaporan kinerja rutin inspeksi aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan status kesehatan bejana, pipa, dan tangki secara ringkas bagi manajemen pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>KPI 1</em>: Kepatuhan jadwal inspeksi kode (<em>% On-Time Inspection</em>).</li>
    <li><em>KPI 2</em>: Jumlah perbaikan sementara terbuka (<em>open temporary repairs</em>).</li>
    <li><em>KPI 3</em>: Jumlah aset dengan <code>RL &lt; 2 tahun</code> yang belum berencana ganti.</li>
    <li>Grafik tren tahunan untuk memantau efektivitas pencegahan korosi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\%\text{On-Time} = (N_{\text{tepat waktu}} / N_{\text{jatuh tempo}}) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ekspor ringkasan KPI dari <em>IDMS</em> setiap akhir bulan. (2) Soroti seluruh item <em>merah</em> yang butuh keputusan anggaran. (3) Tinjau bersama manajer operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bulan berjalan, dari <code>40</code> inspeksi jatuh tempo, <code>38</code> selesai tepat waktu (<code>95%</code>) dan <code>2</code> memiliki <em>deferral</em> resmi (<code>5%</code>). Perbaikan sementara aktif tercatat <code>3</code> titik (semuanya dijadwalkan ganti di <em>TA</em> depan). Latihan: Berapa persen jadwal yang selesai tepat waktu jika <code>4</code> lainnya tertunda? Jawaban: <code>34/40 = 85%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelaporan kinerja rutin inspeksi aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.B dan menjadi landasan menuju Subbab 17.D. Merujuk API 510 (2022) Bagian 6 dan API 570 (2024) Bagian 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan jumlah <em>halaman</em> laporan inspeksi alih-alih jumlah aset kritis yang aman dan tepat waktu.</p>
</details>
<details>
<summary><h3>D. Menghindari Hilangnya Data Saat Ganti Kontraktor NDT</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.D: Memastikan seluruh data mentah (<em>raw data</em>) tetap menjadi milik penuh pemilik pabrik. Batas: Perlindungan kepemilikan data <em>NDT</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh data mentah (<em>raw data</em>) tetap menjadi milik penuh pemilik pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klausul kontrak wajib menyerahkan <em>raw file</em> (<code>csv/xlsx</code>, <em>PAUT raw</em>, foto resolusi penuh).</li>
    <li>Audit serah terima data sebelum pembayaran termin terakhir.</li>
    <li>Penyimpanan salinan <em>database</em> di infrastruktur internal perusahaan.</li>
    <li>Pengujian keterbacaan berkas sebelum arsip ditutup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan kontrak: tahan <code>10%</code> pembayaran akhir sampai <code>100%</code> data mentah dan laporan terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cantumkan daftar berkas wajib pada lingkup kerja (<em>SOW</em>). (2) Periksa kelengkapan berkas saat rapat serah terima. (3) Unggah segera ke <em>IDMS</em> internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kontrak <em>NDT</em> bernilai <code>Rp200 juta</code> menahan termin akhir <code>10%</code> (<code>Rp20 juta</code>) hingga seluruh <em>raw scan</em> <code>100%</code> diterima. Waktu verifikasi hanya <code>2 jam</code> namun melindungi riwayat data bernilai jutaan. Latihan: Jika ada <code>50</code> berkas <em>scan</em> dan <code>45</code> sudah diserahkan, berapa persen yang masih tertahan? Jawaban: <code>5/50 = 10%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perlindungan kepemilikan data <em>NDT</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.C dan menjadi landasan menuju Subbab 17.E. Merujuk API 510 (2022) Bagian 7.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya meminta ringkasan <em>PDF</em> dari kontraktor sehingga data mentah <em>C-scan</em> hilang saat berganti vendor.</p>
</details>
<details>
<summary><h3>E. Serah Terima Pengetahuan Antar-Generasi Inspektor</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.E: Membangun arsip pelajaran lapangan (<em>lessons learned</em>) agar pengalaman senior tidak hilang. Batas: Manajemen pengetahuan tim inspeksi aset statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun arsip pelajaran lapangan (<em>lessons learned</em>) agar pengalaman senior tidak hilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan kasus korosi tidak biasa dan solusi yang berhasil.</li>
    <li>Sesi tinjauan kasus singkat <code>30 menit</code> setiap pasca-<em>turnaround</em>.</li>
    <li>Program <em>mentoring</em> inspektor junior saat pemeriksaan lapangan.</li>
    <li>Indeks pencarian cepat berdasarkan jenis peralatan dan fluida.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target pembelajaran: minimal <code>3</code> kasus <em>lessons learned</em> terdokumentasi per siklus <em>turnaround</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Catat kronologi, foto, penyebab, dan solusi dalam satu halaman. (2) Simpan di <em>library</em> internal <em>IDMS</em>. (3) Jadikan bahan <em>briefing</em> sebelum <em>turnaround</em> berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu basis data mencatat <code>18</code> pelajaran lapangan dari <code>6</code> <em>turnaround</em> terakhir (rata-rata <code>3</code> kasus per <em>TA</em>). Saat <em>turnaround</em> ke-7, tim terhindar dari <code>2</code> kesalahan perencanaan lama yang menghemat <code>Rp100 juta</code>. Latihan: Berapa rata-rata penghematan per kasus yang dicegah? Jawaban: <code>100 / 2 = Rp50 juta</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen pengetahuan tim inspeksi aset statik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.D dan menjadi landasan menuju Subbab 18.A. Merujuk API 510 (2022) Bagian 4 & 7.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak pernah mencatat pelajaran pasca-<em>turnaround</em> sehingga kesalahan yang sama terulang 4 tahun kemudian.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Glosarium, Panduan Cepat, dan Sintesis Seri</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mencakup 5 subbab (A s.d. E) dengan fokus pada Glosarium, Panduan Cepat, dan Sintesis Seri: Menyediakan definisi ringkas istilah inti dari huruf A hingga L hingga Menutup buku dengan lima kebiasaan praktis bagi inspektor dan insinyur integritas.</p>
<details>
<summary><h3>A. Glosarium Istilah Inspeksi Aset Statik (A-L)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.A: Menyediakan definisi ringkas istilah inti dari huruf A hingga L. Batas: Glosarium istilah A-L Buku 45.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan definisi ringkas istilah inti dari huruf A hingga L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>AI</code> (<em>Authorized Inspector</em>): inspektor tersertifikasi API yang mengesahkan inspeksi dan perbaikan.</li>
    <li><code>CA</code> (<em>Corrosion Allowance</em>): tambahan tebal awal sebagai cadangan kehilangan logam.</li>
    <li><code>CML</code> (<em>Condition Monitoring Location</em>): lokasi ukur ketebalan tetap untuk memantau tren.</li>
    <li><code>FAC</code> (<em>Flow-Accelerated Corrosion</em>): penggerusan logam akibat kombinasi aliran cepat dan korosi.</li>
    <li><code>FCA</code> (<em>Future Corrosion Allowance</em>): perkiraan kehilangan tebal hingga jadwal inspeksi berikutnya.</li>
    <li><code>FFS</code> (<em>Fitness-For-Service</em>): evaluasi rekayasa kuantitatif kelayakan komponen bercacat (<em>API 579-1</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan inti: $t_{\text{eval}} = t_{\text{actual}} - FCA$ dan $RL = (t_{\text{actual}} - t_{\text{min}}) / r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Rujuk glosarium saat membaca laporan <em>NDT/FFS</em>. (2) Pastikan seluruh tim memakai makna istilah seragam. (3) Cek satuan pada setiap perhitungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila <code>t_actual = 9,0 mm</code>, <code>t_min = 6,0 mm</code>, dan <code>r = 0,25 mm/thn</code>, maka <code>RL = (9,0 - 6,0)/0,25 = 12,0 tahun</code>. Latihan: Berapa <code>FCA</code> untuk masa operasi <code>4 tahun</code>? Jawaban: <code>4 × 0,25 = 1,0 mm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Glosarium istilah A-L Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 17.E dan menjadi landasan menuju Subbab 18.B. Merujuk API 510 (2022) Bagian 3 dan API 579-1 (2021) Part 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan <em>CA</em> awal desain dengan <em>FCA</em> proyeksi masa depan.</p>
</details>
<details>
<summary><h3>B. Glosarium Istilah Inspeksi Aset Statik (M-Z)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.B: Melengkapi definisi ringkas istilah inti dari huruf M hingga Z. Batas: Glosarium istilah M-Z Buku 45.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melengkapi definisi ringkas istilah inti dari huruf M hingga Z.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><code>MAWP</code> (<em>Maximum Allowable Working Pressure</em>): tekanan kerja maksimum aman pada suhu desain.</li>
    <li><code>MRT</code> (<em>Minimum Remaining Thickness</em>): batas tebal sisa minimum pelat dasar tangki <em>API 653</em>.</li>
    <li><code>PMI</code> (<em>Positive Material Identification</em>): uji cepat komposisi kimia logam di lapangan.</li>
    <li><code>PWHT</code> (<em>Post-Weld Heat Treatment</em>): perlakuan panas pasca-las untuk menurunkan tegangan sisa.</li>
    <li><code>RL</code> (<em>Remaining Life</em>): perkiraan sisa waktu operasi sebelum ketebalan menyentuh <code>t_min</code>.</li>
    <li><code>RSF</code> (<em>Remaining Strength Factor</em>): rasio kekuatan sisa komponen bercacat terhadap kondisi sehat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan <em>derating</em>: bila <code>RSF &lt; 0,90</code>, maka <code>MAWP_r = MAWP × (RSF / 0,90)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan istilah baku pada berita acara <em>rerating</em>. (2) Cantumkan versi kode pada tiap dokumen. (3) Pastikan operator memahami makna <code>MAWP</code> baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <code>MAWP = 10 bar</code> dan <code>RSF = 0,855</code>, <code>MAWP_r = 10 × (0,855 / 0,90) = 9,5 bar</code>. Latihan: Berapa persen penurunan tekanannya? Jawaban: <code>0,5 / 10 × 100% = 5,0%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Glosarium istilah M-Z Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 18.A dan menjadi landasan menuju Subbab 18.C. Merujuk API 510 (2022) Bagian 3, API 653 (2014) Bagian 3, dan API 579-1 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>MAWP</em> sama dengan tekanan kerja harian (<em>normal operating pressure</em>).</p>
</details>
<details>
<summary><h3>C. Lembar Referensi Cepat Rumus Kunci Buku 45</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.C: Merangkum seluruh rumus kode inspeksi dan <em>FFS</em> utama dalam satu daftar pegangan cepat. Batas: Referensi cepat rumus inti Buku 45.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum seluruh rumus kode inspeksi dan <em>FFS</em> utama dalam satu daftar pegangan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bejana (<em>API 510</em>): <code>t_min = PR / (SE - 0,6P)</code> dan <code>MAWP = SEt / (R + 0,6t)</code>.</li>
    <li>Pipa (<em>ASME B31.3</em>): <code>t_min = PD / [2(SEW + PY)]</code> dan <code>t_ef = 0,875 × t_nom</code>.</li>
    <li>Tangki (<em>API 653</em>): <code>t_min = 4,9 D (H - 0,3) G / (SE)</code>.</li>
    <li>FFS (<em>API 579-1</em>): <code>RSF = R_t / [1 - (1 - R_t)/M_t]</code>, <code>M_t = sqrt(1 + 0,48 λ^2)</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu sumber verifikasi cepat untuk perhitungan tangan di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan satuan konsisten (<code>MPa</code> dan <code>mm</code> untuk bejana/pipa; <code>m, MPa, mm</code> untuk tangki SI). (2) Gunakan laju korosi konservatif. (3) Konfirmasi hasil dengan <em>Engineer</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Silinder <code>P=1,0 MPa</code>, <code>R=1.000 mm</code>, <code>S=138 MPa</code>, <code>E=1,0</code>: <code>t_min = 1.000 / (138 - 0,6) ≈ 7,28 mm</code>. Latihan: Jika <code>P</code> dinaikkan menjadi <code>1,5 MPa</code>, berapa perkiraan <code>t_min</code>-nya? Jawaban: <code>1.500 / (138 - 0,9) ≈ 10,94 mm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Referensi cepat rumus inti Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 18.B dan menjadi landasan menuju Subbab 18.D. Merujuk API 510 (2022), API 570 (2024), API 653 (2014), dan API 579-1 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konstanta satuan imperial (<code>psi/inch</code>) ke dalam rumus satuan SI (<code>MPa/mm</code>).</p>
</details>
<details>
<summary><h3>D. Keterkaitan Buku 45 dengan Buku 43 dan Buku 44</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.D: Menutup keterpaduan trilogi manajemen aset statik pada cabang Rekayasa Terapan dan Keandalan. Batas: Pemetaan integrasi trilogi Buku 43, 44, dan 45.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup keterpaduan trilogi manajemen aset statik pada cabang Rekayasa Terapan dan Keandalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 44 (<em>RBI/AIM</em>): menentukan prioritas <em>risiko</em> dan <em>IOW</em> untuk mengarahkan kapan inspeksi dilakukan.</li>
    <li>Buku 45 (<em>API 510/570/653/579</em>): menentukan prosedur <em>inspeksi</em>, <em>t_min</em>, <em>remaining life</em>, dan <em>FFS</em>.</li>
    <li>Buku 43 (<em>LCC/TCO</em>): menghitung kelayakan finansial antara <em>repair, life extension,</em> dan <em>replace</em>.</li>
    <li>Ketiga buku membentuk siklus lengkap dari risiko teknis hingga keputusan anggaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trilogi terpadu: <code>RBI (BP44) -&gt; Inspeksi &amp; FFS (BP45) -&gt; Ekonomi Siklus Hidup (BP43)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Prioritaskan aset dengan BP44. (2) Evaluasi kondisi dan sisa umur dengan BP45. (3) Putuskan belanja modal dengan BP43.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil inspeksi BP45 menunjukkan <code>RL = 4 tahun</code> dengan biaya <em>re-bottom</em> tangki <code>Rp500 juta</code> vs ganti baru <code>Rp2,5 miliar</code> (rasio <code>20%</code>). Analisis NPV BP43 mengonfirmasi <em>re-bottom</em> jauh lebih hemat dibanding beli baru. Latihan: Berapa nilai penghematan modal awalnya? Jawaban: <code>2.500 - 500 = Rp2,0 miliar</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan integrasi trilogi Buku 43, 44, dan 45.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 18.C dan menjadi landasan menuju Subbab 18.E. Merujuk API 510 (2022), API 579-1 (2021), dan API 570 (2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan inspeksi aset statik secara terisolasi tanpa menghubungkannya ke risiko RBI dan anggaran LCC.</p>
</details>
<details>
<summary><h3>E. Sintesis Akhir: Lima Prinsip Menjaga Aset Statik Aman dan Awet</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.E: Menutup buku dengan lima kebiasaan praktis bagi inspektor dan insinyur integritas. Batas: Penutup dan sintesis eksekutif Buku 45.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup buku dengan lima kebiasaan praktis bagi inspektor dan insinyur integritas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Kenali mekanisme kerusakan dominan sebelum menentukan lokasi <em>CML</em> dan metode <em>NDT</em>.</li>
    <li>2. Selalu gunakan data laju korosi konservatif dan <em>grid/scanning</em> untuk korosi lokal.</li>
    <li>3. Eskalasi temuan di bawah <code>t_min</code> ke <em>API 579-1 FFS</em> sebelum mengambil keputusan panik.</li>
    <li>4. Perbaiki akar masalah korosi/erosi, bukan hanya menambal dinding yang menipis.</li>
    <li>5. Dokumentasikan setiap keputusan, <em>derating</em>, dan perbaikan dalam <em>asset dossier</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target kinerja: <code>0</code> kegagalan penahan tekanan tak terencana dan <code>100%</code> kepatuhan kode inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jadikan 5 prinsip ini budaya kerja tim inspeksi. (2) Audit konsistensinya setiap kuartal. (3) Bagikan pelajaran ke insinyur junior.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim inspeksi yang menerapkan 5 prinsip ini berhasil menurunkan <em>unplanned pipe leak</em> dari <code>10</code> kejadian/tahun menjadi <code>1</code> kejadian/tahun (<code>90%</code> turun). Latihan: Jika ada <code>5</code> prinsip dan tim sudah menuntaskan audit untuk <code>5</code> prinsip, berapa persen penerapannya? Jawaban: <code>100%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup dan sintesis eksekutif Buku 45.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan dari Subbab 18.D dan menjadi landasan menuju penerapan di buku lanjutan seri ini. Merujuk API 510 (2022), API 570 (2024), API 653 (2014), dan API 579-1 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan dokumentasi dan akar masalah korosi setelah perbaikan darurat selesai.</p>
</details>
</details>

