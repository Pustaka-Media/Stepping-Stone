<h1>Dioda Daya dan Rectifier: Half-Wave hingga Bridge</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Dioda PN daya (1N4007, Schottky); half-wave/full-wave/bridge rectifier; ripple factor; PIV rating; filter kapasitor. TIDAK membahas regulator switching (dibahas di Buku 20, rumpun Elektronika Daya).</p>

<p><em>Identitas Kurikulum:</em> Bidang 04. KELISTRIKAN, Cabang Elektronika, Semikonduktor, dan Mikroelektronika, Rumpun Elektronika Daya. Struktur: 19 bab, 99 subbab.</p>

<ul>
<li>Bab 1: Peran Dioda Daya dan Rectifier dalam Konversi AC ke DC (5 subbab)</li>
<li>Bab 2: Fisika Sambungan PN Daya dan Parameter Datasheet 1N4007 (5 subbab)</li>
<li>Bab 3: Dioda Schottky Daya, Fast Recovery, dan Pemilihan Tegangan-Arus (5 subbab)</li>
<li>Bab 4: Dinamika Reverse Recovery dan Rugi Pensaklaran Dioda Daya (5 subbab)</li>
<li>Bab 5: Metrik Kinerja Penyearah: Nilai Rata-Rata, RMS, Efisiensi, dan Form Factor (6 subbab)</li>
<li>Bab 6: Ripple Factor, THD Arus, dan Faktor Daya Masukan (5 subbab)</li>
<li>Bab 7: Half-Wave Rectifier dengan Beban Resistif (R) (5 subbab)</li>
<li>Bab 8: Half-Wave Rectifier dengan Beban RL dan Dioda Freewheeling (6 subbab)</li>
<li>Bab 9: Half-Wave Rectifier dengan Beban Resistif-EMF (Pengisian Baterai) (5 subbab)</li>
<li>Bab 10: Full-Wave Rectifier Center-Tap Transformator (5 subbab)</li>
<li>Bab 11: Full-Wave Bridge Rectifier Satu Fasa: Operasi dan Rugi Dioda (6 subbab)</li>
<li>Bab 12: Peak Inverse Voltage (PIV) dan Margin Keselamatan Dioda pada Setiap Topologi (5 subbab)</li>
<li>Bab 13: Filter Kapasitor pada Rectifier: Analisis Ripple Puncak-ke-Puncak (5 subbab)</li>
<li>Bab 14: Sudut Konduksi, Arus Puncak Berulang, dan Arus Inrush Kapasitor (5 subbab)</li>
<li>Bab 15: Filter Induktor (Choke) dan Filter LC pada Penyearah Daya (5 subbab)</li>
<li>Bab 16: Penyearah Tiga Fasa Setengah Gelombang dan Jembatan Enam Pulsa (6 subbab)</li>
<li>Bab 17: Efek Induktansi Sumber dan Fenomena Komutasi (Overlap) pada Bridge Rectifier (5 subbab)</li>
<li>Bab 18: Manajemen Termal, Heatsink, dan Proteksi Surge/Snubber Dioda Daya (5 subbab)</li>
<li>Bab 19: Pengukuran dan Verifikasi Laboratorium Rectifier dan Dioda Daya (5 subbab)</li>
</ul>


<details>
<summary><h2>Bab 1: Peran Dioda Daya dan Rectifier dalam Konversi AC ke DC</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan dioda PN daya dan dioda Schottky sebagai unsur penyearah, lalu menguraikan half-wave, full-wave, dan bridge rectifier beserta besaran kinerja dasarnya. Pembahasan dibatasi pada penyearahan dan filter kapasitor; regulator switching dibahas di Buku 20, rumpun Elektronika Daya.</p>

<details>
<summary><h3>A. Fungsi Dioda Daya dalam Penyearahan</h3></summary>
<p><strong>Brief:</strong> Dioda daya mengarahkan arus agar beban menerima tegangan dengan polaritas tetap dari sumber AC.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi keadaan bias dioda dan menghitung tegangan keluaran pendekatan pada rangkaian penyearah sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bias maju menghantarkan arus setelah tegangan anode-katode mencukupi; bias balik menghambat arus hingga batas komponen tercapai.</li>
<li>Dioda silikon PN, seperti 1N4007, sesuai untuk penyearah frekuensi jala-jala; keluarga 1N4001–1N4007 memiliki rating arus rata-rata maju 1 A, sedangkan rating tegangan balik berulang berbeda menurut tipenya.</li>
<li>Dioda Schottky, seperti 1N5819, memiliki penurunan tegangan maju yang relatif rendah dan waktu pemulihan balik yang singkat; rating tegangan baliknya lebih rendah daripada 1N4007.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_D$ adalah tegangan anode-katode dalam volt (V), $i_D$ adalah arus dioda dalam ampere (A), dan $V_F$ adalah penurunan tegangan maju dalam volt (V). Model dioda ideal menetapkan $V_F=0$; model pendekatan silikon memakai nilai $V_F$ sekitar 0,7 V, tetapi nilai aktual bergantung pada arus dan suhu. Sumber: Rashid (2014), Bab 1–2; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber sinusoidal dengan nilai puncak $V_m$, tegangan beban saat dioda menghantar diperkirakan $v_o \approx v_s - V_F$. Prosedur: tentukan polaritas anode-katode, identifikasi interval bias maju, lalu kurangi tegangan maju dioda dari tegangan sumber selama interval hantar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sumber sesaat bernilai 10 V dan satu dioda silikon memiliki $V_F=0{,}7$ V, tegangan beban pendekatan saat menghantar adalah $10-0{,}7=9{,}3$ V. Latihan: hitung tegangan beban saat sumber sesaat 6 V dan dioda Schottky memiliki $V_F=0{,}4$ V.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup karakteristik dioda yang diperlukan untuk penyearahan dan pemilihan rating dasar. Analisis tidak mencakup perancangan regulator switching; topik tersebut dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar analisis half-wave pada Subbab B dan pemilihan komponen dalam rangkaian full-wave serta bridge pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tegangan maju bernilai tetap pada semua arus dan suhu dapat menghasilkan estimasi keluaran yang keliru. Kesalahan lain ialah memilih dioda hanya dari rating arus tanpa memeriksa tegangan balik berulang.</p>
</details>

<details>
<summary><h3>B. Penyearah Half-Wave</h3></summary>
<p><strong>Brief:</strong> Rangkaian half-wave menggunakan satu dioda untuk meneruskan satu polaritas setengah siklus sumber AC.</p>
<h4>Tujuan</h4>
<p>Menghitung nilai rata-rata, frekuensi riak, dan tegangan balik puncak dioda pada penyearah half-wave dengan beban resistif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dioda menghantar pada satu setengah siklus dan memblokir pada setengah siklus lainnya.</li>
<li>Keluaran berupa pulsa searah dengan frekuensi riak sama dengan frekuensi sumber.</li>
<li>Penyearah ini sederhana, tetapi menghasilkan riak relatif besar sebelum penyaringan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ adalah tegangan puncak sumber dalam volt (V), $V_{DC}$ adalah nilai rata-rata keluaran dalam volt (V), dan $f$ adalah frekuensi sumber dalam hertz (Hz). Untuk model dioda ideal dan beban resistif, $V_{DC}=V_m/\pi$. Sumber: Hart (2011), Bab 1; Rashid (2014), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dioda ideal, $V_{DC}=V_m/\pi$ dan frekuensi riak $f_r=f$. Dengan pendekatan dioda nonideal, nilai puncak keluaran kira-kira $V_m-V_F$. Prosedur: ubah tegangan RMS menjadi puncak dengan $V_m=\sqrt{2}V_{rms}$, lalu gunakan rumus nilai rata-rata yang sesuai dengan model yang dipilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_{rms}=12$ V, $V_m=16{,}97$ V dan keluaran rata-rata ideal half-wave adalah $16{,}97/\pi \approx 5{,}40$ V. Latihan: hitung $V_{DC}$ ideal jika tegangan sumber 24 V RMS.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada sumber sinusoidal, satu dioda, dan beban resistif, dengan atau tanpa pendekatan penurunan tegangan maju. Filter kapasitor dibahas pada Subbab E; regulator switching tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan perilaku dioda yang menentukan interval hantar. Hasil half-wave dibandingkan dengan penyearah full-wave dan bridge pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai RMS langsung sebagai tegangan puncak akan mengecilkan hasil perhitungan. Kesalahan lain ialah menyamakan frekuensi riak half-wave dengan dua kali frekuensi sumber.</p>
</details>

<details>
<summary><h3>C. Penyearah Full-Wave dan Bridge</h3></summary>
<p><strong>Brief:</strong> Penyearah full-wave memanfaatkan kedua setengah siklus sumber; konfigurasi bridge melakukannya dengan empat dioda tanpa transformator center-tap.</p>
<h4>Tujuan</h4>
<p>Membedakan jalur arus pada penyearah full-wave center-tap dan bridge serta menghitung keluaran rata-rata idealnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Full-wave center-tap memakai dua dioda dan lilitan sekunder bertitik tengah; masing-masing dioda menghantar bergantian.</li>
<li>Bridge memakai empat dioda; dua dioda menghantar pada setiap setengah siklus sehingga arus beban mempertahankan arah yang sama.</li>
<li>Frekuensi riak kedua konfigurasi adalah dua kali frekuensi sumber, dan bridge memiliki dua jatuh tegangan dioda dalam lintasan arus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ menyatakan puncak tegangan yang digunakan dalam analisis, dalam volt (V), dan $V_{DC}$ menyatakan nilai rata-rata keluaran dalam volt (V). Untuk gelombang full-wave ideal, $V_{DC}=2V_m/\pi$. Pada bridge, $V_m$ merujuk pada puncak tegangan masukan sekunder secara keseluruhan. Sumber: Rashid (2014), Bab 2; Hart (2011), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk full-wave ideal, $V_{DC}=2V_m/\pi$ dan $f_r=2f$. Pada bridge nonideal, puncak keluaran kira-kira $V_m-2V_F$. Prosedur: tentukan konfigurasi, telusuri dua dioda yang menghantar pada setiap setengah siklus bridge, lalu perhitungkan dua jatuh tegangan maju tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bridge ideal dengan masukan sekunder 12 V RMS memiliki $V_m=16{,}97$ V dan $V_{DC}=2(16{,}97)/\pi \approx 10{,}80$ V. Jika setiap dioda memiliki $V_F=0{,}7$ V, puncak keluaran diperkirakan $16{,}97-1{,}4=15{,}57$ V. Latihan: hitung frekuensi riak bridge yang disuplai sumber 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup penyearah full-wave center-tap dan bridge. Filter kapasitor dibahas pada Subbab E, sedangkan regulator switching berada di luar cakupan bab ini dan dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menyediakan pembanding half-wave. Subbab D menguraikan faktor riak dan PIV untuk menilai kinerja serta rating tegangan balik kedua konfigurasi.</p>
<h4>Kesalahan umum</h4>
<p>Pada bridge, hanya satu jatuh tegangan dioda yang dikurangkan dari tegangan puncak, padahal dua dioda berada dalam lintasan arus. Kesalahan lain ialah memakai puncak setengah lilitan center-tap sebagai puncak seluruh lilitan sekunder.</p>
</details>

<details>
<summary><h3>D. Faktor Riak dan PIV</h3></summary>
<p><strong>Brief:</strong> Faktor riak mengukur komponen AC pada keluaran, sedangkan PIV menetapkan tegangan balik puncak yang harus ditahan dioda.</p>
<h4>Tujuan</h4>
<p>Menghitung faktor riak ideal dan menentukan PIV minimum dioda untuk konfigurasi half-wave, full-wave center-tap, dan bridge.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Faktor riak adalah perbandingan nilai RMS komponen AC keluaran terhadap nilai rata-rata DC keluaran.</li>
<li>Untuk penyearah ideal tanpa filter, faktor riak half-wave sekitar 1,21 dan full-wave sekitar 0,482.</li>
<li>PIV bergantung pada topologi: half-wave sekitar $V_m$, full-wave center-tap sekitar $2V_m$ berdasarkan puncak setengah lilitan, dan bridge sekitar $V_m$ berdasarkan puncak masukan sekunder.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$r$ adalah faktor riak tanpa satuan, $V_{rms}$ adalah nilai RMS total keluaran dalam volt (V), $V_{DC}$ adalah nilai rata-rata dalam volt (V), dan $V_{r(ac)}$ adalah RMS komponen AC dalam volt (V). Hubungannya ialah $r=V_{r(ac)}/V_{DC}=\sqrt{(V_{rms}/V_{DC})^2-1}$. PIV adalah tegangan balik puncak dalam volt (V). Sumber: Hart (2011), Bab 1; Rashid (2014), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $V_{r(ac)}=\sqrt{V_{rms}^2-V_{DC}^2}$, kemudian bagi dengan $V_{DC}$. Untuk PIV, identifikasi dioda yang sedang reverse-biased pada tiap interval dan tentukan tegangan maksimum yang muncul di terminalnya. Rating tegangan balik berulang dioda harus melampaui PIV dengan margin desain yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika keluaran penyearah full-wave ideal tanpa filter memiliki $V_{rms}=10$ V dan $V_{DC}=9{,}00$ V, maka $r=\sqrt{(10/9)^2-1}\approx0{,}484$. Latihan: tentukan PIV ideal dioda bridge untuk masukan sekunder 18 V RMS, dengan $V_m=\sqrt{2}V_{rms}$.</p>
<h4>Batas Cakupan</h4>
<p>Nilai faktor riak dan PIV yang diberikan mengacu pada model ideal serta kondisi rangkaian yang disebutkan; transien dan parasitik tidak dianalisis secara rinci. Regulasi switching tidak termasuk cakupan bab ini dan dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab B dan C menetapkan bentuk gelombang serta topologi yang diperlukan untuk menghitung besaran ini. Subbab E menunjukkan pengaruh filter kapasitor terhadap riak keluaran.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung faktor riak dengan membagi tegangan riak puncak-ke-puncak dengan nilai DC tidak sesuai definisi faktor riak RMS. Kesalahan desain yang berisiko ialah memilih PIV tepat sama dengan hasil ideal tanpa margin tegangan.</p>
</details>

<details>
<summary><h3>E. Filter Kapasitor pada Keluaran Rectifier</h3></summary>
<p><strong>Brief:</strong> Kapasitor paralel dengan beban menyimpan muatan saat puncak dan memasok beban ketika tegangan penyearah menurun, sehingga riak berkurang.</p>
<h4>Tujuan</h4>
<p>Memperkirakan tegangan riak dan memilih kapasitansi filter untuk arus beban serta frekuensi riak tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor mengisi mendekati puncak keluaran saat dioda menghantar dan melepaskan muatan melalui beban di antara puncak.</li>
<li>Untuk riak kecil, tegangan riak puncak-ke-puncak berbanding terbalik dengan frekuensi riak dan kapasitansi.</li>
<li>Bridge dan full-wave menghasilkan frekuensi riak dua kali frekuensi sumber, sehingga untuk kondisi lain yang sama riaknya lebih kecil daripada half-wave.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$C$ adalah kapasitansi dalam farad (F), $I_L$ adalah arus beban dalam ampere (A), $f_r$ adalah frekuensi riak dalam hertz (Hz), dan $\Delta V_{pp}$ adalah tegangan riak puncak-ke-puncak dalam volt (V). Sumber: Rashid (2014), Bab 2; Hart (2011), Bab 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk riak kecil, $\Delta V_{pp}\approx I_L/(f_r C)$; karena itu, $C\approx I_L/(f_r\Delta V_{pp})$. Prosedur: tentukan topologi dan $f_r$, tetapkan arus beban serta batas riak, lalu hitung kapasitansi minimum pendekatan. Perkiraan keluaran rata-rata adalah $V_{DC}\approx V_{p,out}-\Delta V_{pp}/2$, dengan $V_{p,out}$ sebagai puncak setelah jatuh tegangan dioda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bridge 50 Hz menyuplai beban 0,10 A dengan batas riak 1,0 V puncak-ke-puncak. Karena $f_r=100$ Hz, diperoleh $C\approx0{,}10/(100\times1{,}0)=0{,}001$ F atau 1000 µF. Latihan: hitung perkiraan riak jika kapasitansi dinaikkan menjadi 2200 µF dengan arus dan frekuensi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Model ini merupakan pendekatan riak kecil dan tidak menggantikan pemeriksaan arus puncak dioda, arus riak kapasitor, toleransi, atau rating tegangan kapasitor. Pembahasan tidak mencakup regulator switching yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menentukan frekuensi riak berdasarkan topologi, sedangkan Subbab D menjelaskan ukuran riak sebelum dan sesudah penyaringan. Bab berikutnya dapat mengembangkan analisis pemilihan komponen penyearah berdasarkan kondisi operasi.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi sumber sebagai $f_r$ pada bridge akan menghasilkan perkiraan kapasitansi yang terlalu besar dengan faktor dua. Mengabaikan arus beban juga membuat estimasi riak terlalu rendah.</p>
</details>

</details>

<details>
<summary><h2>Bab 2: Fisika Sambungan PN Daya dan Parameter Datasheet 1N4007</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan fisika sambungan PN dengan pembacaan parameter dioda penyearah 1N4007, lalu menempatkan parameter tersebut dalam konteks penyearah dan beban. Cakupan dibatasi pada dioda PN daya, perbandingan terbatas dengan Schottky, serta parameter yang diperlukan untuk memahami half-wave, full-wave, bridge rectifier, PIV, dan filter kapasitor; regulator switching dibahas di Buku 20.</p>

<details>
<summary><h3>A. Pembentukan Sambungan PN dan Daerah Deplesi</h3></summary>
<p><strong>Brief:</strong> Memperkenalkan pembentukan sambungan PN dan medan listrik internal yang mendasari operasi dioda daya.</p>
<h4>Tujuan</h4>
<p>Setelah subbab ini, pembaca dapat menjelaskan pembentukan daerah deplesi dan mengidentifikasi arah medan listrik internal pada sambungan PN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembawa muatan mayoritas dan minoritas pada bahan tipe-P dan tipe-N.</li>
<li>Difusi elektron dan hole setelah kedua wilayah disambungkan.</li>
<li>Daerah deplesi, muatan ruang, serta tegangan penghalang internal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Elektron adalah pembawa bermuatan negatif, hole adalah pembawa efektif bermuatan positif, dan daerah deplesi adalah wilayah di sekitar sambungan yang kekurangan pembawa bebas. Simbol $V_{bi}$ menyatakan tegangan penghalang internal dalam volt (V), $q$ muatan elementer dalam coulomb (C), dan $N_A$ serta $N_D$ konsentrasi akseptor dan donor dalam meter pangkat minus tiga ($\mathrm{m^{-3}}$). Sumber: Mohan et al. (2003), Bab 2; Rashid (2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sambungan PN ideal pada kesetimbangan, hubungan tegangan penghalang dinyatakan sebagai $V_{bi}=\frac{kT}{q}\ln\left(\frac{N_A N_D}{n_i^2}\right)$, dengan $k$ konstanta Boltzmann dalam joule per kelvin (J/K), $T$ suhu absolut dalam kelvin (K), dan $n_i$ konsentrasi pembawa intrinsik dalam $\mathrm{m^{-3}}$. Prosedur: tentukan konsentrasi doping dan suhu, gunakan nilai $n_i$ yang sesuai dengan bahan, lalu evaluasi persamaan; persamaan ini menggambarkan sambungan ideal dan bukan spesifikasi tegangan maju 1N4007.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk silikon pada $T=300\ \mathrm{K}$, gunakan $kT/q\approx25{,}85\ \mathrm{mV}$, $N_A=N_D=10^{21}\ \mathrm{m^{-3}}$, dan $n_i=10^{16}\ \mathrm{m^{-3}}$. Hasil model idealnya $V_{bi}\approx0{,}596\ \mathrm{V}$. Latihan: hitung perubahan $V_{bi}$ jika $N_A$ dinaikkan sepuluh kali, sementara parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas model sambungan PN setimbang, bukan proses fabrikasi, profil doping aktual, atau model lengkap rekombinasi dan kerusakan. Tidak membahas regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi landasan bagi Arah Bias dan Karakteristik I–V pada Subbab B; konsep daerah deplesi juga mendukung pembahasan tegangan balik dan PIV pada Subbab D. Bab 1 memperkenalkan dioda sebagai komponen penyearah.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $V_{bi}$ hasil model sambungan dengan tegangan maju aktual pada arus operasi adalah keliru. Tegangan maju komponen dipengaruhi arus, suhu, dan konstruksi dioda.</p>
</details>

<details>
<summary><h3>B. Bias Maju, Bias Balik, dan Karakteristik I–V</h3></summary>
<p><strong>Brief:</strong> Menguraikan perilaku arus dioda ketika sambungan diberi bias maju atau bias balik serta batas kegunaan model ideal.</p>
<h4>Tujuan</h4>
<p>Setelah subbab ini, pembaca dapat menghitung arus dioda dengan model Shockley ideal dan membedakannya dari penggunaan model jatuh tegangan konstan dalam analisis penyearah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bias maju mengurangi penghalang sambungan dan memungkinkan arus maju.</li>
<li>Bias balik memperlebar daerah deplesi dan menghasilkan arus bocor kecil sebelum breakdown.</li>
<li>Model Shockley dan pendekatan jatuh tegangan maju konstan untuk analisis rangkaian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_D$ adalah arus dioda dalam ampere (A), $V_D$ tegangan anoda terhadap katoda dalam volt (V), $I_S$ arus saturasi balik dalam ampere (A), $n$ faktor idealitas tanpa satuan, dan $V_T=kT/q$ tegangan termal dalam volt (V). Sumber: Mohan et al. (2003), Bab 2; Hart (2011).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model Shockley dinyatakan sebagai $I_D=I_S\left[\exp\left(\frac{V_D}{nV_T}\right)-1\right]$. Untuk analisis penyearah sederhana, gunakan model jatuh tegangan konstan: saat dioda menghantar, pendekatan silikon dapat ditulis $V_D\approx V_F$; saat tidak menghantar, $I_D\approx0$. Langkah hitung: tentukan polaritas tegangan anoda-katoda, pilih model yang sesuai, lalu hitung arus dengan parameter atau asumsi model tersebut. Nilai $V_F$ harus diperiksa pada arus dan suhu yang relevan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan model jatuh tegangan konstan, jika sumber memberi $5{,}0\ \mathrm{V}$ melalui resistor $390\ \Omega$ dan $V_F$ diasumsikan $0{,}8\ \mathrm{V}$, arus maju diperkirakan $I_D=(5{,}0-0{,}8)/390\approx10{,}8\ \mathrm{mA}$. Latihan: hitung arus jika resistor diganti $470\ \Omega$ dengan tegangan sumber dan asumsi $V_F$ yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Model digunakan untuk pengenalan karakteristik dan perhitungan penyearah frekuensi jala-jala; model ini tidak mewakili seluruh efek dinamis atau parasitik komponen. Tidak membahas regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Perilaku bias maju dan balik menjelaskan parameter datasheet pada Subbab C dan batas tegangan balik pada Subbab D. Bab 1 memperkenalkan fungsi dioda dalam rangkaian penyearah.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tegangan maju selalu tepat $0{,}7\ \mathrm{V}$ tanpa memeriksa arus dan suhu dapat menghasilkan estimasi yang tidak sesuai. Model Shockley juga tidak boleh diekstrapolasi untuk memprediksi breakdown.</p>
</details>

<details>
<summary><h3>C. Membaca Parameter Datasheet 1N4007</h3></summary>
<p><strong>Brief:</strong> Menafsirkan parameter utama 1N4007 sebagai batas komponen yang harus dicocokkan dengan kondisi operasi rangkaian.</p>
<h4>Tujuan</h4>
<p>Setelah subbab ini, pembaca dapat memilih parameter tegangan, arus, dan suhu 1N4007 dari datasheet untuk pemeriksaan awal rancangan penyearah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan tegangan balik berulang maksimum, arus maju rata-rata, dan arus surja.</li>
<li>Tegangan maju maksimum sebagai nilai yang terkait kondisi uji tertentu.</li>
<li>Batas suhu sambungan dan perlunya pemeriksaan disipasi serta kondisi pemasangan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada datasheet onsemi 1N4001–1N4007, 1N4007 memiliki tegangan balik berulang maksimum $V_{RRM}=1000\ \mathrm{V}$, arus maju rata-rata maksimum $I_F(AV)=1\ \mathrm{A}$, arus maju surja maksimum $I_{FSM}=30\ \mathrm{A}$ untuk pulsa setengah sinusoidal 8,3 ms, dan tegangan maju maksimum $V_F=1{,}1\ \mathrm{V}$ pada $I_F=1\ \mathrm{A}$. Batas suhu sambungan yang dicantumkan adalah $T_J=-65$ hingga $+150\ ^\circ\mathrm{C}$. Nilai adalah batas dengan kondisi uji dan pemasangan yang ditentukan datasheet, bukan nilai operasi yang boleh dilampaui. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet (1N4001-D.PDF).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemeriksaan awal tegangan dilakukan dengan memastikan tegangan balik puncak rancangan memenuhi $V_{R,\mathrm{puncak}}\leq V_{RRM}$; pemeriksaan arus rata-rata dilakukan dengan memastikan $I_{F,\mathrm{rata-rata}}\leq I_F(AV)$ dalam kondisi termal yang sesuai. Langkah hitung: tentukan puncak tegangan balik dan arus konduksi dari topologi, bandingkan dengan rating terkait, lalu periksa kondisi uji datasheet, suhu, dan margin desain. Rating surja $I_{FSM}$ hanya berlaku untuk bentuk dan durasi pulsa yang dinyatakan, bukan arus kontinu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tegangan balik puncak yang dihitung pada dioda adalah $700\ \mathrm{V}$, rasio pemanfaatan rating tegangan 1N4007 ialah $700/1000=0{,}70$, sehingga nilai tersebut berada di bawah rating $V_{RRM}$ sebelum margin desain diperhitungkan. Latihan: untuk arus maju rata-rata rancangan $0{,}75\ \mathrm{A}$, hitung persentase pemanfaatan rating $I_F(AV)$ dan sebutkan satu pemeriksaan termal yang masih diperlukan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini memakai rating datasheet 1N4007 dan tidak menganggap angka maksimum sebagai jaminan operasi pada semua kondisi. Tidak membahas regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Parameter $V_{RRM}$ digunakan dalam pemeriksaan PIV pada Subbab D, sedangkan tegangan maju dan arus berpengaruh pada rugi daya dan pemanasan. Subbab E membandingkan pilihan PN dan Schottky untuk kebutuhan penyearahan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $I_{FSM}$ sebagai arus kerja kontinu atau mengabaikan kondisi uji $V_F$ dapat menyebabkan rancangan melampaui kemampuan komponen. Rating tegangan balik bukan pengganti pemeriksaan transien dan margin desain.</p>
</details>

<details>
<summary><h3>D. Tegangan Balik, PIV, dan Pemeriksaan pada Penyearah</h3></summary>
<p><strong>Brief:</strong> Menghubungkan tegangan puncak balik pada dioda dengan PIV dan rating tegangan balik berulang dalam rangkaian penyearah.</p>
<h4>Tujuan</h4>
<p>Setelah subbab ini, pembaca dapat menentukan PIV dioda untuk topologi penyearah dasar dan membandingkannya dengan $V_{RRM}$ datasheet.</p>
<h4>Poin bahasan</h4>
<ul>
<li>PIV sebagai tegangan balik puncak yang ditanggung dioda saat tidak menghantar.</li>
<li>Perbedaan kebutuhan PIV half-wave, full-wave dengan transformator tap tengah, dan bridge.</li>
<li>Pengaruh tegangan sekunder dan kondisi beban terhadap tegangan balik yang harus diperiksa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{PIV}}$ adalah tegangan balik puncak maksimum pada dioda dalam volt (V), $V_m$ adalah amplitudo puncak tegangan sekunder yang relevan dalam volt (V), dan $V_{RRM}$ adalah rating tegangan balik berulang maksimum dioda dalam volt (V). Untuk transformator tap tengah, $V_m$ di sini menyatakan puncak tegangan pada masing-masing setengah lilitan terhadap titik tengah. Sumber: Mohan et al. (2003), Bab 2; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet (1N4001-D.PDF).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penyearah ideal tanpa memperhitungkan transien, hasil dasar yang digunakan ialah half-wave: $V_{\mathrm{PIV}}\approx V_m$; full-wave tap tengah: $V_{\mathrm{PIV}}\approx2V_m$; bridge: $V_{\mathrm{PIV}}\approx V_m$. Langkah hitung: tentukan tegangan puncak lilitan yang sesuai topologi, hitung PIV setiap dioda, lalu bandingkan dengan $V_{RRM}$ dan tambahkan margin sesuai kondisi rancangan. Rumus dasar ini tidak mencakup lonjakan transien atau toleransi sumber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada bridge dengan tegangan sekunder $12\ \mathrm{V_{rms}}$, puncak sekundernya $V_m=\sqrt{2}(12)\approx16{,}97\ \mathrm{V}$, sehingga PIV ideal tiap dioda sekitar $16{,}97\ \mathrm{V}$; rating $V_{RRM}=1000\ \mathrm{V}$ 1N4007 melampaui nilai dasar tersebut. Latihan: hitung PIV ideal tiap dioda untuk penyearah full-wave tap tengah dengan $12\ \mathrm{V_{rms}}$ pada masing-masing setengah lilitan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan PIV dibatasi pada penyearah dasar dan bentuk gelombang ideal; desain proteksi transien terperinci berada di luar cakupan. Tidak membahas regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>PIV menerapkan rating tegangan balik pada Subbab C ke topologi penyearah yang diperkenalkan di Bab 1. Parameter ini menjadi salah satu kriteria pemilihan dioda bersama arus maju dan suhu yang dibahas pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus PIV bridge untuk rangkaian tap tengah menghasilkan pemilihan rating yang keliru. Tegangan RMS tidak boleh langsung dibandingkan dengan PIV tanpa dikonversi ke nilai puncak.</p>
</details>

<details>
<summary><h3>E. Suhu, Rugi Konduksi, dan Perbandingan PN dengan Schottky</h3></summary>
<p><strong>Brief:</strong> Menilai pengaruh rugi konduksi dan suhu terhadap pemilihan dioda PN daya, serta memperkenalkan perbedaan terbatas dengan Schottky.</p>
<h4>Tujuan</h4>
<p>Setelah subbab ini, pembaca dapat mengestimasi rugi konduksi sederhana dan menyebutkan parameter datasheet yang perlu dibandingkan saat memilih dioda PN atau Schottky.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Estimasi rugi konduksi menggunakan tegangan maju dan arus rata-rata.</li>
<li>Pemisahan rating arus dari kemampuan termal pada kondisi pemasangan nyata.</li>
<li>Perbedaan karakteristik PN silikon dan Schottky, termasuk tegangan maju serta rating tegangan balik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_D$ adalah rugi daya dioda dalam watt (W), $V_F$ tegangan maju dalam volt (V), dan $I_{F,\mathrm{avg}}$ arus maju rata-rata dalam ampere (A). Dioda Schottky menggunakan sambungan logam-semikonduktor dan memiliki karakteristik tegangan maju yang dapat lebih rendah, tetapi rating tegangan balik dan arus harus diperiksa pada datasheet tipe spesifik. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet (1N4001-D.PDF); Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet; Mohan et al. (2003), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi sederhana rugi konduksi ialah $P_D\approx V_F I_{F,\mathrm{avg}}$ untuk pendekatan jatuh tegangan konstan. Dalam gelombang berdenyut, perhitungan yang lebih tepat menggunakan rata-rata hasil kali sesaat, $P_D=\frac{1}{T}\int_0^T v_D(t)i_D(t)\,dt$. Langkah hitung: gunakan kurva atau nilai $V_F$ datasheet pada arus relevan, tentukan bentuk arus konduksi, hitung rugi, lalu evaluasi batas suhu sambungan dan kondisi termal pemasangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk estimasi awal 1N4007 pada $I_{F,\mathrm{avg}}=0{,}50\ \mathrm{A}$ dan asumsi $V_F=0{,}9\ \mathrm{V}$, rugi konduksi diperkirakan $P_D\approx0{,}45\ \mathrm{W}$. Nilai $V_F$ tersebut merupakan asumsi perhitungan, bukan rating maksimum datasheet pada $1\ \mathrm{A}$. Latihan: hitung estimasi rugi dengan asumsi $V_F=1{,}0\ \mathrm{V}$ dan arus rata-rata $0{,}30\ \mathrm{A}$, lalu jelaskan mengapa hasil tersebut belum membuktikan suhu sambungan aman.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan Schottky dibatasi pada karakteristik penyearahan dan pemilihan rating; penilaian harus merujuk datasheet tipe tertentu. Bab ini tidak membahas desain regulator switching yang menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan karakteristik I–V pada Subbab B dan rating datasheet pada Subbab C; hasilnya mendukung pemilihan dioda untuk half-wave, full-wave, bridge, dan rangkaian filter kapasitor yang dibahas pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dioda Schottky selalu lebih sesuai hanya karena tegangan majunya lebih rendah mengabaikan rating tegangan balik, arus bocor, dan kondisi suhu. Mengestimasi rugi dengan arus rata-rata saja juga dapat tidak akurat jika bentuk gelombang arus sangat berdenyut.</p>
</details>

</details>

<details>
<summary><h2>Bab 3: Dioda Schottky Daya, Fast Recovery, dan Pemilihan Tegangan-Arus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan karakteristik dioda Schottky dan dioda PN daya, lalu menerapkan parameter tegangan dan arus untuk memilih komponen pada rangkaian penyearah. Pembahasan dibatasi pada penyearah half-wave, full-wave, dan bridge, faktor riak, tegangan PIV, serta filter kapasitor; regulator switching dibahas di Buku 20.</p>

<details>
<summary><h3>A. Struktur dan Karakteristik Dioda Schottky Daya</h3></summary>
<p><strong>Brief:</strong> Mengenali karakteristik sambungan logam–semikonduktor dan pengaruhnya terhadap kinerja penyearah.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menjelaskan perbedaan mekanisme konduksi dioda Schottky dan dioda PN serta mengidentifikasi parameter utamanya dari lembar data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dioda Schottky membentuk penghalang pada antarmuka logam–semikonduktor, bukan sambungan PN.</li>
<li>Tegangan maju relatif rendah, tetapi arus bocor balik umumnya lebih besar daripada dioda PN.</li>
<li>Rangkaian 1N5817–1N5819 Vishay memiliki arus maju rata-rata nominal 1 A; tegangan balik berulang maksimum masing-masing 20 V, 30 V, dan 40 V.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_F$ adalah tegangan maju dalam volt (V), $I_F$ adalah arus maju dalam ampere (A), dan $V_R$ adalah tegangan balik dalam volt (V). Nilai batas komponen harus diperiksa pada kondisi uji dan suhu yang dinyatakan dalam lembar data. Sumber: Vishay General Semiconductor, lembar data 1N5817–1N5819; Rashid (2014), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daya konduksi sesaat diperkirakan dengan $p_D=v_Di_D$ dalam watt (W). Untuk perkiraan pada arus maju yang relatif konstan, gunakan $P_D\approx V_F I_F$; ambil $V_F$ dari kurva atau kondisi uji lembar data pada arus dan suhu yang mendekati operasi. Langkah pemilihan: tentukan arus beban, periksa $V_F$ pada arus tersebut, lalu verifikasi batas arus, tegangan balik, dan disipasi termal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $I_F=0{,}8\ \text{A}$ dan tegangan maju operasi yang dibaca dari lembar data diperkirakan $V_F=0{,}50\ \text{V}$, maka $P_D\approx0{,}50\times0{,}8=0{,}40\ \text{W}$. Latihan: bandingkan daya konduksi dua dioda pada arus 0,6 A menggunakan nilai $V_F$ lembar data masing-masing.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan meliputi sifat dioda Schottky sebagai komponen penyearah. Tidak mencakup rancangan regulator switching, yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memperkenalkan komponen yang dibandingkan dengan dioda PN pada Subbab B, sebelum digunakan dalam penentuan tegangan dan arus pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tegangan maju Schottky tetap sama pada semua arus dan suhu. Mengabaikan arus bocor balik, yang dapat bertambah saat suhu sambungan naik.</p>
</details>

<details>
<summary><h3>B. Fast Recovery dan Perbandingan dengan Dioda PN</h3></summary>
<p><strong>Brief:</strong> Menghubungkan waktu pemulihan balik dan karakteristik penyimpanan muatan dengan pemilihan dioda untuk penyearah.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat membedakan pemulihan balik dioda PN dari komutasi dioda Schottky serta menjelaskan dampaknya pada penyearah frekuensi jala-jala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dioda PN menyimpan muatan pembawa minoritas saat menghantar; ketika bias berubah, muatan tersebut perlu dikeluarkan sebelum kemampuan menahan tegangan balik pulih.</li>
<li>Waktu pemulihan balik $t_{rr}$ adalah parameter dioda PN fast recovery, dengan nilai bergantung pada kondisi pengujian.</li>
<li>Dioda Schottky tidak mengalami pemulihan akibat penyimpanan muatan minoritas seperti dioda PN, tetapi kapasitansi sambungannya tetap dapat memengaruhi transien.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$t_{rr}$ menyatakan waktu pemulihan balik dalam sekon (s); $Q_{rr}$ menyatakan muatan pemulihan balik dalam coulomb (C). Nilai parameter harus dibaca bersama arus, laju perubahan arus, dan suhu uji. Sumber: Rashid (2014), Bab 2; Hart (2011); Vishay General Semiconductor, lembar data 1N5817–1N5819.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Muatan pemulihan dapat diperkirakan dari luas arus balik terhadap waktu, $Q_{rr}=\int i_R(t)\,dt$. Untuk membandingkan dioda, gunakan kondisi uji yang setara; jangan menyimpulkan kinerja hanya dari angka $t_{rr}$ tanpa memeriksa arus dan bentuk gelombang pengujian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika arus pemulihan balik rata-rata 0,20 A berlangsung selama 0,50 $\mu\text{s}$ dengan pendekatan pulsa persegi, maka $Q_{rr}\approx0{,}20\times0{,}50\times10^{-6}=0{,}10\ \mu\text{C}$. Latihan: hitung pendekatan $Q_{rr}$ untuk pulsa segitiga dengan puncak 0,30 A dan durasi 0,40 $\mu\text{s}$.</p>
<h4>Batas Cakupan</h4>
<p>Fast recovery dibahas sebagai karakteristik komponen dan dasar perbandingan penyearah. Pembahasan tidak mencakup desain konverter switching atau rangkaian kendali pada Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan struktur Schottky; subbab ini membandingkannya dengan dioda PN. Dampak pilihan komponen terhadap penyearah dibahas pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan waktu pemulihan balik dengan waktu konduksi maju. Menganggap Schottky bebas dari seluruh efek transien, padahal kapasitansi sambungan dan tata letak rangkaian tetap berpengaruh.</p>
</details>

