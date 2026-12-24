<h1>Kurva Sistem dan Titik Terbaik: BEP, Throttling, dan Retrofit</h1>

<h2>Daftar Bab Buku 78</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas analisis sistem pemompaan lengkap: penyusunan kurva sistem, titik operasi, BEP/POR/AOR, throttling vs VFD, operasi paralel/seri, kavitasi sistem, surge dan water hammer, audit efisiensi MEI/EEI, instrumentasi, pemantauan getaran, dan perhitungan payback retrofit. Konstruksi detail komponen pompa dibahas di Buku 77; penurunan rugi pipa mayor-minor di Buku 08; pompa panas di Buku 56; dan studi kasus lintas mesin/LCC revamping di Buku 82.</p>

<p><strong>Rujukan Utama:</strong> ANSI/HI 9.6.3-2017 (<em>Guideline for Allowable Operating Region</em>); ISO 9906:2012 (<em>Hydraulic performance acceptance tests</em>); Karassik et al. (2008), <em>Pump Handbook</em> (4th ed., McGraw-Hill); Europump &amp; Hydraulic Institute (2004), <em>Variable Speed Pumping</em>; ISO 10816 / ISO 20816 (<em>Mechanical vibration evaluation</em>).</p>

<details>
<summary><h2>Bab 1: Penyusunan kurva sistem pemompaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penyusunan kurva sistem pemompaan melalui rangkaian materi: Head statis total dan komponen tekanan tangki, Komponen rugi gesek kuadratik $k Q^2$, Pengaruh head kecepatan dan perubahan diameter pipa, Kurva sistem terbuka vs sirkulasi tertutup (loop), Pergeseran kurva sistem akibat kerak pipa dan level tangki.</p>

  <details>
  <summary><h3>A. Head statis total dan komponen tekanan tangki</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung komponen head tetap sistem yang tidak bergantung pada laju alir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung komponen head tetap sistem yang tidak bergantung pada laju alir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $H_{\text{statis}} = (z_2 - z_1) + \frac{P_2 - P_1}{\rho g}$ dengan $z$ elevasi muka cairan dan $P$ tekanan permukaan tangki.</li><li>Langkah analisis utama: ukur beda ketinggian permukaan air sumber dan tujuan.</li><li>Titik kendali dan verifikasi: jumlahkan sebagai titik potong sumbu tegak ($Q=0$) kurva sistem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$H_{\text{statis}} = (z_2 - z_1) + \frac{P_2 - P_1}{\rho g}$ dengan $z$ elevasi muka cairan dan $P$ tekanan permukaan tangki.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur beda ketinggian permukaan air sumber dan tujuan; 2. Konversi selisih tekanan kedua tangki ke meter kolom fluida; 3. Jumlahkan sebagai titik potong sumbu tegak ($Q=0$) kurva sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tangki hisap terbuka ($P_1=0$ gauge, $z_1=2$ m) memompa air ($\rho=1.000$) ke tangki bertekanan $P_2=150$ kPa gauge pada $z_2=14$ m. Hitung $H_{\text{statis}}$. <em>Kunci singkat:</em> $(14-2) + 150.000/9.810 \approx 12 + 15{,}29 = 27{,}29$ m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penurunan rumus rugi gesek mayor Darcy-Weisbach yang sudah dibahas di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan teknis langsung menuju <em>Komponen rugi gesek kuadratik $k Q^2$</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur $z_2 - z_1$ dari sumbu pompa alih-alih antar-permukaan cairan tangki hisap dan tujuan.</p>

  </details>

  <details>
  <summary><h3>B. Komponen rugi gesek kuadratik $k Q^2$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyatakan rugi gesek pipa dan aksesoris dalam bentuk parabola sederhana untuk pemetaan kurva.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan rugi gesek pipa dan aksesoris dalam bentuk parabola sederhana untuk pemetaan kurva.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $H_{\text{sistem}}(Q) = H_{\text{statis}} + k Q^2$ dengan $k = \frac{h_{f,\text{des}}}{Q_{\text{des}}^2}$ (untuk aliran turbulen penuh).</li><li>Langkah analisis utama: ambil satu titik rugi gesek terhitung pada debit desain $Q_{\text{des}}$.</li><li>Titik kendali dan verifikasi: evaluasi $H_{\text{sistem}}$ di beberapa titik $Q$ dari 0 hingga $1{,}3\,Q_{\text{des}}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$H_{\text{sistem}}(Q) = H_{\text{statis}} + k Q^2$ dengan $k = \frac{h_{f,\text{des}}}{Q_{\text{des}}^2}$ (untuk aliran turbulen penuh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil satu titik rugi gesek terhitung pada debit desain $Q_{\text{des}}$; 2. Hitung konstanta hambatan sistem $k$; 3. Evaluasi $H_{\text{sistem}}$ di beberapa titik $Q$ dari 0 hingga $1{,}3\,Q_{\text{des}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rugi gesek pipa pada $Q_{\text{des}}=100\ \text{m}^3/\text{jam}$ adalah $12$ m dan $H_{\text{statis}}=20$ m, hitung head sistem pada $Q=50$ dan $Q=120\ \text{m}^3/\text{jam}$. <em>Kunci singkat:</em> $H(50)=23{,}0$ m; $H(120)=37{,}28$ m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fluida transisi/laminar yang eksponen ruginya bukan kuadratik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Head statis total dan komponen tekanan tangki</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh head kecepatan dan perubahan diameter pipa</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rugi gesek sistem naik linier terhadap debit sehingga kebutuhan head di debit puncak terhitung terlalu rendah.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh head kecepatan dan perubahan diameter pipa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memverifikasi kapan suku $\Delta v^2/(2g)$ dapat diabaikan atau wajib dihitung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kapan suku $\Delta v^2/(2g)$ dapat diabaikan atau wajib dihitung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Head kecepatan $h_v = \frac{v^2}{2g}$; pada kecepatan pipa air umum $1{,}5$–$2{,}5$ m/s nilainya hanya $0{,}11$–$0{,}32$ m.</li><li>Langkah analisis utama: hitung kecepatan di permukaan tangki masuk dan ujung pipa buang.</li><li>Titik kendali dan verifikasi: abaikan hanya jika nilainya $<1$–$2\%$ dari head total sistem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Head kecepatan $h_v = \frac{v^2}{2g}$; pada kecepatan pipa air umum $1{,}5$–$2{,}5$ m/s nilainya hanya $0{,}11$–$0{,}32$ m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kecepatan di permukaan tangki masuk dan ujung pipa buang; 2. Evaluasi selisih $(v_2^2 - v_1^2)/(2g)$; 3. Abaikan hanya jika nilainya $<1$–$2\%$ dari head total sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Air keluar bebas melalui nosel semprot pada kecepatan $v_2=10$ m/s dari tangki diam ($v_1=0$). Hitung head kecepatan yang wajib ditambahkan ke kurva sistem. <em>Kunci singkat:</em> $h_v = 100 / 19{,}62 \approx 5{,}10$ m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan koefisien debit nosel pemadam khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Komponen rugi gesek kuadratik $k Q^2$</em>, subbab ini menjadi fondasi langsung untuk <em>Kurva sistem terbuka vs sirkulasi tertutup (loop)</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku $v^2/(2g)$ pada sistem jet air, pencucian bertekanan, atau menara semprot.</p>

  </details>

  <details>
  <summary><h3>D. Kurva sistem terbuka vs sirkulasi tertutup (loop)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan bentuk parabola sistem tertutup yang memiliki $H_{\text{statis}} = 0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bentuk parabola sistem tertutup yang memiliki $H_{\text{statis}} = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pada sirkulasi tertutup (mis. chiller gedung), kolom air naik dan turun saling menyeimbangkan sehingga $H_{\text{statis}} = 0$ dan kurva sistem murni $H = k Q^2$.</li><li>Langkah analisis utama: konfirmasi apakah sirkuit memiliki permukaan air terbuka (cooling tower) atau loop tertutup.</li><li>Titik kendali dan verifikasi: catat bahwa potensi hemat energi VFD sangat besar pada loop tertutup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sirkulasi tertutup (mis. chiller gedung), kolom air naik dan turun saling menyeimbangkan sehingga $H_{\text{statis}} = 0$ dan kurva sistem murni $H = k Q^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konfirmasi apakah sirkuit memiliki permukaan air terbuka (cooling tower) atau loop tertutup; 2. Tetapkan $H_{\text{statis}}=0$ untuk loop tertutup penuh; 3. Catat bahwa potensi hemat energi VFD sangat besar pada loop tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada loop tertutup ($H_{\text{statis}}=0$), debit diturunkan menjadi $60\%$ dengan VFD. Hitung rasio head dan daya hidrolik baru terhadap kondisi penuh. <em>Kunci singkat:</em> Head $0{,}6^2=36\%$; daya $0{,}6^3=21{,}6\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pemompaan pompa panas yang menjadi cakupan Buku 56.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh head kecepatan dan perubahan diameter pipa</em>, subbab ini menjadi fondasi langsung untuk <em>Pergeseran kurva sistem akibat kerak pipa dan level tangki</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan tinggi lantai gedung sebagai $H_{\text{statis}}$ pada pipa chiller loop tertutup sehingga ukuran pompa membengkak ekstrem.</p>

  </details>

  <details>
  <summary><h3>E. Pergeseran kurva sistem akibat kerak pipa dan level tangki</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan pita operasi ekstrem (minimum vs maksimum) akibat variasi level dan kekasaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pita operasi ekstrem (minimum vs maksimum) akibat variasi level dan kekasaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Sistem nyata membentuk amplop dua kurva: batas bawah (tangki penuh, pipa baru) dan batas atas (tangki kosong, pipa berkerak).</li><li>Langkah analisis utama: gambar kurva sistem kondisi paling ringan (run-out check) dan paling berat (head check).</li><li>Titik kendali dan verifikasi: cek risiko motor overload pada kurva batas bawah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem nyata membentuk amplop dua kurva: batas bawah (tangki penuh, pipa baru) dan batas atas (tangki kosong, pipa berkerak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar kurva sistem kondisi paling ringan (run-out check) dan paling berat (head check); 2. Pastikan kedua perpotongan dengan kurva pompa tetap di dalam AOR/POR; 3. Cek risiko motor overload pada kurva batas bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tangki hisap bervariasi tinggi levelnya dari $+4$ m hingga $-1$ m. Jika head sistem rata-rata $30$ m, hitung pergeseran head statis total antara kondisi ekstrem. <em>Kunci singkat:</em> Selisih $5$ m (titik operasi akan bergeser jauh ke kanan saat tangki penuh).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinetika kimia pembentukan kerak kalsium karbonat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kurva sistem terbuka vs sirkulasi tertutup (loop)</em>, subbab ini menjadi fondasi langsung untuk <em>Perpotongan kurva pompa dan kurva sistem (operating point)</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain pompa hanya untuk satu kurva sistem statis tanpa mengecek risiko kavitasi/overload saat tangki penuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Titik operasi dan Best Efficiency Point (BEP)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Titik operasi dan Best Efficiency Point (BEP) melalui rangkaian materi: Perpotongan kurva pompa dan kurva sistem (operating point), Evaluasi jarak titik operasi terhadap BEP, Konsekuensi operasi di kiri vs kanan BEP, Pengaruh faktor keamanan berlebih (oversizing trap), Penentuan ulang titik kerja setelah perubahan sistem.</p>

  <details>
  <summary><h3>A. Perpotongan kurva pompa dan kurva sistem (operating point)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan laju alir dan head kesetimbangan nyata yang terjadi setelah pompa dipasang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan laju alir dan head kesetimbangan nyata yang terjadi setelah pompa dipasang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Titik operasi $(Q_{\text{op}}, H_{\text{op}})$ memenuhi $H_{\text{pompa}}(Q_{\text{op}}) = H_{\text{sistem}}(Q_{\text{op}})$.</li><li>Langkah analisis utama: plot kurva $H$–$Q$ pompa pabrikan dan kurva sistem pada sumbu skala sama.</li><li>Titik kendali dan verifikasi: verifikasi efisiensi, daya poros, dan $NPSH_r$ tepat di titik potong tersebut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik operasi $(Q_{\text{op}}, H_{\text{op}})$ memenuhi $H_{\text{pompa}}(Q_{\text{op}}) = H_{\text{sistem}}(Q_{\text{op}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot kurva $H$–$Q$ pompa pabrikan dan kurva sistem pada sumbu skala sama; 2. Cari koordinat titik potong keduanya; 3. Verifikasi efisiensi, daya poros, dan $NPSH_r$ tepat di titik potong tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kurva pompa mendekati $H_p = 50 - 0{,}002\,Q^2$ dan sistem $H_s = 20 + 0{,}001\,Q^2$ ($Q$ dalam $\text{m}^3/\text{jam}$). Hitung titik operasi kesetimbangan. <em>Kunci singkat:</em> $0{,}003\,Q^2=30 \Rightarrow Q_{\text{op}}=100\ \text{m}^3/\text{jam}$; $H_{\text{op}}=30$ m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas iterasi numerik jaringan pipa bercabang banyak (Hardy Cross).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pergeseran kurva sistem akibat kerak pipa dan level tangki</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi jarak titik operasi terhadap BEP</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pompa selalu beroperasi persis di angka brosur tanpa memplot kurva sistem aktual.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi jarak titik operasi terhadap BEP</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung rasio $Q_{\text{op}} / Q_{\text{BEP}}$ untuk menilai efisiensi energi dan umur mekanik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio $Q_{\text{op}} / Q_{\text{BEP}}$ untuk menilai efisiensi energi dan umur mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Rasio operasi ideal mendekati $90\%$–$105\%$ dari $Q_{\text{BEP}}$; margin lebar POR menurut ANSI/HI 9.6.3-2017 adalah $70\%$–$120\%$ $Q_{\text{BEP}}$.</li><li>Langkah analisis utama: tandai $Q_{\text{BEP}}$ pada kurva pompa.</li><li>Titik kendali dan verifikasi: rencanakan trim impeller atau VFD jika titik kerja permanen berada di luar POR.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio operasi ideal mendekati $90\%$–$105\%$ dari $Q_{\text{BEP}}$; margin lebar POR menurut ANSI/HI 9.6.3-2017 adalah $70\%$–$120\%$ $Q_{\text{BEP}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai $Q_{\text{BEP}}$ pada kurva pompa; 2. Bandingkan titik potong ekstrem sistem terhadap batas $0{,}7$ dan $1{,}2\,Q_{\text{BEP}}$; 3. Rencanakan trim impeller atau VFD jika titik kerja permanen berada di luar POR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa ber-$Q_{\text{BEP}}=150\ \text{m}^3/\text{jam}$ ternyata beroperasi stabil pada $Q_{\text{op}}=80\ \text{m}^3/\text{jam}$. Hitung persentase terhadap BEP dan status POR-nya. <em>Kunci singkat:</em> $53{,}3\%$ BEP (di luar POR $70\%$–$120\%$; risiko gaya radial dan panas tinggi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain hidraulik ulang bilah impeller di pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perpotongan kurva pompa dan kurva sistem (operating point)</em>, subbab ini menjadi fondasi langsung untuk <em>Konsekuensi operasi di kiri vs kanan BEP</em>. <em>Sumber:</em> ANSI/HI 9.6.3-2017 (<em>Rotodynamic (Centrifugal and Vertical) Pumps — Guideline for Allowable Operating Region</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima pompa berukuran dua kali lipat kebutuhan sebagai 'cadangan masa depan' tanpa rencana VFD.</p>

  </details>

  <details>
  <summary><h3>C. Konsekuensi operasi di kiri vs kanan BEP</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan gejala fisik akibat laju alir terlalu rendah dibanding run-out berlebih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan gejala fisik akibat laju alir terlalu rendah dibanding run-out berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Di kiri BEP: resirkulasi internal, kenaikan suhu, gaya radial tinggi; di kanan BEP (run-out): $NPSH_r$ melonjak, kavitasi, dan motor overload.</li><li>Langkah analisis utama: cek grafik $NPSH_r$ dan daya poros di ujung kanan kurva.</li><li>Titik kendali dan verifikasi: gunakan keduanya sebagai batas pengamanan operasi sistem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di kiri BEP: resirkulasi internal, kenaikan suhu, gaya radial tinggi; di kanan BEP (run-out): $NPSH_r$ melonjak, kavitasi, dan motor overload.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek grafik $NPSH_r$ dan daya poros di ujung kanan kurva; 2. Cek batas MCSF di ujung kiri kurva; 3. Gunakan keduanya sebagai batas pengamanan operasi sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat pipa pecah di hilir, head sistem turun drastis sehingga pompa bergeser dari BEP ($100\ \text{m}^3/\text{jam}$) ke run-out ($150\ \text{m}^3/\text{jam}$). Sebutkan dua risiko langsungnya. <em>Kunci singkat:</em> Kavitasi hebat akibat $NPSH_r$ melompat naik dan motor trip overload.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi penutup katup otomatis anti-banjir.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi jarak titik operasi terhadap BEP</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh faktor keamanan berlebih (oversizing trap)</em>. <em>Sumber:</em> ANSI/HI 9.6.3-2017 (<em>Rotodynamic (Centrifugal and Vertical) Pumps — Guideline for Allowable Operating Region</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pompa tanpa motor non-overloading bekerja saat tangki hilir kosong tanpa tekanan balik.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh faktor keamanan berlebih (oversizing trap)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung pemborosan daya dan biaya akibat penambahan margin head/debit berlapis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pemborosan daya dan biaya akibat penambahan margin head/debit berlapis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Penumpukan margin $15\%$ oleh tiap disiplin (proses, pipa, pompa) membuat ukuran motor jauh melampaui kebutuhan nyata.</li><li>Langkah analisis utama: catat seluruh margin yang sudah dimasukkan pada debit dan head.</li><li>Titik kendali dan verifikasi: jika butuh margin untuk proyeksi 5 tahun, gunakan motor/pompa siap retrofit impeller trim atau VFD.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penumpukan margin $15\%$ oleh tiap disiplin (proses, pipa, pompa) membuat ukuran motor jauh melampaui kebutuhan nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh margin yang sudah dimasukkan pada debit dan head; 2. Hilangkan margin ganda antar-tim; 3. Jika butuh margin untuk proyeksi 5 tahun, gunakan motor/pompa siap retrofit impeller trim atau VFD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $Q$ ditambah margin $20\%$ dan $H$ ditambah $20\%$, hitung kenaikan daya hidrolik dibanding kebutuhan dasar ($Q \cdot H$). <em>Kunci singkat:</em> $1{,}2 \times 1{,}2 = 1{,}44$ (naik $44\%$, memicu throttling permanen).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur tinjauan desain kontrak EPC penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konsekuensi operasi di kiri vs kanan BEP</em>, subbab ini menjadi fondasi langsung untuk <em>Penentuan ulang titik kerja setelah perubahan sistem</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan margin ganda di setiap tahap perhitungan sehingga titik operasi aktual selalu berada di luar POR.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan ulang titik kerja setelah perubahan sistem</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memprediksi pergeseran debit bila sebagian cabang pipa ditutup atau ditambah paralel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi pergeseran debit bila sebagian cabang pipa ditutup atau ditambah paralel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Menutup sebagian katup atau menambah filter kotor memperbesar konstanta $k$ sehingga kurva sistem menjadi lebih curam.</li><li>Langkah analisis utama: hitung konstanta $k_{\text{baru}}$ dari rugi tambahan filter/katup.</li><li>Titik kendali dan verifikasi: verifikasi apakah pompa masih di atas batas MCSF.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menutup sebagian katup atau menambah filter kotor memperbesar konstanta $k$ sehingga kurva sistem menjadi lebih curam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung konstanta $k_{\text{baru}}$ dari rugi tambahan filter/katup; 2. Selesaikan perpotongan baru dengan kurva pompa; 3. Verifikasi apakah pompa masih di atas batas MCSF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Filter baru memiliki rugi $2$ m pada $100\ \text{m}^3/\text{jam}$, namun saat kotor naik menjadi $10$ m. Berapa tambahan rugi yang menaikkan kurva sistem? <em>Kunci singkat:</em> Tambahan $8$ m head pada debit yang sama sehingga debit operasi menyusut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pembersihan filter otomatis backwash.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh faktor keamanan berlebih (oversizing trap)</em>, subbab ini menjadi fondasi langsung untuk <em>Mekanisme throttling katup dan rugi tekanan $\Delta H$</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap debit tetap sama meski filter hampir tersumbat penuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pengendalian debit: throttling versus VFD</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengendalian debit: throttling versus VFD melalui rangkaian materi: Mekanisme throttling katup dan rugi tekanan $\Delta H$, Pengendalian kecepatan VFD pada sistem head statis nol vs tinggi, Pengaruh VFD terhadap efisiensi pompa dan titik BEP, Kontrol bypass/resirkulasi versus throttling, Pemangkasan impeller (trim) sebagai alternatif permanen VFD.</p>

  <details>
  <summary><h3>A. Mekanisme throttling katup dan rugi tekanan $\Delta H$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung daya listrik yang terbuang sebagai panas di seberang katup pencekik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya listrik yang terbuang sebagai panas di seberang katup pencekik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Daya terbuang katup $P_{\text{throttle}} = \frac{\rho g Q \Delta H_{\text{katup}}}{\eta_p \eta_m}$ dengan $\Delta H_{\text{katup}} = H_{\text{pompa}}(Q) - H_{\text{sistem}}(Q)$.</li><li>Langkah analisis utama: tentukan head pompa pada debit target yang dikurangi.</li><li>Titik kendali dan verifikasi: hitung daya buang $\Delta H_{\text{katup}}$ dan biaya listrik tahunannya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya terbuang katup $P_{\text{throttle}} = \frac{\rho g Q \Delta H_{\text{katup}}}{\eta_p \eta_m}$ dengan $\Delta H_{\text{katup}} = H_{\text{pompa}}(Q) - H_{\text{sistem}}(Q)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan head pompa pada debit target yang dikurangi; 2. Kurangi dengan head sistem alami tanpa pencekikan; 3. Hitung daya buang $\Delta H_{\text{katup}}$ dan biaya listrik tahunannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa menghasilkan $H_p=45$ m pada $Q=0{,}02\ \text{m}^3/\text{s}$ sementara sistem hanya butuh $H_s=28$ m ($\eta_p=0{,}72$). Hitung daya poros yang terbuang sia-sia di katup. <em>Kunci singkat:</em> $\Delta H=17$ m; $P_{\text{buang}}=(1.000\times 9{,}81\times 0{,}02\times 17)/0{,}72 \approx 4{,}63$ kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan geometri plug katup kontrol anti-kavitasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penentuan ulang titik kerja setelah perubahan sistem</em>, subbab ini menjadi fondasi langsung untuk <em>Pengendalian kecepatan VFD pada sistem head statis nol vs tinggi</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap mencekik katup selalu menghemat daya secara sebanding dengan penurunan debit.</p>

  </details>

  <details>
  <summary><h3>B. Pengendalian kecepatan VFD pada sistem head statis nol vs tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan efektivitas penghematan energi VFD pada dua jenis kurva sistem berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efektivitas penghematan energi VFD pada dua jenis kurva sistem berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pada $H_{\text{statis}}=0$, daya turun mendekati $(Q_2/Q_1)^3$; pada $H_{\text{statis}}$ tinggi, kecepatan tak dapat diturunkan jauh karena pompa harus tetap melampaui $H_{\text{statis}}$.</li><li>Langkah analisis utama: plot kurva pompa pada beberapa kecepatan ($n=90\%, 80\%, 70\%$).</li><li>Titik kendali dan verifikasi: hitung daya baru dan tambahkan rugi VFD sekitar $2$–$4\%$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $H_{\text{statis}}=0$, daya turun mendekati $(Q_2/Q_1)^3$; pada $H_{\text{statis}}$ tinggi, kecepatan tak dapat diturunkan jauh karena pompa harus tetap melampaui $H_{\text{statis}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot kurva pompa pada beberapa kecepatan ($n=90\%, 80\%, 70\%$); 2. Cari perpotongan dengan kurva sistem aktual (termasuk $H_{\text{statis}}$); 3. Hitung daya baru dan tambahkan rugi VFD sekitar $2$–$4\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem memiliki $H_{\text{statis}}=25$ m dan $H_{\text{gesek}}=5$ m ($H_{\text{tot}}=30$ m). Jika kecepatan pompa diturunkan ke $80\%$ ($H$ shutoff turun ke $64\%$), jelaskan batas bawah kecepatan VFD. <em>Kunci singkat:</em> Kecepatan minimum terbatas dekat $\sqrt{25/30}\approx 91\%$ sebelum aliran berhenti (potensi hemat jauh lebih kecil dibanding loop tertutup).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman parameter VFD atau wiring panel (cakupan bidang Kelistrikan).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mekanisme throttling katup dan rugi tekanan $\Delta H$</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh VFD terhadap efisiensi pompa dan titik BEP</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang VFD pada sistem static head dominan dengan ekspektasi penghematan pangkat tiga ($n^3$).</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh VFD terhadap efisiensi pompa dan titik BEP</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melacak pergeseran garis kurva isoefficiency saat kecepatan putar diubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak pergeseran garis kurva isoefficiency saat kecepatan putar diubah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Titik BEP bergerak mengikuti parabola kemiripan $H = k_{\text{BEP}} Q^2$ saat kecepatan diturunkan.</li><li>Langkah analisis utama: perhatikan apakah kurva sistem berimpit dengan parabola BEP (loop tertutup ideal).</li><li>Titik kendali dan verifikasi: evaluasi rasio efisiensi total ($\eta_p \cdot \eta_m \cdot \eta_{\text{VFD}}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik BEP bergerak mengikuti parabola kemiripan $H = k_{\text{BEP}} Q^2$ saat kecepatan diturunkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perhatikan apakah kurva sistem berimpit dengan parabola BEP (loop tertutup ideal); 2. Pada sistem ber-$H_{\text{statis}}$ tinggi, penurunan kecepatan bisa memotong garis efisiensi lebih rendah; 3. Evaluasi rasio efisiensi total ($\eta_p \cdot \eta_m \cdot \eta_{\text{VFD}}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem sirkulasi tertutup memiliki titik kerja $Q_1$ tepat di BEP ($\eta_p=80\%$). Jika VFD menurunkan kecepatan ke $75\%$, perkirakan efisiensi hidraulik pompa tetap berada di kisaran berapa? <em>Kunci singkat:</em> Tetap mendekati $\sim 78$–$80\%$ karena titik kerja meluncur di sepanjang parabola kemiripan BEP.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rugi harmonisa VFD di trafo gardu pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengendalian kecepatan VFD pada sistem head statis nol vs tinggi</em>, subbab ini menjadi fondasi langsung untuk <em>Kontrol bypass/resirkulasi versus throttling</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tambahan rugi efisiensi drive VFD ($2$–$4\%$) ketika membandingkan penghematan tipis pada beban mendekati $100\%$.</p>

  </details>

  <details>
  <summary><h3>D. Kontrol bypass/resirkulasi versus throttling</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjelaskan mengapa bypass membuang daya lebih besar dibanding throttling pada pompa sentrifugal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa bypass membuang daya lebih besar dibanding throttling pada pompa sentrifugal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pada bypass, pompa tetap memompa debit penuh (bahkan naik) ke tekanan sistem sehingga konsumsi daya tetap maksimum.</li><li>Langkah analisis utama: gunakan bypass hanya untuk proteksi aliran minimum (MCSF) pompa, bukan pengatur proses utama.</li><li>Titik kendali dan verifikasi: pertimbangkan mengganti dengan VFD atau trim impeller.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bypass, pompa tetap memompa debit penuh (bahkan naik) ke tekanan sistem sehingga konsumsi daya tetap maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan bypass hanya untuk proteksi aliran minimum (MCSF) pompa, bukan pengatur proses utama; 2. Hitung daya buang aliran bypass $Q_{\text{bp}} H$; 3. Pertimbangkan mengganti dengan VFD atau trim impeller.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa $Q=100\ \text{m}^3/\text{jam}$, $H=40$ m membuang $30\ \text{m}^3/\text{jam}$ lewat bypass kembali ke tangki hisap ($\eta=0{,}75$). Hitung daya poros yang terbuang percuma. <em>Kunci singkat:</em> $P_{\text{bp}} = (1.000\times 9{,}81\times (30/3.600)\times 40)/0{,}75 \approx 4{,}36$ kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan katup pengatur aliran minimum ARC mekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh VFD terhadap efisiensi pompa dan titik BEP</em>, subbab ini menjadi fondasi langsung untuk <em>Pemangkasan impeller (trim) sebagai alternatif permanen VFD</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan katup bypass manual yang dibiarkan terbuka penuh sepanjang tahun.</p>

  </details>

  <details>
  <summary><h3>E. Pemangkasan impeller (trim) sebagai alternatif permanen VFD</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih kapan pembubutan impeller lebih ekonomis dibanding pemasangan VFD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kapan pembubutan impeller lebih ekonomis dibanding pemasangan VFD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Bila beban proses selalu tetap dan tidak pernah berubah-ubah, trim impeller memangkas head dan daya secara permanen tanpa biaya dan rugi VFD.</li><li>Langkah analisis utama: verifikasi apakah profil debit benar-benar konstan 100% waktu.</li><li>Titik kendali dan verifikasi: bandingkan biaya bubut + balancing vs investasi VFD.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila beban proses selalu tetap dan tidak pernah berubah-ubah, trim impeller memangkas head dan daya secara permanen tanpa biaya dan rugi VFD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi apakah profil debit benar-benar konstan 100% waktu; 2. Hitung diameter trim menggunakan $D_2 = D_1 \sqrt{H_2/H_1}$ (verifikasi batas pabrikan); 3. Bandingkan biaya bubut + balancing vs investasi VFD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa selalu dicekik dari head 40 m ke 32 m pada debit tetap. Impeller awal $D_1=250$ mm. Hitung perkiraan diameter trim target. <em>Kunci singkat:</em> $D_2 \approx 250 \times \sqrt{32/40} \approx 223{,}6$ mm (turun sekitar $10{,}6\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian keseimbangan ulang impeller di bengkel (diulas pada Buku 77).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kontrol bypass/resirkulasi versus throttling</em>, subbab ini menjadi fondasi langsung untuk <em>Penggabungan kurva dua pompa identik secara paralel</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang VFD mahal hanya untuk mengunci satu frekuensi tetap 42 Hz sepanjang tahun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Operasi pompa paralel dan seri</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Operasi pompa paralel dan seri melalui rangkaian materi: Penggabungan kurva dua pompa identik secara paralel, Risiko pompa paralel tidak identik dan backflow, Penggabungan kurva pompa secara seri untuk head tinggi, Evaluasi efisiensi dan titik operasi saat satu pompa mati, Staging VFD ganda (duty-assist) untuk variasi beban lebar.</p>

  <details>
  <summary><h3>A. Penggabungan kurva dua pompa identik secara paralel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun kurva gabungan paralel dengan menjumlahkan debit pada setiap nilai head sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kurva gabungan paralel dengan menjumlahkan debit pada setiap nilai head sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Paralel identik: $Q_{\text{tot}}(H) = Q_1(H) + Q_2(H)$ pada head $H$ yang konstan.</li><li>Langkah analisis utama: pilih beberapa nilai head $H$ dari shutoff hingga minimum.</li><li>Titik kendali dan verifikasi: plot kurva gabungan di atas kurva sistem untuk menemukan debit aktual.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paralel identik: $Q_{\text{tot}}(H) = Q_1(H) + Q_2(H)$ pada head $H$ yang konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih beberapa nilai head $H$ dari shutoff hingga minimum; 2. Kalikan debit $Q$ dengan 2 pada setiap $H$; 3. Plot kurva gabungan di atas kurva sistem untuk menemukan debit aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa identik (masing-masing menghasilkan $60\ \text{m}^3/\text{jam}$ saat tunggal) dijalankan paralel. Mengapa debit gabungan di sistem berhambatan tinggi biasanya hanya naik menjadi $85$–$100\ \text{m}^3/\text{jam}$, bukan $120$? <em>Kunci singkat:</em> Karena rugi gesek pipa $kQ^2$ naik kuadratik saat debit bertambah sehingga head sistem ikut naik menggeser titik kerja ke kiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kontrol sequencing PLC multi-pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemangkasan impeller (trim) sebagai alternatif permanen VFD</em>, subbab ini menjadi fondasi langsung untuk <em>Risiko pompa paralel tidak identik dan backflow</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjanjikan kapasitas aliran ganda ($2\times$) hanya dengan menambah satu pompa paralel pada pipa eksisting sempit.</p>

  </details>

  <details>
  <summary><h3>B. Risiko pompa paralel tidak identik dan backflow</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah pompa berhead lebih rendah bekerja di bawah MCSF atau mengalami aliran balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah pompa berhead lebih rendah bekerja di bawah MCSF atau mengalami aliran balik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Jika dua pompa berbeda shutoff head digabung paralel, pompa berhead rendah tidak dapat menyumbang aliran hingga tekanan header turun di bawah shutoff-nya.</li><li>Langkah analisis utama: bandingkan shutoff head dan kemiringan kurva kedua pompa.</li><li>Titik kendali dan verifikasi: hindari menjalankan pompa yang sangat berbeda secara bersamaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua pompa berbeda shutoff head digabung paralel, pompa berhead rendah tidak dapat menyumbang aliran hingga tekanan header turun di bawah shutoff-nya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan shutoff head dan kemiringan kurva kedua pompa; 2. Wajib pasang check valve pada setiap keluaran pompa paralel; 3. Hindari menjalankan pompa yang sangat berbeda secara bersamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa A memiliki shutoff head $50$ m dan Pompa B $42$ m. Jika header sistem bekerja pada $45$ m, berapa debit yang disumbangkan Pompa B? <em>Kunci singkat:</em> Nol ($0\ \text{m}^3/\text{jam}$); Pompa B hanya mengaduk air panas (dead-heading) di balik check valve tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan manifold hisap paralel skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penggabungan kurva dua pompa identik secara paralel</em>, subbab ini menjadi fondasi langsung untuk <em>Penggabungan kurva pompa secara seri untuk head tinggi</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan dua pompa berbeda merek/impeller secara paralel tanpa memeriksa kurva shutoff masing-masing.</p>

  </details>

  <details>
  <summary><h3>C. Penggabungan kurva pompa secara seri untuk head tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun kurva gabungan seri dengan menjumlahkan head pada setiap nilai debit sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kurva gabungan seri dengan menjumlahkan head pada setiap nilai debit sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Seri: $H_{\text{tot}}(Q) = H_1(Q) + H_2(Q)$ pada debit $Q$ yang sama.</li><li>Langkah analisis utama: pilih beberapa nilai debit $Q$.</li><li>Titik kendali dan verifikasi: verifikasi rating tekanan casing dan seal mekanik pompa kedua (menerima tekanan buang pompa pertama!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seri: $H_{\text{tot}}(Q) = H_1(Q) + H_2(Q)$ pada debit $Q$ yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih beberapa nilai debit $Q$; 2. Jumlahkan head kedua pompa pada tiap titik debit; 3. Verifikasi rating tekanan casing dan seal mekanik pompa kedua (menerima tekanan buang pompa pertama!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa identik ($H=35$ m pada $Q=80\ \text{m}^3/\text{jam}$, casing max 5 bar) dipasang seri. Hitung tekanan buang pompa kedua jika air masuk 0 bar. <em>Kunci singkat:</em> Head total $70$ m ($\approx 6{,}87$ bar), melampaui batas casing 5 bar pompa kedua!</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pompa bertingkat (multistage) satu poros yang sudah dibahas di Buku 77.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Risiko pompa paralel tidak identik dan backflow</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi efisiensi dan titik operasi saat satu pompa mati</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa casing dan seal mekanik pompa kedua harus menahan akumulasi tekanan buang pompa pertama.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi efisiensi dan titik operasi saat satu pompa mati</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memeriksa potensi run-out dan kavitasi pada satu pompa tunggal yang tetap menyala.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa potensi run-out dan kavitasi pada satu pompa tunggal yang tetap menyala.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Ketika satu dari dua pompa paralel berhenti, titik operasi pompa yang tersisa bergeser ke kanan melewati BEP menuju debit lebih tinggi.</li><li>Langkah analisis utama: plot titik potong kurva pompa tunggal dengan kurva sistem.</li><li>Titik kendali dan verifikasi: gunakan VFD atau ukuran motor memadai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika satu dari dua pompa paralel berhenti, titik operasi pompa yang tersisa bergeser ke kanan melewati BEP menuju debit lebih tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot titik potong kurva pompa tunggal dengan kurva sistem; 2. Cek apakah $NPSH_a$ cukup dan motor tidak overload pada titik debit tunggal tersebut; 3. Gunakan VFD atau ukuran motor memadai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa paralel masing-masing memasok $70\ \text{m}^3/\text{jam}$ pada sistem. Saat satu pompa dimatikan, pompa tersisa bergeser ke $95\ \text{m}^3/\text{jam}$ (BEP $75\ \text{m}^3/\text{jam}$). Hitung posisi terhadap BEP. <em>Kunci singkat:</em> $126{,}7\%$ BEP (sedikit melewati batas atas POR $120\%$; cek NPSHr dan arus motor).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem perlindungan auto-restart generator darurat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penggabungan kurva pompa secara seri untuk head tinggi</em>, subbab ini menjadi fondasi langsung untuk <em>Staging VFD ganda (duty-assist) untuk variasi beban lebar</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih daya motor hanya berdasarkan kondisi operasi paralel dua pompa tanpa mengecek skenario pompa tunggal.</p>

  </details>

  <details>
  <summary><h3>E. Staging VFD ganda (duty-assist) untuk variasi beban lebar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memaksimalkan efisiensi tahunan dengan mengatur titik tambah/lepas pompa kedua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memaksimalkan efisiensi tahunan dengan mengatur titik tambah/lepas pompa kedua.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Efisiensi sistem multi-pompa optimal tercapai bila pompa tambahan baru dinyalakan saat efisiensi satu pompa mulai turun di bawah titik silang efisiensi gabungan.</li><li>Langkah analisis utama: gunakan kontrol kecepatan yang menyamakan kecepatan kedua pompa paralel identik.</li><li>Titik kendali dan verifikasi: hindari menjalankan satu pompa kecepatan penuh dan satu pompa pelan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi sistem multi-pompa optimal tercapai bila pompa tambahan baru dinyalakan saat efisiensi satu pompa mulai turun di bawah titik silang efisiensi gabungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kontrol kecepatan yang menyamakan kecepatan kedua pompa paralel identik; 2. Tentukan frekuensi staging (mis. 48 Hz naik, 36 Hz turun dengan histeresis); 3. Hindari menjalankan satu pompa kecepatan penuh dan satu pompa pelan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa paralel identik dengan VFD memenuhi target aliran $100\ \text{m}^3/\text{jam}$. Manakah yang lebih hemat: 1 pompa 100% + 1 pompa 40%, atau keduanya disetel sama di 70%? <em>Kunci singkat:</em> Keduanya sama di sekitar 70% (mencegah dead-heading dan membagi daya pada efisiensi puncak).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma logika PID cascade di dalam PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi efisiensi dan titik operasi saat satu pompa mati</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi profil NPSHa di seluruh rentang operasi sistem</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan dua pompa paralel berkecepatan sangat berbeda sehingga pompa lambat hanya berputar tanpa menyumbang debit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kavitasi dalam sistem pemompaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kavitasi dalam sistem pemompaan melalui rangkaian materi: Evaluasi profil NPSHa di seluruh rentang operasi sistem, Pengaruh saringan hisap kotor dan katup hisap tercekik, Kavitasi resirkulasi internal pada aliran sangat rendah, Solusi sistem: tangki tekan, booster pump, dan kecepatan, Instrumentasi deteksi kavitasi dini pada sistem kritis.</p>

  <details>
  <summary><h3>A. Evaluasi profil NPSHa di seluruh rentang operasi sistem</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan margin kavitasi aman bukan hanya di titik desain, tetapi hingga debit puncak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan margin kavitasi aman bukan hanya di titik desain, tetapi hingga debit puncak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Saat debit meningkat ke kanan, rugi gesek pipa hisap $h_{f,s} \propto Q^2$ naik sehingga $NPSH_a$ turun sementara $NPSH_r$ naik tajam.</li><li>Langkah analisis utama: plot kurva $NPSH_a(Q)$ dan $NPSH_r(Q)$ pada satu grafik.</li><li>Titik kendali dan verifikasi: jaga seluruh pita operasi di sebelah kiri titik kritis dengan margin $\ge 1{,}0$–$1{,}5$ m.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat debit meningkat ke kanan, rugi gesek pipa hisap $h_{f,s} \propto Q^2$ naik sehingga $NPSH_a$ turun sementara $NPSH_r$ naik tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot kurva $NPSH_a(Q)$ dan $NPSH_r(Q)$ pada satu grafik; 2. Tandai titik perpotongan kritis di sisi kanan; 3. Jaga seluruh pita operasi di sebelah kiri titik kritis dengan margin $\ge 1{,}0$–$1{,}5$ m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $Q=100\ \text{m}^3/\text{jam}$, $NPSH_a=6{,}0$ m dan $NPSH_r=3{,}0$ m; pada $Q=150\ \text{m}^3/\text{jam}$, rugi hisap naik dari $1{,}2$ m ke $2{,}7$ m sementara $NPSH_r=5{,}5$ m. Hitung margin kavitasi baru di 150. <em>Kunci singkat:</em> $NPSH_a=4{,}5$ m $< NPSH_r=5{,}5$ m (pasti kavitasi!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang mekanisme mikro-erosi gelembung yang sudah dibahas di Buku 77.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Staging VFD ganda (duty-assist) untuk variasi beban lebar</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh saringan hisap kotor dan katup hisap tercekik</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa kecukupan $NPSH_a$ hanya pada satu titik aliran desain tanpa memplot kurva terhadap debit puncak.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh saringan hisap kotor dan katup hisap tercekik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguantifikasi penurunan $NPSH_a$ mendadak akibat penyumbatan di jalur masuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguantifikasi penurunan $NPSH_a$ mendadak akibat penyumbatan di jalur masuk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Penambahan hambatan $h_{\text{strainer}}$ langsung memotong $NPSH_a$ secara satu-banding-satu.</li><li>Langkah analisis utama: pasang pengukur tekanan diferensial ($\Delta P$) melintasi strainer hisap.</li><li>Titik kendali dan verifikasi: kunci terbuka penuh katup isolasi hisap selama operasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan hambatan $h_{\text{strainer}}$ langsung memotong $NPSH_a$ secara satu-banding-satu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang pengukur tekanan diferensial ($\Delta P$) melintasi strainer hisap; 2. Jadwalkan pembersihan saat $\Delta P$ melewati $0{,}2$–$0{,}3$ bar; 3. Kunci terbuka penuh katup isolasi hisap selama operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Strainer hisap yang kotor menambah jatuh tekanan $0{,}4$ bar ($4{,}08$ m kolom air). Jika margin awal $NPSH_a - NPSH_3$ hanya $2{,}5$ m, evaluasi kondisi pompa. <em>Kunci singkat:</em> Margin berubah menjadi $-1{,}58$ m (kavitasi berat terjadi seketika).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan saringan otomatis self-cleaning besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi profil NPSHa di seluruh rentang operasi sistem</em>, subbab ini menjadi fondasi langsung untuk <em>Kavitasi resirkulasi internal pada aliran sangat rendah</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencekik katup hisap pompa untuk mengatur debit sistem.</p>

  </details>

  <details>
  <summary><h3>C. Kavitasi resirkulasi internal pada aliran sangat rendah</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa suara mirip kavitasi dapat muncul jauh di kiri BEP meski $NPSH_a$ besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa suara mirip kavitasi dapat muncul jauh di kiri BEP meski $NPSH_a$ besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pada aliran jauh di bawah BEP, aliran balik (backflow) di mata impeller menciptakan pusaran bertekanan rendah yang menggelegak lokal.</li><li>Langkah analisis utama: bedakan kavitasi NPSH (kanan BEP) dari resirkulasi hisap/buang (kiri BEP).</li><li>Titik kendali dan verifikasi: perhatikan lonjakan kebisingan saat katup buang diperkecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran jauh di bawah BEP, aliran balik (backflow) di mata impeller menciptakan pusaran bertekanan rendah yang menggelegak lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan kavitasi NPSH (kanan BEP) dari resirkulasi hisap/buang (kiri BEP); 2. Jaga operasi minimum di atas MCSF pabrikan; 3. Perhatikan lonjakan kebisingan saat katup buang diperkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa memiliki $NPSH_a=10$ m dan $NPSH_3=2$ m tetapi tetap berbunyi letupan di aliran $25\%$ BEP. Penyebab apa yang lebih tepat? <em>Kunci singkat:</em> Kavitasi resirkulasi internal akibat aliran terlalu rendah di bawah MCSF (bukan kurang NPSH).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis bentuk bilah impeller anti-resirkulasi pabrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh saringan hisap kotor dan katup hisap tercekik</em>, subbab ini menjadi fondasi langsung untuk <em>Solusi sistem: tangki tekan, booster pump, dan kecepatan</em>. <em>Sumber:</em> ANSI/HI 9.6.3-2017 (<em>Rotodynamic (Centrifugal and Vertical) Pumps — Guideline for Allowable Operating Region</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah tinggi tangki hisap untuk mengatasi kavitasi resirkulasi padahal solusinya adalah menaikkan debit di atas MCSF.</p>

  </details>

  <details>
  <summary><h3>D. Solusi sistem: tangki tekan, booster pump, dan kecepatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan empat opsi perbaikan sistem untuk menghilangkan kavitasi permanen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan empat opsi perbaikan sistem untuk menghilangkan kavitasi permanen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Opsi perbaikan: perbesar pipa hisap, naikkan level tangki, pasang pompa booster tekanan rendah, atau turunkan rpm pompa.</li><li>Langkah analisis utama: hitung potensi tambahan meter $NPSH_a$ dari tiap opsi.</li><li>Titik kendali dan verifikasi: pastikan opsi terpilih tidak mendorong efisiensi keluar dari POR.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Opsi perbaikan: perbesar pipa hisap, naikkan level tangki, pasang pompa booster tekanan rendah, atau turunkan rpm pompa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung potensi tambahan meter $NPSH_a$ dari tiap opsi; 2. Bandingkan biaya modifikasi sipil/pipa terhadap biaya pompa booster; 3. Pastikan opsi terpilih tidak mendorong efisiensi keluar dari POR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti pipa hisap dari DN80 ke DN100 (rasio diameter $1{,}25$) menurunkan rugi gesek pipa kira-kira sebanding $(1/1{,}25)^5$. Hitung pengurangan rugi gesek jika nilai awal $3{,}0$ m. <em>Kunci singkat:</em> Rugi turun menjadi $3{,}0 / 3{,}05 \approx 0{,}98$ m (hemat $2{,}0$ m $NPSH_a$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi desain inducer khusus di dalam pabrik pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kavitasi resirkulasi internal pada aliran sangat rendah</em>, subbab ini menjadi fondasi langsung untuk <em>Instrumentasi deteksi kavitasi dini pada sistem kritis</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti pompa berulang kali tanpa menyentuh geometri pipa hisap yang terlalu kecil dan panjang.</p>

  </details>

  <details>
  <summary><h3>E. Instrumentasi deteksi kavitasi dini pada sistem kritis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memanfaatkan sensor tekanan hisap, akustik, dan vibrasi untuk memicu alarm sebelum rusak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan sensor tekanan hisap, akustik, dan vibrasi untuk memicu alarm sebelum rusak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kavitasi menghasilkan lonjakan kebisingan frekuensi tinggi (>1–2 kHz) dan fluktuasi tekanan isap.</li><li>Langkah analisis utama: pasang transmitter tekanan isap dan aliran untuk menghitung $NPSH_a$ real-time di SCADA.</li><li>Titik kendali dan verifikasi: integrasikan trip otomatis pada pompa kritis berharga tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kavitasi menghasilkan lonjakan kebisingan frekuensi tinggi (>1–2 kHz) dan fluktuasi tekanan isap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang transmitter tekanan isap dan aliran untuk menghitung $NPSH_a$ real-time di SCADA; 2. Setel alarm dini ketika margin $NPSH_a - NPSH_3$ turun di bawah $1{,}0$ m; 3. Integrasikan trip otomatis pada pompa kritis berharga tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila pompa kritis menunjukkan lonjakan energi getaran pita 2–10 kHz tepat saat level tangki turun ke 15%, batas interlok mana yang perlu ditambahkan di kontrol? <em>Kunci singkat:</em> Alarm rendah level tangki di 25% dan interlok stop otomatis pada 18% atau penurunan $\Delta P$ pompa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak diagnostik ultrasonik kavitasi berkecepatan MHz.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Solusi sistem: tangki tekan, booster pump, dan kecepatan</em>, subbab ini menjadi fondasi langsung untuk <em>Persamaan Joukowsky untuk lonjakan tekanan transien</em>. <em>Sumber:</em> ISO 10816 / ISO 20816 (<em>Mechanical vibration — Evaluation of machine vibration</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau arus motor yang sering kali tampak normal atau sedikit turun saat kavitasi ringan terjadi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Surge dan water hammer pada sistem pompa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Surge dan water hammer pada sistem pompa melalui rangkaian materi: Persamaan Joukowsky untuk lonjakan tekanan transien, Skenario pemisahan kolom air (column separation), Pengendalian waktu tutup katup dan soft-stop VFD, Pemilihan check valve anti-slam (non-slam), Tangki surja (hydropneumatic surge vessel) dan flywheel.</p>

  <details>
  <summary><h3>A. Persamaan Joukowsky untuk lonjakan tekanan transien</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung lonjakan tekanan maksimum akibat penutupan katup cepat atau mati listrik mendadak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lonjakan tekanan maksimum akibat penutupan katup cepat atau mati listrik mendadak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $\Delta P = \rho a \Delta v$ (atau $\Delta H = a \Delta v / g$) dengan $a$ kecepatan rambat gelombang tekanan di dalam pipa fluida (sekitar $1.000$–$1.400$ m/s untuk air di pipa baja).</li><li>Langkah analisis utama: tentukan kecepatan rambat gelombang $a$ berdasarkan material dan ketebalan dinding pipa.</li><li>Titik kendali dan verifikasi: jika waktu tutup katup $t_v \le t_c$, gunakan rumus Joukowsky penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta P = \rho a \Delta v$ (atau $\Delta H = a \Delta v / g$) dengan $a$ kecepatan rambat gelombang tekanan di dalam pipa fluida (sekitar $1.000$–$1.400$ m/s untuk air di pipa baja).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kecepatan rambat gelombang $a$ berdasarkan material dan ketebalan dinding pipa; 2. Hitung waktu rambat bolak-balik kritis $t_c = 2 L / a$; 3. Jika waktu tutup katup $t_v \le t_c$, gunakan rumus Joukowsky penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa baja sepanjang $L=600$ m mengalirkan air ($a=1.200$ m/s) pada $v=2{,}0$ m/s. Hitung waktu kritis $t_c$ dan lonjakan tekanan penuh bila katup ditutup kurang dari $t_c$. <em>Kunci singkat:</em> $t_c=1{,}0$ s; $\Delta P = 1.000 \times 1.200 \times 2{,}0 = 2{,}4$ MPa ($24$ bar!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi metode karakteristik (MOC) jaringan pipa kota kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Instrumentasi deteksi kavitasi dini pada sistem kritis</em>, subbab ini menjadi fondasi langsung untuk <em>Skenario pemisahan kolom air (column separation)</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penutupan katup pneumatik selama 0,5 detik cukup 'lambat' pada pipa panjang berkecepatan tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Skenario pemisahan kolom air (column separation)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bahaya vakum sesaat saat pompa mati mendadak pada jalur pipa menanjak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bahaya vakum sesaat saat pompa mati mendadak pada jalur pipa menanjak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Saat pompa trip, cairan masih meluncur ke atas hingga tekanan jatuh di bawah tekanan uap dan membentuk rongga uap; saat kolom berbalik, tabrakan menimbulkan lonjakan tekanan dahsyat.</li><li>Langkah analisis utama: identifikasi titik puncak elevasi sepanjang profil pipa buang.</li><li>Titik kendali dan verifikasi: evaluasi penggunaan tangki surja (surge tank) tertutup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat pompa trip, cairan masih meluncur ke atas hingga tekanan jatuh di bawah tekanan uap dan membentuk rongga uap; saat kolom berbalik, tabrakan menimbulkan lonjakan tekanan dahsyat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi titik puncak elevasi sepanjang profil pipa buang; 2. Pasang air release / vacuum breaker valve di titik puncak untuk mencegah vakum; 3. Evaluasi penggunaan tangki surja (surge tank) tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan lokal di titik puncak pipa jatuh hingga $-0{,}98$ bar gauge, apa yang terjadi pada air dingin di suhu $25^\circ\text{C}$? <em>Kunci singkat:</em> Air mendidih sesaat membentuk rongga uap (pemisahan kolom) yang berisiko meledakkan pipa saat runtuh kembali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan ukuran detail lubang katup udara (air valve).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Persamaan Joukowsky untuk lonjakan tekanan transien</em>, subbab ini menjadi fondasi langsung untuk <em>Pengendalian waktu tutup katup dan soft-stop VFD</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa tekanan lebih positif tanpa mengecek risiko vakum yang meremukkan pipa tipis.</p>

  </details>

  <details>
  <summary><h3>C. Pengendalian waktu tutup katup dan soft-stop VFD</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan waktu penutupan perlahan untuk memangkas lonjakan tekanan di bawah batas aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan waktu penutupan perlahan untuk memangkas lonjakan tekanan di bawah batas aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Untuk $t_v > t_c$, lonjakan tekanan kira-kira mengecil sebanding rasio $t_c / t_v$; gunakan penutupan dua tahap (cepat ke 20%, sangat lambat 20%→0%).</li><li>Langkah analisis utama: perpanjang waktu ramp deselerasi VFD (mis. 15–30 detik) untuk penghentian normal.</li><li>Titik kendali dan verifikasi: siapkan mitigasi terpisah untuk kondisi mati listrik mendadak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $t_v > t_c$, lonjakan tekanan kira-kira mengecil sebanding rasio $t_c / t_v$; gunakan penutupan dua tahap (cepat ke 20%, sangat lambat 20%→0%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perpanjang waktu ramp deselerasi VFD (mis. 15–30 detik) untuk penghentian normal; 2. Gunakan katup kontrol bermotor yang bergerak lambat melewati $t_c$; 3. Siapkan mitigasi terpisah untuk kondisi mati listrik mendadak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh pipa $t_c=1{,}0$ s ($\Delta P_{\text{penuh}}=24$ bar), berapa waktu tutup katup linier pendekatan untuk menekan lonjakan menjadi sekitar $4$ bar? <em>Kunci singkat:</em> Sekitar $t_v \approx 1{,}0 \times (24/4) = 6$ detik minimum.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan aktuator hidrolik katup check darurat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Skenario pemisahan kolom air (column separation)</em>, subbab ini menjadi fondasi langsung untuk <em>Pemilihan check valve anti-slam (non-slam)</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan ramp VFD semata untuk melindungi pipa padahal mati listrik (power failure) tetap memicu trip instan.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan check valve anti-slam (non-slam)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengganti swing check valve lambat agar pintu katup sudah menutup tepat saat aliran nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti swing check valve lambat agar pintu katup sudah menutup tepat saat aliran nol.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Swing check valve konvensional sering terlambat menutup sehingga aliran balik kencang membanting daun katup (check valve slam).</li><li>Langkah analisis utama: pilih check valve berpegas (spring-assisted / nozzle check valve) yang cepat merespons perlambatan aliran.</li><li>Titik kendali dan verifikasi: letakkan sedekat mungkin dengan keluaran pompa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Swing check valve konvensional sering terlambat menutup sehingga aliran balik kencang membanting daun katup (check valve slam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih check valve berpegas (spring-assisted / nozzle check valve) yang cepat merespons perlambatan aliran; 2. Cek kurva karakteristik dinamis kecepatan tutup; 3. Letakkan sedekat mungkin dengan keluaran pompa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa nozzle check valve berpegas jauh lebih tahan terhadap water hammer dibanding swing check valve besar? <em>Kunci singkat:</em> Langkah geraknya pendek dan dibantu pegas sehingga menutup tepat saat aliran mencapai nol sebelum arus balik terbentuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan kelelahan baut flens pipa akibat benturan berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengendalian waktu tutup katup dan soft-stop VFD</em>, subbab ini menjadi fondasi langsung untuk <em>Tangki surja (hydropneumatic surge vessel) dan flywheel</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengencangkan baut flens yang bocor tanpa mengganti swing check valve yang membanting tiap pompa berhenti.</p>

  </details>

  <details>
  <summary><h3>E. Tangki surja (hydropneumatic surge vessel) dan flywheel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merancang peredam tekanan utama untuk pipa transmisi air panjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang peredam tekanan utama untuk pipa transmisi air panjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Tangki surja berisi air dan bantalan udara/nitrogen menjaga tekanan minimum tetap positif saat pompa trip serta menyerap energi balik.</li><li>Langkah analisis utama: hitung volume air keluar sementara saat pompa mati untuk mencegah vakum.</li><li>Titik kendali dan verifikasi: jadwalkan pemeriksaan level air dan katup isolasi tangki surja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tangki surja berisi air dan bantalan udara/nitrogen menjaga tekanan minimum tetap positif saat pompa trip serta menyerap energi balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung volume air keluar sementara saat pompa mati untuk mencegah vakum; 2. Pastikan kompresor/sumber nitrogen pengisi bantalan gas tersedia; 3. Jadwalkan pemeriksaan level air dan katup isolasi tangki surja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa pipa besar berdiameter DN600 sepanjang 5 km hampir selalu memakai hydropneumatic surge vessel alih-alih hanya air valve kecil? <em>Kunci singkat:</em> Tangki surja meredam gelombang tekanan positif sekaligus menyuplai air mencegah pemisahan kolom secara aktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain ketebalan pelat baja bejana tekan ASME VIII.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemilihan check valve anti-slam (non-slam)</em>, subbab ini menjadi fondasi langsung untuk <em>Audit profil jam operasi beban parsial (duty profile)</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan tangki surja terisi penuh air tanpa bantalan gas sehingga fungsi peredamannya hilang total.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Rugi throttling dan perhitungan payback VFD</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Rugi throttling dan perhitungan payback VFD melalui rangkaian materi: Audit profil jam operasi beban parsial (duty profile), Perhitungan daya input baseline vs retrofit VFD, Estimasi investasi CAPEX retrofit VFD lengkap, Simple payback, ROI, dan NPV sederhana, Verifikasi motor eksisting sebelum dipasang VFD.</p>

  <details>
  <summary><h3>A. Audit profil jam operasi beban parsial (duty profile)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengumpulkan distribusi jam kerja aliran tahunan sebelum mengajukan retrofit VFD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengumpulkan distribusi jam kerja aliran tahunan sebelum mengajukan retrofit VFD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Penghematan energi riil harus dihitung per blok aliran ($t_i$), bukan berdasarkan satu angka beban rata-rata.</li><li>Langkah analisis utama: rekam debit, tekanan, dan daya kW selama 1–2 minggu representatif.</li><li>Titik kendali dan verifikasi: verifikasi total jam cocok dengan jadwal operasi pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan energi riil harus dihitung per blok aliran ($t_i$), bukan berdasarkan satu angka beban rata-rata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam debit, tekanan, dan daya kW selama 1–2 minggu representatif; 2. Kelompokkan dalam histogram jam kerja per tahun (mis. 50%, 70%, 90%, 100% aliran); 3. Verifikasi total jam cocok dengan jadwal operasi pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa bekerja 8.000 jam/tahun dengan rincian: 2.000 jam di $100\%$, 4.000 jam di $75\%$, dan 2.000 jam di $50\%$ debit. Hitung potensi jam beban parsial yang dapat dihemat VFD. <em>Kunci singkat:</em> $6.000$ jam/tahun ($75\%$ waktu operasi berada pada beban parsial).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi logger daya harmonisa kelas A.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Tangki surja (hydropneumatic surge vessel) dan flywheel</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan daya input baseline vs retrofit VFD</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung payback VFD memakai asumsi pompa bekerja 24 jam penuh di 60% aliran padahal sebagian besar waktu di 100%.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan daya input baseline vs retrofit VFD</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan total konsumsi listrik (kWh/tahun) antara sistem katup dan VFD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan total konsumsi listrik (kWh/tahun) antara sistem katup dan VFD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Daya input sistem $= \frac{\rho g Q H}{\eta_p \eta_m \eta_{\text{VFD}}}$ (untuk baseline tanpa VFD gunakan $\eta_{\text{VFD}}=1$).</li><li>Langkah analisis utama: hitung daya listrik pada tiap blok profil aliran untuk kondisi throttling.</li><li>Titik kendali dan verifikasi: jumlahkan selisih $\Delta P_i \times t_i$ untuk kWh hemat/tahun.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya input sistem $= \frac{\rho g Q H}{\eta_p \eta_m \eta_{\text{VFD}}}$ (untuk baseline tanpa VFD gunakan $\eta_{\text{VFD}}=1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya listrik pada tiap blok profil aliran untuk kondisi throttling; 2. Ulangi perhitungan memakai kecepatan VFD baru ($H$ turun, $\eta_{\text{VFD}} \approx 0{,}97$); 3. Jumlahkan selisih $\Delta P_i \times t_i$ untuk kWh hemat/tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu blok 4.000 jam/tahun, daya throttling $22$ kW dibanding daya VFD $11{,}5$ kW. Hitung penghematan listrik dan biaya pada tarif Rp1.500/kWh. <em>Kunci singkat:</em> Hemat $42.000$ kWh (Rp63.000.000 hanya dari satu blok tersebut).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan biaya beban puncak kVA gardu distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Audit profil jam operasi beban parsial (duty profile)</em>, subbab ini menjadi fondasi langsung untuk <em>Estimasi investasi CAPEX retrofit VFD lengkap</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan rugi inverter VFD ($\sim 3\%$) dan penurunan efisiensi motor pada beban rendah.</p>

  </details>

  <details>
  <summary><h3>C. Estimasi investasi CAPEX retrofit VFD lengkap</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun komponen biaya nyata di luar harga unit inverter agar hitungan payback realistis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun komponen biaya nyata di luar harga unit inverter agar hitungan payback realistis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: CAPEX total mencakup unit VFD, panel pendingin/enclosure, reaktor keluaran, kabel berpelindung, sensor tekanan/aliran PID, jasa instalasi, dan commissioning.</li><li>Langkah analisis utama: minta penawaran paket lengkap (bukan inverter telanjang saja).</li><li>Titik kendali dan verifikasi: sertakan cadangan tak terduga $10\%$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CAPEX total mencakup unit VFD, panel pendingin/enclosure, reaktor keluaran, kabel berpelindung, sensor tekanan/aliran PID, jasa instalasi, dan commissioning.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Minta penawaran paket lengkap (bukan inverter telanjang saja); 2. Tambahkan biaya penghentian produksi terjadwal (bila ada); 3. Sertakan cadangan tak terduga $10\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Harga VFD 30 kW adalah Rp35.000.000, sementara panel+reaktor+sensor+instalasi menelan Rp25.000.000. Berapa persen kesalahan estimasi jika hanya memakai harga inverter? <em>Kunci singkat:</em> Melenceng $-41{,}7\%$ dari CAPEX nyata Rp60.000.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur tender pengadaan barang pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan daya input baseline vs retrofit VFD</em>, subbab ini menjadi fondasi langsung untuk <em>Simple payback, ROI, dan NPV sederhana</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung payback hanya dengan harga unit VFD katalog tanpa biaya panel, reaktor, dan pemasangan.</p>

  </details>

  <details>
  <summary><h3>D. Simple payback, ROI, dan NPV sederhana</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi kelayakan finansial retrofit pompa menggunakan metrik manajemen pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kelayakan finansial retrofit pompa menggunakan metrik manajemen pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Simple payback $PB = \frac{\text{CAPEX}}{\Delta C_{\text{energi}} + \Delta C_{\text{perawatan}} - C_{\text{opex,VFD}}}$.</li><li>Langkah analisis utama: tambahkan penghematan perawatan (berkurangnya kavitasi/getaran/seal rusak) bila terukur.</li><li>Titik kendali dan verifikasi: bandingkan $PB$ terhadap ambang batas persetujuan perusahaan (umumnya $\le 2$–$3$ tahun).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simple payback $PB = \frac{\text{CAPEX}}{\Delta C_{\text{energi}} + \Delta C_{\text{perawatan}} - C_{\text{opex,VFD}}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan penghematan perawatan (berkurangnya kavitasi/getaran/seal rusak) bila terukur; 2. Kurangi biaya listrik pendingin panel VFD; 3. Bandingkan $PB$ terhadap ambang batas persetujuan perusahaan (umumnya $\le 2$–$3$ tahun).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CAPEX total Rp60.000.000, hemat listrik Rp75.000.000/thn, hemat perawatan seal Rp5.000.000/thn, tambahan biaya perawatan VFD Rp2.000.000/thn. Hitung simple payback. <em>Kunci singkat:</em> Hemat bersih Rp78.000.000/thn; $PB \approx 0{,}77$ tahun (~9,2 bulan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan depresiasi pajak korporasi mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Estimasi investasi CAPEX retrofit VFD lengkap</em>, subbab ini menjadi fondasi langsung untuk <em>Verifikasi motor eksisting sebelum dipasang VFD</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan penghematan listrik kotor tanpa mempertimbangkan biaya tambahan filter dan perawatan panel.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi motor eksisting sebelum dipasang VFD</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan lilitan, bantalan, dan pendinginan motor lama siap menerima pulsa PWM.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan lilitan, bantalan, dan pendinginan motor lama siap menerima pulsa PWM.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kriteria cek: kondisi isolasi megger, jarak kabel motor ($dv/dt$), batas kecepatan minimum kipas IC411, dan risiko arus poros.</li><li>Langkah analisis utama: lakukan uji megger lilitan motor lama.</li><li>Titik kendali dan verifikasi: tetapkan batas frekuensi bawah (mis. 25 Hz) atau tambahkan kipas bantu IC416 bila torsi tinggi di kecepatan rendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria cek: kondisi isolasi megger, jarak kabel motor ($dv/dt$), batas kecepatan minimum kipas IC411, dan risiko arus poros.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji megger lilitan motor lama; 2. Pasang reaktor keluaran bila panjang kabel $>20$–$30$ m; 3. Tetapkan batas frekuensi bawah (mis. 25 Hz) atau tambahkan kipas bantu IC416 bila torsi tinggi di kecepatan rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor lama 15 kW memiliki tahanan isolasi $1{,}2\ \text{M}\Omega$ dan berjarak 50 m dari ruang panel VFD. Apa dua tindakan wajib sebelum mengoperasikan VFD? <em>Kunci singkat:</em> Keringkan/perbaiki isolasi motor dulu (nilai terlalu rendah) dan pasang reaktor keluaran AC atau filter $dv/dt$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori refleksi gelombang tegangan yang dibahas di Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Simple payback, ROI, dan NPV sederhana</em>, subbab ini menjadi fondasi langsung untuk <em>Pompa air pendingin sirkulasi (CWP) debit besar</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang VFD baru pada motor tua berisolasi lembap hingga lilitan terbakar dalam minggu pertama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pompa besar pabrik dan pembangkit daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pompa besar pabrik dan pembangkit daya melalui rangkaian materi: Pompa air pendingin sirkulasi (CWP) debit besar, Pompa kondensat (CEP) dan margin NPSH deaerator, Strategi kontrol beban parsial pada pompa besar, Evaluasi biaya siklus hidup (LCC) sistem pemompaan, Proteksi trip dan interlock pompa berkapasitas MW.</p>

  <details>
  <summary><h3>A. Pompa air pendingin sirkulasi (CWP) debit besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali karakteristik pompa aliran campur/aksial berkapasitas ribuan $\text{m}^3/\text{jam}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali karakteristik pompa aliran campur/aksial berkapasitas ribuan $\text{m}^3/\text{jam}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: CWP beroperasi pada head rendah (10–25 m) namun debit sangat besar sehingga efisiensi pompa selisih $1\%$ bernilai ratusan juta rupiah per tahun.</li><li>Langkah analisis utama: pastikan desain struktur bak hisap bebas pusaran udara.</li><li>Titik kendali dan verifikasi: pantau kehilangan head di kondensor akibat biofouling.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CWP beroperasi pada head rendah (10–25 m) namun debit sangat besar sehingga efisiensi pompa selisih $1\%$ bernilai ratusan juta rupiah per tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan desain struktur bak hisap bebas pusaran udara; 2. Periksa prosedur start dengan katup buang terbuka atau setengah terbuka (khusus aksial); 3. Pantau kehilangan head di kondensor akibat biofouling.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CWP berdaya poros $800$ kW beroperasi 8.000 jam/tahun (tarif Rp1.500/kWh). Berapa nilai uang dari selisih efisiensi hanya $1{,}5\%$? <em>Kunci singkat:</em> $0{,}015 \times 800 \times 8.000 \times 1.500 =$ Rp144.000.000/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem kimia anti-biofouling air laut kondensor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Verifikasi motor eksisting sebelum dipasang VFD</em>, subbab ini menjadi fondasi langsung untuk <em>Pompa kondensat (CEP) dan margin NPSH deaerator</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih efisiensi 1–2% antar-vendor tidak signifikan pada pompa raksasa operasi kontinu.</p>

  </details>

  <details>
  <summary><h3>B. Pompa kondensat (CEP) dan margin NPSH deaerator</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengelola pemompaan cairan tepat pada titik didih jenuh bertekanan vakum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola pemompaan cairan tepat pada titik didih jenuh bertekanan vakum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Cairan di hotwell kondensor berada tepat pada tekanan uapnya ($P_s \approx P_v$), sehingga $NPSH_a$ murni hanya berasal dari elevasi statis dikurangi rugi hisap.</li><li>Langkah analisis utama: gunakan pompa tipe vertikal kaleng (vertical can pump) agar impeller tingkat pertama berada jauh di bawah lantai.</li><li>Titik kendali dan verifikasi: pasang pipa equalizing uap ke tangki kondensor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cairan di hotwell kondensor berada tepat pada tekanan uapnya ($P_s \approx P_v$), sehingga $NPSH_a$ murni hanya berasal dari elevasi statis dikurangi rugi hisap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan pompa tipe vertikal kaleng (vertical can pump) agar impeller tingkat pertama berada jauh di bawah lantai; 2. Jaga level hotwell tetap stabil; 3. Pasang pipa equalizing uap ke tangki kondensor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $P_s = P_v$ di hotwell kondensor dan rugi pipa hisap $0{,}6$ m, berapa kedalaman minimum kaleng pompa di bawah level air agar $NPSH_a=3{,}0$ m? <em>Kunci singkat:</em> $z_s = 3{,}0 + 0{,}6 = 3{,}6$ m di bawah permukaan hotwell.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas siklus Rankine termodinamika pembangkit penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pompa air pendingin sirkulasi (CWP) debit besar</em>, subbab ini menjadi fondasi langsung untuk <em>Strategi kontrol beban parsial pada pompa besar</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $NPSH_a$ pompa kondensat menggunakan tekanan atmosfer luar alih-alih tekanan vakum hotwell.</p>

  </details>

  <details>
  <summary><h3>C. Strategi kontrol beban parsial pada pompa besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih antara hydraulic coupling (fluid drive), VFD tegangan menengah, dan trim.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara hydraulic coupling (fluid drive), VFD tegangan menengah, dan trim.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pada daya ratusan kW hingga MW, kopling fluida (variable speed fluid coupling) historisnya bersaing dengan VFD tegangan menengah.</li><li>Langkah analisis utama: bandingkan efisiensi beban parsial VFD ($\sim 96\%$) vs fluid coupling (sebanding rasio kecepatan $n_2/n_1$).</li><li>Titik kendali dan verifikasi: gunakan bypass otomatis untuk uji start-up.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada daya ratusan kW hingga MW, kopling fluida (variable speed fluid coupling) historisnya bersaing dengan VFD tegangan menengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan efisiensi beban parsial VFD ($\sim 96\%$) vs fluid coupling (sebanding rasio kecepatan $n_2/n_1$); 2. Evaluasi keandalan, ruang pendingin, dan biaya awal masing-masing; 3. Gunakan bypass otomatis untuk uji start-up.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fluid coupling mentransmisikan daya pada rasio kecepatan $75\%$. Jika efisiensi slip mendekati rasio kecepatan tersebut ($\sim 75\%$) dibanding VFD ($\sim 96\%$), berapa selisih efisiensi? <em>Kunci singkat:</em> VFD unggul sekitar $21$ poin persentase pada beban 75%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem pendingin oli fluid coupling besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pompa kondensat (CEP) dan margin NPSH deaerator</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi biaya siklus hidup (LCC) sistem pemompaan</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panas buangan besar akibat slip kopling fluida saat beban pembangkit sering berada di bawah 80%.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi biaya siklus hidup (LCC) sistem pemompaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung porsi biaya energi, perawatan, dan pembelian selama 15–20 tahun umur aset.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi biaya energi, perawatan, dan pembelian selama 15–20 tahun umur aset.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $LCC = C_{\text{ic}} + C_{\text{in}} + C_{\text{e}} + C_{\text{o}} + C_{\text{m}} + C_{\text{s}} + C_{\text{env}} + C_{\text{d}}$ (panduan HI/Europump).</li><li>Langkah analisis utama: hitung total biaya energi selama umur pakai 15 tahun.</li><li>Titik kendali dan verifikasi: pilih konfigurasi yang meminimalkan LCC total, bukan CAPEX awal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$LCC = C_{\text{ic}} + C_{\text{in}} + C_{\text{e}} + C_{\text{o}} + C_{\text{m}} + C_{\text{s}} + C_{\text{env}} + C_{\text{d}}$ (panduan HI/Europump).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total biaya energi selama umur pakai 15 tahun; 2. Bandingkan dengan harga beli pompa (sering kali $<10\%$ dari LCC); 3. Pilih konfigurasi yang meminimalkan LCC total, bukan CAPEX awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa 55 kW beroperasi 7.000 jam/tahun (tarif Rp1.500/kWh) selama 15 tahun. Hitung total biaya listriknya dibanding harga beli pompa Rp80.000.000. <em>Kunci singkat:</em> Biaya listrik $\approx$ Rp8,66 miliar ($>100\times$ harga beli awal!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas studi kasus lintas mesin dan revamping pabrik yang dibahas di Buku 82.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Strategi kontrol beban parsial pada pompa besar</em>, subbab ini menjadi fondasi langsung untuk <em>Proteksi trip dan interlock pompa berkapasitas MW</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih pompa berefisiensi 5% lebih rendah hanya demi menghemat Rp15.000.000 saat tender pembelian.</p>

  </details>

  <details>
  <summary><h3>E. Proteksi trip dan interlock pompa berkapasitas MW</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merancang lapisan pengamanan otomatis terhadap aliran nol, suhu bantalan, dan getaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang lapisan pengamanan otomatis terhadap aliran nol, suhu bantalan, dan getaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pompa besar dilengkapi sensor suhu RTD bantalan, vibrasi proximitor, tekanan hisap rendah, dan pemantauan aliran minimum.</li><li>Langkah analisis utama: bedakan ambang alarm (tindakan operator) dan ambang trip (shutdown instan).</li><li>Titik kendali dan verifikasi: pastikan fungsi trip tidak dapat di-bypass permanen tanpa izin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pompa besar dilengkapi sensor suhu RTD bantalan, vibrasi proximitor, tekanan hisap rendah, dan pemantauan aliran minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan ambang alarm (tindakan operator) dan ambang trip (shutdown instan); 2. Terapkan voting 2-out-of-3 pada sensor kritis untuk menghindari trip palsu; 3. Pastikan fungsi trip tidak dapat di-bypass permanen tanpa izin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa sensor vibrasi pada pompa pembangkit besar sering memakai logika 2-out-of-3 voting dibanding satu sensor tunggal? <em>Kunci singkat:</em> Mencegah gangguan satu sensor rusak mematikan pembangkit listrik secara keliru namun tetap trip bila bahaya nyata terjadi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem keselamatan SIL 3 SIS penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi biaya siklus hidup (LCC) sistem pemompaan</em>, subbab ini menjadi fondasi langsung untuk <em>Definisi Minimum Efficiency Index (MEI) Eropa</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan sinyal trip bantalan panas karena keterbatasan jadwal produksi puncak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Indeks efisiensi energi pompa (MEI/EEI)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Indeks efisiensi energi pompa (MEI/EEI) melalui rangkaian materi: Definisi Minimum Efficiency Index (MEI) Eropa, Energy Efficiency Index (EEI) untuk pompa sirkulasi, Pengukuran daya spesifik energi (Specific Energy, kWh/m³), Audit efisiensi sistem total (wire-to-water efficiency), Daftar periksa cepat identifikasi pemborosan energi pompa.</p>

  <details>
  <summary><h3>A. Definisi Minimum Efficiency Index (MEI) Eropa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami klasifikasi kualitas efisiensi hidraulik pompa air bersih berdasarkan standar pasar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami klasifikasi kualitas efisiensi hidraulik pompa air bersih berdasarkan standar pasar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: MEI (skala hingga $\ge 0{,}7$) membandingkan efisiensi di tiga titik: BEP, part-load ($75\%$ BEP), dan overload ($110\%$ BEP).</li><li>Langkah analisis utama: periksa nilai MEI pada brosur atau pelat nama pompa baru.</li><li>Titik kendali dan verifikasi: bandingkan dua vendor pada ukuran $N_s$ sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MEI (skala hingga $\ge 0{,}7$) membandingkan efisiensi di tiga titik: BEP, part-load ($75\%$ BEP), dan overload ($110\%$ BEP).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa nilai MEI pada brosur atau pelat nama pompa baru; 2. Gunakan MEI $\ge 0{,}4$ sebagai batas minimum dan $\ge 0{,}7$ sebagai kelas efisiensi sangat baik; 3. Bandingkan dua vendor pada ukuran $N_s$ sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa air bersih memiliki efisiensi puncak BEP sama ($78\%$), tetapi Pompa A ber-MEI $0{,}7$ dan Pompa B $0{,}4$. Apa keunggulan utama Pompa A di operasi harian? <em>Kunci singkat:</em> Efisiensi Pompa A tetap lebih tinggi di titik beban parsial ($75\%$) dan beban lebih ($110\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan matematis persamaan regresi MEI regulasi EU.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Proteksi trip dan interlock pompa berkapasitas MW</em>, subbab ini menjadi fondasi langsung untuk <em>Energy Efficiency Index (EEI) untuk pompa sirkulasi</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi pompa hanya pada satu titik puncak BEP padahal operasi nyata sering bergeser.</p>

  </details>

  <details>
  <summary><h3>B. Energy Efficiency Index (EEI) untuk pompa sirkulasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi penghematan energi pompa sirkulasi terintegrasi dengan penggerak VFD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi penghematan energi pompa sirkulasi terintegrasi dengan penggerak VFD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: EEI adalah rasio konsumsi daya rata-rata berbobot profil beban terhadap daya referensi ($EEI \le 0{,}23$ menunjukkan sangat efisien).</li><li>Langkah analisis utama: gunakan profil bobot standar (6% di 100%, 15% di 75%, 35% di 50%, 44% di 25% aliran).</li><li>Titik kendali dan verifikasi: pantau tren EEI sistem eksisting.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EEI adalah rasio konsumsi daya rata-rata berbobot profil beban terhadap daya referensi ($EEI \le 0{,}23$ menunjukkan sangat efisien).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan profil bobot standar (6% di 100%, 15% di 75%, 35% di 50%, 44% di 25% aliran); 2. Pilih pompa kecepatan variabel terpadu untuk mendapatkan EEI terendah; 3. Pantau tren EEI sistem eksisting.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada profil bobot standar sirkulasi gedung, berapa persen waktu yang dihabiskan pompa di bawah $50\%$ aliran puncak? <em>Kunci singkat:</em> $35\% + 44\% = 79\%$ waktu operasi berada pada beban ringan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol komunikasi BACnet pompa pintar gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Definisi Minimum Efficiency Index (MEI) Eropa</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran daya spesifik energi (Specific Energy, kWh/m³)</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pompa kecepatan tetap efisiensi biasa untuk jaringan sirkulasi gedung yang 79% waktunya berbeban ringan.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran daya spesifik energi (Specific Energy, kWh/m³)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menetapkan metrik tolok ukur sederhana untuk membandingkan efisiensi antar-lini pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan metrik tolok ukur sederhana untuk membandingkan efisiensi antar-lini pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Energi spesifik $SEC = \frac{E_{\text{listrik}}}{V_{\text{air}}} = \frac{P_{\text{in}}}{Q}$ (kWh/$\text{m}^3$).</li><li>Langkah analisis utama: catat meteran kWh dan meteran volume air selama satu bulan penuh.</li><li>Titik kendali dan verifikasi: bandingkan nilai aktual terhadap target ideal ($SEC_{\text{ideal}} = \frac{\rho g H}{3{,}6\times 10^6\,\eta_{\text{target}}}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi spesifik $SEC = \frac{E_{\text{listrik}}}{V_{\text{air}}} = \frac{P_{\text{in}}}{Q}$ (kWh/$\text{m}^3$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat meteran kWh dan meteran volume air selama satu bulan penuh; 2. Bagi kWh dengan total $\text{m}^3$ air yang dipompa; 3. Bandingkan nilai aktual terhadap target ideal ($SEC_{\text{ideal}} = \frac{\rho g H}{3{,}6\times 10^6\,\eta_{\text{target}}}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stasiun pompa mengonsumsi $12.000$ kWh untuk memompa $40.000\ \text{m}^3$ air. Hitung energi spesifiknya dan bandingkan jika target efisien $0{,}22$ kWh/$\text{m}^3$. <em>Kunci singkat:</em> $SEC=0{,}30$ kWh/$\text{m}^3$ ($36\%$ lebih boros dari target; ada peluang penghematan nyata).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit neraca air tak tercatat (non-revenue water).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Energy Efficiency Index (EEI) untuk pompa sirkulasi</em>, subbab ini menjadi fondasi langsung untuk <em>Audit efisiensi sistem total (wire-to-water efficiency)</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur keberhasilan penghematan hanya dari tagihan kWh bulanan tanpa menormalisasi terhadap volume $\text{m}^3$ terpompa.</p>

  </details>

  <details>
  <summary><h3>D. Audit efisiensi sistem total (wire-to-water efficiency)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengalikan seluruh efisiensi rantai daya dari panel listrik hingga fluida keluar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan seluruh efisiensi rantai daya dari panel listrik hingga fluida keluar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $\eta_{\text{w2w}} = \eta_{\text{VFD}} \times \eta_{\text{motor}} \times \eta_{\text{transmisi}} \times \eta_{\text{pompa}} \times \eta_{\text{sistem}}$.</li><li>Langkah analisis utama: ukur daya listrik masuk $P_{\text{in}}$ (kW) dengan power analyzer.</li><li>Titik kendali dan verifikasi: hitung $\eta_{\text{w2w}} = P_h / P_{\text{in}}$ dan identifikasi mata rantai terlemah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{w2w}} = \eta_{\text{VFD}} \times \eta_{\text{motor}} \times \eta_{\text{transmisi}} \times \eta_{\text{pompa}} \times \eta_{\text{sistem}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur daya listrik masuk $P_{\text{in}}$ (kW) dengan power analyzer; 2. Ukur debit $Q$ dan beda tekanan $\Delta P$ untuk menghitung daya air $P_h$; 3. Hitung $\eta_{\text{w2w}} = P_h / P_{\text{in}}$ dan identifikasi mata rantai terlemah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya listrik masuk terbaca $P_{\text{in}}=25$ kW, debit $0{,}03\ \text{m}^3/\text{s}$, dan beda tekanan $4{,}0$ bar ($P_h=12$ kW). Hitung efisiensi wire-to-water sistem. <em>Kunci singkat:</em> $\eta_{\text{w2w}} = 12/25 = 48\%$ (peluang perbaikan sangat besar).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit rugi daya listrik trafo gardu distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran daya spesifik energi (Specific Energy, kWh/m³)</em>, subbab ini menjadi fondasi langsung untuk <em>Daftar periksa cepat identifikasi pemborosan energi pompa</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau efisiensi katalog pompa (80%) sementara sistem total wire-to-water sebenarnya di bawah 50%.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa cepat identifikasi pemborosan energi pompa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menemukan 5 gejala utama pemborosan listrik hanya dengan inspeksi lapangan singkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan 5 gejala utama pemborosan listrik hanya dengan inspeksi lapangan singkat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Gejala utama: katup buang selalu tercekik, suara mendesis kavitasi, bypass terbuka, beberapa pompa paralel bekerja di bawah beban, atau pipa bergetar.</li><li>Langkah analisis utama: berjalan menyusuri pompa dan catat posisi bukaan setiap katup kontrol.</li><li>Titik kendali dan verifikasi: tandai pompa yang bekerja terus pada kapasitas jauh di bawah desain.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gejala utama: katup buang selalu tercekik, suara mendesis kavitasi, bypass terbuka, beberapa pompa paralel bekerja di bawah beban, atau pipa bergetar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Berjalan menyusuri pompa dan catat posisi bukaan setiap katup kontrol; 2. Ukur perbedaan tekanan sebelum dan sesudah katup kontrol; 3. Tandai pompa yang bekerja terus pada kapasitas jauh di bawah desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Manometer sebelum katup kontrol menunjukkan $5{,}5$ bar dan sesudahnya $2{,}8$ bar pada debit $80\ \text{m}^3/\text{jam}$. Hitung berapa kW daya hidrolik yang dibuang katup tersebut. <em>Kunci singkat:</em> $P_{\text{loss}} = (80/3.600) \times 2{,}7\times 10^5 = 6{,}0$ kW murni daya fluida terbuang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelaksanaan audit ISO 50001 perusahaan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Audit efisiensi sistem total (wire-to-water efficiency)</em>, subbab ini menjadi fondasi langsung untuk <em>Pemasangan flowmeter elektromagnetik, ultrasonik, dan orifice</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan suara desisan keras pada katup throttle saat berjalan di ruang pompa setiap hari.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Instrumentasi aliran, tekanan, dan daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Instrumentasi aliran, tekanan, dan daya melalui rangkaian materi: Pemasangan flowmeter elektromagnetik, ultrasonik, dan orifice, Pengukuran tekanan hisap dan buang yang akurat, Pengukuran daya listrik tiga fasa sejati vs perkiraan arus, Evaluasi kondisi sensor dan drift sinyal 4–20 mA, Logging data kontinu dan deteksi anomali sistem.</p>

  <details>
  <summary><h3>A. Pemasangan flowmeter elektromagnetik, ultrasonik, dan orifice</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih dan memasang pengukur aliran sesuai kebutuhan panjang pipa lurus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan memasang pengukur aliran sesuai kebutuhan panjang pipa lurus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Flowmeter memerlukan pipa lurus hulu/hilir (umumnya $5$–$10\,D$ hulu, $2$–$5\,D$ hilir) agar profil kecepatan simetris.</li><li>Langkah analisis utama: pastikan pipa selalu terisi penuh cairan (bukan aliran sebagian).</li><li>Titik kendali dan verifikasi: hindari pemasangan tepat setelah siku atau katup sebagian tertutup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Flowmeter memerlukan pipa lurus hulu/hilir (umumnya $5$–$10\,D$ hulu, $2$–$5\,D$ hilir) agar profil kecepatan simetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan pipa selalu terisi penuh cairan (bukan aliran sebagian); 2. Pilih elektromagnetik untuk fluida konduktif kotor atau ultrasonik clamp-on untuk audit non-invasif; 3. Hindari pemasangan tepat setelah siku atau katup sebagian tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa DN150 ($D=150$ mm) membutuhkan $10\,D$ pipa lurus hulu dan $5\,D$ hilir untuk flowmeter orifice. Hitung panjang pipa lurus minimum. <em>Kunci singkat:</em> $1{,}5$ m hulu dan $0{,}75$ m hilir.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem kontrol kalibrasi meter fiskal minyak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Daftar periksa cepat identifikasi pemborosan energi pompa</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran tekanan hisap dan buang yang akurat</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang flowmeter ultrasonik tepat di atas siku pipa sehingga hasil baca debit meleset 15–20%.</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran tekanan hisap dan buang yang akurat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengurangi kesalahan baca manometer akibat perbedaan ketinggian titik pasang dan getaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi kesalahan baca manometer akibat perbedaan ketinggian titik pasang dan getaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Head diferensial sejati mencakup koreksi elevasi antar-titik pasang pengukur: $\Delta H = \frac{P_2 - P_1}{\rho g} + (z_2 - z_1) + \frac{v_2^2 - v_1^2}{2g}$.</li><li>Langkah analisis utama: gunakan manometer berisi gliserin (peredam getaran) dan snubber kapiler.</li><li>Titik kendali dan verifikasi: pastikan diameter lubang sadap bebas geram las.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Head diferensial sejati mencakup koreksi elevasi antar-titik pasang pengukur: $\Delta H = \frac{P_2 - P_1}{\rho g} + (z_2 - z_1) + \frac{v_2^2 - v_1^2}{2g}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan manometer berisi gliserin (peredam getaran) dan snubber kapiler; 2. Ukur beda ketinggian titik sadap tekanan $z_2 - z_1$; 3. Pastikan diameter lubang sadap bebas geram las.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sadap tekanan buang berada $0{,}8$ m lebih tinggi dari sadap hisap ($P_1=0{,}4$ bar, $P_2=3{,}4$ bar, air $\rho=1.000$). Hitung head diferensial terkoreksi elevasi. <em>Kunci singkat:</em> $30{,}58 + 0{,}80 = 31{,}38$ m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi dead-weight tester laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemasangan flowmeter elektromagnetik, ultrasonik, dan orifice</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran daya listrik tiga fasa sejati vs perkiraan arus</em>. <em>Sumber:</em> ISO 9906:2012 (<em>Rotodynamic pumps — Hydraulic performance acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan beda tinggi dan beda diameter nosel hisap-buang saat membandingkan hasil lapangan terhadap kurva pabrik.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran daya listrik tiga fasa sejati vs perkiraan arus</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa arus tang ampere saja dapat menyesatkan pada motor beban parsial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa arus tang ampere saja dapat menyesatkan pada motor beban parsial.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Daya nyata $P = \sqrt{3}\,V_{LL}\,I\,\cos\varphi$; faktor daya $\cos\varphi$ turun tajam pada beban ringan sehingga estimasi dari arus saja meleset besar.</li><li>Langkah analisis utama: gunakan power analyzer yang mengukur tegangan, arus, dan $\cos\varphi$ sekaligus.</li><li>Titik kendali dan verifikasi: catat harmonisa tegangan bila relevan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya nyata $P = \sqrt{3}\,V_{LL}\,I\,\cos\varphi$; faktor daya $\cos\varphi$ turun tajam pada beban ringan sehingga estimasi dari arus saja meleset besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan power analyzer yang mengukur tegangan, arus, dan $\cos\varphi$ sekaligus; 2. Untuk pompa VFD, ukur daya di sisi MASUKAN (line side) inverter agar rugi VFD ikut terhitung; 3. Catat harmonisa tegangan bila relevan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 400 V menarik arus $I=20$ A. Bandingkan daya nyata jika $\cos\varphi=0{,}85$ (beban penuh) vs $\cos\varphi=0{,}55$ (beban ringan). <em>Kunci singkat:</em> $11{,}78$ kW vs $7{,}62$ kW (selisih $35\%$!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan filter harmonisa aktif panel utama.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran tekanan hisap dan buang yang akurat</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi kondisi sensor dan drift sinyal 4–20 mA</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang tang ampere di kabel keluaran VFD untuk menghitung daya listrik motor.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi kondisi sensor dan drift sinyal 4–20 mA</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan umpan balik tekanan dan aliran tetap akurat sebelum dipakai logika VFD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan umpan balik tekanan dan aliran tetap akurat sebelum dipakai logika VFD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Loop 4–20 mA yang mengalami drift nol atau span akan membuat kontrol PID VFD mempertahankan tekanan salah terus-menerus.</li><li>Langkah analisis utama: lakukan uji titik nol (zero check) saat pompa mati dan tekanan atmosfer.</li><li>Titik kendali dan verifikasi: periksa kondisi kabel perisai dari derau EMI VFD.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Loop 4–20 mA yang mengalami drift nol atau span akan membuat kontrol PID VFD mempertahankan tekanan salah terus-menerus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji titik nol (zero check) saat pompa mati dan tekanan atmosfer; 2. Bandingkan pembacaan SCADA terhadap manometer referensi lokal; 3. Periksa kondisi kabel perisai dari derau EMI VFD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor tekanan 0–10 bar (4–20 mA) terbaca $4{,}8$ mA saat pompa mati dan pipa terbuka ke atmosfer. Hitung besar kesalahan offset nolnya. <em>Kunci singkat:</em> $0{,}8/16 \times 10 = 0{,}5$ bar (sensor wajib dikalibrasi ulang).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengkabelan ADC mikrokontroler yang dibahas pada Buku 44.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran daya listrik tiga fasa sejati vs perkiraan arus</em>, subbab ini menjadi fondasi langsung untuk <em>Logging data kontinu dan deteksi anomali sistem</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah setpoint PID di layar HMI untuk menutupi offset sensor tekanan yang belum dikalibrasi.</p>

  </details>

  <details>
  <summary><h3>E. Logging data kontinu dan deteksi anomali sistem</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencatat parameter sistem tiap menit untuk menangkap kejadian transien seperti surge atau kavitasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat parameter sistem tiap menit untuk menangkap kejadian transien seperti surge atau kavitasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pembacaan manual sekali per shift sering melewatkan kejadian penurunan level tangki atau lonjakan beban singkat.</li><li>Langkah analisis utama: rekam $Q, P_s, P_d$, kW, dan vibrasi dengan interval 1–5 menit di historian/PLC.</li><li>Titik kendali dan verifikasi: tinjau grafik tren mingguan bersama tim operasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan manual sekali per shift sering melewatkan kejadian penurunan level tangki atau lonjakan beban singkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam $Q, P_s, P_d$, kW, dan vibrasi dengan interval 1–5 menit di historian/PLC; 2. Atur alarm deviasi bila efisiensi turun $>5\%$ dari kurva baseline; 3. Tinjau grafik tren mingguan bersama tim operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika data logger mencatat penurunan tekanan buang $0{,}3$ bar bersamaan kenaikan arus motor $1{,}5$ A selama seminggu pada debit sama, apa indikasi utamanya? <em>Kunci singkat:</em> Penurunan efisiensi hidraulik internal atau sumbatan bertahap pada jalur pipa/impeller.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur cloud SCADA MQTT skala perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi kondisi sensor dan drift sinyal 4–20 mA</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran getaran RMS sesuai ISO 10816 / 20816</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyimpan data sesaat tanpa fitur tren historis untuk analisis kegagalan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pemantauan getaran dan diagnostik sistem pompa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemantauan getaran dan diagnostik sistem pompa melalui rangkaian materi: Pengukuran getaran RMS sesuai ISO 10816 / 20816, Identifikasi ketidakseimbangan, misalignment, dan kelonggaran, Deteksi frekuensi lolos bilah (BPF) dan resonansi pipa, Deteksi awal kavitasi dan aliran rendah dari spektrum, Penentuan ambang alarm, trip, dan jadwal CBM.</p>

  <details>
  <summary><h3>A. Pengukuran getaran RMS sesuai ISO 10816 / 20816</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengklasifikasikan keparahan getaran sistem pompa berdasarkan daya dan jenis pondasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan keparahan getaran sistem pompa berdasarkan daya dan jenis pondasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kecepatan getaran RMS (mm/s, 10–1.000 Hz) mengukur energi getaran total untuk skrining cepat kesehatan mesin.</li><li>Langkah analisis utama: tempelkan akselerometer secara tegak lurus pada rumah bantalan kaku (bukan di penutup kipas).</li><li>Titik kendali dan verifikasi: bandingkan terhadap zona ISO 20816-3/7 untuk pompa industri.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan getaran RMS (mm/s, 10–1.000 Hz) mengukur energi getaran total untuk skrining cepat kesehatan mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempelkan akselerometer secara tegak lurus pada rumah bantalan kaku (bukan di penutup kipas); 2. Ukur tiga arah (H, V, A) pada beban stabil; 3. Bandingkan terhadap zona ISO 20816-3/7 untuk pompa industri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa 30 kW berpondasi kaku menghasilkan getaran: H = $2{,}2$ mm/s, V = $1{,}9$ mm/s, A = $5{,}4$ mm/s. Arah mana yang dominan dan apa petunjuk awalnya? <em>Kunci singkat:</em> Arah aksial ($5{,}4$ mm/s) jauh dominan; periksa misalignment sudut poros atau masalah bantalan aksial.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan pondasi terisolasi pegas beton.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Logging data kontinu dan deteksi anomali sistem</em>, subbab ini menjadi fondasi langsung untuk <em>Identifikasi ketidakseimbangan, misalignment, dan kelonggaran</em>. <em>Sumber:</em> ISO 10816 / ISO 20816 (<em>Mechanical vibration — Evaluation of machine vibration</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur getaran dengan memegang sensor pakai tangan pada permukaan bergetar sehingga data tak berulang.</p>

  </details>

  <details>
  <summary><h3>B. Identifikasi ketidakseimbangan, misalignment, dan kelonggaran</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan frekuensi dominan dasar ($1\times, 2\times$, harmonisa) pada sistem pompa-motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan frekuensi dominan dasar ($1\times, 2\times$, harmonisa) pada sistem pompa-motor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Ketidakseimbangan (unbalance) dominan di $1\times$ rpm radial; misalignment di $2\times$ rpm dan aksial; kelonggaran pondasi memunculkan banyak harmonisa ($1\times, 2\times, 3\times, 4\times$).</li><li>Langkah analisis utama: rekam spektrum FFT kecepatan getaran saat kondisi operasi normal.</li><li>Titik kendali dan verifikasi: bandingkan amplitudo puncak $1\times$ dan $2\times$ sebelum memutuskan perbaikan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakseimbangan (unbalance) dominan di $1\times$ rpm radial; misalignment di $2\times$ rpm dan aksial; kelonggaran pondasi memunculkan banyak harmonisa ($1\times, 2\times, 3\times, 4\times$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam spektrum FFT kecepatan getaran saat kondisi operasi normal; 2. Tandai frekuensi putar poros ($f_0 = n/60$ Hz); 3. Bandingkan amplitudo puncak $1\times$ dan $2\times$ sebelum memutuskan perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa berputar $n=1.480$ rpm ($f_0=24{,}67$ Hz). Jika puncak spektrum FFT terkuat muncul pada $49{,}3$ Hz dan arah aksial tinggi, apa kemungkinan penyebab utama? <em>Kunci singkat:</em> $2\times$ rpm = ketidaksejajaran poros (misalignment).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem pemantauan getaran online permanen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran getaran RMS sesuai ISO 10816 / 20816</em>, subbab ini menjadi fondasi langsung untuk <em>Deteksi frekuensi lolos bilah (BPF) dan resonansi pipa</em>. <em>Sumber:</em> ISO 10816 / ISO 20816 (<em>Mechanical vibration — Evaluation of machine vibration</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim impeller ke bengkel balancing padahal getaran berasal dari baut pondasi longgar (soft foot).</p>

  </details>

  <details>
  <summary><h3>C. Deteksi frekuensi lolos bilah (BPF) dan resonansi pipa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali getaran hidraulik yang disebabkan interaksi bilah impeller dengan lidah volute.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali getaran hidraulik yang disebabkan interaksi bilah impeller dengan lidah volute.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Blade Pass Frequency $BPF = z_b \cdot (n/60)$ Hz dengan $z_b$ jumlah bilah impeller.</li><li>Langkah analisis utama: hitung nilai $BPF$ dari jumlah bilah impeller dan kecepatan motor.</li><li>Titik kendali dan verifikasi: atur skip frequency VFD atau tambah penyangga kaku pipa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Blade Pass Frequency $BPF = z_b \cdot (n/60)$ Hz dengan $z_b$ jumlah bilah impeller.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai $BPF$ dari jumlah bilah impeller dan kecepatan motor; 2. Jika pompa memakai VFD, periksa apakah resonansi pipa terjadi di satu pita rpm tertentu; 3. Atur skip frequency VFD atau tambah penyangga kaku pipa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Impeller memiliki $z_b=5$ bilah dan berputar pada $1.800$ rpm ($30$ Hz). Hitung nilai frekuensi lolos bilah $BPF$. <em>Kunci singkat:</em> $BPF = 5 \times 30 = 150$ Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis akustik elemen hingga casing volute.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Identifikasi ketidakseimbangan, misalignment, dan kelonggaran</em>, subbab ini menjadi fondasi langsung untuk <em>Deteksi awal kavitasi dan aliran rendah dari spektrum</em>. <em>Sumber:</em> ISO 10816 / ISO 20816 (<em>Mechanical vibration — Evaluation of machine vibration</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dengungan pipa tepat di 150 Hz berasal dari listrik 50 Hz padahal itu frekuensi $BPF$ hidraulik.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi awal kavitasi dan aliran rendah dari spektrum</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan lantai derau frekuensi tinggi (noise floor) untuk mendeteksi kavitasi lebih dini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan lantai derau frekuensi tinggi (noise floor) untuk mendeteksi kavitasi lebih dini.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kavitasi menghasilkan energi pita lebar acak (broadband noise floor) di rentang frekuensi tinggi (1–10 kHz), berbeda dari puncak tajam mekanik.</li><li>Langkah analisis utama: bandingkan lantai derau pita tinggi saat debit normal vs debit puncak.</li><li>Titik kendali dan verifikasi: perbaiki $NPSH_a$ sebelum terjadi bopeng impeller.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kavitasi menghasilkan energi pita lebar acak (broadband noise floor) di rentang frekuensi tinggi (1–10 kHz), berbeda dari puncak tajam mekanik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan lantai derau pita tinggi saat debit normal vs debit puncak; 2. Uji apakah penutupan sedikit katup buang menurunkan energi pita tinggi; 3. Perbaiki $NPSH_a$ sebelum terjadi bopeng impeller.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat level tangki turun, puncak $1\times$ rpm tetap stabil tetapi energi pita 2–8 kHz melonjak $4\times$. Apa kesimpulan diagnostiknya? <em>Kunci singkat:</em> Kavitasi sedang aktif meski belum menimbulkan kerusakan mekanik besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sensor ultrasonik airborne jarak jauh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Deteksi frekuensi lolos bilah (BPF) dan resonansi pipa</em>, subbab ini menjadi fondasi langsung untuk <em>Penentuan ambang alarm, trip, dan jadwal CBM</em>. <em>Sumber:</em> ISO 10816 / ISO 20816 (<em>Mechanical vibration — Evaluation of machine vibration</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau angka RMS pita rendah (10–1.000 Hz) sehingga gejala kavitasi awal terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan ambang alarm, trip, dan jadwal CBM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menetapkan aturan perawatan berbasis kondisi (Condition-Based Maintenance) yang terukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan aturan perawatan berbasis kondisi (Condition-Based Maintenance) yang terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pedoman praktis: Alarm $= 1{,}5$–$2\times$ baseline sehat (atau batas Zona C); Trip $= 2{,}5$–$3\times$ baseline (batas Zona D).</li><li>Langkah analisis utama: tetapkan nilai baseline setelah commissioning/alignment sempurna.</li><li>Titik kendali dan verifikasi: catat akar masalah setiap kali ada tindakan perbaikan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pedoman praktis: Alarm $= 1{,}5$–$2\times$ baseline sehat (atau batas Zona C); Trip $= 2{,}5$–$3\times$ baseline (batas Zona D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan nilai baseline setelah commissioning/alignment sempurna; 2. Program pengingat inspeksi jika tren naik konsisten 3 bulan berturut-turut; 3. Catat akar masalah setiap kali ada tindakan perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa memiliki baseline sehat $1{,}4$ mm/s dan batas Zona C $4{,}5$ mm/s. Tetapkan ambang alarm waspada ($2\times$ baseline) dan ambang investigasi lanjut. <em>Kunci singkat:</em> Alarm dini $2{,}8$ mm/s; investigasi mendesak di atas $4{,}5$ mm/s.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi perangkat lunak CMMS prediktif berbasis AI.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Deteksi awal kavitasi dan aliran rendah dari spektrum</em>, subbab ini menjadi fondasi langsung untuk <em>Perubahan faktor kekasaran pipa terhadap kurva sistem</em>. <em>Sumber:</em> ISO 10816 / ISO 20816 (<em>Mechanical vibration — Evaluation of machine vibration</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu angka alarm seragam untuk semua jenis pompa tanpa membedakan daya dan kekakuan pondasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengaruh keausan, kerak, dan umur pipa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengaruh keausan, kerak, dan umur pipa melalui rangkaian materi: Perubahan faktor kekasaran pipa terhadap kurva sistem, Degradasi kurva pompa akibat keausan wear ring dan impeller, Strategi pelapisan internal anti-kerak dan pembersihan, Pengelolaan pipa cabang mati (dead leg) dan udara terjebak, Kriteria keputusan: overhaul, trim, VFD, atau ganti pompa baru.</p>

  <details>
  <summary><h3>A. Perubahan faktor kekasaran pipa terhadap kurva sistem</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kenaikan kebutuhan head dan daya akibat kerak atau korosi pipa tua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan kebutuhan head dan daya akibat kerak atau korosi pipa tua.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Koefisien hambatan $k$ bertambah seiring menyempitnya diameter efektif $D_{\text{eff}}$ ($h_f \propto 1/D_{\text{eff}}^5$!).</li><li>Langkah analisis utama: bandingkan beda tekanan aktual per 100 m pipa terhadap data awal pipa baru.</li><li>Titik kendali dan verifikasi: bandingkan biaya pembersihan pipa (pigging/kimia) vs biaya listrik ekstra.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien hambatan $k$ bertambah seiring menyempitnya diameter efektif $D_{\text{eff}}$ ($h_f \propto 1/D_{\text{eff}}^5$!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan beda tekanan aktual per 100 m pipa terhadap data awal pipa baru; 2. Evaluasi dampak penyempitan tipis kerak terhadap daya pompa; 3. Bandingkan biaya pembersihan pipa (pigging/kimia) vs biaya listrik ekstra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerak setebal 5 mm menempel merata di dalam pipa DN100 (diameter awal 100 mm menjadi $D_{\text{eff}}=90$ mm). Hitung rasio kenaikan rugi gesek ($\propto (D_1/D_2)^5$). <em>Kunci singkat:</em> $(100/90)^5 \approx 1{,}69$ (rugi gesek melonjak $69\%$!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kimia pembersihan kerak kapur pipa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penentuan ambang alarm, trip, dan jadwal CBM</em>, subbab ini menjadi fondasi langsung untuk <em>Degradasi kurva pompa akibat keausan wear ring dan impeller</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti pompa ke daya lebih besar padahal akar masalahnya adalah penyempitan pipa oleh kerak.</p>

  </details>

  <details>
  <summary><h3>B. Degradasi kurva pompa akibat keausan wear ring dan impeller</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menurunkan kurva $H$–$Q$ aktual setelah bertahun-tahun operasi untuk evaluasi overhaul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan kurva $H$–$Q$ aktual setelah bertahun-tahun operasi untuk evaluasi overhaul.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Keausan celah internal menurunkan debit efektif pada head yang sama dan menggeser titik BEP ke kiri.</li><li>Langkah analisis utama: lakukan uji 3 titik debit-head-daya dan plot di atas kurva FAT asli.</li><li>Titik kendali dan verifikasi: tetapkan titik balik modal overhaul.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keausan celah internal menurunkan debit efektif pada head yang sama dan menggeser titik BEP ke kiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji 3 titik debit-head-daya dan plot di atas kurva FAT asli; 2. Hitung selisih efisiensi terhadap kondisi baru; 3. Tetapkan titik balik modal overhaul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Efisiensi pompa 45 kW turun dari $78\%$ (baru) menjadi $66\%$ (aus) pada operasi 7.000 jam/tahun (tarif Rp1.500/kWh). Hitung pemborosan listrik tahunan akibat keausan. <em>Kunci singkat:</em> Daya naik dari $45$ kW ke $45(78/66)\approx 53{,}18$ kW (rugi $8{,}18$ kW $\approx$ Rp85,9 juta/thn).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur pembubutan casing dan pemasangan wear ring baru (diulas di Buku 77).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perubahan faktor kekasaran pipa terhadap kurva sistem</em>, subbab ini menjadi fondasi langsung untuk <em>Strategi pelapisan internal anti-kerak dan pembersihan</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pompa yang sudah beroperasi 10 tahun masih memiliki efisiensi sama dengan brosur awal.</p>

  </details>

  <details>
  <summary><h3>C. Strategi pelapisan internal anti-kerak dan pembersihan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih kapan perbaikan hidrolik atau pelapisan epoksi menurunkan konsumsi listrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kapan perbaikan hidrolik atau pelapisan epoksi menurunkan konsumsi listrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pelapisan internal halus (coating) pada casing dan pipa menurunkan faktor gesek $f$ dan menghambat penempelan kerak.</li><li>Langkah analisis utama: evaluasi apakah penurunan efisiensi didominasi kekasaran casing atau kebocoran wear ring.</li><li>Titik kendali dan verifikasi: jadwalkan pembersihan saat shutdown tahunan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelapisan internal halus (coating) pada casing dan pipa menurunkan faktor gesek $f$ dan menghambat penempelan kerak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah penurunan efisiensi didominasi kekasaran casing atau kebocoran wear ring; 2. Hitung penghematan listrik tahunan dari peningkatan efisiensi $2$–$5\%$; 3. Jadwalkan pembersihan saat shutdown tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pelapisan internal casing pompa 100 kW menaikkan efisiensi dari $76\%$ ke $79\%$ selama 7.000 jam/tahun (tarif Rp1.500/kWh), hitung penghematan per tahun. <em>Kunci singkat:</em> Daya turun $3{,}8$ kW; hemat $\approx$ Rp39,9 juta/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup spesifikasi kimia cat epoksi tahan abrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Degradasi kurva pompa akibat keausan wear ring dan impeller</em>, subbab ini menjadi fondasi langsung untuk <em>Pengelolaan pipa cabang mati (dead leg) dan udara terjebak</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecat casing internal terlalu tebal sehingga mempersempit jalur aliran hidraulik impeller kecil.</p>

  </details>

  <details>
  <summary><h3>D. Pengelolaan pipa cabang mati (dead leg) dan udara terjebak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghilangkan rugi tak terduga dan risiko bakteri/korosi pada cabang pipa non-aktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghilangkan rugi tak terduga dan risiko bakteri/korosi pada cabang pipa non-aktif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kantong udara di titik tinggi mempersempit penampang aliran air efektif dan bertindak seperti katup pencekik tersembunyi.</li><li>Langkah analisis utama: petakan semua titik puncak (high point) pipa distribusi.</li><li>Titik kendali dan verifikasi: tutup dan pangkas dead leg yang tidak terpakai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kantong udara di titik tinggi mempersempit penampang aliran air efektif dan bertindak seperti katup pencekik tersembunyi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan semua titik puncak (high point) pipa distribusi; 2. Pasang katup pelepas udara otomatis (air vent valve) di titik tinggi utama; 3. Tutup dan pangkas dead leg yang tidak terpakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantong udara menutup $25\%$ luas penampang pipa di puncak bukit sehingga kecepatan air lokal naik $1{,}33\times$. Hitung rasio kenaikan head kecepatan lokal ($v^2$). <em>Kunci singkat:</em> $1{,}33^2 \approx 1{,}78\times$ lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem pencegahan korosi katodik pipa tanah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Strategi pelapisan internal anti-kerak dan pembersihan</em>, subbab ini menjadi fondasi langsung untuk <em>Kriteria keputusan: overhaul, trim, VFD, atau ganti pompa baru</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suara gemericik udara di titik puncak pipa saat commissioning.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria keputusan: overhaul, trim, VFD, atau ganti pompa baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun pohon keputusan ekonomi untuk memaksimalkan nilai dari aset pompa tua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pohon keputusan ekonomi untuk memaksimalkan nilai dari aset pompa tua.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pompa tua yang masih di dalam POR cukup di-overhaul; pompa oversized permanen cocok di-trim/VFD; pompa jauh di luar kelas efisiensi diganti baru.</li><li>Langkah analisis utama: bandingkan titik operasi aktual terhadap $Q_{\text{BEP}}$ saat ini.</li><li>Titik kendali dan verifikasi: pilih opsi dengan LCC terendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pompa tua yang masih di dalam POR cukup di-overhaul; pompa oversized permanen cocok di-trim/VFD; pompa jauh di luar kelas efisiensi diganti baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan titik operasi aktual terhadap $Q_{\text{BEP}}$ saat ini; 2. Hitung biaya overhaul + listrik ekstra 5 tahun vs beli pompa baru efisiensi tinggi; 3. Pilih opsi dengan LCC terendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya overhaul pompa lama Rp30.000.000 tetapi tetap boros Rp40.000.000/thn dibanding pompa baru tepat ukuran seharga Rp75.000.000. Hitung selisih payback membeli baru vs overhaul. <em>Kunci singkat:</em> Selisih investasi Rp45.000.000 balik modal dalam $45/40 = 1{,}125$ tahun (~13,5 bulan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup studi revamping lintas mesin pabrik penuh yang dibahas pada Buku 82.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengelolaan pipa cabang mati (dead leg) dan udara terjebak</em>, subbab ini menjadi fondasi langsung untuk <em>Pompa booster bertingkat untuk gedung tinggi</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memperbaiki pompa lama yang sudah salah ukuran sejak awal proyek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sistem booster dan jaringan distribusi bertingkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem booster dan jaringan distribusi bertingkat melalui rangkaian materi: Pompa booster bertingkat untuk gedung tinggi, Sizing tangki hidrofor (pressure tank) untuk cegah cycling, Pengendalian tekanan konstan VFD pada jaringan booster, Evaluasi rugi gesek jaringan cincin (ring main) vs bercabang, Penyeimbangan aliran (balancing) antar-cabang paralel.</p>

  <details>
  <summary><h3>A. Pompa booster bertingkat untuk gedung tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membagi zona tekanan agar lantai bawah tidak menerima tekanan berlebih di atas rating pipa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi zona tekanan agar lantai bawah tidak menerima tekanan berlebih di atas rating pipa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Batas tekanan kerja nyaman keran/pipa umumnya $4$–$6$ bar; gedung $>12$–$15$ lantai dibagi menjadi beberapa zona tekanan (PRV atau booster terpisah).</li><li>Langkah analisis utama: hitung tekanan statis tiap lantai ($\sim 0{,}1$ bar per meter elevasi).</li><li>Titik kendali dan verifikasi: verifikasi kebutuhan tangki penekan (pressure vessel) per zona.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas tekanan kerja nyaman keran/pipa umumnya $4$–$6$ bar; gedung $>12$–$15$ lantai dibagi menjadi beberapa zona tekanan (PRV atau booster terpisah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tekanan statis tiap lantai ($\sim 0{,}1$ bar per meter elevasi); 2. Bagi zona agar perbedaan tekanan lantai terbawah dan teratas tetap aman; 3. Verifikasi kebutuhan tangki penekan (pressure vessel) per zona.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gedung setinggi $60$ m (tekanan statis dasar $5{,}9$ bar) ditambah tekanan layanan atap $2{,}0$ bar menghasilkan tekanan lantai dasar berapa? <em>Kunci singkat:</em> $7{,}9$ bar (melebihi batas nyaman 5–6 bar; perlu zonasi atau PRV).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar desain plambing air minum gedung SNI penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kriteria keputusan: overhaul, trim, VFD, atau ganti pompa baru</em>, subbab ini menjadi fondasi langsung untuk <em>Sizing tangki hidrofor (pressure tank) untuk cegah cycling</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu stasiun booster raksasa untuk gedung tinggi tanpa pembagian zona sehingga kran lantai bawah sering bocor.</p>

  </details>

  <details>
  <summary><h3>B. Sizing tangki hidrofor (pressure tank) untuk cegah cycling</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung volume tangki membran agar pompa booster tidak start-stop terlalu sering.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume tangki membran agar pompa booster tidak start-stop terlalu sering.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Volume berguna air $V_u$ ditentukan dari batas tekanan cut-in $P_{\text{on}}$ dan cut-out $P_{\text{off}}$ memakai hukum Boyle ($P V = \text{konstan}$).</li><li>Langkah analisis utama: tetapkan tekanan minimum cut-in $P_{\text{on}}$ dan maksimum cut-out $P_{\text{off}}$ (absolut).</li><li>Titik kendali dan verifikasi: tentukan volume total tangki $V_{\text{tot}} = V_u / (1 - P_{\text{on}}/P_{\text{off}})$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Volume berguna air $V_u$ ditentukan dari batas tekanan cut-in $P_{\text{on}}$ dan cut-out $P_{\text{off}}$ memakai hukum Boyle ($P V = \text{konstan}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan tekanan minimum cut-in $P_{\text{on}}$ dan maksimum cut-out $P_{\text{off}}$ (absolut); 2. Hitung volume air berguna $V_u = \frac{Q_p}{4 N_{\text{max}}}$ (dengan $N_{\text{max}}$ start/jam); 3. Tentukan volume total tangki $V_{\text{tot}} = V_u / (1 - P_{\text{on}}/P_{\text{off}})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa booster $Q_p=6\ \text{m}^3/\text{jam}$ ($100$ L/menit), batas $N_{\text{max}}=10$ start/jam, $P_{\text{on}}=3$ bar abs, $P_{\text{off}}=4$ bar abs. Hitung $V_u$ dan volume total tangki. <em>Kunci singkat:</em> $V_u=150$ L; $V_{\text{tot}}=150 / (1 - 0{,}75) = 600$ L.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan sistem pemadam kebakaran sprinkler gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pompa booster bertingkat untuk gedung tinggi</em>, subbab ini menjadi fondasi langsung untuk <em>Pengendalian tekanan konstan VFD pada jaringan booster</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tangki hidrofor 24 L terlalu kecil untuk pompa besar sehingga motor terbakar akibat start-stop berulang.</p>

  </details>

  <details>
  <summary><h3>C. Pengendalian tekanan konstan VFD pada jaringan booster</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga tekanan header tetap rata meski jumlah keran/mesin yang dibuka berubah-ubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga tekanan header tetap rata meski jumlah keran/mesin yang dibuka berubah-ubah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Sensor tekanan 4–20 mA mengirim umpan balik ke loop PID VFD; mode sleep mematikan pompa saat pemakaian nol.</li><li>Langkah analisis utama: atur setpoint tekanan sedikit di atas kebutuhan titik terjauh pada beban puncak.</li><li>Titik kendali dan verifikasi: uji transisi mode sleep agar tak terjadi hunting.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor tekanan 4–20 mA mengirim umpan balik ke loop PID VFD; mode sleep mematikan pompa saat pemakaian nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur setpoint tekanan sedikit di atas kebutuhan titik terjauh pada beban puncak; 2. Aktifkan kompensasi rugi gesek (flow compensation) bila pipa panjang; 3. Uji transisi mode sleep agar tak terjadi hunting.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila pompa booster VFD berjalan pada $35$ Hz saat aliran nol hanya menahan tekanan statis karena mode sleep dimatikan, apa dampaknya? <em>Kunci singkat:</em> Air dalam casing memanas terus (bisa merusak seal) dan listrik terbuang percuma sepanjang malam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman internal drive VFD.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sizing tangki hidrofor (pressure tank) untuk cegah cycling</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi rugi gesek jaringan cincin (ring main) vs bercabang</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan fitur sleep dan membiarkan pompa booster berputar melawan katup tertutup saat malam hari.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi rugi gesek jaringan cincin (ring main) vs bercabang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan keandalan suplai dan penurunan tekanan antara topologi pohon dan cincin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keandalan suplai dan penurunan tekanan antara topologi pohon dan cincin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Jaringan cincin (loop) membagi aliran ke dua arah sehingga kecepatan turun setengah dan rugi tekanan turun drastis sekaligus memberi redundansi saat perbaikan.</li><li>Langkah analisis utama: identifikasi beban kritis yang tak boleh terputus saat satu segmen pipa diperbaiki.</li><li>Titik kendali dan verifikasi: verifikasi jatuh tekan pada skenario satu segmen tertutup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jaringan cincin (loop) membagi aliran ke dua arah sehingga kecepatan turun setengah dan rugi tekanan turun drastis sekaligus memberi redundansi saat perbaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi beban kritis yang tak boleh terputus saat satu segmen pipa diperbaiki; 2. Pasang katup isolasi di tiap simpul cincin; 3. Verifikasi jatuh tekan pada skenario satu segmen tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu jalur pipa cabang dibagi rata menjadi dua jalur cincin identik (debit masing-masing $0{,}5\,Q$), hitung rasio penurunan rugi gesek ($\propto Q^2$). <em>Kunci singkat:</em> $0{,}5^2 = 0{,}25$ (rugi gesek turun $75\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan simulasi jaringan kota EPANET penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengendalian tekanan konstan VFD pada jaringan booster</em>, subbab ini menjadi fondasi langsung untuk <em>Penyeimbangan aliran (balancing) antar-cabang paralel</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang jaringan cincin tanpa katup isolasi yang memadai sehingga seluruh pabrik tetap harus dimatikan saat bocor.</p>

  </details>

  <details>
  <summary><h3>E. Penyeimbangan aliran (balancing) antar-cabang paralel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah cabang terdekat memonopoli aliran sementara cabang terjauh kekurangan debit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah cabang terdekat memonopoli aliran sementara cabang terjauh kekurangan debit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Air selalu memilih jalur berhambatan terkecil sehingga cabang dekat sering mengalami over-flow jika tidak diseimbangkan.</li><li>Langkah analisis utama: hitung rugi tekanan tiap cabang hingga header balik.</li><li>Titik kendali dan verifikasi: setel aliran dari cabang terjauh ke cabang terdekat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Air selalu memilih jalur berhambatan terkecil sehingga cabang dekat sering mengalami over-flow jika tidak diseimbangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rugi tekanan tiap cabang hingga header balik; 2. Pasang katup penyeimbang (balancing valve) pada cabang bertekanan berlebih; 3. Setel aliran dari cabang terjauh ke cabang terdekat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem pendingin memiliki 3 mesin identik paralel. Mesin 1 (terdekat) mendapat $140\%$ debit sementara Mesin 3 (terjauh) hanya $60\%$. Dampak apa yang segera terjadi? <em>Kunci singkat:</em> Mesin 3 overheat karena kekurangan aliran sementara daya pompa terbuang oleh over-flow di Mesin 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan katup penyeimbang otomatis independen tekanan (PICV) HVAC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi rugi gesek jaringan cincin (ring main) vs bercabang</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus kavitasi kronis pada pompa menara pendingin</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan ukuran pompa utama untuk menolong Mesin 3 alih-alih menyeimbangkan katup cabang Mesin 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Forensik kesalahan desain sistem pemompaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Forensik kesalahan desain sistem pemompaan melalui rangkaian materi: Forensik kasus kavitasi kronis pada pompa menara pendingin, Forensik kasus pipa pecah akibat henti listrik mendadak, Forensik kasus dua pompa paralel saling berebut aliran, Forensik kasus tagihan listrik membengkak akibat oversizing, Forensik kasus osilasi tekanan (hunting) pada kontrol VFD.</p>

  <details>
  <summary><h3>A. Forensik kasus kavitasi kronis pada pompa menara pendingin</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melacak interaksi suhu musiman, strainer tersumbat, dan posisi siku hisap sebagai akar masalah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak interaksi suhu musiman, strainer tersumbat, dan posisi siku hisap sebagai akar masalah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kerusakan sistemik jarang disebabkan satu faktor tunggal, melainkan gabungan beberapa margin kecil yang habis bersamaan.</li><li>Langkah analisis utama: audit level air bak saat beban panas puncak.</li><li>Titik kendali dan verifikasi: hitung ulang $NPSH_a$ kondisi terburuk.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerusakan sistemik jarang disebabkan satu faktor tunggal, melainkan gabungan beberapa margin kecil yang habis bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit level air bak saat beban panas puncak; 2. Ukur $\Delta P$ strainer dan cek apakah ada siku tepat di mulut hisap; 3. Hitung ulang $NPSH_a$ kondisi terburuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa menara pendingin kehilangan margin $NPSH_a$ sebesar $1{,}8$ m (suhu naik) + $1{,}5$ m (strainer kotor) + $0{,}7$ m (siku tajam). Berapa total kehilangan margin dibanding kondisi desain bersih? <em>Kunci singkat:</em> Total kehilangan $4{,}0$ m (cukup memicu kavitasi parah).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan dasar $NPSH_3$ pada Buku 77.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penyeimbangan aliran (balancing) antar-cabang paralel</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus pipa pecah akibat henti listrik mendadak</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kualitas material impeller pabrik padahal ketiga faktor instalasi di atas saling menumpuk.</p>

  </details>

  <details>
  <summary><h3>B. Forensik kasus pipa pecah akibat henti listrik mendadak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menganalisis kronologi lonjakan tekanan positif dan vakum pemisahan kolom pada jalur naik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis kronologi lonjakan tekanan positif dan vakum pemisahan kolom pada jalur naik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Jejak pecahnya pipa di lembah bawah disertai remuknya pipa tipis di puncak atas adalah tanda klasik water hammer + column separation.</li><li>Langkah analisis utama: rekonstruksi profil elevasi pipa dan titik katup check.</li><li>Titik kendali dan verifikasi: terapkan rumus Joukowsky untuk memperkirakan tekanan puncak kejadian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jejak pecahnya pipa di lembah bawah disertai remuknya pipa tipis di puncak atas adalah tanda klasik water hammer + column separation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekonstruksi profil elevasi pipa dan titik katup check; 2. Cek apakah swing check valve membanting terlambat; 3. Terapkan rumus Joukowsky untuk memperkirakan tekanan puncak kejadian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat listrik padam, pipa DN200 air ($a=1.100$ m/s) berhenti dari $v=2{,}5$ m/s. Hitung estimasi lonjakan tekanan Joukowsky yang memecahkan flens PN16 ($16$ bar). <em>Kunci singkat:</em> $\Delta P = 1.000 \times 1.100 \times 2{,}5 = 27{,}5$ bar (jauh melampaui rating PN16).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup investigasi klaim asuransi kegagalan struktur.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus kavitasi kronis pada pompa menara pendingin</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus dua pompa paralel saling berebut aliran</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbaiki pipa pecah memakai dinding pipa sama tanpa memasang non-slam check valve atau surge vessel.</p>

  </details>

  <details>
  <summary><h3>C. Forensik kasus dua pompa paralel saling berebut aliran</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendiagnosis penurunan debit total dan panas berlebih saat dua pompa tak identik digabung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis penurunan debit total dan panas berlebih saat dua pompa tak identik digabung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Perbedaan kecil diameter impeller atau keausan satu pompa cukup membuat pompa yang lebih lemah terdesak di bawah MCSF.</li><li>Langkah analisis utama: ukur tekanan buang dan arus masing-masing pompa saat berjalan tunggal vs paralel.</li><li>Titik kendali dan verifikasi: plot kedua kurva terukur secara terpisah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan kecil diameter impeller atau keausan satu pompa cukup membuat pompa yang lebih lemah terdesak di bawah MCSF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur tekanan buang dan arus masing-masing pompa saat berjalan tunggal vs paralel; 2. Cek apakah salah satu pompa bersuhu casing jauh lebih panas; 3. Plot kedua kurva terukur secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa A (baru, shutoff 52 m) dan Pompa B (aus, shutoff 44 m) dijalankan paralel pada header 46 m. Berapa aliran efektif Pompa B dan risiko yang dihadapinya? <em>Kunci singkat:</em> Aliran $0\ \text{m}^3/\text{jam}$ (terkunci check valve); air di dalam casing cepat mendidih.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan kontrol sekuensi otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus pipa pecah akibat henti listrik mendadak</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus tagihan listrik membengkak akibat oversizing</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan kedua pompa bersamaan secara permanen hanya karena panel memiliki sakelar 'Paralel'.</p>

  </details>

  <details>
  <summary><h3>D. Forensik kasus tagihan listrik membengkak akibat oversizing</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguantifikasi kerugian bertahun-tahun dari katup pencekik yang tertutup 60% permanen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguantifikasi kerugian bertahun-tahun dari katup pencekik yang tertutup 60% permanen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Oversizing berlapis membuat daya input hampir selalu berada di dekat nilai puncak meski aliran hanya sebagian kecil.</li><li>Langkah analisis utama: ukur $\Delta P$ melintasi katup kontrol utama selama operasi puncak.</li><li>Titik kendali dan verifikasi: ajukan proposal trim impeller atau VFD dengan payback jelas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Oversizing berlapis membuat daya input hampir selalu berada di dekat nilai puncak meski aliran hanya sebagian kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur $\Delta P$ melintasi katup kontrol utama selama operasi puncak; 2. Hitung kW dan rupiah yang terbuang tiap tahun; 3. Ajukan proposal trim impeller atau VFD dengan payback jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Katup kontrol menahan jatuh tekan $2{,}5$ bar secara permanen pada debit $100\ \text{m}^3/\text{jam}$ ($\eta_p=0{,}70$) selama 8.000 jam/tahun (tarif Rp1.500/kWh). Hitung kerugian listrik tahunan. <em>Kunci singkat:</em> $P_{\text{rugi}}=(0{,}0278\times 250.000)/0{,}70\approx 9{,}92$ kW; rugi Rp119 juta/thn.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit energi ISO 50001 fasilitas menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus dua pompa paralel saling berebut aliran</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus osilasi tekanan (hunting) pada kontrol VFD</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap katup yang tercekik 60% adalah hal wajar demi 'cadangan tekanan'.</p>

  </details>

  <details>
  <summary><h3>E. Forensik kasus osilasi tekanan (hunting) pada kontrol VFD</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengurai penyebab pompa berayun naik-turun terus akibat interaksi PID, sensor, dan check valve.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurai penyebab pompa berayun naik-turun terus akibat interaksi PID, sensor, dan check valve.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Hunting terjadi bila gain integral PID terlalu agresif, lokasi sensor salah, atau kurva pompa datar/drooping.</li><li>Langkah analisis utama: rekam tren tekanan dan frekuensi VFD pada interval 1 detik.</li><li>Titik kendali dan verifikasi: perpanjang waktu integral PID dan periksa jarak sensor ke pompa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hunting terjadi bila gain integral PID terlalu agresif, lokasi sensor salah, atau kurva pompa datar/drooping.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam tren tekanan dan frekuensi VFD pada interval 1 detik; 2. Cek apakah frekuensi berayun di sekitar titik puncak kurva drooping; 3. Perpanjang waktu integral PID dan periksa jarak sensor ke pompa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor tekanan PID diletakkan tepat di antara pompa dan katup kontrol yang sebagian tertutup. Mengapa kontrol VFD menjadi tidak stabil saat katup bergerak? <em>Kunci singkat:</em> Sensor tidak membaca tekanan proses hilir yang sebenarnya sehingga terjadi umpan balik salah dan osilasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis loop kontrol ruang keadaan MIMO.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus tagihan listrik membengkak akibat oversizing</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan mencari titik operasi dari tabel kurva pompa & sistem</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempersempit rentang waktu ramp VFD saat terjadi hunting sehingga justru memperparah pukulan air.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan analisis kurva dan payback terhitung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan analisis kurva dan payback terhitung melalui rangkaian materi: Latihan mencari titik operasi dari tabel kurva pompa & sistem, Latihan membandingkan daya throttling vs VFD pada satu titik, Latihan menghitung penghematan tahunan dari histogram beban, Latihan menghitung lonjakan water hammer dan waktu tutup aman, Latihan evaluasi titik operasi pompa paralel.</p>

  <details>
  <summary><h3>A. Latihan mencari titik operasi dari tabel kurva pompa & sistem</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memecahkan perpotongan dua kurva kuadratik secara aljabar maupun grafis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecahkan perpotongan dua kurva kuadratik secara aljabar maupun grafis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Gunakan bentuk $H_p = A - B Q^2$ dan $H_s = H_{\text{st}} + k Q^2$ sehingga $Q_{\text{op}} = \sqrt{\frac{A - H_{\text{st}}}{B + k}}$.</li><li>Langkah analisis utama: cocokkan koefisien $A, B$ dari dua titik kurva pompa.</li><li>Titik kendali dan verifikasi: selesaikan $Q_{\text{op}}$ dan $H_{\text{op}}$ lalu cek efisiensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan bentuk $H_p = A - B Q^2$ dan $H_s = H_{\text{st}} + k Q^2$ sehingga $Q_{\text{op}} = \sqrt{\frac{A - H_{\text{st}}}{B + k}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan koefisien $A, B$ dari dua titik kurva pompa; 2. Hitung $k$ dari rugi pipa desain; 3. Selesaikan $Q_{\text{op}}$ dan $H_{\text{op}}$ lalu cek efisiensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa: $H_p = 60 - 0{,}002\,Q^2$; Sistem: $H_s = 15 + 0{,}001\,Q^2$ ($Q$ dalam $\text{m}^3/\text{jam}$). Hitung titik operasi $(Q_{\text{op}}, H_{\text{op}})$. <em>Kunci singkat:</em> $Q_{\text{op}}=\sqrt{45/0{,}003}\approx 122{,}5\ \text{m}^3/\text{jam}$; $H_{\text{op}}=30{,}0$ m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup regresi polinomial kubik penuh perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus osilasi tekanan (hunting) pada kontrol VFD</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan membandingkan daya throttling vs VFD pada satu titik</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan konstanta $B$ dan $k$ dengan tanda terbalik sehingga hasil debit tidak masuk akal.</p>

  </details>

  <details>
  <summary><h3>B. Latihan membandingkan daya throttling vs VFD pada satu titik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung rasio penghematan daya bersih termasuk efisiensi VFD 97%.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio penghematan daya bersih termasuk efisiensi VFD 97%.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Bandingkan $P_{\text{throttle}} = \frac{\rho g Q H_p(Q)}{\eta_p}$ terhadap $P_{\text{VFD}} = \frac{\rho g Q H_s(Q)}{\eta_p' \cdot 0{,}97}$.</li><li>Langkah analisis utama: ambil debit target $Q$ yang diturunkan.</li><li>Titik kendali dan verifikasi: hitung penghematan kW bersih setelah rugi inverter $3\%$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan $P_{\text{throttle}} = \frac{\rho g Q H_p(Q)}{\eta_p}$ terhadap $P_{\text{VFD}} = \frac{\rho g Q H_s(Q)}{\eta_p' \cdot 0{,}97}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil debit target $Q$ yang diturunkan; 2. Baca $H_p(Q)$ (throttle) dan $H_s(Q)$ (VFD); 3. Hitung penghematan kW bersih setelah rugi inverter $3\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $Q=0{,}02\ \text{m}^3/\text{s}$, $H_p=50$ m ($\eta=0{,}70$ throttle) dibanding $H_s=26$ m ($\eta'=0{,}76$, VFD $\eta=0{,}97$). Hitung daya input keduanya. <em>Kunci singkat:</em> Throttle $14{,}01$ kW; VFD $6{,}92$ kW (hemat $7{,}09$ kW atau $50{,}6\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan variasi efisiensi motor di kecepatan sangat rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan mencari titik operasi dari tabel kurva pompa & sistem</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan menghitung penghematan tahunan dari histogram beban</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan efisiensi pompa pada kondisi VFD sama rendahnya dengan kondisi throttling.</p>

  </details>

  <details>
  <summary><h3>C. Latihan menghitung penghematan tahunan dari histogram beban</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjumlahkan penghematan energi lintas tiga blok waktu operasi tahunan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan penghematan energi lintas tiga blok waktu operasi tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $\Delta E_{\text{thn}} = \sum_{i} (P_{\text{base},i} - P_{\text{VFD},i}) \cdot t_i$ (kWh).</li><li>Langkah analisis utama: susun tabel blok jam kerja per tahun.</li><li>Titik kendali dan verifikasi: kalikan total kWh dengan tarif listrik rata-rata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E_{\text{thn}} = \sum_{i} (P_{\text{base},i} - P_{\text{VFD},i}) \cdot t_i$ (kWh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel blok jam kerja per tahun; 2. Hitung $\Delta P_i \times t_i$ per blok; 3. Kalikan total kWh dengan tarif listrik rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga blok tahunan: 2.000 jam ($\Delta P=0$ kW), 4.000 jam ($\Delta P=7$ kW), 2.000 jam ($\Delta P=10$ kW). Hitung penghematan kWh dan biaya pada Rp1.500/kWh. <em>Kunci singkat:</em> $48.000$ kWh/thn; Rp72.000.000/thn.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tarif listrik waktu pakai (LWBP/WBP) bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan membandingkan daya throttling vs VFD pada satu titik</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan menghitung lonjakan water hammer dan waktu tutup aman</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan penghematan beban terendah dengan seluruh 8.760 jam setahun.</p>

  </details>

  <details>
  <summary><h3>D. Latihan menghitung lonjakan water hammer dan waktu tutup aman</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan persamaan Joukowsky untuk mengevaluasi rating pipa dan durasi tutup katup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan persamaan Joukowsky untuk mengevaluasi rating pipa dan durasi tutup katup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: $\Delta P = \rho a v$; waktu kritis $t_c = 2 L / a$; batas waktu tutup pendekatan $t_v \ge t_c \cdot (\Delta P / \Delta P_{\text{izin}})$.</li><li>Langkah analisis utama: hitung $t_c$ dan $\Delta P$ penuh.</li><li>Titik kendali dan verifikasi: hitung waktu tutup minimum katup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta P = \rho a v$; waktu kritis $t_c = 2 L / a$; batas waktu tutup pendekatan $t_v \ge t_c \cdot (\Delta P / \Delta P_{\text{izin}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $t_c$ dan $\Delta P$ penuh; 2. Tentukan sisa margin tekanan pipa ($\Delta P_{\text{izin}} = P_{\text{rating}} - P_{\text{kerja}}$); 3. Hitung waktu tutup minimum katup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa PN10 ($P_{\text{kerja}}=4$ bar, $\Delta P_{\text{izin}}=6$ bar) sepanjang $L=450$ m ($a=1.000$ m/s, $v=1{,}8$ m/s). Hitung $\Delta P$ penuh dan $t_v$ minimum. <em>Kunci singkat:</em> $t_c=0{,}9$ s; $\Delta P=18$ bar; $t_v \ge 0{,}9\times(18/6)=2{,}7$ s (pilih minimal 6 s untuk aman).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi elemen elastisitas dinding pipa HDPE kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan menghitung penghematan tahunan dari histogram beban</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan evaluasi titik operasi pompa paralel</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $t_v$ tepat di batas kritis tanpa margin keamanan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan evaluasi titik operasi pompa paralel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan laju alir baru saat pompa kedua identik dinyalakan pada sistem berhead gesek.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan laju alir baru saat pompa kedua identik dinyalakan pada sistem berhead gesek.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Untuk pompa $H = A - B Q^2$, dua pompa identik paralel memiliki persamaan $H = A - (B/4) Q_{\text{tot}}^2$.</li><li>Langkah analisis utama: ganti koefisien $B$ dengan $B/4$ untuk kurva gabungan paralel.</li><li>Titik kendali dan verifikasi: bandingkan hasil terhadap $2 \times Q_{\text{tunggal}}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pompa $H = A - B Q^2$, dua pompa identik paralel memiliki persamaan $H = A - (B/4) Q_{\text{tot}}^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti koefisien $B$ dengan $B/4$ untuk kurva gabungan paralel; 2. Selesaikan perpotongan dengan kurva sistem $H_s = H_{\text{st}} + k Q_{\text{tot}}^2$; 3. Bandingkan hasil terhadap $2 \times Q_{\text{tunggal}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa tunggal: $H_p = 50 - 0{,}002\,Q^2$; Sistem: $H_s = 20 + 0{,}001\,Q^2$ ($Q_{\text{tunggal}}=100\ \text{m}^3/\text{jam}$). Hitung $Q_{\text{tot}}$ saat dua pompa paralel aktif. <em>Kunci singkat:</em> $0{,}0015\,Q_{\text{tot}}^2=30 \Rightarrow Q_{\text{tot}}\approx 141{,}4\ \text{m}^3/\text{jam}$ (hanya naik $41{,}4\%$, bukan $100\%$!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tiga pompa paralel tak identik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan menghitung lonjakan water hammer dan waktu tutup aman</em>, subbab ini menjadi fondasi langsung untuk <em>Pengumpulan data baseline loop air dingin (CHW)</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan debit tunggal dengan dua saat merencanakan tambahan pompa kedua.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kajian kasus retrofit VFD sistem chiller tertutup</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus retrofit VFD sistem chiller tertutup melalui rangkaian materi: Pengumpulan data baseline loop air dingin (CHW), Konversi katup 3-arah menjadi 2-arah dan sensor $\Delta P$, Pengujian keseimbangan energi dan verifikasi kWh pasca-retrofit, Evaluasi penurunan suara, keausan katup, dan umur seal, Dokumentasi SOP operasi dan batas frekuensi aman.</p>

  <details>
  <summary><h3>A. Pengumpulan data baseline loop air dingin (CHW)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan profil beban pendinginan siang-malam gedung atau pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan profil beban pendinginan siang-malam gedung atau pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Loop air dingin tertutup memiliki $H_{\text{statis}} = 0$, sehingga sangat cocok untuk retrofit VFD berhemat tinggi.</li><li>Langkah analisis utama: rekam debit, tekanan diferensial ($\Delta P$), dan daya kW pompa selama 7 hari kerja penuh.</li><li>Titik kendali dan verifikasi: evaluasi peluang penurunan kecepatan pada malam hari dan akhir pekan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Loop air dingin tertutup memiliki $H_{\text{statis}} = 0$, sehingga sangat cocok untuk retrofit VFD berhemat tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam debit, tekanan diferensial ($\Delta P$), dan daya kW pompa selama 7 hari kerja penuh; 2. Catat bukaan katup kontrol 2-arah AHU; 3. Evaluasi peluang penurunan kecepatan pada malam hari dan akhir pekan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa CHW 45 kW (loop tertutup) melayani gedung yang beban pendinginannya turun ke $65\%$ selama 60% waktu. Hitung proyeksi daya ideal ($0{,}65^3$). <em>Kunci singkat:</em> Daya turun mendekati $45 \times 0{,}275 \approx 12{,}4$ kW (hemat $>70\%$ pada jam beban ringan!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi setelan suhu chiller yang dibahas pada cabang Refrigerasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan evaluasi titik operasi pompa paralel</em>, subbab ini menjadi fondasi langsung untuk <em>Konversi katup 3-arah menjadi 2-arah dan sensor $\Delta P$</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan katup 3-arah yang selalu mempertahankan aliran penuh sebelum memasang VFD.</p>

  </details>

  <details>
  <summary><h3>B. Konversi katup 3-arah menjadi 2-arah dan sensor $\Delta P$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan loop variabel aliran benar-benar mengurangi debit saat beban ruang turun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan loop variabel aliran benar-benar mengurangi debit saat beban ruang turun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Katup 3-arah tetap memutar air melewati jalur bypass sehingga VFD tidak merasakan penurunan kebutuhan aliran.</li><li>Langkah analisis utama: ganti atau tutup jalur bypass katup 3-arah menjadi 2-arah.</li><li>Titik kendali dan verifikasi: pastikan ada minimal satu katup bypass diferensial untuk aliran minimum chiller.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Katup 3-arah tetap memutar air melewati jalur bypass sehingga VFD tidak merasakan penurunan kebutuhan aliran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti atau tutup jalur bypass katup 3-arah menjadi 2-arah; 2. Pasang sensor tekanan diferensial ($\Delta P$) di sekitar $2/3$ hingga ujung terjauh jaringan AHU; 3. Pastikan ada minimal satu katup bypass diferensial untuk aliran minimum chiller.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa sensor $\Delta P$ pengendali VFD tidak boleh diletakkan tepat di sebelah flens pompa ruang mesin? <em>Kunci singkat:</em> Agar pompa otomatis mengompensasi rugi gesek pipa menuju lantai/cabang terjauh saat beban naik dan menurunkan tekanan saat beban turun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman perangkat lunak BMS gedung penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengumpulan data baseline loop air dingin (CHW)</em>, subbab ini menjadi fondasi langsung untuk <em>Pengujian keseimbangan energi dan verifikasi kWh pasca-retrofit</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh VFD pada sistem katup 3-arah tanpa mengubah jalur bypass sehingga penghematan nyaris nol.</p>

  </details>

  <details>
  <summary><h3>C. Pengujian keseimbangan energi dan verifikasi kWh pasca-retrofit</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memvalidasi penghematan nyata melalui perbandingan data power analyzer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi penghematan nyata melalui perbandingan data power analyzer.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Verifikasi M&V (Measurement & Verification) membandingkan kWh sebelum dan sesudah retrofit yang dinormalisasi terhadap beban pendinginan.</li><li>Langkah analisis utama: ukur daya total di masukan VFD pada profil beban representatif.</li><li>Titik kendali dan verifikasi: dokumentasikan perubahan kenyamanan suhu ruang dan kebisingan pipa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi M&V (Measurement & Verification) membandingkan kWh sebelum dan sesudah retrofit yang dinormalisasi terhadap beban pendinginan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur daya total di masukan VFD pada profil beban representatif; 2. Bandingkan dengan baseline throttling; 3. Dokumentasikan perubahan kenyamanan suhu ruang dan kebisingan pipa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah retrofit, konsumsi pompa turun dari $240.000$ kWh/thn menjadi $115.000$ kWh/thn (tarif Rp1.500/kWh). Jika CAPEX total Rp110.000.000, hitung penghematan dan payback aktual. <em>Kunci singkat:</em> Hemat $125.000$ kWh/thn (Rp187,5 juta/thn); $PB \approx 0{,}59$ tahun (~7 bulan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur verifikasi sertifikasi bangunan hijau.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konversi katup 3-arah menjadi 2-arah dan sensor $\Delta P$</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi penurunan suara, keausan katup, dan umur seal</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan tagihan musim hujan pasca-retrofit dengan musim panas pra-retrofit tanpa normalisasi beban.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi penurunan suara, keausan katup, dan umur seal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguantifikasi manfaat non-energi dari penurunan tekanan sistem berlebih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguantifikasi manfaat non-energi dari penurunan tekanan sistem berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kecepatan VFD lebih rendah menekan gaya radial impeller, getaran pipa, kebisingan katup, dan keausan seal mekanik.</li><li>Langkah analisis utama: catat getaran RMS pompa sebelum dan sesudah retrofit.</li><li>Titik kendali dan verifikasi: lacak penurunan frekuensi penggantian seal selama 2 tahun.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan VFD lebih rendah menekan gaya radial impeller, getaran pipa, kebisingan katup, dan keausan seal mekanik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat getaran RMS pompa sebelum dan sesudah retrofit; 2. Bandingkan tingkat kebisingan ruang AHU; 3. Lacak penurunan frekuensi penggantian seal selama 2 tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kecepatan pompa turun dari $1.450$ rpm ke $1.000$ rpm, hitung rasio penurunan gaya radial/tekanan ($\propto n^2$) yang dirasakan katup dan seal. <em>Kunci singkat:</em> $(1.000/1.450)^2 \approx 0{,}48$ (tekanan dan beban radial turun lebih dari separuh).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup studi kelelahan struktur rangka baja gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengujian keseimbangan energi dan verifikasi kWh pasca-retrofit</em>, subbab ini menjadi fondasi langsung untuk <em>Dokumentasi SOP operasi dan batas frekuensi aman</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung manfaat listrik dan mengabaikan pengurangan downtime seal dalam proposal manajemen.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi SOP operasi dan batas frekuensi aman</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menetapkan batas bawah Hz agar motor tidak overheat dan chiller tetap mendapat aliran aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas bawah Hz agar motor tidak overheat dan chiller tetap mendapat aliran aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Parameter wajib SOP: frekuensi minimum (mis. 25–30 Hz), setpoint $\Delta P$ musim normal/puncak, dan prosedur bypass darurat jika VFD gangguan.</li><li>Langkah analisis utama: tandai batas frekuensi minimum di panel VFD.</li><li>Titik kendali dan verifikasi: latih teknisi mengoperasikan mode bypass kontaktor manual jika diperlukan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter wajib SOP: frekuensi minimum (mis. 25–30 Hz), setpoint $\Delta P$ musim normal/puncak, dan prosedur bypass darurat jika VFD gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai batas frekuensi minimum di panel VFD; 2. Simpan salinan parameter tuning PID dan backup digital; 3. Latih teknisi mengoperasikan mode bypass kontaktor manual jika diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa batas frekuensi minimum (mis. 25 Hz) wajib dikunci pada sistem CHW variable-flow? <em>Kunci singkat:</em> Mencegah aliran turun di bawah batas aman evaporator chiller (risiko beku) sekaligus menjaga pendinginan kipas poros motor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas panduan perawatan mekanik chiller sentrifugal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi penurunan suara, keausan katup, dan umur seal</em>, subbab ini menjadi fondasi langsung untuk <em>Pemetaan profil elevasi dan analisis static head dominan</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan sistem VFD tanpa sakelar bypass atau catatan parameter setpoint $\Delta P$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kajian kasus pompa transfer pipa panjang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus pompa transfer pipa panjang melalui rangkaian materi: Pemetaan profil elevasi dan analisis static head dominan, Analisis risiko water hammer dan pemisahan kolom, Strategi operasi pompa ganda bergantian (on/off batching), Evaluasi pemangkasan rugi gesek dengan pembesaran pipa, Rencana inspeksi katup udara dan uji tekanan berkala.</p>

  <details>
  <summary><h3>A. Pemetaan profil elevasi dan analisis static head dominan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan mengapa VFD saja kurang efektif pada sistem transfer antar-reservoir tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan mengapa VFD saja kurang efektif pada sistem transfer antar-reservoir tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Ketika $H_{\text{statis}} > 70\%$ total head, kurva sistem nyaris datar dan sedikit penurunan rpm langsung memotong arus aliran.</li><li>Langkah analisis utama: gambarkan profil elevasi sepanjang rute pipa termasuk bukit dan lembah.</li><li>Titik kendali dan verifikasi: bandingkan strategi VFD vs operasi batch penuh pada titik BEP.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $H_{\text{statis}} > 70\%$ total head, kurva sistem nyaris datar dan sedikit penurunan rpm langsung memotong arus aliran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambarkan profil elevasi sepanjang rute pipa termasuk bukit dan lembah; 2. Hitung rasio $H_{\text{statis}} / H_{\text{tot}}$; 3. Bandingkan strategi VFD vs operasi batch penuh pada titik BEP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa transfer mendaki bukit $H_{\text{statis}}=45$ m dengan rugi gesek $10$ m ($H_{\text{tot}}=55$ m). Hitung persentase static head dan evaluasi kecocokan VFD. <em>Kunci singkat:</em> $81{,}8\%$ static head; operasi isi-mati (batch) di BEP lebih hemat dibanding menurunkan rpm jauh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup survei topografi tanah jarak jauh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Dokumentasi SOP operasi dan batas frekuensi aman</em>, subbab ini menjadi fondasi langsung untuk <em>Analisis risiko water hammer dan pemisahan kolom</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang VFD pada pompa transfer bukit tinggi lalu heran karena penghematannya di bawah 5%.</p>

  </details>

  <details>
  <summary><h3>B. Analisis risiko water hammer dan pemisahan kolom</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengidentifikasi titik puncak rawan vakum dan menghitung kebutuhan surge vessel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi titik puncak rawan vakum dan menghitung kebutuhan surge vessel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pada pipa panjang menanjak, mati listrik mendadak memicu gelombang negatif yang dapat membuat titik puncak jatuh ke tekanan uap.</li><li>Langkah analisis utama: hitung waktu kritis $t_c = 2 L / a$.</li><li>Titik kendali dan verifikasi: tentukan lokasi non-slam check valve dan tangki surja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pipa panjang menanjak, mati listrik mendadak memicu gelombang negatif yang dapat membuat titik puncak jatuh ke tekanan uap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu kritis $t_c = 2 L / a$; 2. Evaluasi tekanan minimum di puncak pipa saat pompa berhenti mendadak; 3. Tentukan lokasi non-slam check valve dan tangki surja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa sepanjang $L=1.800$ m dengan $a=1.200$ m/s memiliki waktu kritis $t_c$ berapa? <em>Kunci singkat:</em> $t_c = 2 \times 1.800 / 1.200 = 3{,}0$ detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi perangkat lunak transien komersial penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemetaan profil elevasi dan analisis static head dominan</em>, subbab ini menjadi fondasi langsung untuk <em>Strategi operasi pompa ganda bergantian (on/off batching)</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang swing check valve biasa tanpa pelindung transien di ujung pompa pipa panjang 2 km.</p>

  </details>

  <details>
  <summary><h3>C. Strategi operasi pompa ganda bergantian (on/off batching)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengoptimalkan biaya listrik dengan memanfaatkan jam tarif murah (LWBP) pada BEP.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoptimalkan biaya listrik dengan memanfaatkan jam tarif murah (LWBP) pada BEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Jika tangki penerima cukup besar, mengisi penuh tangki menggunakan pompa pada titik BEP puncak saat tarif listrik rendah jauh lebih hemat.</li><li>Langkah analisis utama: hitung kapasitas penyimpanan tangki atas (dalam jam pemakaian).</li><li>Titik kendali dan verifikasi: gunakan level control otomatis untuk mematikan pompa saat penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tangki penerima cukup besar, mengisi penuh tangki menggunakan pompa pada titik BEP puncak saat tarif listrik rendah jauh lebih hemat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kapasitas penyimpanan tangki atas (dalam jam pemakaian); 2. Jadwalkan pompa beroperasi tepat di BEP selama jam tarif murah; 3. Gunakan level control otomatis untuk mematikan pompa saat penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stasiun pompa memindahkan air selama 12 jam/hari. Jika 6 jam digeser dari tarif puncak (Rp2.000/kWh) ke tarif normal (Rp1.350/kWh) untuk daya 50 kW, hitung penghematan harian. <em>Kunci singkat:</em> $6 \times 50 \times 650 =$ Rp195.000/hari ($\sim$ Rp71 juta/tahun).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pengendalian energi listrik pabrik otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Analisis risiko water hammer dan pemisahan kolom</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi pemangkasan rugi gesek dengan pembesaran pipa</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pompa kecepatan sangat rendah sepanjang hari di luar BEP padahal tangki penyangga cukup besar.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi pemangkasan rugi gesek dengan pembesaran pipa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan CAPEX pipa berdiameter satu tingkat lebih besar terhadap penghematan listrik 10 tahun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan CAPEX pipa berdiameter satu tingkat lebih besar terhadap penghematan listrik 10 tahun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Rugi gesek turun sangat tajam terhadap diameter ($h_f \propto 1/D^5$), sehingga menaikkan satu ukuran pipa pada proyek baru sering sangat menguntungkan.</li><li>Langkah analisis utama: hitung daya pompa untuk diameter standar dan satu tingkat lebih besar.</li><li>Titik kendali dan verifikasi: jaga kecepatan air ekonomis ($1{,}5$–$2{,}5$ m/s).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi gesek turun sangat tajam terhadap diameter ($h_f \propto 1/D^5$), sehingga menaikkan satu ukuran pipa pada proyek baru sering sangat menguntungkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya pompa untuk diameter standar dan satu tingkat lebih besar; 2. Bandingkan selisih biaya pipa terhadap penghematan listrik 10 tahun; 3. Jaga kecepatan air ekonomis ($1{,}5$–$2{,}5$ m/s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan pipa dari DN150 ke DN200 menurunkan rugi gesek dari $16$ m menjadi $3{,}8$ m pada $Q=0{,}04\ \text{m}^3/\text{s}$ ($\eta=0{,}75$). Hitung penghematan daya porosnya. <em>Kunci singkat:</em> $\Delta H=12{,}2$ m; hemat $P \approx 6{,}38$ kW (sangat signifikan dalam operasi 24/7).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan struktur galian parit pipa bawah tanah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Strategi operasi pompa ganda bergantian (on/off batching)</em>, subbab ini menjadi fondasi langsung untuk <em>Rencana inspeksi katup udara dan uji tekanan berkala</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih diameter pipa sekecil mungkin demi memangkas CAPEX proyek tanpa menghitung biaya listrik seumur hidup.</p>

  </details>

  <details>
  <summary><h3>E. Rencana inspeksi katup udara dan uji tekanan berkala</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga agar perangkat proteksi water hammer selalu siap saat terjadi pemadaman listrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga agar perangkat proteksi water hammer selalu siap saat terjadi pemadaman listrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Air release valve yang macet atau berkarat gagal melindungi pipa dari vakum dan akumulasi udara.</li><li>Langkah analisis utama: uji buka-tutup katup udara dan cek pelampung setiap 6 bulan.</li><li>Titik kendali dan verifikasi: catat setiap kejadian trip mendadak dan periksa kondisi penyangga pipa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Air release valve yang macet atau berkarat gagal melindungi pipa dari vakum dan akumulasi udara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji buka-tutup katup udara dan cek pelampung setiap 6 bulan; 2. Pantau tekanan pra-isi gas pada tangki surja tiap kuartal; 3. Catat setiap kejadian trip mendadak dan periksa kondisi penyangga pipa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apa risiko terbesar jika katup pelepas udara (air valve) di puncak bukit macet tertutup karena kotoran selama setahun? <em>Kunci singkat:</em> Udara menumpuk mencekik aliran air dan saat pompa mati mendadak, vakum tak teratasi sehingga meremukkan pipa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian hidrostatik berkala jalur pipa gas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi pemangkasan rugi gesek dengan pembesaran pipa</em>, subbab ini menjadi fondasi langsung untuk <em>Persiapan data dan batas lingkup audit sistem pompa</em>. <em>Sumber:</em> Karassik, I. J., et al. (2008). <em>Pump Handbook</em> (4th ed., McGraw-Hill).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang surge vessel dan air valve tanpa pernah memasukkannya ke jadwal inspeksi rutin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Protokol audit dan optimasi sistem pemompaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Protokol audit dan optimasi sistem pemompaan melalui rangkaian materi: Persiapan data dan batas lingkup audit sistem pompa, Protokol pengukuran lapangan serentak (snapshot test), Pemetaan titik operasi aktual terhadap POR dan BEP, Penyusunan daftar rekomendasi berperingkat payback, Penetapan KPI efisiensi dan pemantauan berkelanjutan, Penyusunan laporan akhir audit sistem pemompaan.</p>

  <details>
  <summary><h3>A. Persiapan data dan batas lingkup audit sistem pompa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun daftar dokumen awal sebelum turun mengukur di ruang pompa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar dokumen awal sebelum turun mengukur di ruang pompa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Dokumen wajib: kurva FAT pompa, P&ID jalur pipa, daftar daya motor, catatan jam kerja, dan riwayat perawatan 12 bulan.</li><li>Langkah analisis utama: pilih 20% pompa berdaya terbesar yang biasanya menyumbang 80% tagihan listrik (Prinsip Pareto).</li><li>Titik kendali dan verifikasi: siapkan alat ukur terkalibrasi (flowmeter, pressure gauge, power analyzer).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumen wajib: kurva FAT pompa, P&ID jalur pipa, daftar daya motor, catatan jam kerja, dan riwayat perawatan 12 bulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih 20% pompa berdaya terbesar yang biasanya menyumbang 80% tagihan listrik (Prinsip Pareto); 2. Kumpulkan data desain vs kondisi aktual; 3. Siapkan alat ukur terkalibrasi (flowmeter, pressure gauge, power analyzer).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 30 pompa di pabrik (total 500 kW), 6 pompa utama menyumbang 380 kW ($76\%$) dan bekerja 24/7. Kelompok mana yang harus diaudit terlebih dahulu? <em>Kunci singkat:</em> 6 pompa utama tersebut (dampak penghematan terbesar dengan usaha audit terfokus).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit sistem uap atau udara tekan pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rencana inspeksi katup udara dan uji tekanan berkala</em>, subbab ini menjadi fondasi langsung untuk <em>Protokol pengukuran lapangan serentak (snapshot test)</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu mengaudit pompa dosis kecil 0,3 kW sambil mengabaikan pompa sirkulasi 75 kW.</p>

  </details>

  <details>
  <summary><h3>B. Protokol pengukuran lapangan serentak (snapshot test)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur debit, tekanan, arus, daya, dan getaran pada satu waktu yang sama agar data konsisten.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur debit, tekanan, arus, daya, dan getaran pada satu waktu yang sama agar data konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Pengukuran yang tidak serentak saat proses berubah-ubah menghasilkan perhitungan efisiensi semu yang menyesatkan.</li><li>Langkah analisis utama: catat seluruh besaran pada waktu yang sama ($P_s, P_d, Q$, kW, Hz, posisi katup).</li><li>Titik kendali dan verifikasi: ulangi pada 2–3 kondisi beban berbeda bila memungkinkan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran yang tidak serentak saat proses berubah-ubah menghasilkan perhitungan efisiensi semu yang menyesatkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh besaran pada waktu yang sama ($P_s, P_d, Q$, kW, Hz, posisi katup); 2. Pastikan level tangki dan status pompa paralel lain dicatat; 3. Ulangi pada 2–3 kondisi beban berbeda bila memungkinkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa mencatat tekanan dari shift pagi dan arus motor dari shift malam menghasilkan perhitungan efisiensi yang tidak valid? <em>Kunci singkat:</em> Titik operasi dan level tangki berubah antar-shift sehingga nilai $P_h$ dan $P_{\text{in}}$ tidak berasal dari kondisi yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pengujian laboratorium ISO 9906 penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Persiapan data dan batas lingkup audit sistem pompa</em>, subbab ini menjadi fondasi langsung untuk <em>Pemetaan titik operasi aktual terhadap POR dan BEP</em>. <em>Sumber:</em> ISO 9906:2012 (<em>Rotodynamic pumps — Hydraulic performance acceptance tests</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi lapangan memakai nilai debit dari bukaan katup perkiraan tanpa pengukuran nyata.</p>

  </details>

  <details>
  <summary><h3>C. Pemetaan titik operasi aktual terhadap POR dan BEP</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengelompokkan seluruh pompa pabrik ke dalam kategori sehat, waspada, atau boros.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan seluruh pompa pabrik ke dalam kategori sehat, waspada, atau boros.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Kategori warna: Hijau ($70\%$–$120\%$ BEP, tanpa throttle), Kuning (perlu penyesuaian minor/trim), Merah (jauh di luar POR atau throttle berat).</li><li>Langkah analisis utama: plot setiap pompa hasil pengukuran di atas kurva pabrikan.</li><li>Titik kendali dan verifikasi: hitung potensi kW hemat untuk semua pompa berkategori Merah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kategori warna: Hijau ($70\%$–$120\%$ BEP, tanpa throttle), Kuning (perlu penyesuaian minor/trim), Merah (jauh di luar POR atau throttle berat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot setiap pompa hasil pengukuran di atas kurva pabrikan; 2. Tandai jarak dari $Q_{\text{BEP}}$; 3. Hitung potensi kW hemat untuk semua pompa berkategori Merah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa A bekerja di $95\%$ BEP tanpa throttle; Pompa B di $48\%$ BEP dengan katup tertutup $55\%$. Klasifikasikan kedua pompa. <em>Kunci singkat:</em> Pompa A = Hijau (sehat); Pompa B = Merah (prioritas utama optimasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain ulang ruang mesin pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Protokol pengukuran lapangan serentak (snapshot test)</em>, subbab ini menjadi fondasi langsung untuk <em>Penyusunan daftar rekomendasi berperingkat payback</em>. <em>Sumber:</em> ANSI/HI 9.6.3-2017 (<em>Rotodynamic (Centrifugal and Vertical) Pumps — Guideline for Allowable Operating Region</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengusulkan penggantian seluruh pompa sekaligus tanpa memprioritaskan kategori Merah.</p>

  </details>

  <details>
  <summary><h3>D. Penyusunan daftar rekomendasi berperingkat payback</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyajikan rencana aksi berjenjang dari biaya nol (operasional) hingga investasi CAPEX.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan rencana aksi berjenjang dari biaya nol (operasional) hingga investasi CAPEX.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Urutan prioritas: (1) Tanpa biaya (perbaiki jadwal/matikan pompa tak perlu), (2) Biaya rendah (bersih strainer, trim impeller), (3) CAPEX sedang/tinggi (VFD, pompa baru).</li><li>Langkah analisis utama: kelompokkan peluang berdasarkan tingkat investasi.</li><li>Titik kendali dan verifikasi: pastikan rekomendasi aman bagi proses dan tidak memicu risiko baru.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan prioritas: (1) Tanpa biaya (perbaiki jadwal/matikan pompa tak perlu), (2) Biaya rendah (bersih strainer, trim impeller), (3) CAPEX sedang/tinggi (VFD, pompa baru).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan peluang berdasarkan tingkat investasi; 2. Cantumkan estimasi kWh hemat, rupiah/thn, CAPEX, dan payback masing-masing; 3. Pastikan rekomendasi aman bagi proses dan tidak memicu risiko baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua opsi sama-sama menghemat Rp50.000.000/thn: Opsi 1 (trim impeller, CAPEX Rp12 juta) dan Opsi 2 (ganti VFD, CAPEX Rp65 juta) pada sistem berdebit konstan. Opsi mana yang lebih unggul? <em>Kunci singkat:</em> Opsi 1 (payback 2,9 bulan vs 15,6 bulan, tanpa rugi VFD).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyusunan anggaran belanja modal tahunan korporasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemetaan titik operasi aktual terhadap POR dan BEP</em>, subbab ini menjadi fondasi langsung untuk <em>Penetapan KPI efisiensi dan pemantauan berkelanjutan</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menawarkan solusi VFD mahal meski debit proses benar-benar konstan.</p>

  </details>

  <details>
  <summary><h3>E. Penetapan KPI efisiensi dan pemantauan berkelanjutan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga agar penghematan pasca-proyek tidak hilang kembali seiring waktu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga agar penghematan pasca-proyek tidak hilang kembali seiring waktu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: KPI kunci: energi spesifik (kWh/$\text{m}^3$), rata-rata efisiensi wire-to-water, persentase jam di dalam POR, dan getaran RMS rata-rata.</li><li>Langkah analisis utama: tampilkan KPI bulanan di papan kinerja ruang kontrol.</li><li>Titik kendali dan verifikasi: lakukan tinjauan audit ringan tiap tahun.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>KPI kunci: energi spesifik (kWh/$\text{m}^3$), rata-rata efisiensi wire-to-water, persentase jam di dalam POR, dan getaran RMS rata-rata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan KPI bulanan di papan kinerja ruang kontrol; 2. Tetapkan penanggung jawab untuk setiap penyimpangan $>5\%$; 3. Lakukan tinjauan audit ringan tiap tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Enam bulan pasca-optimasi, $SEC$ naik kembali dari $0{,}22$ ke $0{,}27$ kWh/$\text{m}^3$ ($+22{,}7\%$). Tindakan apa yang harus dipicu? <em>Kunci singkat:</em> Investigasi segera posisi katup manual yang berubah, kebocoran bypass, atau strainer yang kembali tersumbat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem manajemen mutu ISO 9001 umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penyusunan daftar rekomendasi berperingkat payback</em>, subbab ini menjadi fondasi langsung untuk <em>Penyusunan laporan akhir audit sistem pemompaan</em>. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup proyek optimasi setelah serah terima tanpa memantau KPI energi bulan-bulan berikutnya.</p>

  </details>

  <details>
  <summary><h3>F. Penyusunan laporan akhir audit sistem pemompaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum temuan teknis, bukti pengukuran, dan nilai finansial secara jernih bagi pengambil keputusan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum temuan teknis, bukti pengukuran, dan nilai finansial secara jernih bagi pengambil keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Landasan konsep dan notasi: Laporan yang efektif berisi ringkasan eksekutif 1 halaman, tabel peringkat peluang, grafik kurva titik operasi, dan lampiran data ukur asli.</li><li>Langkah analisis utama: awali dengan total potensi penghematan kWh/tahun dan nilai investasi.</li><li>Titik kendali dan verifikasi: lampirkan jadwal implementasi bertahap selama shutdown.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan yang efektif berisi ringkasan eksekutif 1 halaman, tabel peringkat peluang, grafik kurva titik operasi, dan lampiran data ukur asli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Awali dengan total potensi penghematan kWh/tahun dan nilai investasi; 2. Sajikan bukti foto manometer/katup tercekik dan grafik titik operasi; 3. Lampirkan jadwal implementasi bertahap selama shutdown.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa menyajikan total pemborosan dalam satuan rupiah/tahun disertai grafik titik operasi jauh lebih efektif mendapat persetujuan manajemen dibanding tabel angka tekanan saja? <em>Kunci singkat:</em> Manajemen langsung melihat dampak finansial dan periode balik modal secara konkret.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur persetujuan audit keuangan eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum alur sejak <em>Penetapan KPI efisiensi dan pemantauan berkelanjutan</em> sebagai panduan aplikasi lapangan. <em>Sumber:</em> Europump &amp; Hydraulic Institute (2004). <em>Variable Speed Pumping: A Guide to Successful Applications</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat laporan audit teknis tebal tanpa ringkasan finansial dan urutan prioritas eksekusi.</p>

  </details>

</details>
