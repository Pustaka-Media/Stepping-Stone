<h1>Metode Transit: Gerhana Mikro di Depan Bintang</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Geometri transit: kedalaman = (Rp/R)²; durasi dan fase; SNR dan noise; deteksi berulang untuk konfirmasi; target transit probability; bias terhadap planet besar di sekitar bintang kecil; contoh HD 209458 b, TRAPPIST-1; TESS dan Kepler legacy. TIDAK membahas fotometri secara mendetail (milik Buku 11 (Astrofisika, Kosmologi, dan Relativitas)), tidak membahas radial velocity (milik Buku 19 (Astrofisika, Kosmologi, dan Relativitas))</p>

<details>
<summary><h2>Bab 1: Peta dan Kedudukan Metode Transit dalam Rumpun Eksoplanet</h2></summary>
<p><strong>Catatan:</strong> Bab pengantar ini menempatkan teknik kurva transit di antara Buku 17 (peta umum), Buku 11 (fotometri detail), dan Buku 19 (kecepatan radial), sekaligus mengenalkan anatomi peristiwa transit.</p>
<details>
<summary><h3>A. Transisi dari Peta Deteksi (Buku 17) ke Teknik Transit (Buku 18)</h3></summary>
<p><strong>Brief:</strong> Menghubungkan prinsip dasar transit di Buku 17 dengan pemodelan geometri dan kurva presisi di Buku 18.</p>
<h4>Tujuan</h4>
<p>Mampu membedakan cakupan konseptual Buku 17 dari analisis kuantitatif kurva transit pada Buku 18.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku 17 berhenti pada kedalaman (R_p/R_*)^2 dan peluang R_*/a</li>
<li>Buku 18 membedah empat titik kontak, parameter b b, dan limb darkening</li>
<li>Pengukuran massa jenis bintang langsung dari bentuk kurva cahaya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva cahaya transit f(t) = F(t)/F_* (F_* &gt; 0) adalah deret waktu fluks ternormalisasi saat planet melintas di depan piringan bintang.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung rasio jejari dasar k = R_p / R_* = sqrt(delta), dengan R_* &gt; 0 dan delta &ge; 0.</li>
<li>Periksa kelengkapan parameter: dari kurva transit terpecah kita mengekstrak P, delta, T_tot, dan T_full.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet menimbulkan penurunan fluks delta = 0,0064 pada bintang berjejari R_* = 0,80 R_Sun. Maka k = sqrt(0,0064) = 0,080, dan R_p = 0,080 &times; 0,80 &times; 109,1 R_Earth = 6,98 R_Earth. Pada Buku 18 kita akan melangkah lebih jauh memakai lebar bahu kurva untuk menetapkan kemiringan orbitnya.</p>
<ul>
<li>Latihan meniru: Hitung k dan R_p (dalam R_Earth) jika delta = 0,0025 pada bintang berjejari R_* = 1,00 R_Sun (1 R_Sun = 109,1 R_Earth).</li>
<li>Latihan mengubah: Informasi tambahan apa yang diperoleh jika kita mengukur durasi ingress selain kedalaman transit?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas posisi Buku 18 dalam rumpun.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pijakan awal sebelum mendefinisikan batas tegas dan anatomi empat kontak pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations dalam Seager, ed., Exoplanets, hlm. 55-56; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>B. Garis Demarkasi: Batas ke Fotometri Detail (Buku 11) dan RV (Buku 19)</h3></summary>
<p><strong>Brief:</strong> Menegaskan pemisahan tanggung jawab antara analisis sinyal transit (Buku 18), akuisisi fotometri (Buku 11), dan spektroskopi Doppler (Buku 19).</p>
<h4>Tujuan</h4>
<p>Mampu memetakan persoalan akuisisi citra, kurva transit, dan pengukuran massa Doppler ke buku masing-masing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku 11 menangani reduksi CCD, flat-field, apertur, dan transformasi magnitudo</li>
<li>Buku 18 menerima kurva fluks relatif F(t)/F_* untuk pemodelan gerhana mikro</li>
<li>Buku 19 menangani pergeseran Doppler dan penentuan massa M_p sin(i)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fluks relatif ternormalisasi f(t) = F(t)/F_out (F_out &gt; 0) adalah antarmuka input dari Buku 11 ke Buku 18, di mana F_out adalah fluks acuan di luar transit.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Konversi penurunan magnitudo Delta_m kecil ke kedalaman fluks relatif: delta = 1 - 10^(-0,4 &times; Delta_m).</li>
<li>Untuk Delta_m &lt;&lt; 1, gunakan pendekatan linear delta &approx; 0,921 &times; Delta_m.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Data fotometri melaporkan peredupan bintang sebesar Delta_m = 0,012 mag saat transit. Menggunakan rumus eksak, 10^(-0,4 &times; 0,012) = 10^(-0,0048) = 0,98901, hingga delta = 1 - 0,98901 = 0,01099 (1,10%). Pendekatan linear memberi 0,921 &times; 0,012 = 0,01105, selisih hanya 0,5%.</p>
<ul>
<li>Latihan meniru: Konversikan peredupan Delta_m = 0,020 mag menjadi kedalaman fluks relatif delta.</li>
<li>Latihan mengubah: Mengapa pemodel kurva transit memilih bekerja dengan fluks ternormalisasi daripada skala magnitudo logaritmik?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Hanya menjembatani format data antara Buku 11, 18, dan 19 tanpa mengulang isi kedua buku tetangga.</p>
<h4>Keterkaitan</h4>
<p>Konversi fluks ternormalisasi ini dipakai langsung pada seluruh persamaan kurva di Bab 3 hingga Bab 16.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-58; Lissauer &amp; de Pater (2019), Fundamental Planetary Science (2e), Bab 14.</p>
</details>
<details>
<summary><h3>C. Anatomi Peristiwa Gerhana Mikro: Transit Primer dan Okultasi Sekunder</h3></summary>
<p><strong>Brief:</strong> Membedakan dua fase gerhana dalam satu orbit: transit primer (planet di depan bintang) dan okultasi sekunder (planet di belakang bintang).</p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi fase transit primer, okultasi sekunder, dan variasi fase pada satu siklus orbit lengkap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transit primer (fase 0): planet menghalangi sebagian cahaya bintang</li>
<li>Okultasi sekunder (fase ~0,5 untuk e = 0): bintang menghalangi cahaya pantul/emisi planet</li>
<li>Kurva fase kontinu di antara dua gerhana akibat perubahan iluminasi sisi siang planet</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fase orbital phi = ((t - t_0) mod P) / P (0 &le; phi &lt; 1, P &gt; 0) menyatakan posisi planet dalam siklus orbit atas waktu tengah transit acuan t_0.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung fase orbital dari waktu pengamatan: phi = ((t - t_0) / P) - floor((t - t_0) / P), dengan P &gt; 0.</li>
<li>Pada orbit lingkaran (e = 0), okultasi sekunder terjadi tepat pada phi = 0,50.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet punya periode P = 3,50 hari dengan tengah transit acuan t_0 = 100,00 hari. Jika pengamatan dilakukan pada t = 108,75 hari, maka (t - t_0)/P = 8,75 / 3,50 = 2,50. Bagian pecahannya phi = 0,50, yang berarti pada t = 108,75 hari planet sedang berada di tengah okultasi sekunder di belakang bintang.</p>
<ul>
<li>Latihan meniru: Tentukan fase orbital phi pada t = 111,20 hari untuk sistem dengan P = 4,00 hari dan t_0 = 100,00 hari.</li>
<li>Latihan mengubah: Mengapa okultasi sekunder dapat bergeser menjauh dari phi = 0,50 jika orbit planet lonjong (e &gt; 0)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas definisi fase dan anatomi dua gerhana secara umum.</p>
<h4>Keterkaitan</h4>
<p>Pemahaman fase ini menjadi dasar analisis titik kontak pada subbab berikutnya dan koordinat 3D pada Bab 2.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 56-62; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>D. Empat Titik Kontak (I, II, III, IV) dan Bentuk Trapesium Kurva</h3></summary>
<p><strong>Brief:</strong> Mengenalkan empat momen geometri kunci (t_I hingga t_IV) yang membagi kurva transit menjadi fase ingress, dasar datar, dan egress.</p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan empat titik kontak transit dan menghitung durasi total, penuh, serta ingress/egress dari waktu kontak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kontak I (t_I) dan IV (t_IV): batas luar piringan planet menyinggung tepi bintang</li>
<li>Kontak II (t_II) dan III (t_III): seluruh piringan planet baru masuk atau mulai keluar</li>
<li>Aproksimasi trapesium: durasi penuh T_full = t_III - t_II dan durasi total T_tot = t_IV - t_I</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kontak I–IV mendefinisikan jarak pusat-ke-pusat proyeksi r_sky = R_* + R_p (kontak luar I dan IV) serta r_sky = R_* - R_p (kontak dalam II dan III, bila R_p &lt; R_*).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung durasi total: T_tot = t_IV - t_I, dan durasi dasar penuh: T_full = t_III - t_II.</li>
<li>Untuk transit simetris (e = 0), durasi ingress sama dengan egress: tau = (T_tot - T_full) / 2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Suatu kurva transit mencatat t_I = 1,00 jam, t_II = 1,25 jam, t_III = 3,75 jam, dan t_IV = 4,00 jam. Maka T_tot = 4,00 - 1,00 = 3,00 jam, T_full = 3,75 - 1,25 = 2,50 jam, dan durasi ingress tau = (3,00 - 2,50) / 2 = 0,25 jam (15 menit). Rasio tau / T_tot = 0,25 / 3,00 = 0,0833.</p>
<ul>
<li>Latihan meniru: Hitung T_tot, T_full, dan tau jika t_I = 2,10 jam, t_II = 2,40 jam, t_III = 5,20 jam, dan t_IV = 5,50 jam.</li>
<li>Latihan mengubah: Apa yang terjadi pada kontak II dan III bila planet mengalami transit menyenggol (grazing transit) hingga hanya sebagian piringannya masuk?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas definisi titik kontak pada aproksimasi trapesium.</p>
<h4>Keterkaitan</h4>
<p>Keempat titik kontak inilah yang menjadi input utama metode inversi parameter Seager &amp.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 60-61; Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1038.</p>
</details>
<details>
<summary><h3>E. Alur Kerja Lengkap Pemodelan dan Validasi Sinyal Transit</h3></summary>
<p><strong>Brief:</strong> Menyajikan peta alur kerja dari kurva ternormalisasi hingga penetapan parameter fisis planet dan eliminasi positif palsu.</p>
<h4>Tujuan</h4>
<p>Mampu merancang urutan kerja analisis transit mulai dari pencarian periode hingga penentuan parameter fisis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap 1: Pencarian sinyal periodik (BLS) dan pelipatan fase (phase folding)</li>
<li>Tahap 2: Pencocokan model geometri + limb darkening untuk mengekstrak k, b, a/R_*, dan P</li>
<li>Tahap 3: Penurunan rho_* dan eliminasi positif palsu (sentroid, okultasi sekunder)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pelipatan fase (phase folding) menggabungkan banyak siklus transit ke satu grafik fluks atas fase phi agar sinyal planet kecil menonjol atas derau acak.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Susun alur berurutan: Normalisasi F(t) &rarr; Periodogram BLS (P, t_0) &rarr; Model Mandel-Agol (k, b, a/R_*) &rarr; Uji Positif Palsu.</li>
<li>Verifikasi konsistensi: nilai rho_* hasil kurva transit harus sejalan dengan kelas spektrum bintang induknya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah kandidat punya kedalaman tunggal delta = 0,0004 (400 ppm) dengan derau per titik 800 ppm hingga tak tampak pada satu transit. Setelah pelipatan fase 25 siklus transit (masing-masing berdurasi 16 titik data, total N_in = 400 titik), derau rata-rata turun sebesar sqrt(400) = 20 kali menjadi 800 / 20 = 40 ppm, memberi SNR = 400 / 40 = 10,0.</p>
<ul>
<li>Latihan meniru: Hitung SNR gabungan jika delta = 300 ppm, derau per titik 900 ppm, dan pelipatan fase mengumpulkan N_in = 225 titik di dalam transit.</li>
<li>Latihan mengubah: Mengapa tahap uji positif palsu wajib dilakukan sebelum menyimpulkan bahwa kurva transit ber-SNR 10 adalah eksoplanet?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Memberikan peta jalan prosedural seluruh Buku 18; setiap tahap dibedah mendalam pada bab-bab selanjutnya.</p>
<h4>Keterkaitan</h4>
<p>Alur ini menjadi kerangka acuan bagi Bab 2–6 (pemodelan), Bab 8–10 (SNR &amp.</p>
<p><strong>Sumber:</strong> Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-75.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Geometri Orbit 3D dan Koordinat Langit untuk Transit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan kerangka koordinat tiga dimensi orbit Keplerian atas pengamat untuk menetapkan posisi planet di bidang langit serta parameter b b.</p>
<details>
<summary><h3>A. Persamaan Orbit Keplerian dalam Koordinat Pengamat (X, Y, Z)</h3></summary>
<p><strong>Brief:</strong> Menghubungkan elemen orbit (a, e, i, omega, f) dengan posisi planet pada bidang langit (X, Y) dan garis pandang (+Z).</p>
<h4>Tujuan</h4>
<p>Mampu menghitung jarak bintang-planet sesaat r dan koordinat proyeksi bidang langit (X, Y, Z) dari elemen orbit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kerangka acuan: sumbu +Z mengarah ke pengamat, bidang X-Y adalah bidang langit</li>
<li>Jarak sesaat bintang-planet: r = a(1 - e^2) / (1 + e cos f)</li>
<li>Proyeksi koordinat: X = -r cos(omega + f), Y = -r sin(omega + f) cos(i), Z = r sin(omega + f) sin(i)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Elemen orbit meliputi sumbu semi-mayor a &gt; 0, eksentrisitas 0 &le; e &lt; 1, inklinasi i (0 &le; i &le; 180 deg; tepi-on i = 90 deg), argumen periastron omega, dan anomali sejati f.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung jarak radial sesaat: r = a &times; (1 - e^2) / (1 + e &times; cos(f)), dengan 0 &le; e &lt; 1 dan 1 + e cos(f) &gt; 0.</li>
<li>Hitung koordinat bidang langit X = -r cos(omega + f) dan Y = -r sin(omega + f) cos(i).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet mengorbit pada a = 0,050 AU, e = 0,20, i = 88 deg (cos 88 deg = 0,0349), omega = 90 deg. Saat f = 0 deg (periastron), omega + f = 90 deg. 1) r = 0,050 &times; (1 - 0,04) / (1 + 0,20) = 0,048 / 1,20 = 0,040 AU.</p>
<ul>
<li>Latihan meniru: Hitung r dan Y saat omega + f = 90 deg jika a = 0,10 AU, e = 0,30, f = 0 deg, dan i = 87 deg (cos 87 deg = 0,0523).</li>
<li>Latihan mengubah: Mengapa tanda Z &gt; 0 membedakan peristiwa transit dari peristiwa okultasi sekunder (Z &lt; 0)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Hanya membahas proyeksi geometri orbit Keplerian dua-benda untuk analisis transit.</p>
<h4>Keterkaitan</h4>
<p>Persamaan (X, Y, Z) ini digunakan langsung untuk menurunkan jarak proyeksi r_sky pada Subbab 2B.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations, Pers. (1)-(4), hlm. 57; Lissauer &amp; de Pater (2019), Fundamental Planetary Science (2e), Bab 2.</p>
</details>
<details>
<summary><h3>B. Jarak Proyeksi di Bidang Langit r_sky dan Syarat Terjadinya Gerhana</h3></summary>
<p><strong>Brief:</strong> Menurunkan rumus jarak pusat-ke-pusat proyeksi r_sky(f) untuk menguji kapan piringan planet dan bintang saling bertumpuk.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung r_sky pada sembarang anomali sejati f dan menetapkan syarat terjadinya transit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi jarak proyeksi r_sky = sqrt(X^2 + Y^2)</li>
<li>Bentuk eksplisit r_sky = r &times; sqrt(1 - sin^2(omega + f) sin^2(i))</li>
<li>Syarat gerhana: minimum lokal r_sky &le; R_* + R_p</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak proyeksi r_sky &ge; 0 adalah pemisahan tampak pusat planet dan pusat bintang di bidang langit. Transit terjadi bila r_sky &le; R_* + R_p saat Z &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung jarak proyeksi: r_sky = r &times; sqrt(1 - sin^2(omega + f) &times; sin^2(i)).</li>
<li>Uji kondisi gerhana: bandingkan r_sky atas jumlah jejari R_* + R_p dalam panjang sama.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bintang R_* = 0,00465 AU dan planet R_p = 0,00047 AU (R_* + R_p = 0,00512 AU), sebuah planet berorbit lingkaran (r = a = 0,050 AU) dengan i = 86 deg (sin 86 deg = 0,99756) melintas tepat di depan bintang saat omega + f = 90 deg. Maka r_sky = 0,050 &times; sqrt(1 - 1 &times; 0,99756^2) = 0,050 &times; cos(86 deg) = 0,050 &times; 0,06976 = 0,00349 AU. Karena 0,00349 &le; 0,00512 AU, transit terjadi.</p>
<ul>
<li>Latihan meniru: Hitung r_sky pada omega + f = 90 deg untuk orbit lingkaran a = 0,080 AU dan i = 85 deg (cos 85 deg = 0,08716), lalu uji apakah terjadi transit di depan bintang R_* = 0,00465 AU (abaikan R_p).</li>
<li>Latihan mengubah: Jika i = 90 deg tepat, berapakah nilai minimum r_sky dan di mana lintasan planet memotong piringan bintang?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas kondisi geometri proyeksi sesaat; penurunan durasi dari r_sky(t) dibahas di Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Minimum r_sky pada posisi konjungsi menjadi definisi tepat parameter b b pada Subbab 2D dan 2E.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations, Pers. (5), hlm. 57-58; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>C. Anomali Sejati Saat Konjungsi Transit (f_tra) dan Okultasi (f_occ)</h3></summary>
<p><strong>Brief:</strong> Menentukan posisi sudut orbit saat planet melintas tepat di depan (konjungsi inferior) dan di belakang bintang (konjungsi superior).</p>
<h4>Tujuan</h4>
<p>Mampu menghitung f_tra dan f_occ dari argumen periastron omega dan menetapkan jarak r saat transit maupun okultasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konjungsi inferior (transit): sin(omega + f_tra) = +1 hingga f_tra = pi/2 - omega</li>
<li>Konjungsi superior (okultasi): sin(omega + f_occ) = -1 hingga f_occ = -pi/2 - omega</li>
<li>Jarak bintang-planet saat transit r_tra = a(1 - e^2)/(1 + e sin omega) berbeda dari r_occ</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aproksimasi konjungsi f_tra = 90 deg - omega dan f_occ = -90 deg - omega berlaku akurat selama orbit tidak sangat eksentrik dengan inklinasi jauh dari 90 deg.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung f_tra = 90 deg - omega dan jarak saat transit r_tra = a &times; (1 - e^2) / (1 + e &times; sin(omega)), dengan 1 + e sin(omega) &gt; 0.</li>
<li>Hitung jarak saat okultasi: r_occ = a &times; (1 - e^2) / (1 - e &times; sin(omega)), dengan 1 - e sin(omega) &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet punya a = 0,20 AU, e = 0,50, dan omega = 30 deg (sin 30 deg = 0,50). Maka f_tra = 90 - 30 = 60 deg. Jarak saat transit adalah r_tra = 0,20 &times; (1 - 0,25) / (1 + 0,50 &times; 0,50) = 0,15 / 1,25 = 0,120 AU. Sementara saat okultasi (f_occ = -120 deg), jaraknya r_occ = 0,15 / (1 - 0,25) = 0,200 AU.</p>
<ul>
<li>Latihan meniru: Hitung f_tra, r_tra, dan r_occ untuk orbit dengan a = 0,10 AU, e = 0,40, dan omega = 90 deg.</li>
<li>Latihan mengubah: Mengapa sistem dengan omega = 90 deg (periastron menghadap pengamat) punya peluang transit jauh lebih besar dibanding omega = 270 deg?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Menggunakan aproksimasi konjungsi standar Winn (2011) tanpa menyelesaikan persamaan transendental minimum r_sky eksak.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan r_tra dan r_occ ini langsung mengendalikan perbedaan parameter b b_tra dan b_occ pada Subbab 2E.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations, Pers. (6)-(8), hlm. 58; Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1038.</p>
</details>
<details>
<summary><h3>D. Parameter Dampak b pada Orbit Lingkaran</h3></summary>
<p><strong>Brief:</strong> Mendefinisikan parameter b b sebagai jarak proyeksi ternormalisasi atas jejari bintang dan memakainya mengklasifikasikan geometri lintasan.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung parameter b b dan inklinasi orbit i pada orbit lingkaran serta membedakan transit sentral, non-sentral, dan menyenggol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi parameter b lingkaran: b = (a / R_*) cos(i)</li>
<li>Batas geometri: b = 0 (sentral), 0 &lt; b &lt; 1 - k (penuh), 1 - k &le; b &le; 1 + k (grazing)</li>
<li>Tidak ada transit jika b &gt; 1 + k</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter dampak b &ge; 0 (tak bersatuan) mengukur jarak minimum pusat piringan planet ke pusat bintang dalam jejari bintang R_* &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung parameter b lingkaran: b = (a / R_*) &times; cos(i), dengan R_* &gt; 0 dan 0 &le; i &le; 90 deg.</li>
<li>Balikkan rumus untuk mencari inklinasi: i = arccos(b &times; R_* / a), dengan a &gt; b &times; R_*.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Jupiter panas (k = 0,10) mengorbit lingkaran dengan rasio a / R_* = 9,0 dan inklinasi i = 86,5 deg (cos 86,5 deg = 0,06105). Maka b = 9,0 &times; 0,06105 = 0,549. Karena 0,549 &lt; 1 - 0,10 = 0,90, planet ini mengalami transit penuh pada lintasan agak ke tepi piringan bintang.</p>
<ul>
<li>Latihan meniru: Hitung b jika a / R_* = 15,0 dan i = 88,0 deg (cos 88 deg = 0,03490), lalu tentukan apakah transitnya penuh atau grazing untuk k = 0,05.</li>
<li>Latihan mengubah: Jika suatu bintang berjarak relatif lebih jauh (a / R_* = 215 seperti Bumi-Matahari), berapakah rentang sudut inklinasi i agar b &le; 1?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas parameter b pada orbit lingkaran (e = 0); perluasan ke orbit elips dibahas pada Subbab 2E.</p>
<h4>Keterkaitan</h4>
<p>Parameter b menetapkan rasio panjang tali busur lintasan yang langsung menetapkan durasi T_tot dan T_full di Bab 4.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 58-61; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>E. Parameter Dampak Orbit Elips (b_tra dan b_occ) dan Asimetri Gerhana</h3></summary>
<p><strong>Brief:</strong> Memperluas konsep parameter b ke orbit eksentrik dan menunjukkan mengapa sebuah planet bisa bertransit tanpa mengalami okultasi sekunder, atau sebaliknya.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung b_tra dan b_occ untuk orbit elips serta menguji kemungkinan terjadinya transit tanpa okultasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus b_tra = (a cos i / R_*) &times; (1 - e^2) / (1 + e sin omega)</li>
<li>Rumus b_occ = (a cos i / R_*) &times; (1 - e^2) / (1 - e sin omega)</li>
<li>Asimetri: sistem bisa mengalami transit (b_tra &le; 1 + k) namun gagal okultasi (b_occ &gt; 1 + k)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk orbit eksentrik (0 &le; e &lt; 1), jarak sesaat saat transit r_tra berbeda dari saat okultasi r_occ hingga parameter b keduanya b_tra dan b_occ tidak sama kecuali e = 0 atau sin(omega) = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung b_tra = (a / R_*) &times; cos(i) &times; (1 - e^2) / (1 + e &times; sin(omega)), dengan R_* &gt; 0 dan 1 + e sin(omega) &gt; 0.</li>
<li>Hitung b_occ = (a / R_*) &times; cos(i) &times; (1 - e^2) / (1 - e &times; sin(omega)), dengan 1 - e sin(omega) &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet eksentrik punya a/R_* = 20, i = 86,5 deg (cos i = 0,06105), e = 0,60, dan omega = 90 deg (sin omega = 1). 1) faktor (a/R_*) cos i = 20 &times; 0,06105 = 1,221. 2) b_tra = 1,221 &times; (1 - 0,36) / (1 + 0,60) = 1,221 &times; (0,64 / 1,60) = 0,488 (transit terjadi!).</p>
<ul>
<li>Latihan meniru: Hitung b_tra dan b_occ bila a/R_* = 12, i = 86 deg (cos 86 deg = 0,06976), e = 0,50, dan omega = 270 deg (sin 270 deg = -1).</li>
<li>Latihan mengubah: Pada konfigurasi latihan meniru (omega = 270 deg), apakah mungkin sebuah planet mengalami okultasi sekunder tanpa mengalami transit primer?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas asimetri parameter b pada orbit eksentrik.</p>
<h4>Keterkaitan</h4>
<p>Hasil b_tra ini menjadi masukan penting untuk menghitung durasi transit eksentrik di Bab 4 dan peluang elips di Bab 7.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations, Pers. (7)-(8), hlm. 58; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Kedalaman Transit dan Rasio Jejari Planet-Bintang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kedalaman transit k^2 = (R_p/R_*)^2, fungsi tumpang tindih dua lingkaran selama ingress/egress pada model piringan seragam, pembedaan transit penuh vs grazing, serta koreksi pengenceran fluks.</p>
<details>
<summary><h3>A. Model Piringan Seragam: Kedalaman Maksimum delta = k^2</h3></summary>
<p><strong>Brief:</strong> Menurunkan kedalaman transit pada aproksimasi bintang bercahaya seragam dan planet gelap sempurna tanpa emisi termal berarti.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung kedalaman maksimum delta serta menaksir galat R_p akibat galat radius bintang R_*.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Asumsi piringan bintang seragam (uniform disk) dengan intensitas I_* konstan</li>
<li>Rasio luas piringan: delta = (pi R_p^2) / (pi R_*^2) = (R_p / R_*)^2 = k^2</li>
<li>Ketergantungan mutlak akurasi R_p pada pengetahuan akurat radius bintang R_*</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio jejari k = R_p / R_* &gt; 0 (R_* &gt; 0) adalah besaran tak bersatuan yang langsung terukur dari akar kedalaman transit piringan seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung kedalaman maksimum: delta = k^2 = (R_p / R_*)^2, dengan R_* &gt; 0.</li>
<li>Rambatkan galat relatif jejari planet: (sigma_Rp / R_p) = sqrt((sigma_R* / R_*)^2 + (0,5 &times; sigma_delta / delta)^2), dengan delta &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Transit suatu planet memberi delta = 0,0100 &plusmn; 0,0002 (galat delta 2%). Bintang induknya diketahui punya R_* = 1,10 &plusmn; 0,05 R_Sun (galat R_* = 4,55%). Nilai k = sqrt(0,0100) = 0,100, hingga R_p = 0,100 &times; 1,10 R_Sun = 0,110 R_Sun (1,07 R_Jup).</p>
<ul>
<li>Latihan meniru: Hitung k, R_p (dalam R_Earth, 1 R_Sun = 109,1 R_Earth), dan galat relatif R_p jika delta = 0,00040 &plusmn; 0,00002 dan R_* = 0,90 &plusmn; 0,03 R_Sun.</li>
<li>Latihan mengubah: Mengapa misi astrometri Gaia sangat krusial dalam meningkatkan akurasi radius ribuan eksoplanet transit Kepler dan TESS?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas model piringan seragam; koreksi akibat penggelapan tepi bintang (limb darkening) dibahas di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Rumus k = sqrt(delta) menjadi dasar penyusunan kurva lengkap f(t) pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> Mandel &amp; Agol (2002), ApJ 580, L171; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 62-63.</p>
</details>
<details>
<summary><h3>B. Fungsi Fluks Terpadu F(t)/F_* dan Geometri Tumpang Tindih Dua Lingkaran</h3></summary>
<p><strong>Brief:</strong> Menurunkan fungsi luas irisan dua piringan lingkaran untuk memodelkan kelengkungan fase ingress dan egress secara analitik.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung fluks ternormalisasi sesaat pada fase ingress/egress memakai fungsi luas irisan lingkaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan jarak ternormalisasi z = r_sky / R_* (dengan k = R_p / R_*)</li>
<li>Tiga rezim z: luar transit (z &gt; 1 + k), kontak parsial (1 - k &lt; z &le; 1 + k), dan penuh (z &le; 1 - k)</li>
<li>Rumus eksak Mandel-Agol untuk piringan seragam (lambda_e) memakai sudut kappa_0 dan kappa_1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak pusat-ke-pusat ternormalisasi z = r_sky / R_* &ge; 0 (R_* &gt; 0) dan rasio jejari k = R_p / R_* &gt; 0 menetapkan fraksi fluks yang terhalang lambda_e(k, z).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Jika z &gt; 1 + k, fluks f(t) = 1; jika z &le; 1 - k, fluks f(t) = 1 - k^2.</li>
<li>Pada fase parsial (|1 - k| &lt; z &le; 1 + k, dengan z &gt; 0 dan k &gt; 0), hitung kappa_0 = arccos((k^2 + z^2 - 1)/(2 k z)) dan kappa_1 = arccos((1 - k^2 + z^2)/(2 z)), lalu lambda_e = (1/pi) [k^2 kappa_0 + kappa_1 - sqrt((4 z^2 - (1 + z^2 - k^2)^2)/4)].</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan k = 0,10 dan planet tepat berada di tepi bintang hingga z = 1,00 (setengah piringan planet masuk). Hitung argumen kappa_0 = (0,01 + 1 - 1) / (0,20) = 0,05, hingga kappa_0 = arccos(0,05) = 1,5208 rad. Argumen kappa_1 = (1 - 0,01 + 1) / 2 = 0,995, hingga kappa_1 = arccos(0,995) = 0,1000 rad.</p>
<ul>
<li>Latihan meniru: Uji rumus f(t) untuk k = 0,10 saat z = 0,90 (kontak II) dan z = 1,10 (kontak I).</li>
<li>Latihan mengubah: Mengapa kemiringan kurva pada fase ingress tidak berupa garis lurus sempurna melainkan sedikit melengkung berbentuk huruf S?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas bentuk analitik Mandel-Agol khusus untuk sumber seragam.</p>
<h4>Keterkaitan</h4>
<p>Fungsi tumpang tindih ini menjelaskan perbedaan fisik antara ingress penuh dan transit menyenggol pada Subbab 3C.</p>
<p><strong>Sumber:</strong> Mandel &amp; Agol (2002), ApJ 580, L171-L172, Pers. (1); Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 62-63.</p>
</details>
<details>
<summary><h3>C. Transit Penuh vs Transit Menyenggol (Grazing Transit) dan Degenerasi Kurva-V</h3></summary>
<p><strong>Brief:</strong> Membedakan transit penuh berbentuk huruf U dari transit menyenggol berbentuk huruf V dan menjelaskan degenerasi parameter b vs k pada kurva-V.</p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi transit menyenggol dari nilai b dan k serta menjelaskan mengapa kurva-V menyebabkan degenerasi radius planet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat transit penuh (non-grazing): b &lt; 1 - k</li>
<li>Syarat transit menyenggol (grazing): 1 - k &le; b &le; 1 + k (piringan planet tak pernah masuk utuh)</li>
<li>Kurva berbentuk V tanpa dasar datar membuat b dan k saling berdegenerasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada transit menyenggol (1 - k &le; b &le; 1 + k), titik kontak II dan III menghilang hingga kurva tidak punya dasar datar (T_full = 0) dan kedalaman tampak selalu lebih kecil dari k^2.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Uji rezim lintasan: jika b + k &le; 1 maka transit penuh; jika |1 - k| &lt; b &le; 1 + k maka transit menyenggol.</li>
<li>Pada kurva berbentuk V, batasi k hanya sebagai batas bawah k_min = sqrt(delta_tampak) karena sebagian piringan planet tetap di luar piringan bintang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet berjejari sejati k = 0,12 mengorbit dengan parameter b b = 0,95. Karena 1 - k = 0,88 &lt; 0,95 &le; 1,12 = 1 + k, planet hanya melintas menyenggol tepi bintang (z_min = 0,95). Sebagian piringan planet tetap di luar bintang hingga kedalaman tampaknya hanya sekitar 0,0045 (0,45%) alih-alih k^2 = 0,0144 (1,44%).</p>
<ul>
<li>Latihan meniru: Uji apakah kombinasi k = 0,08 dan b = 0,94 memberi transit penuh atau menyenggol.</li>
<li>Latihan mengubah: Mengapa bintang ganda gerhana menyenggol (grazing eclipsing binary) sering menyamar sebagai kurva transit planet berbentuk V?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas degenerasi b-k pada transit menyenggol.</p>
<h4>Keterkaitan</h4>
<p>Pemahaman rezim grazing ini penting sebelum menerapkan rumus inversi Bab 5 yang mensyaratkan T_full &gt.</p>
<p><strong>Sumber:</strong> Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1038; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>D. Variasi Kedalaman Terhadap Panjang Gelombang (Konsep Awal Skala Tinggi)</h3></summary>
<p><strong>Brief:</strong> Mengenalkan bagaimana jejari efektif planet R_p(lambda) berubah tipis atas panjang gelombang akibat serapan atmosfer, sebagai batas ke Buku 21.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung tambahan kedalaman transit Delta_delta akibat satu skala tinggi atmosfer H tanpa memasuki spektroskopi atmosfer Buku 21.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Skala tinggi atmosfer H = k_B T / (mu_m g)</li>
<li>Tambahan luas cincin atmosfer: Delta_delta &approx; 2 N_H delta (H / R_p)</li>
<li>Batas cakupan tegas: teknik spektroskopi transmisi detail adalah ranah Buku 21</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala tinggi atmosfer H = k_B T / (mu_m g) (dengan massa molekul rata-rata mu_m &gt; 0 dan gravitasi g &gt; 0) adalah jarak vertikal di mana tekanan atmosfer turun sebesar faktor e.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung variasi kedalaman transit fraksional akibat N_H skala tinggi atmosfer: Delta_delta &approx; 2 &times; N_H &times; delta &times; (H / R_p), dengan R_p &gt; 0.</li>
<li>Evaluasi apakah ukuran planet R_p harus diperlakukan bergantung panjang gelombang atau cukup konstan pada survei pita lebar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Jupiter panas punya delta = 0,015 (15.000 ppm), R_p = 8,5 x 10^4 km, dan skala tinggi atmosfer H = 500 km. Untuk serapan atmosfer setebal N_H = 3 skala tinggi, tambahan kedalaman transitnya adalah Delta_delta = 2 &times; 3 &times; 0,015 &times; (500 / 85.000) = 0,090 &times; 0,00588 = 5,29 x 10^-4 (529 ppm). Dalam fotometri pita lebar TESS/Kepler, efek 3,5% relatif ini dirata-ratakan.</p>
<ul>
<li>Latihan meniru: Hitung Delta_delta dalam ppm untuk super-Bumi dengan delta = 0,0005 (500 ppm), R_p = 9.000 km, H = 40 km, dan N_H = 3.</li>
<li>Latihan mengubah: Mengapa sinyal Delta_delta atmosfer jauh lebih mudah dideteksi pada Jupiter panas bergravitasi rendah dan bersuhu tinggi dibanding super-Bumi dingin?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Hanya mengenalkan konsep variasi jejari efektif sebagai koreksi kecil pada kedalaman transit.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan batas presisi di mana model piringan buram berjejari konstan (Bab 3A-C) mulai bertemu fisika atmosfer.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations, Pers. (35)-(36), hlm. 72; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6 &amp; 11.</p>
</details>
<details>
<summary><h3>E. Koreksi Pengenceran Fluks (Flux Dilution) oleh Bintang Pengiring</h3></summary>
<p><strong>Brief:</strong> Menghitung dampak cahaya bintang kedua di dalam apertur fotometri atas kedalaman transit terukur dan nilai radius planet yang diturunkan.</p>
<h4>Tujuan</h4>
<p>Mampu mengoreksi kedalaman transit teramati dan jejari planet jika terdapat fluks pengencer dari bintang latar atau pengiring.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Apertur piksel lebar (terutama TESS/Kepler) sering menampung cahaya bintang tetangga</li>
<li>Fluks total di luar transit F_tot = F_* + F_kontaminasi</li>
<li>Pengenceran mengecilkan kedalaman tampak dan membuat R_p tampak lebih kecil dari aslinya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktor pengenceran D_dil = 1 + (F_kont / F_*) &ge; 1 (dengan F_* &gt; 0) adalah rasio total fluks dalam apertur atas fluks bintang target tunggal yang mengalami transit.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung kedalaman transit sejati: delta_asli = delta_obs &times; (1 + F_kont / F_*), dengan F_* &gt; 0.</li>
<li>Hitung faktor koreksi jejari planet: R_p_asli = R_p_obs &times; sqrt(1 + F_kont / F_*).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah target TESS menunjukkan kedalaman teramati delta_obs = 0,0036 (360 ppm) yang awalnya ditaksir sebagai planet 2,0 R_Earth. Pencitraan resolusi tinggi mengungkap bintang pengiring tak terpisah dalam piksel sama dengan kecerahan F_kont = 0,80 F_*. Maka D_dil = 1 + 0,80 = 1,80, hingga delta_asli = 0,0036 &times; 1,80 = 0,00648, dan jejari sejatinya R_p_asli = 2,0 &times; sqrt(1,80) = 2,0 &times; 1,342 = 2,68 R_Earth (naik ke kelas sub-Neptunus!).</p>
<ul>
<li>Latihan meniru: Hitung delta_asli dan R_p_asli jika delta_obs = 0,0010, taksiran awal R_p_obs = 1,5 R_Earth, dan bintang latar menyumbang F_kont = 1,25 F_*.</li>
<li>Latihan mengubah: Bagaimana hal yang sebaliknya terjadi jika sebenarnya bintang pengiring yang lebih redup itulah yang mengalami gerhana dalam?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas koreksi pengenceran fluks pada tingkat kurva transit.</p>
<h4>Keterkaitan</h4>
<p>Koreksi pengenceran ini sangat penting untuk misi TESS ber-piksel lebar pada Bab 17 dan eliminasi positif palsu pada Bab 13.</p>
<p><strong>Sumber:</strong> Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 63-64.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Durasi Transit, Fase Orbital, dan Empat Titik Kontak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus eksak dan aproksimasi durasi total T_tot, durasi dasar penuh T_full, durasi ingress/egress tau, serta koreksi kecepatan orbital pada orbit eksentrik.</p>
<details>
<summary><h3>A. Rumus Eksak Durasi Total (T_tot) dan Penuh (T_full) Orbit Lingkaran</h3></summary>
<p><strong>Brief:</strong> Menurunkan durasi transit dari sudut orbit yang ditempuh planet di antara kontak I-IV dan II-III pada orbit lingkaran.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung T_tot dan T_full dari periode P, rasio R_*/a, k, inklinasi i, dan parameter b b.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Panjang busur transit di bidang langit sebanding dengan sqrt((1 + k)^2 - b^2)</li>
<li>Rumus eksak Winn: T_tot = (P/pi) arcsin[(R_*/a) sqrt((1+k)^2 - b^2) / sin(i)]</li>
<li>Rumus T_full mengganti (1 + k) menjadi (1 - k) untuk kontak II dan III</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk orbit lingkaran (e = 0) dengan R_* &gt; 0, a &gt; R_*, dan sin(i) &gt; 0, durasi total T_tot adalah selang waktu antara kontak I dan IV, sementara T_full antara kontak II dan III (berlaku untuk b &le; 1 - k).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung T_tot = (P / pi) &times; arcsin((R_* / a) &times; sqrt((1 + k)^2 - b^2) / sin(i)), dengan a &gt; 0 dan sin(i) &gt; 0.</li>
<li>Hitung T_full = (P / pi) &times; arcsin((R_* / a) &times; sqrt((1 - k)^2 - b^2) / sin(i)), untuk b &le; 1 - k.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet mengorbit lingkaran dengan P = 4,00 hari (96,0 jam), R_* / a = 0,10, k = 0,10, dan b = 0,50 (cos i = 0,050, sin i = 0,9987). 1) sqrt((1,10)^2 - 0,50^2) = sqrt(1,21 - 0,25) = sqrt(0,96) = 0,9798. Argumen arcsin = 0,10 &times; 0,9798 / 0,9987 = 0,09811 rad, arcsin = 0,09827 rad. Maka T_tot = (96,0 / 3,1416) &times; 0,09827 = 3,003 jam.</p>
<ul>
<li>Latihan meniru: Hitung T_tot dan T_full dalam jam jika P = 5,00 hari (120 jam), R_* / a = 0,080, k = 0,10, dan b = 0 (sin i = 1).</li>
<li>Latihan mengubah: Bagaimana nilai T_tot berubah jika parameter b b diperbesar dari 0 menjadi 0,80?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas penurunan durasi orbit lingkaran; koreksi faktor eksentrisitas dibahas pada Subbab 4D.</p>
<h4>Keterkaitan</h4>
<p>Persamaan T_tot dan T_full ini menjadi dasar langsung penurunan parameter b b dan rho_* pada Bab 5.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations, Pers. (14)-(15), hlm. 61; Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1038.</p>
</details>
<details>
<summary><h3>B. Aproksimasi Skala Durasi T_0 dan Hubungannya dengan Parameter Dampak</h3></summary>
<p><strong>Brief:</strong> Menyederhanakan rumus arcsin untuk orbit berjarak relatif jauh (R_* &lt;&lt; a) guna melihat ketergantungan cepat atas b.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung skala waktu transit sentral T_0 dan menaksir durasi pada sembarang parameter b b.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi skala waktu karakteristik T_0 = (P / pi) &times; (R_* / a) untuk planet titik di b = 0</li>
<li>Aproksimasi untuk k &lt;&lt; 1 dan R_* &lt;&lt; a: T_tot &approx; T_0 &times; sqrt(1 - b^2)</li>
<li>Pemendekan durasi transit di dekat kutub bintang (b mendekati 1)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala waktu karakteristik T_0 = (P / pi) &times; (R_* / a) (a &gt; 0) adalah waktu tempuh planet melintasi diameter bintang 2 R_* pada kecepatan orbit lingkaran v_orb = 2 pi a / P.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung skala waktu transit sentral: T_0 = (P / pi) &times; (R_* / a), dengan a &gt; 0.</li>
<li>Taksir durasi transit penuh pada b tertentu (0 &le; b &lt; 1): T &approx; T_0 &times; sqrt(1 - b^2).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk sistem analog Bumi-Matahari, P = 365,25 hari = 8.766 jam dan R_* / a = 0,00465. Maka T_0 = (8.766 / 3,1416) &times; 0,00465 = 2.790,3 &times; 0,00465 = 12,97 jam. Jika pengamat melihat Bumi melintas dengan parameter b b = 0,60, durasi transitnya memendek menjadi T &approx; 12,97 &times; sqrt(1 - 0,36) = 12,97 &times; 0,80 = 10,38 jam.</p>
<ul>
<li>Latihan meniru: Hitung T_0 dalam jam untuk planet dengan P = 10,0 hari dan R_* / a = 0,050, lalu hitung taksiran durasi bila b = 0,80.</li>
<li>Latihan mengubah: Mengapa rumus aproksimasi T_0 &times; sqrt(1 - b^2) tidak lagi akurat jika planetnya sangat besar (k &gt; 0,2)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas aproksimasi R_* &lt;&lt; a untuk estimasi cepat; perhitungan presisi tinggi tetap memakai rumus Bab 4A.</p>
<h4>Keterkaitan</h4>
<p>Aproksimasi ini memudahkan kita menurunkan rumus durasi ingress tau pada Subbab 4C.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 61; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>C. Durasi Ingress dan Egress (tau) serta Pengukuran Kemiringan Kurva</h3></summary>
<p><strong>Brief:</strong> Menunjukkan bagaimana selang waktu antara kontak I dan II bergantung pada rasio ukuran k dan membentang lebih lama ketika b mendekati 1.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung durasi ingress tau dan menjelaskan mengapa transit dekat tepi bintang punya bahu kurva yang lebih landai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aproksimasi durasi ingress: tau &approx; T_0 &times; k / sqrt(1 - b^2) untuk b &lt; 1 - k</li>
<li>Bahu ingress melebar saat b membesar karena sudut lintasan memotong tepi bintang secara miring</li>
<li>Rasio tau / T_tot &approx; k / (1 - b^2) membantu menaksir b secara cepat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Durasi ingress tau = t_II - t_I &gt; 0 (berlaku untuk transit non-grazing dengan 1 - b^2 &gt; 0) adalah waktu yang dibutuhkan piringan planet berdiameter 2 R_p untuk melintasi tepi piringan bintang.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung taksiran durasi ingress: tau &approx; T_0 &times; k / sqrt(1 - b^2), dengan 0 &le; b &lt; 1 - k.</li>
<li>Gunakan rasio tau / T &approx; k / (1 - b^2) untuk memperkirakan apakah parameter b mendekati nol atau tinggi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gunakan sistem analog Bumi-Matahari dari Subbab 4B dengan T_0 = 12,97 jam dan k = 0,00915. Pada transit sentral (b = 0), tau = 12,97 &times; 0,00915 / 1 = 0,1187 jam = 7,12 menit. Namun bila transit berlangsung pada b = 0,80 (sqrt(1 - b^2) = 0,60), planet memotong tepi bintang secara miring hingga tau = 0,1187 / 0,60 = 0,198 jam = 11,9 menit.</p>
<ul>
<li>Latihan meniru: Hitung tau (dalam menit) untuk Jupiter panas dengan T_0 = 3,50 jam, k = 0,10, pada (a) b = 0 dan (b) b = 0,60.</li>
<li>Latihan mengubah: Mengapa instrumen dengan waktu eksposur terlalu lama (misalnya 30 menit pada Kepler long cadence) dapat mengaburkan pengukuran tau?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas perilaku tau pada transit non-grazing; efek smearing pencuplikan panjang dibahas pada Bab 8D.</p>
<h4>Keterkaitan</h4>
<p>Ketajaman pengukuran tau inilah yang memungkinkan pemecahan parameter b dan a/R_* secara unik di Bab 5.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 61-62; Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1038.</p>
</details>
<details>
<summary><h3>D. Koreksi Durasi Transit pada Orbit Eksentrik</h3></summary>
<p><strong>Brief:</strong> Menghitung perubahan durasi transit akibat variasi kecepatan orbital menurut Hukum II Kepler pada orbit elips.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung faktor koreksi kecepatan konjungsi untuk mengubah durasi lingkaran menjadi durasi orbit eksentrik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hukum II Kepler: planet bergerak lebih cepat di periastron dan lebih lambat di apastron</li>
<li>Faktor koreksi durasi transit: sqrt(1 - e^2) / (1 + e sin omega)</li>
<li>Faktor koreksi okultasi sekunder memakai tanda minus: sqrt(1 - e^2) / (1 - e sin omega)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktor koreksi kecepatan pada konjungsi adalah g(e, omega) = sqrt(1 - e^2) / (1 + e sin omega) dengan 0 &le; e &lt; 1 dan 1 + e sin omega &gt; 0. Nilai g &lt; 1 berarti transit berlangsung lebih singkat dari orbit lingkaran berperiode sama.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung faktor koreksi durasi transit: T_elips &approx; T_lingkaran &times; sqrt(1 - e^2) / (1 + e &times; sin(omega)).</li>
<li>Bandingkan durasi transit atas durasi okultasi: T_tra / T_occ &approx; (1 - e &times; sin(omega)) / (1 + e &times; sin(omega)).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Suatu planet punya e = 0,50 dan omega = 90 deg (sin omega = 1, transit dekat periastron), dengan durasi acuan lingkaran T_lingkaran = 4,00 jam. Faktor koreksinya adalah sqrt(1 - 0,25) / (1 + 0,50) = 0,8660 / 1,50 = 0,5774. Maka durasi transit sebenarnya hanya T_elips = 4,00 &times; 0,5774 = 2,31 jam karena planet melesat cepat di periastron.</p>
<ul>
<li>Latihan meniru: Hitung T_elips jika T_lingkaran = 4,00 jam, e = 0,50, tetapi transit terjadi di apastron (omega = 270 deg, sin 270 deg = -1).</li>
<li>Latihan mengubah: Bagaimana perbandingan durasi T_tra dan T_occ dapat memberi petunjuk tentang e sin(omega)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Menggunakan aproksimasi faktor kecepatan konjungsi Winn (2011) Pers. (16).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan geometri orbit elips (Bab 2E) dengan pemodelan durasi nyata planet berorbit lonjong.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations, Pers. (16), hlm. 61; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>E. Jendela Fase Transit dan Okultasi dalam Satu Siklus Periode</h3></summary>
<p><strong>Brief:</strong> Menghitung fraksi waktu yang dihabiskan planet dalam fase transit (duty cycle) dan implikasinya atas efisiensi pengamatan.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung fraksi siklus fase transit (T_tot / P) serta merencanakan jendela waktu observasi transit tunggal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Duty cycle transit f_duty = T_tot / P umumnya hanya 0,1% hingga 5%</li>
<li>Jendela pengamatan darat: perlu tambahan baseline di luar transit (sebelum t_I dan sesudah t_IV)</li>
<li>Jeda fase antara transit dan okultasi pada orbit elips bergeser sebanding dengan e cos(omega)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Duty cycle transit D_cyc = T_tot / P (P &gt; 0) menyatakan proporsi waktu dalam satu periode orbit di mana peristiwa transit berlangsung. Pergeseran fase okultasi atas 0,5 pada eksentrisitas kecil adalah Delta_phi &approx; (2/pi) e cos(omega).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung duty cycle transit: D_cyc = T_tot / P, dengan P &gt; 0 dalam waktu sama.</li>
<li>Taksir waktu tengah okultasi sekunder untuk eksentrisitas sedang: phi_occ &approx; 0,5 + (2 / pi) &times; e &times; cos(omega).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Jupiter panas punya P = 3,00 hari (72,0 jam) dan T_tot = 3,00 jam. Duty cycle-nya adalah D_cyc = 3,00 / 72,0 = 0,0417 (4,17% dari waktu orbit). Untuk planet dengan e = 0,20 dan omega = 0 deg (cos 0 deg = 1), okultasi sekunder bergeser ke fase phi_occ = 0,50 + (2 / 3,1416) &times; 0,20 &times; 1 = 0,50 + 0,1273 = 0,627 (mundur 9,2 jam dari titik tengah orbit).</p>
<ul>
<li>Latihan meniru: Hitung duty cycle dalam persen untuk planet analog Bumi (P = 8.766 jam, T_tot = 13,0 jam).</li>
<li>Latihan mengubah: Mengapa pengamat darat selalu menjadwalkan pengamatan minimal 1-2 jam sebelum t_I dan sesudah t_IV?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas perhitungan duty cycle dan jendela fase dasar; rincian kurva fase termal dibahas di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menutup analisis durasi Bab 4 sebelum kita membalikkan seluruh persamaan ini di Bab 5 untuk menurunkan massa jenis bintang.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 61 &amp; 73; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Inversi Unik Kurva Cahaya: Penurunan Massa Jenis Bintang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas terobosan Seager & Mallén-Ornelas (2003) tentang cara menurunkan parameter b b, rasio a/R_*, dan massa jenis bintang rho_* secara analitik murni dari kurva transit.</p>
<details>
<summary><h3>A. Empat Observabel Utama Kurva Cahaya Transit (P, delta, T_tot, T_full)</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi empat besaran yang dapat dibaca langsung dari kurva transit berulang sebelum melibatkan model bintang.</p>
<h4>Tujuan</h4>
<p>Mampu mengekstrak empat observabel independen dari kurva transit dan menjelaskan syarat penerapannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periode P dari selang antar-tengah transit, kedalaman delta dari dasar kurva</li>
<li>Durasi total T_tot (kontak I ke IV) dan durasi dasar datar T_full (kontak II ke III)</li>
<li>Syarat solusi analitik unik: orbit lingkaran (e = 0), bintang seragam, dan T_full &gt; 0</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keempat observabel primer (P &gt; 0, delta &gt; 0, T_tot &gt; T_full &gt; 0) adalah besaran murni fotometri yang bebas dari asumsi model evolusi bintang.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pastikan syarat non-grazing terpenuhi: T_full &gt; 0 hingga (T_full / T_tot) &lt; 1.</li>
<li>Periksa rasio k = sqrt(delta) &gt; 0 untuk digunakan dalam inversi b^2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari kurva berulang sebuah sistem, diukur P = 4,50 hari, delta = 0,0144 (k = 0,12), T_tot = 3,20 jam, dan T_full = 2,20 jam. Karena T_full &gt; 0 dan rasio T_full / T_tot = 2,20 / 3,20 = 0,6875 &lt; 1, keempat observabel memenuhi syarat untuk inversi analitik unik.</p>
<ul>
<li>Latihan meniru: Periksa apakah data P = 2,0 hari, delta = 0,010, T_tot = 2,40 jam, T_full = 1,80 jam memenuhi syarat inversi Seager &amp; Mallén-Ornelas.</li>
<li>Latihan mengubah: Mengapa sistem dengan planet sangat kecil (delta = 80 ppm) sulit diukur nilai T_full - T_tot-nya dengan presisi tinggi?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas syarat awal metode inversi analitik.</p>
<h4>Keterkaitan</h4>
<p>Keempat observabel ini langsung dimasukkan ke dalam rumus inversi b^2 pada Subbab 5B.</p>
<p><strong>Sumber:</strong> Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1038-1042; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 65-67.</p>
</details>
<details>
<summary><h3>B. Menurunkan Parameter Dampak b dari Rasio Durasi T_full / T_tot</h3></summary>
<p><strong>Brief:</strong> Menunjukkan bagaimana perbandingan antara panjang dasar datar dan lebar total kurva transit mengunci nilai parameter b b.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung parameter b b secara analitik dari observabel delta, T_tot, dan T_full.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persamaan inversi Seager &amp; Mallén-Ornelas untuk b^2</li>
<li>Makna fisis: semakin kecil T_full / T_tot, semakin besar nilai b (kurva makin mirip V)</li>
<li>Uji konsistensi: hasil b^2 harus berada pada rentang 0 &le; b^2 &lt; (1 - k)^2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio durasi r_T = T_full / T_tot (0 &lt; r_T &lt; 1) bersama kedalaman delta (k = sqrt(delta)) menetapkan kuadrat parameter b b^2 tanpa perlu mengetahui ukuran absolut bintang.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung b^2 memakai rumus aproksimasi sudut kecil: b^2 = ((1 - sqrt(delta))^2 - r_T^2 &times; (1 + sqrt(delta))^2) / (1 - r_T^2), dengan r_T = T_full / T_tot &lt; 1.</li>
<li>Ambil akar positif b = sqrt(max(0, b^2)) untuk mendapat parameter dampak.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gunakan data Subbab 5A: k = sqrt(0,0144) = 0,12 dan r_T = 2,20 / 3,20 = 0,6875 (r_T^2 = 0,4727). 1) (1 - k)^2 = (0,88)^2 = 0,7744 dan (1 + k)^2 = (1,12)^2 = 1,2544. 2) pembilang = 0,7744 - (0,4727 &times; 1,2544) = 0,7744 - 0,5929 = 0,1815. 3) penyebut = 1 - 0,4727 = 0,5273.</p>
<ul>
<li>Latihan meniru: Hitung b jika delta = 0,0100 (k = 0,10) dan rasio T_full / T_tot = 0,75.</li>
<li>Latihan mengubah: Apa makna fisis jika rumus memberi b^2 mendekati 0?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Menggunakan aproksimasi sudut kecil (sin x &approx.</p>
<h4>Keterkaitan</h4>
<p>Nilai b yang baru ditemukan langsung dipakai untuk menghitung rasio a/R_* pada Subbab 5C.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations, Pers. (26), hlm. 66; Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1041.</p>
</details>
<details>
<summary><h3>C. Menurunkan Rasio Sumbu Semi-Mayor Terhadap Jejari Bintang (a / R_*)</h3></summary>
<p><strong>Brief:</strong> Menghitung jarak orbit ternormalisasi a/R_* dan inklinasi orbit i murni dari kurva transit setelah b diperoleh.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung rasio a/R_* dan sudut inklinasi orbit i dari parameter kurva cahaya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan antara a/R_*, P, T_tot, k, dan b pada orbit lingkaran</li>
<li>Rumus sudut kecil: a/R_* &approx; (P / (pi T_tot)) &times; sqrt((1 + k)^2 - b^2)</li>
<li>Penurunan inklinasi langsung: cos(i) = b / (a/R_*)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio jarak orbit ternormalisasi a/R_* &gt; 1 (dengan T_tot &gt; 0) menyatakan seberapa jauh planet mengorbit dalam jejari bintang induknya.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung rasio jarak orbit: a / R_* = (P / (pi &times; T_tot)) &times; sqrt((1 + k)^2 - b^2), dengan T_tot &gt; 0 dalam waktu sama dengan P.</li>
<li>Hitung sudut inklinasi orbit: i = arccos(b / (a / R_*)).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Melanjutkan contoh Subbab 5B (P = 4,50 hari = 108,0 jam, T_tot = 3,20 jam, k = 0,12, b = 0,587, b^2 = 0,3442). 1) P / (pi T_tot) = 108,0 / (3,1416 &times; 3,20) = 10,743. 2) sqrt((1,12)^2 - 0,3442) = sqrt(1,2544 - 0,3442) = sqrt(0,9102) = 0,9540. 3) a / R_* = 10,743 &times; 0,9540 = 10,25.</p>
<ul>
<li>Latihan meniru: Hitung a/R_* dan inklinasi i jika P = 72,0 jam, T_tot = 3,00 jam, k = 0,10, dan b = 0,40.</li>
<li>Latihan mengubah: Mengapa a/R_* dapat ditentukan hanya dari rasio waktu P/T_tot tanpa pernah mengukur jarak bintang dari Bumi?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas penurunan a/R_* pada orbit lingkaran (e = 0).</p>
<h4>Keterkaitan</h4>
<p>Rasio a/R_* inilah kunci untuk menurunkan massa jenis rata-rata bintang rho_* melalui Hukum III Kepler pada Subbab 5D.</p>
<p><strong>Sumber:</strong> Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1041-1042; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 66-67.</p>
</details>
<details>
<summary><h3>D. Massa Jenis Rata-Rata Bintang (rho_*) Murni dari Fotometri Transit</h3></summary>
<p><strong>Brief:</strong> Menggabungkan Hukum III Kepler dengan rasio (a/R_*)^3 untuk mengukur kerapatan fisik bintang langsung dari kurva transit.</p>
<h4>Tujuan</h4>
<p>Mampu menurunkan massa jenis rata-rata bintang rho_* dalam kg/m^3 atau g/cm^3 murni dari P, delta, T_tot, dan T_full.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hukum III Kepler: M_* + M_p = 4 pi^2 a^3 / (G P^2)</li>
<li>Membagi dengan volume bintang (4/3) pi R_*^3 memberi rho_* + k^3 rho_p = (3 pi / (G P^2)) &times; (a / R_*)^3</li>
<li>Karena k^3 &lt;&lt; 1, suku planet diabaikan hingga rho_* terukur murni secara fotometris</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Massa jenis rata-rata bintang rho_* = M_* / ((4/3) pi R_*^3) (g/cm^3, dengan P &gt; 0 dan G = 6,674 x 10^-11 m^3 kg^-1 s^-2) dapat dibandingkan atas massa jenis Matahari (rho_Sun = 1,408 g/cm^3) untuk mengonfirmasi kelas bintang.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung massa jenis bintang: rho_* = (3 &times; pi / (G &times; P^2)) &times; (a / R_*)^3, dengan P dalam detik &gt; 0 dan hasil dalam kg/m^3 (bagi 1.000 untuk g/cm^3).</li>
<li>Atau gunakan skala Matahari: rho_* / rho_Sun = ((a / R_*) / 215,03)^3 &times; (365,25 hari / P)^2, dengan P &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Melanjutkan sistem Subbab 5C dengan P = 4,50 hari = 3,888 x 10^5 s dan a / R_* = 10,25. 1) (a / R_*)^3 = (10,25)^3 = 1.076,9. 2) 3 pi / (G P^2) = 9,4248 / (6,674 x 10^-11 &times; 1,5117 x 10^11) = 9,4248 / 10,089 = 0,9342 kg/m^3.</p>
<ul>
<li>Latihan meniru: Hitung rho_* dalam g/cm^3 jika P = 3,00 hari (2,592 x 10^5 s) dan a / R_* = 8,50.</li>
<li>Latihan mengubah: Mengapa pengukuran rho_* ini sangat ampuh untuk mendeteksi bintang raksasa (rho_* ~ 0,01 g/cm^3) yang menyamar dalam survei transit?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas penurunan rho_* untuk orbit lingkaran tanpa limb darkening.</p>
<h4>Keterkaitan</h4>
<p>Metode ini mengubah kurva transit menjadi termometer dan densitometer bintang yang digunakan di seluruh katalog Kepler dan TESS.</p>
<p><strong>Sumber:</strong> Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1042-1044; Winn (2011), Exoplanet Transits and Occultations, Pers. (30), hlm. 66-67.</p>
</details>
<details>
<summary><h3>E. Efek Fotoeksentrik (Photoeccentric Effect) Saat Orbit Tidak Lingkaran</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mengapa asumsi e = 0 pada orbit yang sebenarnya eksentrik memberi massa jenis bintang tampak rho_*_circ yang menyimpang dari rho_* sejati.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung rasio distorsi massa jenis rho_*_circ / rho_* akibat eksentrisitas orbit dan memanfaatkannya untuk mendeteksi orbit lonjong.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika planet transit dekat periastron, durasi T_tot lebih pendek hingga a/R_* tampak lebih besar</li>
<li>Hubungan fotoeksentrik: rho_*_circ / rho_* &approx; ((1 + e sin omega) / sqrt(1 - e^2))^3</li>
<li>Pembalikan: membandingkan rho_*_circ dari kurva dengan rho_* dari spektroskopi/asteroseismologi mengungkap e</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Massa jenis sirkular tampak rho_*_circ adalah nilai rho_* yang diturunkan dengan mengasumsikan e = 0, sementara rho_* adalah massa jenis bintang sejati yang diketahui secara independen (misalnya dari Gaia atau spektroskopi).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung faktor distorsi fotoeksentrik: rho_*_circ / rho_* &approx; ((1 + e &times; sin(omega)) / sqrt(1 - e^2))^3, dengan 0 &le; e &lt; 1 dan 1 + e sin(omega) &gt; 0.</li>
<li>Jika rho_*_circ berbeda jauh dari rho_* independen (misalnya faktor &gt; 2), simpulkan bahwa orbit planet eksentrik.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Suatu planet mengorbit dengan e = 0,60 dan omega = 90 deg (sin omega = 1). 1) (1 + 0,60) / sqrt(1 - 0,36) = 1,60 / 0,80 = 2,00. 2) (2,00)^3 = 8,00. Artinya, jika analis keliru memakai model e = 0, ia akan mendapat rho_*_circ delapan kali lebih padat dari massa jenis bintang sejati.</p>
<ul>
<li>Latihan meniru: Hitung rasio rho_*_circ / rho_* untuk planet dengan e = 0,40 dan omega = 270 deg (sin 270 deg = -1).</li>
<li>Latihan mengubah: Bagaimana teknik 'astrodensity profiling' ini memungkinkan astronom mengukur distribusi eksentrisitas ratusan planet Kepler tanpa data kecepatan radial?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas efek fotoeksentrik sebagai penyempurnaan metode Seager &amp.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian inversi analitik Bab 5 sebelum memasukkan efek fisika atmosfer bintang (limb darkening) pada Bab 6.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 67; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Penggelapan Tepi Bintang (Limb Darkening) dan Kurva Analitik Mandel-Agol</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fisika penggelapan tepi bintang, hukum intensitas linier dan kuadratik, dampaknya atas bentuk dasar U dan kedalaman transit, serta formulasi analitik Mandel-Agol (2002).</p>
<details>
<summary><h3>A. Fisika Penggelapan Tepi: Kedalaman Optik dan Sudut Pandang mu = cos(theta)</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mengapa pusat piringan bintang tampak lebih terang daripada tepinya dan mendefinisikan variabel sudut mu.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung mu = cos(theta) pada posisi radial ternormalisasi r_norm di piringan bintang dan menjelaskan asal fisis limb darkening.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Di pusat piringan (mu = 1), garis pandang menembus lapisan fotosfer yang lebih dalam dan lebih panas</li>
<li>Di tepi piringan (mu mendekati 0), garis pandang berhenti di lapisan atas yang lebih dingin</li>
<li>Hubungan posisi radial ternormalisasi r_norm = r_sky / R_* (0 &le; r_norm &le; 1) dengan mu = sqrt(1 - r_norm^2)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel sudut mu = cos(theta) = sqrt(1 - r_norm^2) (dengan 0 &le; r_norm &le; 1) menyatakan kosinus sudut antara garis pandang pengamat dan garis normal permukaan bintang di titik proyeksi.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung mu pada jarak radial ternormalisasi r_norm = r_sky / R_*: mu = sqrt(1 - r_norm^2), dengan 0 &le; r_norm &le; 1.</li>
<li>Perhatikan efek panjang gelombang: limb darkening jauh lebih kuat di cahaya biru/UV daripada di pita inframerah karena gradien fungsi Planck atas suhu.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet melintas di titik dengan jarak radial ternormalisasi r_norm = 0,60 dari pusat piringan bintang. Maka mu = sqrt(1 - 0,60^2) = sqrt(0,64) = 0,80. Jika planet bergerak ke tepi pada r_norm = 0,95, maka mu = sqrt(1 - 0,9025) = sqrt(0,0975) = 0,312, di mana fotosfer tampak jauh lebih redup.</p>
<ul>
<li>Latihan meniru: Hitung mu untuk r_norm = 0,00 (pusat), r_norm = 0,50, dan r_norm = 0,866.</li>
<li>Latihan mengubah: Mengapa kurva transit bintang sama pada lambda inframerah Spitzer tampak lebih berdasar datar daripada pada pita biru Hubble?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas fisika dasar limb darkening untuk pemodelan kurva transit.</p>
<h4>Keterkaitan</h4>
<p>Variabel mu ini langsung digunakan dalam hukum penggelapan tepi linier dan kuadratik pada Subbab 6B.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 63; Mandel &amp; Agol (2002), ApJ 580, L171-L173.</p>
</details>
<details>
<summary><h3>B. Hukum Limb Darkening Linier dan Kuadratik</h3></summary>
<p><strong>Brief:</strong> Memformulasikan profil intensitas permukaan bintang I(mu)/I(1) memakai satu koefisien linier (u) atau dua koefisien kuadratik (u_1, u_2).</p>
<h4>Tujuan</h4>
<p>Mampu menghitung intensitas permukaan relatif I(mu)/I(1) dan fluks total terintegrasi bintang untuk hukum kuadratik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hukum linier: I(mu)/I(1) = 1 - u (1 - mu)</li>
<li>Hukum kuadratik standar: I(mu)/I(1) = 1 - u_1 (1 - mu) - u_2 (1 - mu)^2</li>
<li>Syarat fisis koefisien: intensitas tetap positif (I &ge; 0) dan menurun ke tepi (u_1 + u_2 &lt; 1, u_1 &ge; 0)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien limb darkening kuadratik u_1 dan u_2 (tak bersatuan) bergantung pada suhu efektif T_eff, gravitasi permukaan log(g), metalisitas [Fe/H], dan pita filter pengamatan.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung intensitas relatif pada mu tertentu: I(mu) / I(1) = 1 - u_1 &times; (1 - mu) - u_2 &times; (1 - mu)^2, dengan 0 &le; mu &le; 1.</li>
<li>Hitung intensitas rata-rata seluruh piringan atas pusat: I_avg / I(1) = 1 - (u_1 / 3) - (u_2 / 6).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Suatu bintang tipe G pada pita optik Kepler punya u_1 = 0,45 dan u_2 = 0,25. Di posisi r_norm = 0,80 (mu = 0,60, 1 - mu = 0,40), intensitas relatifnya I(0,60)/I(1) = 1 - 0,45(0,40) - 0,25(0,16) = 1 - 0,18 - 0,04 = 0,78 (78% kecerahan pusat). Rata-rata kecerahan piringannya adalah I_avg/I(1) = 1 - 0,45/3 - 0,25/6 = 1 - 0,15 - 0,0417 = 0,8083.</p>
<ul>
<li>Latihan meniru: Hitung I(mu)/I(1) di tepi (mu = 0) dan nilai rata-rata I_avg/I(1) untuk bintang dengan u_1 = 0,40 dan u_2 = 0,30.</li>
<li>Latihan mengubah: Mengapa hukum kuadratik dua-parameter umumnya lebih disukai daripada hukum linier satu-parameter pada data Kepler dan TESS?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas hukum linier dan kuadratik yang paling umum.</p>
<h4>Keterkaitan</h4>
<p>Rasio I(mu)/I_avg ini langsung menetapkan seberapa dalam transit di pusat dibanding di tepi pada Subbab 6C.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits and Occultations, Pers. (24), hlm. 63; Mandel &amp; Agol (2002), ApJ 580, L172.</p>
</details>
<details>
<summary><h3>C. Dampak Limb Darkening atas Bentuk Dasar Kurva dan Kedalaman Pusat</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mengapa limb darkening mengubah dasar datar trapesium menjadi mangkuk melengkung dan memperdalam transit sentral.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung kedalaman puncak transit sentral dengan koreksi limb darkening kuadratik serta membandingkannya dengan kedalaman tanpa limb darkening.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dasar kurva melengkung (U-shape) karena planet melintasi wilayah berintensitas I(mu) berubah-ubah</li>
<li>Pada transit sentral (b = 0), planet menutup pusat bintang yang paling terang hingga delta_maks &gt; k^2</li>
<li>Pada transit dekat tepi (b tinggi), planet menutup wilayah tepi yang lebih redup hingga delta_maks &lt; k^2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk planet kecil (k &lt;&lt; 1) pada posisi proyeksi mu, kedalaman sesaat dapat didekati oleh delta(mu) &approx; k^2 &times; I(mu) / I_avg, dengan I_avg &gt; 0 adalah intensitas rata-rata piringan.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung kedalaman di pusat piringan (mu = 1): delta_pusat &approx; k^2 / (1 - u_1/3 - u_2/6), dengan 1 - u_1/3 - u_2/6 &gt; 0.</li>
<li>Jika analis mengabaikan limb darkening pada transit sentral, taksiran radius k_naif = sqrt(delta_pusat) akan lebih besar dari k sejati.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gunakan bintang Subbab 6B (u_1 = 0,45, u_2 = 0,25, I_avg/I(1) = 0,8083) dan planet berjejari sejati k = 0,10 (k^2 = 0,0100) yang melintas tepat di pusat (b = 0). Kedalaman puncak di tengah transit adalah delta_pusat &approx; 0,0100 / 0,8083 = 0,01237 (1,24%). Jika analis mengabaikan limb darkening, ia akan menaksir k_naif = sqrt(0,01237) = 0,1112, meleset 11,2% terlalu besar!</p>
<ul>
<li>Latihan meniru: Hitung delta_pusat dan persentase kesalahan k_naif untuk planet dengan k = 0,050 pada bintang dengan u_1 = 0,50, u_2 = 0,20.</li>
<li>Latihan mengubah: Apa yang terjadi pada kedalaman puncak jika planet sama melintas di b = 0,90 (mu = 0,436)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Menggunakan aproksimasi planet kecil untuk mengilustrasikan efek fisis limb darkening.</p>
<h4>Keterkaitan</h4>
<p>Efek pembulatan sudut kontak II-III ini juga memengaruhi akurasi estimasi b jika memakai rumus trapesium sederhana Bab 5.</p>
<p><strong>Sumber:</strong> Mandel &amp; Agol (2002), ApJ 580, L171-L173; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>D. Bias Penurunan b, T_full, dan rho_* Jika Limb Darkening Diabaikan</h3></summary>
<p><strong>Brief:</strong> Menganalisis bagaimana kelengkungan dasar kurva akibat limb darkening memengaruhi pengukuran titik kontak II/III dan parameter turunan.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan arah bias pada pengukuran b dan rho_* jika kurva ber-limb darkening dicocokkan dengan model piringan seragam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembulatan bahu kontak II dan III membuat kurva tampak lebih mirip huruf V daripada kotak</li>
<li>Pencocokan tanpa limb darkening cenderung melebih-lebihkan parameter b b dan mengecilkan rho_*</li>
<li>Solusi modern: memasukkan (u_1, u_2) sebagai parameter bebas atau berprior tabel model bintang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Degenerasi antara (u_1, u_2) dan parameter b b muncul terutama pada rasio sinyal-terhadap-derau rendah, karena keduanya sama-sama melengkungkan dasar dan bahu kurva.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Evaluasi sensitivitas: pada transit dengan SNR tinggi, u_1 dan u_2 dapat diukur langsung dari kelengkungan kurva.</li>
<li>Pada SNR rendah, kunci u_1 dan u_2 ke tabel model atmosfer bintang (seperti Claret) berdasar T_eff dan log(g) bintang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Suatu kurva transit Kepler punya kedalaman 0,010 pada bintang tipe G (u_1 = 0,45, u_2 = 0,25) dengan b sejati = 0,20. Karena bahu kontak II-III membulat oleh limb darkening, T_full efektif terlihat 6% lebih sempit dari trapesium seragam, hingga pencocokan tanpa limb darkening menaikkan taksiran b menjadi ~0,42 dan menurunkan (a/R_*) serta rho_* sekitar 12%.</p>
<ul>
<li>Latihan meniru: Jika b tampak naik dari 0,20 ke 0,45 saat k = 0,10, ke arah mana nilai sqrt((1+k)^2 - b^2) dan taksiran a/R_* bergeser?</li>
<li>Latihan mengubah: Mengapa pengamatan satu transit sama dalam dua filter warna berbeda (misalnya biru dan inframerah-dekat) dapat mematahkan degenerasi b dan limb darkening?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas dampak bias limb darkening atas parameterisasi kurva cahaya.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan mengapa model Mandel-Agol penuh pada Subbab 6E menjadi standar industri pemodelan transit.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 63-67; Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1038.</p>
</details>
<details>
<summary><h3>E. Kerangka Kurva Analitik Mandel & Agol (2002) dan Hukum Non-Linier</h3></summary>
<p><strong>Brief:</strong> Merangkum arsitektur algoritma Mandel & Agol (2002) yang mempercepat perhitungan kurva transit dari integrasi 2D lambat menjadi fungsi analitik 1D.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan keunggulan komputasi formulasi Mandel-Agol (2002) serta struktur hukum limb darkening kuadratik vs non-linier 4-parameter.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integrasi numerik 2D di seluruh piringan planet terlalu lambat untuk pencarian ribuan kurva cahaya</li>
<li>Mandel &amp; Agol (2002) mereduksi integral 2D menjadi ekspresi analitik tertutup memakai integral eliptik lengkap</li>
<li>Mendukung hukum kuadratik dan hukum non-linier 4-parameter I(mu)/I(1) = 1 - sum c_n (1 - mu^(n/2))</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Formulasi Mandel-Agol menghitung fluks relatif F(k, z) melalui tiga fungsi basis (lambda^d, eta^d) yang dievaluasi dengan integral eliptik lengkap jenis pertama K(m), kedua E(m), dan ketiga Pi(n, m).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Hitung efisiensi komputasi: evaluasi analitik Mandel-Agol ~100-1.000 kali lebih cepat daripada integrasi kisi 2D untuk akurasi &lt; 10^-6.</li>
<li>Gunakan parametrisasi Kipping (q_1, q_2) pada [0, 1] saat mencocokkan u_1, u_2 agar tetap berada di wilayah fisis: u_1 = 2 sqrt(q_1) q_2 dan u_2 = sqrt(q_1) (1 - 2 q_2), dengan q_1 &ge; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk memastikan koefisien limb darkening tetap fisis saat fitting data, digunakan pasangan Kipping q_1 = 0,36 dan q_2 = 0,40. 1) sqrt(q_1) = 0,60. 2) u_1 = 2 &times; 0,60 &times; 0,40 = 0,48. 3) u_2 = 0,60 &times; (1 - 0,80) = 0,12. Jumlah u_1 + u_2 = 0,60 &lt; 1 dan u_1 &gt; 0, terjamin fisis secara otomatis.</p>
<ul>
<li>Latihan meniru: Hitung u_1 dan u_2 dari parameter Kipping q_1 = 0,49 dan q_2 = 0,30.</li>
<li>Latihan mengubah: Mengapa kecepatan evaluasi model Mandel-Agol sangat menetapkan dalam pencarian puluhan ribu kurva Kepler dan TESS?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas struktur dan penggunaan parametrisasi Mandel-Agol.</p>
<h4>Keterkaitan</h4>
<p>Menutup bagian pemodelan geometri dan kurva (Bab 2-6) sebelum masuk ke peluang deteksi dan SNR pada Bab 7-8.</p>
<p><strong>Sumber:</strong> Mandel &amp; Agol (2002), ApJ 580, L171-L175; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Peluang Geometri Transit dan Faktor Eksentrisitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan peluang suatu planet berorientasi acak mengalami transit dari sudut pandang pengamat, mulai dari orbit lingkaran hingga koreksi eksentrisitas dan implikasinya atas ukuran sampel survei.</p>
<details>
<summary><h3>A. Sudut Kritis Transit dan Pita Langit Bola Pengamat</h3></summary>
<p><strong>Brief:</strong> Menurunkan kondisi sudut inklinasi minimum agar bayangan planet menyentuh piringan bintang.</p>
<h4>Tujuan</h4>
<p>Mampu menuliskan syarat sudut inklinasi kritis pada orbit lingkaran dan menjelaskan arti geometris pita transit pada bola langit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transit terjadi hanya jika pengamat berada dalam pita ekuatorial sempit di sekitar bidang orbit planet</li>
<li>Syarat batas geometri melibatkan jumlah jari-jari bintang R_* dan planet R_p atas jarak pisah r</li>
<li>Orientasi normal orbit diasumsikan terdistribusi isotropis di seluruh 4 pi steradian ruang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan Theta adalah sudut antara garis pandang pengamat dan bidang orbit planet (cos i = sin Theta, dengan i inklinasi orbit), serta R_* &gt; 0 dan R_p &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Syarat transit (termasuk grazing): |cos i| &le; (R_* + R_p) / r, dengan r &gt; 0 jarak bintang-planet saat konjungsi.</li>
<li>Lebar sudut penuh pita transit pada bola langit adalah 2 Theta_c dengan sin Theta_c = (R_* + R_p) / r untuk R_* + R_p &le; r.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bintang mirip Matahari (R_* = 6,96 &times; 10^8 m) diorbit planet Jupiter (R_p = 7,15 &times; 10^7 m) pada orbit lingkaran r = a = 0,05 AU = 7,48 &times; 10^9 m. 1) Hitung R_* + R_p = 7,675 &times; 10^8 m. 2) Hitung |cos i|_maks = (7,675 &times; 10^8) / (7,48 &times; 10^9) = 0,1026.</p>
<ul>
<li>Latihan meniru: Hitung inklinasi minimum i_min untuk planet berukuran Bumi (R_p = 6,37 &times; 10^6 m) pada r = 1 AU = 1,496 &times; 10^11 m mengorbit bintang R_* = 6,96 &times; 10^8 m.</li>
<li>Latihan mengubah: Mengapa pita transit untuk planet di 1 AU jauh lebih sempit daripada planet di 0,05 AU?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas geometri batas konjungsi untuk sudut kritis.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan proyeksi orbit 3D dari Bab 2 ke perhitungan peluang statistik pada Subbab 7B.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 57-59; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>B. Peluang Transit untuk Orbit Lingkaran</h3></summary>
<p><strong>Brief:</strong> Menurunkan rumus peluang transit p_tra = (R_* + R_p)/a untuk orientasi isotropis.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung peluang transit orbit lingkaran dan menggunakannya untuk memperkirakan jumlah bintang yang harus diamati.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk orientasi acak isotropis, cos i terdistribusi seragam pada selang [-1, 1] atau [0, 1] secara simetris</li>
<li>Luas pita transit pada bola satuan sebanding bernilai maksimum |cos i|</li>
<li>Dalam banyak perkiraan orde pertama, R_p diabaikan atas R_* hingga p_tra mendekati R_* / a</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan a &gt; 0 sumbu semi-mayor orbit lingkaran dan k = R_p / R_* &gt; 0, peluang transit p_tra menyatakan fraksi orientasi acak yang menunjukkan transit.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rumus umum orbit lingkaran: p_tra = (R_* + R_p) / a = (R_* / a)(1 + k), syarat R_* + R_p &le; a.</li>
<li>Pendekatan planet kecil (k &lt;&lt; 1): p_tra &approx; R_* / a.</li>
<li>Jumlah target bintang minimal N_bintang &approx; 1 / p_tra agar diharapkan muncul 1 sistem bertransit (dengan asumsi semua bintang punya planet serupa).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Jupiter Panas punya R_* = 1,0 R_Sun = 0,00465 AU, R_p = 0,10 R_*, dan a = 0,0465 AU. 1) Hitung p_tra = (R_* / a)(1 + k) = (0,00465 / 0,0465)(1 + 0,10) = 0,10 &times; 1,10 = 0,11 (11%). 2) Jika setiap bintang punya planet seperti ini, rata-rata perlu mengamati N_bintang &approx; 1 / 0,11 &approx; 9 bintang untuk menemukan 1 transit.</p>
<ul>
<li>Latihan meniru: Hitung p_tra untuk planet mirip Bumi (R_p &lt;&lt; R_*) pada a = 1 AU mengorbit bintang R_* = 0,00465 AU, lalu tentukan berapa bintang yang harus dipantau untuk mengharapkan 1 deteksi.</li>
<li>Latihan mengubah: Bandingkan peluang transit Jupiter Panas di 0,05 AU dan Bumi di 1 AU; bagaimana selisih ini memengaruhi desain survei?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas peluang geometri murni; faktor kelengkapan fotometri dan siklus tugas pengamatan dibahas pada Bab 4 dan Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar perhitungan jumlah target survei dan bias seleksi pada Bab 10.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 58; Lissauer &amp; de Pater (2019), Fundamental Planetary Science (2e), Bab 14.</p>
</details>
<details>
<summary><h3>C. Peluang Transit Penuh versus Transit Grazing</h3></summary>
<p><strong>Brief:</strong> Membedakan peluang terjadinya transit penuh (non-grazing) dengan transit total termasuk grazing.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung peluang transit penuh dan fraksi kasus grazing di dalam sampel transit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transit penuh mensyaratkan seluruh piringan planet masuk ke dalam piringan bintang (b &le; 1 - k)</li>
<li>Transit grazing terjadi saat 1 - k &lt; b &le; 1 + k, memberi kurva V dangkal</li>
<li>Fraksi transit grazing meningkat seiring membesarnya rasio jari-jari k = R_p / R_*</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan k = R_p / R_* (0 &lt; k &lt; 1) dan r &gt; R_* + R_p jarak konjungsi, p_full adalah peluang transit penuh dan p_grazing = p_tra - p_full.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Probabilitas transit penuh (orbit lingkaran): p_full = (R_* - R_p) / a = (R_* / a)(1 - k), berlaku untuk k &lt; 1.</li>
<li>Probabilitas transit grazing: p_grazing = p_tra - p_full = 2 R_p / a = 2 k (R_* / a).</li>
<li>Fraksi grazing di antara seluruh transit: f_grazing = p_grazing / p_tra = 2 k / (1 + k).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah sistem punya R_* / a = 0,08 dan k = 0,15 (planet gas besar atau katai merah kecil). 1) p_tra = 0,08 &times; (1 + 0,15) = 0,092 (9,2%). 2) p_full = 0,08 &times; (1 - 0,15) = 0,068 (6,8%).</p>
<ul>
<li>Latihan meniru: Hitung p_full dan f_grazing untuk planet seukuran Neptunus (k = 0,04) pada R_* / a = 0,05.</li>
<li>Latihan mengubah: Mengapa sistem bintang biner gerhana (k &approx; 0,5-1,0) punya fraksi peristiwa grazing yang jauh lebih tinggi daripada planet?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas pemisahan geometri penuh vs grazing.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan geometri b dari Bab 3 dengan statistik populasi transit serta deteksi positif palsu Bab 13.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 58; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>D. Koreksi Eksentrisitas dan Argumen Periastron</h3></summary>
<p><strong>Brief:</strong> Merumuskan pengaruh eksentrisitas orbit e dan argumen periastron omega atas peluang transit.</p>
<h4>Tujuan</h4>
<p>Mampu menerapkan faktor koreksi eksentrisitas (1 + e sin omega)/(1 - e^2) pada peluang transit maupun okultasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada orbit eksentrik, jarak bintang-planet saat konjungsi bergantung pada e dan omega</li>
<li>Jika periastron mengarah ke pengamat (omega = 90 derajat), r_tra mengecil dan peluang transit naik tajam</li>
<li>Untuk populasi dengan omega acak seragam, rata-rata peluang transit meningkat dengan faktor 1 / (1 - e^2)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan e adalah eksentrisitas orbit (0 &le; e &lt; 1) dan omega adalah argumen periastron. Konjungsi inferior terjadi pada f = pi/2 - omega, sementara okultasi pada f = -pi/2 - omega.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Jarak konjungsi transit: r_tra = a (1 - e^2) / (1 + e sin omega), dengan 1 - e^2 &gt; 0 dan 1 + e sin omega &gt; 0.</li>
<li>Probabilitas transit untuk e, omega tertentu: p_tra(e, omega) = [(R_* + R_p) / a] &times; [(1 + e sin omega) / (1 - e^2)].</li>
<li>Probabilitas okultasi sekunder: p_occ(e, omega) = [(R_* + R_p) / a] &times; [(1 - e sin omega) / (1 - e^2)].</li>
<li>Rata-rata atas distribusi omega seragam [0, 2 pi]: &lt;p_tra&gt;_omega = [(R_* + R_p) / a] / (1 - e^2).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet berada pada orbit sangat eksentrik dengan e = 0,60 dan nilai dasar lingkaran (R_* + R_p) / a = 0,04. 1) Hitung faktor rata-rata 1 / (1 - e^2) = 1 / (1 - 0,36) = 1 / 0,64 = 1,5625. 2) Rata-rata &lt;p_tra&gt; = 0,04 &times; 1,5625 = 0,0625 (6,25%).</p>
<ul>
<li>Latihan meniru: Hitung p_tra dan p_occ untuk planet dengan (R_* + R_p) / a = 0,05, e = 0,40, dan omega = 270 derajat (sin omega = -1).</li>
<li>Latihan mengubah: Mengapa planet dengan e = 0,60 bisa mengalami transit primer tetapi gagal mengalami okultasi sekunder?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas koreksi peluang geometri akibat e dan omega.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi koreksi durasi eksentrik pada Bab 4 dan menjelaskan surplus transit planet eksentrik.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 58-59; Barnes (2007), PASP 119, 986.</p>
</details>
<details>
<summary><h3>E. Implikasi Peluang Transit pada Desain Survei</h3></summary>
<p><strong>Brief:</strong> Menerapkan rumus peluang transit untuk merancang jumlah target dan strategi survei eksoplanet.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung ekspektasi jumlah planet bertransit dalam survei bintang dengan mempertimbangkan p_tra dan fraksi kejadian f_pl.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jumlah deteksi yang diharapkan adalah perkalian N_bintang, fraksi kejadian planet f_pl, p_tra, dan kelengkapan deteksi C_det</li>
<li>Survei di darat dan TESS perlu memantau puluhan hingga ratusan ribu bintang terang karena p_tra tipikal &lt; 10%</li>
<li>Nilai p_tra yang kecil berarti sebagian besar planet di alam semesta tidak bertransit dari sudut pandang Bumi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan N_bintang adalah jumlah bintang yang dipantau, f_pl fraksi bintang yang punya kelas planet target (0 &le; f_pl &le; 1), dan C_det kelengkapan deteksi (0 &le; C_det &le; 1).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ekspektasi jumlah planet bertransit terdeteksi: N_det = N_bintang &times; f_pl &times; p_tra &times; C_det.</li>
<li>Bobot koreksi populasi per satu planet bertransit yang ditemukan: w_geo = 1 / p_tra = a / (R_* + R_p) untuk orbit lingkaran.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah survei memantau N_bintang = 100.000 bintang deret utama mirip Matahari asumsi f_pl = 0,01 (1% punya Jupiter Panas), p_tra = 0,10, dan kelengkapan deteksi C_det = 0,80. 1) Hitung jumlah planet bertransit sebenarnya: 100.000 &times; 0,01 &times; 0,10 = 100 sistem. 2) Kalikan dengan C_det = 0,80 &rarr; N_det = 80 planet terdeteksi.</p>
<ul>
<li>Latihan meniru: Jika survei memantau 50.000 bintang untuk mencari planet berperiode panjang dengan p_tra = 0,005, f_pl = 0,20, dan C_det = 0,60, berapa ekspektasi N_det?</li>
<li>Latihan mengubah: Mengapa survei Kepler memilih menatap satu bidang langit padat dengan ~150.000 bintang redup sekaligus daripada beberapa bintang terang saja?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas kalkulasi ekspektasi survei tingkat populasi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan antara peluang geometri (Bab 7) dengan anggaran SNR (Bab 8) dan bias seleksi (Bab 10).</p>
<p><strong>Sumber:</strong> Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 58.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Rasio Sinyal atas Derau (SNR) dan Anggaran Derau</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model kuantitatif rasio sinyal atas derau (SNR) dalam deteksi transit, membedakan efek derau putih vs derau merah, dampak waktu integrasi (cadence), serta batas deteksi planet kecil.</p>
<details>
<summary><h3>A. Model SNR Transit Tunggal pada Derau Putih</h3></summary>
<p><strong>Brief:</strong> Menurunkan rumus SNR transit tunggal untuk derau fotometrik yang tidak berkorelasi (white noise).</p>
<h4>Tujuan</h4>
<p>Mampu menghitung SNR satu peristiwa transit dari kedalaman delta, presisi per titik sigma, dan jumlah titik data di dalam transit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sinyal transit berupa penurunan fluks sebesar delta = k^2 selama durasi T_tot</li>
<li>Pada derau putih Gaussian tak berkorelasi, galat rata-rata turun sebanding dengan 1 / sqrt(N_in)</li>
<li>Pengurangan galat bergantung pada jumlah titik pengamatan selama transit berlangsung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan delta &gt; 0 adalah kedalaman transit (fraksi fluks), sigma &gt; 0 adalah simpangan baku fluks per titik data (white noise), Gamma &gt; 0 laju pencuplikan (titik per satuan waktu), dan T &gt; 0 durasi transit efektif, dengan N_in = Gamma &times; T &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>SNR transit tunggal (asumsi dasar garis luar transit diketahui akurat): SNR_1 = (delta / sigma) &times; sqrt(N_in) = (delta / sigma) &times; sqrt(Gamma &times; T).</li>
<li>Jika baseline luar transit diestimasi dari N_out titik dengan N_out terbatas: SNR_1 = (delta / sigma) / sqrt(1 / N_in + 1 / N_out), untuk N_in, N_out &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Suatu pengamatan punya derau per titik sigma = 500 ppm = 5 &times; 10^-4 pada cadence 2 menit (Gamma = 30 titik/jam). Transit planet punya kedalaman delta = 1.000 ppm = 1 &times; 10^-3 dan durasi T = 3 jam. 1) Hitung N_in = 30 &times; 3 = 90 titik. 2) Hitung sqrt(N_in) = sqrt(90) &approx; 9,487.</p>
<ul>
<li>Latihan meniru: Hitung SNR_1 jika sigma = 400 ppm, delta = 200 ppm, T = 4 jam, dan pencuplikan dilakukan setiap 30 menit (Gamma = 2 titik/jam).</li>
<li>Latihan mengubah: Bagaimana perubahan SNR_1 jika jumlah titik luar transit N_out hanya sama dengan N_in (bukan N_out &gt;&gt; N_in)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas formulasi SNR matematis pada kurva cahaya.</p>
<h4>Keterkaitan</h4>
<p>Mendasari strategi penumpukan multi-transit pada Subbab 8B dan perancangan threshold BLS pada Bab 9.</p>
<p><strong>Sumber:</strong> Pont, Zucker &amp; Queloz (2006), MNRAS 373, 231-242; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>B. Penggabungan Multi-Transit dan Penskalaan Periode</h3></summary>
<p><strong>Brief:</strong> Menghitung peningkatan SNR total saat N_tr transit digabungkan melalui phase-folding.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung SNR total dari pengamatan selama total durasi T_obs dan memahami kebergantungan pada periode P.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Melipat kurva pada periode P menggabungkan N_tr peristiwa transit secara koheren</li>
<li>Pada derau putih, SNR total tumbuh sebanding dengan sqrt(N_tr)</li>
<li>Planet berperiode pendek mendapat N_tr lebih banyak dalam rentang waktu pengamatan sama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan T_obs &gt; 0 adalah total waktu pengamatan, P &gt; 0 periode orbit, hingga jumlah transit N_tr &approx; T_obs / P (atau bilangan bulat terdekat, N_tr &ge; 1).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>SNR total gabungan (derau putih): SNR_tot = SNR_1 &times; sqrt(N_tr) = (delta / sigma) &times; sqrt(N_tr &times; N_in).</li>
<li>Karena T &propto; P^(1/3) dan N_tr &propto; P^(-1), maka untuk T_obs tetap berlaku penskalaan SNR_tot &propto; P^(-1/3).</li>
<li>Syarat ambang deteksi klasik survei ruang angkasa (Kepler): SNR_tot &ge; 7,1 (MES &ge; 7,1) untuk menekan positif palsu akibat fluktuasi derau acak.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet mirip Bumi memberi SNR_1 = 2,5 per transit pada data derau putih dengan periode P = 90 hari. Pengamatan berlangsung selama T_obs = 1.080 hari. 1) Jumlah transit N_tr = 1.080 / 90 = 12 transit. 2) Hitung sqrt(12) &approx; 3,464. 3) SNR_tot = 2,5 &times; 3,464 = 8,66.</p>
<ul>
<li>Latihan meniru: Berapa jumlah transit minimum N_tr yang diperlukan agar planet dengan SNR_1 = 1,8 mencapai SNR_tot &ge; 7,2?</li>
<li>Latihan mengubah: Jelaskan fisis mengapa planet berperiode 10 hari lebih mudah dideteksi daripada planet identik berperiode 100 hari pada T_obs sama.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas penskalaan statistik penggabungan sinyal; algoritma periodogram BLS dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan derau tunggal (8A) dengan penskalaan periode yang membentuk bias seleksi pada Bab 10.</p>
<p><strong>Sumber:</strong> Jenkins et al. (2002), ApJ 564, 495; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-77.</p>
</details>
<details>
<summary><h3>C. Derau Putih versus Derau Merah (Berkorelasi Waktu)</h3></summary>
<p><strong>Brief:</strong> Membandingkan dampak derau tak berkorelasi (white noise) dan derau sistematik berkorelasi (red noise) pada SNR transit.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung faktor inflasi derau merah beta dan memprediksi penurunan SNR nyata dibandingkan prediksi derau putih.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Derau putih turun sebagai 1 / sqrt(N) ketika N titik dirata-ratakan</li>
<li>Derau merah berasal dari variasi bintang (granulasi, bintik) dan sistematik instrumen pada skala waktu jam</li>
<li>Pont et al. (2006) memodelkan derau berkorelasi lewat varians terbinning pada skala durasi transit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan sigma_w &gt; 0 adalah simpangan baku derau putih per titik, sigma_r &gt; 0 adalah komponen derau merah pada skala durasi transit T, dan N_in &gt; 0 jumlah titik dalam 1 transit.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Model varians total rata-rata N_in titik (Pont et al. 2006): sigma_bin^2 = (sigma_w^2 / N_in) + sigma_r^2.</li>
<li>Faktor inflasi derau merah beta = sigma_aktual / (sigma_w / sqrt(N_in)) &ge; 1.</li>
<li>SNR efektif dengan koreksi derau merah: SNR_eff = SNR_white / beta.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam sebuah survei darat, sigma_w = 1.000 ppm per titik dan N_in = 100 titik dalam 1 transit (prediksi derau putih = 1.000 / sqrt(100) = 100 ppm). Namun pengukuran residual setelah binning selama durasi transit menunjukkan sigma_r = 300 ppm. 1) Hitung sigma_bin = sqrt(100^2 + 300^2) = sqrt(10.000 + 90.000) = sqrt(100.000) &approx; 316,2 ppm.</p>
<ul>
<li>Latihan meniru: Jika sigma_w = 600 ppm, N_in = 36 titik, dan komponen derau merah sigma_r = 200 ppm, hitung sigma_bin dan faktor beta.</li>
<li>Latihan mengubah: Mengapa derau merah pada skala waktu 2-4 jam jauh lebih merusak deteksi transit daripada derau pada skala 10 detik?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas dampak statistik derau merah pada deteksi transit.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan mengapa survei darat sulit mendeteksi Super-Bumi meski berulang kali mengamati bintang terang.</p>
<p><strong>Sumber:</strong> Pont, Zucker &amp; Queloz (2006), MNRAS 373, 231-242; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>D. Efek Waktu Integrasi (Cadence Smearing) pada Kurva Transit</h3></summary>
<p><strong>Brief:</strong> Menganalisis distorsi bentuk kurva transit dan hilangnya ketajaman ingress/egress akibat waktu paparan t_exp yang panjang.</p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi syarat t_exp atas durasi ingress tau dan memahami dampak integrasi waktu atas pengukuran parameter b dan rho_*.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap titik data merepresentasikan rata-rata fluks selama selang waktu paparan t_exp</li>
<li>Secara matematis, kurva teramati adalah konvolusi model sesaat dengan fungsi kotak selebar t_exp</li>
<li>Jika t_exp sebanding atau lebih besar dari tau, sudut tajam T_tot dan T_full membulat hingga b menjadi bias</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan t_exp &gt; 0 adalah waktu integrasi efektif per titik (cadence) dan tau &gt; 0 durasi ingress/egress.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Syarat minimal resolusi bentuk ingress/egress: t_exp &lt;&lt; tau (idealnya t_exp &le; tau / 3).</li>
<li>Pada kasus t_exp &gt; tau, lebar efektif transisi bertambah kira-kira menjadi tau_eff &approx; sqrt(tau^2 + t_exp^2).</li>
<li>Dalam pemodelan kurva nyata (mis. Kepler long cadence 29,4 menit), model analitik dievaluasi pada N_sub sub-titik waktu lalu dirata-ratakan (oversampling).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet punya durasi transit T_tot = 2,5 jam dan durasi ingress tau = 12 menit. Pengamatan memakai Kepler Long Cadence t_exp = 29,4 menit. 1) Bandingkan rasio t_exp / tau = 29,4 / 12 = 2,45 &gt; 1.</p>
<ul>
<li>Latihan meniru: Hitung rasio t_exp / tau untuk pengamatan TESS cadence 2 menit pada transit planet dengan tau = 15 menit. Apakah syarat resolusi terpenuhi?</li>
<li>Latihan mengubah: Mengapa cadence 29,4 menit Kepler tetap memadai untuk mendeteksi transit, namun bermasalah untuk mengukur densitas bintang rho_* akurat?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas efek sampling waktu pada bentuk model transit.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan pilihan mode Long vs Short Cadence pada Kepler (Bab 16) dan TESS (Bab 17).</p>
<p><strong>Sumber:</strong> Kipping (2010), MNRAS 408, 1758-1769; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 63-67.</p>
</details>
<details>
<summary><h3>E. Batas Presisi dan Deteksi Planet Berukuran Kecil</h3></summary>
<p><strong>Brief:</strong> Menghitung jari-jari planet minimum yang dapat dideteksi di sekitar bintang tertentu berdasar anggaran derau.</p>
<h4>Tujuan</h4>
<p>Mampu membalikkan persamaan SNR menjadi batas bawah jari-jari planet R_p,min dan menjelaskan peran ukuran bintang induk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas deteksi planet kecil bergantung pada kuadrat rasio jari-jari k^2 = (R_p / R_*)^2</li>
<li>Mengurangi R_* sebesar faktor 2 menaikkan kedalaman transit delta sebesar faktor 4 pada R_p tetap</li>
<li>Kombinasi presisi fotometri tingkat ruang angkasa dan bintang kecil membuka jendela planet berbatu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan ambang deteksi SNR_min &gt; 0, simpangan baku gabungan pada skala transit sigma_T &gt; 0 (sudah mencakup white dan red noise untuk N_tr transit), kedalaman minimum adalah delta_min = SNR_min &times; sigma_T.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kedalaman minimum terdeteksi: delta_min = SNR_min &times; sigma_T.</li>
<li>Jari-jari planet minimum terdeteksi: R_p,min = R_* &times; sqrt(SNR_min &times; sigma_T), dengan SNR_min &gt; 0, sigma_T &gt; 0, dan R_* &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah instrumen mencapai derau gabungan per transit tunggal sigma_1 = 150 ppm, dan sistem diamati selama N_tr = 9 transit hingga sigma_T = 150 / sqrt(9) = 50 ppm = 5 &times; 10^-5. Ambang deteksi ditetapkan SNR_min = 7,1. 1) Hitung delta_min = 7,1 &times; 50 ppm = 355 ppm = 3,55 &times; 10^-4. 2) Hitung k_min = sqrt(3,55 &times; 10^-4) &approx; 0,01884.</p>
<ul>
<li>Latihan meniru: Hitung R_p,min (dalam satuan R_Earth, gunakan 1 R_Sun = 109 R_Earth) untuk bintang R_* = 0,50 R_Sun jika delta_min = 400 ppm.</li>
<li>Latihan mengubah: Mengapa peningkatan presisi fotometri sebesar faktor 4 hanya memperbaiki batas jari-jari planet minimum R_p,min sebesar faktor 2?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas batas penskalaan SNR menuju ukuran planet; efek aktivitas bintang fisik dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan anggaran derau (Bab 8) dengan keunggulan katai merah (Bab 10) dan studi kasus TRAPPIST-1 (Bab 15).</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-77; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Deteksi Berulang, Periodogram BLS, dan Ephemeris Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menemukan sinyal transit periodik yang tersembunyi dalam derau melalui algoritma Box-fitting Least Squares (BLS), menyusun ephemeris linear, membedakan alias periode, serta menetapkan syarat deteksi berulang.</p>
<details>
<summary><h3>A. Prinsip Algoritma Box-fitting Least Squares (BLS)</h3></summary>
<p><strong>Brief:</strong> Memahami mekanisme algoritma BLS (Kovacs, Zucker & Mazeh 2002) untuk mencari sinyal transit berbentuk kotak periodik.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan alasan BLS jauh lebih efektif daripada periodogram sinusoidal untuk kurva transit serta mengidentifikasi parameter pencariannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kurva transit punya duty cycle kecil (q &lt;&lt; 1) hingga energinya tersebar ke banyak harmonik pada analisis Fourier standar</li>
<li>BLS memodelkan transit sebagai fungsi kotak dua tingkat: fluks tinggi di luar transit dan fluks rendah di dalam transit</li>
<li>Pencarian dilakukan atas kisi periode P, fase awal t_0, dan lebar durasi fraksional q = T / P</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan kurva telah dinormalisasi dengan rata-rata tertimbang 0, punya titik data (t_i, y_i) berbobot w_i &gt; 0, serta himpunan titik di dalam kotak transit I_in dengan bobot total r = sum_(i in I_in) w_i (0 &lt; r &lt; 1) dan jumlah tertimbang s = sum_(i in I_in) w_i y_i.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Statistik daya sinyal BLS (Signal Residue): SR = sqrt(s^2 / [r (1 - r)]), dengan 0 &lt; r &lt; 1.</li>
<li>Daya maksimum SR mencapai puncak saat kotak uji tepat berimpit dengan periode P dan durasi T transit sebenarnya.</li>
<li>Sinyal deteksi periodogram umumnya dinyatakan lewat Signal Detection Efficiency: SDE = (SR_max - &lt;SR&gt;) / sigma_SR.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada suatu uji kisi BLS, kurva terpusat di nol punya 1.000 titik berbobot seragam (w_i = 1 / 1.000). Pada periode uji tepat, kotak selebar r = 0,02 (20 titik) menangkap penurunan rata-rata y_in = -0,008. 1) Hitung s = r &times; y_in = 0,02 &times; (-0,008) = -1,6 &times; 10^-4. 2) Hitung r(1 - r) = 0,02 &times; 0,98 = 0,0196.</p>
<ul>
<li>Latihan meniru: Hitung SR jika r = 0,04 dan penurunan rata-rata dalam kotak adalah y_in = -0,005 (asumsikan bobot total = 1).</li>
<li>Latihan mengubah: Mengapa algoritma BLS mengasumsikan kotak datar alih-alih kurva Mandel-Agol penuh pada tahap pencarian awal?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip algoritma pencarian periodik BLS.</p>
<h4>Keterkaitan</h4>
<p>Merupakan mesin deteksi utama yang mengubah data derau (Bab 8) menjadi kandidat ephemeris (Subbab 9B).</p>
<p><strong>Sumber:</strong> Kovacs, Zucker &amp; Mazeh (2002), A&amp;A 391, 369-377; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>B. Ephemeris Linear dan Presisi Periode Orbit</h3></summary>
<p><strong>Brief:</strong> Merumuskan model waktu tengah transit periodik t_c[n] = t_c[0] + nP serta penjalaran galat ke masa depan.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung prediksi waktu transit ke-n beserta ketidakpastiannya, dan memahami syarat menjaga ephemeris tetap segar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada sistem dua benda murni tanpa gangguan, waktu tengah transit berulang secara ketat periodik</li>
<li>Periode P ditentukan jauh lebih presisi daripada durasi T karena baseline waktu antar transit membentang panjang</li>
<li>Ketidakpastian waktu transit masa depan membesar secara linear atas jumlah epoch n</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan t_c[0] adalah waktu tengah transit referensi (epoch 0), P &gt; 0 periode orbit, n bilangan bulat epoch, serta sigma_t0 &gt; 0 dan sigma_P &gt; 0 galat masing-masing.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ephemeris linear: t_c[n] = t_c[0] + n &times; P.</li>
<li>Ketidakpastian prediksi epoch ke-n (jika t_c[0] dipilih dekat pusat baseline agar kovarians nol): sigma_tc(n) = sqrt(sigma_t0^2 + (n &times; sigma_P)^2).</li>
<li>Aturan praktis presisi periode: sigma_P &approx; sigma_tc / (N_baseline) dengan N_baseline rentang epoch pengamatan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet punya t_c[0] = 2.459.000,500 BJD (sigma_t0 = 0,001 hari) dan P = 4,00000 hari (sigma_P = 0,00005 hari). Pengamat ingin memprediksi transit ke n = 500 (sekitar 5,5 tahun kemudian). 1) Hitung t_c[500] = 2.459.000,500 + 500 &times; 4,00000 = 2.461.000,500 BJD.</p>
<ul>
<li>Latihan meniru: Jika P = 10,0 hari dengan sigma_P = 0,0002 hari dan sigma_t0 = 0,002 hari, berapa galat waktu transit setelah 3 tahun (n = 110)?</li>
<li>Latihan mengubah: Mengapa memilih t_c[0] di tengah-tengah rentang waktu pengamatan memperkecil galat prediksi jangka pendek dibandingkan memilihnya di transit pertama?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas pemodelan ephemeris linear dua benda.</p>
<h4>Keterkaitan</h4>
<p>Menjadi standar penjadwalan observasi tindak lanjut untuk HD 209458 b (Bab 14) dan TESS (Bab 17).</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 69-70; Eastman, Siverd &amp; Gaudi (2010), PASP 122, 935.</p>
</details>
<details>
<summary><h3>C. Standar Waktu BJD_TDB dan Koreksi Waktu Tempuh Cahaya</h3></summary>
<p><strong>Brief:</strong> Menjelaskan perlunya konversi waktu pengamatan ke Barycentric Julian Date (BJD_TDB) untuk menghindari ephemeris semu.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung besar efek Roemer akibat gerak orbit Bumi dan menjelaskan perbedaan HJD vs BJD_TDB.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gerak Bumi mengorbit Matahari mengubah jarak pengamat ke bintang target hingga +-1 AU</li>
<li>Perbedaan waktu tempuh cahaya (Roemer delay) bisa mencapai +-500 detik (~8,3 menit) selama tahun</li>
<li>Menggunakan waktu lokal Bumi (JD_UTC) akan merusak kelurusan ephemeris dan menciptakan TTV palsu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan c = 2,9979 &times; 10^8 m/s laju cahaya, 1 AU = 1,496 &times; 10^11 m, dan beta_ecl sudut lintang ekliptika bintang target.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Amplitudo maksimal koreksi Roemer dari gerak orbit Bumi: Delta t_Roemer,max = (1 AU / c) &times; cos(beta_ecl) &approx; 499,0 detik &times; cos(beta_ecl).</li>
<li>BJD_TDB mengoreksi waktu tempuh cahaya ke barisenter Tata Surya serta memakai skala waktu seragam TDB (bebas detik kabisat UTC).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah bintang terletak tepat di bidang ekliptika (beta_ecl = 0 derajat, cos beta_ecl = 1). Pengamat membandingkan transit yang terjadi saat bintang berada di oposisi vs 3 bulan kemudian di kuadratur (pergeseran proyeksi posisi Bumi selama garis pandang sebesar 1 AU). 1) Hitung Delta t_Roemer = 1,496 &times; 10^11 / 2,9979 &times; 10^8 = 499,0 detik = 8,32 menit.</p>
<ul>
<li>Latihan meniru: Hitung amplitudo maksimal koreksi Roemer (dalam detik dan menit) untuk bintang pada lintang ekliptika beta_ecl = 60 derajat.</li>
<li>Latihan mengubah: Mengapa BJD_TDB lebih disukai daripada Heliocentric Julian Date (HJD_UTC) untuk analisis TTV berpresisi tinggi?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas koreksi waktu astronomis tingkat aplikasi transit.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat mutlak sebelum menganalisis Variasi Waktu Transit (TTV) nyata pada Bab 12.</p>
<p><strong>Sumber:</strong> Eastman, Siverd &amp; Gaudi (2010), PASP 122, 935-946; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 69-70.</p>
</details>
<details>
<summary><h3>D. Alias Periode, Harmonik, dan Kasus Transit Tunggal</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi jebakan alias periode (P/2, 2P, dan alias diurnal 1 hari) serta keterbatasan peristiwa transit tunggal.</p>
<h4>Tujuan</h4>
<p>Mampu membedakan periode asli P dari harmoniknya serta menghitung perkiraan periode dari durasi transit tunggal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika hanya 2 transit teramati, setiap pembagi bulat (P_obs / m) adalah kandidat periode yang sah matematis</li>
<li>Pengamatan dari darat mengalami celah siang-malam periodik (1 hari sideris) yang memunculkan alias frekuensi 1/P +- k/1 hari</li>
<li>Transit tunggal (single transit) tetap memberi informasi densitas dan perkiraan periode kasar lewat T_tot</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan Delta t_2 adalah jarak waktu antara dua transit teramati dan m &ge; 1 adalah bilangan bulat jumlah orbit di antaranya.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kandidat periode dari 2 transit: P_kandidat = Delta t_2 / m, dengan m = 1, 2, 3, ... (dibatasi agar tidak ada transit terlewat di titik pengamatan yang ada).</li>
<li>Perkiraan periode dari transit tunggal (asumsi orbit lingkaran sentral b = 0): P_est &approx; (pi G rho_* / 3) &times; (T_tot / 2)^3 atau T_tot &approx; (P R_*)/(pi a).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dua transit teramati terpisah tepat Delta t_2 = 24,0 hari, dengan data terus-menerus tanpa celah antara hari ke-0 hingga hari ke-24. 1) Uji m = 1 &rarr; P = 24,0 hari (sah, tidak ada transit di tengah). 2) Uji m = 2 &rarr; P = 12,0 hari, seharusnya muncul transit di hari ke-12.</p>
<ul>
<li>Latihan meniru: Dua transit teramati pada hari ke-2 dan hari ke-20 (selisih 18 hari). Data lengkap tersedia setiap hari kecuali ada celah pengamatan pada hari ke-11. Berapa saja periode kandidat yang masih sah?</li>
<li>Latihan mengubah: Mengapa survei berbasis ruang angkasa seperti Kepler dan TESS nyaris kebal atas alias diurnal 1 hari yang menghantui survei darat?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas ambiguitas periode pada deret waktu transit.</p>
<h4>Keterkaitan</h4>
<p>Mendasari syarat minimal 3 transit pada Subbab 9E dan strategi tindak lanjut planet periode panjang TESS pada Bab 17.</p>
<p><strong>Sumber:</strong> Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 69-70.</p>
</details>
<details>
<summary><h3>E. Syarat Deteksi Berulang (Minimal Tiga Transit) untuk Konfirmasi</h3></summary>
<p><strong>Brief:</strong> Menjelaskan alasan standar survei (seperti Kepler) mewajibkan minimal tiga transit sebelum mempromosikan sinyal menjadi kandidat kuat.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan statistik dan matematis mengapa dua transit belum cukup mengunci periode maupun menyingkirkan artefak instrumen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua transit hanya mendefinisikan satu interval waktu hingga belum menguji apakah peristiwa berulang dengan periodisitas konsisten</li>
<li>Transit ke-3 dan seterusnya mengonfirmasi konsistensi fase, kedalaman, serta durasi di epoch berbeda</li>
<li>Deteksi berulang menekan lonjakan statistik positif palsu akibat kilatan sinar kosmik atau gangguan detektor acak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan jumlah transit N_tr &ge; 1 dan syarat konsistensi periode P = t_c[2] - t_c[1] = t_c[3] - t_c[2] dalam batas galat pengukuran.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Syarat uji periodisitas minimal: N_tr &ge; 3 (minimal 2 interval berturutan yang terverifikasi konsisten).</li>
<li>Probabilitas kebetulan 2 glitch identik hampir pasti lebih tinggi daripada 3 glitch yang berjarak waktu tepat sama dalam kisi T_obs.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah survei mengamati selama T_obs = 90 hari. Suatu planet punya P = 35 hari dengan transit pertama pada t = 10 hari. 1) Transit ke-2 terjadi pada t = 45 hari. 2) Transit ke-3 terjadi pada t = 80 hari (masih di dalam T_obs = 90 hari, syarat &ge; 3 transit terpenuhi).</p>
<ul>
<li>Latihan meniru: Untuk sektor pengamatan TESS berdurasi T_obs = 27 hari, berapa periode orbit maksimum P_max agar planet dijamin masih bisa memberi minimal 3 transit (asumsikan transit pertama tepat di t = 0)?</li>
<li>Latihan mengubah: Mengapa sektor TESS 27 hari secara alami sangat efektif untuk P &lt; 13,5 hari tetapi kesulitan mengunci periode P &gt; 20 hari hanya dalam satu sektor?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas syarat deteksi berulang pada kurva cahaya.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan keterbatasan jendela pengamatan sektor TESS pada Bab 17 dan kurva kelengkapan Kepler pada Bab 16.</p>
<p><strong>Sumber:</strong> Jenkins et al. (2002), ApJ 564, 495; Sullivan et al. (2015), ApJ 809, 77.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Bias Seleksi Metode Transit: Planet Besar di Sekitar Bintang Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana fisika sinyal dan peluang geometri secara sistematis menguntungkan deteksi planet berjari-jari besar pada orbit rapat mengorbit bintang berukuran kecil.</p>
<details>
<summary><h3>A. Bias Kedalaman dan Jari-Jari: Keunggulan Planet Besar</h3></summary>
<p><strong>Brief:</strong> Menganalisis efek kuadrat rasio jari-jari (R_p/R_*)^2 atas kemudahan deteksi planet raksasa gas.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung rasio SNR antara planet raksasa dan planet terestrial pada bintang sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kedalaman transit bergantung secara kuadratik pada jari-jari planet: delta = (R_p / R_*)^2</li>
<li>Jupiter punya jari-jari ~11 kali Bumi, hingga memberi sinyal transit ~120 kali lebih dalam</li>
<li>Akibatnya, katalog transit awal sangat didominasi oleh planet raksasa sebelum presisi ruang angkasa meningkat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk bintang sama (R_* tetap, sigma tetap) dan durasi serta jumlah transit serupa, rasio SNR dua planet berjari-jari R_p1 &gt; 0 dan R_p2 &gt; 0 mengikuti rasio kedalaman.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rasio kedalaman transit: delta_1 / delta_2 = (R_p1 / R_p2)^2.</li>
<li>Rasio SNR pada bintang identik: SNR_1 / SNR_2 &approx; (R_p1 / R_p2)^2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di depan bintang tipe G (R_* = 1 R_Sun), dibandingkan planet Jupiter (R_p = 11,2 R_Earth) dengan planet Bumi (R_p = 1,0 R_Earth). 1) Kedalaman Jupiter adalah delta_J = (11,2 / 109)^2 = 0,01056 (1,06%). 2) Kedalaman Bumi adalah delta_E = (1 / 109)^2 = 8,42 &times; 10^-5 (84 ppm).</p>
<ul>
<li>Latihan meniru: Hitung perbandingan kedalaman transit antara planet Neptunus (R_p = 3,88 R_Earth) dan planet Bumi (R_p = 1,0 R_Earth) di depan bintang sama.</li>
<li>Latihan mengubah: Jika survei darat hanya sanggup mendeteksi kedalaman &ge; 0,3% (3.000 ppm), planet ukuran apa saja yang mustahil terdeteksi di bintang tipe G?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas bias ukuran planet dalam deteksi transit.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan dominasi Jupiter Panas pada era awal survei sebelum Kepler (Bab 16).</p>
<p><strong>Sumber:</strong> Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-77.</p>
</details>
<details>
<summary><h3>B. Bias Periode Pendek: Sinergi Peluang dan Pengulangan</h3></summary>
<p><strong>Brief:</strong> Menggabungkan faktor geometri R_*/a dan faktor pengulangan N_tr = T_obs/P untuk merumuskan bias periode transit.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung kombinasi peluang deteksi atas periode P dan menjelaskan dominasi orbit rapat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Planet berperiode pendek punya sumbu semi-mayor a kecil hingga peluang transit p_tra ~ P^(-2/3) jauh lebih tinggi</li>
<li>Selain lebih mungkin bertransit, planet periode pendek juga bertransit lebih sering dalam jendela waktu T_obs</li>
<li>Gabungan keduanya menciptakan bias yang tajam atas orbit rapat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dari hukum ketiga Kepler, a &propto; P^(2/3) pada massa bintang M_* tetap (P &gt; 0, M_* &gt; 0).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Penskalaan peluang transit atas periode: p_tra &propto; R_* / a &propto; P^(-2/3).</li>
<li>Penskalaan SNR gabungan atas periode: SNR_tot &propto; sqrt(T_obs / P) &times; P^(1/6) = P^(-1/3) (untuk durasi T &propto; P^(1/3)).</li>
<li>Secara kolektif, peluang mendeteksi sebuah planet dengan periode P turun cepat seiring bertambahnya P.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bandingkan dua planet berjari-jari sama di sekitar bintang tipe G: Planet A berperiode P_A = 4 hari dan Planet B berperiode P_B = 256 hari. 1) Rasio periode P_B / P_A = 256 / 4 = 64. 2) Rasio peluang transit p_tra(A) / p_tra(B) = 64^(2/3) = (64^(1/3))^2 = 4^2 = 16 kali lipat.</p>
<ul>
<li>Latihan meniru: Bandingkan peluang geometri transit p_tra antara planet berperiode P = 3 hari dan P = 81 hari di sekitar bintang sama.</li>
<li>Latihan mengubah: Mengapa penemuan ratusan Jupiter Panas pada awal era eksoplanet bukan berarti Jupiter Panas lebih banyak daripada planet berperiode panjang di alam semesta?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas bias periode transit; perbandingan dengan sensitivitas periode metode radial velocity dibahas pada Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar prosedur koreksi kelengkapan populasi pada Subbab 10E.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 58; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>C. Keunggulan Bintang Katai Merah (Tipe M dan K) untuk Planet Kecil</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mengapa bintang bermassa kecil (katai M dan K) menjadi target utama pencarian planet seukuran Bumi.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung keuntungan ganda katai M (kedalaman delta lebih besar dan zona laik huni berperiode pendek).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bintang katai M punya jari-jari R_* ~ 0,1-0,5 R_Sun, hingga transit planet Bumi jauh lebih dalam</li>
<li>Luminositas katai M yang rendah membuat zona laik huni berada pada jarak orbit sangat rapat (P ~ beberapa hari hingga minggu)</li>
<li>Kombinasi R_* kecil dan a zona laik huni kecil menaikkan SNR dan p_tra secara dramatis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan bintang tipe G (R_* = 1,0 R_Sun) dibanding katai merah tipe M akhir (R_* = 0,12 R_Sun) untuk planet berjari-jari tetap R_p = 1,0 R_Earth.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Keuntungan kedalaman transit: delta_M / delta_G = (R_*,G / R_*,M)^2.</li>
<li>Keuntungan peluang transit pada zona laik huni (jika a_HZ,M &lt;&lt; a_HZ,G): p_tra,M / p_tra,G = (R_*,M / R_*,G) &times; (a_HZ,G / a_HZ,M).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bandingkan deteksi planet seukuran Bumi di depan Matahari (R_* = 1,0 R_Sun, a_HZ = 1,0 AU) dengan katai merah tipe TRAPPIST-1 (R_* = 0,12 R_Sun, a_HZ = 0,03 AU). 1) Rasio kedalaman transit delta_M / delta_G = (1,0 / 0,12)^2 = 69,4 kali lebih dalam (sekitar 0,58% vs 0,0084%). 2) Rasio peluang transit p_tra,M / p_tra,G = (0,12 / 1,0) &times; (1,0 / 0,03) = 0,12 &times; 33,33 = 4,0 kali lebih berpeluang bertransit!</p>
<ul>
<li>Latihan meniru: Hitung kedalaman transit planet seukuran Bumi (R_p = 1,0 R_Earth, 1 R_Sun = 109 R_Earth) di depan katai K dengan R_* = 0,70 R_Sun.</li>
<li>Latihan mengubah: Sebutkan satu tantangan fisis utama bintang katai merah (terkait aktivitas bintang) yang dapat mengganggu sinyal transit meskipun kedalaman delta besar.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas dampak ukuran bintang katai M/K atas sinyal transit.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi studi kasus TRAPPIST-1 pada Bab 15 dan strategi target TESS pada Bab 17.</p>
<p><strong>Sumber:</strong> Charbonneau &amp; Deming (2007), arXiv:0706.1047; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-77.</p>
</details>
<details>
<summary><h3>D. Efek Aktivitas Bintang: Bintik Gelap, Fekula, dan Spot-Crossing</h3></summary>
<p><strong>Brief:</strong> Menganalisis bagaimana ketidakhomogenan permukaan bintang (bintik gelap/terang) membiaskan kedalaman transit terukur.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung bias kedalaman akibat bintik bintang tak terokultasi dan mengenali pola tonjolan (bump) saat planet melintasi bintik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Permukaan bintang bukan cakram seragam, melainkan punya bintik dingin gelap (starspots) dan daerah terang (faculae)</li>
<li>Bintik gelap di luar jalur transit menaikkan kedalaman transit semu karena planet menutupi bagian fotospher yang lebih terang dari rata-rata</li>
<li>Jika planet melintasi langsung atas bintik gelap (spot-crossing), muncul tonjolan positif sesaat di tengah kurva transit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f_spot adalah fraksi luas piringan bintang yang tertutup bintik gelap dengan kontras fluks c_spot (0 &le; f_spot &lt; 1, 0 &le; c_spot &le; 1; c_spot = 0 untuk bintik hitam sempurna) di luar jalur transit.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kedalaman terukur dengan bintik tak terokultasi: delta_obs = delta_true / [1 - f_spot (1 - c_spot)], untuk f_spot(1 - c_spot) &lt; 1.</li>
<li>Karena penyebut &lt; 1, kedalaman semu delta_obs &gt; delta_true hingga jari-jari planet R_p tampak sedikit lebih besar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet punya kedalaman transit sejati delta_true = 1,00% (10.000 ppm). Bintang induk aktif punya f_spot = 0,08 (8% piringan tertutup bintik gelap di luar lintasan transit) dengan kontras kecerahan relatif c_spot = 0,50 (bintik setengah lebih redup dari fotosfer). 1) Hitung faktor reduksi fluks bintang = 1 - 0,08 &times; (1 - 0,50) = 1 - 0,04 = 0,96.</p>
<ul>
<li>Latihan meniru: Jika f_spot = 0,10 dan c_spot = 0,30 di luar jalur transit, berapa persentase kenaikan kedalaman transit terukur (delta_obs / delta_true)?</li>
<li>Latihan mengubah: Bagaimana cara membedakan sinyal spot-crossing sesaat di dasar kurva transit dari keberadaan satelit/eksobulan yang juga bertransit?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas efek fisis permukaan bintang pada kurva transit.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan erat dengan analisis pengotoran spektrum transmisi pada katai M seperti TRAPPIST-1 (Bab 15).</p>
<p><strong>Sumber:</strong> Pont et al. (2008), A&amp;A 485, 875; Rackham, Apai &amp; Giampapa (2018), ApJ 853, 122.</p>
</details>
<details>
<summary><h3>E. Koreksi Bias Seleksi untuk Menurunkan Populasi Intrinsik</h3></summary>
<p><strong>Brief:</strong> Menjelaskan metode rekonstruksi tingkat kejadian planet intrinsik (occurrence rate) dari katalog transit yang terbias.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung estimasi populasi intrinsik memakai pembobotan invers peluang geometri dan kelengkapan deteksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Katalog mentah planet transit tidak mencerminkan distribusi populasi planet yang sebenarnya di alam</li>
<li>Setiap deteksi harus diberi bobot berdasar peluang transit p_tra dan efisiensi deteksi pipeline C_det</li>
<li>Injeksi dan pemulihan sinyal buatan (injection-and-recovery) digunakan untuk mengukur C_det secara empiris</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan sampel punya i = 1, ..., N_det planet terdeteksi dalam suatu kotak parameter (R_p, P), masing-masing pada bintang dengan jumlah total bintang dipantau N_star.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Tingkat kejadian intrinsik (occurrence rate) dalam kotak parameter: f_occ = (1 / N_star) &times; sum_(i=1)^N_det [1 / (p_tra,i &times; C_det,i)], dengan p_tra,i &gt; 0 dan C_det,i &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam survei N_star = 10.000 bintang, ditemukan 3 planet identik dalam suatu kotak (R_p, P) dengan peluang transit masing-masing p_tra = 0,05 dan efisiensi pemulihan pipeline C_det = 0,60. 1) Hitung bobot tiap planet = 1 / (0,05 &times; 0,60) = 1 / 0,03 = 33,33. 2) Total populasi intrinsik yang diwakili 3 deteksi = 3 &times; 33,33 = 100 planet.</p>
<ul>
<li>Latihan meniru: Jika 4 planet ditemukan dalam survei 20.000 bintang dengan p_tra = 0,04 dan C_det = 0,80, berapa perkiraan occurrence rate f_occ?</li>
<li>Latihan mengubah: Mengapa menghitung f_occ pada wilayah dengan C_det sangat kecil (&lt; 0,1) memberi galat statistik yang besar?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas kerangka konseptual koreksi kelengkapan survei transit.</p>
<h4>Keterkaitan</h4>
<p>Menjadi metode baku saat menafsirkan hasil katalog Kepler DR25 pada Bab 16.</p>
<p><strong>Sumber:</strong> Fressin et al. (2013), ApJ 766, 81; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Okultasi Sekunder, Kurva Fase, dan Emisi Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas informasi fisis yang diperoleh saat planet menghilang di belakang bintang (okultasi sekunder) serta variasi kecerahan kontinu selama orbit (kurva fase).</p>
<details>
<summary><h3>A. Waktu Okultasi Sekunder dan Pengukuran e cos omega</h3></summary>
<p><strong>Brief:</strong> Menurunkan pergeseran fase waktu okultasi sekunder dari fase 0,5 akibat eksentrisitas orbit.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung nilai e cos omega dari selisih waktu antara transit primer dan okultasi sekunder.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada orbit lingkaran sempurna (e = 0), okultasi sekunder terjadi tepat setengah periode setelah transit primer (fase 0,5)</li>
<li>Pada orbit eksentrik, kecepatan sudut berubah menurut hukum Kepler ke-2 hingga selang waktu transit-ke-okultasi bergeser</li>
<li>Pengukuran waktu okultasi sekunder mengunci komponen e cos omega</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan t_tra waktu tengah transit primer, t_occ waktu tengah okultasi sekunder berikutnya, P &gt; 0 periode orbit, serta Delta t_light = 2 a / c waktu tempuh cahaya melintasi orbit (biasanya beberapa puluh detik).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Aproksimasi orde pertama (e &lt;&lt; 1): t_occ - t_tra - P / 2 &approx; (2 P / pi) &times; e cos omega + (2 a / c).</li>
<li>Inversi untuk komponen eksentrisitas: e cos omega &approx; (pi / 2) &times; [(t_occ - t_tra) / P - 0,5] (setelah koreksi Romer orbit planet).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Jupiter Panas berperiode P = 4,000 hari diamati pada okultasi sekunder pada t_occ - t_tra = 2,120 hari (abaikan koreksi 2a/c ~ 30 detik untuk perkiraan orde pertama). 1) Hitung fase okultasi = 2,120 / 4,000 = 0,530. 2) Hitung pergeseran fase = 0,530 - 0,500 = +0,030.</p>
<ul>
<li>Latihan meniru: Jika sebuah planet berperiode P = 5,000 hari mengalami okultasi sekunder pada t_occ - t_tra = 2,400 hari, hitung perkiraan e cos omega.</li>
<li>Latihan mengubah: Mengapa kombinasi e cos omega dari waktu okultasi dan e sin omega dari perbandingan durasi T_occ / T_tra sangat berharga?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas penentuan waktu okultasi; pengukuran eksentrisitas lewat spektroskopi Doppler adalah cakupan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi koreksi durasi eksentrik Bab 4 dan menjadi kunci interpretasi data Spitzer HD 209458 b pada Bab 14.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 66-68; Charbonneau et al. (2005), ApJ 626, 523.</p>
</details>
<details>
<summary><h3>B. Kedalaman Okultasi Cahaya Pantulan (Albedo Geometris)</h3></summary>
<p><strong>Brief:</strong> Merumuskan kedalaman okultasi sekunder dalam panjang gelombang optik akibat pemantulan cahaya bintang.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung kontribusi cahaya pantulan dan menetapkan albedo geometris A_g dari kedalaman okultasi optik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada panjang gelombang optik, fluks planet didominasi oleh cahaya bintang yang dipantulkan</li>
<li>Fraksi cahaya yang mengenai planet sebanding dengan (R_p / a)^2</li>
<li>Albedo geometris A_g mengukur efisiensi pantulan cakram planet pada fase penuh tepat sebelum okultasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan A_g &ge; 0 adalah albedo geometris (nilai tipikal 0,05 hingga 0,6), R_p &gt; 0 jari-jari planet, dan a &gt; 0 jarak orbit.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kedalaman okultasi cahaya pantulan (fase penuh): delta_occ,refl = A_g &times; (R_p / a)^2, dengan a &gt; R_*.</li>
<li>Dalam suku parameter transit: delta_occ,refl = A_g &times; delta_tra &times; (R_* / a)^2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Jupiter Panas sangat rapat punya R_p = 1,30 R_Jup = 9,29 &times; 10^7 m, jarak orbit a = 0,035 AU = 5,24 &times; 10^9 m, dan albedo geometris A_g = 0,10. 1) Hitung rasio R_p / a = (9,29 &times; 10^7) / (5,24 &times; 10^9) = 0,01773. 2) Hitung (R_p / a)^2 = 3,14 &times; 10^-4 (314 ppm).</p>
<ul>
<li>Latihan meniru: Jika survei optik mengukur kedalaman okultasi murni pantulan delta_occ,refl = 40 ppm pada planet dengan R_p / a = 0,020, berapakah albedo geometris A_g planet?</li>
<li>Latihan mengubah: Mengapa kebanyakan Jupiter Panas punya albedo geometris optik sangat rendah (A_g &lt; 0,15) dibandingkan Jupiter di Tata Surya (A_g &approx; 0,5)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas sinyal okultasi pantulan secara fotometrik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pemisahan pantulan optik dan emisi termal pada Subbab 11E.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 61; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>C. Kedalaman Okultasi Emisi Termal dan Suhu Kecerahan</h3></summary>
<p><strong>Brief:</strong> Merumuskan kedalaman okultasi sekunder pada lambda inframerah akibat emisi termal sisi siang planet.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung kedalaman okultasi termal dari rasio kecerahan benda hitam Planck dan menaksir suhu kecerahan T_p.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada panjang gelombang inframerah tengah (mis. Spitzer 3,6-24 mikron), radiasi termal planet jauh melampaui cahaya pantulan</li>
<li>Saat okultasi, fluks total sistem turun tepat sebesar fluks sisi siang planet</li>
<li>Pada limit Rayleigh-Jeans (panjang gelombang sangat panjang), rasio kecerahan mendekati rasio suhu T_p / T_*</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan B_lambda(T) adalah fungsi Planck pada lambda lambda, T_p &gt; 0 suhu kecerahan sisi siang planet, T_* &gt; 0 suhu efektif bintang, dan k = R_p / R_*.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kedalaman okultasi emisi termal umum: delta_occ,therm(lambda) = (R_p / R_*)^2 &times; [B_lambda(T_p) / B_lambda(T_*)].</li>
<li>Pendekatan limit Rayleigh-Jeans (h c &lt;&lt; lambda k_B T): delta_occ,therm &approx; k^2 &times; (T_p / T_*).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Jupiter Panas dengan k = R_p / R_* = 0,12 mengorbit bintang bersuhu T_* = 6.000 K. Pada panjang gelombang inframerah jauh yang mendekati limit Rayleigh-Jeans, sisi siang planet bersuhu T_p = 1.500 K. 1) Hitung k^2 = 0,12^2 = 0,0144 (1,44%). 2) Hitung rasio suhu T_p / T_* = 1.500 / 6.000 = 0,25.</p>
<ul>
<li>Latihan meniru: Dengan k = 0,10 dan T_* = 5.000 K, berapa perkiraan kedalaman okultasi di limit Rayleigh-Jeans jika suhu sisi siang T_p = 1.250 K?</li>
<li>Latihan mengubah: Mengapa kedalaman okultasi termal jauh lebih mudah dideteksi di inframerah (mis. Spitzer/JWST) daripada di optik?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas pengukuran suhu kecerahan sisi siang melalui okultasi.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan pengamatan Spitzer pertama atas HD 209458 b pada Bab 14.</p>
<p><strong>Sumber:</strong> Charbonneau et al. (2005), ApJ 626, 523; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 61-62.</p>
</details>
<details>
<summary><h3>D. Kurva Fase Orbital dan Kontras Siang-Malam</h3></summary>
<p><strong>Brief:</strong> Menganalisis modulasi fluks kontinu di selama orbit untuk memetakan distribusi suhu dan aliran panas planet.</p>
<h4>Tujuan</h4>
<p>Mampu menafsirkan amplitudo dan pergeseran puncak kurva fase orbital dalam kerangka angin khatulistiwa planet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kurva fase merekam perubahan fluks total sistem di seluruh fase orbit dari konjungsi ke oposisi</li>
<li>Di luar transit dan okultasi, terdapat tiga komponen modulasi: refleksi/emisi planet, efek Doppler beaming, dan distorsi elipsoidal bintang</li>
<li>Pergeseran puncak kurva fase sebelum okultasi menandakan titik terpanas bergeser ke timur oleh angin supersonik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan alpha adalah sudut fase orbit (alpha = 0 saat fase penuh di okultasi, alpha = pi saat transit), serta F_day dan F_night fluks sisi siang dan malam.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Model kurva fase Lambertian sederhana (pantulan): F_p(alpha) / F_* = A_g (R_p / a)^2 &times; [sin alpha + (pi - alpha) cos alpha] / pi.</li>
<li>Amplitudo variasi termal siang-malam: A_phase = (F_day - F_night) / F_* &le; delta_occ,therm.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengamatan inframerah kurva fase sebuah Jupiter Panas menunjukkan kedalaman okultasi sisi siang delta_occ = 3.000 ppm, sementara fluks terukur tepat di luar transit (sisi malam) masih sebesar F_night / F_* = 1.200 ppm. 1) Hitung amplitudo variasi fase A_phase = 3.000 - 1.200 = 1.800 ppm. 2) Hitung rasio kecerahan malam/siang = 1.200 / 3.000 = 0,40 (40%).</p>
<ul>
<li>Latihan meniru: Jika suatu planet terkunci pasang surut tidak punya redistribusi panas sama sekali (F_night &approx; 0) dan delta_occ = 2.500 ppm, berapakah amplitudo kurva fase A_phase?</li>
<li>Latihan mengubah: Apa arti fisis jika puncak kurva fase termal terjadi 2 jam sebelum waktu tengah okultasi sekunder?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas fotometri kurva fase transit dan okultasi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan geometri okultasi (11A-C) dengan dinamika sinyal pasang surut/elipsoidal pada validasi Bab 13.</p>
<p><strong>Sumber:</strong> Knutson et al. (2007), Nature 447, 183-186; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 61-62.</p>
</details>
<details>
<summary><h3>E. Memisahkan Albedo Geometris dan Emisi Termal</h3></summary>
<p><strong>Brief:</strong> Menjelaskan strategi pengamatan multi-panjang gelombang untuk memecah degenerasi pantulan vs emisi termal di pita optik.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung rasio kontribusi pantulan dan emisi termal pada pita optik guna menghindari kesalahan penafsiran albedo.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada Jupiter Panas ekstrem (T_p &gt; 2.000 K), ekor spektrum Planck sisi siang merembes hingga panjang gelombang optik</li>
<li>Jika emisi termal diabaikan, albedo geometris A_g akan diestimasi terlalu tinggi (overestimated)</li>
<li>Penggabungan okultasi optik (Kepler/TESS) dengan okultasi inframerah (Spitzer/JWST) memecahkan degenerasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Total kedalaman okultasi pada pita pengamatan lambda adalah jumlah dari komponen pantulan dan komponen termal: delta_occ,tot(lambda) = delta_occ,refl(lambda) + delta_occ,therm(lambda).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Persamaan gabungan okultasi: delta_occ,tot(lambda) = A_g (R_p / a)^2 + (R_p / R_*)^2 &times; [B_lambda(T_p) / B_lambda(T_*)].</li>
<li>Albedo geometris terkoreksi: A_g = [delta_occ,tot(lambda) - delta_occ,therm(lambda)] / (R_p / a)^2, dengan R_p / a &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misi Kepler mengukur okultasi total planet sangat panas di pita optik sebesar delta_occ,tot = 120 ppm. Planet punya (R_p / a)^2 = 4,0 &times; 10^-4 (400 ppm). Dari data inframerah, suhu sisi siang diketahui T_p = 2.400 K yang menyumbang ekor emisi termal di pita optik sebesar delta_occ,therm = 80 ppm. 1) Hitung komponen pantulan murni = 120 - 80 = 40 ppm.</p>
<ul>
<li>Latihan meniru: Jika delta_occ,tot = 90 ppm, (R_p / a)^2 = 300 ppm, dan kontribusi termal optik diketahui 30 ppm, berapakah albedo geometris sejati A_g?</li>
<li>Latihan mengubah: Mengapa masalah degenerasi pantulan dan emisi termal jauh lebih kuat pada bintang katai M daripada bintang tipe F pada suhu T_p sama?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas pemisahan dua komponen fluks okultasi; analisis spektrum emisi terperinci menjadi topik Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pemahaman sinyal okultasi Bab 11 sebelum membahas uji okultasi untuk eliminasi positif palsu pada Bab 13.</p>
<p><strong>Sumber:</strong> Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6; Demory et al. (2011), ApJ 735, L12.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Variasi Waktu Transit (TTV) dan Variasi Durasi Transit (TDV)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana penyimpangan dari ephemeris linear mengungkap keberadaan planet lain yang tidak bertransit maupun mengukur massa planet tanpa radial velocity.</p>
<details>
<summary><h3>A. Diagram O - C dan Pengukuran Penyimpangan Ephemeris</h3></summary>
<p><strong>Brief:</strong> Merumuskan diagram Observed minus Calculated (O - C) sebagai alat diagnostik utama dinamika sistem multi-planet.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung nilai O - C dari deret waktu transit terukur dan mengidentifikasi pola periodik vs tren sekuler.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam sistem dua benda murni, semua titik waktu tengah transit terletak pada garis lurus ephemeris linear</li>
<li>Diagram O - C memplot selisih antara waktu transit teramati dan prediksi model linear terbaik</li>
<li>Pola sinusoidal atau teratur pada O - C menandakan pertukaran energi dan momentum sudut dengan benda ketiga</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan t_obs[n] adalah waktu tengah transit teramati pada epoch ke-n, dan t_calc[n] = t_c[0] + nP_0 adalah prediksi ephemeris linear terbaik.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Residu waktu transit: (O - C)[n] = t_obs[n] - (t_c[0] + n &times; P_0).</li>
<li>Deteksi TTV signifikan statistik umumnya mensyaratkan chi-kuadrat reduksi model linear jauh melampaui 1 serta pola koheren.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet punya ephemeris linear t_c[0] = 100,000 hari dan P_0 = 5,000 hari. Pada epoch n = 1, 2, 3, 4, waktu teramati berturut-turut adalah 105,002; 110,010; 115,000; dan 119,990 hari. 1) Prediksi linearnya adalah 105,000; 110,000; 115,000; 120,000 hari. 2) Hitung (O - C) dalam hari: +0,002; +0,010; 0,000; -0,010 hari.</p>
<ul>
<li>Latihan meniru: Jika P_0 = 8,000 hari, t_c[0] = 50,000 hari, dan transit pada n = 5 teramati pada t_obs = 90,015 hari, hitung (O - C)[5] dalam menit.</li>
<li>Latihan mengubah: Mengapa tren kuadratik (parabola) pada diagram O - C dapat menjadi tanda peluruhan orbit pasang surut (orbital decay), bukan sekadar planet pengganggu?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas definisi dan interpretasi observasional O - C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alat diagnostik utama untuk sistem kompak TRAPPIST-1 pada Bab 15.</p>
<p><strong>Sumber:</strong> Agol et al. (2005), MNRAS 359, 567-579; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 70-72.</p>
</details>
<details>
<summary><h3>B. Mekanisme Perturbasi Non-Resonansi dan Skala Amplitudo</h3></summary>
<p><strong>Brief:</strong> Menjelaskan sumber TTV pada pasangan planet non-resonansi (efek konjungsi dan waktu tempuh cahaya).</p>
<h4>Tujuan</h4>
<p>Mampu menaksir orde amplitudo TTV non-resonansi dan membedakan penyebab gravitasi jarak dekat vs jarak jauh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ketika planet pengganggu berada di luar resonansi gerak rata-rata, gangguan gravitasi bersifat kecil dan berjangka pendek</li>
<li>Setiap kali dua planet berkonjungsi, tarik-menarik gravitasi mengubah periode sesaat secara kecil</li>
<li>Untuk planet pengganggu jauh yang mengorbit sangat lambat, efek Roemer gerak bintang mengorbit barisenter juga muncul</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan M_1 dan M_2 massa kedua planet, M_* &gt;&gt; M_1, M_2 massa bintang, P_1 &lt; P_2 periode orbit, serta Delta_a = a_2 - a_1 jarak pisah orbit.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Skala TTV non-resonansi orde pertama (Agol et al. 2005): delta t_TTV ~ P_1 &times; (M_2 / M_*) &times; (a_1 / Delta_a)^2.</li>
<li>Periode modulasi konjungsi (super-periode) jika dekat namun tidak terkunci resonansi: P_super = 1 / |j / P_2 - (j - 1) / P_1|.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Planet dalam bermassa M_1 berperiode P_1 = 5 hari = 7.200 menit pada a_1 = 0,05 AU diganggu oleh planet luar bermassa M_2 = 10^-4 M_* (~0,1 M_Jup) pada a_2 = 0,10 AU (jauh dari resonansi, Delta_a = 0,05 AU). 1) Hitung rasio (a_1 / Delta_a)^2 = (0,05 / 0,05)^2 = 1. 2) Estimasi skala TTV: delta t_TTV ~ 7.200 &times; 10^-4 &times; 1 = 0,72 menit (43 detik).</p>
<ul>
<li>Latihan meniru: Hitung skala TTV non-resonansi untuk P_1 = 10 hari, M_2 / M_* = 3 &times; 10^-5, dan a_1 / Delta_a = 2.</li>
<li>Latihan mengubah: Mengapa sinyal TTV non-resonansi biasanya terlalu kecil untuk diukur pada planet terestrial di sekitar bintang tipe G?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas skala estimasi analitik TTV non-resonansi.</p>
<h4>Keterkaitan</h4>
<p>Memberikan kontras langsung atas penguatan resonansi pada Subbab 12C.</p>
<p><strong>Sumber:</strong> Agol et al. (2005), MNRAS 359, 567-579; Holman &amp; Murray (2005), Science 307, 1288.</p>
</details>
<details>
<summary><h3>C. Penguatan Resonansi Gerak Rata-Rata (Agol et al. 2005)</h3></summary>
<p><strong>Brief:</strong> Menganalisis penguatan amplitudo TTV hingga puluhan menit atau jam ketika dua planet berada dekat atau di dalam resonansi gerak rata-rata.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung super-periode TTV dan memahami mengapa resonansi 2:1 atau 3:2 memungkinkan deteksi planet bermassa Bumi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dekat resonansi gerak rata-rata j : (j - 1), konjungsi terjadi berulang pada bujur orbit sama selama banyak orbit</li>
<li>Akumulasi koheren gangguan gravitasi memperbesar amplitudo TTV sebanding dengan P_1 &times; (M_2 / M_*) &times; (P_super / P_1)</li>
<li>Agol et al. (2005) menunjukkan penguatan ini cukup kuat untuk mendeteksi planet bermassa Bumi lewat waktu transit raksasa gas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua planet berperiode P_1 &lt; P_2 dekat resonansi orde pertama j : (j - 1) (misal 2:1 dengan j = 2, atau 3:2 dengan j = 3), selisih fraksional dari resonansi adalah Delta = (P_2 / P_1) &times; (j - 1) / j - 1 (|Delta| &lt;&lt; 1, Delta &ne; 0).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Super-periode TTV: P_super = P_2 / (j &times; |Delta|) = 1 / |j / P_2 - (j - 1) / P_1|.</li>
<li>Skala amplitudo TTV dekat resonansi (Agol et al. 2005): delta t_TTV ~ P_1 &times; (M_2 / M_*) / |Delta|.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet berperiode P_1 = 4,00 hari dan planet pengganggu bermassa Bumi (M_2 / M_* = 3 &times; 10^-6) berada dekat resonansi 2:1 (j = 2) dengan periode P_2 = 8,08 hari. 1) Hitung penyimpangan resonansi Delta = (8,08 / 4,00) &times; (1 / 2) - 1 = 1,01 - 1 = +0,01. 2) Hitung super-periode P_super = 8,08 / (2 &times; 0,01) = 404 hari.</p>
<ul>
<li>Latihan meniru: Hitung super-periode P_super untuk pasangan planet dekat resonansi 3:2 (j = 3) dengan P_1 = 6,00 hari dan P_2 = 9,18 hari.</li>
<li>Latihan mengubah: Mengapa sinyal TTV antara dua planet berpasangan selalu berlawanan fasa (anti-correlated: saat satu transit lebih cepat, pasangannya melambat)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas skala penguatan TTV resonansi secara analitik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mekanisme utama penimbangan massa ketujuh planet TRAPPIST-1 pada Bab 15.</p>
<p><strong>Sumber:</strong> Agol et al. (2005), MNRAS 359, 567-579; Lithwick, Xie &amp; Wu (2012), ApJ 761, 122.</p>
</details>
<details>
<summary><h3>D. Variasi Durasi Transit (TDV) dan Presesi Orbit</h3></summary>
<p><strong>Brief:</strong> Menjelaskan penyebab perubahan durasi transit T_tot dari waktu ke waktu serta perannya dalam mendeteksi inklinasi relatif dan eksobulan.</p>
<h4>Tujuan</h4>
<p>Mampu membedakan komponen TDV akibat perubahan kecepatan (TDV-V) dan perubahan parameter b (TDV-TIP) serta perannya pada presesi nodal/apsidal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TDV mengukur variasi lebar durasi transit delta T(n) = T_obs[n] - T_rata-rata</li>
<li>Presesi nodal akibat interaksi planet miring (atau bintang oblat) mengubah inklinasi i dan parameter b b secara sekuler</li>
<li>Pada kasus sistem planet-eksobulan, gerak refleks planet mengorbit barisenter planet-bulan memicu kombinasi TTV dan TDV berbeda fasa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan perubahan inklinasi Delta i dan kemiringan turunan dT/di, perubahan durasi bergantung pada b dan laju presesi d i / dt atau d omega / dt.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Laju perubahan durasi akibat pergeseran inklinasi (TDV-TIP): dT / dt &approx; (dT / db) &times; (a / R_*) &times; (-sin i) &times; (di / dt).</li>
<li>Untuk planet yang mengalami presesi apsidal (perubahan omega) pada orbit eksentrik, durasi berubah karena jarak r_tra = a(1 - e^2)/(1 + e sin omega) bergeser.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet berdurasi rata-rata T = 3,0 jam = 180 menit punya laju sensitivitas dT / db = -60 menit per satuan b (saat b mendekati tepi bintang). Akibat gangguan planet lain, parameter b bergeser sebesar Delta b = +0,05 dalam 3 tahun. 1) Hitung perubahan durasi Delta T &approx; -60 &times; (+0,05) = -3,0 menit.</p>
<ul>
<li>Latihan meniru: Jika sebuah planet pada orbit hampir sentral (b = 0,2) mengalami perubahan inklinasi hingga b menjadi 0,3 dalam 5 tahun, apakah durasi transitnya memendek atau memanjang?</li>
<li>Latihan mengubah: Bagaimana pola gabungan TTV dan TDV dapat membantu membedakan keberadaan planet pengganggu dari keberadaan eksobulan?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas mekanisme observasional TDV dan presesi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis waktu transit (12A-C) sebelum masuk ke validasi sinyal transit Bab 13.</p>
<p><strong>Sumber:</strong> Miralda-Escude (2002), ApJ 564, 1019; Kipping (2009), MNRAS 392, 181-189.</p>
</details>
<details>
<summary><h3>E. Inversi Konseptual TTV untuk Menimbang Massa Tanpa Radial Velocity</h3></summary>
<p><strong>Brief:</strong> Menjelaskan logika fisis penentuan massa planet dari sinyal TTV serta batasan degenerasi massa-eksentrisitas.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan alasan TTV memungkinkan pengukuran massa planet kecil pada bintang redup yang sulit dijangkau metode radial velocity.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Amplitudo TTV sebanding dengan massa planet pengganggu, bukan massa planet yang diamati langsung</li>
<li>Pada pasangan planet bertransit ganda (anti-correlated TTV), rasio amplitudo memberi rasio massa kedua planet</li>
<li>TTV sangat bernilai untuk bintang redup (Kepler) dan katai M di mana spektroskopi radial velocity butuh waktu teleskop amat besar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pasangan planet 1 dan 2 sama-sama bertransit dan saling berinteraksi dekat resonansi dengan amplitudo masing-masing A_TTV,1 dan A_TTV,2.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rasio amplitudo TTV dekat resonansi berbanding terbalik dengan rasio massa: A_TTV,1 / A_TTV,2 ~ (M_2 / M_1) &times; (P_1 / P_2) (dengan koreksi faktor dekat resonansi).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dua planet bertransit dekat resonansi 3:2 punya P_1 = 6 hari dan P_2 = 9 hari. Pengukuran menunjukkan amplitudo TTV Planet 1 adalah A_TTV,1 = 40 menit dan Planet 2 adalah A_TTV,2 = 10 menit. 1) Karena Planet 2 mengganggu Planet 1 empat kali lebih besar daripada sebaliknya, massa Planet 2 kira-kira 4 kali lebih masif (M_2 / M_1 ~ A_TTV,1 / A_TTV,2 = 40 / 10 = 4, sebelum faktor koreksi periode orde satu).</p>
<ul>
<li>Latihan meniru: Jika dalam pasangan resonansi dua planet bertransit, Planet A menunjukkan TTV 5 menit dan Planet B menunjukkan TTV 25 menit, planet manakah yang lebih masif secara kasar?</li>
<li>Latihan mengubah: Mengapa kurva TTV tunggal tanpa data okultasi atau RV sering mengalami degenerasi antara massa planet dan eksentrisitas bebas (free eccentricity)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas kerangka interpretasi inversi TTV secara konseptual.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung ke pemecahan massa ketujuh planet TRAPPIST-1 pada Bab 15.</p>
<p><strong>Sumber:</strong> Lithwick, Xie &amp; Wu (2012), ApJ 761, 122; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Eliminasi Positif Palsu dan Validasi Statistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas skenario astrofisika yang meniru sinyal transit planet (positif palsu) serta serangkaian uji diagnostik pada kurva dan piksel untuk memvalidasi kandidat planet.</p>
<details>
<summary><h3>A. Biner Gerhana (Eclipsing Binary) dan Biner Menyentuh (Grazing EB)</h3></summary>
<p><strong>Brief:</strong> Mengenali ciri khas kurva biner gerhana yang menyerupai transit planet raksasa.</p>
<h4>Tujuan</h4>
<p>Mampu membedakan profil kurva berbentuk huruf V dan kedalaman ganjil-genap pada biner gerhana dari transit planet sejati.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bintang biner berdiameter serupa memberi gerhana hingga 50% (berbentuk V jika grazing)</li>
<li>Perbedaan suhu efektif antar dua bintang memicu kedalaman primer dan sekunder yang tidak sama (odd-even mismatch)</li>
<li>Durasi ingress/egress biner grazing hampir menghabiskan seluruh durasi gerhana (tau / T_tot mendekati 0,5)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan delta_odd dan delta_even adalah kedalaman transit bernomor ganjil dan genap pada setengah periode uji P/2.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rasio kedalaman primer-sekunder (untuk dua bintang benda hitam): delta_1 / delta_2 &approx; (T_1 / T_2)^4 atau beda jelas atas 3 sigma.</li>
<li>Uji bentuk V (Seager &amp; Mallén-Ornelas): rasio T_full / T_tot &rarr; 0 dan b &gt; 1 - k menandakan grazing.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Suatu kandidat dengan P_uji = 2,0 hari punya kedalaman transit ganjil delta_odd = 1,20% dan genap delta_even = 0,85% dengan galat masing-masing 0,05%. 1) Hitung selisih = |1,20 - 0,85| = 0,35%. 2) Hitung galat gabungan sigma_diff = sqrt(0,05^2 + 0,05^2) = 0,071%. 3) Signifikansi = 0,35 / 0,071 = 4,9 sigma (&gt; 3 sigma).</p>
<ul>
<li>Latihan meniru: Jika delta_odd = 0,90% +- 0,04% dan delta_even = 0,72% +- 0,04%, berapa sigma perbedaan keduanya?</li>
<li>Latihan mengubah: Apakah setiap transit berbentuk V pasti adalah biner gerhana, atau bisakah planet sejati memberi kurva V?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas diagnosis kurva biner gerhana; konfirmasi massa lewat spektroskopi Doppler dibahas pada Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penyaring pertama sebelum menguji biner latar belakang pada Subbab 13B.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 64-66; Torres et al. (2011), ApJ 727, 24.</p>
</details>
<details>
<summary><h3>B. Biner Gerhana Latar Belakang (BEB) dan Pengenceran Fluks</h3></summary>
<p><strong>Brief:</strong> Menjelaskan bagaimana biner gerhana redup di latar belakang yang tercampur dalam bukaan piksel meniru transit planet.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung kedalaman semu biner latar belakang yang terencerkan oleh fluks bintang target yang terang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bukaan fotometri Kepler dan TESS menampung bintang latar belakang redup di dekat bintang target</li>
<li>Gerhana dalam (mis. 50%) pada bintang redup di latar belakang tampak dangkal (~0,5%) setelah tercampur fluks bintang utama</li>
<li>Kasus serupa terjadi pada sistem tiga bintang hierarkis (hierarchical triple)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan F_target &gt; 0 fluks bintang utama, F_BEB &gt; 0 fluks biner latar belakang dalam apertur (F_BEB &lt;&lt; F_target), dan delta_BEB kedalaman gerhana sejati BEB (0 &lt; delta_BEB &le; 1).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kedalaman teramati akibat pengenceran: delta_obs = delta_BEB &times; [F_BEB / (F_target + F_BEB)].</li>
<li>Dalam beda magnitudo Delta m = m_BEB - m_target &gt; 0: F_BEB / F_target = 10^(-0,4 &times; Delta m).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bintang target bermagnitudo V = 10 ditemani biner latar belakang bermagnitudo V = 15 (Delta m = 5) dalam satu apertur. BEB mengalami gerhana sejati delta_BEB = 0,40 (40%). 1) Hitung F_BEB / F_target = 10^(-0,4 &times; 5) = 10^-2 = 0,01. 2) Hitung delta_obs = 0,40 &times; (0,01 / 1,01) &approx; 0,00396 (0,40%).</p>
<ul>
<li>Latihan meniru: Hitung delta_obs jika BEB berjarak Delta m = 2,5 magnitudo lebih redup dari bintang target dan punya gerhana asli delta_BEB = 0,20.</li>
<li>Latihan mengubah: Mengapa ukuran piksel TESS yang besar (21 arcsec) membuat misi TESS lebih rentan atas kontaminasi BEB daripada Kepler (4 arcsec)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas efek pengenceran fluks BEB pada kedalaman transit.</p>
<h4>Keterkaitan</h4>
<p>Mendasari uji pergeseran sentroid piksel pada Subbab 13C.</p>
<p><strong>Sumber:</strong> Torres et al. (2011), ApJ 727, 24; Morton (2012), ApJ 761, 6.</p>
</details>
<details>
<summary><h3>C. Uji Pergeseran Sentroid Piksel (Centroid Shift Test)</h3></summary>
<p><strong>Brief:</strong> Menggunakan pergeseran pusat cahaya citra saat transit untuk membedakan planet pada bintang target dari BEB terpisah.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung pergeseran sentroid yang diharapkan dan menafsirkan ambang batas deteksi BEB.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Saat bintang utama meredup oleh planet, pusat cahaya di piksel tetap diam pada posisi bintang utama</li>
<li>Saat BEB pada sudut pisah theta meredup, kontribusi fluks BEB turun hingga pusat cahaya bergeser menjauhi BEB</li>
<li>Pergeseran sentroid terukur sebanding dengan jarak pisah theta dan kedalaman teramati delta_obs</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan theta &gt; 0 jarak sudut antara bintang target dan BEB (arcsec), serta delta_obs &gt; 0 kedalaman transit teramati.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Besar pergeseran sentroid saat gerhana BEB: Delta x_cent &approx; theta &times; delta_obs / (1 - delta_obs) &approx; theta &times; delta_obs (untuk delta_obs &lt;&lt; 1).</li>
<li>Jika terukur Delta x_cent &ne; 0 signifikan (&gt; 3 sigma_cent) selama transit, sumber peristiwa bukan bintang target.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah BEB terletak pada jarak sudut theta = 4,0 arcsec dari bintang target dan memberi transit terencerkan delta_obs = 0,005 (0,5%). 1) Hitung pergeseran sentroid Delta x_cent &approx; 4,0 &times; 0,005 = 0,020 arcsec = 20 miliarcsec (mas). 2) Karena ketelitian sentroid Kepler mencapai ~0,5 mas, sinyal 20 mas terdeteksi pada 40 sigma dan kandidat langsung gugur sebagai BEB.</p>
<ul>
<li>Latihan meniru: Hitung perkiraan Delta x_cent (dalam miliarcsec) jika BEB berada pada theta = 2,0 arcsec dengan kedalaman teramati delta_obs = 0,002.</li>
<li>Latihan mengubah: Kapan uji pergeseran sentroid gagal mendeteksi sistem biner kontaminan meskipun resolusi sentroidnya sangat tinggi?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip geometri pergeseran pusat cahaya.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi uji BEB (13B) dan menjadi saringan standar dalam pipeline Kepler (Bab 16).</p>
<p><strong>Sumber:</strong> Bryson et al. (2013), PASP 125, 889; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>D. Uji Okultasi Sekunder, Variasi Elipsoidal, dan Beaming</h3></summary>
<p><strong>Brief:</strong> Memanfaatkan sinyal di luar transit utama untuk memisahkan planet bermassa rendah dari pendamping bermassa bintang.</p>
<h4>Tujuan</h4>
<p>Mampu menafsirkan amplitudo variasi elipsoidal pasang surut untuk membedakan massa planet vs massa bintang/katai cokelat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bintang pendamping memancarkan cahaya sendiri hingga okultasi sekundernya di pita optik jauh lebih dalam daripada refleksi planet</li>
<li>Gaya pasang surut benda bermassa bintang meregangkan bintang utama menjadi elipsoid, memicu variasi fluks dua kali per orbit</li>
<li>Efek Doppler beaming memodulasi fluks satu kali per orbit sebanding dengan kecepatan radial bintang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan M_c massa benda pengiring, M_* &gt; 0 massa bintang utama, R_* &gt; 0 jari-jari bintang, a &gt; 0 jarak orbit, dan i inklinasi.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Skala amplitudo variasi elipsoidal (BEER/ellipsoidal): A_ellip ~ alpha_ellip &times; (M_c / M_*) &times; (R_* / a)^3 &times; sin^2(i), dengan alpha_ellip ~ 1-2.</li>
<li>Jika M_c bermassa bintang (~0,3 M_Sun), A_ellip bisa mencapai ratusan hingga ribuan ppm, jauh melampaui batas massa planet (~beberapa ppm).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah kandidat di orbit sangat rapat punya (R_* / a) = 0,25 dan alpha_ellip = 1,5, sin i &approx; 1. Bandingkan M_c = 1 M_Jup (10^-3 M_Sun) dengan biner M_c = 0,20 M_Sun pada bintang M_* = 1 M_Sun. 1) Hitung (R_* / a)^3 = 0,25^3 = 0,015625.</p>
<ul>
<li>Latihan meniru: Hitung skala A_ellip jika M_c / M_* = 0,10, R_* / a = 0,20, alpha_ellip = 1,5, dan sin i = 1.</li>
<li>Latihan mengubah: Mengapa variasi elipsoidal muncul dua kali dalam satu periode orbit (puncak di kuadratur fase 0,25 dan 0,75)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas diagnostik kurva fase untuk eliminasi positif palsu.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori kurva fase (Bab 11) dengan validasi kandidat Kepler dan TESS (Bab 16-17).</p>
<p><strong>Sumber:</strong> Mazeh &amp; Faigler (2010), A&amp;A 521, L59; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 61-62.</p>
</details>
<details>
<summary><h3>E. Validasi Statistik dan Peluang Positif Palsu (FPP)</h3></summary>
<p><strong>Brief:</strong> Memahami kerangka probabilistik (seperti BLENDER dan VESPA) untuk memvalidasi planet saat pengukuran massa RV sulit dilakukan.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung False Positive Probability (FPP) dari rasio prior dan likelihood skenario planet vs positif palsu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Banyak target Kepler terlalu redup untuk diukur massanya memakai spektroskopi radial velocity</li>
<li>Validasi statistik membandingkan peluang bentuk kurva dihasilkan oleh planet vs semua skenario BEB/triple</li>
<li>Kandidat umumnya dinyatakan tervalidasi jika FPP &lt; 1% (0,01)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan L_pl dan pi_pl adalah likelihood kurva serta peluang prior skenario planet, dan L_FP,k, pi_FP,k untuk skenario positif palsu ke-k.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Probabilitas Positif Palsu (Teorema Bayes): FPP = [sum_k (pi_FP,k &times; L_FP,k)] / [pi_pl &times; L_pl + sum_k (pi_FP,k &times; L_FP,k)].</li>
<li>Ambang standar validasi statistik (Morton 2012): FPP &lt; 0,01 (99% keyakinan skenario planet).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Evaluasi kurva dan citra tindak lanjut memberi bobot produk prior &times; likelihood untuk planet sebesar P_pl = 9,9 &times; 10^-3, sementara total bobot semua skenario BEB/triple yang tersisa adalah P_FP = 5,0 &times; 10^-5. 1) Hitung total bobot = 9,9 &times; 10^-3 + 5,0 &times; 10^-5 = 9,95 &times; 10^-3. 2) Hitung FPP = (5,0 &times; 10^-5) / (9,95 &times; 10^-3) = 0,00503 (0,50%).</p>
<ul>
<li>Latihan meniru: Jika P_pl = 4,0 &times; 10^-3 dan P_FP = 1,0 &times; 10^-4, hitung nilai FPP. Apakah kandidat memenuhi ambang &lt; 1%?</li>
<li>Latihan mengubah: Mengapa keberadaan dua atau lebih kandidat transit dalam satu bintang (multi-planet) secara drastis menurunkan nilai FPP mereka?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas kerangka logika FPP validasi statistik; detail simulasi populasi galaksi TRILEGAL tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan bagaimana ribuan planet Kepler divalidasi secara massal pada Bab 16.</p>
<p><strong>Sumber:</strong> Morton (2012), ApJ 761, 6; Lissauer et al. (2012), ApJ 750, 112.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Studi Kasus I: HD 209458 b (Tonggak Sejarah Metode Transit)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif eksoplanet bertransit pertama yang ditemukan (HD 209458 b), mulai dari geometri, presisi HST, fenomena inflasi jari-jari, hingga deteksi okultasi Spitzer.</p>
<details>
<summary><h3>A. Penemuan Transit Pertama dan Parameter Orbit Dasar</h3></summary>
<p><strong>Brief:</strong> Menelaah penemuan transit HD 209458 b pada 1999 oleh Charbonneau et al. dan Henry et al.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung parameter dasar transit HD 209458 b dari data bintang dan periode orbitnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>HD 209458 b awalnya ditemukan lewat radial velocity sebelum diamati bertransit pada 1999</li>
<li>Mengorbit bintang tipe G0V (R_* = 1,155 R_Sun, M_* = 1,12 M_Sun) setiap P = 3,5247 hari</li>
<li>Menjadi bukti langsung pertama bahwa eksoplanet di sekitar bintang tipe G benar-benar adalah bola gas berwujud fisik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Data acuan HD 209458: R_* = 1,155 R_Sun = 8,04 &times; 10^8 m, P = 3,5247 hari, a / R_* = 8,76, dan sudut inklinasi i = 86,71 derajat.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Parameter dampak transit: b = (a / R_*) &times; cos(i), dengan a / R_* &gt; 1.</li>
<li>Kedalaman transit geometris: delta = (R_p / R_*)^2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari fitting presisi HD 209458 b diketahui a / R_* = 8,76 dan i = 86,71 derajat (cos 86,71 = 0,05739). 1) Hitung parameter b b = 8,76 &times; 0,05739 = 0,503. 2) Dengan kedalaman fluks terukur sekitar delta = 0,0146 (1,46%), rasio jari-jari k = sqrt(0,0146) = 0,1208.</p>
<ul>
<li>Latihan meniru: Dengan memakai a / R_* = 8,76 dan P = 3,5247 hari pada orbit lingkaran (b = 0,503, k = 0,121), perkirakan durasi total transit T_tot (dalam jam) memakai rumus Bab 4.</li>
<li>Latihan mengubah: Mengapa penemuan transit HD 209458 b sangat penting secara historis untuk menyingkirkan keraguan bahwa sinyal kecepatan radial hanyalah bintang berorbit miring?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas analisis kurva transit HD 209458 b; kurva kecepatan radial penemuannya adalah ranah Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung persamaan geometri Bab 2-4 pada objek nyata bersejarah.</p>
<p><strong>Sumber:</strong> Charbonneau et al. (2000), ApJ 529, L45; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-77.</p>
</details>
<details>
<summary><h3>B. Presisi Kurva Cahaya Hubble Space Telescope (Brown et al. 2001)</h3></summary>
<p><strong>Brief:</strong> Mengkaji lompatan presisi fotometri ruang angkasa HST pada HD 209458 b yang mengungkap efek limb darkening.</p>
<h4>Tujuan</h4>
<p>Mampu membandingkan pencapaian SNR pengamatan darat awal atas kurva HST STIS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengamatan darat Charbonneau et al. (2000) berpresisi ~1.500 ppm per titik, cukup untuk mendeteksi transit 1,5%</li>
<li>Pengamatan ruang angkasa HST/STIS oleh Brown et al. (2001) mencapai presisi ~110 ppm per 80 detik</li>
<li>Kurva HST menunjukkan lengkungan dasar U yang mulus akibat limb darkening bintang G0V serta bebas efek atmosfer Bumi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan sigma_ground = 1.500 ppm dan sigma_HST = 110 ppm untuk kedalaman transit delta = 14.600 ppm (1,46%) dengan N_in = 130 titik pada durasi T_tot ~ 3,0 jam.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>SNR transit tunggal pada HST: SNR_1,HST = (delta / sigma_HST) &times; sqrt(N_in).</li>
<li>Presisi penentuan rasio k berbanding lurus dengan sigma_delta / (2 delta).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kurva HST Brown et al. (2001), delta = 14.600 ppm, sigma_HST = 110 ppm, dan N_in = 130 titik dalam satu transit. 1) Hitung rasio delta / sigma_HST = 14.600 / 110 = 132,7. 2) Hitung sqrt(130) = 11,40.</p>
<ul>
<li>Latihan meniru: Hitung perkiraan galat fraksional jari-jari sigma_k / k jika galat kedalaman gabungan adalah sigma_delta = 10 ppm pada delta = 14.600 ppm.</li>
<li>Latihan mengubah: Mengapa presisi HST mampu memisahkan pengaruh parameter b b dan koefisien limb darkening (u_1, u_2) pada HD 209458 b?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas hasil analisis kurva transit HST; kalibrasi spektrograf STIS berada di ranah instrumentasi.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan penerapan langsung teori limb darkening (Bab 6) dan SNR (Bab 8) pada data ruang angkasa.</p>
<p><strong>Sumber:</strong> Brown et al. (2001), ApJ 552, 699; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>C. Anomali Inflasi Jari-Jari Jupiter Panas</h3></summary>
<p><strong>Brief:</strong> Menganalisis temuan bahwa HD 209458 b punya jari-jari ~1,35-1,38 R_Jup meskipun massanya hanya 0,69 M_Jup.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung densitas rata-rata HD 209458 b dan menjelaskan mengapa ukuran fisiknya jauh lebih besar dari model pendinginan standar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Massa HD 209458 b adalah 0,69 M_Jup (lebih ringan dari Saturnus-Jupiter), namun jari-jarinya 1,35 R_Jup</li>
<li>Densitas rata-ratanya hanya ~0,37 g/cm^3, jauh lebih rendah dari Jupiter (1,33 g/cm^3) maupun air</li>
<li>Menunjukkan perlunya sumber pemanas internal atau penghambatan pendinginan akibat iradiasi bintang ekstrem</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan massa planet M_p = 0,69 M_Jup = 1,31 &times; 10^27 kg dan jari-jari R_p = 1,35 R_Jup = 9,65 &times; 10^7 m (asumsi bola sempurna).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Densitas rata-rata planet: rho_p = 3 M_p / (4 pi R_p^3), dengan R_p &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hitung densitas rata-rata HD 209458 b. 1) Hitung volume V_p = (4/3) pi (9,65 &times; 10^7)^3 = 3,76 &times; 10^24 m^3. 2) Hitung rho_p = (1,31 &times; 10^27 kg) / (3,76 &times; 10^24 m^3) = 348 kg/m^3 = 0,348 g/cm^3.</p>
<ul>
<li>Latihan meniru: Jika HD 209458 b punya jari-jari teoretis tanpa inflasi R_p = 1,05 R_Jup (7,51 &times; 10^7 m) dengan massa tetap 0,69 M_Jup, berapa seharusnya densitasnya?</li>
<li>Latihan mengubah: Mengapa tanpa penggabungan kedalaman transit (R_p) dan data massa, kita tidak akan pernah menyadari fenomena inflasi Jupiter Panas?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas implikasi ukuran transit pada densitas planet.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan nilai sinergi transit dengan parameter massa dalam memetakan struktur planet.</p>
<p><strong>Sumber:</strong> Charbonneau et al. (2000), ApJ 529, L45; Guillot (2005), AREPS 33, 493.</p>
</details>
<details>
<summary><h3>D. Deteksi Okultasi Sekunder Inframerah oleh Spitzer</h3></summary>
<p><strong>Brief:</strong> Menelaah deteksi langsung emisi termal pertama dari eksoplanet lewat okultasi sekunder HD 209458 b pada 24 mikron.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung kedalaman okultasi Spitzer 24 mikron dan menaksir suhu kecerahan sisi siang planet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada 2005, Deming et al. mengamati hilangnya cahaya termal HD 209458 b saat masuk ke belakang bintang memakai Spitzer MIPS 24 mikron</li>
<li>Kedalaman okultasi yang terukur sebesar 0,26% +- 0,046% (2.600 ppm)</li>
<li>Pengukuran waktu tengah okultasi juga mengonfirmasi orbit hampir lingkaran (e cos omega ~ 0)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada 24 mikron (limit Rayleigh-Jeans), T_* = 6.070 K, k^2 = 0,0146, dan kedalaman okultasi terukur delta_occ = 0,0026.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Perkiraan suhu kecerahan Rayleigh-Jeans: T_p &approx; T_* &times; (delta_occ / k^2), dengan k^2 &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gunakan data Spitzer 24 mikron HD 209458 b: delta_occ = 0,0026, k^2 = 0,0146, dan T_* = 6.070 K. 1) Hitung rasio delta_occ / k^2 = 0,0026 / 0,0146 = 0,178. 2) Hitung T_p &approx; 6.070 &times; 0,178 = 1.081 K (hasil eksak dengan koreksi kurva Planck penuh sekitar ~1.130 K).</p>
<ul>
<li>Latihan meniru: Hitung perkiraan suhu kecerahan T_p jika pada lambda inframerah jauh lain terukur delta_occ = 0,0032 dengan k^2 = 0,0146 dan T_* = 6.070 K.</li>
<li>Latihan mengubah: Mengapa penentuan e cos omega &approx; 0 pada HD 209458 b penting untuk menguji teori pemanasan pasang surut penyebab inflasi jari-jari?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas pengukuran okultasi sekunder HD 209458 b.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung persamaan Bab 11 pada salah satu penemuan paling terkenal era Spitzer.</p>
<p><strong>Sumber:</strong> Deming et al. (2005), Nature 434, 740-743; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 61-62.</p>
</details>
<details>
<summary><h3>E. Peran HD 209458 b sebagai Laboratorium Kalibrasi Metode Transit</h3></summary>
<p><strong>Brief:</strong> Merangkum kontribusi HD 209458 b dalam memvalidasi teknik pemodelan transit modern dan spektroskopi transmisi.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan bagaimana HD 209458 b menjadi tolok ukur (benchmark) untuk limb darkening, penentuan rho_*, dan atmosfer.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bintang induknya terang (V = 7,65) hingga memungkinkan SNR tertinggi untuk menguji model Mandel-Agol dan Kipping</li>
<li>Menjadi planet pertama yang berhasil diukur atmosfernya lewat perbedaan kedalaman transit antar panjang gelombang (spektroskopi transmisi)</li>
<li>Menunjukkan keselarasan antara densitas bintang dari transit (rho_*) dan dari asteroseismologi/evolusi bintang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecerahan tampak bintang V = 7,65 memberi fluks foton tinggi hingga batas derau foton (photon noise) sangat rendah.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rasio kedalaman multi-panjang gelombang: Delta delta = 2 N_H &times; delta &times; (H / R_p), sebagaimana diperkenalkan pada Bab 3.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Atmosfer HD 209458 b punya suhu T_eq ~ 1.450 K, gravitasi permukaan g ~ 9,3 m/s^2, dan massa molekul rata-rata H_2 (mu = 2,3 u). 1) Hitung skala tinggi H = (k_B T) / (mu m_H g) = (1,38 &times; 10^-23 &times; 1.450) / (2,3 &times; 1,67 &times; 10^-27 &times; 9,3) &approx; 560 km. 2) Dengan R_p = 96.500 km dan delta = 1,46%, untuk N_H = 3 skala tinggi serapan, sinyal atmosfernya adalah Delta delta = 2 &times; 3 &times; 14.600 ppm &times; (560 / 96.500) &approx; 508 ppm!</p>
<ul>
<li>Latihan meniru: Hitung sinyal transmisi Delta delta (dalam ppm) untuk 4 skala tinggi (N_H = 4) jika H / R_p = 0,006 dan delta = 15.000 ppm.</li>
<li>Latihan mengubah: Mengapa planet di sekitar bintang seterang HD 209458 (V = 7,65) jauh lebih unggul sebagai target karakterisasi atmosfer daripada planet Kepler yang rata-rata mengorbit bintang V = 13-15?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas peran kalibrasi HD 209458 b dalam transit.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan tonggak sejarah Jupiter Panas terang (Bab 14) dengan lompatan ke katai ultra-dingin TRAPPIST-1 (Bab 15).</p>
<p><strong>Sumber:</strong> Charbonneau et al. (2002), ApJ 568, 377; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus II: Sistem Kompak TRAPPIST-1</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sistem tujuh planet seukuran Bumi di sekitar katai ultra-dingin TRAPPIST-1 sebagai contoh puncak keunggulan bintang kecil, rantai resonansi, dan penimbangan massa lewat TTV.</p>
<details>
<summary><h3>A. Karakteristik Bintang Katai Ultra-Dingin TRAPPIST-1</h3></summary>
<p><strong>Brief:</strong> Menganalisis sifat ekstrem bintang TRAPPIST-1 (M8V) dan dampaknya atas geometri serta kedalaman transit.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung kedalaman transit planet seukuran Bumi di depan TRAPPIST-1 dan membandingkannya dengan Matahari.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TRAPPIST-1 adalah katai merah ultra-dingin (M8V) berjarak ~12,5 pc dengan jari-jari hanya R_* = 0,1192 R_Sun</li>
<li>Ukurannya hampir sebanding dengan planet Jupiter (~1,16 R_Jup), bukan Matahari</li>
<li>Massanya hanya M_* = 0,0898 M_Sun dengan suhu efektif T_* ~ 2.566 K</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter bintang TRAPPIST-1 (Agol et al. 2021): R_* = 0,1192 R_Sun = 13,0 R_Earth, M_* = 0,0898 M_Sun.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kedalaman transit di TRAPPIST-1: delta = (R_p / 13,0 R_Earth)^2, dengan R_p dalam R_Earth.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet tepat seukuran Bumi (R_p = 1,00 R_Earth) bertransit di depan TRAPPIST-1 (R_* = 13,0 R_Earth). 1) Hitung rasio k = 1,00 / 13,0 = 0,0769. 2) Hitung kedalaman transit delta = 0,0769^2 = 0,00592 = 0,59% (5.920 ppm).</p>
<ul>
<li>Latihan meniru: Hitung kedalaman transit (dalam %) untuk planet TRAPPIST-1 b yang berjari-jari R_p = 1,116 R_Earth di depan R_* = 13,0 R_Earth.</li>
<li>Latihan mengubah: Mengapa bintang sekecil TRAPPIST-1 punya suhu efektif rendah (~2.566 K) hingga zona laik huninya berada sangat dekat dengan bintang?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas parameter bintang TRAPPIST-1 dalam konteks transit.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan realisasi nyata keuntungan bintang katai M dari Bab 10.</p>
<p><strong>Sumber:</strong> Gillon et al. (2017), Nature 542, 456-460; Agol et al. (2021), PSJ 2, 1.</p>
</details>
<details>
<summary><h3>B. Arsitektur Tujuh Planet Bertransit dan Zona Laik Huni</h3></summary>
<p><strong>Brief:</strong> Memetakan konfigurasi tujuh planet berbatu (b hingga h) dalam sistem sangat kompak dengan koplanaritas tinggi.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung peluang transit relatif planet-planet TRAPPIST-1 serta memahami kepadatan sistem yang amat koplanar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ketujuh planet (b, c, d, e, f, g, h) punya jari-jari antara 0,76 hingga 1,13 R_Earth</li>
<li>Periode orbitnya berkisar dari 1,51 hari (b) hingga 18,77 hari (h), seluruhnya muat jauh di dalam orbit Merkurius</li>
<li>Inklinasi ketujuhnya berada di kisaran 89,4 hingga 89,9 derajat, menandakan piringan protoplanet yang datar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Data acuan TRAPPIST-1 e (zona laik huni): P = 6,101 hari, a / R_* = 52,2, R_p = 0,920 R_Earth.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Probabilitas transit geometris planet individu: p_tra &approx; R_* / a.</li>
<li>Jika ketujuhnya tidak koplanar (orientasi saling bebas), peluang gabungan tujuh planet bertransit bersamaan akan mendekati nol (hasil kali p_tra,j).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hitung peluang transit geometris untuk planet terjauh TRAPPIST-1 h (a / R_* &approx; 111) dan planet terdekat TRAPPIST-1 b (a / R_* &approx; 20,8). 1) Untuk planet b, p_tra,b &approx; 1 / 20,8 = 4,81%. 2) Untuk planet h, p_tra,h &approx; 1 / 111 = 0,90%.</p>
<ul>
<li>Latihan meniru: Hitung peluang transit geometris TRAPPIST-1 e jika diketahui a / R_* = 52,2.</li>
<li>Latihan mengubah: Mengapa planet TRAPPIST-1 d, e, f, dan g menerima fluks radiasi yang setara dengan Venus, Bumi, dan Mars meskipun periode orbitnya hanya 4 hingga 12 hari?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur transit tujuh planet TRAPPIST-1.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep peluang geometri (Bab 7) pada sistem multi-planet nyata.</p>
<p><strong>Sumber:</strong> Gillon et al. (2017), Nature 542, 456-460; Luger et al. (2017), Nature Astronomy 1, 0129.</p>
</details>
<details>
<summary><h3>C. Rantai Resonansi Gerak Rata-Rata dan Sinyal TTV Kuat</h3></summary>
<p><strong>Brief:</strong> Menganalisis bagaimana rasio periode ketujuh planet TRAPPIST-1 membentuk rantai resonansi terpanjang yang pernah ditemukan.</p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi rasio resonansi antar pasangan planet berdekatan dan menghitung deviasi dari resonansi eksak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rasio periode antar planet berurutan mendekati pecahan bilangan bulat sederhana: 8:5, 5:3, 3:2, 3:2, 4:3, dan 3:2</li>
<li>Konfigurasi rantai Laplace tiga-benda menjaga kestabilan sistem kompak dalam skala waktu miliaran tahun</li>
<li>Kedekatan dengan resonansi memberi sinyal TTV besar mencapai puluhan menit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Periode acuan (hari): P_b = 1,511; P_c = 2,422; P_d = 4,049; P_e = 6,101; P_f = 9,207; P_g = 12,353; P_h = 18,768.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rasio periode pasangan berurutan: r_jk = P_(j+1) / P_j.</li>
<li>Hubungan frekuensi Laplace tiga-benda berurutan: p / P_1 - (p + q) / P_2 + q / P_3 &approx; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Periksa pasangan TRAPPIST-1 e (P_e = 6,101 hari) dan TRAPPIST-1 f (P_f = 9,207 hari) yang berada dekat resonansi 3:2 (nilai rasio eksak = 1,500). 1) Hitung rasio periode terukur P_f / P_e = 9,207 / 6,101 = 1,5091. 2) Hitung penyimpangan fraksional dari 3:2: Delta = (1,5091 / 1,500) - 1 = +0,0061 (+0,61%).</p>
<ul>
<li>Latihan meniru: Hitung rasio periode P_h / P_g dan penyimpangan fraksionalnya dari resonansi 3:2 (P_g = 12,353 hari; P_h = 18,768 hari).</li>
<li>Latihan mengubah: Mengapa rantai resonansi TRAPPIST-1 menjadi petunjuk kuat bahwa ketujuh planet mengalami migrasi orbit masuk secara halus di piringan gas purba?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas pengamatan rasio resonansi dan TTV TRAPPIST-1.</p>
<h4>Keterkaitan</h4>
<p>Merupakan contoh alamiah terbaik untuk teori penguatan TTV resonansi dari Bab 12.</p>
<p><strong>Sumber:</strong> Luger et al. (2017), Nature Astronomy 1, 0129; Agol et al. (2021), PSJ 2, 1.</p>
</details>
<details>
<summary><h3>D. Penentuan Massa dan Densitas Ketujuh Planet via TTV</h3></summary>
<p><strong>Brief:</strong> Menjelaskan keberhasilan penimbangan massa ketujuh planet TRAPPIST-1 dengan ketelitian beberapa persen murni dari waktu transit.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung densitas planet TRAPPIST-1 dari radius transit dan massa TTV serta menafsirkannya secara komposisional.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TRAPPIST-1 sangat redup di pita optik (V = 18,8), membuat pengukuran massa via radial velocity sangat sulit</li>
<li>Pemantauan intensif ratusan transit dengan Spitzer, Kepler/K2, dan darat berhasil mengunci massa via TTV dengan presisi ~3-5%</li>
<li>Hasilnya membuktikan ketujuhnya berbatu dan berpotensi kaya volatil/air dibandingkan komposisi murni besi-silikat Bumi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk TRAPPIST-1 e (Agol et al. 2021): M_p = 0,692 M_Earth dan R_p = 0,920 R_Earth (rho_Earth = 5,51 g/cm^3).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Densitas relatif atas Bumi: rho_p / rho_Earth = (M_p / M_Earth) / (R_p / R_Earth)^3, dengan R_p &gt; 0.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hitung densitas TRAPPIST-1 e. 1) Hitung (R_p / R_Earth)^3 = 0,920^3 = 0,7787. 2) Hitung rasio densitas rho_e / rho_Earth = 0,692 / 0,7787 = 0,889. 3) Kalikan dengan rho_Earth = 5,51 g/cm^3 &rarr; rho_e = 0,889 &times; 5,51 = 4,90 g/cm^3. Nilai ini konsisten dengan komposisi batuan silikat-besi mirip Bumi.</p>
<ul>
<li>Latihan meniru: Hitung densitas TRAPPIST-1 f jika M_p = 1,039 M_Earth dan R_p = 1,045 R_Earth (gunakan rho_Earth = 5,51 g/cm^3).</li>
<li>Latihan mengubah: Mengapa densitas tanpa koreksi kompresi tekanan gravitasi internal tidak bisa langsung disamakan dengan rasio massa besi/batu/air?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas penentuan densitas dari gabungan transit dan TTV.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan tujuan inversi TTV Bab 12 secara konkret dan menjadi dasar studi atmosfer JWST (Buku 21).</p>
<p><strong>Sumber:</strong> Agol et al. (2021), PSJ 2, 1; Grimm et al. (2018), A&amp;A 613, A68.</p>
</details>
<details>
<summary><h3>E. Skala Durasi Transit dan Tantangan Aktivitas Katai M</h3></summary>
<p><strong>Brief:</strong> Menjelaskan pendeknya durasi transit pada sistem TRAPPIST-1 serta efek gangguan aktivitas bintang dan suar (flares).</p>
<h4>Tujuan</h4>
<p>Mampu menghitung durasi transit khas sistem TRAPPIST-1 dan memahami kebutuhan waktu paparan singkat (short cadence).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Karena R_* kecil dan P pendek, durasi transit planet TRAPPIST-1 hanya berkisar 36 hingga 76 menit</li>
<li>Durasi ingress/egress hanya berlangsung ~3-6 menit hingga membutuhkan pencuplikan ~1-2 menit agar tidak kabur</li>
<li>Katai M8V sering melepaskan suar energi tinggi dan punya bintik gelap yang dapat membiaskan kedalaman transit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk TRAPPIST-1 b: P = 1,511 hari = 2.176 menit, a / R_* = 20,8, dan b &approx; 0,10.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Pendekatan durasi sentral: T_tot &approx; (P / pi) &times; (R_* / a) &times; sqrt(1 - b^2), dengan a / R_* &gt; 1.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hitung durasi transit TRAPPIST-1 b. 1) Hitung faktor sqrt(1 - 0,10^2) = 0,995. 2) Hitung T_tot &approx; (2.176 / pi) &times; (1 / 20,8) &times; 0,995 = 692,6 &times; 0,04808 &times; 0,995 = 33,1 menit (nilai presisi pengamatan ~36,1 menit setelah menyertakan suku 1 + k).</p>
<ul>
<li>Latihan meniru: Hitung perkiraan durasi transit sentral (b = 0) untuk TRAPPIST-1 e dengan P = 6,101 hari dan a / R_* = 52,2.</li>
<li>Latihan mengubah: Bagaimana efek transit light source (TLSE) dari bintik bintang TRAPPIST-1 memengaruhi pengukuran kedalaman transit antar panjang gelombang?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas skala durasi dan tantangan aktivitas pada kurva TRAPPIST-1.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan efek cadence smearing (Bab 8) dan bias bintik bintang (Bab 10) dengan observasi katai M nyata.</p>
<p><strong>Sumber:</strong> Gillon et al. (2017), Nature 542, 456-460; Rackham, Apai &amp; Giampapa (2018), ApJ 853, 122.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Warisan Misi Kepler (2009-2018) dalam Teknik Transit</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana misi Kepler dan perpanjangannya (K2) mengubah transit dari penemuan kasus langka menjadi ilmu statistik populasi eksoplanet berpresisi puluhan ppm.</p>
<details>
<summary><h3>A. Desain Bidang Pandang Tetap dan Presisi ~20-30 ppm</h3></summary>
<p><strong>Brief:</strong> Menjelaskan konsep desain survei Kepler yang memantau terus-menerus ~150.000 bintang di rasi Cygnus-Lyra.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah titik data serta pencapaian presisi fotometrik gabungan Kepler dalam mendeteksi analog Bumi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepler dirancang khusus untuk mengukur frekuensi planet seukuran Bumi di zona laik huni bintang tipe G</li>
<li>Menggunakan teleskop Schmidt 0,95 m yang menatap satu bidang langit seluas 115 derajat persegi selama 4 tahun</li>
<li>Presisi fotometrik diferensial mencapai ~20-30 ppm pada rentang waktu 6,5 jam untuk bintang V = 12</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan sigma_6.5h adalah derau Combined Differential Photometric Precision (CDPP) pada skala 6,5 jam, dan N_tr jumlah transit selama 4 tahun misi utama.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>SNR gabungan untuk transit berdurasi T &approx; 6,5 jam: SNR_tot &approx; (delta / sigma_6.5h) &times; sqrt(N_tr).</li>
<li>Untuk analog Bumi (delta = 84 ppm) dan N_tr = 4 transit dalam 4 tahun, SNR_tot = (84 / sigma_6.5h) &times; 2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah bintang tipe G V = 12 punya CDPP Kepler sebesar sigma_6.5h = 20 ppm. Planet seukuran Bumi (delta = 84 ppm) punya periode P = 1 tahun (berdurasi ~13 jam atau ~2 kali 6,5 jam, hingga derau per transit penuh sigma_13h = 20 / sqrt(2) = 14,14 ppm) dan mengalami N_tr = 4 transit selama 4 tahun. 1) SNR_1 = 84 / 14,14 = 5,94.</p>
<ul>
<li>Latihan meniru: Jika sebuah bintang lebih redup punya sigma_6.5h = 40 ppm dan planet berdurasi 6,5 jam punya kedalaman 120 ppm sebanyak 4 transit, berapa SNR_tot?</li>
<li>Latihan mengubah: Mengapa Kepler memilih mengorbankan kecerahan bintang target (memantau bintang redup V = 12-16) demi mendapatkan 150.000 bintang dalam satu bidang pandang?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas desain dan kapasitas deteksi transit misi Kepler.</p>
<h4>Keterkaitan</h4>
<p>Menjadi tolok ukur langsung yang akan dibanding survei seluruh langit TESS pada Bab 17.</p>
<p><strong>Sumber:</strong> Borucki et al. (2010), Science 327, 977-980; Koch et al. (2010), ApJ 713, L79.</p>
</details>
<details>
<summary><h3>B. Mode Long Cadence (29,4 menit) versus Short Cadence (1 menit)</h3></summary>
<p><strong>Brief:</strong> Membandingkan trade-off antara penghematan bandwidth telemetri dan resolusi waktu kurva cahaya.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah titik data dan dampak pengaburan ingress pada mode Long Cadence vs Short Cadence.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan memori dan telemetri membatasi jumlah target yang bisa dikirim tiap menit</li>
<li>Mayoritas (~150.000) bintang diamati dalam mode Long Cadence 29,4 menit (30 menit)</li>
<li>Hanya ~512 target terpilih yang dapat diamati dalam mode Short Cadence ~58,8 detik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam mode Long Cadence (LC), t_exp,LC = 29,42 menit; dalam Short Cadence (SC), t_exp,SC = 58,85 detik.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rasio jumlah titik per transit: N_SC / N_LC = t_exp,LC / t_exp,SC = 30.</li>
<li>Dampak pada waktu ingress tau: jika tau &lt; 29,4 menit, data LC harus dimodelkan dengan oversampling numerik (Bab 8D).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah planet Super-Bumi mengorbit bintang katai K selama T_tot = 2,0 jam = 120 menit dengan durasi ingress tau = 6 menit. 1) Dalam mode Long Cadence (29,4 menit), transit hanya tercakup oleh 120 / 29,4 &approx; 4 titik data, dan informasi tau = 6 menit sepenuhnya lebur dalam satu titik paparan. 2) Dalam mode Short Cadence (1 menit), tersedia 120 titik dan durasi ingress teresolusi oleh 6 titik, memungkinkan pengukuran b dan TTV yang tajam.</p>
<ul>
<li>Latihan meniru: Berapa banyak titik data yang diperoleh di dalam satu transit berdurasi 3,5 jam pada mode Long Cadence Kepler?</li>
<li>Latihan mengubah: Mengapa Kepler tetap memakai Long Cadence sebagai mode default meskipun mengaburkan waktu ingress planet kecil?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas dampak mode pencuplikan Kepler pada pemodelan transit.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung teori cadence smearing dari Bab 8D ke data misi nyata.</p>
<p><strong>Sumber:</strong> Gilliland et al. (2010), ApJ 713, L160; Kipping (2010), MNRAS 408, 1758.</p>
</details>
<details>
<summary><h3>C. Penemuan Sistem Multi-Planet Kompak dan Validasi KOI</h3></summary>
<p><strong>Brief:</strong> Menganalisis temuan sistem multi-planet rapat oleh Kepler dan efisiensi validasinya.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan konsep Kepler Object of Interest (KOI) serta mengapa sistem multi-kandidat hampir bebas positif palsu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepler menemukan ratusan sistem yang punya 2 hingga 6 planet bertransit sekaligus (seperti Kepler-11)</li>
<li>Sinyal periodik yang lolos uji ambang MES &ge; 7,1 disebut Threshold Crossing Event (TCE) lalu disaring menjadi KOI</li>
<li>Lissauer et al. (2012) membuktikan bahwa peluang dua BEB kebetulan jatuh pada bintang sama amat sangat kecil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan P_FP,1 adalah peluang positif palsu kandidat tunggal (~5-10% di sampel KOI). Untuk dua kandidat independen pada satu bintang, peluang keduanya BEB jauh lebih kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Peningkatan keandalan pada sistem multi-kandidat: FPP_multi &lt;&lt; FPP_single (biasanya &lt; 1% secara alami).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika peluang acak suatu bintang punya satu skenario BEB di latar belakang adalah p_BEB = 0,05, maka peluang secara kebetulan dua BEB tak berhubungan berada pada piksel bintang sama untuk meniru sistem dua-planet adalah p_BEB^2 = 0,05^2 = 0,0025 (0,25%). Setelah menyertakan uji sentroid, keandalan sistem multi-kandidat melampaui 99%.</p>
<ul>
<li>Latihan meniru: Jika peluang positif palsu untuk sinyal tunggal adalah 0,08, berapa perkiraan peluang kebetulan tiga sinyal terpisah pada satu bintang semuanya adalah positif palsu independen?</li>
<li>Latihan mengubah: Bagaimana transisi dari misi Kepler utama ke misi K2 (setelah dua reaction wheel rusak) memengaruhi kemampuan menemukan planet periode panjang?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas alur klasifikasi TCE/KOI dan statistik multi-planet.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori validasi FPP (Bab 13) dengan hasil katalog terbesar pada Subbab 16E.</p>
<p><strong>Sumber:</strong> Lissauer et al. (2011), Nature 470, 53; Lissauer et al. (2012), ApJ 750, 112.</p>
</details>
<details>
<summary><h3>D. Koreksi Sistematik Instrumen dan Detrending Kurva Cahaya</h3></summary>
<p><strong>Brief:</strong> Memahami sumber sistematik kurva Kepler pada level konsep (PDC-MAP) tanpa masuk ke reduksi CCD.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan perbedaan fluks mentah (SAP) dan fluks terkoreksi sistematik (PDC) serta risiko over-fitting transit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Variasi termal fokus teleskop, pergeseran posisi bintang antar piksel, dan rotasi kuartalan memicu tren fluks jangka panjang</li>
<li>Pipeline Presearch Data Conditioning (PDC) membuang tren umum bersama (cotrending basis vectors) antar bintang di bidang sama</li>
<li>Proses detrending harus menjaga sinyal transit tajam berdurasi beberapa jam agar kedalaman delta tidak ikut terpotong</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan fluks mentah SAP(t) dan basis vektor sistematik V_k(t), fluks bersih diperoleh lewat pemisahan komponen bersama instrumen.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Model konseptual fluks terkoreksi: F_PDC(t) = F_SAP(t) - sum_k c_k V_k(t) (disaring oleh prioritas variasi bintang).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Suatu kurva mengalami pergeseran termal lambat sebesar +1.000 ppm selama 10 hari, sementara transit planet berlangsung selama 4 jam dengan kedalaman 200 ppm. 1) Karena skala waktu tren instrumen (240 jam) jauh lebih panjang daripada durasi transit (4 jam), pencocokan basis vektor skala mingguan menghapus pergeseran +1.000 ppm dengan bersih. 2) Namun jika filter perata lokal memakai jendela terlalu sempit (mis.</p>
<ul>
<li>Latihan meniru: Mengapa saat melakukan detrending lokal sebelum fitting transit, titik data di dalam rentang transit (t_c +- T_tot/2) harus di-masking (disembunyikan) terlebih dahulu?</li>
<li>Latihan mengubah: Apa perbedaan mendasar antara derau intrinsik rotasi bintang dan tren sistematik bersama yang ditangkap oleh cotrending basis vectors?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas dampak konseptual detrending pada kedalaman transit.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan bagaimana kurva bersih menjadi input andal bagi katalog Kepler DR25 (16E).</p>
<p><strong>Sumber:</strong> Smith et al. (2012), PASP 124, 1000; Stumpe et al. (2012), PASP 124, 985.</p>
</details>
<details>
<summary><h3>E. Katalog Kepler DR25 dan Peta Demografi Planet</h3></summary>
<p><strong>Brief:</strong> Merangkum temuan besar katalog final Kepler DR25 mengenai kelimpahan planet kecil dan celah radius (radius valley).</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan arti demografi utama Kepler: dominasi Super-Bumi/Sub-Neptunus dan penemuan celah radius Fulton.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Katalog akhir DR25 (Thompson et al. 2018) mencatat lebih dari 4.000 kandidat planet dengan kalibrasi kelengkapan seragam</li>
<li>Planet berukuran antara Bumi dan Neptunus (1-4 R_Earth) ternyata adalah tipe planet paling umum di galaksi meski absen di Tata Surya</li>
<li>Fulton et al. (2017) menemukan celah bimodal di sekitar 1,5-2,0 R_Earth yang memisahkan planet berbatu dan planet berselubung gas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam demografi Kepler DR25, sumbu utama adalah jari-jari planet R_p (R_Earth) dan periode orbit P (hari) atau fluks insolasi.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Posisi lembah radius (Fulton gap): R_p ~ 1,5 - 2,0 R_Earth untuk planet berperiode pendek P &lt; 100 hari.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebelum koreksi bias Kepler, Jupiter Panas mendominasi katalog. Setelah koreksi bobot 1 / (p_tra &times; C_det) pada DR25, untuk P &lt; 100 hari di sekitar bintang FGK, Jupiter Panas hanya dimiliki oleh ~1% bintang, sementara planet 1-4 R_Earth dimiliki oleh lebih dari 50% bintang! Lebih jauh lagi, puncak distribusi terbelah di ~1,3 R_Earth (Super-Bumi berbatu) dan ~2,4 R_Earth (Sub-Neptunus beratmosfer H/He), dengan lembah di ~1,8 R_Earth.</p>
<ul>
<li>Latihan meniru: Mengapa planet berjari-jari 1,8 R_Earth sangat jarang ditemukan pada orbit rapat P &lt; 30 hari dibandingkan 1,3 R_Earth dan 2,4 R_Earth?</li>
<li>Latihan mengubah: Bagaimana galat jari-jari bintang R_* memengaruhi ketajaman celah radius Fulton sebelum misi Gaia merilis paralaks presisi?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas hasil demografi kunci dari katalog transit DR25.</p>
<h4>Keterkaitan</h4>
<p>Menutup warisan Kepler (Bab 16) sebelum membandingkannya dengan misi penerus seluruh langit TESS pada Bab 17.</p>
<p><strong>Sumber:</strong> Thompson et al. (2018), ApJS 235, 38; Fulton et al. (2017), AJ 154, 109.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Warisan Misi TESS (2018-sekarang) dan Pemburu Masa Depan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas strategi survei seluruh langit oleh TESS untuk menemukan planet di sekitar bintang terang terdekat, tantangan piksel lebar, sinergi dengan misi PLATO, serta perbandingan terstruktur dengan Kepler.</p>
<details>
<summary><h3>A. Strategi Survei Seluruh Langit: Sektor 27 Hari dan CVZ</h3></summary>
<p><strong>Brief:</strong> Menjelaskan pola pemindaian langit TESS dalam 26 sektor per belahan dan zona pengamatan kontinu (CVZ).</p>
<h4>Tujuan</h4>
<p>Mampu menghitung total durasi pengamatan bintang berdasar lintang ekliptikanya di peta sektor TESS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Berbeda dari Kepler yang menatap satu titik redup, TESS memindai hampir seluruh bola langit (85%+)</li>
<li>TESS punya empat kamera sudut lebar (total 24 &times; 96 derajat) yang menatap tiap sektor selama ~27,4 hari</li>
<li>Area tumpang tindih di dekat kutub ekliptika membentuk Continuous Viewing Zone (CVZ) yang terpantau hingga ~351 hari per tahun</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap sektor berdurasi T_sec = 27,4 hari; satu belahan langit (utara atau selatan) dipindai dalam 13 sektor (~356 hari).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Durasi pengamatan total bergantung pada lintang ekliptika |beta_ecl|: T_obs = N_sec &times; 27,4 hari, dengan N_sec = 1 di dekat ekuator hingga N_sec = 13 di CVZ (|beta_ecl| &gt; 78 derajat).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bandingkan dua bintang target TESS: Bintang A di lintang ekliptika rendah (terpantau 1 sektor) dan Bintang B di dalam CVZ kutub selatan (terpantau 13 sektor penuh). 1) Bintang A hanya punya T_obs = 27,4 hari, hingga untuk mendapatkan minimal 2-3 transit periodenya harus P &lt; 13,7 hari. 2) Bintang B terpantau selama 13 &times; 27,4 = 356 hari terus-menerus, hingga mampu menangkap planet berperiode lebih panjang (~100 hari) sekaligus cocok sebagai target terus-menerus bagi teleskop JWST.</p>
<ul>
<li>Latihan meniru: Jika suatu bintang terletak pada lintang ekliptika menengah yang terlewati oleh 3 sektor tumpang tindih dalam satu tahun, berapa lama total T_obs-nya dan berapa periode maksimal untuk 3 transit?</li>
<li>Latihan mengubah: Mengapa wilayah kutub ekliptika (CVZ) TESS sengaja disejajarkan dengan zona pandangan kontinu milik teleskop JWST?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas geometri penjadwalan survei sektor TESS.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan dampak langsung batas T_obs = 27 hari atas syarat periodisitas Bab 9E.</p>
<p><strong>Sumber:</strong> Ricker et al. (2015), JATIS 1, 014003; Sullivan et al. (2015), ApJ 809, 77.</p>
</details>
<details>
<summary><h3>B. Keunggulan Target Bintang Terang (V &lt; 12)</h3></summary>
<p><strong>Brief:</strong> Menganalisis pergeseran filosofi TESS yang berfokus pada bintang terang terdekat untuk tindak lanjut massa dan atmosfer.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan alasan bintang terang (V = 4-12) jauh lebih bernilai untuk studi tindak lanjut daripada bintang redup V = 15.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TESS menargetkan bintang yang rata-rata 30-100 kali lebih terang daripada sampel utama Kepler</li>
<li>Bintang terang memberi fluks foton melimpah bagi spektrograf radial velocity untuk mengukur massa planet</li>
<li>Kecerahan bintang juga menjadi syarat utama spektroskopi transmisi atmosfer beresolusi tinggi (JWST dan ELT)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perbedaan magnitudo Delta m = m_Kepler - m_TESS memberi rasio fluks F_TESS / F_Kepler = 10^(0,4 &times; Delta m).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rasio waktu integrasi untuk mencapai SNR foton spektroskopi sama: t_exp,Kepler / t_exp,TESS = 10^(0,4 &times; Delta m).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bandingkan sebuah bintang khas TESS bermagnitudo V = 9,0 dengan bintang khas Kepler bermagnitudo V = 14,0 (Delta m = 5,0). 1) Hitung rasio fluks F_TESS / F_Kepler = 10^(0,4 &times; 5,0) = 10^2 = 100 kali lebih terang! 2) Untuk mencapai SNR spektrum sama, teleskop spektroskopi hanya butuh waktu pengamatan 1% pada bintang TESS (mis. 6 menit alih-alih 10 jam pada bintang Kepler).</p>
<ul>
<li>Latihan meniru: Berapa kali lebih terang bintang target TESS bermagnitudo V = 8,5 dibandingkan bintang Kepler V = 13,5?</li>
<li>Latihan mengubah: Jika target TESS jauh lebih terang, mengapa TESS tidak mampu menandingi Kepler dalam mendeteksi analog Bumi berperiode 365 hari di bintang tipe G?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas keuntungan fluks bintang terang untuk tindak lanjut planet bertransit.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan strategi target terang TESS dengan kebutuhan studi atmosfer Buku 21.</p>
<p><strong>Sumber:</strong> Ricker et al. (2015), JATIS 1, 014003; Guerrero et al. (2021), ApJS 254, 39.</p>
</details>
<details>
<summary><h3>C. Tantangan Piksel Lebar 21 Arcsecond dan Pengenceran Fluks</h3></summary>
<p><strong>Brief:</strong> Mengevaluasi konsekuensi ukuran piksel TESS yang besar (21 arcsec/piksel) atas kontaminasi bintang tetangga.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung koreksi kedalaman transit akibat rasio kontaminasi cahaya dalam apertur TESS.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap piksel kamera TESS mencakup sudut 21 arcsec di langit (lebih dari 5 kali lebar piksel Kepler 3,98 arcsec)</li>
<li>Apertur fotometri tipikal berdiameter 3-4 piksel (~1 arcmenit), sering kali menangkap beberapa bintang sekaligus</li>
<li>Cahaya bintang tetangga mengencerkan kedalaman transit hingga R_p terukur tampak lebih kecil jika tidak dikoreksi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan F_target &gt; 0 fluks bintang target, F_cont &ge; 0 fluks bintang kontaminan di dalam apertur, dan rasio kontaminasi C_cont = F_cont / F_target (atau fraksi pengenceran D_dil = F_target / (F_target + F_cont)).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Kedalaman terukur sebelum koreksi: delta_obs = delta_true / (1 + C_cont) = delta_true &times; D_dil.</li>
<li>Jari-jari planet terkoreksi: R_p,true = R_p,obs &times; sqrt(1 + C_cont).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah kandidat TESS menunjukkan kedalaman terukur delta_obs = 0,40%. Katalog Gaia menunjukkan ada bintang tetangga di dalam apertur dengan fluks seperempat fluks target (C_cont = 0,25). 1) Hitung faktor koreksi 1 + C_cont = 1,25. 2) Hitung kedalaman sejati delta_true = 0,40% &times; 1,25 = 0,50%.</p>
<ul>
<li>Latihan meniru: Jika sebuah bintang kontaminan menyumbang fluks C_cont = 0,50 relatif atas bintang target dan delta_obs = 0,60%, hitung kedalaman sejati delta_true.</li>
<li>Latihan mengubah: Mengapa survei ground-based seeing-limited (resolusi ~1 arcsec) seperti SG1 sangat dibutuhkan untuk memverifikasi bintang asal transit kandidat TOI?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas efek pengenceran piksel lebar TESS pada parameter transit.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan rumus pengenceran Bab 3 &amp; Bab 13 ke tantangan operasional utama TESS.</p>
<p><strong>Sumber:</strong> Guerrero et al. (2021), ApJS 254, 39; Sullivan et al. (2015), ApJ 809, 77.</p>
</details>
<details>
<summary><h3>D. Penemuan Utama TOI pada Katai M dan Bintang Terdekat</h3></summary>
<p><strong>Brief:</strong> Menelaah kontribusi nyata TESS Object of Interest (TOI) dalam menemukan planet berbatu dan Sub-Neptunus di tata surya tetangga.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan profil penemuan khas TESS (seperti TOI-700 dan LHS 3844 b) beserta implikasinya bagi karakterisasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TESS telah memberi ribuan kandidat TOI dan ratusan planet terkonfirmasi di bintang terang terdekat</li>
<li>Di CVZ selatan, TESS menemukan sistem TOI-700 termasuk planet seukuran Bumi di zona laik huni (TOI-700 d dan e)</li>
<li>Planet periode sangat pendek (USP) di katai M terang seperti LHS 3844 b menjadi target utama pengukuran emisi termal JWST</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>TOI-700 (katai M2V, R_* = 0,42 R_Sun, d = 31,1 pc) berada di CVZ selatan hingga terpantau 11-13 sektor per tahun.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Skala sinyal transmisi untuk target TESS terang memaksimalkan Transmission Spectroscopy Metric (TSM) yang berbanding lurus dengan fluks bintang dan (R_p^3 T_eq) / (M_p R_*^2).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bandingkan sinyal transit TOI-700 d (R_p = 1,07 R_Earth) di depan bintang R_* = 0,42 R_Sun = 45,8 R_Earth. 1) Hitung k = 1,07 / 45,8 = 0,02336. 2) Hitung kedalaman delta = 0,02336^2 = 5,46 &times; 10^-4 (546 ppm).</p>
<ul>
<li>Latihan meniru: Hitung kedalaman transit (dalam ppm) untuk planet LHS 3844 b (R_p = 1,30 R_Earth) di depan katai M5V dengan R_* = 0,189 R_Sun = 20,6 R_Earth.</li>
<li>Latihan mengubah: Mengapa TESS mampu mendeteksi TOI-700 d (P = 37,4 hari) meskipun durasi standar satu sektornya hanya 27,4 hari?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas contoh penemuan transit oleh TESS.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan keberhasilan strategi survei seluruh langit (17A-B) di lapangan nyata.</p>
<p><strong>Sumber:</strong> Gilbert et al. (2020), AJ 160, 116; Guerrero et al. (2021), ApJS 254, 39.</p>
</details>
<details>
<summary><h3>E. Sinergi TESS dan Pemburu Masa Depan: Misi PLATO (ESA)</h3></summary>
<p><strong>Brief:</strong> Memperkenalkan misi penerus PLATO dan peran lanjutan transit dalam menemukan Bumi 2.0 di bintang tipe G.</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan bagaimana PLATO menggabungkan kelebihan Kepler (baseline panjang &amp; presisi) dan TESS (bintang terang).</p>
<h4>Poin bahasan</h4>
<ul>
<li>TESS unggul pada bintang terang periode pendek, sementara Kepler unggul pada bintang redup periode panjang</li>
<li>Misi PLATO (ESA) memakai 26 kamera berlapangan pandang luas (~2.232 derajat persegi) untuk memantau ratusan ribu bintang terang (V &lt; 11) selama bertahun-tahun</li>
<li>Target utama PLATO adalah menemukan dan mengkarakterisasi analog Bumi di zona laik huni bintang tipe G lengkap dengan asteroseismologi bintang induk</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PLATO menggabungkan N_cam = 24 kamera normal (cadence 25 detik) dan 2 kamera cepat (2,5 detik) dengan luas bidang pandang gabungan jauh melampaui Kepler.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Peningkatan presisi umur dan jari-jari bintang lewat asteroseismologi mengurangi galat R_p hingga ~2% dan umur bintang ~10%.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ketidakpastian jari-jari planet mengikuti hubungan delta_R_p / R_p = sqrt((delta_k / k)^2 + (delta_R_* / R_*)^2). Jika bintang hanya diketahui R_*-nya dengan galat 10% (sebelum Gaia/asteroseismologi), maka walau kurva transit memberi galat k sebesar 1%, galat R_p tetap ~10%. Dengan asteroseismologi PLATO yang menekan galat R_* menjadi 2%, galat R_p turun menjadi sqrt(1^2 + 2^2) = 2,24%!</p>
<ul>
<li>Latihan meniru: Hitung galat persentase R_p jika galat pengukuran rasio k adalah 1,5% dan galat jari-jari bintang R_* berhasil ditekan menjadi 2,0%.</li>
<li>Latihan mengubah: Mengapa kombinasi data transit presisi dengan asteroseismologi bintang pada misi PLATO sangat menetapkan untuk mengetahui apakah planet mirip Bumi benar-benar berbatu?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur survei transit masa depan (PLATO).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi peta evolusi instrumen transit dari era darat (Bab 14) menuju Kepler (Bab 16), TESS, dan PLATO.</p>
<p><strong>Sumber:</strong> Rauer et al. (2014), Experimental Astronomy 38, 249-330; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>F. Perbandingan Terstruktur Kepler versus TESS dalam Teknik Transit</h3></summary>
<p><strong>Brief:</strong> Menyintesis perbedaan strategi, resolusi, kedalaman magnitudo, dan hasil ilmiah antara misi Kepler dan TESS.</p>
<h4>Tujuan</h4>
<p>Mampu membandingkan secara kuantitatif parameter desain Kepler dan TESS serta memilih arsip data yang tepat untuk riset tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kepler adalah survei pensil dalam (deep pencil-beam) untuk sensus statistik populasi planet hingga 1 AU</li>
<li>TESS adalah survei dangkal seluruh langit (shallow all-sky) untuk mencari target terbaik tindak lanjut massa dan atmosfer</li>
<li>Keduanya saling melengkapi tanpa tumpang tindih tujuan utama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perbandingan metrik inti: luas bidang (115 vs 2.300 deg^2 per pointing), skala piksel (3,98 vs 21 arcsec), jangkauan bintang (V = 11-16 vs V = 4-12), dan durasi tatap (4 tahun vs 27,4 hari hingga 1 tahun).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Rasio luas bidang pandang instan: Omega_TESS / Omega_Kepler = 2.300 / 115 = 20 kali lebih luas.</li>
<li>Rasio luas piksel di langit: A_pix,TESS / A_pix,Kepler = (21 / 3,98)^2 &approx; 27,8 kali lebih besar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Evaluasi kecocokan misi untuk dua riset berbeda. Kasus 1: Mengukur occurrence rate planet 1,5 R_Earth pada P = 200 hari di bintang tipe G &rarr; gunakan arsip Kepler (karena butuh T_obs 4 tahun dan sigma ~ 20 ppm). Kasus 2: Mencari planet Sub-Neptunus berperiode 8 hari yang cukup terang untuk diukur massanya lewat RV dalam 1 jam pengamatan &rarr; gunakan katalog TESS TOI (karena target V &lt; 11 tersebar di seluruh langit).</p>
<ul>
<li>Latihan meniru: Jika sebuah planet punya periode P = 150 hari dan kedalaman transit 100 ppm di sekitar bintang V = 13, misi manakah (Kepler atau TESS sektor tunggal) yang berpeluang mendeteksinya? Jelaskan alasannya.</li>
<li>Latihan mengubah: Bagaimana pengamatan ulang TESS pada bidang pandang Kepler lama membantu memperpanjang baseline ephemeris planet Kepler hingga &gt; 10 tahun?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas perbandingan teknik transit misi Kepler dan TESS.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan sintesis komparatif misi ruang angkasa sebelum rangkuman keseluruhan buku pada Bab 18.</p>
<p><strong>Sumber:</strong> Borucki et al. (2010), Science 327, 977; Ricker et al. (2015), JATIS 1, 014003.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis Metode Transit dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur lengkap analisis transit dari fluks terukur hingga parameter fisis planet, menegaskan batas tegas atas fotometri (Buku 11) dan radial velocity (Buku 19), serta membangun jembatan ke studi atmosfer (Buku 21).</p>
<details>
<summary><h3>A. Alur Kerja Lengkap: Dari Kurva Fluks ke Parameter Fisis</h3></summary>
<p><strong>Brief:</strong> Mengintegrasikan seluruh tahapan analisis transit secara berurutan mulai dari deteksi BLS hingga validasi dan pemodelan.</p>
<h4>Tujuan</h4>
<p>Mampu menyusun peta alur kerja standar analisis transit dan mengidentifikasi ketergantungan antar parameter.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur dimulai dari koreksi waktu ke BJD_TDB dan pembersihan tren sistematik lambat</li>
<li>Pencarian periodik BLS mengidentifikasi kandidat (P, t_c, T_tot, delta) yang diuji minimal 3 transit</li>
<li>Validasi menyingkirkan EB/BEB sebelum pemodelan Mandel-Agol + Kipping (u_1, u_2) mengekstrak k, b, a/R_*, dan rho_*</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Vektor observabel dasar dari kurva transit bersih adalah (P, t_c[0], delta, T_tot, T_full) yang dipetakan ke parameter fisis (k, b, a/R_*, rho_*).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Urutan eksekusi ringkas: (1) BJD_TDB &rarr; (2) Detrending &rarr; (3) BLS (MES &ge; 7,1, N_tr &ge; 3) &rarr; (4) Vetting (odd-even, sentroid, FPP) &rarr; (5) MCMC Mandel-Agol (R_p/R_*, rho_*).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah kandidat melewati BLS dengan P = 5,00 hari, N_tr = 5 transit, SNR_tot = 12,0. Uji ganjil-genap selisih 0,3 sigma (lolos), sentroid diam &lt; 1 sigma (lolos), FPP = 0,002 (lolos). Fitting Mandel-Agol memberi k = 0,030 dan a/R_* = 12,0.</p>
<ul>
<li>Latihan meniru: Pada tahap manakah dalam alur kerja atas koreksi pengenceran fluks bintang tetangga (1 + C_cont) harus diterapkan agar k dan R_p tidak bias?</li>
<li>Latihan mengubah: Mengapa tahap vetting (eliminasi positif palsu) wajib dilakukan sebelum menghabiskan waktu teleskop spektroskopi besar untuk tindak lanjut?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas integrasi alur analisis transit.</p>
<h4>Keterkaitan</h4>
<p>Merangkum seluruh rangkaian metode dari Bab 2 hingga Bab 17 dalam satu kerangka operasional.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-77; Perryman (2018), Exoplanet Handbook (ed. 2), Bab 6.</p>
</details>
<details>
<summary><h3>B. Matriks Observabel: Apa yang Bisa dan Tidak Bisa Diukur Transit</h3></summary>
<p><strong>Brief:</strong> Mengklasifikasikan besaran fisis yang terukur langsung oleh transit murni versus besaran yang bergantung pada data eksternal.</p>
<h4>Tujuan</h4>
<p>Mampu membedakan parameter tak berdimensi murni (k, b, a/R_*) dari parameter absolut (R_p, M_p, T_p).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kurva cahaya transit murni hanya mengukur rasio tak berdimensi: R_p/R_*, a/R_*, inklinasi i, dan rho_*</li>
<li>Nilai jari-jari absolut planet R_p memerlukan pengetahuan independen tentang jari-jari bintang R_*</li>
<li>Kecuali ada TTV resonansi kuat, transit tunggal tidak mengukur massa planet M_p maupun eksentrisitas e penuh</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan besaran terukur: (a) murni dari transit (P, k, b, a/R_*, rho_*, e cos omega jika ada okultasi), dan (b) butuh data luar (R_p butuh R_*; M_p butuh RV atau TTV).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Ketergantungan jari-jari absolut: R_p = k &times; R_*, hingga akurasi R_p dibatasi oleh akurasi R_*.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah kurva transit berpresisi sangat tinggi memberi k = 0,0500 +- 0,0005 (galat 1%). Namun bintang belum punya data paralaks akurat hingga R_* diperkirakan 1,00 +- 0,15 R_Sun (galat 15%). 1) Nilai rata-rata R_p = 0,0500 &times; 109 = 5,45 R_Earth. 2) Galat relatif R_p = sqrt(1%^2 + 15%^2) = 15,03% (+-0,82 R_Earth).</p>
<ul>
<li>Latihan meniru: Jika sebuah kurva transit punya k = 0,020 +- 0,001, namun R_* tidak diketahui antara 0,8 dan 1,2 R_Sun, berapa rentang R_p (dalam R_Earth)?</li>
<li>Latihan mengubah: Dalam kondisi khusus apakah transit sanggup mengukur massa planet M_p secara mandiri tanpa memerlukan spektroskopi radial velocity?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas batas daya ukur intrinsik transit.</p>
<h4>Keterkaitan</h4>
<p>Menegaskan batas cakupan alami transit sebelum menjembatani ke Buku 19 dan Buku 21.</p>
<p><strong>Sumber:</strong> Seager &amp; Mallén-Ornelas (2003), ApJ 585, 1038; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-77.</p>
</details>
<details>
<summary><h3>C. Batas Tegas Cakupan: Fotometri (Buku 11) dan Radial Velocity (Buku 19)</h3></summary>
<p><strong>Brief:</strong> Menegaskan pemisahan materi antara teknik transit (Buku 18) dengan fotometri instrumen (Buku 11) dan radial velocity (Buku 19).</p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan alasan pembagian materi antar buku serta titik temu operasional ketiga buku.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku 11 membahas kalibrasi detektor CCD, bias/flat-field, reduksi apertur/PSF, serta sistem magnitudo dan derau foton instrumen</li>
<li>Buku 18 mengasumsikan fluks relatif ternormalisasi sudah tersedia dan fokus pada geometri, kurva cahaya, SNR transit, bias, serta survei</li>
<li>Buku 19 membahas pergeseran Doppler spektrum bintang untuk mengukur M_p sin i, yang bersama i &approx; 90 derajat dari transit memberi massa sejati M_p</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sinergi transit-RV: transit memberi sudut inklinasi sin i &approx; 1 dan jari-jari R_p, sementara RV memberi M_p sin i hingga densitas rho_p = 3 M_p / (4 pi R_p^3) terkunci.</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Massa sejati dari gabungan transit + RV: M_p = (M_p sin i) / sin i, dengan sin i &gt; 0 diketahui dari parameter b b.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengukuran RV pada Buku 19 memberi M_p sin i = 0,48 M_Jup, sementara analisis kurva transit pada Buku 18 memberi i = 85,0 derajat (sin 85 = 0,9962) dan R_p = 1,20 R_Jup. 1) Hitung massa sejati M_p = 0,48 / 0,9962 = 0,482 M_Jup. 2) Bersama R_p = 1,20 R_Jup, densitas rata-rata planet langsung terhitung ~0,35 g/cm^3 (planet gas mengembang).</p>
<ul>
<li>Latihan meniru: Jika suatu planet bertransit punya i = 88,0 derajat dan RV mengukur M_p sin i = 5,00 M_Earth, berapakah massa sejati M_p?</li>
<li>Latihan mengubah: Mengapa pengetahuan tentang efek Rossiter-McLaughlin (yang menggabungkan transit dan RV) menjadi penghubung unik antara Buku 18 dan Buku 19?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Menegaskan batas cakupan lintas buku: tidak mengulang prosedur kalibrasi CCD (Buku 11) maupun penurunan kurva kecepatan radial (Buku 19).</p>
<h4>Keterkaitan</h4>
<p>Memosisikan Buku 18 secara presisi di dalam rumpun Eksoplanet dan Sistem Planet.</p>
<p><strong>Sumber:</strong> Perryman (2018), Exoplanet Handbook (ed. 2), Bab 2 &amp; Bab 6; Lissauer &amp; de Pater (2019), Fundamental Planetary Science (2e), Bab 14.</p>
</details>
<details>
<summary><h3>D. Jembatan ke Karakterisasi Atmosfer (Buku 21)</h3></summary>
<p><strong>Brief:</strong> Menjelaskan bagaimana kedalaman transit bergantung panjang gelombang (spektroskopi transmisi) dan okultasi sekunder membuka studi atmosfer.</p>
<h4>Tujuan</h4>
<p>Mampu menghitung kontribusi variasi kedalaman transit atas panjang gelombang sebagai pengantar menuju Buku 21.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Atmosfer planet menyerap cahaya bintang pada lambda atom/molekul tertentu, membuat jari-jari efektif R_p(lambda) tampak lebih besar</li>
<li>Spektroskopi transmisi (saat transit) memetakan komposisi kimia terminator siang-malam</li>
<li>Spektroskopi emisi (saat okultasi sekunder) memetakan profil suhu dan struktur termal sisi siang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan kedalaman dasar delta_0 = (R_p / R_*)^2, penambahan luas cincin atmosfer setebal N_H &times; H memberi selisih kedalaman Delta delta(lambda) &approx; 2 N_H delta_0 (H / R_p).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Perubahan jari-jari efektif atas panjang gelombang: delta_obs(lambda) = [(R_p + z_eff(lambda)) / R_*]^2.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah Sub-Neptunus berdiameter R_p = 2,5 R_Earth = 15.925 km mengorbit katai merah (delta_0 = 2.000 ppm) dengan skala tinggi atmosfer H = 250 km. Pada panjang gelombang serapan air H_2O, atmosfer menyerap setebal N_H = 3 skala tinggi (750 km). 1) Hitung H / R_p = 250 / 15.925 = 0,0157.</p>
<ul>
<li>Latihan meniru: Jika sebuah planet punya delta_0 = 5.000 ppm dan rasio H / R_p = 0,010, berapakah amplitudo sinyal transmisi Delta delta untuk serapan setebal N_H = 2 skala tinggi?</li>
<li>Latihan mengubah: Mengapa atmosfer berberat molekul rata-rata kecil (didominasi H_2/He, mu ~ 2,3) memberi sinyal transmisi jauh lebih besar daripada atmosfer CO_2 atau N_2 (mu ~ 28-44)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas konsep geometri perpanjangan kedalaman transit ke panjang gelombang.</p>
<h4>Keterkaitan</h4>
<p>Menjadi gerbang transisi langsung dari metode deteksi transit menuju karakterisasi atmosfer eksoplanet.</p>
<p><strong>Sumber:</strong> Seager &amp; Sasselov (2000), ApJ 537, 916; Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 60-61.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Praktik Terbaik Analisis Kurva Cahaya Transit</h3></summary>
<p><strong>Brief:</strong> Menyajikan panduan verifikasi akhir bagi peneliti saat memodelkan, mengaudit, dan memublikasikan hasil deteksi transit.</p>
<h4>Tujuan</h4>
<p>Mampu menerapkan daftar periksa teknis mulai dari standar waktu hingga pelaporan galat parameter transit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pastikan seluruh stempel waktu sudah dikonversi ke BJD_TDB sebelum menghitung ephemeris atau TTV</li>
<li>Terapkan oversampling numerik jika waktu integrasi t_exp sebanding dengan durasi ingress tau</li>
<li>Laporkan seluruh asumsi limb darkening, koreksi pengenceran C_cont, dan batas parameter rho_* secara transparan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar periksa meliputi lima pilar: waktu (BJD_TDB), sampling (t_exp vs tau), pengenceran (C_cont), vetting (FPP), dan degenerasi (b vs u_1, u_2).</p>
<h4>Rumus &amp; prosedur</h4>
<ul>
<li>Verifikasi kekonsistenan akhir: cek bahwa R_p = k &times; R_* (terkoreksi pengenceran), b &le; 1 + k, dan rho_* transit sejalan dengan rho_* spektrum/asteroseismologi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebelum mengirim naskah kandidat planet TESS, seorang peneliti memeriksa 5 poin kunci: (1) waktu sudah BJD_TDB (lolos), (2) T_tot = 2,5 jam dan t_exp = 2 menit &lt;&lt; tau = 12 menit (lolos tanpa smearing), (3) koreksi pengenceran bintang tetangga C_cont = 0,15 sudah dimasukkan (+7,2% pada R_p), (4) FPP = 0,004 &lt; 0,01 (lolos), dan (5) densitas bintang dari transit rho_* = 1,42 +- 0,12 g/cm^3 cocok dengan rho_* spektroskopi 1,40 +- 0,10 g/cm^3 (selisih hanya 0,13 sigma). Kandidat siap dipublikasikan!</p>
<ul>
<li>Latihan meniru: Jika peneliti lupa menerapkan koreksi pengenceran C_cont = 0,20 dan lupa melakukan oversampling pada data cadence 30 menit (tau = 8 menit), kesalahan arah mana yang terjadi pada nilai R_p dan b?</li>
<li>Latihan mengubah: Mengapa perbandingan antara densitas bintang dari transit (rho_*,transit) dan densitas bintang dari spektroskopi (rho_*,spec) disebut sebagai uji konsistensi emas pada transit?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membahas standar praktik verifikasi hasil pemodelan kurva transit.</p>
<h4>Keterkaitan</h4>
<p>Menutup seluruh pembahasan Buku 18 tentang Metode Transit secara tuntas dan terintegrasi.</p>
<p><strong>Sumber:</strong> Winn (2011), Exoplanet Transits &amp; Occultations, hlm. 55-77; Kipping (2010), MNRAS 408, 1758.</p>
</details>
</details>