<details>
<summary><h3>C. Pemilihan Dioda untuk Topologi Penyearah</h3></summary>
<p><strong>Brief:</strong> Menentukan jenis dioda berdasarkan jumlah jalur konduksi, tegangan balik puncak, dan arus pada penyearah.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menentukan tegangan balik berulang minimum dan arus maju yang harus ditinjau untuk penyearah half-wave, full-wave, dan bridge.</p>
<h4>Poin bahasan</h4>
<ul>
<li>PIV adalah tegangan balik puncak yang harus ditahan dioda dalam kondisi operasi rangkaian.</li>
<li>Untuk penyearah half-wave dengan sekunder sinusoidal tanpa filter, PIV ideal tiap dioda setara dengan tegangan puncak sekunder.</li>
<li>Untuk full-wave dengan sadapan tengah, PIV tiap dioda dapat mencapai dua kali tegangan puncak setengah lilitan; untuk bridge ideal, PIV tiap dioda setara dengan tegangan puncak sekunder.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{s,\mathrm{rms}}$ adalah tegangan efektif sekunder dalam volt (V), $V_{s,\mathrm{pk}}=\sqrt{2}V_{s,\mathrm{rms}}$ adalah tegangan puncaknya, dan $V_{\mathrm{RRM}}$ adalah tegangan balik berulang maksimum dioda dalam volt (V). Sumber: Rashid (2014), Bab 2; Mohan, Undeland, dan Robbins (2003); Vishay General Semiconductor, lembar data 1N5817–1N5819.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sinusoidal, hitung $V_{s,\mathrm{pk}}=\sqrt{2}V_{s,\mathrm{rms}}$. Perkiraan PIV ideal ialah $V_{s,\mathrm{pk}}$ untuk half-wave dan bridge, serta $2V_{h,\mathrm{pk}}$ untuk full-wave sadapan tengah, dengan $V_{h,\mathrm{pk}}$ sebagai tegangan puncak satu setengah lilitan. Pilih $V_{\mathrm{RRM}}$ di atas PIV hasil hitung dan verifikasi kondisi transien serta toleransi sumber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bridge yang disuplai sekunder 12 V rms memiliki $V_{s,\mathrm{pk}}=\sqrt{2}\times12=16{,}97\ \text{V}$, sehingga PIV ideal tiap dioda sekitar 16,97 V. Dioda 1N5817 berating 20 V hanya memberi selisih kecil terhadap nilai ideal; evaluasi transien dan toleransi sebelum memilihnya. Latihan: hitung PIV ideal tiap dioda pada full-wave sadapan tengah dengan tegangan 9-0-9 V rms.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan mencakup dioda pada penyearah half-wave, full-wave, dan bridge. Tidak mencakup regulator switching, yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menguraikan perbedaan pemulihan dioda; subbab ini menerapkan pemilihan dioda pada topologi penyearah. Subbab D melanjutkan pemeriksaan rating arus dan tegangan dengan kondisi beban.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tegangan rms sebagai PIV tanpa mengubahnya menjadi tegangan puncak. Menggunakan rumus bridge untuk penyearah full-wave sadapan tengah.</p>
</details>

<details>
<summary><h3>D. Pemilihan Rating Tegangan dan Arus</h3></summary>
<p><strong>Brief:</strong> Memeriksa rating dioda terhadap PIV, arus beban, bentuk gelombang, dan kondisi termal.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menyaring pilihan dioda berdasarkan rating tegangan balik dan arus kerja, lalu mengidentifikasi pemeriksaan termal yang diperlukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>$V_{\mathrm{RRM}}$ harus melebihi tegangan balik puncak aktual, termasuk pengaruh toleransi dan transien yang diperkirakan.</li>
<li>Arus maju rata-rata, arus puncak, dan arus RMS adalah besaran berbeda; rating arus dioda tidak boleh dibandingkan dengan arus beban tanpa mempertimbangkan bentuk gelombang.</li>
<li>Rating arus yang tercantum bergantung pada kondisi pemasangan dan suhu; periksa batas suhu sambungan serta resistansi termal lembar data.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{F(\mathrm{AV})}$ adalah arus maju rata-rata, $I_{F(\mathrm{RMS})}$ adalah arus maju RMS, dan $I_{FSM}$ adalah arus maju surja nonberulang, semuanya dalam ampere (A). $T_J$ adalah suhu sambungan dalam derajat Celsius (°C). Sumber: Vishay General Semiconductor, lembar data 1N5817–1N5819; onsemi, lembar data 1N4001–1N4007; Rashid (2014), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk arus sinusoidal setengah gelombang ideal dengan puncak $I_m$, arus rata-rata satu periode adalah $I_{\mathrm{AV}}=I_m/\pi$ dan arus RMS adalah $I_{\mathrm{RMS}}=I_m/2$. Untuk memilih komponen: hitung PIV dan arus dioda dari bentuk gelombang rangkaian, bandingkan dengan batas lembar data pada suhu aktual, lalu periksa disipasi dan pendinginan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Arus dioda setengah gelombang dengan puncak 2 A memiliki $I_{\mathrm{AV}}=2/\pi\approx0{,}637\ \text{A}$ dan $I_{\mathrm{RMS}}=2/2=1{,}00\ \text{A}$. Karena 1N5817–1N5819 memiliki rating arus maju rata-rata 1 A pada kondisi lembar data, nilai tersebut belum membuktikan kelayakan tanpa pemeriksaan suhu dan kondisi pemasangan. Latihan: tentukan arus rata-rata dan RMS untuk puncak 1,5 A pada bentuk gelombang setengah gelombang ideal.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penentuan rating tegangan dan arus dioda penyearah, termasuk pemeriksaan termal dasar. Tidak mencakup rancangan regulator switching pada Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab C memberikan PIV berdasarkan topologi; subbab ini menggabungkannya dengan kebutuhan arus. Subbab E meninjau dampak filter kapasitor terhadap arus dioda dan riak keluaran.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan arus beban langsung dengan rating arus tanpa menghitung bentuk gelombang. Menggunakan rating maksimum pada suhu acuan tanpa memeriksa derating dan pendinginan.</p>
</details>

<details>
<summary><h3>E. Filter Kapasitor, Riak, dan Verifikasi Pemilihan</h3></summary>
<p><strong>Brief:</strong> Menilai pengaruh kapasitor perata pada riak dan arus pengisian dioda sebagai bagian dari verifikasi pemilihan komponen.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat memperkirakan tegangan riak penyearah berfilter kapasitor dan mengaitkan hasilnya dengan pemeriksaan rating dioda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor mengisi mendekati puncak gelombang penyearah dan menyuplai beban saat tegangan penyearah turun.</li>
<li>Perkiraan riak bergantung pada arus beban, kapasitansi, dan frekuensi pengisian ulang.</li>
<li>Arus pengisian kapasitor berupa pulsa; arus RMS dan arus puncak dioda dapat melampaui perkiraan berdasarkan arus DC beban saja.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Delta V$ adalah tegangan riak puncak-ke-puncak dalam volt (V), $I_L$ adalah arus beban dalam ampere (A), $C$ adalah kapasitansi dalam farad (F), dan $f_r$ adalah frekuensi riak dalam hertz (Hz). Untuk penyearah full-wave, $f_r=2f_s$; untuk half-wave, $f_r=f_s$, dengan $f_s$ sebagai frekuensi sumber. Sumber: Rashid (2014), Bab 2; Hart (2011); Vishay General Semiconductor, lembar data 1N5817–1N5819.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk riak relatif kecil dan beban arus hampir konstan, perkiraan riak ialah $\Delta V\approx I_L/(f_r C)$. Faktor riak didefinisikan sebagai rasio tegangan riak RMS terhadap tegangan DC, $r=V_{r,\mathrm{RMS}}/V_{\mathrm{DC}}$. Hitung riak dari topologi dan nilai kapasitor, lalu periksa ulang tegangan balik, arus pulsa dioda, disipasi, dan rating tegangan kapasitor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Penyearah bridge full-wave 50 Hz dengan $I_L=0{,}5\ \text{A}$ dan $C=2200\ \mu\text{F}$ memiliki $f_r=100\ \text{Hz}$, sehingga $\Delta V\approx0{,}5/(100\times0{,}0022)=2{,}27\ \text{V}$. Latihan: hitung perkiraan riak untuk $I_L=0{,}3\ \text{A}$, $C=1000\ \mu\text{F}$, dan penyearah half-wave pada 60 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup filter kapasitor, faktor riak, dan pemeriksaan dioda pada penyearah. Tidak mencakup regulator switching, yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab D menetapkan rating dioda dari tegangan dan arus; subbab ini menunjukkan bahwa filter kapasitor mengubah bentuk arus serta kebutuhan verifikasi. Materi ini menghubungkan pemilihan komponen dengan bab selanjutnya tentang analisis kinerja penyearah.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi sumber sebagai frekuensi riak pada penyearah full-wave. Menganggap arus dioda sama dengan arus DC beban ketika kapasitor menghasilkan pulsa pengisian.</p>
</details>

</details>

<details>
<summary><h2>Bab 4: Dinamika Reverse Recovery dan Rugi Pensaklaran Dioda Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perilaku dioda PN daya dan Schottky saat beralih dari konduksi maju ke pemblokiran balik, serta cara memperkirakan rugi pensaklarannya dalam half-wave, full-wave, dan bridge rectifier. Pembahasan menghubungkan karakteristik tersebut dengan pemilihan dioda, PIV, ripple, dan filter kapasitor; regulator switching berada di luar cakupan buku ini.</p>

<details>
<summary><h3>A. Muatan Simpan dan Mekanisme Reverse Recovery</h3></summary>
<p><strong>Brief:</strong> Subbab ini menguraikan asal muatan tersimpan pada dioda PN dan mengaitkannya dengan arus balik sesaat setelah tegangan dioda berubah polaritas.</p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme reverse recovery dan menghitung muatan pemulihan dari bentuk gelombang arus balik yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Injeksi dan penyimpanan pembawa muatan minoritas saat dioda PN menghantar maju.</li>
<li>Aliran arus balik sesaat yang mengeluarkan muatan tersimpan sebelum dioda mampu memblokir tegangan balik.</li>
<li>Perbedaan karakter pemulihan dioda PN daya dan Schottky, yang menghantarkan melalui pembawa mayoritas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$i_F$ adalah arus maju dioda, dalam ampere (A); $i_R$ adalah arus balik saat pemulihan, dalam ampere (A); $Q_{rr}$ adalah muatan reverse recovery, dalam coulomb (C). Nilai dan bentuk gelombang pemulihan bergantung pada arus maju sebelum komutasi, laju perubahan arus, suhu, dan rangkaian pengujian. Sumber: Mohan, Undeland, dan Robbins (2003), Bab 2; Erickson dan Maksimović (2020), Bab 4; Vishay General Semiconductor, datasheet 1N5817–1N5819.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Muatan pemulihan ditentukan dari luas arus balik terhadap waktu, $Q_{rr}=\int_{t_0}^{t_1}|i_R(t)|\,dt$. Untuk pendekatan segitiga dengan arus puncak balik $I_{RRM}$ dan durasi pemulihan $t_{rr}$, gunakan $Q_{rr}\approx \frac{1}{2}I_{RRM}t_{rr}$. Tetapkan awal dan akhir interval dari definisi pengukuran yang digunakan, lalu integrasikan bentuk gelombang atau gunakan pendekatan segitiga bila bentuknya mendukung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika bentuk gelombang pendekatan segitiga memiliki $I_{RRM}=0{,}40\ \mathrm{A}$ dan $t_{rr}=2{,}0\ \mathrm{\mu s}$, maka $Q_{rr}\approx \frac{1}{2}(0{,}40)(2{,}0\times10^{-6})=0{,}40\ \mathrm{\mu C}$. Latihan: hitung $Q_{rr}$ untuk $I_{RRM}=0{,}25\ \mathrm{A}$ dan $t_{rr}=1{,}6\ \mathrm{\mu s}$ menggunakan pendekatan yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan dibatasi pada mekanisme pemulihan dioda dalam penyearah dan data karakteristik komponennya. Tidak membahas desain tahap regulator switching; topik tersebut dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar untuk membaca parameter pemulihan pada subbab B dan menghitung energi pada subbab C; kaitannya dengan komutasi dalam rangkaian penyearah dikembangkan pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arus balik sesaat sebagai arus bocor tunak, padahal arus pemulihan bersifat transien. Menggunakan pendekatan segitiga tanpa memeriksa bentuk gelombang atau definisi interval pengukuran.</p>
</details>

<details>
<summary><h3>B. Parameter Pemulihan dan Perbandingan Dioda PN dengan Schottky</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan parameter waktu, arus puncak, dan muatan pemulihan serta menjelaskan batas penafsiran data lembar spesifikasi.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi parameter pemulihan yang relevan dan menggunakannya untuk membandingkan dioda PN daya dengan dioda Schottky tanpa menganggap nilai dari kondisi uji berbeda dapat dibandingkan langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna $t_{rr}$, $I_{RRM}$, dan $Q_{rr}$ serta ketergantungannya pada kondisi pengujian.</li>
<li>Pemulihan dioda PN akibat pengosongan muatan minoritas dan arus transien Schottky yang terutama terkait kapasitansi sambungan.</li>
<li>Keterbatasan data 1N4007 untuk aplikasi dengan komutasi cepat dan pentingnya membaca kondisi ukur pada datasheet.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$t_{rr}$ adalah waktu reverse recovery, dalam sekon (s); $I_{RRM}$ adalah puncak arus balik pemulihan, dalam ampere (A); $Q_{rr}$ adalah muatan pemulihan, dalam coulomb (C). Datasheet dapat mendefinisikan waktu dan muatan dengan kondisi uji yang spesifik; parameter yang tidak dicantumkan tidak boleh dianggap bernilai nol. Sumber: onsemi, datasheet 1N4001–1N4007; Vishay General Semiconductor, datasheet 1N5817–1N5819; Mohan, Undeland, dan Robbins (2003), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan komponen, catat kondisi uji yang menyertai setiap parameter: arus maju awal, laju perubahan arus, tegangan balik, dan suhu. Bila tersedia $I_{RRM}$ serta $t_{rr}$ yang konsisten dengan kondisi uji yang sama, perkiraan muatan dapat dihitung dengan $Q_{rr}\approx \frac{1}{2}I_{RRM}t_{rr}$ untuk bentuk segitiga. Jangan menyimpulkan waktu pemulihan dari jenis semikonduktor saja; verifikasi spesifikasi dan kondisi operasinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebagai ilustrasi, bila pengukuran suatu dioda menghasilkan $I_{RRM}=0{,}30\ \mathrm{A}$ dan $t_{rr}=1{,}0\ \mathrm{\mu s}$ dengan pendekatan segitiga, maka $Q_{rr}\approx0{,}15\ \mathrm{\mu C}$. Angka ini merupakan hasil dari kondisi ilustratif, bukan nilai datasheet 1N4007 atau 1N5819. Latihan: susun daftar kondisi uji yang harus diperiksa sebelum membandingkan parameter pemulihan dua datasheet.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan dibatasi pada dioda penyearah, termasuk contoh keluarga 1N4007 dan 1N5817–1N5819. Subbab ini tidak membahas pemilihan sakelar terkendali atau desain regulator switching, yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan asal muatan pemulihan; hasil perbandingan parameter di sini digunakan untuk memperkirakan energi pada subbab C dan menilai kesesuaian dioda untuk topologi pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan $t_{rr}$ dari dua datasheet tanpa menyamakan kondisi uji. Menyebut Schottky tidak memiliki arus transien sama sekali, padahal kapasitansi sambungan tetap dapat menimbulkan arus saat tegangan berubah.</p>
</details>

<details>
<summary><h3>C. Energi Pemulihan dan Rugi Pensaklaran</h3></summary>
<p><strong>Brief:</strong> Subbab ini membangun estimasi energi yang terkait pemulihan balik dan mengubahnya menjadi daya rata-rata pada frekuensi komutasi yang diketahui.</p>
<h4>Tujuan</h4>
<p>Menghitung perkiraan energi pemulihan dan daya rata-ratanya dari muatan pemulihan, tegangan balik, serta laju komutasi yang ditetapkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Energi pemulihan sebagai integral hasil kali tegangan dan arus selama transien.</li>
<li>Estimasi sederhana berbasis $Q_{rr}$ dan tegangan balik, dengan penekanan pada asumsi pendekatannya.</li>
<li>Pengaruh frekuensi komutasi terhadap daya rata-rata, tanpa menyamakan estimasi tersebut dengan seluruh rugi dioda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$E_{rr}$ adalah energi yang terkait transien pemulihan, dalam joule (J); $V_R$ adalah tegangan balik selama pemulihan, dalam volt (V); $f_s$ adalah frekuensi komutasi, dalam hertz (Hz); $P_{rr}$ adalah daya rata-rata terkait pemulihan, dalam watt (W). Sumber: Mohan, Undeland, dan Robbins (2003), Bab 2 dan 20; Erickson dan Maksimović (2020), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan tegangan balik yang dianggap hampir konstan selama interval pemulihan, gunakan estimasi $E_{rr}\approx V_RQ_{rr}$. Daya rata-rata untuk satu kejadian pemulihan per siklus adalah $P_{rr}\approx f_sE_{rr}$. Untuk ketelitian lebih tinggi, gunakan $E_{rr}=\int_{t_0}^{t_1}v_D(t)i_D(t)\,dt$ dengan konvensi tanda dan batas interval yang konsisten. Estimasi sederhana mengabaikan perubahan tegangan selama transien dan tidak mencakup rugi konduksi atau seluruh rugi kapasitif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $V_R=100\ \mathrm{V}$, $Q_{rr}=0{,}40\ \mathrm{\mu C}$, dan frekuensi kejadian $f_s=50\ \mathrm{Hz}$, maka $E_{rr}\approx100(0{,}40\times10^{-6})=40\ \mathrm{\mu J}$ dan $P_{rr}\approx50(40\times10^{-6})=2{,}0\ \mathrm{mW}$. Latihan: hitung estimasi $E_{rr}$ dan $P_{rr}$ untuk $V_R=200\ \mathrm{V}$, $Q_{rr}=0{,}15\ \mathrm{\mu C}$, dan $f_s=100\ \mathrm{Hz}$.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan dibatasi pada energi pemulihan dioda dalam rangkaian penyearah. Tidak membahas rugi sakelar terkendali atau perancangan regulator switching, yang berada di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menyediakan parameter yang diperlukan untuk estimasi ini; subbab D menjelaskan bagaimana topologi dan bentuk gelombang penyearah menentukan kejadian komutasi, sedangkan subbab E membahas validasi pengukuran.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $V_RQ_{rr}$ sebagai energi akurat ketika tegangan berubah besar selama pemulihan. Mengalikan energi dengan frekuensi yang tidak sesuai dengan jumlah kejadian pemulihan pada dioda yang sedang dianalisis.</p>
</details>

<details>
<summary><h3>D. Komutasi dalam Half-Wave, Full-Wave, dan Bridge Rectifier</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengaitkan reverse recovery dengan pergantian konduksi antardioda pada penyearah serta dampak filter kapasitor terhadap kondisi operasi.</p>
<h4>Tujuan</h4>
<p>Menentukan kapan komutasi dioda terjadi dalam penyearah dan mengidentifikasi faktor rangkaian yang memengaruhi tegangan balik serta arus transiennya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peralihan konduksi pada penyearah half-wave, full-wave, dan bridge ketika polaritas sumber berubah.</li>
<li>Hubungan tegangan balik puncak (PIV) dengan rating tegangan balik dioda, yang bergantung pada topologi dan kondisi rangkaian.</li>
<li>Dampak filter kapasitor: pengisian di sekitar puncak tegangan, pulsa arus pengisian, dan perubahan kondisi arus yang dialami dioda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PIV adalah tegangan balik puncak yang harus ditahan dioda dalam kondisi rangkaian yang ditentukan, dalam volt (V); $v_s$ adalah tegangan sumber, dalam volt (V); $i_D$ adalah arus dioda, dalam ampere (A). Bentuk komutasi aktual dipengaruhi impedansi sumber, beban, kapasitansi, dan tata letak rangkaian. Sumber: Rashid (2014); Hart (2011); Mohan, Undeland, dan Robbins (2003), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan dahulu tegangan balik maksimum setiap dioda dari topologi dan kondisi kerja, lalu pilih rating tegangan balik yang melampaui kebutuhan tersebut dengan margin desain yang sesuai. Pada filter kapasitor, hitung arus dioda dari bentuk gelombang pengisian aktual; jangan menganggap arusnya sama dengan arus beban setiap saat. Untuk frekuensi sumber sinusoidal $f_{\mathrm{line}}$, frekuensi ripple ideal penyearah half-wave adalah $f_{\mathrm{line}}$, sedangkan full-wave dan bridge adalah $2f_{\mathrm{line}}$. Hubungan ini menyatakan frekuensi ripple, bukan otomatis frekuensi pemulihan setiap dioda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada penyearah bridge ideal dengan sumber $12\ \mathrm{V_{rms}}$ sinusoidal, tegangan puncak sumber adalah $12\sqrt{2}\approx16{,}97\ \mathrm{V}$. Tanpa memperhitungkan transien dan parasitik, perkiraan tegangan balik puncak pada dioda bridge berada sekitar tegangan puncak sumber; pemilihan rating tetap memerlukan pemeriksaan kondisi rangkaian dan margin. Latihan: untuk sumber $24\ \mathrm{V_{rms}}$, hitung tegangan puncak sinusoidal dan jelaskan data tambahan yang diperlukan sebelum menetapkan rating PIV dioda.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan meliputi penyearah half-wave, full-wave, bridge, ripple factor, PIV, dan filter kapasitor. Tidak membahas regulator switching, yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menyediakan dasar estimasi energi pemulihan; subbab ini menerapkan konsep tersebut pada topologi penyearah yang telah dibahas dalam cakupan buku dan menyiapkan pengukuran pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan nilai PIV satu topologi pada topologi lain tanpa menurunkan tegangan balik masing-masing dioda. Menganggap ripple factor atau frekuensi ripple cukup untuk menentukan arus puncak dioda pada penyearah berfilter kapasitor.</p>
</details>

<details>
<summary><h3>E. Pengukuran, Validasi, dan Implikasi Pemilihan Dioda</h3></summary>
<p><strong>Brief:</strong> Subbab ini memberikan prosedur evaluasi yang menghubungkan bentuk gelombang terukur, estimasi rugi, dan batas operasi dioda dalam penyearah.</p>
<h4>Tujuan</h4>
<p>Menyusun pemeriksaan terukur untuk memvalidasi reverse recovery, estimasi rugi, dan kecukupan rating dioda dalam kondisi penyearah yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perekaman arus dioda dan tegangan dioda dengan alat ukur serta probe yang sesuai rentang dan bandwidth-nya.</li>
<li>Penentuan interval pemulihan, integrasi muatan, dan evaluasi energi dari bentuk gelombang.</li>
<li>Pemeriksaan rating tegangan balik, arus, suhu, serta kesesuaian kondisi aplikasi dengan kondisi datasheet.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_D(t)$ adalah tegangan anode-ke-katode dioda, dalam volt (V); $i_D(t)$ adalah arus dioda, dalam ampere (A); $Q_{rr}$ dan $E_{rr}$ masing-masing menyatakan muatan dan energi selama interval pemulihan, dalam coulomb (C) dan joule (J). Sumber: onsemi, datasheet 1N4001–1N4007; Vishay General Semiconductor, datasheet 1N5817–1N5819; Erickson dan Maksimović (2020), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur $v_D(t)$ dan $i_D(t)$ pada kondisi operasi yang dicatat, termasuk arus maju awal, suhu, beban, dan konfigurasi filter. Tetapkan batas interval pemulihan secara konsisten; hitung $Q_{rr}=\int_{t_0}^{t_1}|i_R(t)|\,dt$ dan, bila konvensi tanda telah ditentukan, hitung energi melalui $E_{rr}=\int_{t_0}^{t_1}v_D(t)i_D(t)\,dt$. Bandingkan hasil ukur dengan asumsi estimasi dan rating datasheet, sambil mempertimbangkan bandwidth, induktansi parasitik, serta pengaruh probe.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika integrasi arus balik terukur selama interval pemulihan menghasilkan $Q_{rr}=0{,}22\ \mathrm{\mu C}$ dan tegangan balik dapat dianggap konstan sebesar $80\ \mathrm{V}$, estimasi sederhana energinya adalah $E_{rr}\approx80(0{,}22\times10^{-6})=17{,}6\ \mathrm{\mu J}$. Latihan: buat urutan pemeriksaan untuk mengetahui apakah lonjakan arus yang terukur berasal dari pemulihan dioda atau dari kesalahan pengukuran dan parasitik rangkaian.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur berlaku untuk pengujian dioda dalam penyearah dan evaluasi batas operasinya. Tidak mencakup pengujian atau perancangan regulator switching, yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memvalidasi parameter dan estimasi pada subbab A–C serta penerapannya pada topologi subbab D. Hasilnya menjadi dasar pemilihan dioda untuk pembahasan penyearah dan filter dalam bab-bab terkait.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan bandwidth probe atau induktansi sambungan sehingga lonjakan terukur disalahartikan sebagai karakteristik intrinsik dioda. Menilai kecukupan komponen hanya dari arus nominal tanpa memeriksa PIV, suhu, bentuk arus, dan kondisi datasheet.</p>
</details>

</details>

<details>
<summary><h2>Bab 5: Metrik Kinerja Penyearah: Nilai Rata-Rata, RMS, Efisiensi, dan Form Factor</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengukur kinerja penyearah dioda PN daya melalui nilai rata-rata, nilai RMS, efisiensi penyearahan, form factor, dan ripple factor. Pembahasan mencakup penyearah half-wave, full-wave, bridge, serta pengaruh filter kapasitor; pembahasan dibatasi pada penyearah dioda dan tidak mencakup regulator switching yang dibahas di Buku 20.</p>

<details>
<summary><h3>A. Besaran dan Asumsi untuk Analisis Kinerja Penyearah</h3></summary>
<p><strong>Brief:</strong> Menetapkan besaran, notasi, dan asumsi yang dipakai untuk membandingkan bentuk gelombang masukan dan keluaran penyearah.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengidentifikasi besaran masukan dan keluaran serta menyatakan asumsi analisis untuk penyearah dioda dengan beban resistif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tegangan puncak, tegangan rata-rata, tegangan RMS, dan periode gelombang.</li>
<li>Perbedaan nilai rata-rata bertanda dari tegangan keluaran dan nilai rata-rata hasil penyearahan penuh.</li>
<li>Asumsi dioda ideal, beban resistif, serta dampak jatuh tegangan maju dioda nyata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_s(t)$ adalah tegangan masukan sesaat dalam volt (V), $v_o(t)$ tegangan keluaran sesaat dalam volt (V), $V_m$ amplitudo puncak masukan dalam volt (V), $T$ periode dalam sekon (s), dan $f=1/T$ frekuensi dalam hertz (Hz). Untuk penyearah ideal berbeban resistif, tegangan keluaran mengikuti bagian gelombang masukan yang membuat dioda menghantar; dioda nyata memiliki jatuh tegangan maju $V_F$ dalam volt (V). Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sinusoidal, $v_s(t)=V_m\sin(\omega t)$, dengan $\omega=2\pi f$ dalam radian per sekon. Nilai rata-rata selama satu periode adalah $V_{\mathrm{avg}}=\frac{1}{T}\int_0^T v_o(t)\,dt$, sedangkan nilai RMS adalah $V_{\mathrm{rms}}=\sqrt{\frac{1}{T}\int_0^T v_o^2(t)\,dt}$. Tentukan terlebih dahulu interval konduksi dan bentuk $v_o(t)$ pada setiap interval, kemudian integralkan sepanjang periode keluaran yang sedang dianalisis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Masukan sinusoidal memiliki $V_m=10\ \mathrm{V}$ dan $f=50\ \mathrm{Hz}$. Periode masukan adalah $T=1/f=20\ \mathrm{ms}$ dan tegangan masukan RMS adalah $V_m/\sqrt{2}=7{,}07\ \mathrm{V}$. Latihan: tentukan periode ripple keluaran penyearah full-wave yang diberi masukan tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada bentuk gelombang sinusoidal, dioda PN daya seperti 1N4007, dioda Schottky, dan beban resistif atau beban dengan filter kapasitor. Tidak membahas regulator switching yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan notasi untuk subbab B–F dan menggunakan konsep bentuk gelombang penyearah yang telah dikenalkan pada bab sebelumnya; hasilnya menjadi dasar perbandingan pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan periode masukan untuk menghitung frekuensi ripple full-wave tanpa memperhitungkan bahwa frekuensi ripple menjadi dua kali frekuensi masukan. Mengabaikan jatuh tegangan maju dioda saat memperkirakan keluaran rangkaian nyata.</p>
</details>

<details>
<summary><h3>B. Nilai Rata-Rata Half-Wave, Full-Wave, dan Bridge</h3></summary>
<p><strong>Brief:</strong> Menghitung komponen DC keluaran untuk tiga konfigurasi penyearah pada kondisi tanpa filter kapasitor.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung dan membandingkan nilai rata-rata keluaran half-wave, full-wave, dan bridge dari tegangan puncak masukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai rata-rata keluaran half-wave untuk sinusoidal ideal.</li>
<li>Nilai rata-rata keluaran full-wave, termasuk implementasi bridge.</li>
<li>Estimasi keluaran bridge nyata dengan memperhitungkan dua dioda yang menghantar dalam satu lintasan arus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{DC}}$ adalah komponen rata-rata tegangan keluaran dalam volt (V), $V_m$ adalah tegangan puncak sekunder dalam volt (V), dan $V_F$ adalah jatuh tegangan maju satu dioda dalam volt (V). Untuk hasil ideal, dioda dianggap tanpa jatuh tegangan dan beban resistif. Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk half-wave ideal, $V_{\mathrm{DC}}=\frac{V_m}{\pi}$. Untuk full-wave ideal, termasuk bridge, $V_{\mathrm{DC}}=\frac{2V_m}{\pi}$. Pada bridge nyata, pendekatan puncak keluaran adalah $V_{o,\mathrm{p}}\approx V_m-2V_F$, karena dua dioda berada pada lintasan arus. Untuk memperkirakan rata-rata nyata tanpa filter, gunakan bentuk gelombang keluaran yang telah dikurangi jatuh tegangan dioda pada interval konduksi; pendekatan puncak saja tidak menggantikan integrasi bentuk gelombang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_m=20\ \mathrm{V}$ dan dioda ideal, half-wave menghasilkan $V_{\mathrm{DC}}=20/\pi=6{,}37\ \mathrm{V}$, sedangkan full-wave menghasilkan $V_{\mathrm{DC}}=40/\pi=12{,}73\ \mathrm{V}$. Jika bridge menggunakan dioda dengan $V_F=0{,}7\ \mathrm{V}$, puncak keluarannya diperkirakan $20-2(0{,}7)=18{,}6\ \mathrm{V}$. Latihan: hitung nilai rata-rata ideal half-wave dan full-wave untuk $V_m=15\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus rata-rata utama berlaku untuk masukan sinusoidal dan penyearah tanpa filter kapasitor. Perhitungan tidak mencakup regulasi tegangan atau regulator switching yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan notasi A dan menghasilkan komponen DC yang dipakai bersama nilai RMS pada subbab C untuk menghitung efisiensi pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus half-wave untuk bridge sehingga hasil komponen DC menjadi setengah dari nilai yang semestinya. Mengurangi hanya satu jatuh tegangan dioda pada bridge, padahal dua dioda menghantar dalam setiap setengah siklus.</p>
</details>

<details>
<summary><h3>C. Nilai RMS dan Arus Beban Penyearah</h3></summary>
<p><strong>Brief:</strong> Menentukan nilai RMS keluaran yang berkaitan dengan pemanasan beban dan menghitung arus RMS pada beban resistif.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung nilai RMS keluaran half-wave dan full-wave ideal serta arus RMS pada beban resistif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna nilai RMS untuk daya pada beban resistif.</li>
<li>Rumus RMS keluaran half-wave dan full-wave tanpa filter.</li>
<li>Hubungan tegangan RMS, resistansi beban, dan arus RMS.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{rms}}$ adalah tegangan RMS keluaran dalam volt (V), $I_{\mathrm{rms}}$ adalah arus RMS beban dalam ampere (A), dan $R_L$ adalah resistansi beban dalam ohm ($\Omega$). Daya pada beban resistif dihitung menggunakan nilai RMS, bukan nilai rata-rata tegangan. Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk half-wave ideal, $V_{\mathrm{rms}}=V_m/2$. Untuk full-wave ideal, $V_{\mathrm{rms}}=V_m/\sqrt{2}$. Dengan beban resistif, $I_{\mathrm{rms}}=V_{\mathrm{rms}}/R_L$ dan $P_L=V_{\mathrm{rms}}^2/R_L$. Pilih konfigurasi, tentukan $V_m$, gunakan rumus RMS yang sesuai, lalu hitung arus dan daya beban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Penyearah full-wave ideal dengan $V_m=20\ \mathrm{V}$ dan $R_L=100\ \Omega$ menghasilkan $V_{\mathrm{rms}}=20/\sqrt{2}=14{,}14\ \mathrm{V}$, $I_{\mathrm{rms}}=14{,}14/100=0{,}141\ \mathrm{A}$, dan $P_L=14{,}14^2/100=2{,}00\ \mathrm{W}$. Latihan: hitung $V_{\mathrm{rms}}$ dan $I_{\mathrm{rms}}$ untuk half-wave ideal dengan $V_m=12\ \mathrm{V}$ dan $R_L=120\ \Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk keluaran sinusoidal yang disearahkan tanpa filter kapasitor dan beban resistif. Analisis tidak mencakup regulator switching yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi perhitungan nilai rata-rata pada subbab B; nilai RMS dan nilai rata-rata bersama-sama menentukan efisiensi pada subbab D serta form factor pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai rata-rata untuk menghitung daya disipasi beban resistif. Menyamakan RMS half-wave dengan RMS sinusoidal penuh tanpa memperhitungkan interval setengah siklus yang tidak menghantar.</p>
</details>

<details>
<summary><h3>D. Efisiensi Penyearahan</h3></summary>
<p><strong>Brief:</strong> Menilai seberapa besar daya masukan AC pada beban dikonversi menjadi komponen DC keluaran.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung efisiensi penyearahan ideal dari daya DC dan daya total keluaran pada beban resistif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi efisiensi penyearahan sebagai rasio daya DC terhadap daya masukan AC.</li>
<li>Hubungan daya DC dengan nilai rata-rata tegangan dan daya total dengan nilai RMS.</li>
<li>Perbandingan batas ideal half-wave dan full-wave serta pengaruh rugi dioda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\eta$ adalah efisiensi penyearahan tanpa satuan atau dalam persen (%), $P_{\mathrm{DC}}$ adalah daya komponen DC pada beban dalam watt (W), dan $P_{\mathrm{AC}}$ adalah daya total keluaran AC pada beban dalam watt (W). Untuk beban resistif, $P_{\mathrm{DC}}=V_{\mathrm{DC}}^2/R_L$ dan $P_{\mathrm{AC}}=V_{\mathrm{rms}}^2/R_L$. Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi penyearahan adalah $\eta=P_{\mathrm{DC}}/P_{\mathrm{AC}}=(V_{\mathrm{DC}}/V_{\mathrm{rms}})^2$. Untuk half-wave ideal, $\eta=4/\pi^2\approx0{,}406$, atau $40{,}6\%$. Untuk full-wave ideal, $\eta=8/\pi^2\approx0{,}811$, atau $81{,}1\%$. Hitung nilai rata-rata dan RMS pada beban yang sama, kemudian masukkan keduanya ke rasio; rugi konduksi dioda nyata menurunkan efisiensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk half-wave ideal dengan $V_m=10\ \mathrm{V}$, $V_{\mathrm{DC}}=10/\pi=3{,}18\ \mathrm{V}$ dan $V_{\mathrm{rms}}=5\ \mathrm{V}$. Maka $\eta=(3{,}18/5)^2=0{,}405$, atau sekitar $40{,}5\%$ setelah pembulatan. Latihan: hitung efisiensi ideal full-wave menggunakan rasio nilai rata-rata terhadap nilai RMS.</p>
<h4>Batas Cakupan</h4>
<p>Efisiensi yang dihitung adalah efisiensi penyearahan pada beban resistif tanpa filter, dengan model dioda ideal sebagai acuan. Rugi transformator, rugi termal rinci, dan regulator switching yang dibahas di Buku 20 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai hasil subbab B dan C, lalu menjadi dasar untuk menafsirkan kandungan ripple melalui form factor dan ripple factor pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Membagi daya DC dengan daya berdasarkan nilai rata-rata tegangan, bukan daya total yang dihitung dari RMS. Menafsirkan efisiensi ideal sebagai efisiensi pasti rangkaian nyata tanpa memperhitungkan rugi dioda dan komponen lain.</p>
</details>

