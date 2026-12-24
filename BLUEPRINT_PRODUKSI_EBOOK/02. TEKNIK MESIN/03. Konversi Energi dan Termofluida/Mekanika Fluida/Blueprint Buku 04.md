<h1>Persamaan Energi Fluida: Bernoulli dan Kehilangan Head</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN &rsaquo; Cabang 03. Konversi Energi dan Termofluida &rsaquo; Rumpun Mekanika Fluida &rsaquo; Buku 04. Cetak biru struktur buku ini merancang 20 bab dan 101 subbab bertingkat yang membahas bentuk energi fluida, penurunan dan penerapan persamaan Bernoulli, tekanan statis-dinamis-stagnasi, garis energi (EGL) dan garis gradien hidrolik (HGL), persamaan energi diperluas untuk pompa dan turbin, kehilangan <em>head</em> mayor (Darcy-Weisbach, diagram Moody, Swamee-Jain) dan minor (sambungan, katup, ekspansi/kontraksi), kavitasi dan NPSH, pengukuran debit (Pitot, Venturi, <em>orifice</em>), sistem pipa seri dan paralel, hingga studi kasus terpadu perpipaan industri.</p>

<p><strong>Daftar Pustaka Kunci:</strong></p>
<ul>
<li><strong>[S1]</strong> &Ccedil;engel, Y. A., &amp; Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (4th ed.). McGraw-Hill Education. ISBN 978-1-259-69653-4.</li>
<li><strong>[S2]</strong> White, F. M. (2021). <em>Fluid Mechanics</em> (9th ed.). McGraw-Hill Education. ISBN 978-1-260-57554-5.</li>
<li><strong>[S3]</strong> Fox, R. W., McDonald, A. T., &amp; Mitchell, J. W. (2020). <em>Fox and McDonald&rsquo;s Introduction to Fluid Mechanics</em> (10th ed.). John Wiley &amp; Sons. ISBN 978-1-119-60376-4.</li>
<li><strong>[S4]</strong> Munson, B. R., Okiishi, T. H., Huebsch, W. W., &amp; Rothmayer, A. P. (2013). <em>Fundamentals of Fluid Mechanics</em> (7th ed.). John Wiley &amp; Sons. ISBN 978-1-118-11613-5.</li>
</ul>

<p><strong>Peta Batas Cakupan Rumpun:</strong> Buku 04 berfokus pada neraca energi mekanik aliran fluida dalam saluran, komponen, pompa, dan turbin. Sifat fluida dibahas pada Buku 01; hidrostatika dan manometer pada Buku 02; kinematika dan persamaan kontinuitas pada Buku 03; sedangkan analisis perpindahan kalor dan aliran kompresibel isentropik lanjut dibahas pada buku terpisah.</p>

<h2>Daftar Bab Buku 04</h2>

