<h1>Astronomi Sferis: Koordinat Langit dan Posisi Benda Langit</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas geometri bola langit, sistem koordinat horizontal, ekuator, ekliptika, dan galaktika dasar, waktu sideris, segitiga paralaktik, transformasi koordinat dua arah, fenomena terbit–transit–terbenam, penentuan lintang dan bujur astronomis, koreksi refraksi/paralaks/dip/semidiameter, presesi–nutasi, analisis ketelitian, serta studi kasus penentuan arah kiblat berbasis posisi Matahari. Pengukuran astronomi bidang datar dibahas di Buku 19, teori geodesik bola dasar di Buku 20–22, dan jalur pelayaran lingkaran besar di Buku 23.</p>

<ul>
  <li>Bab 1: Bola Langit dan Geometri Pengamat</li>
  <li>Bab 2: Horizon, Zenit, Nadir, dan Meridian Pengamat</li>
  <li>Bab 3: Sistem Koordinat Horizontal (Alt-Azimuth)</li>
  <li>Bab 4: Sistem Koordinat Ekuator (Jam dan Asensio Rekta)</li>
  <li>Bab 5: Waktu Sideris dan Hubungannya dengan Sudut Waktu</li>
  <li>Bab 6: Segitiga Paralaktik (Segitiga Astronomi)</li>
  <li>Bab 7: Transformasi Koordinat Ekuator ke Horizontal</li>
  <li>Bab 8: Fenomena Terbit, Transit, dan Terbenam Benda Langit</li>
  <li>Bab 9: Sistem Koordinat Ekliptika dan Gerak Tahunan Matahari</li>
  <li>Bab 10: Penentuan Lintang dari Pengamatan Bintang Kutub</li>
  <li>Bab 11: Penentuan Lintang dari Transit Meridian</li>
  <li>Bab 12: Penentuan Waktu dan Bujur dari Posisi Benda Langit</li>
  <li>Bab 13: Koreksi Atmosfer dan Geometris pada Posisi Tampak</li>
  <li>Bab 14: Presesi, Nutasi, dan Epok Koordinat Standar</li>
  <li>Bab 15: Analisis Ketelitian dan Perambatan Galat Posisi</li>
  <li>Bab 16: Integrasi Koordinat Langit dan Sistem Pemetaan Modern</li>
  <li>Bab 17: Latihan Terpadu Transformasi dan Reduksi Pengamatan</li>
  <li>Bab 18: Kesalahan Umum dan Audit Perhitungan Astronomi Sferis</li>
  <li>Bab 19: Studi Kasus Penentuan Arah Kiblat dengan Posisi Matahari</li>
</ul>