<details>
<summary><h3>E. Form Factor dan Ripple Factor</h3></summary>
<p><strong>Brief:</strong> Menggunakan rasio RMS terhadap rata-rata untuk mengukur bentuk gelombang keluaran dan kandungan riaknya.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung form factor dan ripple factor penyearah half-wave serta full-wave tanpa filter kapasitor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Form factor sebagai rasio nilai RMS terhadap nilai rata-rata keluaran.</li>
<li>Ripple factor sebagai rasio komponen AC RMS terhadap komponen DC.</li>
<li>Perbandingan bentuk gelombang half-wave dan full-wave berdasarkan kedua metrik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$FF$ adalah form factor tanpa satuan, $r$ adalah ripple factor tanpa satuan, $V_{\mathrm{DC}}$ adalah nilai rata-rata dalam volt (V), dan $V_{\mathrm{rms}}$ adalah nilai RMS total dalam volt (V). Komponen riak RMS dinyatakan sebagai $V_{\mathrm{ac,rms}}$ dalam volt (V). Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$FF=V_{\mathrm{rms}}/V_{\mathrm{DC}}$ dan $r=V_{\mathrm{ac,rms}}/V_{\mathrm{DC}}=\sqrt{FF^2-1}$. Untuk half-wave ideal, $FF=\pi/2\approx1{,}57$ dan $r=\sqrt{\pi^2/4-1}\approx1{,}21$. Untuk full-wave ideal, $FF=\pi/(2\sqrt{2})\approx1{,}11$ dan $r=\sqrt{\pi^2/8-1}\approx0{,}483$. Tentukan dahulu $V_{\mathrm{rms}}$ dan $V_{\mathrm{DC}}$, lalu hitung kedua rasio.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk half-wave ideal, $FF=1{,}57$ dan $r=\sqrt{1{,}57^2-1}\approx1{,}21$. Nilai ini menunjukkan bahwa komponen riak RMS lebih besar daripada komponen DC. Latihan: hitung form factor dan ripple factor full-wave ideal dengan memakai rumus nilai rata-rata dan RMS pada subbab B dan C.</p>
<h4>Batas Cakupan</h4>
<p>Nilai numerik yang diberikan berlaku untuk sinusoidal dan penyearah tanpa filter kapasitor. Dengan filter, bentuk gelombang berubah sehingga metrik harus dihitung dari bentuk gelombang terfilter; regulator switching yang dibahas di Buku 20 tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengolah nilai pada subbab B dan C menjadi metrik kualitas keluaran; subbab F menerapkan konsep ripple pada penyearah dengan filter kapasitor.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tegangan puncak sebagai pengganti nilai RMS dalam perhitungan form factor. Menghitung ripple factor sebagai $V_{\mathrm{rms}}/V_{\mathrm{DC}}$ tanpa mengurangkan komponen DC melalui hubungan kuadrat.</p>
</details>

<details>
<summary><h3>F. Metrik Keluaran dengan Filter Kapasitor dan Batas Dioda</h3></summary>
<p><strong>Brief:</strong> Mengestimasi tegangan, arus, dan riak setelah penyearah diberi filter kapasitor, sambil memeriksa batas dasar dioda daya.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memperkirakan ripple tegangan filter kapasitor dan memeriksa tegangan balik puncak dioda berdasarkan konfigurasi penyearah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengisian kapasitor di sekitar puncak gelombang dan pengosongan melalui beban di antara puncak.</li>
<li>Estimasi riak puncak-ke-puncak untuk penyearah half-wave dan full-wave atau bridge.</li>
<li>PIV dioda dan pemilihan komponen dengan memperhatikan tegangan balik maksimum serta arus beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$C$ adalah kapasitansi filter dalam farad (F), $\Delta V$ adalah ripple tegangan puncak-ke-puncak dalam volt (V), $I_L$ adalah arus beban dalam ampere (A), dan $f_r$ adalah frekuensi ripple dalam hertz (Hz). PIV (peak inverse voltage) adalah tegangan balik puncak yang harus ditahan dioda dalam volt (V). Untuk bridge, dua dioda menghantar pada tiap setengah siklus; rating tegangan balik harus diverifikasi terhadap konfigurasi, tegangan sekunder, dan spesifikasi datasheet. Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 2; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk riak relatif kecil, perkiraan ripple kapasitor adalah $\Delta V\approx I_L/(f_r C)$. Pada half-wave, $f_r=f$; pada full-wave dan bridge, $f_r=2f$. Perkiraan tegangan DC terfilter adalah $V_{\mathrm{DC}}\approx V_{o,\mathrm{p}}-\Delta V/2$, dengan asumsi riak mendekati segitiga. Tentukan konfigurasi, hitung puncak keluaran setelah jatuh tegangan dioda, tentukan $f_r$, lalu perkirakan $\Delta V$ dan periksa rating tegangan balik serta arus dioda terhadap datasheet.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumber sekunder bridge adalah $12\ \mathrm{V_{rms}}$ pada $50\ \mathrm{Hz}$, dengan $V_F=0{,}7\ \mathrm{V}$ per dioda, $R_L=1\ \mathrm{k\Omega}$, dan $C=1000\ \mathrm{\mu F}$. Tegangan puncak sekunder $12\sqrt{2}=16{,}97\ \mathrm{V}$, sehingga puncak keluaran diperkirakan $16{,}97-1{,}4=15{,}57\ \mathrm{V}$. Dengan $f_r=100\ \mathrm{Hz}$, arus beban diperkirakan $15{,}5\ \mathrm{mA}$ dan $\Delta V\approx0{,}0155/(100\times0{,}001)=0{,}155\ \mathrm{V_{pp}}$. Latihan: hitung perkiraan ripple puncak-ke-puncak untuk bridge yang sama jika kapasitansi filter menjadi $470\ \mathrm{\mu F}$.</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan ripple mengasumsikan beban relatif tetap dan riak kecil; hasil akhir dipengaruhi impedansi sumber, resistansi seri, toleransi kapasitor, dan karakteristik dioda. Pemilihan 1N4007 atau Schottky harus merujuk datasheet komponen yang digunakan. Tidak membahas regulator switching yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan ripple factor pada subbab E ke keluaran berfilter serta memakai besaran tegangan dan arus dari subbab B dan C. Materi ini menghubungkan analisis kinerja bab ini dengan pemilihan komponen dan analisis filter pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi masukan $f$ untuk menghitung ripple bridge, padahal ripple-nya berfrekuensi $2f$. Memilih kapasitor atau dioda hanya dari tegangan nominal sekunder tanpa memeriksa tegangan puncak, tegangan balik puncak, dan arus kerja.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Ripple Factor, THD Arus, dan Faktor Daya Masukan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan bentuk gelombang keluaran penyearah setengah-gelombang, gelombang penuh, dan jembatan dengan riak tegangan, harmonik arus masukan, serta faktor daya. Pembahasan mencakup beban resistif dan filter kapasitor dengan dioda PN daya atau Schottky; regulator switching berada di luar cakupan bab ini dan dibahas di Buku 20.</p>

<details>
<summary><h3>A. Ripple Factor pada Penyearah Tanpa Filter</h3></summary>
<p><strong>Brief:</strong> Menentukan komponen riak keluaran dari nilai rata-rata dan nilai efektif tegangan penyearah, lalu membandingkan hasil penyearah setengah-gelombang dan gelombang penuh.</p>
<h4>Tujuan</h4>
<p>Menghitung ripple factor tegangan keluaran penyearah ideal tanpa filter dari nilai efektif total dan nilai DC-nya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai rata-rata keluaran adalah komponen DC, sedangkan nilai efektif mencakup komponen DC dan riak.</li>
<li>Ripple factor mengukur rasio nilai efektif komponen riak terhadap nilai DC.</li>
<li>Penyearah gelombang penuh memiliki ripple factor lebih rendah daripada penyearah setengah-gelombang untuk sumber dan beban resistif yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ripple factor tegangan, $r_v$, adalah rasio nilai efektif komponen riak, $V_{r,\mathrm{rms}}$, terhadap nilai DC keluaran, $V_{\mathrm{DC}}$; semua tegangan dinyatakan dalam volt (V). Dengan pemisahan komponen DC dan riak, $V_{\mathrm{rms}}^2=V_{\mathrm{DC}}^2+V_{r,\mathrm{rms}}^2$. Sumber: Rashid (2014), Bab 3; Hart (2011), bab penyearah dioda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $r_v=V_{r,\mathrm{rms}}/V_{\mathrm{DC}}=\sqrt{(V_{\mathrm{rms}}/V_{\mathrm{DC}})^2-1}$. Untuk dioda ideal dan tegangan masukan sinusoidal dengan nilai puncak $V_m$, penyearah setengah-gelombang menghasilkan $V_{\mathrm{DC}}=V_m/\pi$ dan $V_{\mathrm{rms}}=V_m/2$, sehingga $r_v\approx1{,}21$. Penyearah gelombang penuh menghasilkan $V_{\mathrm{DC}}=2V_m/\pi$ dan $V_{\mathrm{rms}}=V_m/\sqrt{2}$, sehingga $r_v\approx0{,}483$. Prosedur hitung: tentukan kedua nilai tegangan untuk topologi yang digunakan, masukkan ke persamaan, lalu nyatakan rasio sebagai angka tak berdimensi atau persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk penyearah gelombang penuh ideal dengan $V_m=20\ \mathrm{V}$, diperoleh $V_{\mathrm{DC}}=12{,}73\ \mathrm{V}$ dan $V_{\mathrm{rms}}=14{,}14\ \mathrm{V}$. Maka $V_{r,\mathrm{rms}}=\sqrt{14{,}14^2-12{,}73^2}\approx6{,}15\ \mathrm{V}$ dan $r_v\approx0{,}483$ atau $48{,}3\%$. Latihan: hitung $V_{\mathrm{DC}}$, $V_{r,\mathrm{rms}}$, dan $r_v$ untuk penyearah setengah-gelombang ideal dengan $V_m=18\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Hasil numerik menggunakan dioda ideal dan beban resistif; jatuh tegangan maju, impedansi sumber, serta filter kapasitor dapat mengubah bentuk gelombang dan hasil pengukuran. Tidak dibahas regulator switching, yang menjadi materi Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai bentuk gelombang penyearah yang telah diperkenalkan pada bab sebelumnya dan menjadi acuan perbandingan bagi pengaruh filter kapasitor pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $V_{r,\mathrm{rms}}$ dengan $V_{\mathrm{rms}}$ total akan menghitung komponen DC sebagai riak. Kesalahan lain ialah memakai persamaan gelombang penuh untuk keluaran setengah-gelombang.</p>
</details>

<details>
<summary><h3>B. Riak Keluaran dengan Filter Kapasitor</h3></summary>
<p><strong>Brief:</strong> Memperkirakan tegangan riak setelah kapasitor penghalus dan menilai pengaruh frekuensi riak, arus beban, serta nilai kapasitansi.</p>
<h4>Tujuan</h4>
<p>Menghitung pendekatan tegangan riak puncak-ke-puncak dan ripple factor keluaran untuk filter kapasitor pada beban arus hampir konstan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor mengisi ketika tegangan penyearah mendekati puncak dan menyuplai beban di antara puncak-puncak tersebut.</li>
<li>Frekuensi riak penyearah gelombang penuh dua kali frekuensi sumber, sedangkan pada setengah-gelombang frekuensinya sama dengan frekuensi sumber.</li>
<li>Kapasitansi lebih besar atau arus beban lebih kecil cenderung mengurangi riak, tetapi arus pengisian puncak dan stres komponen dapat meningkat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{r(pp)}$ adalah tegangan riak puncak-ke-puncak dalam volt (V), $I_L$ adalah arus beban dalam ampere (A), $C$ adalah kapasitansi dalam farad (F), dan $f_r$ adalah frekuensi riak dalam hertz (Hz). Sumber: Rashid (2014), Bab 3; Mohan, Undeland, dan Robbins (2003), pembahasan penyearah dan filter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan riak segitiga kecil, gunakan $V_{r(pp)}\approx I_L/(f_r C)$, dengan $f_r=f_s$ untuk setengah-gelombang dan $f_r=2f_s$ untuk gelombang penuh pada frekuensi sumber $f_s$. Perkiraan riak efektifnya $V_{r,\mathrm{rms}}\approx V_{r(pp)}/(2\sqrt{3})$. Jika nilai DC keluaran diketahui atau diperkirakan, hitung $r_v\approx V_{r,\mathrm{rms}}/V_{\mathrm{DC}}$. Langkah hitung: tentukan topologi dan $f_r$, masukkan arus beban serta kapasitansi, lalu evaluasi asumsi riak kecil dan arus beban hampir konstan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Penyearah jembatan pada sumber $50\ \mathrm{Hz}$ menyuplai $I_L=0{,}10\ \mathrm{A}$ dengan $C=1000\ \mathrm{\mu F}$; maka $f_r=100\ \mathrm{Hz}$ dan $V_{r(pp)}\approx0{,}10/(100\times0{,}001)=1{,}0\ \mathrm{V}$. Jika $V_{\mathrm{DC}}\approx12\ \mathrm{V}$, maka $V_{r,\mathrm{rms}}\approx0{,}289\ \mathrm{V}$ dan $r_v\approx0{,}0241$ atau $2{,}41\%$. Latihan: hitung perkiraan $V_{r(pp)}$ untuk beban $0{,}15\ \mathrm{A}$, kapasitor $1500\ \mathrm{\mu F}$, dan penyearah gelombang penuh pada sumber $60\ \mathrm{Hz}$.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan merupakan pendekatan untuk riak relatif kecil, kapasitor ideal, dan arus beban yang tidak berubah tajam; toleransi kapasitor, ESR, resistansi sumber, serta karakteristik dioda memengaruhi hasil nyata. Tidak dibahas regulator switching, yang menjadi materi Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memperluas ripple factor pada Subbab A dengan filter kapasitor dan menyiapkan pembahasan arus masukan terdistorsi pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi sumber sebagai frekuensi riak pada penyearah gelombang penuh menghasilkan taksiran riak dua kali terlalu besar. Menggunakan rumus tanpa memeriksa arus beban dan riak relatif dapat membuat pendekatan tidak sah.</p>
</details>

<details>
<summary><h3>C. THD Arus Masukan Penyearah</h3></summary>
<p><strong>Brief:</strong> Menguraikan distorsi arus masukan melalui komponen harmonik dan menghitung total harmonic distortion (THD) berdasarkan komponen fundamental.</p>
<h4>Tujuan</h4>
<p>Menghitung THD arus dari nilai efektif komponen harmonik dan menjelaskan mengapa filter kapasitor dapat menghasilkan arus masukan berpulsa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>THD arus membandingkan gabungan komponen harmonik dengan komponen fundamental, bukan dengan nilai DC keluaran.</li>
<li>Filter kapasitor menarik arus pengisian terutama di sekitar puncak tegangan, sehingga arus masukan dapat memiliki puncak sempit.</li>
<li>Spektrum harmonik dipengaruhi topologi penyearah, beban, impedansi sumber, dan nilai filter.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_1$ adalah nilai efektif komponen fundamental arus masukan dalam ampere (A), sedangkan $I_h$ adalah nilai efektif harmonik orde $h$ dalam ampere. THD arus, dinotasikan $\mathrm{THD}_I$, merupakan besaran tak berdimensi dan sering dinyatakan dalam persen. Sumber: IEC 61000-3-2 (2018), metode dan batas emisi arus harmonik; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $\mathrm{THD}_I=\sqrt{\sum_{h=2}^{\infty} I_h^2}/I_1$. Untuk spektrum yang diukur hingga orde $H$, gunakan $\mathrm{THD}_I\approx\sqrt{\sum_{h=2}^{H} I_h^2}/I_1$. Langkah hitung: ambil nilai efektif fundamental dan harmonik pada kondisi operasi yang sama, jumlahkan kuadrat komponen harmonik, akarkan, lalu bagi dengan $I_1$ dan kalikan $100\%$ bila hendak menyajikan persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $I_1=1{,}00\ \mathrm{A}$, $I_3=0{,}30\ \mathrm{A}$, dan $I_5=0{,}20\ \mathrm{A}$, dengan harmonik lain diabaikan, diperoleh $\mathrm{THD}_I=\sqrt{0{,}30^2+0{,}20^2}/1{,}00\approx0{,}361$, yaitu $36{,}1\%$. Latihan: hitung THD jika $I_1=0{,}80\ \mathrm{A}$, $I_3=0{,}24\ \mathrm{A}$, dan $I_5=0{,}12\ \mathrm{A}$.</p>
<h4>Batas Cakupan</h4>
<p>THD adalah ukuran spektral dan tidak dengan sendirinya membuktikan kesesuaian terhadap batas emisi. Penerapan IEC 61000-3-2 bergantung pada ruang lingkup, kelas peralatan, kondisi uji, serta batas harmonik yang relevan; bab ini tidak merancang regulator switching yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Bentuk arus berpulsa yang dikaitkan dengan filter kapasitor pada Subbab B menjadi masukan untuk analisis faktor daya pada Subbab D; metode pengukuran harmonik menjadi konteks evaluasi pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan komponen fundamental ke dalam pembilang THD menghasilkan nilai yang keliru. Membandingkan THD hasil pengukuran dengan satu batas IEC tanpa memeriksa kelas peralatan dan kondisi uji juga tidak sahih.</p>
</details>

<details>
<summary><h3>D. Faktor Daya Masukan dan Distorsi</h3></summary>
<p><strong>Brief:</strong> Menghubungkan daya aktif dengan nilai efektif tegangan dan arus masukan, serta membedakan faktor daya total dari faktor perpindahan.</p>
<h4>Tujuan</h4>
<p>Menghitung faktor daya masukan dari daya aktif dan nilai efektif, lalu mengidentifikasi pengaruh distorsi arus pada tegangan sumber sinusoidal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Faktor daya total didefinisikan sebagai rasio daya aktif terhadap hasil kali nilai efektif tegangan dan arus.</li>
<li>Untuk tegangan sinusoidal, faktor daya dipengaruhi faktor perpindahan fundamental dan distorsi arus.</li>
<li>Arus berpulsa pada penyearah dengan filter kapasitor dapat menurunkan faktor daya walaupun tegangan dan arus fundamental hampir sefase.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P$ adalah daya aktif dalam watt (W), $V_{\mathrm{rms}}$ adalah tegangan efektif dalam volt (V), dan $I_{\mathrm{rms}}$ adalah arus efektif dalam ampere (A). Faktor daya total dinotasikan $\mathrm{PF}$; faktor perpindahan fundamental adalah $\cos\phi_1$, dengan $\phi_1$ sudut fase antara tegangan dan arus fundamental. Sumber: Rashid (2014), Bab 3; Hart (2011), pembahasan faktor daya penyearah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $\mathrm{PF}=P/(V_{\mathrm{rms}}I_{\mathrm{rms}})$. Untuk tegangan sinusoidal dan arus yang memuat harmonik, dengan harmonik arus ortogonal terhadap fundamental, $\mathrm{PF}\approx(I_1/I_{\mathrm{rms}})\cos\phi_1$. Jika arus fundamental sefase dengan tegangan, $\cos\phi_1\approx1$ dan, dengan harmonik lengkap, $I_{\mathrm{rms}}=I_1\sqrt{1+\mathrm{THD}_I^2}$ sehingga $\mathrm{PF}\approx1/\sqrt{1+\mathrm{THD}_I^2}$. Prosedur: ukur atau hitung $P$, $V_{\mathrm{rms}}$, dan $I_{\mathrm{rms}}$ pada titik masukan yang sama; gunakan persamaan rasio daya untuk faktor daya total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Masukan penyearah menerima $V_{\mathrm{rms}}=120\ \mathrm{V}$ dan $I_{\mathrm{rms}}=0{,}50\ \mathrm{A}$, dengan daya aktif terukur $P=48\ \mathrm{W}$. Faktor dayanya $\mathrm{PF}=48/(120\times0{,}50)=0{,}80$. Latihan: tentukan faktor daya untuk $V_{\mathrm{rms}}=230\ \mathrm{V}$, $I_{\mathrm{rms}}=0{,}20\ \mathrm{A}$, dan $P=36{,}8\ \mathrm{W}$.</p>
<h4>Batas Cakupan</h4>
<p>Hubungan pendekatan antara THD dan faktor daya mengasumsikan tegangan sinusoidal dan spektrum arus yang memadai. Bentuk gelombang sumber yang terdistorsi memerlukan pengukuran daya dan faktor daya yang sesuai; tidak dibahas regulator switching, yang menjadi materi Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan THD arus dari Subbab C untuk menjelaskan komponen distorsi faktor daya dan menyiapkan pengujian serta interpretasi standar pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan faktor daya total dengan $\cos\phi_1$ mengabaikan distorsi arus. Menghitung faktor daya hanya dari tegangan dan arus puncak, bukan nilai efektif dan daya aktif, juga menghasilkan nilai yang tidak tepat.</p>
</details>

<details>
<summary><h3>E. Evaluasi Terpadu dan Acuan IEC 61000-3-2</h3></summary>
<p><strong>Brief:</strong> Menyusun evaluasi terukur atas riak keluaran, THD arus, faktor daya, dan kecocokan konteks pengujian harmonik untuk rangkaian penyearah dalam batas cakupan buku.</p>
<h4>Tujuan</h4>
<p>Mengolah data keluaran dan masukan penyearah untuk memperoleh ripple factor, THD arus, dan faktor daya, serta menyatakan batas interpretasi terhadap IEC 61000-3-2.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Besaran keluaran dan masukan perlu diukur serentak pada kondisi sumber, beban, dan konfigurasi filter yang dicatat.</li>
<li>Ripple factor, THD arus, dan faktor daya menjawab pertanyaan yang berbeda sehingga tidak saling menggantikan.</li>
<li>Penilaian emisi harmonik berdasarkan IEC memerlukan identifikasi ruang lingkup dan kelas peralatan yang berlaku, bukan sekadar perbandingan THD.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{DC}}$ adalah komponen DC keluaran (V), $V_{r,\mathrm{rms}}$ adalah riak efektif (V), $I_h$ adalah harmonik arus orde $h$ (A), dan $\mathrm{PF}$ adalah faktor daya total. IEC 61000-3-2 menetapkan batas emisi arus harmonik untuk peralatan yang termasuk dalam ruang lingkupnya; THD bukan pengganti batas individual harmonik. Sumber: IEC 61000-3-2 (2018); Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung berurutan $r_v=V_{r,\mathrm{rms}}/V_{\mathrm{DC}}$, $\mathrm{THD}_I=\sqrt{\sum_{h=2}^{H}I_h^2}/I_1$, dan $\mathrm{PF}=P/(V_{\mathrm{rms}}I_{\mathrm{rms}})$. Catat topologi, frekuensi sumber, beban, nilai kapasitor, jenis dioda, serta titik dan kondisi pengukuran. Untuk telaah IEC, identifikasi dahulu apakah peralatan dan kondisi operasinya berada dalam ruang lingkup standar, tentukan kelasnya, lalu evaluasi komponen harmonik yang diwajibkan terhadap batas terkait.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam suatu pengukuran, $V_{\mathrm{DC}}=12{,}0\ \mathrm{V}$, $V_{r,\mathrm{rms}}=0{,}30\ \mathrm{V}$, $I_1=0{,}50\ \mathrm{A}$, jumlah kuadrat harmonik yang tercatat adalah $\sum I_h^2=0{,}0325\ \mathrm{A^2}$, dan $I_{\mathrm{rms}}=0{,}540\ \mathrm{A}$. Diperoleh $r_v=0{,}025$ atau $2{,}5\%$, $\mathrm{THD}_I=\sqrt{0{,}0325}/0{,}50\approx36{,}1\%$, dan bila $P=55{,}1\ \mathrm{W}$ serta $V_{\mathrm{rms}}=230\ \mathrm{V}$, $\mathrm{PF}\approx55{,}1/(230\times0{,}540)=0{,}444$. Latihan: gunakan data $V_{\mathrm{DC}}=10\ \mathrm{V}$, $V_{r,\mathrm{rms}}=0{,}20\ \mathrm{V}$, $I_1=0{,}40\ \mathrm{A}$, $I_3=0{,}16\ \mathrm{A}$, $I_5=0{,}12\ \mathrm{A}$, $V_{\mathrm{rms}}=120\ \mathrm{V}$, $I_{\mathrm{rms}}=0{,}50\ \mathrm{A}$, dan $P=48\ \mathrm{W}$ untuk menghitung ketiga indikator; nyatakan informasi tambahan yang diperlukan sebelum mengklaim kesesuaian IEC.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi terbatas pada dioda PN daya seperti 1N4007, dioda Schottky, penyearah setengah-gelombang, gelombang penuh atau jembatan, serta filter kapasitor. Penentuan kesesuaian standar mensyaratkan verifikasi ruang lingkup dan prosedur IEC yang berlaku; regulator switching tidak dibahas dan menjadi materi Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum ripple factor dari Subbab A dan B, THD arus dari Subbab C, serta faktor daya dari Subbab D; hasilnya menjadi dasar untuk membandingkan pilihan topologi penyearah pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ripple factor keluaran dapat digunakan sebagai ukuran langsung emisi harmonik masukan mencampur dua besaran pada sisi rangkaian yang berbeda. Menyatakan rangkaian lulus IEC hanya berdasarkan angka THD, tanpa kelas peralatan dan pengujian harmonik yang dipersyaratkan, merupakan penarikan kesimpulan yang tidak memadai.</p>
</details>

</details>

<details>
<summary><h2>Bab 7: Half-Wave Rectifier dengan Beban Resistif (R)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penyearah setengah gelombang dengan dioda PN daya dan beban resistif, meliputi bentuk gelombang, nilai rata-rata dan efektif, daya, serta pemilihan rating dioda. Analisis utama menggunakan model dioda ideal; pengaruh jatuh tegangan maju dibahas sebagai pendekatan praktis, sedangkan filter kapasitor, penyearah gelombang penuh, dan bridge dibatasi pada keterkaitan tanpa analisis mendalam.</p>

<details>
<summary><h3>A. Topologi dan Bentuk Gelombang Penyearah Setengah Gelombang</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi rangkaian half-wave rectifier dan hubungan antara tegangan masukan, keadaan dioda, serta bentuk gelombang beban.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menggambar dan menentukan keadaan dioda pada setiap setengah siklus untuk rangkaian half-wave rectifier dengan beban resistif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susunan sumber AC, dioda seri, dan resistor beban.</li>
<li>Konduksi dioda selama setengah siklus positif dan kondisi bias balik selama setengah siklus negatif.</li>
<li>Hubungan bentuk gelombang tegangan masukan, tegangan keluaran, dan arus beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_s(t)$ adalah tegangan masukan sesaat dalam volt (V), $V_m$ adalah amplitudo puncak tegangan masukan dalam volt (V), $\omega$ adalah frekuensi sudut dalam radian per detik (rad/s), $R$ adalah resistansi beban dalam ohm ($\Omega$), dan $v_o(t)$ serta $i_o(t)$ adalah tegangan dan arus keluaran sesaat. Untuk model ideal, $v_s(t)=V_m\sin(\omega t)$; Sumber: Hart (2011), Bab 3; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dioda ideal dan beban resistif, $v_o(t)=V_m\sin(\omega t)$ saat $\sin(\omega t)\ge 0$, sedangkan $v_o(t)=0$ saat $\sin(\omega t)\lt 0$. Arus beban diperoleh dari hukum Ohm, $i_o(t)=v_o(t)/R$. Tentukan polaritas sumber pada tiap setengah siklus, tetapkan dioda forward-biased atau reverse-biased, lalu hitung keluaran dari keadaan tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sumber $v_s(t)=10\sin(100\pi t)$ V dan $R=100\,\Omega$, tegangan keluaran puncak ideal adalah 10 V dan arus beban puncak adalah $10/100=0{,}10$ A. Pada setengah siklus negatif, keluaran ideal bernilai 0 V. Latihan: gambarkan $v_s(t)$ dan $v_o(t)$ selama dua periode, lalu tandai interval konduksi dioda.</p>
<h4>Batas Cakupan</h4>
<p>Analisis subbab ini menggunakan sumber sinusoidal dan satu dioda seri dengan beban R; karakteristik transien, induktansi sumber, dan pemodelan termal terperinci tidak dibahas. Regulator switching tidak termasuk cakupan bab ini dan dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan topologi dan bentuk gelombang yang menjadi dasar perhitungan pada Subbab B dan C. Materi ini melanjutkan pengenalan dioda PN daya dan menjadi pijakan untuk pembahasan rating dioda pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menganggap dioda menghantarkan pada kedua setengah siklus atau menggambar keluaran negatif saat dioda ideal sedang reverse-biased.</p>
</details>

<details>
<summary><h3>B. Nilai Rata-Rata dan Nilai Efektif</h3></summary>
<p><strong>Brief:</strong> Menghitung komponen DC dan nilai RMS tegangan serta arus keluaran untuk half-wave rectifier ideal dengan beban R.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung tegangan dan arus keluaran rata-rata serta RMS dari amplitudo masukan dan resistansi beban.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integrasi bentuk gelombang keluaran selama satu periode.</li>
<li>Nilai rata-rata tegangan dan arus keluaran.</li>
<li>Nilai RMS tegangan dan arus pada beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{DC}$ dan $I_{DC}$ adalah nilai rata-rata tegangan dan arus keluaran dalam volt (V) dan ampere (A); $V_{o,\mathrm{rms}}$ dan $I_{o,\mathrm{rms}}$ adalah nilai RMS dalam V dan A; $T$ adalah periode dalam sekon (s). Simbol $V_m$ dan $R$ mengikuti definisi Subbab A. Sumber: Hart (2011), Bab 3; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk bentuk gelombang setengah sinus ideal, $V_{DC}=\frac{1}{T}\int_0^T v_o(t)\,dt=\frac{V_m}{\pi}$ dan $V_{o,\mathrm{rms}}=\sqrt{\frac{1}{T}\int_0^T v_o^2(t)\,dt}=\frac{V_m}{2}$. Karena bebannya resistif, $I_{DC}=V_{DC}/R=V_m/(\pi R)$ dan $I_{o,\mathrm{rms}}=V_{o,\mathrm{rms}}/R=V_m/(2R)$. Jika masukan dinyatakan sebagai nilai RMS sinusoidal $V_{s,\mathrm{rms}}$, gunakan $V_m=\sqrt{2}V_{s,\mathrm{rms}}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_{s,\mathrm{rms}}=12$ V dan $R=100\,\Omega$, diperoleh $V_m=16{,}97$ V, $V_{DC}=16{,}97/\pi=5{,}40$ V, $V_{o,\mathrm{rms}}=8{,}49$ V, $I_{DC}=54{,}0$ mA, dan $I_{o,\mathrm{rms}}=84{,}9$ mA. Latihan: ulangi perhitungan untuk sumber 9 V RMS dan beban $220\,\Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus tertutup di atas berlaku untuk dioda ideal dan masukan sinusoidal tanpa filter. Efek jatuh tegangan maju dibahas sebagai pendekatan, bukan sebagai pengganti analisis bentuk gelombang rinci; regulator switching tidak termasuk cakupan bab ini dan dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Nilai rata-rata dan RMS pada subbab ini digunakan untuk menentukan daya dan ripple pada Subbab C serta arus dioda pada Subbab D. Hasilnya juga menjadi acuan perbandingan dengan penyearah gelombang penuh pada bab selanjutnya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang umum ialah memakai $V_m/2$ sebagai nilai rata-rata, padahal besaran itu adalah nilai RMS keluaran, atau memakai nilai RMS masukan sebagai amplitudo puncak tanpa faktor $\sqrt{2}$.</p>
</details>

<details>
<summary><h3>C. Daya Beban dan Faktor Ripple</h3></summary>
<p><strong>Brief:</strong> Menghubungkan nilai RMS keluaran dengan daya pada resistor serta mengukur kandungan AC keluaran melalui faktor ripple.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung daya beban dan faktor ripple half-wave rectifier ideal dari nilai keluaran yang telah ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daya rata-rata yang terdisipasi pada resistor beban.</li>
<li>Pemisahan komponen DC dan komponen AC keluaran.</li>
<li>Definisi dan nilai faktor ripple untuk penyearah setengah gelombang tanpa filter.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_R$ adalah daya rata-rata pada resistor dalam watt (W), $V_{AC,\mathrm{rms}}$ adalah nilai RMS komponen AC keluaran dalam volt (V), dan $r$ adalah faktor ripple tanpa satuan. Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daya beban adalah $P_R=V_{o,\mathrm{rms}}^2/R=I_{o,\mathrm{rms}}^2R$. Komponen AC RMS memenuhi $V_{AC,\mathrm{rms}}=\sqrt{V_{o,\mathrm{rms}}^2-V_{DC}^2}$, sehingga $r=V_{AC,\mathrm{rms}}/V_{DC}=\sqrt{(V_{o,\mathrm{rms}}/V_{DC})^2-1}$. Untuk keluaran half-wave ideal tanpa filter, $r=\sqrt{\pi^2/4-1}\approx 1{,}21$. Hitung nilai rata-rata dan RMS terlebih dahulu, kemudian substitusikan ke persamaan daya dan ripple.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kondisi pada Subbab B, $P_R=(8{,}49)^2/100\approx0{,}72$ W. Faktor ripple idealnya $r\approx1{,}21$, sedangkan komponen AC RMS-nya sekitar $\sqrt{8{,}49^2-5{,}40^2}=6{,}55$ V. Latihan: hitung daya dan komponen AC RMS untuk $V_m=20$ V dan $R=200\,\Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Faktor ripple yang dihitung berlaku untuk keluaran tanpa filter kapasitor dan beban resistif. Pengaruh filter kapasitor terhadap ripple dibahas pada bagian buku yang membahas filter, bukan sebagai asumsi dalam rumus subbab ini; regulator switching tidak termasuk cakupan bab ini dan dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai hasil Subbab B dan memberi ukuran kuantitatif kualitas keluaran sebelum penyaringan. Perbandingan nilai ripple dengan penyearah full-wave dan bridge dilanjutkan pada bab terkait.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menghitung daya memakai $V_{DC}^2/R$ saja; cara itu hanya menghitung daya yang terkait komponen DC, bukan daya total pada resistor yang dialiri gelombang berdenyut.</p>
</details>

<details>
<summary><h3>D. Arus Dioda dan PIV</h3></summary>
<p><strong>Brief:</strong> Menentukan arus dioda pada kondisi ideal dan tegangan balik puncak yang harus ditahan dioda dalam rangkaian half-wave tanpa kapasitor.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung arus puncak, arus rata-rata, arus RMS dioda, dan PIV untuk memilih rating dioda awal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan arus dioda dan arus beban selama interval konduksi.</li>
<li>Arus puncak, rata-rata, dan RMS dioda untuk gelombang setengah sinus.</li>
<li>Makna PIV dan pembandingan dengan rating tegangan balik dioda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{D,\mathrm{pk}}$ adalah arus puncak dioda dalam ampere (A), $I_{D,\mathrm{avg}}$ adalah arus rata-rata dioda dalam A, $I_{D,\mathrm{rms}}$ adalah arus RMS dioda dalam A, dan PIV adalah tegangan balik puncak dalam volt (V). $V_{RRM}$ menyatakan rating tegangan balik berulang maksimum dalam V. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dioda ideal dan beban R tanpa kapasitor, $I_{D,\mathrm{pk}}=V_m/R$, $I_{D,\mathrm{avg}}=V_m/(\pi R)$, dan $I_{D,\mathrm{rms}}=V_m/(2R)$. PIV dioda pada rangkaian ini adalah $V_m$. Tentukan nilai puncak sumber, hitung arus dengan rumus tersebut, lalu pastikan rating tegangan balik berulang dan kemampuan arus dioda memadai dengan mempertimbangkan kondisi operasi serta margin desain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_{s,\mathrm{rms}}=12$ V dan $R=100\,\Omega$, $I_{D,\mathrm{pk}}=16{,}97/100=0{,}170$ A, $I_{D,\mathrm{avg}}=54{,}0$ mA, $I_{D,\mathrm{rms}}=84{,}9$ mA, dan PIV $=16{,}97$ V. Latihan: untuk sumber 24 V RMS dan $R=330\,\Omega$, hitung tiga nilai arus dioda dan PIV.</p>
<h4>Batas Cakupan</h4>
<p>Rumus PIV ini berlaku untuk half-wave rectifier tanpa filter kapasitor; kapasitor keluaran dapat mengubah tegangan balik yang dialami dioda dan harus dianalisis pada konfigurasi terkait. Data arus dan tegangan komponen harus diverifikasi pada lembar data; regulator switching tidak termasuk cakupan bab ini dan dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan bentuk gelombang Subbab A dan nilai arus Subbab B untuk menetapkan besaran awal pemilihan komponen. PIV juga menjadi dasar perbandingan topologi dengan penyearah gelombang penuh dan bridge pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan desain yang nyata ialah memilih dioda hanya berdasarkan arus rata-rata tanpa memeriksa arus puncak dan rating tegangan balik. Nilai PIV half-wave tanpa kapasitor tidak boleh langsung diterapkan pada rangkaian dengan filter kapasitor.</p>
</details>

<details>
<summary><h3>E. Perkiraan Praktis dan Verifikasi Rangkaian</h3></summary>
<p><strong>Brief:</strong> Menggunakan model jatuh tegangan maju sebagai perkiraan awal dan memeriksa hasil perhitungan ideal terhadap pengukuran rangkaian sederhana.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat memperkirakan perubahan tegangan keluaran akibat jatuh tegangan maju dioda dan menyusun prosedur verifikasi yang aman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan model dioda ideal dan model jatuh tegangan maju konstan.</li>
<li>Perkiraan tegangan serta arus keluaran puncak dengan dioda nyata.</li>
<li>Pengukuran bentuk gelombang dan pemeriksaan kesesuaian terhadap hasil analitis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_F$ adalah jatuh tegangan maju dioda dalam volt (V), $V_{o,\mathrm{pk}}$ adalah tegangan keluaran puncak dalam V, dan $I_{o,\mathrm{pk}}$ adalah arus puncak beban dalam A. Nilai $V_F$ bergantung pada jenis dioda dan arus operasi; gunakan data lembar komponen, bukan satu angka tetap untuk semua kondisi. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam pendekatan jatuh tegangan konstan, saat dioda menghantar $v_o(t)\approx v_s(t)-V_F$ apabila $v_s(t)\gt V_F$; selain itu arus dioda mendekati nol. Perkiraan puncak keluaran ialah $V_{o,\mathrm{pk}}\approx V_m-V_F$, dan $I_{o,\mathrm{pk}}\approx(V_m-V_F)/R$. Langkah verifikasi: periksa polaritas komponen, gunakan sumber AC terisolasi bertegangan rendah, ukur tegangan sekunder dan keluaran dengan osiloskop, lalu bandingkan amplitudo serta interval konduksi dengan model yang digunakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_m=10$ V, $R=100\,\Omega$, dan asumsi ilustratif $V_F=0{,}7$ V, diperoleh $V_{o,\mathrm{pk}}\approx9{,}3$ V dan $I_{o,\mathrm{pk}}\approx93$ mA. Nilai tersebut adalah perkiraan; nilai aktual bergantung pada karakteristik dioda dan arus. Latihan: gunakan nilai $V_F$ pada lembar data dioda yang ditentukan pengajar untuk memperkirakan keluaran puncak pada $V_m=15$ V dan $R=150\,\Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Model jatuh tegangan konstan tidak menggantikan kurva arus-tegangan dan tidak mencakup pemanasan, kapasitansi sambungan, atau transien. Schottky dapat memiliki karakteristik maju berbeda dari dioda PN silikon; pemilihannya tetap harus mengacu pada lembar data. Filter kapasitor dan regulator switching tidak dianalisis di sini; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memeriksa hasil ideal Subbab A–D dengan pendekatan dioda nyata. Pembahasan bentuk gelombang dan rating menjadi landasan untuk bab penyearah full-wave, bridge, serta bagian buku tentang filter kapasitor.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menganggap $V_F$ konstan untuk semua arus dan temperatur, atau menghubungkan osiloskop ke rangkaian tanpa memastikan isolasi serta batas tegangan alat ukur.</p>
</details>