<details>
<summary><h2>Bab 1: Bentuk Energi Mekanik dan Konsep Head Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan energi alir, energi kinetik, dan energi potensial fluida beserta penyajiannya dalam satuan tinggi kolom (head).</p>
  <details>
  <summary><h3>A. Energi alir, energi kinetik, dan energi potensial</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi tiga komponen energi mekanik per satuan massa fluida yang mengalir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi alir ($p/\rho$), energi kinetik ($V^2/2$), dan energi potensial ($gz$) serta jumlah energi mekanik spesifiknya.</p>
  <h4>Poin bahasan</h4><p>Definisi kerja alir (<em>flow work</em>) $p/\rho$ akibat gaya tekanan mendorong elemen fluida melintasi penampang; energi kinetik spesifik $V^2/2$; energi potensial gravitasi $gz$; jumlah total $e_{\text{mech}}$ ($\text{J/kg}$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$e_{\text{mech}} = \frac{p}{\rho} + \frac{V^2}{2} + gz$ ($\text{J/kg}$), tekanan $p$ ($\text{Pa}$), densitas $\rho$ ($\text{kg/m}^3$), kecepatan $V$ ($\text{m/s}$), elevasi $z$ ($\text{m}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan seluruh variabel dalam satuan SI dasar; (2) tetapkan datum elevasi $z = 0$; (3) hitung ketiga suku terpisah lalu jumlahkan untuk memperoleh $e_{\text{mech}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Air ($\rho = 1000\text{ kg/m}^3$) pada $p = 196{,}2\text{ kPa}$, $V = 4{,}0\text{ m/s}$, dan $z = 5{,}0\text{ m}$ memiliki energi alir $196{,}2\text{ J/kg}$, energi kinetik $8{,}0\text{ J/kg}$, energi potensial $49{,}05\text{ J/kg}$, dan total $253{,}25\text{ J/kg}$. Latihan: hitung $e_{\text{mech}}$ jika tekanan turun menjadi $100\text{ kPa}$ dan $z = 10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup energi internal termal $u$ yang berubah akibat pemanasan/pendinginan eksternal [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Buku 02 (tekanan statis) dan Buku 03 (kecepatan aliran) menuju persamaan Bernoulli di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi alir $p/\rho$ hanya berlaku untuk fluida kompresibel padahal muncul pada kerja dorong cairan.</p>
  </details>
  <details>
  <summary><h3>B. Konversi energi mekanik ke satuan head (meter)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan setiap suku energi dalam satuan panjang tinggi kolom fluida ekivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan tekanan, kecepatan, dan elevasi sebagai <em>pressure head</em>, <em>velocity head</em>, dan <em>elevation head</em>.</p>
  <h4>Poin bahasan</h4><p>Pembagian setiap suku $e_{\text{mech}}$ oleh percepatan gravitasi $g$; kemudahan interpretasi visual dengan kolom manometer dan piezometer; arti fisik <em>head total</em> $H$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$H = \frac{p}{\rho g} + \frac{V^2}{2g} + z = h_p + h_v + z$ ($\text{m}$), dengan $\gamma = \rho g$ ($\text{N/m}^3$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) bagi tekanan $p$ ($\text{Pa}$) dengan berat spesifik $\gamma$; (2) hitung $h_v = V^2/(2g)$; (3) tambahkan elevasi $z$ relatif terhadap datum yang konsisten [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data Bab 1A ($p = 196{,}2\text{ kPa}$, $V = 4{,}0\text{ m/s}$, $z = 5{,}00\text{ m}$), diperoleh $h_p = 20{,}00\text{ m}$, $h_v = 0{,}815\text{ m}$, $z = 5{,}00\text{ m}$, dan head total $H = 25{,}815\text{ m}$ kolom air. Latihan: hitung $h_p$ ekivalen bila fluida diganti minyak dengan $SG = 0{,}85$.</p>
  <h4>Batas Cakupan</h4><p>Nilai <em>head</em> bergantung pada densitas fluida spesifik; jangan membandingkan meter air dengan meter minyak secara langsung tanpa konversi [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi satuan standar grafik EGL/HGL (Bab 5) dan kurva pompa (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai tekanan dalam $\text{kPa}$ tanpa mengubah ke $\text{Pa}$ saat membagi dengan $\rho g$.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip kekekalan energi mekanik untuk aliran ideal</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan bahwa tanpa gesekan, pompa, dan turbin, total energi mekanik sepanjang garis arus tetap konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pertukaran energi antara tekanan, kecepatan, dan elevasi pada aliran ideal tunak.</p>
  <h4>Poin bahasan</h4><p>Konversi energi tekanan menjadi energi kinetik di nosel (tekanan turun, kecepatan naik); konversi kecepatan menjadi elevasi di air mancur; keterbatasan pada fluida nyata akibat disipasi panas gesekan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{p_1}{\rho g} + \frac{V_1^2}{2g} + z_1 = \frac{p_2}{\rho g} + \frac{V_2^2}{2g} + z_2 = \text{konstan}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penalaran: (1) tentukan dua titik pada satu garis arus; (2) pastikan tidak ada pompa/turbin/gesekan signifikan; (3) analisis variabel mana yang naik dan mana yang turun [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Air menyembur vertikal dari nosel dengan $V_1 = 8{,}859\text{ m/s}$ ($h_v = 4{,}00\text{ m}$) pada tekanan atmosfer; seluruh energi kinetiknya berubah menjadi energi potensial sehingga tinggi maksimum semburan ideal adalah $z_2 = 4{,}00\text{ m}$. Latihan: berapa kecepatan air di ketinggian setengahnya ($z = 2{,}00\text{ m}$)?</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar konseptual; penurunan formal dari hukum Newton dilakukan di Bab 2A [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1B ke penurunan formal persamaan Bernoulli di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi total berkurang pada penyempitan pipa ideal hanya karena tekanannya turun.</p>
  </details>
  <details>
  <summary><h3>D. Energi mekanik pada fluida bertekanan versus atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi pemakaian tekanan ukur (gauge) dan tekanan mutlak dalam persamaan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih referensi tekanan yang tepat dan menghindari kesalahan pencampuran satuan gauge dan absolut.</p>
  <h4>Poin bahasan</h4><p>Mengapa $\Delta p = p_1 - p_2$ bernilai sama pada skala gauge maupun absolut untuk cairan inkompresibel; situasi wajib memakai tekanan absolut (uji kavitasi/tekanan uap $p_v$ dan sifon) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{abs}} = p_{\text{gauge}} + p_{\text{atm}}$ ($\text{Pa}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa apakah kedua titik memakai skala tekanan yang sama; (2) untuk perbandingan terhadap tekanan uap $p_v$ atau ruang vakum, konversi semua ke tekanan absolut [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada permukaan tangki terbuka ($p_1 = 0\text{ kPa gauge} = 101{,}325\text{ kPa abs}$), tekanan puncak sifon $-39{,}24\text{ kPa gauge}$ setara dengan $62{,}09\text{ kPa abs}$ yang masih jauh di atas tekanan uap air $2{,}34\text{ kPa abs}$ pada $20^\circ\text{C}$. Latihan: nyatakan $-80\text{ kPa gauge}$ dalam tekanan absolut dan periksa risiko kavitasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koreksi atmosfer ketinggian gunung (lihat Buku 02) [S1].</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan besar saat masuk ke Bab 13 (kavitasi dan NPSH).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $p_1$ dalam skala gauge dan $p_2$ dalam skala absolut dalam satu persamaan Bernoulli.</p>
  </details>
  <details>
  <summary><h3>E. Daya fluida (hydraulic power) dan laju transpor energi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah energi mekanik spesifik menjadi daya dalam watt atau kilowatt menggunakan laju aliran massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju aliran energi mekanik (daya hidrolik) pada penampang pipa maupun perbedaan daya antar-dua titik.</p>
  <h4>Poin bahasan</h4><p>Definisi $\dot{E}_{\text{mech}} = \dot{m} e_{\text{mech}} = \rho g Q H$; satuan watt ($\text{W} = \text{J/s} = \text{N}\cdot\text{m/s}$) dan kilowatt ($\text{kW}$); dasar perhitungan daya pompa dan turbin [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{E}_{\text{mech}} = \dot{m} e_{\text{mech}} = \rho g Q \left(\frac{p}{\rho g} + \frac{V^2}{2g} + z\right)$ ($\text{W}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung debit volume $Q$ ($\text{m}^3/\text{s}$) dan head $H$ ($\text{m}$); (2) kalikan $\rho g Q H$ untuk memperoleh daya dalam watt; (3) bagi $1000$ untuk satuan $\text{kW}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran air $Q = 0{,}050\text{ m}^3/\text{s}$ dengan head total $H = 25{,}0\text{ m}$ membawa daya mekanik $\dot{E} = 1000 \times 9{,}81 \times 0{,}050 \times 25{,}0 = 12\,262{,}5\text{ W} = 12{,}262\text{ kW}$. Latihan: hitung daya yang dibawa aliran sungai dengan $Q = 2{,}0\text{ m}^3/\text{s}$ dan beda tinggi $H = 40{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan efisiensi mekanis/elektrik pompa maupun turbin (dibahas di Bab 6 dan Bab 14) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan daya pompa dan turbin di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $\dot{m}$ dengan head $H$ tanpa faktor gravitasi $g$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan Bernoulli: Penurunan dan Syarat Berlaku</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan Bernoulli sepanjang garis arus dan memetakan seluruh asumsi batas keberlakuannya.</p>
  <details>
  <summary><h3>A. Penurunan persamaan Bernoulli sepanjang garis arus</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan hukum kedua Newton pada elemen fluida sepanjang koordinat intrinsik $s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan Bernoulli dari keseimbangan gaya tekanan dan berat pada partikel fluida tanpa gesekan.</p>
  <h4>Poin bahasan</h4><p>Gaya tekanan bersih $-\frac{\partial p}{\partial s}\mathrm{d}s\,\mathrm{d}n$, komponen berat $-\rho g\,\sin\theta\,\mathrm{d}s\,\mathrm{d}n$, dan percepatan tangensial $a_s = V\,\partial V/\partial s$; integrasi sepanjang $s$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}p}{\rho} + V\,\mathrm{d}V + g\,\mathrm{d}z = 0 \implies \frac{p}{\rho} + \frac{V^2}{2} + gz = C$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) terapkan $\sum F_s = m a_s$ pada elemen sepanjang garis arus; (2) bagi dengan massa elemen $\rho\,\mathrm{d}s\,\mathrm{d}n$; (3) substitusikan $\sin\theta = \mathrm{d}z/\mathrm{d}s$; (4) integrasikan dengan asumsi $\rho$ konstan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aliran horizontal ($\mathrm{d}z = 0$), penurunan tekanan $\mathrm{d}p = -\rho V\,\mathrm{d}V$ menunjukkan bahwa kenaikan kecepatan selalu berpasangan dengan penurunan tekanan. Latihan: tuliskan kembali hasil integrasi dalam bentuk <em>head</em> dengan membagi seluruh suku terhadap $g$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup suku viskos atau kerja poros eksternal [S2].</p>
  <h4>Keterkaitan</h4><p>Menggunakan percepatan garis arus $a_s$ dari Buku 03 Bab 3D sebagai fondasi penurunan.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan $\mathrm{d}p/\rho$ menjadi $p/\rho$ tanpa menyatakan asumsi kerapatan konstan.</p>
  </details>
  <details>
  <summary><h3>B. Empat asumsi kritis persamaan Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan daftar periksa wajib sebelum persamaan Bernoulli diizinkan dipakai pada persoalan rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa empat syarat utama Bernoulli: tunak, inkompresibel, tak viskos, dan sepanjang satu garis arus.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi pelanggaran tiap asumsi: aliran tak tunak (terdapat suku $\int \frac{\partial V}{\partial t}\mathrm{d}s$), kompresibel ($Ma &gt; 0{,}3$), viskos (ada gesekan $h_L$), serta lintas garis arus pada aliran rotasional [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat: (1) $\partial/\partial t = 0$; (2) $\rho = \text{konst}$; (3) $\mu \approx 0$ ($h_L = 0$); (4) titik 1 dan 2 berada pada satu garis arus [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist: (1) konfirmasi aliran stabil terhadap waktu; (2) periksa $Ma &lt; 0{,}3$ untuk gas; (3) pastikan tidak ada katup, pompa, turbin, atau pipa panjang bergesekan di antara titik 1 dan 2; (4) pastikan kedua titik terhubung oleh garis arus [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa air lurus berdiameter $D = 0{,}10\text{ m}$ sepanjang $L = 100\text{ m}$ dengan $V = 2{,}0\text{ m/s}$, gesekan menghasilkan rugi head $h_L = 3{,}805\text{ m}$ ($\Delta p = 37{,}33\text{ kPa}$), sehingga Bernoulli ideal melanggar syarat (3) dan tidak boleh dipakai. Latihan: identifikasi syarat mana yang dilanggar pada aliran di dalam pompa sentrifugal.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Bernoulli tak tunak dibahas hanya sebagai catatan batas, bukan alat hitung utama buku ini [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemisahan antara Bab 3–4 (Bernoulli ideal) dan Bab 6–12 (persamaan energi nyata).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Bernoulli ideal di sepanjang pipa panjang industri atau melewati kipas dan turbin.</p>
  </details>
  <details>
  <summary><h3>C. Bernoulli pada aliran tak rotasional (antar-garis arus)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi khusus saat konstanta Bernoulli bernilai sama di seluruh medan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kapan konstanta $C$ hanya berlaku pada satu garis arus versus di seluruh domain aliran.</p>
  <h4>Poin bahasan</h4><p>Penurunan variasi Bernoulli tegak lurus garis arus ($\partial B/\partial n = V \zeta_z$); makna bahwa untuk aliran tak rotasional ($\zeta_z = 0$), konstanta Bernoulli identik di seluruh titik domain [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$p + \frac{1}{2}\rho V^2 + \rho g z = C_{\text{global}}$ jika $\boldsymbol{\zeta} = \mathbf{0}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa apakah fluida berasal dari reservoir diam seragam; (2) bila tak rotasional, dua titik mana pun di luar lapisan batas boleh dihubungkan langsung dengan Bernoulli [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran udara seragam ($U_\infty = 10\text{ m/s}$) melewati silinder potensial memiliki tekanan konstan di seluruh garis batas jauh sehingga $C$ sama di semua garis arus di luar lapisan batas. Latihan: mengapa konstanta Bernoulli berbeda antar-jari-jari pada pusaran paksa?</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku di dalam daerah lapisan batas atau jejak turbulen (<em>wake</em>) tempat $\boldsymbol{\zeta} \neq \mathbf{0}$ [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori aliran potensial (Buku 03 Bab 18) ke perhitungan tekanan permukaan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konstanta Bernoulli di antara dua garis arus berbeda pada profil kecepatan laminar pipa (rotasional).</p>
  </details>
  <details>
  <summary><h3>D. Gabungan Bernoulli dan kontinuitas pada penyempitan pipa</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan laju perubahan tekanan sekaligus kecepatan saat diameter pipa berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan $A_1 V_1 = A_2 V_2$ dan Bernoulli horizontal untuk menghitung penurunan tekanan $\Delta p$.</p>
  <h4>Poin bahasan</h4><p>Prosedur standar dua persamaan (kontinuitas + Bernoulli) untuk dua variabel tak diketahui ($V_2$ dan $p_2$); rasio kontraksi dan kenaikan kecepatan terhadap kuadrat diameter [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_2 = p_1 + \frac{1}{2}\rho(V_1^2 - V_2^2)$, $V_2 = V_1\left(\frac{D_1}{D_2}\right)^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gunakan kontinuitas untuk mencari $V_2$; (2) substitusikan $V_1$ dan $V_2$ ke Bernoulli; (3) periksa apakah $p_2 &lt; p_1$ ketika pipa menyempit [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Air mengalir horizontal dari $D_1 = 0{,}20\text{ m}$ ($V_1 = 1{,}5\text{ m/s}$, $p_1 = 250{,}0\text{ kPa}$) ke $D_2 = 0{,}10\text{ m}$. Diperoleh $V_2 = 6{,}00\text{ m/s}$, penurunan tekanan $\Delta p = 16{,}875\text{ kPa}$, dan $p_2 = 233{,}125\text{ kPa}$. Latihan: hitung $p_2$ jika pipa malah membesar dari $0{,}20\text{ m}$ ke $0{,}30\text{ m}$ pada $p_1 = 250{,}0\text{ kPa}$ dan $V_1 = 3{,}0\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kehilangan minor akibat kontraksi tajam atau separasi di diffuser [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi pola penyelesaian dasar untuk Venturi meter (Bab 4B) dan kasus nosel.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan naik ketika pipa menyempit karena fluida terasa semakin 'padat'.</p>
  </details>
  <details>
  <summary><h3>E. Efek perubahan elevasi pada pipa miring ideal</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan beda ketinggian $z_2 - z_1$ ke dalam neraca tekanan dan kecepatan Bernoulli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan keluar pipa menanjak atau menurun berdiameter berubah tanpa gesekan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh komponen hidrostatik $\rho g(z_2 - z_1)$ bersama komponen kinetik $\frac{1}{2}\rho(V_2^2 - V_1^2)$; pengurangan ke persamaan hidrostatika saat $V_1 = V_2 = 0$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_2 = p_1 + \frac{1}{2}\rho(V_1^2 - V_2^2) + \rho g(z_1 - z_2)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan titik 1 sebagai datum $z_1 = 0$; (2) ukur tanda $z_2$ (positif jika naik); (3) hitung perubahan tekanan akibat kecepatan dan akibat elevasi secara terpisah lalu jumlahkan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pipa horizontal pada Bab 2D juga menanjak sebesar $z_2 - z_1 = 3{,}0\text{ m}$, terjadi tambahan penurunan tekanan hidrostatik $1000 \times 9{,}81 \times 3{,}0 = 29{,}430\text{ kPa}$, sehingga tekanan keluar turun dari $233{,}125\text{ kPa}$ menjadi $203{,}695\text{ kPa}$. Latihan: pada kenaikan elevasi berapa tekanan $p_2$ tepat sama dengan $100\text{ kPa}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan gesekan pipa atau gaya penyangga tumpuan belokan [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap Bab 2D sebelum masuk ke tekanan stagnasi dan tabung Pitot di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada suku $\rho g(z_1 - z_2)$ sehingga tekanan tampak bertambah saat pipa menanjak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Tekanan Statis, Dinamis, dan Stagnasi (Tabung Pitot)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan interpretasi fisik setiap suku tekanan dalam persamaan Bernoulli dan aplikasinya pada sensor kecepatan.</p>
  <details>
  <summary><h3>A. Tekanan statis, tekanan dinamis, dan tekanan stagnasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami definisi operasional ketiga komponen tekanan di sekitar ujung tumpul sensor aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pembacaan lubang tekan dinding (statis), suku $\frac{1}{2}\rho V^2$ (dinamis), dan titik henti fluida (stagnasi).</p>
  <h4>Poin bahasan</h4><p>Definisi tekanan statis $p$, tekanan dinamis $q = \frac{1}{2}\rho V^2$, dan tekanan stagnasi/total $p_0 = p + \frac{1}{2}\rho V^2$; alasan tekanan naik maksimum di hidung pesawat atau dasar tabung Pitot [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_0 = p + \frac{1}{2}\rho V^2$ ($\text{Pa}$), $p_0 - p = \frac{1}{2}\rho V^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi titik aliran bebas (kecepatan $V$, tekanan statis $p$); (2) identifikasi titik stagnasi ($V = 0$, tekanan $p_0$); (3) terapkan Bernoulli horizontal di antara keduanya [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran air pada $V = 12{,}0\text{ m/s}$ menghasilkan tekanan dinamis $72{,}00\text{ kPa}$, sedangkan aliran udara ($\rho = 1{,}2\text{ kg/m}^3$) pada $V = 25{,}0\text{ m/s}$ hanya menghasilkan tekanan dinamis $375{,}0\text{ Pa}$. Latihan: hitung tekanan stagnasi udara jika tekanan statisnya $101{,}3\text{ kPa}$ dan kecepatannya $40{,}0\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran inkompresibel ($Ma &lt; 0{,}3$); untuk gas cepat diperlukan tekanan stagnasi isentropik [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung kerja tabung Pitot-statik di Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan dinamis merupakan tekanan aktual yang menekan dinding samping saluran.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip kerja tabung Pitot-statik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kecepatan lokal fluida dari selisih tekanan stagnasi dan tekanan statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan aliran dari pembacaan diferensial tekanan tabung Pitot atau tinggi manometer U.</p>
  <h4>Poin bahasan</h4><p>Konstruksi konsentris tabung Pitot-statik (lubang depan untuk $p_0$, lubang samping sejajar aliran untuk $p$); pemasangan manometer diferensial; pengaruh kemiringan sudut serang (<em>yaw</em>) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$V = \sqrt{\frac{2(p_0 - p)}{\rho}} = \sqrt{\frac{2(\rho_m - \rho) g h}{\rho}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) konversikan beda tekanan $(p_0 - p)$ ke $\text{Pa}$ (atau baca tinggi manometer $h$); (2) pastikan $\rho$ adalah densitas fluida yang mengalir; (3) hitung $V$ menggunakan akar kuadrat [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tabung Pitot-statik dalam aliran air ($\rho = 1000\text{ kg/m}^3$) membaca beda tekanan $30{,}0\text{ kPa}$, sehingga kecepatan lokalnya adalah $V = \sqrt{2 \times 30\,000 / 1000} = 7{,}746\text{ m/s}$. Latihan: jika dihubungkan ke manometer merkuri ($\rho_m = 13\,546\text{ kg/m}^3$), berapa tinggi defleksi $h$ yang terbaca?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koreksi kompresibilitas pesawat terbang tinggi atau efek penyumbatan probe kecil [S2].</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konsep manometer diferensial (Buku 02) dengan persamaan Bernoulli (Buku 04).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan densitas cairan manometer $\rho_m$ sebagai pembagi di dalam akar alih-alih densitas fluida aliran $\rho$.</p>
  </details>
  <details>
  <summary><h3>C. Piezometer dan lubang tekanan dinding (pressure tap)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemasangan lubang tekanan statis tidak mengganggu aliran dan menimbulkan galat tekanan dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang posisi dan geometri dasar <em>static pressure tap</em> yang benar pada dinding pipa.</p>
  <h4>Poin bahasan</h4><p>Aturan lubang tegak lurus dinding tanpa geram (<em>burr</em>); alasan tonjolan tajam dapat menangkap sebagian tekanan dinamis sehingga pembacaan melenceng; jarak minimum dari belokan pipa [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter lubang tap tipikal $d_t = 1$–$3\text{ mm}$; syarat garis arus sejajar dinding agar $\partial p/\partial n = 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemasangan: (1) pilih bagian pipa lurus jauh dari belokan atau katup; (2) bor tegak lurus permukaan dalam dan haluskan tepinya; (3) pasang beberapa tap melingkar (<em>piezometer ring</em>) untuk merata-ratakan tekanan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika geram kecil di pinggir lubang tap membelokkan air $V = 12\text{ m/s}$ sehingga menyerap hanya $10\%$ tekanan dinamis, pembacaan tekanan statis akan terlalu tinggi sebesar $7{,}20\text{ kPa}$ ($0{,}734\text{ m}$ air). Latihan: sebutkan dampak jika lubang tap dipasang terlalu dekat dengan sisi keluar belokan $90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi resonansi tabung kapiler pada pengukuran tekanan berdenyut [S1].</p>
  <h4>Keterkaitan</h4><p>Menjamin keakuratan input tekanan $p_1$ dan $p_2$ untuk semua pengukuran Venturi/orifice di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor tekanan statis tepat di daerah pusaran belokan pipa.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan di sekitar hidung benda dan profil tekanan permukaan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali hubungan langsung antara penurunan kecepatan dan kenaikan tekanan di dekat titik stagnasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien tekanan tak berdimensi $C_p$ dari distribusi kecepatan aliran luar.</p>
  <h4>Poin bahasan</h4><p>Definisi koefisien tekanan $C_p = (p - p_\infty)/(\frac{1}{2}\rho U_\infty^2) = 1 - (V/U_\infty)^2$; nilai $C_p = +1$ di titik stagnasi dan $C_p = -3$ di puncak silinder ideal ($\theta = 90^\circ$, $V = 2U_\infty$) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$C_p = \frac{p - p_\infty}{\frac{1}{2}\rho U_\infty^2} = 1 - \left(\frac{V}{U_\infty}\right)^2$ (tak berdimensi) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) peroleh rasio kecepatan lokal $V/U_\infty$ (misal dari Buku 03 Bab 18D); (2) kuadratkan dan kurangkan dari $1$; (3) nilai negatif berarti tekanan hisap lebih rendah dari atmosfer [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silinder ideal (Buku 03 Bab 18D) dengan $U_\infty = 10\text{ m/s}$, di puncak ($\theta = 90^\circ$) kecepatannya $20\text{ m/s}$ sehingga $C_p = 1 - 4 = -3{,}0$. Di titik stagnasi ($\theta = 0^\circ$), $V = 0$ sehingga $C_p = +1{,}0$. Latihan: pada sudut $\theta$ berapa tekanan permukaan tepat sama dengan $p_\infty$ ($C_p = 0$)?</p>
  <h4>Batas Cakupan</h4><p>Hanya valid di wilayah tak viskos sebelum terjadi separasi lapisan batas [S3].</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil kinematika silinder potensial (Buku 03) menuju prediksi beban tekanan.</p>
  <h4>Kesalahan umum</h4><p>Mengira $C_p$ selalu berada pada rentang $0$ hingga $+1$.</p>
  </details>
  <details>
  <summary><h3>E. Tekanan pada aliran udara rendah: aplikasi pada HVAC</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep tekanan total dan statis pada sistem saluran udara gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tekanan total, statis, dan dinamis di dalam ducting HVAC serta memeriksa kecepatan udara.</p>
  <h4>Poin bahasan</h4><p>Satuan praktis pascal dan inci/mm kolom air; pembacaan tekanan statis ducting untuk mengontrol damper; perhitungan kecepatan dari selisih tekanan total dan statis [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{total}} = p_{\text{statis}} + p_{\text{dinamis}}$ ($\text{Pa}$), $V = \sqrt{2 p_{\text{dinamis}}/\rho_{\text{udara}}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur $p_{\text{total}}$ dan $p_{\text{statis}}$ dengan Pitot traverse; (2) kurangkan untuk memperoleh $p_{\text{dinamis}}$; (3) hitung kecepatan lokal udara pada tiap titik grid ducting [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Di dalam saluran udara AC ($\rho = 1{,}2\text{ kg/m}^3$), jika terbaca $p_{\text{total}} = 250\text{ Pa}$ dan $p_{\text{statis}} = 190\text{ Pa}$, maka $p_{\text{dinamis}} = 60\text{ Pa}$ dan kecepatan udara $V = \sqrt{2 \times 60 / 1{,}2} = 10{,}0\text{ m/s}$. Latihan: berapa tekanan dinamis jika kecepatan dikurangi menjadi $5{,}0\text{ m/s}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan rugi belokan ducting persegi (menggunakan tabel ASHRAE di bab perpipaan lanjut) [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Pitot dengan sistem ventilasi bangunan komersial.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai tekanan statis sebagai pengganti tekanan dinamis saat menghitung kecepatan udara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Aplikasi Klasik Bernoulli: Torricelli, Sifon, dan Venturi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan Bernoulli ideal dan koefisien debit empiris pada alat aliran klasik.</p>
  <details>
  <summary><h3>A. Hukum Torricelli dan koefisien debit orifice tangki</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan semburan dan debit aktual dari lubang di dinding atau dasar tangki terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan ideal $V = \sqrt{2gh}$ serta debit aktual dengan koefisien kecepatan dan kontraksi.</p>
  <h4>Poin bahasan</h4><p>Penerapan Bernoulli antara permukaan tangki luas ($V_1 \approx 0$, $p_1 = p_{\text{atm}}$) dan jet bebas ($p_2 = p_{\text{atm}}$); fenomena penyempitan <em>vena contracta</em>; koefisien debit $C_d = C_c C_v$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{ideal}} = \sqrt{2gh}$, $Q_{\text{act}} = C_d A_0 \sqrt{2gh}$ ($\text{m}^3/\text{s}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur kedalaman pusat lubang dari muka air $h$; (2) hitung luas lubang $A_0 = \pi d^2/4$; (3) hitung $V_{\text{ideal}}$ dan kalikan $C_d$ untuk debit aktual [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki terbuka berisi air setinggi $h = 4{,}0\text{ m}$ di atas lubang tajam $d = 0{,}04\text{ m}$ ($A_0 = 0{,}001257\text{ m}^2$) menghasilkan $V_{\text{ideal}} = 8{,}859\text{ m/s}$, $Q_{\text{ideal}} = 11{,}132\text{ L/s}$, dan dengan $C_d = 0{,}62$ diperoleh $Q_{\text{act}} = 6{,}902\text{ L/s}$. Latihan: hitung $Q_{\text{act}}$ bila nosel dibulatkan halus sehingga $C_d = 0{,}97$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kecepatan sesaat; perhitungan waktu pengosongan tangki penuh memerlukan integrasi dari Buku 03 Bab 11C [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi neraca massa pengurasan tangki pada Buku 03 Bab 11C dengan rumus kecepatan berdasar energi.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan di dalam jet air yang sudah keluar ke udara masih sebesar tekanan hidrostatik $\rho g h$.</p>
  </details>
  <details>
  <summary><h3>B. Flowmeter Venturi dan penurunan rumus debit</h3></summary>
  <p><strong>Catatan:</strong> Mengukur debit pipa secara akurat dengan rugi energi permanen yang sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung debit ideal dan aktual dari pembacaan beda tekanan pipa utama dan leher Venturi.</p>
  <h4>Poin bahasan</h4><p>Geometri konvergen-leher-divergen Venturi; penggabungan kontinuitas dan Bernoulli untuk mendapatkan rumus debit terhadap rasio diameter $\beta = D_2/D_1$; koefisien debit khas $C_d \approx 0{,}95$–$0{,}99$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\text{act}} = C_d A_2 \sqrt{\frac{2(p_1 - p_2)}{\rho(1 - \beta^4)}}$, dengan $\beta = \frac{D_2}{D_1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\beta = D_2/D_1$ dan luas leher $A_2$; (2) konversi $\Delta p = p_1 - p_2$ ke $\text{Pa}$; (3) substitusikan ke rumus bersama nilai $C_d$ sesuai kalibrasi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Venturi meter dengan $D_1 = 0{,}15\text{ m}$, $D_2 = 0{,}075\text{ m}$ ($\beta = 0{,}50$), $\Delta p = 40{,}0\text{ kPa}$, dan $C_d = 0{,}98$ mengalirkan air dengan $Q_{\text{ideal}} = 40{,}810\text{ L/s}$ dan $Q_{\text{act}} = 39{,}994\text{ L/s}$. Latihan: berapa beda tekanan $\Delta p$ jika debit diturunkan menjadi setengahnya ($20{,}0\text{ L/s}$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian standar ISO 5167-4 untuk toleransi pemesinan kerucut [S2].</p>
  <h4>Keterkaitan</h4><p>Menerapkan kombinasi kontinuitas-Bernoulli Bab 2D menjadi instrumen ukur standar pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\beta^2$ alih-alih $\beta^4$ di bawah tanda akar pada rumus Venturi.</p>
  </details>
  <details>
  <summary><h3>C. Orifice plate dan flow nozzle sebagai pembanding Venturi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi, biaya, dan rugi tekanan permanen tiga meteran beda tekanan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis alat ukur beda tekanan yang sesuai antara pelat orifice, flow nozzle, dan Venturi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan koefisien debit khas: Venturi ($0{,}98$), flow nozzle ($0{,}96$), orifice plate tajam ($0{,}60$–$0{,}62$); rasio kehilangan head permanen terhadap $\Delta p$ terukur [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\text{act}} = C_d A_0 \sqrt{\frac{2\Delta p}{\rho(1 - \beta^4)}}$, dengan $A_0 = \pi d_0^2/4$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemilihan: (1) bandingkan anggaran awal vs biaya listrik pompa akibat rugi tekanan permanen; (2) periksa ketersediaan ruang panjang pipa lurus hulu/hilir; (3) pilih Venturi untuk debit besar kontinu berbiaya pompa tinggi, dan orifice untuk pipa kecil berbiaya terbatas [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada debit air yang sama ($39{,}994\text{ L/s}$) dan $\beta = 0{,}50$, pelat orifice ($C_d = 0{,}62$) memerlukan beda tekanan sekitar $(0{,}98/0{,}62)^2 = 2{,}50$ kali lebih besar ($100\text{ kPa}$) dibanding Venturi ($40\text{ kPa}$) dan kehilangan tekanan permanennya jauh lebih tinggi. Latihan: sebutkan satu keunggulan mekanis pelat orifice dalam hal perawatan.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pemilihan dasar untuk fluida cair satu fasa [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4B agar pembaca tidak memandang Venturi sebagai satu-satunya opsi instrumentasi.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai $C_d$ pelat orifice dengan $C_d$ Venturi sehingga debit terbaca $58\%$ terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Analisis sifon dan batas tekanan minimum di puncak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan aliran sifon sekaligus memeriksa batas vakum sebelum cairan menguap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan keluar sifon dan tekanan absolut di puncak lengkungan pipa.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja sifon tanpa pompa; ketergantungan kecepatan hanya pada beda elevasi permukaan reservoir dan ujung keluar; risiko terputusnya aliran jika tekanan puncak mendekati tekanan uap $p_v$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$V = \sqrt{2g(z_1 - z_e)}$, $p_{\text{puncak}} = p_{\text{atm}} - \rho g\left[(z_c - z_1) + \frac{V^2}{2g}\right]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) terapkan Bernoulli antara muka air hulu dan ujung keluar bebas untuk memperoleh $V$; (2) terapkan Bernoulli antara muka air hulu dan puncak sifon untuk mencari $p_{\text{puncak}}$; (3) bandingkan $p_{\text{puncak, abs}}$ terhadap $p_v$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika puncak sifon berada $z_c = 2{,}5\text{ m}$ di atas muka air dan ujung keluar $1{,}5\text{ m}$ di bawah muka air (tanpa gesekan), diperoleh $V = 5{,}425\text{ m/s}$ ($h_v = 1{,}50\text{ m}$) dan $p_{\text{puncak}} = 101{,}325 - 9{,}81(2{,}5 + 1{,}5) = 62{,}09\text{ kPa abs}$ (aman dari kavitasi air $20^\circ\text{C}$). Latihan: pada tinggi puncak maksimum berapa air mulai mendidih ($p_v = 2{,}34\text{ kPa abs}$)?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gesekan pipa; pada sifon nyata rugi gesekan mengurangi kecepatan namun dapat menaikkan atau menurunkan tekanan puncak tergantung lokasinya [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1D (tekanan absolut) dan menjadi pengantar konkret bagi Bab 13 (kavitasi).</p>
  <h4>Kesalahan umum</h4><p>Mengira air tidak bisa naik ke puncak sifon tanpa tekanan positif di puncak.</p>
  </details>
  <details>
  <summary><h3>E. Jet bebas dan lintasan proyektil cairan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan keluar nosel Bernoulli dengan jangkauan gerak parabola air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jangkauan horizontal dan tinggi maksimum pancaran air yang keluar dari tangki berlubang.</p>
  <h4>Poin bahasan</h4><p>Syarat tekanan atmosfer ($p = 0\text{ gauge}$) di seluruh permukaan jet bebas; penggabungan kecepatan $V_0 = \sqrt{2gh}$ dengan persamaan kinematika gerak peluru [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$x = V_0 \cos\theta \cdot t$, $y = y_0 + V_0 \sin\theta \cdot t - \frac{1}{2}gt^2$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $V_0$ menggunakan Bernoulli/Torricelli; (2) uraikan ke komponen horizontal dan vertikal; (3) selesaikan waktu jatuh $t$ dari $y = 0$ lalu hitung jarak tempuh $x$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika air keluar horizontal dari lubang pada kedalaman $h = 4{,}0\text{ m}$ di dinding tangki ($V_0 = 8{,}859\text{ m/s}$) dengan posisi lubang $y_0 = 1{,}5\text{ m}$ di atas lantai, waktu jatuh adalah $0{,}553\text{ s}$ dan jarak pancaran horizontal $x = 4{,}90\text{ m}$. Latihan: hitung posisi kedalaman lubang $h$ pada tangki setinggi $H_t = 5{,}5\text{ m}$ agar jarak pancaran horizontal maksimum.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan hambatan udara dan pecahnya jet menjadi tetesan [S4].</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi Bernoulli ideal sebelum beralih ke representasi grafis EGL dan HGL di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suku tekanan $p/(\rho g)$ di titik tertinggi lintasan jet udara bebas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Garis Energi (EGL) dan Garis Gradien Hidrolik (HGL)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode visualisasi grafis distribusi energi dan tekanan di sepanjang sistem perpipaan.</p>
  <details>
  <summary><h3>A. Definisi EGL dan HGL beserta jarak vertikalnya</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan tinggi head total dan head piezometrik sepanjang sumbu aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan EGL dan HGL serta menjelaskan mengapa jarak vertikal keduanya selalu sebesar $V^2/(2g)$.</p>
  <h4>Poin bahasan</h4><p>EGL sebagai jumlah $z + p/(\rho g) + V^2/(2g)$; HGL sebagai jumlah $z + p/(\rho g)$ (tinggi kolom piezometer); hubungan $\text{EGL} - \text{HGL} = V^2/(2g)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{EGL} = z + \frac{p}{\rho g} + \frac{V^2}{2g}$, $\text{HGL} = z + \frac{p}{\rho g}$, $\text{EGL} - \text{HGL} = \frac{V^2}{2g}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur gambar: (1) gambarkan sumbu pipa sesuai elevasi $z$; (2) plot nilai $\text{HGL}$ di atas datum; (3) tambahkan tinggi kecepatan $V^2/(2g)$ di atas HGL untuk memperoleh kurva EGL [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data Bab 1B ($z = 5{,}00\text{ m}$, $h_p = 20{,}00\text{ m}$, $h_v = 0{,}815\text{ m}$), titik HGL berada pada elevasi $25{,}00\text{ m}$ dan titik EGL berada pada $25{,}815\text{ m}$ tepat $0{,}815\text{ m}$ di atas HGL. Latihan: berapa jarak EGL terhadap HGL ketika kecepatan berlipat dua menjadi $8{,}0\text{ m/s}$?</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau aliran satu dimensi rata-rata penampang dalam pipa [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik visual wajib pada sistem pompa, turbin, dan jaringan pipa di bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis HGL di atas garis EGL (mustahil karena $V^2/(2g) \ge 0$).</p>
  </details>
  <details>
  <summary><h3>B. Perilaku EGL dan HGL pada aliran tanpa gesekan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bentuk garis energi datar pada kondisi ideal dan perubahannya saat diameter pipa berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mensketsa perubahan EGL dan HGL ketika pipa ideal menyempit atau melebar.</p>
  <h4>Poin bahasan</h4><p>EGL selalu mendatar ($\text{konst}$) pada aliran ideal tanpa mesin; HGL turun menjauhi EGL saat pipa menyempit ($V$ naik, $p$ turun) dan naik mendekati EGL saat pipa melebar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}(\text{EGL})}{\mathrm{d}x} = 0$ (ideal tanpa pompa/turbin) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah sketsa: (1) tarik garis datar EGL setinggi muka air reservoir hulu; (2) di bagian pipa sempit, turunkan HGL sebesar $V^2/(2g)$ yang membesar; (3) pastikan di ujung semburan bebas ke atmosfer, HGL berimpit dengan sumbu jet [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penyempitan horizontal ideal Bab 2D ($V_1 = 1{,}5\text{ m/s} \to V_2 = 6{,}0\text{ m/s}$), EGL tetap datar sementara $h_v$ melonjak dari $0{,}115\text{ m}$ ke $1{,}835\text{ m}$, sehingga HGL anjlok sebesar $1{,}720\text{ m}$. Latihan: sketsa EGL dan HGL pada Venturi meter ideal.</p>
  <h4>Batas Cakupan</h4><p>Belum menampilkan kemiringan turun akibat gesekan pipa (dibahas pada Bab 5C) [S1].</p>
  <h4>Keterkaitan</h4><p>Memperjelas secara visual perubahan tekanan pada Venturi (Bab 4B) dan nosel.</p>
  <h4>Kesalahan umum</h4><p>Membuat garis HGL tetap datar saat pipa menyempit atau membesar.</p>
  </details>
  <details>
  <summary><h3>C. Kemiringan EGL/HGL akibat gesekan dan rugi minor</h3></summary>
  <p><strong>Catatan:</strong> Memahami penurunan kontinu garis energi akibat gesekan pipa dan lonjakan turun lokal di katup atau belokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan kemiringan $S_f = h_L/L$ pada pipa lurus berdiameter tetap.</p>
  <h4>Poin bahasan</h4><p>Pada fluida nyata tanpa pompa, EGL selalu miring turun ke arah aliran; lonjakan turun tajam terjadi pada katup sebagian tertutup atau ekspansi mendadak; HGL sejajar dengan EGL bila diameter pipa konstan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien gesekan (kemiringan hidrolik): $S_f = -\frac{\mathrm{d}(\text{EGL})}{\mathrm{d}x} = \frac{h_f}{L}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) mulai dari reservoir hulu (EGL = HGL = muka air); (2) turunkan EGL secara bertahap dengan kemiringan $S_f$ di sepanjang pipa lurus; (3) buat penurunan vertikal mendadak sebesar $h_{L,\text{minor}}$ di setiap katup/sambungan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa baja sepanjang $L = 100\text{ m}$ dengan rugi gesekan mayor $h_f = 3{,}805\text{ m}$, kemiringan EGL dan HGL adalah $S_f = 0{,}03805\text{ m/m}$ (turun $3{,}805\text{ cm}$ per meter pipa). Jika ada katup/belokan dengan $h_{L,\text{minor}} = 0{,}714\text{ m}$, EGL anjlok mendadak $0{,}714\text{ m}$ di titik tersebut. Latihan: bagaimana bentuk HGL jika pipa keluar terendam ke reservoir hilir?</p>
  <h4>Batas Cakupan</h4><p>Penurunan kuantitatif nilai $h_f$ dan $K_L$ dibahas rinci pada Bab 7 sampai Bab 11 [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan visual antara Bernoulli ideal dan persamaan energi diperluas Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggambar EGL menanjak ke arah aliran di antara dua titik tanpa adanya pompa.</p>
  </details>
  <details>
  <summary><h3>D. Lonjakan vertikal EGL oleh pompa dan penurunan oleh turbin</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perubahan drastis garis energi saat fluida menerima kerja pompa atau menyerahkan kerja turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mensketsa posisi EGL dan HGL sebelum dan sesudah pompa maupun turbin.</p>
  <h4>Poin bahasan</h4><p>Pompa menambahkan energi ($+H_p$) sehingga EGL dan HGL melonjak naik vertikal seketika; turbin mengekstrak energi ($-H_t$) sehingga EGL dan HGL jatuh vertikal seketika [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \text{EGL}_{\text{pompa}} = +H_p$, $\Delta \text{EGL}_{\text{turbin}} = -H_t$ ($\text{m}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gambar penurunan EGL dari reservoir ke sisi hisap pompa; (2) naikkan vertikal sebesar $H_p$ tepat di lokasi pompa; (3) lanjutkan kemiringan turun pipa tekan menuju reservoir atas [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa menambahkan head $H_p = 25{,}0\text{ m}$ pada aliran pipa berdiameter sama sebelum dan sesudah pompa; garis EGL dan HGL keduanya melonjak vertikal tepat $25{,}0\text{ m}$ di lokasi pompa. Latihan: pada pembangkit mikrohidro dengan turbin $H_t = 40{,}0\text{ m}$, berapa penurunan vertikal EGL melewati turbin?</p>
  <h4>Batas Cakupan</h4><p>Tidak menampilkan distribusi tekanan di dalam casing volute atau sudu impeler pompa [S1].</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi visual sebelum rumus daya pompa/turbin di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya menaikkan garis HGL tanpa menaikkan EGL ketika melewati pompa.</p>
  </details>
  <details>
  <summary><h3>E. Zona tekanan vakum saat HGL berada di bawah sumbu pipa</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi lokasi kritis tekanan negatif (vakum) yang rentan kavitasi atau kebocoran udara masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi titik rawan vakum pada pipa perbukitan atau pipa hisap pompa dari grafik HGL.</p>
  <h4>Poin bahasan</h4><p>Arti geometris $p/(\rho g) = \text{HGL} - z$; jika pipa menanjak di atas garis HGL, tekanan gauge otomatis negatif; risiko kavitasi bila $\text{HGL} - z$ mendekati batas tekanan uap [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{gauge}} = \rho g (\text{HGL} - z)$ ($\text{Pa}$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah inspeksi: (1) bandingkan elevasi fisik sumbu pipa $z$ terhadap kurva HGL; (2) tandai seluruh segmen di mana $z &gt; \text{HGL}$; (3) hitung kedalaman vakum maksimum dan periksa terhadap batas $p_v$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu titik puncak pipa berada di $z = 12{,}0\text{ m}$ sementara HGL hanya berada di $10{,}0\text{ m}$, tekanan gauge di puncak tersebut adalah $-19{,}62\text{ kPa}$ (vakum $2{,}0\text{ m}$ air). Latihan: bagaimana menaikkan HGL di sisi hisap pompa agar zona vakum berkurang?</p>
  <h4>Batas Cakupan</h4><p>Metode desain lengkap NPSH dan pencegahan kavitasi dibahas di Bab 13 [S4].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menghubungkan visualisasi pipa perbukitan dengan sifon (Bab 4D) dan kavitasi (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak ada masalah pada desain pipa selama ujung keluar masih lebih rendah dari muka air hulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Persamaan Energi Diperluas untuk Sistem Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan energi mekanik lengkap yang mencakup kerja pompa, kerja turbin, dan seluruh rugi gesekan.</p>
  <details>
  <summary><h3>A. Bentuk head persamaan energi diperluas</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan energi aliran, pompa, turbin, dan kehilangan head dalam satu neraca menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menggunakan persamaan energi diperluas antara dua penampang sistem perpipaan.</p>
  <h4>Poin bahasan</h4><p>Penambahan suku $+h_{p}$ (<em>useful pump head</em>), pengurangan $-h_t$ (<em>turbine head</em>), dan suku $-h_L$ (total kehilangan head mayor + minor); peran faktor koreksi energi kinetik $\alpha$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{p_1}{\rho g} + \alpha_1\frac{V_1^2}{2g} + z_1 + h_p = \frac{p_2}{\rho g} + \alpha_2\frac{V_2^2}{2g} + z_2 + h_t + h_L$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pilih titik 1 dan 2 tempat $p, V, z$ paling mudah diketahui (biasanya muka reservoir atau ujung keluar); (2) coret suku nol; (3) masukkan $h_p$ di ruas kiri (energi masuk) dan $h_t, h_L$ di ruas kanan (energi keluar/hilang) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memompa air dari reservoir bawah ($z_1 = 0$) ke reservoir atas ($z_2 = 18{,}0\text{ m}$) dengan total kehilangan gesekan $h_L = 7{,}0\text{ m}$, head pompa yang wajib dipasok adalah $h_p = 18{,}0 + 7{,}0 = 25{,}0\text{ m}$. Latihan: hitung $h_p$ jika titik 2 berada di dalam tangki bertekanan $p_2 = 50\text{ kPa gauge}$ pada $z_2 = 12\text{ m}$ dan $h_L = 4{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran inkompresibel tunak tanpa perpindahan kalor signifikan yang mengubah densitas [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan kerja induk untuk seluruh Bab 7 sampai Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan suku rugi head $h_L$ di ruas kiri (bersama $h_p$) sehingga seolah-olah gesekan menambah energi fluida.</p>
  </details>
  <details>
  <summary><h3>B. Faktor koreksi energi kinetik (alpha)</h3></summary>
  <p><strong>Catatan:</strong> Memperhitungkan ketidakseragaman profil kecepatan ketika memakai kecepatan rata-rata $V_{\text{avg}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai $\alpha$ yang tepat untuk aliran laminar, turbulen, maupun seragam.</p>
  <h4>Poin bahasan</h4><p>Definisi $\alpha = \frac{1}{A}\int_A (u/V_{\text{avg}})^3\mathrm{d}A$; nilai $\alpha = 2{,}0$ untuk profil parabolik laminar pipa bundar; nilai $\alpha \approx 1{,}05$–$1{,}10$ (sering didekati $1{,}0$) untuk aliran turbulen penuh [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_{\text{laminar}} = 2{,}0$, $\alpha_{\text{turbulen}} \approx 1{,}05$, $\alpha_{\text{seragam}} = 1{,}0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa bilangan Reynolds untuk menentukan apakah aliran laminar atau turbulen; (2) pakai $\alpha = 2{,}0$ untuk pipa laminar; (3) pakai $\alpha = 1{,}0$ atau $1{,}05$ untuk pipa turbulen [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran laminar berkecepatan rata-rata $V = 1{,}0\text{ m/s}$, head kecepatan aktual adalah $\alpha V^2/(2g) = 2{,}0 \times 1/(19{,}62) = 0{,}102\text{ m}$, dua kali lipat dari perhitungan seragam ($0{,}051\text{ m}$). Latihan: berapa selisih galat jika $\alpha = 1{,}0$ dipakai alih-alih $1{,}05$ pada aliran turbulen $V = 4{,}0\text{ m/s}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan integral pangkat tiga untuk profil pangkat $1/n$ turbulen [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integrasi profil kecepatan (Buku 03 Bab 8B) dengan persamaan energi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan $\alpha = 2{,}0$ pada sistem pelumasan laminar berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Daya pompa, efisiensi, dan daya poros</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan daya poros penggerak motor dari head pompa dan efisiensi hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan daya air yang ditambahkan pompa ($\dot{W}_{\text{hid}}$) dari daya poros masuk ($\dot{W}_{\text{poros}}$) dan daya listrik.</p>
  <h4>Poin bahasan</h4><p>Definisi efisiensi pompa $\eta_p = \dot{W}_{\text{hid}}/\dot{W}_{\text{poros}}$; pengaruh efisiensi motor listrik $\eta_m$; efisiensi keseluruhan sistem $\eta_{\text{tot}} = \eta_p \eta_m$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{W}_{\text{hid}} = \rho g Q h_p$, $\dot{W}_{\text{poros}} = \frac{\rho g Q h_p}{\eta_p}$ ($\text{W}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) selesaikan $h_p$ dari persamaan energi diperluas; (2) hitung daya hidrolik $\rho g Q h_p$; (3) bagi dengan efisiensi pompa $\eta_p$ untuk daya poros, dan bagi $\eta_m$ lagi bila mencari daya listrik PLN [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa menyuplai $Q = 0{,}050\text{ m}^3/\text{s}$ dengan $h_p = 25{,}0\text{ m}$ dan efisiensi $\eta_p = 0{,}78$, menghasilkan daya hidrolik $12{,}262\text{ kW}$ dan daya poros $15{,}721\text{ kW}$. Jika motor berefisiensi $0{,}92$, daya listrik masuk adalah $17{,}088\text{ kW}$. Latihan: hitung daya poros bila efisiensi pompa turun ke $0{,}65$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup titik kerja tunggal; kurva head-efisiensi pompa dibahas pada Bab 14 [S1].</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 1E dan Bab 6A ke perhitungan operasional biaya listrik pompa.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan daya hidrolik dengan $\eta_p$ alih-alih membagi saat menghitung daya poros pompa.</p>
  </details>
  <details>
  <summary><h3>D. Daya turbin dan efisiensi pembangkitan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya mekanik poros keluar dari turbin air menggunakan head bersih yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung head efektif turbin $h_t$, daya hidrolik tersedia, dan daya poros keluaran turbin.</p>
  <h4>Poin bahasan</h4><p>Perbedaan arah efisiensi turbin dibanding pompa ($\eta_t = \dot{W}_{\text{poros, out}}/\dot{W}_{\text{hid}}$); pengaruh rugi gesekan pipa pesat (<em>penstock</em>) terhadap daya keluar turbin [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{W}_{\text{hid, t}} = \rho g Q h_t$, $\dot{W}_{\text{poros, out}} = \eta_t \rho g Q h_t$ ($\text{W}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung beda elevasi kotor $z_1 - z_2$; (2) kurangkan kehilangan head pipa pesat $h_L$ untuk memperoleh head bersih $h_t$; (3) kalikan $\eta_t \rho g Q h_t$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pembangkit hidro mengalirkan $Q = 2{,}0\text{ m}^3/\text{s}$ dengan head bersih turbin $h_t = 40{,}0\text{ m}$ dan efisiensi $\eta_t = 0{,}88$, menghasilkan daya hidrolik $784{,}80\text{ kW}$ dan daya poros keluaran $690{,}62\text{ kW}$. Latihan: jika rugi pipa pesat $h_L = 4{,}0\text{ m}$ dari beda elevasi kotor $44{,}0\text{ m}$, berapa persen daya yang hilang akibat gesekan pipa?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan jenis turbin (Pelton, Francis, Kaplan) atau kavitasi sudu turbin [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6C sebagai sisi pemanen energi dari persamaan energi diperluas.</p>
  <h4>Kesalahan umum</h4><p>Membagi daya hidrolik turbin dengan efisiensi $\eta_t$ alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tanda dan strategi memilih titik acuan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan konseptual dengan strategi baku memilih titik 1 dan 2 di sistem perpipaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pasangan titik acuan optimal dan menyusun persamaan energi lengkap tanpa salah tanda.</p>
  <h4>Poin bahasan</h4><p>Aturan pemilihan titik pada muka bebas tangki luas ($V \approx 0$, $p = 0\text{ gauge}$), ujung jet bebas ($p = 0\text{ gauge}$), atau flens pompa tempat pengukur tekanan terpasang [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk umum: $H_1 + h_p = H_2 + h_t + \sum h_{f,\text{mayor}} + \sum h_{L,\text{minor}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist: (1) sketsa sistem dan tandai 1 (hulu) serta 2 (hilir); (2) pastikan semua variabel $p, V, z$ yang diketahui terpakai; (3) jumlahkan seluruh rugi pipa dan fitting di antara 1 dan 2 [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemompaan dari sumur terbuka ke tangki atas terbuka, memilih titik 1 di permukaan sumur dan titik 2 di permukaan tangki atas langsung menghilangkan 4 suku ($p_1, p_2, V_1, V_2$), menyisakan $h_p = (z_2 - z_1) + h_L$. Latihan: tentukan pasangan titik terbaik jika yang dicari adalah tekanan tepat di flens keluar pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transien palu air (<em>water hammer</em>) akibat penutupan katup mendadak [S3].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 sebelum masuk ke perhitungan kuantitatif rugi gesekan mayor di Bab 7–9.</p>
  <h4>Kesalahan umum</h4><p>Memilih titik acuan di tengah pipa tertutup tanpa data tekanan sehingga muncul terlalu banyak variabel tak diketahui.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kehilangan Head Mayor dan Persamaan Darcy-Weisbach</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan universal kehilangan energi akibat gesekan dinding sepanjang pipa lurus.</p>
  <details>
  <summary><h3>A. Persamaan Darcy-Weisbach dan komponen pengaruhnya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan head mayor berdasarkan faktor gesekan, rasio $L/D$, dan head kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $h_f$ dan penurunan tekanan $\Delta p_f$ menggunakan persamaan Darcy-Weisbach.</p>
  <h4>Poin bahasan</h4><p>Persamaan Darcy-Weisbach berlaku untuk aliran laminar maupun turbulen pada pipa penuh; kesebandingan terhadap $L$, kuadrat kecepatan $V^2$, dan berbanding terbalik dengan $D$; hubungan $\Delta p_f = \rho g h_f$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_f = f \frac{L}{D} \frac{V^2}{2g}$ ($\text{m}$), $\Delta p_f = f \frac{L}{D} \frac{\rho V^2}{2}$ ($\text{Pa}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan panjang $L$, diameter dalam $D$, dan kecepatan $V$; (2) hitung $Re$ dan kekasaran relatif $\varepsilon/D$ untuk memperoleh faktor gesekan Darcy $f$; (3) hitung $h_f$ dan konversi ke $\Delta p_f$ bila perlu [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa baja ($D = 0{,}10\text{ m}$, $L = 100\text{ m}$, $V = 2{,}0\text{ m/s}$, $f = 0{,}01867$), diperoleh $h_f = 0{,}01867 \times 1000 \times 0{,}2039 = 3{,}805\text{ m}$ dan $\Delta p_f = 37{,}33\text{ kPa}$. Latihan: hitung $h_f$ jika panjang pipa digandakan menjadi $200\text{ m}$ dengan kecepatan sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran penuh dalam pipa lurus berpenampang konstan tanpa fitting [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh perhitungan kerugian gesekan di Bab 8, Bab 9, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara faktor gesekan Darcy ($f$) dan faktor gesekan Fanning ($f_F = f/4$).</p>
  </details>
  <details>
  <summary><h3>B. Aliran laminar penuh: faktor gesekan f = 64/Re</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan rugi gesekan pipa bundar laminar secara eksak tanpa memerlukan diagram Moody.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $f$, $h_f$, dan $\Delta p_f$ pada aliran laminar dan membuktikan bahwa kekasaran dinding tidak berpengaruh.</p>
  <h4>Poin bahasan</h4><p>Penurunan hubungan Hagen-Poiseuille dengan Darcy-Weisbach menghasilkan $f = 64/Re$; ketidaktergantungan terhadap kekasaran permukaan $\varepsilon$ untuk $Re &lt; 2300$; aplikasi pada pipa minyak kental dan sistem pelumasan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$f = \frac{64}{Re}$, $\Delta p_f = \frac{32 \mu L V}{D^2} = \frac{128 \mu L Q}{\pi D^4}$ (Hagen-Poiseuille) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $Re = \rho V D / \mu$; (2) verifikasi $Re &lt; 2300$; (3) hitung $f = 64/Re$ lalu substitusikan ke Darcy-Weisbach (atau langsung gunakan Hagen-Poiseuille) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak ($\rho = 900\text{ kg/m}^3$, $\mu = 0{,}05\text{ Pa}\cdot\text{s}$) mengalir $Q = 10^{-4}\text{ m}^3/\text{s}$ dalam pipa $D = 0{,}02\text{ m}$, $L = 10\text{ m}$. Diperoleh $V = 0{,}3183\text{ m/s}$, $Re = 114{,}59$ (laminar), $f = 0{,}5585$, $h_f = 1{,}442\text{ m}$, dan $\Delta p_f = 12{,}732\text{ kPa}$. Latihan: hitung ulang $\Delta p_f$ bila diameter diperkecil setengahnya ke $0{,}01\text{ m}$ (perhatikan hukum pangkat $1/D^4$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pipa bundar; untuk saluran persegi/anular faktor angka $64$ berubah sesuai geometri [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi bilangan Reynolds (Buku 03 Bab 2D) dengan kerugian gesekan.</p>
  <h4>Kesalahan umum</h4><p>Membaca diagram Moody pada kurva kekasaran tertentu saat aliran ternyata laminar ($Re &lt; 2300$).</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh kekasaran absolut dan relatif dinding pipa</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana tonjolan mikroskopis permukaan pipa memicu hambatan tambahan di aliran turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kekasaran relatif $\varepsilon/D$ dari tabel material pipa komersial.</p>
  <h4>Poin bahasan</h4><p>Tabel nilai tipikal $\varepsilon$: pipa halus/PVC/kaca ($\approx 0$), baja komersial ($0{,}045\text{ mm}$), besi cor ($0{,}26\text{ mm}$), beton ($0{,}3$–$3\text{ mm}$); efek penuaan dan kerak pipa [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kekasaran relatif $= \frac{\varepsilon}{D}$ (tak berdimensi; $\varepsilon$ dan $D$ harus bersatuan sama) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cari nilai $\varepsilon$ material pipa dalam milimeter; (2) ubah diameter $D$ ke satuan yang sama; (3) bagi $\varepsilon/D$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja komersial ($\varepsilon = 0{,}045\text{ mm}$) berdiameter $D = 100\text{ mm}$ ($0{,}10\text{ m}$) memiliki kekasaran relatif $\varepsilon/D = 0{,}00045$. Latihan: hitung $\varepsilon/D$ untuk pipa besi cor ($\varepsilon = 0{,}26\text{ mm}$) berdiameter $D = 0{,}20\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai $\varepsilon$ adalah rata-rata ekuivalen hidrodinamik (sand-grain roughness), bukan nilai $R_a$ mesin bubut secara langsung [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter masukan wajib bagi diagram Moody dan persamaan Colebrook/Swamee-Jain (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Membagi $\varepsilon$ dalam milimeter langsung dengan diameter $D$ dalam meter sehingga salah faktor $1000$.</p>
  </details>
  <details>
  <summary><h3>D. Wilayah aliran: halus hidrolik, transisi, dan kasar penuh</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku faktor gesekan terhadap $Re$ dan $\varepsilon/D$ pada ketiga sub-wilayah turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan faktor gesekan masih bergantung pada $Re$ versus menjadi konstan pada wilayah kasar penuh.</p>
  <h4>Poin bahasan</h4><p>Ketebalan sublapisan viskos dibanding tinggi kekasaran $\varepsilon$; pada pipa sangat halus ($f$ hanya fungsi $Re$); pada wilayah kasar penuh ($f$ hanya fungsi $\varepsilon/D$, independen dari $Re$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kasar penuh: $\frac{\varepsilon}{D}$ mendominasi ketika $\frac{1}{\sqrt{f}} \approx -2\log_{10}\left(\frac{\varepsilon/D}{3{,}7}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: (1) hitung $Re$ dan $\varepsilon/D$; (2) periksa di diagram Moody apakah titik jatuh di kurva bawah (halus), lengkung (transisi), atau daerah mendatar kanan (kasar penuh) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa beton kasar dengan $\varepsilon/D = 0{,}01$, di atas $Re \approx 4 \times 10^5$ faktor gesekan mendatar konstan sekitar $f \approx 0{,}038$, sehingga peningkatan kecepatan lebih lanjut membuat $\Delta p_f$ naik murni sebanding $V^2$. Latihan: jelaskan mengapa pipa PVC baru mengikuti kurva pipa halus hingga $Re$ sangat tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teori profil kecepatan logaritmik dinding kasar Prandtl [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung pembacaan diagram Moody di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira pipa baja komersial selalu berada di wilayah kasar penuh pada seluruh laju aliran.</p>
  </details>
  <details>
  <summary><h3>E. Diameter hidrolik untuk saluran non-lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan persamaan Darcy-Weisbach pada ducting persegi, ruang anular, dan saluran terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung diameter hidrolik $D_h$ dan menggunakannya untuk menghitung $Re$ serta $h_f$ saluran turbulen non-lingkaran.</p>
  <h4>Poin bahasan</h4><p>Definisi $D_h = 4A/P_w$; aplikasi pada ducting persegi $a \times b$ ($D_h = 2ab/(a+b)$), ruang anular ($D_h = D_o - D_i$), dan catatan bahwa pendekatan ini jauh lebih akurat untuk turbulen dibanding laminar [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$D_h = \frac{4A}{P_w}$, $Re_h = \frac{V D_h}{\nu}$, $h_f = f \frac{L}{D_h} \frac{V^2}{2g}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung luas penampang basah $A$ dan keliling basah $P_w$; (2) hitung $D_h = 4A/P_w$; (3) gunakan $D_h$ di dalam $Re_h$, $\varepsilon/D_h$, dan Darcy-Weisbach (sambil tetap menghitung $V = Q/A$ dari luas aktual) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Ducting udara persegi $0{,}40\text{ m} \times 0{,}25\text{ m}$ memiliki $A = 0{,}10\text{ m}^2$, $P_w = 1{,}30\text{ m}$, dan $D_h = 0{,}3077\text{ m}$. Jika $V = 5{,}0\text{ m/s}$, $Re_h$ dihitung memakai $D_h = 0{,}3077\text{ m}$. Latihan: hitung $D_h$ untuk pipa konsentris anular dengan $D_o = 0{,}10\text{ m}$ dan $D_i = 0{,}06\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk aliran laminar pada saluran persegi, konstanta $64$ diganti nilai aspek rasio (misal $57$ untuk bujur sangkar) [S2].</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan Darcy-Weisbach dari pipa bundar ke sistem ventilasi dan penukar kalor.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang seluruh sisi termasuk permukaan air bebas ke dalam keliling basah $P_w$ saluran terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Diagram Moody, Persamaan Colebrook, dan Swamee-Jain</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan cara menentukan faktor gesekan Darcy secara grafis, implisit iteratif, dan eksplisit langsung.</p>
  <details>
  <summary><h3>A. Cara membaca diagram Moody secara akurat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai $f$ dari pasangan koordinat logaritmik $Re$ dan $\varepsilon/D$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca faktor gesekan $f$ dari diagram Moody dengan kesalahan kurang dari $5\%$.</p>
  <h4>Poin bahasan</h4><p>Sumbu horizontal logaritmik $Re$, sumbu vertikal kiri $f$, sumbu vertikal kanan $\varepsilon/D$; zona laminar, zona kritis ($2300$–$4000$) yang tidak stabil, dan zona turbulen; pembacaan kurva sejajar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Masukan: $Re = \frac{V D}{\nu}$ dan $\frac{\varepsilon}{D}$; Keluaran: faktor gesekan Darcy $f$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $Re$ dan $\varepsilon/D$; (2) temukan garis kurva $\varepsilon/D$ dari sisi kanan dan ikuti ke kiri hingga berpotongan dengan garis vertikal $Re$; (3) tarik garis mendatar ke kiri untuk membaca $f$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $Re = 2 \times 10^5$ dan $\varepsilon/D = 0{,}00045$, perpotongan garis kurva memberi nilai sekitar $f \approx 0{,}0187$ (terletak di wilayah transisi turbulen). Latihan: baca taksiran $f$ dari kurva pipa halus pada $Re = 10^5$ dan $Re = 10^6$.</p>
  <h4>Batas Cakupan</h4><p>Resolusi grafik logaritmik membatasi akurasi baca manual sekitar $2$–$5\%$; untuk perhitungan presisi tinggi gunakan Bab 8B–8C [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi cepat visual sebelum masuk ke rumus komputasi Colebrook dan Swamee-Jain.</p>
  <h4>Kesalahan umum</h4><p>Membaca garis lurus diagonal dari angka $\varepsilon/D$ di kanan ke $Re$ alih-alih mengikuti kurva lengkungnya.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Colebrook implisit dan metode iterasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor gesekan turbulen standar rekayasa menggunakan iterasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan Colebrook dengan iterasi titik tetap (<em>fixed-point iteration</em>) dalam 3–4 langkah.</p>
  <h4>Poin bahasan</h4><p>Bentuk implisit Colebrook-White yang mendasari diagram Moody; kebutuhan tebakan awal (misal $f_0 = 0{,}02$); kriteria konvergensi $|f_{k+1} - f_k| &lt; 10^{-5}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{\sqrt{f}} = -2\log_{10}\left(\frac{\varepsilon/D}{3{,}7} + \frac{2{,}51}{Re\sqrt{f}}\right)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur iterasi: (1) tebak $f_0 = 0{,}02$; (2) evaluasi ruas kanan untuk memperoleh $1/\sqrt{f_1}$; (3) kuadratkan kebalikannya untuk $f_1$; (4) ulangi hingga selisih antar-iterasi sangat kecil [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $Re = 200\,000$ dan $\varepsilon/D = 0{,}00045$, iterasi Colebrook konvergen menuju $f = 0{,}01862$–$0{,}01867$ dalam 3 putaran dari tebakan $0{,}020$. Latihan: lakukan 2 putaran iterasi Colebrook untuk $Re = 10^5$ dan $\varepsilon/D = 0{,}001$ dimulai dari $f_0 = 0{,}02$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran turbulen ($Re &gt; 4000$) [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan eksplisit pendekatan di Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma natural ($\ln$) alih-alih logaritma basis 10 ($\log_{10}$) pada persamaan Colebrook.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan eksplisit Swamee-Jain (tanpa iterasi)</h3></summary>
  <p><strong>Catatan:</strong> Mendapatkan nilai $f$ secara langsung dalam satu langkah hitung dengan akurasi mendekati Colebrook.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus Swamee-Jain untuk perhitungan cepat di kalkulator maupun spreadsheet.</p>
  <h4>Poin bahasan</h4><p>Rentang validitas Swamee-Jain: $5000 \le Re \le 10^8$ dan $10^{-6} \le \varepsilon/D \le 10^{-2}$; galat tipikal di bawah $1$–$2\%$ dibanding persamaan Colebrook [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$f = \frac{0{,}25}{\left[\log_{10}\left(\frac{\varepsilon/D}{3{,}7} + \frac{5{,}74}{Re^{0{,}9}}\right)\right]^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) verifikasi $Re$ dan $\varepsilon/D$ berada dalam rentang validitas; (2) hitung isi logaritma basis 10; (3) kuadratkan hasil logaritma lalu bagi $0{,}25$ dengan nilai kuadrat tersebut [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan data $Re = 200\,000$ dan $\varepsilon/D = 0{,}00045$, diperoleh $\varepsilon/D / 3{,}7 = 1{,}216\times 10^{-4}$ dan $5{,}74/Re^{0{,}9} = 9{,}748\times 10^{-5}$, sehingga $f = 0{,}01867$. Latihan: hitung $f$ Swamee-Jain untuk $Re = 50\,000$ dan pipa halus ($\varepsilon/D = 0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk aliran laminar atau zona transisi kritis $Re &lt; 4000$ [S1].</p>
  <h4>Keterkaitan</h4><p>Digunakan pada seluruh perhitungan cepat pipa di Bab 9, Bab 15, dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan nilai hasil $\log_{10}(\dots)$ pada penyebut rumus Swamee-Jain.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Haaland dan pembanding akurasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alternatif eksplisit Haaland yang mudah diingat dan membandingkan akurasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus Haaland serta membandingkan hasilnya terhadap Swamee-Jain.</p>
  <h4>Poin bahasan</h4><p>Struktur rumus Haaland ($-1{,}8 \log_{10}$); kesederhanaan eksponen $1{,}11$ pada $\varepsilon/D$ dan $6{,}9/Re$; perbedaan tipis terhadap Colebrook di wilayah transisi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{\sqrt{f}} = -1{,}8\log_{10}\left[\left(\frac{\varepsilon/D}{3{,}7}\right)^{1{,}11} + \frac{6{,}9}{Re}\right]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung suku $(\varepsilon/D / 3{,}7)^{1{,}11} + 6{,}9/Re$; (2) ambil $-1{,}8\log_{10}$; (3) balik dan kuadratkan untuk mendapatkan $f$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $Re = 200\,000$ dan $\varepsilon/D = 0{,}00045$, Swamee-Jain memberi $f = 0{,}01867$ dan Haaland memberi hasil hampir identik dalam selisih di bawah $1\%$. Latihan: hitung $f$ Haaland pada $Re = 10^6$ dan $\varepsilon/D = 0{,}002$.</p>
  <h4>Batas Cakupan</h4><p>Hanya relevan sebagai alternatif eksplisit untuk aliran turbulen [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi kotak perkakas numerik insinyur bersama Bab 8B dan Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Memakai eksponen $1{,}11$ pada suku $6{,}9/Re$ padahal eksponen itu hanya berlaku pada suku kekasaran.</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Hazen-Williams khusus jaringan air minum</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan korelasi empiris populer di bidang teknik sipil dan perpipaan air bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus Hazen-Williams dan memahami batas ketergantungannya pada jenis fluida air.</p>
  <h4>Poin bahasan</h4><p>Koefisien kekasaran $C$ (PVC $150$, baja baru $120$, besi tua $100$); batas bahwa rumus ini hanya berlaku untuk air bersuhu ruang ($\sim 20^\circ\text{C}$) dalam aliran turbulen [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$V = 0{,}849\, C\, R_h^{0{,}63} S_f^{0{,}54}$ (SI; $R_h = D/4$ untuk pipa penuh) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) konfirmasi fluida adalah air dingin; (2) pilih koefisien $C$ sesuai material pipa; (3) hitung jari-jari hidrolik $R_h = D/4$; (4) selesaikan gradien kehilangan $S_f$ atau kecepatan $V$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pipa air baja $D = 0{,}10\text{ m}$ ($R_h = 0{,}025\text{ m}$), $C = 120$, dan $V = 2{,}0\text{ m/s}$, kemiringan $S_f$ dapat dibandingkan terhadap $S_f = 0{,}03805\text{ m/m}$ dari Darcy-Weisbach. Latihan: sebutkan mengapa Hazen-Williams tidak boleh digunakan untuk menghitung kehilangan tekanan pada pipa minyak mentah.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk cairan viskos selain air atau aliran gas [S4].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan komunikasi antara insinyur mesin (Darcy-Weisbach) dan insinyur sipil air bersih.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $C$ tinggi untuk pipa tua berkerak atau memakainya untuk fluida oli hidrolik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Tiga Jenis Masalah Aliran Pipa (Tipe I, II, dan III)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan persoalan perancangan pipa berdasarkan besaran yang diketahui dan yang dicari.</p>
  <details>
  <summary><h3>A. Masalah Tipe I: mencari kehilangan head dan penurunan tekanan</h3></summary>
  <p><strong>Catatan:</strong> Kasus paling langsung ketika $Q$ (atau $V$), $D$, $L$, dan $\varepsilon$ seluruhnya sudah diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan masalah Tipe I secara langsung tanpa iterasi memakai Swamee-Jain.</p>
  <h4>Poin bahasan</h4><p>Alur input-output Tipe I: diketahui $(Q, D, L, \varepsilon, \rho, \mu) \to$ dicari $(h_f, \Delta p_f)$; pemakaian paling umum dalam audit sistem terpasang [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$V = \frac{4Q}{\pi D^2} \to Re = \frac{VD}{\nu} \to f \to h_f = f\frac{L}{D}\frac{V^2}{2g}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $V$ dari $Q$ dan $D$; (2) hitung $Re$ dan $\varepsilon/D$; (3) peroleh $f$ via Swamee-Jain atau Moody; (4) hitung $h_f$ dan $\Delta p_f$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Air ($\nu = 10^{-6}\text{ m}^2/\text{s}$) mengalir pada $Q = 0{,}01571\text{ m}^3/\text{s}$ dalam pipa $D = 0{,}10\text{ m}$, $L = 100\text{ m}$, $\varepsilon = 0{,}045\text{ mm}$ menghasilkan $V = 2{,}0\text{ m/s}$, $Re = 200\,000$, $f = 0{,}01867$, $h_f = 3{,}805\text{ m}$, dan $\Delta p_f = 37{,}33\text{ kPa}$. Latihan: selesaikan ulang Tipe I bila $L = 250\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau rugi mayor pipa lurus; penggabungan rugi minor dilakukan pada Bab 11 [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sebelum menyelesaikan masalah iteratif Tipe II dan Tipe III.</p>
  <h4>Kesalahan umum</h4><p>Melakukan iterasi yang tidak perlu ketika seluruh input $Q, D, L, \varepsilon$ sebenarnya sudah lengkap.</p>
  </details>
  <details>
  <summary><h3>B. Masalah Tipe II: mencari debit atau kecepatan dari beda head</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa besar aliran yang dapat lewat jika beda tinggi atau penurunan tekanan sudah ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung debit $Q$ menggunakan iterasi sederhana maupun rumus langsung Swamee-Jain Tipe II.</p>
  <h4>Poin bahasan</h4><p>Mengapa $Re$ belum diketahui saat $V$ dicari; strategi iterasi dengan tebakan awal $f$ pada nilai kasar penuh; verifikasi konvergensi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$V = \sqrt{\frac{2 g D h_f}{f L}}$ (diulang hingga $f$ konvergen) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur iterasi: (1) hitung $\varepsilon/D$; (2) tebak $f_0$ (misal dari batas kasar penuh di Moody); (3) hitung $V_1$ lalu $Re_1$; (4) perbarui $f_1$ dari $Re_1$ dan $\varepsilon/D$; (5) ulangi 2–3 kali sampai $V$ stabil [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tersedia head gesekan $h_f = 3{,}805\text{ m}$ pada pipa $D = 0{,}10\text{ m}$, $L = 100\text{ m}$, $\varepsilon/D = 0{,}00045$, tebakan awal $f_0 = 0{,}0165$ memberi $V_1 = 2{,}127\text{ m/s}$ ($Re_1 = 2{,}13\times 10^5$), pembaruan $f_1 = 0{,}01857$ memberi $V_2 = 2{,}005\text{ m/s}$ yang cepat konvergen ke $2{,}00\text{ m/s}$. Latihan: hitung $V$ bila $h_f$ yang tersedia dinaikkan ke $10{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau satu segmen pipa tanpa percabangan [S2].</p>
  <h4>Keterkaitan</h4><p>Sering digunakan dalam evaluasi kapasitas pipa gravitasi antar dua reservoir.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada iterasi pertama tanpa memeriksa apakah nilai $f$ baru sama dengan tebakan awal.</p>
  </details>
  <details>
  <summary><h3>C. Masalah Tipe III: menentukan diameter pipa minimum</h3></summary>
  <p><strong>Catatan:</strong> Kasus perancangan ketika debit $Q$, panjang $L$, dan batas kehilangan head $h_f$ ditentukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung diameter minimum $D$ dan membulatkannya ke atas sesuai ukuran pipa nominal standar.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan $Re$, $\varepsilon/D$, dan $V^2/(2g)$ seluruhnya terhadap $D$; hubungan kuat $h_f \propto 1/D^5$ pada $f$ konstan; pemilihan ukuran pipa komersial terdekat yang lebih besar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$D = \left(\frac{8 f L Q^2}{\pi^2 g h_f}\right)^{1/5}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tebak $f_0 = 0{,}02$; (2) hitung $D_1$ dari rumus pangkat $1/5$; (3) hitung $V_1$, $Re_1$, dan $\varepsilon/D_1$ lalu perbarui $f_1$; (4) setelah konvergen, pilih ukuran pipa standar $D_{\text{std}} \ge D_{\text{hitung}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Mengalirkan air $Q = 0{,}01571\text{ m}^3/\text{s}$ sepanjang $L = 100\text{ m}$ dengan batas $h_f \le 3{,}805\text{ m}$ akan menghasilkan $D \approx 0{,}100\text{ m}$. Jika $D$ diperkecil hanya $10\%$ ke $0{,}090\text{ m}$, rugi head melonjak $(1/0{,}9)^5 \approx 1{,}69$ kali lipat. Latihan: taksir diameter minimum jika batas $h_f$ diperlonggar menjadi $10{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan analisis biaya modal pipa versus biaya listrik pompa (optimasi ekonomi) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi inti pekerjaan perancangan sistem pemompaan dan distribusi air.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan diameter pipa hasil perhitungan ke bawah sehingga melanggar batas maksimum $h_f$.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan efek penuaan pipa terhadap kapasitas debit</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi seberapa besar debit turun ketika kekasaran dinding pipa meningkat akibat kerak atau korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan pendekatan Tipe II untuk mengestimasi penurunan debit akibat peningkatan $\varepsilon$.</p>
  <h4>Poin bahasan</h4><p>Peningkatan $\varepsilon$ pipa baja dari kondisi baru ($0{,}045\text{ mm}$) ke kondisi berkarat ($0{,}5$–$2{,}0\text{ mm}$); efek ganda berupa naiknya $f$ dan mengecilnya diameter efektif dalam $D$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{Q_{\text{lama}}}{Q_{\text{baru}}} \approx \sqrt{\frac{f_{\text{baru}}}{f_{\text{lama}}}}$ (jika $D$ dianggap tetap) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $f_{\text{baru}}$ dan $f_{\text{lama}}$ pada kondisi kekasaran masing-masing; (2) bandingkan kapasitas debit pada head yang sama; (3) laporkan persentase penurunan kinerja [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kekasaran pipa $D = 0{,}10\text{ m}$ meningkat $10$ kali lipat dari $0{,}045\text{ mm}$ ke $0{,}45\text{ mm}$ sehingga $f$ naik dari $0{,}01867$ ke sekitar $0{,}030$, pada head sama debit turun menjadi $\sqrt{0{,}01867/0{,}030} = 78{,}9\%$ dari semula (rugi kapasitas $21{,}1\%$). Latihan: bagaimana dampaknya jika kerak juga mempersempit diameter dalam dari $100\text{ mm}$ ke $90\text{ mm}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan laju kinetika kimia pertumbuhan kerak per tahun [S2].</p>
  <h4>Keterkaitan</h4><p>Memberi konteks praktis pemilihan faktor keamanan (<em>fouling allowance</em>) pada Tipe III.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $\varepsilon$ pipa baru untuk menghitung sistem air industri berumur $15$ tahun.</p>
  </details>
  <details>
  <summary><h3>E. Strategi komputasi spreadsheet untuk iterasi otomatis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alur kerja numerik sederhana untuk menyelesaikan Tipe II dan Tipe III secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun langkah iterasi berulang yang konvergen stabil untuk sistem perpipaan menggunakan skrip atau lembar kerja.</p>
  <h4>Poin bahasan</h4><p>Struktur tabel iterasi kolom $(k, f_k, V_k, Re_k, f_{k+1}, |\Delta f|)$; kriteria berhenti $< 10^{-5}$; keuntungan menggunakan Swamee-Jain sebagai fungsi pembaruan langsung [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Error relatif: $\epsilon_k = \frac{|f_{k+1} - f_k|}{f_{k+1}} &lt; 10^{-5}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah implementasi: (1) tetapkan sel parameter konstan $(L, D/Q, \varepsilon, \nu, h_f)$; (2) buat baris iterasi 1–5 memakai Swamee-Jain; (3) kunci hasil setelah $\epsilon_k &lt; 10^{-5}$ dan periksa batas validitas $Re$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan hanya 4 baris iterasi di lembar kerja, baik masalah Tipe II maupun Tipe III umumnya mencapai ketelitian 5 angka desimal dengan waktu kurang dari satu detik. Latihan: tuliskan pseudocode 6 baris untuk menyelesaikan masalah Tipe III dengan Python.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma pemecahan jaringan pipa loop besar Newton-Raphson [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum beralih ke kehilangan head minor pada sambungan dan katup (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan apakah $Re$ hasil iterasi tetap di atas $4000$ sebelum memakai Swamee-Jain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kehilangan Head Minor: Fitting, Katup, dan Transisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kehilangan energi lokal akibat perubahan geometri mendadak, belokan, katup, serta sambungan masuk/keluar.</p>
  <details>
  <summary><h3>A. Konsep koefisien rugi minor K_L dan panjang ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan kehilangan head komponen lokal sebagai kelipatan dari head kecepatan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $h_{L,\text{minor}}$ dengan metode koefisien $K_L$ dan mengonversinya menjadi panjang pipa ekuivalen $L_{\text{eq}}$.</p>
  <h4>Poin bahasan</h4><p>Definisi $h_{L,\text{minor}} = K_L V^2/(2g)$; alasan disipasi akibat separasi aliran dan pusaran turbulen; konsep $L_{\text{eq}} = K_L D / f$ untuk kemudahan penyatuan dalam Darcy-Weisbach [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{L,\text{minor}} = K_L \frac{V^2}{2g}$, $L_{\text{eq}} = \frac{K_L D}{f}$ ($\text{m}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi semua komponen lokal di antara titik 1 dan 2; (2) ambil nilai $K_L$ tiap komponen dari tabel katalog; (3) jumlahkan $\sum K_L$ untuk segmen berdiameter sama dan kalikan $V^2/(2g)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa $D = 0{,}10\text{ m}$ ($f = 0{,}01867$) dengan $V = 2{,}0\text{ m/s}$, satu belokan $90^\circ$ ($K_L = 0{,}9$) menyebabkan $h_L = 0{,}183\text{ m}$, yang setara dengan panjang pipa lurus ekuivalen $L_{\text{eq}} = 0{,}9 \times 0{,}10 / 0{,}01867 = 4{,}82\text{ m}$. Latihan: hitung $L_{\text{eq}}$ total bila ada 4 buah belokan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Nilai $K_L$ katalog adalah nilai tipikal rata-rata; untuk desain kritis gunakan data pabrikan katup (nilai $C_v$) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap wajib rugi mayor (Bab 7) dalam total kehilangan head Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyebut rugi minor selalu lebih kecil dari rugi mayor (pada pipa pendek banyak katup, rugi minor justru dominan).</p>
  </details>
  <details>
  <summary><h3>B. Rugi masuk (entrance) dan rugi keluar (exit) reservoir</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan drastis kehilangan energi antara tepi masuk tajam, masuk menonjol, dan masuk membulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai $K_L$ untuk berbagai geometri inlet pipa dan menjelaskan mengapa $K_{L,\text{exit}} = 1{,}0$ pada pelepasan terendam.</p>
  <h4>Poin bahasan</h4><p>Nilai khas masuk: menonjol/reentrant ($0{,}8$), tepi tajam rata dinding ($0{,}5$), sedikit membulat ($0{,}2$), sangat halus/bellmouth ($0{,}04$); nilai keluar terendam ($1{,}0$ untuk semua geometri karena seluruh energi kinetik terdisipasi di tangki) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{L,\text{in}} = K_{L,\text{in}} \frac{V^2}{2g}$, $h_{L,\text{out}} = 1{,}0 \frac{V^2}{2g}$ (terendam) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa geometri ujung masuk dari reservoir; (2) periksa apakah ujung keluar masuk ke bawah permukaan reservoir tenang; (3) jangan memasukkan $K_{L,\text{exit}} = 1{,}0$ jika ujung keluar menyembur bebas ke udara (karena $V_2^2/(2g)$ sudah ada di persamaan energi) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan $V = 2{,}0\text{ m/s}$ ($h_v = 0{,}2039\text{ m}$), mengubah ujung masuk tajam ($K_L = 0{,}5$, $h_L = 0{,}102\text{ m}$) menjadi bellmouth halus ($K_L = 0{,}04$, $h_L = 0{,}008\text{ m}$) memangkas kehilangan energi masuk sebesar $92\%$. Latihan: jelaskan mengapa memperhalus bentuk ujung keluar terendam tidak menurunkan $K_L = 1{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diffuser keluaran terendam yang memulihkan sebagian head kecepatan [S1].</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan hitung ganda energi kinetik pada keluar bebas vs terendam.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $K_{L,\text{exit}} = 1{,}0$ sekaligus suku $V_2^2/(2g)$ di ruas kanan pada aliran yang keluar menyembur bebas.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi mendadak (Borda-Carnot) dan kontraksi mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan head akibat perubahan diameter pipa secara tiba-tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $K_L$ ekspansi mendadak secara eksak memakai rumus Borda-Carnot dan menentukan kecepatan acuan yang benar.</p>
  <h4>Poin bahasan</h4><p>Penurunan konservasi momentum+energi untuk ekspansi mendadak $h_L = (V_1 - V_2)^2/(2g)$; bentuk $K_L = [1 - (D_1/D_2)^2]^2$ berbasis kecepatan pipa kecil $V_1$; rumus pendekatan kontraksi mendadak $K_L \approx 0{,}5[1 - (D_2/D_1)^2]$ berbasis pipa kecil $V_2$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{L,\text{eksp}} = \left(1 - \frac{D_1^2}{D_2^2}\right)^2 \frac{V_1^2}{2g}$, $K_{L,\text{kont}} \approx 0{,}42\left(1 - \frac{D_2^2}{D_1^2}\right)$ (basis $V_2$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan apakah transisi berupa pelebaran atau penyempitan; (2) pastikan selalu menggunakan kecepatan di pipa <em>lebih kecil</em> sebagai acuan $V^2/(2g)$; (3) hitung $h_L$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Air mengalir dari pipa $D_1 = 0{,}10\text{ m}$ ($V_1 = 4{,}0\text{ m/s}$) memasuki pipa $D_2 = 0{,}20\text{ m}$ ($V_2 = 1{,}0\text{ m/s}$) secara mendadak. Kehilangan head Borda-Carnot adalah $h_L = (4 - 1)^2 / 19{,}62 = 0{,}459\text{ m}$. Latihan: hitung $h_L$ bila arah aliran dibalik menjadi kontraksi mendadak dengan $V_2 = 4{,}0\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus diffuser kerucut bertahap memerlukan grafik sudut kerucut $\theta$ (umumnya optimum di $\theta \approx 7^\circ$–$10^\circ$) [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan kerugian di manifold atau penggabungan ukuran pipa berbeda.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $K_L$ ekspansi mendadak dengan head kecepatan pipa besar $V_2^2/(2g)$.</p>
  </details>
  <details>
  <summary><h3>D. Belokan pipa, sambungan T, dan koefisien rugi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan akibat perubahan arah aliran pada sistem perpipaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai $K_L$ yang sesuai untuk berbagai jenis belokan ($90^\circ$ pendek, panjang, miter) dan sambungan T.</p>
  <h4>Poin bahasan</h4><p>Perbandingan belokan berulir tajam ($K_L \approx 0{,}9$–$1{,}5$), belokan berflens jari-jari panjang ($K_L \approx 0{,}2$–$0{,}3$), belokan siku patah (<em>miter bend</em>, $K_L \approx 1{,}1$), serta perbedaan T aliran lurus ($0{,}2$–$0{,}4$) vs bercabang ($1{,}0$–$2{,}0$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{L,\text{fitting}} = \left(\sum K_{L,\text{fitting}}\right)\frac{V^2}{2g}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung jumlah setiap jenis fitting pada denah isometrik pipa; (2) cocokkan tipe sambungan (berulir vs flens); (3) kalikan jumlah masing-masing dengan $K_L$ lalu jumlahkan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sistem pipa memiliki 2 belokan $90^\circ$ berulir ($K_L = 0{,}9$ masing-masing), masuk tajam ($0{,}5$), katup sorong terbuka ($0{,}2$), dan keluar terendam ($1{,}0$), maka $\sum K_L = 3{,}5$. Pada $V = 2{,}0\text{ m/s}$, diperoleh $h_{L,\text{minor}} = 3{,}5 \times 0{,}2039 = 0{,}714\text{ m}$. Latihan: hitung penghematan head bila kedua belokan diganti jenis flens jari-jari panjang ($K_L = 0{,}2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan interaksi jarak dekat antar-dua belokan berturut-turut (<em>bend-to-bend interaction</em>) [S1].</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan dampak praktis pemilihan fitting pada kebutuhan daya pompa.</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu nilai $K_L$ yang sama untuk aliran lurus dan aliran belok $90^\circ$ pada sambungan T.</p>
  </details>
  <details>
  <summary><h3>E. Katup kontrol dan pengaruh derajat bukaan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kehilangan energi berbagai jenis katup industri saat terbuka penuh maupun sebagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis katup yang tepat untuk fungsi isolasi (<em>on/off</em>) versus pengaturan laju aliran (<em>throttling</em>).</p>
  <h4>Poin bahasan</h4><p>Nilai khas $K_L$ terbuka penuh: katup bola/ball valve ($0{,}05$), katup sorong/gate valve ($0{,}2$), katup kupu-kupu/butterfly ($0{,}3$–$0{,}6$), katup cek ayun/swing check ($2{,}0$), dan katup globe ($10{,}0$); lonjakan drastis $K_L$ saat bukaan ditutup sebagian [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh katup sorong: terbuka penuh ($0{,}2$), $3/4$ buka ($1{,}0$), $1/2$ buka ($5{,}6$), $1/4$ buka ($24{,}0$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) gunakan <em>gate</em> atau <em>ball valve</em> untuk isolasi terbuka/tutup agar rugi energi minimal; (2) gunakan <em>globe</em> atau <em>butterfly</em> untuk pengaturan aliran; (3) periksa apakah posisi katup selalu terbuka penuh saat menghitung daya pompa desain [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti katup sorong terbuka penuh ($K_L = 0{,}2$, $h_L = 0{,}041\text{ m}$) dengan katup globe ($K_L = 10{,}0$, $h_L = 2{,}039\text{ m}$) pada $V = 2{,}0\text{ m/s}$ meningkatkan rugi lokal hingga $50$ kali lipat. Latihan: hitung tambahan daya poros pompa ($\eta_p = 0{,}78$, $Q = 0{,}05\text{ m}^3/\text{s}$) akibat penggunaan katup globe tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koefisien kapasitas aliran $C_v$ katup pabrikan untuk pencegahan kavitasi katup [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum menyatukan rugi mayor dan minor di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup globe sebagai katup isolasi utama di jalur isap pompa sehingga memicu rugi energi besar dan risiko kavitasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Gabungan Rugi Mayor dan Minor pada Pipa Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan gesekan pipa lurus dan seluruh kehilangan lokal menjadi total kehilangan head sistem.</p>
  <details>
  <summary><h3>A. Penjumlahan total kehilangan head pada satu diameter</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan suku $f L/D$ dan $\sum K_L$ di bawah satu faktor head kecepatan $V^2/(2g)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total kehilangan head $h_L$ sebuah sistem perpipaan tunggal secara efisien.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi $(f L/D + \sum K_L) V^2/(2g)$ bila seluruh pipa berdiameter konstan; pembandingan kontribusi persen rugi mayor vs minor [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{L,\text{tot}} = \left(f\frac{L}{D} + \sum K_L\right)\frac{V^2}{2g}$ ($\text{m}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan diameter sama di sepanjang segmen; (2) hitung $f L/D$ dari Bab 8; (3) jumlahkan seluruh $K_L$ dari Bab 10; (4) kalikan jumlah keduanya dengan $V^2/(2g)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja ($D = 0{,}10\text{ m}$, $L = 100\text{ m}$, $f = 0{,}01867$, $V = 2{,}0\text{ m/s}$) memiliki $fL/D = 18{,}67$. Ditambah $\sum K_L = 3{,}5$, total koefisien adalah $22{,}17$ sehingga $h_{L,\text{tot}} = 4{,}520\text{ m}$ ($84{,}2\%$ mayor, $15{,}8\%$ minor). Latihan: hitung persen rugi minor jika panjang pipa dipendekkan menjadi $10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pipa tunggal tanpa perubahan diameter di tengah jalur [S1].</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 7 dan Bab 10 menjadi persamaan kerja utama sistem perpipaan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang pipa lurus ekuivalen $L_{\text{eq}}$ ganda (memasukkan $K_L$ sekaligus $L_{\text{eq}}$).</p>
  </details>
  <details>
  <summary><h3>B. Sistem pipa seri dengan beberapa ukuran diameter</h3></summary>
  <p><strong>Catatan:</strong> Menangani jalur seri di mana setiap segmen memiliki diameter, panjang, kekasaran, dan kecepatan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total rugi head pada sistem pipa seri berdiameter majemuk.</p>
  <h4>Poin bahasan</h4><p>Kontinuitas $Q = A_1 V_1 = A_2 V_2$ tetap sama di semua segmen seri; kehilangan head bersifat aditif ($h_{L,\text{tot}} = h_{L1} + h_{L2} + h_{L,\text{transisi}}$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{L,\text{tot}} = \sum_{i} \left(f_i\frac{L_i}{D_i} + \sum K_{L,i}\right)\frac{V_i^2}{2g}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $V_i$ dan $Re_i$ terpisah untuk tiap segmen diameter; (2) hitung $f_i$ dan rugi segmen $h_{L,i}$; (3) tambahkan rugi transisi ekspansi/kontraksi antar-segmen [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa seri membawa $Q = 0{,}01571\text{ m}^3/\text{s}$ melalui pipa A ($D_A = 0{,}10\text{ m}$, $V_A = 2{,}0\text{ m/s}$, $h_{L,A} = 3{,}805\text{ m}$) lalu ekspansi mendadak ke pipa B ($D_B = 0{,}20\text{ m}$, $V_B = 0{,}50\text{ m/s}$, $h_{L,\text{eksp}} = 0{,}115\text{ m}$), memberi total rugi di atas $3{,}920\text{ m}$ sebelum gesekan pipa B. Latihan: taksir kontribusi gesekan pipa B sepanjang $100\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup percabangan keluar di tengah jalur seri [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontinuitas seri (Buku 03 Bab 10A) dengan rugi ekspansi Borda-Carnot (Bab 10C).</p>
  <h4>Kesalahan umum</h4><p>Menghitung semua rugi minor menggunakan kecepatan rata-rata salah satu pipa saja.</p>
  </details>
  <details>
  <summary><h3>C. Konsep koefisien hambatan total sistem K_sys</h3></summary>
  <p><strong>Catatan:</strong> Menulis total rugi head sebagai fungsi kuadratik tunggal dari debit $h_L = R Q^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan kurva tahanan sistem dalam bentuk parabola $H_{\text{sys}}(Q) = \Delta z + R Q^2$.</p>
  <h4>Poin bahasan</h4><p>Pengubahan $V = Q/A$ ke dalam persamaan rugi head; pemisahan <em>static head</em> ($\Delta z$) dari <em>friction head</em> ($R Q^2$); konsep kurva sistem untuk pencocokan pompa [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_p = \Delta z + R Q^2$, dengan $R = \frac{8}{\pi^2 g D^4}\left(f\frac{L}{D} + \sum K_L\right)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung beda elevasi statis $\Delta z$; (2) hitung konstanta hambatan $R$ pada debit desain; (3) plot $h_p(Q) = \Delta z + R Q^2$ untuk berbagai nilai $Q$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah sistem membutuhkan head statis $\Delta z = 15{,}0\text{ m}$ dan pada $Q = 0{,}050\text{ m}^3/\text{s}$ mengalami $h_L = 10{,}0\text{ m}$, maka $R = 10{,}0 / 0{,}050^2 = 4000\text{ s}^2/\text{m}^5$ sehingga kurva sistemnya $H_{\text{sys}} = 15{,}0 + 4000 Q^2$. Latihan: hitung head yang dibutuhkan bila debit naik ke $0{,}060\text{ m}^3/\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Menganggap $f$ mendekati konstan pada rentang operasi sempit di sekitar titik desain [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk penentuan titik operasi pompa di Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Mengira peningkatan debit $20\%$ hanya menaikkan rugi gesekan sebesar $20\%$ (kenyataannya naik $44\%$).</p>
  </details>
  <details>
  <summary><h3>D. Analisis debit maksimum pada pipa gravitasi dua reservoir</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas aliran alami akibat beda elevasi tanpa bantuan pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan debit aliran gravitasi antar dua reservoir termasuk rugi mayor dan minor.</p>
  <h4>Poin bahasan</h4><p>Neraca energi antara permukaan kedua reservoir menyederhanakan persamaan menjadi $z_1 - z_2 = (f L/D + \sum K_L) V^2/(2g)$; penyelesaian iteratif Tipe II [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$V = \sqrt{\frac{2 g (z_1 - z_2)}{f(L/D) + \sum K_L}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan beda muka air $\Delta z = z_1 - z_2$; (2) tebak $f_0 = 0{,}02$; (3) hitung $V$ lalu $Re$; (4) perbarui $f$ dan ulangi hingga konvergen; (5) hitung $Q = V A$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Air mengalir gravitasi dari reservoir atas ke bawah dengan $\Delta z = 4{,}52\text{ m}$ melalui pipa $D = 0{,}10\text{ m}$, $L = 100\text{ m}$ ($f = 0{,}01867$, $\sum K_L = 3{,}5$), menghasilkan $V = 2{,}00\text{ m/s}$ dan $Q = 15{,}71\text{ L/s}$. Latihan: hitung $V$ bila katup sorong ditutup sebagian sehingga $\sum K_L$ naik ke $25{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Belum mempertimbangkan pipa yang menanjak melewati bukit di atas garis HGL (lihat Bab 5E) [S1].</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9B dengan tambahan suku rugi minor Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan rugi masuk dan keluar terendam ($\sum K_L \ge 1{,}5$) pada pipa gravitasi pendek.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi persentase penghematan daya melalui perubahan ukuran pipa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana sedikit pembesaran diameter pipa menurunkan biaya listrik pompa secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan daya poros tahunan ketika diameter pipa dinaikkan satu ukuran nominal.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tinggi $h_f \propto 1/D^5$; trade-off biaya investasi pipa (CAPEX) terhadap biaya listrik pompa (OPEX) selama umur operasi pabrik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \dot{W}_{\text{poros}} = \frac{\rho g Q (h_{f1} - h_{f2})}{\eta_p}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $h_{f1}$ dan $h_{f2}$ untuk dua pilihan ukuran pipa pada debit sama; (2) hitung selisih daya poros pompa; (3) kalikan jam operasi tahunan untuk memperoleh penghematan $\text{kWh/tahun}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Memperbesar pipa baja dari $D = 0{,}08\text{ m}$ ke $D = 0{,}10\text{ m}$ pada debit sama mengurangi rugi gesekan sekitar $65\%$; bila menghemat $3{,}0\text{ kW}$ selama $8000\text{ jam/tahun}$, penghematan energi mencapai $24\,000\text{ kWh/tahun}$. Latihan: taksir berapa persen $h_f$ turun bila pipa naik dari $0{,}10\text{ m}$ ke $0{,}15\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis nilai sekarang bersih (NPV) atau suku bunga pinjaman modal [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan perspektif optimasi rekayasa nyata sebelum masuk ke sistem pipa paralel (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter pipa sekecil mungkin hanya demi menekan harga beli pipa awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sistem Pipa Paralel dan Jaringan Loop Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembagian debit pada pipa bercabang paralel dan pengantar keseimbangan energi loop tertutup.</p>
  <details>
  <summary><h3>A. Hukum dasar sistem pipa paralel dua cabang</h3></summary>
  <p><strong>Catatan:</strong> Memahami kesamaan kehilangan head di setiap cabang paralel dan penjumlahan debit total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menyelesaikan pembagian debit $Q_1, Q_2$ pada dua pipa paralel.</p>
  <h4>Poin bahasan</h4><p>Analogi rangkaian listrik paralel: tegangan $\approx$ kehilangan head ($h_{L1} = h_{L2}$), arus $\approx$ debit ($Q_{\text{tot}} = Q_1 + Q_2$); rasio kecepatan bergantung pada $D, L, f$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\text{tot}} = Q_1 + Q_2$, $h_{L1} = h_{L2} = h_L$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) samakan persamaan $h_L$ kedua cabang untuk mencari rasio $V_1/V_2$ (atau $Q_1/Q_2$); (2) gunakan $Q_1 + Q_2 = Q_{\text{tot}}$ untuk menentukan masing-masing debit; (3) perbarui $f_1, f_2$ bila perlu [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua pipa paralel identik kecuali panjangnya ($L_2 = 4 L_1$, $f$ sama), maka $V_1/V_2 = \sqrt{L_2/L_1} = 2{,}0$, sehingga pipa pendek membawa $2/3$ debit total dan pipa panjang membawa $1/3$. Latihan: jika $Q_{\text{tot}} = 30\text{ L/s}$, berapa $Q_1$ dan $Q_2$?</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan efek rugi sambungan T di titik percabangan (bisa ditambahkan ke $K_L$ tiap cabang) [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontinuitas manifold (Buku 03 Bab 10C) dengan kesamaan head energi.</p>
  <h4>Kesalahan umum</h4><p>Membagi debit total sama rata $Q_1 = Q_2 = Q_{\text{tot}}/2$ padahal ukuran atau panjang kedua cabang berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Sistem paralel tiga cabang dan metode persentase</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan sistem paralel dengan tiga atau lebih jalur yang berbeda diameter dan kekasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung distribusi debit tiga pipa paralel dengan metode asumsi $h_L$ sementara.</p>
  <h4>Poin bahasan</h4><p>Strategi cerdas tanpa aljabar rumit: asumsikan nilai $h_L^*$ sembarang, hitung debit sementara $Q_i^*$, tentukan fraksi $Q_i^*/\sum Q_j^*$, lalu kalikan ke $Q_{\text{tot}}$ aktual [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_i \approx Q_{\text{tot}} \frac{Q_i^*}{\sum Q_j^*}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pilih $h_L^* = 10\text{ m}$ (atau nilai wajar); (2) selesaikan masing-masing cabang (Tipe II) untuk $Q_1^*, Q_2^*, Q_3^*$; (3) skalakan proporsinya ke $Q_{\text{tot}}$; (4) verifikasi kembali apakah $h_{L1} \approx h_{L2} \approx h_{L3}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Misal asumsi $h_L^* = 10\text{ m}$ memberi $Q_1^* = 20\text{ L/s}$, $Q_2^* = 15\text{ L/s}$, dan $Q_3^* = 5\text{ L/s}$ (jumlah $40\text{ L/s}$). Jika debit aktual $Q_{\text{tot}} = 60\text{ L/s}$, skalanya $1{,}5$ sehingga estimasi debit adalah $30$, $22{,}5$, dan $7{,}5\text{ L/s}$. Latihan: sebutkan mengapa metode ini akurat bila aliran berada di zona kasar penuh.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan satu putaran verifikasi jika faktor gesekan $f_i$ masih berubah kuat terhadap $Re$ [S2].</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan penyelesaian jaringan paralel tanpa harus membangun matriks non-linier.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai $h_L$ ketiga cabang alih-alih menyamakannya.</p>
  </details>
  <details>
  <summary><h3>C. Pipa bypass dan pengaturan katup penyeimbang</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan cabang paralel dengan katup untuk mengatur sebagian debit atau melindungi pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar rugi katup ($K_L$) yang dibutuhkan pada jalur bypass agar pembagian debit tepat.</p>
  <h4>Poin bahasan</h4><p>Fungsi jalur bypass pada penukar kalor dan chiller; prinsip penyeimbangan hidronik (<em>hydronic balancing</em>) dengan menyamakan tahanan tiap cabang [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$K_{L,\text{katup}} = \frac{2g h_L}{V_{\text{bypass}}^2} - f\frac{L}{D} - \sum K_{L,\text{lain}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan head loss cabang utama pada debit desain; (2) hitung rugi gesekan dasar cabang bypass pada debit targetnya; (3) selisihnya harus disumbangkan oleh bukaan katup penyeimbang [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika cabang utama memiliki $h_L = 4{,}0\text{ m}$, sementara pipa bypass pendek hanya kehilangan $1{,}0\text{ m}$ pada debit targetnya ($V = 2{,}0\text{ m/s}$, $h_v = 0{,}2039\text{ m}$), katup penyeimbang perlu menyediakan $3{,}0\text{ m}$ atau $K_{L,\text{katup}} = 14{,}71$. Latihan: apa yang terjadi pada cabang utama jika katup bypass dibuka penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika kontrol aktuator katup proporsional PID [S1].</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis Bab 12A pada sistem HVAC dan pendingin pabrik.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jalur bypass tanpa katup penyeimbang sehingga aliran menempuh jalur terpendek dan mematikan cabang jauh.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar jaringan pipa tertutup (metode Hardy Cross)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep keseimbangan simpul dan loop tertutup pada jaringan distribusi air kota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan koreksi debit loop Hardy Cross satu putaran pada satu loop pipa sederhana.</p>
  <h4>Poin bahasan</h4><p>Dua hukum jaringan (mirip Kirchhoff): $\sum Q = 0$ di setiap simpul dan $\sum h_L = 0$ mengelilingi setiap loop tertutup; konvensi tanda searah/berlawanan jarum jam [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta Q = -\frac{\sum R_i Q_i |Q_i|}{\sum 2 R_i |Q_i|}$ (untuk $h_L = R Q^2$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tebak distribusi debit awal yang memenuhi kontinuitas tiap simpul; (2) hitung $h_{L,i} = R_i Q_i |Q_i|$ bertanda di tiap pipa loop; (3) hitung koreksi $\Delta Q$ dan perbarui semua pipa dalam loop; (4) ulangi hingga $\Delta Q \approx 0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu loop berisi 2 pipa dengan $R_1 = 1000$, $R_2 = 4000\text{ s}^2/\text{m}^5$ dan tebakan awal $Q_1 = 0{,}02$, $Q_2 = -0{,}02\text{ m}^3/\text{s}$, diperoleh $\sum h_L = 0{,}4 - 1{,}6 = -1{,}2\text{ m}$ dan penyebut $2(20 + 80) = 200$, sehingga $\Delta Q = +0{,}006\text{ m}^3/\text{s}$. Latihan: hitung nilai $Q_1, Q_2$ terkoreksi setelah iterasi pertama.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar satu loop sederhana; simulasi multi-loop skala kota menggunakan perangkat lunak seperti EPANET [S4].</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi hukum pipa paralel Bab 12A ke jaringan distribusi kota.</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai tanda absolut $|Q_i|$ sehingga $h_L$ kehilangan arah tanda aliran saat $Q_i &lt; 0$.</p>
  </details>
  <details>
  <summary><h3>E. Masalah tiga reservoir (konsep dasar arah aliran)</h3></summary>
  <p><strong>Catatan:</strong> Memahami penentuan arah aliran di titik cabang T yang menghubungkan tiga reservoir berbeda elevasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah aliran pada reservoir tengah berdasarkan perbandingan head di titik simpul J.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>head piezometrik simpul</em> $H_J$; jika $H_J &gt; z_2$ maka air masuk ke reservoir 2, jika $H_J &lt; z_2$ maka air keluar dari reservoir 2; penutupan neraca massa di simpul J [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi simpul J: $\sum Q_{\text{in, J}} = \sum Q_{\text{out, J}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) uji kondisi batas dengan menganggap $H_J = z_2$ (debit cabang tengah nol); (2) bandingkan $Q_1$ masuk dan $Q_3$ keluar; (3) jika $Q_1 &gt; Q_3$, berarti $H_J &gt; z_2$ sehingga air mengisi reservoir 2; (4) sesuaikan $H_J$ hingga simpul seimbang [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk reservoir $z_1 = 100\text{ m}$, $z_2 = 80\text{ m}$, $z_3 = 60\text{ m}$, bila asumsi $H_J = 80\text{ m}$ memberi $Q_1 = 50\text{ L/s}$ dan $Q_3 = 40\text{ L/s}$, sisa $10\text{ L/s}$ berarti head simpul aktual lebih tinggi dari $80\text{ m}$ dan air mengalir mengisi reservoir tengah. Latihan: sebutkan arah aliran jika $Q_1 = 35\text{ L/s}$ dan $Q_3 = 45\text{ L/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyelesaikan sistem iteratif penuh tiga cabang nonlinear dengan software [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum beralih ke batasan fisik tekanan negatif dan pompa (Bab 13–14).</p>
  <h4>Kesalahan umum</h4><p>Menebak arah aliran reservoir tengah secara permanen tanpa menguji keseimbangan $H_J$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kavitasi, Tekanan Uap, dan Net Positive Suction Head (NPSH)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fenomena pembentukan dan keruntuhan gelembung uap serta kriteria pencegahan kavitasi pada sisi isap pompa.</p>
  <details>
  <summary><h3>A. Mekanisme kavitasi dan pengaruh suhu terhadap tekanan uap</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan cairan mendidih pada suhu kamar ketika tekanan statis lokal turun di bawah $p_v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahaya keruntuhan gelembung uap pada sudu impeler serta efek suhu cairan terhadap risiko kavitasi.</p>
  <h4>Poin bahasan</h4><p>Pembentukan gelembung di zona tekanan rendah (mata impeler atau puncak sifon), keruntuhan implosif di zona tekanan tinggi; kerusakan pitting logam, getaran, dan bising; kenaikan tajam $p_v$ air saat suhu naik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat bebas kavitasi: $p_{\text{min, abs}} &gt; p_v(T)$; untuk air: $p_v(20^\circ\text{C}) = 2{,}34\text{ kPa}$, $p_v(60^\circ\text{C}) = 19{,}94\text{ kPa}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan suhu kerja cairan; (2) ambil tekanan uap absolut $p_v(T)$ dari tabel termodinamika; (3) bandingkan tekanan statis terendah absolut terhadap $p_v$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Memompa air panas $60^\circ\text{C}$ memiliki risiko kavitasi jauh lebih besar dibanding air dingin $20^\circ\text{C}$ karena $p_v$ naik dari $2{,}34\text{ kPa}$ menjadi $19{,}94\text{ kPa}$ (kehilangan margin head sebesar $1{,}79\text{ m}$). Latihan: hitung beda kolom air antara $p_v(20^\circ\text{C})$ dan $p_v(80^\circ\text{C}) = 47{,}39\text{ kPa}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika mikroskopis persamaan Rayleigh-Plesset untuk jari-jari gelembung tunggal [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual perhitungan NPSH di Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengira air hanya bisa mendidih jika dipanaskan hingga $100^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>B. Definisi dan perhitungan NPSHa (available)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisa margin head absolut di atas tekanan uap yang tersedia di flens isap pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\text{NPSH}_a$ dari tata letak elevasi tangki isap, tekanan permukaan, dan rugi gesekan pipa isap.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{NPSH}_a$ dari persamaan energi antara muka air tangki dan sisi isap pompa; perbedaan konfigurasi hisap terangkat (<em>suction lift</em>, $-z_s$) versus terendam (<em>flooded suction</em>, $+z_s$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{NPSH}_a = \frac{p_{\text{perm, abs}} - p_v}{\rho g} \pm z_s - h_{L,\text{isap}}$ ($\text{m}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gunakan tekanan absolut permukaan tangki $p_{\text{perm, abs}}$ dan $p_v$; (2) beri tanda minus jika pompa berada di atas muka air, dan plus jika di bawah; (3) kurangkan seluruh rugi pipa isap $h_{L,\text{isap}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa air dingin ($20^\circ\text{C}$, $p_v = 2{,}34\text{ kPa}$) dipasang $z_s = 2{,}0\text{ m}$ di atas tangki terbuka ($p_{\text{atm}} = 101{,}325\text{ kPa}$) dengan rugi pipa isap $h_{L,\text{isap}} = 0{,}80\text{ m}$, menghasilkan $\text{NPSH}_a = 10{,}090 - 2{,}0 - 0{,}80 = 7{,}290\text{ m}$. Latihan: hitung $\text{NPSH}_a$ bila pompa diletakkan $2{,}0\text{ m}$ di bawah muka air (terendam).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup aliran fluida homogen satu fasa tanpa gas terlarut berlebih [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1D (tekanan absolut) dan Bab 11 (rugi pipa isap) menjadi kriteria keselamatan pompa.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rugi gesekan pipa tekan (<em>discharge</em>) ke dalam perhitungan $\text{NPSH}_a$.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan NPSHa terhadap NPSHr dan faktor keamanan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan desain sisi isap dengan membandingkan margin sistem terhadap kebutuhan pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah pompa aman dari kavitasi pada titik operasi tertentu.</p>
  <h4>Poin bahasan</h4><p>Pengertian $\text{NPSH}_r$ (<em>required</em>) dari kurva uji pabrikan; kriteria baku $\text{NPSH}_a \ge \text{NPSH}_r + \text{margin}$ (tipikal $+0{,}5$ hingga $+1{,}5\text{ m}$); pengaruh debit $Q$ besar terhadap lonjakan $\text{NPSH}_r$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat aman: $\text{NPSH}_a &gt; \text{NPSH}_r + \Delta h_{\text{aman}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) baca $\text{NPSH}_r$ pada kurva pompa sesuai debit operasi $Q$; (2) hitung $\text{NPSH}_a$ sistem; (3) periksa apakah margin positif cukup untuk fluktuasi muka air dan penuaan pipa [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\text{NPSH}_a = 7{,}290\text{ m}$ (Bab 13B), jika pompa membutuhkan $\text{NPSH}_r = 4{,}5\text{ m}$ pada debit desain, margin keamanannya adalah $2{,}790\text{ m}$ (aman). Namun jika pipa isap berkerak sehingga $h_{L,\text{isap}}$ melonjak ke $4{,}0\text{ m}$, $\text{NPSH}_a$ jatuh ke $4{,}09\text{ m} &lt; 4{,}5\text{ m}$ dan pompa mengalami kavitasi. Latihan: sebutkan batas ketinggian maksimum $z_s$ jika margin aman minimum $1{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai $\text{NPSH}_r$ pabrikan biasanya didefinisikan pada ambang penurunan head $3\%$ ($\text{NPSH}_3$) [S2].</p>
  <h4>Keterkaitan</h4><p>Diterapkan bersama kurva pompa pada Bab 14 untuk validasi lengkap instalasi pompa.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\text{NPSH}_a = \text{NPSH}_r$ tepat tanpa margin sudah menjamin nol kavitasi.</p>
  </details>
  <details>
  <summary><h3>D. Strategi desain rekayasa untuk mencegah kavitasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum langkah praktis meningkatkan $\text{NPSH}_a$ pada instalasi baru maupun perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih minimal empat tindakan perbaikan konkret untuk mengatasi kavitasi pada sistem pemompaan.</p>
  <h4>Poin bahasan</h4><p>Lima tindakan utama: (1) menurunkan posisi pompa / menaikkan muka air tangki; (2) memperbesar diameter pipa isap; (3) memperpendek pipa isap dan mengurangi belokan/katup; (4) mendinginkan cairan; (5) memberi tekanan pada tangki isap [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap penurunan $h_{L,\text{isap}}$ atau $z_s$ langsung meningkatkan $\text{NPSH}_a$ secara linier meter-per-meter [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist: (1) periksa apakah pipa isap menggunakan gate valve terbuka penuh (bukan globe valve); (2) hindari belokan $90^\circ$ tepat di mulut isap; (3) periksa apakah kecepatan pipa isap $\le 1{,}5$–$2{,}0\text{ m/s}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Memperbesar pipa isap dari $D = 0{,}08\text{ m}$ ke $D = 0{,}10\text{ m}$ menurunkan $h_{L,\text{isap}}$ sekitar $65\%$ sekaligus menaikkan $\text{NPSH}_a$ tanpa memindahkan fondasi beton pompa. Latihan: jelaskan mengapa mencekik katup di sisi <em>isap</em> pompa jauh lebih berbahaya dibanding mencekik katup di sisi <em>tekan</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penggunaan pompa pendorong (<em>booster</em>) khusus di dalam analisis ekonomi [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 10, Bab 11, dan Bab 13B ke praktik perpipaan industri.</p>
  <h4>Kesalahan umum</h4><p>Mencekik katup di saluran isap untuk mengurangi debit pompa yang justru memicu kavitasi parah.</p>
  </details>
  <details>
  <summary><h3>E. Kavitasi pada katup kontrol dan komponen penyempitan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa kavitasi juga dapat terjadi di dalam katup, Venturi, atau leher orifice.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali lokasi tekanan minimum di dalam <em>vena contracta</em> katup dan memahami indeks kavitasi $\sigma$.</p>
  <h4>Poin bahasan</h4><p>Lonjakan kecepatan di celah sempit katup yang menjatuhkan tekanan di bawah $p_v$; pemulihan tekanan di hilir katup memicu keruntuhan gelembung; definisi indeks kavitasi $\sigma$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma = \frac{p_2 - p_v}{p_1 - p_2}$ (indeks kavitasi katup) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi tekanan hulu $p_1$ dan hilir $p_2$ katup; (2) hitung indeks $\sigma$; (3) bandingkan dengan batas pabrikan atau gunakan penurunan tekanan bertahap (katup multi-stage) bila $\sigma$ terlalu kecil [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah katup air dingin ($p_v = 2{,}34\text{ kPa}$) menurunkan tekanan dari $p_1 = 500\text{ kPa abs}$ ke $p_2 = 120\text{ kPa abs}$, maka $\sigma = (120 - 2{,}34)/(500 - 120) = 0{,}31$ (rawan kavitasi berat pada banyak katup tunggal). Latihan: bagaimana nilai $\sigma$ berubah jika katup diganti dua katup seri?</p>
  <h4>Batas Cakupan</h4><p>Indeks kavitasi ambang batas ($\sigma_i$) bersifat spesifik terhadap geometri internal katup [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum membahas kurva pompa dan titik operasi sistem pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira kavitasi hanya mungkin terjadi pada pompa sentrifugal dan tidak pernah terjadi pada katup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kurva Kinerja Pompa dan Pencocokan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempertemukan kurva tahanan sistem perpipaan dengan kurva karakteristik pabrikan pompa sentrifugal.</p>
  <details>
  <summary><h3>A. Kurva karakteristik head-debit (H-Q) pompa sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Memahami hubungan antara kapasitas aliran $Q$, head pompa $H_p$, efisiensi, dan daya poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca titik head penutup (<em>shutoff</em>), debit maksimum, dan titik efisiensi terbaik (BEP) dari kurva pompa.</p>
  <h4>Poin bahasan</h4><p>Bentuk melengkung turun kurva $H_p(Q)$; kurva efisiensi $\eta_p(Q)$ berbentuk lonceng dengan puncak di BEP (<em>Best Efficiency Point</em>); kurva daya poros $\dot{W}(Q)$ dan kurva $\text{NPSH}_r(Q)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$H_p(Q) = H_0 - a Q^2$ (pendekatan parabola kurva pompa) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca kurva: (1) temukan debit $Q$ di sumbu horizontal; (2) tarik vertikal ke atas untuk membaca $H_p$, $\eta_p$, $\dot{W}$, dan $\text{NPSH}_r$; (3) usahakan titik operasi berada di kisaran $80$–$110\%$ debit BEP [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kurva pompa dimodelkan sebagai $H_p = 35 - 4000 Q^2$, head penutup ($Q = 0$) adalah $35{,}0\text{ m}$, dan pada $Q = 0{,}050\text{ m}^3/\text{s}$ pompa menghasilkan $H_p = 25{,}0\text{ m}$. Latihan: hitung debit maksimum teoritis pompa saat $H_p = 0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pompa rotodinamik sentrifugal, bukan pompa perpindahan positif (<em>positive displacement</em>) [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan titik tunggal pompa di Bab 6C menjadi karakteristik penuh.</p>
  <h4>Kesalahan umum</h4><p>Memilih pompa dengan kapasitas jauh melampaui BEP sehingga memicu getaran dan pemborosan listrik.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan titik operasi (matching pump and system)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan debit aktual dan head operasi dari perpotongan kurva pompa dan kurva sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung titik operasi secara analitis maupun grafis dari persamaan $H_p(Q) = H_{\text{sys}}(Q)$.</p>
  <h4>Poin bahasan</h4><p>Arti fisik perpotongan: head yang diberikan pompa tepat sama dengan head statis + rugi gesekan sistem; stabilitas titik kerja ketika kurva sistem memotong kurva pompa dari bawah ke atas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$H_p(Q) = \Delta z + R_{\text{sys}} Q^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) susun persamaan kurva sistem dari Bab 11C; (2) samakan dengan persamaan kurva pompa; (3) selesaikan untuk $Q_{\text{op}}$ lalu substitusikan kembali untuk mendapatkan $H_{\text{op}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kurva pompa $H_p = 35 - 4000 Q^2$ dan kurva sistem $H_{\text{sys}} = 15 + 4000 Q^2$ (Bab 11C), diperoleh $8000 Q^2 = 20 \implies Q_{\text{op}} = 0{,}050\text{ m}^3/\text{s}$ dan $H_{\text{op}} = 25{,}0\text{ m}$. Latihan: hitung titik operasi baru jika elevasi tangki atas naik menjadi $\Delta z = 23{,}0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Menganggap $R_{\text{sys}}$ konstan di sekitar rentang debit operasi [S1].</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 11C dan Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Membaca debit nominal katalog pabrikan seolah-olah selalu tercapai tanpa memeriksa hambatan pipa aktual.</p>
  </details>
  <details>
  <summary><h3>C. Hukum afinitas pompa dan pengaturan kecepatan (VFD)</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi perubahan $Q$, $H$, dan daya poros saat putaran pompa diubah dengan inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan ketiga hukum kesebangunan pompa saat kecepatan putar $N$ berubah.</p>
  <h4>Poin bahasan</h4><p>Perbandingan linier $Q \propto N$, kuadratik $H \propto N^2$, dan pangkat tiga $\dot{W} \propto N^3$; alasan mengapa pengaturan debit memakai VFD jauh lebih hemat energi dibanding mencekik katup [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{Q_2}{Q_1} = \frac{N_2}{N_1}$, $\frac{H_2}{H_1} = \left(\frac{N_2}{N_1}\right)^2$, $\frac{\dot{W}_2}{\dot{W}_1} = \left(\frac{N_2}{N_1}\right)^3$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan rasio kecepatan $N_2/N_1$; (2) hitung debit, head, dan daya baru dengan pangkat 1, 2, dan 3; (3) perhatikan bahwa pada sistem berhead statis tinggi, debit turun lebih cepat dari rasio linier [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan putaran pompa sebesar $20\%$ ($N_2/N_1 = 0{,}80$) dari $Q_1 = 0{,}050\text{ m}^3/\text{s}$, $H_1 = 25{,}0\text{ m}$, $\dot{W}_1 = 15{,}721\text{ kW}$ menghasilkan (pada kurva kesebangunan murni) $Q_2 = 0{,}040\text{ m}^3/\text{s}$, $H_2 = 16{,}0\text{ m}$, dan daya anjlok ke $0{,}8^3 = 0{,}512$ kali yakni $8{,}049\text{ kW}$ (hemat $48{,}8\%$!). Latihan: hitung perubahan daya jika kecepatan diturunkan $10\%$.</p>
  <h4>Batas Cakupan</h4><p>Hukum afinitas eksak berlaku untuk sistem rugi gesekan murni ($\Delta z = 0$); untuk sistem berhead statis wajib memotong ulang kurva [S2].</p>
  <h4>Keterkaitan</h4><p>Memberikan dasar kuantitatif efisiensi energi pabrik modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira menurunkan putaran pompa $20\%$ hanya menghemat daya listrik sebesar $20\%$.</p>
  </details>
  <details>
  <summary><h3>D. Pompa disusun seri dan paralel</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara menggabungkan dua pompa untuk menambah tekanan (seri) atau kapasitas debit (paralel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk kurva gabungan pompa seri dan paralel secara tepat.</p>
  <h4>Poin bahasan</h4><p>Pompa seri: jumlahkan head pada debit sama ($H_{\text{seri}} = H_1 + H_2$); pompa paralel: jumlahkan debit pada head sama ($Q_{\text{par}} = Q_1 + Q_2$); catatan bahwa dua pompa paralel tidak otomatis menggandakan debit di sistem nyata [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Seri: $(Q, H_1 + H_2)$; Paralel: $(Q_1 + Q_2, H)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) untuk seri, tambahkan ordinat $H$ untuk setiap $Q$; (2) untuk paralel, tambahkan absis $Q$ untuk setiap $H$; (3) potongkan kurva gabungan dengan kurva sistem untuk memperoleh debit aktual [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa identik $H_p = 35 - 4000 Q^2$ dipasang paralel pada sistem $H_{\text{sys}} = 15 + 4000 Q^2$. Kurva paralelnya adalah $H_p = 35 - 1000 Q^2$, yang memotong sistem di $5000 Q^2 = 20 \implies Q_{\text{op}} = 0{,}0632\text{ m}^3/\text{s}$ (naik $26{,}5\%$, bukan $100\%$!). Latihan: hitung titik operasi jika kedua pompa tersebut dipasang seri.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan bahaya aliran balik pada pompa paralel bila satu pompa mati (diperlukan katup cek) [S1].</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa pemahaman interaksi kurva sistem dan pompa sangat krusial.</p>
  <h4>Kesalahan umum</h4><p>Menghitung debit dua pompa paralel dengan langsung mengalikan debit satu pompa dengan angka 2.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi total dan estimasi biaya listrik tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan perbedaan efisiensi pompa dan metode kontrol aliran menjadi biaya operasional rupiah/dolar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung konsumsi energi tahunan dan membandingkan kontrol katup cekik versus VFD.</p>
  <h4>Poin bahasan</h4><p>Kombinasi $\eta_{\text{tot}} = \eta_p \eta_m \eta_{\text{VFD}}$; perhitungan energi tahunan $E = \dot{W}_{\text{listrik}} \times t_{\text{op}}$; analisis sederhana waktu balik modal (<em>payback</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{tahun}} = \frac{\rho g Q H_p}{1000\,\eta_p\,\eta_m} \times t_{\text{op}}$ ($\text{kWh/tahun}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung daya listrik aktual masuk motor; (2) kalikan jumlah jam operasi setahun; (3) kalikan tarif listrik per $\text{kWh}$ untuk membandingkan dua skenario operasi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa dengan daya poros $15{,}721\text{ kW}$ dan efisiensi motor $0{,}92$ menarik daya listrik $17{,}088\text{ kW}$. Jika beroperasi $4000\text{ jam/tahun}$, konsumsi tahunannya adalah $68\,352\text{ kWh/tahun}$. Latihan: hitung penghematan $\text{kWh/tahun}$ bila daya poros berkurang ke $8{,}049\text{ kW}$ pada efisiensi motor sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya perawatan bantalan, segel mekanis, atau tarif beban puncak listrik [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum beralih ke analisis saluran gas dan kompresibilitas dasar (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daya hidrolik $\rho g Q H$ langsung untuk menghitung tagihan listrik motor tanpa membagi efisiensi pompa dan motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Persamaan Energi pada Aliran Gas Berkecepatan Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan penerapan persamaan energi dan rugi gesekan pada sistem udara, ventilasi, dan blower berkecepatan rendah.</p>
  <details>
  <summary><h3>A. Batas validitas asumsi inkompresibel pada saluran udara</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perubahan tekanan dan suhu udara cukup kecil sehingga $\rho$ boleh dianggap tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah saluran udara HVAC atau dust collector boleh dihitung dengan Darcy-Weisbach cair.</p>
  <h4>Poin bahasan</h4><p>Kriteria $Ma &lt; 0{,}3$ dan perubahan tekanan $\Delta p / p_1 &lt; 10\%$; penyederhanaan suku elevasi $\rho g \Delta z$ yang biasanya dapat diabaikan untuk gas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta p_f = f \frac{L}{D_h} \frac{\rho V^2}{2}$ ($\text{Pa}$), syarat $\frac{\Delta p}{p_1} \ll 1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung densitas udara $\rho = p/(RT)$; (2) periksa $Ma &lt; 0{,}3$; (3) hitung rugi tekanan dalam pascal dan pastikan $\Delta p/p_1 &lt; 10\%$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Udara ($\rho = 1{,}2\text{ kg/m}^3$) dalam ducting $D_h = 0{,}3077\text{ m}$ dengan $V = 10\text{ m/s}$ ($Ma = 0{,}029$) mengalami tekanan dinamis hanya $60\text{ Pa}$ ($0{,}06\%$ dari $101{,}3\text{ kPa}$), sehingga asumsi inkompresibel sangat akurat. Suku elevasi untuk naik $z = 10\text{ m}$ hanya $117{,}7\text{ Pa}$ (sering diabaikan). Latihan: pada kecepatan udara berapa $Ma$ tepat mencapai $0{,}3$ pada $20^\circ\text{C}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aliran gas bertekanan tinggi jarak jauh (pipa transmisi gas alam kompresibel) [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas Mach (Buku 03 Bab 2E) dengan persamaan Darcy-Weisbach (Bab 7A).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan tinggi kolom air untuk membandingkan tekanan udara tanpa mengonversi faktor densitas.</p>
  </details>
  <details>
  <summary><h3>B. Rugi tekanan pada ducting persegi dan transisi HVAC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan tekanan pada saluran udara persegi menggunakan diameter hidrolik dan koefisien lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tekanan statis total yang dibutuhkan kipas (<em>fan</em>) untuk sistem ventilasi sederhana.</p>
  <h4>Poin bahasan</h4><p>Penggunaan diameter ekuivalen/hidrolik (Bab 7E), kekasaran baja galvanis ($\varepsilon \approx 0{,}15\text{ mm}$), dan faktor $K_L$ untuk belokan siku serta transisi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta p_{\text{fan}} = \left(f\frac{L}{D_h} + \sum K_L\right)\frac{\rho V^2}{2}$ ($\text{Pa}$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $V = Q/A$ dari luas ducting; (2) hitung $D_h = 4A/P_w$ dan $Re_h$; (3) cari $f$ via Swamee-Jain; (4) kalikan jumlah rugi mayor dan minor dengan $\frac{1}{2}\rho V^2$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Ducting galvanis $0{,}40\text{ m} \times 0{,}25\text{ m}$ ($D_h = 0{,}3077\text{ m}$) sepanjang $L = 30\text{ m}$ membawa udara ($V = 5{,}0\text{ m/s}$, $p_d = 15{,}0\text{ Pa}$). Jika $f = 0{,}020$ dan $\sum K_L = 2{,}5$, diperoleh $\Delta p = (1{,}95 + 2{,}5) \times 15{,}0 = 66{,}75\text{ Pa}$. Latihan: hitung daya hidrolik udara yang diperlukan kipas pada $Q = 0{,}50\text{ m}^3/\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup keseimbangan cabang diffuser majemuk (menggunakan metode equal friction ASHRAE) [S4].</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7E dan Bab 11A khusus pada fluida udara gedung.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kekasaran pipa baja halus ($\varepsilon = 0{,}045\text{ mm}$) untuk ducting pelat seng berflens.</p>
  </details>
  <details>
  <summary><h3>C. Daya kipas (fan/blower) dan kenaikan suhu kecil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya listrik penggerak blower berdasarkan kenaikan tekanan total $\Delta p$ dan debit udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya poros kipas dalam kilowatt dan membandingkannya terhadap efisiensi fan.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\dot{W}_{\text{poros}} = Q \Delta p / \eta_{\text{fan}}$; mengapa satuan pascal ($\text{N/m}^2$) dikali $\text{m}^3/\text{s}$ langsung menghasilkan watt ($\text{N}\cdot\text{m/s}$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{W}_{\text{fan}} = \frac{Q \Delta p_{\text{tot}}}{\eta_{\text{fan}}}$ ($\text{W}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan $\Delta p_{\text{tot}}$ dalam satuan pascal; (2) kalikan dengan debit $Q$ ($\text{m}^3/\text{s}$); (3) bagi dengan efisiensi fan $\eta_{\text{fan}}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Blower menyuplai $Q = 2{,}0\text{ m}^3/\text{s}$ dengan kenaikan tekanan total $\Delta p = 1500\text{ Pa}$ ($1{,}5\text{ kPa}$) dan efisiensi $\eta_{\text{fan}} = 0{,}75$, sehingga daya porosnya adalah $\dot{W} = 2{,}0 \times 1500 / 0{,}75 = 4000\text{ W} = 4{,}00\text{ kW}$. Latihan: hitung daya listrik jika efisiensi motor listrik $0{,}90$.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid jika $\Delta p$ kecil ($&lt; 10\text{ kPa}$) sehingga kompresi udara dapat diabaikan [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi padanan fluida gas bagi rumus daya pompa cairan Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $\Delta p$ dalam $\text{kPa}$ dan lupa mengubah hasil ke watt atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>D. Efek ketinggian lokasi (altitude) terhadap kinerja kipas</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa kipas adalah mesin volume konstan sehingga perubahan densitas udara mengubah $\Delta p$ dan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi tekanan yang dibangkitkan kipas di dataran tinggi terhadap nilai katalog permukaan laut.</p>
  <h4>Poin bahasan</h4><p>Udara di pegunungan memiliki $\rho$ lebih kecil; kipas menghasilkan debit volume $Q$ sama tetapi $\Delta p$ dan daya poros turun sebanding dengan rasio $\rho_{\text{lokal}}/\rho_{\text{laut}}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta p_2}{\Delta p_1} = \frac{\dot{W}_2}{\dot{W}_1} = \frac{\rho_2}{\rho_1}$ (pada $Q$ dan $N$ konstan) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ambil densitas udara lokasi (misal dari model ISA Buku 02); (2) kalikan nilai $\Delta p$ dan daya katalog permukaan laut dengan rasio $\rho_2/\rho_1$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Di ketinggian $3000\text{ m}$ ($\rho_2 \approx 0{,}909\text{ kg/m}^3$) dibanding permukaan laut ($\rho_1 = 1{,}225\text{ kg/m}^3$), blower $1500\text{ Pa}$ ($4{,}0\text{ kW}$) hanya membangkitkan $1113\text{ Pa}$ dengan daya poros turun ke $2{,}97\text{ kW}$ untuk debit volume sama. Latihan: mengapa laju aliran massa udara pendingin tetap turun?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup derating pendinginan motor listrik di udara tipis [S1].</p>
  <h4>Keterkaitan</h4><p>Menggabungkan model atmosfer ISA (Buku 02) dengan kinerja blower (Buku 04).</p>
  <h4>Kesalahan umum</h4><p>Mengira blower di pegunungan harus bekerja lebih berat menarik daya lebih tinggi untuk debit volume sama.</p>
  </details>
  <details>
  <summary><h3>E. Aliran cerobong asap (efek dorongan termal dan rugi gesekan)</h3></summary>
  <p><strong>Catatan:</strong> Memahami konsep <em>natural draft</em> pada cerobong industri akibat selisih densitas udara panas dan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beda tekanan dorong alami (<em>stack effect</em>) dan membandingkannya terhadap rugi gesekan cerobong.</p>
  <h4>Poin bahasan</h4><p>Dorongan termal $\Delta p_{\text{draft}} = (\rho_{\text{luar}} - \rho_{\text{gas}}) g H$; kesetimbangan saat dorongan alami tepat mengatasi rugi gesekan mayor dan minor cerobong [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta p_{\text{draft}} = (\rho_{\text{luar}} - \rho_{\text{gas}}) g H_{\text{cerobong}}$ ($\text{Pa}$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung densitas udara luar dan gas panas dari gas ideal; (2) kalikan selisihnya dengan $g H$; (3) samakan dengan rugi Darcy-Weisbach untuk menaksir kecepatan aliran alami [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Cerobong setinggi $H = 20\text{ m}$ berisi gas panas ($\rho_{\text{gas}} = 0{,}80\text{ kg/m}^3$) di udara luar ($\rho_{\text{luar}} = 1{,}20\text{ kg/m}^3$) menghasilkan dorongan alami $\Delta p = 0{,}40 \times 9{,}81 \times 20 = 78{,}48\text{ Pa}$. Latihan: berapa tinggi cerobong yang dibutuhkan agar dorongan mencapai $120\text{ Pa}$?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan pendinginan gas di sepanjang dinding cerobong [S4].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan aplikasi menarik persamaan energi pada gas kecepatan rendah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gas panas dapat naik tanpa selisih densitas terhadap udara di luar cerobong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Persamaan Energi dengan Perpindahan Kalor (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan batas antara neraca energi mekanik (fokus buku ini) dan hukum pertama termodinamika penuh.</p>
  <details>
  <summary><h3>A. Hubungan rugi head mekanik dengan perubahan energi internal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ke mana perginya energi mekanik yang 'hilang' akibat gesekan fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa energi mekanik yang terdisipasi berubah menjadi energi internal termal (kenaikan suhu kecil).</p>
  <h4>Poin bahasan</h4><p>Hukum pertama termodinamika tidak memusnahkan energi; suku irreversibilitas $h_L = (u_2 - u_1 - q)/g$; bukti bahwa pada air, $h_L$ yang besar hanya menaikkan suhu sangat kecil karena kalor jenis $c_p$ air tinggi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T_{\text{gesekan}} = \frac{g h_L}{c_p}$ ($\text{K}$ atau $^\circ\text{C}$) untuk cairan adiabatik [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung kehilangan head total $h_L$ ($\text{m}$); (2) kalikan $g$ untuk memperoleh energi terdisipasi ($\text{J/kg}$); (3) bagi dengan kalor jenis fluida $c_p$ ($\text{J/(kg}\cdot\text{K)}$) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa air dengan rugi gesekan $h_L = 100\text{ m}$ ($981\text{ J/kg}$) dan $c_p = 4184\text{ J/(kg}\cdot\text{K)}$, kenaikan suhu adiabatik air akibat gesekan hanyalah $\Delta T = 0{,}234^\circ\text{C}$. Latihan: hitung kenaikan suhu pada pipa minyak ($c_p = 2000\text{ J/(kg}\cdot\text{K)}$) untuk $h_L$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan entropi yang dibangkitkan $s_{\text{gen}}$ (dibahas di buku termodinamika) [S1].</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tuntas makna fisik kata 'kehilangan' pada judul Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan energi mekanik hilang musnah dari alam semesta akibat gesekan.</p>
  </details>
  <details>
  <summary><h3>B. Pompa tanpa aliran (dead-heading) dan pemanasan fluida</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya termal ketika pompa terus berjalan dengan katup keluar tertutup penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju kenaikan suhu air di dalam casing pompa saat beroperasi pada kondisi <em>dead-head</em>.</p>
  <h4>Poin bahasan</h4><p>Seluruh daya poros masuk pompa $\dot{W}_{\text{poros}}$ diubah menjadi kalor di dalam volume air kecil di dalam casing pompa; risiko air mendidih dan kerusakan segel mekanis dalam hitungan menit [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\mathrm{d}T}{\mathrm{d}t} = \frac{\dot{W}_{\text{poros}}}{m_{\text{air}} c_p}$ ($^\circ\text{C/s}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) perkirakan daya poros pompa saat $Q = 0$; (2) hitung massa air di dalam casing; (3) bagi daya dengan $m c_p$ untuk memperoleh laju pemanasan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pompa dengan daya <em>shutoff</em> $5{,}0\text{ kW}$ berputar pada katup tertutup berisi hanya $m = 10\text{ kg}$ air ($c_p = 4184\text{ J/(kg}\cdot\text{K)}$), suhu naik sebesar $0{,}120^\circ\text{C/s}$ ($7{,}17^\circ\text{C/menit}$). Air bersuhu awal $30^\circ\text{C}$ mencapai titik didih dalam kurang dari $10$ menit. Latihan: sebutkan perangkat pengaman untuk mencegah kondisi ini.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan pembuangan panas konveksi ke udara melalui casing logam pompa [S1].</p>
  <h4>Keterkaitan</h4><p>Aplikasi keselamatan operasional dari Bab 16A dan Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pompa sentrifugal berjalan lama melawan katup keluar tertutup penuh.</p>
  </details>
  <details>
  <summary><h3>C. Kapan persamaan energi mekanik tidak lagi cukup</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sistem aliran yang wajib diselesaikan dengan termodinamika fluida penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilah kasus yang cukup dengan Bernoulli diperluas versus yang wajib memakai entalpi $h$ dan kalor $\dot{Q}$.</p>
  <h4>Poin bahasan</h4><p>Perbandingan fluida inkompresibel isotermal (neraca mekanik) terhadap turbin uap, nosel jet kompresibel, dan penukar kalor mendidih (wajib hukum pertama termodinamika lengkap) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>SFEE: $\dot{Q} - \dot{W}_s = \dot{m}\left[(h_2 - h_1) + \frac{V_2^2 - V_1^2}{2} + g(z_2 - z_1)\right]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilahan: (1) periksa apakah fluida mengalami perubahan fase atau $\Delta T$ besar; (2) periksa $Ma &gt; 0{,}3$; (3) jika salah satu ya, gunakan entalpi $h$ (termodinamika), bukan persamaan head [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Uap panas lanjut memasuki turbin PLTU pada $500^\circ\text{C}$ dan $10\text{ MPa}$ serta keluar pada $0{,}01\text{ MPa}$ tidak bisa dimodelkan dengan $\rho g Q H$, melainkan wajib memakai selisih entalpi dari tabel uap. Latihan: klasifikasikan aliran pendingin air chiller dan aliran udara melewati kompresor rasio tekanan $8:1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tabel uap atau analisis siklus Rankine/Brayton [S2].</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan Buku 04 terhadap cabang termodinamika.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $h_f$ cair inkompresibel untuk menghitung ekspansi uap di dalam turbin.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan viskositas akibat kenaikan suhu sepanjang pipa</h3></summary>
  <p><strong>Catatan:</strong> Memahami kopling sederhana antara suhu fluida, viskositas $\mu$, bilangan Reynolds, dan faktor gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pemanasan minyak kental menurunkan kebutuhan daya pompa secara drastis.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas eksponensial viskositas minyak terhadap suhu; penurunan $\mu \to$ kenaikan $Re \to$ penurunan tajam $f = 64/Re$ pada aliran laminar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada laminar: $h_f \propto \mu$ (turun linier saat viskositas turun) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ambil $\mu$ pada suhu operasi awal dan suhu setelah dipanaskan; (2) hitung ulang $Re$ dan $f$ masing-masing; (3) bandingkan $h_f$ dan daya pompa [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa minyak laminar Bab 7B ($h_f = 1{,}442\text{ m}$ saat $\mu = 0{,}05\text{ Pa}\cdot\text{s}$), bila minyak dipanaskan sehingga $\mu$ turun ke $0{,}02\text{ Pa}\cdot\text{s}$, maka $Re$ naik ke $286{,}5$ dan rugi gesekan turun $60\%$ menjadi $0{,}577\text{ m}$. Latihan: sebutkan kerugian energi lain akibat pemanasan pipa panjang di udara dingin.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pembandingan pada dua suhu konstan terpisah [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat fluida (Buku 01) dengan rugi head laminar (Bab 7B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai viskositas suhu ruang untuk merancang pompa minyak bakar berat yang dipanaskan ke $80^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas asumsi termodinamika Buku 04</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peta batas penerapan persamaan energi mekanik sebelum masuk ke topik khusus aliran saluran dan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar 4 syarat agar persamaan head ($H_1 + h_p = H_2 + h_t + h_L$) valid penuh.</p>
  <h4>Poin bahasan</h4><p>Syarat: (1) tunak; (2) satu fasa homogen; (3) inkompresibel ($\rho \approx \text{konst}$); (4) tanpa reaksi kimia atau perpindahan kalor eksternal signifikan yang mengubah fasa/densitas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjauan validitas: $Ma &lt; 0{,}3$, $\Delta \rho / \rho &lt; 5\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist: verifikasi keempat syarat sebelum menggunakan prosedur di Bab 17–20 [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Air tawar dingin di jaringan kota memenuhi keempat syarat dengan ketelitian tinggi, sedangkan steam pipa boiler melanggar syarat (3) dan (4). Latihan: evaluasi kelayakan persamaan head untuk pipa air panas $85^\circ\text{C}$ bertekanan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perpindahan kalor konveksi paksa dalam pipa [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebagai pagar disiplin termodinamika.</p>
  <h4>Kesalahan umum</h4><p>Melupakan verifikasi perubahan fasa pada saluran cairan mudah menguap (LPG atau refrigeran).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengukuran Aliran lanjutan dan Kehilangan Energi Meteran</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperdalam analisis rugi tekanan permanen dan pemasangan praktis berbagai alat ukur debit.</p>
  <details>
  <summary><h3>A. Pemulihan tekanan permanen pada Venturi, nozzle, dan orifice</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan seberapa besar beda tekanan $\Delta p$ yang benar-benar hilang permanen versus yang pulih kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kehilangan head permanen meteran debit dari pembacaan $\Delta p$ dan persentase rugi khas.</p>
  <h4>Poin bahasan</h4><p>Pemulihan tekanan halus pada diffuser Venturi (rugi permanen hanya $\approx 10$–$15\%$ dari $\Delta p$); pemisahan tajam pada pelat orifice (rugi permanen $60$–$80\%$ dari $\Delta p$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta p_{\text{perm}} \approx \eta_{\text{loss}} \cdot \Delta p_{\text{meter}}$, dengan $\eta_{\text{loss}}$ sekitar $0{,}12$ (Venturi) vs $0{,}70$ (orifice $\beta = 0{,}5$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\Delta p_{\text{meter}}$ pada debit operasi; (2) kalikan dengan fraksi rugi permanen; (3) konversi ke daya listrik hilang $\dot{W} = Q \Delta p_{\text{perm}} / (\eta_p \eta_m)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada debit air $Q = 0{,}040\text{ m}^3/\text{s}$, Venturi ($\Delta p = 40\text{ kPa}$) membuang permanen $\approx 4{,}8\text{ kPa}$ ($0{,}19\text{ kW}$ hidrolik), sedangkan orifice ($\Delta p = 100\text{ kPa}$) membuang $\approx 70\text{ kPa}$ ($2{,}80\text{ kW}$ hidrolik!). Latihan: hitung selisih energi terbuang selama $8000\text{ jam/tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai persentase rugi bergantung pada rasio diameter $\beta = d/D$ (nilai tepat dibaca dari standar ISO 5167) [S1].</p>
  <h4>Keterkaitan</h4><p>Memperkaya perbandingan instrumen Bab 4B–4C dengan sudut pandang biaya energi.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh beda tekanan $\Delta p$ yang terbaca pada Venturi meter hilang permanen sebagai gesekan.</p>
  </details>
  <details>
  <summary><h3>B. Ketergantungan koefisien debit orifice pada bilangan Reynolds</h3></summary>
  <p><strong>Catatan:</strong> Memahami variasi kecil $C_d$ terhadap $\beta$ dan $Re$ serta perlunya kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pendekatan iteratif sederhana saat $C_d$ bergantung pada $Re_D$.</p>
  <h4>Poin bahasan</h4><p>Pada $Re_D$ sangat tinggi ($&gt; 10^5$) nilai $C_d$ mendekati konstan; pada $Re_D$ rendah nilai $C_d$ naik sebelum melandai; kebutuhan panjang pipa lurus hulu ($10$–$30D$) untuk mencegah pusaran [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = C_d(Re_D, \beta) A_0 \sqrt{\frac{2\Delta p}{\rho(1 - \beta^4)}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tebak $C_d = 0{,}61$; (2) hitung $Q$ dan $Re_D$; (3) perbarui $C_d$ dari grafik/tabel standar sesuai $(Re_D, \beta)$; (4) ulangi sekali bila perlu [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\beta = 0{,}50$, perubahan $C_d$ dari $0{,}615$ ke $0{,}602$ saat $Re_D$ naik dari $10^4$ ke $10^6$ hanya mengubah perhitungan debit sebesar $2{,}1\%$, namun tetap penting pada pengukuran fiskal minyak/gas. Latihan: jelaskan mengapa orifice tidak akurat bila dipasang $2D$ di hilir belokan $90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Reader-Harris/Gallagher penuh dari ISO 5167 tidak disajikan di sini [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4C bagi keperluan pembacaan debit presisi industri.</p>
  <h4>Kesalahan umum</h4><p>Memasang meteran beda tekanan terlalu dekat dengan katup kontrol.</p>
  </details>
  <details>
  <summary><h3>C. Rotameter dan flowmeter hambatan variabel</h3></summary>
  <p><strong>Catatan:</strong> Memahami prinsip kerja alat ukur debit pelampung vertikal dengan luas celah berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa skala rotameter bersifat hampir linier terhadap debit.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gaya berat pelampung, gaya apung Archimedes, dan gaya hambat alir di dalam tabung tirus vertikal; perbedaan luas anular yang naik saat pelampung naik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q \propto A_{\text{anular}}(y)\sqrt{\frac{2(\rho_f - \rho) g \mathcal{V}_f}{\rho A_f}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan tabung terpasang tegak lurus vertikal; (2) baca skala di tepi atas pelampung (sesuai panduan pabrikan); (3) terapkan koreksi densitas bila dipakai untuk fluida berbeda dari kalibrasi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Rotameter udara yang dikalibrasi pada tekanan atmosfer ($1\text{ atm}$) akan membaca terlalu rendah jika dipakai pada udara bertekanan $4\text{ atm}$ ($\rho$ naik 4 kali) sehingga debit massa aktual dua kali lipat pembacaan skala. Latihan: sebutkan satu keunggulan dan satu kelemahan rotameter dibanding Venturi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan penurunan koefisien drag $C_D$ pelampung untuk berbagai bentuk kerucut [S1].</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan alat ukur dari beda tekanan tetap (Venturi) ke luas berubah (rotameter).</p>
  <h4>Kesalahan umum</h4><p>Memasang rotameter miring atau horizontal sehingga pelampung bergesekan dengan dinding kaca.</p>
  </details>
  <details>
  <summary><h3>D. Weir (peluap) untuk saluran terbuka berdasar energi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pengukuran debit sungai dan parit menggunakan bendung segiempat dan segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung debit ideal dan aktual pada peluap segiempat tajam (rectangular weir).</p>
  <h4>Poin bahasan</h4><p>Penerapan Bernoulli pada lembaran air tipis setinggi $H$ di atas ambang bendung; integrasi kecepatan $\sqrt{2gh}$ dari $0$ hingga $H$; peran koefisien debit peluap $C_{dw} \approx 0{,}60$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\text{rect}} = \frac{2}{3} C_{dw} b \sqrt{2g}\, H^{3/2}$ ($\text{m}^3/\text{s}$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur tinggi muka air $H$ jauh di hulu ambang (minimal $4H$ agar tidak terpengaruh penurunan muka air <em>drawdown</em>); (2) pastikan lebar puncak $b$; (3) substitusikan ke rumus bersama $C_{dw}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Peluap segiempat lebar $b = 1{,}0\text{ m}$ dengan $H = 0{,}25\text{ m}$ dan $C_{dw} = 0{,}62$ melewatkan debit $Q = \frac{2}{3}(0{,}62)(1{,}0)(4{,}429)(0{,}125) = 0{,}229\text{ m}^3/\text{s}$ ($229\text{ L/s}$). Latihan: berapa kali lipat debit meningkat jika tinggi $H$ menjadi $0{,}50\text{ m}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup peluap terendam (submerged weir) atau koreksi kontraksi ujung samping [S4].</p>
  <h4>Keterkaitan</h4><p>Menerapkan integral Bernoulli saluran terbuka sebagai pasangan aliran pipa tertutup.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tinggi $H$ tepat di atas ambang bendung tempat air sudah menukik ke bawah.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan akurasi dan batas pemasangan flowmeter</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan pemilihan cepat alat ukur aliran berdasarkan rugi tekanan, biaya, dan fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan Pitot, Venturi, orifice, rotameter, dan weir untuk kasus instalasi spesifik.</p>
  <h4>Poin bahasan</h4><p>Tabel mental perbandingan: rentang $Re$, kehilangan head permanen, kemampuan menangani lumpur/partikulat, dan kebutuhan panjang pipa lurus [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator seleksi utama: $C_d$, $\Delta p_{\text{perm}}/\Delta p$, rentang ukur (<em>turndown ratio</em>) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi fluida (bersih/kotor, cair/gas, pipa/terbuka); (2) tetapkan batas kehilangan head yang diizinkan; (3) pilih instrumen yang paling sesuai [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengukur air pendingin pipa besar berdaya pompa tinggi dengan sedikit ruang anggaran operasional, Venturi mengungguli orifice meski biaya belinya lebih mahal karena rugi permanen jauh lebih kecil. Latihan: pilih alat ukur yang cocok untuk mengukur debit saluran irigasi terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup flowmeter elektronik modern (elektromagnetik, ultrasonik, Coriolis) [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum beralih ke analisis energi jet dan transisi dasar (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Memilih orifice tajam untuk fluida berlumpur yang mengikis sisi tajam dan mengubah nilai $C_d$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Efisiensi Diffuser, Nosel, dan Pemulihan Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengevaluasi bagaimana geometri pengubah kecepatan menjadi tekanan (diffuser) bekerja pada fluida nyata.</p>
  <details>
  <summary><h3>A. Efisiensi isentropik/hidrolik nosel dan koefisien kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa dekat kecepatan keluar aktual nosel dibanding prediksi Bernoulli ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien kecepatan $C_v$ dan efisiensi energi nosel dari rugi head $h_L$.</p>
  <h4>Poin bahasan</h4><p>Definisi $C_v = V_{\text{act}}/V_{\text{ideal}}$; hubungan rugi head nosel $h_L = (1/C_v^2 - 1) V_{\text{act}}^2/(2g)$; alasan nosel konvergen jarang mengalami separasi aliran [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$C_v = \frac{V_{\text{act}}}{V_{\text{ideal}}}$, $\eta_{\text{nosel}} = \frac{V_{\text{act}}^2}{V_{\text{ideal}}^2} = C_v^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung kecepatan ideal dari Bernoulli; (2) ukur kecepatan aktual (atau gunakan $C_v$); (3) hitung efisiensi energi sebagai $C_v^2$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Nosel pemadam kebakaran dengan $C_v = 0{,}97$ menghasilkan kecepatan aktual $97\%$ dari ideal dan efisiensi energi kinetik $\eta = 0{,}97^2 = 94{,}1\%$ (hanya $5{,}9\%$ head yang hilang menjadi gesekan di nosel). Latihan: hitung $h_L$ bila $V_{\text{ideal}} = 20\text{ m/s}$ dan $C_v = 0{,}95$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup nosel cairan inkompresibel subsonik [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4A dengan analisis kehilangan energi internal komponen.</p>
  <h4>Kesalahan umum</h4><p>Menyebut efisiensi energi nosel sama dengan $C_v$ (bukan $C_v^2$).</p>
  </details>
  <details>
  <summary><h3>B. Koefisien pemulihan tekanan diffuser</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keberhasilan diffuser mengubah energi kinetik kembali menjadi tekanan statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien pemulihan tekanan aktual $C_{p,\text{act}}$ dan ideal $C_{p,\text{ideal}}$ pada diffuser.</p>
  <h4>Poin bahasan</h4><p>Definisi $C_p = (p_2 - p_1)/(\frac{1}{2}\rho V_1^2)$; perbandingan terhadap ideal $C_{p,\text{ideal}} = 1 - (A_1/A_2)^2$; pengaruh gradien tekanan balik (<em>adverse pressure gradient</em>) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{p,\text{ideal}} = 1 - \left(\frac{A_1}{A_2}\right)^2$, $C_{p,\text{act}} = \frac{p_2 - p_1}{\frac{1}{2}\rho V_1^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung rasio luas $AR = A_2/A_1$; (2) hitung $C_{p,\text{ideal}}$; (3) gunakan efisiensi diffuser $\eta_D = C_{p,\text{act}}/C_{p,\text{ideal}}$ untuk memperkirakan kenaikan tekanan aktual [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah diffuser memperluas penampang pipa dua kali ($D_2 = 2 D_1$, $A_2/A_1 = 4$), memberi $C_{p,\text{ideal}} = 1 - 1/16 = 0{,}9375$. Bila efisiensi diffuser $\eta_D = 0{,}75$, pemulihan tekanan aktual adalah $C_{p,\text{act}} = 0{,}703$ ($70{,}3\%$ head kecepatan masuk pulih menjadi tekanan). Latihan: bandingkan nilai itu dengan ekspansi mendadak Borda-Carnot.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup peta stabilitas separasi stall Kline untuk diffuser 2D [S1].</p>
  <h4>Keterkaitan</h4><p>Berlawanan arah dengan Bab 10C (ekspansi mendadak) untuk menunjukkan manfaat pelebaran bertahap.</p>
  <h4>Kesalahan umum</h4><p>Memperlebar sudut diffuser terlalu curam ($&gt; 20^\circ$) sehingga memicu separasi aliran besar.</p>
  </details>
  <details>
  <summary><h3>C. Sudut optimum diffuser kerucut dan trade-off panjang</h3></summary>
  <p><strong>Catatan:</strong> Memahami kompromi antara rugi gesekan dinding (sudut terlalu kecil) dan rugi separasi (sudut terlalu besar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih sudut kerucut total optimum diffuser untuk efisiensi pemulihan tekanan maksimum.</p>
  <h4>Poin bahasan</h4><p>Dua penyebab rugi: pada $2\theta &lt; 5^\circ$ pipa terlalu panjang sehingga gesekan mayor besar; pada $2\theta &gt; 15^\circ$ terjadi separasi dan pusaran; optimum praktis di $2\theta \approx 6^\circ$–$8^\circ$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan panjang: $L = \frac{D_2 - D_1}{2\tan\theta}$ (dengan $\theta$ setengah sudut kerucut) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan rasio diameter $D_1$ ke $D_2$; (2) pilih sudut total $2\theta \approx 7^\circ$ ($\theta = 3{,}5^\circ$); (3) hitung panjang $L$ yang diperlukan dan periksa ketersediaan ruang [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memperbesar pipa dari $D_1 = 0{,}10\text{ m}$ ke $D_2 = 0{,}20\text{ m}$ dengan sudut total optimum $2\theta = 7^\circ$ ($\tan 3{,}5^\circ = 0{,}0612$), panjang diffuser yang dibutuhkan adalah $L = 0{,}10 / (2 \times 0{,}0612) = 0{,}817\text{ m}$. Latihan: hitung panjang jika dipakai sudut $2\theta = 14^\circ$ dan jelaskan risikonya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain baling-baling pengarah (<em>splitter vanes</em>) pada diffuser pendek [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 18B untuk desain fisik diffuser.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara sudut total $2\theta$ dan setengah sudut $\theta$ saat menghitung panjang $L$.</p>
  </details>
  <details>
  <summary><h3>D. Belokan bertingkat dan guide vane pengurang rugi</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana sudu pengarah memangkas rugi minor pada belokan pipa/ducting berjari-jari sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan penghematan head ketika belokan siku patah dilengkapi <em>turning vanes</em>.</p>
  <h4>Poin bahasan</h4><p>Aliran sekunder dan separasi pada sudut dalam belokan tajam ($K_L \approx 1{,}1$); penggunaan turning vanes menurunkan $K_L$ drastis ke sekitar $0{,}20$ pada saluran udara HVAC [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta h_L = (K_{L,\text{tanpa}} - K_{L,\text{dengan}})\frac{V^2}{2g}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi belokan tajam tanpa ruang untuk jari-jari besar; (2) bandingkan $K_L$ dengan dan tanpa vane; (3) hitung penghematan tekanan/daya untuk menentukan kelayakan pemasangan vane [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran udara berkecepatan $V = 10\text{ m/s}$ ($p_d = 60\text{ Pa}$), memasang turning vanes pada belokan siku menurunkan $K_L$ dari $1{,}10$ ke $0{,}20$, menghemat $54\text{ Pa}$ per belokan. Jika ada 5 belokan serupa pada $Q = 2{,}0\text{ m}^3/\text{s}$, daya hidrolik terhemat adalah $0{,}54\text{ kW}$. Latihan: sebutkan potensi masalah fouling bila vane dipasang pada aliran udara berdebu lengket.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau geometri standar ducting persegi panjang [S1].</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip pengendalian separasi Bab 18B–18C pada belokan ducting Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Memasang vane tanpa memperhatikan ruang perawatan atau risiko sumbatan serpihan padat.</p>
  </details>
  <details>
  <summary><h3>E. Rugi energi pada saringan (strainer) dan filter kotor</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan lonjakan kehilangan tekanan filter dari kondisi bersih ke kondisi jenuh untuk penjadwalan ganti filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan batas beda tekanan ($\Delta p_{\text{max}}$) penggantian filter berbasis kurva sistem.</p>
  <h4>Poin bahasan</h4><p>Bentuk rugi head filter yang naik tajam saat pori tersumbat partikel; pengaruhnya menggeser titik operasi pompa/kipas ke debit lebih rendah [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta p_{\text{filter}}(t) = R_f(t) Q^2$ (atau linier pada aliran sangat lambat/laminar media filter) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur $\Delta p$ awal saat filter bersih; (2) tetapkan ambang ganti (misal $2$–$3\times$ nilai bersih atau batas daya motor); (3) periksa apakah pompa tetap di atas debit minimum saat filter kotor [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika filter isap bersih memiliki $\Delta p = 5\text{ kPa}$ ($0{,}51\text{ m}$) dan saat kotor naik ke $35\text{ kPa}$ ($3{,}57\text{ m}$), margin $\text{NPSH}_a$ pompa ikut anjlok sebesar $3{,}06\text{ m}$ dan dapat langsung memicu kavitasi. Latihan: mengapa filter selalu wajib dipantau dengan pengukur beda tekanan (<em>differential pressure gauge</em>)?</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kurva kejenuhan massa debu media filter HEPA secara spesifik [S4].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dengan integrasi antara perawatan komponen dan keselamatan NPSH (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Merancang pompa hanya berdasarkan kondisi filter bersih tanpa menyisakan margin untuk filter kotor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Audit Energi dan Diagnostik Masalah Sistem Perpipaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan diagnostik sistematis untuk mendeteksi pemborosan energi dan anomali di lapangan.</p>
  <details>
  <summary><h3>A. Pengukuran lapangan tekanan dan estimasi head pompa aktual</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kinerja pompa terpasang terhadap kurva pabrikan menggunakan dua pengukur tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $H_{p,\text{aktual}}$ dari pembacaan manometer isap dan tekan lengkap dengan koreksi elevasi dan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Pemasangan gauge pada flens isap dan tekan; koreksi beda elevasi antara kedua gauge ($z_2 - z_1$); koreksi beda head kecepatan bila diameter pipa isap dan tekan berbeda [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$H_{p,\text{act}} = \frac{p_2 - p_1}{\rho g} + \frac{V_2^2 - V_1^2}{2g} + (z_2 - z_1)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) baca $p_1$ (isap, bisa vakum) dan $p_2$ (tekan); (2) hitung $V_1, V_2$ dari debit terukur dan diameter pipa masing-masing; (3) jumlahkan ketiga suku untuk memperoleh $H_{p,\text{act}}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa berdiameter isap $0{,}15\text{ m}$ dan tekan $0{,}10\text{ m}$ mengalirkan $Q = 0{,}01571\text{ m}^3/\text{s}$ ($V_1 = 0{,}889$, $V_2 = 2{,}00\text{ m/s}$). Jika $p_1 = -20\text{ kPa}$, $p_2 = 220\text{ kPa}$, dan $z_2 - z_1 = 0{,}40\text{ m}$, maka $H_{p,\text{act}} = 24{,}465 + 0{,}164 + 0{,}400 = 25{,}029\text{ m}$. Latihan: bandingkan hasil bila suku kecepatan dan elevasi diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan ketidakpastian kalibrasi jarum gauge Bourdon di lapangan [S1].</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan persamaan energi Bab 6A pada pengujian penerimaan pompa (<em>commissioning</em>).</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $p_2 - p_1$ dengan mengabaikan tanda minus pada tekanan vakum sisi isap.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi pemborosan energi akibat throttling katup</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besar daya listrik yang terbuang akibat pengendalian debit menggunakan pencekikan katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi terbuang (dalam $\text{kW}$) ketika tekanan diturunkan melewati katup kontrol.</p>
  <h4>Poin bahasan</h4><p>Pembandingan antara head yang sebenarnya dibutuhkan sistem versus head yang dihasilkan pompa sebelum katup cekik; perhitungan daya hilang $\Delta \dot{W} = Q \Delta p_{\text{katup}}/(\eta_p \eta_m)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{W}_{\text{terbuang}} = \frac{Q \Delta p_{\text{katup}}}{\eta_p \eta_m}$ ($\text{W}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur beda tekanan hulu-hilir katup kontrol saat operasi normal; (2) kalikan dengan debit $Q$; (3) bagi dengan efisiensi pompa dan motor untuk mengetahui penghematan potensial jika diganti VFD atau dipangkas diameter impelernya [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah katup kontrol mencekik aliran $Q = 0{,}050\text{ m}^3/\text{s}$ dengan penurunan tekanan $\Delta p = 80\text{ kPa}$ ($8{,}15\text{ m}$ head). Dengan $\eta_p = 0{,}78$ dan $\eta_m = 0{,}92$, daya listrik terbuang sia-sia mencapai $5{,}57\text{ kW}$ ($44\,560\text{ kWh/tahun}$ bila jalan terus). Latihan: hitung potensi penghematan bila $\Delta p$ katup dipangkas ke $15\text{ kPa}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung biaya investasi pemasangan VFD atau pemangkasan impeler (<em>impeller trimming</em>) [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10E (rugi katup) dan Bab 14C (VFD) dalam satu audit pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mencekik katup keluar tidak membebani tagihan listrik karena debit yang dipompa memang lebih kecil.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi sumbatan dan kebocoran melalui grafik HGL</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pembacaan tekanan beberapa titik di sepanjang pipa untuk melokalisasi sumbatan atau kebocoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tanda anomali sumbatan lokal (lonjakan turun vertikal HGL) dari kebocoran (perubahan kemiringan HGL).</p>
  <h4>Poin bahasan</h4><p>Pada sumbatan lokal, kemiringan $S_f$ di hulu dan hilir sama tetapi terjadi penurunan tajam di lokasi sumbatan; pada kebocoran besar, debit di hilir turun sehingga kemiringan $S_f$ melandai [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$S_f = \frac{\text{HGL}_A - \text{HGL}_B}{L_{AB}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) plot elevasi HGL dari beberapa manometer sepanjang pipa lurus; (2) hitung kemiringan $S_f$ tiap segmen; (3) segmen dengan penurunan tajam menandakan sumbatan/katup tertutup sebagian, sedangkan perubahan kemiringan drastis ke arah lebih datar menandakan kebocoran [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa seragam sepanjang $300\text{ m}$ terbagi 3 segmen ($100\text{ m}$ masing-masing). Jika kemiringan segmen 1 adalah $0{,}038\text{ m/m}$, segmen 2 melompat ke $0{,}120\text{ m/m}$, dan segmen 3 kembali $0{,}038\text{ m/m}$, maka terdapat hambatan/sumbatan lokal di segmen 2. Latihan: tafsirkan jika segmen 1 memiliki $S_f = 0{,}050$ dan segmen 2–3 turun menjadi $0{,}020$.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan minimal 3–4 titik pengukur tekanan agar anomali dapat terlokalisasi [S2].</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori EGL/HGL (Bab 5) sebagai alat diagnostik pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek tekanan di ujung pipa tanpa memeriksa tekanan antara untuk mencari lokasi hambatan.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi getaran dan suara sebagai indikator kavitasi/udara</h3></summary>
  <p><strong>Catatan:</strong> Membedakan gejala kavitasi, masuknya udara palsu, dan penyumbatan saringan di instalasi pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan gejala lapangan (suara kerikil, fluktuasi jarum tekanan) dengan penyebab hidroliknya.</p>
  <h4>Poin bahasan</h4><p>Kavitasi menghasilkan suara gemeretak seperti kerikil di dalam casing dan head turun tajam; udara terperangkap (<em>air entrainment</em>) menimbulkan suara mendesis, guncangan tidak teratur, dan kehilangan priming [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Gejala diagnostik utama: suara, fluktuasi $\Delta p$, arus motor, dan nilai $\text{NPSH}_a$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa tekanan isap saat pompa mulai bising; (2) cek apakah menutup sedikit katup tekan meredakan suara (tanda kavitasi akibat debit terlalu tinggi); (3) periksa kebocoran paking/sambungan ulir di zona vakum untuk mencegah udara masuk [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suara gemeretak mereda seketika saat katup keluar dicekik sedikit (menurunkan $Q$ sehingga $\text{NPSH}_r$ turun dan $h_{L,\text{isap}}$ turun), maka penyebab besar kemungkinannya adalah kavitasi pada sisi isap. Latihan: sebutkan perbedaan tindakan korektif bila penyebabnya adalah udara bocor dari paking flens isap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis spektrum getaran FFT untuk kerusakan bantalan atau ketidakseimbangan mekanis poros [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi teori kavitasi Bab 13 dengan panduan observasi praktis.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap bunyi keras di dalam pompa selalu disebabkan kerusakan bantalan bola.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa audit efisiensi hidrolik sistem pompa</h3></summary>
  <p><strong>Catatan:</strong> Merangkum protokol inspeksi terpadu agar evaluasi kinerja dapat diulang secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lembar kerja audit sistem pompa mencakup 5 parameter utama.</p>
  <h4>Poin bahasan</h4><p>Lima pilar audit: (1) kesesuaian titik operasi terhadap BEP; (2) cek margin $\text{NPSH}_a - \text{NPSH}_r$; (3) evaluasi rugi katup kontrol; (4) verifikasi kondisi pipa/kerak; (5) pengukuran efisiensi gabungan kW/Q [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator energi spesifik: $\text{SEC} = \frac{\dot{W}_{\text{listrik}}}{Q \cdot 3600}$ ($\text{kWh/m}^3$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) rekam data lapangan $p_1, p_2, Q, V, I$ motor; (2) hitung $H_{p,\text{act}}$, $\text{NPSH}_a$, dan SEC; (3) bandingkan dengan data <em>baseline</em> saat komisioning [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan daya listrik $17{,}088\text{ kW}$ dan debit $Q = 0{,}050\text{ m}^3/\text{s}$ ($180\text{ m}^3/\text{jam}$), energi spesifik pemompaan adalah $\text{SEC} = 17{,}088 / 180 = 0{,}0949\text{ kWh/m}^3$. Kenaikan SEC melebihi $15\%$ dari data awal menjadi pemicu inspeksi impeler atau kerak pipa. Latihan: hitung SEC jika efisiensi pompa turun dari $0{,}78$ ke $0{,}62$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar audit pompa penuh ISO 9906 Grade 1B/2B [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19 sebelum memasuki enam studi kasus terpadu di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi kinerja pompa hanya dari arus listrik motor tanpa mengukur debit aktual yang dipindahkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu Energi Fluida dan Perpipaan Industri</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh materi Buku 04 melalui enam studi kasus lengkap dari sumber hingga beban akhir.</p>
  <details>
  <summary><h3>A. Desain lengkap sistem pemompaan transfer antar-tangki</h3></summary>
  <p><strong>Catatan:</strong> Menghitung head pompa total, daya poros, daya listrik, dan margin NPSHa dalam satu alur desain utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang sistem transfer air lengkap dari reservoir bawah ke tangki atas dan memeriksa keamanannya dari kavitasi.</p>
  <h4>Poin bahasan</h4><p>Integrasi kontinuitas, Darcy-Weisbach (Swamee-Jain), rugi minor fitting/katup, daya pompa (Bab 6C), dan pemeriksaan $\text{NPSH}_a$ (Bab 13B) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_p = \Delta z + \left(f\frac{L}{D} + \sum K_L\right)\frac{V^2}{2g}$, $\dot{W}_p = \frac{\rho g Q h_p}{\eta_p}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan $Q$ dan pilih diameter awal $D$; (2) hitung $V$, $Re$, dan $f$; (3) hitung $h_{L,\text{mayor}}$ dan $h_{L,\text{minor}}$; (4) hitung $h_p$ dan $\dot{W}_p$; (5) periksa $\text{NPSH}_a$ di sisi isap [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mentransfer $Q = 0{,}050\text{ m}^3/\text{s}$ ($\Delta z = 15{,}0\text{ m}$) dengan total rugi pipa $h_L = 10{,}0\text{ m}$, dibutuhkan $h_p = 25{,}0\text{ m}$, daya hidrolik $12{,}262\text{ kW}$, dan daya poros $15{,}721\text{ kW}$ ($\eta_p = 0{,}78$). Dengan tinggi isap $z_s = 2{,}0\text{ m}$ dan $h_{L,\text{isap}} = 0{,}80\text{ m}$, $\text{NPSH}_a = 7{,}290\text{ m}$ (aman untuk $\text{NPSH}_r \le 5{,}5\text{ m}$). Latihan: hitung ulang daya listrik jika motor berefisiensi $0{,}92$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis tegangan termal pipa atau penyangga gempa [S1].</p>
  <h4>Keterkaitan</h4><p>Menyatukan hampir seluruh bab inti Buku 04 dalam satu proyek perancangan mini.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan verifikasi $\text{NPSH}_a$ setelah selesai menghitung daya pompa.</p>
  </details>
  <details>
  <summary><h3>B. Analisis pembangkit listrik tenaga mikrohidro (PLTMH)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya listrik bersih turbin dengan memperhitungkan gesekan pipa pesat (penstock).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung head bersih, rugi pipa pesat, daya poros turbin, dan efisiensi total pembangkit.</p>
  <h4>Poin bahasan</h4><p>Selisih elevasi kotor $\Delta z$, pengurangan rugi gesekan pipa pesat $h_L$ dan rugi minor intake/belokan, konversi head bersih $h_t = \Delta z - h_L$ menjadi daya poros turbin [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_t = \Delta z - h_L$, $\dot{W}_{\text{out}} = \eta_t \eta_{\text{gen}} \rho g Q h_t$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $V$ dan $Re$ di dalam pipa pesat; (2) hitung total rugi mayor dan minor $h_L$; (3) kurangkan dari beda tinggi kotor $\Delta z$ untuk memperoleh $h_t$; (4) hitung daya listrik bersih [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran mikrohidro mengalirkan $Q = 2{,}0\text{ m}^3/\text{s}$ dari beda tinggi kotor $44{,}0\text{ m}$ melalui pipa pesat dengan rugi total $h_L = 4{,}0\text{ m}$, memberi head bersih $h_t = 40{,}0\text{ m}$. Dengan efisiensi turbin $\eta_t = 0{,}88$, daya poros keluar adalah $690{,}62\text{ kW}$ (dan listrik $\approx 656{,}1\text{ kW}$ pada efisiensi generator $0{,}95$). Latihan: berapa daya ekstra yang didapat jika pipa diperbesar sehingga $h_L$ turun menjadi $1{,}5\text{ m}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan palu air akibat penutupan cepat katup jarum turbin [S1].</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 6D, Bab 7, dan Bab 11 dalam konteks energi terbarukan.</p>
  <h4>Kesalahan umum</h4><p>Menghitung potensi daya mikrohidro langsung dari tinggi kotor tanpa mengurangkan rugi pipa pesat.</p>
  </details>
  <details>
  <summary><h3>C. Pembandingan ekonomi pipa paralel versus satu pipa besar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kinerja hidrolik penambahan pipa pendamping baru terhadap penggantian pipa lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pengurangan head loss saat memasang pipa paralel tambahan di jalur padat.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>looping</em> pipa untuk meningkatkan kapasitas debit pada sistem eksisting tanpa membongkar pipa lama; evaluasi penurunan kecepatan dan kehilangan head [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada debit sama: $h_{L,\text{baru}} = h_{L,\text{lama}} (Q_1/Q_{\text{tot}})^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung tahanan pipa lama; (2) hitung pembagian debit antara pipa lama dan pipa paralel baru (Bab 12A); (3) hitung head loss baru dan selisih daya pompa yang dihemat [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah satu pipa paralel identik di samping pipa lama yang sama panjang membagi debit menjadi setengahnya ($0{,}5 Q$) di tiap pipa, sehingga kehilangan gesekan pada $Q_{\text{tot}}$ yang sama anjlok hingga hampir seperempatnya ($25\%$). Jika sebelumnya $h_L = 10{,}0\text{ m}$, kini turun ke $\approx 2{,}5\text{ m}$. Latihan: hitung penghematan daya poros pada $Q_{\text{tot}} = 0{,}050\text{ m}^3/\text{s}$ dan $\eta_p = 0{,}78$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup biaya penggalian tanah atau pembebasan lahan pipa baru [S2].</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 11E dan Bab 12A untuk proyek peningkatan kapasitas pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan pipa identik paralel hanya menurunkan rugi gesekan menjadi setengahnya.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi batas aman sifon pengurasan kolam skala besar</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan operasional sifon dengan menggabungkan kerugian gesekan pipa dan batas tekanan uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung debit aktual sifon dan memeriksa risiko terputusnya aliran akibat udara/uap di puncak.</p>
  <h4>Poin bahasan</h4><p>Dua persamaan berurutan: energi dari hulu ke hilir (menentukan $V$ aktual termasuk $h_L$), lalu energi dari hulu ke puncak sifon (menentukan $p_{\text{puncak, abs}}$ termasuk $h_{L,1\to c}$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$V = \sqrt{\frac{2g(z_1 - z_e)}{1 + fL/D + \sum K_L}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) selesaikan kecepatan aktual $V$ secara iteratif; (2) hitung rugi head segmen hulu hingga puncak $h_{L,1\to c}$; (3) evaluasi $p_{\text{puncak, abs}}$ dan bandingkan terhadap $p_v + \text{margin}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sifon Bab 4D ($z_c = 2{,}5\text{ m}$, $z_e = -1{,}5\text{ m}$), bila tanpa gesekan $V = 5{,}425\text{ m/s}$ dan $p_{\text{puncak}} = 62{,}09\text{ kPa abs}$. Bila gesekan total memberi $fL/D + \sum K_L = 3{,}0$, maka $V$ turun menjadi $2{,}713\text{ m/s}$ ($h_v = 0{,}375\text{ m}$), dan bila rugi hingga puncak $h_{L,1\to c} = 0{,}56\text{ m}$, tekanan puncak justru naik ke $67{,}6\text{ kPa abs}$. Latihan: sebutkan dampak jika puncak pipa terletak lebih jauh ke sisi hilir.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelepasan gas terlarut perlahan yang menumpuk di puncak sifon pada operasi jangka panjang [S1].</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4D (sifon ideal), Bab 11 (rugi pipa), dan Bab 13A (batas kavitasi).</p>
  <h4>Kesalahan umum</h4><p>Mengira adanya gesekan pada pipa selalu menurunkan tekanan puncak sifon di setiap lokasi.</p>
  </details>
  <details>
  <summary><h3>E. Audit pengukuran Venturi dan verifikasi konsistensi EGL</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa keandalan bacaan flowmeter Venturi terhadap perhitungan rugi gesekan pipa induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi konsistensi antara debit Venturi dan penurunan tekanan dua gauge pada pipa lurus.</p>
  <h4>Poin bahasan</h4><p>Cross-check dua metode independen: debit $Q_V$ dari Venturi ($\Delta p_V$) dibandingkan terhadap debit estimasi $Q_{\text{DW}}$ dari penurunan tekanan pipa lurus ($\Delta p_{\text{pipa}}$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih validasi: $\delta = \frac{|Q_V - Q_{\text{DW}}|}{Q_V} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $Q_V$ memakai rumus Bab 4B; (2) masukkan $Q_V$ ke Darcy-Weisbach untuk memprediksi $\Delta p$ pipa lurus sepanjang $L$; (3) bandingkan dengan pembacaan gauge aktual di lapangan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Venturi ($D_1 = 0{,}15\text{ m}$, $D_2 = 0{,}075\text{ m}$, $C_d = 0{,}98$, $\Delta p = 40\text{ kPa}$) memberi $Q = 39{,}994\text{ L/s}$ ($V_1 = 2{,}26\text{ m/s}$). Jika diuji terhadap penurunan tekanan $100\text{ m}$ pipa lurus di hilir dan hasilnya berbeda jauh di atas $10\%$, periksa dugaan tersumbatnya selang tap Venturi atau kerak berlebih. Latihan: sebutkan dua penyebab potensial jika $\Delta p$ pipa lurus jauh lebih tinggi dari prediksi.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup cross-check cairan satu fasa tunak [S1].</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 4B (Venturi), Bab 9A (Tipe I), dan Bab 19C (diagnostik).</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai angka layar flowmeter tanpa memverifikasinya terhadap neraca tekanan sistem.</p>
  </details>
  <details>
  <summary><h3>F. Peta jalan menuju buku lanjutan dinamika fluida dan turbomesin</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh capaian Buku 04 dan menunjukkan kesinambungannya ke cabang rekayasa termofluida berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan keterkaitan persamaan energi Buku 04 dengan analisis momentum, lapisan batas, dan perancangan turbomesin.</p>
  <h4>Poin bahasan</h4><p>Sintesis empat buku pertama rumpun Mekanika Fluida (Buku 01 sifat fluida, Buku 02 hidrostatika, Buku 03 kinematika &amp; kontinuitas, Buku 04 energi &amp; rugi head); arah lanjutan ke neraca momentum (gaya tumpuan pipa), aliran kompresibel isentropik, dan turbomesin penuh [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan persamaan induk Buku 04: $H_1 + h_p = H_2 + h_t + \left(f\frac{L}{D} + \sum K_L\right)\frac{V^2}{2g}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist akhir: (1) pastikan mampu menghitung $h_f$ dengan Swamee-Jain; (2) pastikan mampu menentukan titik operasi pompa dan mengecek $\text{NPSH}_a$; (3) lanjutkan ke analisis gaya belokan pipa (momentum) di buku berikutnya [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah menguasai perhitungan daya pompa $15{,}721\text{ kW}$ dan tekanan pipa $233{,}125\text{ kPa}$ di Buku 04, langkah berikutnya pada buku dinamika momentum adalah menghitung gaya dorong baut jangkar (<em>thrust block</em>) pada belokan $90^\circ$ yang menahan air tersebut. Latihan: identifikasi tiga parameter dari Buku 04 yang menjadi input langsung dalam desain pipa pesat dan gaya jangkar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan momentum vektor atau hukum gas isentropik di subbab penutup ini [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 20 bab dan 101 subbab Buku 04 secara utuh dan siap produksi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perancangan sistem pipa sudah tuntas hanya dengan menghitung daya pompa tanpa analisis gaya tumpuan.</p>
  </details>
</details>

