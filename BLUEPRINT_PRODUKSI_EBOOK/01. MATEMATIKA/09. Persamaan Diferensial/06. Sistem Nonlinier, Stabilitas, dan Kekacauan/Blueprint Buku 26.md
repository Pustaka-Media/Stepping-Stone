<h1>Kekacauan Dinamik dan Atraktor: Logistik, Lorenz, dan Sensitivitas Awal</h1>

<h2>Daftar Bab Buku 26</h2>
<p><strong>Batas Cakupan:</strong> kekacauan deterministik: peta logistik, lintasan periode-ganda, atraktor Lorenz, serta sensitivitas terhadap kondisi awal; pintu masuk bifurkasinya menjadi milik Buku 25, stabilitas sistem linier menjadi milik Buku 21, analisis deret waktu serta peramalan statistiknya menjadi milik cabang Statistika.</p>
<ol>
<li>Bab 1: Gagasan kekacauan deterministik</li>
<li>Bab 2: Peta logistik</li>
<li>Bab 3: Periode ganda pada peta logistik</li>
<li>Bab 4: Ambang menuju kekacauan</li>
<li>Bab 5: Sensitivitas terhadap kondisi awal</li>
<li>Bab 6: Ukuran pemisahan lintasan</li>
<li>Bab 7: Atraktor sistem Lorenz</li>
<li>Bab 8: Bentuk atraktor aneh</li>
<li>Bab 9: Potret fase sistem tiga peubah</li>
<li>Bab 10: Tafsiran kekacauan pada model</li>
<li>Bab 11: Batas ramalan jangka panjang</li>
<li>Bab 12: Tabel lintasan peta logistik</li>
<li>Bab 13: Kesalahan umum kekacauan</li>
<li>Bab 14: Latihan iterasi peta</li>
<li>Bab 15: Latihan sensitivitas awal</li>
<li>Bab 16: Soal cerita ramalan cuaca sederhana</li>
<li>Bab 17: Menaksir horizon ramalan</li>
<li>Bab 18: Kajian kasus model mangsa pemangsa kacau</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan kekacauan deterministik</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan kekacauan deterministik (chaos): perilaku aperiodik jangka panjang pada sistem deterministik yang menunjukkan ketergantungan peka terhadap kondisi awal.</p>
<details>
<summary><h3>A. Aturan pasti hasil tak terduga</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa ketidakpastian jangka panjang dapat lahir dari persamaan tanpa unsur acak sedikit pun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebut tiga syarat utama kekacauan deterministik (aperiodik, deterministik, peka terhadap kondisi awal).</p>
<h4>Poin bahasan</h4><p>Sistem iterasi x_{n+1} = f(x_n) atau aliran ODE kontinu dx/dt = F(x) tanpa suku derau (noise).</p>
<h4>Definisi &amp; notasi</h4><p>Deterministik berarti satu titik awal menentukan secara tunggal satu lintasan; namun perbedaan awal amat kecil membesar eksponensial.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat: (1) tidak ada derau acak; (2) lintasan terbatas tidak pernah berulang persis; (3) dua titik awal berdekatan cepat memisah.</p>
<h4>Contoh &amp; latihan</h4><p>Peta logistik x_{n+1} = 4 x_n (1 - x_n) sangat sederhana, tetapi dari x_0 = 0,2 dan x_0 = 0,2001 hasilnya tampak sama di awal lalu tak berkorelasi setelah sekitar 12 langkah! Latihan: Apakah lemparan dadu acak termasuk kekacauan deterministik? Kunci: Dalam pemodelan peluang murni dadu dimodelkan stokastik, bukan sistem deterministik berdimensi rendah.</p>
<h4>Batas Cakupan</h4><p>Konsep dasar pembeda chaos deterministik dari derau acak.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh numerik pemisahan lintasan di Subbab B. Sumber: Strogatz (2024), Ch. 9.0 &amp; 10.0.</p>
<h4>Kesalahan umum</h4><p>Mengira 'kacau' berarti tidak memiliki rumus atau mengikuti peluang acak.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menjalankan 5 iterasi peta logistik x_{n+1} = 4 x_n (1 - x_n) dari dua titik awal berbeda x_0 = 0,20 dan y_0 = 0,21.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat secara langsung selisih |x_n - y_n| yang membesar dari 0,01 menjadi jauh lebih besar.</p>
<h4>Poin bahasan</h4><p>f(x) = 4x(1 - x) pada domain [0, 1].</p>
<h4>Definisi &amp; notasi</h4><p>Peta logistik dengan r = 4 bersifat kacau penuh di seluruh selang [0, 1].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x_n dan y_n secara berurutan untuk n = 1, 2, 3, 4 serta catat selisih mutlak d_n = |x_n - y_n|.</p>
<h4>Contoh &amp; latihan</h4><p>n=0: x=0,2000, y=0,2100 (d=0,0100). n=1: x=0,6400, y=0,6636 (d=0,0236). n=2: x=0,9216, y=0,8929 (d=0,0287). n=3: x=0,2890, y=0,3825 (d=0,0935). n=4: x=0,8219, y=0,9448 (d=0,1229)! Dalam 4 langkah saja selisih berlipat lebih dari 12 kali! Latihan: Hitung x_1 bila x_0 = 0,5! Kunci: 4(0,5)(0,5) = 1,0, lalu x_2 = 0,0 (titik tetap nol!).</p>
<h4>Batas Cakupan</h4><p>Demonstrasi numerik pemisahan lintasan awal.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Membulatkan angka antara terlalu kasar (1 desimal) sehingga selisih lenyap.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi batas fisik [0, 1] untuk setiap suku iterasi peta logistik dengan 0 &lt;= r &lt;= 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi salah hitung jika ada suku x_n yang keluar di bawah 0 atau di atas 1.</p>
<h4>Poin bahasan</h4><p>Nilai maksimum f(x) = r x (1 - x) tercapai di x = 0,5 dengan f_maks = r / 4.</p>
<h4>Definisi &amp; notasi</h4><p>Selama 0 &lt;= r &lt;= 4 dan x_0 in [0, 1], seluruh lintasan dijamin tetap berada di dalam [0, 1].</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah 0 &lt;= x_n &lt;= 1 pada setiap langkah dan pastikan x_{n+1} = 0 bila x_n = 0 atau x_n = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = 4, f_maks = 4/4 = 1. Bila seorang siswa mendapat x_3 = 1,12, pasti ada salah aritmetika pada langkah sebelumnya! Latihan: Berapa nilai maksimum x_n bila r = 3,2? Kunci: f_maks = 3,2 / 4 = 0,8.</p>
<h4>Batas Cakupan</h4><p>Audit batas domain [0, 1] pada peta logistik.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan kualitatif di Subbab D. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan tanda kurung saat menghitung 4 x (1 - x).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan tiga sifat yang harus dibedakan: periodik (berulang), kuasi-periodik, dan kacau (aperiodik &amp; peka awal).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa tidak semua gerak tak beraturan otomatis kacau.</p>
<h4>Poin bahasan</h4><p>Periodik-p: x_{n+p} = x_n untuk suatu bilangan bulat p &gt;= 1.</p>
<h4>Definisi &amp; notasi</h4><p>Pada peta logistik r = 4, sebagian titik awal khusus (seperti x_0 = 0,5 -&gt; 1 -&gt; 0 -&gt; 0) justru menuju titik tetap, namun hampir semua titik lain kacau.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah deret berulang tetap, konvergen, atau terus bergerak tak beraturan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = 4: dari x_0 = 0,75 didapat x_1 = 4(0,75)(0,25) = 0,75 (titik tetap tak stabil!). Namun geser sedikit ke x_0 = 0,7501, lintasan langsung lari menjauh menuju perilaku kacau. Latihan: Apakah titik tetap x* = 0,75 pada r = 4 stabil? Kunci: f'(x) = 4(1 - 2x) -&gt; f'(0,75) = 4(-0,5) = -2 (|f'| = 2 &gt; 1, tak stabil!).</p>
<h4>Batas Cakupan</h4><p>Klasifikasi titik tetap tak stabil di dalam rezim kacau.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mengulang peta di Subbab E. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan r = 4 tidak kacau hanya karena kebetulan memilih x_0 = 0,5 atau x_0 = 0,75.</p>
</details>
<details>
<summary><h3>E. Latihan mengulang peta</h3></summary>
<p><strong>Catatan:</strong> Melatih 4 langkah iterasi peta logistik r = 3,6 dari x_0 = 0,50.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung iterasi berturut-turut dengan ketelitian 4 desimal.</p>
<h4>Poin bahasan</h4><p>x_{n+1} = 3,6 x_n (1 - x_n).</p>
<h4>Definisi &amp; notasi</h4><p>Nilai r = 3,6 sudah melewati ambang kekacauan r_inf ≈ 3,56995.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung produk x_n(1 - x_n) terlebih dulu baru kalikan 3,6.</p>
<h4>Contoh &amp; latihan</h4><p>x_0 = 0,5000. x_1 = 3,6(0,2500) = 0,9000. x_2 = 3,6(0,9000)(0,1000) = 0,3240. x_3 = 3,6(0,3240)(0,6760) = 0,7885. Latihan: Hitung x_4 hingga 4 desimal! Kunci: 3,6(0,7885)(0,2115) = 3,6(0,16676775) = 0,6004.</p>
<h4>Batas Cakupan</h4><p>Latihan iterasi manual di dalam rezim kacau.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab F. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Mengalikan r dengan x_n dua kali.</p>
</details>
<details>
<summary><h3>F. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa rasio pertumbuhan selisih d_{n+1} / d_n terhadap nilai turunan lokal |f'(x_n)|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghubungkan pembesaran kesalahan awal langsung ke besarnya kemiringan peta.</p>
<h4>Poin bahasan</h4><p>Untuk d_n kecil: d_{n+1} ≈ |f'(x_n)| d_n.</p>
<h4>Definisi &amp; notasi</h4><p>Saat |f'(x_n)| &gt; 1 kesalahan membesar (ekspansi); saat |f'(x_n)| &lt; 1 kesalahan menyusut (kontraksi).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan d_1 / d_0 pada Subbab B dengan |f'(0,20)| = |4(1 - 0,4)| = 2,4.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab B: d_1 / d_0 = 0,0236 / 0,0100 = 2,36, sangat dekat dengan |f'(0,20)| = 2,40! Latihan: Mengapa d_1 / d_0 sedikit berbeda dari 2,40? Kunci: Karena d_0 = 0,01 masih cukup besar sehingga suku orde dua -4 d_0^2 ikut terasa (tepatnya 2,40 - 4(0,01) = 2,36!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 menuju anatomi peta logistik di Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju struktur lengkap peta logistik di Bab 2. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Mengira selisih lintasan selalu membesar di setiap satu langkah tunggal pada rezim kacau.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Peta logistik</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membedah peta logistik x_{n+1} = r x_n (1 - x_n) sebagai model diskret satu dimensi paling terkenal untuk memahami titik tetap, kestabilan, dan diagram sarang laba-laba (cobweb).</p>
<details>
<summary><h3>A. Bentuk peta satu dimensi</h3></summary>
<p><strong>Catatan:</strong> Memahami rumus titik tetap x* dan syarat kestabilan linier |f'(x*)| &lt; 1 pada peta logistik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan dua titik tetap x*_1 = 0 dan x*_2 = 1 - 1/r beserta rentang kestabilannya.</p>
<h4>Poin bahasan</h4><p>x* = r x* (1 - x*) -&gt; x*_1 = 0, x*_2 = 1 - 1/r; f'(x) = r(1 - 2x).</p>
<h4>Definisi &amp; notasi</h4><p>Titik tetap x* stabil jika |f'(x*)| &lt; 1 (menarik secara lokal) dan tak stabil jika |f'(x*)| &gt; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi f'(0) = r dan f'(1 - 1/r) = 2 - r untuk tiap nilai r in [0, 4].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 0 &lt;= r &lt; 1: x*_1 = 0 stabil. Untuk 1 &lt; r &lt; 3: x*_1 = 0 tak stabil, dan x*_2 = 1 - 1/r memenuhi |2 - r| &lt; 1 sehingga stabil! Tepat di r = 3, f'(x*_2) = -1 (ambang periode-ganda pertama!). Latihan: Berapa posisi x*_2 dan nilai f'(x*_2) saat r = 2,5? Kunci: x*_2 = 1 - 1/2,5 = 0,60; f'(0,60) = 2 - 2,5 = -0,5 (stabil berosilasi!).</p>
<h4>Batas Cakupan</h4><p>Analisis aljabar titik tetap dan kestabilan peta 1D.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju contoh kasus cobweb di Subbab B. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Memakai syarat ODE f'(x*) &lt; 0 untuk peta diskret alih-alih |f'(x*)| &lt; 1.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menelusuri konvergensi berosilasi menuju x* = 0,6 pada r = 2,5 dari titik awal x_0 = 0,4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan arti f'(x*) = -0,5 (negatif namun mutlak &lt; 1) lewat angka iterasi nyata.</p>
<h4>Poin bahasan</h4><p>x_{n+1} = 2,5 x_n (1 - x_n); x* = 0,6.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai f'(x*) negatif memaksa lintasan melompat kiri-kanan melewati x*, sementara |f'| &lt; 1 memastikan jaraknya menyusut setengah tiap langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 4 iterasi berturut-turut dan catat tanda serta besar simpangan e_n = x_n - 0,6.</p>
<h4>Contoh &amp; latihan</h4><p>n=0: 0,400 (e=-0,200). n=1: 0,600 (e=0 tepat di sini!). Coba dari x_0 = 0,500 (e=-0,100): n=1 -&gt; 2,5(0,25) = 0,625 (e=+0,025); n=2 -&gt; 2,5(0,625)(0,375) = 0,5859 (e=-0,0141); n=3 -&gt; 0,6066 (e=+0,0066). Tanda berganti (+, -, +) dan besar menyusut mendekati setengahnya tiap langkah! Latihan: Jika x_0 = 0,8, berapa x_1? Kunci: 2,5(0,8)(0,2) = 0,4.</p>
<h4>Batas Cakupan</h4><p>Konvergensi spiral/zig-zag pada f'(x*) negatif.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Menyangka tanda negatif f'(x*) selalu berarti stabil monoton seperti ODE.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi ambang r = 1 (transkritikal diskret) dan r = 3 (bifurkasi flip/periode-ganda).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan perlintasan eigenvalue f' = +1 dari f' = -1.</p>
<h4>Poin bahasan</h4><p>f'(x*) = +1 di r = 1; f'(x*) = -1 di r = 3.</p>
<h4>Definisi &amp; notasi</h4><p>Pada peta 1D, menembus -1 selalu membalik arah setiap iterasi sehingga melahirkan siklus periode-2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung f'(x*_1) di r = 1 dan f'(x*_2) di r = 3.</p>
<h4>Contoh &amp; latihan</h4><p>Di r = 1: f'(0) = +1 (x*_2 lahir dan mengambil kestabilan dari 0). Di r = 3: x*_2 = 2/3 dan f'(2/3) = 2 - 3 = -1 (stabilitas hilang ke siklus 2 titik). Latihan: Berapa f'(x*_2) saat r = 3,2? Kunci: 2 - 3,2 = -1,2 (|f'| = 1,2 &gt; 1, sehingga x*_2 = 0,6875 tak stabil!).</p>
<h4>Batas Cakupan</h4><p>Pembedaan bifurkasi f' = +1 vs f' = -1 pada peta diskret.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan di Subbab D. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Mengira titik tetap x*_2 = 1 - 1/r tetap stabil hingga r = 4.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum peta jalan (roadmap) perubahan kualitatif peta logistik dari r = 0 hingga r = 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebutkan empat rezim utama: punah, titik tetap stabil, periode-ganda, dan kekacauan.</p>
<h4>Poin bahasan</h4><p>0-1: punah. 1-3: titik tetap stabil. 3-3,56995: kaskade periode-ganda. 3,56995-4: kacau (berjendela periodik).</p>
<h4>Definisi &amp; notasi</h4><p>Bahkan di dalam zona kacau r &gt; 3,57, tetap terdapat jendela periodik kecil seperti jendela periode-3 di r ≈ 3,83.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai batas r = 1, r = 3, r = 3,57, dan r = 4 pada garis parameter.</p>
<h4>Contoh &amp; latihan</h4><p>Jika seorang peneliti mengukur r = 2,8 pada model serangga tahunan, sistem diprediksi tenang menuju x* = 1 - 1/2,8 = 0,643. Jika r = 3,83, muncul osilasi periode-3 yang stabil! Latihan: Mengapa r = 3,83 menjadi penemuan penting dalam teori chaos? Kunci: Karena menurut teorema Li-Yorke, 'periode tiga mengimplikasikan adanya kekacauan'.</p>
<h4>Batas Cakupan</h4><p>Peta jalan lengkap empat rezim peta logistik.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab E. Sumber: Strogatz (2024), Ch. 10.2 &amp; 10.5.</p>
<h4>Kesalahan umum</h4><p>Mengira seluruh wilayah r &gt; 3,57 murni kacau tanpa jendela periodik.</p>
</details>
<details>
<summary><h3>E. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan peluruhan selisih |x_n - y_n| pada r = 2,5 (konvergen) terhadap pertumbuhannya pada r = 4 (kacau).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan perilaku atraktor titik tetap dari atraktor kacau lewat selisih dua lintasan.</p>
<h4>Poin bahasan</h4><p>r = 2,5: d_n -&gt; 0. r = 4: d_n tumbuh tak teratur hingga skala selang [0, 1].</p>
<h4>Definisi &amp; notasi</h4><p>Di dalam zona stabil (1 &lt; r &lt; 3), kesalahan awal sekecil apa pun akan terhapus seiring waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai d_0 dan d_3 pada r = 2,5 dan r = 4.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = 2,5 dari x_0 = 0,50 dan y_0 = 0,51 (d_0 = 0,01): x_1 = 0,6250, y_1 = 0,6248 (d_1 = 0,0002, langsung menciut 50 kali lipat!). Bandingkan dengan r = 4 di Bab 1B saat d_4 melonjak ke 0,1229. Latihan: Apa penyebab d_1 menciut begitu cepat di dekat x = 0,5 pada r = 2,5? Kunci: Karena f'(0,5) = 0 (kemiringan datar di puncak parabola).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju periode ganda pada peta logistik di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju mekanisme periode ganda di Bab 3. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Menyamakan sensitivitas sesaat di satu langkah dengan kekacauan jangka panjang.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Periode ganda pada peta logistik</h2></summary>
<p><strong>Catatan:</strong> Bab 3 menganalisis lahirnya siklus periode-2 pada r = 3 menggunakan peta iterasi kedua f^2(x) = f(f(x)) serta pengulangan kaskade periode-ganda (4, 8, 16, ...).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung secara eksak dua titik siklus periode-2 pada peta logistik untuk r = 3,2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai rumus tertutup p, q = ((r + 1) +/- sqrt((r - 3)(r + 1))) / (2r).</p>
<h4>Poin bahasan</h4><p>Siklus periode-2 memenuhi f(p) = q dan f(q) = p dengan p != q.</p>
<h4>Definisi &amp; notasi</h4><p>Dua titik ini merupakan akar tambahan dari persamaan kuadrat hasil membagi f(f(x)) - x dengan f(x) - x.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan r = 3,2 ke dalam rumus p dan q lalu verifikasi f(p) = q.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r = 3,2: r + 1 = 4,2; (r - 3)(r + 1) = (0,2)(4,2) = 0,84; sqrt(0,84) ≈ 0,9165. Maka p = (4,2 + 0,9165)/6,4 = 0,7995 dan q = (4,2 - 0,9165)/6,4 = 0,5130! Uji balik: f(0,5130) = 3,2(0,5130)(0,4870) = 0,7995 (tepat cocok!). Latihan: Cek apakah p dan q bertemu di r = 3! Kunci: Saat r = 3, sqrt((3-3)(4)) = 0 sehingga p = q = 4/6 = 2/3.</p>
<h4>Batas Cakupan</h4><p>Rumus eksak dan verifikasi siklus periode-2.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa siklus periode-2 baru ada secara riil saat r &gt; 3.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kestabilan siklus periode-2 menggunakan aturan rantai (f^2)'(p) = f'(p) f'(q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan ambang kestabilan siklus periode-2 di r = 1 + sqrt(6) ≈ 3,4495.</p>
<h4>Poin bahasan</h4><p>Turunan pengali siklus: lambda_2 = f'(p) f'(q) = 4 + 2r - r^2.</p>
<h4>Definisi &amp; notasi</h4><p>Siklus periode-2 stabil selama |4 + 2r - r^2| &lt; 1, yaitu 3 &lt; r &lt; 1 + sqrt(6) ≈ 3,4495.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi 4 + 2r - r^2 pada r = 3,2 dan r = 3,5.</p>
<h4>Contoh &amp; latihan</h4><p>Di r = 3,2: lambda_2 = 4 + 6,4 - 10,24 = +0,16 (|0,16| &lt; 1, SANGAT stabil!). Di r = 3,4495: 4 + 2r - r^2 = -1 -&gt; r^2 - 2r - 5 = 0 -&gt; r = 1 + sqrt(6)! Di r = 3,5: lambda_2 = 4 + 7 - 12,25 = -1,25 (tak stabil, lahir periode-4!). Latihan: Di r berapa lambda_2 = 0 (siklus paling stabil / superstable)? Kunci: 4 + 2r - r^2 = 0 -&gt; r = 1 + sqrt(5) ≈ 3,2361 (tepat saat salah satu titik siklus berada di x = 0,5!).</p>
<h4>Batas Cakupan</h4><p>Penurunan eksak batas periode-2 ke periode-4.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek |f'(p)| &lt; 1 tanpa mengalikannya dengan |f'(q)|.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan konsep kaskade periode-ganda (period-doubling cascade) yang memendek secara geometris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa jarak antar-ambang r_1, r_2, r_3 makin sempit dengan cepat.</p>
<h4>Poin bahasan</h4><p>r_1 = 3,0000 (1-&gt;2); r_2 = 3,4495 (2-&gt;4); r_3 ≈ 3,5441 (4-&gt;8); r_4 ≈ 3,5644 (8-&gt;16); r_inf ≈ 3,56995.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio penyempitan selang (r_n - r_{n-1}) / (r_{n+1} - r_n) konvergen ke konstanta Feigenbaum delta ≈ 4,6692!</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung lebar selang Delta_1 = r_2 - r_1 dan Delta_2 = r_3 - r_2 lalu cari rasionya.</p>
<h4>Contoh &amp; latihan</h4><p>Delta_1 = 3,4495 - 3,0000 = 0,4495. Delta_2 = 3,5441 - 3,4495 = 0,0946. Rasio Delta_1 / Delta_2 = 0,4495 / 0,0946 ≈ 4,75 (sudah sangat dekat ke konstanta universal Feigenbaum 4,6692!). Latihan: Taksir kasar r_4 memakai delta = 4,6692 dari Delta_2 = 0,0946! Kunci: Delta_3 ≈ 0,0946 / 4,6692 ≈ 0,0203 -&gt; r_4 ≈ 3,5441 + 0,0203 = 3,5644!</p>
<h4>Batas Cakupan</h4><p>Universalitas Feigenbaum pada laju pemendekan selang.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 10.6.</p>
<h4>Kesalahan umum</h4><p>Mengira selang parameter antar-penggandaan periode bernilai tetap.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel jejak periode-ganda: n | Periode | Ambang r_n | Lebar Delta_n | Rasio.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan bukti kuantitatif konvergensi ke titik akumulasi r_inf ≈ 3,56995.</p>
<h4>Poin bahasan</h4><p>Lima kolom ringkasan kaskade periode-ganda.</p>
<h4>Definisi &amp; notasi</h4><p>Format tabel membuat percepatan tak hingga (infinite cascade) di rentang r terbatas terlihat jelas.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi baris n = 1 sampai n = 4 lengkap dengan selisih dan rasio berturutan.</p>
<h4>Contoh &amp; latihan</h4><p>Baris 1 (P=2, r=3,0000); Baris 2 (P=4, r=3,4495, Delta=0,4495); Baris 3 (P=8, r=3,5441, Delta=0,0946, rasio=4,75); Baris 4 (P=16, r=3,5644, Delta=0,0203, rasio=4,66). Latihan: Ke mana jumlah periode menuju saat r mendekati 3,56995 dari kiri? Kunci: Menuju tak terhingga (2^k -&gt; inf).</p>
<h4>Batas Cakupan</h4><p>Dokumentasi tabel kaskade Feigenbaum.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mengulang peta di Subbab E. Sumber: Strogatz (2024), Ch. 10.6.</p>
<h4>Kesalahan umum</h4><p>Salah menganggap r_inf = 4 sebagai batas akhir periode-ganda.</p>
</details>
<details>
<summary><h3>E. Latihan mengulang peta</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan iterasi periode-2 pada r = 3,2 dari titik awal x_0 = 0,50 hingga terlihat dua nilai bergantian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengamati secara manual bagaimana lintasan cepat terkunci pada {0,5130; 0,7995}.</p>
<h4>Poin bahasan</h4><p>x_{n+1} = 3,2 x_n (1 - x_n).</p>
<h4>Definisi &amp; notasi</h4><p>Karena lambda_2 = 0,16 sangat kecil di r = 3,2, konvergensi ke siklus periode-2 berlangsung amat cepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x_1 sampai x_4 lalu bandingkan x_2 terhadap x_4.</p>
<h4>Contoh &amp; latihan</h4><p>x_0 = 0,5000. x_1 = 3,2(0,25) = 0,8000. x_2 = 3,2(0,8)(0,2) = 0,5120. x_3 = 3,2(0,512)(0,488) = 0,7995. x_4 = 3,2(0,7995)(0,2005) = 0,5130! Dalam 4 langkah saja sudah terkunci di {0,5130; 0,7995}! Latihan: Prediksi x_5 dan x_6! Kunci: x_5 ≈ 0,7995 dan x_6 ≈ 0,5130.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju ambang kekacauan di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju ambang menuju kekacauan di Bab 4. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Berhenti di x_2 tanpa melihat bahwa x_3 dan x_4 mulai mengulang x_1 dan x_2.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Ambang menuju kekacauan</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mempelajari transisi dari kaskade periode-ganda menuju kekacauan di titik akumulasi r_inf ≈ 3,56995 serta konsep universalitas kelas peta unimodal.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan ambang transisi menuju kekacauan pada peta logistik (r_inf ≈ 3,56995) dengan peta sinus x_{n+1} = r sin(pi x_n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa nilai r_inf bergantung pada rumus, namun konstanta delta ≈ 4,6692 bersifat universal.</p>
<h4>Poin bahasan</h4><p>Peta logistik: r x (1 - x). Peta sinus: r sin(pi x) (r in [0, 1]).</p>
<h4>Definisi &amp; notasi</h4><p>Semua peta 1D dengan satu puncak kuadratik (smooth unimodal map) berbagi konstanta Feigenbaum delta ≈ 4,6692.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat lokasi ambang (berbeda) vs laju penyempitan rasio (identik).</p>
<h4>Contoh &amp; latihan</h4><p>Pada peta logistik r_inf ≈ 3,56995, sedangkan pada peta sinus r_inf ≈ 0,8655. Meskipun nilai ambangnya berbeda jauh, rasio penyempitan selang periode-ganda keduanya tetap menuju delta ≈ 4,6692! Latihan: Apa yang membedakan kelas peta tenda (tent map) yang berpuncak tajam dari peta logistik? Kunci: Puncak tajam (tidak terdiferensialkan) tidak memiliki kaskade periode-ganda Feigenbaum kuadratik.</p>
<h4>Batas Cakupan</h4><p>Konsep universalitas metrik pada transisi menuju kekacauan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 10.6.</p>
<h4>Kesalahan umum</h4><p>Mengira angka 3,56995 berlaku universal untuk semua model selain peta logistik.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi taksiran batas atas r_inf menggunakan deret geometri dengan rasio 1 / delta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir titik akumulasi kekacauan dari tiga ambang periode-ganda pertama.</p>
<h4>Poin bahasan</h4><p>r_inf ≈ r_2 + Delta_2 * (delta / (delta - 1)).</p>
<h4>Definisi &amp; notasi</h4><p>Rumus jumlah deret geometri tak hingga memberi perkiraan tajam r_inf hanya dari r_1, r_2, dan r_3.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan r_2 = 3,4495, Delta_2 = 0,0946, dan delta = 4,6692.</p>
<h4>Contoh &amp; latihan</h4><p>Faktor deret: 4,6692 / 3,6692 = 1,2725. Maka r_inf ≈ 3,4495 + 0,0946(1,2725) = 3,4495 + 0,1204 = 3,5699! Sangat dekat dengan nilai eksak 3,56995! Latihan: Berapa selisih taksiran ini terhadap nilai eksak? Kunci: Hanya sekitar 0,00005 (kesalahan relatif 0,0014%!).</p>
<h4>Batas Cakupan</h4><p>Taksiran deret geometri titik akumulasi r_inf.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 10.6.</p>
<h4>Kesalahan umum</h4><p>Menggunakan delta - 1 di pembilang alih-alih penyebut saat menjumlahkan deret geometri.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan makna praktis kemunculan jendela periodik (misal periode-3 di r ≈ 3,83) di tengah lautan kekacauan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa peta orbit di atas r_inf bukan murni seragam tanpa struktur.</p>
<h4>Poin bahasan</h4><p>Jendela periode-3 muncul lewat bifurkasi tangen (saddle-node pada f^3) di r = 1 + sqrt(8) ≈ 3,8284.</p>
<h4>Definisi &amp; notasi</h4><p>Saat r sedikit di bawah 3,8284, lintasan mengalami intermitensi (lama tenang dekat periode-3 lalu meledak kacau).</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai batas r = 3,56995 (awal chaos), r = 3,8284 (jendela periode-3), dan r = 4 (batas atas domain).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r = 3,82: sistem memperlihatkan fase tenang hampir periodik-3 yang sesekali diselingi semburan acak (intermittency). Begitu r = 3,83, osilasi periode-3 menjadi atraktor stabil! Latihan: Berapa nilai desimal 1 + sqrt(8)? Kunci: 1 + 2,8284 = 3,8284.</p>
<h4>Batas Cakupan</h4><p>Struktur jendela periodik dan intermitensi.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Mengira begitu r melewati 3,57 semua parameter hingga 4 tidak mungkin memiliki siklus stabil.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tonggak parameter peta logistik: r = 1, 3, 3,4495, 3,5441, 3,56995, 3,8284, dan 4,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki garis waktu parameter lengkap untuk menafsirkan diagram orbit.</p>
<h4>Poin bahasan</h4><p>7 nilai tonggak parameter baku.</p>
<h4>Definisi &amp; notasi</h4><p>Ketujuh nilai ini membentuk kerangka acuan setiap kali membaca diagram bifurkasi peta logistik.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis setiap tonggak lengkap dengan peristiwa dinamik yang terjadi tepat di sana.</p>
<h4>Contoh &amp; latihan</h4><p>r=1 (transkritikal), r=3 (periode-2), r=3,4495 (periode-4), r=3,5441 (periode-8), r=3,56995 (ambang chaos r_inf), r=3,8284 (jendela periode-3), r=4 (chaos penuh di [0, 1]). Latihan: Di antara tonggak mana siklus periode-4 stabil ditemukan? Kunci: Di antara r = 3,4495 dan r = 3,5441.</p>
<h4>Batas Cakupan</h4><p>Linimasa parameter peta logistik.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mengulang peta di Subbab E. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Lupa membedakan ambang munculnya periode-2 (3,0) dari ambang chaos (3,57).</p>
</details>
<details>
<summary><h3>E. Latihan mengulang peta</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan 4 langkah iterasi di dalam jendela periode-3 pada r = 3,83 dari x_0 = 0,50.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memverifikasi secara manual munculnya pola hampir berulang setiap 3 langkah.</p>
<h4>Poin bahasan</h4><p>x_{n+1} = 3,83 x_n (1 - x_n).</p>
<h4>Definisi &amp; notasi</h4><p>Di r = 3,83, salah satu titik atraktor periode-3 terletak tepat dekat x = 0,5.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x_1, x_2, x_3, x_4 dari x_0 = 0,5000.</p>
<h4>Contoh &amp; latihan</h4><p>x_0 = 0,5000. x_1 = 3,83(0,25) = 0,9575. x_2 = 3,83(0,9575)(0,0425) = 0,1559. x_3 = 3,83(0,1559)(0,8441) = 0,5040! Perhatikan x_3 = 0,5040 hampir kembali persis ke x_0 = 0,5000! Latihan: Hitung x_4 dan bandingkan dengan x_1 = 0,9575! Kunci: 3,83(0,5040)(0,4960) = 0,9574 (sangat dekat!).</p>
<h4>Batas Cakupan</h4><p>Verifikasi manual siklus periode-3 di r = 3,83.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab F. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Membulatkan 0,0425 menjadi 0,04 sehingga siklus tampak jauh dari 0,5.</p>
</details>
<details>
<summary><h3>F. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa pada r = 3,83 dua titik dekat di sekitar 0,5 tetap saling mendekat ke siklus periode-3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membuktikan perbedaan jendela periodik stabil dari zona kacau di sebelahnya.</p>
<h4>Poin bahasan</h4><p>Selisih |x_3 - x_0| pada r = 3,83 menyempit menuju 0 setelah beberapa siklus.</p>
<h4>Definisi &amp; notasi</h4><p>Pada r = 3,83, kemiringan rata-rata f^3 memenuhi |(f^3)'| &lt; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan |x_4 - x_1| terhadap |x_3 - x_0| pada Subbab E.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab E: |x_3 - x_0| = |0,5040 - 0,5000| = 0,0040. Setelah 1 langkah lagi: |x_4 - x_1| = |0,9574 - 0,9575| = 0,0001 (turun drastis!). Latihan: Mengapa selisih langsung mengecil tajam dari x_0 ke x_1? Kunci: Karena x_0 = 0,5 berada tepat di puncak parabola yang kemiringannya 0.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju sensitivitas kondisi awal di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju sensitivitas kondisi awal di Bab 5. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Mengira r = 3,83 selalu memisahkan dua lintasan hanya karena angkanya &gt; 3,57.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Sensitivitas terhadap kondisi awal</h2></summary>
<p><strong>Catatan:</strong> Bab 5 memfokuskan pembahasan pada efek kupu-kupu (butterfly effect): pertumbuhan eksponensial selisih dua lintasan yang bermula sangat berdekatan.</p>
<details>
<summary><h3>A. Dua titik awal berdekatan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan model pertumbuhan selisih eksponensial |delta_n| ≈ |delta_0| e^{lambda n}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan stabil (lambda &lt; 0), netral (lambda = 0), dan peka kondisi awal (lambda &gt; 0).</p>
<h4>Poin bahasan</h4><p>delta_n = x_n - y_n; |delta_n| ≈ |delta_0| e^{lambda n} (untuk |delta_n| masih kecil dibanding ukuran atraktor).</p>
<h4>Definisi &amp; notasi</h4><p>Pertumbuhan eksponensial hanya berlaku pada fase awal sebelum selisih jenuh mencapai skala atraktor (misal ~1 pada [0, 1]).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah ln(|delta_n| / |delta_0|) tumbuh hampir linier terhadap n.</p>
<h4>Contoh &amp; latihan</h4><p>Pada peta logistik r = 4, nilai eksponen Lyapunov diketahui eksak lambda = ln(2) ≈ 0,6931 per iterasi! Artinya selisih awal rata-rata berlipat dua setiap satu langkah (e^{ln 2} = 2). Latihan: Berapa kali lipat selisih awal berpotensi membesar dalam 10 langkah pada r = 4? Kunci: 2^10 = 1.024 kali lipat!</p>
<h4>Batas Cakupan</h4><p>Model pertumbuhan eksponensial selisih lintasan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju contoh kasus peta doubling/tent di Subbab B. Sumber: Strogatz (2024), Ch. 9.3 &amp; 10.5.</p>
<h4>Kesalahan umum</h4><p>Mengira |delta_n| tumbuh eksponensial selamanya melampaui batas [0, 1].</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menganalisis peta penggandaan sudut (doubling map) x_{n+1} = 2 x_n mod 1 untuk melihat penggandaan galat tepat 2x per langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung hilangnya 1 bit ketelitian di setiap iterasi peta 2x mod 1.</p>
<h4>Poin bahasan</h4><p>x_{n+1} = 2 x_n mod 1; |f'(x)| = 2 di semua titik.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap kali angka dikalikan 2, satu digit biner paling kanan hilang dan ketidakpastian awal menjadi 2 kali lebih besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan 4 iterasi untuk x_0 = 0,100 dan y_0 = 0,110 (delta_0 = 0,010).</p>
<h4>Contoh &amp; latihan</h4><p>n=0: d=0,010. n=1: x=0,200, y=0,220 (d=0,020). n=2: x=0,400, y=0,440 (d=0,040). n=3: x=0,800, y=0,880 (d=0,080). n=4: x=0,600, y=0,760 (d=0,160)! Tepat berlipat dua di setiap langkah! Latihan: Pada langkah ke berapa d_n pertama kali melebihi 0,5? Kunci: n = 6 (0,01 x 64 = 0,64 &gt; 0,5).</p>
<h4>Batas Cakupan</h4><p>Model mainan paling jernih untuk efek kupu-kupu.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengambil sisa mod 1 saat 2 x_n &gt;= 1.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa batas saturasi selisih agar tidak salah menaksir laju pertumbuhan setelah selisih menembus skala atraktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan fase eksponensial awal dari fase saturasi acak.</p>
<h4>Poin bahasan</h4><p>Syarat fase linier/eksponensial: |delta_n| &lt;&lt; lebar atraktor (misal &lt; 0,1 pada [0, 1]).</p>
<h4>Definisi &amp; notasi</h4><p>Setelah |delta_n| mencapai ~0,3-0,5, kedua lintasan sudah tersebar independen dan rata-rata jaraknya berhenti naik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hentikan pengukuran kemiringan pertumbuhan begitu |delta_n| melampaui 0,1.</p>
<h4>Contoh &amp; latihan</h4><p>Jika |delta_0| = 10^{-6} dan lambda = ln(2), fase eksponensial berlangsung hingga sekitar 10^{-6} * 2^n ≈ 0,1 -&gt; n ≈ 16 langkah. Setelah langkah ke-17, jarak hanya naik-turun acak di sekitar 0,33. Latihan: Mengapa mengukur lambda dari langkah n = 50 memberi nilai salah mendekati 0? Kunci: Karena pada n = 50 kedua lintasan sudah jenuh (terbatas oleh ukuran [0, 1]).</p>
<h4>Batas Cakupan</h4><p>Pemisahan fase eksponensial vs fase saturasi.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan di Subbab D. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menarik garis regresi pertumbuhan selisih melintasi titik saturasi.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan implikasi hilangnya ketelitian desimal akibat sensitivitas awal (contoh: galat 10^{-15} tetap lenyap dalam ~50 langkah).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa menambah presisi komputer tidak mampu mengatasi kekacauan jangka panjang.</p>
<h4>Poin bahasan</h4><p>Jumlah langkah sebelum galat mencapai skala 1: n_pred ≈ ln(1 / |delta_0|) / lambda.</p>
<h4>Definisi &amp; notasi</h4><p>Karena ketergantungan pada |delta_0| bersifat LOGARITMIK, memperkecil galat awal 1.000 kali lipat hanya memperpanjang ramalan secara aditif!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan n_pred untuk |delta_0| = 10^{-3} dan |delta_0| = 10^{-6} pada lambda = ln(2).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk |delta_0| = 10^{-3}: n_pred ≈ 3 ln(10) / ln(2) ≈ 9,97 ≈ 10 langkah. Untuk |delta_0| = 10^{-6} (1.000x lebih teliti!): n_pred ≈ 19,93 ≈ 20 langkah (cuma tambah 10 langkah!). Latihan: Jika ketelitian ditingkatkan ke 10^{-12}, berapa total langkah ramalan? Kunci: 40 langkah (tambah 20 langkah lagi).</p>
<h4>Batas Cakupan</h4><p>Batas logaritmik peningkatan ketelitian awal.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab E. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mengira memperbaiki alat ukur 1.000 kali lebih teliti membuat ramalan tahan 1.000 kali lebih lama.</p>
</details>
<details>
<summary><h3>E. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rasio d_n / d_{n-1} pada sistem linier tak stabil (x_{n+1} = 2 x_n tanpa mod 1) vs sistem kacau (terbatas).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan ketidakstabilan biasa (meledak ke tak terhingga) dari kekacauan (tetap terbatas).</p>
<h4>Poin bahasan</h4><p>Linier tak stabil: peka awal TETAPI tidak terbatas (x_n -&gt; inf). Kacau: peka awal DAN terbatas.</p>
<h4>Definisi &amp; notasi</h4><p>Keduanya memiliki lambda &gt; 0, tetapi hanya sistem terbatas dengan lipatan (folding) yang disebut kacau.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah lintasan tetap berada di dalam kotak batas untuk n besar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x_{n+1} = 2x_n (tanpa mod 1), selisih membesar 2x tiap langkah tetapi x_n melaju menuju tak terhingga. Pada 2x_n mod 1, operasi mod 1 melipat lintasan kembali ke [0, 1] sehingga tercipta kekacauan sejati! Latihan: Sebutkan dua mekanisme geometris utama pembentuk chaos! Kunci: Peregangan (stretching) dan pelipatan (folding).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju ukuran pemisahan lintasan (Lyapunov) di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju perhitungan eksponen Lyapunov di Bab 6. Sumber: Strogatz (2024), Ch. 9.3 &amp; 10.5.</p>
<h4>Kesalahan umum</h4><p>Menyebut sistem linier x_{n+1} = 2x_n sebagai sistem kacau.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Ukuran pemisahan lintasan</h2></summary>
<p><strong>Catatan:</strong> Bab 6 memperkenalkan eksponen Lyapunov lambda sebagai ukuran rata-rata laju pemisahan atau penyatuan dua lintasan berdekatan di sepanjang atraktor.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung eksponen Lyapunov peta diskret 1D memakai rumus rata-rata logaritma kemiringan: lambda = (1/N) sum ln |f'(x_i)|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus ini pada titik tetap, siklus periode-2, dan peta tent/logistik.</p>
<h4>Poin bahasan</h4><p>lambda = lim_{N -&gt; inf} (1/N) sum_{i=0}^{N-1} ln |f'(x_i)|.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk peta logistik: lambda &lt; 0 (titik tetap/siklus stabil), lambda = 0 (titik bifurkasi/superkritis), lambda &gt; 0 (kacau).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung |f'(x_i)| di tiap titik orbit, ambil ln-nya, lalu rata-ratakan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada siklus periode-2 stabil r = 3,2 (Bab 3B): f'(p) f'(q) = 0,16. Maka lambda = (1/2) (ln|f'(p)| + ln|f'(q)|) = (1/2) ln(0,16) = (1/2)(-1,8326) = -0,9163 &lt; 0 (stabil!). Latihan: Berapa nilai lambda pada r = 3 saat f'(2/3) = -1? Kunci: ln|-1| = ln(1) = 0 (tepat di titik bifurkasi!).</p>
<h4>Batas Cakupan</h4><p>Perhitungan eksponen Lyapunov pada titik tetap dan siklus.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Lupa mengambil nilai mutlak |f'(x_i)| sebelum menghitung logaritma natural ln.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi tanda eksponen Lyapunov sebagai pembeda objektif antara gerak periodik dan kacau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa kasus khusus siklus superstabil (lambda = -tak terhingga karena salah satu titik jatuh di x = 0,5).</p>
<h4>Poin bahasan</h4><p>Pada peta logistik, f'(0,5) = 0 -&gt; ln|0| = -inf.</p>
<h4>Definisi &amp; notasi</h4><p>Bila lambda = -inf, itu berarti orbit sangat cepat menarik titik di sekitarnya (bukan error rumus!).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah salah satu titik orbit menyentuh puncak parabola x = 0,5.</p>
<h4>Contoh &amp; latihan</h4><p>Di r = 2,0: titik tetap x* = 1 - 1/2 = 0,5; f'(0,5) = 0 -&gt; lambda = -inf! Ini menandakan konvergensi kuadratik sangat cepat menuju 0,5. Latihan: Apa tanda lambda pada r = 3,83 (jendela periode-3)? Kunci: Negatif (lambda &lt; 0), karena di sana terdapat siklus periode-3 yang stabil!</p>
<h4>Batas Cakupan</h4><p>Uji konsistensi nilai ekstrem dan tanda lambda.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap ada bug pembagian nol saat melihat lambda = -inf di r = 2.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan eksponen Lyapunov positif ke waktu Lyapunov T_L = 1 / lambda sebagai skala waktu pemisahan faktor e ≈ 2,718.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan angka abstrak lambda ke lama waktu ramalan yang mudah dipahami.</p>
<h4>Poin bahasan</h4><p>T_L = 1 / lambda (dalam satuan langkah atau waktu).</p>
<h4>Definisi &amp; notasi</h4><p>Semakin besar lambda, semakin pendek waktu Lyapunov dan semakin cepat ramalan menjadi tidak berguna.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil kebalikan dari lambda positif untuk memperoleh T_L.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem cuaca dengan lambda = 0,25 / hari: T_L = 1 / 0,25 = 4 hari (selisih awal membesar 2,72x tiap 4 hari). Pada peta logistik r = 4 (lambda = ln 2 ≈ 0,693): T_L = 1,44 langkah. Latihan: Jika lambda = 0,10 / tahun, berapa waktu yang dibutuhkan agar galat membesar faktor e^3 ≈ 20 kali? Kunci: 3 / 0,10 = 30 tahun.</p>
<h4>Batas Cakupan</h4><p>Interpretasi fisik waktu Lyapunov T_L.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menulis waktu Lyapunov sebagai lambda alih-alih 1 / lambda.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat estimasi Lyapunov lengkap dengan: Model | Parameter r | Jumlah langkah N | lambda | T_L | Interpretasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan klasifikasi kestabilan atraktor secara baku.</p>
<h4>Poin bahasan</h4><p>Enam kolom ringkasan eksponen Lyapunov.</p>
<h4>Definisi &amp; notasi</h4><p>Sertakan nilai N karena estimasi numerik lambda pada orbit kacau konvergen agak lambat (~1/sqrt(N)).</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keenam kolom dan pisahkan kasus periodik (lambda &lt;= 0) dari kacau (lambda &gt; 0).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Peta logistik | r = 4,0 | eksak | lambda = +0,693 | T_L = 1,44 langkah | Kacau penuh. Peta logistik | r = 3,2 | eksak | lambda = -0,916 | tidak berlaku | Siklus periode-2 stabil. Latihan: Mengapa T_L tidak relevan ditulis untuk lambda = -0,916? Kunci: Karena galat menyusut menuju nol, bukan membesar.</p>
<h4>Batas Cakupan</h4><p>Standar pelaporan eksponen Lyapunov.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mengulang peta di Subbab E. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Melaporkan angka lambda tanpa tanda plus/minus yang jelas.</p>
</details>
<details>
<summary><h3>E. Latihan mengulang peta</h3></summary>
<p><strong>Catatan:</strong> Menaksir lambda secara manual dari 4 langkah iterasi peta logistik r = 4 pada Subbab 1B (x = 0,2000; 0,6400; 0,9216; 0,2890).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menghitung rata-rata (1/4) sum ln|4(1 - 2x_i)|.</p>
<h4>Poin bahasan</h4><p>f'(x) = 4(1 - 2x).</p>
<h4>Definisi &amp; notasi</h4><p>Sampel 4 titik memberi perkiraan kasar di sekitar nilai eksak ln(2) ≈ 0,693.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung |f'(x_i)| untuk keempat titik, ambil ln, jumlahkan, lalu bagi 4.</p>
<h4>Contoh &amp; latihan</h4><p>|f'(0,2000)| = 2,400 (ln = +0,875). |f'(0,6400)| = 1,120 (ln = +0,113). |f'(0,9216)| = 3,373 (ln = +1,216). |f'(0,2890)| = 1,688 (ln = +0,524). Rata-rata = (0,875 + 0,113 + 1,216 + 0,524) / 4 = 2,728 / 4 = +0,682! Luar biasa dekat dengan eksak 0,693! Latihan: Apa tanda lambda taksiran ini? Kunci: Positif (+0,682 &gt; 0), menegaskan perilaku kacau.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju sistem Lorenz tiga dimensi di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju atraktor sistem Lorenz di Bab 7. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Menghitung ln(rata-rata |f'|) alih-alih rata-rata(ln |f'|).</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Atraktor sistem Lorenz</h2></summary>
<p><strong>Catatan:</strong> Bab 7 beralih dari peta diskret 1D ke sistem ODE kontinu 3D paling ikonik dalam teori kekacauan: persamaan konveksi atmosfer Lorenz (1963).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Mengenali ketiga persamaan diferensial Lorenz, arti parameter sigma, r, dan b, serta nilai klasik sigma = 10, b = 8/3, r = 28.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ketiga titik setimbang Lorenz untuk r &gt; 1.</p>
<h4>Poin bahasan</h4><p>dx/dt = sigma(y - x); dy/dt = r x - y - x z; dz/dt = x y - b z.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk r &lt;= 1 hanya ada titik asal (0, 0, 0). Untuk r &gt; 1 lahir dua titik setimbang simetris C+ dan C- di (+/- sqrt(b(r-1)), +/- sqrt(b(r-1)), r-1).</p>
<h4>Rumus &amp; prosedur</h4><p>Setel dx/dt = dy/dt = dz/dt = 0; dari y = x diperoleh x(r - 1 - z) = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada nilai klasik sigma = 10, b = 8/3, r = 28: r - 1 = 27; b(r - 1) = (8/3)(27) = 72; sqrt(72) = 6 sqrt(2) ≈ 8,485! Jadi C+ = (+8,485; +8,485; 27) dan C- = (-8,485; -8,485; 27). Latihan: Hitung koordinat C+ dan C- saat r = 4 dan b = 8/3! Kunci: b(r-1) = (8/3)(3) = 8 -&gt; (+/- 2 sqrt(2); +/- 2 sqrt(2); 3).</p>
<h4>Batas Cakupan</h4><p>Perumusan dan titik setimbang sistem Lorenz.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju pemeriksaan sifat kontraksi volume di Subbab B. Sumber: Strogatz (2024), Ch. 9.2.</p>
<h4>Kesalahan umum</h4><p>Salah mengingat posisi z pada C+ dan C- sebagai r alih-alih r - 1.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat disipatif (penyusutan volume ruang fase) sistem Lorenz lewat divergensi medan vektor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung div F = -(sigma + 1 + b) dan menyimpulkan volume selalu menyusut menuju nol.</p>
<h4>Poin bahasan</h4><p>div F = d(dx/dt)/dx + d(dy/dt)/dy + d(dz/dt)/dz = -sigma - 1 - b.</p>
<h4>Definisi &amp; notasi</h4><p>Karena div F &lt; 0 konstan di seluruh ruang 3D, tidak mungkin ada titik tolak murni atau siklus/torus yang mengisi volume 3D.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah ketiga turunan parsial diagonal lalu evaluasi V(t) = V(0) e^{div(F) t}.</p>
<h4>Contoh &amp; latihan</h4><p>Pada parameter klasik (sigma = 10, b = 8/3): div F = -(10 + 1 + 8/3) = -41/3 ≈ -13,67! Volume ruang fase menyusut sebesar e^{-13,67} ≈ 1,16 x 10^{-6} kali dalam hanya 1 satuan waktu! Latihan: Jika V(0) = 1, kira-kira berapa volume tersisa pada t = 0,5? Kunci: e^{-6,833} ≈ 0,00108.</p>
<h4>Batas Cakupan</h4><p>Pembuktian disipasi volume (volume contraction) Lorenz.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 9.2.</p>
<h4>Kesalahan umum</h4><p>Mengira sistem kacau Lorenz harus melestarikan volume seperti sistem Hamiltonian.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan ambang Hopf subkritis r_H pada titik C+ dan C- di mana semua titik setimbang menjadi tak stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung r_H = sigma(sigma + b + 3) / (sigma - b - 1) ≈ 24,74 untuk parameter klasik.</p>
<h4>Poin bahasan</h4><p>r_H = sigma(sigma + b + 3) / (sigma - b - 1), valid bila sigma &gt; b + 1.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk r &gt; 24,74, baik titik asal (0,0,0) maupun kedua mata kupu-kupu C+/C- semuanya tak stabil!</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan sigma = 10 dan b = 8/3 ke rumus r_H.</p>
<h4>Contoh &amp; latihan</h4><p>Pembilang: 10(10 + 8/3 + 3) = 10(47/3) = 470/3. Penyebut: 10 - 8/3 - 1 = 19/3. Maka r_H = 470 / 19 ≈ 24,74! Oleh karena itulah nilai klasik r = 28 (&gt; 24,74) menghasilkan gerak bolak-balik tak berujung di antara dua sayap atraktor. Latihan: Berapa nilai r_H jika sigma = 10 dan b = 2? Kunci: 10(15) / (10 - 2 - 1) = 150 / 7 ≈ 21,43.</p>
<h4>Batas Cakupan</h4><p>Ambang bifurkasi Hopf subkritis sistem Lorenz.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 9.2.</p>
<h4>Kesalahan umum</h4><p>Mengira kekacauan Lorenz mulai tepat di r = 1 saat C+ dan C- baru lahir.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel ringkasan rezim parameter Lorenz (b = 8/3, sigma = 10) untuk r &lt; 1, 1 &lt; r &lt; 24,74, dan r &gt; 24,74.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta transisi lengkap menuju atraktor aneh kupu-kupu.</p>
<h4>Poin bahasan</h4><p>r in [0, 1]: asal stabil. r in (1, 13,926): C+/C- stabil. r in (13,926, 24,74): transien kacau. r &gt; 24,74: atraktor aneh.</p>
<h4>Definisi &amp; notasi</h4><p>Rentang sempit 24,06 &lt; r &lt; 24,74 bahkan memperlihatkan bistabilitas antara C+/C- stabil dan atraktor aneh!</p>
<h4>Rumus &amp; prosedur</h4><p>Catat batas r = 1, r = 24,74, dan titik uji r = 28 dalam satu ringkasan terurut.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = 0,5: semua aliran mati ke (0,0,0). Pada r = 10: aliran melingkar tenang menuju C+ atau C-. Pada r = 28: aliran mengorbit atraktor aneh berbentuk dua sayap kupu-kupu tanpa pernah berulang! Latihan: Ke mana lintasan menuju bila r = 28 dan dimulai tepat di (0, 0, 10)? Kunci: Karena dx/dt = dy/dt = 0 pada sumbu z, ia turun lurus menuju (0, 0, 0) (pengecualian himpunan bervolume nol!).</p>
<h4>Batas Cakupan</h4><p>Peta rezim perilaku sistem Lorenz.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mengulang peta di Subbab E. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Melupakan invariansi sumbu z pada sistem Lorenz.</p>
</details>
<details>
<summary><h3>E. Latihan mengulang peta</h3></summary>
<p><strong>Catatan:</strong> Melatih satu langkah metode Euler sederhana (dt = 0,01) pada sistem Lorenz dari (1, 1, 1) dengan sigma=10, b=8/3, r=28.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung arah kecepatan awal dan posisi satu langkah sesudahnya.</p>
<h4>Poin bahasan</h4><p>x_1 = x_0 + dt * dx/dt; y_1 = y_0 + dt * dy/dt; z_1 = z_0 + dt * dz/dt.</p>
<h4>Definisi &amp; notasi</h4><p>Satu langkah manual mengonkretkan cara komputer mengintegralkan atraktor Lorenz.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dx/dt, dy/dt, dz/dt di (1, 1, 1), kalikan 0,01, lalu tambahkan ke (1, 1, 1).</p>
<h4>Contoh &amp; latihan</h4><p>Di (1, 1, 1): dx/dt = 10(1 - 1) = 0; dy/dt = 28(1) - 1 - 1 = 26; dz/dt = 1(1) - 8/3 = -1,667. Dengan dt = 0,01: x_1 = 1,000; y_1 = 1,260; z_1 = 0,983! Latihan: Hitung dx/dt pada langkah berikutnya di (1,000; 1,260; 0,983)! Kunci: 10(1,260 - 1,000) = +2,60 (x mulai tertarik naik mengikuti y!).</p>
<h4>Batas Cakupan</h4><p>Integrasi satu langkah manual ODE Lorenz.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab F. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung dz/dt sebagai x*y + b*z (salah tanda pada -bz).</p>
</details>
<details>
<summary><h3>F. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa simetri cermin (x, y, z) -&gt; (-x, -y, z) sistem Lorenz terhadap dua sayap kupu-kupu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa kedua sayap atraktor Lorenz simetris.</p>
<h4>Poin bahasan</h4><p>Substitusi x -&gt; -x, y -&gt; -y, z -&gt; z meninggalkan ketiga persamaan tak berubah.</p>
<h4>Definisi &amp; notasi</h4><p>Jika (x(t), y(t), z(t)) adalah solusi, maka (-x(t), -y(t), z(t)) juga merupakan solusi yang sah.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda setiap ruas kiri dan kanan di ketiga persamaan di bawah transformasi tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>dx/dt -&gt; -dx/dt dan sigma(-y - (-x)) = -sigma(y - x) (cocok!). dy/dt -&gt; -dy/dt dan r(-x) - (-y) - (-x)z = -(rx - y - xz) (cocok!). dz/dt -&gt; dz/dt dan (-x)(-y) - bz = xy - bz (cocok!). Latihan: Apakah z -&gt; -z juga merupakan simetri Lorenz? Kunci: Tidak, karena suku -xz berubah tanda menjadi +xz.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju bentuk atraktor aneh di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju sifat geometri atraktor aneh di Bab 8. Sumber: Strogatz (2024), Ch. 9.2.</p>
<h4>Kesalahan umum</h4><p>Mengira sistem Lorenz simetris terhadap bidang z = 0.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Bentuk atraktor aneh</h2></summary>
<p><strong>Catatan:</strong> Bab 8 menjelaskan karakteristik geometris atraktor aneh (strange attractor): himpunan penarik bervolume nol dengan dimensi fraktal di antara 2 dan 3.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan empat jenis atraktor dalam ruang 3D: titik (dimensi 0), siklus batas (dimensi 1), torus (dimensi 2), dan atraktor Lorenz (dimensi ≈ 2,06).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan atraktor biasa berdimensi bulat dari atraktor aneh berdimensi pecahan (fraktal).</p>
<h4>Poin bahasan</h4><p>Dimensi kotak (box-counting): N(eps) ~ (1/eps)^D -&gt; D = lim ln N(eps) / ln(1/eps).</p>
<h4>Definisi &amp; notasi</h4><p>Dimensi fraktal atraktor Lorenz sekitar 2,06 muncul akibat penumpukan berlapis-lapis lembaran tipis seperti adonan kue.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai dimensi D keempat atraktor beserta sifat periodisitas geraknya.</p>
<h4>Contoh &amp; latihan</h4><p>Titik tetap (D=0, diam); siklus batas (D=1, periodik); torus 2D (D=2, kuasi-periodik); Lorenz (D ≈ 2,06, kacau dan memiliki struktur mirip himpunan Cantor di arah tegak lurus lembaran!). Latihan: Mengapa dimensi atraktor Lorenz tidak mungkin tepat 3? Kunci: Karena div F = -13,67 &lt; 0 memaksa volumenya tepat nol.</p>
<h4>Batas Cakupan</h4><p>Perbandingan dimensi keempat kelas atraktor.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 9.3 &amp; 11.4.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua atraktor di ruang 3D pasti memiliki dimensi 3.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi struktur fraktal sederhana lewat himpunan Cantor sepertiga tengah (dimensi D = ln 2 / ln 3 ≈ 0,631).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dimensi keserupaan diri (self-similarity dimension) D = ln(N) / ln(s).</p>
<h4>Poin bahasan</h4><p>D = ln(jumlah salinan kecil N) / ln(faktor skala pembesaran s).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap penampang melintang atraktor aneh memperlihatkan celah berlapis serupa himpunan Cantor.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio logaritma untuk himpunan Cantor dan segitiga Sierpinski sebagai pembanding.</p>
<h4>Contoh &amp; latihan</h4><p>Himpunan Cantor: dibagi 3, tersisa 2 bagian -&gt; D = ln(2)/ln(3) ≈ 0,6309 (kurang dari 1!). Segitiga Sierpinski: dibagi 2 tiap sisi, tersisa 3 segitiga -&gt; D = ln(3)/ln(2) ≈ 1,5850 (antara 1 dan 2!). Latihan: Berapa panjang total himpunan Cantor? Kunci: 1 - (1/3 + 2/9 + 4/27 + ...) = 1 - 1 = 0!</p>
<h4>Batas Cakupan</h4><p>Perhitungan dimensi fraktal keserupaan diri.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 11.2.</p>
<h4>Kesalahan umum</h4><p>Menghitung D = ln(s) / ln(N) (terbalik pembilang dan penyebutnya).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan bagaimana dua sifat tampak bertentangan (tarikan global ke atraktor vs tolakan lokal antar-lintasan) hidup berdampingan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme 'regang lalu lipat' di atas permukaan bervolume nol.</p>
<h4>Poin bahasan</h4><p>Secara global: menarik (volume V -&gt; 0). Secara lokal di permukaan: meregang (lambda_1 &gt; 0).</p>
<h4>Definisi &amp; notasi</h4><p>Kombinasi penarikan dan peregangan memaksa permukaan melipat berulang kali tanpa pernah saling memotong (dijamin ketunggalan ODE).</p>
<h4>Rumus &amp; prosedur</h4><p>Ringkas tiga tanda Lyapunov untuk atraktor kacau 3D: (+, 0, -).</p>
<h4>Contoh &amp; latihan</h4><p>Spektrum Lyapunov atraktor Lorenz klasik: lambda_1 ≈ +0,906 (regangan), lambda_2 = 0 (arah sepanjang lintasan), lambda_3 ≈ -14,57 (penyusutan tajam!). Cek jumlah: 0,906 + 0 - 14,57 = -13,667 = div F! Latihan: Mengapa satu eksponen Lyapunov pada setiap atraktor kontinu non-titik wajib bernilai 0? Kunci: Karena pergeseran tepat sepanjang arah gerak aliran tidak memisah maupun menyatukan.</p>
<h4>Batas Cakupan</h4><p>Spektrum Lyapunov (+, 0, -) dan cek jumlah = div F.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menyangka ketiga eksponen Lyapunov Lorenz semuanya harus positif.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat identitas geometris atraktor aneh menggunakan dimensi, volume, jumlah eksponen positif, dan spektrum Lyapunov.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki format kartu ringkas perbandingan atraktor.</p>
<h4>Poin bahasan</h4><p>Kartu: Nama | D | Volume | Spektrum Lyapunov | Sifat.</p>
<h4>Definisi &amp; notasi</h4><p>Mengecek jumlah lambda_1 + lambda_2 + lambda_3 = div F adalah audit silang numerik paling tajam!</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan keempat atribut berdampingan untuk siklus batas vs atraktor Lorenz.</p>
<h4>Contoh &amp; latihan</h4><p>Siklus batas 3D: D=1 | Vol=0 | (0, -, -) | Periodik. Atraktor Lorenz: D ≈ 2,06 | Vol=0 | (+0,91, 0, -14,57) | Kacau. Latihan: Jika ada spektrum (+0,2, +0,1, -0,8), sistem itu bervolume menyusut atau mengembang? Kunci: Menyusut (jumlah = -0,5 &lt; 0), disebut hyperchaos (dua arah regang!).</p>
<h4>Batas Cakupan</h4><p>Format dokumentasi spektrum atraktor.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab E. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa jumlah spektrum Lyapunov sama dengan divergensi rata-rata.</p>
</details>
<details>
<summary><h3>E. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsekuensi ketunggalan solusi ODE: dua lintasan di atas atraktor aneh tidak pernah benar-benar berpotongan di ruang 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu meluruskan ilusi visual proyeksi 2D (x, z) yang tampak bersilangan.</p>
<h4>Poin bahasan</h4><p>Proyeksi 2D dapat memotong diri sendiri, tetapi lintasan 3D penuh di (x, y, z) tidak pernah berpotongan.</p>
<h4>Definisi &amp; notasi</h4><p>Persilangan pada gambar kupu-kupu Lorenz di kertas terjadi semata karena koordinat y tertekan datar.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa nilai koordinat ketiga (y) pada titik yang tampak bersilangan pada proyeksi (x, z).</p>
<h4>Contoh &amp; latihan</h4><p>Di proyeksi (x, z) dua kurva tampak bertemu seperti angka 8; bila dilihat nilai y-nya, satu melintas di y &gt; 0 (menuju kanan) dan satunya di y &lt; 0 (menuju kiri) tanpa pernah bersentuhan! Latihan: Mengapa teorema Poincare-Bendixson melarang adanya atraktor aneh pada sistem ODE otonom 2D? Kunci: Karena kurva 2D tidak bisa menyeberang di atas kurva lain tanpa melanggar ketunggalan solusi.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju potret fase 3 peubah di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju potret fase sistem tiga peubah di Bab 9. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mengira garis bersilangan pada gambar 2D atraktor Lorenz melanggar teorema ketunggalan ODE.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Potret fase sistem tiga peubah</h2></summary>
<p><strong>Catatan:</strong> Bab 9 memandu pembaca membaca dan memproyeksikan potret fase 3D (bidang xy, xz, yz serta penampang Poincare) agar perilaku sistem tiga peubah mudah dipahami.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan tiga proyeksi ortogonal utama atraktor Lorenz: bidang (x, y), (x, z), dan (y, z).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih bidang proyeksi terbaik untuk menampakkan struktur dua sayap kupu-kupu.</p>
<h4>Poin bahasan</h4><p>Proyeksi (x, z): paling ikonik menampilkan dua sayap simetris di atas z = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada proyeksi (x, y), dua sayap sedikit tumpang tindih; pada (x, z), keduanya terbuka simetris di kiri dan kanan sumbu z.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi letak dua titik C+ dan C- pada masing-masing dari ketiga bidang proyeksi.</p>
<h4>Contoh &amp; latihan</h4><p>C+ = (+8,49; +8,49; 27) dan C- = (-8,49; -8,49; 27). Di bidang (x, z): keduanya berada pada (+8,49; 27) dan (-8,49; 27) terpisah bersih 16,97 satuan! Di bidang (x, y): keduanya di kuadran I dan III. Latihan: Di bidang (x, y), berapa jarak lurus antara proyeksi C+ dan C-? Kunci: sqrt(16,97^2 + 16,97^2) = 24 satuan!</p>
<h4>Batas Cakupan</h4><p>Pemilihan bidang proyeksi optimal sistem 3D.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan dua titik sama-sama berimpit hanya karena kebetulan segaris dari satu sudut pandang.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan penampang Poincare (bidang potong melintang, misal z = 27) untuk mereduksi dinamika 3D ke peta diskret 2D/1D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencatat urutan titik perpotongan ke atas (dz/dt &gt; 0) atau ke bawah (dz/dt &lt; 0) pada bidang potong.</p>
<h4>Poin bahasan</h4><p>Penampang Poincare S = {(x, y, z) | z = 27, dz/dt &lt; 0}.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan satu arah (misal hanya dz/dt &lt; 0) wajib dijaga agar penampang menjadi pemetaan P yang konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat titik setiap kali kurva menembus bidang z = 27 dari atas ke bawah.</p>
<h4>Contoh &amp; latihan</h4><p>Jika suatu atraktor berupa siklus batas sederhana, penampang Poincare hanya menghasilkan 1 titik diam. Bila torus kuasi-periodik, muncul lingkaran tertutup titik. Bila atraktor Lorenz kacau, muncul pita titik tipis terstruktur! Latihan: Apa yang terlihat pada penampang Poincare jika suatu siklus periode-2 menembus bidang dua kali searah? Kunci: Tepat 2 titik yang bergantian.</p>
<h4>Batas Cakupan</h4><p>Reduksi dimensi via penampang Poincare.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 8.7 &amp; 9.4.</p>
<h4>Kesalahan umum</h4><p>Mencampur perpotongan arah naik (dz/dt &gt; 0) dan turun (dz/dt &lt; 0) pada satu peta Poincare.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan peta puncak Lorenz (Lorenz return map): memplot z_{n+1} terhadap z_n dari deret puncak lokal z(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat bagaimana sistem 3D kontinu direduksi menjadi peta 1D mirip peta tenda yang miring tajam!</p>
<h4>Poin bahasan</h4><p>Peta puncak: z_{n+1} = g(z_n), dengan z_n adalah nilai maksimum lokal ke-n variabel z(t).</p>
<h4>Definisi &amp; notasi</h4><p>Karena kemiringan |g'(z)| &gt; 1 di hampir seluruh domain puncak Lorenz, terbukti tidak ada siklus batas stabil pada r = 28!</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil semua titik puncak z(t) (saat dz/dt = 0 dan d^2z/dt^2 &lt; 0), lalu pasangkan (z_n, z_{n+1}).</p>
<h4>Contoh &amp; latihan</h4><p>Hasil klasik Lorenz (1963) menunjukkan pasangan (z_n, z_{n+1}) nyaris jatuh tepat pada satu kurva lancip tunggal berbentuk huruf V terbalik! Latihan: Mengapa kemiringan |g'(z)| &gt; 1 di mana-mana memustahilkan siklus batas stabil? Kunci: Karena setiap titik tetap z* memenuhi |g'(z*)| &gt; 1 sehingga selalu tak stabil.</p>
<h4>Batas Cakupan</h4><p>Peta pengembalian Lorenz (Lorenz map) ke 1D.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 9.4.</p>
<h4>Kesalahan umum</h4><p>Mengira peta puncak Lorenz hanya berlaku pada sistem diskret seperti peta logistik.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan potret fase 3D mencakup domain batas (trapping region), titik setimbang, proyeksi utama, dan penampang Poincare.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terbiasa menyajikan anatomi sistem 3D secara terstruktur dan lengkap.</p>
<h4>Poin bahasan</h4><p>Empat komponen kartu potret fase 3D.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk sistem Lorenz, seluruh lintasan akhirnya memasuki sebuah elipsoid pembatas tertutup (trapping region).</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan keempat komponen dalam satu paragraf atau blok catatan terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem Lorenz (r=28): Trapping region berupa elipsoid terbatas; 3 titik setimbang tak stabil (0,0,0), C+, C-; proyeksi terbaik (x, z); peta puncak z_{n+1} berbentuk tenda tajam dengan |g'| &gt; 1. Latihan: Sebutkan 1 informasi yang hilang bila kita hanya melihat deret waktu x(t) tanpa potret fase 3D! Kunci: Geometri perpindahan antar dua sayap dan struktur lapisan atraktor.</p>
<h4>Batas Cakupan</h4><p>Standar dokumentasi potret fase 3D.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mengulang peta di Subbab E. Sumber: Strogatz (2024), Ch. 9.2-9.4.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan verifikasi arah perpotongan saat melaporkan penampang Poincare.</p>
</details>
<details>
<summary><h3>E. Latihan mengulang peta</h3></summary>
<p><strong>Catatan:</strong> Melatih pembacaan 3 pasangan berurutan pada peta puncak z_{n+1} untuk menentukan apakah puncak berikutnya naik atau turun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan garis diagonal z_{n+1} = z_n sebagai pembanding cepat pada grafik return map.</p>
<h4>Poin bahasan</h4><p>Jika titik (z_n, z_{n+1}) di atas garis diagonal -&gt; z_{n+1} &gt; z_n (puncak naik). Di bawah -&gt; puncak turun.</p>
<h4>Definisi &amp; notasi</h4><p>Sama seperti cobweb peta logistik, perpotongan kurva dengan garis diagonal menandai siklus periode-1 tak stabil!</p>
<h4>Rumus &amp; prosedur</h4><p>Diberikan 4 puncak lokal berurutan z = [31, 38, 43, 33]: bentuk 3 pasangan (z_n, z_{n+1}) dan tandai terhadap diagonal.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan 1: (31, 38) -&gt; di atas diagonal (naik +7). Pasangan 2: (38, 43) -&gt; di atas diagonal (naik +5). Pasangan 3: (43, 33) -&gt; di bawah diagonal (turun -10, melompat ke sayap yang lain!). Latihan: Puncak mana yang paling dekat memicu perpindahan sayap? Kunci: Puncak tinggi z = 43 yang melampaui ambang puncak tenda.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju tafsiran kekacauan pada model di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju tafsiran kekacauan pada model terapan di Bab 10. Sumber: Strogatz (2024), Ch. 9.4.</p>
<h4>Kesalahan umum</h4><p>Lupa menarik garis identitas z_{n+1} = z_n saat membaca return map.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran kekacauan pada model</h2></summary>
<p><strong>Catatan:</strong> Bab 10 menjelaskan cara menafsirkan munculnya perilaku kacau dalam model fisika, biologi, dan ekologi tanpa salah mengiranya sebagai galat program atau derau acak murni.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menafsirkan fluktuasi tajam tak berulang pada model populasi serangga tahunan x_{n+1} = r x_n (1 - x_n) dengan r = 3,9.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan ledakan dan kejatuhan populasi akibat kekacauan intrinsik dari faktor cuaca luar.</p>
<h4>Poin bahasan</h4><p>Pada r = 3,9, sistem tanpa gangguan luar pun dapat anjlok dari x = 0,975 ke x = 0,095 hanya dalam 1 musim!</p>
<h4>Definisi &amp; notasi</h4><p>Keberadaan kekacauan memperingatkan peneliti agar tidak terburu-buru menyalahkan bencana luar atas fluktuasi drastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dua iterasi berturutan dari x_0 = 0,50 pada r = 3,9 untuk menyaksikan anjlokan 1 musim.</p>
<h4>Contoh &amp; latihan</h4><p>x_0 = 0,5000. x_1 = 3,9(0,25) = 0,9750 (ledakan populasi hampir penuh!). x_2 = 3,9(0,9750)(0,0250) = 0,0951 (anjlok lebih dari 90% dalam 1 tahun tanpa ada hama atau kemarau!). Latihan: Berapa x_3 sesudahnya? Kunci: 3,9(0,0951)(0,9049) = 0,3356 (pulih kembali ke sepertiga daya dukung).</p>
<h4>Batas Cakupan</h4><p>Tafsiran ekologis fluktuasi drastis deterministik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Langsung menuduh perubahan iklim atau bug kode saat melihat anjlokan 90% pada r = 3,9.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah deret tampak acak tersebut benar-benar memiliki struktur deterministik melalui plot (x_n, x_{n+1}).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan derau acak sejati (awan titik menyebar rata) dari kekacauan deterministik (titik jatuh di satu kurva mulus).</p>
<h4>Poin bahasan</h4><p>Plot lag-1: pasangkan setiap x_n di sumbu horizontal dan x_{n+1} di sumbu vertikal.</p>
<h4>Definisi &amp; notasi</h4><p>Jika data berasal dari generator acak murni, bidang (x_n, x_{n+1}) terisi penuh secara merata. Jika dari peta logistik, semua titik menempel tepat pada parabola!</p>
<h4>Rumus &amp; prosedur</h4><p>Uji tiga pasangan berurutan (x_n, x_{n+1}) untuk memeriksa apakah keduanya membentuk kurva teratur.</p>
<h4>Contoh &amp; latihan</h4><p>Pasangan Subbab A: (0,500; 0,975), (0,975; 0,095), (0,095; 0,336) semuanya tepat jatuh pada parabola y = 3,9 x (1 - x). Tidak ada penyebaran acak di luar kurva! Latihan: Apa yang akan terlihat di plot (x_n, x_{n+1}) jika deret berasal dari lemparan koin acak? Kunci: Hanya 4 titik sudut yang semuanya terisi merata.</p>
<h4>Batas Cakupan</h4><p>Uji diagnostik plot lag-1 (chaos vs derau acak).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 9.4.</p>
<h4>Kesalahan umum</h4><p>Hanya melihat grafik waktu x_n terhadap n lalu menyimpulkan 'ini derau acak'.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan batas model: perilaku kacau pada model sederhana menuntut pengujian stabilitas numerik dan analisis kepekaan parameter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan ramalan jangka pendek (masih andal) dari ramalan statistik jangka panjang (rata-rata, sebaran).</p>
<h4>Poin bahasan</h4><p>Ramalan titik individual gagal di t &gt;&gt; T_L; ramalan sifat statistik (sebaran atraktor) tetap stabil!</p>
<h4>Definisi &amp; notasi</h4><p>Pada cuaca, kita tidak bisa meramal hujan tepat 30 hari dari sekarang, namun kita tetap bisa meramal iklim/musim rata-rata.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan pertanyaan ramalan menjadi 'jangka pendek presisi' vs 'statistik jangka panjang'.</p>
<h4>Contoh &amp; latihan</h4><p>Meski lintasan x_n pada r = 4 tidak dapat diramal setelah 15 langkah, distribusi titiknya dalam jangka panjang selalu mengikuti sebaran tetap (arcsine distribution) dengan rata-rata tepat 0,50! Latihan: Mengapa rata-rata iklim dapat diprediksi meski cuaca harian bersifat kacau? Kunci: Karena atraktor itu sendiri tetap stabil terhadap perubahan kondisi awal.</p>
<h4>Batas Cakupan</h4><p>Stabilitas statistik atraktor meski lintasan tak terduga.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 9.3 &amp; 10.3.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa kekacauan membuat ilmu pengetahuan tidak dapat meramal apa pun sama sekali.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat dua jenis keluaran model kacau secara terpisah: horizon prediksi deterministik vs ringkasan statistik atraktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca tidak mencampuradukkan ketidakpastian titik tunggal dengan stabilitas rata-rata jangka panjang.</p>
<h4>Poin bahasan</h4><p>Format catatan: Horizon T_L | Rentang [min, maks] | Rata-rata jangka panjang | Bentuk plot lag-1.</p>
<h4>Definisi &amp; notasi</h4><p>Pencatatan ganda mencegah klaim berlebihan pada ramalan titik.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keempat metrik pada laporan analisis model kacau.</p>
<h4>Contoh &amp; latihan</h4><p>Peta logistik r = 4: T_L = 1,44 langkah | Rentang penuh [0, 1] | Rata-rata = 0,50 | Plot lag-1: parabola sempurna. Latihan: Sebutkan 1 hal yang wajib diuji bila seorang rekan menyatakan 'data ini murni acak'! Kunci: Gambar plot lag-1 (x_n, x_{n+1}) untuk memeriksa ada tidaknya kurva deterministik.</p>
<h4>Batas Cakupan</h4><p>Standar pelaporan model berpotensi kacau.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mengulang peta di Subbab E. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Menyajikan ramalan titik langkah ke-50 dari model kacau tanpa menyebut horizon T_L.</p>
</details>
<details>
<summary><h3>E. Latihan mengulang peta</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan nilai rata-rata dari 4 iterasi Subbab 10A lalu memeriksa jaraknya terhadap batas domain [0, 1].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terbiasa menghitung ringkasan dasar deret kacau sambil memverifikasi kurva lag-1.</p>
<h4>Poin bahasan</h4><p>Deret: [0,5000; 0,9750; 0,0951; 0,3356].</p>
<h4>Definisi &amp; notasi</h4><p>Pada deret pendek 4 titik, rata-rata sampel masih bisa berfluktuasi cukup jauh dari rata-rata jangka panjang.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata dan rentang (maks - min) keempat nilai tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Jumlah = 1,9057; rata-rata = 1,9057 / 4 = 0,4764; rentang = 0,9750 - 0,0951 = 0,8799! Latihan: Hitung x_4 pada r = 3,9 dari x_3 = 0,3356 dan cek apakah jatuh tepat di parabola! Kunci: 3,9(0,3356)(0,6644) = 0,8696.</p>
<h4>Batas Cakupan</h4><p>Latihan ringkasan statistik dasar pada deret kacau.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab F. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Mengira rata-rata 4 titik sudah tepat sama dengan rata-rata jangka panjang.</p>
</details>
<details>
<summary><h3>F. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa sensitivitas model r = 3,9 terhadap selisih kecil parameter (r = 3,9 vs r = 3,901) bukan hanya kondisi awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyadari bahwa galat pengukuran parameter juga memisahkan lintasan secara eksponensial di zona kacau.</p>
<h4>Poin bahasan</h4><p>Uji dua parameter berdekatan r_1 = 3,900 dan r_2 = 3,901 dari titik awal sama x_0 = 0,5000.</p>
<h4>Definisi &amp; notasi</h4><p>Sensitivitas terhadap parameter bekerja mirip sensitivitas kondisi awal: setelah 1 langkah muncul selisih x_1 - y_1 yang lalu membesar eksponensial.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x_1, y_1 dan x_2, y_2 lalu lihat rasio pembesaran selisihnya.</p>
<h4>Contoh &amp; latihan</h4><p>x_0 = y_0 = 0,5000. n=1: x_1 = 0,97500, y_1 = 0,97525 (d_1 = 0,00025). n=2: x_2 = 0,09506, y_2 = 0,09416 (d_2 = 0,00090, membesar 3,6 kali hanya dalam 1 langkah!). Latihan: Mengapa d_2 tumbuh begitu cepat di dekat x_1 = 0,975? Kunci: Karena |f'(0,975)| = 3,9 |1 - 1,95| = 3,705 (kemiringan sangat curam!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju batas ramalan jangka panjang di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju perhitungan batas ramalan jangka panjang di Bab 11. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek kepekaan terhadap x_0 sambil menganggap ketidakpastian parameter r aman.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Batas ramalan jangka panjang</h2></summary>
<p><strong>Catatan:</strong> Bab 11 merumuskan secara kuantitatif batas waktu prediktabilitas (horizon ramalan) berdasarkan galat pengukuran awal, ambang toleransi, dan eksponen Lyapunov.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung horizon ramalan t_H untuk sistem dengan galat awal delta_0 = 10^{-4}, toleransi galat maksimum Delta = 0,1, dan lambda = 0,5/hari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus t_H = (1 / lambda) ln(Delta / delta_0).</p>
<h4>Poin bahasan</h4><p>delta_0 e^{lambda t_H} = Delta -&gt; t_H = (1 / lambda) ln(Delta / delta_0).</p>
<h4>Definisi &amp; notasi</h4><p>Di luar t_H, ramalan titik individu memiliki peluang meleset melampaui toleransi yang diterima.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio Delta / delta_0, ambil ln, lalu bagi lambda.</p>
<h4>Contoh &amp; latihan</h4><p>Delta / delta_0 = 0,1 / 0,0001 = 1.000. ln(1.000) ≈ 6,9078. Maka t_H = 6,9078 / 0,5 = 13,82 hari (sekitar 2 minggu!). Latihan: Bila toleransi diperbesar dari 0,1 menjadi 0,2, berapa tambahan waktu ramalan? Kunci: ln(2) / 0,5 = 1,39 hari saja (total 15,20 hari).</p>
<h4>Batas Cakupan</h4><p>Rumus eksak horizon ramalan deterministik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju pemeriksaan hasil di Subbab B. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Memakai logaritma basis 10 (log10) alih-alih logaritma natural (ln) pada rumus e^{lambda t}.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali nilai t_H dengan menyubstitusi balik ke delta_0 e^{lambda t_H}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan satuan waktu lambda dan t_H konsisten (misal keduanya per hari).</p>
<h4>Poin bahasan</h4><p>Uji balik: delta_0 * exp(lambda * t_H) == Delta.</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan paling umum dalam t_H adalah salah satuan (lambda per detik dicampur dengan t_H dalam menit).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung exp(0,5 * 13,82) lalu kalikan 0,0001.</p>
<h4>Contoh &amp; latihan</h4><p>exp(6,91) = 1.002,2. Dikalikan 0,0001 = 0,1002 ≈ 0,1 (cocok!). Latihan: Jika lambda = 0,5 / jam tetapi orang ingin t_H dalam hari, bagaimana caranya? Kunci: Konversi lambda = 12 / hari atau bagi hasil jam dengan 24.</p>
<h4>Batas Cakupan</h4><p>Audit satuan dan uji balik rumus t_H.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mencampur satuan jam dan hari antara lambda dan t_H.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan metode alternatif mengatasi batas t_H: peramalan ansambel (ensemble forecasting).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa menjalankan banyak lintasan dari titik awal sedikit berbeda menghasilkan peluang yang jauh lebih jujur.</p>
<h4>Poin bahasan</h4><p>Ansambel: bangkitkan M kondisi awal di dalam bola ketidakpastian delta_0 lalu amati sebaran hasil di waktu t.</p>
<h4>Definisi &amp; notasi</h4><p>Saat t &lt; t_H semua anggota ansambel mengumpul rapat (keyakinan tinggi); saat t &gt; t_H mereka menyebar menutupi seluruh atraktor (keyakinan rendah).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan lebar sebaran ansambel pada t = 3 hari vs t = 20 hari.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam prakiraan cuaca modern, lembaga meteorologi menulis 'peluang hujan 70%' alih-alih 'pasti hujan', berdasarkan berapa dari M = 50 simulasi ansambel yang menghasilkan hujan. Latihan: Apa arti praktis jika 25 dari 50 anggota ansambel hujan dan 25 cerah? Kunci: Sistem sudah melampaui horizon prediktabilitas titik untuk lokasi tersebut.</p>
<h4>Batas Cakupan</h4><p>Konsep ensemble forecasting sebagai solusi praktis chaos.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Melaporkan rata-rata ansambel sebagai angka pasti saat anggota ansambel tersebar lebar.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mendokumentasikan analisis batas ramalan dengan format: Sistem | lambda | delta_0 | Delta | t_H | Strategi Ansambel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki format komunikasi batas prediktabilitas yang siap dipakai di laporan.</p>
<h4>Poin bahasan</h4><p>Enam kolom ringkas prediktabilitas.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu sebutkan asumsi galat awal delta_0 agar pembaca tahu apa yang menentukan nilai t_H.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keenam kolom menggunakan kasus cuaca Subbab A.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem: Model Cuaca Sederhana | lambda = 0,5/hari | delta_0 = 10^{-4} | Delta = 0,1 | t_H = 13,8 hari | Ansambel: wajib untuk t &gt; 7 hari. Latihan: Berapa nilai t_H bila galat awal diperkecil menjadi 10^{-6}? Kunci: ln(10^5) / 0,5 = 11,5129 / 0,5 = 23,03 hari.</p>
<h4>Batas Cakupan</h4><p>Format laporan batas prediktabilitas.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab E. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menyebut horizon ramalan tetap '14 hari' tanpa menyertakan asumsi delta_0 dan Delta.</p>
</details>
<details>
<summary><h3>E. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan pertumbuhan galat eksponensial pada sistem kacau (t_H logaritmik) melawan sistem non-kacau linier (t_H polinomial/tak terhingga).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan secara numerik keuntungan perbaikan sensor 10x pada dua kelas sistem.</p>
<h4>Poin bahasan</h4><p>Kacau: tambah waktu tetap (ln 10)/lambda. Non-kacau stabil: galat menyusut menuju nol.</p>
<h4>Definisi &amp; notasi</h4><p>Pada sistem stabil, memperbaiki akurasi awal bahkan tidak mengubah tujuan akhir lintasan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tambahan hari t_H tiap kali delta_0 diperkecil 10 kali lipat pada lambda = 0,5/hari.</p>
<h4>Contoh &amp; latihan</h4><p>Tambahan = ln(10) / 0,5 = 2,3026 / 0,5 = +4,61 hari setiap 10x perbaikan sensor! Dari 10^{-2} (4,6 hari) -&gt; 10^{-3} (9,2 hari) -&gt; 10^{-4} (13,8 hari). Latihan: Berapa perbaikan akurasi awal untuk menambah 13,8 hari lagi? Kunci: 1.000 kali lebih teliti (menjadi 10^{-7})!</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju tabel lintasan peta logistik di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju tabel lintasan peta logistik di Bab 12. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap tambahan hari ramalan dari perbaikan sensor terus membesar secara berlipat.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Tabel lintasan peta logistik</h2></summary>
<p><strong>Catatan:</strong> Bab 12 merangkum perilaku seluruh rezim parameter peta logistik dalam satu tabel referensi terstruktur lengkap dengan kolom parameter, perilaku, dan contoh pengisian.</p>
<details>
<summary><h3>A. Kolom nilai parameter</h3></summary>
<p><strong>Catatan:</strong> Menetapkan pembagian selang parameter r dari 0 hingga 4 secara rapat tanpa tumpang tindih maupun celah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membagi [0, 4] menjadi enam selang utama yang mewakili semua transisi kualitatif.</p>
<h4>Poin bahasan</h4><p>[0, 1), [1, 3), [3, 3,4495), [3,4495, 3,5441), [3,5441, 3,56995), dan [3,56995, 4].</p>
<h4>Definisi &amp; notasi</h4><p>Setiap titik batas merupakan titik bifurkasi nyata (transkritikal, flip/periode-ganda, atau akumulasi r_inf).</p>
<h4>Rumus &amp; prosedur</h4><p>Susun selang secara berurutan menaik dari 0 sampai 4 dan pastikan batas kanan baris k sama dengan batas kiri baris k+1.</p>
<h4>Contoh &amp; latihan</h4><p>Selang 1: 0 &lt;= r &lt; 1; Selang 2: 1 &lt;= r &lt; 3; Selang 3: 3 &lt; r &lt; 3,4495; Selang 4: 3,4495 &lt; r &lt; 3,5441; Selang 5: 3,5441 &lt; r &lt; 3,56995; Selang 6: 3,56995 &lt;= r &lt;= 4. Latihan: Di selang mana r = 3,50 berada? Kunci: Selang 4 (siklus periode-4 stabil!).</p>
<h4>Batas Cakupan</h4><p>Struktur kolom selang parameter tanpa celah.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju kolom perilaku di Subbab B. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Menulis rentang [1, 3] dan [3, 4] sehingga seluruh kaskade periode-ganda tersembunyi.</p>
</details>
<details>
<summary><h3>B. Kolom perilaku</h3></summary>
<p><strong>Catatan:</strong> Menetapkan deskripsi singkat, tanda Lyapunov, dan jumlah titik atraktor untuk setiap baris selang parameter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghubungkan setiap selang dengan ciri atraktor dan tanda lambda.</p>
<h4>Poin bahasan</h4><p>Punah (lambda&lt;0), Titik tetap stabil (lambda&lt;0), Periode-2 (lambda&lt;0), Periode-4 (lambda&lt;0), Periode-8.. (lambda&lt;=0), Kacau berjendela (umumnya lambda&gt;0).</p>
<h4>Definisi &amp; notasi</h4><p>Menambahkan catatan khusus 'jendela periode-3 di r ≈ 3,83' pada baris terakhir mencegah salah tafsir.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasangkan setiap selang dari Subbab A dengan perilaku, jumlah titik atraktor, dan tanda lambda.</p>
<h4>Contoh &amp; latihan</h4><p>Selang 2 (1&lt;r&lt;3): 1 titik tetap x*=1-1/r, lambda&lt;0. Selang 3 (3&lt;r&lt;3,4495): siklus 2 titik, lambda&lt;0. Selang 6: atraktor kacau (diselingi jendela periodik stabil), lambda&gt;0 hampir di semua r. Latihan: Pada selang mana f'(x*_2) negatif namun |f'| &lt; 1? Kunci: Pada 2 &lt; r &lt; 3 (konvergensi zig-zag menuju titik tetap!).</p>
<h4>Batas Cakupan</h4><p>Pengisian kolom perilaku dan tanda Lyapunov.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh pengisian lengkap di Subbab C. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Menulis 'lambda &gt; 0 di semua titik [3,57; 4]' tanpa menyebut pengecualian jendela periodik.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Mengisi satu sampel numerik (r_uji, x_0, perilaku jangka panjang) ke dalam masing-masing dari keenam baris tabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih memverifikasi klasifikasi tiap selang dengan perhitungan nyata.</p>
<h4>Poin bahasan</h4><p>Titik uji: r = 0,5; 2,5; 3,2; 3,5; 3,55; 3,9.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap baris harus memiliki contoh nilai r uji yang benar-benar jatuh di dalam selangnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan satu nilai r uji per baris dan cantumkan titik atraktornya.</p>
<h4>Contoh &amp; latihan</h4><p>r=0,5 -&gt; menuju 0. r=2,5 -&gt; menuju 0,600. r=3,2 -&gt; {0,513; 0,800}. r=3,5 -&gt; siklus 4 titik {0,383; 0,827; 0,501; 0,875}. r=3,9 -&gt; kacau di sekitar [0,09; 0,975]. Latihan: Pada r = 3,5, cek satu langkah dari 0,501! Kunci: 3,5(0,501)(0,499) = 0,875 (cocok!).</p>
<h4>Batas Cakupan</h4><p>Contoh pengisian penuh enam baris tabel.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Memasukkan nilai r = 3,6 pada baris periode-4.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi keakuratan siklus 4 titik pada r = 3,5 dengan menghitung satu putaran penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek kebenaran tabel dengan uji iterasi balik.</p>
<h4>Poin bahasan</h4><p>x_0 = 0,5009 -&gt; x_1 -&gt; x_2 -&gt; x_3 -&gt; x_4 ≈ 0,5009.</p>
<h4>Definisi &amp; notasi</h4><p>Kesesuaian putaran 4 langkah membuktikan titik tersebut benar anggota atraktor periode-4.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 4 langkah iterasi r = 3,5 dari 0,5009.</p>
<h4>Contoh &amp; latihan</h4><p>x_0=0,5009 -&gt; x_1=0,8750 -&gt; x_2=3,5(0,8750)(0,1250)=0,3828 -&gt; x_3=3,5(0,3828)(0,6172)=0,8269 -&gt; x_4=3,5(0,8269)(0,1731)=0,5009! Cocok hingga 4 desimal! Latihan: Hitung f'(0,5009) untuk melihat mengapa siklus ini sangat stabil! Kunci: 3,5(1 - 1,0018) = -0,0063 (sangat dekat 0, nyaris superstabil!).</p>
<h4>Batas Cakupan</h4><p>Verifikasi tertutup siklus periode-4.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Mempercayai angka tabel tanpa melakukan minimal satu uji iterasi balik.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyimpan tabel lintasan lengkap sebagai lembar rujukan sebelum masuk ke kesalahan umum dan latihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki referensi cepat peta logistik untuk seluruh sisa buku.</p>
<h4>Poin bahasan</h4><p>Lengkapi dengan catatan nilai r_inf ≈ 3,56995 dan r_periode3 ≈ 3,8284.</p>
<h4>Definisi &amp; notasi</h4><p>Satu tabel yang akurat menghemat waktu saat menyelesaikan soal campuran di Bab 14.</p>
<h4>Rumus &amp; prosedur</h4><p>Arsipkan keenam baris lengkap bersama contoh nilai uji masing-masing.</p>
<h4>Contoh &amp; latihan</h4><p>Catatan kaki tabel: 'Batas presisi r = 3,5: empat titik atraktor {0,3828; 0,5009; 0,8269; 0,8750}. Transisi ke periode-8 terjadi di r ≈ 3,5441.' Latihan: Sebutkan 1 perbedaan antara r = 3,5 dan r = 3,55! Kunci: r = 3,5 berperiode 4 sedangkan r = 3,55 berperiode 8.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju kesalahan umum kekacauan di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju kesalahan umum analisis kekacauan di Bab 13. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memperbarui catatan saat angka r digeser melewati 3,5441.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum kekacauan</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membedah tiga kekeliruan paling sering muncul dalam analisis kekacauan: menyimpulkan kacau dari satu lintasan, salah hitung iterasi, dan mengabaikan pembulatan.</p>
<details>
<summary><h3>A. Menyimpulkan kacau dari satu lintasan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahaya menyimpulkan perilaku kacau hanya karena satu grafik waktu tampak acak pada 20 langkah awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan gerak transien panjang (long transient) dari atraktor kacau sejati.</p>
<h4>Poin bahasan</h4><p>Wajib membuang transien awal (burn-in) dan menguji &gt;= 2 kondisi awal berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Di dekat batas bifurkasi seperti r = 3,00 atau r = 3,449, lintasan membutuhkan puluhan langkah sebelum akhirnya tenang di titik tetap/siklus!</p>
<h4>Rumus &amp; prosedur</h4><p>Buang 50-100 iterasi awal sebelum memeriksa periodisitas dan tanda Lyapunov.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = 3,001, jika mulai dari x_0 = 0,20, lintasan masih bergoyang lebar selama belasan langkah sebelum akhirnya tenang di sekitar periode-2. Bila hanya memplot 15 langkah awal, tampak seperti kacau! Latihan: Apa dua syarat tambahan sebelum suatu deret boleh dicap kacau? Kunci: (1) Perilaku aperiodik bertahan setelah transien dibuang; (2) eksponen Lyapunov &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Pemisahan gerak transien dari kekacauan sejati.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju kesalahan hitung iterasi di Subbab B. Sumber: Strogatz (2024), Ch. 10.1-10.3.</p>
<h4>Kesalahan umum</h4><p>Menilai sifat jangka panjang dari 10-20 langkah pertama saja.</p>
</details>
<details>
<summary><h3>B. Salah menghitung iterasi</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kesalahan urutan operasi saat menjalankan peta logistik atau peta 2x mod 1 secara manual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah salah substitusi nilai x_{n-1} alih-alih x_n atau lupa kurung (1 - x_n).</p>
<h4>Poin bahasan</h4><p>Kesalahan klasik: menulis r * x_n - x_n^2 (lupa mengalikan r pada suku x_n^2!).</p>
<h4>Definisi &amp; notasi</h4><p>Satu kekeliruan aritmetika pada langkah ke-2 langsung mengubah seluruh lintasan selanjutnya di rezim kacau.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu hitung dalam bentuk terfaktor r * [x_n * (1 - x_n)] dan verifikasi domain [0, 1].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r = 4, x = 0,5: rumus benar 4 * 0,5 * 0,5 = 1,0. Rumus salah (4*0,5 - 0,5^2) = 2 - 0,25 = 1,75 (langsung ketahuan salah karena &gt; 1!). Latihan: Apa indikator tercepat bahwa satu langkah iterasi peta logistik salah hitung? Kunci: Hasil keluar dari selang [0, 1].</p>
<h4>Batas Cakupan</h4><p>Pencegahan kesalahan aljabar pada iterasi manual.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju bahaya pembulatan di Subbab C. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Menjabarkan r x (1 - x) menjadi r x - x^2.</p>
</details>
<details>
<summary><h3>C. Mengabaikan pembulatan</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bagaimana pembulatan 2-3 desimal memicu divergensi besar atau menciptakan siklus palsu di komputer maupun hitungan tangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memahami bahwa pembulatan bertindak tepat seperti gangguan kondisi awal delta_0.</p>
<h4>Poin bahasan</h4><p>Galat pembulatan 0,001 pada peta r = 4 membesar 2^n x 0,001 sehingga menghancurkan ketepatan dalam 10 langkah!</p>
<h4>Definisi &amp; notasi</h4><p>Pada aritmetika terbatas (floating point), bahkan dua program yang berbeda urutan perkaliannya: r*x*(1-x) vs r*x - r*x*x akan menghasilkan lintasan berbeda!</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan minimal 4 desimal (manual) atau double precision 64-bit (komputer) dan hindari pembulatan antara.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = 4, x_0 = 0,2: hitung eksak memberi x_4 = 0,8219. Jika di setiap langkah dibulatkan ke 2 desimal (0,64 -&gt; 0,92 -&gt; 0,29 -&gt; 0,82, lalu x_5 = 0,59 vs eksak 0,5855), pergeseran cepat melebar di x_6 dan x_7! Latihan: Mengapa di komputer r = 4 pada x_0 = 0,2 dengan presisi 10^{-15} pun akan meleset setelah sekitar 50 langkah? Kunci: Karena 2^50 * 10^{-15} ≈ 1,1 &gt; 1.</p>
<h4>Batas Cakupan</h4><p>Dampak nyata galat pembulatan pada sistem kacau.</p>
<h4>Keterkaitan</h4><p>Menuju cara memperbaiki kesalahan di Subbab D. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Membulatkan hasil antara peta logistik ke 1 atau 2 desimal.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menyusun ceklis 3 langkah memperbaiki kejanggalan hasil simulasi kekacauan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan keandalan kesimpulan analisis dengan uji presisi ganda.</p>
<h4>Poin bahasan</h4><p>Ceklis: (1) uji domain [0, 1]; (2) bandingkan hasil r*x*(1-x) dengan r*x - r*x^2; (3) uji dua presisi berbeda (4 desimal vs 6 desimal).</p>
<h4>Definisi &amp; notasi</h4><p>Langkah (3) langsung menunjukkan tepat sampai iterasi ke berapa angka hasil dapat dipercaya.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan kedua perhitungan paralel dan tandai langkah terakhir tempat selisih &lt; 0,01.</p>
<h4>Contoh &amp; latihan</h4><p>Jika hasil presisi 4 desimal dan 6 desimal sepakat sampai n = 8 lalu berpisah di n = 9, maka laporkan hanya n = 0..8 sebagai ramalan titik yang andal! Latihan: Apa yang harus dilakukan bila seseorang hanya butuh sifat statistik (seperti rata-rata)? Kunci: Gunakan N besar (misal 1.000 langkah setelah burn-in) karena rata-rata tetap stabil meski titik individu berpisah.</p>
<h4>Batas Cakupan</h4><p>Prosedur validasi numerik sistem kacau.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mengulang peta di Subbab E. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji sensitivitas pembulatan sebelum melaporkan angka iterasi panjang.</p>
</details>
<details>
<summary><h3>E. Latihan mengulang peta</h3></summary>
<p><strong>Catatan:</strong> Melatih perbandingan langsung antara r = 3,8 tanpa pembulatan antara (4 desimal) vs dibulatkan 2 desimal dari x_0 = 0,40.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyaksikan sendiri lahirnya perbedaan besar akibat pembulatan hanya dalam 3 langkah.</p>
<h4>Poin bahasan</h4><p>x_{n+1} = 3,8 x_n (1 - x_n).</p>
<h4>Definisi &amp; notasi</h4><p>Efek pembulatan di langkah awal bertindak sebagai delta_0 yang membesar di langkah-langkah berikut.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jalur A (4 desimal) dan jalur B (bulatkan 2 desimal tiap langkah) untuk n = 1, 2, 3.</p>
<h4>Contoh &amp; latihan</h4><p>Jalur A: x_1=0,9120, x_2=0,3050, x_3=0,8055. Jalur B: x_1=0,91, x_2=3,8(0,91)(0,09)=0,31, x_3=3,8(0,31)(0,69)=0,81. Selisih sudah muncul 0,005 di n=3 dan langsung melebar pada n=4! Latihan: Hitung x_4 untuk Jalur A (0,8055) vs Jalur B (0,81)! Kunci: A: 0,5953; B: 0,5848 (selisih melompat lebih dari 0,010!).</p>
<h4>Batas Cakupan</h4><p>Eksperimen langsung dampak pembulatan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab F. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Mengira selisih 0,002 di langkah pertama tidak akan pernah tumbuh menjadi lebih dari 0,01.</p>
</details>
<details>
<summary><h3>F. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah dua lintasan dengan bentuk aljabar setara (r x(1-x) vs r x - r x^2) memisah setelah banyak langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengenal konsep shadowing lemma secara intuitif pada komputasi numerik.</p>
<h4>Poin bahasan</h4><p>Meskipun lintasan numerik berpisah dari lintasan eksak, lintasan numerik tetap dekat (shadowed) dengan suatu lintasan sejati lain.</p>
<h4>Definisi &amp; notasi</h4><p>Inilah alasan ilmiah mengapa grafik atraktor Lorenz di komputer tetap sangat dipercaya secara geometris dan statistik!</p>
<h4>Rumus &amp; prosedur</h4><p>Catat bahwa sifat statistik (rata-rata, dimensi, lambda) tetap sahih meskipun posisi titik akhir bergeser.</p>
<h4>Contoh &amp; latihan</h4><p>Dua komputer berbeda bisa menghasilkan posisi x_{100} berbeda pada r = 4, namun keduanya sama-sama memberi lambda ≈ 0,693 dan histogram berbentuk U yang identik! Latihan: Apakah hasil statistik jangka panjang batal gara-gara selisih pembulatan? Kunci: Tidak, karena atraktor tetap dibayangi oleh orbit sejati.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju paket latihan iterasi peta di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju paket latihan iterasi peta di Bab 14. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Membuang seluruh hasil simulasi atraktor hanya karena dua komputer berbeda di titik ke-100.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan iterasi peta</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyajikan latihan terstruktur menghitung iterasi peta logistik pada parameter kecil, sedang, soal campuran, dan pembahasan lengkap.</p>
<details>
<summary><h3>A. Soal parameter kecil</h3></summary>
<p><strong>Catatan:</strong> Tiga soal menentukan titik tetap dan 3 iterasi awal untuk r = 0,8 dan r = 1,8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil membuktikan konvergensi menuju punah (r &lt; 1) maupun titik tetap positif (1 &lt; r &lt; 2).</p>
<h4>Poin bahasan</h4><p>Soal 1: r = 0,8, x_0 = 0,5. Soal 2: r = 1,8, x_0 = 0,2.</p>
<h4>Definisi &amp; notasi</h4><p>Pada 1 &lt; r &lt; 2, f'(x*_2) = 2 - r &gt; 0 sehingga konvergensi berlangsung monoton (tanpa bolak-balik).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x*_2 = 1 - 1/r, f'(x*_2), lalu 3 langkah iterasi.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1 (r=0,8): x_1=0,2000; x_2=0,1280; x_3=0,0893 (menuju x*=0!). Latihan: Hitung x_1, x_2, x_3 dan x*_2 untuk Soal 2 (r=1,8, x_0=0,2)! Kunci: x*_2 = 4/9 ≈ 0,4444; x_1 = 0,2880; x_2 = 0,3691; x_3 = 0,4192 (naik monoton menuju 0,4444!).</p>
<h4>Batas Cakupan</h4><p>Latihan parameter kecil dengan konvergensi monoton.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal parameter sedang di Subbab B. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Mencari titik tetap kedua positif pada r = 0,8.</p>
</details>
<details>
<summary><h3>B. Soal parameter sedang</h3></summary>
<p><strong>Catatan:</strong> Latihan pada r = 2,8 (osilasi teredam menuju titik tetap) dan r = 3,3 (siklus periode-2 stabil).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan tanda f'(x*) negatif (stabil) dari f'(x*) &lt; -1 (melahirkan periode-2).</p>
<h4>Poin bahasan</h4><p>Soal 1: r = 2,8 (cari x*_2 &amp; f'(x*_2)). Soal 2: r = 3,3 (hitung p dan q).</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan rumus tertutup p, q = ((r+1) +/- sqrt((r-3)(r+1))) / (2r) untuk r = 3,3.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi x*_2, f'(x*_2), lalu bila |f'| &gt; 1 lanjutkan mencari p dan q.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1 (r=2,8): x*_2 = 1 - 1/2,8 = 9/14 ≈ 0,6429; f' = 2 - 2,8 = -0,8 (stabil berosilasi!). Latihan: Hitung p dan q untuk r = 3,3! Kunci: r+1=4,3; sqrt(0,3*4,3)=sqrt(1,29) ≈ 1,1358; p = (4,3+1,1358)/6,6 = 0,8236 dan q = (4,3-1,1358)/6,6 = 0,4794!</p>
<h4>Batas Cakupan</h4><p>Latihan parameter sedang transisi ke periode-2.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi 2r = 6,6 pada rumus p dan q.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menentukan perilaku jangka panjang tanpa menghitung panjang untuk r = 0,5; 2,0; 3,2; 3,5; 3,83; dan 4,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil mengklasifikasi parameter secara cepat menggunakan peta tonggak Bab 12.</p>
<h4>Poin bahasan</h4><p>Enam nilai parameter kunci.</p>
<h4>Definisi &amp; notasi</h4><p>Klasifikasi instan sangat berguna sebelum memutuskan apakah simulasi panjang perlu dijalankan.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan tiap nilai r dengan interval pada tabel Bab 12.</p>
<h4>Contoh &amp; latihan</h4><p>r=0,5 (punah); r=2,0 (titik tetap superstabil x*=0,5); r=3,2 (periode-2); r=3,5 (periode-4); r=3,83 (jendela periode-3); r=4,0 (kacau penuh). Latihan: Manakah dari keenam nilai itu yang memiliki eksponen Lyapunov positif? Kunci: Hanya r = 4,0.</p>
<h4>Batas Cakupan</h4><p>Latihan klasifikasi cepat rezim parameter.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Menjawab r = 3,83 sebagai kacau penuh.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Pembahasan uji balik lengkap atas titik siklus periode-2 di Subbab 14B (r = 3,3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi f(p) = q, f(q) = p, serta lambda_2 = 4 + 2r - r^2.</p>
<h4>Poin bahasan</h4><p>Uji balik pada p = 0,8236 dan q = 0,4794 di r = 3,3.</p>
<h4>Definisi &amp; notasi</h4><p>Uji balik menangkap kesalahan akar kuadrat atau pembagian 2r secara instan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung f(0,8236) dan f(0,4794) serta cek kestabilan siklus lambda_2.</p>
<h4>Contoh &amp; latihan</h4><p>f(0,8236) = 3,3(0,8236)(0,1764) = 0,4794 = q (cocok!). f(0,4794) = 3,3(0,4794)(0,5206) = 0,8236 = p (cocok!). Kestabilan: lambda_2 = 4 + 6,6 - 10,89 = -0,29 (|lambda_2| &lt; 1 -&gt; STABIL!). Latihan: Apa arti tanda negatif pada lambda_2 = -0,29? Kunci: Lintasan menuju siklus periode-2 sambil melompat silih berganti di sekitar p dan q.</p>
<h4>Batas Cakupan</h4><p>Verifikasi tertutup dan stabilitas siklus periode-2.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab E. Sumber: Strogatz (2024), Ch. 10.2.</p>
<h4>Kesalahan umum</h4><p>Tidak menjalankan uji balik f(p) = q pada jawaban rumus kuadrat.</p>
</details>
<details>
<summary><h3>E. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa peluruhan selisih |x_n - 0,4444| pada Soal 14A (r = 1,8) terhadap faktor pengali f'(0,4444) = +0,2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi bahwa kesalahan menyusut 5 kali lipat tiap langkah di dekat titik tetap.</p>
<h4>Poin bahasan</h4><p>f'(x*_2) = 2 - 1,8 = +0,2.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio penyusutan jarak e_{n+1}/e_n semakin dekat dengan +0,2 seiring x_n mendekati 0,4444.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio e_3 / e_2 dari data Soal 2 Subbab 14A.</p>
<h4>Contoh &amp; latihan</h4><p>e_2 = 0,3691 - 0,4444 = -0,0753; e_3 = 0,4192 - 0,4444 = -0,0252. Rasio e_3 / e_2 = 0,33 (masih terpengaruh suku kuadratik, lalu akan mendekati 0,20 di langkah 4 dan 5!). Latihan: Hitung perkiraan e_4 menggunakan e_4 ≈ 0,20 * (-0,0252)! Kunci: -0,0050 -&gt; x_4 ≈ 0,4394.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju latihan sensitivitas awal di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju paket latihan sensitivitas awal di Bab 15. Sumber: Strogatz (2024), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Mengira rasio e_1/e_0 harus sudah persis sama dengan f'(x*) meski x_0 jauh dari x*.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Latihan sensitivitas awal</h2></summary>
<p><strong>Catatan:</strong> Bab 15 melatih pembaca menghitung perbandingan dua dan tiga lintasan berdekatan, membaca laju divergensi, serta menyajikan tabel selisih yang rapi.</p>
<details>
<summary><h3>A. Soal dua titik dekat</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua lintasan peta tenda x_{n+1} = 2 min(x_n, 1 - x_n) dari x_0 = 0,150 dan y_0 = 0,152.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menghitung penggandaan selisih eksak 2x per langkah pada peta tenda.</p>
<h4>Poin bahasan</h4><p>Peta tenda: f(x) = 2x untuk x &lt;= 0,5; f(x) = 2(1 - x) untuk x &gt; 0,5.</p>
<h4>Definisi &amp; notasi</h4><p>Peta tenda memiliki |f'(x)| = 2 di seluruh domain (kecuali puncak 0,5), sehingga lambda = ln(2) eksak.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan 4 iterasi untuk x_0 = 0,150 dan y_0 = 0,152 lalu hitung d_n = |x_n - y_n|.</p>
<h4>Contoh &amp; latihan</h4><p>n=0: 0,150 vs 0,152 (d=0,002). n=1: 0,300 vs 0,304 (d=0,004). n=2: 0,600 vs 0,608 (d=0,008). n=3: 0,800 vs 0,784 (d=0,016). n=4: 0,400 vs 0,432 (d=0,032)! Tepat 2x di setiap langkah! Latihan: Berapa d_6 jika kedua titik tidak menyeberangi puncak 0,5? Kunci: 0,002 x 64 = 0,128.</p>
<h4>Batas Cakupan</h4><p>Demonstrasi eksak penggandaan selisih pada peta tenda.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju soal tiga titik di Subbab B. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Lupa membalik 2(1 - x) saat x melewati 0,5.</p>
</details>
<details>
<summary><h3>B. Soal tiga titik</h3></summary>
<p><strong>Catatan:</strong> Melacak tiga titik awal berjarak sama (0,20; 0,21; 0,22) pada peta logistik r = 4 selama 3 langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengamati bahwa jarak dua pasangan bertetangga tidak selalu tumbuh sama besar di tiap langkah.</p>
<h4>Poin bahasan</h4><p>x_0 = 0,20, y_0 = 0,21, z_0 = 0,22; f(x) = 4x(1 - x).</p>
<h4>Definisi &amp; notasi</h4><p>Karena |f'(x)| berubah-ubah di sepanjang parabola, pertumbuhan galat bersifat lokal tak seragam.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung langkah n = 1 dan n = 2 untuk ketiga titik lalu bandingkan d_{xy} dan d_{yz}.</p>
<h4>Contoh &amp; latihan</h4><p>n=1: x=0,6400, y=0,6636, z=0,6864 (d_{xy}=0,0236; d_{yz}=0,0228). n=2: x=0,9216, y=0,8929, z=0,8610 (d_{xy}=0,0287; d_{yz}=0,0319!). Perhatikan d_{yz} kini menyalip d_{xy}! Latihan: Berapa selisih total |z_2 - x_2| dibanding |z_0 - x_0| = 0,02? Kunci: 0,9216 - 0,8610 = 0,0606 (tumbuh 3,03x dalam 2 langkah!).</p>
<h4>Batas Cakupan</h4><p>Perilaku lokal tak seragam pada tiga titik awal.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Strogatz (2024), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap pasangan bertetangga berjarak sama akan selalu berpisah sama cepat.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Membandingkan sepasang titik (0,40; 0,41) pada r = 2,0 (stabil superstabil) vs r = 4,0 (kacau penuh).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan secara langsung penyusutan kuadratik vs pertumbuhan eksponensial.</p>
<h4>Poin bahasan</h4><p>Uji dua nilai r pada d_0 = 0,01.</p>
<h4>Definisi &amp; notasi</h4><p>Langkah pertama dari x = 0,40 langsung menyingkap besarnya perbedaan laju peregangan antar-rezim.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x_1, y_1 dan rasio d_1 / d_0 untuk kedua nilai r.</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = 2,0: x_1 = 0,4800, y_1 = 0,4838 -&gt; d_1 = 0,0038 (menyusut menjadi 38%!). Pada r = 4,0: x_1 = 0,9600, y_1 = 0,9676 -&gt; d_1 = 0,0076 (berbeda 2x lipat lebih besar dari r=2,0, lalu akan meledak di n=2!). Latihan: Hitung x_2 dan y_2 pada r = 4,0! Kunci: x_2 = 0,1536, y_2 = 0,1254 -&gt; d_2 = 0,0282 (melonjak 3,7x!).</p>
<h4>Batas Cakupan</h4><p>Perbandingan kontras sensitivitas antar-rezim.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan di Subbab D. Sumber: Strogatz (2024), Ch. 10.1 &amp; 10.3.</p>
<h4>Kesalahan umum</h4><p>Mengira r = 4 selalu memiliki d_1 &gt; d_0 (padahal dekat puncak 0,5, d_1 tetap bisa kecil!).</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Membahas fenomena sesaat pada Subbab 15C: mengapa pada r = 4 dari (0,40; 0,41) nilai d_1 = 0,0076 justru lebih kecil dari d_0 = 0,01?</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami perbedaan kemiringan lokal |f'(0,405)| &lt; 1 vs rata-rata global lambda = ln 2 &gt; 0.</p>
<h4>Poin bahasan</h4><p>f'(0,405) = 4(1 - 0,81) = +0,76 &lt; 1!</p>
<h4>Definisi &amp; notasi</h4><p>Satu langkah di dekat puncak parabola x = 0,5 selalu mengompres selisih; kekacauan ditentukan oleh rata-rata jangka panjang!</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan d_1 / d_0 = 0,76 tepat dengan nilai f'(0,405) = 0,76.</p>
<h4>Contoh &amp; latihan</h4><p>Pada titik tengah 0,405: kemiringan 4(1 - 2(0,405)) = 0,76, sehingga d_1 ≈ 0,76 * 0,01 = 0,0076 (eksak!). Namun langkah berikutnya melempar keduanya ke x ≈ 0,96 tempat |f'(0,96)| = 3,68 sehingga d_2 langsung meledak! Latihan: Berapa jarak rata-rata setelah puncak x = 0,5 dilewati? Kunci: Eksponensial naik mengikuti faktor rata-rata 2 per langkah.</p>
<h4>Batas Cakupan</h4><p>Pembedaan kontraksi lokal vs ekspansi global.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan r = 4 tidak kacau hanya gara-gara d_1 &lt; d_0 di dekat x = 0,5.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel jejak selisih lintasan: n | x_n | y_n | d_n | d_n/d_{n-1} | ln(d_n/d_0)/n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki format tabel praktis untuk mendokumentasikan eksponen Lyapunov empiris.</p>
<h4>Poin bahasan</h4><p>Kolom keenam merupakan taksiran langsung lambda dari pemisahan dua titik.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu hentikan kolom keenam sebelum d_n mencapai saturasi (~0,1 pada domain [0, 1]).</p>
<h4>Rumus &amp; prosedur</h4><p>Isi untuk peta tenda Subbab 15A pada n = 1 sampai n = 4.</p>
<h4>Contoh &amp; latihan</h4><p>Peta tenda: d_n/d_{n-1} selalu tepat 2,000, sehingga ln(d_n/d_0)/n = ln(2) = +0,6931 di setiap baris! Latihan: Apa yang akan terjadi pada kolom keenam jika n diteruskan sampai n = 50? Kunci: Nilai akan turun mendekati 0 karena d_n tidak bisa melewati 1.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju soal cerita ramalan cuaca sederhana di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju soal cerita ramalan cuaca di Bab 16. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Memasukkan data pasca-saturasi ke dalam perhitungan rata-rata lambda.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Soal cerita ramalan cuaca sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menerapkan konsep kekacauan dan batas ramalan pada soal cerita atmosfer: memodelkan suhu harian ternormalisasi dengan peta diskret berparameter kacau.</p>
<details>
<summary><h3>A. Membaca model</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan indeks anomali suhu harian T_n in [0, 1] yang mengikuti model mainan T_{n+1} = 3,8 T_n (1 - T_n) dengan ketidakpastian sensor +/- 0,005.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali variabel keadaan, parameter model, dan galat pengukuran awal delta_0.</p>
<h4>Poin bahasan</h4><p>T_0 = 0,250; T'_0 = 0,255 (delta_0 = 0,005); toleransi keputusan operasional Delta = 0,10.</p>
<h4>Definisi &amp; notasi</h4><p>Toleransi operasional Delta = 0,10 menandai batas saat prakiraan suhu tidak lagi berguna untuk perencanaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat T_0, T'_0, r = 3,8, delta_0 = 0,005, dan Delta = 0,10 sebelum mulai mengiterasi.</p>
<h4>Contoh &amp; latihan</h4><p>Model mainan ini memperlihatkan bagaimana ketidakpastian sensor sekecil 0,5% dapat membuat dua prakiraan cuaca berpisah jauh dalam hitungan hari. Latihan: Berapa rasio toleransi terhadap galat awal Delta / delta_0? Kunci: 0,10 / 0,005 = 20 kali lipat.</p>
<h4>Batas Cakupan</h4><p>Perumusan masalah ramalan cuaca mainan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju iterasi manual di Subbab B. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan ketidakpastian sensor 0,005 saat menyusun prakiraan multi-hari.</p>
</details>
<details>
<summary><h3>B. Mengiterasi</h3></summary>
<p><strong>Catatan:</strong> Menjalankan 5 hari iterasi paralel untuk skenario A (T_0 = 0,250) dan skenario B (T'_0 = 0,255).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak kapan selisih |T_n - T'_n| menembus ambang operasional 0,10.</p>
<h4>Poin bahasan</h4><p>T_{n+1} = 3,8 T_n (1 - T_n).</p>
<h4>Definisi &amp; notasi</h4><p>Menjalankan dua skenario paralel sekaligus adalah bentuk paling sederhana dari ensemble forecasting (M = 2).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung T_n, T'_n, dan d_n untuk n = 1, 2, 3, 4, 5.</p>
<h4>Contoh &amp; latihan</h4><p>n=0: 0,2500 vs 0,2550 (d=0,0050). n=1: 0,7125 vs 0,7219 (d=0,0094). n=2: 0,7784 vs 0,7628 (d=0,0156). n=3: 0,6553 vs 0,6876 (d=0,0323). n=4: 0,8584 vs 0,8164 (d=0,0420). n=5: 0,4619 vs 0,5696 (d=0,1077 &gt; 0,10!). Latihan: Pada hari ke berapa prakiraan pertama kali melewati ambang 0,10? Kunci: Hari ke-5 (d_5 = 0,1077)!</p>
<h4>Batas Cakupan</h4><p>Simulasi paralel dua anggota ansambel selama 5 hari.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan operasional di Subbab C. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Membulatkan nilai antara terlalu dini sehingga d_5 tidak akurat.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan kebijakan rilis prakiraan: andal untuk Hari 1-3 (d &lt; 0,04), waspada di Hari 4, dan hanya berbasis peluang/rata-rata mulai Hari 5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah data selisih numerik menjadi rekomendasi komunikasi risiko yang praktis.</p>
<h4>Poin bahasan</h4><p>Hari 1-3: d_n &lt;= 0,032; Hari 4: d_4 = 0,042; Hari 5: d_5 = 0,108 (&gt; Delta).</p>
<h4>Definisi &amp; notasi</h4><p>Batas prediktabilitas bukan berarti Hari 1-3 tidak berguna; justru kita tahu persis seberapa jauh prakiraan bisa dipercaya.</p>
<h4>Rumus &amp; prosedur</h4><p>Kelompokkan hasil menjadi zona hijau (d &lt; 0,03), kuning (0,03-0,10), dan merah (&gt; 0,10).</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan operasional: Untuk perencanaan logistik yang menuntut selisih &lt; 0,10, prakiraan titik hanya sah dipakai hingga Hari ke-4. Mulai Hari ke-5, wajib beralih ke kisaran statistik ansambel! Latihan: Mengapa Hari ke-1 dan ke-2 masih sangat andal? Kunci: Karena selisih d_1 = 0,009 dan d_2 = 0,016 masih jauh di bawah toleransi 0,10.</p>
<h4>Batas Cakupan</h4><p>Rekomendasi batas hari prakiraan operasional.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan kewajaran di Subbab D. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menyajikan ramalan titik Hari ke-5 sebagai angka pasti tunggal.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Membandingkan hasil empiris t_H = 5 hari terhadap perkiraan teoritis rumus Lyapunov (lambda ≈ 0,43 untuk r = 3,8).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kecocokan iterasi manual dengan rumus eksponensial.</p>
<h4>Poin bahasan</h4><p>t_H_teori ≈ ln(20) / 0,43 = 2,9957 / 0,43 ≈ 6,97 hari (fluktuasi lokal bisa lebih cepat!).</p>
<h4>Definisi &amp; notasi</h4><p>Selisih antara 5 hari (lokal) dan 7 hari (rata-rata global) wajar karena nilai d_n bergantung pada kemiringan titik awal spesifik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung laju pertumbuhan efektif dari n = 0 ke n = 5: ln(0,1077 / 0,0050) / 5.</p>
<h4>Contoh &amp; latihan</h4><p>Laju lokal 5 hari: ln(21,54) / 5 = 3,07 / 5 = 0,614 / hari (lebih besar dari rata-rata global 0,43 karena kebetulan melewati segmen curam!). Latihan: Apa pelajaran dari fakta bahwa laju lokal bisa &gt; global? Kunci: Dalam risiko nyata, horizon prediksi konservatif selalu lebih pendek daripada rata-rata global.</p>
<h4>Batas Cakupan</h4><p>Uji silang hasil iterasi terhadap rumus Lyapunov.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mengulang peta di Subbab E. Sumber: Strogatz (2024), Ch. 10.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap ada salah hitung hanya karena t_H lokal 5 hari lebih pendek dari 7 hari.</p>
</details>
<details>
<summary><h3>E. Latihan mengulang peta</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan nilai tengah ansambel T_0 = 0,2525 sebagai anggota ke-3 pada hari ke-1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat bagaimana penambahan anggota ansambel memperkaya informasi ketidakpastian.</p>
<h4>Poin bahasan</h4><p>Anggota ketiga: T''_0 = 0,2525.</p>
<h4>Definisi &amp; notasi</h4><p>Menambah anggota di antara dua batas awal membantu melihat kelengkungan penyebaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung T''_1 = 3,8(0,2525)(0,7475) dan bandingkan terhadap rata-rata (T_1 + T'_1)/2.</p>
<h4>Contoh &amp; latihan</h4><p>T''_1 = 3,8(0,18874375) = 0,7172. Rata-rata T_1 dan T'_1 adalah (0,7125 + 0,7219)/2 = 0,7172 (nyaris identik pada langkah 1!). Latihan: Pada hari ke-5, apakah rata-rata kedua titik (0,4619 + 0,5696)/2 = 0,5158 selalu sama dengan titik tengah T''_5? Kunci: Tidak, karena nonlinieritas parabola membuat rata-rata keluaran berbeda dari keluaran rata-rata.</p>
<h4>Batas Cakupan</h4><p>Sifat non-linier rata-rata ansambel (Jensen gap).</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab F. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mengira f(rata-rata awal) selalu tepat sama dengan rata-rata(f(tiap anggota)) pada sistem nonlinier.</p>
</details>
<details>
<summary><h3>F. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah perbaikan sensor menjadi 10x lebih presisi (delta_0 = 0,0005) benar memperpanjang horizon menjadi sekitar 10 hari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membuktikan hukum logaritmik penambahan hari pada soal cerita cuaca.</p>
<h4>Poin bahasan</h4><p>Tambahan hari ≈ ln(10) / 0,43 ≈ 5,35 hari.</p>
<h4>Definisi &amp; notasi</h4><p>Sekalipun sensor 10x lebih mahal dan akurat, tambahan waktu ramalan hanya bersifat aditif (sekitar 5 hari).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan estimasi teoritis lama (7 hari) vs baru (12,3 hari).</p>
<h4>Contoh &amp; latihan</h4><p>t_H(delta_0 = 0,0005) ≈ ln(0,10 / 0,0005) / 0,43 = ln(200) / 0,43 = 5,298 / 0,43 = 12,3 hari! Latihan: Mengapa prakiraan cuaca akurat 30 hari ke depan nyaris mustahil secara deterministik? Kunci: Karena membutuhkan akurasi sensor luar biasa kecil (sekitar e^{-13} ≈ 2 x 10^{-6}!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju penaksiran horizon ramalan di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju penaksiran horizon ramalan di Bab 17. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mengharapkan sensor 10x lebih presisi memberikan prakiraan 10x lebih lama.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Menaksir horizon ramalan</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menyajikan panduan praktis menaksir horizon ramalan t_H untuk berbagai kelas sistem (fisika, atmosfer, ekologi) lengkap dengan uji kewajaran.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan tiga sistem nyata secara berdampingan: cuaca (lambda ~ 0,4/hari), planet tata surya (lambda ~ 10^{-7}/tahun), dan osilator laboratorium (lambda ~ 1,5/detik).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung skala waktu t_H dari tiga rentang skala yang berbeda jauh.</p>
<h4>Poin bahasan</h4><p>t_H = (1 / lambda) ln(Delta / delta_0), asumsi rasio Delta / delta_0 = 1.000 (ln 1.000 ≈ 6,91).</p>
<h4>Definisi &amp; notasi</h4><p>Perbedaan skala waktu t_H mencerminkan rentang nilai lambda yang dapat berbeda belasan orde besaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung t_H = 6,91 / lambda untuk ketiga sistem dengan satuan waktu masing-masing.</p>
<h4>Contoh &amp; latihan</h4><p>Cuaca: 6,91 / 0,4 ≈ 17 hari. Osilator lab: 6,91 / 1,5 ≈ 4,6 detik. Tata surya: 6,91 / 10^{-7} ≈ 69 juta tahun! Latihan: Mengapa kita menyebut tata surya 'tampak teratur' meski sebenarnya kacau lemah? Kunci: Karena horizon ramalannya puluhan juta tahun, jauh melampaui umur peradaban manusia.</p>
<h4>Batas Cakupan</h4><p>Perbandingan horizon ramalan lintas skala.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemeriksaan kewajaran di Subbab B. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mengira sistem yang tampak teratur selama 100 tahun pasti memiliki lambda &lt;= 0.</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Menguji apakah angka t_H masuk akal secara fisik dengan membandingkan terhadap waktu Lyapunov T_L = 1 / lambda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai aturan praktis t_H ≈ 7 T_L (untuk rasio 1.000) atau t_H ≈ 14 T_L (untuk rasio 1.000.000).</p>
<h4>Poin bahasan</h4><p>t_H = T_L * ln(Delta / delta_0).</p>
<h4>Definisi &amp; notasi</h4><p>Aturan praktis ini menangkap salah pencet kalkulator atau salah orde desimal dalam hitungan detik.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi angka t_H yang diperoleh dengan T_L dan cek apakah hasilnya sama dengan ln(Delta / delta_0).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk rasio 10^4 (ln = 9,21): jika T_L = 2 detik, maka t_H wajib sekitar 18,4 detik. Jika seorang analis mendapat 184 detik, langsung ketahuan salah tempat koma 10x! Latihan: Berapa faktor kelipatan T_L bila rasio Delta / delta_0 = e^5 ≈ 148? Kunci: Tepat 5 T_L.</p>
<h4>Batas Cakupan</h4><p>Aturan jempol pemeriksaan kewajaran t_H.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Tidak melakukan cek silang t_H / T_L sebelum menulis laporan.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan batas bawah dan batas atas horizon ramalan ketika nilai lambda sendiri memiliki ketidakpastian (misal lambda = 0,4 +/- 0,1/hari).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung selang t_H yang jujur (paling pesimistis memakai lambda terbesar!).</p>
<h4>Poin bahasan</h4><p>t_H_min = ln(Delta/delta_0) / lambda_maks; t_H_maks = ln(Delta/delta_0) / lambda_min.</p>
<h4>Definisi &amp; notasi</h4><p>Karena lambda ada di penyebut, ketidakpastian 25% pada lambda menghasilkan selang t_H yang tidak simetris!</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan lambda = 0,5 (pesimistis) dan lambda = 0,3 (optimistis) untuk rasio 1.000.</p>
<h4>Contoh &amp; latihan</h4><p>t_H_min = 6,91 / 0,5 = 13,8 hari; t_H_tengah = 6,91 / 0,4 = 17,3 hari; t_H_maks = 6,91 / 0,3 = 23,0 hari! Rentangnya tidak simetris (-3,5 hari vs +5,7 hari). Latihan: Nilai mana yang sebaiknya dipakai untuk menetapkan batas keamanan peringatan dini? Kunci: Nilai pesimistis t_H_min = 13,8 hari.</p>
<h4>Batas Cakupan</h4><p>Selang ketidakpastian horizon ramalan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Mengira selang t_H selalu simetris di sekitar nilai tengah.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan horizon ramalan dengan format: Sistem | lambda (selang) | T_L | t_H_min | t_H_tengah | t_H_maks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menyajikan taksiran horizon secara lengkap dan defensif.</p>
<h4>Poin bahasan</h4><p>Enam kolom baku dokumentasi t_H.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu cantumkan pula rasio Delta / delta_0 yang diasumsikan pada catatan kaki tabel.</p>
<h4>Rumus &amp; prosedur</h4><p>Lengkapi baris untuk model cuaca Subbab C.</p>
<h4>Contoh &amp; latihan</h4><p>Cuaca (rasio 1.000) | lambda = 0,4 [0,3-0,5]/hari | T_L = 2,5 hari | t_H_min = 13,8 | tengah = 17,3 | maks = 23,0 hari. Latihan: Sebutkan 1 tindakan yang wajib dilakukan untuk t &gt; t_H_min! Kunci: Beralih dari prakiraan titik ke prakiraan probabilistik ansambel.</p>
<h4>Batas Cakupan</h4><p>Format baku laporan horizon ramalan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih lintasan di Subbab E. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan asumsi rasio Delta / delta_0 di luar tabel.</p>
</details>
<details>
<summary><h3>E. Memeriksa selisih lintasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali bahwa ketika t = t_H_min pada laju lambda_maks, selisih tepat mencapai Delta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tidak ada kesalahan pembulatan atau salah arah batas bawah/atas.</p>
<h4>Poin bahasan</h4><p>Uji: delta_0 * exp(lambda_maks * t_H_min) == Delta.</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan menukar lambda_min dengan lambda_maks langsung terbongkar oleh uji balik ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 0,001 * exp(0,5 * 13,82).</p>
<h4>Contoh &amp; latihan</h4><p>exp(6,91) = 1.002 -&gt; 0,001 * 1.002 ≈ 1,00 (cocok dengan rasio Delta/delta_0 = 1.000!). Latihan: Apa yang terjadi jika secara keliru memakai t_H_maks = 23,0 pada lambda_maks = 0,5? Kunci: exp(11,5) ≈ 98.715 (melampaui batas toleransi hampir 100 kali lipat!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus model mangsa pemangsa kacau di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus model mangsa pemangsa kacau di Bab 18. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Salah memasangkan lambda_min dengan t_H_min.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus model mangsa pemangsa kacau</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menutup Buku 26 dengan satu kajian kasus terpadu: rantai makanan 3 tingkat (tumbuhan-herbivora-karnivora) dalam sistem ODE tiga peubah yang mampu menghasilkan kekacauan.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa model mangsa-pemangsa 2 spesies (Lotka-Volterra/Rosenzweig-MacArthur) hanya sanggup menghasilkan titik atau siklus batas, sedangkan rantai 3 tingkat (x, y, z) dapat kacau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengaitkan syarat dimensi minimal 3 untuk kekacauan kontinu (teorema Poincare-Bendixson) dengan kasus ekologi.</p>
<h4>Poin bahasan</h4><p>x = sumber daya/tumbuhan, y = herbivora, z = karnivora puncak (3 persamaan otonom kontinu).</p>
<h4>Definisi &amp; notasi</h4><p>Pada rantai makanan 3 tingkat (seperti model Hastings-Powell), kopling dua osilator dengan frekuensi berbeda memunculkan atraktor aneh berbentuk cangkir teh (teacup attractor).</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi ketiga peubah keadaan, parameter interaksi, serta alasan mengapa dimensi 2 tidak cukup.</p>
<h4>Contoh &amp; latihan</h4><p>Rantai 3 tingkat memantau x(t) (mangsa dasar), y(t) (pemangsa menengah), dan z(t) (pemangsa puncak) dengan respon fungsional Holling tipe II. Karena berada di ruang 3D dan volume menyusut, perilaku kacau menjadi mungkin! Latihan: Mengapa model Lotka-Volterra 2 spesies tidak pernah menghasilkan atraktor aneh? Kunci: Karena berada di bidang 2D otonom sehingga dilarang oleh teorema Poincare-Bendixson.</p>
<h4>Batas Cakupan</h4><p>Perumusan kasus terpadu ekologi tiga tingkat.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju analisis tanda Lyapunov dan horizon di Subbab B. Sumber: Strogatz (2024), Ch. 7.3 &amp; 9.3.</p>
<h4>Kesalahan umum</h4><p>Mencari atraktor aneh di dalam model mangsa-pemangsa otonom 2D.</p>
</details>
<details>
<summary><h3>B. Menganalisis</h3></summary>
<p><strong>Catatan:</strong> Menganalisis dua data simulasi hasil integrasi rantai 3 tingkat: spektrum Lyapunov (+0,018; 0; -0,45) dan galat survei biomassa delta_0 = 2% (Delta = 20%).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung waktu Lyapunov T_L, horizon ramalan t_H, dan memeriksa disipasi volume dari spektrum Lyapunov.</p>
<h4>Poin bahasan</h4><p>lambda_1 = +0,018 / hari; lambda_2 = 0; lambda_3 = -0,45 / hari.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah ketiga eksponen = -0,432 &lt; 0 memastikan sistem bersifat disipatif (atraktor bervolume nol).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung T_L = 1 / lambda_1 dan t_H = ln(0,20 / 0,02) / lambda_1.</p>
<h4>Contoh &amp; latihan</h4><p>T_L = 1 / 0,018 = 55,6 hari. Rasio Delta / delta_0 = 20% / 2% = 10 -&gt; ln(10) = 2,3026. Maka horizon ramalan t_H = 2,3026 / 0,018 = 127,9 hari (sekitar 4,3 bulan!). Latihan: Bila survei lapangan hanya teliti delta_0 = 5%, berapa sisa horizon ramalan t_H? Kunci: ln(20/5) / 0,018 = ln(4) / 0,018 = 1,3863 / 0,018 = 77,0 hari (2,5 bulan!).</p>
<h4>Batas Cakupan</h4><p>Perhitungan kuantitatif spektrum dan horizon ekosistem.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan ekologis di Subbab C. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan sistem tidak kacau hanya karena nilai lambda_1 = +0,018 terlihat sangat kecil.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan strategi pengelolaan taman nasional: ramalan populasi titik hanya valid &lt; 4 bulan, sedangkan evaluasi tahunan wajib memakai rata-rata dan rentang persentil ansambel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan pengelolaan ekosistem kacau vs ekosistem stabil.</p>
<h4>Poin bahasan</h4><p>Jangka pendek (&lt; 77-128 hari): ramalan titik sah. Jangka panjang (&gt; 6 bulan): pantau rentang statistik &amp; risiko batas bawah kepunahan.</p>
<h4>Definisi &amp; notasi</h4><p>Ledakan atau penurunan herbivora yang drastis selama setahun dapat berasal dari dinamika kacau alami, bukan selalu akibat perburuan liar!</p>
<h4>Rumus &amp; prosedur</h4><p>Padukan nilai t_H dengan siklus pemantauan survei bulanan/triwulanan.</p>
<h4>Contoh &amp; latihan</h4><p>Pengelola disarankan tidak panik memangkas predator puncak saat y(t) turun tajam dalam 1 musim; periksa dulu apakah nilai masih berada di dalam rentang historis atraktor cangkir teh! Latihan: Mengapa survei tiap 3 bulan pas dengan t_H = 77-128 hari? Kunci: Karena pembaruan data sebelum t_H terlampaui mengatur ulang delta_0 kembali kecil.</p>
<h4>Batas Cakupan</h4><p>Aplikasi manajemen risiko ekologis berbasis t_H.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan akhir di Subbab D. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Membuat rencana tetap 5 tahunan berbasis satu lintasan titik tunggal.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Menulis laporan ringkas satu paragraf lengkap berisi jenis sistem, spektrum Lyapunov, t_H, dan rekomendasi pemantauan berkala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkum kajian kasus kekacauan 3D menjadi rekomendasi kebijakan yang jelas.</p>
<h4>Poin bahasan</h4><p>Komponen wajib: dimensi &amp; disipasi, spektrum (+, 0, -), t_H (dengan asumsi delta_0 &amp; Delta), jadwal pemantauan.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan yang jujur mencantumkan batas prediktabilitas sehingga menghindari klaim berlebihan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkai keempat komponen ke dalam satu paragraf padat Bahasa Indonesia baku.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Model rantai makanan 3 tingkat bersifat disipatif (jumlah spektrum Lyapunov -0,432/hari &lt; 0) namun kacau dengan lambda_1 = +0,018/hari (T_L = 55,6 hari). Untuk toleransi 20%, horizon ramalan titik adalah 128 hari pada galat survei 2% dan menyusut ke 77 hari pada galat 5%. Direkomendasikan pembaruan survei triwulanan (90 hari) untuk mereset kondisi awal serta penggunaan ansambel untuk proyeksi tahunan.' Latihan: Sebutkan 1 data tambahan yang perlu dicatat pada proyeksi tahunan! Kunci: Peluang populasi jatuh di bawah ambang kepunahan minimum.</p>
<h4>Batas Cakupan</h4><p>Komunikasi hasil kajian kekacauan ekologi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir Buku 26 di Subbab E. Sumber: Strogatz (2024), Ch. 9.3.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan nilai galat survei awal delta_0 dari rekomendasi jadwal survei.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum seluruh konsep inti Buku 26 (peta logistik, periode-ganda Feigenbaum, efek kupu-kupu, Lyapunov, Lorenz, atraktor aneh, dan horizon t_H).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta ringkas kekacauan deterministik sebagai bekal masuk ke Buku 27 (Osilator Van der Pol).</p>
<h4>Poin bahasan</h4><p>Tiga angka emas: r_inf ≈ 3,56995; delta Feigenbaum ≈ 4,6692; t_H = ln(Delta/delta_0)/lambda.</p>
<h4>Definisi &amp; notasi</h4><p>Buku 26 menuntaskan perilaku aperiodik tak linier; Buku 27 akan mendalami osilator tak linier Van der Pol dan metode rata-rata.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan tabel lintasan Bab 12 dan rumus t_H Bab 11 sebagai referensi utama.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 26: Deterministik + terbatas + peka awal (lambda &gt; 0) = kacau; peta 1D bisa kacau (logistik r&gt;3,57), sedangkan ODE kontinu otonom wajib &gt;= 3D (Lorenz, rantai makanan 3 tingkat). Latihan: Sebutkan satu sifat yang tetap dapat diramal pada sistem kacau di luar horizon t_H! Kunci: Sifat statistik jangka panjang (rata-rata, rentang, dan dimensi atraktor).</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 26.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 26 dan mengantar ke Buku 27 (Osilator Van der Pol dan Pendekatan Rata-rata). Sumber: Strogatz (2024), Ch. 9 &amp; 10; Boyce &amp; DiPrima (2017), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Menyangka semua osilator tak linier seperti Van der Pol otomatis bersifat kacau tanpa gaya luar.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks sistem dinamik nonlinier, persamaan diferensial, dan kekacauan yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Strogatz, S. H. (2024). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (3rd ed., Ch. 9 Lorenz Equations &amp; Ch. 10 One-Dimensional Maps). CRC Press / Chapman &amp; Hall.</li>
<li>Boyce, W. E., &amp; DiPrima, R. C. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Ch. 9 Nonlinear Differential Equations and Stability). Wiley.</li>
</ul>
</details>
