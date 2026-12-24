<h1>Mesin Berputar: Turbin Impuls dan Turbin Reaksi</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 03. Konversi Energi dan Termofluida | Kelompok Turbin, Pompa, dan Kompresor | Blueprint Buku 73 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Klasifikasi dan prinsip kerja turbin: impuls (Pelton, de Laval, Curtis) versus reaksi (Francis, Kaplan, Parsons, Heron); keseimbangan gaya aksial dan radial; segitiga kecepatan dan kecepatan spesifik (konsep; seleksi di Buku 76); susunan satu tingkat dan multi-tingkat; efisiensi sudu dan tingkat; perbandingan impuls versus reaksi. TIDAK membahas aplikasi detail turbin uap, gas, atau air (Buku 74–76), tidak membahas dinamika fluida mendalam (Buku 03), dan tidak membahas siklus termodinamika penuh.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Dixon &amp; Hall (2014)</strong> — S. L. Dixon dan C. A. Hall, <em>Fluid Mechanics and Thermodynamics of Turbomachinery</em>, Edisi ke-7, Butterworth-Heinemann, 2014.</li>
<li><strong>Cengel &amp; Cimbala (2018)</strong> — Yunus A. Çengel dan John M. Cimbala, <em>Fluid Mechanics: Fundamentals and Applications</em>, Edisi ke-4, McGraw-Hill, 2018.</li>
<li><strong>White (2016)</strong> — Frank M. White, <em>Fluid Mechanics</em>, Edisi ke-8, McGraw-Hill, 2016.</li>
<li><strong>Logan &amp; Roy (2003)</strong> — Earl Logan Jr. dan Ramendra Roy (Eds.), <em>Handbook of Turbomachinery</em>, Edisi ke-2, Marcel Dekker, 2003.</li>
</ul>

<h2>Daftar Bab Buku 73</h2>

