<h1>Kromatografi Gas: Kolom dan Detektor</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> GC (kolom: kapiler, packing; fasa diam: polietilen glikol, polysiloxane; detektor: FID, TCD, ECD, MS); aplikasi (volatil: alkohol, pestisida, minyak atsiri); aplikasi forensik dan pangan. TIDAK membahas spektrometri massa detail (dibahas di Buku 03).</p>

<p><strong>Struktur Buku:</strong> 20 bab, 102 subbab (Bab 5 dan Bab 14 masing-masing 6 subbab; 18 bab lainnya masing-masing 5 subbab).</p>

<p><strong>Catatan Prasyarat:</strong> Pembaca disarankan menguasai dasar kimia analitik, kesetimbangan fasa, serta statistika kalibrasi linier sebelum memasuki optimasi pemisahan kromatografi gas.</p>

<details><summary><h2>Bab 1: Prinsip Dasar dan Besaran Termodinamika Kromatografi Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan fondasi kesetimbangan partisi uap-fasa diam yang mengendalikan pemisahan analit volatil dalam kromatografi gas.</p>
<details><summary><h3>A. Kesetimbangan partisi dan faktor retensi (k)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor retensi (k) dari waktu retensi total dan waktu mati gas pembawa.</p>
<h4>Poin bahasan</h4><ul><li>Distribusi dinamis molekul analit antara fase gas bergerak dan fasa diam</li><li>Peran waktu retensi tak tertahan (t_M) sebagai acuan kecepatan gas pembawa</li><li>Rentang faktor retensi ideal (k = 2 hingga 10) untuk pemisahan efisien</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor retensi $k$ adalah rasio waktu yang dihabiskan analit di fasa diam ($t_R' = t_R - t_M$) terhadap waktu di fase gerak ($t_M > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$k = \frac{t_R - t_M}{t_M} = K \frac{V_S}{V_M}$ ($t_M > 0, V_M > 0$). Ukur $t_M$ memakai metana pada FID atau udara pada TCD, lalu ukur $t_R$ analit pada suhu isotermal tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $t_M = 1{,}20$ menit dan $t_R = 6{,}00$ menit, maka $t_R' = 4{,}80$ menit dan $k = 4{,}80 / 1{,}20 = 4{,}00$ (berada di rentang ideal). Latihan: Hitung $t_R$ analit dengan $k = 6{,}5$ pada $t_M = 0{,}80$ menit.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada kondisi isotermal tanpa gradien tekanan ekstrem. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Faktor $k$ menjadi masukan langsung persamaan resolusi Bab 1.C dan Golay Bab 2.B.</p>
<h4>Kesalahan umum</h4><p>Memakai waktu retensi total $t_R$ langsung sebagai pengganti $t_R'$ saat membandingkan retensi antar-kolom.</p>
</details>
<details><summary><h3>B. Rasio fase (beta) dan konstanta distribusi (K)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio fase kolom kapiler dan mengaitkannya dengan faktor retensi melalui konstanta distribusi.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan diameter dalam kolom ($d_c$) dan tebal film fasa diam ($d_f$) terhadap rasio fase</li><li>Pengaruh suhu kolom terhadap konstanta distribusi termodinamika ($K$)</li><li>Konsekuensi rasio fase kecil bagi analit sangat volatil</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio fase $\beta = V_M / V_S$ adalah perbandingan volume fase gerak terhadap volume fasa diam. Pada kolom kapiler silinder berdinding tipis, $\beta \approx d_c / (4 d_f)$ ($d_f > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\beta = \frac{d_c}{4 d_f}$ dan $K = k \cdot \beta$ ($d_f > 0$). Pastikan $d_c$ dan $d_f$ disamakan satuannya (misal keduanya dalam $\mu$m) sebelum membagi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom $d_c = 0{,}25$ mm ($250\,\mu$m) dengan tebal film $d_f = 0{,}25\,\mu$m memberi $\beta = 250 / (4 \times 0{,}25) = 250$. Bila $k = 4{,}0$, maka $K = 4{,}0 \times 250 = 1.000$. Latihan: Hitung $\beta$ kolom $0{,}32$ mm berfilm $1{,}0\,\mu$m.</p>
<h4>Batas Cakupan</h4><p>Aproksimasi $\beta \approx d_c/(4 d_f)$ hanya akurat bila $d_f \ll d_c$. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Rasio fase dipakai dalam pemilihan geometri kolom kapiler di Bab 5.B.</p>
<h4>Kesalahan umum</h4><p>Lupa menyamakan satuan mm untuk $d_c$ dan $\mu$m untuk $d_f$ sehingga $\beta$ meleset seribu kali lipat.</p>
</details>
<details><summary><h3>C. Selektivitas (alfa) dan persamaan resolusi (Rs)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor pemisahan ($\alpha$) dan resolusi ($R_s$) untuk menilai kecukupan pemisahan pasangan puncak.</p>
<h4>Poin bahasan</h4><ul><li>Definisi selektivitas relatif antara puncak berdekatan ($\alpha > 1$)</li><li>Kriteria resolusi dasar ($R_s = 1{,}5$) untuk pemisahan garis dasar</li><li>Tiga pengungkit resolusi: efisiensi ($N$), selektivitas ($\alpha$), dan retensi ($k$)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selektivitas $\alpha = k_2 / k_1$ ($k_2 \ge k_1 > 0$). Resolusi $R_s$ mengukur jarak dua pusat puncak dibanding rata-rata lebar dasarnya ($w_{b1} + w_{b2} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$R_s = \frac{2(t_{R2} - t_{R1})}{w_{b1} + w_{b2}} = \frac{\sqrt{N}}{4}\left(\frac{\alpha - 1}{\alpha}\right)\left(\frac{k_2}{1 + k_2}\right)$ ($w_{b1} + w_{b2} > 0, \alpha > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua ester terelusi di $t_{R1} = 8{,}10$ menit ($w_{b1} = 0{,}20$ menit) dan $t_{R2} = 8{,}55$ menit ($w_{b2} = 0{,}25$ menit). Diperoleh $R_s = 2(0{,}45) / (0{,}20 + 0{,}25) = 2{,}00$ (terpisah melampaui garis dasar). Latihan: Berapa $R_s$ jika kedua lebar dasar meningkat dua kali lipat?</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk pasangan puncak simetris mendekati profil Gaussian. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Persamaan resolusi menjadi kriteria optimasi program suhu Bab 9.C.</p>
<h4>Kesalahan umum</h4><p>Memperpanjang kolom $4\times$ demi menaikkan $R_s$ padahal mengganti polaritas fasa diam ($\alpha$) jauh lebih cepat.</p>
</details>
<details><summary><h3>D. Efisiensi kolom: pelat teoretis (N) dan tinggi pelat (H)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung jumlah pelat teoretis ($N$) dan tinggi setara pelat teoretis ($H$/HETP) dari kromatogram.</p>
<h4>Poin bahasan</h4><ul><li>Pengukuran $N$ berbasis lebar dasar ($w_b$) dan lebar setengah tinggi ($w_{1/2}$)</li><li>Hubungan panjang kolom ($L$) terhadap tinggi pelat ($H = L/N$)</li><li>Pemantauan penurunan $N$ sebagai indikator degradasi kolom</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah pelat teoretis $N$ adalah ukuran kekompakan pita kromatografi tanpa dimensi; tinggi pelat $H = L / N$ ($N > 0$) menyatakan panjang kolom untuk satu tahap kesetimbangan.</p>
<h4>Rumus &amp; prosedur</h4><p>$N = 16\left(\frac{t_R}{w_b}\right)^2 = 5{,}545\left(\frac{t_R}{w_{1/2}}\right)^2$ ($w_b, w_{1/2} > 0$) dan $H = L/N$. Pastikan $t_R$ dan $w$ dalam satuan waktu identik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Puncak oktana pada kolom $L = 30$ m memiliki $t_R = 10{,}0$ menit dan $w_{1/2} = 0{,}080$ menit. Maka $N = 5{,}545 \times (10{,}0/0{,}080)^2 = 86.641$ pelat, dan $H = 30.000 / 86.641 = 0{,}346$ mm/pelat. Latihan: Hitung $N$ jika $w_b = 0{,}15$ menit pada $t_R = 10{,}0$ menit.</p>
<h4>Batas Cakupan</h4><p>Rumus ini hanya sah pada pemisahan isotermal, bukan program suhu. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Nilai $H$ langsung dikaji dalam kurva van Deemter–Golay di Bab 2.A–B.</p>
<h4>Kesalahan umum</h4><p>Menghitung $N$ dari puncak program suhu yang terkompresi sehingga memberi nilai efisiensi fiktif jutaan pelat.</p>
</details>
<details><summary><h3>E. Pengaruh suhu dan entalpi penguapan terhadap retensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi perubahan konstanta distribusi akibat perubahan suhu kolom memakai hubungan van 't Hoff.</p>
<h4>Poin bahasan</h4><ul><li>Kaitan eksponensial antara $K$ dan kebalikan suhu mutlak ($1/T$)</li><li>Makna fisik entalpi transfer analit dari fasa diam ke gas pembawa</li><li>Aturan praktis perubahan waktu retensi per kenaikan suhu 15–20 °C</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan van 't Hoff menyatakan $\ln k = -\frac{\Delta H^\circ}{R T} + \frac{\Delta S^\circ}{R} + \ln(V_S/V_M)$ dengan $T$ dalam Kelvin ($T > 0$) dan $R = 8{,}314$ J/(mol·K).</p>
<h4>Rumus &amp; prosedur</h4><p>$\ln\left(\frac{k_2}{k_1}\right) = -\frac{\Delta H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)$ ($T_1, T_2 > 0$). Catat bahwa untuk sorpsi eksotermik ($\Delta H^\circ < 0$), menaikkan $T$ menurunkan $k$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\Delta H^\circ = -40.000$ J/mol dan $k_1 = 8{,}0$ pada $T_1 = 400$ K, saat suhu naik ke $T_2 = 420$ K, $\ln(k_2/8{,}0) = -(-40.000/8{,}314)(1/420 - 1/400) = -0{,}573$, sehingga $k_2 = 8{,}0 e^{-0{,}573} = 4{,}51$. Latihan: Taksir $k$ bila suhu dinaikkan lagi ke $440$ K.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan $\Delta H^\circ$ konstan dalam rentang suhu sempit. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Landasan termodinamika ini mendasari teknik pemrograman suhu di Bab 9.A.</p>
<h4>Kesalahan umum</h4><p>Memasukkan suhu dalam derajat Celsius ke persamaan van 't Hoff alih-alih Kelvin.</p>
</details>
</details>

<details><summary><h2>Bab 2: Teori Laju Pemisahan dan Persamaan van Deemter–Golay</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pelebaran pita kromatografi dalam kolom kemas maupun kolom kapiler guna menentukan kecepatan gas pembawa optimal.</p>
<details><summary><h3>A. Persamaan van Deemter untuk kolom kemas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan tiga suku pelebaran pita (A, B, C) dan menghitung kecepatan optimal minimum pada kurva van Deemter.</p>
<h4>Poin bahasan</h4><ul><li>Suku $A$ (difusi pusaran) akibat perbedaan panjang jalur partikel kemasan</li><li>Suku $B/u$ (difusi longitudinal) yang dominan pada laju alir sangat lambat</li><li>Suku $C u$ (resistansi perpindahan massa) yang dominan pada laju alir cepat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan van Deemter memodelkan tinggi pelat $H$ sebagai fungsi kecepatan linear rata-rata gas pembawa $\bar{u}$ ($\bar{u} > 0$): $H = A + B/\bar{u} + C\bar{u}$.</p>
<h4>Rumus &amp; prosedur</h4><p>$\bar{u}_{\mathrm{opt}} = \sqrt{\frac{B}{C}}$ dan $H_{\mathrm{min}} = A + 2\sqrt{B C}$ ($B, C > 0$). Turunkan $dH/d\bar{u} = 0$ untuk memperoleh titik minimum kurva.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom kemas memiliki $A = 0{,}50$ mm, $B = 20$ mm²/s, dan $C = 0{,}050$ s. Maka $\bar{u}_{\mathrm{opt}} = \sqrt{20/0{,}050} = 20{,}0$ mm/s dan $H_{\mathrm{min}} = 0{,}50 + 2\sqrt{1{,}0} = 2{,}50$ mm. Latihan: Hitung $H$ jika dioperasikan di $\bar{u} = 40$ mm/s.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk kolom kemas berpenampang seragam dengan efek kompresibilitas moderat. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Bandingkan langsung dengan persamaan Golay untuk kolom kapiler pada Bab 2.B.</p>
<h4>Kesalahan umum</h4><p>Menganggap pengurangan kecepatan gas jauh di bawah $\bar{u}_{\mathrm{opt}}$ akan terus memperbaiki resolusi.</p>
</details>
<details><summary><h3>B. Persamaan Golay untuk kolom kapiler terbuka</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan persamaan Golay dari van Deemter dengan tiadanya suku difusi pusaran ($A = 0$).</p>
<h4>Poin bahasan</h4><ul><li>Ketiadaan partikel pengemas meniadakan suku $A$ pada kolom kapiler WCOT</li><li>Pemisahan suku perpindahan massa menjadi kontribusi fase gerak ($C_M$) dan fasa diam ($C_S$)</li><li>Dampak diameter dalam kecil ($d_c$) terhadap penurunan $H_{\mathrm{min}}$</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan Golay berbentuk $H = B/\bar{u} + (C_S + C_M)\bar{u}$ ($\bar{u} > 0$), di mana $C_M \propto d_c^2 / D_M$ dan $C_S \propto d_f^2 / D_S$.</p>
<h4>Rumus &amp; prosedur</h4><p>$\bar{u}_{\mathrm{opt}} = \sqrt{\frac{B}{C_S + C_M}}$ dan $H_{\mathrm{min}} = 2\sqrt{B(C_S + C_M)}$ ($B, C_S+C_M > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom kapiler dengan $B = 24$ mm²/s, $C_M = 0{,}0040$ s, dan $C_S = 0{,}0020$ s memberi $C = 0{,}0060$ s. Maka $\bar{u}_{\mathrm{opt}} = \sqrt{24/0{,}0060} = 63{,}2$ mm/s dan $H_{\mathrm{min}} = 2\sqrt{0{,}144} = 0{,}759$ mm. Latihan: Apa dampak menaikkan tebal film $d_f$ dua kali lipat pada suku $C_S$?</p>
<h4>Batas Cakupan</h4><p>Mengabaikan koreksi penurunan tekanan ekstrem kolom mikro-bore. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Implikasi $C_M$ dan $D_M$ menentukan pilihan helium vs hidrogen di Bab 3.A.</p>
<h4>Kesalahan umum</h4><p>Memakai suku $A$ non-nol saat menganalisis efisiensi kolom kapiler terbuka.</p>
</details>
<details><summary><h3>C. Faktor kompresibilitas gas (j) James–Martin</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor koreksi kompresibilitas gas ($j$) dari rasio tekanan masuk terhadap tekanan keluar kolom.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan sifat gas yang dapat dimampatkan dibanding cairan pada HPLC</li><li>Kenaikan kecepatan gas linear sepanjang kolom menuju ujung detektor</li><li>Penggunaan $j$ untuk memperoleh kecepatan linear rata-rata sebenarnya</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio tekanan masuk mutlak terhadap keluar mutlak ialah $P = P_i / P_o$ ($P_o > 0$). Faktor James–Martin $j$ mengoreksi rata-rata tekanan kolom.</p>
<h4>Rumus &amp; prosedur</h4><p>$j = \frac{3(P^2 - 1)}{2(P^3 - 1)}$ ($P > 1$), dan $\bar{u} = j \cdot u_o$, dengan $u_o$ kecepatan gas di ujung keluaran kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom beroperasi pada $P_i = 2{,}0$ atm mutlak dan $P_o = 1{,}0$ atm, sehingga $P = 2{,}0$. Diperoleh $j = 3(4 - 1) / [2(8 - 1)] = 9/14 = 0{,}643$. Jika $u_o = 50$ cm/s, maka $\bar{u} = 0{,}643 \times 50 = 32{,}1$ cm/s. Latihan: Hitung $j$ bila $P_i = 3{,}0$ atm dan $P_o = 1{,}0$ atm.</p>
<h4>Batas Cakupan</h4><p>Rumus klasik berlaku pada aliran laminar gas ideal isotermal. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Koreksi tekanan ini wajib saat menghitung waktu mati gas pada Bab 3.C.</p>
<h4>Kesalahan umum</h4><p>Memakai tekanan terukur (*gauge*) alih-alih tekanan mutlak (menambahkan tekanan atmosfer) saat menghitung $P$.</p>
</details>
<details><summary><h3>D. Faktor asimetri dan tailing puncak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor asimetri ($A_s$) dan *tailing factor* ($T$) untuk mendiagnosis situs aktif pada kolom atau liner.</p>
<h4>Poin bahasan</h4><ul><li>Pengukuran lebar kiri ($a$) dan kanan ($b$) pada 10% atau 5% tinggi puncak</li><li>Pemicu *tailing* (situs aktif silanol, liner kotor) dibanding *fronting* (kelebihan beban kolom)</li><li>Ambang penerimaan standar kromatografi ($0{,}8 \le A_s \le 1{,}5$)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor asimetri pada 10% tinggi puncak ialah $A_s = b / a$ ($a > 0$), sedangkan faktor tailing USP pada 5% tinggi puncak ialah $T = (a + b) / (2a)$ ($a > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$A_s = \frac{b}{a}$ (10% tinggi) dan $T = \frac{a + b}{2a}$ (5% tinggi), syarat $a > 0$. Nilai $1{,}0$ menandakan simetri sempurna.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada 10% tinggi puncak, bagian kiri pusat $a = 0{,}040$ menit dan kanan $b = 0{,}072$ menit. Maka $A_s = 0{,}072 / 0{,}040 = 1{,}80$ (*tailing* berlebih). Puncak memerlukan pemeriksaan liner atau pemangkasan ujung kolom. Latihan: Hitung $T$ bila di 5% tinggi puncak terukur $a = 0{,}050$ dan $b = 0{,}070$ menit.</p>
<h4>Batas Cakupan</h4><p>Evaluasi bentuk puncak mengasumsikan puncak tunggal tanpa ko-elusi. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Pemeriksaan tailing dipakai langsung dalam uji Grob Bab 8.D dan pemecahan masalah Bab 20.B.</p>
<h4>Kesalahan umum</h4><p>Menganggap *fronting* ($A_s < 0{,}8$) disebabkan oleh liner kotor, padahal pemicu utamanya ialah kelebihan kapasitas fasa diam.</p>
</details>
<details><summary><h3>E. Trade-off antara resolusi, kecepatan, dan kapasitas sampel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang strategi pemilihan kolom dengan menyeimbangkan diameter dalam, tebal film, dan kecepatan analisis.</p>
<h4>Poin bahasan</h4><ul><li>Kapasitas sampel meningkat seiring tebal film ($d_f$) dan diameter ($d_c$)</li><li>Kecepatan analisis (*Fast GC*) naik tajam saat memakai kolom sempit pendek ($0{,}10$–$0{,}18$ mm)</li><li>Dampak penurunan efisiensi bila kolom dibebani melebihi kapasitas</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu analisis sebanding dengan $(L / \bar{u})(1 + k_{\mathrm{akhir}})$ ($\bar{u} > 0$). Peningkatan laju alir di atas $\bar{u}_{\mathrm{opt}}$ memperpendek waktu dengan pengorbanan efisiensi kecil bila memakai hidrogen.</p>
<h4>Rumus &amp; prosedur</h4><p>$t_{\mathrm{akhir}} = \frac{L}{\bar{u}}(1 + k_{\mathrm{akhir}})$ ($\bar{u} > 0$). Bandingkan durasi kolom 30 m dan 15 m pada $k$ setara.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kolom $L = 30$ m dengan $\bar{u} = 30$ cm/s ($0{,}30$ m/s) dan $k_{\mathrm{akhir}} = 8$, waktu elusi adalah $(30 / 0{,}30) \times 9 = 900$ detik (15,0 menit). Mengganti ke kolom 15 m pada $\bar{u} = 50$ cm/s memangkas waktu menjadi $(15 / 0{,}50) \times 9 = 270$ detik (4,5 menit). Latihan: Mengapa kolom 0,10 mm tidak cocok untuk sampel minyak atsiri pekat tanpa rasio split besar?</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas kolom multi-dimensi GC×GC secara mendalam. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Pertimbangan kapasitas ini mendasari Bab 5.B dan aplikasi Fast GC pangan Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memakai kolom mikro-bore tipis untuk injeksi splitless pekat sehingga puncak melebar akibat *overloading*.</p>
</details>
</details>

<details><summary><h2>Bab 3: Gas Pembawa, Kendali Aliran, dan Kecepatan Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan sifat fisik gas pembawa inert (helium, hidrogen, nitrogen) serta tata cara pengukuran dan kendali aliran elektronik.</p>
<details><summary><h3>A. Perbandingan kurva van Deemter helium, hidrogen, dan nitrogen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih gas pembawa optimal berdasarkan kecepatan optimum, kemiringan cabang $C$, keamanan, dan biaya.</p>
<h4>Poin bahasan</h4><ul><li>Keunggulan nitrogen di efisiensi minimum rendah namun sangat lambat di laju alir tinggi</li><li>Keseimbangan helium sebagai gas pembawa universal yang tidak mudah terbakar</li><li>Kelebihan hidrogen berdifusivitas tinggi dan kurva $C$ landai untuk analisis cepat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Difusivitas analit dalam fase gas ($D_M$) berbanding terbalik terhadap akar massa molar gas pembawa ($M_G$): $D_M \propto 1/\sqrt{M_G}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio kecepatan optimum kasar mengikuti $\bar{u}_{\mathrm{opt,H_2}} > \bar{u}_{\mathrm{opt,He}} > \bar{u}_{\mathrm{opt,N_2}}$. Biasanya H$_2$: ~40–50 cm/s, He: ~25–35 cm/s, N$_2$: ~10–15 cm/s.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika kolom 30 m diuji pada $\bar{u} = 60$ cm/s (dua kali $\bar{u}_{\mathrm{opt}}$ He), nilai $H$ nitrogen dapat melonjak $> 3\times H_{\mathrm{min}}$, helium naik moderat, sedangkan hidrogen tetap datar dekat minimum. Oleh sebab itu, H$_2$ memangkas waktu analisis ~40% tanpa kehilangan resolusi berarti. Latihan: Sebutkan dua syarat keselamatan wajib saat beralih ke gas pembawa hidrogen.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas instalasi pipa gas laboratorium bertekanan tinggi. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Pilihan gas memengaruhi sensitivitas TCD (Bab 12.A) dan antarmuka GC-MS (Bab 14.D).</p>
<h4>Kesalahan umum</h4><p>Memakai nitrogen sebagai gas pembawa di kecepatan 40 cm/s sehingga efisiensi kolom anjlok tajam.</p>
</details>
<details><summary><h3>B. Kemurnian gas dan perangkap oksigen, uap air, serta hidrokarbon</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kebutuhan pemurnian gas pembawa (99,999%) dan menghitung umur pakai perangkap gas.</p>
<h4>Poin bahasan</h4><ul><li>Oksigen merusak ikatan polimer fasa diam terutama di suhu tinggi</li><li>Uap air menghidrolisis gugus polar fasa diam PEG dan siloksan</li><li>Hidrokarbon menaikkan arus latar belakang detektor FID</li></ul>
<h4>Definisi &amp; notasi</h4><p>Total massa pengotor yang terserap perangkap adalah $m_{\mathrm{imp}} = c_{\mathrm{imp}} \cdot V_{\mathrm{total}}$ ($V_{\mathrm{total}} = F \cdot t$), di mana $c_{\mathrm{imp}}$ adalah konsentrasi pengotor per volume gas.</p>
<h4>Rumus &amp; prosedur</h4><p>$t_{\mathrm{pakai}} = \frac{m_{\mathrm{kap}}}{c_{\mathrm{imp}} \cdot F}$ ($c_{\mathrm{imp}} > 0, F > 0$). Catat semua laju alir termasuk pembuangan split dan purge.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Perangkap memiliki kapasitas $m_{\mathrm{kap}} = 1.000$ mg oksigen. Jika gas mengandung $c_{\mathrm{imp}} = 0{,}010$ mg/L dan total aliran (termasuk split) adalah $F = 0{,}050$ L/menit, maka umur pakai teoretisnya $1.000 / (0{,}010 \times 0{,}050) = 2 \times 10^6$ menit (sangat lama bila tidak ada kebocoran). Latihan: Apa dampak kebocoran kecil pada fitting septum terhadap kecepatan jenuh perangkap?</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas regenerasi termal perangkap di fasilitas vendor. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Gas bersih menekan *column bleed* yang dibahas di Bab 7.D dan Bab 20.C.</p>
<h4>Kesalahan umum</h4><p>Memasang perangkap di hilir katup pengatur aliran tanpa indikator warna sehingga kejenuhan oksigen tidak terdeteksi.</p>
</details>
<details><summary><h3>C. Pengukuran waktu mati (t_M) dan kecepatan linear rata-rata</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kecepatan linear rata-rata gas pembawa dari panjang kolom dan waktu mati senyawa tak tertahan.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan penanda gas tak tertahan: metana/propana (FID) atau udara (TCD)</li><li>Pengaruh suhu oven terhadap viskositas gas dan perubahan $t_M$</li><li>Perbedaan kecepatan linear konstan dibanding tekanan konstan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kecepatan linear rata-rata ialah $\bar{u} = L / t_M$ ($t_M > 0$), lazim dinyatakan dalam cm/s dengan mengonversi panjang kolom $L$ ke cm dan $t_M$ ke detik.</p>
<h4>Rumus &amp; prosedur</h4><p>$\bar{u} = \frac{L\,(\mathrm{cm})}{t_M\,(\mathrm{s})}$ ($t_M > 0$). Injeksi volume kecil penanda tak tertahan dan catat waktu puncak tajam.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom $L = 30{,}0$ m ($3.000$ cm) menghasilkan puncak metana pada $t_M = 1{,}50$ menit ($90{,}0$ detik). Kecepatan linear rata-rata adalah $\bar{u} = 3.000 / 90{,}0 = 33{,}3$ cm/s, ideal untuk gas pembawa helium. Latihan: Jika $t_M$ terbaca $1{,}00$ menit pada kolom yang sama, hitung $\bar{u}$ dalam cm/s.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk aliran isotermal; saat suhu naik, $t_M$ ikut berubah bila tekanan konstan. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Pengukuran $\bar{u}$ menentukan titik kerja pada kurva Golay Bab 2.B.</p>
<h4>Kesalahan umum</h4><p>Memakai waktu retensi pelarut (misal heksana) sebagai pengganti $t_M$ pada suhu rendah sehingga $\bar{u}$ terlalu kecil.</p>
</details>
<details><summary><h3>D. Mode tekanan konstan versus aliran konstan (EPC)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan perilaku laju alir dan efisiensi saat suhu oven meningkat pada mode tekanan konstan vs aliran konstan.</p>
<h4>Poin bahasan</h4><ul><li>Viskositas gas meningkat seiring naiknya suhu sehingga aliran turun pada tekanan konstan</li><li>Kompensasi otomatis *Electronic Pneumatic Control* (EPC) dalam mode aliran konstan</li><li>Keunggulan mode aliran konstan untuk pemrograman suhu lebar dan GC-MS</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada tekanan konstan, laju alir volumetrik $F$ turun seiring kenaikan suhu karena viskositas gas $\eta(T)$ naik ($F \propto 1/\eta(T)$).</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan relatif aliran $\frac{F_2}{F_1} \approx \frac{\eta(T_1)}{\eta(T_2)}$ ($\eta(T_2) > 0$) pada $\Delta P$ tetap. Mode aliran konstan menjaga $F$ konstan dengan menaikkan $P_i$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika viskositas helium naik dari $21{,}6\,\mu$Pa·s (50 °C) menjadi $30{,}5\,\mu$Pa·s (250 °C), maka dalam mode tekanan konstan aliran turun menjadi $21{,}6 / 30{,}5 = 70{,}8\%$ dari nilai awal (penurunan $29{,}2\%$). Mode aliran konstan mencegah penurunan ini. Latihan: Mengapa penurunan aliran di suhu tinggi merugikan kecepatan elusi analit berat?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas rangkaian sensor tekanan internal modul EPC. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Kestabilan aliran sangat menentukan keakuratan indeks retensi program suhu Bab 10.B.</p>
<h4>Kesalahan umum</h4><p>Menggunakan mode tekanan konstan pada gradien suhu 40–320 °C tanpa menyadari laju alir jatuh di atas 250 °C.</p>
</details>
<details><summary><h3>E. Deteksi kebocoran dan verifikasi kekedapan sistem</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan uji peluruhan tekanan (*pressure decay*) dan menghitung laju kebocoran sistem gas pembawa.</p>
<h4>Poin bahasan</h4><ul><li>Titik rawan bocor: septum injektor, nut ferrules kolom, dan tutup seal inlet</li><li>Uji elektronik peluruhan tekanan pada suhu ruang dengan ujung kolom disumbat</li><li>Larangan memakai sabun cair di jalur gas pembawa analitik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju kebocoran dinyatakan sebagai penurunan tekanan per satuan waktu: $r_{\mathrm{bocor}} = \frac{P_1 - P_2}{\Delta t}$ ($\Delta t > 0$). Sistem kedap umumnya menunjukkan $r_{\mathrm{bocor}} < 0{,}05$ psi/menit.</p>
<h4>Rumus &amp; prosedur</h4><p>$r_{\mathrm{bocor}} = \frac{P_1 - P_2}{\Delta t}$ ($\Delta t > 0$). Gunakan detektor kebocoran elektronik portabel khusus helium/hidrogen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat katup ditutup pada $P_1 = 30{,}0$ psi, sepuluh menit kemudian tekanan turun ke $P_2 = 28{,}2$ psi. Laju kebocoran adalah $r_{\mathrm{bocor}} = (30{,}0 - 28{,}2)/10 = 0{,}18$ psi/menit ($> 0{,}05$), menandakan kebocoran aktif yang wajib diperbaiki. Latihan: Apa tanda visual khas pada detektor MS atau FID saat terdapat kebocoran udara ke dalam inlet?</p>
<h4>Batas Cakupan</h4><p>Prosedur berlaku untuk pemeriksaan rutin pra-operasi. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Uji kebocoran masuk ke daftar periksa pemecahan masalah Bab 20.A.</p>
<h4>Kesalahan umum</h4><p>Mengencangkan ferrule grafit-vespel berlebihan hingga menghancurkan ujung silika kolom kapiler.</p>
</details>
</details>

<details><summary><h2>Bab 4: Sistem Injeksi Split, Splitless, On-Column, dan PTV</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mekanisme pemasukan sampel volatil dan semi-volatil ke dalam kolom kapiler sekaligus cara mencegah diskriminasi massa.</p>
<details><summary><h3>A. Prinsip injeksi split dan perhitungan rasio split</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio split dari laju alir kolom dan laju alir pembuangan split (*split vent*).</p>
<h4>Poin bahasan</h4><ul><li>Peran injeksi split untuk sampel pekat (minyak atsiri, bahan bakar, pelarut organik)</li><li>Penggunaan liner berisi *glass wool* terdeaktivasi untuk pencampuran uap homogen</li><li>Risiko diskriminasi senyawa titik didih tinggi akibat penguapan tak sempurna</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio split ($\mathrm{SR}$) adalah perbandingan laju alir gas buang split ($F_{\mathrm{split}}$) terhadap laju alir masuk kolom ($F_{\mathrm{kolom}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{SR} = \frac{F_{\mathrm{split}}}{F_{\mathrm{kolom}}}$ ($F_{\mathrm{kolom}} > 0$). Fraksi sampel masuk kolom ialah $f_{\mathrm{kolom}} = \frac{1}{1 + \mathrm{SR}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $F_{\mathrm{kolom}} = 1{,}5$ mL/menit dan $F_{\mathrm{split}} = 75$ mL/menit, maka $\mathrm{SR} = 75 / 1{,}5 = 50$ (ditulis 50:1). Fraksi sampel masuk kolom adalah $1 / 51 = 1{,}96\%$. Latihan: Tentukan $F_{\mathrm{split}}$ untuk memperoleh rasio 20:1 bila $F_{\mathrm{kolom}} = 2{,}0$ mL/menit.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan pencampuran uap di liner sudah homogen sebelum pembuangan. Sumber: Grob (2001/2007).</p>
<h4>Keterkaitan</h4><p>Injeksi split sangat cocok bagi profil minyak atsiri pekat di Bab 19.A.</p>
<h4>Kesalahan umum</h4><p>Memakai rasio split sangat rendah (misal 5:1) untuk sampel pekat hingga kolom kapiler tipis mengalami *overloading*.</p>
</details>
<details><summary><h3>B. Injeksi splitless untuk analisis jejak (trace analysis)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung waktu tunda pembukaan katup *purge* berdasarkan volume liner dan laju alir kolom.</p>
<h4>Poin bahasan</h4><ul><li>Mekanisme pemindahan hampir seluruh uap sampel ke kolom selama *splitless time*</li><li>Peran efek pelarut (*solvent effect*) untuk memfokuskan kembali pita awal di kolom</li><li>Penggunaan suhu oven awal 10–20 °C di bawah titik didih pelarut</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu sapuan minimum ($t_{\mathrm{sapu}}$) agar gas kolom membilas sedikitnya $1{,}5$–$2{,}0$ kali volume efektif liner ($V_{\mathrm{liner}}$) adalah $t_{\mathrm{sapu}} = \frac{c \cdot V_{\mathrm{liner}}}{F_{\mathrm{kolom}}}$ ($F_{\mathrm{kolom}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$t_{\mathrm{sapu}} = \frac{1{,}5 \cdot V_{\mathrm{liner}}}{F_{\mathrm{kolom}}}$ ($F_{\mathrm{kolom}} > 0$, satuan volume dan waktu konsisten). Buka katup *purge* sesudah $t_{\mathrm{sapu}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Liner splitless memiliki $V_{\mathrm{liner}} = 0{,}80$ mL dan $F_{\mathrm{kolom}} = 1{,}2$ mL/menit. Waktu sapu minimum $1{,}5$ kali volume liner adalah $(1{,}5 \times 0{,}80) / 1{,}2 = 1{,}00$ menit. Latihan: Apa gejala kromatogram jika katup purge dibuka terlalu cepat pada 0,20 menit?</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas variasi *pulsed splitless* bertekanan dinamis secara detail. Sumber: Grob (2001/2007).</p>
<h4>Keterkaitan</h4><p>Teknik splitless menjadi standar analisis residu pestisida jejak di Bab 18.B.</p>
<h4>Kesalahan umum</h4><p>Menyetel suhu oven awal di atas titik didih pelarut saat splitless sehingga puncak awal terbelah dan melebar.</p>
</details>
<details><summary><h3>C. Ekspansi uap pelarut dan kapasitas maksimum liner</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung volume uap hasil penguapan pelarut cair untuk mencegah efek *backflash* di dalam injektor.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan volume ekspansi antar-pelarut (air sangat besar dibanding heksana)</li><li>Gejala *backflash*: puncak berlipat ganda, carryover, dan hilangnya presisi area</li><li>Strategi mencegah *backflash*: volume injeksi kecil, liner bervolume besar, atau *pressure pulse*</li></ul>
<h4>Definisi &amp; notasi</h4><p>Berdasarkan hukum gas ideal, volume uap $V_{\mathrm{uap}}$ dari cairan bervolume $V_c$ ($\mu$L), kerapatan $\rho$ (g/mL), dan massa molar $M$ (g/mol) pada suhu inlet $T$ (K) dan tekanan mutlak $P$ (atm) mengikuti $V_{\mathrm{uap}} = \frac{V_c \rho}{M} \frac{R T}{P}$.</p>
<h4>Rumus &amp; prosedur</h4><p>$V_{\mathrm{uap}}\,(\mu\mathrm{L}) = \frac{V_c\,(\mu\mathrm{L}) \cdot \rho \cdot 82{,}06 \cdot T\,(\mathrm{K})}{M \cdot P\,(\mathrm{atm})}$ ($M, P > 0$). Pastikan $V_{\mathrm{uap}} < 0{,}75 V_{\mathrm{liner}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu $\mu$L heksana ($\rho = 0{,}655$ g/mL, $M = 86{,}2$ g/mol) disuntikkan ke inlet $T = 523$ K (250 °C) dan $P = 2{,}0$ atm. Diperoleh $V_{\mathrm{uap}} = (1 \times 0{,}655 \times 82{,}06 \times 523) / (86{,}2 \times 2{,}0) = 163\,\mu$L ($0{,}163$ mL), aman di liner 0,80 mL. Latihan: Mengapa 1 $\mu$L air menghasilkan volume uap jauh lebih besar daripada heksana?</p>
<h4>Batas Cakupan</h4><p>Menghitung kondisi kesetimbangan ideal tanpa mempertimbangkan laju penguapan jarum. Sumber: Grob (2001/2007).</p>
<h4>Keterkaitan</h4><p>Perhitungan ekspansi uap membantu memilih pelarut ekstraksi pestisida di Bab 18.A.</p>
<h4>Kesalahan umum</h4><p>Menyuntikkan 2 $\mu$L metanol atau air ke liner sempit bertekanan rendah hingga terjadi *backflash* hebat.</p>
</details>
<details><summary><h3>D. Injeksi cold on-column dan pencegahan degradasi termal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara kerja injeksi *cool on-column* untuk senyawa termolabil dan bertitik didih tinggi.</p>
<h4>Poin bahasan</h4><ul><li>Pemasukan cairan langsung ke dalam ujung kolom atau *retention gap* pada suhu dingin</li><li>Eliminasi total diskriminasi jarum dan kontak dengan logam panas inlet</li><li>Persyaratan kebersihan matriks agar komponen non-volatil tidak menyumbat kolom</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio diskriminasi senyawa berat ($C_{30}/C_{10}$) didefinisikan sebagai $D_R = (A_{30}/A_{10})_{\mathrm{ukur}} / (A_{30}/A_{10})_{\mathrm{teori}}$ (penyebut positif). Pada *on-column*, $D_R$ mendekati $1{,}00$.</p>
<h4>Rumus &amp; prosedur</h4><p>$D_R = \frac{(A_{\mathrm{berat}}/A_{\mathrm{ringan}})_{\mathrm{ukur}}}{(A_{\mathrm{berat}}/A_{\mathrm{ringan}})_{\mathrm{teori}}}$. Evaluasi seberapa dekat $D_R$ ke rentang $0{,}95$–$1{,}05$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Campuran standar dengan rasio teoretis $1{,}00$ memberi $A_{30}/A_{10} = 0{,}68$ pada split panas ($D_R = 0{,}68$, diskriminasi $32\%$). Pada *cold on-column*, rasio terukur naik menjadi $0{,}98$ ($D_R = 0{,}98$). Latihan: Sebutkan dua kelas sampel biologis yang tidak boleh diinjeksi *on-column* tanpa pembersihan ekstra.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas otomatisasi *retention gap* panjang untuk *large volume injection*. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Alternatif injeksi untuk senyawa termolabil ini melengkapi injeksi PTV di Bab 4.E.</p>
<h4>Kesalahan umum</h4><p>Menyuntikkan ekstrak pangan kotor secara *on-column* sehingga mengotori bagian awal kolom dalam beberapa kali injeksi.</p>
</details>
<details><summary><h3>E. Injektor Programmed Temperature Vaporizer (PTV)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan mode *cold splitless* dan *solvent vent* pada injektor PTV untuk meningkatkan batas deteksi.</p>
<h4>Poin bahasan</h4><ul><li>Pemanasan cepat injektor dari suhu di bawah titik didih pelarut hingga suhu transfer</li><li>Mode *solvent vent* untuk membuang pelarut dalam jumlah besar ($10$–$100\,\mu$L) sebelum pemisahan</li><li>Penurunan drastis degradasi termal dibandingkan injektor panas konvensional</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor peningkatan sensitivitas teoretis mode *large volume injection* (LVI-PTV) adalah $G_V = V_{\mathrm{LVI}} / V_{\mathrm{std}}$ ($V_{\mathrm{std}} > 0$), dikoreksi efisiensi pemulihan pelarut.</p>
<h4>Rumus &amp; prosedur</h4><p>$G_{\mathrm{efektif}} = \frac{V_{\mathrm{LVI}}}{V_{\mathrm{std}}} \times \frac{\mathrm{Rec}}{100}$ ($V_{\mathrm{std}} > 0$). Catat pemulihan analit volatil paling ringan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika volume injeksi naik dari $V_{\mathrm{std}} = 1\,\mu$L menjadi $V_{\mathrm{LVI}} = 25\,\mu$L dengan pemulihan analit $\mathrm{Rec} = 88\%$, maka penguatan sinyal efektif adalah $G_{\mathrm{efektif}} = 25 \times 0{,}88 = 22{,}0\times$. Latihan: Risiko apa yang menimpa analit paling volatil bila suhu pembuangan pelarut (*vent*) diatur terlalu tinggi?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi termokopel internal bodi PTV. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Kemampuan LVI-PTV memperkuat deteksi residu pestisida ultra-jejak di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Membiarkan aliran pembuangan pelarut menyala terlalu lama hingga analit target ikut terbuang keluar.</p>
</details>
</details>

<details><summary><h2>Bab 5: Kolom Kapiler (WCOT, PLOT, SCOT) dan Parameter Geometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur kolom kapiler modern dan pengaruh panjang, diameter dalam, serta ketebalan film terhadap kinerja pemisahan.</p>
<details><summary><h3>A. Arsitektur kolom WCOT, PLOT, dan SCOT</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan mekanisme retensi dan kesesuaian aplikasi kolom WCOT, PLOT, dan SCOT.</p>
<h4>Poin bahasan</h4><ul><li>Kolom WCOT: film cairan polimer tipis langsung melapisi dinding silika leburan</li><li>Kolom PLOT: lapisan padatan berpori (alumina, saringan molekuler) untuk gas ringan</li><li>Kolom SCOT: fasa cair pada partikel pendukung tipis di dinding bagian dalam</li></ul>
<h4>Definisi &amp; notasi</h4><p>Klasifikasi kolom terbuka didasarkan pada struktur dinding dalam: cair-homogen (WCOT), padat-berpori adsorptif (PLOT), atau pendukung-berlapis-cair (SCOT).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi kapasitas adsorpsi PLOT ditentukan oleh luas permukaan spesifik $S_A$ ($\mathrm{m}^2/\mathrm{g}$), sedangkan WCOT oleh rasio fase $\beta = d_c/(4 d_f)$ ($d_f > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memisahkan gas permanen ($\mathrm{O_2, N_2, CO, CH_4}$), kolom WCOT nonpolar hampir tidak memberi retensi ($k \approx 0$). Kolom PLOT *molecular sieve* 5A dipilih karena memberi interaksi adsorpsi kuat sehingga $\mathrm{O_2}$ dan $\mathrm{N_2}$ terpisah rapi ($R_s > 2{,}0$). Latihan: Jenis kolom kapiler apa yang paling tepat untuk pemisahan minyak atsiri kompleks?</p>
<h4>Batas Cakupan</h4><p>Pembahasan fokus pada arsitektur fisik kolom tanpa rincian kimia pelapisan industri. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Kolom WCOT dibahas lebih lanjut pada pemilihan polaritas fasa diam Bab 7–8.</p>
<h4>Kesalahan umum</h4><p>Memasukkan sampel uap air atau $\mathrm{CO_2}$ tinggi ke kolom PLOT *molecular sieve* tanpa menjaga deaktivasi sehingga situs pori tersumbat.</p>
</details>
<details><summary><h3>B. Pengaruh panjang kolom (L) terhadap efisiensi dan waktu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung dampak perubahan panjang kolom terhadap efisiensi ($N$), resolusi ($R_s$), dan waktu analisis.</p>
<h4>Poin bahasan</h4><ul><li>Jumlah pelat teoretis naik berbanding lurus dengan panjang kolom ($N \propto L$)</li><li>Resolusi hanya naik sebanding akar kuadrat panjang ($R_s \propto \sqrt{L}$)</li><li>Peningkatan waktu analisis dan penurunan tekanan berbanding lurus dengan $L$</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio perubahan resolusi ketika panjang berubah dari $L_1$ ke $L_2$ pada $\bar{u}$ sama ialah $R_{s2}/R_{s1} = \sqrt{L_2/L_1}$ ($L_1 > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\frac{R_{s2}}{R_{s1}} = \sqrt{\frac{L_2}{L_1}}$ dan $\frac{t_{R2}}{t_{R1}} = \frac{L_2}{L_1}$ ($L_1 > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pasangan puncak memiliki $R_{s1} = 1{,}00$ pada kolom $L_1 = 30$ m dengan waktu 10 menit. Untuk menaikkan ke $R_{s2} = 1{,}41$, diperlukan kolom $L_2 = 30 \times (1{,}41/1{,}00)^2 = 60$ m, namun waktu analisis melonjak menjadi 20 menit. Latihan: Berapa panjang kolom yang dibutuhkan untuk menaikkan resolusi dari $1{,}00$ menjadi $2{,}00$?</p>
<h4>Batas Cakupan</h4><p>Mengabaikan perbedaan kompresibilitas gas ekstrem akibat tekanan tinggi. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Hubungan panjang dan resolusi ini dipakai dalam pemetaan *Fast GC* Bab 2.E.</p>
<h4>Kesalahan umum</h4><p>Mengira menggandakan panjang kolom akan otomatis menggandakan nilai resolusi.</p>
</details>
<details><summary><h3>C. Pengaruh diameter dalam (d_c) terhadap efisiensi dan kapasitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih diameter dalam standar ($0{,}18$, $0{,}25$, $0{,}32$, atau $0{,}53$ mm) sesuai target efisiensi dan kapasitas.</p>
<h4>Poin bahasan</h4><ul><li>Kolom $0{,}18$–$0{,}25$ mm memberi pelat teoretis tinggi dan ideal bagi GC-MS</li><li>Kolom $0{,}32$ mm menyeimbangkan efisiensi dengan kapasitas injeksi *on-column*</li><li>Kolom *megabore* ($0{,}53$ mm) dapat dipakai sebagai pengganti kolom kemas</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk kolom berdinding tipis, tinggi pelat minimum mendekati $H_{\mathrm{min}} \approx d_c \sqrt{(1 + 6k + 11k^2) / [12(1 + k)^2]}$, sehingga $N$ berbanding terbalik terhadap $d_c$ ($d_c > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\frac{N_2}{N_1} \approx \frac{d_{c1}}{d_{c2}}$ ($d_{c2} > 0$) pada panjang kolom sama. Kapasitas sampel naik mendekati $d_c^2$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada panjang $L = 30$ m, kolom $d_c = 0{,}25$ mm memberi sekitar $120.000$ pelat. Beralih ke $d_c = 0{,}53$ mm menurunkan efisiensi menjadi sekitar $120.000 \times (0{,}25 / 0{,}53) = 56.600$ pelat, namun kapasitas beban sampel meningkat hampir $(0{,}53/0{,}25)^2 = 4{,}5\times$. Latihan: Diameter mana paling tepat untuk pemisahan 80 komponen minyak atsiri dengan MS?</p>
<h4>Batas Cakupan</h4><p>Perbandingan mengasumsikan rasio fase $\beta$ dibuat sebanding. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Diameter $0{,}25$ mm sangat relevan dengan keterbatasan kapasitas vakum MS di Bab 14.D.</p>
<h4>Kesalahan umum</h4><p>Memasang kolom *megabore* $0{,}53$ mm berkecepatan aliran tinggi langsung ke pompa vakum kecil GC-MS.</p>
</details>
<details><summary><h3>D. Pengaruh ketebalan film (d_f) terhadap retensi dan bleed</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih tebal film tipis ($0{,}10$–$0{,}25\,\mu$m), standar ($0{,}25$–$0{,}50\,\mu$m), atau tebal ($1$–$5\,\mu$m) berdasarkan volatilitas analit.</p>
<h4>Poin bahasan</h4><ul><li>Film tebal menaikkan faktor retensi $k$ untuk senyawa sangat volatil</li><li>Film tipis menekan suhu elusi dan *column bleed* untuk senyawa bertitik didih tinggi</li><li>Peningkatan $d_f$ menaikkan kapasitas namun memperbesar suku resistansi massa $C_S$</li></ul>
<h4>Definisi &amp; notasi</h4><p>Karena $\beta = d_c / (4 d_f)$ dan $k = K / \beta$, maka $k \propto d_f$ pada suhu dan kolom identik ($d_c > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\frac{k_2}{k_1} = \frac{d_{f2}}{d_{f1}}$ ($d_{f1} > 0$). Gunakan $d_f \ge 1\,\mu$m untuk analit titik didih rendah, $d_f \le 0{,}15\,\mu$m untuk senyawa berat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Senyawa volatil memiliki $k_1 = 0{,}8$ pada kolom $0{,}25$ mm berfilm $0{,}25\,\mu$m. Mengganti ke film $1{,}0\,\mu$m menaikkan retensinya menjadi $k_2 = 0{,}8 \times (1{,}0/0{,}25) = 3{,}2$ (masuk rentang ideal!). Latihan: Mengapa film $5\,\mu$m jarang dipilih untuk analisis pestisida bertitik didih tinggi?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas stabilitas ikatan silang polimer *low-bleed* secara mendalam. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Ketebalan film berinteraksi erat dengan pilihan suhu oven awal Bab 9.B.</p>
<h4>Kesalahan umum</h4><p>Memakai kolom film tebal ($1{,}5\,\mu$m) untuk trigliserida berat sehingga suhu elusi melampaui batas maksimum kolom.</p>
</details>
<details><summary><h3>E. Material silika leburan (fused silica) dan lapisan poliimida</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan peran kemurnian silika leburan dan batas suhu pelindung poliimida luar kolom kapiler.</p>
<h4>Poin bahasan</h4><ul><li>Kandungan ion logam rendah dalam silika leburan menekan adsorpsi aktif analit polar</li><li>Peran pelapis luar poliimida sebagai pelindung mekanis fleksibel terhadap retakan</li><li>Alternatif pelapis aluminium atau kolom baja tahan karat terdeaktivasi untuk suhu ekstrem</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas suhu maksimum operasi ($T_{\mathrm{max}}$) merupakan suhu terendah di antara batas kestabilan termal fasa diam dan pelapis luar kolom.</p>
<h4>Rumus &amp; prosedur</h4><p>Selisih margin aman suhu: $\Delta T_{\mathrm{aman}} = T_{\mathrm{max,kolom}} - T_{\mathrm{prog,akhir}} \ge 10$–$20\,^\circ$C (isotermal lebih ketat).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu kolom memiliki batas isotermal 325 °C dan batas terprogram 350 °C, untuk analisis rutin panjang pada suhu tetap sebaiknya dihentikan di $\le 305$ °C ($\Delta T_{\mathrm{aman}} = 20\,^\circ$C) guna mencegah degradasi cepat poliimida. Latihan: Apa tanda fisik pada bagian luar kolom silika yang telah terpapar suhu melampaui batas poliimida?</p>
<h4>Batas Cakupan</h4><p>Fokus pada perawatan praktis kolom tanpa mengulas manufaktur serat optik. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Kepatuhan terhadap $T_{\mathrm{max}}$ menekan sinyal *bleed* pada Bab 7.D.</p>
<h4>Kesalahan umum</h4><p>Memotong ujung kolom silika memakai benda tumpul sehingga ujung miring memicu adsorpsi dan *tailing*.</p>
</details>
<details><summary><h3>F. Pemilihan retention gap dan guard column</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung panjang *retention gap* terdeaktivasi untuk melindungi kolom analitik dari matriks kotor.</p>
<h4>Poin bahasan</h4><ul><li>Fungsi *guard column* sebagai penahan residu non-volatil agar kolom utama awet</li><li>Peran *retention gap* tanpa fasa diam untuk memfokuskan ulang pita pelarut cair</li><li>Teknik sambungan rendah volume mati (*press-fit* atau konektor logam terdeaktivasi)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas penahanan cairan dari *retention gap* berdiameter $d_c$ sebanding dengan luas dinding dalamnya: $V_{\mathrm{cair}} \approx c_g \cdot L_{\mathrm{gap}} \cdot d_c$ (umumnya $\sim 2\,\mu$L/m untuk $d_c = 0{,}32$ mm).</p>
<h4>Rumus &amp; prosedur</h4><p>$L_{\mathrm{gap}} = \frac{V_{\mathrm{inj}}}{c_g}$ ($c_g > 0$). Periksa tidak ada kebocoran sambungan *press-fit* setelah pemasangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Injeksi *on-column* sebesar $V_{\mathrm{inj}} = 5\,\mu$L pada kolom $0{,}32$ mm ($c_g \approx 2\,\mu$L/m) memerlukan *retention gap* minimal $5 / 2 = 2{,}5$ m (lazim dipilih 3–5 m) agar pelarut cair menyebar merata sebelum masuk kolom analitik. Latihan: Apa gejala kromatogram jika konektor sambungan antara *guard column* dan kolom utama bocor tipis?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas otomatisasi *backflush* dua kolom secara penuh. Sumber: Grob (2001/2007).</p>
<h4>Keterkaitan</h4><p>Pemakaian *guard column* sangat membantu analisis residu pestisida matriks pangan Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memasang *guard column* berdiameter jauh lebih kecil daripada kolom analitik sehingga meningkatkan penurunan tekanan drastis.</p>
</details>
</details>

<details><summary><h2>Bab 6: Kolom Kemas (Packed Column) dan Peran Historis serta Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas struktur kolom kemas berpartikel padat, kelebihan kapasitas sampelnya, dan relevansinya dalam kontrol kualitas gas industri.</p>
<details><summary><h3>A. Struktur fisik kolom kemas dan material tubing</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan ukuran tabung, material inert, dan ukuran partikel *mesh* pengemas pada kolom kemas.</p>
<h4>Poin bahasan</h4><ul><li>Dimensi khas kolom kemas: panjang 1–3 m dan diameter dalam 2–4 mm</li><li>Pilihan material tabung: kaca borosilikat, baja tahan karat, atau nikel terdeaktivasi</li><li>Konversi satuan saringan *mesh* (misal 80/100 mesh) ke ukuran diameter partikel ($\mu$m)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran saringan *mesh* menyatakan jumlah bukaan kawat per inci linier. Rentang 80/100 mesh setara diameter partikel sekitar $149$–$177\,\mu$m.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbandingan kapasitas volume isi kolom kemas vs kapiler: $V_r = (d_{\mathrm{packed}} / d_{\mathrm{kap}})^2$ ($d_{\mathrm{kap}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tabung kemas $d_c = 2{,}0$ mm dibanding kolom kapiler $d_c = 0{,}25$ mm memiliki rasio luas penampang $(2{,}0 / 0{,}25)^2 = 64\times$ lebih besar, mendukung laju alir 20–40 mL/menit serta kapasitas injeksi besar. Latihan: Mengapa kolom kemas baja tahan karat kurang disarankan untuk analisis amina atau asam karboksilat bebas?</p>
<h4>Batas Cakupan</h4><p>Pembahasan fokus pada spesifikasi analitik umum tanpa detail fabrikasi pengemasan vakum. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Kolom kemas tetap dipakai berdampingan bersama detektor TCD pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memasukkan kolom kemas berlaju alir 30 mL/menit ke injektor split kapiler tanpa penyesuaian aliran.</p>
</details>
<details><summary><h3>B. Padatan pendukung diatomit dan metode deaktivasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan peran bahan pendukung diatomit (*Chromosorb*) dan teknik silanisasi permukaan.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan diatomit merah muda (kuat namun agak aktif) vs putih (inert, rapuh)</li><li>Pencucian asam (AW) dan perlakuan DMCS untuk menutupi gugus silanol aktif</li><li>Pencegahan kehancuran partikel saat pengisian tabung</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi penutupan situs aktif diukur dari penurunan faktor asimetri $A_s$ puncak polar standar (misal alkohol) sebelum dan sesudah deaktivasi.</p>
<h4>Rumus &amp; prosedur</h4><p>$\eta_{\mathrm{deakt}} = \frac{A_{s,\mathrm{awal}} - A_{s,\mathrm{sesudah}}}{A_{s,\mathrm{awal}} - 1} \times 100\%$ ($A_{s,\mathrm{awal}} > 1$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum pencucian asam dan silanisasi, puncak etanol memberi $A_s = 3{,}00$. Setelah deaktivasi DMCS, $A_s$ turun menjadi $1{,}20$. Efisiensi penurunan asimetri mencapai $(3{,}00 - 1{,}20) / (3{,}00 - 1) \times 100\% = 90{,}0\%$. Latihan: Apa dampak bila partikel diatomit hancur menjadi serbuk halus di dalam kolom?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teknik pelapisan polimerisasi sintetik industri. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Isu gugus silanol aktif juga berulang pada liner injektor di Bab 20.B.</p>
<h4>Kesalahan umum</h4><p>Memilih diatomit tak tercuci asam untuk analisis senyawa basa atau asam lemak bebas.</p>
</details>
<details><summary><h3>C. Persentase pembebanan fasa cair (percent loading)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung bobot fasa cair dan padatan pendukung untuk komposisi pembebanan kolom kemas.</p>
<h4>Poin bahasan</h4><ul><li>Rentang pembebanan fasa cair lazim antara 3% hingga 15% (b/b)</li><li>Trade-off antara kapasitas sampel (pembebanan tinggi) dan kecepatan/efisiensi (pembebanan rendah)</li><li>Distribusi lapisan cairan tipis agar tidak membentuk genangan antar-partikel</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persentase pembebanan $w\%$ ialah rasio massa fasa cair ($m_L$) terhadap total massa fasa cair dan padatan pendukung ($m_L + m_P > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$w\% = \frac{m_L}{m_L + m_P} \times 100\%$ ($m_L + m_P > 0$). Hitung massa cairan untuk padatan kering tertentu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menyiapkan 20,0 g bahan isian bermuatan 10% (b/b), diperlukan $m_L = 0{,}10 \times 20{,}0 = 2{,}0$ g fasa cair dan $m_P = 18{,}0$ g padatan pendukung. Latihan: Berapa gram fasa cair yang harus ditambahkan ke $9{,}5$ g padatan untuk membuat pembebanan tepat 5,0%?</p>
<h4>Batas Cakupan</h4><p>Perhitungan mengabaikan kehilangan kecil pelarut penguap saat pelapisan. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Peran jumlah fasa diam pada kolom kemas sepadan dengan $d_f$ kolom kapiler Bab 5.D.</p>
<h4>Kesalahan umum</h4><p>Menganggap pembebanan 20% otomatis mempertinggi efisiensi pemisahan, padahal lapisan tebal menaikkan suku $C_S$.</p>
</details>
<details><summary><h3>D. Pengisian kolom untuk pemisahan gas permanen (GSC)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih adsorben padat (Porapak, Molecular Sieve, HayeSep) untuk analisis gas tetap.</p>
<h4>Poin bahasan</h4><ul><li>Aplikasi kromatografi gas-padat (GSC) untuk $\mathrm{H_2, O_2, N_2, CO, CO_2, CH_4}$</li><li>Penggunaan katup *switching* dua kolom agar $\mathrm{CO_2}$ tidak merusak saringan molekuler</li><li>Prosedur pengkondisian termal guna melepas uap air terperangkap</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio selektivitas adsorpsi relatif antara dua gas tetap dihitung sama seperti Bab 1.C: $\alpha = (t_{R2} - t_M)/(t_{R1} - t_M)$ ($t_{R1} > t_M$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\alpha = \frac{t_{R2} - t_M}{t_{R1} - t_M}$ ($t_{R1} > t_M$). Gunakan penanda waktu mati sesuai detektor TCD.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kolom saringan molekuler 5A, neon tak tertahan muncul di $t_M = 0{,}40$ menit, $\mathrm{O_2}$ di $1{,}20$ menit, dan $\mathrm{N_2}$ di $2{,}00$ menit. Maka $k_{\mathrm{O_2}} = 2{,}0$, $k_{\mathrm{N_2}} = 4{,}0$, dan selektivitas $\alpha = 2{,}00$. Latihan: Apa yang terjadi pada waktu retensi gas bila uap air menumpuk di pori saringan molekuler?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perancangan katup multi-port industri kompleks. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Analisis gas permanen GSC berpasangan langsung dengan detektor TCD di Bab 12.C.</p>
<h4>Kesalahan umum</h4><p>Membiarkan $\mathrm{CO_2}$ teradsorpsi permanen pada saringan molekuler suhu ruang tanpa katup *bypass*.</p>
</details>
<details><summary><h3>E. Evaluasi komparatif kolom kemas versus kolom kapiler</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kapan kolom kemas masih unggul secara ekonomis atau teknis dibandingkan kolom kapiler.</p>
<h4>Poin bahasan</h4><ul><li>Efisiensi total per meter: kapiler (3.000–5.000 pelat/m) jauh di atas kemas (1.000–2.000 pelat/m)</li><li>Kapasitas sampel dan kemudahan injeksi gas volume besar di kolom kemas</li><li>Ketangguhan dan biaya penggantian rendah dalam pengawasan pabrik rutin</li></ul>
<h4>Definisi &amp; notasi</h4><p>Total pelat kolom $N = N/L \times L$. Meski efisiensi per meter berdekatan, kolom kapiler bisa dibuat jauh lebih panjang (30–100 m) karena penurunan tekanannya rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>$N_{\mathrm{total}} = n_m \cdot L$ ($L > 0$). Bandingkan $N_{\mathrm{total}}$ pada tekanan kerja wajar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom kemas 2 m dengan 1.500 pelat/m hanya memberi $N = 3.000$ pelat. Kolom kapiler 30 m dengan 4.000 pelat/m menghasilkan $N = 120.000$ pelat ($40\times$ lebih tinggi!). Latihan: Sebutkan dua kasus pabrik yang tetap memilih kolom kemas dibanding kapiler.</p>
<h4>Batas Cakupan</h4><p>Evaluasi berfokus pada skala analitik, bukan kromatografi preparatif pabrik. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Ringkasan ini menutup perbandingan fisik sebelum masuk ke kimia fasa diam di Bab 7.</p>
<h4>Kesalahan umum</h4><p>Memaksakan kolom kemas untuk campuran multi-komponen kompleks seperti minyak atsiri berpuluh isomer.</p>
</details>
</details>

<details><summary><h2>Bab 7: Fasa Diam Polysiloxane dan Selektivitas Nonpolar hingga Polar Menengah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur kimia fasa diam berbasis polysiloxane yang mencakup mayoritas aplikasi kromatografi gas modern.</p>
<details><summary><h3>A. Polidimetilsiloksan (100% dimethylpolysiloxane, tipe -1)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mekanisme pemisahan berbasis titik didih pada fasa diam 100% metil (DB-1/HP-1).</p>
<h4>Poin bahasan</h4><ul><li>Gaya dispersi London mendominasi interaksi antara analit dan gugus metil nonpolar</li><li>Urutan elusi mengikuti urutan titik didih normal dengan sangat teratur</li><li>Ketahanan termal tinggi hingga 325–350 °C untuk hidrokarbon berat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam fasa nonpolar, hubungan antara $\log t_R'$ dan titik didih $T_b$ (K) mendekati garis linear: $\log t_R' = a + b T_b$.</p>
<h4>Rumus &amp; prosedur</h4><p>Taksir titik didih relatif antar-homolog linear memakai interpolasi: $T_b = T_{b1} + \frac{t_R - t_{R1}}{t_{R2} - t_{R1}}(T_{b2} - T_{b1})$ ($t_{R2} > t_{R1}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika alkana C$_8$ ($T_b = 125{,}6\,^\circ$C) terelusi di 4,0 menit dan C$_9$ ($T_b = 150{,}8\,^\circ$C) di 6,0 menit, analit nonpolar yang terelusi di 5,0 menit memiliki taksiran titik didih $\approx 138{,}2\,^\circ$C. Latihan: Mengapa senyawa polar kecil kadang terelusi lebih cepat daripada alkana bertitik didih sama di kolom -1?</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup substitusi fenil atau sianopropil. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Fasa -1 menjadi titik tolok ukur untuk membandingkan fasa fenil di Bab 7.B.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan kolom 100% metil untuk memisahkan isomer polar yang titik didihnya hampir identik.</p>
</details>
<details><summary><h3>B. Fasa 5% fenil-95% metil polisiloksan (tipe -5)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan penambahan 5% gugus fenil sebagai fasa serbaguna nomor satu untuk analit semivolatil.</p>
<h4>Poin bahasan</h4><ul><li>Interaksi $\pi$–$\pi$ lemah meningkatkan selektivitas terhadap senyawa aromatik dan tak jenuh</li><li>Varian *low-bleed* (5MS/arylene) yang menstabilkan rantai siloksan terhadap siklisasi</li><li>Aplikasi luas: pestisida, obat, narkotika, polisiklik aromatik (PAH)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio peningkatan retensi relatif senyawa aromatik dibanding alkana ($\alpha_{\mathrm{arom/alk}}$) naik saat gugus fenil ditambahkan ke tulang punggung siloksan.</p>
<h4>Rumus &amp; prosedur</h4><p>Selektivitas aromatik $\alpha_{\mathrm{arom/alk}} = k_{\mathrm{arom}} / k_{\mathrm{alk}}$ ($k_{\mathrm{alk}} > 0$). Bandingkan pada suhu identik antara kolom -1 dan -5.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada suhu sama, sebuah hidrokarbon aromatik dan alkana memiliki $\alpha = 1{,}02$ (tumpang tindih) di kolom -1. Saat berpindah ke kolom 5% fenil, interaksi $\pi$ menaikkan $\alpha$ menjadi $1{,}12$ sehingga resolusi melampaui $1{,}5$. Latihan: Sebutkan dua keunggulan varian 5MS dibanding tipe 5 klasik saat dipasangkan ke MS.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas fasa 35% atau 50% fenil secara rinci. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Fasa 5MS menjadi pilihan utama analisis residu pestisida di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memakai kolom -5 biasa tanpa pengkondisian di suhu maksimum yang memicu *bleed* tinggi pada detektor MS.</p>
</details>
<details><summary><h3>C. Substitusi sianopropil-fenil dan trifluoropropil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih fasa polar menengah (tipe -1701, -624, -200) untuk senyawa terhalogenasi, volatil, dan nitro.</p>
<h4>Poin bahasan</h4><ul><li>Momen dipol kuat dari gugus sianopropil ($-\mathrm{CN}$) meningkatkan retensi senyawa polar</li><li>Peran kolom 6% sianopropil-fenil (-624) sebagai standar analisis VOC dan alkohol</li><li>Selektivitas unik gugus trifluoropropil (-200) terhadap pasangan elektron bebas (keton, nitro)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Polaritas relatif kolom dikuantifikasi memakai konstanta McReynolds yang dijumlahkan sebagai selisih indeks retensi ($\Delta I$) terhadap fasa squalane.</p>
<h4>Rumus &amp; prosedur</h4><p>Total polaritas kasar $\Sigma \Delta I = \sum_{m=1}^{5} (I_{\mathrm{uji},m} - I_{\mathrm{sq},m})$ untuk lima senyawa uji standar (benzena, 1-butanol, 2-pentanon, 1-nitropana, piridina).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika 5 selisih indeks retensi kolom -1701 masing-masing 67, 170, 153, 228, dan 171, maka jumlah polaritas $\Sigma \Delta I = 789$, jauh lebih polar daripada tipe -1 ($\approx 222$) dan -5 ($\approx 320$). Latihan: Kapan kolom polar menengah lebih unggul dibanding PEG/Wax?</p>
<h4>Batas Cakupan</h4><p>Konstanta McReynolds terutama sebagai panduan kualitatif historis polaritas. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Fasa -624 relevan langsung untuk pemisahan alkohol forensik pada Bab 17.B.</p>
<h4>Kesalahan umum</h4><p>Mengoperasikan kolom sianopropil tinggi di atas batas suhunya sehingga cepat mengalami oksidasi dan *bleed*.</p>
</details>
<details><summary><h3>D. Mekanisme column bleed dan batas suhu operasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi gejala *column bleed* dan memverifikasi ion diagnostik degradasi fasa siloksan.</p>
<h4>Poin bahasan</h4><ul><li>Pembentukan siklik siloksan volatil akibat pemutusan termal rantai polimer</li><li>Kenaikan garis dasar eksponensial saat suhu program mendekati $T_{\mathrm{max}}$</li><li>Percepatan *bleed* drastis akibat jejak oksigen atau uap air dalam gas pembawa</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kenaikan arus latar belakang akibat *bleed* diukur sebagai $\Delta I_{\mathrm{bleed}} = I(T_{\mathrm{max}}) - I(T_{\mathrm{awal}})$ pada kromatogram blank tanpa injeksi sampel.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio sinyal analit akhir terhadap bleed: $\mathrm{SBR} = H_{\mathrm{analit}} / \Delta I_{\mathrm{bleed}}$ ($\Delta I_{\mathrm{bleed}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada blank suhu tinggi, sinyal dasar naik dari 5 pA (100 °C) ke 18 pA (300 °C) sehingga $\Delta I_{\mathrm{bleed}} = 13$ pA. Setelah pemotongan 0,5 m ujung depan dan pemastian gas bebas oksigen, $\Delta I_{\mathrm{bleed}}$ turun menjadi 4 pA. Latihan: Sebutkan ion latar belakang klasik dari degradasi kolom siloksan di MS.</p>
<h4>Batas Cakupan</h4><p>Identifikasi fragmen MS lengkap dibahas pada Buku 03. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Kontrol bleed menjadi bagian pemecahan masalah rutin di Bab 20.C.</p>
<h4>Kesalahan umum</h4><p>Mengira garis dasar datar yang muncul sebagai puncak sempit disebabkan oleh *column bleed*, padahal bleed selalu berupa kenaikan kurva mulus tanpa puncak.</p>
</details>
<details><summary><h3>E. Strategi pencocokan dua kolom berbeda polaritas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang konfirmasi identitas puncak memakai pasangan kolom ortogonal (misal -5 dan -1701 atau Wax).</p>
<h4>Poin bahasan</h4><ul><li>Risiko ko-elusi dua senyawa berbeda dalam satu jenis fasa diam</li><li>Perubahan urutan elusi signifikan pada kolom kedua memverifikasi identitas</li><li>Penerapan kolom ganda dalam analisis pestisida dan alkohol darah forensik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perbedaan indeks retensi antar-kolom $\Delta I_{\mathrm{ort}} = I_{\mathrm{polar}} - I_{\mathrm{nonpolar}}$ menjadi penanda selektivitas konfirmasi.</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta I_{\mathrm{ort}} = I_{\mathrm{kolom\,2}} - I_{\mathrm{kolom\,1}}$. Dua analit yang tumpang tindih di kolom 1 terpisah tegas bila $|\Delta I_{\mathrm{ort},A} - \Delta I_{\mathrm{ort},B}|$ besar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Etanol dan aseton hampir bertumpuk pada kondisi tertentu kolom 1, namun di kolom kedua polaritas berbeda, etanol bergeser kuat karena ikatan hidrogen sementara aseton tidak. Pergeseran $\Delta I_{\mathrm{ort}} > 200$ memastikan keduanya tak tertukar. Latihan: Pasangan kolom apa yang lazim dipakai dalam konfirmasi etanol darah forensik?</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas kolom terhubung seri dua dimensi GC×GC. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Konfirmasi dua kolom adalah kunci keabsahan analisis alkohol forensik Bab 17.C.</p>
<h4>Kesalahan umum</h4><p>Mengonfirmasi hasil positif GC-ECD memakai dua kolom identik berbeda merek saja tanpa mengubah polaritas fasa diam.</p>
</details>
</details>

<details><summary><h2>Bab 8: Fasa Diam Polietilen Glikol (PEG/Wax) dan Uji Kinerja Kolom (Grob Mix)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fasa polar polietilen glikol (PEG/Carbowax), kerentanannya terhadap air dan oksigen, serta protokol uji kualitas Grob.</p>
<details><summary><h3>A. Struktur kimia dan selektivitas fasa PEG (Wax)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kekuatan ikatan hidrogen dan dipol pada kolom PEG untuk memisahkan senyawa polar.</p>
<h4>Poin bahasan</h4><ul><li>Gugus eter oksigen berulang dalam PEG berperan sebagai akseptor ikatan hidrogen</li><li>Keunggulan pemisahan alkohol, ester, asam lemak metil ester (FAME), dan terpenoid polar</li><li>Perubahan suhu maksimum operasi yang lebih rendah (250–260 °C) dibanding siloksan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio retensi alkohol terhadap hidrokarbon sepadan titik didih ($k_{\mathrm{OH}} / k_{\mathrm{HC}}$) meningkat tajam di kolom PEG akibat ikatan hidrogen.</p>
<h4>Rumus &amp; prosedur</h4><p>Selektivitas polar $\alpha_{\mathrm{OH/HC}} = k_{\mathrm{alkohol}} / k_{\mathrm{alkana}}$ ($k_{\mathrm{alkana}} > 0$). Bandingkan nilai ini terhadap kolom nonpolar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kolom -1, 1-butanol ($T_b = 117{,}7\,^\circ$C) keluar lebih cepat daripada oktana ($T_b = 125{,}6\,^\circ$C). Pada kolom PEG, 1-butanol tertahan jauh lebih lama melewati oktana hingga $\alpha_{\mathrm{OH/HC}} > 2{,}5$. Latihan: Sebutkan dua keunggulan kolom PEG untuk analisis aroma pangan dan minyak atsiri.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas PEG berikatan silang tahan air khusus secara manufaktur. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Kolom PEG menjadi andalan profiling komponen minyak atsiri polar di Bab 19.</p>
<h4>Kesalahan umum</h4><p>Memanaskan kolom PEG di atas 260 °C sehingga rantai eter terputus dan puncak *bleed* melonjak cepat.</p>
</details>
<details><summary><h3>B. Kerentanan fasa PEG terhadap oksigen dan air</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung dampak degradasi oksidatif pada retensi dan keasaman kolom PEG serta cara pencegahannya.</p>
<h4>Poin bahasan</h4><ul><li>Oksigen membentuk peroksida dan asam yang mengubah polaritas serta aktivitas kolom</li><li>Air menyebabkan hidrolisis dan pembengkakan film pada kolom PEG tak terikat</li><li>Aturan wajib mendinginkan oven ke $< 60\,^\circ$C sebelum melepas aliran gas pembawa</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penurunan umur pakai relatif diukur dari laju pergeseran waktu retensi standar ($\Delta t_R\%$) setelah sejumlah injeksi.</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta t_R\% = \frac{t_{R,\mathrm{akhir}} - t_{R,\mathrm{awal}}}{t_{R,\mathrm{awal}}} \times 100\%$ ($t_{R,\mathrm{awal}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Standar metil dekanoat awalnya terelusi di $t_{R,\mathrm{awal}} = 12{,}00$ menit. Setelah terpapar kebocoran oksigen di suhu 240 °C, retensinya menyusut menjadi $10{,}80$ menit ($\Delta t_R = -10{,}0\%$), bukti kehilangan fasa diam signifikan. Latihan: Apa langkah utama sebelum menyimpan kolom PEG yang tidak dipakai?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas prosedur pelapisan ulang kolom di pabrik. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Pencegahan oksidasi terkait langsung dengan pemakaian perangkap gas Bab 3.B.</p>
<h4>Kesalahan umum</h4><p>Menyuntikkan sampel berair pekat berulang kali ke kolom PEG standar tanpa pelarut organik kering.</p>
</details>
<details><summary><h3>C. Varian FFAP untuk analisis asam lemak bebas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan modifikasi PEG dengan gugus asam (FFAP) untuk menghindari *tailing* asam karboksilat.</p>
<h4>Poin bahasan</h4><ul><li>Interaksi basa-asam yang merusak bentuk puncak asam pada kolom netral biasa</li><li>Modifikasi nitrotereftalat pada FFAP menekan adsorpsi asam lemak rantai pendek (C2–C18)</li><li>Aplikasi pada analisis asam volatil fermentasi dan kontrol mutu pangan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor asimetri puncak asam asetat atau butirat dipakai untuk memverifikasi kelayakan kolom FFAP ($A_s \le 1{,}4$).</p>
<h4>Rumus &amp; prosedur</h4><p>$A_s = \frac{b}{a}$ (pada 10% tinggi puncak, $a > 0$). Uji dengan standar asam lemak encer.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Asam butirat pada kolom PEG standar memberi $A_s = 2{,}80$ (*tailing* berat). Setelah dipindah ke kolom FFAP, $A_s$ turun ke $1{,}12$ dengan pemisahan garis dasar terhadap asam isobutirat. Latihan: Mengapa kolom FFAP tidak disarankan untuk menganalisis senyawa basa amina kuat?</p>
<h4>Batas Cakupan</h4><p>Tidak membahas derivatisasi FAME secara menyeluruh. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Evaluasi keasaman permukaan ini juga diuji dalam campuran Grob Bab 8.D.</p>
<h4>Kesalahan umum</h4><p>Menyuntikkan ekstrak basa tinggi (misal piridina pekat) ke kolom FFAP sehingga menetralkan sifat asamnya.</p>
</details>
<details><summary><h3>D. Uji kinerja kolom menggunakan campuran Grob (Grob test mix)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan hasil uji Grob untuk menilai efisiensi, ketebalan film, aktivitas silanol, serta sifat asam-basa kolom.</p>
<h4>Poin bahasan</h4><ul><li>Komponen kunci uji Grob: n-alkana, FAME, 1-oktanol, 2,3-butanadiol, dikloroanilin/2,6-dimetilanilin, dan asam 2-etilheksanoat</li><li>Rasio tinggi puncak senyawa polar terhadap FAME atau alkana referensi</li><li>Pemantauan perubahan sifat kolom sejak baru dipasang hingga menua</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi pelapisan (*coating efficiency*, CE) adalah rasio antara tinggi pelat minimum teoretis Golay ($H_{\mathrm{min,teori}}$) terhadap tinggi pelat terukur ($H_{\mathrm{ukur}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{CE}(\%) = \frac{H_{\mathrm{min,teori}}}{H_{\mathrm{ukur}}} \times 100\%$ ($H_{\mathrm{ukur}} > 0$). Kolom baru bermutu umumnya memiliki $\mathrm{CE} \ge 80\%$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom $0{,}25$ mm memberi $H_{\mathrm{min,teori}} = 0{,}240$ mm pada $k = 5$. Pengukuran campuran Grob mencatat $H_{\mathrm{ukur}} = 0{,}282$ mm, sehingga $\mathrm{CE} = (0{,}240/0{,}282) \times 100\% = 85{,}1\%$ (kolom sangat baik). Latihan: Jika puncak asam 2-etilheksanoat hilang sementara alkana normal, sifat permukaan kolom apa yang bermasalah?</p>
<h4>Batas Cakupan</h4><p>Interpretasi uji Grob mengacu pada suhu program terstandar. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Data uji Grob menjadi arsip pembanding utama pada pemecahan masalah Bab 20.A.</p>
<h4>Kesalahan umum</h4><p>Menyimpan kromatogram uji Grob pabrikan tanpa pernah mengujinya kembali di instrumen sendiri.</p>
</details>
<details><summary><h3>E. Pengkondisian kolom baru dan penyimpanan jangka panjang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan prosedur pembersihan gas pembawa dan peningkatan suhu bertahap pada kolom baru.</p>
<h4>Poin bahasan</h4><ul><li>Alirkan gas pembawa pada suhu ruang minimal 15–30 menit sebelum pemanasan guna mengusir oksigen</li><li>Naikkan suhu bertahap menuju 10–20 °C di atas suhu analisis maksimum (tanpa melewati $T_{\mathrm{max}}$)</li><li>Tutup kedua ujung kolom dengan septum lama/karet silikon saat disimpan di dalam kotak</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu bilas awal ($t_{\mathrm{bilas}}$) memastikan sedikitnya $V_{\mathrm{bilas}} = 5 \times V_{\mathrm{kolom}}$ gas inert melewati kolom.</p>
<h4>Rumus &amp; prosedur</h4><p>$t_{\mathrm{bilas}} = \frac{5 \cdot \pi (d_c/2)^2 L}{F_{\mathrm{kolom}}}$ ($F_{\mathrm{kolom}} > 0$). Hitung dalam satuan mL dan menit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom $d_c = 0{,}25$ mm ($0{,}025$ cm), $L = 30$ m ($3.000$ cm) bervolume $V = \pi (0{,}0125)^2 (3.000) = 1{,}47$ mL. Pada $F = 1{,}0$ mL/menit, 5 volume kolom selesai dibilas dalam $7{,}4$ menit (aman dibiarkan 15–20 menit). Latihan: Mengapa kolom baru sebaiknya tidak langsung disambungkan ke sumber ion MS saat pengkondisian pertama?</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas protokol pengkondisian ulang khusus untuk kolom PLOT. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Pengkondisian benar mencegah kerusakan dini yang dibahas pada Bab 20.C.</p>
<h4>Kesalahan umum</h4><p>Langsung memanaskan kolom baru ke 300 °C sesaat setelah pemasangan tanpa mengusir udara terlebih dahulu.</p>
</details>
</details>

<details><summary><h2>Bab 9: Pemrograman Suhu (TPGC) dan Optimasi Gradien Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas masalah elusi umum (*general elution problem*) dan cara merancang gradien suhu optimal pada kromatografi gas.</p>
<details><summary><h3>A. Masalah elusi umum dan keunggulan pemrograman suhu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan alasan pemrograman suhu menyelesaikan rentang titik didih lebar yang gagal dipisahkan secara isotermal.</p>
<h4>Poin bahasan</h4><ul><li>Pada suhu isotermal rendah: senyawa ringan terpisah tetapi senyawa berat sangat lama dan melebar</li><li>Pada suhu isotermal tinggi: senyawa ringan menumpuk dekat $t_M$</li><li>Pemrograman suhu menjaga lebar puncak hampir seragam sepanjang kromatogram</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam program suhu linear, suhu oven mengikuti $T(t) = T_0 + r \cdot t$ ($t \ge 0$), dengan $T_0$ suhu awal dan $r$ laju pemanasan (°C/menit).</p>
<h4>Rumus &amp; prosedur</h4><p>Suhu elusi puncak diestimasi sebagai $T_e = T_0 + r \cdot (t_R - t_{\mathrm{hold}})$ selama bagian tanjakan linear ($t_R \ge t_{\mathrm{hold}}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $T_0 = 60\,^\circ$C, *hold* awal $2{,}0$ menit, dan $r = 10\,^\circ$C/menit, puncak yang keluar di $t_R = 14{,}5$ menit terelusi pada suhu oven $T_e = 60 + 10(14{,}5 - 2{,}0) = 185\,^\circ$C. Latihan: Mengapa puncak tinggi-titik-didih di program suhu tidak mengalami penurunan tinggi sedrastis mode isotermal?</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk tanjakan suhu linear tunggal. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Perhitungan suhu elusi dipakai pada indeks retensi van den Dool–Kratz Bab 10.B.</p>
<h4>Kesalahan umum</h4><p>Menggunakan program suhu yang tidak diakhiri *hold* akhir sehingga komponen berat tertinggal dan muncul sebagai *carryover* di injeksi selanjutnya.</p>
</details>
<details><summary><h3>B. Pemilihan suhu awal, tahan awal (hold), dan suhu akhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan $T_0$, *hold* awal, dan suhu akhir berdasarkan sifat pelarut dan batas kolom.</p>
<h4>Poin bahasan</h4><ul><li>Untuk injeksi splitless: pilih $T_0$ sekitar 10–20 °C di bawah titik didih pelarut</li><li>Suhu akhir cukup tinggi untuk mengelusi senyawa terberat tanpa melewati $T_{\mathrm{max}}$ kolom</li><li>Durasi *hold* akhir menjamin pembersihan matriks sebelum pendinginan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Total waktu program $t_{\mathrm{prog}} = t_1 + \frac{T_2 - T_0}{r} + t_2$ ($r > 0$), dengan $t_1$ tahan awal dan $t_2$ tahan akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>$t_{\mathrm{prog}} = t_1 + \frac{T_2 - T_0}{r} + t_2$ ($r > 0$). Tambahkan waktu pendinginan ulang oven untuk menentukan waktu siklus total.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Program $T_0 = 50\,^\circ$C ($t_1 = 2$ menit), laju $r = 8\,^\circ$C/menit ke $T_2 = 290\,^\circ$C ($t_2 = 5$ menit) memerlukan durasi tanjakan $(290-50)/8 = 30$ menit. Total waktu lari adalah $2 + 30 + 5 = 37$ menit. Latihan: Tentukan waktu siklus total jika pendinginan oven memakan waktu 6 menit.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman kriogenik di bawah suhu ruang. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Suhu awal yang tepat mendukung efek pelarut splitless pada Bab 4.B.</p>
<h4>Kesalahan umum</h4><p>Menyetel suhu akhir jauh lebih tinggi daripada yang diperlukan sehingga memperbesar *column bleed* tanpa manfaat.</p>
</details>
<details><summary><h3>C. Optimasi laju pemanasan (heating rate, °C/menit)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju pemanasan ternormalisasi terhadap waktu mati kolom ($^\circ$C per $t_M$).</p>
<h4>Poin bahasan</h4><ul><li>Aturan praktis: laju optimum berada sekitar 10 °C per waktu mati gas ($t_M$)</li><li>Laju terlalu cepat menurunkan resolusi tetapi menaikkan rasio sinyal-terhadap-derau puncak</li><li>Penggunaan tanjakan bertingkat (*multi-ramp*) untuk fokus di zona padat puncak</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju pemanasan ternormalisasi adalah $r^* = r \cdot t_M$ (satuan °C/$t_M$, dengan $t_M$ dalam menit).</p>
<h4>Rumus &amp; prosedur</h4><p>$r_{\mathrm{opt}} \approx \frac{10}{t_M}$ ($t_M > 0$, dalam °C/menit). Sesuaikan turun ke 4–6/$t_M$ untuk pasangan isomer sulit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom $L = 30$ m memiliki $t_M = 1{,}25$ menit. Laju pemanasan optimal adalah sekitar $r_{\mathrm{opt}} = 10 / 1{,}25 = 8{,}0\,^\circ$C/menit. Jika kolom dipendekkan hingga $t_M = 0{,}50$ menit, laju optimalnya naik ke $20\,^\circ$C/menit. Latihan: Hitung laju optimal untuk kolom dengan $t_M = 2{,}0$ menit.</p>
<h4>Batas Cakupan</h4><p>Berlaku sebagai aturan awal yang tetap perlu diverifikasi empiris. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Penyelarasan laju pemanasan dan $t_M$ menjaga *method translation* yang akurat.</p>
<h4>Kesalahan umum</h4><p>Memindahkan metode dari kolom 30 m ke kolom 15 m tanpa mempercepat laju pemanasan sesuai rasio $t_M$.</p>
</details>
<details><summary><h3>D. Kapasitas puncak (peak capacity) pada program suhu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kapasitas puncak ($n_c$) untuk memperkirakan jumlah maksimum puncak terpisah dalam satu kromatogram.</p>
<h4>Poin bahasan</h4><ul><li>Definisi kapasitas puncak sebagai jumlah puncak beresolusi $R_s = 1$ yang muat dalam jendela waktu</li><li>Pengaruh lebar puncak rata-rata terhadap daya muat kromatogram</li><li>Keterbatasan statistik: pemisahan sempurna sampel acak menuntut $n_c$ jauh melampaui jumlah komponen</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada pemrograman suhu dengan lebar puncak dasar rata-rata $\bar{w}_b$ ($\bar{w}_b > 0$), kapasitas puncak didekati oleh $n_c = 1 + \frac{t_{\mathrm{akhir}} - t_M}{\bar{w}_b}$.</p>
<h4>Rumus &amp; prosedur</h4><p>$n_c = 1 + \frac{t_{\mathrm{akhir}} - t_M}{\bar{w}_b}$ ($\bar{w}_b > 0$). Catat bahwa $t_{\mathrm{akhir}} > t_M$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $t_M = 1{,}5$ menit, $t_{\mathrm{akhir}} = 31{,}5$ menit, dan lebar dasar rata-rata $\bar{w}_b = 0{,}10$ menit, kapasitas puncaknya $n_c = 1 + (30{,}0 / 0{,}10) = 301$ puncak. Latihan: Mengapa sampel minyak atsiri berisi 80 komponen masih mungkin mengalami tumpang tindih pada kolom berkapasitas 300 puncak?</p>
<h4>Batas Cakupan</h4><p>Aproksimasi mengasumsikan lebar puncak relatif konstan selama tanjakan. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Kapasitas puncak tinggi menjadi alasan utama pemakaian kolom kapiler pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menganggap 100 analit pasti terpisah seluruhnya hanya karena kapasitas puncak kolom bernilai tepat 100.</p>
</details>
<details><summary><h3>E. Efek pembalikan urutan elusi akibat suhu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan fenomena persilangan garis van 't Hoff yang membalik urutan elusi dua puncak saat laju pemanasan diubah.</p>
<h4>Poin bahasan</h4><ul><li>Dua senyawa berbeda kelas kimia dapat memiliki kemiringan kurva $\ln k$ vs $1/T$ berbeda</li><li>Titik potong suhu memicu ko-elusi sementara saat laju diubah</li><li>Pentingnya mencantumkan laju pemanasan saat melaporkan urutan elusi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persilangan terjadi pada suhu $T_c$ ketika $k_A(T_c) = k_B(T_c)$, atau $\ln(k_A/k_B) = 0$.</p>
<h4>Rumus &amp; prosedur</h4><p>Suhu persilangan $T_c = \frac{\Delta H_A^\circ - \Delta H_B^\circ}{\Delta S_A^\circ - \Delta S_B^\circ}$ (selama penyebut tak nol dan $T_c > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada laju 5 °C/menit, puncak A keluar di 11,2 menit dan B di 11,5 menit ($R_s = 1{,}6$). Ketika laju dinaikkan menjadi 15 °C/menit, suhu elusi bergeser mendekati $T_c$ sehingga keduanya bertumpuk ($R_s = 0{,}2$). Mengubah laju kembali memisahkan mereka. Latihan: Mengapa detektor MS atau konfirmasi dua kolom membantu mendeteksi pembalikan urutan elusi?</p>
<h4>Batas Cakupan</h4><p>Terutama relevan untuk pasangan berbeda gugus fungsi. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Sensitivitas urutan terhadap suhu ini juga memengaruhi akurasi indeks retensi Bab 10.C.</p>
<h4>Kesalahan umum</h4><p>Menganggap puncak pertama selalu berasal dari senyawa yang sama meski program suhu sudah diubah.</p>
</details>
</details>

<details><summary><h2>Bab 10: Indeks Retensi Kováts dan van den Dool–Kratz</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan sistem standardisasi posisi puncak kromatografi gas memakai deret homolog n-alkana agar data dapat dibandingkan lintas laboratorium.</p>
<details><summary><h3>A. Indeks retensi Kováts pada operasi isotermal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung indeks retensi Kováts ($I$) pada kondisi isotermal menggunakan interpolasi logaritmik.</p>
<h4>Poin bahasan</h4><ul><li>Definisi skala: setiap n-alkana $\mathrm{C}_z$ diberi indeks tepat $100 z$</li><li>Alasan memakai logaritma waktu retensi terkoreksi ($\log t_R'$) pada suhu tetap</li><li>Keunggulan $I$ dibanding $t_R$ absolut saat dibandingkan antar-kolom sejenis</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk analit $X$ yang terelusi antara n-alkana berjumlah karbon $z$ dan $z+1$ pada suhu isotermal ($t'_{R,z} < t'_{R,X} < t'_{R,z+1}$), indeks Kováts didefinisikan secara logaritmik.</p>
<h4>Rumus &amp; prosedur</h4><p>$I = 100 z + 100 \frac{\log(t'_{R,X}) - \log(t'_{R,z})}{\log(t'_{R,z+1}) - \log(t'_{R,z})}$ ($t'_{R,z} > 0, t'_{R,z+1} > t'_{R,z}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada suhu tetap, $t'_{R,10} = 4{,}00$ menit ($z = 10$), $t'_{R,11} = 8{,}00$ menit, dan $t'_{R,X} = 5{,}66$ menit. Maka $I = 1000 + 100 \times [\log(5{,}66/4{,}00) / \log(8{,}00/4{,}00)] = 1000 + 100(0{,}1508/0{,}3010) = 1050$. Latihan: Hitung $I$ bila $t'_{R,X} = 6{,}00$ menit pada pasangan alkana yang sama.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk kondisi isotermal sejati. Sumber: van den Dool &amp; Kratz (1963).</p>
<h4>Keterkaitan</h4><p>Perluasan untuk pemrograman suhu dibahas pada Bab 10.B.</p>
<h4>Kesalahan umum</h4><p>Memasukkan waktu retensi total $t_R$ (tanpa dikurangi $t_M$) ke rumus Kováts isotermal.</p>
</details>
<details><summary><h3>B. Indeks retensi linear van den Dool–Kratz (LRI)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung indeks retensi linear (LRI) pada kromatografi gas berprogram suhu.</p>
<h4>Poin bahasan</h4><ul><li>Generalisasi Kováts untuk tanjakan suhu linear ($T = T_0 + r t$)</li><li>Penggunaan langsung waktu retensi ($t_R$) atau suhu elusi tanpa logaritma</li><li>Standar emas pelaporan basis data flavor dan minyak atsiri</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks retensi linear (LRI atau $I^T$) menempatkan analit secara linear di antara dua n-alkana berurutan $z$ dan $z+1$ ($t_{R,z} < t_{R,X} < t_{R,z+1}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$I^T = 100 z + 100 \frac{t_{R,X} - t_{R,z}}{t_{R,z+1} - t_{R,z}}$ ($t_{R,z+1} > t_{R,z}$). Pastikan alkana dan sampel dianalisis pada program suhu identik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada program suhu linear, alkana $\mathrm{C}_{12}$ keluar di 10,00 menit, $\mathrm{C}_{13}$ di 12,50 menit, dan analit terelusi di 11,00 menit. Diperoleh $I^T = 1200 + 100 \times (1{,}00 / 2{,}50) = 1240$. Latihan: Hitung $I^T$ untuk analit di 12,00 menit pada pasangan alkana yang sama.</p>
<h4>Batas Cakupan</h4><p>Hanya akurat pada segmen program suhu linear tunggal tanpa *hold* di tengah pasangan alkana. Sumber: van den Dool &amp; Kratz (1963).</p>
<h4>Keterkaitan</h4><p>LRI menjadi kunci identifikasi komponen minyak atsiri pada Bab 19.B.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus Kováts logaritmik pada data program suhu sehingga nilai indeks meleset dari pustaka LRI.</p>
</details>
<details><summary><h3>C. Faktor yang memengaruhi presisi indeks retensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi pengaruh polaritas fasa diam, tebal film, dan laju pemanasan terhadap pergeseran indeks retensi.</p>
<h4>Poin bahasan</h4><ul><li>Perubahan suhu atau laju pemanasan menggeser $I$ sebesar beberapa unit (terutama senyawa polar)</li><li>Pengaruh merek kolom dan usia kolom terhadap aktivitas permukaan</li><li>Toleransi pencocokan pustaka lazim: $\pm 5$ hingga $\pm 15$ unit indeks</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selisih terhadap nilai pustaka ialah $\Delta I = |I_{\mathrm{ukur}} - I_{\mathrm{pustaka}}|$. Nilai kecil mendukung kecocokan identitas bila tipe fasa diam sama.</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta I = |I_{\mathrm{ukur}} - I_{\mathrm{pustaka}}|$. Catat jenis fasa diam (misal DB-5 vs DB-Wax) setiap melaporkan indeks.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Senyawa geraniol memiliki pustaka $I = 1255$ di kolom -5 dan $I = 1850$ di kolom Wax. Hasil ukur di kolom -5 sebesar $1259$ memberi $\Delta I = 4$ unit (cocok kuat), sedangkan membandingkan ke kolom Wax memberi selisih keliru 591 unit. Latihan: Mengapa ko-injeksi deret alkana bersama sampel kadang lebih presisi dibanding injeksi terpisah?</p>
<h4>Batas Cakupan</h4><p>Pencocokan indeks tetap bukan bukti tunggal tanpa konfirmasi spektrum atau standar. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Indeks retensi melengkapi informasi spektrum GC-MS pada Bab 14.F.</p>
<h4>Kesalahan umum</h4><p>Membandingkan nilai $I$ yang diukur di kolom polar PEG terhadap tabel pustaka kolom nonpolar DB-1.</p>
</details>
<details><summary><h3>D. Skala alternatif: FAME dan indeks berbasis senyawa referensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kapan skala alternatif seperti ester metil asam lemak (FAME) atau *relative retention time* (RRT) dipilih.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan FAME untuk kolom polar tinggi (misal Wax) di mana alkana sangat lemah tertahan</li><li>Penggunaan *relative retention time* (RRT) terhadap satu standar internal stabil</li><li>Keterbatasan RRT pada analisis rentang titik didih lebar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu retensi relatif didefinisikan sebagai $\mathrm{RRT} = t_{R,X} / t_{R,\mathrm{IS}}$ ($t_{R,\mathrm{IS}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{RRT} = \frac{t_{R,X}}{t_{R,\mathrm{IS}}}$ ($t_{R,\mathrm{IS}} > 0$). Bandingkan dengan $\mathrm{RRT}$ standar autentik pada batch yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Standar internal terelusi di $t_{R,\mathrm{IS}} = 5{,}00$ menit dan analit di $t_{R,X} = 6{,}25$ menit, memberi $\mathrm{RRT} = 1{,}250$. Bila standar autentik memberi $\mathrm{RRT} = 1{,}248$, selisih relatifnya hanya $+0{,}16\%$. Latihan: Kapan deret n-alkana sulit dipakai untuk mengukur indeks pada kolom PEG?</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas skala indeks khusus analisis bahan bakar PIONA. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>RRT berperan sentral dalam identifikasi alkohol darah Bab 17.B.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan nilai RRT tetap konstan saat suhu atau laju alir kolom diubah drastis.</p>
</details>
<details><summary><h3>E. Pemanfaatan indeks retensi untuk penyaringan kandidat isomer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan data indeks retensi dan informasi tambahan untuk membedakan isomer struktural berdekatan.</p>
<h4>Poin bahasan</h4><ul><li>Banyak isomer terpena memiliki spektrum massa hampir identik namun LRI berbeda jelas</li><li>Penyaringan daftar kandidat hasil pencarian perpustakaan otomatis</li><li>Penyusunan tabel bukti identifikasi ganda (LRI + konfirmasi ortogonal)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Skor konsistensi gabungan menurunkan probabilitas kandidat jika $\Delta I > \tau_I$ (misal $\tau_I = 20$ unit pada kolom sejenis).</p>
<h4>Rumus &amp; prosedur</h4><p>Kriteria lolos: $|I_{\mathrm{ukur}} - I_{\mathrm{pustaka}}| \le \tau_I$. Urutkan kandidat dengan $\Delta I$ terkecil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua isomer monoterpena (misal $\alpha$-pinena $I = 939$ dan $\beta$-pinena $I = 979$ di kolom -5) sama-sama memiliki spektrum mirip. Bila sampel terukur $I = 941$, $\Delta I$ adalah $2$ untuk $\alpha$-pinena vs $38$ untuk $\beta$-pinena, menyingkirkan kandidat yang salah. Latihan: Sebutkan dua sumber ketidakpastian saat memakai LRI literatur lama.</p>
<h4>Batas Cakupan</h4><p>Konfirmasi stereoisomer optis memerlukan kolom kiral terpisah. Sumber: van den Dool &amp; Kratz (1963).</p>
<h4>Keterkaitan</h4><p>Penggabungan LRI dengan spektrum diterapkan penuh pada analisis minyak atsiri Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan LRI 50 unit hanya karena skor kemiripan spektrum terlihat tinggi.</p>
</details>
</details>

<details><summary><h2>Bab 11: Detektor Ionisasi Nyala (FID) dan Respons Berbasis Karbon</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip ionisasi nyala hidrogen-udara, respons massa karbon, optimasi laju alir gas, rentang linier dinamis, dan keterbatasan analit tanpa ikatan C-H.</p>
<details><summary><h3>A. Mekanisme ionisasi nyala hidrogen-udara dan kolektor arus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan reaksi pembentukan ion dari senyawa organik di nyala FID dan mengonversi arus puncak menjadi laju massa karbon.</p>
<h4>Poin bahasan</h4><ul><li>Pembakaran efluen kolom pada nyala hidrogen-udara di suhu sekitar 2000 K</li><li>Pembentukan radikal CH dan ion primer CHO+ melalui reaksi kemionisasi</li><li>Pengumpulan ion oleh elektrode kolektor berpolaritas dan penguatan elektrometri</li></ul>
<h4>Definisi &amp; notasi</h4><p>Detektor ionisasi nyala (FID) adalah detektor peka massa (mass-sensitive) destruktif yang menghasilkan arus ion sebanding dengan laju aliran massa karbon tereduksi ($\dot{m}_C$) per satuan waktu ($\mathrm{A} = S_m \cdot \dot{m}_C$).</p>
<h4>Rumus &amp; prosedur</h4><p>$I = F \cdot \eta_{ion} \cdot \dot{n}_C = S_m \cdot \frac{m_C}{\Delta t}$ ($\Delta t > 0$), dengan efisiensi ionisasi khas $\eta_{ion} \approx 10^{-6}$ hingga $10^{-5}$ ion per atom karbon dan $F = 96485\,\mathrm{C\,mol^{-1}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika puncak oktana menghasilkan muatan total $Q = 1{,}5 \times 10^{-7}\,\mathrm{C}$ dalam lebar basis $\Delta t = 3{,}0\,\mathrm{s}$, maka arus rata-rata $I = 1{,}5 \times 10^{-7} / 3{,}0 = 5{,}0 \times 10^{-8}\,\mathrm{A}$ ($50\,\mathrm{nA}$). Latihan: Hitung muatan total bila arus rata-rata $12\,\mathrm{pA}$ berlangsung selama $4{,}5\,\mathrm{s}$.</p>
<h4>Batas Cakupan</h4><p>Tidak memberi respons bermakna terhadap gas anorganik ($\mathrm{N_2, O_2, CO, CO_2, H_2O}$). Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Prinsip arus berbasis karbon mendasari faktor respons efektif ECN pada Bab 11.B.</p>
<h4>Kesalahan umum</h4><p>Menganggap FID sebagai detektor peka konsentrasi sehingga meningkatkan laju gas makeup dianggap menaikkan luas puncak.</p>
</details>
<details><summary><h3>B. Faktor respons karbon efektif (ECN) dan respons heteroatom</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi perbandingan respons FID antar-senyawa organik dari jumlah karbon efektif (ECN) masing-masing gugus fungsi.</p>
<h4>Poin bahasan</h4><ul><li>Kontribusi penuh (+1,0) untuk karbon alifatik, aromatik, dan alkena</li><li>Penurunan kontribusi akibat atom oksigen (alkohol primer +0,5; karbonil 0,0)</li><li>Penggunaan ECN untuk estimasi kuantifikasi ketika standar murni belum tersedia</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan karbon efektif ($\mathrm{ECN}$) adalah jumlah atom karbon teoretis yang memberi respons setara alkana pada FID, sedangkan respons molar relatif berbanding lurus dengan nilai $\mathrm{ECN}$ ($\mathrm{ECN} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$R_m = \frac{\mathrm{ECN}_i}{\mathrm{ECN}_{ref}}$, dan faktor respons massa $R_w = \frac{\mathrm{ECN}_i / M_i}{\mathrm{ECN}_{ref} / M_{ref}}$ ($M_i, M_{ref}, \mathrm{ECN}_{ref} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk etanol ($\mathrm{CH_3CH_2OH}$, $M = 46{,}07\,\mathrm{g/mol}$, $\mathrm{ECN} = 1{,}0 + 0{,}5 = 1{,}5$) terhadap heksana ($M = 86{,}18\,\mathrm{g/mol}$, $\mathrm{ECN} = 6{,}0$), maka $R_w = (1{,}5/46{,}07)/(6{,}0/86{,}18) = 0{,}468$. Latihan: Hitung $R_w$ aseton ($M = 58{,}08$, $\mathrm{ECN} = 2{,}0$) terhadap heptana ($M = 100{,}21$, $\mathrm{ECN} = 7{,}0$).</p>
<h4>Batas Cakupan</h4><p>Nilai ECN gugus terhalogenasi dan bernitrogen bergantung pada geometri jet FID tertentu. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Perbedaan $R_w$ antar-analit mengharuskan koreksi faktor respons dalam metode standar internal Bab 15.B.</p>
<h4>Kesalahan umum</h4><p>Menyamakan persen luas puncak FID langsung dengan persen massa untuk sampel yang mengandung alkohol atau ester.</p>
</details>
<details><summary><h3>C. Optimasi laju alir hidrogen, udara, gas makeup, dan suhu detektor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan rasio laju alir gas pembakaran dan suhu badan FID yang memaksimalkan rasio sinyal terhadap derau (S/N).</p>
<h4>Poin bahasan</h4><ul><li>Rasio optimal hidrogen terhadap udara sekitar 1:10 (misalnya 30 mL/menit H2 dan 300 mL/menit udara)</li><li>Peran gas makeup (N2 atau He) menjaga total aliran jet sekitar 30-45 mL/menit pada kolom kapiler</li><li>Suhu detektor minimal 20-30 C di atas suhu akhir oven untuk mencegah kondensasi uap air</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio sinyal terhadap derau ($\mathrm{S/N}$) didefinisikan sebagai perbandingan tinggi sinyal puncak bersih ($S$) terhadap simpangan baku derau garis dasar ($N_{rms} > 0$), atau $N_{p-p}/5$.</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{S/N} = \frac{S}{N_{rms}}$, dengan rasio volumetrik $\frac{Q_{udara}}{Q_{H_2}} \approx 10$ dan $Q_{total} = Q_{kolom} + Q_{makeup}$ ($Q_{H_2} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom kapiler beroperasi pada $Q_{kolom} = 1{,}5\,\mathrm{mL/menit}$ dengan target $Q_{total} = 30\,\mathrm{mL/menit}$ dan $Q_{H_2} = 30\,\mathrm{mL/menit}$. Maka $Q_{makeup} = 30 - 1{,}5 = 28{,}5\,\mathrm{mL/menit}$ dan $Q_{udara} = 10 \times 30 = 300\,\mathrm{mL/menit}$. Latihan: Jika $Q_{H_2} = 35\,\mathrm{mL/menit}$ dan $Q_{kolom} = 2{,}2\,\mathrm{mL/menit}$, tentukan $Q_{udara}$ dan $Q_{makeup}$ agar $Q_{total} = 35\,\mathrm{mL/menit}$.</p>
<h4>Batas Cakupan</h4><p>Penggunaan gas nitrogen sebagai makeup memberi puncak sedikit lebih tinggi dibanding helium pada banyak jet FID. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Optimasi aliran makeup juga memengaruhi kinerja detektor TCD Bab 12.B dan ECD Bab 13.B.</p>
<h4>Kesalahan umum</h4><p>Menetapkan suhu FID di bawah 150 C sehingga uap air hasil pembakaran mengembun dan memicu lonjakan derau.</p>
</details>
<details><summary><h3>D. Rentang linier dinamis, batas deteksi, dan derau garis dasar FID</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung batas deteksi minimum (MDL) berbasis laju massa dan menilai rentang linier dinamis (LDR) FID.</p>
<h4>Poin bahasan</h4><ul><li>Rentang linier dinamis FID mencapai 6 hingga 7 orde besaran ($10^6-10^7$)</li><li>Batas deteksi khas pada kisaran 1-10 pg karbon per detik</li><li>Evaluasi sumber derau dari kontaminasi hidrokarbon pada gas pembawa dan bleeding kolom</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rentang linier dinamis ($\mathrm{LDR}$) adalah rasio antara batas atas linearitas ($C_{UL}$ atau laju massa tertinggi dalam toleransi $\pm 5\%$) terhadap batas deteksi ($\mathrm{MDL} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{LDR} = \frac{C_{UL}}{\mathrm{MDL}}$ dan laju deteksi minimum $\mathrm{MDQ} = \frac{2 \cdot N_{p-p} \cdot m_i}{S}$ ($S > 0$, kriteria S/N = 2 atau 3 sesuai protokol).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Injeksi $m_i = 100\,\mathrm{pg}$ karbon menghasilkan puncak $S = 240\,\mathrm{pA}$ di atas derau puncak-ke-puncak $N_{p-p} = 0{,}8\,\mathrm{pA}$. Pada kriteria $\mathrm{S/N} = 3$, $\mathrm{MDQ} = 3 \times 0{,}8 \times 100 / 240 = 1{,}0\,\mathrm{pg}$. Latihan: Hitung orde besaran LDR jika $\mathrm{MDQ} = 2\,\mathrm{pg}$ dan batas atas linier adalah $10\,\mu\mathrm{g}$.</p>
<h4>Batas Cakupan</h4><p>Pada beban puncak sangat tinggi, penipisan oksigen lokal di nyala menurunkan kemiringan kurva. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Definisi $\mathrm{MDL}$ dan $\mathrm{LDR}$ dipakai ulang pada validasi metode kuantitatif Bab 20.E.</p>
<h4>Kesalahan umum</h4><p>Melaporkan batas deteksi dalam satuan konsentrasi (ppm) tanpa menyebutkan volume injeksi dan rasio split.</p>
</details>
<details><summary><h3>E. Keterbatasan FID, analisis formaldehida/CO, dan perawatan jet</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi analit tak terdeteksi FID dan menghitung kebutuhan arus pemeliharaan serta metode metanisasi.</p>
<h4>Poin bahasan</h4><ul><li>Tidak merespons CO, CO2, H2O, NH3, NOx, H2S, dan CS2 secara langsung</li><li>Penggunaan reaktor metanisasi (katalis Ni, 350-400 C) untuk mengonversi CO/CO2 menjadi metana</li><li>Prosedur pembersihan jet tersumbat dan pemeriksaan kopling silika leburan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi konversi metanisasi ($\eta_{met}$) adalah fraksi mol CO atau $\mathrm{CO_2}$ yang tereduksi sempurna menjadi $\mathrm{CH_4}$ di atas katalis nikel berhidrogen ($n_{in} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\eta_{met} = \frac{n_{CH_4,keluar}}{n_{CO_2,masuk}} \times 100\%$ ($n_{CO_2,masuk} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gas kalibrasi berisi $100\,\mathrm{ppm}$ $\mathrm{CO_2}$ melewati metanizer dan menghasilkan sinyal setara $96{,}5\,\mathrm{ppm}$ $\mathrm{CH_4}$, sehingga $\eta_{met} = (96{,}5/100) \times 100\% = 96{,}5\%$. Latihan: Jika respons FID untuk $50\,\mathrm{ppm}$ CO setelah metanisasi setara $47{,}0\,\mathrm{ppm}$ $\mathrm{CH_4}$, hitung efisiensi konversinya.</p>
<h4>Batas Cakupan</h4><p>Metanizer mudah teracuni oleh senyawa belerang, halogen, dan hidrokarbon berat. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Bila metanisasi tidak tersedia, analisis gas permanen dialihkan ke detektor TCD pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memasukkan sampel berpelarut kloroform pekat ke FID secara rutin sehingga terbentuk endapan HCl dan silika di jet.</p>
</details>
</details>

<details><summary><h2>Bab 12: Detektor Konduktivitas Termal (TCD) dan Analisis Gas Permanen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jembatan Wheatstone, sifat termal gas pembawa, desain sel tunggal vs ganda, sensitivitas konsentrasi, dan penerapan pada gas permanen.</p>
<details><summary><h3>A. Prinsip jembatan Wheatstone dan konduktivitas termal gas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung selisih konduktivitas termal antara analit dan gas pembawa serta perubahan resistansi filamen TCD.</p>
<h4>Poin bahasan</h4><ul><li>Keseimbangan jembatan Wheatstone saat keempat filamen dialiri gas pembawa murni</li><li>Pendinginan filamen lebih lambat saat analit berkonduktivitas termal rendah lewat</li><li>Perubahan suhu filamen mengubah resistansi listrik dan tegangan keluaran</li></ul>
<h4>Definisi &amp; notasi</h4><p>Detektor konduktivitas termal (TCD) adalah detektor universal tak destruktif peka konsentrasi yang mengukur selisih konduktivitas termal ($\lambda_m - \lambda_g$) antara campuran gas efluen dan gas pembawa murni.</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta R = R_0 \alpha_R \Delta T$ dan $\Delta T \propto \frac{P_{listrik}(\lambda_g - \lambda_m)}{\lambda_g^2}$ ($\lambda_g > 0$), dengan koefisien suhu resistansi filamen $\alpha_R$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada 100 C, konduktivitas termal He adalah $\lambda_{He} = 0{,}177\,\mathrm{W/(m\cdot K)}$ dan $\mathrm{N_2}$ adalah $\lambda_{N_2} = 0{,}031\,\mathrm{W/(m\cdot K)}$. Selisihnya $\Delta\lambda = 0{,}177 - 0{,}031 = 0{,}146\,\mathrm{W/(m\cdot K)}$ (sinyal positif kuat). Latihan: Hitung $\Delta\lambda$ untuk $\mathrm{CO_2}$ ($\lambda = 0{,}022\,\mathrm{W/(m\cdot K)}$) terhadap He pada 100 C.</p>
<h4>Batas Cakupan</h4><p>Sensitivitas TCD sekitar 1000 kali lebih rendah dibanding FID untuk senyawa hidrokarbon. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Sifat universal TCD melengkapi keterbatasan FID pada gas anorganik di Bab 11.E.</p>
<h4>Kesalahan umum</h4><p>Menyalakan arus filamen TCD sebelum aliran gas pembawa terverifikasi sehingga filamen terbakar akibat oksigen.</p>
</details>
<details><summary><h3>B. Pemilihan gas pembawa (He vs H2 vs N2) dan efek puncak terbalik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan gas pembawa optimal agar seluruh analit menghasilkan sinyal searah dengan sensitivitas tinggi.</p>
<h4>Poin bahasan</h4><ul><li>Helium dan hidrogen memberi selisih konduktivitas terbesar terhadap hampir semua gas</li><li>Anomali puncak negatif hidrogen ketika memakai helium sebagai gas pembawa pada suhu tertentu</li><li>Penggunaan nitrogen atau argon sebagai gas pembawa khusus untuk kuantifikasi hidrogen</li></ul>
<h4>Definisi &amp; notasi</h4><p>Puncak terbalik (negative peak) terjadi ketika konduktivitas termal campuran analit-pembawa lebih tinggi daripada gas pembawa murni ($\lambda_m > \lambda_g$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta\lambda = \lambda_g - \lambda_{analit}$ (tanda positif untuk puncak normal; tanda negatif membalik polaritas tegangan jembatan).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat menganalisis gas $\mathrm{H_2}$ ($\lambda = 0{,}220\,\mathrm{W/(m\cdot K)}$) memakai gas pembawa Ar ($\lambda = 0{,}021\,\mathrm{W/(m\cdot K)}$), selisih mutlaknya $|\Delta\lambda| = 0{,}199\,\mathrm{W/(m\cdot K)}$, jauh lebih besar dibanding memakai He ($|0{,}177 - 0{,}220| = 0{,}043\,\mathrm{W/(m\cdot K)}$). Latihan: Bandingkan $|\Delta\lambda|$ untuk $\mathrm{O_2}$ ($\lambda = 0{,}032\,\mathrm{W/(m\cdot K)}$) bila menggunakan pembawa He vs Ar.</p>
<h4>Batas Cakupan</h4><p>Penggunaan $\mathrm{H_2}$ sebagai gas pembawa memerlukan sensor kebocoran oven sesuai prosedur keselamatan. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Sifat gas pembawa juga memengaruhi kurva efisiensi van Deemter pada Bab 2.C.</p>
<h4>Kesalahan umum</h4><p>Memakai helium untuk mengukur jejak hidrogen 0,1-1% tanpa menyadari gejala puncak berbentuk huruf W.</p>
</details>
<details><summary><h3>C. Sensitivitas peka konsentrasi, volume sel, dan efek laju alir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa luas puncak TCD berbanding terbalik dengan laju alir gas pembawa total ($Q_{total}$).</p>
<h4>Poin bahasan</h4><ul><li>Luas puncak TCD mengikuti hubungan $A = S_c \cdot m / Q_{total}$</li><li>Pengecilan volume sel TCD (di bawah 50 uL) untuk kompatibilitas kolom kapiler</li><li>Penggunaan sel tunggal dengan switching referensi guna meminimalkan pergeseran garis dasar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Detektor peka konsentrasi memberikan respons sesaat sebanding dengan konsentrasi analit ($C = m / V$), sehingga integral luas puncak terhadap waktu berbanding terbalik dengan laju alir ($Q_{total} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$A_{TCD} = \frac{S_c \cdot m}{Q_{total}}$ ($Q_{total} > 0$), dengan faktor sensitivitas konsentrasi $S_c$ (satuan $\mathrm{mV\cdot mL\,mg^{-1}}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Injeksi $1{,}0\,\mathrm{mg}$ $\mathrm{N_2}$ pada $Q_{total} = 20\,\mathrm{mL/menit}$ menghasilkan luas puncak $A = 450\,\mathrm{mV\cdot s}$. Jika laju alir dinaikkan menjadi $30\,\mathrm{mL/menit}$ pada kondisi tetap, maka $A_{baru} = 450 \times (20/30) = 300\,\mathrm{mV\cdot s}$. Latihan: Hitung luas puncak jika laju alir diturunkan menjadi $15\,\mathrm{mL/menit}$.</p>
<h4>Batas Cakupan</h4><p>Pada pemrograman suhu, stabilitas tekanan dan aliran elektronik (EPC) wajib dijaga untuk menahan drift. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Berbeda dari FID peka massa (Bab 11.A), TCD membutuhkan kendali laju alir tetap selama kalibrasi (Bab 15).</p>
<h4>Kesalahan umum</h4><p>Membandingkan luas puncak sampel dan standar yang diukur pada laju alir gas pembawa berbeda.</p>
</details>
<details><summary><h3>D. Faktor respons relatif TCD dan kuantifikasi gas permanen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung komposisi persen mol/volume campuran gas permanen menggunakan faktor respons molar TCD.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan faktor respons molar antar-gas (H2, O2, N2, CH4, CO, CO2)</li><li>Penggunaan normalisasi terkoreksi faktor respons untuk campuran gas kering</li><li>Evaluasi batas deteksi TCD khas di rentang 10-100 ppmv</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor respons molar relatif TCD ($f_i$) menyatakan perbandingan rasio luas puncak terhadap mol gas $i$ terhadap gas referensi seperti metana atau benzena ($A_i/n_i > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$x_i = \frac{A_i / f_i}{\sum_j (A_j / f_j)} \times 100\%$ ($\sum_j (A_j / f_j) > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Campuran gas memberi $A_{N_2} = 420$ ($f_{N_2} = 1{,}00$) dan $A_{CO_2} = 360$ ($f_{CO_2} = 1{,}20$). Nilai terkoreksi: $\mathrm{N_2} = 420$, $\mathrm{CO_2} = 300$, jumlah $= 720$. Maka $x_{N_2} = 58{,}3\%$ dan $x_{CO_2} = 41{,}7\%$. Latihan: Tambahkan komponen $\mathrm{CH_4}$ ($A = 180, f = 0{,}90$) lalu hitung ulang persen mol ketiga gas.</p>
<h4>Batas Cakupan</h4><p>Faktor respons literatur hanya berlaku pada jenis gas pembawa dan suhu blok TCD yang sama. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Kolom saringan molekuler dan PLOT yang menyuplai gas permanen ke TCD dibahas pada Bab 5.A dan Bab 6.D.</p>
<h4>Kesalahan umum</h4><p>Menganggap seluruh komponen gas permanen memiliki faktor respons 1,00 sehingga persen $\mathrm{CO_2}$ meleset.</p>
</details>
<details><summary><h3>E. Oksidasi filamen, pelestarian suhu blok, dan konfigurasi TCD-FID seri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang rangkaian seri TCD-FID tanpa menimbulkan tekanan balik berlebih dan menjaga umur filamen.</p>
<h4>Poin bahasan</h4><ul><li>Pemasangan TCD tak destruktif selalu di hulu detektor destruktif (FID)</li><li>Penggunaan suhu filamen 50-100 C di atas suhu blok untuk menjaga linearitas dan mencegah oksidasi</li><li>Deteksi kebocoran udara melalui sinyal dasar tinggi dan pemendekan umur filamen tungsten-renium</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas atas tekanan balik antar-detektor seri ($\Delta P_{seri}$) adalah selisih tekanan efluen keluar TCD terhadap tekanan masuk FID yang tidak boleh mengganggu profil aliran kolom ($Q_{TCD} = Q_{kolom} + Q_{makeup}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta P_{seri} = P_{keluar,TCD} - P_{masuk,FID}$, dengan syarat volume mati penghubung $V_{mati} < 0{,}1\,V_{puncak}$ agar resolusi terjaga.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika lebar volume puncak terkecil $V_{puncak} = 800\,\mu\mathrm{L}$, maka pipa penghubung TCD-ke-FID berdiameter dalam $d_c = 0{,}53\,\mathrm{mm}$ sepanjang $L = 20\,\mathrm{cm}$ memiliki $V_{mati} = \pi (0{,}0265)^2 (20) = 0{,}044\,\mathrm{mL} = 44\,\mu\mathrm{L} < 80\,\mu\mathrm{L}$ (memenuhi). Latihan: Hitung volume mati maksimum untuk $V_{puncak} = 400\,\mu\mathrm{L}$.</p>
<h4>Batas Cakupan</h4><p>Jangan menghubungkan TCD dengan kolom kapiler ultra-sempit tanpa gas makeup yang memadai. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Integrasi seri TCD-FID menyatukan kemampuan Bab 11 dan Bab 12 dalam satu injeksi tunggal.</p>
<h4>Kesalahan umum</h4><p>Memasang FID di depan TCD atau menggunakan pipa penghubung terlalu lebar yang menyebabkan pelebaran puncak parah.</p>
</details>
</details>

<details><summary><h2>Bab 13: Detektor Tangkapan Elektron (ECD) untuk Senyawa Terhalogenasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sumber beta Ni-63, mekanisme penangkapan elektron termal, mode arus konstan berpulsa, rentang linier terbatas, dan aspek proteksi radiasi.</p>
<details><summary><h3>A. Sumber radioaktif Ni-63 dan mekanisme penangkapan elektron</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan terbentuknya elektron termal di sel ECD dan penurunan arus berdiri akibat analit elektrofilik.</p>
<h4>Poin bahasan</h4><ul><li>Emisi partikel beta energi rendah dari lapisan foil Ni-63 (sekitar 10-15 mCi)</li><li>Ionisasi gas makeup (N2 atau argon-metana P-5) menghasilkan plasma elektron termal</li><li>Pengikatan elektron oleh gugus elektronegatif (Cl, Br, F, nitro) membentuk ion negatif lambat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Detektor tangkapan elektron (ECD) adalah detektor selektif tak destruktif yang mengukur penurunan arus elektron berdiri ($I_0 - I$) saat molekul elektrofilik ($AB$) menangkap elektron termal ($e^-$).</p>
<h4>Rumus &amp; prosedur</h4><p>$I = I_0 \exp(-K_{ECD} \cdot C)$ (mode DC klasik, $I_0 > 0$), atau laju penangkapan $R_c = k_e [AB][e^-]$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika arus berdiri $I_0 = 5{,}0\,\mathrm{nA}$ turun menjadi $I = 3{,}5\,\mathrm{nA}$ ketika analit lewat, maka penurunan arus relatif $(I_0 - I)/I_0 = (5{,}0 - 3{,}5)/5{,}0 = 0{,}30$ ($30\%$). Latihan: Hitung arus tersisa $I$ bila $I_0 = 4{,}0\,\mathrm{nA}$, $K_{ECD} = 0{,}25\,\mathrm{L/\mu g}$, dan $C = 2{,}0\,\mu\mathrm{g/L}$.</p>
<h4>Batas Cakupan</h4><p>Respons sangat selektif terhadap senyawa terhalogenasi dan nitroaromatik; nyaris buta terhadap alkana jenuh. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Sensitivitas tinggi ECD terhadap organoklorin dimanfaatkan langsung pada analisis residu pestisida Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menganggap ECD memiliki respons merata untuk semua pestisida termasuk senyawa tanpa gugus elektrofilik.</p>
</details>
<details><summary><h3>B. Mode arus konstan frekuensi berpulsa (constant current ECD)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara modulasi frekuensi pulsa memperluas rentang linier ECD dari $10^2$ menjadi sekitar $10^4$.</p>
<h4>Poin bahasan</h4><ul><li>Pengaturan pulsa tegangan untuk menjaga arus elektron rata-rata tetap konstan</li><li>Kenaikan frekuensi pulsa ($f$) secara proporsional saat analit menangkap elektron</li><li>Perbandingan gas makeup nitrogen murni terhadap campuran P-5 (95% Ar / 5% CH4)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada mode arus konstan berpulsa, selisih frekuensi pulsa ($\Delta f = f - f_0$) menjadi sinyal keluaran yang sebanding dengan konsentrasi analit elektrofilik.</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta f = f - f_0 = S_f \cdot C$ (berlaku selama $\Delta f$ belum mencapai frekuensi batas jenuh $f_{maks}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Frekuensi dasar $f_0 = 500\,\mathrm{Hz}$ meningkat menjadi $f = 2900\,\mathrm{Hz}$ pada standar lindan $10\,\mathrm{pg}$. Maka $\Delta f = 2400\,\mathrm{Hz}$ dengan sensitivitas $S_f = 240\,\mathrm{Hz/pg}$. Latihan: Perkirakan frekuensi total $f$ untuk sampel berisi $4{,}5\,\mathrm{pg}$ lindan pada kondisi sama.</p>
<h4>Batas Cakupan</h4><p>Pemasukan pelarut berhalogen (seperti $\mathrm{CH_2Cl_2}$) memicu kejenuhan pulsa dan memperlama pemulihan dasar. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Pemilihan gas makeup tanpa oksigen dan uap air terhubung langsung ke perawatan gas Bab 20.B.</p>
<h4>Kesalahan umum</h4><p>Melarutkan sampel pestisida dalam diklorometana saat menganalisis menggunakan ECD.</p>
</details>
<details><summary><h3>C. Selektivitas struktural, suhu sel, dan batas deteksi femtogram</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pengaruh suhu sel terhadap mekanisme tangkapan disosiatif versus non-disosiatif serta batas deteksi ECD.</p>
<h4>Poin bahasan</h4><ul><li>Penangkapan non-disosiatif cenderung lebih peka pada suhu sel lebih rendah (250-280 C)</li><li>Penangkapan disosiatif (alkil halida) meningkat tajam pada suhu sel tinggi (300-350 C)</li><li>Batas deteksi dapat mencapai tingkat 10-100 femtogram untuk poliklorinasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor selektivitas ECD ($\mathrm{SF}$) terhadap senyawa pengganggu adalah rasio respons per massa analit target ($S_{target}$) terhadap respons per massa hidrokarbon ($S_{ref} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{SF} = \frac{S_{target}}{S_{ref}}$ ($S_{ref} > 0$); untuk senyawa poliklorinasi terhadap heksana, $\mathrm{SF}$ dapat melampaui $10^5$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $1\,\mathrm{pg}$ DDT menghasilkan sinyal $1200\,\mathrm{Hz}$ sedangkan $10\,\mathrm{ng}$ ($10^4\,\mathrm{pg}$) heksana menghasilkan sinyal $12\,\mathrm{Hz}$, maka $S_{DDT} = 1200\,\mathrm{Hz/pg}$, $S_{heksana} = 0{,}0012\,\mathrm{Hz/pg}$, dan $\mathrm{SF} = 1{,}0 \times 10^6$. Latihan: Hitung $\mathrm{SF}$ bila $2\,\mathrm{pg}$ aldrin memberi $800\,\mathrm{Hz}$ dan $1\,\mathrm{ng}$ oktana memberi $4\,\mathrm{Hz}$.</p>
<h4>Batas Cakupan</h4><p>Jangan mengoperasikan sel Ni-63 di atas batas suhu izin pabrikan (umumnya 350-400 C). Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Suhu sel juga menentukan stabilitas garis dasar saat analisis residu pestisida Bab 18.B.</p>
<h4>Kesalahan umum</h4><p>Menurunkan suhu sel terlalu rendah pada matriks kotor sehingga kontaminan mengembun pada foil radioaktif.</p>
</details>
<details><summary><h3>D. Rentang linier sempit, kalibrasi multipoint, dan gangguan matriks</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani ketidaklinieran kurva kalibrasi ECD melalui pengenceran terukur atau regresi kuadratik tervalidasi.</p>
<h4>Poin bahasan</h4><ul><li>Rentang linier ECD lebih sempit ($10^3-10^4$) dibanding FID ($10^7$)</li><li>Penggunaan uji deviasi residu untuk mendeteksi awal lengkungan kurva</li><li>Pengaruh kontaminan ko-elusi oksigen dan uap air terhadap sinyal negatif palsu</li></ul>
<h4>Definisi &amp; notasi</h4><p>Deviasi relatif linearitas ($\Delta_{lin}$) adalah selisih persentase respons standar tertinggi ($R_i$) terhadap nilai prediksi model garis lurus ($\hat{R}_i > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta_{lin} = \frac{R_i - \hat{R}_i}{\hat{R}_i} \times 100\%$ ($\hat{R}_i > 0$); umumnya batas penerimaan $\pm 10\%$ hingga $\pm 15\%$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Model linier memprediksi luas puncak $\hat{R} = 50000$ pada konsentrasi $200\,\mathrm{ng/mL}$, namun hasil ukur hanya $R = 42500$. Maka $\Delta_{lin} = (42500 - 50000)/50000 \times 100\% = -15{,}0\%$ (tanda awal kejenuhan). Latihan: Tentukan apakah titik dengan $R = 23800$ dan $\hat{R} = 25000$ lulus kriteria $\pm 10\%$.</p>
<h4>Batas Cakupan</h4><p>Jangan mengekstrapolasi konsentrasi sampel di luar titik standar tertinggi ECD. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Teknik kalibrasi multipoint dan pengenceran dibahas sistematis pada Bab 15.</p>
<h4>Kesalahan umum</h4><p>Memakai kurva kalibrasi satu titik pada ECD untuk rentang konsentrasi sampel tiga orde besaran.</p>
</details>
<details><summary><h3>E. Kepatuhan keselamatan radiasi, uji usap kebocoran, dan pembersihan termal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan uji usap (wipe test) berkala dan pemanggang termal (bake-out) detektor Ni-63 sesuai regulasi.</p>
<h4>Poin bahasan</h4><ul><li>Jadwal wajib uji usap kebocoran radiasi setiap 6 bulan oleh petugas berlisensi</li><li>Batas aktivitas lepas yang diizinkan (umumnya di bawah 0,005 uCi atau 185 Bq)</li><li>Pemulihan sensitivitas melalui bake-out pada suhu aman tanpa membongkar foil Ni-63</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peluruhan aktivitas sumber radioaktif Ni-63 mengikuti hukum eksponensial orde pertama terhadap waktu ($t$) dengan waktu paruh sekitar $t_{1/2} = 100{,}1\,\mathrm{tahun}$.</p>
<h4>Rumus &amp; prosedur</h4><p>$A(t) = A_0 \left(\frac{1}{2}\right)^{t / t_{1/2}}$ ($t_{1/2} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah detektor Ni-63 baru memiliki aktivitas awal $A_0 = 15{,}0\,\mathrm{mCi}$. Setelah beroperasi $t = 20\,\mathrm{tahun}$, aktivitas tersisa $A(20) = 15{,}0 \times 0{,}5^{20/100{,}1} = 15{,}0 \times 0{,}8707 = 13{,}06\,\mathrm{mCi}$. Latihan: Hitung aktivitas tersisa setelah $10\,\mathrm{tahun}$ jika $A_0 = 10{,}0\,\mathrm{mCi}$.</p>
<h4>Batas Cakupan</h4><p>Pembongkaran fisik sel Ni-63 dilarang keras bagi pengguna laboratorium tanpa izin badan pengawas nuklir. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Keandalan ECD yang terpelihara menekan waktu henti analisis residu Bab 18.</p>
<h4>Kesalahan umum</h4><p>Membersihkan bagian dalam sel Ni-63 secara mekanis dengan sikat kawat atau ultrasonik.</p>
</details>
</details>

<details><summary><h2>Bab 14: Detektor Khusus dan Antarmuka Dasar GC-MS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan detektor selektif nitrogen-fosfor (NPD), fotometrik nyala (FPD), fotoionisasi (PID), kemiluminesensi sulfur (SCD), serta prinsip antarmuka dasar GC-MS tanpa masuk ke detail fragmentasi spektrometri massa (dibahas di Buku 03).</p>
<details><summary><h3>A. Detektor nitrogen-fosfor (NPD) untuk senyawa organofosfat dan amina</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara manik alkali rubidium/sesium meningkatkan selektivitas terhadap atom N dan P.</p>
<h4>Poin bahasan</h4><ul><li>Pemanasan manik garam alkali silikat di aliran hidrogen rendah (sekitar 3 mL/menit)</li><li>Pembentukan ion CN- dan PO2- dari reaksi permukaan plasma termionik</li><li>Selektivitas tinggi terhadap pestisida organofosfat, karbamat, dan obat bernitrogen</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio selektivitas NPD ($\mathrm{SR}_{N/C}$ atau $\mathrm{SR}_{P/C}$) adalah perbandingan respons massa analit mengandung N atau P terhadap respons massa hidrokarbon.</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{SR}_{N/C} = \frac{R_N / m_N}{R_C / m_C}$ ($R_C > 0, m_N > 0, m_C > 0$); nilai khas mencapai $10^4$ untuk N dan $10^5$ untuk P.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Injeksi $10\,\mathrm{pg}$ malation (fosfor) memberi sinyal $500\,\mathrm{pA}$, sedangkan $100\,\mathrm{ng}$ ($10^5\,\mathrm{pg}$) oktana memberi sinyal $50\,\mathrm{pA}$. Maka $\mathrm{SR}_{P/C} = (500/10)/(50/10^5) = 50 / 0{,}0005 = 1{,}0 \times 10^5$. Latihan: Hitung $\mathrm{SR}_{N/C}$ jika $50\,\mathrm{pg}$ kafein memberi $200\,\mathrm{pA}$ dan $10\,\mathrm{ng}$ heksana memberi $4\,\mathrm{pA}$.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai pelarut bernitrogen (misalnya asetonitril) dalam volume besar saat analisis NPD. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Alternatif NPD sangat berguna untuk konfirmasi residu pestisida organofosfat pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menetapkan laju alir hidrogen NPD tinggi seperti FID sehingga nyala api terbuka terbentuk dan merusak manik.</p>
</details>
<details><summary><h3>B. Detektor fotometrik nyala (FPD) untuk sulfur dan fosfor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan mode linier fosfor dan mode kuadratik sulfur pada detektor fotometrik nyala.</p>
<h4>Poin bahasan</h4><ul><li>Pembakaran efluen pada nyala hidrogen-udara kaya hidrogen</li><li>Penggunaan filter optik 394 nm untuk emisi S2* dan 526 nm untuk emisi HPO*</li><li>Efek peredaman (quenching) emisi akibat ko-elusi hidrokarbon dalam jumlah besar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Respons FPD untuk fosfor bersifat linier terhadap konsentrasi ($I_P \propto [\mathrm{P}]^1$), sedangkan respons sulfur bersifat kuadratik karena pembentukan spesies dimer $\mathrm{S_2^*}$ ($I_S \propto [\mathrm{S}]^n, n \approx 2$).</p>
<h4>Rumus &amp; prosedur</h4><p>$I_S = k_S [\mathrm{S}]^n$ ($n \approx 1{,}8\text{–}2{,}0$), sehingga $\log I_S = \log k_S + n \log [\mathrm{S}]$ ($[\mathrm{S}] > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada $n = 2{,}0$, jika konsentrasi $\mathrm{H_2S}$ naik dari $5\,\mathrm{ppm}$ ke $15\,\mathrm{ppm}$ (faktor 3), maka intensitas sinyal naik sebesar $3^2 = 9$ kali lipat. Latihan: Jika $n = 1{,}9$ dan konsentrasi sulfur naik 4 kali, berapa faktor kenaikan intensitas FPD?</p>
<h4>Batas Cakupan</h4><p>Kalibrasi sulfur wajib dilakukan secara log-log atau dengan kurva non-linier multipoint. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Untuk analisis jejak sulfur tanpa efek quenching, gunakan SCD pada Bab 14.D.</p>
<h4>Kesalahan umum</h4><p>Memakai regresi linier langsung pada luas puncak sulfur FPD sehingga kuantifikasi meleset tajam.</p>
</details>
<details><summary><h3>C. Detektor fotoionisasi (PID) untuk hidrokarbon aromatik dan alkena</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih energi lampu UV (9,5; 10,6; atau 11,7 eV) berdasarkan energi ionisasi (IE) analit target.</p>
<h4>Poin bahasan</h4><ul><li>Ionisasi lunak tak destruktif oleh foton ultraviolet vakum melewati jendela MgF2 atau LiF</li><li>Penggunaan lampu 10,6 eV sebagai pilihan serbaguna untuk BTEX dan pelarut organik</li><li>Pemasangan PID seri di hulu FID untuk membedakan aromatik terhadap alifatik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fotoionisasi terjadi hanya apabila energi foton lampu UV ($h\nu$) lebih besar atau sama dengan energi ionisasi adiabatik molekul analit ($\mathrm{IE}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$h\nu \ge \mathrm{IE}_{analit}$, dengan hubungan panjang gelombang $\lambda\,(\mathrm{nm}) = \frac{1239{,}8}{E\,(\mathrm{eV})}$ ($E > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lampu PID berenergi $E = 10{,}6\,\mathrm{eV}$ memiliki panjang gelombang $\lambda = 1239{,}8 / 10{,}6 = 117{,}0\,\mathrm{nm}$. Benzena ($\mathrm{IE} = 9{,}24\,\mathrm{eV}$) terionisasi penuh, sedangkan metana ($\mathrm{IE} = 12{,}61\,\mathrm{eV}$) tidak terdeteksi. Latihan: Hitung panjang gelombang foton lampu $11{,}7\,\mathrm{eV}$ dan periksa apakah diklorometana ($\mathrm{IE} = 11{,}33\,\mathrm{eV}$) terionisasi.</p>
<h4>Batas Cakupan</h4><p>Jendela LiF lampu 11,7 eV sangat higroskopis dan umurnya lebih pendek dibanding MgF2. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Sifat tak destruktif PID memungkinkannya dipasangkan seri dengan FID seperti konfigurasi TCD-FID Bab 12.E.</p>
<h4>Kesalahan umum</h4><p>Memakai lampu 9,5 eV untuk mengukur senyawa alifatik pendek yang energi ionisasinya di atas 10 eV.</p>
</details>
<details><summary><h3>D. Detektor kemiluminesensi sulfur (SCD) dan respons ekuimolar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan respons linier ekuimolar sulfur SCD untuk analisis bahan bakar dan aroma sulfur.</p>
<h4>Poin bahasan</h4><ul><li>Pembakaran sempurna suhu tinggi (800 C) mengubah seluruh senyawa sulfur menjadi SO</li><li>Reaksi SO dengan ozon menghasilkan SO2* tereksitasi yang memancarkan foton biru-ungu</li><li>Bebas quenching hidrokarbon dengan rentang linier mencapai 4 hingga 5 orde besaran</li></ul>
<h4>Definisi &amp; notasi</h4><p>Respons ekuimolar sulfur berarti jumlah foton terdeteksi berbanding lurus hanya dengan jumlah mol atom sulfur ($n_S$), tidak bergantung pada struktur molekul asalnya.</p>
<h4>Rumus &amp; prosedur</h4><p>$\frac{A_1 / n_{S,1}}{A_2 / n_{S,2}} \approx 1{,}00$ ($n_{S,1}, n_{S,2} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $1{,}0\,\mathrm{nmol}$ tiofena ($1\,\mathrm{S}$) memberi luas $8000$, maka $1{,}0\,\mathrm{nmol}$ dimetil disulfida ($2\,\mathrm{S}$) memberi luas sekitar $2 \times 8000 = 16000$. Latihan: Perkirakan luas puncak $0{,}50\,\mathrm{nmol}$ senyawa beratom 3 sulfur pada kondisi sama.</p>
<h4>Batas Cakupan</h4><p>SCD memerlukan perawatan pompa vakum ozon dan pembersihan burner keramik berkala. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Keunggulan respons ekuimolar SCD mempermudah kuantifikasi senyawa volatil sulfur dalam profil aroma Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan SCD memberi respons sama untuk konsentrasi massa (ppm) padahal sifatnya ekuimolar terhadap atom sulfur.</p>
</details>
<details><summary><h3>E. Antarmuka dasar GC-MS: jalur transfer dan pembatasan laju alir vakum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung batas laju alir gas pembawa helium agar sistem pemompaan vakum sumber ion tetap stabil.</p>
<h4>Poin bahasan</h4><ul><li>Kopling langsung kolom kapiler ke ruang vakum melalui transfer line berpemanas</li><li>Kesetimbangan beban gas masuk (Q) dengan kecepatan pompa vakum (S) dan tekanan kerja (P)</li><li>Penggunaan suhu transfer line stabil (250-300 C) tanpa titik dingin (cold spot)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Antarmuka GC-MS adalah sambungan fisik berpemanas antara ujung keluar kolom kapiler dan sumber ion bertekanan rendah; prinsip spektrometri massa detail (fragmentasi, penganalisis massa, dan spektrum) dibahas di Buku 03.</p>
<h4>Rumus &amp; prosedur</h4><p>$P = \frac{Q_{gas}}{S_{pompa}}$ ($S_{pompa} > 0$), dengan $Q_{gas}$ dalam $\mathrm{Torr\cdot L\,s^{-1}}$ dan $S_{pompa}$ dalam $\mathrm{L\,s^{-1}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom mengalirkan $1{,}0\,\mathrm{mL/menit}$ gas He pada STP ($\approx 0{,}0127\,\mathrm{Torr\cdot L\,s^{-1}}$) ke ruang sumber dengan kecepatan pompa efektif $S_{pompa} = 250\,\mathrm{L\,s^{-1}}$. Tekanan vakum $P = 0{,}0127 / 250 = 5{,}1 \times 10^{-5}\,\mathrm{Torr}$. Latihan: Hitung tekanan ruang jika aliran dinaikkan menjadi $2{,}5\,\mathrm{mL/menit}$.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas fragmentasi EI/CI, quadrupole, TOF, maupun pustaka spektrum (lihat Buku 03). Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Batas laju alir vakum membatasi pilihan diameter dalam kolom kapiler Bab 5.C pada sistem GC-MS.</p>
<h4>Kesalahan umum</h4><p>Memasang kolom berdiameter besar ($0{,}53\,\mathrm{mm}$) langsung ke pompa turbomolekular kecil tanpa split efluen.</p>
</details>
<details><summary><h3>F. Kesesuaian pemilihan detektor terhadap target analit dan batasan buku</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih detektor GC optimal berdasarkan sifat kimia analit, selektivitas, batas deteksi, dan batas cakupan.</p>
<h4>Poin bahasan</h4><ul><li>FID sebagai pilihan utama untuk hidrokarbon dan senyawa organik umum</li><li>TCD untuk gas permanen dan konsentrasi tinggi (>100 ppm)</li><li>ECD, NPD, FPD, dan SCD untuk analisis jejak spesifik unsur</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kebutuhan sensitivitas ($\mathrm{SF}_{layak}$) membandingkan konsentrasi terendah sampel ($C_{min}$) terhadap batas deteksi detektor ($\mathrm{MDL} > 0$) guna memilih detektor layak.</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{SF}_{layak} = \frac{C_{min}}{\mathrm{MDL}} \ge 10$ untuk kuantifikasi yang stabil (LOQ $\approx 10\times$ MDL).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika target analisis pestisida adalah $C_{min} = 0{,}5\,\mathrm{pg}$ per injeksi, maka ECD ($\mathrm{MDL} = 0{,}02\,\mathrm{pg}$) memberi rasio $0{,}5/0{,}02 = 25 \ge 10$ (layak), sedangkan TCD ($\mathrm{MDL} = 500\,\mathrm{pg}$) tidak layak. Latihan: Evaluasi kelayakan FID ($\mathrm{MDL} = 5\,\mathrm{pg}$) untuk analit dengan massa injeksi $30\,\mathrm{pg}$.</p>
<h4>Batas Cakupan</h4><p>Detail instrumentasi dan interpretasi spektrum MS berada di luar cakupan (dibahas di Buku 03). Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Pemilihan detektor ini mengarahkan strategi aplikasi Bab 17, 18, dan 19.</p>
<h4>Kesalahan umum</h4><p>Memilih satu detektor serba ada untuk semua matriks tanpa mempertimbangkan batas kuantifikasi regulasi.</p>
</details>
</details>

<details><summary><h2>Bab 15: Metode Kuantifikasi Kromatografi Gas dan Kalibrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik normalisasi luas, standar eksternal, standar internal, adisi standar, serta perhitungan ketidakpastian kalibrasi linier.</p>
<details><summary><h3>A. Normalisasi luas puncak dan faktor koreksi respons</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persen komposisi sampel murni melalui normalisasi luas puncak terkoreksi faktor respons.</p>
<h4>Poin bahasan</h4><ul><li>Asumsi seluruh komponen sampel terelusi dan terdeteksi dalam satu kromatogram</li><li>Penggunaan faktor koreksi respons (RF) untuk perbedaan kepekaan antar-analit</li><li>Penerapan umum pada minyak atsiri dan campuran pelarut organik murni</li></ul>
<h4>Definisi &amp; notasi</h4><p>Normalisasi luas puncak terkoreksi menghitung fraksi massa komponen $i$ dengan membagi luas puncaknya oleh faktor respons ($\mathrm{RF}_i$) lalu menormalkan terhadap total seluruh komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>$\%w_i = \frac{A_i / \mathrm{RF}_i}{\sum_{j=1}^n (A_j / \mathrm{RF}_j)} \times 100\%$ ($\mathrm{RF}_i > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Campuran etanol ($A = 4000, \mathrm{RF} = 0{,}50$) dan heksana ($A = 12000, \mathrm{RF} = 1{,}00$) memberi nilai terkoreksi $8000$ dan $12000$ (total $20000$). Maka $\%w_{etanol} = 40{,}0\%$ dan $\%w_{heksana} = 60{,}0\%$. Latihan: Hitung persen massa jika tidak memakai faktor koreksi dan tentukan galat absolut etanol.</p>
<h4>Batas Cakupan</h4><p>Tidak cocok bagi sampel berair atau mengandung residu tak volatil yang tertinggal di liner. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Faktor respons FID berbasis ECN dipelajari pada Bab 11.B.</p>
<h4>Kesalahan umum</h4><p>Memakai normalisasi luas 100% pada sampel pangan tanpa mengoreksi komponen yang tidak keluar dari kolom.</p>
</details>
<details><summary><h3>B. Metode standar internal (ISTD) untuk koreksi volume injeksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung konsentrasi analit memakai standar internal untuk meniadakan variasi injeksi dan rasio split.</p>
<h4>Poin bahasan</h4><ul><li>Kriteria pemilihan ISTD: tidak ada di sampel, terpisah baik, dan mirip sifat kimia</li><li>Pencampuran massa/volume ISTD tetap pada seluruh standar dan sampel</li><li>Plot kalibrasi rasio luas ($A_x/A_{IS}$) terhadap rasio konsentrasi ($C_x/C_{IS}$)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor respons relatif standar internal ($F$) menyatakan rasio kemiringan respons analit terhadap respons senyawa pembanding internal yang ditambahkan dalam jumlah konstan ($A_{IS} > 0, C_x > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$F = \frac{A_x / C_x}{A_{IS} / C_{IS}}$, dan konsentrasi sampel $C_x = \frac{A_x}{A_{IS}} \cdot \frac{C_{IS}}{F}$ ($A_{IS} > 0, F > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Standar ($C_x = 50\,\mathrm{mg/L}, C_{IS} = 20\,\mathrm{mg/L}$) memberi $A_x = 12500$ dan $A_{IS} = 4000$, sehingga $F = (12500/50)/(4000/20) = 1{,}25$. Sampel dengan $C_{IS} = 20\,\mathrm{mg/L}$ memberi $A_x = 9000$ dan $A_{IS} = 3600$, sehingga $C_x = (9000/3600) \times (20/1{,}25) = 40{,}0\,\mathrm{mg/L}$. Latihan: Hitung $C_x$ bila $A_x = 15000$ dan $A_{IS} = 5000$.</p>
<h4>Batas Cakupan</h4><p>ISTD hanya mengoreksi kesalahan preparasi bila ditambahkan sebelum tahap ekstraksi atau derivatisasi. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Teknik ISTD menjadi standar wajib pada analisis alkohol darah Bab 17.B dan pestisida Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menambahkan standar internal sesaat sebelum injeksi lalu mengklaim kehilangan saat ekstraksi sudah terkoreksi.</p>
</details>
<details><summary><h3>C. Metode standar eksternal (ESTD) dan stabilitas instrumen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun kurva kalibrasi eksternal linier serta memverifikasi kemiringan, intersep, dan drift antar-seri.</p>
<h4>Poin bahasan</h4><ul><li>Minimal 5 titik konsentrasi mencakup rentang analit yang diharapkan</li><li>Penggunaan autosampler untuk menjaga keterulangan volume injeksi (RSD di bawah 1%)</li><li>Penyisipan standar verifikasi tengah (CCV) setiap 10 injeksi sampel</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kalibrasi standar eksternal mengaitkan luas puncak absolut ($y = A_x$) langsung dengan konsentrasi ($x = C_x$) melalui regresi linier kuadrat terkecil $y = m x + b$.</p>
<h4>Rumus &amp; prosedur</h4><p>$C_x = \frac{A_x - b}{m}$ ($m > 0$), dengan verifikasi persen perolehan CCV $\%R_{CCV} = \frac{C_{ukur}}{C_{teori}} \times 100\%$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan kalibrasi $A = 420 C + 150$. Sampel menghasilkan luas $A = 21150$, sehingga $C_x = (21150 - 150) / 420 = 50{,}0\,\mathrm{mg/L}$. Latihan: Jika injeksi standar CCV $40{,}0\,\mathrm{mg/L}$ terbaca $A = 16530$, tentukan $\%R_{CCV}$.</p>
<h4>Batas Cakupan</h4><p>Rentan terhadap kesalahan injeksi manual, diskriminasi split, dan penyumbatan septum. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Kendala variasi volume injeksi diatasi memakai ISTD pada Bab 15.B.</p>
<h4>Kesalahan umum</h4><p>Memaksa garis regresi melewati titik nol ($b = 0$) tanpa menguji signifikansi statistik intersep.</p>
</details>
<details><summary><h3>D. Metode adisi standar untuk kompensasi efek matriks</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan konsentrasi awal analit pada matriks kompleks menggunakan ekstrapolasi sumbu-x adisi standar.</p>
<h4>Poin bahasan</h4><ul><li>Penambahan volume mikro standar pekat berjenjang langsung ke alikuot sampel</li><li>Koreksi efek penekanan atau penguatan matriks pada respons detektor</li><li>Pembatasan faktor pengenceran total agar matriks asli tidak berubah drastis</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode adisi standar meniadakan pengaruh matriks multiplikatif dengan mengukur kenaikan sinyal akibat penambahan konsentrasi diketahui ($C_{adisi}$) langsung ke dalam matriks sampel.</p>
<h4>Rumus &amp; prosedur</h4><p>$A = m (C_{sampel} + C_{adisi}) = m C_{adisi} + b$, sehingga $C_{sampel} = \frac{b}{m}$ ($m > 0$) untuk volume tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kurva adisi standar memberi kemiringan $m = 850\,\mathrm{unit/(mg/L)}$ dan intersep $b = 10200\,\mathrm{unit}$. Konsentrasi awal analit $C_{sampel} = 10200 / 850 = 12{,}0\,\mathrm{mg/L}$. Latihan: Hitung $C_{sampel}$ apabila $b = 6400$ dan $m = 400$ dengan pengenceran sampel $2\times$ sebelum adisi.</p>
<h4>Batas Cakupan</h4><p>Tidak dapat mengoreksi gangguan sinyal aditif dari puncak ko-elusi (blanko matriks). Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Metode ini kerap diterapkan pada ekstrak pangan berkadar gula atau lemak tinggi di Bab 18 dan Bab 19.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan koreksi pengenceran ketika volume standar pekat yang ditambahkan cukup besar dibanding volume sampel.</p>
</details>
<details><summary><h3>E. Evaluasi koefisien determinasi, residu, dan ketidakpastian kalibrasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai mutu statistik kurva kalibrasi menggunakan simpangan baku residu ($s_{y/x}$) dan koefisien determinasi ($R^2$).</p>
<h4>Poin bahasan</h4><ul><li>Nilai $R^2$ tinggi belum cukup membuktikan linearitas tanpa plot residu acak</li><li>Perhitungan simpangan baku konsentrasi terprediksi ($s_x$) dari regresi</li><li>Penggunaan pembobotan $1/x$ atau $1/x^2$ bila varians meningkat pada konsentrasi tinggi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simpangan baku residu ($s_{y/x}$) mengukur sebaran vertikal titik data di sekitar garis regresi linier dengan derajat kebebasan $n - 2$ ($n > 2$).</p>
<h4>Rumus &amp; prosedur</h4><p>$s_{y/x} = \sqrt{\frac{\sum_{i=1}^n (y_i - \hat{y}_i)^2}{n - 2}}$ ($n > 2$) dan estimasi sederhana $s_x \approx \frac{s_{y/x}}{|m|}$ ($m \neq 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari $n = 6$ titik kalibrasi diperoleh $\sum (y_i - \hat{y}_i)^2 = 1600$ dan kemiringan $m = 50$. Maka $s_{y/x} = \sqrt{1600 / 4} = 20{,}0$ dan $s_x \approx 20{,}0 / 50 = 0{,}40\,\mathrm{mg/L}$. Latihan: Hitung $s_{y/x}$ bila jumlah kuadrat residu adalah $245$ dari $n = 7$ titik standar.</p>
<h4>Batas Cakupan</h4><p>Pembobotan kuadratik wajib diverifikasi kembali terhadap galat relatif di titik konsentrasi terendah. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Parameter $s_{y/x}$ dipakai untuk menurunkan batas deteksi statistik (LOD) dan batas kuantifikasi (LOQ) pada Bab 20.E.</p>
<h4>Kesalahan umum</h4><p>Menyatakan kurva linier hanya karena $R^2 = 0{,}999$ padahal pola residunya jelas melengkung seperti parabola.</p>
</details>
</details>

<details><summary><h2>Bab 16: Teknik Persiapan Sampel Volatil: Headspace dan SPME</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ekstraksi ruang kepala statis dan dinamis, termodinamika koefisien partisi, teknik mikroekstraksi fase padat (SPME), serta pengurangan gangguan matriks.</p>
<details><summary><h3>A. Kesetimbangan gas-cair headspace statis dan rasio fase</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung konsentrasi analit di fase gas vial headspace statis dari koefisien partisi dan rasio fase.</p>
<h4>Poin bahasan</h4><ul><li>Distribusi kesetimbangan analit antara matriks cair/padat ($V_S$) dan ruang kepala ($V_G$)</li><li>Pengaruh suhu inkubasi terhadap penurunan koefisien partisi $K$</li><li>Keunggulan headspace dalam mencegah kontaminasi liner oleh residu tak volatil</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio fase headspace ($\beta$) adalah perbandingan volume ruang gas ($V_G$) terhadap volume fase sampel ($V_S > 0$), sedangkan koefisien partisi ($K$) adalah rasio konsentrasi kesetimbangan fase sampel terhadap fase gas ($C_G > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$C_G = \frac{C_0}{K + \beta}$ dengan $\beta = \frac{V_G}{V_S}$ ($V_S > 0, K + \beta > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Vial $20\,\mathrm{mL}$ diisi $5{,}0\,\mathrm{mL}$ larutan etanol ($C_0 = 800\,\mathrm{mg/L}$), sehingga $V_G = 15{,}0\,\mathrm{mL}$ dan $\beta = 3{,}0$. Jika $K = 210$ pada $60^\circ\mathrm{C}$, maka $C_G = 800 / (210 + 3{,}0) = 3{,}76\,\mathrm{mg/L}$. Latihan: Hitung $C_G$ bila volume sampel dinaikkan menjadi $10{,}0\,\mathrm{mL}$ pada suhu yang sama.</p>
<h4>Batas Cakupan</h4><p>Vial harus disegel kedap dan mencapai kesetimbangan termal sebelum sampling. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Prinsip headspace statis menjadi dasar analisis etanol darah forensik pada Bab 17.A.</p>
<h4>Kesalahan umum</h4><p>Membandingkan kromatogram headspace dari vial yang volume isinya berbeda sehingga nilai $\beta$ berubah.</p>
</details>
<details><summary><h3>B. Efek salting-out dan pengaturan pH pada ekstraksi headspace</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan penambahan garam elektrolit dan penyesuaian pH untuk meningkatkan sensitivitas analit polar.</p>
<h4>Poin bahasan</h4><ul><li>Penambahan NaCl atau Na2SO4 untuk menekan kelarutan analit organik polar dalam air</li><li>Penyesuaian pH agar asam organik atau amina berada dalam bentuk netral volatil</li><li>Keterbatasan salting-out bagi analit yang sudah sangat nonpolar ($K$ kecil)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor peningkatan salting-out ($\mathrm{EF}_{salt}$) adalah perbandingan konsentrasi uap analit di headspace setelah penambahan garam ($C_{G,salt}$) terhadap kondisi tanpa garam ($C_{G,0} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{EF}_{salt} = \frac{C_{G,salt}}{C_{G,0}} = \frac{K_0 + \beta}{K_{salt} + \beta}$ ($K_{salt} + \beta > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika penambahan NaCl menurunkan $K$ etanol dari $210$ menjadi $140$ pada $\beta = 3{,}0$, maka $\mathrm{EF}_{salt} = (210 + 3{,}0) / (140 + 3{,}0) = 1{,}49$ (sinyal naik $49\%$). Latihan: Hitung $\mathrm{EF}_{salt}$ jika garam menurunkan $K$ suatu senyawa dari $50$ menjadi $25$ pada $\beta = 1{,}0$.</p>
<h4>Batas Cakupan</h4><p>Garam yang terlalu jenuh bisa memicu pengendapan protein dan memperpanjang waktu kesetimbangan matriks biologis. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Strategi salting-out rutin dipakai pada sampel aroma pangan Bab 19 dan alkohol darah Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menambahkan garam pada senyawa nonpolar ($K < 1$) dengan harapan kenaikan sinyal drastis.</p>
</details>
<details><summary><h3>C. Headspace dinamis (purge and trap) dan efisiensi perangkapan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor pengayaan analit jejak pada teknik purge and trap dibandingkan headspace statis.</p>
<h4>Poin bahasan</h4><ul><li>Pengaliran gas inert menembus sampel cair untuk menyapu senyawa volatil ke perangkap sorben</li><li>Desorpsi termal cepat dari perangkap ke kepala kolom kapiler pada mode split atau cryo-focusing</li><li>Pencapaian batas deteksi tingkat ppt hingga sub-ppb pada analisis air dan pangan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi perangkapan purge and trap ($\eta_{PT}$) adalah persentase massa analit yang berhasil disapu ($m_{trap}$) dari total massa awal dalam sampel ($m_0 > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\eta_{PT} = \frac{m_{trap}}{m_0} \times 100\%$, dan faktor pengayaan $\mathrm{EF} = \frac{V_{sampel}}{V_{desorpsi}} \cdot \frac{\eta_{PT}}{100}$ ($V_{desorpsi} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebanyak $m_0 = 500\,\mathrm{ng}$ benzena disapu dari $V_{sampel} = 5{,}0\,\mathrm{mL}$ air dan tertangkap $450\,\mathrm{ng}$ ke perangkap yang didesorpsi ke volume setara $0{,}05\,\mathrm{mL}$. Maka $\eta_{PT} = 90{,}0\%$ dan $\mathrm{EF} = (5{,}0/0{,}05) \times 0{,}90 = 90\times$. Latihan: Hitung $\eta_{PT}$ bila $380\,\mathrm{ng}$ tertangkap dari sampel $400\,\mathrm{ng}$.</p>
<h4>Batas Cakupan</h4><p>Kelembapan air berlebih yang ikut terperangkap dapat merusak kolom dan mematikan nyala FID. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Setelah desorpsi termal, pemfokusan dingin (cold trapping) selaras dengan bahasan injeksi Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan suhu perangkap terlalu tinggi saat purge sehingga analit sangat volatil lolos (breakthrough).</p>
</details>
<details><summary><h3>D. Mikroekstraksi fase padat (SPME): pemilihan serat dan kesetimbangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih jenis lapisan serat SPME dan menghitung massa analit terekstraksi pada kesetimbangan.</p>
<h4>Poin bahasan</h4><ul><li>Pilihan serat nonpolar (PDMS), semipolar (PDMS/DVB), dan polar (PA, CW/PEG)</li><li>Perbandingan mode headspace-SPME (HS-SPME) versus pencelupan langsung (DI-SPME)</li><li>Desorpsi termal langsung serat di dalam injector splitless GC tanpa pelarut organik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada SPME kesetimbangan, jumlah mol analit yang terserap oleh serat ($n_f$) bergantung pada koefisien distribusi serat-sampel ($K_{fs}$) dan volume lapisan serat ($V_f$).</p>
<h4>Rumus &amp; prosedur</h4><p>$n_f = \frac{K_{fs} V_f V_s C_0}{K_{fs} V_f + V_s}$ ($K_{fs} V_f + V_s > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $K_{fs} = 500$, $V_f = 0{,}5\,\mu\mathrm{L}$, $V_s = 10000\,\mu\mathrm{L}$ ($10\,\mathrm{mL}$), dan $C_0 = 20\,\mathrm{ng/mL}$ ($0{,}020\,\mathrm{ng/\mu L}$), maka $K_{fs} V_f = 250\,\mu\mathrm{L}$ dan $n_f = (250 \times 10000 \times 0{,}020) / (250 + 10000) = 4{,}88\,\mathrm{ng}$. Latihan: Hitung $n_f$ bila serat diganti dengan $V_f = 1{,}0\,\mu\mathrm{L}$.</p>
<h4>Batas Cakupan</h4><p>Jangan melampaui batas suhu desorpsi serat agar bleeding siloksana tidak mencemari kromatogram. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Serat SPME membutuhkan liner injector berdiameter sempit ($0{,}75\,\mathrm{mm}$) sesuai pembahasan Bab 4.A–B.</p>
<h4>Kesalahan umum</h4><p>Mengubah waktu ekstraksi antar-sampel sebelum kesetimbangan tercapai sehingga respons tidak dapat diulang.</p>
</details>
<details><summary><h3>E. Ekstraksi cair-cair mikro dan preparasi bebas residu tak volatil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persen perolehan ekstraksi cair-cair tunggal dan bertahap untuk persiapan sampel GC.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan pelarut organik berpolaritas sesuai dan titik didih rendah (heksana, etil asetat)</li><li>Pengeringan ekstrak dengan Na2SO4 anhidrat guna mencegah hidrolisis fasa diam GC</li><li>Keunggulan ekstraksi ganda bervolume kecil dibanding ekstraksi tunggal volume besar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi massa analit yang tersisa di fase air ($q$) setelah satu tahap ekstraksi cair-cair ditentukan oleh koefisien distribusi ($K_D$), volume air ($V_{aq}$), dan volume pelarut organik ($V_{org}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$q_n = \left(\frac{V_{aq}}{V_{aq} + K_D V_{org}}\right)^n$ dan persen perolehan $\%E = (1 - q_n) \times 100\%$ ($V_{aq} + K_D V_{org} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pestisida dengan $K_D = 4{,}0$ diekstraksi dari $V_{aq} = 10\,\mathrm{mL}$ menggunakan $V_{org} = 5{,}0\,\mathrm{mL}$ sebanyak $n = 2$ kali. Maka $q_2 = [10/(10 + 4{,}0 \times 5{,}0)]^2 = (1/3)^2 = 0{,}111$, sehingga $\%E = 88{,}9\%$. Latihan: Bandingkan $\%E$ jika dilakukan 1 kali ekstraksi dengan $V_{org} = 10\,\mathrm{mL}$.</p>
<h4>Batas Cakupan</h4><p>Jangan menyuntikkan ekstrak yang masih mengandung jejak air ke kolom silika non-polar tanpa pengeringan. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Teknik ekstraksi cair-cair dan pengeringan menjadi prasyarat analisis pestisida Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memakai satu kali ekstraksi volume besar saat koefisien distribusi analit sedang.</p>
</details>
</details>

<details><summary><h2>Bab 17: Aplikasi Analisis Alkohol dan Senyawa Volatil Forensik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan GC-FID headspace pada penetapan etanol darah (BAC), metode kolom ganda konfirmasi, analisis kongener minuman, serta identifikasi pelarut inhalan.</p>
<details><summary><h3>A. Penetapan etanol dalam darah (BAC) dengan headspace GC-FID</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang metode analisis kadar etanol darah menggunakan HS-GC-FID dengan standar internal n-propanol.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan standar internal n-propanol atau t-butanol yang tidak ditemukan dalam darah</li><li>Pengenceran sampel darah 1:5 atau 1:10 dengan larutan garam-ISTD untuk menyamakan matriks</li><li>Pemisahan cepat metanol, etanol, isopropanol, aseton, dan n-propanol dalam waktu di bawah 5 menit</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kadar alkohol darah ($\mathrm{BAC}$) dinyatakan dalam gram etanol per $100\,\mathrm{mL}$ darah ($\mathrm{g/dL}$) atau $\mathrm{mg/100\,mL}$ ($\mathrm{mg\%}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{BAC}\,(\mathrm{g/dL}) = \frac{C_{etanol}\,(\mathrm{mg/dL})}{1000}$, dihitung dari kurva rasio luas $A_{etanol}/A_{ISTD}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel darah yang diencerkan memberi rasio luas $A_{etanol}/A_{ISTD} = 1{,}42$ pada kurva kalibrasi $y = 14{,}2 x$ ($x$ dalam $\mathrm{g/dL}$). Maka $\mathrm{BAC} = 1{,}42 / 14{,}2 = 0{,}100\,\mathrm{g/dL}$ ($100\,\mathrm{mg/dL}$). Latihan: Hitung BAC dalam $\mathrm{mg/dL}$ jika rasio luas terukur $0{,}994$.</p>
<h4>Batas Cakupan</h4><p>Vial sampel wajib diberi antikoagulan dan pengawet NaF untuk mencegah fermentasi mikroba pasca-ambil. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Prinsip standar internal ISTD mengikuti Bab 15.B dan ekstraksi headspace mengikuti Bab 16.A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan sampel darah tanpa pengawet NaF sehingga etanol naik palsu akibat aktivitas ragi.</p>
</details>
<details><summary><h3>B. Strategi konfirmasi kolom ganda (dual-column) forensik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi identitas etanol terhadap senyawa interferensi memakai dua fasa diam berbeda polaritas.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan satu injektor split yang dibagi ke dua kolom paralel melalui konektor Y</li><li>Pasangan kolom umum: kolom sianopropilfenil menengah (BAC-1) dan polietilen glikol (BAC-2)</li><li>Perubahan urutan elusi aseton, metanol, dan etanol untuk menyingkirkan positif palsu</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria kesepakatan kuantitatif kolom ganda ($\Delta_{\%}$) mengukur selisih relatif hasil konsentrasi kolom pertama ($C_1$) terhadap kolom kedua ($C_2$) terhadap rata-ratanya ($\bar{C} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta_{\%} = \frac{|C_1 - C_2|}{(C_1 + C_2)/2} \times 100\%$ ($C_1 + C_2 > 0$); lazimnya harus di bawah $5\%$ hingga $10\%$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom 1 mengukur etanol $0{,}082\,\mathrm{g/dL}$ dan Kolom 2 mengukur $0{,}080\,\mathrm{g/dL}$. Rata-rata $= 0{,}081\,\mathrm{g/dL}$, sehingga $\Delta_{\%} = (0{,}002 / 0{,}081) \times 100\% = 2{,}47\%$ (lulus konfirmasi). Latihan: Evaluasi apakah $C_1 = 0{,}110$ dan $C_2 = 0{,}101\,\mathrm{g/dL}$ lulus batas $5\%$.</p>
<h4>Batas Cakupan</h4><p>Jika dua kolom memberi perbedaan di atas batas toleransi, identifikasi wajib dikonfirmasi dengan metode independen. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Perbedaan retensi akibat polaritas fasa diam dibahas pada Bab 5 dan Bab 7.</p>
<h4>Kesalahan umum</h4><p>Melaporkan kadar alkohol forensik hanya dari satu kolom tanpa kolom konfirmasi atau detektor ortogonal.</p>
</details>
<details><summary><h3>C. Analisis kongener minuman beralkohol dan profil metanol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkuantifikasi metanol, asetaldehida, dan alkohol fusel dalam sampel minuman untuk uji keamanan.</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan kongener utama: metanol, asetaldehida, etil asetat, propanol, isobutanol, dan isoamil alkohol</li><li>Pemilihan kolom PEG polar (WAX) yang tahan injeksi larutan etanol-air</li><li>Kepatuhan batas keamanan maksimum metanol pada minuman destilasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kadar kongener dalam minuman beralkohol sering dinormalkan terhadap $100\,\mathrm{mL}$ etanol absolut ($\mathrm{g/hL\,AA}$) guna membandingkan produk berkadar alkohol berbeda ($\mathrm{ABV} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$C_{hL\,AA} = \frac{C_{kongener}\,(\mathrm{mg/L})}{\mathrm{ABV}\,(\%)} \times 10$ ($\mathrm{ABV} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel minuman dengan $\mathrm{ABV} = 40\%$ mengandung metanol $120\,\mathrm{mg/L}$. Maka kadar ternormalisasinya $C_{hL\,AA} = (120 / 40) \times 10 = 30{,}0\,\mathrm{g/hL\,AA}$. Latihan: Hitung kadar metanol dalam $\mathrm{mg/L}$ untuk produk $\mathrm{ABV} = 15\%$ bila batas maksimumnya $20\,\mathrm{g/hL\,AA}$.</p>
<h4>Batas Cakupan</h4><p>Kandungan gula tinggi memerlukan headspace atau pengenceran agar tidak mengarakkan liner. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Sifat kolom fasa PEG yang ideal untuk alkohol dan asam dibahas pada Bab 8.A dan Bab 8.C.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan koreksi persen etanol (ABV) ketika membandingkan hasil analisis metanol dengan standar baku mutu.</p>
</details>
<details><summary><h3>D. Skrining pelarut inhalan dan senyawa organik volatil biologis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyaring kandidat pelarut inhalan melalui perbandingan selisih indeks retensi terukur terhadap pustaka.</p>
<h4>Poin bahasan</h4><ul><li>Target analit khas: toluena, xilen, n-heksana, metil etil keton, dan etil asetat</li><li>Penggunaan suhu pemrograman landai untuk memisahkan isomer xilen (o-, m-, p-)</li><li>Kontrol kualitas blanko udara ruangan untuk menyingkirkan kontaminasi pelarut laboratorium</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selisih indeks retensi penyaringan ($\Delta I$) membandingkan nilai $I_T$ pelarut terukur (rumus van den Dool–Kratz pada Bab 10.B) terhadap nilai acuan pustaka ($I_{ref}$) pada fasa diam setara.</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta I = |I_{T,\mathrm{ukur}} - I_{T,\mathrm{ref}}|$; kandidat dinyatakan selaras bila $\Delta I \le 5$ unit pada kolom nonpolar dan dikonfirmasi ulang pada kolom polar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Puncak sampel terukur $I_T = 763$ dibandingkan kandidat toluena ($I_{ref} = 760$, $\Delta I = 3$) dan metil butirat ($I_{ref} = 720$, $\Delta I = 43$). Hanya toluena yang lolos ambang $\Delta I \le 5$. Latihan: Hitung $\Delta I$ kandidat pelarut pada $I_T = 865$ terhadap o-xilen ($I_{ref} = 890$) dan m-xilen ($I_{ref} = 868$).</p>
<h4>Batas Cakupan</h4><p>Nilai $I_T$ dapat bergeser bila laju pemrograman suhu atau ketebalan film kolom berubah. Sumber: van den Dool &amp; Kratz (1963).</p>
<h4>Keterkaitan</h4><p>Penjelasan lengkap teori indeks retensi Kováts dan van den Dool terdapat pada Bab 10.A–B.</p>
<h4>Kesalahan umum</h4><p>Memakai tabel indeks retensi isotermal untuk mengidentifikasi puncak dari kromatogram pemrograman suhu.</p>
</details>
<details><summary><h3>E. Rantai pengawasan (chain of custody) dan ketidakpastian forensik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ketidakpastian diperluas hasil alkohol darah ($U$) untuk memenuhi standar pembuktian hukum.</p>
<h4>Poin bahasan</h4><ul><li>Dokumentasi integritas segel, suhu simpan, dan riwayat perpindahan sampel</li><li>Evaluasi presisi antara duplikat injeksi dan ketidakpastian standar bersertifikat</li><li>Pelaporan hasil dengan interval kepercayaan $95\%$ ($k = 2$) atau $99{,}7\%$ ($k = 3$)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketidakpastian gabungan baku ($u_c$) diperoleh dari akar jumlah kuadrat komponen ketidakpastian independen, lalu dikalikan faktor cakupan ($k$) menjadi ketidakpastian diperluas ($U$).</p>
<h4>Rumus &amp; prosedur</h4><p>$U = k \sqrt{u_{kalibrasi}^2 + u_{presisi}^2 + u_{CRM}^2}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $u_{kal} = 0{,}0012$, $u_{pres} = 0{,}0016$, dan $u_{CRM} = 0{,}0005\,\mathrm{g/dL}$, maka $u_c = \sqrt{0{,}0012^2 + 0{,}0016^2 + 0{,}0005^2} = 0{,}00206\,\mathrm{g/dL}$. Pada $k = 2$, $U = 0{,}0041\,\mathrm{g/dL}$. Latihan: Hitung $U$ pada tingkat kepercayaan $99{,}7\%$ ($k = 3$).</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur hukum dan verifikasi saksi ahli yurisdiksi setempat. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Pengendalian mutu kalibrasi mengikuti Bab 15.E dan validasi metode Bab 20.E.</p>
<h4>Kesalahan umum</h4><p>Melaporkan angka konsentrasi tunggal tanpa menyebutkan ketidakpastian pengukuran di sekitar ambang batas hukum.</p>
</details>
</details>

<details><summary><h2>Bab 18: Aplikasi Analisis Residu Pestisida pada Matriks Pangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas preparasi QuEChERS, pemisahan dan deteksi organoklorin memakai GC-ECD, organofosfat memakai GC-NPD/FPD, efek matriks, dan pembandingan terhadap batas maksimum residu (BMR/MRL).</p>
<details><summary><h3>A. Ekstraksi QuEChERS dan pembersihan dispersive SPE (dSPE)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor pengenceran dan persen perolehan ekstraksi pestisida dengan metode QuEChERS.</p>
<h4>Poin bahasan</h4><ul><li>Ekstraksi sampel buah/sayur dengan asetonitril dan partisi garam MgSO4 serta NaCl</li><li>Pembersihan ko-ekstraktif polar, asam organik, dan pigmen memakai sorben PSA dan C18/GCB</li><li>Pertukaran pelarut (solvent exchange) ke heksana atau toluena sebelum injeksi GC-ECD</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konsentrasi residu pestisida awal dalam sampel pangan ($C_{sampel}$, $\mathrm{mg/kg}$) dihitung dari konsentrasi ekstrak ($C_{ekstrak}$, $\mathrm{mg/L}$), volume pelarut ekstraksi ($V_{ext}$, $\mathrm{L}$), dan massa sampel ($m_s > 0$, $\mathrm{kg}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$C_{sampel} = \frac{C_{ekstrak} \cdot V_{ext}}{m_s} \cdot \frac{100}{\%R}$ ($m_s > 0, \%R > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel tomat $m_s = 10{,}0\,\mathrm{g}$ ($0{,}010\,\mathrm{kg}$) diekstraksi dalam $V_{ext} = 10{,}0\,\mathrm{mL}$ ($0{,}010\,\mathrm{L}$) asetonitril. Bila ekstrak terukur $C_{ekstrak} = 0{,}050\,\mathrm{mg/L}$ tanpa koreksi recovery, maka $C_{sampel} = 0{,}050\,\mathrm{mg/kg}$. Latihan: Hitung $C_{sampel}$ jika $m_s = 15{,}0\,\mathrm{g}$, $V_{ext} = 15{,}0\,\mathrm{mL}$, dan $C_{ekstrak} = 0{,}120\,\mathrm{mg/L}$.</p>
<h4>Batas Cakupan</h4><p>Jangan menyuntikkan asetonitril murni ke detektor NPD atau langsung dalam volume besar ke ECD. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Pertukaran pelarut ke heksana selaras dengan syarat detektor ECD pada Bab 13.B.</p>
<h4>Kesalahan umum</h4><p>Melewati tahap pembersihan dSPE untuk matriks berlemak atau berpigmen tinggi sehingga liner cepat kotor.</p>
</details>
<details><summary><h3>B. Analisis pestisida organoklorin memakai kolom semipolar dan ECD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih kolom kapiler dan program suhu untuk memisahkan campuran pestisida organoklorin (HCH, DDT, aldrin).</p>
<h4>Poin bahasan</h4><ul><li>Pemakaian kolom 5% fenil metil polisiloksana (misal 30 m x 0,25 mm x 0,25 um)</li><li>Pengendalian degradasi termal DDT menjadi DDD dan DDE pada liner aktif</li><li>Evaluasi sensitivitas femtogram ECD terhadap struktur poliklorinasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen degradasi termal DDT ($\mathrm{\%Deg_{DDT}}$) di injector diukur dari perbandingan luas produk uraian ($\mathrm{DDD + DDE}$) terhadap total luas ketiga puncak ($\Sigma > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{\%Deg_{DDT}} = \frac{A_{DDD} + A_{DDE}}{A_{DDT} + A_{DDD} + A_{DDE}} \times 100\%$ (umumnya harus $\le 15\%$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika uji standar DDT murni menghasilkan $A_{DDT} = 88000$, $A_{DDD} = 7000$, dan $A_{DDE} = 5000$, maka total $= 100000$ dan $\mathrm{\%Deg_{DDT}} = (12000/100000) \times 100\% = 12{,}0\%$ (lulus batas $\le 15\%$). Latihan: Hitung $\mathrm{\%Deg_{DDT}}$ apabila $A_{DDT} = 72000$, $A_{DDD} = 11000$, dan $A_{DDE} = 7000$.</p>
<h4>Batas Cakupan</h4><p>Jika degradasi melebihi $15\text{–}20\%$, liner wajib diganti dan ujung depan kolom dipotong. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Deaktivasi liner dan pencegahan aktivitas permukaan mengikuti Bab 6.B serta perawatan liner di Bab 4 dan Bab 20.A.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji degradasi endrin dan DDT sebelum menjalankan antrean sampel pestisida.</p>
</details>
<details><summary><h3>C. Analisis pestisida organofosfat memakai GC-NPD dan GC-FPD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan selektivitas NPD dan FPD dalam analisis klorpirifos, diazinon, dan malation.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan NPD atau FPD (filter 526 nm) untuk menekan sinyal matriks non-fosfor</li><li>Evaluasi linearitas mode fosfor dibandingkan kecenderungan degradasi liner</li><li>Konfirmasi retensi pada kolom menengah-polar (35% atau 50% fenil)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio pengurangan gangguan matriks ($\mathrm{MRR}$) mengukur seberapa besar penurunan rasio luas matriks terhadap analit pada detektor selektif dibanding FID ($R_{FID} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{MRR} = \frac{(A_{matriks}/A_{analit})_{FID}}{(A_{matriks}/A_{analit})_{NPD}}$ ($A_{analit} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada FID, puncak matriks 50 kali lebih besar dari klorpirifos ($R_{FID} = 50$). Pada NPD, rasio tersebut turun menjadi $0{,}25$. Maka $\mathrm{MRR} = 50 / 0{,}25 = 200\times$. Latihan: Hitung $\mathrm{MRR}$ bila $R_{FID} = 30$ dan $R_{FPD} = 0{,}10$.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai pelarut asetonitril langsung pada NPD tanpa pertukaran pelarut. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Prinsip operasi NPD dan FPD telah diulas pada Bab 14.A dan Bab 14.B.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan tidak ada interferensi hanya karena kromatogram NPD tampak bersih pada panjang gelombang tertentu.</p>
</details>
<details><summary><h3>D. Efek peningkatan matriks (matrix-induced enhancement) dan kalibrasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi serta mengompensasi efek peningkatan sinyal akibat matriks pangan pada injector GC.</p>
<h4>Poin bahasan</h4><ul><li>Ko-ekstraktif matriks melapisi situs aktif silanol di liner sehingga melindungi pestisida polar</li><li>Terjadinya perolehan palsu di atas 120% jika memakai standar kalibrasi dalam pelarut murni</li><li>Penggunaan kalibrasi cocok-matriks (matrix-matched) atau protektan analit (analyte protectants)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efek matriks GC ($\mathrm{ME}$) dinyatakan sebagai selisih persentase kemiringan kurva standar dalam ekstrak blanko matriks ($m_{matriks}$) terhadap standar pelarut murni ($m_{pelarut} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{ME}\,(\%) = \left(\frac{m_{matriks}}{m_{pelarut}} - 1\right) \times 100\%$ ($m_{pelarut} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika kemiringan kurva metamidofos dalam pelarut murni $m_{pelarut} = 1000$ dan dalam ekstrak bayam $m_{matriks} = 1450$, maka $\mathrm{ME} = (1{,}45 - 1) \times 100\% = +45\%$ (peningkatan kuat). Latihan: Hitung $\mathrm{ME}$ bila $m_{pelarut} = 2400$ dan $m_{matriks} = 2160$.</p>
<h4>Batas Cakupan</h4><p>Nilai $\mathrm{ME}$ di luar rentang $\pm 20\%$ wajib dikompensasi memakai kalibrasi cocok-matriks. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Alternatif adisi standar untuk mengatasi efek matriks dibahas pada Bab 15.D.</p>
<h4>Kesalahan umum</h4><p>Menghitung residu pestisida polar dengan standar pelarut murni lalu meloloskan perolehan $145\%$ sebagai hal wajar.</p>
</details>
<details><summary><h3>E. Evaluasi perolehan (recovery) dan perbandingan terhadap BMR/MRL</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kelayakan metode residu pestisida dengan uji spiking serta membandingkan hasil terhadap BMR/MRL.</p>
<h4>Poin bahasan</h4><ul><li>Rentang penerimaan perolehan rata-rata umum 70% hingga 120% dengan RSD di bawah 20%</li><li>Uji spiking di dua tingkat konsentrasi: LOQ dan tingkat MRL</li><li>Kepatuhan kriteria batas kuantifikasi di bawah atau sama dengan nilai MRL</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen perolehan ($\%R$) adalah rasio konsentrasi analit yang terukur pada sampel spiked ($C_{spiked}$) dikurangi blanko ($C_{blanko}$) terhadap konsentrasi teoretis yang ditambahkan ($C_{tambah} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%R = \frac{C_{spiked} - C_{blanko}}{C_{tambah}} \times 100\%$ ($C_{tambah} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Blanko apel mengandung $C_{blanko} = 0{,}002\,\mathrm{mg/kg}$, lalu di-spike dengan $C_{tambah} = 0{,}050\,\mathrm{mg/kg}$ pestisida dan terukur $C_{spiked} = 0{,}048\,\mathrm{mg/kg}$. Maka $\%R = (0{,}048 - 0{,}002)/0{,}050 \times 100\% = 92{,}0\%$ (memenuhi 70-120%). Latihan: Hitung $\%R$ jika $C_{spiked} = 0{,}108$, $C_{blanko} = 0{,}000$, dan $C_{tambah} = 0{,}100\,\mathrm{mg/kg}$.</p>
<h4>Batas Cakupan</h4><p>Nilai MRL spesifik bergantung pada regulasi komoditas nasional dan internasional terkini. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Validasi presisi dan LOD/LOQ melengkapi evaluasi mutu Bab 20.E.</p>
<h4>Kesalahan umum</h4><p>Mengoreksi hasil sampel secara otomatis dengan nilai recovery di luar rentang 70-120%.</p>
</details>
</details>

<details><summary><h2>Bab 19: Aplikasi Profil Minyak Atsiri, Flavor, dan Aroma Pangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas karakterisasi terpena dan seskuiterpena dalam minyak atsiri, pemisahan isomer kiral, penggunaan indeks retensi ganda, dan strategi HS-SPME untuk aroma pangan.</p>
<details><summary><h3>A. Profil minyak atsiri dengan kolom nonpolar dan polar (WAX)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan monoterpena hidrokarbon dan monoterpena teroksigenasi pada dua kolom ortogonal.</p>
<h4>Poin bahasan</h4><ul><li>Pola elusi khas monoterpena (C10) sebelum seskuiterpena (C15) pada kolom 5% fenil</li><li>Perubahan drastis indeks retensi senyawa polar (linalool, geraniol) pada kolom PEG</li><li>Penggunaan normalisasi luas GC-FID sebagai acuan profil kemurnian minyak atsiri</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selisih indeks retensi polar-nonpolar ($\Delta I = I_{WAX} - I_{DB5}$) mencerminkan kepolaran dan kemampuan ikatan hidrogen senyawa flavor atau minyak atsiri.</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta I = I_{polar} - I_{nonpolar}$ (unit indeks retensi).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika limonena (nonpolar) memiliki $I_{DB5} = 1029$ dan $I_{WAX} = 1200$, maka $\Delta I = 171$. Sementara linalool (alkohol terpena) memiliki $I_{DB5} = 1096$ dan $I_{WAX} = 1549$, maka $\Delta I = 453$. Latihan: Hitung $\Delta I$ geraniol bila $I_{DB5} = 1252$ dan $I_{WAX} = 1850$.</p>
<h4>Batas Cakupan</h4><p>Profil persen luas FID tanpa faktor respons bukan ukuran kadar absolut bila ada komponen non-volatil. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Sifat polaritas fasa diam DB-5 dan WAX mengacu pada Bab 7.B dan Bab 8.A.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan satu kolom saja untuk mengidentifikasi isomer terpena yang berimpit.</p>
</details>
<details><summary><h3>B. Pengujian kemurnian enantiomer minyak atsiri dengan kolom kiral</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio enantiomer (er) dan ekses enantiomer (ee) senyawa flavor untuk mendeteksi pemalsuan.</p>
<h4>Poin bahasan</h4><ul><li>Pemakaian fasa diam siklodekstrin termodifikasi untuk memisahkan pasangan cermin R/S</li><li>Deteksi penambahan limonena atau linalool sintetis rasemat ke minyak atsiri alami</li><li>Program suhu sangat landai (1-2 C/menit) untuk menjaga resolusi kiral</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ekses enantiomer ($\mathrm{ee}$) menyatakan selisih mutlak antara persentase luas enantiomer dominan ($A_+$) dan enantiomer minor ($A_-$) terhadap total keduanya ($A_+ + A_- > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\mathrm{ee} = \frac{|A_+ - A_-|}{A_+ + A_-} \times 100\%$ ($A_+ + A_- > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel minyak jeruk alami memberi luas (+)-limonena $A_+ = 97500$ dan (-)-limonena $A_- = 2500$. Maka $\%\mathrm{ee} = |97500 - 2500| / 100000 \times 100\% = 95{,}0\%$ (mencerminkan asal alami). Latihan: Hitung $\%\mathrm{ee}$ bila sampel menunjukkan rasio luas $60:40$ (indikasi campuran sintetis).</p>
<h4>Batas Cakupan</h4><p>Kolom kiral memiliki batas suhu atas relatif rendah (sekitar 220-230 C) dibanding polysiloxane biasa. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Keterbatasan suhu kolom kiral terkait langsung dengan prinsip stabilitas termal Bab 5.</p>
<h4>Kesalahan umum</h4><p>Mengoperasikan kolom siklodekstrin pada suhu 280 C sehingga fasa diam terdegradasi permanen.</p>
</details>
<details><summary><h3>C. Identifikasi berbasis pustaka indeks retensi ganda (LRI)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonfirmasi puncak senyawa aroma menggunakan kecocokan dua indeks retensi terhadap nilai pustaka.</p>
<h4>Poin bahasan</h4><ul><li>Pengukuran seri n-alkana C7-C30 pada kondisi suhu pemrograman identik dengan sampel</li><li>Verifikasi batas toleransi selisih indeks retensi (lazimnya $\pm 5$ hingga $\pm 10$ unit)</li><li>Pengurangan risiko salah identifikasi isomer pada sampel kompleks tanpa spektrometer massa</li></ul>
<h4>Definisi &amp; notasi</h4><p>Deviasi indeks retensi ($\delta I$) adalah selisih mutlak antara indeks terukur ($I_{ukur}$) dan indeks literatur pada fasa diam setara ($I_{lit}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\delta I = |I_{ukur} - I_{lit}|$, dengan syarat konfirmasi ganda $\delta I_{polar} \le 10$ dan $\delta I_{nonpolar} \le 10$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Senyawa aroma terukur $I_{DB5} = 1143$ (literatur kamfor $1146$) dan $I_{WAX} = 1518$ (literatur kamfor $1522$). Maka $\delta I_{DB5} = 3$ dan $\delta I_{WAX} = 4$ (keduanya $\le 10$, cocok). Latihan: Evaluasi kecocokan senyawa dengan $I_{DB5} = 1291$ (lit. $1285$) dan $I_{WAX} = 1605$ (lit. $1590$).</p>
<h4>Batas Cakupan</h4><p>Konfirmasi struktural definitif tetap memerlukan spektrometri massa (dibahas di Buku 03). Sumber: van den Dool &amp; Kratz (1963).</p>
<h4>Keterkaitan</h4><p>Perhitungan $I_T$ mengikuti metode Bab 10.B dan Bab 17.D.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan data indeks dari jenis kolom berbeda (misalnya DB-1 dengan DB-5) tanpa koreksi.</p>
</details>
<details><summary><h3>D. Analisis aroma pangan menggunakan HS-SPME dan nilai ambang bau (OAV)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kontributor aroma utama sampel pangan melalui perhitungan nilai aktivitas bau (OAV).</p>
<h4>Poin bahasan</h4><ul><li>Ekstraksi volatil kopi, teh, atau rempah menggunakan serat DVB/CAR/PDMS</li><li>Penggabungan data konsentrasi kuantitatif dengan nilai ambang bau sensorik (OT)</li><li>Identifikasi senyawa jejak ber-OAV tinggi yang menentukan karakter aroma</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai aktivitas bau ($\mathrm{OAV}$) adalah perbandingan konsentrasi senyawa aroma dalam sampel ($C_i$) terhadap ambang batas deteksi bau manusia di matriks serupa ($\mathrm{OT}_i > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{OAV}_i = \frac{C_i}{\mathrm{OT}_i}$ ($\mathrm{OT}_i > 0$); senyawa dengan $\mathrm{OAV} \ge 1$ dianggap berkontribusi langsung pada aroma.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika 2-asetil-1-pirolin dalam beras aromatik memiliki $C = 0{,}050\,\mathrm{mg/kg}$ dan ambang bau $\mathrm{OT} = 0{,}001\,\mathrm{mg/kg}$, maka $\mathrm{OAV} = 0{,}050 / 0{,}001 = 50$. Latihan: Tentukan senyawa mana yang lebih dominan: senyawa A ($C = 10\,\mathrm{ppm}, \mathrm{OT} = 5\,\mathrm{ppm}$) atau senyawa B ($C = 0{,}2\,\mathrm{ppm}, \mathrm{OT} = 0{,}02\,\mathrm{ppm}$).</p>
<h4>Batas Cakupan</h4><p>Nilai ambang bau sangat bervariasi antar-individu dan matriks air versus minyak. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Optimasi pemilihan serat SPME telah dibahas pada Bab 16.D.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan senyawa berluas puncak terbesar selalu menjadi penentu utama aroma pangan.</p>
</details>
<details><summary><h3>E. Pengendalian oksidasi sampel minyak atsiri dan injeksi split cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Meminimalkan artefak oksidasi termal pada monoterpena sensitif dan menjaga ketajaman puncak.</p>
<h4>Poin bahasan</h4><ul><li>Pengenceran minyak atsiri (1:20 hingga 1:100) dalam heksana sebelum injeksi split</li><li>Penyimpanan sampel dalam vial kaca gelap berlapis gas nitrogen pada suhu dingin</li><li>Pemantauan pembentukan produk oksidasi seperti p-simena atau karvon</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio indeks kesegaran minyak ($\mathrm{FI}$) dapat dipantau dari perbandingan luas senyawa utama tidak teroksidasi ($A_{prekursor}$) terhadap luas produk oksidasinya ($A_{oksidasi} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{FI} = \frac{A_{prekursor}}{A_{oksidasi}}$ ($A_{oksidasi} > 0$); penurunan rasio menandakan degradasi penyimpanan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Minyak jeruk segar memiliki $A_{limonena} = 95000$ dan $A_{karvon} = 500$, sehingga $\mathrm{FI} = 190$. Setelah 6 bulan penyimpanan hangat, $A_{karvon}$ naik menjadi $2500$ ($A_{limonena} = 93000$), maka $\mathrm{FI} = 37{,}2$. Latihan: Hitung persentase penurunan nilai $\mathrm{FI}$.</p>
<h4>Batas Cakupan</h4><p>Beban injeksi minyak atsiri pekat tanpa split dapat membebani kolom dan menyebabkan fronting parah. Sumber: Grob (2001/2007).</p>
<h4>Keterkaitan</h4><p>Optimasi rasio split untuk mencegah overloading kolom dibahas pada Bab 4.A.</p>
<h4>Kesalahan umum</h4><p>Menyuntikkan minyak atsiri murni tanpa pengenceran pada rasio split rendah.</p>
</details>
</details>

<details><summary><h2>Bab 20: Pemecahan Masalah, Pemeliharaan Kolom, dan Validasi Metode GC</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan diagnosis bentuk puncak abnormal, perawatan gas pembawa, pemotongan dan pengondisian kolom, serta kriteria validasi metode kromatografi gas.</p>
<details><summary><h3>A. Diagnosis bentuk puncak: tailing, fronting, dan puncak terbelah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendiagnosis penyebab puncak terbelah (split peak) serta membandingkan profil puncak sebelum dan sesudah pemeliharaan injector.</p>
<h4>Poin bahasan</h4><ul><li>Evaluasi rasio asimetri ($A_s$) dan tailing ($T$) mengacu pada rumus Bab 2.D sebelum membongkar kolom</li><li>Identifikasi puncak terbelah akibat injeksi manual tersendat, ruang mati ferrule, atau kondensasi pelarut</li><li>Verifikasi pemulihan bentuk puncak melalui uji sebelum dan sesudah penggantian liner serta pemotongan kolom</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemulihan asimetri relatif ($\Delta A_{s,\%}$) mengukur penurunan penyimpangan puncak terhadap bentuk simetris ideal ($A_s = 1{,}00$) memakai definisi $A_s$ dan $T$ dari Bab 2.D ($A_{s,\mathrm{awal}} - 1 > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta A_{s,\%} = \frac{A_{s,\mathrm{awal}} - A_{s,\mathrm{akhir}}}{A_{s,\mathrm{awal}} - 1} \times 100\%$ ($A_{s,\mathrm{awal}} > 1$); periksa juga jarak pemisahan puncak terbelah $\Delta t_{split}$ bila muncul dua bahu dari satu injeksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum perawatan liner, puncak uji memberi $A_{s,\mathrm{awal}} = 2{,}20$ dan terbelah dengan $\Delta t_{split} = 0{,}06$ menit. Setelah penggantian liner dan ferrule, puncak tunggal diperoleh dengan $A_{s,\mathrm{akhir}} = 1{,}12$. Maka pemulihan $\Delta A_{s,\%} = (2{,}20 - 1{,}12)/(2{,}20 - 1{,}00) \times 100\% = 90{,}0\%$. Latihan: Hitung $\Delta A_{s,\%}$ bila $A_s$ turun dari $1{,}80$ menjadi $1{,}16$.</p>
<h4>Batas Cakupan</h4><p>Evaluasi asimetri wajib memakai puncak yang tidak terpotong oleh saturasi detektor. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Perawatan liner yang mengatasi tailing terkait erat dengan Bab 8 dan Bab 18.B.</p>
<h4>Kesalahan umum</h4><p>Langsung mengganti kolom baru padahal penyebab tailing hanya berasal dari liner injector yang kotor.</p>
</details>
<details><summary><h3>B. Perangkap gas pembawa, deteksi kebocoran, dan kontrol oksigen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan alur diagnosis lapangan kebocoran jalur gas pembawa dan kejenuhan perangkap melalui uji penurunan tekanan serta drift garis dasar.</p>
<h4>Poin bahasan</h4><ul><li>Alur pemeriksaan lapangan: pantau drift garis dasar FID/ECD dan perubahan indeks kebocoran tekanan</li><li>Estimasi umur pakai perangkap oksigen dan uap air mengacu pada rumus $t_{pakai}$ Bab 3.B</li><li>Pelaksanaan uji tahan tekanan (pressure drop test) saat instrumen terisolasi pada suhu ruang</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju kebocoran statis ($L_P$) adalah penurunan tekanan jalur gas tertutup ($P_1 - P_2$) per satuan waktu ($\Delta t > 0$), sedangkan kejenuhan perangkap ditandai kenaikan derau atau drift garis dasar di luar batas normal.</p>
<h4>Rumus &amp; prosedur</h4><p>$L_P = \frac{P_1 - P_2}{\Delta t}$ ($\Delta t > 0$, satuan $\mathrm{psi/menit}$ atau $\mathrm{kPa/menit}$); sistem umumnya dinyatakan kedap bila $L_P < 0{,}05\,\mathrm{psi/menit}$ selama $10$ menit. Untuk masa pakai perangkap, gunakan rumus $t_{pakai}$ pada Bab 3.B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji tahan tekanan tertutup, tekanan turun dari $P_1 = 30{,}00\,\mathrm{psi}$ menjadi $P_2 = 28{,}80\,\mathrm{psi}$ dalam $\Delta t = 10{,}0$ menit. Maka $L_P = (30{,}00 - 28{,}80)/10{,}0 = 0{,}12\,\mathrm{psi/menit}$ (melebihi batas $0{,}05\,\mathrm{psi/menit}$, indikasi kebocoran septum atau ferrule). Latihan: Tentukan kelayakan jalur gas jika tekanan turun dari $25{,}00$ menjadi $24{,}60\,\mathrm{psi}$ dalam $10{,}0$ menit.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai pipa plastik atau PTFE pada saluran gas menuju detektor ECD karena permeasi oksigen. Sumber: Rood (2007).</p>
<h4>Keterkaitan</h4><p>Kualitas gas pembawa menjaga umur kolom PEG (Bab 8.B) dan kestabilan garis dasar ECD (Bab 13).</p>
<h4>Kesalahan umum</h4><p>Mengoleskan cairan pendeteksi kebocoran berbasis sabun di dalam port injeksi atau sambungan kolom panas.</p>
</details>
<details><summary><h3>C. Pemotongan kolom (trimming), pengondisian, dan uji campuran Grob</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memulihkan efisiensi kolom dengan pemotongan terkendali serta memantau kinerja melalui uji campuran Grob.</p>
<h4>Poin bahasan</h4><ul><li>Pemotongan 0,5-1 m ujung masuk kolom menggunakan pisau keramik siku tegak lurus</li><li>Pengondisian ulang kolom baru atau lama di bawah aliran gas tanpa menyambung ke detektor sensitif</li><li>Uji campuran Grob untuk menilai efisiensi, keasaman/kebasaan, dan adsorpsi polar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi kehilangan jumlah pelat teoretis maksimum ($\%\Delta N$) akibat pemotongan panjang kolom sebesar $\Delta L$ sebanding dengan fraksi panjang yang dibuang ($L_0 > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\Delta N = \frac{\Delta L}{L_0} \times 100\%$ ($L_0 > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pemotongan $\Delta L = 0{,}60\,\mathrm{m}$ dari kolom sepanjang $L_0 = 30{,}0\,\mathrm{m}$ mengurangi jumlah pelat maksimum sebesar $(0{,}60/30{,}0) \times 100\% = 2{,}0\%$ (masih dapat diterima). Latihan: Hitung sisa panjang dan $\%\Delta N$ setelah 3 kali pemotongan masing-masing $1{,}0\,\mathrm{m}$ pada kolom $30\,\mathrm{m}$.</p>
<h4>Batas Cakupan</h4><p>Potongan berlebih menurunkan resolusi pasangan kritis dan mempercepat waktu retensi. Sumber: Grob &amp; Barry (2004).</p>
<h4>Keterkaitan</h4><p>Pengukuran nilai $N$ dan efisiensi kolom mengacu pada teori pelat Bab 1.D dan kurva efisiensi Bab 2.A–B.</p>
<h4>Kesalahan umum</h4><p>Memotong ujung kolom memakai gunting logam biasa sehingga menciptakan retakan miring dan situs aktif baru.</p>
</details>
<details><summary><h3>D. Uji kesesuaian sistem (SST) sebelum antrean analisis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan parameter penerimaan SST harian untuk memastikan instrumen siap digunakan.</p>
<h4>Poin bahasan</h4><ul><li>Keterulangan luas puncak (RSD $\le 1\text{–}2\%$ untuk 6 injeksi standar)</li><li>Resolusi minimum pasangan kritis ($R_s \ge 1{,}5$ atau $2{,}0$ sesuai protokol)</li><li>Pemeriksaan faktor tailing, jumlah pelat teoretis, dan stabilitas waktu retensi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simpangan baku relatif ($\mathrm{RSD}$) mengukur presisi pengulangan luas puncak standar ($A_i$) terhadap rata-ratanya ($\bar{A} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{\%RSD} = \frac{s}{\bar{A}} \times 100\%$ dengan $s = \sqrt{\frac{\sum (A_i - \bar{A})^2}{n - 1}}$ ($n > 1, \bar{A} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Enam injeksi standar berturut-turut memberi rata-rata luas $\bar{A} = 40000$ dan simpangan baku $s = 320$. Maka $\mathrm{\%RSD} = (320 / 40000) \times 100\% = 0{,}80\%$ (lulus batas $\le 2\%$). Latihan: Hitung $\mathrm{\%RSD}$ bila $\bar{A} = 25000$ dan $s = 600$, lalu tentukan status kelulusannya.</p>
<h4>Batas Cakupan</h4><p>Bila salah satu kriteria SST gagal, analisis sampel tidak boleh dimulai sebelum perbaikan tuntas. Sumber: McNair dkk. (2019).</p>
<h4>Keterkaitan</h4><p>Uji SST harian memastikan data memenuhi syarat kalibrasi Bab 15 dan degradasi liner Bab 18.B.</p>
<h4>Kesalahan umum</h4><p>Tetap menjalankan sampel rutin saat nilai $\mathrm{\%RSD}$ SST melampaui $5\%$ akibat kebocoran septum.</p>
</details>
<details><summary><h3>E. Validasi metode GC: LOD, LOQ, presisi, akurasi, dan ketangguhan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung batas deteksi (LOD) dan kuantifikasi (LOQ) dari data kalibrasi untuk laporan validasi metode.</p>
<h4>Poin bahasan</h4><ul><li>Evaluasi linearitas, selektivitas, LOD, LOQ, akurasi, dan presisi intrahari/antarhari</li><li>Uji ketangguhan (robustness) terhadap variasi kecil suhu oven, laju alir, dan batch kolom</li><li>Dokumentasi lengkap laporan validasi sebelum metode diterapkan secara rutin</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas deteksi ($\mathrm{LOD}$) dan batas kuantifikasi ($\mathrm{LOQ}$) berbasis simpangan baku residu kalibrasi ($s_{y/x}$) atau blanko ($s_b$) berbanding terbalik dengan kemiringan kurva ($m > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{LOD} = \frac{3{,}3\,s_{y/x}}{m}$ dan $\mathrm{LOQ} = \frac{10\,s_{y/x}}{m}$ ($m > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kurva kalibrasi memiliki kemiringan $m = 550\,\mathrm{unit/(mg/L)}$ dan simpangan baku residu $s_{y/x} = 110\,\mathrm{unit}$. Maka $\mathrm{LOD} = 3{,}3 \times 110 / 550 = 0{,}66\,\mathrm{mg/L}$ dan $\mathrm{LOQ} = 10 \times 110 / 550 = 2{,}00\,\mathrm{mg/L}$. Latihan: Hitung LOD dan LOQ apabila $s_{y/x} = 24$ dan $m = 120$.</p>
<h4>Batas Cakupan</h4><p>Nilai LOQ hasil perhitungan wajib diverifikasi secara eksperimental dengan uji presisi dan perolehan nyata. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Parameter $s_{y/x}$ berasal langsung dari evaluasi statistik kalibrasi pada Bab 15.E.</p>
<h4>Kesalahan umum</h4><p>Melaporkan LOQ teoretis hasil hitung tanpa pernah menyuntikkan standar pada konsentrasi tersebut.</p>
</details>
</details>

<h2>Referensi Utama</h2>
<ol>
<li>McNair, H. M., Miller, J. M., & Snow, N. H. (2019). <em>Basic Gas Chromatography</em> (Ed. 3). John Wiley &amp; Sons. ISBN 978-1-119-45075-7.</li>
<li>Grob, R. L., &amp; Barry, E. F. (Ed.). (2004). <em>Modern Practice of Gas Chromatography</em> (Ed. 4). John Wiley &amp; Sons. ISBN 978-0-471-22983-4.</li>
<li>Skoog, D. A., Holler, F. J., &amp; Crouch, S. R. (2018). <em>Principles of Instrumental Analysis</em> (Ed. 7). Cengage Learning. ISBN 978-1-305-57721-3.</li>
<li>Skoog, D. A., West, D. M., Holler, F. J., &amp; Crouch, S. R. (2022). <em>Fundamentals of Analytical Chemistry</em> (Ed. 10). Cengage Learning. ISBN 978-0-357-45039-0.</li>
<li>Grob, K. (2001/2007). <em>Split and Splitless Injection for Quantitative Gas Chromatography</em> (Ed. 4). Wiley-VCH. ISBN 978-3-527-29879-2.</li>
<li>Rood, D. (2007). <em>The Troubleshooting and Maintenance Guide for Gas Chromatographers</em> (Ed. 4). Wiley-VCH. ISBN 978-3-527-61130-0.</li>
<li>van den Dool, H., &amp; Kratz, P. D. (1963). A generalization of the retention index system including linear temperature programmed gas-liquid partition chromatography. <em>Journal of Chromatography A</em>, 11, 463–471. https://doi.org/10.1016/S0021-9673(01)80947-X</li>
</ol>