</details>

<details>
<summary><h2>Bab 8: Half-Wave Rectifier dengan Beban RL dan Dioda Freewheeling</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengaruh induktansi beban terhadap arus dan tegangan pada penyearah setengah gelombang, serta fungsi dioda freewheeling untuk menyediakan lintasan arus induktor saat sumber berubah polaritas. Pembahasan dibatasi pada dioda PN daya, bentuk gelombang, nilai rata-rata dan RMS, serta pemilihan rating dioda; filter kapasitor dibahas pada bab terkait, sedangkan regulator switching termasuk cakupan Buku 20.</p>

<details>
<summary><h3>A. Beban RL tanpa Dioda Freewheeling</h3></summary>
<p><strong>Brief:</strong> Menurunkan respons arus beban RL saat dioda penyearah menghantar dan menjelaskan kelanjutan arus setelah tegangan sumber melewati nol.</p>
<h4>Tujuan</h4>
<p>Menentukan persamaan arus beban RL selama interval konduksi dioda dan mengidentifikasi penyebab arus tidak berhenti saat tegangan sumber melintasi nol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persamaan rangkaian saat dioda utama menghantar.</li>
<li>Konstanta waktu beban dan sudut padam arus.</li>
<li>Tegangan induktor saat sumber memasuki setengah siklus negatif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_s(t)=V_m\sin(\omega t)$ adalah tegangan sumber (V), $R$ adalah resistansi beban (Ω), $L$ adalah induktansi (H), $i(t)$ adalah arus beban (A), dan $\tau=L/R$ adalah konstanta waktu (s). Sudut $\theta=\omega t$ dinyatakan dalam radian. Sumber: Hart (2011), Bab 3; Mohan et al. (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama dioda ideal menghantar, $L\frac{di}{dt}+Ri=V_m\sin(\omega t)$. Dengan $\theta=\omega t$, solusi pada interval konduksi dapat ditulis $i(\theta)=\frac{V_m}{Z}\left[\sin(\theta-\phi)-\sin(-\phi)e^{-\theta/(\omega\tau)}\right]$, untuk kondisi awal $i(0)=0$, dengan $Z=\sqrt{R^2+(\omega L)^2}$ dan $\phi=\tan^{-1}(\omega L/R)$. Arus tetap mengalir setelah $\theta=\pi$ selama nilainya positif; sudut padam $\beta$ diperoleh dari syarat $i(\beta)=0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $R=20\ \Omega$, $L=0{,}1\ \text{H}$, dan $f=50\ \text{Hz}$, diperoleh $\tau=5\ \text{ms}$, $\omega\tau=1{,}571$, serta $\phi\approx57{,}5^\circ$. Arus tidak langsung nol pada $\theta=\pi$ karena energi tersimpan dalam induktor. Latihan: hitung $Z$ dan susun persamaan $i(\theta)$ untuk $V_m=100\ \text{V}$ dengan parameter yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penyearah satu dioda dan beban seri RL ideal. Rugi inti, induktansi parasitik, dan pengendalian daya tidak dihitung; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini meneruskan analisis penyearah setengah gelombang dengan beban resistif pada bab sebelumnya dan menjadi dasar untuk memahami lintasan arus freewheeling pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arus induktor langsung nol saat tegangan sumber melewati nol akan menghasilkan prediksi bentuk gelombang dan tegangan induktor yang keliru.</p>
</details>

<details>
<summary><h3>B. Fungsi dan Orientasi Dioda Freewheeling</h3></summary>
<p><strong>Brief:</strong> Menjelaskan bagaimana dioda freewheeling menyediakan lintasan tertutup bagi arus beban ketika dioda utama tidak menghantar.</p>
<h4>Tujuan</h4>
<p>Menentukan keadaan hantar kedua dioda pada setiap polaritas sumber dan menjelaskan perubahan tegangan beban saat arus bersirkulasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemasangan dioda freewheeling paralel terhadap beban RL.</li>
<li>Peralihan konduksi dari dioda utama ke dioda freewheeling.</li>
<li>Penjepitan tegangan beban dan kontinuitas arus induktor.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$D_1$ adalah dioda penyearah utama, $D_f$ adalah dioda freewheeling, $v_o$ adalah tegangan beban (V), dan $V_F$ adalah tegangan maju dioda (V). Katode $D_f$ dihubungkan ke sisi beban yang positif saat $D_1$ menghantar, sedangkan anodenya ke sisi balik beban. Sumber: Hart (2011), Bab 3; Mohan et al. (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model dioda ideal, ketika $v_s\gt0$, $D_1$ menghantar dan $D_f$ mati; saat $v_s\lt0$, arus induktor mengalir melalui $D_f$ dan $D_1$ mati. Dengan demikian, tegangan beban ideal adalah $v_o=v_s$ selama interval penyearahan dan $v_o=0$ selama freewheeling. Untuk dioda nyata, tegangan selama freewheeling mendekati $-V_F$ sesuai polaritas pengukuran tegangan beban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika arus beban sesaat $0{,}8\ \text{A}$ ketika sumber menjadi negatif dan $V_F=0{,}8\ \text{V}$, dioda freewheeling menyediakan lintasan bagi arus tersebut; tegangan beban selama lintasan itu sekitar $-0{,}8\ \text{V}$ menurut polaritas keluaran yang ditetapkan. Latihan: gambarkan arah arus melalui $D_1$, $D_f$, $R$, dan $L$ pada kedua polaritas sumber.</p>
<h4>Batas Cakupan</h4>
<p>Analisis menggunakan satu dioda freewheeling eksternal dan sumber sinusoidal. Topologi konverter terkendali serta regulator switching tidak dibahas dan termasuk Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai respons induktor pada Subbab A dan menjadi dasar penurunan bentuk gelombang arus serta tegangan pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Orientasi $D_f$ yang terbalik dapat menyebabkan lintasan arus salah atau hubung singkat sumber saat $D_1$ menghantar.</p>
</details>

<details>
<summary><h3>C. Bentuk Gelombang dan Interval Konduksi</h3></summary>
<p><strong>Brief:</strong> Menguraikan bentuk gelombang tegangan dan arus untuk penyearah setengah gelombang dengan beban RL dan dioda freewheeling.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi interval konduksi kedua dioda dan menggambar sketsa kualitatif $v_o$, $i_o$, serta arus dioda selama satu periode sumber.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tegangan keluaran selama dioda utama menghantar.</li>
<li>Peluruhan arus selama dioda freewheeling menghantar.</li>
<li>Perpindahan arus antarjalur pada batas setengah siklus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$T=1/f$ adalah periode sumber (s), $I_0$ adalah arus pada awal interval freewheeling (A), dan $i_f$ adalah arus dioda freewheeling (A). Model ideal mengabaikan jatuh tegangan maju dan waktu pemulihan balik. Sumber: Hart (2011), Bab 3; Mohan et al. (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama freewheeling ideal, $L\frac{di_o}{dt}+Ri_o=0$, sehingga $i_o(t)=I_0e^{-(t-t_0)/\tau}$ untuk $t\ge t_0$, dengan $t_0$ awal interval tersebut. Arus menurun secara eksponensial dan tidak dapat berubah secara diskontinu. Untuk menggambar gelombang, tandai terlebih dahulu interval $D_1$ menghantar, lalu interval $D_f$ menghantar, kemudian cocokkan arah arus dan polaritas $v_o$ pada masing-masing interval.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $R=20\ \Omega$, $L=0{,}1\ \text{H}$, dan $I_0=0{,}5\ \text{A}$, setelah $5\ \text{ms}=\tau$ arus freewheeling menjadi $i_o=0{,}5e^{-1}\approx0{,}184\ \text{A}$. Latihan: tentukan arus setelah $10\ \text{ms}$ untuk nilai awal dan beban yang sama, lalu gambarkan kecenderungan kurvanya.</p>
<h4>Batas Cakupan</h4>
<p>Model menggunakan sakelar dioda ideal untuk menetapkan interval konduksi dan mengabaikan efek parasitik. Pembahasan dibatasi pada penyearah setengah gelombang; regulator switching termasuk Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan orientasi dioda pada Subbab B dan menyediakan bentuk gelombang yang diperlukan untuk menghitung besaran rata-rata serta RMS pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar arus beban bernilai nol sepanjang setengah siklus negatif mengabaikan arus sirkulasi pada dioda freewheeling.</p>
</details>

<details>
<summary><h3>D. Nilai Rata-Rata dan RMS</h3></summary>
<p><strong>Brief:</strong> Menghubungkan bentuk gelombang keluaran dengan nilai rata-rata dan RMS, serta membedakan perhitungan tegangan dari perhitungan arus beban.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan keluaran rata-rata ideal dan menentukan arus rata-rata beban pada keadaan periodik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integrasi tegangan keluaran selama satu periode.</li>
<li>Relasi nilai rata-rata tegangan dan arus pada beban RL periodik.</li>
<li>Perbedaan arus beban yang kontinu dari bentuk tegangan setengah gelombang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{o,\mathrm{avg}}$ dan $I_{o,\mathrm{avg}}$ masing-masing adalah tegangan dan arus rata-rata (V dan A); $V_{o,\mathrm{rms}}$ dan $I_{o,\mathrm{rms}}$ adalah nilai RMS. $V_m$ adalah amplitudo sumber sinusoidal (V). Sumber: Hart (2011), Bab 3; Mohan et al. (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dioda ideal dengan freewheeling dan tegangan keluaran berupa setengah gelombang positif, $V_{o,\mathrm{avg}}=\frac{1}{2\pi}\int_0^\pi V_m\sin\theta\,d\theta=\frac{V_m}{\pi}$. Pada keadaan periodik, nilai rata-rata tegangan induktor selama satu periode adalah nol, sehingga $I_{o,\mathrm{avg}}=V_{o,\mathrm{avg}}/R$. Nilai RMS arus beban harus dihitung dari bentuk gelombang $i_o(t)$, bukan disamakan dengan RMS tegangan keluaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_m=100\ \text{V}$ dan $R=20\ \Omega$, diperoleh $V_{o,\mathrm{avg}}=100/\pi\approx31{,}8\ \text{V}$ dan $I_{o,\mathrm{avg}}\approx1{,}59\ \text{A}$. Latihan: hitung tegangan rata-rata untuk $V_m=170\ \text{V}$ dan tentukan arus rata-rata jika $R=50\ \Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus rata-rata menggunakan dioda ideal dan sumber sinusoidal tanpa komponen DC. Ripple factor dibahas sebagai karakteristik keluaran penyearah pada konteks terkait; regulator switching tidak dibahas dan termasuk Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan bentuk gelombang Subbab C dan menjadi acuan untuk memeriksa kebutuhan arus dioda serta batas termal pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan hubungan $I_{o,\mathrm{avg}}=V_{o,\mathrm{avg}}/R$ pada keadaan transien, ketika nilai rata-rata tegangan induktor belum tentu nol, dapat memberi hasil yang salah.</p>
</details>

<details>
<summary><h3>E. Rating Dioda, Arus, dan PIV</h3></summary>
<p><strong>Brief:</strong> Menetapkan parameter datasheet yang perlu diperiksa untuk dioda utama dan dioda freewheeling pada rangkaian ini.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi rating tegangan balik puncak, arus maju, dan disipasi yang perlu diverifikasi sebelum memilih dioda daya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peak inverse voltage (PIV) pada dioda utama dan dioda freewheeling.</li>
<li>Arus maju rata-rata dan arus puncak selama transien.</li>
<li>Pengaruh tegangan maju dan temperatur sambungan terhadap rugi daya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ adalah tegangan puncak sumber (V), PIV adalah tegangan balik puncak yang ditahan dioda (V), $I_F$ adalah arus maju (A), dan $P_D$ adalah disipasi daya dioda (W). Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penyearah setengah gelombang ideal dengan dioda freewheeling paralel pada beban, tegangan balik puncak pada dioda utama dan dioda freewheeling mendekati $V_m$; periksa polaritas serta kondisi transien rangkaian sebelum menetapkan rating. Arus maju masing-masing dioda mengikuti interval konduksinya. Perkiraan rugi konduksi dapat dihitung dengan $P_D\approx V_F I_{F,\mathrm{avg}}$, lalu dibandingkan dengan batas datasheet setelah mempertimbangkan temperatur dan kondisi pemasangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sumber $120\ \text{V}_{\mathrm{rms}}$, $V_m=\sqrt{2}(120)\approx170\ \text{V}$. Rating PIV dipilih di atas nilai kerja tersebut dengan margin yang sesuai terhadap variasi sumber dan transien; angka kerja rangkaian ini tidak dengan sendirinya menetapkan model dioda tertentu. Latihan: hitung $V_m$ untuk sumber $230\ \text{V}_{\mathrm{rms}}$ dan tuliskan tiga batas datasheet yang harus diperiksa sebelum pemilihan dioda.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup pemeriksaan rating dioda silikon PN daya, termasuk 1N4007, serta dioda Schottky. Penentuan termal terperinci dan koordinasi proteksi sistem berada di luar cakupan; regulator switching termasuk Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai hasil arus dan tegangan dari Subbab C dan D, lalu menerapkannya pada pemeriksaan rangkaian terpadu di Subbab F.</p>
<h4>Kesalahan umum</h4>
<p>Memilih PIV tepat sama dengan tegangan puncak nominal tanpa margin dapat mengabaikan toleransi sumber dan transien; menganggap arus rata-rata sama dengan arus puncak juga dapat menyebabkan pembebanan berlebih.</p>
</details>

<details>
<summary><h3>F. Prosedur Analisis dan Verifikasi Rangkaian</h3></summary>
<p><strong>Brief:</strong> Merangkum urutan analisis rangkaian RL dengan dioda freewheeling, mulai dari parameter sumber hingga pemeriksaan bentuk gelombang dan rating komponen.</p>
<h4>Tujuan</h4>
<p>Menyusun analisis terukur yang menghasilkan tegangan rata-rata, arus rata-rata, konstanta waktu, dan perkiraan kebutuhan PIV.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penetapan parameter sumber dan beban.</li>
<li>Penghitungan nilai rata-rata serta respons peluruhan arus.</li>
<li>Verifikasi polaritas, bentuk gelombang, dan rating dioda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_s$ adalah tegangan sumber RMS (V), $f$ adalah frekuensi (Hz), $V_m=\sqrt{2}V_s$ adalah tegangan puncak (V), dan $\tau=L/R$ adalah konstanta waktu (s). PIV merujuk pada tegangan balik puncak dioda. Sumber: Hart (2011), Bab 3; Mohan et al. (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan analisis: hitung $V_m$ dan $\omega=2\pi f$; tentukan $\tau=L/R$; identifikasi interval konduksi $D_1$ dan $D_f$; hitung $V_{o,\mathrm{avg}}=V_m/\pi$ serta $I_{o,\mathrm{avg}}=V_m/(\pi R)$ untuk kondisi ideal periodik; kemudian periksa arus dioda dan PIV terhadap datasheet. Untuk interval freewheeling, periksa konsistensi peluruhan arus dengan $i_o(t)=I_0e^{-(t-t_0)/\tau}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_s=24\ \text{V}_{\mathrm{rms}}$, $f=50\ \text{Hz}$, $R=12\ \Omega$, dan $L=60\ \text{mH}$, diperoleh $V_m\approx33{,}9\ \text{V}$, $\tau=5\ \text{ms}$, $V_{o,\mathrm{avg}}\approx10{,}8\ \text{V}$, dan $I_{o,\mathrm{avg}}\approx0{,}90\ \text{A}$. PIV ideal diperkirakan sekitar $33{,}9\ \text{V}$ sebelum margin pemilihan. Latihan: ulangi analisis untuk $R=18\ \Omega$ dan jelaskan perubahan konstanta waktu serta arus rata-ratanya.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur ini berlaku untuk penyearah setengah gelombang satu fasa dengan dioda dan beban RL; pengaruh filter kapasitor dibahas pada bab lain. Tidak mencakup regulator switching, yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengintegrasikan konsep Subbab A sampai E dan menjadi landasan untuk membandingkan karakteristik beban RL pada bab penyearah berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur tegangan RMS sumber dengan tegangan puncak saat menghitung PIV atau tegangan rata-rata menimbulkan kesalahan faktor $\sqrt{2}$.</p>
</details>

</details>

<details>
<summary><h2>Bab 9: Half-Wave Rectifier dengan Beban Resistif-EMF (Pengisian Baterai)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji penyearah setengah gelombang yang mengalirkan arus ke baterai melalui resistansi seri, dengan gaya gerak listrik baterai sebagai ambang konduksi. Pembahasan mencakup bentuk gelombang, perhitungan arus dan muatan, pemilihan dioda, serta pengaruh kapasitor; cakupan dibatasi pada dioda dan rangkaian penyearah, bukan regulator switching.</p>

<details>
<summary><h3>A. Model Rangkaian dan Syarat Pengisian</h3></summary>
<p><strong>Brief:</strong> Tetapkan model sumber AC, dioda, resistansi seri, dan baterai untuk menentukan kapan arus pengisian mengalir.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menggambar rangkaian ekuivalen dan menetapkan syarat konduksi dioda berdasarkan tegangan sesaat sumber dan tegangan baterai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sumber sinusoidal, dioda seri, resistansi total, dan baterai sebagai beban resistif-EMF.</li>
<li>Konvensi polaritas tegangan serta arah positif arus pengisian.</li>
<li>Model dioda dengan jatuh tegangan maju konstan sebagai pendekatan analisis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan $v_s(t)=V_m\sin(\omega t)$, dengan $V_m$ tegangan puncak sumber dalam volt (V), $\omega=2\pi f$ dalam rad/s, dan $f$ frekuensi dalam hertz (Hz). $E$ adalah tegangan baterai (V), $R$ resistansi total seri (Ω), $V_D$ jatuh tegangan maju dioda (V), dan $i_D$ arus dioda/pengisian (A). Dalam model jatuh-tegangan-konstan, dioda menghantar ketika $v_s(t)\gt E+V_D$ pada setengah siklus positif. Sumber: Hart (2011), Bab 3; Bimbhra (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama dioda menghantar, $i_D(t)=[v_s(t)-E-V_D]/R$; saat tidak menghantar, $i_D(t)=0$. Prosedur: tentukan polaritas rangkaian, hitung ambang $E+V_D$, lalu uji tegangan sesaat sumber terhadap ambang tersebut. Resistansi $R$ mencakup resistansi pembatas eksternal dan resistansi seri yang dimodelkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_m=20$ V, $E=12$ V, $V_D=0,7$ V, dan $R=4$ Ω, ambang konduksi ialah 12,7 V. Pada puncak positif, arus modelnya $(20-12-0,7)/4=1,825$ A. Latihan: tentukan apakah dioda menghantar saat $v_s=10$ V dan hitung arus saat $v_s=16$ V untuk parameter yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Model ini membahas penyearah setengah gelombang dan beban baterai resistif-EMF; karakteristik elektrokimia baterai dan sistem manajemen baterai tidak dimodelkan. Regulator switching tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan model untuk analisis sudut konduksi pada Subbab B dan memakai konsep dioda penyearah dari pembahasan sebelumnya dalam buku.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tegangan baterai saat menentukan konduksi menghasilkan arus yang terlalu besar. Menganggap sumber sinusoidal menghantar sepanjang seluruh setengah siklus positif juga keliru bila $E+V_D$ lebih besar dari nol.</p>
</details>

<details>
<summary><h3>B. Sudut Konduksi dan Bentuk Gelombang Arus</h3></summary>
<p><strong>Brief:</strong> Turunkan interval konduksi dan bentuk gelombang arus untuk sumber sinusoidal dengan ambang baterai.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung sudut awal dan akhir konduksi serta menentukan arus puncak untuk parameter rangkaian yang diberikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sudut awal konduksi pada sisi naik sinusoidal.</li>
<li>Sudut akhir konduksi pada sisi turun dalam setengah siklus positif.</li>
<li>Ketergantungan lebar pulsa arus pada tegangan puncak, tegangan baterai, dan resistansi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sudut fase $\theta=\omega t$ dinyatakan dalam radian; $\alpha$ dan $\beta$ masing-masing adalah sudut awal dan akhir konduksi. Untuk $0\lt E+V_D\lt V_m$, batas konduksi ideal-model jatuh-tegangan-konstan berada pada $\alpha=\sin^{-1}[(E+V_D)/V_m]$ dan $\beta=\pi-\alpha$. Sumber: Hart (2011), Bab 3; Bimbhra (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $\alpha\leq\theta\leq\beta$, $i_D(\theta)=[V_m\sin\theta-(E+V_D)]/R$; di luar interval itu pada satu periode, arus nol. Arus puncak terjadi pada $\theta=\pi/2$: $I_{\text{p}}=[V_m-(E+V_D)]/R$, dengan syarat $V_m\gt E+V_D$. Jika $V_m\leq E+V_D$, tidak ada konduksi dalam model ini.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $V_m=20$ V, $E+V_D=12,7$ V, dan $R=4$ Ω, diperoleh $\alpha=\sin^{-1}(0,635)\approx39,4^\circ$ dan $\beta\approx140,6^\circ$. Lebar konduksi sekitar $101,2^\circ$ dan $I_{\text{p}}=1,825$ A. Latihan: hitung $\alpha$, $\beta$, dan $I_{\text{p}}$ jika $V_m=18$ V, $E=11$ V, $V_D=0,7$ V, dan $R=3$ Ω.</p>
<h4>Batas Cakupan</h4>
<p>Sudut dihitung dengan sumber sinusoidal dan model jatuh tegangan dioda konstan; induktansi seri, impedansi sumber kompleks, dan dinamika baterai tidak disertakan. Regulator switching tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan syarat rangkaian pada Subbab A dan menyediakan bentuk gelombang untuk menghitung arus rata-rata serta muatan pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan sudut dalam derajat pada fungsi trigonometri yang disetel ke radian dapat mengubah hasil. Menghitung arus puncak sebagai $V_m/R$ mengabaikan gaya gerak listrik baterai dan jatuh tegangan dioda.</p>
</details>

<details>
<summary><h3>C. Arus Rata-Rata, Arus RMS, dan Muatan Pengisian</h3></summary>
<p><strong>Brief:</strong> Hubungkan pulsa arus setengah gelombang dengan arus rata-rata, nilai RMS, dan muatan yang diterima baterai.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung arus rata-rata satu periode dan muatan pengisian selama interval waktu tertentu dari bentuk gelombang konduksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan arus puncak, rata-rata, dan RMS.</li>
<li>Integral arus hanya pada interval konduksi.</li>
<li>Perkiraan muatan per siklus dan per satuan waktu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{\text{avg}}$ adalah arus rata-rata satu periode (A), $I_{\text{rms}}$ arus RMS (A), $T=1/f$ periode (s), dan $Q$ muatan listrik (C). Dengan $\theta=\omega t$, arus hanya bernilai bukan nol pada $\alpha\leq\theta\leq\beta$. Sumber: Hart (2011), Bab 3; Bimbhra (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Arus rata-rata satu periode adalah $I_{\text{avg}}=\frac{1}{2\pi R}\int_{\alpha}^{\beta}[V_m\sin\theta-(E+V_D)]\,d\theta=\frac{V_m(\cos\alpha-\cos\beta)-(E+V_D)(\beta-\alpha)}{2\pi R}$. Arus RMS dihitung dari $I_{\text{rms}}=\sqrt{\frac{1}{2\pi}\int_{\alpha}^{\beta}i_D^2(\theta)\,d\theta}$. Untuk durasi $t_c$ yang mencakup banyak siklus dan kondisi periodik stabil, pendekatan muatan ialah $Q\approx I_{\text{avg}}t_c$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk parameter Subbab B, gunakan $\alpha\approx0,688$ rad dan $\beta\approx2,454$ rad. Persamaan integral memberi $I_{\text{avg}}\approx0,335$ A. Dalam 10 menit pada kondisi ideal yang sama, muatan pendekatannya $Q\approx0,335\times600=201$ C, atau sekitar 0,0558 Ah. Latihan: hitung $I_{\text{avg}}$ untuk $V_m=18$ V, $E+V_D=11,7$ V, dan $R=3$ Ω; nyatakan langkah substitusi sudutnya.</p>
<h4>Batas Cakupan</h4>
<p>Perkiraan muatan mengasumsikan tegangan baterai tetap selama interval hitung; perubahan tegangan dan efisiensi pengisian baterai tidak dimodelkan. Ripple factor dibahas sebagai ukuran riak keluaran pada rangkaian penyearah, bukan sebagai model keadaan pengisian baterai. Regulator switching tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan ini menggunakan sudut konduksi Subbab B dan memberi dasar untuk menilai arus yang harus ditangani dioda pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Membagi integral arus dengan $\pi$ alih-alih $2\pi$ menghasilkan nilai rata-rata setengah siklus konduksi, bukan rata-rata satu periode. Menggunakan arus puncak sebagai arus pengisian rata-rata akan melebihkan estimasi muatan.</p>
</details>

<details>
<summary><h3>D. Pemilihan Dioda dan Pemeriksaan PIV</h3></summary>
<p><strong>Brief:</strong> Pilih dioda dengan memperhitungkan arus pulsa, arus RMS, tegangan balik puncak, dan batas lembar data.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menyusun pemeriksaan awal rating dioda untuk penyearah pengisian baterai setengah gelombang berdasarkan kondisi operasi dan lembar data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus maju puncak, rata-rata, dan RMS sebagai besaran pemeriksaan termal.</li>
<li>Tegangan balik puncak (PIV) pada interval dioda tidak menghantar.</li>
<li>Perbedaan umum dioda silikon 1N4007 dan Schottky 1N5817–1N5819.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\text{RRM}}$ adalah rating tegangan balik berulang maksimum (V), $I_{\text{F(AV)}}$ rating arus maju rata-rata (A), dan $I_{\text{FSM}}$ rating arus maju lonjakan nonberulang (A), sesuai definisi lembar data masing-masing. Untuk sumber sinusoidal tanpa kapasitor, baterai dengan tegangan $E$, dan dioda seri, tegangan balik puncak pendekatan ialah $V_{\text{PIV}}\approx V_m+E$, saat sumber berada pada puncak negatif. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung dahulu $I_{\text{p}}$ dan $I_{\text{rms}}$ dari bentuk gelombang aktual, lalu periksa bahwa arus dan disipasi memenuhi lembar data pada suhu serta kondisi pemasangan yang ditentukan. Periksa pula $V_{\text{RRM}}\gt V_{\text{PIV}}$ dengan margin desain yang sesuai. Rating arus rata-rata saja tidak membuktikan bahwa pulsa berulang, temperatur sambungan, atau lonjakan saat penyalaan aman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_m=20$ V dan $E=12$ V, perkiraan $V_{\text{PIV}}$ tanpa kapasitor ialah 32 V. Dioda 1N4007 memiliki rating tegangan balik berulang 1000 V menurut lembar data onsemi, sehingga pemeriksaan tegangan nominal tersebut terpenuhi; arus dan kondisi termal tetap harus diperiksa terpisah. Latihan: untuk $V_m=30$ V dan $E=14$ V, hitung PIV pendekatan dan tentukan rating tegangan balik minimum yang harus dilampaui oleh dioda.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini bukan pengganti evaluasi termal, proteksi lonjakan, atau desain keselamatan lengkap; nilai rating harus dikonfirmasi pada lembar data komponen yang dipilih. 1N4007 dan seri Schottky yang disebutkan tidak otomatis saling dapat menggantikan karena rating tegangan, arus, dan rugi-rugi berbeda. Regulator switching tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai arus hasil Subbab C dan menyiapkan pembahasan pengaruh kapasitor terhadap gelombang, arus pengisian, serta tegangan balik pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan PIV hanya dengan tegangan RMS sumber, bukan tegangan puncak dan kondisi polaritas balik. Menganggap rating arus maju rata-rata sudah mencakup batas arus lonjakan atau persyaratan pendinginan merupakan kesalahan pemilihan komponen.</p>
</details>

<details>
<summary><h3>E. Kapasitor Paralel, Ripple, dan Batas Model</h3></summary>
<p><strong>Brief:</strong> Tinjau bagaimana kapasitor paralel pada keluaran mengubah riak tegangan dan pulsa arus pengisian baterai.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat memperkirakan ripple tegangan dengan pendekatan muatan kapasitor dan menjelaskan konsekuensinya terhadap arus dioda serta pemeriksaan PIV.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pelepasan muatan kapasitor di antara puncak-puncak sumber.</li>
<li>Hubungan perkiraan ripple dengan arus beban dan frekuensi pengisian.</li>
<li>Dampak kapasitor pada sudut konduksi, arus puncak, dan tegangan balik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$C$ adalah kapasitansi (F), $\Delta V$ ripple puncak-ke-puncak (V), dan $I_L$ arus rata-rata yang diambil dari kapasitor (A). Untuk penyearah setengah gelombang, pengisian ulang nominal terjadi sekali per periode sumber; pendekatan riak kecil berlaku ketika kapasitor melepas muatan relatif sedikit di antara puncak. Sumber: Hart (2011), Bab 3; Bimbhra (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari $Q=C\Delta V$ dan pendekatan pelepasan hampir linear, $\Delta V\approx I_L/(fC)$ untuk penyearah setengah gelombang. Prosedur: tetapkan batas ripple, estimasikan arus pelepasan, lalu hitung $C\approx I_L/(f\Delta V)$. Rumus ini merupakan pendekatan; pada pengisian baterai, sumber hanya memasok kapasitor ketika tegangan sesaat melampaui tegangan kapasitor ditambah jatuh tegangan dioda, sehingga arus dioda menjadi pulsa dan dapat jauh melebihi arus rata-rata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $I_L=0,10$ A, $f=50$ Hz, dan target $\Delta V=1,0$ V, diperoleh $C\approx0,10/(50\times1,0)=0,002$ F, atau 2000 µF. Nilai ini perkiraan awal dan tidak menentukan sendiri arus puncak dioda. Latihan: hitung kapasitansi pendekatan untuk $I_L=0,20$ A, $f=60$ Hz, dan ripple maksimum 2 V.</p>
<h4>Batas Cakupan</h4>
<p>Kapasitor dibahas sebagai filter pasif pada penyearah, bukan sebagai bagian dari konverter switching. Penambahan kapasitor dapat mempersempit sudut konduksi dan menaikkan arus puncak; karena itu, perhitungan PIV serta rating arus dioda perlu ditinjau ulang berdasarkan rangkaian aktual. Regulator switching tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memperluas analisis beban baterai pada Subbab A–D dengan filter kapasitor dan mengantar pembaca ke pembahasan penyearah serta filter pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi riak $2f$ pada penyearah setengah gelombang menggandakan perkiraan frekuensi pengisian secara keliru. Menganggap kapasitor menurunkan arus dioda tanpa menghitung pulsa pengisian dapat menyebabkan pemilihan rating arus yang tidak memadai.</p>
</details>

</details>

<details>
<summary><h2>Bab 10: Full-Wave Rectifier Center-Tap Transformator</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penyearah gelombang penuh dengan transformator center-tap, yang menggunakan dua dioda untuk menghasilkan polaritas tegangan keluaran yang sama pada kedua setengah siklus masukan. Pembahasan mencakup hubungan tegangan lilitan sekunder, konduksi dioda, nilai keluaran, ripple, PIV, dan filter kapasitor, tanpa membahas regulator switching.</p>

<details>
<summary><h3>A. Struktur dan Prinsip Kerja Penyearah Center-Tap</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi hubungan transformator center-tap, dua dioda, dan beban pada rangkaian penyearah gelombang penuh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transformator memiliki lilitan sekunder dengan titik tengah sebagai referensi keluaran.</li>
<li>Anoda masing-masing dioda dihubungkan ke ujung sekunder yang berbeda; katoda keduanya disatukan menuju terminal positif beban.</li>
<li>Arus beban mengalir melalui satu dioda pada setiap setengah siklus, sehingga polaritas tegangan beban tetap sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{s,\mathrm{half}}$ adalah tegangan RMS dari satu ujung lilitan sekunder ke center tap, dalam volt (V); $V_{s,\mathrm{total}}$ adalah tegangan RMS antara kedua ujung sekunder, dalam volt (V); $f$ adalah frekuensi sumber, dalam hertz (Hz). Untuk lilitan simetris, $V_{s,\mathrm{total}}=2V_{s,\mathrm{half}}$. Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber sinusoidal, tegangan puncak setiap setengah lilitan adalah $V_m=\sqrt{2}V_{s,\mathrm{half}}$. Tentukan dahulu tegangan RMS tiap setengah lilitan, bukan hanya tegangan ujung-ke-ujung; lalu identifikasi dioda yang mendapat bias maju pada setiap setengah siklus. Pada model dioda ideal, tegangan beban mengikuti nilai mutlak tegangan satu setengah lilitan, $v_o(t)=|V_m\sin(2\pi f t)|$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sekunder bertanda 12-0-12 V RMS pada 50 Hz, setiap setengah lilitan menghasilkan 12 V RMS dan ujung-ke-ujung menghasilkan 24 V RMS. Nilai puncak tiap setengah lilitan ialah $V_m=\sqrt{2}(12)=16{,}97$ V. Latihan: tentukan nilai puncak tiap setengah lilitan untuk transformator 9-0-9 V RMS.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada topologi penyearah center-tap dengan dioda PN daya atau Schottky. Analisis transformator terperinci dan regulator switching yang dibahas di Buku 20 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan konfigurasi yang diperlukan untuk analisis konduksi dioda pada Subbab B dan menjadi dasar perhitungan keluaran pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memakai tegangan ujung-ke-ujung sebagai tegangan tiap setengah lilitan, sehingga nilai puncak dan keluaran terhitung dua kali terlalu besar.</p>
</details>

<details>
<summary><h3>B. Urutan Konduksi dan Bentuk Gelombang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan dioda yang konduksi pada setiap setengah siklus dan menggambarkan polaritas tegangan serta arus beban.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada setengah siklus pertama, ujung sekunder yang sesaat positif terhadap center tap mengalirkan arus melalui dioda pasangannya.</li>
<li>Pada setengah siklus berikutnya, dioda lain menghantarkan dan arus beban tetap searah.</li>
<li>Keluaran ideal memiliki frekuensi riak dua kali frekuensi sumber.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_o(t)$ adalah tegangan sesaat pada beban, dalam volt (V); $i_o(t)$ adalah arus sesaat beban, dalam ampere (A); $D_1$ dan $D_2$ adalah dioda pada masing-masing ujung sekunder. $f_r$ adalah frekuensi riak, dalam hertz (Hz). Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk masukan sinusoidal ideal, $v_o(t)=|V_m\sin(2\pi f t)|$ dan $f_r=2f$. Untuk beban resistif $R_L$, arus sesaat ialah $i_o(t)=v_o(t)/R_L$. Telusuri polaritas kedua ujung sekunder terhadap center tap pada tiap setengah siklus; dioda dengan anoda lebih positif daripada katodanya menghantarkan, sedangkan dioda lainnya menahan tegangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sumber 50 Hz, keluaran penyearah tanpa filter memiliki frekuensi riak $f_r=2(50)=100$ Hz. Jika $R_L=100\,\Omega$ dan tegangan sesaat keluaran 10 V, arus beban sesaat adalah $i_o=10/100=0{,}10$ A. Latihan: tentukan frekuensi riak untuk sumber 60 Hz dan jelaskan dioda mana yang menghantarkan saat ujung sekunder pertama positif terhadap center tap.</p>
<h4>Batas Cakupan</h4>
<p>Analisis mengasumsikan sumber sinusoidal dan beban resistif; pengaruh induktansi bocor serta model transien komutasi tidak dihitung. Rangkaian regulator switching yang dibahas di Buku 20 tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Urutan konduksi ini mengikuti konfigurasi pada Subbab A dan menghasilkan gelombang yang menjadi dasar perhitungan nilai rata-rata, RMS, dan ripple pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap arus beban berbalik arah bersama tegangan sekunder. Pada susunan dioda yang benar, arus beban tetap searah pada kedua setengah siklus.</p>
</details>

<details>
<summary><h3>C. Nilai Keluaran, Ripple, dan Pengaruh Jatuh Tegangan Dioda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung tegangan rata-rata, tegangan RMS, dan faktor ripple keluaran tanpa filter serta memperkirakan pengaruh jatuh tegangan dioda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai rata-rata keluaran ideal sinusoidal gelombang penuh.</li>
<li>Nilai RMS keluaran dan definisi faktor ripple.</li>
<li>Penurunan tegangan keluaran akibat satu dioda yang menghantarkan pada tiap lintasan arus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{DC}}$ adalah nilai rata-rata tegangan keluaran, dalam volt (V); $V_{o,\mathrm{rms}}$ adalah nilai RMS keluaran, dalam volt (V); $V_r$ adalah komponen AC riak RMS, dalam volt (V); $r$ adalah faktor ripple tanpa satuan; $V_F$ adalah jatuh tegangan maju satu dioda, dalam volt (V). Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dioda ideal dan keluaran tanpa filter, $V_{\mathrm{DC}}=2V_m/\pi$ dan $V_{o,\mathrm{rms}}=V_m/\sqrt{2}$. Faktor ripple didefinisikan sebagai $r=V_r/V_{\mathrm{DC}}$, dengan $V_r=\sqrt{V_{o,\mathrm{rms}}^2-V_{\mathrm{DC}}^2}$; untuk gelombang sinusoidal yang disearahkan penuh, $r\approx0{,}482$. Untuk perkiraan dengan satu dioda konduksi, gunakan $V_{o,\mathrm{avg}}\approx2V_m/\pi-V_F$; pendekatan ini menganggap jatuh tegangan maju hampir konstan dan bukan pengganti analisis bentuk gelombang terpotong.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_{s,\mathrm{half}}=12$ V RMS, $V_m=16{,}97$ V. Dengan dioda ideal, $V_{\mathrm{DC}}=2(16{,}97)/\pi\approx10{,}80$ V dan $V_{o,\mathrm{rms}}=12{,}00$ V. Jika $V_F=0{,}70$ V, perkiraan sederhana memberi $V_{o,\mathrm{avg}}\approx10{,}10$ V. Latihan: hitung $V_{\mathrm{DC}}$ ideal untuk $V_{s,\mathrm{half}}=9$ V RMS dan tentukan faktor ripple gelombang tanpa filter.</p>
<h4>Batas Cakupan</h4>
<p>Rumus faktor ripple pada subbab ini berlaku untuk gelombang sinusoidal yang disearahkan penuh tanpa filter kapasitor. Perhitungan rinci model dioda nonlinier dan regulator switching yang dibahas di Buku 20 tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Nilai keluaran diturunkan dari bentuk gelombang pada Subbab B dan menjadi dasar pemeriksaan batas tegangan balik dioda pada Subbab D serta perancangan filter pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan hitung yang sering terjadi ialah menggunakan tegangan puncak ujung-ke-ujung untuk $V_m$ atau mengurangkan jatuh tegangan dua dioda, padahal hanya satu dioda berada dalam lintasan arus beban pada satu waktu.</p>
</details>

<details>
<summary><h3>D. Pemilihan Dioda dan PIV</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kebutuhan tegangan balik puncak dioda dan memeriksa kesesuaian rating dioda dengan tegangan sekunder serta arus beban.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tegangan PIV pada dioda center-tap lebih besar daripada tegangan puncak satu setengah lilitan.</li>
<li>Pemilihan rating tegangan balik berulang dan arus maju harus mengacu pada lembar data komponen.</li>
<li>Perbandingan karakteristik praktis dioda PN daya, seperti 1N4007, dan dioda Schottky.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\mathrm{PIV}$ adalah tegangan balik puncak yang harus ditahan dioda, dalam volt (V); $I_F$ adalah arus maju, dalam ampere (A); $V_{RRM}$ adalah rating tegangan balik puncak berulang pada lembar data, dalam volt (V). Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 3; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penyearah center-tap tanpa filter, kebutuhan idealnya ialah $\mathrm{PIV}=2V_m=2\sqrt{2}V_{s,\mathrm{half}}$. Hitung $V_m$ dari tegangan RMS satu setengah lilitan, tentukan PIV minimum, lalu pilih dioda dengan $V_{RRM}$ yang melampaui tegangan balik maksimum rangkaian dan dengan rating arus yang memenuhi kondisi operasi serta termal. Verifikasi batas tersebut terhadap lembar data komponen dan toleransi tegangan transformator.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sekunder 12-0-12 V RMS, $V_m=16{,}97$ V sehingga $\mathrm{PIV}=2(16{,}97)\approx33{,}94$ V. Dioda 1N4007 memiliki rating tegangan balik puncak berulang 1000 V menurut lembar data onsemi, sehingga melampaui kebutuhan tegangan tersebut; pemilihan akhir tetap harus memeriksa arus, suhu, dan kondisi kerja. Latihan: hitung PIV untuk sekunder 15-0-15 V RMS, lalu nyatakan parameter arus dioda yang perlu diperiksa sebelum menetapkan komponen.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas PIV dan pemeriksaan rating dioda, bukan desain proteksi lonjakan atau analisis termal rinci. Dioda Schottky dapat memiliki jatuh tegangan maju lebih rendah, tetapi rating tegangan dan arusnya tetap harus diperiksa pada datasheet; regulator switching yang dibahas di Buku 20 tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan PIV menggunakan tegangan tiap setengah lilitan dari Subbab A dan B. Dioda yang dipilih juga menentukan jatuh tegangan serta arus pengisian kapasitor pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan desain yang nyata ialah menghitung PIV hanya sebesar $V_m$, bukan $2V_m$, sehingga dioda dapat mengalami tegangan balik berlebih. Mengandalkan rating tegangan tanpa memeriksa rating arus maju dan kondisi termal juga dapat menyebabkan kegagalan komponen.</p>
</details>

<details>
<summary><h3>E. Filter Kapasitor dan Perkiraan Riak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkirakan nilai kapasitor minimum untuk memenuhi batas riak tegangan keluaran pada penyearah center-tap gelombang penuh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor paralel dengan beban mengisi di sekitar puncak gelombang dan melepas muatan di antara puncak.</li>
<li>Frekuensi pengisian ulang ideal adalah dua kali frekuensi sumber.</li>
<li>Perkiraan riak menentukan kebutuhan kapasitansi, tetapi nilai aktual perlu memperhatikan rating tegangan dan arus riak kapasitor.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$C$ adalah kapasitansi, dalam farad (F); $\Delta V_{o,\mathrm{pp}}$ adalah riak tegangan puncak-ke-puncak, dalam volt (V); $I_L$ adalah arus beban, dalam ampere (A); $R_L$ adalah resistansi beban, dalam ohm ($\Omega$); $f$ adalah frekuensi sumber, dalam hertz (Hz). Sumber: Rashid (2014), Bab 3; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk riak kecil dan beban arus yang mendekati konstan, $\Delta V_{o,\mathrm{pp}}\approx I_L/(2fC)$, sehingga $C\approx I_L/(2f\Delta V_{o,\mathrm{pp}})$. Jika beban resistif, perkiraan faktor ripple kapasitor adalah $r\approx1/(4\sqrt{3}fR_LC)$. Tentukan batas riak, hitung kapasitansi dengan arus beban dan frekuensi sumber, lalu pilih nilai standar yang tidak lebih kecil dari hasil hitung serta periksa rating tegangan kapasitor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $I_L=0{,}10$ A, $f=50$ Hz, dan batas riak puncak-ke-puncak 1,0 V, diperoleh $C\approx0{,}10/[2(50)(1{,}0)]=0{,}001$ F atau 1000 $\mu$F. Perkiraan tegangan DC berada di sekitar nilai puncak keluaran dikurangi setengah riak puncak-ke-puncak, dengan mengabaikan jatuh tegangan dan resistansi sumber. Latihan: hitung nilai minimum $C$ untuk arus beban 0,20 A, frekuensi sumber 60 Hz, dan batas riak 2 V.</p>
<h4>Batas Cakupan</h4>
<p>Rumus yang digunakan merupakan pendekatan untuk riak kecil, frekuensi riak $2f$, dan kondisi beban yang tidak berubah drastis. Pembahasan terbatas pada filter kapasitor; desain regulator switching yang dibahas di Buku 20 tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Filter kapasitor mengubah bentuk gelombang pada Subbab B dan mengurangi riak yang dihitung pada Subbab C. Arus pengisian kapasitor perlu dipertimbangkan saat memeriksa rating dioda pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menggunakan frekuensi sumber $f$ sebagai frekuensi riak pada penyearah gelombang penuh, sehingga hasil kapasitansi untuk batas riak yang sama dapat menjadi dua kali terlalu besar. Kapasitor dengan rating tegangan yang terlalu dekat dengan tegangan puncak keluaran juga berisiko mengalami tegangan berlebih.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Full-Wave Bridge Rectifier Satu Fasa: Operasi dan Rugi Dioda</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas urutan konduksi, bentuk gelombang, besaran keluaran, dan rugi dioda pada penyearah jembatan satu fasa. Analisis mencakup beban resistif dan pengaruh filter kapasitor sebagai pendekatan, dengan perhatian pada pemilihan dioda berdasarkan arus, tegangan balik puncak, dan batas termal.</p>

<details>
<summary><h3>A. Topologi Jembatan dan Jalur Konduksi</h3></summary>
<p><strong>Brief:</strong> Empat dioda pada konfigurasi jembatan mengubah kedua setengah siklus tegangan masukan menjadi polaritas keluaran yang sama.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi pasangan dioda yang menghantar pada setiap setengah siklus dan menentukan arah arus beban.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susunan empat dioda dengan masukan AC pada satu diagonal dan beban DC pada diagonal lainnya.</li>
<li>Dua dioda menghantar bergantian pada setiap setengah siklus; dua dioda lainnya menahan tegangan balik.</li>
<li>Arus beban mengalir dengan arah yang sama pada kedua setengah siklus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_s(t)$ adalah tegangan masukan sesaat dalam volt; $V_m$ adalah amplitudo puncak masukan dalam volt; $R_L$ adalah resistansi beban dalam ohm. Untuk dioda ideal dan masukan sinusoidal, $v_s(t)=V_m\sin(\omega t)$, dengan $\omega=2\pi f$ dalam radian per detik dan $f$ dalam hertz. Sumber: Rashid (2014), Bab 3; Mohan et al. (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $v_s(t)\gt 0$, satu pasangan diagonal menghantar; untuk $v_s(t)\lt 0$, pasangan diagonal lainnya menghantar. Pada kedua keadaan, keluaran ideal memenuhi $v_o(t)=|v_s(t)|$. Untuk dioda nyata dengan pendekatan jatuh tegangan konstan $V_F$, selama konduksi $v_o(t)\approx |v_s(t)|-2V_F$ jika $|v_s(t)|\gt 2V_F$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sumber sinusoidal $12\ \mathrm{V_{rms}}$ memiliki $V_m=12\sqrt{2}\ \mathrm{V}$. Dengan dioda ideal, keluaran sesaat pada puncak positif maupun negatif adalah $12\sqrt{2}\ \mathrm{V}$ dengan polaritas beban yang sama. Latihan: gambarkan pasangan dioda yang menghantar untuk masing-masing tanda $v_s(t)$ dan tandai arah arus pada $R_L$.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada penyearah dioda satu fasa. Rangkaian kendali berbasis sakelar dan regulator switching tidak dibahas; materi tersebut berada di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi landasan bagi analisis bentuk gelombang pada Subbab B dan melanjutkan konsep penyearahan setengah gelombang dari bab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menganggap hanya satu dioda menghantar pada setiap setengah siklus; pada jembatan, lintasan arus memuat dua dioda yang tersusun seri.</p>
</details>

<details>
<summary><h3>B. Bentuk Gelombang dan Besaran Keluaran Rata-Rata</h3></summary>
<p><strong>Brief:</strong> Nilai rata-rata dan nilai efektif keluaran diturunkan untuk penyearah jembatan ideal dengan beban resistif.</p>
<h4>Tujuan</h4>
<p>Menghitung nilai rata-rata dan nilai efektif tegangan serta arus keluaran dari masukan sinusoidal yang diketahui.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Frekuensi riak keluaran tanpa filter adalah dua kali frekuensi masukan.</li>
<li>Nilai rata-rata gelombang sinus yang disearahkan penuh adalah $2V_m/\pi$.</li>
<li>Nilai efektif gelombang keluaran ideal sama dengan nilai efektif masukan sinusoidal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{o,\mathrm{avg}}$ dan $I_{o,\mathrm{avg}}$ menyatakan nilai rata-rata tegangan dan arus keluaran; $V_{o,\mathrm{rms}}$ dan $I_{o,\mathrm{rms}}$ menyatakan nilai efektifnya. Semua tegangan dinyatakan dalam volt, arus dalam ampere, dan frekuensi dalam hertz. Sumber: Rashid (2014), Bab 3; Mohan et al. (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dioda ideal dan beban $R_L$, $V_{o,\mathrm{avg}}=2V_m/\pi$, $V_{o,\mathrm{rms}}=V_m/\sqrt{2}=V_{s,\mathrm{rms}}$, $I_{o,\mathrm{avg}}=V_{o,\mathrm{avg}}/R_L$, dan $I_{o,\mathrm{rms}}=V_{o,\mathrm{rms}}/R_L$. Frekuensi riak adalah $f_r=2f$. Prosedur: ubah tegangan masukan efektif menjadi $V_m=\sqrt{2}V_{s,\mathrm{rms}}$, lalu masukkan nilai tersebut ke rumus keluaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_{s,\mathrm{rms}}=12\ \mathrm{V}$ dan $R_L=120\ \Omega$, $V_m=12\sqrt{2}\ \mathrm{V}$, $V_{o,\mathrm{avg}}=24\sqrt{2}/\pi\ \mathrm{V}\approx10{,}80\ \mathrm{V}$, $V_{o,\mathrm{rms}}=12\ \mathrm{V}$, $I_{o,\mathrm{avg}}=\sqrt{2}/(5\pi)\ \mathrm{A}\approx0{,}0900\ \mathrm{A}$, dan $I_{o,\mathrm{rms}}=0{,}100\ \mathrm{A}$. Latihan: ulangi perhitungan untuk masukan $24\ \mathrm{V_{rms}}$, $50\ \mathrm{Hz}$, dan beban $240\ \Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini mengasumsikan dioda ideal, sumber sinusoidal, serta beban resistif tanpa filter kapasitor. Regulator switching tidak dibahas; materi tersebut berada di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan jalur konduksi Subbab A dan menyediakan besaran yang diperlukan untuk menghitung faktor riak pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan nilai rata-rata dengan nilai efektif. Jangan pula menggunakan $f$ sebagai frekuensi riak keluaran tanpa filter, sebab gelombang keluaran berulang dua kali dalam satu periode masukan.</p>
</details>

<details>
<summary><h3>C. Faktor Riak dan Pengaruh Filter Kapasitor</h3></summary>
<p><strong>Brief:</strong> Faktor riak mengukur komponen bolak-balik pada keluaran, sedangkan kapasitor paralel beban mengurangi perubahan tegangan di antara puncak penyearahan.</p>
<h4>Tujuan</h4>
<p>Menghitung faktor riak keluaran tanpa filter dan memperkirakan riak tegangan dengan filter kapasitor pada beban arus hampir konstan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Faktor riak didefinisikan sebagai perbandingan nilai efektif komponen bolak-balik terhadap komponen searah.</li>
<li>Penyearah jembatan menghasilkan pengisian kapasitor dua kali setiap periode masukan.</li>
<li>Perkiraan riak kapasitor bergantung pada arus beban, kapasitansi, dan frekuensi riak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$r$ adalah faktor riak tanpa satuan; $V_{\mathrm{ac,rms}}$ adalah nilai efektif komponen riak dalam volt; $C$ adalah kapasitansi dalam farad; $\Delta V_{pp}$ adalah riak puncak-ke-puncak dalam volt. Sumber: Rashid (2014), Bab 3; Mohan et al. (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktor riak didefinisikan sebagai $r=V_{\mathrm{ac,rms}}/V_{o,\mathrm{avg}}$. Untuk gelombang sinusoidal tersearahkan penuh tanpa filter ideal, $r=\sqrt{(V_{o,\mathrm{rms}}/V_{o,\mathrm{avg}})^2-1}=\sqrt{\pi^2/8-1}\approx0{,}482$. Dengan filter kapasitor dan riak kecil, $\Delta V_{pp}\approx I_L/(2fC)$, dengan $I_L$ arus beban rata-rata. Langkah hitung: tentukan $f_r=2f$, lalu gunakan $\Delta V_{pp}\approx I_L/(f_r C)$; pendekatan ini mengandaikan kapasitor mengisi dekat puncak dan melepas muatan di antara puncak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $I_L=0{,}10\ \mathrm{A}$, $f=50\ \mathrm{Hz}$, dan $C=1000\ \mathrm{\mu F}=0{,}001\ \mathrm{F}$, diperoleh $\Delta V_{pp}\approx0{,}10/(100\times0{,}001)=1{,}0\ \mathrm{V}$. Latihan: hitung perkiraan riak puncak-ke-puncak saat kapasitansi dinaikkan menjadi $2200\ \mathrm{\mu F}$ dengan arus dan frekuensi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan riak kapasitor merupakan pendekatan, bukan analisis lengkap arus pengisian dioda. Pembahasan tidak mencakup regulator switching; materi tersebut berada di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan frekuensi keluaran pada Subbab B dan menjadi dasar untuk menilai arus puncak serta rugi konduksi dioda pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang nyata ialah memakai frekuensi masukan, bukan frekuensi riak $2f$, dalam rumus kapasitor. Perkiraan juga dapat meleset jika riak tidak kecil atau arus beban berubah tajam.</p>
</details>

<details>
<summary><h3>D. Tegangan Balik Puncak dan Pemilihan Dioda</h3></summary>
<p><strong>Brief:</strong> Dioda yang tidak menghantar harus menahan tegangan balik puncak tanpa melampaui batas spesifikasinya.</p>
<h4>Tujuan</h4>
<p>Menentukan tegangan balik puncak ideal pada dioda jembatan dan membandingkannya dengan rating dioda yang dipilih.</p>
<h4>Poin bahasan</h4>
<ul>
<li>PIV adalah tegangan balik maksimum sesaat yang diterima dioda saat tidak menghantar.</li>
<li>Pada jembatan tanpa filter, PIV ideal tiap dioda setara dengan puncak tegangan masukan.</li>
<li>Rating tegangan balik berulang harus melampaui tegangan kerja puncak dengan margin desain yang sesuai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{PIV}}$ adalah tegangan balik puncak dalam volt; $V_{\mathrm{RRM}}$ adalah rating tegangan balik puncak berulang menurut lembar data. Untuk masukan sinusoidal, $V_m=\sqrt{2}V_{s,\mathrm{rms}}$. Sumber: Rashid (2014), Bab 3; onsemi, lembar data 1N4001–1N4007; Vishay General Semiconductor, lembar data 1N5817–1N5819.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk jembatan ideal tanpa filter, $V_{\mathrm{PIV}}\approx V_m$. Prosedur: hitung $V_m=\sqrt{2}V_{s,\mathrm{rms}}$, tentukan kondisi tegangan masukan tertinggi yang diperkirakan, lalu pastikan $V_{\mathrm{RRM}}\gt V_{\mathrm{PIV}}$ dengan margin yang memperhitungkan variasi sumber dan transien. Pada rangkaian berfilter kapasitor, verifikasi tegangan balik berdasarkan topologi, kondisi mula, dan transien; jangan menganggap perkiraan tanpa filter mencakup semua kondisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: masukan $230\ \mathrm{V_{rms}}$ menghasilkan puncak nominal $230\sqrt{2}\ \mathrm{V}\approx325{,}27\ \mathrm{V}$. Rating $V_{\mathrm{RRM}}=1000\ \mathrm{V}$ pada 1N4007 melampaui nilai nominal tersebut, tetapi pemilihan akhir tetap harus menilai transien dan kondisi operasi. Latihan: hitung puncak masukan untuk $115\ \mathrm{V_{rms}}$ dan periksa apakah kelas rating 1N4004, dengan $V_{\mathrm{RRM}}$ sebesar $400\ \mathrm{V}$, melampaui nilai nominalnya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penilaian tegangan balik dioda penyearah, bukan rancangan proteksi transien secara rinci. Regulator switching tidak dibahas; materi tersebut berada di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi analisis gelombang pada Subbab B dan menjadi salah satu dasar pemilihan komponen sebelum analisis rugi pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menggunakan nilai efektif masukan sebagai PIV; tegangan balik puncak ditentukan dari nilai puncak. Jangan pula mengabaikan transien atau kondisi pengisian kapasitor saat memilih rating.</p>
</details>

<details>
<summary><h3>E. Arus Dioda dan Rugi Konduksi</h3></summary>
<p><strong>Brief:</strong> Setiap dioda pada jembatan menghantar selama satu setengah siklus, sementara dua dioda seri berada pada lintasan arus beban.</p>
<h4>Tujuan</h4>
<p>Menghitung arus rata-rata dan efektif tiap dioda serta memperkirakan rugi konduksinya menggunakan model jatuh tegangan konstan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus tiap dioda berupa setengah gelombang dari arus beban untuk masukan sinusoidal dan beban resistif.</li>
<li>Rugi konduksi total jembatan mencakup jatuh tegangan pada dua dioda yang menghantar.</li>
<li>Arus pengisian kapasitor dapat memiliki puncak yang jauh melebihi arus beban rata-rata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{D,\mathrm{avg}}$ dan $I_{D,\mathrm{rms}}$ adalah arus rata-rata dan efektif satu dioda; $I_m=V_m/R_L$ adalah arus puncak beban untuk model ideal; $P_D$ adalah rugi daya dalam watt; $V_F$ adalah jatuh tegangan maju dalam volt. Sumber: Mohan et al. (2003), Bab 5; Rashid (2014), Bab 3; lembar data dioda terkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban resistif tanpa kapasitor dan dioda ideal, $I_{D,\mathrm{avg}}=I_m/\pi$ dan $I_{D,\mathrm{rms}}=I_m/2$. Dengan pendekatan $V_F$ konstan dan arus beban rata-rata $I_{o,\mathrm{avg}}$, rugi total empat dioda kira-kira $P_{\mathrm{bridge}}\approx2V_F I_{o,\mathrm{avg}}$; rugi rata-rata per dioda kira-kira $P_D\approx V_F I_{o,\mathrm{avg}}/2$. Gunakan arus dan temperatur operasi aktual untuk pemeriksaan rating termal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_{s,\mathrm{rms}}=12\ \mathrm{V}$, $R_L=120\ \Omega$, dan dioda ideal, $I_m=12\sqrt{2}/120=\sqrt{2}/10\ \mathrm{A}$; maka $I_{D,\mathrm{avg}}=\sqrt{2}/(10\pi)\ \mathrm{A}\approx0{,}0450\ \mathrm{A}$ dan $I_{D,\mathrm{rms}}=\sqrt{2}/20\ \mathrm{A}\approx0{,}0707\ \mathrm{A}$. Sebagai perkiraan rugi, jika $V_F=0{,}9\ \mathrm{V}$ dan $I_{o,\mathrm{avg}}\approx0{,}0900\ \mathrm{A}$, $P_{\mathrm{bridge}}\approx0{,}162\ \mathrm{W}$. Latihan: hitung rugi jembatan dengan $V_F=1{,}0\ \mathrm{V}$ dan arus rata-rata keluaran $0{,}20\ \mathrm{A}$.</p>
<h4>Batas Cakupan</h4>
<p>Model $V_F$ konstan adalah pendekatan dan tidak menggantikan kurva arus-tegangan serta data termal lembar data. Analisis tidak mencakup rugi sakelar pada konverter switching; materi tersebut berada di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan besaran keluaran Subbab B dan pendekatan beban berfilter dari Subbab C, lalu menghubungkan pemilihan rating Subbab D dengan disipasi daya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan desain yang nyata ialah menghitung rugi hanya dengan satu jatuh tegangan dioda, padahal dua dioda menghantar seri. Untuk beban berkapasitor, penggunaan arus rata-rata beban sebagai arus puncak dioda dapat menghasilkan rating arus yang tidak memadai.</p>
</details>

<details>
<summary><h3>F. Verifikasi Desain dan Pemilihan Dioda Daya</h3></summary>
<p><strong>Brief:</strong> Pemeriksaan desain menggabungkan tegangan balik, arus, rugi konduksi, kondisi termal, serta kesesuaian tipe dioda dengan frekuensi dan bentuk arus.</p>
<h4>Tujuan</h4>
<p>Menyusun urutan pemeriksaan komponen untuk memastikan empat dioda jembatan memiliki rating listrik dan termal yang sesuai dengan kondisi operasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>1N4007 merupakan dioda silikon penyearah serbaguna; 1N5817–1N5819 merupakan dioda Schottky dengan karakteristik jatuh tegangan dan batas tegangan yang berbeda.</li>
<li>Pemeriksaan mencakup rating arus, rating tegangan balik, arus lonjakan, dan disipasi daya.</li>
<li>Data lembar spesifikasi harus dibaca pada kondisi pengujian yang relevan, termasuk temperatur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_F$ adalah arus maju; $I_{\mathrm{FSM}}$ adalah arus lonjakan maju nonberulang; $V_{\mathrm{RRM}}$ adalah rating tegangan balik puncak berulang; $T_J$ adalah temperatur sambungan. Nilai rating masing-masing tipe dioda mengikuti lembar data pabrikan dan kondisi pengukuran yang dinyatakan di dalamnya. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet; Mohan et al. (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan verifikasi: (1) hitung $V_m$ dan tegangan balik maksimum beserta margin; (2) hitung arus rata-rata, efektif, dan puncak dioda sesuai bentuk arus; (3) periksa $I_F$, $I_{\mathrm{FSM}}$, dan $V_{\mathrm{RRM}}$ terhadap data lembar spesifikasi; (4) estimasikan $P_D$ dan periksa batas temperatur. Untuk model resistansi termal sederhana, $T_J\approx T_A+P_D R_{\theta JA}$, dengan $T_A$ temperatur sekitar dalam derajat Celsius dan $R_{\theta JA}$ resistansi termal sambungan-ke-sekitar dalam kelvin per watt. Persamaan ini hanya berlaku jika konfigurasi pemasangan dan jalur termal sesuai dengan data yang digunakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila satu dioda memiliki perkiraan disipasi $0{,}10\ \mathrm{W}$, $T_A=40^\circ\mathrm{C}$, dan $R_{\theta JA}=100\ \mathrm{K/W}$ pada kondisi pemasangan yang sesuai, perkiraan $T_J=40+0{,}10(100)=50^\circ\mathrm{C}$. Latihan: untuk disipasi $0{,}25\ \mathrm{W}$, temperatur sekitar $50^\circ\mathrm{C}$, dan resistansi termal $80\ \mathrm{K/W}$, hitung $T_J$ dan bandingkan dengan batas pada lembar data dioda yang dipilih.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pemilihan pada dioda penyearah daya, termasuk 1N4007 dan seri Schottky 1N5817–1N5819. Tidak membahas regulator switching; materi tersebut berada di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum pemeriksaan PIV pada Subbab D dan rugi dioda pada Subbab E, serta menyiapkan dasar untuk bab berikutnya mengenai penerapan filter keluaran dan evaluasi riak.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memilih dioda hanya dari rating arus nominal tanpa memeriksa tegangan balik, lonjakan arus, dan temperatur. Jangan menganggap dioda Schottky selalu dapat menggantikan dioda silikon tanpa mengecek batas tegangan balik dan kondisi termalnya.</p>
</details>

</details>

<details>
<summary><h2>Bab 12: Peak Inverse Voltage (PIV) dan Margin Keselamatan Dioda pada Setiap Topologi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan tegangan balik puncak yang harus ditahan dioda pada penyearah setengah gelombang, gelombang penuh bertitik tengah, dan jembatan, termasuk pengaruh filter kapasitor. Pemilihan rating PIV dibahas bersama margin desain dan batas data lembar data; analisis tidak mencakup regulator switching yang dibahas di Buku 20.</p>

<details>
<summary><h3>A. PIV, Tegangan Balik, dan Rating Dioda</h3></summary>
<p><strong>Brief:</strong> PIV adalah tegangan balik terbesar yang dialami dioda dalam satu siklus operasi, bukan tegangan maju atau tegangan keluaran rata-rata.</p>
<h4>Tujuan</h4>
<p>Menentukan besaran PIV dan membedakannya dari rating tegangan balik berulang di lembar data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dioda menghantar saat bias maju dan memblokir arus saat bias balik.</li>
<li>PIV ditentukan oleh tegangan sesaat anoda-katoda ketika dioda tidak menghantar.</li>
<li>Rating $V_{RRM}$ harus melampaui PIV desain, termasuk pengaruh toleransi dan kondisi operasi yang ditetapkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_{AK}$ adalah tegangan anoda-katoda dalam volt (V); tegangan balik positif dinyatakan sebagai $v_{KA}=-v_{AK}$. PIV adalah nilai maksimum $v_{KA}$ selama siklus. $V_{RRM}$ adalah rating tegangan balik puncak berulang dalam volt. Sumber: Hart (2011), Bab 3; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $V_{\mathrm{PIV}}=\max(v_{KA})$ pada seluruh interval dioda memblokir. Tetapkan kondisi tegangan masukan maksimum, hitung PIV topologi, lalu pilih $V_{RRM}\gt V_{\mathrm{PIV}}$. Margin relatif dapat dinyatakan sebagai $M=(V_{RRM}-V_{\mathrm{PIV}})/V_{\mathrm{PIV}}\times100\%$; nilai margin yang disyaratkan harus mengikuti aturan desain dan kondisi rangkaian, bukan dianggap angka universal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk PIV hasil analisis sebesar $34\ \mathrm{V}$ dan dioda berating $V_{RRM}=50\ \mathrm{V}$, margin relatifnya tepat $(50-34)/34\times100\%=800/17\%\approx47{,}06\%$. Latihan: hitung margin relatif jika PIV desain $80\ \mathrm{V}$ dan rating dioda $100\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada PIV, rating dioda PN daya, Schottky, penyearah, dan filter kapasitor. Tidak membahas regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan notasi untuk Subbab B–E; kaitannya dengan bahasan penyearah sebelumnya ialah penggunaan tegangan puncak masukan sebagai dasar pemeriksaan rating.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan tegangan balik puncak dengan tegangan efektif masukan. Menganggap rating $V_{RRM}$ sama dengan PIV rangkaian sehingga tidak menyediakan margin.</p>
</details>

<details>
<summary><h3>B. PIV Penyearah Setengah Gelombang</h3></summary>
<p><strong>Brief:</strong> PIV penyearah setengah gelombang bergantung pada apakah keluaran memakai beban saja atau filter kapasitor.</p>
<h4>Tujuan</h4>
<p>Menghitung PIV dioda setengah gelombang untuk keluaran tanpa kapasitor dan dengan kapasitor masukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tanpa kapasitor, dioda menahan puncak negatif sumber.</li>
<li>Dengan kapasitor, tegangan kapasitor menambah tegangan balik saat sumber mencapai puncak negatif.</li>
<li>Riak dan toleransi sumber mengubah tegangan kapasitor aktual serta kebutuhan rating.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ adalah amplitudo puncak sumber sinus dalam volt; $V_C$ adalah tegangan kapasitor terhadap titik balik dalam volt. Sumber: Hart (2011), Bab 3; Rashid (2014), pembahasan penyearah dioda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tanpa kapasitor ideal, $V_{\mathrm{PIV}}=V_m$. Dengan kapasitor yang mempertahankan tegangan mendekati puncak positif, pendekatan PIV maksimum ialah $V_{\mathrm{PIV}}\approx V_m+V_{C,\max}$, atau mendekati $2V_m$ bila $V_{C,\max}\approx V_m$. Untuk desain, gunakan tegangan sumber puncak maksimum dan tegangan kapasitor aktual, bukan nilai nominal saja; kemudian pilih $V_{RRM}\gt V_{\mathrm{PIV}}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumber $12\ \mathrm{V_{rms}}$ menghasilkan $V_m=12\sqrt2\approx16{,}97\ \mathrm{V}$. Tanpa kapasitor, PIV ideal ialah $16{,}97\ \mathrm{V}$; jika kapasitor terisi sampai $16{,}97\ \mathrm{V}$, pendekatan PIV menjadi $33{,}94\ \mathrm{V}$. Latihan: hitung PIV pendekatan dengan kapasitor untuk sumber $18\ \mathrm{V_{rms}}$ dan tegangan kapasitor puncak $24\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Analisis mencakup penyearah setengah gelombang dan filter kapasitor, tanpa pemodelan lonjakan transien khusus. Tidak membahas regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan definisi Subbab A dan menjadi pembanding bagi penyearah gelombang penuh bertitik tengah pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $V_m$ sebagai PIV ketika kapasitor terisi mendekati puncak, sehingga mengabaikan tegangan kapasitor. Memilih dioda tepat pada nilai PIV tanpa mempertimbangkan toleransi sumber.</p>
</details>

<details>
<summary><h3>C. PIV Penyearah Gelombang Penuh Bertitik Tengah</h3></summary>
<p><strong>Brief:</strong> Pada penyearah bertitik tengah, dioda yang tidak menghantar menahan tegangan akibat gabungan puncak pada satu setengah lilitan dan keluaran dari setengah lilitan lainnya.</p>
<h4>Tujuan</h4>
<p>Menghitung PIV tiap dioda pada penyearah gelombang penuh bertitik tengah dengan dan tanpa filter kapasitor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai puncak yang digunakan adalah tegangan satu setengah lilitan terhadap titik tengah.</li>
<li>Tanpa kapasitor, PIV ideal tiap dioda mencapai dua kali puncak setengah lilitan.</li>
<li>Filter kapasitor mempertahankan tegangan keluaran dekat puncak dan menghasilkan pendekatan PIV yang sama pada kondisi ideal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ adalah tegangan puncak satu setengah lilitan terhadap titik tengah, dalam volt; $V_o$ adalah tegangan keluaran sesaat dalam volt. Sumber: Hart (2011), Bab 3; Mohan, Undeland, dan Robbins (2003), pembahasan penyearah dioda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penyearah ideal tanpa kapasitor, $V_{\mathrm{PIV}}=2V_m$. Dengan kapasitor yang menjaga keluaran mendekati $V_m$, tegangan balik dioda yang tidak menghantar juga mendekati $V_m+V_o\approx2V_m$. Identifikasi puncak satu setengah lilitan, tentukan tegangan keluaran maksimum, hitung PIV, lalu pastikan $V_{RRM}\gt V_{\mathrm{PIV}}$ dengan margin yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tiap setengah lilitan menghasilkan $12\ \mathrm{V_{rms}}$, maka $V_m=12\sqrt2\approx16{,}97\ \mathrm{V}$ dan PIV ideal tiap dioda ialah $2(16{,}97)\approx33{,}94\ \mathrm{V}$. Latihan: hitung PIV ideal jika tiap setengah lilitan menghasilkan $15\ \mathrm{V_{rms}}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas rangkaian bertitik tengah dengan dioda ideal untuk penentuan PIV, serta pengaruh kualitatif filter kapasitor. Tidak membahas regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan notasi Subbab A dan membandingkan tegangan balik dua dioda dengan satu dioda pada Subbab B; Subbab D membahas konfigurasi jembatan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tegangan puncak seluruh lilitan sebagai $V_m$ lalu mengalikannya lagi dengan dua. Mengabaikan bahwa setiap dioda menahan tegangan saat dioda lainnya menghantar.</p>
</details>

<details>
<summary><h3>D. PIV Penyearah Jembatan</h3></summary>
<p><strong>Brief:</strong> Jembatan menggunakan empat dioda; pada setiap setengah siklus, dua dioda menghantar dan dua lainnya memblokir.</p>
<h4>Tujuan</h4>
<p>Menentukan PIV ideal tiap dioda jembatan dan memeriksa dampak filter kapasitor terhadap tegangan balik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tanpa kapasitor, PIV tiap dioda ideal mendekati puncak tegangan sumber sekunder.</li>
<li>Dengan filter kapasitor, pasangan dioda penghantar membatasi tegangan balik pasangan lainnya pada nilai yang mendekati puncak sumber.</li>
<li>Penurunan tegangan maju mengubah tegangan keluaran, tetapi tidak menggantikan pemeriksaan PIV pada kondisi maksimum.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ adalah tegangan puncak sekunder transformator dalam volt; $V_{RRM}$ adalah rating tegangan balik puncak berulang dalam volt. Sumber: Hart (2011), Bab 3; Rashid (2014), pembahasan penyearah jembatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk jembatan ideal, $V_{\mathrm{PIV}}\approx V_m$ per dioda. Dengan kapasitor masukan, gunakan pendekatan yang sama untuk kondisi ideal karena dioda penghantar menjepit simpul keluaran; periksa kembali tegangan aktual berdasarkan polaritas tiap dioda dan tegangan puncak sumber maksimum. Pilih rating dengan $V_{RRM}\gt V_{\mathrm{PIV}}$ serta margin yang sesuai aturan desain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sekunder $24\ \mathrm{V_{rms}}$ memiliki puncak $V_m=24\sqrt2\approx33{,}94\ \mathrm{V}$. PIV ideal tiap dioda jembatan mendekati $33{,}94\ \mathrm{V}$; dioda 1N4001 dengan $V_{RRM}=50\ \mathrm{V}$ melampaui nilai ideal tersebut, tetapi kecukupan desain tetap bergantung pada toleransi dan kondisi transien. Latihan: tentukan PIV ideal tiap dioda untuk sekunder $18\ \mathrm{V_{rms}}$.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada jembatan dioda PN daya atau Schottky dan filter kapasitor. Tidak membahas regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melanjutkan perbandingan topologi dari Subbab C; Subbab E menerapkan hasil PIV untuk memilih rating dan margin komponen.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus PIV bertitik tengah, $2V_m$, untuk tiap dioda jembatan. Mengabaikan toleransi tegangan sekunder dan transien saat memilih rating.</p>
</details>

<details>
<summary><h3>E. Pemilihan Rating, Margin, dan Pemeriksaan Datasheet</h3></summary>
<p><strong>Brief:</strong> PIV hasil analisis rangkaian harus dibandingkan dengan rating komponen yang sesuai, dengan memperhatikan jenis dioda, kondisi operasi, dan batas bukti datasheet.</p>
<h4>Tujuan</h4>
<p>Memilih rating tegangan balik dioda yang melebihi PIV maksimum hasil analisis dan menghitung marginnya secara eksplisit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Seri 1N4001–1N4007 memiliki rating tegangan balik berbeda; kode seri tidak boleh dianggap memiliki rating yang sama.</li>
<li>Dioda Schottky seperti 1N5817–1N5819 memiliki rating tegangan balik yang harus diverifikasi pada lembar data masing-masing.</li>
<li>Pemilihan akhir memerlukan pemeriksaan arus, suhu, bentuk gelombang, toleransi sumber, dan kemungkinan transien, selain PIV.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{PIV,max}}$ adalah PIV maksimum hasil analisis dalam volt; $V_{RRM}$ ialah rating tegangan balik puncak berulang dalam volt; $M$ ialah margin relatif tanpa satuan atau dalam persen. Datasheet onsemi 1N4001–1N4007 mencantumkan $V_{RRM}$ sebesar $50\ \mathrm{V}$ untuk 1N4001 dan $1000\ \mathrm{V}$ untuk 1N4007. Datasheet Vishay 1N5817–1N5819 mencantumkan rating balik masing-masing $20\ \mathrm{V}$, $30\ \mathrm{V}$, dan $40\ \mathrm{V}$. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $M=(V_{RRM}-V_{\mathrm{PIV,max}})/V_{\mathrm{PIV,max}}\times100\%$. Pertama, tentukan topologi dan kondisi kapasitor; kedua, hitung PIV pada tegangan masukan maksimum; ketiga, pilih komponen dengan $V_{RRM}\gt V_{\mathrm{PIV,max}}$; keempat, hitung margin dan periksa batas arus serta suhu pada datasheet. Margin positif saja tidak membuktikan kelayakan apabila kondisi transien atau batas arus belum diperiksa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk penyearah setengah gelombang berkapasitor dengan sumber $12\ \mathrm{V_{rms}}$ dan kapasitor mendekati puncak, $V_{\mathrm{PIV}}\approx2(12\sqrt2)=24\sqrt2\approx33{,}94\ \mathrm{V}$. Dioda 1N4001 berating $50\ \mathrm{V}$ memberi margin relatif $(50-24\sqrt2)/(24\sqrt2)\times100\%\approx47{,}3\%$. Latihan: untuk PIV maksimum $36\ \mathrm{V}$, hitung margin dioda 1N5819 berating $40\ \mathrm{V}$ dan nyatakan apakah rating tersebut melampaui PIV.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menggunakan rating datasheet untuk pemilihan dioda pada penyearah dan filter kapasitor. Tidak membahas regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan hasil perhitungan Subbab B–D dan menerapkan definisi Subbab A; pemeriksaan tersebut menjadi masukan pemilihan komponen pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap margin PIV saja cukup tanpa memeriksa arus maju dan suhu operasi. Menggunakan rating seri 1N4007 atau Schottky tanpa mencocokkan kode komponen pada datasheet.</p>
</details>

</details>

<details>
<summary><h2>Bab 13: Filter Kapasitor pada Rectifier: Analisis Ripple Puncak-ke-Puncak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara kapasitor yang dipasang paralel dengan beban mengurangi perubahan tegangan keluaran rectifier, serta cara memperkirakan ripple puncak-ke-puncak. Analisis mencakup penyearah setengah gelombang, gelombang penuh, dan jembatan, dengan model pendekatan yang mengasumsikan arus beban hampir konstan selama kapasitor melepas muatan.</p>

<details>
<summary><h3>A. Prinsip Kerja Filter Kapasitor dan Notasi Ripple</h3></summary>
<p><strong>Brief:</strong> Kapasitor filter menyimpan muatan saat tegangan rectifier mendekati puncak dan memasok arus beban saat tegangan masukan turun di bawah tegangan kapasitor. Pola pengisian ulang dan pelepasan muatan ini menghasilkan tegangan keluaran beriak.</p>
<h4>Tujuan</h4>
<p>Menentukan hubungan antara arus beban, frekuensi pengisian ulang, kapasitansi, dan ripple puncak-ke-puncak menggunakan model muatan kapasitor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor mengisi saat tegangan sesaat rectifier melampaui tegangan kapasitor ditambah jatuh tegangan dioda.</li>
<li>Di antara puncak-puncak penyearahan, kapasitor melepas muatan ke beban sehingga tegangan turun.</li>
<li>Ripple puncak-ke-puncak adalah selisih tegangan maksimum dan minimum dalam satu siklus ripple.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{r(pp)}}$ adalah ripple puncak-ke-puncak dalam volt (V); $I_L$ adalah arus beban dalam ampere (A); $C$ adalah kapasitansi dalam farad (F); $f_r$ adalah frekuensi ripple dalam hertz (Hz); dan $\Delta t$ adalah selang pelepasan muatan dalam sekon (s). Dalam model arus beban konstan, hubungan muatan kapasitor memberikan $\Delta V=I_L\Delta t/C$. Sumber: Hart (2011), Bab 3; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ripple kecil dan pengisian ulang yang terjadi sekali setiap periode ripple, digunakan pendekatan $V_{\mathrm{r(pp)}}\approx I_L/(f_rC)$. Prosedur: tentukan topologi dan $f_r$, ubah satuan ke SI, masukkan nilai $I_L$ dan $C$, lalu periksa bahwa ripple yang diperoleh jauh lebih kecil daripada tegangan DC keluaran agar pendekatan tetap layak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rectifier gelombang penuh pada sumber 50 Hz memberi $f_r=100$ Hz. Untuk $I_L=0{,}10$ A dan $C=1000\,\mu\mathrm{F}=0{,}001$ F, diperoleh $V_{\mathrm{r(pp)}}\approx0{,}10/(100\times0{,}001)=1{,}00$ V. Latihan: hitung ripple pendekatan untuk $I_L=0{,}15$ A, $f_r=120$ Hz, dan $C=1500\,\mu\mathrm{F}$.</p>
<h4>Batas Cakupan</h4>
<p>Model ini memperkirakan ripple kapasitor dengan beban resistif atau arus beban yang dapat dianggap hampir konstan; bentuk gelombang rinci selama konduksi dioda memerlukan analisis tambahan. Bab ini tidak membahas regulator switching; topik tersebut dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi landasan bagi penentuan frekuensi ripple pada Subbab B dan pemilihan kapasitansi pada Subbab C; konsepnya merujuk pada rectifier yang telah dibahas pada bab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi sumber sebagai $f_r$ pada semua topologi, atau mencampur satuan mikrofarad dengan farad tanpa konversi.</p>
</details>

<details>
<summary><h3>B. Frekuensi Ripple pada Setengah Gelombang, Gelombang Penuh, dan Jembatan</h3></summary>
<p><strong>Brief:</strong> Frekuensi ripple ditentukan oleh banyaknya puncak tegangan yang tersedia untuk mengisi kapasitor dalam setiap periode sumber. Karena itu, frekuensinya berbeda antara penyearah setengah gelombang dan penyearah gelombang penuh.</p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi ripple untuk tiga topologi rectifier dari frekuensi sumber yang diketahui.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyearah setengah gelombang menghasilkan satu puncak pengisian per periode sumber.</li>
<li>Penyearah gelombang penuh dengan titik tengah dan penyearah jembatan menghasilkan dua puncak pengisian per periode sumber.</li>
<li>Frekuensi ripple yang lebih tinggi memperpendek waktu pelepasan muatan untuk kapasitansi dan arus beban yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_s$ adalah frekuensi sumber dalam hertz (Hz), $f_r$ adalah frekuensi ripple dalam hertz (Hz), dan $T_r=1/f_r$ adalah periode ripple dalam sekon (s). Hubungan idealnya ialah $f_r=f_s$ untuk setengah gelombang dan $f_r=2f_s$ untuk gelombang penuh, termasuk jembatan. Sumber: Hart (2011), Bab 3; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan topologi, lalu gunakan $f_r=f_s$ untuk setengah gelombang atau $f_r=2f_s$ untuk gelombang penuh. Untuk sumber 50 Hz, hasilnya masing-masing 50 Hz dan 100 Hz; untuk sumber 60 Hz, hasilnya 60 Hz dan 120 Hz. Gunakan $f_r$, bukan $f_s$, dalam pendekatan ripple $V_{\mathrm{r(pp)}}\approx I_L/(f_rC)$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada sumber 60 Hz, penyearah jembatan memiliki $f_r=2(60)=120$ Hz; periodenya $T_r=1/120=0{,}00833$ s, atau 8,33 ms. Latihan: tentukan $f_r$ dan $T_r$ untuk rectifier setengah gelombang pada sumber 50 Hz dan rectifier gelombang penuh pada sumber 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Hubungan tersebut menganggap sumber sinusoidal periodik dan dioda berfungsi normal. Bab ini membatasi pembahasan pada rectifier dioda dan filter kapasitor; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memperkenalkan $f_r$ dalam persamaan ripple; nilai frekuensi yang ditetapkan di sini dipakai untuk merancang kapasitansi pada Subbab C dan membandingkan topologi pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap frekuensi ripple jembatan sama dengan frekuensi sumber, atau menganggap penyearah gelombang penuh titik tengah dan jembatan memiliki frekuensi ripple yang berbeda.</p>
</details>

<details>
<summary><h3>C. Perhitungan Kapasitansi dari Batas Ripple</h3></summary>
<p><strong>Brief:</strong> Kapasitansi dapat ditentukan dari ripple maksimum yang diizinkan pada arus beban dan frekuensi ripple tertentu. Hasil perhitungan merupakan nilai pendekatan yang perlu diperiksa terhadap tegangan kerja, toleransi, dan kondisi operasi komponen.</p>
<h4>Tujuan</h4>
<p>Menghitung kapasitansi minimum pendekatan yang memenuhi batas ripple puncak-ke-puncak yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai kapasitansi berbanding lurus dengan arus beban dan berbanding terbalik dengan frekuensi ripple.</li>
<li>Batas ripple harus ditentukan sebagai tegangan puncak-ke-puncak, bukan nilai efektif.</li>
<li>Nilai komponen yang dipilih perlu memenuhi atau melampaui hasil hitung dengan mempertimbangkan toleransi kapasitansi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$C_{\min}$ adalah kapasitansi minimum pendekatan dalam farad (F), $I_L$ adalah arus beban dalam ampere (A), $f_r$ adalah frekuensi ripple dalam hertz (Hz), dan $V_{\mathrm{r(pp),maks}}$ adalah batas ripple dalam volt (V). Sumber: Hart (2011), Bab 3; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari pendekatan ripple, $C_{\min}\approx I_L/(f_rV_{\mathrm{r(pp),maks}})$. Tentukan $I_L$, hitung $f_r$ dari topologi, tentukan batas ripple, lalu hitung $C_{\min}$ dalam farad. Jika digunakan kapasitor dengan toleransi negatif $t$, nilai nominal harus memenuhi $C_{\mathrm{nom}}(1-t)\ge C_{\min}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $I_L=0{,}20$ A, $f_r=100$ Hz, dan batas ripple 2,0 V, diperoleh $C_{\min}\approx0{,}20/(100\times2{,}0)=0{,}001$ F, yaitu 1000 $\mu$F. Jika toleransi kapasitor adalah $-20\%$, nilai nominal 1500 $\mu$F memberi nilai minimum $0{,}80(1500)=1200$ $\mu$F dan memenuhi hasil hitung. Latihan: tentukan kapasitansi minimum pendekatan untuk $I_L=0{,}12$ A, $f_r=120$ Hz, dan batas ripple 1,5 V.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan memakai arus beban yang dianggap hampir konstan dan mengabaikan pengaruh rinci resistansi sumber, impedansi transformator, serta sudut konduksi dioda. Bab ini tidak membahas regulator switching; topik tersebut dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan model pada Subbab A dengan frekuensi yang ditentukan di Subbab B; hasilnya menjadi masukan untuk estimasi tegangan keluaran dan faktor ripple pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih nilai nominal tepat sebesar hasil hitung tanpa memperhitungkan toleransi, atau menggunakan batas ripple efektif dalam rumus puncak-ke-puncak.</p>
</details>

<details>
<summary><h3>D. Tegangan Keluaran, Faktor Ripple, dan Pemilihan Topologi</h3></summary>
<p><strong>Brief:</strong> Filter kapasitor menghasilkan tegangan keluaran yang mendekati tegangan puncak rectifier, dengan penurunan di antara puncak akibat arus beban. Ripple puncak-ke-puncak dapat digunakan untuk memperkirakan nilai rata-rata dan faktor ripple, selama riaknya relatif kecil.</p>
<h4>Tujuan</h4>
<p>Memperkirakan tegangan DC rata-rata dan faktor ripple dari ripple puncak-ke-puncak pada tiga topologi rectifier.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tegangan kapasitor maksimum dibatasi oleh puncak tegangan masukan dan jatuh tegangan pada lintasan dioda.</li>
<li>Dalam pendekatan riak segitiga, komponen ripple efektif dapat diperkirakan dari ripple puncak-ke-puncak.</li>
<li>Jembatan memiliki dua dioda dalam lintasan arus saat konduksi, sedangkan penyearah setengah gelombang dan gelombang penuh titik tengah memakai satu dioda dalam lintasannya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{in,pk}}$ adalah tegangan puncak masukan dalam volt (V); $V_{D}$ adalah jatuh tegangan maju satu dioda dalam volt (V); $V_{\mathrm{DC}}$ adalah tegangan keluaran rata-rata dalam volt (V); $V_{\mathrm{r,rms}}$ adalah nilai efektif komponen ripple dalam volt (V); dan $r$ adalah faktor ripple tanpa satuan. Sumber: Hart (2011), Bab 3; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan tegangan puncak kapasitor ialah $V_{\mathrm{C,pk}}\approx V_{\mathrm{in,pk}}-n_DV_D$, dengan $n_D=1$ untuk lintasan satu dioda dan $n_D=2$ untuk jembatan. Untuk ripple kecil berbentuk hampir segitiga, $V_{\mathrm{DC}}\approx V_{\mathrm{C,pk}}-V_{\mathrm{r(pp)}}/2$, $V_{\mathrm{r,rms}}\approx V_{\mathrm{r(pp)}}/(2\sqrt{3})$, dan $r\approx V_{\mathrm{r,rms}}/V_{\mathrm{DC}}$. Pendekatan ini tidak menggantikan analisis bentuk gelombang terperinci ketika sudut konduksi atau riak besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $V_{\mathrm{C,pk}}=15{,}0$ V dan $V_{\mathrm{r(pp)}}=1{,}0$ V, maka $V_{\mathrm{DC}}\approx14{,}5$ V dan $V_{\mathrm{r,rms}}\approx1/(2\sqrt{3})=0{,}289$ V. Faktor ripple pendekatannya $r\approx0{,}289/14{,}5=0{,}0199$, atau 1,99%. Latihan: hitung $V_{\mathrm{DC}}$ dan $r$ untuk $V_{\mathrm{C,pk}}=18$ V dan $V_{\mathrm{r(pp)}}=1{,}2$ V.</p>
<h4>Batas Cakupan</h4>
<p>Jatuh tegangan dioda bergantung pada arus dan suhu; gunakan nilai lembar data yang sesuai dengan kondisi kerja untuk perhitungan rinci. Pembahasan tetap terbatas pada dioda daya dan filter kapasitor, tanpa regulator switching yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab B membedakan frekuensi ripple tiap topologi, sedangkan Subbab C menetapkan kapasitansi untuk batas riak; subbab ini menghubungkan hasil tersebut dengan tegangan DC rata-rata dan faktor ripple.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangi jatuh tegangan dua dioda pada semua topologi, atau menyamakan ripple puncak-ke-puncak dengan nilai efektif ripple.</p>
</details>

<details>
<summary><h3>E. Pemeriksaan Desain dan Batas Penggunaan Filter Kapasitor</h3></summary>
<p><strong>Brief:</strong> Perkiraan ripple perlu dilengkapi dengan pemeriksaan tegangan kerja kapasitor, karakteristik dioda, dan arus pengisian berulang. Pemeriksaan ini mencegah pemilihan komponen hanya berdasarkan nilai kapasitansi.</p>
<h4>Tujuan</h4>
<p>Melakukan pemeriksaan awal terhadap tegangan kapasitor, rating dioda, dan asumsi perhitungan ripple sebelum rangkaian diuji.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tegangan kerja kapasitor harus melampaui tegangan puncak yang mungkin muncul, termasuk variasi sumber yang diperhitungkan dalam desain.</li>
<li>Arus pengisian kapasitor berbentuk pulsa; arus puncak dan pemanasan dioda tidak dapat ditentukan hanya dari rumus ripple pendekatan.</li>
<li>Rating tegangan balik puncak dioda (PIV) harus sesuai dengan topologi dan tegangan masukan maksimum yang dirancang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{RRM}}$ adalah tegangan balik puncak berulang maksimum dioda dalam volt (V); PIV adalah tegangan balik puncak yang harus ditahan dioda dalam kondisi rangkaian yang ditentukan; dan $I_{\mathrm{F}}$ adalah arus maju dioda dalam ampere (A). Nilai batas komponen harus diperiksa pada lembar data produsen, misalnya untuk seri 1N4001–1N4007 atau Schottky 1N5817–1N5819. Sumber: onsemi, lembar data 1N4001–1N4007; Vishay General Semiconductor, lembar data 1N5817–1N5819; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa urutan berikut: hitung $V_{\mathrm{in,pk}}$ dari tegangan masukan; tentukan tegangan balik yang ditanggung setiap dioda sesuai topologi; bandingkan dengan $V_{\mathrm{RRM}}$ dengan margin desain; bandingkan tegangan kerja kapasitor dengan tegangan puncak keluaran; lalu evaluasi arus maju rata-rata, arus puncak berulang, dan disipasi termal dari lembar data. Nilai PIV bergantung pada topologi dan kondisi rangkaian, sehingga tidak boleh ditetapkan dengan satu rumus tanpa menyatakan konfigurasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk masukan sinusoidal 12 V efektif, $V_{\mathrm{in,pk}}=12\sqrt{2}=16{,}97$ V. Pada jembatan, perkiraan puncak kapasitor adalah $16{,}97-2V_D$; dengan asumsi $V_D=0{,}70$ V, hasilnya 15,57 V. Kapasitor 16 V hanya memiliki selisih nominal 0,43 V terhadap perkiraan tersebut, sehingga kelayakannya harus diperiksa terhadap toleransi masukan dan kondisi kerja; hasil ini bukan penetapan rating yang memadai untuk semua keadaan. Latihan: untuk masukan 15 V efektif pada jembatan, hitung tegangan puncak ideal masukan dan tentukan hal-hal yang perlu diperiksa sebelum memilih rating tegangan kapasitor dan dioda.</p>
<h4>Batas Cakupan</h4>
<p>Contoh hanya menunjukkan pemeriksaan tegangan puncak dan tidak menghitung arus pulsa pengisian secara rinci. Bab ini mencakup dioda PN daya, dioda Schottky, rectifier, PIV, ripple, dan filter kapasitor; regulator switching tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab A sampai D menyediakan perkiraan frekuensi, ripple, kapasitansi, dan tegangan keluaran; pemeriksaan pada subbab ini menutup rangkaian analisis dan menyiapkan verifikasi desain terhadap lembar data komponen.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arus rata-rata dioda sama dengan arus puncak pengisian kapasitor, atau memilih rating tegangan kapasitor tepat pada tegangan puncak nominal tanpa memeriksa variasi sumber dan toleransi.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Sudut Konduksi, Arus Puncak Berulang, dan Arus Inrush Kapasitor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan hubungan antara sudut konduksi dioda dan pengisian kapasitor pada penyearah, serta membedakan arus puncak berulang dari arus inrush saat penyalaan. Perhitungan mempertimbangkan bentuk gelombang, impedansi sumber, beban, dan batas data lembar spesifikasi dioda; model ideal dinyatakan terpisah dari kondisi rangkaian nyata.</p>

<details>
<summary><h3>A. Sudut Konduksi pada Penyearah Berfilter Kapasitor</h3></summary>
<p><strong>Brief:</strong> Menentukan rentang sudut saat dioda menghantarkan ketika kapasitor keluaran mengisi kembali.</p>
<h4>Tujuan</h4>
<p>Menghitung sudut konduksi model ideal dari rasio tegangan kapasitor terhadap tegangan puncak masukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor menyuplai beban di antara puncak-puncak tegangan penyearah.</li>
<li>Dioda mulai menghantar saat tegangan masukan melampaui tegangan kapasitor ditambah jatuh tegangan dioda.</li>
<li>Impedansi sumber dan resistansi dinamis dioda membentuk batas konduksi nyata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sudut konduksi $\delta$ dinyatakan dalam radian atau derajat; $V_p$ adalah tegangan puncak masukan dalam volt; $V_C$ adalah tegangan kapasitor sesaat dalam volt. Untuk model ideal tanpa jatuh tegangan dioda dan impedansi, batas konduksi diperoleh dari $V_p\sin\theta=V_C$. Sumber: Mohan, Undeland, dan Robbins (2003), Bab 5; Erickson dan Maksimović (2020), Bab 16.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk satu pulsa sinus positif, batas awal dan akhir model ideal adalah $\theta_1=\sin^{-1}(V_C/V_p)$ dan $\theta_2=\pi-\theta_1$, sehingga $\delta=\theta_2-\theta_1=\pi-2\sin^{-1}(V_C/V_p)$, dengan syarat $0\lt V_C/V_p\lt1$. Untuk rangkaian nyata, gunakan kondisi mulai menghantar $v_s\gt v_C+V_F$ dan hitung arus melalui impedansi total; sudut hasilnya bergantung pada bentuk gelombang dan parameter rangkaian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $V_C/V_p=0{,}8$, maka $\theta_1=\sin^{-1}(0{,}8)=53{,}1301^\circ$, $\theta_2=126{,}8699^\circ$, dan $\delta=73{,}7398^\circ$. Nilai ini eksak terhadap model ideal yang digunakan. Latihan: hitung $\delta$ untuk $V_C/V_p=0{,}9$, lalu jelaskan pengaruh kenaikan rasio tersebut terhadap lama konduksi.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup dioda PN daya dan Schottky pada penyearah setengah gelombang, gelombang penuh, atau jembatan dengan filter kapasitor. Model ideal tidak menggantikan pemeriksaan impedansi sumber dan data komponen; regulator switching dibahas di Buku 20 dan tidak termasuk cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan bentuk gelombang penyearah pada bab sebelumnya dengan arus puncak berulang pada Subbab B dan arus pengisian kapasitor pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dioda menghantar selama seluruh setengah siklus meskipun kapasitor telah terisi mendekati tegangan puncak. Menggunakan persamaan ideal tanpa memperhitungkan jatuh tegangan dioda dan impedansi sumber.</p>
</details>

<details>
<summary><h3>B. Arus Puncak Berulang dan Pemilihan Dioda</h3></summary>
<p><strong>Brief:</strong> Menilai arus puncak pulsa pengisian yang berulang dan membandingkannya dengan batas dioda yang benar-benar dispesifikasikan.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi besaran arus yang harus diperiksa dan membedakan rating arus puncak berulang dari arus kejut nonberulang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pulsa pengisian kapasitor terjadi berulang pada tiap periode penyearahan.</li>
<li>Arus rata-rata, arus efektif, dan arus puncak menyatakan besaran termal atau listrik yang berbeda.</li>
<li>Rating arus kejut satu kali tidak boleh diperlakukan sebagai rating puncak berulang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$i_D(t)$ adalah arus dioda dalam ampere; $I_{D,\mathrm{pk}}$ adalah nilai puncak pulsa; $I_{D,\mathrm{av}}$ adalah nilai rata-rata; $I_{D,\mathrm{rms}}$ adalah nilai efektif. Untuk 1N4007, lembar data onsemi mencantumkan arus maju rata-rata maksimum 1 A dan arus kejut maju nonberulang 30 A untuk gelombang setengah sinus 8,3 ms pada kondisi yang ditentukan; angka 30 A bukan batas puncak berulang. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Mohan, Undeland, dan Robbins (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung arus dari model rangkaian, misalnya $i_D(t)=[v_s(t)-v_C(t)-V_F]/R_s$ saat pembilang positif, dengan $R_s$ sebagai resistansi seri total dalam ohm. Tentukan $I_{D,\mathrm{pk}}=\max i_D(t)$ dan $I_{D,\mathrm{rms}}=\sqrt{(1/T)\int_0^T i_D^2(t)\,dt}$ untuk periode pengulangan $T$ dalam sekon. Bandingkan besaran tersebut dengan rating yang secara eksplisit tersedia pada lembar data, kondisi suhu, dan batas termal; bila rating puncak berulang tidak diberikan, jangan menyimpulkannya dari rating arus kejut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika model memberi $v_s-v_C-V_F=3{,}0$ V pada puncak pulsa dan $R_s=1{,}0$ Ω, maka $I_{D,\mathrm{pk}}=3{,}0/1{,}0=3{,}0$ A. Hasil itu hanya nilai model, bukan bukti bahwa dioda tertentu aman beroperasi berulang pada arus tersebut. Latihan: untuk pulsa berbentuk segitiga dengan puncak 2 A, durasi 1 ms, dan periode 20 ms, hitung arus rata-rata dan nilai efektif selama satu periode.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penyearah dioda PN daya dan Schottky serta pembacaan rating lembar data. Nilai arus kejut tidak dijadikan rating operasi berulang; pengendali atau regulator switching tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Sudut konduksi pada Subbab A menentukan bentuk pulsa yang perlu dianalisis di sini; Subbab C mengaitkan pulsa tersebut dengan arus efektif dan riak keluaran.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $I_{FSM}$ atau arus kejut nonberulang sebagai batas puncak yang boleh terjadi setiap periode. Memeriksa arus rata-rata saja tanpa menilai nilai efektif, temperatur sambungan, dan pulsa pengisian.</p>
</details>

<details>
<summary><h3>C. Riak Keluaran dan Arus Pulsa Pengisian</h3></summary>
<p><strong>Brief:</strong> Menghubungkan kebutuhan muatan beban, riak tegangan kapasitor, dan arus pulsa dioda.</p>
<h4>Tujuan</h4>
<p>Menghitung perkiraan riak tegangan untuk arus beban dan kapasitansi tertentu pada penyearah dengan filter kapasitor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor melepaskan muatan ke beban saat dioda tidak menghantar.</li>
<li>Frekuensi riak bergantung pada frekuensi sumber dan jenis penyearah.</li>
<li>Perkiraan riak tidak menentukan sendiri nilai puncak arus dioda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$C$ adalah kapasitansi dalam farad; $I_L$ adalah arus beban dalam ampere; $f_r$ adalah frekuensi riak dalam hertz; $\Delta V$ adalah perubahan tegangan kapasitor puncak-ke-puncak dalam volt. Untuk masukan sinus berfrekuensi $f$, penyearah setengah gelombang memiliki $f_r=f$, sedangkan penyearah gelombang penuh atau jembatan memiliki $f_r=2f$. Sumber: Hart (2011), Power Electronics; Mohan, Undeland, dan Robbins (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan asumsi arus beban hampir konstan dan riak kecil, muatan yang dilepas antarpengisian adalah $\Delta Q\approx I_L/f_r$, sehingga $\Delta V\approx\Delta Q/C=I_L/(f_rC)$. Langkah hitung: tentukan $f_r$ dari topologi, masukkan $I_L$ dan $C$ dalam satuan SI, lalu evaluasi perkiraan riak. Untuk menghitung arus puncak, diperlukan juga bentuk gelombang dan impedansi pengisian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk penyearah jembatan pada sumber 50 Hz, $f_r=100$ Hz. Dengan $I_L=0{,}10$ A dan $C=1000$ µF $=0{,}001$ F, diperoleh $\Delta V\approx0{,}10/(100\times0{,}001)=1{,}0$ V. Latihan: hitung perkiraan riak untuk penyearah setengah gelombang 50 Hz dengan beban 50 mA dan kapasitor 470 µF.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan merupakan pendekatan untuk riak kecil dan arus beban hampir konstan pada penyearah half-wave, full-wave, atau bridge. Analisis harmonik menyeluruh dan regulator switching berada di luar cakupan; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konsep sudut konduksi Subbab A dan menyiapkan analisis awal arus inrush pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi sumber sebagai frekuensi riak pada penyearah jembatan, yang menghasilkan perkiraan riak dua kali terlalu besar. Menganggap persamaan riak memberikan nilai arus puncak tanpa model impedansi pengisian.</p>
</details>

<details>
<summary><h3>D. Arus Inrush saat Kapasitor Dinyalakan</h3></summary>
<p><strong>Brief:</strong> Memperkirakan arus awal pengisian kapasitor dan mengidentifikasi faktor pembatasnya.</p>
<h4>Tujuan</h4>
<p>Menghitung arus awal pada model rangkaian seri resistansi-kapasitor dan menjelaskan batas penerapannya pada penyearah AC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor kosong dapat menarik arus besar ketika dihubungkan ke sumber.</li>
<li>Resistansi sumber, transformator, kabel, dan komponen seri membatasi arus.</li>
<li>Sudut penyalaan AC memengaruhi puncak inrush pada rangkaian nyata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_s$ adalah tegangan langkah sumber dalam volt; $R_s$ adalah resistansi seri total dalam ohm; $C$ adalah kapasitansi dalam farad; $\tau=R_sC$ adalah konstanta waktu dalam sekon. Persamaan langkah DC merupakan model ilustratif, bukan representasi lengkap pengisian dari jaringan AC. Sumber: Erickson dan Maksimović (2020), Bab 16; Mohan, Undeland, dan Robbins (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kapasitor mula-mula kosong yang dihubungkan ke langkah DC melalui $R_s$, arusnya $i(t)=(V_s/R_s)e^{-t/(R_sC)}$ untuk $t\geq0$; karena itu $i(0^+)=V_s/R_s$. Pada penyearah AC, gunakan tegangan sesaat sumber dan tegangan awal kapasitor dalam persamaan arus, serta masukkan impedansi total jalur pengisian. Hitung kondisi awal yang relevan dan verifikasi kemampuan dioda, kapasitor, transformator, serta sakelar terhadap pulsa tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk model langkah DC $V_s=12$ V, $R_s=4$ Ω, dan $C=1000$ µF, arus awal adalah $12/4=3$ A dan konstanta waktu $\tau=4\times0{,}001=0{,}004$ s atau 4 ms. Latihan: tentukan arus awal dan konstanta waktu untuk $V_s=24$ V, $R_s=8$ Ω, dan $C=2200$ µF.</p>
<h4>Batas Cakupan</h4>
<p>Model membahas pengisian kapasitor pada penyearah dioda dan rangkaian ekuivalen resistif sederhana. Teknik pembatas arus khusus dan regulator switching tidak dibahas; regulator switching menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Riak dan kebutuhan pengisian pada Subbab C menjelaskan arus berulang setelah penyalaan; Subbab E merangkum pemeriksaan desain untuk kondisi tunak dan transien.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung inrush hanya dari tegangan nominal tanpa memasukkan impedansi seri atau tegangan awal kapasitor. Menganggap arus inrush sesaat sama dengan arus puncak berulang selama operasi.</p>
</details>

<details>
<summary><h3>E. Prosedur Verifikasi Arus dan Batas Operasi</h3></summary>
<p><strong>Brief:</strong> Menyusun pemeriksaan terpadu atas sudut konduksi, arus pulsa berulang, inrush, dan rating komponen.</p>
<h4>Tujuan</h4>
<p>Menerapkan urutan pemeriksaan yang memisahkan perhitungan tunak, transien penyalaan, dan batas rating dioda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gunakan topologi dan frekuensi untuk menentukan interval pengisian.</li>
<li>Evaluasi arus tunak dengan bentuk gelombang yang memperhitungkan impedansi.</li>
<li>Periksa inrush secara terpisah dari arus berulang dan arus rata-rata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{RRM}$ adalah tegangan balik puncak berulang dalam volt; $I_{F(AV)}$ adalah arus maju rata-rata dalam ampere; $I_{FSM}$ adalah arus kejut maju nonberulang dalam ampere jika ditentukan lembar data. Nilai PIV rangkaian harus dibandingkan dengan rating tegangan balik dioda pada kondisi operasi yang sesuai. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet; Erickson dan Maksimović (2020), Bab 16.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan verifikasi: (1) tentukan tegangan puncak, frekuensi riak, topologi, dan tegangan balik maksimum; (2) perkirakan riak dengan $\Delta V\approx I_L/(f_rC)$; (3) gunakan model rangkaian dengan impedansi sumber untuk memperoleh $i_D(t)$ dan $I_{D,\mathrm{pk}}$; (4) evaluasi $I_{D,\mathrm{av}}$ dan $I_{D,\mathrm{rms}}$ dari bentuk gelombang; (5) hitung inrush dari kondisi awal penyalaan; dan (6) cocokkan setiap besaran dengan rating lembar data tanpa menyamakan rating kejut nonberulang dengan rating berulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk jembatan 50 Hz dengan beban 0,10 A dan kapasitor 1000 µF, perkiraan riak pada Subbab C adalah 1,0 V. Nilai itu tidak cukup untuk menetapkan arus puncak dioda: perhitungan tersebut masih memerlukan impedansi sumber, tegangan kapasitor sesaat, dan karakteristik dioda. Latihan: buat daftar data rangkaian dan rating lembar data yang diperlukan sebelum menetapkan dioda bagi penyearah jembatan berfilter kapasitor.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur dibatasi pada penyearah setengah gelombang, gelombang penuh, dan jembatan dengan dioda PN daya atau Schottky serta filter kapasitor. IEC 61000-3-2 membahas batas emisi arus harmonik untuk peralatan dalam lingkupnya, bukan rating arus dioda; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan sudut konduksi pada Subbab A, rating arus pada Subbab B, riak pada Subbab C, dan inrush pada Subbab D, sekaligus menjadi pengantar pemilihan komponen pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan dioda aman hanya karena arus rata-rata lebih kecil daripada rating arus rata-rata. Mengabaikan PIV atau menyamakan arus kejut nonberulang dengan kemampuan arus puncak berulang.</p>
</details>

</details>

<details>
<summary><h2>Bab 15: Filter Induktor (Choke) dan Filter LC pada Penyearah Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan induktor seri dan gabungan induktor-kapasitor untuk mengurangi riak pada keluaran penyearah daya. Analisis berfokus pada penyearah setengah gelombang dan gelombang penuh, dengan model yang menyatakan asumsi serta batas pendekatannya.</p>

<details>
<summary><h3>A. Sifat Induktor sebagai Filter Riak</h3></summary>
<p><strong>Brief:</strong> Induktor seri menentang perubahan arus, sehingga komponen arus riak lebih terhambat daripada komponen arus searah.</p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi riak dan menunjukkan hubungan antara tegangan rata-rata keluaran penyearah gelombang penuh dengan komponen riak utamanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reaktansi induktor bertambah sebanding dengan frekuensi.</li>
<li>Frekuensi riak penyearah setengah gelombang sama dengan frekuensi sumber, sedangkan penyearah gelombang penuh memiliki frekuensi riak dua kali frekuensi sumber.</li>
<li>Induktor nyata memiliki hambatan lilitan dan batas arus, selain induktansi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$L$ adalah induktansi dalam henri (H), $f$ frekuensi sumber dalam hertz (Hz), $\omega=2\pi f$ frekuensi sudut dalam radian per sekon (rad/s), dan $X_L=\omega L$ reaktansi induktif dalam ohm (Ω). Untuk masukan sinusoidal ideal dengan nilai puncak $V_m$, nilai rata-rata keluaran penyearah gelombang penuh ideal adalah $V_{\mathrm{DC}}=2V_m/\pi$. Sumber: Hart (2011), Bab 3; Bimbhra (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penyearah gelombang penuh, frekuensi riak ialah $f_r=2f$. Komponen riak pertama tegangan keluaran ideal mempunyai frekuensi sudut $2\omega$ dan amplitudo puncak $V_{r1}=4V_m/(3\pi)$. Prosedurnya: tentukan topologi penyearah, hitung $f_r$, lalu gunakan nilai $V_m$ untuk memperoleh $V_{\mathrm{DC}}$ dan komponen riak pertama. Rumus ini mengasumsikan dioda ideal dan sumber sinusoidal tanpa impedansi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk penyearah gelombang penuh ideal dengan $V_m=100$ V dan $f=50$ Hz, diperoleh $V_{\mathrm{DC}}=200/\pi=63{,}662$ V, $f_r=100$ Hz, dan $V_{r1}=400/(3\pi)=42{,}441$ V puncak. Perbandingan amplitudo riak pertama terhadap nilai rata-rata adalah $V_{r1}/V_{\mathrm{DC}}=2/3$, tepat berdasarkan persamaan tersebut. Latihan: ulangi perhitungan untuk $V_m=120$ V dan sumber 60 Hz; tentukan pula frekuensi riaknya.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membatasi analisis pada komponen riak keluaran penyearah dan sifat induktor. Pembahasan tidak mencakup regulator switching yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menghubungkan bentuk gelombang keluaran penyearah pada bab sebelumnya dengan penggunaan induktor seri pada subbab B dan filter LC pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi sumber sebagai frekuensi riak untuk penyearah gelombang penuh menghasilkan nilai reaktansi yang keliru. Menganggap induktor nyata tanpa hambatan lilitan juga dapat melebihkan tegangan keluaran.</p>
</details>

<details>
<summary><h3>B. Filter Masukan Induktor pada Penyearah</h3></summary>
<p><strong>Brief:</strong> Filter masukan induktor menempatkan induktor seri antara penyearah dan beban untuk mengurangi perubahan arus keluaran.</p>
<h4>Tujuan</h4>
<p>Mengestimasi faktor riak arus pada penyearah gelombang penuh dengan induktor seri menggunakan pendekatan riak kecil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Induktor seri menyimpan energi dalam medan magnet dan membatasi perubahan arus.</li>
<li>Rumus pendekatan faktor riak bergantung pada frekuensi sumber, beban, dan induktansi.</li>
<li>Konduksi dioda dan arus induktor perlu diperiksa pada beban yang berubah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_L$ adalah resistansi beban dalam ohm (Ω), $L$ induktansi seri dalam henri (H), $f$ frekuensi sumber dalam hertz (Hz), dan $r$ faktor riak arus tanpa satuan, yaitu nilai efektif komponen riak dibagi nilai searah. Sumber: Hart (2011), Bab 3; Bimbhra (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penyearah gelombang penuh dengan induktor masukan, pendekatan faktor riak adalah $r\approx R_L/(3\sqrt{2}\,\omega L)$, dengan $\omega=2\pi f$. Gunakan pendekatan ini hanya saat riak relatif kecil dan induktor mempertahankan arus kontinu. Langkah hitung: tentukan $R_L$, $f$, dan $L$; hitung $\omega$; lalu substitusikan nilainya. Jika hasil tidak kecil, pendekatan riak kecil perlu ditinjau ulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $R_L=100$ Ω, $f=50$ Hz, dan $L=1$ H, diperoleh $\omega=314{,}159$ rad/s dan $r\approx100/(3\sqrt{2}\times314{,}159\times1)=0{,}0750$, atau sekitar 7,50%. Nilai ini adalah estimasi menurut model pendekatan, bukan hasil pengukuran rangkaian nyata. Latihan: hitung $r$ untuk beban 80 Ω, frekuensi 60 Hz, dan induktansi 0,8 H.</p>
<h4>Batas Cakupan</h4>
<p>Analisis ini tidak mencakup kendali arus ataupun regulator switching; topik regulator switching dibahas di Buku 20. Pemilihan dioda tetap harus memeriksa arus maju dan tegangan balik puncak sesuai topologi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan sifat induktor pada subbab A dan menjadi dasar pembanding bagi susunan induktor-kapasitor di subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan rumus faktor riak tanpa membedakan penyearah setengah gelombang dari gelombang penuh dapat menghasilkan estimasi yang salah. Mengabaikan resistansi lilitan menyebabkan rugi daya dan penurunan tegangan keluaran tidak terhitung.</p>
</details>

<details>
<summary><h3>C. Filter LC pada Keluaran Penyearah</h3></summary>
<p><strong>Brief:</strong> Filter LC menggunakan induktor seri dan kapasitor paralel terhadap beban untuk meredam komponen riak tegangan.</p>
<h4>Tujuan</h4>
<p>Menghitung peredaman komponen riak pada frekuensi tertentu dengan model rangkaian LC dan beban resistif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Induktor seri menghambat komponen arus berfrekuensi riak, sedangkan kapasitor menyediakan lintasan bagi komponen tersebut.</li>
<li>Nilai induktansi dan kapasitansi menentukan frekuensi alami rangkaian.</li>
<li>Redaman dipengaruhi beban dan rugi-rugi komponen nyata.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$L$ adalah induktansi seri dalam henri (H), $C$ kapasitansi paralel dalam farad (F), $R_L$ resistansi beban dalam ohm (Ω), dan $\omega_r=2\pi f_r$ frekuensi sudut riak dalam radian per sekon (rad/s). Sumber: Hart (2011), Bab 3; Bimbhra (2012), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber riak tegangan ideal, induktor seri, serta gabungan kapasitor dan beban paralel, besar rasio tegangan keluaran terhadap masukan pada frekuensi riak dapat diperkirakan dengan $|H(j\omega_r)|=1/\sqrt{(1-\omega_r^2LC)^2+(\omega_r L/R_L)^2}$. Tentukan $f_r$, hitung $\omega_r$, lalu masukkan $L$, $C$, dan $R_L$. Model mengabaikan resistansi seri induktor dan impedansi sumber; hasil dekat resonansi perlu ditafsirkan hati-hati.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil $f_r=100$ Hz, $L=10$ mH, $C=1000$ μF, dan $R_L=100$ Ω. Maka $\omega_r=628{,}319$ rad/s, $\omega_r^2LC\approx3{,}948$, dan $\omega_rL/R_L\approx0{,}0628$. Persamaan memberikan $|H|\approx1/\sqrt{(1-3{,}948)^2+(0{,}0628)^2}\approx0{,}339$, sehingga model memperkirakan amplitudo riak keluaran sekitar 33,9% dari amplitudo riak masuk. Latihan: hitung rasio tersebut pada beban 50 Ω dengan nilai $L$, $C$, dan $f_r$ yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Susunan LC yang dibahas adalah filter pasif setelah penyearah, bukan konverter atau regulator switching. Regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengembangkan filter induktor masukan pada subbab B dengan menambahkan kapasitor. Hasilnya dapat dibandingkan dengan filter kapasitor yang dibahas pada bab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan beban dalam perhitungan dapat memberikan perkiraan peredaman yang keliru. Menempatkan kapasitor seri, bukan paralel terhadap beban, mengubah topologi dan persamaan rangkaian.</p>
</details>

<details>
<summary><h3>D. Penentuan Nilai Komponen dan Pemeriksaan Dioda</h3></summary>
<p><strong>Brief:</strong> Perancangan filter perlu mengaitkan kebutuhan riak dengan nilai komponen dan kemampuan dioda penyearah.</p>
<h4>Tujuan</h4>
<p>Menyusun urutan pemeriksaan untuk memilih induktor dan kapasitor serta menilai kecocokan dioda pada penyearah berfilter.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tentukan frekuensi riak dari jenis penyearah dan frekuensi sumber.</li>
<li>Gunakan sasaran riak untuk menaksir nilai komponen, lalu periksa arus dan tegangan kerja.</li>
<li>Periksa arus maju dan tegangan balik puncak dioda berdasarkan topologi serta lembar data.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{DC}}$ adalah tegangan searah rata-rata dalam volt (V), $V_r$ tegangan riak dalam volt (V) dengan definisi nilai efektif atau puncak-ke-puncak yang harus dinyatakan, $I_F$ arus maju dioda dalam ampere (A), dan PIV adalah tegangan balik puncak dalam volt (V). Sumber: Hart (2011), Bab 3; Bimbhra (2012), Bab 2; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk taksiran awal kapasitor masukan dengan arus beban hampir konstan, perubahan tegangan puncak-ke-puncak dapat didekati dengan $\Delta V\approx I_L/(f_r C)$, sehingga $C\approx I_L/(f_r\Delta V)$. Tetapkan dulu definisi riak dan sasaran $\Delta V$, hitung $f_r$, lalu taksir $C$. Selanjutnya periksa tegangan kerja kapasitor, arus riak, arus dioda, PIV, serta penurunan tegangan dan pemanasan. Pendekatan kapasitor ini tidak menggantikan analisis filter LC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk penyearah gelombang penuh 50 Hz dengan arus beban 0,10 A dan sasaran riak 2,0 V puncak-ke-puncak, $f_r=100$ Hz dan $C\approx0{,}10/(100\times2{,}0)=0{,}0005$ F, yaitu 500 μF. Hasil tersebut adalah taksiran ideal; pemilihan komponen nyata memerlukan pemeriksaan arus riak dan toleransi. Latihan: hitung taksiran $C$ untuk arus 0,20 A, sumber 60 Hz, dan sasaran riak 3,0 V puncak-ke-puncak.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan dioda mencakup penyearah daya berbasis dioda PN, termasuk seri 1N4007, dan dioda Schottky seperti seri 1N5817–1N5819 dengan merujuk lembar data masing-masing. Tidak dibahas pengaturan tegangan dengan regulator switching, yang menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Prosedur ini memakai pendekatan filter pada subbab B dan C serta konsep PIV dan filter kapasitor dari bab-bab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai efektif riak seolah-olah sama dengan nilai puncak-ke-puncak mengacaukan perbandingan terhadap sasaran. Memilih dioda hanya dari arus rata-rata tanpa memeriksa PIV dapat menyebabkan tegangan balik melampaui batas komponen.</p>
</details>

<details>
<summary><h3>E. Perbandingan, Pengukuran, dan Batas Model Filter</h3></summary>
<p><strong>Brief:</strong> Verifikasi pengukuran membantu membedakan manfaat filter induktor, filter LC, dan filter kapasitor sekaligus menilai keterbatasan model ideal.</p>
<h4>Tujuan</h4>
<p>Menghitung faktor riak dari data tegangan keluaran dan menetapkan pemeriksaan praktis pada rangkaian penyearah berfilter.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Faktor riak tegangan adalah nilai efektif komponen riak dibagi nilai rata-rata searah.</li>
<li>Pengukuran perlu menyatakan titik ukur, beban, frekuensi sumber, dan definisi riak.</li>
<li>Rugi komponen, beban, serta bentuk gelombang dapat membuat hasil berbeda dari model ideal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{DC}}$ adalah nilai rata-rata tegangan keluaran dalam volt (V), $V_{r,\mathrm{RMS}}$ nilai efektif komponen riak dalam volt (V), dan $r_v$ faktor riak tegangan tanpa satuan. Sumber: Hart (2011), Bab 3; Bimbhra (2012), Bab 2; Rashid (2014), Power Electronics: Devices, Circuits, and Applications, edisi ke-4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung faktor riak dengan $r_v=V_{r,\mathrm{RMS}}/V_{\mathrm{DC}}$. Untuk pengukuran, catat tegangan keluaran dan beban, pisahkan komponen searah dari komponen riak menggunakan alat ukur yang sesuai, lalu bagi nilai efektif riak dengan nilai searah. Jangan memasukkan komponen searah ke dalam $V_{r,\mathrm{RMS}}$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika keluaran terukur memiliki $V_{\mathrm{DC}}=12{,}0$ V dan komponen riak efektif $V_{r,\mathrm{RMS}}=0{,}60$ V, maka $r_v=0{,}60/12{,}0=0{,}050$, atau 5,0%. Latihan: keluaran lain memiliki nilai searah 9,0 V dan riak efektif 0,45 V; hitung faktor riaknya dan bandingkan dengan contoh.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan hanya mencakup penyaringan pasif pada keluaran penyearah setengah gelombang, gelombang penuh, dan jembatan. Tidak membahas kendali umpan balik maupun regulator switching; materi tersebut dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum penerapan filter induktor dan LC pada subbab B–D serta menghubungkannya dengan pengukuran keluaran penyearah pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur nilai riak puncak-ke-puncak dengan nilai efektif menghasilkan faktor riak yang tidak sebanding. Membandingkan dua filter dengan beban atau tegangan masukan berbeda juga tidak mengisolasi pengaruh filter.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Penyearah Tiga Fasa Setengah Gelombang dan Jembatan Enam Pulsa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan penyearah tiga fasa setengah gelombang dengan penyearah jembatan enam pulsa melalui topologi, bentuk gelombang, nilai rata-rata, tegangan balik puncak, dan riak. Analisis menggunakan dioda ideal sebagai model awal; pengaruh jatuh tegangan dioda dan kapasitor penyaring dibahas sebagai koreksi praktis, tanpa memasuki pembahasan regulator switching.</p>

<details>
<summary><h3>A. Sistem Tiga Fasa dan Prinsip Komutasi Dioda</h3></summary>
<p><strong>Brief:</strong> Menetapkan notasi tegangan tiga fasa serta cara pasangan dioda yang menghantar berganti mengikuti tegangan sesaat.</p>
<h4>Tujuan</h4>
<p>Menentukan tegangan fasa dan tegangan antarfasa serta mengidentifikasi dioda yang menghantar dari nilai tegangan sesaat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tegangan fasa seimbang berbeda sudut sebesar $120^\circ$ listrik.</li>
<li>Tegangan antarfasa merupakan selisih dua tegangan fasa, dengan nilai efektif $\sqrt{3}$ kali nilai efektif fasa.</li>
<li>Dioda menghantar ketika bias maju; urutan komutasi ditentukan oleh perbandingan tegangan sesaat pada terminalnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{ph}}$ adalah nilai efektif tegangan fasa-ke-netral dalam volt; $V_{\mathrm{LL}}$ adalah nilai efektif tegangan antarfasa dalam volt; $V_m=\sqrt{2}V_{\mathrm{ph}}$ adalah amplitudo tegangan fasa dalam volt; $f$ adalah frekuensi sumber dalam hertz. Untuk sistem seimbang, $V_{\mathrm{LL}}=\sqrt{3}V_{\mathrm{ph}}$. Sumber: Rashid (2014), Bab 3; Mohan, Undeland, dan Robbins (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan tegangan fasa sebagai $v_a=V_m\sin(\omega t)$, $v_b=V_m\sin(\omega t-2\pi/3)$, dan $v_c=V_m\sin(\omega t-4\pi/3)$, dengan $\omega=2\pi f$. Untuk memperoleh tegangan antarfasa, hitung selisih, misalnya $v_{ab}=v_a-v_b$; amplitudonya adalah $\sqrt{3}V_m$. Pada penyearah setengah gelombang, dioda yang terhubung ke fasa dengan tegangan tertinggi menghantar. Pada jembatan, dioda sisi atas yang terhubung ke fasa tertinggi dan dioda sisi bawah yang terhubung ke fasa terendah menghantar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sumber seimbang dengan $V_{\mathrm{ph}}=120\ \mathrm{V}$, diperoleh $V_{\mathrm{LL}}=\sqrt{3}(120)=207{,}8460969\ \mathrm{V}$ dan $V_m=\sqrt{2}(120)=169{,}7056275\ \mathrm{V}$. Latihan: hitung $V_{\mathrm{LL}}$ dan $V_m$ untuk $V_{\mathrm{ph}}=230\ \mathrm{V}$, lalu tentukan pasangan dioda jembatan yang menghantar ketika fasa $b$ tertinggi dan fasa $a$ terendah.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup sumber tiga fasa ideal dan komutasi alami dioda. Pengendalian menggunakan sakelar terkendali dan regulator switching tidak dibahas; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar untuk topologi setengah gelombang pada Subbab B dan analisis jembatan pada Subbab D; notasi tegangan juga dipakai dalam pembahasan riak pada Subbab C dan E.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan tegangan fasa-ke-netral dengan tegangan antarfasa mengakibatkan hasil tegangan keluaran keliru. Kesalahan lain ialah menentukan komutasi hanya dari urutan nama fasa tanpa membandingkan tegangan sesaat.</p>
</details>

<details>
<summary><h3>B. Penyearah Tiga Fasa Setengah Gelombang</h3></summary>
<p><strong>Brief:</strong> Menguraikan rangkaian tiga dioda, interval konduksi, nilai rata-rata keluaran, dan tegangan balik puncak.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan keluaran rata-rata dan tegangan balik puncak dioda pada penyearah tiga fasa setengah gelombang ideal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu dioda menghantar pada satu waktu, menghubungkan fasa tertinggi ke beban.</li>
<li>Setiap dioda menghantar selama $120^\circ$ listrik dalam satu periode.</li>
<li>Frekuensi riak keluaran adalah tiga kali frekuensi sumber.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{dc}}$ adalah nilai rata-rata tegangan keluaran dalam volt; $V_{\mathrm{PIV}}$ adalah tegangan balik puncak yang harus ditahan dioda dalam volt. Dengan dioda ideal dan beban resistif, tegangan keluaran mengikuti selubung atas tiga tegangan fasa. Sumber: Rashid (2014), Bab 3; Mohan, Undeland, dan Robbins (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Integrasi selubung atas selama satu periode menghasilkan $V_{\mathrm{dc}}=\frac{3\sqrt{3}}{2\pi}V_m=\frac{3\sqrt{6}}{2\pi}V_{\mathrm{ph}}\approx1{,}17V_{\mathrm{ph}}$. Tegangan balik maksimum terjadi ketika satu dioda tidak menghantar dan tegangan terminalnya dibandingkan dengan fasa yang sedang tertinggi, sehingga $V_{\mathrm{PIV}}=\sqrt{3}V_m=\sqrt{6}V_{\mathrm{ph}}$. Untuk pemeriksaan awal, pilih rating tegangan balik berulang di atas nilai puncak hasil hitung dan tambahkan margin sesuai transien serta kondisi sumber.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_{\mathrm{ph}}=120\ \mathrm{V}$, $V_{\mathrm{dc}}=\frac{3\sqrt{6}}{2\pi}(120)=140{,}357\ \mathrm{V}$ dan $V_{\mathrm{PIV}}=\sqrt{6}(120)=293{,}939\ \mathrm{V}$. Latihan: hitung kedua nilai tersebut untuk $V_{\mathrm{ph}}=230\ \mathrm{V}$ dan jelaskan mengapa tegangan balik puncak tidak sama dengan tegangan efektif fasa.</p>
<h4>Batas Cakupan</h4>
<p>Hasil berlaku untuk sumber seimbang ideal, dioda ideal, dan beban yang tidak mengubah pola konduksi. Rancangan pengendali tegangan dan regulator switching tidak dibahas; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Topologi ini menerapkan komutasi pada Subbab A. Nilai rata-rata dan frekuensi riaknya dibandingkan dengan jembatan enam pulsa pada Subbab D dan E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus penyearah satu fasa untuk menghitung keluaran tiga fasa menghasilkan nilai rata-rata yang salah. Memilih dioda hanya berdasarkan arus tanpa memeriksa $V_{\mathrm{PIV}}$ juga dapat menyebabkan kegagalan saat dioda menahan tegangan balik.</p>
</details>

<details>
<summary><h3>C. Riak dan Penyaringan Keluaran Setengah Gelombang</h3></summary>
<p><strong>Brief:</strong> Menilai riak keluaran penyearah tiga fasa setengah gelombang dan memperkirakan kapasitansi penyaring untuk beban arus hampir konstan.</p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi riak, faktor riak ideal, dan perkiraan kapasitansi minimum berdasarkan batas riak tegangan yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Terdapat tiga pulsa keluaran untuk setiap periode sumber.</li>
<li>Faktor riak menyatakan perbandingan nilai efektif komponen riak terhadap nilai rata-rata keluaran.</li>
<li>Kapasitor memperkecil perubahan tegangan dengan menyimpan muatan di antara puncak pulsa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_r$ adalah frekuensi riak dalam hertz; $r$ adalah faktor riak tanpa satuan; $C$ adalah kapasitansi dalam farad; $I_L$ adalah arus beban dalam ampere; $\Delta V$ adalah perubahan tegangan puncak-ke-puncak dalam volt. Untuk keluaran ideal tanpa penyaring, $r\approx0{,}183$. Sumber: Rashid (2014), Bab 3; Mohan, Undeland, dan Robbins (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Frekuensi riak adalah $f_r=3f$. Faktor riak didefinisikan sebagai $r=\sqrt{(V_{\mathrm{rms}}/V_{\mathrm{dc}})^2-1}$, dengan $V_{\mathrm{rms}}$ nilai efektif total keluaran. Untuk penyaring kapasitor dan riak relatif kecil, perkiraan pertama ialah $\Delta V\approx I_L/(f_rC)$; maka $C\gtrsim I_L/(f_r\Delta V)$. Persamaan pendekatan ini menganggap arus beban hampir konstan dan pengisian kapasitor berlangsung singkat di sekitar puncak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $f=50\ \mathrm{Hz}$, $f_r=150\ \mathrm{Hz}$. Untuk $I_L=1{,}5\ \mathrm{A}$, batas $\Delta V=5\ \mathrm{V}$ memberi $C\gtrsim1{,}5/(150\times5)=0{,}002\ \mathrm{F}=2000\ \mathrm{\mu F}$. Latihan: hitung kapasitansi perkiraan untuk $I_L=2\ \mathrm{A}$, $f=60\ \mathrm{Hz}$, dan $\Delta V=4\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Perkiraan penyaringan ini tidak mencakup impedansi sumber, resistansi seri kapasitor, arus lonjakan, atau dinamika kendali. Regulator switching tidak dibahas; pembahasannya terdapat di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melanjutkan karakteristik keluaran Subbab B. Hasilnya menjadi pembanding terhadap frekuensi riak dan penyaringan jembatan enam pulsa pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $f$ sebagai frekuensi riak tanpa faktor tiga membuat perkiraan kapasitansi terlalu besar. Menganggap kapasitor menghapus riak sepenuhnya juga keliru; tegangan tetap berubah sesuai arus beban dan kapasitansi.</p>
</details>

<details>
<summary><h3>D. Penyearah Jembatan Tiga Fasa Enam Pulsa</h3></summary>
<p><strong>Brief:</strong> Menjelaskan jembatan enam dioda, pasangan konduksi, tegangan rata-rata, dan tegangan balik puncak.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan keluaran rata-rata dan tegangan balik puncak dioda pada jembatan tiga fasa ideal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jembatan terdiri atas tiga dioda kelompok atas dan tiga dioda kelompok bawah.</li>
<li>Dua dioda menghantar pada setiap saat; satu menghubungkan fasa tertinggi ke terminal positif dan satu menghubungkan fasa terendah ke terminal negatif.</li>
<li>Terdapat enam pulsa keluaran dalam satu periode sumber.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{dc}}$ adalah tegangan keluaran rata-rata dalam volt; $V_{\mathrm{LL}}$ adalah tegangan antarfasa efektif dalam volt; $V_{\mathrm{PIV}}$ adalah tegangan balik puncak per dioda dalam volt. Sumber: Rashid (2014), Bab 3; Mohan, Undeland, dan Robbins (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan mengintegralkan potongan tegangan antarfasa yang membentuk keluaran, diperoleh $V_{\mathrm{dc}}=\frac{3\sqrt{2}}{\pi}V_{\mathrm{LL}}\approx1{,}35V_{\mathrm{LL}}$. Untuk jembatan dioda ideal, tegangan balik puncak per dioda adalah $V_{\mathrm{PIV}}=\sqrt{2}V_{\mathrm{LL}}$. Hitung $V_{\mathrm{LL}}$ terlebih dahulu dari data sumber; kemudian tentukan nilai rata-rata dan nilai puncak balik sebelum memilih rating dioda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_{\mathrm{LL}}=208\ \mathrm{V}$, $V_{\mathrm{dc}}=\frac{3\sqrt{2}}{\pi}(208)=280{,}785\ \mathrm{V}$ dan $V_{\mathrm{PIV}}=\sqrt{2}(208)=294{,}156\ \mathrm{V}$. Latihan: hitung $V_{\mathrm{dc}}$ dan $V_{\mathrm{PIV}}$ untuk $V_{\mathrm{LL}}=400\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Analisis menganggap sumber seimbang, dioda ideal, dan komutasi tanpa tumpang tindih. Kendali berfase dan regulator switching tidak dibahas; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan tegangan antarfasa dan aturan komutasi dari Subbab A. Hasilnya dibandingkan dengan topologi setengah gelombang di Subbab B dan menjadi dasar analisis riak di Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan koefisien $1{,}17$ penyearah setengah gelombang pada jembatan menghasilkan tegangan rata-rata yang salah. Tegangan efektif antarfasa juga tidak boleh langsung dipakai sebagai tegangan puncak untuk pemeriksaan $V_{\mathrm{PIV}}$.</p>
</details>

<details>
<summary><h3>E. Riak dan Kapasitor Penyaring pada Jembatan</h3></summary>
<p><strong>Brief:</strong> Menghubungkan enam pulsa dengan frekuensi riak, faktor riak, dan perkiraan penyaringan kapasitif.</p>
<h4>Tujuan</h4>
<p>Menentukan frekuensi riak jembatan enam pulsa dan memperkirakan kapasitansi untuk memenuhi batas riak tegangan tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Frekuensi riak jembatan adalah enam kali frekuensi sumber.</li>
<li>Faktor riak ideal tanpa kapasitor lebih kecil daripada faktor riak penyearah tiga fasa setengah gelombang.</li>
<li>Kapasitor penyaring mengurangi riak, tetapi meningkatkan arus pengisian dioda dan sumber.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_r$ adalah frekuensi riak dalam hertz; $r$ adalah faktor riak tanpa satuan; $C$ adalah kapasitansi dalam farad; $I_L$ adalah arus beban dalam ampere; $\Delta V$ adalah riak puncak-ke-puncak dalam volt. Untuk jembatan ideal tanpa penyaring, $r\approx0{,}042$. Sumber: Rashid (2014), Bab 3; Mohan, Undeland, dan Robbins (2003), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Frekuensi riak adalah $f_r=6f$. Faktor riak menggunakan definisi $r=\sqrt{(V_{\mathrm{rms}}/V_{\mathrm{dc}})^2-1}$. Dengan kapasitor dan beban berarus hampir konstan, perkiraan pertama ialah $\Delta V\approx I_L/(f_rC)$, sehingga $C\gtrsim I_L/(6f\Delta V)$. Nilai terpilih perlu diperiksa terhadap toleransi kapasitor, arus riak kapasitor, arus lonjakan, serta batas tegangan dan arus dioda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $f=50\ \mathrm{Hz}$, $I_L=2\ \mathrm{A}$, dan $\Delta V=5\ \mathrm{V}$, diperoleh $f_r=300\ \mathrm{Hz}$ dan $C\gtrsim2/(300\times5)=0{,}001333\ \mathrm{F}\approx1333\ \mathrm{\mu F}$. Latihan: hitung kapasitansi perkiraan untuk $f=60\ \mathrm{Hz}$, $I_L=3\ \mathrm{A}$, dan $\Delta V=6\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Model ini merupakan perkiraan untuk riak kecil dan tidak menggantikan pemeriksaan arus puncak maupun pemanasan komponen. Tidak dibahas konverter terkendali atau regulator switching; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan hasil tegangan rata-rata Subbab D dan membandingkan riaknya dengan Subbab C. Pertimbangan pemilihan dioda dan batas rancangan dirangkum pada Subbab F.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kapasitansi dengan frekuensi sumber, bukan enam kali frekuensi sumber, menghasilkan estimasi yang tidak konsisten dengan pulsa jembatan. Mengabaikan arus pengisian puncak dapat membuat dioda atau kapasitor bekerja melampaui ratingnya.</p>
</details>

<details>
<summary><h3>F. Pemilihan Dioda dan Pemeriksaan Rancangan</h3></summary>
<p><strong>Brief:</strong> Menyusun pemeriksaan rating dioda dan komponen penyaring dengan membandingkan kedua topologi serta batas penerapan dioda daya.</p>
<h4>Tujuan</h4>
<p>Menyusun daftar pemeriksaan kuantitatif untuk rating tegangan, arus, dan riak sebelum memilih komponen penyearah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rating tegangan balik harus melampaui tegangan balik puncak, dengan margin terhadap transien yang dapat diperkirakan.</li>
<li>Rating arus harus sesuai dengan arus beban dan bentuk arus dioda, termasuk arus pengisian kapasitor.</li>
<li>Dioda silikon umum seperti 1N4007 dan dioda Schottky seperti 1N5817–1N5819 memiliki batas arus, tegangan, dan kondisi termal yang harus diperiksa pada lembar data masing-masing.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{RRM}}$ adalah tegangan balik puncak berulang maksimum dioda dalam volt; $I_{\mathrm{F}}$ adalah arus maju dalam ampere; $I_{\mathrm{FSM}}$ adalah arus maju lonjakan bukan berulang dalam ampere; $T_j$ adalah suhu sambungan dalam derajat Celsius. Angka tipe komponen bukan pengganti pemeriksaan seluruh rating dan kondisi pemasangan. Sumber: onsemi, lembar data 1N4001–1N4007; Vishay General Semiconductor, lembar data 1N5817–1N5819; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penyearah setengah gelombang, hitung $V_{\mathrm{PIV}}=\sqrt{6}V_{\mathrm{ph}}$; untuk jembatan, hitung $V_{\mathrm{PIV}}=\sqrt{2}V_{\mathrm{LL}}$. Pastikan $V_{\mathrm{RRM}}\gt V_{\mathrm{PIV}}$ dengan margin rancangan yang mempertimbangkan variasi sumber dan transien. Selanjutnya, periksa arus maju rata-rata, arus lonjakan saat kapasitor mulai mengisi, disipasi daya, dan suhu sambungan berdasarkan kondisi pendinginan. Verifikasi pula kapasitansi dari perkiraan $\Delta V\approx I_L/(f_rC)$ serta batas tegangan kerja kapasitor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada jembatan dengan $V_{\mathrm{LL}}=208\ \mathrm{V}$, $V_{\mathrm{PIV}}=294{,}156\ \mathrm{V}$. Dioda dengan $V_{\mathrm{RRM}}=1000\ \mathrm{V}$ memenuhi pemeriksaan tegangan balik statis tersebut karena $1000\ \mathrm{V}\gt294{,}156\ \mathrm{V}$; kecukupan arus, lonjakan, dan suhu tetap harus diperiksa terpisah pada lembar data. Latihan: untuk jembatan dengan $V_{\mathrm{LL}}=400\ \mathrm{V}$ dan dioda berating $V_{\mathrm{RRM}}=600\ \mathrm{V}$, tentukan apakah pemeriksaan tegangan balik statis terpenuhi, lalu sebutkan dua pemeriksaan komponen lain.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pemilihan pada dioda PN daya dan Schottky, penyearah, serta kapasitor penyaring. Dioda 1N4007 tidak boleh diasumsikan cocok untuk setiap arus atau frekuensi hanya berdasarkan nomor tipenya; lembar data dan kondisi termal harus digunakan. Regulator switching tidak dibahas; materi tersebut dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum pemeriksaan yang berasal dari Subbab B hingga E. Untuk penelusuran lebih lanjut, gunakan analisis penyearah dan beban pada bab sebelum bab ini serta topik penyearah terkendali pada bab sesudahnya sesuai susunan buku.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap terpenuhinya rating tegangan balik menjamin dioda aman tanpa memeriksa arus, lonjakan, dan suhu sambungan. Menggunakan rating arus lembar data tanpa memperhatikan kondisi pengujian dan pendinginan juga dapat menghasilkan rancangan yang tidak aman.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Efek Induktansi Sumber dan Fenomena Komutasi (Overlap) pada Bridge Rectifier</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana induktansi pada jalur sumber membatasi perubahan arus dioda dan menyebabkan komutasi bertumpang tindih pada penyearah jembatan. Pembahasan menggunakan model sumber sinusoidal dan beban berarus hampir konstan untuk menunjukkan hubungan antara induktansi, sudut overlap, dan penurunan tegangan keluaran; beban dengan kapasitor filter memerlukan perhatian khusus karena arusnya tidak konstan.</p>

<details>
<summary><h3>A. Model Sumber dan Induktansi Seri</h3></summary>
<p><strong>Brief:</strong> Memodelkan sumber AC dan induktansi seri yang membatasi laju perubahan arus saat pasangan dioda jembatan berganti menghantarkan.</p>
<h4>Tujuan</h4>
<p>Menentukan model rangkaian ekuivalen sumber yang digunakan untuk menganalisis komutasi dioda pada penyearah jembatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sumber sinusoidal dimodelkan dengan tegangan sesaat $v_s(t)=V_m\sin(\omega t)$.</li>
<li>Induktansi sumber dapat berasal dari transformator, kabel, atau unsur induktif lain pada jalur AC.</li>
<li>Induktansi total pada lintasan komutasi membatasi perubahan arus menurut hubungan tegangan-induktor.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ adalah amplitudo tegangan sumber dalam volt (V), $\omega=2\pi f$ adalah frekuensi sudut dalam radian per sekon (rad/s), $f$ adalah frekuensi dalam hertz (Hz), dan $L_c$ adalah induktansi total lintasan komutasi dalam henry (H). $i_c$ menyatakan arus komutasi dalam ampere (A). Model ini menganggap induktor linier dan mengabaikan resistansi sumber serta jatuh tegangan dioda saat menurunkan persamaan komutasi. Sumber: Mohan et al. (2003), Bab 5; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tegangan pada induktansi lintasan memenuhi $v_{L_c}=L_c\,di_c/dt$. Untuk analisis terhadap sudut listrik $\theta=\omega t$, hubungan tersebut menjadi $v_{L_c}=\omega L_c\,di_c/d\theta$. Langkah analisis: tentukan lintasan arus yang sedang berkomutasi, jumlahkan induktansi pada lintasan itu untuk memperoleh $L_c$, lalu gunakan persamaan induktor dengan tegangan sumber yang berlaku selama interval komutasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika induktansi total lintasan komutasi $L_c=2\,\text{mH}$ dan laju perubahan arus sesaat $di_c/dt=500\,\text{A/s}$, tegangan induktornya adalah $v_{L_c}=0{,}002\times500=1\,\text{V}$. Latihan: hitung tegangan induktor untuk $L_c=1{,}5\,\text{mH}$ dan $di_c/dt=800\,\text{A/s}$.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas model sumber dan induktansi seri pada penyearah dioda PN daya, termasuk 1N4007 dan dioda Schottky. Pembahasan tidak mencakup regulator switching; topik tersebut dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Model ini menjadi dasar subbab B tentang urutan komutasi dan subbab C tentang perhitungan sudut overlap; pembaca dapat mengaitkannya dengan pembahasan penyearah jembatan pada bab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memakai satu induktansi penghantar tanpa memastikan apakah nilai yang digunakan adalah induktansi total lintasan komutasi. Kesalahan lain ialah mengabaikan satuan, terutama saat mengubah milihenry menjadi henry.</p>
</details>

<details>
<summary><h3>B. Urutan Komutasi dan Terbentuknya Overlap</h3></summary>
<p><strong>Brief:</strong> Menjelaskan pergantian arus dari satu pasangan dioda ke pasangan berikutnya ketika tegangan sumber berubah polaritas.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi pasangan dioda yang menghantarkan dan menjelaskan mengapa arus tidak berpindah seketika saat komutasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dalam setiap setengah siklus, satu pasangan dioda menyalurkan arus ke beban dengan polaritas keluaran yang sama.</li>
<li>Di sekitar pergantian setengah siklus, induktansi mempertahankan arus pada lintasan yang sedang menghantarkan.</li>
<li>Selama overlap, pasangan yang baru mulai menghantarkan dan pasangan yang akan berhenti menghantarkan sama-sama membawa arus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Overlap adalah interval sudut ketika arus berpindah secara bertahap antara pasangan dioda lama dan pasangan dioda baru. Sudut overlap dinyatakan dengan $\mu$ dalam radian atau derajat listrik. Arus beban dinyatakan dengan $I_d$ dalam ampere (A). Dalam model beban berarus hampir konstan, jumlah arus kedua lintasan selama komutasi mendekati $I_d$. Sumber: Mohan et al. (2003), Bab 5; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung urutan komutasi, tentukan terlebih dahulu pasangan dioda yang aktif sebelum pergantian polaritas, kemudian tandai pasangan yang mulai menghantarkan. Selama overlap, arus pasangan baru meningkat sementara arus pasangan lama menurun; jumlahnya mendekati $I_d$. Interval tersebut berakhir ketika arus pasangan lama menjadi nol. Karena $L_c\gt0$, laju perpindahan arus terbatas dan komutasi tidak berlangsung seketika.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk arus beban konstan $I_d=2\,\text{A}$, jika pada suatu saat arus pasangan lama $0{,}7\,\text{A}$, arus pasangan baru adalah $2-0{,}7=1{,}3\,\text{A}$ menurut model arus total konstan. Latihan: tentukan arus pasangan baru ketika $I_d=3{,}5\,\text{A}$ dan arus pasangan lama $1{,}2\,\text{A}$.</p>
<h4>Batas Cakupan</h4>
<p>Urutan yang dibahas berlaku untuk bridge rectifier berbasis dioda pada sumber AC. Peralihan kendali sakelar dan strategi pengendalian konverter tidak dibahas; regulator switching dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan model induktansi untuk memahami keterlambatan perpindahan arus. Subbab C menggunakan urutan ini untuk menurunkan hubungan antara $L_c$, $I_d$, dan $\mu$.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap arus langsung berpindah penuh ke pasangan dioda baru tepat saat polaritas sumber berubah. Jangan pula menganggap kedua pasangan menghantarkan penuh sepanjang interval overlap; arusnya saling berubah dengan jumlah mendekati arus beban.</p>
</details>

<details>
<summary><h3>C. Hubungan Induktansi, Arus Beban, dan Sudut Overlap</h3></summary>
<p><strong>Brief:</strong> Menghitung sudut overlap dari persamaan tegangan-induktor untuk model sumber sinusoidal dan arus beban yang hampir konstan.</p>
<h4>Tujuan</h4>
<p>Menghitung sudut overlap dari amplitudo sumber, frekuensi, induktansi lintasan komutasi, dan arus beban.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selama komutasi, tegangan sumber mendorong perubahan arus pada induktansi lintasan.</li>
<li>Integrasi tegangan selama interval overlap menghubungkan perubahan arus dengan sudut $\mu$.</li>
<li>Induktansi atau arus beban yang lebih besar cenderung memperpanjang interval overlap pada kondisi sumber yang sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ adalah amplitudo tegangan sinusoidal (V), $\omega$ adalah frekuensi sudut (rad/s), $L_c$ adalah induktansi total lintasan komutasi (H), $I_d$ adalah arus beban yang dianggap konstan (A), dan $\mu$ adalah sudut overlap (rad). Persamaan berikut mengasumsikan komutasi dimulai pada perlintasan nol sumber sinusoidal, resistansi diabaikan, dan arus beban hampir konstan. Sumber: Mohan et al. (2003), Bab 5; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Integrasi tegangan sumber selama interval komutasi menghasilkan $V_m(1-\cos\mu)=\omega L_c I_d$. Dengan demikian, $\mu=\cos^{-1}\!\left(1-\frac{\omega L_c I_d}{V_m}\right)$. Langkah hitung: ubah $f$ menjadi $\omega=2\pi f$, pastikan $L_c$ dalam henry, hitung $x=\omega L_c I_d/V_m$, kemudian hitung $\mu=\cos^{-1}(1-x)$. Model ini mensyaratkan $0\le x\le2$; nilai di luar rentang itu menandakan asumsi atau kondisi operasi perlu ditinjau.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil $V_m=100\,\text{V}$, $f=50\,\text{Hz}$, $L_c=1\,\text{mH}$, dan $I_d=6{,}3661977\,\text{A}$. Maka $\omega L_c I_d=2\pi(50)(0{,}001)(6{,}3661977)\approx2\,\text{V}$, sehingga $\cos\mu=0{,}98$ dan $\mu=\cos^{-1}(0{,}98)\approx0{,}2003\,\text{rad}\approx11{,}48^\circ$. Latihan: dengan parameter sama, hitung $\mu$ jika arus beban dinaikkan menjadi $10\,\text{A}$.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan ini merupakan pendekatan untuk arus beban hampir konstan, bukan model universal untuk semua bentuk arus. Analisis rinci arus pengisian kapasitor filter memerlukan model beban dan sumber yang sesuai; regulator switching tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Persamaan ini menerapkan model pada subbab A dan urutan arus pada subbab B. Subbab D menjelaskan akibat overlap terhadap tegangan rata-rata dan batas penggunaan hasil hitung.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan hitung yang nyata ialah memasukkan frekuensi $f$ langsung sebagai pengganti $\omega$ tanpa faktor $2\pi$. Kesalahan lain ialah menggunakan nilai induktansi dalam milihenry tanpa mengubahnya menjadi henry.</p>
</details>

<details>
<summary><h3>D. Penurunan Tegangan Keluaran dan Batas Model</h3></summary>
<p><strong>Brief:</strong> Menilai dampak overlap pada tegangan rata-rata penyearah jembatan serta membedakan model arus kontinu dari penyearah dengan kapasitor filter.</p>
<h4>Tujuan</h4>
<p>Menghitung penurunan tegangan rata-rata akibat overlap dalam model arus beban hampir konstan dan mengenali kondisi ketika pendekatan tersebut tidak memadai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selama overlap, tegangan keluaran menyimpang dari bentuk ideal karena arus sedang berpindah antar lintasan.</li>
<li>Untuk model sinusoidal dan arus hampir konstan yang dinyatakan pada subbab C, penurunan rata-rata terkait dengan luas tegangan selama interval komutasi.</li>
<li>Pada kapasitor filter, arus dioda berupa pulsa pengisian sehingga asumsi arus beban konstan tidak langsung berlaku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{d0}$ adalah tegangan keluaran rata-rata ideal tanpa induktansi komutasi (V), $V_d$ adalah tegangan keluaran rata-rata dengan overlap (V), dan $\Delta V_\mu=V_{d0}-V_d$ adalah penurunan tegangan rata-rata akibat overlap (V). Untuk jembatan ideal dengan sumber sinusoidal, $V_{d0}=2V_m/\pi$. Dalam model yang digunakan, $L_c$ adalah induktansi total lintasan komutasi dan $I_d$ adalah arus beban hampir konstan. Sumber: Mohan et al. (2003), Bab 5; Rashid (2014), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua komutasi per satu periode sumber, luas tegangan selama setiap interval overlap memberi $\Delta V_\mu=V_m(1-\cos\mu)/\pi$. Dengan persamaan subbab C, bentuk ekuivalennya ialah $\Delta V_\mu=\omega L_c I_d/\pi$, sehingga $V_d\approx2V_m/\pi-\omega L_c I_d/\pi$. Hitung $V_{d0}$, tentukan $\mu$ atau gunakan bentuk ekuivalen untuk memperoleh $\Delta V_\mu$, lalu hitung $V_d$; hasil hanya berlaku dalam asumsi model arus hampir konstan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $V_m=100\,\text{V}$, $f=50\,\text{Hz}$, $L_c=1\,\text{mH}$, dan $I_d=6{,}3661977\,\text{A}$, diperoleh $\Delta V_\mu=2/\pi\approx0{,}6366\,\text{V}$ dan $V_{d0}=200/\pi\approx63{,}6620\,\text{V}$. Maka $V_d\approx198/\pi\approx63{,}0254\,\text{V}$. Latihan: gunakan parameter tersebut untuk menghitung penurunan tegangan jika $I_d=10\,\text{A}$.</p>
<h4>Batas Cakupan</h4>
<p>Hasil di atas tidak menghitung ripple factor atau bentuk pulsa pengisian pada kapasitor filter; hal tersebut bergantung pada kapasitas, beban, dan impedansi sumber. Pembahasan tetap terbatas pada penyearah dioda, bukan regulator switching yang dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menentukan durasi overlap, sedangkan subbab ini mengaitkannya dengan tegangan rata-rata. Subbab E menggunakan pengaruh tersebut dalam pemeriksaan desain penyearah dan pemilihan dioda.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan desain ialah mengurangkan penurunan overlap dari nilai tegangan ideal tanpa memeriksa apakah asumsi arus hampir konstan terpenuhi. Untuk beban kapasitor, menganggap arus dioda sama dengan arus beban setiap saat dapat menghasilkan estimasi yang keliru.</p>
</details>

<details>
<summary><h3>E. Implikasi Desain dan Pemeriksaan Penyearah</h3></summary>
<p><strong>Brief:</strong> Menggunakan model overlap sebagai pemeriksaan awal terhadap kondisi sumber, arus beban, dan batas komponen pada penyearah jembatan.</p>
<h4>Tujuan</h4>
<p>Melaksanakan pemeriksaan awal yang konsisten terhadap sudut overlap dan tegangan rata-rata sambil membedakan parameter operasi dari rating dioda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai induktansi sumber dan arus beban perlu dicatat bersama tegangan serta frekuensi sumber.</li>
<li>Perhitungan overlap memperkirakan penurunan tegangan, tetapi tidak menggantikan pemeriksaan arus dan tegangan puncak balik dioda.</li>
<li>Rating PIV dioda dan data lembar data komponen harus diperiksa untuk kondisi rangkaian yang sebenarnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PIV adalah tegangan puncak balik maksimum yang harus ditahan dioda dalam kondisi yang ditetapkan. $V_m$ menyatakan amplitudo sumber (V), $L_c$ induktansi total lintasan komutasi (H), $I_d$ arus beban (A), dan $\mu$ sudut overlap. Rating PIV tidak ditentukan oleh persamaan overlap saja; topologi, bentuk gelombang, dan keadaan operasi menentukan tegangan balik yang harus dinilai. Sumber: Mohan et al. (2003), Bab 5; Rashid (2014), Bab 3; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan prosedur berikut: (1) catat $V_m$, $f$, $L_c$, dan taksiran $I_d$; (2) hitung $\omega=2\pi f$ dan $\mu=\cos^{-1}(1-\omega L_c I_d/V_m)$; (3) periksa apakah asumsi arus hampir konstan sesuai dengan beban; (4) estimasikan penurunan rata-rata dengan $\Delta V_\mu=\omega L_c I_d/\pi$ hanya jika asumsi model terpenuhi; (5) periksa rating PIV, arus maju, dan batas termal dioda berdasarkan lembar data. Nilai PIV aktual tidak boleh disimpulkan dari persamaan sudut overlap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_m=100\,\text{V}$, $f=50\,\text{Hz}$, $L_c=1\,\text{mH}$, dan $I_d=6{,}3661977\,\text{A}$, hasil pemeriksaan model ialah $\mu\approx11{,}48^\circ$ dan $\Delta V_\mu\approx0{,}6366\,\text{V}$. Angka tersebut tidak menetapkan rating PIV; rating harus dibandingkan dengan tegangan balik rangkaian dan ketentuan lembar data komponen yang dipilih. Latihan: ulangi pemeriksaan untuk $L_c=2\,\text{mH}$ dengan parameter lain tetap, lalu nyatakan asumsi yang harus diverifikasi sebelum memakai hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membatasi pemeriksaan pada penyearah half-wave, full-wave, dan jembatan berbasis dioda PN daya, termasuk 1N4007 dan Schottky, serta aspek ripple factor, PIV, dan filter kapasitor sesuai cakupan buku. Analisis tidak meluas ke regulator switching; materi tersebut dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab A–D membangun model, urutan komutasi, sudut overlap, dan dampaknya pada tegangan keluaran. Pemeriksaan ini menghubungkan hasil Bab 17 dengan pemilihan dioda dan pembahasan filter kapasitor pada bab terkait dalam buku.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan hasil perhitungan penurunan tegangan dengan verifikasi rating PIV. Jangan memilih dioda hanya dari tegangan rata-rata keluaran tanpa memeriksa tegangan balik, arus maju, dan batas termalnya pada lembar data.</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Manajemen Termal, Heatsink, dan Proteksi Surge/Snubber Dioda Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perhitungan disipasi daya, jalur pembuangan panas, serta pembatasan tegangan transien pada dioda PN daya dan dioda Schottky dalam penyearah setengah gelombang, gelombang penuh, dan jembatan. Nilai batas komponen harus diperiksa terhadap lembar data untuk kondisi operasi yang dipakai; contoh hitung di bawah menyatakan asumsi secara eksplisit dan tidak menggantikan verifikasi tersebut.</p>

<details>
<summary><h3>A. Sumber Panas dan Disipasi Daya Dioda</h3></summary>
<p><strong>Brief:</strong> Menentukan perkiraan daya hilang dioda dari arus dan tegangan maju, lalu menghubungkannya dengan kenaikan suhu sambungan.</p>
<h4>Tujuan</h4>
<p>Menghitung disipasi daya rata-rata dioda dari bentuk gelombang arus dan memperkirakan suhu sambungan dengan asumsi termal yang dinyatakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Disipasi konduksi berdasarkan tegangan maju dan arus maju.</li>
<li>Pengaruh bentuk arus setengah gelombang, gelombang penuh, dan arus puncak kapasitor terhadap nilai rata-rata.</li>
<li>Pemisahan rugi konduksi dari rugi akibat transien dan kebocoran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_D$ adalah daya rata-rata dioda dalam watt (W); $v_D(t)$ adalah tegangan dioda dalam volt (V); $i_D(t)$ adalah arus dioda dalam ampere (A); $V_F$ adalah tegangan maju dalam volt (V); $I_{D,\mathrm{avg}}$ adalah arus maju rata-rata dalam ampere (A); $T_J$ adalah suhu sambungan dalam derajat Celsius (°C). Model pendekatan jatuh tegangan konstan menggunakan $P_D \approx V_F I_{D,\mathrm{avg}}$; untuk analisis lebih teliti, hitung rata-rata hasil kali sesaat $v_D(t)i_D(t)$. Sumber: Mohan, Undeland, dan Robbins (2003), Bab 27 dan 29; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $P_D=\frac{1}{T}\int_0^T v_D(t)i_D(t)\,dt$. Untuk pendekatan tegangan maju konstan, gunakan $P_D \approx V_F I_{D,\mathrm{avg}}$. Prosedur: tentukan bentuk arus dioda pada satu periode; hitung nilai rata-ratanya pada interval konduksi; pilih $V_F$ dari lembar data pada arus dan suhu yang sesuai; lalu hitung daya. Jika data arus berupa nilai RMS, jangan menggantikannya langsung dengan nilai rata-rata pada persamaan pendekatan tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk asumsi $V_F=0{,}90\ \mathrm{V}$ dan $I_{D,\mathrm{avg}}=1{,}00\ \mathrm{A}$, diperoleh $P_D \approx 0{,}90 \times 1{,}00=0{,}90\ \mathrm{W}$. Angka ini adalah hasil model tegangan maju konstan, bukan nilai jaminan bagi jenis dioda tertentu. Latihan: hitung perkiraan $P_D$ bila $V_F=0{,}85\ \mathrm{V}$ dan $I_{D,\mathrm{avg}}=0{,}60\ \mathrm{A}$; nyatakan asumsi model yang dipakai.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada rugi dioda penyearah dan kaitannya dengan suhu. Tidak membahas rugi semikonduktor pada regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar perhitungan suhu dan pemilihan jalur termal pada Subbab B, serta memakai bentuk arus penyearah dan filter kapasitor yang dibahas pada bab-bab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arus puncak sebagai arus rata-rata tanpa menghitung bentuk gelombang; mengabaikan bahwa arus pengisian kapasitor dapat memiliki puncak tinggi meskipun arus beban rata-rata kecil.</p>
</details>

<details>
<summary><h3>B. Jaringan Termal dan Pemilihan Heatsink</h3></summary>
<p><strong>Brief:</strong> Menggunakan model hambatan termal untuk menilai suhu sambungan dan menentukan kebutuhan heatsink.</p>
<h4>Tujuan</h4>
<p>Menentukan hambatan termal maksimum yang diizinkan dari sambungan ke lingkungan berdasarkan batas suhu desain dan disipasi daya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lintasan panas dari sambungan melalui kemasan dan antarmuka menuju heatsink serta udara sekitar.</li>
<li>Hambatan termal sambungan-ke-kemasan, kemasan-ke-heatsink, dan heatsink-ke-lingkungan.</li>
<li>Pengaruh pemasangan, luas permukaan, aliran udara, serta bahan antarmuka termal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_{\theta JA}$ adalah hambatan termal sambungan-ke-lingkungan; $R_{\theta JC}$ adalah hambatan termal sambungan-ke-kemasan; $R_{\theta CS}$ adalah hambatan termal kemasan-ke-heatsink; dan $R_{\theta SA}$ adalah hambatan termal heatsink-ke-lingkungan. Semuanya dinyatakan dalam °C/W. $T_A$ adalah suhu lingkungan dan $T_J$ suhu sambungan, keduanya dalam °C. Sumber: Mohan, Undeland, dan Robbins (2003), Bab 27; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk jalur termal seri, gunakan $T_J \approx T_A + P_D(R_{\theta JC}+R_{\theta CS}+R_{\theta SA})$. Tanpa heatsink terpisah, gunakan hambatan termal sambungan-ke-lingkungan yang sesuai dengan kondisi pemasangan. Prosedur: tetapkan suhu lingkungan dan batas suhu sambungan desain; hitung hambatan termal total maksimum $R_{\theta,\mathrm{total,max}}=(T_{J,\mathrm{desain}}-T_A)/P_D$; kurangi hambatan termal kemasan dan antarmuka untuk memperoleh batas $R_{\theta SA}$; lalu verifikasi pemasangan dan ventilasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan asumsi $T_A=40\ ^\circ\mathrm{C}$, $T_{J,\mathrm{desain}}=125\ ^\circ\mathrm{C}$, dan $P_D=0{,}90\ \mathrm{W}$, batas hambatan termal total adalah $(125-40)/0{,}90=94{,}44\ ^\circ\mathrm{C/W}$. Nilai tersebut merupakan batas total sambungan-ke-lingkungan, bukan spesifikasi heatsink saja. Latihan: untuk asumsi $T_A=50\ ^\circ\mathrm{C}$, $T_{J,\mathrm{desain}}=120\ ^\circ\mathrm{C}$, dan $P_D=1{,}4\ \mathrm{W}$, tentukan batas hambatan termal total.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini memakai model termal tunak dan tidak menggantikan pemeriksaan batas arus atau suhu lembar data. Tidak membahas manajemen termal sakelar pada regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan hasil disipasi daya Subbab A dan menjadi dasar penilaian kondisi operasi penyearah pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan kebutuhan hambatan termal total dengan nilai heatsink tanpa mengurangi hambatan kemasan dan antarmuka; memakai nilai hambatan termal lembar data yang diukur pada kondisi pemasangan berbeda.</p>
</details>

<details>
<summary><h3>C. Beban Termal pada Penyearah dan Filter Kapasitor</h3></summary>
<p><strong>Brief:</strong> Menilai bagaimana topologi penyearah dan arus pengisian kapasitor memengaruhi pemanasan dioda.</p>
<h4>Tujuan</h4>
<p>Menghitung perkiraan disipasi konduksi setiap dioda dalam penyearah dengan memperhitungkan jumlah lintasan dioda dan arusnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jumlah dioda yang menghantarkan pada penyearah setengah gelombang, gelombang penuh, dan jembatan.</li>
<li>Perbedaan arus beban rata-rata, arus dioda rata-rata, arus RMS, dan arus puncak.</li>
<li>Pengaruh kapasitor filter terhadap sudut konduksi dan puncak arus pengisian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{F,\mathrm{path}}$ adalah jumlah jatuh tegangan maju dalam lintasan konduksi, dalam V; $I_{D,\mathrm{avg}}$ adalah arus rata-rata per dioda, dalam A; $P_{\mathrm{path}}$ adalah perkiraan daya pada lintasan dioda, dalam W; $C$ adalah kapasitansi filter, dalam farad (F). Sumber: Mohan, Undeland, dan Robbins (2003), Bab 27 dan 29; Hart (2011), Power Electronics; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan jatuh tegangan konstan, $P_{\mathrm{path}} \approx V_{F,\mathrm{path}}I_{\mathrm{path,avg}}$. Pada jembatan, dua dioda berada dalam lintasan konduksi pada satu waktu, sehingga $V_{F,\mathrm{path}} \approx 2V_F$ untuk dioda sejenis. Prosedur: tentukan lintasan konduksi; tentukan arus rata-rata masing-masing dioda dari bentuk gelombang; hitung disipasi; kemudian periksa arus puncak dan RMS terhadap lembar data. Dengan filter kapasitor, jangan menganggap arus dioda sama dengan arus beban pada setiap saat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk jembatan dengan asumsi $V_F=0{,}90\ \mathrm{V}$ per dioda dan arus rata-rata lintasan $I_{\mathrm{path,avg}}=0{,}50\ \mathrm{A}$, perkiraan disipasi gabungan dua dioda yang sedang menghantar ialah $(2 \times 0{,}90)\times0{,}50=0{,}90\ \mathrm{W}$. Pembagian daya per dioda memerlukan arus rata-rata masing-masing dioda sepanjang satu periode; nilai tersebut tidak otomatis sama dengan daya gabungan. Latihan: hitung perkiraan daya lintasan jika $V_F=0{,}80\ \mathrm{V}$ dan arus rata-ratanya $0{,}75\ \mathrm{A}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada dioda penyearah dan filter kapasitor. Tidak membahas pengendalian arus atau tahapan konversi pada regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan model daya Subbab A dan hambatan termal Subbab B; hasilnya menjadi masukan untuk pemeriksaan transien pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dua dioda jembatan selalu membagi daya sama tanpa meninjau interval konduksi; memilih dioda hanya dari arus beban rata-rata dan mengabaikan arus pengisian kapasitor.</p>
</details>

<details>
<summary><h3>D. Lonjakan Tegangan, PIV, dan Pemilihan Dioda</h3></summary>
<p><strong>Brief:</strong> Menghubungkan tegangan balik puncak dengan tegangan transien dan batas tegangan balik dioda.</p>
<h4>Tujuan</h4>
<p>Memeriksa kecukupan rating tegangan balik dioda terhadap tegangan rangkaian, PIV topologi, dan transien yang diperkirakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan tegangan balik kerja, PIV, dan tegangan transien sesaat.</li>
<li>Pengaruh induktansi kabel dan transformator terhadap lonjakan ketika arus berubah.</li>
<li>Pemilihan margin tegangan dengan mempertimbangkan rating lembar data dan kondisi rangkaian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{RRM}}$ adalah tegangan balik berulang maksimum menurut lembar data, dalam V; $V_{\mathrm{PIV}}$ adalah tegangan balik puncak yang dialami dioda pada topologi tertentu, dalam V; $V_{\mathrm{surge}}$ adalah perkiraan tambahan transien, dalam V; $L$ adalah induktansi parasit, dalam henry (H); $di/dt$ adalah laju perubahan arus, dalam A/s. Sumber: Mohan, Undeland, dan Robbins (2003), Bab 27 dan 29; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan tegangan induktif transien ialah $V_L=L\,di/dt$. Untuk pemeriksaan awal, bandingkan tegangan balik puncak hasil analisis rangkaian, termasuk transien yang relevan, dengan rating tegangan balik yang sesuai pada lembar data. Prosedur: tentukan PIV dari topologi dan kondisi masukan maksimum; identifikasi sumber induktansi dan perubahan arus; estimasi transien bila parameter tersedia; kemudian verifikasi bahwa tegangan puncak tidak melampaui rating komponen. Jangan memakai rumus PIV satu topologi untuk topologi lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan asumsi induktansi parasit $L=2{,}0\ \mathrm{\mu H}$ dan laju perubahan arus $di/dt=0{,}50\ \mathrm{A/\mu s}$, diperoleh $V_L=(2{,}0\times10^{-6})(0{,}50\times10^6)=1{,}0\ \mathrm{V}$. Ini hanya estimasi komponen induktif; tegangan balik total tetap bergantung pada rangkaian. Latihan: hitung $V_L$ untuk $L=3{,}0\ \mathrm{\mu H}$ dan $di/dt=0{,}20\ \mathrm{A/\mu s}$, lalu sebutkan data tambahan yang diperlukan untuk memeriksa rating dioda.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup PIV dan transien pada penyearah. Tidak membahas koordinasi proteksi sistem tenaga atau regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Memakai topologi dan PIV yang telah dipelajari pada bab penyearah; menjadi dasar pemilihan jaringan pembatas transien pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan PIV dengan tegangan masukan RMS; mengabaikan tegangan tambahan akibat induktansi parasit dan memakai rating tegangan tanpa memeriksa kondisi pengukuran pada lembar data.</p>
</details>

<details>
<summary><h3>E. Peredam RC, Pembatas Transien, dan Verifikasi</h3></summary>
<p><strong>Brief:</strong> Menilai penggunaan peredam RC atau pembatas tegangan untuk mengurangi tegangan transien pada dioda penyearah.</p>
<h4>Tujuan</h4>
<p>Memilih parameter awal peredam RC dari frekuensi karakteristik transien dan memeriksa tegangan serta energi komponen terhadap batas lembar data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peredam RC untuk mengurangi osilasi akibat induktansi dan kapasitansi parasit.</li>
<li>Pembatas tegangan sebagai pilihan proteksi yang harus sesuai dengan polaritas dan energi transien.</li>
<li>Pengaruh penempatan komponen, toleransi, dan pengukuran tegangan pada titik dioda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R$ adalah resistansi dalam ohm (Ω); $C_S$ adalah kapasitansi peredam dalam farad (F); $\tau=RC_S$ adalah konstanta waktu dalam sekon (s); $E_C$ adalah energi tersimpan pada kapasitor dalam joule (J); $V_C$ adalah tegangan kapasitor dalam V. Sumber: Mohan, Undeland, dan Robbins (2003), Bab 27 dan 29; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk peredam RC seri, $\tau=RC_S$ dan energi pada kapasitor ialah $E_C=\frac{1}{2}C_SV_C^2$. Penentuan nilai awal harus memakai data atau pengukuran transien: identifikasi osilasi; estimasi frekuensi dan impedansi rangkaian; pilih nilai awal $R$ dan $C_S$; lalu ukur tegangan puncak dan pemanasan resistor pada kondisi operasi terburuk. Peredam tidak otomatis membatasi tegangan di bawah rating dioda; verifikasi hasil ukur terhadap PIV dan rating komponen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk asumsi $R=100\ \Omega$ dan $C_S=10\ \mathrm{nF}$, konstanta waktu ialah $100\times10=1000\ \mathrm{ns}=1{,}0\ \mathrm{\mu s}$. Jika kapasitor mencapai $100\ \mathrm{V}$, energi tersimpannya ialah $\frac{1}{2}(10\times10^{-9})(100)^2=50\ \mathrm{\mu J}$. Perhitungan ini tidak membuktikan bahwa nilai peredam tersebut cocok untuk rangkaian tertentu. Latihan: untuk $R=220\ \Omega$ dan $C_S=4{,}7\ \mathrm{nF}$, hitung $\tau$; kemudian hitung energi pada tegangan kapasitor $80\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada peredam transien bagi dioda penyearah. Tidak membahas peredam sakelar atau desain regulator switching di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pemeriksaan transien Subbab D dan melengkapi penilaian termal serta listrik pada Subbab A sampai C.</p>
<h4>Kesalahan umum</h4>
<p>Memilih nilai peredam tanpa pengukuran atau model parasit yang memadai; mengabaikan daya rata-rata dan tegangan pulsa pada resistor serta rating tegangan kapasitor.</p>
</details>

</details>

<details>
<summary><h2>Bab 19: Pengukuran dan Verifikasi Laboratorium Rectifier dan Dioda Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun prosedur pengukuran untuk memeriksa karakteristik dioda daya, bentuk gelombang rectifier, tegangan riak, dan komponen harmonik arus. Pengukuran dibatasi pada rangkaian dioda PN daya, Schottky, penyearah setengah gelombang, gelombang penuh, jembatan, serta filter kapasitor; rangkaian regulator switching tidak dibahas.</p>

<details>
<summary><h3>A. Persiapan Pengukuran dan Pemeriksaan Bentuk Gelombang</h3></summary>
<p><strong>Brief:</strong> Menetapkan prosedur pengukuran yang dapat diulang, memilih alat ukur sesuai besaran, dan membandingkan hasil pengukuran dengan nilai hitung ideal.</p>
<h4>Tujuan</h4>
<p>Mengukur nilai puncak, nilai rata-rata, dan nilai efektif keluaran penyearah setengah gelombang, lalu menghitung faktor riaknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan osiloskop untuk melihat bentuk gelombang dan nilai puncak.</li>
<li>Penggunaan multimeter untuk mengukur tegangan searah dan tegangan efektif sesuai kemampuan alat.</li>
<li>Pencatatan tegangan masukan, frekuensi, beban, dan kondisi pengukuran agar hasil dapat dibandingkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ adalah tegangan puncak masukan dalam volt (V), $V_{\mathrm{DC}}$ adalah nilai rata-rata keluaran dalam volt (V), $V_{\mathrm{RMS}}$ adalah nilai efektif dalam volt (V), dan $r$ adalah faktor riak tanpa satuan. Untuk penyearah setengah gelombang ideal dengan masukan sinusoidal, $V_{\mathrm{DC}}=V_m/\pi$ dan $V_{\mathrm{RMS}}=V_m/2$. Sumber: Hart (2011), Bab 3; Rashid (2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung faktor riak dengan $r=\sqrt{(V_{\mathrm{RMS}}/V_{\mathrm{DC}})^2-1}$. Ukur tegangan masukan dan bentuk gelombang keluaran pada beban resistif; catat $V_m$, $V_{\mathrm{DC}}$, dan $V_{\mathrm{RMS}}$; kemudian hitung $r$ dari nilai terukur. Untuk pengukuran rangkaian yang terhubung ke jaringan listrik, gunakan isolasi dan probe dengan kategori tegangan yang sesuai; jangan menghubungkan klip pembumian osiloskop ke titik bertegangan jaringan tanpa isolasi yang tepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Masukan $12\ \mathrm{V_{RMS}}$ menghasilkan $V_m=12\sqrt{2}=16{,}97\ \mathrm{V}$. Untuk penyearah setengah gelombang ideal, $V_{\mathrm{DC}}=16{,}97/\pi=5{,}40\ \mathrm{V}$ dan $V_{\mathrm{RMS}}=16{,}97/2=8{,}49\ \mathrm{V}$; maka $r=\sqrt{(8{,}49/5{,}40)^2-1}=1{,}211$. Latihan: ulangi perhitungan untuk masukan $9\ \mathrm{V_{RMS}}$ dan bandingkan faktor riaknya dengan nilai pada contoh.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini mencakup pengukuran tegangan pada rangkaian penyearah dioda dan beban resistif. Pengukuran kendali atau keluaran regulator switching berada di luar cakupan bab ini dan dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menjadi dasar pengukuran dioda pada Subbab B dan pengujian tegangan puncak terbalik pada Subbab C; hasilnya juga digunakan saat mengukur riak pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pembacaan multimeter pada bentuk gelombang berdenyut selalu sama dengan nilai efektif sebenarnya; mengabaikan batas lebar pita atau jenis pengukuran alat.</p>
</details>

<details>
<summary><h3>B. Verifikasi Karakteristik Dioda Daya</h3></summary>
<p><strong>Brief:</strong> Memeriksa arah hantar, jatuh tegangan maju, dan kondisi kebocoran balik dioda tanpa melampaui batas lembar data.</p>
<h4>Tujuan</h4>
<p>Mengukur jatuh tegangan maju dioda pada arus uji yang ditentukan dan memastikan arah pemasangan serta kondisi hantar-baliknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan anoda, katoda, dan orientasi dioda sebelum pemberian daya.</li>
<li>Pengukuran tegangan maju dengan sumber tegangan rendah dan resistor pembatas arus.</li>
<li>Pembandingan nilai ukur dengan kurva atau batas lembar data, bukan dengan satu nilai tegangan universal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_F$ adalah tegangan maju dioda dalam volt (V), $I_F$ adalah arus maju dalam ampere (A), dan $V_R$ adalah tegangan balik dalam volt (V). Nilai $V_F$ bergantung pada arus, suhu, dan jenis dioda. Sumber: onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet; Vishay General Semiconductor, 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan resistor seri $R$, arus uji diperkirakan dari $I_F=(V_S-V_F)/R$. Mulai dari sumber tegangan rendah; pasang resistor pembatas arus; ukur $V_F$ langsung pada terminal dioda dan ukur arus seri; lalu bandingkan dengan kondisi uji pada lembar data. Untuk uji balik, gunakan tegangan terbatas di bawah tegangan balik berulang maksimum yang tercantum pada lembar data, serta resistor pembatas arus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sumber $12\ \mathrm{V}$ searah, resistor $1{,}0\ \mathrm{k\Omega}$, dan nilai pendekatan $V_F=0{,}7\ \mathrm{V}$ untuk dioda silikon, arus perkiraan adalah $(12-0{,}7)/1000=0{,}0113\ \mathrm{A}$ atau $11{,}3\ \mathrm{mA}$. Nilai tersebut merupakan perkiraan rangkaian, bukan spesifikasi $V_F$ universal. Latihan: tentukan nilai resistor minimum untuk membatasi arus hingga $10\ \mathrm{mA}$ dari sumber $5\ \mathrm{V}$ dengan asumsi $V_F=0{,}7\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Verifikasi dibatasi pada dioda PN daya seperti 1N4007 dan dioda Schottky seri 1N5817–1N5819. Pengujian rangkaian regulator switching berada di luar cakupan dan dibahas di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Pengukuran pada bagian ini mendukung pemilihan komponen untuk rangkaian Subbab C dan membantu menjelaskan perbedaan tegangan keluaran terukur dengan nilai ideal pada Subbab A.</p>
<h4>Kesalahan umum</h4>
<p>Menguji dioda tanpa resistor pembatas arus dapat merusak komponen; membandingkan nilai ukur dengan satu angka $V_F$ tanpa memperhatikan arus dan suhu uji.</p>
</details>

<details>
<summary><h3>C. Verifikasi Penyearah Setengah Gelombang, Gelombang Penuh, dan Jembatan</h3></summary>
<p><strong>Brief:</strong> Memeriksa bentuk gelombang dan tegangan keluaran topologi penyearah serta memastikan tegangan puncak terbalik dioda tidak melampaui rating-nya.</p>
<h4>Tujuan</h4>
<p>Mengukur tegangan keluaran dan membandingkan tegangan puncak terbalik maksimum dioda dengan PIV yang diperkirakan dari topologi rangkaian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan bentuk gelombang keluaran setengah gelombang, gelombang penuh bertitik tengah, dan jembatan.</li>
<li>Pengaruh jatuh tegangan maju dioda terhadap puncak keluaran.</li>
<li>Pemeriksaan PIV terhadap rating tegangan balik berulang maksimum dioda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>PIV adalah tegangan puncak terbalik yang dialami dioda dalam volt (V), $V_m$ adalah puncak tegangan sekunder dalam volt (V), dan $V_{\mathrm{RRM}}$ adalah rating tegangan balik berulang maksimum dioda dalam volt (V). Untuk penyearah jembatan ideal, PIV tiap dioda mendekati $V_m$; untuk penyearah gelombang penuh bertitik tengah, PIV tiap dioda mendekati $2V_m$ berdasarkan tegangan puncak setiap setengah lilitan. Sumber: Hart (2011), Bab 3; onsemi, 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk masukan sinusoidal, hitung $V_m=\sqrt{2}V_{\mathrm{RMS}}$. Tentukan PIV sesuai topologi; verifikasi bahwa PIV berada di bawah $V_{\mathrm{RRM}}$ dengan margin rancangan yang sesuai; lalu ukur bentuk gelombang keluaran tanpa filter dan bandingkan puncak terukur dengan nilai hitung, dengan memperhitungkan jalur satu dioda pada setengah gelombang atau dua dioda pada jembatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sekunder jembatan sebesar $12\ \mathrm{V_{RMS}}$ memiliki $V_m=12\sqrt{2}=16{,}97\ \mathrm{V}$. PIV ideal tiap dioda jembatan mendekati $16{,}97\ \mathrm{V}$; jika dua dioda silikon masing-masing memiliki pendekatan jatuh maju $0{,}7\ \mathrm{V}$, puncak keluaran berbeban ringan diperkirakan $16{,}97-1{,}4=15{,}57\ \mathrm{V}$. Latihan: hitung PIV tiap dioda untuk rangkaian gelombang penuh bertitik tengah dengan tegangan $12\ \mathrm{V_{RMS}}$ pada tiap setengah lilitan.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini hanya membahas tiga topologi penyearah dioda yang disebutkan dan pemilihan rating PIV. Konverter dengan sakelar terkendali serta regulator switching tidak dibahas dan berada di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Hasil pemeriksaan dioda pada Subbab B diterapkan pada pengujian topologi ini; keluaran jembatan yang telah diverifikasi menjadi masukan pengujian filter kapasitor pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus PIV jembatan untuk rangkaian bertitik tengah; memilih rating dioda hanya berdasarkan tegangan rata-rata keluaran tanpa memeriksa tegangan balik puncak.</p>
</details>

<details>
<summary><h3>D. Pengukuran Riak dan Verifikasi Filter Kapasitor</h3></summary>
<p><strong>Brief:</strong> Mengukur tegangan riak keluaran penyearah dengan filter kapasitor dan membandingkan hasilnya dengan pendekatan hitung yang sesuai.</p>
<h4>Tujuan</h4>
<p>Mengukur riak puncak-ke-puncak pada keluaran berfilter dan menghitung faktor riak dari nilai efektif komponen riak dan nilai rata-rata keluaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Frekuensi riak setengah gelombang sama dengan frekuensi masukan, sedangkan frekuensi riak gelombang penuh dua kali frekuensi masukan.</li>
<li>Pengaruh arus beban dan kapasitansi terhadap besar riak.</li>
<li>Pengukuran riak menggunakan osiloskop dengan kopling dan rentang tegangan yang tepat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{r(pp)}$ adalah tegangan riak puncak-ke-puncak dalam volt (V), $I_L$ adalah arus beban dalam ampere (A), $C$ adalah kapasitansi dalam farad (F), dan $f_r$ adalah frekuensi riak dalam hertz (Hz). Untuk riak kecil dengan arus beban hampir tetap, pendekatan $V_{r(pp)}\approx I_L/(f_rC)$ dapat digunakan. Sumber: Hart (2011), Bab 3; Rashid (2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $f_r=f$ untuk setengah gelombang dan $f_r=2f$ untuk gelombang penuh; perkirakan riak dengan $V_{r(pp)}\approx I_L/(f_rC)$. Pasang kapasitor dengan polaritas benar dan rating tegangan yang memadai; ukur keluaran pada beban; gunakan osiloskop untuk membaca selisih puncak dan lembah; kemudian hitung faktor riak $r=V_{r(\mathrm{RMS})}/V_{\mathrm{DC}}$. Pendekatan segitiga memberi $V_{r(\mathrm{RMS})}\approx V_{r(pp)}/(2\sqrt{3})$ hanya bila riak mendekati bentuk gigi gergaji atau segitiga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk jembatan pada masukan $50\ \mathrm{Hz}$, beban $I_L=0{,}10\ \mathrm{A}$, dan kapasitor $C=1000\ \mathrm{\mu F}=0{,}001\ \mathrm{F}$, frekuensi riak adalah $100\ \mathrm{Hz}$. Maka $V_{r(pp)}\approx0{,}10/(100\times0{,}001)=1{,}0\ \mathrm{V}$. Latihan: hitung perkiraan riak untuk beban $50\ \mathrm{mA}$, kapasitor $470\ \mathrm{\mu F}$, dan penyearah gelombang penuh pada masukan $60\ \mathrm{Hz}$.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini mencakup filter kapasitor pasif pada keluaran penyearah. Rangkaian regulasi tegangan, termasuk regulator switching, tidak dibahas dan menjadi cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menetapkan topologi dan frekuensi riak; hasil pengukuran bagian ini menjadi masukan bagi pemeriksaan kandungan harmonik arus pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi masukan sebagai frekuensi riak untuk penyearah gelombang penuh; menerapkan pendekatan riak kecil ketika kapasitor terlalu kecil atau beban berubah besar.</p>
</details>

<details>
<summary><h3>E. Pemeriksaan Arus Masukan dan Komponen Harmonik</h3></summary>
<p><strong>Brief:</strong> Mengukur bentuk gelombang arus masukan penyearah dan menghitung komponen harmonik sebagai pemeriksaan laboratorium, tanpa menyamakan satu hasil ukur dengan sertifikasi kepatuhan.</p>
<h4>Tujuan</h4>
<p>Merekam arus masukan periodik, mengidentifikasi komponen harmonik, dan menghitung distorsi harmonik total dari data pengukuran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengukuran arus masukan dengan sensor arus atau penganalisis daya yang sesuai.</li>
<li>Penguraian komponen fundamental dan harmonik menggunakan alat analisis yang memiliki rentang frekuensi memadai.</li>
<li>Pemahaman bahwa penilaian menurut IEC 61000-3-2 bergantung pada ruang lingkup, kelas peralatan, kondisi uji, dan batas yang berlaku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_1$ adalah nilai efektif komponen fundamental arus dalam ampere (A), $I_h$ adalah nilai efektif harmonik orde ke-$h$ dalam ampere (A), dan THD<sub>I</sub> adalah distorsi harmonik total arus dalam persen (%). Untuk komponen harmonik yang dihitung, $\mathrm{THD}_I=100\%\times\sqrt{\sum_{h=2}^{n}I_h^2}/I_1$. Sumber: IEC 61000-3-2 (2018), Electromagnetic compatibility (EMC) — Part 3-2: Limits for harmonic current emissions; Hart (2011), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur arus pada kondisi masukan dan beban yang stabil; rekam bentuk gelombang selama jumlah siklus yang memadai; ambil nilai efektif fundamental dan harmonik; lalu hitung THD<sub>I</sub> menggunakan rumus di atas. Untuk menilai kesesuaian terhadap IEC 61000-3-2, tentukan terlebih dahulu apakah peralatan dan kondisi uji termasuk dalam ruang lingkup standar, kelas peralatan yang sesuai, serta batas harmonik yang berlaku; THD saja tidak membuktikan kepatuhan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $I_1=0{,}20\ \mathrm{A}$, $I_2=0{,}020\ \mathrm{A}$, dan $I_3=0{,}010\ \mathrm{A}$, maka $\mathrm{THD}_I=100\%\times\sqrt{0{,}020^2+0{,}010^2}/0{,}20=11{,}18\%$. Latihan: hitung THD<sub>I</sub> jika $I_1=0{,}50\ \mathrm{A}$, $I_3=0{,}025\ \mathrm{A}$, dan $I_5=0{,}015\ \mathrm{A}$, dengan harmonik lain diabaikan.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan dibatasi pada karakterisasi arus masukan penyearah dan pengenalan metode penghitungan harmonik. Penilaian kepatuhan formal memerlukan penerapan seluruh ketentuan IEC 61000-3-2 yang relevan; regulator switching tidak dibahas dan berada di Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Pengukuran ini melengkapi pemeriksaan keluaran pada Subbab A–D dengan pengamatan sisi masukan. Hasilnya dapat digunakan untuk meninjau pengaruh topologi penyearah dan filter kapasitor yang telah diuji sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan peralatan patuh terhadap IEC 61000-3-2 hanya dari satu nilai THD; mengabaikan kelas peralatan, kondisi uji, akurasi sensor, atau harmonik yang tidak tercakup dalam rentang analisis.</p>
</details>

</details>

<h2>Daftar Pustaka Utama</h2>

<ul>
<li>Rashid, M. H. (2014). Power Electronics: Devices, Circuits, and Applications (4th ed.). Pearson. ISBN 978-0-13-312590-0.</li>
<li>Hart, D. W. (2011). Power Electronics. McGraw-Hill. ISBN 978-0-07-338067-4.</li>
<li>Mohan, N., Undeland, T. M., & Robbins, W. P. (2003). Power Electronics: Converters, Applications, and Design (3rd ed.). John Wiley & Sons. ISBN 978-0-471-22693-2.</li>
<li>Erickson, R. W., & Maksimović, D. (2020). Fundamentals of Power Electronics (3rd ed.). Springer. ISBN 978-3-030-43879-1.</li>
<li>Bimbhra, P. S. (2012). Power Electronics (5th ed.). Khanna Publishers. ISBN 978-81-7409-279-3.</li>
<li>onsemi. 1N4001–1N4007 General Purpose Plastic Rectifier Datasheet (1N4001-D.PDF).</li>
<li>Vishay General Semiconductor. 1N5817–1N5819 Schottky Barrier Plastic Rectifier Datasheet.</li>
<li>IEC 61000-3-2 (2018). Electromagnetic compatibility (EMC) — Part 3-2: Limits for harmonic current emissions.</li>
</ul>
