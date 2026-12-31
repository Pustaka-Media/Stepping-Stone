<h1>Generator Sinkron di Pembangkit Listrik</h1>

<p><strong>Identitas Berkas:</strong> Bidang 04 (04. KELISTRIKAN) | Cabang: 03. Mesin Listrik, Motor, dan Transformator | Rumpun: Mesin Sinkron dan Generator | Buku 12 dari rumpun Mesin Sinkron dan Generator | Nomor Urut Master Tracker: 105 (Baris 112).</p>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> Steam turbine generator; hydro generator; diesel generator; rating MW/MVA; cooling H2/H2O; protection relays. TIDAK membahas PLTG (dibahas di bidang 04 KELISTRIKAN, rumpun Pembangkitan Tenaga Listrik).</p>

<p><strong>Struktur:</strong> 19 bab, 99 subbab (Bab 3, 8, 12, dan 16 memuat 6 subbab; 15 bab lainnya memuat 5 subbab).</p>

<p><strong>Sumber Acuan Utama:</strong></p>
<ul>
  <li>[S1] Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (Edisi ke-5). McGraw-Hill. <a href="https://elcom-team.com/Subjects/%D8%A2%D9%84%D8%A7%D8%AA%20%D9%83%D9%87%D8%B1%D8%A8%D8%A7%D8%A6%D9%8A%D8%A9%201/%D8%A7%D9%84%D9%83%D8%AA%D8%A8%20%D9%88%20%D8%A7%D9%84%D8%AD%D9%84%D9%88%D9%84/machine-book-(5th-ed)-compressed.pdf">Tautan PDF</a></li>
  <li>[S2] Fitzgerald, A. E., Kingsley, C. Jr., &amp; Umans, S. D. (2003). <em>Electric Machinery</em> (Edisi ke-6, ISBN 0-07-112193-5). McGraw-Hill. <a href="https://uodiyala.edu.iq/uploads/PDF%20ELIBRARY%20UODIYALA/EL99/Electric%20Machinery.pdf">Tautan PDF</a></li>
  <li>[S3] ANSI/IEEE Std C50.13 &amp; IEC 60034-3 Comparison Paper (Cylindrical-Rotor Synchronous Generators). <a href="https://files.engineering.com/files/ad0e19e7-cdb0-4eb6-84d5-07ebb2bdbf5f/ANSI_C50.13_comparision_with_IEC60034.pdf">Tautan PDF</a></li>
  <li>[S4] RelayProtect (edisi daring, diakses 2026). <em>How Generator Differential Protection Works: 87G (IEEE C37.102-2023, IEC 60255-1:2022)</em>. <a href="https://relayprotect.com/generator-differential-protection-working-principle/">Tautan Artikel</a></li>
  <li>[S5] IEEE Std 115-2019. <em>IEEE Guide for Test Procedures for Synchronous Machines</em>. Institute of Electrical and Electronics Engineers.</li>
  <li>[S6] GoWatron (edisi daring, diakses 2026). <em>Generator Differential Protection 87G: Principle, Function, and Setpoint</em>. <a href="https://www.gowatron.com/technical-articles/generator-differential-protection-principle-function-setpoint/">Tautan Artikel</a></li>
</ul>

<details>
<summary><h2>Bab 1: Klasifikasi Generator Sinkron Berdasarkan Penggerak Mula di Pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan turbogenerator uap, generator hidro kutub menonjol, dan generator diesel dari sisi konstruksi, jumlah kutub, kecepatan, rasio panjang terhadap diameter, rating, pendinginan, standar, dan proteksi. PLTG tidak dibahas.</p>

<details><summary><h3>A. Dasar Klasifikasi dan Hubungan Frekuensi, Kutub, serta Kecepatan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada hubungan kecepatan sinkron dengan frekuensi sistem dan jumlah kutub.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan dasar pengelompokan generator sinkron berdasarkan penggerak mula serta cara menghubungkan frekuensi, jumlah kutub, dan kecepatan putar.</p>
<h4>Poin bahasan</h4>
<p>Generator sinkron mengubah energi mekanis dari turbin uap, turbin air, atau mesin diesel menjadi energi listrik AC. Kecepatan sinkron ditentukan oleh frekuensi dan jumlah kutub, bukan oleh jenis penggerak mula semata. Kecepatan rotor saat operasi sinkron mengikuti medan putar stator. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>n<sub>s</sub></var> adalah kecepatan sinkron dalam putaran per menit (r/min), <var>f</var> adalah frekuensi listrik dalam hertz (Hz), dan <var>P</var> adalah jumlah kutub rotor. Kutub selalu berpasangan utara-selatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan <var>n<sub>s</sub></var> = 120<var>f</var>/<var>P</var>. Tentukan frekuensi jaringan, tetapkan jumlah kutub yang sesuai dengan rancangan penggerak mula, lalu hitung kecepatan sinkron. Untuk pembangkit 50 Hz, pilihan jumlah kutub genap menghasilkan kecepatan 3.000 r/min pada 2 kutub, 1.500 r/min pada 4 kutub, dan 500 r/min pada 12 kutub.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator 4 kutub yang terhubung ke jaringan 50 Hz beroperasi pada kecepatan sinkron 120 × 50/4 = 1.500 r/min. Soal latihan: hitung kecepatan sinkron generator 20 kutub pada jaringan 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup generator sinkron yang digerakkan turbin uap, turbin air, dan mesin diesel. PLTG tidak dibahas. Karakteristik kecepatan aktual, rentang operasi, dan konstruksi harus diverifikasi terhadap rancangan serta spesifikasi unit.</p>
<h4>Keterkaitan</h4>
<p>Hubungan kutub dan kecepatan menjadi dasar untuk membedakan turbogenerator berkecepatan tinggi, generator hidro berkecepatan lebih rendah, dan generator diesel yang jumlah kutubnya mengikuti kecepatan mesin serta frekuensi sasaran.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua generator pada frekuensi yang sama memiliki kecepatan dan jumlah kutub yang sama, atau menyamakan kecepatan mekanis mesin penggerak dengan kecepatan generator tanpa memeriksa hubungan sinkronnya.</p>
</details>

<details><summary><h3>B. Turbogenerator Uap: Rotor Silindris, Kecepatan Tinggi, dan Pendinginan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada ciri turbogenerator uap, termasuk jumlah kutub, rasio panjang-diameter, rating, dan pilihan pendinginan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan alasan turbogenerator uap umumnya memakai rotor silindris berkecepatan tinggi dan menjelaskan parameter dasar yang dipakai saat mengidentifikasi unitnya.</p>
<h4>Poin bahasan</h4>
<p>Turbogenerator uap lazim memakai rotor silindris dengan celah udara yang relatif seragam dan konstruksi yang sesuai untuk kecepatan tinggi. Pada sistem 60 Hz, unit 2 kutub mencapai 3.600 r/min dan unit 4 kutub mencapai 1.800 r/min; pada 50 Hz, kecepatan masing-masing 3.000 r/min dan 1.500 r/min. Pemilihan jumlah kutub bergantung pada rancangan unit. Rasio L/D sering relatif besar dibanding generator hidro kutub menonjol, tetapi nilainya tidak universal. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>L</var> adalah panjang aktif inti stator dan <var>D</var> adalah diameter dalam stator atau diameter acuan yang ditetapkan dalam dokumen desain. Rasio <var>L/D</var> tidak boleh dibandingkan tanpa memastikan definisi diameter dan batas panjang aktif yang digunakan sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kecepatan dengan <var>n<sub>s</sub></var> = 120<var>f</var>/<var>P</var>. Hitung rasio geometri dengan <var>L/D</var>, menggunakan ukuran dari gambar rancangan. Untuk rating tiga fasa, daya semu nominal memenuhi <var>S</var> = √3 <var>V<sub>LL</sub></var><var>I<sub>L</sub></var>, sedangkan daya aktif memenuhi <var>P</var><sub>aktif</sub> = <var>S</var> × faktor daya, dengan satuan yang konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: turbogenerator 2 kutub pada 50 Hz memiliki kecepatan sinkron 120 × 50/2 = 3.000 r/min. Jika panjang aktifnya 6 m dan diameter acuannya 1,5 m, rasio L/D = 6/1,5 = 4. Soal latihan: hitung kecepatan unit 4 kutub pada 60 Hz dan L/D jika panjang aktif 5,4 m serta diameter acuan 1,8 m.</p>
<h4>Batas Cakupan</h4>
<p>Standar IEEE C50.13 berfokus pada generator sinkron rotor silindris dan persyaratan terkait, sedangkan IEC 60034-3 menetapkan persyaratan khusus bagi generator sinkron yang digerakkan turbin uap. Penerapan edisi, ruang lingkup, rating, serta persyaratan pendinginan harus diperiksa pada dokumen standar dan kontrak proyek. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Rating MW dan MVA, kenaikan temperatur, sistem eksitasi, metode pendinginan udara, hidrogen (H₂), atau kombinasi hidrogen-air (H₂/H₂O) ditetapkan berdasarkan desain dan spesifikasi unit, bukan hanya dari kelas penggerak mula.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua turbogenerator menggunakan 2 kutub, menetapkan satu rasio L/D sebagai batas universal, atau menyimpulkan bahwa semua unit wajib memakai pendinginan hidrogen tanpa melihat rating dan dokumen desain.</p>
</details>

<details><summary><h3>C. Generator Hidro Kutub Menonjol: Kecepatan Rendah dan Dimensi Rotor</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada hubungan kecepatan turbin air, jumlah kutub, bentuk rotor, dan rasio L/D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan alasan generator hidro sering memakai rotor kutub menonjol dengan banyak kutub serta bagaimana kondisi penggerak air memengaruhi pemilihan kecepatan.</p>
<h4>Poin bahasan</h4>
<p>Generator hidro sering dirancang untuk kecepatan lebih rendah daripada turbogenerator uap, sehingga kebutuhan jumlah kutubnya dapat lebih besar pada frekuensi jaringan yang sama. Rotor kutub menonjol lazim dipakai untuk memenuhi kebutuhan tersebut. Bentuk dan rasio L/D bervariasi menurut kecepatan turbin, kapasitas, konfigurasi poros, serta kondisi mekanis dan tapak; tidak ada satu nilai L/D yang mewakili semua generator hidro. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>Rotor kutub menonjol memiliki kutub medan yang menonjol dari badan rotor. <var>P</var> menyatakan jumlah kutub, sedangkan <var>n<sub>s</sub></var> menyatakan kecepatan sinkron. Rasio <var>L/D</var> harus dihitung memakai definisi panjang aktif dan diameter yang dinyatakan dalam gambar atau spesifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan <var>P</var> = 120<var>f</var>/<var>n<sub>s</sub></var> untuk memperoleh jumlah kutub yang diperlukan dari frekuensi dan kecepatan desain. Hasilnya harus berupa bilangan bulat genap. Setelah itu, cocokkan hasil dengan kecepatan turbin yang ditentukan oleh rancangan pembangkit dan periksa batas mekanis unit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator hidro 16 kutub pada 50 Hz memiliki kecepatan sinkron 120 × 50/16 = 375 r/min. Generator 32 kutub pada frekuensi yang sama beroperasi pada 187,5 r/min. Soal latihan: tentukan jumlah kutub untuk generator hidro dengan kecepatan sinkron 600 r/min pada 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada generator sinkron hidro kutub menonjol. Pemilihan turbin, hidrologi, sistem bendungan, dan rancangan sipil tidak dibahas. Nilai dimensi dan batas operasi harus merujuk spesifikasi mesin terkait.</p>
<h4>Keterkaitan</h4>
<p>Kecepatan dan jumlah kutub memengaruhi dimensi, gaya mekanis, ventilasi, rating MVA, serta strategi pemantauan dan proteksi. Metode pendinginan ditetapkan sesuai rancangan; tidak diasumsikan sama dengan turbogenerator uap.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut generator hidro selalu berkecepatan rendah tanpa menyatakan frekuensi dan jumlah kutub, atau menganggap semua rotor kutub menonjol memiliki diameter besar dan rasio L/D yang sama.</p>
</details>

<details><summary><h3>D. Generator Diesel: Kecepatan Mesin, Jumlah Kutub, dan Rating</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pasangan kecepatan mesin diesel dan jumlah kutub generator sinkron.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan kecepatan mesin diesel dengan jumlah kutub generator dan membedakan rating daya aktif dari rating daya semu.</p>
<h4>Poin bahasan</h4>
<p>Generator diesel sinkron dirancang agar kecepatan mesin yang dipasangkan sesuai dengan frekuensi dan jumlah kutub generator. Kecepatan yang lebih rendah pada frekuensi tertentu memerlukan jumlah kutub lebih banyak. Perbandingan ukuran, bentuk rotor, pendinginan, dan kapasitas harus merujuk desain unit, bukan hanya label “diesel”. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>P</var><sub>aktif</sub> adalah daya aktif dalam kW atau MW, <var>S</var> adalah daya semu dalam kVA atau MVA, dan faktor daya adalah rasio daya aktif terhadap daya semu. Kecepatan dalam r/min harus dinyatakan bersama frekuensi dan jumlah kutub.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan <var>n<sub>s</sub></var> = 120<var>f</var>/<var>P</var> untuk mengecek pasangan kecepatan dan jumlah kutub. Untuk tiga fasa, <var>S</var> = √3 <var>V<sub>LL</sub></var><var>I<sub>L</sub></var> dan <var>P</var><sub>aktif</sub> = <var>S</var> × faktor daya. Periksa juga apakah rating kontinu, siaga, atau klasifikasi operasi lain sesuai dengan kebutuhan proyek.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator diesel 6 kutub pada 50 Hz memiliki kecepatan sinkron 120 × 50/6 = 1.000 r/min. Jika ratingnya 1,25 MVA pada faktor daya 0,8, daya aktif nominalnya 1,25 × 0,8 = 1,00 MW. Soal latihan: hitung kecepatan sinkron unit 8 kutub pada 60 Hz dan daya aktif unit 2,0 MVA pada faktor daya 0,8.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya adalah generator sinkron yang digerakkan mesin diesel. Sistem bahan bakar, pembakaran, emisi mesin, dan pengendalian mesin diesel berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan generator diesel juga memerlukan kecocokan tegangan, kemampuan menanggung beban, sistem pendinginan, sistem eksitasi, dan koordinasi relay proteksi. Nilai MW dan MVA tidak dapat dipertukarkan tanpa mempertimbangkan faktor daya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap angka MW selalu sama dengan MVA, mengabaikan faktor daya, atau memilih jumlah kutub tanpa memeriksa frekuensi dan kecepatan mesin yang ditetapkan.</p>
</details>

<details><summary><h3>E. Perbandingan Standar, Pendinginan, dan Proteksi Generator</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemakaian standar yang relevan, pembedaan teknologi pendinginan, dan batas fungsi proteksi generator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan fungsi rujukan IEEE C50.13 dan IEC 60034-3 untuk turbogenerator serta menghubungkan spesifikasi generator dengan pendinginan dan proteksi.</p>
<h4>Poin bahasan</h4>
<p>IEEE C50.13 membahas persyaratan bagi generator sinkron rotor silindris, sedangkan IEC 60034-3 berisi persyaratan khusus untuk generator sinkron yang digerakkan turbin uap. Kedua dokumen tidak boleh dianggap identik: ruang lingkup, istilah, edisi, metode penilaian, dan persyaratan kontrak perlu diperiksa sebelum menetapkan kepatuhan. IEC 60034-3 tidak menjadi alasan untuk memasukkan pembahasan PLTG ke dalam bab ini. Proteksi diferensial generator 87G membandingkan arus pada batas zona proteksi, dengan penerapan yang mengikuti rancangan, relay, dan koordinasi sistem. [S3] [S4] [S5][S6]</p>
<h4>Definisi &amp; notasi</h4>
<p>H₂ adalah hidrogen yang dapat digunakan sebagai media pendingin pada rancangan tertentu; H₂O adalah air yang dapat digunakan untuk pendinginan, termasuk pada konfigurasi konduktor tertentu. 87G adalah penamaan fungsi proteksi diferensial generator. MW menyatakan daya aktif dan MVA menyatakan daya semu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan standar, identifikasi jenis mesin, penggerak mula, rating, frekuensi, edisi standar, dan ketentuan kontrak; lalu cocokkan setiap persyaratan dalam dokumen yang berlaku. Untuk pemeriksaan dasar 87G, kaji batas zona, polaritas dan rasio transformator arus, kompensasi yang diperlukan, setelan relay, serta hasil uji sesuai prosedur pabrikan dan aturan proyek. Jangan menentukan setelan hanya dari rumus umum tanpa data sistem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sebuah turbogenerator uap 100 MVA memiliki rating daya semu 100 MVA. Pada faktor daya 0,9, daya aktif yang bersesuaian adalah 100 × 0,9 = 90 MW. Pemilihan pendinginan H₂ atau H₂/H₂O tetap harus mengikuti desain dan dokumen unit. Soal latihan: unit 80 MVA beroperasi pada faktor daya 0,85; hitung daya aktifnya dan sebutkan dua dokumen yang perlu diperiksa sebelum menyatakan kepatuhan standar.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan standar dibatasi pada perbandingan lingkup dan cara penggunaan IEEE C50.13 serta IEC 60034-3 untuk konteks turbogenerator uap. Bab ini tidak menggantikan teks resmi standar, evaluasi rekayasa, prosedur uji pabrikan, atau studi koordinasi proteksi. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Klasifikasi penggerak mula menentukan konteks mekanis dan kecepatan, sedangkan rating, pendinginan, isolasi, dan proteksi ditentukan oleh spesifikasi serta kondisi unit. Pengujian mesin sinkron dan verifikasi proteksi perlu mengacu pada prosedur yang berlaku, termasuk rujukan IEEE 115 bila sesuai dengan ruang lingkup pengujian. [S5]</p>
<h4>Kesalahan umum</h4>
<p>Menganggap IEEE C50.13 dan IEC 60034-3 memiliki ruang lingkup serta persyaratan yang sama, menetapkan pendinginan hanya dari rating, menyamakan MW dengan MVA, atau menganggap 87G menggantikan seluruh fungsi proteksi generator.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Turbogenerator Uap (Steam Turbine Generator) Rotor Silinder</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi rotor silinder turbogenerator uap, termasuk rotor baja tempa padat dua kutub dan empat kutub, slot belitan medan radial, retaining ring non-magnetik, keseimbangan dinamik, dan kecepatan kritis poros. Pembahasan tidak mencakup pembangkit listrik tenaga gas (PLTG).</p>

<details><summary><h3>A. Prinsip Kerja dan Konfigurasi Rotor Silinder</h3></summary><p><strong>Catatan:</strong> Fokus pada hubungan antara kecepatan putar, jumlah kutub, frekuensi, dan konfigurasi rotor pada turbogenerator uap.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa rotor turbogenerator uap lazim menggunakan bentuk silinder dan bagaimana jumlah kutub menentukan kecepatan sinkron pada frekuensi sistem tertentu.</p>
<h4>Poin bahasan</h4>
<p>Rotor silinder, atau rotor kutub tak menonjol, memiliki permukaan luar yang relatif halus dan dirancang untuk putaran tinggi. Kecepatan sinkron terkait dengan frekuensi listrik dan jumlah kutub. Konfigurasi dua kutub lazim untuk unit berkecepatan 3.000 rpm pada sistem 50 Hz, sedangkan konfigurasi empat kutub lazim untuk 1.500 rpm pada 50 Hz. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>n</var><sub>s</sub> adalah kecepatan sinkron dalam putaran per menit (rpm), <var>f</var> adalah frekuensi listrik dalam hertz (Hz), dan <var>P</var> adalah jumlah kutub. Rotor silinder memiliki inti tempa dengan kutub medan yang terbentuk melalui distribusi belitan pada slot, bukan melalui kutub menonjol yang terpasang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rumus <var>n</var><sub>s</sub> = 120<var>f</var>/<var>P</var>. Untuk menentukan konfigurasi, tetapkan frekuensi jaringan, pilih jumlah kutub, lalu hitung kecepatan sinkron. Kecepatan operasi aktual generator tersinkron mengikuti kecepatan medan putar, dengan selisih kecil yang dapat muncul selama kondisi transien dan pengukuran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada jaringan 60 Hz, rotor dua kutub memiliki kecepatan sinkron 120 × 60 / 2 = 3.600 rpm. Rotor empat kutub pada frekuensi sama memiliki kecepatan sinkron 120 × 60 / 4 = 1.800 rpm. <strong>Latihan:</strong> Hitung kecepatan sinkron rotor enam kutub pada sistem 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan dibatasi pada generator sinkron yang digerakkan turbin uap. Tidak membahas turbogenerator gas (PLTG), generator hidro, atau generator diesel sebagai pokok konstruksi rotor.</p>
<h4>Keterkaitan</h4>
<p>Kecepatan dan jumlah kutub menjadi landasan untuk memahami gaya sentrifugal pada rotor, rancangan belitan medan, kebutuhan pengekangan mekanis, dan analisis getaran poros.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan jumlah kutub dengan jumlah pasangan kutub dapat menyebabkan hasil kecepatan meleset dua kali lipat. Kesalahan lain adalah memakai kecepatan sinkron 50 Hz untuk perhitungan unit yang terhubung ke sistem 60 Hz.</p>
</details>

<details><summary><h3>B. Baja Tempa Padat, Slot Medan, dan Belitan Rotor</h3></summary><p><strong>Catatan:</strong> Fokus pada bahan inti rotor, geometri slot radial, dan fungsi belitan medan pada rotor silinder berkecepatan tinggi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan fungsi baja tempa padat sebagai badan rotor serta menjelaskan penempatan belitan medan dalam slot yang dibuat pada permukaan rotor.</p>
<h4>Poin bahasan</h4>
<p>Badan rotor turbogenerator umumnya dibuat dari baja tempa berkekuatan tinggi agar mampu menahan tegangan mekanis akibat putaran. Slot pada permukaan rotor menampung konduktor belitan medan; susunan dan distribusinya membentuk pasangan kutub magnet. Belitan medan dialiri arus searah melalui sistem eksitasi yang sesuai dengan rancangan mesin. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>I</var><sub>f</sub> menyatakan arus medan, <var>N</var><sub>f</sub> jumlah lilitan medan efektif, dan <var>B</var> rapat fluks magnetik. Slot medan adalah alur pada badan rotor untuk menempatkan konduktor dan isolasinya. Istilah radial pada konteks ini merujuk pada orientasi slot terhadap arah radial badan rotor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model elektromagnetik sederhana, gaya gerak magnet dapat dinyatakan sebagai <var>F</var> = <var>N</var><sub>f</sub><var>I</var><sub>f</sub>. Prosedur kajian meliputi identifikasi jalur fluks, lokasi slot, susunan penghantar dan isolasi, serta pemeriksaan kesesuaian rancangan termal dan mekanis. Perhitungan rinci memerlukan data geometri, bahan, dan kondisi operasi mesin tertentu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika belitan medan memiliki 40 lilitan efektif dan dialiri arus 5 A, gaya gerak magnet model sederhananya adalah 40 × 5 = 200 ampere-lilitan. Nilai ini tidak dengan sendirinya menentukan rapat fluks tanpa data lintasan magnetik. <strong>Latihan:</strong> Hitung gaya gerak magnet untuk 60 lilitan efektif dengan arus medan 4 A.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menitikberatkan pada rotor tempa padat dan belitan medan turbogenerator uap. Tidak mengulas desain rinci proses metalurgi, pembuatan slot, atau prosedur perbaikan pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Slot dan belitan medan berhubungan langsung dengan distribusi kutub, keseimbangan massa rotor, pembuangan panas, dan kebutuhan pengamanan konduktor terhadap gaya sentrifugal.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap slot hanya sebagai ruang penghantar mengabaikan pengaruhnya terhadap kekuatan mekanis, isolasi, dan aliran panas. Gaya gerak magnet juga tidak boleh disamakan langsung dengan rapat fluks tanpa mempertimbangkan lintasan magnetik.</p>
</details>

<details><summary><h3>C. Retaining Ring dan Penahanan Belitan pada Kecepatan Tinggi</h3></summary><p><strong>Catatan:</strong> Fokus pada fungsi mekanis retaining ring non-magnetik serta pertimbangan gaya sentrifugal di ujung belitan rotor.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana retaining ring menahan bagian ujung belitan medan dan mengapa karakteristik bahan serta pemasangannya perlu diperhitungkan pada rotor berkecepatan tinggi.</p>
<h4>Poin bahasan</h4>
<p>Retaining ring menahan belitan ujung rotor terhadap gaya sentrifugal saat mesin berputar. Pada banyak rancangan, komponen ini menggunakan bahan berkekuatan tinggi yang non-magnetik untuk membatasi pengaruh magnetik dan memenuhi kebutuhan mekanis. Pemilihan bahan, tegangan, kecocokan pemasangan, dan kondisi permukaan harus mengikuti spesifikasi pabrikan serta standar yang berlaku. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>m</var> adalah massa bagian yang ditahan, <var>r</var> jarak radial dari sumbu putar, <var>ω</var> kecepatan sudut dalam radian per detik, dan <var>F</var><sub>c</sub> gaya sentrifugal. Retaining ring adalah cincin penahan mekanis pada bagian ujung rotor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan massa terkonsentrasi, gaya sentrifugal dinyatakan sebagai <var>F</var><sub>c</sub> = <var>m</var><var>r</var><var>ω</var><sup>2</sup>, dengan <var>ω</var> = 2π<var>n</var>/60 untuk kecepatan <var>n</var> dalam rpm. Evaluasi rancangan nyata memerlukan distribusi massa, geometri cincin, sifat bahan, kondisi pemasangan, dan faktor keselamatan yang ditetapkan perancang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah massa ilustratif 2 kg berada pada radius 0,5 m dan berputar pada 3.000 rpm. Kecepatan sudutnya 2π × 3.000 / 60 = 100π rad/s, sehingga gaya sentrifugal pendekatannya 2 × 0,5 × (100π)<sup>2</sup> = 10.000π<sup>2</sup> N, sekitar 98.696 N. Angka ini bukan spesifikasi desain retaining ring. <strong>Latihan:</strong> Hitung gaya sentrifugal pendekatan untuk massa 1,5 kg pada radius 0,4 m dan 1.500 rpm.</p>
<h4>Batas Cakupan</h4>
<p>Uraian bersifat prinsipil dan tidak memberikan instruksi pembongkaran, pemasangan, atau penilaian kelayakan retaining ring pada unit tertentu. Pekerjaan tersebut mengikuti prosedur pabrikan dan ketentuan keselamatan fasilitas.</p>
<h4>Keterkaitan</h4>
<p>Retaining ring berhubungan dengan desain ujung belitan, distribusi massa rotor, eksitasi, inspeksi mekanis, dan batas kecepatan operasi yang diizinkan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sifat non-magnetik sebagai satu-satunya kriteria pemilihan bahan mengabaikan kekuatan mekanis dan kompatibilitas rancangan. Menggunakan gaya dari model massa terkonsentrasi sebagai nilai tegangan aktual cincin juga tidak tepat.</p>
</details>

