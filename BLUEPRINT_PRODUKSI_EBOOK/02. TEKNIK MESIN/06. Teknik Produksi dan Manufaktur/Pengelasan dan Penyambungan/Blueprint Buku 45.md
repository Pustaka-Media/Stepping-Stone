<h1>Las Resistansi: Spot, Seam, dan Projection</h1>

<h2>Daftar Bab Buku 45</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas pengelasan resistansi listrik tanpa bahan pengisi secara menyeluruh: fisika pemanasan Joule dan tujuh zona resistansi kontak, siklus waktu serta gaya elektroda, <em>resistance spot welding</em> (RSW) baja lembaran body shop (ISO 14373:2015), material dan pendinginan elektroda (ISO 5182 / RWMA), sumber daya AC 50/60 Hz, MFDC 1000 Hz, dan <em>capacitor discharge</em> (CD), <em>seam welding</em> (RSEW) dan <em>mash seam</em>, <em>projection welding</em> (RPW) mur/baut/embossing, pengantar <em>flash/upset/ERW</em>, pengelasan baja galvanis, aluminium, tahan karat, dan material tak sejenis, metalurgi nugget baja kekuatan tinggi (AHSS/UHSS/LME), otomasi robotik servo-gun C/X, diagnosis cacat dan K3, inspeksi destruktif (ISO 10447 &amp; ISO 14329) serta NDT ultrasonik, kontrol adaptif Industri 4.0, ekonomi produksi, aplikasi mikro baterai/medis, hingga proyek terpadu. Pengelasan busur listrik (SMAW, GMAW, GTAW, FCAW, SAW) merujuk Buku 41–44, sedangkan las laser dan sinar-elektron dibahas pada Buku 46.</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>American Welding Society (AWS). (2019, Amendment 2022). <em>AWS C1.1M/C1.1:2019-AMD1 — Recommended Practices for Resistance Welding</em>. ISBN 978-1-64322-028-4. <a href="https://pubs.aws.org/p/2152/c11mc112019-amd1-recommended-practices-for-resistance-welding">pubs.aws.org</a></li>

  <li>American Welding Society (AWS). <em>Welding Handbook, 9th Edition, Volume 3: Welding Processes, Part 2</em> (Resistance Spot, Seam, and Projection Welding).</li>

  <li>ISO. (2015). <em>ISO 14373:2015 — Resistance welding — Procedure for spot welding of uncoated and coated low carbon steels</em> (2nd ed.).</li>

  <li>ISO. <em>ISO 10447</em> (Peel and chisel testing), <em>ISO 14329</em> (Failure types &amp; geometric measurements), <em>ISO 15609-5</em> (WPS resistance welding).</li>

</ul>