<details>
<summary><h2>Bab 1: Klasifikasi dan Prinsip Dasar Turbomachineri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan definisi mesin turbo berputar, perbedaan turbin impuls dan reaksi, serta klasifikasi berdasarkan arah aliran.</p>
<details>
<summary><h3>A. Definisi Mesin Turbo: Pengambil vs Penambah Energi Fluida</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan turbin (ekstraksi kerja) terhadap pompa dan kompresor (penambahan kerja) melalui arah perubahan entalpi stagnasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan turbin (ekstraksi kerja) terhadap pompa dan kompresor (penambahan kerja) melalui arah perubahan entalpi stagnasi.</p>
<h4>Poin bahasan</h4><p>Pada <strong>turbomachineri</strong>, rotor berputar menukar momentum sudut dengan fluida secara kontinu. <strong>Turbin</strong> menurunkan energi fluida untuk menghasilkan daya poros, sedangkan pompa/kompresor menaikkan energi fluida.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_poros = ṁ Δh_0</code> (<code>h_0 = h + V^2/2</code>) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi arah perpindahan energi (fluida→poros atau poros→fluida). 2. Cek apakah tekanan stagnasi turun (turbin) atau naik (pompa/kompresor). 3. Hitung daya fluida teoretis.</p>
<h4>Contoh &amp; latihan</h4><p>Aliran <code>15 kg/s</code> uap masuk turbin dengan penurunan entalpi stagnasi <code>Δh_0 = 420 kJ/kg</code>: <strong><code>P_poros = 15 × 420 = 6300 kW</code></strong> (<code>6,3 MW</code>). Latihan: berapa daya poros pompa bila <code>ṁ = 10 kg/s</code> dan head <code>H = 50 m</code> (<code>g = 9,81</code>)? Jawaban: <code>10 × 9,81 × 50 / 1000 = 4,91 kW</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus konseptual pada turbin; pompa dan kompresor diuraikan di buku berikutnya.</p>
<h4>Keterkaitan</h4><p>Landasan seluruh Bab 2–18.</p>
<h4>Kesalahan umum</h4><p>Menyamakan turbin dengan mesin torak yang memiliki volume tertutup.</p>
</details>
<details>
<summary><h3>B. Konsep Inti: Derajat Reaksi (<code>R</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung fraksi penurunan entalpi statis yang terjadi di dalam rotor dibandingkan penurunan entalpi satu tingkat penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung fraksi penurunan entalpi statis yang terjadi di dalam rotor dibandingkan penurunan entalpi satu tingkat penuh.</p>
<h4>Poin bahasan</h4><p><strong>Derajat reaksi <code>R</code></strong> membedakan turbin impuls dan reaksi secara kuantitatif: pada <strong>turbin impuls murni <code>R = 0</code></strong> (seluruh jatuh tekanan di nosel), sedangkan pada <strong>turbin reaksi <code>50%</code></strong>, jatuh tekanan terbagi rata di stator dan rotor.</p>
<h4>Definisi &amp; notasi</h4><p><code>R = Δh_rotor / (Δh_stator + Δh_rotor) = Δh_rotor / Δh_stage</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan <code>Δh_stator</code> dan <code>Δh_rotor</code> secara statis. 2. Jumlahkan keduanya untuk <code>Δh_stage</code>. 3. Bagi <code>Δh_rotor</code> dengan <code>Δh_stage</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Suatu tingkat turbin memiliki <code>Δh_stator = 45 kJ/kg</code> dan <code>Δh_rotor = 45 kJ/kg</code>: <strong><code>R = 45 / 90 = 0,50</code></strong> (<code>50%</code> reaksi). Latihan: berapa <code>R</code> jika <code>Δh_stator = 120 kJ/kg</code> dan <code>Δh_rotor = 0</code>? Jawaban: <code>R = 0</code> (turbin impuls murni).</p>
<h4>Batas Cakupan</h4><p>Khusus tingkat turbin aksial dan radial satu fase.</p>
<h4>Keterkaitan</h4><p>Parameter pembeda utama Bab 3 (Impuls) vs Bab 4 (Reaksi).</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>R</code> memakai selisih tekanan stagnasi alih-alih entalpi statis.</p>
</details>
<details>
<summary><h3>C. Aliran Aksial, Radial, dan Campuran (<em>Mixed-Flow</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengelompokkan geometri rotor berdasarkan lintasan utama fluida relatif terhadap sumbu poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan geometri rotor berdasarkan lintasan utama fluida relatif terhadap sumbu poros.</p>
<h4>Poin bahasan</h4><p>Pada turbin <strong>aksial</strong> (uap/gas/Kaplan), fluida bergerak sejajar sumbu. Pada <strong>radial</strong> (Francis <em>inward</em> / turbocharger), fluida masuk tegak lurus sumbu lalu keluar aksial.</p>
<h4>Definisi &amp; notasi</h4><p>Turbin impuls tangensial (Pelton), aksial (de Laval, Parsons), radial-aksial (Francis) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Perhatikan vektor kecepatan masuk <code>C_1</code> dan keluar <code>C_2</code> terhadap poros. 2. Tentukan apakah jari-jari rotor berubah (<code>r_1 ≠ r_2</code>) atau tetap (<code>r_1 ≈ r_2</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Turbin uap <code>300 MW</code> memakai susunan <strong>aksial</strong> untuk menangani debit besar, sedangkan <em>turbocharger</em> mobil (<code>&lt; 100 kW</code>) memakai <strong>radial</strong> agar kompak dan tahan putaran <code>150.000 rpm</code>. Latihan: termasuk kategori apakah turbin Pelton? Jawaban: turbin impuls aliran <strong>tangensial</strong>.</p>
<h4>Batas Cakupan</h4><p>Seleksi lengkap turbin air berdasarkan <em>head</em> dan debit ada di Buku 76.</p>
<h4>Keterkaitan</h4><p>Menentukan apakah gaya sentrifugal masuk ke persamaan Euler di Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua turbin hidraulik berkecepatan tinggi pasti bertipe impuls.</p>
</details>
<details>
<summary><h3>D. Sifat Fluida Kerja: Tak Terkompresi vs Terkompresi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan perlakuan energi tekanan air (<code>ρ</code> konstan) dibanding uap dan gas (<code>ρ</code> berubah).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan perlakuan energi tekanan air (<code>ρ</code> konstan) dibanding uap dan gas (<code>ρ</code> berubah).</p>
<h4>Poin bahasan</h4><p>Pada turbin <strong>air</strong> (<code>ρ ≈ 1000 kg/m³</code>), energi dinyatakan dalam tinggi jatuh <em>head</em> <strong><code>H</code></strong> dan <code>ΔP = ρ g H</code>. Pada turbin <strong>uap/gas</strong>, ekspansi menaikkan volume spesifik sehingga memakai <strong>entalpi <code>h</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P = ρ g H Q</code> (air) vs <code>P = ṁ Δh</code> (gas/uap) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek bilangan Mach dan perubahan <code>ρ</code>. 2. Untuk air pakai <code>Q</code> (<code>m³/s</code>) dan <code>H</code> (<code>m</code>). 3. Untuk uap/gas pakai <code>ṁ</code> (<code>kg/s</code>) dan <code>Δh</code> (<code>J/kg</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Air <code>Q = 2 m³/s</code> pada head <code>H = 80 m</code> (<code>η = 0,90</code>): <strong><code>P = 0,90 × 1000 × 9,81 × 80 × 2 / 1000 = 1412,6 kW</code></strong>. Latihan: berapa daya jika head digandakan ke <code>160 m</code>? Jawaban: <code>2825,3 kW</code>.</p>
<h4>Batas Cakupan</h4><p>Sifat termodinamika uap rinci ada di Buku 63; gas ideal di Buku 64.</p>
<h4>Keterkaitan</h4><p>Menghubungkan bahasa hidraulik (Buku 76) dan termal (Buku 74–75).</p>
<h4>Kesalahan umum</h4><p>Memakai rumus <code>ρ g H</code> untuk uap air bertekanan tinggi yang densitasnya berubah tajam.</p>
</details>
<details>
<summary><h3>E. Tinjauan Komponen Utama: <em>Casing</em>, Nosel/Stator, Rotor, <em>Diffuser</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan fungsi tiap komponen statis dan berputar di dalam sebuah mesin turbin lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan fungsi tiap komponen statis dan berputar di dalam sebuah mesin turbin lengkap.</p>
<h4>Poin bahasan</h4><p>Fluida memasuki <strong>casing</strong>, diarahkan dan dipercepat oleh <strong>nosel/stator</strong>, menyerahkan momentum pada <strong>sudu rotor</strong>, lalu keluar melalui <em>diffuser</em> / <em>draft tube</em> untuk memulihkan sebagian tekanan statis.</p>
<h4>Definisi &amp; notasi</h4><p>Total efisiensi <code>η_tot = η_nosel · η_rotor · η_mekanis</code> (perkiraan seri) (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Urutkan komponen dari <em>inlet</em> ke <em>outlet</em>. 2. Tandai bagian yang menghasilkan kerja (<code>W ≠ 0</code>, hanya rotor). 3. Tandai bagian yang hanya menukar tekanan dan kecepatan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>η_nosel = 0,96</code>, <code>η_rotor = 0,88</code>, dan <code>η_mekanis = 0,98</code>, efisiensi keseluruhan mencapai <strong><code>0,96 × 0,88 × 0,98 = 82,8%</code></strong>. Latihan: komponen mana yang menghasilkan torsi poros? Jawaban: hanya <strong>rotor</strong>.</p>
<h4>Batas Cakupan</h4><p>Detail perancangan <em>casing</em> bertekanan dan bantalan dibahas pada buku elemen mesin.</p>
<h4>Keterkaitan</h4><p>Membantu pembaca memvisualisasikan jalur energi sebelum Bab 2.</p>
<h4>Kesalahan umum</h4><p>Mengira stator/nosel berputar atau menghasilkan kerja poros langsung.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Persamaan Turbin Euler dan Segitiga Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan momentum sudut Euler serta cara membaca segitiga kecepatan masuk dan keluar sudu.</p>
<details>
<summary><h3>A. Hukum Momentum Sudut dan Persamaan Turbin Euler</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan kerja spesifik yang diekstraksi rotor dari perubahan kecepatan tangensial absolut fluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan kerja spesifik yang diekstraksi rotor dari perubahan kecepatan tangensial absolut fluida.</p>
<h4>Poin bahasan</h4><p>Torsi poros <strong><code>T</code></strong> sama dengan laju perubahan momentum sudut fluida melintasi rotor. Perkalian torsi dengan kecepatan sudut <code>ω</code> menghasilkan <strong>persamaan Euler</strong> yang berlaku untuk seluruh turbin.</p>
<h4>Definisi &amp; notasi</h4><p><code>w_E = u_1 C_u1 − u_2 C_u2</code> (<code>J/kg</code>, positif untuk turbin) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Proyeksikan kecepatan absolut <code>C</code> ke arah gerak sudu <code>u</code> untuk memperoleh komponen tangensial (<em>whirl</em>) <code>C_u</code>. 2. Hitung <code>u_1 C_u1 − u_2 C_u2</code>. 3. Pastikan tanda <code>C_u2</code> negatif bila berlawanan arah putar rotor.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin aksial (<code>u_1 = u_2 = 200 m/s</code>) memiliki <code>C_u1 = 350 m/s</code> dan <code>C_u2 = −50 m/s</code>: <strong><code>w_E = 200 × [350 − (−50)] = 80.000 J/kg = 80 kJ/kg</code></strong>. Latihan: berapa daya untuk <code>ṁ = 25 kg/s</code>? Jawaban: <code>2,0 MW</code>.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan aliran seragam satu dimensi pada jari-jari rata-rata.</p>
<h4>Keterkaitan</h4><p>Persamaan terpenting untuk Bab 3–13.</p>
<h4>Kesalahan umum</h4><p>Melupakan tanda negatif pada <code>C_u2</code> saat aliran keluar miring berlawanan arah <code>u</code>.</p>
</details>
<details>
<summary><h3>B. Vektor Segitiga Kecepatan (<code>C = W + u</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggambar segitiga kecepatan masuk dan keluar secara akurat menggunakan hubungan vektor kecepatan absolut, relatif, dan sudu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggambar segitiga kecepatan masuk dan keluar secara akurat menggunakan hubungan vektor kecepatan absolut, relatif, dan sudu.</p>
<h4>Poin bahasan</h4><p>Setiap titik di tepi masuk atau keluar sudu memiliki tiga kecepatan: <strong>absolut <code>C</code></strong> (terhadap tanah), <strong>sudu <code>u = ω r</code></strong>, dan <strong>relatif <code>W</code></strong> (terhadap sudu yang bergerak), terhubung oleh <strong><code>C = W + u</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>C_u = u + W_u</code>; <code>C_a = W_a</code> (untuk aliran aksial) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gambar vektor <code>u</code> mendatar ke kanan. 2. Dari ujung <code>u</code>, tarik <code>W</code> sepanjang sudut sudu <code>β</code> untuk memperoleh ujung <code>C</code> dari titik asal. 3. Pastikan komponen aksial <code>C_a</code> sama dengan <code>W_a</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Bila <code>u = 150 m/s</code>, <code>C_a = 120 m/s</code>, dan sudut aliran relatif keluar <code>β_2 = 30°</code> dari arah aksial berlawanan <code>u</code>: <code>W_u2 = −120 tan(30°) = −69,3 m/s</code>, sehingga <strong><code>C_u2 = 150 − 69,3 = +80,7 m/s</code></strong>. Latihan: berapa kecepatan absolut keluar <code>C_2</code>? Jawaban: <code>√(120^2 + 80,7^2) = 144,6 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Hanya dihitung pada jari-jari rata-rata (<em>meanline 1D</em>).</p>
<h4>Keterkaitan</h4><p>Menjadi bahasa visual seluruh bab aerodinamika turbin.</p>
<h4>Kesalahan umum</h4><p>Menggambar <code>C</code> dan <code>W</code> tanpa menjaga kesamaan komponen aksial <code>C_a = W_a</code>.</p>
</details>
<details>
<summary><h3>C. Tiga Bentuk Energi dalam Persamaan Euler (Bentuk <em>Rothalpy</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memecah kerja Euler menjadi suku energi kinetik absolut, energi sentrifugal, dan energi kinetik relatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memecah kerja Euler menjadi suku energi kinetik absolut, energi sentrifugal, dan energi kinetik relatif.</p>
<h4>Poin bahasan</h4><p>Dengan menggunakan aturan kosinus pada segitiga kecepatan, persamaan Euler terurai menjadi tiga suku fisik yang langsung membedakan turbin impuls dari reaksi.</p>
<h4>Definisi &amp; notasi</h4><p><code>w_E = (C_1^2 − C_2^2)/2 + (u_1^2 − u_2^2)/2 + (W_2^2 − W_1^2)/2</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung perubahan energi kinetik absolut (suku 1). 2. Hitung efek perubahan jari-jari <code>u_1^2 − u_2^2</code> (suku 2). 3. Hitung percepatan relatif di dalam kanal sudu <code>W_2^2 − W_1^2</code> (suku 3).</p>
<h4>Contoh &amp; latihan</h4><p>Pada turbin <strong>aksial</strong> (<code>u_1 = u_2</code>) jenis <strong>impuls</strong> tanpa gesekan (<code>W_2 = W_1</code>), suku 2 dan 3 bernilai nol sehingga <strong><code>w_E = (C_1^2 − C_2^2)/2</code></strong>. Misalnya <code>C_1 = 400</code>, <code>C_2 = 150 m/s</code> memberi <strong><code>w_E = 68,75 kJ/kg</code></strong>. Latihan: suku mana yang menunjukkan reaksi? Jawaban: suku 2 dan suku 3.</p>
<h4>Batas Cakupan</h4><p>Tidak memasukkan rugi gesekan internal (disipasi viskos).</p>
<h4>Keterkaitan</h4><p>Membuktikan secara aljabar mengapa impuls <code>R = 0</code> dan reaksi <code>R &gt; 0</code>.</p>
<h4>Kesalahan umum</h4><p>Mengira suku <code>W_2^2 − W_1^2</code> juga harus positif pada turbin impuls murni.</p>
</details>
<details>
<summary><h3>D. Konsep <em>Rothalpy</em> pada Aliran Rotor Radial</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan kekekalan <em>rothalpy</em> untuk menghubungkan entalpi statis masuk dan keluar pada rotor yang jari-jarinya berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kekekalan <em>rothalpy</em> untuk menghubungkan entalpi statis masuk dan keluar pada rotor yang jari-jarinya berubah.</p>
<h4>Poin bahasan</h4><p>Pada aliran adiabatik di dalam rotor berputar tanpa gesekan, kuantitas <em>rothalpy</em> <strong><code>I = h + W^2/2 − u^2/2</code></strong> bernilai <strong>konstan</strong> dari <em>inlet</em> ke <em>outlet</em>.</p>
<h4>Definisi &amp; notasi</h4><p><code>h_1 + W_1^2/2 − u_1^2/2 = h_2 + W_2^2/2 − u_2^2/2</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi <code>u_1</code> dan <code>u_2</code> di jari-jari masuk dan keluar. 2. Gunakan kekekalan <em>rothalpy</em> untuk mencari <code>Δh_rotor = h_1 − h_2</code>. 3. Bandingkan dengan <code>Δh</code> total tingkat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada turbin radial <em>inward</em> (<code>u_1 = 320 m/s</code>, <code>u_2 = 160 m/s</code>) dengan <code>W_1 = 100 m/s</code>, <code>W_2 = 180 m/s</code>: <code>h_1 − h_2 = (180^2 − 100^2)/2 + (320^2 − 160^2)/2 = 11.200 + 38.400 = </code><strong><code>49,6 kJ/kg</code></strong>. Latihan: mengapa aliran ke dalam (<em>inward</em>) membantu turbin radial? Jawaban: karena suku <code>u_1^2 − u_2^2</code> positif menambah ekstraksi energi.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada rotor adiabatik tunak; mengabaikan perpindahan kalor dinding.</p>
<h4>Keterkaitan</h4><p>Esensial bagi analisis turbin radial dan Francis di Bab 4.</p>
<h4>Kesalahan umum</h4><p>Mengira entalpi stagnasi relatif <code>h_0r = h + W^2/2</code> tetap konstan padahal <code>r</code> berubah.</p>
</details>
<details>
<summary><h3>E. Konvensi Sudut Aliran (<code>α</code>, <code>β</code>) dari Arah Aksial vs Tangensial</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghindari kesalahan trigonometri (<code>sin</code> vs <code>cos</code>) dengan selalu mencatat referensi pengukuran sudut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari kesalahan trigonometri (<code>sin</code> vs <code>cos</code>) dengan selalu mencatat referensi pengukuran sudut.</p>
<h4>Poin bahasan</h4><p>Buku teks Eropa (Dixon) biasanya mengukur sudut <code>α, β</code> dari <strong>sumbu aksial</strong>, sedangkan buku turbin uap klasik mengukur dari <strong>sumbu tangensial</strong>. Perbedaan ini menukar <code>sin</code> dan <code>cos</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Jika <code>α</code> dari aksial: <code>C_u = C sin α</code>, <code>C_a = C cos α</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selalu gambar segitiga kecepatan di samping rumus. 2. Nyatakan secara eksplisit apakah <code>α = 0°</code> adalah arah aksial atau tangensial. 3. Cek kewajaran batas (<code>C_a &gt; 0</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>C_1 = 300 m/s</code> dan sudut <code>α_1 = 70°</code> dari <strong>aksial</strong> (setara <code>20°</code> dari tangensial): <strong><code>C_u1 = 300 sin 70° = 281,9 m/s</code></strong> dan <strong><code>C_a1 = 300 cos 70° = 102,6 m/s</code></strong>. Latihan: apa akibat jika tertukar memakai <code>cos 70°</code> untuk <code>C_u1</code>? Jawaban: kerja Euler anjlok hampir <code>3×</code> lebih kecil.</p>
<h4>Batas Cakupan</h4><p>Di seluruh buku ini, sudut diukur dari <strong>arah aksial</strong> kecuali dinyatakan lain.</p>
<h4>Keterkaitan</h4><p>Menjamin konsistensi rumus di Bab 3–13.</p>
<h4>Kesalahan umum</h4><p>Mencampur rumus sudut dari dua buku teks berbeda dalam satu perhitungan.</p>
</details>
<details>
<summary><h3>F. Analisis Gaya Tangensial dan Daya Poros dari Momentum Linier</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghubungkan persamaan Euler dengan hukum kedua Newton pada satu saluran sudu untuk mempermudah intuisi gaya dorong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan persamaan Euler dengan hukum kedua Newton pada satu saluran sudu untuk mempermudah intuisi gaya dorong.</p>
<h4>Poin bahasan</h4><p>Untuk turbin aksial (<code>r</code> tetap), gaya tangensial <strong><code>F_u</code></strong> yang mendorong baris sudu sama dengan laju aliran massa dikali perubahan kecepatan tangensial <strong><code>ΔC_u = C_u1 − C_u2</code></strong>. Daya poros langsung diperoleh dari <strong><code>P = F_u · u</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_u = ṁ (C_u1 − C_u2)</code>; <code>P = F_u · u = ṁ u (C_u1 − C_u2)</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung perubahan kecepatan <code>ΔC_u</code>. 2. Kalikan <code>ṁ</code> untuk memperoleh gaya dorong <code>F_u</code> (<code>N</code>). 3. Kalikan <code>F_u</code> dengan kecepatan keliling <code>u</code> (<code>m/s</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>ṁ = 18 kg/s</code>, <code>C_u1 = 380 m/s</code>, <code>C_u2 = −40 m/s</code>, dan <code>u = 180 m/s</code>: <strong><code>F_u = 18 × 420 = 7560 N</code></strong> dan <strong><code>P = 7560 × 180 = 1361 kW</code></strong>. Latihan: berapa torsi pada poros bila <code>r = 0,6 m</code>? Jawaban: <code>T = F_u × r = 4536 N·m</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus turbin aksial dengan <code>r_1 = r_2</code>.</p>
<h4>Keterkaitan</h4><p>Memperkuat intuisi mekanis persamaan Euler Bab 2/A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan kecepatan absolut <code>C_1 − C_2</code> alih-alih komponen tangensial <code>C_u1 − C_u2</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Turbin Impuls: Pelton, de Laval, dan Curtis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip konversi energi kinetik murni pada turbin impuls serta perancangan rasio kecepatan optimum.</p>
<details>
<summary><h3>A. Prinsip Turbin Impuls Murni (<code>R = 0</code>) dan Kecepatan Jet</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kecepatan semprotan jet keluar nosel pada turbin impuls ideal dan faktor rugi nosel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kecepatan semprotan jet keluar nosel pada turbin impuls ideal dan faktor rugi nosel.</p>
<h4>Poin bahasan</h4><p>Seluruh penurunan tekanan terjadi di <strong>nosel stasioner</strong>, mengubah entalpi atau <em>head</em> menjadi energi kinetik jet berkecepatan tinggi <strong><code>C_1</code></strong>. Tekanan statis di sekitar roda tetap atmosfer atau seragam.</p>
<h4>Definisi &amp; notasi</h4><p><code>C_1 = C_v √(2 g H)</code> (air) atau <code>C_1 = √(2 η_n Δh_s)</code> (uap) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan teoretis ideal dari head/entalpi. 2. Kalikan koefisien kecepatan nosel <code>C_v</code> (air <code>0,97–0,99</code>). 3. Cek apakah aliran uap melampaui kecepatan suara.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin Pelton pada head bersih <code>H = 400 m</code> dengan <code>C_v = 0,98</code>: <strong><code>C_1 = 0,98 √(2 × 9,81 × 400) = 86,8 m/s</code></strong>. Latihan: berapa <code>C_1</code> pada turbin uap de Laval dengan <code>Δh_s = 200 kJ/kg</code> dan <code>η_n = 0,95</code>? Jawaban: <code>√(2 × 0,95 × 200.000) = 616,4 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Rinci profil nosel konvergen-divergen supersonik dibahas pada mekanika fluida kompresibel.</p>
<h4>Keterkaitan</h4><p>Dasar desain roda Pelton, de Laval, dan Curtis.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>C_1 = √(2 Δh)</code> dalam <code>kJ/kg</code> tanpa mengalikan <code>1000</code> ke <code>J/kg</code>.</p>
</details>
<details>
<summary><h3>B. Turbin Pelton: Geometri <em>Bucket</em> Ganda dan Sudut Defleksi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa mangkuk Pelton berbentuk dua mangkuk simetris dengan pemisah (<em>splitter</em>) tajam di tengah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa mangkuk Pelton berbentuk dua mangkuk simetris dengan pemisah (<em>splitter</em>) tajam di tengah.</p>
<h4>Poin bahasan</h4><p>Semprotan air membelah simetris ke kiri dan kanan untuk <strong>meniadakan gaya dorong aksial</strong> pada poros. Sudut defleksi ideal <code>180°</code> dibatasi menjadi <strong><code>160–165°</code></strong> agar air buang tidak menghantam punggung mangkuk berikutnya.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_u = ρ Q (C_1 − u)(1 − k cos θ)</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan relatif masuk <code>W_1 = C_1 − u</code>. 2. Masukkan faktor gesekan mangkuk <code>k = W_2 / W_1</code> (<code>0,85–0,95</code>) dan sudut defleksi <code>θ</code>. 3. Kalikan <code>F_u</code> dengan <code>u</code> untuk daya rotor.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Pelton dengan <code>Q = 0,5 m³/s</code>, <code>C_1 = 80 m/s</code>, <code>u = 38 m/s</code>, <code>k = 0,90</code>, <code>θ = 165°</code> (<code>cos 165° = −0,966</code>): <code>F_u = 1000 × 0,5 × 42 × (1 + 0,869) = 39,25 kN</code>, sehingga <strong><code>P = 39,25 × 38 = 1491 kW</code></strong>. Latihan: apa yang terjadi jika <code>u = C_1</code>? Jawaban: jet tidak mampu mengejar mangkuk sehingga daya <code>0</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup analisis kelelahan <em>bucket</em> atau <em>water hammer</em> pipa pesat.</p>
<h4>Keterkaitan</h4><p>Turbin air head tinggi utama (<code>H &gt; 300 m</code>) yang dibahas lanjut di Buku 76.</p>
<h4>Kesalahan umum</h4><p>Menggunakan sudut defleksi <code>180°</code> mutlak seolah air bisa menembus mangkuk belakang.</p>
</details>
<details>
<summary><h3>C. Rasio Kecepatan Optimum (<code>u / C_1 ≈ 0,5</code>) pada Impuls</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuktikan bahwa efisiensi hidraulik turbin impuls satu tingkat memuncak ketika kecepatan sudu separuh kecepatan jet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa efisiensi hidraulik turbin impuls satu tingkat memuncak ketika kecepatan sudu separuh kecepatan jet.</p>
<h4>Poin bahasan</h4><p>Dengan menurunkan fungsi <code>η_h = 2 (u/C_1)(1 − u/C_1)(1 − k cos θ)</code> terhadap rasio <code>u/C_1</code>, maksimum teoretis dicapai pada <strong><code>u / C_1 = 0,5</code></strong> (di praktik <strong><code>0,45–0,47</code></strong> akibat gesekan angin).</p>
<h4>Definisi &amp; notasi</h4><p><code>η_h,max = (1 − k cos θ) / 2</code> pada <code>u / C_1 = 0,5</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio <code>φ = u / C_1</code>. 2. Bandingkan dengan titik optimum <code>0,46</code>. 3. Hitung efisiensi sudu aktual.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>θ = 165°</code> dan <code>k = 0,90</code>, efisiensi hidraulik puncak adalah <strong><code>η_h,max = (1 + 0,869)/2 = 93,5%</code></strong>. Jika <code>u = 0,46 C_1</code> (<code>C_1 = 86,8 m/s</code>), kecepatan keliling roda <strong><code>u = 39,9 m/s</code></strong>. Latihan: bagaimana diameter roda <code>D</code> dihitung jika <code>N = 600 rpm</code>? Jawaban: <code>D = 60 u / (π N) = 1,27 m</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus impuls satu tingkat (berbeda dari reaksi <code>50%</code>).</p>
<h4>Keterkaitan</h4><p>Menjelaskan keterbatasan putaran ekstrem turbin de Laval.</p>
<h4>Kesalahan umum</h4><p>Mengira efisiensi maksimum impuls terjadi saat <code>u = C_1</code>.</p>
</details>
<details>
<summary><h3>D. Turbin de Laval (Satu Tingkat Impuls Uap)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis mengapa turbin de Laval membutuhkan putaran sangat tinggi untuk mengekstraksi seluruh entalpi dalam satu tingkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis mengapa turbin de Laval membutuhkan putaran sangat tinggi untuk mengekstraksi seluruh entalpi dalam satu tingkat.</p>
<h4>Poin bahasan</h4><p>Turbin <strong>de Laval</strong> mengonversi seluruh penurunan tekanan uap dalam satu baris nosel ke jet supersonik. Akibatnya <code>u_opt ≈ 0,5 C_1</code> memaksa kecepatan sudu menembus <strong><code>500–600 m/s</code></strong> yang menuntut putaran <code>&gt; 20.000 rpm</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>u_opt = (C_1 sin α_1) / 2</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>C_1</code> dari ekspansi penuh satu tingkat. 2. Evaluasi <code>u_opt = 0,5 C_1 sin α_1</code>. 3. Bandingkan dengan batas tegangan tarik sudu.</p>
<h4>Contoh &amp; latihan</h4><p>Uap dengan <code>Δh = 500 kJ/kg</code> memberi <code>C_1 = 1000 m/s</code> (<code>α_1 = 70°</code>): <strong><code>u_opt = 0,5 × 1000 × 0,94 = 470 m/s</code></strong>. Pada <code>D = 0,3 m</code>, putaran mencapai <strong><code>30.000 rpm</code></strong>! Latihan: mengapa de Laval hanya dipakai pada daya kecil? Jawaban: batas kecepatan tip dan kebutuhan <em>gearbox</em> reduksi mahal.</p>
<h4>Batas Cakupan</h4><p>Digantikan oleh susunan multi-tingkat pada pembangkit daya besar.</p>
<h4>Keterkaitan</h4><p>Menjadi motivasi lahirnya turbin Curtis dan Rateau di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengira de Laval tetap efisien bila dijalankan pada <code>3000 rpm</code> dengan diameter kecil.</p>
</details>
<details>
<summary><h3>E. Turbin Curtis (<em>Velocity-Compounded</em> Dua Baris Rotor)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bagaimana penambahan sudu pembalik stasioner dan baris rotor kedua menurunkan kecepatan keliling optimum menjadi separuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bagaimana penambahan sudu pembalik stasioner dan baris rotor kedua menurunkan kecepatan keliling optimum menjadi separuh.</p>
<h4>Poin bahasan</h4><p>Turbin <strong>Curtis</strong> menempatkan dua baris rotor pada satu cakram yang dipisahkan oleh satu baris sudu pengarah stasioner (<em>guide vane</em>). Ini menurunkan kecepatan sudu optimum dari <code>0,5 C_1</code> menjadi <strong><code>u / C_1 ≈ 0,25</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>u_opt ≈ (C_1 sin α_1) / 4</code> (2 baris rotor) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>C_1</code> penuh keluar nosel. 2. Evaluasi pembagian kecepatan <code>u_opt ≈ 0,25 C_1</code>. 3. Perkirakan porsi kerja baris 1 (<code>~75%</code>) dan baris 2 (<code>~25%</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>C_1 = 1000 m/s</code> (<code>α_1 = 70°</code>), turbin Curtis hanya butuh <strong><code>u_opt ≈ 235 m/s</code></strong> (separuh de Laval!). Karena putaran lebih aman, ia sering dipasang sebagai <strong>tingkat pengatur pertama</strong> (<em>governing stage</em>) turbin uap besar. Latihan: mengapa efisiensi Curtis lebih rendah daripada Rateau? Jawaban: karena kecepatan relatif sangat tinggi menimbulkan rugi gesekan kuadratik.</p>
<h4>Batas Cakupan</h4><p>Detail <em>velocity compounding</em> lebih dari 2 baris jarang dipakai karena rugi besar.</p>
<h4>Keterkaitan</h4><p>Dihubungkan ke <em>compounding</em> multi-tingkat Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menyangka kedua baris rotor Curtis memikul beban kerja masing-masing <code>50%</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Turbin Reaksi: Francis, Kaplan, Parsons, dan Heron</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas turbin yang terus mengekspansi fluida dan menurunkan tekanan di dalam kanal rotor yang menyempit.</p>
<details>
<summary><h3>A. Prinsip Turbin Reaksi dan Efek <em>Nozzle</em> di dalam Rotor</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami bagaimana kanal sudu rotor berbentuk konvergen mempercepat aliran relatif <code>W_2 &gt; W_1</code> sehingga menghasilkan gaya reaksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana kanal sudu rotor berbentuk konvergen mempercepat aliran relatif <code>W_2 &gt; W_1</code> sehingga menghasilkan gaya reaksi.</p>
<h4>Poin bahasan</h4><p>Pada <strong>turbin reaksi</strong>, tekanan statis turun tidak hanya di stator tetapi juga di <strong>rotor</strong>. Percepatan fluida relatif (<code>W_2 &gt; W_1</code>) menimbulkan gaya dorong balik (prinsip aksi-reaksi Newton) yang memutar poros.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δh_rotor = (W_2^2 − W_1^2)/2 + (u_1^2 − u_2^2)/2</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan tekanan <code>P_1 &gt; P_2</code> di kedua sisi rotor. 2. Cek bahwa luas kanal keluar lebih sempit daripada masuk (<code>W_2 &gt; W_1</code>). 3. Hitung gaya aksial tambahan akibat beda tekanan.</p>
<h4>Contoh &amp; latihan</h4><p>Di dalam rotor reaksi aksial dengan <code>W_1 = 120 m/s</code> dan <code>W_2 = 260 m/s</code>: <strong><code>Δh_rotor = (260^2 − 120^2)/2 = 26,6 kJ/kg</code></strong>. Latihan: mengapa <em>tip clearance</em> jauh lebih kritis pada turbin reaksi daripada impuls? Jawaban: karena perbedaan tekanan memaksa fluida bocor melewati celah ujung sudu.</p>
<h4>Batas Cakupan</h4><p>Analisis celah kebocoran tip dirinci di Bab 11.</p>
<h4>Keterkaitan</h4><p>Lawan langsung turbin impuls Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mengira turbin reaksi boleh beroperasi tanpa <em>casing</em> penuh bertekanan.</p>
</details>
<details>
<summary><h3>B. Turbin Heron (Lengan Reaksi Murni <code>R = 1</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung torsi dan efisiensi dasar penyemprot berputar Heron sebagai contoh paling murni turbin reaksi <code>100%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung torsi dan efisiensi dasar penyemprot berputar Heron sebagai contoh paling murni turbin reaksi <code>100%</code>.</p>
<h4>Poin bahasan</h4><p>Turbin <strong>Heron</strong> (seperti <em>lawn sprinkler</em>) menyemprotkan air atau uap secara tangensial dari ujung lengan berputar. Tekanan turun seluruhnya di nosel <strong>yang ikut berputar</strong> (<code>R = 1</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>T = ṁ r (W_2 − u)</code>; <code>η = 2 u (W_2 − u) / W_2^2</code> (tanpa efek sentrifugal pada <code>W_2</code>; puncak <code>0,50</code> pada <code>u = W_2 / 2</code>) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan kecepatan keluar relatif <code>W_2</code> dari beda tekanan di dalam lengan. 2. Hitung kecepatan absolut keluar <code>C_2 = W_2 − u</code>. 3. Evaluasi torsi dari <code>ṁ r C_2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>ṁ = 2 kg/s</code>, <code>r = 0,25 m</code>, <code>W_2 = 20 m/s</code>, dan <code>u = 10 m/s</code>: <code>C_2 = 10 m/s</code>, sehingga <strong><code>T = 2 × 0,25 × 10 = 5 N·m</code></strong> dan <strong><code>P = 5 × (10/0,25) = 200 W</code></strong>. Latihan: berapa efisiensi saat <code>u = W_2</code>? Jawaban: <code>0%</code> karena <code>T = 0</code> dan <code>P = 0</code> pada <code>u = W_2</code> (puncak efisiensi <code>50%</code> tercapai saat <code>u = W_2 / 2</code>).</p>
<h4>Batas Cakupan</h4><p>Bentuk edukatif; bukan desain turbin pembangkit modern.</p>
<h4>Keterkaitan</h4><p>Membantu membedakan <code>R = 0</code> (Pelton) dari <code>R = 1</code> (Heron).</p>
<h4>Kesalahan umum</h4><p>Menganggap jet keluar Heron selalu berlawanan penuh tanpa mengurangi kecepatan sudu <code>u</code>.</p>
</details>
<details>
<summary><h3>C. Turbin Parsons (<code>R = 50%</code> Simetris)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis keuntungan segitiga kecepatan simetris pada tingkat turbin reaksi <code>50%</code> Parsons.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis keuntungan segitiga kecepatan simetris pada tingkat turbin reaksi <code>50%</code> Parsons.</p>
<h4>Poin bahasan</h4><p>Pada <strong>turbin Parsons</strong> (<code>R = 0,50</code>), profil sudu stator dan rotor identik namun berkebalikan arah (<code>α_1 = β_2</code> dan <code>β_1 = α_2</code>). Kecepatan keliling optimumnya mencapai <strong><code>u / C_1 ≈ cos(90° − α_1) = sin α_1</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>φ_opt = (u / C_1)_opt = sin α_1</code> (sudut dari aksial) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Samakan geometri <code>α_1 = β_2</code> dan <code>α_2 = β_1</code>. 2. Evaluasi <code>u_opt = C_1 sin α_1</code>. 3. Cek bahwa energi kinetik keluar <code>C_2</code> bernilai minimum.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>C_1 = 220 m/s</code> dan <code>α_1 = 70°</code> (<code>sin 70° = 0,94</code>): <strong><code>u_opt = 206,8 m/s</code></strong> (nyaris <code>2×</code> lebih tinggi dari impuls satu tingkat <code>103 m/s</code>!). Latihan: apa keunggulan terbesar <code>50%</code> reaksi? Jawaban: profil sudu stator dan rotor seragam serta efisiensi aerodinamika tinggi (<code>~90%</code>).</p>
<h4>Batas Cakupan</h4><p>Standar pada tingkat tekanan menengah-rendah turbin uap besar.</p>
<h4>Keterkaitan</h4><p>Dibandingkan langsung dengan turbin impuls di Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>u_opt = 0,5 C_1</code> untuk turbin reaksi <code>50%</code>.</p>
</details>
<details>
<summary><h3>D. Turbin Francis (<em>Radial-Inward</em> / <em>Mixed-Flow</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan bagaimana <em>guide vane</em> (<em>wicket gate</em>) yang dapat diatur mengontrol daya turbin Francis pada beban parsial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana <em>guide vane</em> (<em>wicket gate</em>) yang dapat diatur mengontrol daya turbin Francis pada beban parsial.</p>
<h4>Poin bahasan</h4><p>Turbin <strong>Francis</strong> bekerja pada <em>head</em> menengah (<code>40–500 m</code>) dengan aliran masuk radial melalui <em>spiral casing</em> dan <em>wicket gate</em>, lalu belok menjadi aksial di <em>runner</em> dan turun ke <em><strong>draft tube</strong></em>.</p>
<h4>Definisi &amp; notasi</h4><p><code>w_E = u_1 C_u1</code> (bila desain aliran keluar murni aksial, <code>C_u2 = 0</code>) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <em>draft tube</em> terpasang di bawah <em>runner</em> untuk memulihkan tekanan. 2. Gunakan sudut <em>wicket gate</em> untuk menyesuaikan <code>C_u1</code>. 3. Verifikasi <code>C_u2 ≈ 0</code> pada titik desain (BEP).</p>
<h4>Contoh &amp; latihan</h4><p>Turbin Francis dengan <code>u_1 = 28 m/s</code>, <code>C_u1 = 24 m/s</code>, dan <code>C_u2 = 0</code>: <strong><code>w_E = 28 × 24 = 672 J/kg</code></strong> (setara head efektif <code>68,5 m</code>). Latihan: mengapa efisiensi Francis tetap tinggi (<code>&gt; 92%</code>)? Jawaban: karena sudut <em>wicket gate</em> menjaga aliran masuk tetap mulus terhadap <em>runner</em>.</p>
<h4>Batas Cakupan</h4><p>Pengenalan arsitektur; detail kavitasi dan <em>draft tube</em> diperdalam di Buku 76.</p>
<h4>Keterkaitan</h4><p>Menunjukkan implementasi <em>rothalpy</em> Bab 2/D.</p>
<h4>Kesalahan umum</h4><p>Mengira turbin Francis tetap dapat bekerja dengan baik bila tekanan keluar dibiarkan terbuka tanpa <em>draft tube</em>.</p>
</details>
<details>
<summary><h3>E. Turbin Kaplan (<em>Double-Regulated Axial Propeller</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan keuntungan sudut sudu <em>runner</em> yang dapat diubah bersamaan dengan <em>wicket gate</em> pada <em>head</em> rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan keuntungan sudut sudu <em>runner</em> yang dapat diubah bersamaan dengan <em>wicket gate</em> pada <em>head</em> rendah.</p>
<h4>Poin bahasan</h4><p>Turbin <strong>Kaplan</strong> adalah turbin reaksi aksial berhead rendah (<code>5–70 m</code>) dan debit sangat besar. Sudu rotornya berbentuk baling-baling yang <strong>sudut pitch-nya dapat diatur</strong> untuk menjaga efisiensi di beban <code>30–100%</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>N_s</code> tinggi (<code>&gt; 300 rpm·kW^0,5 / m^1,25</code>); efisiensi datar di beban parsial (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan sudut <em>wicket gate</em> untuk mengatur debit <code>Q</code>. 2. Sinkronkan sudut sudu <em>runner</em> agar aliran relatif <code>W_1</code> tidak mengalami <em>stall</em>. 3. Pantau batas kavitasi pada bagian belakang sudu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bendungan <em>run-of-river</em> (<code>H = 18 m</code>, <code>Q = 120 m³/s</code>), turbin <strong>Kaplan</strong> mempertahankan efisiensi <strong><code>~90%</code></strong> bahkan saat debit turun ke <code>50%</code>, sedangkan baling-baling tetap (<em>propeller</em>) anjlok ke <code>~65%</code>. Latihan: mengapa <em>runner</em> Kaplan biasanya hanya punya <code>4–6</code> sudu? Jawaban: untuk meminimalkan rugi gesekan permukaan pada debit sangat besar.</p>
<h4>Batas Cakupan</h4><p>Pilihan turbin air <em>low-head</em> lainnya (Bulb, Crossflow) ada di Buku 76.</p>
<h4>Keterkaitan</h4><p>Melengkapi spektrum turbin reaksi bersama Francis dan Parsons.</p>
<h4>Kesalahan umum</h4><p>Menganggap sudut sudu Kaplan selalu tetap seperti turbin uap aksial.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Keseimbangan Gaya Aksial dan Gaya Radial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis gaya dorong hidrolik dan aerodinamik yang harus ditahan bantalan poros atau dinetralkan secara geometri.</p>
<details>
<summary><h3>A. Penyebab Gaya Aksial (<em>Axial Thrust</em>) pada Turbin Reaksi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung besar gaya dorong aksial akibat beda tekanan statis di antara sisi hulu dan hilir cakram rotor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung besar gaya dorong aksial akibat beda tekanan statis di antara sisi hulu dan hilir cakram rotor.</p>
<h4>Poin bahasan</h4><p>Karena tekanan statis turun melintasi rotor reaksi, selisih tekanan <code>(P_1 − P_2)</code> bekerja pada seluruh luas penampang cakram <strong><code>A_disk</code></strong>, menciptakan gaya aksial yang dapat mencapai puluhan ton!</p>
<h4>Definisi &amp; notasi</h4><p><code>F_aksial = ΔP_disk · A_disk + ṁ (C_a1 − C_a2)</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya tekanan <code>(P_1 − P_2) A_disk</code>. 2. Tambahkan suku momentum aksial <code>ṁ (C_a1 − C_a2)</code>. 3. Pastikan arah gaya terhadap bantalan aksial (<em>thrust bearing</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Cakram rotor berluas <code>A = 0,5 m²</code> mengalami <code>ΔP = 400 kPa</code> (asumsi <code>C_a1 = C_a2</code>): <strong><code>F_aksial = 400.000 × 0,5 = 200 kN</code></strong> (<code>≈ 20,4 ton</code>!). Latihan: mengapa turbin impuls murni jauh lebih ringan gaya aksialnya? Jawaban: karena <code>P_1 ≈ P_2</code> di kedua sisi cakram.</p>
<h4>Batas Cakupan</h4><p>Beban gravitasi rotor vertikal pada PLTA (Kaplan/Francis) dihitung terpisah.</p>
<h4>Keterkaitan</h4><p>Kritis untuk keandalan bantalan dorong (<em>thrust bearing</em>).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan beda tekanan di cakram dan hanya menghitung momentum aksial <code>ṁ ΔC_a</code>.</p>
</details>
<details>
<summary><h3>B. Piston Penyeimbang (<em>Balance Piston / Dummy Piston</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merancang diameter <em>balance piston</em> untuk mengompensasi sebagian besar gaya aksial turbin reaksi uap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang diameter <em>balance piston</em> untuk mengompensasi sebagian besar gaya aksial turbin reaksi uap.</p>
<h4>Poin bahasan</h4><p>Pada turbin uap reaksi, <strong>piston penyeimbang</strong> dipasang di sisi hulu poros dan dihubungkan ke tekanan buang melalui pipa penyeimbang. Beda tekanan melawan arah gaya aksial sudu secara otomatis.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_net = F_sudu − (P_1 − P_buang) A_piston</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan total <code>F_sudu</code> pada beban puncak. 2. Pilih <code>A_piston</code> agar menetralkan <code>80–90%</code> gaya. 3. Biarkan <code>10–20%</code> sisa gaya kecil menahan bantalan tetap terbebani stabil.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>F_sudu = 200 kN</code> dan <code>(P_1 − P_buang) = 800 kPa</code>, luas piston penyeimbang untuk menahan <code>85%</code> (<code>170 kN</code>) adalah <strong><code>A_piston = 170/800 = 0,213 m²</code></strong> (<code>D ≈ 0,52 m</code>). Latihan: mengapa tidak dibuat <code>100%</code> nol tepat? Jawaban: agar poros tidak berayun (<em>axial shuttle</em>) bolak-balik pada beban transien.</p>
<h4>Batas Cakupan</h4><p>Rugi kebocoran labirin pada <em>balance piston</em> dibahas pada desain segel.</p>
<h4>Keterkaitan</h4><p>Solusi praktis atas masalah gaya aksial Bab 5/A.</p>
<h4>Kesalahan umum</h4><p>Membuat piston penyeimbang tepat <code>100%</code> tanpa memikirkan perubahan tekanan saat <em>start-up</em>.</p>
</details>
<details>
<summary><h3>C. Susunan <em>Double-Flow</em> (Aliran Ganda Simetris)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan bagaimana turbin uap tekanan rendah (LP) meniadakan gaya aksial dengan membagi aliran ke kiri dan kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana turbin uap tekanan rendah (LP) meniadakan gaya aksial dengan membagi aliran ke kiri dan kanan.</p>
<h4>Poin bahasan</h4><p>Pada konfigurasi <em><strong>double-flow</strong></em>, fluida masuk tepat di tengah <em>casing</em> lalu mengalir simetris ke kedua sisi berlawanan. Gaya aksial kiri dan kanan saling meniadakan secara alami sekaligus <strong>mengurangi panjang sudu</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_aksial,net = F_kiri − F_kanan ≈ 0</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bagi laju massa total <code>ṁ / 2</code> ke tiap sisi. 2. Pastikan ukuran dan sudut kedua sisi identik. 3. Cek gaya sisa akibat asimetri minor saat beban parsial.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah turbin LP <code>400 MW</code> memiliki <code>ṁ = 240 kg/s</code>. Dengan <em>double-flow</em>, tiap sisi hanya mengalirkan <strong><code>120 kg/s</code></strong>, memotong luas anulus yang diperlukan menjadi <strong>separuhnya</strong> sekaligus menetralkan ratusan ton gaya aksial! Latihan: mengapa <code>double-flow</code> jarang dipakai di bagian HP bertekanan tinggi? Jawaban: karena debit volume kecil dan <em>casing</em> menjadi terlalu rumit.</p>
<h4>Batas Cakupan</h4><p>Umum pada turbin uap LP pembangkit besar dan <em>turbofan</em> tertentu.</p>
<h4>Keterkaitan</h4><p>Alternatif mekanis <em>balance piston</em>.</p>
<h4>Kesalahan umum</h4><p>Mengira aliran ganda menggandakan jatuh entalpi <code>Δh</code>.</p>
</details>
<details>
<summary><h3>D. Gaya Radial dan Beban Tak Seimbang pada <em>Volute</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis timbulnya gaya radial pada rotor turbin radial atau <em>spiral casing</em> ketika beroperasi di luar titik desain (<em>off-design</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis timbulnya gaya radial pada rotor turbin radial atau <em>spiral casing</em> ketika beroperasi di luar titik desain (<em>off-design</em>).</p>
<h4>Poin bahasan</h4><p>Saat turbin <em>spiral casing</em> beroperasi tepat pada titik efisiensi terbaik (<strong>BEP</strong>), distribusi tekanan keliling seragam (<code>F_radial ≈ 0</code>). Pada debit rendah atau berlebih, tekanan menjadi asimetris dan menimbulkan <strong>gaya radial</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_rad = K_r ΔP D B</code> (pendekatan empiris <em>off-design</em>) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek rasio debit <code>Q / Q_BEP</code>. 2. Evaluasi eksentrisitas tekanan di sekitar <em>cutwater/tongue</em>. 3. Hitung lendutan poros terhadap celah labirin.</p>
<h4>Contoh &amp; latihan</h4><p>Bila <em>scroll</em> turbin radial berdiameter <code>0,4 m</code> dan lebar <code>0,08 m</code> memiliki <code>ΔP = 300 kPa</code> dan faktor asimetri <code>K_r = 0,15</code> saat <em>off-design</em>: <strong><code>F_rad = 0,15 × 300.000 × 0,4 × 0,08 = 1,44 kN</code></strong>. Latihan: apa fungsi <em>double volute</em>? Jawaban: membagi saluran menjadi dua <code>180°</code> simetris sehingga gaya radial saling meniadakan.</p>
<h4>Batas Cakupan</h4><p>Juga dipengaruhi ketidakseimbangan massa dinamis rotor.</p>
<h4>Keterkaitan</h4><p>Menjelaskan kebutuhan <em>radial bearing</em> dan <em>double volute</em>.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan gaya radial selalu nol pada seluruh rentang debit operasi.</p>
</details>
<details>
<summary><h3>E. Lubang Penyeimbang (<em>Balance Holes</em>) pada Cakram Rotor</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami penggunaan lubang penyeimbang di dekat hub cakram rotor untuk menyamakan tekanan kedua sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami penggunaan lubang penyeimbang di dekat hub cakram rotor untuk menyamakan tekanan kedua sisi.</p>
<h4>Poin bahasan</h4><p>Dengan melubangi cakram di dekat hub (<em>balance holes</em>), fluida bocor bertekanan tinggi dapat menyeberang ke sisi belakang cakram sehingga memperkecil <code>ΔP</code> bersih.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_hole = C_d A_hole √(2 ΔP / ρ)</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya aksial sisa tanpa lubang. 2. Tentukan ukuran dan jumlah lubang simetris. 3. Pastikan kebocoran massa lewat lubang masih di bawah <code>1–2%</code> dari <code>ṁ</code> total.</p>
<h4>Contoh &amp; latihan</h4><p>Empat lubang berdiameter <code>20 mm</code> (<code>A_tot = 1,26×10^-3 m²</code>, <code>C_d = 0,65</code>) pada <code>ΔP = 200 kPa</code> (air) mengalirkan <strong><code>Q = 0,65 × 1,26×10^-3 × √(400) = 0,016 m³/s</code></strong>. Latihan: apa kerugian memakai lubang penyeimbang? Jawaban: sedikit rugi volumetrik dan penurunan efisiensi sekitar <code>0,5–1%</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak dipakai pada turbin uap HP besar di mana celah dikontrol memakai segel labirin.</p>
<h4>Keterkaitan</h4><p>Melengkapi opsi mitigasi gaya aksial Bab 5.</p>
<h4>Kesalahan umum</h4><p>Membuat lubang terlalu besar sehingga mengorbankan efisiensi volumetrik secara drastis.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Bilangan Tak Berdimensi dan Kecepatan Spesifik (N_s)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan hukum kemiripan (<em>affinity laws</em>) dan indeks kecepatan spesifik sebagai kompas awal pemilihan tipe turbin.</p>
<details>
<summary><h3>A. Analisis Dimensi untuk Turbomachineri (<code>Π</code>-Buckingham)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan kelompok tak berdimensi utama (<code>φ</code>, <code>ψ</code>, <code>η</code>, <code>Re</code>, <code>M</code>) dari variabel daya, putaran, diameter, dan fluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan kelompok tak berdimensi utama (<code>φ</code>, <code>ψ</code>, <code>η</code>, <code>Re</code>, <code>M</code>) dari variabel daya, putaran, diameter, dan fluida.</p>
<h4>Poin bahasan</h4><p>Performa seluruh keluarga turbin yang <strong>sebangun secara geometris</strong> dapat diringkas hanya dengan beberapa parameter tak berdimensi: <strong>koefisien aliran <code>φ</code></strong>, <strong>koefisien beban/head <code>ψ</code></strong>, dan <strong>efisiensi <code>η</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>φ = Q / (N D^3)</code>; <code>ψ = g H / (N^2 D^2)</code>; <code>C_P = P / (ρ N^3 D^5)</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan satuan konsisten (<code>N</code> dalam <code>rad/s</code> atau <code>rev/s</code>, <code>D</code> dalam <code>m</code>). 2. Hitung <code>φ</code>, <code>ψ</code>, dan <code>C_P</code>. 3. Bandingkan model skala kecil dan prototipe penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Jika model skala <code>1:5</code> berputar pada <code>N_m = 1000 rpm</code> dan diuji pada <code>Q_m = 0,1 m³/s</code>, prototipe penuh (<code>D_p = 5 D_m</code>) pada putaran <code>N_p = 200 rpm</code> akan memiliki debit <strong><code>Q_p = 0,1 × (200/1000) × 5^3 = 2,5 m³/s</code></strong>. Latihan: mengapa uji model laboratorium wajib dilakukan? Jawaban: menghemat biaya dan memverifikasi desain sebelum membuat turbin raksasa.</p>
<h4>Batas Cakupan</h4><p>Efek perbedaan <code>Re</code> dan kekasaran permukaan dibahas pada koreksi skala.</p>
<h4>Keterkaitan</h4><p>Dasar pengujian model turbin PLTA.</p>
<h4>Kesalahan umum</h4><p>Mencampur <code>rpm</code> dan <code>rad/s</code> tanpa konversi saat menghitung <code>φ</code> atau <code>ψ</code>.</p>
</details>
<details>
<summary><h3>B. Kecepatan Spesifik (<code>N_s</code>) Berbasis Daya dan Tak Berdimensi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung angka <code>N_s</code> untuk memetakan kecocokan turbin impuls (Pelton) hingga reaksi aksial (Kaplan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung angka <code>N_s</code> untuk memetakan kecocokan turbin impuls (Pelton) hingga reaksi aksial (Kaplan).</p>
<h4>Poin bahasan</h4><p><strong>Kecepatan spesifik <code>N_s</code></strong> adalah kecepatan putar sebuah turbin sebangun yang menghasilkan daya <code>1 kW</code> pada head <code>1 m</code> (atau versi tak berdimensi <code>ω_s</code>!). <code>N_s</code> rendah identik dengan Pelton; <code>N_s</code> tinggi identik dengan Kaplan.</p>
<h4>Definisi &amp; notasi</h4><p><code>N_s = N √P / H^(5/4)</code> (<code>rpm, kW, m</code>); <code>ω_s = ω √(P/ρ) / (g H)^(5/4)</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan satuan <code>N</code> (<code>rpm</code>), <code>P</code> (<code>kW</code>), dan <code>H</code> (<code>m</code>). 2. Hitung <code>N_s</code>. 3. Baca jenis turbin pada tabel pemetaan <code>N_s</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin dengan <code>N = 500 rpm</code>, <code>P = 2000 kW</code>, dan <code>H = 100 m</code>: <code>H^(5/4) = 316,2</code>, <code>√P = 44,72</code>, sehingga <strong><code>N_s = 500 × 44,72 / 316,2 = 70,7</code></strong>. Ini jatuh tepat di zona <strong>Francis</strong> (biasanya <code>50–300</code>)! Latihan: tipe apa bila <code>N_s = 18</code>? Jawaban: <strong>Pelton</strong> satu nosel.</p>
<h4>Batas Cakupan</h4><p>Seleksi hidro terperinci (jumlah nosel, <em>specific diameter</em> <code>D_s</code>) ada di Buku 76.</p>
<h4>Keterkaitan</h4><p>Penghubung kuantitatif seluruh tipe turbin di Bab 3–4.</p>
<h4>Kesalahan umum</h4><p>Membandingkan nilai <code>N_s</code> versi AS (<code>hp, ft</code>) langsung dengan versi SI (<code>kW, m</code>).</p>
</details>
<details>
<summary><h3>C. Pemetaan Spektrum <code>N_s</code>: Pelton → Francis → Kaplan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali rentang tipikal <code>N_s</code> dan hubungannya dengan bentuk <em>runner</em> serta rasio head terhadap debit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali rentang tipikal <code>N_s</code> dan hubungannya dengan bentuk <em>runner</em> serta rasio head terhadap debit.</p>
<h4>Poin bahasan</h4><p>Seiring kenaikan <code>N_s</code>, turbin berubah dari roda sempit berdiameter besar (<strong>Pelton</strong>, <code>10–60</code>), ke runner radial-aksial (<strong>Francis</strong>, <code>60–300</code>), hingga baling-baling lebar (<strong>Kaplan</strong>, <code>300–1000</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Klasifikasi SI: Pelton <code>10–60</code>; Francis <code>60–300</code>; Kaplan <code>300–1000</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>N_s</code> dari spesifikasi lokasi. 2. Identifikasi zona tumpang tindih (<code>~50–70</code> dan <code>~280–350</code>). 3. Cek apakah menambah jumlah nosel Pelton atau mengganti putaran generator mengubah <code>N_s</code>.</p>
<h4>Contoh &amp; latihan</h4><p>PLTA <code>H = 250 m</code>, <code>P = 10.000 kW</code>, <code>N = 600 rpm</code>: <code>H^(5/4) = 994,1</code>, sehingga <strong><code>N_s = 600 × 100 / 994,1 = 60,4</code></strong> — zona transisi Pelton multi-nosel vs Francis head tinggi! Latihan: mengapa <code>N_s</code> turbin uap/gas dihitung per tingkat menggunakan <code>Q_out</code>? Jawaban: karena volume spesifik fluida berubah drastis antar-tingkat.</p>
<h4>Batas Cakupan</h4><p>Peta seleksi lengkap dan kurva <code>η(N_s)</code> dibahas pada Buku 76.</p>
<h4>Keterkaitan</h4><p>Membantu merancang keputusan awal tanpa simulasi CFD.</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu nilai <code>N_s</code> untuk memaksa turbin Pelton di sungai berhead <code>10 m</code>.</p>
</details>
<details>
<summary><h3>D. Hukum Kesebangunan (<em>Affinity Laws</em>) untuk Turbin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memprediksi perubahan debit, daya, dan putaran sebuah turbin tertentu ketika <em>head</em> berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi perubahan debit, daya, dan putaran sebuah turbin tertentu ketika <em>head</em> berubah.</p>
<h4>Poin bahasan</h4><p>Untuk turbin berdiameter tetap (<code>D</code> konstan) yang beroperasi pada <strong>efisiensi sama</strong>, debit sebanding dengan <code>N</code>, head sebanding dengan <code>N^2</code>, dan daya sebanding dengan <strong><code>N^3</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_2/Q_1 = N_2/N_1</code>; <code>H_2/H_1 = (N_2/N_1)^2</code>; <code>P_2/P_1 = (N_2/N_1)^3</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio kecepatan <code>r = N_2 / N_1</code> (atau <code>√(H_2/H_1)</code>). 2. Skalakan <code>Q</code> dengan <code>r</code>, <code>H</code> dengan <code>r^2</code>, dan <code>P</code> dengan <code>r^3</code>. 3. Pastikan <code>N_2</code> tetap dekat sinkronisasi generator.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah turbin menghasilkan <code>500 kW</code> pada <code>H_1 = 25 m</code> dan <code>N_1 = 600 rpm</code>. Bila head naik ke <code>H_2 = 36 m</code> (<code>r = √(36/25) = 1,2</code>), putaran optimum naik ke <strong><code>720 rpm</code></strong> dan daya menjadi <strong><code>500 × 1,2^3 = 864 kW</code></strong>. Latihan: berapa kenaikan persen debit? Jawaban: <code>20%</code> (<code>1,2×</code>).</p>
<h4>Batas Cakupan</h4><p>Asumsi efisiensi tidak berubah dan tidak terjadi kavitasi.</p>
<h4>Keterkaitan</h4><p>Alat cepat evaluasi operasi musiman waduk.</p>
<h4>Kesalahan umum</h4><p>Mengira daya berubah linier terhadap perubahan head alih-alih <code>H^(3/2)</code>.</p>
</details>
<details>
<summary><h3>E. Koefisien Aliran (<code>φ</code>) dan Koefisien Beban (<code>ψ</code>) pada Turbin Aksial</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengevaluasi desain aerodinamika tingkat turbin uap/gas menggunakan pasangan <code>(φ, ψ)</code> pada diagram Smith.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi desain aerodinamika tingkat turbin uap/gas menggunakan pasangan <code>(φ, ψ)</code> pada diagram Smith.</p>
<h4>Poin bahasan</h4><p>Pada turbin aksial, <strong>koefisien aliran <code>φ = C_a / u</code></strong> mengontrol kemiringan sudut sudu, sedangkan <strong>koefisien beban <code>ψ = Δh_0 / u^2</code></strong> mengukur seberapa agresif tingkat tersebut membelokkan aliran.</p>
<h4>Definisi &amp; notasi</h4><p><code>φ = C_a / u</code>; <code>ψ = Δh_0 / u^2</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>C_a</code> dari laju aliran dan luas anulus. 2. Hitung <code>φ = C_a / u</code> (tipikal <code>0,4–0,8</code>). 3. Hitung <code>ψ = Δh_0 / u^2</code> (impuls <code>~2</code>, reaksi <code>50%</code> <code>~1</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Turbin reaksi <code>50%</code> memiliki <code>u = 250 m/s</code>, <code>C_a = 150 m/s</code>, dan <code>Δh_0 = 62,5 kJ/kg</code>: <strong><code>φ = 0,60</code></strong> dan <strong><code>ψ = 62.500 / 62.500 = 1,00</code></strong> — tepat di tengah puncak efisiensi diagram Smith (<code>&gt; 91%</code>)! Latihan: apa akibatnya jika <code>ψ</code> dinaikkan ke <code>2,5</code> pada reaksi <code>50%</code>? Jawaban: sudut belok terlalu tajam sehingga aliran mudah <em>stall</em>.</p>
<h4>Batas Cakupan</h4><p>Diagram Smith lengkap dirujuk pada Bab 12.</p>
<h4>Keterkaitan</h4><p>Standardisasi desain tingkat turbin uap dan gas modern.</p>
<h4>Kesalahan umum</h4><p>Mencampurkan <code>ψ</code> berbasis <code>gH / (N^2 D^2)</code> dengan <code>ψ = Δh_0 / u^2</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Efisiensi Sudu, Efisiensi Tingkat, dan Kerugian Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan definisi efisiensi hidraulik, termodinamik, mekanik, dan efisiensi total-ke-statis vs total-ke-total.</p>
<details>
<summary><h3>A. Efisiensi Sudu / Diagram (<em>Blade Efficiency</em>, <code>η_b</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung seberapa baik baris sudu rotor mengubah energi kinetik aliran masuk menjadi kerja poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung seberapa baik baris sudu rotor mengubah energi kinetik aliran masuk menjadi kerja poros.</p>
<h4>Poin bahasan</h4><p><strong>Efisiensi diagram <code>η_b</code></strong> adalah rasio kerja aktual per kilogram fluida yang diserap rotor terhadap energi kinetik tersedia di pintu masuk rotor (impuls) atau jatuh entalpi tingkat.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_b = w_rotor / (C_1^2 / 2)</code> (turbin impuls) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>w_rotor = u (C_u1 − C_u2)</code>. 2. Bagi dengan energi kinetik jet masuk <code>C_1^2 / 2</code>. 3. Pastikan <code>η_b</code> tidak memasukkan rugi gesekan nosel atau bantalan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tingkat impuls dengan <code>C_1 = 400 m/s</code> (<code>C_1^2/2 = 80 kJ/kg</code>) dan <code>w_rotor = 70 kJ/kg</code>: <strong><code>η_b = 70 / 80 = 87,5%</code></strong>. Latihan: ke mana perginya <code>10 kJ/kg</code> yang hilang? Jawaban: sebagian jadi energi kinetik buang (<code>C_2^2/2</code>) dan sebagian jadi panas gesekan di sudu.</p>
<h4>Batas Cakupan</h4><p>Belum mencakup kebocoran ujung sudu atau gesekan cakram (<em>windage</em>).</p>
<h4>Keterkaitan</h4><p>Dihubungkan langsung ke efisiensi tingkat pada Bab 7/B.</p>
<h4>Kesalahan umum</h4><p>Menyamakan efisiensi diagram dengan efisiensi listrik generator.</p>
</details>
<details>
<summary><h3>B. Efisiensi Total-ke-Total (<code>η_tt</code>) vs Total-ke-Statis (<code>η_ts</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih definisi efisiensi yang tepat berdasarkan apakah energi kinetik keluar turbin masih dapat dimanfaatkan atau dibuang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih definisi efisiensi yang tepat berdasarkan apakah energi kinetik keluar turbin masih dapat dimanfaatkan atau dibuang.</p>
<h4>Poin bahasan</h4><p>Pada tingkat <strong>antara</strong> (<em>intermediate stage</em>), energi kinetik keluar <code>C_2^2/2</code> dimanfaatkan oleh tingkat berikutnya sehingga dipakai <strong><code>η_tt</code></strong>. Pada tingkat <strong>terakhir</strong> yang langsung membuang ke kondensor/atmosfer, <code>C_2^2/2</code> hilang sehingga dipakai <strong><code>η_ts</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_tt = (h_01 − h_03) / (h_01 − h_03s)</code>; <code>η_ts = (h_01 − h_03) / (h_01 − h_3s)</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah energi kinetik keluar dipulihkan atau dibuang. 2. Bandingkan <code>h_03s</code> vs <code>h_3s</code>. 3. Ingat selalu bahwa <strong><code>η_ts &lt; η_tt</code></strong>.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah turbin gas satu tingkat memiliki <code>Δh_aktual = 180 kJ/kg</code>, <code>Δh_0s = 200 kJ/kg</code>, dan energi kinetik keluar <code>C_3^2/2 = 15 kJ/kg</code>: <strong><code>η_tt = 180/200 = 90,0%</code></strong>, sedangkan <strong><code>η_ts = 180/215 = 83,7%</code></strong>! Latihan: mengapa <code>η_ts</code> selalu lebih rendah? Jawaban: karena penyebutnya ikut membebankan energi kinetik buang.</p>
<h4>Batas Cakupan</h4><p>Standar pelaporan uji turbin gas dan <em>turbocharger</em>.</p>
<h4>Keterkaitan</h4><p>Wajib dipahami sebelum membandingkan katalog pabrikan turbin.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>η_tt</code> untuk mempromosikan turbin tingkat tunggal yang membuang gas ke udara terbuka.</p>
</details>
<details>
<summary><h3>C. Rugi Gesekan Nosel dan Sudu (Koefisien Kecepatan <code>k</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memodelkan penurunan kecepatan relatif akibat gesekan viskos lapisan batas di dalam kanal stator dan rotor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan penurunan kecepatan relatif akibat gesekan viskos lapisan batas di dalam kanal stator dan rotor.</p>
<h4>Poin bahasan</h4><p>Gesekan dinding memperlambat fluida relatif keluar dari nilai ideal <code>W_2,id</code> menjadi <strong><code>W_2 = k W_1</code></strong> (impuls) atau mengurangi entalpi efektif melalui koefisien rugi <strong><code>ξ = (h_2 − h_2s)/(W_2^2/2)</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ζ_N = (C_1,id^2 − C_1^2) / C_1^2</code> (koefisien rugi entalpi nosel) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan koefisien kecepatan nosel <code>φ_n</code> atau sudu <code>k</code> (<code>0,88–0,96</code>). 2. Hitung kehilangan energi kinetik <code>½(1 − k^2) W_1^2</code>. 3. Ubah menjadi kenaikan entalpi (panas gesekan).</p>
<h4>Contoh &amp; latihan</h4><p>Bila <code>W_1 = 300 m/s</code> dan <code>k = 0,90</code>, kecepatan keluar turun menjadi <code>270 m/s</code>. Energi yang berubah menjadi panas gesekan adalah <strong><code>0,5 × (300^2 − 270^2) = 8,55 kJ/kg</code></strong> (<code>19%</code> energi kinetik!). Latihan: apakah rugi <code>k</code> ikut menaikkan suhu fluida keluar? Jawaban: ya, sesuai prinsip proses adiabatik ireversibel.</p>
<h4>Batas Cakupan</h4><p>Perhitungan detail tebal lapisan batas dibahas dalam mekanika fluida viskos.</p>
<h4>Keterkaitan</h4><p>Menjelaskan selisih <code>η_b</code> antara sudu halus terpoles vs sudu kasar berkerak.</p>
<h4>Kesalahan umum</h4><p>Mengira penurunan <code>10%</code> kecepatan <code>k = 0,90</code> hanya membuang <code>10%</code> energi (padahal <code>1 − 0,9^2 = 19%</code>).</p>
</details>
<details>
<summary><h3>D. Faktor Pemanasan Ulang (<em>Reheat Factor</em>, <code>RF</code>) pada Multi-Tingkat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuktikan bahwa efisiensi keseluruhan turbin multi-tingkat sedikit lebih tinggi daripada efisiensi masing-masing tingkatnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa efisiensi keseluruhan turbin multi-tingkat sedikit lebih tinggi daripada efisiensi masing-masing tingkatnya.</p>
<h4>Poin bahasan</h4><p>Panas gesekan dari tingkat 1 menaikkan entropi uap sebelum memasuki tingkat 2, di mana garis tekanan konstan di diagram <code>h-s</code> semakin <strong>melebar</strong>. Akibatnya jumlah <code>Σ Δh_s,tahap</code> lebih besar dari <code>Δh_s,total</code>, memberi <strong><code>RF &gt; 1</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>RF = (Σ Δh_s,i) / Δh_s,total</code>; <code>η_overall = RF · η_stage</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi <code>Δh_s</code> isentropik penuh satu turbin. 2. Jumlahkan <code>Δh_s,i</code> tiap tingkat. 3. Hitung <code>RF</code> (tipikal <code>1,02–1,06</code> pada turbin uap).</p>
<h4>Contoh &amp; latihan</h4><p>Jika efisiensi rata-rata tiap tingkat turbin uap adalah <code>η_stage = 0,84</code> dan faktor pemanasan ulang <code>RF = 1,04</code>: efisiensi keseluruhan turbin mencapai <strong><code>η_overall = 1,04 × 0,84 = 87,4%</code></strong>! Latihan: apakah ini melanggar Hukum Kedua? Jawaban: tidak, karena efisiensi <code>η_stage</code> membandingkan dengan isentropik tahapnya yang lebih panas.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku pada fluida kompresibel (uap/gas), tidak pada air (<code>RF = 1</code>).</p>
<h4>Keterkaitan</h4><p>Penghubung efisiensi tingkat (Bab 7) ke turbin multi-tingkat (Bab 8).</p>
<h4>Kesalahan umum</h4><p>Menganggap <code>RF</code> selalu <code>&lt; 1</code> karena rugi gesekan.</p>
</details>
<details>
<summary><h3>E. Efisiensi Volumetrik, Mekanis, dan Listrik Generator</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggabungkan seluruh efisiensi parsial hingga menghasilkan daya listrik bersih di terminal generator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan seluruh efisiensi parsial hingga menghasilkan daya listrik bersih di terminal generator.</p>
<h4>Poin bahasan</h4><p>Di luar rugi aerodinamika (<code>η_i</code>), masih ada <strong>kebocoran aliran</strong> (<code>η_v</code>), <strong>gesekan bantalan &amp; windage</strong> (<code>η_m</code>), dan <strong>rugi generator</strong> (<code>η_gen</code>). Totalnya adalah perkalian berurutan.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_listrik = ṁ Δh_s · η_i · η_v · η_m · η_gen</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung daya ideal fluida <code>ṁ Δh_s</code>. 2. Kalikan berturut-turut dengan <code>η_i</code>, <code>η_v</code>, <code>η_m</code>, dan <code>η_gen</code>. 3. Laporkan rugi terbesar untuk prioritas perbaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin berdaya isentropik <code>10,0 MW</code> memiliki <code>η_i = 0,88</code>, <code>η_v = 0,98</code>, <code>η_m = 0,97</code>, dan <code>η_gen = 0,96</code>: daya listrik bersih adalah <strong><code>10 × 0,88 × 0,98 × 0,97 × 0,96 = 8,03 MW</code></strong> (<code>80,3%</code>). Latihan: efisiensi mana yang umumnya paling kecil nilainya? Jawaban: efisiensi aerodinamika/hidraulik internal <code>η_i</code>.</p>
<h4>Batas Cakupan</h4><p>Mencakup skala turbin industri hingga utilitas.</p>
<h4>Keterkaitan</h4><p>Ringkasan metrik performa di Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan persentase rugi secara tidak tepat saat menghitung efisiensi gabungan.</p>
</details>
<details>
<summary><h3>F. Perbandingan Rasio Kecepatan <code>u/C_1</code> dan Efisiensi Diagram pada Impuls</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan kurva parabola efisiensi diagram <code>η_b</code> terhadap <code>u/C_1</code> agar desainer melihat sensitivitas terhadap putaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan kurva parabola efisiensi diagram <code>η_b</code> terhadap <code>u/C_1</code> agar desainer melihat sensitivitas terhadap putaran.</p>
<h4>Poin bahasan</h4><p>Kurva efisiensi diagram turbin impuls berbentuk parabola terbalik yang memuncak datar di sekitar <strong><code>u/C_1 = 0,45–0,50</code></strong>. Penyimpangan <code>±0,10</code> di sekitar puncak hanya memangkas efisiensi sekitar <code>~3–4%</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_b = 2 φ (sin α_1 − φ)(1 + k sin β_2 / sin β_1)</code> (<code>φ = u / C_1</code>) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi <code>η_b</code> pada <code>φ = 0,30; 0,45; 0,60; 0,75</code>. 2. Plot kurva parabola efisiensi. 3. Tentukan rentang putaran operasi aman.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>α_1 = 70°</code> (<code>sin 70° = 0,94</code>), puncak terjadi di <strong><code>φ = 0,47</code></strong>. Bila <code>φ</code> turun ke <code>0,35</code> (kurang cepat), faktor <code>φ(0,94 − φ)</code> hanya turun dari <code>0,221</code> ke <strong><code>0,2065</code></strong> (<code>-6,5%</code> relatif!). Latihan: mengapa kurva datar di puncak menguntungkan turbin? Jawaban: mesin tetap efisien meski putaran beban berubah sementara.</p>
<h4>Batas Cakupan</h4><p>Khusus turbin impuls satu tingkat.</p>
<h4>Keterkaitan</h4><p>Menjelaskan ketahanan efisiensi Bab 7/A saat terjadi fluktuasi putaran.</p>
<h4>Kesalahan umum</h4><p>Mengira penyimpangan kecil <code>u/C_1</code> dari <code>0,47</code> langsung meruntuhkan efisiensi ke nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Turbin Satu Tingkat vs Multi-Tingkat (Compounding)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa turbin uap dan gas besar membagi ekspansi menjadi puluhan tingkat berurutan.</p>
<details>
<summary><h3>A. Kebutuhan <em>Compounding</em> pada Penurunan Entalpi Besar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung mengapa satu tingkat turbin tidak sanggup menyerap penurunan entalpi pembangkit daya secara aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung mengapa satu tingkat turbin tidak sanggup menyerap penurunan entalpi pembangkit daya secara aman.</p>
<h4>Poin bahasan</h4><p>Jika <code>Δh = 1200 kJ/kg</code> diekspansi sekaligus dalam satu tingkat, kecepatan jet mencapai <code>1550 m/s</code> (hampir Mach <code>3</code>!) sehingga <code>u_opt = 775 m/s</code> akan merobek cakram baja akibat gaya sentrifugal.</p>
<h4>Definisi &amp; notasi</h4><p><code>N_tahap ≈ Δh_total / Δh_tahap_aman</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan batas kecepatan keliling aman material (<code>u_max ≈ 200–350 m/s</code>). 2. Hitung <code>Δh_tahap = ψ u^2</code>. 3. Bagi <code>Δh_total</code> dengan <code>Δh_tahap</code> untuk menaksir jumlah tingkat.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin uap pembangkit memiliki <code>Δh_total = 1200 kJ/kg</code> dan batas <code>Δh_tahap = 60 kJ/kg</code> (tingkat impuls <code>u ≈ 175 m/s</code>): dibutuhkan minimal <strong><code>1200 / 60 = 20 tingkat</code></strong>! Latihan: mengapa jumlah tingkat menurun jika memakai <code>u = 250 m/s</code>? Jawaban: karena <code>Δh_tahap</code> naik sebanding kuadrat <code>u^2</code> (butuh <code>~10</code> tingkat).</p>
<h4>Batas Cakupan</h4><p>Batas mekanik sudu dirinci pada buku elemen mesin dan kekuatan material.</p>
<h4>Keterkaitan</h4><p>Jembatan dari turbin tunggal Bab 3–4 ke arsitektur pembangkit.</p>
<h4>Kesalahan umum</h4><p>Mengira jumlah tingkat ditentukan linier terhadap <code>u</code> (padahal <code>1 / u^2</code>).</p>
</details>
<details>
<summary><h3>B. <em>Pressure Compounding</em> (Turbin Rateau)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami pembagian penurunan tekanan menjadi langkah-langkah kecil merata di beberapa pasangan nosel-rotor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami pembagian penurunan tekanan menjadi langkah-langkah kecil merata di beberapa pasangan nosel-rotor.</p>
<h4>Poin bahasan</h4><p>Turbin <strong>Rateau</strong> menyusun beberapa tingkat de Laval secara seri. Setiap baris nosel hanya menurunkan sebagian kecil tekanan sehingga kecepatan uap tetap rendah (<strong>subsonik</strong>) dan <strong>efisiensi tinggi</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>u_opt ≈ (C_1 sin α_1) / 2</code> per tingkat dengan <code>C_1</code> jauh lebih kecil (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bagi total <code>Δh</code> menjadi <code>Z</code> tingkat setara. 2. Hitung <code>C_1 = √(2 Δh / Z)</code>. 3. Pastikan <code>u ≈ 0,5 C_1 sin α_1</code> sesuai putaran sinkron <code>3000/3600 rpm</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>Δh = 800 kJ/kg</code> dibagi ke <code>16</code> tingkat Rateau (<code>50 kJ/kg</code> per tingkat): kecepatan jet tiap tingkat hanya <strong><code>316 m/s</code></strong> (subsonik!), dan <strong><code>u_opt ≈ 150 m/s</code></strong>. Latihan: apa keunggulan Rateau dibanding Curtis? Jawaban: rugi gesekan jauh lebih rendah sehingga efisiensi puncak lebih tinggi.</p>
<h4>Batas Cakupan</h4><p>Standar untuk turbin uap impuls multi-tingkat industri.</p>
<h4>Keterkaitan</h4><p>Dibandingkan dengan <em>velocity compounding</em> Curtis di Bab 3/E.</p>
<h4>Kesalahan umum</h4><p>Menyangka turbin Rateau masih mengalami penurunan tekanan di dalam rotor.</p>
</details>
<details>
<summary><h3>C. <em>Velocity Compounding</em> vs <em>Pressure-Velocity Compounding</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan efisiensi, panjang poros, dan biaya antara susunan Curtis, Rateau, dan kombinasi keduanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan efisiensi, panjang poros, dan biaya antara susunan Curtis, Rateau, dan kombinasi keduanya.</p>
<h4>Poin bahasan</h4><p>Kombinasi <strong>Curtis (tingkat 1) + Rateau (tingkat 2–N)</strong> menggabungkan keunggulan keduanya: Curtis memotong tekanan &amp; suhu ekstrem di awal dengan cepat sehingga <em>casing</em> lebih murah dan pendek, lalu Rateau memanen sisanya secara efisien.</p>
<h4>Definisi &amp; notasi</h4><p>Pola umum: <code>1</code> tingkat Curtis (2 baris) + <code>8–15</code> tingkat Rateau (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan Curtis di tingkat masuk bertekanan tinggi untuk mempercepat ekspansi awal. 2. Gunakan Rateau di bagian tengah hingga akhir. 3. Bandingkan panjang total poros dan biaya <em>casing</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah turbin uap <code>20 MW</code> menghemat <code>~30%</code> panjang poros dengan mengganti <code>4</code> tingkat pertama Rateau (<code>50 kJ/kg</code> masing-masing) menjadi <strong><code>1</code> tingkat Curtis</strong> (<code>200 kJ/kg</code>), meski efisiensi keseluruhan turun tipis <code>~1,5%</code>. Latihan: di mana pengorbanan <code>1,5%</code> itu dapat diterima? Jawaban: pada turbin penggerak pompa/kompresor kecil.</p>
<h4>Batas Cakupan</h4><p>Keputusan optimasi tekno-ekonomi bergantung harga bahan bakar.</p>
<h4>Keterkaitan</h4><p>Menerapkan pengetahuan Bab 3/E dan Bab 8/B.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Curtis untuk seluruh rentang ekspansi turbin utilitas <code>500 MW</code>.</p>
</details>
<details>
<summary><h3>D. Peningkatan Tinggi Sudu Sepanjang Aliran (<em>Flaring</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung mengapa tinggi sudu bagian keluaran turbin uap jauh lebih panjang daripada bagian masuknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung mengapa tinggi sudu bagian keluaran turbin uap jauh lebih panjang daripada bagian masuknya.</p>
<h4>Poin bahasan</h4><p>Saat uap/gas berekspansi dari tekanan tinggi ke vakum, <strong>volume spesifik <code>v</code></strong> melonjak puluhan hingga ratusan kali lipat! Sesuai kontinuitas <code>ṁ = ρ A C_a</code>, luas anulus <strong><code>A = π D h</code></strong> wajib membesar (<em>flaring</em>).</p>
<h4>Definisi &amp; notasi</h4><p><code>h_sudu = ṁ v / (π D C_a)</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung volume spesifik <code>v</code> di tiap tingkat. 2. Jaga <code>C_a</code> relatif konstan agar energi kinetik buang kecil. 3. Hitung tinggi sudu <code>h</code> di tingkat pertama dan terakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Uap <code>50 kg/s</code> masuk <code>10 MPa</code> (<code>v = 0,032 m³/kg</code>) dan keluar <code>10 kPa</code> (<code>v = 13 m³/kg</code>, <code>400×</code> lebih besar!). Pada <code>D = 1,2 m</code>, <code>C_a = 150 m/s</code>: tinggi sudu awal hanya <strong><code>~3 mm</code></strong> (sering <em>partial admission</em>), sedangkan akhir <strong><code>&gt; 1,1 m</code></strong>! Latihan: mengapa turbin LP sering dibagi jadi <em>double-flow</em>? Jawaban: agar sudu akhir tidak terlalu panjang dan patah.</p>
<h4>Batas Cakupan</h4><p>Rasio tinggi sudu terhadap diameter (<code>h/D</code>) memicu efek 3D di Bab 10.</p>
<h4>Keterkaitan</h4><p>Visualisasi ikonik turbin uap/gas nyata.</p>
<h4>Kesalahan umum</h4><p>Menggambar tinggi sudu turbin uap/gas seragam dari <em>inlet</em> sampai <em>outlet</em>.</p>
</details>
<details>
<summary><h3>E. <em>Partial Admission</em> pada Tingkat Pertama Turbin Uap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa nosel tingkat pertama turbin bertekanan sangat tinggi hanya dipasang di sebagian busur keliling.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa nosel tingkat pertama turbin bertekanan sangat tinggi hanya dipasang di sebagian busur keliling.</p>
<h4>Poin bahasan</h4><p>Bila debit volume terlalu kecil, tinggi sudu penuh keliling (<em>full admission</em>) akan menjadi terlalu pendek (<code>&lt; 10 mm</code>), sehingga rugi ujung sudu mendominasi. Dengan <em><strong>partial admission</strong></em> (<code>e &lt; 1</code>), tinggi sudu dibuat layak pakai.</p>
<h4>Definisi &amp; notasi</h4><p><code>h_sudu = ṁ v / (e π D C_a)</code> dengan fraksi busur <code>e ∈ (0,2; 1,0)</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek tinggi sudu <code>h</code> untuk <code>e = 1</code>. 2. Jika <code>h &lt; 15 mm</code>, pilih fraksi <code>e</code> agar <code>h ≥ 20 mm</code>. 3. Perhitungkan rugi <em>pumping/windage</em> pada busur tanpa nosel.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>e = 0,25</code> (busur <code>90°</code>), tinggi sudu naik <strong><code>4×</code> lipat</strong> dari <code>5 mm</code> menjadi <strong><code>20 mm</code></strong>. Latihan: apa dampak buruk <em>partial admission</em>? Jawaban: eksitasi getaran periodik tiap kali sudu melewati tepi busur nosel.</p>
<h4>Batas Cakupan</h4><p>Umum pada tingkat pengatur (<em>control stage</em>) turbin uap HP.</p>
<h4>Keterkaitan</h4><p>Solusi praktis atas masalah <em>flaring</em> ekstrem Bab 8/D.</p>
<h4>Kesalahan umum</h4><p>Mengira <em>partial admission</em> meningkatkan efisiensi di atas <em>full admission</em> pada debit besar.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Perbandingan Kualitatif dan Kuantitatif: Impuls vs Reaksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesis seluruh perbedaan fisika, mekanika, efisiensi, dan biaya antara turbin impuls dan turbin reaksi.</p>
<details>
<summary><h3>A. Matriks Parameter Desain: <code>R</code>, <code>u/C_1</code>, <code>ψ</code>, dan Jumlah Tingkat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan secara berdampingan parameter desain inti antara turbin impuls murni (<code>R = 0</code>) dan reaksi <code>50%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan secara berdampingan parameter desain inti antara turbin impuls murni (<code>R = 0</code>) dan reaksi <code>50%</code>.</p>
<h4>Poin bahasan</h4><p>Untuk jatuh entalpi <code>Δh</code> total yang sama dan kecepatan keliling <strong><code>u</code></strong> yang sama, turbin <strong>impuls</strong> mengekstraksi energi <strong><code>~2×</code> lebih besar per tingkat</strong> (<code>ψ ≈ 2</code>) dibanding reaksi <code>50%</code> (<code>ψ ≈ 1</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>N_reaksi ≈ 2 · N_impuls</code> (pada <code>u</code> dan <code>Δh_total</code> sama) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan koefisien beban <code>ψ</code> (<code>2</code> impuls vs <code>1</code> reaksi). 2. Evaluasi jumlah tingkat minimum untuk <code>u</code> yang diizinkan. 3. Timbang penghematan panjang poros terhadap efisiensi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>Δh = 800 kJ/kg</code> dan <code>u = 200 m/s</code>: turbin <strong>impuls</strong> (<code>ψ = 2</code>, <code>Δh/tingkat = 80 kJ/kg</code>) hanya butuh <strong><code>10</code> tingkat</strong>, sedangkan turbin <strong>reaksi <code>50%</code></strong> (<code>ψ = 1</code>, <code>Δh/tingkat = 40 kJ/kg</code>) butuh <strong><code>20</code> tingkat</strong>! Latihan: mengapa reaksi tetap populer di pembangkit besar? Jawaban: efisiensi aerodinamika puncaknya sekitar <code>2–4%</code> lebih tinggi.</p>
<h4>Batas Cakupan</h4><p>Desain modern sering memadukan impuls di HP dan reaksi di IP/LP.</p>
<h4>Keterkaitan</h4><p>Sintesis langsung Bab 3, 4, 6, dan 8.</p>
<h4>Kesalahan umum</h4><p>Membandingkan jumlah tingkat tanpa menyamakan batas kecepatan keliling <code>u</code>.</p>
</details>
<details>
<summary><h3>B. Profil Tekanan dan Kecepatan Sepanjang Mesin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan kurva zig-zag tekanan dan kecepatan pada turbin impuls dibanding kurva penurunan halus pada turbin reaksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kurva zig-zag tekanan dan kecepatan pada turbin impuls dibanding kurva penurunan halus pada turbin reaksi.</p>
<h4>Poin bahasan</h4><p>Pada turbin <strong>impuls</strong>, tekanan turun <strong>hanya di stator</strong> (datar melintasi rotor), sedangkan kecepatan naik tajam di stator lalu turun tajam di rotor. Pada <strong>reaksi <code>50%</code></strong>, tekanan turun kontinu di stator maupun rotor.</p>
<h4>Definisi &amp; notasi</h4><p>Cek gradien tekanan rotor: <code>dP/dx ≈ 0</code> (impuls) vs <code>dP/dx &lt; 0</code> (reaksi) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot sumbu vertikal <code>P</code> dan <code>C</code> terhadap jumlah baris sudu. 2. Identifikasi dataran tekanan pada rotor impuls. 3. Tandai lokasi kebocoran terbesar akibat beda tekanan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada satu tingkat dengan <code>P_in = 10 bar</code> dan <code>P_out = 6 bar</code>: turbin <strong>impuls</strong> memiliki tekanan tepat <code>6 bar</code> di <em>kedua</em> sisi rotor, sedangkan <strong>reaksi <code>50%</code></strong> memiliki tekanan sekitar <strong><code>8 bar</code></strong> sebelum rotor dan <code>6 bar</code> setelahnya. Latihan: mengapa gaya aksial reaksi jauh lebih besar? Jawaban: karena <code>ΔP = 2 bar</code> bekerja melintasi seluruh cakram rotor.</p>
<h4>Batas Cakupan</h4><p>Profil disederhanakan tanpa memodelkan gelombang kejut transonik.</p>
<h4>Keterkaitan</h4><p>Dasar pemilihan sistem segel dan bantalan.</p>
<h4>Kesalahan umum</h4><p>Menggambar penurunan tekanan tajam di rotor pada diagram turbin impuls murni.</p>
</details>
<details>
<summary><h3>C. Sensitivitas terhadap <em>Tip Clearance</em> dan Kebocoran</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis mengapa turbin reaksi menuntut toleransi celah ujung sudu jauh lebih ketat daripada impuls.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis mengapa turbin reaksi menuntut toleransi celah ujung sudu jauh lebih ketat daripada impuls.</p>
<h4>Poin bahasan</h4><p>Karena terdapat <strong><code>ΔP</code> langsung melintasi ujung sudu rotor</strong> pada turbin reaksi, fluida mudah melompat melewati celah <em>tip</em> tanpa menghasilkan kerja. Sebaliknya, pada turbin impuls, kebocoran utama terjadi di diafragma stator.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan praktis: tiap <code>1%</code> kenaikan celah <code>c/h</code> memangkas efisiensi reaksi <code>~1,5–2%</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur rasio celah terhadap tinggi sudu <code>c / h</code>. 2. Evaluasi dampak terhadap efisiensi di tingkat HP (sudu pendek). 3. Pertimbangkan <em>shroud</em> pada ujung sudu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tingkat HP bertinggi sudu <code>h = 25 mm</code>, celah ujung <code>0,5 mm</code> berarti <code>c/h = 2%</code>, yang bisa memangkas efisiensi reaksi hingga <strong><code>3–4%</code></strong>! Latihan: mengapa rugi ini jauh lebih kecil di tingkat LP? Jawaban: karena <code>h = 1000 mm</code> sehingga celah <code>2 mm</code> hanya <code>0,2%</code>.</p>
<h4>Batas Cakupan</h4><p>Detail segel <em>honeycomb</em> dan <em>abradable coating</em> ada pada pemeliharaan turbin.</p>
<h4>Keterkaitan</h4><p>Mengaitkan Bab 4 ke rugi kebocoran Bab 11.</p>
<h4>Kesalahan umum</h4><p>Menganggap <code>0,5 mm</code> celah ujung sudu berdampak sama pada turbin HP kecil dan LP besar.</p>
</details>
<details>
<summary><h3>D. Performa Beban Parsial dan Fleksibilitas Operasi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan seberapa baik impuls dan reaksi mempertahankan efisiensi saat daya operasi turun dari <code>100%</code> ke <code>50%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan seberapa baik impuls dan reaksi mempertahankan efisiensi saat daya operasi turun dari <code>100%</code> ke <code>50%</code>.</p>
<h4>Poin bahasan</h4><p>Turbin impuls dengan katup nosel berurutan (<em>nozzle governing</em>) tetap efisien di beban parsial karena setiap grup nosel yang terbuka tetap beroperasi pada tekanan desain. Turbin reaksi umumnya memakai <em>throttle governing</em> atau <em>sliding pressure</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Kurva <code>η</code> vs <code>% beban</code>: lebih datar pada <em>nozzle-governed</em> impuls (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan profil beban tahunan pabrik. 2. Bandingkan efisiensi pada <code>50%</code>, <code>75%</code>, dan <code>100%</code> beban. 3. Hitung total konsumsi uap tahunan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika turbin beroperasi <code>70%</code> waktunya pada beban <code>60%</code>, desain impuls dengan <em>nozzle control</em> dapat menghemat <strong><code>3–5%</code> uap</strong> dibanding turbin reaksi <em>throttled</em>. Latihan: bagaimana PLTA Francis menjaga efisiensi di beban <code>60%</code>? Jawaban: menggunakan <em>wicket gate</em> yang dapat diatur.</p>
<h4>Batas Cakupan</h4><p>Sistem kontrol <em>governor</em> elektronik dibahas dalam mata kuliah sistem kendali.</p>
<h4>Keterkaitan</h4><p>Kriteria penting pengadaan turbin industri.</p>
<h4>Kesalahan umum</h4><p>Memilih turbin semata-mata berdasarkan angka efisiensi di beban <code>100%</code>.</p>
</details>
<details>
<summary><h3>E. Studi Kasus Pemilihan Tipe: Turbin Uap <code>50 MW</code> vs <code>500 MW</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerapkan seluruh kriteria Bab 9 untuk merekomendasikan konfigurasi turbin pada dua skala daya berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan seluruh kriteria Bab 9 untuk merekomendasikan konfigurasi turbin pada dua skala daya berbeda.</p>
<h4>Poin bahasan</h4><p>Pada skala industri <strong><code>50 MW</code></strong> (debit kecil, beban berfluktuasi), desain <strong>impuls multi-tingkat</strong> unggul karena ringkas, kuat, dan fleksibel. Pada utilitas <strong><code>500 MW</code></strong> (<em>base-load</em>), desain <strong>reaksi <code>50%</code></strong> (sering hibrida HP impuls) unggul karena efisiensi puncak maksimal.</p>
<h4>Definisi &amp; notasi</h4><p>Kriteria keputusan: biaya modal vs nilai hidup rugi <code>1%</code> efisiensi (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung nilai uang dari <code>1%</code> efisiensi pada masa pakai <code>20</code> tahun. 2. Bandingkan dengan selisih harga modal mesin impuls vs reaksi. 3. Cek fleksibilitas beban.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pembangkit <code>500 MW</code> (<code>$50/MWh</code>, <code>8000 jam/tahun</code>), tambahan <strong><code>1%</code> efisiensi</strong> menghasilkan tambahan pendapatan <strong><code>5 MW × 8000 × $50 = $2 juta per tahun</code></strong> (<code>$40 juta</code> selama 20 tahun!), jauh melampaui selisih harga <em>casing</em> reaksi! Latihan: mengapa <code>500 kW</code> lebih cocok memakai impuls? Jawaban: rugi <code>1%</code> terlalu kecil untuk menutup mahalnya tingkat reaksi presisi tinggi.</p>
<h4>Batas Cakupan</h4><p>Angka harga listrik bersifat ilustratif tekno-ekonomi.</p>
<h4>Keterkaitan</h4><p>Menutup Bagian I (Fundamental) sebelum masuk aliran 3D dan rugi-rugi Bab 10–18.</p>
<h4>Kesalahan umum</h4><p>Mengira selalu ada satu tipe turbin terbaik untuk semua skala daya.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Aliran Tiga Dimensi, Keseimbangan Radial, dan Puntiran Sudu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa sudu panjang turbin modern dipuntir dari pangkal (hub) hingga ujung (tip) untuk menjaga efisiensi.</p>
<details>
<summary><h3>A. Variasi Kecepatan Sudu (<code>u = ω r</code>) dari Hub ke Tip</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung perubahan besar segitiga kecepatan antara pangkal dan ujung sudu pada rasio jari-jari rendah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan besar segitiga kecepatan antara pangkal dan ujung sudu pada rasio jari-jari rendah.</p>
<h4>Poin bahasan</h4><p>Karena kecepatan keliling <strong><code>u = ω r</code></strong> bertambah linier terhadap jari-jari, sudut relatif aliran masuk <strong><code>β_1</code></strong> dan derajat reaksi <strong><code>R</code></strong> berubah drastis dari hub menuju tip pada sudu panjang.</p>
<h4>Definisi &amp; notasi</h4><p><code>u_tip / u_hub = r_tip / r_hub</code>; <code>tan β_1 = (C_u1 − u) / C_a</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>u_hub</code> dan <code>u_tip</code> pada <code>ω</code> sama. 2. Evaluasi <code>tan β_1</code> di kedua radius. 3. Tentukan sudut puntir (<em>twist</em>) sudu yang dibutuhkan.</p>
<h4>Contoh &amp; latihan</h4><p>Sudu akhir turbin uap (<code>r_hub = 0,5 m</code>, <code>r_tip = 1,2 m</code>, <code>3000 rpm</code>): <strong><code>u_hub = 157 m/s</code></strong>, sedangkan <strong><code>u_tip = 377 m/s</code></strong> (<code>2,4×</code> lebih cepat!). Latihan: mengapa sudu pendek (<code>r_hub/r_tip &gt; 0,85</code>) tidak perlu dipuntir berat? Jawaban: karena variasi <code>u</code> kurang dari <code>18%</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis 2D <em>meanline</em> hanya akurat bila <code>r_hub/r_tip ≥ 0,80</code>.</p>
<h4>Keterkaitan</h4><p>Alasan geometris di balik bentuk sudu melintir pada turbin modern.</p>
<h4>Kesalahan umum</h4><p>Merancang sudu turbin LP panjang memakai profil lurus konstan dari hub ke tip.</p>
</details>
<details>
<summary><h3>B. Persamaan Keseimbangan Radial Sederhana (<em>Simple Radial Equilibrium</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan gradien tekanan radial yang menyeimbangkan gaya sentrifugal fluida berputar di dalam anulus turbin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan gradien tekanan radial yang menyeimbangkan gaya sentrifugal fluida berputar di dalam anulus turbin.</p>
<h4>Poin bahasan</h4><p>Ketika aliran keluar stator memiliki komponen putar (<code>C_u ≠ 0</code>), tekanan statis harus <strong>naik menuju dinding luar</strong> (<code>dP/dr = ρ C_u^2 / r</code>) untuk menahan gaya sentrifugal fluida.</p>
<h4>Definisi &amp; notasi</h4><p><code>dP / dr = ρ C_u^2 / r</code>; <code>d(h_0)/dr = C_a dC_a/dr + (C_u/r) d(r C_u)/dr</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Asumsikan <code>h_0</code> seragam secara radial (<code>dh_0/dr = 0</code>). 2. Tentukan distribusi <code>C_u(r)</code>. 3. Integralkan persamaan untuk mendapatkan profil <code>C_a(r)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>r = 0,8 m</code>, <code>ρ = 2,5 kg/m³</code>, dan <code>C_u = 240 m/s</code>: gradien tekanan radial mencapai <strong><code>dP/dr = 2,5 × 240^2 / 0,8 = 180 kPa/m</code></strong>. Latihan: apa akibat jika <code>P_hub</code> turun terlalu rendah? Jawaban: dapat terjadi aliran balik (<em>hub separation</em>) atau kavitasi pada turbin air.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan komponen kecepatan radial dan kelengkungan garis arus.</p>
<h4>Keterkaitan</h4><p>Dasar perancangan sudu 3D pada Bab 10/C.</p>
<h4>Kesalahan umum</h4><p>Menganggap tekanan statis seragam sepanjang tinggi sudu turbin berpusaran kuat.</p>
</details>
<details>
<summary><h3>C. Desain Pusaran Bebas (<em>Free-Vortex Design</em>, <code>r C_u = konstan</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuktikan bahwa hukum pusaran bebas menjaga kecepatan aksial <code>C_a</code> dan kerja spesifik konstan di seluruh jari-jari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa hukum pusaran bebas menjaga kecepatan aksial <code>C_a</code> dan kerja spesifik konstan di seluruh jari-jari.</p>
<h4>Poin bahasan</h4><p>Dengan menetapkan <strong><code>r C_u = konstan</code></strong> di <em>inlet</em> dan <em>outlet</em> rotor, suku <code>(C_u/r) d(r C_u)/dr</code> menjadi nol, sehingga <strong><code>C_a</code> seragam</strong> dan kerja Euler <code>ω (r C_u1 − r C_u2)</code> konstan dari hub ke tip.</p>
<h4>Definisi &amp; notasi</h4><p><code>r C_u = C</code> (konstan); <code>R(r) = 1 − (1 − R_m)(r_m / r)^2</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih <code>R_m</code> di jari-jari rata-rata <code>r_m</code>. 2. Hitung <code>R(r)</code> di hub dan tip. 3. Pastikan <code>R_hub ≥ 0</code> agar tidak berubah menjadi kompresor lokal!</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>R_m = 0,50</code> pada <code>r_hub/r_m = 0,65</code>: <strong><code>R_hub = 1 − 0,50 / 0,65^2 = −0,18</code></strong> (reaksi negatif di hub!). Ini berbahaya karena aliran di hub mengalami difusi berat dan <em>stall</em>. Latihan: bagaimana menghindari reaksi negatif di hub? Jawaban: menaikkan <code>R_m</code> di <em>meanline</em> atau memakai desain <em>controlled vortex</em>.</p>
<h4>Batas Cakupan</h4><p>Rancang sudu 3D lanjutan menggunakan perangkat lunak CFD.</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas klasik desain <em>free-vortex</em> pada turbin panjang.</p>
<h4>Kesalahan umum</h4><p>Menerapkan <code>R_m = 0,50</code> <em>free-vortex</em> pada sudu <code>r_hub/r_tip &lt; 0,60</code> tanpa mengecek <code>R_hub</code>.</p>
</details>
<details>
<summary><h3>D. Geometri <em>Twist</em> dan <em>Lean/Bowed</em> Sudu 3D Modern</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali teknik memiringkan (<em>lean</em>) dan melengkungkan (<em>bow</em>) sudu untuk menekan rugi sekunder di dinding hub dan casing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali teknik memiringkan (<em>lean</em>) dan melengkungkan (<em>bow</em>) sudu untuk menekan rugi sekunder di dinding hub dan casing.</p>
<h4>Poin bahasan</h4><p>Selain dipuntir (<em>twist</em>), sudu turbin modern diberi kemiringan lengkung (<em>compound lean/bow</em>) agar tekanan tinggi di dekat <em>endwall</em> mengarahkan aliran ke tengah kanal dan meredam pusaran ujung.</p>
<h4>Definisi &amp; notasi</h4><p>Reduksi rugi sekunder tipikal: <code>1–2%</code> efisiensi tingkat (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan beban aerodinamik di <code>10%</code> dan <code>90%</code> tinggi sudu. 2. Gunakan <em>lean</em> positif untuk membongkar beban di sudut dinding. 3. Validasi dengan distribusi tekanan permukaan sudu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sebuah tingkat turbin gas modern, mengoptimalkan <em>compound lean</em> menurunkan rugi sekunder sebesar <code>~18%</code>, menaikkan efisiensi tingkat dari <strong><code>89,2%</code> menjadi <code>90,5%</code></strong>. Latihan: apa tantangan <em>blade lean</em> di manufaktur? Jawaban: geometri kompleks membutuhkan <em>5-axis CNC</em> atau pengecoran presisi (<em>investment casting</em>).</p>
<h4>Batas Cakupan</h4><p>Pengenalan konseptual; optimasi adjoint CFD berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menunjukkan evolusi desain turbin di luar teori 1D.</p>
<h4>Kesalahan umum</h4><p>Menganggap sudu melengkung hanya berfungsi estetika.</p>
</details>
<details>
<summary><h3>E. Cek Batas <em>Mach Number</em> Tip dan Fluktuasi Gaya Sudu</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memeriksa apakah ujung sudu panjang telah menembus rezim aliran transonik (<code>M &gt; 0,8</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa apakah ujung sudu panjang telah menembus rezim aliran transonik (<code>M &gt; 0,8</code>).</p>
<h4>Poin bahasan</h4><p>Di jari-jari terluar <code>r_tip</code>, kombinasi kecepatan keliling <strong><code>u_tip</code></strong> tinggi dan suhu gas rendah membuat bilangan Mach relatif <strong><code>M_rel = W_tip / a</code></strong> sangat besar, memicu rugi gelombang kejut (<em>shock loss</em>).</p>
<h4>Definisi &amp; notasi</h4><p><code>M_rel = W / √(k R T)</code> (gas/uap) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan suara lokal <code>a = √(k R T)</code>. 2. Hitung <code>M_rel</code> di tip rotor. 3. Bila <code>M_rel &gt; 1,1</code>, pakai profil sudu tipis berujung tajam (<em>supersonic airfoil</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada tingkat akhir turbin uap (<code>T = 320 K</code>, <code>a ≈ 430 m/s</code>), jika <code>W_tip = 520 m/s</code>: <strong><code>M_rel = 520 / 430 = 1,21</code></strong> (supersonik!). Latihan: mengapa profil sudu tip sangat tipis dibanding pangkal hub? Jawaban: mengurangi drag gelombang kejut sekaligus meringankan beban sentrifugal akar sudu.</p>
<h4>Batas Cakupan</h4><p>Efek supersonik rinci dibahas pada dinamika gas kompresibel.</p>
<h4>Keterkaitan</h4><p>Menautkan geometri 3D ke rugi-rugi Bab 11.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan bilangan Mach di seluruh tinggi sudu sama dengan nilai <em>meanline</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Rugi-Rugi Sekunder, Kebocoran, dan Gesekan Cakram</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan sumber rugi nyata di luar gesekan profil 2D yang menentukan selisih antara desain ideal dan uji lapangan.</p>
<details>
<summary><h3>A. Rugi Profil 2D vs Rugi Aliran Sekunder (<em>Endwall</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan gesekan lapisan batas pada badan sudu terhadap pusaran tapal kuda (<em>horseshoe vortex</em>) di dinding hub dan casing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan gesekan lapisan batas pada badan sudu terhadap pusaran tapal kuda (<em>horseshoe vortex</em>) di dinding hub dan casing.</p>
<h4>Poin bahasan</h4><p>Di dekat dinding hub dan casing, fluida berkecepatan rendah terdorong melintang oleh gradien tekanan dari sisi tekan (<em>pressure side</em>) ke sisi isap (<em>suction side</em>), membentuk <strong>pusaran saluran</strong> (<em>passage vortex</em>) yang menyedot energi.</p>
<h4>Definisi &amp; notasi</h4><p><code>ζ_total = ζ_profil + ζ_sekunder + ζ_tip + ζ_shock</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi <em>aspect ratio</em> <code>h / c</code> (tinggi sudu dibagi lebar <em>chord</em>). 2. Ingat rugi sekunder membesar tajam saat <code>h / c &lt; 1,5</code>. 3. Pertimbangkan <em>fillet</em> dan <em>endwall contouring</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada turbin bertekanan tinggi dengan <code>h/c = 0,8</code>, rugi sekunder dapat menyumbang <strong><code>40–50%</code></strong> dari seluruh rugi aerodinamika tingkat (mengalahkan rugi profil!). Latihan: bagaimana menaikkan <code>h/c</code> agar rugi sekunder turun? Jawaban: mempersempit <em>chord</em> <code>c</code> (namun cek batas tegangan tekuk).</p>
<h4>Batas Cakupan</h4><p>Korelasi kuantitatif Ainley–Mathieson/Kacker–Okapuu hanya diperkenalkan secara prinsip.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa tingkat HP selalu lebih rendah efisiensinya dibanding tingkat IP.</p>
<h4>Kesalahan umum</h4><p>Mengira seluruh rugi turbin hanya berasal dari kekasaran permukaan sudu.</p>
</details>
<details>
<summary><h3>B. Rugi Kebocoran Ujung Sudu (<em>Tip Clearance Loss</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung fraksi massa fluida yang lolos melewati celah antara ujung sudu rotor dan dinding <em>casing</em> tanpa melakukan kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung fraksi massa fluida yang lolos melewati celah antara ujung sudu rotor dan dinding <em>casing</em> tanpa melakukan kerja.</p>
<h4>Poin bahasan</h4><p>Beda tekanan antara permukaan tekan dan permukaan isap mendorong jet fluida melompat melalui celah <em>tip</em> <strong><code>c</code></strong>. Jet ini membentuk pusaran kebocoran (<em>tip leakage vortex</em>) yang mengacaukan aliran utama.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δη_tip ≈ K · (c / h)</code> (korelasi linier praktis) (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio celah <code>c / h</code> (tipikal <code>0,5–2%</code>). 2. Gunakan <code>K ≈ 1,5–2,0</code> untuk rotor tanpa <em>shroud</em>. 3. Evaluasi apakah penambahan <em>tip shroud</em> layak secara mekanis.</p>
<h4>Contoh &amp; latihan</h4><p>Sudu tanpa <em>shroud</em> setinggi <code>h = 40 mm</code> dengan celah <code>c = 0,6 mm</code> (<code>c/h = 1,5%</code>, <code>K = 1,8</code>): <strong><code>Δη_tip ≈ 2,7%</code></strong>! Latihan: mengapa celah harus tetap ada saat mesin dingin? Jawaban: untuk mencegah ujung sudu menggesek <em>casing</em> akibat pemuaian termal dan tarikan sentrifugal.</p>
<h4>Batas Cakupan</h4><p>Teknologi <em>active clearance control</em> dibahas di desain turbin gas aviasi.</p>
<h4>Keterkaitan</h4><p>Melengkapi perbandingan impuls vs reaksi Bab 9/C.</p>
<h4>Kesalahan umum</h4><p>Menganggap celah <em>tip</em> <code>0,5 mm</code> sebagai rugi tetap tanpa membandingkannya dengan tinggi sudu <code>h</code>.</p>
</details>
<details>
<summary><h3>C. Rugi Gesekan Cakram (<em>Disk Friction / Windage</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menaksir daya parasit yang terserap oleh cakram rotor yang berputar di dalam fluida rapat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir daya parasit yang terserap oleh cakram rotor yang berputar di dalam fluida rapat.</p>
<h4>Poin bahasan</h4><p>Permukaan sisi samping cakram rotor menyeret lapisan batas fluida secara radial ke luar, membuang daya poros sebagai panas gesekan (<strong><code>P_df ∝ ρ ω^3 r^5</code></strong>).</p>
<h4>Definisi &amp; notasi</h4><p><code>P_df = C_m ρ ω^3 r^5</code> (<code>C_m ≈ 0,002–0,005</code> untuk celah kecil) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek densitas fluida <code>ρ</code> (tinggi di tingkat HP atau air!). 2. Perhatikan ketergantungan ekstrem pangkat lima <strong><code>r^5</code></strong> dan pangkat tiga <strong><code>ω^3</code></strong>. 3. Haluskan permukaan cakram untuk menekan <code>C_m</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Bila radius cakram diperbesar <strong><code>20%</code></strong> (<code>1,2×</code>) pada <code>ρ</code> dan <code>ω</code> sama, rugi <em>windage</em> melonjak <strong><code>1,2^5 = 2,49×</code> lipat</strong>! Pada tingkat HP turbin uap <code>15 MPa</code> (<code>ρ = 60 kg/m³</code>), <em>windage</em> jauh lebih besar daripada di vakum LP (<code>ρ = 0,08 kg/m³</code>). Latihan: bagaimana cara mengurangi <code>P_df</code>? Jawaban: mengecilkan diameter cakram atau memoles dinding dalam ruang cakram.</p>
<h4>Batas Cakupan</h4><p>Rumus tepat bergantung pada bilangan Reynolds cakram <code>Re_ω = ω r^2 / ν</code>.</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas ukuran diameter roda impuls bertekanan tinggi.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan faktor <code>ρ</code> ketika menghitung <em>windage</em> pada turbin uap superkritis.</p>
</details>
<details>
<summary><h3>D. Rugi Basah (<em>Moisture Loss</em>) pada Tingkat Akhir Turbin Uap</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali penurunan efisiensi dan bahaya erosi akibat tetesan air kondensasi di bawah garis jenuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali penurunan efisiensi dan bahaya erosi akibat tetesan air kondensasi di bawah garis jenuh.</p>
<h4>Poin bahasan</h4><p>Ketika uap mengembang melewati garis jenuh (<code>x &lt; 1</code>), tetesan air yang jauh lebih lambat dari uap menumbuk punggung depan sudu rotor, menimbulkan rugi momentum sekaligus <strong>erosi parah</strong> (<em>leading-edge erosion</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Aturan Baumann: tiap <code>1%</code> kadar air <code>(1 − x)</code> menurunkan efisiensi <strong><code>~1%</code></strong> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca kualitas uap <code>x</code> keluar turbin pada diagram <code>h-s</code> (Buku 63). 2. Evaluasi kadar basah <code>y = 1 − x</code>. 3. Pastikan <code>y ≤ 10–12%</code> (minimal <code>x ≥ 0,88</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Jika turbin uap LP beroperasi hingga <code>x = 0,89</code> (<code>11%</code> basah), koreksi Baumann memangkas efisiensi tingkat tersebut sebesar <strong><code>~11%</code></strong> relatif terhadap uap kering! Latihan: solusi termodinamika apa yang mencegah kadar basah berlebih? Jawaban: <em>reheating</em> uap di antara HP dan IP.</p>
<h4>Batas Cakupan</h4><p>Tautan langsung ke tabel kualitas uap Buku 63.</p>
<h4>Keterkaitan</h4><p>Menunjukkan interaksi nyata antara termodinamika zat murni dan ketahanan mekanik sudu.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan erosi ujung sudu saat memilih tekanan kondensor sangat rendah.</p>
</details>
<details>
<summary><h3>E. Rugi Energi Kinetik Buang (<em>Leaving Loss</em>) dan Peran <em>Diffuser</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung fraksi daya yang hilang terbawa kecepatan keluar tingkat terakhir serta cara memulihkannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung fraksi daya yang hilang terbawa kecepatan keluar tingkat terakhir serta cara memulihkannya.</p>
<h4>Poin bahasan</h4><p>Kecepatan absolut keluar <strong><code>C_2</code></strong> yang tidak dimanfaatkan tingkat berikutnya mewakili rugi murni <strong><code>C_2^2 / 2</code></strong>. Pemasangan <em>diffuser</em> / <em>draft tube</em> memperlambat aliran untuk mengubah sebagian <code>C_2^2/2</code> menjadi tekanan statis.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δh_pulih = η_diff · (C_2^2 − C_3^2) / 2</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung energi kinetik keluar <code>C_2^2 / 2</code>. 2. Evaluasi efisiensi pemulihan <em>diffuser</em> <code>η_diff</code> (<code>0,6–0,85</code>). 3. Cek bahwa kecepatan akhir <code>C_3</code> cukup rendah tanpa memicu separasi dinding.</p>
<h4>Contoh &amp; latihan</h4><p>Pada turbin uap dengan <code>C_2 = 220 m/s</code>, rugi buang mentah <strong><code>C_2^2 / 2 = 24,2 kJ/kg</code></strong>. Jika <em>exhaust diffuser</em> (<code>η_diff = 0,70</code>) menurunkannya ke <code>C_3 = 90 m/s</code>, energi yang terselamatkan adalah <strong><code>0,70 × (24,2 − 4,05) = 14,1 kJ/kg</code></strong>! Latihan: mengapa sudut buka <em>draft tube</em> dibatasi <code>≤ 7–10°</code>? Jawaban: agar aliran tidak mengalami separasi batas dinding.</p>
<h4>Batas Cakupan</h4><p>Rancang bangun <em>draft tube</em> siku (Francis/Kaplan) ada di Buku 76.</p>
<h4>Keterkaitan</h4><p>Alasan teknis di balik definisi <code>η_ts</code> vs <code>η_tt</code> Bab 7/B.</p>
<h4>Kesalahan umum</h4><p>Mengira <em>exhaust hood</em> hanya berfungsi sebagai pipa pembuang pasif.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Diagram Smith dan Optimasi Awal Tingkat Turbin Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan pembacaan peta efisiensi Smith (<code>φ</code> vs <code>ψ</code>) untuk memilih parameter tingkat turbin aksial yang optimal.</p>
<details>
<summary><h3>A. Struktur Diagram Smith (<code>ψ</code> vs <code>φ</code> dengan Kontur <code>η_tt</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membaca nilai efisiensi total-ke-total yang dapat diharapkan berdasarkan koefisien aliran <code>φ</code> dan koefisien beban <code>ψ</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca nilai efisiensi total-ke-total yang dapat diharapkan berdasarkan koefisien aliran <code>φ</code> dan koefisien beban <code>ψ</code>.</p>
<h4>Poin bahasan</h4><p><strong>Diagram Smith</strong> (1965) merangkum hasil uji puluhan turbin aksial nyata dalam satu grafik: sumbu horizontal <strong><code>φ = C_a / u</code></strong>, sumbu vertikal <strong><code>ψ = Δh_0 / u^2</code></strong>, dengan kontur efisiensi <strong><code>η_tt</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>φ = C_a / u</code>; <code>ψ = Δh_0 / u^2</code> (asumsi reaksi <code>50%</code>, <code>h/c</code> wajar) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>(φ, ψ)</code> desain kandidat. 2. Plot titiknya pada diagram Smith. 3. Jika jatuh di area <code>ψ</code> terlalu tinggi (<code>&gt; 2</code>), tambah jumlah tingkat atau naikkan <code>u</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada reaksi <code>50%</code>: titik <code>(φ = 0,55; ψ = 1,0)</code> menembus efisiensi <strong><code>η_tt ≈ 93%</code></strong>, sedangkan <code>(φ = 0,90; ψ = 2,2)</code> turun ke <strong><code>~86%</code></strong>! Latihan: mengapa banyak desain turbin pesawat rela di <code>ψ = 1,8</code>? Jawaban: demi menghemat jumlah tingkat dan berat mesin!</p>
<h4>Batas Cakupan</h4><p>Angka diagram Smith mengasumsikan <em>tip clearance</em> minimal dan <code>M</code> subsonik.</p>
<h4>Keterkaitan</h4><p>Alat desain awal standar industri untuk turbin gas dan uap.</p>
<h4>Kesalahan umum</h4><p>Menganggap efisiensi <code>93%</code> tetap tercapai pada <code>ψ = 3,0</code> tanpa menambah kerugian.</p>
</details>
<details>
<summary><h3>B. Hubungan <code>φ</code>, <code>ψ</code>, dan Sudut Keluar Aliran (<code>α_2</code>, <code>β_2</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan sudut aliran segitiga kecepatan langsung dari pasangan <code>(φ, ψ)</code> pada tingkat reaksi <code>50%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan sudut aliran segitiga kecepatan langsung dari pasangan <code>(φ, ψ)</code> pada tingkat reaksi <code>50%</code>.</p>
<h4>Poin bahasan</h4><p>Untuk tingkat reaksi <code>50%</code> simetris dengan <code>C_a</code> konstan, sudut aliran keluar stator <strong><code>α_1</code></strong> dan keluar rotor <strong><code>β_2</code></strong> terhubung langsung lewat aljabar sederhana dengan <strong><code>φ</code></strong> dan <strong><code>ψ</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>tan α_1 = tan β_2 = (ψ + 1) / (2 φ)</code> (untuk <code>R = 0,50</code>) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masukkan <code>φ</code> dan <code>ψ</code> pilihan. 2. Hitung <code>tan α_1 = (ψ + 1)/(2 φ)</code>. 3. Pastikan sudut <code>α_1</code> berada di rentang aman <code>60–74°</code> dari arah aksial.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk desain <code>(φ = 0,60; ψ = 1,0)</code>: <strong><code>tan α_1 = (1 + 1)/(1,2) = 1,667</code></strong> → <strong><code>α_1 = 59,0°</code></strong>. Pada <code>(φ = 0,50; ψ = 1,5)</code>: <code>tan α_1 = 2,5</code> → <code>α_1 = 68,2°</code>. Latihan: apa bahaya bila <code>α_1 &gt; 75°</code>? Jawaban: bukaan kanal terlalu sempit (<em>throat</em>) sehingga rugi gesekan dan kebocoran melonjak.</p>
<h4>Batas Cakupan</h4><p>Bentuk sudut diukur dari arah aksial.</p>
<h4>Keterkaitan</h4><p>Menjembatani pilihan diagram Smith langsung ke geometri sudu.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus <code>tan α_1 = (ψ + 1)/(2φ)</code> untuk turbin impuls (<code>R = 0</code>).</p>
</details>
<details>
<summary><h3>C. Kriteria <em>Zweifel</em> untuk Jumlah Sudu Optimal (<em>Pitch-to-Chord</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan jarak antar-sudu (<em>pitch</em> <code>s</code>) agar aliran tidak mengalami <em>stall</em> namun jumlah sudu tetap ekonomis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan jarak antar-sudu (<em>pitch</em> <code>s</code>) agar aliran tidak mengalami <em>stall</em> namun jumlah sudu tetap ekonomis.</p>
<h4>Poin bahasan</h4><p><strong>Koefisien beban tangensial Zweifel (<code>Z</code>)</strong> mengontrol rasio jarak <code>s</code> terhadap panjang aksial <em>chord</em> <code>c_x</code>. Terlalu sedikit sudu memicu separasi aliran; terlalu banyak sudu menaikkan gesekan permukaan.</p>
<h4>Definisi &amp; notasi</h4><p><code>Z = 2 (s / c_x) cos^2 α_2 (tan α_1 − tan α_2) ≈ 0,80</code> (target klasik) (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan sudut masuk <code>α_1</code> dan keluar <code>α_2</code> baris sudu. 2. Tetapkan target <code>Z ≈ 0,8</code> (atau <code>0,9–1,0</code> pada profil modern). 3. Hitung rasio <code>s / c_x</code> lalu jumlah sudu <code>N_b = π D / s</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk baris sudu dengan <code>α_1 = 30°</code> (berlawanan), <code>α_2 = 65°</code>, dan <code>Z = 0,80</code>: <code>2 cos^2(65°)(tan 65° + tan 30°) = 0,357 × 2,722 = 0,972</code>, sehingga <strong><code>s / c_x = 0,80 / 0,972 = 0,82</code></strong>. Latihan: apa akibat memilih <code>Z = 1,6</code> (terlalu sedikit sudu)? Jawaban: beban per sudu terlalu berat dan aliran cepat <em>stall</em> di sisi isap.</p>
<h4>Batas Cakupan</h4><p>Profil modern terkendali (<em>high-lift airfoil</em>) mampu bekerja pada <code>Z ≈ 1,0–1,1</code>.</p>
<h4>Keterkaitan</h4><p>Melengkapi ukuran <em>chord</em> dan jumlah sudu pada desain tingkat.</p>
<h4>Kesalahan umum</h4><p>Memilih jumlah sudu semata-mata agar terlihat rapat tanpa menghitung <em>solidity</em> <code>c/s</code>.</p>
</details>
<details>
<summary><h3>D. Koreksi <em>Tip Clearance</em> terhadap Nilai Diagram Smith</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyesuaikan prediksi <code>η_tt</code> dari diagram Smith untuk ukuran celah ujung sudu aktual mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan prediksi <code>η_tt</code> dari diagram Smith untuk ukuran celah ujung sudu aktual mesin.</p>
<h4>Poin bahasan</h4><p>Grafik Smith asli dibuat dari eksperimen dengan celah sangat kecil (<code>c/h ≈ 0</code>). Sebelum dilaporkan sebagai estimasi realistis, efisiensi wajib dikurangi koreksi kebocoran <em>tip</em> dan ketidaksempurnaan manufaktur.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_nyata = η_Smith − Δη_tip − Δη_Re</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>η_Smith</code> dari kontur <code>(φ, ψ)</code>. 2. Kurangi <code>Δη_tip ≈ 1,5 (c/h)</code> untuk reaksi. 3. Koreksi efek skala bilangan Reynolds bila ukuran kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>η_Smith = 92,0%</code>, <code>c/h = 1,2%</code> (<code>Δη_tip ≈ 1,8%</code>), dan <code>Δη_Re = 0,7%</code>: prediksi realistis efisiensi tingkat adalah <strong><code>92,0 − 1,8 − 0,7 = 89,5%</code></strong>. Latihan: mengapa turbin kecil (<code>50 kW</code>) jarang menembus efisiensi turbin <code>500 MW</code>? Jawaban: karena <code>Re</code> rendah dan rasio <code>c/h</code> relatif besar.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku langsung untuk turbin radial.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 11 dan Bab 12 secara kuantitatif.</p>
<h4>Kesalahan umum</h4><p>Memasukkan angka mentah diagram Smith (<code>93%</code>) ke proposal turbin mikro.</p>
</details>
<details>
<summary><h3>E. Trade-off Panjang Mesin vs Efisiensi pada Turbin Pesawat &amp; Darat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan strategi desain <code>(φ, ψ)</code> turbin pembangkit listrik darat (berat tidak masalah) vs mesin jet pesawat (bobot kritis).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan strategi desain <code>(φ, ψ)</code> turbin pembangkit listrik darat (berat tidak masalah) vs mesin jet pesawat (bobot kritis).</p>
<h4>Poin bahasan</h4><p>Pembangkit darat memilih <strong><code>ψ ≈ 1,0</code></strong> agar efisien maksimal (<code>92–93%</code>) walau perlu <code>15–20</code> tingkat panjang. Mesin pesawat memaksa <strong><code>ψ ≈ 1,8–2,2</code></strong> agar cukup <code>1–2</code> tingkat turbin ringan meski efisiensi turun <code>~2–3%</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Trade-off utama: <code>N_tingkat ∝ 1 / ψ</code> vs penalti <code>η_tt(ψ)</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan penalti biaya bobot vs penalti bahan bakar. 2. Bandingkan <code>1</code> tingkat <code>ψ = 2,0</code> terhadap <code>2</code> tingkat <code>ψ = 1,0</code>. 3. Pilih konfigurasi dengan biaya siklus hidup terendah.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin gas aviasi <code>1</code> tingkat (<code>ψ = 2,0</code>, <code>η = 89%</code>) memangkas bobot rotor hampir separuh dibanding desain <code>2</code> tingkat (<code>ψ = 1,0</code>, <code>η = 92%</code>), menghemat bahan bakar angkut pesawat! Latihan: mengapa pembangkit darat tidak peduli bobot <code>2</code> tingkat? Jawaban: karena tidak perlu diterbangkan, sedangkan penghematan <code>3%</code> bahan bakar bernilai jutaan dolar.</p>
<h4>Batas Cakupan</h4><p>Studi pengantar integrasi mekanis-aerodinamis.</p>
<h4>Keterkaitan</h4><p>Penutup optimasi desain awal turbin aksial.</p>
<h4>Kesalahan umum</h4><p>Menerapkan kriteria desain turbin pesawat mentah-mentah ke PLTU batu bara.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Karakteristik Aliran, Choking, dan Pengoperasian Off-Design</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis perilaku turbin ketika tekanan, putaran, atau debit menyimpang dari titik desain nominal.</p>
<details>
<summary><h3>A. Peta Performa Turbin (Rasio Tekanan vs <em>Corrected Mass Flow</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membaca kurva karakteristik kompresibel turbin gas/uap yang menunjukkan fenomena mendatar (<em>choking</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca kurva karakteristik kompresibel turbin gas/uap yang menunjukkan fenomena mendatar (<em>choking</em>).</p>
<h4>Poin bahasan</h4><p>Ketika rasio tekanan <code>P_01 / P_02</code> dinaikkan melampaui rasio kritis (<strong><code>~1,85–2,0</code></strong> untuk gas diatomik), aliran di leher (<em>throat</em>) nosel mencapai Mach <code>1</code>. Laju massa terkoreksi <strong><code>ṁ √T_01 / P_01</code></strong> menjadi <strong>konstan</strong> (<em>choked</em>).</p>
<h4>Definisi &amp; notasi</h4><p><code>ṁ_corr = ṁ √T_01 / P_01 = konstan</code> saat <em>choked</em> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio tekanan <code>P_01 / P_02</code>. 2. Bandingkan dengan rasio kritis <code>[2/(k+1)]^(−k/(k−1))</code>. 3. Jika <em>choked</em>, laju massa hanya naik bila <code>P_01</code> dinaikkan atau <code>T_01</code> diturunkan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk udara (<code>k = 1,4</code>), rasio tekanan kritis adalah <strong><code>1,893</code></strong>. Pada <code>P_01/P_02 = 3,0</code>, nosel sudah <em>choked</em>, sehingga menurunkan tekanan buang ke <code>P_02/2</code> <strong>tidak menambah laju massa sama sekali</strong>! Latihan: bagaimana cara menambah <code>ṁ</code> pada turbin <em>choked</em>? Jawaban: menaikkan tekanan masuk <code>P_01</code>.</p>
<h4>Batas Cakupan</h4><p>Peta performa lengkap disediakan pabrikan turbin gas.</p>
<h4>Keterkaitan</h4><p>Esensial bagi kontrol dan operasi turbin gas serta <em>turbocharger</em>.</p>
<h4>Kesalahan umum</h4><p>Mengira debit turbin gas selalu terus naik seiring penurunan tekanan buang.</p>
</details>
<details>
<summary><h3>B. Hukum Elips Stodola (<em>Cone Law</em>) untuk Turbin Uap Multi-Tingkat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memprediksi hubungan tekanan masuk dan debit massa uap ketika turbin bekerja di beban parsial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi hubungan tekanan masuk dan debit massa uap ketika turbin bekerja di beban parsial.</p>
<h4>Poin bahasan</h4><p>Pada turbin uap multi-tingkat, perubahan laju massa <strong><code>ṁ</code></strong> terhadap tekanan hulu <code>P_1</code> dan hilir <code>P_2</code> mengikuti <strong>hukum elips Stodola</strong>, yang sangat akurat bahkan pada beban <code>30–100%</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ṁ / ṁ_0 = √[(P_1^2 − P_2^2) / (P_10^2 − P_20^2)] · √(T_10 / T_1)</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil data desain nominal <code>(ṁ_0, P_10, P_20, T_10)</code>. 2. Bila <code>P_2 &lt;&lt; P_1</code>, sederhanakan menjadi <code>ṁ / ṁ_0 ≈ P_1 / P_10</code>. 3. Gunakan untuk memprediksi tekanan <em>bleeding</em> saat beban turun.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin uap (<code>P_10 = 10 MPa</code>, <code>P_20 = 0,01 MPa</code>, <code>T</code> konstan) diturunkan bebannya hingga debit <strong><code>60%</code></strong>. Sesuai hukum Stodola, tekanan masuk otomatis turun menuju <strong><code>P_1 ≈ 0,60 × 10 = 6,0 MPa</code></strong> (operasi <em>sliding pressure</em>)! Latihan: apa keuntungan <em>sliding pressure</em>? Jawaban: menghindari rugi <em>throttling</em> pada katup masuk saat beban parsial.</p>
<h4>Batas Cakupan</h4><p>Paling akurat pada susunan banyak tingkat (<code>≥ 5</code> tingkat).</p>
<h4>Keterkaitan</h4><p>Alat operasi standar operator PLTU dan pabrik gula/kelapa sawit.</p>
<h4>Kesalahan umum</h4><p>Menjaga asumsi <code>P_1</code> tetap konstan ketika debit uap dipotong separuh.</p>
</details>
<details>
<summary><h3>C. Sudut Insidens (<em>Incidence</em>) dan <em>Stall</em> pada Sudu Rotor</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan anjloknya efisiensi saat rasio kecepatan <code>u / C_1</code> menyimpang jauh dari nilai desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan anjloknya efisiensi saat rasio kecepatan <code>u / C_1</code> menyimpang jauh dari nilai desain.</p>
<h4>Poin bahasan</h4><p>Saat putaran <code>N</code> atau debit berubah, segitiga kecepatan bergeser sehingga aliran relatif <code>W_1</code> menabrak tepi depan sudu dengan sudut meleset (<strong>sudut insidens <code>i = β_1 − β_1,blade</code></strong>). Bila <code>|i| &gt; 15–20°</code>, terjadi separasi (<em>stall</em>).</p>
<h4>Definisi &amp; notasi</h4><p><code>i = β_1,aliran − β_1,sudu</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung sudut <code>β_1,aliran</code> pada kondisi <em>off-design</em>. 2. Kurangi sudut fisik tepi masuk sudu. 3. Pastikan <code>|i|</code> berada di dalam <em>drag bucket</em> aman.</p>
<h4>Contoh &amp; latihan</h4><p>Bila sudu dirancang untuk <code>β_1 = 35°</code> namun saat <em>start-up</em> aliran datang di <code>β_1 = 60°</code>: <strong><code>i = +25°</code></strong>, memicu separasi kuat di sisi isap dan menurunkan efisiensi <code>η_b</code> secara tajam! Latihan: mengapa tepi depan sudu turbin dibuat agak tumpul (<em>round leading edge</em>)? Jawaban: agar lebih toleran terhadap perubahan sudut insidens dibanding ujung runcing.</p>
<h4>Batas Cakupan</h4><p>Karakteristik <em>stall</em> detail dipetakan lewat uji <em>cascade</em> terowongan angin.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 2 ke kurva efisiensi beban parsial.</p>
<h4>Kesalahan umum</h4><p>Mengira sudut keluar absolut <code>α_1</code> stator ikut berubah besar saat putaran rotor berubah.</p>
</details>
<details>
<summary><h3>D. Kurva Efisiensi vs Beban pada Turbin Air (Pelton, Francis, Kaplan)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan seberapa curam penurunan efisiensi saat debit sungai menyusut ke <code>30–50%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan seberapa curam penurunan efisiensi saat debit sungai menyusut ke <code>30–50%</code>.</p>
<h4>Poin bahasan</h4><p><strong>Pelton</strong> (pengaturan jarum <em>spear</em>) dan <strong>Kaplan</strong> (<em>double-regulated</em>) memiliki kurva efisiensi datar hingga beban <code>30%</code>, sedangkan <strong>Francis</strong> mulai turun di bawah <code>60%</code> dan <em>propeller</em> tetap anjlok tajam di bawah <code>70%</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Rentang operasi efisien (<code>η &gt; 80%</code>): Pelton/Kaplan <code>25–100%</code>; Francis <code>50–100%</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot profil debit sungai musiman (kemarau vs hujan). 2. Cocokkan dengan kurva efisiensi masing-masing tipe. 3. Pertimbangkan memakai 2 unit turbin lebih kecil dibanding 1 unit besar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada PLTA yang sering menerima debit <strong><code>40%</code></strong> saat musim kemarau, turbin <strong>Kaplan</strong> masih memberi <strong><code>η ≈ 87%</code></strong>, sedangkan turbin <em>propeller</em> tetap jatuh ke <strong><code>~55%</code></strong> (kehilangan <code>32%</code> potensi energi!). Latihan: mengapa turbin Pelton tetap sangat efisien di debit kecil? Jawaban: karena kecepatan jet <code>C_1</code> dan sudut semprot tetap sama saat jarum <em>spear</em> diperkecil.</p>
<h4>Batas Cakupan</h4><p>Peta detail PLTA ada di Buku 76.</p>
<h4>Keterkaitan</h4><p>Melengkapi evaluasi <em>off-design</em> antara turbin termal dan hidraulik.</p>
<h4>Kesalahan umum</h4><p>Memilih satu turbin Francis raksasa untuk sungai yang debit kemaraunya turun <code>80%</code>.</p>
</details>
<details>
<summary><h3>E. Kavitasi Singkat dan <em>Thoma Cavitation Factor</em> pada Turbin Reaksi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali batas tekanan isap minimum agar gelembung uap air tidak merusak permukaan <em>runner</em> Francis/Kaplan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali batas tekanan isap minimum agar gelembung uap air tidak merusak permukaan <em>runner</em> Francis/Kaplan.</p>
<h4>Poin bahasan</h4><p>Pada sisi tekanan rendah di hilir <em>runner</em> reaksi, bila tekanan statis turun di bawah tekanan uap air <strong><code>P_v</code></strong>, gelembung uap terbentuk lalu pecah keras (<em>implosion</em>) mengikis logam (<strong>kavitasi</strong>).</p>
<h4>Definisi &amp; notasi</h4><p><code>σ = (H_atm − H_v − H_s) / H</code> (faktor Thoma) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>σ</code> lokasi berdasarkan ketinggian pasang <em>runner</em> <code>H_s</code> di atas muka air hilir. 2. Bandingkan dengan <code>σ_kritis(N_s)</code> dari pabrikan. 3. Pastikan <strong><code>σ &gt; σ_kritis</code></strong>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>H_atm = 10,3 m</code>, <code>H_v = 0,3 m</code>, <code>H = 50 m</code>, dan <code>σ_kritis = 0,12</code>: tinggi pasang maksimum <em>runner</em> adalah <code>H_s,max = 10,0 − 0,12(50) = </code><strong><code>+4,0 m</code></strong> (bila negatif, <em>runner</em> wajib ditanam di bawah muka air hilir!). Latihan: mengapa turbin Pelton bebas kavitasi? Jawaban: karena seluruh roda berputar di udara bertekanan atmosfer.</p>
<h4>Batas Cakupan</h4><p>Perhitungan kavitasi lengkap termasuk pengaruh ketinggian lokasi ada di Buku 76.</p>
<h4>Keterkaitan</h4><p>Batas fisik penting operasi <em>off-design</em> turbin reaksi hidraulik.</p>
<h4>Kesalahan umum</h4><p>Memasang turbin Kaplan terlalu tinggi di atas muka sungai tanpa mengecek <code>σ</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Tinjauan Singkat Material, Pendinginan Sudu, dan Batas Mekanik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menautkan parameter aerodinamika (kecepatan keliling <code>u</code>, suhu masuk <code>T_3</code>) dengan realitas kekuatan material dan umur pakai.</p>
<details>
<summary><h3>A. Tegangan Sentrifugal pada Akar Sudu (<em>Centrifugal Pull</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung tegangan tarik di pangkal sudu akibat putaran tinggi yang membatasi kecepatan tip <code>u_tip</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tegangan tarik di pangkal sudu akibat putaran tinggi yang membatasi kecepatan tip <code>u_tip</code>.</p>
<h4>Poin bahasan</h4><p>Gaya sentrifugal tiap potongan sudu menarik pangkalnya ke luar. Pada sudu lurus, tegangan maksimum berbanding lurus dengan <strong><code>ρ_m u_tip^2</code></strong> dan rasio luas anulus <strong><code>A N^2</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>σ_root = (ρ_m ω^2 / 2)(r_tip^2 − r_hub^2)</code> (penampang konstan) (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan densitas material sudu <code>ρ_m</code> (baja <code>7850</code>, titanium <code>4500 kg/m³</code>). 2. Evaluasi <code>σ_root</code> dalam <code>MPa</code>. 3. Kurangi <code>σ_root</code> sebesar <code>30–40%</code> bila sudu diruncingkan (<em>tapered</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Sudu baja lurus (<code>ρ_m = 7850 kg/m³</code>) dengan <code>r_hub = 0,5 m</code>, <code>r_tip = 0,9 m</code>, dan <code>ω = 314 rad/s</code> (<code>3000 rpm</code>): <strong><code>σ_root = 0,5 × 7850 × 314^2 × 0,56 = 217 MPa</code></strong>. Latihan: berapa tegangan bila diganti titanium? Jawaban: turun ke <strong><code>~124 MPa</code></strong> (lebih ringan <code>43%</code>!).</p>
<h4>Batas Cakupan</h4><p>Perhitungan tegangan lentur gas dan getaran dibahas pada elemen mesin.</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas atas <code>u_max</code> yang sebelumnya dipakai di Bab 3 dan Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengira memperbesar diameter cakram tanpa batas selalu aman selama poros diperkuat.</p>
</details>
<details>
<summary><h3>B. Kebutuhan Pendinginan Sudu pada Turbin Gas Suhu Tinggi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami bagaimana <em>film cooling</em> dan <em>thermal barrier coating</em> memungkinkan gas masuk melampaui titik leleh logam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana <em>film cooling</em> dan <em>thermal barrier coating</em> memungkinkan gas masuk melampaui titik leleh logam.</p>
<h4>Poin bahasan</h4><p>Turbin gas modern beroperasi pada suhu masuk <strong><code>T_3 = 1400–1700 °C</code></strong> — jauh di atas titik leleh <em>superalloy</em> nikel (<code>~1350 °C</code>)! Hal ini dimungkinkan oleh <strong>pendinginan internal</strong>, <em><strong>film cooling</strong></em>, dan <strong>lapisan keramik TBC</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Efektivitas pendinginan <code>φ_c = (T_gas − T_logam) / (T_gas − T_udara_pendingin)</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil udara pendingin dari keluaran kompresor (<code>T_c ≈ 400–600 °C</code>). 2. Hitung target suhu permukaan logam <code>T_logam</code> (<code>≤ 950–1050 °C</code>). 3. Cek bahwa konsumsi udara pendingin (<code>~5–15%</code>) tidak menggerus efisiensi siklus.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>T_gas = 1500 °C</code>, <code>T_c = 500 °C</code>, dan efektivitas pendinginan <strong><code>φ_c = 0,55</code></strong>: suhu logam terjaga di <strong><code>T_logam = 1500 − 0,55(1000) = 950 °C</code></strong>! Latihan: mengapa lubang kecil <em>film cooling</em> dibuat miring? Jawaban: agar udara dingin menempel menyelimuti permukaan sudu, bukan terlempar ke aliran utama.</p>
<h4>Batas Cakupan</h4><p>Perpindahan panas konveksi rinci ada pada mata kuliah Perpindahan Panas.</p>
<h4>Keterkaitan</h4><p>Pengantar sebelum kajian turbin gas penuh di Buku 75.</p>
<h4>Kesalahan umum</h4><p>Mengira turbin gas <code>1600 °C</code> dibuat dari logam murni yang tahan <code>1600 °C</code> tanpa pendinginan.</p>
</details>
<details>
<summary><h3>C. Getaran Sudu, Frekuensi Alami, dan Diagram Campbell</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali bahaya resonansi ketika frekuensi eksitasi sudu stator bertepatan dengan frekuensi alami sudu rotor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bahaya resonansi ketika frekuensi eksitasi sudu stator bertepatan dengan frekuensi alami sudu rotor.</p>
<h4>Poin bahasan</h4><p>Setiap kali sudu rotor melewati bangun aliran (<em>wake</em>) dari <strong><code>N_s</code> buah sudu stator</strong>, ia menerima pukulan periodik berfrekuensi <strong><code>N_s × (N/60)</code> Hz</strong>. <strong>Diagram Campbell</strong> memastikan tidak ada perpotongan berbahaya di putaran operasi.</p>
<h4>Definisi &amp; notasi</h4><p><code>f_eksitasi = k · N_stator · (N / 60)</code> (<code>k = 1, 2, ...</code>) (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Plot frekuensi alami sudu terhadap putaran <code>N</code>. 2. Gambar garis kipas eksitasi (<em>engine order</em>). 3. Pastikan titik potong menjauh minimal <code>±5–10%</code> dari putaran nominal.</p>
<h4>Contoh &amp; latihan</h4><p>Jika mesin berputar <code>3000 rpm</code> (<code>50 Hz</code>) dan memiliki <code>48</code> sudu stator: frekuensi eksitasi utamanya adalah <strong><code>48 × 50 = 2400 Hz</code></strong>. Latihan: apa dampak jika frekuensi alami sudu tepat <code>2400 Hz</code>? Jawaban: resonansi beramplitudo tinggi yang dapat mematahkan sudu akibat kelelahan (<em>high-cycle fatigue</em>) dalam hitungan jam.</p>
<h4>Batas Cakupan</h4><p>Analisis modal elemen hingga dibahas di buku getaran mekanis.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa jumlah sudu stator dan rotor sering dipilih saling koprima.</p>
<h4>Kesalahan umum</h4><p>Menyamakan jumlah sudu stator dan rotor secara persis sehingga seluruh pukulan terjadi serentak.</p>
</details>
<details>
<summary><h3>D. Pengaruh <em>Creep</em> (Rangkak), Korosi, dan Erosi terhadap Umur Pakai</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan mekanisme degradasi jangka panjang pada turbin uap, gas, dan air.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan mekanisme degradasi jangka panjang pada turbin uap, gas, dan air.</p>
<h4>Poin bahasan</h4><p>Turbin gas dan uap HP mengalami <em><strong>creep</strong></em> (deformasi permanen lambat akibat suhu + tegangan), sedangkan turbin air rentan terhadap <strong>erosi pasir</strong> dan <strong>kavitasi</strong>, serta turbin uap LP rentan terhadap <strong>erosi tetesan air</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah praktis <em>creep</em>: kenaikan suhu logam <code>~20 °C</code> dapat memangkas umur pakai hingga separuhnya (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi mekanisme dominan sesuai jenis fluida kerja. 2. Jadwalkan inspeksi <em>borescope</em> dan uji NDT berkala. 3. Ganti lapisan pelindung (<em>coating</em>) sebelum logam dasar terkikis.</p>
<h4>Contoh &amp; latihan</h4><p>Jika umur desain <em>blade</em> HP turbin gas adalah <code>25.000 jam</code> pada <code>900 °C</code>, pengoperasian berlebih konstan di <code>920 °C</code> berpotensi memangkas umurnya menjadi hanya <strong><code>~12.500 jam</code></strong>. Latihan: mengapa filter udara masuk turbin gas sangat penting? Jawaban: untuk mencegah debu merusak profil sudu dan menyumbat lubang <em>film cooling</em>.</p>
<h4>Batas Cakupan</h4><p>Pengantar keandalan dan pemeliharaan prediktif.</p>
<h4>Keterkaitan</h4><p>Kaitkan kembali dengan efisiensi dan rugi-rugi Bab 11.</p>
<h4>Kesalahan umum</h4><p>Mendorong turbin gas melebihi suhu desain hanya untuk mengejar daya sesaat.</p>
</details>
<details>
<summary><h3>E. Ringkasan Batas Geometri dan Kecepatan Tip Praktis</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyediakan acuan cepat angka batas <code>u_tip</code>, <code>T_inlet</code>, dan <code>h/D</code> di dunia industri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan acuan cepat angka batas <code>u_tip</code>, <code>T_inlet</code>, dan <code>h/D</code> di dunia industri.</p>
<h4>Poin bahasan</h4><p>Batasan praktis memandu desainer agar segera mendeteksi rancangan yang tidak realistis sebelum masuk simulasi mahal.</p>
<h4>Definisi &amp; notasi</h4><p>Tipikal industri: <code>u_tip</code> uap LP <code>≤ 500–600 m/s</code>; gas <code>≤ 400–500 m/s</code>; air <code>≤ 40–60 m/s</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan <code>u_tip</code> hasil hitungan dengan batas praktis fluida kerja. 2. Periksa rasio tinggi sudu terhadap diameter (<code>h/D ≤ 0,30</code>). 3. Cek apakah material standar masih memadai.</p>
<h4>Contoh &amp; latihan</h4><p>Rancangan turbin Pelton dengan <code>u_tip = 90 m/s</code> (setara <code>H ≈ 1600 m</code>) masih layak dengan baja <em>martensitic</em>, tetapi rancangan <code>u_tip = 700 m/s</code> pada turbin uap darat sudah melampaui batas aman baja biasa! Latihan: mengapa <code>u_tip</code> air jauh lebih rendah daripada uap? Jawaban: karena <em>head</em> air terbatas dan kavitasi membatasi kecepatan lokal.</p>
<h4>Batas Cakupan</h4><p>Nilai acuan dapat bergeser seiring kemajuan material komposit dan <em>titanium aluminide</em>.</p>
<h4>Keterkaitan</h4><p>Menutup keterkaitan mekanika ke arah perancangan sistem Bab 15–18.</p>
<h4>Kesalahan umum</h4><p>Mendesain turbin hanya berdasarkan rumus Euler tanpa mengecek batas fisik material.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Instrumentasi, Pengujian Performa, dan Standar Uji Turbin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengukur daya, laju massa, tekanan, suhu, dan efisiensi turbin secara akurat di lapangan.</p>
<details>
<summary><h3>A. Pengukuran Tekanan Stagnasi (<code>P_0</code>) dan Statis (<code>P</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan peran <em>Pitot/Kiel probe</em> untuk tekanan stagnasi dan <em>wall tap</em> untuk tekanan statis pada saluran turbin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan peran <em>Pitot/Kiel probe</em> untuk tekanan stagnasi dan <em>wall tap</em> untuk tekanan statis pada saluran turbin.</p>
<h4>Poin bahasan</h4><p>Pada aliran berkecepatan tinggi (<code>M &gt; 0,2</code>), tekanan total <strong><code>P_0</code></strong> lebih besar daripada tekanan statis <strong><code>P</code></strong> sebesar tekanan dinamis. <em><strong>Kiel probe</strong></em> kebal terhadap ketidaklurusan sudut aliran hingga <code>±40°</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_0 − P = ½ ρ C^2</code> (tak terkompresi) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang <em>wall pressure tap</em> rata dinding untuk <code>P</code>. 2. Pasang <em>Kiel probe</em> menghadap aliran untuk <code>P_0</code>. 3. Pastikan selang transduser bebas kebocoran dan gelembung air.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>ρ = 1,2 kg/m³</code> dan <code>C = 100 m/s</code>, selisih <strong><code>P_0 − P = 0,5 × 1,2 × 10.000 = 6,0 kPa</code></strong>. Latihan: apa akibatnya bila sensor <em>wall tap</em> salah dianggap sebagai tekanan stagnasi? Jawaban: efisiensi turbin <code>η_tt</code> akan terhitung keliru.</p>
<h4>Batas Cakupan</h4><p>Koreksi efek kompresibilitas wajib dipakai bila <code>M &gt; 0,3</code>.</p>
<h4>Keterkaitan</h4><p>Mendukung verifikasi definisi <code>η_tt</code> vs <code>η_ts</code> Bab 7/B.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan antara tekanan statis dan stagnasi pada kecepatan gas tinggi.</p>
</details>
<details>
<summary><h3>B. Pengukuran Suhu Stagnasi dan Faktor <em>Recovery</em> Termokopel</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengoreksi pembacaan suhu probe gas berkecepatan tinggi akibat perlambatan aliran yang tidak sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengoreksi pembacaan suhu probe gas berkecepatan tinggi akibat perlambatan aliran yang tidak sempurna.</p>
<h4>Poin bahasan</h4><p>Termokopel yang menghadap gas panas tidak selalu menangkap <code>100%</code> energi kinetik menjadi suhu. Nilai terukur <strong><code>T_meas</code></strong> berada di antara <code>T</code> statis dan <code>T_0</code> stagnasi, dihubungkan oleh <em>recovery factor</em> <strong><code>r_f</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>r_f = (T_meas − T) / (T_0 − T)</code> (<code>r_f ≈ 0,65–0,95</code>) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan nilai <code>r_f</code> dari kalibrasi pabrikan probe. 2. Hitung <code>T_0 − T = C^2 / (2 c_p)</code>. 3. Koreksi suhu stagnasi sebenarnya sebelum menghitung <code>Δh</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Udara (<code>c_p = 1005 J/kg·K</code>) mengalir <code>200 m/s</code> (<code>C^2/(2 c_p) = 19,9 K</code>). Dengan <code>r_f = 0,70</code>, probe membaca <strong><code>5,97 K</code></strong> lebih rendah daripada <code>T_0</code> sebenarnya! Latihan: mengapa galat <code>6 K</code> sangat berarti di turbin gas? Jawaban: dapat menggeser perhitungan efisiensi hingga <code>~1,5–2%</code>.</p>
<h4>Batas Cakupan</h4><p>Juga perlu pelindung radiasi (<em>radiation shield</em>) di atas <code>600 °C</code>.</p>
<h4>Keterkaitan</h4><p>Menjamin keakuratan uji efisiensi turbin gas.</p>
<h4>Kesalahan umum</h4><p>Memakai termokopel telanjang langsung untuk mengukur suhu stagnasi gas <code>300 m/s</code>.</p>
</details>
<details>
<summary><h3>C. Pengukuran Torsi, Putaran, dan Daya Poros (<code>P = T ω</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung daya mekanik turbin menggunakan <em>torque meter</em> inline atau dinamometer air/elektrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung daya mekanik turbin menggunakan <em>torque meter</em> inline atau dinamometer air/elektrik.</p>
<h4>Poin bahasan</h4><p>Daya poros aktual diukur dari perkalian <strong>torsi <code>T</code></strong> (<code>N·m</code>) dan <strong>kecepatan sudut <code>ω = 2π N / 60</code></strong> (<code>rad/s</code>), sebelum dibandingkan dengan daya keluaran generator listrik.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_poros = 2 π N T / 60</code> (<code>Watt</code>) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur putaran <code>N</code> dengan takometer optik/magnetik. 2. Ukur torsi <code>T</code> dengan <em>strain gauge</em> poros atau <em>cradled dynamometer</em>. 3. Hitung efisiensi mekanik <code>η_m = P_generator / P_poros</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah turbin menghasilkan torsi <code>T = 1592 N·m</code> pada <code>N = 3000 rpm</code> (<code>ω = 314,2 rad/s</code>): <strong><code>P_poros = 1592 × 314,2 = 500 kW</code></strong>. Latihan: berapa torsi bila daya tetap <code>500 kW</code> tetapi putaran naik ke <code>6000 rpm</code>? Jawaban: separuhnya (<code>796 N·m</code>).</p>
<h4>Batas Cakupan</h4><p>Standar uji penerimaan merujuk IEC 60041 (air) dan ASME PTC 6 (uap).</p>
<h4>Keterkaitan</h4><p>Verifikasi langsung keluaran persamaan Euler Bab 2.</p>
<h4>Kesalahan umum</h4><p>Lupa mengonversi <code>rpm</code> ke <code>rad/s</code> saat mengalikan torsi.</p>
</details>
<details>
<summary><h3>D. Pengukuran Laju Aliran Fluida (Orifis, Venturi, dan Ultrasonik)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih metode pengukuran debit air atau uap yang minim jatuh tekanan dan tahan suhu tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih metode pengukuran debit air atau uap yang minim jatuh tekanan dan tahan suhu tinggi.</p>
<h4>Poin bahasan</h4><p>Pada turbin air pipa pesat besar, <strong>flowmeter ultrasonik</strong> (<em>transit-time</em>) menjadi pilihan utama karena tanpa jatuh tekanan. Pada turbin uap, <strong>nosel aliran ASME</strong> berakurasi tinggi dipakai di pipa utama.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q = C_d A_t √[2 ΔP / (ρ (1 − β^4))]</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang bagian pipa lurus <code>10–20 D</code> di hulu alat ukur. 2. Koreksi densitas fluida terhadap <code>P</code> dan <code>T</code> lokal. 3. Laporkan ketidakpastian debit (target <code>&lt; ±1%</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Pipa berdiameter <code>D = 0,4 m</code> dengan orifis <code>β = 0,6</code> mengalami <code>ΔP = 40 kPa</code> (air, <code>C_d = 0,61</code>): <code>A_t = 0,0452 m²</code>, sehingga <strong><code>Q = 0,61 × 0,0452 × √(80/0,870) = 0,264 m³/s</code></strong>. Latihan: mengapa Venturi dipilih dibanding orifis pada pipa permanen? Jawaban: pemulihan tekanannya jauh lebih tinggi sehingga rugi head permanen kecil.</p>
<h4>Batas Cakupan</h4><p>Kalibrasi ulang diperlukan bila orifis mulai tumpul akibat erosi.</p>
<h4>Keterkaitan</h4><p>Kunci perhitungan efisiensi keseluruhan turbin.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan panjang pipa lurus di hulu flowmeter sehingga profil kecepatan berputar.</p>
</details>
<details>
<summary><h3>E. Propagasi Ketidakpastian dalam Uji Efisiensi Turbin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan batas kepercayaan (<code>±Δη</code>) dari hasil pengukuran efisiensi turbin di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas kepercayaan (<code>±Δη</code>) dari hasil pengukuran efisiensi turbin di lapangan.</p>
<h4>Poin bahasan</h4><p>Karena efisiensi adalah hasil bagi daya keluar terhadap energi masuk (<strong><code>η = P / (ρ g H Q)</code></strong>), ketidakpastian relatifnya adalah akar jumlah kuadrat (RSS) seluruh sensor penyusunnya.</p>
<h4>Definisi &amp; notasi</h4><p><code>u_η / η = √[(u_P/P)^2 + (u_H/H)^2 + (u_Q/Q)^2]</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Daftar ketidakpastian masing-masing instrumen (<code>u_P</code>, <code>u_H</code>, <code>u_Q</code>). 2. Gabungkan secara RSS. 3. Pastikan toleransi uji lebih kecil daripada selisih garansi pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>u_P/P = 0,5%</code>, <code>u_H/H = 0,4%</code>, dan <code>u_Q/Q = 1,2%</code>: <strong><code>u_η/η = √(0,25 + 0,16 + 1,44) = 1,36%</code></strong> (pada <code>η = 90%</code>, berarti <code>90 ± 1,2%</code>). Latihan: sensor mana yang paling menentukan untuk ditingkatkan? Jawaban: <strong>debit <code>Q</code></strong> karena mendominasi kuadrat total.</p>
<h4>Batas Cakupan</h4><p>Pendekatan RSS linier untuk variabel independen.</p>
<h4>Keterkaitan</h4><p>Mencegah sengketa uji serah-terima proyek pembangkit.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan seluruh galat instrumen secara linier alih-alih akar kuadrat.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Desain Konseptual Lengkap: Satu Tingkat Turbin Impuls</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan segitiga kecepatan, sudut sudu, dan efisiensi diagram dalam satu studi perhitungan utuh turbin impuls.</p>
<details>
<summary><h3>A. Spesifikasi Input dan Perhitungan Kecepatan Jet (<code>C_1</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan kebutuhan laju massa dan kecepatan semprotan keluar nosel dari spesifikasi daya dan entalpi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kebutuhan laju massa dan kecepatan semprotan keluar nosel dari spesifikasi daya dan entalpi.</p>
<h4>Poin bahasan</h4><p>Sebuah tingkat turbin impuls satu baris menerima uap dengan jatuh entalpi isentropik <strong><code>Δh_s = 120 kJ/kg</code></strong>, efisiensi nosel <code>η_n = 0,94</code>, dan sudut nosel <strong><code>α_1 = 70°</code></strong> dari aksial.</p>
<h4>Definisi &amp; notasi</h4><p><code>C_1 = √(2 η_n Δh_s)</code>; <code>C_u1 = C_1 sin α_1</code>; <code>C_a1 = C_1 cos α_1</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan jet <code>C_1</code>. 2. Pecah ke komponen tangensial <code>C_u1</code> dan aksial <code>C_a1</code>. 3. Tetapkan kecepatan keliling <code>u ≈ 0,46 C_1 sin α_1</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh <strong><code>C_1 = √(2 × 0,94 × 120.000) = 475,0 m/s</code></strong>, <strong><code>C_u1 = 446,3 m/s</code></strong>, dan <strong><code>C_a1 = 162,5 m/s</code></strong>. Kecepatan sudu optimum dipilih <strong><code>u = 205 m/s</code></strong>. Latihan: berapa diameter rata-rata <code>D</code> bila putaran <code>3000 rpm</code>? Jawaban: <code>60 × 205 / (3000 π) = 1,305 m</code>.</p>
<h4>Batas Cakupan</h4><p>Desain awal <em>meanline 1D</em> sebelum evaluasi 3D.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 2 dan Bab 3 dalam alur desain terpadu.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>C_1</code> ideal tanpa faktor rugi nosel <code>η_n</code>.</p>
</details>
<details>
<summary><h3>B. Segitiga Kecepatan Masuk dan Sudut Sudu (<code>β_1</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kecepatan relatif <code>W_1</code> dan sudut fisik tepi masuk sudu rotor agar bebas insidens.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kecepatan relatif <code>W_1</code> dan sudut fisik tepi masuk sudu rotor agar bebas insidens.</p>
<h4>Poin bahasan</h4><p>Dengan mengurangkan <code>u</code> dari <code>C_u1</code>, kita memperoleh komponen tangensial relatif <strong><code>W_u1 = C_u1 − u</code></strong> dan sudut masuk sudu <strong><code>β_1</code></strong> yang mulus.</p>
<h4>Definisi &amp; notasi</h4><p><code>W_u1 = C_u1 − u</code>; <code>tan β_1 = W_u1 / C_a1</code>; <code>W_1 = √(W_u1^2 + C_a1^2)</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>W_u1</code>. 2. Hitung sudut <code>β_1 = arctan(W_u1 / C_a1)</code>. 3. Hitung besar kecepatan relatif <code>W_1</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dari data Bab 16/A: <strong><code>W_u1 = 446,3 − 205 = 241,3 m/s</code></strong>, <code>C_a1 = 162,5 m/s</code> → <strong><code>β_1 = 56,0°</code></strong> dan <strong><code>W_1 = 290,9 m/s</code></strong>. Latihan: mengapa <code>W_1</code> lebih kecil dari <code>C_1</code>? Jawaban: karena sudu ikut melaju searah semprotan uap.</p>
<h4>Batas Cakupan</h4><p>Asumsi tanpa rugi insidens di titik desain.</p>
<h4>Keterkaitan</h4><p>Menyiapkan parameter masuk kanal rotor.</p>
<h4>Kesalahan umum</h4><p>Mengira sudut masuk sudu <code>β_1</code> selalu sama dengan sudut nosel <code>α_1</code>.</p>
</details>
<details>
<summary><h3>C. Segitiga Kecepatan Keluar dengan Rugi Gesekan Sudu (<code>k = 0,90</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan kecepatan relatif keluar <code>W_2</code> dan komponen absolut keluar <code>C_2</code> dengan sudut simetris <code>β_2 = β_1</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kecepatan relatif keluar <code>W_2</code> dan komponen absolut keluar <code>C_2</code> dengan sudut simetris <code>β_2 = β_1</code>.</p>
<h4>Poin bahasan</h4><p>Untuk turbin impuls simetris (<code>β_2 = β_1 = 56°</code>) dengan koefisien gesekan <strong><code>k = 0,90</code></strong>, kecepatan relatif melambat menjadi <strong><code>W_2 = k W_1</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>W_2 = k W_1</code>; <code>C_u2 = u − W_2 sin β_2</code>; <code>C_a2 = W_2 cos β_2</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>W_2 = 0,90 W_1</code>. 2. Hitung <code>W_u2</code> dan <code>C_u2</code>. 3. Hitung kecepatan buang absolut <code>C_2</code> dan periksa sudut buang.</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh <strong><code>W_2 = 0,90 × 290,9 = 261,8 m/s</code></strong>, <code>W_2 sin 56° = 217,0 m/s</code> → <strong><code>C_u2 = 205 − 217,0 = −12,0 m/s</code></strong> (nyaris murni aksial!) dan <strong><code>C_a2 = 146,4 m/s</code></strong> (<code>C_2 = 146,9 m/s</code>). Latihan: mengapa <code>C_u2 ≈ 0</code> sangat ideal? Jawaban: meminimalkan energi kinetik buang <code>C_2^2/2</code>.</p>
<h4>Batas Cakupan</h4><p>Sudu asimetris juga dipakai untuk menjaga <code>C_a</code> tetap konstan.</p>
<h4>Keterkaitan</h4><p>Melengkapi segitiga kecepatan Bab 16/B.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan tanda minus <code>C_u2 = −12,0 m/s</code> saat menghitung kerja Euler.</p>
</details>
<details>
<summary><h3>D. Perhitungan Kerja Euler, Daya, dan Efisiensi Tingkat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggabungkan kedua segitiga kecepatan untuk menghitung <code>w_E</code>, laju massa <code>ṁ</code> untuk <code>2 MW</code>, dan efisiensi total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan kedua segitiga kecepatan untuk menghitung <code>w_E</code>, laju massa <code>ṁ</code> untuk <code>2 MW</code>, dan efisiensi total.</p>
<h4>Poin bahasan</h4><p>Dari perubahan momentum tangensial <strong><code>ΔC_u = C_u1 − C_u2</code></strong>, diperoleh kerja spesifik rotor dan efisiensi diagram <strong><code>η_b</code></strong> serta total-ke-statis <strong><code>η_ts</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>w_E = u (C_u1 − C_u2)</code>; <code>η_ts = w_E / Δh_s</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>w_E</code> dalam <code>kJ/kg</code>. 2. Hitung <code>ṁ = P / w_E</code>. 3. Evaluasi <code>η_b</code> dan <code>η_ts</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>u = 205 m/s</code> dan <code>ΔC_u = 446,3 − (−12,0) = 458,3 m/s</code>: <strong><code>w_E = 205 × 458,3 = 93,95 kJ/kg</code></strong>. Untuk daya <code>2,0 MW</code>, laju massa <strong><code>ṁ = 2000 / 93,95 = 21,3 kg/s</code></strong>. Efisiensi tingkat: <strong><code>η_ts = 93,95 / 120 = 78,3%</code></strong>. Latihan: berapa <code>η_tt</code> jika <code>C_2^2/2 = 10,8 kJ/kg</code> dikembalikan ke tingkat berikutnya? Jawaban: <code>93,95 / (120 − 10,8) = 86,0%</code>.</p>
<h4>Batas Cakupan</h4><p>Belum termasuk rugi <em>windage</em> dan kebocoran diafragma.</p>
<h4>Keterkaitan</h4><p>Verifikasi menyeluruh perhitungan tingkat impuls.</p>
<h4>Kesalahan umum</h4><p>Melaporkan <code>η_b</code> (<code>83,3%</code>) seolah itu efisiensi keseluruhan tingkat (<code>78,3%</code>).</p>
</details>
<details>
<summary><h3>E. Audit Tinggi Sudu dan Rasio <code>h / D</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memeriksa kelayakan geometri fisik tinggi sudu keluar dari persamaan kontinuitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kelayakan geometri fisik tinggi sudu keluar dari persamaan kontinuitas.</p>
<h4>Poin bahasan</h4><p>Menggunakan volume spesifik uap keluar <code>v_2</code> (misal <code>0,60 m³/kg</code>), kita menghitung tinggi sudu <strong><code>h</code></strong> dan memastikan ia tidak terlalu pendek atau terlalu panjang dibanding diameter <code>D</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>h = ṁ v_2 / (π D C_a2)</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Substitusikan <code>ṁ</code>, <code>v_2</code>, <code>D</code>, dan <code>C_a2</code>. 2. Periksa bahwa <code>h ≥ 15–20 mm</code> (agar rugi <em>endwall</em> kecil) dan <code>h/D ≤ 0,25</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>ṁ = 21,3 kg/s</code>, <code>v_2 = 0,60 m³/kg</code>, <code>D = 1,305 m</code>, dan <code>C_a2 = 146,4 m/s</code>: <strong><code>h = (21,3 × 0,60) / (π × 1,305 × 146,4) = 0,0213 m = 21,3 mm</code></strong>. Ini masih <strong>layak penuh keliling</strong> (<em>full admission</em>)! Latihan: apa yang dilakukan jika <code>v_2</code> hanya <code>0,15 m³/kg</code> (<code>h = 5,3 mm</code>)? Jawaban: gunakan <em>partial admission</em> <code>e ≈ 0,25–0,30</code>.</p>
<h4>Batas Cakupan</h4><p>Penutup studi kasus impuls sebelum studi kasus reaksi Bab 17.</p>
<h4>Keterkaitan</h4><p>Mengaitkan Bab 8/D dan 8/E secara numerik.</p>
<h4>Kesalahan umum</h4><p>Menyelesaikan perhitungan sudut sudu tanpa pernah mengecek apakah tinggi sudunya masuk akal.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Desain Konseptual Lengkap: Satu Tingkat Turbin Reaksi 50%</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulang alur perhitungan lengkap untuk tingkat reaksi simetris <code>50%</code> dan membandingkannya langsung dengan impuls Bab 16.</p>
<details>
<summary><h3>A. Parameter Awal Simetris dan Koefisien <code>(φ, ψ)</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan parameter awal tingkat reaksi <code>50%</code> agar memiliki efisiensi diagram tinggi pada kecepatan keliling <code>u = 205 m/s</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan parameter awal tingkat reaksi <code>50%</code> agar memiliki efisiensi diagram tinggi pada kecepatan keliling <code>u = 205 m/s</code>.</p>
<h4>Poin bahasan</h4><p>Dengan <strong><code>u = 205 m/s</code></strong> yang sama seperti Bab 16, kita memilih <strong><code>Δh_s ≈ 75 kJ/kg</code></strong> (lebih ringan daripada impuls <code>120 kJ/kg</code>) sehingga koefisien beban <strong><code>ψ ≈ 1,57</code></strong> (dengan <code>Δh_0 ≈ 66 kJ/kg</code>), <code>φ = 0,60</code>, dan <strong><code>C_a = 123 m/s</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>C_a = φ u</code>; <code>α_1 = β_2</code>; <code>α_2 = β_1</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan <code>u</code> dan <code>Δh_s</code> tingkat. 2. Hitung <code>C_a = φ u</code>. 3. Manfaatkan simetri profil stator dan rotor.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>α_1 = β_2 = 65°</code> dari aksial: <strong><code>C_u1 = C_a tan 65° = 123 × 2,145 = 263,8 m/s</code></strong> dan <strong><code>C_1 = 123 / cos 65° = 291,0 m/s</code></strong> (jauh lebih pelan dari impuls <code>475 m/s</code>!). Latihan: mengapa kecepatan lebih pelan menguntungkan? Jawaban: rugi gesekan tumbuh sebanding kuadrat kecepatan!</p>
<h4>Batas Cakupan</h4><p>Desain <em>meanline 1D</em> pada suhu/tekanan menengah.</p>
<h4>Keterkaitan</h4><p>Pasangan pembanding langsung Bab 16.</p>
<h4>Kesalahan umum</h4><p>Memaksa <code>Δh_s = 120 kJ/kg</code> pada reaksi <code>50%</code> tanpa menaikkan <code>u</code>.</p>
</details>
<details>
<summary><h3>B. Penyelesaian Segitiga Kecepatan Simetris</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kecepatan relatif <code>W_1</code>, sudut <code>β_1</code>, serta komponen absolut keluar <code>C_u2</code> dan <code>C_2</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kecepatan relatif <code>W_1</code>, sudut <code>β_1</code>, serta komponen absolut keluar <code>C_u2</code> dan <code>C_2</code>.</p>
<h4>Poin bahasan</h4><p>Dari simetri <strong><code>β_2 = α_1 = 65°</code></strong>, kita langsung memperoleh <strong><code>W_u1 = C_u1 − u</code></strong> dan <strong><code>C_u2 = u − W_u2 = −W_u1</code></strong> sehingga seluruh geometri tertutup rapi.</p>
<h4>Definisi &amp; notasi</h4><p><code>W_u1 = C_u1 − u</code>; <code>C_u2 = −W_u1</code>; <code>ΔC_u = 2 C_u1 − u</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>W_u1</code>. 2. Cari <code>β_1 = arctan(W_u1 / C_a)</code> (otomatis sama dengan <code>α_2</code>). 3. Cek bahwa <code>C_u2</code> kecil di dekat aksial.</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh <strong><code>W_u1 = 263,8 − 205 = 58,8 m/s</code></strong> → <strong><code>β_1 = α_2 = 25,6°</code></strong>, <strong><code>W_1 = 136,3 m/s</code></strong>, dan <strong><code>C_u2 = −58,8 m/s</code></strong> (<code>C_2 = 136,3 m/s</code>). Latihan: hitung besar percepatan relatif <code>W_2 / W_1</code> di dalam rotor! Jawaban: <code>291,0 / 136,3 = 2,13×</code> (akselerasi sangat mulus, tahan <em>stall</em>).</p>
<h4>Batas Cakupan</h4><p>Menunjukkan mengapa tingkat reaksi sangat stabil secara aerodinamika.</p>
<h4>Keterkaitan</h4><p>Landasan hitungan daya Bab 17/C.</p>
<h4>Kesalahan umum</h4><p>Melupakan bahwa pada reaksi <code>50%</code>, <strong><code>W_2 = C_1</code></strong>, bukan <code>W_2 = k W_1</code>.</p>
</details>
<details>
<summary><h3>C. Kerja Euler, Daya, dan Perbandingan Langsung dengan Impuls</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kerja spesifik dan membandingkan jumlah tingkat yang dibutuhkan untuk ekspansi <code>120 kJ/kg</code> penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kerja spesifik dan membandingkan jumlah tingkat yang dibutuhkan untuk ekspansi <code>120 kJ/kg</code> penuh.</p>
<h4>Poin bahasan</h4><p>Dengan <strong><code>ΔC_u = C_u1 − C_u2 = 263,8 − (−58,8) = 322,6 m/s</code></strong>, kerja Euler adalah <strong><code>w_E = 205 × 322,6 = 66,1 kJ/kg</code></strong> (dengan asumsi sedikit rugi, <code>η_ts = 66,1 / 75 ≈ 88%</code> vs <code>78,3%</code> impuls!).</p>
<h4>Definisi &amp; notasi</h4><p><code>w_E = u (2 C_u1 − u)</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>w_E</code> per tingkat. 2. Bandingkan dua tingkat reaksi terhadap satu tingkat impuls. 3. Timbang kenaikan efisiensi terhadap tambahan satu pasang stator-rotor.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mengekspansi <code>120 kJ/kg</code>: <strong>1 tingkat impuls</strong> Bab 16 menghasilkan <strong><code>~94 kJ/kg</code></strong> (<code>η_ts = 78,3%</code>), sedangkan <strong>2 tingkat reaksi <code>50%</code></strong> menghasilkan <strong><code>~108 kJ/kg</code></strong> (<code>η_ts ≈ 90%</code> <em>total-to-total</em>, <code>~87%</code> <em>total-to-static</em>!). Latihan: jika daya <code>100 MW</code> beroperasi <code>8000 jam/tahun</code>, seberapa besar tambahan <code>8%</code> efisiensi itu? Jawaban: menghemat sekitar <strong><code>8 MW</code></strong> energi bahan bakar/uap secara kontinu!</p>
<h4>Batas Cakupan</h4><p>Perbandingan ilustratif pada kecepatan keliling sama <code>u = 205 m/s</code>.</p>
<h4>Keterkaitan</h4><p>Menutup perbandingan kuantitatif Bab 9 dan Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan reaksi selalu lebih pendek porosnya daripada impuls.</p>
</details>
<details>
<summary><h3>D. Estimasi Gaya Aksial pada Cakram Reaksi <code>50%</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung besar gaya dorong aksial akibat setengah penurunan entalpi terjadi di dalam rotor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung besar gaya dorong aksial akibat setengah penurunan entalpi terjadi di dalam rotor.</p>
<h4>Poin bahasan</h4><p>Setengah dari penurunan tekanan tingkat (<code>ΔP_rotor ≈ 0,5 ΔP_stage</code>) bekerja pada seluruh luas anulus dan cakram rotor, menuntut perancangan <em>thrust bearing</em> atau <em>balance piston</em>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_aksial ≈ ΔP_rotor · A_disk</code> (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>ΔP_rotor</code> dari ekspansi <code>30 kJ/kg</code> pada densitas rata-rata <code>ρ</code>. 2. Kalikan dengan luas proyeksi cakram <code>A_disk</code>. 3. Tentukan ukuran <em>balance piston</em> bila perlu.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>ρ = 1,8 kg/m³</code> dan <code>Δh_rotor = 30 kJ/kg</code>, diperoleh <code>ΔP_rotor ≈ 54 kPa</code>. Pada cakram <code>D = 1,30 m</code> (<code>A_disk = 1,33 m²</code>): <strong><code>F_aksial ≈ 71,8 kN</code></strong> (<code>≈ 7,3 ton</code>!). Latihan: mengapa nilainya berlipat ganda pada <code>20</code> tingkat reaksi? Jawaban: karena <code>Σ ΔP_rotor</code> mencapai beberapa <em>megapascal</em>!</p>
<h4>Batas Cakupan</h4><p>Belum termasuk gaya dorong momentum minor <code>ṁ ΔC_a</code>.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 5/A ke desain nyata Bab 17.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan gaya aksial saat mengganti desain impuls ke reaksi.</p>
</details>
<details>
<summary><h3>E. Verifikasi <em>Tip Clearance</em> dan Toleransi Celah Ujung</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan batas toleransi celah radial <code>c</code> agar efisiensi reaksi tidak jatuh kembali menyamai impuls.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas toleransi celah radial <code>c</code> agar efisiensi reaksi tidak jatuh kembali menyamai impuls.</p>
<h4>Poin bahasan</h4><p>Jika celah ujung sudu dibiarkan terlalu longgar, keuntungan efisiensi <code>4–6%</code> milik turbin reaksi akan langsung habis dimakan kebocoran <em>tip</em>!</p>
<h4>Definisi &amp; notasi</h4><p><code>Δη_tip ≈ 1,8 (c / h)</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung tinggi sudu <code>h</code> dari kontinuitas. 2. Tetapkan batas rugi <em>tip</em> maksimum (misal <code>≤ 1,5%</code>). 3. Selesaikan nilai celah maksimum <code>c_max</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>h = 60 mm</code> dan target <code>Δη_tip ≤ 1,5%</code>: <strong><code>c_max = (0,015 / 1,8) × 60 = 0,50 mm</code></strong>. Latihan: apa alternatif mekanis bila celah <code>0,5 mm</code> terlalu sulit dijaga pada mesin panas? Jawaban: menambahkan <em>tip shroud</em> dengan gigi segel labirin.</p>
<h4>Batas Cakupan</h4><p>Termasuk ekspansi termal diferensial rotor vs <em>casing</em> saat <em>start-up</em>.</p>
<h4>Keterkaitan</h4><p>Menjaga keunggulan desain reaksi tetap terwujud di lapangan.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi desain <code>90%</code> otomatis tercapai pada celah <em>tip</em> <code>2 mm</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Peta Jalan Lanjutan, dan Audit Akhir Rancangan Turbin</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka pemeriksaan kualitas rancangan turbin dan mengarahkan pembaca ke buku aplikasi spesifik.</p>
<details>
<summary><h3>A. Integrasi Siklus Termal dan Turbomachineri</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghubungkan efisiensi turbin yang dihitung pada buku ini kembali ke efisiensi pembangkit (Rankine dan Brayton).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan efisiensi turbin yang dihitung pada buku ini kembali ke efisiensi pembangkit (Rankine dan Brayton).</p>
<h4>Poin bahasan</h4><p>Turbin bukanlah pulau terpisah: setiap <strong><code>+1%</code></strong> efisiensi turbin uap menaikkan efisiensi siklus Rankine <code>~0,3–0,4%</code>, sedangkan pada siklus gas Brayton (<code>BWR</code> tinggi) dampaknya jauh lebih besar.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δη_siklus = S_T · Δη_turbin</code> (faktor sensitivitas siklus) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi siklus induk (Rankine, Brayton, atau PLTA). 2. Cek nilai <code>BWR</code>. 3. Evaluasi nilai ekonomi investasi aerodinamika sudu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pembangkit gas <code>100 MW</code> dengan <code>BWR = 0,50</code>, kenaikan <strong><code>+1%</code> efisiensi turbin</strong> menaikkan daya bersih hampir <strong><code>+2 MW</code></strong> (<code>+2%</code> relatif!). Latihan: mengapa pemeliharaan <em>blade fouling</em> pada turbin gas diprioritaskan tinggi? Jawaban: karena <code>BWR</code> tinggi melipatgandakan dampak kerugian turbin ke daya bersih.</p>
<h4>Batas Cakupan</h4><p>Rinci siklus Rankine/Brayton lengkap dibahas di Buku 74–75.</p>
<h4>Keterkaitan</h4><p>Menautkan kembali Buku 73 ke Termodinamika (Buku 63–64).</p>
<h4>Kesalahan umum</h4><p>Mengoptimalkan turbin secara terpisah tanpa memantau dampaknya pada pompa/kompresor/kondensor.</p>
</details>
<details>
<summary><h3>B. Daftar Periksa Audit Desain <em>Meanline</em> 1D</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyediakan 6 uji konsistensi sebelum rancangan segitiga kecepatan dibawa ke simulasi CFD atau pembuatan purwarupa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan 6 uji konsistensi sebelum rancangan segitiga kecepatan dibawa ke simulasi CFD atau pembuatan purwarupa.</p>
<h4>Poin bahasan</h4><p>Audit <em>meanline</em> memastikan tidak ada pelanggaran fisika dasar: <strong>neraca massa</strong>, <strong>Euler vs entalpi</strong>, <strong>bilangan Mach</strong>, <strong>derajat reaksi</strong>, <strong>tinggi sudu <code>h/D</code></strong>, dan <strong>batas <code>u_tip</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Uji silang wajib: <code>w_E = u ΔC_u ≈ Δh_0</code> (selisih <code>&lt; 1%</code>) (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi kesamaan <code>C_a</code> masuk/keluar atau kontinuitas <code>ρ A C_a</code>. 2. Uji silang <code>w_E</code> vs <code>Δh_0</code>. 3. Periksa <code>M_rel</code>, <code>R_hub</code>, dan <code>c/h</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam audit sebuah laporan desain, terbaca <code>w_E = 95 kJ/kg</code> sementara penurunan entalpi stagnasi total <code>Δh_0 = 80 kJ/kg</code>: rancangan <strong>gagal hukum kekekalan energi</strong> (<code>95 &gt; 80</code>!). Latihan: sebutkan dua penyebab galat paling mungkin! Jawaban: salah tanda minus <code>C_u2</code> atau salah konversi <code>sin/cos</code> sudut <code>α_1</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh perhitungan turbin 1D.</p>
<h4>Keterkaitan</h4><p>Jembatan verifikasi sebelum melangkah ke CFD.</p>
<h4>Kesalahan umum</h4><p>Langsung menjalankan simulasi CFD berjam-jam sebelum <em>meanline 1D</em> lolos uji silang.</p>
</details>
<details>
<summary><h3>C. Peta Jalan ke Turbin Uap, Turbin Gas, dan Turbin Air</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengarahkan pembaca menuju buku lanjutan di cabang Konversi Energi dan Termofluida sesuai minat aplikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pembaca menuju buku lanjutan di cabang Konversi Energi dan Termofluida sesuai minat aplikasi.</p>
<h4>Poin bahasan</h4><p>Buku 73 adalah <strong>fondasi bersama</strong> seluruh mesin turbin berputar. Untuk pendalaman fluida kerja spesifik, pembaca melanjutkan ke <strong>Turbin Uap (Buku 74)</strong>, <strong>Turbin Gas (Buku 75)</strong>, dan <strong>Turbin Air (Buku 76)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Struktur seri: Fondasi (<code>73</code>) → Uap (<code>74</code>), Gas (<code>75</code>), Air (<code>76</code>) (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih jalur sesuai sektor industri (PLTU, PLTG/aviasi, atau PLTA). 2. Bawa penguasaan segitiga kecepatan dan <code>N_s</code>. 3. Pelajari fenomena khas tiap fluida (kualitas uap, pendinginan sudu, kavitasi).</p>
<h4>Contoh &amp; latihan</h4><p>Lulusan Buku 73 dapat langsung menghitung <em>stage loading</em> <strong>turbin uap</strong>, <strong>kompresor/turbin pesawat</strong>, maupun memilih <strong>Pelton vs Francis vs Kaplan</strong> pada PLTA tanpa mengulang teori Euler. Latihan: fenomena khas apa yang paling kritis di masing-masing buku? Jawaban: Buku 74 (<em>moisture loss</em>), Buku 75 (<em>film cooling</em>), Buku 76 (kavitasi).</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang detail spesifik yang sudah dialokasikan ke Buku 74–76.</p>
<h4>Keterkaitan</h4><p>Peta navigasi resmi kurikulum Bidang 02.</p>
<h4>Kesalahan umum</h4><p>Mencoba menguasai satu jenis turbin tanpa memahami prinsip universal Euler dan reaksi.</p>
</details>
<details>
<summary><h3>D. Tren Modern: Turbin <code>sCO_2</code>, Mikro-Turbin, dan <em>Additive Manufacturing</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali arah inovasi terkini di bidang turbomachineri untuk dekarbonisasi dan efisiensi tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali arah inovasi terkini di bidang turbomachineri untuk dekarbonisasi dan efisiensi tinggi.</p>
<h4>Poin bahasan</h4><p>Turbin modern mengeksplorasi fluida kerja <strong><code>CO_2</code> superkritis (<code>sCO_2</code>)</strong> yang berukuran sepersepuluh turbin uap, <strong>mikro-turbin ORC</strong> untuk panas buang, serta cetak 3D logam (<em>SLM</em>) untuk kanal pendingin internal rumit.</p>
<h4>Definisi &amp; notasi</h4><p>Densitas <code>sCO_2</code>: <code>~200–600 kg/m³</code> → ukuran rotor ultra-kompak (Logan &amp; Roy, 2003).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi sifat fluida kerja baru (<code>ρ</code>, <code>a</code>, <code>k</code>). 2. Hitung <code>N_s</code> untuk melihat apakah turbin radial atau aksial lebih efisien. 3. Manfaatkan <em>additive manufacturing</em> untuk geometri <em>lean</em> dan pendinginan internal.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah turbin <strong><code>sCO_2</code> <code>10 MW</code></strong> hanya berdiameter rotor <strong><code>~0,25 m</code></strong> (muat di atas meja!) karena kerapatan fluida sangat tinggi, namun berputar di <strong><code>25.000–40.000 rpm</code></strong>. Latihan: tantangan baru apa yang muncul dari rotor sekecil ini? Jawaban: rugi <em>windage</em> sangat tinggi dan kebutuhan segel gas kering (<em>dry gas seal</em>).</p>
<h4>Batas Cakupan</h4><p>Pengenalan wawasan industri modern.</p>
<h4>Keterkaitan</h4><p>Menutup diskusi teknologi mutakhir turbin.</p>
<h4>Kesalahan umum</h4><p>Mengira hukum Euler dan segitiga kecepatan menjadi usang pada turbin cetak 3D.</p>
</details>
<details>
<summary><h3>E. Rekapitulasi Kompetensi dan Evaluasi Akhir Buku</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menguji penguasaan terpadu seluruh konsep mulai dari <code>R</code>, Euler, <code>N_s</code>, hingga optimasi Smith dan <em>off-design</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji penguasaan terpadu seluruh konsep mulai dari <code>R</code>, Euler, <code>N_s</code>, hingga optimasi Smith dan <em>off-design</em>.</p>
<h4>Poin bahasan</h4><p>Tiga keterampilan inti lulusan buku ini adalah mampu <strong>menggambar dan menghitung segitiga kecepatan tanpa salah tanda</strong>, <strong>memilih impuls vs reaksi berbasis <code>(R, N_s, ψ)</code></strong>, dan <strong>mengidentifikasi sumber rugi dominan</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Tiga pilar: <code>w_E = u_1 C_u1 − u_2 C_u2</code>, <code>R = Δh_rotor / Δh_stage</code>, <code>N_s = N √P / H^(5/4)</code> (Dixon &amp; Hall, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kerjakan satu soal impuls dan satu soal reaksi dari nol. 2. Bandingkan efisiensi <code>η_tt</code> dan <code>η_ts</code>. 3. Verifikasi seluruh satuan dalam SI dasar (<code>m, s, kg, J, K, Pa</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Jika sebuah proyek meminta rekomendasi turbin pada <code>H = 15 m, Q = 80 m³/s, N = 150 rpm</code> (<code>P ≈ 10 MW</code>), mahasiswa harus langsung menghitung <strong><code>N_s = 150 × 100 / 29,5 = 508</code></strong> → merekomendasikan <strong>Kaplan</strong>! Latihan: berapa <code>N_s</code> bila <code>H</code> dinaikkan ke <code>400 m</code> pada <code>P = 10 MW, N = 500 rpm</code>? Jawaban: <code>500 × 100 / 1789 = 27,9</code> (<strong>Pelton</strong>).</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh materi Buku 73.</p>
<h4>Keterkaitan</h4><p>Menyimpulkan keterpaduan 18 bab.</p>
<h4>Kesalahan umum</h4><p>Menghafal nama-nama turbin tanpa mengaitkannya dengan angka <code>R</code> dan <code>N_s</code>.</p>
</details>
</details>
