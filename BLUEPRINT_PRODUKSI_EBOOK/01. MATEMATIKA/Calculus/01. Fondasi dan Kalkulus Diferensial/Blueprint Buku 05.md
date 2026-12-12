<h1>Aplikasi Turunan dalam Optimasi: Ekstrem, Kendala, dan Metode Numerik</h1>
<p><strong>Catatan:</strong> Batas: seluruh buku bekerja pada optimasi fungsi satu peubah beserta pratinjau terbatas untuk kendala dan dua peubah; analisis kualitatif grafik menjadi milik Buku 06, diferensiasi implisit dan fungsi invers menjadi milik Buku 07, aproksimasi serta teorema nilai rata-rata menjadi milik Buku 08, dan pemilik sebenarnya pengali Lagrange, Hessian, serta metode gradien adalah Aljabar Linear Buku 18 dan Ilmu Komputer Buku 33 yang disebut pada bab terkait.</p>
<h2>Daftar Bab Buku 05</h2>
<p><strong>Batas Cakupan:</strong> Buku “Aplikasi Turunan dalam Optimasi” menguraikan 20 bab berikut: Bab 1 Konsep Dasar Optimasi dan Ekstremum; Bab 2 Titik Kritis dan Uji Turunan Pertama; Bab 3 Uji Turunan Kedua dan Kekonkavan; Bab 4 Optimasi pada Interval Tertutup; Bab 5 Optimasi Fungsi Rasional; Bab 6 Optimasi Fungsi Trigonometri; Bab 7 Aplikasi Optimasi dalam Geometri: Luas dan Volume; Bab 8 Aplikasi Optimasi dalam Geometri: Jarak dan Lintasan; Bab 9 Aplikasi Optimasi dalam Ekonomi: Keuntungan dan Biaya; Bab 10 Aplikasi Optimasi dalam Ekonomi: Elastisitas dan Pendapatan; Bab 11 Aplikasi Optimasi dalam Fisika: Waktu dan Lintasan; Bab 12 Aplikasi Optimasi dalam Fisika: Daya dan Efisiensi; Bab 13 Aplikasi Optimasi dalam Teknik dan Desain; Bab 14 Optimasi dengan Kendala Satu Variabel (Substitusi); Bab 15 Optimasi dengan Kendala (Pengali Lagrange); Bab 16 Pengantar Optimasi Multivariabel; Bab 17 Optimasi Numerik: Metode Newton dan Sekan; Bab 18 Optimasi Numerik: Metode Gradien; Bab 19 Kasus Batas dan Analisis Sensitivitas; Bab 20 Verifikasi, Kesalahan Umum, dan Studi Kasus Terpadu. Kedua puluh bab itu seluruhnya menjadi cakupan buku ini. Buku-buku lain dalam rumpun 01. Fondasi dan Kalkulus Diferensial — Buku 04 Turunan dan Aturan Diferensiasi, Buku 06 Analisis Kualitatif Fungsi, Buku 07 Diferensiasi Implisit dan Fungsi Invers, Buku 08 Aproksimasi Linear dan Teorema Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 01 sampai Buku 03 pada rumpun yang sama memuat prasyarat yang dipakai, yaitu fungsi dan geometri analitik, transformasi grafik, serta limit dan kekontinuan.</p>
<details>
<summary><h2>Bab 1: Konsep Dasar Optimasi dan Ekstremum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan kosakata optimasi yang dipakai sepanjang buku, yaitu pembedaan maksimum dan minimum, pembedaan nilai ekstrem lokal dari global, serta syarat keberadaan nilai ekstrem pada fungsi kontinu di interval tertutup, sehingga pembaca mengenali jenis masalah yang dihadapinya sebelum memilih alat. Pembuktian formal teorema nilai ekstrem tidak dikerjakan di sini karena menjadi milik Buku 03 Bab 16.</p>
<details>
<summary><h3>A. Masalah optimasi sebagai pencarian nilai terbaik</h3></summary>
<p><strong>Catatan:</strong> Fokus: merumuskan masalah nyata sebagai pertanyaan optimasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merumuskan masalah nyata dengan sasaran, peubah keputusan, dan wilayah nilainya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Optimasi memilih sasaran maksimum atau minimum</li>
<li>Peubah keputusan dan selang nilainya dirumuskan</li>
<li>Kata terbesar atau termurah berarti maksimum atau minimum</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Optimasi memilih peubah keputusan dalam daerah layak D agar fungsi sasaran f(x) mencapai nilai terbaik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan besaran optimasi dan satuannya; pilih peubah keputusan dan batas; susun f(x) dari hubungan, hanya memuat peubah itu. Contoh luas pagar persegi panjang, keliling 40 meter: L(x) = x(20 − x), 0 ≤ x ≤ 20.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sebuah kawat 40 cm dibentuk persegi panjang, luasnya ditulis L(x) = x(20 − x) cm² untuk lebar x cm dengan 0 ≤ x ≤ 20, sehingga masalahnya menjadi mencari x yang membuat L terbesar. Latihan: sebuah kotak tanpa tutup bervolume 500 cm³ beralas persegi bersisi s cm; tuliskan luas bahan sebagai fungsi s, yaitu A(s) = s² + 2000/s, dan sebutkan batas s &gt; 0.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada fungsi sasaran dan daerah layak; pencarian dibahas di Subbab B–E, penggabungan kendala di Bab 14 buku ini.</p>
<h4>Keterkaitan</h4>
<p>Pintu masuk buku; turunan di Buku 04 Bab 3, selang daerah layak di Buku 01 Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 langkah penyusunan masalah optimasi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Mendiferensiasikan fungsi dua peubah terhadap satu peubah sebelum memakai hubungan antar-peubah.</p>
</details>
<details>
<summary><h3>B. Maksimum dan minimum lokal serta global</h3></summary>
<p><strong>Catatan:</strong> Fokus: membedakan ekstrem lokal dan global pada grafik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan ekstrem lokal dan global serta menyebut nilai dan titik capainya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ekstrem lokal dibandingkan dengan nilai di sekitar</li>
<li>Ekstrem global dibandingkan dengan seluruh domain</li>
<li>Nilai ekstrem ialah hasil; titik ekstrem ialah masukannya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Maksimum lokal: f(c) ≥ f(x) di selang terbuka sekitar c; global: di seluruh domain. c titik maksimum; f(c) nilainya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tandai puncak/lembah; cek tetangga (lokal), lalu seluruh kurva (global): f(x) = x³ − 3x, −2 ≤ x ≤ 3; maks lokal f(−1) = 2, min lokal f(1) = −2, maks global f(3) = 18, min global f(1) = −2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada f(x) = x² dengan domain semua bilangan real, f(0) = 0 adalah minimum global sekaligus minimum lokal, dan fungsi itu tidak punya maksimum karena nilainya membesar tanpa batas. Latihan: untuk f(x) = x³ − 3x pada −2 ≤ x ≤ 3, sebutkan maksimum lokal, minimum lokal, maksimum global, dan minimum global beserta nilainya.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada pembacaan grafik; aljabar di Bab 2 dan 3 buku ini, ujung selang tak berhingga di Buku 06 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Kosakata dipakai hingga Bab 20; grafik domain dan range di Buku 02 Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1 definisi maksimum dan minimum lokal serta global. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut titik ekstrem, bukan nilainya; misalnya menjawab “maksimumnya x = 2” untuk nilai maksimum f(2) = 5.</p>
</details>
<details>
<summary><h3>C. Titik kritis sebagai calon ekstremum</h3></summary>
<p><strong>Catatan:</strong> Fokus: mendaftar titik kritis dengan menyelesaikan f′(x) = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencari titik kritis dari f′(x) = 0 dan titik tanpa turunan sebagai calon ekstrem interior.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik kritis interior: f′(x) = 0 atau tak ada</li>
<li>Selesaikan f′(x) = 0 pada polinomial sederhana</li>
<li>Sudut nilai mutlak dan ujung domain akar dapat kritis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>c titik kritis bila dalam domain f dan f′(c) = 0 atau f′(c) tidak ada. Ekstrem lokal interior selalu kritis; titik kritis belum tentu ekstrem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan f dan faktorkan f′; cari akar real f′(x) = 0 serta titik f′ tidak ada (penyebut/batas domain). Contoh f(x) = x³ − 3x: f′(x) = 3x² − 3 = 3(x − 1)(x + 1), titik kritis x = −1 dan x = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = |x − 2| mempunyai titik kritis x = 2 karena turunannya tidak ada di sana, dan titik itu memang minimum global. Latihan: daftarkan seluruh titik kritis f(x) = x³ − 3x² + 1, yang memberikan f′(x) = 3x(x − 2) sehingga titik kritisnya x = 0 dan x = 2.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada daftar calon; uji turunan pertama di Bab 2, kedua di Bab 3, titik tak terturunkan di Buku 04 Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Bahan Bab 2–4; titik tanpa turunan merujuk Buku 04 Bab 12 tentang titik balik tajam. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1 definisi bilangan kritis. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mencari f′(x) = 0 dan melewatkan titik tempat f′ tidak ada, seperti titik sudut nilai mutlak.</p>
</details>
<details>
<summary><h3>D. Syarat keberadaan nilai ekstrem pada selang tertutup</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyatakan syarat teorema nilai ekstrem dan contohnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan syarat teorema nilai ekstrem dan memberi contoh saat ekstrem tidak dijamin.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kontinu pada selang tertutup menjamin ekstrem global</li>
<li>Fungsi berlubang gagal memenuhi syarat kekontinuan</li>
<li>Fungsi naik di selang buka tak dijamin punya ekstrem</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika f kontinu pada [a, b], ada c dan d di [a, b] sehingga f(c) ≤ f(x) ≤ f(d) untuk semua x di [a, b]. Kedua syarat wajib.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa f kontinu di dalam selang dan ujungnya termasuk domain; simpulkan jaminan. Contoh f(x) = 1/x pada (0, 1] tak mencapai maksimum karena nilainya membesar tanpa batas saat x mendekati 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² pada [−1, 2] memenuhi kedua syarat sehingga mencapai minimum f(0) = 0 dan maksimum f(2) = 4. Latihan: tunjukkan bahwa f(x) = x pada (0, 1) tidak mencapai maksimum maupun minimum walaupun fungsinya kontinu di seluruh titiknya.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada jaminan ada atau tidak; pencarian di Bab 4 buku ini, bukti formal di Buku 03 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Dasar Bab 4; kekontinuan satu titik dibangun di Buku 03 Bab 9. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.3 teorema nilai ekstrem. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap fungsi kontinu selalu mencapai ekstrem pada selang terbuka, seperti f(x) = x pada (0, 1).</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik kritis yang bukan ekstremum</h3></summary>
<p><strong>Catatan:</strong> Fokus: menunjukkan titik kritis belum tentu ekstremum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan titik kritis bukan ekstrem dengan memeriksa tanda turunan di kedua sisi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>f(x) = x³ di 0 kritis, tetapi tetap naik</li>
<li>Bandingkan titik kritis ekstrem dan bukan ekstrem</li>
<li>Daftar titik kritis hanya memuat calon ekstrem</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kritis bukan ekstrem disebut titik belok datar: f′ bertanda sama di kedua sisi, sehingga arah fungsi tidak berbalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pilih titik kritis yang dicurigai, lalu hitung f′ pada satu nilai di kiri dan satu nilai di kanan titik itu, kemudian bandingkan tandanya, misalnya f(x) = x³ memberi f′(−0,1) = 0,03 dan f′(0,1) = 0,03 sehingga x = 0 bukan ekstrem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ − 3x mempunyai titik kritis x = −1 dan x = 1 yang keduanya ekstrem, sedangkan g(x) = x³ hanya mempunyai titik kritis x = 0 yang bukan ekstrem. Latihan: periksa apakah x = 0 pada f(x) = x⁴ merupakan ekstrem, lalu bandingkan hasilnya dengan x³.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada status bukan ekstrem; titik belok dan kecekungan dibahas di Buku 06 Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dan menyiapkan Bab 2; titik belok merujuk Buku 06 Bab 4. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.1 contoh bilangan kritis yang bukan ekstrem. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap f′(c) = 0 pasti ekstrem, sehingga x³ dikira minimum di x = 0.</p>
</details>
<details>
<summary><h3>F. Ringkasan kosakata dan peta alat optimasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: memetakan pertanyaan optimasi ke alat dalam buku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan pertanyaan optimasi ke alat dan bab tempat alat itu dibangun.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Petakan kendala, selang tertutup, dan solusi eksak</li>
<li>Alat: selang tertutup, substitusi, Lagrange, Newton, gradien</li>
<li>Sebutkan bab rujukan serta batas tiap alat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Peta alat: selang tertutup, substitusi, Lagrange, Newton/sekan, atau gradien dipilih menurut kendala, solusi eksak, dan dimensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa kendala, apakah bisa diselesaikan terhadap satu peubah, lalu apakah selesaian eksak tersedia; pilih alat sesuai urutan. Contoh memaksimumkan x·y dengan x + y = 10 memakai substitusi Bab 14.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kotak bervolume tetap dengan bahan terbatas memakai prosedur selang tertutup setelah kendalanya dipakai, sedangkan kendala x³ + y³ + xy = 4 memaksa pemakaian pengali Lagrange Bab 15. Latihan: sebutkan alat dan babnya untuk soal memaksimumkan laba dengan kapasitas produksi yang terbatas.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup alat Buku 05; kendala pertidaksamaan banyak dan skala besar di Aljabar Linear Buku 18 serta Ilmu Komputer Buku 33.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dengan peta alat untuk bab-bab berikutnya. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 12 peta metode optimasi berkendala. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih alat yang baru dipelajari untuk semua soal tanpa memeriksa bentuk kendalanya.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Titik Kritis dan Uji Turunan Pertama</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah daftar calon dari Bab 1 menjadi keputusan yang pasti: setelah titik kritis ditemukan, tanda f′ di antara titik-titik itu menentukan apakah fungsi naik, turun, atau berhenti berbalik. Fokusnya penetapan jenis ekstrem dan pembuktian optimalitas; tabel tanda dan sketsa kurva yang lengkap menjadi milik Buku 06 Bab 3.</p>
<details>
<summary><h3>A. Menyusun garis bilangan titik kritis dan selang uji</h3></summary>
<p><strong>Catatan:</strong> Fokus: membagi domain pada titik kritis dan memilih titik uji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membagi domain pada titik kritis dan memilih titik uji untuk menentukan tanda f′.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Urutkan titik kritis agar domain terbagi menjadi selang</li>
<li>Pilih titik uji di dalam, bukan pada titik kritis</li>
<li>Catat selang dan tanda f′ dalam tabel dua baris</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik uji di dalam selang menentukan tanda f′ pada selang itu. Garis bilangan titik kritis mengurutkan titik kritis dan membagi domain menjadi selang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan titik kritis; bentuk selang dan uji satu titik tiap selang untuk tanda f′. Contoh f(x) = x³ − 3x, titik kritis −1 dan 1: selang (−∞, −1), (−1, 1), (1, ∞); titik uji −2, 0, 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f′(x) = 3(x − 1)(x + 1), titik uji x = 0 memberi f′(0) = −3 sehingga selang (−1, 1) bertanda negatif. Latihan: susun garis bilangan titik kritis f(x) = x³ − 3x² beserta titik uji tiap selangnya, yaitu 0 dan 2 dengan titik uji −1, 1, dan 3.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada selang dan titik uji; tafsir tanda di Subbab B, tabel sketsa di Buku 06 Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Dipakai di Subbab B–E; pertidaksamaan tanda dilatih di Buku 01 Bab 3. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.1 tabel tanda turunan pertama. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik kritis sebagai titik uji, sehingga f′ bernilai nol dan tanda selang tak diketahui.</p>
</details>
<details>
<summary><h3>B. Kemonotonan dari tanda turunan pertama</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyimpulkan selang naik dan turun dari tanda f′.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan selang naik dan turun dari tanda f′ serta menuliskan pertidaksamaannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>f′ &gt; 0 berarti naik; f′ &lt; 0 berarti turun</li>
<li>Tuliskan kesimpulan sebagai daftar selang</li>
<li>Tanda sama di kedua sisi berarti arah tak berbalik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>f naik bila a &lt; b di I berarti f(a) &lt; f(b); f turun bila f(a) &gt; f(b). Tanda f′ pada selang terbuka menetapkan sifatnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung tanda f′ tiap selang: positif berarti naik, negatif turun; tulis gabungan selang. Contoh f(x) = x³ − 3x naik pada (−∞, −1) dan (1, ∞), turun pada (−1, 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² turun pada (−∞, 0) karena f′(x) = 2x negatif di sana, dan naik pada (0, ∞) karena f′(x) positif. Latihan: tentukan selang naik dan turun f(x) = x³ − 3x², yang memberi f′(x) = 3x(x − 2) sehingga naik pada (−∞, 0) dan (2, ∞) serta turun pada (0, 2).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada selang antar titik kritis; tabel gabungan kemonotonan dan kecekungan di Buku 06 Bab 3 dan Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Bahan uji Subbab C; hubungan tanda dan kemonotonan memakai Buku 08 Bab 8. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.3 uji kenaikan dan penurunan. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut fungsi naik pada titik kritis karena f′ = 0; naik atau turun berlaku pada selang, bukan satu titik.</p>
</details>
<details>
<summary><h3>C. Uji turunan pertama untuk menetapkan jenis ekstrem</h3></summary>
<p><strong>Catatan:</strong> Fokus: menetapkan status ekstrem lokal dari perubahan tanda f′.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan ekstrem lokal atau bukan dari perubahan tanda f′ saat melewati titik kritis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Positif ke negatif maksimum; negatif ke positif minimum</li>
<li>Tanda tetap berarti bukan ekstrem; termasuk tanpa turunan</li>
<li>Sebutkan titik dan nilai dalam kesimpulan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji turunan pertama: f′ berubah positif ke negatif di c berarti maksimum lokal; negatif ke positif berarti minimum; tanda tetap berarti bukan ekstrem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan f kontinu di titik kritis; baca tanda f′ di kiri dan kanan dari garis bilangan Subbab A, terapkan aturan perubahan tanda dan hitung f(c). Contoh f(x) = x³ − 3x maksimum lokal di x = −1, nilai 2, sebab tanda berubah positif ke negatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ − 3x mempunyai minimum lokal di x = 1 dengan nilai f(1) = −2 karena tanda f′ berubah negatif ke positif. Latihan: tetapkan jenis titik kritis f(x) = x + 4/x pada domain x &gt; 0, yang memberi f′(x) = 1 − 4/x² sehingga x = 2 adalah minimum lokal dengan nilai 4.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menetapkan status lokal; global di Bab 4, titik kritis tanpa turunan secara umum di Buku 04 Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab A; alternatif uji turunan kedua di Bab 3 bila f″ sulit dihitung. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.5 uji turunan pertama. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan maksimum dari f′ positif sebelum titik kritis tanpa memeriksa sesudahnya.</p>
</details>
<details>
<summary><h3>D. Titik kritis di ujung domain dan titik tak terturunkan</h3></summary>
<p><strong>Catatan:</strong> Fokus: memasukkan ujung domain dan titik tanpa turunan dalam pemeriksaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa titik ujung domain dan titik tanpa turunan, termasuk pada domain terbatas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ujung selang tertutup calon ekstrem meski f′ tak nol</li>
<li>Sudut dan ujung akar dapat menjadi titik kritis</li>
<li>Di ujung, periksa tanda f′ dari satu arah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik ujung adalah batas domain tempat f terdefinisi, tetapi lingkungan sekitarnya tidak penuh. Jika f′ tidak ada, bandingkan nilai fungsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftarkan titik kritis interior dan ujung domain; di ujung, cek tanda f′ satu arah; bandingkan nilai fungsi. Contoh f(x) = √x pada 0 ≤ x ≤ 4 memiliki titik kritis di x = 0 yang merupakan minimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x pada 1 ≤ x ≤ 3 tidak punya titik kritis interior, sehingga nilai ekstremnya hanya di ujung, yaitu f(1) = 1 dan f(3) = 3; contoh kedua f(x) = |x| pada −1 ≤ x ≤ 2 memberi minimum f(0) = 0 pada titik tak terturunkan. Latihan: tentukan nilai minimum dan maksimum f(x) = x² pada [−1, 2] dengan memeriksa ujung dan titik kritisnya.</p>
<h4>Batas Cakupan</h4>
<p>Pelengkap uji turunan pertama; prosedur ujung dan titik kritis di Bab 4, klasifikasi tanpa turunan di Buku 04 Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani uji pertama dan Bab 4; pemeriksaan sepihak di Buku 04 Bab 1 Subbab E. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1 metode selang tertutup. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Melewati titik ujung karena f′ tidak nol di sana, sehingga ekstrem pada selang tertutup terlewat.</p>
</details>
<details>
<summary><h3>E. Kasus batas: perubahan tanda yang tidak menentu pada titik kritis berderajat genap</h3></summary>
<p><strong>Catatan:</strong> Fokus: membaca tanda f′ saat ada faktor berpangkat genap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memfaktorkan f′ dan memakai uji titik untuk membaca tanda, bukan dugaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Faktor genap pada f′ tidak berganti tanda saat dilewati</li>
<li>f(x) = x⁴: f′ = 4x³; f(x) = x⁵: f′ = 5x⁴</li>
<li>Tentukan tanda dari faktor, bukan besar nilai f′</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktor (x − c) berpangkat genap pada f′ tidak mengubah tandanya saat x melewati c; c bukan titik balik arah fungsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan f′ dan catat pangkat faktor; uji tanda per selang, simpulkan perubahan tanda dari faktor berpangkat ganjil. Contoh f(x) = x⁵: f′(x) = 5x⁴ bertanda positif di kedua sisi x = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x⁴ mempunyai f′(x) = 4x³ berpangkat ganjil (negatif di kiri, positif di kanan) sehingga x = 0 adalah minimum lokal; sebaliknya g(x) = x⁵ mempunyai g′(x) = 5x⁴ berpangkat genap (positif di kedua sisi) sehingga x = 0 bukan ekstrem. Latihan: tetapkan jenis titik kritis f(x) = (x − 1)⁴.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada polinomial terfaktor; bentuk kurva dan titik belok dibahas di Buku 06 Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2; uji turunan kedua di Bab 3 memakai tanda f″. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.1 pengaruh multiplisitas faktor turunan. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pangkat tinggi menandakan ekstrem, misalnya x⁵, yang tampak datar di sekitar nol.</p>
</details>
<details>
<summary><h3>F. Membaca fungsi naik dan turun pada grafik sebelum menghitung</h3></summary>
<p><strong>Catatan:</strong> Fokus: memperkirakan selang naik dan turun dari grafik fungsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperkirakan selang naik dan turun dari grafik, lalu memeriksa hasil hitung tanda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Membaca arah kurva di antara titik kritis pada grafik</li>
<li>Mencocokkan perkiraan grafik dengan garis bilangan Subbab A</li>
<li>Menandai ruas datar sebagai calon titik kritis genap</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perkiraan grafik ialah dugaan selang naik/turun dari kurva, sebagai pembanding hasil hitung, bukan penggantinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tandai puncak/lembah; baca arah kurva dan cocokkan garis bilangan titik kritis. Contoh grafik f(x) = x³ − 3x naik di kiri −1, turun antara −1 dan 1, naik sesudah 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada grafik f(x) = x³ − 3x, arah kurva yang terbaca cocok dengan hasil hitung f′(x) = 3x² − 3 pada ketiga selang. Latihan: baca arah kurva f(x) = x³ − 3x² dari gambarnya, lalu cocokkan dengan hasil 3x(x − 2).</p>
<h4>Batas Cakupan</h4>
<p>Grafik hanya menjadi pemeriksa; selang pasti ditentukan dari tanda f′. Grafik lengkap dan tabel tanda dibahas di Buku 06 Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan Subbab B dan memakai keterampilan membaca kurva dari Buku 02 Bab 2. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.1 membaca grafik turunan dari grafik fungsi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan selang naik dari grafik berskala tak seragam; ruas yang tampak turun sebenarnya naik landai.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Uji Turunan Kedua dan Kekonkavan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai f″ untuk memutuskan jenis titik kritis tanpa harus menghitung tanda f′ di dua selang, sekaligus menetapkan kecekungan di sekitar titik itu. Uji di sini dipakai sebagai alat penyelesaian optimasi; klasifikasi bentuk kurva secara lengkap beserta daftar titik belok sebagai bahan sketsa menjadi milik Buku 06 Bab 4.</p>
<details>
<summary><h3>A. Turunan kedua sebagai laju perubahan kemiringan</h3></summary>
<p><strong>Catatan:</strong> Fokus: menghitung turunan kedua dan menafsirkan tandanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung turunan kedua dan menafsirkan tandanya sebagai perubahan kemiringan, bukan kecuraman kurva.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Notasi f″(x) dan d²y/dx² serta cara membacanya</li>
<li>Menghitung turunan kedua polinomial, hasil kali, dan fungsi rasional sederhana</li>
<li>Menafsirkan tanda f″ sebagai perubahan kemiringan saat x bertambah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan kedua f″ ialah turunan f′; f′ menyatakan kemiringan garis singgung, f″ perubahan kemiringan per x. Notasi: d²y/dx², f″(x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan f untuk memperoleh f′, lalu turunkan f′ sekali lagi, kemudian sederhanakan hasilnya, misalnya f(x) = x³ − 3x memberi f′(x) = 3x² − 3 dan f″(x) = 6x sehingga f″(1) = 6 dan f″(−1) = −6.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x + 4/x pada x &gt; 0 memberi f′(x) = 1 − 4/x² dan f″(x) = 8/x³, sehingga f″(2) = 1. Latihan: hitung f″(x) untuk f(x) = x² e^x dan nilai f″(0), yang memberi f″(x) = e^x(x² + 4x + 2) dan f″(0) = 2.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berhenti pada f″ dan nilainya; kecekungan dibahas di Subbab B, turunan tingkat lanjut di Buku 04 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan uji turunan kedua di Subbab C dan D; aturan hasil kali telah dibahas di Buku 04 Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.3 hubungan turunan kedua dengan kecekungan. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira f″ besar berarti kurva curam; kecuraman diukur f′, sedangkan f″ mengukur perubahannya.</p>
</details>
<details>
<summary><h3>B. Kecekungan dari tanda turunan kedua</h3></summary>
<p><strong>Catatan:</strong> Fokus: menentukan selang kecekungan dari tanda f″.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan selang cekung ke atas dan ke bawah dari f″ serta menjelaskan letak kurva terhadap garis singgung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi kecekungan dari letak kurva terhadap garis singgung</li>
<li>Tanda f″ menentukan kecekungan jika fungsi terturunkan dua kali</li>
<li>Menentukan selang kecekungan dari tanda f″ yang difaktorkan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva cekung ke atas bila di atas setiap garis singgungnya dan f″ &gt; 0; cekung ke bawah bila di bawah garis singgungnya dan f″ &lt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung dan faktorkan f″; tentukan batas selang saat f″ = 0 atau tidak ada, lalu uji tanda. Contoh f(x) = x³ − 3x: f″(x) = 6x, cekung ke bawah pada x &lt; 0 dan ke atas pada x &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² cekung ke atas di seluruh garis bilangan karena f″(x) = 2 positif, sedangkan f(x) = −x² cekung ke bawah karena f″(x) = −2. Latihan: tentukan selang kecekungan f(x) = x⁴ − 6x², yang memberi f″(x) = 12x² − 12 sehingga cekung ke atas pada |x| &gt; 1 dan cekung ke bawah pada |x| &lt; 1.</p>
<h4>Batas Cakupan</h4>
<p>Kecekungan di sini hanya untuk uji ekstrem; tabel sketsa dan titik belok lengkap dibahas di Buku 06 Bab 4 dan Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Dipakai Subbab C dan Buku 06 Bab 4; bahan garis singgung berasal dari Buku 04 Bab 4. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.5 definisi kecekungan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menukar arti kecekungan, sehingga kurva yang membuka ke atas disebut cekung ke bawah.</p>
</details>
<details>
<summary><h3>C. Uji turunan kedua pada titik kritis</h3></summary>
<p><strong>Catatan:</strong> Fokus: menentukan jenis titik kritis dengan tanda f″.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menetapkan jenis titik kritis dari f″ dan menjelaskan kapan uji tersebut tidak memberi keputusan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika f′(c)=0, f″(c)>0 minimum lokal; jika <0 maksimum lokal</li>
<li>Jika f″(c)=0, uji gagal dan gunakan uji turunan pertama</li>
<li>Membandingkan biaya hitung uji turunan pertama dan kedua</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji turunan kedua: jika f′(c) = 0 dan f″(c) &gt; 0, f(c) minimum lokal; jika f″(c) &lt; 0, maksimum lokal; jika f″(c) = 0, uji tak menentukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama cari titik kritis c dari f′(c) = 0, lalu hitung f″(c), kemudian terapkan aturan tanda dan hitung f(c), misalnya f(x) = x³ − 3x memberi f″(−1) = −6 sehingga x = −1 adalah maksimum lokal bernilai 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x + 4/x pada x &gt; 0 memberi f′(2) = 0 dan f″(2) = 1 &gt; 0 sehingga x = 2 adalah minimum lokal bernilai 4. Latihan: tetapkan jenis titik kritis f(x) = x³ − 6x² + 9x, yang memberi f′(x) = 3(x − 1)(x − 3) dengan f″(1) = −6 sehingga x = 1 maksimum lokal dan f″(3) = 6 sehingga x = 3 minimum lokal.</p>
<h4>Batas Cakupan</h4>
<p>Uji berlaku jika f″ terdefinisi dan tidak nol di titik kritis; selain itu gunakan uji turunan pertama Bab 2. Titik belok dibahas di Buku 06 Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Jalan pintas untuk uji turunan pertama Bab 2 Subbab C; hasilnya dipakai dalam optimasi Bab 7 sampai Bab 13. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.1 uji turunan kedua. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Saat f″(c) = 0 menyimpulkan bukan ekstrem, padahal uji hanya tak memberi keputusan.</p>
</details>
<details>
<summary><h3>D. Membandingkan kedua uji dan memilih yang murah</h3></summary>
<p><strong>Catatan:</strong> Fokus: memilih uji turunan sesuai bentuk fungsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih uji turunan pertama atau kedua berdasarkan fungsi, titik kritis, dan kemudahan menghitung f″.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pertimbangkan jumlah titik kritis, kerumitan f″, dan titik tanpa turunan</li>
<li>Uji pertama lebih sederhana jika perhitungan f″ rumit</li>
<li>Uji kedua lebih sederhana jika f′ sulit difaktorkan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji turunan pertama memerlukan tanda f′ di dua selang; uji kedua satu nilai f″ di titik kritis. Uji murah memakai langkah hitung dan peluang salah lebih sedikit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung titik kritis dan biaya menghitung f″; pilih uji turunan kedua bila f″ sederhana, pertama bila ada titik kritis tanpa turunan. Contoh f(x) = |x|(x − 2) wajib uji turunan pertama karena f″ tidak ada di x = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ e^x lebih murah diuji dengan turunan pertama karena f″ memuat tiga suku, sedangkan f(x) = x² e^{−x} lebih murah dengan turunan kedua karena f′(x) = e^{−x}(2x − x²) dan f″(2) = −2e^{−2} &lt; 0 langsung menetapkan maksimum. Latihan: tentukan uji mana yang dipakai untuk f(x) = x^{2/3}(x − 5) dan sebutkan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan terbatas pada dua uji klasik; uji turunan tingkat tinggi dibahas di Buku 04 Bab 8, analisis kurva di Buku 06 Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 2 dan Bab 3, lalu diterapkan pada selang tertutup di Bab 4 dan soal Bab 7 sampai Bab 13. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.3 ringkasan uji turunan pertama dan kedua. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai uji kedua saat titik kritis muncul karena f′ tiada, sehingga f″(c) dihitung padahal tak terdefinisi.</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik kritis dengan f″ nol yang tetap ekstrem</h3></summary>
<p><strong>Catatan:</strong> Fokus: memahami bahwa f″(c)=0 tidak meniadakan ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa f″(c)=0 tidak meniadakan ekstrem, melalui f(x)=x⁴ dan f(x)=−x⁴ di x=0.</p>
<h4>Poin bahasan</h4>
<ul>
<li>x⁴ memiliki f′(0)=f″(0)=0, tetapi minimum global di 0</li>
<li>Bandingkan ekstrem saat f″(0)=0 dengan x³ yang bukan ekstrem</li>
<li>Jika f″(c)=0, periksa tanda f′ untuk menentukan ekstrem</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kritis dengan f″(c) = 0 disebut merosot; sifatnya ditentukan tanda f′ di kiri dan kanan c.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung f′ dan f″ di titik kritis, lalu bila f″(c) = 0 periksa tanda f′ di kedua sisi c, kemudian tetapkan jenisnya melalui perubahan tanda, misalnya f(x) = x⁴ memberi f′(−0,1) &lt; 0 dan f′(0,1) &gt; 0 sehingga x = 0 minimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x⁴ mempunyai minimum global di x = 0 walaupun f″(0) = 0, sedangkan g(x) = x³ hanya mempunyai titik belok datar di x = 0. Latihan: periksa x = 0 pada f(x) = x⁶ dan pada f(x) = x⁷, lalu sebutkan jenis titiknya.</p>
<h4>Batas Cakupan</h4>
<p>Contoh terbatas pada polinomial; klasifikasi titik kritis merosot dan kaitannya dengan titik belok dibahas di Buku 06 Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dengan batas uji turunan kedua; kasus tersisa memakai uji turunan pertama Bab 2. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.5 kasus uji turunan kedua yang gagal. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan bukan ekstrem hanya karena f″(c) = 0, sehingga minimum pada x⁴ terlewat.</p>
</details>
<details>
<summary><h3>F. Interpretasi grafis kecekungan dan perubahan kemiringan pada optimasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: membaca kecekungan dan perubahan kemiringan pada grafik fungsi optimasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membaca tanda f″ dan jenis ekstrem langsung dari bentuk lengkungan grafik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cekung ke atas: kemiringan garis singgung terus bertambah</li>
<li>Cekung ke bawah: kemiringan garis singgung terus berkurang</li>
<li>Perubahan kecekungan menandai titik belok pada kurva</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Grafik cekung ke atas (f″ &gt; 0) melengkung membuka ke atas dengan garis singgung di bawah kurva; cekung ke bawah (f″ &lt; 0) membuka ke bawah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Amati arah lengkungan di sekitar titik mendatar (f′ = 0): lengkungan membuka ke atas menandakan minimum lokal, membuka ke bawah menandakan maksimum lokal. Contoh f(x) = x³ − 3x cekung ke bawah untuk x &lt; 0 (maksimum di x = −1) dan cekung ke atas untuk x &gt; 0 (minimum di x = 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kurva biaya rata-rata AC(q) = q + 100/q untuk q &gt; 0 mempunyai AC″(q) = 200/q³ &gt; 0 sehingga grafiknya selalu cekung ke atas dan titik mendatarnya q = 10 pasti minimum global. Latihan: tentukan selang cekung ke atas dan ke bawah pada f(x) = x³ − 6x² + 9x dari tanda f″(x) = 6x − 12.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pembacaan kualitatif kecekungan di sekitar titik kritis; sketsa kurva lengkap dibahas di Buku 06 Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab B dan C dengan sudut pandang grafik sebelum latihan terpadu Subbab G. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.3 hubungan kecekungan dan bentuk grafik. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira grafik yang bernilai positif selalu cekung ke atas, padahal kecekungan ditentukan oleh perubahan kemiringan, bukan tinggi kurva.</p>
</details>
<details>
<summary><h3>G. Latihan terpadu: dua uji pada satu fungsi</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyelesaikan analisis satu fungsi secara lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencari titik kritis, menggolongkannya dengan kedua uji, dan memilih ekstrem global suatu fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menentukan jenis tiga titik kritis pada satu fungsi</li>
<li>Mengerjakan fungsi yang sama dengan kedua uji turunan</li>
<li>Membandingkan hasil kedua uji sebagai pemeriksaan silang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengerjaan ganda menguji satu fungsi dengan dua uji untuk memastikan hasil sama. Perbedaan jenis titik kritis menandakan kesalahan hitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari titik kritis dari f′(x) = 0; tentukan jenis lewat perubahan tanda f′, lalu tanda f″; bandingkan. Contoh f(x) = x³ − 3x²: titik kritis 0 dan 2, f″(0) = −6 serta f″(2) = 6.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ − 3x² mempunyai maksimum lokal f(0) = 0 dan minimum lokal f(2) = −4, dan kedua uji memberi jawaban yang sama. Latihan: kerjakan f(x) = x⁴ − 4x² dengan kedua uji dan sebutkan seluruh ekstrem lokalnya.</p>
<h4>Batas Cakupan</h4>
<p>Latihan tidak mengenalkan gagasan baru; titik kritis saat f″ tidak terdefinisi diselesaikan dengan uji turunan pertama Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dengan latihan Bab 2 dan 3, serta menyiapkan penerapannya pada Bab 4. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.1 latihan gabungan uji turunan pertama dan kedua. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti setelah satu uji tanpa pemeriksaan silang, sehingga kesalahan hitung tak tertangkap.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Optimasi pada Interval Tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun prosedur baku yang paling banyak dipakai dalam soal optimasi: nilai fungsi dibandingkan di titik kritis interior dan di kedua ujung selang, sehingga jawaban akhir adalah yang terbesar atau terkecil di antara semua calon. Analisis perilaku ujung selang tak berhingga dan bentuk kurva tidak digarap di sini karena menjadi milik Buku 06 Bab 16.</p>
<details>
<summary><h3>A. Prosedur membandingkan nilai di titik kritis dan titik ujung</h3></summary>
<p><strong>Catatan:</strong> Fokus: menjalankan prosedur tiga langkah secara lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendaftar calon, menghitung nilai fungsi, lalu memilih nilai terbesar atau terkecil beserta titiknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daftarkan titik kritis interior dan titik ujung selang</li>
<li>Hitung f pada setiap calon secara terpisah dan catat satuannya</li>
<li>Pilih nilai terbesar dan terkecil serta titik pencapaiannya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metode selang tertutup mencari maksimum dan minimum global fungsi kontinu dengan membandingkan nilai di titik kritis dan kedua ujung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek f kontinu pada [a, b]; calon a, b, titik kritis di (a, b), hitung nilainya dan pilih ekstrem. Contoh f(x) = x³ − 3x pada [−2, 3]: calon −2, −1, 1, 3; nilai −2, 2, −2, 18; maks 18 di x = 3, min −2 di x = −2 dan x = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ − 3x pada [−2, 3] memberi maksimum 18 di x = 3 dan minimum −2 di x = −2 serta x = 1. Latihan: cari nilai maksimum dan minimum f(x) = x² − 4x + 3 pada [0, 3], yang memberi f′(x) = 2x − 4 dengan calon x = 2, sehingga nilai di 0, 2, dan 3 berturut-turut 3, −1, dan 0.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada fungsi kontinu di selang tertutup; selang terbuka dan tak berhingga dibahas di Subbab C dan D, limit di tak hingga di Buku 06 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 2 dan 3, menopang penerapan Bab 7 sampai Bab 13; keberadaan dijamin teorema Bab 1 Subbab D. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1 metode selang tertutup. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Hanya membandingkan titik kritis dan melupakan ujung, sehingga ekstrem global dapat terlewat.</p>
</details>
<details>
<summary><h3>B. Menyusun fungsi sasaran satu peubah dari kendala soal cerita</h3></summary>
<p><strong>Catatan:</strong> Fokus: mengubah soal selang tertutup menjadi fungsi satu peubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun fungsi satu peubah dan selang tertutup dari soal cerita dengan menghapus peubah melalui kendala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilih peubah keputusan dan tulis kendala sebagai persamaan</li>
<li>Substitusikan kendala ke fungsi sasaran untuk menghapus peubah</li>
<li>Tetapkan selang tertutup dari batas fisis, seperti panjang nonnegatif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi sasaran satu peubah dinyatakan dengan satu lambang setelah kendala dipakai. Selang tertutup memuat batas nilai yang masuk akal secara fisis/geometris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis fungsi sasaran dan kendala; nyatakan satu peubah dari kendala, substitusikan, lalu tetapkan batas fisis. Contoh pagar keliling 40 m: L(x) = x(20 − x), 0 ≤ x ≤ 20.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: selembar karton 12 cm × 12 cm dipotong persegi bersisi x cm di keempat sudutnya lalu dilipat menjadi kotak, sehingga V(x) = x(12 − 2x)² dengan 0 ≤ x ≤ 6. Latihan: sebuah tabung tanpa tutup bervolume 1.000 cm³; tuliskan luas bahannya sebagai fungsi jari-jari r, yaitu A(r) = πr² + 2000/r dengan r &gt; 0.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada fungsi dan selang; penyelesaian ada di Subbab C dan Bab 7. Kendala yang tak dapat dihapus dibahas di Bab 14 dan Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 1 Subbab A dan menjadi prasyarat soal terapan Bab 7 sampai Bab 13. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.7 penyusunan fungsi sasaran. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Memilih selang terlalu lebar hingga memuat nilai mustahil, misalnya x = 7 pada karton 12 cm yang menyisakan sisi negatif.</p>
</details>
<details>
<summary><h3>C. Optimasi pada selang setengah terbuka dan terbuka</h3></summary>
<p><strong>Catatan:</strong> Fokus: menangani selang dengan satu atau dua ujung terbuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani selang terbuka dengan membandingkan nilai fungsi dan limit di ujung yang tidak termasuk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ujung terbuka tidak boleh diambil; gunakan limit fungsi di sana</li>
<li>Contoh kotak bervolume dengan syarat x &gt; 0 dan ujung terlarang</li>
<li>Menentukan keberadaan ekstrem pada selang terbuka</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selang setengah terbuka memiliki satu ujung tak termasuk, misalnya (0, 6]. Ekstrem global bisa tak ada meski fungsi kontinu di semua titiknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari titik kritis interior dan limit di ujung terbuka; simpulkan nilai terbaik hanya jika tercapai di titik kritis. Contoh V(x) = x(12 − 2x)² pada 0 &lt; x &lt; 6 mencapai maksimum V(2) = 128 di dalam selang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: V(x) = x(12 − 2x)² pada 0 ≤ x ≤ 6 memberi maksimum 128 cm³ di x = 2; bila syaratnya diubah menjadi 0 &lt; x &lt; 6, maksimum tetap ada karena tercapai di dalam. Latihan: tentukan maksimum f(x) = x(10 − x) pada 0 &lt; x &lt; 10 dan jelaskan mengapa jawabannya sah.</p>
<h4>Batas Cakupan</h4>
<p>Ujung terbuka memakai limit hingga; selang tak berbatas dibahas di Subbab D dan Buku 06 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi prosedur Subbab A; limit di ujung telah dipelajari pada Buku 03 Bab 12. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1 catatan tentang selang buka. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil nilai di ujung terbuka sebagai jawaban, padahal titik itu bukan anggota domain.</p>
</details>
<details>
<summary><h3>D. Perilaku ujung selang tak berhingga dalam soal optimasi</h3></summary>
<p><strong>Catatan:</strong> Menentukan ekstrem pada selang tak berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan nilai kritis dengan kecenderungan fungsi di ujung selang tak berhingga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bandingkan nilai kritis dengan kecenderungan fungsi di ujung</li>
<li>Contoh maksimum global f(x) = x e^{−x} pada domain tak terbatas</li>
<li>Simpulkan alasan nilai ekstrem tidak ada bila memang demikian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada selang tak berhingga, ekstrem global ada hanya jika fungsi tidak melampaui nilai di titik kritis saat x menjauh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari titik kritis dan periksa f(x) saat x menuju ∞ dan −∞; simpulkan nilai terbesar jika kecenderungan itu tak melampaui nilai titik kritis. Contoh f(x) = x e^{−x} pada x ≥ 0: f′(x) = e^{−x}(1 − x), maksimum f(1) = e^{−1} ≈ 0,368.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x e^{−x} pada x ≥ 0 mencapai maksimum 0,368 di x = 1 dan nilai di ujung kanan menuju 0, sedangkan f(x) = x³ tidak punya maksimum karena nilainya membesar tanpa batas. Latihan: tentukan ada tidaknya nilai maksimum f(x) = ln x / x pada x &gt; 0.</p>
<h4>Batas Cakupan</h4>
<p>Gunakan kecenderungan yang dikenal; asimtot dan analisis limit sistematis dibahas di Buku 06 Bab 6 sampai Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani prosedur selang tertutup ke Bab 6; limit di tak hingga dibangun pada Buku 03 Bab 12. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.3 optimasi global. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik kritis selalu maksimum global pada selang tak berhingga; x³ tidak punya maksimum.</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik kritis di luar selang yang diberikan</h3></summary>
<p><strong>Catatan:</strong> Mengenali titik kritis yang berada di luar selang soal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilah titik kritis di dalam selang agar hanya calon yang sah menentukan jawaban.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa apakah titik kritis termasuk dalam selang soal</li>
<li>Contoh titik kritis di luar selang saat fungsi monoton</li>
<li>Laporkan hanya titik ujung dan calon sah dalam selang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kritis di luar selang memenuhi f′(c) = 0, tetapi c bukan anggota [a, b]; jangan dipakai karena fungsi tidak dinilai di sana.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari titik kritis, saring yang di [a, b], lalu hitung nilainya bersama kedua ujung. Contoh f(x) = x³ − 12x pada [1, 3]: f′(x) = 3(x − 2)(x + 2), hanya x = 2 masuk selang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ − 12x pada [1, 3] mempunyai calon 1, 2, 3 dengan nilai −11, −16, −9 sehingga minimum −16 di x = 2 dan maksimum −9 di x = 3. Latihan: cari nilai maksimum dan minimum f(x) = x³ − 3x pada [2, 4] dan perhatikan bahwa titik kritis −1 serta 1 tidak dapat dipakai.</p>
<h4>Batas Cakupan</h4>
<p>Tolak calon di luar selang; perilaku fungsi di luar selang dan pembacaannya sebagai grafik dibahas di Buku 06.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4: daerah layak adalah setengah pekerjaan, sebagaimana dirumuskan pada Bab 1 Subbab A. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.3 langkah metode selang tertutup. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan nilai fungsi di titik kritis luar selang, sehingga jawaban bukan nilai pada daerah soal.</p>
</details>
<details>
<summary><h3>F. Menetapkan selang tertutup yang benar dari soal cerita</h3></summary>
<p><strong>Catatan:</strong> Menurunkan selang tertutup dari batas fisis soal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan selang tertutup dari batas fisis tersurat maupun tersirat dan membenarkan kedua ujungnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gunakan batas tersurat, misalnya panjang bahan tersedia</li>
<li>Gunakan batas tersirat, seperti panjang dan lebar nonnegatif</li>
<li>Pastikan fungsi sasaran terdefinisi di seluruh selang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas fisis berasal dari keadaan nyata soal, bukan rumus. Selang tertutup sah jika semua titiknya dapat diwujudkan menurut batas itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama sebut bahan atau ukuran yang tersedia, lalu turunkan batas peubah dari bahan itu, kemudian periksa tanda fungsi di ujung selang, misalnya karton 12 cm memberi 0 ≤ x ≤ 6 karena potongan lebih dari 6 cm membuat sisi alas negatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dari karton 12 cm × 12 cm, potongan sudut x harus memenuhi 0 ≤ x ≤ 6 sehingga V(x) = x(12 − 2x)² terdefinisi di seluruh selang itu. Latihan: tentukan selang tertutup untuk jari-jari tabung bervolume 1.000 cm³ yang tingginya tidak boleh melebihi 20 cm.</p>
<h4>Batas Cakupan</h4>
<p>Gunakan batas yang tersurat atau tersirat; aturan luar seperti faktor keamanan dibahas pada Bab 13 Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Memperbaiki kesalahan pemodelan pada Bab 20 Subbab B dan menjadi syarat prosedur Subbab C. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 penetapan daerah layak pada soal terapan. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih selang, misalnya 0 ≤ x ≤ 10, tanpa menurunkannya dari bahan yang tersedia.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Optimasi Fungsi Rasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan prosedur optimasi pada hasil bagi dua polinomial, dengan dua tambahan yang tidak muncul pada polinomial: domain berlubang di titik penyebut nol dan perilaku nilai fungsi yang membesar di dekat titik itu. Pembahasan berhenti pada penetapan ekstrem dan pemilihan jawaban yang sah; penggambaran asimtot beserta bentuk kurvanya menjadi milik Buku 06 Bab 6 sampai Bab 8.</p>
<details>
<summary><h3>A. Domain fungsi rasional dan titik yang harus dikeluarkan dari calon</h3></summary>
<p><strong>Catatan:</strong> Menetapkan domain fungsi rasional sebelum mencari calon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menetapkan domain fungsi rasional dan menolak titik kritis yang berada di luar domain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keluarkan titik yang membuat penyebut sama dengan nol</li>
<li>Bedakan titik penyebut nol dari titik kritis fungsi</li>
<li>Saring calon jawaban berdasarkan domain, bukan selang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi rasional berbentuk p(x)/q(x), dengan domain semua bilangan real kecuali q(x) = 0. Titik kutub bukan tempat nilai ekstrem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan penyebut, jadikan akarnya titik terlarang, tentukan domain, lalu cari titik kritis di dalamnya. Contoh f(x) = (x² + 1)/(x − 1), domain x ≠ 1; f′(x) = (x² − 2x − 1)/(x − 1)², titik kritis x = 1 ± √2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = (x² + 1)/(x − 1) mempunyai titik kritis x = 1 + √2 ≈ 2,414 dan x = 1 − √2 ≈ −0,414, keduanya di dalam domain. Latihan: tentukan domain dan titik kritis f(x) = x/(x² + 1), yang memberi f′(x) = (1 − x²)/(x² + 1)² sehingga titik kritisnya x = −1 dan x = 1.</p>
<h4>Batas Cakupan</h4>
<p>Domain menjadi penyaring calon; perilaku dekat titik kutub dibahas di Buku 06 Bab 8 tentang asimtot tegak.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pemeriksaan calon pada Bab 4 Subbab E; penyederhanaan aljabar dilatih di Buku 01 Bab 7. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §3.2 domain hasil bagi dan aturan hasil bagi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan titik penyebut nol sebagai calon karena f′ tidak ada, padahal titik itu bukan anggota domain.</p>
</details>
<details>
<summary><h3>B. Turunan hasil bagi dan penyederhanaan sebelum mencari titik kritis</h3></summary>
<p><strong>Catatan:</strong> Menurunkan fungsi rasional dengan aturan hasil bagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan aturan hasil bagi dan menyederhanakan turunan hingga titik kritis mudah dikenali.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Turunkan p(x)/q(x) dengan aturan hasil bagi sebagai pecahan</li>
<li>Sederhanakan pembilang turunan hingga menjadi polinomial terfaktor</li>
<li>Penyebut kuadrat tak mengubah tanda; pembilang menentukan tanda f′</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan p/q adalah (p′q − pq′)/q². Karena q² positif pada domain, tanda f′ sama dengan tanda p′q − pq′.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis p, q, p′, q′ terpisah; susun p′q − pq′ dan sederhanakan pembilang, lalu cari titik kritis dari pembilang saja. Contoh f(x) = (x² + 1)/(x − 1): f′(x) = (x² − 2x − 1)/(x − 1)²; titik kritis akar x² − 2x − 1 = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x/(x² + 1) memberi f′(x) = (1 − x²)/(x² + 1)² sehingga tanda f′ hanya ditentukan 1 − x², yaitu positif pada −1 &lt; x &lt; 1. Latihan: turunkan f(x) = (x − 2)/x² dan tentukan titik kritisnya, yang memberi f′(x) = (4 − x)/x³ sehingga x = 4 titik kritis.</p>
<h4>Batas Cakupan</h4>
<p>Sederhanakan secukupnya untuk membaca tanda; pemfaktoran lanjut dan akar tak rasional dibahas di Buku 01 Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Turunan dipakai pada Subbab C sampai E; aturan hasil bagi dibangun di Buku 04 Bab 5. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §2.3 aturan hasil bagi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengembangkan pembilang berlebihan hingga faktor bersama hilang dan titik kritis sulit terlihat.</p>
</details>
<details>
<summary><h3>C. Optimasi bentuk x + k/x dan penerapannya pada biaya</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan keluarga fungsi x + k/x untuk k &gt; 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengoptimalkan x + k/x untuk k &gt; 0 dan menerapkannya pada biaya bahan serta penyimpanan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Turunan f′(x) = 1 − k/x² menghasilkan titik kritis x = √k</li>
<li>Uji turunan kedua membuktikan minimum global pada x &gt; 0</li>
<li>Terapkan pada biaya bahan berbentuk a·x + b/x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi x + k/x dengan k &gt; 0 dan x &gt; 0 minimum di x = √k, bernilai 2√k. Bentuk ini muncul saat satu biaya sebanding x dan lainnya 1/x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan f(x) = x + k/x sehingga f′(x) = 1 − k/x², lalu selesaikan f′(x) = 0 dan peroleh x = √k, kemudian periksa f″(x) = 2k/x³ &gt; 0 untuk memastikan minimum, misalnya k = 4 memberi minimum di x = 2 dengan nilai 4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: biaya total pemesanan dan penyimpanan sebuah toko ditulis B(x) = 3x + 300/x ratus ribu rupiah untuk x kali pemesanan per tahun, sehingga B′(x) = 3 − 300/x² dan x = 10 memberi biaya 30 + 30 = 60 ratus ribu rupiah, yaitu nilai terkecil. Latihan: cari x yang meminimumkan B(x) = 5x + 245/x untuk x &gt; 0.</p>
<h4>Batas Cakupan</h4>
<p>Bahas hanya dua suku; bentuk lain memakai prosedur umum Subbab B, sedangkan tafsir ekonomi dibahas di Bab 9 buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani penerapan ekonomi Bab 9 dan Bab 10; turunan tuntas di Buku 04 Bab 5. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 9 optimasi fungsi satu peubah pada model biaya. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan syarat x &gt; 0 dan memakai titik kritis negatif −√k yang bukan anggota domain.</p>
</details>
<details>
<summary><h3>D. Nilai ekstrem fungsi rasional pada selang terbatas</h3></summary>
<p><strong>Catatan:</strong> Menerapkan prosedur selang tertutup pada fungsi rasional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan prosedur selang tertutup pada fungsi rasional setelah memastikan selang bebas titik kutub.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa apakah selang memuat titik kutub sebelum prosedur</li>
<li>Terapkan prosedur tiga langkah Bab 4 pada fungsi rasional</li>
<li>Tafsirkan hasil saat fungsi curam dekat ujung selang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi rasional kontinu pada selang tertutup yang tidak memuat titik kutub. Jika memuatnya, teorema nilai ekstrem dan prosedur selang tertutup tidak berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa q(x) = 0 di [a, b]; jika tidak ada, bandingkan calon a, b, titik kritis interior. Contoh f(x) = (x² + 1)/(x − 1) pada [2, 4]: calon 2, 1 + √2, 4; nilai 5, ≈ 4,83, ≈ 5,67; minimum di x = 1 + √2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = (x² + 1)/(x − 1) pada [2, 4] mencapai minimum ≈ 4,828 di x = 1 + √2 ≈ 2,414 dan maksimum ≈ 5,667 di x = 4. Latihan: cari nilai maksimum dan minimum f(x) = x/(x² + 1) pada [0, 2], yang memberi calon 0, 1, 2 dengan nilai 0, 0,5, dan 0,4.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur berlaku jika selang bebas titik kutub; perilaku menuju tak hingga dibahas di Buku 06 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prosedur Bab 4 pada fungsi Bab 5; kekontinuan dibangun di Buku 03 Bab 9. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1 penerapan metode selang tertutup pada fungsi rasional. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai prosedur selang tertutup pada selang bertitik kutub dan melaporkan maksimum, padahal nilainya tidak terhingga.</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik kritis yang berimpit dengan batas domain</h3></summary>
<p><strong>Catatan:</strong> Menangani titik kritis yang berimpit dengan batas domain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa batas domain terbuka dengan limit, bukan nilai fungsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada x &gt; 0, f(x) = x + 1/x memiliki batas domain 0</li>
<li>Bandingkan g(x) = x + 1/x pada x ≥ 1; titik kritis di luar</li>
<li>Periksa batas domain terbuka menggunakan limit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kritis berimpit dengan batas domain terletak di ujung domain, tempat fungsi mungkin tak terdefinisi; pembandingnya diambil dari limit satu sisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan batas domain dan titik kritis; jika berimpit, hitung limit satu sisi sebagai pembanding. Contoh f(x) = x + 1/x pada x &gt; 0: limit ∞ di x → 0⁺, minimum dari titik kritis x = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x + 1/x pada x &gt; 0 memberi minimum 2 di x = 1 karena limit di batas kiri menuju tak hingga; sebaliknya pada selang 1 ≤ x ≤ 4 fungsi itu naik sehingga minimumnya di x = 1 bernilai 2 dan maksimumnya di x = 4 bernilai 4,25. Latihan: tentukan nilai minimum f(x) = x² + 4/x pada x &gt; 0.</p>
<h4>Batas Cakupan</h4>
<p>Limit di batas domain hanya menjadi pembanding; asimtot tegak dibahas di Buku 06 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 5 dan menyiapkan pola batas domain untuk fungsi trigonometri pada Bab 6. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.6 perilaku di batas domain fungsi rasional. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil nilai fungsi di batas domain terbuka seolah titik itu termasuk, padahal fungsi tak terdefinisi di sana.</p>
</details>
<details>
<summary><h3>F. Membaca perilaku fungsi rasional di dekat titik kutub</h3></summary>
<p><strong>Catatan:</strong> Memperkirakan arah fungsi rasional dekat titik kutub.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan arah nilai fungsi dari kiri dan kanan titik kutub untuk menolak calon keliru.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Baca tanda pembilang dan penyebut dekat titik kutub</li>
<li>Bedakan nilai menuju positif dan negatif tak hingga</li>
<li>Gunakan hasilnya untuk menolak titik kutub sebagai jawaban</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dekat titik kutub, nilai fungsi saat x mendekati penyebut nol tidak berhingga; tandanya ditentukan pembilang dan penyebut di sisi itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan penyebut untuk menemukan titik kutub; periksa tanda pembilang dan penyebut di kiri-kanannya, lalu simpulkan arah nilai. Contoh f(x) = 1/(x − 2) menuju negatif tak hingga dari kiri dan positif tak hingga dari kanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = (x² + 1)/(x − 1) menuju negatif tak hingga ketika x mendekati 1 dari kiri dan positif tak hingga dari kanan, sehingga x = 1 tidak mungkin menjadi titik minimum. Latihan: tentukan arah nilai f(x) = 1/(x² − 4) di dekat x = 2 dari kedua sisi.</p>
<h4>Batas Cakupan</h4>
<p>Gunakan sebagai penyaring calon; asimtot tegak dan perilaku ujung kurva dibahas di Buku 06 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan Subbab A dan melengkapi prosedur selang tertutup saat titik kutub masuk selang. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §2.2 perilaku fungsi rasional di dekat asimtot tegak. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai dekat titik kutub sebagai bilangan besar yang bisa dibandingkan, padahal tidak berhingga dan bukan jawaban.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Optimasi Fungsi Trigonometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai periodisitas dan simetri untuk mempersempit pencarian ekstrem trigonometri ke satu periode, lalu memeriksa titik ujung periode itu sebagai pembanding. Bentuk grafik berosilasi, amplitudo, dan fase tidak digambar ulang di sini karena sudah dibangun pada Buku 02 Bab 14; yang digarap hanya penetapan nilai terbaik beserta titiknya.</p>
<details>
<summary><h3>A. Pembatasan pencarian pada satu periode</h3></summary>
<p><strong>Catatan:</strong> Membatasi pencarian ekstrem trigonometri ke satu periode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencari ekstrem trigonometri dalam satu periode dasar dan menyatakan pengulangan polanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tentukan periode dasar sinus dan kosinus serta kelipatan sudut</li>
<li>Daftar titik kritis sinus: x = π/2 + kπ, untuk semua k</li>
<li>Batasi ke 0 ≤ x &lt; 2π tanpa kehilangan nilai terbesar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Periode dasar sin x adalah 2π karena sin(x + 2π) = sin x. Ekstrem fungsi periodik berperiode T berulang tiap T, jadi cukup dicari pada satu periode.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan periode dasar; selesaikan f′(x) = 0 dengan k bilangan bulat, lalu pilih k dalam satu periode. Contoh f(x) = sin x: f′(x) = cos x = 0 pada x = π/2 + kπ; dalam [0, 2π), x = π/2 dan x = 3π/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = sin x pada [0, 2π] mencapai maksimum 1 di x = π/2 dan minimum −1 di x = 3π/2, serta bernilai 0 di kedua ujung. Latihan: tentukan titik kritis f(x) = cos x pada [0, 2π] beserta nilai maksimum dan minimumnya.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk fungsi periodik murni; x + sin x memakai prosedur umum Bab 4 karena tidak periodik.</p>
<h4>Keterkaitan</h4>
<p>Periode dibangun di Buku 02 Bab 14; turunan trigonometri tuntas di Buku 04 Bab 6. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1 optimasi fungsi trigonometri pada selang tertutup. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan satu titik kritis saja dan mengabaikan titik lain dalam periode yang sama, sehingga minimum di 3π/2 terlewat.</p>
</details>
<details>
<summary><h3>B. Simetri dan titik kritis trigonometri</h3></summary>
<p><strong>Catatan:</strong> Memakai simetri untuk mengurangi pemeriksaan titik kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memakai simetri trigonometri untuk mengurangi titik kritis yang diperiksa dan mengecek nilainya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>sin(−x) = −sin x bersifat ganjil; cos(−x) = cos x genap</li>
<li>Manfaatkan simetri untuk memeriksa nilai pada sudut negatif</li>
<li>Cek silang nilai sudut istimewa 0, π/6, π/4, π/3, π/2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Simetri ganjil berarti setangkup terhadap titik asal, genap terhadap sumbu tegak. Nilai trigonometri pada sudut istimewa memeriksa hasil optimasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kenali simetri fungsi untuk nilai di sudut negatif dari sudut positif; periksa sudut istimewa. Contoh f(x) = sin x + cos x pada [0, π/2]: titik kritis x = π/4, nilai √2 ≈ 1,414.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = sin x + cos x mencapai maksimum √2 di x = π/4 dan nilai di ujung f(0) = f(π/2) = 1, sehingga maksimum itu sah. Latihan: tentukan nilai maksimum f(x) = 2 sin x + cos x pada [0, π/2] dan periksa hasilnya dengan nilai di ujungnya.</p>
<h4>Batas Cakupan</h4>
<p>Simetri mempersingkat pemeriksaan, bukan menggambar grafik; gelombang, amplitudo, dan fase dibahas di Buku 02 Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan periode Subbab A; nilai sudut istimewa dihitung di Buku 01 Bab 15. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §2.4 turunan fungsi trigonometri lain dan penggunaannya pada optimasi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap maksimum selalu 1 dari amplitudo sinus, padahal penjumlahan dua fungsi trigonometri dapat melampaui 1.</p>
</details>
<details>
<summary><h3>C. Nilai ekstrem fungsi berbentuk a sin x + b cos x</h3></summary>
<p><strong>Catatan:</strong> Fokus: ekstrem fungsi a sin x + b cos x beserta titiknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan ekstrem a sin x + b cos x dengan turunan dan amplitudo gabungan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik kritis turunan dan penyelesaian tan x = a/b</li>
<li>Amplitudo √(a² + b²) memberi nilai ekstrem</li>
<li>Cocokkan hasil kedua cara sebagai verifikasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>a sin x + b cos x ber-ekstrem ±√(a² + b²); amplitudonya √(a² + b²), dengan titik ekstrem memenuhi tan x = a/b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan f(x) = a sin x + b cos x menjadi f′(x) = a cos x − b sin x; f′(x) = 0 memberi tan x = a/b. Hitung nilainya, bandingkan dengan √(a² + b²). Contoh 2 sin x + cos x: amplitudo √5 ≈ 2,236.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = 2 sin x + cos x mempunyai nilai maksimum √5 ≈ 2,236 dan minimum −√5, dengan titik maksimum memenuhi tan x = 2. Latihan: tentukan nilai maksimum f(x) = 3 sin x + 4 cos x beserta titiknya.</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi dua suku bersudut sama; tiga suku atau sudut berbeda memakai prosedur umum Subbab A. Bentuk sinus tergeser dibahas di Buku 02 Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Jalan pintas ini diperiksa silang dengan turunan dan memperkuat verifikasi yang dipakai lagi pada Bab 20. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.3 nilai ekstrem fungsi trigonometri gabungan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan amplitudo menjadi a + b, padahal amplitudo gabungan √(a² + b²) lebih kecil.</p>
</details>
<details>
<summary><h3>D. Optimasi pada selang yang lebih lebar daripada satu periode</h3></summary>
<p><strong>Catatan:</strong> Fokus: ekstrem fungsi trigonometri pada selang beberapa periode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan ekstrem pada selang beberapa periode dengan mendaftar titik kritis di dalamnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daftarkan x = π/2 + kπ yang berada di selang</li>
<li>Hitung nilai fungsi di titik kritis dan titik ujung</li>
<li>Nilai terbesar berulang tiap periode; periksa satu periode</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selang yang panjangnya melebihi T memuat lebih banyak titik kritis, tetapi himpunan nilai fungsi tetap sama dengan pada satu periode.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan periode T, lalu bagi selang menjadi kelipatan T dan daftar titik kritis pada tiap penggal, kemudian hitung nilainya dan pilih yang terbesar, misalnya f(x) = sin x pada [0, 4π] memberi maksimum 1 di x = π/2 dan x = 5π/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = sin x pada [0, 4π] mencapai maksimum 1 di dua titik, yaitu π/2 dan 5π/2, dan minimum −1 di 3π/2 serta 7π/2. Latihan: sebutkan seluruh titik maksimum f(x) = cos x pada [0, 6π].</p>
<h4>Batas Cakupan</h4>
<p>Hanya daftar titik berhingga; selang tak berhingga tidak dibahas karena nilai ekstrem berulang dan pertanyaan beralih ke himpunan nilai.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Subbab A ke selang panjang dan menyiapkan pemahaman bahwa optimasi dapat memiliki beberapa titik. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1 contoh optimasi pada selang beberapa periode. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan satu titik, padahal nilai terbesar tercapai di beberapa titik sekaligus.</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik kritis yang berimpit dengan titik ujung periode</h3></summary>
<p><strong>Catatan:</strong> Fokus: memeriksa nilai fungsi pada titik ujung periode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa nilai fungsi di titik ujung periode meskipun turunannya tidak nol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada [0, π/2], f(x) = cos x terbesar di ujung 0</li>
<li>Pada [0, π], nilai di kedua ujung paling kecil</li>
<li>Periodisitas tidak menghapus perlunya memeriksa ujung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik ujung adalah batas selang soal, bukan selalu awal periode dasar. Nilai di ujung tetap dapat menjadi jawaban meski f′ tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama daftar titik kritis di dalam selang, lalu tambahkan kedua titik ujung, kemudian hitung seluruh nilai dan pilih yang terbesar, misalnya f(x) = cos x pada [0, π/2] memberi nilai 1 di x = 0, 0,707 di x = π/4, dan 0 di x = π/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = cos x pada [0, π/2] mencapai maksimum 1 di titik ujung x = 0, sedangkan pada [0, π] nilai terbesarnya juga 1 di x = 0 tetapi nilai terkecilnya −1 di x = π. Latihan: tentukan nilai maksimum f(x) = sin x pada [π/6, 5π/6] dan sebutkan titiknya.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ujung menutup Bab 6; perilaku lengkap fungsi periodik dan titik belok dibahas di Buku 06 Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 6 dengan pesan Bab 4 bahwa ujung selalu calon; analisis gelombang dipakai di Buku 06 Bab 10. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.1 pemeriksaan titik ujung selang tertutup. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik ujung selalu bernilai nol; pada [0, π/2], titik 0 justru memberi nilai terbesar.</p>
</details>
<details>
<summary><h3>F. Penyusunan fungsi sasaran trigonometri dari keadaan geometris</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyusun fungsi sasaran trigonometri dari keadaan geometris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun fungsi sasaran sinus atau kosinus dari keadaan geometris dan menetapkan selang sudutnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susun panjang atau luas sebagai fungsi satu sudut</li>
<li>Tetapkan selang sudut masuk akal, misalnya 0 &lt; θ &lt; π/2</li>
<li>Contoh: segitiga dengan sisi tetap dan sudut berubah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi sasaran trigonometri memuat sinus atau kosinus sudut peubah keputusan; selang sudut ditentukan oleh geometri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih sudut sebagai peubah, ungkapkan sisi lain dengan sinus atau kosinus, lalu tetapkan selang. Contoh segitiga siku-siku bersisi miring 10 cm: L(θ) = 50 sin θ cos θ untuk 0 &lt; θ &lt; π/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: segitiga siku-siku bersisi miring tetap 10 cm mempunyai luas L(θ) = 50 sin θ cos θ, yang mencapai 25 cm² pada θ = 45°. Latihan: susun luas sebuah juring bersudut θ pada lingkaran berjari-jari 6 cm, yaitu 18θ, lalu jelaskan mengapa soal semacam itu tidak memerlukan turunan.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada fungsi dan selang; penyelesaian memakai Subbab A sampai D. Bentuk sinus tergeser dibahas di Buku 02 Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan Subbab B dan memakai perbandingan trigonometri dari Buku 01 Bab 15. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.3 penyusunan fungsi sasaran trigonometri. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai derajat dalam rumus turunan trigonometri, sehingga hasilnya salah sebesar faktor π/180.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Aplikasi Optimasi dalam Geometri: Luas dan Volume</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan mesin Bab 4 sampai Bab 6 pada masalah geometri yang paling sering muncul di buku ajar: memaksimalkan luas pada keliling tetap dan meminimalkan bahan pada volume tetap. Penekanannya penerjemahan keadaan geometris menjadi fungsi satu peubah beserta selang yang benar, bukan penurunan rumus geometri dasarnya.</p>
<details>
<summary><h3>A. Memaksimalkan luas persegi panjang dengan keliling tetap</h3></summary>
<p><strong>Catatan:</strong> Fokus: luas terbesar persegi panjang berkeliling tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan persegi berluas terbesar untuk keliling tetap dan menghitung luasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dari keliling P, susun L(x) = x(P/2 − x)</li>
<li>Tetapkan selang terbuka 0 &lt; x &lt; P/2</li>
<li>Luas terbesar P²/16 tercapai saat x = P/4</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>2p + 2l = P; l = P/2 − p; L(p) = p(P/2 − p), 0 &lt; p &lt; P/2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis kendala keliling dan nyatakan lebar sebagai fungsi panjang, lalu susun fungsi luas satu peubah, kemudian turunkan dan selesaikan L′(p) = 0, misalnya P = 40 memberi L(p) = p(20 − p) sehingga L′(p) = 20 − 2p dan p = 10.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: keliling 40 cm memberi luas terbesar L(10) = 10 × 10 = 100 cm² ketika panjang sama dengan lebar, yaitu persegi. Latihan: tentukan ukuran persegi panjang berkeliling 60 m yang luasnya terbesar beserta luasnya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya persegi panjang; bangun lain memerlukan lebih banyak peubah. Bukti persegi mengalahkan semua segi banyak ada di luar rumpun ini.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Bab 4 dan menjadi pola Subbab B–E; rumus keliling dan luas dari Buku 01 Bab 9. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 contoh luas persegi panjang berkeliling tetap. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai dua peubah bebas dan turunan parsial, padahal kendala memungkinkan satu peubah.</p>
</details>
<details>
<summary><h3>B. Kotak tanpa tutup bervolume terbesar dari selembar karton</h3></summary>
<p><strong>Catatan:</strong> Fokus: potongan sudut untuk volume maksimum kotak tanpa tutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan potongan sudut pembuat volume maksimum kotak tanpa tutup dan menilai kewajaran geometrisnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Karton sisi s menghasilkan V(x) = x(s − 2x)²</li>
<li>Potongan yang mungkin memenuhi 0 &lt; x &lt; s/2</li>
<li>V′(x) = (s − 2x)(s − 6x); pilih x = s/6</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>V(x) = x(s − 2x)², 0 &lt; x &lt; s/2; maksimum pada x = s/6, sebesar 2s³/27.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tuliskan dimensi alas s − 2x dan tinggi x, lalu susun fungsi volume, kemudian turunkan dengan aturan hasil kali sehingga V′(x) = (s − 2x)(s − 6x), lalu pilih akar yang masuk selang, misalnya s = 12 cm memberi x = 2 cm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: karton 12 cm × 12 cm menghasilkan kotak terbesar bila sudutnya dipotong 2 cm, dengan volume V(2) = 2 × 8² = 128 cm³. Latihan: tentukan ukuran potongan yang memaksimumkan volume kotak dari karton 18 cm × 18 cm beserta volumenya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya karton persegi dengan potongan persegi; karton persegi panjang dan bentuk potongan lain memakai pola Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Memakai aturan hasil kali Buku 04 Bab 3 dan prosedur Bab 4; contoh desain kemasan Bab 13. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.7 contoh kotak dari karton. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Memilih x = s/2, yang membuat alas dan volume nol, bukan maksimum.</p>
</details>
<details>
<summary><h3>C. Tabung bervolume tetap dengan bahan paling sedikit</h3></summary>
<p><strong>Catatan:</strong> Fokus: ukuran tabung tertutup bervolume tetap dengan luas minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan ukuran tabung tertutup bervolume tetap yang meminimumkan luas permukaan dan hubungan h dengan r.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susun A(r) = 2πr² + 2V/r untuk volume tetap V</li>
<li>Turunkan A′(r) = 4πr − 2V/r²; peroleh r³ = V/(2π)</li>
<li>Pada optimum h = 2r; periksa dengan turunan kedua</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>V = πr²h; h = V/(πr²); A(r) = 2πr² + 2V/r. Optimum terjadi ketika h = 2r.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama nyatakan tinggi dari volume, lalu susun luas permukaan sebagai fungsi r, kemudian turunkan dan selesaikan A′(r) = 0, lalu periksa A″(r) &gt; 0, misalnya V = 1.000 cm³ memberi r³ = 1000/(2π) sehingga r ≈ 5,42 cm dan h ≈ 10,84 cm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tabung bervolume 1.000 cm³ paling hemat bahan ketika r ≈ 5,42 cm dan h ≈ 10,84 cm, yaitu tinggi dua kali jari-jari. Latihan: tentukan perbandingan tinggi terhadap jari-jari tabung tanpa tutup bervolume tetap yang meminimumkan bahannya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya tabung tegak berpenampang lingkaran; bentuk lain dibahas di Bab 13. Rumus luas tabung dari Buku 01 Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi masalah geometri Subbab B dan dirujuk Bab 12 tentang efisiensi alat pemanas. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 contoh tabung bervolume tetap. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menurunkan A(r) sebelum menyatakan h sebagai fungsi r, sehingga turunannya masih memuat dua peubah.</p>
</details>
<details>
<summary><h3>D. Memilih bentuk wadah: kotak terbuka, kotak tertutup, dan silinder</h3></summary>
<p><strong>Catatan:</strong> Fokus: membandingkan bahan wadah bervolume sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan kebutuhan bahan wadah bervolume sama dan menyimpulkan bentuk paling hemat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kotak tertutup: A(s) = 2s² + 4V/s</li>
<li>Silinder tertutup: A(r) = 2πr² + 2V/r</li>
<li>Bandingkan bahan pada volume sama, misalnya 1.000 cm³</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bandingkan nilai minimum bahan tiap bentuk pada volume sama; nilai terkecil menunjukkan bentuk paling hemat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama susun fungsi bahan tiap bentuk, lalu cari nilai minimum masing-masing, kemudian bandingkan angkanya dan sebutkan bentuk pemenangnya, misalnya kotak tertutup bervolume 1.000 cm³ optimum pada sisi 10 cm dengan bahan 600 cm².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada volume 1.000 cm³, kotak tertutup beraturan memerlukan 600 cm² bahan, sedangkan silinder tertutup optimum memerlukan sekitar 554 cm², sehingga silinder lebih hemat. Latihan: ulangi perbandingan untuk volume 500 cm³ dan sebutkan bentuk paling hemat.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada tiga bentuk beraturan dan bahan seragam; biaya, ketebalan, serta bentuk tak beraturan dibahas di Bab 13. Bola dibahas di Geometri.</p>
<h4>Keterkaitan</h4>
<p>Memerlukan penyelesaian Subbab B dan C; menjadi awal penalaran perbandingan pada Bab 19. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.4 masalah terapan perbandingan wadah. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan titik kritis tanpa memastikan tiap bentuk berada pada optimum masing-masing.</p>
</details>
<details>
<summary><h3>E. Kasus batas: volume tetap yang tidak dapat dipenuhi bentuk yang diminta</h3></summary>
<p><strong>Catatan:</strong> Fokus: daerah layak kosong atau optimum pada batas kendala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali daerah layak kosong atau optimum di batas kendala dan menyimpulkan dengan benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabung volume 1.000 cm³ dibatasi tinggi maksimum 10 cm</li>
<li>Hitung jari-jari minimum yang memenuhi batas tinggi</li>
<li>Jawaban dapat berpindah dari titik kritis ke batas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daerah layak kosong berarti tak ada ukuran yang memenuhi semua kendala. Jika titik kritis optimum di luar daerah layak, nilai terbaik ada di batas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis kendala sebagai pertidaksamaan; periksa apakah titik kritis optimum memenuhinya. Jika tidak, cari nilai terbaik di batas kendala. Contoh h ≤ 10 cm pada V = 1.000 cm³ memaksa r ≥ √(1000/(10π)) ≈ 5,64 cm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tabung bervolume 1.000 cm³ dengan tinggi paling banyak 10 cm tidak dapat memakai r ≈ 5,42 cm karena tingginya menjadi 10,84 cm, sehingga jawaban optimum berpindah ke r ≈ 5,64 cm dengan h = 10 cm. Latihan: tentukan ukuran tabung bervolume 500 cm³ bertinggi paling banyak 8 cm yang paling hemat bahan.</p>
<h4>Batas Cakupan</h4>
<p>Batas diperiksa langsung; metode sistematis dengan fungsi bantu dibahas di Bab 14 dan Bab 15 buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7 dan menunjukkan perlunya Bab 14 dan Bab 15 saat kendala tak dapat dihapus dengan substitusi. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 9 optimasi dengan kendala ketaksamaan pada batas daerah layak. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan batas kendala setelah menemukan titik kritis, sehingga jawaban tak dapat diwujudkan.</p>
</details>
<details>
<summary><h3>F. Perbandingan luas dan keliling sebagai dua sasaran yang berlawanan</h3></summary>
<p><strong>Catatan:</strong> Fokus: membedakan rumusan maksimum luas dan minimum keliling.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan dan menyusun rumusan maksimum luas serta minimum keliling pada bangun yang sama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dengan keliling tetap, jadikan luas sebagai sasaran</li>
<li>Dengan luas tetap, jadikan keliling sebagai sasaran</li>
<li>Bentuk optimum sama, tetapi jalur hitungnya berbeda</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua sasaran berlawanan memaksimumkan satu besaran dan meminimumkan pasangannya pada kendala sama; pada persegi panjang, keduanya menghasilkan persegi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis kendala, pilih sasaran, susun fungsi satu peubah: keliling 40 cm memberi L = x(20 − x) maksimum; luas 100 cm² memberi K = 2x + 200/x minimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: keliling 40 cm memberi luas terbesar 100 cm² pada persegi 10 × 10, dan luas 100 cm² memberi keliling terkecil 40 cm pada persegi yang sama. Latihan: tentukan ukuran persegi panjang berkeliling 60 cm yang luasnya terbesar, lalu tentukan ukuran berlawanannya.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada persegi panjang; perbandingan dengan bangun lain berada di luar rumpun ini.</p>
<h4>Keterkaitan</h4>
<p>Memperjelas langkah pertama Bab 1 Subbab A: tetapkan sasaran sebelum menyusun fungsi. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 dua rumusan masalah persegi panjang. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menukar sasaran dan kendala, sehingga yang dimaksimumkan justru besaran yang seharusnya tetap.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Aplikasi Optimasi dalam Geometri: Jarak dan Lintasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan masalah jarak terpendek dan lintasan tercepat, termasuk pantulan yang dijelaskan prinsip Fermat. Verifikasi hasil dikerjakan secara geometris, yaitu membandingkan jawaban turunan dengan keadaan setangkup yang dapat dilihat langsung pada gambar, bukan hanya dengan uji turunan kedua.</p>
<details>
<summary><h3>A. Jarak titik ke kurva dengan fungsi jarak kuadrat</h3></summary>
<p><strong>Catatan:</strong> Fokus: titik kurva terdekat ke titik tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencari titik kurva terdekat dengan meminimumkan kuadrat jarak dan menjelaskan kesetaraannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kuadrat jarak: D(x) = (x − a)² + (f(x) − b)²</li>
<li>Akar kuadrat naik monoton, jadi kedua minimum setara</li>
<li>Contoh (0, 2) ke y = x²: turunkan titik terdekat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak: √((x − a)² + (f(x) − b)²); D(x) = (x − a)² + (f(x) − b)² minimum pada titik yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun kuadrat jarak D(x), selesaikan D′(x) = 0, lalu hitung jarak dengan akar: (0, 2) ke y = x² memberi D(x) = x² + (x² − 2)² dan D′(x) = 2x(2x² − 3), sehingga x² = 3/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: titik terdekat pada parabola y = x² ke titik (0, 2) adalah x = ±√1,5 ≈ ±1,2247 dengan y = 1,5, sehingga jaraknya √(1,5 + 0,25) ≈ 1,3229. Latihan: tentukan titik pada garis y = 2x yang terdekat ke titik (1, 0) beserta jaraknya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya kurva y = f(x); kurva implisit seperti lingkaran memakai turunan implisit di Buku 07 Bab 1. Jarak 3D tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Memakai rumus jarak Buku 01 Bab 8; kuadrat jarak dipakai lagi mencari galat minimum pada Bab 17. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 contoh jarak titik ke kurva. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Meminimumkan jarak tanpa mengkuadratkannya, sehingga turunan bentuk berakar lebih rumit.</p>
</details>
<details>
<summary><h3>B. Lintasan terpendek melalui dua titik dengan kendala garis</h3></summary>
<p><strong>Catatan:</strong> Fokus: mencari titik pada garis yang meminimumkan jumlah jarak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan titik pada garis yang meminimumkan jumlah jarak ke dua titik tetap dan memeriksanya secara geometris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susun S(x) sebagai jumlah jarak ke dua titik tetap</li>
<li>Selesaikan S′(x) = 0 dan hadapi kesulitan aljabar</li>
<li>Verifikasi dengan mencerminkan satu titik terhadap garis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak total minimum tercapai di perpotongan garis dengan garis penghubung satu titik dan cerminan titik lain; disebut sifat pantulan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun jumlah jarak sebagai fungsi posisi titik, cari titik kritis, lalu periksa dengan pencerminan dan garis lurus: (1, 3) dan (5, 3) ke sumbu x memberi titik terbaik x = 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: titik A(1, 3) dan B(5, 3) dihubungkan melalui sebuah titik pada sumbu x; jumlah jarak terkecil terjadi di x = 3 dan besarnya 2√13 ≈ 7,211. Latihan: tentukan titik pada sumbu x yang meminimumkan jumlah jarak ke A(2, 4) dan B(8, 2).</p>
<h4>Batas Cakupan</h4>
<p>Hanya satu garis kendala; lintasan melalui dua garis atau bidang lengkung memerlukan kalkulus variasi di luar rumpun ini.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar Subbab C tentang prinsip Fermat; pencerminan titik merujuk Buku 01 Bab 8. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.7 masalah lintasan terpendek. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengkuadratkan S′(x) = 0 dua kali menghasilkan akar asing yang tidak memenuhi persamaan asal.</p>
</details>
<details>
<summary><h3>C. Prinsip Fermat dan hukum pantulan</h3></summary>
<p><strong>Catatan:</strong> Fokus: menurunkan hukum pantulan dari prinsip Fermat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan hukum pantulan: sudut datang sama dengan sudut pantul, berdasarkan prinsip Fermat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip Fermat: cahaya menempuh waktu paling singkat</li>
<li>Waktu tempuh ialah jumlah jarak dibagi kecepatan sama</li>
<li>Turunkan hubungan sinar dan kesamaan sudut pantul</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip Fermat: cahaya memilih lintasan dengan waktu tempuh tersingkat; jika kecepatannya sama di kedua ruas, lintasan itu terpendek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan waktu sebagai jumlah panjang lintasan dibagi kecepatan, turunkan terhadap posisi pantul, selesaikan dan baca sebagai perbandingan sudut: cermin datar memenuhi sin θ₁ = sin θ₂ sehingga θ₁ = θ₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sumber cahaya di (1, 2) dan penerima di (5, 2) dengan cermin pada sumbu x memberi titik pantul x = 3 dengan Δx = 2 dan Δy = 2 sehingga sudut datang dan sudut pantul terhadap garis normal sama besar, yaitu arctan(2/2) = 45°. Latihan: tentukan titik pantul bila sumber di (0, 3) dan penerima di (4, 1) terhadap sumbu x.</p>
<h4>Batas Cakupan</h4>
<p>Hanya cermin datar dalam satu medium; pembiasan atau hukum Snellius milik Fisika, sedangkan bukti variasional di luar rumpun ini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 8 dan Bab 11 tentang waktu tempuh; trigonometri merujuk Buku 01 Bab 15. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.7 prinsip Fermat dan hukum pantulan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan sudut datang sama dengan sudut pantul dari gambar saja, tanpa menurunkan waktu tempuh; prinsip Fermat tidak digunakan.</p>
</details>
<details>
<summary><h3>D. Jarak terpendek pada bangun ruang sederhana</h3></summary>
<p><strong>Catatan:</strong> Fokus: mencari jarak terpendek pada permukaan bangun ruang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan jarak terpendek pada permukaan bangun ruang dengan membukanya menjadi bidang datar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buka permukaan kubus dan silinder menjadi bidang datar</li>
<li>Nyatakan jarak lurus pada bidang sebagai fungsi posisi</li>
<li>Contoh titik pada dua sisi kubus dan selimut silinder</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak terpendek di permukaan adalah garis lurus pada bidang hasil pembukaan, yang mempertahankan panjang ruas di permukaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih pembukaan yang memuat kedua titik, gambarkan, lalu hitung jarak dengan Pythagoras: kubus bersisi 1 dari titik sudut alas (0, 0, 0) ke titik sudut atas berseberangan (1, 1, 1) melalui dua sisi memberi √(2² + 1²) = √5 ≈ 2,236.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada kubus bersisi 1, jarak terpendek dari titik sudut alas (0, 0, 0) ke titik sudut atas berseberangan (1, 1, 1) adalah √(2² + 1²) = √5 ≈ 2,236 satuan melalui pembukaan dua sisi (sedangkan dua titik tengah rusuk (0,5; 0; 0) dan (1; 1; 0,5) melalui pembukaan alas–kanan berjarak terpendek √(1² + 1²) = √2 ≈ 1,414). Latihan: tentukan jarak terpendek sepanjang selimut silinder berjari-jari 3 cm dan tinggi 8 cm dari titik di tepi alas ke titik di tepi atas yang berseberangan.</p>
<h4>Batas Cakupan</h4>
<p>Hanya bangun yang permukaannya dapat dibuka menjadi bidang; bola memerlukan geometri diferensial di luar rumpun ini.</p>
<h4>Keterkaitan</h4>
<p>Memperluas jarak bidang ke permukaan; Pythagoras merujuk Buku 01 Bab 8. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.4 masalah jarak pada permukaan. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung jarak lurus menembus bangun, padahal lintasan harus berada di permukaan.</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik terdekat yang tidak tunggal atau tidak ada</h3></summary>
<p><strong>Catatan:</strong> Fokus: mengenali masalah jarak terpendek dengan banyak atau tanpa jawaban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan kapan masalah jarak terpendek memiliki banyak atau tanpa jawaban serta menjelaskan penyebabnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Semua titik lingkaran berjarak sama dari pusatnya</li>
<li>Jarak titik pada garis mendekati nol tanpa tercapai</li>
<li>D′(x) = 0 dapat memiliki banyak akar atau tak ada</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jawaban tidak tunggal: beberapa titik memberi jarak minimum. Jawaban tidak ada: minimum hanya didekati sebagai limit, tanpa pernah dicapai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan D′(x) = 0 dan hitung akar, periksa apakah minimum tercapai di titik sah, lalu simpulkan: pusat lingkaran berjari-jari 5 memberi jarak 5 di semua titik, jadi jawabannya tidak tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jarak titik (0, 0) ke lingkaran x² + y² = 25 selalu 5 sehingga semua titik lingkaran itu sama jauhnya; jarak titik (0, 0) ke kurva y = 1/x tidak pernah nol walaupun dapat dibuat sekecil apa pun. Latihan: jelaskan mengapa jarak titik (0, 0) ke kurva y = x² + 1 mencapai minimum di x = 0.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengenali jawaban banyak atau tiada; himpunan penyelesaian dibahas di Buku 01 Bab 3, perilaku dekat asimtot di Buku 06 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dengan pesan bahwa persamaan turunan tak selalu memberi satu jawaban; diulang pada Bab 19. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 catatan tentang masalah jarak tanpa jawaban tunggal. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap minimum tidak ada karena D′(x) = 0 tak berakar, padahal minimum bisa tercapai di ujung atau titik tak terturunkan.</p>
</details>
<details>
<summary><h3>F. Menyusun jarak sebagai fungsi satu peubah dari gambar</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyusun jarak dua titik bergerak sebagai fungsi satu peubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun jarak antara dua titik bergerak sebagai fungsi satu peubah dengan gambar dan Pythagoras.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lambangkan posisi titik bergerak pada garis atau kurva</li>
<li>Susun jarak dari selisih koordinat dan Pythagoras</li>
<li>Tentukan selang posisi yang masuk akal dari soal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak dua titik bergerak adalah panjang ruas dari selisih koordinat; jika keduanya bergantung pada satu peubah, jarak menjadi fungsi satu peubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Beri lambang posisi, tulis selisih koordinat mendatar dan tegak, susun jarak dengan Pythagoras dan tetapkan selang: (x, 0) pada sumbu x dan titik tetap (1, 3) memberi d(x) = √((x − 1)² + 9).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jarak titik (x, 0) ke titik (1, 3) adalah d(x) = √((x − 1)² + 9) yang terkecil di x = 1 dengan nilai 3. Latihan: susun jarak titik (x, x²) ke titik (0, 2) dan sebutkan selang x yang masuk akal.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menyusun fungsi jarak; kuadrat jarak untuk menyederhanakan turunan dibahas pada Subbab A, kurva implisit di Buku 07.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan Subbab A sampai C; rumus jarak merujuk Buku 01 Bab 8. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.4 penyusunan fungsi jarak pada masalah terapan. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung selisih satu koordinat saja, padahal kedua koordinat berubah dan selisih tegak juga harus dihitung.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Aplikasi Optimasi dalam Ekonomi: Keuntungan dan Biaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan turunan pada fungsi biaya, pendapatan, dan keuntungan dengan model yang benar-benar dipakai di buku ekonomi: biaya tetap ditambah biaya berubah, harga yang menurun ketika jumlah yang diminta bertambah, dan keuntungan sebagai selisih keduanya. Pembahasannya berhenti pada penetapan jumlah dan harga yang optimum; elastisitas dan hubungannya dengan penerimaan marginal menjadi isi Bab 10.</p>
<details>
<summary><h3>A. Fungsi biaya, pendapatan, dan keuntungan dalam satu model</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyusun fungsi biaya, pendapatan, dan keuntungan total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun biaya, pendapatan, dan keuntungan total dari harga serta biaya, lalu menentukan domain jumlah yang masuk akal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>C(q) = biaya tetap + biaya berubah per unit × q</li>
<li>R(q) = p(q) × q, dengan fungsi permintaan menurun</li>
<li>π(q) = R(q) − C(q), yaitu pendapatan dikurangi biaya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>C(q) biaya produksi q; R(q) pendapatan total (harga per unit × jumlah terjual). Keuntungan π(q) = R(q) − C(q); π bukan 3,14.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis biaya tetap dan biaya berubah per unit, lalu tulis fungsi permintaan p(q), kemudian susun R(q) = p(q)·q dan π(q) = R(q) − C(q), misalnya p(q) = 20 − 0,5q dan C(q) = 3q + 10 memberi π(q) = −0,5q² + 17q − 10.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan p(q) = 20 − 0,5q dan C(q) = 3q + 10, keuntungannya π(q) = −0,5q² + 17q − 10; pada q = 10 keuntungannya 110 satuan uang. Latihan: susun fungsi keuntungan bila p(q) = 50 − 2q dan C(q) = 5q + 20, lalu hitung keuntungan pada q = 8.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menyusun fungsi total; maksimum π dibahas pada Subbab B, biaya rata-rata dan marginal pada Bab 10 dan Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan Bab 9 dan Bab 10; fungsi linear dan kuadrat merujuk Buku 01 Bab 5 dan Buku 02 Bab 13. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 9 fungsi pendapatan dan biaya total. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>q (unit) dan p (harga) tertukar: pendapatan jadi p + q atau p·q, tertukar dengan fungsi permintaan.</p>
</details>
<details>
<summary><h3>B. Keuntungan maksimum dari pendapatan marginal sama dengan biaya marginal</h3></summary>
<p><strong>Catatan:</strong> Fokus: mencari produksi pemaksimum keuntungan dengan pendapatan marginal sama dengan biaya marginal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan produksi pemaksimum keuntungan dengan menyamakan pendapatan dan biaya marginal serta memeriksa syaratnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bedakan pendapatan marginal R′(q) dan biaya marginal C′(q)</li>
<li>Turunkan syarat π′(q) = 0 menjadi R′(q) = C′(q)</li>
<li>Periksa π″(q) &lt; 0 untuk memastikan maksimum</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pendapatan marginal R′(q), biaya marginal C′(q). Keuntungan maksimum saat R′(q) = C′(q) dan π″(q) &lt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama turunkan R dan C, lalu selesaikan R′(q) = C′(q) untuk q, kemudian periksa π″(q) &lt; 0 dan hitung π(q), misalnya R′(q) = 20 − q dan C′(q) = 3 memberi q = 17 dan π(17) = 134,5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan p(q) = 20 − 0,5q dan C(q) = 3q + 10, syarat R′(q) = C′(q) memberi 20 − q = 3 sehingga q = 17, dan π(17) = −0,5(289) + 17(17) − 10 = 134,5. Latihan: tentukan jumlah yang memaksimumkan keuntungan bila R(q) = 40q − q² dan C(q) = 4q + 30.</p>
<h4>Batas Cakupan</h4>
<p>Maksimum jangka pendek tanpa kapasitas; kendala kapasitas dibahas di Bab 14, biaya rata-rata di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Inti Bab 9; turunan polinomial merujuk Buku 04 Bab 2, tafsir marginal disempurnakan pada Bab 10. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 9 syarat keuntungan maksimum. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan R(q) dengan C(q), bukan turunannya; titik temu keduanya adalah titik pulang pokok, bukan keuntungan maksimum.</p>
</details>
<details>
<summary><h3>C. Biaya rata-rata minimum dan hubungannya dengan biaya marginal</h3></summary>
<p><strong>Catatan:</strong> Fokus: mencari produksi berbiaya rata-rata minimum dan menjelaskan kesetaraan marginal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan jumlah yang meminimumkan biaya rata-rata dan menjelaskan kesamaannya dengan biaya marginal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisikan biaya rata-rata sebagai AC(q) = C(q)/q</li>
<li>Turunkan AC′(q) = 0 menjadi C′(q) = AC(q)</li>
<li>Contoh biaya total kuadrat dan minimum biaya rata-rata</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya rata-rata AC(q) = C(q)/q. Pada minimumnya, C′(q) = AC(q); kurva biaya marginal memotong kurva biaya rata-rata di titik itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama bagi C(q) dengan q, lalu turunkan AC(q) dan selesaikan AC′(q) = 0, kemudian periksa bahwa hasilnya minimum, misalnya C(q) = q² + 100 memberi AC(q) = q + 100/q sehingga minimum di q = 10.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: C(q) = q² + 100 memberi AC(q) = q + 100/q dengan minimum AC(10) = 20, dan pada q = 10 biaya marginalnya C′(10) = 20 juga. Latihan: tentukan q yang meminimumkan biaya rata-rata bila C(q) = 2q² + 200, beserta nilai biaya rata-rata dan biaya marginalnya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya biaya total sederhana; asimtot dan bentuk kurva biaya rata-rata dibahas sebagai grafik di Buku 06 Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan bentuk x + k/x dari Bab 5 Subbab C; menjadi bahan perbandingan pada Bab 10. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 9 biaya rata-rata dan biaya marginal. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap minimum biaya rata-rata sama dengan keuntungan maksimum, padahal keduanya menjawab hal berbeda.</p>
</details>
<details>
<summary><h3>D. Titik pulang pokok dan batas daerah untung</h3></summary>
<p><strong>Catatan:</strong> Fokus: menentukan batas produksi saat usaha mulai dan berhenti untung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan batas produksi saat usaha mulai atau berhenti untung dan menyatakan daerah produksi yang menguntungkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selesaikan R(q) = C(q) sebagai persamaan kuadrat</li>
<li>Tafsirkan dua akar sebagai titik pulang pokok bawah dan atas</li>
<li>Tentukan selang q yang menghasilkan keuntungan positif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik pulang pokok memenuhi R(q) = C(q), sehingga keuntungan nol. Model kuadrat memiliki dua titik pulang pokok dan keuntungan positif di antaranya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama susun π(q) = R(q) − C(q), lalu selesaikan π(q) = 0, kemudian tentukan tanda π(q) di antara kedua akar untuk menetapkan daerah untung, misalnya π(q) = −0,5q² + 17q − 10 memberi akar q ≈ 0,6 dan q ≈ 33,4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: π(q) = −0,5q² + 17q − 10 memberi keuntungan positif pada 0,6 &lt; q &lt; 33,4, dengan puncak keuntungan di q = 17. Latihan: tentukan titik pulang pokok dan selang untung untuk R(q) = 30q − q² dan C(q) = 5q + 50.</p>
<h4>Batas Cakupan</h4>
<p>Hanya satu produk dengan harga mengikuti fungsi permintaan; banyak produk atau pajak per unit dibahas pada Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Persamaan kuadrat merujuk Buku 01 Bab 6; daerah layak digunakan lagi pada Bab 19 tentang analisis sensitivitas. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 contoh titik pulang pokok. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut titik pulang pokok sebagai keuntungan maksimum, padahal keuntungannya nol.</p>
</details>
<details>
<summary><h3>E. Kasus batas: keuntungan maksimum di batas kapasitas</h3></summary>
<p><strong>Catatan:</strong> Fokus: menangani optimum keuntungan yang melampaui kapasitas produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani hasil optimum yang melampaui kapasitas sehingga jawaban berpindah ke batas kapasitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitas 12 unit lebih kecil daripada optimum q = 17</li>
<li>Bandingkan keuntungan pada q = 12 dan q = 17</li>
<li>Kendala mengalihkan jawaban dari titik kritis ke ujung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas kapasitas ditulis q ≤ Q. Jika q optimum tanpa kendala melampaui Q, keuntungan terbesar pada daerah layak tercapai di q = Q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama cari q optimum tanpa kendala, lalu bandingkan dengan kapasitas Q, kemudian bila melampaui hitung π(Q) dan nyatakan jawabannya di batas, misalnya π(q) = −0,5q² + 17q − 10 dengan q ≤ 12 memberi π(12) = 122.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada model π(q) = −0,5q² + 17q − 10 dengan kapasitas 12 unit, keuntungan terbesar adalah π(12) = 122, lebih kecil daripada π(17) = 134,5 yang tidak dapat dicapai. Latihan: tentukan jumlah produksi terbaik bila kapasitasnya 15 unit pada model yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Periksa langsung batas; kendala umum dengan pengali Lagrange dibahas pada Bab 15, dampak kapasitas pada keuntungan di Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 9 dan menyiapkan Bab 19 tentang sensitivitas; seperti Bab 7 Subbab E, batas dapat mengubah jawaban. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 9 optimasi dengan batas produksi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan q optimum tanpa kendala meski kapasitas tidak cukup, sehingga tidak dapat dilaksanakan.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Aplikasi Optimasi dalam Ekonomi: Elastisitas dan Pendapatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan perubahan harga dengan perubahan penerimaan melalui elastisitas permintaan, lalu memakainya untuk menentukan harga yang memaksimumkan penerimaan. Model yang dipakai tetap model satu produk dari Bab 9; keuntungan sudah dibahas di sana dan tidak diulang, sedangkan pembahasan elastisitas sebagai nisbah turunan ditekankan di sini.</p>
<details>
<summary><h3>A. Elastisitas permintaan sebagai nisbah perubahan relatif</h3></summary>
<p><strong>Catatan:</strong> Fokus: menghitung dan menafsirkan elastisitas permintaan pada suatu harga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung elastisitas permintaan pada suatu harga dan menafsirkannya sebagai ukuran kepekaan jumlah diminta.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus E = (p/q)(dq/dp), termasuk tanda negatifnya</li>
<li>Nilai mutlak membedakan elastis, inelastis, dan unit</li>
<li>q = 20 − 2p pada p = 5 menghasilkan E = −1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Elastisitas permintaan titik E = (p/q)·(dq/dp), yakni perubahan relatif jumlah dibagi perubahan relatif harga. E negatif; nilai mutlaknya menentukan sebutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama nyatakan q sebagai fungsi p, lalu hitung dq/dp, kemudian substitusikan p dan q pada titik yang ditanyakan, misalnya q = 20 − 2p memberi dq/dp = −2 sehingga pada p = 5 dan q = 10 diperoleh E = (5/10)(−2) = −1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: q = 20 − 2p pada p = 5 memberi E = −1, yaitu permintaan berelastisitas unit; pada p = 8 dan q = 4 diperoleh E = (8/4)(−2) = −4, yaitu permintaan elastis. Latihan: hitung elastisitas q = 30 − 3p pada p = 4 dan pada p = 9, lalu sebutkan keadaannya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya elastisitas titik pada fungsi permintaan sederhana; elastisitas busur dan silang di luar rumpun, penurunan logaritmik pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Turunan hasil bagi dan aturan rantai merujuk Buku 04 Bab 3; hasil dipakai pada Subbab B sampai E. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 8 elastisitas titik. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Membalik rumus menjadi (q/p)(dp/dq), lalu menyebut permintaan elastis padahal hasilnya inelastis.</p>
</details>
<details>
<summary><h3>B. Penerimaan total dan pengaruh harga</h3></summary>
<p><strong>Catatan:</strong> Menentukan harga yang memaksimumkan penerimaan total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan harga penerimaan maksimum dan menjelaskan kaitannya dengan elastisitas satu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susun penerimaan R(p) = p·q(p) sebagai fungsi harga</li>
<li>Turunkan syarat R′(p) = 0 dan kaitannya dengan E = −1</li>
<li>R(p) = 20p − 2p² mencapai puncak saat p = 5</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>R(p) = p·q(p). Penerimaan maksimum terjadi saat elastisitas −1, batas daerah elastis dan inelastis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama susun R sebagai fungsi p, lalu turunkan dan selesaikan R′(p) = 0, kemudian periksa bahwa E = −1 di titik itu, misalnya q = 20 − 2p memberi R(p) = 20p − 2p² sehingga R′(p) = 20 − 4p = 0 dan p = 5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: q = 20 − 2p memberi penerimaan terbesar R(5) = 50 satuan uang pada p = 5, dan di titik itu E = −1. Latihan: tentukan harga yang memaksimumkan penerimaan bila q = 30 − 3p, beserta penerimaan terbesarnya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas penerimaan, tanpa biaya produksi; harga optimum belum tentu memaksimumkan keuntungan pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan model Bab 9; hasilnya dibandingkan dengan keuntungan maksimum pada Subbab C. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 8 penerimaan total dan penerimaan marginal. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira harga tertinggi memaksimalkan penerimaan; pada permintaan elastis, harga naik menurunkannya.</p>
</details>
<details>
<summary><h3>C. Membandingkan harga penerimaan maksimum dan harga keuntungan maksimum</h3></summary>
<p><strong>Catatan:</strong> Membedakan harga pemaksimum penerimaan dan keuntungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan harga penerimaan dan keuntungan maksimum serta menghitung selisihnya dalam satu model.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keuntungan sebagai π(p) = R(p) − C(q(p))</li>
<li>Bandingkan kedua titik optimum dalam model yang sama</li>
<li>Biaya membuat harga optimum keuntungan lebih tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Harga penerimaan memaksimumkan R(p), harga keuntungan memaksimumkan π(p); keduanya dapat berbeda jika biaya bergantung pada jumlah terjual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama susun R(p) dan C(q(p)), lalu susun π(p), kemudian cari p optimum masing-masing dan bandingkan, misalnya q = 20 − 2p dengan C = 3q + 10 memberi harga penerimaan maksimum 5 dan harga keuntungan maksimum 6,5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada q = 20 − 2p dan C(q) = 3q + 10, penerimaan terbesar di p = 5 sedangkan keuntungan terbesar di p = 6,5 dengan q = 7 dan π = 14,5. Latihan: bandingkan kedua harga optimum bila q = 30 − 3p dan C(q) = 4q + 8.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan hanya untuk biaya linear; biaya naik tak sebanding dibahas singkat pada Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 9 dan Bab 10; sasaran optimasi harus dinyatakan, seperti pada Bab 1 Subbab A. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 contoh penerimaan dan keuntungan pada model harga. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan harga optimum untuk dua sasaran, padahal biaya bergantung pada jumlah terjual.</p>
</details>
<details>
<summary><h3>D. Elastisitas dan keputusan harga pada daerah elastis dan inelastis</h3></summary>
<p><strong>Catatan:</strong> Memakai elastisitas untuk menentukan arah perubahan harga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan arah perubahan harga yang menaikkan penerimaan dari elastisitas dan menyebutkan syaratnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inelastis: harga naik menaikkan penerimaan; elastis: harga turun</li>
<li>Baca aturan arah dari tanda turunan R terhadap p</li>
<li>Uji keputusan pada q = 20 − 2p, saat p = 2 dan 8</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Inelastis: |E| &lt; 1; elastis: |E| &gt; 1; unit: |E| = 1. Di inelastis, harga naik menaikkan R; di elastis, harga turun menaikkan R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung E pada harga yang berlaku, lalu tentukan daerahnya, kemudian putuskan arah perubahan harga, misalnya pada q = 20 − 2p di p = 2 diperoleh E = −0,25 sehingga harga layak dinaikkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada q = 20 − 2p, harga p = 2 memberi |E| = 0,25 sehingga kenaikan harga menaikkan penerimaan dari 32 menjadi lebih besar, sedangkan p = 8 memberi |E| = 4 sehingga penurunan harga justru menaikkan penerimaan. Latihan: tentukan arah perubahan harga yang menaikkan penerimaan pada q = 50 − 5p di p = 4.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk perubahan kecil dengan fungsi permintaan tetap; perubahan besar perlu dihitung ulang. Pajak per unit dibahas pada Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Menutup ekonomi Bab 9–10 dengan aturan turunan seperti uji turunan pertama pada Bab 2. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.4 masalah penerimaan dan kepekaan harga. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan harga pada permintaan elastis dengan harapan penerimaan naik, padahal sebaliknya.</p>
</details>
<details>
<summary><h3>E. Kasus batas: elastisitas yang tidak terdefinisi pada harga nol dan jumlah nol</h3></summary>
<p><strong>Catatan:</strong> Menandai titik tempat rumus elastisitas tidak berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan kegagalan rumus elastisitas saat harga atau jumlah nol dan menyimpulkan maknanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus E = (p/q)(dq/dp) membagi nol saat q = 0</li>
<li>Penerimaan nol saat harga atau jumlah nol, tanpa perubahan tanda</li>
<li>Elastisitas titik bukan alat untuk kedua titik ujung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Elastisitas titik tak terdefinisi pada q = 0 karena rumus membagi q. Pada harga nol, penerimaan nol; titik itu bukan optimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa apakah q = 0 pada harga yang ditanyakan, lalu bila ya nyatakan elastisitas tidak terdefinisi, kemudian nilai penerimaan langsung dari R(p), misalnya q = 20 − 2p memberi q = 0 pada p = 10 sehingga penerimaannya nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: q = 20 − 2p memberi R(0) = 0 dan R(10) = 0, sedangkan penerimaan terbesar R(5) = 50 berada di antaranya. Latihan: jelaskan mengapa elastisitas q = 30 − 3p tidak terdefinisi pada p = 10.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menandai titik gagal; pembagian nol dan limit dibahas pada Buku 03 Bab 5, grafik penerimaan di Buku 06 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10; batas rumus ini berulang pada Bab 17 saat pembagi nol pada metode Newton dibahas. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 8 batas keberlakuan elastisitas titik. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap hasil elastisitas pada q = 0 sebagai tak hingga bermakna, padahal rumus tak terdefinisi.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Aplikasi Optimasi dalam Fisika: Waktu dan Lintasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoptimalkan waktu tempuh, bukan jarak, sehingga lintasan terpendek belum tentu tercepat. Prinsip Fermat dari Bab 8 dipakai kembali di sini untuk dua medium, dan masalah brakistokron diperkenalkan sebagai batas kemampuan alat turunan biasa. Mekanika gerak itu sendiri, yaitu hubungan posisi, kecepatan, dan percepatan, sudah dibangun pada cabang Fisika dan tidak diulang.</p>
<details>
<summary><h3>A. Waktu tempuh sebagai fungsi posisi titik persinggahan</h3></summary>
<p><strong>Catatan:</strong> Memodelkan dan meminimumkan waktu perjalanan dua tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan waktu perjalanan dua tahap dengan satu peubah dan menentukan persinggahan tercepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susun t(x) dari jarak dibagi kecepatan tiap tahap</li>
<li>Contoh perahu menyeberang sungai lalu berjalan di tepian</li>
<li>Selesaikan t′(x) = 0 dan periksa ujung rute</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Waktu tiap tahap = panjang lintasan dibagi kecepatannya. Waktu total menjumlahkan waktu semua tahap dan menjadi fungsi t(x) bila rute melalui titik persinggahan berjarak x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gambar rute, beri lambang x pada persinggahan, hitung tiap tahap dengan Pythagoras, bagi kecepatan dan jumlahkan: perahu 3 km dari tepian, 3 km/jam; jalan kaki 5 km/jam sepanjang 8 km memberi t(x) = √(9 + x²)/3 + (8 − x)/5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: t(x) = √(9 + x²)/3 + (8 − x)/5 memberi t′(x) = x/(3√(9 + x²)) − 1/5 = 0 sehingga x = 2,25 km dengan t(2,25) = 2,400 jam; bandingkan dengan ujung selang t(0) = 2,600 jam dan t(8) = 2,848 jam. Latihan: tentukan x terbaik bila kecepatan perahu 4 km/jam dan kecepatan jalan kaki 5 km/jam pada rute yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Hanya kecepatan tetap dan satu persinggahan; kasus lain tak diselesaikan dengan turunan biasa. Asal kecepatan dibahas dalam Fisika.</p>
<h4>Keterkaitan</h4>
<p>Memakai prinsip Fermat Bab 8 Subbab C dan jarak dari Buku 01 Bab 8; hasil dipakai Subbab B. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 contoh perjalanan dua tahap. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Meminimumkan panjang lintasan, bukan waktu, sehingga rute lebih pendek tetapi lambat terpilih.</p>
</details>
<details>
<summary><h3>B. Hukum Snellius sebagai hasil optimasi waktu</h3></summary>
<p><strong>Catatan:</strong> Menurunkan hukum pembiasan dari waktu tempuh minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan hubungan sinus sudut datang dan bias dari waktu minimum serta menyatakan hukum Snellius.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susun waktu lintasan cahaya pada dua medium berlainan laju</li>
<li>Turunkan sin θ₁/v₁ = sin θ₂/v₂ dari turunan posisi</li>
<li>Gunakan n = c/v untuk memperoleh bentuk hukum Snellius</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hukum Snellius: sin θ₁/sin θ₂ = v₁/v₂ = n₂/n₁; θ diukur terhadap garis normal. Hukum ini mengikuti prinsip Fermat saat kecepatan cahaya berbeda di kedua medium.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis waktu sebagai jumlah panjang dibagi kecepatan, turunkan terhadap posisi pada batas, susun perbandingan sinus: v₁ = 3×10⁸ m/det dan v₂ = 2×10⁸ m/det memberi sin θ₁/sin θ₂ = 1,5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: cahaya yang masuk air dengan v₂ = 2,25×10⁸ m/det dari udara v₁ = 3×10⁸ m/det dengan sudut datang 40° dibiaskan pada sin θ₂ = sin 40° × 2,25/3 ≈ 0,482 sehingga θ₂ ≈ 28,8°. Latihan: hitung sudut bias bila sudut datangnya 30° dan perbandingan kecepatannya 1,5.</p>
<h4>Batas Cakupan</h4>
<p>Hanya dua medium berbatas datar; medium berlapis dan permukaan lengkung tidak dibahas. Gejala optik dibahas dalam Fisika.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan prinsip Fermat Bab 8 Subbab C; trigonometri telah dibangun pada Buku 01 Bab 15. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.7 penerapan prinsip Fermat pada dua medium. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai θ₁/θ₂ = v₁/v₂, padahal yang sebanding adalah sinus sudut.</p>
</details>
<details>
<summary><h3>C. Jarak tempuh dan waktu pada gerak dengan laju tetap</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan waktu perjalanan dengan beberapa tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengoptimalkan waktu perjalanan bertahap dengan laju tetap, termasuk urutan laju berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jumlahkan panjang tiap tahap dibagi lajunya</li>
<li>Tinjau pengaruh urutan tahap dengan laju berbeda</li>
<li>Contoh tiga tahap, termasuk tahap berlaju paling rendah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laju tetap berarti kecepatan tak berubah selama satu tahap; waktunya panjang dibagi laju. Waktu total dijumlahkan, bukan dihitung dari laju rata-rata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama pecah rute menjadi tahap dengan laju masing-masing, lalu hitung waktu tiap tahap, kemudian jumlahkan dan bandingkan dengan rute alternatif, misalnya 6 km pada 60 km/jam ditambah 2 km pada 20 km/jam memberi 0,1 + 0,1 = 0,2 jam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rute A sepanjang 8 km seluruhnya pada 40 km/jam memerlukan 0,2 jam, sedangkan rute B 6 km pada 60 km/jam ditambah 2 km pada 20 km/jam juga 0,2 jam, sehingga kedua rute setara walaupun panjangnya berbeda. Latihan: bandingkan waktu rute 10 km pada 50 km/jam dengan rute 8 km pada 40 km/jam.</p>
<h4>Batas Cakupan</h4>
<p>Hanya laju tetap per tahap; laju berubah terhadap waktu memerlukan integral yang dibahas dalam kalkulus integral.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi waktu tempuh Subbab A dan memakai aritmetika laju dari Buku 01 Bab 23. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.4 masalah laju dan waktu tempuh. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Merata-ratakan laju kedua tahap, padahal waktu total menjumlahkan panjang tiap tahap dibagi lajunya.</p>
</details>
<details>
<summary><h3>D. Masalah brakistokron sebagai batas alat turunan biasa</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa lintasan tercepat bukan garis lurus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa lintasan tercepat bukan garis lurus dan bahwa penentuannya melampaui turunan biasa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cari lintasan tercepat bagi benda meluncur tanpa gesekan</li>
<li>Garis lurus bukan jawaban karena laju bertambah saat turun</li>
<li>Siklois dikenal sebagai jawaban, tanpa penurunan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Brakistokron mencari kurva antara dua titik dengan waktu luncur benda di bawah gaya berat paling singkat. Istilah ini berasal dari bahasa Yunani untuk waktu terpendek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan garis lurus dengan lintasan turun dahulu; lintasan turun lebih awal menambah laju lebih cepat. Bentuk pasti perlu kalkulus variasi: lintasan turun tajam lebih dahulu mencapai titik akhir lebih cepat daripada garis lurus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dua titik berjarak mendatar 1 m dan beda tinggi 1 m; lintasan lurus memerlukan waktu yang lebih panjang daripada kurva yang turun tajam lebih dahulu, dan bentuk pastinya adalah siklois. Latihan: jelaskan dengan kata sendiri mengapa garis lurus tidak mungkin menjadi lintasan tercepat.</p>
<h4>Batas Cakupan</h4>
<p>Siklois hanya disebut; penurunannya memerlukan kalkulus variasi, di luar rumpun ini dan tak dibahas dalam rumpun 01.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan waktu tempuh dan mengingatkan prinsip Fermat pada Bab 8 Subbab C. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.7 catatan sejarah masalah brakistokron. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap garis lurus tercepat karena jaraknya terpendek, padahal yang dioptimalkan waktu, bukan jarak.</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik persinggahan yang terpaksa jatuh di luar rute</h3></summary>
<p><strong>Catatan:</strong> Menangani optimum turunan di luar rute yang diperbolehkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyelesaikan masalah waktu tempuh saat optimum turunan di luar rute, dengan memeriksa ujungnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik optimum negatif, padahal rute dimulai pada x = 0</li>
<li>Bandingkan waktu di ujung rute untuk menentukan jawaban</li>
<li>Periksa batas rute sebelum melaporkan hasil</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik persinggahan di luar rute ialah nilai x hasil turunan yang di luar selang rute. Waktu terpendek lalu dicapai di ujung rute yang diperbolehkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan t′(x) = 0 tanpa batas, periksa selang rute; jika di luar, bandingkan waktu di ujung: t(x) = √(9 + x²)/3 + (2 − x)/5 memberi x = 2,25 di luar 0 ≤ x ≤ 2, jadi jawabannya x = 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada t(x) = √(9 + x²)/3 + (2 − x)/5 dengan rute 0 ≤ x ≤ 2, titik kritis x = 2,25 jatuh di luar sehingga waktu terpendek ada di ujung x = 2 dengan t(2) = √13/3 ≈ 1,202 jam. Latihan: tentukan x terbaik bila rutenya dibatasi 0 ≤ x ≤ 1 pada fungsi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memeriksa ujung rute; penyataan kendala secara sistematis dengan fungsi bantu dibahas pada Bab 14 dan Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 11: seperti Bab 7 dan Bab 9, kendala dapat memindahkan optimum ke batas. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 pemeriksaan batas pada masalah waktu tempuh. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan titik kritis di luar rute, sehingga rute itu tak dapat ditempuh.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Aplikasi Optimasi dalam Fisika: Daya dan Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoptimalkan daya yang dipindahkan dan efisiensi sebuah sistem dengan menurunkan rumus terhadap satu parameter rangkaian atau mesin, lalu memeriksa hasilnya dengan satuan dan dengan batas fisis yang wajar. Hukum rangkaian yang dipakai, yaitu hukum Ohm dan hukum daya listrik, diambil dari cabang Kelistrikan dan tidak diturunkan ulang.</p>
<details>
<summary><h3>A. Daya pada beban sebagai fungsi hambatan beban</h3></summary>
<p><strong>Catatan:</strong> Menentukan hambatan beban yang memaksimumkan daya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan daya beban terhadap hambatan dan menentukan hambatan yang menghasilkan daya terbesar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus rangkaian: I = V/(R + r)</li>
<li>Daya beban P(R) = I²R = V²R/(R + r)²</li>
<li>P′(R) = 0 saat R = r; daya maksimum V²/(4r)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daya beban berhambatan R: P(R) = V²R/(R + r)². Daya maksimum terjadi saat R = r, disebut kesesuaian hambatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis arus dari hukum Ohm, lalu susun daya beban, kemudian turunkan terhadap R dan selesaikan P′(R) = 0, misalnya V = 12 volt dan r = 2 ohm memberi P′(R) = 0 pada R = 2 ohm dengan daya 18 watt.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sumber 12 volt berhambatan dalam 2 ohm memberi daya terbesar 18 watt pada beban 2 ohm, sedangkan beban 6 ohm hanya menerima 13,5 watt. Latihan: tentukan hambatan beban yang menyerap daya terbesar pada sumber 9 volt berhambatan dalam 1,5 ohm beserta dayanya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya arus searah dengan satu sumber dan beban resistif; arus bolak-balik serta beban reaktif tak dibahas. Hukum Ohm dibahas dalam Kelistrikan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pola Subbab B–E; bandingkan hasilnya dengan fungsi rasional Bab 5. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 contoh daya listrik pada beban. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira daya maksimum terjadi pada hambatan beban terbesar, padahal daya turun setelah R = r.</p>
</details>
<details>
<summary><h3>B. Efisiensi rangkaian dan trade-off dengan daya</h3></summary>
<p><strong>Catatan:</strong> Menghitung efisiensi dan membedakannya dari daya maksimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung efisiensi rangkaian dan menunjukkan bahwa efisiensi tertinggi berbeda dari daya terbesar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Efisiensi rangkaian sumber tunggal: η = R/(R + r)</li>
<li>Daya maksimum saat R = r, dengan efisiensi 50 persen</li>
<li>Baca efisiensi saat R jauh lebih besar daripada r</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Efisiensi ialah nisbah daya beban terhadap daya total sumber: η = R/(R + r). Pada R = r, efisiensinya tepat 50 persen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung daya total V²/(R + r), lalu bagi daya beban dengan daya total, kemudian amati kecenderungannya ketika R membesar, misalnya R = 2 ohm dan r = 2 ohm memberi η = 0,5 sedangkan R = 18 ohm memberi η = 0,9.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada r = 2 ohm, beban 2 ohm memberi daya terbesar 18 watt dengan efisiensi 50 persen, sedangkan beban 18 ohm hanya menerima 6,48 watt tetapi efisiensinya 90 persen. Latihan: tentukan efisiensi beban 8 ohm pada r = 2 ohm dan bandingkan dengan dayanya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya rugi daya pada hambatan dalam; saluran panjang dan mesin berputar tak dibahas. Saluran transmisi dibahas dalam Kelistrikan.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan dua sasaran optimasi memberi hasil berbeda; sasaran harus jelas, seperti pada Bab 1 Subbab A. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.7 efisiensi dan rugi daya. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap daya maksimum berarti efisiensi terbaik, padahal pada R = r efisiensi 50 persen.</p>
</details>
<details>
<summary><h3>C. Daya maksimum pada saluran dengan hambatan tetap</h3></summary>
<p><strong>Catatan:</strong> Optimasi daya ujung saluran dengan hambatan tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih tegangan kirim optimum dan menyatakan asumsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daya terkirim P(V)=V²R/(R+r)², r tetap</li>
<li>Syarat optimum diturunkan sebagai nisbah tegangan</li>
<li>Tegangan optimum diperiksa terhadap batas peralatan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daya pada beban R melalui saluran r bergantung pada V dan naik sebanding V²; tak ada maksimum interior, hanya batas tegangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis P sebagai fungsi V, lalu periksa apakah turunannya pernah nol, kemudian bila tidak, tetapkan jawaban di batas tegangan yang diizinkan, misalnya peralatan berbatas 24 volt memberi daya terbesar pada V = 24 volt.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: beban 10 ohm melalui saluran 1 ohm pada tegangan 24 volt menerima daya ≈ 47,6 watt, dan tegangan yang lebih tinggi selalu menaikkan daya itu sehingga batas peralatan yang menentukan. Latihan: hitung daya terkirim pada tegangan 12 volt dan bandingkan dengan 24 volt pada susunan yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Hambatan saluran dianggap tetap; perubahan akibat pemanasan di luar rumpun ini.</p>
<h4>Keterkaitan</h4>
<p>Contoh tanpa maksimum interior, berbeda dari Subbab A; menyiapkan pemeriksaan batas di Subbab E. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.3 optimasi tanpa titik kritis interior. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Mencari titik kritis fungsi monoton, lalu menyimpulkan tak ada jawaban, padahal maksimum ada di batas.</p>
</details>
<details>
<summary><h3>D. Optimasi daya angkat dan kecepatan pada mesin sederhana</h3></summary>
<p><strong>Catatan:</strong> Daya keluaran mesin sederhana sebagai gaya kali kecepatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan kecepatan mesin sederhana yang menghasilkan daya terbesar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daya P(v)=F(v)·v saat gaya turun ketika kecepatan naik</li>
<li>Contoh F(v)=200−5v menghasilkan P(v)=200v−5v²</li>
<li>Kecepatan optimum ditentukan dan satuannya diperiksa</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daya mekanik P = F·v. Jika gaya turun saat kecepatan naik, daya berpuncak pada kecepatan tertentu lalu menurun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis gaya sebagai fungsi kecepatan, lalu susun daya sebagai hasil kalinya, kemudian turunkan dan selesaikan P′(v) = 0, misalnya F(v) = 200 − 5v memberi P(v) = 200v − 5v² sehingga v = 20 dan P = 2.000 satuan daya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: mesin dengan gaya dorong 200 − 5v satuan menghasilkan daya terbesar 2.000 satuan pada v = 20 satuan kecepatan; pada v = 30 dayanya turun menjadi 1.500. Latihan: tentukan kecepatan yang memberi daya terbesar bila gaya dorongnya 120 − 3v.</p>
<h4>Batas Cakupan</h4>
<p>Model gaya linear; gaya kuadrat seperti hambatan udara memakai pola serupa pada Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Memakai aturan hasil kali dan turunan polinomial Buku 04 Bab 2; contoh daya sederhana. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 aplikasi optimasi daya mekanik. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung daya pada kecepatan tertinggi karena mengira daya selalu terbesar pada kecepatan maksimum.</p>
</details>
<details>
<summary><h3>E. Kasus batas: efisiensi yang didekati tetapi tidak pernah dicapai</h3></summary>
<p><strong>Catatan:</strong> Efisiensi rangkaian mendekati, tetapi tak mencapai, 100%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan limit efisiensi dan akibatnya pada hambatan beban.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Limit η=R/(R+r) saat R menuju tak hingga</li>
<li>Daya beban menuju nol pada limit yang sama</li>
<li>Efisiensi sempurna hanya didekati, bukan dicapai</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Efisiensi batas ialah limit η, tak tercapai pada nilai berhingga; pada sumber tunggal nilainya 100 persen saat R menuju tak hingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis η sebagai fungsi R, lalu hitung limitnya ketika R menuju tak hingga, kemudian periksa daya beban pada keadaan yang sama, misalnya R = 1.000 ohm dan r = 2 ohm memberi η ≈ 0,998 tetapi dayanya hanya ≈ 0,14 watt.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada r = 2 ohm, beban 1.000 ohm memberi efisiensi 99,8 persen tetapi daya hanya 0,143 watt, sedangkan beban 2 ohm memberi daya 18 watt dengan efisiensi 50 persen. Latihan: tentukan efisiensi dan daya beban 200 ohm pada r = 2 ohm dengan sumber 12 volt.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menandai limit; limit formal dibahas di Buku 03 Bab 12, kurva di Buku 06 Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12: sasaran dapat berupa nilai batas, bukan titik kritis Subbab A. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 catatan tentang nilai batas yang tidak tercapai. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan 100 persen sebagai hasil tercapai, padahal hanya limit saat hambatan beban tak berhingga.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Aplikasi Optimasi dalam Teknik dan Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa optimasi ke masalah perancangan: dimensi komponen, kapasitas wadah, dan pemilihan ukuran yang tunduk pada batas kekuatan atau kenyamanan. Bedanya dengan Bab 7 ialah adanya batas rencana yang datang dari luar matematika, misalnya tinggi maksimum meja atau lendutan yang diizinkan, sehingga pemeriksaan batas menjadi wajib.</p>
<details>
<summary><h3>A. Optimasi dimensi balok dengan kekuatan bahan sebagai kendala</h3></summary>
<p><strong>Catatan:</strong> Dimensi balok paling ringan atau murah pada kekuatan lentur tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan dimensi balok minimum bahan dan menyatakan asumsi kekuatannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kekuatan lentur balok persegi panjang sebanding b·h²</li>
<li>Fungsi bahan atau berat disusun dari luas penampang</li>
<li>Nisbah optimum h terhadap b dicari untuk luas minimum</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kekuatan lentur sebanding b·h²; untuk kekuatan tetap, b·h² tetap. Bahan paling hemat saat h/b sebesar mungkin dalam batas rencana.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis syarat penampang lingkaran b² + h² = d², nyatakan h² = d² − b² dalam kekuatan S = b·h², lalu selesaikan S′(b) = 0; untuk d = 10 cm diperoleh b = 10/√3 ≈ 5,77 cm dan h = 10√(2/3) ≈ 8,16 cm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: balok persegi panjang yang dipotong dari batang silinder berdiameter d = 10 cm (b² + h² = 100) mencapai kekuatan lentur maksimum S = b·h² = b(100 − b²) pada S′(b) = 100 − 3b² = 0, yakni b = 10/√3 ≈ 5,77 cm dan h = 10√(2/3) ≈ 8,16 cm dengan S_maks ≈ 384,9 cm³. Latihan: tentukan b dan h terkuat dari batang silinder berdiameter d = 12 cm.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada penampang persegi panjang dan kekuatan lentur sederhana; penampang I dan tegangan lengkap dibahas Teknik Sipil.</p>
<h4>Keterkaitan</h4>
<p>Memakai pola kendala-substitusi Bab 7 dan bahan kuadrat Buku 01 Bab 5. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 contoh kekuatan balok. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Meminimumkan luas tanpa memeriksa syarat kekuatan, sehingga balok terlalu lemah untuk bebannya.</p>
</details>
<details>
<summary><h3>B. Desain kemasan dengan bahan dan batas tinggi</h3></summary>
<p><strong>Catatan:</strong> Kotak bervolume tetap yang hemat bahan dengan batas tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang kotak hemat bahan dengan volume tetap dan batas tinggi pengiriman.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Luas kotak tertutup: A(s)=2s²+4V/s</li>
<li>Batas tinggi h≤H menjadi kendala tambahan</li>
<li>Jawaban diperiksa pada titik kritis atau batas tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kemasan hemat bahan meminimumkan luas permukaan pada volume tetap; batas tinggi h ≤ H dapat menggeser optimum ke batas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tentukan ukuran optimum tanpa batas tinggi, lalu periksa apakah tingginya memenuhi h ≤ H, kemudian bila tidak, pakai h = H dan hitung turunannya ulang, misalnya V = 1.000 cm³ memberi sisi 10 cm dan tinggi 10 cm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kotak bervolume 1.000 cm³ paling hemat bahan berukuran 10 × 10 × 10 cm, tetapi bila tinggi maksimum 8 cm maka ukuran terbaik menjadi 11,18 × 11,18 × 8 cm dengan bahan sekitar 608 cm². Latihan: tentukan ukuran hemat bahan untuk volume 512 cm³ bertinggi paling banyak 4 cm.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kotak bersisi tegak dan bahan seragam; bentuk miring, tutup dalam, dan lipatan dibahas Teknik Mesin.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab B Bab 7; contoh pemeriksaan batas untuk Bab 19. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.4 masalah desain kemasan. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai ukuran optimum tanpa batas dan mengabaikan batas pengiriman, sehingga rancangan tak dapat dipakai.</p>
</details>
<details>
<summary><h3>C. Ukuran talang dan saluran dengan penampang optimum</h3></summary>
<p><strong>Catatan:</strong> Ukuran penampang talang untuk aliran air maksimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan ukuran talang yang memaksimalkan aliran dan menyatakan asumsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Luas penampang talang disusun dari lembaran tetap</li>
<li>Aliran diasumsikan sebanding luas, bukan keliling basah</li>
<li>Ukuran optimum diperiksa terhadap panjang lembaran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penampang optimum talang memaksimumkan luas pada panjang bahan tetap; debit dianggap sebanding dengan luas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis keliling basah sebagai bahan tetap, nyatakan luas penampang dengan satu peubah, lalu maksimumkan: lembaran 12 cm dilipat menjadi talang bersisi tegak memberi lebar 6 cm, tinggi 3 cm, luas 18 cm².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: lembaran 12 cm yang dilipat menjadi penampang persegi panjang bersisi tegak memberi luas terbesar 18 cm² pada lebar 6 cm dan tinggi 3 cm. Latihan: tentukan ukuran penampang terbesar bila lebar lembarannya 20 cm.</p>
<h4>Batas Cakupan</h4>
<p>Aliran sebanding luas hanya pada kemiringan dan kekasaran sama; debit nyata memakai hidraulika Teknik Sipil.</p>
<h4>Keterkaitan</h4>
<p>Memakai pola luas maksimum Bab 7 Subbab A; asumsi penyederhanaan wajib dinyatakan. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.7 masalah penampang talang. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Memaksimumkan luas tanpa menyatakan asumsi aliran, lalu menyimpulkan debit yang tidak dihitung.</p>
</details>
<details>
<summary><h3>D. Optimasi kekakuan dan berat pada batang penopang</h3></summary>
<p><strong>Catatan:</strong> Sudut penopang yang meminimalkan gaya batang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan sudut penopang minimum gaya dan membedakannya dari sudut praktis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaya batang dinyatakan sebagai fungsi sudut terhadap mendatar</li>
<li>Sudut minimum gaya tarik atau tekan ditentukan</li>
<li>Sudut optimum dibandingkan dengan batas pemasangan praktis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gaya batang penopang bergantung pada sudut terhadap mendatar; sudut peminimum gaya belum tentu dapat dipasang pada bangunan nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan komponen gaya dari keseimbangan, susun besar gaya batang sebagai fungsi sudut, lalu minimalkan: gaya sebanding 1/sin θ sehingga θ = 90° memberi gaya terkecil, tetapi pemasangan tegak jarang praktis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: batang penopang yang menahan beban 100 kg pada sudut 30° menerima gaya sekitar 200 kg, sedangkan pada sudut 60° gayanya sekitar 115 kg. Latihan: tentukan sudut yang membuat gaya batang paling kecil bila batas pemasangan sudutnya antara 30° dan 60°.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada keseimbangan dua dimensi dengan satu batang; rangka banyak simpul dibahas Teknik Sipil.</p>
<h4>Keterkaitan</h4>
<p>Memakai trigonometri Buku 01 Bab 15 dan optimasi selang tertutup Bab 4. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 contoh gaya pada penopang. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Memilih sudut tegak karena gayanya terkecil, tanpa memeriksa kemungkinan pemasangan dan ketersediaan bahan.</p>
</details>
<details>
<summary><h3>E. Kasus batas: faktor keamanan yang menggeser jawaban optimum</h3></summary>
<p><strong>Catatan:</strong> Faktor keamanan pada hasil optimasi dan dampaknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan faktor keamanan dan menjelaskan dampaknya pada ukuran akhir.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Faktor keamanan mengalikan beban atau membagi kekuatan</li>
<li>Penerapannya menggeser ukuran optimum yang diperoleh</li>
<li>Kesimpulan menyebut ukuran akhir dan faktor keamanan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktor keamanan lebih besar dari satu mengalikan beban rencana atau membagi kekuatan izin, sehingga komponen lebih besar dari optimum teoretis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung ukuran optimum pada beban nominal, lalu kalikan beban itu dengan faktor keamanan, kemudian hitung ulang ukuran dan sebutkan keduanya, misalnya batang berdiameter d = 10 cm dengan kelonggaran keamanan 10% pada diameter efektif (d_ef = 9 cm) memberi b ≈ 5,20 cm dan h ≈ 7,35 cm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika kekuatan perlu S_rencana = 1,5 × 384,9 ≈ 577,4 cm³ dengan faktor keamanan 1,5, maka diameter batang minimum naik dari 10 cm menjadi 10 × 1,5^(1/3) ≈ 11,45 cm (memberi b ≈ 6,61 cm dan h ≈ 9,35 cm). Latihan: hitung diameter minimum batang bila faktor keamanannya 2 untuk S_nominal = 384,9 cm³.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada satu faktor keamanan pengali beban; aturan dengan beberapa faktor dibahas Teknik Sipil.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 13 dan menyiapkan Bab 19 tentang sensitivitas parameter. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 pengaruh batas dan parameter pada desain teknik. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan faktor keamanan pada luas akhir, bukan beban, sehingga bentuk penampang tidak lagi optimum.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Optimasi dengan Kendala Satu Variabel (Substitusi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan masalah optimasi berkendala secara terbuka, yaitu memaksimumkan atau meminimumkan f(x, y) dengan syarat g(x, y) = 0, lalu menyelesaikannya dengan menyatakan satu peubah dari kendala dan menyubstitusikannya. Metode ini berhasil bila kendalanya masih dapat diselesaikan terhadap salah satu peubah; bila tidak, pembaca diarahkan ke pengali Lagrange pada Bab 15.</p>
<details>
<summary><h3>A. Bentuk umum masalah optimasi berkendala</h3></summary>
<p><strong>Catatan:</strong> Bentuk baku masalah optimasi berkendala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan fungsi sasaran, persamaan kendala, dan daerah layak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk baku: optimalkan f(x,y) dengan g(x,y)=0</li>
<li>Fungsi sasaran dibedakan dari kendala dalam soal</li>
<li>Daerah layak berupa kurva kendala, bukan bidang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Optimasi berkendala mencari nilai terbaik f(x, y) pada pasangan (x, y) yang memenuhi g(x, y) = 0; himpunannya disebut kurva kendala atau daerah layak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama sebut besaran yang dioptimalkan sebagai f(x, y), lalu tulis syarat yang mengikat sebagai g(x, y) = 0, kemudian pastikan keduanya tidak tertukar, misalnya luas kotak L = x·y yang dimaksimumkan dengan kendala keliling 2x + 2y = 40.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas L(x, y) = x·y dengan kendala 2x + 2y = 40 mempunyai daerah layak berupa ruas garis lurus dari (20, 0) sampai (0, 20). Latihan: tuliskan bentuk baku masalah memaksimumkan volume kotak beralas persegi dengan bahan 300 cm², yaitu V(s, h) = s²h dengan kendala s² + 4sh = 300.</p>
<h4>Batas Cakupan</h4>
<p>Perumusan saja; penyelesaian pada Subbab B sampai E, kendala yang tak dapat diisolasi dibahas Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Memakai bahasa Bab 1 Subbab A dengan satu persamaan pengikat; jembatan ke Lagrange. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 12 bentuk umum optimasi berkendala. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menukar fungsi sasaran dengan fungsi kendala, sehingga yang dioptimalkan justru syarat pengikatnya.</p>
</details>
<details>
<summary><h3>B. Menyatakan satu peubah dari kendala</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan kendala terhadap peubah yang paling mudah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih peubah untuk mengubah fungsi sasaran menjadi fungsi satu peubah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kendala linear dan kuadrat sederhana diisolasi terhadap peubah</li>
<li>Pemilihan peubah mempertimbangkan aljabar dan keabsahan tanda</li>
<li>x²+y²=25 memberi y=±√(25−x²); pilih cabang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Menyatakan satu peubah berarti menulis y = φ(x) dari g(x, y) = 0; φ hanya berlaku pada cabang yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih peubah sederhana, selesaikan kendala, tentukan cabang tanda: 2x + 2y = 40 memberi y = 20 − x; x² + y² = 25 memberi y = √(25 − x²) untuk y ≥ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kendala x² + y² = 25 dengan y ≥ 0 memberi y = √(25 − x²) sehingga fungsi sasaran f(x, y) = x + y menjadi f(x) = x + √(25 − x²). Latihan: nyatakan y dari kendala x·y = 12 untuk x &gt; 0 dan tuliskan fungsi sasaran f(x, y) = x + y sebagai fungsi x.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kendala yang dapat diselesaikan aljabar; x³+y³+xy=4 menjadi contoh pembuka Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Memakai manipulasi aljabar Buku 01 Bab 5 dan cabang tanda Buku 01 Bab 4. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 metode substitusi pada masalah berkendala. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan cabang tanda negatif pada akar, sehingga jawaban sah di kuadran lain tidak diperiksa.</p>
</details>
<details>
<summary><h3>C. Menyelesaikan masalah berkendala dengan turunan satu peubah</h3></summary>
<p><strong>Catatan:</strong> Menentukan optimum berkendala melalui substitusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencari optimum dengan substitusi Subbab B dan prosedur Bab 4.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi satu peubah disusun sebagai f(x)=F(x,φ(x))</li>
<li>Selang x yang sah ditentukan dari cabang kendala</li>
<li>Selesaikan f′(x)=0 dan periksa ujung selang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi sasaran terbatas diperoleh setelah kendala dipakai. Optimum berkendala ialah optimum fungsi itu pada selang yang sah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan y = φ(x) ke F, tentukan selang sah x dari cabang kendala, lalu jalankan Bab 4: f = x + y, x² + y² = 25 memberi f(x) = x + √(25 − x²) dan f′(x) = 0 pada x = 5/√2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memaksimumkan x + y dengan kendala x² + y² = 25 memberi x = y = 5/√2 ≈ 3,536 dan nilai terbesar 5√2 ≈ 7,071. Latihan: maksimumkan x·y dengan kendala x + y = 10 untuk x, y &gt; 0.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kendala Subbab B; alternatif Lagrange untuk fungsi yang sulit diturunkan dibahas Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prosedur Bab 4 pada kendala dan membandingkannya dengan metode Lagrange Bab 15. Sumber: Strang &amp; Herman, <em>Calculus Vol. 1</em>, OpenStax (2016), §4.7 langkah metode substitusi. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyelesaikan f′(x) = 0 tanpa memeriksa selang sah, sehingga titik di luar cabang kendala ikut dilaporkan.</p>
</details>
<details>
<summary><h3>D. Pemilihan peubah yang paling murah dinyatakan</h3></summary>
<p><strong>Catatan:</strong> Fokus: membandingkan pilihan penyataan peubah pada kendala yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih penyataan peubah yang menghasilkan fungsi terbatas paling sederhana dan menjelaskan alasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bandingkan turunan fungsi terbatas dari dua pilihan</li>
<li>Kendala x²y = 8 lebih mudah ditulis y = 8/x²</li>
<li>Biaya dinilai dari turunan, suku, dan akar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pilihan murah memberi fungsi terbatas dengan turunan paling sedikit suku dan tanpa akar. Keduanya memberi optimum sama, tetapi biaya hitung berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama coba nyatakan y sebagai fungsi x, lalu coba sebaliknya, kemudian bandingkan bentuk turunannya dan pilih yang lebih sederhana, misalnya kendala x²y = 8 memberi y = 8/x² dengan turunan satu pecahan, sedangkan x = √(8/y) memuat akar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: meminimumkan x + y dengan kendala x²y = 8 memberi y = 8/x² sehingga fungsi terbatasnya x + 8/x² dengan f′(x) = 1 − 16/x³ dan titik kritis x = ∛16 ≈ 2,52. Latihan: pilih penyataan peubah yang paling murah untuk kendala x + y² = 9 pada y ≥ 0.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan hanya soal biaya hitung, bukan keabsahan; kedua pilihan sah jika cabang tanda diperhatikan. Jika sama-sama rumit, gunakan Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Substitusi adalah pilihan, bukan keharusan; bandingkan dengan pengali Lagrange. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 12 pemilihan cara substitusi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Memilih bentuk berakar, padahal pilihan lain memberi pecahan sederhana.</p>
</details>
<details>
<summary><h3>E. Kasus batas: kendala yang tidak dapat diselesaikan terhadap satu peubah</h3></summary>
<p><strong>Catatan:</strong> Fokus: mengenali kendala yang tak dapat dinyatakan sebagai y = φ(x) elementer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali kendala yang tak dapat ditulis sebagai y = φ(x) elementer dan menyatakan perlunya cara lain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>x³ + y³ + xy = 4 tak terselesaikan elementer</li>
<li>Kenali kendala yang hanya dapat diselesaikan implisit</li>
<li>Kasus ini dibahas di Bab 15 dan Buku 07</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kendala g(x, y) = 0 tak elementer bila tak dapat ditulis y = φ(x); hubungan x dan y tetap implisit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Coba selesaikan kendala terhadap tiap peubah; bila keduanya gagal karena persamaan berderajat tinggi atau bercampur, simpulkan substitusi tak dapat dipakai. Contoh: x³ + y³ + xy = 4 gagal diselesaikan untuk y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kendala x³ + y³ + xy = 4 tidak memberi bentuk y = φ(x) yang elementer, sehingga memaksimumkan f = x + y dengan kendala itu tidak dapat dikerjakan lewat substitusi. Latihan: periksa apakah kendala x² + y² + xy = 1 dapat diselesaikan terhadap y, lalu jelaskan jawabannya.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan ini bukan penyelesaian. Pengali Lagrange dibahas di Bab 15; turunan implisitnya merujuk Buku 07 Bab 1.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 dengan alasan Bab 15 diperlukan dan menghubungkan kembali ke Buku 07. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 catatan tentang kendala yang sukar dinyatakan. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengkuadratkan atau memangkatkan kendala dapat memunculkan akar asing yang tak memenuhi kendala asal.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Optimasi dengan Kendala (Pengali Lagrange)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pengali Lagrange sebagai cara menyelesaikan masalah berkendala tanpa harus menyatakan satu peubah dari kendalanya. Perlakuan di sini sengaja dibatasi pada kendala satu persamaan dengan dua peubah dan pada penetapan titik stasioner; penggolongan lengkap dengan matriks Hessian berkait, kendala lebih dari satu, serta penafsiran pengali sebagai harga bayangan menjadi milik Aljabar Linear Buku 18 Bab 8 yang wajib dibaca untuk pemakaian teknis.</p>
<details>
<summary><h3>A. Fungsi Lagrange dan syarat stasionernya</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyusun fungsi Lagrange dan menuliskan tiga syaratnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun fungsi Lagrange dan menuliskan tiga syarat stasioner beserta kendalanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>L(x, y, λ) = f(x, y) − λ(g(x, y) − c)</li>
<li>Syarat Lx = 0, Ly = 0, dan Lλ = 0</li>
<li>λ adalah pengali, bukan peubah keputusan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lagrange: L(x, y, λ) = f(x, y) − λ(g(x, y) − c), untuk g(x, y) = c; stasioner: ∂L/∂x = 0, ∂L/∂y = 0, ∂L/∂λ = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun L dengan mengurangkan kendala yang dipindah ruas; turunkan terhadap x, y, λ dan selesaikan bersama. Contoh: maksimum x·y dengan x + y = 10 memberi L = xy − λ(x + y − 10).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: L = xy − λ(x + y − 10) memberi y − λ = 0, x − λ = 0, dan x + y = 10 sehingga x = y = 5 dan λ = 5. Latihan: susun fungsi Lagrange untuk memaksimumkan x²y dengan kendala x + y = 6.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan berhenti pada fungsi dan syarat; sistem diselesaikan di Subbab B. Syarat orde dua dengan matriks Hessian berkait dibahas di Buku 18 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Memakai turunan parsial Buku 16 Bab 2 dan menjadi alat utama Bab 15. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 12 fungsi Lagrange. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.8.</p>
<h4>Kesalahan umum</h4>
<p>Menulis L = f + λ(g − c), lalu tanpa sadar membalik tanda λ saat menyelesaikan.</p>
</details>
<details>
<summary><h3>B. Menyelesaikan sistem syarat Lagrange pada kendala linear</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyelesaikan sistem Lagrange pada kendala linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyelesaikan sistem Lagrange berkendala linear dengan mengeliminasi pengali dan memeriksa kendala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Eliminasi λ dengan menyamakan turunan parsial</li>
<li>Selesaikan dua persamaan tersisa bersama kendala</li>
<li>Substitusikan jawaban kembali ke kendala asal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Eliminasi pengali: nyatakan λ dari satu persamaan dan substitusikan ke persamaan lain, menyisakan dua persamaan dalam x dan y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan λ dari Lx = 0, substitusikan ke Ly = 0, lalu gunakan kendala. Contoh: maksimum x²y, x + y = 6 memberi 2xy = x², x = 2y, y = 2, x = 4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: maksimum x²y dengan kendala x + y = 6 tercapai di x = 4 dan y = 2 dengan nilai 32 dan λ = 4² = 16. Latihan: minimumkan x² + y² dengan kendala x + 2y = 5.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kendala linear dua peubah; kendala lengkung di Subbab C, lebih dari satu kendala di Buku 18 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Inti hitung Bab 15; memakai sistem linear dari Buku 01 Bab 5. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 12 penyelesaian syarat orde pertama. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.8.</p>
<h4>Kesalahan umum</h4>
<p>Membagi persamaan tanpa memeriksa pembagi nol dapat menghilangkan kasus x = 0 atau y = 0.</p>
</details>
<details>
<summary><h3>C. Kendala lengkung dan penafsiran geometris garis singgung</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyelesaikan kendala lengkung dengan pengali Lagrange.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyelesaikan kendala lengkung dengan Lagrange dan menjelaskan singgungnya kurva sasaran dan kendala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selesaikan sistem Lagrange untuk lingkaran atau hiperbola</li>
<li>Gradien f sejajar gradien g pada titik optimum</li>
<li>Bandingkan hasil dengan metode substitusi Bab 14</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Di optimum berkendala, kurva f(x, y) = k menyinggung g(x, y) = c; setara dengan ∇f = λ∇g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun L dan syarat stasioner, selesaikan dengan bentuk kendala, lalu bandingkan dengan substitusi. Contoh: maksimum x + y, x² + y² = 25 memberi 1 = 2λx dan 1 = 2λy, sehingga x = y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: maksimum x + y pada lingkaran x² + y² = 25 tercapai di x = y = 5/√2 ≈ 3,536 dengan nilai 5√2 ≈ 7,071 dan λ = 1/(2·3,536) ≈ 0,1414. Latihan: maksimumkan x·y dengan kendala x² + y² = 8 dan bandingkan dengan hasil substitusi.</p>
<h4>Batas Cakupan</h4>
<p>Geometri hanya menjadi pemeriksa; kurva tingkat dan gradien lengkap dibahas di Buku 16 dan Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Memverifikasi Bab 14 dan menyiapkan penafsiran λ pada Subbab D. Sumber: Strang &amp; Herman, <em>Calculus Vol. 3</em>, OpenStax (2016), §4.8 penafsiran geometris pengali Lagrange. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.8.</p>
<h4>Kesalahan umum</h4>
<p>Titik stasioner belum tentu optimum; kesejajaran gradien juga terjadi pada minimum atau titik pelana.</p>
</details>
<details>
<summary><h3>D. Makna pengali Lagrange sebagai kepekaan nilai optimum</h3></summary>
<p><strong>Catatan:</strong> Fokus: menafsirkan λ sebagai perubahan perkiraan nilai optimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan λ sebagai perubahan perkiraan nilai optimum saat kendala sedikit dilonggarkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>λ mendekati perubahan optimum per satuan kendala</li>
<li>Terapkan pada pelonggaran kapasitas atau anggaran</li>
<li>Periksa tanda λ sesuai arah pelonggaran kendala</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>λ mendekati laju perubahan optimum f terhadap konstanta kendala c: λ ≈ Δf/Δc untuk perubahan kecil; disebut harga bayangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan pada c dan c + Δc; bandingkan selisih nilai optimum dengan λ pertama. Contoh: maksimum x·y, x + y = 10 memberi λ = 5; kendala 10,2 menaikkan optimum sekitar 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: maksimum x·y dengan kendala x + y = 10 adalah 25 dengan λ = 5; bila anggaran kendala naik menjadi 11, nilai optimumnya 30,25 sehingga per satuan tambahan bernilai sekitar 5,25, berdekatan dengan λ pada titik awal. Latihan: tafsirkan λ = 16 pada masalah x²y dengan kendala x + y = 6 bila kendalanya dinaikkan menjadi 6,1.</p>
<h4>Batas Cakupan</h4>
<p>Hanya perkiraan orde pertama untuk perubahan kecil. Teorema selubung dan bukti formal di Buku 18 Bab 8; penerapan ekonomi lengkap di cabang ekonomi.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan kegunaan λ dan menyambung ke analisis sensitivitas Bab 19. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 12 tafsiran pengali Lagrange. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.8.</p>
<h4>Kesalahan umum</h4>
<p>λ adalah laju perubahan optimum terhadap kendala, bukan nilai optimum; satuannya berbeda.</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik stasioner yang bukan optimum berkendala</h3></summary>
<p><strong>Catatan:</strong> Fokus: menunjukkan syarat Lagrange dapat memberi minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan kemungkinan minimum, maksimum, atau bukan keduanya dan menyatakan perlunya pemeriksaan tambahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada lingkaran, dua titik stasioner dapat berupa maksimum dan minimum</li>
<li>Titik stasioner bisa bukan optimum pada fungsi tak terbatas</li>
<li>Penggolongan memerlukan Hessian berkait Buku 18 Bab 8</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik stasioner berkendala (x, y, λ) memenuhi tiga syarat Lagrange; status optimum perlu pemeriksaan orde kedua dengan Hessian berkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kumpulkan titik stasioner, hitung f di tiap titik, lalu pilih nilai terbesar dan terkecil. Contoh: x + y pada x² + y² = 25 memberi nilai 7,071 dan −7,071 di dua titik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x² + y² = 25, fungsi x + y mempunyai dua titik stasioner, yaitu (3,536; 3,536) dengan nilai 7,071 dan (−3,536; −3,536) dengan nilai −7,071, sehingga yang pertama maksimum dan yang kedua minimum. Latihan: tentukan kedua titik stasioner x·y pada x² + y² = 8 beserta jenisnya.</p>
<h4>Batas Cakupan</h4>
<p>Syarat orde kedua tidak dibuktikan atau diterapkan lengkap. Rujuk Aljabar Linear Buku 18 Bab 8 dan gambaran ekstrem dua peubah di Bab 16 buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 dengan batas cakupan; bab ini berfungsi sebagai jembatan. Sumber: Nocedal &amp; Wright, <em>Numerical Optimization</em> 2e (2006), Bab 12 syarat orde pertama dan orde kedua pada masalah berkendala persamaan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.8.</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik stasioner tanpa membandingkan nilainya dengan titik stasioner lain.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Pengantar Optimasi Multivariabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan gambaran tentang apa yang berubah ketika sasaran optimasi bergantung pada dua peubah bebas: titik kritis menjadi pasangan nilai, dan pemeriksaan jenisnya memerlukan turunan parsial orde dua. Bab ini adalah jembatan, bukan sumber prasyarat: turunan parsial dibangun di Buku 16 dan penggolongan lengkap dengan matriks Hessian menjadi milik Buku 18.</p>
<details>
<summary><h3>A. Fungsi dua peubah dan titik kritisnya</h3></summary>
<p><strong>Catatan:</strong> Fokus: menulis fungsi dua peubah dan syarat titik kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis fungsi sasaran dua peubah dan menyatakan syarat titik kritisnya, fx = fy = 0.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Turunan parsial menurunkan satu peubah, lainnya tetap</li>
<li>Titik kritis memenuhi fx = 0 dan fy = 0 bersama</li>
<li>f = x² + y² − 4x − 6y bertitik kritis (2, 3)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan parsial fx menurunkan f terhadap x dengan y tetap. Titik kritis (x, y) memenuhi fx = 0 dan fy = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan f terhadap x (y tetap) dan y (x tetap), lalu selesaikan bersama. Contoh: f = x² + y² − 4x − 6y memberi fx = 2x − 4 dan fy = 2y − 6; titik kritis (2, 3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x, y) = x² + y² − 4x − 6y mempunyai titik kritis (2, 3) dengan nilai f(2, 3) = −13. Latihan: tentukan titik kritis f(x, y) = x² + 2y² + 2x − 8y.</p>
<h4>Batas Cakupan</h4>
<p>Turunan parsial merujuk Buku 16 Bab 2; jenis titik memerlukan Hessian Buku 18 Bab 8 dan hanya digambarkan di Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Pintu masuk bab; menerapkan pola titik kritis satu peubah dari Bab 1. Sumber: Strang &amp; Herman, <em>Calculus Vol. 3</em>, OpenStax (2016), §4.3 turunan parsial dan §4.7 titik kritis dua peubah. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyelesaikan turunan terhadap x saja membuat daftar titik kritis tidak lengkap.</p>
</details>
<details>
<summary><h3>B. Pembacaan titik kritis pada peta kontur</h3></summary>
<p><strong>Catatan:</strong> Fokus: membaca ekstrem dua peubah melalui peta kontur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali ekstrem dan titik pelana dua peubah dari pola peta kontur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kontur f(x, y) = k menghubungkan nilai fungsi tetap</li>
<li>Peta kontur menunjukkan maksimum, minimum, atau pelana</li>
<li>Kontur x² + y² memusat pada titik minimum</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva kontur memenuhi f(x, y) = k. Kontur maksimum lokal mengecil menuju puncak; titik pelana memiliki kontur seperti dua lembah berhadapan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gambar kontur pada k berbeda, amati arah perubahan nilai, tentukan pusat, lalu bandingkan dengan turunan parsial. Contoh: f = x² + y² berkontur lingkaran berpusat (0, 0), mengecil menuju nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kontur f(x, y) = x² + y² berupa lingkaran yang mengecil menuju titik (0, 0) sehingga titik itu minimum, sedangkan f(x, y) = x² − y² memberi kontur hiperbola dengan titik pelana di (0, 0). Latihan: gambarkan tiga kontur f(x, y) = x² + 4y² dan tentukan jenis titik kritisnya.</p>
<h4>Batas Cakupan</h4>
<p>Kontur hanya menjadi gambaran; kurva tingkat lengkap dan hubungannya dengan gradien dibahas di Buku 16 dan Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Memeriksa Subbab A secara visual; kontur melanjutkan grafik Buku 02 Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.1 peta kontur fungsi dua peubah. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan maksimum dari kontur yang membesar ke luar; arah nilai menentukan jenis titik pusat.</p>
</details>
<details>
<summary><h3>C. Pratinjau uji turunan kedua dengan matriks Hessian</h3></summary>
<p><strong>Catatan:</strong> Fokus: memakai uji turunan kedua dua peubah pada contoh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memakai uji turunan kedua pada contoh dan menyatakan pembuktian serta kasus rumit dibahas di Buku 18.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Turunan parsial orde dua meliputi fxx, fyy, dan fxy</li>
<li>D = fxx·fyy − (fxy)² menentukan aturan tanda</li>
<li>f = x² + y² memberi D = 4 &gt; 0 dan fxx &gt; 0</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>D = fxx·fyy − (fxy)². Jika D &gt; 0 dan fxx &gt; 0: minimum lokal; jika D &gt; 0 dan fxx &lt; 0: maksimum lokal; jika D &lt; 0: titik pelana.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung fxx, fyy, dan fxy, lalu susun D, kemudian terapkan aturan tanda pada titik kritis yang diperiksa, misalnya f = x² + y² − 4x − 6y memberi fxx = 2, fyy = 2, fxy = 0 sehingga D = 4 &gt; 0 dan titik (2, 3) adalah minimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x, y) = x² + y² − 4x − 6y mempunyai D = 4 &gt; 0 dan fxx = 2 &gt; 0 sehingga (2, 3) minimum dengan nilai −13; sedangkan f = x² − y² memberi D = −4 &lt; 0 sehingga (0, 0) titik pelana. Latihan: periksa jenis titik kritis f(x, y) = x² + 2y² + 2x − 8y.</p>
<h4>Batas Cakupan</h4>
<p>Tanpa bukti atau kasus D = 0; Hessian lengkap dan banyak kendala di Aljabar Linear Buku 18 Bab 8, optimasi skala besar di Ilmu Komputer Buku 33.</p>
<h4>Keterkaitan</h4>
<p>Pratinjau penutup Bab 16; bab ini jembatan sesuai Batas Cakupan buku. Sumber: Nocedal &amp; Wright, <em>Numerical Optimization</em> 2e (2006), Bab 2 syarat orde kedua pada optimasi tanpa kendala. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.7.</p>
<h4>Kesalahan umum</h4>
<p>D &gt; 0 tidak selalu berarti maksimum; jenisnya juga ditentukan tanda fxx.</p>
</details>
<details>
<summary><h3>D. Membandingkan optimasi satu peubah dan dua peubah</h3></summary>
<p><strong>Catatan:</strong> Fokus: membedakan optimasi satu dan dua peubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan optimasi satu dan dua peubah serta menyatakan alat yang tetap berlaku atau tidak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik kritis berupa satu bilangan atau pasangan bilangan</li>
<li>Fungsi sasaran dan pemeriksaan batas tetap berlaku</li>
<li>Uji turunan pertama berbasis selang tidak berlaku</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Optimasi satu peubah mencari x, dua peubah mencari (x, y). Konsep maksimum lokal dan global sama, tetapi uji dua peubah berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan jumlah peubah keputusan dan alat yang sesuai; periksa apakah daerah layak berupa selang atau bidang. Contoh: kotak bervolume tetap menjadi satu peubah setelah kendala dipakai; dua ukuran bebas menjadi dua peubah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memaksimumkan x·y dengan kendala x + y = 10 dapat dikerjakan sebagai satu peubah lewat substitusi atau sebagai dua peubah lewat Lagrange, dan keduanya memberi jawaban x = y = 5. Latihan: sebutkan dua masalah pada bab ini yang tetap dapat diselesaikan sebagai satu peubah beserta alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan hanya menyangkut pilihan alat; optimasi dua peubah tanpa kendala dan dengan lebih dari satu kendala dibahas di Buku 18 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 14 sampai Bab 16 dan mengarahkan pembaca ke Buku 18. Sumber: Boyd &amp; Vandenberghe, <em>Convex Optimization</em> (2004), Bab 1 perbandingan masalah optimasi menurut jumlah peubah keputusan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.7.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan uji turunan pertama berbasis selang; masalah dua peubah tak memiliki satu selang untuk diuji.</p>
</details>
<details>
<summary><h3>E. Kasus batas: titik kritis dua peubah yang tidak menghasilkan nilai ekstrem</h3></summary>
<p><strong>Catatan:</strong> Contoh titik kritis dua peubah yang bukan ekstrem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali titik pelana dan memeriksanya melalui dua arah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>f(x, y) = x² − y² memiliki titik pelana di (0, 0)</li>
<li>Sepanjang sumbu x fungsi minimum, sepanjang y maksimum</li>
<li>Satu titik dapat berperilaku berbeda menurut arah pendekatan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik pelana ialah titik kritis, bukan maksimum/minimum; fungsi naik satu arah dan turun arah lain. Namanya dari pelana kuda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan titik kritis, periksa nilai fungsi pada dua garis lurus yang melewatinya, lalu bandingkan. Contoh: f = x² − y² memberi minimum sepanjang sumbu x dan maksimum sepanjang sumbu y di (0, 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x, y) = x² − y² mempunyai titik pelana di (0, 0) karena f(x, 0) = x² mencapai minimum di x = 0 sedangkan f(0, y) = −y² mencapai maksimum di y = 0. Latihan: periksa titik kritis f(x, y) = xy dan sebutkan jenisnya.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan titik pelana saja; penggolongan dan bentuk permukaannya dibahas di Buku 18 Bab 8 dan Buku 16 Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16: uji turunan kedua dua peubah memakai penentu D, tidak seperti uji satu peubah. Sumber: Strang &amp; Herman, <em>Calculus Vol. 3</em>, OpenStax (2016), §4.7 titik pelana fungsi dua peubah. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik kritis dua peubah ekstrem karena turunan parsial nol; titik pelana disebut maksimum.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Optimasi Numerik: Metode Newton dan Sekan</h2></summary>
<p><strong>Catatan:</strong> Bab ini berpindah dari penyelesaian eksak ke hampiran berulang: titik kritis yang tidak dapat diselesaikan secara aljabar dicari dengan pendekatan garis singgung (Newton) atau dengan pendekatan garis potong (sekan). Penekanannya pada susunan langkah, kriteria berhenti, dan cara mengenali kegagalan, bukan pada pembuktian laju konvergensi yang menjadi bahan analisis numerik lanjut.</p>
<details>
<summary><h3>A. Masalah yang menuntut penyelesaian numerik</h3></summary>
<p><strong>Catatan:</strong> Mengenali titik kritis yang tak dapat dicari secara eksak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali titik kritis yang tak eksak dan alasan perlunya pendekatan berulang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi tertentu tidak memiliki titik kritis berbentuk tertutup</li>
<li>f′(x) = x⁵ − x − 1 tak memiliki akar sederhana</li>
<li>Jawaban numerik selalu disertai batas ketelitian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penyelesaian numerik ialah hampiran dari langkah berulang hingga batas ketelitian terpenuhi, bukan nilai eksak; galat dapat diperkirakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Coba selesaikan secara aljabar; jika tak elementer, tentukan batas ketelitian dan pilih metode berulang. Contoh: akar x⁵ − x − 1 = 0 dicari dengan batas 10⁻⁶.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: persamaan x⁵ − x − 1 = 0 tidak dapat diselesaikan dengan rumus akar sederhana, sehingga pendekatan berulang diperlukan dan jawabannya dilaporkan sebagai x ≈ 1,167304 dengan galat. Latihan: sebutkan mengapa x³ − 2x − 5 = 0 juga menuntut pendekatan serupa.</p>
<h4>Batas Cakupan</h4>
<p>Belum membahas penyelesaian; metode ada di Subbab B sampai D, sedangkan galat formal di analisis numerik lanjut.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab D Bab 4 tentang solusi tanpa bentuk tertutup dan polinomial Buku 01 Bab 6. Sumber: Burden dkk., <em>Numerical Analysis</em> 10e (2016), Bab 2 pengantar penyelesaian persamaan tak linear. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.8.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan pendekatan sebagai eksak tanpa batas ketelitian, sehingga hasil tampak terlalu tepat.</p>
</details>
<details>
<summary><h3>B. Metode Newton berdasarkan garis singgung</h3></summary>
<p><strong>Catatan:</strong> Menjalankan metode Newton dan menyusun rumus perulangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan dan menjalankan rumus Newton dari garis singgung pada titik tebakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus xn+1 = xn − f(xn)/f′(xn) diturunkan dari garis singgung</li>
<li>Tiga langkah f(x) = x² − 2 dimulai dari tebakan 1</li>
<li>Periksa hasil dengan menghitung f(xn) pada langkah akhir</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Newton mengulang xn+1 = xn − f(xn)/f′(xn), titik potong garis singgung di xn dengan sumbu x; untuk titik kritis, terapkan pada f′.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tetapkan tebakan awal x₀, lalu hitung f(xn) dan f′(xn), kemudian susun xn+1 dengan rumus perulangan dan ulangi sampai selisih dua langkah kecil, misalnya f(x) = x² − 2 memberi x₁ = 1,5 dan x₂ ≈ 1,4167.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: mencari akar f(x) = x² − 2 dari x₀ = 1 memberi x₁ = 1,5, x₂ ≈ 1,41667, dan x₃ ≈ 1,41422 yang sudah dekat √2 ≈ 1,414214. Latihan: jalankan tiga langkah metode Newton untuk f(x) = x³ − 2 dari x₀ = 1.</p>
<h4>Batas Cakupan</h4>
<p>Metode dipakai tanpa analisis laju; konvergensi kuadratik dan akar berganda dibahas di Burden Bab 2.4.</p>
<h4>Keterkaitan</h4>
<p>Memakai turunan Buku 04 Bab 2 dan garis singgung Buku 04 Bab 4; hasil dipakai Subbab C sampai E. Sumber: Burden dkk., <em>Numerical Analysis</em> 10e (2016), Bab 2.3 metode Newton. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.8.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membagi dengan f′(xn), sehingga nilai tetap, atau memakai f, bukan f′, sebagai pembagi.</p>
</details>
<details>
<summary><h3>C. Metode sekan sebagai pengganti turunan</h3></summary>
<p><strong>Catatan:</strong> Menjalankan sekan saat turunan mahal atau tidak tersedia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan sekan dan membedakannya dari metode Newton.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus sekan xn+1 = xn − f(xn)(xn − xn−1)/(f(xn) − f(xn−1))</li>
<li>Sekan memerlukan dua tebakan awal, Newton hanya satu</li>
<li>Gunakan contoh Subbab B yang sama untuk perbandingan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sekan menghampiri turunan dengan hasil bagi beda hingga dua titik terakhir; tak perlu f′ dan memakai nilai awal x₀ dan x₁.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tetapkan dua tebakan awal, lalu hitung f di keduanya, kemudian susun xn+1 dengan rumus sekan dan ulangi, misalnya f(x) = x² − 2 dari x₀ = 1 dan x₁ = 2 memberi x₂ ≈ 1,3333.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: akar f(x) = x² − 2 dari x₀ = 1 dan x₁ = 2 memberi x₂ ≈ 1,33333, x₃ ≈ 1,40000, dan x₄ ≈ 1,41463, lebih lambat daripada Newton tetapi tanpa memerlukan turunan. Latihan: jalankan dua langkah metode sekan untuk f(x) = x³ − 2 dari x₀ = 1 dan x₁ = 2.</p>
<h4>Batas Cakupan</h4>
<p>Laju hanya dibandingkan kualitatif; orde sekan 1,618 dan Newton 2 tidak dibuktikan, tetapi dibahas di Burden Bab 2.4.</p>
<h4>Keterkaitan</h4>
<p>Alternatif saat f′ sukar dihitung; melanjutkan Subbab B dan memakai hasil bagi beda hingga Buku 01 Bab 23. Sumber: Burden dkk., <em>Numerical Analysis</em> 10e (2016), Bab 2.3 metode sekan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.8.</p>
<h4>Kesalahan umum</h4>
<p>Satu tebakan saja membuat sekan tak berjalan; urutan pengurangan terbalik membalik tanda.</p>
</details>
<details>
<summary><h3>D. Kriteria berhenti dan tafsiran galat</h3></summary>
<p><strong>Catatan:</strong> Menetapkan kriteria berhenti dan melaporkan hampiran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan kapan perulangan berhenti dan melaporkan hampiran beserta galatnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kriteria: selisih langkah, besar f(xn), dan batas langkah</li>
<li>Selisih langkah terkait galat sebenarnya yang tak diketahui</li>
<li>Laporkan hasil akhir beserta batas ketelitiannya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kriteria berhenti mengakhiri perulangan, misalnya |xn+1 − xn| &lt; ε, dengan ε batas ketelitian. Selisih langkah hanya perkiraan galat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan ε dan jumlah langkah maksimum; ulangi sampai syarat terpenuhi, lalu laporkan hasil dan jumlah langkah. Contoh: akar x² − 2 dari x₀ = 1 dengan ε = 10⁻⁶ dan syarat |xₙ₊₁ − xₙ| &lt; ε berhenti setelah lima langkah di x₅ ≈ 1,414214.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada pencarian akar x² − 2 dari x₀ = 1 dengan ε = 10⁻⁶, selisih |x₄ − x₃| ≈ 2,1 × 10⁻⁶ masih melebihi ε sehingga perulangan berhenti di x₅ ≈ 1,414214 dengan selisih |x₅ − x₄| ≈ 1,6 × 10⁻¹² dan galat terhadap √2 di bawah 10⁻¹². Latihan: tentukan banyaknya langkah yang diperlukan bila ε = 10⁻³ pada soal yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Galat dibahas praktis; batas formal dan orde konvergensi di analisis numerik lanjut, galat pembulatan di Buku 08 Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menutup metode Subbab B dan C dengan syarat praktis, termasuk metode gradien Bab 18. Sumber: Nocedal &amp; Wright, <em>Numerical Optimization</em> 2e (2006), Bab 3 kriteria berhenti pada algoritme iteratif. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.8.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti saat dua langkah sama meski fungsi belum mendekati nol; kegagalan lalu dianggap berhasil.</p>
</details>
<details>
<summary><h3>E. Kasus batas: kegagalan metode Newton pada turunan nol dan tebakan jauh</h3></summary>
<p><strong>Catatan:</strong> Mengenali dua penyebab kegagalan metode Newton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali kegagalan Newton saat f′(xn) = 0 atau tebakan awal terlalu jauh dan menentukan tindakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika f′(xn) = 0, perhitungan gagal karena pembagian nol</li>
<li>f(x) = x³ − x − 1 dari tebakan 1/√3 gagal karena f′ = 0</li>
<li>Ganti tebakan awal atau gunakan metode yang lebih aman</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Newton gagal jika f′(xn) = 0 atau iterasi berayun jauh dari akar; konvergensi tak dijamin untuk sembarang tebakan awal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa f′ di sekitar tebakan awal; jika ada titik f′ = 0 di dekatnya, pilih tebakan lain. Pantau f(xn), hentikan bila membesar. Contoh: f(x) = x³ − x − 1, x₀ = 1,5 konvergen ke 1,3247; x₀ = 0,5774 hampir gagal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ − x − 1 mempunyai akar real tunggal x ≈ 1,3247; tebakan awal x₀ = 1,5 konvergen cepat ke 1,3247, sedangkan tebakan awal x₀ = 0,5774 dekat titik kritis x = 1/√3 membuat f′(x₀) ≈ 0 sehingga garis singgung nyaris mendatar dan langkahnya melompat jauh. Latihan: jelaskan mengapa tebakan awal 0 pada f(x) = x³ − 3x gagal dipakai pada metode Newton.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengenali penyebab; syarat konvergensi dan metode bagi dua dibahas di Burden Bab 2.1 dan Bab 2.4.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 dan menjelaskan metode gradien Bab 18 yang tidak memerlukan turunan kedua. Sumber: Burden dkk., <em>Numerical Analysis</em> 10e (2016), Bab 2.3 kasus kegagalan metode Newton. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.8.</p>
<h4>Kesalahan umum</h4>
<p>Memakai iterasi berayun sebagai jawaban meski belum menuju akar; selisih langkah kecil mungkin kebetulan.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Optimasi Numerik: Metode Gradien</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara mencari nilai terbaik dengan bergerak ke arah turun atau naik yang paling curam, yaitu metode gradien. Perlakuan di sini berupa pratinjau: rumus langkah, pemilihan besar langkah, dan kondisi penghentian dibahas sampai dapat dijalankan dengan tangan; analisis konvergensi, pemilihan laju belajar yang adaptif, dan penerapan pada jaringan syaraf menjadi milik Ilmu Komputer Buku 33 Bab 19.</p>
<details>
<summary><h3>A. Gagasan langkah menurun berdasarkan tanda turunan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan logika dan aturan tanda metode gradien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan gerak gradien menuju nilai fungsi yang lebih rendah beserta aturan tandanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>f′ &gt; 0: ke kiri; f′ &lt; 0: ke kanan</li>
<li>Langkah xn+1 = xn − α f′(xn), dengan α sebagai besar langkah</li>
<li>Tiga langkah f(x) = x², α = 0,1, dari x₀ = 4</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metode gradien menurun mengulang xn+1 = xn − α f′(xn), α &gt; 0 sebagai laju belajar/besar langkah. Untuk dua peubah, f′ diganti ∇f.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan titik awal dan langkah, hitung f′, lalu ulangi rumus langkah sampai perubahan fungsi kecil. Contoh: f(x) = x², f′(x) = 2x; α = 0,1, x₀ = 4 memberi x₁ = 3,2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² dengan α = 0,1 dari x₀ = 4 memberi x₁ = 3,2, x₂ = 2,56, dan x₃ = 2,048, sehingga nilainya mengecil menuju nol. Latihan: jalankan tiga langkah pada f(x) = x² dari x₀ = 2 dengan α = 0,25.</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk satu peubah; dua peubah hanya disebut, penerapan skala besar dibahas di Ilmu Komputer Buku 33.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan uji turunan pertama Bab 2 untuk menentukan arah dan menyiapkan Subbab B sampai E. Sumber: Nocedal &amp; Wright, <em>Numerical Optimization</em> 2e (2006), Bab 3 metode penurunan tercuram. Pembanding: Boyd &amp; Vandenberghe, <em>Convex Optimization</em> (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Membalik tanda langkah hingga fungsi naik, misalnya xn+1 = xn + αf′(xn) saat mencari minimum.</p>
</details>
<details>
<summary><h3>B. Pengaruh besar langkah terhadap gerak perulangan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dampak beberapa besar langkah gradien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan besar langkah dan menjelaskan akibat nilai terlalu kecil, tepat, atau besar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>α = 0,1 menurunkan nilai perlahan tetapi pasti</li>
<li>Pada f(x) = x², α = 1 membuat nilai berayun</li>
<li>α = 1,1 membuat iterasi menjauh dari titik minimum</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Besar langkah α: terlalu kecil memperlambat, terlalu besar membuat iterasi berayun/menjauh; nilai tepat cepat menuju minimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih beberapa α, jalankan perulangan tiga langkah tiap nilai, lalu bandingkan deret. Contoh: f(x) = x², x₀ = 4 memberi deret menurun pada α = 0,1, berayun 4 dan −4 pada α = 1, serta membesar pada α = 1,1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada f(x) = x² dari x₀ = 4, α = 1 menghasilkan 4, −4, 4, −4 yang tidak pernah menuju nol, sedangkan α = 1,1 menghasilkan 4, −4,8, 5,76 yang makin besar. Latihan: tentukan nilai α terbesar pada f(x) = x² dari x₀ = 4 yang masih membuat perulangannya menuju nol.</p>
<h4>Batas Cakupan</h4>
<p>Batas α hanya dicoba secara numerik; penurunan analitis dan pemilihan α adaptif dibahas di Ilmu Komputer Buku 33 Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan gradien tak selalu berhasil, seperti kegagalan Newton pada Bab 17 Subbab E. Sumber: Boyd &amp; Vandenberghe, <em>Convex Optimization</em> (2004), Bab 9 pemilihan besar langkah pada metode gradien. Pembanding: Nocedal &amp; Wright, <em>Numerical Optimization</em> 2e (2006), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Memperbesar langkah demi percepatan tanpa memeriksa hasil, hingga iterasi menjauh dari jawaban.</p>
</details>
<details>
<summary><h3>C. Metode gradien pada fungsi dua peubah</h3></summary>
<p><strong>Catatan:</strong> Menjalankan langkah gradien untuk fungsi dua peubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan metode gradien dua peubah dengan mengubah kedua koordinat menurut gradien.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah vektor: (x, y) menjadi (x − α fx, y − α fy)</li>
<li>Dua langkah f(x, y) = x² + y² dari titik (3, 4)</li>
<li>Arah gerak tegak lurus terhadap garis kontur</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gradien dua peubah ialah (fx, fy). Gradien menurun mengubah (x, y) menjadi (x − α fx, y − α fy), menggerakkan kedua koordinat sekaligus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama hitung fx dan fy di titik berjalan, lalu susun titik baru dengan mengurangkan α kali komponen gradien, kemudian ulangi, misalnya f = x² + y² dari (3, 4) dengan α = 0,1 memberi (3 − 0,6; 4 − 0,8) = (2,4; 3,2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x, y) = x² + y² dari (3, 4) dengan α = 0,1 memberi (2,4; 3,2) lalu (1,92; 2,56), dan panjang gradien awalnya 10 karena √(6² + 8²) = 10. Latihan: jalankan dua langkah metode gradien pada f(x, y) = x² + 4y² dari titik (2, 1) dengan α = 0,1.</p>
<h4>Batas Cakupan</h4>
<p>Hanya dua langkah manual; penggolongan titik kritis memakai pratinjau Bab 16 dan dibahas tuntas di Buku 18 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Subbab A ke dua peubah dengan turunan parsial Buku 16 Bab 2. Sumber: Nocedal &amp; Wright, <em>Numerical Optimization</em> 2e (2006), Bab 3 metode gradien pada beberapa peubah. Pembanding: Boyd &amp; Vandenberghe, <em>Convex Optimization</em> (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menggerakkan hanya satu koordinat per langkah, sehingga iterasi tak mengikuti arah gradien sebenarnya.</p>
</details>
<details>
<summary><h3>D. Kondisi penghentian dan pemantauan penurunan nilai</h3></summary>
<p><strong>Catatan:</strong> Menghentikan perulangan gradien dengan memantau penurunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan penghentian gradien dari penurunan fungsi dan besar gradien serta melaporkan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penanda berhenti: besar gradien, penurunan fungsi, jumlah langkah</li>
<li>Catat nilai fungsi tiap langkah sebagai bukti penurunan</li>
<li>Laporkan hasil, jumlah langkah, dan sisa besar gradien</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kondisi penghentian gradien, misalnya |f′| &lt; ε atau selisih nilai fungsi antar-langkah &lt; ε. Sisa gradien menandai kedekatan ke titik kritis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan ε; catat gradien dan nilai fungsi tiap langkah; hentikan bila salah satu syarat terpenuhi. Contoh f(x) = x², α = 0,25, x₀ = 4: |f′| berturut-turut 8; 4; 2; 1; 0,5; 0,25, maka |f′| &lt; 0,5 terpenuhi pada langkah kelima.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x² dengan α = 0,5 dari x₀ = 4 memberi deret 4 → 0 → 0 sehingga berhenti pada langkah kedua dengan sisa besar gradien nol. Latihan: tentukan langkah berhenti bila ε = 0,1 pada f(x) = x² dengan α = 0,25 dari x₀ = 2.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria praktis; jaminan batas galat dan analisis laju dibahas di Ilmu Komputer Buku 33 Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Memakai kriteria berhenti Bab 17 Subbab D dan menutup rangkaian metode numerik buku ini. Sumber: Burden dkk., <em>Numerical Analysis</em> 10e (2016), Bab 2.4 kriteria penghentian dan tafsiran galat. Pembanding: Boyd &amp; Vandenberghe, <em>Convex Optimization</em> (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti setelah jumlah langkah tetap tanpa memeriksa gradien; titik itu belum tentu dekat titik kritis.</p>
</details>
<details>
<summary><h3>E. Kasus batas: perulangan yang berhenti di titik pelana</h3></summary>
<p><strong>Catatan:</strong> Gradien dapat berhenti di titik pelana karena gradien nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa metode gradien dapat berhenti di titik pelana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>f(x, y) = x² − y² bergradien nol di (0, 0), bukan optimum</li>
<li>Ada arah gerak yang justru menaikkan nilai fungsi</li>
<li>Gradien nol adalah syarat perlu, bukan syarat cukup</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik pelana bergradien nol, bukan maksimum/minimum. Gradien menurun berhenti karena tak mendeteksi arah turun, meski nilainya bukan terbaik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek gradien di titik berhenti; bila nol, uji jenis titik via turunan kedua; jika pelana, ubah titik awal. Contoh f(x, y) = x² − y², dari (0,1; 0,1): menjauh dari sumbu x pada arah y, tetapi mendekati sumbu y (menuju titik pelana) pada arah x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x, y) = x² − y² mempunyai gradien nol di (0, 0) sehingga perulangan berhenti di sana, padahal titik itu bukan optimum karena nilainya dapat dibesarkan dengan menambah y. Latihan: jelaskan mengapa titik awal (0, 0) pada fungsi itu membuat metode gradien berhenti seketika.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengenali berhenti palsu; penggolongan lengkap dan cara keluar dari pelana dibahas di Ilmu Komputer Buku 33 dan Buku 18 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 18, menyatukan Bab 16 Subbab E: gradien nol belum tentu optimum. Sumber: Boyd &amp; Vandenberghe, <em>Convex Optimization</em> (2004), Bab 4 syarat titik stasioner dan perangkap titik pelana. Pembanding: Nocedal &amp; Wright, <em>Numerical Optimization</em> 2e (2006), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik berhenti sebagai jawaban hanya karena gradien nol, tanpa memeriksa jenis titiknya.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Kasus Batas dan Analisis Sensitivitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji ketahanan jawaban optimasi: seberapa besar jawaban berubah ketika parameter model bergeser, kapan jawaban berpindah dari titik kritis ke batas, dan kapan jawaban tidak ada sama sekali. Alat yang dipakai tetap turunan; analisis statistik atas ketidakpastian parameter tidak dibahas dan menjadi bahan cabang Statistika.</p>
<details>
<summary><h3>A. Analisis sensitivitas dengan menurunkan jawaban terhadap parameter</h3></summary>
<p><strong>Catatan:</strong> Fokus: mengukur perubahan optimum saat satu parameter berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengukur perubahan jawaban optimum dengan menurunkan titik optimum terhadap parameter.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tulis titik optimum sebagai fungsi parameter, misalnya x*(k)</li>
<li>Turunkan x*(k) terhadap k untuk mengukur kepekaan</li>
<li>Terapkan pada biaya bahan dan kendala keliling</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Analisis sensitivitas mengukur perubahan optimum saat parameter bergeser, melalui turunan dx*/dk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama tulis titik optimum sebagai fungsi parameter, lalu turunkan terhadap parameter, kemudian hitung nilainya pada parameter yang berlaku, misalnya meminimumkan A = 2s² + 4V/s memberi s* = V^{1/3} sehingga ds*/dV = (1/3)V^{−2/3}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada kemasan bervolume V, titik optimum s* = V^(1/3); bila V = 1.000 cm³ maka s* = 10 cm dan kenaikan volume sebesar 1 cm³ hanya menaikkan s* sekitar 0,0033 cm. Latihan: hitung kepekaan s* terhadap V pada V = 512 cm³.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada satu parameter dan fungsi sederhana; banyak parameter, matriks, dan ketidakpastian dibahas di Statistika dan Buku 18 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Memakai pengali Lagrange Bab 15 Subbab D sebagai pembanding, dan menjadi alat utama Bab 19. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 9 analisis statika komparatif. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut model tidak sensitif karena perubahan kecil, tanpa menghitung turunan parameter.</p>
</details>
<details>
<summary><h3>B. Pergeseran jawaban dari titik kritis ke batas</h3></summary>
<p><strong>Catatan:</strong> Fokus: menentukan ambang parameter saat jawaban berpindah dari titik kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan dan menyatakan ambang perpindahan jawaban dari titik kritis interior ke batas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas tinggi kemasan mulai aktif pada nilai H tertentu</li>
<li>Tentukan ambang H saat jawaban berpindah ke batas</li>
<li>Nyatakan kesimpulan untuk kedua daerah perilaku</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter ambang ialah nilai saat optimum berpindah jenis: di bawahnya interior, di atasnya di batas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari jawaban tanpa batas sebagai fungsi parameter; tentukan parameter saat jawaban menyentuh batas; bandingkan nilai batas untuk parameter di atasnya. Contoh kemasan 1.000 cm³: tinggi 10 cm, ambang H = 10 cm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada kemasan bervolume 1.000 cm³, batas tinggi H mulai aktif pada H = 10 cm; untuk H ≥ 10 cm jawabannya interior dengan s ≈ 10 cm, sedangkan untuk H &lt; 10 cm jawabannya di batas dengan s = √(1000/H). Latihan: tentukan ambang batas tinggi untuk volume 512 cm³.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada satu batas sederhana; beberapa batas aktif bersamaan memerlukan syarat komplementer di Buku 18 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pemeriksaan batas pada Bab 7, Bab 9, dan Bab 13 dalam satu kerangka. Sumber: Nocedal &amp; Wright, <em>Numerical Optimization</em> 2e (2006), Bab 12 kendala aktif dan pengaruhnya pada penyelesaian. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan jawaban batas sebagai interior, sehingga kendala aktif tidak diketahui.</p>
</details>
<details>
<summary><h3>C. Jawaban yang tidak ada dan daerah layak kosong</h3></summary>
<p><strong>Catatan:</strong> Fokus: menunjukkan penyebab masalah optimasi tidak mempunyai jawaban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan penyebab masalah optimasi tanpa jawaban dan menyatakan kesimpulan tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga sebab: daerah layak kosong, tak terbatas, atau optimum tak tercapai</li>
<li>Contoh tabung bervolume besar dengan bahan terbatas</li>
<li>Sebutkan penyebabnya, bukan hanya ketiadaan jawaban</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah tanpa jawaban tak memiliki optimum pada daerah layak: daerah kosong, fungsi tak terbatas, atau nilai terbaik hanya didekati.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek titik pemenuh semua kendala; cek batas nilai fungsi di daerah layak; nyatakan sebab jawaban tiada. Contoh tabung volume 10.000 cm³, bahan paling banyak 500 cm²: mustahil dibuat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tabung bervolume 10.000 cm³ memerlukan bahan paling sedikit 6π(10.000/(2π))^(2/3) ≈ 2.569 cm² pada keadaan optimum, sehingga batas bahan 500 cm² membuat daerah layaknya kosong. Latihan: periksa apakah kotak bervolume 1.000 cm³ dengan bahan paling banyak 400 cm² dapat dibuat.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menandai tiga sebab; daerah layak sebagai sistem pertidaksamaan dibahas di Buku 01 Bab 2 dan Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menutup pemeriksaan jawaban dan menjadi pemeriksaan pertama sebelum optimasi. Sumber: Boyd &amp; Vandenberghe, <em>Convex Optimization</em> (2004), Bab 4 daerah layak kosong dan ketakterbatasan masalah. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan titik kritis meski tak memenuhi semua kendala, sehingga tak dapat dilaksanakan.</p>
</details>
<details>
<summary><h3>D. Ketahanan hasil terhadap galat pembulatan</h3></summary>
<p><strong>Catatan:</strong> Fokus: menjelaskan hilangnya ketelitian optimum akibat pembulatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan dampak pembulatan dan menguji ketahanan jawaban dengan sedikit mengubah masukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi umumnya datar di dekat titik optimum</li>
<li>Fungsi kuadrat berubah sedikit di sekitar puncak</li>
<li>Uji ketahanan dengan mengubah masukan satu persen</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketahanan hasil: jawaban sedikit berubah saat masukan berubah sedikit. Fungsi datar menjaga nilai optimum, meski titik optimum bergeser jauh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama ubah satu angka masukan sebesar satu persen, lalu hitung ulang jawaban, kemudian bandingkan kedua hasilnya, misalnya laba maksimum pada model permintaan linear berubah kurang dari satu persen ketika biaya per unit naik satu persen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada π(q) = −0,5q² + (20 − c)q − 10, kenaikan biaya c dari 3 menjadi 3,03 menggeser q* = 20 − c dari 17 menjadi 16,97 dan menurunkan laba maksimum dari 134,5 menjadi 133,99 (turun sekitar 0,51). Latihan: periksa ketahanan q optimum bila biaya per unit turun satu persen.</p>
<h4>Batas Cakupan</h4>
<p>Hanya pemeriksaan berangka; pembuktian analisis galat dan galat pembulatan desimal dibahas di Buku 08 Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan optimasi dengan galat Buku 08 dan menutup pemeriksaan ketahanan Bab 19. Sumber: Burden dkk., <em>Numerical Analysis</em> 10e (2016), Bab 1.2 galat pembulatan dan kepekaan hasil. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut jawaban tidak tahan saat nilai berubah, tanpa membandingkannya dengan perubahan masukan.</p>
</details>
<details>
<summary><h3>E. Laporan sensitivitas: menyusun kesimpulan yang dapat diperiksa</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyusun laporan singkat hasil analisis sensitivitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu melaporkan parameter yang diuji, besar pergeseran, dan tindakan yang disarankan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laporan memuat parameter uji, pergeseran, dan tindakan</li>
<li>Contoh pada model keuntungan Bab 9 dan kemasan Bab 13</li>
<li>Pastikan setiap angka laporan dapat ditelusuri ke hitungan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laporan sensitivitas mencatat parameter awal/uji, jawaban keduanya, dan kesimpulan perbandingan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan parameter uji dan rentangnya; catat jawaban tiap nilai; simpulkan tindakan aman. Contoh biaya per unit boleh naik sampai 4 sebelum laba puncak turun di bawah batas rencana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada π(q) = −0,5q² + (20 − c)q − 10 dengan c biaya per unit, q* = 20 − c sehingga kenaikan c sebesar 1 (dari 3 ke 4) menurunkan q* sebesar 1 unit (dari 17 ke 16) dan menurunkan laba maksimum dari 134,5 menjadi 118 (turun 16,5). Latihan: susun laporan sensitivitas untuk kemasan bervolume tetap terhadap perubahan volume sebesar lima persen.</p>
<h4>Batas Cakupan</h4>
<p>Laporan kualitatif dan berangka sederhana; statistik dan selang kepercayaan atas ketidakpastian dibahas di cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 19 dan menyiapkan laporan studi kasus terpadu pada Bab 20. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.4 penafsiran hasil optimasi pada konteks terapan. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan tindakan tanpa angka parameter uji, sehingga tak dapat diperiksa ulang.</p>
</details>
</details>
<details>
<summary><h2>Bab 20: Verifikasi, Kesalahan Umum, dan Studi Kasus Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh alat buku dalam satu prosedur pemeriksaan jawaban, yaitu memeriksa daerah layak, memeriksa jenis titik, memeriksa kewajaran satuan, dan memeriksa ketahanan hasil. Penutupnya satu studi kasus terpadu yang menuntut tiga alat sekaligus: prosedur selang tertutup, optimasi berkendala, dan analisis sensitivitas.</p>
<details>
<summary><h3>A. Empat pemeriksaan wajib atas setiap jawaban optimasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: menjalankan empat pemeriksaan berurutan atas jawaban optimasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan empat pemeriksaan berurutan dan menyatakan lulus atau tidak pada tiap pemeriksaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daerah layak: titik jawaban memenuhi semua kendala</li>
<li>Jenis titik: maksimum atau minimum menurut uji; satuan dan tanda juga masuk akal</li>
<li>Ketahanan: jawaban tetap bertahan saat parameter sedikit berubah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Verifikasi jawaban ialah empat pemeriksaan berurutan setelah memperoleh jawaban untuk menemukan kesalahan sebelum pelaporan; semuanya wajib.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Masukkan titik jawaban ke semua kendala; uji jenisnya dengan turunan sesuai; cek satuan dan tanda; ulangi dengan parameter digeser sedikit. Contoh jawaban q = 17 pada model Bab 9 lulus keempat pemeriksaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jawaban q = 17 pada π(q) = −0,5q² + 17q − 10 lulus pemeriksaan daerah layak bila kapasitas mencukupi, lulus pemeriksaan jenis karena π″ = −1 &lt; 0, lulus pemeriksaan satuan karena q bersatuan unit, dan lulus pemeriksaan ketahanan karena pergeseran biaya satu persen (c dari 3 ke 3,03) hanya menggeser q* sekitar 0,03 unit. Latihan: jalankan keempat pemeriksaan pada jawaban x = 2 untuk f(x) = x + 4/x.</p>
<h4>Batas Cakupan</h4>
<p>Memeriksa jawaban yang sudah diperoleh, bukan memperbaiki model; ketidakpastian statistik tidak termasuk dan dibahas di cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Merangkum alat Bab 1 sampai Bab 19; daftar periksa seluruh buku, termasuk studi kasus Subbab E. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 pemeriksaan kewajaran jawaban. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa satuan lalu menyatakan benar, padahal titiknya mungkin titik belok.</p>
</details>
<details>
<summary><h3>B. Galeri kesalahan pemodelan yang paling sering terjadi</h3></summary>
<p><strong>Catatan:</strong> Fokus: mengenali lima kesalahan pemodelan beserta tanda-tandanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali dan memperbaiki lima kesalahan pemodelan sebelum perhitungan dimulai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sasaran masih dua peubah; kendala keliru dijadikan sasaran</li>
<li>Daerah layak terlalu lebar atau satuan sentimeter dan meter tercampur</li>
<li>Tanda pertidaksamaan terbalik saat kendala dipindah ruas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesalahan pemodelan terjadi pada fungsi sasaran, kendala, atau daerah layak; uji turunan tak menangkapnya meski hitungan benar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertama periksa jumlah peubah pada fungsi sasaran, lalu periksa kedudukan kendala, kemudian periksa satuan seluruh suku, dan terakhir periksa tanda pertidaksamaan, misalnya L(x) = x(20 − x) sudah satu peubah dan bersatuan cm².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: menuliskan L(x, y) = xy tanpa memakai kendala 2x + 2y = 40 adalah kesalahan jenis pertama, dan menuliskan A(r) = πr² + 2000/r dengan satuan campuran cm² dan cm adalah kesalahan jenis keempat. Latihan: periksa model V(x) = x(12 − 2x)² dan sebutkan kesalahan yang mungkin muncul bila batas 0 ≤ x ≤ 6 tidak ditulis.</p>
<h4>Batas Cakupan</h4>
<p>Hanya kesalahan pemodelan; kesalahan aturan turunan dibahas di Buku 04 Bab 17 dan tidak diulang.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan peringatan Bab 1 Subbab A dan Bab 7 Subbab E; bahan pemeriksaan awal studi kasus Subbab E. Sumber: Chiang &amp; Wainwright, <em>Fundamental Methods of Math. Economics</em> 4e (2005), Bab 9 pemeriksaan model sebelum optimasi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Merapikan hitungan tanpa memeriksa model, sehingga jawaban tetap salah.</p>
</details>
<details>
<summary><h3>C. Memilih alat: selang tertutup, substitusi, atau Lagrange</h3></summary>
<p><strong>Catatan:</strong> Fokus: memilih alat penyelesaian berdasarkan bentuk kendala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih dan mempertanggungjawabkan alat penyelesaian sesuai bentuk kendala masalah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilih menurut kendala, kemungkinan menyelesaikannya, dan daerah layak</li>
<li>Pohon keputusan tiga cabang disertai contoh tiap cabang</li>
<li>Pastikan alat pilihan menghasilkan jawaban yang dapat diverifikasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pohon keputusan memilih metode: tanpa kendala, selang tertutup Bab 4; kendala tersubstitusi, Bab 14; lainnya, Lagrange Bab 15.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tanyakan ada tidaknya kendala; jika ada, apakah dapat diselesaikan terhadap satu peubah; pilih alat dan jalankan. Contoh kotak bervolume tetap: substitusi; kendala x³ + y³ + xy = 4: Lagrange.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: masalah kemasan Bab 13 memakai substitusi karena volumenya dapat diselesaikan, sedangkan masalah x²y dengan x + y = 6 dapat diselesaikan dengan keduanya dan memberi jawaban sama. Latihan: tentukan alat untuk memaksimumkan x·y dengan kendala x² + y³ = 9 dan sebutkan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya tiga alat; kendala pertidaksamaan dengan lebih dari dua peubah dibahas di Buku 18 Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Merangkum jalur Bab 4, Bab 14, dan Bab 15; panduan kerja studi kasus Subbab E. Sumber: Nocedal &amp; Wright, <em>Numerical Optimization</em> 2e (2006), Bab 12 pemilihan metode menurut bentuk kendala. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Lagrange tanpa kendala, sehingga pengalinya tak bermakna.</p>
</details>
<details>
<summary><h3>D. Membaca hasil optimasi dengan alat teknologi secara kritis</h3></summary>
<p><strong>Catatan:</strong> Fokus: memakai tabel atau grafik untuk memeriksa hasil turunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa hasil turunan dengan tabel atau grafik serta mengenali batas ketelitiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa turunan lewat tabel nilai fungsi dekat titik kritis</li>
<li>Grafik terbatas ketelitiannya dan dapat luputkan titik berdekatan</li>
<li>Fungsi berosilasi cepat dapat memiliki titik kritis berdekatan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alat bantu hitung (tabel, lembar, grafik) memeriksa, bukan mengganti turunan; ketelitian dibatasi jarak titik atau baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung titik kritis analitis; cek nilai fungsi di titik sekitar via tabel; bandingkan grafik dan curigai selisih besar. Contoh f(x) = x + 0,1 sin 20x memiliki titik kritis sekitar 7,1 dan 7,4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada f(x) = x² − 4x + 3, tabel nilai di x = 1,9; 2; 2,1 memberi −0,99; −1; −0,99 sehingga x = 2 memang minimum. Latihan: periksa titik kritis f(x) = x³ − 3x dengan tabel nilai di sekitar x = 1.</p>
<h4>Batas Cakupan</h4>
<p>Hanya pemeriksaan sederhana; ketelitian alat dan galat lanjut di Buku 08 Bab 14, grafik terperinci di Buku 06 Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pemeriksaan silang pada Bab 6 Subbab B dan Bab 17 Subbab D. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §3.3 penggunaan teknologi pada analisis fungsi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Meniadakan titik kritis karena grafik datar; dua titik berdekatan bisa menyatu dalam satu piksel.</p>
</details>
<details>
<summary><h3>E. Studi kasus terpadu: kemasan, keuntungan, dan ketahanan dalam satu soal</h3></summary>
<p><strong>Catatan:</strong> Fokus: menyelesaikan kasus yang menuntut tiga alat sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggabungkan optimasi berkendala, keuntungan, dan sensitivitas dalam penyelesaian serta laporan kasus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kemasan bervolume tetap harus memenuhi batas bahan dan tinggi</li>
<li>Tentukan harga yang memaksimumkan keuntungan berdasar biaya kemasan</li>
<li>Uji ketahanan jawaban saat biaya bahan meningkat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Studi kasus terpadu memakai beberapa alat berurutan: menetapkan biaya bahan, harga, lalu menguji ketahanan keduanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Minimalkan luas bahan kemasan; ubah jadi biaya dan susun keuntungan terhadap harga; cari harga optimum; uji ketahanan. Contoh volume 1.000 cm³: silinder perlu sekitar 554 cm²; harga optimum ikut model permintaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kemasan silinder bervolume 1.000 cm³ memerlukan bahan sekitar 554 cm² pada r ≈ 5,42 cm; bila biaya bahan Rp2 per cm², biaya kemasannya sekitar Rp1.108, dan dengan biaya lain Rp4.000 per unit (biaya total Rp5.108 = 5,108 ribu rupiah) serta permintaan q = 200 − 4p (p dalam ribuan rupiah) diperoleh p* = 27,554 atau harga jual optimum Rp27.554 (sekitar Rp27.600 per unit). Latihan: ulangi tahap ketiga dengan biaya bahan naik sepuluh persen dan sebutkan pergeseran harga optimumnya.</p>
<h4>Batas Cakupan</h4>
<p>Model biaya dan permintaan linear sederhana; pajak, diskon kuantitas, dan kapasitas gudang dibahas di Bab 19 serta cabang ekonomi.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 7, Bab 9, Bab 10, dan Bab 19; menutup buku dengan pola kerja yang dapat diulang. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §4.7 masalah terapan gabungan sebagai penutup bab optimasi. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 1</em> (2016), §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung harga sebelum biaya kemasan dioptimalkan, sehingga biaya yang dipakai terlalu tinggi.</p>
</details>
</details>
