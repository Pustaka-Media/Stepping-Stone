<h1>UHPLC dan Kromatografi Ultra-Cepat</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> UHPLC (tekanan ›1000 bar, kolom sub-2 µm); keunggulan (kecepatan, resolusi); aplikasi (proteomik, metabolomik, high-throughput); aplikasi industri farmasi. TIDAK membahas HPLC konvensional (dibahas di Buku 02)</p>

<details>
<summary><h2>Bab 1: Evolusi menuju UHPLC dan Prinsip Kecepatan Ultra-Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan dorongan fisis pengembangan UHPLC bertekanan di atas 1000 bar tanpa mengulang dasar HPLC konvensional (dibahas di Buku 02).</p>

<details>
<summary><h3>A. Motivasi kromatografi ultra-cepat dan batasan efisiensi partikel 5 mikrometer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan antara ukuran partikel fase diam, tinggi pelat teoretis, dan kecepatan analisis.</p>
<h4>Poin bahasan</h4>
<p>Pengurangan diameter partikel ($d_p$) dari $5\,\mu\mathrm{m}$ ke sub-$2\,\mu\mathrm{m}$ ($1{,}7\text{–}1{,}9\,\mu\mathrm{m}$) secara tajam menurunkan suku difusi eddy ($A$) dan perpindahan massa ($C$). Hasilnya adalah kurva van Deemter yang jauh lebih datar pada laju alir tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tinggi pelat optimum teoritis berbanding lurus dengan ukuran partikel: $H_{\min} \approx 2\,d_p$, sehingga jumlah pelat $N = L / H \propto L / d_p$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan nilai $H_{\min}$ dan kecepatan linear optimum $u_{\mathrm{opt}} \propto 1/d_p$ sebelum memilih dimensi kolom UHPLC untuk menggantikan pemisahan lambat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menurunkan $d_p$ dari $5{,}0\,\mu\mathrm{m}$ ke $1{,}7\,\mu\mathrm{m}$ (faktor $2{,}94\times$) pada panjang kolom $100\,\mathrm{mm}$ yang sama menaikkan jumlah pelat teoretis dari sekitar $10\,000$ menjadi $29\,400$ pelat ($2{,}94\times$). Latihan: hitung perbandingan $N$ pada kolom $50\,\mathrm{mm}$ berpartikel $1{,}8\,\mu\mathrm{m}$ vs kolom $150\,\mathrm{mm}$ berpartikel $5{,}0\,\mu\mathrm{m}$.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada keuntungan fisika partikel sub-$2\,\mu\mathrm{m}$ pada UHPLC; teori HPLC konvensional dibahas di Buku 02. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan matematis bagi kurva van Deemter dan plot kinetik (Bab 2).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap penurunan ukuran partikel selalu menghasilkan efisiensi lebih tinggi meskipun instrumen memiliki volume ekstra-kolom besar.</p>
</details>

<details>
<summary><h3>B. Konsekuensi tekanan balik tinggi berdasarkan persamaan Kozeny-Carman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung lonjakan tekanan balik ketika diameter partikel diperkecil dan kecepatan linear ditingkatkan.</p>
<h4>Poin bahasan</h4>
<p>Penurunan ukuran partikel menyebabkan hambatan hidrolik meningkat drastis menurut hukum Darcy/Kozeny-Carman. Oleh sebab itu, sistem UHPLC dirancang beroperasi pada tekanan $1000\text{–}1500\,\mathrm{bar}$ ($15\,000\text{–}22\,000\,\mathrm{psi}$).</p>
<h4>Definisi &amp; notasi</h4>
<p>$\Delta P \propto \frac{\eta L u}{d_p^2}$, dengan $\eta$ viskositas fase gerak, $L$ panjang kolom, dan $u$ kecepatan linear. Pada kondisi $u_{\mathrm{opt}}$ ($u \propto 1/d_p$), $\Delta P \propto \frac{1}{d_p^3}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa batas tekanan maksimum pompa dan kolom sebelum mengganti partikel dari $5\,\mu\mathrm{m}$ ke sub-$2\,\mu\mathrm{m}$; kurangi panjang kolom bila tekanan mendekati batas sistem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengganti partikel dari $5{,}0\,\mu\mathrm{m}$ ke $1{,}7\,\mu\mathrm{m}$ pada $L$, $\eta$, dan $u$ yang sama menaikkan tekanan balik sebesar $(5{,}0/1{,}7)^2 = 8{,}65\times$. Jika dioperasikan pada $u_{\mathrm{opt}}$ masing-masing, tekanannya melonjak $(5{,}0/1{,}7)^3 = 25{,}4\times$. Latihan: hitung faktor kenaikan tekanan bila $d_p$ turun dari $3{,}5\,\mu\mathrm{m}$ ke $1{,}8\,\mu\mathrm{m}$ pada kecepatan linear tetap.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup penskalaan hidrolik dasar untuk kolom terkemas UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Langsung menjelaskan perlunya desain pompa bertekanan ultra-tinggi pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Memasang kolom sub-$2\,\mu\mathrm{m}$ pada sistem berbatas tekanan $400\,\mathrm{bar}$ sehingga pompa langsung mati akibat overpressure.</p>
</details>

