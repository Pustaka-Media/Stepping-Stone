<h1>HPLC: C18, Fase Normal, dan Ion-Exchange</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> HPLC (fasa terbalik C18; fase normal silika; ion-exchange; size-exclusion); detektor (UV-Vis, fluorescence, DAD); aplikasi (obat, vitamin, asam amino); aplikasi industri farmasi. TIDAK membahas UHPLC (dibahas di Buku 05).</p>

<p><strong>Struktur Buku:</strong> 21 bab, 107 subbab (Bab 6 dan Bab 14 masing-masing 6 subbab; 19 bab lainnya masing-masing 5 subbab).</p>

<p><strong>Catatan Prasyarat:</strong> Pembaca disarankan menguasai dasar kimia larutan, kesetimbangan asam-basa, spektroskopi UV-Vis/fluoresensi dasar, serta statistika kalibrasi linier sebelum merancang pemisahan HPLC.</p>

<details><summary><h2>Bab 1: Prinsip Dasar dan Parameter Pemisahan HPLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsep waktu retensi, faktor retensi, selektivitas, efisiensi pelat, dan resolusi dasar pada kromatografi cair kinerja tinggi.</p>
<details><summary><h3>A. Distribusi analit, waktu retensi, dan waktu mati (t0)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor retensi ($k$) dari waktu retensi total dan waktu mati kolom HPLC.</p>
<h4>Poin bahasan</h4><ul><li>Kesetimbangan partisi atau adsorpsi antara fase gerak cair dan fasa diam padat</li><li>Pengukuran waktu mati ($t_0$) memakai pelacak tak tertahan seperti urasil atau tiourea</li><li>Rentang ideal faktor retensi ($2 \le k \le 10$) untuk optimasi pemisahan rutin</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor retensi ($k$) adalah perbandingan waktu analit tinggal di fasa diam ($t_R - t_0$) terhadap waktu tinggal di fase gerak ($t_0 > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$k = \frac{t_R - t_0}{t_0} = K \frac{V_S}{V_M}$ ($t_0 > 0, V_M > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom C18 memberi $t_0 = 1{,}40$ menit dan puncak parasetamol di $t_R = 5{,}60$ menit. Maka $k = (5{,}60 - 1{,}40) / 1{,}40 = 3{,}00$ (di rentang ideal 2–10). Latihan: Hitung $t_R$ bila $k = 5{,}5$ dan $t_0 = 1{,}20$ menit.</p>
<h4>Batas Cakupan</h4><p>Nilai $t_0$ yang terukur bergantung pada jenis pelacak dan komposisi organik awal fase gerak. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Faktor retensi $k$ menjadi masukan utama persamaan resolusi Bab 1.D.</p>
<h4>Kesalahan umum</h4><p>Memakai waktu retensi total $t_R$ langsung sebagai pengganti $t_R - t_0$ saat menghitung selektivitas.</p>
</details>
<details><summary><h3>B. Faktor selektivitas (alfa) dan energi bebas transfer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan faktor selektivitas ($\alpha$) dua puncak berdekatan serta mengaitkannya dengan perbedaan energi bebas Gibbs.</p>
<h4>Poin bahasan</h4><ul><li>Definisi selektivitas sebagai rasio faktor retensi puncak lebih lambat terhadap puncak lebih cepat</li><li>Syarat minimal $\alpha > 1{,}05$ agar pemisahan dasar dapat dicapai tanpa kolom terlalu panjang</li><li>Pengendalian $\alpha$ melalui perubahan jenis fasa diam, pelarut organik, dan pH</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor selektivitas ($\alpha$) adalah perbandingan faktor retensi analit kedua ($k_2$) terhadap analit pertama ($k_1 > 0$) dengan ketentuan $k_2 \ge k_1$.</p>
<h4>Rumus &amp; prosedur</h4><p>$\alpha = \frac{k_2}{k_1} = \frac{t_{R2} - t_0}{t_{R1} - t_0}$ ($k_1 > 0$), terkait dengan $\Delta(\Delta G^\circ) = -RT \ln \alpha$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua isomer obat memiliki $k_1 = 2{,}40$ dan $k_2 = 2{,}88$, sehingga $\alpha = 2{,}88 / 2{,}40 = 1{,}20$. Pada $T = 298\,\mathrm{K}$, $\Delta(\Delta G^\circ) = -8{,}314 \times 298 \times \ln(1{,}20) = -452\,\mathrm{J/mol}$. Latihan: Hitung $\alpha$ bila $t_0 = 1{,}0$, $t_{R1} = 4{,}0$, dan $t_{R2} = 4{,}6$ menit.</p>
<h4>Batas Cakupan</h4><p>Jika $\alpha = 1{,}00$, kenaikan efisiensi pelat $N$ berapa pun tidak akan memisahkan kedua puncak. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Perubahan $\alpha$ dikendalikan secara kimiawi pada RP-HPLC Bab 6 dan optimasi gradien Bab 7.</p>
<h4>Kesalahan umum</h4><p>Membagi $t_{R2}$ langsung dengan $t_{R1}$ tanpa mengurangkan $t_0$.</p>
</details>
<details><summary><h3>C. Efisiensi kolom dan jumlah pelat teoretis (N)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung jumlah pelat teoretis ($N$) dan tinggi pelat ($H$) dari lebar puncak kromatogram HPLC.</p>
<h4>Poin bahasan</h4><ul><li>Perhitungan $N$ berbasis lebar alas ($w_b$) maupun lebar setengah tinggi ($w_{1/2}$)</li><li>Hubungan tinggi setara pelat teoretis ($H = L/N$) terhadap ukuran partikel ($d_p$)</li><li>Pemantauan penurunan nilai $N$ sebagai indikator awal kerusakan kolom</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah pelat teoretis ($N$) mengukur ketajaman puncak relatif terhadap waktu retensinya, sedangkan tinggi pelat ($H$) adalah panjang kolom per pelat ($N > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$N = 16\left(\frac{t_R}{w_b}\right)^2 = 5{,}54\left(\frac{t_R}{w_{1/2}}\right)^2$ ($w_b, w_{1/2} > 0$) dan $H = \frac{L}{N}$ ($N > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom $L = 150\,\mathrm{mm}$ menghasilkan puncak dengan $t_R = 6{,}00$ menit dan $w_{1/2} = 0{,}15$ menit. Maka $N = 5{,}54 \times (6{,}00 / 0{,}15)^2 = 8864$ pelat dan $H = 150000 / 8864 = 16{,}9\,\mu\mathrm{m}$. Latihan: Hitung $N$ memakai $w_b = 0{,}28$ menit untuk $t_R = 7{,}00$ menit.</p>
<h4>Batas Cakupan</h4><p>Rumus Gaussian hanya akurat bagi puncak simetris dengan faktor asimetri $0{,}8\text{–}1{,}2$. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Faktor mekanistik penyebab pelebaran pelat $H$ diuraikan pada persamaan van Deemter Bab 2.A.</p>
<h4>Kesalahan umum</h4><p>Mengukur $N$ pada kondisi gradien memakai rumus isotermal sehingga nilai $N$ tampak tinggi semu.</p>
</details>
<details><summary><h3>D. Persamaan resolusi dasar (Purnell) dan optimasi tiga faktor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung resolusi ($R_s$) pasangan puncak kritis dan membandingkan daya ungkit $N$, $\alpha$, dan $k$.</p>
<h4>Poin bahasan</h4><ul><li>Syarat pemisahan garis dasar kuantitatif ($R_s \ge 1{,}5$ untuk puncak Gaussian seimbang)</li><li>Kontribusi terbesar berasal dari selektivitas $\alpha$, disusul efisiensi $\sqrt{N}$, lalu $k/(1+k)$</li><li>Penggunaan target $R_s \ge 2{,}0$ pada metode mutu farmasi guna memberi margin keamanan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Resolusi ($R_s$) mengukur rasio jarak antar-puncak ($t_{R2} - t_{R1}$) terhadap rata-rata lebar alas keduanya, yang diturunkan pula menjadi persamaan Purnell.</p>
<h4>Rumus &amp; prosedur</h4><p>$R_s = \frac{2(t_{R2} - t_{R1})}{w_{b1} + w_{b2}} = \frac{\sqrt{N}}{4}\left(\frac{\alpha - 1}{\alpha}\right)\left(\frac{k_2}{1 + k_2}\right)$ ($w_{b1}+w_{b2} > 0, \alpha > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $N = 10000$, $\alpha = 1{,}10$, dan $k_2 = 4{,}0$, maka $R_s = (100/4) \times (0{,}10/1{,}10) \times (4{,}0/5{,}0) = 25 \times 0{,}0909 \times 0{,}80 = 1{,}82$ (melampaui 1,5). Latihan: Hitung $R_s$ bila $N$ digandakan menjadi $20000$ pada $\alpha$ dan $k_2$ tetap.</p>
<h4>Batas Cakupan</h4><p>Untuk pasangan puncak dengan rasio tinggi ekstrem (misalnya 100:1), diperlukan $R_s > 2{,}0$. Sumber: Snyder dkk. (1997).</p>
<h4>Keterkaitan</h4><p>Strategi sistematis memilih variabel $\alpha$, $k$, dan $N$ dipakai pada pengembangan metode Bab 16.</p>
<h4>Kesalahan umum</h4><p>Memperpanjang kolom empat kali lipat hanya untuk menggandakan resolusi alih-alih menyesuaikan selektivitas.</p>
</details>
<details><summary><h3>E. Kapasitas puncak (nc) dan waktu analisis minimum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kapasitas puncak ($n_c$) kondisi isotermal dan elusi gradien pada kromatografi cair.</p>
<h4>Poin bahasan</h4><ul><li>Keterbatasan elusi isotermal dalam memisahkan sampel multikomponen rentang polaritas lebar</li><li>Definisi kapasitas puncak sebagai jumlah maksimum puncak beresolusi $R_s = 1{,}0$ dalam jendela waktu</li><li>Peningkatan drastis $n_c$ melalui penerapan gradien komposisi pelarut</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas puncak gradien ($n_c$) adalah rasio panjang jendela waktu gradien ($t_G$) terhadap rata-rata lebar alas puncak $4\sigma$ ($w_b > 0$) ditambah satu.</p>
<h4>Rumus &amp; prosedur</h4><p>$n_c = 1 + \frac{t_G}{\bar{w}_b}$ ($\bar{w}_b > 0$), sedangkan isotermal $n_{c,\mathrm{iso}} = 1 + \frac{\sqrt{N}}{4}\ln\left(\frac{t_{\mathrm{akhir}}}{t_0}\right)$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gradien berdurasi $t_G = 20{,}0$ menit menghasilkan lebar alas puncak rata-rata $\bar{w}_b = 0{,}25$ menit. Maka $n_c = 1 + (20{,}0 / 0{,}25) = 81$ puncak. Latihan: Hitung $n_c$ jika $t_G = 15{,}0$ menit dan $\bar{w}_b = 0{,}20$ menit.</p>
<h4>Batas Cakupan</h4><p>Kapasitas puncak teoretis mengasumsikan sebaran puncak merata tanpa pengelompokan. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Optimasi kemiringan dan waktu gradien dibahas rinci pada Bab 7.C.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan sampel 40 komponen selalu dapat dipisahkan rapi pada satu kolom dengan $n_c = 50$.</p>
</details>
</details>

<details><summary><h2>Bab 2: Teori Pelebaran Pita dan Efisiensi Kolom Cair</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan persamaan van Deemter dan Knox, laju alir optimal, difusi analit cair, serta ukuran bentuk asimetri puncak.</p>
<details><summary><h3>A. Persamaan van Deemter pada kromatografi cair</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan ketiga suku pelebaran pita ($A, B, C$) dan menghitung tinggi pelat minimum pada HPLC.</p>
<h4>Poin bahasan</h4><ul><li>Difusi pusaran (suku A) akibat jalur tak seragam melewati unggun partikel</li><li>Difusi longitudinal (suku B) yang relatif kecil dalam fase gerak cair dibanding gas</li><li>Hambatan perpindahan massa (suku C) yang mendominasi pada laju alir tinggi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan van Deemter menyatakan tinggi setara pelat teoretis ($H$) sebagai fungsi kecepatan linier fase gerak ($u > 0$) dengan parameter $A$, $B$, dan $C$.</p>
<h4>Rumus &amp; prosedur</h4><p>$H = A + \frac{B}{u} + C u$ ($u > 0$), dengan kecepatan optimal $u_{\mathrm{opt}} = \sqrt{\frac{B}{C}}$ dan $H_{\min} = A + 2\sqrt{BC}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $A = 3{,}0\,\mu\mathrm{m}$, $B = 2{,}0\,\mu\mathrm{m\cdot mm/s}$, dan $C = 1{,}25\,\mu\mathrm{m\cdot s/mm}$, maka $u_{\mathrm{opt}} = \sqrt{2{,}0 / 1{,}25} = 1{,}26\,\mathrm{mm/s}$ dan $H_{\min} = 3{,}0 + 2\sqrt{2{,}5} = 6{,}16\,\mu\mathrm{m}$. Latihan: Hitung $H$ pada $u = 3{,}0\,\mathrm{mm/s}$.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku bila terjadi pelebaran ekstra-kolom dominan dari pipa atau sel detektor. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Kontribusi pelebaran ekstra-kolom dibahas terpisah pada Bab 4.D.</p>
<h4>Kesalahan umum</h4><p>Menjalankan kolom partikel berpori besar pada laju alir sangat tinggi tanpa memperhitungkan lonjakan suku $C$.</p>
</details>
<details><summary><h3>B. Persamaan Knox tereduksi dan evaluasi mutu pengepakan kolom</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung parameter tereduksi ($h, \nu$) untuk menilai apakah pengepakan kolom HPLC masih optimal.</p>
<h4>Poin bahasan</h4><ul><li>Normalisasi tinggi pelat terhadap diameter partikel ($h = H/d_p$)</li><li>Normalisasi kecepatan linier terhadap difusivitas analit ($\nu = u d_p / D_m$)</li><li>Tolok ukur kolom terkemas baik: $h_{\min}$ sekitar 2,0 hingga 2,5</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan Knox menghubungkan tinggi pelat tereduksi ($h = H/d_p$) terhadap kecepatan tereduksi ($\nu = u d_p / D_m$) menggunakan koefisien empiris $a, b, c$.</p>
<h4>Rumus &amp; prosedur</h4><p>$h = a\nu^{1/3} + \frac{b}{\nu} + c\nu$ ($\nu > 0$), di mana kolom terkemas baik memiliki $a \approx 1$, $b \approx 2$, dan $c \approx 0{,}05\text{–}0{,}1$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kolom $d_p = 5{,}0\,\mu\mathrm{m}$ dengan $H = 12{,}5\,\mu\mathrm{m}$, maka $h = 12{,}5 / 5{,}0 = 2{,}50$ (pengepakan baik). Jika $u = 1{,}0\,\mathrm{mm/s}$ dan $D_m = 1{,}0 \times 10^{-5}\,\mathrm{cm^2/s}$ ($10^{-3}\,\mathrm{mm^2/s}$), maka $\nu = (1{,}0 \times 0{,}005)/0{,}001 = 5{,}0$. Latihan: Hitung $h$ jika $a=1{,}0$, $b=2{,}0$, $c=0{,}1$ pada $\nu = 8{,}0$.</p>
<h4>Batas Cakupan</h4><p>Nilai $D_m$ berubah terhadap viskositas pelarut dan suhu oven kolom. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Perbandingan partikel berpori penuh dan core-shell diulas pada Bab 5.C.</p>
<h4>Kesalahan umum</h4><p>Membandingkan nilai $H$ absolut antar-kolom yang ukuran partikelnya berbeda tanpa menormalkan terhadap $d_p$.</p>
</details>
<details><summary><h3>C. Persamaan Wilke-Chang dan pengaruh viskositas suhu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan perubahan koefisien difusi analit ($D_m$) saat suhu atau pelarut HPLC diubah.</p>
<h4>Poin bahasan</h4><ul><li>Difusi analit cair sekitar $10^4$ kali lebih lambat dibanding gas</li><li>Peningkatan suhu menurunkan viskositas ($\eta$) dan memperbesar $D_m$</li><li>Dampak penurunan viskositas terhadap penurunan tekanan balik pompa</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan Wilke-Chang menyatakan koefisien difusi molekuler cair ($D_m$) berbanding lurus dengan suhu absolut ($T$) dan berbanding terbalik dengan viskositas dinamis pelarut ($\eta > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\frac{D_{m2}}{D_{m1}} = \frac{T_2 \cdot \eta_1}{T_1 \cdot \eta_2}$ ($T_1 > 0, \eta_2 > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan suhu fase gerak air dari $25^\circ\mathrm{C}$ ($298\,\mathrm{K}, \eta_1 = 0{,}89\,\mathrm{cP}$) ke $50^\circ\mathrm{C}$ ($323\,\mathrm{K}, \eta_2 = 0{,}55\,\mathrm{cP}$) meningkatkan difusi sebesar $(323 \times 0{,}89)/(298 \times 0{,}55) = 1{,}75\times$. Latihan: Hitung faktor kenaikan $D_m$ jika viskositas turun dari $1{,}20\,\mathrm{cP}$ ($298\,\mathrm{K}$) menjadi $0{,}70\,\mathrm{cP}$ ($318\,\mathrm{K}$).</p>
<h4>Batas Cakupan</h4><p>Tidak memperhitungkan perubahan asosiasi pelarut bila komposisi campuran biner berubah drastis. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Penurunan viskositas juga menentukan penurunan tekanan balik pada Bab 3.A.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan suhu kolom tidak memengaruhi nilai $t_R$ maupun lebar puncak.</p>
</details>
<details><summary><h3>D. Faktor asimetri (As) dan faktor tailing USP (T)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor asimetri ($A_s$) dan tailing USP ($T$) untuk menilai kelayakan bentuk puncak HPLC.</p>
<h4>Poin bahasan</h4><ul><li>Pengukuran $A_s$ pada 10% tinggi puncak dan $T$ pada 5% tinggi puncak</li><li>Batas penerimaan farmakope umumnya $0{,}8 \le T \le 1{,}5$ (atau maksimum $2{,}0$)</li><li>Perbedaan penyebab tailing (silanol aktif) dibanding fronting (kelebihan beban kolom)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor asimetri ($A_s$) adalah rasio lebar paruh kanan ($b_{10\%}$) terhadap kiri ($a_{10\%} > 0$), sedangkan faktor tailing USP ($T$) adalah perbandingan lebar total pada $5\%$ tinggi terhadap dua kali lebar kiri ($a_{5\%} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$A_s = \frac{b_{10\%}}{a_{10\%}}$ ($a_{10\%} > 0$) dan $T = \frac{a_{5\%} + b_{5\%}}{2\,a_{5\%}}$ ($a_{5\%} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada $5\%$ tinggi puncak, lebar kiri $a_{5\%} = 0{,}08$ menit dan kanan $b_{5\%} = 0{,}14$ menit. Maka $T = (0{,}08 + 0{,}14)/(2 \times 0{,}08) = 1{,}38$ (memenuhi batas $\le 1{,}5$). Latihan: Hitung $A_s$ bila $a_{10\%} = 0{,}09$ menit dan $b_{10\%} = 0{,}18$ menit.</p>
<h4>Batas Cakupan</h4><p>Evaluasi bentuk puncak hanya valid pada puncak yang bebas dari ko-elusi atau kejenuhan detektor. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Perbaikan tailing pada senyawa basa terkait dengan strategi endcapping silika Bab 5.B dan dapar Bab 7.A.</p>
<h4>Kesalahan umum</h4><p>Menyamakan nilai $A_s$ (10%) dengan nilai $T$ USP (5%) dalam laporan uji kesesuaian sistem.</p>
</details>
<details><summary><h3>E. Keterkaitan ukuran partikel, panjang kolom, dan tekanan kerja</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi tekanan balik pompa memakai persamaan Darcy-Kozeny saat ukuran partikel atau laju alir diubah.</p>
<h4>Poin bahasan</h4><ul><li>Tekanan balik berbanding terbalik dengan kuadrat diameter partikel ($1/d_p^2$)</li><li>Penggunaan rentang tekanan HPLC konvensional hingga sekitar 400 bar (6000 psi)</li><li>Batas kompromi antara kecepatan analisis dan umur segel pompa</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan Darcy-Kozeny menyatakan bahwa penurunan tekanan sepanjang kolom ($\Delta P$) sebanding dengan panjang kolom ($L$), viskositas ($\eta$), dan kecepatan linier ($u$), namun berbanding terbalik dengan $d_p^2$ ($d_p > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta P = \frac{\phi \cdot \eta \cdot L \cdot u}{d_p^2}$ ($d_p > 0$), dengan faktor hambatan aliran $\phi \approx 500\text{–}1000$ untuk partikel bulat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom $d_p = 5\,\mu\mathrm{m}$ beroperasi pada $\Delta P_1 = 120$ bar. Jika diganti kolom identik berpartikel $d_p = 3\,\mu\mathrm{m}$ pada $u$ dan $\eta$ tetap, maka $\Delta P_2 = 120 \times (5/3)^2 = 333$ bar. Latihan: Hitung tekanan balik jika panjang kolom $5\,\mu\mathrm{m}$ ditambah dari $150\,\mathrm{mm}$ menjadi $250\,\mathrm{mm}$ pada kondisi tetap.</p>
<h4>Batas Cakupan</h4><p>Kolom berpartikel sub-2 um dan sistem tekanan di atas 600 bar termasuk ranah UHPLC (dibahas di Buku 05). Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Batas tekanan kerja HPLC konvensional menentukan spesifikasi pompa Bab 3.A.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan memperkecil partikel setengahnya hanya menggandakan tekanan balik padahal meningkat empat kali lipat.</p>
</details>
</details>

<details><summary><h2>Bab 3: Instrumentasi Pompa, Degasser, dan Sistem Gradien</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pompa piston ganda, penghilangan gas terlarut, pencampuran gradien tekanan tinggi vs rendah, serta volume jeda (dwell volume).</p>
<details><summary><h3>A. Pompa piston ganda dan peredaman pulsa aliran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara kerja pompa piston seri/paralel dan menghitung akurasi laju alir pompa HPLC.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan katup periksa (check valve) safir/rubi untuk aliran searah bebas balik</li><li>Konfigurasi piston ganda bergantian fase guna meredam denyut tekanan</li><li>Kompresibilitas pelarut organik (asetonitril/metanol) yang memengaruhi pengantaran volume</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan laju alir relatif ($\%E_Q$) adalah selisih persentase antara laju alir terukur gravimetri ($Q_{\mathrm{ukur}}$) terhadap nilai setel instrumen ($Q_{\mathrm{set}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%E_Q = \frac{Q_{\mathrm{ukur}} - Q_{\mathrm{set}}}{Q_{\mathrm{set}}} \times 100\%$ ($Q_{\mathrm{set}} > 0$); umumnya batas akurasi $\pm 1\%$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada $Q_{\mathrm{set}} = 1{,}00\,\mathrm{mL/menit}$, air tertampung selama $5{,}00$ menit bermassa $4{,}965\,\mathrm{g}$ ($\rho = 0{,}997\,\mathrm{g/mL}$), sehingga $Q_{\mathrm{ukur}} = 4{,}965 / (0{,}997 \times 5{,}00) = 0{,}996\,\mathrm{mL/menit}$ dan $\%E_Q = -0{,}40\%$ (lulus). Latihan: Hitung $\%E_Q$ jika tertampung $9{,}82\,\mathrm{mL}$ dalam $10{,}0$ menit pada $Q_{\mathrm{set}} = 1{,}00\,\mathrm{mL/menit}$.</p>
<h4>Batas Cakupan</h4><p>Jangan menjalankan pompa kering tanpa pelarut agar segel piston PTFE tidak tergores. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Gangguan katup periksa dan gelembung udara dianalisis pada pemecahan masalah Bab 21.A.</p>
<h4>Kesalahan umum</h4><p>Mengukur akurasi pompa memakai air tanpa mengoreksi densitas air pada suhu ruang.</p>
</details>
<details><summary><h3>B. Degassing vakum daring dan pencegahan gelembung udara</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bahaya kavitasi akibat pencampuran air-metanol/asetonitril dan fungsi degasser vakum membran.</p>
<h4>Poin bahasan</h4><ul><li>Penurunan kelarutan udara terlarut saat air dicampur pelarut organik (reaksi eksotermik)</li><li>Penggunaan degasser membran PTFE/AF vakum daring untuk menghilangkan gas kontinu</li><li>Gejala gelembung di kepala pompa: fluktuasi tekanan drastis dan lonjakan garis dasar UV</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi degassing ($\eta_{\mathrm{degas}}$) menyatakan persentase pengurangan oksigen terlarut ($C_{\mathrm{awal}} - C_{\mathrm{akhir}}$) terhadap kondisi jenuh awal ($C_{\mathrm{awal}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\eta_{\mathrm{degas}} = \frac{C_{\mathrm{awal}} - C_{\mathrm{akhir}}}{C_{\mathrm{awal}}} \times 100\%$ ($C_{\mathrm{awal}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika oksigen terlarut turun dari $8{,}2\,\mathrm{mg/L}$ menjadi $1{,}6\,\mathrm{mg/L}$ setelah melewati degasser daring, maka $\eta_{\mathrm{degas}} = (8{,}2 - 1{,}6)/8{,}2 \times 100\% = 80{,}5\%$. Latihan: Hitung konsentrasi sisa jika efisiensi degassing $75\%$ dari kadar awal $8{,}0\,\mathrm{mg/L}$.</p>
<h4>Batas Cakupan</h4><p>Degassing ultrasonik berlebih pada pelarut volatil dapat mengubah komposisi awal fase gerak. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Oksigen terlarut juga memadamkan emisi pada detektor fluoresensi Bab 14.B.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan degassing ketika memakai pompa gradien tekanan rendah (kuaterner).</p>
</details>
<details><summary><h3>C. Sistem gradien tekanan rendah (kuaterner) vs tekanan tinggi (biner)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan keunggulan, risiko gelembung, dan volume jeda antara sistem pencampuran kuaterner dan biner.</p>
<h4>Poin bahasan</h4><ul><li>Sistem kuaterner memakai katup proporsional sebelum satu pompa utama (biaya rendah, 4 pelarut)</li><li>Sistem biner memakai dua pompa terpisah yang mencampur pelarut di sisi tekanan tinggi</li><li>Volume jeda (dwell volume) sistem biner jauh lebih kecil dibanding kuaterner</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu tunda gradien ($t_D$) adalah perbandingan volume jeda instrumen ($V_D$) terhadap laju alir pompa ($Q > 0$) dari katup pencampur hingga ujung masuk kolom.</p>
<h4>Rumus &amp; prosedur</h4><p>$t_D = \frac{V_D}{Q}$ ($Q > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sistem kuaterner memiliki $V_D = 1{,}20\,\mathrm{mL}$ dan sistem biner $V_D = 0{,}35\,\mathrm{mL}$. Pada $Q = 1{,}00\,\mathrm{mL/menit}$, waktu tunda kuaterner $t_D = 1{,}20$ menit sedangkan biner $t_D = 0{,}35$ menit. Latihan: Hitung selisih $t_D$ kedua sistem jika dijalankan pada $Q = 0{,}50\,\mathrm{mL/menit}$.</p>
<h4>Batas Cakupan</h4><p>Perubahan sistem biner ke kuaterner saat transfer metode dapat menggeser waktu retensi puncak awal. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Koreksi waktu tunda $t_D$ diterapkan langsung saat transfer metode antar-instrumen Bab 20.E.</p>
<h4>Kesalahan umum</h4><p>Menjalankan metode gradien cepat tanpa mengukur nilai $V_D$ instrumen masing-masing.</p>
</details>
<details><summary><h3>D. Metode pengukuran dwell volume (VD) dengan jejak aseton</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur volume jeda sistem ($V_D$) secara eksperimental menggunakan uji step-gradient pelarut UV.</p>
<h4>Poin bahasan</h4><ul><li>Penggantian kolom dengan konektor hambatan rendah (union restrictor)</li><li>Pemompaan air pada kanal A dan air beraseton 0,1% (absorbansi 254/265 nm) pada kanal B</li><li>Pembacaan waktu setengah tinggi ($t_{50\%}$) dikurangi waktu setengah lebar gradien ($0{,}5\,t_G$)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Volume jeda ($V_D$) dihitung dari waktu tercapainya $50\%$ tinggi langkah absorbansi UV ($t_{50\%}$) dikurangi setengah durasi program gradien linier ($t_G/2$) dikali laju alir ($Q$).</p>
<h4>Rumus &amp; prosedur</h4><p>$V_D = Q \left(t_{50\%} - \frac{t_G}{2}\right)$ (syarat $t_{50\%} > t_G/2$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji gradien $0\text{–}100\%$ B selama $t_G = 10{,}0$ menit pada $Q = 1{,}00\,\mathrm{mL/menit}$ mencapai $50\%$ sinyal di $t_{50\%} = 6{,}40$ menit. Maka $V_D = 1{,}00 \times (6{,}40 - 5{,}00) = 1{,}40\,\mathrm{mL}$. Latihan: Hitung $V_D$ jika $t_G = 8{,}0$ menit, $Q = 1{,}50\,\mathrm{mL/menit}$, dan $t_{50\%} = 4{,}80$ menit.</p>
<h4>Batas Cakupan</h4><p>Pastikan pencampuran sempurna tanpa gelembung udara di sel alir UV selama uji. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Data $V_D$ menjadi dokumentasi wajib kualifikasi operasional instrumen Bab 20.A.</p>
<h4>Kesalahan umum</h4><p>Membaca titik mulai kenaikan absorbansi ($t_{1\%}$) alih-alih titik tengah $t_{50\%}$ pada gradien landai.</p>
</details>
<details><summary><h3>E. Kompresibilitas pelarut, pembersihan segel (seal wash), dan dapar garam</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kebutuhan sistem pencucian segel belakang piston saat memompa fase gerak berdapar garam.</p>
<h4>Poin bahasan</h4><ul><li>Penguapan air di belakang piston meninggalkan kristal garam dapar yang mengikis segel</li><li>Penggunaan larutan pencuci air:metanol atau air:isopropanol (90:10) pada belakang piston</li><li>Prosedur pembilasan kolom dengan air tanpa garam sebelum mengganti ke pelarut organik tinggi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Presipitasi garam dapar dapat dicegah selama konsentrasi efektif garam hasil pencampuran ($C_{\mathrm{garam,campur}}$) berada di bawah kelarutan maksimumnya ($S_{\mathrm{maks}}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$C_{\mathrm{garam,campur}} = C_{\mathrm{awal}} \cdot (1 - \phi_{\mathrm{org}})$ ($0 \le \phi_{\mathrm{org}} \le 1$), wajib diuji kelarutan sebelum masuk kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dapar fosfat $50\,\mathrm{mM}$ ($S_{\mathrm{maks}}$ pada 70% ACN adalah $10\,\mathrm{mM}$) dicampur dengan $\phi_{\mathrm{org}} = 0{,}70$ ACN, sehingga konsentrasi efektifnya $50 \times 0{,}30 = 15\,\mathrm{mM} > 10\,\mathrm{mM}$ (berisiko mengendap). Latihan: Tentukan konsentrasi fosfat efektif bila dapar $20\,\mathrm{mM}$ dicampur dengan $\phi_{\mathrm{org}} = 0{,}60$.</p>
<h4>Batas Cakupan</h4><p>Jangan pernah membilas langsung kolom berisi dapar fosfat dengan 100% asetonitril. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Ketentuan dapar dan batas kelarutan garam diulas lebih lanjut pada Bab 7.A dan Bab 21.B.</p>
<h4>Kesalahan umum</h4><p>Membiarkan larutan dapar fosfat mengering di dalam kepala pompa selama akhir pekan.</p>
</details>
</details>

<details><summary><h2>Bab 4: Injektor, Autosampler, dan Efek Volume Ekstra-Kolom</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas injeksi loop penuh vs parsial, efek pelarut sampel, pelebaran ekstra-kolom akibat pipa kapiler, serta pencegahan carryover.</p>
<details><summary><h3>A. Katup enam-saluran: injeksi loop penuh vs loop parsial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan presisi injeksi loop penuh dan parsial serta menghitung volume bilas berlebih yang diperlukan.</p>
<h4>Poin bahasan</h4><ul><li>Mekanisme posisi Load dan Inject pada katup putar enam-saluran (six-port valve)</li><li>Syarat pengisian berlebih 3–5 kali volume loop pada mode loop penuh agar bebas efek profil laminar</li><li>Fleksibilitas mode loop parsial dengan batas maksimum 50% volume loop</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor pengisian berlebih ($\mathrm{OF}$) adalah rasio volume sampel yang dimasukkan ke katup ($V_{\mathrm{injek}}$) terhadap volume nominal loop ($V_{\mathrm{loop}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{OF} = \frac{V_{\mathrm{injek}}}{V_{\mathrm{loop}}}$ ($V_{\mathrm{loop}} > 0$); dianjurkan $\mathrm{OF} \ge 3$ untuk mode penuh dan $\le 0{,}5$ untuk mode parsial.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk loop $V_{\mathrm{loop}} = 20\,\mu\mathrm{L}$ pada mode loop penuh presisi tinggi, volume sampel minimal adalah $V_{\mathrm{injek}} = 3 \times 20 = 60\,\mu\mathrm{L}$ (ideal $100\,\mu\mathrm{L}$). Latihan: Tentukan volume maksimum injeksi aman pada mode parsial untuk loop $50\,\mu\mathrm{L}$.</p>
<h4>Batas Cakupan</h4><p>Jika sampel terbatas, gunakan mode parsial atau autosampler aliran langsung (flow-through needle). Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Presisi injeksi memengaruhi keterulangan SST harian Bab 20.A.</p>
<h4>Kesalahan umum</h4><p>Memasukkan tepat $20\,\mu\mathrm{L}$ sampel ke dalam loop $20\,\mu\mathrm{L}$ dan mengharapkan akurasi volume penuh.</p>
</details>
<details><summary><h3>B. Efek kekuatan pelarut sampel (solvent mismatch)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah pelebaran dan pembelahan puncak akibat kekuatan elusi pelarut sampel melebihi fase gerak.</p>
<h4>Poin bahasan</h4><ul><li>Pelarut sampel lebih kuat dari fase gerak awal mencegah fokus kepala kolom</li><li>Gejala khas: puncak awal terbelah atau melebar parah sedangkan puncak akhir tetap tajam</li><li>Aturan praktis melarutkan sampel dalam fase gerak awal atau pelarut lebih lemah</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas volume injeksi aman ($V_{\mathrm{inj,maks}}$) pada kondisi pelarut sampel lebih kuat umumnya jauh lebih kecil daripada saat pelarut sampel cocok dengan fase gerak ($\sigma_V$ = simpangan baku volume puncak).</p>
<h4>Rumus &amp; prosedur</h4><p>$V_{\mathrm{inj,maks}} \le 0{,}25\,V_{R1} / \sqrt{N}$ (atau $\le 2\%$ dari volume puncak awal untuk menjaga kehilangan pelat $<10\%$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Puncak awal terelusi pada $V_{R1} = 2{,}0\,\mathrm{mL}$ ($2000\,\mu\mathrm{L}$) di kolom dengan $N = 10000$ ($\sqrt{N} = 100$). Maka volume injeksi maksimum aman $V_{\mathrm{inj,maks}} = 0{,}25 \times 2000 / 100 = 5{,}0\,\mu\mathrm{L}$ bila memakai pelarut kuat. Latihan: Hitung $V_{\mathrm{inj,maks}}$ jika $V_{R1} = 4{,}0\,\mathrm{mL}$ dan $N = 6400$.</p>
<h4>Batas Cakupan</h4><p>Pengenceran sampel dengan air sebelum injeksi efektif menaikkan batas volume aman di RP-HPLC. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Kekuatan pelarut organik pada RP-HPLC dibahas terinci di Bab 7.B.</p>
<h4>Kesalahan umum</h4><p>Menyuntikkan $50\,\mu\mathrm{L}$ ekstrak metanol murni ke kolom yang memulai gradien pada $10\%$ metanol.</p>
</details>
<details><summary><h3>C. Volume pipa kapiler penghubung dan varians tabung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung volume internal dan varians pelebaran pita pipa kapiler baja tahan karat atau PEEK.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan pipa berdiameter dalam kecil (0,12–0,18 mm) sependek mungkin</li><li>Pengaruh kuadrat hingga pangkat empat diameter dalam pipa terhadap pelebaran pita</li><li>Kode warna pipa PEEK standar (kuning 0,18 mm; merah 0,13 mm; biru 0,25 mm)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Volume internal pipa kapiler ($V_t$) bergantung pada panjang ($L$) dan jari-jari dalam ($r = d_i/2$), sedangkan kontribusi varians volumenya ($\sigma_t^2$) mengikuti model Taylor-Aris.</p>
<h4>Rumus &amp; prosedur</h4><p>$V_t = \frac{\pi d_i^2 L}{4}$ dan $\sigma_t^2 = \frac{\pi d_i^4 L Q}{96 D_m}$ ($D_m > 0$, satuan konsisten).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pipa PEEK berdiameter dalam $d_i = 0{,}25\,\mathrm{mm}$ sepanjang $L = 500\,\mathrm{mm}$ memiliki volume $V_t = \pi (0{,}25)^2 (500) / 4 = 24{,}5\,\mu\mathrm{L}$. Jika diganti pipa merah $d_i = 0{,}13\,\mathrm{mm}$ sepanjang $200\,\mathrm{mm}$, volumenya turun menjadi $2{,}65\,\mu\mathrm{L}$ ($9{,}2\times$ lebih kecil). Latihan: Bandingkan faktor $d_i^4$ antara pipa $0{,}25\,\mathrm{mm}$ dan $0{,}13\,\mathrm{mm}$.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai pipa PEEK di dekat pelarut THF pekat atau diklorometana yang dapat menggembungkan polimer. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Varians pipa digabungkan dengan varians sel detektor pada Bab 4.D.</p>
<h4>Kesalahan umum</h4><p>Memakai pipa biru $0{,}50\,\mathrm{mm}$ sepanjang 1 meter di antara kolom analitik dan detektor UV.</p>
</details>
<details><summary><h3>D. Hukum penjumlahan varians dan efisiensi ekstra-kolom</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persen penurunan efisiensi pelat kolom akibat volume ekstra-kolom ($\sigma_{ec}^2$).</p>
<h4>Poin bahasan</h4><ul><li>Penjumlahan varians independen: injektor, pipa penghubung, kolom, dan sel detektor</li><li>Dampak lebih parah pada kolom berdiameter sempit (2,1 mm) dan puncak awal ($k$ kecil)</li><li>Target praktis agar varians ekstra-kolom di bawah 10% varians kolom</li></ul>
<h4>Definisi &amp; notasi</h4><p>Varians total puncak terukur ($\sigma_{\mathrm{tot}}^2$) merupakan jumlah varians kolom ($\sigma_{\mathrm{kol}}^2$) dan seluruh kontribusi ekstra-kolom ($\sigma_{ec}^2$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\sigma_{\mathrm{tot}}^2 = \sigma_{\mathrm{kol}}^2 + \sigma_{ec}^2$ dan efisiensi efektif $N_{\mathrm{eff}} = N_{\mathrm{kol}} \cdot \frac{\sigma_{\mathrm{kol}}^2}{\sigma_{\mathrm{kol}}^2 + \sigma_{ec}^2}$ ($\sigma_{\mathrm{tot}}^2 > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom memiliki $N_{\mathrm{kol}} = 10000$ dan $\sigma_{\mathrm{kol}}^2 = 400\,\mu\mathrm{L}^2$. Jika sistem memberi $\sigma_{ec}^2 = 100\,\mu\mathrm{L}^2$, maka $N_{\mathrm{eff}} = 10000 \times (400 / 500) = 8000$ pelat (kehilangan efisiensi $20\%$). Latihan: Hitung $N_{\mathrm{eff}}$ jika $\sigma_{ec}^2$ ditekan menjadi $20\,\mu\mathrm{L}^2$.</p>
<h4>Batas Cakupan</h4><p>Semakin besar faktor retensi $k$, semakin kecil dampak relatif $\sigma_{ec}^2$ terhadap $N_{\mathrm{eff}}$. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Volume sel alir detektor UV-Vis dibahas lanjut pada Bab 12.D.</p>
<h4>Kesalahan umum</h4><p>Menyalahkan kolom baru berkualitas buruk padahal kehilangan pelat disebabkan sel detektor bervolume besar.</p>
</details>
<details><summary><h3>E. Pengendalian carryover autosampler dan pencucian jarum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur persen carryover dari injeksi blanko pasca-standar tertinggi dan memilih pelarut bilas efektif.</p>
<h4>Poin bahasan</h4><ul><li>Pemeriksaan injeksi blanko pelarut tepat setelah standar batas atas kalibrasi (ULOQ)</li><li>Penggunaan pencucian luar dan dalam jarum dengan campuran pelarut kuat-lemah</li><li>Ambang penerimaan farmasi umumnya carryover di bawah 20% area LOQ (atau <0,05% ULOQ)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen carryover ($\%\mathrm{CO}$) adalah perbandingan luas puncak analit pada injeksi blanko pasca-ULOQ ($A_{\mathrm{blanko}}$) terhadap luas puncak standar tertinggi ($A_{\mathrm{ULOQ}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\mathrm{CO} = \frac{A_{\mathrm{blanko}}}{A_{\mathrm{ULOQ}}} \times 100\%$ ($A_{\mathrm{ULOQ}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Injeksi ULOQ memberi luas $A_{\mathrm{ULOQ}} = 2500000$, lalu blanko tepat sesudahnya memberi $A_{\mathrm{blanko}} = 750$. Maka $\%\mathrm{CO} = (750 / 2500000) \times 100\% = 0{,}030\%$ (lulus ambang $<0{,}05\%$). Latihan: Hitung $\%\mathrm{CO}$ bila $A_{\mathrm{blanko}} = 1800$ dan $A_{\mathrm{ULOQ}} = 2000000$.</p>
<h4>Batas Cakupan</h4><p>Jika carryover persisten, periksa segel rotor katup dan tempat duduk jarum (needle seat). Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Verifikasi carryover menjadi bagian wajib dalam validasi metode Bab 20.C.</p>
<h4>Kesalahan umum</h4><p>Menjalankan sampel kadar rendah langsung setelah standar pekat tanpa menyelipkan blanko verifikasi.</p>
</details>
</details>

<details><summary><h2>Bab 5: Kimia Partikel Silika dan Rekayasa Kolom HPLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kemurnian silika Tipe A vs Tipe B, ukuran pori dan luas permukaan, teknologi partikel core-shell, rentang pH stabilitas, dan kolom pelindung.</p>
<details><summary><h3>A. Silika Tipe A vs Tipe B dan aktivitas silanol sisa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan karakteristik logam dan keasaman silanol pada silika Tipe A dan silika Tipe B kemurnian tinggi.</p>
<h4>Poin bahasan</h4><ul><li>Silika Tipe A mengandung pengotor logam (Fe, Al) yang mengasamkan gugus silanol</li><li>Silika Tipe B dimurnikan (logam <10 ppm) sehingga menurunkan tailing senyawa basa</li><li>Pengaruh ikatan silanol terisolasi terhadap adsorpsi kation amina</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi silanol sisa aktif menentukan derajat interaksi sekunder pada kolom silika terikat; semakin rendah kandungan logam dan silanol asam, semakin simetris puncak senyawa basa ($T \to 1{,}0$).</p>
<h4>Rumus &amp; prosedur</h4><p>Kapasitas silanol terukur $N_{\mathrm{SiOH}} = \rho_{\mathrm{SiOH}} \cdot S_{\mathrm{BET}}$ ($\mu\mathrm{mol/g}$, dengan kerapatan total khas $\approx 8\,\mu\mathrm{mol/m^2}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Silika Tipe B memiliki luas permukaan $S_{\mathrm{BET}} = 300\,\mathrm{m^2/g}$ dan kerapatan silanol awal $8{,}0\,\mu\mathrm{mol/m^2}$, sehingga kapasitas totalnya $2400\,\mu\mathrm{mol/g}$. Setelah derivatisasi C18 sebesar $3{,}5\,\mu\mathrm{mol/m^2}$, sisa silanol tak terikat adalah $4{,}5\,\mu\mathrm{mol/m^2}$ ($1350\,\mu\mathrm{mol/g}$). Latihan: Hitung sisa silanol bila ligan terikat mencapai $4{,}0\,\mu\mathrm{mol/m^2}$ pada $S_{\mathrm{BET}} = 200\,\mathrm{m^2/g}$.</p>
<h4>Batas Cakupan</h4><p>Kolom silika Tipe A lama hanya sesuai bila metode farmakope resmi mensyaratkan kesetaraan kolom spesifik. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Silanol sisa ini dijinakkan melalui teknik endcapping pada Bab 5.B.</p>
<h4>Kesalahan umum</h4><p>Mengganti kolom Tipe B dengan Tipe A tanpa menguji ulang tailing analit amina basa.</p>
</details>
<details><summary><h3>B. Reaksi silanisasi, kerapatan ligan, dan endcapping</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan proses penambatan ligan alkil silana dan menghitung persen karbon (carbon load) fasa diam.</p>
<h4>Poin bahasan</h4><ul><li>Perbandingan silana monofungsional (reproduksibel) vs trifungsional (stabil terhadap asam)</li><li>Teknik endcapping dengan trimetilklorosilana (TMS) untuk menutup silanol terakses</li><li>Hubungan persen karbon (%C) terhadap retensi hidrofobik analit nonpolar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kerapatan ikatan ligan ($\alpha_{\mathrm{lig}}$, $\mu\mathrm{mol/m^2}$) dihitung dari persen karbon terukur ($\%C$), luas permukaan ($S_{\mathrm{BET}} > 0$), dan massa molar karbon ligan ($M_C$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\alpha_{\mathrm{lig}} = \frac{10^6 \cdot (\%C)}{S_{\mathrm{BET}} \cdot [100\,M_C - (\%C)\,M_{\mathrm{lig}}]}$ ($S_{\mathrm{BET}} > 0$), dengan $M_C = 12{,}01 \times n_C$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika kolom C18 berpori memiliki $\%C = 15\%$, luas permukaan $S_{\mathrm{BET}} = 300\,\mathrm{m^2/g}$, dan berat molekul bagian karbon $M_C = 216{,}2\,\mathrm{g/mol}$ ($n_C = 18$) dengan $M_{\mathrm{lig}} = 283\,\mathrm{g/mol}$, maka penyebut $300 \times (21620 - 4245) = 5{,}21 \times 10^6$ dan $\alpha_{\mathrm{lig}} = 15 \times 10^6 / 5{,}21 \times 10^6 = 2{,}88\,\mu\mathrm{mol/m^2}$. Latihan: Jelaskan dampak kenaikan $\%C$ dari $10\%$ ke $18\%$ terhadap faktor retensi $k$.</p>
<h4>Batas Cakupan</h4><p>Endcapping tidak dapat menutup $100\%$ silanol karena halangan sterik molekul silana. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Sifat retensi hidrofobik kolom C18 diulas lengkap pada Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menganggap dua kolom C18 dari pabrikan berbeda dengan %C sama selalu memiliki selektivitas identik.</p>
</details>
<details><summary><h3>C. Ukuran pori, luas permukaan, dan partikel core-shell</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih ukuran pori silika (80–300 Å) berdasarkan ukuran molekul analit dan membandingkan partikel berpori penuh vs core-shell.</p>
<h4>Poin bahasan</h4><ul><li>Pori 80–120 Å optimal bagi molekul kecil (<1500 Da) seperti obat dan vitamin</li><li>Pori lebar 300 Å diperlukan bagi peptida dan protein agar difusi tak terhalang</li><li>Partikel core-shell (inti padat) memangkas lintasan difusi dan menaikkan efisiensi pelat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio volume berpori aktif ($f_p$) pada partikel core-shell berjari-jari total $R$ dan inti padat $R_c$ menentukan kapasitas beban sampel relatif dibanding partikel berpori penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>$f_p = 1 - \left(\frac{R_c}{R}\right)^3$ ($R > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Partikel core-shell berdiameter total $5{,}0\,\mu\mathrm{m}$ ($R = 2{,}5\,\mu\mathrm{m}$) memiliki inti padat $R_c = 1{,}75\,\mu\mathrm{m}$ (ketebalan kulit $0{,}75\,\mu\mathrm{m}$). Maka $f_p = 1 - (1{,}75/2{,}5)^3 = 1 - 0{,}343 = 0{,}657$ ($65{,}7\%$ volume tetap berpori). Latihan: Hitung $f_p$ bila $R_c / R = 0{,}60$.</p>
<h4>Batas Cakupan</h4><p>Kolom core-shell memiliki kapasitas beban massa sedikit lebih rendah sehingga rawan fronting pada injeksi pekat. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Kelebihan difusi kulit tipis pada partikel core-shell menurunkan suku $C$ van Deemter Bab 2.A.</p>
<h4>Kesalahan umum</h4><p>Memakai kolom berpori sempit 100 Å untuk memisahkan protein besar sehingga puncak melebar ekstrem.</p>
</details>
<details><summary><h3>D. Stabilitas pH dan suhu kolom berbasis silika vs hibrida</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih rentang pH kerja aman untuk kolom silika konvensional, terproteksi sterik, dan hibrida organik-anorganik.</p>
<h4>Poin bahasan</h4><ul><li>Batas pH standar silika terikat berada pada kisaran pH 2 hingga 8</li><li>Hidrolisis ikatan siloksan di pH rendah (<2) dan pelarutan matriks silika di pH tinggi (>8)</li><li>Penggunaan kolom silika-etilen hibrida (BEH) atau polimer untuk aplikasi pH 10–12</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju degradasi kimia kolom silika meningkat eksponensial pada pH ekstrem dan suhu tinggi; masa pakai kolom dapat dimodelkan lewat faktor percepatan suhu Arrhenius.</p>
<h4>Rumus &amp; prosedur</h4><p>$\frac{k_2}{k_1} = \exp\left[-\frac{E_a}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)\right]$ ($T_1, T_2 > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika reaksi hidrolisis ikatan silana memiliki $E_a = 60\,\mathrm{kJ/mol}$, menaikkan suhu kolom dari $25^\circ\mathrm{C}$ ($298\,\mathrm{K}$) ke $55^\circ\mathrm{C}$ ($328\,\mathrm{K}$) mempercepat laju degradasi sebesar $\exp[-(60000/8{,}314)(1/328 - 1/298)] = \exp(2{,}21) = 9{,}1\times$. Latihan: Hitung faktor percepatan bila suhu dinaikkan dari $30^\circ\mathrm{C}$ ke $45^\circ\mathrm{C}$ ($E_a = 50\,\mathrm{kJ/mol}$).</p>
<h4>Batas Cakupan</h4><p>Pada pH basa kuat dengan kolom silika biasa, kolaps unggun dapat terjadi dalam hitungan jam. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Batas pH ini wajib dipatuhi saat merancang dapar RP-HPLC pada Bab 7.A.</p>
<h4>Kesalahan umum</h4><p>Mengoperasikan kolom C18 silika murni pada dapar amonia pH 10,5 di suhu $60^\circ\mathrm{C}$.</p>
</details>
<details><summary><h3>E. Kolom pelindung (guard column) dan filter in-line</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih kolom pelindung yang cocok untuk menahan partikulat dan senyawa teradsorpsi kuat tanpa merusak resolusi.</p>
<h4>Poin bahasan</h4><ul><li>Pemasangan kolom pelindung berisi fasa diam identik di hulu kolom analitik</li><li>Penggunaan filter frit 0,5 um atau 2 um guna menangkap partikel mikro sampel</li><li>Kriteria penggantian guard column saat tekanan balik naik 20–30% atau efisiensi turun</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi penambahan panjang dan tekanan akibat kolom pelindung ($\%\Delta P_g$) adalah rasio panjang guard ($L_g$) terhadap panjang kolom analitik ($L_a > 0$) untuk ukuran partikel identik.</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\Delta P_g = \frac{L_g}{L_a} \times 100\%$ ($L_a > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memasang guard column sepanjang $L_g = 10\,\mathrm{mm}$ di depan kolom analitik $L_a = 150\,\mathrm{mm}$ menambah tekanan balik sebesar $(10/150) \times 100\% = 6{,}7\%$ (hampir tak terasa). Latihan: Hitung persentase kenaikan tekanan jika guard $20\,\mathrm{mm}$ dipasang pada kolom pendek $50\,\mathrm{mm}$.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai guard column dengan volume mati berlebih pada kolom analitik berdiameter sempit. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Pemasangan guard column memperlambat penyumbatan frit yang dibahas pada Bab 21.B.</p>
<h4>Kesalahan umum</h4><p>Menunggu hingga kolom analitik rusak parah baru mengganti cartridge guard column yang sudah jenuh.</p>
</details>
</details>

<details><summary><h2>Bab 6: Kromatografi Fasa Terbalik (RP-HPLC) dan Kolom C18</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mekanisme retensi solvofobik, perbandingan ligan C18/C8/fenil/polar-embedded, karakterisasi selektivitas kolom, dan batas kolaps fasa berair.</p>
<details><summary><h3>A. Mekanisme retensi solvofobik dan urutan elusi polaritas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi urutan elusi relatif senyawa organik pada kolom RP-HPLC berdasarkan lipofilisitasnya ($\log P$).</p>
<h4>Poin bahasan</h4><ul><li>Fasa diam nonpolar (C18) berpasangan dengan fase gerak polar (air + asetonitril/metanol)</li><li>Molekul paling polar terelusi paling awal; molekul paling hidrofobik terelusi paling akhir</li><li>Korelasi linear antara $\log k$ dan koefisien partisi oktanol-air ($\log P$)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam RP-HPLC, faktor retensi ($k$) meningkat secara eksponensial terhadap hidrofobisitas analit, sehingga hubungan empiris $\log k = a \cdot \log P + b$ berlaku dalam deret homolog.</p>
<h4>Rumus &amp; prosedur</h4><p>$\log\left(\frac{k_2}{k_1}\right) = a\,(\log P_2 - \log P_1)$ (pada komposisi fase gerak konstan).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika kemiringan hidrofobik $a = 0{,}50$, senyawa A ($\log P = 1{,}2$) memiliki $k_1 = 2{,}0$, dan senyawa B ($\log P = 2{,}2$), maka $\log(k_2 / 2{,}0) = 0{,}50(1{,}0) = 0{,}50$, sehingga $k_2 = 2{,}0 \times 10^{0{,}50} = 6{,}32$. Latihan: Hitung $k_2$ bila $\log P_2 = 1{,}8$ dan $k_1 = 2{,}0$ ($\log P_1 = 1{,}2, a = 0{,}50$).</p>
<h4>Batas Cakupan</h4><p>Untuk analit asam atau basa lemah, gunakan $\log D$ pada pH kerja alih-alih $\log P$. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Pengaturan $\log D$ melalui pH dapar diuraikan terinci pada Bab 7.A.</p>
<h4>Kesalahan umum</h4><p>Memprediksi urutan elusi senyawa amina terprotonasi hanya berdasarkan nilai $\log P$ bentuk netralnya.</p>
</details>
<details><summary><h3>B. Perbandingan fasa diam C18, C8, C4, fenil, dan siano</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih panjang rantai atau gugus fungsional ligan RP-HPLC yang tepat untuk kelas analit berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Kolom C18 (ODS) sebagai standar serbaguna dengan retensi hidrofobik terkuat</li><li>Kolom C8 untuk mempercepat elusi analit sangat lipofilik dan mengurangi waktu lari</li><li>Kolom fenil/bifenil untuk memanfaatkan interaksi $\pi\text{–}\pi$ terhadap cincin aromatik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio retensi hidrofobik ($\mathrm{HR}$) membandingkan faktor retensi senyawa penanda nonpolar (misalnya etilbenzena) pada kolom uji terhadap kolom referensi C18.</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{HR} = \frac{k_{\mathrm{kolom}}}{k_{\mathrm{C18}}}$ ($k_{\mathrm{C18}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Etilbenzena memberi $k = 8{,}0$ pada C18 dan $k = 4{,}8$ pada C8, sehingga $\mathrm{HR} = 4{,}8 / 8{,}0 = 0{,}60$ (waktu elusi $40\%$ lebih cepat). Latihan: Jika suatu senyawa memiliki $k = 12{,}0$ pada C18, perkirakan $k$ pada kolom dengan $\mathrm{HR} = 0{,}45$.</p>
<h4>Batas Cakupan</h4><p>Kolom C4 kurang stabil pada pH rendah karena lebih mudah mengalami hidrolisis. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Pemilihan kolom alternatif menjadi langkah penting dalam skrining selektivitas Bab 16.B.</p>
<h4>Kesalahan umum</h4><p>Memakai kolom C18 panjang hanya untuk menganalisis molekul polar sangat kecil yang selalu keluar di $t_0$.</p>
</details>
<details><summary><h3>C. Kolom polar-embedded (EPG) dan pencegahan phase collapse</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan fenomena deweting/phase collapse pada fase gerak 100% air dan solusinya dengan kolom C18-AQ/EPG.</p>
<h4>Poin bahasan</h4><ul><li>Pada fase gerak sangat berair (<5% organik), rantai C18 konvensional merebah saling menempel</li><li>Gejala phase collapse: retensi turun drastis secara tiba-tiba dan tak pulih tanpa bilas organik</li><li>Penyisipan gugus polar (amida, karbamat) menjaga rantai C18 tetap terbasahi air 100%</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambang basah minimum organik ($\phi_{\min}$) adalah fraksi pelarut organik terendah yang masih menjaga pori silika terisi penuh fase gerak tanpa pengusiran air ($0 \le \phi_{\min} \le 1$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\phi_{\mathrm{kerja}} \ge \phi_{\min}$ (kolom C18 klasik umumnya $\phi_{\min} \approx 0{,}05$; kolom AQ/EPG $\phi_{\min} = 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Metode vitamin larut air membutuhkan gradien dimulai dari $0\%$ asetonitril. Kolom C18 klasik ($\phi_{\min} = 0{,}05$) berisiko kolaps, sehingga wajib beralih ke kolom C18-AQ ($\phi_{\min} = 0$) atau memulai pada $5\%$ metanol. Latihan: Tentukan apakah kolom C18 klasik aman dijalankan pada $2\%$ ACN isokratik.</p>
<h4>Batas Cakupan</h4><p>Kolom tersemat gugus polar memiliki selektivitas berbeda sehingga tidak bisa langsung menggantikan C18 standar. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Kolom C18-AQ banyak digunakan pada analisis vitamin larut air Bab 18.A.</p>
<h4>Kesalahan umum</h4><p>Mengira penurunan retensi setelah istirahat di air 100% sebagai kerusakan permanen padahal dapat dipulihkan dengan bilas 80% ACN.</p>
</details>
<details><summary><h3>D. Model pengurangan hidrofobik (HSM) dan perbandingan kolom setara</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kesetaraan selektivitas dua kolom C18 memakai jarak parameter $F_s$ dari model HSM.</p>
<h4>Poin bahasan</h4><ul><li>Lima parameter kolom: hidrofobisitas ($H$), halangan sterik ($S^*$), donor ikatan H ($A$), akseptor ($B$), dan tukar kation ($C$)</li><li>Penggunaan jarak Euclidean terbobot ($F_s$) untuk mencari kolom pengganti identik atau ortogonal</li><li>Standar industri: $F_s < 3$ berarti kolom sangat mirip (pengganti setara)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak selektivitas kolom ($F_s$) adalah jarak Euclidean dari selisih lima parameter karakteristik HSM ($H, S^*, A, B, C$) antara kolom 1 dan kolom 2.</p>
<h4>Rumus &amp; prosedur</h4><p>$F_s = \sqrt{[12{,}5(H_2-H_1)]^2 + [100(S_2^*-S_1^*)]^2 + [30(A_2-A_1)]^2 + [143(B_2-B_1)]^2 + [83(C_2-C_1)]^2}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua kolom C18 hanya berbeda pada $\Delta H = 0{,}08$ dan $\Delta S^* = 0{,}015$ (lainnya nol). Maka $F_s = \sqrt{(12{,}5 \times 0{,}08)^2 + (100 \times 0{,}015)^2} = \sqrt{1{,}0^2 + 1{,}5^2} = 1{,}80 < 3$ (setara). Latihan: Hitung $F_s$ bila hanya $\Delta H = 0{,}24$ dan $\Delta B = 0{,}02$.</p>
<h4>Batas Cakupan</h4><p>Nilai $F_s$ paling akurat pada rentang pH 2,8 dan fase gerak asetonitril-air standar. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Konsep kesetaraan kolom mendukung transfer metode farmasi Bab 20.E.</p>
<h4>Kesalahan umum</h4><p>Memilih kolom pengganti berdasarkan kesamaan nama dagang L1 USP tanpa memeriksa nilai $F_s$.</p>
</details>
<details><summary><h3>E. Persamaan linear solvent strength (LSS) pada elusi isokratik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi faktor retensi ($k$) dari perubahan fraksi volume pelarut organik ($\phi$) memakai model LSS.</p>
<h4>Poin bahasan</h4><ul><li>Penurunan logaritma faktor retensi secara linier saat fraksi organik naik</li><li>Parameter $S$ bernilai sekitar 3–5 bagi molekul kecil dan >20 bagi protein besar</li><li>Aturan praktis: kenaikan 10% pelarut organik memangkas faktor retensi sekitar 2–3 kali</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model kekuatan pelarut linier (LSS) mengaitkan $\log k$ dengan fraksi volume pelarut kuat organik ($\phi$) melalui retensi ekstrapolasi air murni ($k_w$) dan kemiringan $S$.</p>
<h4>Rumus &amp; prosedur</h4><p>$\log k = \log k_w - S\phi$ ($0 \le \phi \le 1$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Analit obat dengan $\log k_w = 2{,}60$ dan $S = 4{,}0$ dijalankan pada $\phi = 0{,}45$ (45% ACN). Maka $\log k = 2{,}60 - 4{,}0(0{,}45) = 0{,}80$, sehingga $k = 10^{0{,}80} = 6{,}31$. Latihan: Hitung $\phi$ yang dibutuhkan agar $k = 4{,}0$ ($\log k = 0{,}60$).</p>
<h4>Batas Cakupan</h4><p>Di luar rentang $\phi = 0{,}15\text{–}0{,}85$, kurva $\log k$ vs $\phi$ mulai sedikit melengkung. Sumber: Snyder dkk. (1997).</p>
<h4>Keterkaitan</h4><p>Model LSS diperluas untuk menghitung faktor retensi gradien pada Bab 7.C.</p>
<h4>Kesalahan umum</h4><p>Mengekstrapolasi langsung $\log k$ pada $0\%$ organik dari dua titik data sempit pada $60\%$ dan $65\%$ organik.</p>
</details>
<details><summary><h3>F. Efek suhu kolom terhadap retensi dan viskositas RP-HPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung entalpi transfer ($\Delta H^\circ$) dari plot van 't Hoff dan mengelola suhu termostat kolom.</p>
<h4>Poin bahasan</h4><ul><li>Pada RP-HPLC, kenaikan suhu umumnya menurunkan retensi ($k$ mengecil sekitar 1–3% per C)</li><li>Penggunaan kompartemen oven kolom untuk menjamin keterulangan waktu retensi harian</li><li>Perubahan selektivitas akibat perbedaan $\Delta H^\circ$ antar-analit</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan van 't Hoff menghubungkan logaritma natural faktor retensi ($\ln k$) terhadap kebalikan suhu absolut ($1/T$) dengan entalpi transfer ($\Delta H^\circ$) dan entropi ($\Delta S^\circ$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\ln k = -\frac{\Delta H^\circ}{R T} + \frac{\Delta S^\circ}{R} + \ln\beta$ ($T > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\Delta H^\circ = -12{,}0\,\mathrm{kJ/mol}$, kenaikan suhu dari $25^\circ\mathrm{C}$ ($298\,\mathrm{K}$) ke $45^\circ\mathrm{C}$ ($318\,\mathrm{K}$) memberi $\ln(k_2/k_1) = (12000/8{,}314)(1/318 - 1/298) = -0{,}305$, sehingga $k_2/k_1 = 0{,}737$ (turun $26{,}3\%$). Latihan: Hitung rasio $k_2/k_1$ jika suhu dinaikkan dari $30^\circ\mathrm{C}$ ke $40^\circ\mathrm{C}$ untuk $\Delta H^\circ = -10\,\mathrm{kJ/mol}$.</p>
<h4>Batas Cakupan</h4><p>Pada sebagian kolom kiral atau protein, suhu tinggi dapat menimbulkan denaturasi atau kehilangan selektivitas. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Kestabilan suhu ruang terhadap viskositas juga melengkapi teori difusi Bab 2.C.</p>
<h4>Kesalahan umum</h4><p>Menjalankan analisis validasi farmasi tanpa oven kolom di ruangan bersuhu AC berubah-ubah.</p>
</details>
</details>

<details><summary><h2>Bab 7: Optimasi Fase Gerak, Dapar pH, dan Elusi Gradien RP-HPLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengendalian ionisasi asam/basa lewat dapar pH, segitiga selektivitas pelarut (ACN/MeOH/THF), parameter gradien ($k^*$), dan re-ekuilibrasi kolom.</p>
<details><summary><h3>A. Pengendalian pH dapar untuk analit asam dan basa lemah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih pH fase gerak yang menstabilkan bentuk netral atau terionisasi analit memakai persamaan Henderson-Hasselbalch.</p>
<h4>Poin bahasan</h4><ul><li>Asam lemah bersifat netral dan paling tertahan pada $\mathrm{pH} \le \mathrm{p}K_a - 2$</li><li>Basa lemah lebih stabil dan sedikit tailing pada pH asam ($\mathrm{pH} \approx 2{,}5\text{–}3{,}0$) atau basa tinggi</li><li>Penggunaan kapasitas dapar minimal 10–25 mM agar pH tidak bergeser akibat sampel</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi molekul asam lemah ($HA$) dalam bentuk tak terionisasi ($\alpha_{HA}$) atau fraksi basa lemah dalam bentuk terprotonasi bergantung pada selisih pH fase gerak dan $\mathrm{p}K_a$.</p>
<h4>Rumus &amp; prosedur</h4><p>$\alpha_{HA} = \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_a}}$ dan $k_{\mathrm{eff}} = \alpha_{HA} k_{HA} + (1 - \alpha_{HA}) k_{A^-}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Asam benzoat ($\mathrm{p}K_a = 4{,}20$) memiliki $k_{HA} = 8{,}0$ dan $k_{A^-} = 0{,}4$. Pada $\mathrm{pH} = 4{,}20$ ($\alpha_{HA} = 0{,}50$), maka $k_{\mathrm{eff}} = 0{,}50(8{,}0) + 0{,}50(0{,}4) = 4{,}20$. Pada $\mathrm{pH} = 2{,}20$, $\alpha_{HA} = 0{,}99$ sehingga $k_{\mathrm{eff}} = 7{,}92$. Latihan: Hitung $k_{\mathrm{eff}}$ pada $\mathrm{pH} = 5{,}20$.</p>
<h4>Batas Cakupan</h4><p>Hindari bekerja tepat di $\mathrm{pH} = \mathrm{p}K_a$ karena fluktuasi $0{,}1$ unit pH menggeser retensi secara drastis. Sumber: Snyder dkk. (1997).</p>
<h4>Keterkaitan</h4><p>Batas pH kolom berbasis silika yang wajib diperhatikan tercantum pada Bab 5.D.</p>
<h4>Kesalahan umum</h4><p>Menganalisis obat asam lemah memakai air murni tanpa dapar sehingga waktu retensi melayang antar-batch.</p>
</details>
<details><summary><h3>B. Segitiga selektivitas pelarut: asetonitril, metanol, dan THF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih pengubah organik (ACN, MeOH, atau THF) berdasarkan sifat dipol, donor/akseptor ikatan H, dan UV cutoff.</p>
<h4>Poin bahasan</h4><ul><li>Asetonitril (ACN): viskositas rendah, UV cutoff rendah (190 nm), akseptor ikatan H kuat</li><li>Metanol (MeOH): lebih murah, donor dan akseptor ikatan H, viskositas campuran air lebih tinggi</li><li>Tetrahidrofuran (THF): daya elusi kuat namun UV cutoff tinggi (212 nm) dan rawan membentuk peroksida</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesetaraan kekuatan elusi isokratik ($\phi_{\mathrm{MeOH}}$ vs $\phi_{\mathrm{ACN}}$) menunjukkan bahwa metanol lebih lemah dari asetonitril sehingga membutuhkan persentase organik lebih besar untuk nilai $k$ setara.</p>
<h4>Rumus &amp; prosedur</h4><p>Pendekatan empiris RP-HPLC: $\phi_{\mathrm{ACN}} \approx 0{,}80\,\phi_{\mathrm{MeOH}}$ (untuk $k$ serupa pada analit netral).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu pemisahan menghasilkan $k = 5{,}0$ pada $50\%$ metanol ($\phi_{\mathrm{MeOH}} = 0{,}50$), maka estimasi komposisi asetonitril awal yang setara adalah $\phi_{\mathrm{ACN}} \approx 0{,}80 \times 0{,}50 = 0{,}40$ ($40\%$ ACN). Latihan: Perkirakan persen MeOH yang setara dengan $32\%$ ACN.</p>
<h4>Batas Cakupan</h4><p>Pergantian MeOH ke ACN juga sering mengubah urutan elusi puncak akibat beda sifat ikatan hidrogen. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Batas UV cutoff pelarut wajib diperiksa bersama panjang gelombang detektor Bab 12.A.</p>
<h4>Kesalahan umum</h4><p>Mengganti asetonitril dengan metanol pada persentase sama lalu heran seluruh puncak keluar jauh lebih lambat.</p>
</details>
<details><summary><h3>C. Faktor retensi gradien (k*) dan optimasi kemiringan gradien</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor retensi gradien rata-rata ($k^*$) guna menyetel waktu gradien optimal ($t_G$).</p>
<h4>Poin bahasan</h4><ul><li>Definisi $k^*$ sebagai analog faktor retensi isotermal di tengah perjalanan elusi gradien</li><li>Rentang ideal $k^*$ berada di antara 3 hingga 10 untuk keseimbangan resolusi dan kecepatan</li><li>Pengaturan $t_G$ proporsional terhadap $t_0$ dan rentang organik ($\Delta\phi$)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor retensi gradien rata-rata ($k^*$) adalah fungsi waktu gradien ($t_G$), laju alir ($Q$), perubahan fraksi organik ($\Delta\phi$), volume mati kolom ($V_M > 0$), dan kemiringan $S$ ($\Delta\phi, S > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$k^* = \frac{t_G \cdot Q}{1{,}15 \cdot V_M \cdot \Delta\phi \cdot S}$ ($V_M, \Delta\phi, S > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom memiliki $V_M = 1{,}50\,\mathrm{mL}$, $Q = 1{,}00\,\mathrm{mL/menit}$, gradien $10\text{–}90\%$ ACN ($\Delta\phi = 0{,}80$) selama $t_G = 20{,}0$ menit, dan $S = 4{,}0$. Maka $k^* = (20{,}0 \times 1{,}00) / (1{,}15 \times 1{,}50 \times 0{,}80 \times 4{,}0) = 20{,}0 / 5{,}52 = 3{,}62$ (ideal). Latihan: Hitung $t_G$ agar $k^* = 5{,}0$ pada kondisi kolom sama.</p>
<h4>Batas Cakupan</h4><p>Pada molekul protein besar ($S \approx 30$), kemiringan gradien wajib dibuat jauh lebih landai. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Kapasitas puncak gradien dari nilai $t_G$ dibahas pada Bab 1.E.</p>
<h4>Kesalahan umum</h4><p>Memperpendek waktu gradien menjadi 5 menit pada kolom $250\,\mathrm{mm}$ sehingga $k^* < 1$ dan puncak menumpuk.</p>
</details>
<details><summary><h3>D. Re-ekuilibrasi kolom pasca-gradien dan waktu siklus injeksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan volume fase gerak awal minimum agar waktu retensi injeksi berikutnya stabil dan berulang.</p>
<h4>Poin bahasan</h4><ul><li>Kebutuhan pembilasan kolom minimal 5–10 volume kolom ($V_M$) setelah selesai gradien</li><li>Penambahan volume jeda instrumen ($V_D$) ke dalam total waktu re-ekuilibrasi</li><li>Gejala re-ekuilibrasi kurang: puncak awal terus bergeser lebih cepat antar-injeksi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu re-ekuilibrasi minimum ($t_{\mathrm{eq}}$) adalah perbandingan jumlah volume bilas kolom ($n_{\mathrm{CV}} V_M$) ditambah volume jeda instrumen ($V_D$) terhadap laju alir pompa ($Q > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$t_{\mathrm{eq}} = \frac{n_{\mathrm{CV}} V_M + V_D}{Q}$ ($Q > 0$, lazimnya $n_{\mathrm{CV}} = 5\text{–}10$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom $V_M = 1{,}20\,\mathrm{mL}$ pada instrumen ber-$V_D = 1{,}00\,\mathrm{mL}$ dengan $Q = 1{,}00\,\mathrm{mL/menit}$ memerlukan $n_{\mathrm{CV}} = 5$ kali volume kolom, sehingga $t_{\mathrm{eq}} = (5 \times 1{,}20 + 1{,}00) / 1{,}00 = 7{,}00$ menit. Latihan: Hitung $t_{\mathrm{eq}}$ jika digunakan $n_{\mathrm{CV}} = 8$ pada $Q = 1{,}50\,\mathrm{mL/menit}$.</p>
<h4>Batas Cakupan</h4><p>Kolom penukar ion dan pasangan ion memerlukan waktu re-ekuilibrasi jauh lebih lama (15–30 CV). Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Waktu jeda instrumen ($V_D$) diukur sesuai prosedur Bab 3.D.</p>
<h4>Kesalahan umum</h4><p>Menetapkan re-ekuilibrasi hanya 1 menit setelah gradien pada pompa kuaterner bervolume jeda besar.</p>
</details>
<details><summary><h3>E. Pergeseran garis dasar gradien UV dan pemilihan dapar transparan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menekan kemiringan garis dasar gradien akibat perbedaan absorbansi antara kanal A dan kanal B.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan asam format, asam fosfat, atau TFA dengan absorbansi UV rendah di 210–254 nm</li><li>Penambahan sedikit TFA atau asam format dalam kedua kanal (A dan B) untuk menyeimbangkan indeks bias</li><li>Pemeriksaan kemiringan garis dasar memakai injeksi blanko gradien sebelum sampel</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kenaikan garis dasar UV ($\Delta A_{\mathrm{grad}}$) selama gradien disebabkan selisih absorbansi pelarut kuat kanal B ($A_B$) terhadap pelarut lemah kanal A ($A_A$) pada panjang gelombang kerja.</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta A_{\mathrm{grad}} = (A_B - A_A)\,(\phi_{\mathrm{akhir}} - \phi_{\mathrm{awal}})$ (dalam satuan AU).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada $210\,\mathrm{nm}$, dapar fosfat (A) memiliki $A_A = 0{,}010\,\mathrm{AU}$ dan asetonitril (B) memiliki $A_B = 0{,}035\,\mathrm{AU}$. Gradien dari $10\%$ ke $90\%$ B ($\Delta\phi = 0{,}80$) memberi kenaikan dasar $\Delta A_{\mathrm{grad}} = (0{,}035 - 0{,}010) \times 0{,}80 = 0{,}020\,\mathrm{AU}$ ($20\,\mathrm{mAU}$). Latihan: Hitung $\Delta A_{\mathrm{grad}}$ jika $A_B$ ditekan ke $0{,}015\,\mathrm{AU}$ melalui penyeimbangan aditif.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai asam asetat atau aseton untuk deteksi di bawah $230\,\mathrm{nm}$. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Pemilihan panjang gelombang UV cutoff dibahas lebih rinci pada Bab 12.A.</p>
<h4>Kesalahan umum</h4><p>Menambahkan TFA hanya pada kanal A sehingga garis dasar turun curam di sepanjang gradien.</p>
</details>
</details>

<details><summary><h2>Bab 8: Kromatografi Fase Normal (NP-HPLC) dan Kolom Silika Polar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mekanisme adsorpsi permukaan silika murni, deret eluotropik pelarut nonpolar, kontrol kadar air terlarut, pemisahan isomer posisi, serta fasa terikat polar (siano, diol, amino).</p>
<details><summary><h3>A. Mekanisme adsorpsi polar pada permukaan silika murni</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi urutan elusi senyawa pada NP-HPLC berdasarkan polaritas gugus fungsi dan kompetisi adsorpsi.</p>
<h4>Poin bahasan</h4><ul><li>Fasa diam polar (silika tak termodifikasi atau alumina) dengan fase gerak nonpolar (heksana)</li><li>Urutan elusi terbalik dari RP-HPLC: senyawa nonpolar keluar cepat, senyawa polar tertahan kuat</li><li>Energi adsorpsi dipengaruhi gugus fungsional (alkana < eter < keton < alkohol < asam)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam model Snyder untuk NP-HPLC, kekuatan pelarut adsorpsi ($\varepsilon^\circ$) menyatakan energi adsorpsi per satuan luas permukaan silika relatif terhadap pentana ($\varepsilon^\circ = 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\log\left(\frac{k_2}{k_1}\right) = \alpha' A_s (\varepsilon_1^\circ - \varepsilon_2^\circ)$ (untuk aktivitas permukaan $\alpha' > 0$ dan luas adsorpsi molekul $A_s$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada silika aktif ($\alpha' = 1{,}0, A_s = 5{,}0$), mengganti heksana ($\varepsilon_1^\circ = 0{,}01$) menjadi campuran heksana-etil asetat ($\varepsilon_2^\circ = 0{,}21$) memberi $\log(k_2/k_1) = 5{,}0(0{,}01 - 0{,}21) = -1{,}0$, sehingga $k$ turun $10\times$ (dari $20$ menjadi $2{,}0$). Latihan: Hitung rasio $k_2/k_1$ bila $\varepsilon_2^\circ$ naik dari $0{,}10$ ke $0{,}20$ pada $\alpha' A_s = 4{,}0$.</p>
<h4>Batas Cakupan</h4><p>Sampel berair atau garam anorganik sangat polar tak boleh disuntikkan ke kolom silika murni NP-HPLC. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Perbedaan polaritas ini melengkapi mekanisme solvofobik RP-HPLC pada Bab 6.A.</p>
<h4>Kesalahan umum</h4><p>Menganggap pelarut metanol atau air dapat dipakai sebagai fase gerak utama pada kolom silika NP-HPLC klasik.</p>
</details>
<details><summary><h3>B. Deret eluotropik pelarut dan optimasi biner NP-HPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih kombinasi pelarut dasar (heksana/heptana) dan pengubah polar (etil asetat/IPA/DCM) sesuai nilai $\varepsilon^\circ$.</p>
<h4>Poin bahasan</h4><ul><li>Pelarut dasar nonpolar: heksana atau heptana (lebih aman dari toksisitas n-heksana)</li><li>Pengubah polar sedang: etil asetat, tert-butil metil eter (MTBE), dan diklorometana</li><li>Pengubah polar kuat: isopropanol (IPA) untuk mengelusi analit berikatan hidrogen kuat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi pengubah polar biner ($x_B$) dalam pelarut nonpolar ditentukan dari target kekuatan pelarut adsorpsi ($\varepsilon^\circ_{AB}$) yang bersifat non-linier terhadap komposisi volume.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pendekatan elusi NP: peningkatan kecil IPA ($0{,}5\text{–}2\%$) menghasilkan penurunan tajam $k$ dibanding menaikkan $20\%$ etil asetat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika campuran heksana:etil asetat (80:20) memberi $k = 18$ untuk tokoferol, menaikkan fraksi etil asetat menjadi (60:40) menurunkan $k$ sekitar $3\times$ menjadi $6{,}0$ (masuk rentang ideal 2–10). Latihan: Tentukan pengubah mana yang sebaiknya ditambahkan dalam jumlah $1\%$ untuk mempercepat elusi sterol yang terlalu tertahan di $k > 30$.</p>
<h4>Batas Cakupan</h4><p>Diklorometana dan etil asetat menyerap kuat pada UV di bawah $230\text{–}256\,\mathrm{nm}$. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Keterbatasan UV cutoff pelarut NP-HPLC dibahas pada detektor UV-Vis Bab 12.A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan etil asetat pada panjang gelombang deteksi $210\,\mathrm{nm}$ sehingga sinyal analit tertutup serapan pelarut.</p>
</details>
<details><summary><h3>C. Kontrol kadar air terlarut dan deaktivasi permukaan silika</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengendalikan reprodusibilitas waktu retensi NP-HPLC melalui penstabilan kadar air pada kisaran jenuh 50%.</p>
<h4>Poin bahasan</h4><ul><li>Jejak air (10–100 ppm) bersaing kuat menduduki gugus silanol aktif pada silika murni</li><li>Perubahan kelembapan udara laboratorium menyebabkan drift waktu retensi ekstrem</li><li>Penambahan $0{,}5\text{–}1{,}0\%$ isopropanol atau pelarut setengah-jenuh air sebagai penstabil</li></ul>
<h4>Definisi &amp; notasi</h4><p>Derajat penutupan permukaan air ($\theta_w$) menunjukkan fraksi situs silanol aktif yang terdeaktivasi oleh molekul air terlarut ($C_w > 0$) mengikuti isoterm Langmuir.</p>
<h4>Rumus &amp; prosedur</h4><p>$\theta_w = \frac{K_w C_w}{1 + K_w C_w}$ ($C_w \ge 0, K_w > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bila $K_w = 0{,}05\,\mathrm{ppm}^{-1}$, perubahan kadar air dari $C_w = 10\,\mathrm{ppm}$ ($\theta_w = 0{,}33$) ke $C_w = 40\,\mathrm{ppm}$ ($\theta_w = 0{,}67$) menggandakan penutupan silanol dan memangkas $k$ secara tajam. Latihan: Hitung $\theta_w$ pada $C_w = 100\,\mathrm{ppm}$ dan bandingkan dengan $C_w = 80\,\mathrm{ppm}$.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai saringan molekuler untuk mengeringkan total pelarut NP kecuali seluruh sistem tertutup gas nitrogen kering. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Ketidakstabilan kadar air menjadi penyebab utama pergeseran retensi NP pada Bab 21.C.</p>
<h4>Kesalahan umum</h4><p>Membuka botol heksana kering berulang kali di ruangan lembap tanpa menutup rapat atau menstabilkan dengan IPA.</p>
</details>
<details><summary><h3>D. Kolom fasa terikat polar: siano (CN), diol, dan amino (NH2)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih kolom fasa terikat polar sebagai alternatif silika murni untuk mempercepat re-ekuilibrasi gradien NP-HPLC.</p>
<h4>Poin bahasan</h4><ul><li>Kolom siano (CN) dan diol lebih cepat mencapai kesetimbangan dibanding silika tak termodifikasi</li><li>Kolom amino (NH2) efektif untuk analisis gula sederhana dan senyawa karbonil</li><li>Ketahanan lebih baik terhadap variasi jejak air dibanding silika murni</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio waktu ekuilibrasi gradien ($r_{\mathrm{eq}}$) membandingkan volume kolom pembilasan yang dibutuhkan kolom fasa terikat polar ($V_{\mathrm{CN}}$) terhadap silika murni ($V_{\mathrm{Si}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$r_{\mathrm{eq}} = \frac{V_{\mathrm{CN}}}{V_{\mathrm{Si}}}$ ($V_{\mathrm{Si}} > 0$); umumnya bernilai $0{,}2\text{–}0{,}4$ (2–5 kali lebih cepat).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika silika murni memerlukan $40\,\mathrm{mL}$ fase gerak awal untuk re-ekuilibrasi pasca-gradien, kolom diol atau siano ($r_{\mathrm{eq}} = 0{,}25$) hanya membutuhkan $0{,}25 \times 40 = 10\,\mathrm{mL}$. Latihan: Hitung waktu re-ekuilibrasi pada $Q = 1{,}0\,\mathrm{mL/menit}$ bila $V_{\mathrm{Si}} = 30\,\mathrm{mL}$ dan $r_{\mathrm{eq}} = 0{,}30$.</p>
<h4>Batas Cakupan</h4><p>Kolom amino ($\mathrm{NH_2}$) mudah bereaksi membentuk basa Schiff dengan gula pereduksi pada suhu tinggi. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Kolom silika dan diol kerap dipakai pada analisis vitamin larut lemak (tokoferol) Bab 18.C.</p>
<h4>Kesalahan umum</h4><p>Memilih kolom silika murni untuk metode gradien cepat dengan siklus injeksi singkat.</p>
</details>
<details><summary><h3>E. Pemisahan isomer geometri dan regioisomer dengan NP-HPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan kekakuan permukaan silika untuk memisahkan isomer cis/trans dan orto/meta/para.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan orientasi sterik gugus polar menentukan kuat ikatan terhadap silanol permukaan</li><li>Keunggulan NP-HPLC dibanding RP-HPLC pada isomer tokoferol ($\alpha, \beta, \gamma, \delta$) dan steroid</li><li>Pemilihan pelarut sampel identik dengan fase gerak untuk mencegah fronting puncak</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor pemisahan isomer ($\alpha_{\mathrm{iso}}$) diukur dari rasio faktor retensi isomer yang kedua gugus polarnya lebih mudah berinteraksi dengan silanol ($k_{\mathrm{trans/para}}$) terhadap isomer terhalang sterik.</p>
<h4>Rumus &amp; prosedur</h4><p>$\alpha_{\mathrm{iso}} = \frac{k_2}{k_1}$ ($k_1 > 0$, mengikuti definisi Bab 1.B).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada kolom silika, $\beta$-tokoferol memberi $k_1 = 4{,}20$ dan $\gamma$-tokoferol memberi $k_2 = 5{,}04$ (terpisah jelas dengan $\alpha = 1{,}20$), padahal keduanya kerap ko-elusi di kolom C18. Latihan: Tentukan jumlah pelat minimum $N$ untuk mencapai $R_s = 1{,}5$ pada $\alpha = 1{,}20$ dan $k_2 = 5{,}04$.</p>
<h4>Batas Cakupan</h4><p>Periksa kelarutan sampel obat polar di dalam fase gerak nonpolar sebelum injeksi. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Penerapan langsung pemisahan isomer tokoferol dibahas pada Bab 18.C.</p>
<h4>Kesalahan umum</h4><p>Melarutkan sampel vitamin E dalam metanol murni lalu menyuntikkannya ke kolom silika heksana-IPA.</p>
</details>
</details>

<details><summary><h2>Bab 9: Kromatografi Pertukaran Ion (IEC) dan Elusi Garam</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas resin penukar kation dan anion, keseimbangan pH muatan, pengaruh kekuatan ionik elusi garam, dan aplikasi pada biomolekul serta asam organik.</p>
<details><summary><h3>A. Penukar kation kuat/lemah (SCX/WCX) dan anion kuat/lemah (SAX/WAX)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih jenis gugus penukar ion berdasarkan rentang pH stabilitas muatan fasa diam.</p>
<h4>Poin bahasan</h4><ul><li>SCX (sulfonat, $-\mathrm{SO_3^-}$) dan SAX (amonium kuaterner, $-\mathrm{NR_3^+}$) bermuatan penuh di hampir semua pH</li><li>WCX (karboksilat, $-\mathrm{COO^-}$) dan WAX (amina tersier) berubah muatan terhadap pH</li><li>Pemilihan matriks polimer (PS-DVB) untuk ketahanan ekstrem pada pH 1–13</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas tukar ion ($Q_{\mathrm{IEC}}$, $\mathrm{meq/mL}$ atau $\mathrm{mmol/g}$) adalah jumlah total muatan tetap yang tersedia pada kolom untuk mengikat ion lawan secara reversibel.</p>
<h4>Rumus &amp; prosedur</h4><p>Beban massa sampel aman $m_{\mathrm{maks}} \le 0{,}05 \cdot Q_{\mathrm{IEC}} \cdot V_{\mathrm{kol}}$ (umumnya $\le 5\%$ kapasitas kolom analitik).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom SCX bervolume $V_{\mathrm{kol}} = 2{,}0\,\mathrm{mL}$ memiliki kapasitas $Q_{\mathrm{IEC}} = 0{,}10\,\mathrm{mmol/mL}$, sehingga kapasitas totalnya $0{,}20\,\mathrm{mmol}$ ($200\,\mu\mathrm{mol}$). Beban injeksi aman maksimum adalah $0{,}05 \times 200 = 10\,\mu\mathrm{mol}$. Latihan: Hitung beban aman maksimum untuk kolom SAX $4{,}0\,\mathrm{mL}$ dengan $Q_{\mathrm{IEC}} = 0{,}05\,\mathrm{mmol/mL}$.</p>
<h4>Batas Cakupan</h4><p>Jangan melampaui batas suhu dan tekanan balik kolom penukar ion berbasis polimer. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Kapasitas pengikatan ini krusial pada analisis asam amino Bab 19.A.</p>
<h4>Kesalahan umum</h4><p>Memakai kolom WAX pada pH 10 untuk menahan anion padahal gugus amina tersiernya sudah netral.</p>
</details>
<details><summary><h3>B. Hubungan pH, titik isoelektrik (pI), dan muatan bersih analit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan pilihan kolom penukar kation atau anion dari selisih antara pH kerja dan titik isoelektrik ($\mathrm{p}I$).</p>
<h4>Poin bahasan</h4><ul><li>Pada $\mathrm{pH} < \mathrm{p}I$, analit amfoter bermuatan positif netto sehingga diikat SCX/WCX</li><li>Pada $\mathrm{pH} > \mathrm{p}I$, analit amfoter bermuatan negatif netto sehingga diikat SAX/WAX</li><li>Penggunaan dapar minimal 1 unit pH menjauh dari $\mathrm{p}I$ agar kelarutan dan ikatan kuat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kaidah muatan bersih menyatakan tanda muatan elektrostatik zwitterion ditentukan oleh tanda selisih ($\mathrm{p}I - \mathrm{pH}$): positif bila $\mathrm{pH} < \mathrm{p}I$, negatif bila $\mathrm{pH} > \mathrm{p}I$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk asam amino sederhana monoprotik, $\mathrm{p}I = \frac{\mathrm{p}K_{a1} + \mathrm{p}K_{a2}}{2}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Glisin memiliki $\mathrm{p}K_{a1} = 2{,}34$ dan $\mathrm{p}K_{a2} = 9{,}60$, sehingga $\mathrm{p}I = (2{,}34 + 9{,}60)/2 = 5{,}97$. Pada $\mathrm{pH} = 3{,}0$ ($< 5{,}97$), glisin bermuatan positif dan tertahan pada kolom penukar kation (SCX). Latihan: Tentukan jenis kolom IEC yang mengikat asam amino ber-$\mathrm{p}I = 4{,}8$ pada $\mathrm{pH} = 7{,}0$.</p>
<h4>Batas Cakupan</h4><p>Jangan memilih dapar yang ionnya bermuatan sama dan bersaing kuat di situs penukar ion. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Perhitungan $\mathrm{p}I$ langsung dipakai pada pemisahan asam amino Bab 19.A.</p>
<h4>Kesalahan umum</h4><p>Memakai kolom penukar anion pada pH tepat di bawah $\mathrm{p}I$ sehingga protein tidak mau terikat.</p>
</details>
<details><summary><h3>C. Hukum elusi garam stoikiometrik dan kekuatan ionik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi penurunan faktor retensi ($k$) saat konsentrasi garam eluen (NaCl) dinaikkan.</p>
<h4>Poin bahasan</h4><ul><li>Ion garam eluen ($\mathrm{Na}^+$ atau $\mathrm{Cl}^-$) bersaing menggantikan analit pada gugus bermuatan</li><li>Ion multivalen mengalami penurunan retensi jauh lebih curam daripada ion monovalen</li><li>Penggunaan gradien linier garam 0–0,5 M atau 0–1,0 M NaCl</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model stoikiometrik pertukaran ion menghubungkan $\log k$ terhadap $\log [E]$ (molaritas ion eluen) dengan kemiringan $-Z$, di mana $Z = |z_A / z_E|$ adalah rasio muatan analit terhadap ion eluen ($[E] > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\log k = \log K' - Z \log [E]$ ($[E] > 0, Z > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Analit bermuatan $z_A = -2$ dielusi memakai $\mathrm{Cl}^-$ ($z_E = -1$, sehingga $Z = 2$). Jika pada $[E_1] = 0{,}10\,\mathrm{M}$ diperoleh $k_1 = 20$, maka menaikkan eluen ke $[E_2] = 0{,}20\,\mathrm{M}$ memberi $k_2 = 20 \times (0{,}10/0{,}20)^2 = 5{,}0$. Latihan: Hitung $k_2$ bila ion analit bermuatan $-1$ ($Z = 1$) dan $[E]$ naik dari $0{,}10$ ke $0{,}25\,\mathrm{M}$ ($k_1 = 15$).</p>
<h4>Batas Cakupan</h4><p>Pada konsentrasi garam di atas 1 M, interaksi hidrofobik sekunder terhadap matriks polimer mulai muncul. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Alternatif pemisahan ion pada kolom C18 konvensional dibahas pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menaikkan kadar garam secara drastis tanpa memastikan komponen baja tahan karat dibilas bebas klorida seusai kerja.</p>
</details>
<details><summary><h3>D. Selektivitas urutan afinitas ion dan ion supresi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih ion lawan eluen berdasarkan urutan afinitas Hofmeister/selektivitas resin untuk efisiensi elusi.</p>
<h4>Poin bahasan</h4><ul><li>Afinitas kation khas pada SCX: $\mathrm{Ba^{2+} > Ca^{2+} > Mg^{2+} > K^+ > NH_4^+ > Na^+ > H^+ > Li^+}$</li><li>Afinitas anion khas pada SAX: sitrat $>$ sulfat $>$ fosfat $>$ nitrat $>$ klorida $>$ asetat $>$ format</li><li>Penggunaan peredam konduktivitas (suppressor) pada kromatografi ion anorganik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koefisien selektivitas pertukaran ion ($K_{B/A}$) membandingkan preferensi resin dalam mengikat ion $B$ dibanding ion $A$ pada kesetimbangan fasa ($[A]_s, [B]_m > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$K_{B/A} = \frac{[B]_s [A]_m}{[A]_s [B]_m}$ (untuk ion monovalen setimbang).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu kolom SCX memiliki $K_{K^+/Na^+} = 1{,}5$ dan larutan mengandung $[\mathrm{K}^+]_m = [\mathrm{Na}^+]_m$, maka rasio ion terikat di resin adalah $[\mathrm{K}^+]_s / [\mathrm{Na}^+]_s = 1{,}5$ ($60\%$ $\mathrm{K}^+$ dan $40\%$ $\mathrm{Na}^+$). Latihan: Tentukan rasio terikat jika $[\mathrm{K}^+]_m = 0{,}20\,\mathrm{M}$ dan $[\mathrm{Na}^+]_m = 0{,}10\,\mathrm{M}$.</p>
<h4>Batas Cakupan</h4><p>Gunakan pompa dan saluran PEEK bebas logam (metal-free) bila menganalisis ion klorida pekat atau logam kelumit. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Kromatografi ion anorganik memakai detektor konduktivitas yang disinggung pada Bab 15.B.</p>
<h4>Kesalahan umum</h4><p>Memakai garam natrium klorida pekat harian pada instrumen baja tahan karat tanpa pembilasan air pasca-analisis.</p>
</details>
<details><summary><h3>E. Elusi pH dan regenerasi kolom pertukaran ion</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan gradien pH pada kolom IEC dan merencanakan siklus regenerasi berkala.</p>
<h4>Poin bahasan</h4><ul><li>Penurunan pH pada SAX atau kenaikan pH pada SCX untuk menetralkan muatan analit</li><li>Re-ekuilibrasi panjang (15–25 volume kolom) setelah gradien garam atau pH</li><li>Penyimpanan kolom dalam pelarut berair dengan pengawet antimikroba ringan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Volume regenerasi minimum ($V_{\mathrm{reg}}$) bergantung pada jumlah volume kolom ($n_{\mathrm{CV}}$) yang disarankan untuk mengembalikan situs penukar ke bentuk ion awal ($V_M > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$V_{\mathrm{reg}} = n_{\mathrm{CV}} \cdot V_M$ (lazimnya $n_{\mathrm{CV}} = 15\text{–}25$ pada IEC).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom IEC dengan $V_M = 1{,}8\,\mathrm{mL}$ membutuhkan $n_{\mathrm{CV}} = 20$ CV untuk kembali ke kondisi awal, sehingga $V_{\mathrm{reg}} = 36\,\mathrm{mL}$ (memerlukan $36$ menit pada $Q = 1{,}0\,\mathrm{mL/menit}$). Latihan: Hitung waktu regenerasi bila $Q$ dinaikkan ke $1{,}5\,\mathrm{mL/menit}$ dan $n_{\mathrm{CV}} = 15$.</p>
<h4>Batas Cakupan</h4><p>Hindari penggunaan pelarut organik tinggi (>50% ACN) pada resin berbasis polimer yang tidak kompatibel. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Strategi re-ekuilibrasi ini melengkapi pembahasan Bab 7.D.</p>
<h4>Kesalahan umum</h4><p>Menjalankan injeksi berurutan tanpa memeriksa kestabilan pH dan konduktivitas efluen kolom.</p>
</details>
</details>

<details><summary><h2>Bab 10: Kromatografi Pasangan Ion (IPC) untuk Analit Terionisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mekanisme pembentukan pasangan ion di atas kolom C18, pemilihan pereaksi alkilsulfonat dan amonium kuaterner, serta manajemen re-ekuilibrasi.</p>
<details><summary><h3>A. Mekanisme partisi dan penukar ion dinamis pada IPC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan model pembentukan pasangan ion di fase gerak dan model penukar ion dinamis teradsorpsi.</p>
<h4>Poin bahasan</h4><ul><li>Penambahan reagen pasangan ion bermuatan berlawanan dan berekor hidrofobik ke fase gerak</li><li>Retensi analit ionik sangat polar meningkat tajam pada kolom C18 standar</li><li>Keunggulan IPC ketika kolom IEC tidak memberikan resolusi memadai</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam model pasangan ion kesetimbangan, peningkatan faktor retensi analit ($k$) proporsional terhadap konsentrasi reagen pasangan ion ($[P]$) di daerah rendah hingga mencapai jenuh Langmuir.</p>
<h4>Rumus &amp; prosedur</h4><p>$k = \frac{k_0 + k_1 K_{IP}[P]}{1 + K_{IP}[P]}$ ($[P] \ge 0, K_{IP} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika tanpa reagen $k_0 = 0{,}20$, pada kondisi jenuh $k_1 = 8{,}0$, dan $K_{IP} = 0{,}20\,\mathrm{mM}^{-1}$, maka penambahan $[P] = 5{,}0\,\mathrm{mM}$ ($K_{IP}[P] = 1{,}0$) memberi $k = (0{,}20 + 8{,}0 \times 1{,}0)/(1 + 1{,}0) = 4{,}10$. Latihan: Hitung $k$ pada $[P] = 10{,}0\,\mathrm{mM}$.</p>
<h4>Batas Cakupan</h4><p>Reagen pasangan ion tidak volatil seperti SDS tidak cocok untuk deteksi spektrometri massa. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>IPC menjadi solusi praktis bagi vitamin B terionisasi di Bab 18.B.</p>
<h4>Kesalahan umum</h4><p>Menganggap kenaikan konsentrasi reagen selalu menaikkan retensi tanpa batas hingga jenuh.</p>
</details>
<details><summary><h3>B. Pemilihan pereaksi alkilsulfonat dan amonium kuaterner</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan jenis dan panjang rantai alkil reagen pasangan ion sesuai muatan analit target.</p>
<h4>Poin bahasan</h4><ul><li>Analit kationik (amina, vitamin B1): memakai alkilsulfonat (C5–C8, misal natrium heksansulfonat)</li><li>Analit anionik (asam sulfonat, nukleotida): memakai garam tetraalkilamonium (TBA)</li><li>Setiap tambahan 1 atom karbon pada rantai reagen meningkatkan retensi sekitar 1,3–1,5 kali</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor peningkatan retensi per gugus metilen ($\tau_{CH_2}$) membandingkan retensi analit menggunakan reagen berantai $n+1$ karbon terhadap $n$ karbon ($k_n > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\frac{k_{n+m}}{k_n} = \tau_{CH_2}^m$ ($\tau_{CH_2} \approx 1{,}4$ untuk alkilsulfonat khas pada fase gerak berair).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika natrium pentansulfonat ($n=5$) memberi $k = 2{,}50$, mengganti ke natrium heptansulfonat ($n=7, m=2$) dengan $\tau_{CH_2} = 1{,}40$ meningkatkan retensi menjadi $k = 2{,}50 \times 1{,}40^2 = 4{,}90$. Latihan: Perkirakan $k$ bila digunakan natrium oktansulfonat ($n=8, m=3$).</p>
<h4>Batas Cakupan</h4><p>Reagen berantai terlalu panjang (C12/SDS) mengikat hampir permanen pada C18 dan memperpanjang waktu cuci. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Pengaturan panjang rantai pelarut melengkapi optimasi dapar Bab 7.A.</p>
<h4>Kesalahan umum</h4><p>Menggunakan reagen amonium kuaterner bermuatan positif untuk menahan analit amina kationik.</p>
</details>
<details><summary><h3>C. Pengaruh pH, pelarut organik, dan kekuatan ionik pada IPC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga agar analit dan pereaksi tetap terionisasi penuh melalui kombinasi pH dan fraksi organik rendah.</p>
<h4>Poin bahasan</h4><ul><li>pH kerja harus memastikan kedua pasangan (analit dan reagen) berada dalam keadaan bermuatan</li><li>Kenaikan persen metanol/asetonitril memperlemah asosiasi hidrofobik pasangan ion</li><li>Fluktuasi kecil suhu mengubah kesetimbangan adsorpsi reagen di permukaan C18</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi pasangan ion efektif ($f_{\mathrm{ion}}$) adalah hasil kali derajat ionisasi analit ($\alpha_A$) dan derajat ionisasi reagen ($\alpha_P$) pada pH fase gerak.</p>
<h4>Rumus &amp; prosedur</h4><p>$f_{\mathrm{ion}} = \alpha_A \cdot \alpha_P$ ($0 \le f_{\mathrm{ion}} \le 1$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Basa lemah ($\mathrm{p}K_a = 6{,}0$) pada $\mathrm{pH} = 3{,}0$ memiliki $\alpha_A = 0{,}999$, berpasangan dengan alkilsulfonat asam kuat ($\mathrm{p}K_a < 1$, $\alpha_P = 1{,}00$), sehingga $f_{\mathrm{ion}} = 0{,}999$. Jika pH naik ke $6{,}0$, $f_{\mathrm{ion}}$ turun menjadi $0{,}500$. Latihan: Hitung $f_{\mathrm{ion}}$ pada $\mathrm{pH} = 7{,}0$.</p>
<h4>Batas Cakupan</h4><p>Kelebihan garam dapar anorganik bersaing menduduki pasangan ion sehingga menurunkan $k$. Sumber: Snyder dkk. (1997).</p>
<h4>Keterkaitan</h4><p>Perhitungan derajat ionisasi mengikuti persamaan Henderson-Hasselbalch pada Bab 7.A.</p>
<h4>Kesalahan umum</h4><p>Mencampur dapar fosfat berkonsentrasi sangat tinggi (>100 mM) yang melumpuhkan interaksi pasangan ion.</p>
</details>
<details><summary><h3>D. Re-ekuilibrasi lambat, kolom dedikasi, dan artefak system peak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola waktu ekuilibrasi kolom pasangan ion dan membedakan system peak dari puncak analit.</p>
<h4>Poin bahasan</h4><ul><li>Dedikasi satu kolom C18 khusus metode IPC karena reagen sulit hilang sempurna</li><li>Kebutuhan waktu ekuilibrasi awal 30–60 menit (20–40 volume kolom)</li><li>Munculnya puncak hantu negatif/positif (system peak) akibat gangguan kesetimbangan reagen</li></ul>
<h4>Definisi &amp; notasi</h4><p>Volume pembilasan ekuilibrasi IPC ($V_{\mathrm{eq,IPC}}$) dihitung untuk memastikan konsentrasi reagen pada keluaran kolom menyamai masukan ($\pm 1\%$).</p>
<h4>Rumus &amp; prosedur</h4><p>$V_{\mathrm{eq,IPC}} = n_{\mathrm{CV}} \cdot V_M$ (lazimnya $n_{\mathrm{CV}} = 25\text{–}40$ volume kolom).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom C18 berukuran $150 \times 4{,}6\,\mathrm{mm}$ memiliki $V_M \approx 1{,}5\,\mathrm{mL}$. Untuk $n_{\mathrm{CV}} = 30$ CV pada $Q = 1{,}0\,\mathrm{mL/menit}$, waktu ekuilibrasi awal adalah $45$ menit. Latihan: Hitung waktu ekuilibrasi jika kolom diperbesar menjadi $250 \times 4{,}6\,\mathrm{mm}$ ($V_M = 2{,}5\,\mathrm{mL}$).</p>
<h4>Batas Cakupan</h4><p>Kolom bekas IPC dengan alkilsulfonat sebaiknya tidak dikembalikan ke analisis sensitif non-IPC. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Pencucian dan pengelolaan riwayat kolom dibahas lanjut pada Bab 21.E.</p>
<h4>Kesalahan umum</h4><p>Menganggap kolom C18 sudah bersih dari reagen pasangan ion setelah dibilas air selama 5 menit.</p>
</details>
<details><summary><h3>E. Evaluasi alternatif IPC vs kolom HILIC dan IEC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kelayakan IPC terhadap IEC dan fasa polar berdasarkan stabilitas, sensitivitas, dan kemudahan.</p>
<h4>Poin bahasan</h4><ul><li>IPC memakai kolom C18 ekonomis dan tangguh untuk analisis QC farmasi rutin</li><li>IEC lebih bersih tanpa puncak sistem namun memerlukan kolom polimer khusus</li><li>Kesesuaian detektor UV langsung terhadap kestabilan garis dasar fase gerak</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio waktu siklus relatif ($\mathrm{RCT}$) membandingkan total waktu analisis per sampel termasuk ekuilibrasi ($t_{\mathrm{IPC}}$) terhadap metode pembanding ($t_{\mathrm{alt}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{RCT} = \frac{t_{\mathrm{run}} + t_{\mathrm{eq}}}{t_{\mathrm{alt}}}$ ($t_{\mathrm{alt}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Metode IPC isokratik berjalan $10$ menit tanpa perlu gradien ($t_{\mathrm{eq}} = 0$ antar-injeksi), dibandingkan metode IEC gradien berwaktu lari $8$ menit plus re-ekuilibrasi $12$ menit ($20$ menit). Maka $\mathrm{RCT} = 10 / 20 = 0{,}50$ ($2\times$ lebih cepat). Latihan: Bandingkan $\mathrm{RCT}$ bila IPC memerlukan gradien dengan total siklus $25$ menit.</p>
<h4>Batas Cakupan</h4><p>Pemilihan akhir wajib mempertimbangkan kompatibilitas detektor dan masa pakai kolom. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Alternatif kolom IEC telah diulas tuntas pada Bab 9.</p>
<h4>Kesalahan umum</h4><p>Merancang metode IPC gradien curam tanpa menyadari garis dasar akan bergeser akibat desorpsi reagen.</p>
</details>
</details>

<details><summary><h2>Bab 11: Kromatografi Eksklusi Ukuran (SEC/GPC/GFC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemisahan berdasarkan volume hidrodinamik molekul, batas eksklusi dan permeasi total, kurva kalibrasi massa molar, serta rata-rata Mn/Mw/PDI.</p>
<details><summary><h3>A. Prinsip eksklusi sterik, volume void (V0), dan permeasi total (Vt)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung koefisien distribusi eksklusi ($K_d$) dari volume retensi molekul di antara $V_0$ dan $V_t$.</p>
<h4>Poin bahasan</h4><ul><li>Molekul paling besar tak masuk pori sehingga terelusi paling awal pada volume void ($V_0$)</li><li>Molekul sangat kecil masuk ke seluruh pori dan terelusi terakhir pada volume total ($V_t$)</li><li>Tidak ada interaksi kimia/adsorpsi dengan fasa diam pada kondisi SEC ideal</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koefisien distribusi eksklusi ukuran ($K_d$) menyatakan fraksi volume pori internal ($V_p = V_t - V_0 > 0$) yang dapat diakses molekul analit ($0 \le K_d \le 1$).</p>
<h4>Rumus &amp; prosedur</h4><p>$K_d = \frac{V_R - V_0}{V_t - V_0}$ ($V_t > V_0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom SEC memiliki $V_0 = 5{,}0\,\mathrm{mL}$ dan $V_t = 11{,}0\,\mathrm{mL}$ ($V_p = 6{,}0\,\mathrm{mL}$). Protein monomer terelusi pada $V_R = 8{,}0\,\mathrm{mL}$, sehingga $K_d = (8{,}0 - 5{,}0) / (11{,}0 - 5{,}0) = 0{,}50$. Latihan: Hitung $V_R$ agregat protein bila $K_d = 0{,}15$ pada kolom sama.</p>
<h4>Batas Cakupan</h4><p>Bila $K_d > 1$, terjadi adsorpsi hidrofobik atau elektrostatik non-ideal pada matriks kolom. Sumber: Striegel dkk. (2009).</p>
<h4>Keterkaitan</h4><p>Ketentuan volume ekstra-kolom Bab 4.D tetap penting menjaga resolusi agregat SEC.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan puncak yang terelusi di $V_0$ merupakan satu komponen murni padahal seluruh molekul di atas batas eksklusi menumpuk di sana.</p>
</details>
<details><summary><h3>B. Perbedaan GPC (pelarut organik) dan GFC (pelarut berair)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih fasa diam dan fase gerak SEC yang tepat bagi polimer sintetis (GPC) maupun biopolimer (GFC).</p>
<h4>Poin bahasan</h4><ul><li>GPC memakai kolom polistirena-DVB dan pelarut organik (THF, toluena) untuk polimer sintetis</li><li>GFC memakai matriks hidrofilik (silika berlapis diol, agarosa) dan dapar berair untuk protein</li><li>Penambahan garam 0,1–0,3 M pada GFC guna menekan interaksi elektrostatik sekunder</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio volume pori efektif ($f_v$) menyatakan bagian volume total kolom ($V_t > 0$) yang tersedia untuk pemisahan selektif di antara batas eksklusi dan permeasi total.</p>
<h4>Rumus &amp; prosedur</h4><p>$f_v = \frac{V_t - V_0}{V_t}$ ($V_t > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom GFC dengan $V_0 = 5{,}2\,\mathrm{mL}$ dan $V_t = 12{,}2\,\mathrm{mL}$ memiliki $f_v = (12{,}2 - 5{,}2)/12{,}2 = 0{,}574$ ($57{,}4\%$). Latihan: Hitung $f_v$ kolom GPC jika $V_0 = 10{,}5\,\mathrm{mL}$ dan $V_t = 22{,}5\,\mathrm{mL}$.</p>
<h4>Batas Cakupan</h4><p>Jangan menukar pelarut air ke THF pada kolom berbasis silika diol atau agarosa karena dapat menggembung/menyusut. Sumber: Striegel dkk. (2009).</p>
<h4>Keterkaitan</h4><p>Penyesuaian dapar garam GFC sejalan dengan bahasan kekuatan ionik Bab 9.C.</p>
<h4>Kesalahan umum</h4><p>Memakai air murni tanpa garam pada kolom GFC untuk menganalisis protein bermuatan.</p>
</details>
<details><summary><h3>C. Kurva kalibrasi massa molar (log M vs VR)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan massa molar relatif ($M$) polimer atau protein dari volume retensi ($V_R$) memakai kurva kalibrasi SEC.</p>
<h4>Poin bahasan</h4><ul><li>Penyusunan kurva memakai deret standar polistirena (GPC) atau protein globular (GFC) monodispersi</li><li>Daerah pemisahan linier berada pada rentang $K_d \approx 0{,}1\text{–}0{,}9$</li><li>Massa molar hasil kalibrasi relatif bersifat akurat hanya bila bentuk hidro-dinamik serupa standar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam daerah linier SEC, logaritma massa molar ($\log M$) berkorelasi linier negatif dengan volume retensi ($V_R$): $\log M = A - B \cdot V_R$.</p>
<h4>Rumus &amp; prosedur</h4><p>$M = 10^{A - B \cdot V_R}$ (berlaku hanya di dalam batas eksklusi dan permeasi total).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kurva kalibrasi protein memberi $\log M = 7{,}50 - 0{,}30 V_R$ ($M$ dalam Da, $V_R$ dalam mL). Untuk puncak sampel pada $V_R = 9{,}0\,\mathrm{mL}$, diperoleh $\log M = 7{,}50 - 2{,}70 = 4{,}80$, sehingga $M = 10^{4{,}80} = 63100\,\mathrm{Da}$ ($63{,}1\,\mathrm{kDa}$). Latihan: Hitung massa molar puncak pada $V_R = 8{,}0\,\mathrm{mL}$.</p>
<h4>Batas Cakupan</h4><p>Jangan mengekstrapolasi nilai $\log M$ di dekat atau melewati $V_0$ dan $V_t$. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Evaluasi koefisien determinasi kalibrasi linier selaras dengan standar kuantifikasi Bab 20.C.</p>
<h4>Kesalahan umum</h4><p>Mengkalibrasi polimer bercabang menggunakan standar polistirena linier tanpa koreksi viskositas intrinsik.</p>
</details>
<details><summary><h3>D. Rata-rata massa molar (Mn, Mw) dan indeks polidispersitas (PDI)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung $M_n$, $M_w$, dan indeks polidispersitas ($\mathrm{PDI}$) dari fraksi irisan kromatogram GPC.</p>
<h4>Poin bahasan</h4><ul><li>$M_n$ (jumlah rata-rata) sensitif terhadap rantai polimer pendek bermassa kecil</li><li>$M_w$ (berat rata-rata) sensitif terhadap rantai panjang bermassa besar</li><li>Nilai $\mathrm{PDI} = M_w / M_n \ge 1{,}00$ mengukur lebar sebaran distribusi massa molar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Massa molar rata-rata jumlah ($M_n$) dan berat ($M_w$) dihitung dari tinggi sinyal konsentrasi ($h_i$) dan massa molar ($M_i > 0$) tiap irisan kromatogram.</p>
<h4>Rumus &amp; prosedur</h4><p>$M_n = \frac{\sum h_i}{\sum (h_i / M_i)}$, $M_w = \frac{\sum (h_i M_i)}{\sum h_i}$, dan $\mathrm{PDI} = \frac{M_w}{M_n}$ ($M_n > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel polimer dua fraksi setara tinggi ($h_1 = 50, M_1 = 10000\,\mathrm{Da}$; $h_2 = 50, M_2 = 40000\,\mathrm{Da}$) memberi $M_n = 100 / (0{,}005 + 0{,}00125) = 16000\,\mathrm{Da}$, $M_w = (500000 + 2000000) / 100 = 25000\,\mathrm{Da}$, dan $\mathrm{PDI} = 25000 / 16000 = 1{,}56$. Latihan: Hitung $\mathrm{PDI}$ bila kedua fraksi bernilai $M_1 = M_2 = 20000\,\mathrm{Da}$.</p>
<h4>Batas Cakupan</h4><p>Integrasi garis dasar yang miring pada ujung ekor ber-massa rendah menggeser $M_n$ secara signifikan. Sumber: Striegel dkk. (2009).</p>
<h4>Keterkaitan</h4><p>Ketajaman detektor indeks bias (RID) yang mendampingi GPC dibahas pada Bab 15.A.</p>
<h4>Kesalahan umum</h4><p>Melaporkan nilai $\mathrm{PDI} < 1{,}00$ akibat salah meletakkan $M_n$ di pembilang.</p>
</details>
<details><summary><h3>E. Kapasitas puncak rendah SEC dan strategi kolom seri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan batas kapasitas puncak SEC dan menghitung resolusi peningkatan saat dua kolom dirangkai seri.</p>
<h4>Poin bahasan</h4><ul><li>Seluruh puncak SEC wajib keluar di dalam satu volume pori ($V_t - V_0$), sehingga $k$ efektif kecil</li><li>Resolusi SEC umumnya hanya mampu memisahkan analit yang beda massa molar minimal 2 kali lipat</li><li>Perangkaian 2–3 kolom seri menaikkan efisiensi ($N \propto L$) dan memperluas rentang pori</li></ul>
<h4>Definisi &amp; notasi</h4><p>Resolusi spesifik SEC ($R_{sp}$) didefinisikan sebagai resolusi dibagi selisih $\log M$ antara dua puncak berdekatan ($\log M_2 > \log M_1$).</p>
<h4>Rumus &amp; prosedur</h4><p>$R_{sp} = \frac{R_s}{\log(M_2/M_1)}$ dan $R_s \propto \sqrt{L}$ saat merangkai kolom identik seri.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Satu kolom SEC memberi $R_s = 1{,}10$ untuk pasangan monomer-dimer ($M_2/M_1 = 2$). Bila dua kolom identik dirangkai seri ($L$ menjadi $2\times$), resolusi naik menjadi $1{,}10 \times \sqrt{2} = 1{,}56$ (mencapai pemisahan garis dasar). Latihan: Berapa kali panjang kolom harus diperbesar agar $R_s$ naik dari $1{,}0$ menjadi $2{,}0$?</p>
<h4>Batas Cakupan</h4><p>Peningkatan jumlah kolom seri menggandakan waktu analisis dan tekanan balik sistem. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Hubungan panjang kolom terhadap tekanan mengikuti hukum Darcy-Kozeny Bab 2.E.</p>
<h4>Kesalahan umum</h4><p>Mencoba memisahkan dua peptida bermassa 1000 Da dan 1100 Da memakai kolom SEC.</p>
</details>
</details>

<details><summary><h2>Bab 12: Detektor UV-Vis: Hukum Beer-Lambert dan Pemilihan Panjang Gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas hukum Beer-Lambert di sel alir, pemilihan panjang gelombang kerja vs UV cutoff pelarut, sensitivitas dan derau optik, serta efek suhu dan indeks bias.</p>
<details><summary><h3>A. Hukum Beer-Lambert pada sel alir dan UV cutoff pelarut</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung absorbansi puncak ($A$) dari konsentrasi analit dan memverifikasi kelayakan panjang gelombang di atas UV cutoff.</p>
<h4>Poin bahasan</h4><ul><li>Absorbansi berbanding lurus dengan absortivitas molar ($\varepsilon$), panjang lintasan ($b$), dan konsentrasi ($C$)</li><li>Daftar UV cutoff kritis: asetonitril (190 nm), air (190 nm), metanol (205 nm), THF (212 nm), etil asetat (256 nm)</li><li>Aturan praktis: operasikan minimal 10–15 nm di atas UV cutoff pelarut fase gerak</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hukum Beer-Lambert pada sel alir UV-Vis menyatakan absorbansi ($A$) adalah hasil kali absortivitas molar ($\varepsilon$, $\mathrm{L\,mol^{-1}\,cm^{-1}}$), panjang lintasan sel ($b$, $\mathrm{cm}$), dan konsentrasi ($C$, $\mathrm{mol/L}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$A = \varepsilon \cdot b \cdot C$ (linier umumnya hingga $A \approx 1{,}0\text{–}1{,}5\,\mathrm{AU}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Senyawa obat ($\varepsilon = 12000\,\mathrm{L\,mol^{-1}\,cm^{-1}}$) melewati sel alir $b = 1{,}0\,\mathrm{cm}$ pada konsentrasi puncak $C = 5{,}0 \times 10^{-5}\,\mathrm{mol/L}$. Maka absorbansi puncak $A = 12000 \times 1{,}0 \times 5{,}0 \times 10^{-5} = 0{,}60\,\mathrm{AU}$ (rentang linier baik). Latihan: Hitung konsentrasi maksimum agar $A \le 1{,}0\,\mathrm{AU}$ pada sel sama.</p>
<h4>Batas Cakupan</h4><p>Pada $A > 2{,}0\,\mathrm{AU}$, penyimpangan sinar sesat (stray light) merusak linearitas kurva kalibrasi. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Batas UV cutoff memengaruhi pemilihan pelarut RP-HPLC Bab 7.B dan NP-HPLC Bab 8.B.</p>
<h4>Kesalahan umum</h4><p>Memilih panjang gelombang deteksi $200\,\mathrm{nm}$ saat memakai fase gerak berbahan metanol ($205\,\mathrm{nm}$).</p>
</details>
<details><summary><h3>B. Lampu deuterium vs tungsten dan kestabilan energi lampu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih sumber cahaya UV (deuterium) atau tampak (tungsten) serta memantau umur lampu dari energi referensi.</p>
<h4>Poin bahasan</h4><ul><li>Lampu deuterium ($\mathrm{D_2}$) mencakup rentang UV 190–380 nm untuk mayoritas obat</li><li>Lampu tungsten-halogen mencakup daerah tampak 380–800 nm untuk zat warna dan vitamin tertentu</li><li>Penurunan intensitas lampu memicu kenaikan derau garis dasar dan penurunan batas deteksi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Umur pakai lampu UV dievaluasi melalui energi referensi relatif ($E_{\mathrm{rel}}$) saat ini ($E_t$) dibandingkan saat lampu baru ($E_0 > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$E_{\mathrm{rel}} = \frac{E_t}{E_0} \times 100\%$ ($E_0 > 0$); penggantian dianjurkan saat $E_{\mathrm{rel}} < 30\text{–}50\%$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lampu $\mathrm{D_2}$ baru memberi energi referensi $E_0 = 2400$ hitungan pada $254\,\mathrm{nm}$. Setelah $1800$ jam pemakaian, energi turun ke $E_t = 600$, sehingga $E_{\mathrm{rel}} = (600/2400) \times 100\% = 25\%$ (sudah waktunya diganti). Latihan: Hitung $E_{\mathrm{rel}}$ bila $E_t = 1320$ hitungan.</p>
<h4>Batas Cakupan</h4><p>Jangan menatap langsung nyala lampu deuterium terbuka tanpa pelindung mata UV. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Penuaan lampu merupakan salah satu penyebab utama derau garis dasar UV pada Bab 21.D.</p>
<h4>Kesalahan umum</h4><p>Menyalakan lampu deuterium berulang kali untuk analisis singkat sehingga mempercepat kerusakan filamen.</p>
</details>
<details><summary><h3>C. Pemilihan panjang gelombang maksimum vs bahu serapan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan panjang gelombang analisis yang memberi kombinasi sensitivitas tinggi dan toleransi drift panjang gelombang.</p>
<h4>Poin bahasan</h4><ul><li>Deteksi pada puncak maksimum ($\lambda_{\max}$) memberi rasio sinyal-terhadap-derau terbaik</li><li>Hindari lereng spektrum yang sangat curam karena geseran 1–2 nm mengubah luas puncak drastis</li><li>Gunakan panjang gelombang tinggi (misal 254–280 nm) untuk menekan interferensi matriks</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sensitivitas relatif pergeseran panjang gelombang ($S_\lambda$) mengukur persen perubahan absorbansi ($\Delta A / A$) untuk geseran $\Delta\lambda = 1\,\mathrm{nm}$ ($A > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$S_\lambda = \frac{|A(\lambda+1) - A(\lambda)|}{A(\lambda)} \times 100\%$ ($A(\lambda) > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda_{\max} = 254\,\mathrm{nm}$, $A = 0{,}500\,\mathrm{AU}$ dan di $255\,\mathrm{nm}$ $A = 0{,}496\,\mathrm{AU}$ ($S_\lambda = 0{,}8\%$, stabil). Di lereng curam $215\,\mathrm{nm}$, $A = 0{,}400\,\mathrm{AU}$ dan di $216\,\mathrm{nm}$ $A = 0{,}340\,\mathrm{AU}$ ($S_\lambda = 15\%$, rentan drift). Latihan: Evaluasi $S_\lambda$ bila $A(230) = 0{,}600$ dan $A(231) = 0{,}576$.</p>
<h4>Batas Cakupan</h4><p>Pemilihan $\lambda$ definitif pada sampel multikomponen memerlukan pemindaian penuh DAD Bab 13.A. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Data spektrum UV lengkap dipakai untuk uji kemurnian puncak pada Bab 13.B.</p>
<h4>Kesalahan umum</h4><p>Memilih panjang gelombang $205\,\mathrm{nm}$ semata karena luas puncak paling besar meskipun lereng serapan sangat curam.</p>
</details>
<details><summary><h3>D. Desain volume sel alir, panjang lintasan, dan efek pelebaran pita</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeimbangkan penguatan sinyal ($b$) dan penyempitan volume sel alir ($V_{\mathrm{sel}}$) agar resolusi kolom terjaga.</p>
<h4>Poin bahasan</h4><ul><li>Sel alir analitik standar: lintasan $10\,\mathrm{mm}$ dengan volume sekitar $8\text{–}14\,\mu\mathrm{L}$</li><li>Sel alir mikro ($1\text{–}3\,\mu\mathrm{L}$) wajib bagi kolom berdiameter $2{,}1\,\mathrm{mm}$ atau efisiensi tinggi</li><li>Pemasangan pipa keluar sel alir bertekanan balik ringan (backpressure regulator) guna mencegah gelembung</li></ul>
<h4>Definisi &amp; notasi</h4><p>Varians pelebaran pita sel alir ($\sigma_{\mathrm{sel}}^2$) sebanding dengan kuadrat volume internal sel ($V_{\mathrm{sel}}$) dibagi faktor geometri aliran (lazimnya 12 untuk aliran sumbat).</p>
<h4>Rumus &amp; prosedur</h4><p>$\sigma_{\mathrm{sel}}^2 \approx \frac{V_{\mathrm{sel}}^2}{12}$ (satuan $\mu\mathrm{L}^2$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sel standar $V_{\mathrm{sel}} = 12\,\mu\mathrm{L}$ menyumbang $\sigma_{\mathrm{sel}}^2 = 144/12 = 12{,}0\,\mu\mathrm{L}^2$. Sel mikro $V_{\mathrm{sel}} = 3\,\mu\mathrm{L}$ hanya menyumbang $9/12 = 0{,}75\,\mu\mathrm{L}^2$ ($16\times$ lebih kecil). Latihan: Hitung $\sigma_{\mathrm{sel}}^2$ untuk sel bervolume $8\,\mu\mathrm{L}$.</p>
<h4>Batas Cakupan</h4><p>Sel alir UV memiliki batas tekanan maksimum rendah (sekitar 40–100 bar); jangan pernah menyumbat ujung keluarnya. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Varians ini dijumlahkan ke dalam varians ekstra-kolom pada Bab 4.D.</p>
<h4>Kesalahan umum</h4><p>Menghubungkan keluaran detektor UV ke kolom lain tanpa mengecek batas tekanan jendela kuarsa sel.</p>
</details>
<details><summary><h3>E. Laju akuisisi data, konstanta waktu, dan batas deteksi S/N</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyetel laju sampling data (Hz) agar minimal 20 titik data merekam setiap puncak kromatografi.</p>
<h4>Poin bahasan</h4><ul><li>Aturan praktis: 15–30 titik data per lebar alas puncak ($w_b$) untuk integrasi akurat</li><li>Konstanta waktu (time constant) terlalu besar meratakan tinggi puncak dan memperlebar pita</li><li>Laju sampling terlalu tinggi tanpa penyaringan menaikkan derau garis dasar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju akuisisi data minimum ($f_{\mathrm{acq}}$, Hz) adalah perbandingan jumlah titik target ($n_{\mathrm{titik}} \ge 20$) terhadap lebar alas puncak tersempit ($w_b > 0$, detik).</p>
<h4>Rumus &amp; prosedur</h4><p>$f_{\mathrm{acq}} \ge \frac{n_{\mathrm{titik}}}{w_b}$ ($w_b > 0$, dalam detik).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika puncak tertajam memiliki lebar alas $w_b = 0{,}10$ menit ($6{,}0$ detik) dan ditargetkan $n_{\mathrm{titik}} = 24$ titik, maka $f_{\mathrm{acq}} = 24 / 6{,}0 = 4{,}0\,\mathrm{Hz}$ (atau pilih $5\,\mathrm{Hz}$). Latihan: Hitung $f_{\mathrm{acq}}$ minimum bila $w_b = 2{,}5$ detik dan target $25$ titik.</p>
<h4>Batas Cakupan</h4><p>Aturan penyetelan filter elektronik berlaku serupa bagi detektor fluoresensi Bab 14. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Parameter S/N dipakai untuk menentukan batas deteksi (LOD) pada validasi Bab 20.C.</p>
<h4>Kesalahan umum</h4><p>Menyetel laju sampling $0{,}5\,\mathrm{Hz}$ pada puncak berlebar 4 detik sehingga luas puncak tidak stabil.</p>
</details>
</details>

<details><summary><h2>Bab 13: Detektor Larik Dioda (DAD/PDA) dan Uji Kemurnian Puncak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip optik larik fotodioda, pemindaian spektrum 3D, perhitungan sudut kemurnian puncak, serta deteksi ko-elusi pada analisis farmasi.</p>
<details><summary><h3>A. Optik polikromatis DAD/PDA dan resolusi spektral</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan desain optik polikromatis DAD terhadap detektor UV panjang gelombang tunggal.</p>
<h4>Poin bahasan</h4><ul><li>Cahaya putih penuh melewati sel alir sebelum diuraikan oleh kisi difraksi ke larik ratusan dioda</li><li>Rekaman simultan spektrum UV-Vis lengkap (190–800 nm) pada setiap titik waktu elusi</li><li>Pemilihan lebar celah (slit width) 1–8 nm untuk menyeimbangkan resolusi spektral dan derau</li></ul>
<h4>Definisi &amp; notasi</h4><p>Resolusi spektral digital ($\Delta\lambda_{\mathrm{res}}$) ditentukan oleh rentang panjang gelombang total ($\lambda_{\max} - \lambda_{\min}$) dibagi jumlah elemen fotodioda ($N_d > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta\lambda_{\mathrm{res}} = \frac{\lambda_{\max} - \lambda_{\min}}{N_d}$ ($N_d > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Detektor PDA dengan $N_d = 512$ dioda memantau rentang $190\text{–}800\,\mathrm{nm}$ ($\Delta\lambda = 610\,\mathrm{nm}$), sehingga resolusi per dioda sekitar $610 / 512 = 1{,}19\,\mathrm{nm/dioda}$. Latihan: Hitung resolusi per dioda bila $N_d = 1024$ untuk rentang $190\text{–}700\,\mathrm{nm}$.</p>
<h4>Batas Cakupan</h4><p>Pada slit terlalu lebar (8 nm), puncak spektrum tajam seperti benzena tampak tumpul. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Data spektrum UV-Vis ini melengkapi prinsip Beer-Lambert pada Bab 12.A.</p>
<h4>Kesalahan umum</h4><p>Menganggap DAD selalu bebas drift saat menyalakan kompensasi panjang gelombang acuan tanpa mengecek serapan sampel di acuan.</p>
</details>
<details><summary><h3>B. Sudut kemurnian puncak (purity angle) dan indeks kemiripan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan hasil uji kemurnian puncak DAD dengan membandingkan Purity Angle terhadap Purity Threshold.</p>
<h4>Poin bahasan</h4><ul><li>Perbandingan spektrum pada lereng naik, puncak tengah, dan lereng turun satu pita kromatogram</li><li>Puncak dinyatakan murni secara spektral apabila Purity Angle lebih kecil dari Purity Threshold</li><li>Keterbatasan uji bila pengotor ko-elusi memiliki spektrum UV identik (isomer) atau kadar <1%</li></ul>
<h4>Definisi &amp; notasi</h4><p>Indeks kemiripan spektrum (match factor, $r$) mengukur kosinus sudut antara vektor spektrum puncak terukur ($\mathbf{u}$) dan spektrum referensi murni ($\mathbf{v}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$r = \cos\theta = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\|\,\|\mathbf{v}\|}$ (puncak murni bila $\theta_{\mathrm{purity}} < \theta_{\mathrm{threshold}}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Suatu puncak obat memberi $\theta_{\mathrm{purity}} = 0{,}28^\circ$ dan $\theta_{\mathrm{threshold}} = 0{,}45^\circ$ (lulus, murni spektral). Bila terdapat pengotor ko-elusi berbeda kromofor, $\theta_{\mathrm{purity}}$ melonjak menjadi $1{,}85^\circ > 0{,}45^\circ$ (tidak murni). Latihan: Tentukan status puncak bila $\theta_{\mathrm{purity}} = 0{,}62^\circ$ dan $\theta_{\mathrm{threshold}} = 0{,}50^\circ$.</p>
<h4>Batas Cakupan</h4><p>Jangan mengeklaim puncak 100% murni secara mutlak hanya dari DAD bila pengotornya tak menyerap UV. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Uji kemurnian puncak menjadi persyaratan utama validasi metode stabilitas obat Bab 17.B.</p>
<h4>Kesalahan umum</h4><p>Menguji kemurnian puncak pada absorbansi jenuh (>1,5 AU) sehingga spektrum mendatar dan memberi hasil murni palsu.</p>
</details>
<details><summary><h3>C. Rasio absorbansi ganda dan deteksi ko-elusi sederhana</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan rasio luas atau tinggi puncak pada dua panjang gelombang ($\lambda_1 / \lambda_2$) untuk memantau ko-elusi.</p>
<h4>Poin bahasan</h4><ul><li>Pada puncak tunggal murni, rasio $A_{\lambda_1} / A_{\lambda_2}$ bernilai konstan sepanjang lebar puncak</li><li>Perubahan bentuk plot rasio menyerupai huruf S atau tangga menandakan adanya senyawa ko-elusi</li><li>Penerapan praktis bahkan pada detektor UV dual-wavelength tanpa perangkat lunak kemurnian</li></ul>
<h4>Definisi &amp; notasi</h4><p>Deviasi rasio absorbansi relatif ($\%\Delta R_\lambda$) membandingkan rasio pada lereng puncak ($R_{\mathrm{lereng}}$) terhadap pusat puncak ($R_{\mathrm{puncak}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\Delta R_\lambda = \frac{|R_{\mathrm{lereng}} - R_{\mathrm{puncak}}|}{R_{\mathrm{puncak}}} \times 100\%$ ($R_{\mathrm{puncak}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Standar murni memberi $R_{\mathrm{puncak}} = A_{254}/A_{280} = 2{,}00$. Pada sampel, lereng kanan memberi $R_{\mathrm{lereng}} = 2{,}40$, sehingga $\%\Delta R_\lambda = |2{,}40 - 2{,}00|/2{,}00 \times 100\% = 20{,}0\%$ (indikasi kuat pengotor ko-elusi). Latihan: Evaluasi sampel bila $R_{\mathrm{lereng}} = 2{,}04$ dan $R_{\mathrm{puncak}} = 2{,}00$.</p>
<h4>Batas Cakupan</h4><p>Tidak mendeteksi ko-elusi dua senyawa yang rasio serapannya kebetulan identik pada kedua panjang gelombang tersebut. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi uji kemurnian sudut spektral pada Bab 13.B.</p>
<h4>Kesalahan umum</h4><p>Memakai rasio absorbansi di ekor paling bawah (<5% tinggi puncak) yang didominasi derau garis dasar.</p>
</details>
<details><summary><h3>D. Ekstraksi kanal multigelombang untuk sampel multivitamin/obat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih beberapa panjang gelombang ekstraksi terpisah dalam satu injeksi guna memaksimalkan sensitivitas tiap analit.</p>
<h4>Poin bahasan</h4><ul><li>Pengukuran simultan hingga 4–8 kanal panjang gelombang spesifik pada satu kromatogram DAD</li><li>Penurunan derau dengan menggunakan bandwidth sempit (4 nm) di sekitar $\lambda_{\max}$</li><li>Contoh penerapan: vitamin B2 (266 nm), B6 (290 nm), dan kafein (273 nm)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penguatan sinyal kanal selektif ($G_S$) adalah rasio absorbansi analit pada $\lambda_{\max}$ spesifiknya dibanding absorbansi pada panjang gelombang kompromi tunggal ($\lambda_{\mathrm{umum}}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$G_S = \frac{A(\lambda_{\max})}{A(\lambda_{\mathrm{umum}})}$ ($A(\lambda_{\mathrm{umum}}) > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Asam askorbat memiliki $A(245\,\mathrm{nm}) = 0{,}84\,\mathrm{AU}$ tetapi hanya $A(280\,\mathrm{nm}) = 0{,}12\,\mathrm{AU}$. Memakai kanal $245\,\mathrm{nm}$ dari DAD memberi penguatan sinyal $G_S = 0{,}84 / 0{,}12 = 7{,}0\times$. Latihan: Hitung $G_S$ bila $A(290) = 0{,}55$ dan $A(254) = 0{,}11$.</p>
<h4>Batas Cakupan</h4><p>Jangan mengabaikan verifikasi linearitas kalibrasi terpisah untuk setiap kanal panjang gelombang. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Teknik multigelombang sangat membantu analisis vitamin larut air pada Bab 18.A.</p>
<h4>Kesalahan umum</h4><p>Memakai panjang gelombang acuan (reference wavelength) 360 nm untuk zat warna yang ternyata ikut menyerap di 360 nm.</p>
</details>
<details><summary><h3>E. Penggunaan pustaka spektrum UV dan batas identifikasi kualitatif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pencocokan waktu retensi plus spektrum DAD untuk skrining kualitatif awal.</p>
<h4>Poin bahasan</h4><ul><li>Kombinasi dua informasi ortogonal: waktu retensi relatif dan kecocokan spektrum UV</li><li>Faktor pH dan polaritas pelarut menggeser bentuk spektrum UV senyawa terionisasi</li><li>Spektrum UV saja tidak cukup membuktikan identitas mutlak tanpa standar pembanding atau MS</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selisih waktu retensi relatif ($\Delta\mathrm{RRT}$) dibandingkan terhadap standar acuan pada metode yang sama untuk memperkuat hasil kecocokan spektrum DAD.</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{RRT} = \frac{t_{R,\mathrm{analit}}}{t_{R,\mathrm{std}}}$ ($t_{R,\mathrm{std}} > 0$), lazimnya toleransi $\pm 1\text{–}2\%$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika standar obat memiliki $\mathrm{RRT} = 1{,}00$ ($t_R = 6{,}00$ menit) dan puncak sampel memberi $t_R = 6{,}06$ menit ($\mathrm{RRT} = 1{,}01$, selisih $+1\%$) dengan kemiripan spektrum $996/1000$, maka puncak konsisten sebagai target. Latihan: Tentukan apakah puncak $t_R = 6{,}36$ menit memenuhi toleransi $\pm 2\%$ terhadap $t_{R,\mathrm{std}} = 6{,}00$ menit.</p>
<h4>Batas Cakupan</h4><p>Pustaka spektrum UV harus dibuat pada pH fase gerak serupa dengan sampel. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Identifikasi konfirmasi pada sediaan obat farmasi dibahas lanjut pada Bab 17.A.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan kemiripan spektrum DAD di atas 990 untuk membedakan pasangan enansiomer.</p>
</details>
</details>

<details><summary><h2>Bab 14: Detektor Fluoresensi (FLD) dan Teknik Derivatisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip eksitasi-emisi, efisiensi kuantum, pemadaman (quenching) oksigen, penyesuaian celah/gain, serta derivatisasi pra-kolom dan pasca-kolom untuk asam amino dan obat.</p>
<details><summary><h3>A. Prinsip eksitasi-emisi, pergeseran Stokes, dan sensitivitas FLD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa detektor fluoresensi 100–1000 kali lebih peka dibanding UV-Vis dan menghitung pergeseran Stokes.</p>
<h4>Poin bahasan</h4><ul><li>Pengukuran emisi pada sudut $90^\circ$ terhadap berkas eksitasi menghasilkan latar belakang sangat rendah</li><li>Pergeseran Stokes ($\lambda_{\mathrm{em}} > \lambda_{\mathrm{ex}}$) akibat relaksasi vibrasi sebelum emisi</li><li>Sensitivitas luar biasa bagi senyawa aromatik kaku (PAH, vitamin B2, obat fluorkuinolon)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pergeseran Stokes ($\Delta\tilde{\nu}$) dalam bilangan gelombang menyatakan selisih energi antara puncak eksitasi ($\lambda_{\mathrm{ex}}$) dan puncak emisi ($\lambda_{\mathrm{em}}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta\lambda = \lambda_{\mathrm{em}} - \lambda_{\mathrm{ex}}$ dan $\Delta\tilde{\nu}\,(\mathrm{cm}^{-1}) = 10^7\left(\frac{1}{\lambda_{\mathrm{ex}}} - \frac{1}{\lambda_{\mathrm{em}}}\right)$ ($\lambda$ dalam nm).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Vitamin B2 (riboflavin) dieksitasi pada $\lambda_{\mathrm{ex}} = 450\,\mathrm{nm}$ dan memancarkan emisi di $\lambda_{\mathrm{em}} = 525\,\mathrm{nm}$. Pergeseran panjang gelombangnya $\Delta\lambda = 75\,\mathrm{nm}$ dan $\Delta\tilde{\nu} = 10^7(1/450 - 1/525) = 3175\,\mathrm{cm}^{-1}$. Latihan: Hitung $\Delta\lambda$ dan $\Delta\tilde{\nu}$ untuk triptofan ($\lambda_{\mathrm{ex}} = 280\,\mathrm{nm}, \lambda_{\mathrm{em}} = 350\,\mathrm{nm}$).</p>
<h4>Batas Cakupan</h4><p>Hanya sedikit molekul yang berfluoresensi alami sehingga analit lain memerlukan derivatisasi. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Kepekaan alami FLD dimanfaatkan pada analisis riboflavin Bab 18.B.</p>
<h4>Kesalahan umum</h4><p>Memilih pasangan $\lambda_{\mathrm{ex}}$ dan $\lambda_{\mathrm{em}}$ terlalu dekat sehingga puncak hamburan Rayleigh mengganggu garis dasar.</p>
</details>
<details><summary><h3>B. Hukum intensitas fluoresensi, inner filter effect, dan quenching</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan intensitas emisi pada larutan encer serta mengenali pemadaman oksigen dan efek filter dalam.</p>
<h4>Poin bahasan</h4><ul><li>Pada absorbansi rendah ($A < 0{,}05$), intensitas fluoresensi linier terhadap konsentrasi</li><li>Pada konsentrasi tinggi, penyerapan ulang (inner filter effect) menyebabkan kurva melengkung turun</li><li>Oksigen terlarut dan ion halida berat memadamkan (quench) fluoresensi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada kondisi encer ($2{,}303\varepsilon b C < 0{,}05$), intensitas fluoresensi ($I_f$) proporsional terhadap efisiensi kuantum ($\Phi_f$), intensitas sumber ($I_0$), dan konsentrasi ($C$).</p>
<h4>Rumus &amp; prosedur</h4><p>$I_f = 2{,}303\,k'\,\Phi_f\,I_0\,\varepsilon\,b\,C$ serta persamaan Stern-Volmer $\frac{I_0}{I} = 1 + K_{SV}[Q]$ ($I > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika pemadaman oksigen memiliki $K_{SV} = 0{,}08\,\mathrm{L/mg}$ dan degassing menurunkan $[O_2]$ dari $8{,}0\,\mathrm{mg/L}$ menjadi $1{,}0\,\mathrm{mg/L}$, rasio $I_0/I$ membaik dari $1{,}64$ menjadi $1{,}08$ (sinyal naik $1{,}64/1{,}08 = 1{,}52\times$). Latihan: Hitung penurunan intensitas relatif bila $[Q]$ dinaikkan menjadi $12{,}5\,\mathrm{mg/L}$ pada $K_{SV} = 0{,}08\,\mathrm{L/mg}$.</p>
<h4>Batas Cakupan</h4><p>Jangan mengekstrapolasi kurva FLD melampaui batas linearitas akibat efek inner filter. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Kualitas degassing daring Bab 3.B sangat menentukan kestabilan sinyal FLD.</p>
<h4>Kesalahan umum</h4><p>Mengencerkan sampel berlebih tanpa memperhitungkan kemungkinan penguraian atau perubahan pH.</p>
</details>
<details><summary><h3>C. Efek pH, suhu, dan pelarut terhadap efisiensi kuantum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menstabilkan respons FLD dengan mengontrol pH dapar, suhu sel alir, dan komposisi organik.</p>
<h4>Poin bahasan</h4><ul><li>Perubahan protonasi gugus asam/basa dapat menyalakan atau mematikan fluoresensi drastis</li><li>Kenaikan suhu sel menaikkan tumbukan termal non-radiatif sehingga menurunkan sinyal ($1\text{–}2\%$ per C)</li><li>Penggunaan sel alir bertermostat untuk menjaga reprodusibilitas luas puncak FLD</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio intensitas emisi antar-dua suhu ($I_{T2}/I_{T1}$) menggambarkan sensitivitas termal sinyal fluoresensi (lazimnya turun sekitar $1{,}0\text{–}2{,}0\%$ tiap kenaikan $1^\circ\mathrm{C}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$I(T_2) = I(T_1) [1 - \gamma (T_2 - T_1)]$ (pendekatan linier rentang sempit dengan koefisien suhu $\gamma$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\gamma = 0{,}015\,/^\circ\mathrm{C}$ ($1{,}5\%/^\circ\mathrm{C}$) dan suhu sel FLD bergeser dari $25^\circ\mathrm{C}$ ke $31^\circ\mathrm{C}$ ($\Delta T = 6^\circ\mathrm{C}$), maka sinyal turun menjadi $1 - 0{,}015 \times 6 = 0{,}91$ ($91\%$, rugi $9\%$). Latihan: Hitung penurunan persen bila $\gamma = 0{,}020\,/^\circ\mathrm{C}$ dan $\Delta T = 4^\circ\mathrm{C}$.</p>
<h4>Batas Cakupan</h4><p>Pada elusi gradien, perubahan polaritas organik dapat menggeser panjang gelombang emisi. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Kontrol pH dapar RP-HPLC Bab 7.A ikut mengendalikan efisiensi kuantum analit.</p>
<h4>Kesalahan umum</h4><p>Membandingkan luas puncak sampel FLD pagi dan sore tanpa kontrol suhu kompartemen detektor.</p>
</details>
<details><summary><h3>D. Derivatisasi pra-kolom: OPA, FMOC-Cl, dan AccQ-Tag</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih reagen derivatisasi pra-kolom untuk menambahkan gugus fluorofor pada asam amino sebelum pemisahan C18.</p>
<h4>Poin bahasan</h4><ul><li>OPA (o-ftalaldehida) cepat dan peka untuk asam amino primer namun tidak bereaksi dengan prolin</li><li>FMOC-Cl bereaksi dengan amina primer maupun sekunder (prolin dan hidroksiprolin)</li><li>Penggunaan autosampler terprogram untuk mengontrol waktu reaksi tepat sebelum injeksi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi reaksi derivatisasi ($\%\eta_d$) menyatakan persentase mol analit yang terkonversi menjadi produk berfluorofor ($n_{\mathrm{deriv}}$) dari jumlah mol awal ($n_0 > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\eta_d = \frac{n_{\mathrm{deriv}}}{n_0} \times 100\%$ ($n_0 > 0$, wajib berulang dengan RSD $<2\%$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $100\,\mathrm{nmol}$ glisin direaksikan dengan OPA berlebih dan menghasilkan $94{,}5\,\mathrm{nmol}$ derivat isoindol, maka $\%\eta_d = 94{,}5\%$. Latihan: Tentukan faktor koreksi sinyal jika standar murni hanya mencapai $\%\eta_d = 88\%$ dibanding sampel $92\%$.</p>
<h4>Batas Cakupan</h4><p>Derivat OPA-tioalkohol memiliki stabilitas waktu terbatas sehingga jeda reaksi harus seragam. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Aplikasi langsung derivatisasi OPA/FMOC-Cl diulas pada analisis asam amino Bab 19.B.</p>
<h4>Kesalahan umum</h4><p>Memakai OPA tunggal untuk mengkuantifikasi prolin dan menganggap hasilnya nol.</p>
</details>
<details><summary><h3>E. Derivatisasi pasca-kolom dan pelebaran pita reaktor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan arsitektur reaktor pasca-kolom dan meminimalkan pelebaran pita selama waktu reaksi ($t_r$).</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan analit asli dilakukan terlebih dahulu sebelum dicampur reagen (misal ninhidrin atau OPA)</li><li>Penggunaan kumparan reaktor rajutan (knitted reaction coil) untuk menekan pelebaran aliran laminar</li><li>Keunggulan reprodusibilitas tinggi dan ketidaktergantungan pada matriks sampel</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu tinggal rata-rata di kumparan reaktor pasca-kolom ($t_{\mathrm{reak}}$) ditentukan oleh volume reaktor ($V_r$) dibagi laju alir total gabungan kolom dan pompa reagen ($Q_{\mathrm{kol}} + Q_{\mathrm{reag}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$t_{\mathrm{reak}} = \frac{V_r}{Q_{\mathrm{kol}} + Q_{\mathrm{reag}}}$ ($Q_{\mathrm{kol}} + Q_{\mathrm{reag}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom berjalan pada $Q_{\mathrm{kol}} = 0{,}60\,\mathrm{mL/menit}$ dan pompa reagen menambahkan $Q_{\mathrm{reag}} = 0{,}40\,\mathrm{mL/menit}$ ($Q_{\mathrm{tot}} = 1{,}00\,\mathrm{mL/menit}$). Agar $t_{\mathrm{reak}} = 0{,}50$ menit ($30$ detik), dibutuhkan reaktor bervolume $V_r = 0{,}50\,\mathrm{mL}$ ($500\,\mu\mathrm{L}$). Latihan: Hitung $t_{\mathrm{reak}}$ jika $Q_{\mathrm{kol}}$ dinaikkan ke $1{,}00\,\mathrm{mL/menit}$ pada $V_r$ tetap.</p>
<h4>Batas Cakupan</h4><p>Fluktuasi pulsa pompa reagen langsung menimbulkan derau periodik pada sinyal detektor. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Derivatisasi pasca-kolom ninhidrin pada IEC merupakan metode klasik asam amino Bab 19.A.</p>
<h4>Kesalahan umum</h4><p>Memakai pipa lurus polos bervolume besar sebagai reaktor sehingga resolusi puncak hancur.</p>
</details>
<details><summary><h3>F. Pengaturan PMT gain, lebar celah, dan pemrograman panjang gelombang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengoptimalkan pengaturan photomultiplier tube (PMT) gain tanpa memotong puncak utama.</p>
<h4>Poin bahasan</h4><ul><li>Kenaikan gain PMT memperbesar sinyal analit sekaligus derau elektronik secara proporsional</li><li>Pemrograman perubahan pasangan $\lambda_{\mathrm{ex}}/\lambda_{\mathrm{em}}$ selama satu lari kromatogram</li><li>Pemeriksaan kejenuhan puncak agar berada di bawah batas voltase maksimum ADC</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio penguatan dinamis FLD ($G_{\mathrm{PMT}}$) membandingkan kenaikan tinggi sinyal terhadap kenaikan derau garis dasar pada tingkat tegangan PMT berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{S/N}_{\mathrm{rel}} = \frac{(S/N)_{\mathrm{gain2}}}{(S/N)_{\mathrm{gain1}}}$ (pilih gain terendah yang sudah memberi $\mathrm{S/N} \ge 10$ di LOQ tanpa saturasi di ULOQ).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada gain 10, LOQ memberi $S = 120$ dan $N = 6$ ($\mathrm{S/N} = 20$). Menaikkan ke gain 14 meningkatkan $S = 1920$ dan $N = 120$ ($\mathrm{S/N} = 16$, lebih rendah dan ULOQ berisiko terpotong). Pilih gain 10. Latihan: Tentukan pilihan gain terbaik bila gain 8 memberi $\mathrm{S/N} = 12$ dan gain 12 memberi $\mathrm{S/N} = 18$ tanpa saturasi.</p>
<h4>Batas Cakupan</h4><p>Hindari memprogram pergantian $\lambda$ tepat di tengah waktu elusi puncak analit. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Kriteria penerimaan LOQ berbasis S/N dibahas pada validasi Bab 20.C.</p>
<h4>Kesalahan umum</h4><p>Memaksimalkan PMT gain ke angka tertinggi untuk semua sampel hingga puncak utama terpotong datar.</p>
</details>
</details>

<details><summary><h2>Bab 15: Detektor Pelengkap HPLC dan Batas Cakupan UHPLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan detektor indeks bias (RID), konduktivitas, hamburan cahaya evaporatif (ELSD), elektrokimia, serta mempertegas batas cakupan terhadap UHPLC (dibahas di Buku 05).</p>
<details><summary><h3>A. Detektor indeks bias diferensial (RID) untuk analit tanpa kromofor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara kerja sel diferensial RID, syarat suhu tetap, dan ketidakcocokannya dengan elusi gradien.</p>
<h4>Poin bahasan</h4><ul><li>Detektor universal untuk gula, alkohol, lemak, dan polimer yang tak menyerap UV</li><li>Pengukuran selisih indeks bias ($\Delta n$) antara sel sampel dan sel referensi statis</li><li>Hanya dapat digunakan pada mode isokratik dengan kontrol suhu ketat ($\pm 0{,}01^\circ\mathrm{C}$)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Respons detektor indeks bias ($\Delta n$) proporsional terhadap konsentrasi massa analit ($C$) dan selisih indeks bias analit terhadap pelarut ($dn/dC$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta n = \left(\frac{dn}{dC}\right) C$ (dalam satuan RIU, dengan batas deteksi khas $10^{-6}\text{–}10^{-7}$ RIU).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sukrosa dalam air memiliki $dn/dC \approx 0{,}142\,\mathrm{mL/g}$. Pada konsentrasi puncak $C = 5{,}0 \times 10^{-4}\,\mathrm{g/mL}$ ($500\,\mathrm{mg/L}$), diperoleh $\Delta n = 0{,}142 \times 5{,}0 \times 10^{-4} = 7{,}1 \times 10^{-5}$ RIU. Latihan: Hitung $\Delta n$ bila konsentrasi sukrosa diturunkan menjadi $100\,\mathrm{mg/L}$.</p>
<h4>Batas Cakupan</h4><p>Sensitivitas RID sekitar 100 kali lebih rendah dibanding UV dan tidak kompatibel dengan elusi gradien. Sumber: Skoog dkk. (2018).</p>
<h4>Keterkaitan</h4><p>Detektor RID merupakan pasangan standar untuk kalibrasi polimer GPC Bab 11.D.</p>
<h4>Kesalahan umum</h4><p>Menjalankan program gradien komposisi pelarut memakai detektor RID.</p>
</details>
<details><summary><h3>B. Detektor konduktivitas dan elektrokimia (ECD) selektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan aplikasi detektor konduktivitas untuk ion anorganik dan detektor amperometrik untuk katekolamin.</p>
<h4>Poin bahasan</h4><ul><li>Konduktivitas mengukur hantaran listrik ion ($\kappa$) di dalam sel bertermoskop</li><li>Supresor menurunkan konduktivitas latar eluen sehingga meningkatkan rasio S/N</li><li>Detektor elektrokimia amperometrik sangat peka bagi senyawa mudah teroksidasi/tereduksi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konduktivitas jenis larutan ($\kappa$, $\mathrm{S/cm}$) merupakan penjumlahan hasil kali konsentrasi molar ion ($c_i$) dan konduktivitas molar ioniknya ($\Lambda_i$) dibagi faktor volume.</p>
<h4>Rumus &amp; prosedur</h4><p>$\kappa = \frac{1}{1000}\sum_i |z_i| c_i \lambda_i$ ($c_i$ dalam $\mathrm{mol/L}$, $\lambda_i$ dalam $\mathrm{S\cdot cm^2\,mol^{-1}}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika larutan $\mathrm{NaCl}$ memiliki konsentrasi $c = 1{,}0 \times 10^{-4}\,\mathrm{mol/L}$ ($0{,}1\,\mathrm{mM}$) dengan $\Lambda_{m,NaCl} \approx 126\,\mathrm{S\cdot cm^2\,mol^{-1}}$, maka $\kappa = 126 \times 10^{-4} / 1000 = 1{,}26 \times 10^{-5}\,\mathrm{S/cm}$ ($12{,}6\,\mu\mathrm{S/cm}$). Latihan: Hitung $\kappa$ untuk $\mathrm{NaCl}$ $0{,}5\,\mathrm{mM}$.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai dapar garam pekat berlatar tinggi tanpa supresor pada deteksi konduktivitas. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Pasangan kolom IEC anorganik yang menggunakan konduktivitas dibahas pada Bab 9.D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan elektrode elektrokimia pada potensial berlebih sehingga terjadi oksidasi pelarut air.</p>
</details>
<details><summary><h3>C. Detektor hamburan cahaya evaporatif (ELSD) dan CAD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara kerja nebulisasi-evaporasi ELSD untuk lipid/saponin non-volatil dan sifat kurva kalibrasi non-liniernya.</p>
<h4>Poin bahasan</h4><ul><li>Menguapkan fase gerak volatil hingga menyisakan partikel mikro analit yang menghamburkan cahaya</li><li>Kompatibel penuh dengan elusi gradien namun wajib memakai dapar volatil (asam format, amonium asetat)</li><li>Respons massa mengikuti hukum pangkat ($A = a \cdot m^b$) sehingga kalibrasi log-log diperlukan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Respons detektor hamburan cahaya evaporatif (ELSD) dihubungkan dengan massa analit ($m > 0$) melalui hukum pangkat $A = a \cdot m^b$ dengan eksponen khas $b \approx 1{,}2\text{–}1{,}8$.</p>
<h4>Rumus &amp; prosedur</h4><p>$\log A = \log a + b \log m$ ($m > 0, A > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $b = 1{,}50$, menggandakan massa sampel ($m_2/m_1 = 2{,}0$) menaikkan luas puncak ELSD sebesar $2{,}0^{1{,}50} = 2{,}83\times$ (bukan $2{,}0\times$). Latihan: Hitung faktor kenaikan luas puncak bila massa dinaikkan $4\times$ pada $b = 1{,}40$.</p>
<h4>Batas Cakupan</h4><p>Dilarang keras memakai dapar fosfat atau natrium klorida non-volatil pada ELSD. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>ELSD menjadi pelengkap ideal ketika analit lipid/vitamin tak memiliki kromofor UV Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memakai regresi linier satu titik pada data ELSD sehingga kadar sampel meleset jauh.</p>
</details>
<details><summary><h3>D. Matriks seleksi detektor HPLC berdasarkan sifat analit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih detektor paling sesuai dari UV-Vis, DAD, FLD, RID, atau ELSD berdasarkan sifat kromofor dan volatilitas.</p>
<h4>Poin bahasan</h4><ul><li>Analit berkromofor UV: pilih UV-Vis/DAD sebagai opsi utama paling tangguh dan linier</li><li>Analit berfluoresensi atau terderivatisasi: pilih FLD untuk sensitivitas sub-ppb</li><li>Analit tanpa kromofor non-volatil: pilih RID (isokratik) atau ELSD (gradien)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kelayakan detektor ditentukan oleh rasio konsentrasi kuantifikasi target ($C_{\mathrm{LOQ}}$) terhadap batas kuantifikasi instrumen ($\mathrm{LOQ}_{\mathrm{det}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$R_{\mathrm{kelayakan}} = \frac{C_{\mathrm{LOQ}}}{\mathrm{LOQ}_{\mathrm{det}}} \ge 1{,}0$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kuantifikasi obat pada $C_{\mathrm{LOQ}} = 0{,}05\,\mu\mathrm{g/mL}$, FLD ($\mathrm{LOQ}_{\mathrm{det}} = 0{,}002\,\mu\mathrm{g/mL}$) memberi $R = 25 \ge 1$ (sangat layak), sedangkan RID ($\mathrm{LOQ}_{\mathrm{det}} = 10\,\mu\mathrm{g/mL}$) memberi $R = 0{,}005$ (tidak layak). Latihan: Evaluasi UV-Vis ($\mathrm{LOQ}_{\mathrm{det}} = 0{,}02\,\mu\mathrm{g/mL}$) untuk target $0{,}10\,\mu\mathrm{g/mL}$.</p>
<h4>Batas Cakupan</h4><p>Evaluasi akhir harus selalu mempertimbangkan interferensi matriks sampel. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Pemilihan detektor ini mengarahkan studi kasus Bab 17, Bab 18, dan Bab 19.</p>
<h4>Kesalahan umum</h4><p>Memaksa penggunaan UV-Vis 190 nm untuk gula murni tanpa mencoba RID atau derivatisasi.</p>
</details>
<details><summary><h3>E. Batas cakupan HPLC konvensional terhadap UHPLC (Buku 05)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan rentang tekanan, ukuran partikel, dan spesifikasi instrumen HPLC konvensional dibanding UHPLC.</p>
<h4>Poin bahasan</h4><ul><li>Buku 02 berfokus pada HPLC konvensional ($P_{\max} \le 400\,\mathrm{bar}$, partikel $d_p = 3\text{–}5\,\mu\mathrm{m}$)</li><li>Sistem tekanan sangat tinggi ($>600\text{–}1500\,\mathrm{bar}$) dan partikel sub-2 um dibahas khusus di Buku 05</li><li>Evaluasi kebutuhan volume ekstra-kolom minimal saat kelak bermigrasi ke metode cepat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kenaikan tekanan balik teoretis ($\Delta P_2 / \Delta P_1$) saat beralih dari partikel HPLC konvensional ($d_{p1}$) ke partikel kecil ($d_{p2} > 0$) berbanding terbalik dengan kuadrat ukuran partikel (hukum Darcy-Kozeny Bab 2.E).</p>
<h4>Rumus &amp; prosedur</h4><p>$\frac{\Delta P_2}{\Delta P_1} = \left(\frac{d_{p1}}{d_{p2}}\right)^2$ ($d_{p2} > 0$, pada $L, \eta, u$ sama).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom $d_{p1} = 5{,}0\,\mu\mathrm{m}$ berjalan pada $100$ bar. Peralihan ke partikel sub-2 um ($d_{p2} = 1{,}7\,\mu\mathrm{m}$) menaikkan tekanan menjadi $100 \times (5{,}0/1{,}7)^2 = 865$ bar (melampaui batas HPLC 400 bar; masuk ranah Buku 05). Latihan: Hitung tekanan balik jika beralih dari $5{,}0\,\mu\mathrm{m}$ ($100$ bar) ke $3{,}0\,\mu\mathrm{m}$.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas instrumentasi UHPLC, pemanasan gesekan kolom sub-2 um, atau transfer UHPLC rinci (dibahas di Buku 05). Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Batas tekanan pompa HPLC konvensional telah ditetapkan pada Bab 2.E dan Bab 3.A.</p>
<h4>Kesalahan umum</h4><p>Memasang kolom sub-2 um panjang ke pompa HPLC berbatas 400 bar.</p>
</details>
</details>

<details><summary><h2>Bab 16: Strategi Pengembangan Metode dan Uji Ketahanan (Robustness)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas alur sistematis pengembangan metode HPLC, skrining selektivitas awal, desain faktorial ketahanan, dan kriteria penerimaan akhir.</p>
<details><summary><h3>A. Alur sistematis pengembangan metode dan profil target (ATP)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun target analitik metode (ATP) mencakup resolusi, waktu lari, rentang linier, dan batas deteksi.</p>
<h4>Poin bahasan</h4><ul><li>Definisi sifat fisikokimia analit: massa molar, $\mathrm{p}K_a$, $\log P$, kelarutan, dan kromofor UV</li><li>Penentuan mode kromatografi (RP-HPLC, NP-HPLC, IEC, SEC) berdasarkan sifat analit</li><li>Penetapan kriteria mutu awal: $R_s \ge 2{,}0$, $T \le 1{,}5$, $k \in [2, 10]$, waktu lari efisien</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas ruang desain metode ($\mathrm{MODR}$) adalah kombinasi rentang parameter (pH, suhu, $\phi$, $t_G$) yang seluruhnya memenuhi kriteria resolusi dan bentuk puncak.</p>
<h4>Rumus &amp; prosedur</h4><p>Kriteria kelayakan dasar: $R_{s,\min} \ge 2{,}0$, $0{,}8 \le T \le 1{,}5$, dan $2 \le k_{\mathrm{awal}} \le 10$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika uji skrining awal memberi pasangan puncak kritis $R_s = 1{,}35$ pada $k_1 = 0{,}8$ (terlalu cepat), optimasi diprioritaskan pada penurunan $\phi$ organik untuk menggeser $k$ ke rentang $2\text{–}5$ sebelum memperpanjang kolom. Latihan: Tentukan prioritas penyesuaian bila $k_1 = 4{,}5$, $k_2 = 4{,}6$, dan $N = 12000$.</p>
<h4>Batas Cakupan</h4><p>Jangan melompat ke optimasi kolom panjang sebelum sifat $\mathrm{p}K_a$ dan kelarutan sampel dipastikan. Sumber: Snyder dkk. (1997).</p>
<h4>Keterkaitan</h4><p>Variabel kontrol utama mengacu pada persamaan resolusi Purnell Bab 1.D.</p>
<h4>Kesalahan umum</h4><p>Langsung mengembangkan metode secara coba-coba tanpa menetapkan batas penerimaan ATP tertulis.</p>
</details>
<details><summary><h3>B. Skrining selektivitas awal: kolom, pH, dan pelarut organik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang matriks skrining ringkas (2x2x2) untuk menemukan kondisi pemisahan paling selektif.</p>
<h4>Poin bahasan</h4><ul><li>Pengujian cepat 2 jenis kolom ortogonal (C18 vs fenil atau polar-embedded)</li><li>Pengujian 2 tingkat pH dapar (misal pH 2,5 vs pH 7,0 pada kolom stabil basa)</li><li>Pengujian 2 pengubah organik (asetonitril vs metanol) memakai gradien pengintai (scouting gradient)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persentase perubahan selektivitas ($\%\Delta\alpha$) mengukur dampak penggantian parameter terhadap pemisahan dua puncak kritis ($\alpha_{\mathrm{awal}} > 1$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\Delta\alpha = \frac{\alpha_{\mathrm{baru}} - \alpha_{\mathrm{awal}}}{\alpha_{\mathrm{awal}} - 1} \times 100\%$ ($\alpha_{\mathrm{awal}} > 1$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti asetonitril ($\alpha_{\mathrm{awal}} = 1{,}05$) ke metanol ($\alpha_{\mathrm{baru}} = 1{,}20$) memperluas selisih $\alpha - 1$ sebesar $(1{,}20 - 1{,}05) / 0{,}05 \times 100\% = +300\%$. Latihan: Evaluasi $\%\Delta\alpha$ bila penggantian kolom menaikkan $\alpha$ dari $1{,}08$ menjadi $1{,}16$.</p>
<h4>Batas Cakupan</h4><p>Pastikan pH skrining berada dalam rentang aman spesifikasi kolom Bab 5.D. Sumber: Snyder dkk. (1997).</p>
<h4>Keterkaitan</h4><p>Pengaturan pH dan pengubah organik telah dibahas pada Bab 7.A dan Bab 7.B.</p>
<h4>Kesalahan umum</h4><p>Hanya mengubah laju alir ketika dua puncak ko-elusi pada $\alpha = 1{,}00$.</p>
</details>
<details><summary><h3>C. Transisi scouting gradient ke elusi isokratik atau gradien teroptimasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memutuskan pilihan mode isokratik versus gradien berdasarkan lebar sebaran waktu elusi sampel.</p>
<h4>Poin bahasan</h4><ul><li>Aturan 25%: bila $\Delta t_R / t_G < 0{,}25$, metode isokratik lebih sederhana dan cepat</li><li>Bila $\Delta t_R / t_G \ge 0{,}40$, gunakan metode gradien untuk menjaga ketajaman seluruh puncak</li><li>Optimasi titik mulai dan akhir gradien agar tak ada waktu kosong berlebih</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio rentang elusi ($f_G$) adalah perbandingan jarak waktu antara puncak terakhir dan pertama ($\Delta t_R$) terhadap durasi total gradien pengintai ($t_G > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$f_G = \frac{t_{R,\mathrm{akhir}} - t_{R,\mathrm{awal}}}{t_G}$ ($t_G > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada gradien pengintai $t_G = 20{,}0$ menit, puncak pertama keluar di $t_R = 4{,}0$ menit dan terakhir di $t_R = 7{,}6$ menit ($\Delta t_R = 3{,}6$ menit). Maka $f_G = 3{,}6 / 20{,}0 = 0{,}18 < 0{,}25$ (disarankan pindah ke isokratik). Latihan: Tentukan mode yang disarankan bila $t_{R,\mathrm{awal}} = 3{,}0$ menit dan $t_{R,\mathrm{akhir}} = 14{,}0$ menit pada $t_G = 20{,}0$ menit.</p>
<h4>Batas Cakupan</h4><p>Jangan memilih isokratik bila sampel mengandung pengotor sangat nonpolar yang menumpuk di kolom. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Optimasi parameter gradien ($k^*$) dilanjutkan memakai rumus Bab 7.C.</p>
<h4>Kesalahan umum</h4><p>Memaksa mode isokratik untuk sampel 10 zat ber-$\log P$ tersebar dari $-1$ hingga $+5$.</p>
</details>
<details><summary><h3>D. Uji ketahanan (robustness) dengan desain faktorial fraksional</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung efek utama variasi kecil parameter (pH, suhu, laju alir, %B) terhadap resolusi pasangan kritis.</p>
<h4>Poin bahasan</h4><ul><li>Variasi kecil terencana: suhu ($\pm 2^\circ\mathrm{C}$), laju alir ($\pm 0{,}1\,\mathrm{mL/menit}$), pH ($\pm 0{,}1$), organik ($\pm 2\%$)</li><li>Penggunaan desain Plackett-Burman atau faktorial dua tingkat untuk efisiensi jumlah injeksi</li><li>Penentuan batas toleransi ketat pada SOP bila suatu faktor sangat berpengaruh</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efek utama suatu faktor ($E_X$) pada desain dua tingkat adalah selisih rata-rata respons pada level tinggi ($\bar{Y}_{+}$) terhadap rata-rata pada level rendah ($\bar{Y}_{-}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$E_X = \bar{Y}_{+} - \bar{Y}_{-}$ (dinilai signifikan bila $|E_X|$ melebihi batas variasi acak SST).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji robustness pH ($\pm 0{,}1$), rata-rata resolusi di pH $3{,}1$ adalah $\bar{Y}_+ = 2{,}40$ dan di pH $2{,}9$ adalah $\bar{Y}_- = 1{,}80$. Efek utama $E_{\mathrm{pH}} = 2{,}40 - 1{,}80 = +0{,}60$ (sangat sensitif; kontrol pH SOP harus ketat). Latihan: Hitung $E_T$ bila suhu $28^\circ\mathrm{C}$ memberi rata-rata $R_s = 2{,}15$ dan suhu $32^\circ\mathrm{C}$ memberi $R_s = 2{,}09$.</p>
<h4>Batas Cakupan</h4><p>Jangan hanya menguji ketahanan satu faktor dalam satu waktu karena mengabaikan interaksi antar-variabel. Sumber: Snyder dkk. (1997).</p>
<h4>Keterkaitan</h4><p>Hasil uji ketahanan dituangkan ke dalam kriteria SST Bab 20.A.</p>
<h4>Kesalahan umum</h4><p>Melakukan uji robustness hanya pada standar murni tanpa menyertakan produk degradasi atau matriks sampel.</p>
</details>
<details><summary><h3>E. Dokumentasi siklus hidup metode dan pengendalian perubahan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun catatan batas operasi terbukti (PAR) untuk mendukung pemeliharaan dan transfer metode jangka panjang.</p>
<h4>Poin bahasan</h4><ul><li>Pencatatan rentang dapat diterima yang telah teruji (Proven Acceptable Range)</li><li>Verifikasi perubahan batch kolom memakai minimal dua lot silika berbeda</li><li>Pencatatan rasio volume re-ekuilibrasi, pelarut bilas jarum, dan merek kolom referensi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Margin keamanan resolusi ($\Delta R_{s,\mathrm{aman}}$) adalah selisih antara resolusi terendah pada seluruh kondisi tepi uji robustness ($R_{s,\min}$) dan ambang spesifikasi minimum ($R_{s,\mathrm{batas}}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\Delta R_{s,\mathrm{aman}} = R_{s,\min} - R_{s,\mathrm{batas}}$ (syarat $\Delta R_{s,\mathrm{aman}} \ge 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika batas penerimaan metode $R_{s,\mathrm{batas}} = 1{,}50$ dan resolusi terendah selama seluruh uji ketahanan dan lot kolom berbeda adalah $R_{s,\min} = 1{,}95$, maka margin keamanannya $+0{,}45$ (tangguh). Latihan: Tentukan status ketahanan bila $R_{s,\min} = 1{,}38$ terhadap $R_{s,\mathrm{batas}} = 1{,}50$.</p>
<h4>Batas Cakupan</h4><p>Perubahan parameter di luar PAR memerlukan validasi ulang parsial atau penuh. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Prosedur validasi formal dan transfer metode dirinci pada Bab 20.</p>
<h4>Kesalahan umum</h4><p>Tidak mencantumkan nomor katalog kolom spesifik dan merek reagen dalam draf SOP akhir.</p>
</details>
</details>

<details><summary><h2>Bab 17: Aplikasi Analisis Obat dan Uji Stabilitas Farmasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penetapan kadar bahan aktif obat (API), uji degradasi paksa (forced degradation), kesetimbangan massa, profil cemaran, dan uji disolusi.</p>
<details><summary><h3>A. Penetapan kadar (assay) bahan aktif obat (API)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persen kadar label bahan aktif obat dari respons luas puncak HPLC dibandingkan baku pembanding.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan baku pembanding tersertifikasi (CRM/USP/EP RS) dengan kemurnian diketahui</li><li>Koreksi potensi baku pembanding, kadar air, dan faktor pengenceran sampel</li><li>Target penerimaan kadar sediaan jadi lazimnya 90–110% atau 95–105% klaim label</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen kadar label ($\%\mathrm{Assay}$) membandingkan rasio luas sampel terhadap standar dikalikan rasio konsentrasi standar terhadap nominal sampel serta potensi baku pembanding ($P_{\mathrm{std}}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\mathrm{Assay} = \frac{A_s}{A_{\mathrm{std}}} \cdot \frac{C_{\mathrm{std}}}{C_{s,\mathrm{nom}}} \cdot P_{\mathrm{std}}$ ($A_{\mathrm{std}}, C_{s,\mathrm{nom}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tablet klaim $500\,\mathrm{mg}$ dilarutkan hingga konsentrasi nominal $C_{s,\mathrm{nom}} = 100{,}0\,\mu\mathrm{g/mL}$ ($A_s = 1485000$). Baku pembanding $C_{\mathrm{std}} = 100{,}0\,\mu\mathrm{g/mL}$ ($P_{\mathrm{std}} = 99{,}5\%$) memberi $A_{\mathrm{std}} = 1500000$. Maka $\%\mathrm{Assay} = (1485000/1500000) \times 1 \times 99{,}5\% = 98{,}5\%$. Latihan: Hitung $\%\mathrm{Assay}$ bila $A_s = 1530000$ pada kondisi sama.</p>
<h4>Batas Cakupan</h4><p>Jangan melupakan koreksi kadar air/volatil baku pembanding bila tercantum pada sertifikat analisis. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Validasi akurasi dan presisi assay farmasi dibahas pada Bab 20.B.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan kemurnian standar selalu 100,0% tanpa memeriksa sertifikat lote.</p>
</details>
<details><summary><h3>B. Uji stabilitas paksa (forced degradation) dan kesetimbangan massa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang kondisi stres terkendali (asam, basa, oksidasi, termal, fotolisis) dan menghitung mass balance.</p>
<h4>Poin bahasan</h4><ul><li>Target degradasi ideal berkisar 5–20% untuk mencegah degradasi sekunder berlebihan</li><li>Evaluasi kemurnian puncak obat utama memakai detektor DAD (Bab 13.B)</li><li>Verifikasi kesetimbangan massa (95–105%) antara obat tersisa dan total produk degradasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesetimbangan massa ($\%\mathrm{MB}$) pada uji stabilitas paksa adalah penjumlahan persen kadar obat tersisa ($\%\mathrm{API}$) dan persen total produk degradasi ($\%\mathrm{Deg}$) dibagi kadar awal tanpa stres ($\%\mathrm{API}_0 > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\mathrm{MB} = \frac{\%\mathrm{API}_{\mathrm{stres}} + \%\mathrm{Deg}_{\mathrm{stres}}}{\%\mathrm{API}_{\mathrm{kontrol}}} \times 100\%$ ($\%\mathrm{API}_{\mathrm{kontrol}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel kontrol memberi $100{,}0\%$. Setelah stres oksidasi $\mathrm{H_2O_2}$, obat tersisa $86{,}0\%$ dan total degradan terukur $12{,}5\%$. Maka $\%\mathrm{MB} = (86{,}0 + 12{,}5)/100{,}0 \times 100\% = 98{,}5\%$ (memenuhi batas 95–105%). Latihan: Interpretasikan kondisi bila $\%\mathrm{API} = 82\%$ tetapi $\%\mathrm{Deg}$ hanya $4\%$.</p>
<h4>Batas Cakupan</h4><p>Jika $\%\mathrm{MB}$ di bawah $95\%$, mungkin terdapat degradan tak menyerap UV atau hilang menguap. Sumber: Snyder dkk. (1997).</p>
<h4>Keterkaitan</h4><p>Uji kemurnian puncak DAD Bab 13.B wajib menyertai setiap kondisi stres.</p>
<h4>Kesalahan umum</h4><p>Memaksa degradasi hingga 80% sehingga menghasilkan degradan sekunder yang tak pernah muncul di rak simpan.</p>
</details>
<details><summary><h3>C. Kuantifikasi cemaran terkait (related substances) dan RRF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persen cemaran farmasi memakai larutan standar encer dan faktor respons relatif (RRF).</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan faktor respons relatif (RRF) bila absorptivitas cemaran berbeda dari API</li><li>Evaluasi batas pelaporan (reporting threshold, umumnya 0,05–0,10%)</li><li>Verifikasi sinyal-terhadap-derau LOQ pada tingkat di bawah batas pelaporan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen cemaran terkoreksi ($\%\mathrm{Imp}$) dihitung dari luas puncak cemaran ($A_{\mathrm{imp}}$), luas puncak larutan standar encer API ($A_{\mathrm{std}}$), faktor pengenceran, dan faktor respons relatif ($\mathrm{RRF} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\mathrm{Imp} = \frac{A_{\mathrm{imp}}}{A_{\mathrm{std}} \cdot \mathrm{RRF}} \cdot \frac{C_{\mathrm{std}}}{C_{s,\mathrm{nom}}} \times 100\%$ ($A_{\mathrm{std}}, \mathrm{RRF}, C_{s,\mathrm{nom}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $C_{s,\mathrm{nom}} = 1000\,\mu\mathrm{g/mL}$, standar API encer $C_{\mathrm{std}} = 1{,}0\,\mu\mathrm{g/mL}$ ($0{,}1\%$) memberi $A_{\mathrm{std}} = 15000$, dan puncak cemaran ($\mathrm{RRF} = 0{,}80$) memberi $A_{\mathrm{imp}} = 24000$, maka $\%\mathrm{Imp} = [24000 / (15000 \times 0{,}80)] \times (1{,}0/1000) \times 100\% = 0{,}20\%$. Latihan: Hitung $\%\mathrm{Imp}$ bila $\mathrm{RRF} = 1{,}25$ pada data luas sama.</p>
<h4>Batas Cakupan</h4><p>Jika $\mathrm{RRF}$ belum diketahui dan berada di rentang 0,8–1,2, cemaran umumnya dihitung sebagai $\mathrm{RRF} = 1{,}0$. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Penetapan LOQ untuk cemaran terkait mengikuti rumus validasi Bab 20.C.</p>
<h4>Kesalahan umum</h4><p>Memakai faktor $\mathrm{RRF}$ terbalik (mengali alih-alih membagi) sehingga kadar cemaran meleset.</p>
</details>
<details><summary><h3>D. Analisis sampel uji disolusi tablet dan pengaruh matriks eksipien</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persen zat aktif terlarut ($Q$) pada setiap titik waktu uji disolusi menggunakan HPLC.</p>
<h4>Poin bahasan</h4><ul><li>Penyaringan sampel medium disolusi memakai membran 0,45 um dan buang filtrat awal</li><li>Evaluasi potensi adsorpsi zat aktif obat pada bahan membran filter (nilon, PTFE, PVDF)</li><li>Penggunaan kolom pendek (50–100 mm) agar ratusan sampel disolusi cepat diproses</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen obat terdisolusi ($\%D$) adalah perbandingan total massa obat dalam volume medium ($V_{\mathrm{med}}$) terhadap dosis label tablet ($M_{\mathrm{label}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%D = \frac{C_{\mathrm{ukur}} \cdot V_{\mathrm{med}}}{M_{\mathrm{label}}} \times 100\%$ ($M_{\mathrm{label}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tablet $100\,\mathrm{mg}$ dilarutkan dalam $V_{\mathrm{med}} = 900\,\mathrm{mL}$ ($0{,}90\,\mathrm{L}$). Pada menit ke-30, HPLC mengukur $C_{\mathrm{ukur}} = 95{,}0\,\mathrm{mg/L}$ ($0{,}095\,\mathrm{mg/mL}$). Maka $\%D = (95{,}0 \times 0{,}90 / 100) \times 100\% = 85{,}5\%$. Latihan: Hitung $\%D$ jika dosis tablet $250\,\mathrm{mg}$ dan $C_{\mathrm{ukur}} = 240\,\mathrm{mg/L}$ dalam $900\,\mathrm{mL}$.</p>
<h4>Batas Cakupan</h4><p>Jika medium disolusi mengandung surfaktan (SDS), pastikan pembersihan kolom lebih ketat agar tak menumpuk. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Perhatikan efek kekuatan pelarut medium bila mengandung surfaktan atau organik Bab 4.B.</p>
<h4>Kesalahan umum</h4><p>Mengambil filtrat pertama 1 mL tanpa membuang volume awal sehingga nilai disolusi tampak rendah akibat adsorpsi filter.</p>
</details>
<details><summary><h3>E. Kesetaraan kolerasi profil disolusi dan pencegahan carryover eksipien</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi pemulihan standar terhadap matriks plasebo dan menjaga ketahanan kolom pada injeksi beruntun.</p>
<h4>Poin bahasan</h4><ul><li>Pengujian spesifisitas terhadap plasebo/eksipien agar tak ada puncak pengganggu di $t_R$ API</li><li>Evaluasi pencucian sampel plasebo guna mendeteksi penumpukan eksipien hidrofobik</li><li>Penggunaan kolom pelindung pada antrean ratusan sampel rutin industri farmasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen interferensi plasebo ($\%I_{\mathrm{pl}}$) adalah rasio luas puncak pengganggu pada waktu retensi API dalam larutan plasebo ($A_{\mathrm{pl}}$) terhadap luas standar API ($A_{\mathrm{API}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%I_{\mathrm{pl}} = \frac{A_{\mathrm{pl}}}{A_{\mathrm{API}}} \times 100\%$ ($A_{\mathrm{API}} > 0$, syarat umum $< 0{,}5\text{–}1{,}0\%$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika larutan standar API memberi $A_{\mathrm{API}} = 1200000$ dan larutan plasebo pada waktu retensi sama memberi $A_{\mathrm{pl}} = 3600$, maka $\%I_{\mathrm{pl}} = (3600 / 1200000) \times 100\% = 0{,}30\%$ (lulus syarat $<0{,}5\%$). Latihan: Evaluasi status spesifisitas jika $A_{\mathrm{pl}} = 15000$ pada $A_{\mathrm{API}} = 1000000$.</p>
<h4>Batas Cakupan</h4><p>Uji spesifisitas plasebo tidak menggantikan uji degradasi paksa Bab 17.B. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Perlindungan kolom dari eksipien mengikuti panduan guard column Bab 5.E.</p>
<h4>Kesalahan umum</h4><p>Melewatkan injeksi larutan plasebo dan pelarut blanko pada validasi spesifisitas sediaan baru.</p>
</details>
</details>

<details><summary><h2>Bab 18: Aplikasi Analisis Vitamin Larut Air dan Larut Lemak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas analisis vitamin kelompok B dan C memakai RP-HPLC/C18-AQ serta IPC, plus vitamin A, D, E, dan K memakai RP-HPLC non-aqueous maupun NP-HPLC.</p>
<details><summary><h3>A. Pemisahan vitamin larut air (C, B1, B2, B3, B6) dengan C18-AQ</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih kolom tahan air 100% dan saluran deteksi DAD multigelombang untuk campuran vitamin larut air.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan kolom C18-AQ untuk menahan asam askorbat (C) dan niasin (B3) tanpa phase collapse</li><li>Kanal UV optimal: C (245 nm), B1 (246 nm), B2 (266 nm), B3 (261 nm), B6 (290 nm)</li><li>Penggunaan dapar pH asam (pH 2,5–3,5) dan pencegahan oksidasi vitamin C</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen stabilitas penyimpanan larutan vitamin C ($\%\mathrm{Stab}$) adalah rasio kadar sampel setelah waktu simpan $t$ ($C_t$) terhadap kadar awal segar ($C_0 > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\mathrm{Stab} = \frac{C_t}{C_0} \times 100\%$ ($C_0 > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Larutan standar asam askorbat segar memberi $C_0 = 50{,}0\,\mu\mathrm{g/mL}$. Setelah dibiarkan 12 jam di autosampler suhu ruang tanpa pendingin, kadar turun menjadi $C_t = 44{,}0\,\mu\mathrm{g/mL}$, sehingga $\%\mathrm{Stab} = 88{,}0\%$ (teroksidasi $12\%$). Latihan: Hitung penurunan persen bila $C_t = 48{,}5\,\mu\mathrm{g/mL}$ saat disimpan dalam vial gelap $4^\circ\mathrm{C}$.</p>
<h4>Batas Cakupan</h4><p>Gunakan vial amber dan tambahkan antioksidan stabilisator seperti asam metafosfat. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Ketahanan kolom C18-AQ pada fase gerak 100% air telah dijelaskan pada Bab 6.C.</p>
<h4>Kesalahan umum</h4><p>Menganalisis asam askorbat dalam air murni tanpa pengasam atau pendingin autosampler.</p>
</details>
<details><summary><h3>B. Analisis vitamin B1/B2 memakai IPC dan detektor FLD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan reagen pasangan ion untuk menahan tiamin (B1) dan detektor FLD untuk kepekaan riboflavin (B2).</p>
<h4>Poin bahasan</h4><ul><li>Penambahan natrium heksansulfonat atau oktansulfonat (5 mM) untuk menahan kation tiamin</li><li>Deteksi alami riboflavin (B2) memakai FLD ($\lambda_{\mathrm{ex}} = 450\,\mathrm{nm}, \lambda_{\mathrm{em}} = 525\,\mathrm{nm}$)</li><li>Penggunaan matriks pangan terhidrolisis enzimatis untuk membebaskan vitamin terikat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kadar vitamin pangan per $100\,\mathrm{g}$ ($C_{100}$) dihitung dari konsentrasi ekstrak ($C_{\mathrm{ext}}$, $\mu\mathrm{g/mL}$), volume ekstrak ($V$, $\mathrm{mL}$), dan massa sampel ($m_s > 0$, $\mathrm{g}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$C_{100}\,(\mathrm{mg/100\,g}) = \frac{C_{\mathrm{ext}} \cdot V \cdot 0{,}1}{m_s}$ ($m_s > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel sereal $m_s = 5{,}0\,\mathrm{g}$ diekstraksi ke volume akhir $V = 50{,}0\,\mathrm{mL}$. FLD mengukur riboflavin $C_{\mathrm{ext}} = 1{,}20\,\mu\mathrm{g/mL}$. Maka $C_{100} = (1{,}20 \times 50{,}0 \times 0{,}1) / 5{,}0 = 1{,}20\,\mathrm{mg/100\,g}$. Latihan: Hitung $C_{100}$ jika $m_s = 2{,}5\,\mathrm{g}$, $V = 25{,}0\,\mathrm{mL}$, dan $C_{\mathrm{ext}} = 0{,}80\,\mu\mathrm{g/mL}$.</p>
<h4>Batas Cakupan</h4><p>Riboflavin sangat sensitif terhadap cahaya tampak sehingga seluruh preparasi wajib dilakukan di cahaya redup. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Prinsip pemilihan panjang rantai alkilsulfonat IPC mengikuti Bab 10.B dan FLD mengikuti Bab 14.A.</p>
<h4>Kesalahan umum</h4><p>Membiarkan ekstrak riboflavin di bawah lampu neon laboratorium selama beberapa jam.</p>
</details>
<details><summary><h3>C. Pemisahan isomer vitamin E (tokoferol) dengan NP-HPLC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan empat isomer tokoferol ($\alpha, \beta, \gamma, \delta$) secara garis dasar memakai kolom silika atau diol.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan kolom silika murni atau diol dengan fase gerak heksana:isopropanol (99:1)</li><li>Keunggulan pemisahan sempurna pasangan kritis $\beta$- dan $\gamma$-tokoferol</li><li>Deteksi UV (295 nm) atau FLD ($\lambda_{\mathrm{ex}} = 290\,\mathrm{nm}, \lambda_{\mathrm{em}} = 330\,\mathrm{nm}$)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Total aktivitas biologis vitamin E (setara $\alpha$-tokoferol, $\mathrm{TE}$) dihitung dengan menjumlahkan konsentrasi tiap isomer dikalikan faktor potensi biologis relatifnya.</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{TE} = 1{,}0[\alpha] + 0{,}5[\beta] + 0{,}1[\gamma] + 0{,}03[\delta]$ (satuan $\mathrm{mg/100\,g}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Minyak nabati mengandung $\alpha = 15{,}0$, $\beta = 2{,}0$, $\gamma = 40{,}0$, dan $\delta = 10{,}0\,\mathrm{mg/100\,g}$. Maka $\mathrm{TE} = 15{,}0 + 1{,}0 + 4{,}0 + 0{,}3 = 20{,}3\,\mathrm{mg\,TE/100\,g}$. Latihan: Hitung $\mathrm{TE}$ bila minyak mengandung $\alpha = 8{,}0$, $\beta = 0{,}5$, $\gamma = 60{,}0$, dan $\delta = 20{,}0\,\mathrm{mg/100\,g}$.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai kolom C18 standar bila pemisahan $\beta$- dan $\gamma$-tokoferol wajib dilaporkan terpisah. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Mekanisme pemisahan isomer posisi NP-HPLC telah dibahas pada Bab 8.E.</p>
<h4>Kesalahan umum</h4><p>Melarutkan minyak nabati dalam etanol murni sebelum injeksi ke kolom silika nonpolar.</p>
</details>
<details><summary><h3>D. Analisis vitamin A, D, dan K dengan RP-HPLC non-aqueous (NARP)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang fase gerak organik murni (metanol/asetonitril/isopropanol) untuk mengelusi vitamin sangat lipofilik.</p>
<h4>Poin bahasan</h4><ul><li>Keterbatasan air dalam fase gerak karena vitamin A palmitat/D3/K1 hampir tak larut di air</li><li>Penggunaan kolom C18/C30 dengan fase gerak metanol:isopropanol atau asetonitril:metanol</li><li>Pengukuran UV spesifik: retinol (325 nm), kolekalsiferol D3 (265 nm), filokuinon K1 (248 nm)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio faktor perolehan saponifikasi ($\%R_{\mathrm{sap}}$) mengukur apakah vitamin larut lemak bertahan utuh selama proses hidrolisis basa lemak matriks.</p>
<h4>Rumus &amp; prosedur</h4><p>$\%R_{\mathrm{sap}} = \frac{C_{\mathrm{ukur}} - C_{\mathrm{blanko}}}{C_{\mathrm{spike}}} \times 100\%$ ($C_{\mathrm{spike}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel susu bubuk (blanko $0{,}20\,\mu\mathrm{g/g}$) di-spike vitamin D3 $2{,}00\,\mu\mathrm{g/g}$, lalu disaponifikasi dan terukur $2{,}04\,\mu\mathrm{g/g}$. Maka $\%R_{\mathrm{sap}} = (2{,}04 - 0{,}20)/2{,}00 \times 100\% = 92{,}0\%$. Latihan: Hitung $\%R_{\mathrm{sap}}$ bila terukur $1{,}82\,\mu\mathrm{g/g}$ pada spike $2{,}00\,\mu\mathrm{g/g}$.</p>
<h4>Batas Cakupan</h4><p>Pada saponifikasi panas berlebih, vitamin D mengalami isomerisasi termal menjadi previtamin D. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Kolom C18 ber-$\%C$ tinggi untuk NARP mengacu pada bahasan Bab 5.B dan Bab 6.B.</p>
<h4>Kesalahan umum</h4><p>Memakai fase gerak berair 50% untuk mengelusi vitamin A palmitat sehingga tidak pernah keluar dari kolom.</p>
</details>
<details><summary><h3>E. Ekstraksi sampel pangan, standar internal, dan koreksi matriks</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih standar internal struktural untuk mengompensasi kehilangan selama saponifikasi dan ekstraksi.</p>
<h4>Poin bahasan</h4><ul><li>Penggunaan vitamin D2 sebagai standar internal bagi analisis vitamin D3 (atau sebaliknya)</li><li>Penggunaan tokoferol asetat atau tokol sebagai standar internal analisis tokoferol</li><li>Penggunaan antioksidan BHT atau pirogalol untuk mencegah oksidasi saat penguapan pelarut</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koreksi konsentrasi vitamin dengan standar internal ($C_x$) memakai faktor respons relatif ($F$) dari rasio luas puncak terhadap standar internal ($A_{\mathrm{IS}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$C_x = \frac{A_x}{A_{\mathrm{IS}}} \cdot \frac{C_{\mathrm{IS}}}{F}$ ($A_{\mathrm{IS}} > 0, F > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $F = 1{,}05$ dan penambahan vitamin D2 $C_{\mathrm{IS}} = 5{,}0\,\mu\mathrm{g/L}$, sampel memberi $A_{D3} = 42000$ dan $A_{D2} = 50000$. Maka $C_{D3} = (42000/50000) \times (5{,}0/1{,}05) = 4{,}00\,\mu\mathrm{g/L}$. Latihan: Hitung $C_{D3}$ bila $A_{D3} = 63000$ dan $A_{D2} = 60000$.</p>
<h4>Batas Cakupan</h4><p>Pastikan sampel pangan alami tidak mengandung vitamin D2 sebelum memakainya sebagai ISTD. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Penilaian perolehan ekstraksi sejalan dengan uji akurasi Bab 20.B.</p>
<h4>Kesalahan umum</h4><p>Menambahkan standar internal setelah tahap penguapan dan pelarutan ulang selesai.</p>
</details>
</details>

<details><summary><h2>Bab 19: Aplikasi Analisis Asam Amino dan Peptida Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas analisis asam amino memakai pertukaran ion plus ninhidrin pasca-kolom, derivatisasi OPA/FMOC-Cl pada C18, serta pemisahan peptida dengan pori lebar.</p>
<details><summary><h3>A. Analisis asam amino klasik dengan IEC dan ninhidrin pasca-kolom</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan asam amino proteinogenik berdasar perbedaan $\mathrm{p}I$ memakai gradien pH/natrium sitrat dan ninhidrin.</p>
<h4>Poin bahasan</h4><ul><li>Kolom penukar kation kuat (SCX) dengan urutan gradien pH 3,2 hingga 10,0</li><li>Reaksi pasca-kolom ninhidrin pada $120\text{–}135^\circ\mathrm{C}$ membentuk ungu Ruhemann (570 nm)</li><li>Pengukuran prolin dan hidroksiprolin pada kanal kuning 440 nm</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio luas puncak ninhidrin terhadap standar internal norleusin ($R_{AA}$) menentukan konsentrasi molar asam amino sampel ($C_{AA}$, $\mu\mathrm{mol/mL}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$C_{AA} = \frac{A_{AA}/A_{\mathrm{Nle}}}{(A_{AA}/A_{\mathrm{Nle}})_{\mathrm{std}}} \cdot C_{AA,\mathrm{std}}$ (dengan $C_{\mathrm{Nle}}$ sama di standar dan sampel).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Standar lisin $0{,}250\,\mu\mathrm{mol/mL}$ memberi rasio $A_{\mathrm{Lys}}/A_{\mathrm{Nle}} = 1{,}20$. Sampel pangan terhidrolisis memberi rasio $0{,}96$, sehingga $C_{\mathrm{Lys}} = (0{,}96 / 1{,}20) \times 0{,}250 = 0{,}200\,\mu\mathrm{mol/mL}$. Latihan: Hitung massa lisin ($M = 146{,}19\,\mathrm{g/mol}$) dalam $\mathrm{mg/L}$.</p>
<h4>Batas Cakupan</h4><p>Hidrolisis asam HCl 6 M merusak triptofan dan mengonversi asparagin/glutamin menjadi asam aspartat/glutamat. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Dasar muatan zwitterion asam amino telah dirumuskan pada Bab 9.B dan reaktor pasca-kolom pada Bab 14.E.</p>
<h4>Kesalahan umum</h4><p>Membaca puncak prolin pada panjang gelombang 570 nm sehingga tidak terdeteksi.</p>
</details>
<details><summary><h3>B. Derivatisasi otomatis OPA/FMOC-Cl pada RP-HPLC C18</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengombinasikan OPA dan FMOC-Cl dalam satu injeksi untuk menganalisis seluruh asam amino primer dan sekunder.</p>
<h4>Poin bahasan</h4><ul><li>Asam amino primer direaksikan dengan OPA ($\lambda_{\mathrm{ex}} = 340\,\mathrm{nm}, \lambda_{\mathrm{em}} = 450\,\mathrm{nm}$)</li><li>Asam amino sekunder (prolin) direaksikan dengan FMOC-Cl ($\lambda_{\mathrm{ex}} = 266\,\mathrm{nm}, \lambda_{\mathrm{em}} = 305\,\mathrm{nm}$)</li><li>Pemisahan cepat 20 asam amino dalam 20–30 menit menggunakan gradien C18</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu siklus injeksi program derivatisasi otomatis ($t_{\mathrm{siklus}}$) merupakan jumlah waktu pencampuran/reaksi autosampler ($t_{\mathrm{rxn}}$), waktu lari ($t_{\mathrm{run}}$), dan waktu re-ekuilibrasi ($t_{\mathrm{eq}}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$t_{\mathrm{siklus}} = t_{\mathrm{rxn}} + t_{\mathrm{run}} + t_{\mathrm{eq}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Autosampler memerlukan $t_{\mathrm{rxn}} = 2{,}0$ menit, pemisahan gradien $t_{\mathrm{run}} = 22{,}0$ menit, dan re-ekuilibrasi $t_{\mathrm{eq}} = 6{,}0$ menit. Total $t_{\mathrm{siklus}} = 30{,}0$ menit ($2$ sampel/jam). Latihan: Hitung jumlah sampel maksimum yang dapat diproses dalam 24 jam jika $t_{\mathrm{siklus}} = 24{,}0$ menit.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai dapar fosfat berkepekatan tinggi yang mengendap pada ujung gradien organik tinggi. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Sifat kimia reagen OPA dan FMOC-Cl dibahas pada Bab 14.D.</p>
<h4>Kesalahan umum</h4><p>Lupa memprogram perpindahan panjang gelombang FLD menjelang waktu elusi prolin-FMOC.</p>
</details>
<details><summary><h3>C. Pemisahan peptida kecil dengan kolom C18 pori lebar (300 Å)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih kolom berpori 300 Å dan aditif TFA 0,1% untuk memisahkan campuran peptida atau hasil digesti tripsin.</p>
<h4>Poin bahasan</h4><ul><li>Pori lebar 300 Å mencegah eksklusi sebagian dan mempercepat difusi peptida</li><li>Aditif TFA 0,1% berperan sebagai pengatur pH sekaligus pasangan ion ringan untuk menajamkan puncak</li><li>Deteksi UV pada ikatan peptida di panjang gelombang rendah (214 nm) atau residu aromatik (280 nm)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas puncak gradien peptida ($n_c$) dihitung memakai lebar alas puncak peptida rata-rata ($\bar{w}_b$) di sepanjang jendela waktu gradien ($t_G$, lihat Bab 1.E).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk estimasi serapan peptida pada $280\,\mathrm{nm}$: $\varepsilon_{280} \approx 5500\,n_{\mathrm{Trp}} + 1490\,n_{\mathrm{Tyr}} + 125\,n_{\mathrm{SS}}$ ($\mathrm{M}^{-1}\mathrm{cm}^{-1}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Suatu peptida memiliki $2$ residu triptofan ($n_{\mathrm{Trp}} = 2$), $3$ tirosin ($n_{\mathrm{Tyr}} = 3$), dan $1$ jembatan disulfida ($n_{\mathrm{SS}} = 1$). Maka $\varepsilon_{280} = 2(5500) + 3(1490) + 1(125) = 15595\,\mathrm{M}^{-1}\mathrm{cm}^{-1}$. Latihan: Hitung $\varepsilon_{280}$ peptida dengan $1$ Trp, $2$ Tyr, dan tanpa jembatan disulfida.</p>
<h4>Batas Cakupan</h4><p>TFA pada kanal B harus diseimbangkan konsentrasinya agar garis dasar $214\,\mathrm{nm}$ tidak turun drastis. Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Alasan pemilihan pori lebar 300 Å merujuk pada Bab 5.C.</p>
<h4>Kesalahan umum</h4><p>Memakai kolom pori sempit 80 Å untuk memisahkan peptida besar sehingga terjadi tailing parah dan pemulihan rendah.</p>
</details>
<details><summary><h3>D. Hidrolisis protein, koreksi berat residu, dan perhitungan kadar protein</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi konsentrasi asam amino terukur menjadi persen massa protein dalam sampel pangan.</p>
<h4>Poin bahasan</h4><ul><li>Penambahan massa molekul air ($18{,}015\,\mathrm{g/mol}$) terjadi saat ikatan peptida terhidrolisis</li><li>Penggunaan faktor koreksi massa residu ($M_{\mathrm{res}} = M_{AA} - 18{,}015$) saat menjumlah massa protein</li><li>Penggunaan standar internal untuk memantau kelengkapan proses preparasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi massa residu asam amino anhidrat ($\mathrm{MF}_i$) dalam rantai protein diperoleh dari rasio ($M_{AA,i} - 18{,}015$) terhadap massa molar asam amino bebas ($M_{AA,i} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$m_{\mathrm{protein}} = \sum_i m_{AA,i} \cdot \frac{M_{AA,i} - 18{,}015}{M_{AA,i}}$ ($M_{AA,i} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika diperoleh $10{,}0\,\mathrm{mg}$ alanin bebas ($M_{AA} = 89{,}09\,\mathrm{g/mol}$), maka kontribusi massa residu alanin dalam protein asli adalah $10{,}0 \times (89{,}09 - 18{,}015)/89{,}09 = 7{,}98\,\mathrm{mg}$. Latihan: Hitung massa residu dalam protein untuk $15{,}0\,\mathrm{mg}$ glisin bebas ($M_{AA} = 75{,}07\,\mathrm{g/mol}$).</p>
<h4>Batas Cakupan</h4><p>Jangan menjumlah massa asam amino bebas langsung karena akan melebihkan kadar protein sekitar 10–15%. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Ketentuan akurasi dan presisi mengikuti validasi metode Bab 20.B.</p>
<h4>Kesalahan umum</h4><p>Melupakan bahwa hidrolisis asam mengurai sebagian serin dan treonin sehingga memerlukan faktor koreksi waktu.</p>
</details>
<details><summary><h3>E. Efek suhu dan gradien landai untuk pemisahan isomer peptida</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan perubahan suhu dan kemiringan gradien sangat landai (0,2–0,5% B/menit) untuk memisahkan varian peptida.</p>
<h4>Poin bahasan</h4><ul><li>Peptida memiliki nilai kemiringan $S$ besar ($S \approx 15\text{–}30$) sehingga sensitif terhadap $\phi$</li><li>Perubahan suhu 5–10 C efektif memisahkan isomer deamidasi atau oksidasi metionin</li><li>Pencegahan adsorpsi peptida dengan memakai vial polipropilena rendah-ikatan (low-binding)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sensitivitas retensi peptida terhadap perubahan fraksi pelarut organik ($\Delta\phi$) mengikuti hukum LSS (Bab 6.E), di mana $k$ turun drastis bila $S$ besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk target nilai $k^* = 5$ pada peptida ($S = 20$), laju kenaikan organik gradien $\frac{\Delta\phi}{t_G} = \frac{Q}{1{,}15 \cdot V_M \cdot k^* \cdot S}$ (diturunkan dari Bab 7.C).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom pori lebar ($V_M = 1{,}5\,\mathrm{mL}, Q = 1{,}0\,\mathrm{mL/menit}$) untuk peptida ($S = 20, k^* = 5$) memerlukan kemiringan $\Delta\phi / t_G = 1{,}0 / (1{,}15 \times 1{,}5 \times 5 \times 20) = 0{,}0058\,\mathrm{menit}^{-1}$ ($0{,}58\%$ B/menit). Latihan: Hitung kemiringan optimal jika $S = 30$.</p>
<h4>Batas Cakupan</h4><p>Pada suhu di atas $60^\circ\mathrm{C}$ dengan TFA, periksa risiko hidrolisis ikatan peptida rentan (Asp-Pro). Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Penurunan kemiringan gradien mengikuti teori parameter $k^*$ pada Bab 7.C.</p>
<h4>Kesalahan umum</h4><p>Memakai gradien curam 5% B/menit untuk pemetaan peptida sehingga seluruh fragmen menumpuk rapat.</p>
</details>
</details>

<details><summary><h2>Bab 20: Validasi Metode Farmasi, Uji Kesesuaian Sistem, dan Transfer Metode</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kriteria uji kesesuaian sistem (SST), parameter validasi ICH (akurasi, presisi, linearitas, LOD/LOQ), dan rumus penskalaan transfer metode.</p>
<details><summary><h3>A. Uji kesesuaian sistem (SST) rutin sebelum analisis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi kesiapan sistem HPLC harian memakai kriteria presisi injeksi, resolusi, tailing, dan pelat.</p>
<h4>Poin bahasan</h4><ul><li>Injeksi ulang larutan standar (5–6 ulangan) dengan syarat $\%\mathrm{RSD} \le 1{,}0\text{–}2{,}0\%$</li><li>Resolusi pasangan puncak kritis ($R_s \ge 2{,}0$), faktor tailing USP ($T \le 1{,}5\text{–}2{,}0$)</li><li>Jumlah pelat teoretis minimum ($N \ge 2000$) untuk memastikan kolom belum rusak</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simpangan baku relatif ($\%\mathrm{RSD}$) luas puncak mengukur presisi pengulangan injeksi standar terhadap rata-ratanya ($\bar{A} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\mathrm{RSD} = \frac{s}{\bar{A}} \times 100\%$ dengan $s = \sqrt{\frac{\sum_{i=1}^n (A_i - \bar{A})^2}{n - 1}}$ ($n > 1, \bar{A} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Enam injeksi standar memberi rata-rata luas $\bar{A} = 1000000$ dan simpangan baku $s = 8500$. Maka $\%\mathrm{RSD} = (8500 / 1000000) \times 100\% = 0{,}85\%$ (lulus batas $\le 2{,}0\%$). Latihan: Tentukan kelulusan jika $s = 24000$ dan $\bar{A} = 1000000$.</p>
<h4>Batas Cakupan</h4><p>Jika satu kriteria SST gagal, analisis sampel wajib dihentikan hingga perbaikan tuntas. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Rumus $R_s$, $N$, dan $T$ yang dipakai SST mengacu pada Bab 1.C, Bab 1.D, dan Bab 2.D.</p>
<h4>Kesalahan umum</h4><p>Menghitung SST setelah seluruh sampel selesai lalu menghapus injeksi standar yang gagal.</p>
</details>
<details><summary><h3>B. Validasi akurasi (recovery) dan presisi (repeatability &amp; intermediate)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persen perolehan pada tiga tingkat konsentrasi (80%, 100%, 120%) dan menilai presisi antar-analis.</p>
<h4>Poin bahasan</h4><ul><li>Uji akurasi memakai minimal 9 penetapan (3 tingkat konsentrasi x 3 replikat)</li><li>Rentang perolehan umum assay farmasi: 98,0–102,0% (cemaran jejak: 80–120%)</li><li>Presisi antara (intermediate) diuji lintas hari, analis, dan instrumen berbeda</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen perolehan ($\%R$) adalah rasio konsentrasi terukur ($C_{\mathrm{ukur}}$) terhadap konsentrasi teoretis penambahan ($C_{\mathrm{teori}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%R = \frac{C_{\mathrm{ukur}}}{C_{\mathrm{teori}}} \times 100\%$ ($C_{\mathrm{teori}} > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada tingkat $120\%$ ($C_{\mathrm{teori}} = 120{,}0\,\mu\mathrm{g/mL}$), ketiga replikat memberi $C_{\mathrm{ukur}} = 119{,}4; 120{,}6; 119{,}7\,\mu\mathrm{g/mL}$ (rata-rata $119{,}9\,\mu\mathrm{g/mL}$). Maka $\%R = (119{,}9/120{,}0) \times 100\% = 99{,}9\%$ (lulus 98–102%). Latihan: Hitung $\%R$ dan simpangan dari $100\%$ bila $C_{\mathrm{teori}} = 80{,}0\,\mu\mathrm{g/mL}$ dan rata-rata terukur $78{,}0\,\mu\mathrm{g/mL}$.</p>
<h4>Batas Cakupan</h4><p>Jangan meloloskan nilai rata-rata recovery bila salah satu tingkat konsentrasi memiliki bias besar. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Data akurasi dan presisi melengkapi penetapan kadar obat Bab 17.A.</p>
<h4>Kesalahan umum</h4><p>Menguji akurasi memakai standar pelarut murni tanpa matriks plasebo.</p>
</details>
<details><summary><h3>C. Linearitas, rentang kerja, LOD, dan LOQ</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi linearitas kurva kalibrasi serta menghitung LOD dan LOQ berbasis rasio sinyal-terhadap-derau.</p>
<h4>Poin bahasan</h4><ul><li>Minimal 5 tingkat konsentrasi mencakup 80–120% untuk assay atau LOQ–120% untuk cemaran</li><li>Evaluasi koefisien determinasi ($R^2 \ge 0{,}999$ untuk assay), intersep, dan pola residu acak</li><li>Verifikasi eksperimental LOQ pada $\mathrm{S/N} \ge 10$ dan LOD pada $\mathrm{S/N} \ge 3$</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas deteksi ($\mathrm{LOD}$) dan kuantifikasi ($\mathrm{LOQ}$) berbasis regresi bergantung pada simpangan baku residu ($s_{y/x}$) dan kemiringan kurva ($m > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\mathrm{LOD} = \frac{3{,}3\,s_{y/x}}{m}$ dan $\mathrm{LOQ} = \frac{10\,s_{y/x}}{m}$ ($m > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kurva kalibrasi cemaran memberi kemiringan $m = 2000\,\mathrm{unit/(\mu g/mL)}$ dan $s_{y/x} = 40\,\mathrm{unit}$. Maka $\mathrm{LOD} = 3{,}3 \times 40 / 2000 = 0{,}066\,\mu\mathrm{g/mL}$ dan $\mathrm{LOQ} = 10 \times 40 / 2000 = 0{,}200\,\mu\mathrm{g/mL}$. Latihan: Hitung LOD dan LOQ bila $s_{y/x} = 60$ dan $m = 1500$.</p>
<h4>Batas Cakupan</h4><p>Nilai LOQ hasil rumus wajib dibuktikan melalui uji injeksi nyata dengan RSD memenuhi syarat. Sumber: Skoog dkk. (2022).</p>
<h4>Keterkaitan</h4><p>Laju akuisisi data yang memengaruhi nilai derau telah dibahas pada Bab 12.E.</p>
<h4>Kesalahan umum</h4><p>Melaporkan nilai $R^2$ saja tanpa memeriksa kemiringan residu dan intersep relatif terhadap respons 100%.</p>
</details>
<details><summary><h3>D. Kualifikasi instrumen (IQ/OQ/PQ) dan uji integritas sistem</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan cakupan uji instalasi (IQ), operasional (OQ), dan kinerja (PQ) pada sistem HPLC.</p>
<h4>Poin bahasan</h4><ul><li>IQ: verifikasi kesesuaian spesifikasi fisik, listrik, ruangan, dan dokumen instalasi</li><li>OQ: uji akurasi laju alir, linearitas injektor, ketepatan suhu oven, dan panjang gelombang UV</li><li>PQ: verifikasi terpadu kinerja sistem memakai metode atau standar uji holmium/kafein</li></ul>
<h4>Definisi &amp; notasi</h4><p>Toleransi akurasi panjang gelombang UV pada OQ dihitung sebagai selisih mutlak antara puncak terukur standar holmium oksida ($\lambda_{\mathrm{ukur}}$) dan nilai referensi ($\lambda_{\mathrm{ref}}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$|\Delta\lambda| = |\lambda_{\mathrm{ukur}} - \lambda_{\mathrm{ref}}| \le 1{,}0\text{–}2{,}0\,\mathrm{nm}$ (umumnya $\pm 1\,\mathrm{nm}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran puncak referensi holmium oksida pada $360{,}9\,\mathrm{nm}$ terbaca di $\lambda_{\mathrm{ukur}} = 361{,}4\,\mathrm{nm}$, sehingga $|\Delta\lambda| = 0{,}5\,\mathrm{nm} \le 1{,}0\,\mathrm{nm}$ (lulus OQ). Latihan: Evaluasi hasil bila terbaca $240{,}2\,\mathrm{nm}$ terhadap acuan $241{,}5\,\mathrm{nm}$.</p>
<h4>Batas Cakupan</h4><p>Setiap penggantian lampu deuterium atau kepala pompa besar wajib diikuti verifikasi OQ parsial. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Pengukuran akurasi pompa dan $V_D$ pada OQ mengacu pada Bab 3.A dan Bab 3.D.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan jadwal kalibrasi tahunan sensor panjang gelombang UV.</p>
</details>
<details><summary><h3>E. Transfer metode dan penskalaan geometri kolom ($Q$ dan $V_{\mathrm{inj}}$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menskalakan laju alir, volume injeksi, dan waktu gradien saat mengganti diameter dalam ($d_c$) atau panjang kolom ($L$).</p>
<h4>Poin bahasan</h4><ul><li>Skala laju alir proporsional terhadap kuadrat diameter dalam ($d_{c2}/d_{c1}$)^2</li><li>Skala volume injeksi proporsional terhadap rasio volume kolom ($V_{c2}/V_{c1}$)</li><li>Penyesuaian waktu jeda awal (hold time) bila volume jeda $V_D$ instrumen penerima berbeda</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rumus penskalaan geometri menjaga kecepatan linier dan profil elusi tetap seragam saat beralih dari kolom 1 ($d_{c1}, L_1$) ke kolom 2 ($d_{c2}, L_2$).</p>
<h4>Rumus &amp; prosedur</h4><p>$Q_2 = Q_1 \left(\frac{d_{c2}}{d_{c1}}\right)^2$ dan $V_{\mathrm{inj},2} = V_{\mathrm{inj},1} \left(\frac{d_{c2}}{d_{c1}}\right)^2 \left(\frac{L_2}{L_1}\right)$ ($d_{c1}, L_1 > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Transfer dari kolom $4{,}6 \times 150\,\mathrm{mm}$ ($Q_1 = 1{,}00\,\mathrm{mL/menit}$, $V_{\mathrm{inj},1} = 20\,\mu\mathrm{L}$) ke kolom $3{,}0 \times 150\,\mathrm{mm}$ memberi rasio $(3{,}0/4{,}6)^2 = 0{,}425$. Maka $Q_2 = 0{,}425\,\mathrm{mL/menit}$ dan $V_{\mathrm{inj},2} = 8{,}5\,\mu\mathrm{L}$. Latihan: Hitung $Q_2$ dan $V_{\mathrm{inj},2}$ jika beralih ke kolom $2{,}1 \times 100\,\mathrm{mm}$.</p>
<h4>Batas Cakupan</h4><p>Penskalaan ke kolom partikel sub-2 um dan tekanan >600 bar dibahas terpisah pada Buku 05 (UHPLC). Sumber: Snyder dkk. (2010).</p>
<h4>Keterkaitan</h4><p>Koreksi waktu tunda $t_D$ memanfaatkan hasil pengukuran $V_D$ Bab 3.C–D.</p>
<h4>Kesalahan umum</h4><p>Memindahkan metode dari kolom $4{,}6\,\mathrm{mm}$ ke $2{,}1\,\mathrm{mm}$ tanpa menurunkan volume injeksi.</p>
</details>
</details>

<details><summary><h2>Bab 21: Pemecahan Masalah Sistem, Tekanan Balik, dan Pemeliharaan Kolom HPLC</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan diagnosis tekanan balik abnormal, penyumbatan frit, pergeseran retensi, derau garis dasar, serta protokol pencucian dan penyimpanan kolom.</p>
<details><summary><h3>A. Diagnosis fluktuasi tekanan dan kebocoran katup periksa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan gejala gelembung udara, katup periksa kotor, dan kebocoran fitting dari pola jejak tekanan.</p>
<h4>Poin bahasan</h4><ul><li>Fluktuasi tekanan periodik besar (>10–20 bar) menandakan gelembung udara atau check valve bocor</li><li>Tekanan nol atau turun mendadak menandakan kebocoran fitting atau segel pompa aus</li><li>Metode isolasi bertahap: lepaskan komponen dari belakang (detektor -> kolom -> injektor -> pompa)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Riap tekanan relatif ($\%\Delta P_{\mathrm{riap}}$) mengukur kestabilan aliran pompa dari selisih tekanan puncak ($P_{\max}$) dan lembah ($P_{\min}$) terhadap rata-ratanya ($\bar{P} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\Delta P_{\mathrm{riap}} = \frac{P_{\max} - P_{\min}}{\bar{P}} \times 100\%$ ($\bar{P} > 0$); pompa sehat umumnya $< 1\text{–}2\%$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pompa bekerja pada rata-rata $\bar{P} = 150$ bar dengan ayunan antara $148{,}5$ dan $151{,}5$ bar ($\%\Delta P = 2{,}0\%$, normal). Jika katup periksa macet dan tekanan berayun antara $120$ dan $160$ bar ($\%\Delta P = 28{,}6\%$), lakukan purge dan sonikasi katup dalam metanol. Latihan: Hitung $\%\Delta P_{\mathrm{riap}}$ bila $P_{\max} = 186$ bar dan $P_{\min} = 174$ bar.</p>
<h4>Batas Cakupan</h4><p>Jangan mengencangkan fitting baja tahan karat berlebihan hingga merusak ulir port katup. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Pemeriksaan katup periksa dan degasser merujuk pada prinsip pompa Bab 3.A–B.</p>
<h4>Kesalahan umum</h4><p>Langsung memesan kolom baru ketika tekanan berfluktuasi padahal sumber masalah ada di katup periksa.</p>
</details>
<details><summary><h3>B. Penyumbatan frit, tekanan balik tinggi, dan presipitasi dapar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengisolasi lokasi penyumbatan (guard, frit kolom, pipa injektor) melalui penurunan tekanan bertingkat.</p>
<h4>Poin bahasan</h4><ul><li>Kenaikan tekanan >20–30% dari nilai awal kolom baru menandakan awal penyumbatan</li><li>Pengendapan garam dapar fosfat di kepala kolom akibat rasio organik berlebih</li><li>Pencegahan melalui filtrasi fase gerak (0,45 um) dan filtrasi sampel sebelum injeksi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kenaikan tekanan balik relatif ($\%\Delta P_{\mathrm{naik}}$) membandingkan tekanan terukur saat ini ($P_t$) terhadap tekanan acuan kolom baru ($P_0 > 0$) pada kondisi identik.</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\Delta P_{\mathrm{naik}} = \frac{P_t - P_0}{P_0} \times 100\%$ ($P_0 > 0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom baru beroperasi pada $P_0 = 120$ bar. Setelah 400 injeksi sampel kotor, tekanan naik ke $P_t = 162$ bar ($\%\Delta P_{\mathrm{naik}} = +35\%$). Lepas guard column; bila tekanan turun kembali ke $120$ bar, ganti cartridge guard. Latihan: Hitung $\%\Delta P_{\mathrm{naik}}$ jika tekanan naik dari $140$ bar ke $161$ bar.</p>
<h4>Batas Cakupan</h4><p>Pembilasan balik (backflushing) hanya boleh dilakukan pada kolom yang memang diizinkan pabrikan. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Aturan pencegahan presipitasi garam dapar telah diuraikan pada Bab 3.E.</p>
<h4>Kesalahan umum</h4><p>Menembakkan tekanan pompa melampaui batas kolom untuk memaksa sumbatan terbuka.</p>
</details>
<details><summary><h3>C. Diagnosis pergeseran waktu retensi dan masalah bentuk puncak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan penyebab drift waktu retensi (suhu, pH, penguapan organik, air di NP) dan memperbaiki bentuk puncak.</p>
<h4>Poin bahasan</h4><ul><li>Drift cepat pada RP-HPLC sering disebabkan penguapan asetonitril/metanol dari botol terbuka</li><li>Drift pada NP-HPLC disebabkan fluktuasi jejak air terlarut (lihat Bab 8.C)</li><li>Puncak terbelah pada seluruh komponen menandakan rongga (void) di kepala kolom atau ferrule longgar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persen pergeseran waktu retensi ($\%\Delta t_R$) memantau kestabilan sistem dari waktu retensi rata-rata awal ($t_{R0} > 0$) ke kondisi akhir ($t_{Rt}$).</p>
<h4>Rumus &amp; prosedur</h4><p>$\%\Delta t_R = \frac{t_{Rt} - t_{R0}}{t_{R0}} \times 100\%$ ($t_{R0} > 0$, toleransi rutin $< 1\text{–}2\%$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Puncak analit bergeser dari $t_{R0} = 5{,}00$ menit menjadi $t_{Rt} = 5{,}25$ menit ($\%\Delta t_R = +5{,}0\%$). Pemeriksaan menunjukkan botol metanol tak tertutup rapat sehingga fraksi organik menguap dan retensi meningkat. Latihan: Hitung $\%\Delta t_R$ bila waktu retensi turun dari $8{,}00$ menjadi $7{,}68$ menit.</p>
<h4>Batas Cakupan</h4><p>Untuk pemulihan bentuk puncak asimetris, rujuk definisi $A_s$ dan $T$ pada Bab 2.D tanpa mendefinisikannya ulang. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Kontrol kestabilan suhu oven dan pH dapar merujuk pada Bab 6.F dan Bab 7.A.</p>
<h4>Kesalahan umum</h4><p>Mencampur fase gerak lama dengan pelarut baru langsung di dalam botol reservoar.</p>
</details>
<details><summary><h3>D. Diagnosis derau garis dasar, lonjakan (spikes), dan puncak hantu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali pola derau optik/mekanik dan asal puncak hantu pada elusi gradien UV.</p>
<h4>Poin bahasan</h4><ul><li>Lonjakan tajam tunggal (spikes) umumnya akibat gelembung udara melewati sel detektor UV</li><li>Derau acak frekuensi tinggi menandakan penuaan lampu deuterium (lihat Bab 12.B)</li><li>Puncak hantu gradien berasal dari kontaminasi organik air kanal A atau tabung plastik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Evaluasi kebisingan garis dasar jangka pendek menggunakan rasio tinggi derau puncak-ke-puncak saat ini ($N_t$) terhadap batas kualifikasi instrumen ($N_{\mathrm{batas}} > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$R_{\mathrm{derau}} = \frac{N_t}{N_{\mathrm{batas}}}$ (syarat layak $R_{\mathrm{derau}} \le 1{,}0$; uji ulang saat $R_{\mathrm{derau}} > 1{,}0$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Batas derau UV-Vis adalah $N_{\mathrm{batas}} = 0{,}05\,\mathrm{mAU}$. Saat terukur derau $N_t = 0{,}25\,\mathrm{mAU}$ ($R_{\mathrm{derau}} = 5{,}0$), periksa energi referensi lampu $\mathrm{D_2}$ dan lakukan uji dengan pompa mati untuk membedakan derau optik vs aliran. Latihan: Tentukan rasio derau bila $N_t = 0{,}04\,\mathrm{mAU}$ terhadap batas $0{,}05\,\mathrm{mAU}$.</p>
<h4>Batas Cakupan</h4><p>Jangan memakai air deionisasi laboratorium lama yang sudah terlepas plastisizer dari wadah plastik. Sumber: Meyer (2010).</p>
<h4>Keterkaitan</h4><p>Pemeriksaan lampu deuterium mengacu pada Bab 12.B.</p>
<h4>Kesalahan umum</h4><p>Memotong puncak hantu secara manual saat integrasi tanpa menyelidiki sumber kontaminasi kanal A.</p>
</details>
<details><summary><h3>E. Protokol pencucian regenerasi dan penyimpanan kolom jangka panjang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan urutan pembilasan kolom bebas garam dan menentukan pelarut simpan sesuai jenis fasa diam.</p>
<h4>Poin bahasan</h4><ul><li>Bilas dapar garam memakai 10–20 CV campuran air:organik tanpa garam (misal 90:10) terlebih dahulu</li><li>Bilas kontaminan hidrofobik pada C18 memakai 20 CV asetonitril/metanol 100% atau IPA</li><li>Penyimpanan kolom: RP-HPLC dalam 60–80% ACN/MeOH; NP-HPLC dalam heksana-IPA; IEC dalam dapar berair berpengawet</li></ul>
<h4>Definisi &amp; notasi</h4><p>Total volume pencucian regenerasi ($V_{\mathrm{cuci}}$) dihitung berdasarkan jumlah volume kolom ($n_{\mathrm{CV}}$) yang disarankan tiap tahap dikali volume mati kolom ($V_M > 0$).</p>
<h4>Rumus &amp; prosedur</h4><p>$V_{\mathrm{cuci}} = (n_1 + n_2) \cdot V_M$ ($n_1$ tahap buang garam, $n_2$ tahap cuci organik kuat).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kolom C18 $150 \times 4{,}6\,\mathrm{mm}$ ($V_M = 1{,}5\,\mathrm{mL}$) dibilas $n_1 = 10$ CV air:ACN (90:10) lalu $n_2 = 20$ CV ACN 100%. Total volume $V_{\mathrm{cuci}} = 30 \times 1{,}5 = 45\,\mathrm{mL}$ ($45$ menit pada $Q = 1{,}0\,\mathrm{mL/menit}$). Latihan: Hitung waktu bilas bila digunakan kolom $250 \times 4{,}6\,\mathrm{mm}$ ($V_M = 2{,}5\,\mathrm{mL}$) dengan $Q = 1{,}5\,\mathrm{mL/menit}$.</p>
<h4>Batas Cakupan</h4><p>Jangan pernah menyimpan kolom C18 silika dalam 100% air tanpa pengawet karena risiko pertumbuhan mikroba. Sumber: Dolan &amp; Snyder (1989).</p>
<h4>Keterkaitan</h4><p>Perawatan ini memperpanjang usia operasional kolom silika yang diuraikan pada Bab 5.D.</p>
<h4>Kesalahan umum</h4><p>Langsung menyimpan kolom berdapar fosfat dalam 100% asetonitril tanpa tahap pembilasan antara.</p>
</details>
</details>

<h2>Referensi Utama</h2>
<ol>
<li>Snyder, L. R., Kirkland, J. J., &amp; Dolan, J. W. (2010). <em>Introduction to Modern Liquid Chromatography</em> (Ed. 3). John Wiley &amp; Sons. ISBN 978-0-470-50818-3.</li>
<li>Snyder, L. R., Kirkland, J. J., &amp; Glajch, J. L. (1997). <em>Practical HPLC Method Development</em> (Ed. 2). John Wiley &amp; Sons. ISBN 978-0-471-00703-6.</li>
<li>Meyer, V. R. (2010). <em>Practical High-Performance Liquid Chromatography</em> (Ed. 5). John Wiley &amp; Sons. ISBN 978-0-470-68217-3.</li>
<li>Striegel, A. M., Yau, W. W., Kirkland, J. J., &amp; Bly, D. D. (2009). <em>Modern Size-Exclusion Liquid Chromatography: Practice of Gel Permeation and Gel Filtration Chromatography</em> (Ed. 2). John Wiley &amp; Sons. ISBN 978-0-471-20172-4.</li>
<li>Dolan, J. W., &amp; Snyder, L. R. (1989). <em>Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations</em>. Humana Press. ISBN 978-0-89603-151-7.</li>
<li>Skoog, D. A., Holler, F. J., &amp; Crouch, S. R. (2018). <em>Principles of Instrumental Analysis</em> (Ed. 7). Cengage Learning. ISBN 978-1-305-57721-3.</li>
<li>Skoog, D. A., West, D. M., Holler, F. J., &amp; Crouch, S. R. (2022). <em>Fundamentals of Analytical Chemistry</em> (Ed. 10). Cengage Learning. ISBN 978-0-357-45039-0.</li>
</ol>