<details>
<summary><h2>Bab 1: Bola Langit dan Geometri Pengamat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun kerangka bola langit satuan sebagai ruang proyeksi arah benda langit, tanpa menyertakan gerak orbital planet maupun reduksi dinamika benda langit.</p>
  <details>
  <summary><h3>A. Konsep bola langit satuan dan proyeksi arah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan model bola langit berjari-jari sembarang yang berpusat pada pengamat untuk menyatakan arah sudut tanpa bergantung pada jarak linear bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca dapat memodelkan posisi dua bintang berjarak berbeda sebagai titik pada bola langit satuan serta menghitung sudut pisahnya.</p>
  <h4>Poin bahasan</h4><ul><li>Proyeksi radial posisi tiga dimensi ke permukaan bola satuan $S^2$.</li> <li>Alasan jarak fisik tidak memengaruhi sudut pisah geosentris bagi bintang jauh.</li> <li>Perbedaan bola langit geosentris dan toposentris pada objek Tata Surya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bola langit satuan adalah himpunan vektor $\hat{u}\in\mathbb{R}^3$ dengan $\|\hat{u}\|=1$. Jarak sudut $\theta\in[0^\circ,180^\circ]$ antara dua arah $\hat{u}_1$ dan $\hat{u}_2$ diukur sepanjang busur lingkaran besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hasil kali titik $\cos\theta=\hat{u}_1\cdot\hat{u}_2$ atau jarak tali busur $d=\|\hat{u}_1-\hat{u}_2\|=2\sin(\theta/2)$. Untuk pasangan bintang jauh, abaikan paralaks pengamat kecuali jarak objek kurang dari beberapa ribu AU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua arah $\hat{u}_1=(1,0,0)$ dan $\hat{u}_2=(0,1,0)$ menghasilkan $\hat{u}_1\cdot\hat{u}_2=0$, sehingga $\theta=90^\circ$. Latihan: hitung sudut pisah antara $(1/\sqrt{2},1/\sqrt{2},0)$ dan $(0,1/\sqrt{2},1/\sqrt{2})$. (Kunci: $\hat{u}_1\cdot\hat{u}_2=1/2$, jadi $\theta=60^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas geometri arah statis; paralaks jarak bintang dan paralaks harian objek dekat ditunda ke Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar vektor satuan bagi sistem horizontal (Bab 3) dan segitiga paralaktik (Bab 6). (Rujukan: Smart &amp; Green, 1977; Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap bola langit memiliki jari-jari fisik tertentu sehingga membandingkan jarak linear bintang sebagai ukuran sudut.</p>
  </details>
  <details>
  <summary><h3>B. Lingkaran besar langit dan jarak sudut</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lingkaran besar dari lingkaran kecil pada bola langit sebagai fondasi lintasan gerak harian dan garis meridian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu kurva di bola langit merupakan lingkaran besar atau kecil serta menyatakan jarak kutub ke lingkaran besar tersebut.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat bidang potong melalui pusat bola untuk lingkaran besar.</li> <li>Peran lingkaran kecil sebagai lintasan paralel deklinasi dan almukantarat.</li> <li>Hubungan sudut kutub-titik sebagai sudut siku-siku $90^\circ$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran besar adalah irisan bola satuan dengan bidang $\hat{n}\cdot\hat{u}=0$ di mana $\hat{n}$ adalah kutubnya. Lingkaran kecil adalah irisan bidang $\hat{n}\cdot\hat{u}=c$ dengan $0<|c|<1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jari-jari busur lingkaran kecil pada lintang bola $\phi$ bernilai $\cos\phi$. Panjang busur selisih bujur $\Delta\lambda$ sepanjang lingkaran kecil adalah $\Delta s=\Delta\lambda\cos\phi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua bintang pada deklinasi $+60^\circ$ terpisah selisih asensio rekta $\Delta\alpha=30^\circ$; panjang busur sepanjang paralel deklinasi adalah $30^\circ\cos 60^\circ=15^\circ$. Latihan: hitung panjang busur paralel pada $\delta=0^\circ$ dan $\delta=45^\circ$ untuk $\Delta\alpha=20^\circ$. (Kunci: $20^\circ$ dan $14{,}14^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian geodesik bola penuh yang telah diuraikan pada Buku 20.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menurunkan jarak zenit dan busur ekuator pada Bab 2 dan Bab 4. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Menyamakan selisih bujur $\Delta\lambda$ dengan jarak sudut sebenarnya di luar bidang ekuator.</p>
  </details>
  <details>
  <summary><h3>C. Sumbu rotasi Bumi dan kutub langit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proyeksi sumbu rotasi Bumi menjadi Kutub Langit Utara (KLU) dan Kutub Langit Selatan (KLS) serta arah rotasi semu harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan arah putar semu bintang di sekitar kutub langit dari perspektif pengamat di belahan utara maupun selatan.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi Kutub Langit Utara (KLU), Kutub Langit Selatan (KLS), dan Ekuator Langit.</li> <li>Arah rotasi Bumi dari barat ke timur menyebabkan gerak semu timur ke barat.</li> <li>Hubungan orientasi kutub dengan lintang astronomis pengamat $\phi$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>KLU adalah titik potong sumbu rotasi Bumi sebelah utara dengan bola langit ($\delta=+90^\circ$). Ekuator langit adalah lingkaran besar berkutub KLU–KLS ($\delta=0^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari arah luar KLU, Bumi berputar berlawanan arah jarum jam dengan laju sudut sideris $\omega_\oplus\approx 15{,}04107^\circ/\text{jam}$. Bintang tampak mengitari KLU berlawanan jarum jam bagi pengamat utara dan searah jarum jam mengitari KLS bagi pengamat selatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang yang berada $10^\circ$ dari KLU menempuh busur lintasan penuh dalam $24$ jam sideris ($23^\text{j}56^\text{m}04^\text{d}$ surya). Latihan: tentukan sudut putar semu bintang dalam $3$ jam sideris. (Kunci: $3\times 15^\circ=45^\circ$ dalam satuan sideris.)</p>
  <h4>Batas Cakupan</h4><p>Sumbu rotasi diasumsikan tetap; presesi dan nutasi jangka panjang dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi poros koordinat ekuator pada Bab 4 dan penentuan lintang dari bintang kutub pada Bab 10. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Membalik arah gerak semu bintang sehingga keliru menafsirkan posisi bintang setelah selang waktu tertentu.</p>
  </details>
  <details>
  <summary><h3>D. Konversi satuan derajat, busur, radian, dan jam</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan konversi sudut astronomis antara format DMS, desimal, radian, dan HMS yang dipakai pada asensio rekta serta sudut waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca terampil mengonversi sudut secara eksak antar-format derajat-menit-detik busur, jam-menit-detik waktu, dan radian tanpa kehilangan presisi.</p>
  <h4>Poin bahasan</h4><ul><li>Relasi $360^\circ = 24^\text{j} = 2\pi\text{ rad}$ sehingga $1^\text{j} = 15^\circ$.</li> <li>Perbedaan menit/detik busur ($', ''$) dengan menit/detik waktu ($^\text{m}, ^\text{s}$).</li> <li>Aturan pembulatan dan jumlah angka penting pada komputasi trigonometri.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Satu derajat ($1^\circ$) sama dengan $60'$ atau $3600''$. Satu jam waktu ($1^\text{j}$) sama dengan $15^\circ$; satu menit waktu ($1^\text{m}$) sama dengan $15'$; satu detik waktu ($1^\text{s}$) sama dengan $15''$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengonversi HMS ke derajat: $\theta^\circ = 15(H + M/60 + S/3600)$. Untuk radian: $\theta_{\text{rad}} = \theta^\circ \cdot (\pi/180)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\alpha=05^\text{j}55^\text{m}10^\text{s}$ (Betelgeuse kira-kira) bernilai $15(5+55/60+10/3600)=88{,}7917^\circ$. Latihan: ubah $14^\text{j}15^\text{m}40^\text{s}$ ke derajat desimal. (Kunci: $15(14+15/60+40/3600)=213{,}9167^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup konversi sudut geometris; perbedaan jam surya dan jam sideris dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh konversi koordinat Bab 4–19. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan menit waktu ($1^\text{m}=15'$) dengan menit busur ($1'=1/60^\circ$) dalam perhitungan asensio rekta.</p>
  </details>
  <details>
  <summary><h3>E. Hierarki posisi: geometris, astrometrik, dan tampak</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan antara posisi geometris murni pada bola langit dan posisi yang teramati di mata atau teleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi faktor koreksi utama yang memisahkan koordinat katalog dari sudut ukur langsung di lapangan.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi posisi rata-rata (mean), posisi sejati (true), dan posisi tampak (apparent).</li> <li>Pengaruh refraksi atmosfer, paralaks, aberasi, presesi, dan nutasi secara konseptual.</li> <li>Kapan model bola murni memadai (toleransi menit busur) versus wajib reduksi penuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Posisi geometris mengabaikan pembelokan cahaya dan gerak pengamat; posisi tampak adalah arah kedatangan sinar cahaya pada saat dan lokasi pengamat tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun urutan pemetaan standar: katalog epok baku $\to$ gerak diri $\to$ presesi &amp; nutasi $\to$ aberasi &amp; paralaks $\to$ refraksi atmosfer (untuk ketinggian tampak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk simulasi sketsa rasi bintang dengan toleransi $1^\circ$, posisi geometris sudah memadai; untuk pengamatan sekstan di ketinggian $5^\circ$, refraksi mendekati $10'$ wajib dihitung. Latihan: urutkan mana yang lebih besar dekat horizon: refraksi atmosfer ($\sim 34'$) atau presesi tahunan ($\sim 50{,}3''$). (Kunci: refraksi jauh lebih besar, sekitar $40\times$ lipat.)</p>
  <h4>Batas Cakupan</h4><p>Bab ini hanya memperkenalkan taksonomi posisi; rumus kuantitatif koreksi disajikan pada Bab 13 dan 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan agar pembaca memahami asumsi pada Bab 3–12. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung ketinggian tampak hasil sekstan dengan ketinggian geometris tanpa mencatat perbedaan definisinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Horizon, Zenit, Nadir, dan Meridian Pengamat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan elemen geometris lokal pengamat di permukaan Bumi sebagai kerangka dasar sebelum mendefinisikan angka koordinat horizontal.</p>
  <details>
  <summary><h3>A. Horizon astronomi, horizon tampak, dan horizon rasional</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga definisi bidang datar horizon untuk menghindari bias titik nol saat mengukur ketinggian benda langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan horizon astronomi (bidang singgung vertikal $90^\circ$ dari zenit), horizon rasional (melalui pusat Bumi), dan horizon tampak (batas laut/darat).</p>
  <h4>Poin bahasan</h4><ul><li>Bidang tegak lurus garis unting-unting lokal (arah gravitasi).</li> <li>Pengaruh jari-jari Bumi terhadap beda horizon astronomi dan rasional.</li> <li>Kapan garis pandang laut jatuh di bawah horizon astronomi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Horizon astronomi adalah lingkaran besar yang berjarak $90^\circ$ dari zenit ($Z$) dan nadir ($N'$). Horizon tampak dibentuk oleh kerucut garis singgung dari mata pengamat pada ketinggian $h_{\text{mata}}$ ke permukaan Bumi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bintang jauh, horizon astronomi dan rasional berimpit di bola langit. Untuk pengamat di atas permukaan laut pada ketinggian $h_{\text{mata}}>0$, horizon tampak berada pada sudut depresi (dip) di bawah horizon astronomi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang pengamat di pantai berada pada $h_{\text{mata}}=2\text{ m}$ dan melihat garis air laut; jika ia naik ke dek kapal $h_{\text{mata}}=25\text{ m}$, bidang horizon tampak turun lebih jauh sehingga benda langit tampak sedikit lebih tinggi di atas laut. Latihan: sebutkan jarak sudut antara zenit dan horizon astronomi. (Kunci: tepat $90^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Rumus kuantitatif depresi horizon diberikan pada Subbab 2D dan disintesiskan pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan titik nol ketinggian $a=0^\circ$ pada Bab 3. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Mengukur tinggi bintang terhadap bukit atau pantai dekat lalu memperlakukannya sebagai horizon astronomi.</p>
  </details>
  <details>
  <summary><h3>B. Zenit, nadir, dan lingkaran vertikal utama</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan sumbu vertikal pengamat serta keluarga lingkaran besar yang melaluinya untuk mengukur ketinggian dan jarak zenit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi lingkaran vertikal utama (prime vertical) serta menyatakan posisi barat-timur terhadap bidang meridian.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi zenit astronomi ($Z$) dan nadir ($N'$) dari arah vertikal lokal.</li> <li>Keluarga lingkaran vertikal sebagai setengah lingkaran besar dari $Z$ ke $N'$.</li> <li>Lingkaran vertikal utama (prime vertical) yang melalui titik Timur dan Barat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran vertikal utama tegak lurus terhadap meridian pengamat dan memotong horizon tepat di titik Timur ($E$) dan Barat ($W$). Bidang vertikal sembarang memotong horizon di kaki benda langit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap benda langit memiliki satu lingkaran vertikal unik kecuali saat berada tepat di $Z$ atau $N'$. Jarak sepanjang lingkaran vertikal dari $Z$ ke benda langit disebut jarak zenit $z$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Matahari saat ekuinoks bagi pengamat di khatulistiwa ($\phi=0^\circ, \delta=0^\circ$) bergerak sepanjang lingkaran vertikal utama dari Timur melalui zenit ke Barat. Latihan: tentukan sudut antara bidang meridian dan bidang vertikal utama. (Kunci: $90^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan defleksi vertikal geodesik (selisih zenit astronomi vs. geodesi).</p>
  <h4>Keterkaitan</h4><p>Menjadi sisi segitiga paralaktik $ZX$ pada Bab 6. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bintang melintasi zenit saat kulminasi atas tanpa memeriksa syarat $\phi=\delta$.</p>
  </details>
  <details>
  <summary><h3>C. Meridian langit dan empat titik kardinal</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan lingkaran besar meridian pengamat sebagai acuan transit atas, transit bawah, serta arah Utara-Selatan sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan titik potong meridian dengan horizon serta membedakan kulminasi atas dan kulminasi bawah.</p>
  <h4>Poin bahasan</h4><ul><li>Meridian langit melewati $Z$, $P$ (KLU), $N'$, dan $P'$ (KLS).</li> <li>Pembagian busur meridian menjadi meridian atas (memuat $Z$) dan meridian bawah (memuat $N'$).</li> <li>Titik Utara ($N$) dan Selatan ($S$) sejati sebagai perpotongan meridian dan horizon.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Titik Utara sejati ($N$) adalah kaki KLU pada horizon (terdekat ke KLU). Titik Selatan ($S$) berjarak $180^\circ$ dari $N$ di horizon. Titik Timur ($E$) dan Barat ($W$) masing-masing $90^\circ$ dari $N$ dan $S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transit atau kulminasi terjadi saat benda langit memotong meridian pengamat. Ketinggian maksimum selalu dicapai pada meridian atas, sedangkan ketinggian minimum pada meridian bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi pengamat di lintang $+40^\circ$ LU, KLU berada $40^\circ$ di atas titik $N$, sehingga titik $N$ adalah arah proyeksi tegak lurus KLU ke horizon. Latihan: jika bintang tepat di selatan sejati di horizon, berapa jarak sudutnya dari titik $E$? (Kunci: $90^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deklinasi magnetik kompas; fokus pada Utara sejati astronomis.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan definisi sudut waktu $H=0^\text{j}$ pada Bab 4–5 dan lintang transit pada Bab 11. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Menyamakan utara magnetik kompas dengan titik Utara sejati astronomis pada meridian.</p>
  </details>
  <details>
  <summary><h3>D. Depresi horizon (dip) akibat ketinggian pengamat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut turunnya horizon tampak di bawah horizon astronomi akibat kelengkungan Bumi dan ketinggian mata pengamat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koreksi dip geometris maupun dengan koreksi refraksi standar dari tinggi mata dalam meter.</p>
  <h4>Poin bahasan</h4><ul><li>Penurunan rumus geometris $\cos d = R/(R+h)$ untuk bola Bumi berjari-jari $R$.</li> <li>Pendekatan sudut kecil $d_{\text{geom}}\approx \sqrt{2h/R}$ dalam radian.</li> <li>Rumus praktis navigasi yang sudah menyertakan refraksi atmosfer darat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dip ($d$) adalah sudut positif di antara horizon astronomi dan horizon tampak. Tinggi pengamat $h$ diukur vertikal dari permukaan laut rata-rata (meter).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $R\approx 6371\text{ km}$ dan faktor refraksi standar $k\approx 0{,}13$ (efektif), rumus praktis dalam menit busur adalah $d'\approx 1{,}76\sqrt{h_{\text{m}}}$. Nilai dip selalu dikurangkan dari ketinggian terukur terhadap laut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari dek kapal $h=25\text{ m}$, $d'\approx 1{,}76\sqrt{25}=8{,}80'$. Jika tinggi tampak bintang $20^\circ 15{,}0'$, maka tinggi terkoreksi dip adalah $20^\circ 06{,}2'$. Latihan: hitung dip untuk $h=16\text{ m}$. (Kunci: $1{,}76\times 4 = 7{,}04'$.)</p>
  <h4>Batas Cakupan</h4><p>Asumsi permukaan laut rata dan gradien suhu atmosfer standar; fatamorgana ekstrem di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali dalam prosedur reduksi ketinggian sekstan pada Bab 13. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan nilai dip alih-alih mengurangkannya dari ketinggian terukur terhadap horizon laut.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh elevasi kutub dan intuisi lintang pengamat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara geometris bahwa ketinggian Kutub Langit Utara di atas titik Utara sama dengan lintang pengamat $\phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan relasi $a_{\text{KLU}}=\phi$ dari gambar penampang meridian dan memanfaatkannya untuk memvisualisasikan langit lokal.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti sudut komplementer pada penampang bidang meridian Bumi–bola langit.</li> <li>Perubahan kemiringan ekuator langit terhadap horizon ($90^\circ-\phi$).</li> <li>Kasus ekstrem di khatulistiwa ($\phi=0^\circ$) dan kutub geografis ($\phi=\pm 90^\circ$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lintang astronomis $\phi\in[-90^\circ,+90^\circ]$ bernilai positif di Belahan Bumi Utara dan negatif di Selatan. Tinggi kutub langit di atas horizon senama sama dengan $|\phi|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada penampang meridian: sudut dari titik Utara ke ekuator langit melalui zenit adalah $90^\circ - \phi$ (menghadap selatan di BBU). Tinggi titik tertinggi ekuator langit di atas horizon adalah $90^\circ - |\phi|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Banda Aceh ($\phi\approx +5{,}5^\circ$), KLU hanya $5{,}5^\circ$ di atas horizon Utara, sedangkan ekuator langit mencapai $84{,}5^\circ$ di atas horizon Selatan. Latihan: tentukan ketinggian titik tertinggi ekuator langit di Tokyo ($\phi=35{,}7^\circ$ LU). (Kunci: $90^\circ - 35{,}7^\circ = 54{,}3^\circ$ di atas selatan.)</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan perbedaan tipis antara lintang astronomis dan lintang geodesik (akibat defleksi vertikal).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penentuan lintang langsung pada Bab 10 dan 11. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Mengukur tinggi Kutub Langit Selatan sebagai positif di Belahan Utara padahal berada di bawah horizon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sistem Koordinat Horizontal (Alt-Azimuth)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan koordinat lokal pengamat $(a, A)$ atau $(z, A)$ yang dipakai teleskop alt-azimut, teodolit, dan navigasi visual.</p>
  <details>
  <summary><h3>A. Ketinggian (altitude) dan jarak zenit (zenith distance)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pasangan koordinat vertikal komplementer $a$ dan $z$ beserta rentang nilainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi antara ketinggian dan jarak zenit serta menafsirkan tanda negatif di bawah horizon.</p>
  <h4>Poin bahasan</h4><ul><li>Rentang ketinggian $a\in[-90^\circ,+90^\circ]$ dan jarak zenit $z\in[0^\circ,180^\circ]$.</li> <li>Makna geometris $a=0^\circ$ (horizon), $a=+90^\circ$ (zenit), dan $a<0^\circ$ (terbenam).</li> <li>Penggunaan $z$ dalam segitiga paralaktik agar semua sisi berada di $[0^\circ,180^\circ]$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ketinggian $a$ diukur dari horizon astronomi sepanjang lingkaran vertikal ke atas menuju benda langit. Jarak zenit $z = 90^\circ - a$ diukur dari zenit ke benda langit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi langsung $\sin a = \cos z$ dan $\cos a = \sin z$ menyederhanakan banyak persamaan bola. Selalu periksa bahwa $a+z=90^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah bintang terukur pada jarak zenit $z=32^\circ 20'$, maka ketinggiannya $a=90^\circ - 32^\circ 20' = 57^\circ 40'$. Latihan: hitung $z$ bila $a=-12{,}5^\circ$. (Kunci: $z=102{,}5^\circ$, benda di bawah horizon.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan koreksi refraksi atmosfer yang membuat $a_{\text{tampak}}>a_{\text{geometris}}$; koreksi dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Sisi $z$ menjadi komponen utama segitiga paralaktik pada Bab 6. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai $z$ negatif untuk benda di bawah horizon padahal $z$ selalu tak negatif.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi azimut astronomi dan navigasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua konvensi titik nol azimut yang sering menyebabkan galat $180^\circ$ jika tidak dinyatakan eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan azimut dari Utara searah jarum jam (navigasi/modern) dengan azimut dari Selatan searah jarum jam (literatur klasik).</p>
  <h4>Poin bahasan</h4><ul><li>Azimut modern $A_N$: Utara $=0^\circ$, Timur $=90^\circ$, Selatan $=180^\circ$, Barat $=270^\circ$.</li> <li>Azimut klasik astronomi $A_S$: Selatan $=0^\circ$, Barat $=90^\circ$, Utara $=180^\circ$, Timur $=270^\circ$.</li> <li>Hubungan transformasi $A_N = (A_S + 180^\circ)\bmod 360^\circ$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam buku ini dipakai konvensi navigasi/modern $A\in[0^\circ,360^\circ)$ diukur dari titik Utara sejati searah jarum jam (menuju Timur). Konvensi klasik ditandai eksplisit $A_S$ bila dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap hasil perhitungan azimut wajib mencantumkan acuan titik nol (misalnya '$A=295{,}15^\circ$ dari Utara searah jarum jam'). Konversi balik dari $A_S$ dilakukan dengan menambah $180^\circ$ modulo $360^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Matahari tepat di arah Barat-Daya memiliki $A_N=225^\circ$ atau $A_S=45^\circ$. Latihan: ubah azimut klasik $A_S=120^\circ$ menjadi konvensi Utara modern $A_N$. (Kunci: $(120+180)\bmod 360 = 300^\circ$, arah Barat-Barat Laut.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kompas berdasar Utara grid peta UTM.</p>
  <h4>Keterkaitan</h4><p>Konvensi $A_N$ ini dikunci konsisten pada Bab 6, 7, 8, dan studi kiblat Bab 19. (Rujukan: USNO &amp; HMNAO, 1992; Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Mencampur rumus dari buku teks klasik (acuan Selatan) dengan sudut bearing peta (acuan Utara) tanpa menggeser $180^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Representasi vektor satuan lokal ENU</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan koordinat horizontal $(a, A)$ dalam basis kartesian lokal Timur–Utara–Atas (ENU) untuk komputasi stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah pasangan $(a, A)$ ke vektor satuan tiga dimensi lokal dan membalikannya menggunakan `atan2`.</p>
  <h4>Poin bahasan</h4><ul><li>Basis orthonormal $(\hat{e}_{\text{Timur}}, \hat{e}_{\text{Utara}}, \hat{e}_{\text{Zenit}})$.</li> <li>Rumus komponen vektor dari sudut $(a, A)$.</li> <li>Penghindaran singularitas sudut saat benda berada di dekat zenit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam sistem ENU: komponen $E$ mengarah ke Timur sejati, $N$ ke Utara sejati, dan $U$ ke zenit. Vektor $\hat{r}=(E,N,U)$ memenuhi $E^2+N^2+U^2=1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus maju: $E=\cos a\sin A$, $N=\cos a\cos A$, $U=\sin a$. Rumus balik: $a=\arcsin(U)$ dan $A=\operatorname{atan2}(E,N)\bmod 360^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $a=30^\circ, A=90^\circ$ (Timur), $E=\cos 30^\circ=0{,}8660$, $N=0$, $U=0{,}5$. Cek norma: $0{,}75+0+0{,}25=1$. Latihan: tentukan $(a, A)$ dari vektor $(0, -0{,}8, 0{,}6)$. (Kunci: $a=\arcsin(0{,}6)\approx 36{,}87^\circ$, $A=180^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Matriks rotasi antar-bingkai penuh dibahas singkat pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mempermudah verifikasi bolak-balik pada Bab 7 tanpa risiko salah kuadran. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan argumen pada fungsi `atan2` menjadi `atan2(N, E)` alih-alih `atan2(E, N)`.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan waktu dan lokasi koordinat horizontal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa $(a, A)$ tidak dapat disimpan sebagai katalog bintang tetap seperti koordinat ekuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua penyebab berubahnya $(a, A)$ dan membandingkan kelayakan koordinat horizontal versus ekuator.</p>
  <h4>Poin bahasan</h4><ul><li>Perubahan $(a, A)$ terhadap waktu akibat rotasi harian Bumi ($\approx 15^\circ/\text{jam}$).</li> <li>Perubahan $(a, A)$ terhadap perpindahan lintang/bujur pengamat.</li> <li>Kebutuhan koordinat invariansi lokasi pada katalog astronomi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Suatu bintang disebut tetap di bola langit jika arahnya konstan terhadap bintang jauh; namun koordinat $(a, A)$ merupakan koordinat toposentris-sesaat yang bergantung pada $(\phi, \lambda, t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua pengamat pada lintang berbeda pada saat yang sama melihat ketinggian dan azimut berbeda. Karena itu, katalog menyimpan $(\alpha, \delta)$ lalu mentransformasikannya ke $(a, A)$ saat pengamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pukul 20.00 di Jakarta dan pukul 20.00 UTC di Greenwich, bintang yang sama memiliki $(a, A)$ yang sama sekali berbeda. Latihan: berapa kira-kira perubahan maksimal azimut benda di khatulistiwa dalam 1 jam bila ia berada di dekat ekuator langit? (Kunci: tidak seragam — dekat horizon hampir $0^\circ$, dekat zenit berubah cepat hingga meloncat $180^\circ$ saat melintas tepat di zenit.)</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan sifat kualitatif ketergantungan; laju perubahan eksak $\partial a/\partial H$ dihitung di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Memotivasi peralihan ke sistem koordinat ekuator pada Bab 4. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari 'katalog alt-azimut bintang tahunan' tanpa menetapkan kota dan waktu pengamatan.</p>
  </details>
  <details>
  <summary><h3>E. Pembacaan instrumen teodolit dan teleskop alt-azimut</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan definisi matematis $(a, A)$ dengan pembacaan piringan horizontal/vertikal instrumen lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan sudut elevasi dan sudut mendatar instrumen menjadi koordinat $(a, A)$ serta menghitung sudut putar antar-dua sasaran.</p>
  <h4>Poin bahasan</h4><ul><li>Pengkalibrasian arah nol piringan horizontal ke Utara sejati.</li> <li>Pengukuran ketinggian dari nivo gelembung datar terhadap horizon.</li> <li>Koreksi indeks pada pembacaan teropong biasa (BI) dan luar biasa (BL).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut zenithal teodolit $z_{\text{inst}}$ dibaca dari arah atas vertikal ($0^\circ$ di zenit, $90^\circ$ di datar). Ketinggian $a = 90^\circ - z_{\text{inst}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghilangkan kesalahan indeks $i$: ukur sasaran pada posisi biasa ($z_B$) dan luar biasa ($z_L$). Jarak zenit bebas indeks adalah $z = (z_B + 360^\circ - z_L)/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembacaan $z_B=62^\circ 10'$ dan $z_L=297^\circ 46'$ menghasilkan $z=(62{,}167+360-297{,}767)/2=62{,}200^\circ=62^\circ 12'$, sehingga $a=27^\circ 48'$. Latihan: hitung $z$ bila $z_B=45^\circ 04'$ dan $z_L=314^\circ 52'$. (Kunci: $z=45^\circ 06'$, $a=44^\circ 54'$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengukuran lapangan geodesi bertingkat penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data $(a, A)$ nyata bagi studi lintang Bab 10–11 dan kiblat Bab 19. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Langsung menggunakan pembacaan posisi biasa tanpa memeriksa galat indeks nivo vertikal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sistem Koordinat Ekuator (Jam dan Asensio Rekta)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan dua varian koordinat ekuator yang bersifat tetap terhadap sumbu rotasi Bumi untuk pemetaan katalog dan posisi sesaat.</p>
  <details>
  <summary><h3>A. Ekuator langit, lingkaran jam, dan deklinasi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan garis lintang langit (deklinasi $\delta$) yang bernilai tetap bagi bintang jauh dalam rentang waktu pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan deklinasi benda langit serta jarak kutub utara ($p_{\text{ku}}=90^\circ-\delta$) dari ekuator langit.</p>
  <h4>Poin bahasan</h4><ul><li>Lingkaran jam (hour circle) sebagai setengah lingkaran besar dari KLU ke KLS.</li> <li>Rentang deklinasi $\delta\in[-90^\circ,+90^\circ]$ (positif utara, negatif selatan).</li> <li>Hubungan jarak kutub utara $90^\circ-\delta$ dalam segitiga paralaktik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Deklinasi $\delta$ adalah sudut dari bidang ekuator langit sepanjang lingkaran jam menuju benda langit. Nilai $+90^\circ$ adalah KLU, $0^\circ$ ekuator, dan $-90^\circ$ KLS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak kutub utara (North Polar Distance, NPD) selalu bernilai $90^\circ-\delta\in[0^\circ,180^\circ]$, berlaku pula untuk benda berdeklinasi negatif (NPD $>90^\circ$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah bintang di deklinasi $\delta=-20^\circ$ memiliki NPD $=90^\circ-(-20^\circ)=110^\circ$. Latihan: tentukan $\delta$ jika jarak kutub utara sebuah bintang adalah $132^\circ$. (Kunci: $\delta = 90^\circ - 132^\circ = -42^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan perubahan deklinasi akibat presesi maupun orbit Matahari (dibahas di Bab 9 dan 14).</p>
  <h4>Keterkaitan</h4><p>Sisi $90^\circ-\delta$ menjadi pasangan kunci sisi $90^\circ-\phi$ pada Bab 6. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $|\delta|$ tanpa tanda saat memasukkan nilai ke $\sin\delta$ di belahan selatan.</p>
  </details>
  <details>
  <summary><h3>B. Asensio rekta dan titik ekuinoks Maret</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan acuan bujur langit yang berputar bersama bintang sehingga koordinat katalog relatif stabil sepanjang tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan asensio rekta $\alpha$ dalam satuan jam maupun derajat serta arah peningkatannya ke timur.</p>
  <h4>Poin bahasan</h4><ul><li>Titik Aries / ekuinoks Maret ($\Upsilon$) sebagai perpotongan ekuator langit dan ekliptika.</li> <li>Arah pengukuran $\alpha$ ke timur berlawanan arah gerak semu harian.</li> <li>Rentang $\alpha\in[0^\text{j},24^\text{j})$ atau $[0^\circ,360^\circ)$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Asensio rekta $\alpha$ adalah sudut sepanjang ekuator langit dari titik $\Upsilon$ ke timur hingga kaki lingkaran jam benda langit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $\alpha$ diukur ke timur, bintang dengan $\alpha$ lebih besar selalu melintasi meridian pengamat lebih lambat daripada bintang dengan $\alpha$ lebih kecil. Selisih $\Delta\alpha=1^\text{j}$ berarti transit lebih lambat $1$ jam sideris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang A ($\alpha=02^\text{j}00^\text{m}$) melintas meridian $2$ jam sideris lebih awal daripada bintang B ($\alpha=04^\text{j}00^\text{m}$). Latihan: jika bintang X memiliki $\alpha=23^\text{j}30^\text{m}$ dan bintang Y $\alpha=01^\text{j}00^\text{m}$, mana yang lebih dulu transit? (Kunci: bintang X lebih dulu sebesar $1^\text{j}30^\text{m}$ sideris.)</p>
  <h4>Batas Cakupan</h4><p>Pergeseran lambat titik $\Upsilon$ akibat presesi dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan waktu sideris lokal untuk menghasilkan sudut waktu di Bab 5. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Mengukur asensio rekta ke barat mengikuti gerak harian bintang, sehingga tertukar tanda dengan sudut waktu.</p>
  </details>
  <details>
  <summary><h3>C. Sudut waktu lokal (hour angle)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan koordinat bujur sesaat relatif terhadap meridian pengamat yang menjadi penggerak utama posisi harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tanda dan besar sudut waktu $H$ dari posisi benda langit di timur atau barat meridian.</p>
  <h4>Poin bahasan</h4><ul><li>Acuan nol $H=0^\text{j}$ tepat pada meridian atas pengamat.</li> <li>Konvensi tanda: $H>0$ di barat (setelah transit), $H<0$ di timur (sebelum transit).</li> <li>Rentang ekivalen $H\in[-12^\text{j},+12^\text{j}]$ atau $[0^\text{j},24^\text{j})$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut waktu lokal $H$ (LHA) adalah sudut dihedral di kutub langit antara meridian atas pengamat dan lingkaran jam benda langit, bertambah ke barat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju perubahan $H$ terhadap waktu surya adalah $\approx 15{,}04107^\circ/\text{jam}$ (tepat $15^\circ/\text{jam}$ sideris). Jika $H>180^\circ$, kurangi $360^\circ$ untuk memperoleh sudut bertanda di timur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua jam sideris sebelum melintasi meridian, bintang berada di timur dengan $H=-2^\text{j}=-30^\circ$ (atau $LHA=330^\circ$). Latihan: nyatakan $H=+19^\text{j}$ dalam bentuk bertanda $[-12^\text{j},+12^\text{j}]$ dan derajat. (Kunci: $-5^\text{j}=-75^\circ$, di timur meridian.)</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan waktu sideris (dibahas di Bab 5).</p>
  <h4>Keterkaitan</h4><p>Menjadi sudut kutub $P$ di segitiga paralaktik Bab 6. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda positif/negatif $H$ sehingga posisi timur terhitung berada di barat.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan sistem ekuator jam (I) dan katalog (II)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum fungsi masing-masing sistem koordinat ekuator dalam alur pengamatan dan pembuatan peta bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih pasangan $(H,\delta)$ atau $(\alpha,\delta)$ sesuai jenis persoalan astronomi.</p>
  <h4>Poin bahasan</h4><ul><li>Sistem Ekuator I $(H,\delta)$: tergantung lokasi &amp; waktu, cocok untuk segitiga paralaktik.</li> <li>Sistem Ekuator II $(\alpha,\delta)$: bebas lokasi &amp; waktu harian, cocok untuk katalog.</li> <li>Peran $\delta$ yang identik pada kedua sistem.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sistem I menghubungkan bola langit dengan meridian lokal melalui $H$. Sistem II mengunci titik nol pada ekuinoks Maret $\Upsilon$ agar posisi bintang konstan pada epok tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja standar: ambil $(\alpha,\delta)$ dari katalog $\to$ hitung $\mathrm{LST}$ pengamat $\to$ peroleh $H=\mathrm{LST}-\alpha$ $\to$ selesaikan segitiga paralaktik untuk $(a, A)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: almanak bintang mencantumkan Vega ($\alpha\approx 18^\text{j}37^\text{m}, \delta\approx +38^\circ 47'$), bukan sudut waktunya. Latihan: pasangan koordinat mana yang berubah terus-menerus setiap menit akibat rotasi Bumi: $(H,\delta)$ atau $(\alpha,\delta)$? (Kunci: $(H,\delta)$, karena $H$ bertambah $15^\circ$ per jam sideris.)</p>
  <h4>Batas Cakupan</h4><p>Pengantar konversi ke sistem ekliptika ditunda ke Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep koordinat katalog dengan waktu sideris Bab 5. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $\alpha$ langsung ke rumus hukum kosinus ketinggian sebagai pengganti sudut waktu $H$.</p>
  </details>
  <details>
  <summary><h3>E. Bintang sirkumpolar dan syarat visibilitas lintang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara analitis bintang mana yang tidak pernah terbenam, tidak pernah terbit, atau terbit-terbenam dari lintang pengamat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji status visibilitas bintang hanya dari pasangan $(\phi, \delta)$ dan menghitung tinggi transit atas/bawahnya.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat selalu di atas horizon (sirkumpolar): $|\phi + \delta| > 90^\circ$ dan $\phi\delta > 0$.</li> <li>Syarat tidak pernah terbit: $|\phi - \delta| > 90^\circ$ dan $\phi\delta < 0$.</li> <li>Ketinggian kulminasi atas dan kulminasi bawah bintang sirkumpolar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bintang sirkumpolar memiliki lintasan harian seluruhnya di atas horizon astronomi ($a_{\min} > 0^\circ$). Batas geometris mengabaikan refraksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\phi>0$ dan $\delta>0$: syarat sirkumpolar ialah $\delta > 90^\circ - \phi$. Tinggi minimum saat transit bawah adalah $a_{\min}=\phi+\delta-90^\circ$; tinggi maksimum saat transit atas $a_{\max}=90^\circ-(\phi-\delta)$ (bila $\delta<\phi$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di London ($\phi=51{,}5^\circ$ LU), batas sirkumpolar utara adalah $\delta > 90^\circ - 51{,}5^\circ = +38{,}5^\circ$. Vega ($\delta\approx +38{,}8^\circ$) nyaris sirkumpolar dengan $a_{\min}=51{,}5+38{,}8-90=0{,}3^\circ$. Latihan: apakah bintang dengan $\delta=-45^\circ$ pernah terbit di Jakarta ($\phi=-6{,}2^\circ$)? (Kunci: ya, dan bahkan sirkumpolar hanya bila $\delta < -83{,}8^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai horizon astronomi geometris tanpa efek refraksi $34'$.</p>
  <h4>Keterkaitan</h4><p>Diperluas dengan perhitungan sudut waktu terbit-terbenam di Bab 8. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bintang dengan deklinasi positif selalu terbit di setiap lintang selatan tanpa cek syarat $90^\circ-|\phi|$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Waktu Sideris dan Hubungannya dengan Sudut Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan jam pengamat dengan rotasi Bumi terhadap bintang jauh agar sudut waktu $H$ dapat dihitung dari jam sipil/UTC.</p>
  <details>
  <summary><h3>A. Hari sideris versus hari surya rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan selisih sekitar $3^\text{m}56^\text{s}$ per hari antara rotasi Bumi terhadap bintang dan terhadap Matahari rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan penyebab geometris perbedaan panjang hari sideris dan mengonversi selang waktu di antara keduanya.</p>
  <h4>Poin bahasan</h4><ul><li>Gerak orbit Bumi sekitar $0{,}9856^\circ/\text{hari}$ ke timur di ekliptika.</li> <li>Bumi harus berputar tambahan $\approx 0{,}9856^\circ$ agar Matahari kembali ke meridian.</li> <li>Rasio konversi $1$ hari sideris $= 0{,}99726957$ hari surya rata-rata.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hari sideris adalah selang antara dua transit berurutan titik $\Upsilon$ ($23^\text{j}56^\text{m}04{,}09^\text{s}$ waktu surya rata-rata). Hari surya rata-rata adalah tepat $24^\text{j}$ waktu surya rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi selang: $\Delta t_{\text{sid}} = 1{,}00273791 \times \Delta t_{\text{surya}}$. Selisih $\approx 3^\text{m}55{,}91^\text{s}$ per hari surya menyebabkan bintang terbit sekitar $4$ menit lebih awal setiap malam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selang $10$ jam surya setara dengan $10 \times 1{,}00273791 = 10{,}02738^\text{j} = 10^\text{j}01^\text{m}38{,}6^\text{s}$ sideris. Latihan: berapa jam sideris dalam $24$ jam surya rata-rata? (Kunci: $24{,}06571^\text{j}\approx 24^\text{j}03^\text{m}56{,}6^\text{s}$.)</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan perbedaan sangat kecil antara UT1, UTC, dan TT yang hanya relevan pada ketelitian sub-detik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan GMST dan LST pada Subbab 5B. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menghitung selang sudut waktu bintang dengan tepat $15^\circ/\text{jam surya}$ untuk jangka waktu berjam-jam tanpa faktor $1{,}002738$.</p>
  </details>
  <details>
  <summary><h3>B. Waktu sideris Greenwich (GMST) dan lokal (LST)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan definisi waktu sideris sebagai sudut waktu titik ekuinoks Maret serta hubungannya dengan bujur pengamat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung LST dari GMST dan bujur geografis pengamat dengan konvensi tanda bujur yang konsisten.</p>
  <h4>Poin bahasan</h4><ul><li>GMST sebagai sudut waktu lokal titik $\Upsilon$ di meridian Greenwich ($\lambda=0^\circ$).</li> <li>Rumus geser bujur $\mathrm{LST} = (\mathrm{GMST} + \lambda_{\text{timur}}/15)\bmod 24^\text{j}$.</li> <li>Perubahan GMST pada $0^\text{j}$ UT dari satu hari ke hari berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bujur $\lambda$ diukur positif ke Timur dari Greenwich (sehingga Indonesia bagian Barat $+105^\circ$ / $+7^\text{j}$). LST selalu berada dalam rentang $[0^\text{j}, 24^\text{j})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi bujur: $\lambda^\text{j}=\lambda^\circ/15$. Tambahkan ke GMST untuk bujur timur, kurangkan untuk bujur barat, lalu ambil modulo $24^\text{j}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\mathrm{GMST}=06^\text{j}30^\text{m}$ dan pengamat berada di Jakarta ($\lambda=+106{,}85^\circ\approx +7^\text{j}07^\text{m}24^\text{s}$ BT), maka $\mathrm{LST}=06^\text{j}30^\text{m}+07^\text{j}07^\text{m}24^\text{s}=13^\text{j}37^\text{m}24^\text{s}$. Latihan: hitung LST di New York ($\lambda=-74{,}0^\circ$) saat GMST $=02^\text{j}00^\text{m}$. (Kunci: $02^\text{j} - 04^\text{j}56^\text{m} = 21^\text{j}04^\text{m}$ hari sebelumnya.)</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai GMST rata-rata; perbedaan ke GAST (persamaan ekuinoks/nutasi) dibahas ringkas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Langsung dipasangkan dengan asensio rekta pada Subbab 5C. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Salah tanda bujur timur/barat sehingga LST meleset hingga belasan jam.</p>
  </details>
  <details>
  <summary><h3>C. Relasi fundamental $H = \mathrm{LST} - \alpha$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan memverifikasi persamaan penghubung antara waktu sideris, asensio rekta katalog, dan sudut waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $H$, $\mathrm{LST}$, atau $\alpha$ apabila dua besaran lainnya diketahui, lengkap dengan interpretasi timur/barat.</p>
  <h4>Poin bahasan</h4><ul><li>Interpretasi geometris: saat bintang transit ($H=0$), $\mathrm{LST}=\alpha$.</li> <li>Normalisasi hasil ke rentang $[-12^\text{j},+12^\text{j}]$ untuk mengetahui arah timur/barat.</li> <li>Kegunaan membalik rumus untuk menentukan $\alpha$ bintang baru dari transit meridian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut waktu lokal $H$ diukur dari meridian atas ke barat; $\mathrm{LST}$ adalah sudut waktu $\Upsilon$ ke barat; $\alpha$ adalah busur dari $\Upsilon$ ke timur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inti: $H = \mathrm{LST} - \alpha$. Jika $H < -12^\text{j}$ tambah $24^\text{j}$; jika $H > +12^\text{j}$ kurangi $24^\text{j}$. Untuk derajat, kalikan $H$ (jam) dengan $15^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\mathrm{LST}=13^\text{j}37^\text{m}$, bintang dengan $\alpha=15^\text{j}00^\text{m}$ memiliki $H=-1^\text{j}23^\text{m}=-20{,}75^\circ$ (belum transit, di sebelah timur). Latihan: hitung $H$ dalam derajat jika $\mathrm{LST}=05^\text{j}10^\text{m}$ dan $\alpha=03^\text{j}40^\text{m}$. (Kunci: $H=+1^\text{j}30^\text{m}=+22{,}5^\circ$, di barat.)</p>
  <h4>Batas Cakupan</h4><p>Untuk Matahari/planet, $\alpha$ berubah terhadap waktu sehingga perlu iterasi ringan atau efemeris sesaat.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan wajib dari katalog menuju Bab 6–7. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Menulis $H=\alpha-\mathrm{LST}$ sehingga arah timur dan barat terbalik.</p>
  </details>
  <details>
  <summary><h3>D. Perataan waktu (Equation of Time) dan waktu surya sejati</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan waktu surya rata-rata lokal (LMT) dengan posisi nyata Matahari di langit (waktu surya sejati / LAT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan dua penyebab fisis perataan waktu serta mengonversi waktu zona (WIB/WITA/WIT) ke sudut waktu Matahari.</p>
  <h4>Poin bahasan</h4><ul><li>Dua komponen: eksentrisitas orbit Bumi ($e\approx 0{,}0167$) dan kemiringan sumbu ($\varepsilon\approx 23{,}44^\circ$).</li> <li>Rentang nilai perataan waktu $EoT$ sekitar $-14^\text{m}$ (Februari) hingga $+16^\text{m}$ (November).</li> <li>Konversi dari jam zona standar ke $H_\odot$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perataan waktu didefinisikan sebagai $\mathrm{EoT} = \mathrm{LAT} - \mathrm{LMT} = \alpha_{\text{mean}} - \alpha_{\text{true}}$ (perhatikan variasi tanda di beberapa buku).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menuju sudut waktu Matahari: $\mathrm{LMT} = t_{\text{zona}} + (\lambda - \lambda_{\text{zona}})/15$, lalu $\mathrm{LAT} = \mathrm{LMT} + \mathrm{EoT}$, dan $H_\odot = 15(\mathrm{LAT}-12)$ derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($\lambda=106{,}85^\circ$, zona WIB $\lambda_0=105^\circ$), koreksi bujur adalah $+1{,}85^\circ/15=+7{,}4^\text{m}$. Bila $t_{\text{WIB}}=12^\text{j}00^\text{m}$ dan $\mathrm{EoT}=+5{,}0^\text{m}$, maka $\mathrm{LAT}=12^\text{j}12{,}4^\text{m}$ dan $H_\odot=+3{,}1^\circ$. Latihan: hitung $H_\odot$ saat $t_{\text{WIB}}=11^\text{j}40^\text{m}$ di Bandung ($\lambda=107{,}6^\circ$) bila $\mathrm{EoT}=-3{,}0^\text{m}$. (Kunci: koreksi bujur $+10{,}4^\text{m}$, LAT $=11^\text{j}47{,}4^\text{m}$, $H_\odot=-3{,}15^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan nilai $\mathrm{EoT}$ dari almanak; penurunan deret harmonik lengkap berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Sangat krusial untuk penentuan waktu (Bab 12) dan waktu bayangan kiblat (Bab 19). (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Mengira Matahari selalu tepat berada di meridian lokal pukul $12{,}00$ jam zona standar.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung waktu transit meridian benda langit</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur menentukan saat tepat sebuah bintang atau Matahari melintasi meridian atas pengamat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu lokal dan waktu universal (UT) saat sebuah benda langit mengalami kulminasi atas.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat kulminasi atas: $\mathrm{LST}=\alpha$ sehingga $\mathrm{GMST}=\alpha-\lambda_{\text{timur}}/15$.</li> <li>Konversi selisih sideris terhadap $\mathrm{GMST}_0$ menjadi waktu UT dengan faktor $0{,}99726957$.</li> <li>Kasus waktu kulminasi Matahari rata-rata (transit tengah hari lokal).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Transit meridian terjadi saat $H=0^\text{j}$. Selisih waktu sideris positif diukur ke depan dari $\mathrm{GMST}_0$ pada $0^\text{j}$ UT tanggal pengamatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung $\Delta S=(\alpha - \lambda^\text{j} - \mathrm{GMST}_0)\bmod 24^\text{j}$. Waktu transit UT adalah $\mathrm{UT}=0{,}99726957\times \Delta S$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\alpha=10^\text{j}00^\text{m}$, $\lambda^\text{j}=+7^\text{j}$, dan $\mathrm{GMST}_0=01^\text{j}00^\text{m}$, maka $\Delta S=(10-7-1)=2^\text{j}00^\text{m}$ sideris, sehingga transit UT $=2\times 0{,}99727=1{,}9945^\text{j}\approx 01^\text{j}59^\text{m}40^\text{s}$ UT. Latihan: berapa jam WIB (UTC+7) hasil tersebut? (Kunci: $08^\text{j}59^\text{m}40^\text{s}$ WIB.)</p>
  <h4>Batas Cakupan</h4><p>Untuk Bulan yang bergerak cepat ($\approx 0{,}5^\circ/\text{jam}$), diperlukan iterasi posisi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persiapan pengamatan lintang transit meridian pada Bab 11. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan selisih sideris dengan $0{,}99727$ sehingga waktu transit bergeser hampir $4$ menit per $24$ jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Segitiga Paralaktik (Segitiga Astronomi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun segitiga bola paling sentral dalam astronomi sferis yang mengaitkan sistem ekuator dengan sistem horizontal.</p>
  <details>
  <summary><h3>A. Simpul P-Z-X dan panjang ketiga sisi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ketiga titik sudut dan sisi segitiga paralaktik dari koordinat lintang, deklinasi, dan ketinggian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggambar segitiga paralaktik secara tepat di kedua belahan Bumi serta melabeli sisi dan sudutnya.</p>
  <h4>Poin bahasan</h4><ul><li>Tiga simpul: Kutub Langit ($P$), Zenit ($Z$), dan Benda Langit ($X$).</li> <li>Tiga sisi busur: kolintang ($PZ=90^\circ-\phi$), jarak kutub ($PX=90^\circ-\delta$), jarak zenit ($ZX=90^\circ-a$).</li> <li>Kasus degenerasi saat benda berada tepat di meridian atau di kutub.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam konvensi Belahan Utara dipakai $P=\text{KLU}$. Setiap sisi berada pada $[0^\circ,180^\circ]$ sehingga benda berdeklinasi selatan tetap memakai $90^\circ-\delta>90^\circ$ secara valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai tiga sudut dalam: sudut di $P$ adalah $|H|$, sudut di $Z$ adalah azimut dari Utara ($A$ bila $H<0$, $360^\circ-A$ bila $H>0$), dan sudut di $X$ adalah sudut paralaktik $q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pengamat $\phi=+35^\circ$ dan bintang $\delta=+15^\circ$, panjang sisi $PZ=55^\circ$ dan $PX=75^\circ$. Latihan: tentukan $PX$ bagi bintang $\delta=-23{,}44^\circ$ menggunakan kutub KLU. (Kunci: $90^\circ-(-23{,}44^\circ)=113{,}44^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian umum hukum segitiga sferis dari Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar semua rumus transformasi pada Bab 7 dan Bab 8. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Menggambar sisi $PX=90^\circ-|\delta|$ untuk bintang selatan ketika simpul kutub tetap KLU.</p>
  </details>
  <details>
  <summary><h3>B. Sudut dalam segitiga: sudut waktu, azimut, dan paralaktik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna geometris sudut paralaktik $q$ serta hubungannya dengan rotasi medan pandang teleskop alt-azimut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut paralaktik $q$ dan menafsirkan arah miring piringan benda langit terhadap horizon.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi sudut paralaktik $q$ antara lingkaran jam dan lingkaran vertikal di $X$.</li> <li>Nilai $q=0^\circ$ saat transit meridian atas dan tanda $q$ sebelum/sesudah transit.</li> <li>Dampak perubahan $q$ terhadap rotasi medan foto astrofotografi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut paralaktik $q$ bernilai negatif sebelum transit (timur) dan positif setelah transit (barat) menurut konvensi standar Meeus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus stabil `atan2`: $\tan q = \dfrac{\sin H}{\tan\phi\cos\delta - \sin\delta\cos H}$. Nilai $q$ dipakai untuk mengetahui kemiringan sabit Bulan terhadap horizon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat sebuah bintang melintas tepat di meridian atas ($H=0$), $\sin H=0$ sehingga $q=0^\circ$ (lingkaran jam berimpit dengan lingkaran vertikal). Latihan: bagaimana tanda $q$ saat bintang berada di timur ($H=-30^\circ$) di Belahan Utara dengan $\delta=0^\circ$? (Kunci: $\tan q = \sin(-30^\circ)/\tan\phi < 0$, sehingga $q<0$.)</p>
  <h4>Batas Cakupan</h4><p>Analisis kamera derotator optik penuh berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tiga sudut segitiga $P$-$Z$-$X$ untuk pemeriksaan hukum sinus. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap sumbu utara-selatan peta bintang selalu tegak lurus terhadap horizon pada saat selain transit.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan hukum kosinus sferis untuk ketinggian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus standar $\sin a$ dari hukum kosinus sisi segitiga paralaktik dan memeriksa kasus batasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan persamaan ketinggian dari nol dan memvalidasi hasilnya di kasus ekuator dan transit.</p>
  <h4>Poin bahasan</h4><ul><li>Penerapan $\cos(ZX)=\cos(PZ)\cos(PX)+\sin(PZ)\sin(PX)\cos H$.</li> <li>Substitusi identitas kofungsi $\cos(90^\circ-x)=\sin x$ dan $\sin(90^\circ-x)=\cos x$.</li> <li>Uji batas: $H=0$, $\phi=0$, dan $\delta=\pm 90^\circ$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan dasar ketinggian: $\sin a = \sin\phi\sin\delta + \cos\phi\cos\delta\cos H$. Karena $\cos(-H)=\cos H$, ketinggian simetris terhadap meridian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $a\in[-90^\circ,+90^\circ]$, fungsi `arcsin` tidak memiliki ambiguitas kuadran untuk $a$. Nilai argumen wajib dijepit (*clamp*) ke $[-1, +1]$ terhadap galat pembulatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Jakarta ($\phi=-6{,}2^\circ$), solstis Juni ($\delta=+23{,}44^\circ$), dan $H=+30^\circ$: $\sin a = \sin(-6{,}2^\circ)\sin(23{,}44^\circ)+\cos(-6{,}2^\circ)\cos(23{,}44^\circ)\cos(30^\circ)=0{,}7470$, jadi $a=48{,}33^\circ$. Latihan: cek rumus untuk $\phi=0^\circ, \delta=0^\circ, H=60^\circ$. (Kunci: $\sin a=0{,}5$, jadi $a=30{,}00^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Menghasilkan ketinggian geometris murni tanpa refraksi.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung di Bab 7, 8, dan 12. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Lupa menjepit argumen `arcsin` ke $[-1,1]$ saat objek tepat di zenit/nadir pada komputasi titik-mengambang.</p>
  </details>
  <details>
  <summary><h3>D. Penurunan hukum sinus dan kosinus untuk azimut</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dua ekspresi trigonometri untuk komponen arah azimut $A$ dari segitiga paralaktik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rumus azimut yang bebas dari pembagian nol dan menentukan komponen pembilang serta penyebutnya.</p>
  <h4>Poin bahasan</h4><ul><li>Hukum sinus: $\sin A = -\dfrac{\cos\delta\sin H}{\cos a}$.</li> <li>Hukum kosinus sisi $PX$: $\cos A = \dfrac{\sin\delta - \sin\phi\sin a}{\cos\phi\cos a}$.</li> <li>Kombinasi bebas-$a$ menggunakan rumus empat unsur (kotangen).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada konvensi Utara searah jarum jam: tanda minus pada $\sin A$ memastikan objek di barat ($H>0$) memiliki komponen $\sin A<0$ (kuadran III–IV, yaitu $180^\circ < A < 360^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspresi tanpa $a$ yang paling stabil: $y = -\cos\delta\sin H$, $x = \sin\delta\cos\phi - \cos\delta\sin\phi\cos H$, lalu $A = \operatorname{atan2}(y, x)\bmod 360^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($\phi=-6{,}2^\circ, \delta=+23{,}44^\circ, H=+30^\circ$): $y=-0{,}4587$, $x=+0{,}4813$, sehingga $\operatorname{atan2}(y,x)=-43{,}63^\circ\equiv 316{,}37^\circ$ (Barat Laut). Latihan: tentukan $A$ saat $\phi=0^\circ, \delta=0^\circ, H=+60^\circ$. (Kunci: $y=-0{,}8660, x=0$, sehingga $A=270{,}00^\circ$, tepat Barat.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas azimut terhadap benda langit di tepat zenit ($\cos a=0$).</p>
  <h4>Keterkaitan</h4><p>Bentuk `atan2` ini dipakai konsisten di Bab 7 dan Bab 19. (Rujukan: Meeus, 1998; USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `arcsin` saja untuk mencari $A$, sehingga objek di utara-barat dan selatan-barat tertukar.</p>
  </details>
  <details>
  <summary><h3>E. Mengatasi ambiguitas kuadran dengan atan2</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kegagalan `acos`/`asin`/`atan` satu-argumen dengan keamanan `atan2(y, x)` dalam empat kuadran penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki perhitungan azimut dan sudut waktu yang meleset kuadran menggunakan tanda pembilang dan penyebut.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa `acos` gagal membedakan $A$ dan $360^\circ-A$.</li> <li>Mengapa `asin` gagal membedakan $A$ dan $180^\circ-A$.</li> <li>Pemetaan tanda $(x, y)$ ke kuadran I–IV pada fungsi `atan2`.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $\operatorname{atan2}(y,x)\in(-180^\circ,+180^\circ]$ memanfaatkan tanda kedua argumen secara terpisah untuk menentukan sudut unik di satu putaran penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika nilai `atan2` negatif dan dikehendaki rentang $[0^\circ,360^\circ)$, tambahkan $360^\circ$. Jangan membagi $y$ dengan $x$ sebelum memeriksa tanda $x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $y=-0{,}5$ dan $x=-0{,}5$, `atan(y/x)` memberi $+45^\circ$ (salah kuadran), sedangkan `atan2(-0.5, -0.5)` memberi $-135^\circ\equiv 225^\circ$ (benar, kuadran III). Latihan: ubah `atan2(+0.5, -0.5)` ke rentang $[0^\circ, 360^\circ)$. (Kunci: $135^\circ$, kuadran II.)</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas penanganan kuadran pada bola; singularitas titik zenit dibahas di Bab 7B.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebiasaan standar seluruh algoritma pada Bab 7, 9, dan 19. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\tan A = y/x$ lalu memanggil `arctan` tanpa koreksi $+180^\circ$ saat $x<0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Transformasi Koordinat Ekuator ke Horizontal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan algoritma dua arah antara $(\delta, H)$ dan $(a, A)$ beserta uji stabilitas numerik dan verifikasi bolak-balik.</p>
  <details>
  <summary><h3>A. Algoritma maju $(\delta, H, \phi) \to (a, A)$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur komputasi siap pakai dari data katalog dan waktu lokal menuju sudut bidik teleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan seluruh langkah konversi maju tanpa melewati pemeriksaan domain maupun normalisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Input wajib: lintang $\phi$, deklinasi $\delta$, dan sudut waktu lokal $H$.</li> <li>Komputasi simultan $a$ dan $A$ dengan `asin` terjepit dan `atan2`.</li> <li>Format pelaporan keluaran dalam derajat-menit atau derajat desimal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Semua sudut diubah ke radian sebelum pemanggilan fungsi trigonometri, lalu dikembalikan ke derajat. Normalisasi $A\in[0^\circ,360^\circ)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) $\sin a = \sin\phi\sin\delta + \cos\phi\cos\delta\cos H$; (2) $a=\arcsin(\operatorname{clamp}(\sin a,-1,1))$; (3) $y=-\cos\delta\sin H$, $x=\sin\delta\cos\phi-\cos\delta\sin\phi\cos H$; (4) $A=\operatorname{atan2}(y,x)\bmod 360^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lintang utara $\phi=+35{,}0^\circ$, objek $\delta=+15{,}0^\circ$, $H=-45{,}0^\circ$ (timur): $a=45{,}07^\circ$ dan $A=104{,}74^\circ$. Latihan: ulangi perhitungan bila $H=+45{,}0^\circ$ (barat). (Kunci: $a=45{,}07^\circ$ tetap, sedangkan $A=360^\circ-104{,}74^\circ=255{,}26^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Menghasilkan posisi geometris; refraksi belum diterapkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin hitung utama bagi Bab 8 dan Bab 17. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai tanda minus pada $H$ untuk benda di timur meridian sehingga memperoleh azimut cerminnya.</p>
  </details>
  <details>
  <summary><h3>B. Kestabilan numerik dekat zenit dan kutub</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi degenerasi ketika $\cos a\approx 0$ atau $\cos\phi\approx 0$ agar program tidak menghasilkan `NaN` atau lonjakan acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali batas kestabilan numerik rumus standar dan menangani kasus tepat di zenit atau kutub geografis.</p>
  <h4>Poin bahasan</h4><ul><li>Perilaku `asin` ketika $\sin a \approx 1$ (kehilangan resolusi sudut).</li> <li>Indeterminasi azimut tepat di zenit ($z=0^\circ$) dan di kutub ($\phi=\pm 90^\circ$).</li> <li>Solusi vektor atau rumus haversine untuk jarak zenit kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada $\sin a = 1 - \epsilon$, galat $\epsilon$ kecil menyebabkan perubahan $\Delta a \approx \sqrt{2\epsilon}$. Jadi sudut dekat $90^\circ$ lebih baik dihitung dari $\operatorname{atan2}(\sin a, \sqrt{x^2+y^2})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan batas ambang: bila $z<0{,}01^\circ$ (sangat dekat zenit), tandai azimut sebagai tidak terdefinisi/sensitif alih-alih melaporkan angka acak dari derau pembulatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi pengamat di Jakarta saat Matahari melintas hampir tepat di zenit ($\delta\approx -6{,}2^\circ, H\approx 0^\circ$), perubahan $H$ sebesar $0{,}2^\circ$ dapat memutar azimut sebesar puluhan derajat. Latihan: mengapa rumus $\cos A=(\sin\delta-\sin\phi\sin a)/(\cos\phi\cos a)$ gagal di Kutub Utara? (Kunci: karena $\cos\phi=\cos 90^\circ=0$ menyebabkan pembagian nol.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kuaternion antariksa penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan dengan analisis sensitivitas galat di Bab 15. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Mempercayai digit desimal azimut ketika benda langit berada $0{,}001^\circ$ dari zenit.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma balik $(a, A, \phi) \to (\delta, H)$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus simetris untuk mengidentifikasi benda langit dari pengukuran lapangan ketinggian dan azimut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi data teodolit $(a, A)$ kembali menjadi koordinat $(\delta, H)$ lalu mencari $\alpha = \mathrm{LST} - H$.</p>
  <h4>Poin bahasan</h4><ul><li>Hukum kosinus untuk $\delta$ dari $(a, A, \phi)$.</li> <li>Hukum `atan2` untuk sudut waktu $H$ dari $(a, A, \phi)$.</li> <li>Identifikasi katalog menggunakan $\alpha = \mathrm{LST} - H$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Simetri segitiga paralaktik memungkinkan penukaran peran antara $(a, A)$ dan $(\delta, H)$ karena kedua sudut diukur pada sistem yang saling refleksif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus balik: $\sin\delta = \sin\phi\sin a + \cos\phi\cos a\cos A$, kemudian $y = -\cos a\sin A$, $x = \sin a\cos\phi - \cos a\sin\phi\cos A$, dan $H = \operatorname{atan2}(y, x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data $\phi=+35{,}0^\circ, a=45{,}07^\circ, A=104{,}74^\circ$, diperoleh $\delta=+15{,}00^\circ$ dan $H=-45{,}00^\circ$. Latihan: jika bintang tepat di titik Utara horizon ($a=0^\circ, A=0^\circ$) bagi pengamat $\phi=+40^\circ$, hitung $\delta$ dan $H$. (Kunci: $\sin\delta=\cos 40^\circ\implies \delta=+50^\circ$, $H=180^\circ$, transit bawah.)</p>
  <h4>Batas Cakupan</h4><p>Untuk identifikasi akurat dari lapangan, $a$ wajib sudah dikoreksi dari refraksi atmosfer dan dip.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebalikan verifikasi bagi Subbab 7A dan mendukung penentuan waktu di Bab 12. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Memasukkan ketinggian tampak langsung tanpa reduksi refraksi saat mencari $\alpha$ bintang rendah.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi bolak-balik (round-trip check)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun uji konsistensi wajib agar kesalahan tanda, radian/derajat, atau kuadran terdeteksi seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pengujian *round-trip* dengan toleransi residu sudut tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Alur uji: $(\delta, H) \to (a, A) \to (\delta', H')$.</li> <li>Perhitungan selisih absolut $|\delta'-\delta|$ dan $|H'-H|$ modulo $360^\circ$.</li> <li>Invarian hukum sinus $\sin A/\cos\delta = -\sin H/\cos a$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji *round-trip* dinyatakan lulus bila galat kembali lebih kecil dari $10^{-6}$ derajat (komputasi) atau $0{,}02^\circ$ (pembulatan dua desimal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selain *round-trip*, periksa identitas vektor satuan $\hat{r}_{\text{ENU}}$ untuk memastikan $\|\hat{r}\|=1$ dengan selisih $<10^{-12}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil Subbab 7A ($a=45{,}07^\circ, A=104{,}74^\circ$) dikembalikan pada 7C menghasilkan $\delta'=15{,}00^\circ, H'=-45{,}00^\circ$ (selisih $0{,}00^\circ$). Latihan: jika uji kembali memberi $H'=+45^\circ$ padahal awal $H=-45^\circ$, galat apa yang paling mungkin terjadi? (Kunci: tanda minus pada komponen $y=-\cos\delta\sin H$ terlewat.)</p>
  <h4>Batas Cakupan</h4><p>Uji *round-trip* memeriksa aljabar kode, bukan kebenaran input efemeris dari almanak.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai protokol audit di Bab 18. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa ketinggian $a$ tanpa memvalidasi kesesuaian kuadran azimut $A$.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan lintasan lintang tropis dan lintang menengah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbedaan visual dan numerik gerak harian benda langit antara pengamat dekat khatulistiwa dan lintang sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi sudut kemiringan terbit serta rentang azimut transit dari nilai $\phi$ dan $\delta$.</p>
  <h4>Poin bahasan</h4><ul><li>Sudut kemiringan lintasan terhadap horizon sebesar $90^\circ-|\phi|$.</li> <li>Posisi kulminasi utara vs. selatan saat $\delta > \phi$ versus $\delta < \phi$.</li> <li>Pergantian musim bayangan tengah hari di lintang tropis ($|\phi|<23{,}44^\circ$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Di lintang tropis, Matahari melintas di utara zenit pada sebagian tahun ($\delta > \phi$) dan di selatan zenit pada bagian lain ($\delta < \phi$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan arah kulminasi atas: jika $\delta > \phi$, benda melintas di sebelah Utara zenit ($A=0^\circ$); jika $\delta < \phi$, benda melintas di sebelah Selatan zenit ($A=180^\circ$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($\phi=-6{,}2^\circ$), saat solstis Juni ($\delta=+23{,}44^\circ$), Matahari kulminasi di Utara dengan $a_{\max}=90^\circ-(23{,}44-(-6{,}2))=60{,}36^\circ$. Latihan: tentukan tinggi dan arah kulminasi atas Matahari di Jakarta saat solstis Desember ($\delta=-23{,}44^\circ$). (Kunci: di Selatan, $a_{\max}=90^\circ-17{,}24^\circ=72{,}76^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi cuaca maupun durasi senja (terbit-terbenam di Bab 8).</p>
  <h4>Keterkaitan</h4><p>Memberikan intuisi geografis bagi perhitungan Rashd al-Qiblah pada Bab 19. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan Matahari selalu berada di arah Selatan saat tengah hari seperti di lintang utara menengah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Fenomena Terbit, Transit, dan Terbenam Benda Langit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus sudut waktu dan azimut saat benda langit memotong horizon, termasuk koreksi refraksi dan semidiameter.</p>
  <details>
  <summary><h3>A. Sudut waktu terbit dan terbenam geometris</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus standar $H_0$ saat pusat benda langit tepat berada di horizon astronomi ($a=0^\circ$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung setengah busur siang/visibilitas geometris untuk sembarang pasangan $(\phi, \delta)$ yang memenuhi syarat terbit.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi $a=0^\circ$ pada rumus ketinggian: $\cos H_0 = -\tan\phi\tan\delta$.</li> <li>Syarat eksistensi solusi real: $|-\tan\phi\tan\delta| \le 1$.</li> <li>Interpretasi dua akar: terbit ($-H_0$) dan terbenam ($+H_0$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut waktu terbit-terbenam geometris $H_0\in[0^\circ,180^\circ]$ adalah setengah durasi benda di atas horizon astronomi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $c = -\tan\phi\tan\delta$. Jika $c < -1$, benda sirkumpolar (selalu di atas). Jika $c > 1$, benda tak pernah terbit. Jika $|c|\le 1$, $H_0 = \arccos(c)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($\phi=-6{,}2^\circ$) saat solstis Juni ($\delta=+23{,}44^\circ$), $c=-\tan(-6{,}2^\circ)\tan(23{,}44^\circ)=+0{,}0471$, sehingga $H_0=87{,}30^\circ$ ($5^\text{j}49^\text{m}$). Latihan: hitung $H_0$ geometris di London ($\phi=51{,}5^\circ$) saat solstis Juni. (Kunci: $c=-0{,}5451$, $H_0=123{,}03^\circ\approx 8^\text{j}12^\text{m}$.)</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan refraksi horizon dan semidiameter Matahari (dibahas pada Subbab 8C).</p>
  <h4>Keterkaitan</h4><p>Mengembangkan kondisi visibilitas dari Bab 4E. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Memanggil `arccos` tanpa memeriksa apakah $|-\tan\phi\tan\delta| > 1$ di lintang tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Azimut dan amplitudo terbit-terbenam</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi kompas persis di titik mana Matahari atau bintang muncul dan tenggelam di horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung azimut terbit $A_{\text{terbit}}$ dan terbenam $A_{\text{terbenam}}$ serta amplitudo dari titik Timur/Barat.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi $a=0^\circ$ ke hukum kosinus sisi kutub: $\cos A_0 = \sin\delta / \cos\phi$.</li> <li>Definisi amplitudo $\omega = \arcsin(\sin\delta / \cos\phi)$ dari Timur/Barat.</li> <li>Simetri $A_{\text{terbenam}} = 360^\circ - A_{\text{terbit}}$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada horizon geometris, azimut terbit berada di $(0^\circ,180^\circ)$ dan terbenam di $(180^\circ,360^\circ)$. Deklinasi positif menggeser titik terbit/terbenam ke utara titik E/W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\cos\phi>0$: $A_{\text{terbit}} = \arccos(\sin\delta/\cos\phi)$. Selalu cek bahwa pada ekuinoks ($\delta=0^\circ$), $A_{\text{terbit}}=90^\circ$ (tepat Timur).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($\phi=-6{,}2^\circ$) saat solstis Juni ($\delta=+23{,}44^\circ$), $\cos A_0=\sin(23{,}44^\circ)/\cos(-6{,}2^\circ)=0{,}4001$, sehingga $A_{\text{terbit}}=66{,}41^\circ$ ($23{,}59^\circ$ utara dari Timur). Latihan: berapa $A_{\text{terbenam}}$ pada tanggal yang sama? (Kunci: $360^\circ-66{,}41^\circ=293{,}59^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan sedikit pergeseran azimut akibat refraksi di dekat horizon.</p>
  <h4>Keterkaitan</h4><p>Memberi kerangka penandaan arah surya bagi pengamatan geografis. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap Matahari selalu terbit tepat di Timur setiap hari sepanjang tahun.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi refraksi dan semidiameter ($a_0 = -34'$ dan $-50'$)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan standar almanak untuk terbit/terbenam bintang ($a_0=-34'$) serta tepi atas piringan Matahari ($a_0=-50'$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu terbit-terbenam tampak yang sesuai dengan publikasi almanak astronomi.</p>
  <h4>Poin bahasan</h4><ul><li>Refraksi horizontal standar $\approx 34'$ mengangkat citra bintang di horizon.</li> <li>Semidiameter rata-rata Matahari $\approx 16'$ mendefinisikan terbit tepi atas ($-34'-16'=-50'$).</li> <li>Persamaan umum: $\cos H_0 = (\sin a_0 - \sin\phi\sin\delta)/(\cos\phi\cos\delta)$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ketinggian geometris pusat benda $a_0$ bernilai $-0{,}5667^\circ$ ($-34'$) untuk bintang/planet dan $-0{,}8333^\circ$ ($-50'$) untuk Matahari pada kondisi atmosfer baku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $a_0$ dalam derajat ke persamaan kosinus. Perluasan busur $H_0$ memperpanjang durasi siang sekitar $6$–$8$ menit di ekuator dan jauh lebih panjang di lintang tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($\phi=-6{,}2^\circ, \delta=+23{,}44^\circ$), memakai $a_0=-0{,}8333^\circ$ memberi $H_0=88{,}21^\circ$ (bertambah $0{,}91^\circ\approx 3{,}6^\text{m}$ di masing-masing sisi dibandingkan geometris $87{,}30^\circ$). Latihan: mengapa terbit Bulan memakai koreksi $a_0$ berbeda dari bintang? (Kunci: karena Bulan memiliki paralaks horizontal besar $\approx +57'$ selain refraksi dan semidiameter.)</p>
  <h4>Batas Cakupan</h4><p>Perbedaan suhu dan tekanan lokal di luar atmosfer baku dapat menggeser waktu terbit sekitar $\pm 0{,}5$ menit.</p>
  <h4>Keterkaitan</h4><p>Standar resmi ini terhubung langsung ke pembahasan refraksi dan paralaks di Bab 13. (Rujukan: Meeus, 1998; USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Memakai $a_0=0^\circ$ lalu terkejut karena hasil hitungan meleset sekitar $3$–$4$ menit dari jadwal terbit almanak.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung durasi di atas horizon dan senja</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan $H_0$ dan definisi sudut depresi $a_0$ untuk menghitung panjang siang serta awal/akhir senja sipil, nautika, dan astronomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang siang serta rentang waktu senja dari ambang ketinggian $-6^\circ, -12^\circ$, dan $-18^\circ$.</p>
  <h4>Poin bahasan</h4><ul><li>Durasi siang $= 2H_0/15$ jam (dengan asumsi $\delta$ hampir tetap).</li> <li>Definisi senja sipil ($a_0=-6^\circ$), nautika ($-12^\circ$), dan astronomi ($-18^\circ$).</li> <li>Perpanjangan senja saat lintang mendekati kutub.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu terbit (LAT) $\approx 12 - H_0/15$ dan terbenam (LAT) $\approx 12 + H_0/15$. Untuk mengubah ke waktu lokal/zona, terapkan koreksi bujur dan $\mathrm{EoT}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti $a_0$ dengan $-6^\circ$, $-12^\circ$, atau $-18^\circ$ pada persamaan Subbab 8C untuk memperoleh $H_{\text{senja}}$. Lama senja astronomi adalah $(H_{-18^\circ} - H_{-0{,}833^\circ})/15$ jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta dengan $H_0=88{,}21^\circ$, durasi siang solstis Juni $= 2\times 88{,}21/15 = 11{,}76^\text{j} = 11^\text{j}46^\text{m}$. Latihan: berapa durasi siang di khatulistiwa pada ekuinoks ($\phi=0^\circ, \delta=0^\circ$) bila $a_0=-0{,}8333^\circ$? (Kunci: $H_0=90{,}83^\circ$, durasi $=12{,}11^\text{j}\approx 12^\text{j}07^\text{m}$.)</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $\delta$ Matahari konstan selama satu hari (cukup akurat hingga $<1$ menit).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konversi LAT dari Bab 5D dengan geometri segitiga Bab 6. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang siang di khatulistiwa sebagai tepat $12^\text{j}00^\text{m}$ karena melupakan efek refraksi dan semidiameter.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi benda selalu terbit, sementara, dan tak terbit</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peta klasifikasi global berdasarkan nilai $c = (\sin a_0 - \sin\phi\sin\delta)/(\cos\phi\cos\delta)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan fenomena *midnight sun* dan malam kutub pada rentang lintang ekstrem.</p>
  <h4>Poin bahasan</h4><ul><li>Batas lingkaran Arktik dan Antartika pada $|\phi| = 90^\circ - \varepsilon \approx 66{,}56^\circ$.</li> <li>Kondisi tidak ada malam ($c<-1$) vs. tidak ada siang ($c>+1$).</li> <li>Efek senja putih saat matahari tidak pernah turun di bawah $-18^\circ$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi ditentukan oleh tanda ketaksamaan terhadap $[-1,+1]$ untuk nilai $c$ yang mencakup ambang $a_0$ pilihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tiga cabang logika: (1) jika $c\le -1$ maka sirkumpolar/selalu tampak; (2) jika $c\ge 1$ maka tidak pernah tampak; (3) selainnya, hitung $H_0=\arccos(c)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Tromsø ($\phi=69{,}65^\circ$ LU) saat solstis Juni ($\delta=+23{,}44^\circ$), $c_{\text{geom}}=-\tan(69{,}65^\circ)\tan(23{,}44^\circ)=-1{,}17 < -1$, terjadi *midnight sun*. Latihan: apakah terjadi malam kutub di Tromsø saat solstis Desember ($\delta=-23{,}44^\circ$)? (Kunci: ya, $c_{\text{geom}}=+1{,}17 > 1$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas definisi batas waktu fajar/senja dalam konteks regional keagamaan tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup blok gerak harian sebelum beralih ke gerak tahunan pada Bab 9. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Melaporkan error domain `acos` alih-alih mengenali fenomena sirkumpolar atau malam kutub.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Koordinat Ekliptika dan Gerak Tahunan Matahari</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan koordinat berbasis bidang orbit Bumi untuk menjelaskan perubahan deklinasi dan asensio rekta Matahari sepanjang tahun.</p>
  <details>
  <summary><h3>A. Bidang ekliptika dan kemiringan sumbu Bumi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan lingkaran besar ekliptika, kutub ekliptika, dan kemiringan $\varepsilon\approx 23{,}44^\circ$ terhadap ekuator langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan perpotongan ekuator dan ekliptika pada titik ekuinoks Maret ($\Upsilon$) dan September ($\Omega_{\text{sep}}$).</p>
  <h4>Poin bahasan</h4><ul><li>Bidang ekliptika sebagai proyeksi orbit Bumi mengelilingi Matahari.</li> <li>Kemiringan ekliptika rata-rata epok J2000.0: $\varepsilon_0=23^\circ 26'21{,}406''\approx 23{,}4393^\circ$.</li> <li>Empat titik utama: ekuinoks musim semi, solstis Juni, ekuinoks musim gugur, solstis Desember.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan ekliptika $\varepsilon$ adalah sudut dihedral antara bidang ekuator langit dan bidang ekliptika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk hitungan dekade ini, $\varepsilon\approx 23{,}44^\circ$ cukup akurat untuk ketelitian $<1'$. Titik $\Upsilon$ didefinisikan sebagai simpul naik Matahari melintasi ekuator dari selatan ke utara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jarak sudut antara Kutub Langit Utara dan Kutub Ekliptika Utara tepat sebesar $\varepsilon\approx 23{,}44^\circ$. Latihan: pada deklinasi berapa Matahari berada di titik $\Upsilon$ dan solstis Desember? (Kunci: $0^\circ$ dan $-23{,}44^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Variasi sekuler lambat $\varepsilon$ ($-46{,}8''/\text{abad}$) hanya dicatat sebagai konteks; pembahasan penuh di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar definisi koordinat $(\lambda, \beta)$ pada Subbab 9B. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut kemiringan Bumi terhadap ekliptika bernilai konstan tepat $23{,}5^\circ$ tanpa mencatat pembulatan.</p>
  </details>
  <details>
  <summary><h3>B. Bujur ekliptika dan lintang ekliptika</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pasangan koordinat $(\lambda, \beta)$ dan alasan kesederhanaannya bagi benda Tata Surya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan posisi Matahari, Bulan, dan planet dalam koordinat ekliptika beserta rentangnya.</p>
  <h4>Poin bahasan</h4><ul><li>Bujur ekliptika $\lambda\in[0^\circ,360^\circ)$ diukur dari $\Upsilon$ ke timur sepanjang ekliptika.</li> <li>Lintang ekliptika $\beta\in[-90^\circ,+90^\circ]$ diukur tegak lurus dari bidang ekliptika.</li> <li>Bagi Matahari, selalu $\beta\approx 0^\circ$ (selisih $<1{,}2''$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bujur ekliptika menggunakan simbol $\lambda$ yang sama seperti bujur geografis; dalam bab ini konteks astronomi ditandai jelas dengan $(\lambda,\beta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matahari menempuh $\lambda=0^\circ$ sekitar 20 Maret, $90^\circ$ sekitar 21 Juni, $180^\circ$ sekitar 22 September, dan $270^\circ$ sekitar 21 Desember.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: planet yang berada $3^\circ$ di utara bidang ekliptika pada bujur $120^\circ$ ditulis $(\lambda,\beta)=(120^\circ, +3^\circ)$. Latihan: berapa lintang ekliptika Matahari pada solstis Juni? (Kunci: $\beta\approx 0^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koordinat heliosentris orbit elips penuh.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan transformasi ke $(\alpha, \delta)$ di Subbab 9C. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara bujur ekliptika $\lambda$ dan asensio rekta $\alpha$ saat keduanya bernilai mirip di dekat ekuinoks.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi koordinat $(\lambda, \beta) \leftrightarrow (\alpha, \delta)$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus konversi bola antara sistem ekliptika dan sistem ekuator dengan kemiringan $\varepsilon$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung asensio rekta dan deklinasi dari posisi ekliptika menggunakan fungsi `atan2`.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus maju: $\sin\delta = \sin\beta\cos\varepsilon + \cos\beta\sin\varepsilon\sin\lambda$.</li> <li>Rumus maju: $\alpha = \operatorname{atan2}(\sin\lambda\cos\varepsilon - \tan\beta\sin\varepsilon,\ \cos\lambda)$.</li> <li>Kasus khusus Matahari ($\beta=0$): $\sin\delta=\sin\varepsilon\sin\lambda$, $\tan\alpha=\cos\varepsilon\tan\lambda$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konversi balik $(\alpha,\delta)\to(\lambda,\beta)$ diperoleh dengan mengganti $\varepsilon\to -\varepsilon$ serta menukar peran $(\alpha,\delta)\leftrightarrow(\lambda,\beta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan hasil $\alpha$ dinormalisasi ke $[0^\circ,360^\circ)$ (atau dibagi $15$ untuk jam). Periksa tanda $\sin\lambda$ dan $\cos\lambda$ lewat `atan2`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Matahari ($\beta=0, \varepsilon=23{,}4393^\circ$) pada $\lambda=45^\circ$: $\alpha=42{,}54^\circ$ ($2^\text{j}50^\text{m}10^\text{s}$) dan $\delta=+16{,}34^\circ$. Untuk objek $(\lambda=120^\circ, \beta=+2^\circ)$: $\alpha=122{,}64^\circ, \delta=+22{,}10^\circ$. Latihan: hitung $(\alpha,\delta)$ Matahari saat $\lambda=90^\circ$. (Kunci: $\alpha=90^\circ=6^\text{j}, \delta=+23{,}44^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Memakai posisi geosentris; aberasi tahunan tidak diterapkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyuplai $\delta$ bagi perhitungan Bab 7, 8, dan 19. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda $\varepsilon$ saat mengubah arah dari ekuator kembali ke ekliptika.</p>
  </details>
  <details>
  <summary><h3>D. Gerak tahunan Matahari dan deklinasi musiman</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan anomali gerak Matahari rata-rata dengan perubahan deklinasi harian yang tidak seragam sepanjang tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa perubahan deklinasi paling cepat di sekitar ekuinoks dan paling lambat di dekat solstis.</p>
  <h4>Poin bahasan</h4><ul><li>Turunan $d\delta/d\lambda \approx \sin\varepsilon\cos\lambda/\cos\delta$.</li> <li>Perubahan $\sim 0{,}4^\circ/\text{hari}$ saat ekuinoks vs. hampir $0^\circ/\text{hari}$ saat solstis.</li> <li>Perbedaan durasi musim akibat hukum kedua Kepler (orbit elips).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gerak tahunan Matahari bersifat tak seragam terhadap waktu karena eksentrisitas orbit Bumi ($e\approx 0{,}0167$); perihelion terjadi awal Januari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pendekatan cepat untuk estimasi: $\delta\approx 23{,}44^\circ\sin\left(\frac{360^\circ}{365}(d - 81)\right)$, dengan $d$ adalah nomor hari dalam tahun (1 = 1 Januari). Untuk presisi $<1'$, pakai bujur ekliptika Meeus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $d=172$ (21 Juni), $d-81=91$, sudut $\approx 89{,}75^\circ$, sehingga $\delta\approx +23{,}44^\circ$. Latihan: berapa pendekatan cepat $\delta$ pada $d=81$ (22 Maret)? (Kunci: $\delta\approx 0^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Rumus sinus $d-81$ hanya aproksimasi orde pertama (galat bisa mencapai $\sim 0{,}5^\circ$); tidak dipakai untuk navigasi presisi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori orbit dengan nilai $\delta$ harian pada Bab 8 dan 11. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus aproksimasi $\sin(360(d-81)/365)$ untuk perhitungan azimuth kiblat atau astronomi presisi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Posisi nodal Bulan dan inklinasi orbit planet dasar</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gambaran bagaimana lintang ekliptika $\beta$ membedakan gerak Bulan dan planet dari lintasan Matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas deklinasi ekstrem Bulan akibat gabungan kemiringan sumbu Bumi dan inklinasi orbit Bulan.</p>
  <h4>Poin bahasan</h4><ul><li>Inklinasi orbit Bulan terhadap ekliptika $\approx 5{,}145^\circ$.</li> <li>Rentang deklinasi ekstrem Bulan: *major standstill* ($\pm 28{,}58^\circ$) dan *minor standstill* ($\pm 18{,}29^\circ$).</li> <li>Peran titik simpul naik dan turun dalam terjadinya gerhana.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Simpul orbit adalah perpotongan bidang orbit Bulan dengan ekliptika. Deklinasi ekstrem maksimum tercapai saat simpul naik berimpit dengan $\Upsilon$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus batas ekstrem: $\delta_{\max} = \varepsilon \pm i_{\text{Bulan}}$, dengan $\varepsilon\approx 23{,}44^\circ$ dan $i_{\text{Bulan}}\approx 5{,}14^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat *major standstill*, batas maksimum deklinasi Bulan adalah $23{,}44^\circ + 5{,}14^\circ = +28{,}58^\circ$. Latihan: hitung batas pada *minor standstill*. (Kunci: $23{,}44^\circ - 5{,}14^\circ = 18{,}30^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori gangguan gerak Bulan atau prediksi gerhana penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan sistem koordinat utama sebelum masuk ke metode penentuan posisi geografis (Bab 10–12). (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap deklinasi Bulan selalu terbatas pada $[-23{,}44^\circ, +23{,}44^\circ]$ seperti Matahari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penentuan Lintang dari Pengamatan Bintang Kutub</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode klasik dan modern untuk menentukan lintang astronomis belahan utara dari ketinggian Polaris.</p>
  <details>
  <summary><h3>A. Prinsip dasar $a_{\text{KLU}} = \phi$ dan posisi Polaris</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa Polaris bukan berada tepat di KLU melainkan mengitari kutub pada lingkaran kecil berjari-jari sudut $p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rentang selisih tinggi Polaris terhadap lintang pengamat dari jarak kutubnya.</p>
  <h4>Poin bahasan</h4><ul><li>Jarak kutub utara Polaris modern ($p\approx 0{,}65^\circ$ atau $\sim 39'$ pada epok sekitar 2025).</li> <li>Hubungan lintang dengan dua transit ekstrem: $\phi = a_{\max} - p = a_{\min} + p$.</li> <li>Keterbatasan metode Polaris hanya untuk Belahan Bumi Utara ($\phi > 0^\circ$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Polaris ($\alpha$ Ursae Minoris) memiliki deklinasi $\delta_{\text{Pol}}\approx +89{,}35^\circ$ (jarak kutub $p=90^\circ-\delta_{\text{Pol}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pengamatan kasar tanpa tabel sudut waktu, galat lintang akibat mengabaikan $p$ bisa mencapai $\pm p\approx \pm 0{,}65^\circ$ ($\pm 72\text{ km}$ di permukaan Bumi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lintang $\phi=+40^\circ$ LU, tinggi Polaris berosilasi antara $39{,}35^\circ$ (transit bawah) dan $40{,}65^\circ$ (transit atas). Latihan: bila $p=0{,}66^\circ$ dan Polaris teramati pada transit bawah di $a_{\min}=34{,}50^\circ$, berapakah $\phi$? (Kunci: $34{,}50^\circ+0{,}66^\circ=35{,}16^\circ$ LU.)</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pengamat utara di mana Polaris cukup tinggi di atas lapisan refraksi ekstrem horizon.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan geometri elevasi kutub dari Bab 2E. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap tinggi Polaris terkoreksi refraksi sudah langsung sama dengan lintang tanpa mengoreksi jarak kutub $p$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan koreksi Polaris terhadap sudut waktu</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan deret koreksi untuk menghitung $\phi$ dari ketinggian Polaris pada sembarang sudut waktu $H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan koreksi orde pertama dan kedua Polaris dari nilai $H=\mathrm{LST}-\alpha_{\text{Pol}}$ dan $p$.</p>
  <h4>Poin bahasan</h4><ul><li>Hukum kosinus: $\sin a = \sin\phi\cos p + \cos\phi\sin p\cos H$.</li> <li>Ekspansi Taylor orde dua: $\phi \approx a - p\cos H + \frac{1}{2}p^2\tan a\sin^2 H$ (dalam radian).</li> <li>Interpretasi fisis saat $H=0^\circ, 90^\circ, 180^\circ, 270^\circ$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam satuan derajat/menit busur, suku orde kedua menjadi $\frac{1}{2}(p')^2\tan a\sin^2 H\cdot\sin 1'$, di mana $\sin 1'\approx 2{,}9089\times 10^{-4}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) koreksi refraksi $a_0 = a_{\text{tampak}}-R$; (2) hitung $H=\mathrm{LST}-\alpha_{\text{Pol}}$; (3) hitung koreksi orde pertama $-p\cos H$; (4) tambahkan suku orde kedua untuk presisi $<1''$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $a_0=40{,}00^\circ$, $p=0{,}65^\circ$ ($39'$), dan $H=60^\circ$: koreksi orde pertama $-0{,}65\cos 60^\circ=-0{,}325^\circ=-19{,}5'$, sehingga $\phi\approx 39{,}675^\circ$ (koreksi orde kedua $\approx +0{,}003^\circ$). Latihan: hitung koreksi orde pertama bila $H=120^\circ$. (Kunci: $-0{,}65\cos 120^\circ=+0{,}325^\circ$, sehingga $\phi\approx 40{,}325^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Asumsi $p$ kecil ($<1^\circ$); untuk bintang jauh dari kutub gunakan penyelesaian eksak atau transit meridian (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menggunakan $H$ dari Bab 5C dan refraksi dari Bab 13. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $p$ dalam derajat di dalam suku kuadratik tanpa faktor konversi radian $(\pi/180)$.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan tabel koreksi almanak Polaris</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur koreksi $a_0, a_1, a_2$ pada Nautical Almanac untuk perhitungan manual cepat di laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan rumus analitis Subbab 10B ke tiga suku koreksi almanak ($a_0, a_1, a_2$).</p>
  <h4>Poin bahasan</h4><ul><li>Struktur $\phi = a_{\text{terkoreksi}} - 1^\circ + a_0 + a_1 + a_2$.</li> <li>Fungsi $a_0$ (terhadap LHA Aries), $a_1$ (terhadap lintang), dan $a_2$ (terhadap bulan/presesi).</li> <li>Alasan pengurangan $1^\circ$ untuk membuat semua koreksi tabel positif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan tetap $1^\circ$ pada almanak memastikan $a_0, a_1, a_2 \ge 0$ sehingga mengurangi kesalahan tanda saat menjumlah manual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur manual: reduksi tinggi sekstan (indeks, dip, refraksi) $\to$ hitung LHA Aries $\to$ ambil $a_0, a_1, a_2$ $\to$ jumlahkan dengan $(a-1^\circ)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tinggi terkoreksi $38^\circ 20{,}0'$, lalu tabel memberi $a_0=42{,}5'$, $a_1=0{,}6'$, $a_2=0{,}4'$, maka $\phi=38^\circ 20{,}0'-1^\circ+43{,}5'=38^\circ 03{,}5'$ LU. Latihan: mengapa tabel menambahkan koreksi $a_2$ per bulan? (Kunci: untuk menyerap perubahan kecil $\alpha_{\text{Pol}}$ dan $\delta_{\text{Pol}}$ akibat presesi, nutasi, dan aberasi sepanjang tahun.)</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan prinsip kerja tabel; tidak menyalin halaman tabel almanak penuh.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori analitis dan praktik navigasi maritim. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan $1^\circ$ ketika menggunakan tabel almanak yang memiliki offset positif.</p>
  </details>
  <details>
  <summary><h3>D. Reduksi refraksi dan waktu terbaik pengamatan Polaris</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh ketidakpastian refraksi di lintang rendah dan keuntungan pengamatan saat senja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi mengapa Polaris kurang akurat diamati di lintang $<10^\circ$ LU serta kapan horizon laut paling tajam.</p>
  <h4>Poin bahasan</h4><ul><li>Lonjakan refraksi dan ketidakpastiannya di bawah ketinggian $10^\circ$.</li> <li>Waktu pengamatan sekstan optimal (senja sipil/nautika saat bintang dan horizon sama-sama terlihat).</li> <li>Keunggulan penggunaan teodolit darat ber-nivo versus sekstan laut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Refraksi selalu membuat Polaris tampak lebih tinggi daripada posisi geometris sebenarnya, sehingga selalu dikurangkan dari $a_{\text{tampak}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Bennett (Bab 13A): pada $a=10^\circ$, $R\approx 5{,}39'$; pada $a=30^\circ$, $R\approx 1{,}72'$. Di lintang $<5^\circ$, beralihlah ke metode transit meridian (Bab 11).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengamatan di Banda Aceh ($\phi\approx 5{,}5^\circ$) menghasilkan ketinggian Polaris sekitar $5{,}5^\circ$ dengan refraksi $\approx 9'$ yang sangat peka terhadap suhu udara permukaan. Latihan: sebutkan koreksi tanda refraksi terhadap $a_{\text{tampak}}$. (Kunci: negatif, $a_{\text{geom}}=a_{\text{tampak}}-R$.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan komparatif suhu/tekanan ekstrem ditunda ke Bab 13.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan analisis ketelitian Bab 15. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan refraksi ke ketinggian terukur sehingga lintang pengamat terhitung terlalu jauh ke utara.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif pengamatan di belahan Bumi selatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketiadaan bintang kutub terang di selatan ($\sigma$ Octantis bermagnitudo $5{,}5$) dan metode penggantinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan bagaimana pelaut dan pengamat di selatan menentukan lintang tanpa Polaris.</p>
  <h4>Poin bahasan</h4><ul><li>Identitas $\sigma$ Octantis (Polaris Australis) yang terlalu redup untuk sekstan manual.</li> <li>Metode transit meridian bintang terang selatan (mis. Canopus, Achernar) dan Crux.</li> <li>Penggunaan bintang ganda utara-selatan untuk mengeliminasi galat instrumen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Secara geometris, $a_{\text{KLS}} = -\phi$ untuk $\phi<0$. Keterbatasannya murni praktis akibat ketiadaan bintang terang dekat KLS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode kulminasi meridian (Bab 11) terhadap bintang yang melintas dekat zenit agar refraksi dan ketidakpastian waktunya minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengamat di Surabaya ($\phi\approx -7{,}26^\circ$) tidak dapat melihat Polaris sama sekali; ia dapat memakai transit Matahari atau bintang terang di meridian. Latihan: mengapa bintang di dekat zenit meminimalkan ketidakpastian refraksi? (Kunci: karena $R\propto \cot a\to 0$ saat $a\to 90^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur navigasi tradisional polinesia non-matematis.</p>
  <h4>Keterkaitan</h4><p>Membuka transisi langsung menuju metode umum transit meridian di Bab 11. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengasumsikan salib selatan (Crux) tepat berada di Kutub Langit Selatan (padahal berjarak $\sim 27^\circ$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Penentuan Lintang dari Transit Meridian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penentuan lintang astronomis di kedua belahan Bumi dari jarak zenit benda langit saat melintasi meridian pengamat.</p>
  <details>
  <summary><h3>A. Syarat transit atas dan transit bawah di meridian</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kondisi geometris ketika sudut waktu bernilai $0^\circ$ (atas) dan $180^\circ$ (bawah) serta batas deklinasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kedua jenis kulminasi dan menentukan apakah transit terjadi di utara atau selatan zenit.</p>
  <h4>Poin bahasan</h4><ul><li>Transit atas terjadi pada $H=0^\text{j}$ saat ketinggian mencapai maksimum.</li> <li>Transit bawah terjadi pada $H=12^\text{j}$ (hanya teramati untuk bintang sirkumpolar).</li> <li>Tanda selisih $\phi - \delta$ menentukan posisi zenit terhadap bintang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak zenit meridian bertanda $z_S = \phi - \delta$ bernilai positif bila benda berada di selatan zenit ($A=180^\circ$) dan negatif bila di utara zenit ($A=0^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk transit bawah bintang sirkumpolar utara ($\phi>0, \delta>0$): $\phi = 180^\circ - \delta - z$. Cek apakah $a_{\min} = 90^\circ - z > 0^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi pengamat $\phi=-7{,}26^\circ$ (Surabaya), bintang dengan $\delta=-20^\circ$ transit di selatan zenit dengan $z = |-7{,}26 - (-20)| = 12{,}74^\circ$ ($a=77{,}26^\circ$). Latihan: bintang dengan $\delta=+10^\circ$ transit di mana bagi pengamat Surabaya? (Kunci: di utara zenit, $z=17{,}26^\circ, a=72{,}74^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku tepat di bidang meridian; koreksi pengamatan dekat-meridian dibahas pada Subbab 11E.</p>
  <h4>Keterkaitan</h4><p>Menjadi kelanjutan alami metode bintang kutub pada Bab 10. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah benda berada di utara atau selatan zenit sebelum menjumlahkan atau mengurangkan $z$.</p>
  </details>
  <details>
  <summary><h3>B. Rumus lintang dari jarak zenit $\phi = \delta \pm z$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun aturan tanda lengkap untuk menghitung $\phi$ dari hasil pengukuran $z$ pada transit atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan rumus lintang meridian tanpa salah tanda baik di belahan utara, khatulistiwa, maupun selatan.</p>
  <h4>Poin bahasan</h4><ul><li>Benda di selatan zenit ($A=180^\circ$): $\phi = \delta + z$.</li> <li>Benda di utara zenit ($A=0^\circ$): $\phi = \delta - z$.</li> <li>Validasi hasil lintang selalu berada pada $[-90^\circ,+90^\circ]$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Semua deklinasi utara bertanda positif ($+$) dan selatan negatif ($-$); jarak zenit $z=90^\circ-a_0$ selalu tak negatif dan sudah dikoreksi refraksi serta dip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang dengan menggambar penampang lingkaran meridian dari Utara ke Selatan: tandai $E$ (ekuator), $Z$ (zenit), dan $X$ (bintang). Baca busur $EZ = \phi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Matahari berdeklinasi $\delta=-12{,}5^\circ$ transit di selatan zenit dengan $a_0=72{,}0^\circ$ ($z=18{,}0^\circ$). Maka $\phi = -12{,}5^\circ + 18{,}0^\circ = +5{,}5^\circ$ LU. Latihan: bila Matahari $\delta=+23{,}44^\circ$ transit di utara zenit dengan $a_0=60{,}36^\circ$ ($z=29{,}64^\circ$), hitung $\phi$. (Kunci: $23{,}44^\circ - 29{,}64^\circ = -6{,}20^\circ$ LS.)</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan deklinasi dari almanak sudah diinterpolasi tepat ke saat transit lokal.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada studi pengamatan Matahari Subbab 11C. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan $z$ saat benda transit di utara zenit sehingga lintang berpindah ke sisi yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Pengamatan Matahari saat kulminasi atas (Noon Sight)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prosedur navigasi maritim klasik menentukan lintang dari ketinggian puncak Matahari di tengah hari lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan perhitungan *noon sight* mulai dari perkiraan waktu transit hingga reduksi tepi bawah Matahari.</p>
  <h4>Poin bahasan</h4><ul><li>Perkiraan waktu tengah hari lokal dari bujur estimasi dan $\mathrm{EoT}$.</li> <li>Pencatatan ketinggian maksimum piringan tepi bawah (*lower limb*).</li> <li>Koreksi indeks, dip, refraksi, semidiameter ($+16'$), dan paralaks.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Koreksi semidiameter untuk tepi bawah Matahari bernilai positif ($+\mathrm{SD}\approx +16'$) untuk mendapatkan tinggi pusat piringan Matahari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung $\mathrm{UT}$ transit $\to$ interpolasi $\delta_\odot$ $\to$ reduksi tinggi tepi bawah menjadi $a_0$ pusat $\to$ hitung $z=90^\circ-a_0$ $\to$ terapkan $\phi=\delta_\odot\pm z$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tepi bawah terukur $65^\circ 10'$, dip $-7'$, refraksi $-0{,}5'$, semidiameter $+16'$. Tinggi pusat $a_0 = 65^\circ 18{,}5'$, $z = 24^\circ 41{,}5'$. Bila $\delta_\odot=+18^\circ 00'$ dan Matahari di selatan, $\phi = +42^\circ 41{,}5'$ LU. Latihan: sebutkan tanda koreksi semidiameter bila yang dibidik adalah tepi atas (*upper limb*). (Kunci: negatif, $-\mathrm{SD}$.)</p>
  <h4>Batas Cakupan</h4><p>Pada kapal bergerak cepat ke utara/selatan, puncak ketinggian bergeser sedikit dari transit meridian sejati.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan reduksi sekstan Bab 13 dengan rumus transit Subbab 11B. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan semidiameter saat membidik tepi bawah sehingga lintang meleset sekitar $16'$ ($\approx 30\text{ km}$).</p>
  </details>
  <details>
  <summary><h3>D. Metode pasangan bintang utara-selatan (Horrebow-Talcott)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana merata-ratakan dua bintang di sisi berlawanan zenit menghilangkan galat indeks dan refraksi sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lintang gabungan dari dua transit berlawanan arah serta membuktikan pembatalan galat tetap.</p>
  <h4>Poin bahasan</h4><ul><li>Pemilihan pasangan bintang dengan $z_N \approx z_S$ agar refraksi hampir identik.</li> <li>Persamaan $\phi = \frac{1}{2}(\delta_N + \delta_S) + \frac{1}{2}(z_S - z_N)$.</li> <li>Pembatalan galat nol instrumen $\Delta z$ pada selisih $(z_S - z_N)$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bintang $N$ transit di utara zenit ($\phi = \delta_N - z_N$) dan bintang $S$ transit di selatan zenit ($\phi = \delta_S + z_S$). Penjumlahan membagi dua mengeliminasi bias tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kedua jarak zenit mengandung bias konstan $+\epsilon$, maka $(z_S+\epsilon)-(z_N+\epsilon)=z_S-z_N$ tetap eksak. Metode ini menjadi dasar astrometri geodesi presisi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang utara $\delta_N=+50^\circ 10'$ ($z_N=15^\circ 02'$) dan bintang selatan $\delta_S=+20^\circ 04'$ ($z_S=15^\circ 04'$). Maka $\phi = \frac{1}{2}(70^\circ 14') + \frac{1}{2}(2') = 35^\circ 08'$ LU. Latihan: mengapa kedua bintang sebaiknya memiliki selisih asensio rekta kecil? (Kunci: agar pengamatan berdekatan waktunya sehingga kondisi atmosfer/refraksi tidak banyak berubah.)</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas prinsip aljabar; konstruksi mikrometer okuler berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan strategi desain pengamatan dengan perambatan galat Bab 15. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Memilih dua bintang yang keduanya berada di selatan zenit sehingga galat tetap justru terakumulasi.</p>
  </details>
  <details>
  <summary><h3>E. Reduksi pengamatan dekat-meridian (circum-meridian)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan koreksi kuadratik bila pengamat gagal membidik tepat di detik transit namun masih berjarak beberapa menit waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan selisih tinggi $\Delta a$ akibat sudut waktu kecil $H$ di sekitar transit.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat stasioner kurva ketinggian di sekitar puncak kulminasi ($da/dH = 0$ di $H=0$).</li> <li>Koreksi orde kedua $\Delta a \approx \dfrac{\cos\phi\cos\delta}{\cos a}\cdot \dfrac{2\sin^2(H/2)}{\sin 1''}$.</li> <li>Batas toleransi selang $|H|$ agar koreksi orde keempat dapat diabaikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Koreksi *circum-meridian* selalu ditambahkan ke ketinggian terukur untuk memperoleh ketinggian maksimum tepat saat transit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $|H|<10^\text{m}$ ($2{,}5^\circ$), gunakan faktor $A_{\text{cm}}=\cos\phi\cos\delta/\sin z$. Nilai $\Delta a''$ proporsional dengan $H^2$ (dalam menit waktu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi pengamat $\phi=0^\circ, \delta=20^\circ$ ($z=20^\circ, \sin z=0{,}342$), bila meleset $H=1^\circ$ ($4^\text{m}$), $2\sin^2(0{,}5^\circ)=1{,}523\times 10^{-4}$ rad $\implies \Delta a \approx 0{,}024^\circ \approx 1{,}4'$. Latihan: jika kesalahan waktu digandakan menjadi $8^\text{m}$, berapa kali lipat koreksi $\Delta a$ bertambah? (Kunci: sekitar $4$ kali lipat karena proporsional terhadap $H^2$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk objek yang kulminasi tepat di dekat zenit ($z<5^\circ$) karena $\sin z$ terlalu kecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar alasan mengapa jam yang kurang akurat tidak merusak penentuan lintang transit, namun merusak penentuan bujur (Bab 12). (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Mengira pergeseran $4$ menit sebelum transit selalu menyebabkan ketinggian turun sebesar $1^\circ$ seperti di dekat horizon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Penentuan Waktu dan Bujur dari Posisi Benda Langit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik segitiga paralaktik untuk menentukan sudut waktu lokal $H$ dari ketinggian tunggal, lalu menurunkan bujur geografis pengamat.</p>
  <details>
  <summary><h3>A. Menentukan sudut waktu $H$ dari ketinggian tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksak untuk memperoleh $|H|$ ketika $\phi$, $\delta$, dan $a_0$ diketahui dari pengamatan di luar meridian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $|H|$ serta menetapkan tandanya berdasarkan posisi timur (pagi/naik) atau barat (sore/turun).</p>
  <h4>Poin bahasan</h4><ul><li>Penataan ulang hukum kosinus: $\cos H = \dfrac{\sin a_0 - \sin\phi\sin\delta}{\cos\phi\cos\delta}$.</li> <li>Uji batas argumen $[-1,+1]$ terhadap konsistensi data ukur.</li> <li>Penentuan tanda: $H<0$ saat bintang/Matahari naik, $H>0$ saat turun.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut waktu hasil `arccos` hanya memberi besaran $|H|\in[0^\circ,180^\circ]$; tanda wajib ditentukan dari observasi apakah benda berada di timur atau barat meridian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah $|H|$ ke jam dengan membagi $15^\circ$. Untuk pengamatan bintang, gunakan faktor konversi sideris untuk mendapatkan interval terhadap transit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($\phi=-6{,}2^\circ$) pada solstis Juni ($\delta=+23{,}44^\circ$), Matahari di sebelah barat terukur pada $a_0=48{,}33^\circ$. Rumus memberi $\cos H = 0{,}8660$, sehingga $H=+30{,}00^\circ = +2^\text{j}00^\text{m}$. Latihan: bila pengukuran yang sama terjadi pagi hari, berapakah LAT? (Kunci: $12 - 2 = 10^\text{j}00^\text{m}$ LAT.)</p>
  <h4>Batas Cakupan</h4><p>Menghindari pengamatan dekat meridian karena kepekaan $H$ terhadap galat $a_0$ membesar drastis.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebalikan langsung dari rumus Subbab 6C. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan posisi timur/barat benda saat menafsirkan keluaran `arccos`.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan waktu surya lokal dan waktu sideris lokal</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi sudut waktu $H$ hasil pengamatan menjadi waktu surya sejati (LAT), waktu rata-rata lokal (LMT), atau LST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melengkapi rantai perhitungan dari ketinggian Matahari maupun bintang menjadi pembacaan jam astronomis lokal.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk Matahari: $\mathrm{LAT} = 12 + H_\odot/15$, lalu $\mathrm{LMT} = \mathrm{LAT} - \mathrm{EoT}$.</li> <li>Untuk bintang: $\mathrm{LST} = (\alpha + H)\bmod 24^\text{j}$.</li> <li>Perbandingan dengan jam zona untuk memperoleh koreksi jam pengamat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konversi ini mengasumsikan koordinat lintang $\phi$ dan deklinasi $\delta$ pada saat pengamatan sudah diketahui akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat pula waktu chronometer (UT/UTC) tepat saat bidikan diambil agar dapat dibandingkan dengan LMT/LST lokal pada Subbab 12C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila dari Matahari didapat $H_\odot=+2^\text{j}00^\text{m}$ dan $\mathrm{EoT}=+5^\text{m}$, maka $\mathrm{LAT}=14^\text{j}00^\text{m}$ dan $\mathrm{LMT}=13^\text{j}55^\text{m}$. Latihan: bila dari sebuah bintang dengan $\alpha=18^\text{j}37^\text{m}$ didapat $H=-1^\text{j}15^\text{m}$, hitung LST. (Kunci: $17^\text{j}22^\text{m}$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi UT1-UTC yang berukuran di bawah $1$ detik.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kembali persamaan waktu dari Bab 5D. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan $\mathrm{EoT}$ ke LAT padahal definisi $\mathrm{EoT}=\mathrm{LAT}-\mathrm{LMT}$ menuntut pengurangan.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan bujur geografis dari selisih waktu UT</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan beda waktu lokal dengan waktu Greenwich (chronometer) untuk menentukan bujur $\lambda$ secara matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bujur Timur/Barat dan mengestimasi besarnya galat jarak jika jam meleset beberapa detik.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan bujur: $\lambda = 15^\circ \times (\mathrm{LMT} - \mathrm{UT})$ (timur positif).</li> <li>Untuk bintang: $\lambda = 15^\circ \times (\mathrm{LST} - \mathrm{GMST})$.</li> <li>Skala galat: $1^\text{s}$ galat waktu $= 15''$ busur $\approx 463\text{ m}$ di khatulistiwa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika $\mathrm{LMT} > \mathrm{UT}$ (waktu lokal lebih cepat), lokasi berada di Timur Greenwich ($\lambda>0$); jika lebih lambat, di Barat Greenwich ($\lambda<0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih jam dalam desimal modulo $24^\text{j}$ yang dibawa ke $[-12^\text{j},+12^\text{j}]$, lalu kalikan $15^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lokasi pengamatan didapat $\mathrm{LMT}=13^\text{j}55^\text{m}00^\text{s}$ sementara chronometer menunjukkan $\mathrm{UT}=06^\text{j}47^\text{m}36^\text{s}$. Selisih $=+7^\text{j}07^\text{m}24^\text{s}=7{,}1233^\text{j}$, sehingga $\lambda=15\times 7{,}1233=+106{,}85^\circ$ BT. Latihan: berapa kilometer galat bujur di khatulistiwa bila jam meleset $4$ detik? (Kunci: $4\times 463\approx 1{,}85\text{ km}$.)</p>
  <h4>Batas Cakupan</h4><p>Mengandaikan chronometer sudah dikalibrasi terhadap sinyal waktu UT/UTC.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya jam presisi dalam sejarah navigasi dan geodesi. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Lupa membedakan selisih LMT terhadap waktu zona (WIB) dengan selisih terhadap UT (Greenwich).</p>
  </details>
  <details>
  <summary><h3>D. Batas kepekaan pengamatan dekat meridian</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kalkulus bahwa penentuan waktu terbaik dilakukan ketika benda berada dekat lingkaran vertikal utama ($A\approx 90^\circ$ atau $270^\circ$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan laju perubahan ketinggian $da/dH$ dan memilih waktu pengamatan bintang/Matahari terbaik.</p>
  <h4>Poin bahasan</h4><ul><li>Turunan: $\dfrac{da}{dH} = -\cos\phi\cos\delta\sin H / \cos a = \cos\phi\sin A$.</li> <li>Laju $|da/dH|$ mencapai maksimum tepat saat $A=90^\circ$ (Timur) atau $270^\circ$ (Barat).</li> <li>Laju mendekati nol di dekat meridian ($A=0^\circ/180^\circ$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pengamatan pada lingkaran vertikal utama (*prime vertical*) memberikan resolusi waktu paling tajam terhadap ketidakpastian sudut ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk meminimalkan perambatan galat waktu $\Delta H = \Delta a / (\cos\phi|\sin A|)$, pilih sasaran dengan $|\sin A|$ mendekati $1$ dan ketinggian $>15^\circ$ (menghindari refraksi besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di khatulistiwa ($\phi=0^\circ$), objek di timur tepat ($\sin A=1$) menghasilkan $|da/dH|=1$ ($15''/\text{detik}$). Sebaliknya, pada $A=175^\circ$ ($|\sin A|=0{,}087$), galat sudut $1'$ membesar menjadi galat waktu $11{,}5'$ busur ($46$ detik!). Latihan: mengapa transit tengah hari buruk untuk mengkalibrasi jam? (Kunci: karena $da/dH=0$ tepat saat transit.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan matriks kovarians dua bintang dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri Bab 2B dengan analisis galat Bab 15. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan penentuan waktu dari Matahari pukul 11.55 lokal hanya karena posisinya paling terang.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar konsep garis posisi (Line of Position / Marcq St. Hilaire)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bagaimana satu ketinggian terukur mendefinisikan lingkaran posisi di permukaan Bumi yang dilinearisasi menjadi garis lurus lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung intersep (*intercept*) antara tinggi hitung $H_c$ dan tinggi ukur $H_o$ terhadap arah azimut benda.</p>
  <h4>Poin bahasan</h4><ul><li>Konsep *Geographical Position* (GP) benda langit dengan lintang $\delta$ dan bujur $\mathrm{GHA}$.</li> <li>Lingkaran posisi berjari-jari jarak zenit $z = 90^\circ - H_o$ mengelilingi GP.</li> <li>Definisi intersep $p = H_o - H_c$ (*towards* bila $+$, *away* bila $-$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam navigasi modern, tinggi terkoreksi disebut $H_o$ (*observed*) dan tinggi hasil hitung dari posisi duga (*assumed position*) disebut $H_c$ (*computed*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik garis azimut $Z_n$ dari posisi duga. Geser sebesar $|p|$ mil laut ($1'=1\text{ NM}$) mendekati benda bila $H_o>H_c$ atau menjauhi bila $H_o<H_c$, lalu tarik garis tegak lurus (LOP).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $H_o=42^\circ 15{,}0'$ dan $H_c=42^\circ 10{,}5'$, maka intersep $p=+4{,}5'$ (*towards* / menuju azimut benda, sejauh $4{,}5\text{ NM}$). Latihan: berapa LOP minimum yang dibutuhkan untuk memperoleh titik *fix* posisi kapal? (Kunci: minimal dua LOP yang berpotongan pada sudut ideal mendekati $90^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya mengenalkan konsep dasar; plot peta Mercator dan navigasi penuh milik rumpun nautika.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konversi maju (Bab 7) dan konsep bujur dalam satu kerangka geometris. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Menggeser garis posisi menjauhi benda saat $H_o > H_c$ (kebalikan aturan *Coast Guard / HoMoTo* — observed more, toward).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Koreksi Atmosfer dan Geometris pada Posisi Tampak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguantifikasi faktor-faktor koreksi fisis yang wajib diterapkan saat mereduksi sudut ukur lapangan menjadi posisi geometris.</p>
  <details>
  <summary><h3>A. Refraksi atmosfer dan rumus Bennett/Saemundsson</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembelokan cahaya di atmosfer Bumi yang mengangkat ketinggian tampak seluruh benda langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar refraksi atmosfer $R$ dari ketinggian tampak $a_{\text{tampak}}$ maupun ketinggian sejati.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat refraksi: $R=0$ di zenit, $\approx 1'$ di $45^\circ$, $\approx 5{,}4'$ di $10^\circ$, $\approx 34'$ di horizon.</li> <li>Rumus Bennett (1982) untuk ketinggian tampak dalam derajat.</li> <li>Koreksi faktor tekanan $P$ (hPa) dan suhu $T$ ($^\circ$C).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Refraksi $R$ selalu positif, sehingga hubungan dasarnya adalah $a_{\text{sejati}} = a_{\text{tampak}} - R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus Bennett dalam menit busur (pada $P=1010\text{ hPa}, T=10^\circ\text{C}$): $R' = \cot\left(a_{\text{tampak}} + \dfrac{7{,}31}{a_{\text{tampak}} + 4{,}4}\right)$ dengan argumen derajat. Kalikan faktor $(P/1010)\cdot(283/(273+T))$ untuk kondisi lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $a_{\text{tampak}}=10^\circ$, $R'=5{,}39'$; pada $30^\circ$, $R'=1{,}72'$; pada $45^\circ$, $R'=0{,}99'$. Latihan: hitung $a_{\text{sejati}}$ jika $a_{\text{tampak}}=30^\circ 00{,}0'$ pada kondisi baku. (Kunci: $30^\circ 00{,}0' - 1{,}72' = 29^\circ 58{,}28'$.)</p>
  <h4>Batas Cakupan</h4><p>Rumus Bennett tidak menjamin akurasi di bawah $0{,}5^\circ$ akibat inversi termal ekstrem di dekat permukaan.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada seluruh reduksi pengamatan Bab 8, 10, 11, dan 12. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan refraksi ke ketinggian tampak ketika mereduksi data ukur lapangan menjadi posisi sejati.</p>
  </details>
  <details>
  <summary><h3>B. Paralaks horizontal dan paralaks harian benda Tata Surya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran sudut akibat pengamat berada di permukaan Bumi alih-alih di pusat Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koreksi paralaks ketinggian $p_a$ bagi Matahari, Bulan, dan planet dari paralaks horizontalnya.</p>
  <h4>Poin bahasan</h4><ul><li>Paralaks horizontal ekuatorial $\pi_0$: $\approx 8{,}794''$ (Matahari), $\approx 54'$–$61'$ (Bulan), $\approx 0''$ (bintang).</li> <li>Rumus paralaks ketinggian $p_a = \pi_0 \cos a_{\text{tampak}}$.</li> <li>Tanda koreksi selalu positif: $a_{\text{geosentris}} = a_{\text{toposentris}} + p_a$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Paralaks harian selalu membuat benda langit tampak sedikit lebih rendah di permukaan dibandingkan dari pusat Bumi — kebalikan arah refraksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\sin p_a = \sin\pi_0 \cos a$ (atau pendekatan $p_a \approx \pi_0 \cos a$ untuk $\pi_0$ kecil). Untuk bintang jauh, $p_a = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi Bulan dengan $\pi_0=57'$ pada ketinggian $a=30^\circ$, paralaks ketinggiannya $p_a = 57'\cos 30^\circ = +49{,}36'$. Untuk Matahari pada $a=30^\circ$, $p_a = 8{,}79''\cos 30^\circ = +7{,}61''$. Latihan: berapa paralaks ketinggian sebuah benda tepat di zenit ($a=90^\circ$)? (Kunci: $0'$, karena garis pandang searah jari-jari Bumi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup paralaks trigonometri bintang (skala milliarcsecond tahunan).</p>
  <h4>Keterkaitan</h4><p>Melengkapi reduksi ketinggian Bulan dan Matahari di Bab 8C dan 11C. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan paralaks Bulan dalam pengamatan astronomi posisi sehingga meleset hampir satu derajat.</p>
  </details>
  <details>
  <summary><h3>C. Kerendahan horizon (dip) dan batas refraksi terestrial</h3></summary>
  <p><strong>Catatan:</strong> Memperdalam rumus dip dari Bab 2D dengan menguji kepekaan terhadap faktor refraksi permukaan laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beda antara dip geometris murni dan dip standar serta mengidentifikasi kondisi deviasi atmosfer.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus geometris $d_{\text{geom}}' \approx 1{,}93\sqrt{h_{\text{m}}}$.</li> <li>Faktor refraksi terestrial standar mereduksi nilai menjadi $1{,}76\sqrt{h_{\text{m}}}$.</li> <li>Dampak suhu air vs. suhu udara terhadap kesalahan dip.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan antara udara dan air laut menciptakan lengkungan sinar di dekat horizon yang dapat menggeser dip beberapa menit busur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $d' = 1{,}76\sqrt{h_{\text{m}}}$ sebagai nilai baku; bila ada pengukur perbedaan suhu udara-laut, catat ketidakpastiannya sebagai komponen galat pada Bab 15.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ketinggian mata $h=25\text{ m}$, dip geometris adalah $1{,}93\times 5=9{,}65'$, sedangkan dip standar dengan refraksi terestrial adalah $1{,}76\times 5=8{,}80'$. Latihan: hitung selisih keduanya pada $h=9\text{ m}$. (Kunci: $(1{,}93-1{,}76)\times 3 = 0{,}51'$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi instrumen horizon buatan (*artificial horizon*).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2D ke urutan lengkap reduksi sekstan pada Subbab 13E. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tinggi kapal dalam kaki (*feet*) ke rumus meter $1{,}76\sqrt{h}$ (untuk kaki rumusnya $0{,}97\sqrt{h_{\text{ft}}}$).</p>
  </details>
  <details>
  <summary><h3>D. Semidiameter piringan Matahari dan Bulan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koreksi dari tepi piringan tampak menuju pusat massa visual Matahari dan Bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan tanda $+\mathrm{SD}$ atau $-\mathrm{SD}$ secara tepat serta mengetahui variasi musiman jarak Bumi–Matahari.</p>
  <h4>Poin bahasan</h4><ul><li>Semidiameter rata-rata Matahari $\approx 16{,}0'$ (bervariasi $15{,}76'$ pada Juli hingga $16{,}29'$ pada Januari).</li> <li>Semidiameter Bulan $\approx 14{,}7'$–$16{,}8'$ serta augmentasi ketinggian Bulan.</li> <li>Kapan tepi bawah (*lower limb*) lebih disukai daripada tepi atas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk bintang/planet (sumber titik), $\mathrm{SD}=0$. Untuk Matahari dan Bulan, bidikan ke tepi piringan wajib digeser ke pusat sebesar $\pm\mathrm{SD}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tepi bawah (*lower limb*) $\to$ tambah $\mathrm{SD}$ ($+$). Tepi atas (*upper limb*) $\to$ kurang $\mathrm{SD}$ ($-$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat awal Januari (perihelion), piringan Matahari terbesar ($\mathrm{SD}\approx 16{,}29'$). Bila tinggi tepi bawah terkoreksi refraksi adalah $40^\circ 10{,}0'$, maka tinggi pusat adalah $40^\circ 26{,}29'$. Latihan: mengapa semidiameter Bulan bertambah sedikit saat tinggi di atas horizon naik? (Kunci: augmentasi, karena pengamat lebih dekat ke Bulan sebesar $\sim R_\oplus\sin a$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ukuran piringan planet untuk pengamatan teleskopik resolusi tinggi.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam penentuan lintang *noon sight* (Bab 11C). (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semidiameter tetap $16{,}0'$ sepanjang tahun padahal galat Januari/Juli mencapai hampir $0{,}3'$.</p>
  </details>
  <details>
  <summary><h3>E. Urutan baku reduksi ketinggian sekstan ($H_s \to H_o$)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja terstruktur satu lembar untuk mengubah pembacaan mentah sekstan menjadi ketinggian geometris geosentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan seluruh rantai reduksi $H_s \to H_a \to H_o$ tanpa tertukar urutan maupun tanda.</p>
  <h4>Poin bahasan</h4><ul><li>Koreksi indeks (*index error*) dan dip menghasilkan *apparent altitude* ($H_a$).</li> <li>Koreksi refraksi atmosfer dihitung dari $H_a$ (bukan $H_s$).</li> <li>Penambahan paralaks dan $\pm\mathrm{SD}$ menghasilkan *observed altitude* ($H_o$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai baku: $H_a = H_s + \mathrm{IE} - \mathrm{Dip}$, lalu $H_o = H_a - R + p_a \pm \mathrm{SD}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tuliskan setiap langkah dalam baris terpisah dengan satuan menit busur dan tanda $+$ atau $-$ eksplisit agar mudah diaudit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $H_s=30^\circ 04{,}0'$, $\mathrm{IE}=+1{,}0'$, $\mathrm{Dip}=7{,}0'$ ($h\approx 16\text{ m}$) $\implies H_a=29^\circ 58{,}0'$. Refraksi $R=1{,}7'$, $\mathrm{SD}=+16{,}0'$, $p_a=+0{,}1'$ $\implies H_o=30^\circ 12{,}4'$. Latihan: mengapa refraksi dihitung setelah dip? (Kunci: karena rumus refraksi memakai ketinggian tampak di atas horizon astronomi.)</p>
  <h4>Batas Cakupan</h4><p>Untuk teodolit darat ber-nivo datar, koreksi dip ditiadakan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur lapangan standar bagi seluruh latihan di Bab 17. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan dip dua kali atau lupa menambahkan tanda indeks negatif secara konsisten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Presesi, Nutasi, dan Epok Koordinat Standar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pergeseran lambat sumbu rotasi Bumi yang mengubah koordinat ekuator dan ekliptika dari dekade ke dekade.</p>
  <details>
  <summary><h3>A. Presesi aksial ekuinoks ($\sim 50{,}29''/\text{tahun}$)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan gerak gasing sumbu rotasi Bumi berperiode $\approx 25.772$ tahun beserta dampaknya pada titik $\Upsilon$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi besarnya pergeseran bujur ekliptika dan perubahan identitas bintang kutub akibat presesi.</p>
  <h4>Poin bahasan</h4><ul><li>Periode presesi $\approx 25.772$ tahun; laju presesi umum $p\approx 50{,}29''/\text{tahun}$.</li> <li>Pergeseran titik $\Upsilon$ ke barat menyebabkan $\lambda$ dan $\alpha$ bintang bertambah.</li> <li>Dampak jangka panjang: Polaris tidak selalu menjadi bintang kutub.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Presesi adalah gerak kerucut lambat sumbu rotasi Bumi di sekitar kutub ekliptika akibat torsi gravitasi Matahari dan Bulan pada tonjolan ekuator Bumi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam selang $T$ tahun kecil, perkiraan pergeseran bujur ekliptika adalah $\Delta\lambda \approx +50{,}29'' \times T$. Untuk $\alpha$ dan $\delta$, gunakan rumus presesi orde pertama $m, n$ atau matriks rotasi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam $100$ tahun, titik ekuinoks bergeser sebesar $50{,}29''\times 100 = 5029'' \approx 1{,}40^\circ$ ke barat, sehingga bujur bintang bertambah $+1{,}40^\circ$. Latihan: berapa kira-kira pergeseran bujur ekliptika selama $25$ tahun (2000–2025)? (Kunci: $50{,}29''\times 25\approx 1257''\approx 21'$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan mekanika benda tegar torsi gravitasi (ranah mekanika langit lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa katalog bintang harus menyebutkan epok rujukan. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap koordinat bintang epok B1950 masih tepat sampai detik busur untuk pengamatan tahun 2026.</p>
  </details>
  <details>
  <summary><h3>B. Nutasi dan persamaan ekuinoks</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan osilasi periodik sumbu rotasi Bumi di sekitar jalur presesi rata-rata terutama berperiode $18{,}6$ tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan komponen nutasi bujur ($\Delta\psi$) dan nutasi kemiringan ($\Delta\varepsilon$) serta perannya pada waktu sideris.</p>
  <h4>Poin bahasan</h4><ul><li>Komponen utama berperiode $18{,}6$ tahun (presesi simpul Bulan) dengan amplitudo $\sim 17{,}2''$ ($\Delta\psi$) dan $9{,}2''$ ($\Delta\varepsilon$).</li> <li>Persamaan ekuinoks: $\Delta\psi\cos\varepsilon$ (maksimum $\sim 1{,}1$ detik waktu).</li> <li>Hubungan $\mathrm{GAST} = \mathrm{GMST} + \Delta\psi\cos\varepsilon$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nutasi adalah simpangan periodik kecil sumbu rotasi terhadap ekuator/ekliptika rata-rata sehingga menghasilkan sistem *true of date*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ketelitian di atas $10''$, presesi rata-rata sudah cukup; untuk presisi sub-detik busur, tambahkan $\Delta\psi$ dan $\Delta\varepsilon$ dari deret IAU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan $\Delta\psi=+17''$ pada $\varepsilon=23{,}44^\circ$ memberi persamaan ekuinoks $+17''\cos 23{,}44^\circ\approx +15{,}6''$ atau sekitar $+1{,}04$ detik waktu. Latihan: mengapa efek nutasi lebih kecil dari refraksi? (Kunci: amplitudo nutasi maksimal $<20''$, jauh di bawah refraksi horizon $34'$.)</p>
  <h4>Batas Cakupan</h4><p>Deret lengkap 106 suku IAU 1980 maupun IAU 2000A tidak disajikan penuh.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan definisi GMST dari Bab 5B. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menghitung nutasi tanpa membedakan *mean equinox* dan *true equinox* pada pereduksian bintang presisi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan epok B1950, J2000.0, dan *of-date*</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konvensi penamaan tahun epok Besselian, Julian, serta pentingnya keseragaman epok saat membandingkan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kode epok katalog dan menaksir besarnya koreksi bila epok keliru dipakai.</p>
  <h4>Poin bahasan</h4><ul><li>Epok J2000.0 ditetapkan pada JD $2451545{,}0$ (1 Jan 2000 pukul 12.00 TT).</li> <li>Epok B1950.0 berbasis tahun tropis Besselian ($365{,}2422$ hari).</li> <li>Epok *of-date* mengacu pada ekuator dan ekuinoks saat tanggal pengamatan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Satu abad Julian tepat $36.525$ hari. Koordinat katalog modern disimpan pada J2000.0/ICRS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih waktu dari J2000.0 dalam abad Julian dihitung melalui $T = (\mathrm{JD} - 2451545{,}0)/36525$. Selalu ubah katalog J2000.0 ke *of-date* untuk perhitungan tinggi-azimut presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 23 Desember 2026 ($T\approx 0{,}2698$ abad), selisih presesi bujur ekliptika terhadap J2000.0 sekitar $5029''\times 0{,}2698\approx 22{,}6'$. Latihan: kapan ketelitian memakai J2000.0 langsung tanpa presesi masih bisa diterima? (Kunci: hanya untuk orientasi kasar berketelitian sekitar $\pm 0{,}5^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi matriks FK4 ke FK5/ICRS penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data katalog (Bab 4D) dengan kerangka pemetaan modern (Bab 16). (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Mencampur koordinat bintang J2000.0 dengan koordinat Matahari *of-date* dalam satu persamaan selisih sudut.</p>
  </details>
  <details>
  <summary><h3>D. Gerak diri bintang (proper motion) secara ringkas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan gerak sejati bintang di ruang angkasa terhadap pergeseran geometris kerangka koordinat Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan pembaruan linear posisi bintang berdasar gerak diri $(\mu_\alpha, \mu_\delta)$.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi $\mu_\alpha$ (sering dinyatakan sebagai $\mu_\alpha\cos\delta$ dalam mas/tahun) dan $\mu_\delta$.</li> <li>Contoh bintang ber-gerak diri besar (Bintang Barnard $\approx 10{,}36''/\text{tahun}$).</li> <li>Urutan koreksi: gerak diri dulu, baru presesi ke epok tanggal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gerak diri bersifat spesifik per bintang (tidak sama di seluruh langit seperti presesi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi orde pertama selama $t$ tahun: $\delta(t) = \delta_0 + \mu_\delta\cdot t$ dan $\alpha(t) = \alpha_0 + \mu_\alpha\cdot t$ (pastikan apakah tabel memberi $\mu_\alpha$ atau $\mu_\alpha^*=\mu_\alpha\cos\delta$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bintang Barnard bergeser $\mu\approx 10{,}36''/\text{tahun}$; dalam $25$ tahun posisinya bergeser $259''\approx 4{,}3'$. Latihan: jika bintang memiliki $\mu_\alpha^*=100\text{ mas/th}$ di $\delta=60^\circ$, berapakah perubahan $\Delta\alpha$ sebenarnya per tahun? (Kunci: $100/\cos 60^\circ = 200\text{ mas/th}$.)</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek perspektif kecepatan radial untuk bintang sangat dekat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi akurasi jangka menengah di katalog bintang terang. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $\mu_\alpha^*$ dengan $\cos\delta$ saat memperbarui asensio rekta bintang berdeklinasi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Dampak pada perhitungan historis dan modern</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kapan koreksi presesi-nutasi menjadi krusial, misalnya dalam arkeoastronomi atau penentuan kalender milenial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menaksir besar perubahan rasi bintang dan posisi titik solstis dalam skala ribuan tahun.</p>
  <h4>Poin bahasan</h4><ul><li>Pergeseran titik solstis dan ekuinoks lintas zodiak selama 2.000 tahun ($\sim 28^\circ$).</li> <li>Perubahan visibilitas bintang selatan kuno akibat pergeseran deklinasi.</li> <li>Toleransi aplikasi navigasi vs. astrometri CCD.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam skala milenium, kemiringan ekliptika juga berubah ($\approx -46{,}8''/\text{abad}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rentang $>500$ tahun, hindari pendekatan linear $50{,}29''\cdot T$ dan gunakan matriks presesi penuh (Lieske/IAU atau Vondrák).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam $2000$ tahun, presesi memindahkan titik ekuinoks sebesar $\sim 27{,}9^\circ$ ke barat, sehingga ekuinoks Maret berpindah dari Aries ke Pisces. Latihan: bila aplikasi ponsel bintang memiliki ketelitian $\pm 0{,}1^\circ$ ($6'$), apakah selisih J2000 ke 2026 ($\sim 22'$) signifikan? (Kunci: ya, karena $22'$ hampir $4\times$ lebih besar dari toleransi.)</p>
  <h4>Batas Cakupan</h4><p>Hanya memberikan evaluasi orde besaran tanpa menyajikan algoritma Vondrák.</p>
  <h4>Keterkaitan</h4><p>Menutup bab pemodelan posisi sebelum masuk ke analisis galat Bab 15. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis zodiak klasik 2.000 tahun lalu masih berimpit dengan rasi bintang masa kini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Analisis Ketelitian dan Perambatan Galat Posisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun alat kalkulus diferensial untuk mengukur seberapa besar ketidakpastian pengukuran memengaruhi lintang, waktu, dan azimut.</p>
  <details>
  <summary><h3>A. Turunan parsial ketinggian terhadap $H$ dan $\phi$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus diferensial total $da$ untuk memetakan sensitivitas ketinggian terhadap waktu dan lintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung dampak kesalahan $\Delta H$ maupun $\Delta\phi$ terhadap ketinggian hitung $a$.</p>
  <h4>Poin bahasan</h4><ul><li>$\partial a / \partial H = -\cos\phi\sin A$ (maksimal di timur/barat).</li> <li>$\partial a / \partial \phi = \cos A$ (maksimal di utara/selatan).</li> <li>Makna fisis faktor proyeksi $\cos A$ dan $\sin A$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Turunan parsial ini diturunkan langsung dari diferensiasi persamaan dasar $\sin a = \sin\phi\sin\delta + \cos\phi\cos\delta\cos H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspresi diferensial linier: $\Delta a \approx \cos A\,\Delta\phi - \cos\phi\sin A\,\Delta H$. Pastikan semua sudut selisih berada dalam satuan yang sama (radian atau menit busur).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila benda tepat di utara ($A=0^\circ$), $\cos A=1, \sin A=0$, sehingga seluruh galat lintang $1'$ masuk penuh ke ketinggian, sedangkan galat waktu $1'$ tidak berpengaruh. Latihan: di mana posisi terbaik untuk mengamati sensitivitas lintang? (Kunci: di dekat meridian, $A=0^\circ$ atau $180^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk simpangan kecil di mana pendekatan linear valid.</p>
  <h4>Keterkaitan</h4><p>Merupakan versi umum hasil Bab 12D. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor $\cos\phi$ saat membandingkan ketidakpastian sudut waktu dengan ketidakpastian jarak.</p>
  </details>
  <details>
  <summary><h3>B. Galat penunjukan waktu terhadap bujur dan azimut</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perambatan ketidakpastian jam pengamat ke bujur geografis dan arah benda langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan spesifikasi ketelitian jam yang diperlukan untuk target akurasi bujur atau kiblat tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Relasi langsung $\Delta\lambda = 15\,\Delta t$ ($1^\text{s} = 15''$).</li> <li>Jarak di permukaan Bumi: $\Delta s = \Delta\lambda\cos\phi\cdot 111{,}32\text{ km/derajat}$.</li> <li>Dampak galat waktu terhadap azimut Matahari saat mendekati zenit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Galat waktu selalu menggeser bujur hasil astronomi sebesar $15''$ per detik waktu, tidak bergantung pada ketinggian benda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung toleransi jam maksimum: $\Delta t_{\max} = \Delta\lambda_{\text{target}} / 15''$. Di lintang $\phi$, $1^\text{s}$ jam setara dengan $463\cos\phi\text{ m}$ jarak timur-barat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($\phi=-6{,}2^\circ, \cos\phi=0{,}994$), galat jam $10$ detik menghasilkan galat bujur $150''=2{,}5'$ atau sekitar $4{,}6\text{ km}$. Latihan: berapa toleransi jam agar galat bujur di khatulistiwa tidak melampaui $1\text{ km}$? (Kunci: $1000/463\approx 2{,}16$ detik.)</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan loncatan *leap second* karena bernilai $\le 1$ detik.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat ketelitian praktis pada studi bayangan kiblat Bab 19. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Mengukur waktu bayangan kiblat hanya dengan perkiraan menit lalu mengharapkan ketelitian azimut detik busur.</p>
  </details>
  <details>
  <summary><h3>C. Dampak galat sudut sekstan dan teodolit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagaimana ketidakpastian pembacaan skala sudut, nivo, atau refraksi bergeser menjadi galat posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun anggaran galat instrumen dari daftar sumber acak dan sistematis.</p>
  <h4>Poin bahasan</h4><ul><li>Galat sistematis (indeks, refraksi bias, waktu offset) vs. galat acak (bacaan mata).</li> <li>Aturan pengurangan galat acak dengan merata-ratakan $N$ bidikan ($\sigma/\sqrt{N}$).</li> <li>Ketidakpastian refraksi membesar tajam pada $a < 10^\circ$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk sekstan laut manual, ketelitian tipikal satu bidikan sekitar $\pm 0{,}5'$–$1{,}5'$; untuk teodolit digital modern sekitar $\pm 1''$–$5''$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah galat sudut ke mil laut langsung melalui $1'=1\text{ NM}\approx 1{,}852\text{ km}$ pada garis posisi tegak lurus azimut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: merata-ratakan $9$ bidikan independen berstandar deviasi acak $30''$ memperkecil galat acak menjadi $30''/\sqrt{9}=10''$, namun tidak menghilangkan galat indeks tetap $20''$. Latihan: mengapa menggandakan jumlah bidikan tidak mengoreksi kesalahan kalibrasi indeks? (Kunci: karena galat sistematis memiliki arah dan besar yang sama di setiap pengukuran.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji statistik *chi-square* maupun penyaringan pencilan otomatis.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan metode bintang ganda Horrebow-Talcott di Bab 11D. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Melaporkan $6$ angka di belakang koma pada hasil lintang yang berasal dari pengukuran sekstan berketelitian $\pm 1'$.</p>
  </details>
  <details>
  <summary><h3>D. Perambatan galat gabungan kuadrat (RSS)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa sumber ketidakpastian independen dengan rumus akar jumlah kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ketidakpastian total $\sigma_{\text{total}}$ dan mengidentifikasi kontributor paling dominan.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus RSS: $\sigma_{\text{total}} = \sqrt{\sum_i (\partial f/\partial x_i)^2\sigma_{x_i}^2}$.</li> <li>Sifat dominasi: suku terbesar hampir menentukan seluruh total galat.</li> <li>Prioritas perbaikan instrumen berdasarkan anggaran galat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus RSS berlaku apabila sumber galat bersifat independen (tidak berkorelasi) dan distribusinya simetris di sekitar nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kontribusi tiap faktor dalam satuan yang sama (mis. detik busur atau menit busur), kuadratkan, jumlahkan, lalu akar kuadratkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila galat bacaan $\sigma_1=12''$, galat nivo $\sigma_2=5''$, dan ketidakpastian refraksi $\sigma_3=15''$, maka $\sigma_{\text{total}}=\sqrt{144+25+225}=\sqrt{394}\approx 19{,}8''$. Latihan: faktor mana yang paling efektif diperbaiki dahulu? (Kunci: refraksi $15''$, mis. dengan mengamati bintang lebih tinggi.)</p>
  <h4>Batas Cakupan</h4><p>Galat korelasi (seperti suhu dan tekanan pada rumus refraksi) tidak dimodelkan dengan kovarians penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka evaluasi hasil uji lapangan di Bab 19F. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan semua deviasi standar secara linear ($12+5+15=32''$) tanpa dasar korelasi penuh.</p>
  </details>
  <details>
  <summary><h3>E. Strategi memilih objek langit optimal</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria praktis pemilihan pasangan bintang atau waktu pengamatan untuk meminimalkan elips galat posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih sasaran terbaik untuk menentukan lintang, bujur, maupun *fix* dua garis posisi.</p>
  <h4>Poin bahasan</h4><ul><li>Beda sudut azimut ideal $90^\circ$ untuk dua garis posisi (*fix* dua bintang).</li> <li>Batas bawah ketinggian $a \ge 15^\circ$–$20^\circ$ untuk menghindari ketidakpastian refraksi.</li> <li>Batas atas ketinggian $a \le 75^\circ$ untuk menghindari sensitivitas azimut dekat zenit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kualitas geometris perpotongan dua garis posisi berbanding terbalik dengan $\sin|\Delta A|$, sehingga mencapai optimal di $\Delta A=90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rentang kerja emas $20^\circ \le a \le 70^\circ$ bagi pengamatan azimut dan waktu, serta pilih tiga bintang berselisih azimut $\sim 120^\circ$ bila melakukan *three-star fix*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua bintang pada $A_1=45^\circ$ dan $A_2=135^\circ$ ($\Delta A=90^\circ$) menghasilkan *cocked hat* / ketidakpastian minimum, jauh lebih baik daripada $\Delta A=10^\circ$ ($1/\sin 10^\circ\approx 5{,}8\times$ lebih besar galatnya). Latihan: sebutkan mengapa memilih 3 bintang terpisah $120^\circ$ menguntungkan secara geometris. (Kunci: galat tetap dari dip atau indeks akan membentuk segitiga kecil yang pusatnya mengeliminasi bias seragam.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi *dilutions of precision* (GDOP) GNSS penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori kalkulus Bab 15 ke praktik lapangan Bab 17. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Memilih dua bintang yang tampak berdekatan di rasi yang sama untuk mencari titik potong posisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Integrasi Koordinat Langit dan Sistem Pemetaan Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan astronomi sferis klasik dengan sistem koordinat galaktika, kerangka ICRS, dan representasi vektor perangkat lunak modern.</p>
  <details>
  <summary><h3>A. Sistem koordinat galaktika $(l, b)$ secara ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bidang dasar Bima Sakti beserta hubungannya dengan koordinat ekuator J2000.0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menafsirkan bujur $l$ dan lintang galaktika $b$ serta arah pusat galaksi.</p>
  <h4>Poin bahasan</h4><ul><li>Kutub Utara Galaktika (NGP) J2000.0: $\alpha_{\text{NGP}}\approx 192{,}8595^\circ, \delta_{\text{NGP}}\approx +27{,}1283^\circ$.</li> <li>Arah pusat galaksi (Sgr A*): $(l, b)\approx (0^\circ, 0^\circ)$.</li> <li>Kegunaan koordinat $(l, b)$ dalam pemetaan debu dan struktur Bima Sakti.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bujur galaktika $l\in[0^\circ,360^\circ)$ diukur dari arah pusat galaksi sepanjang bidang Bima Sakti; lintang $b\in[-90^\circ,+90^\circ]$ ke utara/selatan bidang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi $(\alpha,\delta)\to(l,b)$ memakai hukum kosinus dan `atan2` identik dengan konversi ekuator–horizontal, cukup dengan mengganti $(\phi,\lambda)$ ke parameter kutub NGP dan sudut simpul $l_0\approx 122{,}9319^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang tepat di bidang Bima Sakti memiliki $b=0^\circ$. Arah anti-pusat galaksi berada pada $l=180^\circ, b=0^\circ$. Latihan: mengapa katalog bintang navigasi tidak memakai $(l,b)$? (Kunci: karena rotasi harian Bumi sejajar sumbu ekuator, bukan sumbu galaktika.)</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi parameter dasar IAU 1958 yang ditransformasi ke J2000.0 tanpa membahas koordinat supergalaktika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keluarga sistem koordinat bola selain horizontal (Bab 3), ekuator (Bab 4), dan ekliptika (Bab 9). (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Mengira pusat galaksi berada di $l=180^\circ$ atau menggunakan parameter NGP B1950 untuk data J2000.</p>
  </details>
  <details>
  <summary><h3>B. Bingkai referensi ICRS dan kaitannya dengan J2000.0</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peralihan dari sistem berbasis sumbu Bumi (FK5) menuju kerangka inersia kuasar jauh (ICRS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan perbedaan konseptual antara ICRS dan ekuator/ekuinoks dinamis J2000.0.</p>
  <h4>Poin bahasan</h4><ul><li>ICRS berbasis posisi radio kuasar ekstragalaktik tanpa gerak diri berarti.</li> <li>Kesesuaian sumbu ICRS dengan J2000.0 hingga batas beberapa puluh milliarcsecond.</li> <li>Kegunaan *frame bias* pada astrometri presisi tinggi (Gaia/VLBI).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ICRS adalah bingkai standar IAU modern yang bebas dari gerak rotasi dan presesi Bumi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk seluruh perhitungan trigonometri sferis tingkat sarjana/navigasi (ketelitian $>0{,}1''$), koordinat ICRS dapat diperlakukan berimpit dengan J2000.0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katalog modern seperti Gaia DR3 menyajikan posisi bintang dalam ICRS. Latihan: mengapa kuasar dipakai untuk mengunci ICRS? (Kunci: karena jaraknya miliaran tahun cahaya sehingga gerak sudutnya praktis nol.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas reduksi VLBI maupun koreksi relativistik cahaya.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal muasal label 'J2000/ICRS' pada katalog modern. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Mengira koordinat ICRS bergeser setiap tahun seperti koordinat *true of date*.</p>
  </details>
  <details>
  <summary><h3>C. Vektor arah satuan 3D versus sudut bola dalam kode</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan implementasi berbasis matriks rotasi $3\times 3$ di perangkat lunak dibandingkan rumus trigonometri bola terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai transformasi ekliptika $\to$ ekuator $\to$ horizontal sebagai perkalian matriks rotasi.</p>
  <h4>Poin bahasan</h4><ul><li>Bebas pembagian nol dan bebas lonjakan singularitas dekat kutub/zenit.</li> <li>Matriks rotasi sumbu dasar $R_x(\varepsilon), R_y(\cdot), R_z(H)$.</li> <li>Ekstraksi sudut akhir cukup satu kali di tahap keluaran dengan `atan2`.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Vektor kartesian ekuatorial satuan ditulis $\vec{v} = (\cos\delta\cos\alpha,\ \cos\delta\sin\alpha,\ \sin\delta)^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rotasi presesi maupun perubahan bingkai bersifat ortogonal ($R^T R = I$), sehingga inversnya cukup memakai transpos $R^T$ tanpa kehilangan presisi numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengonversi vektor ekliptika $\vec{v}_{\text{ecl}}$ ke ekuator $\vec{v}_{\text{eq}}$, terapkan rotasi sumbu-$X$ sebesar $-\varepsilon$: $y_{\text{eq}}=y\cos\varepsilon - z\sin\varepsilon$, $z_{\text{eq}}=y\sin\varepsilon + z\cos\varepsilon$. Latihan: apa panjang vektor $\vec{v}_{\text{eq}}$ bila $\|\vec{v}_{\text{ecl}}\|=1$? (Kunci: tetap $1$ karena matriks rotasi bersifat ortogonal.)</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan implementasi pustaka penuh seperti ERFA/SOFA.</p>
  <h4>Keterkaitan</h4><p>Menawarkan alternatif bebas singularitas terhadap Bab 7B. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Memakai urutan perkalian matriks yang terbalik atau tanda sudut rotasi yang tidak sesuai kaidah tangan kanan.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi tanda bujur geografis: timur positif vs. barat positif</h3></summary>
  <p><strong>Catatan:</strong> Mencegah galat terbesar dalam pertukaran data antar-buku astronomi klasik dan perangkat GPS/GIS modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit rumus buku sumber untuk memastikan apakah $\lambda$ positif ke Timur atau positif ke Barat.</p>
  <h4>Poin bahasan</h4><ul><li>Konvensi IAU / ISO / GPS modern: Timur positif ($+106{,}85^\circ$ untuk Jakarta).</li> <li>Konvensi klasik Meeus (1998) / sebagian almanak lama: Barat positif ($-106{,}85^\circ$).</li> <li>Cara uji cepat dengan nilai LST di wilayah Indonesia atau Amerika.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Di buku ini ditetapkan tegas: bujur Timur bernilai positif ($+\lambda_E$), sehingga $\mathrm{LST} = \mathrm{GMST} + \lambda/15$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menyalin rumus dari buku referensi mana pun, uji dengan contoh Jakarta ($\text{UTC}+7$): LST harus sekitar $7$ jam lebih besar daripada GMST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($106{,}85^\circ$ BT), pada konvensi ISO tertulis $\lambda=+106{,}85^\circ$, sedangkan pada konvensi Barat-positif tertulis $L=-106{,}85^\circ$. Latihan: jika sebuah skrip memberi LST Jakarta $7$ jam *lebih kecil* dari GMST, konvensi tanda apa yang dilanggar? (Kunci: tanda bujur terbalik antara Timur-positif dan Barat-positif.)</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup bujur geografis; konvensi bujur astronomis sudah dikunci ke timur pada Bab 4B.</p>
  <h4>Keterkaitan</h4><p>Berlaku lintas Bab 5B, 12C, dan 19A. (Rujukan: Meeus, 1998; USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus `LHA = GHA - L` dari referensi Barat-positif lalu memasukkan bujur Timur bernilai positif.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi konsistensi tabel efemeris digital</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa sebelum menggunakan data keluaran perangkat lunak efemeris atau layanan daring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi sistem waktu (UT/UTC/TT/WIB), epok (*of-date*/J2000), dan jenis posisi (*apparent*/geometris) dari tabel efemeris.</p>
  <h4>Poin bahasan</h4><ul><li>Pengecekan skala waktu: apakah tabel dalam UTC, TT, atau waktu zona lokal.</li> <li>Pengecekan status refraksi: *refracted* vs. *airless*.</li> <li>Pengecekan pusat pengamat: geosentris vs. toposentris.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel efemeris profesional (seperti JPL Horizons atau Astronomical Almanac) memberi metadata eksplisit di bagian tajuk kolom.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan satu titik uji (misalnya saat Matahari transit meridian lokal) antara keluaran efemeris dan rumus mandiri untuk memastikan konvensi identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat membandingkan tinggi Matahari pukul 12.00 WIB, pastikan apakah layanan daring sudah menambahkan refraksi ($\sim 0{,}5'$–$5'$) dan sudah memakai $\Delta T$ (selisih TT$-$UT $\approx 69$ detik pada dekade 2020-an). Latihan: mengapa $\Delta T$ lebih penting bagi posisi Bulan daripada bintang? (Kunci: karena Bulan bergerak $\sim 0{,}5''/\text{detik}$, jadi $69$ detik menggeser posisinya $\sim 35''$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas instalasi pustaka pemrograman tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk latihan terpadu Bab 17. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Membandingkan keluaran posisi *apparent* ber-refraksi dengan posisi *astrometric J2000* lalu mengira salah satu rumusnya keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Transformasi dan Reduksi Pengamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima skenario kerja lengkap dari data mentah hingga kesimpulan akhir untuk menguji penguasaan seluruh rumus Bab 1–16.</p>
  <details>
  <summary><h3>A. Reduksi lengkap pengamatan bintang malam</h3></summary>
  <p><strong>Catatan:</strong> Melatih alur menyeluruh dari pembacaan sekstan/teodolit dan jam UT hingga validasi identitas bintang katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah data mentah $(H_s, A, \text{UT}, \phi, \lambda)$ menjadi $(\alpha, \delta)$ dan mencocokkannya dengan katalog.</p>
  <h4>Poin bahasan</h4><ul><li>Reduksi tinggi $H_s \to H_a \to H_o$ dengan dip dan Bennett.</li> <li>Perhitungan GMST $\to$ LST dari UT dan bujur.</li> <li>Konversi balik $(a, A, \phi) \to (\delta, H)$ lalu $\alpha = \mathrm{LST} - H$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan konvensi konsisten: $A$ dari Utara searah jarum jam, bujur Timur positif, $H$ positif di barat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti alur empat blok berurutan: (1) reduksi sudut, (2) reduksi waktu, (3) penyelesaian segitiga paralaktik balik, (4) uji *round-trip* ke $(a, A)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lokasi $\phi=+35{,}0^\circ$, setelah reduksi didapat $a_0=45{,}07^\circ, A=104{,}74^\circ$, dan $\mathrm{LST}=15^\text{j}00^\text{m}$. Konversi balik memberi $\delta=+15{,}00^\circ, H=-45{,}00^\circ=-3^\text{j}00^\text{m}$, sehingga $\alpha=15-(-3)=18^\text{j}00^\text{m}$. Latihan: jika ternyata bintang di katalog memiliki $\alpha=18^\text{j}00^\text{m}12^\text{s}$, berapa selisih waktunya? (Kunci: $12$ detik sideris, atau $3'$ sudut waktu.)</p>
  <h4>Batas Cakupan</h4><p>Data soal dirancang pada skala ketelitian menit busur tanpa koreksi aberasi tahunan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5, 7, dan 13 dalam satu alur kerja. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Melompati koreksi refraksi pada bintang rendah sebelum menghitung $\delta$ dan $H$.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan terbit, transit, dan terbenam Matahari pada solstis</h3></summary>
  <p><strong>Catatan:</strong> Menyusun jadwal lengkap satu hari surya dengan menyertakan koreksi refraksi, semidiameter, bujur zona, dan $\mathrm{EoT}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghasilkan waktu terbit, kulminasi atas, terbenam, dan panjang siang dalam waktu zona lokal (WIB).</p>
  <h4>Poin bahasan</h4><ul><li>Input $\phi, \lambda$, zona waktu, $\delta_\odot$, dan $\mathrm{EoT}$.</li> <li>Penggunaan $a_0=-50'$ ($-0{,}8333^\circ$) pada rumus $H_0$.</li> <li>Konversi LAT $\to$ LMT $\to$ WIB.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan deklinasi solstis $\delta_\odot=+23{,}44^\circ$ (Juni) atau $-23{,}44^\circ$ (Desember) sebagai kasus uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung transit $\mathrm{WIB}=12 - \mathrm{EoT} - (\lambda-105^\circ)/15$, lalu hitung setengah siang $T_{\text{half}}=H_0/15$. Terbit = transit $- T_{\text{half}}$, terbenam = transit $+ T_{\text{half}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di Jakarta ($\phi=-6{,}2^\circ, \lambda=106{,}85^\circ$) pada 21 Juni ($\delta=+23{,}44^\circ, \mathrm{EoT}\approx -1{,}7^\text{m}$), koreksi bujur $-7{,}4^\text{m}$ memberi transit $\approx 11^\text{j}54{,}3^\text{m}$ WIB. Dengan $H_0=88{,}21^\circ$ ($5^\text{j}52{,}8^\text{m}$), terbit $\approx 06^\text{j}01^\text{m}$ WIB dan terbenam $\approx 17^\text{j}47^\text{m}$ WIB. Latihan: hitung ulang waktu transit bila $\mathrm{EoT}=+3{,}5^\text{m}$. (Kunci: $12 - 3{,}5^\text{m} - 7{,}4^\text{m} = 11^\text{j}49{,}1^\text{m}$ WIB.)</p>
  <h4>Batas Cakupan</h4><p>Memakai $\delta_\odot$ dan $\mathrm{EoT}$ konstan selama satu hari (galat $<1$ menit).</p>
  <h4>Keterkaitan</h4><p>Menguji keterpaduan Bab 5D dan Bab 8C–D. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Salah tanda koreksi bujur lokal sehingga kota di sebelah timur garis tengah zona justru tampak mengalami transit lebih lambat.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi lintang dari transit ganda bintang utara-selatan</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan metode Horrebow-Talcott untuk memisahkan bias instrumen tetap dari nilai lintang sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi ada tidaknya galat nol indeks serta menghitung lintang bebas bias.</p>
  <h4>Poin bahasan</h4><ul><li>Dua data bintang $z_N$ dan $z_S$ dengan waktu berdekatan.</li> <li>Perbandingan $\phi_N = \delta_N - z_N$ dan $\phi_S = \delta_S + z_S$.</li> <li>Interpretasi selisih $(\phi_N - \phi_S)/2$ sebagai taksiran galat nol instrumen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika ada bias jarak zenit $+\epsilon$ seragam, maka $\phi_N$ turun sebesar $\epsilon$ sedangkan $\phi_S$ naik sebesar $\epsilon$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\phi_{\text{rata}} = (\phi_N + \phi_S)/2$ dan estimasi bias $\hat{\epsilon} = (\phi_S - \phi_N)/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data bintang utara ($\delta_N=+20^\circ 00', z_N=26^\circ 15'$) memberi $\phi_N=-6^\circ 15'$, dan bintang selatan ($\delta_S=-32^\circ 20', z_S=26^\circ 13'$) memberi $\phi_S=-6^\circ 07'$. Lintang bebas bias $\phi_{\text{rata}}=-6^\circ 11'$ LS dengan dugaan bias indeks $\hat{\epsilon}=+4'$. Latihan: cek bahwa mengurangkan $4'$ dari kedua $z$ menyamakan kedua lintang. (Kunci: $20^\circ-26^\circ 11'=-6^\circ 11'$ dan $-32^\circ 20'+26^\circ 09'=-6^\circ 11'$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan perubahan suhu atmosfer ekstrem di antara dua transit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara numerik metode Bab 11D. (Rujukan: Smart &amp; Green, 1977.)</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata dua lintang tanpa menelaah selisih besar yang mungkin berasal dari salah identifikasi bintang.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis selisih waktu dan bujur terhadap efemeris</h3></summary>
  <p><strong>Catatan:</strong> Melatih pelacakan sumber kesalahan ketika hasil bujur astronomi menyimpang jauh dari koordinat GPS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan apakah selisih $1^\circ$–$15^\circ$ berasal dari salah tanda $\mathrm{EoT}$, salah zona waktu, atau salah pembulatan.</p>
  <h4>Poin bahasan</h4><ul><li>Pemetaan cepat besarnya deviasi ke penyebab khas (mis. $15^\circ = 1$ jam zona).</li> <li>Pengecekan tanda bujur pada perhitungan LMT vs. UT.</li> <li>Pemeriksaan satuan $1^\text{m}$ waktu $= 15'$ busur.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap $1^\text{j}$ kesalahan zona waktu menimbulkan lompatan bujur tepat $15^\circ$; setiap $4$ menit kesalahan waktu menimbulkan lompatan $1^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit berurutan: cek besar selisih $\Delta\lambda$, bagi $15^\circ$ untuk melihat dalam satuan jam/menit waktu, lalu cocokkan dengan nilai $\mathrm{EoT}$ atau offset zona.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila hasil bujur di Yogyakarta ($\lambda=110{,}37^\circ$) tercatat $125{,}37^\circ$ (selisih $+15^\circ$), hampir pasti terdapat kesalahan offset zona waktu sebesar $1$ jam (memakai UTC+8 alih-alih UTC+7). Latihan: bila bujur meleset sekitar $3{,}75^\circ$ ke barat, kira-kira berapa menit selisih waktunya? (Kunci: $3{,}75/15\times 60 = 15$ menit, ciri khas lupa $\mathrm{EoT}$.)</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis aljabar; bukan pelacakan kesalahan perangkat keras GPS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5D dan Bab 12C dengan protokol audit Bab 18. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Langsung mengubah data pengamatan mentah alih-alih mengaudit tanda rumus konversi waktu terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Pengecekan konsistensi menyeluruh segitiga paralaktik</h3></summary>
  <p><strong>Catatan:</strong> Menguji satu himpunan lengkap $(\phi, \delta, H, a, A)$ terhadap seluruh identitas hukum sinus, kosinus, dan batas geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi bahwa kelima besaran segitiga astronomi saling konsisten dalam satu toleransi pembulatan.</p>
  <h4>Poin bahasan</h4><ul><li>Uji hukum kosinus tinggi $\sin a = \sin\phi\sin\delta+\cos\phi\cos\delta\cos H$.</li> <li>Uji hukum sinus $\cos a\sin A = -\cos\delta\sin H$.</li> <li>Uji kuadran tanda $\sin H$ dan $\sin A$ yang saling berlawanan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Data lima-tupel dinyatakan konsisten apabila residu setiap persamaan lebih kecil dari ambang pembulatan (mis. $<0{,}001$ untuk trigonometri tiga desimal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan ketiga uji secara terpisah; lulus hukum kosinus saja tidak cukup untuk menangkap kesalahan tanda $H$ atau kuadran $A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\phi=+35^\circ, \delta=+15^\circ, H=-45^\circ, a=45{,}07^\circ, A=104{,}74^\circ$: $\cos a\sin A = 0{,}7062\times 0{,}9671 = +0{,}6830$, sementara $-\cos\delta\sin H = -0{,}9659\times(-0{,}7071) = +0{,}6830$ (identik). Latihan: uji tanda apa yang muncul jika seseorang keliru menulis $A=255{,}26^\circ$ untuk $H=-45^\circ$? (Kunci: $\sin A$ menjadi negatif, bertentangan dengan $+0{,}6830$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya memeriksa konsistensi geometris internal, tidak memverifikasi keakuratan alat ukur.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan pamungkas sebelum daftar audit Bab 18. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Merasa puas setelah mengecek satu rumus tinggi saja tanpa memverifikasi hukum sinus untuk azimut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kesalahan Umum dan Audit Perhitungan Astronomi Sferis</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kegagalan paling sering dijumpai dalam komputasi astronomi sferis serta daftar periksa audit sebelum hasil diterbitkan.</p>
  <details>
  <summary><h3>A. Kekeliruan konvensi arah azimut dan tanda sudut waktu</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara mencegah kesalahan $180^\circ$ akibat tertukarnya acuan Utara/Selatan dan kesalahan cermin timur-barat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi dan memperbaiki bug arah kompas maupun tanda $H$ pada catatan manual atau skrip kode.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus campur aduk $A_N$ (Utara $=0^\circ$) vs. $A_S$ (Selatan $=0^\circ$).</li> <li>Kasus tertukar tanda $H>0$ (barat) vs. $H<0$ (timur).</li> <li>Penulisan label arah mata angin pendamping (mis. 'NW / Barat Laut').</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Selalu cantumkan frasa konvensi pada keluaran numerik: 'diukur dari Utara sejati searah jarum jam'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat dengan Matahari pagi di ekuator: $H<0$ harus selalu menghasilkan $A\approx 90^\circ$ (Timur), dan sore hari ($H>0$) harus menghasilkan $A\approx 270^\circ$ (Barat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang programmer mengambil rumus `tan A = sin H / (cos H sin phi - tan dec cos phi)` dari buku klasik tanpa menambah $180^\circ$, sehingga Matahari terbit terbaca di $270^\circ$ alih-alih $90^\circ$. Latihan: apa perbaikan paling aman bila menemukan kasus seperti ini? (Kunci: tambahkan $180^\circ$ atau pakai ekspresi `atan2(-cos d sin H, sin d cos p - cos d sin p cos H)`.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbedaan Utara sejati vs. Utara magnetik kompas lokal (dibahas di Bab 19F).</p>
  <h4>Keterkaitan</h4><p>Merangkum disiplin tanda dari Bab 3B dan Bab 4C. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menghafal satu rumus `tan A` tanpa menguji arah terbit/terbenam Matahari pada tanggal ekuinoks.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan satuan derajat, radian, dan jam</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mekanisme deteksi kesalahan satuan saat memasukkan sudut ke kalkulator ilmiah maupun bahasa pemrograman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pengujian batas cepat untuk menangkap salah mode `DEG`/`RAD` dan salah faktor $15$.</p>
  <h4>Poin bahasan</h4><ul><li>Kalkulator dalam mode RAD saat menginput $30$ derajat ($\sin 30\approx -0{,}988$).</li> <li>Pemrograman Python/C yang selalu mengharuskan radian pada `math.sin`.</li> <li>Asensio rekta/sudut waktu dimasukkan sebagai jam alih-alih dikalikan $15$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan sufiks nama variabel eksplisit (`phi_deg`, `phi_rad`, `H_hr`, `H_deg`) untuk mencegah pencampuran satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengujian cepat: pastikan `sin(30_deg) == 0.5`. Jika program menghasilkan angka acak pada rentang $[0,1]$, periksa konversi radian di baris pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasukkan $\alpha=6$ jam langsung ke `cos(6)` alih-alih `cos(math.radians(6*15))` menghasilkan $+0{,}960$ (salah) alih-alih $0{,}000$ (benar). Latihan: berapa nilai `sin(90°)` bila benar versus `sin(90 rad)` yang salah? (Kunci: benar $=1{,}000$, salah $\approx +0{,}894$.)</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada konversi satuan komputasi sudut dan waktu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan dasar satuan Bab 1D. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi trigonometri bawaan bahasa pemrograman otomatis memakai derajat.</p>
  </details>
  <details>
  <summary><h3>C. Salah kuadran pada invers trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan bukti kegagalan `arcsin`, `arccos`, dan `arctan` satu argumen pada rentang sudut $0^\circ$–$360^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan setiap hasil invers ke kuadran yang benar atau menggantinya dengan `atan2`.</p>
  <h4>Poin bahasan</h4><ul><li>`arcsin` hanya mengembalikan $[-90^\circ, +90^\circ]$.</li> <li>`arccos` hanya mengembalikan $[0^\circ, 180^\circ]$.</li> <li>`arctan` satu argumen tidak membedakan kuadran II dari IV maupun I dari III.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada bola langit, ketinggian $a$ dan deklinasi $\delta$ aman memakai `arcsin`, sedangkan azimut $A$, asensio rekta $\alpha$, dan bujur ekliptika $\lambda$ wajib memakai `atan2`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali melihat `atan(y/x)` dalam referensi, konversikan secara manual menjadi `atan2(y, x)` dan verifikasi bahwa tanda pembilang maupun penyebut dipertahankan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumus kiblat Jakarta memiliki $y=\sin(-67{,}02^\circ)=-0{,}9206$ dan $x=+0{,}4322$. Memakai `atan(y/x)` memberi $-64{,}85^\circ$ (dinormalisasi $295{,}15^\circ$), namun untuk kota di barat Makkah dengan $x<0$, `atan` gagal sebesar $180^\circ$ sementara `atan2` tetap tepat. Latihan: sebutkan mengapa `arccos` tidak bisa langsung dipakai untuk menentukan apakah bintang berada di timur atau barat. (Kunci: karena $\cos(-H)=\cos(+H)$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cabang kompleks invers trigonometri.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan kode baku dari Bab 6E dan Bab 7. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menerapkan `abs()` sebelum `atan` sehingga kehilangan seluruh informasi tanda kuadran.</p>
  </details>
  <details>
  <summary><h3>D. Pengabaian refraksi, dip, dan perataan waktu</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan besar penyimpangan numerik yang muncul saat koreksi fisis dianggap terlalu kecil untuk dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai koreksi mana yang wajib disertakan untuk tingkat ketelitian derajat, menit busur, maupun detik busur.</p>
  <h4>Poin bahasan</h4><ul><li>Dampak pengabaian refraksi dekat horizon ($\sim 34'\approx 0{,}57^\circ$).</li> <li>Dampak pengabaian $\mathrm{EoT}$ terhadap waktu surya (hingga $16^\text{m}\approx 4^\circ$ sudut waktu).</li> <li>Dampak pengabaian dip pada kapal setinggi $25\text{ m}$ ($\sim 8{,}8'$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel ambang ketelitian membantu mencegah pemborosan usaha sekaligus menghindari bias besar tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk target $\pm 0{,}1^\circ$ ($6'$): $\mathrm{EoT}$, presesi (bila epok $>10$ th), refraksi (bila $a<10^\circ$), dip (bila $h>10\text{ m}$), dan semidiameter Matahari wajib dihitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengabaikan $\mathrm{EoT}=+16^\text{m}$ saat menghitung azimut Matahari sekitar pukul 11.30 di bulan November menggeser sudut waktu sebesar $4^\circ$, yang di dekat zenit dapat memutar azimut puluhan derajat. Latihan: koreksi mana yang lebih besar pada tinggi Matahari $5^\circ$: refraksi ($\sim 10'$) atau paralaks ($\sim 0{,}15'$)? (Kunci: refraksi, hampir $70\times$ lebih besar.)</p>
  <h4>Batas Cakupan</h4><p>Hanya memberikan panduan orde besaran untuk astronomi pengamatan visual/navigasi.</p>
  <h4>Keterkaitan</h4><p>Merangkum implikasi Bab 5D dan Bab 13. (Rujukan: Green, 1985.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi $16$ menit $\mathrm{EoT}$ dengan alasan 'cuma beberapa menit' padahal $1^\text{m}=0{,}25^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa audit mandiri sebelum publikasi hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan enam langkah pemeriksaan akhir yang dapat dicentang pada setiap proyek perhitungan astronomi sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan daftar periksa ringkas ini untuk mengaudit tabel efemeris, laporan survei, atau aplikasi arah kiblat.</p>
  <h4>Poin bahasan</h4><ul><li>Cek definisi koordinat, konvensi tanda bujur/azimut, dan epok.</li> <li>Cek batas domain `asin`/`acos` dan penggunaan `atan2`.</li> <li>Cek *round-trip*, hukum sinus, dan angka penting sesuai ketidakpastian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Audit dinyatakan tuntas hanya bila keenam butir memiliki bukti hitung verifikasi (bukan sekadar asumsi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan audit: (1) Metadata satuan &amp; konvensi; (2) Uji kasus khusus (ekuinoks/ekuator); (3) Uji *round-trip*; (4) Verifikasi reduksi fisis (refraksi/dip/EoT); (5) Pengecekan silang dengan almanak resmi; (6) Pelaporan batas akurasi &amp; angka penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mengaudit skrip terbit Matahari Jakarta, jalankan kasus uji ekuinoks di khatulistiwa ($\phi=0^\circ, \delta=0^\circ, a_0=0^\circ$) yang wajib memberi $H_0=90^\circ$ dan $A_{\text{terbit}}=90^\circ$. Latihan: tambahkan satu kasus uji batas untuk bintang tepat di kutub utara ($\delta=+90^\circ$). (Kunci: ketinggian konstan $a=\phi$ untuk semua $H$.)</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit keamanan perangkat lunak atau lisensi data.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin audit untuk studi kasus penuh Bab 19. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Menguji rumus hanya pada satu kota dan satu tanggal acak tanpa menguji kasus batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Penentuan Arah Kiblat dengan Posisi Matahari</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh perangkat trigonometri sferis, transformasi koordinat, waktu surya, dan analisis galat pada studi kasus perhitungan arah kiblat dan verifikasi bayangan Matahari.</p>
  <details>
  <summary><h3>A. Segitiga bola kutub–pengamat–Ka'bah</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan arah kiblat sebagai sudut azimut busur lingkaran besar terpendek dari lokasi pengamat menuju koordinat Ka'bah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melabeli simpul, sisi, dan sudut segitiga bola penentuan kiblat di seluruh permukaan Bumi.</p>
  <h4>Poin bahasan</h4><ul><li>Tiga simpul: Kutub Utara ($P$), Lokasi Pengamat ($O$), dan Ka'bah ($K$).</li> <li>Koordinat Ka'bah baku: $\phi_K \approx 21{,}422487^\circ$ LU, $\lambda_K \approx 39{,}826206^\circ$ BT.</li> <li>Sisi $PO=90^\circ-\phi$, $PK=90^\circ-\phi_K$, dan sudut kutub $\Delta\lambda = \lambda_K - \lambda$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada bola Bumi ideal, arah kiblat adalah azimut awal $A_Q$ diukur dari Utara sejati searah jarum jam sepanjang busur lingkaran besar terpendek menuju Makkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa untuk lokasi di Indonesia ($\lambda > \lambda_K$), selisih $\Delta\lambda = \lambda_K - \lambda$ bernilai negatif (arah barat), sehingga azimut kiblat berada di kuadran IV ($270^\circ < A_Q < 360^\circ$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi Jakarta ($\phi=-6{,}2088^\circ, \lambda=106{,}8456^\circ$), $\Delta\lambda = 39{,}8262 - 106{,}8456 = -67{,}0194^\circ$. Latihan: apakah $\Delta\lambda$ bernilai positif atau negatif bagi pengamat di London ($\lambda=-0{,}1276^\circ$)? (Kunci: positif $+39{,}95^\circ$, sehingga arah kiblat ke tenggara.)</p>
  <h4>Batas Cakupan</h4><p>Jarak busur lingkaran besar rinci dan rute pelayaran dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung struktur segitiga bola Bab 6. (Rujukan: Smart &amp; Green, 1977; Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menarik garis lurus pada peta Mercator datar (yang menghasilkan arah rumb/loxodrome berbeda dari lingkaran besar).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan rumus azimut kiblat dengan atan2</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksak $A_Q$ menggunakan identitas kotangen empat unsur yang bebas dari perhitungan jarak sudut $c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung azimut kiblat eksak model bola untuk sembarang kota di dunia tanpa risiko salah kuadran.</p>
  <h4>Poin bahasan</h4><ul><li>Pembilang: $y = \sin(\lambda_K - \lambda)$.</li> <li>Penyebut: $x = \cos\phi\tan\phi_K - \sin\phi\cos(\lambda_K - \lambda)$.</li> <li>Hasil akhir: $A_Q = \operatorname{atan2}(y, x)\bmod 360^\circ$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus ini sah di seluruh bola Bumi kecuali tepat di Ka'bah atau titik antipodenya di Samudra Pasifik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi $\phi, \phi_K, \Delta\lambda$ ke radian terlebih dahulu. Jika `atan2` negatif, tambahkan $360^\circ$ untuk memperoleh bearing $[0^\circ,360^\circ)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: verifikasi kota besar Indonesia (model bola): Jakarta ($-6{,}2088^\circ, 106{,}8456^\circ$) $\implies A_Q=295{,}15^\circ$; Banda Aceh ($5{,}5483^\circ, 95{,}3238^\circ$) $\implies A_Q=292{,}17^\circ$; Yogyakarta ($-7{,}7956^\circ, 110{,}3695^\circ$) $\implies A_Q=294{,}71^\circ$; Surabaya ($-7{,}2575^\circ, 112{,}7521^\circ$) $\implies A_Q=294{,}03^\circ$. Latihan: mengapa $A_Q$ Banda Aceh lebih kecil (lebih dekat Barat) daripada Jakarta? (Kunci: karena Banda Aceh lebih ke utara sehingga lintangnya lebih dekat ke lintang Makkah.)</p>
  <h4>Batas Cakupan</h4><p>Menggunakan model bola sempurna; koreksi kepepatan Bumi dibahas pada Subbab 19C.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kaidah `atan2` dari Bab 6E. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `atan(y/x)` satu argumen sehingga kota di Amerika/Eropa Barat atau dekat antipode meleset $180^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Model bola versus koreksi elipsoid WGS-84</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil azimut bola sederhana dengan geodesik elipsoid (mis. Vincenty) untuk menilai tingkat signifikansinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan besarnya perbedaan sudut antara model bola dan model elipsoid Bumi pada lintang tropis dan menengah.</p>
  <h4>Poin bahasan</h4><ul><li>Kepepatan Bumi WGS-84 ($f = 1/298{,}257223563$).</li> <li>Orde perbedaan azimut bola vs. elipsoid di Indonesia (umumnya $<0{,}15^\circ$ atau $<9'$).</li> <li>Kapan konversi lintang geodesik ke geosentris $\tan\phi'=(1-f)^2\tan\phi$ cukup memadai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada bola Bumi, garis normal tegak lurus permukaan menuju pusat; pada elipsoid WGS-84, garis normal menyimpang sedikit dari arah pusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pemetaan masjid berketelitian detik busur, gunakan solusi geodesik elipsoid (Vincenty/Karney). Untuk edukasi trigonometri bola, sebutkan asumsi model bola secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bagi banyak kota di Jawa dan Sumatra, selisih antara azimut bola dan elipsoid WGS-84 hanya berkisar beberapa menit busur ($0{,}02^\circ$–$0{,}12^\circ$), jauh lebih kecil dari galat kompas ponsel ($5^\circ$–$20^\circ$). Latihan: sebutkan mengapa perbedaan bola-elipsoid mengecil di dekat khatulistiwa dan kutub untuk arah barat-timur? (Kunci: karena jari-jari kelengkungan dan arah meridian menjadi hampir simetris terhadap ekuator/poros.)</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan perbandingan orde besaran; tidak menurunkan iterasi Vincenty lengkap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri bola ideal ke batas geodesi nyata. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Mencampur koordinat Ka'bah berpresisi sub-detik dari WGS-84 namun menganggap model bola menghasilkan presisi milimeter di seluruh dunia.</p>
  </details>
  <details>
  <summary><h3>D. Waktu bayangan Matahari searah kiblat (Rashd al-Qiblah harian)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jam tepat ketika bayangan tongkat vertikal (*gnomon*) menunjuk tepat ke arah kiblat atau berlawanan $180^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sudut waktu $H_Q$ saat azimut Matahari sama dengan $A_Q$ atau $A_Q-180^\circ$.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan bantu segitiga bola dengan sudut pembantu $U$.</li> <li>Hubungan $\cos(H_Q - U) = \tan\delta_\odot\cos U / \tan\phi$ (atau bentuk ekuivalen `atan2`).</li> <li>Konversi $H_Q \to \mathrm{LAT} \to \mathrm{LMT} \to$ WIB dan pemeriksaan tinggi Matahari $>0^\circ$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena bayangan mengarah berlawanan dengan Matahari, tongkat menunjuk ke kiblat apabila $A_\odot = A_Q$ (bayangan menjauh dari kiblat) atau $A_\odot = (A_Q + 180^\circ)\bmod 360^\circ$ (bayangan menuju kiblat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih solusi $H_Q$ di siang hari ($a_\odot > 5^\circ$ agar bayangan tegas). Pastikan deklinasi $\delta_\odot$ dan $\mathrm{EoT}$ sesuai tanggal dan jam pengamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pada suatu pagi di Jakarta didapat $A_\odot = 115{,}15^\circ$ ($= 295{,}15^\circ - 180^\circ$), maka bayangan tongkat menunjuk tepat ke arah $295{,}15^\circ$ (kiblat). Latihan: jika bayangan jatuh tepat pada $A_{\text{bay}}=295{,}15^\circ$, di azimut berapakah Matahari berada? (Kunci: $295{,}15^\circ - 180^\circ = 115{,}15^\circ$, Tenggara.)</p>
  <h4>Batas Cakupan</h4><p>Memerlukan pengecekan bahwa solusi berada pada selang siang ($-H_0 < H_Q < +H_0$).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konversi waktu Bab 5D dengan azimut Bab 7. (Rujukan: Meeus, 1998.)</p>
  <h4>Kesalahan umum</h4><p>Lupa membedakan arah datangnya cahaya Matahari dengan arah jatuhnya bayangan tongkat ($180^\circ$ berlawanan).</p>
  </details>
  <details>
  <summary><h3>E. Rashd al-Qiblah global (saat Matahari melintas di zenit Ka'bah)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peristiwa unik dua kali setahun ketika Matahari berkulminasi tepat di atas Ka'bah sehingga seluruh bayangan di separuh Bumi menghadap/membelakangi kiblat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan tanggal dan jam WIB terjadinya Rashd al-Qiblah global dari koordinat Ka'bah dan $\mathrm{EoT}$.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat: $\delta_\odot = \phi_K \approx +21^\circ 25'21''$ (sekitar 27/28 Mei dan 15/16 Juli).</li> <li>Saat peristiwa ini, posisi geografis Matahari (GP) tepat berada di Ka'bah.</li> <li>Konversi tengah hari sejati Makkah ke WIB.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada saat $H_{\odot,\text{Makkah}} = 0$ dan $\delta_\odot = \phi_K$, lingkaran besar dari sembarang titik pengamat menuju GP Matahari identik dengan lingkaran besar menuju Ka'bah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\mathrm{UT} = 12 - \mathrm{EoT} - \lambda_K/15$ dengan $\lambda_K=39{,}8262^\circ$ ($2{,}6551^\text{j}$). Maka $\mathrm{UT}\approx 09^\text{j}20^\text{m}42^\text{s} - \mathrm{EoT}$, dan $\mathrm{WIB} = \mathrm{UT} + 7^\text{j}$ (sekitar pukul $16.18$ WIB pada 27/28 Mei dan $16.27$ WIB pada 15/16 Juli).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 28 Mei ($\mathrm{EoT}\approx +2{,}8^\text{m}$), $\mathrm{UT} = 12^\text{j} - 02^\text{m}48^\text{s} - 2^\text{j}39^\text{m}18^\text{s} = 09^\text{j}17^\text{m}54^\text{s}$ UT $\approx 16^\text{j}18^\text{m}$ WIB. Latihan: mengapa peristiwa ini tidak bisa diamati di belahan Bumi yang sedang malam? (Kunci: karena Matahari berada di bawah horizon, $a_\odot<0^\circ$.)</p>
  <h4>Batas Cakupan</h4><p>Rentang ketepatan sekitar $\pm 1$ menit sudah sangat memadai karena gerak sudut azimut lambat pada jarak jauh.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan elegansi geometri bola tanpa perlu perhitungan sudut azimut manual. (Rujukan: USNO &amp; HMNAO, 1992.)</p>
  <h4>Kesalahan umum</h4><p>Melupakan perbedaan $\mathrm{EoT}$ bulan Mei ($\approx +3^\text{m}$) dan Juli ($\approx -6^\text{m}$) sehingga meleset hampir $9$ menit.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi lapangan dan batas akurasi metode bayangan</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan protokol praktis pemasangan tongkat tegak lurus dan evaluasi batas galat pengukuran arah kiblat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melaksanakan kalibrasi arah kiblat berbasis bayangan Matahari dengan ketelitian jauh melampaui kompas magnetik.</p>
  <h4>Poin bahasan</h4><ul><li>Kalibrasi ketegakan tongkat menggunakan unting-unting (bukan perkiraan mata).</li> <li>Bidang alas datar yang diuji nivo air/gelembung.</li> <li>Perbandingan akurasi: bayangan Matahari ($\sim \pm 0{,}2^\circ$–$0{,}5^\circ$) vs. kompas ponsel ($\pm 5^\circ$–$20^\circ$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas akurasi lapangan terutama ditentukan oleh ketegakan tongkat, kerataan bidang lantai, kejelasan tepi bayangan (penumbra), dan sinkronisasi waktu NTP/GPS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tongkat setinggi $1$–$2\text{ m}$ agar bayangan panjang dan kesalahan titik ujung kecil; tandai beberapa titik sebelum dan sesudah jam target ($\pm 2$ menit) sebagai verifikasi konsistensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tongkat $100\text{ cm}$ miring $1^\circ$ ke samping ($\approx 1{,}75\text{ cm}$), bayangan pada ketinggian Matahari $45^\circ$ bergeser sekitar $1{,}75\text{ cm}$ atau $\sim 1^\circ$ salah arah. Latihan: mengapa kompas magnetik dekat beton bertulang sering meleset? (Kunci: karena baja tulangan memicu interferensi magnet lokal di luar deklinasi magnetik Bumi.)</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur sertifikasi resmi instansi pemerintah tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan analisis ketelitian Bab 15 dan audit Bab 18 dalam aplikasi nyata. (Rujukan: Tatum, 2020.)</p>
  <h4>Kesalahan umum</h4><p>Menancapkan tongkat miring di tanah tidak rata lalu menarik garis lurus di lantai yang berbeda kemiringannya.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Green, R. M. (1985). <em>Spherical Astronomy</em>. Cambridge University Press. ISBN 978-0-521-31779-5. <a href="https://books.google.com/books/about/Spherical_Astronomy.html?id=wOpaUFQFwTwC">Google Books</a></li>
  <li>Meeus, J. (1998). <em>Astronomical Algorithms</em> (2nd ed.). Willmann-Bell, Inc. ISBN 978-0-943396-61-1. <a href="https://auass.com/wp-content/uploads/2021/01/Astronomical-Algorithms.pdf">PDF</a></li>
  <li>Smart, W. M., &amp; Green, R. M. (1977). <em>Textbook on Spherical Astronomy</em> (6th ed., rev. by R. M. Green). Cambridge University Press. ISBN 978-0-521-29180-4. <a href="https://www.cambridge.org/core/books/textbook-on-spherical-astronomy/6A79F95BBB87739AF731B8F3D68EECE8">Cambridge Core</a></li>
  <li>Tatum, J. B. (2020). <em>Celestial Mechanics</em> (OER LibreTexts). University of Victoria. <a href="https://phys.libretexts.org/Bookshelves/Astronomy__Cosmology/Celestial_Mechanics_(Tatum)">LibreTexts</a></li>
  <li>United States Naval Observatory &amp; H.M. Nautical Almanac Office (1992). <em>Explanatory Supplement to the Astronomical Almanac</em> (ed. P. K. Seidelmann). University Science Books. ISBN 978-1-891389-45-0. <a href="https://books.google.com/books/about/Explanatory_Supplement_to_the_Astronomic.html?id=uJ4JhGJANb4C">Google Books</a></li>
</ul>
</details>