<details>
<summary><h2>Bab 1: Fisika Pemanasan Joule dan Resistansi Kontak</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas hukum pemanasan Joule pada sambungan logam tanpa bahan pengisi, distribusi tujuh zona resistansi listrik, dan kesetimbangan termal awal pembentukan nugget.</p>

  <details>
  <summary><h3>A. Hukum Joule Q = I²Rt pada sambungan las resistansi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan hukum joule q = i²rt pada sambungan las resistansi secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi panas total yang dibangkitkan di dalam tumpukan pelat logam melalui hubungan arus kuadrat, resistansi total, dan waktu pengaliran arus.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung energi panas total yang dibangkitkan di dalam tumpukan pelat logam melalui hubungan arus kuadrat, resistansi total, dan waktu pengaliran arus.</li>

    <li>Parameter dan konsep kunci: Energi panas Q (J); arus las RMS I (A); resistansi total rangkaian R (Ω).</li>

    <li>Prosedur penerapan dan validasi: Konversikan waktu siklus ke detik (1 siklus pada 50 Hz = 0,020 s.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi panas Q (J); arus las RMS I (A); resistansi total rangkaian R (Ω); waktu las t (s atau siklus 50/60 Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan waktu siklus ke detik (1 siklus pada 50 Hz = 0,020 s; pada 60 Hz = 0,0167 s), lalu hitung Q = I² · R · t; kendalikan I sebagai variabel paling sensitif karena berpangkat dua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arus 9000 A selama 10 siklus pada 50 Hz (t = 0,20 s) dengan R = 150 μΩ menghasilkan Q = 9000² × 1,5×10⁻⁴ × 0,20 = 2430 J. Kenaikan arus 10% ke 9900 A melonjakkan energi menjadi 2940 J (+21%). Latihan: hitung Q untuk 8 siklus pada 60 Hz dengan I = 8500 A.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada model lumped-parameter satu titik; simulasi distribusi arus-suhu elemen hingga dibahas di literatur lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh jadwal las titik (Bab 3A) dan proyeksi (Bab 7A) sesuai AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan waktu las t dan arus I memiliki bobot sensitivitas yang sama saat melakukan penyetelan ulang parameter produksi.</p>

  </details>

  <details>
  <summary><h3>B. Tujuh zona resistansi listrik dan kontak antarmuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan tujuh zona resistansi listrik dan kontak antarmuka secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kontribusi resistansi elektroda, dua resistansi kontak elektroda–pelat, dua resistansi curah pelat, dan satu resistansi kontak pelat–pelat (faying surface).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memetakan kontribusi resistansi elektroda, dua resistansi kontak elektroda–pelat, dua resistansi curah pelat, dan satu resistansi kontak pelat–pelat (faying surface).</li>

    <li>Parameter dan konsep kunci: Resistansi curah R_1, R_3, R_5; resistansi kontak elektroda–lembaran R_2, R_6; resistansi kontak antarmuka pelat R_4 (faying surface).</li>

    <li>Prosedur penerapan dan validasi: Upayakan R_4 jauh lebih besar daripada R_2 dan R_6 agar panas maksimum terkumpul di bidang sambung.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi curah R_1, R_3, R_5; resistansi kontak elektroda–lembaran R_2, R_6; resistansi kontak antarmuka pelat R_4 (faying surface); kekasaran permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Upayakan R_4 jauh lebih besar daripada R_2 dan R_6 agar panas maksimum terkumpul di bidang sambung; bersihkan minyak dan oksida agar R_2/R_6 tidak memicu lengketan elektroda (sticking).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja karbon bersih dengan gaya jepit 3 kN, resistansi kontak awal R_4 dapat melampaui 200 μΩ lalu merosot ke ~40 μΩ dalam 2 siklus pertama saat asperitas mikro luluh. Latihan: prediksi dampak oksida tebal di permukaan luar pelat terhadap R_2.</p>

  <h4>Batas Cakupan</h4>
  <p>Dinamika oksida lapisan seng pada baja galvanis dibahas khusus pada Bab 9B.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong pemodelan kurva resistansi dinamis (Bab 1C) dan pemilihan gaya jepit (Bab 2B) menurut AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Meningkatkan gaya elektroda secara berlebihan sehingga R_4 jatuh drastis dan energi panas gagal melebur antarmuka.</p>

  </details>

  <details>
  <summary><h3>C. Kurva resistansi dinamis selama siklus pembentukan nugget</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kurva resistansi dinamis selama siklus pembentukan nugget secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca profil perubahan resistansi dari fase pemanasan awal, pelunakan kontak, pertumbuhan cairan logam, hingga ambang penyemburan (expulsion).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membaca profil perubahan resistansi dari fase pemanasan awal, pelunakan kontak, pertumbuhan cairan logam, hingga ambang penyemburan (expulsion).</li>

    <li>Parameter dan konsep kunci: Puncak resistansi awal (R_max); lembah kontak; kenaikan resistansi termal logam padat.</li>

    <li>Prosedur penerapan dan validasi: Monitor kurva R(t) = V_tip(t)/I(t) secara waktu nyata untuk menilai kestabilan proses: kenaikan puncak yang mantap diikuti plateau tipis menandakan pertumbuhan nugget sehat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Puncak resistansi awal (R_max); lembah kontak; kenaikan resistansi termal logam padat; penurunan tajam akibat penyemburan/ekspulsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Monitor kurva R(t) = V_tip(t)/I(t) secara waktu nyata untuk menilai kestabilan proses: kenaikan puncak yang mantap diikuti plateau tipis menandakan pertumbuhan nugget sehat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji baja lunak 1,0 mm, resistansi naik dari 95 μΩ (t = 20 ms) ke puncak 145 μΩ (t = 120 ms) dan mulai turun perlahan saat nugget mencapai Ø 5,0 mm; penurunan mendadak &gt; 25 μΩ menandakan expulsion. Latihan: tafsirkan kurva R(t) yang datar sejak awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma kontrol adaptif digital dibahas pada Bab 14B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan pengukuran tegangan sekunder (Bab 5D) dengan deteksi mutu non-destruktif daring sesuai ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penurunan resistansi mendadak di tengah siklus sebagai penyelesaian pengelasan padahal terjadi percikan logam cair keluar.</p>

  </details>

  <details>
  <summary><h3>D. Neraca rugi panas konduksi ke elektroda tembaga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan neraca rugi panas konduksi ke elektroda tembaga secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi energi panas yang hilang ke elektroda berpendingin air dan ke pelat sekeliling (heat sinking) dibandingkan energi yang membentuk nugget.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung fraksi energi panas yang hilang ke elektroda berpendingin air dan ke pelat sekeliling (heat sinking) dibandingkan energi yang membentuk nugget.</li>

    <li>Parameter dan konsep kunci: Konduktivitas termal tembaga (~390 W/m·K) vs baja (~45 W/m·K); laju alir air pendingin (≥ 4 L/min); rasio efisiensi termal proses (15%–35%)..</li>

    <li>Prosedur penerapan dan validasi: Pastikan waktu las cukup singkat agar rugi konduksi tidak menguras kolam cair, namun cukup lama agar tepi nugget stabil.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konduktivitas termal tembaga (~390 W/m·K) vs baja (~45 W/m·K); laju alir air pendingin (≥ 4 L/min); rasio efisiensi termal proses (15%–35%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan waktu las cukup singkat agar rugi konduksi tidak menguras kolam cair, namun cukup lama agar tepi nugget stabil; jaga aliran air pendingin elektroda tanpa penyumbatan kerak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pelat baja 0,8 mm dengan waktu las 12 siklus, hanya ~25% dari energi listrik 1800 J yang benar-benar dipakai melebur logam nugget; sisanya terserap elektroda tembaga dan pelat sekitar. Latihan: hitung perubahan kebutuhan arus jika waktu las diperpanjang dua kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis pendinginan radiasi ruang terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan hukum Joule (Bab 1A) dengan desain pendinginan elektroda (Bab 4C) sesuai AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suhu air pendingin yang naik di atas 35 °C sehingga umur elektroda merosot tajam akibat pelunakan termal.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan fisika las resistansi terhadap las busur dan laser</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan perbandingan fisika las resistansi terhadap las busur dan laser secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme peleburan tanpa busur/tanpa gas pelindung pada las resistansi dibanding pengelasan fusi terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan mekanisme peleburan tanpa busur/tanpa gas pelindung pada las resistansi dibanding pengelasan fusi terbuka.</li>

    <li>Parameter dan konsep kunci: Laju produksi (spot/min); kebutuhan bahan habis pakai (kawat/gas = nol); jenis sambungan dominan (lap joint).</li>

    <li>Prosedur penerapan dan validasi: Pilih las resistansi untuk lembaran tipis bertumpuk (0,4–3,0 mm) bervolume produksi sangat tinggi yang memiliki akses kedua sisi elektroda.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju produksi (spot/min); kebutuhan bahan habis pakai (kawat/gas = nol); jenis sambungan dominan (lap joint); keterbatasan akses dua sisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih las resistansi untuk lembaran tipis bertumpuk (0,4–3,0 mm) bervolume produksi sangat tinggi yang memiliki akses kedua sisi elektroda; alihkan ke laser atau GMAW bila hanya tersedia akses satu sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini perakitan body-in-white otomotif dapat menyelesaikan 35–45 titik las per menit per robot tanpa asap gas pelindung atau kawat pengisi, dengan biaya per titik jauh di bawah las MIG spot. Latihan: susun tabel keputusan pemilihan antara RSW, GMAW, dan laser.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan teknis detail proses laser/elektron dibahas pada Blueprint Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menjaga batas cakupan antara rumpun Buku 45 dan Buku 41–44/46. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan las resistansi pada sambungan tumpul (butt joint) pelat struktural tebal tanpa peralatan flash/upset butt khusus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Siklus Waktu Pengelasan dan Pengendalian Gaya Elektroda</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan empat tahap siklus waktu mekanis-listrik (squeeze, weld, hold, off) serta peranan kurva gaya tekan pneumatik maupun servo-elektrik.</p>

  <details>
  <summary><h3>A. Tahap Squeeze Time dan perataan celah lembaran</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan tahap squeeze time dan perataan celah lembaran secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan durasi penekanan awal sebelum arus mengalir agar kedua pelat menempel rapat tanpa celah udara atau pantulan mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menetapkan durasi penekanan awal sebelum arus mengalir agar kedua pelat menempel rapat tanpa celah udara atau pantulan mekanis.</li>

    <li>Parameter dan konsep kunci: Squeeze time (siklus); gaya tekan penuh F (kN); defleksi lengan mesin.</li>

    <li>Prosedur penerapan dan validasi: Pastikan arus baru menyala setelah gaya tekan stabil minimal 95% dari nilai target.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Squeeze time (siklus); gaya tekan penuh F (kN); defleksi lengan mesin; celah awal komponen (gap).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan arus baru menyala setelah gaya tekan stabil minimal 95% dari nilai target; perpanjang squeeze time pada pelat keras atau bagian yang sedikit melengkung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pelat baja bodi 1,2 mm dengan gap pegas 1,5 mm, pengurangan squeeze time dari 25 ke 8 siklus menyebabkan arus mengalir saat gaya belum penuh, memicu letupan permukaan dan elektroda cepat rusak. Latihan: hitung squeeze time minimum untuk mekanisme silinder pneumatik lambat.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus pengelasan titik standar; pengaturan multi-stage force khusus dibahas pada Bab 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan kontrol aktuator silinder/servo (Bab 6B) menurut AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memangkas squeeze time secara ekstrem untuk mengejar waktu siklus hingga terjadi percikan awal (surface flashing).</p>

  </details>

  <details>
  <summary><h3>B. Weld Time, impuls tunggal vs multi-impuls (pulsation)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan weld time, impuls tunggal vs multi-impuls (pulsation) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pemakaian satu pulsa arus kontinu terhadap beberapa pulsa terpisah jeda pendinginan (cool time) untuk pelat tebal atau berlapis.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan pemakaian satu pulsa arus kontinu terhadap beberapa pulsa terpisah jeda pendinginan (cool time) untuk pelat tebal atau berlapis.</li>

    <li>Parameter dan konsep kunci: Weld time (siklus); pulsation count; cool time antar-pulsa.</li>

    <li>Prosedur penerapan dan validasi: Gunakan pulsa tunggal untuk baja tipis (≤ 1,5 mm).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Weld time (siklus); pulsation count; cool time antar-pulsa; penetrasi nugget seragam; pencegahan panas berlebih di permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pulsa tunggal untuk baja tipis (≤ 1,5 mm); terapkan mode pulsasi (mis. 3 pulsa × 6 siklus, jeda 2 siklus) untuk tumpukan pelat tebal (&gt; 2,5 mm) agar panas menembus inti sementara permukaan didinginkan elektroda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan dua pelat baja karbon 3,0 mm memakai 3 pulsa × 10 siklus dengan jeda 3 siklus menghasilkan diameter nugget 7,8 mm bebas keropos permukaan dibanding satu pulsa panjang 30 siklus yang melelehkan elektroda. Latihan: rancang jadwal pulsasi untuk kombinasi 3 pelat.</p>

  <h4>Batas Cakupan</h4>
  <p>Jadwal temper pulse khusus baja berkekuatan ultra-tinggi dibahas pada Bab 10C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi hukum Joule (Bab 1A) dan aturan ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih weld time terlalu panjang pada arus rendah sehingga membentuk zona terpengaruh panas luas tanpa mencapai peleburan inti.</p>

  </details>

  <details>
  <summary><h3>C. Hold Time dan pendinginan cepat di bawah tekanan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan hold time dan pendinginan cepat di bawah tekanan secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan waktu penahanan gaya elektroda setelah arus berhenti guna membekukan nugget tanpa retak susut dan porositas tengah.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengendalikan waktu penahanan gaya elektroda setelah arus berhenti guna membekukan nugget tanpa retak susut dan porositas tengah.</li>

    <li>Parameter dan konsep kunci: Hold time (siklus); penyusutan pembekuan; laju pendinginan nugget.</li>

    <li>Prosedur penerapan dan validasi: Jaga tekanan elektroda tetap bekerja hingga logam inti benar-benar padat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hold time (siklus); penyusutan pembekuan; laju pendinginan nugget; kekerasan martensit (untuk baja berkekuatan tinggi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga tekanan elektroda tetap bekerja hingga logam inti benar-benar padat; untuk baja karbon rendah gunakan hold time 5–15 siklus, tetapi pangkas hold time bila baja berkekuatan tinggi terlalu cepat ter-quench hingga getas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghentikan gaya jepit terlalu cepat (hold time 1 siklus) pada pelat 1,8 mm menimbulkan rongga susut (shrinkage void) di pusat nugget dan retak mikro saat diuji kupas. Latihan: evaluasi efek hold time terhadap kekerasan nugget baja DP800.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis pendinginan mikrostruktural penuh (Bab 10A).</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong pencegahan cacat rongga tengah pada Bab 12C menurut AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Melepaskan gaya elektroda selagi nugget masih setengah cair demi menaikkan kecepatan robot.</p>

  </details>

  <details>
  <summary><h3>D. Gaya jepit (force) dan dinamika penempaan (forge force)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan gaya jepit (force) dan dinamika penempaan (forge force) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung gaya tekan optimal berdasarkan ketebalan pelat dan kuat tarik material serta penerapan kenaikan gaya forging di akhir siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung gaya tekan optimal berdasarkan ketebalan pelat dan kuat tarik material serta penerapan kenaikan gaya forging di akhir siklus.</li>

    <li>Parameter dan konsep kunci: Gaya elektroda F (kN); rasio gaya terhadap tebal pelat; kurva gaya bertingkat (step-up forge force).</li>

    <li>Prosedur penerapan dan validasi: Gunakan panduan empiris AWS C1.1 / ISO 14373: naikkan gaya tekan untuk pelat lebih tebal, lebih kuat (AHSS), atau jarak gap besar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya elektroda F (kN); rasio gaya terhadap tebal pelat; kurva gaya bertingkat (step-up forge force); kepadatan nugget.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan panduan empiris AWS C1.1 / ISO 14373: naikkan gaya tekan untuk pelat lebih tebal, lebih kuat (AHSS), atau jarak gap besar; gunakan lonjakan forge force 20%–50% saat pembekuan pada baja paduan sensitif retak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baja DP600 1,5 mm membutuhkan gaya sekitar 4,0–4,5 kN, hampir 40% lebih tinggi daripada baja lunak 1,5 mm (~2,8–3,2 kN) untuk mencegah expulsion dan menekan resistansi kontak. Latihan: tentukan gaya awal untuk tumpukan 1,0 mm + 2,0 mm baja lunak.</p>

  <h4>Batas Cakupan</h4>
  <p>Kalibrasi mekanis sensor gaya (load cell) dibahas pada Bab 13A.</p>

  <h4>Keterkaitan</h4>
  <p>Memengaruhi secara langsung zona resistansi kontak (Bab 1B) sesuai ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai gaya baja lunak pada baja kekuatan tinggi sehingga nugget sering meledak keluar (expulsion) dan keropos.</p>

  </details>

  <details>
  <summary><h3>E. Upslope, downslope, dan kontrol pemanasan bertahap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan upslope, downslope, dan kontrol pemanasan bertahap secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur kenaikan arus landai (upslope) untuk menyesuaikan permukaan pelat tidak rata atau berlapis seng serta penurunan landai (downslope) untuk mencegah retak dingin.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengatur kenaikan arus landai (upslope) untuk menyesuaikan permukaan pelat tidak rata atau berlapis seng serta penurunan landai (downslope) untuk mencegah retak dingin.</li>

    <li>Parameter dan konsep kunci: Upslope time (siklus); arus awal (start current %); downslope time.</li>

    <li>Prosedur penerapan dan validasi: Aktifkan upslope 2–4 siklus pada pelat baja galvanis atau proyeksi besar agar lapisan seng/oksida tersingkir mulus sebelum arus puncak mengalir.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Upslope time (siklus); arus awal (start current %); downslope time; arus akhir; mitigasi percikan awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan upslope 2–4 siklus pada pelat baja galvanis atau proyeksi besar agar lapisan seng/oksida tersingkir mulus sebelum arus puncak mengalir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan upslope 3 siklus (dari 50% ke 100% arus puncak) pada baja berlapis seng 1,4 mm memangkas frekuensi percikan permukaan (surface splash) dari 14% titik menjadi &lt; 1%. Latihan: buat sketsa profil gelombang I-F-t lengkap untuk pelat berlapis.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan post-heat tempering khusus baja press-hardened (PHS) dibahas di Bab 10C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menjadi acuan pemrograman kontroler las Bab 5C. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan downslope pada paduan aluminium tipis yang sangat peka retak pembekuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Resistance Spot Welding (RSW) pada Baja Lembaran Body Shop</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas standar prosedur RSW untuk dua hingga tiga lembaran baja karbon rendah (ISO 14373:2015), diameter nugget, jarak pitch, dan jendela pengelasan.</p>

  <details>
  <summary><h3>A. Ukuran nugget standar d = 5√t dan ketebalan referensi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan ukuran nugget standar d = 5√t dan ketebalan referensi secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung diameter nugget sasaran (minimum dan setup) sesuai standar ISO 14373:2015 untuk lembaran baja sama tebal maupun berbeda ketebalan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung diameter nugget sasaran (minimum dan setup) sesuai standar ISO 14373:2015 untuk lembaran baja sama tebal maupun berbeda ketebalan.</li>

    <li>Parameter dan konsep kunci: Ketebalan lembaran referensi t (mm); diameter awal set-up d = 5√t; diameter minimum produksi d_min = 3,5√t hingga 4√t.</li>

    <li>Prosedur penerapan dan validasi: Untuk dua lembaran berbeda tebal, selalu pakai tebal pelat yang lebih tipis sebagai referensi t.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan lembaran referensi t (mm); diameter awal set-up d = 5√t; diameter minimum produksi d_min = 3,5√t hingga 4√t; rasio ketebalan maks. 3:1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua lembaran berbeda tebal, selalu pakai tebal pelat yang lebih tipis sebagai referensi t; pada tiga lembaran bertumpuk, rujuk ketebalan minimum setiap pasangan sambungan (total tebal ≤ 9 mm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan dua lembaran baja lunak 1,2 mm, diameter set-up adalah d = 5 × √1,2 = 5,48 mm (tip Ø 5,5–6,0 mm), dengan batas minimum produksi ~3,8–4,4 mm. Latihan: hitung d dan d_min untuk tumpukan 0,8 mm + 1,8 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk baja kekuatan tinggi ultra (UHSS) dan aluminium, aturan diameter disesuaikan standar pabrikan otomotif.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada ISO 14373:2015 (Resistance welding — Procedure for spot welding of uncoated and coated low carbon steels). <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tebal pelat yang lebih tebal sebagai acuan perhitungan diameter tip dan arus sehingga pelat tipis mengalami indentasi dalam.</p>

  </details>

  <details>
  <summary><h3>B. Efek shunting arus listrik dan jarak antar-titik (weld pitch)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan efek shunting arus listrik dan jarak antar-titik (weld pitch) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kebocoran sebagian arus melalui titik las sebelumnya yang telah terbentuk apabila jarak antar-titik terlalu rapat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis kebocoran sebagian arus melalui titik las sebelumnya yang telah terbentuk apabila jarak antar-titik terlalu rapat.</li>

    <li>Parameter dan konsep kunci: Weld pitch p (mm); jarak minimum p_min ≈ 3d hingga 4d; arus shunting I_shunt.</li>

    <li>Prosedur penerapan dan validasi: Rancang flensa desain dengan jarak pitch minimum sesuai tabel ISO 14373.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Weld pitch p (mm); jarak minimum p_min ≈ 3d hingga 4d; arus shunting I_shunt; toleransi posisi titik (± 10%–20%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang flensa desain dengan jarak pitch minimum sesuai tabel ISO 14373; bila jarak terpaksa diperkecil, kompensasi dengan menaikkan arus 5%–15% pada titik kedua dan seterusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua titik las berjarak hanya 10 mm pada pelat 1,0 mm (d = 5,0 mm) mengalami penurunan diameter nugget titik kedua sebesar 28% akibat shunting; memperlebar pitch ke 18 mm memulihkan ukuran nugget penuh. Latihan: hitung pitch minimum untuk pelat 1,6 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis shunting kompleks pada sambungan box-section tertutup 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan aturan geometri desain flensa otomotif pada Bab 11A sesuai ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengelas ulang di sebelah titik cacat dalam jarak &lt; 2d tanpa memperhitungkan shunting yang membuat titik perbaikan ikut gagal.</p>

  </details>

  <details>
  <summary><h3>C. Jarak tepi flensa (edge distance) dan geometri flange</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan jarak tepi flensa (edge distance) dan geometri flange secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan jarak minimum dari pusat titik las ke tepi bebas pelat agar logam cair tidak menerobos keluar ke samping.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menetapkan jarak minimum dari pusat titik las ke tepi bebas pelat agar logam cair tidak menerobos keluar ke samping.</li>

    <li>Parameter dan konsep kunci: Edge distance e (mm); batas minimum e ≥ 1,25·d (ISO 14373); lebar flensa total minimum.</li>

    <li>Prosedur penerapan dan validasi: Verifikasi gambar desain flensa terhadap rumus e ≥ 1,25·d (praktik aman otomotif sering memakai 1,5·d untuk mengakomodasi toleransi robot).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Edge distance e (mm); batas minimum e ≥ 1,25·d (ISO 14373); lebar flensa total minimum; penguatan mekanis tepi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi gambar desain flensa terhadap rumus e ≥ 1,25·d (praktik aman otomotif sering memakai 1,5·d untuk mengakomodasi toleransi robot); tambahkan koreksi offset bila mendekati sudut tikungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pelat 1,0 mm (d = 5,0 mm), jarak tepi minimum adalah 1,25 × 5,0 = 6,25 mm, sehingga lebar flensa rata minimum minimal 13–15 mm. Latihan: evaluasi kelayakan flensa selebar 10 mm pada pelat 1,2 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketentuan kekuatan lelah sambungan tepi pelat dibahas dalam mekanika struktur bodi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tata letak titik pitch (Bab 3B) menurut ISO 14373:2015 dan AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan titik las terlalu dekat tepi flensa sehingga dinding samping meleleh terbuka dan menyebabkan expulsion ke luar.</p>

  </details>

  <details>
  <summary><h3>D. Pemetaan lobe pengelasan (weldability lobe diagram)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemetaan lobe pengelasan (weldability lobe diagram) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kurva batas bawah (minimum nugget / no-weld) dan batas atas (expulsion) pada bidang Arus vs Waktu untuk menentukan rentang operasi aman.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membangun kurva batas bawah (minimum nugget / no-weld) dan batas atas (expulsion) pada bidang Arus vs Waktu untuk menentukan rentang operasi aman.</li>

    <li>Parameter dan konsep kunci: Batas arus bawah I_min; batas arus atas I_exp; lebar jendela arus ΔI = I_exp − I_min (target ≥ 1,5–2,0 kA).</li>

    <li>Prosedur penerapan dan validasi: Uji matriks arus-waktu bertahap, lakukan uji kupas/pahat untuk memastikan diameter nugget melewati d_min tanpa percikan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas arus bawah I_min; batas arus atas I_exp; lebar jendela arus ΔI = I_exp − I_min (target ≥ 1,5–2,0 kA); kondisi uji kupas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji matriks arus-waktu bertahap, lakukan uji kupas/pahat untuk memastikan diameter nugget melewati d_min tanpa percikan; pilih titik kerja nominal di tengah-tengah zona aman lobe.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pelat baja berlapis seng 1,0 mm dengan waktu 10 siklus, I_min = 7,2 kA dan I_exp = 9,4 kA, memberi lobe selebar 2,2 kA. Titik kerja produksi dipasang pada 8,3 kA agar tahan terhadap keausan elektroda. Latihan: diagnosis lobe sempit (&lt; 0,8 kA).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode statistik pengujian berulang untuk validasi produksi massal dijelaskan di Bab 13D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan fisika panas (Bab 1A) dengan kontrol kualitas produksi body shop (Bab 11A). <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan arus produksi tepat di ambang bawah lobe sehingga keausan tip kecil saja langsung memicu gagal tarik/stick weld.</p>

  </details>

  <details>
  <summary><h3>E. Pengelasan tumpukan tiga lembaran (3-sheet stack-up)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengelasan tumpukan tiga lembaran (3-sheet stack-up) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola ketidakseimbangan distribusi panas saat menyambung tiga pelat dengan kombinasi ketebalan tidak simetris (mis. tipis–tebal–tebal).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengelola ketidakseimbangan distribusi panas saat menyambung tiga pelat dengan kombinasi ketebalan tidak simetris (mis. tipis–tebal–tebal).</li>

    <li>Parameter dan konsep kunci: Rasio ketebalan 3-stack; efek pendinginan pelat luar tipis; pergeseran pusat termal nugget.</li>

    <li>Prosedur penerapan dan validasi: Gunakan gaya tekan lebih tinggi dan waktu las lebih panjang (atau pulsasi).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio ketebalan 3-stack; efek pendinginan pelat luar tipis; pergeseran pusat termal nugget; kompensasi tip berbeda diameter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan gaya tekan lebih tinggi dan waktu las lebih panjang (atau pulsasi); bila pelat tipis berada di luar, pilih tip sedikit lebih kecil di sisi tebal atau alihkan sebagian energi untuk mengimbangi antarmuka dingin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tumpukan 0,7 mm + 1,5 mm + 1,5 mm memerlukan pengamatan makro penampang pada kedua bidang fusi sekaligus untuk memastikan penetrasi nugget minimal 20% masuk ke pelat tipis 0,7 mm. Latihan: rancang parameter uji awal untuk tumpukan 1,0 + 1,2 + 2,0 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggabungan tiga logam berbeda jenis (baja–Al–Mg) tidak termasuk cakupan standar ISO 14373.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan melengkapi batas ketebalan maksimal 9 mm pada ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji kupas satu sisi antarmuka luar sehingga tidak menyadari sisi antarmuka satunya hanya menempel lemah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Material, Geometri, dan Pendinginan Elektroda (ISO 5182)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pemilihan paduan tembaga elektroda, geometri muka kontak (truncated cone, dome, radius), pemotongan ulang (tip dressing), dan manajemen pendinginan.</p>

  <details>
  <summary><h3>A. Klasifikasi paduan tembaga elektroda (RWMA Group A &amp; ISO 5182)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan klasifikasi paduan tembaga elektroda (rwma group a &amp; iso 5182) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara Cu-Cr-Zr (Kelas 2), Cu-Be-Co (Kelas 3), dan tembaga dispersi oksida Al₂O₃ (glidcop) berdasarkan kekerasan suhu tinggi dan konduktivitas listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memilih antara Cu-Cr-Zr (Kelas 2), Cu-Be-Co (Kelas 3), dan tembaga dispersi oksida Al₂O₃ (glidcop) berdasarkan kekerasan suhu tinggi dan konduktivitas listrik.</li>

    <li>Parameter dan konsep kunci: RWMA Class 2 (CuCr1Zr, IACS ~75%–85%); Class 20 (Cu-Al₂O₃); suhu pelunakan.</li>

    <li>Prosedur penerapan dan validasi: Gunakan Cu-Cr-Zr untuk baja karbon dan baja galvanis umum.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RWMA Class 2 (CuCr1Zr, IACS ~75%–85%); Class 20 (Cu-Al₂O₃); suhu pelunakan; kekerasan Rockwell B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Cu-Cr-Zr untuk baja karbon dan baja galvanis umum; gunakan Cu-Al₂O₃ (dispersion-strengthened copper) saat mengelas baja berlapis seng/aluminium secara intensif untuk menekan paduan kuningan (alloying) dan keausan jamur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jalur baja galvanis panas, elektroda Cu-Cr-Zr memerlukan dressing setiap 150 titik, sedangkan tip Cu-Al₂O₃ tahan hingga 400–500 titik sebelum diameter muka membesar &gt; 20%. Latihan: bandingkan biaya total elektroda per 10.000 titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Elektroda logam tahan api (tungsten/molibdenum) khusus micro-welding disinggung di Bab 9D.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan rujukan material elektroda pada AWS C1.1M/C1.1:2019-AMD1 dan ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tembaga elektrolitik murni sebagai elektroda las titik yang langsung melebar pipih (mushrooming) setelah puluhan titik.</p>

  </details>

  <details>
  <summary><h3>B. Geometri ujung elektroda: Truncated Cone, Dome, dan Radius</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan geometri ujung elektroda: truncated cone, dome, dan radius secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kepekaan terhadap ketidaksejajaran sudut (misalignment), kemudahan dressing, dan konsentrasi kerapatan arus pada tiap profil tip.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan kepekaan terhadap ketidaksejajaran sudut (misalignment), kemudahan dressing, dan konsentrasi kerapatan arus pada tiap profil tip.</li>

    <li>Parameter dan konsep kunci: Tipe A (pointed), Tipe B (dome/ball nose), Tipe C (flat), Tipe D (offset), Tipe E (truncated cone 45°/120°); diameter muka d_e..</li>

    <li>Prosedur penerapan dan validasi: Pilih truncated cone (tipe E) untuk kemudahan kendali diameter kontak konstan pada robot yang selaras baik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tipe A (pointed), Tipe B (dome/ball nose), Tipe C (flat), Tipe D (offset), Tipe E (truncated cone 45°/120°); diameter muka d_e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih truncated cone (tipe E) untuk kemudahan kendali diameter kontak konstan pada robot yang selaras baik; pilih radius/dome untuk akses ruang sempit atau bila sudut gun sering sedikit miring.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Muka truncated cone Ø 6,0 mm menjaga rapat arus konstan pada 280 A/mm² saat mengelas pelat 1,4 mm, tetapi sudut miring &gt; 3° membuat bekas indentasi berbentuk bulan sabit yang merusak nugget. Latihan: pilih geometri tip untuk sudut flensa miring 5°.</p>

  <h4>Batas Cakupan</h4>
  <p>Roda elektroda khusus seam welding dibahas terpisah pada Bab 6A.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan hubungan langsung d_e = d = 5√t pada Bab 3A menurut ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tip datar lebar (tipe C) di kedua sisi tanpa pemusatan arus sehingga energi tersebar dan gagal membentuk nugget.</p>

  </details>

  <details>
  <summary><h3>C. Sistem pendinginan air internal dan pencegahan gelembung uap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan sistem pendinginan air internal dan pencegahan gelembung uap secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang posisi pipa pengumpan air (water tube) agar aliran menumbuk langsung dinding belakang muka kerja elektroda tanpa jeda udara.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang posisi pipa pengumpan air (water tube) agar aliran menumbuk langsung dinding belakang muka kerja elektroda tanpa jeda udara.</li>

    <li>Parameter dan konsep kunci: Jarak ujung pipa air ke permukaan dalam tip (≤ 3–5 mm); laju alir minimum 4–6 L/min; ΔT air masuk-keluar ≤ 5–10 °C.</li>

    <li>Prosedur penerapan dan validasi: Verifikasi ujung water tube tidak terpotong terlalu pendek atau terjepit.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak ujung pipa air ke permukaan dalam tip (≤ 3–5 mm); laju alir minimum 4–6 L/min; ΔT air masuk-keluar ≤ 5–10 °C; kualitas air bebas kerak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ujung water tube tidak terpotong terlalu pendek atau terjepit; gunakan pemantauan flow switch otomatis pada lini robotik agar mesin berhenti saat saluran air tersumbat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jarak water tube yang mundur 15 mm dari dasar tip menciptakan kantong air diam (dead zone) yang mendidih, menaikkan suhu muka elektroda &gt; 250 °C dan memangkas umur tip hingga 60%. Latihan: susun daftar inspeksi aliran air harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Perancangan chiller pendingin sentral pabrik dibahas pada disiplin Termofluida.</p>

  <h4>Keterkaitan</h4>
  <p>Mengendalikan rugi konduksi dan keausan termal pada Bab 1D sesuai AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai selang air terlalu kecil atau air sadah tanpa pengolahan sehingga kerak kapur menyumbat lubang sempit elektroda.</p>

  </details>

  <details>
  <summary><h3>D. Mekanisme keausan jamur (mushrooming) dan kompensasi stepper arus</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan mekanisme keausan jamur (mushrooming) dan kompensasi stepper arus secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pelebaran diameter muka tip selama produksi dan strategi peningkatan arus bertahap (current stepper) untuk menjaga rapat arus konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis pelebaran diameter muka tip selama produksi dan strategi peningkatan arus bertahap (current stepper) untuk menjaga rapat arus konstan.</li>

    <li>Parameter dan konsep kunci: Laju pelebaran diameter d_e; batas penggantian (maks. +20%–25% dari diameter awal); profil stepper linier/bertahap..</li>

    <li>Prosedur penerapan dan validasi: Pantau kurva keausan tip per 100 titik pada uji kualifikasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju pelebaran diameter d_e; batas penggantian (maks. +20%–25% dari diameter awal); profil stepper linier/bertahap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau kurva keausan tip per 100 titik pada uji kualifikasi; atur kenaikan arus otomatis (mis. +10%–20% sepanjang 1000–2000 titik) diikuti jadwal tip dressing otomatis sebelum diameter melampaui batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pelat baja galvanis 1,0 mm, pelebaran muka tip dari 5,0 mm ke 6,2 mm (+24% diameter, +54% luas kontak) menurunkan rapat arus sebesar 35%. Stepper arus menaikkan I dari 8,0 kA ke 9,6 kA secara bertahap. Latihan: hitung penurunan rapat arus saat d_e naik dari 6,0 mm ke 7,5 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Sensor optik pengukur diameter tip waktu nyata dibahas ringkas di Bab 14C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi jendela pengelasan lobe Bab 3D dan prosedur kontrol robotik Bab 11B. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan stepper arus agresif melampaui kapasitas pendinginan elektroda sehingga justru mempercepat kerusakan tip dan expulsion.</p>

  </details>

  <details>
  <summary><h3>E. Prosedur pemotongan ulang (tip dressing) dan perawatan cap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan prosedur pemotongan ulang (tip dressing) dan perawatan cap secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan interval pengasahan pisau tip dresser otomatis, geometri pisau potong, serta pemeriksaan kesejajaran dan bebas retak pada elektroda.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menetapkan interval pengasahan pisau tip dresser otomatis, geometri pisau potong, serta pemeriksaan kesejajaran dan bebas retak pada elektroda.</li>

    <li>Parameter dan konsep kunci: Interval dressing (100–300 titik); kehilangan panjang per dressing (0,1–0,2 mm); pisau karbida ganda.</li>

    <li>Prosedur penerapan dan validasi: Gunakan tip dresser pneumatik/elektrik putar ganda pada sel robotik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval dressing (100–300 titik); kehilangan panjang per dressing (0,1–0,2 mm); pisau karbida ganda; alignment pin uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tip dresser pneumatik/elektrik putar ganda pada sel robotik; verifikasi permukaan hasil potong simetris dan sejajar dengan kertas karbon (carbon imprint test) sebelum produksi kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggantian kikir tangan manual dengan unit automatic tip dresser menjaga profil truncated cone konsisten 100% dan menekan tingkat perbaikan titik las (rework) dari 2,4% menjadi 0,3%. Latihan: buat SOP pemeriksaan carbon imprint mingguan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manajemen stok gudang perkakas pisau potong.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi kunci keandalan jangka panjang lini otomatis di Bab 11B. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasah tip menggunakan kikir manual tidak rata sehingga bidang kontak kedua tip tidak sejajar dan menimbulkan percikan miring.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sumber Daya Listrik: AC 50/60 Hz, MFDC, dan Kapasitor Discharge</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan karakteristik catu daya AC satu fasa tradisional, inverter frekuensi menengah (MFDC 1000 Hz), dan pengelasan pelepasan kapasitor (CD).</p>

  <details>
  <summary><h3>A. Sistem AC konvensional 50/60 Hz dan faktor daya rendah</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan sistem ac konvensional 50/60 hz dan faktor daya rendah secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kinerja transformator las titik satu fasa dengan kontrol sudut penyalaan SCR (phase shift), jeda titik nol arus, serta kebutuhan daya puncak tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis kinerja transformator las titik satu fasa dengan kontrol sudut penyalaan SCR (phase shift), jeda titik nol arus, serta kebutuhan daya puncak tinggi.</li>

    <li>Parameter dan konsep kunci: Arus AC RMS; jeda titik nol tiap 10 ms (50 Hz); faktor daya cos φ (0,4–0,7).</li>

    <li>Prosedur penerapan dan validasi: Gunakan sistem AC untuk aplikasi bengkel ringan atau anggaran awal terbatas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus AC RMS; jeda titik nol tiap 10 ms (50 Hz); faktor daya cos φ (0,4–0,7); arus puncak transien; beban tak seimbang jaringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sistem AC untuk aplikasi bengkel ringan atau anggaran awal terbatas; perhitungkan ukuran kabel penyuplai primer lebih besar guna mengimbangi beban satu fasa dan drop tegangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua mesin AC 50 Hz yang menyala bersamaan pada fasa tunggal menyebabkan drop tegangan jaringan 8%, memangkas arus las aktual dan menurunkan diameter nugget hingga 1,5 mm pada unit kedua. Latihan: identifikasi gejala gangguan fasa AC.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan arus hubung singkat jaringan gardu induk berada di ranah Teknik Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding dasar menuju keunggulan teknologi MFDC (Bab 5B) sesuai AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan pembacaan arus puncak terhadap arus RMS pada meteran AC saat menulis parameter standar.</p>

  </details>

  <details>
  <summary><h3>B. Teknologi MFDC (1000 Hz) untuk efisiensi energi dan kontrol presisi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan teknologi mfdc (1000 hz) untuk efisiensi energi dan kontrol presisi secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan inverter 3-fasa yang menyearahkan arus sekunder DC stabil dengan resolusi kendali 1 milidetik tanpa jeda titik nol.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan keunggulan inverter 3-fasa yang menyearahkan arus sekunder DC stabil dengan resolusi kendali 1 milidetik tanpa jeda titik nol.</li>

    <li>Parameter dan konsep kunci: Frekuensi switching 1000 Hz (resolusi 1 ms); arus sekunder DC kontinu; faktor daya &gt; 0,95.</li>

    <li>Prosedur penerapan dan validasi: Pilih MFDC untuk robot otomotif, baja kekuatan tinggi (AHSS), dan aluminium karena panas dihasilkan tanpa henti (heating efficiency +20%–30%) dan beban jaringan seimbang pada 3 fasa.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi switching 1000 Hz (resolusi 1 ms); arus sekunder DC kontinu; faktor daya &gt; 0,95; efisiensi beban tinggi; berat trafo ringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih MFDC untuk robot otomotif, baja kekuatan tinggi (AHSS), dan aluminium karena panas dihasilkan tanpa henti (heating efficiency +20%–30%) dan beban jaringan seimbang pada 3 fasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan dari gun AC 50 Hz ke MFDC 1000 Hz pada lini robotik body shop memangkas massa trafo di pergelangan robot sebesar 45%, menurunkan kebutuhan arus efektif ~18%, dan meniadakan lonjakan beban fasa tunggal. Latihan: hitung penghematan kebutuhan kVA total pada 10 stasiun robot.</p>

  <h4>Batas Cakupan</h4>
  <p>Skema internal IGBT inverter dan filter EMI tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong pemodelan kurva resistansi dinamis cepat (Bab 1C) menurut AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kabel sekunder terlalu panjang yang menambah resistansi parasit dan memicu panas berlebih pada trafo DC.</p>

  </details>

  <details>
  <summary><h3>C. Kapasitor Discharge (CD) untuk projection dan logam konduktif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kapasitor discharge (cd) untuk projection dan logam konduktif secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan prinsip penyimpanan energi pada bank kapasitor dan pelepasan pulsa arus sangat tinggi dalam hitungan milidetik (5–20 ms).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan prinsip penyimpanan energi pada bank kapasitor dan pelepasan pulsa arus sangat tinggi dalam hitungan milidetik (5–20 ms).</li>

    <li>Parameter dan konsep kunci: Energi simpanan E = ½·C·V² (J); puncak arus ekstrem (50–150 kA); durasi pulsa sangat pendek.</li>

    <li>Prosedur penerapan dan validasi: Atur tegangan pengisian V dan kapasitas C untuk menghasilkan energi E tetap.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi simpanan E = ½·C·V² (J); puncak arus ekstrem (50–150 kA); durasi pulsa sangat pendek; pemusatan panas murni di proyeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur tegangan pengisian V dan kapasitas C untuk menghasilkan energi E tetap; gunakan CD saat mengelas mur proyeksi presisi, tembaga, atau kuningan di mana panas tidak boleh menyebar ke badan komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan baut proyeksi M8 pada baja berkekuatan tinggi dengan CD (1000 J dalam 8 ms) melebur proyeksi tuntas tanpa memicu annealing pada ulir atau distorsi permukaan luar pelat. Latihan: hitung energi tersimpan pada bank kapasitor 20.000 μF yang diisi 400 V.</p>

  <h4>Batas Cakupan</h4>
  <p>Keselamatan pengosongan muatan kapasitor dibahas pada Bab 12D.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan aplikasi projection welding pada Bab 7A. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan waktu pengisian ulang terlalu cepat pada siklus tinggi sehingga tegangan tembak turun dan kekuatan sambungan melemah.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran arus sekunder sejati dan sensor Rogowski coil</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengukuran arus sekunder sejati dan sensor rogowski coil secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja koil Rogowski dan voltmeter ujung elektroda untuk memverifikasi arus RMS aktual secara bebas gangguan medan induksi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan prinsip kerja koil Rogowski dan voltmeter ujung elektroda untuk memverifikasi arus RMS aktual secara bebas gangguan medan induksi.</li>

    <li>Parameter dan konsep kunci: Rogowski coil (output mV/kA); weld checker; impedansi rangkaian sekunder Z.</li>

    <li>Prosedur penerapan dan validasi: Pasang koil Rogowski melingkari shank elektroda atau kabel sekunder dengan posisi bebas getaran.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rogowski coil (output mV/kA); weld checker; impedansi rangkaian sekunder Z; kalibrasi kompensasi induktansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang koil Rogowski melingkari shank elektroda atau kabel sekunder dengan posisi bebas getaran; bandingkan pembacaan arus aktual dengan setpoint kontroler minimal setiap awal shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Weld checker menunjukkan arus aktual hanya 7,4 kA saat layar kontroler meminta 9,0 kA akibat sambungan shunt tembaga kendor yang menaikkan resistansi kontak. Perbaikan sambungan memulihkan arus ke 8,9 kA. Latihan: buat SOP verifikasi arus dengan weld checker.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip metrologi ketidakpastian instrumen secara umum dibahas di rumpun Metrologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan data bagi pemantauan mutu daring Bab 14A sesuai ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca arus sisi primer transformator tanpa mempertimbangkan rasio belitan dan perubahan efisiensi saat menilai arus pengelasan.</p>

  </details>

  <details>
  <summary><h3>E. Konsep impedansi loop sekunder (throat depth &amp; clearance)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan konsep impedansi loop sekunder (throat depth &amp; clearance) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pengaruh luas bukaan lengan (throat depth) dan masuknya material feromagnetik ke dalam ruang rahang terhadap penurunan arus las.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengevaluasi pengaruh luas bukaan lengan (throat depth) dan masuknya material feromagnetik ke dalam ruang rahang terhadap penurunan arus las.</li>

    <li>Parameter dan konsep kunci: Induktansi loop L; reaktansi induktif X_L = 2πfL; efek pengurangan arus oleh benda baja di dalam throat (choking effect)..</li>

    <li>Prosedur penerapan dan validasi: Gunakan ukuran throat sependek mungkin sesuai geometri benda kerja.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi loop L; reaktansi induktif X_L = 2πfL; efek pengurangan arus oleh benda baja di dalam throat (choking effect).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ukuran throat sependek mungkin sesuai geometri benda kerja; apabila benda baja harus masuk dalam ke rahang mesin AC, gunakan mode kompensasi arus otomatis (constant current control / CCC).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memasukkan rangka mobil baja sejauh 400 mm ke dalam throat gun AC 50 Hz menurunkan arus las dari 10,5 kA menjadi 7,8 kA (−26%). Peralihan ke MFDC (DC bebas reaktansi induktif) menghilangkan efek tersebut secara tuntas. Latihan: bandingkan penurunan arus AC vs MFDC pada throat panjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalkulasi distribusi medan elektromagnetik Maxwell 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan memandu pemilihan gun rangka C/X pada Bab 11B. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek choking saat mengelas titik terdalam pada kotak panel baja sehingga bagian dalam mengalami stick weld.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Seam Welding (RSEW): Las Jahit Kontinu Kedap Cairan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas prinsip pengelasan jahit menggunakan dua roda elektroda berputar, kecepatan keliling, overlap titik, serta aplikasi tangki bahan bakar dan drum baja.</p>

  <details>
  <summary><h3>A. Prinsip dasar seam welding dan desain roda elektroda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan prinsip dasar seam welding dan desain roda elektroda secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana dua roda paduan tembaga berputar mentransfer arus dan gaya secara kontinu sambil membentuk rangkaian titik las yang saling tumpang tindih.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan bagaimana dua roda paduan tembaga berputar mentransfer arus dan gaya secara kontinu sambil membentuk rangkaian titik las yang saling tumpang tindih.</li>

    <li>Parameter dan konsep kunci: Diameter roda elektroda (150–300 mm); lebar muka tapak (4–12 mm); jenis penggerak (knurl drive vs shaft drive).</li>

    <li>Prosedur penerapan dan validasi: Pilih lebar tapak roda proporsional terhadap ketebalan pelat (sekitar 4,5√t–5√t).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter roda elektroda (150–300 mm); lebar muka tapak (4–12 mm); jenis penggerak (knurl drive vs shaft drive); pendinginan air internal/eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih lebar tapak roda proporsional terhadap ketebalan pelat (sekitar 4,5√t–5√t); gunakan penggerak knurl bila kecepatan permukaan harus konstan meski diameter roda mengecil akibat pembubutan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan drum baja 1,0 mm memakai roda Cu-Cr-Zr Ø 200 mm lebar tapak 5,5 mm dengan knurl drive yang menjaga kecepatan linier konstan 2,5 m/min sepanjang umur pakai roda hingga Ø 160 mm. Latihan: hitung perubahan kecepatan permukaan jika memakai shaft drive tanpa koreksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian desain mekanisme bantalan roda tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan konsep las titik Bab 1A ke proses kontinu sesuai AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pendinginan eksternal semprotan air langsung pada zona sambungan sehingga memicu perubahan kekerasan dan korosi permukaan.</p>

  </details>

  <details>
  <summary><h3>B. Pengaturan overlapping nugget untuk sambungan kedap (leak-tight)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengaturan overlapping nugget untuk sambungan kedap (leak-tight) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi pulsa arus dan kecepatan jalan agar titik-titik nugget berurutan bertumpang tindih sebesar 25%–50% untuk menjamin kekedapan gas/cairan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung frekuensi pulsa arus dan kecepatan jalan agar titik-titik nugget berurutan bertumpang tindih sebesar 25%–50% untuk menjamin kekedapan gas/cairan.</li>

    <li>Parameter dan konsep kunci: Persentase overlap O_L (%); kecepatan jalan v (mm/min); waktu on/off pulsa (t_on + t_off).</li>

    <li>Prosedur penerapan dan validasi: Gunakan persamaan jumlah pulsa per 25 mm dan pastikan jarak pusat ke pusat lebih kecil daripada diameter nugget (p &lt; 0,75·d untuk kedap cairan). Gunakan arus kontinu hanya untuk kecepatan sangat tinggi pada pelat tipis.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase overlap O_L (%); kecepatan jalan v (mm/min); waktu on/off pulsa (t_on + t_off); jarak antar pusat nugget.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan jumlah pulsa per 25 mm dan pastikan jarak pusat ke pusat lebih kecil daripada diameter nugget (p &lt; 0,75·d untuk kedap cairan). Gunakan arus kontinu hanya untuk kecepatan sangat tinggi pada pelat tipis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelat tangki bahan bakar 1,2 mm (d = 5,5 mm) dengan siklus 2 on / 2 off pada 50 Hz (12,5 pulsa/detik) dan kecepatan v = 2,2 m/min (36,7 mm/s) memberi jarak antar titik 2,9 mm (overlap ~47%, kedap bensin). Latihan: hitung v maksimum agar overlap ≥ 30%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelasan jahit foil tipis (&lt; 0,2 mm) memerlukan frekuensi tinggi khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri titik Bab 3A dengan kontrol siklus Bab 2B menurut AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan kecepatan putar roda tanpa memperpendek jeda off-time sehingga titik las terputus-putus dan tangki bocor saat uji tekan.</p>

  </details>

  <details>
  <summary><h3>C. Mash seam welding untuk sambungan tipis rata (blank tailoring)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan mash seam welding untuk sambungan tipis rata (blank tailoring) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan teknik penyambungan dua pelat dengan tumpang tindih kecil (1–2× tebal pelat) yang digilas rata oleh gaya roda tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan teknik penyambungan dua pelat dengan tumpang tindih kecil (1–2× tebal pelat) yang digilas rata oleh gaya roda tinggi.</li>

    <li>Parameter dan konsep kunci: Overlap awal kecil (1,5–3 mm); ketebalan hasil akhir (~1,1–1,25× tebal pelat asli); gaya tekan tinggi..</li>

    <li>Prosedur penerapan dan validasi: Atur pemotongan tepi pelat sangat presisi dan klem kuat agar tidak bergeser saat digilas roda.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overlap awal kecil (1,5–3 mm); ketebalan hasil akhir (~1,1–1,25× tebal pelat asli); gaya tekan tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur pemotongan tepi pelat sangat presisi dan klem kuat agar tidak bergeser saat digilas roda; terapkan arus tinggi terkendali untuk menyatukan dan meratakan zona sambung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembuatan panel atap dan pintu otomotif (tailor welded blanks) memakai mash seam welding menyambung baja 0,8 mm ke 1,2 mm sehingga permukaan siap dicap press tanpa lonjakan ketebalan mencolok. Latihan: identifikasi penyebab utama pelat meleset saat proses mash.</p>

  <h4>Batas Cakupan</h4>
  <p>Laser tailor welded blank (TWB) dibahas pada Blueprint Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi opsi alternatif terhadap lap seam standar (Bab 6B). <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tumpang tindih terlalu lebar (&gt; 3t) sehingga roda gagal meratakan bahan dan menimbulkan retak tepi saat stamping.</p>

  </details>

  <details>
  <summary><h3>D. Pengendalian keausan roda, pembubutan, dan pembersihan knurl</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengendalian keausan roda, pembubutan, dan pembersihan knurl secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang prosedur perawatan berkala pada permukaan roda untuk mencegah menempelnya lapisan seng/timah dan menjaga lebar jalur las seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang prosedur perawatan berkala pada permukaan roda untuk mencegah menempelnya lapisan seng/timah dan menjaga lebar jalur las seragam.</li>

    <li>Parameter dan konsep kunci: Radius mahkota roda; laju keausan tapak; alat scrapper/knurl dress.</li>

    <li>Prosedur penerapan dan validasi: Lakukan pembersihan kontaminan permukaan secara otomatis memakai roda knurl pengikis dan jadwalkan pembubutan ulang (re-machining) untuk memulihkan lebar muka kerja saat melebar &gt; 20%.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radius mahkota roda; laju keausan tapak; alat scrapper/knurl dress; pengikisan paduan seng.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pembersihan kontaminan permukaan secara otomatis memakai roda knurl pengikis dan jadwalkan pembubutan ulang (re-machining) untuk memulihkan lebar muka kerja saat melebar &gt; 20%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan drum berlapis seng tanpa knurl cleaner menyebabkan penumpukan lapisan paduan yang mengubah profil kontak menjadi tidak rata setelah 150 drum. Pemasangan pembersih otomatis melipatgandakan interval perawatan 4 kali lipat. Latihan: susun jadwal inspeksi diameter roda mingguan.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail perkakas bubut CNC tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan manajemen elektroda titik pada Bab 4E sesuai AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan roda yang sudah bergelombang terus beroperasi hingga kebocoran muncul pada uji tekanan hidrolik akhir.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi industri dan uji kekedapan (pressure/bubble test)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan aplikasi industri dan uji kekedapan (pressure/bubble test) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan seam welding pada tangki bahan bakar, drum kimia, knalpot otomotif, dan kaleng kemasan serta metode pengujian kebocoran 100%.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerapkan seam welding pada tangki bahan bakar, drum kimia, knalpot otomotif, dan kaleng kemasan serta metode pengujian kebocoran 100%.</li>

    <li>Parameter dan konsep kunci: Uji tekan udara-air (bubble test); uji penurunan tekanan (pressure decay); uji kupas potong melintang.</li>

    <li>Prosedur penerapan dan validasi: Gabungkan pengujian destruktif berkala (uji kupas awal/akhir shift) untuk memvalidasi lebar fusi dengan pengujian non-destruktif kekedapan 100% pada jalur akhir produksi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji tekan udara-air (bubble test); uji penurunan tekanan (pressure decay); uji kupas potong melintang; standar API/UN drum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan pengujian destruktif berkala (uji kupas awal/akhir shift) untuk memvalidasi lebar fusi dengan pengujian non-destruktif kekedapan 100% pada jalur akhir produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini produksi tangki bahan bakar 60 L menjalankan pressure decay test pada 0,35 bar selama 15 detik di akhir konveyor; toleransi kebocoran maksimum &lt; 1,5 cm³/min menjamin keselamatan produk sebelum dicat. Latihan: buat peta penyebab kebocoran pada sambungan sudut tangki.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelasan jahit pada radiator dan evaporator aluminium tipis diulas khusus pada Bab 9C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan terhubung dengan uji NDT/DT di Bab 13. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan uji visual semata untuk memastikan kekedapan tangki tanpa uji tekanan atau uji kupas sampel awal shift.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Projection Welding (RPW): Mur, Baut, Stud, dan Embossing</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pemusatan arus dan gaya secara geometris melalui tonjolan (projection) pada mur, baut, sekrup, maupun pelat lembaran tipis.</p>

  <details>
  <summary><h3>A. Prinsip pemusatan panas melalui proyeksi geometris</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan prinsip pemusatan panas melalui proyeksi geometris secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa RPW memakai elektroda datar lebar yang awet sementara konsentrasi arus dan tekanan ditentukan oleh bentuk tonjolan komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan mengapa RPW memakai elektroda datar lebar yang awet sementara konsentrasi arus dan tekanan ditentukan oleh bentuk tonjolan komponen.</li>

    <li>Parameter dan konsep kunci: Tinggi dan diameter proyeksi; laju peluluhan (collapse rate); elektroda datar berpenampang besar.</li>

    <li>Prosedur penerapan dan validasi: Rancang geometri proyeksi agar meluluh merata hanya pada 2–4 siklus pertama setelah arus naik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi dan diameter proyeksi; laju peluluhan (collapse rate); elektroda datar berpenampang besar; keawetan tip tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang geometri proyeksi agar meluluh merata hanya pada 2–4 siklus pertama setelah arus naik; pastikan permukaan elektroda datar sejajar penuh agar pembagian arus ke seluruh titik proyeksi seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mur persegi M8 dengan 4 proyeksi sudut dilas serentak ke pelat 1,5 mm dalam 1 tembakan tunggal (12 kA, 3,5 kN, 8 siklus), menghasilkan pengelasan bersih dengan keausan elektroda 10× lebih lambat dibanding RSW. Latihan: jelaskan keunggulan RPW untuk pengencang tersembunyi.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis tegangan ulir baut pasca-las dibahas dalam Elemen Mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai konsep CD/MFDC Bab 5B–5C sesuai AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan gaya jepit terlalu tinggi pada awal siklus sehingga proyeksi pipih rata sebelum arus sempat meleburkan antarmuka.</p>

  </details>

  <details>
  <summary><h3>B. Desain proyeksi timbul (embossed projection) pada pelat baja</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan desain proyeksi timbul (embossed projection) pada pelat baja secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung diameter dasar, tinggi proyeksi, dan sudut bahu pada pelat yang dicap (stamping) sesuai tebal lembaran referensi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung diameter dasar, tinggi proyeksi, dan sudut bahu pada pelat yang dicap (stamping) sesuai tebal lembaran referensi.</li>

    <li>Parameter dan konsep kunci: Diameter proyeksi D_p; tinggi proyeksi H_p; ketebalan lembaran t.</li>

    <li>Prosedur penerapan dan validasi: Ikuti kaidah geometri AWS C1.1: tinggi proyeksi tipikal ~0,5–0,8× tebal pelat dan diameter dasar ~2,5–3,5× tebal pelat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter proyeksi D_p; tinggi proyeksi H_p; ketebalan lembaran t; proyeksi tunggal vs majemuk (3 titik sebidang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti kaidah geometri AWS C1.1: tinggi proyeksi tipikal ~0,5–0,8× tebal pelat dan diameter dasar ~2,5–3,5× tebal pelat; batasi jumlah proyeksi serentak idealnya 3 titik karena tiga titik selalu membentuk satu bidang rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pelat braket 1,2 mm, proyeksi bundar berukuran D_p = 3,2 mm dan H_p = 0,8 mm menghasilkan area fusi seragam berdiameter ~4,5 mm tanpa cekungan dalam di sisi berlawanan. Latihan: jelaskan risiko ketidakrataan saat memakai 4 proyeksi kaku pada pelat tebal.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain dies pembentuk embossing dibahas dalam rumpun Pembentukan Logam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan distribusi beban sesuai AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat proyeksi terlalu tajam atau tipis yang langsung menguap menjadi percikan hebat saat arus dialirkan.</p>

  </details>

  <details>
  <summary><h3>C. Pengelasan mur dan baut proyeksi (weld nut &amp; weld stud)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengelasan mur dan baut proyeksi (weld nut &amp; weld stud) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur pin pemandu (locating pin) keramik atau baja terisolasi, pencegahan masuknya percikan ke ulir, serta pengecekan kesegarisannya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengatur pin pemandu (locating pin) keramik atau baja terisolasi, pencegahan masuknya percikan ke ulir, serta pengecekan kesegarisannya.</li>

    <li>Parameter dan konsep kunci: Pin pemandu keramik/Si₃N₄ tahan panas; celah pin–ulir; torsi puntir keluar (torque-out).</li>

    <li>Prosedur penerapan dan validasi: Gunakan pin pemandu terisolasi agar arus tidak mengalir melewati dinding ulir mur (shunting).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pin pemandu keramik/Si₃N₄ tahan panas; celah pin–ulir; torsi puntir keluar (torque-out); beban tekan lepas (push-out).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pin pemandu terisolasi agar arus tidak mengalir melewati dinding ulir mur (shunting); lakukan uji push-out dan torque-out destruktif pada sampel awal setiap pergantian lot komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mur proyeksi M6 pada pelat bodi 1,0 mm wajib menahan gaya tekan push-out ≥ 2,8 kN dan torsi putar ≥ 18 N·m tanpa terlepas. Pin keramik tahan aus meniadakan kerusakan ulir akibat percikan arus. Latihan: diagnosis mur yang lepas miring pada satu sudut saja.</p>

  <h4>Batas Cakupan</h4>
  <p>Arc stud welding (busur listrik) dibahas pada literatur pengelasan busur terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan sistem pengumpan mur otomatis pada Bab 7E. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pin pemandu logam tanpa pelapis isolator yang memicu pengelasan pin menyatu dengan ulir mur.</p>

  </details>

  <details>
  <summary><h3>D. Pengelasan proyeksi silang kawat (cross-wire welding)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengelasan proyeksi silang kawat (cross-wire welding) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas proses penyambungan jaring kawat (wire mesh), rak keranjang, dan penguat beton menggunakan kontak silang alami antar-kawat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengulas proses penyambungan jaring kawat (wire mesh), rak keranjang, dan penguat beton menggunakan kontak silang alami antar-kawat.</li>

    <li>Parameter dan konsep kunci: Diameter kawat d_1, d_2; persentase benam (set-down %); gaya tekan proporsional diameter.</li>

    <li>Prosedur penerapan dan validasi: Kendalikan persentase benam (set-down) pada kisaran 20%–35% diameter kawat terkecil untuk mendapatkan kombinasi kekuatan geser tinggi dan tampilan sambungan rapi tanpa rapuh.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter kawat d_1, d_2; persentase benam (set-down %); gaya tekan proporsional diameter; arus sangat cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kendalikan persentase benam (set-down) pada kisaran 20%–35% diameter kawat terkecil untuk mendapatkan kombinasi kekuatan geser tinggi dan tampilan sambungan rapi tanpa rapuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembuatan panel jaring pagar baja Ø 4,0 mm dengan set-down 30% (1,2 mm) dalam waktu 6 siklus menghasilkan kuat geser las melampaui kuat tarik dasar kawat itu sendiri. Latihan: tentukan penyebab patah getas di tepi kawat setelah las.</p>

  <h4>Batas Cakupan</h4>
  <p>Pelapisan seng pasca-las (hot-dip galvanizing) dibahas di rumpun Korosi.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan sumber daya AC/MFDC atau CD sesuai AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa set-down &gt; 50% sehingga penampang kawat terjepit pipih dan mudah patah saat panel ditekuk.</p>

  </details>

  <details>
  <summary><h3>E. Otomatisasi pengumpan mur/baut dan kontrol perpindahan (displacement)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan otomatisasi pengumpan mur/baut dan kontrol perpindahan (displacement) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan pemantauan tinggi luluh proyeksi (displacement sensor) pada kepala las servo sebagai indikasi langsung kualitas pengelasan daring.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengintegrasikan pemantauan tinggi luluh proyeksi (displacement sensor) pada kepala las servo sebagai indikasi langsung kualitas pengelasan daring.</li>

    <li>Parameter dan konsep kunci: Sensor perpindahan linier (LVDT / encoder servo); batas toleransi luluh (0,4–0,8 mm); pengumpan getar (bowl feeder)..</li>

    <li>Prosedur penerapan dan validasi: Atur kontroler untuk membaca selisih tinggi sebelum dan sesudah arus mengalir.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor perpindahan linier (LVDT / encoder servo); batas toleransi luluh (0,4–0,8 mm); pengumpan getar (bowl feeder).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur kontroler untuk membaca selisih tinggi sebelum dan sesudah arus mengalir; bila nilai luluh kurang dari ambang bawah, tandai komponen sebagai dingin/tidak menempel dan picu penolakan otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor LVDT di stasiun pengelasan mur rangka jok otomotif mendeteksi 100% kejadian mur terbalik atau mur hilang sebelum arus dinyalakan, menyelamatkan cetakan elektroda dari kerusakan. Latihan: susun logika deteksi komponen ganda/terbalik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrograman kontrol PLC lanjutan berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan melengkapi kontrol mutu daring Bab 14B. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan pemeriksaan visual luar untuk menilai kekuatan mur proyeksi karena kegagalan ikatan tersembunyi di bawah flens.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Varian Khusus: Flash, Upset, dan High-Frequency Welding</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar terstruktur mengenai varian las resistansi untuk sambungan tumpul (butt joint) batangan, rel kereta api, dan produksi pipa ERW.</p>

  <details>
  <summary><h3>A. Flash butt welding (FBW) untuk sambungan rel dan pelek roda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan flash butt welding (fbw) untuk sambungan rel dan pelek roda secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan dua fase FBW: flashing (peleburan busur mikro penghilang oksida) dan upsetting (penempaan cepat penekan logam kotor keluar).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan dua fase FBW: flashing (peleburan busur mikro penghilang oksida) dan upsetting (penempaan cepat penekan logam kotor keluar).</li>

    <li>Parameter dan konsep kunci: Jarak pembakaran (burn-off); kecepatan flashing; gaya tempa upset (MPa).</li>

    <li>Prosedur penerapan dan validasi: Pastikan kedua permukaan ujung bersih sejajar, nyalakan siklus flashing hingga terbentuk lapisan cair merata, lalu tempa seketika dengan kecepatan dan gaya tinggi agar seluruh oksida terdorong keluar menjadi flash.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak pembakaran (burn-off); kecepatan flashing; gaya tempa upset (MPa); sirip tempa (flash fin) yang dibuang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua permukaan ujung bersih sejajar, nyalakan siklus flashing hingga terbentuk lapisan cair merata, lalu tempa seketika dengan kecepatan dan gaya tinggi agar seluruh oksida terdorong keluar menjadi flash.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyambungan rel kereta api baja paduan tinggi menggunakan unit mobile FBW menghasilkan sambungan bebas inklusi dengan kuat lelah mendekati baja induk setelah sirip flash dipangkas panas (hot trimming). Latihan: bandingkan FBW terhadap las termit di lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi pembangkit daya hidrolik khusus unit rel dibahas pada literatur perkeretaapian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas proses lap joint RSW Bab 1E sesuai AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gaya upset terlalu rendah sehingga oksida dan rongga gas terperangkap di garis tengah sambungan.</p>

  </details>

  <details>
  <summary><h3>B. Upset butt welding untuk kawat, batang, dan gulungan baja</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan upset butt welding untuk kawat, batang, dan gulungan baja secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan upset welding (kontak penuh sejak awal tanpa percikan flashing) terhadap FBW pada penampang berdiameter kecil hingga sedang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan upset welding (kontak penuh sejak awal tanpa percikan flashing) terhadap FBW pada penampang berdiameter kecil hingga sedang.</li>

    <li>Parameter dan konsep kunci: Tekanan kontak awal; pemanasan Joule curah; pelebaran tonjolan (upset bulge).</li>

    <li>Prosedur penerapan dan validasi: Lakukan pemotongan ujung batang tegak lurus dan bersih sebelum penjepitan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan kontak awal; pemanasan Joule curah; pelebaran tonjolan (upset bulge); syarat kerataan ujung batang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemotongan ujung batang tegak lurus dan bersih sebelum penjepitan; alirkan arus sedang hingga zona kontak berpijar plastis, lalu tingkatkan gaya tekan untuk mengunci penyambungan fasa padat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Upset welding pada sambungan ujung kawat tembaga Ø 3 mm di pabrik kabel menghasilkan penyambungan mulus dalam 1,5 detik tanpa memerlukan fluks maupun kawat perak. Latihan: pilih upset vs flash untuk batang Ø 25 mm berkarat.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail permesinan cetakan jepit tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan hukum Joule (Bab 1A) pada sambungan tumpul menurut AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung ujung batang miring atau beroli dengan upset welding sehingga sambungan tidak sejajar dan gagal uji tarik.</p>

  </details>

  <details>
  <summary><h3>C. High-Frequency Resistance Welding (ERW/HFRW) pipa baja</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan high-frequency resistance welding (erw/hfrw) pipa baja secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan efek kulit (skin effect) dan efek kedekatan (proximity effect) arus frekuensi tinggi (100–450 kHz) pada pembuatan pipa baja longitudinal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan efek kulit (skin effect) dan efek kedekatan (proximity effect) arus frekuensi tinggi (100–450 kHz) pada pembuatan pipa baja longitudinal.</li>

    <li>Parameter dan konsep kunci: Frekuensi kerja (150–450 kHz); sudut V konvergensi tepi strip (2°–6°); impeder ferit.</li>

    <li>Prosedur penerapan dan validasi: Atur sudut konvergensi V dan posisi koil/kontak tepat pada jarak optimal dari titik tempa.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi kerja (150–450 kHz); sudut V konvergensi tepi strip (2°–6°); impeder ferit; gulungan tekan (squeeze roll).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur sudut konvergensi V dan posisi koil/kontak tepat pada jarak optimal dari titik tempa; pastikan impeder ferit didinginkan air agar fluks magnet tetap terkonsentrasi memanaskan tepi luar strip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini pipa ERW baja API 5L X65 berkecepatan 40 m/min hanya memanaskan lapisan tipis 0,2 mm di tepi strip baja lalu menekannya rapat, diikuti normalisasi induksi daring (seam annealer) untuk menghapus zona rapuh. Latihan: jelaskan peran impeder ferit di dalam pipa.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem pengelasan pipa SAW berpelat tebal dibahas pada Blueprint Buku 44.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan produksi pipa cepat ERW dari seam welding roda konvensional (Bab 6). <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan impeder ferit terlalu panas (&gt; titik Curie) sehingga daya pemanasan merosot tajam dan memicu cacat cold weld panjang.</p>

  </details>

  <details>
  <summary><h3>D. Kualitas antarmuka, penghilangan flash, dan uji tekuk/flattening</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kualitas antarmuka, penghilangan flash, dan uji tekuk/flattening secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai mutu sambungan tumpul FBW/ERW melalui uji flattening (pipa), uji tarik, uji tekuk sisi, dan pemindaian ultrasonik otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menilai mutu sambungan tumpul FBW/ERW melalui uji flattening (pipa), uji tarik, uji tekuk sisi, dan pemindaian ultrasonik otomatis.</li>

    <li>Parameter dan konsep kunci: Uji flattening API 5L; pemotongan burrs (scarfing) ID/OD; sudut retak bond line.</li>

    <li>Prosedur penerapan dan validasi: Setelah pengelasan, segera potong flash/scarf selagi panas atau gunakan alat pemotong karbida rata permukaan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji flattening API 5L; pemotongan burrs (scarfing) ID/OD; sudut retak bond line; verifikasi ketiadaan penetrasi oksida.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah pengelasan, segera potong flash/scarf selagi panas atau gunakan alat pemotong karbida rata permukaan; verifikasi sampel awal shift dengan uji tekuk balik/flattening.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Standar produksi pipa ERW mensyaratkan sambungan tetap utuh tanpa retak saat ditekan pipih hingga jarak 2/3 diameter luar. Pengujian AUT sepanjang 100% pipa menangkap deviasi daya sesaat. Latihan: susun daftar kriteria gagal uji flattening.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar detail pengujian mekanis API 5L diulas penuh di dokumen resmi API.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan kerangka inspeksi destruktif pada Bab 13. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong scarf pipa terlalu dalam sehingga ketebalan dinding lokal jatuh di bawah batas minimum desain.</p>

  </details>

  <details>
  <summary><h3>E. Batas pemilihan proses tumpul resistansi vs gesek (friction welding)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan batas pemilihan proses tumpul resistansi vs gesek (friction welding) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kebutuhan modal, kebersihan proses, serta kesesuaian penyambungan logam berbeda jenis (baja–aluminium).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan kebutuhan modal, kebersihan proses, serta kesesuaian penyambungan logam berbeda jenis (baja–aluminium).</li>

    <li>Parameter dan konsep kunci: Konsumsi daya puncak; toleransi kotoran permukaan; zona terpengaruh panas (HAZ).</li>

    <li>Prosedur penerapan dan validasi: Gunakan FBW/upset untuk produksi masal batang/pipa baja berkecepatan tinggi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsumsi daya puncak; toleransi kotoran permukaan; zona terpengaruh panas (HAZ); opsi material tak sejenis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan FBW/upset untuk produksi masal batang/pipa baja berkecepatan tinggi; pertimbangkan rotary friction welding (FRW) saat menyambung material sangat berbeda seperti baja ke aluminium atau tembaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyambungan poros baja ke roda turbin paduan nikel lebih andal memakai friction welding karena suhu tetap di bawah titik lebur, menghindari pembentukan intermetalik rapuh yang kerap muncul pada FBW. Latihan: buat matriks seleksi FBW vs FRW vs ERW.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelasan gesek padat (friction stir/rotary) dibahas pada Blueprint Buku 47.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menjaga kejelasan batas cakupan antar-buku dalam rumpun Pengelasan. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan flash butt welding pada pasangan baja–aluminium tanpa lapisan transisi khusus sehingga sambungan patah seketika.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Las Resistansi pada Baja Berlapis, Aluminium, dan Logam Tak Sejenis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani tantangan khusus permukaan berlapis seng/aluminium, konduktivitas tinggi paduan aluminium, tembaga, serta kombinasi material berbeda jenis.</p>

  <details>
  <summary><h3>A. Pengelasan baja galvanis (HDG, electro-galvanized, GA)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengelasan baja galvanis (hdg, electro-galvanized, ga) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi titik lebur seng yang rendah (420 °C) dan resistansi kontak kecil yang menuntut kenaikan arus 15%–30% serta gaya tekan lebih tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengatasi titik lebur seng yang rendah (420 °C) dan resistansi kontak kecil yang menuntut kenaikan arus 15%–30% serta gaya tekan lebih tinggi.</li>

    <li>Parameter dan konsep kunci: Lapisan Zn bebas vs paduan Fe-Zn (galvannealed); arus ekstra (+15%–30%); kecenderungan alloying/brassing pada tip Cu..</li>

    <li>Prosedur penerapan dan validasi: Naikkan arus dan gaya jepit dibanding baja polos setebal sama.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan Zn bebas vs paduan Fe-Zn (galvannealed); arus ekstra (+15%–30%); kecenderungan alloying/brassing pada tip Cu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Naikkan arus dan gaya jepit dibanding baja polos setebal sama; terapkan upslope 2–3 siklus untuk menyingkirkan uap seng dari zona fusi; jadwalkan dressing elektroda lebih rapat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja HDG 1,2 mm, kebutuhan arus naik dari 7,8 kA (baja polos) ke 9,6 kA (+23%), dan interval tip dressing dipersingkat dari 600 titik menjadi 200 titik agar tidak timbul lengketan tip. Latihan: hitung rasio peningkatan arus untuk baja GA dibanding HDG.</p>

  <h4>Batas Cakupan</h4>
  <p>Pelapisan seng pasca-perakitan berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur baja polos ISO 14373:2015 pada Bab 3A dan perawatan elektroda Bab 4D. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai parameter baja telanjang untuk baja galvanis sehingga lapisan seng gagal terdesak dan menciptakan cacat cold weld.</p>

  </details>

  <details>
  <summary><h3>B. Tantangan las resistansi pada paduan aluminium (seri 5xxx &amp; 6xxx)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan tantangan las resistansi pada paduan aluminium (seri 5xxx &amp; 6xxx) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kombinasi konduktivitas listrik/termal aluminium yang sangat tinggi (~3× baja) dan lapisan oksida Al₂O₃ berhambatan tinggi yang memicu keausan elektroda ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis kombinasi konduktivitas listrik/termal aluminium yang sangat tinggi (~3× baja) dan lapisan oksida Al₂O₃ berhambatan tinggi yang memicu keausan elektroda ekstrem.</li>

    <li>Parameter dan konsep kunci: Arus ekstrem (2,5×–3,5× baja); waktu sangat singkat (3–6 siklus); lapisan oksida Al₂O₃ (T_m &gt; 2000 °C).</li>

    <li>Prosedur penerapan dan validasi: Bersihkan/seragamkan lapisan oksida permukaan, gunakan tip radius/dome dengan pendinginan air maksimum, alirkan arus puncak tinggi dalam waktu pendek untuk meminimalkan panas hilang ke pelat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus ekstrem (2,5×–3,5× baja); waktu sangat singkat (3–6 siklus); lapisan oksida Al₂O₃ (T_m &gt; 2000 °C); sumber daya MFDC/CD wajib.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan/seragamkan lapisan oksida permukaan, gunakan tip radius/dome dengan pendinginan air maksimum, alirkan arus puncak tinggi dalam waktu pendek untuk meminimalkan panas hilang ke pelat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lembaran aluminium 5182 setebal 1,2 mm memerlukan arus ~26 kA selama 4 siklus dengan gaya 4,5 kN, dibanding baja 1,2 mm yang cukup memakai 8,2 kA selama 10 siklus. Latihan: identifikasi penyebab utama porositas dan retak pembekuan pada nugget Al.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelasan gesek aduk (FSW) atau laser aluminium dibahas masing-masing di Buku 47 dan 46.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa sumber daya MFDC/CD (Bab 5B–5C) mutlak diperlukan pada AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengelas lembaran aluminium memakai mesin las titik AC berdaya kecil untuk baja sehingga hanya menghasilkan panas merata tanpa peleburan.</p>

  </details>

  <details>
  <summary><h3>C. Baja tahan karat austenitik dan pengelolaan warna temper</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan baja tahan karat austenitik dan pengelolaan warna temper secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan masukan panas rendah agar tidak memicu pengikisan kromium, distorsi termal tinggi, serta oksidasi warna biru pada permukaan tampak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengendalikan masukan panas rendah agar tidak memicu pengikisan kromium, distorsi termal tinggi, serta oksidasi warna biru pada permukaan tampak.</li>

    <li>Parameter dan konsep kunci: Resistivitas listrik tinggi (6× baja karbon); kebutuhan arus lebih rendah (−25%–40%); gaya tekan tinggi.</li>

    <li>Prosedur penerapan dan validasi: Gunakan gaya elektroda 30%–50% lebih tinggi daripada baja karbon untuk mencegah keropos internal.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistivitas listrik tinggi (6× baja karbon); kebutuhan arus lebih rendah (−25%–40%); gaya tekan tinggi; pendinginan cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan gaya elektroda 30%–50% lebih tinggi daripada baja karbon untuk mencegah keropos internal; jaga waktu las sesingkat mungkin guna menghindari pelengkungan dan perubahan warna permukaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelat stainless 304 tebal 1,0 mm cukup memakai arus 5,6 kA selama 6 siklus pada gaya 3,8 kN (baja karbon butuh ~8,0 kA). Permukaan luar tetap cerah perak tanpa warna gosong. Latihan: jelaskan efek resistivitas tinggi terhadap pertumbuhan nugget stainless.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengendalian korosi intergranular jangka panjang dibahas di rumpun Korosi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan kebutuhan gaya tekan terhadap baja lunak Bab 2D menurut AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gaya tekan rendah pada stainless sehingga timbul rongga susut besar dan retak melintang akibat penyusutan termal besar.</p>

  </details>

  <details>
  <summary><h3>D. Penyambungan logam konduktif tinggi (tembaga, kuningan, perak)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan penyambungan logam konduktif tinggi (tembaga, kuningan, perak) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan elektroda berresistansi tinggi (molibdenum/tungsten) agar panas tercipta lewat konduksi dari elektroda (indirect/heat-balance welding).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerapkan elektroda berresistansi tinggi (molibdenum/tungsten) agar panas tercipta lewat konduksi dari elektroda (indirect/heat-balance welding).</li>

    <li>Parameter dan konsep kunci: Elektroda W/Mo atau Cu-W; efek heat balance; waktu pulsa sangat pendek (CD).</li>

    <li>Prosedur penerapan dan validasi: Pilih pasangan elektroda konduktivitas rendah di sisi tembaga agar panas tidak kabur.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elektroda W/Mo atau Cu-W; efek heat balance; waktu pulsa sangat pendek (CD); sambungan terminal listrik/baterai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pasangan elektroda konduktivitas rendah di sisi tembaga agar panas tidak kabur; gunakan sumber daya pelepasan kapasitor (CD) atau inverter DC presisi untuk mencegah oksidasi berlebih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyambungan pita nikel 0,15 mm ke kutub sel baterai tembaga memakai elektroda paduan tungsten-tembaga (Class 11) dan pulsa CD 15 ms menghasilkan ikatan metalurgi bersih tanpa merusak isolator sel baterai. Latihan: jelaskan prinsip keseimbangan panas (heat balance) untuk pelat tipis–tebal.</p>

  <h4>Batas Cakupan</h4>
  <p>Laser welding baterai EV modern diulas mendalam pada Blueprint Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penggunaan sumber daya CD Bab 5C sesuai AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tip tembaga murni untuk mengelas dua lembar tembaga sehingga lembaran justru terlas menyatu ke ujung elektroda.</p>

  </details>

  <details>
  <summary><h3>E. Pengelasan pelat berbeda ketebalan dan berbeda jenis material</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengelasan pelat berbeda ketebalan dan berbeda jenis material secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan metode heat balance (diameter tip berbeda, material elektroda berbeda, atau proyeksi) agar nugget terbentuk tepat di antarmuka kedua pelat.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menggunakan metode heat balance (diameter tip berbeda, material elektroda berbeda, atau proyeksi) agar nugget terbentuk tepat di antarmuka kedua pelat.</li>

    <li>Parameter dan konsep kunci: Pergeseran nugget (nugget offset); ketidaksamaan panas R_2 vs R_6; rasio ketebalan &gt; 3:1.</li>

    <li>Prosedur penerapan dan validasi: Saat menyambung pelat tipis ke tebal, gunakan elektroda berdiameter lebih besar di sisi pelat tipis (atau material berkonduktivitas lebih rendah di sisi pelat tebal) untuk memusatkan kembali pusat panas tepat di bidang kontak.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran nugget (nugget offset); ketidaksamaan panas R_2 vs R_6; rasio ketebalan &gt; 3:1; intermetalik getas (Fe-Al).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menyambung pelat tipis ke tebal, gunakan elektroda berdiameter lebih besar di sisi pelat tipis (atau material berkonduktivitas lebih rendah di sisi pelat tebal) untuk memusatkan kembali pusat panas tepat di bidang kontak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sambungan baja 0,8 mm ke baja 2,4 mm, pemakaian tip Ø 5,0 mm di sisi tipis dan tip Ø 8,0 mm di sisi tebal menggeser pusat nugget ke bidang antarmuka hingga penetrasi terbagi merata. Latihan: evaluasi risiko pembentukan fasa intermetalik Fe₂Al₅ pada baja–aluminium.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik paku keling mekanis (self-piercing rivet) untuk baja–Al dibahas di rumpun penyambungan mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan menyambung ke metalurgi baja kekuatan tinggi di Bab 10. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pasangan tip identik pada ketebalan rasio 4:1 sehingga nugget seluruhnya terbentuk di dalam pelat tebal tanpa melebur pelat tipis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Metalurgi Nugget dan Baja Kekuatan Tinggi (AHSS / UHSS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas siklus termal sangat cepat pada las resistansi (&gt; 1000 °C/s), pembentukan struktur martensit penuh pada baja DP/TRIP/PHS, dan teknik temper pulse.</p>

  <details>
  <summary><h3>A. Laju pendinginan ekstrem (&gt; 1000 °C/s) dan pembentukan martensit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan laju pendinginan ekstrem (&gt; 1000 °c/s) dan pembentukan martensit secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa hampir seluruh baja otomotif modern (baja karbon &gt; 0,10% C maupun AHSS) berubah menjadi martensit keras di zona nugget RSW.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memahami mengapa hampir seluruh baja otomotif modern (baja karbon &gt; 0,10% C maupun AHSS) berubah menjadi martensit keras di zona nugget RSW.</li>

    <li>Parameter dan konsep kunci: Laju pendinginan pendingin air (&gt; 1000–3000 °C/s); kekerasan nugget (350–550 HV); fraktur antarmuka (interfacial) vs button pullout..</li>

    <li>Prosedur penerapan dan validasi: Hitung nilai karbon ekuivalen (CE) baja untuk memprediksi puncak kekerasan martensit.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju pendinginan pendingin air (&gt; 1000–3000 °C/s); kekerasan nugget (350–550 HV); fraktur antarmuka (interfacial) vs button pullout.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai karbon ekuivalen (CE) baja untuk memprediksi puncak kekerasan martensit; evaluasi kerentanan patah getas melalui uji cross-tension (CTS) selain uji lap-shear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baja DP980 tebal 1,4 mm yang dilas dengan waktu hold panjang mengalami pengerasan nugget hingga 460 HV dan rawan gagal tarik silang (interfacial fracture), walau diameter nugget sudah memenuhi 5√t. Latihan: bandingkan laju pendinginan RSW terhadap SAW.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail diagram CCT spesifik merek baja mengacu pada lembar data pabrikan baja (SSAB/ArcelorMittal).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hold time Bab 2C dengan kontrol kualitas uji kupas Bab 13B. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan uji geser (lap-shear) untuk memvalidasi AHSS padahal kelemahan retak getas martensit paling jelas terlihat pada uji cross-tension.</p>

  </details>

  <details>
  <summary><h3>B. Liquid Metal Embrittlement (LME) pada baja berlapis seng AHSS</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan liquid metal embrittlement (lme) pada baja berlapis seng ahss secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis retak mikro intergranular yang dipicu masuknya seng cair ke batas butir baja austenit tinggi tegangan (mis. TWIP/TRIP/DP1180).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis retak mikro intergranular yang dipicu masuknya seng cair ke batas butir baja austenit tinggi tegangan (mis. TWIP/TRIP/DP1180).</li>

    <li>Parameter dan konsep kunci: Retak LME (tipe A–D); suhu kritis Zn cair (420–900 °C); tegangan tarik permukaan.</li>

    <li>Prosedur penerapan dan validasi: Kurangi risiko LME dengan: (1) menjaga keselarasan sudut gun (&lt; 2°), (2) meningkatkan gaya tekan &amp; memperpendek weld time, (3) menggunakan tip radius lebih besar, dan (4) menghindari panas berlebih/expulsion.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Retak LME (tipe A–D); suhu kritis Zn cair (420–900 °C); tegangan tarik permukaan; pengaruh kemiringan elektroda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi risiko LME dengan: (1) menjaga keselarasan sudut gun (&lt; 2°), (2) meningkatkan gaya tekan &amp; memperpendek weld time, (3) menggunakan tip radius lebih besar, dan (4) menghindari panas berlebih/expulsion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji baja Q&amp;P 1180 galvanis, koreksi sudut gun dari 5° ke 0,5° dan pemendekan waktu las dari 18 ke 12 siklus memangkas kedalaman retak LME di bahu nugget dari 450 μm menjadi &lt; 40 μm (memenuhi batas OEM). Latihan: klasifikasikan lokasi retak LME tipe A vs tipe B.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian fraktografi SEM lanjutan berada di luar cakupan produksi rutin.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kimia lapisan seng (Bab 9A) dengan parameter presisi robotik Bab 11B. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah waktu las atau menahan arus terlalu lama pada baja AHSS galvanis yang justru memperpanjang kontak seng cair.</p>

  </details>

  <details>
  <summary><h3>C. Strategi multi-pulse dan post-weld temper pulse</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan strategi multi-pulse dan post-weld temper pulse secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pulsa kedua (temper pulse) setelah jeda pendinginan singkat (cool time) untuk melunakkan struktur martensit getas di nugget dan HAZ.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang pulsa kedua (temper pulse) setelah jeda pendinginan singkat (cool time) untuk melunakkan struktur martensit getas di nugget dan HAZ.</li>

    <li>Parameter dan konsep kunci: Main weld pulse; quench/cool time (pendinginan hingga di bawah M_s); temper pulse (arus 55%–75% main pulse).</li>

    <li>Prosedur penerapan dan validasi: Biarkan nugget mendingin melewati suhu mulai transformasi martensit (M_s) pada tahap jeda, lalu berikan pulsa arus kedua terkendali tanpa melebur ulang inti agar terjadi self-tempering yang meningkatkan keuletan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Main weld pulse; quench/cool time (pendinginan hingga di bawah M_s); temper pulse (arus 55%–75% main pulse); penurunan kekerasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biarkan nugget mendingin melewati suhu mulai transformasi martensit (M_s) pada tahap jeda, lalu berikan pulsa arus kedua terkendali tanpa melebur ulang inti agar terjadi self-tempering yang meningkatkan keuletan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan siklus temper pulse (cool 25 siklus, temper 8 siklus pada 65% I_max) pada baja press-hardened 22MnB5 (1500 MPa) menurunkan kekerasan maksimum dari 510 HV ke 340 HV dan menaikkan kekuatan cross-tension sebesar +45%. Latihan: identifikasi akibat bila cool time terlalu pendek.</p>

  <h4>Batas Cakupan</h4>
  <p>Jadwal multi-pulse spesifik OEM otomotif mengikuti kualifikasi masing-masing.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan mode pulsasi Bab 2B menurut AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan temper pulse saat inti nugget masih di atas suhu M_s sehingga bukannya men-temper melainkan kembali membentuk martensit keras.</p>

  </details>

  <details>
  <summary><h3>D. Softening zona HAZ pada baja martensit penuh (PHS/MS)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan softening zona haz pada baja martensit penuh (phs/ms) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi fenomena pelunakan lokal (HAZ softening) di sisi luar batas fusi pada baja cold-rolled kekuatan ultra-tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengevaluasi fenomena pelunakan lokal (HAZ softening) di sisi luar batas fusi pada baja cold-rolled kekuatan ultra-tinggi.</li>

    <li>Parameter dan konsep kunci: Sub-critical HAZ (SC-HAZ); lebar zona pelunakan; penurunan kekerasan hingga −150 HV.</li>

    <li>Prosedur penerapan dan validasi: Pendekkan waktu pengelasan dan naikkan rapat arus untuk mempersempit lebar zona SC-HAZ agar deformasi tarik tidak terkonsentrasi tajam pada sabuk lunak tersebut.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sub-critical HAZ (SC-HAZ); lebar zona pelunakan; penurunan kekerasan hingga −150 HV; lokasi patah perimeter (plug/halo failure).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekkan waktu pengelasan dan naikkan rapat arus untuk mempersempit lebar zona SC-HAZ agar deformasi tarik tidak terkonsentrasi tajam pada sabuk lunak tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja 22MnB5 dengan kekerasan awal 480 HV, zona SC-HAZ dapat melunak ke ~310 HV di jarak 1,5 mm dari tepi nugget; pemangkasan waktu las 30% mempersempit sabuk lunak dan menjaga ketahanan tumbukan bodi. Latihan: prediksi lokasi kegagalan tarik dari peta microhardness.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan tabrakan kendaraan skala penuh (CAE crash) dibahas pada disiplin rekayasa struktur otomotif.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan kontrol panas masukan Bab 1A. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan waktu las secara bebas demi memperbesar diameter nugget tanpa menyadari lebar sabuk HAZ lunak ikut meluas.</p>

  </details>

  <details>
  <summary><h3>E. Pengujian kekerasan mikro (microhardness traverse HV0,5/HV1)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengujian kekerasan mikro (microhardness traverse hv0,5/hv1) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melaksanakan pemetaan profil kekerasan melintang dari logam induk kiri, HAZ, nugget, HAZ kanan, hingga logam induk kanan sesuai standar.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Melaksanakan pemetaan profil kekerasan melintang dari logam induk kiri, HAZ, nugget, HAZ kanan, hingga logam induk kanan sesuai standar.</li>

    <li>Parameter dan konsep kunci: Beban indentasi HV0,5 atau HV1; jarak antar-titik (0,1–0,25 mm); identifikasi zona keras puncak dan lembah lunak..</li>

    <li>Prosedur penerapan dan validasi: Ambil minimal satu garis lintasan melintang tepat melalui bidang antarmuka dan tepi atas-bawah nugget setelah penampang dipoles dan dietsa.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban indentasi HV0,5 atau HV1; jarak antar-titik (0,1–0,25 mm); identifikasi zona keras puncak dan lembah lunak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil minimal satu garis lintasan melintang tepat melalui bidang antarmuka dan tepi atas-bawah nugget setelah penampang dipoles dan dietsa; bandingkan rasio kekerasan nugget terhadap logam induk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Profil HV1 melintasi sambungan baja DP600 mencatat logam induk 205 HV, SC-HAZ 185 HV, FGHAZ 280 HV, dan pusat nugget martensit 415 HV (rasio ~2,0×). Latihan: buat grafik skematis profil kekerasan untuk baja lunak vs DP600 vs PHS.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar kalibrasi mesin uji kekerasan Vickers dibahas di rumpun Pengujian Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan melengkapi uji destruktif Bab 13B. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jarak indentasi terlalu rapat (&lt; 3× panjang diagonal jejak) sehingga pembacaan kekerasan terganggu pengerasan regangan jejak sebelumnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Otomatisasi Robotik Body-in-White dan Desain Gun Las</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas arsitektur stasiun las titik robotik modern, pemilihan gun tipe C vs tipe X, aktuator servo elektrik, serta manajemen dressing kabel dress-pack.</p>

  <details>
  <summary><h3>A. Pemilihan geometri rangka gun: C-gun vs X-gun (scissor)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemilihan geometri rangka gun: c-gun vs x-gun (scissor) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kelenturan rangka, aksesibilitas sudut sempit, dan kemudahan penyeimbangan gaya di antara dua desain gun paling umum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membandingkan kelenturan rangka, aksesibilitas sudut sempit, dan kemudahan penyeimbangan gaya di antara dua desain gun paling umum.</li>

    <li>Parameter dan konsep kunci: C-gun (gerak linier lurus, kekakuan tinggi); X-gun / pincer (gerak gunting berporos, akses flensa vertikal mudah); defleksi lengan maksimum..</li>

    <li>Prosedur penerapan dan validasi: Gunakan C-gun pada flensa luar terbuka dan tumpukan tebal yang membutuhkan kekakuan tinggi tanpa selip.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C-gun (gerak linier lurus, kekakuan tinggi); X-gun / pincer (gerak gunting berporos, akses flensa vertikal mudah); defleksi lengan maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan C-gun pada flensa luar terbuka dan tumpukan tebal yang membutuhkan kekakuan tinggi tanpa selip; gunakan X-gun untuk area kolong dalam atau kotak sempit yang mengharuskan bukaan lebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Defleksi lengan X-gun sepanjang 600 mm di bawah gaya 4,5 kN mencapai 3,2 mm, menimbulkan selip sudut dan kerusakan tip. Memperpendek lengan atau memperkuat penampang paduan Al memangkas defleksi menjadi &lt; 0,8 mm. Latihan: tentukan tipe gun untuk 4 titik las rangka pintu.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain mekanis CAD lengan gun aluminium cor tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan efek throat depth Bab 5E dan misalignment tip Bab 4B. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai lengan gun yang terlalu panjang untuk menghemat jumlah tipe gun sehingga kekakuan struktur berkurang drastis.</p>

  </details>

  <details>
  <summary><h3>B. Aktuator servo-elektrik vs silinder pneumatik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan aktuator servo-elektrik vs silinder pneumatik secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keuntungan kecepatan sentuh lunak (soft touch), akurasi pengulangan gaya (± 2%), penghematan udara tekan, dan kemampuan kontrol perpindahan pada servo gun.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengevaluasi keuntungan kecepatan sentuh lunak (soft touch), akurasi pengulangan gaya (± 2%), penghematan udara tekan, dan kemampuan kontrol perpindahan pada servo gun.</li>

    <li>Parameter dan konsep kunci: Servo motor + ball screw; akurasi posisi (± 0,05 mm); kompensasi lendutan otomatis (deflection compensation).</li>

    <li>Prosedur penerapan dan validasi: Pilih servo gun untuk lini otomotif berkecepatan tinggi, aluminium, atau AHSS karena memungkinkan pengendalian gaya dinamis dan penghapusan benturan kasar yang menghancurkan elektroda.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Servo motor + ball screw; akurasi posisi (± 0,05 mm); kompensasi lendutan otomatis (deflection compensation); penurunan biaya energi listrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih servo gun untuk lini otomotif berkecepatan tinggi, aluminium, atau AHSS karena memungkinkan pengendalian gaya dinamis dan penghapusan benturan kasar yang menghancurkan elektroda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peralihan 20 robot dari gun pneumatik ke servo gun memangkas waktu siklus rata-rata 0,35 detik per titik (output naik +18%), menurunkan kebisingan ruang kerja ~10 dB, dan menghilangkan 100% kebocoran udara tekan. Latihan: hitung penghematan listrik kompresor per tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeliharaan sistem ball screw presisi dibahas di rumpun Perawatan Mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Berinteraksi langsung dengan tahap squeeze/hold Bab 2A dan kontrol perpindahan Bab 7E. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kalibrasi nol posisi servo setelah penggantian cap elektroda sehingga gaya tekan meleset dari setpoint.</p>

  </details>

  <details>
  <summary><h3>C. Integrasi cell robotik, dress-pack, dan pencegahan kegagalan kabel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan integrasi cell robotik, dress-pack, dan pencegahan kegagalan kabel secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola jalur kabel daya berat, selang air pendingin, dan sinyal kontrol di sepanjang lengan robot 6-sumbu agar bebas tekukan berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengelola jalur kabel daya berat, selang air pendingin, dan sinyal kontrol di sepanjang lengan robot 6-sumbu agar bebas tekukan berlebih.</li>

    <li>Parameter dan konsep kunci: Dress-pack fleksibel; radius tekuk minimum kabel; manajemen torsi pergelangan sumbu-6.</li>

    <li>Prosedur penerapan dan validasi: Rute jalur dress-pack mengikuti simulasi jangkauan maksimum robot.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dress-pack fleksibel; radius tekuk minimum kabel; manajemen torsi pergelangan sumbu-6; waktu henti akibat kabel putus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rute jalur dress-pack mengikuti simulasi jangkauan maksimum robot; beri cadangan panjang yang pas agar tidak tertarik kencang maupun tersangkut fixture penjepit saat berputar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan braket pegas dress-pack terkalibrasi menaikkan umur kabel sekunder robot dari 4 bulan menjadi &gt; 18 bulan pada operasi 3 shift nonstop. Latihan: identifikasi titik gesekan kritis pada gambar sel robot.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrograman lintasan robotik offline (OLP) dibahas di cabang Robotika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketersediaan operasional (uptime) stasiun las otomatis menurut standar lini produksi. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat erat kabel daya berarus tinggi dengan kabel sensor sinyal kontrol yang memicu gangguan derau elektromagnetik (EMI).</p>

  </details>

  <details>
  <summary><h3>D. Desain fixture penjepit dan toleransi kerataan flensa (DFA)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan desain fixture penjepit dan toleransi kerataan flensa (dfa) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kaidah desain komponen yang ramah las titik (Design for Assembly): akses kedua sisi elektroda, toleransi celah ≤ 0,5 mm, dan pemisahan pin datum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun kaidah desain komponen yang ramah las titik (Design for Assembly): akses kedua sisi elektroda, toleransi celah ≤ 0,5 mm, dan pemisahan pin datum.</li>

    <li>Parameter dan konsep kunci: Datum pin A-B-C; klem pneumatik bebas tabrakan; lebar flensa min. 14–16 mm.</li>

    <li>Prosedur penerapan dan validasi: Sediakan ruang bebas minimal 30–50 mm di belakang kedua permukaan flensa untuk rahang gun.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Datum pin A-B-C; klem pneumatik bebas tabrakan; lebar flensa min. 14–16 mm; penghindaran celah pegas (springback).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan ruang bebas minimal 30–50 mm di belakang kedua permukaan flensa untuk rahang gun; hindari membebani gun las dengan tugas menekan celah komponen pegas yang melenting &gt; 1 mm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan desain dies stamping yang menghilangkan celah gap 1,8 mm di sudut pilar B langsung memangkas jumlah percikan expulsion sebesar 70% tanpa mengubah parameter listrik mesin. Latihan: audit gambar penampang flensa terhadap aturan DFA.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis toleransi tumpukan statistik (GD&amp;T) tingkat lanjut dibahas pada rumpun Metrologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan aturan edge distance Bab 3C dengan kelancaran otomatisasi. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadikan elektroda las titik sebagai alat penekan perata komponen (clamp substitute) yang merusak kekakuan rangka gun.</p>

  </details>

  <details>
  <summary><h3>E. Pedestal/stationary spot welder untuk manufaktur umum &amp; UMKM</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pedestal/stationary spot welder untuk manufaktur umum &amp; umkm secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas stasiun las titik tetap (rocker-arm vs press-type) untuk bengkel lembaran logam, panel listrik, dan furnitur baja non-robotik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengulas stasiun las titik tetap (rocker-arm vs press-type) untuk bengkel lembaran logam, panel listrik, dan furnitur baja non-robotik.</li>

    <li>Parameter dan konsep kunci: Rocker-arm welder (busur gerak melingkar); press-type welder (gerak linier tegak lurus); pedal kaki mekanis/pneumatik..</li>

    <li>Prosedur penerapan dan validasi: Pilih press-type untuk pekerjaan presisi dan projection welding karena tekanan tegak lurus bebas selip.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rocker-arm welder (busur gerak melingkar); press-type welder (gerak linier tegak lurus); pedal kaki mekanis/pneumatik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih press-type untuk pekerjaan presisi dan projection welding karena tekanan tegak lurus bebas selip; gunakan rocker-arm untuk tugas umum beranggaran hemat pada pelat tipis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bengkel panel listrik mengoperasikan mesin press-type 75 kVA dengan meja penopang ketinggian tetap untuk menyambung siku engsel pelat 1,5 mm dengan kecepatan 120 panel per shift. Latihan: tentukan pilihan mesin untuk bengkel furnitur pipa.</p>

  <h4>Batas Cakupan</h4>
  <p>Keselamatan titik jepit (pinch point) operator dibahas khusus pada Bab 12D.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menjamin cakupan lengkap dari bengkel manual hingga otomasi robotik. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai mesin rocker-arm dengan lengan sangat panjang untuk pekerjaan projection welding sehingga gaya tekan miring dan merusak cetakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Diagnosis Cacat Khas dan Keselamatan Kerja (K3) Las Resistansi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengklasifikasikan cacat permukaan/internal khas RSW/RSEW/RPW, akar penyebab, serta protokol keselamatan titik jepit, medan magnet, dan kapasitor.</p>

  <details>
  <summary><h3>A. Sticking (cold weld / undersized nugget) dan kegagalan antarmuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan sticking (cold weld / undersized nugget) dan kegagalan antarmuka secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis kondisi di mana logam tampak menyatu ringan tetapi putus rata di bidang kontak (interfacial failure) akibat panas kurang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mendiagnosis kondisi di mana logam tampak menyatu ringan tetapi putus rata di bidang kontak (interfacial failure) akibat panas kurang.</li>

    <li>Parameter dan konsep kunci: Diameter nugget &lt; d_min; shunting; keausan tip (d_e terlalu besar).</li>

    <li>Prosedur penerapan dan validasi: Periksa berturut-turut: (1) arus aktual via weld checker, (2) diameter muka elektroda, (3) tekanan udara/gaya aktual, (4) jarak pitch/shunting, dan (5) kebersihan permukaan benda kerja.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter nugget &lt; d_min; shunting; keausan tip (d_e terlalu besar); kabel kendor; oksida tebal di permukaan pelat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa berturut-turut: (1) arus aktual via weld checker, (2) diameter muka elektroda, (3) tekanan udara/gaya aktual, (4) jarak pitch/shunting, dan (5) kebersihan permukaan benda kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serangkaian 12 titik gagal kupas di lini pintu disebabkan oleh penurunan tekanan udara utama dari 6,0 bar ke 4,2 bar saat mesin lain menyala bersamaan. Pemasangan tangki penyangga udara lokal menuntaskan masalah. Latihan: susun flowchart diagnosis cepat stick weld.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria penerimaan uji kupas rinci dirujuk pada Bab 13B.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas bawah lobe (Bab 3D) dengan pengukuran arus aktual (Bab 5D). <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menaikkan arus tanpa memeriksa keausan tip atau kebocoran selang udara yang sebenarnya menjadi akar masalah.</p>

  </details>

  <details>
  <summary><h3>B. Penyemburan logam cair (expulsion / spatter) dan burn-through</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan penyemburan logam cair (expulsion / spatter) dan burn-through secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi lonjakan energi yang melampaui kapasitas penahan gaya jepit elektroda sehingga logam cair menyembur keluar dari tepi atau permukaan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengidentifikasi lonjakan energi yang melampaui kapasitas penahan gaya jepit elektroda sehingga logam cair menyembur keluar dari tepi atau permukaan.</li>

    <li>Parameter dan konsep kunci: Internal expulsion (antara pelat); surface expulsion (di bawah tip); burn-through (lubang tembus).</li>

    <li>Prosedur penerapan dan validasi: Kurangi arus 5%–10% atau naikkan gaya jepit elektroda.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Internal expulsion (antara pelat); surface expulsion (di bawah tip); burn-through (lubang tembus); gaya tekan rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi arus 5%–10% atau naikkan gaya jepit elektroda; periksa apakah ada celah gap komponen, sudut gun miring, atau squeeze time terlalu pendek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inspeksi menemukan expulsion internal masif pada 18% titik akibat sudut permukaan pelat meleset 4° dan celah komponen 1,5 mm. Penyelarasan fixture menekan angka expulsion ke &lt; 0,5%. Latihan: bedakan gejala visual expulsion internal vs permukaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis retak kelelahan akibat lekukan dalam dibahas pada mekanika struktur.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan batas atas lobe Bab 3D dan gaya tekan Bab 2D. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan expulsion berulang dengan asumsi &#x27;yang penting nugget besar&#x27; padahal volume logam hilang, indentasi terlalu dalam, dan kekuatan fatik anjlok.</p>

  </details>

  <details>
  <summary><h3>C. Indentasi dalam, retak permukaan, dan porositas/shrinkage void</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan indentasi dalam, retak permukaan, dan porositas/shrinkage void secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis cekungan jejak elektroda yang melebihi batas (umumnya ≤ 20%–30% tebal pelat) serta rongga susut tengah akibat pendinginan terlalu dini.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis cekungan jejak elektroda yang melebihi batas (umumnya ≤ 20%–30% tebal pelat) serta rongga susut tengah akibat pendinginan terlalu dini.</li>

    <li>Parameter dan konsep kunci: Kedalaman indentasi h_i (%); batas izin ≤ 20%–25% t (kelas A/tampak); rongga susut (shrinkage void).</li>

    <li>Prosedur penerapan dan validasi: Untuk mengatasi indentasi: perbesar muka tip, turunkan arus/waktu, atau kurangi gaya berlebih. Untuk mengatasi shrinkage void: perpanjang hold time dan tambah gaya forging.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman indentasi h_i (%); batas izin ≤ 20%–25% t (kelas A/tampak); rongga susut (shrinkage void); retak bintang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengatasi indentasi: perbesar muka tip, turunkan arus/waktu, atau kurangi gaya berlebih. Untuk mengatasi shrinkage void: perpanjang hold time dan tambah gaya forging.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pintu mobil kelas tampak menolak titik las dengan indentasi 0,38 mm pada pelat 1,0 mm (38%). Penggantian tip ke radius lebih lebar dan penurunan waktu 2 siklus memulihkan indentasi menjadi 0,14 mm. Latihan: susun matriks perbaikan untuk cacat rongga tengah.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi geometris cacat merujuk pada ISO 14329.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan pembahasan hold time (Bab 2C) dan profil makro (Bab 13C). <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan retak permukaan mikro pada baja keras yang menjadi titik awal kegagalan korosi dan fatik.</p>

  </details>

  <details>
  <summary><h3>D. Keselamatan titik jepit (pinch point), medan magnet, dan CD hazard</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan keselamatan titik jepit (pinch point), medan magnet, dan cd hazard secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan perlindungan fisik bagi operator pedestal welder (sakelar dua tangan, low-force approach), tanda bahaya alat pacu jantung, dan pengosongan kapasitor.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menetapkan perlindungan fisik bagi operator pedestal welder (sakelar dua tangan, low-force approach), tanda bahaya alat pacu jantung, dan pengosongan kapasitor.</li>

    <li>Parameter dan konsep kunci: Mekanisme two-hand anti-tie-down; dual-stage foot pedal; bahaya medan magnet kuat (implant medis).</li>

    <li>Prosedur penerapan dan validasi: Pasang pembatas zona bahaya dan pelindung percikan akrilik transparan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mekanisme two-hand anti-tie-down; dual-stage foot pedal; bahaya medan magnet kuat (implant medis); resistor bleeder kapasitor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang pembatas zona bahaya dan pelindung percikan akrilik transparan; wajibkan kacamata keselamatan dan pakaian lengan panjang tahan percikan; selalu kosongkan tegangan bank kapasitor CD dengan tongkat discharge sebelum servis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan sensor gaya awal rendah (low-force pre-stroke) pada mesin press-type manual meniadakan risiko cedera remuk jari apabila tangan operator masih berada di antara kedua elektroda saat pedal terinjak. Latihan: buat daftar periksa K3 stasiun RSW/CD.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan ambang paparan medan magnet kerja mengacu pada standar K3 nasional/ICNIRP.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek keselamatan teknis seluruh rangkaian Bab 1–11 sesuai ANSI Z49.1. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat tombol keselamatan dua tangan agar bisa dioperasikan satu tangan demi mempercepat kerja.</p>

  </details>

  <details>
  <summary><h3>E. Ergonomi suara bising, beban angkat, dan emisi asap lapisan seng</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan ergonomi suara bising, beban angkat, dan emisi asap lapisan seng secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan bahaya suara letupan udara pneumatik (silencer), paparan debu oksida seng saat mengelas baja galvanis, serta kelelahan tangan pada gun gantung.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengendalikan bahaya suara letupan udara pneumatik (silencer), paparan debu oksida seng saat mengelas baja galvanis, serta kelelahan tangan pada gun gantung.</li>

    <li>Parameter dan konsep kunci: Peredam suara exhaust pneumatik; nilai ambang batas uap ZnO (5 mg/m³); balancer beban gun manual (zero-gravity)..</li>

    <li>Prosedur penerapan dan validasi: Pasang exhaust muffler pada semua katup solenoid, gunakan spring balancer terkalibrasi untuk meniadakan bobot mati gun portabel, dan sediakan ventilasi hisap lokal saat mengelas baja berlapis seng/cat primer.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peredam suara exhaust pneumatik; nilai ambang batas uap ZnO (5 mg/m³); balancer beban gun manual (zero-gravity).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang exhaust muffler pada semua katup solenoid, gunakan spring balancer terkalibrasi untuk meniadakan bobot mati gun portabel, dan sediakan ventilasi hisap lokal saat mengelas baja berlapis seng/cat primer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan peredam udara dan spring balancer di lini perakitan kabinet menurunkan tingkat bising dari 91 dBA ke 78 dBA sekaligus mengurangi keluhan nyeri bahu operator secara signifikan. Latihan: audit potensi bahaya fisik di area las titik manual.</p>

  <h4>Batas Cakupan</h4>
  <p>Penilaian ergonomi medis penuh berada di disiplin Kesehatan Kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mendukung keberlanjutan operasi lini produksi. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan gun las gantung tanpa balancer hingga kabel selang tertarik dan postur pergelangan tangan tertekuk terus-menerus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Inspeksi, Pengujian Destruktif, NDT, dan Kualifikasi (ISO 10447)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pengujian kupas dan pahat produksi, klasifikasi tipe patah (ISO 14329), pengujian ultrasonik (UT), serta kualifikasi prosedur ISO 15609-5.</p>

  <details>
  <summary><h3>A. Kalibrasi gaya tekan (load cell) dan arus sekunder rutin</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kalibrasi gaya tekan (load cell) dan arus sekunder rutin secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang prosedur verifikasi awal shift untuk memastikan dua variabel fisik paling menentukan (gaya F dan arus I) berada dalam toleransi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang prosedur verifikasi awal shift untuk memastikan dua variabel fisik paling menentukan (gaya F dan arus I) berada dalam toleransi.</li>

    <li>Parameter dan konsep kunci: Load cell cakram terkalibrasi (± 2%); toleransi gaya (± 5%); toleransi arus (± 3%–5%).</li>

    <li>Prosedur penerapan dan validasi: Jepit load cell tepat di antara kedua ujung tip (tanpa arus aktif), rekam gaya aktual.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Load cell cakram terkalibrasi (± 2%); toleransi gaya (± 5%); toleransi arus (± 3%–5%); koil Rogowski.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jepit load cell tepat di antara kedua ujung tip (tanpa arus aktif), rekam gaya aktual; lalu jalankan pengujian arus pada pelat uji dengan weld checker. Catat hasil dalam log SPC harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan rutin pagi hari mendeteksi kebocoran seal silinder yang menurunkan gaya tekan dari 3,8 kN menjadi 2,9 kN (−24%), langsung mencegah produksi 500 komponen cacat expulsion. Latihan: susun jadwal kalibrasi bulanan/tahunan alat ukur las.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur kalibrasi laboratorium terakreditasi ISO 17025 dibahas pada Metrologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan input parameter bagi uji lobe (Bab 3D) dan ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membaca manometer tekanan angin suplai tanpa mengukur gaya aktual di ujung elektroda (mengabaikan gesekan silinder).</p>

  </details>

  <details>
  <summary><h3>B. Uji kupas (peel test) dan uji pahat (chisel test) ISO 10447</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan uji kupas (peel test) dan uji pahat (chisel test) iso 10447 secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melaksanakan metode inspeksi lantai produksi paling umum untuk memverifikasi diameter nugget (d_w) secara cepat dan objektif.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Melaksanakan metode inspeksi lantai produksi paling umum untuk memverifikasi diameter nugget (d_w) secara cepat dan objektif.</li>

    <li>Parameter dan konsep kunci: Uji kupas gulung (roller peel); uji pahat non-destruktif vs destruktif; pengukuran d_w = (d_1 + d_2) / 2 dengan jangka sorong..</li>

    <li>Prosedur penerapan dan validasi: Pada uji kupas, tarik satu lembar hingga melengkung lepas dan ukur diameter tombol las (button) di dua arah tegak lurus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kupas gulung (roller peel); uji pahat non-destruktif vs destruktif; pengukuran d_w = (d_1 + d_2) / 2 dengan jangka sorong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada uji kupas, tarik satu lembar hingga melengkung lepas dan ukur diameter tombol las (button) di dua arah tegak lurus; pada uji pahat produksi ringan, pukul baji dengan gaya terkendali di antara dua pelat untuk memastikan tidak ada stick weld.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran tombol kupas menunjukkan sumbu panjang d_1 = 5,4 mm dan pendek d_2 = 4,8 mm, memberi rata-rata d_w = 5,1 mm (memenuhi d_min = 4,2 mm untuk pelat 1,2 mm). Latihan: tentukan posisi pengujian pada panel kompleks 3-dimensi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian mekanis laboratorium kecepatan tinggi (high-speed crash peel) dibahas di riset otomotif.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada ISO 10447 (peel &amp; chisel testing) dan ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan nugget gagal hanya karena salah satu sisi terkelupas akibat pemukulan pahat kasar yang membelokkan garis retak.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi mode kegagalan (ISO 14329) dan uji tarik-geser / silang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan klasifikasi mode kegagalan (iso 14329) dan uji tarik-geser / silang secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mode patah tarik tombol penuh (full plug), parsial (partial plug), antarmuka (interfacial), dan tidak menempel (no-weld) beserta nilai kekuatannya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Membedakan mode patah tarik tombol penuh (full plug), parsial (partial plug), antarmuka (interfacial), dan tidak menempel (no-weld) beserta nilai kekuatannya.</li>

    <li>Parameter dan konsep kunci: Plug failure (P); partial plug (PP); interfacial failure (IF).</li>

    <li>Prosedur penerapan dan validasi: Laporkan baik nilai gaya puncak (kN) maupun mode patah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plug failure (P); partial plug (PP); interfacial failure (IF); uji lap-shear (kN); uji cross-tension (CTS, kN); rasio keuletan CTS/Shear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan baik nilai gaya puncak (kN) maupun mode patah; untuk baja karbon rendah targetkan mode plug failure 100%; pada AHSS evaluasi nilai CTS sebagai indikator keuletan yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kupon baja DP800 1,5 mm lulus uji lap-shear 18,5 kN meski terjadi partial plug, tetapi uji cross-tension hanya menghasilkan 4,8 kN (rasio 0,26) sehingga memicu evaluasi ulang waktu hold dan gaya tekan. Latihan: tafsirkan 4 foto skematis mode kegagalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis mekanika retakan elemen hingga tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi metalurgi baja kekuatan tinggi (Bab 10A) sesuai ISO 14329. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung diameter nugget hanya dari bekas cincin panas luar tanpa membedakan zona lebur asli dan zona ikatan padat sementara.</p>

  </details>

  <details>
  <summary><h3>D. Pengujian tak merusak (NDT): Ultrasonik A-scan/PAUT dan Termografi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengujian tak merusak (ndt): ultrasonik a-scan/paut dan termografi secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pemeriksaan kualitas nugget tanpa menghancurkan komponen bernilai tinggi menggunakan gelombang suara frekuensi tinggi (10–20 MHz).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerapkan pemeriksaan kualitas nugget tanpa menghancurkan komponen bernilai tinggi menggunakan gelombang suara frekuensi tinggi (10–20 MHz).</li>

    <li>Parameter dan konsep kunci: Transduser ultrasonik selaput air (delay line); pola gema pantul dasar; ukuran diameter nugget akustik.</li>

    <li>Prosedur penerapan dan validasi: Kalibrasi probe UT dengan kupon referensi yang telah diukur makro, cocokkan posisi selaput kontak tegak lurus di atas jejak tip, lalu evaluasi jarak pantul gema untuk membedakan full nugget, undersized, atau stick weld.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transduser ultrasonik selaput air (delay line); pola gema pantul dasar; ukuran diameter nugget akustik; inspeksi otomatis daring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasi probe UT dengan kupon referensi yang telah diukur makro, cocokkan posisi selaput kontak tegak lurus di atas jejak tip, lalu evaluasi jarak pantul gema untuk membedakan full nugget, undersized, atau stick weld.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inspeksi UT 100% pada rangka chassis kendaraan listrik mengidentifikasi 3 titik undersized tersembunyi tanpa merusak komponen senilai Rp15 juta per unit. Latihan: identifikasi keterbatasan UT saat permukaan pelat sangat kasar atau melengkung tajam.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrosesan sinyal ultrasonik berbasis deep learning dibahas di rumpun Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji destruktif (Bab 13B) dan mengurangi tingkat scrap produksi massal. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penggunaan media kopling air/gel seragam saat pemindaian UT sehingga sinyal gema hilang dan salah dibaca sebagai cacat.</p>

  </details>

  <details>
  <summary><h3>E. Kualifikasi prosedur (ISO 15609-5 / ISO 15614-12) dan frekuensi uji</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kualifikasi prosedur (iso 15609-5 / iso 15614-12) dan frekuensi uji secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun dokumen spesifikasi prosedur las resistansi (WPS) serta menentukan aturan penghentian jalur produksi saat ditemukan sampel gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun dokumen spesifikasi prosedur las resistansi (WPS) serta menentukan aturan penghentian jalur produksi saat ditemukan sampel gagal.</li>

    <li>Parameter dan konsep kunci: WPS resistansi (ISO 15609-5); PQR (ISO 15614-12); uji awal/akhir shift.</li>

    <li>Prosedur penerapan dan validasi: Terbitkan WPS tervalidasi untuk setiap kombinasi material, tebal, lapisan, dan tipe mesin.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>WPS resistansi (ISO 15609-5); PQR (ISO 15614-12); uji awal/akhir shift; aturan isolasi batch (quarantine).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terbitkan WPS tervalidasi untuk setiap kombinasi material, tebal, lapisan, dan tipe mesin; jalankan uji kupas/pahat tiap awal/akhir shift serta segera saat mengganti lot material atau elektroda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sesuai klausul ISO 14373, apabila uji sampel akhir shift gagal, lot komponen sejak pengujian lolos terakhir dikarantina untuk inspeksi 100% atau uji ulang 2% (min. 10 unit) sebelum rilis. Latihan: susun templat WPS RSW lengkap satu halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan audit sertifikasi sistem manajemen mutu perusahaan (IATF 16949) dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengacu pada ISO 14373:2015 serta ISO 15609-5. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah parameter arus di luar batas WPS pada shift malam tanpa mencatat dan menguji ulang sampel pembuka.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kontrol Adaptif, Pemantauan Waktu Nyata, dan Industri 4.0</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan algoritma kontrol adaptif resistansi/energi, pemantauan keausan tip daring, serta integrasi data produksi ke sistem MES.</p>

  <details>
  <summary><h3>A. Arsitektur weld data logging dan pemantauan arus/tegangan per titik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan arsitektur weld data logging dan pemantauan arus/tegangan per titik secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekam ribuan parameter gelombang arus, tegangan, gaya, dan durasi per titik las ke dalam server pusat untuk ketertelusuran 100% komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merekam ribuan parameter gelombang arus, tegangan, gaya, dan durasi per titik las ke dalam server pusat untuk ketertelusuran 100% komponen.</li>

    <li>Parameter dan konsep kunci: Weld ID unik; stempel waktu; status OK/NOK otomatis.</li>

    <li>Prosedur penerapan dan validasi: Tetapkan batas kendali atas/bawah untuk setiap variabel kunci per titik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Weld ID unik; stempel waktu; status OK/NOK otomatis; integrasi PLC/SCADA; penyimpanan cloud/on-premise.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan batas kendali atas/bawah untuk setiap variabel kunci per titik; hubungkan penandaan NOK langsung dengan alarm konveyor sehingga produk cacat terpisah otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem monitoring terpusat pada 35 robot body shop mencatat data lebih dari 1,2 juta titik las per hari, memudahkan penelusuran cepat dalam &lt; 5 menit jika ditemukan deviasi batch baja. Latihan: pilih 5 metrik utama untuk dasbor harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Keamanan siber jaringan OT/IT dibahas di bidang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kemampuan sensor arus Rogowski (Bab 5D) menuju penjaminan mutu digital. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan jutaan data log tanpa menetapkan batas alarm dan prosedur tindak lanjut yang jelas.</p>

  </details>

  <details>
  <summary><h3>B. Kontrol adaptif berbasis kurva resistansi dinamis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kontrol adaptif berbasis kurva resistansi dinamis secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kontroler cerdas yang menyesuaikan waktu las atau arus secara waktu nyata untuk mengompensasi keausan tip, gap, atau efek shunting.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerapkan kontroler cerdas yang menyesuaikan waktu las atau arus secara waktu nyata untuk mengompensasi keausan tip, gap, atau efek shunting.</li>

    <li>Parameter dan konsep kunci: Dynamic resistance control (DRC); adaptive energy input; penghentian dini saat nugget matang.</li>

    <li>Prosedur penerapan dan validasi: Aktifkan mode adaptif setelah kurva referensi normal (golden curve) terkumpul dari 30–50 titik terverifikasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dynamic resistance control (DRC); adaptive energy input; penghentian dini saat nugget matang; pemanjangan waktu otomatis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan mode adaptif setelah kurva referensi normal (golden curve) terkumpul dari 30–50 titik terverifikasi; batasi jendela koreksi maksimum (±15%–25%) agar kontroler tidak menyembunyikan masalah mekanis parah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan panel bodi berbahan baja galvanis bervariasi gap 0–1,2 mm, mode adaptif MFDC mempertahankan ukuran nugget konstan (5,2 ± 0,3 mm) tanpa satu pun titik expulsion. Latihan: evaluasi kapan mode adaptif tidak boleh dipakai.</p>

  <h4>Batas Cakupan</h4>
  <p>Perancangan algoritma kontrol neural network tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kurva R(t) pada Bab 1C secara otomatis di lantai produksi. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan mode adaptif untuk menutupi kerusakan gun mekanis atau selang air mampat hingga batas koreksi meluap.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan optik dan prediksi jadwal dressing elektroda</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemantauan optik dan prediksi jadwal dressing elektroda secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kamera visi atau pembacaan perpindahan servo untuk memantau pertumbuhan diameter muka tip dan memicu dressing sebelum batas kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menggunakan kamera visi atau pembacaan perpindahan servo untuk memantau pertumbuhan diameter muka tip dan memicu dressing sebelum batas kritis.</li>

    <li>Parameter dan konsep kunci: Diameter efektif optik; prediksi sisa umur tip (RUL); penyesuaian otomatis stepper arus berbasis data nyata..</li>

    <li>Prosedur penerapan dan validasi: Integrasikan kamera ringkas di samping unit tip dresser otomatis: setiap kali robot melakukan dressing, ukur diameter aktual dan verifikasi tidak ada retak atau penempelan paduan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter efektif optik; prediksi sisa umur tip (RUL); penyesuaian otomatis stepper arus berbasis data nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan kamera ringkas di samping unit tip dresser otomatis: setiap kali robot melakukan dressing, ukur diameter aktual dan verifikasi tidak ada retak atau penempelan paduan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inspeksi kamera otomatis mendeteksi serpihan tembaga terlepas di tepi tip dan langsung memicu penghentian terencana untuk mengganti cap sebelum 100 panel terlanjur cacat. Latihan: susun metrik efektivitas sistem perawatan prediktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma pengolahan citra digital mendalam berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan jadwal dressing kaku berbasis hitungan titik pada Bab 4E. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda penggantian tip dresser yang pisaunya tumpul meski kamera telah menunjukkan hasil permukaan tidak rata.</p>

  </details>

  <details>
  <summary><h3>D. Statistik proses (SPC) untuk diameter nugget dan laju expulsion</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan statistik proses (spc) untuk diameter nugget dan laju expulsion secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan peta kendali X-bar/R dan indeks kapabilitas proses (C_pk) untuk memantau stabilitas sambungan dari waktu ke waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerapkan peta kendali X-bar/R dan indeks kapabilitas proses (C_pk) untuk memantau stabilitas sambungan dari waktu ke waktu.</li>

    <li>Parameter dan konsep kunci: Upper/Lower Control Limit (UCL/LCL); C_pk ≥ 1,33; histogram distribusi diameter nugget.</li>

    <li>Prosedur penerapan dan validasi: Plotkan hasil rata-rata uji kupas harian ke dalam peta kendali.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Upper/Lower Control Limit (UCL/LCL); C_pk ≥ 1,33; histogram distribusi diameter nugget; analisis tren musiman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Plotkan hasil rata-rata uji kupas harian ke dalam peta kendali; selidiki penyebab khusus bila terdapat 7 titik berurutan di satu sisi rata-rata atau bila nilai C_pk merosot di bawah ambang batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta SPC bulanan menangkap pergeseran bertahap rata-rata nugget dari 5,5 mm turun ke 4,9 mm bertepatan dengan pergantian pemasok baja baru (perbedaan sedikit tebal lapisan seng). Latihan: hitung C_pk dari 10 data diameter uji kupas.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori statistik inferensial lengkap dibahas dalam Pengendalian Mutu &amp; Six Sigma.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai data hasil uji ISO 10447 (Bab 13B) secara terstruktur. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu nilai C_pk jatuh di bawah 1,0 dan keluhan perakitan muncul sebelum mengevaluasi pergeseran tren grafik SPC.</p>

  </details>

  <details>
  <summary><h3>E. Kesiapan integrasi MES dan pemeliharaan berbasis kondisi (CBM)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kesiapan integrasi mes dan pemeliharaan berbasis kondisi (cbm) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan status keausan tip, arus puncak, penurunan tekanan udara, dan waktu henti ke dalam sistem eksekusi manufaktur (MES).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyatukan status keausan tip, arus puncak, penurunan tekanan udara, dan waktu henti ke dalam sistem eksekusi manufaktur (MES).</li>

    <li>Parameter dan konsep kunci: Overall Equipment Effectiveness (OEE); MTBF/MTTR stasiun las; arsip digital kepatuhan audit OEM..</li>

    <li>Prosedur penerapan dan validasi: Sambungkan sinyal status kontroler (OPC-UA / Profinet) ke MES untuk otomatisasi pelaporan jam kerja, peringatan perawatan preventif, dan perhitungan biaya aktual per unit.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overall Equipment Effectiveness (OEE); MTBF/MTTR stasiun las; arsip digital kepatuhan audit OEM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sambungkan sinyal status kontroler (OPC-UA / Profinet) ke MES untuk otomatisasi pelaporan jam kerja, peringatan perawatan preventif, dan perhitungan biaya aktual per unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dashboard OEE waktu nyata membantu pabrik meningkatkan uptime sel robotik RSW dari 74% ke 86% dengan mengidentifikasi stasiun dress-pack yang paling sering memicu stop mikro. Latihan: rancang indikator KPI untuk satu lini pengelasan bodi.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi infrastruktur jaringan pabrik skala besar berada di ranah Teknik Industri/Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan melengkapi digitalisasi lantai produksi modern. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur log pemeliharaan manual kertas dengan alarm otomatis sehingga analisis akar masalah kronis terputus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Ekonomi Produksi dan Perancangan Jadwal Biaya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi total biaya per titik las (cost per spot), perbandingan ekonomi RSW vs alternatif mekanis/laser, serta optimalisasi daya listrik puncak.</p>

  <details>
  <summary><h3>A. Struktur biaya per titik las (energy, tips, depreciation, labor)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan struktur biaya per titik las (energy, tips, depreciation, labor) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah komponen biaya produksi untuk menentukan peluang penghematan terbesar di lini las resistansi volume tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Memecah komponen biaya produksi untuk menentukan peluang penghematan terbesar di lini las resistansi volume tinggi.</li>

    <li>Parameter dan konsep kunci: Biaya listrik per titik; biaya cap elektroda + dressing; biaya depresiasi sel robotik.</li>

    <li>Prosedur penerapan dan validasi: Hitung total biaya per 1.000 titik: C_1000 = C_energi + C_tip + C_modal + C_kerja.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya listrik per titik; biaya cap elektroda + dressing; biaya depresiasi sel robotik; biaya tenaga kerja &amp; inspeksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total biaya per 1.000 titik: C_1000 = C_energi + C_tip + C_modal + C_kerja; bandingkan antara sistem manual pedestal dan sel robotik otomatis pada volume produksi tahunan berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jalur otomatis 100.000 unit/tahun (masing-masing 2.000 titik), biaya cap elektroda dan listrik hanya sekitar 15% dari total biaya, sedangkan efisiensi siklus (waktu robot) menyumbang pengaruh terbesar. Latihan: hitung biaya listrik satu titik dengan MFDC pada tarif Rp1.445/kWh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis perpajakan atau pembiayaan sewa guna usaha.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kecepatan siklus servo gun (Bab 11B) dan umur elektroda (Bab 4A). <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Berfokus memangkas harga beli cap elektroda termurah padahal interval dressing memendek dan menurunkan output lini.</p>

  </details>

  <details>
  <summary><h3>B. Optimalisasi manajemen beban puncak (power demand interlocking)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan optimalisasi manajemen beban puncak (power demand interlocking) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari penalti beban puncak listrik pabrik dengan mencegah puluhan mesin las titik menyala pada milidetik yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghindari penalti beban puncak listrik pabrik dengan mencegah puluhan mesin las titik menyala pada milidetik yang sama.</li>

    <li>Parameter dan konsep kunci: Peak kVA demand; weld interlocking (sequencing); batas tunggu interlock (100–300 ms).</li>

    <li>Prosedur penerapan dan validasi: Kelompokkan mesin ke dalam grup interlock PLC: bila satu mesin sedang mengalirkan arus puncak, mesin lain menahan perintah selama 1–3 siklus tanpa terasa memengaruhi waktu total robot.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peak kVA demand; weld interlocking (sequencing); batas tunggu interlock (100–300 ms); penghematan biaya langganan PLN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan mesin ke dalam grup interlock PLC: bila satu mesin sedang mengalirkan arus puncak, mesin lain menahan perintah selama 1–3 siklus tanpa terasa memengaruhi waktu total robot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan interlocking 8 stasiun gun berdaya besar memangkas puncak arus trafo pabrik hingga 45%, sehingga terhindar dari investasi upgrade trafo gardu baru senilai ratusan juta rupiah. Latihan: buat simulasi sederhana antrean 4 mesin dalam satu grup interlock.</p>

  <h4>Batas Cakupan</h4>
  <p>Manajemen daya tarif khusus industri besar dibahas dalam Teknik Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi kebutuhan daya Bab 5A–5B. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk terlalu banyak mesin dalam satu rantai interlock hingga waktu tunggu menunda pergerakan robot (bottleneck).</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan ekonomi: RSW vs Laser Spot/Remote vs Clinching/Rivet</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan perbandingan ekonomi: rsw vs laser spot/remote vs clinching/rivet secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun panduan keputusan investasi kapan memilih RSW tradisional dibanding teknologi penggabungan alternatif tanpa panas/sinar tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun panduan keputusan investasi kapan memilih RSW tradisional dibanding teknologi penggabungan alternatif tanpa panas/sinar tinggi.</li>

    <li>Parameter dan konsep kunci: Investasi awal (capex); biaya bahan habis pakai (paku keling vs tanpa bahan); kebutuhan akses satu/dua sisi.</li>

    <li>Prosedur penerapan dan validasi: Bandingkan total biaya kepemilikan 5 tahun (TCO) berdasarkan jenis material (baja vs Al), kebutuhan akses sisi tunggal, serta tingkat otomatisasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Investasi awal (capex); biaya bahan habis pakai (paku keling vs tanpa bahan); kebutuhan akses satu/dua sisi; kecepatan siklus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan total biaya kepemilikan 5 tahun (TCO) berdasarkan jenis material (baja vs Al), kebutuhan akses sisi tunggal, serta tingkat otomatisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lembaran baja karbon berakses dua sisi, RSW menawarkan biaya per sambungan terendah (~Rp35–Rp60/titik) dibanding self-piercing rivet (SPR ~Rp450–Rp700/titik akibat harga paku). SPR baru unggul pada pasangan baja–aluminium. Latihan: petakan proses paling ekonomis untuk 4 komponen otomotif.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian proses laser remote dibahas mendalam pada Blueprint Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kejelasan pemilihan teknologi lintas buku dalam rumpun Pengelasan. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih teknologi rivet mekanis yang lebih mahal padahal komponen masih baja murni berakses dua sisi.</p>

  </details>

  <details>
  <summary><h3>D. Pengurangan scrap dan biaya perbaikan titik las (rework)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengurangan scrap dan biaya perbaikan titik las (rework) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kerugian tersembunyi akibat titik terlewat, expulsion parah, atau kegagalan uji kupas yang memaksa pembuangan panel.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menghitung kerugian tersembunyi akibat titik terlewat, expulsion parah, atau kegagalan uji kupas yang memaksa pembuangan panel.</li>

    <li>Parameter dan konsep kunci: Biaya rework (pengeboran + plug welding manual); nilai tambah komponen hilang; biaya karantina batch..</li>

    <li>Prosedur penerapan dan validasi: Pantau indikator first-pass yield (FPY) per stasiun.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya rework (pengeboran + plug welding manual); nilai tambah komponen hilang; biaya karantina batch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau indikator first-pass yield (FPY) per stasiun; alokasikan anggaran perawatan prediktif tip dresser dan sensor servo untuk mencegah cacat jauh sebelum pemeriksaan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memangkas tingkat rework titik las dari 1,2% ke 0,2% pada pabrik bervolume 500 panel/hari menghemat ratusan jam lembur operator perbaikan dan menaikkan kualitas kosmetik permukaan. Latihan: hitung payback period pembelian satu unit camera tip checker.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori Cost of Poor Quality (COPQ) secara umum diulas dalam Pengendalian Mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemantauan adaptif Bab 14B dengan efisiensi finansial. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai rendah biaya satu kali perbaikan manual padahal panas las busur perbaikan merusak akurasi dimensi komponen.</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan kapasitas lini dan keseimbangan waktu siklus (takt time)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan perhitungan kapasitas lini dan keseimbangan waktu siklus (takt time) secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pembagian jumlah titik las per robot agar seluruh stasiun selesai bersamaan dalam batas takt time lini produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang pembagian jumlah titik las per robot agar seluruh stasiun selesai bersamaan dalam batas takt time lini produksi.</li>

    <li>Parameter dan konsep kunci: Takt time pabrik (detik/unit); jumlah titik per stasiun; waktu perpindahan robot (air-cut).</li>

    <li>Prosedur penerapan dan validasi: Bagi total waktu siklus yang tersedia dengan rata-rata waktu per titik (1,2–2,5 s termasuk perpindahan) untuk menentukan jumlah minimum stasiun robot dan cadangan waktu untuk tip dressing.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Takt time pabrik (detik/unit); jumlah titik per stasiun; waktu perpindahan robot (air-cut); waktu dressing berkala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi total waktu siklus yang tersedia dengan rata-rata waktu per titik (1,2–2,5 s termasuk perpindahan) untuk menentukan jumlah minimum stasiun robot dan cadangan waktu untuk tip dressing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk takt time 60 detik/bodi mobil dan rata-rata waktu las 2,0 s/titik (termasuk air-cut), satu robot efektif menyelesaikan ~24 titik las (menyisakan 20% waktu untuk reposisi dan pemuatan). Latihan: hitung jumlah robot untuk 240 titik las per bodi.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi penyeimbangan lini perakitan skala penuh dibahas di Manajemen Operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi dasar perancangan pabrik baru. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan waktu jepit klem fixture dan pergerakan tip dressing dalam perhitungan kapasitas teori.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Khusus: Baterai Kendaraan Listrik, Elektronik, dan Medis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perkembangan aplikasi presisi tinggi berskala mikro pada tab baterai lithium-ion, konektor elektronik, dan implan baja tahan karat medis.</p>

  <details>
  <summary><h3>A. Micro-resistance welding pada tab baterai dan busbar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan micro-resistance welding pada tab baterai dan busbar secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengendalikan energi milidetik ultra-presisi untuk menyambung foil tembaga/nikel/aluminium tipis (0,1–0,3 mm) tanpa merusak sel baterai.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengendalikan energi milidetik ultra-presisi untuk menyambung foil tembaga/nikel/aluminium tipis (0,1–0,3 mm) tanpa merusak sel baterai.</li>

    <li>Parameter dan konsep kunci: Elektroda paralel (parallel-gap / series welding); pulsa CD sangat pendek (1–5 ms); energi Joule terkendali (5–80 J).</li>

    <li>Prosedur penerapan dan validasi: Gunakan konfigurasi parallel-gap saat hanya ada akses satu sisi di atas kutub baterai.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elektroda paralel (parallel-gap / series welding); pulsa CD sangat pendek (1–5 ms); energi Joule terkendali (5–80 J); ketahanan getar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konfigurasi parallel-gap saat hanya ada akses satu sisi di atas kutub baterai; verifikasi kekuatan tarik-kupas (peel force) dan nilai resistansi kontak listrik sambungan (μΩ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyambungan strip nikel murni 0,15 mm ke kutub negatif baja berlapis nikel sel silinder 21700 memakai 2 titik paralel pada 32 J menghasilkan kuat kupas &gt; 45 N dan kenaikan resistansi &lt; 0,2 mΩ. Latihan: identifikasi penyebab lubang gosong pada terminal tipis.</p>

  <h4>Batas Cakupan</h4>
  <p>Alternatif las laser galvo untuk modul baterai EV besar dibahas di Blueprint Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penggunaan CD dan elektroda W/Mo (Bab 5C dan Bab 9D). <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gaya tekan terlalu rendah yang membuat percikan panas menembus dinding tipis kaleng baterai dan memicu bahaya termal.</p>

  </details>

  <details>
  <summary><h3>B. Series welding dan indirect welding pada panel tampak</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan series welding dan indirect welding pada panel tampak secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pengaturan dua elektroda di satu sisi pelat untuk mencegah bekas cekungan (zero-mark) pada permukaan kosmetik luar peralatan rumah tangga.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjelaskan pengaturan dua elektroda di satu sisi pelat untuk mencegah bekas cekungan (zero-mark) pada permukaan kosmetik luar peralatan rumah tangga.</li>

    <li>Parameter dan konsep kunci: Jalur arus seri (series path); lempeng pendukung tembaga masif (backup bar); efek shunting pelat atas.</li>

    <li>Prosedur penerapan dan validasi: Tempatkan pelat berpenampilan kosmetik menghadap pelat tembaga datar lebar yang menyebar panas, sementara kedua elektroda menekan dari sisi belakang tersembunyi untuk menghindari jejak indentasi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur arus seri (series path); lempeng pendukung tembaga masif (backup bar); efek shunting pelat atas; zero-marking.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tempatkan pelat berpenampilan kosmetik menghadap pelat tembaga datar lebar yang menyebar panas, sementara kedua elektroda menekan dari sisi belakang tersembunyi untuk menghindari jejak indentasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pintu kulkas baja tahan karat menerapkan indirect projection welding di sisi dalam sehingga permukaan luar tetap mengilap sempurna tanpa perlu pemolesan ulang pasca-las. Latihan: gambarkan jalur aliran arus listrik pada skema series welding.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aplikasi pengelasan panel bodi otomotif luar dengan perekat struktural.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan konsep arus shunting (Bab 3B) menjadi keunggulan desain kosmetik. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pelat atas terlalu tebal tanpa backup tembaga yang baik sehingga arus lebih memilih melompat lurus melalui pelat atas.</p>

  </details>

  <details>
  <summary><h3>C. Pengelasan kawat halus, kumparan motor, dan terminal sakelar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pengelasan kawat halus, kumparan motor, dan terminal sakelar secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan teknik hot-staking dan compaction fusing untuk menyambung kawat tembaga berenamel tanpa mengupas lapisan isolasi sebelumnya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguraikan teknik hot-staking dan compaction fusing untuk menyambung kawat tembaga berenamel tanpa mengupas lapisan isolasi sebelumnya.</li>

    <li>Parameter dan konsep kunci: Compaction resistance fusing; suhu bakar enamel (300–500 °C); elektroda tungsten bertakik.</li>

    <li>Prosedur penerapan dan validasi: Berikan tekanan awal ringan dan pulsa pemanasan pra-las untuk menguapkan lapisan pernis isolasi kawat, dilanjutkan kenaikan gaya tekan cepat untuk mengunci penyatuan logam tembaga.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Compaction resistance fusing; suhu bakar enamel (300–500 °C); elektroda tungsten bertakik; penurunan resistansi kontak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan tekanan awal ringan dan pulsa pemanasan pra-las untuk menguapkan lapisan pernis isolasi kawat, dilanjutkan kenaikan gaya tekan cepat untuk mengunci penyatuan logam tembaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyambungan 6 ujung kawat magnet berenamel Ø 0,4 mm ke kait komutator motor starter memakai elektroda tungsten beralur U menuntaskan pengupasan dan fusi sekaligus dalam 0,3 detik. Latihan: diagnosis patah getas kawat di leher kait.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses penyolderan timah elektronik dibahas terpisah pada Buku 50.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan prinsip heat balance Bab 9D. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menahan arus terlalu lama pada kawat halus hingga serat tembaga mengkristal besar (over-annealed) dan putus saat bergetar.</p>

  </details>

  <details>
  <summary><h3>D. Standar kebersihan dan validasi las perangkat medis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan standar kebersihan dan validasi las perangkat medis secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani sambungan mikro paduan titanium, Nitinol, dan stainless 316L pada kawat ortodonti serta instrumen bedah bebas kontaminasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menangani sambungan mikro paduan titanium, Nitinol, dan stainless 316L pada kawat ortodonti serta instrumen bedah bebas kontaminasi.</li>

    <li>Parameter dan konsep kunci: Mikro-las ruang bersih (cleanroom); pengujian tarik 100% non-destruktif; validasi proses IQ/OQ/PQ.</li>

    <li>Prosedur penerapan dan validasi: Gunakan elektroda bebas residu oli dengan pengelasan sangat cepat dalam perlindungan gas inert opsional (argon lokal) untuk mencegah oksidasi permukaan yang mengganggu biokompatibilitas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mikro-las ruang bersih (cleanroom); pengujian tarik 100% non-destruktif; validasi proses IQ/OQ/PQ; keterlacakan lot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan elektroda bebas residu oli dengan pengelasan sangat cepat dalam perlindungan gas inert opsional (argon lokal) untuk mencegah oksidasi permukaan yang mengganggu biokompatibilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyambungan pegas mikro stainless 316L berdiameter 0,25 mm pada alat bedah laparoskopi divalidasi dengan uji tarik 100% sesuai protokol PQ untuk menjamin nol kegagalan di dalam tubuh pasien. Latihan: jelaskan perbedaan IQ, OQ, dan PQ pada alat las medis.</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan uji biokompatibilitas ISO 10993 berada di bidang Ilmu Kesehatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip kontrol mutu ketat Bab 13E ke domain berisiko tinggi. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai elektroda tembaga yang telah digunakan pada baja karbon sehingga partikel besi mengontaminasi permukaan medis.</p>

  </details>

  <details>
  <summary><h3>E. Tren masa depan: baterai solid-state dan material ringan multi-lapis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan tren masa depan: baterai solid-state dan material ringan multi-lapis secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau kesiapan las resistansi menghadapi tren kendaraan listrik ringan, baja generasi ketiga (3rd Gen AHSS), dan modul baterai bertegangan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Meninjau kesiapan las resistansi menghadapi tren kendaraan listrik ringan, baja generasi ketiga (3rd Gen AHSS), dan modul baterai bertegangan tinggi.</li>

    <li>Parameter dan konsep kunci: Baja 3rd Gen (kuat &amp; ulet); pelapisan elektroda nano; kontrol daya presisi mikrodetik.</li>

    <li>Prosedur penerapan dan validasi: Evaluasi kemampuan adaptif peralatan pabrik saat ini terhadap ketebalan pelat makin tipis dan variasi paduan baru.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baja 3rd Gen (kuat &amp; ulet); pelapisan elektroda nano; kontrol daya presisi mikrodetik; keberlanjutan tanpa bahan habis pakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kemampuan adaptif peralatan pabrik saat ini terhadap ketebalan pelat makin tipis dan variasi paduan baru; prioritaskan sumber daya inverter frekuensi tinggi yang fleksibel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baja 3rd Gen 1200 MPa mampu mencapai elongation lebih tinggi dibanding DP konvensional namun memerlukan pemantauan kurva resistansi 1 kHz untuk mengendalikan retak LME dan porositas. Latihan: rangkum strategi transisi lini produksi 5 tahun ke depan.</p>

  <h4>Batas Cakupan</h4>
  <p>Prediksi pasar otomotif komersial berada di luar cakupan teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menghubungkan pembahasan menuju proyek perancangan terpadu. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Berinvestasi pada mesin las AC konvensional baru saat peta jalan produk pabrik mulai beralih ke baja ultra-tinggi dan aluminium.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Integrasi: Penyambungan Braket dan Panel Struktur</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penerapan nyata seluruh aturan mulai dari pemilihan parameter, desain elektroda, hingga pemecahan masalah produksi pada dua skenario industri.</p>

  <details>
  <summary><h3>A. Studi kasus A: RSW baja DP600 ke baja lunak pada pilar bodi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan studi kasus a: rsw baja dp600 ke baja lunak pada pilar bodi secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun jadwal pengelasan lengkap kombinasi baja DP600 (1,4 mm) dan baja lunak DC04 (1,0 mm) dengan uji kupas dan kekerasan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyusun jadwal pengelasan lengkap kombinasi baja DP600 (1,4 mm) dan baja lunak DC04 (1,0 mm) dengan uji kupas dan kekerasan.</li>

    <li>Parameter dan konsep kunci: Acuan ketebalan t_min = 1,0 mm; target d = 5,0 mm; kekuatan geser &amp; silang.</li>

    <li>Prosedur penerapan dan validasi: Tetapkan gaya awal berbasis pelat kuat (4,0 kN), gunakan MFDC 1000 Hz, uji matriks arus 7,5–10,5 kA, pilih arus di tengah lobe yang menghasilkan button pullout pada pelat tipis tanpa expulsion.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Acuan ketebalan t_min = 1,0 mm; target d = 5,0 mm; kekuatan geser &amp; silang; pemetaan lobe.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan gaya awal berbasis pelat kuat (4,0 kN), gunakan MFDC 1000 Hz, uji matriks arus 7,5–10,5 kA, pilih arus di tengah lobe yang menghasilkan button pullout pada pelat tipis tanpa expulsion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil optimasi menghasilkan jadwal 2 pulsa × 6 siklus pada 8,8 kA, hold time 10 siklus, gaya 4,0 kN, memberi diameter nugget rata-rata 5,2 mm (lulus 5√1,0) dan mode patah plug 100%. Latihan: hitung perubahan parameter bila pelat DP600 diganti DP800.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua pelat; tumpukan tiga pelat mengacu pada Bab 3E.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3A/3D, Bab 5B, Bab 10A, dan ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan arus terlalu rendah mengikuti pelat lunak saja sehingga nugget tidak melebur kuat ke sisi baja DP600.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus B: RPW mur proyeksi M10 pada rangka baja tebal 3 mm</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan studi kasus b: rpw mur proyeksi m10 pada rangka baja tebal 3 mm secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang stasiun pengelasan mur persegi M10 menggunakan sumber daya MFDC/CD dengan pemantauan sensor perpindahan (LVDT).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Merancang stasiun pengelasan mur persegi M10 menggunakan sumber daya MFDC/CD dengan pemantauan sensor perpindahan (LVDT).</li>

    <li>Parameter dan konsep kunci: Mur M10 (4 proyeksi); pelat S355 tebal 3,0 mm; uji torsi &amp; push-out.</li>

    <li>Prosedur penerapan dan validasi: Gunakan elektroda datar paduan Cu-Cr-Zr berpendingin air dengan pin pemandu keramik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mur M10 (4 proyeksi); pelat S355 tebal 3,0 mm; uji torsi &amp; push-out; kontrol tinggi luluh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan elektroda datar paduan Cu-Cr-Zr berpendingin air dengan pin pemandu keramik; atur gaya tinggi 6,5 kN, waktu 14 siklus, dan batas sensor LVDT 0,6–1,1 mm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 30 sampel kualifikasi lulus uji torsi ≥ 45 N·m (putus di baut uji) dan gaya push-out ≥ 8,5 kN tanpa satu pun kerusakan ulir akibat percikan arus. Latihan: susun rencana respons bila 1 mur terbaca gagal pada LVDT.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengencangan baut pada perakitan akhir tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7A/7C/7E dan Bab 13E secara utuh. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gaya tekan terlalu kecil untuk pelat tebal 3 mm sehingga keempat proyeksi tidak meluluh seragam.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus C: Seam welding tangki bahan bakar berlapis seng</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan studi kasus c: seam welding tangki bahan bakar berlapis seng secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi masalah kebocoran mikro berkala pada sudut tangki akibat kecepatan linier tidak seragam dan keausan roda.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mengatasi masalah kebocoran mikro berkala pada sudut tangki akibat kecepatan linier tidak seragam dan keausan roda.</li>

    <li>Parameter dan konsep kunci: Pelat terne/Zn 1,2 mm; overlap target 40%; kecepatan jalan 2,0 m/min.</li>

    <li>Prosedur penerapan dan validasi: Audit profil kecepatan di area tikungan sudut, aktifkan kompensasi perlambatan sudut pada kontroler, dan ganti pembersihan roda manual dengan scraper knurl otomatis.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelat terne/Zn 1,2 mm; overlap target 40%; kecepatan jalan 2,0 m/min; perawatan knurl otomatis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit profil kecepatan di area tikungan sudut, aktifkan kompensasi perlambatan sudut pada kontroler, dan ganti pembersihan roda manual dengan scraper knurl otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah modifikasi kontrol kecepatan sudut dan perawatan knurl, angka penolakan pada uji bubble test akhir turun drastis dari 3,8% menjadi 0,15%. Latihan: buat peta inspeksi awal shift lini tangki.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses pengecatan anti-karat eksternal tangki berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6B/6D/6E dengan kualitas produksi massal. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan arus tinggi konstan saat kecepatan jalan melambat tajam di tikungan sehingga pelat tipis terbakar tembus.</p>

  </details>

  <details>
  <summary><h3>D. Analisis akar masalah (RCA) lonjakan expulsion di shift malam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan analisis akar masalah (rca) lonjakan expulsion di shift malam secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan langkah sistematis melacak penyebab munculnya cacat tiba-tiba dengan menggunakan data weld checker dan inspeksi mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Mempraktikkan langkah sistematis melacak penyebab munculnya cacat tiba-tiba dengan menggunakan data weld checker dan inspeksi mekanis.</li>

    <li>Parameter dan konsep kunci: Data arus aktual; profil air pendingin; perubahan lot baja.</li>

    <li>Prosedur penerapan dan validasi: Gunakan metode 5-Why berbasis bukti terukur: periksa catatan SPC, bandingkan bacaan arus/gaya malam vs siang, uji lot baja, serta inspeksi kondisi dress-pack dan tip dresser.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data arus aktual; profil air pendingin; perubahan lot baja; pemeriksaan kelembapan/oli permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode 5-Why berbasis bukti terukur: periksa catatan SPC, bandingkan bacaan arus/gaya malam vs siang, uji lot baja, serta inspeksi kondisi dress-pack dan tip dresser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>RCA menemukan bahwa shift malam meningkatkan temperatur chiller pendingin untuk menghemat energi sehingga air naik ke 42 °C, melunakkan tip tembaga dan memicu expulsion pada 8% titik. Pengembalian setpoint 20 °C menuntaskan masalah. Latihan: susun diagram tulang ikan untuk cacat stick weld.</p>

  <h4>Batas Cakupan</h4>
  <p>Metodologi RCA korporat umum diuraikan di rumpun Analisis Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4C, Bab 12B, dan Bab 14A dalam skenario pemecahan masalah nyata. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti program arus utama pada robot tanpa menemukan akar perubahan fisik yang terjadi di shift malam.</p>

  </details>

  <details>
  <summary><h3>E. Kompilasi standar kerja operator dan panduan pemecahan masalah</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan kompilasi standar kerja operator dan panduan pemecahan masalah secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan visual satu halaman (One-Point Lesson) yang mudah dipahami operator lantai produksi untuk pemeliharaan harian.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menyajikan panduan visual satu halaman (One-Point Lesson) yang mudah dipahami operator lantai produksi untuk pemeliharaan harian.</li>

    <li>Parameter dan konsep kunci: One-Point Lesson (OPL); foto standar tip bagus vs aus; batas terima visual.</li>

    <li>Prosedur penerapan dan validasi: Tempatkan lembar kerja laminasi tepat di samping panel kontrol tiap stasiun: tampilkan nilai arus/gaya nominal, jadwal dressing, dan batas tegas kapan mesin harus dihentikan untuk memanggil teknisi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>One-Point Lesson (OPL); foto standar tip bagus vs aus; batas terima visual; jalur eskalasi cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tempatkan lembar kerja laminasi tepat di samping panel kontrol tiap stasiun: tampilkan nilai arus/gaya nominal, jadwal dressing, dan batas tegas kapan mesin harus dihentikan untuk memanggil teknisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan OPL visual bergambar pada 12 stasiun manual memangkas waktu respons gangguan ringan dari 15 menit menjadi &lt; 3 menit dan meningkatkan disiplin operator memeriksa air pendingin. Latihan: rancang 1 lembar OPL untuk perawatan tip dresser.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem pelatihan operator jangka panjang dibahas pada disiplin Pendidikan/HR.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum penyusunan paket prosedur produksi akhir di Bab 18. <strong>Sumber:</strong> AWS Welding Handbook, 9th Ed., Vol. 3 Part 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan SOP hanya di rak kantor manajer mutu tanpa versi visual ringkas di dekat stasiun kerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek Terpadu: Dari Desain Sambungan hingga Rilis Produksi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum alur kerja utuh perancangan, validasi, pengadaan perkakas, dan audit kesiapan produksi untuk lini pengelasan resistansi baru.</p>

  <details>
  <summary><h3>A. Tinjauan gambar komponen, material, dan kode standar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan tinjauan gambar komponen, material, dan kode standar secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan gambar teknik menjadi matriks titik las lengkap (jumlah titik, ketebalan tumpukan, lapisan permukaan, dan kelas mutu).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menerjemahkan gambar teknik menjadi matriks titik las lengkap (jumlah titik, ketebalan tumpukan, lapisan permukaan, dan kelas mutu).</li>

    <li>Parameter dan konsep kunci: Weld matrix table; kode kelas kritis (keselamatan/struktural/non-kritis); toleransi akses &amp; pitch..</li>

    <li>Prosedur penerapan dan validasi: Klasifikasikan setiap sambungan ke dalam tingkat kekritisan untuk menetapkan frekuensi pengujian destruktif, kebutuhan monitor adaptif, dan desain gun akses.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Weld matrix table; kode kelas kritis (keselamatan/struktural/non-kritis); toleransi akses &amp; pitch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan setiap sambungan ke dalam tingkat kekritisan untuk menetapkan frekuensi pengujian destruktif, kebutuhan monitor adaptif, dan desain gun akses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perakitan sub-rangka kursi kendaraan, 42 titik las dipetakan menjadi 18 titik Kelas A (uji kupas harian + kontrol adaptif) dan 24 titik Kelas B (uji berkala). Latihan: buat tabel weld matrix dari sketsa dua braket.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kekuatan struktural tabrakan bukan tugas perancang las.</p>

  <h4>Keterkaitan</h4>
  <p>Menarik benang merah dari Bab 3, Bab 9, dan ISO 14373:2015. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan seluruh titik las dengan tingkat pengawasan tinggi sama rata yang membebani waktu uji dan biaya produksi.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan mesin, sumber daya, dan desain elektroda awal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan pemilihan mesin, sumber daya, dan desain elektroda awal secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapasitas kVA/arus puncak, pilihan MFDC vs CD vs AC, geometri C/X gun, serta daftar elektroda dan unit pendingin.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menentukan kapasitas kVA/arus puncak, pilihan MFDC vs CD vs AC, geometri C/X gun, serta daftar elektroda dan unit pendingin.</li>

    <li>Parameter dan konsep kunci: Sizing beban listrik puncak; daftar panjang lengan &amp; defleksi; tabel suku cadang elektroda (BOM cap)..</li>

    <li>Prosedur penerapan dan validasi: Pilih sumber daya dengan cadangan arus 20%–30% di atas kebutuhan maksimum material terkuat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sizing beban listrik puncak; daftar panjang lengan &amp; defleksi; tabel suku cadang elektroda (BOM cap).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sumber daya dengan cadangan arus 20%–30% di atas kebutuhan maksimum material terkuat; verifikasi ketersediaan air pendingin dan tekanan udara konstan untuk seluruh sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini baru berbahan campuran DP600 dan baja lunak menetapkan MFDC 1000 Hz berkapasitas 18 kA dengan servo gun 5 kN dan unit tip dresser otomatis di setiap stasiun. Latihan: hitung total kebutuhan laju alir air pendingin untuk 6 stasiun robot.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengadaan komersial vendor berada di luar lingkup teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan keputusan teknis Bab 4, Bab 5, dan Bab 11. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli mesin tanpa cadangan arus cukup sehingga tidak mampu menaikkan stepper arus saat elektroda mulai aus.</p>

  </details>

  <details>
  <summary><h3>C. Penyusunan weldability lobe dan penerbitan WPS resmi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan penyusunan weldability lobe dan penerbitan wps resmi secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan percobaan matriks parameter pada kupon material nyata, menguji kupas dan silang, lalu menerbitkan dokumen WPS ISO 15609-5.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menjalankan percobaan matriks parameter pada kupon material nyata, menguji kupas dan silang, lalu menerbitkan dokumen WPS ISO 15609-5.</li>

    <li>Parameter dan konsep kunci: Grafik lobe tervalidasi; parameter nominal (I, t, F, squeeze, hold); batas kendali stepper arus.</li>

    <li>Prosedur penerapan dan validasi: Pastikan lebar jendela arus lobe ≥ 1,5 kA pada titik kerja nominal.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grafik lobe tervalidasi; parameter nominal (I, t, F, squeeze, hold); batas kendali stepper arus; lampiran makro.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan lebar jendela arus lobe ≥ 1,5 kA pada titik kerja nominal; dokumentasikan foto penampang makro dan hasil uji mekanis sebagai dasar hukum PQR (ISO 15614-12).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji coba 18 pasangan parameter menetapkan titik kerja tengah lobe dengan lebar aman 2,1 kA, lulus uji tarik-silang dan uji kupas 10/10 full button pullout. Latihan: terbitkan satu draf WPS lengkap untuk baja 1,2 mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbedaan format WPS spesifik antar pabrikan otomotif mengacu dokumen OEM terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3D, Bab 10, dan Bab 13E. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerbitkan WPS berdasarkan satu kali titik uji berhasil tanpa memetakan seberapa dekat kondisi tersebut ke ambang expulsion.</p>

  </details>

  <details>
  <summary><h3>D. Validasi pra-produksi (run-at-rate) dan pelatihan operator</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan validasi pra-produksi (run-at-rate) dan pelatihan operator secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji lini pada kecepatan takt time penuh selama beberapa jam kontinu untuk menangkap masalah panas elektroda, interlock daya, dan aliran air.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menguji lini pada kecepatan takt time penuh selama beberapa jam kontinu untuk menangkap masalah panas elektroda, interlock daya, dan aliran air.</li>

    <li>Parameter dan konsep kunci: Run-at-rate trial; verifikasi suhu air kontinu; pengujian interlock daya puncak.</li>

    <li>Prosedur penerapan dan validasi: Jalankan minimal 100–300 unit beruntun pada kecepatan produksi nyata.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Run-at-rate trial; verifikasi suhu air kontinu; pengujian interlock daya puncak; sertifikasi kompetensi operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan minimal 100–300 unit beruntun pada kecepatan produksi nyata; pantau kenaikan arus stepper, kestabilan tekanan udara, serta kepatuhan waktu tip dressing sebelum masuk produksi massal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji run-at-rate selama 4 jam mengungkap terjadinya drop tegangan pada robot nomor 4 saat berbarengan dengan nomor 2; penambahan jeda interlock 2 siklus menyelesaikannya tuntas. Latihan: buat checklist uji run-at-rate.</p>

  <h4>Batas Cakupan</h4>
  <p>Skema sertifikasi personel eksternal di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 14, Bab 15B/15E, dan standar kesiapan lini otomotif. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyetujui rilis produksi massal dari hasil uji lambat laboratorium tanpa menguji beban termal kecepatan penuh.</p>

  </details>

  <details>
  <summary><h3>E. Audit release gate dan kompilasi paket data mutu</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan audit release gate dan kompilasi paket data mutu secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup siklus pembangunan lini dengan penandatanganan gerbang pelepasan produksi, kalibrasi akhir sensor, dan pengarsipan rekaman mutu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menutup siklus pembangunan lini dengan penandatanganan gerbang pelepasan produksi, kalibrasi akhir sensor, dan pengarsipan rekaman mutu.</li>

    <li>Parameter dan konsep kunci: Release gate produksi; sertifikat kalibrasi load cell/weld checker; arsip log data OK/NOK.</li>

    <li>Prosedur penerapan dan validasi: Pastikan seluruh item wajib tuntas: (1) WPS/PQR sah tertanda tangan, (2) sensor terkalibrasi, (3) sistem keselamatan dan E-stop lolos uji, dan (4) uji sampel pembuka lulus.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Release gate produksi; sertifikat kalibrasi load cell/weld checker; arsip log data OK/NOK; panduan OPL terpasang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh item wajib tuntas: (1) WPS/PQR sah tertanda tangan, (2) sensor terkalibrasi, (3) sistem keselamatan dan E-stop lolos uji, dan (4) uji sampel pembuka lulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 6 stasiun robot melewati audit release gate dengan tingkat expulsion 0,1%, nilai C_pk diameter nugget 1,62, dan arsip log digital aktif tersambung ke server pabrik. Latihan: susun daftar periksa serah terima akhir proyek.</p>

  <h4>Batas Cakupan</h4>
  <p>Manajemen proyek konstruksi gedung pabrik tidak termasuk cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup integrasi prosedur Bab 18A–18D sebelum evaluasi berkelanjutan pada Bab 18F; sesuai AWS C1.1M/C1.1:2019-AMD1. <strong>Sumber:</strong> AWS C1.1M/C1.1:2019-AMD1 (Recommended Practices for Resistance Welding).</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai produksi massal dengan fitur interlock keselamatan atau peringatan alarm kualitas yang masih dalam status non-aktif.</p>

  </details>

  <details>
  <summary><h3>F. Evaluasi kinerja pasca-rilis dan pembaruan perpustakaan parameter</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan evaluasi kinerja pasca-rilis dan pembaruan perpustakaan parameter secara operasional untuk mendukung perancangan dan pengendalian mutu pengelasan resistansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis data cacat lapangan, umur aktual elektroda, serta konsumsi energi setelah 3 bulan produksi untuk menyempurnakan standar internal perusahaan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Menganalisis data cacat lapangan, umur aktual elektroda, serta konsumsi energi setelah 3 bulan produksi untuk menyempurnakan standar internal perusahaan.</li>

    <li>Parameter dan konsep kunci: Variansi umur tip aktual vs rencana; tren C_pk 90 hari; laporan OEE dan MTBF.</li>

    <li>Prosedur penerapan dan validasi: Kumpulkan umpan balik operator dan teknisi perawatan, bandingkan biaya aktual per titik terhadap anggaran awal, lalu revisi batas stepper arus maupun interval dressing di perpustakaan standar perusahaan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variansi umur tip aktual vs rencana; tren C_pk 90 hari; laporan OEE dan MTBF; pembaruan katalog WPS induk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan umpan balik operator dan teknisi perawatan, bandingkan biaya aktual per titik terhadap anggaran awal, lalu revisi batas stepper arus maupun interval dressing di perpustakaan standar perusahaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjauan 90 hari menunjukkan penggantian ke tip Cu-Al₂O₃ pada pelat galvanis memangkas waktu henti dressing hingga 32% dan menaikkan C_pk menjadi 1,78, sehingga dijadikan standar baru untuk lini berikutnya. Latihan: susun ringkasan lessons learned 1 halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit keuangan tahunan perusahaan berada di luar lingkup rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab (91 subbab) Blueprint Buku 45 berdasarkan ISO 14373:2015 dan AWS Welding Handbook 9th Ed., Vol. 3 Part 2. <strong>Sumber:</strong> ISO 14373:2015 / ISO 10447 / ISO 14329.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan evaluasi data 90 hari pertama sehingga peluang optimasi biaya elektroda dan waktu siklus terlewatkan selamanya.</p>

  </details>

</details>