<details>
<summary><h3>C. Tiga strategi pemanfaatan UHPLC: kecepatan, resolusi, dan sensitivitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih konfigurasi kolom UHPLC sesuai sasaran utama: mempercepat analisis, mempertinggi resolusi, atau menghemat pelarut.</p>
<h4>Poin bahasan</h4>
<p>Keunggulan pelat per meter partikel sub-$2\,\mu\mathrm{m}$ dapat dialokasikan pada tiga tujuan: (1) kolom pendek ($30\text{–}50\,\mathrm{mm}$) untuk waktu lari $5\text{–}10\times$ lebih cepat pada $N$ setara, (2) kolom panjang ($100\text{–}150\,\mathrm{mm}$) untuk resolusi jauh lebih tinggi bagi sampel kompleks, atau (3) laju alir rendah untuk menghemat pelarut organik hingga $80\%$.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika panjang kolom diperpendek sebanding ukuran partikel ($L_2/L_1 = d_{p2}/d_{p1}$) dan $u$ dinaikkan proporsional, $N$ tetap sama namun waktu lari turun sebesar faktor $(d_{p2}/d_{p1})^2$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan sasaran utama proyek terlebih dahulu (throughput vs resolusi) sebelum memilih kombinasi panjang $L$ dan diameter $d_c$ kolom UHPLC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memindahkan pemisahan dari kolom $150\,\mathrm{mm}$ ($5{,}0\,\mu\mathrm{m}$) ke $50\,\mathrm{mm}$ ($1{,}7\,\mu\mathrm{m}$) menjaga efisiensi $N$ setara ($150/5 = 30$ vs $50/1{,}7 = 29{,}4$) sembari memangkas waktu analisis hingga $(1{,}7/5{,}0)^2 \approx 1/8{,}6$ (hampir $9\times$ lebih cepat). Latihan: hitung rasio efisiensi $L/d_p$ untuk kolom $100\,\mathrm{mm}$ berpartikel $1{,}8\,\mu\mathrm{m}$ dibandingkan $250\,\mathrm{mm}$ berpartikel $5{,}0\,\mu\mathrm{m}$.</p>
<h4>Batas Cakupan</h4>
<p>Difokuskan pada arsitektur optimasi strategis UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan transfer metode (Bab 8) dan aplikasi high-throughput (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kolom $150\,\mathrm{mm}$ sub-$2\,\mu\mathrm{m}$ untuk analisis rutin sederhana yang hanya memerlukan resolusi dasar sehingga mengorbankan kecepatan.</p>
</details>

<details>
<summary><h3>D. Keuntungan efisiensi pelarut dan prinsip kimia hijau (green chemistry)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penghematan konsumsi fase gerak organik dan volume limbah laboratorium pada transisi ke UHPLC.</p>
<h4>Poin bahasan</h4>
<p>Penggunaan kolom diameter sempit ($2{,}1\,\mathrm{mm}$ ID) yang lebih pendek secara drastis mengurangi volume pelarut per injeksi. Selain menekan biaya pembelian pelarut grade LC-MS/HPLC, hal ini juga memangkas biaya pembuangan limbah beracun asetonitril dan metanol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Volume pelarut per injeksi: $V_{\mathrm{injeksi}} = F \times t_{\mathrm{run}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat total volume pelarut per sampel termasuk waktu re-ekuilibrasi saat membandingkan biaya operasional metode lama vs UHPLC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Metode lama ($1{,}0\,\mathrm{mL/min} \times 20\,\mathrm{min} = 20\,\mathrm{mL/sampel}$) yang ditransfer ke UHPLC ($0{,}40\,\mathrm{mL/min} \times 3\,\mathrm{min} = 1{,}2\,\mathrm{mL/sampel}$) menghemat $(20 - 1{,}2)/20 = 94\%$ konsumsi pelarut. Latihan: hitung total penghematan pelarut per bulan untuk $3000$ sampel bila volume turun dari $15\,\mathrm{mL}$ menjadi $2{,}0\,\mathrm{mL}$ per sampel.</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan dampak ekonomi dan lingkungan transisi ke UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Mendukung kelayakan investasi industri farmasi QC pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung penghematan pelarut tanpa menyertakan volume pembilasan jarum autosampler dan pengosongan sistem harian.</p>
</details>

<details>
<summary><h3>E. Definisi operasional batas sistem UHPLC (tekanan, volume tunda, dispersi)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan instrumen UHPLC sejati dari sistem HPLC tekanan menengah yang hanya ditingkatkan batas bar-nya.</p>
<h4>Poin bahasan</h4>
<p>Sebuah sistem UHPLC sejati tidak hanya mampu memompa di atas $1000\,\mathrm{bar}$, tetapi juga wajib memiliki volume tunda gradien (dwell volume) sangat kecil ($<150\text{–}350\,\mu\mathrm{L}$), dispersi ekstra-kolom ultra-rendah ($\sigma_{v,\mathrm{ec}}^2 < 5\text{–}15\,\mu\mathrm{L}^2$), serta laju akuisisi detektor tinggi ($40\text{–}100\,\mathrm{Hz}$).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kontribusi kehilangan efisiensi akibat ekstra-kolom: $\frac{N_{\mathrm{terukur}}}{N_{\mathrm{kolom}}} = \frac{\sigma_{v,\mathrm{kolom}}^2}{\sigma_{v,\mathrm{kolom}}^2 + \sigma_{v,\mathrm{ec}}^2}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi spesifikasi volume ekstra-kolom ($\sigma_{v,\mathrm{ec}}$) dan waktu naik detektor sebelum membeli atau memodifikasi instrumen untuk kolom $2{,}1 \times 50\,\mathrm{mm}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika varians volume puncak kolom UHPLC adalah $\sigma_{v,\mathrm{kolom}}^2 = 25\,\mu\mathrm{L}^2$ dan varians ekstra-kolom sistem $\sigma_{v,\mathrm{ec}}^2 = 25\,\mu\mathrm{L}^2$, efisiensi nyata jatuh menjadi $25/(25+25) = 50\%$. Latihan: hitung persen efisiensi yang tersisa bila $\sigma_{v,\mathrm{ec}}^2$ berhasil ditekan menjadi $5\,\mu\mathrm{L}^2$.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan spesifikasi perangkat keras inti UHPLC; rincian konstruksi tiap modul dibahas pada Bab 4–6. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat pengenalan sistem ekstra-kolom pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Memasang kolom $2{,}1 \times 50\,\mathrm{mm}$ sub-$2\,\mu\mathrm{m}$ ke instrumen ber-dispersi besar lalu menyalahkan kualitas kolom ketika puncak tampak lebar.</p>
</details>

</details>

<details>
<summary><h2>Bab 2: Teori van Deemter, Parameter Tereduksi, dan Plot Kinetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dasar teori kecepatan ultra-tinggi untuk membandingkan kinerja partikel berpori penuh, core-shell, dan monolitik.</p>

<details>
<summary><h3>A. Persamaan van Deemter dan pendataran suku C pada sub-2 mikrometer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan secara kuantitatif mengapa kolom sub-2 mikrometer mempertahankan efisiensi di atas kecepatan linear optimum.</p>
<h4>Poin bahasan</h4>
<p>Persamaan van Deemter $H = A + \frac{B}{u} + Cu$ memisahkan pelebaran pita menjadi difusi eddy ($A \propto d_p$), difusi longitudinal ($B/u$), dan hambatan perpindahan massa ($C \propto d_p^2$). Karena $C$ bergantung pada kuadrat diameter partikel, kurva sub-$2\,\mu\mathrm{m}$ hampir mendatar di wilayah laju alir tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penurunan $d_p$ dari $5\,\mu\mathrm{m}$ ke $1{,}7\,\mu\mathrm{m}$ menurunkan suku $C$ secara teoritis sebesar $(5{,}0/1{,}7)^2 \approx 8{,}65\times$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan laju alir $1{,}5\text{–}2{,}0\times$ di atas $u_{\mathrm{opt}}$ pada kolom sub-$2\,\mu\mathrm{m}$ untuk memangkas waktu analisis dengan kerugian efisiensi sangat minim.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu kolom memiliki $A = 2{,}0\,\mu\mathrm{m}$, $B = 2{,}0\,\mu\mathrm{m\cdot mm/s}$, dan $C = 0{,}2\,\mu\mathrm{m\cdot s/mm}$, pada $u = 1{,}0\,\mathrm{mm/s}$ diperoleh $H = 4{,}2\,\mu\mathrm{m}$. Saat $u$ digandakan menjadi $4{,}0\,\mathrm{mm/s}$, $H = 2{,}0 + 0{,}5 + 0{,}8 = 3{,}3\,\mu\mathrm{m}$ (tetap sangat tajam). Latihan: hitung $H$ pada $u = 8{,}0\,\mathrm{mm/s}$ menggunakan koefisien yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada perilaku suku $A, B, C$ di rezim UHPLC; penurunan rumus kromatografi klasik ada di Buku 02. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Mendasari perbandingan kinerja partikel di Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengoperasikan kolom sub-$2\,\mu\mathrm{m}$ pada laju alir terlalu lambat ($u \ll u_{\mathrm{opt}}$) sehingga terjebak pelebaran pita difusi longitudinal ($B/u$).</p>
</details>

<details>
<summary><h3>B. Kecepatan linear optimum dan difusi molekul kecil vs makromolekul</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan posisi $u_{\mathrm{opt}}$ untuk analit molekul kecil dibandingkan peptida dan protein.</p>
<h4>Poin bahasan</h4>
<p>Koefisien difusi ($D_m$) protein jauh lebih kecil ($10\text{–}100\times$) daripada molekul kecil. Akibatnya, hambatan perpindahan massa ($C \propto 1/D_m$) jauh lebih besar pada biomolekul sehingga laju alir optimumnya bergeser ke arah lebih rendah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan tereduksi optimum: $\nu_{\mathrm{opt}} = \frac{u_{\mathrm{opt}} d_p}{D_m} \approx 3\text{–}5$ pada fase terbalik standar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pemisahan peptida atau protein utuh pada UHPLC, operasikan pada suhu tinggi ($60\text{–}80\,^\circ\mathrm{C}$) guna meningkatkan $D_m$ dan menekan suku $C$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu molekul kecil ($D_m = 1{,}0 \times 10^{-5}\,\mathrm{cm^2/s}$) memiliki $u_{\mathrm{opt}} = 2{,}5\,\mathrm{mm/s}$ pada $d_p = 1{,}7\,\mu\mathrm{m}$, maka molekul dengan $D_m = 2{,}5 \times 10^{-6}\,\mathrm{cm^2/s}$ ($4\times$ lebih lambat) membutuhkan $u_{\mathrm{opt}} = 0{,}625\,\mathrm{mm/s}$. Latihan: hitung nilai kecepatan linear tereduksi $\nu$ bila $u = 2{,}0\,\mathrm{mm/s}$, $d_p = 2{,}0\,\mu\mathrm{m}$, dan $D_m = 1{,}0 \times 10^{-9}\,\mathrm{m^2/s}$.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup perbedaan kinetik molekul kecil vs biomolekul pada UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Relevan langsung dengan pemanasan suhu tinggi (Bab 7) dan proteomik (Bab 12).</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan pemisahan protein utuh dengan laju alir cepat khas molekul kecil pada suhu ruang sehingga puncak melebar ekstrem.</p>
</details>

<details>
<summary><h3>C. Tinggi pelat tereduksi (h) sebagai tolok ukur kualitas pengemasan kolom</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan parameter tak-berdimensi $h = H/d_p$ untuk menilai kerapian pengemasan kolom tanpa bias ukuran partikel.</p>
<h4>Poin bahasan</h4>
<p>Tinggi pelat tereduksi ($h = H / d_p$) menormalisasi efisiensi terhadap ukuran partikel. Untuk kolom partikel berpori penuh terkemas sempurna, $h_{\min} \approx 2{,}0\text{–}2{,}2$; sedangkan untuk partikel <em>core-shell</em> (superficially porous), $h_{\min}$ dapat turun hingga $1{,}3\text{–}1{,}6$.</p>
<h4>Definisi &amp; notasi</h4>
<p>$h = \frac{H}{d_p} = \frac{L}{N \cdot d_p}$. Semakin kecil nilai $h$, semakin seragam kualitas pengemasan kolom.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan nilai $h$ untuk membandingkan performa kolom dari vendor berbeda dengan ukuran partikel sedikit berbeda (mis. $1{,}7$ vs $1{,}9\,\mu\mathrm{m}$).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kolom $100\,\mathrm{mm}$ berpartikel $1{,}7\,\mu\mathrm{m}$ yang menghasilkan $N = 28\,000$ memiliki $H = 100\,000/28\,000 = 3{,}57\,\mu\mathrm{m}$ dan $h = 3{,}57/1{,}7 = 2{,}10$ (pengemasan sangat baik). Latihan: hitung $h$ bagi kolom <em>core-shell</em> $100\,\mathrm{mm}$ berpartikel $2{,}6\,\mu\mathrm{m}$ dengan $N = 27\,000$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada evaluasi parameter tereduksi kualitas kolom UHPLC. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Memudahkan perbandingan objektif partikel berpori penuh vs core-shell di Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kolom $1{,}7\,\mu\mathrm{m}$ selalu lebih baik kemasannya dari kolom $2{,}6\,\mu\mathrm{m}$ hanya karena nilai $N$ mentahnya lebih besar.</p>
</details>

<details>
<summary><h3>D. Konsep plot kinetik (Poppe plot dan Desmet plot)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan grafik batas waktu analisis terhadap jumlah pelat teoretis maksimum pada tekanan batas instrumen.</p>
<h4>Poin bahasan</h4>
<p>Plot kinetik memetakan waktu kosong minimum ($t_0$) terhadap efisiensi maksimum ($N$) pada batas tekanan operasi tertentu (mis. $1200\,\mathrm{bar}$). Kurva ini langsung menunjukkan teknologi kolom mana yang tercepat untuk mencapai target $N$ tertentu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada plot waktu pelat (plate time, $t_0/N$), kolom di pojok kiri bawah memberikan waktu analisis terpendek untuk setiap target jumlah pelat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan plot kinetik untuk memilih antara partikel sub-$2\,\mu\mathrm{m}$ (unggul pada $N$ kecil-menengah berkecepatan tinggi) vs partikel lebih besar atau core-shell $2{,}6\text{–}2{,}7\,\mu\mathrm{m}$ (unggul pada $N$ sangat tinggi dan kolom panjang).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika target efisiensi $N = 10\,000$ dapat dicapai oleh kolom $1{,}7\,\mu\mathrm{m}$ pada $t_0 = 12\,\mathrm{s}$ (tekanan $950\,\mathrm{bar}$), sementara untuk $N = 80\,000$ kolom $2{,}6\,\mu\mathrm{m}$ core-shell jauh lebih cepat karena batas tekanan $1200\,\mathrm{bar}$ membatasi panjang kolom $1{,}7\,\mu\mathrm{m}$. Latihan: sebutkan batas fisik utama yang membatasi kurva plot kinetik di wilayah $N$ sangat tinggi.</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan konsep praktis plot kinetik Poppe/Desmet; penurunan kalkulus penuh tidak dirinci. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pedoman memilih kolom pada pemisahan metabolomik kompleks (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mencapai $N = 100\,000$ menggunakan kolom partikel $1{,}7\,\mu\mathrm{m}$ tanpa menyadari bahwa panjang kolom terbatasi oleh tekanan maksimum pompa.</p>
</details>

<details>
<summary><h3>E. Kapasitas puncak (peak capacity, n_c) pada elusi gradien ultra-cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jumlah puncak maksimum yang dapat ditampung dalam satu rentang waktu gradien UHPLC.</p>
<h4>Poin bahasan</h4>
<p>Pada pemisahan gradien kompleks (proteomik, metabolomik, produk alam), jumlah pelat isokratik ($N$) tidak memadai. Ukuran kinerja utama adalah kapasitas puncak ($n_c$): jumlah puncak bersebelahan dengan resolusi $R_s = 1$ yang dapat muat sepanjang waktu gradien $t_g$.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk puncak gradien yang relatif seragam lebarnya ($w_{4\sigma}$): $n_c = 1 + \frac{t_g}{w_{4\sigma}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkatkan kapasitas puncak dengan memperpanjang waktu gradien, menurunkan ukuran partikel, atau menaikkan suhu kolom untuk mempersempit lebar puncak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu gradien berlangsung selama $10\,\mathrm{min}$ ($600\,\mathrm{s}$) dengan lebar puncak rata-rata $w_{4\sigma} = 3{,}0\,\mathrm{s}$, kapasitas puncak mencapai $n_c = 1 + 600/3{,}0 = 201$. Latihan: hitung $n_c$ untuk gradien ultra-cepat $4\,\mathrm{min}$ bila lebar puncak UHPLC hanya $1{,}6\,\mathrm{s}$.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada metrik kapasitas puncak gradien UHPLC; optimasi multi-segmen LC×LC dibahas di Bab 17. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Merupakan tolok ukur utama keberhasilan metode proteomik (Bab 12) dan metabolomik (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai $N$ isokratik untuk menilai kinerja pemisahan gradien sampel biologis kompleks.</p>
</details>

</details>

<details>
<summary><h2>Bab 3: Teknologi Kolom Sub-2 Mikrometer, Core-Shell, dan Monolitik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan struktur fisik dan ketahanan kimia generasi fase diam UHPLC modern.</p>

<details>
<summary><h3>A. Partikel berpori penuh sub-2 mikrometer berbasis hibrida silika (BEH/CSH)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keunggulan stabilitas mekanik dan kimia partikel hibrida organik-anorganik dibandingkan silika murni.</p>
<h4>Poin bahasan</h4>
<p>Silika murni mulai larut pada $pH > 8$ dan mudah rusak secara mekanik bila ditekan di atas $1000\,\mathrm{bar}$. Partikel hibrida jembatan etilen (BEH) menyisipkan jembatan organik di dalam matriks silika sehingga tahan tekanan tinggi dan rentang $pH\,1\text{–}12$.</p>
<h4>Definisi &amp; notasi</h4>
<p>Permukaan bermuatan rendah (CSH) menambahkan muatan positif sangat kecil guna menekan interaksi silanol sekunder dan menghasilkan puncak simetris untuk senyawa basa pada fase gerak asam format.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih silika hibrida saat metode menuntut elusi basa ($pH\,9\text{–}11$) untuk meningkatkan retensi obat basa lemah atau memperpanjang umur kolom.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu kolom silika murni mengalami peluruhan efisiensi setelah $300$ injeksi pada $pH\,9{,}5$, kolom hibrida BEH sering mampu bertahan melampaui $1500\text{–}2000$ injeksi pada kondisi serupa. Latihan: sebutkan dua keunggulan praktis partikel hibrida bermuatan permukaan (CSH) pada pemisahan amina dengan fase gerak $0{,}1\%$ asam format.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kimia material sub-$2\,\mu\mathrm{m}$ UHPLC tanpa merinci resep sintesis sol-gel paten. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pemisahan basa pada industri farmasi (Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan kolom silika murni tak termodifikasi pada buffer amonium bikarbonat $pH\,10$ bersuhu $50\,^\circ\mathrm{C}$.</p>
</details>

<details>
<summary><h3>B. Partikel berpori permukaan (core-shell / SPP) dibandingkan partikel berpori penuh</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme peningkatan efisiensi dan penurunan tekanan pada partikel berinti padat (core-shell).</p>
<h4>Poin bahasan</h4>
<p>Partikel <em>core-shell</em> (SPP, <em>superficially porous particles</em>) terdiri atas inti silika padat tak berpori yang dilapisi cangkang tipis berpori ($0{,}25\text{–}0{,}5\,\mu\mathrm{m}$). Lintasan difusi intraparticle yang pendek menurunkan suku $C$, sementara distribusi ukuran partikel yang sangat sempit menurunkan suku $A$.</p>
<h4>Definisi &amp; notasi</h4>
<p>Partikel core-shell $2{,}6\text{–}2{,}7\,\mu\mathrm{m}$ sering menghasilkan efisiensi setara partikel berpori penuh $1{,}7\text{–}1{,}8\,\mu\mathrm{m}$ namun dengan tekanan balik hanya $40\text{–}50\%$-nya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kolom core-shell $2{,}6\text{–}2{,}7\,\mu\mathrm{m}$ ketika ingin efisiensi mendekati UHPLC pada sistem bertekanan terbatas ($400\text{–}600\,\mathrm{bar}$) atau saat merangkai kolom panjang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Berdasarkan hukum $\Delta P \propto 1/d_p^2$, partikel core-shell $2{,}6\,\mu\mathrm{m}$ memberi tekanan balik $(1{,}7/2{,}6)^2 = 0{,}427$ ($42{,}7\%$) dari partikel $1{,}7\,\mu\mathrm{m}$ pada panjang dan laju alir sama. Latihan: hitung rasio tekanan balik partikel $2{,}7\,\mu\mathrm{m}$ core-shell dibandingkan $1{,}8\,\mu\mathrm{m}$ berpori penuh.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup perbandingan fisis core-shell vs fully porous pada UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menawarkan solusi ekonomis bagi analisis cepat di laboratorium QC (Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Mengira seluruh kolom core-shell memiliki kapasitas muat sampel sebesar kolom berpori penuh; luas permukaan core-shell umumnya sedikit lebih rendah sehingga rentan kelebihan muat (overload).</p>
</details>

<details>
<summary><h3>C. Kolom monolitik silika dan polimer untuk laju alir sangat tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai keunggulan permeabilitas tinggi struktur berpori kontinu monolitik terhadap kolom partikel.</p>
<h4>Poin bahasan</h4>
<p>Kolom monolitik berupa satu batang silika berpori kontinu dengan makropori (aliran cepat, $\sim 1\text{–}2\,\mu\mathrm{m}$) dan mesopori (luas permukaan pemisahan, $\sim 10\text{–}15\,\mathrm{nm}$). Porositas total tinggi ($\sim 80\%$) memungkinkan laju alir sangat cepat pada tekanan balik sangat rendah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dibandingkan kolom partikel berpori penuh (porositas $\sim 65\%$), penurunan tekanan pada kolom monolitik bisa $3\text{–}5\times$ lebih rendah pada laju alir sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertimbangkan kolom monolitik untuk sampel biologis kotor yang rentan menyumbat frit kolom sub-$2\,\mu\mathrm{m}$ atau analisis super-cepat di atas $2\,\mathrm{mL/min}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika kolom partikel $50\,\mathrm{mm}$ menghasilkan tekanan $400\,\mathrm{bar}$ pada $1{,}0\,\mathrm{mL/min}$, kolom monolitik serupa mungkin hanya menghasilkan $80\text{–}120\,\mathrm{bar}$, memungkinkan kenaikan laju alir hingga $3\,\mathrm{mL/min}$. Latihan: sebutkan satu keterbatasan utama kolom monolitik komersial dibanding pilihan kolom partikel sub-$2\,\mu\mathrm{m}$.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada peran alternatif monolitik dalam kromatografi cepat. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pilihan teknologi kolom pada pemisahan proteomik dan klinik (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan bahwa laju alir tinggi pada kolom monolitik $4{,}6\,\mathrm{mm}$ ID dapat melebihi kapasitas penguapan antarmuka ESI tanpa pemisah aliran.</p>
</details>

<details>
<summary><h3>D. Ukuran pori (90–130 Å vs 300 Å) untuk molekul kecil vs biomolekul</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih diameter pori fase diam sesuai jari-jari hidrodinamik analit guna menghindari eksklusi parsial.</p>
<h4>Poin bahasan</h4>
<p>Untuk molekul kecil ($<1000\,\mathrm{Da}$), pori sempit $80\text{–}130\,\mathrm{\AA}$ memaksimalkan luas permukaan dan kapasitas retensi. Untuk peptida besar dan protein utuh ($>10\,\mathrm{kDa}$), pori lebar $300\text{–}1000\,\mathrm{\AA}$ wajib digunakan agar makromolekul dapat berdifusi masuk ke dalam pori tanpa terhambat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aturan praktis: ukuran pori ideal minimal $5\text{–}10\times$ lebih besar daripada diameter molekul analit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih kolom C4 atau C18 berpori $300\,\mathrm{\AA}$ untuk analisis antibodi monoklonal (mAb) dan protein utuh pada UHPLC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Antibodi IgG ($150\,\mathrm{kDa}$) berdiameter sekitar $10\text{–}15\,\mathrm{nm}$ ($100\text{–}150\,\mathrm{\AA}$); bila diinjeksikan ke kolom berpori $100\,\mathrm{\AA}$, molekul mengalami eksklusi ruang sehingga tidak tertahan dengan baik dan memuncak lebar di dekat $t_0$. Latihan: tentukan pilihan ukuran pori ($100\,\mathrm{\AA}$ vs $300\,\mathrm{\AA}$) untuk (a) aspirin dan (b) albumin serum manusia ($66\,\mathrm{kDa}$).</p>
<h4>Batas Cakupan</h4>
<p>Difokuskan pada pemilihan ukuran pori kolom UHPLC untuk biomolekul dan molekul kecil. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Penting untuk aplikasi biofarmasi dan proteomik (Bab 12 dan Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kolom C18 berpori $100\,\mathrm{\AA}$ untuk menganalisis protein utuh lalu menyimpulkan sampel menempel permanen di injektor.</p>
</details>

<details>
<summary><h3>E. Perlindungan kolom: frit sub-mikron, filter in-line, dan guard column</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah penyumbatan mekanik frit berpori sangat halus pada kolom sub-2 mikrometer.</p>
<h4>Poin bahasan</h4>
<p>Kolom partikel $1{,}7\,\mu\mathrm{m}$ menggunakan frit berpori $0{,}2\text{–}0{,}5\,\mu\mathrm{m}$ yang jauh lebih mudah tersumbat oleh partikel matriks atau keausan seal pompa dibanding frit $2\,\mu\mathrm{m}$ pada HPLC lama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan filter in-line $0{,}2\,\mu\mathrm{m}$ rendah volume mati tepat sebelum guard column dan saring seluruh sampel serta fase gerak melalui membran $0{,}22\,\mu\mathrm{m}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan volume mati guard column sangat kecil ($<1\text{–}2\,\mu\mathrm{L}$) agar tidak mengurangi keunggulan ketajaman puncak kolom UHPLC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu sampel mengandung partikel koloid $0{,}5\,\mu\mathrm{m}$, penyaringan memakai filter syringe $0{,}45\,\mu\mathrm{m}$ masih berisiko menyumbat frit UHPLC $0{,}2\,\mu\mathrm{m}$; beralih ke filter $0{,}22\,\mu\mathrm{m}$ menghilangkan risiko tersebut. Latihan: sebutkan gejala pertama pada grafik tekanan pompa ketika frit kepala kolom mulai tersumbat.</p>
<h4>Batas Cakupan</h4>
<p>Membahas perlindungan fisik kolom UHPLC; detail pemecahan masalah tersumbat ada di Bab 18. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Memperpanjang umur ekonomis kolom mahal pada operasional tinggi (Bab 14–15).</p>
<h4>Kesalahan umum</h4>
<p>Menyaring sampel UHPLC dengan filter $0{,}45\,\mu\mathrm{m}$ bekas stok lama yang tidak menahan partikel sub-mikron.</p>
</details>

</details>

<details>
<summary><h2>Bab 4: Instrumentasi Pompa, Injektor, dan Penanganan Tekanan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas rekayasa perangkat keras pompa 1000–1500 bar, efek kompresibilitas pelarut, dan injektor rendah dispersi.</p>

<details>
<summary><h3>A. Arsitektur pompa biner tekanan tinggi vs pompa kuaterner tekanan tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan volume tunda gradien (dwell volume) dan presisi pencampuran antara pompa biner dan kuaterner.</p>
<h4>Poin bahasan</h4>
<p>Pompa biner mencampur pelarut A dan B di sisi tekanan tinggi tepat di belakang dua kepala pompa independen sehingga menghasilkan dwell volume sangat kecil ($50\text{–}150\,\mu\mathrm{L}$). Pompa kuaterner mencampur hingga 4 pelarut di sisi tekanan rendah lewat katup proporsional sebelum masuk pompa, sehingga fleksibel namun dwell volume umumnya lebih besar ($250\text{–}500\,\mu\mathrm{L}$).</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu tunda gradien: $t_D = \frac{V_D}{F}$. Pada laju alir $0{,}4\,\mathrm{mL/min}$, $V_D = 100\,\mu\mathrm{L}$ memberi $t_D = 0{,}25\,\mathrm{min}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan pompa biner untuk gradien ultra-cepat ($<3\,\mathrm{min}$) dan transfer metode kritis; gunakan pompa kuaterner saat memerlukan fleksibilitas pencampuran 4 pelarut untuk skrining pH/organik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada laju alir $0{,}30\,\mathrm{mL/min}$, pompa biner ($V_D = 120\,\mu\mathrm{L}$) memberi $t_D = 0{,}40\,\mathrm{min}$, sedangkan pompa kuaterner ($V_D = 450\,\mu\mathrm{L}$) memberi $t_D = 1{,}50\,\mathrm{min}$ (terlambat $1{,}10\,\mathrm{min}$ setiap siklus!). Latihan: hitung $t_D$ bila $V_D = 300\,\mu\mathrm{L}$ dan laju alir $0{,}50\,\mathrm{mL/min}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada desain pompa UHPLC bertekanan ultra-tinggi. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kunci penting saat melakukan transfer metode HPLC ke UHPLC (Bab 8).</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan metode gradien cepat $2\,\mathrm{min}$ pada pompa ber-$t_D = 1{,}5\,\mathrm{min}$ sehingga hampir seluruh kromatogram hanya terelusi secara isokratik di pelarut awal.</p>
</details>

<details>
<summary><h3>B. Efek kompresibilitas pelarut pada tekanan di atas 1000 bar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa pemampatan cairan pada tekanan ultra-tinggi menuntut kompensasi elektronik dinamis di pompa.</p>
<h4>Poin bahasan</h4>
<p>Cairan tidak sepenuhnya tak termampatkan pada $1000\text{–}1500\,\mathrm{bar}$. Air memampat sekitar $4\%$ pada $1000\,\mathrm{bar}$, sementara metanol dan asetonitril memampat hingga $8\text{–}10\%$. Tanpa kompensasi kompresibilitas otomatis, laju alir dan komposisi gradien akan berosilasi hebat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kompresibilitas isotermal $\kappa = -\frac{1}{V}\frac{\partial V}{\partial P}$: air $\approx 4{,}5\times 10^{-5}\,\mathrm{bar}^{-1}$, asetonitril $\approx 1{,}1\times 10^{-4}\,\mathrm{bar}^{-1}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan pengaturan jenis pelarut di perangkat lunak pompa selalu sesuai pelarut aktual di botol (mis. jangan memilih opsi <em>Air</em> untuk saluran <em>Asetonitril</em>) agar algoritma kompensasi bekerja presisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada perubahan tekanan $1000\,\mathrm{bar}$, volume asetonitril menyusut kira-kira $1{,}1\times 10^{-4} \times 1000 = 11\%$, lebih dari dua kali lipat penyusutan air ($4{,}5\%$). Latihan: hitung perkiraan persen penyusutan volume air pada tekanan $1200\,\mathrm{bar}$.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup fisika kompresibilitas pelarut dalam sistem UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Mencegah fluktuasi garis dasar dan pergeseran waktu retensi (Bab 18).</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan algoritma kompresibilitas di setelan pompa pada mode bawaan <em>Air</em> untuk kedua saluran organik dan akua.</p>
</details>

<details>
<summary><h3>C. Pemanasan friksional (viscous heating) pada tekanan ultra-tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kenaikan suhu adiabatik fase gerak di dalam kolom sub-2 mikrometer akibat gesekan viskos.</p>
<h4>Poin bahasan</h4>
<p>Energi mekanis yang dipompakan untuk mendorong cairan melewati partikel rapat berubah menjadi panas gesekan (viscous heating). Pada laju alir tinggi dan $1000\,\mathrm{bar}$, suhu cairan dapat naik $10\text{–}25\,^\circ\mathrm{C}$ di sepanjang kolom, membentuk gradien suhu radial dan aksial yang mendistorsi puncak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kenaikan suhu adiabatik maksimum (tanpa pelepasan panas ke dinding): $\Delta T_{\max} \approx \frac{\Delta P}{\rho C_p}$, dengan $\rho$ densitas dan $C_p$ kalor jenis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan oven kolom dengan perpindahan panas efektif (still-air vs forced-air) serta pilih diameter kolom sempit ($2{,}1\,\mathrm{mm}$ dibanding $4{,}6\,\mathrm{mm}$) agar panas cepat terbuang ke dinding kolom.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk air ($\rho C_p \approx 4{,}18\,\mathrm{J/(cm^3\cdot K)}$) pada $\Delta P = 1000\,\mathrm{bar}$ ($100\,\mathrm{J/cm^3}$), kenaikan suhu adiabatik teoritis mencapai $\Delta T_{\max} \approx 100 / 4{,}18 \approx 24\,^\circ\mathrm{C}$. Latihan: hitung $\Delta T_{\max}$ bila tekanan operasi turun menjadi $500\,\mathrm{bar}$ untuk eluen ber-$\rho C_p \approx 3{,}0\,\mathrm{J/(cm^3\cdot K)}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada termodinamika gesekan viskos kolom UHPLC; rincian aplikasi suhu tinggi disengaja dibahas di Bab 7. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan pergeseran waktu retensi dan perubahan selektivitas saat menaikkan tekanan dari HPLC ke UHPLC (Bab 8).</p>
<h4>Kesalahan umum</h4>
<p>Mengoperasikan kolom $4{,}6\,\mathrm{mm}$ ID pada $1000\,\mathrm{bar}$ dengan oven kipas kencang lalu heran mengapa terjadi perbedaan suhu radial yang melebarkan puncak.</p>
</details>

<details>
<summary><h3>D. Desain autosampler tekanan tinggi: fixed-loop vs flow-through-needle (FTN)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan efisiensi volume dispersi, carryover, dan akurasi volume injeksi antara desain FL dan FTN.</p>
<h4>Poin bahasan</h4>
<p>Pada desain <em>fixed-loop</em> (FL), sampel ditarik ke dalam loop terukur dengan pengisian berlebih atau parsial; volume mati sangat rendah dan cepat namun berisiko sedikit pemborosan sampel. Pada desain <em>flow-through-needle</em> (FTN), seluruh aliran fase gerak membilas jarum injektor secara terus-menerus sehingga hampir tidak ada pemborosan sampel dan sangat mudah mengendalikan volume variabel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Desain FTN ideal untuk sampel biologis terbatas ($1\text{–}20\,\mu\mathrm{L}$) tanpa membutuhkan sampel berlebih untuk mengisi loop.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih katup rotor tahan tekanan tinggi ($1500\,\mathrm{bar}$) dan jadwalkan penggantian rotor seal sesuai jumlah injeksi agar tidak terjadi kebocoran mikro.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah studi hanya memiliki $10\,\mu\mathrm{L}$ ekstrak plasma, injektor FTN dapat menyuntikkan tepat $5\,\mu\mathrm{L}$ dengan kehilangan $0\,\mu\mathrm{L}$, sedangkan mode <em>full-loop</em> $5\,\mu\mathrm{L}$ sering membutuhkan $15\text{–}20\,\mu\mathrm{L}$ untuk pengisian berlebih $3\times$. Latihan: sebutkan satu keunggulan desain <em>fixed-loop</em> pada kecepatan siklus injeksi ultra-singkat.</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur injektor UHPLC. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Menjaga presisi volume injeksi dan batas carryover pada Bab 15 dan Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan jarum atau rotor seal standar HPLC $400\,\mathrm{bar}$ sebagai suku cadang pengganti pada autosampler UHPLC.</p>
</details>

<details>
<summary><h3>E. Degasser vakum, volume pencampuran (mixer), dan riak pompa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyeimbangkan volume mixer agar derau garis dasar rendah tanpa membengkakkan dwell volume.</p>
<h4>Poin bahasan</h4>
<p>Detektor UV atau MS sensitif menangkap riak fluktuasi komposisi eluen bila volume mixer terlalu kecil (terutama pada $5\text{–}10\%$ organik). Namun, mixer terlalu besar meningkatkan $V_D$ dan memperlambat respons gradien cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Volume mixer UHPLC tipikal berkisar $50\text{–}200\,\mu\mathrm{L}$ (jauh lebih kecil dari mixer HPLC $500\text{–}1500\,\mu\mathrm{L}$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan mixer terkecil yang tetap menghasilkan riak komposisi di bawah ambang detektor UV pada panjang gelombang rendah ($210\text{–}220\,\mathrm{nm}$).</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengganti mixer $50\,\mu\mathrm{L}$ dengan mixer $350\,\mu\mathrm{L}$ menambah dwell volume sebesar $300\,\mu\mathrm{L}$, yang pada $0{,}3\,\mathrm{mL/min}$ menunda gradien sebesar $1{,}0\,\mathrm{min}$. Latihan: hitung tambahan waktu tunda gradien bila volume mixer dinaikkan dari $100\,\mu\mathrm{L}$ ke $250\,\mu\mathrm{L}$ pada laju alir $0{,}50\,\mathrm{mL/min}$.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada penyetelan volume mixer dan degassing UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan kualitas garis dasar UV berkecepatan tinggi (Bab 6).</p>
<h4>Kesalahan umum</h4>
<p>Mencabut mixer dari pompa biner untuk meminimalkan $V_D$ pada metode gradien $210\,\mathrm{nm}$ sehingga garis dasar bergelombang hebat.</p>
</details>

</details>

<details>
<summary><h2>Bab 5: Pengendalian Dispersi Ekstra-Kolom dan Geometri Sambungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan bab utama ber-6 subbab mengenai perhitungan anggaran varians puncak agar ketajaman kolom UHPLC tidak hilang oleh sistem.</p>

<details>
<summary><h3>A. Hukum penjumlahan varians dan dampak dispersi ekstra-kolom</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung fraksi kehilangan pelat teoretis akibat sumbangan volume injektor, tubing, dan sel detektor.</p>
<h4>Poin bahasan</h4>
<p>Total varians volume puncak yang terukur adalah jumlah varians kolom ditambah seluruh varians ekstra-kolom: $\sigma_{v,\mathrm{tot}}^2 = \sigma_{v,\mathrm{kolom}}^2 + \sigma_{v,\mathrm{inj}}^2 + \sigma_{v,\mathrm{tub}}^2 + \sigma_{v,\mathrm{det}}^2$. Karena kolom UHPLC $2{,}1 \times 50\,\mathrm{mm}$ menghasilkan puncak bervolume sangat kecil, pengaruh ekstra-kolom meningkat drastis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aturan praktis: jaga $\sigma_{v,\mathrm{ec}}^2$ tidak lebih dari $10\text{–}15\%$ dari $\sigma_{v,\mathrm{kolom}}^2$ agar kehilangan efisiensi tetap di bawah $15\%$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur varians sistem total dengan melepas kolom dan menggantinya dengan konektor zero-dead-volume (ZDV) sambil menyuntikkan zat penanda tak tertahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah kolom menghasilkan puncak bervolume $4\sigma_v = 20\,\mu\mathrm{L}$ ($\sigma_{v,\mathrm{kolom}} = 5\,\mu\mathrm{L}$, varians $25\,\mu\mathrm{L}^2$), batas maksimum $\sigma_{v,\mathrm{ec}}^2$ untuk menjaga efisiensi $\ge 90\%$ adalah $25 \times (1/0{,}9 - 1) = 2{,}78\,\mu\mathrm{L}^2$. Latihan: hitung persen kehilangan efisiensi bila $\sigma_{v,\mathrm{kolom}}^2 = 16\,\mu\mathrm{L}^2$ dan $\sigma_{v,\mathrm{ec}}^2 = 4\,\mu\mathrm{L}^2$.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada anggaran varians sistem UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat penguasaan pemilihan tubing (subbab B) dan sel detektor (Bab 6).</p>
<h4>Kesalahan umum</h4>
<p>Menilai kinerja kolom UHPLC hanya dari spesifikasi brosur vendor tanpa memperhitungkan dispersi aktual instrumen sendiri.</p>
</details>

<details>
<summary><h3>B. Perhitungan dispersi tubing menggunakan persamaan Taylor-Aris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kontribusi pelebaran pita dari diameter dalam dan panjang kapiler penghubung.</p>
<h4>Poin bahasan</h4>
<p>Dalam aliran laminar di dalam kapiler panjang lurus, pelebaran pita dikendalikan oleh difusi radial dan profil kecepatan parabola (dispersi Taylor-Aris). Diameter dalam ($d$) berperan sangat besar karena variansnya berbanding lurus dengan pangkat empat diameter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan Taylor-Aris: $\sigma_{v,\mathrm{tub}}^2 = \frac{\pi d^4 L F}{384 D_m}$. Menggandakan diameter tubing memperburuk varians hingga $16\times$!</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti seluruh tubing pasca-injektor hingga detektor menggunakan kapiler $0{,}075\text{–}0{,}10\,\mathrm{mm}$ ID ($0{,}003\text{–}0{,}004\,\mathrm{inci}$) yang sependek mungkin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengganti tubing $0{,}17\,\mathrm{mm}$ ID menjadi $0{,}10\,\mathrm{mm}$ ID pada panjang dan laju alir sama menurunkan varians dispersi sebesar $(0{,}17/0{,}10)^4 = 8{,}35\times$. Latihan: hitung faktor penurunan varians bila diameter tubing diperkecil dari $0{,}25\,\mathrm{mm}$ ke $0{,}125\,\mathrm{mm}$.</p>
<h4>Batas Cakupan</h4>
<p>Difokuskan pada kapiler lurus penghubung instrumen UHPLC. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Sangat berpengaruh pada ketajaman puncak isokratik awal dan analisis ultra-cepat.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tubing panjang $0{,}18\text{–}0{,}25\,\mathrm{mm}$ ID agar mudah dibengkokkan, padahal menghancurkan efisiensi kolom $2{,}1\,\mathrm{mm}$.</p>
</details>

<details>
<summary><h3>C. Optimasi volume injeksi maksimum untuk mencegah pelebaran pita</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung batas volume injeksi agar kontribusi $\sigma_{v,\mathrm{inj}}^2$ tidak merusak puncak awal.</p>
<h4>Poin bahasan</h4>
<p>Jika volume injeksi terlalu besar, pita sampel sudah melebar sebelum memasuki kepala kolom. Pada kondisi isokratik (atau eluen sampel lebih kuat dari fase gerak awal), volume injeksi maksimum harus dikurangi secara proporsional terhadap volume puncak kolom.</p>
<h4>Definisi &amp; notasi</h4>
<p>Varians injeksi ideal: $\sigma_{v,\mathrm{inj}}^2 = \frac{V_{\mathrm{inj}}^2}{K}$ (dengan $K = 12$ untuk plug persegi ideal, atau $K = 4$ pada injeksi terdispersi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan volume injeksi $0{,}5\text{–}2{,}0\,\mu\mathrm{L}$ untuk kolom $2{,}1 \times 50\,\mathrm{mm}$ kecuali bila sampel dilarutkan dalam pelarut sangat lemah sehingga terjadi <em>on-column focusing</em>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk plug ideal ($K=12$), volume injeksi $2\,\mu\mathrm{L}$ hanya menyumbang $\sigma_{v,\mathrm{inj}}^2 = 4/12 = 0{,}33\,\mu\mathrm{L}^2$, sedangkan injeksi $10\,\mu\mathrm{L}$ menyumbang $100/12 = 8{,}33\,\mu\mathrm{L}^2$ ($25\times$ lebih besar!). Latihan: hitung $\sigma_{v,\mathrm{inj}}^2$ untuk injeksi $4\,\mu\mathrm{L}$ dengan asumsi $K=12$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas volume injeksi sistem UHPLC; strategi pemfokusan pelarut lemah dibahas di subbab D. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Mencegah <em>peak splitting</em> dan pelebaran pita pada analisis farmasi (Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Menyalin volume injeksi $20\,\mu\mathrm{L}$ dari metode HPLC $4{,}6\,\mathrm{mm}$ langsung ke kolom UHPLC $2{,}1\,\mathrm{mm}$ tanpa penskalaan.</p>
</details>

<details>
<summary><h3>D. Efek kekuatan pelarut sampel dan teknik *on-column focusing*</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan perbedaan kekuatan pelarut untuk menyuntikkan volume sampel lebih besar tanpa pelebaran pita.</p>
<h4>Poin bahasan</h4>
<p>Ketika pelarut sampel jauh lebih lemah (mis. air $100\%$ pada fase terbalik) daripada fase gerak awal, analit langsung terakumulasi rapat di ujung kepala kolom (<em>on-column focusing</em>). Sebaliknya, menyuntikkan sampel dalam organik murni ($100\%$ asetonitril) menyebabkan analit terelusi terlalu cepat dan puncak terbelah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aturan praktis: jaga kekuatan eluen pelarut sampel sama atau lebih lemah dibandingkan komposisi fase gerak awal gradien.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika ekstrak sampel kaya pelarut organik (hasil PPT/SPE), encerkan dengan air atau buffer awal sebelum disuntikkan ke kolom UHPLC fase terbalik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kolom $2{,}1 \times 50\,\mathrm{mm}$, injeksi $5\,\mu\mathrm{L}$ analit dalam $10\%$ organik pada gradien awal $10\%$ organik menghasilkan puncak tajam; namun $5\,\mu\mathrm{L}$ dalam $80\%$ asetonitril memicu pelebaran asimetris berat terutama bagi puncak awal ($k < 2$). Latihan: tentukan pelarut pengencer sampel yang tepat bila metode HILIC dimulai pada $90\%$ asetonitril / $10\%$ air.</p>
<h4>Batas Cakupan</h4>
<p>Membahas interaksi pelarut sampel terhadap puncak awal UHPLC. Sumber: Snyder, Kirkland, & Glajch (1997), Practical HPLC Method Development, Ed. 2.</p>
<h4>Keterkaitan</h4>
<p>Krusial pada injeksi ekstrak plasma (Bab 13) dan metode QC obat (Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Melarutkan standar kalibrasi dalam $100\%$ metanol untuk analisis gradien cepat yang dimulai pada $5\%$ metanol.</p>
</details>

<details>
<summary><h3>E. Konektor zero-dead-volume (ZDV) dan fitting tekan-tangan bertekanan tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah terbentuknya rongga mikro di sambungan kapiler yang memicu ekor puncak (tailing) parah.</p>
<h4>Poin bahasan</h4>
<p>Konektor UHPLC harus menyatukan ujung kapiler rata rapat ke dasar port tanpa menyisakan ruang kosong sekecil apa pun. Ujung ferrule yang aus atau salah pasang menciptakan rongga pencampuran mikro (dead volume) yang menjebak analit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fitting tekan-tangan modern (finger-tight) berbasis PEEK diperkuat serat atau baja tahan karat berpegas mampu menahan tekanan hingga $1200\text{–}1500\,\mathrm{bar}$ sekaligus memastikan kedudukan <em>self-adjusting</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hindari memakai ulang ferrule logam swaging antar kolom dengan kedalaman port berbeda (mis. Waters vs Agilent/Thermo) tanpa menyesuaikan jarak ujung kapiler.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah rongga mati tersembunyi berdiameter $1{,}0\,\mathrm{mm}$ dan celah $1{,}0\,\mathrm{mm}$ memiliki volume $\approx 0{,}79\,\mu\mathrm{L}$ yang berfungsi sebagai ruang pencampuran tak terkendali dan memicu tailing berat pada puncak bervolume $15\,\mu\mathrm{L}$. Latihan: sebutkan dampak memasang ferrule stainless steel dari kolom berport dalam ke kolom berport dangkal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada integritas mekanis sambungan UHPLC tekanan tinggi. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pemeriksaan wajib saat muncul tailing mendadak (Bab 18).</p>
<h4>Kesalahan umum</h4>
<p>Memutar fitting logam sekuat tenaga menggunakan kunci pas hingga merusak ulir port kolom.</p>
</details>

<details>
<summary><h3>F. Pengaruh diameter dalam kolom (2,1 mm vs 1,0 mm vs 3,0 mm) terhadap kehilangan efisiensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyeimbangkan sensitivitas massa, beban dispersi ekstra-kolom, dan kompatibilitas instrumen berdasarkan ID kolom.</p>
<h4>Poin bahasan</h4>
<p>Volume puncak kolom berbanding lurus dengan kuadrat diameter dalam ($\sigma_{v,\mathrm{kolom}} \propto d_c^2$). Oleh karena itu, kolom $1{,}0\,\mathrm{mm}$ ID jauh lebih rentan terhadap dispersi ekstra-kolom instrumen dibanding $2{,}1\,\mathrm{mm}$ atau $3{,}0\,\mathrm{mm}$ ID.</p>
<h4>Definisi &amp; notasi</h4>
<p>Beralih dari $2{,}1\,\mathrm{mm}$ ke $3{,}0\,\mathrm{mm}$ ID menggandakan $\sigma_{v,\mathrm{kolom}}$ ($(3{,}0/2{,}1)^2 \approx 2{,}04\times$) sehingga varians kolom meningkat $4{,}17\times$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih kolom $2{,}1\,\mathrm{mm}$ ID untuk UHPLC-MS/MS standar; pilih $3{,}0\,\mathrm{mm}$ ID untuk sistem HPLC-UV bertekanan menengah yang ingin meminimalkan pengaruh ekstra-kolom.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah sistem memiliki $\sigma_{v,\mathrm{ec}}^2 = 15\,\mu\mathrm{L}^2$, kolom $1{,}0\,\mathrm{mm}$ ($\sigma_{v,\mathrm{kolom}}^2 \approx 1\,\mu\mathrm{L}^2$) akan kehilangan $94\%$ efisiensinya, sedangkan kolom $3{,}0\,\mathrm{mm}$ ($\sigma_{v,\mathrm{kolom}}^2 \approx 100\,\mu\mathrm{L}^2$) masih mempertahankan $87\%$ efisiensi. Latihan: hitung rasio luas penampang kolom $2{,}1\,\mathrm{mm}$ terhadap $1{,}0\,\mathrm{mm}$ ID.</p>
<h4>Batas Cakupan</h4>
<p>Menutup bahasan ekstra-kolom sebelum melangkah ke deteksi cepat (Bab 6). Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan pilihan format kolom pada metode transfer (Bab 8).</p>
<h4>Kesalahan umum</h4>
<p>Memasang kolom mikro-bore $1{,}0\,\mathrm{mm}$ ID pada instrumen standar tanpa memodifikasi kapiler dan sel detektor.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Deteksi Cepat pada UHPLC: UV/PDA, MS, dan Detektor Aerosol</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas syarat laju akuisisi data, konstanta waktu filter, dan volume sel alir untuk merekam puncak berlebar 1–2 detik.</p>

<details>
<summary><h3>A. Laju akuisisi data (sampling rate) dan konstanta waktu filter elektronik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi akuisisi minimum (Hz) yang diperlukan untuk merekam puncak UHPLC secara akurat.</p>
<h4>Poin bahasan</h4>
<p>Puncak ultra-cepat UHPLC sering memiliki lebar dasar hanya $1\text{–}3\,\mathrm{detik}$. Agar luas dan tinggi puncak terekam presisi ($<1\%$ galat), diperlukan minimal $15\text{–}20$ titik data per puncak beserta konstanta waktu filter (time constant) yang sangat kecil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Target frekuensi akuisisi: $f_{\mathrm{acq}} \ge \frac{20}{W_{\mathrm{dasar}}}$, dan konstanta waktu filter $\tau \le \frac{W_{\mathrm{dasar}}}{20}$ (atau $\tau \le 0{,}05\,\mathrm{s}$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ubah setelan bawaan detektor UV dari $2\text{–}5\,\mathrm{Hz}$ menjadi $40\text{–}80\,\mathrm{Hz}$ saat beralih ke pemisahan ultra-cepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk puncak tajam berlebar dasar $1{,}0\,\mathrm{s}$, frekuensi akuisisi minimal adalah $20 / 1{,}0 = 20\,\mathrm{Hz}$ (ideal $40\,\mathrm{Hz}$), dengan konstanta waktu $\tau \le 0{,}05\,\mathrm{s}$. Jika tetap memakai $2\,\mathrm{Hz}$, puncak hanya memiliki $2$ titik data dan kehilangan $>30\%$ tingginya. Latihan: hitung frekuensi akuisisi minimum dan $\tau$ maksimum untuk puncak selebar $0{,}8\,\mathrm{s}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada akuisisi sinyal puncak ultra-cepat UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Sangat selaras dengan penentuan dwell time MRM MS/MS di Buku 04.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan konstanta waktu detektor UV di setelan default $1{,}0\,\mathrm{s}$ sehingga puncak UHPLC melandai dan kehilangan resolusi.</p>
</details>

<details>
<summary><h3>B. Desain sel alir UV bervolume mikro dan panjang lintasan optik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara menjaga sensitivitas Hukum Beer-Lambert sambil mengecilkan volume sel alir UV.</p>
<h4>Poin bahasan</h4>
<p>Sel alir UV tradisional bervolume $10\text{–}15\,\mu\mathrm{L}$ dapat menghancurkan efisiensi kolom $2{,}1\,\mathrm{mm}$. Sel UHPLC menggunakan pipa pandu gelombang total internal (total internal reflection light-pipe) bervolume sangat kecil ($0{,}5\text{–}2{,}0\,\mu\mathrm{L}$) namun tetap memiliki panjang lintasan optik $10\,\mathrm{mm}$.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menurut hukum Beer-Lambert $A = \varepsilon b c$, mempertahankan $b = 10\,\mathrm{mm}$ pada volume $1\,\mu\mathrm{L}$ menjaga sensitivitas tinggi tanpa dispersi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan sel mikro bervolume $\le 1\text{–}2\,\mu\mathrm{L}$ untuk kolom $2{,}1\,\mathrm{mm}$ ID dan hindari tekanan balik tinggi di keluaran sel UV jika memakai jendela kuarsa rapuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sel $10\,\mu\mathrm{L}$ menyumbang varians $\sigma_{v,\mathrm{det}}^2 \approx 10^2/12 = 8{,}33\,\mu\mathrm{L}^2$, sedangkan sel mikro $1{,}0\,\mu\mathrm{L}$ hanya $0{,}08\,\mu\mathrm{L}^2$ ($100\times$ lebih kecil). Latihan: hitung rasio pengurangan varians sel bila beralih dari volume $8\,\mu\mathrm{L}$ ke $0{,}5\,\mu\mathrm{L}$.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada teknologi sel alir UV/PDA khusus UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pengendalian dispersi ekstra-kolom pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menghubungkan keluaran sel UV berbatas tekanan rendah ($<50\,\mathrm{bar}$) langsung ke hulu detektor lain yang menghasilkan tekanan balik tinggi.</p>
</details>

<details>
<summary><h3>C. Antarmuka UHPLC dengan spektrometri massa (UHPLC-MS/MS dan HRMS)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelaraskan lebar puncak UHPLC dengan kecepatan siklus QqQ, Q-TOF, dan Orbitrap.</p>
<h4>Poin bahasan</h4>
<p>Puncak UHPLC berlebar $2\text{–}4\,\mathrm{s}$ menuntut detektor MS berkecepatan tinggi. QqQ modern mendukung dwell time $1\text{–}5\,\mathrm{ms}$, sedangkan Q-TOF dapat memperoleh $20\text{–}100\,\mathrm{Hz}$ tanpa kehilangan resolusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selain lebih cepat, pemampatan puncak UHPLC menaikkan konsentrasi puncak sesaat sehingga rasio $S/N$ pada detektor sensitif konsentrasi (ESI) meningkat $2\text{–}5\times$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan penjadwalan MRM (Scheduled MRM) saat menggabungkan UHPLC dengan panel multi-analit agar jumlah titik per puncak tetap terjaga di atas 12 titik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu puncak analit menyempit dari $12\,\mathrm{s}$ (HPLC) menjadi $3\,\mathrm{s}$ (UHPLC) dengan massa analit total tetap, tinggi puncak sesaat meningkat sekitar $4\times$. Latihan: hitung waktu siklus maksimum yang diizinkan bagi MS jika puncak UHPLC selebar $2{,}4\,\mathrm{s}$ dan targetnya $12$ titik per puncak.</p>
<h4>Batas Cakupan</h4>
<p>Difokuskan pada aspek antarmuka cepat UHPLC-MS; rincian optimasi MRM dibahas di Buku 04. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung pada proteomik (Bab 12) dan metabolomik (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Mengatur resolusi Orbitrap terlalu tinggi (transien $1\,\mathrm{s}$) untuk puncak UHPLC selebar $3\,\mathrm{s}$ sehingga hanya merekam 3 titik per puncak.</p>
</details>

<details>
<summary><h3>D. Detektor universal non-UV: ELSD dan Charged Aerosol Detector (CAD)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan deteksi berbasis aerosol untuk analit tanpa kromofor pada sistem UHPLC bergradien.</p>
<h4>Poin bahasan</h4>
<p>ELSD dan CAD menguapkan fase gerak menjadi partikel halus analit lalu mendeteksinya melalui hamburan cahaya laser (ELSD) atau pengukuran muatan listrik aerosol (CAD). Keduanya sangat sesuai dengan UHPLC asalkan fase gerak murni dan volatil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kelebihan CAD dibanding ELSD: rentang dinamis lebih lebar dan respons lebih seragam antar senyawa non-volatil berbeda struktur kimia.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hindari seluruh buffer garam non-volatil (seperti fosfat) dan pastikan suhu tabung penguap disetel tepat agar pelarut menguap habis tanpa menguapkan analit semi-volatil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada laju alir $0{,}3\text{–}0{,}6\,\mathrm{mL/min}$ khas kolom $2{,}1\,\mathrm{mm}$, penguapan aerosol di CAD berlangsung lebih sempurna sehingga batas deteksi bisa mencapai kisaran nanogram pada kolom. Latihan: sebutkan mengapa kurva kalibrasi ELSD dan CAD umumnya berbentuk non-linear (pangkat/log-log) alih-alih garis lurus murni.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup peran detektor aerosol universal pada UHPLC farmasi. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Bermanfaat dalam analisis eksipien, lipid, dan pengotor non-UV di industri farmasi (Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan buffer fosfat $20\,\mathrm{mM}$ dengan detektor CAD sehingga garis dasar naik tak terhingga dan mengotori sel detektor.</p>
</details>

<details>
<summary><h3>E. Dampak penundaan deteksi ganda (serial UV-MS) terhadap dispersi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga keutuhan bentuk puncak saat merangkai detektor UV sebelum sumber ion MS secara seri.</p>
<h4>Poin bahasan</h4>
<p>Merangkai detektor UV/PDA (non-destruktif) tepat sebelum MS memberikan data komplementer tanpa mengorbankan sampel. Namun, tubing penghubung dari keluaran sel UV menuju antarmuka MS wajib pendek dan berdiameter sempit ($0{,}075\text{–}0{,}10\,\mathrm{mm}$ ID) serta tahan tekanan balik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selisih waktu retensi ($\Delta t_{R,\mathrm{offset}}$) antara sinyal UV dan MS bergantung pada volume tubing penghubung dibagi laju alir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kalibrasi waktu offset UV-to-MS secara berkala menggunakan satu standar acuan agar pencocokan puncak UV terhadap spektrum MS selalu presisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika volume tubing antara keluaran UV dan probe MS adalah $15\,\mu\mathrm{L}$ pada laju alir $0{,}30\,\mathrm{mL/min}$ ($5\,\mu\mathrm{L/s}$), puncak MS akan tiba terlambat $15 / 5 = 3{,}0\,\mathrm{s}$ dibanding puncak UV. Latihan: hitung selisih waktu tiba bila volume penghubung diperpendek menjadi $5\,\mu\mathrm{L}$ pada laju alir $0{,}50\,\mathrm{mL/min}$.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada konfigurasi deteksi seri UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan instrumentasi sebelum beralih ke optimasi suhu tinggi (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Memasang tubing plastik lebar $0{,}5\,\mathrm{mm}$ antara detektor UV dan MS sehingga puncak MS jauh lebih lebar daripada puncak UV.</p>
</details>

</details>

<details>
<summary><h2>Bab 7: Kromatografi Suhu Tinggi (HT-UHPLC) dan Pengurangan Viskositas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas manfaat pemanasan kolom 50–90 °C dalam menurunkan tekanan balik dan meningkatkan difusi molekul tanpa mengorbankan kestabilan kolom.</p>

<details>
<summary><h3>A. Pengaruh suhu terhadap viskositas fase gerak dan penurunan tekanan balik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penurunan tekanan balik yang diperoleh dengan menaikkan suhu kolom UHPLC.</p>
<h4>Poin bahasan</h4>
<p>Viskositas cairan turun secara eksponensial terhadap kenaikan suhu (hubungan Andrade/Arrhenius). Menaikkan suhu dari $25\,^\circ\mathrm{C}$ ke $60\,^\circ\mathrm{C}$ dapat memangkas viskositas dan tekanan balik hingga $40\text{–}50\%$, membuka peluang penggunaan laju alir lebih tinggi atau kolom lebih panjang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hubungan pendekatan Andrade: $\ln \eta = A + \frac{B}{T}$, dengan $T$ suhu mutlak (K).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu gunakan pemanas awal (mobile-phase pre-heater) tepat sebelum kolom agar fase gerak sudah mencapai suhu target sebelum menyentuh ujung kepala kolom.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah kolom $2{,}1 \times 100\,\mathrm{mm}$ menghasilkan tekanan $920\,\mathrm{bar}$ pada $25\,^\circ\mathrm{C}$, memanaskannya ke $60\,^\circ\mathrm{C}$ dapat menurunkan tekanan menjadi sekitar $500\,\mathrm{bar}$ (pengurangan $46\%$). Latihan: sebutkan dampak positif lain dari kenaikan suhu terhadap suku $C$ persamaan van Deemter.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pemanfaatan suhu dalam UHPLC; termodinamika kromatografi umum dirinci di Buku 02. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Langsung melengkapi penanganan panas gesekan pada Bab 4.C.</p>
<h4>Kesalahan umum</h4>
<p>Memanaskan oven kolom ke $70\,^\circ\mathrm{C}$ tanpa pre-heater sehingga cairan dingin masuk ke tengah kolom panas dan menimbulkan efek <em>peak splitting</em>.</p>
</details>

<details>
<summary><h3>B. Peningkatan koefisien difusi dan pergeseran laju alir optimum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaitkan hubungan Stokes-Einstein terhadap naiknya kecepatan analisis pada suhu tinggi.</p>
<h4>Poin bahasan</h4>
<p>Menurut persamaan Stokes-Einstein, koefisien difusi molekul ($D_m$) berbanding lurus dengan $T/\eta$. Karena $T$ naik dan $\eta$ turun tajam saat suhu dinaikkan, $D_m$ melonjak drastis sehingga mempercepat transfer massa dan menggeser $u_{\mathrm{opt}}$ lebih tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>$D_m = \frac{k_B T}{6\pi \eta r_h}$, sehingga jika $\eta$ turun separuh pada suhu naik dari $298\,\mathrm{K}$ ke $333\,\mathrm{K}$, nilai $D_m$ naik sebesar $(333/298) \times 2 = 2{,}23\times$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kombinasikan kenaikan suhu dengan peningkatan laju alir secara proporsional agar waktu analisis berkurang drastis tanpa kehilangan pelat teoretis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu kolom memiliki $u_{\mathrm{opt}} = 2{,}0\,\mathrm{mm/s}$ pada $25\,^\circ\mathrm{C}$ ($\eta = 0{,}89\,\mathrm{cP}$), menaikkan suhu ke $60\,^\circ\mathrm{C}$ ($\eta = 0{,}47\,\mathrm{cP}$) meningkatkan $D_m$ lebih dari $2\times$ dan menggeser $u_{\mathrm{opt}}$ mendekati $4{,}0\,\mathrm{mm/s}$. Latihan: hitung rasio perubahan $D_m$ bila $T$ naik dari $300\,\mathrm{K}$ ke $350\,\mathrm{K}$ sementara $\eta$ turun dari $1{,}0\,\mathrm{cP}$ ke $0{,}40\,\mathrm{cP}$.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup penerapan hubungan difusi suhu tinggi pada UHPLC. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Sangat bermanfaat bagi pemisahan peptida dan protein utuh (Bab 12).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan laju alir rendah yang sama setelah suhu dinaikkan $40\,^\circ\mathrm{C}$, sehingga puncak justru melebar oleh naiknya suku difusi longitudinal ($B/u$).</p>
</details>

<details>
<summary><h3>C. Ketahanan termal fase diam dan risiko dekomposisi analit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih batas suhu aman sesuai kimia ikatan silika dan kestabilan termal molekul target.</p>
<h4>Poin bahasan</h4>
<p>Kolom silika C18 biasa umumnya stabil hingga $60\,^\circ\mathrm{C}$ (terutama di bawah pH 7), sedangkan kolom hibrida BEH, <em>bidentate</em>, atau zirkonia tahan hingga $80\text{–}100\,^\circ\mathrm{C}$+. Analit termolabil (konjugat glukuronida, obat ester mudah terhidrolisis) dapat rusak bila waktu tinggal di suhu tinggi terlalu lama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk suhu di atas $60\,^\circ\mathrm{C}$, waktu tinggal analit dalam kromatografi ultra-cepat hanya $1\text{–}3\,\mathrm{menit}$ sehingga laju degradasi sering masih bisa ditekan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji integritas analit (mis. pantau luas puncak dan munculnya produk degradasi) saat menaikkan suhu di atas $50\,^\circ\mathrm{C}$ pada pengembangan metode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu reaksi degradasi memiliki waktu paruh $100\,\mathrm{min}$ pada $80\,^\circ\mathrm{C}$, selama pemisahan UHPLC cepat berdurasi $2\,\mathrm{min}$ hanya sekitar $1 - e^{-0{,}693\times 2/100} \approx 1{,}4\%$ analit yang terdegradasi. Latihan: hitung persen degradasi bila waktu analisis molor menjadi $20\,\mathrm{min}$ pada suhu yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Difokuskan pada kompromi stabilitas kolom dan analit di HT-UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Berpasangan erat dengan pemisahan cepat farmasi QC (Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan kolom terpapar buffer alkali bersuhu $80\,^\circ\mathrm{C}$ semalaman dengan aliran berhenti sehingga fase diam cepat luruh.</p>
</details>

<details>
<summary><h3>D. Pendinginan pasca-kolom dan pencegahan pendidihan fase gerak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan perlunya pembatasan suhu di bawah titik didih pelarut serta pendinginan sebelum detektor UV/MS.</p>
<h4>Poin bahasan</h4>
<p>Pada tekanan tinggi di dalam kolom, pelarut organik (asetonitril t.d. $82\,^\circ\mathrm{C}$, metanol t.d. $65\,^\circ\mathrm{C}$) tetap cair. Begitu keluar menuju detektor UV bertekanan atmosfer, pelarut panas dapat mendidih spontan menghasilkan gelembung gas yang merusak sinyal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pasang pembatas tekanan balik (back-pressure regulator) ringan atau pendingin pasca-kolom bila suhu kolom melampaui titik didih pelarut organik pada tekanan atmosfer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan suhu keluaran ke sel UV selalu aman di bawah titik didih campuran organik atau gunakan pendingin kapiler pasif sebelum sel detektor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Campuran metanol/air pada suhu kolom $85\,^\circ\mathrm{C}$ berada $20\,^\circ\mathrm{C}$ di atas titik didih metanol murni ($65\,^\circ\mathrm{C}$), sehingga wajib didinginkan atau diberi tekanan balik $\sim 5\text{–}10\,\mathrm{bar}$ di hilir sel detektor agar tidak mendidih. Latihan: sebutkan gejala khas pada kromatogram UV bila terjadi pembentukan gelembung akibat pendidihan pasca-kolom.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada manajemen termal hilir kolom HT-UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Mencegah lonjakan derau detektor pada Bab 6 dan pemecahan masalah Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menghubungkan kolom bersuhu $90\,^\circ\mathrm{C}$ berpelarut metanol langsung ke sel UV tekanan atmosfer tanpa pendingin.</p>
</details>

<details>
<summary><h3>E. Efek perubahan suhu terhadap selektivitas (persamaan van 't Hoff)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan suhu sebagai variabel optimasi pemisahan tambahan selain persentase pelarut organik dan pH.</p>
<h4>Poin bahasan</h4>
<p>Perubahan suhu tidak hanya mempercepat elusi ($k$ turun), tetapi juga menggeser selektivitas ($\alpha$) terutama untuk molekul ionik, isomer struktural, dan senyawa kaya ikatan hidrogen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan van 't Hoff: $\ln k = -\frac{\Delta H^\circ}{RT} + \frac{\Delta S^\circ}{R} + \ln \beta$. Dua senyawa dengan $\Delta H^\circ$ berbeda dapat saling bertukar urutan elusi saat suhu berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sertakan minimal 2 titik suhu (mis. $30\,^\circ\mathrm{C}$ dan $50\,^\circ\mathrm{C}$) saat melakukan skrining pemisahan isomer kritis pada pengembangan metode UHPLC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika analit A dan B ko-elusi pada $30\,^\circ\mathrm{C}$ ($\alpha = 1{,}00$) namun memiliki entalpi perpindahan berbeda, menaikkan suhu ke $55\,^\circ\mathrm{C}$ dapat menggeser $\alpha$ menjadi $1{,}08$ dan memisahkan keduanya sepenuhnya. Latihan: jelaskan arti fisik apabila grafik $\ln k$ terhadap $1/T$ menunjukkan dua garis analit saling berpotongan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aplikasi termodinamika suhu dalam optimasi UHPLC. Sumber: Snyder, Kirkland, & Glajch (1997), Practical HPLC Method Development, Ed. 2.</p>
<h4>Keterkaitan</h4>
<p>Membantu mengatasi kegagalan pemisahan isomer di aplikasi farmasi (Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap suhu kolom selalu menjaga urutan elusi yang sama persis ketika menaikkan suhu untuk menurunkan tekanan.</p>
</details>

</details>

<details>
<summary><h2>Bab 8: Transfer Metode Geometri dari HPLC Konvensional ke UHPLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu kalkulasi penskalaan matematis yang presisi untuk memindahkan metode tervalidasi tanpa mengubah profil selektivitas.</p>

<details>
<summary><h3>A. Aturan penskalaan laju alir berdasarkan diameter kolom dan ukuran partikel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung laju alir baru untuk mempertahankan parameter kinetik yang setara saat ukuran kolom berubah.</p>
<h4>Poin bahasan</h4>
<p>Saat memindahkan metode dari kolom $1$ (HPLC) ke kolom $2$ (UHPLC), laju alir harus diskalakan terhadap kuadrat diameter kolom ($d_c^2$) untuk menjaga kecepatan linear tetap, dan opsional dikalikan rasio ukuran partikel ($d_{p1}/d_{p2}$) untuk beroperasi di $u_{\mathrm{opt}}$ baru.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penskalaan murni geometri: $F_2 = F_1 \left(\frac{d_{c2}}{d_{c1}}\right)^2$. Penskalaan optimal kinetik: $F_2 = F_1 \left(\frac{d_{c2}}{d_{c1}}\right)^2 \left(\frac{d_{p1}}{d_{p2}}\right)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi apakah laju alir hasil penskalaan kinetik melampaui batas tekanan pompa ($1000\text{–}1500\,\mathrm{bar}$); jika ya, gunakan penskalaan geometri murni terlebih dahulu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari kolom $4{,}6\,\mathrm{mm}$ ($5\,\mu\mathrm{m}$, $F_1 = 1{,}0\,\mathrm{mL/min}$) ke kolom $2{,}1\,\mathrm{mm}$ ($1{,}7\,\mu\mathrm{m}$): penskalaan geometri memberi $F_2 = 1{,}0 \times (2{,}1/4{,}6)^2 = 0{,}208\,\mathrm{mL/min}$; penskalaan kinetik memberi $0{,}208 \times (5{,}0/1{,}7) = 0{,}613\,\mathrm{mL/min}$. Latihan: hitung kedua nilai $F_2$ jika beralih ke kolom $3{,}0\,\mathrm{mm}$ berpartikel $1{,}8\,\mu\mathrm{m}$.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada persamaan transfer metode HPLC ke UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Wajib dilakukan sebelum menskalakan waktu gradien (subbab B).</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan laju alir secara sembarang ke $0{,}4\,\mathrm{mL/min}$ tanpa menghitung penskalaan geometri sehingga seluruh rasio selektivitas berubah.</p>
</details>

<details>
<summary><h3>B. Penskalaan waktu gradien dan penahanan isokratik berdasarkan volume kolom</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung waktu tiap segmen gradien baru agar jumlah volume kolom ($V_G / V_M$) tetap identik.</p>
<h4>Poin bahasan</h4>
<p>Untuk mempertahankan urutan elusi dan resolusi dalam mode gradien, kemiringan gradien dalam satuan persen perubahan per volume kosong kolom ($\%\Delta B / V_M$) wajib dijaga konstan.</p>
<h4>Definisi &amp; notasi</h4>
<p>$t_{g2} = t_{g1} \left(\frac{F_1}{F_2}\right) \left(\frac{d_{c2}}{d_{c1}}\right)^2 \left(\frac{L_2}{L_1}\right)$. Jika $F$ diskalakan secara kinetik, waktu gradien menyusut drastis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skalakan seluruh segmen program gradien (tahan awal, ramp, tahan organik tinggi, dan re-ekuilibrasi) menggunakan faktor pengali yang sama persis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika gradien awal $t_{g1} = 20\,\mathrm{min}$ pada kolom $4{,}6 \times 150\,\mathrm{mm}$ ($F_1 = 1{,}0\,\mathrm{mL/min}$) dipindahkan ke kolom $2{,}1 \times 50\,\mathrm{mm}$ pada $F_2 = 0{,}613\,\mathrm{mL/min}$, maka $t_{g2} = 20 \times (1{,}0/0{,}613) \times (2{,}1/4{,}6)^2 \times (50/150) = 2{,}27\,\mathrm{min}$. Latihan: hitung $t_{g2}$ bila digunakan penskalaan geometri murni $F_2 = 0{,}208\,\mathrm{mL/min}$.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup rumus transfer gradien matematis standar; perbedaan dwell volume dibahas pada subbab D. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Digunakan setiap hari saat memodernisasi metode farmakope (Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Hanya memendekkan segmen ramp gradien tetapi membiarkan waktu tahan awal tetap sama panjang sehingga selektivitas puncak awal rusak.</p>
</details>

<details>
<summary><h3>C. Penskalaan volume injeksi agar tidak terjadi overload atau penurunan sensitivitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyesuaikan volume sampel yang diinjeksikan secara proporsional terhadap volume internal kolom.</p>
<h4>Poin bahasan</h4>
<p>Volume injeksi diskalakan terhadap perbandingan volume kosong kolom ($L \cdot d_c^2$) agar beban massa analit relatif terhadap kapasitas fase diam tetap sama persis.</p>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{inj},2} = V_{\mathrm{inj},1} \left(\frac{d_{c2}}{d_{c1}}\right)^2 \left(\frac{L_2}{L_1}\right)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan volume injeksi baru masih di dalam rentang akurasi dan presisi jarum autosampler UHPLC ($\ge 0{,}5\text{–}1{,}0\,\mu\mathrm{L}$).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari $4{,}6 \times 150\,\mathrm{mm}$ ($V_{\mathrm{inj},1} = 20\,\mu\mathrm{L}$) ke $2{,}1 \times 50\,\mathrm{mm}$: $V_{\mathrm{inj},2} = 20 \times (2{,}1/4{,}6)^2 \times (50/150) = 1{,}39\,\mu\mathrm{L}$ (dibulatkan ke $1{,}4\,\mu\mathrm{L}$ atau $1{,}5\,\mu\mathrm{L}$). Latihan: hitung $V_{\mathrm{inj},2}$ jika memindahkan metode dari $4{,}6 \times 250\,\mathrm{mm}$ ($V_{\mathrm{inj},1} = 50\,\mu\mathrm{L}$) ke $2{,}1 \times 100\,\mathrm{mm}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penskalaan volumetrik injeksi saat transfer metode. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan batas volume injeksi dispersi rendah di Bab 5.C.</p>
<h4>Kesalahan umum</h4>
<p>Mempertahankan volume injeksi $20\,\mu\mathrm{L}$ pada kolom $2{,}1 \times 50\,\mathrm{mm}$ sehingga kolom langsung mengalami kelebihan muat dan puncak terbelah.</p>
</details>

<details>
<summary><h3>D. Kompensasi perbedaan dwell volume sistem ($V_D / V_M$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengkoreksi perbedaan waktu tunda gradien antara instrumen HPLC lama dan UHPLC baru.</p>
<h4>Poin bahasan</h4>
<p>Dua instrumen berbeda dapat memiliki rasio volume tunda terhadap volume kolom ($V_D / V_M$) yang sangat berbeda. Jika $V_D/V_M$ pada sistem UHPLC lebih besar dari sistem asal, segmen penahanan awal isokratik harus dikurangi; jika lebih kecil, tambahkan penahanan awal (isocratic hold).</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu koreksi tahan awal: $\Delta t_{\mathrm{hold}} = \frac{V_{D,\mathrm{target}} - V_{D,\mathrm{ekspektasi}}}{F_2}$, dengan $V_{D,\mathrm{ekspektasi}} = V_{D1} \left(\frac{V_{M2}}{V_{M1}}\right)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu ukur nilai aktual $V_D$ pada kedua instrumen menggunakan metode step-gradient (air + aseton) sebelum melakukan transfer metode regulasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sistem lama memiliki $V_{D1} = 1{,}0\,\mathrm{mL}$ pada $V_{M1} = 1{,}5\,\mathrm{mL}$ ($V_D/V_M = 0{,}67$), maka untuk kolom UHPLC ($V_{M2} = 0{,}10\,\mathrm{mL}$), ekspektasi $V_D$ hanya $0{,}067\,\mathrm{mL}$ ($67\,\mu\mathrm{L}$). Jika instrumen UHPLC aktual memiliki $V_{D2} = 150\,\mu\mathrm{L}$, gradiennya terlambat sebesar $(150-67)/F_2$. Latihan: hitung keterlambatan waktu (detik) pada $F_2 = 0{,}50\,\mathrm{mL/min}$ ($8{,}33\,\mu\mathrm{L/s}$).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kesetaraan dwell volume dalam transfer metode gradien. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Mencegah hilangnya resolusi puncak awal akibat perbedaan arsitektur pompa (Bab 4.A).</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan perbedaan $V_D$ antar pompa kuaterner dan biner sehingga puncak-puncak awal tergeser atau bertabrakan.</p>
</details>

<details>
<summary><h3>E. Kompatibilitas kimia fase diam dan aspek regulasi farmakope</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan kesamaan selektivitas fase diam dan kepatuhan aturan penyesuaian parameter farmakope (USP <621>).</p>
<h4>Poin bahasan</h4>
<p>Walaupun kedua kolom berlabel C18, perbedaan tipe silika, kepadatan ligan, dan end-capping tetap dapat mengubah urutan elusi impuritas minor. Selain itu, aturan farmakope (mis. USP/Ph. Eur.) membatasi perubahan $L/d_p$ yang diperbolehkan untuk analisis isokratik tanpa re-validasi penuh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada penyesuaian isokratik farmakope modern, parameter $L/d_p$ umumnya diizinkan berubah dalam kisaran $-25\%$ hingga $+50\%$ selama syarat kesesuaian sistem (SST) terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih kimia fase diam identik dari keluarga produk yang sama (mis. C18 hibrida ke C18 hibrida) saat melakukan transfer metode untuk produk obat terdaftar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Transfer dari kolom $150\,\mathrm{mm}$ ($5\,\mu\mathrm{m}$, $L/d_p = 30\,000$) ke $50\,\mathrm{mm}$ ($1{,}7\,\mu\mathrm{m}$, $L/d_p = 29\,412$) hanya mengubah rasio sebesar $-2{,}0\%$, sangat aman di dalam koridor farmakope. Latihan: hitung persen perubahan $L/d_p$ jika beralih dari $250\,\mathrm{mm}$ ($5\,\mu\mathrm{m}$) ke $100\,\mathrm{mm}$ ($1{,}8\,\mu\mathrm{m}$).</p>
<h4>Batas Cakupan</h4>
<p>Membahas panduan transfer metode industri farmasi; tidak menggantikan teks resmi USP/Ph. Eur. terbaru. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan penerapan QC farmasi di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti kolom C18 konvensional dengan kolom C18 produsen acak tanpa menguji ulang pemisahan seluruh pengotor kritis.</p>
</details>

</details>

<details>
<summary><h2>Bab 9: UHPLC Fase Terbalik (RP-UHPLC) untuk Pemisahan Cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas strategi optimasi RP-UHPLC berkecepatan tinggi dengan pengendalian pH dan variasi pelarut organik.</p>

<details>
<summary><h3>A. Pengaruh pH fase gerak terhadap retensi dan bentuk puncak senyawa ionik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga senyawa asam dan basa lemah pada kondisi terionisasi seragam untuk menghindari tailing puncak.</p>
<h4>Poin bahasan</h4>
<p>Bentuk netral suatu asam atau basa lemah jauh lebih hidrofobik dan lebih lama tertahan pada kolom C18 dibanding bentuk terionisasinya. Mengoperasikan di dekat nilai $\mathrm{p}K_a$ memicu pergeseran waktu retensi dramatis terhadap sedikit perubahan pH.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aturan aman: pilih pH minimal $1{,}5\text{–}2{,}0$ unit jauh dari $\mathrm{p}K_a$ analit (di bawah $\mathrm{p}K_a$ untuk asam, di atas $\mathrm{p}K_a$ untuk basa bila kolom tahan pH tinggi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan buffer organik pH tinggi (mis. amonium bikarbonat $pH\,9{,}5\text{–}10$) pada kolom hibrida BEH untuk menahan dan menajamkan puncak obat basa tanpa ion-pair.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu obat basa lemah ($\mathrm{p}K_a = 8{,}0$) memiliki $k = 0{,}5$ pada $pH\,3{,}0$ (terionisasi penuh), tetapi melonjak menjadi $k = 8{,}0$ pada $pH\,10{,}0$ (netral $99\%$). Latihan: tentukan rentang pH berisiko yang harus dihindari untuk asam karboksilat dengan $\mathrm{p}K_a = 4{,}5$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kontrol pH pada RP-UHPLC; teori dasar kesetimbangan asam-basa HPLC diulas di Buku 02. Sumber: Snyder, Kirkland, & Glajch (1997), Practical HPLC Method Development, Ed. 2.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan ketahanan pH kolom hibrida dari Bab 3.A.</p>
<h4>Kesalahan umum</h4>
<p>Memilih pH fase gerak tepat di tengah-tengah nilai $\mathrm{p}K_a$ analit sehingga puncak berpindah-pindah dan melebar antar-batch buffer.</p>
</details>

<details>
<summary><h3>B. Skrining otomatis fase diam ortogonal (C18, fenil-heksil, bifenil, PFP)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan sistem pemilihan katup kolom otomatis untuk menemukan selektivitas terbaik secara cepat.</p>
<h4>Poin bahasan</h4>
<p>Perbedaan kimia permukaan menciptakan interaksi komplementer: C18 mengandalkan interaksi hidrofobik murni; fenil-heksil dan bifenil menambahkan interaksi $\pi\text{–}\pi$ untuk senyawa aromatik; PFP memberikan interaksi dipol-dipol dan bentuk sterik untuk isomer terhalogenasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menjalankan skrining otomatis 4 kolom $\times$ 2 pelarut organik (asetonitril & metanol) pada waktu lari $3\,\mathrm{min}$ hanya memakan waktu $<30\,\mathrm{min}$ total.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prioritaskan pengujian fase diam ortogonal ketika dua isomer obat atau produk degradasi tetap ko-elusi pada gradien C18.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 8 kombinasi kondisi UHPLC ($3\,\mathrm{min}$ per run + $1\,\mathrm{min}$ re-ekuilibrasi) dijalankan semalam secara otomatis, total waktu skrining hanya $8 \times 4 = 32\,\mathrm{min}$ dibandingkan $>4\,\mathrm{jam}$ pada HPLC tradisional. Latihan: sebutkan jenis fase diam ortogonal yang unggul memisahkan isomer aromatik terfluorinasi.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada efisiensi skrining selektivitas UHPLC modern. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Mendasari konsep Quality by Design (QbD) farmasi pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menggeser kemiringan gradien pada satu kolom C18 berulang kali selama berhari-hari tanpa pernah mencoba fase diam berbeda.</p>
</details>

<details>
<summary><h3>C. Optimasi kemiringan gradien curam vs landai pada pemisahan cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyeimbangkan resolusi kritis dan lebar puncak dengan mengatur waktu gradien ($t_g$) dan laju alir ($F$).</p>
<h4>Poin bahasan</h4>
<p>Kemiringan gradien dinyatakan melalui faktor retensi gradien efektif ($k^*$), yang sebanding dengan $t_g \cdot F / (V_M \cdot \Delta \phi)$. Gradien terlalu curam menumpuk puncak-puncak bersama; gradien terlalu landai melebarkan puncak dan memperpanjang waktu analisis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Nilai optimum praktis $k^*$ untuk pemisahan gradien molekul kecil umumnya berada di rentang $3\text{–}10$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulailah pengembangan metode UHPLC dengan gradien standar $5\text{–}95\%$ organik selama $5\,\mathrm{min}$ untuk memetakan sebaran puncak, lalu persempit rentang organik awal-akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah gradien dari $10\%$ ke $90\%$ ($\Delta \phi = 0{,}80$) berjalan $5\,\mathrm{min}$ pada $0{,}4\,\mathrm{mL/min}$ ($V_M = 0{,}10\,\mathrm{mL}$), dan memperpanjang waktu ke $10\,\mathrm{min}$ menggandakan $k^*$, kapasitas puncak $n_c$ ikut meningkat signifikan namun tidak proporsional penuh. Latihan: hitung rasio perubahan $\Delta \phi / t_g$ bila rentang dipersempit dari $5\text{–}95\%$ menjadi $25\text{–}65\%$ dalam waktu $5\,\mathrm{min}$ yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penyetelan gradien RP-UHPLC berkecepatan tinggi. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pemodelan kapasitas puncak pada Bab 2.E.</p>
<h4>Kesalahan umum</h4>
<p>Memulai setiap metode baru dengan gradien $0\text{–}100\%$ organik curam yang tidak pernah dioptimalkan jendelanya.</p>
</details>

<details>
<summary><h3>D. Penggunaan zat pengikat pasangan ion (ion-pairing) ringan pada UHPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai kelebihan dan risiko waktu ekuilibrasi panjang pada metode ion-pair di kolom sub-2 mikrometer.</p>
<h4>Poin bahasan</h4>
<p>Senyawa sangat polar atau oligonukleotida sering ditahan di RP-UHPLC menggunakan pereaksi pasangan ion volatil seperti asam heptafluorobutirat (HFBA) atau trietilamina (TEA/HFIP). Namun, reagen ini menempel kuat pada permukaan fase diam sehingga menuntut waktu ekuilibrasi lebih lama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setelah penggunaan reagen ion-pair kuat, satu kolom sebaiknya didedikasikan khusus agar tidak mencemari metode reguler lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertimbangkan mode HILIC-UHPLC (Bab 10) sebagai alternatif bersih tanpa reagen ion-pair sebelum memutuskan menggunakan ion-pairing di MS.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pemisahan oligonukleotida menggunakan TEA/HFIP, pembersihan sisa ion-pair di kolom membutuhkan pembilasan $20\text{–}30\,V_M$ (bukan $3\text{–}5\,V_M$ standar). Latihan: sebutkan mengapa penggunaan HFBA dapat menurunkan sensitivitas MS pada mode ion negatif.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penerapan terbatas ion-pairing pada RP-UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Memberikan kontras terhadap keunggulan HILIC-UHPLC pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kolom C18 yang sama bergantian untuk metode ion-pair dan metode reguler bebas ion-pair dalam satu hari.</p>
</details>

<details>
<summary><h3>E. Strategi pencucian kolom dan pencegahan efek carryover hidrofobik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyisipkan langkah pencucian organik tinggi dan siklus pulsa untuk menjaga kebersihan kolom RP-UHPLC.</p>
<h4>Poin bahasan</h4>
<p>Molekul sangat lipofilik (mis. fosfolipid, pewarna, eksipien berminyak) dapat tertinggal di kepala kolom dan muncul sebagai puncak hantu (ghost peaks) beberapa injeksi kemudian. Langkah tahan singkat pada $95\text{–}100\%$ organik di akhir setiap gradien membersihkan kotoran sebelum siklus berikutnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu tahan organik tinggi selama $0{,}5\text{–}1{,}0\,\mathrm{min}$ pada laju alir UHPLC ($0{,}5\,\mathrm{mL/min}$) sudah mencuci sebanyak $2{,}5\text{–}5\,V_M$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pantau munculnya puncak hantu pada injeksi blangko pertama tepat setelah sampel matriks kompleks untuk menilai kecukupan waktu pencucian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kolom $2{,}1 \times 50\,\mathrm{mm}$ ($V_M = 0{,}10\,\mathrm{mL}$) dengan laju $0{,}50\,\mathrm{mL/min}$, pencucian $95\%$ asetonitril selama $0{,}8\,\mathrm{min}$ mengalirkan $0{,}40\,\mathrm{mL}$ pelarut ($4\,V_M$). Latihan: hitung volume pencucian dalam satuan $V_M$ jika waktu tahan hanya $0{,}3\,\mathrm{min}$ pada laju $0{,}40\,\mathrm{mL/min}$.</p>
<h4>Batas Cakupan</h4>
<p>Menutup bahasan RP-UHPLC sebelum beralih ke HILIC-UHPLC (Bab 10). Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Mendukung keawetan kolom pada pemisahan metabolomik (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan durasi pencucian akhir gradien menjadi nol demi menghemat beberapa detik sehingga fosfolipid menumpuk permanen.</p>
</details>

</details>

<details>
<summary><h2>Bab 10: HILIC-UHPLC untuk Senyawa Sangat Polar dan Ionik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemanfaatan kecepatan dan viskositas rendah HILIC bertekanan tinggi untuk analit hidrofilik.</p>

<details>
<summary><h3>A. Mekanisme partisi air-terjerap dan keunggulan viskositas rendah HILIC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa fase gerak asetonitril tinggi pada HILIC memberikan tekanan balik jauh lebih rendah daripada RP-UHPLC.</p>
<h4>Poin bahasan</h4>
<p>Pada HILIC, lapisan air tipis terjerap pada permukaan fase diam polar sementara fase gerak kaya pelarut organik ($70\text{–}95\%$ asetonitril). Karena viskositas asetonitril tinggi sangat rendah ($\sim 0{,}35\text{–}0{,}45\,\mathrm{cP}$), tekanan balik kolom sub-$2\,\mu\mathrm{m}$ HILIC sekitar $2\text{–}3\times$ lebih rendah dibanding RP-UHPLC.</p>
<h4>Definisi &amp; notasi</h4>
<p>Viskositas campuran asetonitril:air $90:10$ hanya sekitar $0{,}42\,\mathrm{cP}$, berbanding air:asetonitril $80:20$ sekitar $0{,}95\,\mathrm{cP}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan penurunan viskositas ini untuk menjalankan laju alir lebih cepat atau memakai kolom lebih panjang tanpa mendekati batas tekanan pompa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kondisi panjang, partikel, dan laju alir sama, kolom HILIC ($\eta = 0{,}42\,\mathrm{cP}$) hanya menghasilkan tekanan balik sekitar $0{,}42 / 0{,}95 = 44\%$ dibandingkan RP-UHPLC awal ($\eta = 0{,}95\,\mathrm{cP}$). Latihan: sebutkan dampak rendahnya tegangan permukaan eluen HILIC terhadap sensitivitas sumber ESI.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada keuntungan kinetik HILIC-UHPLC; prinsip dasar partisi HILIC diulas di Buku 02 dan Buku 04. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Sangat berguna untuk analisis metabolomik polar (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan air murni sebagai pelarut sampel injeksi ke kolom HILIC sehingga merusak lapisan air terjerap dan membelah puncak.</p>
</details>

<details>
<summary><h3>B. Pemilihan kimia fase diam HILIC sub-2 mikrometer dan core-shell</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan selektivitas silika telanjang, amida, zwitterionik (ZIC-HILIC), dan diol.</p>
<h4>Poin bahasan</h4>
<p>Silika polos bekerja baik untuk basa terprotonasi namun rentan interaksi ionik sekunder; fase amida netral sangat populer karena stabil dan serbaguna untuk gula, peptida, dan metabolit asam/basa; fase zwitterionik unggul bagi analit bermuatan tinggi seperti nukleotida dan fosfat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan buffer amonium format atau amonium asetat $5\text{–}10\,\mathrm{mM}$ ($pH\,3\text{–}6$) untuk mengendalikan muatan permukaan dan menjaga kestabilan waktu retensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan seluruh buffer larut sempurna pada konsentrasi organik tinggi ($85\text{–}95\%$ asetonitril) agar tidak mengendap di dalam kepala pompa UHPLC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menaikkan konsentrasi amonium format dari $2\,\mathrm{mM}$ ke $10\,\mathrm{mM}$ meningkatkan kestabilan pH dan mempertajam bentuk puncak senyawa basa polar, namun batas kelarutannya dalam $95\%$ asetonitril harus diuji terlebih dahulu. Latihan: sebutkan jenis fase diam HILIC paling serbaguna untuk analit netral seperti sakarida dan glikan.</p>
<h4>Batas Cakupan</h4>
<p>Difokuskan pada pemilihan kimia kolom HILIC modern. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi portofolio kolom UHPLC dari Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Membuat larutan amonium bikarbonat $50\,\mathrm{mM}$ langsung di dalam $95\%$ asetonitril sehingga garam mengkristal dan menyumbat check valve.</p>
</details>

<details>
<summary><h3>C. Waktu re-ekuilibrasi gradien HILIC dan cara mempercepatnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani sifat re-ekuilibrasi lambat HILIC untuk menjaga keterulangan waktu retensi antar-injeksi.</p>
<h4>Poin bahasan</h4>
<p>Lapisan air statis di permukaan fase diam HILIC memerlukan waktu lebih lama untuk kembali ke kesetimbangan pasca-gradien dibanding fase terbalik. Jika waktu re-ekuilibrasi terlalu pendek, waktu retensi puncak bergeser secara konsisten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Umumnya HILIC membutuhkan $6\text{–}10\,V_M$ untuk re-ekuilibrasi stabil (dibanding $3\text{–}5\,V_M$ pada RP-UHPLC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hindari menurunkan fraksi organik terlalu ekstrem (mis. di bawah $50\%$ asetonitril) kecuali benar-benar diperlukan, dan naikkan sementara laju alir selama tahap re-ekuilibrasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kolom $2{,}1 \times 100\,\mathrm{mm}$ ($V_M \approx 0{,}20\,\mathrm{mL}$), re-ekuilibrasi $8\,V_M$ memerlukan $1{,}60\,\mathrm{mL}$ pelarut; pada $0{,}40\,\mathrm{mL/min}$ dibutuhkan $4{,}0\,\mathrm{min}$, sedangkan menaikkan laju ke $0{,}80\,\mathrm{mL/min}$ (aman karena tekanan rendah) memangkasnya menjadi $2{,}0\,\mathrm{min}$. Latihan: hitung waktu re-ekuilibrasi $10\,V_M$ bila $V_M = 0{,}12\,\mathrm{mL}$ dan laju alir $0{,}60\,\mathrm{mL/min}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada optimasi siklus waktu gradien HILIC-UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Kritis untuk menjaga ketahanan data metabolomik batch panjang (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Memakai waktu re-ekuilibrasi $0{,}5\,\mathrm{min}$ pada gradien HILIC lalu heran mengapa waktu retensi menyimpang di seluruh batch.</p>
</details>

<details>
<summary><h3>D. Kontrol kekuatan pelarut sampel dan teknik pembersihan ekstrak polar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyesuaikan komposisi ekstrak sampel biologis agar tajam pada puncak awal HILIC.</p>
<h4>Poin bahasan</h4>
<p>Keunggulan praktis besar HILIC adalah supernatan hasil presipitasi protein (PPT) plasma ($75\text{–}80\%$ asetonitril) dapat langsung diinjeksikan tanpa proses penguapan dan rekonstitusi ulang, sehingga memangkas waktu preparasi sampel drastis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Usahakan persentase organik pelarut sampel tidak berbeda jauh di bawah komposisi awal gradien HILIC (dan volume injeksi kecil $1\text{–}3\,\mu\mathrm{L}$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika analit masih mengalami <em>peak splitting</em> akibat air berlebih dalam ekstrak, kurangi volume injeksi ke $1\,\mu\mathrm{L}$ atau tambahkan asetonitril murni ke vial sampel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Supernatan PPT ($300\,\mu\mathrm{L}$ asetonitril + $100\,\mu\mathrm{L}$ plasma = $75\%$ asetonitril) sangat selaras untuk disuntikkan langsung ($2\,\mu\mathrm{L}$) ke gradien HILIC berawal $85\%$ asetonitril, menghemat satu tahap pengeringan gas $\mathrm{N_2}$. Latihan: hitung fraksi asetonitril akhir jika $100\,\mu\mathrm{L}$ ekstrak PPT $75\%$ diencerkan lagi dengan $100\,\mu\mathrm{L}$ asetonitril murni.</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan sinergi PPT langsung dan HILIC-UHPLC dalam bioanalisis. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan preparasi cepat dengan skrining high-throughput (Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Mencampur asetonitril berlebih secara tak terukur hingga sebagian garam buffer endogen mengendap langsung di jarum injektor.</p>
</details>

<details>
<summary><h3>E. Aplikasi HILIC-UHPLC untuk metabolomik polar, asam amino, dan nukleosida</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan kelas senyawa hidrofilik utama yang menjadi andalan mode HILIC.</p>
<h4>Poin bahasan</h4>
<p>Senyawa siklus asam sitrat, asam amino bebas, nukleosida, karnitin, serta metabolit konjugat sulfat/glukuronida hampir tak tertahan di RP-UHPLC namun terpisah sangat baik di HILIC-UHPLC dengan sensitivitas MS meningkat $2\text{–}10\times$.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kombinasi paralel RP-UHPLC dan HILIC-UHPLC dalam studi metabolomik mencakup cakupan polaritas metabolom jauh lebih luas daripada satu mode tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan mode positif dan negatif pada HILIC secara terpisah atau dengan fast polarity switching saat membangun profil metabolomik tak terarah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika analisis RP-UHPLC tunggal menangkap $1200$ fitur metabolit lipid/non-polar dan HILIC-UHPLC menangkap $800$ fitur polar unik (tumpang tindih hanya $100$), cakupan gabungan mencapai $1900$ fitur ($+58\%$). Latihan: sebutkan mengapa asetonitril lebih disukai daripada metanol sebagai komponen organik utama pada fase gerak HILIC.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada peran komplementer HILIC dalam studi omik UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani pembahasan menuju metabolomik (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan metanol $90\%$ sebagai pelarut lemah HILIC dengan mengira sifatnya identik dengan asetonitril, padahal metanol bersaing membentuk ikatan hidrogen sehingga analit cepat luruh di $t_0$.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Kromatografi Fluida Superkritis (UHPSFC) dan Kromatografi Ultra-Cepat Lain</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan bab utama ber-6 subbab yang mengulas alternatif ultra-cepat berviskositas ultra-rendah (UHPSFC), kapiler, dan nano-UHPLC.</p>

<details>
<summary><h3>A. Prinsip UHPSFC: CO2 superkritis berviskositas gas dan difusivitas tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa $\mathrm{CO_2}$ superkritis memungkinkan laju alir $3\text{–}5\times$ lebih cepat dari UHPLC pada tekanan jauh lebih rendah.</p>
<h4>Poin bahasan</h4>
<p>Fluida superkritis $\mathrm{CO_2}$ (di atas titik kritis $31{,}1\,^\circ\mathrm{C}$ dan $73{,}8\,\mathrm{bar}$) memiliki densitas pelarut mirip cairan tetapi viskositas sangat rendah mirip gas ($\sim 0{,}05\text{–}0{,}08\,\mathrm{cP}$) dan koefisien difusi $3\text{–}10\times$ lebih tinggi dari cairan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Akibat viskositas ultra-rendah dan difusi tinggi, kurva van Deemter UHPSFC tetap sangat datar bahkan pada laju alir $2\text{–}4\,\mathrm{mL/min}$ pada kolom partikel sub-$2\,\mu\mathrm{m}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jaga tekanan balik sistem di atas titik kritis menggunakan <em>Automated Back-Pressure Regulator</em> (ABPR, tipikal $100\text{–}150\,\mathrm{bar}$) agar $\mathrm{CO_2}$ tetap satu fasa homogen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dibandingkan fase terbalik UHPLC ($\eta \approx 0{,}8\,\mathrm{cP}$), viskositas UHPSFC ($\eta \approx 0{,}08\,\mathrm{cP}$) sekitar $10\times$ lebih rendah sehingga memungkinkan kecepatan linear $3\text{–}5\times$ lebih cepat tanpa melewati $400\,\mathrm{bar}$. Latihan: sebutkan syarat suhu dan tekanan minimum agar $\mathrm{CO_2}$ murni berada pada kondisi superkritis.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada prinsip dasar kecepatan UHPSFC sebagai pelengkap UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Memberikan kontras langsung terhadap keunggulan kimia hijau pada Bab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan tekanan hilir kolom turun di bawah $74\,\mathrm{bar}$ sehingga $\mathrm{CO_2}$ mengembang menjadi gas dan memecah stabilitas pemisahan.</p>
</details>

<details>
<summary><h3>B. Peran ko-pelarut (modifier) dan aditif pada UHPSFC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengatur kekuatan eluen $\mathrm{CO_2}$ yang bersifat non-polar menggunakan metanol dan aditif asam/basa.</p>
<h4>Poin bahasan</h4>
<p>$\mathrm{CO_2}$ murni memiliki polaritas setara heksana/pentana sehingga sulit mengelusi molekul polar. Penambahan ko-pelarut organik (modifier, paling umum metanol $5\text{–}40\%$) bersama sedikit aditif (amonia, asam format, atau amonium format $10\,\mathrm{mM}$) memperluas jendela pemisahan hingga molekul polar dan basa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aditif polar berfungsi menutupi situs silanol aktif sekaligus membantu ionisasi ketika UHPSFC dipasangkan dengan MS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan gradien modifier bertahap ($2\text{–}40\%$ metanol) dengan sedikit air ($1\text{–}5\%$) bila analit sangat polar masih tertahan kuat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada laju alir total $2{,}0\,\mathrm{mL/min}$ dengan gradien modifier $5\%$ hingga $35\%$ metanol, konsumsi pelarut organik murni hanya $0{,}1\text{–}0{,}7\,\mathrm{mL/min}$ sementara sisanya berupa $\mathrm{CO_2}$ daur ulang yang murah dan ramah lingkungan. Latihan: hitung total volume metanol yang digunakan selama pemisahan $3\,\mathrm{min}$ pada rata-rata modifier $20\%$ dan laju alir $2{,}0\,\mathrm{mL/min}$.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup optimasi modifier UHPSFC modern. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Memperluas cakupan pemisahan obat kiral dan lipid non-polar (Bab 15).</p>
<h4>Kesalahan umum</h4>
<p>Menyuntikkan analit sangat polar pada $\mathrm{CO_2}$ murni tanpa modifier sehingga puncak tidak pernah keluar dari kolom.</p>
</details>

<details>
<summary><h3>C. Keunggulan pemisahan kiral ultra-cepat pada UHPSFC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa UHPSFC menjadi standar emas pemisahan enansiomer farmasi berkecepatan tinggi.</p>
<h4>Poin bahasan</h4>
<p>Analisis kiral dengan HPLC fase normal membutuhkan waktu $15\text{–}40\,\mathrm{menit}$ dan menghabiskan banyak heksana beracun. UHPSFC dengan kolom kiral polisakarida sub-$2\,\mu\mathrm{m}$ atau $3\,\mu\mathrm{m}$ memisahkan enansiomer dalam waktu $2\text{–}5\,\mathrm{menit}$ dengan efisiensi puncak jauh lebih tajam.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemisahan kiral UHPSFC sering mencapai resolusi $R_s > 2{,}0$ dalam waktu kurang dari $3\,\mathrm{menit}$ dengan penghematan pelarut organik di atas $80\%$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan skrining otomatis 4–6 kolom kiral polisakarida bergradien $\mathrm{CO_2}$/metanol saat mencari pemisahan enansiomer baru di industri farmasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pemisahan enansiomer rasemat memerlukan $25\,\mathrm{min}$ pada HPLC heksana/isopropanol namun hanya $2{,}5\,\mathrm{min}$ pada UHPSFC, throughput skrining kiral meningkat $10\times$. Latihan: sebutkan satu keunggulan lingkungan mengganti fase gerak heksana dengan $\mathrm{CO_2}$ superkritis.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pemisahan kiral cepat di industri farmasi. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi aplikasi farmasi QC pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pengaruh suhu kolom dan tekanan ABPR terhadap selektivitas enansiomer pada UHPSFC.</p>
</details>

<details>
<summary><h3>D. Nano-UHPLC dan kapiler-UHPLC untuk sensitivitas ekstrem bervolume mikro</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung peningkatan sensitivitas detektor ESI saat diameter kolom diperkecil ke skala mikrometer.</p>
<h4>Poin bahasan</h4>
<p>Pada detektor sensitif konsentrasi seperti ESI-MS, penguatan sinyal teoretis berbanding terbalik dengan kuadrat diameter dalam kolom. Menurunkan ID dari $2{,}1\,\mathrm{mm}$ menjadi $75\,\mu\mathrm{m}$ (nano-UHPLC) secara drastis meningkatkan kepekaan hingga ratusan kali lipat pada sampel proteomik terbatas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor penguatan konsentrasi puncak ideal: $G = \left(\frac{d_{c1}}{d_{c2}}\right)^2$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan volume ekstra-kolom ditekan ke tingkat nanoliter menggunakan kolom trap (trap-and-elute) dan tubing silika lebur $20\text{–}50\,\mu\mathrm{m}$ ID.</p>
<h4>Contoh &amp; latihan</h4>
<p>Beralih dari kolom $2{,}1\,\mathrm{mm}$ ke $75\,\mu\mathrm{m}$ ($0{,}075\,\mathrm{mm}$) memberi faktor penguatan konsentrasi teoritis $(2{,}1/0{,}075)^2 = 784\times$ pada laju alir sekitar $250\text{–}300\,\mathrm{nL/min}$. Latihan: hitung rasio penguatan sensitivitas teoritis saat berpindah dari kolom $2{,}1\,\mathrm{mm}$ ke kapiler $300\,\mu\mathrm{m}$ ($0{,}30\,\mathrm{mm}$).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada skala miniaturisasi aliran UHPLC untuk proteomik (Bab 12). Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori nanoESI di Buku 03 dengan pemisahan ultra-cepat.</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan ketahanan sumbatan nano-UHPLC sama dengan kolom $2{,}1\,\mathrm{mm}$ sehingga tidak melakukan sentrifugasi dan desalting sampel sebelum injeksi.</p>
</details>

<details>
<summary><h3>E. Kromatografi mikrofluidik (chip-LC) dan integrasi antarmuka MS</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai kemudahan plug-and-play dan reduksi volume mati pada cip mikrofluidik.</p>
<h4>Poin bahasan</h4>
<p>Teknologi chip-LC mengintegrasikan loop sampel, katup pengalih, kolom trap, kolom pemisah, dan ujung emitter nanoESI ke dalam satu lempeng polimer/keramik tunggal. Ini nyaris meniadakan seluruh konektor dan tubing penghubung berisiko kebocoran.</p>
<h4>Definisi &amp; notasi</h4>
<p>Volume ekstra-kolom cip mikrofluidik dapat ditekan hingga kisaran puluhan nanoliter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan sistem chip-LC untuk alur kerja proteomik berulangan tinggi atau skrining sampel mikro-volume yang menuntut konsistensi retensi tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghilangkan 4 sambungan kapiler dan $20\,\mathrm{cm}$ tubing pada sistem nano-LC konvensional dengan satu modul cip memangkas risiko kebocoran tekanan $1000\,\mathrm{bar}$ sekaligus menurunkan keterlambatan gradien dari belasan menit menjadi $<2\,\mathrm{min}$. Latihan: sebutkan satu kekurangan biaya atau fleksibilitas teknologi chip-LC dibandingkan kolom terpisah.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup konsep miniaturisasi terpadu dalam kromatografi ultra-cepat. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Terkait dengan penghapusan volume ekstra-kolom di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira seluruh kolom chip-LC dapat dibersihkan ulang secara mekanik atau diganti frit-nya saat tersumbat.</p>
</details>

<details>
<summary><h3>F. Pemilihan strategis: RP-UHPLC vs HILIC vs UHPSFC vs nano-UHPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun matriks keputusan cepat berdasarkan sifat polaritas, ketersediaan sampel, dan kebutuhan kecepatan.</p>
<h4>Poin bahasan</h4>
<p>Keempat platform memiliki keunggulan khusus: RP-UHPLC untuk mayoritas molekul kecil hingga sedang; HILIC-UHPLC untuk senyawa sangat polar/ionik; UHPSFC untuk lipid non-polar, isomer, dan kiral cepat; nano-UHPLC untuk proteomik berjumlah sampel sangat kecil (nanogram).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan platform paling tepat ditentukan oleh irisan antara $\log P$ analit, ukuran molekul, massa sampel yang tersedia, dan batas throughput.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi ketersediaan instrumen dan keahlian operator bersama matriks keputusan sebelum merancang metode baru di laboratorium.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk analisis $100\,\mathrm{pg}$ digesti protein sel tunggal, nano-UHPLC-MS wajib dipilih; sedangkan untuk skrining cepat 500 sampel enansiomer obat skala mg, UHPSFC unggul mutlak. Latihan: pilih platform paling tepat dari keempat opsi tersebut untuk analisis (a) asam amino bebas plasma dan (b) campuran rasemat ibuprofen.</p>
<h4>Batas Cakupan</h4>
<p>Menutup bahasan teknologi pemisahan sebelum memasuki bab aplikasi (Bab 12–16). Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menjadi ringkasan strategis bagi perancangan eksperimen pada Bab 12–17.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan satu mode pemisahan favorit untuk seluruh kelas senyawa tanpa mempertimbangkan efisiensi dan konsumsi pelarut.</p>
</details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi UHPLC dalam Proteomik dan Analisis Biofarmasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penerapan UHPLC berkapasitas puncak tinggi pada pemetaan peptida, protein utuh, dan karakterisasi antibodi monoklonal.</p>

<details>
<summary><h3>A. Pemetaan peptida (peptide mapping) antibodi monoklonal dengan UHPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan kolom panjang sub-2 mikrometer dan gradien landai untuk memisahkan puluhan hingga ratusan peptida triptik.</p>
<h4>Poin bahasan</h4>
<p>Karakterisasi biofarmasi seperti antibodi monoklonal (mAb, $150\,\mathrm{kDa}$) menuntut pemisahan peptida hasil digesti tripsin untuk mendeteksi modifikasi kritis (oksidasi Met, deamidasi Asn, glikosilasi). Kapasitas puncak tinggi UHPLC mampu memisahkan varian yang hanya berbeda satu residu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan peptida umumnya memakai kolom $2{,}1 \times 150\,\mathrm{mm}$ ($1{,}7\,\mu\mathrm{m}$, pori $130\text{–}300\,\mathrm{\AA}$) pada suhu $50\text{–}60\,^\circ\mathrm{C}$ dengan gradien $30\text{–}60\,\mathrm{min}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan asam format $0{,}1\%$ (untuk UHPLC-MS) atau DFA/TFA sangat rendah ($0{,}02\text{–}0{,}05\%$) bila bentuk puncak UV lebih diprioritaskan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah antibodi mAb menghasilkan sekitar $50\text{–}70$ peptida triptik unik. Dengan kapasitas puncak $n_c = 350$ pada gradien $45\,\mathrm{min}$, peluang pemisahan dasar mayoritas peptida meningkat tajam dibanding HPLC tradisional ($n_c \approx 150$). Latihan: hitung kapasitas puncak bila lebar puncak peptida rata-rata $w_{4\sigma} = 7{,}5\,\mathrm{s}$ sepanjang gradien $45\,\mathrm{min}$ ($2700\,\mathrm{s}$).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemisahan UHPLC peptida biofarmasi; rincian interpretasi MS/MS b/y diulas di Buku 03. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep kapasitas puncak (Bab 2.E) dan pori lebar (Bab 3.D).</p>
<h4>Kesalahan umum</h4>
<p>Memakai gradien ultra-cepat $3\,\mathrm{min}$ untuk pemetaan peptida antibodi utuh sehingga puluhan peptida modifikasi kritis ko-elusi.</p>
</details>

<details>
<summary><h3>B. Proteomik bottom-up throughput tinggi pada laju alir mikro dan nano</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyeimbangkan cakupan kedalaman proteom dengan jumlah sampel harian pada studi klinis besar.</p>
<h4>Poin bahasan</h4>
<p>Tren proteomik modern bergeser dari gradien nano-LC sangat lambat ($2\text{–}4\,\mathrm{jam/sampel}$) menuju metode mikro-flow/nano-UHPLC cepat ($15\text{–}45\,\mathrm{min/sampel}$) untuk kohort pasien ratusan hingga ribuan sampel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengurangan waktu lari dari $120\,\mathrm{min}$ menjadi $30\,\mathrm{min}$ meningkatkan kapasitas instrumen dari $12$ menjadi $48$ sampel/hari ($4\times$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Padukan UHPLC cepat dengan mode akuisisi DIA (Data-Independent Acquisition) di MS agar kedalaman kuantifikasi tetap terjaga meski puncak sangat sempit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk studi klinis berisi $480$ sampel plasma, laju $12$ sampel/hari membutuhkan $40$ hari instrumen terus menerus, sedangkan metode UHPLC $30\,\mathrm{min}$ ($48$ sampel/hari) menuntaskannya dalam $10$ hari kerja. Latihan: sebutkan satu keunggulan stabilitas operasional mikro-flow UHPLC ($50\,\mu\mathrm{L/min}$) dibandingkan nano-LC ($300\,\mathrm{nL/min}$).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada strategi throughput pemisahan UHPLC proteomik. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi akuisisi MS DIA di Buku 03.</p>
<h4>Kesalahan umum</h4>
<p>Mengorbankan pembersihan sampel dan trap column saat mempercepat siklus proteomik sehingga ujung emitter tersumbat di tengah kohort.</p>
</details>

<details>
<summary><h3>C. Pemisahan protein utuh (top-down dan subunit mAb) berpori 300–1000 Å</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengoptimalkan fase diam C4/difenil berpori lebar dan suhu tinggi untuk menghindari penempelan protein.</p>
<h4>Poin bahasan</h4>
<p>Protein besar dan subunit antibodi (rantai ringan $25\,\mathrm{kDa}$, rantai berat $50\,\mathrm{kDa}$) memiliki difusi lambat dan mudah teradsorpsi tak terbalikkan pada fase diam C18 berpori sempit. Kolom C4 atau difenil berpori $300\text{–}1000\,\mathrm{\AA}$ bersuhu $65\text{–}80\,^\circ\mathrm{C}$ memberi pemulihan dan ketajaman puncak jauh lebih baik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan laju alir moderat ($0{,}2\text{–}0{,}4\,\mathrm{mL/min}$ pada $2{,}1\,\mathrm{mm}$ ID) karena koefisien difusi protein sangat rendah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tambahkan sedikit asam format/asetat atau DFA untuk menjaga pelarutan protein serta jalankan injeksi blangko pencuci setelah puncak protein pekat guna mencegah carryover.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pemisahan subunit antibodi pasca-reduksi DTT, suhu $75\,^\circ\mathrm{C}$ menurunkan viskositas sekaligus mempercepat difusi sehingga puncak rantai ringan dan berat terpisah tajam dalam $<10\,\mathrm{min}$. Latihan: sebutkan alasan mengapa fase diam C4 atau difenil sering lebih disukai dari C18 untuk protein utuh hidrofobik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada RP-UHPLC protein utuh; metode dekonvolusi ESI-MS dibahas di Buku 03. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip suhu tinggi (Bab 7) dan ukuran pori (Bab 3.D).</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan protein utuh pada suhu ruang ($25\,^\circ\mathrm{C}$) sehingga puncak membentuk ekor panjang akibat efek adsorpsi multi-situs.</p>
</details>

<details>
<summary><h3>D. SEC-UHPLC untuk agregat protein dan HMWP dalam biofarmasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan partikel sub-2 mikrometer berpori presisi untuk mempercepat analisis agregat antibodi.</p>
<h4>Poin bahasan</h4>
<p>Pembentukan agregat berat molekul tinggi (HMWP) memengaruhi keamanan dan imunogenisitas obat protein. Kolom eksklusi ukuran (SEC) UHPLC ($1{,}7\,\mu\mathrm{m}$) memangkas waktu pemisahan dari $25\text{–}35\,\mathrm{min}$ (SEC konvensional) menjadi hanya $5\text{–}10\,\mathrm{min}$ dengan resolusi dimer-monomer lebih baik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mekanisme SEC murni memisahkan berdasarkan ukuran hidrodinamik tanpa interaksi hidrofobik/ionik dengan fase diam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan buffer berkekuatan ion cukup tinggi (mis. fosfat atau amonium asetat $100\text{–}200\,\mathrm{mM}$ dengan aditif KCl/NaCl bila detektor UV) untuk menekan interaksi elektrostatik sekunder protein terhadap silika.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bila pemisahan dimer-monomer mAb membutuhkan $30\,\mathrm{min}$ pada kolom SEC $5\,\mu\mathrm{m}$ ($7{,}8 \times 300\,\mathrm{mm}$), penggunaan kolom SEC-UHPLC $1{,}7\,\mu\mathrm{m}$ ($4{,}6 \times 150\,\mathrm{mm}$) menyelesaikannya dalam $6\,\mathrm{min}$ ($5\times$ lebih cepat) dengan konsumsi sampel jauh lebih kecil. Latihan: sebutkan mengapa detektor UV ($280\,\mathrm{nm}$) lebih lazim digunakan pada SEC garam tinggi dibandingkan MS langsung.</p>
<h4>Batas Cakupan</h4>
<p>Membahas peran cepat SEC-UHPLC pada pengendalian mutu biofarmasi. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi opsi biofarmasi QC pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan laju alir SEC melewati batas optimal atau menggunakan pipa berdiameter lebar sehingga resolusi dimer dan monomer menyatu.</p>
</details>

<details>
<summary><h3>E. IEX-UHPLC untuk varian muatan (charge variants) antibodi monoklonal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan varian asam dan basa antibodi akibat deamidasi atau pemotongan lisin ujung-C.</p>
<h4>Poin bahasan</h4>
<p>Varian muatan merupakan atribut mutu kritis (CQA) dalam industri biofarmasi. Kolom penukar ion non-pori atau berpori sangat halus skala UHPLC memungkinkan pemisahan cepat profil varian asam, puncak utama, dan varian basa mAb dengan ketahanan tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Elusi dapat dilakukan dengan gradien garam (NaCl) atau gradien pH linier (buffer volatil untuk antarmuka MS).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pantau konsistensi rasio luas puncak varian asam : utama : basa terhadap standar acuan pada setiap batch produksi biofarmasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika suatu antibodi memiliki $18\%$ varian asam, $72\%$ puncak utama, dan $10\%$ varian basa, pergeseran ke $26\%$ varian asam dapat menandakan terjadinya deamidasi selama penyimpanan obat. Latihan: sebutkan jenis perubahan kimia pasca-translasi yang paling umum menggeser puncak protein ke wilayah asam.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aplikasi cepat IEX-UHPLC pada varian muatan protein. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan fleksibilitas UHPLC di luar mode fase terbalik.</p>
<h4>Kesalahan umum</h4>
<p>Memakai gradien garam terlalu curam sehingga seluruh varian asam dan basa menumpuk di bahu puncak utama.</p>
</details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi UHPLC dalam Metabolomik dan Lipidomik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pemisahan ultra-cepat untuk molekul kecil polar dan hidrofobik dalam matriks biologis kompleks menggunakan RPLC, HILIC, dan UHPLC-HRMS.</p>

<details>
<summary><h3>A. Profil metabolit global (untargeted metabolomics) dengan UHPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang metode UHPLC berkapasitas puncak tinggi untuk menjangkau ratusan hingga ribuan fitur metabolit.</p>
<h4>Poin bahasan</h4>
<p>Metabolomik tak-tertarget menuntut cakupan kimiawi yang sangat luas dari asam amino polar hingga asam lemak non-polar. Penggunaan kolom C18 sub-2 µm berkapasitas puncak tinggi dalam gradien teroptimasi $10\text{–}15\,\mathrm{menit}$ memaksimalkan resolusi isomer sekaligus meminimalkan supresi ion pada detektor HRMS.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas puncak gradien: $n_c = 1 + \frac{t_g}{w_b}$ dengan $w_b$ lebar dasar puncak rata-rata ($4\sigma$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sisipkan sampel <em>pooled QC</em> secara berkala (setiap $8\text{–}10$ injeksi) untuk memantau pergeseran waktu retensi dan drift intensitas sinyal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika gradien $12\,\mathrm{menit}$ ($720\,\mathrm{s}$) menghasilkan lebar dasar puncak rata-rata $3{,}0\,\mathrm{s}$, kapasitas puncaknya adalah $n_c = 1 + 720/3{,}0 = 241$. Latihan: hitung $n_c$ bila lebar puncak dipangkas menjadi $2{,}0\,\mathrm{s}$ pada durasi gradien yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada optimasi pemisahan metabolomik UHPLC; pengolahan sinyal HRMS dibahas di Buku 04. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi aplikasi proteomik pada Bab 11 dan 12.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan sampel klinis tanpa <em>blank</em> ekstraksi dan <em>pooled QC</em> sehingga artefak kontaminasi pelarut dianggap sebagai biomarker.</p>
</details>

<details>
<summary><h3>B. Strategi komplementer HILIC-UHPLC dalam metabolomik polar dan efek garam urin</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memadukan cakupan fitur polar HILIC bersama RPLC dan menangani gangguan garam fisiologis matriks urin.</p>
<h4>Poin bahasan</h4>
<p>Dalam studi metabolomik global, menggabungkan RPLC dan HILIC-UHPLC mampu memperluas cakupan metabolit polar unik (gula terfosforilasi, kolin, asam amino, nukleotida) yang luput dari kolom C18. Berbeda dengan plasma terdeproteinisasi, sampel urin mengandung garam anorganik tinggi (NaCl, fosfat, kalium) yang dapat menggeser waktu retensi ($\Delta t_R$) dan menekan ionisasi ESI pada mode HILIC bila tidak dikompensasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio perluasan cakupan fitur: $\Delta F_{\mathrm{unik}} = \frac{N_{\mathrm{HILIC\,unik}}}{N_{\mathrm{RPLC}} + N_{\mathrm{HILIC\,unik}}} \times 100\%$; prinsip dasar mekanisme retensi, fase diam, dan pelarut injeksi HILIC dirujuk ke Bab 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan pengenceran urin (<em>dilute-and-shoot</em>) terstandar menggunakan asetonitril dingin bersama buffer amonium format stabil, serta normalisasi konsentrasi metabolit urin memakai kreatinin atau osmolalitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Suatu panel metabolomik urin menghasilkan $640$ fitur unik di RPLC dan $360$ fitur polar tambahan di HILIC, sehingga kontribusi unik HILIC adalah $360 / (640 + 360) \times 100\% = 36\%$ dari total cakupan studi. Latihan: mengapa fluktuasi kadar garam antar sampel urin dapat memicu pergeseran $t_R$ lebih besar pada HILIC dibanding RPLC?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada integrasi metabolomik komplementer dan kendali matriks urin; mekanisme retensi, pemilihan fase diam, dan aturan pelarut injeksi HILIC dibahas tuntas pada Bab 10. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi strategi RPLC metabolomik pada Bab 13.A dan menerapkan prinsip dasar HILIC dari Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan data RPLC dan HILIC tanpa membuang duplikasi fitur metabolit semi-polar sehingga hasil statistik multivariat menjadi bias.</p>
</details>

<details>
<summary><h3>C. Pemisahan lipidomik: pemisahan kelas dan isomer spesies lipid</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih kolom C18/C30 atau HILIC untuk mengurai fosfolipid, trigliserida, dan seramida.</p>
<h4>Poin bahasan</h4>
<p>Lipidomik menghadapi ribuan spesies molekuler dengan rentang polaritas dan kejenuhan rantai asil yang sangat rapat. Kolom C18 sub-2 µm atau <em>core-shell</em> dengan gradien isopropanol/asetonitril/air (buffer amonium format) memisahkan spesies berdasarkan panjang rantai dan jumlah ikatan rangkap, sedangkan HILIC memisahkan berdasarkan kelas gugus kepala.</p>
<h4>Definisi &amp; notasi</h4>
<p>Angka karbon ekuivalen (<em>equivalent carbon number</em>): $\mathrm{ECN} = \mathrm{CN} - 2\,\mathrm{DB}$, dengan $\mathrm{CN}$ jumlah karbon asil dan $\mathrm{DB}$ jumlah ikatan rangkap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan suhu kolom terkendali ($45\text{–}60\,^\circ\mathrm{C}$) saat memakai isopropanol agar viskositas tinggi tidak melampaui batas tekanan pompa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua trigliserida, $\mathrm{TG}(54{:}3)$ dan $\mathrm{TG}(52{:}2)$, memiliki nilai $\mathrm{ECN} = 54 - 2(3) = 48$ dan $\mathrm{ECN} = 52 - 2(2) = 48$. Karena sama-sama 48, keduanya cenderung ko-elusi pada RPLC standar. Latihan: hitung nilai $\mathrm{ECN}$ untuk $\mathrm{TG}(50{:}1)$ dan perkirakan urutan elusinya terhadap $\mathrm{ECN}=48$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada strategi pemisahan UHPLC untuk lipidomik; analisis kuantitatif HPLC umum dibahas di Buku 02. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan pengurangan viskositas suhu tinggi dari Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai fase gerak asetonitril tanpa isopropanol saat memisahkan trigliserida rantai panjang sehingga lipid mengendap di dalam kolom.</p>
</details>

<details>
<summary><h3>D. Preparasi sampel cepat dan penghilangan fosfolipid matriks</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menekan efek matriks dan memperpanjang umur kolom sub-2 µm dari sampel plasma dan serum.</p>
<h4>Poin bahasan</h4>
<p>Residu protein dan fosfolipid darah cepat menyumbat frit $0{,}2\,\mu\mathrm{m}$ kolom UHPLC serta menyebabkan supresi ion jangka panjang. Protokol <em>protein precipitation</em> (PPT) dengan asetonitril dingin diikuti pelat filtrasi <em>phospholipid-removal</em> (SLE atau SPE mikro) menjaga kebersihan sampel tanpa memperlambat alur <em>high-throughput</em>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor matriks (<em>matrix factor</em>): $\mathrm{MF} = \frac{A_{\text{pasca-ekstraksi}}}{A_{\text{larutan murni}}} \times 100\%$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan sentrifugasi kecepatan tinggi ($\ge 14.000\,\mathrm{g}$, $10\,\mathrm{menit}$) sebelum memindahkan supernatan ke vial atau <em>96-well plate</em>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika luas puncak metabolit dalam standar murni adalah $420.000$ dan dalam matriks plasma pasca-ekstraksi adalah $315.000$, maka $\mathrm{MF} = (315.000 / 420.000) \times 100\% = 75\%$ (supresi ion $25\%$). Latihan: sebutkan manfaat utama penggunaan <em>internal standard</em> berlabel isotop stabil terhadap efek matriks.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada perlindungan kolom sub-2 µm pada sampel biologis metabolomik. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Terkait erat dengan pencegahan penyumbatan frit pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Melewatkan langkah filtrasi atau sentrifugasi menyeluruh pada sampel plasma sehingga tekanan balik kolom melonjak dalam 50 injeksi.</p>
</details>

<details>
<summary><h3>E. Kompensasi pergeseran waktu retensi dan stabilitas deret injeksi panjang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga keakuratan pelurusan puncak (<em>peak alignment</em>) pada ratusan sampel klinis.</p>
<h4>Poin bahasan</h4>
<p>Dalam studi kohort metabolomik ratusan sampel, sedikit penuaan kolom atau perubahan pH buffer memicu pergeseran waktu retensi ($\Delta t_R$). Stabilisasi kolom awal (<em>conditioning</em>) dengan $10\text{–}20$ injeksi matriks <em>QC</em>, suhu oven yang ketat, serta kalibrasi waktu retensi berbasis <em>internal standard</em> menjaga presisi antar-<em>batch</em>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas toleransi <em>RSD</em> waktu retensi pada studi metabolomik yang baik umumnya $\mathrm{RSD}_{t_R} \le 1{,}0\%$ dan $\mathrm{RSD}_{\text{luas}} \le 15\text{–}20\%$ untuk sampel <em>pooled QC</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Acak urutan injeksi sampel biologis antar kelompok studi agar <em>drift</em> instrumen tidak bias terhadap kelompok kontrol atau perlakuan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 120 injeksi <em>batch</em> plasma, 12 injeksi <em>pooled QC</em> menunjukkan $t_R$ rata-rata $4{,}52\,\mathrm{menit}$ dengan simpangan baku $0{,}018\,\mathrm{menit}$, sehingga $\mathrm{RSD} = (0{,}018 / 4{,}52) \times 100\% = 0{,}40\%$ (memenuhi kriteria). Latihan: mengapa urutan sampel tidak boleh dikelompokkan seluruh kontrol lalu seluruh pasien?</p>
<h4>Batas Cakupan</h4>
<p>Mencakup kendali mutu deret panjang UHPLC metabolomik. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan stabilitas deret dengan topik otomasi di Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menyuntikkan sampel kontrol terlebih dahulu lalu sampel sakit sehingga variasi penurunan respons detektor disalahartikan sebagai perbedaan biologis.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Analisis High-Throughput (HT-UHPLC), Otomasi, dan Skrining Cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi memaksimalkan jumlah sampel per hari menggunakan kolom pendek, injeksi bertumpang tindih, dan sistem autosampler berkecepatan tinggi.</p>

<details>
<summary><h3>A. Arsitektur analisis ultra-cepat di bawah 1–2 menit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan kolom pendek berpartikel halus dan gradien curam untuk skrining ribuan sampel.</p>
<h4>Poin bahasan</h4>
<p>Kolom $2{,}1 \times 30\,\mathrm{mm}$ atau $2{,}1 \times 50\,\mathrm{mm}$ berisi partikel sub-2 µm memungkinkan waktu siklus total di bawah $60\text{–}90\,\mathrm{detik}$ per sampel. Tantangan utamanya berpindah dari waktu pemisahan ke kecepatan mekanik autosampler, waktu re-ekuilibrasi kolom, serta laju akuisisi data detektor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu siklus total: $t_{\mathrm{siklus}} = t_{\mathrm{injeksi}} + t_{\mathrm{elusi}} + t_{\mathrm{re\text{-}ekuilibrasi}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kontribusi <em>overhead</em> autosampler karena penghematan $10\,\mathrm{detik}$ waktu injeksi sangat besar pada skala $1.000$ sampel per hari.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $t_{\mathrm{elusi}} = 45\,\mathrm{s}$, $t_{\mathrm{re\text{-}ekuilibrasi}} = 15\,\mathrm{s}$, dan $t_{\mathrm{injeksi}} = 12\,\mathrm{s}$, maka $t_{\mathrm{siklus}} = 72\,\mathrm{s}$ atau $50$ sampel per jam ($1.200$ sampel per 24 jam). Latihan: berapa sampel per 24 jam bila $t_{\mathrm{injeksi}}$ turun menjadi $6\,\mathrm{s}$ dan parameter lain tetap?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada analisis ultra-cepat skala UHPLC; tidak membahas HPLC konvensional (Buku 02). Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Terkait langsung dengan pengurangan volume ekstra-kolom pada Bab 2 dan 4.</p>
<h4>Kesalahan umum</h4>
<p>Memperpendek waktu gradien menjadi $30\,\mathrm{detik}$ tetapi membiarkan pengaturan <em>wash cycle</em> autosampler $45\,\mathrm{detik}$ sehingga produktivitas tetap rendah.</p>
</details>

<details>
<summary><h3>B. Minimasi waktu re-ekuilibrasi kolom dan gradien balistik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memangkas jeda antar-injeksi tanpa menurunkan reprodusibilitas waktu retensi puncak awal.</p>
<h4>Poin bahasan</h4>
<p>Pada metode gradien cepat, kolom biasanya memerlukan $3\text{–}5$ volume kolom ($V_m$) fase gerak awal untuk kembali ke kesetimbangan adsorpsi. Penggunaan volume mati sistem ($V_D$) yang kecil serta pompa berkecepatan tinggi memungkinkan re-ekuilibrasi tuntas hanya dalam $15\text{–}25\,\mathrm{detik}$ pada laju alir tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu pembilasan <em>dwell</em>: $t_D = V_D / F$, dan waktu ekuilibrasi kolom: $t_{\mathrm{eq}} = \frac{n \cdot V_m}{F}$ (umumnya $n = 3\text{–}5$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan <em>flush</em> gradien kembali ke kondisi awal yang curam sambil tetap memastikan tekanan balik tidak melebihi batas pompa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kolom $2{,}1 \times 30\,\mathrm{mm}$ memiliki $V_m \approx 0{,}065\,\mathrm{mL}$ dan sistem UHPLC memiliki $V_D = 0{,}10\,\mathrm{mL}$. Pada laju alir $0{,}8\,\mathrm{mL/min}$, $4$ volume kolom butuh $0{,}26 / 0{,}8 = 0{,}325\,\mathrm{min} = 19{,}5\,\mathrm{s}$. Latihan: hitung $t_D$ sistem tersebut pada laju alir $0{,}8\,\mathrm{mL/min}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada efisiensi re-ekuilibrasi UHPLC cepat. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi konsep <em>dwell volume</em> pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Memulai injeksi berikutnya saat komposisi awal belum mencapai kepala kolom sehingga puncak polar bergeser maju secara tidak stabil.</p>
</details>

<details>
<summary><h3>C. Otomasi autosampler, format 96/384-well plate, dan overlapped injection</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Meningkatkan <em>throughput</em> laboratorium melalui injeksi bertumpang tindih dan penanganan pelat mikro.</p>
<h4>Poin bahasan</h4>
<p>Autosampler modern UHPLC mendukung penarikan sampel berikutnya (<em>overlapped injection</em>) sementara sampel sebelumnya masih dielusi di kolom. Penggabungan dengan <em>96-well</em> atau <em>384-well plate</em>, pemindai kode batang, dan perangkat lunak penjadwalan menghilangkan kemacetan operasional pada skrining obat maupun uji klinis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan waktu per hari dengan <em>overlapped injection</em>: $\Delta T = N_{\mathrm{sampel}} \times t_{\mathrm{persiapan\,sampel}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi laju <em>carryover</em> menggunakan injeksi <em>blank</em> tepat setelah standar konsentrasi tertinggi (<em>ULOQ</em>) ketika mengaktifkan <em>overlapped injection</em>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $384$ sampel dalam satu pelat, penghematan <em>overhead</em> injeksi sebesar $14\,\mathrm{s}$ per sampel menghemat $384 \times 14 = 5.376\,\mathrm{s} = 89{,}6\,\mathrm{menit}$ (hampir $1{,}5\,\mathrm{jam}$) per pelat. Latihan: sebutkan risiko utama bila siklus cuci jarum dipotong terlalu pendek demi kecepatan.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada otomasi mekanik HT-UHPLC modern. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Mendukung kelancaran analisis deret panjang metabolomik (Bab 13.E).</p>
<h4>Kesalahan umum</h4>
<p>Menonaktifkan pencucian eksternal jarum injeksi sehingga terjadi <em>carryover</em> antar sumur pelat mikro.</p>
</details>

<details>
<summary><h3>D. Dual-column multiplexing dan parallel UHPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggandakan kapasitas instrumen dengan menjalankan dua kolom bergantian pada satu detektor.</p>
<h4>Poin bahasan</h4>
<p>Sistem <em>dual-column multiplexing</em> menggunakan katup pengalih (<em>switching valve</em>) bertekanan tinggi untuk mere-ekuilibrasi Kolom B sementara Kolom A sedang mengelusikan analit menuju detektor tunggal (umumnya MS/MS). Metode ini efektif meniadakan waktu tunggu ekuilibrasi dan pencucian sehingga utilitas detektor mendekati $90\text{–}95\%$.</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor penguatan <em>throughput</em>: $G = \frac{t_{\mathrm{siklus,1\,kolom}}}{t_{\mathrm{elusi\,aktif}}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cocokkan karakteristik panjang, retensi, dan tekanan balik Kolom A dan Kolom B agar kedua jalur menghasilkan profil waktu retensi yang identik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika elusi aktif berlangsung $35\,\mathrm{s}$ sementara re-ekuilibrasi dan persiapan memakan $35\,\mathrm{s}$, sistem kolom tunggal butuh $70\,\mathrm{s}$ per sampel. Dengan dua kolom bergantian, sampel keluar setiap $35\,\mathrm{s}$ ($G = 2{,}0\times$). Latihan: sebutkan syarat kecocokan dua kolom pada sistem <em>multiplexing</em>.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup konsep <em>multiplexing</em> untuk mempercepat UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan strategi katup pengalih pada kromatografi 2D (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Memasang dua kolom dari lot berbeda yang selisih retensinya besar sehingga perangkat lunak integrasi gagal menemukan puncak di jendela waktu tetap.</p>
</details>

<details>
<summary><h3>E. Kendali kontaminasi silang (carryover) dan sinkronisasi akuisisi cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga kebersihan antar-injeksi dan kesesuaian laju pengambilan data pada analisis di bawah 1 menit.</p>
<h4>Poin bahasan</h4>
<p>Pada alur <em>high-throughput</em>, residu analit hidrofobik atau basa kuat di jarum dan katup injeksi cepat memicu kontaminasi silang (<em>carryover</em>). Selain memakai kombinasi pelarut pencuci ganda (<em>dual-solvent wash</em>: organik kuat diikuti pelarut awal lemah), pastikan laju akuisisi detektor selaras dengan aturan $15\text{–}20$ titik data per puncak (rincian konstanta waktu filter elektronik dibahas di Bab 6.A).</p>
<h4>Definisi &amp; notasi</h4>
<p>Standar bioanalisis umumnya membatasi <em>carryover</em> $\le 20\%$ dari respons <em>LLOQ</em> dan laju akuisisi minimal $f_{\mathrm{acq}} \ge \frac{20}{w_b}$ untuk puncak sangat tajam (selaras dengan Bab 6.A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan injeksi <em>blank</em> tepat setelah standar tertinggi (<em>ULOQ</em>), aktifkan siklus <em>needle wash</em> internal-eksternal, dan verifikasi sedikitnya $20$ titik data melintasi lebar dasar puncak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika respons <em>blank</em> pasca-<em>ULOQ</em> tercatat $320$ area sementara respons <em>LLOQ</em> sebesar $2.000$ area, maka <em>carryover</em> $= (320/2.000) \times 100\% = 16\%$ (memenuhi batas $\le 20\%$). Untuk puncak selebar $w_b = 0{,}6\,\mathrm{s}$, gunakan $f_{\mathrm{acq}} \ge 20/0{,}6 = 33{,}3\,\mathrm{Hz}$ (umumnya disetel $40\,\mathrm{Hz}$). Latihan: mengapa pelarut pencuci tunggal berupa air/asetonitril $90{:}10$ sering gagal menghapus <em>carryover</em> obat sangat hidrofobik?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pengendalian <em>carryover</em> dan sinkronisasi laju akuisisi pada <em>high-throughput</em>; rincian filter elektronik detektor dirujuk ke Bab 6.A. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Merujuk langsung ke prinsip laju akuisisi Bab 6.A dan menjadi syarat validasi Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memakai satu pelarut pencuci lemah pada injeksi bertumpang tindih sehingga <em>carryover</em> melampaui $20\%$ <em>LLOQ</em> pada sampel kosong.</p>
</details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi Industri Farmasi: Uji Potensi, Profil Pengotor, dan QbD</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan UHPLC pada pengendalian mutu (QC) farmasi, pemisahan cepat pengotor terkait, serta pendekatan Quality by Design (QbD).</p>

<details>
<summary><h3>A. Uji potensi (assay) dan keseragaman kandungan berkecepatan tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memangkas waktu uji rilis <em>batch</em> sediaan farmasi dengan tetap menjaga presisi dan akurasi farmakope.</p>
<h4>Poin bahasan</h4>
<p>Dalam laboratorium QC farmasi, metode uji potensi (<em>assay</em>) yang sebelumnya memakan $10\text{–}15\,\mathrm{menit}$ dapat dipersingkat menjadi $1{,}5\text{–}3\,\mathrm{menit}$ memakai UHPLC sub-2 µm. Kecepatan ini secara signifikan menurunkan konsumsi pelarut organik hingga $70\text{–}85\%$ sekaligus mempercepat peluncuran produk.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan pelarut: $\Delta V = V_{\mathrm{lama}} - V_{\mathrm{baru}}$, dengan $V = F \cdot t_{\mathrm{run}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan transfer metode dari HPLC ke UHPLC mematuhi rentang penyesuaian kompendial yang diperbolehkan (mis. USP ⟨621⟩ atau Ph. Eur. 2.2.46).</p>
<h4>Contoh &amp; latihan</h4>
<p>Metode lama pada kolom $4{,}6 \times 150\,\mathrm{mm}$ ($1{,}0\,\mathrm{mL/min}$, $12\,\mathrm{min}$) memakai $12\,\mathrm{mL}$ pelarut per injeksi. Metode UHPLC ($2{,}1 \times 50\,\mathrm{mm}$, $0{,}5\,\mathrm{mL/min}$, $2{,}5\,\mathrm{min}$) hanya memakai $1{,}25\,\mathrm{mL}$ — penghematan $89{,}6\%$. Latihan: hitung penghematan volume pelarut untuk $500$ injeksi.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada efisiensi uji potensi UHPLC farmasi; teori HPLC konvensional dibahas di Buku 02. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan aturan penskalaan geometrik dari Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mempercepat metode kompendial secara drastis tanpa re-validasi atau verifikasi penyesuaian yang diperbolehkan regulator.</p>
</details>

<details>
<summary><h3>B. Profil pengotor (impurity profiling) dan metode penunjuk stabilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan produk degradasi minor pada ambang $0{,}05\text{–}0{,}10\%$ dari puncak zat aktif utama.</p>
<h4>Poin bahasan</h4>
<p>Uji pengotor menuntut kapasitas puncak dan rasio <em>signal-to-noise</em> ($S/N$) yang sangat tinggi agar puncak degradan minor ($0{,}05\%$) terpisah bersih di dekat puncak zat aktif (API) berlebih. UHPLC meningkatkan resolusi serta tinggi puncak sehingga mendeteksi pengotor yang sebelumnya tersembunyi di bawah bahu puncak API.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase area pengotor terhadap standar atau API: $\%\,\mathrm{Pengotor} = \frac{A_i}{A_{\mathrm{total}}} \times 100\%$ (dengan faktor respons relatif/RRF bila berbeda).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan studi degradasi paksa (<em>forced degradation</em>: asam, basa, oksidasi, termal, fotolisis) untuk membuktikan selektivitas dan kemurnian spektrum puncak PDA.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah zat aktif terukur dengan luas puncak $2.500.000$ dan satu pengotor tak dikenal memiliki luas $1.750$, maka kadar relatifnya adalah $(1.750 / 2.501.750) \times 100\% = 0{,}070\%$ (melewati ambang pelaporan umum $0{,}05\%$ untuk dosis harian tinggi). Latihan: mengapa kemurnian puncak UV/PDA penting saat uji degradasi paksa?</p>
<h4>Batas Cakupan</h4>
<p>Mencakup analisis pengotor farmasi berbasis UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan validasi selektivitas di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menilai kemurnian puncak hanya dari tampilan visual simetris tanpa memeriksa spektrum PDA atau MS pada bahu depan dan belakang puncak.</p>
</details>

<details>
<summary><h3>C. Uji disolusi dan analisis cepat sampel stabilitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani ratusan titik waktu profil pelepasan obat secara cepat dan akurat.</p>
<h4>Poin bahasan</h4>
<p>Uji disolusi farmasi sering menghasilkan puluhan hingga ratusan sampel per eksperimen untuk memetakan kinetika pelepasan tablet lepas lambat. Kolom UHPLC pendek memungkinkan pembacaan satu sampel dalam $1\text{–}2\,\mathrm{menit}$ dengan detektor UV/PDA sehingga <em>turnaround time</em> laboratorium pengembangan formulasi melonjak tajam.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persentase obat terdisolusi: $\%Q = \frac{C_{\mathrm{sampel}} \cdot V_{\mathrm{media}}}{D_{\mathrm{label}}} \times 100\%$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saring media disolusi melalui membran kompatibel (mis. PTFE/nilon $0{,}22\,\mu\mathrm{m}$) dan buang beberapa mililiter filtrat pertama untuk menjenuhkan adsorpsi filter.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tablet $500\,\mathrm{mg}$ dilarutkan dalam $900\,\mathrm{mL}$ media disolusi. Pada menit ke-30, hasil UHPLC menunjukkan konsentrasi $0{,}48\,\mathrm{mg/mL}$, maka obat terdisolusi sebesar $(0{,}48 \times 900 / 500) \times 100\% = 86{,}4\%$. Latihan: mengapa filtrat pertama harus dibuang saat preparasi sampel disolusi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aplikasi kecepatan tinggi UHPLC pada uji disolusi. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan prinsip <em>throughput</em> yang sama dengan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menyuntikkan media disolusi mengandung surfaktan SLS tinggi ke kolom UHPLC tanpa pembilasan memadai sehingga umur kolom cepat menurun.</p>
</details>

<details>
<summary><h3>D. Pengembangan metode berbasis Quality by Design (AQbD) dengan UHPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun ruang operasi metode yang kokoh melalui desain eksperimen (DoE) cepat.</p>
<h4>Poin bahasan</h4>
<p>Analytical Quality by Design (AQbD) memanfaatkan pemodelan statistik multivariat (pH fase gerak, suhu kolom, waktu gradien, dan jenis pelarut organik) untuk menemukan <em>Method Operable Design Region</em> (MODR). Kecepatan analisis UHPLC memungkinkan puluhan percobaan skrining DoE dituntaskan hanya dalam satu hingga dua hari.</p>
<h4>Definisi &amp; notasi</h4>
<p>Target kinerja kritis (ATP) umumnya mencakup resolusi pasangan kritis $R_s \ge 2{,}0$ dan waktu analisis di bawah target (mis. $t_{\mathrm{run}} \le 5\,\mathrm{min}$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan perangkat lunak pemodelan retensi (mis. DryLab/Fusion) bersama eksperimen faktorial fraksional untuk memetakan peta ketahanan metode (<em>design space</em>).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah studi DoE $2^3$ ($8$ kondisi ujung + $3$ titik tengah = $11$ kondisi) membutuhkan waktu rata-rata $4\,\mathrm{menit}$ per injeksi dalam triplikat: total waktu instrumen hanya $11 \times 3 \times 4 = 132\,\mathrm{menit}$ ($2{,}2\,\mathrm{jam}$). Latihan: sebutkan 3 parameter kritis yang paling sering dimodelkan pada AQbD fase terbalik.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup penerapan praktis AQbD dengan UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Meningkatkan ketahanan metode sebelum validasi ICH Q2 di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan pendekatan <em>one-factor-at-a-time</em> (OFAT) yang mengabaikan interaksi kuat antara pH fase gerak dan suhu kolom.</p>
</details>

<details>
<summary><h3>E. Kepatuhan regulasi, integritas data, dan transfer metode antar-situs</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan catatan elektronik memenuhi standar industri farmasi (21 CFR Part 11 / ALCOA+).</p>
<h4>Poin bahasan</h4>
<p>Transfer metode UHPLC antar laboratorium QC di berbagai negara sering menghadapi perbedaan merek instrumen, volume mati sistem (<em>dwell volume</em>), dan ukuran partikel. Dokumentasi <em>audit trail</em> lengkap, pengaturan akses berjenjang, serta pengujian ekivalensi sistem secara statistik menjamin hasil uji tetap sah secara regulasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kriteria ekivalensi transfer metode biasanya mensyaratkan selisih rata-rata potensi antar-situs $|\bar{X}_1 - \bar{X}_2| \le 2{,}0\%$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lakukan verifikasi <em>dwell volume</em> pada situs penerima dan sertakan mekanisme <em>gradient delay compensation</em> bila perbedaan melampaui batas toleransi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Laboratorium pengirim memperoleh potensi rata-rata $99{,}4\%$ ($\mathrm{RSD}=0{,}5\%$) sementara laboratorium penerima memperoleh $98{,}6\%$ ($\mathrm{RSD}=0{,}7\%$). Selisih absolut $|99{,}4 - 98{,}6| = 0{,}8\%$ memenuhi batas $\le 2{,}0\%$. Latihan: apa makna akronim <em>ALCOA+</em> dalam integritas data QC?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada aspek regulasi dan transfer metode UHPLC farmasi. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan prinsip kesetaraan gradien pada Bab 8.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan operator mengubah parameter integrasi manual tanpa menyimpan alasan dan <em>audit trail</em> otomatis pada perangkat lunak kromatografi.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Lingkungan, Pangan, dan Produk Alam Berbasis UHPLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan keunggulan UHPLC dalam memisahkan kontaminan renik lingkungan, residu pestisida pangan, mikotoksin, serta senyawa bioaktif tumbuhan kompleks.</p>

<details>
<summary><h3>A. Analisis multi-residu pestisida dalam pangan dengan UHPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengurai ratusan pestisida dalam satu injeksi cepat memakai kolom sub-2 µm dan ekstraksi QuEChERS.</p>
<h4>Poin bahasan</h4>
<p>Produk pertanian mengandung ratusan residu pestisida dari kelas kimia berbeda pada konsentrasi tingkat $\mu\mathrm{g/kg}$ (ppb). Penggabungan ekstraksi cepat QuEChERS dengan UHPLC (kolom C18 sub-2 µm, gradien $8\text{–}12\,\mathrm{menit}$) memungkinkan pemisahan resolusi tinggi untuk senyawa yang tumpang tindih massa atau isomer struktural.</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor pemekatan ekstraksi: $\mathrm{EF} = \frac{m_{\mathrm{sampel}}}{V_{\mathrm{ekstrak\,akhir}}}$ (mis. $10\,\mathrm{g}$ dalam $10\,\mathrm{mL}$ setara $1\,\mathrm{g/mL}$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Validasi perolehan kembali (<em>recovery</em>) pada rentang $70\text{–}120\%$ dengan $\mathrm{RSD} \le 20\%$ sesuai pedoman keamanan pangan internasional.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sampel buah $10\,\mathrm{g}$ diekstraksi ke volume akhir $5\,\mathrm{mL}$ ($\mathrm{EF} = 2\,\mathrm{g/mL}$), batas kuantifikasi instrumen $5\,\mathrm{ng/mL}$ setara dengan LOQ matriks $5 / 2 = 2{,}5\,\mu\mathrm{g/kg}$. Latihan: sebutkan dua fungsi garam anhidrat $\mathrm{MgSO_4}$ dan $\mathrm{NaCl}$ pada tahap ekstraksi QuEChERS.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pemisahan UHPLC residu pestisida; rincian ionisasi MS/MS dibahas di Buku 04. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan teknik penekanan efek matriks serupa Bab 13.D.</p>
<h4>Kesalahan umum</h4>
<p>Menyuntikkan ekstrak asetonitril mentah kaya pigmen klorofil tanpa pembersihan d-SPE sehingga kolom UHPLC cepat jenuh.</p>
</details>

<details>
<summary><h3>B. Penentuan mikotoksin dan kontaminan proses dalam bahan pangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeteksi aflatoksin, okratoksin, dan fumonisin pada tingkat batas maksimum sangat rendah.</p>
<h4>Poin bahasan</h4>
<p>Mikotoksin beracun sering hadir berdampingan pada sereal, kopi, dan rempah-rempah dalam matriks kaya lemak dan pati. UHPLC berkecepatan tinggi meningkatkan ketajaman puncak sehingga mendongkrak rasio <em>signal-to-noise</em> ($S/N$) dan mempermudah pencapaian batas deteksi regulasi tanpa perlu derivatisasi kimia yang rumit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas deteksi perkiraan: $\mathrm{LOD} \approx \frac{3\,\sigma}{S}$ dan batas kuantifikasi: $\mathrm{LOQ} \approx \frac{10\,\sigma}{S}$, dengan $S$ kemiringan kurva kalibrasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan <em>matrix-matched calibration</em> atau <em>internal standard</em> berlabel isotop stabil untuk mengompensasi efek matriks pangan kompleks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah metode UHPLC untuk aflatoksin B1 menghasilkan simpangan baku <em>blank</em> $\sigma = 0{,}04$ dan kemiringan kalibrasi $S = 1{,}2\,\mathrm{(ng/mL)^{-1}}$. Perkiraan $\mathrm{LOD} = 3(0{,}04)/1{,}2 = 0{,}10\,\mathrm{ng/mL}$ dan $\mathrm{LOQ} = 0{,}33\,\mathrm{ng/mL}$. Latihan: mengapa analisis mikotoksin sereal sangat rentan terhadap bias <em>matrix enhancement</em> atau <em>suppression</em>?</p>
<h4>Batas Cakupan</h4>
<p>Mencakup aplikasi UHPLC kontaminan pangan. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi aspek selektivitas matriks pada Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan uji <em>blank</em> pelarut setelah ekstrak biji kopi berlemak sehingga sisa kontaminan terbawa ke analisis berikutnya.</p>
</details>

<details>
<summary><h3>C. Pemantauan polutan organik mikro (PPCPs & PFAS) dalam air lingkungan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan residu obat, hormon, dan senyawa perfluoroalkil dalam air sungai serta air limbah.</p>
<h4>Poin bahasan</h4>
<p>Kontaminan munculan (<em>emerging contaminants</em>) seperti residu antibiotik, obat anti-inflamasi, dan PFAS berada pada skala $\mathrm{ng/L}$ (ppt) di badan air. Kombinasi pemekatan <em>solid-phase extraction</em> (SPE) dengan UHPLC memisahkan isomer linier dan bercabang secara cepat dan bersih.</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor pemekatan SPE: $\mathrm{CF} = \frac{V_{\mathrm{sampel\,air}}}{V_{\mathrm{elusi\,akhir}}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk analisis PFAS, hindari komponen pipa atau vial berbahan PTFE/Teflon dan pasang kolom <em>delay</em> sebelum injektor guna memisahkan kontaminasi latar instrumen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Air sungai sebanyak $500\,\mathrm{mL}$ dipekatkan melalui SPE dan dielusi ke volume akhir $0{,}5\,\mathrm{mL}$, menghasilkan $\mathrm{CF} = 500 / 0{,}5 = 1.000\times$. Bila detektor mendeteksi $5\,\mathrm{ng/L}$ dalam ekstrak, kadar asli air sungai adalah $0{,}005\,\mathrm{ng/L}$ (5 ppq). Latihan: mengapa kolom <em>delay</em> dipasang di antara pompa dan injektor pada analisis PFAS?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aplikasi UHPLC lingkungan; detail spektrum massa dibahas di Buku 04. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan peran penting kebersihan jalur fluida dari Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan botol sampel bertutup PTFE dan segel pompa Teflon saat menguji PFAS sehingga muncul puncak hantu di setiap <em>blank</em>.</p>
</details>

<details>
<summary><h3>D. Sidik jari kimia (fingerprinting) dan standardisasi ekstrak herbal/produk alam</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengurai puluhan hingga ratusan metabolit sekunder tumbuhan seperti flavonoid, terpenoid, dan alkaloid.</p>
<h4>Poin bahasan</h4>
<p>Ekstrak tanaman obat merupakan campuran kimia sangat kompleks yang menuntut kapasitas puncak tinggi untuk membuktikan keaslian bahan baku dan konsistensi antar panen. UHPLC dengan gradien landai multi-segmen pada kolom C18 sub-2 µm ($15\text{–}25\,\mathrm{menit}$) menghasilkan <em>fingerprint</em> kromatogram kaya informasi jauh lebih cepat dibanding HPLC klasik ($60\text{–}90\,\mathrm{menit}$).</p>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien kemiripan <em>fingerprint</em> umumnya dihitung dengan korelasi Pearson atau <em>cosine similarity</em> antara vektor intensitas sampel dan standar referensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Padukan detektor UV/PDA multi-panjang gelombang (mis. $210, 254, 280, 330\,\mathrm{nm}$) untuk menangkap senyawa dari beragam kromofor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sebuah ekstrak herbal dianalisis dengan HPLC selama $75\,\mathrm{menit}$ ($1{,}0\,\mathrm{mL/min}$ = $75\,\mathrm{mL}$ pelarut), migrasi ke UHPLC ($18\,\mathrm{menit}$, $0{,}4\,\mathrm{mL/min}$ = $7{,}2\,\mathrm{mL}$) memangkas waktu $76\%$ dan pelarut $90{,}4\%$. Latihan: sebutkan keuntungan menggabungkan gradien multi-segmen saat memisahkan ekstrak flavonoid.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada aplikasi UHPLC produk alam; kemometrika klasifikasi mendalam dibahas di buku Kemometrika. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kapasitas puncak tinggi Bab 13.A dengan matriks tumbuhan.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu panjang gelombang tunggal ($254\,\mathrm{nm}$) sehingga saponin dan terpenoid non-aromatik tidak terdeteksi sama sekali.</p>
</details>

<details>
<summary><h3>E. Kimia hijau (green analytical chemistry) dan jejak pelarut UHPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengkuantifikasi penurunan limbah pelarut berbahaya dan energi pada migrasi metode menuju UHPLC.</p>
<h4>Poin bahasan</h4>
<p>Peralihan ke kolom berdiameter sempit ($2{,}1\,\mathrm{mm}$) dan waktu analisis singkat menjadikan UHPLC salah satu pilar utama kimia analisis hijau. Selain menghemat biaya pembelian dan pembuangan limbah asetonitril/metanol, emisi karbon laboratorium turun drastis bila diimbangi manajemen daya instrumen saat <em>standby</em>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Indeks penghematan limbah harian: $W_{\mathrm{hemat}} = N_{\mathrm{injeksi}} \times (F_1 t_1 - F_2 t_2)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi substitusi pelarut organik yang lebih aman (mis. etanol atau metanol dibanding asetonitril) apabila batas tekanan balik pompa UHPLC ($>1.000\,\mathrm{bar}$) masih memadai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Laboratorium lingkungan yang menjalankan $100$ injeksi/hari menghemat $(1{,}0\times 20 - 0{,}35\times 6) = 17{,}9\,\mathrm{mL}$ per sampel, atau $1{,}79\,\mathrm{liter}$ limbah organik per hari ($\approx 447\,\mathrm{L/tahun}$ untuk $250$ hari kerja). Latihan: mengapa etanol menghasilkan tekanan balik lebih tinggi daripada asetonitril pada UHPLC?</p>
<h4>Batas Cakupan</h4>
<p>Mencakup manfaat lingkungan khas UHPLC dibanding HPLC standar. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan prinsip efisiensi uji QC pada Bab 15.A.</p>
<h4>Kesalahan umum</h4>
<p>Meningkatkan penggunaan etanol tanpa memperhitungkan lonjakan viskositas dan suhu kerja kolom sehingga tekanan balik melewati batas pompa.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Kromatografi Dua Dimensi (2D-LC / LC×LC) Berbasis UHPLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana kecepatan tinggi UHPLC memungkinkan pemisahan dimensi kedua dalam hitungan detik untuk memecahkan campuran terkompleks.</p>

<details>
<summary><h3>A. Prinsip ortogonalitas dan kapasitas puncak dua dimensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami lonjakan kapasitas puncak teoritis dari penggabungan dua mekanisme retensi berbeda.</p>
<h4>Poin bahasan</h4>
<p>Ketika sampel terlalu kompleks bagi satu dimensi (mis. peptida, polimer, atau biofarmasi kompleks), pemisahan dua dimensi menggabungkan dua kolom dengan selektivitas berbeda (mis. SCX $\times$ RPLC atau pH tinggi $\times$ pH rendah). Kecepatan UHPLC pada dimensi kedua ($^2\mathrm{D}$) menjadi kunci agar <em>sampling</em> dari dimensi pertama ($^1\mathrm{D}$) tidak kehilangan resolusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas puncak total ortogonal ideal: $n_{c,\mathrm{2D}} \approx {^1 n_c} \times {^2 n_c}$ (setelah koreksi <em>undersampling</em> dan derajat korelasi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih pasangan mode pemisahan yang memiliki sifat retensi paling tidak berkorelasi agar puncak tersebar merata di bidang 2D.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika dimensi pertama menghasilkan ${^1 n_c} = 60$ dan dimensi kedua UHPLC menghasilkan ${^2 n_c} = 25$, kapasitas puncak ideal teoretisnya adalah $60 \times 25 = 1.500$ (jauh di atas 1D biasa). Latihan: mengapa menggabungkan dua kolom C18 serupa pada pH identik tidak memberikan ortogonalitas?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada dasar LC×LC berbasis UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan kecepatan kolom sub-2 µm Bab 14 untuk dimensi kedua.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan mode pemisahan yang terlalu mirip sehingga semua puncak menumpuk di sepanjang garis diagonal bidang kromatogram 2D.</p>
</details>

<details>
<summary><h3>B. Konfigurasi Heart-Cutting (LC-LC) vs Comprehensive (LC×LC)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih arsitektur 2D yang sesuai antara pemisahan fraksi terpilih dan pemetaan menyeluruh.</p>
<h4>Poin bahasan</h4>
<p>Pada <em>heart-cutting</em> (mLC-LC), hanya satu atau beberapa puncak kritis dari $^1\mathrm{D}$ yang dialihkan ke kolom $^2\mathrm{D}$ UHPLC untuk resolusi tambahan. Sebaliknya, pada <em>comprehensive</em> (LC×LC), seluruh eluat dari $^1\mathrm{D}$ dipotong secara berkala ke dalam <em>sampling loop</em> dan disuntikkan terus-menerus ke kolom $^2\mathrm{D}$ ultra-cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aturan Murphy-Schure-Foley untuk meminimalkan <em>undersampling</em> pada LC×LC: waktu modulasi $t_M \le \frac{^1 w_b}{3\text{–}4}$ (minimal 3–4 potongan per puncak $^1\mathrm{D}$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih <em>heart-cutting</em> bila targetnya hanya mengonfirmasi kemurnian beberapa pengotor farmasi; pilih LC×LC untuk pemetaan <em>profiling</em> sampel tak-tertarget.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika puncak di dimensi pertama memiliki lebar dasar ${^1 w_b} = 120\,\mathrm{s}$, waktu modulasi ideal agar tidak terjadi <em>undersampling</em> adalah $t_M \le 120 / 3 = 40\,\mathrm{s}$ (atau $30\,\mathrm{s}$ untuk 4 potongan). Latihan: hitung berapa potongan per puncak jika $t_M = 60\,\mathrm{s}$ pada puncak $120\,\mathrm{s}$.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup perbedaan operasional <em>heart-cutting</em> vs <em>comprehensive</em> berbasis UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan kontrol katup pengalih seperti Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih waktu modulasi terlalu panjang sehingga dua puncak yang sudah terpisah di $^1\mathrm{D}$ justru bergabung kembali di dalam satu <em>loop</em> modulasi.</p>
</details>

<details>
<summary><h3>C. Desain dimensi kedua ($^2$D) UHPLC ultra-cepat dan pemecahan batas tekanan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengoptimalkan kolom $^2\mathrm{D}$ berdiameter lebih besar agar menghasilkan siklus 20–40 detik.</p>
<h4>Poin bahasan</h4>
<p>Dimensi kedua ($^2\mathrm{D}$) harus menyelesaikan satu siklus injeksi, elusi gradien, dan re-ekuilibrasi tepat sebelum <em>loop</em> modulasi berikutnya penuh. Oleh karena itu, kolom $^2\mathrm{D}$ umumnya pendek ($30\text{–}50\,\mathrm{mm}$), berpartikel sub-2 µm atau <em>core-shell</em> $2{,}6\,\mu\mathrm{m}$, dan dioperasikan pada laju alir tinggi ($1{,}5\text{–}3{,}0\,\mathrm{mL/min}$) serta suhu hangat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Volume <em>loop</em> harus sedikit lebih besar daripada volume fraksi yang masuk: $V_{\mathrm{loop}} \ge 1{,}2 \times ({^1 F} \cdot t_M)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan pemanas fase gerak pra-kolom pada $^2\mathrm{D}$ agar viskositas rendah memungkinkan elusi ultra-cepat tanpa menembus batas tekanan pompa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika dimensi pertama mengalir pada ${^1 F} = 0{,}05\,\mathrm{mL/min}$ ($50\,\mu\mathrm{L/min}$) dengan waktu modulasi $t_M = 0{,}5\,\mathrm{min}$ ($30\,\mathrm{s}$), volume fraksi yang terkumpul adalah $25\,\mu\mathrm{L}$. Ukuran <em>loop</em> minimum yang aman adalah $1{,}2 \times 25 = 30\,\mu\mathrm{L}$ (umumnya dipilih $40\,\mu\mathrm{L}$). Latihan: mengapa laju alir $^1\mathrm{D}$ dibuat jauh lebih lambat dari $^2\mathrm{D}$?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada desain teknis kolom $^2\mathrm{D}$ UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan konsep pengurangan viskositas suhu tinggi Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai <em>loop</em> yang terlalu kecil sehingga sebagian analit dari $^1\mathrm{D}$ meluap ke pembuangan sebelum katup beralih ke $^2\mathrm{D}$.</p>
</details>

<details>
<summary><h3>D. Ketidakcocokan pelarut (solvent mismatch) dan Active Solvent Modulation</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengatasi distorsi puncak saat eluat berkekuatan organik tinggi dari $^1\mathrm{D}$ masuk ke kolom $^2\mathrm{D}$.</p>
<h4>Poin bahasan</h4>
<p>Apabila fraksi eluat dari $^1\mathrm{D}$ mengandung pelarut organik tinggi (mis. $60\%$ asetonitril) dan langsung disuntikkan ke kolom $^2\mathrm{D}$ fase terbalik yang dimulai dari $5\%$ asetonitril, analit tidak tertahan dan menimbulkan <em>breakthrough</em> atau puncak terbelah. Teknik <em>Active Solvent Modulation</em> (ASM) mengencerkan fraksi secara otomatis dengan fase gerak lemah dari pompa $^2\mathrm{D}$ saat injeksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio pengenceran ASM: $f_{\mathrm{dil}} = \frac{F_{\mathrm{total}}}{F_{\mathrm{loop}}}$, umumnya disetel $3\text{–}5\times$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan perangkat <em>trap column</em> atau katup ASM saat memadukan dua mode dengan ketidakcocokan pelarut ekstrem seperti HILIC $\times$ RPLC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Fraksi $40\,\mu\mathrm{L}$ mengandung $70\%$ asetonitril yang diencerkan menggunakan ASM dengan rasio $1{:}4$ (total faktor $5\times$). Konsentrasi organik efektif saat menyentuh ujung kolom $^2\mathrm{D}$ turun menjadi $70\% / 5 = 14\%$, mencegah efek <em>breakthrough</em>. Latihan: apa alternatif lain selain ASM untuk mengatasi <em>solvent mismatch</em>?</p>
<h4>Batas Cakupan</h4>
<p>Mencakup penanganan <em>solvent mismatch</em> pada antarmuka 2D-UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan problem kekuatan pelarut injeksi serupa Bab 13.B.</p>
<h4>Kesalahan umum</h4>
<p>Menyuntikkan $100\,\mu\mathrm{L}$ pelarut kuat organik murni langsung ke kolom $^2\mathrm{D}$ bervolume mati $80\,\mu\mathrm{L}$ sehingga semua analit lolos di $t_0$.</p>
</details>

<details>
<summary><h3>E. Visualisasi kontur 2D dan integrasi kuantitatif LC×LC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan peta kontur dua dimensi untuk perbandingan <em>batch</em> dan kuantifikasi analit.</p>
<h4>Poin bahasan</h4>
<p>Data mentah dari detektor selama LC×LC berupa satu kromatogram berurutan panjang yang dipotong ulang sesuai $t_M$ dan ditumpuk menjadi matriks 2D (<em>contour plot</em>). Sumbu horizontal menampilkan waktu retensi $^1\mathrm{D}$ ($\mathrm{menit}$), sumbu vertikal menampilkan waktu retensi $^2\mathrm{D}$ ($\mathrm{detik}$), dan skala warna mewakili intensitas puncak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Volume puncak 2D merupakan jumlah total luas puncak irisan modulasi dari satu analit di seluruh potongan $^1\mathrm{D}$: $V_{\mathrm{puncak}} = \sum_{j} A_j$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa batas awal dan akhir potongan modulasi agar tidak terjadi <em>wrap-around</em> (puncak lambat $^2\mathrm{D}$ muncul di siklus injeksi berikutnya).</p>
<h4>Contoh &amp; latihan</h4>
<p>Satu analit muncul dalam 3 potongan berurutan di $^2\mathrm{D}$ dengan luas $1.200$, $4.800$, dan $1.500$. Total volume puncak kuantitatifnya adalah $1.200 + 4.800 + 1.500 = 7.500$. Latihan: apa tanda visual terjadinya fenomena <em>wrap-around</em> pada peta kontur 2D?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada interpretasi data LC×LC berbasis UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian teknik pemisahan kompleks Bab 11–17.</p>
<h4>Kesalahan umum</h4>
<p>Mengira puncak <em>wrap-around</em> di bagian dasar peta kontur sebagai senyawa polar baru yang berbeda dari senyawa aslinya.</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Validasi, Kesesuaian Sistem (SST), Pemecahan Masalah, dan Perawatan UHPLC</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memuat kriteria validasi metode, uji kesesuaian sistem, diagnosis masalah khas tekanan tinggi, serta jadwal perawatan preventif instrumen UHPLC.</p>

<details>
<summary><h3>A. Parameter validasi metode UHPLC (ICH Q2)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun protokol validasi yang mencakup spesifisitas, linearitas, akurasi, presisi, LOD/LOQ, dan ketahanan.</p>
<h4>Poin bahasan</h4>
<p>Meskipun UHPLC beroperasi pada tekanan dan kecepatan tinggi, persyaratan validasi regulasi tetap mengacu pada pedoman seperti ICH Q2(R2). Evaluasi ketahanan (<em>robustness</em>) wajib memasukkan parameter yang sensitif pada sistem ultra-cepat, termasuk variasi kecil suhu oven ($\pm 2\,^\circ\mathrm{C}$), laju alir, dan komposisi fase gerak awal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien determinasi linearitas umumnya ditargetkan $R^2 \ge 0{,}999$ untuk uji potensi (<em>assay</em>) dan $\ge 0{,}995$ untuk uji impuritas/bioanalisis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji presisi antar-hari (<em>intermediate precision</em>) memakai minimal dua analis, dua lot kolom, atau dua instrumen berbeda apabila tersedia.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada validasi akurasi 3 level ($80\%, 100\%, 120\%$), rata-rata perolehan kembali tercatat $99{,}2\%, 100{,}4\%, 99{,}8\%$ dengan $\mathrm{RSD} = 0{,}6\%$, memenuhi kriteria tipikal farmasi ($98{,}0\text{–}102{,}0\%$, $\mathrm{RSD} \le 2{,}0\%$). Latihan: mengapa pengujian dua lot kolom penting dalam evaluasi <em>robustness</em> UHPLC?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada validasi metode UHPLC; teori dasar validasi HPLC umum dirinci di Buku 02. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kepatuhan regulasi farmasi di Bab 15.E.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memvalidasi presisi dalam satu hari pada satu botol fase gerak segar tanpa menguji kestabilan larutan sampel di autosampler.</p>
</details>

<details>
<summary><h3>B. Uji Kesesuaian Sistem (System Suitability Test / SST)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi kesiapan kolom dan instrumen sebelum sampel kritis dijalankan.</p>
<h4>Poin bahasan</h4>
<p>SST adalah garda terakhir sebelum analisis rutin untuk memastikan kinerja kromatografi memenuhi standar. Parameter kunci mencakup presisi injeksi ulang ($\mathrm{RSD}$ luas puncak), resolusi pasangan kritis ($R_s$), faktor simetri/ekor (<em>tailing factor</em>, $T$), serta jumlah pelat teoretis ($N$).</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor ekor USP: $T = \frac{W_{0{,}05}}{2f}$, dengan $W_{0{,}05}$ lebar puncak pada ketinggian $5\%$ dan $f$ jarak sisi depan puncak ke garis puncak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pantau tren nilai tekanan balik ($\Delta P$) dan nilai $N$ dari waktu ke waktu sebagai indikator awal keausan kolom atau penyumbatan frit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pengujian 6 injeksi standar SST, diperoleh $\mathrm{RSD}$ luas $= 0{,}42\%$ (syarat $\le 1{,}0\%$), resolusi $R_s = 2{,}6$ (syarat $\ge 2{,}0$), dan $W_{0{,}05} = 0{,}084\,\mathrm{min}$ dengan $f = 0{,}035\,\mathrm{min}$ sehingga $T = 0{,}084 / (2 \times 0{,}035) = 1{,}20$ (syarat $0{,}8\text{–}1{,}5$). Latihan: tindakan apa yang perlu dilakukan jika $T$ tiba-tiba naik di atas $2{,}0$?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada parameter SST rutin pada UHPLC. Sumber: Snyder, Kirkland, & Glajch (1997), Practical HPLC Method Development, Ed. 2.</p>
<h4>Keterkaitan</h4>
<p>Mengikat metrik kinerja Bab 1 dan Bab 15 menjadi protokol QC harian.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan lonjakan tekanan balik $+200\,\mathrm{bar}$ selama nilai $\mathrm{RSD}$ luas puncak SST masih di bawah $1\%$.</p>
</details>

<details>
<summary><h3>C. Diagnosis masalah tekanan tinggi, kebocoran mikro, dan peak splitting</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melokalisasi sumber gangguan hidraulik dan kromatografi secara sistematis dari ujung ke ujung.</p>
<h4>Poin bahasan</h4>
<p>Karena saluran kapiler UHPLC sangat sempit ($0{,}075\text{–}0{,}10\,\mathrm{mm}$), penyumbatan garam buffer atau partikel sampel cepat memicu pemutusan tekanan (<em>over-pressure shutdown</em>). Metode isolasi sekuensial—melepas sambungan mulai dari detektor, kolom, injektor, hingga <em>purge valve</em>—secara cepat mengungkap lokasi sumbatan atau kebocoran mikro.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika tekanan turun drastis saat kolom dilepas dari garis alir, sumber sumbatan berada di kolom atau frit masuk kolom; bila tetap tinggi, sumbatan berada di kapiler atau <em>rotor seal</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan <em>magnifying glass</em> dan tisu bebas serat saat memeriksa kebocoran halus di fitting bertekanan tinggi ($>800\,\mathrm{bar}$), karena cairan cepat menguap tanpa menetes.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tekanan total tercatat $1.080\,\mathrm{bar}$ (biasanya $650\,\mathrm{bar}$). Saat outlet kolom dilepas, tekanan tetap $1.050\,\mathrm{bar}$; saat inlet kolom dilepas, tekanan turun ke $40\,\mathrm{bar}$. Artinya sumbatan $1.010\,\mathrm{bar}$ berada di dalam kolom/frit masuk kolom. Latihan: sebutkan 2 penyebab paling umum terjadinya <em>peak splitting</em> pada UHPLC.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pemecahan masalah tekanan ultra-tinggi UHPLC. Sumber: Guillarme & Veuthey (2012), UHPLC in Life Sciences.</p>
<h4>Keterkaitan</h4>
<p>Mengacu kembali pada manajemen sambungan <em>zero-dead-volume</em> Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan batas tekanan maksimum perangkat lunak pompa tanpa mencari akar sumbatan pada kapiler atau frit.</p>
</details>

<details>
<summary><h3>D. Perawatan preventif pompa, injektor, dan seal bertekanan ultra-tinggi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga keandalan instrumen melalui perawatan rutin komponen bergerak UHPLC.</p>
<h4>Poin bahasan</h4>
<p>Operasi berulang pada tekanan $1.000\text{–}1.500\,\mathrm{bar}$ mempercepat keausan <em>piston seal</em>, <em>check valve</em>, <em>needle seat</em>, dan <em>rotor seal</em> katup injeksi. Pengaktifan sistem pencucian belakang <em>piston seal</em> (<em>seal wash</em>) dengan campuran air/isopropanol $90{:}10$ mencegah kristalisasi garam buffer yang menggores piston safir.</p>
<h4>Definisi &amp; notasi</h4>
<p>Interval pemeliharaan tipikal: inspeksi <em>seal wash</em> harian, penggantian <em>in-line filter</em> tiap $3\text{–}6\,\mathrm{bulan}$, dan servis <em>seal/check valve</em> tahunan (atau sesuai jumlah siklus injeksi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bilas seluruh jalur fluida berbuffer garam dengan air murni terlebih dahulu sebelum beralih ke asetonitril/metanol tinggi agar garam tidak mengendap di dalam pompa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah laboratorium mencatat lonjakan fluktuasi tekanan (<em>pressure ripple</em>) dari $\pm 4\,\mathrm{bar}$ menjadi $\pm 38\,\mathrm{bar}$ setelah $14$ bulan operasi dengan buffer fosfat. Pembersihan dan penggantian <em>check valve</em> memulihkan fluktuasi kembali ke $\pm 3\,\mathrm{bar}$. Latihan: mengapa asetonitril $100\%$ tidak boleh langsung dipompa setelah buffer fosfat $50\,\mathrm{mM}$?</p>
<h4>Batas Cakupan</h4>
<p>Mencakup perawatan preventif spesifik perangkat keras UHPLC. Sumber: Xu (2013), Ultra-High Performance Liquid Chromatography and Its Applications.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi komponen perangkat keras pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan saluran <em>seal wash</em> kering sehingga kristal garam buffer mengikis permukaan safir piston dan menimbulkan kebocoran kepala pompa.</p>
</details>

<details>
<summary><h3>E. Manajemen umur kolom, pencucian regenerasi, dan arsip penyimpanan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memaksimalkan masa pakai kolom sub-2 µm melalui penggunaan guard column dan penyimpanan tepat.</p>
<h4>Poin bahasan</h4>
<p>Meskipun harganya tinggi, kolom UHPLC dapat bertahan $1.000\text{–}2.000+$ injeksi jika dilindungi filter <em>in-line</em> $0{,}2\,\mu\mathrm{m}$ atau <em>guard column</em> bervolume mati rendah. Di akhir sesi, bilas kolom dengan air-organik bebas garam dan simpan dalam pelarut organik sedang-tinggi ($65\text{–}100\%$ asetonitril atau metanol) dengan sumbat ujung rapat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penurunan efisiensi pelat $N$ sebesar $>20\text{–}30\%$ atau naiknya <em>tailing factor</em> melewati batas SST menandakan kolom perlu dicuci balik (bila diizinkan pabrikan) atau diganti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat jumlah injeksi, batas tekanan awal, dan nilai $N$ dari sertifikat uji awal di dalam log kolom laboratorium untuk melacak laju degradasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tanpa <em>guard column</em>, sampel matriks kotor dapat merusak kolom C18 seharga Rp 9.000.000 hanya pada $600$ injeksi (Rp 15.000/injeksi). Dengan $3$ kali penggantian <em>guard column</em> @ Rp 1.500.000 (tiap $600$ injeksi), umur kolom utama naik menjadi $2.400$ injeksi sehingga total biaya turun menjadi $(9.000.000 + 3\times 1.500.000)/2.400 = \text{Rp }5.625$/injeksi (hemat $62{,}5\%$). Latihan: mengapa beberapa kolom UHPLC tidak boleh dibilas secara terbalik (<em>backflush</em>)?</p>
<h4>Batas Cakupan</h4>
<p>Menutup panduan perawatan operasional UHPLC. Sumber: Snyder, Kirkland, & Dolan (2010), Introduction to Modern Liquid Chromatography, Ed. 3.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup praktis dari seluruh rangkaian Bab 1 hingga Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan kolom C18 di dalam buffer fosfat encer selama berminggu-minggu sehingga pertumbuhan mikroba dan korosi garam merusak bed silika.</p>
</details>

</details>

<h2>Referensi Utama</h2>
<ol>
  <li>Guillarme, D., &amp; Veuthey, J.-L. (Eds.). (2012). <em>UHPLC in Life Sciences</em>. Royal Society of Chemistry. ISBN 978-1-84973-388-5. DOI: 10.1039/9781849735490.</li>
  <li>Xu, Q. A. (Ed.). (2013). <em>Ultra-High Performance Liquid Chromatography and Its Applications</em>. John Wiley &amp; Sons. ISBN 978-0-470-93842-3.</li>
  <li>Snyder, L. R., Kirkland, J. J., &amp; Dolan, J. W. (2010). <em>Introduction to Modern Liquid Chromatography</em> (Ed. 3). John Wiley &amp; Sons. ISBN 978-0-470-50818-3.</li>
  <li>Snyder, L. R., Kirkland, J. J., &amp; Glajch, J. L. (1997). <em>Practical HPLC Method Development</em> (Ed. 2). John Wiley &amp; Sons. ISBN 978-0-471-00703-6.</li>
</ol>
