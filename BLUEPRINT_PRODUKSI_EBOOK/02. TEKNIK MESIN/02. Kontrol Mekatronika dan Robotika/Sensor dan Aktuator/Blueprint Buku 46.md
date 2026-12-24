<h1>Daya dari Kumparan: Solenoid, Aktuator Linier Listrik, dan Rem Magnetik</h1>

<h2>Daftar Bab Buku 46</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas perancangan, pemilihan, pengendalian, proteksi transien, dan perawatan aktuator berbasis kumparan elektromagnetik: solenoid tarik/dorong/proporsional, aktuator linier listrik, kopling dan rem magnetik fail-safe, serta kontaktor dan relay keselamatan. Pembahasan motor putar AC/DC/BLDC/servo/stepper disajikan terpisah pada Buku 45.</p>

<p><strong>Rujukan Utama:</strong> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>); Roters (1941), <em>Electromagnetic Devices</em> (John Wiley &amp; Sons); Bolton (2019), <em>Mechatronics</em> (7th ed., Pearson); ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1</em>); IEC 60529; ISO 20653; ISO 3408-5; Budynas-Nisbett (<em>Shigley's Mechanical Engineering Design</em>).</p>

<details>
<summary><h2>Bab 1: Dasar rangkaian magnetik dan reluktansi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dasar rangkaian magnetik dan reluktansi melalui rangkaian materi: Gaya gerak magnetik (MMF) dan hukum Hopkinson, Dominasi celah udara dan fringing fluks, Saturasi magnetik dan batas kerapatan fluks baja, Induktansi kumparan dan energi tersimpan di celah udara, Penurunan gaya tarik elektromagnetik dan ko-energi.</p>

  <details>
  <summary><h3>A. Gaya gerak magnetik (MMF) dan hukum Hopkinson</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung fluks magnetik pada inti besi bercelah udara dari arus lilitan dan jumlah lilitan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fluks magnetik pada inti besi bercelah udara dari arus lilitan dan jumlah lilitan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: MMF $\mathcal{F} = N I$ (A·t), reluktansi $\mathcal{R} = l / (\mu_0 \mu_r A)$, hukum Hopkinson $\Phi = \mathcal{F} / \mathcal{R}_{\text{tot}}$.</li><li>Urutan evaluasi: hitung MMF kumparan $N I$.</li><li>Batasan desain dan mitigasi: evaluasi reluktansi segmen besi dan celah udara terpisah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MMF $\mathcal{F} = N I$ (A·t), reluktansi $\mathcal{R} = l / (\mu_0 \mu_r A)$, hukum Hopkinson $\Phi = \mathcal{F} / \mathcal{R}_{\text{tot}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung MMF kumparan $N I$; 2. Evaluasi reluktansi segmen besi dan celah udara terpisah; 3. Jumlahkan secara seri lalu hitung fluks $\Phi$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kumparan $N=500$ lilitan berarus $I=2$ A memicu fluks pada rangkaian bereluktansi total $\mathcal{R}=2\times 10^6\ \text{A}\cdot\text{t/Wb}$. Hitung MMF dan fluks magnetik. <em>Kunci singkat:</em> $\mathcal{F}=1.000$ A·t; $\Phi=0{,}5$ mWb. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan histeresis penuh kurva B-H non-linier.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan teknis langsung menuju <em>Dominasi celah udara dan fringing fluks</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan dominasi reluktansi celah udara tipis dibandingkan panjang lintasan besi.</p>

  </details>

  <details>
  <summary><h3>B. Dominasi celah udara dan fringing fluks</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menjelaskan mengapa celah udara kecil mengendalikan sebagian besar energi dan gaya tarik kumparan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa celah udara kecil mengendalikan sebagian besar energi dan gaya tarik kumparan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Celah udara memiliki $\mu_r = 1$ sementara baja listrik memiliki $\mu_r \approx 1.000$–$5.000$.</li><li>Urutan evaluasi: bandingkan rasio $l_g / (\mu_0 A_g)$ terhadap $l_{\text{Fe}} / (\mu_0 \mu_r A_{\text{Fe}})$.</li><li>Batasan desain dan mitigasi: terapkan koreksi fringing bila $l_g$ cukup lebar dibanding sisi inti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah udara memiliki $\mu_r = 1$ sementara baja listrik memiliki $\mu_r \approx 1.000$–$5.000$; koreksi fringing menambah luas efektif $A_{\text{eff}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan rasio $l_g / (\mu_0 A_g)$ terhadap $l_{\text{Fe}} / (\mu_0 \mu_r A_{\text{Fe}})$; 2. Terapkan koreksi fringing bila $l_g$ cukup lebar dibanding sisi inti; 3. Pastikan celah udara sisa sekecil mungkin saat tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inti baja panjang $l_{\text{Fe}}=0{,}20$ m ($\mu_r=2.000$) memiliki celah udara $l_g=1$ mm dengan luas sama. Hitung perbandingan reluktansi celah udara terhadap besi. <em>Kunci singkat:</em> $\mathcal{R}_g/\mathcal{R}_{\text{Fe}} = 10$ (celah udara $10\times$ lebih besar). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi medan magnet 3D elemen hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Gaya gerak magnetik (MMF) dan hukum Hopkinson</em>, subbab ini menjadi fondasi langsung untuk <em>Saturasi magnetik dan batas kerapatan fluks baja</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penampang fluks di celah udara besar tetap identik dengan luas fisik inti tanpa efek fringing.</p>

  </details>

  <details>
  <summary><h3>C. Saturasi magnetik dan batas kerapatan fluks baja</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mengidentifikasi batas praktis kerapatan fluks $B$ agar arus kumparan tidak terbuang menjadi panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi batas praktis kerapatan fluks $B$ agar arus kumparan tidak terbuang menjadi panas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Baja karbon rendah/silikon umumnya mulai jenuh pada $B_{\text{sat}} \approx 1{,}5$–$1{,}8$ T.</li><li>Urutan evaluasi: hitung $B = \Phi / A$.</li><li>Batasan desain dan mitigasi: bandingkan terhadap titik lutut kurva magnetisasi material inti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baja karbon rendah/silikon umumnya mulai jenuh pada $B_{\text{sat}} \approx 1{,}5$–$1{,}8$ T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $B = \Phi / A$; 2. Bandingkan terhadap titik lutut kurva magnetisasi material inti; 3. Perbesar penampang inti jika $B > 1{,}5$ T agar gaya tetap efisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Celah udara berpenampang $A=4\times 10^{-4}\ \text{m}^2$ dilewati fluks $\Phi=0{,}72$ mWb. Hitung kerapatan fluks $B$ dan status saturasinya. <em>Kunci singkat:</em> $B=1{,}8$ T (sudah memasuki daerah saturasi kuat). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paduan kobalt-besi mahal khusus dirgantara.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Dominasi celah udara dan fringing fluks</em>, subbab ini menjadi fondasi langsung untuk <em>Induktansi kumparan dan energi tersimpan di celah udara</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menaikkan tegangan dan arus solenoid dengan harapan gaya naik kuadratik padahal inti sudah jenuh.</p>

  </details>

  <details>
  <summary><h3>D. Induktansi kumparan dan energi tersimpan di celah udara</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghubungkan induktansi $L(x)$ dengan posisi plunger dan energi medan magnet.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan induktansi $L(x)$ dengan posisi plunger dan energi medan magnet.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Induktansi $L(x) = N^2 / \mathcal{R}_{\text{tot}}(x)$ dan energi magnet $W_m = \frac{1}{2} L I^2$.</li><li>Urutan evaluasi: evaluasi induktansi pada posisi terbuka ($x$ besar, $L$ kecil) dan tertutup ($x$ kecil, $L$ besar).</li><li>Batasan desain dan mitigasi: hitung energi tersimpan $W_m = \frac{1}{2} L I^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi $L(x) = N^2 / \mathcal{R}_{\text{tot}}(x)$ dan energi magnet $W_m = \frac{1}{2} L I^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi induktansi pada posisi terbuka ($x$ besar, $L$ kecil) dan tertutup ($x$ kecil, $L$ besar); 2. Hitung energi tersimpan $W_m = \frac{1}{2} L I^2$; 3. Gunakan nilai energi untuk sizing rangkaian snubber/flyback.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid memiliki induktansi $L=40$ mH saat tertutup dengan arus $I=1{,}5$ A. Hitung energi magnet yang harus dilepas saat sakelar dibuka. <em>Kunci singkat:</em> $W_m = 0{,}5 \times 0{,}04 \times 2{,}25 = 0{,}045$ J ($45$ mJ). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rugi arus eddy pada inti masif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Saturasi magnetik dan batas kerapatan fluks baja</em>, subbab ini menjadi fondasi langsung untuk <em>Penurunan gaya tarik elektromagnetik dan ko-energi</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap induktansi solenoid bernilai konstan sepanjang langkah padahal berubah drastis saat plunger menutup.</p>

  </details>

  <details>
  <summary><h3>E. Penurunan gaya tarik elektromagnetik dan ko-energi</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung gaya tarik plunger dari turunan induktansi atau kerapatan fluks celah udara.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya tarik plunger dari turunan induktansi atau kerapatan fluks celah udara.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Gaya magnet $F = \frac{1}{2} I^2 \frac{dL}{dx}$ atau pendekatan celah udara paralel $F = \frac{B^2 A}{2 \mu_0}$.</li><li>Urutan evaluasi: untuk celah datar paralel, hitung gaya langsung dari $B^2 A / (2\mu_0)$.</li><li>Batasan desain dan mitigasi: periksa arah gaya selalu menarik celah menuju posisi reluktansi minimum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya magnet $F = \frac{1}{2} I^2 \frac{dL}{dx}$ atau pendekatan celah udara paralel $F = \frac{B^2 A}{2 \mu_0}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk celah datar paralel, hitung gaya langsung dari $B^2 A / (2\mu_0)$; 2. Periksa arah gaya selalu menarik celah menuju posisi reluktansi minimum; 3. Evaluasi lonjakan gaya tajam tepat sebelum plunger menempel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Elektromagnet memiliki luas kutub $A=5\times 10^{-4}\ \text{m}^2$ dan kerapatan fluks $B=1{,}0$ T (dengan $\mu_0=4\pi\times 10^{-7}$ H/m). Hitung gaya tarik teoretis. <em>Kunci singkat:</em> $F \approx 198{,}9$ N. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan gaya lateral akibat plunger tidak sentris.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Induktansi kumparan dan energi tersimpan di celah udara</em>, subbab ini menjadi fondasi langsung untuk <em>Kurva gaya-terhadap-langkah (force-stroke curve)</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai gaya holding (posisi tertutup) untuk memastikan plunger mampu menarik beban di awal langkah terbuka.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Solenoid tarik, dorong, dan proporsional</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Solenoid tarik, dorong, dan proporsional melalui rangkaian materi: Kurva gaya-terhadap-langkah (force-stroke curve), Solenoid tarik (pull), dorong (push), dan tipe rangka terbuka vs tubular, Solenoid latching magnet permanen (bistable), Solenoid proporsional untuk kendali gaya dan tekanan, Waktu respons tarik (pull-in) dan lepas (drop-out).</p>

  <details>
  <summary><h3>A. Kurva gaya-terhadap-langkah (force-stroke curve)</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada membaca grafik gaya solenoid untuk memastikan margin tarik sepanjang seluruh panjang langkah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca grafik gaya solenoid untuk memastikan margin tarik sepanjang seluruh panjang langkah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Gaya solenoid turun tajam secara non-linier saat celah udara $x$ membesar ($F \propto 1/x^2$ pada daerah tak jenuh).</li><li>Urutan evaluasi: plot gaya beban (pegas + gesekan + kerja) terhadap langkah $x$.</li><li>Batasan desain dan mitigasi: tumpang tindihkan kurva gaya solenoid katalog.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya solenoid turun tajam secara non-linier saat celah udara $x$ membesar ($F \propto 1/x^2$ pada daerah tak jenuh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot gaya beban (pegas + gesekan + kerja) terhadap langkah $x$; 2. Tumpang tindihkan kurva gaya solenoid katalog; 3. Pastikan gaya solenoid selalu lebih besar dari gaya beban dengan margin minimal $20$–$30\%$ di titik start.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid menghasilkan $45$ N pada langkah $x=2$ mm dan $9$ N pada $x=10$ mm. Apakah mampu menggerakkan katup berbeban konstan $12$ N dengan langkah penuh $10$ mm? <em>Kunci singkat:</em> Tidak mampu; pada awal langkah $10$ mm gaya hanya $9$ N ($<12$ N). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan geometri kutub tirus (conical pole) khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penurunan gaya tarik elektromagnetik dan ko-energi</em>, subbab ini menjadi fondasi langsung untuk <em>Solenoid tarik (pull), dorong (push), dan tipe rangka terbuka vs tubular</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan kebutuhan gaya beban hanya dengan gaya akhir langkah sehingga katup gagal bergerak dari posisi diam.</p>

  </details>

  <details>
  <summary><h3>B. Solenoid tarik (pull), dorong (push), dan tipe rangka terbuka vs tubular</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memilih bentuk fisik rangka solenoid berdasarkan kekakuan, proteksi debu, dan efisiensi jalur fluks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk fisik rangka solenoid berdasarkan kekakuan, proteksi debu, dan efisiensi jalur fluks.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Tipe open-frame (ekonomis), C-frame, D-frame (terlindungi mekanik), dan tubular (lintasan fluks tertutup paling efisien).</li><li>Urutan evaluasi: identifikasi arah kerja mekanik (menarik beban atau mendorong lewat pin ekstensi).</li><li>Batasan desain dan mitigasi: pilih rangka tubular untuk gaya tertinggi per volume atau lingkungan berdebu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tipe open-frame (ekonomis), C-frame, D-frame (terlindungi mekanik), dan tubular (lintasan fluks tertutup paling efisien).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi arah kerja mekanik (menarik beban atau mendorong lewat pin ekstensi); 2. Pilih rangka tubular untuk gaya tertinggi per volume atau lingkungan berdebu; 3. Berikan pemandu eksternal agar pin dorong tidak menekuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin sortir memerlukan gaya tarik $25$ N dalam ruang silinder sempit dan lingkungan berserbuk kertas. Tipe rangka mana yang optimal? <em>Kunci singkat:</em> Solenoid tubular (efisiensi fluks tinggi dan koil lebih terlindungi dari debu). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solenoid putar (rotary solenoid) sudut khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kurva gaya-terhadap-langkah (force-stroke curve)</em>, subbab ini menjadi fondasi langsung untuk <em>Solenoid latching magnet permanen (bistable)</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membebani batang dorong solenoid dengan gaya samping sehingga plunger menggesek tabung pemandu dan macet.</p>

  </details>

  <details>
  <summary><h3>C. Solenoid latching magnet permanen (bistable)</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menerapkan solenoid pengunci untuk aplikasi hemat energi atau bertenaga baterai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan solenoid pengunci untuk aplikasi hemat energi atau bertenaga baterai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Solenoid latching menahan posisi ujung memakai magnet permanen tanpa konsumsi daya listrik kontinu.</li><li>Urutan evaluasi: berikan pulsa singkat untuk memindahkan plunger ke posisi kerja.</li><li>Batasan desain dan mitigasi: balik polaritas pulsa (atau aktifkan kumparan reset) untuk melepas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solenoid latching menahan posisi ujung memakai magnet permanen tanpa konsumsi daya listrik kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Berikan pulsa singkat untuk memindahkan plunger ke posisi kerja; 2. Balik polaritas pulsa (atau aktifkan kumparan reset) untuk melepas; 3. Verifikasi daya tahan gaya magnet permanen terhadap getaran kejut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Katup irigasi bertenaga surya harus tetap terbuka 4 jam per hari. Mengapa solenoid latching jauh unggul dibanding solenoid biasa? <em>Kunci singkat:</em> Hanya menarik daya sesaat saat transisi (pulsa puluhan ms), lalu daya tahan kontinu $0$ W. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sirkuit jembatan-H pembalik polaritas tegangan rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Solenoid tarik (pull), dorong (push), dan tipe rangka terbuka vs tubular</em>, subbab ini menjadi fondasi langsung untuk <em>Solenoid proporsional untuk kendali gaya dan tekanan</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan tegangan tetap aktif lama pada solenoid latching sehingga kumparan terbakar karena dirancang untuk pulsa singkat.</p>

  </details>

  <details>
  <summary><h3>D. Solenoid proporsional untuk kendali gaya dan tekanan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memahami cara geometri kutub tirus meratakan kurva gaya agar sebanding dengan arus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara geometri kutub tirus meratakan kurva gaya agar sebanding dengan arus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Bentuk kutub tirus (control cone) menghasilkan gaya hampir konstan terhadap posisi dan berbanding lurus terhadap arus $I$.</li><li>Urutan evaluasi: kendalikan arus (bukan tegangan) dengan driver PWM tertutup.</li><li>Batasan desain dan mitigasi: tambahkan sedikit sinyal dither (50–200 Hz) untuk meminimalkan gesekan statis dan histeresis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kutub tirus (control cone) menghasilkan gaya hampir konstan terhadap posisi dan berbanding lurus terhadap arus $I$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kendalikan arus (bukan tegangan) dengan driver PWM tertutup; 2. Tambahkan sedikit sinyal dither (50–200 Hz) untuk meminimalkan gesekan statis dan histeresis; 3. Kalibrasi kurva arus terhadap gaya/tekanan aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Katup hidrolik proporsional mengalami histeresis posisi saat tekanan dinaikkan lalu diturunkan. Teknik sinyal apa yang efektif memperkecil efek ini? <em>Kunci singkat:</em> Injeksi sinyal dither berfrekuensi rendah dan kendali arus loop tertutup. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan loop kompensasi fluida katup servo-proporsional penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Solenoid latching magnet permanen (bistable)</em>, subbab ini menjadi fondasi langsung untuk <em>Waktu respons tarik (pull-in) dan lepas (drop-out)</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggerakkan solenoid proporsional dengan tegangan DC mentah sehingga perubahan resistansi akibat panas mengubah gaya keluarannya.</p>

  </details>

  <details>
  <summary><h3>E. Waktu respons tarik (pull-in) dan lepas (drop-out)</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memperkirakan jeda mekanik-elektrik solenoid pada aplikasi penyortiran berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan jeda mekanik-elektrik solenoid pada aplikasi penyortiran berkecepatan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Waktu tarik dipengaruhi konstanta waktu $L/R$, gaya berlebih ($F_{\text{sol}}-F_{\text{beban}}$), dan massa plunger.</li><li>Urutan evaluasi: gunakan tegangan awal tinggi (over-excitation) untuk mempercepat pull-in.</li><li>Batasan desain dan mitigasi: pilih rangkaian pelepas cepat (Zener/TVS) agar fluks runtuh segera.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tarik dipengaruhi konstanta waktu $L/R$, gaya berlebih ($F_{\text{sol}}-F_{\text{beban}}$), dan massa plunger; waktu lepas ditentukan pegas balik dan arus sisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan tegangan awal tinggi (over-excitation) untuk mempercepat pull-in; 2. Pilih rangkaian pelepas cepat (Zener/TVS) agar fluks runtuh segera; 3. Hindari dioda flyback lambat jika kecepatan drop-out sangat kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin sortir menyortir 10 benda/detik (siklus 100 ms). Jika pull-in 18 ms dan drop-out akibat dioda flyback murni menjadi 45 ms, nilai apakah siklus aman? <em>Kunci singkat:</em> Waktu total 63 ms meninggalkan margin terlalu tipis; ganti flyback dengan Zener/TVS untuk memangkas drop-out. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika tumbukan akhir (end-stop bouncing) tingkat mikrodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Solenoid proporsional untuk kendali gaya dan tekanan</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan kebutuhan arus tarik awal dan arus tahan</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang dioda flyback paralel sederhana pada ejector cepat lalu bingung mengapa aktuator terlambat kembali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Arus pull-in vs holding dan PWM economizer</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Arus pull-in vs holding dan PWM economizer melalui rangkaian materi: Perbedaan kebutuhan arus tarik awal dan arus tahan, Rangkaian peak-and-hold PWM economizer, Economizer pasif berbasis kapasitor dan resistor seri, Over-excitation terkendali untuk peningkatan kecepatan, Deteksi otomatis posisi tertutup lewat arus (drop dip).</p>

  <details>
  <summary><h3>A. Perbedaan kebutuhan arus tarik awal dan arus tahan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memanfaatkan fakta bahwa celah udara tertutup membutuhkan daya sangat kecil untuk bertahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan fakta bahwa celah udara tertutup membutuhkan daya sangat kecil untuk bertahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Karena induktansi tinggi dan reluktansi minimum saat tertutup, daya tahan ($P_{\text{hold}}$) bisa turun hingga $10$–$25\%$ daya tarik awal ($P_{\text{pull}}$).</li><li>Urutan evaluasi: ukur atau cek arus minimum untuk menarik beban dari celah maksimum.</li><li>Batasan desain dan mitigasi: turunkan tegangan/arus ke level holding setelah plunger dipastikan duduk rapat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena induktansi tinggi dan reluktansi minimum saat tertutup, daya tahan ($P_{\text{hold}}$) bisa turun hingga $10$–$25\%$ daya tarik awal ($P_{\text{pull}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur atau cek arus minimum untuk menarik beban dari celah maksimum; 2. Turunkan tegangan/arus ke level holding setelah plunger dipastikan duduk rapat; 3. Sisakan margin aman agar getaran mesin tidak melepaskan plunger.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid 24 V beresistansi $12\ \Omega$ menarik daya pull-in $48$ W. Jika tegangan diturunkan ke holding $12$ V ($50\%$ duty PWM), hitung daya tahan rata-rata. <em>Kunci singkat:</em> $P_{\text{hold}} = 12^2 / 12 = 12$ W (penghematan panas $75\%$). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan kumparan ganda mekanik (pull & hold coil internal).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Waktu respons tarik (pull-in) dan lepas (drop-out)</em>, subbab ini menjadi fondasi langsung untuk <em>Rangkaian peak-and-hold PWM economizer</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menurunkan tegangan ke level holding terlalu cepat sebelum plunger benar-benar selesai menutup.</p>

  </details>

  <details>
  <summary><h3>B. Rangkaian peak-and-hold PWM economizer</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada merancang urutan waktu pulsa penuh lalu modulasi PWM untuk mengurangi panas koil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang urutan waktu pulsa penuh lalu modulasi PWM untuk mengurangi panas koil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Driver economizer memberi duty cycle $100\%$ selama $t_{\text{pull}}$ (umumnya 50–300 ms) lalu beralih ke PWM frekuensi tinggi (mis.</li><li>Urutan evaluasi: tetapkan $t_{\text{pull}}$ sebesar $2$–$3\times$ waktu tutup terburuk.</li><li>Batasan desain dan mitigasi: pilih frekuensi PWM cukup tinggi agar riak arus kecil dan tak berisik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Driver economizer memberi duty cycle $100\%$ selama $t_{\text{pull}}$ (umumnya 50–300 ms) lalu beralih ke PWM frekuensi tinggi (mis. 1–20 kHz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan $t_{\text{pull}}$ sebesar $2$–$3\times$ waktu tutup terburuk; 2. Pilih frekuensi PWM cukup tinggi agar riak arus kecil dan tak berisik; 3. Pastikan dioda freewheeling terpasang agar arus mengalir mulus selama jeda PWM off.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid memiliki waktu tutup maksimum 40 ms pada tegangan rendah. Berapa durasi $t_{\text{pull}}$ aman yang disarankan sebelum PWM turun ke duty 40%? <em>Kunci singkat:</em> Sekitar $100$–$120$ ms. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain skematik ASIC driver peak-and-hold spesifik vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan kebutuhan arus tarik awal dan arus tahan</em>, subbab ini menjadi fondasi langsung untuk <em>Economizer pasif berbasis kapasitor dan resistor seri</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur frekuensi PWM economizer pada 50–100 Hz sehingga solenoid bergetar dan mendengung keras.</p>

  </details>

  <details>
  <summary><h3>C. Economizer pasif berbasis kapasitor dan resistor seri</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mengevaluasi solusi ekonomizer sederhana tanpa mikrokontroler untuk beban DC tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi solusi ekonomizer sederhana tanpa mikrokontroler untuk beban DC tetap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Resistor seri membatasi arus holding, sementara kapasitor paralel menembakkan arus penuh sesaat ketika sakelar ditutup.</li><li>Urutan evaluasi: hitung resistor seri $R_s$ untuk menghasilkan arus holding target.</li><li>Batasan desain dan mitigasi: pilih kapasitor $C$ dengan konstanta waktu $\tau = (R_{\text{coil}} \parallel R_s) C$ yang mencakup waktu tarik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor seri membatasi arus holding, sementara kapasitor paralel menembakkan arus penuh sesaat ketika sakelar ditutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung resistor seri $R_s$ untuk menghasilkan arus holding target; 2. Pilih kapasitor $C$ dengan konstanta waktu $\tau = (R_{\text{coil}} \parallel R_s) C$ yang mencakup waktu tarik; 3. Pastikan rating daya resistor memadai untuk disipasi kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid $R_{\text{coil}}=20\ \Omega$ diberi resistor seri $R_s=20\ \Omega$ pada suplai 24 V. Hitung arus holding dan daya yang dibuang pada resistor seri. <em>Kunci singkat:</em> $I_{\text{hold}}=0{,}6$ A; $P_{R_s}=7{,}2$ W. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas economizer kontaktor AC dengan kontak bantu pemutus otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rangkaian peak-and-hold PWM economizer</em>, subbab ini menjadi fondasi langsung untuk <em>Over-excitation terkendali untuk peningkatan kecepatan</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor 1 W kecil untuk rangkaian economizer pasif sehingga resistor terbakar akibat daya kontinu beberapa watt.</p>

  </details>

  <details>
  <summary><h3>D. Over-excitation terkendali untuk peningkatan kecepatan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada meningkatkan tegangan pulsa awal sesaat untuk memperpendek waktu respons mekanik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan tegangan pulsa awal sesaat untuk memperpendek waktu respons mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Tegangan lebih $V_{\text{over}} = 2$–$3 \times V_n$ mempercepat laju naik arus $di/dt = V_{\text{over}}/L$ secara proporsional.</li><li>Urutan evaluasi: periksa batas tegangan isolasi kawat email dan perlindungan driver.</li><li>Batasan desain dan mitigasi: batasi durasi pulsa ketat agar energi $I^2Rt$ tidak merusak koil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan lebih $V_{\text{over}} = 2$–$3 \times V_n$ mempercepat laju naik arus $di/dt = V_{\text{over}}/L$ secara proporsional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa batas tegangan isolasi kawat email dan perlindungan driver; 2. Batasi durasi pulsa ketat agar energi $I^2Rt$ tidak merusak koil; 3. Segera kembalikan ke arus holding setelah langkah tuntas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid 12 V dijalankan dengan pulsa over-excitation 24 V selama 20 ms lalu turun ke PWM holding 8 V ekuivalen. Apa manfaat utamanya? <em>Kunci singkat:</em> Gaya awal dan laju naik arus meningkat tajam sehingga aktuasi jauh lebih cepat tanpa overheat. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan konverter boost internal driver.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Economizer pasif berbasis kapasitor dan resistor seri</em>, subbab ini menjadi fondasi langsung untuk <em>Deteksi otomatis posisi tertutup lewat arus (drop dip)</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal kendali macet di kondisi tegangan over-excitation sehingga koil terbakar dalam hitungan detik.</p>

  </details>

  <details>
  <summary><h3>E. Deteksi otomatis posisi tertutup lewat arus (drop dip)</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mengenali tanda listrik berupa cekungan arus (current dip) saat plunger selesai menempel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tanda listrik berupa cekungan arus (current dip) saat plunger selesai menempel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Saat plunger bergerak mendekati kutub, induktansi melonjak cepat dan menghasilkan EMF gerak balik yang membuat arus turun sesaat.</li><li>Urutan evaluasi: rekam arus kumparan memakai resistor shunt saat penyalaan pertama.</li><li>Batasan desain dan mitigasi: identifikasi titik minimum lokal (dip) sesaat sebelum arus naik kembali ke mantap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat plunger bergerak mendekati kutub, induktansi melonjak cepat dan menghasilkan EMF gerak balik yang membuat arus turun sesaat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam arus kumparan memakai resistor shunt saat penyalaan pertama; 2. Identifikasi titik minimum lokal (dip) sesaat sebelum arus naik kembali ke mantap; 3. Gunakan titik tersebut untuk memastikan aktuasi berhasil atau memicu PWM holding.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa cekungan arus pada osiloskop menjadi bukti andal bahwa plunger solenoid benar-benar bergerak dan tidak macet? <em>Kunci singkat:</em> Karena hanya gerak plunger yang mengubah induktansi $dL/dt$ dan memunculkan gaya gerak listrik balik. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrosesan sinyal digital FFT untuk deteksi keausan plunger.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Over-excitation terkendali untuk peningkatan kecepatan</em>, subbab ini menjadi fondasi langsung untuk <em>Definisi duty cycle 100%, 50%, 25%, dan 10%</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan perintah output PLC semata tanpa memverifikasi arus dip pada proses penyortiran kritis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Siklus kerja (duty cycle) dan batas termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Siklus kerja (duty cycle) dan batas termal melalui rangkaian materi: Definisi duty cycle 100%, 50%, 25%, dan 10%, Kenaikan resistansi tembaga akibat pemanasan koil, Pengaruh bahan dudukan terhadap pelepasan panas, Perlindungan termal dengan sekering termal dan sensor NTC, Perhitungan daya disipasi ekuivalen pada siklus tak seragam.</p>

  <details>
  <summary><h3>A. Definisi duty cycle 100%, 50%, 25%, dan 10%</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mengonversi pola hidup-mati aktuator menjadi persentase duty cycle yang sepadan dengan katalog.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi pola hidup-mati aktuator menjadi persentase duty cycle yang sepadan dengan katalog.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Duty cycle $D = \frac{t_{\text{ON}}}{t_{\text{ON}} + t_{\text{OFF}}} \times 100\%$, disertai batas waktu menyala maksimum $t_{\text{ON,max}}$.</li><li>Urutan evaluasi: catat durasi aktif $t_{\text{ON}}$ dan jeda mati $t_{\text{OFF}}$.</li><li>Batasan desain dan mitigasi: hitung rasio $D$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Duty cycle $D = \frac{t_{\text{ON}}}{t_{\text{ON}} + t_{\text{OFF}}} \times 100\%$, disertai batas waktu menyala maksimum $t_{\text{ON,max}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat durasi aktif $t_{\text{ON}}$ dan jeda mati $t_{\text{OFF}}$; 2. Hitung rasio $D$; 3. Pastikan $t_{\text{ON}} \le t_{\text{ON,max}}$ katalog agar suhu tidak melampaui kelas isolasi sebelum jeda pendinginan tiba.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid menyala 5 detik lalu mati 15 detik secara berulang. Hitung persentase duty cycle dan bandingkan dengan kasus menyala 500 detik lalu mati 1.500 detik. <em>Kunci singkat:</em> Keduanya $D=25\%$, tetapi kasus 500 detik dapat overheat jika melampaui $t_{\text{ON,max}}$ katalog. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan konveksi paksa kipas terpisah untuk solenoid.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Deteksi otomatis posisi tertutup lewat arus (drop dip)</em>, subbab ini menjadi fondasi langsung untuk <em>Kenaikan resistansi tembaga akibat pemanasan koil</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih solenoid duty 25% untuk operasi 5 menit ON tanpa mengecek batas durasi ON maksimum katalog.</p>

  </details>

  <details>
  <summary><h3>B. Kenaikan resistansi tembaga akibat pemanasan koil</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung penurunan arus dan gaya tarik saat solenoid telah mencapai suhu kerja panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan arus dan gaya tarik saat solenoid telah mencapai suhu kerja panas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Resistansi tembaga $R(T) = R_{20}[1 + \alpha_{\text{Cu}}(T - 20)]$ dengan $\alpha_{\text{Cu}} \approx 0{,}00393\ /\text{K}$.</li><li>Urutan evaluasi: hitung resistansi panas pada suhu kerja maksimum (mis. $100^\circ\text{C}$).</li><li>Batasan desain dan mitigasi: evaluasi arus panas $I_{\text{panas}} = V / R(T)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi tembaga $R(T) = R_{20}[1 + \alpha_{\text{Cu}}(T - 20)]$ dengan $\alpha_{\text{Cu}} \approx 0{,}00393\ /\text{K}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung resistansi panas pada suhu kerja maksimum (mis. $100^\circ\text{C}$); 2. Evaluasi arus panas $I_{\text{panas}} = V / R(T)$; 3. Cek bahwa gaya tarik pada kondisi panas dan tegangan suplai minimum ($-10\%$) tetap memadai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kumparan tembaga memiliki $R_{20}=10\ \Omega$ pada $20^\circ\text{C}$. Hitung resistansi dan arusnya pada catu 24 V ketika suhu koil naik menjadi $100^\circ\text{C}$. <em>Kunci singkat:</em> $R_{100}\approx 13{,}14\ \Omega$; arus turun dari $2{,}4$ A menjadi $1{,}83$ A. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan koefisien resistivitas untuk kawat aluminium.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Definisi duty cycle 100%, 50%, 25%, dan 10%</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh bahan dudukan terhadap pelepasan panas</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji keandalan solenoid hanya pada kondisi dingin 5 menit pertama sehingga gagal bekerja setelah mesin panas.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh bahan dudukan terhadap pelepasan panas</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memanfaatkan rangka logam mesin sebagai penyerap panas (heatsink) bagi solenoid.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan rangka logam mesin sebagai penyerap panas (heatsink) bagi solenoid.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Katalog sering menguji solenoid di atas pelat aluminium atau baja berukuran tertentu.</li><li>Urutan evaluasi: periksa syarat heatsink pada lembar data vendor.</li><li>Batasan desain dan mitigasi: gunakan pelat logam rata dengan kontak termal baik untuk solenoid duty tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Katalog sering menguji solenoid di atas pelat aluminium atau baja berukuran tertentu; pemasangan di plastik menurunkan daya tahan termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa syarat heatsink pada lembar data vendor; 2. Gunakan pelat logam rata dengan kontak termal baik untuk solenoid duty tinggi; 3. Terapkan derating daya bila dipasang menggantung di udara bebas atau penutup plastik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid duty 100% yang diuji katalog di atas pelat baja tebal dipasang pada braket akrilik. Apa dampaknya terhadap suhu koil? <em>Kunci singkat:</em> Pembuangan panas konduksi hilang sehingga suhu lilitan naik drastis melebihi spesifikasi. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi CFD konveksi udara dalam panel tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kenaikan resistansi tembaga akibat pemanasan koil</em>, subbab ini menjadi fondasi langsung untuk <em>Perlindungan termal dengan sekering termal dan sensor NTC</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira angka kenaikan suhu katalog berlaku sama di semua jenis permukaan dudukan.</p>

  </details>

  <details>
  <summary><h3>D. Perlindungan termal dengan sekering termal dan sensor NTC</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mencegah kebakaran atau kerusakan isolasi akibat driver korsleting atau siklus macet.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kebakaran atau kerusakan isolasi akibat driver korsleting atau siklus macet.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Sekering termal satu kali pakai memutus arus secara permanen saat suhu bodi melewati ambang.</li><li>Urutan evaluasi: tempatkan sensor sedekat mungkin dengan sisi luar kumparan.</li><li>Batasan desain dan mitigasi: pilih ambang suhu sedikit di bawah batas kelas isolasi (B $130^\circ\text{C}$, F $155^\circ\text{C}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sekering termal satu kali pakai memutus arus secara permanen saat suhu bodi melewati ambang; NTC/PTC memungkinkan pemulihan otomatis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan sensor sedekat mungkin dengan sisi luar kumparan; 2. Pilih ambang suhu sedikit di bawah batas kelas isolasi (B $130^\circ\text{C}$, F $155^\circ\text{C}$); 3. Hubungkan sinyal sensor ke rangkaian interlok PLC untuk alarm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada solenoid pengunci pintu yang rentan gagal melepas akibat kotoran, proteksi murah mana yang mencegah lelehnya rumah plastik saat koil macet? <em>Kunci singkat:</em> Sekering termal (thermal cutoff) atau termistor PTC seri. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian suhu ruang iklim laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh bahan dudukan terhadap pelepasan panas</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan daya disipasi ekuivalen pada siklus tak seragam</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang hanya sekering arus biasa yang tidak akan putus bila solenoid hanya overheat perlahan pada arus nominal.</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan daya disipasi ekuivalen pada siklus tak seragam</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung daya rata-rata siklus gabungan pull-in, holding, dan istirahat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya rata-rata siklus gabungan pull-in, holding, dan istirahat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Daya rata-rata $P_{\text{avg}} = \frac{\sum P_i t_i}{T_{\text{siklus}}}$, lalu dibandingkan terhadap rating daya kontinu $P_{\text{100\%}}$.</li><li>Urutan evaluasi: pecah satu siklus penuh menjadi segmen aktif puncak, tahan, dan mati.</li><li>Batasan desain dan mitigasi: hitung energi joule tiap segmen ($P_i t_i$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya rata-rata $P_{\text{avg}} = \frac{\sum P_i t_i}{T_{\text{siklus}}}$, lalu dibandingkan terhadap rating daya kontinu $P_{\text{100\%}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah satu siklus penuh menjadi segmen aktif puncak, tahan, dan mati; 2. Hitung energi joule tiap segmen ($P_i t_i$); 3. Bagi total energi dengan periode siklus $T_{\text{siklus}}$ dan beri margin suhu ambien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam siklus 10 s, solenoid menyerap 40 W selama 0,2 s (pull), 8 W selama 4,8 s (hold), dan 0 W selama 5,0 s (off). Hitung daya rata-rata termal. <em>Kunci singkat:</em> $P_{\text{avg}} = (8 + 38{,}4 + 0)/10 = 4{,}64$ W. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika suhu transien jika durasi istirahat berjam-jam.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perlindungan termal dengan sekering termal dan sensor NTC</em>, subbab ini menjadi fondasi langsung untuk <em>Asal lonjakan tegangan induktif saat arus diputus</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata arus alih-alih daya $I^2R$ sehingga pemanasan pulsa tinggi terabaikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Peredaman flyback dioda, Zener, dan snubber</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Peredaman flyback dioda, Zener, dan snubber melalui rangkaian materi: Asal lonjakan tegangan induktif saat arus diputus, Dioda flyback paralel dan trade-off waktu lepas, Peredam dioda-Zener dan TVS untuk pelepasan cepat, Snubber RC dan varistor (MOV) untuk koil AC, Penempatan komponen dan mitigasi EMI kabel koil.</p>

  <details>
  <summary><h3>A. Asal lonjakan tegangan induktif saat arus diputus</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menjelaskan mengapa pemutusan arus kumparan menghasilkan tegangan balik ratusan volt.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pemutusan arus kumparan menghasilkan tegangan balik ratusan volt.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Persamaan induktor $V_L = -L \frac{di}{dt}$.</li><li>Urutan evaluasi: hitung energi magnet tersimpan $W_m = \frac{1}{2} L I^2$.</li><li>Batasan desain dan mitigasi: pastikan selalu ada jalur alternatif bagi arus kumparan saat sakelar terbuka.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan induktor $V_L = -L \frac{di}{dt}$; semakin cepat sakelar memutus arus, semakin tinggi tegangan puncak yang merusak kontak atau transistor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi magnet tersimpan $W_m = \frac{1}{2} L I^2$; 2. Pastikan selalu ada jalur alternatif bagi arus kumparan saat sakelar terbuka; 3. Letakkan komponen peredam sedekat mungkin dengan terminal solenoid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid $L=20$ mH dengan $I=1$ A diputus paksa dalam $\Delta t=10\ \mu$s tanpa peredam. Perkirakan lonjakan tegangan ideal rata-rata. <em>Kunci singkat:</em> $|V_L| \approx 0{,}02 \times 1 / 10^{-5} = 2.000$ V. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kapasitansi parasit antar-lilitan secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan daya disipasi ekuivalen pada siklus tak seragam</em>, subbab ini menjadi fondasi langsung untuk <em>Dioda flyback paralel dan trade-off waktu lepas</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solenoid 24 V aman dikendalikan langsung oleh output transistor PLC tanpa peredam induktif.</p>

  </details>

  <details>
  <summary><h3>B. Dioda flyback paralel dan trade-off waktu lepas</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memilih rating dioda freewheeling dan memahami mengapa ia memperlambat pelepas mekanik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rating dioda freewheeling dan memahami mengapa ia memperlambat pelepas mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Dioda paralel mengunci tegangan balik sekitar $-0{,}7$ V sehingga energi $W_m$ luruh lambat hanya melalui resistansi koil ($\tau = L/R$).</li><li>Urutan evaluasi: pilih dioda dengan arus maju puncak $I_F \ge I_{\text{sol}}$ dan tegangan balik $V_R \ge 2 V_{\text{bus}}$.</li><li>Batasan desain dan mitigasi: pasang katoda ke sisi positif suplai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dioda paralel mengunci tegangan balik sekitar $-0{,}7$ V sehingga energi $W_m$ luruh lambat hanya melalui resistansi koil ($\tau = L/R$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih dioda dengan arus maju puncak $I_F \ge I_{\text{sol}}$ dan tegangan balik $V_R \ge 2 V_{\text{bus}}$; 2. Pasang katoda ke sisi positif suplai; 3. Gunakan hanya pada beban yang tidak menuntut waktu lepas ultra-cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika katoda dan anoda dioda flyback terpasang terbalik paralel pada solenoid DC 24 V, apa yang langsung terjadi saat daya dinyalakan? <em>Kunci singkat:</em> Terjadi hubung singkat langsung ke catu daya yang membakar dioda atau sakelar. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan driver high-side terintegrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Asal lonjakan tegangan induktif saat arus diputus</em>, subbab ini menjadi fondasi langsung untuk <em>Peredam dioda-Zener dan TVS untuk pelepasan cepat</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dioda flyback lambat pada rem pengaman sehingga waktu jeda jatuh beban menjadi terlalu lama.</p>

  </details>

  <details>
  <summary><h3>C. Peredam dioda-Zener dan TVS untuk pelepasan cepat</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mempercepat peluruhan arus magnetik sambil tetap melindungi transistor dari tegangan berlebih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempercepat peluruhan arus magnetik sambil tetap melindungi transistor dari tegangan berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Tegangan pembuangan meningkat menjadi $V_Z + V_F$, sehingga laju penurunan arus $-di/dt = (V_Z + I R)/L$ jauh lebih cepat.</li><li>Urutan evaluasi: pilih $V_Z$ agar tegangan total $V_{\text{sup}} + V_Z$ masih di bawah rating aman MOSFET/transistor.</li><li>Batasan desain dan mitigasi: pasang dioda biasa seri dengan Zener (atau pakai TVS dua arah) agar arus tak bocor saat ON.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan pembuangan meningkat menjadi $V_Z + V_F$, sehingga laju penurunan arus $-di/dt = (V_Z + I R)/L$ jauh lebih cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih $V_Z$ agar tegangan total $V_{\text{sup}} + V_Z$ masih di bawah rating aman MOSFET/transistor; 2. Pasang dioda biasa seri dengan Zener (atau pakai TVS dua arah) agar arus tak bocor saat ON; 3. Verifikasi daya pulsa TVS terhadap energi $W_m$ dan frekuensi switching.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid 24 V memakai MOSFET 100 V dan dioda Zener 36 V seri dengan dioda biasa. Hitung tegangan drain puncak dan perbandingan kecepatan lepas kasar terhadap dioda biasa (0,7 V). <em>Kunci singkat:</em> $V_{\text{drain}} \approx 60{,}7$ V (aman); peluruhan jauh lebih cepat (~50× tegangan clamp). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan impedansi termal TVS pada repetisi ratusan kHz.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Dioda flyback paralel dan trade-off waktu lepas</em>, subbab ini menjadi fondasi langsung untuk <em>Snubber RC dan varistor (MOV) untuk koil AC</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang dioda Zener tanpa dioda pemblokir seri sehingga arus mengalir terbalik terus saat solenoid ON.</p>

  </details>

  <details>
  <summary><h3>D. Snubber RC dan varistor (MOV) untuk koil AC</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memilih komponen penekan transien untuk kontaktor dan solenoid yang dicatu arus bolak-balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih komponen penekan transien untuk kontaktor dan solenoid yang dicatu arus bolak-balik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Dioda DC tidak dapat dipasang pada suplai AC.</li><li>Urutan evaluasi: untuk MOV, pilih tegangan kerja kontinu AC sedikit di atas tegangan saluran maksimum (mis. 275 V AC untuk jala-jala 230 V).</li><li>Batasan desain dan mitigasi: untuk RC snubber, pasang kapasitor kelas X2/Y2 seri resistor flameproof.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dioda DC tidak dapat dipasang pada suplai AC; pilihan standar adalah snubber RC seri atau MOV (Metal Oxide Varistor).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk MOV, pilih tegangan kerja kontinu AC sedikit di atas tegangan saluran maksimum (mis. 275 V AC untuk jala-jala 230 V); 2. Untuk RC snubber, pasang kapasitor kelas X2/Y2 seri resistor flameproof; 3. Waspadai arus bocor kecil RC snubber yang bisa menahan relay sangat sensitif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kontaktor 230 V AC diberi snubber RC. Risiko apa yang harus diperiksa bila digunakan bersama solid-state relay (SSR) berdaya kecil? <em>Kunci singkat:</em> Arus bocor kapasitor RC (plus snubber internal SSR) bisa membuat koil kecil gagal lepas. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian surja petir IEC 61000-4-5 penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peredam dioda-Zener dan TVS untuk pelepasan cepat</em>, subbab ini menjadi fondasi langsung untuk <em>Penempatan komponen dan mitigasi EMI kabel koil</em>. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang dioda flyback polaritas tunggal pada koil AC 230 V sehingga langsung meledak saat setengah siklus negatif.</p>

  </details>

  <details>
  <summary><h3>E. Penempatan komponen dan mitigasi EMI kabel koil</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menempatkan peredam sedekat mungkin dengan sumber transien untuk menekan radiasi kabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan peredam sedekat mungkin dengan sumber transien untuk menekan radiasi kabel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Loop arus flyback yang panjang bertindak seperti antena pemancar derau elektromagnetik.</li><li>Urutan evaluasi: pasang modul penekan (dioda/RC/MOV) langsung di terminal bodi solenoid atau soket DIN.</li><li>Batasan desain dan mitigasi: pilin pasangan kabel daya koil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Loop arus flyback yang panjang bertindak seperti antena pemancar derau elektromagnetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang modul penekan (dioda/RC/MOV) langsung di terminal bodi solenoid atau soket DIN; 2. Pilin pasangan kabel daya koil; 3. Pisahkan jalur kabel solenoid dari jalur sensor analog dan komunikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi memasang dioda flyback di dalam kabinet PLC sejauh 8 m dari katup solenoid. Mengapa gangguan masih muncul pada sensor dekat katup? <em>Kunci singkat:</em> Induktansi dan radiasi kabel 8 m tetap memancarkan lonjakan transien saat diputus. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian emisi radiasi ruang semi-anechoic.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Snubber RC dan varistor (MOV) untuk koil AC</em>, subbab ini menjadi fondasi langsung untuk <em>Arus inrush dan arus sealed pada solenoid AC</em>. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kabel solenoid AC tanpa snubber bersama kabel thermokopel di dalam satu konduit logam sempit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Solenoid AC versus DC dan shading coil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Solenoid AC versus DC dan shading coil melalui rangkaian materi: Arus inrush dan arus sealed pada solenoid AC, Risiko terbakar akibat plunger AC macet terbuka, Fungsi cincin bayangan (shading coil) untuk menekan dengung, Inti laminasi baja silikon vs inti baja pejal, Pemilihan praktis AC versus DC untuk mesin industri.</p>

  <details>
  <summary><h3>A. Arus inrush dan arus sealed pada solenoid AC</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memahami mengapa solenoid AC menarik arus jauh lebih besar saat terbuka dibanding saat menutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa solenoid AC menarik arus jauh lebih besar saat terbuka dibanding saat menutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Pada AC, impedansi didominasi reaktansi induktif $Z = \sqrt{R^2 + (2\pi f L)^2}$.</li><li>Urutan evaluasi: ukur atau cek rating inrush VA dan sealed VA pada katalog kontaktor/solenoid.</li><li>Batasan desain dan mitigasi: pastikan ukuran trafo kendali sanggup menanggung lonjakan inrush.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada AC, impedansi didominasi reaktansi induktif $Z = \sqrt{R^2 + (2\pi f L)^2}$; saat celah terbuka $L$ kecil sehingga arus inrush mencapai $5$–$10\times I_{\text{sealed}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur atau cek rating inrush VA dan sealed VA pada katalog kontaktor/solenoid; 2. Pastikan ukuran trafo kendali sanggup menanggung lonjakan inrush; 3. Jangan pernah membiarkan plunger AC macet terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid AC memiliki resistansi $R=20\ \Omega$, induktansi terbuka $L_1=0{,}1$ H, dan tertutup $L_2=0{,}8$ H pada $50$ Hz. Hitung rasio impedansi tertutup terhadap terbuka. <em>Kunci singkat:</em> $Z_1\approx 37{,}2\ \Omega$; $Z_2\approx 252{,}1\ \Omega$ (rasio $\approx 6{,}8\times$). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan faktor daya sesaat koil AC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penempatan komponen dan mitigasi EMI kabel koil</em>, subbab ini menjadi fondasi langsung untuk <em>Risiko terbakar akibat plunger AC macet terbuka</em>. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan ukuran trafo kontrol hanya dari daya sealed VA sehingga tegangan jatuh saat beberapa kontaktor menarik bersamaan.</p>

  </details>

  <details>
  <summary><h3>B. Risiko terbakar akibat plunger AC macet terbuka</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menjelaskan mengapa solenoid AC cepat rusak sementara solenoid DC tetap pada arus tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa solenoid AC cepat rusak sementara solenoid DC tetap pada arus tetap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Pada DC, arus dibatasi resistansi $R$ sehingga tidak berubah saat macet.</li><li>Urutan evaluasi: pastikan mekanisme bebas dari serpihan logam atau beban melebihi gaya tarik.</li><li>Batasan desain dan mitigasi: hindari jatuh tegangan ekstrem yang membuat solenoid mendengung tanpa menutup rapat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada DC, arus dibatasi resistansi $R$ sehingga tidak berubah saat macet; pada AC, macet terbuka mempertahankan arus inrush besar terus-menerus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan mekanisme bebas dari serpihan logam atau beban melebihi gaya tarik; 2. Hindari jatuh tegangan ekstrem yang membuat solenoid mendengung tanpa menutup rapat; 3. Gunakan sekering cepat atau pelindung termal koil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa solenoid AC 230 V terbakar dalam hitungan menit saat kotoran mengganjal plunger 3 mm sebelum menutup? <em>Kunci singkat:</em> Celah udara menjaga impedansi $L$ tetap rendah sehingga arus inrush besar terus mengalir. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur uji ketahanan mekanik jutaan siklus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arus inrush dan arus sealed pada solenoid AC</em>, subbab ini menjadi fondasi langsung untuk <em>Fungsi cincin bayangan (shading coil) untuk menekan dengung</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan solenoid AC tetap bertenaga sambil mencari penyebab mekanisme tidak mau bergerak penuh.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi cincin bayangan (shading coil) untuk menekan dengung</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menjelaskan mekanisme pergeseran fasa fluks agar gaya tarik AC tidak jatuh ke nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme pergeseran fasa fluks agar gaya tarik AC tidak jatuh ke nol.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Tanpa shading coil, gaya AC berdenyut pada frekuensi $2f$ ($100$ Hz pada jala-jala 50 Hz) dan menyentuh nol dua kali tiap siklus.</li><li>Urutan evaluasi: periksa kondisi cincin tembaga/kuningan kecil di wajah kutub inti laminasi.</li><li>Batasan desain dan mitigasi: bersihkan permukaan kutub dari karat dan oli lengket.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa shading coil, gaya AC berdenyut pada frekuensi $2f$ ($100$ Hz pada jala-jala 50 Hz) dan menyentuh nol dua kali tiap siklus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kondisi cincin tembaga/kuningan kecil di wajah kutub inti laminasi; 2. Bersihkan permukaan kutub dari karat dan oli lengket; 3. Jika dengung keras muncul pada solenoid lama, periksa retaknya shading coil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jala-jala listrik 50 Hz, berapa frekuensi denyutan getaran mekanik apabila cincin shading coil solenoid AC putus? <em>Kunci singkat:</em> $2 \times 50 = 100$ Hz (mendengung keras). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain dimensi resistansi optimal cincin tembaga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Risiko terbakar akibat plunger AC macet terbuka</em>, subbab ini menjadi fondasi langsung untuk <em>Inti laminasi baja silikon vs inti baja pejal</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikis permukaan kutub besi dengan kikir kasar untuk menghilangkan karat sehingga celah udara bertambah dan dengung makin parah.</p>

  </details>

  <details>
  <summary><h3>D. Inti laminasi baja silikon vs inti baja pejal</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada membandingkan kebutuhan laminasi inti untuk menekan rugi arus eddy pada arus bolak-balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kebutuhan laminasi inti untuk menekan rugi arus eddy pada arus bolak-balik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Rugi arus eddy sebanding dengan kuadrat ketebalan laminasi dan frekuensi ($P_e \propto t^2 f^2 B^2$).</li><li>Urutan evaluasi: gunakan inti laminasi tipis terisolasi untuk solenoid AC guna menghindari panas inti.</li><li>Batasan desain dan mitigasi: gunakan inti pejal atau besi lunak murah untuk DC murni.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi arus eddy sebanding dengan kuadrat ketebalan laminasi dan frekuensi ($P_e \propto t^2 f^2 B^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan inti laminasi tipis terisolasi untuk solenoid AC guna menghindari panas inti; 2. Gunakan inti pejal atau besi lunak murah untuk DC murni; 3. Waspadai korosi antar-lapisan laminasi pada area lembap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apa akibatnya jika sebuah koil AC 230 V dipasang pada bodi inti baja pejal bekas solenoid DC? <em>Kunci singkat:</em> Arus eddy masif cepat memanaskan inti besi hingga merusak isolasi koil dan mengurangi gaya tarik. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas material ferit lunak untuk frekuensi kHz.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Fungsi cincin bayangan (shading coil) untuk menekan dengung</em>, subbab ini menjadi fondasi langsung untuk <em>Pemilihan praktis AC versus DC untuk mesin industri</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar plunger solenoid DC ke rangka solenoid AC karena dimensi luarnya kebetulan pas.</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan praktis AC versus DC untuk mesin industri</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memutuskan jenis suplai koil berdasarkan keandalan, keselamatan tegangan, dan kecepatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan jenis suplai koil berdasarkan keandalan, keselamatan tegangan, dan kecepatan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Solenoid DC lebih tenang, aman terhadap macet, mudah di-economizer, dan cocok untuk kontrol PLC 24 V.</li><li>Urutan evaluasi: utamakan 24 V DC untuk aktuator mesin kecil-menengah demi keselamatan teknisi dan kompatibilitas PLC.</li><li>Batasan desain dan mitigasi: perhitungkan jatuh tegangan kabel jika jarak sangat jauh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solenoid DC lebih tenang, aman terhadap macet, mudah di-economizer, dan cocok untuk kontrol PLC 24 V; AC cocok untuk kontaktor besar berbiaya rendah tanpa catu DC besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Utamakan 24 V DC untuk aktuator mesin kecil-menengah demi keselamatan teknisi dan kompatibilitas PLC; 2. Perhitungkan jatuh tegangan kabel jika jarak sangat jauh; 3. Gunakan koil AC 110/230 V hanya bila catu DC tidak efisien atau jarak sangat panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengemas baru memakai PLC 24 V DC dan 12 katup solenoid dalam area kompak. Jenis koil mana yang paling rasional? <em>Kunci singkat:</em> 24 V DC dengan penekan flyback/TVS (bebas dengung, aman disentuh, dan tahan macet). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem jembatan penyearah internal pada koil AC-rectified.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Inti laminasi baja silikon vs inti baja pejal</em>, subbab ini menjadi fondasi langsung untuk <em>Perbandingan lead screw, ball screw, dan roller screw</em>. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur suplai AC dan DC pada soket konektor DIN yang identik tanpa pelabelan tegas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Aktuator linier listrik dan mekanisme ulir</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Aktuator linier listrik dan mekanisme ulir melalui rangkaian materi: Perbandingan lead screw, ball screw, dan roller screw, Perhitungan torsi, gaya dorong, dan kecepatan linier, Batas tekuk kolom (Euler buckling) pada batang panjang, Kecepatan kritis putaran ulir (whirling speed), Umur pakai kelelahan L10 pada ball screw.</p>

  <details>
  <summary><h3>A. Perbandingan lead screw, ball screw, dan roller screw</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memilih mekanisme pengubah gerak putar menjadi linier berdasarkan efisiensi, presisi, dan beban.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih mekanisme pengubah gerak putar menjadi linier berdasarkan efisiensi, presisi, dan beban.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Efisiensi tipikal: lead screw (trapesium/ACME) $30$–$50\%$ (sering self-locking), ball screw $85$–$95\%$, roller screw hingga $90\%$ dengan kapasitas beban sangat tinggi.</li><li>Urutan evaluasi: pilih lead screw untuk biaya rendah, kecepatan lambat, dan kemampuan mengunci diri.</li><li>Batasan desain dan mitigasi: pilih ball screw untuk efisiensi tinggi, siklus cepat, dan presisi posisi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi tipikal: lead screw (trapesium/ACME) $30$–$50\%$ (sering self-locking), ball screw $85$–$95\%$, roller screw hingga $90\%$ dengan kapasitas beban sangat tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih lead screw untuk biaya rendah, kecepatan lambat, dan kemampuan mengunci diri; 2. Pilih ball screw untuk efisiensi tinggi, siklus cepat, dan presisi posisi; 3. Wajib tambahkan rem pada sumbu vertikal ball screw.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aktuator vertikal mengangkat 500 N memakai ball screw ($\eta=0{,}90$) vs lead screw ($\eta=0{,}40$). Manakah yang akan jatuh sendiri saat daya motor mati? <em>Kunci singkat:</em> Ball screw pasti jatuh sendiri (back-drivable); lead screw umumnya menahan beban (periksa sudut lead dan gesekan). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manufaktur penguliran presisi kelas C0–C7.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemilihan praktis AC versus DC untuk mesin industri</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan torsi, gaya dorong, dan kecepatan linier</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan lead screw efisiensi rendah untuk siklus kerja kontinu kecepatan tinggi sehingga mur plastik cepat meleleh.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan torsi, gaya dorong, dan kecepatan linier</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung kebutuhan motor dari target gaya dorong dan kecepatan batang aktuator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan motor dari target gaya dorong dan kecepatan batang aktuator.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Kecepatan $v = (n / 60)\,p_s$ dan torsi motor $T = \frac{F p_s}{2\pi \eta i}$ (abaikan inersia).</li><li>Urutan evaluasi: tentukan gaya dorong puncak $F$ dan kecepatan linier $v$.</li><li>Batasan desain dan mitigasi: pilih pitch ulir $p_s$ dan rasio gearbox $i$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan $v = (n / 60)\,p_s$ dan torsi motor $T = \frac{F p_s}{2\pi \eta i}$ (abaikan inersia).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan gaya dorong puncak $F$ dan kecepatan linier $v$; 2. Pilih pitch ulir $p_s$ dan rasio gearbox $i$; 3. Hitung torsi motor $T$ dan daya listrik masukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aktuator linier mendorong $F=1.500$ N pada kecepatan $v=0{,}05$ m/s dengan ball screw $p_s=0{,}005$ m dan $\eta=0{,}85$ (tanpa gearbox). Hitung torsi dan putaran motor. <em>Kunci singkat:</em> $n=600$ rpm; $T\approx 1{,}40$ N·m. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan gesekan seal batang anti-air IP66.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbandingan lead screw, ball screw, dan roller screw</em>, subbab ini menjadi fondasi langsung untuk <em>Batas tekuk kolom (Euler buckling) pada batang panjang</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor $2\pi$ atau efisiensi mekanik sehingga gaya dorong katalog tidak tercapai.</p>

  </details>

  <details>
  <summary><h3>C. Batas tekuk kolom (Euler buckling) pada batang panjang</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memverifikasi bahwa gaya tekan tidak menekuk batang ulir panjang saat langkah penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa gaya tekan tidak menekuk batang ulir panjang saat langkah penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Beban kritis Euler $F_{\text{cr}} = \frac{\pi^2 E I}{(K L)^2}$ dengan $I = \pi d_r^4 / 64$ ($d_r$ diameter akar ulir) dan faktor $K$ tergantung tumpuan ujung.</li><li>Urutan evaluasi: ambil panjang tekan maksimum $L$ saat aktuator memanjang penuh.</li><li>Batasan desain dan mitigasi: tentukan faktor ujung $K$ (2,0 fixed-free.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban kritis Euler $F_{\text{cr}} = \frac{\pi^2 E I}{(K L)^2}$ dengan $I = \pi d_r^4 / 64$ ($d_r$ diameter akar ulir) dan faktor $K$ tergantung tumpuan ujung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil panjang tekan maksimum $L$ saat aktuator memanjang penuh; 2. Tentukan faktor ujung $K$ (2,0 fixed-free; 1,0 pinned-pinned; 0,5 fixed-fixed); 3. Pastikan gaya kerja maksimum jauh di bawah $F_{\text{cr}}$ (faktor keamanan minimal $2$–$3$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batang baja ($E=200$ GPa) berdiameter akar $d_r=16$ mm ($I\approx 3{,}22\times 10^{-9}\ \text{m}^4$) sepanjang $L=1{,}0$ m dengan tumpuan pinned-pinned ($K=1{,}0$). Hitung beban tekuk kritis Euler. <em>Kunci singkat:</em> $F_{\text{cr}}=\pi^2 (2\times 10^{11})(3{,}22\times 10^{-9})/1^2 \approx 6.356$ N (beban aman $SF=3$: $\approx 2.119$ N). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis tekuk non-linier Johnson untuk kolom sangat pendek.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan torsi, gaya dorong, dan kecepatan linier</em>, subbab ini menjadi fondasi langsung untuk <em>Kecepatan kritis putaran ulir (whirling speed)</em>. <em>Sumber:</em> ISO 3408-5 (<em>Ball screws — Part 5: Static and dynamic axial load ratings and operational life</em>) &amp; Budynas-Nisbett, <em>Shigley's Mechanical Engineering Design</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang ujung depan batang aktuator panjang tanpa pemandu beban samping sehingga langsung melengkung saat mendorong.</p>

  </details>

  <details>
  <summary><h3>D. Kecepatan kritis putaran ulir (whirling speed)</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memastikan kecepatan putar motor tidak memicu resonansi lentur pada batang ulir panjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan kecepatan putar motor tidak memicu resonansi lentur pada batang ulir panjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Kecepatan kritis $n_{\text{cr}} \propto \frac{d_r}{L^2} \times \text{faktor tumpuan}$.</li><li>Urutan evaluasi: evaluasi panjang bebas ulir di antara kedua bantalan penyangga.</li><li>Batasan desain dan mitigasi: gunakan dukungan fixed-supported atau fixed-fixed untuk menaikkan $n_{\text{cr}}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan kritis $n_{\text{cr}} \propto \frac{d_r}{L^2} \times \text{faktor tumpuan}$; batas kerja aman umumnya $n_{\text{max}} \le 0{,}8\,n_{\text{cr}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi panjang bebas ulir di antara kedua bantalan penyangga; 2. Gunakan dukungan fixed-supported atau fixed-fixed untuk menaikkan $n_{\text{cr}}$; 3. Naikkan pitch ulir atau diameter jika putaran masih mendekati batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ulir fixed-supported memiliki $n_{\text{cr}}=3.200$ rpm pada panjang $L=1{,}0$ m, hitung $n_{\text{cr}}$ baru dan batas aman $0{,}8\,n_{\text{cr}}$ jika panjang diperbesar menjadi $L=1{,}25$ m. <em>Kunci singkat:</em> $n_{\text{cr}}=3.200/(1{,}25)^2=2.048$ rpm; batas aman $1.638$ rpm. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme mur berputar (rotating nut) khusus langkah sangat panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Batas tekuk kolom (Euler buckling) pada batang panjang</em>, subbab ini menjadi fondasi langsung untuk <em>Umur pakai kelelahan L10 pada ball screw</em>. <em>Sumber:</em> ISO 3408-5 (<em>Ball screws — Part 5: Static and dynamic axial load ratings and operational life</em>) &amp; Budynas-Nisbett, <em>Shigley's Mechanical Engineering Design</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanjangkan langkah katalog aktuator standar tanpa memeriksa turunnya kecepatan kritis secara kuadratik ($1/L^2$).</p>

  </details>

  <details>
  <summary><h3>E. Umur pakai kelelahan L10 pada ball screw</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memperkirakan jarak tempuh atau jumlah siklus sebelum permukaan lintasan bola aus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan jarak tempuh atau jumlah siklus sebelum permukaan lintasan bola aus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Umur pakai $L_{10} = (C_a / F_m)^3 \times 10^6$ putaran, dengan $C_a$ rating beban dinamis aksial dan $F_m$ beban aksial rata-rata kubik.</li><li>Urutan evaluasi: hitung beban aksial ekivalen kubik $F_m$ dari profil langkah.</li><li>Batasan desain dan mitigasi: masukkan rating dinamis $C_a$ katalog ke rumus $L_{10}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Umur pakai $L_{10} = (C_a / F_m)^3 \times 10^6$ putaran, dengan $C_a$ rating beban dinamis aksial dan $F_m$ beban aksial rata-rata kubik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung beban aksial ekivalen kubik $F_m$ dari profil langkah; 2. Masukkan rating dinamis $C_a$ katalog ke rumus $L_{10}$; 3. Konversi juta putaran ke jam atau tahun operasi mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ball screw berating $C_a=10$ kN menerima beban aksial konstan $F_m=5$ kN. Hitung umur pakai nominal dalam jumlah putaran. <em>Kunci singkat:</em> $L_{10} = (10/5)^3 \times 10^6 = 8\times 10^6$ putaran. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup faktor pelumasan terkontaminasi debu keras.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kecepatan kritis putaran ulir (whirling speed)</em>, subbab ini menjadi fondasi langsung untuk <em>Prinsip kerja rem pegas dilepas elektromagnetik</em>. <em>Sumber:</em> ISO 3408-5 (<em>Ball screws — Part 5: Static and dynamic axial load ratings and operational life</em>) &amp; Budynas-Nisbett, <em>Shigley's Mechanical Engineering Design</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan rating beban statis ($C_0$) dapat dipakai sebagai beban kerja siklik harian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Rem magnetik spring-applied (fail-safe)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Rem magnetik spring-applied (fail-safe) melalui rangkaian materi: Prinsip kerja rem pegas dilepas elektromagnetik, Perhitungan torsi rem statis, dinamis, dan faktor keamanan, Kapasitas disipasi energi termal per pengereman darurat, Penyetelan celah udara (air gap) dan kompensasi keausan, Koordinasi urutan waktu rem, drive, dan sumbu vertikal.</p>

  <details>
  <summary><h3>A. Prinsip kerja rem pegas dilepas elektromagnetik</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menjelaskan mengapa rem fail-safe langsung mengunci poros saat daya listrik terputus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa rem fail-safe langsung mengunci poros saat daya listrik terputus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Saat koil mati, pegas menekan cakram gesek ke pelat jangkar (mengerem).</li><li>Urutan evaluasi: verifikasi bahwa rem adalah tipe spring-applied (power-off) untuk fungsi keselamatan.</li><li>Batasan desain dan mitigasi: jangan memakai rem power-on (clutch-brake) sebagai penahan beban gravitasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat koil mati, pegas menekan cakram gesek ke pelat jangkar (mengerem); saat koil diberi daya, medan magnet menarik jangkar sehingga cakram bebas berputar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi bahwa rem adalah tipe spring-applied (power-off) untuk fungsi keselamatan; 2. Jangan memakai rem power-on (clutch-brake) sebagai penahan beban gravitasi; 3. Cek apakah rem dirancang hanya untuk menahan (holding) atau pengereman dinamis (emergency stop).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa rem elektromagnetik tipe power-on dilarang sebagai pengaman utama poros lift atau gantry vertikal? <em>Kunci singkat:</em> Saat listrik padam atau kabel putus, rem tidak mendapat daya sehingga gagal mengunci dan beban jatuh bebas. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rem hidrolik cakram besar untuk turbin angin.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Umur pakai kelelahan L10 pada ball screw</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan torsi rem statis, dinamis, dan faktor keamanan</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rem penahan (holding brake) motor servo untuk mengerem berulang dari 3.000 rpm setiap siklus produksi.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan torsi rem statis, dinamis, dan faktor keamanan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menentukan ukuran torsi rem yang memadai untuk menghentikan inersia dan menahan beban.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ukuran torsi rem yang memadai untuk menghentikan inersia dan menahan beban.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Torsi pengereman dinamis $T_b = \frac{J_{\text{tot}}\omega}{t_s} \pm T_L$ (+ saat beban bergerak turun/dibantu gravitasi, − saat beban bergerak naik/dilawan gravitasi).</li><li>Urutan evaluasi: hitung torsi statis terburuk yang harus ditahan (termasuk beban lebih yang mungkin terjadi).</li><li>Batasan desain dan mitigasi: hitung torsi henti dinamis dari energi kinetik dan target waktu berhenti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torsi pengereman dinamis $T_b = \frac{J_{\text{tot}}\omega}{t_s} \pm T_L$ (+ saat beban bergerak turun/dibantu gravitasi, − saat beban bergerak naik/dilawan gravitasi); faktor keamanan statis $SF \ge 1{,}5$–$2{,}0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung torsi statis terburuk yang harus ditahan (termasuk beban lebih yang mungkin terjadi); 2. Hitung torsi henti dinamis dari energi kinetik dan target waktu berhenti; 3. Pilih rem dengan margin terhadap keausan dan suhu panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumbu vertikal menimbulkan torsi gravitasi statis $T_L=12$ N·m. Dengan faktor keamanan $SF=2{,}0$, tentukan torsi holding minimum rem. <em>Kunci singkat:</em> $T_{\text{brake,min}} = 24$ N·m. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian torsi koefisien gesek basah akibat kebocoran oli.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prinsip kerja rem pegas dilepas elektromagnetik</em>, subbab ini menjadi fondasi langsung untuk <em>Kapasitas disipasi energi termal per pengereman darurat</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih rem berdasarkan torsi nominal motor tanpa memeriksa torsi beban gravitasi plus akselerasi turun.</p>

  </details>

  <details>
  <summary><h3>C. Kapasitas disipasi energi termal per pengereman darurat</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memverifikasi bahwa panas gesekan saat berhenti darurat tidak merusak lapisan kampas rem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa panas gesekan saat berhenti darurat tidak merusak lapisan kampas rem.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Energi panas satu kali henti $E_b = \frac{1}{2} J_{\text{tot}} \omega^2 \cdot \frac{T_b}{T_b \mp T_L}$ (untuk gerak mendatar cukup $\frac{1}{2}J\omega^2$).</li><li>Urutan evaluasi: hitung energi kinetik total pada kecepatan puncak.</li><li>Batasan desain dan mitigasi: bandingkan $E_b$ terhadap batas energi satu kali henti ($W_{\text{max}}$) katalog.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi panas satu kali henti $E_b = \frac{1}{2} J_{\text{tot}} \omega^2 \cdot \frac{T_b}{T_b \mp T_L}$ (untuk gerak mendatar cukup $\frac{1}{2}J\omega^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi kinetik total pada kecepatan puncak; 2. Bandingkan $E_b$ terhadap batas energi satu kali henti ($W_{\text{max}}$) katalog; 3. Cek laju pembuangan energi rata-rata per jam ($P_{\text{avg}}$) jika pengereman sering terjadi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inersia $J=0{,}10$ kg·m² pada putaran $\omega=150$ rad/s dihentikan penuh oleh rem tanpa beban luar. Hitung energi panas yang diserap kampas. <em>Kunci singkat:</em> $E_b = 0{,}5\times 0{,}10\times 150^2 = 1.125$ J. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis deformasi termal cakram besi cor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan torsi rem statis, dinamis, dan faktor keamanan</em>, subbab ini menjadi fondasi langsung untuk <em>Penyetelan celah udara (air gap) dan kompensasi keausan</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan uji e-stop lima kali berturut-turut tanpa memberi waktu pendinginan kampas sehingga kampas terbakar (glazing).</p>

  </details>

  <details>
  <summary><h3>D. Penyetelan celah udara (air gap) dan kompensasi keausan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menjaga celah udara nominal agar rem tetap mampu melepas saat koil panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga celah udara nominal agar rem tetap mampu melepas saat koil panas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Seiring kampas aus, celah udara $x_g$ membesar.</li><li>Urutan evaluasi: ukur celah udara secara berkala dengan feeler gauge.</li><li>Batasan desain dan mitigasi: bandingkan terhadap rentang $x_{g,\text{nom}}$ hingga $x_{g,\text{max}}$ pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seiring kampas aus, celah udara $x_g$ membesar; bila melewati $x_{g,\text{max}}$, gaya tarik magnet tidak lagi mampu menarik pelat jangkar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur celah udara secara berkala dengan feeler gauge; 2. Bandingkan terhadap rentang $x_{g,\text{nom}}$ hingga $x_{g,\text{max}}$ pabrik; 3. Atur baut pengunci celah sesuai manual dan uji pelepasan pada tegangan rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rem baru bekerja normal tetapi setelah setahun gagal membuka saat suhu panel panas. Apa pemeriksaan mekanik pertama yang wajib dilakukan? <em>Kunci singkat:</em> Ukur celah udara (air gap) apakah sudah melebar melewati batas maksimum akibat keausan kampas. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem rem auto-adjuster hidrolik khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kapasitas disipasi energi termal per pengereman darurat</em>, subbab ini menjadi fondasi langsung untuk <em>Koordinasi urutan waktu rem, drive, dan sumbu vertikal</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan tegangan catu rem terus-menerus untuk memaksa celah yang terlalu lebar membuka.</p>

  </details>

  <details>
  <summary><h3>E. Koordinasi urutan waktu rem, drive, dan sumbu vertikal</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mencegah beban vertikal melorot (drop) atau motor melawan rem terkunci saat start/stop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah beban vertikal melorot (drop) atau motor melawan rem terkunci saat start/stop.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Saat start: aktifkan torsi motor dulu baru buka rem.</li><li>Urutan evaluasi: program penundaan buka rem (50–200 ms) setelah servo-ON menghasilkan torsi tahan.</li><li>Batasan desain dan mitigasi: program penundaan matikan servo (100–300 ms) setelah perintah tutup rem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat start: aktifkan torsi motor dulu baru buka rem; saat stop: kurangi kecepatan hingga nol dan tahan posisi, tutup rem, baru lepas torsi motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Program penundaan buka rem (50–200 ms) setelah servo-ON menghasilkan torsi tahan; 2. Program penundaan matikan servo (100–300 ms) setelah perintah tutup rem; 3. Pasang peredam TVS/Zener pada koil rem untuk mempercepat penutupan saat e-stop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pick-and-place vertikal selalu melorot 2 mm sesaat setelah tombol start ditekan. Urutan kontrol mana yang salah? <em>Kunci singkat:</em> Rem dibuka terlalu cepat sebelum loop posisi servo-ON aktif membangun torsi penahan gravitasi. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguncian dua saluran rem keselamatan ganda lift manusia.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penyetelan celah udara (air gap) dan kompensasi keausan</em>, subbab ini menjadi fondasi langsung untuk <em>Prinsip kopling magnetik gesek (electromagnetic clutch)</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang dioda flyback murni di rem vertikal sehingga waktu tutup rem melambat dan beban turun belasan milimeter saat e-stop.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kopling magnetik dan kontaktor IEC 60947-4-1</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kopling magnetik dan kontaktor IEC 60947-4-1 melalui rangkaian materi: Prinsip kopling magnetik gesek (electromagnetic clutch), Kategori pemakaian IEC 60947-4-1 (AC-1, AC-3, DC-13), Pengelasan kontak (contact welding) dan pencegahan busur api, Arsitektur kontaktor ganda dan interlok keselamatan, Kopling magnetik non-kontak (magnetic coupling) kedap fluida.</p>

  <details>
  <summary><h3>A. Prinsip kopling magnetik gesek (electromagnetic clutch)</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menggabungkan dan memisahkan transmisi poros tanpa menghentikan motor penggerak utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan dan memisahkan transmisi poros tanpa menghentikan motor penggerak utama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Saat koil diberi daya, gaya magnet menarik cakram rotor dan armatur hingga torsi diteruskan lewat gesekan.</li><li>Urutan evaluasi: cocokkan torsi statis dan dinamis kopling terhadap puncak start beban.</li><li>Batasan desain dan mitigasi: evaluasi energi selip $E_{\text{slip}} = \frac{1}{2} J_L \omega^2$ setiap kali kopling menyambung.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat koil diberi daya, gaya magnet menarik cakram rotor dan armatur hingga torsi diteruskan lewat gesekan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan torsi statis dan dinamis kopling terhadap puncak start beban; 2. Evaluasi energi selip $E_{\text{slip}} = \frac{1}{2} J_L \omega^2$ setiap kali kopling menyambung; 3. Gunakan pasangan clutch-brake jika butuh berhenti-jalan cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros motor terus berputar 1.200 rpm dan kopling menghubungkan beban $J_L=0{,}02$ kg·m² dari diam. Hitung energi panas selip tiap penyambungan. <em>Kunci singkat:</em> $\omega\approx 125{,}7$ rad/s; $E_{\text{slip}}\approx 158$ J. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling arus eddy atau magnetic particle clutch.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Koordinasi urutan waktu rem, drive, dan sumbu vertikal</em>, subbab ini menjadi fondasi langsung untuk <em>Kategori pemakaian IEC 60947-4-1 (AC-1, AC-3, DC-13)</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kopling elektromagnetik standar selip terus-menerus untuk mengatur kecepatan.</p>

  </details>

  <details>
  <summary><h3>B. Kategori pemakaian IEC 60947-4-1 (AC-1, AC-3, DC-13)</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memilih rating arus kontaktor berdasarkan sifat beban resistif, induktif motor, atau kumparan DC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rating arus kontaktor berdasarkan sifat beban resistif, induktif motor, atau kumparan DC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: AC-1 (beban non-induktif/resistif), AC-3 (motor sangkar tupai, start-stop normal), AC-4 (motor jogging/plugging berat), DC-13 (kendali elektromagnet DC).</li><li>Urutan evaluasi: identifikasi sifat beban dan frekuensi pensaklaran per jam.</li><li>Batasan desain dan mitigasi: jangan memakai rating AC-1 yang tampak besar untuk memutus motor induksi AC-3.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AC-1 (beban non-induktif/resistif), AC-3 (motor sangkar tupai, start-stop normal), AC-4 (motor jogging/plugging berat), DC-13 (kendali elektromagnet DC).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sifat beban dan frekuensi pensaklaran per jam; 2. Jangan memakai rating AC-1 yang tampak besar untuk memutus motor induksi AC-3; 3. Periksa kurva umur elektrik (electrical life) katalog.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kontaktor memiliki rating $I_e=40$ A (AC-1) namun hanya $25$ A (AC-3). Berapa arus nominal motor induksi tiga fasa maksimum yang aman dikendalikannya? <em>Kunci singkat:</em> $25$ A (mengacu pada kategori AC-3). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kategori pemakaian switching kapasitor AC-6b.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prinsip kopling magnetik gesek (electromagnetic clutch)</em>, subbab ini menjadi fondasi langsung untuk <em>Pengelasan kontak (contact welding) dan pencegahan busur api</em>. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kontaktor berdasarkan angka AC-1 untuk mengendalikan motor induksi dengan start-stop sering sehingga kontak cepat mengelas.</p>

  </details>

  <details>
  <summary><h3>C. Pengelasan kontak (contact welding) dan pencegahan busur api</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memahami penyebab ujung kontak menempel permanen serta metode deteksi kegagalan aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami penyebab ujung kontak menempel permanen serta metode deteksi kegagalan aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Lonjakan arus inrush dan pantulan kontak (contact bounce) mencairkan mikro-permukaan perak sehingga mengelas.</li><li>Urutan evaluasi: pastikan kapasitas pemutusan dan ukuran kontaktor memadai.</li><li>Batasan desain dan mitigasi: gunakan kontaktor berkontak terpandu paksa (mechanically linked / mirror contact) pada rangkaian keselamatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan arus inrush dan pantulan kontak (contact bounce) mencairkan mikro-permukaan perak sehingga mengelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kapasitas pemutusan dan ukuran kontaktor memadai; 2. Gunakan kontaktor berkontak terpandu paksa (mechanically linked / mirror contact) pada rangkaian keselamatan; 3. Pantau kontak bantu NC untuk mendeteksi kegagalan buka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rangkaian pengaman mesin, mengapa kontak bantu NC (mirror contact) kontaktor wajib diumpankan balik ke relay keselamatan? <em>Kunci singkat:</em> Untuk mendeteksi apakah kontak daya utama mengelas tertutup sebelum mengizinkan siklus berikutnya dimulai. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan ruang pemadam busur api (arc chute) tegangan menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kategori pemakaian IEC 60947-4-1 (AC-1, AC-3, DC-13)</em>, subbab ini menjadi fondasi langsung untuk <em>Arsitektur kontaktor ganda dan interlok keselamatan</em>. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda kehitaman atau bunyi letupan kuat saat kontaktor memutus beban induktif.</p>

  </details>

  <details>
  <summary><h3>D. Arsitektur kontaktor ganda dan interlok keselamatan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menerapkan redundansi dua kontaktor seri untuk menurunkan risiko kegagalan tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan redundansi dua kontaktor seri untuk menurunkan risiko kegagalan tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Sesuai ISO 13849-1, dua kontaktor seri memastikan satu kontak mengelas tidak langsung membiarkan energi menuju aktuator.</li><li>Urutan evaluasi: pasang kontaktor K1 dan K2 seri pada jalur daya.</li><li>Batasan desain dan mitigasi: masukkan kontak bantu NC K1 dan K2 secara seri ke jalur umpan balik (EDM) relay keselamatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai ISO 13849-1, dua kontaktor seri memastikan satu kontak mengelas tidak langsung membiarkan energi menuju aktuator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang kontaktor K1 dan K2 seri pada jalur daya; 2. Masukkan kontak bantu NC K1 dan K2 secara seri ke jalur umpan balik (EDM) relay keselamatan; 3. Lakukan uji fungsional berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kontak utama K1 tiba-tiba mengelas saat K2 berfungsi normal, apa yang terjadi pada motor dan tombol start berikutnya? <em>Kunci singkat:</em> K2 tetap memutus daya sehingga motor mati, dan umpan balik NC K1 mencegah sistem reset/restart. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan statistik MTTFd dan DCavg lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengelasan kontak (contact welding) dan pencegahan busur api</em>, subbab ini menjadi fondasi langsung untuk <em>Kopling magnetik non-kontak (magnetic coupling) kedap fluida</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menggunakan satu kontaktor besar non-safety untuk fungsi penghentian darurat kategori tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Kopling magnetik non-kontak (magnetic coupling) kedap fluida</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memindahkan torsi melintasi dinding pemisah non-magnetik tanpa seal poros yang rawan bocor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan torsi melintasi dinding pemisah non-magnetik tanpa seal poros yang rawan bocor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Magnet permanen luar memutar magnet dalam melalui selubung penahan (containment shroud) baja tahan karat atau polimer.</li><li>Urutan evaluasi: pastikan material selubung memiliki resistivitas tinggi agar rugi arus eddy rendah.</li><li>Batasan desain dan mitigasi: beri margin torsi pull-out minimal $1{,}5\times$ torsi puncak pompa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Magnet permanen luar memutar magnet dalam melalui selubung penahan (containment shroud) baja tahan karat atau polimer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan material selubung memiliki resistivitas tinggi agar rugi arus eddy rendah; 2. Beri margin torsi pull-out minimal $1{,}5\times$ torsi puncak pompa; 3. Lindungi terhadap panas berlebih yang bisa mendemagnetisasi magnet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa kimia korosif melarang adanya kebocoran seal mekanik sedikit pun. Arsitektur kopling mana yang memberikan isolasi fluida 100%? <em>Kunci singkat:</em> Kopling magnetik sinkron non-kontak (sealless magnetic drive). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan aliran pendingin celah magnet dalam pompa sentrifugal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arsitektur kontaktor ganda dan interlok keselamatan</em>, subbab ini menjadi fondasi langsung untuk <em>Topologi kontak SPST, SPDT, dan DPDT pada relay</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai selubung logam feromagnetik biasa yang langsung memendekkan fluks sehingga torsi gagal diteruskan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Relay elektromekanis dan antarmuka PLC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Relay elektromekanis dan antarmuka PLC melalui rangkaian materi: Topologi kontak SPST, SPDT, dan DPDT pada relay, Derating arus DC induktif pada kontak relay, Penggerak koil relay dari output transistor PLC, Solid-State Relay (SSR) vs relay elektromekanis, Relay keselamatan berkontak terpandu paksa.</p>

  <details>
  <summary><h3>A. Topologi kontak SPST, SPDT, dan DPDT pada relay</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memilih susunan kontak relay yang tepat untuk pengalihan beban, pembalikan polaritas, dan penguncian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih susunan kontak relay yang tepat untuk pengalihan beban, pembalikan polaritas, dan penguncian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: SPDT menyediakan kontak NO, NC, dan Common.</li><li>Urutan evaluasi: gambar kebutuhan pensaklaran beban (memutus satu jalur atau membalik polaritas).</li><li>Batasan desain dan mitigasi: pastikan rating arus kontak sesuai jenis beban (AC resistif vs DC induktif).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SPDT menyediakan kontak NO, NC, dan Common; dua kanal SPDT membentuk DPDT yang dapat membalik arah arus DC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar kebutuhan pensaklaran beban (memutus satu jalur atau membalik polaritas); 2. Pastikan rating arus kontak sesuai jenis beban (AC resistif vs DC induktif); 3. Hindari menghubungkan dua sumber beda tegangan di satu badan relay kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membalik arah gerak aktuator linier DC 24 V menggunakan dua relay kecil, susunan kontak mana yang dipakai? <em>Kunci singkat:</em> Dua relay SPDT (membentuk jembatan-H sederhana) atau satu DPDT bersama relay daya. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan relay tegangan tinggi di gardu distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kopling magnetik non-kontak (magnetic coupling) kedap fluida</em>, subbab ini menjadi fondasi langsung untuk <em>Derating arus DC induktif pada kontak relay</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memparalelkan dua kontak relay yang lebih kecil untuk mengejar arus dua kali lipat tanpa derating akibat selisih waktu tutup.</p>

  </details>

  <details>
  <summary><h3>B. Derating arus DC induktif pada kontak relay</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mencegah busur api berkepanjangan ketika kontak mekanik memutus beban solenoid atau motor DC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah busur api berkepanjangan ketika kontak mekanik memutus beban solenoid atau motor DC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Arus DC tidak memiliki titik nol alami seperti AC, sehingga busur api sulit padam dan kapasitas putus DC jauh lebih rendah dari AC.</li><li>Urutan evaluasi: cek kurva pemutusan beban DC pada lembar data relay (bukan hanya angka 10 A / 250 V AC).</li><li>Batasan desain dan mitigasi: tambahkan dioda flyback atau TVS di beban DC induktif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus DC tidak memiliki titik nol alami seperti AC, sehingga busur api sulit padam dan kapasitas putus DC jauh lebih rendah dari AC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kurva pemutusan beban DC pada lembar data relay (bukan hanya angka 10 A / 250 V AC); 2. Tambahkan dioda flyback atau TVS di beban DC induktif; 3. Evaluasi penggunaan solid-state relay (MOSFET) untuk pensaklaran sangat sering.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Relay berating 10 A / 250 V AC biasanya hanya sanggup memutus arus DC induktif berapa pada 24–30 V DC tanpa peredam? <em>Kunci singkat:</em> Jauh lebih kecil (sering hanya 1–3 A pada beban induktif L/R tinggi). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas relay DC dengan magnet peniup busur api (blowout magnet) khusus EV.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Topologi kontak SPST, SPDT, dan DPDT pada relay</em>, subbab ini menjadi fondasi langsung untuk <em>Penggerak koil relay dari output transistor PLC</em>. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca angka rating AC pada casing relay lalu menggunakannya untuk memutus motor DC 48 V secara langsung.</p>

  </details>

  <details>
  <summary><h3>C. Penggerak koil relay dari output transistor PLC</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung kesesuaian arus sink/source kartu output PLC dan kebutuhan proteksi arus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kesesuaian arus sink/source kartu output PLC dan kebutuhan proteksi arus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Output transistor PLC umumnya mendukung arus 0,1–0,5 A per kanal (24 V DC).</li><li>Urutan evaluasi: cocokkan polaritas NPN (sink) atau PNP (source) modul PLC.</li><li>Batasan desain dan mitigasi: gunakan relay antarmuka dengan modul dioda flyback dan LED indikator terpasang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Output transistor PLC umumnya mendukung arus 0,1–0,5 A per kanal (24 V DC); relay antarmuka tipis hanya menarik 10–30 mA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan polaritas NPN (sink) atau PNP (source) modul PLC; 2. Gunakan relay antarmuka dengan modul dioda flyback dan LED indikator terpasang; 3. Periksa total arus maksimum satu grup (common) modul output PLC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kartu PLC 8-kanal mendukung total 2 A per grup dan tiap relay antarmuka menarik 20 mA. Apakah aman jika kedelapan relay aktif bersamaan? <em>Kunci singkat:</em> Total arus $160$ mA ($0{,}16$ A), sangat aman di bawah batas 2 A. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isolasi optokopler internal kartu I/O PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Derating arus DC induktif pada kontak relay</em>, subbab ini menjadi fondasi langsung untuk <em>Solid-State Relay (SSR) vs relay elektromekanis</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan katup solenoid besar 1,5 A langsung ke output transistor PLC 0,5 A tanpa relay perantara.</p>

  </details>

  <details>
  <summary><h3>D. Solid-State Relay (SSR) vs relay elektromekanis</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada membandingkan umur siklus, panas konduksi, dan kebisingan antar-dua teknologi sakelar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan umur siklus, panas konduksi, dan kebisingan antar-dua teknologi sakelar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: SSR tidak memiliki bagian bergerak (jutaan siklus, tanpa bunyi), namun memiliki jatuh tegangan maju (mis.</li><li>Urutan evaluasi: pilih SSR untuk siklus sangat tinggi ($>10$ juta operasi) atau area bebas percikan.</li><li>Batasan desain dan mitigasi: hitung panas $P = V_f \cdot I$ dan pasang heatsink memadai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SSR tidak memiliki bagian bergerak (jutaan siklus, tanpa bunyi), namun memiliki jatuh tegangan maju (mis. 1–1,5 V) yang menimbulkan panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih SSR untuk siklus sangat tinggi ($>10$ juta operasi) atau area bebas percikan; 2. Hitung panas $P = V_f \cdot I$ dan pasang heatsink memadai; 3. Pilih tipe random-fire untuk beban induktif tertentu atau zero-cross untuk resistif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SSR AC menjatuhkan tegangan $1{,}2$ V pada arus beban $10$ A. Hitung daya panas yang harus dibuang heatsink SSR. <em>Kunci singkat:</em> $P = 1{,}2 \times 10 = 12$ W. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan heatsink sirip ekstrusi CFD.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penggerak koil relay dari output transistor PLC</em>, subbab ini menjadi fondasi langsung untuk <em>Relay keselamatan berkontak terpandu paksa</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang SSR berarus besar di dalam panel rapat tanpa heatsink sehingga mengalami thermal runaway dan gagal hubung singkat.</p>

  </details>

  <details>
  <summary><h3>E. Relay keselamatan berkontak terpandu paksa</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menerapkan relay keselamatan menurut ISO 13849-1 untuk mengisolasi energi berbahaya secara andal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan relay keselamatan menurut ISO 13849-1 untuk mengisolasi energi berbahaya secara andal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Kontak terpandu paksa (force-guided contacts) menjamin kontak NO dan NC tidak pernah dapat menutup bersamaan meski terjadi pengelasan.</li><li>Urutan evaluasi: gunakan relay keselamatan bersertifikat untuk sirkuit e-stop dan pintu pelindung.</li><li>Batasan desain dan mitigasi: pastikan saluran ganda dipantau silang (cross-monitoring).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontak terpandu paksa (force-guided contacts) menjamin kontak NO dan NC tidak pernah dapat menutup bersamaan meski terjadi pengelasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan relay keselamatan bersertifikat untuk sirkuit e-stop dan pintu pelindung; 2. Pastikan saluran ganda dipantau silang (cross-monitoring); 3. Hubungkan tombol reset manual dengan syarat tidak terjadi restart otomatis saat daya kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apa kegunaan utama mekanisme pengikat mekanis antar-kontak NO dan NC pada relay keselamatan mesin? <em>Kunci singkat:</em> Jika salah satu kontak NO mengelas, kontak NC pasangannya dipaksa tetap terbuka sehingga alarm langsung terdeteksi. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman penuh PLC keselamatan (Safety PLC).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Solid-State Relay (SSR) vs relay elektromekanis</em>, subbab ini menjadi fondasi langsung untuk <em>Topologi low-side switch vs high-side switch</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti relay keselamatan merah di panel mesin dengan relay umum biru/hijau karena harganya lebih murah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Penggerak daya MOSFET dan jembatan-H</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penggerak daya MOSFET dan jembatan-H melalui rangkaian materi: Topologi low-side switch vs high-side switch, Rugi konduksi $R_{DS(\text{on})}$ dan pemilihan MOSFET, Pengendalian arah aktuator linier dengan jembatan-H, Pembatasan arus dan deteksi stall aktuator linier, Proteksi polaritas terbalik dan TVS bus daya.</p>

  <details>
  <summary><h3>A. Topologi low-side switch vs high-side switch</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memilih posisi sakelar semikonduktor untuk mengendalikan solenoid DC dengan aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih posisi sakelar semikonduktor untuk mengendalikan solenoid DC dengan aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Low-side switch lebih sederhana memakai N-MOSFET ke ground.</li><li>Urutan evaluasi: gunakan low-side untuk papan PCB kompak internal.</li><li>Batasan desain dan mitigasi: gunakan smart high-side switch untuk aktuator di luar panel yang kabelnya rentan terjepit rangka logam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Low-side switch lebih sederhana memakai N-MOSFET ke ground; high-side switch menjaga satu sisi koil tetap terhubung ground rangka untuk mencegah hubung singkat tak sengaja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan low-side untuk papan PCB kompak internal; 2. Gunakan smart high-side switch untuk aktuator di luar panel yang kabelnya rentan terjepit rangka logam; 3. Pastikan proteksi hubung singkat dan arus lebih aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel katup solenoid di lengan robot terjepit dan menyentuh rangka logam ground. Apa risikonya jika solenoid memakai low-side switch? <em>Kunci singkat:</em> Sisi rendah langsung terhubung ke ground sehingga solenoid aktif tak terkendali. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain sirkuit bootstrap gate driver diskrit frekuensi MHz.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Relay keselamatan berkontak terpandu paksa</em>, subbab ini menjadi fondasi langsung untuk <em>Rugi konduksi $R_{DS(\text{on})}$ dan pemilihan MOSFET</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggerakkan gate MOSFET standar 10 V memakai pin mikrokontroler 3,3 V sehingga MOSFET bekerja di daerah linier panas.</p>

  </details>

  <details>
  <summary><h3>B. Rugi konduksi $R_{DS(\text{on})}$ dan pemilihan MOSFET</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung daya panas pada sakelar daya DC untuk menentukan perlu tidaknya heatsink.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya panas pada sakelar daya DC untuk menentukan perlu tidaknya heatsink.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Rugi konduksi $P_{\text{cond}} = I^2 R_{DS(\text{on})}$, di mana nilai $R_{DS(\text{on})}$ meningkat sekitar $1{,}5$–$2\times$ saat suhu chip naik ke $125^\circ\text{C}$.</li><li>Urutan evaluasi: pilih rating $V_{DS} \ge 2 \times V_{\text{sup}}$ (atau di atas tegangan clamp TVS).</li><li>Batasan desain dan mitigasi: cek $R_{DS(\text{on})}$ pada suhu tinggi, bukan hanya $25^\circ\text{C}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi konduksi $P_{\text{cond}} = I^2 R_{DS(\text{on})}$, di mana nilai $R_{DS(\text{on})}$ meningkat sekitar $1{,}5$–$2\times$ saat suhu chip naik ke $125^\circ\text{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih rating $V_{DS} \ge 2 \times V_{\text{sup}}$ (atau di atas tegangan clamp TVS); 2. Cek $R_{DS(\text{on})}$ pada suhu tinggi, bukan hanya $25^\circ\text{C}$; 3. Evaluasi kenaikan suhu junction $T_J = T_A + P_{\text{tot}} R_{\theta JA}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>MOSFET mengalirkan arus $I=5$ A dengan $R_{DS(\text{on}),\text{panas}}=0{,}04\ \Omega$. Hitung rugi konduksi saat ON penuh. <em>Kunci singkat:</em> $P_{\text{cond}} = 25 \times 0{,}04 = 1{,}0$ W. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rugi switching transien MHz untuk catu daya mode sakelar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Topologi low-side switch vs high-side switch</em>, subbab ini menjadi fondasi langsung untuk <em>Pengendalian arah aktuator linier dengan jembatan-H</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca arus maksimum paket katalog $I_D$ tanpa menghitung panas $I^2 R_{DS(\text{on})}$ yang memicu batas termal PCB.</p>

  </details>

  <details>
  <summary><h3>C. Pengendalian arah aktuator linier dengan jembatan-H</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menggunakan empat sakelar atau modul jembatan-H terpadu untuk gerak maju, mundur, dan rem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan empat sakelar atau modul jembatan-H terpadu untuk gerak maju, mundur, dan rem.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Diagonal (Q1+Q4) mengalirkan arus maju, (Q2+Q3) membalik arah, sedangkan menyalakan Q1+Q3 bersamaan memicu shoot-through berbahaya.</li><li>Urutan evaluasi: sisipkan jeda waktu mati (dead-time) sebelum membalik pasangan sakelar atas-bawah.</li><li>Batasan desain dan mitigasi: gunakan mode dynamic braking (kedua sakelar bawah ON) untuk menghentikan motor DC aktuator dengan cepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagonal (Q1+Q4) mengalirkan arus maju, (Q2+Q3) membalik arah, sedangkan menyalakan Q1+Q3 bersamaan memicu shoot-through berbahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sisipkan jeda waktu mati (dead-time) sebelum membalik pasangan sakelar atas-bawah; 2. Gunakan mode dynamic braking (kedua sakelar bawah ON) untuk menghentikan motor DC aktuator dengan cepat; 3. Lindungi bus suplai dari lonjakan arus regeneratif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aktuator linier 24 V ditarik turun beban berat saat berhenti. Mengapa mengaktifkan kedua sisi bawah jembatan-H memperpendek jarak luncur henti? <em>Kunci singkat:</em> Menghubung-singkat terminal motor lewat jalur resistansi rendah sehingga arus EMF balik menghasilkan torsi pengereman. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggerak motor stepper bipola dengan dua jembatan-H penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rugi konduksi $R_{DS(\text{on})}$ dan pemilihan MOSFET</em>, subbab ini menjadi fondasi langsung untuk <em>Pembatasan arus dan deteksi stall aktuator linier</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah perintah arah maju ke mundur secara instan tanpa jeda waktu mati atau ramp deselerasi.</p>

  </details>

  <details>
  <summary><h3>D. Pembatasan arus dan deteksi stall aktuator linier</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada melindungi roda gigi dan mur aktuator saat batang mencapai ujung batas atau membentur halangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melindungi roda gigi dan mur aktuator saat batang mencapai ujung batas atau membentur halangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Saat batang terhenti, arus melonjak mendekati arus stall ($I_{\text{stall}} = V/R_a$) karena back-EMF jatuh ke nol.</li><li>Urutan evaluasi: ukur arus melalui resistor shunt atau sensor arus Hall.</li><li>Batasan desain dan mitigasi: tetapkan ambang trip sedikit di atas arus dorong maksimum normal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat batang terhenti, arus melonjak mendekati arus stall ($I_{\text{stall}} = V/R_a$) karena back-EMF jatuh ke nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur arus melalui resistor shunt atau sensor arus Hall; 2. Tetapkan ambang trip sedikit di atas arus dorong maksimum normal; 3. Tambahkan filter jeda singkat (100–200 ms) agar lonjakan arus start awal tidak memicu trip palsu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aktuator linier menarik arus kerja 3 A dan arus start sesaat 6 A selama 50 ms, namun arus macet mencapai 12 A. Berapa ambang dan jeda proteksi stall yang rasional? <em>Kunci singkat:</em> Ambang sekitar 7–8 A dengan penundaan 150–250 ms. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol gaya adaptif berbasis umpan balik load cell.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengendalian arah aktuator linier dengan jembatan-H</em>, subbab ini menjadi fondasi langsung untuk <em>Proteksi polaritas terbalik dan TVS bus daya</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang trip tepat di atas 3 A tanpa jeda waktu sehingga aktuator selalu gagal start.</p>

  </details>

  <details>
  <summary><h3>E. Proteksi polaritas terbalik dan TVS bus daya</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menjaga modul driver aktuator dari kesalahan pemasangan kabel catu daya di lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga modul driver aktuator dari kesalahan pemasangan kabel catu daya di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Dioda seri sederhana aman tetapi membuang panas $V_f \cdot I$.</li><li>Urutan evaluasi: pasang TVS satu/dua arah di bus masukan 24 V untuk meredam surja suplai.</li><li>Batasan desain dan mitigasi: gunakan proteksi polaritas terbalik berbasis MOSFET untuk arus di atas beberapa ampere.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dioda seri sederhana aman tetapi membuang panas $V_f \cdot I$; P-MOSFET atau ideal diode controller menurunkan rugi jauh lebih kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang TVS satu/dua arah di bus masukan 24 V untuk meredam surja suplai; 2. Gunakan proteksi polaritas terbalik berbasis MOSFET untuk arus di atas beberapa ampere; 3. Tambahkan sekering resettable (PPTC) atau fuse blade di jalur masuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika modul aktuator menarik 10 A kontinu, bandingkan rugi daya proteksi polaritas memakai dioda Schottky ($V_f=0{,}5$ V) vs MOSFET ($R=0{,}01\ \Omega$). <em>Kunci singkat:</em> Dioda membuang $5{,}0$ W; MOSFET hanya $1{,}0$ W. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian transien otomotif ISO 7637-2 lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pembatasan arus dan deteksi stall aktuator linier</em>, subbab ini menjadi fondasi langsung untuk <em>Sakelar batas internal (limit switch) dan dioda bypass</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu dioda antiparalel tanpa sekering hulu sehingga dioda terbakar saat polaritas dibalik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Umpan balik posisi dan batas langkah aktuator</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Umpan balik posisi dan batas langkah aktuator melalui rangkaian materi: Sakelar batas internal (limit switch) dan dioda bypass, Potensiometer linier internal untuk umpan balik absolut, Sensor efek Hall inkremental pada poros motor aktuator, Sensor reed switch dan magnet piston untuk posisi biner, Penyelarasan dua aktuator paralel (synchronization).</p>

  <details>
  <summary><h3>A. Sakelar batas internal (limit switch) dan dioda bypass</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghentikan aktuator secara otomatis di ujung langkah masuk dan keluar tanpa intervensi PLC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghentikan aktuator secara otomatis di ujung langkah masuk dan keluar tanpa intervensi PLC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Dua sakelar NC dipasang seri dengan dioda paralel berlawanan arah sehingga memutus arah yang tercapai namun tetap mengizinkan gerak balik saat polaritas dibalik.</li><li>Urutan evaluasi: pastikan sakelar batas internal disetel sebelum ujung tumbukan mekanik keras.</li><li>Batasan desain dan mitigasi: verifikasi arus kerja tidak melebihi rating kontak mikro-switch internal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua sakelar NC dipasang seri dengan dioda paralel berlawanan arah sehingga memutus arah yang tercapai namun tetap mengizinkan gerak balik saat polaritas dibalik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan sakelar batas internal disetel sebelum ujung tumbukan mekanik keras; 2. Verifikasi arus kerja tidak melebihi rating kontak mikro-switch internal; 3. Tambahkan batas luar bila butuh redundansi keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika batang aktuator menekan sakelar batas keluar dan memutus arus maju, mengapa membalik polaritas tegangan tetap membuat aktuator masuk kembali? <em>Kunci singkat:</em> Dioda bypass paralel menghantarkan arus hanya pada arah polaritas sebaliknya. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkabelan sakelar batas pengindera kedekatan magnetik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Proteksi polaritas terbalik dan TVS bus daya</em>, subbab ini menjadi fondasi langsung untuk <em>Potensiometer linier internal untuk umpan balik absolut</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa aktuator mendorong terus pada tegangan balik tanpa mengecek apakah dioda internal telah rusak terbuka.</p>

  </details>

  <details>
  <summary><h3>B. Potensiometer linier internal untuk umpan balik absolut</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada membaca posisi aktual batang secara kontinu tanpa perlu proses homing saat daya menyala.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca posisi aktual batang secara kontinu tanpa perlu proses homing saat daya menyala.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Potensiometer bertindak sebagai pembagi tegangan linier $V_{\text{out}} = V_{\text{ref}} (x / L_{\text{stroke}})$.</li><li>Urutan evaluasi: gunakan tegangan referensi stabil (mis. 5 V atau 10 V) yang terisolasi dari derau motor.</li><li>Batasan desain dan mitigasi: pilih kabel berpelindung untuk sinyal wiper tegangan rendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Potensiometer bertindak sebagai pembagi tegangan linier $V_{\text{out}} = V_{\text{ref}} (x / L_{\text{stroke}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan tegangan referensi stabil (mis. 5 V atau 10 V) yang terisolasi dari derau motor; 2. Pilih kabel berpelindung untuk sinyal wiper tegangan rendah; 3. Saring pembacaan ADC dengan filter rata-rata bergerak ringan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aktuator berlangkah $L=200$ mm memakai potensiometer 0–5 V. Jika tegangan wiper terbaca $3{,}25$ V, berapa posisi ekstensi batang saat ini? <em>Kunci singkat:</em> $x = 200 \times (3{,}25/5) = 130$ mm. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi non-linieritas multikuadran potensiometer kawat gulung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sakelar batas internal (limit switch) dan dioda bypass</em>, subbab ini menjadi fondasi langsung untuk <em>Sensor efek Hall inkremental pada poros motor aktuator</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan kabel wiper potensiometer bersebelahan langsung dengan kabel daya motor PWM tanpa perisai.</p>

  </details>

  <details>
  <summary><h3>C. Sensor efek Hall inkremental pada poros motor aktuator</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung posisi langkah dengan resolusi tinggi serta ketahanan lebih baik terhadap aus mekanik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung posisi langkah dengan resolusi tinggi serta ketahanan lebih baik terhadap aus mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Sensor Hall mendeteksi kutub magnet kecil pada poros motor.</li><li>Urutan evaluasi: lakukan prosedur homing ke batas dalam setiap kali daya baru menyala.</li><li>Batasan desain dan mitigasi: gunakan dua sensor Hall (kuadratur) bila arah gerak bisa didorong gaya luar saat diam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor Hall mendeteksi kutub magnet kecil pada poros motor; posisi $x = (\text{jumlah pulsa} / \text{pulsa per mm})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan prosedur homing ke batas dalam setiap kali daya baru menyala; 2. Gunakan dua sensor Hall (kuadratur) bila arah gerak bisa didorong gaya luar saat diam; 3. Simpan hitungan posisi terakhir di memori non-volatil sebagai cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor aktuator berputar 20 putaran per milimeter gerak batang dengan sensor Hall 2 pulsa/putaran. Hitung resolusi gerak linier per pulsa. <em>Kunci singkat:</em> $40$ pulsa/mm atau $0{,}025$ mm/pulsa ($25\ \mu$m). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol umpan balik serial SSI/CANopen aktuator cerdas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Potensiometer linier internal untuk umpan balik absolut</em>, subbab ini menjadi fondasi langsung untuk <em>Sensor reed switch dan magnet piston untuk posisi biner</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hanya satu sensor Hall untuk aplikasi bergetar hebat sehingga hitungan posisi meleset tanpa terdeteksi.</p>

  </details>

  <details>
  <summary><h3>D. Sensor reed switch dan magnet piston untuk posisi biner</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memasang deteksi posisi luar yang murah dan kedap air pada silinder aktuator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang deteksi posisi luar yang murah dan kedap air pada silinder aktuator.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Magnet permanen yang menempel di mur/piston menutup kontak reed switch kaca saat melintas tepat di bawahnya.</li><li>Urutan evaluasi: pastikan bodi silinder non-magnetik (aluminium atau baja tahan karat austenitik).</li><li>Batasan desain dan mitigasi: pasang sensor sedikit menjauh dari kabel arus tinggi motor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Magnet permanen yang menempel di mur/piston menutup kontak reed switch kaca saat melintas tepat di bawahnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan bodi silinder non-magnetik (aluminium atau baja tahan karat austenitik); 2. Pasang sensor sedikit menjauh dari kabel arus tinggi motor; 3. Tambahkan resistor seri atau proteksi arus lonjakan bila dihubungkan ke beban kapasitif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa reed switch gagal mendeteksi posisi jika dipasang di luar tabung aktuator berbahan baja karbon feromagnetik? <em>Kunci singkat:</em> Dinding baja karbon membelokkan dan memerangkap fluks magnet internal sehingga medan tak sampai ke sensor. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sensor magnetoresistif solid-state (GMR/AMR).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sensor efek Hall inkremental pada poros motor aktuator</em>, subbab ini menjadi fondasi langsung untuk <em>Penyelarasan dua aktuator paralel (synchronization)</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji jarak deteksi magnet dengan obeng baja di dekat reed switch sehingga hasil kalibrasi bergeser.</p>

  </details>

  <details>
  <summary><h3>E. Penyelarasan dua aktuator paralel (synchronization)</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mencegah kemiringan mekanik (racking/binding) saat dua aktuator mengangkat satu beban lebar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kemiringan mekanik (racking/binding) saat dua aktuator mengangkat satu beban lebar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Selisih kecepatan antar-dua aktuator identik tetap terjadi akibat perbedaan gesekan, suhu, dan toleransi motor.</li><li>Urutan evaluasi: wajib gunakan aktuator ber-encoder Hall atau potensiometer untuk dua sumbu paralel.</li><li>Batasan desain dan mitigasi: jalankan kontrol selisih posisi ($\Delta x = x_1 - x_2$) untuk memperlambat aktuator yang lebih cepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kecepatan antar-dua aktuator identik tetap terjadi akibat perbedaan gesekan, suhu, dan toleransi motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Wajib gunakan aktuator ber-encoder Hall atau potensiometer untuk dua sumbu paralel; 2. Jalankan kontrol selisih posisi ($\Delta x = x_1 - x_2$) untuk memperlambat aktuator yang lebih cepat; 3. Tetapkan batas kesalahan maksimum agar sistem berhenti sebelum rangka bengkok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua aktuator linier tanpa umpan balik mengangkat tutup tangki selebar 1,5 m secara paralel. Apa risiko utama setelah puluhan siklus? <em>Kunci singkat:</em> Selisih kecepatan kecil menumpuk sehingga tutup miring, macet, dan merusak engsel atau mur aktuator. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain mekanisme poros transmisi silang (cross-shaft) mekanik tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sensor reed switch dan magnet piston untuk posisi biner</em>, subbab ini menjadi fondasi langsung untuk <em>Klasifikasi IP65, IP66, dan IP69K untuk aktuator luar ruangan</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memparalelkan kabel dua motor aktuator murah ke satu sakelar DPDT untuk mengangkat beban tak simetris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Proteksi lingkungan, IP rating, dan korosi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Proteksi lingkungan, IP rating, dan korosi melalui rangkaian materi: Klasifikasi IP65, IP66, dan IP69K untuk aktuator luar ruangan, Pencegahan efek pernapasan termal dan kondensasi dalam koil, Pemilihan material batang, segel, dan pelumas tahan suhu, Perlindungan termal koil di dalam bungkusan kedap udara, Penandaan, penyegelan konektor, dan uji kebocoran.</p>

  <details>
  <summary><h3>A. Klasifikasi IP65, IP66, dan IP69K untuk aktuator luar ruangan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memilih segel debu dan air yang tepat bagi solenoid dan aktuator di area basah atau pencucian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih segel debu dan air yang tepat bagi solenoid dan aktuator di area basah atau pencucian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: IP65 (semprotan ringan), IP66 (semprotan kuat), IP67 (celup sementara), IP69K (semprotan panas bertekanan tinggi).</li><li>Urutan evaluasi: evaluasi apakah alat dicuci dengan steam/pressure washer atau terkena hujan tropis langsung.</li><li>Batasan desain dan mitigasi: gunakan konektor bersegel karet dan gasket kabel yang sesuai diameter.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IP65 (semprotan ringan), IP66 (semprotan kuat), IP67 (celup sementara), IP69K (semprotan panas bertekanan tinggi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah alat dicuci dengan steam/pressure washer atau terkena hujan tropis langsung; 2. Gunakan konektor bersegel karet dan gasket kabel yang sesuai diameter; 3. Pastikan lubang pernapasan memakai membran ePTFE agar embun tak masuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aktuator linier dipasang di dek kapal laut yang terkena ombak dan semprotan air asin langsung. Rating IP dan bahan casing minimum apa yang disarankan? <em>Kunci singkat:</em> Minimum IP66/IP67 dengan batang baja tahan karat 316 dan seal laut khusus. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi tahan ledakan zona 1/21 ATEX.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penyelarasan dua aktuator paralel (synchronization)</em>, subbab ini menjadi fondasi langsung untuk <em>Pencegahan efek pernapasan termal dan kondensasi dalam koil</em>. <em>Sumber:</em> IEC 60529 (<em>Degrees of protection provided by enclosures (IP Code)</em>) dan ISO 20653 (<em>IP69K</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang aktuator IP54 di luar ruangan hanya mengandalkan atap kecil sehingga air kondensasi masuk melalui celah kabel.</p>

  </details>

  <details>
  <summary><h3>B. Pencegahan efek pernapasan termal dan kondensasi dalam koil</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghindari akumulasi air di dalam rumah solenoid akibat siklus panas-dingin harian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari akumulasi air di dalam rumah solenoid akibat siklus panas-dingin harian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Udara di dalam rongga mengembang saat koil panas dan menyedot udara lembap dari luar saat koil mendingin.</li><li>Urutan evaluasi: orientasikan lubang keluaran kabel menghadap ke bawah (drip loop).</li><li>Batasan desain dan mitigasi: pilih koil yang dienkapsulasi resin penuh (potted/molded coil) untuk area sangat lembap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Udara di dalam rongga mengembang saat koil panas dan menyedot udara lembap dari luar saat koil mendingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Orientasikan lubang keluaran kabel menghadap ke bawah (drip loop); 2. Pilih koil yang dienkapsulasi resin penuh (potted/molded coil) untuk area sangat lembap; 3. Hindari pemasangan sumbat ventilasi tepat di sisi penampungan air.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid ruang dingin tampak kedap tetapi tetap berkarat di dalam setelah enam bulan. Fenomena apa yang memicunya? <em>Kunci singkat:</em> Siklus ekspansi-kontraksi udara (breathing effect) yang menyedot uap lembap lalu mengembunkannya di dalam. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengeringan oven pabrik untuk perbaikan koil basah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Klasifikasi IP65, IP66, dan IP69K untuk aktuator luar ruangan</em>, subbab ini menjadi fondasi langsung untuk <em>Pemilihan material batang, segel, dan pelumas tahan suhu</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengarahkan kabel masuk solenoid dari sisi atas tanpa lengkungan tetes air (drip loop).</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan material batang, segel, dan pelumas tahan suhu</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menyesuaikan bahan logam dan elastomer terhadap bahan kimia pembersih serta rentang suhu kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan bahan logam dan elastomer terhadap bahan kimia pembersih serta rentang suhu kerja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Pelapisan krom keras melindungi batang baja.</li><li>Urutan evaluasi: cek kecocokan kimia cairan pembersih terhadap material seal (NBR, EPDM, FKM).</li><li>Batasan desain dan mitigasi: pilih gemuk sintetik suhu rendah untuk ruang beku agar aktuator tak macet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelapisan krom keras melindungi batang baja; segel FKM (Viton) tahan panas dan bahan kimia dibanding NBR standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kecocokan kimia cairan pembersih terhadap material seal (NBR, EPDM, FKM); 2. Pilih gemuk sintetik suhu rendah untuk ruang beku agar aktuator tak macet; 3. Hindari goresan mekanik pada permukaan batang mengilap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aktuator di ruang pendingin $-25^\circ\text{C}$ menjadi sangat lambat dan sering trip arus lebih. Komponen apa yang paling mungkin menyebabkan lonjakan gesekan? <em>Kunci singkat:</em> Pelumas/gemuk standar yang mengental atau membeku di bawah suhu ratingnya. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian korosi semprot garam (salt spray) ribuan jam.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pencegahan efek pernapasan termal dan kondensasi dalam koil</em>, subbab ini menjadi fondasi langsung untuk <em>Perlindungan termal koil di dalam bungkusan kedap udara</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan segel NBR biasa pada area pembersihan pelarut kimia kuat sehingga karet mengembang dan menjepit batang.</p>

  </details>

  <details>
  <summary><h3>D. Perlindungan termal koil di dalam bungkusan kedap udara</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menerapkan derating daya ketika solenoid atau aktuator dipasang di kotak tertutup rapat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan derating daya ketika solenoid atau aktuator dipasang di kotak tertutup rapat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Di dalam enclosure tanpa ventilasi, suhu ambien internal dapat lebih tinggi $10$–$20^\circ\text{C}$ dibanding suhu ruang luar.</li><li>Urutan evaluasi: ukur suhu internal boks setelah 2 jam operasi normal.</li><li>Batasan desain dan mitigasi: kurangi duty cycle solenoid atau tambahkan kipas/ventilasi berfilter.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam enclosure tanpa ventilasi, suhu ambien internal dapat lebih tinggi $10$–$20^\circ\text{C}$ dibanding suhu ruang luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur suhu internal boks setelah 2 jam operasi normal; 2. Kurangi duty cycle solenoid atau tambahkan kipas/ventilasi berfilter; 3. Gunakan PWM economizer untuk memangkas panas sejak dari sumbernya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid yang lolos uji pada meja laboratorium ($25^\circ\text{C}$) selalu gagal di dalam kotak IP66 plastik tertutup ($55^\circ\text{C}$). Mengapa? <em>Kunci singkat:</em> Hilangnya aliran udara konveksi dan naiknya suhu ambien lokal memangkas margin termal koil. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan thermal dissipation panel IEC 60890 penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemilihan material batang, segel, dan pelumas tahan suhu</em>, subbab ini menjadi fondasi langsung untuk <em>Penandaan, penyegelan konektor, dan uji kebocoran</em>. <em>Sumber:</em> IEC 60529 (<em>Degrees of protection provided by enclosures (IP Code)</em>) dan ISO 20653 (<em>IP69K</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panas buangan dari power supply dan relay lain yang berbagi kotak yang sama dengan solenoid.</p>

  </details>

  <details>
  <summary><h3>E. Penandaan, penyegelan konektor, dan uji kebocoran</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memverifikasi keutuhan instalasi kabel sebelum perangkat diserahkan ke lingkungan kerja keras.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keutuhan instalasi kabel sebelum perangkat diserahkan ke lingkungan kerja keras.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Konektor tipe M12/DIN 43650 memerlukan torsi pengencangan tepat agar gasket tertekan rata tanpa robek.</li><li>Urutan evaluasi: pilih diameter gland kabel yang tepat sesuai spesifikasi luar kabel.</li><li>Batasan desain dan mitigasi: pasang tutup buta (blanking plug) pada semua port tak terpakai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konektor tipe M12/DIN 43650 memerlukan torsi pengencangan tepat agar gasket tertekan rata tanpa robek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih diameter gland kabel yang tepat sesuai spesifikasi luar kabel; 2. Pasang tutup buta (blanking plug) pada semua port tak terpakai; 3. Lakukan uji visual dan percikan ringan pasca-instalasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa kabel datar (flat cable) tidak boleh dimasukkan ke cable gland bundar standar pada boks solenoid area basah? <em>Kunci singkat:</em> Celah sisi datar mencegah karet gland menjepit rapat sehingga air mudah merembes masuk. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji perendaman bertekanan pabrik bersertifikat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perlindungan termal koil di dalam bungkusan kedap udara</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kasus katup pengunci gagal bergerak di akhir shift panas</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengencangkan gland plastik secara berlebihan dengan kunci pas besar hingga ulir retak dan gasket melintir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan umum solenoid, aktuator, dan rem</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesalahan umum solenoid, aktuator, dan rem melalui rangkaian materi: Forensik kasus katup pengunci gagal bergerak di akhir shift panas, Forensik pola aus satu sisi pada bushing dan batang aktuator, Forensik kerusakan berulang kartu output PLC akibat transien, Forensik glazing kampas dan kegagalan torsi rem servo, Forensik kegagalan ganda akibat longgarnya pengunci celah rem.</p>

  <details>
  <summary><h3>A. Forensik kasus katup pengunci gagal bergerak di akhir shift panas</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mendiagnosis gabungan gejala koil panas, jatuh tegangan kabel, dan beban gesek awal melalui analisis akar masalah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis gabungan gejala koil panas, jatuh tegangan kabel, dan beban gesek awal melalui analisis akar masalah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Gaya tarik awal pada celah udara penuh bisa hanya $10$–$20\%$ dari gaya holding saat plunger sudah menempel.</li><li>Urutan evaluasi: catat arus, tegangan terminal saat ON, dan suhu bodi pada kondisi gagal.</li><li>Batasan desain dan mitigasi: bandingkan gaya aktual panas-tegangan rendah terhadap gaya beban terukur.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya tarik awal pada celah udara penuh bisa hanya $10$–$20\%$ dari gaya holding saat plunger sudah menempel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat arus, tegangan terminal saat ON, dan suhu bodi pada kondisi gagal; 2. Bandingkan gaya aktual panas-tegangan rendah terhadap gaya beban terukur; 3. Dokumentasikan dampak downtime produksi per jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin gagal mengunci 18 kali/shift setelah beroperasi 4 jam (downtime 45 menit/hari). Tegangan jatuh dari 24 V ke 21,6 V dan suhu naik $60^\circ\text{C}$ ($R$ naik $23{,}6\%$). Hitung penurunan rasio daya magnetik $(I_{\text{panas}}/I_{\text{dingin}})^2$. <em>Kunci singkat:</em> $(0{,}9/1{,}236)^2 \approx 0{,}53$ (gaya turun hampir setengahnya). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan kinematika tuas multi-batang kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penandaan, penyegelan konektor, dan uji kebocoran</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik pola aus satu sisi pada bushing dan batang aktuator</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji beban menggunakan baterai penuh dalam kondisi dingin tanpa memperhitungkan penurunan gaya saat panas.</p>

  </details>

  <details>
  <summary><h3>B. Forensik pola aus satu sisi pada bushing dan batang aktuator</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghubungkan bukti fisik goresan krom dan serpihan bushing perunggu ke kesalahan kinematika dudukan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan bukti fisik goresan krom dan serpihan bushing perunggu ke kesalahan kinematika dudukan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Plunger solenoid dan batang aktuator linier dirancang untuk gaya tarik/tekan aksial murni sepanjang sumbu.</li><li>Urutan evaluasi: inspeksi pola goresan memanjang pada satu kuadran batang.</li><li>Batasan desain dan mitigasi: ukur eksentrisitas pin clevis sepanjang langkah 0–100%.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plunger solenoid dan batang aktuator linier dirancang untuk gaya tarik/tekan aksial murni sepanjang sumbu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inspeksi pola goresan memanjang pada satu kuadran batang; 2. Ukur eksentrisitas pin clevis sepanjang langkah 0–100%; 3. Estimasi biaya penggantian seal dan batang akibat misalignment 2 mm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga aktuator seharga masing-masing Rp2.500.000 rusak dalam 6 bulan dengan jejak aus mengilap hanya di sisi atas batang. Biaya modifikasi braket clevis Rp1.200.000. Hitung penghematan tahunan setelah koreksi. <em>Kunci singkat:</em> Menghindari ganti 6 unit/tahun (Rp15.000.000) dengan payback braket $< 1$ bulan. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain braket baja las kustom.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kasus katup pengunci gagal bergerak di akhir shift panas</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kerusakan berulang kartu output PLC akibat transien</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaut ujung depan aktuator secara kaku ke tuas berputar tanpa pin engsel sehingga batang bengkok.</p>

  </details>

  <details>
  <summary><h3>C. Forensik kerusakan berulang kartu output PLC akibat transien</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada melacak kegagalan semikonduktor lintas kanal yang dipicu pulsa induktif dari solenoid beban.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak kegagalan semikonduktor lintas kanal yang dipicu pulsa induktif dari solenoid beban.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Satu kali pemutusan tanpa dioda/TVS cukup untuk merusak lapisan oksida gerbang semikonduktor secara permanen.</li><li>Urutan evaluasi: uji continuity kanal output PLC yang mati.</li><li>Batasan desain dan mitigasi: periksa keberadaan modul snubber tepat di soket katup (bukan hanya di panel).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kali pemutusan tanpa dioda/TVS cukup untuk merusak lapisan oksida gerbang semikonduktor secara permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji continuity kanal output PLC yang mati; 2. Periksa keberadaan modul snubber tepat di soket katup (bukan hanya di panel); 3. Kuantifikasi lonjakan tegangan dengan probe tegangan tinggi osiloskop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua kartu output transistor PLC (Rp4.500.000/unit) rusak dalam kuartal yang sama setiap kali katup Y12 diputus. Pengukuran menemukan lonjakan $+380$ V pada jalur 24 V. Identifikasi tindakan korektif permanen. <em>Kunci singkat:</em> Pasang modul TVS/dioda langsung di soket katup Y12 dan audit seluruh katup paralel lain. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan board SMD internal PLC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik pola aus satu sisi pada bushing dan batang aktuator</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik glazing kampas dan kegagalan torsi rem servo</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan semua solenoid industri sudah memiliki dioda internal di dalam bodi plastiknya.</p>

  </details>

  <details>
  <summary><h3>D. Forensik glazing kampas dan kegagalan torsi rem servo</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada membedakan keausan abrasif normal dari pengerasan permukaan akibat panas gesek berlebih (glazing).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keausan abrasif normal dari pengerasan permukaan akibat panas gesek berlebih (glazing).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Kampas holding brake sangat tipis dan tidak dirancang untuk membuang energi kinetik besar berulang kali.</li><li>Urutan evaluasi: bongkar cakram gesek dan cek warna biru/kilap kaca akibat suhu ekstrem.</li><li>Batasan desain dan mitigasi: audit log e-stop dan urutan servo-OFF drive.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kampas holding brake sangat tipis dan tidak dirancang untuk membuang energi kinetik besar berulang kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bongkar cakram gesek dan cek warna biru/kilap kaca akibat suhu ekstrem; 2. Audit log e-stop dan urutan servo-OFF drive; 3. Ukur kembali koefisien torsi statis menggunakan kunci torsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rem servo vertikal terukur hanya mampu menahan 9 N·m dari rating katalog 16 N·m setelah 20 kali e-stop cepat beruntun. Hitung penurunan kapasitas torsi akibat glazing dan risiko terhadap beban 10 N·m. <em>Kunci singkat:</em> Turun $43{,}8\%$; tidak aman lagi menahan beban 10 N·m (wajib ganti pelat gesek). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup formulasi material kampas sinter logam tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kerusakan berulang kartu output PLC akibat transien</em>, subbab ini menjadi fondasi langsung untuk <em>Forensik kegagalan ganda akibat longgarnya pengunci celah rem</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitas torsi statis rem yang tinggi otomatis berarti ketahanan panas gesek dinamis juga tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Forensik kegagalan ganda akibat longgarnya pengunci celah rem</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menyusun rekonstruksi kronologis insiden gagal lepas yang memicu overheat motor dan trips beruntun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rekonstruksi kronologis insiden gagal lepas yang memicu overheat motor dan trips beruntun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Perawatan preventif rem yang paling murah namun paling berdampak adalah pengukuran rutin feeler gauge.</li><li>Urutan evaluasi: ukur celah udara rem di empat kuadran ($0^\circ, 90^\circ, 180^\circ, 270^\circ$).</li><li>Batasan desain dan mitigasi: cek apakah ketebalan celah tak merata akibat baut kendor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perawatan preventif rem yang paling murah namun paling berdampak adalah pengukuran rutin feeler gauge.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur celah udara rem di empat kuadran ($0^\circ, 90^\circ, 180^\circ, 270^\circ$); 2. Cek apakah ketebalan celah tak merata akibat baut kendor; 3. Tetapkan jadwal inspeksi dan tanda cat anti-putar (torque stripe) pada baut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Celah udara rem terukur $0{,}75$ mm pada sisi kiri dan $0{,}30$ mm pada sisi kanan (batas maksimum $0{,}60$ mm). Jelaskan dampak mekanik dan koreksi perawatan yang wajib dilakukan. <em>Kunci singkat:</em> Pelat jangkar miring sehingga terseret dan tidak melepas penuh; setel ulang rata ke celah nominal dan beri torque stripe. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur penggantian pegas rem bertekanan khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik glazing kampas dan kegagalan torsi rem servo</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan pemilihan solenoid pengunci pintu berbeban pegas</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu bau hangus kampas atau alarm overload motor muncul sebelum memeriksa celah rem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan sizing solenoid, aktuator, dan rem</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan sizing solenoid, aktuator, dan rem melalui rangkaian materi: Latihan pemilihan solenoid pengunci pintu berbeban pegas, Latihan sizing PWM economizer untuk solenoid kontinu, Latihan sizing aktuator linier untuk pendorong meja geser, Latihan sizing rem magnetik fail-safe untuk gantry vertikal, Latihan pemilihan peredam TVS dan rating kontaktor.</p>

  <details>
  <summary><h3>A. Latihan pemilihan solenoid pengunci pintu berbeban pegas</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung gaya tarik awal yang dibutuhkan pada tegangan minimum dan kondisi koil panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya tarik awal yang dibutuhkan pada tegangan minimum dan kondisi koil panas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Gaya desain minimum $F_{\text{des}} = SF \cdot (F_{\text{pegas}} + F_{\text{gesek}}) / (k_V^2 \cdot k_T)$ (pendekatan praktis untuk tegangan dan suhu).</li><li>Urutan evaluasi: ukur gaya pegas pengembali pada langkah awal maksimum.</li><li>Batasan desain dan mitigasi: tambahkan margin gesekan mekanik dan faktor keamanan $1{,}3$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya desain minimum $F_{\text{des}} = SF \cdot (F_{\text{pegas}} + F_{\text{gesek}}) / (k_V^2 \cdot k_T)$ (pendekatan praktis untuk tegangan dan suhu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur gaya pegas pengembali pada langkah awal maksimum; 2. Tambahkan margin gesekan mekanik dan faktor keamanan $1{,}3$; 3. Evaluasi kondisi terburuk tegangan $-10\%$ dan koil panas ($R$ naik $25$–$30\%$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengunci pintu membutuhkan gaya awal $12$ N pada langkah 6 mm (tegangan 24 V ±10%). Dengan margin $1{,}3$, berapa gaya katalog nominal dingin yang wajar dicari? <em>Kunci singkat:</em> Minimal sekitar $25$–$30$ N pada langkah 6 mm agar tetap aman saat panas dan tegangan rendah. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain geometri kait mekanik pengunci pintu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Forensik kegagalan ganda akibat longgarnya pengunci celah rem</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan sizing PWM economizer untuk solenoid kontinu</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih solenoid tepat pada 12 N di 6 mm tanpa mempertimbangkan jatuh tegangan kabel dan pemanasan koil.</p>

  </details>

  <details>
  <summary><h3>B. Latihan sizing PWM economizer untuk solenoid kontinu</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menentukan durasi pulsa tarik, frekuensi PWM, dan pengurangan daya panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan durasi pulsa tarik, frekuensi PWM, dan pengurangan daya panas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Pada duty cycle $d$, arus rata-rata $I_{\text{avg}} \approx d \cdot I_{\text{max}}$ (dengan freewheeling baik) sehingga daya panas turun sebesar $d^2$.</li><li>Urutan evaluasi: cek waktu tarik maksimum katalog dan kalikan $2{,}5$ untuk $t_{\text{pull}}$.</li><li>Batasan desain dan mitigasi: tentukan duty cycle tahan agar gaya tetap $2\times$ gaya pegas di posisi tertutup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada duty cycle $d$, arus rata-rata $I_{\text{avg}} \approx d \cdot I_{\text{max}}$ (dengan freewheeling baik) sehingga daya panas turun sebesar $d^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek waktu tarik maksimum katalog dan kalikan $2{,}5$ untuk $t_{\text{pull}}$; 2. Tentukan duty cycle tahan agar gaya tetap $2\times$ gaya pegas di posisi tertutup; 3. Hitung penghematan daya panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid 24 V / 2 A (48 W) dijalankan PWM holding pada duty $d=0{,}35$ setelah pulsa tarik 150 ms. Hitung arus holding dan daya tembaga koil kira-kira. <em>Kunci singkat:</em> $I_{\text{hold}}\approx 0{,}70$ A; $P_{\text{hold}}\approx 0{,}35^2 \times 48 \approx 5{,}9$ W (hemat $88\%$!). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan riak arus puncak-ke-puncak terhadap induktansi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan pemilihan solenoid pengunci pintu berbeban pegas</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan sizing aktuator linier untuk pendorong meja geser</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung daya koil PWM memakai faktor $d$ alih-alih $d^2$ saat memakai arus bebas (freewheeling) yang rata.</p>

  </details>

  <details>
  <summary><h3>C. Latihan sizing aktuator linier untuk pendorong meja geser</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung gaya dorong, daya motor, dan verifikasi tekuk Euler pada batang aktuator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya dorong, daya motor, dan verifikasi tekuk Euler pada batang aktuator.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Gaya gesek meja $F_f = \mu m g$.</li><li>Urutan evaluasi: hitung total gaya dorong $F = F_f + F_a$.</li><li>Batasan desain dan mitigasi: periksa batas tekuk Euler $F_{\text{cr}}$ pada ekstensi penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya gesek meja $F_f = \mu m g$; percepatan $F_a = m a$; torsi motor $T = F p_s / (2\pi \eta)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total gaya dorong $F = F_f + F_a$; 2. Periksa batas tekuk Euler $F_{\text{cr}}$ pada ekstensi penuh; 3. Verifikasi daya dan kecepatan dorong sesuai siklus waktu mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meja bermassa $m=120$ kg ($\mu=0{,}20$) didorong horizontal dengan percepatan $0{,}5\ \text{m/s}^2$. Hitung gaya dorong puncak total yang diperlukan aktuator. <em>Kunci singkat:</em> $F = 0{,}2(120)(9{,}81) + 120(0{,}5) \approx 295{,}4$ N. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan panduan rel baja linier meja.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan sizing PWM economizer untuk solenoid kontinu</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan sizing rem magnetik fail-safe untuk gantry vertikal</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koefisien gesek awal statis ($\mu_s$) yang lebih tinggi dibanding gesek kinetik saat start.</p>

  </details>

  <details>
  <summary><h3>D. Latihan sizing rem magnetik fail-safe untuk gantry vertikal</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menghitung torsi penahan statis, energi henti darurat, dan waktu jatuh beban maksimum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung torsi penahan statis, energi henti darurat, dan waktu jatuh beban maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Jarak berhenti sudut $\theta_s = \frac{\omega_0^2 J}{2(T_b - T_L)}$.</li><li>Urutan evaluasi: hitung torsi gravitasi terefleksi ke poros motor/rem.</li><li>Batasan desain dan mitigasi: pastikan $T_b \ge 2 T_L$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak berhenti sudut $\theta_s = \frac{\omega_0^2 J}{2(T_b - T_L)}$; energi panas $E_b = T_b \theta_s$ (untuk beban membantu turun).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung torsi gravitasi terefleksi ke poros motor/rem; 2. Pastikan $T_b \ge 2 T_L$; 3. Hitung jarak luncur turun saat e-stop termasuk jeda tunda penutupan rem ($t_d$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Torsi gravitasi poros $T_L=5$ N·m, inersia $J=0{,}01$ kg·m², putaran turun $\omega_0=100$ rad/s, torsi rem $T_b=15$ N·m. Hitung waktu deselerasi setelah rem menggigit (abaikan jeda koil). <em>Kunci singkat:</em> $t_s = J\omega_0 / (T_b - T_L) = 1{,}0 / 10 = 0{,}10$ s. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan elastisitas sabuk transmisi saat rem mengunci mendadak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan sizing aktuator linier untuk pendorong meja geser</em>, subbab ini menjadi fondasi langsung untuk <em>Latihan pemilihan peredam TVS dan rating kontaktor</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan alih-alih memperhitungkan arah gravitasi sehingga waktu henti turun jauh lebih lama dari hitungan mendatar.</p>

  </details>

  <details>
  <summary><h3>E. Latihan pemilihan peredam TVS dan rating kontaktor</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menggabungkan perhitungan energi induktif dengan verifikasi kategori pemakaian IEC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan perhitungan energi induktif dengan verifikasi kategori pemakaian IEC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Daya pulsa rata-rata TVS $P_{\text{tvs}} = W_m \cdot f_{\text{sw}}$ dengan $W_m = \frac{1}{2} L I^2$.</li><li>Urutan evaluasi: hitung energi satu pulsa $W_m$.</li><li>Batasan desain dan mitigasi: kalikan frekuensi operasi maksimum untuk memastikan rating termal TVS.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya pulsa rata-rata TVS $P_{\text{tvs}} = W_m \cdot f_{\text{sw}}$ dengan $W_m = \frac{1}{2} L I^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi satu pulsa $W_m$; 2. Kalikan frekuensi operasi maksimum untuk memastikan rating termal TVS; 3. Cek rating kategori DC-13 / AC-3 pada kontaktor pengendali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid $L=50$ mH berarus $I=2$ A diputus 2 kali per detik memakai TVS. Hitung energi per pulsa dan daya rata-rata yang diserap TVS. <em>Kunci singkat:</em> $W_m=0{,}10$ J; $P_{\text{avg}}=0{,}20$ W. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan lonjakan arus kapasitor filter jala-jala.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan sizing rem magnetik fail-safe untuk gantry vertikal</em>, subbab ini menjadi fondasi langsung untuk <em>Spesifikasi mekanik dan anggaran waktu sortir</em>. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih TVS bertegangan clamp di bawah tegangan puncak suplai sehingga TVS bocor dan cepat hangus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kajian kasus katup sortir dan pengunci cepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus katup sortir dan pengunci cepat melalui rangkaian materi: Spesifikasi mekanik dan anggaran waktu sortir, Arsitektur over-excitation dan pemutusan cepat TVS, Pemilihan material bantalan peredam kejut mekanik, Deteksi kegagalan macet dan alarm otomatis di HMI, Ringkasan hasil uji daya tahan dan daftar suku cadang.</p>

  <details>
  <summary><h3>A. Spesifikasi mekanik dan anggaran waktu sortir</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menerjemahkan target produksi 300 unit per menit menjadi batas waktu pull-in dan drop-out solenoid.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan target produksi 300 unit per menit menjadi batas waktu pull-in dan drop-out solenoid.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Pada laju 300 unit/menit ($5$ unit/detik), jendela waktu satu siklus penuh adalah $200$ ms termasuk jeda pemisahan.</li><li>Urutan evaluasi: hitung periode siklus minimum dari target kapasitas produksi.</li><li>Batasan desain dan mitigasi: bagi waktu untuk deteksi sensor, tunda konveyor, aktuasi maju, dorong, dan kembali.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada laju 300 unit/menit ($5$ unit/detik), jendela waktu satu siklus penuh adalah $200$ ms termasuk jeda pemisahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung periode siklus minimum dari target kapasitas produksi; 2. Bagi waktu untuk deteksi sensor, tunda konveyor, aktuasi maju, dorong, dan kembali; 3. Sisakan margin keselamatan minimal $25\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika mesin sortir bekerja pada $5$ unit/detik ($200$ ms/siklus) dan waktu transit produk di depan ejector $60$ ms, berapa batas waktu maksimum total pull-in + dorong? <em>Kunci singkat:</em> Sekitar $40$–$45$ ms (sisakan margin untuk jitter sensor). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain sistem konveyor paralel multi-jalur.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Latihan pemilihan peredam TVS dan rating kontaktor</em>, subbab ini menjadi fondasi langsung untuk <em>Arsitektur over-excitation dan pemutusan cepat TVS</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu pemrosesan PLC dan debounce sensor optik dalam anggaran waktu milidetik.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur over-excitation dan pemutusan cepat TVS</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mendesain driver solenoid cepat agar target waktu tarik dan kembali tercapai tanpa overheat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendesain driver solenoid cepat agar target waktu tarik dan kembali tercapai tanpa overheat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Kombinasi pulsa 36 V (pull-in) -> PWM 12 V (holding) -> clamp TVS 40 V (drop-out cepat).</li><li>Urutan evaluasi: pilih solenoid berinduktansi rendah agar konstanta $L/R$ kecil.</li><li>Batasan desain dan mitigasi: terapkan pulsa over-excitation terbatas waktu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi pulsa 36 V (pull-in) -> PWM 12 V (holding) -> clamp TVS 40 V (drop-out cepat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih solenoid berinduktansi rendah agar konstanta $L/R$ kecil; 2. Terapkan pulsa over-excitation terbatas waktu; 3. Gunakan TVS/Zener tinggi agar plunger kembali sebelum produk berikutnya melintas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ejector sortir ($L=15$ mH, $R=6\ \Omega$, $\tau=2{,}5$ ms) dijalankan 5 Hz ($200$ ms/siklus) dengan pulsa over-excitation 36 V selama 10 ms lalu holding 12 V (2 A puncak → 0,8 A tahan) dan clamp TVS 40 V. Hitung energi magnet puncak dan daya disipasi rata-rata TVS. <em>Kunci singkat:</em> $W_m=0{,}5(0{,}015)(2)^2=0{,}030$ J (pada 2 A); $P_{\text{TVS}}=0{,}030\times 5=0{,}15$ W. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup skematik board PCB driver multi-kanal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Spesifikasi mekanik dan anggaran waktu sortir</em>, subbab ini menjadi fondasi langsung untuk <em>Pemilihan material bantalan peredam kejut mekanik</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan tegangan over-excitation terlalu lama sehingga suhu koil melonjak saat antrean produk padat.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan material bantalan peredam kejut mekanik</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menekan kebisingan benturan dan kelelahan logam pada jutaan siklus aktuasi cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menekan kebisingan benturan dan kelelahan logam pada jutaan siklus aktuasi cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Plunger berkecepatan tinggi mentransfer energi kinetik ke penahan akhir (end stop).</li><li>Urutan evaluasi: hitung perkiraan jumlah siklus tahunan (mis. $5\text{ /s} \times 8\text{ jam} \approx 50$ juta siklus/tahun).</li><li>Batasan desain dan mitigasi: pilih stopper poliuretan atau pegas penahan yang dapat diganti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plunger berkecepatan tinggi mentransfer energi kinetik ke penahan akhir (end stop); elastomer/poliuretan meredam tumbukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung perkiraan jumlah siklus tahunan (mis. $5\text{ /s} \times 8\text{ jam} \approx 50$ juta siklus/tahun); 2. Pilih stopper poliuretan atau pegas penahan yang dapat diganti; 3. Pantau retaknya pin penghubung secara berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin beroperasi 16 jam/hari, 300 hari/tahun pada rata-rata 1 aktuasi/detik. Hitung estimasi siklus tahunan mekanisme solenoid. <em>Kunci singkat:</em> $1\times 16\times 3600\times 300 = 17{,}28$ juta siklus/tahun. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis kelelahan (S-N curve) logam titanium khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arsitektur over-excitation dan pemutusan cepat TVS</em>, subbab ini menjadi fondasi langsung untuk <em>Deteksi kegagalan macet dan alarm otomatis di HMI</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan plunger baja menumbuk rangka baja keras tanpa bantalan sehingga muncul paku jamur (mushrooming) dan suara memekakkan.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi kegagalan macet dan alarm otomatis di HMI</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menggunakan umpan balik sensor arus atau limit optik untuk mencegah tumpukan produk rusak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan umpan balik sensor arus atau limit optik untuk mencegah tumpukan produk rusak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Pemantauan arus puncak dan keberadaan cekungan arus (dip) memastikan plunger benar-benar berpindah posisi.</li><li>Urutan evaluasi: pasang sensor arus inline atau reed switch di ujung gerak.</li><li>Batasan desain dan mitigasi: bandingkan status perintah vs status aktual dalam jendela timeout (mis. 50 ms).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemantauan arus puncak dan keberadaan cekungan arus (dip) memastikan plunger benar-benar berpindah posisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang sensor arus inline atau reed switch di ujung gerak; 2. Bandingkan status perintah vs status aktual dalam jendela timeout (mis. 50 ms); 3. Aktifkan alarm penolakan dan hentikan konveyor bila gagal 3 kali berturut-turut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apa keuntungan memantau kegagalan ejector secara waktu nyata dibanding menunggu inspeksi manual di akhir shift? <em>Kunci singkat:</em> Mencegah ratusan produk cacat lolos ke kemasan karena satu tuas patah atau kotoran mengganjal. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem sortir visi berbasis kecerdasan buatan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemilihan material bantalan peredam kejut mekanik</em>, subbab ini menjadi fondasi langsung untuk <em>Ringkasan hasil uji daya tahan dan daftar suku cadang</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan alarm tunggal tanpa pencatat log sehingga gangguan intermiten sulit dilacak.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan hasil uji daya tahan dan daftar suku cadang</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menetapkan protokol burn-in awal dan inventaris cadangan bagi jalur produksi kritis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan protokol burn-in awal dan inventaris cadangan bagi jalur produksi kritis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Uji burn-in 100.000 siklus pada suhu kerja memastikan pengencang tidak longgar dan suhu koil stabil.</li><li>Urutan evaluasi: rekam suhu casing maksimum pada siklus produksi terpadat.</li><li>Batasan desain dan mitigasi: verifikasi tidak ada pergeseran waktu tarik/lepas sebelum dan sesudah burn-in.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji burn-in 100.000 siklus pada suhu kerja memastikan pengencang tidak longgar dan suhu koil stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam suhu casing maksimum pada siklus produksi terpadat; 2. Verifikasi tidak ada pergeseran waktu tarik/lepas sebelum dan sesudah burn-in; 3. Simpan cadangan koil, plunger, bumper karet, dan modul TVS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen mekanik kecil apa yang paling ekonomis disimpan sebagai cadangan rutin pada solenoid kecepatan tinggi? <em>Kunci singkat:</em> Bantalan stopper karet/poliuretan, pegas pengembali, dan pin clevis. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manajemen gudang ERP penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Deteksi kegagalan macet dan alarm otomatis di HMI</em>, subbab ini menjadi fondasi langsung untuk <em>Persyaratan beban, kecepatan, dan analisis risiko keselamatan</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mendokumentasikan arah pemasangan pegas dan cincin spacer saat penggantian cepat di shift malam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kajian kasus lift beban ringan dengan rem magnetik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus lift beban ringan dengan rem magnetik melalui rangkaian materi: Persyaratan beban, kecepatan, dan analisis risiko keselamatan, Pemilihan motor, gearbox, dan rem spring-applied terpadu, Pengkabelan kontaktor ganda dan urutan pelepasan rem, Uji jatuh daya (power-loss test) dan verifikasi jarak luncur, Prosedur pelepasan manual darurat dan pemeliharaan.</p>

  <details>
  <summary><h3>A. Persyaratan beban, kecepatan, dan analisis risiko keselamatan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada mendefinisikan profil beban vertikal serta skenario kegagalan berbahaya sesuai ISO 13849-1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan profil beban vertikal serta skenario kegagalan berbahaya sesuai ISO 13849-1.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Bahaya utama lift beban adalah jatuh bebas beban akibat putus daya, kegagalan drive, atau selip kopling.</li><li>Urutan evaluasi: tetapkan beban maksimum kerja (SWL), massa kabin/kereta, dan kecepatan nominal.</li><li>Batasan desain dan mitigasi: identifikasi semua skenario kegagalan tunggal yang dapat menjatuhkan beban.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahaya utama lift beban adalah jatuh bebas beban akibat putus daya, kegagalan drive, atau selip kopling.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan beban maksimum kerja (SWL), massa kabin/kereta, dan kecepatan nominal; 2. Identifikasi semua skenario kegagalan tunggal yang dapat menjatuhkan beban; 3. Tetapkan kewajiban rem fail-safe spring-applied.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lift barang mengangkat beban 150 kg plus kereta 50 kg (total 200 kg) pada kecepatan 0,4 m/s. Hitung gaya tarik gravitasi statis total. <em>Kunci singkat:</em> $F_g = 200 \times 9{,}81 = 1.962$ N. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup regulasi lift penumpang manusia EN 81.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Ringkasan hasil uji daya tahan dan daftar suku cadang</em>, subbab ini menjadi fondasi langsung untuk <em>Pemilihan motor, gearbox, dan rem spring-applied terpadu</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung torsi hanya dari berat barang 150 kg tanpa memasukkan massa kereta, rantai, dan fixture.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan motor, gearbox, dan rem spring-applied terpadu</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memadukan penggerak utama dengan rem power-off yang mampu menahan $2\times$ beban penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan penggerak utama dengan rem power-off yang mampu menahan $2\times$ beban penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Pada sistem transmisi berefisiensi tinggi (heliks/planetari + ball screw/drum), seluruh beban statis ditanggung oleh rem saat daya mati.</li><li>Urutan evaluasi: pilih motor dengan rem fail-safe yang terpasang langsung di poros motor (atau rem sekunder di drum bila rantai rawan putus).</li><li>Batasan desain dan mitigasi: pastikan torsi rem $\ge 2{,}0 \times T_{\text{statis}}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem transmisi berefisiensi tinggi (heliks/planetari + ball screw/drum), seluruh beban statis ditanggung oleh rem saat daya mati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih motor dengan rem fail-safe yang terpasang langsung di poros motor (atau rem sekunder di drum bila rantai rawan putus); 2. Pastikan torsi rem $\ge 2{,}0 \times T_{\text{statis}}$; 3. Verifikasi rating energi henti darurat $E_b$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika torsi gravitasi terefleksi ke poros motor adalah $6{,}0$ N·m, berapa torsi nominal minimum rem fail-safe yang dipilih ($SF=2{,}0$)? <em>Kunci singkat:</em> Minimal $12{,}0$ N·m. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kabel baja (wire rope) dan puli majemuk.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Persyaratan beban, kecepatan, dan analisis risiko keselamatan</em>, subbab ini menjadi fondasi langsung untuk <em>Pengkabelan kontaktor ganda dan urutan pelepasan rem</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan pengereman regeneratif drive listrik untuk menahan beban saat operator menekan tombol darurat.</p>

  </details>

  <details>
  <summary><h3>C. Pengkabelan kontaktor ganda dan urutan pelepasan rem</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada merancang interlok elektrik agar rem tidak pernah terbuka tanpa torsi motor siap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang interlok elektrik agar rem tidak pernah terbuka tanpa torsi motor siap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Gunakan penyearah/modul pelepas cepat di sisi AC/DC rem sehingga saat e-stop ditekan, kontaktor safety langsung memutus sisi DC koil rem.</li><li>Urutan evaluasi: putus suplai rem pada sisi DC (bukan hanya sisi AC penyearah!) agar rem mengunci segera.</li><li>Batasan desain dan mitigasi: pastikan urutan servo-ON mendahului sinyal buka rem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan penyearah/modul pelepas cepat di sisi AC/DC rem sehingga saat e-stop ditekan, kontaktor safety langsung memutus sisi DC koil rem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Putus suplai rem pada sisi DC (bukan hanya sisi AC penyearah!) agar rem mengunci segera; 2. Pastikan urutan servo-ON mendahului sinyal buka rem; 3. Sambungkan kontak bantu kontaktor ke pemantauan EDM relay keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa memutus hanya sisi AC sebelum penyearah jembatan pada rem DC menyebabkan waktu jatuh beban lebih lambat? <em>Kunci singkat:</em> Dioda penyearah menjadi jalur freewheeling bagi energi magnet koil rem sehingga fluks meluruh jauh lebih lambat. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain papan terminal tahan getaran khusus hoist besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemilihan motor, gearbox, dan rem spring-applied terpadu</em>, subbab ini menjadi fondasi langsung untuk <em>Uji jatuh daya (power-loss test) dan verifikasi jarak luncur</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang pemutus rem hanya di sisi primer penyearah tanpa memutus sisi DC koil rem.</p>

  </details>

  <details>
  <summary><h3>D. Uji jatuh daya (power-loss test) dan verifikasi jarak luncur</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada membuktikan kinerja keselamatan rem pada beban penuh dalam kondisi darurat nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kinerja keselamatan rem pada beban penuh dalam kondisi darurat nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Uji terima wajib menyimulasikan pemutusan daya tiba-tiba saat beban penuh bergerak turun pada kecepatan puncak.</li><li>Urutan evaluasi: siapkan area bebas orang di bawah lintasan beban.</li><li>Batasan desain dan mitigasi: lakukan uji henti turun beban 100% dan ukur jarak luncur hingga berhenti total.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji terima wajib menyimulasikan pemutusan daya tiba-tiba saat beban penuh bergerak turun pada kecepatan puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan area bebas orang di bawah lintasan beban; 2. Lakukan uji henti turun beban 100% dan ukur jarak luncur hingga berhenti total; 3. Pastikan kampas dingin kembali dan tidak berbau hangus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila beban turun $v_0=0{,}4$ m/s dan jeda penutupan rem $t_d=0{,}15$ s (asumsi kecepatan konstan selama jeda, abaikan percepatan jatuh bebas sesaat) sebelum deselerasi $2\ \text{m/s}^2$ dimulai, hitung jarak luncur total. <em>Kunci singkat:</em> Jarak jeda $0{,}06$ m + jarak rem $0{,}04$ m $= 0{,}10$ m (bila jatuh bebas dihitung: $s_d=0{,}4(0{,}15)+0{,}5(9{,}81)(0{,}15)^2\approx 0{,}170$ m). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur inspeksi sertifikasi pihak ketiga Disnaker/K3.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengkabelan kontaktor ganda dan urutan pelepasan rem</em>, subbab ini menjadi fondasi langsung untuk <em>Prosedur pelepasan manual darurat dan pemeliharaan</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji rem saat naik atau saat kereta kosong sehingga jarak luncur beban penuh tak pernah diketahui.</p>

  </details>

  <details>
  <summary><h3>E. Prosedur pelepasan manual darurat dan pemeliharaan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menyediakan akses aman untuk menurunkan beban secara terkendali saat listrik padam lama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan akses aman untuk menurunkan beban secara terkendali saat listrik padam lama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Banyak rem spring-applied menyediakan tuas pelepas manual (manual release lever) untuk kondisi pemadaman darurat.</li><li>Urutan evaluasi: pastikan prosedur tertulis melarang pelepasan tuas manual jika beban belum ditopang atau kecepatan tak terkendali.</li><li>Batasan desain dan mitigasi: tetapkan interval pengecekan celah udara rem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak rem spring-applied menyediakan tuas pelepas manual (manual release lever) untuk kondisi pemadaman darurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan prosedur tertulis melarang pelepasan tuas manual jika beban belum ditopang atau kecepatan tak terkendali; 2. Tetapkan interval pengecekan celah udara rem; 3. Periksa fungsi sakelar batas atas/bawah sebelum operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apa bahaya fatal jika teknisi menarik tuas pelepas manual rem pada lift bermuatan penuh yang sedang menggantung tinggi? <em>Kunci singkat:</em> Beban langsung jatuh bebas dan mempercepat tanpa kendali hingga menghantam dasar lintasan. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem penangkap darurat mekanik (safety gear / parachute).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji jatuh daya (power-loss test) dan verifikasi jarak luncur</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran resistansi dingin, induktansi, dan uji isolasi</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan tuas pelepas manual terpasang terus di bodi rem sehingga bisa tersenggol tak sengaja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pengujian, diagnostik, dan perawatan aktuator</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengujian, diagnostik, dan perawatan aktuator melalui rangkaian materi: Pengukuran resistansi dingin, induktansi, dan uji isolasi, Analisis gelombang arus aktuasi memakai osiloskop, Inspeksi mekanik celah udara, pin clevis, dan bantalan, Diagnostik cepat kegagalan solenoid dan kontaktor, Uji fungsi berkala rangkaian keselamatan rem dan kontaktor, Penyusunan log aset dan standar penggantian komponen.</p>

  <details>
  <summary><h3>A. Pengukuran resistansi dingin, induktansi, dan uji isolasi</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memverifikasi kesehatan listrik koil solenoid dan rem sebelum atau sesudah gangguan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kesehatan listrik koil solenoid dan rem sebelum atau sesudah gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Perbandingan resistansi DC koil terhadap spesifikasi pabrik mendeteksi lilitan putus atau hubung singkat antar-lilitan.</li><li>Urutan evaluasi: putuskan daya dan semua kabel elektronik sensitif.</li><li>Batasan desain dan mitigasi: ukur resistansi antar-terminal koil dengan ohmmeter pada suhu ruang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan resistansi DC koil terhadap spesifikasi pabrik mendeteksi lilitan putus atau hubung singkat antar-lilitan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Putuskan daya dan semua kabel elektronik sensitif; 2. Ukur resistansi antar-terminal koil dengan ohmmeter pada suhu ruang; 3. Uji insulasi koil ke rangka logam memakai megger (umumnya $>10\ \text{M}\Omega$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid 24 V beresistansi spesifikasi $12\ \Omega$ ternyata terbaca $4\ \Omega$ saat diukur dingin. Apa dugaan kerusakannya? <em>Kunci singkat:</em> Hubung singkat antar-lilitan akibat isolasi kawat email meleleh (shorted turns). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji lonjakan tegangan impuls (surge comparison test).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prosedur pelepasan manual darurat dan pemeliharaan</em>, subbab ini menjadi fondasi langsung untuk <em>Analisis gelombang arus aktuasi memakai osiloskop</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji tahanan isolasi tanpa melepas dioda flyback internal sehingga hasil baca terlihat seperti hubung singkat.</p>

  </details>

  <details>
  <summary><h3>B. Analisis gelombang arus aktuasi memakai osiloskop</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menggunakan profil arus transien untuk mendeteksi plunger macet atau gesekan meningkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan profil arus transien untuk mendeteksi plunger macet atau gesekan meningkat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Kurva arus sehat menunjukkan kenaikan eksponensial awal, cekungan (dip) saat plunger menutup, lalu nilai mantap.</li><li>Urutan evaluasi: pasang clamp arus DC atau resistor shunt kecil seri dengan koil.</li><li>Batasan desain dan mitigasi: rekam gelombang dari $t=0$ saat perintah aktif diberikan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva arus sehat menunjukkan kenaikan eksponensial awal, cekungan (dip) saat plunger menutup, lalu nilai mantap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang clamp arus DC atau resistor shunt kecil seri dengan koil; 2. Rekam gelombang dari $t=0$ saat perintah aktif diberikan; 3. Bandingkan waktu munculnya cekungan terhadap data baseline awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat koil solenoid aktif, arus naik mulus secara eksponensial tanpa cekungan (dip) sedikit pun. Apa arti fisiknya? <em>Kunci singkat:</em> Plunger tidak bergerak (macet mekanik atau tertahan beban terlalu berat). <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemeliharaan prediktif berbasis pembelajaran mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran resistansi dingin, induktansi, dan uji isolasi</em>, subbab ini menjadi fondasi langsung untuk <em>Inspeksi mekanik celah udara, pin clevis, dan bantalan</em>. <em>Sumber:</em> Roters, H. C. (1941). <em>Electromagnetic Devices</em>. John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa tegangan 24 V dengan multimeter biasa sehingga gejala macet mekanik tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>C. Inspeksi mekanik celah udara, pin clevis, dan bantalan</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menemukan keausan awal sebelum menyebabkan kegagalan fungsi atau patah poros.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan keausan awal sebelum menyebabkan kegagalan fungsi atau patah poros.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Pemeriksaan rutin mencakup feeler gauge (rem), kekencangan pin clevis, kelurusan batang, dan kondisi seal debu.</li><li>Urutan evaluasi: periksa tidak adanya kelonggaran berlebih pada lubang pin engsel.</li><li>Batasan desain dan mitigasi: bersihkan kotoran menempel dari batang aktuator tanpa menggores krom.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan rutin mencakup feeler gauge (rem), kekencangan pin clevis, kelurusan batang, dan kondisi seal debu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tidak adanya kelonggaran berlebih pada lubang pin engsel; 2. Bersihkan kotoran menempel dari batang aktuator tanpa menggores krom; 3. Catat nilai celah udara rem untuk melacak laju keausan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa debu abrasif yang menempel pada batang aktuator yang tidak berpelindung wiper seal sangat mempercepat kerusakan? <em>Kunci singkat:</em> Saat batang memendek, partikel keras terbawa masuk menggores seal dan mengikis ulir internal. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi ulang sensor optik pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Analisis gelombang arus aktuasi memakai osiloskop</em>, subbab ini menjadi fondasi langsung untuk <em>Diagnostik cepat kegagalan solenoid dan kontaktor</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyemprot pelumas oli encer ke dalam rem gesek magnetik kering untuk menghilangkan bunyi berdecit.</p>

  </details>

  <details>
  <summary><h3>D. Diagnostik cepat kegagalan solenoid dan kontaktor</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menjalankan bagan alur pemecahan masalah terstruktur di lantai produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan bagan alur pemecahan masalah terstruktur di lantai produksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Gejala umum: tidak menarik sama sekali, menarik namun lemah/lambat, mendengung keras, overheat, atau gagal melepas.</li><li>Urutan evaluasi: ukur tegangan tepat di terminal koil saat perintah aktif.</li><li>Batasan desain dan mitigasi: jika tegangan normal tapi tidak bergerak, pisahkan beban mekanik untuk cek macet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gejala umum: tidak menarik sama sekali, menarik namun lemah/lambat, mendengung keras, overheat, atau gagal melepas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur tegangan tepat di terminal koil saat perintah aktif; 2. Jika tegangan normal tapi tidak bergerak, pisahkan beban mekanik untuk cek macet; 3. Jika gagal melepas, cek remanensi magnet, pegas patah, atau arus bocor SSR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solenoid tetap menempel sebentar setelah tegangan DC diputus dan dioda flyback terukur baik. Apa dua kemungkinan penyebab mekaniknya? <em>Kunci singkat:</em> Pegas balik lemah/patah, kotoran lengket pada plunger, atau magnetisme sisa (remanensi) pada permukaan kutub. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbaikan koil dengan penggulungan ulang manual.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Inspeksi mekanik celah udara, pin clevis, dan bantalan</em>, subbab ini menjadi fondasi langsung untuk <em>Uji fungsi berkala rangkaian keselamatan rem dan kontaktor</em>. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti koil baru tanpa memeriksa apakah relay/kontaktor atau mekanisme beban yang bermasalah.</p>

  </details>

  <details>
  <summary><h3>E. Uji fungsi berkala rangkaian keselamatan rem dan kontaktor</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada memastikan elemen pemutus darurat tetap bekerja penuh setelah bertahun-tahun beroperasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan elemen pemutus darurat tetap bekerja penuh setelah bertahun-tahun beroperasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Sesuai ISO 13849-1, uji pembuktian (proof test) mencegah kegagalan tersembunyi (latent fault) pada sistem keselamatan.</li><li>Urutan evaluasi: jadwalkan uji fungsi tombol e-stop dan kontaktor ganda minimal setiap kuartal.</li><li>Batasan desain dan mitigasi: verifikasi rem mengunci penuh saat daya diputus paksa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai ISO 13849-1, uji pembuktian (proof test) mencegah kegagalan tersembunyi (latent fault) pada sistem keselamatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jadwalkan uji fungsi tombol e-stop dan kontaktor ganda minimal setiap kuartal; 2. Verifikasi rem mengunci penuh saat daya diputus paksa; 3. Dokumentasikan tanggal, nama penguji, dan hasil lolos/gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa kesalahan pengelasan salah satu kontaktor seri dapat tidak disadari operator jika uji pembuktian tidak dilakukan? <em>Kunci singkat:</em> Karena kontaktor kedua masih memutus daya sehingga mesin tampak normal hingga kontaktor kedua ikut gagal. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit sertifikasi manajemen K3 tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Diagnostik cepat kegagalan solenoid dan kontaktor</em>, subbab ini menjadi fondasi langsung untuk <em>Penyusunan log aset dan standar penggantian komponen</em>. <em>Sumber:</em> ISO 13849-1 (<em>Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan sistem aman hanya karena tidak pernah terjadi kecelakaan tanpa pernah menguji fungsi e-stop.</p>

  </details>

  <details>
  <summary><h3>F. Penyusunan log aset dan standar penggantian komponen</h3></summary>

  <p><strong>Catatan:</strong> Pengujian teknis berfokus pada menstandarkan spesifikasi kode koil, tegangan, peredam, dan celah agar penggantian cepat bebas salah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menstandarkan spesifikasi kode koil, tegangan, peredam, dan celah agar penggantian cepat bebas salah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Parameter dan landasan fisik: Kartu aset memuat tegangan/AC-DC, duty cycle, jenis peredam, gaya/torsi katalog, celah udara nominal, dan nomor suku cadang.</li><li>Urutan evaluasi: beri label permanen pada kabel dan bodi aktuator.</li><li>Batasan desain dan mitigasi: catat tegangan dan polaritas peredam di dalam tutup soket.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kartu aset memuat tegangan/AC-DC, duty cycle, jenis peredam, gaya/torsi katalog, celah udara nominal, dan nomor suku cadang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri label permanen pada kabel dan bodi aktuator; 2. Catat tegangan dan polaritas peredam di dalam tutup soket; 3. Simpan riwayat tanggal ganti dan akar masalah untuk evaluasi keandalan desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa mencatat nomor versi tegangan koil (24 V DC vs 24 V AC) secara eksplisit pada label sangat penting saat penggantian darurat? <em>Kunci singkat:</em> Pemasangan koil DC pada catu AC atau sebaliknya akan langsung memicu dengung berat atau kebakaran koil. <strong>Latihan mandiri:</strong> Evaluasi ulang kasus di atas apabila beban utama meningkat 20% dan periksa apakah margin desain masih memadai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi ERP pembelian suku cadang otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum alur sejak <em>Uji fungsi berkala rangkaian keselamatan rem dan kontaktor</em> sebagai panduan aplikasi mesin. <em>Sumber:</em> IEC 60947-4-1 (<em>Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti suku cadang dari stok gudang hanya mencocokkan bentuk fisik luar tanpa membaca spesifikasi pelat nama.</p>

  </details>

</details>