<details><summary><h3>D. Keseimbangan Dinamik dan Getaran Rotor</h3></summary><p><strong>Catatan:</strong> Fokus pada ketakseimbangan massa, respons dinamik, pengukuran getaran, dan hubungan antara keseimbangan rotor dengan operasi unit.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami tujuan keseimbangan dinamik rotor serta membedakan ketakseimbangan massa dari sumber getaran lain pada rangkaian turbogenerator.</p>
<h4>Poin bahasan</h4>
<p>Ketakseimbangan massa menghasilkan gaya periodik yang meningkat terhadap kuadrat kecepatan putar. Keseimbangan dinamik menilai distribusi massa pada bidang-bidang rotor, bukan hanya kondisi satu bidang. Evaluasi getaran perlu mempertimbangkan pengukuran, kondisi bantalan, kopling, keselarasan, dan respons sistem poros; standar pengujian mesin sinkron memberi kerangka untuk prosedur pengujian yang relevan. [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>U</var> adalah ketakseimbangan, lazim dinyatakan sebagai hasil kali massa dan eksentrisitas; <var>m</var> adalah massa tak seimbang dan <var>e</var> eksentrisitas. <var>F</var><sub>u</sub> adalah gaya periodik akibat ketakseimbangan. Getaran merupakan respons dinamik yang dapat diukur sebagai perpindahan, kecepatan, atau percepatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model sederhana, <var>U</var> = <var>m</var><var>e</var> dan <var>F</var><sub>u</sub> = <var>U</var><var>ω</var><sup>2</sup>. Prosedur umum mencakup pemeriksaan kondisi mesin, pengukuran getaran pada titik yang ditetapkan, analisis amplitudo dan fase, lalu penilaian terhadap batas pabrikan dan standar yang berlaku. Koreksi massa dilakukan hanya melalui metode dan persetujuan teknis yang ditetapkan untuk unit tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ketakseimbangan ilustratif sebesar 0,01 kg·m pada 3.000 rpm menghasilkan gaya periodik model sebesar 0,01 × (100π)<sup>2</sup> = 100π<sup>2</sup> N, sekitar 987 N. Nilai ini adalah estimasi model, bukan batas penerimaan getaran. <strong>Latihan:</strong> Hitung gaya model untuk ketakseimbangan 0,02 kg·m pada 1.500 rpm.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan ambang getaran universal atau metode koreksi untuk rotor tertentu. Penilaian penerimaan dan tindakan korektif harus mengacu pada dokumen pabrikan, standar yang relevan, dan prosedur fasilitas.</p>
<h4>Keterkaitan</h4>
<p>Keseimbangan dinamik berkaitan dengan kecepatan operasi, kecepatan kritis, kondisi bantalan, keselarasan rangkaian poros, dan pemantauan kondisi unit.</p>
<h4>Kesalahan umum</h4>
<p>Mengaitkan setiap getaran tinggi dengan ketakseimbangan saja dapat mengabaikan gangguan bantalan, kelonggaran, atau keselarasan. Membandingkan hasil pengukuran tanpa memperhatikan titik, arah, kondisi operasi, dan satuan juga dapat menyesatkan.</p>
</details>

<details><summary><h3>E. Kecepatan Kritis Poros dan Batas Operasi</h3></summary><p><strong>Catatan:</strong> Fokus pada konsep kecepatan kritis, respons resonansi, dan perlunya menilai rotor sebagai bagian dari sistem poros turbin-generator.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan makna kecepatan kritis poros serta alasan evaluasinya diperlukan dalam rancangan, pengujian, dan pengoperasian rangkaian turbogenerator.</p>
<h4>Poin bahasan</h4>
<p>Kecepatan kritis berkaitan dengan kondisi ketika frekuensi eksitasi putar mendekati frekuensi alami sistem poros, sehingga respons getaran dapat meningkat. Nilainya dipengaruhi kekakuan poros, distribusi massa, bantalan, kopling, dan konfigurasi rangkaian. Penilaian harus dilakukan untuk sistem yang dirancang dan diuji, bukan dengan menganggap satu angka berlaku bagi semua turbogenerator. [S2] [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>n</var><sub>c</sub> adalah kecepatan kritis dalam rpm, <var>f</var><sub>n</sub> adalah frekuensi alami dalam hertz, dan <var>ω</var><sub>n</sub> adalah frekuensi alami sudut dalam radian per detik. Resonansi adalah peningkatan respons ketika frekuensi eksitasi mendekati frekuensi alami.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungan satu mode ideal antara frekuensi alami dan kecepatan adalah <var>n</var><sub>c</sub> = 60<var>f</var><sub>n</sub>. Sebagai model ilustratif massa-pegas sederhana, <var>f</var><sub>n</sub> = (1/2π)√(<var>k</var>/<var>m</var>), dengan <var>k</var> kekakuan ekuivalen dan <var>m</var> massa ekuivalen. Analisis mesin nyata memerlukan model rotor, bantalan, kopling, kondisi tumpuan, dan validasi sesuai prosedur teknis yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika frekuensi alami ilustratif suatu mode adalah 25 Hz, kecepatan yang bersesuaian adalah 60 × 25 = 1.500 rpm. Angka tersebut hanya menunjukkan konversi frekuensi-kecepatan dan bukan data kecepatan kritis unit tertentu. <strong>Latihan:</strong> Hitung kecepatan yang bersesuaian dengan frekuensi alami 40 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan jarak aman universal antara kecepatan operasi dan kecepatan kritis. Batas yang diterapkan bergantung pada desain, hasil analisis, dokumen pabrikan, dan ketentuan operasi unit.</p>
<h4>Keterkaitan</h4>
<p>Kecepatan kritis perlu dipahami bersama konfigurasi dua kutub atau empat kutub, keseimbangan dinamik, kecepatan putar nominal, dan pengukuran getaran. Pemeriksaan proteksi generator seperti diferensial 87G berada pada ranah proteksi listrik dan tidak menggantikan analisis dinamik poros. [S4] [S5][S6]</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kecepatan kritis sama dengan kecepatan sinkron tanpa analisis adalah keliru. Kecepatan kritis merupakan karakteristik dinamik sistem poros; kecepatan sinkron ditentukan oleh frekuensi listrik dan jumlah kutub.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Generator Hidro (Hydro Generator) Kutub Menonjol</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas generator sinkron hidro berkutub menonjol, konstruksi poros vertikal dan horizontal, rotor, bantalan, inersia, serta proteksi terhadap kecepatan runaway. Data desain dan batas operasi akhir harus mengikuti spesifikasi pabrikan dan studi sistem.</p>

<details><summary><h3>A. Karakteristik Operasi dan Kecepatan Sinkron</h3></summary>
<p><strong>Catatan:</strong> Fokus pada hubungan frekuensi, jumlah kutub, dan kecepatan generator hidro.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa generator hidro umumnya dirancang berkecepatan rendah dengan jumlah kutub banyak.</p>
<h4>Poin bahasan</h4>
<p>Bahas hubungan kecepatan sinkron dengan frekuensi dan jumlah kutub; rentang 6–60 kutub serta sekitar 100–1.000 rpm pada sistem 50 Hz; kaitan kecepatan turbin air dengan pemilihan kutub. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>n</var> adalah kecepatan sinkron dalam rpm, <var>f</var> frekuensi dalam Hz, dan <var>P</var> jumlah kutub, yang harus berupa bilangan genap untuk mesin sinkron konvensional.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan <var>n</var> = 120<var>f</var>/<var>P</var>. Tentukan frekuensi sistem dan kecepatan poros turbin yang direncanakan, lalu pilih jumlah kutub yang menghasilkan kecepatan sinkron sesuai kebutuhan. Periksa kesesuaian dengan rancangan mekanis dan karakteristik turbin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada frekuensi 50 Hz dan 20 kutub, <var>n</var> = 120 × 50/20 = 300 rpm. Pemeriksaan rentang: mesin 10 kutub beroperasi sinkron pada 600 rpm, sedangkan mesin 48 kutub pada 125 rpm. Latihan: hitung kecepatan sinkron mesin 36 kutub pada 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Angka rentang merupakan gambaran desain yang lazim, bukan batas mutlak untuk semua unit. Pembahasan dibatasi pada generator hidro sinkron; PLTG tidak termasuk cakupan bab.</p>
<h4>Keterkaitan</h4>
<p>Kecepatan sinkron menjadi dasar penentuan konstruksi poros, diameter rotor, jumlah kutub, dan evaluasi kecepatan runaway pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan jumlah pasangan kutub sebagai nilai <var>P</var> dalam rumus; menganggap kecepatan sinkron sama dengan kecepatan turbin saat kondisi transien; serta mengabaikan frekuensi sistem ketika memilih jumlah kutub.</p>
</details>

<details><summary><h3>B. Konstruksi Poros Vertikal dan Horizontal</h3></summary>
<p><strong>Catatan:</strong> Fokus pada susunan mekanis generator dan turbin serta konsekuensi orientasi poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan tata letak poros vertikal dan horizontal berdasarkan susunan unit, dukungan mekanis, dan kebutuhan ruang.</p>
<h4>Poin bahasan</h4>
<p>Uraikan susunan generator di atas atau berdekatan dengan turbin, jalur beban aksial dan radial, akses pemeliharaan, serta koordinasi fondasi. Pilihan orientasi mengikuti konfigurasi stasiun dan turbin, bukan sekadar jumlah kutub. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>Poros vertikal memiliki sumbu putar tegak; poros horizontal memiliki sumbu putar mendatar. Beban aksial bekerja sejajar sumbu poros, sedangkan beban radial bekerja tegak lurus terhadap sumbu tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kajian awal, dokumentasikan orientasi poros, arah aliran beban, posisi bantalan, celah udara, akses pembongkaran, serta titik ukur getaran dan temperatur. Verifikasi reaksi bantalan dan kekakuan struktur melalui perhitungan mekanis yang sesuai rancangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: unit berporos vertikal berputar pada 150 rpm. Waktu untuk satu putaran adalah 60/150 = 0,4 detik. Angka ini menyatakan periode putar, bukan waktu satu putaran turbin air atau durasi transien. Latihan: hitung periode putar unit berporos horizontal yang beroperasi pada 300 rpm.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini menjelaskan prinsip tata letak, bukan desain detail fondasi, analisis elemen hingga, atau prosedur pemasangan khusus pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Orientasi poros menentukan penempatan bantalan dan cara beban rotor diteruskan ke struktur. Hubungannya dengan bantalan tekan dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua generator hidro berporos vertikal; mengabaikan gaya aksial pada unit vertikal; serta menyimpulkan orientasi poros hanya dari kecepatan nominal.</p>
</details>

<details><summary><h3>C. Rotor Rim dan Pole Shoes</h3></summary>
<p><strong>Catatan:</strong> Fokus pada rotor berkutub menonjol, pelek rotor, kutub medan, dan kebutuhan kekuatan mekanis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagian utama rotor generator hidro berkutub menonjol dan fungsi masing-masing bagian.</p>
<h4>Poin bahasan</h4>
<p>Bahas rim atau badan rotor, kutub yang dipasang pada rim, pole shoes sebagai bagian kutub yang membentuk permukaan medan, kumparan medan, serta pengaruh diameter besar dan kecepatan rendah terhadap rancangan. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>Rim adalah bagian struktural berputar yang menopang kutub. Pole shoe adalah bagian kutub yang melebar ke arah celah udara. Kumparan medan menghasilkan fluks magnet saat dialiri arus eksitasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kecepatan keliling rotor dapat diperkirakan dengan <var>v</var> = π<var>D</var><var>n</var>/60, dengan <var>D</var> sebagai diameter dalam meter dan <var>n</var> sebagai kecepatan rpm. Pemeriksaan desain juga mencakup gaya sentrifugal, sambungan kutub, kekakuan rim, dan keseragaman celah udara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk diameter rotor 8 m pada 150 rpm, <var>v</var> = π × 8 × 150/60 = 20π, atau sekitar 62,83 m/s. Latihan: hitung kecepatan keliling rotor berdiameter 6 m pada 200 rpm, lalu jelaskan dua pemeriksaan mekanis yang perlu dilakukan.</p>
<h4>Batas Cakupan</h4>
<p>Nilai kecepatan keliling contoh bukan batas aman universal. Batas material, sambungan, dan tegangan harus ditetapkan dari desain serta persetujuan pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Jumlah kutub dan kecepatan menentukan geometri rotor; inersia rotor dan batas kecepatannya berkaitan dengan pembahasan GD² serta runaway.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan pole shoe dengan seluruh kutub; menilai kekuatan rotor hanya dari kecepatan nominal; serta mengabaikan pengaruh sambungan kutub dan ketidakseragaman celah udara.</p>
</details>

<details><summary><h3>D. Inersia Rotor dan Efek Flywheel GD²</h3></summary>
<p><strong>Catatan:</strong> Fokus pada penyimpanan energi rotasi dan pengaruh inersia terhadap respons kecepatan unit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arti inersia rotor dan bagaimana massa yang terdistribusi terhadap sumbu putar memengaruhi perubahan kecepatan.</p>
<h4>Poin bahasan</h4>
<p>Bahas momen inersia, energi kinetik rotasi, konstanta inersia, serta penggunaan GD² sebagai besaran flywheel dalam praktik tertentu. Jelaskan bahwa definisi dan satuan GD² bergantung pada konvensi dokumen dan sistem satuan. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>J</var> adalah momen inersia dalam kg·m², <var>ω</var> adalah kecepatan sudut dalam rad/s, dan energi rotasi <var>E</var> dinyatakan dalam joule. GD² adalah istilah praktis untuk karakteristik flywheel yang harus dibaca bersama definisi satuannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan <var>E</var> = ½<var>Jω</var>² dan <var>ω</var> = 2π<var>n</var>/60. Untuk perubahan kecepatan, bandingkan energi pada kecepatan awal dan akhir. Jangan mengonversi GD² ke <var>J</var> tanpa memastikan konvensi yang dipakai dalam data pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rotor dengan <var>J</var> = 10.000 kg·m² berputar pada 300 rpm. Kecepatan sudutnya adalah 10π rad/s, sehingga <var>E</var> = ½ × 10.000 × (10π)² = 500.000π² J, atau sekitar 4,935 MJ. Latihan: hitung energi rotasi jika rotor yang sama berputar pada 150 rpm.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menghitung energi air, efisiensi turbin, ataupun respons governor. Nilai GD² dan inersia aktual harus mengacu pada data unit dan konvensi satuan yang dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Inersia memengaruhi laju perubahan kecepatan setelah gangguan beban atau gangguan mekanis, tetapi tidak menggantikan fungsi governor maupun proteksi runaway.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap GD² dan <var>J</var> identik tanpa konversi; mencampur rpm dengan rad/s dalam rumus energi; serta menganggap inersia besar dapat mencegah semua kondisi overspeed.</p>
</details>

<details><summary><h3>E. Bantalan Tekan dan Pengelolaan Beban Aksial</h3></summary>
<p><strong>Catatan:</strong> Fokus pada bantalan tekan, jalur beban aksial, pelumasan, serta pemantauan kondisi bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami fungsi bantalan tekan pada unit hidro, khususnya untuk menahan beban aksial rotor dan komponen yang terhubung.</p>
<h4>Poin bahasan</h4>
<p>Uraikan fungsi bantalan tekan, pembagian beban pada permukaan bantalan, sistem pelumasan, pemantauan temperatur, getaran, dan kondisi minyak. Penentuan beban rencana dan batas operasi harus mengikuti konfigurasi unit serta spesifikasi pabrikan. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>Bantalan tekan atau thrust bearing menopang beban sejajar sumbu poros. Beban total dapat berasal dari massa komponen berputar dan gaya aksial yang diteruskan oleh turbin serta susunan unit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pemeriksaan konseptual, susun neraca beban aksial dengan menjumlahkan kontribusi beban yang relevan sesuai arah. Catat temperatur, tekanan atau aliran pelumas jika tersedia, getaran, dan perubahan kondisi minyak; bandingkan hasilnya dengan alarm serta batas trip yang disetujui.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika massa rotor yang ditopang adalah 20.000 kg, gaya beratnya pada gravitasi 9,81 m/s² adalah 20.000 × 9,81 = 196.200 N, atau 196,2 kN. Nilai ini belum mencakup gaya aksial tambahan dari turbin. Latihan: hitung gaya berat untuk massa 15.000 kg dengan gravitasi 9,81 m/s².</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan contoh hanya menunjukkan gaya berat. Desain bantalan memerlukan data beban lengkap, kondisi pelumasan, temperatur, geometri, dan analisis pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Bantalan tekan berkaitan langsung dengan konfigurasi poros, jalur beban unit, sistem pelumasan, dan pemantauan proteksi mekanis.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap gaya berat sebagai satu-satunya beban bantalan; mengabaikan arah gaya; serta mengubah setelan alarm atau trip tanpa kajian teknis dan prosedur persetujuan.</p>
</details>

<details><summary><h3>F. Runaway Speed dan Koordinasi Proteksi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada kenaikan kecepatan ketika beban listrik hilang, batas mekanis unit, dan fungsi lapis proteksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan risiko runaway speed dan membedakan pengendalian kecepatan oleh sistem mekanis dari proteksi listrik generator.</p>
<h4>Poin bahasan</h4>
<p>Bahas kondisi pelepasan beban, respons governor dan sistem penutup aliran air, batas kecepatan runaway yang ditentukan pabrikan, pemantauan overspeed, serta koordinasi trip. Proteksi diferensial 87G mendeteksi gangguan internal listrik, bukan menggantikan proteksi overspeed mekanis. [S4] [S5][S6]</p>
<h4>Definisi &amp; notasi</h4>
<p>Runaway speed adalah kecepatan yang dapat dicapai turbin-generator saat beban listrik hilang dan masukan energi air masih tersedia. Overspeed adalah kondisi kecepatan melebihi batas atau setelan yang ditentukan untuk unit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio kecepatan terhadap nominal dapat dinyatakan sebagai <var>r</var> = <var>n</var>/<var>n</var><sub>nom</sub>. Prosedur kajian mencakup pengambilan data karakteristik runaway pabrikan, verifikasi sensor dan rantai trip, pengujian sistem governor sesuai prosedur, serta pemeriksaan koordinasi alarm dan trip. Jangan menetapkan ambang tanpa data desain yang sah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: unit berkecepatan nominal 150 rpm mencapai 300 rpm saat transien. Rasio kecepatannya adalah 300/150 = 2,0, atau 200 persen dari nominal. Ini hanya rasio aritmetis, bukan pernyataan bahwa kondisi tersebut aman atau nilai runaway yang dapat diterima. Latihan: hitung rasio kecepatan unit nominal 200 rpm ketika mencapai 260 rpm, lalu sebutkan dua data pabrikan yang diperlukan sebelum menilai risikonya.</p>
<h4>Batas Cakupan</h4>
<p>Nilai contoh bukan setelan relay atau batas operasi. Bab ini tidak menetapkan ambang proteksi; batas aktual, logika trip, dan pengujian harus mengacu pada desain unit, standar yang berlaku, serta prosedur operator.</p>
<h4>Keterkaitan</h4>
<p>Proteksi overspeed berkoordinasi dengan governor, sistem hidraulik, pemutus generator, dan proteksi listrik. Fungsi 87G ditujukan untuk gangguan diferensial internal, sedangkan proteksi kecepatan menangani bahaya mekanis overspeed.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap relay 87G melindungi generator dari semua jenis gangguan; menggunakan nilai runaway unit lain sebagai setelan; serta menganggap pelepasan pemutus generator saja selalu menghentikan kenaikan kecepatan turbin.</p>
</details>
</details>

<details><summary><h2>Bab 4: Generator Diesel (Diesel Generator) untuk Pembangkit Terisolasi dan Cadangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas generator sinkron yang digerakkan mesin diesel untuk operasi terisolasi dan cadangan, dengan perhatian pada torsi pulsatif, peredaman osilasi, kelas rating, dan respons terhadap perubahan beban. Pemilihan rating dan batas operasi akhir harus mengikuti standar yang berlaku serta data pabrikan mesin dan alternator.</p>

<details><summary><h3>A. Rantai Konversi Energi dan Karakteristik Torsi Pulsatif</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada hubungan mesin diesel, poros, dan generator sinkron, termasuk sumber pulsasi torsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana pembakaran periodik dalam mesin torak menghasilkan torsi yang berubah terhadap sudut poros, serta bagaimana perubahan tersebut dapat memengaruhi kecepatan dan sudut rotor generator.</p>
<h4>Poin bahasan</h4>
<p>Aliran energi mencakup pembakaran bahan bakar, torsi poros engkol, kopling atau roda gila, dan konversi elektromagnetik pada alternator. Torsi tiap silinder muncul dalam pulsa; jumlah silinder, urutan pembakaran, konfigurasi poros, dan putaran menentukan pola harmoniknya. Ketidakseragaman torsi dapat menimbulkan getaran torsional, modulasi kecepatan, dan osilasi sudut rotor. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>T</var><sub>m</sub> adalah torsi mekanis sesaat, <var>T</var><sub>e</sub> torsi elektromagnetik, <var>J</var> momen inersia gabungan, <var>ω</var> kecepatan sudut, dan <var>δ</var> sudut rotor terhadap medan putar sinkron. Torsi rata-rata tidak menggambarkan amplitudo pulsasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model mekanis ringkas: <var>J</var> d<var>ω</var>/d<var>t</var> = <var>T</var><sub>m</sub> − <var>T</var><sub>e</sub> − <var>T</var><sub>loss</sub>. Untuk daya poros rata-rata, <var>P</var> = <var>T</var><sub>avg</sub><var>ω</var>. Evaluasi desain menggunakan data pabrikan tentang torsi harmonik, inersia, kopling, dan frekuensi alami; hindari menyamakan model torsi rata-rata dengan analisis torsional.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: mesin menghasilkan daya poros 500 kW pada 1.500 putaran per menit. Kecepatan sudutnya 2π × 1.500/60 = 50π rad/s, sehingga torsi rata-rata sekitar 500.000/(50π) = 3.183 N·m. Nilai ini tidak menyatakan torsi puncak tiap langkah pembakaran.</p>
<p>Latihan: Hitung torsi rata-rata pada daya poros 750 kW dan putaran 1.500 putaran per menit. Jelaskan mengapa hasilnya tidak cukup untuk menentukan amplitudo getaran torsional.</p>
<h4>Batas Cakupan</h4>
<p>Analisis rinci poros engkol, desain bantalan mesin, dan pemodelan pembakaran tidak dibahas. Bab ini tidak membahas pembangkit listrik tenaga gas.</p>
<h4>Keterkaitan</h4>
<p>Pulsasi torsi menjadi masukan untuk memahami osilasi sudut dan fungsi damper winding pada subbab B, serta memengaruhi pemilihan alternator dan evaluasi respons beban.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan torsi rata-rata seolah-olah torsi sesaat; mengabaikan inersia dan kopling; serta menganggap semua variasi kecepatan berasal dari governor tanpa memeriksa dinamika torsional.</p>
</details>

<details><summary><h3>B. Osilasi Sudut Rotor dan Damper Winding</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada respons rotor sinkron terhadap gangguan torsi dan kontribusi damper winding terhadap peredaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan osilasi sudut rotor setelah gangguan dan menjelaskan mekanisme arus induksi pada damper winding yang menghasilkan torsi peredam.</p>
<h4>Poin bahasan</h4>
<p>Perubahan daya mekanis atau elektris menggeser sudut rotor dari titik keseimbangan. Batang damper pada kutub rotor menyediakan jalur arus induksi ketika terjadi gerak relatif terhadap medan putar; interaksi arus dan medan menghasilkan torsi yang menentang gerak relatif tersebut. Efektivitas peredaman dipengaruhi desain mesin, kondisi operasi, dan frekuensi osilasi. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>δ</var> menyatakan sudut rotor, <var>H</var> konstanta inersia dalam detik, <var>P</var><sub>m</sub> daya mekanis, dan <var>P</var><sub>e</sub> daya elektris. Damper winding adalah konduktor pada kutub rotor yang berfungsi menghasilkan torsi peredam saat ada perubahan relatif medan dan rotor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persamaan ayunan dalam satuan per unit dapat ditulis 2<var>H</var> d²<var>δ</var>/d<var>t</var>² = <var>P</var><sub>m</sub> − <var>P</var><sub>e</sub>, dengan asumsi frekuensi dasar dan basis per unit konsisten. Untuk kajian praktis, gunakan parameter mesin dan model dinamis pabrikan; verifikasi respons melalui studi kestabilan atau pengujian yang sesuai, bukan hanya dari keberadaan damper winding.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada basis daya 1.000 kW, <var>H</var> = 2 s, dan ketakseimbangan awal <var>P</var><sub>m</sub> − <var>P</var><sub>e</sub> = 0,1 pu, percepatan sudut elektrik awal menurut persamaan ayunan adalah 0,1/(2 × 2) = 0,025 pu per detik kuadrat, sebelum memasukkan respons pengatur dan redaman.</p>
<p>Latihan: Dengan basis 800 kW, <var>H</var> = 3 s, dan ketakseimbangan awal 0,12 pu, hitung percepatan sudut elektrik awal. Sebutkan dua data tambahan yang dibutuhkan untuk memodelkan osilasi lengkap.</p>
<h4>Batas Cakupan</h4>
<p>Penentuan parameter damper winding dan desain elektromagnetik rotor tidak dibahas. Nilai redaman aktual harus diperoleh dari data mesin atau studi yang tervalidasi.</p>
<h4>Keterkaitan</h4>
<p>Osilasi sudut berkaitan dengan karakteristik torsi pulsatif pada subbab A dan dapat muncul bersamaan dengan respons frekuensi serta tegangan setelah step load.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap damper winding menghilangkan seluruh osilasi; menyamakan redaman rotor dengan pengaturan frekuensi oleh governor; dan memakai persamaan ayunan tanpa memeriksa basis serta satuan.</p>
</details>

<details><summary><h3>C. Rating Standby, Prime, dan Continuous Menurut ISO 8528</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemaknaan kelas rating kelompok pembangkit dan kecocokannya dengan pola operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan rating standby, prime, dan continuous, serta menghindari pemilihan kapasitas hanya berdasarkan angka daya pada pelat nama.</p>
<h4>Poin bahasan</h4>
<p>ISO 8528 mengelompokkan rating kelompok pembangkit berdasarkan kondisi penggunaan dan pola beban. Prime power ditujukan untuk operasi dengan beban bervariasi sesuai batas standar dan ketentuan pabrikan; continuous power ditujukan bagi operasi berkelanjutan pada beban konstan sesuai definisi rating; standby power untuk pasokan cadangan saat sumber utama terganggu, dengan batas operasi dan durasi yang ditetapkan. Detail penerapan bergantung pada bagian standar, edisi, serta deklarasi pabrikan. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>P</var><sub>standby</sub>, <var>P</var><sub>prime</sub>, dan <var>P</var><sub>continuous</sub> adalah daya aktif yang dinyatakan pabrikan untuk kelas rating terkait. Daya semu alternator dinyatakan dalam kVA atau MVA; faktor daya menghubungkan daya aktif dengan daya semu pada kondisi sinusoidal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sistem tiga fase seimbang, <var>S</var> = √3 <var>V</var><sub>LL</sub><var>I</var><sub>L</sub> dan <var>P</var> = √3 <var>V</var><sub>LL</sub><var>I</var><sub>L</sub> cos φ. Pilih rating berdasarkan pola jam operasi, variasi beban, faktor daya, suhu, ketinggian, dan batas pabrikan. Jangan menganggap rating standby sebagai rating yang boleh digunakan terus-menerus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: alternator tiga fase 400 V mengalirkan 720 A pada faktor daya 0,8. Daya semunya sekitar √3 × 400 × 720 = 499 kVA; daya aktifnya sekitar 499 × 0,8 = 399 kW. Pemilihan kelas standby, prime, atau continuous tetap bergantung pada pola tugas, bukan hasil hitung ini saja.</p>
<p>Latihan: Sebuah fasilitas memerlukan pasokan harian dengan beban yang berubah-ubah. Susun data operasi dan kondisi lokasi yang harus diperiksa sebelum memilih antara rating prime dan continuous.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan tabel derating universal atau nilai daya untuk semua mesin. Pendinginan hidrogen dan air pada turbogenerator tidak menjadi fokus; perbandingan standar terkait turbogenerator hanya relevan sebagai batas cakupan. [S3]</p>
<h4>Keterkaitan</h4>
<p>Rating harus selaras dengan kemampuan mesin diesel, alternator, sistem pendingin, dan strategi proteksi. Hubungan kW dan kVA juga menentukan evaluasi step load pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan rating mesin diesel dengan rating alternator; mengabaikan faktor daya; dan memilih kapasitas berdasarkan rating standby tanpa memeriksa durasi serta pola beban yang diizinkan.</p>
</details>

<details><summary><h3>D. Respons Transien terhadap Step Load Blok Besar</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada perubahan frekuensi dan tegangan saat beban besar dihubungkan mendadak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan faktor yang menentukan kemampuan generator diesel menerima step load dan cara menyusun evaluasi yang berlandaskan data pabrikan.</p>
<h4>Poin bahasan</h4>
<p>Penambahan beban aktif mendadak menaikkan torsi elektromagnetik dan mula-mula dapat menurunkan kecepatan serta frekuensi. Governor dan sistem bahan bakar kemudian menaikkan torsi mesin dengan waktu respons tertentu. Penambahan beban reaktif dapat menyebabkan penurunan tegangan yang ditangani sistem eksitasi. Besar step yang dapat diterima bergantung pada cadangan kapasitas, inersia, respons governor dan eksitasi, karakteristik beban, serta batas mesin dan alternator. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>Step load adalah perubahan beban yang diberikan dalam satu tahap. <var>ΔP</var> adalah perubahan daya aktif, <var>f</var> frekuensi, <var>V</var> tegangan, dan waktu pemulihan adalah waktu yang dibutuhkan respons untuk kembali ke rentang yang disepakati.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perubahan beban dalam per unit dihitung sebagai <var>ΔP</var><sub>pu</sub> = <var>ΔP</var>/<var>P</var><sub>basis</sub>. Evaluasi berurutan: tentukan beban awal dan step, periksa cadangan kW dan kVA, identifikasi faktor daya serta arus mula motor, lalu cocokkan hasil uji atau simulasi dengan batas frekuensi dan tegangan pabrikan. Jangan memakai rumus keadaan tunak untuk memprediksi nilai nadir transien tanpa parameter dinamis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator 500 kW yang sedang memasok 300 kW menerima tambahan beban aktif 100 kW. Step tersebut adalah 100/500 = 0,20 pu dari rating, dan beban akhir menjadi 400 kW atau 0,80 pu. Perhitungan ini tidak menentukan penurunan frekuensi; data respons governor dan karakteristik beban tetap diperlukan.</p>
<p>Latihan: Generator 800 kW beroperasi pada 520 kW. Beban 160 kW akan masuk dalam satu tahap. Hitung persentase step terhadap rating dan beban akhir sebagai persentase rating. Sebutkan data yang dibutuhkan untuk memperkirakan nadir frekuensi.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menjamin kemampuan menerima ukuran step tertentu untuk semua unit dan tidak menggantikan uji penerimaan atau kurva pabrikan. Pengasutan motor dan koordinasi beban dibahas hanya sejauh memengaruhi transien.</p>
<h4>Keterkaitan</h4>
<p>Respons step load dipengaruhi rating pada subbab C, torsi pulsatif pada subbab A, serta dinamika rotor dan peredaman pada subbab B. Hasil evaluasi juga menjadi masukan bagi skema pelepasan beban dan proteksi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kapasitas kW tersisa sama dengan kemampuan menerima step; mengabaikan kVA, faktor daya, dan arus mula; serta menganggap frekuensi dan tegangan pulih seketika setelah governor atau eksitasi merespons.</p>
</details>

<details><summary><h3>E. Integrasi Operasi, Pengujian, dan Proteksi Generator Diesel</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemeriksaan operasi dan perlindungan alternator dalam pembangkit terisolasi atau sistem cadangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan keputusan rating dan respons transien dengan pengujian, pemantauan, serta proteksi generator yang sesuai.</p>
<h4>Poin bahasan</h4>
<p>Pemeriksaan mencakup kecocokan rating mesin dan alternator, urutan fasa, tegangan, frekuensi, faktor daya, kondisi eksitasi, dan batas pembebanan. Proteksi diferensial generator 87G mendeteksi gangguan internal berdasarkan perbandingan arus pada zona yang dilindungi; penerapan harus mempertimbangkan transformator arus, logika, dan koordinasi proteksi. Prosedur pengujian mesin sinkron dan pedoman proteksi perlu merujuk standar serta dokumentasi yang sesuai. [S4] [S5][S6]</p>
<h4>Definisi &amp; notasi</h4>
<p>87G adalah fungsi proteksi diferensial generator. Zona proteksi ditentukan oleh lokasi transformator arus. Relay tidak menggantikan proteksi mesin diesel, pemantauan temperatur, atau perlindungan terhadap kondisi operasi di luar batas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pemeriksaan: cocokkan data pelat nama dan diagram; verifikasi rasio serta polaritas transformator arus; uji rangkaian dan logika trip sesuai prosedur yang disetujui; lakukan pengujian performa beban dengan pencatatan kW, kVA, faktor daya, frekuensi, dan tegangan; lalu tinjau hasil terhadap batas pabrikan dan standar yang berlaku. Setelan relay harus ditentukan melalui studi proteksi, bukan angka generik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: alternator 400 kVA pada faktor daya 0,8 memiliki daya aktif nominal 400 × 0,8 = 320 kW. Saat menguji beban 240 kW pada faktor daya 0,8, kebutuhan daya semunya adalah 240/0,8 = 300 kVA. Nilai tersebut adalah perhitungan beban, bukan rekomendasi setelan proteksi.</p>
<p>Latihan: Susun daftar lima pemeriksaan sebelum uji step load generator cadangan. Sertakan satu pemeriksaan terkait proteksi 87G dan satu pencatatan terkait transien.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan setelan relay, desain rangkaian trip, dan prosedur kerja bertegangan tidak diberikan. Pelaksanaan uji dan proteksi harus dilakukan personel kompeten dengan prosedur keselamatan dan dokumentasi pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengikat pembahasan torsi, peredaman, rating, dan step load menjadi proses evaluasi unit yang dapat ditelusuri melalui data operasi dan hasil pengujian.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap relay diferensial melindungi semua gangguan dan kondisi beban; mengabaikan polaritas transformator arus; serta menyatakan uji berhasil hanya berdasarkan beban akhir tanpa merekam frekuensi, tegangan, dan respons transien.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Rating Daya Aktif (MW), Daya Semu (MVA), dan Faktor Daya Nominal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan MW, Mvar, MVA, faktor daya nominal, pemilihan kapasitas transformator step-up unit (GSU), rating MCR, serta pengaruh suhu lingkungan. Contoh angka bersifat ilustratif; data nameplate dan batas operasi pabrikan tetap menjadi acuan proyek.</p>

<details><summary><h3>A. Segitiga Daya dan Hubungan MW, Mvar, serta MVA</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: membedakan daya aktif, reaktif, dan semu pada generator sinkron.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan matematis antara P, Q, dan S serta menafsirkan segitiga daya generator.</p>
<h4>Poin bahasan</h4>
<p>Daya aktif P menyatakan laju penyaluran energi aktif, daya reaktif Q berkaitan dengan pertukaran energi medan, sedangkan daya semu S adalah hasil gabungan keduanya. Untuk kondisi sinusoidal seimbang, besarannya memenuhi S = √(P² + Q²). Hubungan daya dan faktor daya dibahas dalam Chapman [S1] dan Fitzgerald, Kingsley, serta Umans [S2]. Rating dan kondisi pendinginan turbogenerator dirujuk pada perbandingan ANSI/IEEE Std C50.13 dan IEC 60034-3 [S3].</p>
<h4>Definisi &amp; notasi</h4>
<p><var>P</var> adalah daya aktif dalam MW; <var>Q</var> adalah daya reaktif dalam Mvar; <var>S</var> adalah daya semu dalam MVA. Faktor daya <var>pf</var> = P/S. Untuk generator yang memasok daya reaktif induktif ke sistem, faktor daya lazim dinyatakan lagging.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan S = √(P² + Q²), pf = P/S, dan Q = √(S² − P²). Tetapkan tanda Q sesuai konvensi diagram dan arah aliran daya proyek. Pastikan P, Q, dan S dinyatakan dalam satuan yang konsisten sebelum perhitungan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator memasok P = 100 MW pada pf = 0,85 lagging. Maka S = 100/0,85 = 117,65 MVA. Q = √(117,65² − 100²) = 61,97 Mvar, lagging menurut konvensi penyaluran daya reaktif ke sistem. Pemeriksaan: √(100² + 61,97²) ≈ 117,65 MVA.</p>
<p><strong>Soal latihan:</strong> Generator memasok 72 MW dan 54 Mvar. Hitung S dan faktor dayanya. Nyatakan asumsi arah Q yang digunakan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada generator sinkron turbin uap, hidro, dan diesel. Tidak membahas PLTG.</p>
<h4>Keterkaitan</h4>
<p>Segitiga daya menjadi dasar untuk membaca kurva kapabilitas generator, memilih rating MVA, dan mengevaluasi kebutuhan GSU.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan MW dengan MVA, menjumlahkan P dan Q secara aritmetis, atau mengabaikan tanda dan arah Q.</p>
</details>

<details><summary><h3>B. Faktor Daya Nominal dan Operasi Lagging</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: memahami pengaruh faktor daya nominal terhadap kebutuhan rating MVA dan kemampuan operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan faktor daya nominal 0,80–0,90 lagging dengan daya semu yang diperlukan untuk menyalurkan daya aktif tertentu.</p>
<h4>Poin bahasan</h4>
<p>Untuk daya aktif yang sama, faktor daya lebih rendah menghasilkan kebutuhan MVA dan arus lebih tinggi. Nilai nominal harus diambil dari spesifikasi generator, bukan dianggap sama untuk semua unit. Dasar hubungan daya dan mesin sinkron dijelaskan oleh Chapman [S1] serta Fitzgerald, Kingsley, dan Umans [S2]. Persyaratan rating turbogenerator dan pendinginan perlu diperiksa terhadap standar yang berlaku dan data pabrikan [S3].</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor daya nominal adalah nilai faktor daya yang menjadi dasar rating atau kondisi acuan peralatan sebagaimana ditetapkan dokumen pabrikan. Lagging menunjukkan karakter beban atau pertukaran daya reaktif induktif menurut konvensi yang digunakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kebutuhan MVA dengan S = P/pf. Untuk sistem tiga fase, arus saluran adalah I = S/(√3 V<sub>LL</sub>), dengan V<sub>LL</sub> sebagai tegangan antarfase. Bandingkan hasil dengan batas arus, pemanasan, dan kurva kapabilitas generator.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada keluaran 100 MW, pf 0,90 memerlukan S = 100/0,90 = 111,11 MVA. Pada pf 0,80, S = 100/0,80 = 125 MVA. Jadi penurunan faktor daya dari 0,90 menjadi 0,80 menaikkan kebutuhan daya semu sebesar 13,89 MVA pada daya aktif yang sama.</p>
<p><strong>Soal latihan:</strong> Sebuah generator berdaya aktif 84 MW direncanakan beroperasi pada pf 0,85 lagging. Hitung kebutuhan MVA dan arus pada tegangan terminal 13,8 kV.</p>
<h4>Batas Cakupan</h4>
<p>Nilai 0,80–0,90 lagging adalah rentang fokus pembahasan, bukan klaim bahwa seluruh generator memiliki nilai nominal yang sama. Batas eksitasi dan kapabilitas harus mengikuti kurva pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Faktor daya nominal memengaruhi rating MVA generator, arus terminal, dan pemilihan GSU.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pengaturan faktor daya dapat menghapus batas termal generator atau menyamakan nilai nominal dengan seluruh rentang operasi yang diizinkan.</p>
</details>

<details><summary><h3>C. Pemilihan Kapasitas Transformator Step-up Unit (GSU)</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menentukan rating awal GSU dari kebutuhan MVA generator dan memeriksa kondisi aplikasinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pemeriksaan awal pemilihan kapasitas GSU berdasarkan daya semu, arus, tegangan, dan kondisi layanan.</p>
<h4>Poin bahasan</h4>
<p>Kapasitas GSU dinyatakan dalam MVA dan harus sesuai dengan aliran daya yang direncanakan, tegangan, frekuensi, sistem pendinginan, serta kondisi lingkungan. Penerapan transformator bersama generator sinkron perlu dikoordinasikan dengan karakteristik mesin [S1], [S2]. Batas rating dan pendinginan turbogenerator menjadi pertimbangan antarmuka unit [S3]. Perangkat proteksi diferensial generator 87G melindungi zona generator, tetapi tidak menggantikan evaluasi rating GSU [S4], [S5][S6].</p>
<h4>Definisi &amp; notasi</h4>
<p>GSU adalah transformator penaik tegangan antara terminal generator dan jaringan. Rating nameplate GSU adalah kapasitas daya semu pada kondisi rating yang ditetapkan pabrikan, termasuk konfigurasi pendinginan yang dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan P dan faktor daya desain. 2. Hitung S = P/pf. 3. Hitung arus pada sisi tegangan yang relevan dengan I = S/(√3 V<sub>LL</sub>). 4. Pilih rating GSU yang memenuhi kebutuhan kontinu setelah koreksi kondisi lingkungan dan batas pendinginan. 5. Verifikasi tegangan, impedansi, tap, rugi-rugi, kemampuan hubung singkat, harmonisa, dan skema proteksi dengan studi proyek serta data pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator 100 MW pada pf 0,85 memerlukan 117,65 MVA. GSU dengan rating nameplate 125 MVA lebih besar daripada kebutuhan hitung awal tersebut pada kondisi ratingnya. Pada sisi 13,8 kV, arus ekuivalen untuk 117,65 MVA adalah 117,65 × 10⁶/(√3 × 13,8 × 10³) ≈ 4.922 A. Kecukupan akhir GSU belum dapat dipastikan tanpa pemeriksaan lingkungan, pendinginan, tegangan, beban bantu, dan data pabrikan.</p>
<p><strong>Soal latihan:</strong> Unit hidro 60 MW beroperasi pada pf 0,90 lagging. Hitung kebutuhan MVA dan tentukan pemeriksaan tambahan yang diperlukan sebelum memilih rating GSU.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup prinsip pemilihan awal GSU untuk unit turbin uap, hidro, dan diesel. Tidak mencakup desain rinci transformator atau PLTG.</p>
<h4>Keterkaitan</h4>
<p>Hasil pemilihan GSU harus konsisten dengan rating generator, tingkat tegangan jaringan, pendinginan, dan koordinasi proteksi.</p>
<h4>Kesalahan umum</h4>
<p>Memilih GSU hanya dari nilai MW, mengabaikan faktor daya, atau menganggap rating nameplate tetap berlaku tanpa memperhatikan kondisi lingkungan dan cara pendinginan.</p>
</details>

<details><summary><h3>D. Rating MCR dan Batas Operasi Kontinu</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: membedakan keluaran daya aktif, rating MVA, dan batas operasi kontinu yang ditentukan pabrikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penggunaan MCR sebagai batas acuan operasi kontinu sesuai definisi dan kondisi yang dicantumkan pada dokumen unit.</p>
<h4>Poin bahasan</h4>
<p>MCR (Maximum Continuous Rating) merujuk pada keluaran kontinu maksimum yang ditetapkan untuk kondisi operasi tertentu. Basis rating generator, batas termal, dan pendinginan harus dibaca bersama, bukan ditafsirkan hanya dari angka MW. Dasar mesin dan rating dibahas oleh Chapman [S1] serta Fitzgerald, Kingsley, dan Umans [S2]. Ketentuan rating dan pendinginan turbogenerator perlu ditinjau melalui standar yang relevan dan spesifikasi pabrikan [S3]. Prosedur pengujian mesin sinkron dapat membantu verifikasi kinerja sesuai lingkupnya [S5].</p>
<h4>Definisi &amp; notasi</h4>
<p>MCR adalah rating kontinu maksimum menurut definisi dokumen unit. Rating MVA membatasi kombinasi tegangan, arus, dan faktor daya; rating MW dapat dibatasi oleh penggerak mula, kondisi uap atau air, bahan bakar, serta batas generator. Definisi resmi proyek harus menentukan basis setiap nilai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa nameplate dan kurva kapabilitas. Untuk kondisi operasi yang dinilai, hitung S = P/pf dan pastikan kebutuhan MVA serta arus tidak melampaui batas kontinu. Verifikasi bahwa kondisi penggerak mula, tegangan, pendinginan, dan suhu sesuai dengan basis rating. Jangan menyimpulkan bahwa MCR dalam MW identik dengan rating MVA.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah generator memiliki rating 120 MVA dan batas MCR 102 MW pada kondisi yang ditentukan pabrikan. Pada pf 0,85, keluaran 102 MW memerlukan S = 102/0,85 = 120 MVA. Titik ini mencapai rating MVA; operasi kontinu pada titik tersebut hanya dapat diterima bila seluruh kondisi nameplate dan kurva kapabilitas mengizinkannya.</p>
<p><strong>Soal latihan:</strong> Unit diesel memiliki rating 90 MVA dan MCR 72 MW. Hitung faktor daya yang sesuai dengan kedua angka tersebut bila keduanya berlaku bersamaan pada kondisi rating.</p>
<h4>Batas Cakupan</h4>
<p>Penetapan MCR aktual bergantung pada definisi kontrak, penggerak mula, dan data pabrikan. Contoh tidak menggantikan uji penerimaan atau evaluasi desain.</p>
<h4>Keterkaitan</h4>
<p>MCR menghubungkan kemampuan penggerak mula dengan batas listrik generator dan kapasitas GSU.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap MCR selalu berarti keluaran MW generator tanpa syarat, atau mengabaikan kondisi pendinginan dan suhu yang menjadi dasar rating.</p>
</details>

<details><summary><h3>E. Margin Suhu Lingkungan dan Verifikasi Rating</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: menilai pengaruh suhu lingkungan terhadap kapasitas kontinu tanpa menggunakan faktor koreksi yang tidak tervalidasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi kebutuhan margin suhu lingkungan saat memeriksa rating generator dan GSU untuk operasi kontinu.</p>
<h4>Poin bahasan</h4>
<p>Suhu lingkungan memengaruhi kemampuan pelepasan panas dan dapat mengubah kapasitas kontinu yang diizinkan. Koreksi harus bersumber dari kurva atau jaminan pabrikan untuk kondisi pendinginan dan lokasi yang dimaksud. Pendinginan H₂/H₂O pada turbogenerator memiliki batas dan konfigurasi khusus yang perlu diperiksa [S3]. Prinsip mesin dan panas dibahas dalam Chapman [S1] serta Fitzgerald, Kingsley, dan Umans [S2]. Pemeriksaan proteksi generator 87G mengikuti rancangan zona dan koordinasi proteksi; relay bukan alat untuk menaikkan rating termal [S4], [S5][S6].</p>
<h4>Definisi &amp; notasi</h4>
<p>Suhu lingkungan adalah kondisi udara atau media pendingin di lokasi peralatan sesuai titik ukur dan definisi pabrikan. Margin suhu adalah cadangan desain terhadap kondisi lingkungan rujukan; bukan nilai koreksi universal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan suhu desain lokasi dengan kondisi rujukan rating. Gunakan kurva derating pabrikan untuk generator dan GSU secara terpisah. Hitung kapasitas tersedia menurut kurva itu, lalu pastikan P, S, arus, dan kebutuhan pendinginan tetap dalam batas kontinu. Konfirmasikan ventilasi, kualitas media pendingin, kebersihan penukar panas, dan alarm atau trip terkait.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ilustrasi hipotetis: anggap kurva pabrikan suatu peralatan menetapkan kapasitas kontinu 95% dari rating nameplate pada kondisi lokasi tertentu. Untuk rating 125 MVA, kapasitas terkoreksi adalah 0,95 × 125 = 118,75 MVA. Kebutuhan 117,65 MVA dari unit 100 MW pada pf 0,85 berada 1,10 MVA di bawah angka terkoreksi. Persentase 95% ini hanya asumsi latihan, bukan aturan derating umum; verifikasi margin desain dan toleransi tetap diperlukan.</p>
<p><strong>Soal latihan:</strong> GSU 100 MVA memiliki kurva pabrikan yang menyatakan kapasitas kontinu 92 MVA pada kondisi lokasi proyek. Apakah GSU mencukupi untuk unit 78 MW pada pf 0,85? Hitung kebutuhan MVA dan jelaskan pemeriksaan lanjut yang dibutuhkan.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan batas suhu, faktor derating, atau konfigurasi pendinginan yang berlaku untuk semua unit. Gunakan data pabrikan dan persyaratan proyek untuk generator maupun transformator.</p>
<h4>Keterkaitan</h4>
<p>Margin suhu memengaruhi pemilihan rating generator, MCR yang tersedia pada lokasi, kapasitas GSU, dan setelan alarm atau proteksi termal.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan satu persentase derating untuk semua mesin, menyamakan kondisi pendinginan H₂/H₂O dengan pendinginan transformator, atau menganggap relay diferensial 87G melindungi dari seluruh kondisi termal.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Kurva Kapabilitas dan Batas Operasi Termal Generator Pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membaca dan menggunakan kurva kapabilitas P-Q untuk generator sinkron turbin uap, hidro, dan diesel, termasuk batas termal stator dan rotor, batas eksitasi minimum, pemanasan ujung inti stator, serta pengaruh tekanan hidrogen. Kurva dan setelan operasi aktual harus mengikuti data pabrikan, kondisi pendinginan, serta koordinasi proteksi unit.</p>

<details><summary><h3>A. Dasar Diagram P-Q dan Rating Generator</h3></summary><p><strong>Catatan:</strong> Pahami konvensi tanda daya, rating, dan cara memetakan titik operasi pada diagram P-Q.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan rating MW dan MVA dengan daya aktif P, daya reaktif Q, faktor daya, dan batas arus stator pada diagram kapabilitas.</p>
<h4>Poin bahasan</h4>
<p>Diagram P-Q menempatkan P pada sumbu mendatar dan Q pada sumbu tegak. Tetapkan konvensi tanda sebelum membaca kurva: dalam bab ini, Q positif berarti generator memasok daya reaktif ke sistem dan Q negatif berarti generator menyerap daya reaktif. Untuk tegangan terminal tetap, batas arus stator membentuk lingkaran berpusat di titik asal, dengan jari-jari sama dengan rating MVA. Rating MW adalah batas daya aktif menurut desain dan kondisi penggerak mula, bukan pengganti rating MVA. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>P</var> adalah daya aktif dalam MW; <var>Q</var> adalah daya reaktif dalam MVAr; <var>S</var> adalah daya semu dalam MVA; <var>V</var> adalah tegangan antar-fasa terminal; <var>I</var> adalah arus saluran; dan <var>pf</var> adalah faktor daya. Hubungannya adalah <var>S</var> = √(<var>P</var><sup>2</sup> + <var>Q</var><sup>2</sup>). Untuk faktor daya tertinggal, generator memasok Q menurut konvensi bab ini; periksa konvensi tanda pada diagram pabrikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sistem tiga fasa seimbang, <var>S</var> = √3 <var>V</var><var>I</var>. Batas arus stator pada tegangan tetap dapat dinyatakan sebagai <var>P</var><sup>2</sup> + <var>Q</var><sup>2</sup> ≤ <var>S</var><sub>rated</sub><sup>2</sup>. Langkah pembacaan: pastikan basis MVA dan tegangan, tentukan tanda Q, plot titik operasi, lalu bandingkan titik itu dengan setiap batas kurva yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator berating 100 MVA pada 13,8 kV membawa P sebesar 80 MW. Pada batas arus stator, Q maksimum berdasarkan rating MVA adalah √(100<sup>2</sup> − 80<sup>2</sup>) = 60 MVAr. Faktor dayanya 80 ÷ 100 = 0,80. Arus saluran pada 100 MVA dan 13,8 kV adalah 100.000.000 ÷ (√3 × 13.800) ≈ 4.184 A.</p>
<p><strong>Latihan:</strong> Pada basis 100 MVA, hitung Q positif maksimum menurut batas arus stator untuk P sebesar 60 MW. Nyatakan juga faktor daya pada titik batas tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini menerangkan rating dan batas MVA, bukan menetapkan rating termal unit tertentu. Steam turbine generator, hydro generator, dan diesel generator dapat memiliki kurva berbeda. PLTG tidak dibahas dalam bab ini.</p>
<h4>Keterkaitan</h4>
<p>Dasar P-Q ini digunakan pada subbab berikut untuk menilai batas termal stator, rotor, stabilitas eksitasi, dan pemanasan ujung inti. Rating harus dibaca bersama kondisi pendinginan H<sub>2</sub> atau H<sub>2</sub>O yang ditetapkan pabrikan.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan MW dengan MVA, mengabaikan tanda Q, atau memakai lingkaran arus stator sebagai satu-satunya batas operasi adalah kesalahan yang dapat menghasilkan titik operasi tidak aman.</p>
</details>

<details><summary><h3>B. Batas Arus Stator dan Pemanasan Belitan</h3></summary><p><strong>Catatan:</strong> Batas stator berhubungan dengan pemanasan belitan dan bergantung pada tegangan terminal serta kondisi pendinginan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan arus stator dengan pemanasan tembaga dan cara menguji titik operasi terhadap batas MVA pada kurva.</p>
<h4>Poin bahasan</h4>
<p>Arus stator membawa komponen yang berkaitan dengan P maupun Q. Rugi resistif belitan berubah kira-kira sebanding dengan kuadrat arus, sehingga operasi dengan arus melebihi rating dapat meningkatkan pemanasan. Lingkaran batas stator pada diagram P-Q berlaku untuk basis tegangan dan kondisi pendinginan yang menjadi acuan kurva; perubahan tegangan dapat mengubah arus yang diperlukan untuk membawa daya. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>I</var><sub>a</sub> adalah arus jangkar atau arus stator; <var>S</var><sub>rated</sub> adalah rating daya semu; dan <var>V</var><sub>t</sub> adalah tegangan terminal. Batas termal stator membatasi kombinasi P dan Q yang menghasilkan arus stator yang diizinkan. Batas ini tidak menyatakan kemampuan rotor atau batas stabilitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tegangan terminal dan rating yang sama, hitung <var>S</var> = √(<var>P</var><sup>2</sup> + <var>Q</var><sup>2</sup>), kemudian bandingkan dengan <var>S</var><sub>rated</sub>. Jika tegangan aktual berbeda dari basis kurva, jangan menganggap batas MVA tetap mewakili batas arus yang sama tanpa merujuk kurva pabrikan. Catat pula temperatur dan status sistem pendinginan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Unit 120 MVA beroperasi pada P = 72 MW dan Q = 96 MVAr. Nilai S = √(72<sup>2</sup> + 96<sup>2</sup>) = √14.400 = 120 MVA. Titik ini tepat pada batas MVA nominal, sehingga tidak menyisakan margin arus stator terhadap rating tersebut.</p>
<p><strong>Latihan:</strong> Unit 120 MVA beroperasi pada P = 90 MW dan Q = 72 MVAr. Hitung S dan tentukan apakah titik berada di dalam atau tepat pada batas MVA nominal.</p>
<h4>Batas Cakupan</h4>
<p>Uraian ini tidak menggantikan evaluasi temperatur belitan, batas waktu pembebanan, atau instruksi pabrikan. Batas termal aktual dapat dipengaruhi rancangan belitan dan media pendingin H<sub>2</sub> atau H<sub>2</sub>O.</p>
<h4>Keterkaitan</h4>
<p>Walaupun titik operasi memenuhi batas stator, titik itu masih harus diuji terhadap batas arus medan rotor, batas eksitasi minimum, pemanasan ujung inti, serta batas penggerak mula.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua titik di dalam lingkaran MVA aman mengabaikan batas lain. Kesalahan lain ialah mengabaikan perubahan tegangan atau kondisi pendinginan saat membandingkan arus aktual dengan kurva rating.</p>
</details>

<details><summary><h3>C. Batas Arus Medan Rotor dan Eksitasi Generator</h3></summary><p><strong>Catatan:</strong> Batas rotor membatasi kemampuan generator memasok daya reaktif pada kondisi eksitasi dan pendinginan tertentu.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan perbedaan batas rotor dari batas stator serta menjelaskan dampak eksitasi terhadap kemampuan memasok MVAr.</p>
<h4>Poin bahasan</h4>
<p>Pada banyak kurva generator, batas arus medan rotor membatasi operasi pada sisi pemasokan Q. Peningkatan eksitasi dapat meningkatkan kemampuan memasok daya reaktif, tetapi juga menaikkan pemanasan medan rotor. Bentuk dan lokasi batas bergantung pada desain mesin, kondisi tegangan, dan sistem pendinginan; kurva ilustratif tidak boleh dipakai sebagai batas operasi unit tanpa validasi pabrikan. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p><var>I</var><sub>f</sub> adalah arus medan rotor. Batas arus medan menyatakan nilai maksimum yang diizinkan menurut rating termal dan kondisi operasi. <var>Q</var> positif pada bab ini menunjukkan generator memasok daya reaktif. Batas rotor bukan lingkaran arus stator, meskipun keduanya dapat membatasi titik operasi yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kurva kapabilitas yang disediakan pabrikan untuk membandingkan titik P-Q dengan batas arus medan. Jika data arus medan dan model mesin tersedia, evaluasi dilakukan melalui model sinkron yang tervalidasi dan data uji. Jangan menyimpulkan batas rotor hanya dari rating MVA, sebab rating itu tidak menentukan batas pemanasan medan secara tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada titik P = 80 MW dan Q = 60 MVAr, nilai S = √(80<sup>2</sup> + 60<sup>2</sup>) = 100 MVA. Titik tersebut memenuhi batas stator 100 MVA. Namun, status terhadap batas rotor belum dapat dipastikan tanpa kurva pabrikan atau data medan untuk kondisi operasi tersebut.</p>
<p><strong>Latihan:</strong> Sebuah titik P-Q memenuhi rating stator 100 MVA, tetapi berada di luar batas arus medan pada kurva unit. Jelaskan keputusan operasi yang tepat dan data yang perlu diperiksa sebelum mengubah setelan eksitasi.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini menjelaskan interpretasi batas rotor, bukan desain sistem eksitasi atau perhitungan rinci model medan. Batas khusus setiap steam turbine generator, hydro generator, atau diesel generator harus mengacu pada dokumen unit.</p>
<h4>Keterkaitan</h4>
<p>Batas rotor berkaitan dengan batas eksitasi minimum dan stabilitas keadaan mantap. Pemeriksaan koordinasi juga perlu mempertimbangkan pengendali eksitasi dan relai proteksi generator.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kemampuan memasok Q hanya dibatasi arus stator atau menaikkan eksitasi tanpa memeriksa temperatur rotor dan batas pabrikan dapat menyebabkan operasi di luar kapabilitas.</p>
</details>

<details><summary><h3>D. Batas Eksitasi Minimum, Stabilitas Mantap, dan Pemanasan Ujung Inti</h3></summary><p><strong>Catatan:</strong> Sisi penyerapan Q pada diagram P-Q dibatasi oleh kondisi eksitasi, stabilitas, dan pemanasan lokal pada ujung inti stator.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan batas underexcitation limiter (UEL), batas stabilitas keadaan mantap, batas minimum excitation limiter (MEL), dan batas pemanasan ujung inti stator.</p>
<h4>Poin bahasan</h4>
<p>Ketika generator menyerap Q, eksitasi dapat berkurang. Daerah ini dapat dibatasi oleh stabilitas keadaan mantap dan batas minimum eksitasi yang ditetapkan sistem pengendali. UEL membatasi operasi agar tidak memasuki daerah underexcitation yang tidak diizinkan; MEL adalah fungsi pembatas eksitasi minimum pada implementasi tertentu, sehingga nama dan karakteristiknya harus diperiksa pada dokumentasi pengendali. Pemanasan ujung inti stator juga dapat membatasi operasi pada sisi penyerapan Q, terutama pada mesin turbogenerator. Batas-batas tersebut tidak selalu berimpit dan tidak dapat dipertukarkan. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>UEL adalah underexcitation limiter; MEL adalah minimum excitation limiter; batas stabilitas keadaan mantap adalah batas operasi terkait kemampuan mempertahankan sinkronisme dalam keadaan tunak; dan pemanasan ujung inti adalah pemanasan lokal pada wilayah ujung stator akibat kondisi fluks serta operasi mesin. Istilah dan setelan harus mengikuti dokumentasi pabrikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Plot titik P-Q pada kurva unit, lalu periksa secara terpisah batas stator, rotor, stabilitas, UEL atau MEL, dan pemanasan ujung inti. Gunakan kurva untuk tegangan, tekanan gas, temperatur, serta konfigurasi pendinginan yang sesuai. UEL dan MEL harus diuji serta dikoordinasikan menurut prosedur pabrikan; jangan mengganti batas termal dengan setelan limiter tanpa dasar teknis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Unit berating 100 MVA beroperasi pada P = 80 MW dan Q = −30 MVAr. Nilai S = √(80<sup>2</sup> + 30<sup>2</sup>) = √7.300 ≈ 85,44 MVA, sehingga titik memenuhi rating MVA stator 100 MVA. Nilai itu tidak membuktikan titik aman terhadap batas UEL, stabilitas, atau pemanasan ujung inti; ketiganya tetap perlu diperiksa pada kurva unit.</p>
<p><strong>Latihan:</strong> Sebuah unit diesel generator beroperasi pada P = 50 MW dan Q = −40 MVAr dengan rating 70 MVA. Hitung S, lalu sebutkan batas sisi penyerapan Q yang perlu diperiksa selain batas stator.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada interpretasi kurva dan fungsi pembatas. Analisis stabilitas transien, desain inti, serta penyetelan rinci UEL atau MEL memerlukan studi khusus dan data pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Kurva batas sisi penyerapan Q menjadi acuan koordinasi dengan sistem eksitasi dan proteksi. Setelan relai tidak boleh digunakan untuk memperluas daerah operasi melampaui kapabilitas termal atau stabilitas yang telah disahkan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap UEL sama dengan batas pemanasan ujung inti, menyamakan MEL dengan batas stabilitas, atau menyimpulkan keamanan hanya dari nilai MVA adalah kekeliruan. Setiap batas memiliki dasar fisik dan fungsi berbeda.</p>
</details>

<details><summary><h3>E. Pengaruh Tekanan Hidrogen, Pendinginan, dan Penerapan Kurva</h3></summary><p><strong>Catatan:</strong> Tekanan hidrogen dapat memengaruhi kemampuan pembuangan panas generator berpendingin H<sub>2</sub>, tetapi perluasan kapabilitas harus mengikuti kurva dan batas pabrikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keterkaitan tekanan gas hidrogen dengan pendinginan dan cara menerapkan kurva kapabilitas pada kondisi operasi aktual serta proteksi unit.</p>
<h4>Poin bahasan</h4>
<p>Pada generator berpendingin hidrogen, tekanan gas merupakan salah satu parameter kondisi pendinginan yang dapat memengaruhi perpindahan panas dan kapabilitas termal. Kenaikan tekanan tidak berarti seluruh batas P-Q dapat dinaikkan secara bebas: pengaruhnya bergantung pada rancangan mesin, temperatur gas, sistem pendingin, seal, dan batas pabrikan. Mesin dengan pendinginan air stator atau kombinasi H<sub>2</sub>/H<sub>2</sub>O memiliki kondisi termal yang perlu dinilai sesuai konfigurasi masing-masing. Catat tekanan dan kondisi pendinginan saat membandingkan operasi dengan kurva. [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>H<sub>2</sub> adalah hidrogen sebagai media pendingin; H<sub>2</sub>O adalah air yang digunakan sebagai media pendingin pada konfigurasi tertentu. Tekanan gas aktual harus dibandingkan dengan tekanan acuan kurva. Rating terkoreksi, bila diberikan pabrikan, hanya berlaku dalam kondisi dan rentang yang dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kurva yang cocok dengan jenis mesin, tegangan, tekanan H<sub>2</sub>, temperatur, dan konfigurasi pendinginan. Verifikasi titik P-Q terhadap batas stator, rotor, eksitasi minimum atau stabilitas, dan pemanasan ujung inti. Cocokkan indikasi pengendali dan proteksi dengan dokumentasi unit serta prosedur operasi. Relai proteksi generator seperti proteksi diferensial 87G mendeteksi gangguan sesuai fungsi dan koordinasinya; relai tersebut bukan pengganti pembatas kapabilitas kontinu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kurva pabrikan sebuah unit menyatakan rating 100 MVA pada kondisi pendinginan H<sub>2</sub> acuan. Saat P = 80 MW dan Q = 60 MVAr, S = 100 MVA. Jika tekanan H<sub>2</sub> aktual berbeda dari kondisi acuan, titik tersebut tidak dapat dinyatakan memiliki margin tambahan tanpa kurva atau instruksi pabrikan untuk tekanan aktual.</p>
<p><strong>Latihan:</strong> Sebuah steam turbine generator memiliki kurva terpisah untuk dua kondisi tekanan H<sub>2</sub>. Susun daftar parameter operasi yang harus dicocokkan sebelum operator memilih kurva yang berlaku, dan jelaskan mengapa rating tidak boleh dinaikkan hanya dari pembacaan tekanan.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan mencakup generator turbin uap, hidro, dan diesel, rating MW/MVA, pendinginan H<sub>2</sub>/H<sub>2</sub>O, dan hubungan dengan proteksi generator. PLTG tidak dibahas. Bab ini tidak menetapkan tekanan gas, rating terkoreksi, atau setelan relai untuk unit tertentu.</p>
<h4>Keterkaitan</h4>
<p>Penerapan kurva membutuhkan data pabrikan, pemantauan kondisi pendinginan, pengendalian eksitasi, dan koordinasi proteksi. Prosedur uji mesin sinkron membantu memvalidasi parameter yang digunakan dalam evaluasi kapabilitas.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tekanan H<sub>2</sub> lebih tinggi selalu mengizinkan kenaikan MW atau MVAr, memakai kurva dengan kondisi pendinginan yang tidak sesuai, atau mengandalkan relai 87G untuk mencegah kelebihan beban kontinu adalah kesalahan. Perluasan batas hanya boleh diterapkan jika dinyatakan dan didukung data pabrikan.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Sistem Pendinginan Udara Terbuka dan Tertutup (OAC dan TEWAC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip, batas penerapan, pemeriksaan, dan pemantauan pendinginan udara pada generator sinkron. Angka batas daya ekonomis merupakan pedoman awal, bukan pengganti data desain dan instruksi pabrikan.</p>

<details>
<summary><h3>A. Prinsip Pendinginan Udara Terbuka dan Batas Daya Ekonomis</h3></summary>
<p><strong>Catatan:</strong> Bedakan jalur udara pendingin terbuka dari sirkuit udara yang disirkulasikan kembali, serta nilai batas penerapannya berdasarkan kondisi unit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan perpindahan panas oleh udara dan alasan sistem udara terbuka atau tertutup dipilih untuk generator sinkron.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Udara mengangkut panas dari bagian aktif menuju lingkungan atau penukar kalor. Kinerja dipengaruhi debit, kenaikan suhu, kebersihan saluran, dan rancangan ventilasi. [S1]</li>
<li>OAC (open-air cooling) mengambil udara dari lingkungan, melewatkannya melalui generator, lalu membuangnya kembali. Kondisi udara sekitar berpengaruh langsung pada pendinginan dan kebersihan internal. [S2]</li>
<li>Pendinginan udara lazim dipertimbangkan untuk unit yang lebih kecil; kisaran di bawah 100–150 MVA dapat menjadi pedoman awal keekonomian, tetapi batas sebenarnya bergantung pada rancangan, lokasi, biaya, serta persyaratan operasi. [S3]</li>
<li>Generator turbin uap, hidro, dan diesel memiliki profil operasi serta rancangan ventilasi yang berbeda. Penilaian kapasitas harus menggunakan rating MW dan MVA serta faktor daya yang ditentukan pabrikan. [S1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><var>Q</var> adalah laju panas yang dipindahkan, dalam watt; <var>ṁ</var> adalah laju aliran massa udara, dalam kilogram per sekon; <var>c<sub>p</sub></var> adalah kalor jenis udara, dalam joule per kilogram-kelvin; dan Δ<var>T</var> adalah kenaikan suhu udara, dalam kelvin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan panas yang dibawa aliran udara: <var>Q</var> = <var>ṁ</var> <var>c<sub>p</sub></var> Δ<var>T</var>. Untuk penilaian awal, catat suhu udara masuk dan keluar, debit, beban generator, serta kondisi saluran; bandingkan hasilnya dengan batas pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika debit massa udara 2 kg/s, kalor jenisnya 1.005 J/(kg·K), dan kenaikan suhu 20 K, panas yang terbawa adalah 2 × 1.005 × 20 = 40.200 W atau 40,2 kW.</p>
<p><strong>Latihan:</strong> Hitung panas yang terbawa jika debit massa 1,5 kg/s, kalor jenis 1.005 J/(kg·K), dan kenaikan suhu 18 K.</p>
<h4>Batas Cakupan</h4>
<p>Uraian dibatasi pada pendinginan udara generator sinkron. Pembahasan PLTG tidak termasuk cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Konsep ini menjadi dasar pemilihan antara OAC dan TEWAC, yang dibahas pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kisaran 100–150 MVA sebagai batas mutlak. Keputusan harus mempertimbangkan rancangan unit, suhu lingkungan, kebutuhan pemeliharaan, dan biaya siklus hidup.</p>
</details>

<details>
<summary><h3>B. Sirkuit Udara Tertutup dan Penukar Kalor TEWAC</h3></summary>
<p><strong>Catatan:</strong> Uraikan lintasan udara resirkulasi dan pemindahan panas melalui penukar kalor air-udara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan susunan dan prinsip kerja TEWAC serta pemeriksaan dasar kinerja penukar kalornya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TEWAC (totally enclosed water-air cooled) menggunakan udara yang disirkulasikan di dalam generator dan penukar kalor yang memindahkan panas dari udara ke air. [S3]</li>
<li>Udara pendingin dan air tidak bercampur dalam operasi normal; kebocoran penukar kalor perlu dideteksi karena dapat membawa air ke bagian listrik. [S2]</li>
<li>Pengukuran suhu masuk-keluar udara dan air, tekanan, aliran air, serta perbedaan suhu membantu menilai kinerja penukar kalor. Nilai penerimaan mengacu pada data pabrikan. [S5]</li>
<li>Jika perpindahan panas menurun, penyebab yang perlu diperiksa mencakup aliran air rendah, permukaan penukar kalor kotor, sumbatan, atau kondisi udara yang tidak sesuai. [S3]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><var>Q</var> adalah laju perpindahan panas; <var>ṁ<sub>w</sub></var> adalah laju aliran massa air; <var>c<sub>p,w</sub></var> adalah kalor jenis air; dan Δ<var>T<sub>w</sub></var> adalah kenaikan suhu air di penukar kalor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan panas yang diserap air: <var>Q</var> = <var>ṁ<sub>w</sub></var> <var>c<sub>p,w</sub></var> Δ<var>T<sub>w</sub></var>. Periksa arah aliran, suhu masuk-keluar, tekanan, indikasi kebocoran, dan kondisi permukaan penukar kalor sesuai prosedur pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Air mengalir 1,2 kg/s dengan kalor jenis 4.180 J/(kg·K) dan naik suhu 5 K. Panas yang diserap adalah 1,2 × 4.180 × 5 = 25.080 W atau 25,08 kW.</p>
<p><strong>Latihan:</strong> Tentukan panas yang diserap air pada aliran 0,8 kg/s, kalor jenis 4.180 J/(kg·K), dan kenaikan suhu 6 K.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas sirkuit udara dan penukar kalor air-udara. Sistem pendinginan hidrogen dan air langsung pada belitan dibahas hanya sebagai batas perbandingan, bukan sebagai rancangan terperinci.</p>
<h4>Keterkaitan</h4>
<p>Keandalan sirkuit TEWAC bergantung pada saluran udara yang bersih dan pemantauan suhu yang dibahas pada subbab C dan E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sirkuit tertutup berarti udara tidak memerlukan pemeriksaan. Kebocoran, kontaminasi, atau gangguan aliran tetap dapat mengurangi kapasitas pendinginan.</p>
</details>

<details>
<summary><h3>C. Filter Debu dan Pengendalian Kontaminasi Udara</h3></summary>
<p><strong>Catatan:</strong> Bahas dampak debu pada OAC dan peran filter serta inspeksi rutin pada sistem yang menggunakan udara lingkungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi sumber kontaminasi udara dan menentukan pemeriksaan filter yang relevan bagi pendinginan generator.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada OAC, udara sekitar dapat membawa debu dan partikel yang mengendap pada saluran, kisi, dan permukaan pendingin. Endapan dapat menghambat aliran atau menurunkan perpindahan panas. [S1]</li>
<li>Filter dipilih sesuai lingkungan dan rancangan aliran. Penambahan filter yang tidak sesuai dapat meningkatkan hambatan aliran; evaluasi harus mengikuti batas tekanan dan debit pabrikan. [S2]</li>
<li>Inspeksi mencakup kondisi media filter, penurunan tekanan bila tersedia, kebocoran di sekitar dudukan, serta kebersihan jalur masuk dan keluar. [S3]</li>
<li>Debu konduktif atau lembap dapat meningkatkan risiko kontaminasi isolasi. Pemeriksaan dan pembersihan dilakukan dengan metode yang disetujui pabrikan. [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Δ<var>p</var> adalah penurunan tekanan melintasi filter; <var>η</var> adalah efisiensi penangkapan partikel; dan <var>ṁ</var> adalah laju aliran massa udara. Nilai dan batas penerimaan ditetapkan menurut spesifikasi filter dan generator.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat Δ<var>p</var> filter pada kondisi operasi yang sebanding, lalu bandingkan dengan batas pabrikan. Jika tersedia data partikel, efisiensi penangkapan dapat dinyatakan sebagai <var>η</var> = (konsentrasi masuk dikurangi konsentrasi keluar) dibagi konsentrasi masuk, kemudian dikalikan 100 persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika konsentrasi partikel masuk 80 mg/m³ dan keluar 20 mg/m³, efisiensinya adalah (80 − 20) ÷ 80 × 100 persen = 75 persen.</p>
<p><strong>Latihan:</strong> Hitung efisiensi filter jika konsentrasi masuk 60 mg/m³ dan konsentrasi keluar 15 mg/m³.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kontaminasi udara dan filter. Spesifikasi kelas filter harus mengikuti desain, lingkungan lokasi, dan petunjuk pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Filter yang tersumbat dapat mengurangi debit udara dan berkontribusi pada kenaikan suhu serta perubahan rugi ventilasi.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti filter hanya berdasarkan kalender tanpa melihat kondisi, atau memasang media yang menambah hambatan aliran di luar batas rancangan.</p>
</details>

<details>
<summary><h3>D. Rugi-Rugi Windage dan Dampaknya pada Kinerja</h3></summary>
<p><strong>Catatan:</strong> Jelaskan rugi aerodinamis akibat rotor dan udara, serta kaitannya dengan aliran pendingin dan daya keluaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pengertian rugi windage dan menghubungkannya dengan ventilasi, efisiensi, serta pemanasan generator.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rugi windage timbul dari gesekan aerodinamis antara bagian berputar dan fluida di sekitarnya. Besarnya dipengaruhi kecepatan, geometri, dan kondisi fluida. [S1]</li>
<li>Aliran udara juga dibutuhkan untuk memindahkan panas. Perubahan jalur atau debit udara dapat mengubah rugi ventilasi dan kondisi termal; penilaian harus mengikuti rancangan unit. [S2]</li>
<li>Rugi internal, termasuk rugi mekanis dan ventilasi, memengaruhi efisiensi karena daya masukan tidak seluruhnya menjadi daya listrik keluaran. [S3]</li>
<li>Perbandingan rugi atau suhu pada kondisi berbeda harus menggunakan data operasi yang sebanding, termasuk beban, kecepatan, suhu udara, dan kondisi sistem pendingin. [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><var>P<sub>w</sub></var> adalah rugi windage dalam watt; <var>P<sub>in</sub></var> adalah daya masukan; dan <var>P<sub>out</sub></var> adalah daya keluaran. Rugi total mencakup lebih dari windage saja.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi dapat dinyatakan sebagai η = <var>P<sub>out</sub></var> ÷ <var>P<sub>in</sub></var> × 100 persen. Selisih daya masukan dan keluaran mencakup keseluruhan rugi, sehingga rugi windage tidak dapat ditentukan dari selisih tersebut tanpa pemisahan atau pengukuran yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika daya masukan 10,0 MW dan daya keluaran 9,6 MW, efisiensi adalah 9,6 ÷ 10,0 × 100 persen = 96 persen. Selisih 0,4 MW merupakan rugi total, bukan rugi windage saja.</p>
<p><strong>Latihan:</strong> Jika daya masukan 8,0 MW dan daya keluaran 7,68 MW, hitung efisiensi dan rugi total.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak memberikan metode pembongkaran atau modifikasi rotor untuk mengubah rugi windage. Perubahan desain harus dilakukan oleh pihak berwenang sesuai persetujuan pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Rugi yang menjadi panas harus dibuang oleh sistem pendingin. Kondisi termal belitan dipantau melalui sensor RTD stator.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut seluruh selisih daya masukan-keluaran sebagai rugi windage, padahal terdapat rugi tembaga, inti, mekanis, dan rugi lain.</p>
</details>

<details>
<summary><h3>E. Pemantauan Suhu RTD Stator dan Tindak Lanjut Operasi</h3></summary>
<p><strong>Catatan:</strong> Bahas penggunaan RTD untuk pemantauan suhu, penentuan alarm, dan korelasi dengan kondisi pendinginan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi kecukupan pendinginan udara generator melalui korelasi kenaikan suhu RTD stator terhadap suhu udara masuk/keluar OAC/TEWAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>RTD (resistance temperature detector) mengukur suhu melalui perubahan resistansi elemen sensor. Posisi, jumlah, pengawatan, dan rentang pengukuran ditentukan oleh desain generator. [S1]</li>
<li>Pembacaan perlu dibandingkan antar sensor dan terhadap tren historis pada beban, faktor daya, suhu udara masuk, serta kondisi pendinginan yang sebanding. [S3]</li>
<li>Alarm dan batas trip mengikuti data pabrikan serta koordinasi proteksi unit. Nilai batas tidak boleh disalin dari generator lain tanpa verifikasi. [S4]</li>
<li>Gangguan sensor, pengawatan, atau sistem akuisisi dapat menghasilkan pembacaan yang tidak mewakili suhu belitan. Prosedur pengujian dan interpretasi mengikuti pedoman mesin sinkron. [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><var>T<sub>RTD</sub></var> adalah suhu yang ditunjukkan RTD; <var>R</var> adalah resistansi sensor; dan indeks sensor menunjukkan lokasi pengukuran. Ambang alarm dan trip ditetapkan berdasarkan desain serta standar operasi unit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan hubungan kalibrasi RTD yang ditentukan pabrikan untuk mengonversi resistansi menjadi suhu. Catat nilai, waktu, beban MW, rating MVA, faktor daya, dan kondisi pendinginan. Verifikasi sensor dengan prosedur pengujian yang disetujui; jangan mengubah ambang proteksi tanpa kajian dan otorisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tiga RTD stator menunjukkan 82 °C, 84 °C, dan 83 °C, rata-ratanya adalah (82 + 84 + 83) ÷ 3 = 83 °C. Rata-rata ini tidak menggantikan pemeriksaan batas tiap sensor atau penilaian tren.</p>
<p><strong>Latihan:</strong> Tiga sensor menunjukkan 79 °C, 85 °C, dan 82 °C. Hitung rata-ratanya dan sebutkan satu informasi operasi yang perlu dicatat untuk menafsirkan hasil.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini dibatasi pada evaluasi kecukupan pendinginan udara (korelasi kenaikan suhu RTD terhadap udara masuk dan keluar pada sistem OAC/TEWAC). Diagnostik prediktif kalibrasi Pt100, penyimpangan antar-fasa sebagai indikasi gangguan isolasi/alur, dan pemantauan suhu bantalan dibahas di Bab 18B; penyetelan relai dan koordinasi proteksi berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Tren RTD membantu mengevaluasi kecukupan OAC atau TEWAC, kondisi filter, dan respons generator terhadap perubahan beban.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan satu nilai rata-rata saja, mengabaikan perbedaan antar sensor, atau menganggap angka RTD sebagai suhu pasti seluruh belitan.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Sistem Pendinginan Gas Hidrogen (H2 Cooling) pada Turbogenerator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip dan praktik umum pendinginan hidrogen pada turbogenerator. Tekanan, batas kemurnian, susunan peralatan, serta prosedur operasi harus mengikuti manual OEM, analisis risiko, dan prosedur keselamatan fasilitas.</p>

<details>
<summary><h3>A. Sifat Termofisika Hidrogen dan Dasar Pendinginan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada sifat hidrogen yang memengaruhi perpindahan panas dan desain pendinginan generator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan alasan hidrogen digunakan sebagai media pendingin turbogenerator serta batas penerapan angka sifat termofisikanya.</p>
<h4>Poin bahasan</h4>
<p>Bandingkan massa jenis hidrogen dengan udara pada kondisi tekanan dan temperatur yang sama: massa jenis hidrogen kira-kira 1/14 massa jenis udara. Konduktivitas termal hidrogen kira-kira tujuh kali konduktivitas termal udara. Sifat ini membantu perpindahan panas dan mengurangi hambatan aerodinamis pada rotor. Nilai aktual bergantung pada kondisi gas dan komposisinya. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>ρ adalah massa jenis dalam kilogram per meter kubik; k adalah konduktivitas termal dalam watt per meter kelvin; T adalah temperatur dalam kelvin; p adalah tekanan. Perbandingan sifat berlaku jika kondisi pembanding dinyatakan setara.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio massa jenis dapat ditulis ρH2/ρudara kira-kira 1/14. Rasio konduktivitas termal dapat ditulis kH2/kudara kira-kira 7. Gunakan data properti gas pada tekanan dan temperatur desain untuk perhitungan rekayasa; jangan memperlakukan rasio pendekatan ini sebagai nilai tetap untuk semua kondisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika massa jenis udara pada kondisi pembanding adalah 1,20 kg/m³, pendekatan massa jenis hidrogen adalah 1,20 ÷ 14 = 0,0857 kg/m³. Jika konduktivitas termal udara adalah 0,026 W/(m·K), perkiraan konduktivitas hidrogen adalah 7 × 0,026 = 0,182 W/(m·K). Latihan: hitung perkiraan massa jenis hidrogen jika massa jenis udara pembanding 1,18 kg/m³.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada turbogenerator berpendingin hidrogen. Tidak membahas desain rinci saluran internal, pemilihan material, atau perhitungan termal OEM.</p>
<h4>Keterkaitan</h4>
<p>Sifat gas menjadi dasar pemahaman tekanan operasi, sirkulasi gas, gas dryer, dan pemantauan kemurnian pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rasio 1/14 dan tujuh kali sebagai angka presisi untuk semua temperatur dan tekanan, atau menyimpulkan bahwa konduktivitas tinggi menghilangkan kebutuhan pemantauan temperatur.</p>
</details>

<details>
<summary><h3>B. Tekanan Operasi dan Sirkulasi Hidrogen</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada tekanan gas, kepadatan pendingin, dan pemantauan sistem tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami fungsi tekanan operasi terhadap kinerja pendinginan dan mengenali perbedaan tekanan ukur dengan tekanan absolut.</p>
<h4>Poin bahasan</h4>
<p>Tekanan operasi yang dibahas sebagai rentang tipikal adalah 3–5 bar g, dengan setelan aktual mengikuti rancangan dan manual OEM. Kenaikan tekanan hidrogen dapat meningkatkan massa gas di dalam volume tertentu, tetapi batas mekanis, seal, dan pendingin tetap harus dipatuhi. Pemantauan tekanan perlu dibaca bersama temperatur dan kondisi sirkulasi. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>bar g adalah tekanan ukur relatif terhadap atmosfer; bar a adalah tekanan absolut. Hubungan pendekatan pada atmosfer standar adalah tekanan absolut sama dengan tekanan ukur ditambah sekitar 1,013 bar. Δp menyatakan beda tekanan antara dua titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan p absolut = p ukur + p atmosfer untuk perhitungan gas. Operator membandingkan tekanan aktual dengan rentang alarm dan trip yang disetujui OEM, memeriksa tren serta indikasi kebocoran, dan tidak mengubah setelan proteksi tanpa otorisasi teknis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 4,0 bar g dan tekanan atmosfer 1,013 bar, tekanan absolut adalah 4,0 + 1,013 = 5,013 bar a. Latihan: tentukan tekanan absolut ketika pembacaan tekanan ukur 3,5 bar g dengan tekanan atmosfer 1,013 bar.</p>
<h4>Batas Cakupan</h4>
<p>Rentang 3–5 bar g adalah rentang acuan umum untuk bab ini, bukan nilai setelan universal. Batas tekanan setiap unit harus diambil dari dokumen OEM dan prosedur fasilitas.</p>
<h4>Keterkaitan</h4>
<p>Tekanan gas berinteraksi dengan kinerja seal oil, pembacaan purity meter, kebocoran, dan kemampuan pendinginan.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan bar g dengan bar a, mengabaikan temperatur saat membandingkan data, atau mengubah tekanan operasi tanpa menilai batas desain generator.</p>
</details>

<details>
<summary><h3>C. Sistem Seal Oil dan Pencegahan Kebocoran</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada fungsi seal oil sebagai penghalang kebocoran hidrogen di area poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prinsip seal oil, variabel pemantauan, dan respons aman terhadap indikasi gangguan seal.</p>
<h4>Poin bahasan</h4>
<p>Seal oil membentuk penghalang pada area keluar-masuk poros agar hidrogen tidak bocor ke atmosfer dan udara tidak masuk ke casing. Sistem tipikal mencakup pompa, pengatur beda tekanan, pendingin, penyaringan, serta pemantauan aliran dan tekanan. Nilai setelan beda tekanan dan batas kebocoran harus mengikuti OEM. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>Seal oil adalah minyak pelapis pada seal poros. Δp seal adalah beda tekanan antara minyak seal dan gas casing sesuai konfigurasi unit. Laju alir adalah volume atau massa fluida yang lewat per satuan waktu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pantau tekanan minyak seal, tekanan gas casing, aliran, temperatur, kondisi pompa cadangan, dan alarm. Jika terjadi penyimpangan, ikuti prosedur operasi unit, batasi akses sesuai penilaian bahaya, dan lakukan isolasi atau penghentian hanya melalui kewenangan serta urutan OEM. Jangan mengandalkan bau atau pengamatan visual sebagai satu-satunya deteksi hidrogen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika instrumen menunjukkan tekanan minyak seal 4,6 bar g dan tekanan gas casing 4,0 bar g, beda tekanan terukur adalah 4,6 − 4,0 = 0,6 bar. Kelayakan angka tersebut harus dibandingkan dengan batas OEM. Latihan: hitung beda tekanan jika kedua pembacaan masing-masing 4,8 bar g dan 4,1 bar g.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup rancangan detail seal, pemilihan minyak, atau setelan regulator khusus suatu model generator.</p>
<h4>Keterkaitan</h4>
<p>Keandalan seal oil mendukung kestabilan kemurnian hidrogen serta mengurangi masuknya udara yang dapat membentuk campuran berbahaya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seal oil hanya berfungsi sebagai pelumas, mengabaikan pompa cadangan, atau menilai kondisi seal tanpa memeriksa beda tekanan dan tren aliran.</p>
</details>

<details>
<summary><h3>D. Gas Dryer dan Pengendalian Kelembapan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pengeringan hidrogen dan pemantauan kelembapan dalam sistem pendinginan tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami fungsi gas dryer dan alasan kelembapan gas perlu dikendalikan.</p>
<h4>Poin bahasan</h4>
<p>Gas dryer mengurangi kandungan uap air dalam gas sirkulasi. Kelembapan berlebih dapat meningkatkan risiko kondensasi pada bagian yang lebih dingin dan memperburuk kondisi isolasi atau korosi sesuai material serta kondisi unit. Pemantauan harus menggunakan instrumen dan batas yang ditetapkan OEM; pengering tidak menggantikan pemeriksaan kebocoran maupun pemeliharaan filter. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>Kelembapan adalah kandungan uap air dalam gas. Titik embun adalah temperatur saat uap air mulai mengembun pada tekanan tertentu. Gas dryer adalah perangkat untuk mengurangi kandungan uap air pada aliran gas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa indikasi titik embun atau parameter kelembapan yang ditentukan, status aliran melalui dryer, kondisi media pengering, dan alarm. Penggantian atau regenerasi media dilakukan sesuai instruksi OEM dan prosedur keselamatan fasilitas. Catat hasil sebelum dan sesudah pemeliharaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pembacaan titik embun turun dari −20 °C menjadi −35 °C pada kondisi pengukuran yang sebanding, perubahan sebesar −35 − (−20) = −15 °C menunjukkan titik embun turun 15 °C. Latihan: hitung perubahan titik embun dari −18 °C menjadi −30 °C.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan titik embun target atau interval penggantian media yang berlaku untuk semua generator.</p>
<h4>Keterkaitan</h4>
<p>Gas dryer melengkapi pengendalian mutu gas bersama purity meter, seal oil, dan pemantauan kondisi casing.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dryer dapat mengatasi kebocoran udara, menafsirkan titik embun tanpa memperhatikan tekanan pengukuran, atau melewati batas pemeliharaan media pengering.</p>
</details>

<details>
<summary><h3>E. Purity Meter dan Kemurnian Hidrogen</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pembacaan purity meter, batas acuan kemurnian, dan tindak lanjut ketika hasil menyimpang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan pembacaan purity meter untuk menilai komposisi gas dan mendukung keputusan operasi yang aman.</p>
<h4>Poin bahasan</h4>
<p>Purity meter mengukur kemurnian hidrogen atau parameter komposisi gas sesuai teknologi instrumen. Untuk bab ini, acuan batas kemurnian adalah ≥ 95%; nilai operasi dan batas alarm atau trip harus ditetapkan oleh OEM. Kemurnian yang menurun dapat mengindikasikan masuknya udara, kebocoran, pengisian gas yang tidak sesuai, atau masalah pengambilan sampel. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>Kemurnian adalah fraksi hidrogen dalam campuran gas, dinyatakan dalam persen volume atau satuan yang dinyatakan instrumen. Purity meter adalah alat ukur komposisi atau kemurnian gas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi kalibrasi, rentang ukur, titik pengambilan sampel, dan kondisi instrumen. Bandingkan hasil dengan batas OEM dan tren sebelumnya. Jika hasil di bawah batas yang disetujui, ikuti prosedur alarm dan evaluasi gas; jangan melakukan penambahan hidrogen atau purging tanpa otorisasi dan prosedur tertulis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembacaan 97,2% melampaui acuan 95% sebesar 97,2 − 95,0 = 2,2 poin persentase. Pembacaan 94,6% berada 95,0 − 94,6 = 0,4 poin persentase di bawah acuan. Latihan: berapa selisih pembacaan 96,4% terhadap acuan 95%?</p>
<h4>Batas Cakupan</h4>
<p>Nilai ≥ 95% merupakan acuan bab ini, bukan pengganti batas kemurnian atau logika alarm yang ditentukan OEM.</p>
<h4>Keterkaitan</h4>
<p>Hasil purity meter membantu menilai efektivitas seal oil dan purging, serta memberikan konteks bagi kinerja pendinginan.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan persen dengan poin persentase, mengabaikan kalibrasi atau lokasi sampel, dan menganggap satu hasil ukur cukup untuk mengesampingkan tren atau alarm.</p>
</details>

<details>
<summary><h3>F. Purging CO2 Aman dan Pengelolaan Risiko</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada prinsip pemisahan gas saat pengisian atau pengosongan generator, dengan penerapan hanya melalui prosedur resmi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tujuan penggunaan CO2 sebagai gas perantara dan prinsip keselamatan dalam purging generator berpendingin hidrogen.</p>
<h4>Poin bahasan</h4>
<p>CO2 digunakan sebagai gas perantara dalam prosedur purging yang dirancang untuk menghindari pertemuan langsung hidrogen dan udara. Prinsip urutan yang lazim adalah mengganti udara dengan CO2 sebelum memasukkan hidrogen; saat pengosongan, mengganti hidrogen dengan CO2 sebelum memasukkan udara. Urutan, titik ukur, batas komposisi, dan keputusan melanjutkan wajib mengikuti OEM serta prosedur fasilitas. CO2 dapat menyebabkan sesak napas dan tidak berbau; lakukan pemantauan atmosfer dan kendali akses. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>Purging adalah penggantian atau pengenceran gas dalam volume sistem menggunakan gas lain. O2 adalah oksigen; H2 adalah hidrogen; CO2 adalah karbon dioksida. Gas perantara adalah gas yang digunakan untuk memisahkan dua jenis gas yang berisiko membentuk campuran mudah terbakar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan hanya prosedur purging tertulis yang disetujui untuk unit tersebut. Sebelum pekerjaan, lakukan izin kerja, penilaian risiko, verifikasi instrumen, pemeriksaan ventilasi dan deteksi gas, kendali sumber penyalaan, serta penetapan zona aman. Ikuti titik injeksi dan pelepasan, laju alir, batas komposisi, serta kriteria berhenti yang ditentukan OEM. Pantau O2, H2, dan atmosfer area sesuai kebutuhan. Hentikan pekerjaan dan eskalasi jika hasil ukur menyimpang, alarm aktif, atau terjadi kehilangan kendali. Jangan mengandalkan urutan ini sebagai instruksi katup atau nilai setelan lapangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika analisis gas pada tahap verifikasi menunjukkan kemurnian H2 96% dan acuan bab adalah ≥ 95%, selisihnya adalah 1 poin persentase. Hasil itu tidak dengan sendirinya mengizinkan perubahan tahap purging; kriteria OEM tetap berlaku. Latihan: sampel menunjukkan kemurnian H2 94,8%; berapa poin persentase nilainya di bawah acuan 95%?</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini bukan instruksi lapangan langkah demi langkah. Tidak menetapkan laju alir, waktu purging, susunan katup, batas konsentrasi transisi, atau metode pembuangan CO2. Semua parameter tersebut harus berasal dari dokumen OEM dan prosedur keselamatan fasilitas.</p>
<h4>Keterkaitan</h4>
<p>Purging berkaitan langsung dengan seal oil, purity meter, tekanan casing, ventilasi, deteksi gas, serta kesiapan personel dan peralatan darurat.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti urutan purging tanpa persetujuan OEM, mengabaikan bahaya sesak napas akibat CO2, melewati verifikasi komposisi gas, atau meneruskan pekerjaan saat instrumen dan alarm tidak dapat dipercaya.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Sistem Pendinginan Air Deionisasi pada Belitan Stator (H2O Cooling)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pendinginan belitan stator dengan air deionisasi pada generator sinkron, termasuk konduktor berongga, sirkuit tertutup, mutu air, penukar kalor, dan deteksi kebocoran ke ruang hidrogen. Cakupan mesin dibatasi pada generator turbin uap, hidro, dan diesel; PLTG tidak dibahas.</p>

<details><summary><h3>A. Konduktor Batang Roebel Berongga dan Jalur Pendinginan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada aliran air di dalam konduktor berongga pada belitan stator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi hollow strands pada batang Roebel dan kaitannya dengan pelepasan panas dari belitan stator generator berdaya besar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batang Roebel tersusun dari strand yang ditransposisikan untuk membantu meratakan pembagian arus dan mengurangi efek arus sirkulasi.</li>
<li>Sebagian strand dibuat berongga agar air deionisasi mengalir melalui saluran internal dan mengambil panas dari tembaga.</li>
<li>Distribusi aliran dipengaruhi geometri saluran, panjang jalur, beda tekanan, temperatur masuk, dan kondisi permukaan internal.</li>
<li>Rute pendinginan dan sambungan batang harus mengikuti rancangan serta batas operasi pabrikan. [S1] [S2] [S3]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Hollow strand</strong> adalah strand konduktor dengan saluran internal untuk aliran air. <strong>ṁ</strong> menyatakan laju aliran massa, <strong>c<sub>p</sub></strong> kapasitas panas spesifik, dan <strong>ΔT</strong> kenaikan temperatur air melintasi bagian yang didinginkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan panas yang dibawa air: <strong>Q̇ = ṁ c<sub>p</sub> ΔT</strong>. Untuk pemeriksaan awal, ukur atau ambil dari instrumen laju aliran massa dan temperatur masuk-keluar, lalu hitung daya panas yang diserap. Nilai hasil perlu dibandingkan dengan data desain dan kondisi operasi, bukan dipakai sebagai satu-satunya kriteria penerimaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika ṁ = 2 kg/s, c<sub>p</sub> = 4,18 kJ/(kg·K), dan ΔT = 5 K, maka Q̇ = 2 × 4,18 × 5 = <strong>41,8 kW</strong>.</p>
<p><strong>Soal latihan:</strong> Hitung panas yang dibawa air bila ṁ = 1,5 kg/s, c<sub>p</sub> = 4,18 kJ/(kg·K), dan kenaikan temperatur 4 K.</p>
<h4>Batas Cakupan</h4>
<p>Uraian terbatas pada pendinginan internal belitan stator. Rincian manufaktur, batas mekanis strand, dan nilai aliran minimum spesifik unit mengikuti dokumen pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Geometri saluran dan aliran pada batang Roebel menentukan beban termal yang diteruskan ke sirkuit air serta penukar kalor pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seluruh strand selalu berongga, menyamakan aliran total dengan aliran setiap jalur, atau menetapkan batas temperatur tanpa merujuk data unit.</p>
</details>

<details><summary><h3>B. Sirkuit Air Deionisasi Tertutup dan Penukar Kalor</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada lintasan sirkulasi, pemindahan panas, dan pemantauan kondisi sistem tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan komponen utama sirkuit air stator tertutup dan fungsi penukar kalor dalam membuang panas dari belitan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sirkuit lazim mencakup pompa, pipa suplai dan balik, manifold, saluran batang, instrumentasi, filter, serta penukar kalor.</li>
<li>Air yang menerima panas dari stator melepas panas melalui penukar kalor ke media pendingin sekunder; kedua sisi tidak boleh dianggap bercampur.</li>
<li>Pemantauan tekanan, temperatur, aliran, beda tekanan, dan mutu air membantu mengenali perubahan kondisi sirkuit.</li>
<li>Susunan dan redundansi peralatan ditentukan oleh desain generator serta filosofi operasi pembangkit. [S1] [S2] [S3]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Sirkuit tertutup</strong> adalah lintasan resirkulasi yang dirancang untuk membatasi masuknya kontaminan dari lingkungan. <strong>ΔP</strong> adalah beda tekanan antartitik ukur, sedangkan <strong>Q̇</strong> adalah laju perpindahan panas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan neraca panas air, <strong>Q̇ = ṁ c<sub>p</sub> ΔT</strong>, untuk memperkirakan beban yang harus dilepas penukar kalor. Prosedur pemeriksaan mencakup pencatatan kondisi masuk-keluar, pemeriksaan aliran dan tekanan, serta verifikasi bahwa tren pembacaan sesuai kondisi operasi dan batas pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika aliran air 1 kg/s, kapasitas panas spesifik 4,18 kJ/(kg·K), dan air mendingin 6 K melintasi penukar kalor, panas yang dilepas adalah 1 × 4,18 × 6 = <strong>25,08 kW</strong>.</p>
<p><strong>Soal latihan:</strong> Hitung panas yang dilepas pada aliran 0,8 kg/s dengan penurunan temperatur 7 K dan c<sub>p</sub> = 4,18 kJ/(kg·K).</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan ukuran penukar kalor, tekanan desain, atau konfigurasi media sekunder. Nilai tersebut harus diambil dari dokumen desain dan instruksi pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Sirkuit tertutup mempertahankan mutu air, sementara filter dan resin pada subbab C membantu mengendalikan partikel serta ion terlarut.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan perubahan beda tekanan, menganggap penukar kalor selalu efektif tanpa pemeriksaan, atau mencampur data sisi primer dan sisi sekunder dalam neraca panas.</p>
</details>

<details><summary><h3>C. Konduktivitas, Filter, dan Resin Penukar Ion</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemantauan konduktivitas dan pengendalian kontaminan pada air pendingin stator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arti konduktivitas air deionisasi, sasaran mutu yang digunakan dalam bab ini, serta fungsi filter dan resin penukar ion.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konduktivitas menunjukkan kemampuan air menghantarkan listrik dan dipengaruhi ion terlarut; nilainya perlu dibaca bersama temperatur serta metode kompensasi alat.</li>
<li>Sasaran operasi dalam cakupan bab ini adalah ≤ 0,5–1,0 μS/cm, dengan batas penerimaan dan tindakan mengikuti spesifikasi unit.</li>
<li>Filter menahan partikel, sedangkan resin penukar ion mengurangi ion terlarut melalui proses pertukaran ion.</li>
<li>Tren konduktivitas, kondisi resin, beda tekanan filter, dan hasil pemeriksaan kimia membantu menentukan kebutuhan pemeliharaan. [S1] [S2] [S3]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>κ</strong> menyatakan konduktivitas, biasanya dalam μS/cm. <strong>Deionisasi</strong> adalah proses pengurangan ion terlarut. Filter dan resin menjalankan fungsi berbeda; satu tidak menggantikan fungsi yang lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan pembacaan κ dengan batas unit dan tren historis pada kondisi pengukuran yang sebanding. Jika nilai meningkat, verifikasi alat, temperatur kompensasi, titik sampling, potensi kontaminasi, kondisi resin, dan kebocoran sebelum menentukan tindakan. Jangan mengubah setelan atau mengganti media tanpa prosedur yang disetujui.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan batas operasional yang ditetapkan sebesar 0,8 μS/cm, pembacaan 0,6 μS/cm berada di bawah batas, sedangkan pembacaan 0,9 μS/cm melampauinya sebesar <strong>0,1 μS/cm</strong>.</p>
<p><strong>Soal latihan:</strong> Batas unit adalah 0,7 μS/cm dan hasil ukur 0,65 μS/cm. Nyatakan selisih pembacaan terhadap batas dan apakah hasil ukur berada di bawah batas.</p>
<h4>Batas Cakupan</h4>
<p>Rentang ≤ 0,5–1,0 μS/cm adalah sasaran cakupan bab, bukan pengganti nilai spesifikasi tiap generator. Kimia air terperinci dan jenis resin harus mengikuti pabrikan serta prosedur pembangkit.</p>
<h4>Keterkaitan</h4>
<p>Mutu air memengaruhi keandalan jalur hollow strands dan sirkuit tertutup. Perubahan konduktivitas dapat menjadi petunjuk untuk pemeriksaan lebih lanjut, termasuk kemungkinan masuknya kontaminan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap air dengan konduktivitas rendah bebas dari semua kontaminan, mengabaikan kompensasi temperatur, atau menggunakan filter untuk mengatasi ion terlarut tanpa resin yang sesuai.</p>
</details>

<details><summary><h3>D. Pemantauan Operasi dan Respons terhadap Penyimpangan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemantauan instrumen, evaluasi tren, dan tindakan awal yang mengikuti prosedur unit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membentuk pendekatan pemeriksaan yang konsisten untuk mendeteksi penyumbatan, penurunan aliran, kenaikan temperatur, dan perubahan mutu air.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Catat aliran, tekanan, temperatur suplai-balik, konduktivitas, alarm, dan status pompa dalam konteks beban generator.</li>
<li>Bandingkan perubahan antartitik ukur serta terhadap garis dasar unit; satu pembacaan tunggal tidak selalu menunjukkan penyebab.</li>
<li>Perubahan aliran atau beda tekanan dapat mengarahkan pemeriksaan pada pompa, katup, filter, manifold, atau saluran konduktor.</li>
<li>Tindakan operator harus mengikuti alarm, prosedur operasi, dan batas pabrikan; proteksi listrik tidak menggantikan pemeriksaan sistem pendingin. [S3] [S4] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Tren</strong> adalah perubahan besaran terukur sepanjang waktu. <strong>Garis dasar</strong> adalah nilai pembanding yang dikumpulkan pada kondisi operasi yang diketahui. <strong>ΔP</strong> dapat dipakai sebagai indikator perubahan tahanan aliran pada komponen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kenaikan temperatur air dengan <strong>ΔT = T<sub>balik</sub> − T<sub>suplai</sub></strong>. Susun catatan berisi waktu, beban, nilai ukur, status alarm, dan tindakan. Jika ada penyimpangan, validasi instrumen dan bandingkan dengan batas alarm serta prosedur unit sebelum tindakan korektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika temperatur suplai 35 °C dan temperatur balik 40 °C, kenaikan temperatur adalah 40 − 35 = <strong>5 °C</strong>.</p>
<p><strong>Soal latihan:</strong> Pada pencatatan berikutnya, temperatur suplai 34 °C dan temperatur balik 41 °C. Hitung kenaikan temperatur dan selisihnya terhadap contoh sebelumnya.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan setelan alarm, urutan trip, atau kriteria pembebanan. Keputusan operasi wajib memakai logika proteksi dan prosedur yang disahkan untuk unit terkait.</p>
<h4>Keterkaitan</h4>
<p>Pemantauan rutin menyediakan konteks bagi evaluasi kebocoran H₂O ke ruang H₂, yang dibahas pada subbab E, dan membantu membedakan anomali pendinginan dari gangguan proteksi generator.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah pembebanan berdasarkan satu indikator tanpa prosedur, menyimpulkan penyebab sebelum memeriksa instrumen, atau mengabaikan hubungan antara beban generator dan perubahan temperatur.</p>
</details>

<details><summary><h3>E. Deteksi Kebocoran H₂O ke dalam Ruang H₂</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pengenalan indikasi kebocoran air stator ke ruang hidrogen dan koordinasi respons sesuai prosedur unit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan indikator yang dapat membantu mendeteksi kebocoran H₂O ke ruang H₂ serta pentingnya konfirmasi dan eskalasi yang aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Indikasi yang dapat dipantau mencakup perubahan inventori atau tekanan H₂, alarm deteksi kelembapan atau air sesuai desain, perubahan parameter sirkuit air, dan temuan pada pemeriksaan unit.</li>
<li>Satu indikator tidak selalu membuktikan kebocoran; evaluasi perlu menggabungkan instrumen terkait, tren, kondisi operasi, dan pemeriksaan yang diizinkan.</li>
<li>Kebocoran air ke ruang H₂ berpotensi menimbulkan risiko bagi isolasi dan integritas generator; respons harus mengikuti prosedur darurat dan petunjuk pabrikan.</li>
<li>Catat waktu alarm, beban, kondisi H₂ dan H₂O, serta tindakan operator; koordinasikan respons dengan personel operasi dan proteksi. [S3] [S4] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>H₂O</strong> adalah air pendingin stator dan <strong>H₂</strong> adalah hidrogen yang digunakan sebagai media pendingin pada generator tertentu. <strong>Indikasi kebocoran</strong> adalah perubahan terukur yang memerlukan verifikasi, bukan diagnosis final.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan parameter dengan garis dasar dan batas alarm yang disahkan untuk unit. Urutan umum ialah mengenali alarm, memeriksa silang indikator yang tersedia, mencatat keadaan operasi, lalu menjalankan prosedur respons dan eskalasi. Jangan membuka ruang generator atau melakukan isolasi peralatan di luar kewenangan dan prosedur keselamatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila batas alarm kenaikan inventori air ditetapkan unit sebesar 0,20 L/jam dan tren terukur 0,25 L/jam, kelebihannya adalah 0,25 − 0,20 = <strong>0,05 L/jam</strong>. Angka batas ini hanya contoh hitung, bukan setelan universal.</p>
<p><strong>Soal latihan:</strong> Batas alarm contoh adalah 0,30 L/jam dan tren terukur 0,24 L/jam. Hitung selisih terhadap batas dan jelaskan apakah nilai tersebut melampaui batas contoh.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan ambang alarm, metode deteksi spesifik, ataupun urutan penghentian unit. Gunakan rancangan deteksi, dokumen pabrikan, dan prosedur keselamatan pembangkit yang berlaku.</p>
<h4>Keterkaitan</h4>
<p>Evaluasi kebocoran menggabungkan pemantauan sirkuit tertutup, mutu air, tren operasi, serta koordinasi dengan sistem proteksi generator. Fungsi relai 87G bukan pengganti perangkat deteksi kebocoran air.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu alarm sebagai bukti tunggal kebocoran, menunda eskalasi ketika indikator saling menguatkan, atau melakukan tindakan pada sistem H₂ dan H₂O tanpa otorisasi serta prosedur keselamatan.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Sistem Eksitasi Generator Pembangkit: Statis, Brushless, dan DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sumber dan pengaturan arus medan, respons eksitasi, serta proteksi terkait pada generator sinkron pembangkit. Uraian mencakup unit turbin uap, hidro, dan diesel; rating MW/MVA; pendinginan H2/H2O; serta keterkaitan dengan relai proteksi. PLTG tidak dibahas.</p>

<details>
<summary><h3>A. Eksitasi Statis Berbasis Thyristor Bridge</h3></summary>
<p><strong>Catatan:</strong> Fokus pada jalur daya dari trafo eksitasi melalui penyearah thyristor ke belitan medan rotor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan susunan, prinsip pengaturan, dan karakteristik dasar sistem eksitasi statis.</p>
<h4>Poin bahasan</h4>
<p>Trafo eksitasi memasok tegangan AC ke jembatan thyristor enam pulsa; keluaran DC terkontrol dialirkan ke medan rotor melalui slip ring dan sikat. AVR mengubah sudut penyalaan thyristor untuk mengatur tegangan medan dan tegangan terminal. Bahas kebutuhan pendinginan, batas arus medan, serta respons terhadap perubahan beban. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>VLL adalah tegangan antar-fasa masukan jembatan, α adalah sudut penyalaan, Vd adalah tegangan DC rata-rata, dan If adalah arus medan. Untuk jembatan tiga fasa ideal dengan arus kontinu, Vd ≈ 1,35 VLL cos α.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh perhitungan awal: tentukan VLL sekunder trafo, hitung Vd ideal pada sudut penyalaan yang ditetapkan, lalu verifikasi tegangan dan arus medan terhadap batas peralatan. Perhitungan akhir harus memasukkan komutasi, jatuh tegangan semikonduktor, impedansi trafo, serta batas termal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika VLL = 900 V dan α = 30°, maka Vd ideal ≈ 1,35 × 900 × cos 30° ≈ 1.052 V. Nilai ini merupakan pendekatan tanpa memperhitungkan komutasi dan rugi-rugi.</p>
<p><strong>Latihan:</strong> Untuk VLL = 800 V dan α = 45°, hitung Vd ideal dengan pendekatan yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Bahas generator sinkron turbin uap, hidro, dan diesel dalam rentang rating MW/MVA yang sesuai desain. Kebutuhan pendinginan H2/H2O dibahas sebagai konteks desain generator; PLTG tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Hubungkan keluaran AVR dengan pengaturan tegangan, daya reaktif, batas kemampuan generator, dan koordinasi dengan proteksi medan serta proteksi generator seperti 87G.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Vd ideal sebagai tegangan medan aktual, mengabaikan polaritas dan batas arus, atau menyamakan rating MW dengan MVA tanpa mempertimbangkan faktor daya.</p>
</details>

<details>
<summary><h3>B. Brushless Exciter dan Diode Bridge Berputar</h3></summary>
<p><strong>Catatan:</strong> Fokus pada eksiter AC, penyearah dioda yang berputar bersama rotor, dan ketiadaan sikat untuk penyaluran arus medan utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan aliran energi pada sistem brushless dan membedakannya dari eksitasi statis.</p>
<h4>Poin bahasan</h4>
<p>AVR mengatur arus medan eksiter stasioner. Eksiter menghasilkan AC pada armatur berputar; diode bridge berputar menyearahkan AC tersebut untuk memasok medan rotor generator utama. Bahas dioda berputar, pemantauan, akses inspeksi, dan respons sistem terhadap perubahan beban. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Eksiter adalah mesin bantu yang menghasilkan daya untuk medan generator utama. VLL,e adalah tegangan antar-fasa keluaran eksiter, Vd,e adalah tegangan DC hasil penyearahan, dan If,g adalah arus medan generator utama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ilustrasi penyearah tiga fasa ideal, Vd,e ≈ 1,35 VLL,e. Penilaian sistem nyata juga memerlukan karakteristik dioda, induktansi medan, kecepatan, kondisi termal, dan batas arus. Ikuti prosedur pabrikan untuk pemeriksaan dioda berputar dan pengujian eksiter.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika VLL,e = 200 V, tegangan DC rata-rata ideal hasil jembatan tiga fasa ≈ 1,35 × 200 = 270 V. Dengan resistansi medan ilustratif 2 Ω dan asumsi keadaan tunak resistif, arusnya 270 ÷ 2 = 135 A.</p>
<p><strong>Latihan:</strong> Hitung tegangan DC ideal jika keluaran eksiter 180 V antar-fasa. Nyatakan satu faktor praktis yang dapat membuat hasil nyata berbeda.</p>
<h4>Batas Cakupan</h4>
<p>Uraian berlaku untuk generator sinkron turbin uap, hidro, dan diesel. Pemilihan sistem harus sesuai rating MW/MVA, konstruksi rotor, dan ketentuan pendinginan H2/H2O jika digunakan. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Bandingkan dengan eksitasi statis pada Subbab A, lalu kaitkan kemampuan pemantauan dioda dengan prosedur pengujian mesin sinkron dan sistem proteksi unit.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sistem brushless bebas dari seluruh komponen yang dapat gagal, atau menafsirkan perhitungan penyearah ideal sebagai nilai operasi terukur.</p>
</details>

<details>
<summary><h3>C. AVR Digital dan Power System Stabilizer</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengendali digital, sinyal tambahan PSS, pembatas, dan koordinasi pengaturan eksitasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi AVR digital dan PSS dalam pengaturan tegangan serta peredaman osilasi elektromekanis.</p>
<h4>Poin bahasan</h4>
<p>AVR membandingkan tegangan terminal dengan referensi dan mengatur eksitasi melalui pengendali. PSS menghasilkan sinyal tambahan dari masukan seperti perubahan kecepatan atau daya untuk membantu meredam osilasi. Bahas kompensasi fase, penguatan, pembatas keluaran, validasi sinyal, dan koordinasi dengan pembatas arus medan serta proteksi. [S1] [S2] [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Vref adalah referensi tegangan, Vt adalah tegangan terminal, e adalah galat tegangan, dan uPSS adalah sinyal tambahan stabilisasi. Nilai per-unit dinyatakan terhadap basis yang ditetapkan untuk sistem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat tegangan dapat dinyatakan sebagai e = Vref − Vt. Keluaran AVR dan PSS harus melewati batas pengendali yang ditetapkan. Verifikasi model, polaritas masukan, pembatas, dan respons menggunakan prosedur pengujian serta kriteria penerimaan yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika Vref = 1,02 pu dan Vt = 0,98 pu, galat e = 0,04 pu. Dengan penguatan ilustratif 20, keluaran proporsional sebelum pembatas adalah 20 × 0,04 = 0,80 pu.</p>
<p><strong>Latihan:</strong> Jika perubahan kecepatan masukan PSS sebesar 0,01 pu dan penguatan ilustratif 5, hitung besar sinyal tambahan sebelum blok kompensasi dan pembatas.</p>
<h4>Batas Cakupan</h4>
<p>Bahas fungsi kendali pada generator sinkron turbin uap, hidro, dan diesel. Pemodelan harus sesuai rating MW/MVA dan konfigurasi pendinginan H2/H2O unit. PLTG tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Koordinasikan AVR dan PSS dengan sistem eksitasi statis atau brushless, batas kemampuan generator, pengujian penerimaan, serta relai proteksi generator seperti 87G.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap PSS menggantikan AVR, mengabaikan polaritas sinyal, atau mengaktifkan pengaturan tanpa memeriksa pembatas dan stabilitas pada kondisi operasi yang relevan.</p>
</details>

<details>
<summary><h3>D. Ceiling Voltage dan Respons Eksitasi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada batas tegangan eksitasi maksimum dan pengaruhnya terhadap respons medan, bukan pada satu nilai universal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arti ceiling voltage dan cara menilai dampaknya terhadap kemampuan respons sistem eksitasi.</p>
<h4>Poin bahasan</h4>
<p>Ceiling voltage adalah batas tegangan keluaran eksitasi yang tersedia pada kondisi tertentu sesuai spesifikasi sistem. Nilai dan durasi pemakaiannya ditentukan desain, standar, serta batas termal. Bahas pengaruhnya pada pemaksaan arus medan, pemulihan tegangan, respons gangguan, dan koordinasi dengan pembatas serta proteksi. [S1] [S2] [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Vceil adalah tegangan eksitasi maksimum yang ditentukan, Vf adalah tegangan medan aktual, Rf adalah resistansi medan, dan If adalah arus medan. Rasio ceiling dapat dinyatakan terhadap tegangan medan pada kondisi acuan yang didefinisikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan resistif keadaan tunak, If ≈ Vf ÷ Rf. Saat transien, induktansi medan dan perubahan fluks membuat hubungan arus-tegangan bergantung waktu. Gunakan kurva eksitasi, batas waktu, dan data pabrikan; jangan menetapkan ceiling hanya dari perhitungan resistif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk contoh ideal dengan Vceil = 200 V dan Rf = 0,5 Ω, arus tunak resistif yang dihitung adalah 200 ÷ 0,5 = 400 A. Angka ini tidak menetapkan arus operasi yang diizinkan karena batas termal dan transien belum diperhitungkan.</p>
<p><strong>Latihan:</strong> Dengan Rf = 0,8 Ω dan Vceil = 160 V, hitung perkiraan arus tunak resistif serta sebutkan dua data tambahan yang diperlukan untuk menilai kelayakan operasi.</p>
<h4>Batas Cakupan</h4>
<p>Nilai ceiling harus mengacu pada desain eksitasi unit turbin uap, hidro, atau diesel. Pertimbangkan rating MW/MVA, pendinginan H2/H2O, dan batas rotor. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Ceiling voltage berkaitan dengan kemampuan AVR dan PSS memberi respons, karakteristik eksitasi statis atau brushless, serta koordinasi pembatas arus medan dan relai proteksi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ceiling voltage sebagai nilai yang dapat diterapkan terus-menerus, mengabaikan durasi yang diizinkan, atau menyamakan respons tegangan medan dengan respons arus medan.</p>
</details>

<details>
<summary><h3>E. Proteksi Crowbar, Field Flashing, dan Eksitasi DC</h3></summary>
<p><strong>Catatan:</strong> Fokus pada pengamanan rangkaian medan, penyediaan eksitasi awal, dan konteks sistem eksitasi DC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi crowbar dan field flashing serta mengenali perbedaan eksitasi DC dengan sistem statis dan brushless.</p>
<h4>Poin bahasan</h4>
<p>Crowbar adalah rangkaian proteksi yang, sesuai desain, membatasi tegangan lebih pada bagian sistem eksitasi dengan mengalihkan atau membatasi energi. Field flashing memasok arus awal dari sumber DC untuk membangun medan saat tegangan residual tidak mencukupi. Sistem eksitasi DC menggunakan generator DC sebagai sumber medan dan memerlukan perawatan komutator serta sikat. Bahas ambang, waktu kerja, koordinasi, dan uji fungsi sesuai pabrikan. [S1] [S2] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Vflash adalah tegangan sumber flashing, Rf adalah resistansi medan, Iflash adalah arus awal, dan crowbar adalah perangkat atau rangkaian pembatas protektif yang dirancang untuk konfigurasi tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan resistif sederhana, Iflash ≈ Vflash ÷ Rf dan daya awal P ≈ Vflash × Iflash. Prosedur pengujian harus memeriksa polaritas, batas arus, interlock, isolasi, alarm, dan pemulihan sistem sesuai dokumen pabrikan. Jangan melakukan bypass proteksi sebagai pengganti diagnosis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan Vflash = 125 V dan Rf = 1,25 Ω, arus awal ideal adalah 125 ÷ 1,25 = 100 A, sedangkan daya awal resistifnya 125 × 100 = 12.500 W atau 12,5 kW.</p>
<p><strong>Latihan:</strong> Untuk sumber flashing 100 V dan resistansi medan 2 Ω, hitung arus dan daya awal ideal. Sebutkan satu pemeriksaan keselamatan sebelum pengujian.</p>
<h4>Batas Cakupan</h4>
<p>Bahas penerapan pada generator sinkron turbin uap, hidro, dan diesel. Koordinasikan desain dengan rating MW/MVA, sistem pendinginan H2/H2O, serta relai proteksi unit. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Hubungkan crowbar dan flashing dengan AVR, batas ceiling voltage, pemantauan gangguan medan, prosedur pengujian mesin, serta proteksi diferensial generator 87G. 87G melindungi gangguan diferensial pada zona generator dan bukan pengganti proteksi khusus rangkaian medan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap crowbar selalu memiliki satu konfigurasi universal, melakukan flashing tanpa pemeriksaan polaritas dan batas arus, atau menganggap relai 87G mendeteksi semua jenis gangguan eksitasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Arsitektur Proteksi Generator Pembangkit Berdasarkan IEEE Std C37.102-2023</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip arsitektur proteksi generator sinkron pada unit turbin uap, hidro, dan diesel. Penerapan nyata harus disesuaikan dengan konfigurasi unit, studi sistem, data peralatan, standar yang berlaku, dan pengaturan proteksi yang disetujui.</p>

<details>
<summary><h3>A. Pembagian Zona Proteksi Generator, GSU, dan Unit Auxiliary Transformer</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada batas zona, tumpang tindih pengukuran CT, dan koordinasi proteksi generator dengan transformator unit.</p>
<p><strong>Brief:</strong> Tetapkan zona proteksi dengan memperhatikan lokasi CT, titik pemutus, dan peralatan yang harus dipisahkan saat gangguan.</p>
<h4>Tujuan</h4>
<p>Menjelaskan cara membentuk zona proteksi generator, generator step-up transformer (GSU), dan unit auxiliary transformer agar gangguan dapat dideteksi serta diisolasi secara selektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Zona diferensial generator 87G lazimnya dibatasi oleh CT pada sisi terminal generator dan CT pada sisi netral. Batas aktual ditentukan oleh susunan belitan, pemutus, dan lokasi CT.</li>
<li>Zona diferensial transformator 87T mencakup GSU atau transformator bantu sesuai penempatan CT. Rasio CT, kelompok vektor, kompensasi pergeseran fasa, dan pencocokan arus harus diperhitungkan.</li>
<li>Zona yang berdampingan sebaiknya memiliki tumpang tindih pengukuran di sekitar pemutus atau sambungan terkait agar tidak terbentuk bagian sistem yang tidak terlindungi.</li>
<li>Proteksi generator dan GSU tidak otomatis menggantikan proteksi gangguan tanah, arus lebih, atau proteksi mekanis yang diperlukan sesuai desain unit. [S1] [S2] [S4]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li><strong>87G:</strong> fungsi diferensial generator; huruf dan angka mengacu pada penamaan fungsi proteksi yang lazim digunakan.</li>
<li><strong>87T:</strong> fungsi diferensial transformator, termasuk GSU apabila skema dirancang demikian.</li>
<li><strong>CT:</strong> current transformer atau transformator arus yang menyediakan besaran arus untuk relai.</li>
<li><strong>Zona:</strong> bagian sistem yang dibatasi secara elektrik oleh titik pengukuran arus proteksi.</li>
<li><strong>GSU:</strong> transformator penaik tegangan yang menghubungkan generator dengan sistem tegangan lebih tinggi.</li>
<li><strong>Unit auxiliary transformer:</strong> transformator yang menyuplai beban bantu unit sesuai konfigurasi pembangkit.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Gambar diagram satu garis yang menunjukkan generator, netral, pemutus, bus, GSU, unit auxiliary transformer, dan seluruh CT proteksi.</li>
<li>Tandai batas setiap zona dan pastikan setiap bagian yang perlu dilindungi berada di dalam sedikitnya satu zona.</li>
<li>Untuk pemeriksaan awal 87G, nyatakan arus diferensial sebagai selisih vektor arus masuk dan keluar setelah polaritas serta rasio CT diseragamkan: <strong>I<sub>d</sub> = |I<sub>1</sub> − I<sub>2</sub>|</strong>.</li>
<li>Nilai operasi dan pengekangan 87G harus mengikuti karakteristik relai, data CT, serta studi stabilitas; persamaan sederhana tersebut bukan pengganti algoritma relai.</li>
<li>Periksa zona 87T secara terpisah dengan memasukkan rasio CT, kelompok vektor transformator, dan kompensasi yang dipersyaratkan.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Generator berkapasitas 250 MVA pada 18 kV memiliki arus nominal sisi terminal sekitar 8.019 A, dihitung dengan I = S ÷ (√3 × V) = 250.000.000 ÷ (√3 × 18.000). Nilai ini membantu pemeriksaan awal rasio CT, tetapi pemilihan CT tetap memerlukan data beban, gangguan, dan relai.</p>
<p><strong>Latihan:</strong> Pada diagram satu garis unit hidro, tentukan batas zona 87G dan 87T jika CT generator berada di terminal dan netral, sedangkan CT GSU berada di sisi tegangan rendah dan tinggi. Sebutkan data tambahan yang diperlukan untuk menguji tumpang tindih zona.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada generator sinkron turbin uap, hidro, dan diesel serta GSU dan unit auxiliary transformer. Tidak membahas PLTG, desain konstruksi transformator, atau seluruh fungsi proteksi setiap konfigurasi pembangkit.</p>
<h4>Keterkaitan</h4>
<p>Pembagian zona menjadi dasar bagi redundansi kanal A/B pada Subbab B, pemilihan skema trip pada Subbab C, serta pemeriksaan CT pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap zona generator selalu berakhir tepat pada terminal tanpa memeriksa posisi CT.</li>
<li>Mengabaikan polaritas, rasio, atau kompensasi fasa CT pada perhitungan diferensial.</li>
<li>Membiarkan celah antara zona proteksi yang bersebelahan.</li>
<li>Menganggap satu relai diferensial melindungi semua gangguan pada generator dan transformator.</li>
</ul>
</details>

<details>
<summary><h3>B. Redundansi Sistem Proteksi A/B dan Pemisahan Rantai Trip</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada independensi kanal proteksi, catu daya, pengukuran, komunikasi, dan rangkaian pemutus.</p>
<p><strong>Brief:</strong> Rancang kanal A dan B agar kegagalan tunggal pada satu kanal tidak menghilangkan seluruh kemampuan proteksi yang dipersyaratkan.</p>
<h4>Tujuan</h4>
<p>Menguraikan prinsip pemisahan sistem proteksi redundan dan cara memeriksa apakah kanal A dan B benar-benar memiliki tingkat independensi yang memadai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Redundansi dapat mencakup relai, catu DC, sekering atau pemutus rangkaian DC, jalur kabel, masukan CT atau VT, komunikasi, dan koil trip, sesuai filosofi serta desain unit.</li>
<li>Dua relai yang terpisah tetapi memakai satu sumber DC, satu jalur CT yang rentan, atau satu titik kegagalan bersama belum tentu memberikan redundansi menyeluruh.</li>
<li>Proteksi utama dan cadangan perlu dikoordinasikan dengan fungsi pemutus, sistem proteksi bus, dan persyaratan keandalan fasilitas.</li>
<li>IEEE Std C37.102 menjadi rujukan panduan proteksi generator; desain kanal aktual tetap perlu disesuaikan dengan studi risiko dan standar proyek. [S4] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li><strong>Kanal A dan kanal B:</strong> dua rantai proteksi yang dirancang untuk menyediakan perlindungan berlapis.</li>
<li><strong>Kegagalan sebab bersama:</strong> kondisi ketika satu kejadian dapat mengganggu kedua kanal sekaligus.</li>
<li><strong>Trip circuit supervision:</strong> pemantauan kontinuitas atau kondisi rangkaian trip sesuai kemampuan sistem.</li>
<li><strong>DC:</strong> suplai arus searah untuk relai, logika, dan rangkaian trip.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Buat matriks kanal A/B yang mencatat relai, sumber DC, CT, VT, kabel, komunikasi, logika, koil trip, dan pemutus yang digunakan.</li>
<li>Tandai komponen bersama dan lakukan penilaian terhadap kegagalan sebab bersama, termasuk gangguan pada ruang panel atau jalur kabel.</li>
<li>Verifikasi pemisahan polaritas dan proteksi cabang DC sesuai gambar kendali yang disetujui.</li>
<li>Uji injeksi sekunder untuk setiap kanal secara terpisah, kemudian uji fungsi trip dari relai hingga perangkat pemutus sesuai prosedur keselamatan.</li>
<li>Catat bahwa dua kanal bukan berarti setiap peralatan harus mempunyai dua pemutus; logika trip akhir bergantung pada filosofi unit.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Jika kanal A dan B memiliki relai serta suplai DC 125 V terpisah tetapi memicu satu rangkaian koil trip ganda berarus 4,5 A per koil secara simultan, total arus beban sesaat mencapai 9,0 A (daya 9,0 × 125 = 1.125 W). Pada kabel suplai beresistansi loop 0,4 Ω, jatuh tegangan adalah 9,0 × 0,4 = 3,6 V sehingga tegangan di terminal koil tersisa 121,4 V DC. Apabila keduanya bergabung pada satu koil tunggal tanpa redundansi, koil tersebut tetap menjadi titik kegagalan bersama.</p>
<p><strong>Latihan:</strong> Buat daftar sedikitnya enam titik yang harus dibandingkan antara kanal A dan B pada generator diesel 20 MVA. Tandai dua kemungkinan kegagalan sebab bersama dan usulkan cara verifikasinya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas prinsip arsitektur dan pengujian fungsional. Tidak menetapkan jumlah relai, jumlah pemutus, atau konfigurasi DC yang berlaku universal bagi semua pembangkit.</p>
<h4>Keterkaitan</h4>
<p>Kanal redundan menerima masukan dari zona pada Subbab A dan dapat mengoperasikan skema pengunci serta trip pada Subbab C. Keandalan pengukuran CT untuk tiap kanal dibahas pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menghitung dua relai sebagai redundansi penuh tanpa memeriksa sumber DC dan jalur trip.</li>
<li>Mengabaikan pemisahan kabel dan komponen bersama.</li>
<li>Menguji relai, tetapi tidak memverifikasi rangkaian trip hingga perangkat pemutus.</li>
<li>Mengubah logika kanal tanpa memperbarui gambar, matriks trip, dan prosedur uji.</li>
</ul>
</details>

<details>
<summary><h3>C. Skema Trip 86G1, 86G2, dan 86T</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada fungsi relai pengunci, pemetaan trip, dan pengaturan pemulihan setelah gangguan.</p>
<p><strong>Brief:</strong> Petakan keluaran fungsi proteksi ke perangkat trip secara eksplisit; penamaan dan penerapan 86G1, 86G2, serta 86T harus konsisten dengan gambar kendali unit.</p>
<h4>Tujuan</h4>
<p>Menjelaskan peran relay lockout dan hubungan antara deteksi gangguan, isolasi generator, serta trip transformator.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Angka 86 lazim digunakan untuk fungsi lockout relay. Sufiks G1, G2, dan T adalah penamaan proyek atau fasilitas, bukan definisi universal yang menentukan rangkaian trip tertentu.</li>
<li>86G1 dan 86G2 dapat digunakan dalam arsitektur yang berbeda; keduanya dapat terkait dengan kanal redundan atau pemisahan fungsi sesuai rancangan. Pemetaan trip harus diperiksa pada diagram proyek.</li>
<li>86T umumnya dikaitkan dengan fungsi penguncian trip transformator, tetapi cakupan peralatannya harus dikonfirmasi dari matriks trip dan diagram satu garis.</li>
<li>Setelah beroperasi, lockout dapat menahan kondisi trip hingga reset yang sesuai. Reset tidak boleh dilakukan sebelum penyebab gangguan diperiksa dan kondisi aman dipastikan. [S4] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li><strong>86:</strong> penamaan fungsi lockout relay dalam konvensi proteksi.</li>
<li><strong>86G1/86G2:</strong> penamaan fungsi lockout yang berhubungan dengan proteksi generator sesuai rancangan unit.</li>
<li><strong>86T:</strong> penamaan fungsi lockout terkait proteksi transformator sesuai rancangan unit.</li>
<li><strong>Matriks trip:</strong> tabel yang menyatakan fungsi proteksi mana mengoperasikan lockout, pemutus, alarm, atau perangkat lain.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Susun matriks sebab-akibat: fungsi proteksi sebagai masukan, lalu relai lockout, pemutus generator, pemutus medan, turbin atau penggerak mula, dan pemutus terkait sebagai keluaran sesuai filosofi unit.</li>
<li>Tentukan apakah fungsi tertentu mengoperasikan 86G1, 86G2, 86T, atau lebih dari satu perangkat pengunci.</li>
<li>Verifikasi rangkaian trip melalui uji logika dan uji pemutus yang disetujui, tanpa mengabaikan interlock keselamatan.</li>
<li>Pastikan alarm, indikasi lockout, pemantauan rangkaian, dan prosedur reset tercakup dalam dokumentasi.</li>
<li>Konfirmasi urutan trip serta cakupan tiap lockout menggunakan gambar kendali yang berlaku; jangan menyimpulkannya dari label saja.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dalam skenario ilustratif pada sistem 50 Hz, gangguan internal generator yang dideteksi 87G memiliki waktu deteksi relai 25 ms, waktu kerja lockout 86G 15 ms, dan waktu pembukaan pemutus utama 50 ms sehingga total waktu isolasi arus stator adalah 25 + 15 + 50 = 90 ms (setara 4,5 siklus pada 50 Hz). Pemutus medan dapat bekerja terpisah dalam 120 ms untuk meredam fluks rotor. Pemetaan 87G ke 86G1 atau 87T ke 86T tetap mengikuti filosofi proteksi masing-masing unit.</p>
<p><strong>Latihan:</strong> Susun matriks trip untuk gangguan diferensial generator, gangguan diferensial GSU, dan gangguan tekanan transformator. Tentukan keluaran yang perlu dicantumkan dan tandai mana yang harus dikonfirmasi pada dokumen proyek.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan filosofi trip wajib atau urutan terminal untuk semua pembangkit. Implementasi bergantung pada desain pemutus, sistem eksitasi, penggerak mula, skema bus, dan persyaratan operator.</p>
<h4>Keterkaitan</h4>
<p>Trip lockout dapat mengikuti trip seketika maupun trip berurutan sebagaimana dibahas pada Subbab D. Kinerja skema juga bergantung pada kanal A/B dan pengukuran zona pada Subbab A, B, dan E.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap nama 86G1, 86G2, dan 86T memiliki arti serta pemetaan yang sama di setiap fasilitas.</li>
<li>Menganggap reset lockout sebagai pengganti investigasi gangguan.</li>
<li>Tidak mencantumkan pemutus, medan, alarm, dan interlock yang terkait dalam matriks trip.</li>
<li>Menguji kontak relai tanpa memeriksa fungsi akhir rangkaian trip.</li>
</ul>
</details>

<details>
<summary><h3>D. Trip Seketika dan Trip Berurutan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemilihan urutan tindakan trip berdasarkan jenis gangguan, kebutuhan isolasi, dan perilaku unit.</p>
<p><strong>Brief:</strong> Bedakan trip seketika dari sequencing trip dan tetapkan urutan tindakan melalui studi serta logika yang terdokumentasi.</p>
<h4>Tujuan</h4>
<p>Membandingkan trip seketika dan trip berurutan, serta menjelaskan pertimbangan dalam mengoordinasikan pemutus generator, sistem eksitasi, dan penggerak mula.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Trip seketika</strong> berarti keluaran trip dijalankan tanpa penundaan sekuens yang disengaja setelah kondisi proteksi memenuhi kriteria operasi; waktu kerja relai dan pemutus tetap ada.</li>
<li><strong>Trip berurutan</strong> menjalankan tindakan dalam urutan atau jeda yang dirancang, misalnya untuk mengoordinasikan pemutus generator, medan, penggerak mula, dan pemutus transformator.</li>
<li>Pilihan skema bergantung pada jenis gangguan, risiko kerusakan, persyaratan keselamatan, kemampuan pemutus, dan filosofi operasi unit.</li>
<li>Waktu tunda bukan nilai universal. Setelan harus didukung koordinasi proteksi, data peralatan, uji logika, dan evaluasi dampaknya pada unit. [S4] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li><strong>Trip seketika:</strong> perintah trip yang tidak menambahkan tahapan waktu sekuens yang disengaja, selain waktu operasi perangkat.</li>
<li><strong>Sequencing trip:</strong> pengurutan tindakan trip berdasarkan logika, kondisi, atau jeda waktu yang ditetapkan.</li>
<li><strong>Trip time:</strong> waktu dari pemenuhan kriteria proteksi sampai tindakan pemutusan selesai, dengan definisi pengukuran yang harus dinyatakan.</li>
<li><strong>Interlock:</strong> logika yang mengizinkan atau mencegah tindakan berdasarkan keadaan sistem.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Identifikasi gangguan dan tentukan tindakan yang diperlukan untuk menghilangkan sumber energi serta mengisolasi peralatan terdampak.</li>
<li>Gambarkan diagram waktu yang memuat deteksi, keluaran relai, lockout, pembukaan pemutus, dan tindakan perangkat lain.</li>
<li>Untuk trip berurutan, nyatakan kondisi pemicu setiap tahap dan perilaku bila tahap sebelumnya gagal.</li>
<li>Untuk trip seketika, periksa koordinasi dengan pemutus, pemutus medan, dan trip penggerak mula sesuai rancangan unit.</li>
<li>Uji urutan logika dengan simulasi atau prosedur uji yang disetujui, lalu dokumentasikan waktu aktual hasil pengujian.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada contoh logika hipotetis, tahap pertama mengeluarkan perintah membuka pemutus generator pada t = 0 s, lalu tahap berikutnya mengeluarkan perintah penghentian penggerak mula pada t = 0,20 s jika kondisi yang disyaratkan terpenuhi. Selisih waktu perintah adalah 0,20 s; nilai ini hanya contoh aritmetika, bukan setelan rekomendasi.</p>
<p><strong>Latihan:</strong> Buat diagram waktu untuk skema dua tahap dengan perintah pertama pada t = 0 s dan perintah kedua 0,15 s setelah status konfirmasi pemutus diterima. Jelaskan tindakan yang diperlukan apabila konfirmasi tidak diterima.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menjelaskan filosofi urutan, bukan setelan waktu operasional. Penentuan waktu harus merujuk studi koordinasi, spesifikasi pemutus, dan persyaratan keselamatan unit.</p>
<h4>Keterkaitan</h4>
<p>Trip seketika atau berurutan dapat mengaktifkan lockout pada Subbab C. Keluaran proteksi tersebut harus konsisten dengan redundansi kanal pada Subbab B dan batas zona pada Subbab A.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Mengartikan seketika sebagai waktu operasi nol.</li>
<li>Menggunakan jeda waktu tanpa dasar koordinasi atau analisis dampak.</li>
<li>Tidak menentukan respons sistem ketika status pemutus gagal diterima.</li>
<li>Menguji tiap tahap secara terpisah tetapi tidak menguji urutan lengkapnya.</li>
</ul>
</details>

<details>
<summary><h3>E. Integrasi CT Kelas PX/TPS pada Proteksi Generator</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemilihan, pemodelan, pemasangan, dan verifikasi CT proteksi yang digunakan bersama relai diferensial.</p>
<p><strong>Brief:</strong> Cocokkan karakteristik CT dengan arus gangguan, beban relai, impedansi rangkaian sekunder, dan persyaratan stabilitas proteksi.</p>
<h4>Tujuan</h4>
<p>Menjelaskan faktor integrasi CT kelas PX atau TPS ke sistem proteksi generator dan transformator, termasuk verifikasi polaritas dan rangkaian sekunder.</p>
<h4>Poin bahasan</h4>
<ul>
<li>PX dan TPS adalah penandaan kelas CT proteksi dalam konteks standar IEC; persyaratan karakteristiknya tidak boleh disamakan secara otomatis dengan kelas CT lain tanpa membandingkan standar serta data teknis.</li>
<li>Pemilihan CT mempertimbangkan arus primer dan sekunder, rasio lilitan, tegangan titik lutut, resistansi lilitan, beban sekunder, panjang kabel, dan karakteristik relai.</li>
<li>CT untuk proteksi diferensial harus dievaluasi terhadap risiko saturasi yang dapat menimbulkan arus diferensial semu, terutama pada gangguan eksternal dengan arus besar.</li>
<li>Rasio, polaritas, pengawatan, pembumian sekunder, dan pemisahan rangkaian harus diverifikasi sebelum energisasi. [S3] [S4] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<ul>
<li><strong>PX:</strong> kelas CT proteksi IEC yang ditentukan melalui parameter karakteristik seperti tegangan titik lutut dan resistansi lilitan, menurut spesifikasi yang berlaku.</li>
<li><strong>TPS:</strong> penandaan kelas CT proteksi IEC dengan persyaratan tertentu yang harus ditafsirkan bersama standar serta lembar data pabrikan.</li>
<li><strong>Tegangan titik lutut:</strong> parameter karakteristik eksitasi CT; definisi pengujian dan penerimaan harus mengikuti standar yang dirujuk.</li>
<li><strong>Rct:</strong> resistansi lilitan sekunder CT.</li>
<li><strong>Burden:</strong> beban rangkaian sekunder CT, termasuk relai dan pengawatan.</li>
</ul>
<h4>Rumus &amp; prosedur</h4>
<ol>
<li>Ambil data nameplate CT dan lembar data pabrikan; jangan menyimpulkan kelas atau kemampuan CT hanya dari rasio arus.</li>
<li>Hitung arus sekunder nominal dari rasio CT. Sebagai contoh, CT 5.000/5 A menghasilkan 5 A sekunder saat arus primer 5.000 A, dengan asumsi operasi dan pengukuran ideal.</li>
<li>Hitung atau ukur beban rangkaian sekunder berdasarkan impedansi relai dan pengawatan. Untuk pendekatan resistif, kehilangan tegangan kabel dapat dinilai dengan V = I × R.</li>
<li>Bandingkan kemampuan CT terhadap kebutuhan relai dan studi arus gangguan, termasuk evaluasi saturasi serta ketidakseimbangan CT.</li>
<li>Lakukan pemeriksaan rasio, polaritas, kontinuitas, pembumian sekunder, dan injeksi sesuai prosedur keselamatan. Sekunder CT tidak boleh dibiarkan terbuka ketika sisi primer berarus.</li>
</ol>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> CT 5.000/5 A memiliki rasio nominal 1.000:1. Pada arus primer 4.000 A, arus sekunder idealnya 4 A, sebab 4.000 ÷ 1.000 = 4. Hasil ideal ini belum memperhitungkan kesalahan rasio, beban, atau saturasi.</p>
<p><strong>Latihan:</strong> CT 4.000/5 A membawa arus primer 3.200 A. Hitung arus sekundernya dalam kondisi ideal dan sebutkan empat data yang perlu diperiksa sebelum CT dipakai untuk 87G kelas PX atau TPS.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan nilai tegangan titik lutut, resistansi, atau burden minimum yang berlaku universal. Nilai tersebut harus dihitung dari studi dan dibandingkan dengan standar serta data pabrikan yang tepat.</p>
<h4>Keterkaitan</h4>
<p>CT menentukan batas zona pada Subbab A, kualitas pengukuran tiap kanal pada Subbab B, dan keandalan sinyal yang memicu trip pada Subbab C dan D.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap rasio CT saja cukup untuk menjamin kinerja diferensial.</li>
<li>Menyamakan kelas PX/TPS dengan kelas CT lain tanpa memeriksa definisi standar.</li>
<li>Mengabaikan resistansi kabel, burden relai, polaritas, atau risiko saturasi.</li>
<li>Membuka rangkaian sekunder CT saat primer berarus.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 12: Proteksi Diferensial Generator (ANSI 87G) dan Kurva Bias Persentase</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip proteksi diferensial generator, karakteristik bias persentase, pengawasan rangkaian arus, dan pengujian relay. Nilai setting akhir harus mengikuti data generator, konfigurasi CT, manual relay, studi koordinasi, dan prosedur keselamatan fasilitas.</p>

<details><summary><h3>A. Prinsip Proteksi Diferensial dan Zona Generator</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: membandingkan arus pada batas-batas zona proteksi stator dengan polaritas dan rasio CT yang benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana hukum Kirchhoff arus masuk-keluar digunakan untuk mengenali gangguan internal generator dan membedakannya dari kondisi operasi normal atau gangguan di luar zona.</p>
<h4>Poin bahasan</h4>
<p>Hukum Kirchhoff menyatakan bahwa jumlah arus yang masuk dan keluar dari suatu zona sama dengan nol apabila tidak ada arus gangguan di dalam zona tersebut. Relay 87G membandingkan arus sekunder CT di kedua batas zona; perbedaan yang melampaui karakteristik operasi dapat memerintahkan trip pemutus generator dan sistem eksitasi sesuai rancangan proteksi. Batas zona ditentukan oleh lokasi CT, sehingga cakupannya dapat meliputi belitan stator di antara CT. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p>I₁ dan I₂ adalah fasor arus masukan relay dari dua sisi zona setelah penyesuaian rasio dan polaritas CT. I_diff adalah arus diferensial operasi. Untuk konvensi polaritas yang membuat arus beban saling meniadakan, besar arus operasi dapat dinyatakan I_diff = |I₁ − I₂|. Arus bias atau restrain, I_bias, adalah ukuran arus tembus yang dipakai untuk menstabilkan relay. Konvensi penghitungan I_bias berbeda antar-relay.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan batas zona dari diagram satu garis dan lokasi CT. 2. Verifikasi rasio, polaritas, urutan fasa, dan koneksi CT. 3. Samakan basis arus sekunder untuk kedua sisi. 4. Bandingkan arus secara fasorial, bukan hanya berdasarkan pembacaan besar arus. 5. Periksa apakah I_diff berada di atas ambang operasi relay sesuai kurva bias.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dua arus sekunder sefasa dan berlawanan tanda sesuai konvensi masuk-keluar masing-masing bernilai 4,00 A. Dalam operasi tembus ideal, I_diff = |4,00 − 4,00| = 0 A. Jika terjadi gangguan internal dan pembacaan ekuivalen menjadi 4,00 A pada satu sisi serta 1,00 A pada sisi lainnya, I_diff = |4,00 − 1,00| = 3,00 A. Hasil tersebut harus dinilai terhadap pickup dan bias relay. Latihan: hitung I_diff untuk arus ekuivalen 6,20 A dan 5,75 A, lalu jelaskan data tambahan yang diperlukan sebelum menyimpulkan trip.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada prinsip zona diferensial generator sinkron turbin uap, hidro, dan diesel. Pemilihan detail CT dan skema trip spesifik tetap mengikuti desain unit. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Prinsip zona ini menjadi dasar penentuan arus bias, setting pickup, pemeriksaan stabilitas pada gangguan eksternal, dan pengujian injeksi sekunder.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan polaritas CT, membandingkan arus dari basis rasio berbeda, memakai nilai RMS tanpa memeriksa hubungan fasor, atau menganggap semua gangguan berada di dalam zona 87G.</p>
</details>

<details><summary><h3>B. Arus Bias dan Kurva Slope Ganda</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: memahami karakteristik operasi diferensial berbias dan fungsi dua kemiringan untuk menjaga kepekaan sekaligus stabilitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan bagaimana arus restrain meningkat bersama arus tembus dan membentuk ambang operasi yang lebih tinggi pada kondisi arus besar.</p>
<h4>Poin bahasan</h4>
<p>Karakteristik persentase diferensial mensyaratkan arus operasi melampaui ambang yang dipengaruhi I_bias. Pada relay dual-slope, slope pertama memberi sensitivitas untuk gangguan internal pada arus rendah hingga menengah, sedangkan slope kedua meningkatkan stabilitas pada arus tembus tinggi, termasuk kondisi yang dapat memperbesar kesalahan CT. Titik perubahan slope dan definisi bias bergantung pada model relay. [S4] [S5][S6]</p>
<h4>Definisi &amp; notasi</h4>
<p>I_bias adalah arus restrain yang dihitung dari arus kedua sisi. Salah satu konvensi ialah I_bias = (|I₁| + |I₂|) / 2; konvensi lain dapat memakai nilai maksimum atau perhitungan pabrikan. I_pickup adalah ambang minimum diferensial. S₁ dan S₂ adalah slope pertama dan kedua, dinyatakan sebagai rasio atau persen. I_knee adalah titik peralihan karakteristik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebagai model ilustratif, ambang operasi dapat ditulis I_op = I_pickup + S₁ I_bias untuk daerah pertama. Di atas I_knee, ambang dapat ditulis I_op = I_pickup + S₁ I_knee + S₂ (I_bias − I_knee). Relay aktual dapat menerapkan bentuk, offset, atau batas yang berbeda. Gunakan kurva dan definisi besaran dalam manual relay saat memasukkan setting.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ilustratif: misalkan I_pickup = 0,10 A, I_knee = 5,00 A, S₁ = 0,25, dan S₂ = 0,60. Pada I_bias = 3,00 A, ambang model ialah 0,10 + 0,25 × 3,00 = 0,85 A. Pada I_bias = 7,00 A, ambangnya ialah 0,10 + 0,25 × 5,00 + 0,60 × (7,00 − 5,00) = 2,55 A. Latihan: dengan parameter model yang sama, hitung ambang pada I_bias = 6,00 A dan tentukan apakah I_diff = 1,80 A melampaui ambang tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan di atas menjelaskan bentuk karakteristik, bukan pengganti kurva pabrikan. Nilai slope dan titik peralihan tidak ditetapkan universal untuk semua generator atau relay.</p>
<h4>Keterkaitan</h4>
<p>Kurva slope ganda berhubungan langsung dengan setting pickup, pengamanan terhadap ketidakcocokan CT, dan evaluasi hasil uji injeksi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua relay memakai rumus I_bias yang sama, memasukkan slope sebagai persen dengan skala yang keliru, atau menyalin setting antarunit tanpa meninjau rasio CT dan karakteristik unit.</p>
</details>

<details><summary><h3>C. Pickup, Basis Arus, dan Pemilihan Setting</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: mengonversi pickup 5%–10% arus nominal menjadi nilai sekunder yang benar dan memeriksa kecocokan basis pengukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penggunaan pickup sebagai ambang minimum operasi dan menunjukkan cara menghitung nilai arus primer serta sekunder berdasarkan rating dan rasio CT.</p>
<h4>Poin bahasan</h4>
<p>Pickup 5%–10% I_n dapat dipakai sebagai rentang awal pembahasan untuk proteksi diferensial, tetapi bukan setting wajib untuk setiap mesin. Pemilihan akhir harus mempertimbangkan arus beban, ketidakpastian CT, karakteristik relay, konfigurasi belitan, dan sensitivitas gangguan yang hendak dideteksi. Rating MW menggambarkan daya aktif, sedangkan rating MVA berkaitan dengan daya semu dan menjadi basis yang lazim untuk menghitung arus nominal generator. [S1] [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>S_n adalah rating daya semu tiga fasa dalam VA, V_LL adalah tegangan antarfasa dalam volt, I_n adalah arus nominal stator dalam ampere, dan CTR adalah rasio arus primer CT terhadap arus sekunder CT. Untuk sistem tiga fasa seimbang, I_n = S_n / (√3 V_LL).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung I_n dari S_n dan V_LL. Tentukan pickup awal sebagai 0,05 I_n sampai 0,10 I_n pada basis yang dinyatakan oleh pabrikan relay. Bila relay menerima arus sekunder CT, ubah besaran primer menjadi sekunder dengan membagi arus primer oleh CTR. Pastikan setting menggunakan basis satu fasa, arus sekunder nominal, serta skala masukan relay yang tepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator berating 50 MVA dan 13,8 kV memiliki I_n = 50.000.000 / (√3 × 13.800) ≈ 2.092 A. Dengan CT 2.500:5, arus sekunder nominal ≈ 2.092 × 5 / 2.500 = 4,184 A. Pickup awal 5%–10% pada basis sekunder tersebut ialah sekitar 0,209–0,418 A. Latihan: generator 24 MVA, 11 kV, memakai CT 1.500:5. Hitung I_n primer dan rentang pickup 5%–10% dalam ampere sekunder.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini mengasumsikan sistem tiga fasa seimbang dan rating dinyatakan dalam MVA. Rating MW saja tidak cukup untuk menghitung arus tanpa faktor daya atau data daya semu. Pendinginan H₂ atau H₂O dan tipe penggerak memengaruhi desain serta rating unit, tetapi tidak mengubah persamaan dasar arus tiga fasa.</p>
<h4>Keterkaitan</h4>
<p>Basis arus yang benar diperlukan sebelum membuat kurva slope ganda, menilai arus gangguan eksternal, dan melakukan injeksi sekunder.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung arus nominal dari MW tanpa faktor daya, mencampur arus primer dengan arus sekunder, atau menganggap rentang 5%–10% sebagai rekomendasi universal tanpa studi setting.</p>
</details>

<details><summary><h3>D. Stabilitas saat Gangguan Eksternal dan Saturasi CT</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: mencegah operasi diferensial yang tidak dikehendaki ketika arus gangguan eksternal tinggi menyebabkan CT tidak mereproduksi arus secara sebanding.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami bagaimana kesalahan rasio atau saturasi CT dapat menghasilkan arus diferensial semu, serta bagaimana bias, pemilihan CT, dan pemeriksaan sistem membantu menjaga stabilitas.</p>
<h4>Poin bahasan</h4>
<p>Pada gangguan di luar zona, arus primer masuk dan keluar zona semestinya seimbang setelah kompensasi yang benar. Arus gangguan besar dapat membuat satu CT lebih cepat atau lebih dalam mengalami saturasi daripada CT pasangannya. Ketidakcocokan bentuk gelombang sekunder tersebut menghasilkan I_diff semu. Slope lebih tinggi pada arus bias besar membantu menahan operasi yang tidak dikehendaki, tetapi bukan pengganti pemilihan CT, pemeriksaan burden, dan evaluasi karakteristik relay. [S3] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>Gangguan eksternal berada di luar batas zona diferensial. Saturasi CT adalah kondisi ketika CT tidak lagi mereproduksi arus primer secara proporsional. Burden adalah beban rangkaian sekunder CT, termasuk relay, kabel, dan sambungan. Stabilitas berarti relay tetap tidak trip untuk kondisi di luar zona yang seharusnya tidak memerintahkan operasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi arus tembus maksimum yang relevan, rasio dan kelas CT, karakteristik eksitasi, burden aktual, panjang serta ukuran kabel, dan waktu pemutusan proteksi cadangan. Verifikasi bahwa polaritas dan rasio sisi-sisi sesuai. Periksa kurva operasi terhadap arus bias tinggi serta fitur stabilisasi yang disediakan pabrikan. Jangan menaikkan setting tanpa menilai dampaknya terhadap kepekaan gangguan internal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ilustratif: selama arus tembus eksternal, arus ekuivalen kedua sisi masing-masing 20 A dan 20 A sehingga I_diff ideal = 0 A. Jika distorsi CT menyebabkan relay membaca 20 A dan 17 A, I_diff terbaca 3 A. Dengan definisi bias rata-rata, I_bias = (20 + 17) / 2 = 18,5 A. Relay harus dinilai terhadap kurva bias aktual; angka ini sendiri tidak cukup untuk memutuskan apakah relay akan trip. Latihan: hitung I_diff dan I_bias rata-rata saat pembacaan 12 A dan 9,5 A, lalu sebutkan tiga hal yang perlu diperiksa sebelum mengubah setting.</p>
<h4>Batas Cakupan</h4>
<p>Contoh hanya menggambarkan ketidakcocokan pembacaan sekunder. Penilaian teknis CT memerlukan data arus gangguan, burden, karakteristik CT, dan konfigurasi sistem yang sebenarnya.</p>
<h4>Keterkaitan</h4>
<p>Stabilitas gangguan eksternal berhubungan dengan slope kedua, pemilihan pickup, pengawasan rangkaian CT, dan verifikasi relay melalui uji.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap slope tinggi dapat memperbaiki semua masalah CT, mengabaikan burden kabel, atau mengubah setting hanya untuk mengatasi satu kejadian tanpa memeriksa rekaman gangguan dan konfigurasi zona.</p>
</details>

<details><summary><h3>E. Pengawasan Kawat Putus dan Rangkaian Sekunder CT</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: mendeteksi gangguan rangkaian arus sekunder yang dapat menghilangkan pengukuran, menimbulkan alarm, atau memengaruhi kestabilan proteksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan indikasi kawat putus atau sambungan bermasalah dan tindakan pemeriksaan yang aman pada rangkaian sekunder CT serta input relay.</p>
<h4>Poin bahasan</h4>
<p>Kawat putus, terminal longgar, sambungan berkarat, atau kerusakan kabel dapat menyebabkan arus terukur tidak sesuai, memunculkan ketidakseimbangan diferensial, dan mengurangi kemampuan proteksi. Relay yang memiliki pemantauan rangkaian arus dapat memberi alarm atau menjalankan logika supervisi. Fitur dan ambangnya berbeda menurut model; indikasi pemantauan harus ditafsirkan bersama status relay, rekaman arus, dan inspeksi rangkaian. [S4] [S5][S6]</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengawasan rangkaian CT adalah fungsi untuk mengenali kondisi tidak normal pada jalur pengukuran sekunder. Alarm kawat putus menunjukkan kemungkinan rangkaian terbuka atau kehilangan arus yang terdeteksi; alarm tersebut bukan diagnosis pasti lokasi kerusakan. Blok operasi adalah logika yang menahan fungsi proteksi dalam kondisi tertentu sesuai rancangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tinjau alarm relay dan rekaman kejadian. Cocokkan arus per fasa dari kanal yang dibandingkan. Periksa diagram terminal, kekencangan sambungan, kontinuitas kabel, dan kondisi blok uji mengikuti prosedur fasilitas. Isolasi dan pengujian rangkaian hanya dilakukan oleh personel berwenang dengan prosedur keselamatan serta perlindungan terhadap bahaya tegangan sekunder CT. Jangan pernah membiarkan sekunder CT terbuka saat primer berarus; gunakan blok uji atau hubungan singkat yang dirancang untuk tujuan tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada satu fasa, sisi pertama membaca 3,0 A dan sisi pembanding membaca 0 A ketika arus beban seharusnya seimbang. Selisih terukur menjadi 3,0 A, tetapi penyebabnya dapat berupa kawat putus, koneksi salah, gangguan input, atau kondisi arus primer yang tidak seimbang. Angka tersebut tidak cukup untuk menentukan tindakan trip tanpa logika relay dan pemeriksaan berwenang. Latihan: susun empat pemeriksaan dokumenter dan elektris untuk menyelidiki alarm kehilangan arus pada satu kanal CT.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas prinsip supervisi dan praktik pemeriksaan aman, bukan instruksi untuk membuka rangkaian CT bertegangan atau mengubah logika relay secara langsung.</p>
<h4>Keterkaitan</h4>
<p>Pengawasan kawat putus melengkapi stabilisasi diferensial dan menjadi pemeriksaan awal sebelum uji injeksi sekunder.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap alarm sebagai gangguan generator, mengabaikan kemungkinan kesalahan polaritas atau terminal, atau membuka sekunder CT tanpa tindakan pengamanan yang disetujui.</p>
</details>

<details><summary><h3>F. Uji Injeksi Sekunder dan Verifikasi Fungsi 87G</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis: memeriksa pengukuran, polaritas, karakteristik pickup dan bias, alarm, serta keluaran trip menggunakan sumber arus uji sekunder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pendekatan terkontrol untuk menguji relay 87G dan rangkaian terkait tanpa menganggap injeksi sekunder sebagai pengganti pengujian primer atau pembuktian seluruh sistem proteksi.</p>
<h4>Poin bahasan</h4>
<p>Uji sekunder dapat memeriksa kanal arus relay, skala, keseimbangan, titik pickup, karakteristik slope, alarm, dan logika keluaran sesuai rencana pengujian. Pengujian dilakukan dengan skema, batas keselamatan, titik isolasi, dan kriteria penerimaan yang disetujui. Setelah pengujian, koneksi dan status proteksi harus dipulihkan serta diverifikasi sebelum unit dikembalikan ke operasi. Prosedur mesin sinkron dan rekomendasi pabrikan tetap menjadi acuan. [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Injeksi sekunder adalah pemberian sinyal arus uji ke masukan sekunder relay. Titik uji adalah kombinasi I_diff dan I_bias yang dipakai untuk memeriksa respons karakteristik. Uji kestabilan memeriksa tidak adanya operasi pada kondisi yang ditetapkan tidak trip; uji operasi memeriksa respons ketika titik uji melampaui ambang yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tinjau diagram, setting yang disetujui, manual relay, dan izin kerja. 2. Pastikan unit serta keluaran trip dikelola menurut prosedur fasilitas. 3. Verifikasi identitas fasa, rasio, polaritas, dan kanal. 4. Injeksi arus seimbang untuk memeriksa nilai ukur dan kestabilan. 5. Terapkan titik uji terencana pada beberapa nilai bias untuk memeriksa pickup dan kedua slope. 6. Uji alarm pengawasan sesuai kemampuan relay. 7. Catat hasil, pulihkan seluruh sambungan, dan verifikasi status sebelum pelepasan izin kerja. Nilai arus dan urutan uji harus ditentukan dari manual serta rencana pengujian setempat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada model ilustratif dual-slope dengan I_pickup = 0,10 A, I_knee = 5,00 A, S₁ = 0,25, dan S₂ = 0,60, titik di daerah pertama pada I_bias = 2,00 A memiliki ambang 0,10 + 0,25 × 2,00 = 0,60 A. Titik uji I_diff = 0,50 A berada di bawah ambang model, sedangkan I_diff = 0,70 A berada di atasnya. Hasil aktual harus dibandingkan dengan toleransi pabrikan. Latihan: untuk parameter yang sama, hitung ambang di I_bias = 6,00 A dan pilih dua titik uji di sekitar ambang untuk memeriksa respons relay.</p>
<h4>Batas Cakupan</h4>
<p>Contoh bukan prosedur lapangan universal. Injeksi sekunder tidak membuktikan rasio dan karakteristik CT primer di seluruh kondisi gangguan; pengujian primer dan pemeriksaan sistem menyeluruh dilakukan bila diwajibkan oleh rencana pemeliharaan.</p>
<h4>Keterkaitan</h4>
<p>Hasil pengujian menutup rangkaian verifikasi prinsip diferensial, pickup, kurva slope ganda, stabilitas, pengawasan kawat putus, dan logika proteksi generator.</p>
<h4>Kesalahan umum</h4>
<p>Menguji dengan setting yang tidak disetujui, mengabaikan status trip dan interlock, tidak memeriksa setiap fasa, menyamakan hasil injeksi sekunder dengan verifikasi CT primer, atau meninggalkan rangkaian dalam kondisi uji.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Proteksi Gangguan Tanah Stator (ANSI 64G/59G) dan Skema Pentanahan Netral</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pentanahan netral HRG dan proteksi gangguan tanah pada generator sinkron turbin uap, hidro, dan diesel, termasuk penggunaan relay proteksi. Pilihan skema dan setelan wajib mengikuti data mesin, sistem, serta rekomendasi pabrikan.</p>

<details>
<summary><h3>A. Dasar Gangguan Tanah Stator dan Pemilihan Skema Pentanahan Netral</h3></summary>
<p><strong>Catatan:</strong> Fokus pada arus gangguan tanah, tegangan netral, dan fungsi HRG pada generator sinkron.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan antara gangguan isolasi stator, pentanahan netral, dan besaran yang digunakan relay untuk mendeteksi gangguan.</p>
<h4>Poin bahasan</h4>
<p>Gangguan tanah stator menghubungkan konduktor belitan ke inti atau rangka yang dibumikan. Besar arusnya dipengaruhi impedansi urutan nol, kapasitansi fasa-ke-tanah, impedansi transformator pentanahan, dan resistor netral. Pada HRG, resistor membatasi arus sehingga gangguan dapat dideteksi dengan dampak termal dan mekanis yang lebih terkendali; nilai desain tetap harus mempertimbangkan arus pengisian kapasitif sistem. Dasar mesin sinkron dan belitan dibahas dalam [S1] dan [S2], sedangkan konteks turbogenerator serta pendinginan dirangkum dalam [S3].</p>
<h4>Definisi &amp; notasi</h4>
<p>HRG adalah pentanahan netral melalui impedansi tinggi, umumnya berupa resistor yang dihubungkan ke netral melalui transformator distribusi. V<sub>LN</sub> adalah tegangan fasa-ke-netral, V<sub>NG</sub> tegangan netral-ke-tanah, I<sub>G</sub> arus gangguan tanah, dan I<sub>NGR</sub> arus pada resistor pentanahan netral.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan dasar pada sistem tiga fasa seimbang, V<sub>LN</sub> = V<sub>LL</sub> / √3. Arus melalui resistor ditentukan oleh I<sub>NGR</sub> = V<sub>sekunder</sub> / R<sub>sekunder</sub>, lalu dirujuk ke sisi primer dengan rasio transformator. Tentukan terlebih dahulu tegangan nominal, rasio transformator, rating waktu resistor, arus kapasitif sistem, dan ambang alarm atau trip. Pastikan arus pembatas desain tidak melampaui sasaran HRG, lazimnya ≤ 5–10 A pada penerapan yang dimaksud, serta cukup untuk operasi relay yang dipilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator 11 kV memiliki tegangan fasa-ke-netral 11.000 / √3 = 6.350,9 V. Jika resistor primer ekuivalen 1.270 Ω, arus resistif nominalnya 6.350,9 / 1.270 = 5,00 A. Nilai ini berada dalam rentang sasaran 5–10 A, tetapi kelayakannya tetap harus diperiksa terhadap arus kapasitif dan rating perangkat. Latihan: untuk generator 6,6 kV dengan resistor primer ekuivalen 1.000 Ω, hitung arus resistif nominal dan tentukan apakah nilainya berada dalam batas sasaran tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada generator sinkron turbin uap, hidro, dan diesel. Nilai resistor, rating waktu, dan metode netral tidak dapat digeneralisasi tanpa data pabrikan dan studi sistem. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Prinsip mesin sinkron dan belitan pada subbab ini menjadi dasar pemilihan transformator pentanahan, pengukuran tegangan urutan nol, serta evaluasi koordinasi relay pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus resistor dengan seluruh arus gangguan tanpa memperhitungkan arus kapasitif; memilih resistor hanya dari tegangan nominal tanpa memeriksa rating waktu; dan menganggap HRG berarti gangguan tanah dapat dibiarkan tanpa alarm atau tindakan proteksi.</p>
</details>

<details>
<summary><h3>B. Transformator Distribusi, Resistor Netral, dan Pengukuran Urutan Nol</h3></summary>
<p><strong>Catatan:</strong> Fokus pada hubungan transformator distribusi, resistor pembatas arus, dan rangkaian ukur relay.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami konfigurasi dasar HRG melalui transformator distribusi serta cara memperoleh sinyal yang dapat digunakan oleh relay proteksi.</p>
<h4>Poin bahasan</h4>
<p>Transformator distribusi menghubungkan netral generator dengan resistor pada sisi sekunder, sehingga rating resistor dan isolasi transformator dapat dipilih sesuai tegangan serta arus yang dirancang. Relay dapat memantau tegangan netral-ke-tanah, arus netral, atau kombinasi besaran tersebut. Polaritas, rasio, pembumian sekunder, dan kemampuan termal perlu diperiksa agar pembacaan tidak keliru. Panduan proteksi generator pada [S4] dan prosedur pengujian mesin pada [S5] memberi konteks bagi pemeriksaan instrumen dan relay; dasar mesin sinkron tersedia pada [S1] dan [S2].</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio transformator dinyatakan sebagai a = V<sub>primer</sub> / V<sub>sekunder</sub>. R<sub>sekunder</sub> adalah resistor pada sisi sekunder, sedangkan I<sub>primer</sub> dan I<sub>sekunder</sub> masing-masing adalah arus pada sisi primer dan sekunder. Komponen urutan nol adalah komponen sefasa pada ketiga fasa yang muncul ketika terdapat jalur kembali melalui netral atau tanah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan transformator ideal, V<sub>sekunder</sub> = V<sub>primer</sub> / a dan I<sub>primer</sub> = I<sub>sekunder</sub> / a. Untuk menentukan resistor sekunder, gunakan R<sub>sekunder</sub> = V<sub>sekunder</sub> / I<sub>sekunder</sub>. Prosedur pemeriksaan mencakup verifikasi rasio dan polaritas transformator, kontinuitas resistor, isolasi terhadap tanah, rating termal, serta pengujian injeksi sekunder pada rangkaian relay. Pemasangan dan pengujian harus mengikuti prosedur keselamatan serta dokumen pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: transformator dengan rasio 6.350 V terhadap 240 V memiliki rasio a = 26,46. Untuk arus primer rancangan 5,00 A, arus sekundernya adalah 5,00 × 26,46 = 132,3 A. Resistor sekunder yang menghasilkan arus tersebut pada 240 V bernilai 240 / 132,3 = 1,81 Ω. Latihan: untuk rasio 6.000 V terhadap 120 V dan sasaran arus primer 4,00 A, hitung rasio transformator, arus sekunder, dan nilai resistor sekunder ideal.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan transformator ideal dan tidak memasukkan toleransi, impedansi bocor, harmonisa, atau batas termal komponen. Desain nyata harus memeriksa semua faktor tersebut. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Besaran dari transformator netral menjadi masukan untuk fungsi tegangan urutan nol 59G dan pemeriksaan rangkaian ukur yang mendukung proteksi gangguan tanah.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rasio arus yang terbalik; mengabaikan rating waktu resistor; tidak memeriksa polaritas; dan melakukan uji injeksi tanpa mengisolasi rangkaian sesuai prosedur keselamatan.</p>
</details>

<details>
<summary><h3>C. Proteksi Tegangan Urutan Nol Fundamental 59G dan Cakupan Sekitar 95 Persen</h3></summary>
<p><strong>Catatan:</strong> Fokus pada deteksi gangguan tanah stator dengan tegangan netral atau tegangan urutan nol fundamental.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi 59G dan alasan proteksi berbasis tegangan fundamental umumnya tidak mencakup seluruh belitan stator hingga netral.</p>
<h4>Poin bahasan</h4>
<p>Fungsi 59G mendeteksi tegangan urutan nol atau tegangan netral yang timbul saat terjadi gangguan tanah. Gangguan pada bagian belitan yang dekat terminal dapat menghasilkan sinyal yang jelas, sedangkan gangguan dekat netral dapat menghasilkan tegangan fundamental yang terlalu kecil untuk melewati ambang relay. Karena itu, cakupan proteksi konvensional sering dinyatakan sekitar 95 persen, bergantung pada setelan, tegangan operasi, dan karakteristik mesin; angka tersebut bukan jaminan universal. Prinsip mesin sinkron dirujuk pada [S1] dan [S2], sedangkan penerapan proteksi generator dan pengujian dirujuk pada [S4] dan [S5].</p>
<h4>Definisi &amp; notasi</h4>
<p>V<sub>0</sub> adalah tegangan urutan nol, V<sub>N</sub> adalah tegangan netral-ke-tanah, dan V<sub>set</sub> adalah ambang operasi relay. 59G adalah fungsi proteksi tegangan lebih yang diterapkan untuk mendeteksi kondisi gangguan tanah generator. Cakupan adalah proporsi panjang atau fraksi belitan yang dapat dideteksi menurut kriteria setelan dan model gangguan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk gangguan di posisi x sebagai fraksi panjang belitan dari netral, pendekatan sederhana tegangan fundamental yang terukur adalah V<sub>ukur</sub> ≈ x × V<sub>LN</sub>, dengan asumsi distribusi tegangan linier dan mengabaikan efek kapasitif serta konfigurasi rangkaian. Batas deteksi ideal diperoleh dari x<sub>min</sub> ≈ V<sub>set</sub> / V<sub>LN</sub>, sehingga cakupan ideal ≈ 1 − x<sub>min</sub>. Setelan aktual harus ditentukan melalui studi koordinasi, toleransi instrumen, kondisi operasi, dan uji pabrikan; jangan menganggap pendekatan linier sebagai model final.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk generator 11 kV, V<sub>LN</sub> ≈ 6.350,9 V. Jika ambang ekuivalen primer relay 317,5 V, maka x<sub>min</sub> ≈ 317,5 / 6.350,9 = 0,0500 atau 5,00 persen panjang belitan dari netral. Cakupan idealnya sekitar 95,00 persen. Latihan: generator 13,8 kV memiliki ambang ekuivalen primer 400 V. Dengan pendekatan linier, hitung x<sub>min</sub> dan cakupan ideal proteksi fundamental.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini hanya ilustrasi pendekatan fundamental dan tidak memodelkan transien, kopling kapasitif, bentuk belitan, atau akurasi transformator ukur. Fungsi 59G sendiri tidak membuktikan bahwa seluruh belitan terlindungi. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Keterbatasan deteksi dekat netral mendorong penggunaan metode tambahan, seperti injeksi subharmonik 20 Hz, untuk memperluas cakupan gangguan tanah stator.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim cakupan 100 persen dari fungsi 59G fundamental; menerapkan setelan dari generator lain tanpa studi; dan mengabaikan tegangan operasi minimum atau gangguan pada bagian belitan dekat netral.</p>
</details>

<details>
<summary><h3>D. Injeksi Subharmonik 20 Hz untuk Proteksi Gangguan Tanah Stator 100 Persen</h3></summary>
<p><strong>Catatan:</strong> Fokus pada prinsip injeksi sinyal subharmonik dan batas penerapan klaim cakupan 100 persen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana sistem injeksi subharmonik dapat mendeteksi gangguan tanah pada bagian belitan yang kurang terjangkau oleh proteksi fundamental.</p>
<h4>Poin bahasan</h4>
<p>Sistem injeksi subharmonik memasukkan sinyal tegangan berfrekuensi rendah, lazimnya 20 Hz, ke rangkaian netral dan memantau respons yang berubah ketika terjadi gangguan tanah. Karena prinsip pengukuran tidak hanya mengandalkan tegangan fundamental yang sebanding dengan posisi gangguan pada belitan, metode ini dapat dirancang untuk mencakup bagian belitan dekat netral. Sebutan 100 persen berarti seluruh zona belitan yang ditentukan dapat dipantau menurut desain, pengujian, dan kondisi operasi sistem; bukan jaminan tanpa syarat. Pemilihan relay dan pengujian harus mengikuti rekomendasi pabrikan serta prosedur yang sesuai, dengan konteks proteksi dan pengujian dari [S4] dan [S5], serta konteks mesin dari [S1] dan [S2].</p>
<h4>Definisi &amp; notasi</h4>
<p>f<sub>inj</sub> adalah frekuensi injeksi, ditetapkan 20 Hz pada contoh bab ini. Z<sub>inj</sub> adalah impedansi yang terlihat oleh sumber injeksi, sedangkan I<sub>inj</sub> adalah arus respons pada frekuensi tersebut. Sistem memantau perubahan besaran injeksi atau responsnya untuk mengenali jalur gangguan tanah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungan dasar arus injeksi adalah I<sub>inj</sub> = V<sub>inj</sub> / Z<sub>inj</sub>. Untuk kapasitor ideal, besar reaktansinya X<sub>C</sub> = 1 / (2πfC); pada 20 Hz, X<sub>C</sub> = 1 / (40πC). Prosedur penerapan mencakup verifikasi kompatibilitas dengan rangkaian netral dan sistem eksitasi, pemeriksaan batas amplitudo injeksi, penetapan ambang alarm atau trip, serta uji fungsi dengan perangkat yang disetujui pabrikan. Hindari perubahan sambungan saat generator beroperasi kecuali prosedur pabrikan secara eksplisit mengizinkannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika kapasitansi efektif yang dianalisis sebesar 1,00 μF, reaktansi kapasitor ideal pada 20 Hz adalah 1 / (2π × 20 × 1,00 × 10<sup>−6</sup>) = 7.957,7 Ω. Untuk tegangan injeksi 10 V, arus ideal melalui kapasitansi itu adalah 10 / 7.957,7 = 1,26 mA. Nilai aktual dipengaruhi impedansi rangkaian dan konfigurasi sistem. Latihan: hitung reaktansi ideal pada 20 Hz dan arusnya untuk kapasitansi 2,00 μF dengan tegangan injeksi 8,00 V.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan 100 persen adalah sasaran desain sistem proteksi tertentu, bukan klaim universal untuk semua relay atau konfigurasi generator. Kelayakan harus dikonfirmasi melalui dokumentasi pabrikan, studi, dan uji penerimaan. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Metode ini melengkapi proteksi 59G fundamental, khususnya untuk mengatasi zona dekat netral yang mungkin tidak terdeteksi oleh tegangan urutan nol fundamental.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap frekuensi injeksi 20 Hz otomatis menjamin cakupan penuh; mengabaikan kompatibilitas rangkaian netral; dan menetapkan ambang hanya dari satu pengukuran tanpa uji fungsi sistem.</p>
</details>

<details>
<summary><h3>E. Proteksi Gangguan Tanah Rotor 64R dan Koordinasi dengan Proteksi Stator</h3></summary>
<p><strong>Catatan:</strong> Fokus pada fungsi 64R untuk mendeteksi gangguan tanah pada rangkaian medan rotor dan membedakannya dari proteksi stator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan prinsip deteksi gangguan tanah rotor, dampak potensial gangguan kedua, dan hubungan operasionalnya dengan proteksi stator.</p>
<h4>Poin bahasan</h4>
<p>Rangkaian medan rotor pada generator sinkron umumnya tidak ditanahkan pada satu titik sehingga satu gangguan tanah dapat menghasilkan arus kecil atau tidak segera menimbulkan arus gangguan besar. Namun, gangguan kedua pada titik berbeda dapat membentuk jalur arus yang berbahaya dan berpotensi merusak rotor. Fungsi 64R memantau isolasi rangkaian medan terhadap tanah menggunakan metode yang sesuai dengan desain eksitasi. Penanganan gangguan harus mengikuti logika alarm atau trip yang disetujui pabrikan. Dasar mesin sinkron dirujuk pada [S1] dan [S2]; konteks proteksi dan pengujian generator dirujuk pada [S4] dan [S5].</p>
<h4>Definisi &amp; notasi</h4>
<p>64R adalah fungsi proteksi gangguan tanah rotor. R<sub>f</sub> adalah resistansi isolasi medan-ke-tanah yang terukur, dan R<sub>set</sub> adalah ambang yang ditetapkan perangkat atau pabrikan. Fungsi 64R berbeda dari 64G atau 59G, yang berfokus pada gangguan tanah stator.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk metode injeksi tegangan uji yang sederhana, resistansi ekuivalen dapat diperkirakan dengan R<sub>f</sub> = V<sub>uji</sub> / I<sub>uji</sub>, selama konfigurasi pengukuran dan jalur arus diketahui. Dalam praktik, perangkat 64R dapat menggunakan rangkaian ukur khusus, sehingga prosedur pabrikan harus diikuti. Verifikasi jenis sistem eksitasi, alarm atau trip yang ditetapkan, kondisi operasi yang diizinkan untuk pengujian, serta kesesuaian pembacaan terhadap catatan pemeliharaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: perangkat uji menghasilkan tegangan efektif 50 V dan mengukur arus 0,50 mA pada rangkaian yang telah diisolasi sesuai prosedur. Resistansi ekuivalennya adalah 50 / 0,00050 = 100.000 Ω atau 100 kΩ. Angka ini adalah hasil ukur ilustratif, bukan ambang penerimaan universal. Latihan: jika tegangan uji 24 V dan arus terukur 0,20 mA, hitung resistansi ekuivalen dan jelaskan mengapa hasilnya harus dibandingkan dengan ambang pabrikan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan tidak menetapkan ambang resistansi 64R atau urutan trip universal. Metode ukur bergantung pada sistem eksitasi dan perangkat proteksi. Bab ini tetap terbatas pada generator sinkron turbin uap, hidro, dan diesel; PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>64R melindungi rangkaian medan rotor, sedangkan proteksi HRG, 59G, dan injeksi 20 Hz pada subbab sebelumnya berfokus pada belitan stator. Keduanya perlu dikoordinasikan dalam skema alarm, trip, dan pencatatan gangguan generator.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu gangguan tanah rotor selalu tidak berbahaya; menyamakan fungsi 64R dengan 64G; menguji rangkaian medan tanpa mengikuti prosedur pabrikan; dan menerapkan nilai ambang generik tanpa memeriksa sistem eksitasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Proteksi Arus Balik (ANSI 32), Kehilangan Medan (ANSI 40), dan Ketidakseimbangan (ANSI 46)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum koordinasi proteksi abnormalitas operasi generator sinkron skala besar yang digerakkan turbin uap, turbin air, atau mesin diesel. Setelan akhir harus mengikuti data pabrikan, studi sistem, kemampuan termal generator, dan kebijakan operasi pembangkit. PLTG berada di luar cakupan.</p>

<details>
<summary><h3>A. Dasar koordinasi proteksi abnormalitas operasi generator</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemilihan data masukan, relai, dan urutan tindakan proteksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan kerangka koordinasi ANSI 32, ANSI 40, dan ANSI 46 dengan mempertimbangkan rating MW/MVA, penggerak mula, sistem eksitasi, dan pendinginan.</p>
<h4>Poin bahasan</h4>
<p>Bedakan proteksi abnormalitas operasi dari proteksi gangguan internal generator. Kumpulkan data rating, kurva kapabilitas, batas arus urutan negatif, data eksitasi, karakteristik penggerak mula, dan rasio transformator instrumen. Pendinginan H2 atau H2O memengaruhi rating dan batas termal, sehingga setelan tidak boleh dipindahkan antarunit tanpa verifikasi. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p>MW menyatakan daya aktif; MVA menyatakan daya semu; pu menyatakan nilai per unit terhadap basis yang dipilih. ANSI 32 mengukur arah dan besar daya aktif, ANSI 40 mendeteksi kehilangan medan berdasarkan impedansi yang terlihat relai, dan ANSI 46 mendeteksi arus urutan negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan basis arus tiga fasa: I<sub>base</sub> = S<sub>base</sub> ÷ (√3 × V<sub>LL</sub>). Verifikasi polaritas CT dan VT, rasio, urutan fasa, serta arah positif daya sebelum menguji fungsi proteksi. Koordinasikan alarm, penundaan waktu, trip pemutus generator, dan tindakan pengurangan eksitasi sesuai rancangan unit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator 500 MVA, 20 kV memiliki arus basis sebesar 500.000.000 ÷ (√3 × 20.000) = 14.434 A, dibulatkan ke ampere terdekat. Angka ini menjadi basis pemeriksaan arus relai, bukan setelan trip dengan sendirinya.</p>
<p>Latihan: Generator 300 MVA, 15 kV memakai CT 15.000:5. Hitung arus primer basis dan arus sekundernya pada beban basis.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada generator sinkron pembangkit uap, hidro, dan diesel, rating MW/MVA, pendinginan H2/H2O, dan relai proteksi. Tidak mencakup PLTG atau rancangan proteksi lengkap seluruh sistem pembangkit.</p>
<h4>Keterkaitan</h4>
<p>Data dasar pada subbab ini menjadi masukan untuk setelan daya balik pada subbab B, karakteristik kehilangan medan pada subbab C, dan batas termal urutan negatif pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rating MW sebagai basis arus, mengabaikan polaritas CT/VT, menyamakan rating unit dengan batas termal rotor, atau menyalin setelan dari generator lain tanpa meninjau desain dan pendinginannya.</p>
</details>

<details>
<summary><h3>B. Daya balik ANSI 32 dan pengaruh jenis penggerak mula</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada daya impor saat torsi mekanis penggerak mula hilang atau turun drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan dasar pemilihan setelan daya balik dan penundaan waktu untuk generator turbin uap, hidro, dan diesel.</p>
<h4>Poin bahasan</h4>
<p>Saat masukan mekanis hilang, generator dapat menyerap daya aktif dari jaringan dan beroperasi sebagai motor. Ambang daya balik dipengaruhi rugi mekanis, kondisi katup atau aliran air, sistem bahan bakar, serta konfigurasi kopling. Nilai persentase daya balik harus ditentukan dari data pabrikan dan uji unit; angka tipikal hanya layak menjadi titik awal studi, bukan setelan universal. [S1] [S2] [S4]</p>
<h4>Definisi &amp; notasi</h4>
<p>P<sub>rev</sub> adalah daya aktif yang mengalir dari jaringan menuju generator. P<sub>n</sub> adalah daya aktif nominal. Relai ANSI 32 dapat memakai arah daya dan ambang pickup, dengan penundaan waktu untuk menghindari operasi akibat ayunan daya atau transien.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase daya balik = 100 × |P<sub>rev</sub>| ÷ P<sub>n</sub>. Tentukan ambang dari rugi penggerak mula dan rekomendasi pabrikan, lalu pilih waktu tunda berdasarkan risiko kerusakan dan kebutuhan koordinasi. Periksa arah daya pada pengujian sekunder dan konfirmasi melalui uji operasi yang disetujui.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ilustratif: turbin uap 500 MW dengan pickup 1% P<sub>n</sub> memiliki ambang 5 MW. Untuk unit hidro 200 MW dengan pickup ilustratif 0,5%, ambangnya 1 MW. Angka tersebut bukan rekomendasi setelan; nilai aktual wajib dikonfirmasi dengan pabrikan. Pada unit diesel, rugi mesin dan kebutuhan mencegah motoring dapat menghasilkan ambang berbeda.</p>
<p>Latihan: Unit diesel 80 MW memiliki pickup yang disetujui sebesar 2,4 MW. Hitung persentase pickup terhadap daya nominal dan jelaskan mengapa angka itu tidak dapat langsung diterapkan ke unit diesel lain.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan setelan pabrikan untuk kelompok penggerak mula tertentu dan tidak membahas urutan start, sinkronisasi, atau proteksi bahan bakar secara terperinci.</p>
<h4>Keterkaitan</h4>
<p>ANSI 32 perlu dikoordinasikan dengan logika trip penggerak mula dan pemutus generator. Pemisahan dari ANSI 40 dan ANSI 46 membantu mengidentifikasi penyebab operasi yang berbeda.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu ambang daya balik berlaku untuk semua turbin uap, hidro, dan diesel; mengabaikan waktu tunda; atau menetapkan arah daya tanpa memastikan polaritas dan konfigurasi VT/CT.</p>
</details>

<details>
<summary><h3>C. Kehilangan medan ANSI 40 dan karakteristik mho offset</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada impedansi yang terlihat relai dan penggunaan karakteristik mho offset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami bagaimana relai ANSI 40 mengenali kehilangan eksitasi dan bagaimana zona impedansi ditinjau terhadap batas operasi generator.</p>
<h4>Poin bahasan</h4>
<p>Kehilangan medan dapat menyebabkan operasi tidak stabil, pemanasan rotor, dan penyerapan daya reaktif dari jaringan. Relai kehilangan medan lazim memakai karakteristik impedansi mho offset yang ditampilkan pada bidang R-X. Jumlah zona, offset, diameter, dan penundaan waktu harus dikoordinasikan dengan kurva kapabilitas, batas stabilitas, serta konfigurasi sistem. [S1] [S2] [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Z<sub>app</sub> adalah impedansi tampak pada terminal relai, R adalah komponen resistif, dan X adalah komponen reaktif. Karakteristik mho offset berupa lingkaran pada bidang R-X dengan pusat bergeser dari titik asal; masuknya lintasan impedansi ke zona yang disetel dapat memicu pickup sesuai logika dan waktu tunda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kondisi tiga fasa seimbang, Z<sub>app</sub> dapat diperkirakan dari V<sub>LL</sub>² ÷ S<sub>3φ</sub>, dengan konvensi satuan yang konsisten. Dalam praktik, elemen relai menggunakan besaran tegangan dan arus sesuai algoritma pabrikan. Prosedur: periksa basis impedansi, rasio VT/CT, koneksi, kurva kapabilitas, rentang impedansi stabilitas, lalu uji lingkaran karakteristik dan penundaan waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: generator 500 MVA, 20 kV memiliki impedansi basis tiga fasa sebesar 20² ÷ 500 = 0,8 Ω pada basis sisi primer. Nilai ini hanya basis konversi; bukan ukuran lingkaran mho yang dapat dipakai sebagai setelan tanpa data reaktansi dan studi sistem.</p>
<p>Latihan: Generator 250 MVA, 15 kV memiliki impedansi basis berapa dalam ohm? Sebutkan dua data tambahan yang diperlukan sebelum menentukan karakteristik mho offset.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memberikan dimensi zona mho universal, tidak menggantikan kurva kapabilitas pabrikan, dan tidak membahas seluruh skema eksitasi atau stabilitas sistem.</p>
<h4>Keterkaitan</h4>
<p>ANSI 40 dapat beroperasi bersamaan dengan gangguan tegangan atau osilasi sistem. Koordinasi waktu dan zona mencegah operasi yang tidak diinginkan saat gangguan eksternal atau ayunan daya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan impedansi basis sebagai setelan relai, mengabaikan rasio VT/CT, salah membaca arah sumbu R-X, atau menyetel zona tanpa memeriksa stabilitas dan kemampuan reaktif generator.</p>
</details>

<details>
<summary><h3>D. Ketidakseimbangan ANSI 46 dan kurva I₂²t</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada arus urutan negatif dan koordinasi batas pemanasan rotor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pemantauan arus urutan negatif dan penerapan kurva termal I₂²t untuk melindungi rotor generator.</p>
<h4>Poin bahasan</h4>
<p>Ketidakseimbangan tegangan atau beban menghasilkan arus urutan negatif I₂. Medan putar urutan negatif bergerak berlawanan arah terhadap rotor dan menginduksi arus yang dapat meningkatkan pemanasan rotor. Relai ANSI 46 menggunakan pengukuran I₂ dan karakteristik alarm atau trip yang dikoordinasikan dengan kemampuan termal pabrikan. [S1] [S2] [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>I₂ adalah arus urutan negatif dalam ampere atau pu. K adalah konstanta kemampuan termal mesin dalam satuan yang ditetapkan pabrikan. Kurva I₂²t membatasi akumulasi pemanasan; kurva aktual dapat memakai model termal dan memori beban relai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk arus urutan negatif konstan, hubungan dasar waktu kemampuan adalah t = K ÷ I₂², dengan I₂ dinyatakan dalam pu sesuai definisi K. Verifikasi basis arus, konstanta K, batas kontinu, reset termal, serta karakteristik waktu relai dari dokumen mesin. Koordinasikan alarm, trip, dan proteksi gangguan tak seimbang di sisi sistem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh matematis: jika sebuah mesin memiliki K = 10 dan arus urutan negatif 0,5 pu, waktu batas ideal dari hubungan sederhana adalah 10 ÷ 0,5² = 40 detik. Nilai K pada contoh ini bersifat ilustratif dan tidak boleh dianggap berlaku untuk generator tertentu.</p>
<p>Latihan: Dengan K = 12 dan I₂ = 0,4 pu, hitung waktu dari hubungan I₂²t sederhana. Jelaskan mengapa hasil hitung tetap harus dibandingkan dengan kurva pabrikan dan model termal relai.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan konstanta K atau batas arus kontinu untuk kelas generator tertentu. Nilai itu bergantung pada rancangan rotor, rating, pendinginan, dan spesifikasi pabrikan.</p>
<h4>Keterkaitan</h4>
<p>ANSI 46 melengkapi proteksi gangguan eksternal tak seimbang dan dapat berkoordinasi dengan proteksi transformator serta jaringan. Data pendinginan H2/H2O dan rating mesin harus dicatat dalam studi koordinasi.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arus fasa terbesar sebagai pengganti I₂, mencampur basis arus primer dan pu, menganggap satu nilai K berlaku untuk semua generator, atau mengabaikan akumulasi termal sebelum reset.</p>
</details>

<details>
<summary><h3>E. Koordinasi akhir, pengujian, dan dokumentasi setelan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada validasi setelan dan keterlacakan keputusan proteksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghasilkan proses validasi terpadu agar ANSI 32, ANSI 40, dan ANSI 46 bekerja selektif sesuai kondisi unit dan sistem.</p>
<h4>Poin bahasan</h4>
<p>Dokumentasikan sumber data mesin, rasio instrumen, basis MW/MVA, batas operasi, setelan pickup, waktu tunda, logika trip, dan hasil uji. Uji fungsi relai mengikuti prosedur yang disetujui, dengan perhatian pada keselamatan dan pemulihan konfigurasi. Prosedur pengujian mesin sinkron dan rujukan proteksi membantu memastikan hasil dapat ditelusuri, tetapi tidak menggantikan petunjuk pabrikan relai atau generator. [S3] [S4] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Pickup adalah ambang operasi elemen relai. Waktu tunda adalah interval yang disetel sebelum tindakan keluaran. Uji sekunder memeriksa relai dengan injeksi sinyal pada sisi sekunder; uji primer mencakup rangkaian pengukuran primer sesuai prosedur yang berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun matriks koordinasi yang memuat fungsi, kondisi operasi, besaran ukur, pickup, waktu tunda, keluaran, dan pihak yang menyetujui. Validasi hasil perhitungan, konfigurasi relai, polaritas, komunikasi, dan trip matrix. Simpan berkas setelan, versi firmware, laporan uji, serta persetujuan perubahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada generator 400 MW, pickup ANSI 32 sebesar 1,5% daya nominal setara dengan 0,015 × 400 = 6 MW. Jika uji menunjukkan arah ukur terbalik, setelan tidak boleh diterima sebelum polaritas dan logika arah diperbaiki serta diuji ulang.</p>
<p>Latihan: Buat daftar empat data yang harus dicatat untuk menyetujui perubahan waktu tunda ANSI 46, lalu jelaskan urutan pemeriksaan setelah perubahan diterapkan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak memberi prosedur kerja bertegangan atau setelan siap pakai. Pengujian dan perubahan konfigurasi harus dilakukan personel kompeten sesuai prosedur keselamatan, dokumen pabrikan, dan aturan pemilik instalasi.</p>
<h4>Keterkaitan</h4>
<p>Validasi akhir menggabungkan basis dan instrumentasi subbab A, arah daya subbab B, impedansi serta stabilitas subbab C, dan batas termal urutan negatif subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah setelan tanpa studi dan persetujuan, tidak menyimpan versi konfigurasi, menguji pickup tanpa memeriksa keluaran trip, atau mengabaikan kondisi pendinginan dan rating yang tercantum pada data generator.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Proteksi Over/Under-Voltage (59/27), Over/Under-Frequency (81O/81U), dan Overexcitation (24)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip pengukuran, koordinasi, dan penerapan proteksi tegangan, frekuensi, V/Hz, serta dead-machine pada generator sinkron turbin uap, hidro, dan diesel. Ambang operasi dan waktu tunda harus mengikuti data pabrikan, studi sistem, serta aturan interkoneksi yang berlaku.</p>

<details><summary><h3>A. Proteksi Tegangan Lebih dan Tegangan Kurang (59/27)</h3></summary>
<p><strong>Catatan:</strong> Bahas pengukuran tegangan generator, fungsi relai 59 dan 27, serta dampak operasi di luar rentang tegangan yang diizinkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana relai 59 mendeteksi tegangan lebih dan relai 27 mendeteksi tegangan kurang, termasuk faktor yang memengaruhi setelan serta koordinasinya dengan kendali eksitasi dan proteksi sistem.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relai mengukur tegangan dari transformator tegangan atau sumber pengukuran yang dirancang untuk proteksi; pemilihan tegangan fasa-fasa atau fasa-netral mengikuti konfigurasi dan diagram proteksi.</li>
<li>Tegangan lebih dapat meningkatkan tekanan listrik pada isolasi dan menambah fluks magnetik bila frekuensi tidak berubah. Tegangan kurang dapat mengganggu stabilitas operasi, beban bantu, dan kemampuan transfer daya.</li>
<li>Karakteristik relai dapat berupa ambang bertingkat atau kurva waktu terbalik. Ambang dan tunda perlu dikoordinasikan dengan pengatur tegangan otomatis, kebutuhan operasi, serta persyaratan jaringan.</li>
<li>Setelan harus memperhitungkan tegangan nominal, rasio transformator tegangan, akurasi pengukuran, kondisi transien, dan batas peralatan. [S1] [S2]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>59 adalah nomor fungsi ANSI untuk relai tegangan lebih; 27 adalah nomor fungsi ANSI untuk relai tegangan kurang. V adalah tegangan yang diukur, Vn adalah tegangan nominal pada titik ukur, dan Vpu adalah tegangan per-unit, yaitu V dibagi Vn.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Vpu = V/Vn. Verifikasi rasio dan polaritas transformator tegangan, lalu bandingkan nilai terukur dengan ambang 59 atau 27. Tentukan waktu tunda dan logika trip berdasarkan studi koordinasi, batas pabrikan, serta perilaku tegangan saat start, sinkronisasi, dan gangguan jaringan. Uji pengukuran dan keluaran trip dengan prosedur commissioning yang disetujui.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk generator dengan tegangan nominal 13,8 kV, ambang ilustratif 59 sebesar 1,10 pu setara dengan 13,8 × 1,10 = 15,18 kV. Angka tersebut hanya contoh hitung, bukan setelan rekomendasi. Jika tegangan turun ke 0,90 pu, nilai terukurnya adalah 13,8 × 0,90 = 12,42 kV.</p>
<p><strong>Latihan:</strong> Generator 11 kV memiliki tegangan terukur 9,90 kV. Hitung Vpu dan tentukan apakah nilai itu berada di bawah ambang 27 ilustratif sebesar 0,92 pu.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan ambang universal, tidak membahas desain rinci transformator tegangan, dan tidak menggantikan studi koordinasi proteksi atau ketentuan interkoneksi.</p>
<h4>Keterkaitan</h4>
<p>Proteksi 59 dan 27 berkaitan dengan pengaturan eksitasi, proteksi V/Hz 24, proteksi frekuensi 81, serta logika dead-machine yang dapat memakai tegangan rendah sebagai salah satu syarat pengenalan kondisi.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap nilai setelan satu unit generator dapat diterapkan ke unit lain tanpa memeriksa data pabrikan dan sistem.</li>
<li>Mengabaikan rasio transformator tegangan atau memilih besaran ukur yang tidak sesuai diagram proteksi.</li>
<li>Menyetel tunda tanpa menilai koordinasi dengan pengatur tegangan dan kebutuhan stabilitas sistem.</li>
</ul>
</details>

<details><summary><h3>B. Proteksi Frekuensi Lebih dan Frekuensi Kurang (81O/81U)</h3></summary>
<p><strong>Catatan:</strong> Hubungkan frekuensi listrik dengan kecepatan rotor dan batas mekanis bilah turbin; kurva operasi harus bersumber dari pabrikan penggerak mula.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi 81O dan 81U, pengaruh perubahan frekuensi terhadap kecepatan mesin sinkron, serta perlunya membatasi waktu operasi berdasarkan kurva turbin atau penggerak mula.</p>
<h4>Poin bahasan</h4>
<ul>
<li>81O mendeteksi frekuensi lebih dan 81U mendeteksi frekuensi kurang. Pengukuran umumnya berasal dari tegangan generator atau sumber tegangan yang ditetapkan dalam rancangan proteksi.</li>
<li>Kecepatan sinkron n dalam putaran per menit = 120f/P, dengan f dalam hertz dan P jumlah kutub. Penyimpangan frekuensi mengubah kecepatan rotor dan dapat memengaruhi tegangan, beban, serta kondisi mekanis.</li>
<li>Bilah turbin uap memiliki batas operasi terhadap frekuensi dan lama paparan; batas tersebut bergantung pada rancangan bilah, tingkat tekanan, dan data pabrikan. Unit hidro dan diesel memiliki batas penggerak mula serta persyaratan sistem yang berbeda.</li>
<li>Setelan 81O/81U dan karakteristik waktu harus dikoordinasikan dengan kurva kemampuan turbin atau penggerak mula, batas generator, pelepasan beban, dan persyaratan jaringan. [S3] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>f adalah frekuensi listrik dalam hertz; P adalah jumlah kutub; n adalah kecepatan sinkron dalam putaran per menit. Kurva frekuensi-waktu menunjukkan rentang frekuensi dan lama operasi yang diizinkan oleh pabrikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan n = 120f/P untuk memeriksa hubungan frekuensi dan kecepatan sinkron. Ambil kurva frekuensi-waktu dari dokumentasi unit, kemudian bandingkan dengan karakteristik trip relai. Periksa tahapan pickup, waktu tunda, logika pelepasan beban, serta respons terhadap perubahan frekuensi cepat dan lambat. Jangan mengganti kurva pabrikan dengan ambang generik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem 60 Hz, generator empat kutub memiliki kecepatan nominal 120 × 60/4 = 1.800 putaran per menit. Saat frekuensi turun ke 57 Hz, kecepatan sinkronnya menjadi 120 × 57/4 = 1.710 putaran per menit, menghasilkan deviasi kecepatan Δn = 1.800 − 1.710 = 90 putaran per menit (−5,0%). Perhitungan ini tidak menetapkan durasi operasi yang aman; durasi harus diperiksa pada kurva pabrikan turbin atau penggerak mula.</p>
<p><strong>Latihan:</strong> Hitung kecepatan sinkron generator hidro 16 kutub pada 60 Hz. Selanjutnya, jelaskan data pabrikan yang diperlukan sebelum menetapkan waktu trip 81U.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak memberikan kurva batas frekuensi generik untuk bilah turbin uap, hidro, atau diesel. Kurva aktual dan evaluasi tegangan mekanis berada di luar perhitungan dasar relai.</p>
<h4>Keterkaitan</h4>
<p>81O dan 81U terkait dengan pengaturan kecepatan penggerak mula, pelepasan beban, proteksi tegangan 59/27, dan proteksi V/Hz 24 karena perubahan frekuensi dapat mengubah rasio V/f.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap semua turbin uap memiliki batas frekuensi-waktu yang sama.</li>
<li>Menggunakan batas mekanis turbin sebagai satu-satunya pertimbangan tanpa memeriksa batas generator dan persyaratan jaringan.</li>
<li>Mengabaikan jumlah kutub saat menghubungkan frekuensi dengan kecepatan sinkron.</li>
</ul>
</details>

<details><summary><h3>C. Proteksi Overexcitation V/Hz (ANSI 24)</h3></summary>
<p><strong>Catatan:</strong> Fokus pada rasio tegangan terhadap frekuensi sebagai indikator fluks dan risiko saturasi inti stator generator serta inti GSU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prinsip proteksi ANSI 24, cara menghitung besaran V/Hz per-unit, serta cara mengoordinasikan karakteristik relai dengan batas generator dan transformator penaik tegangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk frekuensi yang berubah, tegangan tinggi relatif terhadap frekuensi dapat menaikkan fluks inti dan mendorong saturasi. Kondisi ini dapat menambah arus eksitasi, pemanasan, dan rugi-rugi.</li>
<li>ANSI 24 mengawasi rasio V/f. Evaluasi mencakup batas yang berlaku untuk generator dan GSU, karena rating, material, rancangan, serta pendinginan dapat menghasilkan kemampuan V/Hz yang berbeda.</li>
<li>Relai dapat memakai kurva waktu terbalik dan/atau elemen waktu tetap. Kurva harus dikoordinasikan dengan kemampuan peralatan, data pengujian, serta batas pabrikan; satu ambang tidak mewakili semua unit.</li>
<li>Pengawasan rasio V/Hz melengkapi, bukan menggantikan, proteksi tegangan lebih dan frekuensi. [S1] [S2] [S3]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>V adalah tegangan yang diukur dan f adalah frekuensi terukur. Vn dan fn adalah tegangan serta frekuensi nominal. Rasio V/Hz per-unit dapat dinyatakan sebagai (V/Vn)/(f/fn). ANSI 24 adalah fungsi proteksi overexcitation atau pengawasan V/Hz.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Rpu = (V/Vn)/(f/fn). Bandingkan Rpu dengan karakteristik kemampuan V/Hz generator dan GSU yang berlaku. Identifikasi transformator tegangan serta titik pengukuran, lalu tentukan kurva, pickup, dan tunda berdasarkan studi koordinasi. Verifikasi operasi relai dengan injeksi sekunder dan pastikan logika trip serta alarm sesuai rancangan proteksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika generator beroperasi pada 1,05 pu tegangan dan 0,95 pu frekuensi, Rpu = 1,05/0,95 = 1,1053 pu, atau sekitar 110,53 persen dari rasio nominal. Nilai ini menunjukkan tingkat V/Hz relatif, tetapi keputusan alarm atau trip harus mengikuti kurva kemampuan generator dan GSU.</p>
<p><strong>Latihan:</strong> Hitung Rpu saat tegangan 1,02 pu dan frekuensi 0,98 pu. Sebutkan dokumen yang harus diperiksa sebelum menyimpulkan apakah keadaan tersebut berada dalam batas operasi.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan kemampuan V/Hz universal dan tidak menghitung saturasi rinci dari geometri atau kurva magnetisasi inti. Validasi akhir memerlukan data pabrikan untuk generator dan GSU.</p>
<h4>Keterkaitan</h4>
<p>ANSI 24 terkait erat dengan fungsi 59 dan 81, pengatur eksitasi, rating generator dalam MW dan MVA, serta rancangan pendinginan seperti H2 atau H2O yang memengaruhi batas termal peralatan.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menghitung V/f tanpa menormalkan tegangan dan frekuensi terhadap nilai nominal yang konsisten.</li>
<li>Menganggap rasio di bawah satu sebagai bukti bahwa seluruh kondisi operasi aman.</li>
<li>Menerapkan kurva generator ke GSU tanpa memeriksa kemampuan transformator dan koordinasi sistem.</li>
</ul>
</details>

<details><summary><h3>D. Proteksi Dead-Machine dan Inadvertent Energization (50/27)</h3></summary>
<p><strong>Catatan:</strong> Bahas skema logika yang mencegah generator yang tidak berputar atau belum siap mengalami energisasi tak disengaja melalui pemutus generator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penggunaan kombinasi deteksi arus lebih 50 dan tegangan kurang 27 untuk mengenali kondisi energisasi tak disengaja pada generator yang seharusnya mati atau belum siap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>50 adalah fungsi arus lebih tanpa waktu tunda yang disengaja, sedangkan 27 mendeteksi tegangan kurang. Istilah 50/27 pada skema ini merujuk pada kombinasi logika; bukan satu nomor fungsi ANSI tunggal.</li>
<li>Penutupan pemutus ke generator yang diam dapat menyebabkan arus induksi tinggi dan pemanasan. Logika proteksi menggabungkan status pemutus, indikasi tegangan rendah, arus, serta kondisi operasi sesuai rancangan unit.</li>
<li>Rancangan harus membedakan energisasi tak disengaja dari kondisi yang memang diizinkan, seperti tahapan start dan pengujian. Koordinasi dengan interlock, proteksi eksitasi, dan proteksi generator lain diperlukan.</li>
<li>Penentuan ambang dan logika mengikuti diagram proteksi, data mesin, serta prosedur pabrikan. [S4] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>50 adalah fungsi relai arus lebih tanpa tunda yang disengaja; 27 adalah fungsi relai tegangan kurang. Dead-machine adalah keadaan unit yang tidak beroperasi atau belum siap menghasilkan tegangan dan daya sesuai kondisi yang ditetapkan oleh logika unit. Inadvertent energization adalah pemberian tegangan tak disengaja pada generator dalam keadaan tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun matriks logika berdasarkan status pemutus dan pemisah, tegangan, arus, status eksitasi, serta permissive start. Tetapkan syarat pickup dan tunda dari data pabrikan serta studi proteksi. Uji setiap kombinasi masukan secara terpisah, termasuk kondisi normal yang tidak boleh memicu trip. Pastikan rangkaian trip dan alarm diuji sesuai prosedur keselamatan kerja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam skenario ilustratif pada generator 150 MVA, 15,75 kV (arus dasar I<sub>dasar</sub> = 150.000.000 ÷ (√3 × 15.750) ≈ 5.499 A), penutupan pemutus saat mesin diam menghasilkan tegangan terukur 0,10 pu dan arus 1,80 pu (sekitar 9.897 A). Impedansi tampak sesaatnya adalah Z = 0,10 ÷ 1,80 ≈ 0,056 pu. Kombinasi tegangan rendah dan arus tinggi tersebut memenuhi logika deteksi 50/27 sebagai ilustrasi uji, bukan setelan pickup universal.</p>
<p><strong>Latihan:</strong> Buat daftar empat masukan status yang perlu diperiksa sebelum logika 50/27 mengeluarkan trip, dan jelaskan satu kondisi start normal yang harus dibedakan dari energisasi tak disengaja.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak memberikan skema pengawatan universal, nilai pickup, atau prosedur penutupan pemutus. Penerapan aktual wajib mengikuti desain proteksi unit dan prosedur pengujian yang disetujui.</p>
<h4>Keterkaitan</h4>
<p>Skema dead-machine berkaitan dengan proteksi 27, proteksi arus lebih, proteksi diferensial generator, interlock pemutus, dan urutan start unit turbin uap, hidro, maupun diesel.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menganggap 50/27 sebagai satu fungsi relai standar, bukan kombinasi fungsi dan logika.</li>
<li>Menggunakan tegangan rendah saja sebagai bukti bahwa generator tidak berputar atau aman untuk diberi tegangan.</li>
<li>Menguji logika trip tanpa memeriksa kondisi permissive dan kemungkinan trip palsu saat start normal.</li>
</ul>
</details>

<details><summary><h3>E. Koordinasi, Pengujian, dan Penerapan pada Unit Pembangkit</h3></summary>
<p><strong>Catatan:</strong> Satukan fungsi 59/27, 81O/81U, 24, dan 50/27 dalam rancangan proteksi yang sesuai dengan rating generator serta batas penggerak mula.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pendekatan pemeriksaan dan pengujian yang memastikan fungsi proteksi bekerja sesuai karakteristik unit, tanpa menggantikan analisis rekayasa atau data pabrikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mulai dari data pelat nama dan dokumentasi generator, GSU, sistem eksitasi, penggerak mula, serta sistem pendinginan. Rating MW dan MVA memberi konteks operasi, tetapi tidak cukup untuk menetapkan setelan proteksi.</li>
<li>Periksa batas V/Hz generator dan GSU, rentang tegangan, serta kurva frekuensi-waktu turbin atau penggerak mula. Pendinginan H2 atau H2O dapat memengaruhi batas termal dan kemampuan unit.</li>
<li>Rencanakan uji relai dengan injeksi sekunder, simulasi logika, pemeriksaan masukan transformator ukur, serta verifikasi alarm dan trip. Gunakan prosedur uji yang disetujui dan catat hasilnya.</li>
<li>Bandingkan rancangan dengan prinsip proteksi mesin sinkron dan pedoman pengujian yang relevan. Rujukan umum dan panduan yang tercantum tidak menggantikan standar lengkap atau dokumen pabrikan. [S3] [S4] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>MW menyatakan daya aktif; MVA menyatakan daya semu. H2 adalah hidrogen dan H2O adalah air yang dapat digunakan dalam rancangan pendinginan tertentu. Alarm memberi indikasi kondisi; trip memerintahkan pemisahan peralatan sesuai logika proteksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun daftar fungsi dan titik ukur. Verifikasi skala per-unit, polaritas, rasio transformator ukur, serta frekuensi nominal. Uji pickup dan waktu operasi dengan nilai injeksi yang ditetapkan dalam rencana uji. Periksa urutan alarm, trip, dan reset. Cocokkan hasil dengan kurva kemampuan yang disetujui dan dokumentasikan deviasi untuk ditindaklanjuti oleh personel berwenang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah generator berating 100 MVA pada tegangan nominal 13,8 kV diuji pada 1,02 pu tegangan dan 0,99 pu frekuensi. Rasionya adalah 1,02/0,99 = 1,0303 pu, atau sekitar 103,03 persen. Hasil hitung ini harus dibandingkan dengan kurva kemampuan unit dan GSU, bukan langsung dijadikan keputusan trip.</p>
<p><strong>Latihan:</strong> Untuk generator hidro 50 MVA dengan pendinginan H2O, susun lima dokumen yang perlu diperiksa sebelum menguji koordinasi fungsi 24 dan 81U. Jelaskan alasan memilih masing-masing dokumen.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas pembangkit listrik tenaga gas, rancangan mekanis rinci turbin, perhitungan termal menyeluruh, atau penggantian standar dan instruksi pabrikan. Penerapan proteksi harus ditinjau oleh personel yang memiliki kewenangan teknis.</p>
<h4>Keterkaitan</h4>
<p>Koordinasi menghubungkan proteksi tegangan, frekuensi, overexcitation, dan dead-machine dengan proteksi diferensial, pengatur eksitasi, kontrol penggerak mula, rating MW/MVA, serta sistem pendinginan generator.</p>
<h4>Kesalahan umum</h4>
<ul>
<li>Menetapkan setelan hanya dari rating MW atau MVA tanpa melihat batas kemampuan peralatan.</li>
<li>Mengabaikan pengaruh sistem pendinginan dan data spesifik generator serta GSU.</li>
<li>Menganggap lulus uji pickup sebagai bukti bahwa seluruh logika, trip, alarm, dan koordinasi sistem telah tervalidasi.</li>
</ul>
</details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Penerimaan Pabrik (FAT) dan Komisioning Menurut IEEE Std 115-2019</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip, prosedur, dan interpretasi pengujian mesin sinkron untuk generator turbin uap, hidro, dan diesel. Nilai uji, tegangan uji, batas penerimaan, serta urutan kerja wajib mengikuti edisi standar yang berlaku, dokumen OEM, spesifikasi kontrak, dan prosedur keselamatan proyek. Jangan menerapkan satu batas angka untuk semua mesin.</p>

<details>
<summary><h3>A. Pemeriksaan Awal, Tahanan Isolasi (IR), dan Polarization Index (PI)</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada kondisi isolasi sebelum uji tegangan tinggi, pengukuran yang dapat diulang, serta penafsiran hasil sesuai suhu dan riwayat mesin.</p>
<p><strong>Brief:</strong> Subbab ini menjelaskan persiapan mesin, pengukuran tahanan isolasi belitan stator dan rotor, perhitungan PI, serta pencatatan yang diperlukan untuk FAT dan komisioning.</p>
<h4>Tujuan</h4>
<p>Menilai kondisi awal sistem isolasi, mendeteksi indikasi kelembapan atau kontaminasi, dan menetapkan data dasar untuk perbandingan tren. Hasil IR dan PI membantu menentukan kesiapan untuk tahapan uji berikutnya, tetapi tidak berdiri sendiri sebagai bukti bahwa seluruh sistem isolasi bebas cacat.</p>
<h4>Poin bahasan</h4>
<p>Bahasan mencakup pengamanan dan pelepasan sambungan yang relevan, identifikasi suhu belitan, pemilihan tegangan megohmmeter berdasarkan kelas mesin dan prosedur OEM, waktu pencatatan, koreksi atau normalisasi suhu jika disyaratkan, serta pembuangan muatan setelah pengujian. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>IR adalah tahanan isolasi yang terbaca antara konduktor belitan dan tanah atau antara rangkaian yang dipisahkan. PI adalah rasio IR pada menit kesepuluh terhadap IR pada menit pertama, dengan tegangan uji yang sama. Catat suhu, kelembapan, konfigurasi sambungan, alat ukur, dan durasi pengujian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>PI = IR pada 10 menit dibagi IR pada 1 menit. Isolasi mesin harus dipisahkan dari peralatan elektronik, surge arrester, transformator tegangan, atau perangkat lain yang dapat memengaruhi pembacaan, sesuai prosedur yang disetujui. Terapkan tegangan uji yang ditentukan OEM atau standar yang berlaku, catat pembacaan pada waktu yang ditetapkan, lalu buang muatan belitan dengan aman. Bandingkan hasil dengan data historis pada suhu yang sebanding; jangan mengubah hasil mentah tanpa menyimpan nilai dan metode koreksinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika IR pada menit pertama adalah 500 MΩ dan pada menit kesepuluh 1.250 MΩ, maka PI = 1.250 ÷ 500 = 2,5. Angka ini merupakan hasil rasio, bukan keputusan penerimaan universal; penilaian tetap mengacu pada jenis isolasi, suhu, ukuran mesin, standar yang berlaku, dan kriteria OEM.</p>
<p><strong>Latihan:</strong> IR menit pertama tercatat 800 MΩ dan IR menit kesepuluh 1.600 MΩ. Hitung PI dan sebutkan dua kondisi pengukuran yang harus dicatat untuk interpretasi.</p>
<h4>Batas Cakupan</h4>
<p>Lingkup mencakup generator turbin uap, hidro, dan diesel pada beragam rating MW/MVA, termasuk mesin dengan pendinginan udara, H2, atau H2O. Tidak membahas PLTG. Pengujian ini bukan pengganti inspeksi visual, pengujian diagnostik lain, atau evaluasi teknis OEM.</p>
<h4>Keterkaitan</h4>
<p>IR dan PI menjadi pemeriksaan awal sebelum uji Hi-Pot, tan-delta, dan partial discharge. Hasilnya juga menjadi masukan untuk keputusan isolasi peralatan bantu dan pengamanan selama komisioning.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi membandingkan nilai dari suhu yang sangat berbeda tanpa koreksi yang sah, mengabaikan sisa muatan, memakai tegangan uji tanpa persetujuan, tidak memisahkan rangkaian yang dapat mengganggu pembacaan, dan menetapkan penerimaan hanya dari satu angka PI.</p>
</details>

<details>
<summary><h3>B. Uji Hi-Pot DC/AC dan Pengendalian Risiko Isolasi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada tujuan uji tegangan tinggi, pemilihan metode, pengendalian risiko, dan pembatasan kesimpulan dari hasil uji.</p>
<p><strong>Brief:</strong> Subbab ini menguraikan uji tahan tegangan DC dan AC sebagai bagian dari rencana inspeksi yang disetujui, bukan sebagai prosedur universal yang dapat diterapkan tanpa mempertimbangkan desain belitan.</p>
<h4>Tujuan</h4>
<p>Memastikan isolasi mampu menahan tingkat tegangan uji yang ditentukan untuk kondisi pengujian tertentu dan mengidentifikasi kegagalan isolasi yang nyata. Uji ini dapat memberi tekanan pada isolasi sehingga keputusan pelaksanaan harus mempertimbangkan umur, kondisi, riwayat pengujian, dan risiko mesin.</p>
<h4>Poin bahasan</h4>
<p>Bahasan meliputi perbedaan sumber tegangan DC dan AC, konfigurasi belitan, durasi dan tingkat tegangan sesuai dokumen yang disetujui, pemantauan arus bocor atau gejala breakdown, pembumian, pembatasan akses, serta prosedur pelepasan muatan. Nilai uji tidak boleh ditentukan hanya dari rating tegangan tanpa memeriksa standar dan spesifikasi mesin. [S2] [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Hi-Pot adalah pengujian tegangan lebih terkendali antara belitan dan tanah atau antarbagian belitan yang dipisahkan. Uji DC memakai tegangan searah, sedangkan uji AC memakai tegangan bolak-balik dengan frekuensi dan bentuk gelombang yang ditetapkan prosedur. Uji withstand bukan pengukuran langsung umur sisa isolasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ikuti urutan izin kerja, isolasi sumber, verifikasi bebas tegangan, pembumian awal, pemasangan rangkaian uji, pembatasan area, dan pengujian oleh personel berwenang. Naikkan tegangan sesuai laju yang ditetapkan prosedur, tahan pada durasi yang ditentukan, pantau kondisi, turunkan tegangan, lalu buang muatan dan verifikasi kondisi aman. Tidak ada rumus tunggal dalam subbab ini untuk menetapkan tegangan uji; nilainya harus diambil dari standar, kontrak, dan instruksi OEM yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk belitan dengan tegangan nominal 13,8 kV, tim FAT tidak boleh langsung menetapkan tegangan Hi-Pot hanya dengan mengalikan rating nominal menggunakan faktor yang tidak diverifikasi. Sebagai contoh perhitungan aritmetika, jika prosedur yang disetujui menaikkan tegangan uji dari 0 kV ke 20 kV dalam 5 langkah @ 4 kV selama 10 detik per langkah (total 50 detik), laju kenaikan rata-rata adalah 20 ÷ 50 = 0,40 kV/s. Jika pada tahanan isolasi ekuivalen 400 MΩ terukur arus bocor stabil, nilainya adalah I<sub>bocor</sub> = 20.000 ÷ 400.000.000 = 50 µA. Catatan FAT harus mencantumkan tegangan puncak, durasi tahan 60 detik, konfigurasi sambungan, kondisi mesin, dan arus bocor. Angka contoh ini bukan rekomendasi tingkat uji.</p>
<p><strong>Latihan:</strong> Susun daftar tiga pemeriksaan keselamatan yang harus diselesaikan sebelum tegangan uji diterapkan, lalu jelaskan mengapa muatan sisa perlu dibuang setelah pengujian.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berlaku untuk generator turbin uap, hidro, dan diesel, termasuk rating MW/MVA dan sistem pendinginan H2/H2O. Tidak membahas PLTG. Pemilihan DC atau AC dan batas penerimaan menjadi tanggung jawab prosedur proyek yang disetujui, bukan keputusan operator berdasarkan kebiasaan.</p>
<h4>Keterkaitan</h4>
<p>Pengujian Hi-Pot ditempatkan setelah pemeriksaan awal yang memadai dan koordinasi dengan IR/PI serta metode diagnostik lain. Kondisi relay proteksi dan rangkaian instrumentasi harus ditinjau agar tidak ikut terkena tegangan uji secara tidak semestinya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum meliputi menganggap semua jenis isolasi memerlukan tegangan uji yang sama, melakukan uji tanpa persetujuan OEM, mengabaikan komponen yang masih tersambung, tidak memantau arus atau gejala abnormal, dan mengulang uji setelah kegagalan tanpa evaluasi teknis.</p>
</details>

<details>
<summary><h3>C. Karakteristik Hubung Buka (OCC) dan Hubung Singkat (SCC)</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pengambilan kurva karakteristik mesin sinkron dengan pengendalian kecepatan, eksitasi, instrumentasi, dan batas keselamatan.</p>
<p><strong>Brief:</strong> Subbab ini membahas kurva tegangan tanpa beban dan arus hubung singkat sebagai dasar karakterisasi generator serta masukan untuk analisis parameter dan sistem eksitasi.</p>
<h4>Tujuan</h4>
<p>Mengukur hubungan antara arus medan dan tegangan terminal saat tanpa beban, serta antara arus medan dan arus stator saat kondisi hubung singkat yang didefinisikan prosedur. Data digunakan untuk memahami karakteristik magnetisasi dan mendukung penentuan parameter mesin.</p>
<h4>Poin bahasan</h4>
<p>Bahasan mencakup pemeriksaan urutan fasa dan instrumentasi, penetapan kecepatan yang sesuai, langkah kenaikan arus medan, pencatatan nilai stabil, pengawasan batas arus dan tegangan, serta penghentian uji bila kondisi menyimpang. Kurva OCC memperlihatkan kejenuhan magnetik; SCC pada kondisi uji tertentu lazimnya mendekati hubungan linear. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>OCC adalah open-circuit characteristic, yaitu kurva tegangan terminal tanpa beban terhadap arus medan. SCC adalah short-circuit characteristic, yaitu kurva arus stator terhadap arus medan pada kondisi hubung singkat yang dikendalikan. I_f adalah arus medan, V_oc adalah tegangan tanpa beban, dan I_sc adalah arus stator saat uji hubung singkat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk OCC, jalankan mesin pada kecepatan uji yang ditetapkan, mulai dari eksitasi rendah, lalu naikkan I_f bertahap sambil mencatat tegangan terminal dan kondisi mesin. Untuk SCC, gunakan konfigurasi hubung singkat dan perlindungan sementara yang dirancang serta disetujui; naikkan eksitasi secara terkendali dan catat I_sc. Tegangan dan arus harus dibaca dengan instrumen terkalibrasi. Jangan melakukan hubungan singkat langsung tanpa rancangan uji dan persetujuan teknis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada satu titik data OCC, tegangan antarfasa tercatat 13,8 kV saat I_f = 100 A. Pada titik SCC dengan I_f yang sama, arus stator tercatat 1.000 A. Untuk estimasi sederhana impedansi sinkron per fasa, V_oc,fasa = 13.800 ÷ √3 ≈ 7.967,4 V, sehingga Z_s ≈ 7.967,4 ÷ 1.000 = 7,967 Ω. Nilai pendekatan ini mengabaikan resistansi jangkar dalam estimasi reaktansi dan harus memakai titik OCC/SCC yang sepadan sesuai metode analisis.</p>
<p><strong>Latihan:</strong> Jika pada I_f yang sama tegangan antarfasa OCC adalah 11 kV dan arus SCC adalah 800 A, hitung estimasi Z_s per fasa dengan pendekatan sederhana.</p>
<h4>Batas Cakupan</h4>
<p>Kurva dibahas untuk generator turbin uap, hidro, dan diesel dalam berbagai rating MW/MVA serta pendinginan H2/H2O. Tidak membahas PLTG. Pengaturan medan, batas putaran, dan rancangan hubung singkat harus disesuaikan dengan tipe mesin dan prosedur OEM.</p>
<h4>Keterkaitan</h4>
<p>OCC dan SCC menjadi masukan untuk estimasi reaktansi sinkron dan pemeriksaan konsistensi data desain. Hasil juga berkaitan dengan pengaturan eksitasi dan evaluasi koordinasi proteksi generator.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum mencakup penggunaan nilai OCC dan SCC dari arus medan yang berbeda, mengabaikan kejenuhan, mencampur tegangan antarfasa dengan tegangan fasa, mengabaikan kecepatan, serta menjalankan SCC tanpa pengamanan dan batas arus yang disetujui.</p>
</details>

<details>
<summary><h3>D. Penentuan Reaktansi X_d, X'_d, dan X''_d</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada arti parameter reaktansi sumbu langsung, sumber data pengujian, dan batas interpretasi untuk analisis transien serta proteksi.</p>
<p><strong>Brief:</strong> Subbab ini membedakan reaktansi sinkron, transien, dan subtransien serta menjelaskan bagaimana data pengujian dan model mesin digunakan untuk memperolehnya.</p>
<h4>Tujuan</h4>
<p>Menetapkan atau memverifikasi parameter reaktansi yang dipakai dalam studi hubung singkat, stabilitas, respons transien, dan koordinasi proteksi. Parameter harus dinyatakan dengan basis, kondisi, dan metode penentuan yang jelas.</p>
<h4>Poin bahasan</h4>
<p>Bahasan meliputi X_d sebagai reaktansi sinkron sumbu langsung, X'_d sebagai reaktansi transien, dan X''_d sebagai reaktansi subtransien; penggunaan data OCC/SCC dan respons arus setelah gangguan; konversi ke per unit; serta penegasan bahwa hasil bergantung pada metode uji, frekuensi, saturasi, dan model. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>X_d menggambarkan respons sumbu langsung pada kondisi tunak sesuai model. X'_d menggambarkan respons transien setelah perubahan besar, sedangkan X''_d menggambarkan respons awal subtransien. Notasi tersebut tidak boleh dipertukarkan dengan reaktansi sumbu kuadratur atau impedansi urutan negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Impedansi dasar tiga fasa, untuk basis daya semu S_base dan tegangan antarfasa V_base, adalah Z_base = V_base² ÷ S_base. Konversi nilai ohm ke per unit dilakukan dengan X_pu = X_ohm ÷ Z_base. X_d dapat diestimasi dari perbandingan OCC dan SCC pada kondisi yang sesuai dengan metode yang dipilih. X'_d dan X''_d memerlukan metode analisis respons transien yang sesuai, misalnya evaluasi bentuk gelombang arus atau prosedur uji yang dirujuk standar dan OEM; keduanya tidak dapat disimpulkan hanya dari satu rasio OCC/SCC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk generator dengan V_base = 13,8 kV dan S_base = 100 MVA, Z_base = 13.800² ÷ 100.000.000 = 1,9044 Ω. Jika estimasi X_d adalah 7,967 Ω, maka X_d,p.u. = 7,967 ÷ 1,9044 ≈ 4,18 p.u. Nilai tersebut hanya ilustrasi konversi basis dan bukan nilai desain universal. Misalnya, data studi OEM mencantumkan X'_d = 0,30 p.u. dan X''_d = 0,20 p.u.; angka itu harus diverifikasi terhadap laporan uji dan basis yang dinyatakan.</p>
<p><strong>Latihan:</strong> Generator memiliki Z_base 2,00 Ω dan hasil estimasi X_d 6,00 Ω. Hitung X_d dalam per unit dan jelaskan mengapa hasil itu belum menentukan X'_d.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup mesin sinkron turbin uap, hidro, dan diesel pada rating MW/MVA yang relevan serta instalasi pendinginan H2/H2O. Tidak membahas PLTG. Penetapan parameter akhir untuk studi sistem wajib mengikuti model tervalidasi dan dokumen pabrikan.</p>
<h4>Keterkaitan</h4>
<p>Parameter reaktansi terkait langsung dengan kurva OCC/SCC, uji respons transien, arus gangguan, setting relay proteksi, dan validasi model generator untuk studi sistem tenaga.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum meliputi mencampur basis per unit, memakai tegangan antarfasa sebagai tegangan fasa tanpa konversi, menyamakan X_d dengan X'_d atau X''_d, serta menganggap nilai dari satu metode berlaku untuk semua kondisi operasi.</p>
</details>

<details>
<summary><h3>E. Uji Heat Run dan Verifikasi Kinerja Termal</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada kestabilan temperatur, beban uji, sistem pendinginan, dan penilaian data termal sesuai rating serta batas OEM.</p>
<p><strong>Brief:</strong> Subbab ini menjelaskan tujuan uji pemanasan, instrumen yang diperlukan, pencatatan selama kondisi tunak, dan kaitan hasil terhadap kemampuan operasi generator.</p>
<h4>Tujuan</h4>
<p>Memverifikasi perilaku termal mesin dan sistem pendingin pada kondisi uji yang ditentukan, termasuk temperatur belitan, inti, bantalan, gas atau air pendingin, serta indikator lain yang disyaratkan spesifikasi. Uji menilai kestabilan kondisi termal, bukan hanya satu pembacaan temperatur.</p>
<h4>Poin bahasan</h4>
<p>Bahasan meliputi kondisi beban dan faktor daya, kestabilan putaran, metode pengukuran temperatur, pencatatan temperatur masuk dan keluar media pendingin, laju aliran dan tekanan sesuai sistem, serta kriteria tercapainya keadaan tunak. Mesin H2 dan H2O memerlukan perhatian khusus pada integritas sistem, kebocoran, kemurnian atau kualitas media, dan batas keselamatan yang ditetapkan OEM. [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Heat run adalah pengujian operasi pada kondisi yang ditentukan untuk menilai kenaikan temperatur dan kestabilan termal. ΔT adalah kenaikan temperatur relatif terhadap acuan yang ditetapkan. Beban aktif dinyatakan dalam MW, daya semu dalam MVA, dan faktor daya sebagai rasio daya aktif terhadap daya semu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun matriks titik operasi sesuai kontrak, rating, kemampuan fasilitas uji, dan persetujuan OEM. Verifikasi kalibrasi sensor, aliran pendingin, proteksi, serta kestabilan instrumen sebelum pengujian. Naikkan beban bertahap, catat besaran listrik dan temperatur pada interval yang disepakati, lalu pertahankan kondisi sampai kriteria keadaan tunak terpenuhi. Kenaikan temperatur dihitung sebagai temperatur terukur dikurangi temperatur acuan yang didefinisikan prosedur. Hentikan uji jika batas alarm, trip, atau kondisi abnormal tercapai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam contoh aritmetika, temperatur belitan terukur 92 °C dan temperatur acuan 30 °C, sehingga kenaikan temperatur ΔT = 92 − 30 = 62 °C. Jika generator beroperasi pada 80 MW dan 100 MVA, faktor daya = 80 ÷ 100 = 0,80. Kedua hasil tersebut harus dibandingkan dengan batas kontrak dan metode pengukuran yang berlaku; angka contoh bukan kriteria penerimaan.</p>
<p><strong>Latihan:</strong> Pada uji heat run, temperatur acuan 28 °C dan temperatur titik ukur 88 °C. Hitung ΔT dan sebutkan dua parameter pendinginan yang patut dicatat.</p>
<h4>Batas Cakupan</h4>
<p>Lingkup meliputi generator turbin uap, hidro, dan diesel, berbagai rating MW/MVA, serta sistem pendinginan H2/H2O. Tidak membahas PLTG. Pengujian di pabrik dan di lokasi dapat berbeda dalam fasilitas, kondisi lingkungan, serta metode simulasi beban.</p>
<h4>Keterkaitan</h4>
<p>Hasil heat run berkaitan dengan rating kontinu, kapasitas sistem pendingin, pemantauan kondisi, alarm, trip termal, dan kecocokan data desain. Temuan abnormal harus ditinjau sebelum penerimaan atau pembebanan komisioning.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum mencakup menyimpulkan keadaan tunak dari satu pembacaan, tidak mencatat kondisi lingkungan, mengabaikan aliran atau tekanan pendingin, membandingkan sensor dengan lokasi berbeda seolah-olah setara, dan mengabaikan koreksi atau batas ukur yang ditentukan prosedur.</p>
</details>

<details>
<summary><h3>F. Tan-Delta, Partial Discharge, dan Integrasi Penerimaan</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada interpretasi diagnostik tan-delta dan partial discharge, keterbatasan metode, serta penggabungan bukti uji dalam keputusan penerimaan.</p>
<p><strong>Brief:</strong> Subbab ini menjelaskan pengukuran faktor disipasi dielektrik, pemantauan aktivitas partial discharge, dan cara menghubungkan hasil dengan kondisi isolasi serta proteksi generator.</p>
<h4>Tujuan</h4>
<p>Mendapatkan indikator tambahan tentang kondisi isolasi belitan, perubahan respons dielektrik, dan aktivitas pelepasan parsial yang terdeteksi oleh sistem ukur. Hasil diagnostik perlu dinilai bersama IR/PI, inspeksi, riwayat, dan data pabrikan.</p>
<h4>Poin bahasan</h4>
<p>Bahasan meliputi tan-delta sebagai indikator rugi dielektrik, perubahan nilai terhadap tegangan uji, pengaruh koneksi dan gangguan elektromagnetik, pengukuran partial discharge dalam konfigurasi yang sesuai, serta pencatatan sensitivitas dan kondisi pengukuran. Ambang penerimaan harus berasal dari metode yang disepakati, standar yang berlaku, dan kriteria OEM. [S2] [S3] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p>Tan-delta adalah tangen sudut rugi dielektrik pada bahan isolasi dan sering dinyatakan sebagai nilai tanpa satuan atau persentase. Partial discharge (PD) adalah pelepasan listrik lokal yang tidak menjembatani seluruh jarak isolasi. Besaran PD yang dilaporkan bergantung pada metode, bandwidth, kalibrasi, dan konfigurasi pengujian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara konseptual, tan δ = komponen arus rugi dibagi komponen arus kapasitif. Lakukan pengukuran menggunakan rangkaian, tegangan bertahap, frekuensi, kalibrasi, dan metode yang ditentukan prosedur. Untuk PD, lakukan kalibrasi sistem ukur, dokumentasikan latar gangguan, konfigurasi sensor, tegangan, pola pulsa, serta lokasi atau fase jika dapat ditentukan. Jangan menafsirkan satu nilai tanpa memeriksa keterulangan dan kualitas sinyal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika komponen arus rugi adalah 0,20 mA dan komponen arus kapasitif 10,0 mA, tan δ = 0,20 ÷ 10,0 = 0,02 atau 2%. Nilai ini merupakan contoh hitung, bukan batas lulus. Pada laporan PD, hasil 250 pC hanya dapat dibandingkan dengan hasil lain jika metode, kalibrasi, konfigurasi, dan kondisi pengukuran sebanding.</p>
<p><strong>Latihan:</strong> Komponen arus rugi 0,15 mA dan komponen arus kapasitif 12,0 mA. Hitung tan-delta dalam persen dan sebutkan dua informasi metode yang perlu disertakan dalam laporan PD.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berlaku untuk generator turbin uap, hidro, dan diesel, termasuk rating MW/MVA serta pendinginan H2/H2O. Tidak membahas PLTG. Subbab ini tidak memberikan ambang lulus universal atau diagnosis cacat berdasarkan satu angka saja.</p>
<h4>Keterkaitan</h4>
<p>Data tan-delta dan PD melengkapi pemeriksaan IR/PI dan hasil uji tahan tegangan. Temuan dapat menjadi masukan inspeksi lanjutan serta peninjauan relay proteksi generator, termasuk proteksi diferensial 87G, tanpa menggantikan pengujian dan setting relay yang terpisah.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum meliputi menganggap tan-delta sebagai ukuran langsung sisa umur, membandingkan data PD dengan metode berbeda, tidak mengidentifikasi gangguan eksternal, mengabaikan kalibrasi, dan mengambil keputusan penerimaan dari satu indikator tanpa meninjau keseluruhan bukti FAT dan komisioning.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Rugi-Rugi, Efisiensi, dan Neraca Energi Generator Pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sumber rugi-rugi dan neraca energi pada generator sinkron turbin uap, hidro, dan diesel. Perhitungan efisiensi membandingkan keluaran listrik aktif di terminal generator dengan masukan mekanis, tanpa memasukkan rugi-rugi unit penggerak mula kecuali disebutkan.</p>

<details><summary><h3>A. Rugi Tembaga Stator dan Rotor</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada rugi resistif belitan dan pengaruh arus serta temperatur terhadap resistansi.</p>
<p><strong>Brief:</strong> Subbab ini menjelaskan perhitungan rugi I²R pada belitan stator tiga fase dan rangkaian medan rotor, termasuk cara menjaga konsistensi satuan dan kondisi pengukuran.</p>
<h4>Tujuan</h4>
<p>Peserta mampu menghitung rugi tembaga stator dan rotor serta menjelaskan mengapa rugi stator berubah mengikuti kuadrat arus.</p>
<h4>Poin bahasan</h4>
<p>Rugi stator dihitung dari resistansi fase dan arus fase; pada sistem tiga fase seimbang, jumlahnya tiga kali rugi satu fase. Rugi rotor dihitung dari arus medan dan resistansi rangkaian medan. Resistansi belitan meningkat saat temperatur naik, sehingga perhitungan harus merujuk pada temperatur yang dinyatakan. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><em>I</em> adalah arus dalam ampere, <em>R</em> adalah resistansi dalam ohm, dan <em>P</em> adalah daya dalam watt. Untuk stator seimbang, <em>P</em><sub>Cu,s</sub> = 3<em>I</em><sub>fase</sub>²<em>R</em><sub>fase</sub>. Untuk rotor DC, <em>P</em><sub>Cu,r</sub> = <em>I</em><sub>f</sub>²<em>R</em><sub>f</sub> atau <em>V</em><sub>f</sub><em>I</em><sub>f</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan arus dan resistansi pada basis fase atau rangkaian yang sama. Hitung rugi setiap belitan, jumlahkan untuk memperoleh rugi tembaga total, lalu nyatakan kondisi temperatur dan titik operasi. Jangan menghitung rugi rotor dari arus stator; keduanya merupakan rangkaian berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Generator tiga fase memiliki arus stator 1.000 A dan resistansi fase 0,020 Ω pada temperatur acuan. Rugi stator = 3 × 1.000² × 0,020 = 60.000 W atau 60 kW. Jika medan rotor menerima 100 V dan 500 A, rugi rotor = 100 × 500 = 50 kW. Jumlah rugi tembaga kedua belitan adalah 110 kW.</p>
<p><strong>Latihan:</strong> Arus stator 800 A dan resistansi fase 0,025 Ω. Hitung rugi tembaga stator tiga fase.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup belitan generator sinkron turbin uap, hidro, dan diesel. Tidak mencakup rugi-rugi turbin atau mesin diesel sebagai penggerak mula.</p>
<h4>Keterkaitan</h4>
<p>Rugi tembaga menjadi bagian neraca energi dan berkontribusi pada pemanasan belitan. Pemantauan termal dan sistem pendinginan H₂ atau H₂O membantu menjaga kondisi operasi sesuai rancangan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arus saluran bersama resistansi fase tanpa memastikan hubungan belitan, mengabaikan faktor tiga pada sistem tiga fase, atau mencampur nilai resistansi pada temperatur berbeda.</p>
</details>

<details><summary><h3>B. Rugi Inti Besi: Histeresis dan Arus Pusar</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada rugi magnetik inti stator dan faktor yang memengaruhi komponen histeresis serta arus pusar.</p>
<p><strong>Brief:</strong> Subbab ini membedakan mekanisme rugi inti, cara menggunakan hasil uji tanpa mengklaim pemisahan yang tidak didukung data, serta kaitannya dengan frekuensi dan fluks.</p>
<h4>Tujuan</h4>
<p>Peserta mampu menjelaskan asal rugi histeresis dan arus pusar serta menempatkan rugi inti dalam neraca energi generator.</p>
<h4>Poin bahasan</h4>
<p>Rugi histeresis timbul dari siklus magnetisasi dan demagnetisasi bahan inti. Rugi arus pusar timbul dari arus induksi di dalam inti dan dikurangi dengan laminasi serta rancangan material. Nilainya dipengaruhi frekuensi, fluks, dan kondisi inti; data pabrikan atau pengujian menjadi dasar kuantifikasi. [S1] [S2]</p>
<h4>Definisi &amp; notasi</h4>
<p><em>P</em><sub>inti</sub> adalah rugi inti total. <em>P</em><sub>h</sub> menyatakan rugi histeresis dan <em>P</em><sub>e</sub> menyatakan rugi arus pusar, sehingga <em>P</em><sub>inti</sub> = <em>P</em><sub>h</sub> + <em>P</em><sub>e</sub> dalam model pemisahan tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan nilai uji atau data rancangan pada frekuensi, tegangan, dan kondisi fluks yang sesuai. Jika tersedia pemisahan komponen, jumlahkan rugi histeresis dan arus pusar. Jika hanya tersedia rugi inti total, laporkan total tersebut tanpa menaksir pembagian komponen sebagai hasil ukur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Data uji pada kondisi operasi menyatakan rugi histeresis 30 kW dan rugi arus pusar 50 kW. Rugi inti total = 30 + 50 = 80 kW.</p>
<p><strong>Latihan:</strong> Hasil pengujian memberikan rugi inti total 92 kW, tetapi tidak memisahkan komponennya. Nyatakan rugi inti yang dapat dilaporkan dan jelaskan apakah pembagian histeresis dapat ditentukan dari data tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada rugi inti generator sinkron. Rugi inti transformator dan analisis rinci material magnetik tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Rugi inti masuk dalam rugi tetap atau rugi yang relatif tidak berubah terhadap beban pada pendekatan perhitungan efisiensi. Perubahan tegangan atau kondisi magnetisasi dapat mengubah nilainya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rugi inti selalu konstan pada semua tegangan dan frekuensi, atau menyatakan pembagian rugi histeresis dan arus pusar tanpa data yang mendukung.</p>
</details>

<details><summary><h3>C. Rugi Beban Nyasar (Stray Load Loss)</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada rugi tambahan yang muncul saat berbeban dan tidak tercakup secara memadai oleh komponen rugi utama.</p>
<p><strong>Brief:</strong> Subbab ini memperkenalkan rugi beban nyasar sebagai komponen neraca energi yang ditentukan melalui metode pengujian atau data standar yang sesuai.</p>
<h4>Tujuan</h4>
<p>Peserta mampu mengidentifikasi rugi beban nyasar, membedakannya dari rugi tembaga dan inti, serta menghindari penghitungan ganda.</p>
<h4>Poin bahasan</h4>
<p>Rugi beban nyasar berkaitan dengan fluks bocor dan distribusi arus yang menghasilkan pemanasan tambahan pada bagian konduktif dan struktur mesin. Penentuannya memerlukan prosedur uji atau basis estimasi yang dinyatakan; rugi ini tidak boleh disamakan begitu saja dengan selisih neraca yang belum terukur. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p><em>P</em><sub>stray</sub> adalah daya rugi beban nyasar. Besaran ini dilaporkan terpisah dari rugi tembaga stator, rugi medan rotor, rugi inti, serta rugi mekanis apabila metode pengukuran memungkinkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan hasil pengujian atau nilai yang ditetapkan sesuai prosedur dan basis rating. Pastikan komponen yang telah dimasukkan ke rugi tembaga, inti, atau mekanis tidak dijumlahkan kembali sebagai rugi beban nyasar. Catat metode, kondisi, dan satuan hasil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah generator memiliki keluaran aktif nominal 50 MW. Jika data uji yang dinyatakan untuk contoh ini memberikan rugi beban nyasar sebesar 0,5% keluaran nominal, maka rugi tersebut = 0,005 × 50 MW = 0,25 MW atau 250 kW. Nilai persentase ini adalah data contoh, bukan angka universal untuk semua generator.</p>
<p><strong>Latihan:</strong> Untuk generator berkeluaran nominal 40 MW, data pengujian menetapkan rugi beban nyasar 0,4% dari keluaran nominal. Hitung rugi dalam kW.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas generator sinkron pembangkit dan tidak menetapkan satu nilai persentase yang berlaku bagi semua desain, rating, atau prosedur pengujian.</p>
<h4>Keterkaitan</h4>
<p>Rugi beban nyasar ikut mengurangi keluaran bersih generator dan perlu diperhitungkan dalam neraca energi serta efisiensi pada tingkat beban yang relevan.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan rugi beban nyasar berdasarkan persentase tanpa menyebut basisnya, menganggapnya identik dengan seluruh selisih daya, atau menghitung komponen yang sama dua kali.</p>
</details>

<details><summary><h3>D. Rugi Angin dan Gesek (Windage &amp; Friction)</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada rugi mekanis akibat hambatan fluida dan gesekan bagian berputar.</p>
<p><strong>Brief:</strong> Subbab ini membedakan rugi angin dari rugi gesek, menunjukkan cara menjumlahkannya, dan menjelaskan pengaruh konfigurasi pendinginan terhadap interpretasi data.</p>
<h4>Tujuan</h4>
<p>Peserta mampu mengenali rugi mekanis generator dan memasukkannya satu kali ke dalam neraca daya.</p>
<h4>Poin bahasan</h4>
<p>Rugi angin timbul karena rotor mengaduk gas atau fluida pendingin; rugi gesek berkaitan dengan bantalan dan bagian mekanis berputar. Nilainya bergantung pada kecepatan, desain, dan konfigurasi ventilasi atau pendinginan. Generator berpendingin H₂ atau H₂O harus dinilai menurut data desain dan kondisi uji yang relevan. [S1] [S2] [S3]</p>
<h4>Definisi &amp; notasi</h4>
<p><em>P</em><sub>mek</sub> adalah rugi mekanis total, dengan <em>P</em><sub>mek</sub> = <em>P</em><sub>angin</sub> + <em>P</em><sub>gesek</sub> pada pengelompokan sederhana. <em>P</em><sub>angin</sub> menyatakan windage dan <em>P</em><sub>gesek</sub> menyatakan friction.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil komponen dari data desain atau pengujian yang sesuai. Jumlahkan rugi angin dan gesek, lalu masukkan ke neraca daya generator. Jangan mencampur rugi mekanis generator dengan daya yang hilang di turbin uap, turbin air, atau mesin diesel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Data pengujian menetapkan rugi angin 120 kW dan rugi gesek 80 kW. Rugi mekanis total = 120 + 80 = 200 kW.</p>
<p><strong>Latihan:</strong> Rugi angin sebuah generator tercatat 95 kW dan rugi geseknya 65 kW. Hitung rugi mekanis total.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada rugi mekanis internal generator sinkron. Rugi sistem pendingin eksternal dan rugi penggerak mula tidak dimasukkan kecuali secara eksplisit dinyatakan dalam batas pengukuran.</p>
<h4>Keterkaitan</h4>
<p>Rugi mekanis mengurangi daya mekanis yang tersedia untuk dikonversi menjadi keluaran listrik. Nilainya menjadi bagian neraca energi dan dapat berbeda menurut kecepatan serta media pendingin.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rugi mekanis generator sama dengan rugi penggerak mula, mengabaikan perubahan konfigurasi pendinginan, atau menjumlahkan kembali komponen yang sudah tercakup dalam hasil uji total.</p>
</details>

<details><summary><h3>E. Neraca Energi dan Efisiensi pada 50%, 75%, dan 100% MCR</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada perhitungan efisiensi generator terhadap keluaran aktif di terminal pada tiga titik beban MCR.</p>
<p><strong>Brief:</strong> Subbab ini menyusun neraca daya dari masukan mekanis hingga keluaran listrik, membedakan MW dari MVA, serta memberikan contoh efisiensi yang dapat direproduksi.</p>
<h4>Tujuan</h4>
<p>Peserta mampu menghitung keluaran dan efisiensi generator pada 50%, 75%, dan 100% MCR menggunakan asumsi rugi tetap dan rugi yang berubah terhadap kuadrat beban.</p>
<h4>Poin bahasan</h4>
<p>Neraca generator dinyatakan sebagai masukan mekanis = keluaran listrik + jumlah rugi-rugi, untuk batas sistem yang dipilih. Efisiensi generator = keluaran aktif listrik dibagi masukan mekanis, dikali 100%. MCR adalah keluaran aktif maksimum berkelanjutan yang digunakan sebagai basis contoh; rating MVA menyatakan daya semu dan tidak dapat dipertukarkan langsung dengan MW tanpa faktor daya. Prosedur pengujian mesin sinkron harus mengikuti basis dan kondisi uji yang dinyatakan. [S1] [S2] [S5]</p>
<h4>Definisi &amp; notasi</h4>
<p><em>P</em><sub>out</sub> adalah keluaran aktif di terminal dalam MW, <em>P</em><sub>in</sub> adalah masukan mekanis dalam MW, dan <em>P</em><sub>loss</sub> adalah total rugi generator dalam MW. Efisiensi η = <em>P</em><sub>out</sub> ÷ <em>P</em><sub>in</sub> × 100%. Pada contoh, beban dinyatakan sebagai fraksi <em>x</em> dari MCR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan keluaran aktif untuk tiap titik beban: <em>P</em><sub>out</sub> = <em>x</em> × MCR. Nyatakan model rugi secara terbuka; contoh ini memakai rugi tetap 0,40 MW dan rugi variabel 2,00<em>x</em>² MW. Hitung <em>P</em><sub>loss</sub> = 0,40 + 2,00<em>x</em>², kemudian <em>P</em><sub>in</sub> = <em>P</em><sub>out</sub> + <em>P</em><sub>loss</sub>. Terakhir, hitung efisiensi dengan rumus η.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk generator dengan MCR 100 MW: pada 50%, keluaran 50 MW, rugi 0,40 + 2,00 × 0,50² = 0,90 MW, masukan 50,90 MW, dan efisiensi = 50 ÷ 50,90 × 100% = 98,23%. Pada 75%, keluaran 75 MW, rugi 0,40 + 2,00 × 0,75² = 1,525 MW, masukan 76,525 MW, dan efisiensi = 75 ÷ 76,525 × 100% = 98,01%. Pada 100%, keluaran 100 MW, rugi 2,40 MW, masukan 102,40 MW, dan efisiensi = 100 ÷ 102,40 × 100% = 97,66%. Angka rugi merupakan asumsi contoh, bukan data universal.</p>
<p><strong>Latihan:</strong> Generator memiliki MCR 80 MW dan model rugi 0,30 + 1,60<em>x</em>² MW. Hitung efisiensi pada 50%, 75%, dan 100% MCR dengan pembulatan dua angka desimal.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan berfokus pada efisiensi generator di terminal dan tidak memasukkan konsumsi bantu pembangkit, rugi transformator, atau efisiensi penggerak mula. Untuk generator berating MVA, keluaran MW ditentukan dengan memperhitungkan faktor daya operasi.</p>
<h4>Keterkaitan</h4>
<p>Komponen rugi tembaga, inti, beban nyasar, serta angin dan gesek dari subbab sebelumnya membentuk <em>P</em><sub>loss</sub>. Relay proteksi seperti 87G melindungi generator terhadap gangguan diferensial, tetapi bukan alat ukur efisiensi atau pengganti neraca energi. [S3] [S4]</p>
<h4>Kesalahan umum</h4>
<p>Menghitung efisiensi dengan keluaran dibagi keluaran ditambah rugi tanpa memastikan batas masukan, memakai MVA seolah-olah MW, menganggap semua rugi berubah kuadrat terhadap beban, atau membandingkan titik operasi dengan MCR yang berbeda basis.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Pemeliharaan Prediktif, Diagnostik Getaran, dan Inspeksi Rotor-Stator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemeliharaan prediktif generator sinkron pada pembangkit turbin uap, hidro, dan diesel. Penilaian harus mengacu pada desain, rating MW/MVA, kondisi operasi, prosedur pabrikan, serta standar yang berlaku. Bab ini tidak membahas PLTG.</p>

<details><summary><h3>A. Analisis Getaran Bantalan dan Poros</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pengukuran getaran, tren kondisi, dan interpretasi hasil menurut kerangka ISO 20816.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pengukuran getaran yang dapat diulang dan menilai perubahan kondisi bantalan serta poros pada generator turbin uap, hidro, dan diesel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bedakan getaran rumah bantalan dari gerak relatif poros. Pilih sensor, lokasi, arah, rentang frekuensi, dan kondisi operasi yang sesuai.</li>
<li>Catat kecepatan putar, beban MW/MVA, suhu, konfigurasi pendinginan, serta kondisi kopling saat pengukuran agar data dapat dibandingkan.</li>
<li>Gunakan kategori dan batas penerimaan ISO 20816 sesuai jenis mesin dan bagian yang diukur; jangan menerapkan satu ambang universal untuk semua generator. [S1] [S3]</li>
<li>Bandingkan tren keseluruhan dengan spektrum dan fase untuk membantu membedakan kemungkinan ketakseimbangan, ketidakselarasan, kelonggaran, atau sumber elektromagnetik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan getaran dinyatakan dalam mm/s RMS pada rentang frekuensi pengukuran yang ditetapkan. Perpindahan poros dapat dinyatakan dalam mikrometer puncak-ke-puncak. RMS adalah nilai akar kuadrat rata-rata; 1× merujuk pada frekuensi putar poros. ISO 20816 memberi kerangka evaluasi getaran mesin, tetapi pemilihan bagian standar dan batasnya bergantung pada mesin serta titik ukur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sinyal sinusoidal, kecepatan RMS v<sub>RMS</sub> = 2πf x<sub>RMS</sub>, dengan f dalam Hz dan x sebagai perpindahan RMS dalam meter. Prosedur: verifikasi kalibrasi, identifikasi titik dan arah sensor, stabilkan mesin pada kondisi tercatat, ambil data berulang, periksa spektrum, lalu bandingkan terhadap baseline dan kriteria yang berlaku. Eskalasi anomali mengikuti prosedur operasi dan proteksi unit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: getaran sinusoidal pada 25 Hz memiliki perpindahan 20 µm RMS. Maka v<sub>RMS</sub> = 2π × 25 × 20 × 10<sup>−6</sup> = 0,00314 m/s, atau 3,14 mm/s RMS. Angka ini hasil konversi, bukan penetapan kondisi aman; evaluasinya tetap memerlukan kategori mesin dan kriteria yang sesuai.</p>
<p>Latihan: Generator berputar 1.500 rpm. Hitung frekuensi putar dalam Hz dan tentukan frekuensi komponen 1×.</p>
<h4>Batas Cakupan</h4>
<p>Analisis tidak menggantikan pemeriksaan mekanis, evaluasi fondasi, atau penilaian pabrikan. Perbandingan antarunit berbeda rating MW/MVA atau desain bantalan perlu kehati-hatian. Tidak mencakup PLTG.</p>
<h4>Keterkaitan</h4>
<p>Hasil getaran dikorelasikan dengan suhu bantalan, kondisi pelumasan, perubahan beban, serta alarm dan trip proteksi yang relevan.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan data pada beban atau lokasi sensor berbeda, menyimpulkan kerusakan hanya dari satu angka RMS, mengabaikan satuan, dan menggunakan ambang ISO tanpa memastikan bagian standar yang sesuai.</p>
</details>

<details><summary><h3>B. Pemantauan Suhu Bantalan dan RTD Stator</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada keandalan pengukuran suhu, tren termal, dan tindak lanjut alarm.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan diagnostik prediktif berbasis kurva kalibrasi sensor Pt100, deteksi penyimpangan suhu antar-fasa sebagai indikasi gangguan isolasi/alur, dan pemantauan suhu bantalan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Catat suhu bantalan bersama suhu minyak masuk dan keluar, laju beban, putaran, serta kondisi sistem pendingin.</li>
<li>RTD stator mengukur suhu pada lokasi pemasangan; pembacaan tidak otomatis mewakili titik terpanas seluruh kumparan.</li>
<li>Periksa tren, keseimbangan antarfasanya, kualitas kanal, dan kecocokan pembacaan dengan instrumen independen sebelum diagnosis.</li>
<li>Nilai alarm dan trip mengikuti desain, kelas isolasi, batas pabrikan, serta filosofi proteksi generator. [S1] [S2] [S4]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>RTD adalah detektor suhu resistif. Pt100 nominalnya memiliki resistansi 100 Ω pada 0 °C. ΔT menyatakan beda suhu, misalnya antara bantalan dan minyak masuk. Sensor, kabel, kanal masukan, dan konfigurasi pengukuran bersama-sama menentukan mutu pembacaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan linear Pt100 di sekitar rentang kerja terbatas, R(T) ≈ R<sub>0</sub>(1 + αT), dengan α ≈ 0,00385 °C<sup>−1</sup> untuk standar IEC yang lazim dan T dalam °C. Gunakan persamaan dan rentang kalibrasi yang sesuai spesifikasi sensor untuk perhitungan presisi. Prosedur: verifikasi kanal dan wiring, bandingkan sensor sejenis, catat kondisi operasi, telusuri perubahan terhadap baseline, lalu tindak lanjuti anomali melalui prosedur unit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pendekatan linear Pt100 pada 50 °C memberi R ≈ 100 × (1 + 0,00385 × 50) = 119,25 Ω. Nilai ini pendekatan; tabel atau persamaan karakteristik standar digunakan untuk kalibrasi akurat.</p>
<p>Latihan: Suhu bantalan naik dari 62 °C menjadi 68 °C, sementara suhu minyak masuk tetap 42 °C. Hitung perubahan suhu bantalan dan ΔT terhadap minyak masuk sebelum dan sesudah kenaikan.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan setelan alarm atau trip universal. Batas suhu bergantung pada sensor, lokasi, desain bantalan, sistem isolasi, pendinginan H2/H2O bila digunakan, dan dokumen pabrikan. Tidak mencakup PLTG.</p>
<h4>Keterkaitan</h4>
<p>Tren suhu dapat dibandingkan dengan getaran, beban MW/MVA, tekanan atau aliran pendingin, serta status alarm dan proteksi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua RTD mengukur titik terpanas, mengabaikan kesalahan wiring, membandingkan sensor dengan lokasi berbeda, serta mengubah setelan proteksi tanpa kajian dan otorisasi.</p>
</details>

<details><summary><h3>C. Pengujian EL CID pada Inti Stator</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada tujuan, persiapan, interpretasi, dan batas pengujian deteksi kerusakan isolasi antarlembar inti stator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai indikasi arus sirkulasi lokal yang berkaitan dengan kemungkinan kerusakan isolasi antarlembar inti stator, khususnya saat inspeksi terjadwal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>EL CID menggunakan eksitasi inti pada tingkat yang lebih rendah dibanding pengujian fluks penuh, lalu memetakan respons pada keliling dan panjang inti.</li>
<li>Siapkan permukaan dan akses ukur sesuai metode alat; rekam posisi, orientasi, konfigurasi, dan kondisi inti agar pemetaan dapat diulang.</li>
<li>Evaluasi indikasi dengan prosedur alat dan kriteria penerimaan yang berlaku; tindak lanjuti lokasi yang mencurigakan dengan pemeriksaan tambahan yang disetujui.</li>
<li>Hasil uji harus dibaca bersama riwayat operasi, inspeksi visual, dan kondisi termal; EL CID bukan satu-satunya dasar keputusan perbaikan. [S2] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>EL CID adalah metode deteksi indikasi kerusakan isolasi antarlembar inti stator melalui respons elektromagnetik. Satuan, kanal, dan besaran keluaran bergantung pada instrumen serta prosedur pengujian. Respons lokal yang meningkat merupakan indikasi untuk evaluasi, bukan diagnosis final tanpa konfirmasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ikuti manual instrumen dan prosedur pengujian yang disetujui: isolasi dan amankan generator, pastikan inti dapat diakses, verifikasi alat, lakukan eksitasi sesuai metode, pindai seluruh area yang ditentukan, tandai lokasi indikasi, dan susun peta hasil. Jangan mengubah level eksitasi atau kriteria penerimaan di luar prosedur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: hasil pemindaian mencatat indikasi 80 mA pada satu posisi dan 20 mA pada area pembanding. Perbandingan rasio adalah 80 ÷ 20 = 4. Rasio ini hanya perbandingan angka; keputusan teknis memerlukan kriteria alat, kondisi uji, pemetaan, dan pemeriksaan lanjutan.</p>
<p>Latihan: Sebuah inti dipetakan pada 12 posisi melingkar. Susun cara mencatat posisi, orientasi, dan hasil agar lokasi indikasi dapat ditemukan kembali saat inspeksi lanjutan.</p>
<h4>Batas Cakupan</h4>
<p>Nilai contoh bukan batas lulus atau gagal. Metode ini tidak menggantikan pengujian fluks penuh bila prosedur teknik mensyaratkannya dan tidak menetapkan metode perbaikan inti. Tidak mencakup PLTG.</p>
<h4>Keterkaitan</h4>
<p>Hasil EL CID dapat dikorelasikan dengan pemeriksaan visual, riwayat pemanasan lokal, kondisi slot wedge, rating generator, serta prosedur uji mesin sinkron.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap indikasi sebagai kerusakan pasti, mengabaikan posisi probe, membandingkan hasil dari konfigurasi uji berbeda, dan tidak mendokumentasikan lokasi indikasi secara dapat diulang.</p>
</details>

<details><summary><h3>D. Pemeriksaan Kekencangan Slot Wedge</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pemeriksaan mekanis wedge alur stator dan dokumentasi kondisi penahan kumparan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali wedge longgar, aus, retak, atau tidak seragam yang dapat memungkinkan pergerakan kumparan dan berkontribusi pada kerusakan isolasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa wedge, pengunci, permukaan, dan tanda pergerakan mengikuti metode pabrikan; gunakan alat ukur atau metode ketukan hanya bila disetujui.</li>
<li>Petakan posisi alur dan catat kondisi, metode, hasil, serta pembanding agar pemeriksaan berulang dapat dinilai.</li>
<li>Hubungkan temuan dengan getaran, debu atau serbuk, kerusakan isolasi, dan hasil inspeksi inti stator.</li>
<li>Keputusan pengencangan atau penggantian harus mempertimbangkan desain, material, dan instruksi pabrikan. [S1] [S2] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Slot wedge adalah komponen penahan kumparan stator di dalam alur inti. Kekencangan merupakan kondisi mekanis relatif terhadap metode penilaian yang ditetapkan; bukan satu besaran universal yang dapat dibandingkan lintas desain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan peta alur yang konsisten. Inspeksi visual, metode ketukan, atau alat ukur khusus dilakukan hanya berdasarkan prosedur yang disahkan. Catat lokasi, hasil, alat, dan kondisi permukaan. Jangan memukul atau menyisipkan alat dengan gaya yang dapat merusak isolasi atau wedge.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dari 40 wedge yang diperiksa, 3 menunjukkan respons yang dikategorikan longgar menurut prosedur unit. Proporsinya 3 ÷ 40 × 100% = 7,5%. Persentase ini merangkum sampel, bukan ambang penerimaan.</p>
<p>Latihan: Dalam inspeksi 60 wedge, 6 memerlukan pemeriksaan lanjutan. Hitung proporsinya dan sebutkan data lokasi apa yang perlu disertakan dalam laporan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan gaya ketukan, torsi, atau toleransi universal. Perbaikan wedge memerlukan prosedur pabrikan dan personel kompeten. Tidak mencakup PLTG.</p>
<h4>Keterkaitan</h4>
<p>Temuan dapat dihubungkan dengan EL CID, pemeriksaan isolasi kumparan, tren getaran, dan catatan operasi generator hidro, turbin uap, atau diesel.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan metode ketukan tanpa standar pembanding, mengabaikan pemetaan alur, menggeneralisasi hasil sampel, dan melakukan pengencangan improvisasi yang berisiko merusak kumparan.</p>
</details>

<details><summary><h3>E. Analisis Kimia Gas Hidrogen dan Minyak</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pengambilan sampel representatif, interpretasi tren, dan koordinasi keselamatan sistem pendingin serta pelumasan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan hasil analisis gas hidrogen dan minyak untuk mendukung penilaian mutu media, kebocoran, kontaminasi, serta kondisi peralatan terkait.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Generator berpendingin H2 memerlukan pemantauan kemurnian dan tekanan gas sesuai desain; perhatikan kemungkinan udara, kelembapan, atau kontaminan berdasarkan metode analisis.</li>
<li>Ambil sampel dengan prosedur aman dan representatif. Catat titik, waktu, beban, tekanan, suhu, serta kondisi operasi saat sampling.</li>
<li>Analisis minyak dapat mencakup sifat fisik-kimia dan, bila relevan, gas terlarut; interpretasikan terhadap jenis minyak, riwayat, dan standar metode uji.</li>
<li>Hindari menyimpulkan sumber gangguan dari satu hasil. Korelasikan dengan tren, kondisi pendinginan H2/H2O, alarm, proteksi, dan panduan pabrikan. [S3] [S4] [S5]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kemurnian H2 adalah fraksi hidrogen dalam campuran gas, lazim dinyatakan dalam persen volume. DGA adalah analisis gas terlarut dalam minyak, bila digunakan untuk aplikasi yang sesuai. ppm berarti bagian per sejuta; hasil dan basis pelaporan harus dinyatakan oleh laboratorium.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase volume H2 = volume H2 ÷ volume total sampel × 100%. Prosedur mencakup verifikasi titik sampling dan alat, penerapan pengendalian bahaya, pengambilan sampel sesuai metode, pelabelan, pengiriman, lalu evaluasi hasil terhadap baseline dan kriteria spesifik peralatan. Penanganan H2 wajib mengikuti prosedur keselamatan fasilitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sampel gas berisi 96 L H2 dalam total 100 L. Kemurnian H2 = 96 ÷ 100 × 100% = 96% volume. Angka ini contoh perhitungan, bukan batas operasi; batas mengikuti spesifikasi generator.</p>
<p>Latihan: Sampel gas memiliki volume total 250 mL dan mengandung 235 mL H2. Hitung kemurnian H2 dalam persen volume dan jelaskan dua kondisi operasi yang perlu dicatat bersama hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak menetapkan ambang kemurnian, tekanan, atau konsentrasi gas terlarut yang berlaku untuk semua unit. Analisis minyak turbin, minyak bantalan, dan minyak transformator memiliki konteks berbeda. Tidak mencakup PLTG.</p>
<h4>Keterkaitan</h4>
<p>Hasil kimia ditinjau bersama suhu bantalan dan RTD stator, kinerja pendinginan, kondisi seal, kebocoran, rating MW/MVA, serta alarm dan relay proteksi generator.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan kontaminasi sampel, tidak mencatat kondisi operasi, membandingkan hasil dengan basis atau metode berbeda, dan memperlakukan satu hasil laboratorium sebagai diagnosis tunggal.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Spesifikasi Generator Pembangkit: Uap, Hidro, dan Diesel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan tiga kasus acuan pada tingkat spesifikasi konseptual. Nilai faktor daya, efisiensi, rating, dan arus yang dihitung dinyatakan sebagai asumsi untuk latihan, bukan data pabrikan atau spesifikasi proyek. Pemilihan akhir wajib mengikuti studi sistem, standar yang berlaku, serta verifikasi pabrikan.</p>

<details><summary><h3>A. Dasar Perbandingan Rating dan Data Generator</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada hubungan daya aktif, daya semu, tegangan terminal, faktor daya, dan arus nominal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dasar perbandingan rating generator sinkron pada PLTU 300 MW, PLTA 50 MW, dan PLTD 10 MW secara konsisten.</p>
<h4>Poin bahasan</h4>
<p>Daya aktif dalam MW menyatakan keluaran nyata, sedangkan rating generator lazim dinyatakan dalam MVA bersama tegangan, frekuensi, faktor daya, dan kondisi operasi. Hubungan daya tiga fase, arus, serta faktor daya menjadi dasar pembacaan nameplate dan pemilihan peralatan terkait [S1] [S2].</p>
<h4>Definisi &amp; notasi</h4>
<p>P adalah daya aktif dalam MW; S adalah daya semu dalam MVA; V<sub>LL</sub> adalah tegangan antarfase dalam kV; I adalah arus saluran dalam kA; dan cos φ adalah faktor daya. Untuk sistem tiga fase seimbang, S = P / cos φ dan I = S / (√3 × V<sub>LL</sub>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan dahulu faktor daya asumsi, hitung S dari P, lalu hitung arus pada tegangan terminal dengan rumus tiga fase. Periksa bahwa satuan konsisten: MVA dibagi kV menghasilkan kA setelah pembagian dengan √3. Rating pabrikan harus memiliki margin termal dan mengikuti batas operasi yang ditetapkan pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan asumsi faktor daya 0,90 untuk kasus PLTU, S = 300 / 0,90 = 333,33 MVA. Pada 18 kV, I = 333,33 / (√3 × 18) = 10,69 kA. Untuk latihan, hitung rating MVA dan arus PLTA 50 MW pada faktor daya 0,90 dan tegangan 13,8 kV.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini tidak menggantikan evaluasi kemampuan termal, batas daya reaktif, kurva kapabilitas, kenaikan suhu, maupun rating nameplate. Bab ini membahas generator uap, hidro, dan diesel; PLTG tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Hasil rating dan arus menjadi masukan untuk pembahasan konfigurasi tiap jenis pembangkit, eksitasi, pendinginan, serta pemilihan rasio dan polaritas transformator arus proteksi.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan MW dengan MVA, memakai tegangan fase sebagai tegangan antarfase, atau menghitung arus tanpa faktor daya dapat menghasilkan spesifikasi yang keliru.</p>
</details>

<details><summary><h3>B. Studi Kasus Generator PLTU 300 MW: 18 kV dan Pendinginan H₂/H₂O</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada generator turbin uap, perkiraan rating, sistem eksitasi, pendinginan hidrogen dan air, serta proteksi yang relevan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan spesifikasi konseptual generator sinkron PLTU 300 MW dengan tegangan terminal 18 kV dan sistem pendinginan H₂/H₂O.</p>
<h4>Poin bahasan</h4>
<p>Generator turbin uap umumnya berkecepatan tinggi dan terkopel langsung dengan turbin. Rating MVA ditentukan bersama faktor daya dan batas termal. Pada rancangan H₂/H₂O, hidrogen dapat mendinginkan bagian rotor dan bagian internal tertentu, sedangkan air digunakan untuk mendinginkan konduktor stator melalui sirkuit tertutup sesuai rancangan pabrikan [S1] [S3].</p>
<h4>Definisi &amp; notasi</h4>
<p>H₂ berarti hidrogen sebagai media pendingin gas; H₂O berarti air pendingin. AVR adalah pengatur tegangan otomatis. Eksitasi memasok arus medan rotor, baik melalui sistem statis maupun sistem tanpa sikat sesuai rancangan unit. 87G adalah proteksi diferensial generator.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan S = P / cos φ untuk memperkirakan kebutuhan rating. Arus nominal tiga fase dihitung dengan I = S / (√3 × V<sub>LL</sub>). Untuk proteksi, tetapkan zona diferensial berdasarkan lokasi transformator arus di sisi terminal dan netral, lalu verifikasi rasio, polaritas, pembumian, serta karakteristik relai melalui studi koordinasi dan pengujian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan asumsi faktor daya 0,90, rating semu untuk 300 MW adalah 333,33 MVA. Pada 18 kV, arus nominal hasil perhitungan adalah 10,69 kA. Angka ini merupakan hasil matematis asumsi, bukan klaim rating unit tertentu. Untuk latihan, hitung arus jika unit yang sama beroperasi pada 0,95 faktor daya dan tetap menghasilkan 300 MW pada 18 kV.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan H₂/H₂O bersifat konseptual dan tidak mencakup prosedur pengisian, purging, penanganan kebocoran, atau desain sistem keselamatan. Detail pendinginan, tekanan, kemurnian gas, laju aliran air, dan batas suhu harus mengacu pada dokumen pabrikan. PLTG tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Rating arus berkaitan dengan pemilihan transformator arus, bus, kabel, dan setelan proteksi. Jenis eksitasi dan pendinginan terkait dengan kemampuan operasi, batas termal, serta pemantauan kondisi generator.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seluruh bagian generator didinginkan dengan media yang sama, menetapkan rating MVA hanya dari daya MW, atau menerapkan setelan 87G tanpa memeriksa rasio dan polaritas transformator arus merupakan kekeliruan yang perlu dihindari.</p>
</details>

<details><summary><h3>C. Studi Kasus Generator PLTA 50 MW: 13,8 kV dan Udara Tertutup</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada karakter generator hidro, rating, eksitasi, sirkulasi udara tertutup, dan proteksi generator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kebutuhan spesifikasi generator PLTA 50 MW pada tegangan 13,8 kV dengan pendinginan udara tertutup.</p>
<h4>Poin bahasan</h4>
<p>Kecepatan dan jumlah kutub generator hidro ditentukan oleh kecepatan turbin air dan frekuensi sistem. Bentuk dan rancangan mesin hidro berbeda dari generator turbin uap; rating tetap dinyatakan dengan daya semu, tegangan, faktor daya, dan batas termal. Sistem udara tertutup mengalirkan udara pendingin di dalam jalur yang dirancang, dengan pelepasan panas melalui penukar panas sesuai rancangan unit [S1] [S2] [S3].</p>
<h4>Definisi &amp; notasi</h4>
<p>Udara tertutup berarti udara pendingin disirkulasikan dalam lintasan tertutup mesin, bukan berarti generator kedap tanpa sistem pembuangan panas. Eksitasi dan AVR mengatur arus medan untuk mendukung tegangan serta pertukaran daya reaktif sesuai batas kemampuan unit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkirakan rating dengan S = P / cos φ, kemudian hitung arus memakai I = S / (√3 × V<sub>LL</sub>). Verifikasi kondisi operasi yang memengaruhi pendinginan, termasuk kebersihan jalur udara dan kinerja penukar panas, menurut prosedur pabrikan. Pilih proteksi berdasarkan studi gangguan dan koordinasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan asumsi faktor daya 0,90, S = 50 / 0,90 = 55,56 MVA. Pada 13,8 kV, I = 55,56 / (√3 × 13,8) = 2,324 kA. Untuk latihan, hitung rating MVA dan arus pada 13,8 kV jika faktor daya asumsi menjadi 0,85 dan daya aktif tetap 50 MW.</p>
<h4>Batas Cakupan</h4>
<p>Nilai jumlah kutub, kecepatan, dimensi, dan konfigurasi mekanis tidak ditetapkan tanpa data turbin, frekuensi, dan rancangan pabrikan. Bab ini tidak membahas desain bendungan atau turbin air secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Karakter kecepatan dan pendinginan generator hidro melengkapi perbandingan terhadap generator PLTU. Arus nominal menjadi masukan untuk studi transformator arus, proteksi diferensial, dan evaluasi peralatan terminal.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap generator hidro selalu memiliki karakteristik fisik dan kecepatan yang sama dengan generator turbin uap, atau menyamakan udara tertutup dengan pendinginan tanpa penukar panas, dapat menimbulkan salah tafsir spesifikasi.</p>
</details>

<details><summary><h3>D. Studi Kasus Generator PLTD 10 MW: 11 kV dan Pendinginan Udara</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada generator sinkron yang digerakkan mesin diesel, rating unit, eksitasi, pendinginan udara, dan proteksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun parameter perbandingan konseptual generator PLTD 10 MW pada 11 kV dengan pendinginan udara.</p>
<h4>Poin bahasan</h4>
<p>Generator PLTD dikopel dengan mesin diesel dan karakter operasinya mengikuti rancangan penggerak serta generator. Rating MW dan MVA harus dibaca bersama faktor daya, tegangan, kemampuan termal, dan kondisi operasi. Eksitasi mengatur arus medan, sedangkan pendinginan udara memindahkan panas sesuai rancangan ventilasi mesin [S1] [S2].</p>
<h4>Definisi &amp; notasi</h4>
<p>PLTD adalah pembangkit listrik tenaga diesel. Rating daya aktif menyatakan keluaran nyata; rating daya semu membatasi kombinasi daya aktif dan reaktif pada kondisi tertentu. 50/51 adalah fungsi proteksi arus lebih, sedangkan 87G adalah fungsi diferensial generator.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung S = P / cos φ dan I = S / (√3 × V<sub>LL</sub>). Tinjau rating tiap unit dan konfigurasi operasi paralel secara terpisah. Skema proteksi perlu dikoordinasikan dengan generator, transformator jika ada, sistem pembumian, serta perangkat pemutus; fungsi dan setelan akhir ditentukan melalui studi sistem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan asumsi faktor daya 0,80, rating semu untuk 10 MW adalah 10 / 0,80 = 12,50 MVA. Pada 11 kV, arus nominal hasil perhitungan adalah 12,50 / (√3 × 11) = 0,656 kA atau 656 A. Untuk latihan, hitung arus pada faktor daya 0,90 jika daya aktif tetap 10 MW dan tegangan 11 kV.</p>
<h4>Batas Cakupan</h4>
<p>Nilai faktor daya 0,80 merupakan asumsi kasus, bukan ketentuan universal untuk PLTD. Bab ini tidak membahas sistem bahan bakar, emisi, desain mesin diesel, atau PLTG.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan PLTD menunjukkan bahwa daya MW yang lebih kecil tidak menghapus kebutuhan memeriksa MVA, arus nominal, sistem eksitasi, pendinginan, dan proteksi. Hasil hitung mendukung pemilihan instrumen proteksi serta kajian operasi paralel.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rating MW sebagai arus yang dapat langsung dibandingkan antarmesin, mengabaikan faktor daya, atau menjumlahkan rating beberapa unit tanpa memeriksa batas operasi tiap generator merupakan kesalahan yang umum.</p>
</details>

<details><summary><h3>E. Perbandingan Terpadu Eksitasi, Pendinginan, dan Skema Proteksi</h3></summary>
<p><strong>Catatan:</strong> Fokus teknis pada pembacaan bersama ketiga kasus dan susunan fungsi proteksi generator yang terkoordinasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengintegrasikan perbandingan PLTU 300 MW, PLTA 50 MW, dan PLTD 10 MW berdasarkan rating, eksitasi, pendinginan, serta skema proteksi.</p>
<h4>Poin bahasan</h4>
<p>Generator sinkron memakai sistem eksitasi dan AVR untuk mengendalikan medan serta mendukung pengaturan tegangan dan daya reaktif dalam batas kemampuan mesin. Pendinginan berbeda menurut desain: PLTU pada kasus ini memakai H₂/H₂O, PLTA memakai udara tertutup, dan PLTD memakai pendinginan udara. Proteksi diferensial 87G mendeteksi gangguan internal melalui perbandingan arus pada batas zona; penerapannya memerlukan pemilihan transformator arus, pemeriksaan koneksi, dan pengujian yang tepat [S1] [S3] [S4] [S5][S6].</p>
<h4>Definisi &amp; notasi</h4>
<p>Skema proteksi terpadu adalah susunan fungsi yang saling melengkapi, bukan satu relai tunggal. Fungsi yang dapat dipertimbangkan melalui studi meliputi 87G untuk gangguan internal, 64G untuk gangguan tanah sesuai metode pembumian, 40 untuk kehilangan eksitasi, 32 untuk daya balik, 46 untuk arus urutan negatif, serta 50/51 untuk arus lebih. Fungsi yang digunakan bergantung pada konfigurasi dan analisis risiko unit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun data nameplate dan hitung arus nominal untuk setiap kasus. Tetapkan batas zona diferensial, verifikasi rasio dan polaritas transformator arus, lalu lakukan studi gangguan, koordinasi, dan pengujian relai berdasarkan standar serta prosedur pabrikan. Periksa pula alarm dan pemantauan sistem eksitasi serta pendinginan. Setelan akhir hanya ditetapkan oleh personel berkualifikasi berdasarkan data sistem aktual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ringkasan asumsi: PLTU 300 MW pada faktor daya 0,90 menghasilkan 333,33 MVA dan 10,69 kA pada 18 kV; PLTA 50 MW pada faktor daya 0,90 menghasilkan 55,56 MVA dan 2,324 kA pada 13,8 kV; PLTD 10 MW pada faktor daya 0,80 menghasilkan 12,50 MVA dan 0,656 kA pada 11 kV. Untuk latihan, hitung rating MVA PLTD pada faktor daya 0,85 dan jelaskan dua pemeriksaan yang diperlukan sebelum penerapan 87G.</p>
<h4>Batas Cakupan</h4>
<p>Susunan fungsi di atas merupakan kerangka kajian, bukan diagram pengawatan atau setelan siap pakai. Pemilihan relai dan koordinasi wajib mengacu pada rancangan unit, sistem pembumian, transformator terkait, studi gangguan, standar yang berlaku, dan rekomendasi pabrikan. PLTG tidak termasuk cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Bab ini merangkum keterkaitan rating, arus, eksitasi, pendinginan, dan proteksi dari tiga jenis generator. Hasilnya menjadi landasan untuk membaca spesifikasi teknis, menilai kebutuhan pengujian, dan menyusun kajian proteksi yang sesuai dengan konfigurasi pembangkit.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan skema proteksi yang sama tanpa mempertimbangkan perbedaan rating dan pembumian, menganggap 87G menggantikan seluruh fungsi proteksi lain, atau menyalin setelan dari unit berbeda tanpa studi dan pengujian dapat menyebabkan perlindungan tidak memadai.</p>
</details>
</details>