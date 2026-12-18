<h1>Strategi Opsi dan Lindung Nilai Dasar</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> strategi opsi dan lindung nilai dasar — kombinasi beli-jual opsi (covered call, protective put, collar, bull/bear spread, butterfly, box spread, straddle, strangle, strip/strap, calendar spread) untuk perlindungan serta spekulasi terbatas, dan pengantar lindung nilai portofolio; konsep payoff dasar serta paritas put-call menjadi milik Buku 27, valuasi binomial menjadi milik Buku 29, rumus Black-Scholes kontinu serta Greeks rinci menjadi milik Buku 30, dan pengukuran risiko portofolio menjadi milik Buku 21.</p>

<details>
<summary><h2>Bab 1: Gagasan strategi opsi dan tujuan posisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan tujuan posisi opsi dan cara menilai risiko strategi dasar, tanpa mengulang teori payoff dan paritas put-call secara lengkap. Benang merahnya adalah menetapkan tujuan serta batas rugi sebelum memilih kombinasi posisi; bab-bab berikutnya mengembangkan strategi tertentu dan pengantar lindung nilai portofolio.</p>

<details>
<summary><h3>A. Spekulasi terarah, pendapatan, dan asuransi risiko</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan tujuan spekulasi terarah, pencarian pendapatan, dan perlindungan risiko dari struktur posisi serta sumber hasilnya. Pembaca juga dapat menghitung laba atau rugi bersih sederhana setelah premi opsi diperhitungkan.</p>

<h4>Poin bahasan</h4>
<p>Strategi opsi dapat dipilih untuk mengambil pandangan arah harga, memperoleh premi dengan menerima kewajiban tertentu, atau membatasi kerugian pada aset yang dimiliki. Sebagai contoh spekulasi terarah dengan risiko terbatas, bull call spread dibentuk dengan membeli call berstrike \(K_1\) dan menjual call berstrike \(K_2>K_1\), pada jatuh tempo sama. Jika premi call yang dibeli \(c_1\) dan premi call yang dijual \(c_2\), debit awal per saham ialah \(d=c_1-c_2\). Dengan mengabaikan biaya dan nilai waktu uang, rugi maksimum per saham adalah \(d\), sedangkan laba maksimum adalah \((K_2-K_1)-d\), jika \(0<d<K_2-K_1\). Strategi pendapatan seperti covered call memperoleh premi tetapi membatasi potensi kenaikan saham; strategi perlindungan seperti protective put memerlukan premi untuk membatasi kerugian saham di bawah strike put.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan pandangan harga dan jangka waktunya. 2. Tentukan apakah tujuan utama posisi adalah spekulasi, pendapatan, atau perlindungan. 3. Catat seluruh posisi aset dasar dan opsi, termasuk jumlah kontrak serta pengali kontrak. 4. Hitung debit atau kredit awal, laba maksimum, dan rugi maksimum pada jatuh tempo. 5. Periksa apakah batas risiko sesuai sebelum transaksi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Seorang investor membeli satu call dengan \(K_1=100\) seharga 8 per saham dan menjual satu call dengan \(K_2=110\) seharga 3 per saham. Satu kontrak mewakili 100 saham. Debit bersih adalah \((8-3)\times100=500\). Pada jatuh tempo, jika harga saham 108, nilai call panjang adalah \((108-100)\times100=800\), sedangkan call pendek tidak bernilai. Laba bersih \(=800-500=300\). Rugi maksimum adalah debit 500; laba maksimum adalah \([(110-100)-5]\times100=500\). <strong>Jawaban:</strong> Laba pada harga 108 adalah 300; rugi maksimum 500 dan laba maksimum 500 per spread. <strong>Latihan inti:</strong> Untuk spread yang sama, hitung laba atau rugi bersih jika harga saham saat jatuh tempo 97.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak menguraikan payoff dasar dan paritas put-call secara menyeluruh; materi tersebut menjadi cakupan Buku 27. Valuasi binomial dibahas dalam Buku 29, sedangkan rumus Black-Scholes kontinu dan Greeks rinci dibahas dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan tiga tujuan yang menjadi dasar pemilihan posisi. Subbab B menguraikan cara menggabungkan posisi aset dasar dan opsi, sedangkan subbab E menyatukan tujuan tersebut dalam checklist pemilihan strategi. Rujukan utama: [S1] dan [S2] untuk strategi opsi, kombinasi posisi, serta tujuan penggunaan opsi.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap premi yang diterima selalu berarti risiko rendah; verifikasi kewajiban dan kerugian pada skenario harga ekstrem. Mengabaikan debit awal saat menilai laba strategi; hitung hasil bersih setelah seluruh premi dibayar atau diterima.</p>

</details>

<details>
<summary><h3>B. Kombinasi posisi panjang dan pendek pada aset dasar</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi posisi saham dan opsi yang membentuk covered call serta menjelaskan bagaimana posisi opsi mengubah hasil kepemilikan saham. Pembaca dapat menghitung hasil bersih pada satu harga jatuh tempo dengan memperhitungkan premi.</p>

<h4>Poin bahasan</h4>
<p>Posisi panjang berarti memiliki aset atau opsi; posisi pendek berarti menjual aset atau opsi dan menanggung kewajiban sesuai kontrak. Covered call terdiri atas posisi panjang saham dan posisi pendek satu call yang mencakup jumlah saham bersangkutan. Untuk 100 saham, satu call dengan pengali 100 mencakup 100 saham. Jika harga beli saham \(S_0\), strike call \(K\), premi diterima \(c\), dan harga saham saat jatuh tempo \(S_T\), hasil bersih per saham sebelum biaya adalah \(S_T-S_0+c-\max(S_T-K,0)\). Premi memberi penyangga terbatas terhadap penurunan harga, tetapi kenaikan hasil saham di atas strike diserahkan kepada pemegang call. Kecocokan jumlah saham dengan pengali opsi penting agar posisi benar-benar tertutup secara kuantitas.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat jumlah saham yang dimiliki dan harga perolehannya. 2. Catat jenis opsi, posisi panjang atau pendek, strike, premi, jatuh tempo, dan pengali kontrak. 3. Pastikan kuantitas saham mencakup kewajiban opsi jika strategi dimaksudkan sebagai covered call. 4. Hitung nilai saham, kewajiban opsi, dan premi pada skenario harga jatuh tempo. 5. Jumlahkan hasilnya untuk memperoleh laba atau rugi bersih.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli 100 saham seharga 50 per saham dan menjual satu call berstrike 55 dengan premi 2 per saham. Biaya saham adalah \(100\times50=5.000\), dan premi diterima \(100\times2=200\). Jika harga saham saat jatuh tempo 60, nilai saham adalah 6.000 dan call pendek menimbulkan kewajiban sebesar \((60-55)\times100=500\). Hasil bersih dibandingkan biaya saham adalah \(6.000-500+200-5.000=700\). <strong>Jawaban:</strong> Laba bersih pada harga jatuh tempo 60 adalah 700. <strong>Latihan inti:</strong> Dengan posisi yang sama, hitung laba atau rugi bersih jika harga saham saat jatuh tempo 48.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas mekanisme penyerahan, penugasan, atau perbedaan rinci opsi Amerika dan Eropa. Pembahasan payoff dasar dan paritas put-call termasuk Buku 27; valuasi opsi binomial termasuk Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Subbab A membedakan tujuan posisi, sementara subbab ini menunjukkan bagaimana tujuan pendapatan dapat dibentuk dengan menggabungkan saham dan opsi. Subbab C menggunakan contoh posisi gabungan untuk membandingkan profil hasil linier dan nonlinier. Rujukan utama: [S1] dan [S2] untuk kombinasi posisi saham dan opsi serta karakteristik covered call.</p>

<h4>Kesalahan umum</h4>
<p>Mengira premi call menghilangkan seluruh risiko penurunan saham; periksa hasil jika harga saham turun jauh. Menjual call lebih banyak daripada jumlah saham yang dimiliki sambil menyebut posisi itu covered; cocokkan jumlah kontrak dengan pengali dan saham yang tersedia.</p>

</details>

<details>
<summary><h3>C. Membedakan profil payoff linier dan non-linier</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan perubahan hasil posisi saham yang linier dari hasil opsi yang memiliki titik perubahan pada strike. Pembaca dapat menghitung hasil gabungan saham dan protective put pada harga jatuh tempo tertentu.</p>

<h4>Poin bahasan</h4>
<p>Untuk saham tanpa dividen, perubahan nilai per saham dari posisi panjang antara awal dan jatuh tempo adalah \(S_T-S_0\), sehingga setiap perubahan satu unit pada harga saham mengubah hasil satu unit. Opsi memiliki profil nonlinier karena hasilnya berubah pada strike. Protective put menggabungkan saham panjang dengan put panjang; jika strike put \(K\) dan premi \(p\), hasil bersih per saham pada jatuh tempo adalah \(S_T-S_0+\max(K-S_T,0)-p\). Dengan demikian, put memberi perlindungan di bawah strike, tetapi premi tetap menjadi biaya. Rumus ini menyatakan hasil bersih relatif terhadap biaya saham dan premi, dengan asumsi satu saham dicakup oleh satu opsi serta biaya transaksi dan nilai waktu uang diabaikan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan harga perolehan saham, strike, premi put, dan harga jatuh tempo. 2. Hitung perubahan nilai saham \(S_T-S_0\). 3. Hitung nilai put \(\max(K-S_T,0)\). 4. Kurangi premi yang dibayar. 5. Bandingkan hasil gabungan dengan hasil saham tanpa put.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli 100 saham seharga 40 per saham dan satu put berstrike 38 dengan premi 1,20 per saham. Jika harga saham saat jatuh tempo 35, rugi saham adalah \((35-40)\times100=-500\). Nilai put adalah \((38-35)\times100=300\), sedangkan biaya premi \(1,20\times100=120\). Hasil bersih gabungan adalah \(-500+300-120=-320\). Tanpa put, rugi saham adalah 500. <strong>Jawaban:</strong> Rugi bersih dengan protective put adalah 320, lebih kecil 180 daripada rugi saham tanpa put. <strong>Latihan inti:</strong> Dengan harga dan posisi yang sama, hitung hasil bersih jika harga saham saat jatuh tempo 42.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menggunakan payoff pada jatuh tempo sebagai alat membandingkan bentuk hasil. Uraian formal payoff dasar dan paritas put-call menjadi cakupan Buku 27; pengukuran risiko portofolio menjadi cakupan Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Subbab B memperkenalkan posisi gabungan saham dan opsi; subbab ini memperlihatkan bahwa opsi mengubah profil linier saham menjadi profil dengan batas perlindungan. Subbab D menerapkan pemetaan hasil tersebut untuk menetapkan rugi maksimum sebelum transaksi. Rujukan utama: [S1] dan [S2] untuk karakteristik opsi serta penggunaan put sebagai perlindungan atas aset dasar.</p>

<h4>Kesalahan umum</h4>
<p>Menyebut seluruh posisi sebagai linier hanya karena memuat saham; periksa perubahan hasil ketika harga melintasi strike. Menganggap nilai proteksi sama dengan jumlah premi; hitung nilai intrinsik put dan premi secara terpisah pada harga jatuh tempo.</p>

</details>

<details>
<summary><h3>D. Menentukan batas rugi maksimum sebelum bertransaksi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menetapkan kerugian maksimum posisi opsi panjang dari debit awal dan menyesuaikannya dengan ukuran kontrak. Pembaca dapat memverifikasi perhitungan batas rugi dengan menguji skenario harga jatuh tempo yang merugikan.</p>

<h4>Poin bahasan</h4>
<p>Untuk straddle panjang, investor membeli call dan put dengan strike serta tanggal jatuh tempo yang sama. Jika premi call \(c\) dan premi put \(p\), total debit per saham ialah \(c+p\); ketika kedua opsi berakhir tanpa nilai, debit tersebut menjadi rugi maksimum, dengan asumsi opsi dibeli dan posisi ditahan hingga jatuh tempo. Untuk satu kontrak dengan pengali \(m\), rugi maksimum adalah \((c+p)m\). Jika harga jatuh tempo berbeda dari strike \(K\), nilai gabungan sebelum premi adalah \(|S_T-K|\) per saham, sehingga hasil bersih adalah \(|S_T-K|-(c+p)\). Biaya transaksi, margin, dan kemungkinan penutupan sebelum jatuh tempo tidak termasuk dalam hitungan sederhana ini.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan kerugian maksimum yang dapat diterima dalam nilai uang. 2. Catat premi seluruh opsi yang dibeli atau dijual dan debit atau kredit bersih awal. 3. Tentukan jumlah kontrak serta pengali kontrak. 4. Uji skenario harga yang merugikan dan hitung hasil bersih. 5. Tolak atau kecilkan posisi jika kerugian maksimum melampaui batas yang ditetapkan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli satu call dan satu put, keduanya berstrike 100, dengan premi masing-masing 4 dan 3 per saham. Pengali kontrak adalah 100. Debit total per saham adalah \(4+3=7\), sehingga rugi maksimum adalah \(7\times100=700\), terjadi jika kedua opsi berakhir tanpa nilai. Jika harga saham saat jatuh tempo 80, nilai put adalah \((100-80)\times100=2.000\), nilai call nol, dan hasil bersih setelah debit adalah \(2.000-700=1.300\). <strong>Jawaban:</strong> Rugi maksimum adalah 700; pada harga jatuh tempo 80, laba bersih adalah 1.300. <strong>Latihan inti:</strong> Untuk posisi yang sama, hitung hasil bersih jika harga saham saat jatuh tempo 105.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menghitung probabilitas kerugian, volatilitas portofolio, atau ukuran risiko agregat; pengukuran risiko portofolio dibahas dalam Buku 21. Penetapan harga opsi secara binomial dibahas dalam Buku 29, sedangkan rumus Black-Scholes kontinu dan Greeks rinci dibahas dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab C menunjukkan bagaimana profil opsi berbeda dari profil saham. Subbab ini menggunakan profil itu untuk menetapkan batas rugi; subbab E mengubah pemeriksaan risiko menjadi checklist yang dapat digunakan sebelum memilih strategi. Rujukan utama: [S1] dan [S2] untuk kombinasi opsi panjang dan analisis hasil strategi pada jatuh tempo.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan debit awal dengan rugi maksimum untuk semua strategi, termasuk strategi yang memiliki kewajiban opsi pendek; petakan kewajiban pada skenario harga ekstrem. Menghitung kerugian per saham tetapi melupakan pengali kontrak; kalikan dengan jumlah kontrak dan ukuran kontrak sebelum membandingkannya dengan batas risiko.</p>

</details>

<details>
<summary><h3>E. Menyusun checklist pemilihan strategi opsi dasar</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun checklist yang menghubungkan pandangan pasar, kebutuhan perlindungan, dan batas risiko dengan strategi yang dipertimbangkan. Pembaca dapat menerapkan checklist untuk menghitung rentang hasil sederhana suatu collar.</p>

<h4>Poin bahasan</h4>
<p>Checklist pemilihan strategi sekurang-kurangnya memuat: tujuan posisi; arah dan rentang pergerakan harga yang diperkirakan; kepemilikan aset dasar; jenis serta jumlah opsi; strike dan jatuh tempo; debit atau kredit bersih; laba dan rugi maksimum; serta kesesuaian ukuran posisi dengan batas risiko. Collar pada saham yang telah dimiliki terdiri atas saham panjang, put panjang berstrike lebih rendah \(K_P\), dan call pendek berstrike lebih tinggi \(K_C\). Jika harga perolehan saham \(S_0\), premi put \(p\), dan premi call \(c\), dengan \(p>c\), debit opsi bersih adalah \(p-c\) per saham. Dengan mengabaikan biaya dan dividen, batas hasil bersih per saham pada jatuh tempo adalah \(K_P-S_0-(p-c)\) di sisi bawah dan \(K_C-S_0-(p-c)\) di sisi atas, untuk satu saham yang dicakup oleh satu put dan satu call.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tulis tujuan posisi dan pandangan harga secara eksplisit. 2. Periksa apakah aset dasar sudah dimiliki atau perlu dibeli. 3. Catat semua leg opsi, strike, jatuh tempo, premi, dan pengali. 4. Hitung debit atau kredit bersih serta laba dan rugi maksimum pada jatuh tempo. 5. Bandingkan nilai risiko dengan batas yang ditentukan. 6. Pastikan jumlah kontrak, likuiditas, dan kemungkinan kewajiban sesuai rencana transaksi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor memiliki 100 saham dengan harga perolehan 100 per saham, membeli satu put berstrike 95 dengan premi 2, dan menjual satu call berstrike 110 dengan premi 1. Debit opsi bersih adalah \((2-1)\times100=100\). Jika saham jatuh ke 92 saat jatuh tempo, rugi saham adalah \((92-100)\times100=-800\), nilai put adalah \((95-92)\times100=300\), dan call tidak bernilai. Hasil bersih setelah debit opsi adalah \(-800+300-100=-600\). Kerugian maksimum yang dibatasi collar adalah \([(100-95)+(2-1)]\times100=600\); laba maksimum adalah \([(110-100)-(2-1)]\times100=900\). <strong>Jawaban:</strong> Pada harga jatuh tempo 92, rugi bersih adalah 600; rugi maksimum strategi 600 dan laba maksimum 900 per collar. <strong>Latihan inti:</strong> Dengan posisi yang sama, hitung hasil bersih jika harga saham saat jatuh tempo 108.</p>

<h4>Batas Cakupan</h4>
<p>Checklist ini merupakan alat penelaahan strategi, bukan rekomendasi investasi atau pengukuran risiko portofolio; pengukuran risiko portofolio menjadi cakupan Buku 21. Pembahasan payoff dasar dan paritas put-call menjadi cakupan Buku 27, valuasi binomial Buku 29, serta rumus Black-Scholes kontinu dan Greeks rinci Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab A mengidentifikasi tujuan posisi, subbab B dan C menjelaskan penggabungan serta bentuk hasilnya, dan subbab D menetapkan batas kerugian. Checklist ini merangkum langkah-langkah tersebut sebagai dasar untuk mempelajari strategi opsi dasar dan pengantar lindung nilai portofolio pada bagian selanjutnya. Rujukan utama: [S1] dan [S2] untuk strategi opsi, collar, dan pengorganisasian posisi berdasarkan tujuan serta karakteristik risikonya.</p>

<h4>Kesalahan umum</h4>
<p>Memilih strategi hanya berdasarkan perkiraan arah harga tanpa memperhitungkan biaya dan batas hasil; lengkapi seluruh komponen checklist sebelum transaksi. Menganggap collar menghapus semua risiko; verifikasi bahwa perlindungan memiliki batas, memerlukan premi bersih, dan membatasi kenaikan di atas strike call.</p>

</details>
</details>

<details>
<summary><h2>Bab 2: Strategi opsi beli tunggal dan covered call</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas profil hasil opsi beli dan covered call untuk satu periode, dengan perhatian pada batas risiko, potensi imbal hasil, dan pemilihan strike. Fokusnya adalah evaluasi strategi dasar; bab-bab berikutnya mengembangkan kombinasi opsi lain dan lindung nilai portofolio.</p>

<details>
<summary><h3>A. Long call untuk eksposur kenaikan terbatas risiko</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung hasil bersih long call pada saat jatuh tempo untuk berbagai harga saham, serta menentukan kerugian maksimum dan titik impas dari premi dan strike yang diberikan.</p>

<h4>Poin bahasan</h4>
<p>Long call adalah posisi membeli hak, bukan kewajiban, untuk membeli aset pada strike \(K\) saat atau hingga jatuh tempo sesuai ketentuan kontrak. Jika premi awal per saham adalah \(c\), harga saham awal \(S_0\), dan harga saat jatuh tempo \(S_T\), hasil bersih per saham pada jatuh tempo ialah \(\max(S_T-K,0)-c\), dengan \(c\geq0\). Kerugian maksimum sebesar premi \(c\); titik impas saat jatuh tempo adalah \(S_T=K+c\). Potensi keuntungan tidak terbatas apabila harga aset terus naik, sedangkan nilai opsi sebelum jatuh tempo dapat dipengaruhi faktor selain \(S_T\).</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat \(K\), premi \(c\), dan \(S_T\). 2. Hitung payoff kotor \(\max(S_T-K,0)\). 3. Kurangi payoff kotor dengan premi untuk memperoleh hasil bersih per saham. 4. Kalikan dengan jumlah saham kontrak bila menghitung hasil total, dengan memperhatikan pengali kontrak yang berlaku.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli satu call dengan \(K=105\) dan premi \(c=6\) per saham. Saat jatuh tempo, \(S_T=120\). Payoff kotor \(=\max(120-105,0)=15\); hasil bersih \(=15-6=9\) per saham. Kerugian maksimum adalah 6 per saham dan titik impas \(=105+6=111\). <strong>Jawaban:</strong> hasil bersih 9 per saham; kerugian maksimum 6 per saham; titik impas 111. <strong>Latihan inti:</strong> Call dengan \(K=50\) berpremi 4 per saham. Hitung hasil bersih jika \(S_T=48\), serta kerugian maksimum dan titik impas.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak menguraikan valuasi opsi sebelum jatuh tempo dengan pohon binomial; materi tersebut menjadi cakupan Buku 29. Rumus Black–Scholes kontinu dan Greeks rinci menjadi cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan profil dasar long call. Subbab B membandingkannya dengan kewajiban short call, sedangkan subbab C menggabungkan short call dengan kepemilikan saham. Rujukan utama: Kontrak opsi dan profil hasil opsi beli dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kerugian long call dapat melebihi premi: verifikasi dengan rumus hasil bersih, yang tidak pernah kurang dari \(-c\). Mengira titik impas sama dengan strike: tambahkan premi pada \(K\).</p>

</details>

<details>
<summary><h3>B. Short call telanjang dan risiko kerugian tak terbatas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung hasil bersih short call pada saat jatuh tempo dan menjelaskan mengapa kerugian posisi tanpa aset penutup tidak memiliki batas atas.</p>

<h4>Poin bahasan</h4>
<p>Short call telanjang adalah posisi menjual call tanpa memiliki aset yang dapat diserahkan untuk memenuhi kewajiban jika opsi dieksekusi. Untuk premi yang diterima \(c\), strike \(K\), dan harga jatuh tempo \(S_T\), hasil bersih per saham ialah \(c-\max(S_T-K,0)\). Keuntungan maksimum terbatas pada premi \(c\), sedangkan bila \(S_T>K\), kerugian bertambah seiring kenaikan \(S_T\) dan tidak memiliki batas atas teoretis. Titik impas saat jatuh tempo adalah \(K+c\); rumus ini mengabaikan biaya transaksi, pajak, dan ketentuan margin.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat premi yang diterima, \(c\), serta \(K\) dan \(S_T\). 2. Hitung kewajiban opsi \(\max(S_T-K,0)\). 3. Kurangi kewajiban itu dari premi. 4. Uji harga \(S_T\) yang makin tinggi untuk melihat pertumbuhan kerugian bila call berada dalam keadaan menguntungkan bagi pembeli.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Penjual menerima premi 4 per saham untuk call dengan \(K=100\). Jika \(S_T=130\), kewajiban per saham \(=\max(130-100,0)=30\), sehingga hasil bersih \(=4-30=-26\) per saham. Titik impas \(=100+4=104\); jika \(S_T\) terus naik, kerugian terus bertambah. <strong>Jawaban:</strong> kerugian bersih 26 per saham pada \(S_T=130\), dengan titik impas 104 dan kerugian maksimum tidak terbatas secara teoretis. <strong>Latihan inti:</strong> Short call menerima premi 3 per saham, \(K=60\), dan \(S_T=70\). Hitung hasil bersih per saham dan titik impas.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan di sini tidak mencakup persyaratan margin, mekanisme penutupan posisi, maupun risiko operasional perdagangan. Paritas put-call menjadi cakupan Buku 27, bukan pembahasan subbab ini.</p>

<h4>Keterkaitan</h4>
<p>Subbab A menunjukkan bahwa pembeli call membatasi kerugian pada premi. Subbab ini memperlihatkan sisi penjualnya; subbab C membahas bagaimana kepemilikan saham dapat menutup kewajiban penyerahan saham dalam short call. Rujukan utama: Karakteristik posisi short opsi dan profil hasil opsi dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap premi yang diterima membatasi seluruh kerugian: premi hanya membatasi keuntungan penjual, bukan kerugiannya. Verifikasi dengan menghitung \(c-(S_T-K)\) untuk \(S_T>K\) dan menaikkan \(S_T\).</p>

</details>

<details>
<summary><h3>C. Covered call: kepemilikan saham ditambah jual call</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menguraikan komponen covered call dan menghitung hasil bersihnya pada harga jatuh tempo di bawah maupun di atas strike.</p>

<h4>Poin bahasan</h4>
<p>Covered call terdiri atas kepemilikan satu saham dan penjualan satu call atas saham yang sama dengan jumlah yang sesuai. Jika saham dibeli pada \(S_0\), call dijual dengan strike \(K\) untuk premi \(c\), hasil bersih per saham pada jatuh tempo adalah \(S_T-S_0+c-\max(S_T-K,0)\). Untuk \(S_T\leq K\), hasilnya \(S_T-S_0+c\); untuk \(S_T>K\), hasilnya \(K-S_0+c\), sehingga keuntungan atas kenaikan saham dibatasi. Premi memberi bantalan penurunan sebesar \(c\), tetapi tidak menghapus risiko kerugian dari penurunan nilai saham.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat harga beli saham \(S_0\), strike \(K\), dan premi call \(c\). 2. Hitung nilai saham saat jatuh tempo \(S_T\). 3. Kurangi kewajiban call \(\max(S_T-K,0)\), lalu tambahkan premi dan kurangi biaya pembelian saham. 4. Periksa apakah hasil sesuai cabang \(S_T\leq K\) atau \(S_T>K\).</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli saham pada 100 dan menjual call dengan \(K=110\), menerima premi 5 per saham. Jika \(S_T=120\), saham bernilai 120 dan kewajiban call 10; hasil bersih \(=120-100+5-10=15\) per saham. Jika \(S_T=90\), call tidak menghasilkan kewajiban dan hasil bersih \(=90-100+5=-5\) per saham. <strong>Jawaban:</strong> hasil bersih 15 per saham pada \(S_T=120\), dan rugi 5 per saham pada \(S_T=90\). <strong>Latihan inti:</strong> Saham dibeli pada 40, call dijual pada strike 45 dengan premi 2. Hitung hasil bersih per saham jika \(S_T=50\) dan jika \(S_T=35\).</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penyesuaian posisi selama periode berjalan, biaya transaksi, dividen, atau perlakuan pajak. Pengukuran risiko portofolio menjadi cakupan Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan saham dengan short call yang dibahas pada subbab B. Subbab D merangkum batas imbal hasil dan bantalan penurunan, sedangkan subbab E menelaah pengaruh pemilihan strike. Rujukan utama: Strategi covered call dan profil hasil kombinasi saham-opsi dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menyebut covered call sebagai perlindungan penuh terhadap penurunan: saham tetap menanggung rugi ketika harganya turun, dikurangi hanya oleh premi. Verifikasi dengan menghitung hasil untuk \(S_T\) jauh di bawah \(S_0\).</p>

</details>

<details>
<summary><h3>D. Menghitung imbal hasil maksimum dan proteksi turun</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan keuntungan maksimum, titik impas, dan batas perlindungan turun dari covered call dengan asumsi posisi dipertahankan hingga jatuh tempo.</p>

<h4>Poin bahasan</h4>
<p>Untuk saham yang dibeli pada \(S_0\), call yang dijual pada strike \(K\), dan premi \(c\), keuntungan maksimum per saham adalah \(\max(K-S_0,0)+c\) apabila \(K\geq S_0\); hasil itu tercapai saat \(S_T\geq K\). Titik impas adalah \(S_0-c\), dan premi memberi bantalan penurunan sebesar \(c\) per saham relatif terhadap kepemilikan saham tanpa opsi. Jika harga saham turun hingga nol, kerugian terburuk per saham adalah \(S_0-c\). Persentase imbal hasil harus menyebutkan dasar modal yang dipakai; misalnya, terhadap harga beli saham atau terhadap kas bersih \(S_0-c\).</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan \(K\geq S_0\) untuk rumus keuntungan maksimum pada covered call biasa. 2. Hitung \(K-S_0+c\). 3. Hitung titik impas \(S_0-c\) dan bantalan premi \(c\). 4. Hitung persentase imbal hasil dengan membagi hasil bersih pada skenario yang dinilai dengan dasar modal yang dinyatakan secara eksplisit.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham dibeli pada 50; call dijual dengan \(K=55\) dan premi 3 per saham. Keuntungan maksimum \(=55-50+3=8\) per saham. Terhadap harga beli saham, imbal hasil maksimum \(=8/50=0{,}16=16\%\). Titik impas \(=50-3=47\), sehingga premi memberi bantalan 3 per saham. Jika saham jatuh ke nol, hasil bersih \(=0-50+3=-47\) per saham. <strong>Jawaban:</strong> keuntungan maksimum 8 per saham, imbal hasil maksimum 16% atas harga beli saham, titik impas 47, dan kerugian terburuk 47 per saham. <strong>Latihan inti:</strong> Saham dibeli pada 80 dan call dijual pada strike 86 dengan premi 2. Hitung keuntungan maksimum per saham, titik impas, dan persentase imbal hasil maksimum terhadap harga beli saham.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan ini tidak memasukkan biaya, pajak, dividen, atau perubahan nilai posisi sebelum jatuh tempo. Pembahasan rinci tentang pengukuran risiko portofolio ditempatkan dalam Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Subbab C menyusun hasil covered call dari komponennya; subbab ini mengubah profil itu menjadi ukuran batas hasil. Subbab E menjelaskan bagaimana perubahan strike mengubah premi dan batas hasil tersebut. Rujukan utama: Profil hasil strategi opsi dan kombinasi saham dengan opsi dapat dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap premi melindungi seluruh nilai saham: perlindungannya hanya sebesar premi. Memakai penyebut yang tidak dinyatakan saat menghitung persentase: cantumkan apakah dasar modalnya \(S_0\) atau \(S_0-c\).</p>

</details>

<details>
<summary><h3>E. Dampak pemilihan strike ITM, ATM, dan OTM</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengklasifikasikan call sebagai ITM, ATM, atau OTM berdasarkan harga saham dan strike, serta membandingkan konsekuensinya bagi covered call tanpa menganggap premi tertentu berlaku universal.</p>

<h4>Poin bahasan</h4>
<p>Untuk call, strike \(K<S_0\) disebut in-the-money (ITM), \(K\) yang sama atau sangat dekat dengan \(S_0\) disebut at-the-money (ATM), dan \(K>S_0\) disebut out-of-the-money (OTM). Sebutan ini menggambarkan nilai intrinsik saat itu, bukan jaminan hasil di masa depan. Dalam covered call, strike lebih rendah biasanya membatasi kenaikan saham lebih cepat, sedangkan strike lebih tinggi memberi ruang kenaikan lebih besar sebelum saham berpotensi diserahkan; premi aktual bergantung pada kondisi pasar dan parameter kontrak. Hasil saat jatuh tempo tetap dihitung dengan \(S_T-S_0+c-\max(S_T-K,0)\).</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Bandingkan \(K\) dengan \(S_0\) untuk mengklasifikasikan strike. 2. Catat premi yang benar-benar ditawarkan untuk tiap opsi, bukan mengasumsikannya dari kategorinya. 3. Hitung titik impas \(S_0-c\) dan keuntungan maksimum untuk tiap pilihan strike. 4. Bandingkan hasil pada skenario harga jatuh tempo yang sama.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk saham dengan \(S_0=100\), misalkan call ITM \(K=90\) berpremi 13, call ATM \(K=100\) berpremi 7, dan call OTM \(K=110\) berpremi 3. Dengan asumsi premi tersebut, keuntungan maksimum covered call per saham masing-masing ialah \(90-100+13=3\), \(100-100+7=7\), dan \(110-100+3=13\). Ketiga strike diklasifikasikan berdasarkan \(S_0=100\); perhitungan ini tidak menyatakan bahwa premi tersebut selalu berlaku di pasar. <strong>Jawaban:</strong> strike 90 ITM dengan keuntungan maksimum 3; strike 100 ATM dengan keuntungan maksimum 7; strike 110 OTM dengan keuntungan maksimum 13 per saham. <strong>Latihan inti:</strong> Saham berada pada 60. Call dengan strike 55, 60, dan 65 masing-masing berpremi 8, 4, dan 2. Klasifikasikan ketiganya dan hitung keuntungan maksimum covered call untuk masing-masing strike.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak memodelkan peluang harga saham, volatilitas, atau nilai wajar premi. Valuasi binomial menjadi cakupan Buku 29, sedangkan rumus Black–Scholes kontinu dan Greeks rinci menjadi cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab D memberikan ukuran keuntungan maksimum dan bantalan penurunan. Subbab ini menunjukkan bagaimana ukuran tersebut berubah menurut strike; subbab F menerapkan evaluasi numerik covered call untuk satu periode. Rujukan utama: Terminologi opsi dan strategi covered call dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap opsi OTM selalu lebih menguntungkan karena strike-nya lebih tinggi: hasil bergantung pada premi dan harga jatuh tempo. Memakai label ITM/ATM/OTM tanpa membandingkan strike dengan harga saham: periksa \(K\) terhadap \(S_0\).</p>

</details>

<details>
<summary><h3>F. Contoh numerik evaluasi covered call satu periode</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengevaluasi covered call untuk beberapa skenario harga pada akhir satu periode, termasuk menghitung hasil bersih, imbal hasil atas kas bersih, dan titik impas.</p>

<h4>Poin bahasan</h4>
<p>Evaluasi satu periode membandingkan arus kas awal dengan nilai posisi saat jatuh tempo. Untuk satu saham yang dibeli pada \(S_0\), satu call dijual pada strike \(K\) dengan premi \(c\), dan tanpa biaya, kas bersih awal adalah \(S_0-c\); nilai posisi saat jatuh tempo setelah memperhitungkan kewajiban call adalah \(S_T-\max(S_T-K,0)\). Hasil bersih sama dengan nilai terminal dikurangi kas bersih awal. Imbal hasil satu periode dapat dihitung sebagai hasil bersih dibagi kas bersih awal, apabila kas bersih awal positif dan konvensi tersebut dinyatakan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung kas bersih awal \(S_0-c\). 2. Untuk setiap skenario, hitung kewajiban call \(\max(S_T-K,0)\). 3. Hitung nilai terminal bersih saham dan call. 4. Kurangi kas bersih awal untuk memperoleh hasil, lalu bagi hasil tersebut dengan kas bersih awal untuk memperoleh imbal hasil.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli 10 saham pada 100 per saham dan menjual 10 call dengan \(K=105\), menerima premi 4 per saham. Kas bersih awal \(=10(100)-10(4)=960\). Jika \(S_T=90\), nilai terminal bersih \(=10(90)-0=900\); hasil \(=900-960=-60\), dan imbal hasil \(=-60/960=-0{,}0625=-6{,}25\%\). Jika \(S_T=120\), kewajiban call \(=10(120-105)=150\), nilai terminal bersih \(=10(120)-150=1.050\); hasil \(=1.050-960=90\), dan imbal hasil \(=90/960=0{,}09375=9{,}375\%\). Titik impas per saham \(=100-4=96\), dan keuntungan maksimum per saham \(=105-100+4=9\). <strong>Jawaban:</strong> kas bersih awal 960; hasil pada \(S_T=90\) adalah rugi 60 atau \(-6{,}25\%\); hasil pada \(S_T=120\) adalah untung 90 atau \(9{,}375\%\); titik impas 96 per saham. <strong>Latihan inti:</strong> Investor membeli 5 saham pada 30 per saham dan menjual 5 call dengan strike 33, menerima premi 1 per saham. Hitung kas bersih awal, hasil bersih total, dan imbal hasil jika \(S_T=36\).</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini mengasumsikan satu periode, posisi dipertahankan hingga jatuh tempo, dan tidak ada biaya, pajak, atau dividen. Contoh ini tidak menghitung nilai opsi sebelum jatuh tempo ataupun risiko portofolio; pengukuran risiko portofolio menjadi cakupan Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan rumus covered call pada subbab C serta ukuran imbal hasil dan titik impas pada subbab D. Evaluasi satu strategi ini menjadi dasar untuk memahami kombinasi opsi lain pada bab-bab berikutnya. Rujukan utama: Evaluasi payoff opsi dan strategi covered call dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Mengurangi premi dua kali: premi sudah dikurangkan dalam kas bersih awal \(S_0-c\), sehingga jangan mengurangkannya lagi dari hasil terminal. Menghitung call hanya untuk satu kontrak saat saham berjumlah lebih dari satu: samakan jumlah call dengan jumlah saham dalam contoh covered call ini.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Strategi opsi jual tunggal dan cash-secured put</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan opsi put untuk membatasi kerugian atau mengambil posisi dengan kewajiban membeli saham, termasuk pencadangan kas dan perbandingannya dengan covered call. Fokusnya adalah payoff saat jatuh tempo dan kebutuhan dana sederhana; bab berikutnya melanjutkan pembahasan strategi opsi gabungan.</p>

<details>
<summary><h3>A. Long put sebagai asuransi penurunan harga saham</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung payoff, laba-rugi bersih, titik impas, dan kerugian maksimum dari posisi long put pada saat jatuh tempo. Pembaca juga dapat menjelaskan bagaimana put membatasi kerugian atas satu saham yang dimiliki.</p>

<h4>Poin bahasan</h4>
<p>Long put adalah posisi membeli hak, bukan kewajiban, untuk menjual aset acuan pada harga strike K. Untuk satu saham dan satu opsi put, dengan harga saham saat jatuh tempo S_T dan premi put p yang dibayar di awal, payoff put ialah max(K − S_T, 0), sedangkan laba-rugi bersih saat jatuh tempo ialah max(K − S_T, 0) − p. Titik impasnya K − p jika K ≥ p; kerugian maksimum pembeli opsi adalah p per saham, terjadi ketika S_T ≥ K. Bila put dipasangkan dengan saham yang dibeli pada harga S_0, laba-rugi gabungan ialah S_T − S_0 + max(K − S_T, 0) − p. Perhitungan ini mengabaikan bunga, dividen, biaya transaksi, dan pajak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat S_0, K, premi p, jumlah saham, dan jumlah kontrak. 2. Tentukan S_T pada skenario yang diuji. 3. Hitung payoff put dengan max(K − S_T, 0). 4. Kurangi payoff dengan premi untuk memperoleh laba-rugi opsi; jika saham juga dimiliki, tambahkan laba-rugi saham. 5. Periksa hasil pada S_T di atas dan di bawah K.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Seorang investor membeli satu put atas satu saham dengan K = Rp95.000 dan premi p = Rp4.000 per saham. Pada jatuh tempo, S_T = Rp80.000. Payoff put = max(Rp95.000 − Rp80.000, 0) = Rp15.000. Laba-rugi bersih opsi = Rp15.000 − Rp4.000 = Rp11.000. Titik impas = Rp95.000 − Rp4.000 = Rp91.000; kerugian maksimum opsi tetap Rp4.000 per saham. Jika investor juga membeli saham pada S_0 = Rp100.000, laba-rugi saham = Rp80.000 − Rp100.000 = −Rp20.000, sehingga laba-rugi gabungan = −Rp20.000 + Rp11.000 = −Rp9.000. <strong>Jawaban:</strong> Payoff put Rp15.000, laba bersih opsi Rp11.000, dan laba-rugi gabungan dengan saham Rp−9.000 per saham. <strong>Latihan inti:</strong> Put dengan K = Rp120.000 dan premi Rp7.000 dibeli untuk satu saham. Hitung payoff dan laba-rugi bersih opsi jika S_T = Rp105.000.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas valuasi opsi sebelum jatuh tempo, pohon binomial, rumus Black-Scholes kontinu, atau Greeks rinci. Payoff dasar dan paritas put-call merupakan materi Buku 27; valuasi binomial dibahas di Buku 29; Black-Scholes dan Greeks rinci di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Long put menjadi dasar untuk memahami kewajiban pada short put di subbab B dan perlindungan portofolio pada pembahasan lindung nilai. Perbandingan posisi opsi put dengan strategi covered call diteruskan di subbab D. Rujukan utama: Kontrak opsi dan payoff dasar dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut payoff sebagai laba bersih tanpa mengurangi premi; verifikasi dengan menghitung max(K − S_T, 0) − p. Kesalahan lain ialah menganggap put menghapus seluruh kerugian saham; hitung laba-rugi gabungan, termasuk premi dan perubahan harga saham.</p>

</details>

<details>
<summary><h3>B. Short put dan kewajiban pembelian pada strike</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung laba-rugi penjual put dan menjelaskan kewajiban membeli aset acuan pada strike apabila opsi dieksekusi. Pembaca dapat mengidentifikasi laba maksimum dan potensi kerugian posisi.</p>

<h4>Poin bahasan</h4>
<p>Short put berarti menjual kontrak put dan menerima premi p. Pada jatuh tempo, laba-rugi per saham sebelum biaya lain ialah p − max(K − S_T, 0). Laba maksimum terbatas pada premi p dan tercapai jika S_T ≥ K. Jika S_T &lt; K dan opsi dieksekusi, penjual put berkewajiban membeli saham pada K, meskipun harga pasar lebih rendah; kerugian bersihnya dapat menjadi besar ketika harga saham turun. Untuk saham yang secara teoritis dapat turun hingga nol, kerugian maksimum per saham ialah K − p. Jumlah kontrak dan pengali kontrak harus diperhitungkan terpisah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat K, premi yang diterima p, jumlah kontrak, dan pengali kontrak. 2. Hitung selisih K − S_T. 3. Jika selisih positif, hitung kewajiban payoff max(K − S_T, 0); jika tidak, payoff bernilai nol. 4. Kurangi payoff dari premi yang diterima. 5. Jika opsi dieksekusi, catat pembelian saham pada harga K dan bandingkan dengan harga pasar.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor menjual satu put atas satu saham dengan K = Rp50.000 dan menerima premi p = Rp3.000. Saat jatuh tempo, S_T = Rp42.000. Kewajiban payoff = max(Rp50.000 − Rp42.000, 0) = Rp8.000. Laba-rugi bersih = Rp3.000 − Rp8.000 = Rp−5.000 per saham. Jika opsi dieksekusi, investor membeli saham seharga Rp50.000; setelah memperhitungkan premi Rp3.000, biaya bersih efektifnya Rp47.000 per saham. <strong>Jawaban:</strong> Laba-rugi short put Rp−5.000 per saham; saham diperoleh pada biaya bersih efektif Rp47.000 per saham. <strong>Latihan inti:</strong> Penjual put menerima premi Rp4.000 dengan K = Rp70.000. Hitung laba-rugi per saham jika S_T = Rp68.000 dan tentukan apakah put bernilai untuk dieksekusi.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas penentuan premi wajar atau valuasi opsi sebelum jatuh tempo. Valuasi binomial ditangani Buku 29, sedangkan rumus Black-Scholes kontinu dan Greeks rinci ditangani Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi long put pada subbab A dengan menjelaskan sisi penjual kontrak. Kebutuhan pendanaan untuk memenuhi kewajiban short put dibahas lebih lanjut pada subbab C. Rujukan utama: Karakteristik kontrak opsi dan kewajiban penjual dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap premi sebagai batas kerugian penjual put; verifikasi dengan mengurangi payoff kewajiban dari premi. Kesalahan lain ialah mengabaikan kewajiban membeli pada K saat S_T &lt; K; periksa selisih antara strike dan harga pasar.</p>

</details>

<details>
<summary><h3>C. Cash-secured put dengan pencadangan kas penuh</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan kas yang perlu dicadangkan untuk short put yang sepenuhnya dijamin kas dan menghitung hasilnya pada jatuh tempo. Pembaca dapat membedakan kecukupan dana untuk penugasan dari laba-rugi strategi.</p>

<h4>Poin bahasan</h4>
<p>Cash-secured put adalah short put yang disertai pencadangan kas untuk membayar pembelian saham jika opsi dieksekusi. Untuk satu kontrak dengan pengali n saham dan strike K, kebutuhan cadangan bruto ialah nK. Jika premi diterima di awal, kas bersih yang tersedia setelah premi dapat menjadi nK + np, tetapi cadangan bruto tetap dapat disiapkan sebesar nK agar dana pembelian tidak bergantung pada premi. Pada harga jatuh tempo S_T per saham, laba-rugi bersih opsi ialah n[p − max(K − S_T, 0)]. Jika opsi dieksekusi, saham dibeli pada K; setelah memperhitungkan premi, biaya bersih efektif per saham ialah K − p. Perhitungan tidak memasukkan bunga atas kas, biaya, atau pajak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat strike K, premi p per saham, dan pengali n. 2. Hitung cadangan kas bruto nK. 3. Hitung payoff per saham max(K − S_T, 0), lalu kalikan dengan n. 4. Hitung laba-rugi bersih n[p − max(K − S_T, 0)]. 5. Jika terjadi penugasan, verifikasi kas cukup membayar nK dan hitung biaya bersih efektif K − p per saham.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor menjual satu put dengan K = Rp40.000, menerima premi Rp2.000 per saham, dan kontrak mewakili 100 saham. Cadangan kas bruto = 100 × Rp40.000 = Rp4.000.000. Pada S_T = Rp35.000, payoff per saham = max(Rp40.000 − Rp35.000, 0) = Rp5.000; total payoff = 100 × Rp5.000 = Rp500.000. Premi diterima = 100 × Rp2.000 = Rp200.000, sehingga laba-rugi bersih = Rp200.000 − Rp500.000 = Rp−300.000. Jika dieksekusi, investor membayar Rp4.000.000 untuk 100 saham; biaya bersih efektif setelah premi = Rp4.000.000 − Rp200.000 = Rp3.800.000, atau Rp38.000 per saham. <strong>Jawaban:</strong> Cadangan bruto Rp4.000.000, laba-rugi bersih Rp−300.000, dan biaya bersih efektif saham Rp38.000 per saham. <strong>Latihan inti:</strong> Satu kontrak mewakili 100 saham; short put memiliki K = Rp55.000 dan premi Rp1.500 per saham. Hitung cadangan kas bruto dan laba-rugi bersih jika S_T = Rp52.000.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak memodelkan bunga atas kas yang dicadangkan, risiko likuiditas, atau persyaratan margin broker. Pengukuran risiko portofolio dibahas di Buku 21; valuasi opsi binomial di Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Cash-secured put menerapkan kewajiban short put pada subbab B dengan pendanaan yang disiapkan sebelumnya. Profil hasilnya dibandingkan dengan covered call pada subbab D, lalu titik impas dan kebutuhan dana dirangkum pada subbab E. Rujukan utama: Opsi put, premi, dan kewajiban kontraktual dirujuk pada [S1] dan [S2]. Konsep nilai waktu uang yang relevan bila bunga kas diperhitungkan dapat ditelusuri pada [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menghitung cadangan hanya sebesar kerugian yang diperkirakan; untuk pencadangan penuh, gunakan nK. Kesalahan lain ialah menyamakan kas yang dicadangkan dengan biaya bersih efektif saham; verifikasi keduanya secara terpisah: nK dan K − p per saham.</p>

</details>

<details>
<summary><h3>D. Perbandingan profil laba rugi terhadap covered call</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan hasil saat jatuh tempo dari cash-secured put dan covered call dengan strike serta jatuh tempo sama. Pembaca dapat menyebutkan asumsi yang diperlukan agar perbandingan payoff terminal tidak disalahartikan sebagai kesamaan seluruh biaya atau hasil investasi.</p>

<h4>Poin bahasan</h4>
<p>Covered call terdiri atas satu saham dan satu call yang dijual; dengan harga beli saham S_0, strike K, dan premi call c, laba-rugi saat jatuh tempo per saham ialah S_T − S_0 − max(S_T − K, 0) + c. Cash-secured put dengan strike sama dan premi put p memiliki laba-rugi opsi p − max(K − S_T, 0), di luar bunga kas. Identitas terminal min(S_T, K) berlaku untuk nilai saham pada covered call sebelum biaya awal, dan K − max(K − S_T, 0) = min(S_T, K) untuk kas sebesar K setelah kewajiban put; keduanya menunjukkan bentuk nilai terminal yang sama sebelum memperhitungkan premi. Premi, biaya pendanaan, dividen, dan harga awal dapat membuat laba-rugi bersih berbeda. Karena itu, jangan menganggap kedua strategi selalu setara secara ekonomi tanpa menyatakan asumsi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan K, S_T, jumlah saham, dan premi masing-masing opsi. 2. Hitung laba-rugi covered call dengan rumus saham ditambah short call. 3. Hitung laba-rugi cash-secured put dengan rumus premi put dikurangi payoff put. 4. Bandingkan hasil pada S_T di bawah dan di atas K. 5. Catat perbedaan modal awal, bunga kas, dividen, dan premi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Bandingkan satu covered call (membeli saham pada S_0 = Rp100.000 dan menjual call K = Rp100.000 dengan premi Rp5.000) dengan satu cash-secured put (K = Rp100.000 dan premi put Rp5.000), masing-masing untuk satu saham. Abaikan bunga dan dividen. Jika S_T = Rp80.000, covered call menghasilkan laba-rugi saham Rp80.000 − Rp100.000 = Rp−20.000, call tidak dieksekusi, dan premi Rp5.000 membuat laba-rugi bersih Rp−15.000. Cash-secured put menghasilkan payoff put Rp20.000 dan laba-rugi bersih Rp5.000 − Rp20.000 = Rp−15.000. Jika S_T = Rp120.000, covered call menghasilkan laba-rugi saham Rp20.000, tetapi call merugi Rp20.000 bagi penjual; ditambah premi Rp5.000, hasil bersih Rp5.000. Cash-secured put tidak memiliki payoff dan menghasilkan premi Rp5.000. <strong>Jawaban:</strong> Dalam dua skenario, kedua strategi memberi hasil bersih sama: Rp−15.000 pada S_T = Rp80.000 dan Rp5.000 pada S_T = Rp120.000, berdasarkan asumsi premi sama dan tanpa bunga atau dividen. <strong>Latihan inti:</strong> Dengan asumsi yang sama, hitung laba-rugi bersih kedua strategi jika S_T = Rp100.000.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak membuktikan kesetaraan premi pasar atau kesetaraan hasil setelah bunga, dividen, biaya transaksi, dan pajak. Paritas put-call sebagai hubungan harga merupakan materi Buku 27; pengukuran risiko portofolio dibahas di Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan kewajiban short put pada subbab B dan pencadangan kas pada subbab C dengan covered call. Subbab E menutup bab dengan pemeriksaan titik impas serta kebutuhan dana awal. Rujukan utama: Payoff opsi dan strategi saham-opsi dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyamakan bentuk nilai terminal dengan laba-rugi bersih tanpa memasukkan harga awal dan premi; hitung kedua komponen secara eksplisit. Kesalahan lain ialah menganggap premi call dan put pasti sama; perlakukan premi sebagai input yang harus diketahui atau dihitung dalam kerangka valuasi tersendiri.</p>

</details>

<details>
<summary><h3>E. Verifikasi titik impas dan kebutuhan dana awal</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi titik impas long put dan cash-secured put menggunakan rumus laba-rugi. Pembaca dapat menghitung kebutuhan kas awal untuk membeli put atau mencadangkan dana bagi short put.</p>

<h4>Poin bahasan</h4>
<p>Untuk long put, titik impas saat jatuh tempo ialah S_T = K − p jika K ≥ p, karena pada titik tersebut K − S_T = p. Pengeluaran awal untuk satu kontrak dengan pengali n adalah np; jika saham juga dibeli, kebutuhan dana awal mencakup nS_0 dan np. Untuk cash-secured put, titik impas laba-rugi opsi ialah S_T = K − p; kas yang dicadangkan penuh ialah nK, sedangkan premi yang diterima n p. Jika K &lt; p, rumus K − p tidak berada pada domain harga saham nonnegatif dan laba put tidak pernah negatif pada S_T ≥ 0; keadaan tersebut perlu diperiksa sebagai input, bukan diterapkan secara mekanis. Rumus mengabaikan bunga, biaya, dan pajak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat K, p, n, dan—untuk long put—S_0 bila saham dimiliki. 2. Hitung titik impas K − p dan pastikan nilainya sesuai domain harga yang diuji. 3. Hitung premi total np. 4. Untuk cash-secured put, hitung cadangan bruto nK. 5. Uji titik impas dengan memasukkan S_T = K − p ke rumus laba-rugi dan pastikan hasilnya nol.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor menjual satu cash-secured put dengan K = Rp60.000, premi p = Rp2.000 per saham, dan pengali n = 100. Titik impas = Rp60.000 − Rp2.000 = Rp58.000 per saham. Cadangan kas bruto = 100 × Rp60.000 = Rp6.000.000; premi diterima = 100 × Rp2.000 = Rp200.000. Verifikasi pada S_T = Rp58.000: payoff per saham = Rp60.000 − Rp58.000 = Rp2.000, sama dengan premi, sehingga laba-rugi total = 100 × (Rp2.000 − Rp2.000) = Rp0. <strong>Jawaban:</strong> Titik impas Rp58.000 per saham, cadangan kas bruto Rp6.000.000, dan laba-rugi pada titik impas Rp0. <strong>Latihan inti:</strong> Investor membeli satu put dengan K = Rp90.000 dan premi Rp6.000 per saham, untuk 100 saham. Tentukan titik impas, premi total yang dibayar, dan laba-rugi opsi jika S_T sama dengan titik impas.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menghitung nilai kini dana, tingkat pengembalian, premi wajar, atau sensitivitas harga opsi. Pembahasan rinci nilai waktu uang berada di luar cakupan bab; valuasi binomial ditangani Buku 29 dan Black-Scholes serta Greeks rinci ditangani Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memeriksa secara numerik hasil long put pada subbab A dan cash-secured put pada subbab C. Pemeriksaan titik impas dan dana awal menjadi landasan untuk menilai strategi opsi gabungan dalam bab berikutnya. Rujukan utama: Rumus payoff dan hubungan premi terhadap laba-rugi opsi dirujuk pada [S1] dan [S2]. Nilai waktu uang untuk analisis lanjutan dapat dirujuk pada [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menghitung premi per saham sebagai premi total kontrak; kalikan dengan pengali n. Kesalahan lain ialah memeriksa titik impas tanpa memasukkan hasil ke rumus laba-rugi; lakukan substitusi langsung dan pastikan hasilnya nol.</p>

</details>
</details>

<details>
<summary><h2>Bab 4: Strategi perlindungan nilai dengan protective put dan collar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas protective put dan collar sebagai cara membatasi kerugian portofolio dengan menukar biaya premi atau sebagian potensi kenaikan. Fokusnya adalah konstruksi, hasil pada beberapa harga akhir, dan trade-off; bab berikutnya dapat memperluas analisis ke strategi spread dan kombinasi opsi lainnya.</p>

<details>
<summary><h3>A. Konstruksi protective put untuk menjaga nilai portofolio</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun protective put untuk posisi saham dan menghitung nilai portofolio saat jatuh tempo pada harga saham di bawah maupun di atas strike.</p>

<h4>Poin bahasan</h4>
<p>Protective put terdiri atas posisi beli saham dan beli put atas saham yang sama, dengan jumlah kontrak yang disesuaikan terhadap rasio saham per kontrak. Untuk satu saham, nilai terminal sebelum biaya adalah S_T + max(K − S_T, 0) = max(S_T, K), dengan S_T harga saham saat jatuh tempo dan K strike put. Jika saham awal dibeli pada S_0 dan premi put p dibayar di muka, laba-rugi per saham terhadap biaya awal adalah max(S_T, K) − S_0 − p. Batas nilai terminal ini berlaku pada saat jatuh tempo dan mengandaikan put dapat dieksekusi sesuai ketentuan kontrak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat jumlah saham, S_0, strike K, dan premi p. 2. Hitung nilai put saat jatuh tempo, max(K − S_T, 0). 3. Jumlahkan nilai put dan saham untuk memperoleh nilai terminal kotor. 4. Kurangi biaya awal saham dan premi untuk memperoleh laba-rugi, dengan mengabaikan biaya transaksi dan bunga.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli satu saham seharga $100 dan satu put ber-strike $95 dengan premi $4. Jika S_T = $80, nilai put = max($95 − $80, 0) = $15; nilai saham dan put = $80 + $15 = $95; laba-rugi = $95 − $100 − $4 = −$9. Jika S_T = $110, nilai put = $0; nilai terminal = $110; laba-rugi = $110 − $104 = $6. <strong>Jawaban:</strong> Nilai terminal minimum pada dua skenario tersebut adalah $95; laba-ruginya masing-masing −$9 dan $6 per saham. <strong>Latihan inti:</strong> Saham dibeli seharga $120 dan put ber-strike $110 dibeli dengan premi $5. Hitung nilai terminal kotor dan laba-rugi jika S_T = $90.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak mengulang definisi payoff dasar secara menyeluruh atau paritas put-call; materi tersebut menjadi milik Buku 27. Valuasi binomial menjadi milik Buku 29, sedangkan rumus Black–Scholes kontinu dan Greeks rinci menjadi milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan struktur perlindungan yang menjadi dasar pembahasan biaya premi pada subbab B. Perlindungan put kemudian dibandingkan dengan collar pada subbab C. Rujukan utama: Konstruksi opsi dan strategi perlindungan nilai dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap protective put menjamin modal awal tanpa biaya: strike hanya menetapkan nilai terminal kotor minimum, sedangkan premi mengurangi hasil bersih. Verifikasi dengan mengurangkan S_0 dan premi dari nilai terminal.</p>

</details>

<details>
<summary><h3>B. Biaya premi sebagai deductible asuransi harga</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan nilai perlindungan kotor dari hasil bersih setelah premi dan menjelaskan bagaimana strike menentukan tingkat perlindungan.</p>

<h4>Poin bahasan</h4>
<p>Premi p adalah biaya awal untuk memperoleh hak menjual pada strike K. Dalam analogi asuransi, selisih S_0 − K dapat dipandang sebagai bagian penurunan harga yang tetap ditanggung pemegang saham sebelum put memberikan pembayaran; analogi ini tidak berarti kontraknya sama dengan polis asuransi. Untuk satu saham, hasil bersih saat jatuh tempo adalah max(S_T, K) − S_0 − p. Jika S_T &lt; K, hasil bersih menjadi K − S_0 − p, sehingga premi menurunkan hasil lantai bersih. Analisis ini mengabaikan nilai waktu uang, biaya transaksi, dan pajak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan S_0, K, dan premi p. 2. Hitung selisih perlindungan awal S_0 − K. 3. Untuk setiap S_T, hitung pembayaran put max(K − S_T, 0). 4. Kurangi S_0 dan p dari nilai terminal gabungan; periksa apakah hasil untuk S_T di bawah K konstan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli saham pada $100 dan put ber-strike $90 dengan premi $3. Jika S_T = $70, pembayaran put = $90 − $70 = $20; nilai terminal gabungan = $70 + $20 = $90. Hasil tanpa premi terhadap investasi saham awal = $90 − $100 = −$10; setelah premi, hasil bersih = $90 − $100 − $3 = −$13. Tanpa put, kerugian saham adalah $70 − $100 = −$30. <strong>Jawaban:</strong> Put memperbaiki hasil sebesar $20 dibandingkan posisi tanpa lindung nilai, tetapi hasil bersih tetap rugi $13 karena biaya premi. <strong>Latihan inti:</strong> Saham dibeli seharga $80; put ber-strike $72 berharga $2. Hitung hasil bersih jika harga saham saat jatuh tempo $60, lalu bandingkan dengan posisi tanpa put.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penetapan harga premi melalui model kontinu, volatilitas tersirat, atau Greeks rinci; topik tersebut menjadi milik Buku 30. Pengukuran risiko portofolio menjadi milik Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Analisis premi pada subbab ini menjelaskan biaya proteksi put pada subbab A dan menjadi alasan collar pada subbab C menggabungkan pembelian put dengan penjualan call. Rujukan utama: Strategi opsi dan hubungan antara premi, strike, serta perlindungan dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menyebut strike sebagai lantai hasil bersih tanpa memperhitungkan premi. Verifikasi hasil dengan mengurangkan harga beli saham dan premi dari nilai terminal gabungan.</p>

</details>

<details>
<summary><h3>C. Collar: membiayai put dengan menjual call OTM</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membangun collar dari saham, put yang dibeli, dan call OTM yang dijual, lalu menghitung hasil pada harga akhir di bawah, di antara, dan di atas kedua strike.</p>

<h4>Poin bahasan</h4>
<p>Collar standar atas satu saham terdiri atas saham, long put ber-strike K_P, dan short call ber-strike K_C, dengan K_P &lt; K_C. Nilai terminal gabungan per saham adalah S_T + max(K_P − S_T, 0) − max(S_T − K_C, 0) = max(K_P, min(S_T, K_C)). Jika premi put p dan premi call yang diterima c dibayar pada awal transaksi, arus kas bersih awal untuk opsi adalah p − c. Laba-rugi total terhadap pembelian saham pada S_0 adalah nilai terminal gabungan − S_0 − p + c, sebelum biaya dan bunga.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat S_0, K_P, K_C, p, dan c serta pastikan K_P &lt; K_C. 2. Tentukan apakah S_T di bawah K_P, di antara strike, atau di atas K_C. 3. Hitung nilai saham, pembayaran put, dan kewajiban call secara terpisah. 4. Jumlahkan komponen tersebut dan kurangi biaya awal bersih.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham dibeli pada $100, put K_P = $95 dibeli dengan premi $3, dan call K_C = $110 dijual dengan premi $2. Biaya awal bersih = $3 − $2 = $1. Jika S_T = $80, nilai terminal = $80 + $15 − $0 = $95 dan laba-rugi = $95 − $100 − $1 = −$6. Jika S_T = $100, nilai terminal = $100 dan laba-rugi = −$1. Jika S_T = $120, nilai terminal = $120 + $0 − $10 = $110 dan laba-rugi = $110 − $101 = $9. <strong>Jawaban:</strong> Laba-rugi pada tiga skenario tersebut adalah −$6, −$1, dan $9 per saham. <strong>Latihan inti:</strong> Saham dibeli pada $50; put K_P = $46 berpremi $2 dan call K_C = $55 berpremi $1. Hitung laba-rugi collar jika S_T = $60.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penilaian teoretis premi atau strategi eksekusi dinamis. Valuasi binomial menjadi milik Buku 29, sedangkan Black–Scholes kontinu dan Greeks rinci menjadi milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Collar menggunakan perlindungan put yang telah dijelaskan pada subbab A dan B, lalu mengurangi biaya bersih melalui call yang dijual. Subbab D membahas pemilihan strike untuk menargetkan biaya opsi awal nol. Rujukan utama: Kombinasi opsi untuk membatasi hasil dan strategi collar dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan kewajiban short call ketika harga saham melampaui K_C. Verifikasi bahwa nilai terminal collar tidak naik di atas K_C per saham pada harga akhir di atas strike call.</p>

</details>

<details>
<summary><h3>D. Zero-cost collar dan penentuan pasangan strike</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi pasangan strike yang memenuhi syarat zero-cost berdasarkan premi yang tersedia dan menghitung hasil collar tersebut pada harga akhir yang dipilih.</p>

<h4>Poin bahasan</h4>
<p>Zero-cost collar berarti premi call yang diterima sama dengan premi put yang dibayar pada saat pembukaan, yaitu c(K_C) = p(K_P), sehingga biaya opsi bersih awal p − c = 0. Istilah ini tidak berarti transaksi tanpa biaya lain atau tanpa konsekuensi ekonomi: call yang dijual membatasi kenaikan, dan biaya transaksi, pajak, serta perbedaan waktu penyelesaian dapat tetap berlaku. Pasangan strike harus memenuhi K_P &lt; K_C dan kecocokan premi pada kuotasi pasar yang relevan; tidak ada jaminan pasangan tersebut selalu tersedia.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan batas bawah K_P yang dikehendaki. 2. Periksa kuotasi premi put pada K_P dan cari call dengan strike K_C &gt; K_P yang preminya sama. 3. Catat asumsi waktu jatuh tempo dan jumlah kontrak yang sepadan. 4. Hitung nilai terminal dengan max(K_P, min(S_T, K_C)); kurangi S_0 untuk memperoleh laba-rugi jika premi bersih nol.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Misalkan kuotasi ilustratif untuk saham dengan S_0 = $100 menunjukkan put K_P = $92 berpremi $4 dan call K_C = $108 berpremi $4, untuk jatuh tempo yang sama. Biaya opsi bersih = $4 − $4 = $0. Jika S_T = $85, nilai terminal collar = $92 dan laba-rugi = $92 − $100 = −$8. Jika S_T = $115, nilai terminal = $108 dan laba-rugi = $108 − $100 = $8. <strong>Jawaban:</strong> Collar tersebut berbiaya premi bersih nol; laba-rugi pada kedua skenario adalah −$8 dan $8 per saham, sebelum biaya lain. <strong>Latihan inti:</strong> S_0 = $75; put K_P = $70 dan call K_C = $82 masing-masing berpremi $3. Hitung laba-rugi zero-cost collar jika S_T = $65 dan jika S_T = $90.</p>

<h4>Batas Cakupan</h4>
<p>Contoh kuotasi bersifat ilustratif dan bukan rekomendasi atau klaim mengenai harga pasar. Subbab ini tidak mencakup model untuk menentukan premi; valuasi binomial menjadi milik Buku 29 dan valuasi Black–Scholes kontinu menjadi milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konstruksi collar pada subbab C dengan syarat biaya premi bersih nol. Subbab E menggunakan payoff strategi perlindungan untuk membandingkan hasil di beberapa skenario pasar. Rujukan utama: Strategi collar serta sifat kontrak opsi dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap zero-cost collar tidak memiliki pengorbanan: premi bersih nol tidak menghilangkan batas kenaikan akibat short call. Verifikasi hasil pada S_T &gt; K_C untuk melihat batas nilai terminal.</p>

</details>

<details>
<summary><h3>E. Simulasi kinerja pada skenario pasar turun dan naik</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan hasil saham tanpa lindung nilai, protective put, dan collar pada skenario harga akhir turun, datar, dan naik menggunakan asumsi yang sama.</p>

<h4>Poin bahasan</h4>
<p>Simulasi skenario membandingkan hasil pada sejumlah nilai S_T tanpa menyatakan probabilitas masing-masing skenario. Untuk saham saja, laba-rugi per saham adalah S_T − S_0. Untuk protective put, hasilnya max(S_T, K_P) − S_0 − p. Untuk collar, hasilnya max(K_P, min(S_T, K_C)) − S_0 − p + c. Perbandingan hanya adil jika jumlah saham, jatuh tempo, dan basis perhitungan sama; contoh berikut mengabaikan bunga, biaya transaksi, dan pajak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan S_0 serta strike dan premi strategi. 2. Pilih skenario S_T yang mencakup rentang di bawah strike put, antara strike, dan di atas strike call. 3. Hitung hasil tiap strategi dengan rumus yang sesuai. 4. Bandingkan hasil per saham dan tandai batas bawah atau batas atas yang terbentuk.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk S_0 = $100, protective put K_P = $95 berpremi $4, dan collar dengan put tersebut serta call K_C = $110 yang dijual seharga $2, biaya bersih collar adalah $2. Pada S_T = $80, hasil saham saja = −$20; protective put = $95 − $100 − $4 = −$9; collar = $95 − $100 − $2 = −$7. Pada S_T = $105, hasil saham saja = $5; protective put = $105 − $104 = $1; collar = $105 − $102 = $3. Pada S_T = $120, hasil saham saja = $20; protective put = $120 − $104 = $16; collar = $110 − $102 = $8. <strong>Jawaban:</strong> Urutan hasil saham, protective put, dan collar masing-masing adalah (−$20, −$9, −$7), ($5, $1, $3), dan ($20, $16, $8) per saham untuk ketiga skenario. <strong>Latihan inti:</strong> Dengan S_0 = $60, protective put K_P = $55 berpremi $2, dan call collar K_C = $66 dijual seharga $1, hitung hasil ketiga posisi pada S_T = $50, $62, dan $70.</p>

<h4>Batas Cakupan</h4>
<p>Simulasi ini bukan ukuran probabilistik kerugian atau risiko portofolio. Pengukuran risiko portofolio menjadi milik Buku 21; metode valuasi opsi menjadi milik Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Simulasi menggabungkan rumus protective put dari subbab A–B dan collar dari subbab C–D. Hasilnya menjadi landasan untuk menilai trade-off pada subbab F. Rujukan utama: Analisis payoff strategi opsi dan penggunaan skenario dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan strategi terbaik hanya dari satu skenario. Verifikasi setidaknya satu harga di bawah put, satu di antara strike, dan satu di atas call sebelum membandingkan hasil.</p>

</details>

<details>
<summary><h3>F. Analisis trade-off antara proteksi penuh dan batas untung</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan perbedaan hasil protective put dan collar serta menghitung konsekuensi premi dan batas kenaikan untuk tujuan perlindungan yang berbeda.</p>

<h4>Poin bahasan</h4>
<p>Protective put menetapkan lantai nilai terminal kotor pada K_P, tetapi pemegang saham menanggung biaya premi p sehingga lantai laba-rugi bersih per saham adalah K_P − S_0 − p. Collar mempertahankan lantai kotor K_P dan menambahkan batas nilai terminal kotor K_C; hasil bersihnya memasukkan premi call yang diterima, yaitu max(K_P, min(S_T, K_C)) − S_0 − p + c. Dibanding protective put dengan put yang sama, collar mengurangi biaya awal sebesar c tetapi melepaskan kenaikan nilai di atas K_C. “Proteksi penuh” di sini berarti lantai sesuai strike pada jatuh tempo, bukan jaminan modal tanpa biaya atau tanpa risiko operasional.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan lantai nilai terminal yang ditargetkan melalui K_P. 2. Hitung biaya protective put dan lantai bersihnya. 3. Jika memakai collar, pilih K_C dan catat premi call yang diterima. 4. Bandingkan biaya awal, lantai bersih, serta hasil pada S_T di atas K_C; sesuaikan pilihan dengan kebutuhan perlindungan dan toleransi batas kenaikan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham dibeli seharga $100; put ber-strike $95 berpremi $4. Protective put memiliki lantai hasil bersih $95 − $100 − $4 = −$9 per saham dan tidak membatasi kenaikan sebelum biaya premi: pada S_T = $120, hasilnya $120 − $100 − $4 = $16. Jika investor menjual call K_C = $110 seharga $2, biaya bersih opsi turun menjadi $4 − $2 = $2; lantai bersih collar menjadi $95 − $100 − $2 = −$7, sedangkan hasil pada S_T = $120 dibatasi menjadi $110 − $100 − $2 = $8. <strong>Jawaban:</strong> Collar memperbaiki lantai bersih sebesar $2, dari −$9 menjadi −$7, tetapi mengurangi hasil pada S_T = $120 sebesar $8, dari $16 menjadi $8. <strong>Latihan inti:</strong> Saham dibeli seharga $40; put K_P = $36 berpremi $1,50 dan call K_C = $44 dijual seharga $1. Hitung lantai hasil bersih protective put dan collar, lalu hitung hasil kedua strategi jika S_T = $50.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengoptimalkan strike berdasarkan preferensi risiko atau distribusi probabilitas harga. Pengukuran risiko portofolio menjadi milik Buku 21; Greeks rinci dan valuasi kontinu menjadi milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini merangkum perbandingan protective put dan collar yang dihitung pada subbab A–E. Prinsip menukar biaya proteksi dengan batas hasil dapat diterapkan sebagai pengantar saat mempelajari strategi kombinasi opsi lain. Rujukan utama: Karakteristik strategi opsi dan trade-off perlindungan dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan lantai nilai terminal kotor dengan laba-rugi bersih, atau menyebut collar memberikan proteksi tanpa pengorbanan. Verifikasi keduanya dengan memasukkan S_T di bawah K_P dan di atas K_C ke rumus hasil bersih.</p>

</details>
</details>

<details>
<summary><h2>Bab 5: Bull spread menggunakan call dan put</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan bull spread berbasis call dan put untuk pandangan kenaikan harga yang terbatas, dengan asumsi posisi dipertahankan sampai jatuh tempo dan biaya transaksi diabaikan. Fokusnya adalah struktur posisi dan hasil akhirnya; bab berikutnya memperluas perbandingan strategi melalui bear spread.</p>

<details>
<summary><h3>A. Bull call spread: beli strike rendah, jual strike tinggi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun bull call spread dengan dua call berjatuh tempo sama dan menentukan debit bersih, batas laba-rugi, serta titik impasnya. Pembaca juga dapat menjelaskan mengapa strategi ini membatasi potensi laba maupun kerugian.</p>

<h4>Poin bahasan</h4>
<p>Bull call spread terdiri atas membeli call dengan strike rendah K<sub>1</sub> dan menjual call dengan strike tinggi K<sub>2</sub>, dengan K<sub>1</sub> &lt; K<sub>2</sub> dan tanggal jatuh tempo sama. Jika premi masing-masing call adalah c<sub>1</sub> dan c<sub>2</sub>, debit bersih d = c<sub>1</sub> − c<sub>2</sub>. Payoff saat jatuh tempo adalah max(S<sub>T</sub>−K<sub>1</sub>,0) − max(S<sub>T</sub>−K<sub>2</sub>,0); laba-rugi sebelum biaya transaksi adalah payoff − d. Untuk 0 &lt; d &lt; K<sub>2</sub>−K<sub>1</sub>, rugi maksimum = d, laba maksimum = K<sub>2</sub>−K<sub>1</sub>−d, dan titik impas = K<sub>1</sub>+d.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan arah pandangan harga yang moderat naik dan pilih satu tanggal jatuh tempo. 2. Beli call ber-strike K<sub>1</sub> dan jual call ber-strike K<sub>2</sub> yang lebih tinggi. 3. Hitung debit d dari premi beli dikurangi premi jual. 4. Hitung laba-rugi pada harga jatuh tempo yang relevan menggunakan payoff kedua call, lalu periksa batas maksimum dan titik impas.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham berada pada harga 100. Beli call K<sub>1</sub>=95 dengan premi 8 dan jual call K<sub>2</sub>=105 dengan premi 3; debit bersih = 8−3 = 5 per saham. Lebar spread = 105−95 = 10, sehingga rugi maksimum 5, laba maksimum 10−5 = 5, dan titik impas 95+5 = 100. Jika S<sub>T</sub>=110, payoff bersih = (110−95)−(110−105)=10; laba = 10−5=5. Jika S<sub>T</sub>=95, payoff nol dan laba = −5. <strong>Jawaban:</strong> debit 5, rugi maksimum 5, laba maksimum 5, titik impas 100 per saham. <strong>Latihan inti:</strong> Beli call K<sub>1</sub>=50 berpremi 6 dan jual call K<sub>2</sub>=58 berpremi 2. Hitung debit, laba maksimum, rugi maksimum, titik impas, dan laba-rugi jika S<sub>T</sub>=55.</p>

<h4>Batas Cakupan</h4>
<p>Payoff dasar opsi secara umum dan paritas put-call dibahas dalam Buku 27. Valuasi binomial ditangani Buku 29, sedangkan rumus Black-Scholes kontinu dan Greeks rinci ditangani Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menjadi dasar pembanding untuk bull put spread pada Subbab B. Rumus debit, payoff, dan titik impas juga dipakai pada perbandingan strategi dengan long call tunggal di Subbab E. Rujukan utama: Struktur spread call dan karakteristik payoff opsi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menghitung laba maksimum sebagai lebar spread tanpa mengurangi debit; verifikasi dengan mengurangkan seluruh premi bersih dari payoff maksimum. Kesalahan lain ialah menjual call pada strike lebih rendah daripada call yang dibeli, yang membalikkan struktur strategi.</p>

</details>

<details>
<summary><h3>B. Bull put spread: kredit premi bersih dan syarat margin</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun bull put spread dengan put berjatuh tempo sama dan menghitung kredit bersih, laba maksimum, rugi maksimum, serta titik impas. Pembaca dapat membedakan kredit premi dari laba yang sudah terealisasi dan mengenali kebutuhan margin yang ditetapkan perantara.</p>

<h4>Poin bahasan</h4>
<p>Bull put spread terdiri atas menjual put ber-strike tinggi K<sub>2</sub> dan membeli put ber-strike rendah K<sub>1</sub>, dengan K<sub>1</sub> &lt; K<sub>2</sub> serta jatuh tempo sama. Jika premi put yang dijual p<sub>2</sub> dan premi put yang dibeli p<sub>1</sub>, kredit bersih q = p<sub>2</sub>−p<sub>1</sub>. Payoff saat jatuh tempo = −max(K<sub>2</sub>−S<sub>T</sub>,0) + max(K<sub>1</sub>−S<sub>T</sub>,0); laba-rugi = payoff + q. Untuk 0 &lt; q &lt; K<sub>2</sub>−K<sub>1</sub>, laba maksimum = q, rugi maksimum = K<sub>2</sub>−K<sub>1</sub>−q, dan titik impas = K<sub>2</sub>−q. Kredit yang diterima saat pembukaan bukan berarti laba tanpa risiko: posisi short put menimbulkan kewajiban potensial. Persyaratan margin bergantung pada aturan bursa dan perantara, sehingga tidak dapat ditentukan hanya dari rumus payoff.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih dua put dengan jatuh tempo sama dan K<sub>1</sub> &lt; K<sub>2</sub>. 2. Jual put K<sub>2</sub> dan beli put K<sub>1</sub> sebagai pembatas risiko. 3. Hitung kredit q dan lebar spread K<sub>2</sub>−K<sub>1</sub>. 4. Hitung titik impas dan batas laba-rugi. 5. Sebelum membuka posisi, periksa ketentuan margin dan risiko penugasan pada perantara yang digunakan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jual put K<sub>2</sub>=105 dengan premi 6 dan beli put K<sub>1</sub>=95 dengan premi 2; kredit bersih q=6−2=4 per saham. Lebar spread = 105−95=10. Laba maksimum = 4, rugi maksimum = 10−4=6, dan titik impas = 105−4=101. Jika S<sub>T</sub>=98, payoff opsi = −(105−98)+max(95−98,0)=−7; laba-rugi = −7+4=−3 per saham. <strong>Jawaban:</strong> kredit 4, laba maksimum 4, rugi maksimum 6, titik impas 101, dan laba-rugi pada S<sub>T</sub>=98 adalah rugi 3 per saham. <strong>Latihan inti:</strong> Jual put K<sub>2</sub>=80 berpremi 7 dan beli put K<sub>1</sub>=72 berpremi 3. Hitung kredit, batas laba-rugi, titik impas, dan laba-rugi jika S<sub>T</sub>=75.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan rinci margin menurut yurisdiksi, bursa, atau perantara tidak dibahas; ketentuan tersebut perlu diperiksa pada dokumen resmi penyedia layanan. Pengukuran risiko portofolio ditangani Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menyajikan bentuk kredit dari bull spread yang kontras dengan debit bull call spread pada Subbab A. Kesetaraan profil pada kondisi tertentu dijelaskan melalui paritas put-call di Subbab D. Rujukan utama: Strategi spread opsi, risiko posisi short, dan pertimbangan praktik perdagangan: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kredit awal sebagai laba maksimum tanpa memperhitungkan kerugian short put adalah keliru; hitung hasil pada S<sub>T</sub> di bawah K<sub>1</sub> untuk memverifikasi rugi maksimum. Kesalahan lain ialah menganggap margin selalu sama dengan lebar spread; margin aktual mengikuti ketentuan perantara dan aturan yang berlaku.</p>

</details>

<details>
<summary><h3>C. Menghitung laba maksimum, rugi maksimum, dan titik impas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memperoleh batas hasil dan titik impas bull spread dari strike serta premi bersih tanpa mengandalkan tebakan arah pasar. Pembaca dapat memeriksa hasil hitung dengan menguji harga jatuh tempo di bawah, di antara, dan di atas kedua strike.</p>

<h4>Poin bahasan</h4>
<p>Misalkan lebar spread w=K<sub>2</sub>−K<sub>1</sub>, dengan K<sub>2</sub>&gt;K<sub>1</sub>. Untuk bull call spread dengan debit d, rugi maksimum d, laba maksimum w−d, dan titik impas K<sub>1</sub>+d. Untuk bull put spread dengan kredit q, laba maksimum q, rugi maksimum w−q, dan titik impas K<sub>2</sub>−q. Rumus ini mengasumsikan premi bersih positif, 0&lt;d&lt;w atau 0&lt;q&lt;w, opsi memiliki jatuh tempo sama, dan biaya transaksi serta pajak diabaikan. Jika hasil premi berada di luar rentang tersebut, periksa kembali kuotasi, arah posisi, dan asumsi sebelum menggunakan rumus batas standar.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat K<sub>1</sub>, K<sub>2</sub>, dan premi kedua opsi. 2. Hitung w dan debit atau kredit bersih sesuai jenis spread. 3. Terapkan rumus batas laba-rugi serta titik impas yang sesuai. 4. Uji payoff pada S<sub>T</sub>≤K<sub>1</sub>, K<sub>1</sub>&lt;S<sub>T</sub>&lt;K<sub>2</sub>, dan S<sub>T</sub>≥K<sub>2</sub>. 5. Pastikan hasil uji sama dengan batas yang dihitung.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Bull call spread memiliki K<sub>1</sub>=50, K<sub>2</sub>=58, premi call beli 6 dan premi call jual 2. Debit d=6−2=4 dan lebar w=58−50=8. Rugi maksimum =4; laba maksimum =8−4=4; titik impas =50+4=54. Pemeriksaan: pada S<sub>T</sub>=45, kedua call tidak menghasilkan payoff sehingga laba =−4. Pada S<sub>T</sub>=54, payoff call beli =4 dan call jual =0 sehingga laba =4−4=0. Pada S<sub>T</sub>=60, payoff bersih =8 sehingga laba =8−4=4. <strong>Jawaban:</strong> rugi maksimum 4, laba maksimum 4, dan titik impas 54 per saham. <strong>Latihan inti:</strong> Bull put spread memiliki K<sub>1</sub>=40, K<sub>2</sub>=46, premi put jual 5 dan premi put beli 2. Hitung kredit, laba maksimum, rugi maksimum, dan titik impas; verifikasi hasil pada S<sub>T</sub>=38 dan S<sub>T</sub>=50.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas valuasi opsi sebelum jatuh tempo atau estimasi premi berdasarkan model. Valuasi binomial merupakan cakupan Buku 29, sedangkan model Black-Scholes kontinu dan Greeks rinci merupakan cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Rumus di sini merangkum hasil Subbab A dan B, lalu digunakan untuk membandingkan bull spread dengan long call tunggal pada Subbab E. Rujukan utama: Analisis hasil strategi opsi dan payoff spread: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menggunakan rumus titik impas bull call untuk bull put; verifikasi jenis posisi dan apakah premi bersih merupakan debit atau kredit sebelum memilih rumus. Kesalahan lain ialah tidak menguji harga di luar rentang strike, padahal pengujian tersebut memastikan batas laba dan rugi.</p>

</details>

<details>
<summary><h3>D. Kesetaraan profil laba rugi melalui paritas put-call</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan hubungan payoff antara bull call spread dan bull put spread dengan strike serta jatuh tempo yang sama. Pembaca dapat membedakan kesetaraan payoff pada jatuh tempo dari kesetaraan laba-rugi yang juga memperhitungkan nilai waktu uang.</p>

<h4>Poin bahasan</h4>
<p>Untuk opsi Eropa tanpa dividen dengan strike K dan jatuh tempo T, paritas put-call menyatakan C(K)−P(K)=S<sub>0</sub>−K e<sup>−rT</sup>, dengan r tingkat bebas risiko majemuk kontinu. Mengurangkan hubungan untuk K<sub>1</sub> dan K<sub>2</sub> menghasilkan C(K<sub>1</sub>)−C(K<sub>2</sub>)−[P(K<sub>1</sub>)−P(K<sub>2</sub>)]=(K<sub>2</sub>−K<sub>1</sub>)e<sup>−rT</sup>. Dengan demikian, debit bull call spread dikurangi debit posisi long put K<sub>1</sub>/short put K<sub>2</sub> sama dengan nilai kini lebar spread. Pada saat jatuh tempo, payoff bull call spread selalu sebesar payoff bull put spread ditambah K<sub>2</sub>−K<sub>1</sub>. Setelah biaya pembiayaan premi diperhitungkan sesuai tingkat bebas risiko, profil laba-rugi keduanya dapat berpadanan. Kesetaraan harga ini bergantung pada asumsi opsi Eropa dan tidak memasukkan dividen.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan kedua spread memakai K<sub>1</sub>, K<sub>2</sub>, dan T yang sama. 2. Tuliskan masing-masing payoff bull call dan bull put spread. 3. Periksa selisih payoff pada S<sub>T</sub>≤K<sub>1</sub>, di antara strike, dan S<sub>T</sub>≥K<sub>2</sub>; selisih harus tetap K<sub>2</sub>−K<sub>1</sub>. 4. Untuk membandingkan laba-rugi awal, gunakan paritas put-call dan nilai kini lebar spread, bukan menyamakan premi secara langsung.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil K<sub>1</sub>=90, K<sub>2</sub>=100, T=1 tahun, dan r=5% majemuk kontinu; anggap tidak ada dividen dan opsi Eropa. Lebar spread =10 dan nilai kini lebar =10e<sup>−0,05</sup>≈9,5123. Jika debit bull call spread adalah 3, paritas mengharuskan posisi long put K<sub>1</sub>/short put K<sub>2</sub> memiliki nilai awal bersih 3−9,5123=−6,5123, yaitu kredit 6,5123. Pada S<sub>T</sub>=95, payoff bull call =5 dan payoff bull put =−5; selisihnya 10. Pada S<sub>T</sub>=105, payoff bull call =10 dan payoff bull put =0; selisihnya tetap 10. <strong>Jawaban:</strong> selisih payoff saat jatuh tempo adalah 10 pada kedua harga uji, dan kredit spread put yang konsisten dengan paritas adalah sekitar 6,5123 per saham. <strong>Latihan inti:</strong> Untuk K<sub>1</sub>=40, K<sub>2</sub>=46, T=1, dan r=4% majemuk kontinu tanpa dividen, hitung nilai kini lebar spread serta nilai awal bersih spread put jika debit bull call adalah 2,50. Gunakan e<sup>−0,04</sup>≈0,960789.</p>

<h4>Batas Cakupan</h4>
<p>Dasar paritas put-call merupakan materi Buku 27; bagian ini hanya menerapkannya untuk menghubungkan dua spread. Penyesuaian dividen, opsi Amerika, dan pembahasan valuasi model tidak dikembangkan di sini; valuasi binomial ditangani Buku 29 dan Black-Scholes kontinu beserta Greeks rinci ditangani Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menjelaskan hubungan matematis antara bentuk call pada Subbab A dan bentuk put pada Subbab B. Pemahaman hubungan tersebut membantu memilih struktur spread yang sesuai dengan kebutuhan arus kas dan ketentuan perdagangan. Rujukan utama: Paritas put-call dan hubungan harga opsi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap payoff kedua spread identik pada setiap harga jatuh tempo adalah keliru; periksa bahwa selisihnya sebesar lebar spread, bukan nol. Kesalahan lain adalah mengabaikan nilai waktu uang saat menyamakan premi awal; verifikasi melalui nilai kini lebar spread dan asumsi paritas yang digunakan.</p>

</details>

<details>
<summary><h3>E. Contoh perbandingan bull spread versus long call tunggal</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan bull call spread dengan long call tunggal menggunakan strike, premi, dan harga jatuh tempo yang dinyatakan. Pembaca dapat mengukur pertukaran antara biaya awal, batas laba, dan hasil pada beberapa skenario harga.</p>

<h4>Poin bahasan</h4>
<p>Long call tunggal ber-strike K dan premi c memiliki laba-rugi saat jatuh tempo max(S<sub>T</sub>−K,0)−c, dengan rugi maksimum c dan titik impas K+c. Bull call spread membeli call K<sub>1</sub> dan menjual call K<sub>2</sub>&gt;K<sub>1</sub>; premi call yang dijual mengurangi biaya awal, tetapi membatasi payoff di atas K<sub>2</sub>. Perbandingan yang adil memakai tanggal jatuh tempo dan jumlah saham kontrak yang sama serta menghitung biaya bersih kedua posisi. Semua hitungan berikut dinyatakan per saham dan mengabaikan biaya transaksi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat strike dan premi call tunggal serta kedua call dalam spread. 2. Hitung biaya awal bersih masing-masing strategi. 3. Untuk setiap harga jatuh tempo, hitung payoff sebelum mengurangkan premi. 4. Bandingkan laba-rugi dan identifikasi harga saat spread membatasi kenaikan dibandingkan long call.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan jatuh tempo sama, call K=100 berpremi 8 dibeli sebagai long call tunggal. Alternatifnya, beli call K<sub>1</sub>=100 berpremi 8 dan jual call K<sub>2</sub>=110 berpremi 3; debit spread =8−3=5. Jika S<sub>T</sub>=104, long call menghasilkan payoff 4 dan laba 4−8=−4; spread menghasilkan payoff 4 dan laba 4−5=−1. Jika S<sub>T</sub>=115, long call menghasilkan payoff 15 dan laba 15−8=7; spread menghasilkan payoff (115−100)−(115−110)=10 dan laba 10−5=5. Rugi maksimum long call adalah 8, sedangkan rugi maksimum spread adalah 5; laba spread dibatasi sebesar (110−100)−5=5. <strong>Jawaban:</strong> pada S<sub>T</sub>=104 spread rugi 1 dibandingkan rugi 4 pada long call; pada S<sub>T</sub>=115 spread laba 5 dibandingkan laba 7 pada long call. Spread membutuhkan biaya awal lebih rendah, tetapi membatasi laba maksimum. <strong>Latihan inti:</strong> Long call K=60 berpremi 7 dibandingkan dengan bull call spread yang membeli K<sub>1</sub>=60 berpremi 7 dan menjual K<sub>2</sub>=68 berpremi 3. Hitung laba-rugi kedua strategi pada S<sub>T</sub>=65 dan S<sub>T</sub>=75, serta rugi dan laba maksimum spread.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menilai strategi berdasarkan volatilitas tersirat atau Greeks, dan tidak memberikan rekomendasi transaksi. Greeks rinci serta rumus Black-Scholes kontinu merupakan cakupan Buku 30; pengukuran risiko portofolio ditangani Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Perbandingan ini menggunakan hasil Subbab A dan C untuk menjelaskan pengaruh call yang dijual pada strike tinggi. Kerangka yang sama dapat diterapkan pada spread lain, tetapi struktur strategi tersebut dibahas pada bab-bab terkait. Rujukan utama: Payoff dan perbandingan strategi opsi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah membandingkan payoff tanpa mengurangi premi awal; hitung laba-rugi bersih pada kedua strategi dengan cara yang sama. Kesalahan lain adalah menganggap spread selalu lebih menguntungkan karena biaya awalnya lebih rendah; periksa skenario kenaikan harga jauh di atas strike tertinggi untuk melihat batas labanya.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Bear spread menggunakan call dan put</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas bear spread dengan call maupun put sebagai strategi untuk mengambil posisi atas penurunan harga yang dibatasi risiko dan potensi hasilnya. Pembahasan berfokus pada payoff saat jatuh tempo, bukan valuasi sebelum jatuh tempo; landasan ini mengantar pembaca pada strategi spread lain dalam bab-bab berikutnya.</p>

<details>
<summary><h3>A. Bear put spread untuk ekspektasi penurunan moderat</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun bear put spread dengan membeli put ber-strike lebih tinggi dan menjual put ber-strike lebih rendah. Pembaca dapat menghitung debit awal, payoff jatuh tempo, serta batas laba dan rugi strategi.</p>

<h4>Poin bahasan</h4>
<p>Misalkan harga aset saat jatuh tempo adalah S_T, dengan K_1 &gt; K_2. Bear put spread terdiri atas posisi long satu put pada K_1 dan short satu put pada K_2 dengan tanggal jatuh tempo yang sama. Jika premi masing-masing adalah p_1 dan p_2, debit bersih D = p_1 − p_2, yang diasumsikan positif. Payoff saat jatuh tempo ialah max(K_1 − S_T, 0) − max(K_2 − S_T, 0), sedangkan laba/rugi bersih = payoff − D. Untuk 0 &lt; D &lt; K_1 − K_2, laba maksimum = (K_1 − K_2) − D, rugi maksimum = D, dan titik impas = K_1 − D. Rumus ini mengabaikan biaya transaksi, pajak, dan bunga atas arus kas.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan dua strike dengan K_1 &gt; K_2 dan tanggal jatuh tempo yang sama. 2. Beli put K_1 dan jual put K_2; catat kedua premi. 3. Hitung debit D = p_1 − p_2. 4. Hitung batas laba, batas rugi, dan titik impas memakai rumus di atas. 5. Uji hasil untuk harga jatuh tempo di bawah K_2, di antara kedua strike, dan di atas K_1.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli put K_1 = 105 dengan premi 8 dan jual put K_2 = 95 dengan premi 3. Debit bersih = 8 − 3 = 5. Lebar spread = 105 − 95 = 10; laba maksimum = 10 − 5 = 5; rugi maksimum = 5; titik impas = 105 − 5 = 100. Jika S_T = 92, payoff = (105 − 92) − (95 − 92) = 13 − 3 = 10, sehingga laba bersih = 10 − 5 = 5. <strong>Jawaban:</strong> debit 5 per unit, laba maksimum 5 per unit, rugi maksimum 5 per unit, titik impas 100, dan laba pada S_T = 92 sebesar 5 per unit. <strong>Latihan inti:</strong> Beli put K_1 = 80 dengan premi 6 dan jual put K_2 = 70 dengan premi 2. Hitung debit, laba maksimum, rugi maksimum, titik impas, dan laba/rugi jika S_T = 75.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak mengulang payoff dasar opsi secara umum atau paritas put-call; materi tersebut berada di Buku 27. Valuasi binomial berada di Buku 29, sedangkan rumus Black–Scholes kontinu dan Greeks rinci berada di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan payoff put untuk pandangan bearish dengan risiko yang dibatasi debit. Subbab B membandingkannya dengan bear call spread, sedangkan subbab C merangkum batas hasil dan titik impas kedua bentuk. Rujukan utama: Konvensi kontrak opsi dan konstruksi spread dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut premi put yang dibeli sebagai rugi maksimum tanpa mengurangkan premi put yang dijual; verifikasi debit bersih dengan p_1 − p_2. Kesalahan lain ialah membalik strike; bear put spread yang dibahas di sini mensyaratkan K_1 &gt; K_2.</p>

</details>

<details>
<summary><h3>B. Bear call spread sebagai strategi kredit terbatas risiko</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membentuk bear call spread dengan menjual call ber-strike lebih rendah dan membeli call ber-strike lebih tinggi. Pembaca dapat menentukan kredit awal, batas laba dan rugi, serta titik impasnya.</p>

<h4>Poin bahasan</h4>
<p>Misalkan K_1 &lt; K_2, dengan tanggal jatuh tempo yang sama. Bear call spread terdiri atas posisi short satu call K_1 dan long satu call K_2. Jika premi call masing-masing c_1 dan c_2, kredit bersih C = c_1 − c_2, yang diasumsikan positif. Payoff jatuh tempo = −max(S_T − K_1, 0) + max(S_T − K_2, 0), dan laba/rugi bersih = payoff + C. Untuk 0 &lt; C &lt; K_2 − K_1, laba maksimum = C, rugi maksimum = (K_2 − K_1) − C, dan titik impas = K_1 + C. Posisi short call membatasi laba pada kredit, sementara call long membatasi kerugian saat harga naik melewati K_2.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan K_1 &lt; K_2 dan tanggal jatuh tempo yang sama. 2. Jual call K_1 dan beli call K_2. 3. Hitung kredit C = c_1 − c_2. 4. Hitung lebar spread K_2 − K_1, laba maksimum, rugi maksimum, dan titik impas. 5. Periksa payoff pada S_T ≤ K_1, K_1 &lt; S_T &lt; K_2, dan S_T ≥ K_2.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jual call K_1 = 100 dengan premi 7 dan beli call K_2 = 110 dengan premi 3. Kredit bersih = 7 − 3 = 4. Lebar spread = 10; laba maksimum = 4; rugi maksimum = 10 − 4 = 6; titik impas = 100 + 4 = 104. Jika S_T = 108, payoff = −(108 − 100) + 0 = −8, sehingga laba/rugi bersih = −8 + 4 = −4. <strong>Jawaban:</strong> kredit 4 per unit, laba maksimum 4 per unit, rugi maksimum 6 per unit, titik impas 104, dan rugi pada S_T = 108 sebesar 4 per unit. <strong>Latihan inti:</strong> Jual call K_1 = 50 dengan premi 5 dan beli call K_2 = 60 dengan premi 2. Hitung kredit, laba maksimum, rugi maksimum, titik impas, dan laba/rugi jika S_T = 63.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan tidak mencakup penetapan margin broker, risiko penugasan sebelum jatuh tempo, atau model valuasi opsi. Valuasi binomial dibahas di Buku 29 dan Black–Scholes kontinu serta Greeks rinci di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memperkenalkan bentuk kredit dari bear spread sebagai pasangan konseptual bear put spread pada subbab A. Subbab C membandingkan hasil keduanya melalui rumus laba/rugi dan titik impas. Rujukan utama: Konstruksi spread opsi dan konsekuensi posisi short dijelaskan dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap kredit awal sebagai laba pasti meskipun harga dapat melewati titik impas; uji laba/rugi pada S_T di atas K_1. Kesalahan lain ialah membeli call pada strike rendah dan menjual pada strike tinggi, yang bukan konstruksi bear call spread ini.</p>

</details>

<details>
<summary><h3>C. Menentukan laba maksimum, rugi maksimum, dan titik impas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan debit bear put spread dari kredit bear call spread, lalu menghitung tiga ukuran hasil utama untuk keduanya. Pembaca dapat memeriksa hasil dengan payoff pada wilayah harga jatuh tempo yang relevan.</p>

<h4>Poin bahasan</h4>
<p>Untuk bear put spread dengan K_1 &gt; K_2 dan debit D, laba maksimum = (K_1 − K_2) − D, rugi maksimum = D, dan titik impas = K_1 − D. Untuk bear call spread dengan K_1 &lt; K_2 dan kredit C, laba maksimum = C, rugi maksimum = (K_2 − K_1) − C, dan titik impas = K_1 + C. Pada kedua strategi, rumus batas tersebut mengandaikan premi bersih yang positif dan lebih kecil daripada lebar spread. Semua hasil dinyatakan per unit aset; untuk kontrak dengan pengali m, kalikan hasil per unit dengan m.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi jenis spread, urutan strike, dan arah transaksi tiap opsi. 2. Hitung debit atau kredit bersih dari premi. 3. Hitung lebar spread sebagai selisih positif antara strike. 4. Terapkan rumus yang sesuai untuk batas laba, batas rugi, dan titik impas. 5. Konfirmasi bahwa payoff pada wilayah harga ekstrem menghasilkan batas yang sama.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk bear put spread, beli put K_1 = 60 seharga 9 dan jual put K_2 = 50 seharga 4. D = 9 − 4 = 5 dan lebar = 10; laba maksimum = 10 − 5 = 5, rugi maksimum = 5, titik impas = 60 − 5 = 55. Untuk bear call spread, jual call K_1 = 60 seharga 8 dan beli call K_2 = 70 seharga 3. C = 8 − 3 = 5 dan lebar = 10; laba maksimum = 5, rugi maksimum = 10 − 5 = 5, titik impas = 60 + 5 = 65. <strong>Jawaban:</strong> Bear put: laba maksimum 5, rugi maksimum 5, titik impas 55. Bear call: laba maksimum 5, rugi maksimum 5, titik impas 65. <strong>Latihan inti:</strong> Bear put: beli put K_1 = 45 seharga 6 dan jual put K_2 = 40 seharga 2. Bear call: jual call K_1 = 45 seharga 5 dan beli call K_2 = 50 seharga 2. Hitung laba maksimum, rugi maksimum, dan titik impas masing-masing spread.</p>

<h4>Batas Cakupan</h4>
<p>Ukuran ini adalah hasil saat jatuh tempo sebelum biaya transaksi, pajak, bunga, dan dampak eksekusi. Pengukuran risiko portofolio secara agregat berada di Buku 21; valuasi sebelum jatuh tempo bukan fokus bab ini.</p>

<h4>Keterkaitan</h4>
<p>Rumus subbab ini merangkum bear put pada subbab A dan bear call pada subbab B. Subbab D membahas bagaimana perubahan lebar strike memengaruhi skala hasil dan modal berisiko. Rujukan utama: Definisi posisi opsi dan perhitungan hasil spread mengikuti pembahasan instrumen derivatif dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai titik impas bear put K_1 + D atau bear call K_1 − C; tanda dapat diperiksa dari arah keuntungan saat harga turun. Kesalahan lain ialah mengalikan hasil per unit dengan jumlah kontrak tanpa memperhitungkan pengali kontrak.</p>

</details>

<details>
<summary><h3>D. Pengaruh lebar selisih strike terhadap leverage strategi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan pengaruh lebar spread terhadap batas payoff dan modal yang berisiko tanpa menganggap lebar strike sendirian menentukan keuntungan. Pembaca dapat membandingkan rasio potensi laba terhadap debit pada dua bear put spread dengan angka premi tertentu.</p>

<h4>Poin bahasan</h4>
<p>Lebar spread adalah W = |K_2 − K_1|. Pada bear put, dengan debit D, laba maksimum = W − D dan rugi maksimum = D; pada bear call, dengan kredit C, laba maksimum = C dan rugi maksimum = W − C. Memperbesar W dapat memperbesar rentang payoff, tetapi premi bersih juga berubah sehingga laba, rugi, dan rasio hasil terhadap modal tidak dapat disimpulkan dari W saja. Sebagai ukuran sederhana yang dapat dibandingkan, rasio laba maksimum terhadap debit untuk bear put ialah (W − D)/D, dengan D &gt; 0; rasio ini bukan ukuran risiko portofolio menyeluruh.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat strike, premi, dan jenis spread untuk tiap alternatif. 2. Hitung W serta debit atau kredit bersih. 3. Hitung laba maksimum dan rugi maksimum masing-masing. 4. Untuk bear put, hitung rasio (W − D)/D jika D &gt; 0. 5. Bandingkan rasio dan nominal risiko, bukan lebar strike secara terpisah.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Alternatif pertama ialah bear put spread dengan long put K_1 = 105 seharga 8 dan short put K_2 = 100 seharga 5. W = 5, D = 8 − 5 = 3, laba maksimum = 5 − 3 = 2, rugi maksimum = 3, dan rasio laba maksimum terhadap debit = 2/3 ≈ 66,67%. Alternatif kedua memakai long put K_1 = 105 seharga 8 dan short put K_2 = 95 seharga 3. W = 10, D = 8 − 3 = 5, laba maksimum = 10 − 5 = 5, rugi maksimum = 5, dan rasio = 5/5 = 100%. Spread kedua memiliki potensi laba nominal lebih besar, tetapi debit dan rugi maksimumnya juga lebih besar. <strong>Jawaban:</strong> Rasio laba maksimum terhadap debit masing-masing sekitar 66,67% dan 100%; spread yang lebih lebar pada data ini menawarkan laba maksimum lebih besar dengan risiko debit lebih besar, bukan leverage yang otomatis lebih baik. <strong>Latihan inti:</strong> Bandingkan spread long put K_1 = 80 seharga 7 dengan short put K_2 = 75 seharga 4, terhadap spread dengan long put yang sama dan short put K_2 = 70 seharga 2. Hitung lebar, debit, laba maksimum, rugi maksimum, dan rasio laba maksimum terhadap debit keduanya.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan rasio di sini bukan rekomendasi investasi dan tidak mengukur seluruh risiko portofolio. Pengukuran risiko portofolio merupakan cakupan Buku 21; sensitivitas harga dan Greeks rinci merupakan cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan rumus batas hasil pada subbab C untuk menilai efek perubahan strike. Subbab E memeriksa kedua konstruksi bear spread melalui tabel hasil pada beberapa harga jatuh tempo. Rujukan utama: Karakteristik spread dan hubungan premi dengan payoff dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan bahwa spread lebih lebar selalu memberi rasio hasil lebih tinggi; hitung ulang premi bersih dan batas hasil untuk setiap spread. Kesalahan lain ialah menyebut rasio laba maksimum terhadap debit sebagai probabilitas laba; rasio tersebut hanya membandingkan nominal hasil dan debit.</p>

</details>

<details>
<summary><h3>E. Verifikasi numerik kedua bentuk bear spread</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi laba/rugi bear put dan bear call spread pada harga jatuh tempo di bawah, di antara, dan di atas strike. Pembaca dapat mencocokkan nilai hasil per wilayah dengan batas laba, batas rugi, dan titik impas yang telah dihitung.</p>

<h4>Poin bahasan</h4>
<p>Untuk bear put spread long K_1 = 105 dan short K_2 = 95 dengan debit 5, laba/rugi bersih pada S_T ≤ 95 ialah 10 − 5 = 5; pada 95 &lt; S_T &lt; 105 ialah (105 − S_T) − 5; dan pada S_T ≥ 105 ialah −5. Untuk bear call spread short K_1 = 100 dan long K_2 = 110 dengan kredit 4, laba/rugi bersih pada S_T ≤ 100 ialah 4; pada 100 &lt; S_T &lt; 110 ialah 4 − (S_T − 100); dan pada S_T ≥ 110 ialah 4 − 10 = −6. Asumsi: satu unit setiap opsi, jatuh tempo sama, tanpa biaya atau penyesuaian kontrak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih harga jatuh tempo di tiap wilayah strike. 2. Hitung payoff setiap opsi dengan max(K − S_T, 0) untuk put dan max(S_T − K, 0) untuk call. 3. Beri tanda positif pada posisi long dan negatif pada posisi short. 4. Jumlahkan payoff lalu tambahkan atau kurangi premi bersih sesuai debit/kredit. 5. Cocokkan hasil ekstrem dengan batas laba dan rugi yang dihitung sebelumnya.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Verifikasi bear put K_1 = 105, K_2 = 95, debit 5: pada S_T = 90, payoff = (105 − 90) − (95 − 90) = 15 − 5 = 10, laba bersih = 10 − 5 = 5; pada S_T = 100, payoff = 105 − 100 = 5, laba bersih = 0; pada S_T = 110, payoff = 0, laba bersih = −5. Verifikasi bear call K_1 = 100, K_2 = 110, kredit 4: pada S_T = 90, payoff = 0, laba bersih = 4; pada S_T = 105, payoff = −5, laba bersih = −1; pada S_T = 120, payoff = −20 + 10 = −10, laba bersih = −10 + 4 = −6. <strong>Jawaban:</strong> Hasil bear put pada S_T = 90, 100, 110 berturut-turut adalah 5, 0, dan −5; hasil bear call pada S_T = 90, 105, 120 berturut-turut adalah 4, −1, dan −6. Hasil tersebut konsisten dengan laba maksimum, titik impas, dan rugi maksimum masing-masing spread. <strong>Latihan inti:</strong> Untuk bear put K_1 = 80, K_2 = 70, debit 4, hitung laba/rugi pada S_T = 65, 76, dan 85. Untuk bear call K_1 = 80, K_2 = 90, kredit 3, hitung laba/rugi pada S_T = 75, 86, dan 95.</p>

<h4>Batas Cakupan</h4>
<p>Verifikasi ini menghitung hasil pada jatuh tempo, bukan harga pasar spread sebelum jatuh tempo. Valuasi binomial dibahas di Buku 29; model Black–Scholes kontinu dan Greeks rinci dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi pemeriksaan numerik atas rumus pada subbab A, B, dan C, serta menunjukkan mengapa lebar spread pada subbab D harus dinilai bersama premi. Langkah berikutnya adalah menerapkan pengendalian risiko pada portofolio dalam cakupan yang sesuai. Rujukan utama: Perhitungan payoff dan posisi gabungan opsi merujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menjumlahkan nilai intrinsik tanpa memperhitungkan tanda posisi short; tulis payoff long dan short secara terpisah sebelum menjumlahkan. Kesalahan lain ialah lupa memasukkan debit sebagai biaya atau kredit sebagai penerimaan awal dalam laba/rugi bersih.</p>

</details>
</details>

<details>
<summary><h2>Bab 7: Box spread dan evaluasi bebas arbitrase</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas box spread sebagai kombinasi empat opsi berstrike berbeda yang payoff jatuh temponya tetap, serta cara menilai harga dan potensi salah harganya dengan memperhitungkan biaya transaksi. Fokusnya adalah strategi dan evaluasi bebas arbitrase; valuasi binomial dibahas di Buku 29, sedangkan bab berikutnya dapat meneruskan pembahasan strategi opsi lain.</p>

<details>
<summary><h3>A. Kombinasi bull call spread dan bear put spread</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun box spread dari empat opsi Eropa dengan tanggal jatuh tempo yang sama dan dua strike, lalu menghitung debit awalnya dari premi setiap kaki.</p>

<h4>Poin bahasan</h4>
<p>Misalkan K1 &lt; K2. Box spread panjang terdiri atas bull call spread—beli call K1 dan jual call K2—serta bear put spread—beli put K2 dan jual put K1. Keempat opsi memiliki jatuh tempo T dan aset acuan yang sama. Debit bersih awalnya adalah C(K1) − C(K2) + P(K2) − P(K1). Posisi ini menggabungkan dua spread berarah berlawanan; payoff akhirnya dibahas pada subbab B. Kesamaan jenis opsi, aset acuan, strike, dan jatuh tempo diperlukan agar kedua komponen membentuk payoff konstan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan K1 &lt; K2 dan pastikan seluruh opsi memiliki aset acuan serta jatuh tempo yang sama. 2. Beli call K1 dan jual call K2. 3. Beli put K2 dan jual put K1. 4. Jumlahkan premi yang dibayar dan kurangi premi yang diterima untuk memperoleh debit bersih.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk K1 = 90 dan K2 = 100, premi call 90 = 8, call 100 = 3, put 100 = 7, dan put 90 = 2 (semua dalam satuan uang per saham). Debit bull call spread = 8 − 3 = 5. Debit bear put spread = 7 − 2 = 5. Debit box = 5 + 5 = 10 per saham, atau 1.000 untuk satu kontrak 100 saham, sebelum biaya transaksi. <strong>Jawaban:</strong> Posisi terdiri atas beli call 90, jual call 100, beli put 100, dan jual put 90; debit bersihnya 10 per saham. <strong>Latihan inti:</strong> Dengan premi call K1 = 12, call K2 = 5, put K2 = 9, dan put K1 = 3, hitung debit box per saham untuk K1 = 50 dan K2 = 60.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak mengulang definisi umum payoff opsi tunggal atau paritas put-call; materi tersebut menjadi cakupan Buku 27. Valuasi binomial merupakan cakupan Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan susunan empat kaki yang diperlukan untuk membuktikan payoff tetap pada subbab B. Debit bersih yang dihitung di sini menjadi masukan evaluasi nilai sekarang pada subbab C. Rujukan utama: Konvensi kombinasi opsi dan strategi spread: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menjual put K2 dan membeli put K1, sehingga komponen put tidak lagi merupakan bear put spread. Verifikasi setiap kaki dengan mencatat jenis opsi, strike, dan arah transaksi sebelum menjumlahkan premi.</p>

</details>

<details>
<summary><h3>B. Payoff konstan K2 - K1 pada setiap harga jatuh tempo</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung payoff box pada harga jatuh tempo di bawah K1, di antara kedua strike, dan di atas K2, serta menunjukkan bahwa hasilnya selalu K2 − K1.</p>

<h4>Poin bahasan</h4>
<p>Untuk box panjang dengan K1 &lt; K2, payoff jatuh tempo adalah max(S<sub>T</sub> − K1, 0) − max(S<sub>T</sub> − K2, 0) + max(K2 − S<sub>T</sub>, 0) − max(K1 − S<sub>T</sub>, 0). Jika S<sub>T</sub> ≤ K1, bagian put menghasilkan (K2 − S<sub>T</sub>) − (K1 − S<sub>T</sub>) = K2 − K1. Jika K1 &lt; S<sub>T</sub> &lt; K2, call K1 dan put K2 masing-masing menghasilkan S<sub>T</sub> − K1 dan K2 − S<sub>T</sub>; jumlahnya K2 − K1. Jika S<sub>T</sub> ≥ K2, selisih payoff call menghasilkan K2 − K1. Ini adalah payoff bruto saat jatuh tempo, bukan laba bersih; laba bersih juga bergantung pada debit awal dan biaya.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat K1, K2, dan S<sub>T</sub>. 2. Tentukan wilayah harga: S<sub>T</sub> ≤ K1, K1 &lt; S<sub>T</sub> &lt; K2, atau S<sub>T</sub> ≥ K2. 3. Hitung payoff empat kaki dengan tanda beli positif dan jual negatif. 4. Bandingkan jumlahnya dengan K2 − K1.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil K1 = 90 dan K2 = 100, sehingga payoff yang diharapkan adalah 100 − 90 = 10 per saham. Pada S<sub>T</sub> = 80, payoff call = 0 dan payoff neto put = (100 − 80) − (90 − 80) = 20 − 10 = 10. Pada S<sub>T</sub> = 95, payoff call neto = 5 − 0 = 5 dan payoff put neto = 5 − 0 = 5; jumlahnya 10. Pada S<sub>T</sub> = 110, payoff call neto = 20 − 10 = 10 dan payoff put = 0. <strong>Jawaban:</strong> Payoff box adalah 10 per saham pada ketiga harga jatuh tempo tersebut. <strong>Latihan inti:</strong> Untuk K1 = 40 dan K2 = 55, hitung payoff box saat S<sub>T</sub> masing-masing 35, 48, dan 60.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas payoff strategi opsi lain secara terperinci. Uraian dasar payoff opsi tunggal dan paritas put-call merupakan cakupan Buku 27.</p>

<h4>Keterkaitan</h4>
<p>Payoff konstan yang dibuktikan di sini menjadi arus kas jatuh tempo yang didiskontokan pada subbab C. Perbandingan payoff dengan debit awal juga menjadi dasar identifikasi salah harga pada subbab D. Rujukan utama: Payoff kombinasi opsi dan spread: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menyamakan payoff tetap dengan laba tetap tanpa memperhitungkan harga pembelian box. Verifikasi dengan mengurangkan debit awal dan biaya dari payoff saat jatuh tempo, bukan dari K2 − K1 saja.</p>

</details>

<details>
<summary><h3>C. Valuasi nilai sekarang box spread tanpa arbitrase</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung nilai wajar teoretis box panjang dengan mendiskontokan payoff tetap menggunakan tingkat bunga dan jangka waktu yang dinyatakan secara eksplisit.</p>

<h4>Poin bahasan</h4>
<p>Karena box panjang membayar K2 − K1 pada T, nilai sekarang tanpa arbitrase sama dengan nilai kini arus kas tersebut. Dengan tingkat bunga efektif tahunan r dan T dalam tahun, rumusnya PV = (K2 − K1)/(1 + r)<sup>T</sup>. Jika tingkat bunga kontinu digunakan, bentuknya PV = (K2 − K1)e<sup>−rT</sup>; kedua konvensi tidak boleh dicampur. Rumus ini mengasumsikan tingkat bunga yang relevan diketahui, tidak ada gagal bayar, serta tidak ada pajak atau biaya transaksi. Harga pasar yang dibandingkan harus memakai satuan dan ketentuan kontrak yang sepadan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung payoff tetap D = K2 − K1. 2. Nyatakan r sebagai tingkat efektif tahunan dan T dalam tahun, atau pilih konvensi kontinu secara konsisten. 3. Hitung PV dengan konvensi tersebut. 4. Bandingkan debit pasar box dengan PV sebelum mempertimbangkan biaya transaksi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk K1 = 80, K2 = 100, r = 4% efektif per tahun, dan T = 2 tahun, payoff jatuh tempo D = 100 − 80 = 20. Faktor diskonto = 1/(1,04)<sup>2</sup> = 1/1,0816. Maka PV = 20/1,0816 ≈ 18,4911 per saham. <strong>Jawaban:</strong> Nilai sekarang teoretis box adalah sekitar 18,4911 per saham. <strong>Latihan inti:</strong> Hitung nilai sekarang box dengan K1 = 45, K2 = 60, r = 5% efektif per tahun, dan T = 1 tahun.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penurunan paritas put-call, yang termasuk Buku 27, ataupun valuasi binomial, yang termasuk Buku 29. Rumus Black-Scholes kontinu dan pembahasan Greeks rinci menjadi cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Nilai sekarang hasil perhitungan menjadi tolok ukur pada subbab D untuk menilai apakah box terlalu murah atau mahal. Subbab E kemudian menyesuaikan evaluasi tersebut dengan biaya transaksi. Rujukan utama: Hubungan nilai waktu uang dan diskonto: [S3], [S4]. Penerapan bebas arbitrase pada derivatif: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah menggunakan T dalam bulan langsung sebagai pangkat tahunan, atau mencampur tingkat bunga kontinu dengan rumus bunga efektif. Periksa satuan T dan metode penggandaan bunga sebelum membandingkan hasil.</p>

</details>

<details>
<summary><h3>D. Mengidentifikasi peluang arbitrase akibat salah harga premi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan debit box pasar dengan nilai sekarang teoretis dan menentukan arah transaksi yang secara teoretis menghasilkan selisih tanpa risiko pada saat jatuh tempo.</p>

<h4>Poin bahasan</h4>
<p>Misalkan B adalah debit bersih pasar untuk box panjang dan PV = (K2 − K1)/(1 + r)<sup>T</sup> adalah nilai kini payoff-nya, dengan r efektif tahunan. Jika B &lt; PV, box panjang secara teoretis murah: beli box dan pinjam sejumlah B untuk membiayai pembelian; nilai payoff pada T melebihi pembayaran pinjaman. Jika B &gt; PV, jual box dan investasikan hasil penjualan; investasi dapat tumbuh menjadi payoff yang harus dibayarkan kepada pemegang box, dengan selisih sebagai keuntungan teoretis. Kesimpulan ini mengandaikan transaksi dapat dilakukan pada harga tersebut, tidak ada kendala short selling, dan belum memperhitungkan biaya transaksi, pajak, maupun risiko pelaksanaan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung PV payoff box. 2. Tentukan debit atau kredit bersih pasar B dari seluruh premi. 3. Jika B &lt; PV, evaluasi beli box; jika B &gt; PV, evaluasi jual box. 4. Hitung selisih setelah mendiskontokan atau mengakumulasikan nilai pada tanggal yang sama. 5. Periksa kelayakan transaksi dan biaya sebelum menyebut peluang itu dapat dieksekusi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Box dengan K1 = 90, K2 = 110, r = 5% efektif per tahun, dan T = 1 tahun memiliki PV = 20/1,05 ≈ 19,0476. Jika debit pasar B = 18, beli box seharga 18 dan pinjam 18 pada tingkat tersebut. Pembayaran pinjaman saat jatuh tempo = 18 × 1,05 = 18,90; box membayar 20. Selisih teoretis saat jatuh tempo = 20 − 18,90 = 1,10 per saham, sebelum biaya dan kendala transaksi. <strong>Jawaban:</strong> Box pasar lebih murah daripada nilai kini teoretis sekitar 1,0476 per saham; selisih akumulasinya 1,10 per saham pada T. <strong>Latihan inti:</strong> Untuk payoff box 30, r = 4% efektif per tahun, T = 1 tahun, dan debit pasar 29, tentukan apakah box lebih murah atau lebih mahal daripada nilai kini teoretis.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak menjamin bahwa arbitrase dapat dilaksanakan dalam praktik; kendala pinjam-meminjam, short selling, likuiditas, dan pelaksanaan berada di luar perhitungan ideal. Pengukuran risiko portofolio merupakan cakupan Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Subbab C menyediakan nilai pembanding, sedangkan subbab ini mengubah selisih harga menjadi arah transaksi teoretis. Subbab E menilai apakah selisih itu tetap menguntungkan setelah biaya. Rujukan utama: Penilaian derivatif dan argumen bebas arbitrase: [S1], [S2]. Diskonto dan akumulasi nilai uang: [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut setiap selisih harga sebagai arbitrase yang dapat direalisasikan. Verifikasi debit bersih dari keempat kaki, bandingkan arus kas pada tanggal yang sama, lalu uji biaya dan kemungkinan eksekusi.</p>

</details>

<details>
<summary><h3>E. Pengaruh biaya transaksi terhadap keuntungan teoritis</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memasukkan biaya transaksi per kaki dan menentukan apakah selisih teoretis box masih positif setelah seluruh biaya yang dinyatakan diperhitungkan.</p>

<h4>Poin bahasan</h4>
<p>Misalkan box panjang memerlukan pembelian dua opsi dan penjualan dua opsi, dengan biaya transaksi c per kaki per saham. Biaya awal totalnya 4c, sehingga biaya efektif box panjang menjadi B + 4c apabila B adalah debit premi sebelum biaya. Untuk box yang dibeli, selisih nilai kini setelah biaya adalah PV − B − 4c. Pada T, selisihnya menjadi (K2 − K1) − (B + 4c)(1 + r)<sup>T</sup>, dengan r efektif tahunan. Jika selisih setelah biaya tidak positif, peluang beli box yang tampak dari harga premi saja tidak bertahan. Biaya jual atau biaya lain dapat berbeda, sehingga harus dimasukkan sesuai tarif transaksi aktual.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung debit premi B sebelum biaya. 2. Identifikasi jumlah kaki dan biaya per kaki. 3. Tambahkan biaya ke arus kas awal sesuai arah transaksi. 4. Bandingkan biaya efektif dengan PV payoff. 5. Catat apakah selisih masih positif setelah seluruh biaya yang diketahui.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk box dengan K1 = 90, K2 = 110, r = 5% efektif per tahun, T = 1 tahun, debit premi B = 18, dan biaya c = 0,30 per kaki, biaya total = 4 × 0,30 = 1,20. Debit efektif = 18 + 1,20 = 19,20. Nilai kini payoff = 20/1,05 ≈ 19,0476. Selisih nilai kini setelah biaya = 19,0476 − 19,20 = −0,1524 per saham. <strong>Jawaban:</strong> Peluang beli box tidak menguntungkan setelah biaya tersebut; biaya transaksi menghapus keunggulan harga awal. <strong>Latihan inti:</strong> Box berpayoff 15 memiliki nilai kini 14,40 dan debit premi 13,90. Jika biaya masing-masing kaki 0,10 untuk empat kaki, hitung selisih nilai kini setelah biaya dan tentukan apakah masih positif.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan ini hanya memasukkan biaya transaksi sederhana per kaki. Pajak, spread bid-ask yang berubah, biaya pendanaan yang berbeda, dan risiko pelaksanaan tidak dimodelkan secara terperinci.</p>

<h4>Keterkaitan</h4>
<p>Subbab D mengidentifikasi selisih teoretis sebelum biaya; subbab ini menguji ketahanannya setelah biaya. Kerangka evaluasi yang sama dapat diterapkan pada contoh lengkap di subbab F. Rujukan utama: Strategi opsi dan evaluasi derivatif: [S1], [S2]. Prinsip nilai waktu uang untuk menyetarakan arus kas: [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah menghitung biaya hanya untuk dua kaki spread atau mengurangkan biaya yang sama dua kali. Verifikasi bahwa box memiliki empat kaki dan bahwa setiap biaya dihitung satu kali sesuai tarif yang diberikan.</p>

</details>

<details>
<summary><h3>F. Contoh perhitungan lengkap box spread dua strike</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung debit box dari empat premi, menentukan payoff jatuh tempo, membandingkan harga dengan nilai kini tanpa arbitrase, dan menguji hasil setelah biaya transaksi.</p>

<h4>Poin bahasan</h4>
<p>Untuk K1 &lt; K2, debit box panjang adalah B = C(K1) − C(K2) + P(K2) − P(K1), dengan semua premi dinyatakan pada satu basis kontrak. Payoff bruto saat jatuh tempo ialah D = K2 − K1. Dengan r efektif tahunan dan T dalam tahun, nilai kini pembandingnya PV = D/(1 + r)<sup>T</sup>. Selisih PV − B menunjukkan perbedaan teoretis sebelum biaya bagi pembeli box. Untuk kontrak dengan pengali m, seluruh premi dan payoff per saham harus dikalikan m secara konsisten.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Susun empat kaki dan catat premi setiap opsi. 2. Hitung debit bersih B. 3. Hitung D = K2 − K1. 4. Diskontokan D untuk memperoleh PV. 5. Bandingkan B dengan PV. 6. Hitung dampak biaya transaksi secara terpisah dan nyatakan hasil per saham atau per kontrak secara konsisten.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil K1 = 90, K2 = 110, T = 1 tahun, dan r = 5% efektif. Premi per saham: call 90 = 14, call 110 = 5, put 110 = 14, dan put 90 = 5. Debit bull call spread = 14 − 5 = 9; debit bear put spread = 14 − 5 = 9; maka B = 18. Payoff box D = 110 − 90 = 20. Nilai kini teoretis PV = 20/1,05 ≈ 19,0476, sehingga selisih sebelum biaya untuk pembeli = 19,0476 − 18 = 1,0476 per saham. Jika biaya transaksi adalah 0,20 per kaki, biaya total = 4 × 0,20 = 0,80; debit efektif = 18,80 dan selisih setelah biaya = 19,0476 − 18,80 = 0,2476 per saham. Pada jatuh tempo, payoff bruto tetap 20 per saham. <strong>Jawaban:</strong> Debit box sebelum biaya adalah 18 per saham; payoff jatuh temponya 20; nilai kini teoretis sekitar 19,0476; dan selisih nilai kini setelah biaya yang diberikan masih positif sekitar 0,2476 per saham. <strong>Latihan inti:</strong> Untuk K1 = 40 dan K2 = 50, premi call K1 = 9, call K2 = 4, put K2 = 8, dan put K1 = 3. Dengan r = 4% efektif per tahun, T = 1 tahun, dan biaya 0,10 per kaki, hitung debit sebelum biaya, payoff, nilai kini, serta selisih setelah biaya.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini memakai tingkat bunga efektif tahunan dan mengabaikan pajak, kendala transaksi, serta risiko pelaksanaan. Paritas put-call menjadi cakupan Buku 27, valuasi binomial Buku 29, dan Black-Scholes kontinu serta Greeks rinci Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menggabungkan susunan empat kaki dari subbab A, payoff konstan dari subbab B, diskonto dari subbab C, pengujian salah harga dari subbab D, dan pengaruh biaya dari subbab E. Rujukan utama: Kombinasi opsi dan penilaian bebas arbitrase: [S1], [S2]. Diskonto arus kas: [S3], [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah membandingkan debit per kontrak dengan payoff per saham, atau menganggap payoff bruto sebagai laba. Verifikasi pengali kontrak dan pisahkan secara tertulis debit awal, payoff jatuh tempo, nilai kini, serta biaya.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Butterfly spread untuk pasar mendatar</h2></summary>

<p><strong>Catatan:</strong> Butterfly spread menggabungkan opsi pada tiga harga pelaksanaan untuk membatasi risiko dan memperoleh laba jika harga aset saat jatuh tempo berada dekat harga pelaksanaan tengah. Bab ini membahas struktur, biaya, dan titik impas tanpa masuk ke valuasi opsi; pembahasan strategi lain dan pengantar lindung nilai portofolio berlanjut pada bab-bab berikutnya.</p>

<details>
<summary><h3>A. Long call butterfly dengan tiga harga pelaksanaan berjarak sama</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun posisi long call butterfly pada tiga harga pelaksanaan berjarak sama dan menghitung payoff pada saat jatuh tempo. Pembaca juga dapat menjelaskan mengapa strategi ini sesuai untuk pandangan bahwa harga akan berakhir dekat harga tengah.</p>

<h4>Poin bahasan</h4>
<p>Misalkan harga pelaksanaan memenuhi K1 &lt; K2 &lt; K3 dan K2−K1 = K3−K2 = d. Long call butterfly terdiri atas beli 1 call K1, jual 2 call K2, dan beli 1 call K3 dengan jatuh tempo sama. Payoff saat jatuh tempo S_T adalah max(S_T−K1,0)−2max(S_T−K2,0)+max(S_T−K3,0). Payoff bernilai nol untuk S_T ≤ K1 atau S_T ≥ K3, naik secara linear pada K1 &lt; S_T &lt; K2, lalu turun secara linear pada K2 &lt; S_T &lt; K3; puncaknya d di K2. Laba bersih mengurangi debit awal D dari payoff. Diasumsikan jumlah kontrak dan pengali kontrak telah disamakan; biaya transaksi, pajak, dan risiko pelaksanaan tidak dimasukkan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan K1, K2, K3 dan pastikan jaraknya sama. 2) Susun posisi +1 call K1, −2 call K2, +1 call K3 dengan jatuh tempo sama. 3) Hitung debit bersih dari premi transaksi. 4) Hitung payoff per bagian harga akhir, lalu kurangi debit untuk memperoleh laba atau rugi bersih.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Call dengan K1=90, K2=100, K3=110 masing-masing berpremi 14, 7, dan 2 per unit. Debit D=14−2(7)+2=2. Jika S_T=100, payoff=10−2(0)+0=10, sehingga laba bersih=10−2=8 per unit. Jika S_T=95, payoff=5 dan laba bersih=3. <strong>Jawaban:</strong> Debit bersih 2 per unit; laba bersih pada S_T=100 adalah 8 per unit. <strong>Latihan inti:</strong> Untuk K=40, 45, 50 dengan premi call berturut-turut 8, 5, 3, hitung debit bersih dan laba bersih pada S_T=45.</p>

<h4>Batas Cakupan</h4>
<p>Payoff dasar dan paritas put-call dibahas dalam Buku 27. Valuasi binomial dibahas dalam Buku 29, sedangkan rumus Black–Scholes kontinu dan Greeks rinci dibahas dalam Buku 30. Bab ini tidak menghitung nilai wajar opsi atau rekomendasi transaksi individual.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan struktur tiga call yang menjadi dasar perhitungan debit dan laba puncak pada Subbab C. Subbab B menunjukkan konstruksi sepadan dengan put. Rujukan utama: [S1], [S2]</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap posisi ini untung jika harga bergerak jauh ke arah mana pun; payoff justru nol di luar K1 dan K3 sebelum memperhitungkan debit. Verifikasi dengan memasukkan S_T di bawah K1 dan di atas K3 ke rumus payoff.</p>

</details>

<details>
<summary><h3>B. Long put butterfly dan simetri profil laba rugi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membentuk long put butterfly yang berpusat pada K2 dan menghitung payoff serta laba bersihnya. Pembaca dapat membandingkan bentuk payoff saat jatuh tempo dengan long call butterfly pada harga pelaksanaan yang sama.</p>

<h4>Poin bahasan</h4>
<p>Dengan K1 &lt; K2 &lt; K3 dan jarak sama d, long put butterfly terdiri atas beli 1 put K1, jual 2 put K2, dan beli 1 put K3. Payoff-nya adalah max(K1−S_T,0)−2max(K2−S_T,0)+max(K3−S_T,0). Payoff nol untuk S_T ≤ K1 dan S_T ≥ K3, mencapai d di K2, dan berubah linear di antara titik-titik tersebut. Pada jatuh tempo, bentuk payoff long put butterfly dan long call butterfly simetris terhadap harga pelaksanaan tengah: keduanya memiliki payoff maksimum d di K2 dan nol di luar rentang K1 sampai K3. Laba bersih tetap bergantung pada debit awal masing-masing posisi; premi call dan put tidak harus menghasilkan debit yang sama.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih tiga harga pelaksanaan berjarak sama dan jatuh tempo yang sama. 2) Susun +1 put K1, −2 put K2, +1 put K3. 3) Hitung debit dari premi put. 4) Evaluasi payoff pada harga akhir yang ditentukan dan kurangi debit untuk memperoleh laba bersih.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Put K=90, 100, 110 berpremi 2, 7, 14. Debit D=2−2(7)+14=2. Pada S_T=100, payoff=0−2(0)+10=10, sehingga laba bersih=10−2=8. Pada S_T=95, payoff=0−2(5)+15=5, sehingga laba bersih=3. <strong>Jawaban:</strong> Debit bersih 2 per unit; laba bersih pada S_T=100 adalah 8 per unit. <strong>Latihan inti:</strong> Put K=50, 55, 60 berpremi 3, 6, 11. Hitung debit bersih dan laba bersih pada S_T=55.</p>

<h4>Batas Cakupan</h4>
<p>Penjelasan ini terbatas pada payoff terminal dan perbandingan bentuk payoff, bukan pembuktian paritas put-call; paritas tersebut dibahas dalam Buku 27. Valuasi opsi dan Greeks tidak dihitung di sini dan masing-masing menjadi cakupan Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi struktur call pada Subbab A dan menggunakan konsep debit yang dihitung secara umum pada Subbab C. Kesamaan bentuk payoff tidak menjamin debit awal kedua strategi sama. Rujukan utama: [S1], [S2]</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan premi put butterfly pasti sama dengan premi call butterfly hanya karena payoff terminalnya simetris. Periksa debit dari premi yang benar-benar diberikan secara terpisah untuk setiap opsi.</p>

</details>

<details>
<summary><h3>C. Menghitung biaya debit bersih dan puncak laba di K2</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung debit bersih long butterfly dari premi kaki-kakinya dan menentukan laba maksimum di K2. Pembaca dapat membedakan payoff bruto dari laba bersih setelah biaya awal.</p>

<h4>Poin bahasan</h4>
<p>Untuk long call butterfly, debit awal per unit adalah D=c1−2c2+c3, dengan c1, c2, dan c3 masing-masing premi call pada K1, K2, dan K3. Untuk long put butterfly, gunakan D=p1−2p2+p3. Apabila D&gt;0, payoff maksimum d terjadi di S_T=K2, sehingga laba maksimum adalah d−D. Nilai ini mengasumsikan opsi diselesaikan pada jatuh tempo dan mengabaikan biaya transaksi. Debit yang tidak positif tidak sesuai dengan gambaran posisi long butterfly yang dibeli dengan pembayaran awal bersih; kondisi tersebut perlu diperiksa terhadap data premi, ukuran kontrak, dan konvensi kuotasi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Catat premi dan kuantitas setiap kaki. 2) Hitung debit bersih dengan tanda posisi: premi kaki yang dibeli dikurangi dua kali premi kaki yang dijual, ditambah premi kaki yang dibeli lainnya. 3) Pastikan jarak antarkaki sama dan gunakan satuan premi yang konsisten. 4) Hitung payoff di K2 sebesar d, lalu kurangi D.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Long call butterfly memiliki K=95, 100, 105; premi call masing-masing 9, 6, 4. Debit D=9−2(6)+4=1. Jarak d=5, dan pada S_T=100 payoff=d=5. Laba maksimum bersih=5−1=4 per unit. Jika setiap kaki mewakili 100 unit, laba maksimum sebelum biaya lain adalah 4×100=400. <strong>Jawaban:</strong> Debit bersih 1 per unit dan laba maksimum 4 per unit, atau 400 untuk satu paket dengan pengali 100. <strong>Latihan inti:</strong> Untuk call K=70, 75, 80 berpremi 12, 8, 5, hitung debit bersih dan laba maksimum per unit.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menghitung debit dan hasil terminal, bukan nilai opsi sebelum jatuh tempo atau strategi penyesuaian posisi. Valuasi binomial dibahas dalam Buku 29; Black–Scholes kontinu dan Greeks rinci dibahas dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Rumus debit berlaku bagi konstruksi call Subbab A maupun put Subbab B. Hasil puncak laba di K2 menjadi pembanding saat titik impas dihitung pada Subbab E. Rujukan utama: [S1], [S2]</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut d sebagai laba maksimum, padahal d merupakan payoff bruto sebelum debit. Verifikasi dengan mengurangkan D satu kali dari payoff di K2.</p>

</details>

<details>
<summary><h3>D. Iron butterfly sebagai alternatif berbasis kredit awal</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun iron butterfly dengan put dan call serta menghitung kredit awal, laba maksimum, dan rugi maksimum. Pembaca dapat menjelaskan bahwa kredit awal tidak menghilangkan risiko kerugian.</p>

<h4>Poin bahasan</h4>
<p>Iron butterfly standar dengan K1 &lt; K2 &lt; K3 dan jarak sama terdiri atas beli 1 put K1, jual 1 put K2, jual 1 call K2, dan beli 1 call K3, semuanya dengan jatuh tempo sama. Jika premi masuk dari dua opsi yang dijual dikurangi premi dua opsi yang dibeli menghasilkan kredit C&gt;0, laba maksimum terjadi pada S_T=K2 dan sebesar C. Di luar rentang K1 sampai K3, kerugian maksimum per unit adalah d−C, dengan syarat 0&lt;C&lt;d. Struktur ini memiliki payoff terminal berlawanan arah dengan long butterfly pada rentang tersebut: kredit diterima di awal, tetapi potensi rugi dibatasi oleh opsi sayap. Risiko pelaksanaan, biaya, dan kebutuhan margin tidak dirinci di sini.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih K1, K2, K3 berjarak sama dan satu jatuh tempo. 2) Beli put K1 dan call K3; jual put dan call K2. 3) Jumlahkan premi yang diterima dan kurangi premi yang dibayar untuk memperoleh C. 4) Hitung laba maksimum C dan rugi maksimum d−C; periksa bahwa 0&lt;C&lt;d.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Iron butterfly menggunakan K=90, 100, 110. Premi put 90=2, put 100=5, call 100=6, dan call 110=2. Kredit C=5+6−2−2=7. Jarak sayap d=10, sehingga laba maksimum pada S_T=100 adalah 7 dan rugi maksimum di luar sayap adalah 10−7=3 per unit. <strong>Jawaban:</strong> Kredit awal 7 per unit, laba maksimum 7 per unit, dan rugi maksimum 3 per unit. <strong>Latihan inti:</strong> Iron butterfly dengan K=40, 45, 50 memiliki premi put 40=1, put 45=4, call 45=5, dan call 50=2. Hitung kredit awal dan rugi maksimum per unit.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menjelaskan struktur dan hasil terminal iron butterfly, bukan pengelolaan margin, penyesuaian posisi, atau valuasi sebelum jatuh tempo. Pengukuran risiko portofolio berada dalam cakupan Buku 21; valuasi binomial dan Black–Scholes masing-masing dibahas dalam Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Iron butterfly menggunakan konsep sayap dan titik tengah yang sama dengan butterfly pada Subbab A–C, tetapi membalik arah posisi menjadi kredit awal. Subbab E menerapkan pemeriksaan titik impas yang juga berguna untuk membaca batas hasil strategi ini. Rujukan utama: [S1], [S2]</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap kredit awal sebagai laba yang pasti. Kredit hanya menjadi laba maksimum jika S_T=K2; periksa payoff di luar sayap, yang menghasilkan rugi maksimum d−C.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan titik impas bawah dan atas secara akurat</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memperoleh dan memeriksa titik impas bawah serta atas long butterfly menggunakan debit bersih. Pembaca dapat membedakan titik impas long butterfly dari titik impas iron butterfly.</p>

<h4>Poin bahasan</h4>
<p>Untuk long butterfly dengan jarak sama d dan debit D, apabila 0&lt;D&lt;d, payoff sama dengan S_T−K1 pada K1≤S_T≤K2 dan K3−S_T pada K2≤S_T≤K3. Dengan menyamakan payoff terhadap D, titik impas bawah adalah K1+D dan titik impas atas adalah K3−D. Kedua titik berada di antara sayap dan K2 hanya jika D&lt;d. Untuk iron butterfly berjarak sama dengan kredit C, titik impasnya adalah K2−C dan K2+C, dengan 0&lt;C&lt;d. Rumus tersebut berlaku per unit, tanpa biaya transaksi, serta dengan asumsi tidak ada komponen tambahan seperti bunga atau dividen yang dimasukkan ke perhitungan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung D untuk long butterfly atau C untuk iron butterfly. 2) Pastikan jarak sayap sama dan nilai debit atau kredit berada di antara nol dan d. 3) Gunakan K1+D dan K3−D untuk long butterfly, atau K2−C dan K2+C untuk iron butterfly. 4) Verifikasi setiap hasil dengan menghitung payoff pada harga tersebut dan memastikan laba bersih nol.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Long call butterfly memiliki K=90, 100, 110 dan premi 14, 7, 2, sehingga D=14−2(7)+2=2. Karena d=10 dan 0&lt;2&lt;10, titik impas bawah=90+2=92 dan titik impas atas=110−2=108. Pada S_T=92, payoff call butterfly=2, sehingga laba bersih=2−2=0. Pada S_T=108, payoff=110−108=2, sehingga laba bersih juga nol. <strong>Jawaban:</strong> Titik impas bawah 92 dan titik impas atas 108 per unit harga aset. <strong>Latihan inti:</strong> Long butterfly memiliki K=50, 60, 70 dan debit bersih 3 per unit. Tentukan kedua titik impas dan verifikasi bahwa masing-masing berada di dalam rentang sayap.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan titik impas ini menggunakan payoff pada jatuh tempo dan tidak memperhitungkan nilai waktu sebelum jatuh tempo, biaya transaksi, atau bunga. Paritas put-call dan konsep payoff dasar menjadi cakupan Buku 27; model valuasi dan Greeks berada dalam cakupan Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan debit dan profil payoff dari Subbab A–C, serta membedakan titik impas posisi long dari struktur kredit pada Subbab D. Pemeriksaan yang sama dapat membantu menilai strategi opsi lain yang dibahas dalam bab-bab berikutnya. Rujukan utama: [S1], [S2]</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai K2±D sebagai titik impas long butterfly; titik impasnya memakai harga pelaksanaan sayap, yaitu K1+D dan K3−D. Verifikasi dengan menyubstitusikan hasil ke bagian linear payoff dan memastikan payoff tepat sama dengan debit.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Strategi volatilitas: straddle</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas straddle sebagai strategi yang menggabungkan call dan put pada strike yang sama, dengan fokus pada payoff saat jatuh tempo, risiko, dan pengaruh waktu terhadap premi. Pembahasan tetap pada strategi dasar; strategi volatilitas lain dan lindung nilai portofolio dapat dikembangkan pada bab terkait berikutnya.</p>

<details>
<summary><h3>A. Long straddle: beli call dan put pada strike yang sama</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menguraikan posisi long straddle dan menghitung payoff serta laba-rugi bersihnya pada harga aset saat jatuh tempo yang diberikan. Pembaca juga dapat menjelaskan kondisi pergerakan harga yang membuat strategi ini menguntungkan.</p>

<h4>Poin bahasan</h4>
<p>Long straddle terdiri atas satu call dan satu put yang dibeli dengan strike sama, K, dan jatuh tempo sama. Jika premi call adalah c dan premi put adalah p, biaya awal per unit aset ialah C = c + p. Pada jatuh tempo T, payoff gabungan per unit adalah max(S_T − K, 0) + max(K − S_T, 0) = |S_T − K|, sedangkan laba-rugi bersih sebelum biaya transaksi ialah |S_T − K| − C. Rumus ini berlaku untuk posisi opsi standar yang dicocokkan pada unit aset, dengan mengabaikan biaya, pajak, dan perbedaan ketentuan kontrak; kedua opsi harus memiliki strike dan jatuh tempo yang sama.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat strike K dan premi call serta put. 2. Jumlahkan kedua premi untuk memperoleh biaya awal C. 3. Tentukan S_T dan hitung payoff call serta put secara terpisah. 4. Jumlahkan payoff, lalu kurangi C untuk memperoleh laba-rugi bersih per unit.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Saham diperdagangkan pada $100. Investor membeli call dan put dengan K = $100; premi call $6 dan premi put $5 per saham. Biaya awal = $6 + $5 = $11. Jika S_T = $125, payoff call = max($125 − $100, 0) = $25 dan payoff put = $0; laba-rugi bersih = $25 − $11 = $14 per saham. <strong>Jawaban:</strong> Laba bersih pada jatuh tempo adalah $14 per saham, sebelum biaya transaksi. <strong>Latihan inti:</strong> Dengan K = $50, premi call $3 dan premi put $4, hitung laba-rugi bersih per saham jika S_T = $42.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak menguraikan valuasi opsi sebelum jatuh tempo, model binomial, atau rumus Black–Scholes kontinu. Valuasi binomial dibahas dalam Buku 29, sedangkan Black–Scholes kontinu dan Greeks rinci menjadi materi Buku 30; payoff dasar dan paritas put-call merupakan materi Buku 27.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar untuk membandingkan long straddle dengan short straddle pada Subbab B dan untuk menurunkan dua titik impas pada Subbab C. Contoh pengumuman laba pada Subbab D menerapkan gagasan bahwa posisi long memerlukan pergerakan harga yang cukup besar untuk menutup biaya premi. Rujukan utama: Konsep penggabungan opsi dan payoff strategi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap laba long straddle otomatis positif karena salah satu opsi akan bernilai. Verifikasi dengan mengurangkan total premi dari payoff gabungan; payoff positif belum tentu melampaui biaya awal.</p>

</details>

<details>
<summary><h3>B. Short straddle dan eksposur risiko pergerakan ekstrem</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung laba-rugi short straddle pada beberapa harga jatuh tempo dan mengenali bahwa potensi laba maksimum terbatas, sedangkan risiko sisi kenaikan harga dapat sangat besar. Pembaca dapat membedakan penerimaan premi dari laba yang benar-benar terealisasi.</p>

<h4>Poin bahasan</h4>
<p>Short straddle adalah penjualan satu call dan satu put dengan strike K serta jatuh tempo sama. Jika total premi yang diterima ialah C = c + p, laba-rugi bersih per unit pada jatuh tempo adalah C − |S_T − K|, dengan asumsi tidak ada biaya transaksi. Laba maksimum C terjadi jika S_T = K. Jika S_T turun menuju nol, kerugian dibatasi oleh K − C per unit apabila C &lt; K; jika S_T naik tanpa batas, kerugian dari call tidak memiliki batas teoretis. Posisi ini tidak berarti harga pasti stabil dan tidak cocok ditafsirkan sebagai penerimaan premi tanpa risiko.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat K dan total premi yang diterima C. 2. Hitung jarak |S_T − K|. 3. Kurangi jarak tersebut dari C. 4. Periksa secara terpisah skenario harga sangat rendah dan sangat tinggi untuk menilai arah serta besarnya risiko.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor menjual straddle pada K = $80 dan menerima premi call $4 serta premi put $3, sehingga C = $7. Jika S_T = $90, jarak dari strike = |$90 − $80| = $10; laba-rugi bersih = $7 − $10 = −$3 per saham. Jika S_T = $80, laba-rugi bersih = $7 − $0 = $7 per saham. <strong>Jawaban:</strong> Pada S_T = $90, kerugian adalah $3 per saham; laba maksimum $7 per saham terjadi pada S_T = $80. <strong>Latihan inti:</strong> Short straddle dengan K = $60 menghasilkan premi total $5. Hitung laba-rugi bersih per saham jika S_T = $48.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas persyaratan margin, pengelolaan posisi secara dinamis, atau estimasi probabilitas pergerakan ekstrem. Pengukuran risiko portofolio menjadi materi Buku 21; valuasi opsi binomial dan Black–Scholes kontinu masing-masing dibahas dalam Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini membalik arah posisi long straddle pada Subbab A: penerimaan premi menjadi laba maksimum, sementara pergerakan harga besar menjadi sumber kerugian. Titik ketika laba-rugi berubah tanda dihitung pada Subbab C. Rujukan utama: Karakteristik payoff dan risiko posisi opsi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan premi yang diterima saat membuka posisi dengan laba akhir. Verifikasi laba-rugi pada jatuh tempo dengan rumus C − |S_T − K| dan uji setidaknya satu skenario di atas serta satu skenario di bawah strike.</p>

</details>

<details>
<summary><h3>C. Dua titik impas: K - total premi dan K + total premi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan dan menghitung dua titik impas long straddle dari strike dan total premi. Pembaca dapat mengklasifikasikan laba-rugi long straddle untuk harga jatuh tempo di bawah, di antara, atau di atas titik impas tersebut.</p>

<h4>Poin bahasan</h4>
<p>Untuk long straddle dengan strike K dan total premi C = c + p, laba-rugi pada jatuh tempo adalah |S_T − K| − C. Titik impas terjadi saat |S_T − K| = C, sehingga S_T = K − C atau S_T = K + C. Dengan asumsi harga aset tidak negatif, titik bawah K − C berada dalam domain harga hanya jika K ≥ C; jika K &lt; C, domain harga tidak mencapai titik impas bawah dan posisi tetap rugi pada seluruh harga nonnegatif di bawah K. Di antara titik impas yang relevan, laba-rugi bersih negatif; di luar rentang itu, laba-rugi positif.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Jumlahkan premi call dan put menjadi C. 2. Hitung K − C dan K + C. 3. Periksa apakah titik bawah memenuhi S_T ≥ 0. 4. Bandingkan S_T dengan titik impas yang relevan dan verifikasi tanda laba-rugi menggunakan |S_T − K| − C.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Long straddle memiliki K = $100, premi call $6, dan premi put $5. Total premi C = $11. Titik impas bawah = $100 − $11 = $89; titik impas atas = $100 + $11 = $111. Pada S_T = $120, payoff gabungan = |$120 − $100| = $20 dan laba bersih = $20 − $11 = $9. <strong>Jawaban:</strong> Titik impas adalah $89 dan $111 per saham; pada S_T = $120, laba bersih $9 per saham. <strong>Latihan inti:</strong> Long straddle pada K = $75 memerlukan premi call $4 dan premi put $6. Hitung kedua titik impas dan laba-rugi bersih jika S_T = $70.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan mengabaikan komisi, spread transaksi, pajak, serta penutupan posisi sebelum jatuh tempo. Payoff dasar opsi dibahas dalam Buku 27; subbab ini menerapkannya pada kombinasi straddle, bukan membahas paritas put-call atau model valuasi.</p>

<h4>Keterkaitan</h4>
<p>Rumus titik impas menyatukan payoff long straddle pada Subbab A dan risiko short straddle pada Subbab B. Subbab D menggunakan rentang titik impas untuk menilai skenario pergerakan harga setelah pengumuman laba. Rujukan utama: Payoff strategi opsi dan analisis titik impas: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan hanya premi call atau hanya premi put sebagai biaya strategi. Verifikasi bahwa C adalah jumlah kedua premi dan bahwa jarak setiap titik impas dari K sama dengan C.</p>

</details>

<details>
<summary><h3>D. Contoh kasus menjelang pengumuman laba perusahaan</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengevaluasi long straddle hipotetis menjelang pengumuman laba dengan menghitung biaya, payoff, dan laba-rugi pada beberapa harga setelah pengumuman. Pembaca dapat membedakan skenario yang menutup premi dari kesimpulan tentang hasil aktual yang tidak dapat dipastikan.</p>

<h4>Poin bahasan</h4>
<p>Menjelang pengumuman laba, investor dapat mempertimbangkan long straddle bila mengantisipasi pergerakan harga besar, tetapi arah pergerakannya tidak diketahui. Untuk K = $50, premi call $3,20 dan premi put $2,80 menghasilkan total biaya C = $6 per saham dan titik impas pada $44 serta $56. Pada jatuh tempo, laba-rugi bersih adalah |S_T − $50| − $6. Pergerakan yang besar saja belum cukup: harga harus melewati salah satu titik impas agar laba positif pada jatuh tempo. Perubahan harga opsi sebelum jatuh tempo juga dipengaruhi faktor lain, sehingga analisis payoff ini tidak meramalkan pergerakan aktual.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat strike, premi kedua opsi, dan waktu jatuh tempo. 2. Hitung biaya total serta titik impas. 3. Susun skenario harga pascapengumuman yang berada di bawah, di antara, dan di atas titik impas. 4. Hitung payoff dan laba-rugi bersih per skenario, lalu nyatakan asumsi bahwa hasil dihitung pada jatuh tempo.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebelum pengumuman laba, investor membeli call dan put pada K = $50 dengan premi masing-masing $3,20 dan $2,80. Biaya total = $3,20 + $2,80 = $6 per saham. Titik impas = $50 − $6 = $44 dan $50 + $6 = $56. Jika harga saat jatuh tempo $58, payoff call = $8 dan payoff put = $0; laba-rugi bersih = $8 − $6 = $2 per saham. Jika harga $54, payoff gabungan = $4 dan laba-rugi bersih = $4 − $6 = −$2 per saham. <strong>Jawaban:</strong> Pada $58, laba bersih $2 per saham; pada $54, rugi $2 per saham, sebelum biaya transaksi. <strong>Latihan inti:</strong> Dengan posisi yang sama, hitung laba-rugi bersih per saham jika harga saat jatuh tempo $40.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak memberikan rekomendasi transaksi, tidak memperkirakan hasil pengumuman laba, dan tidak membahas penetapan harga opsi berdasarkan volatilitas tersirat. Rumus Black–Scholes kontinu dan Greeks rinci merupakan materi Buku 30; pengukuran risiko portofolio merupakan materi Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menerapkan titik impas Subbab C pada peristiwa perusahaan dan memperjelas bahwa besar pergerakan, bukan arahnya saja, menentukan hasil long straddle. Subbab E membahas mengapa waktu tersisa dapat memengaruhi nilai opsi sebelum jatuh tempo. Rujukan utama: Penerapan strategi opsi dan analisis payoff pada skenario pasar: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap pengumuman laba pasti menyebabkan pergerakan yang melampaui titik impas. Verifikasi setiap klaim keuntungan dengan membandingkan harga skenario terhadap titik impas dan menghitung laba-rugi setelah total premi.</p>

</details>

<details>
<summary><h3>E. Pengaruh waktu tersisa terhadap risiko pengikisan premi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa berkurangnya waktu tersisa dapat mengikis nilai waktu opsi jika faktor lain tetap. Pembaca dapat menghitung perubahan sederhana pada nilai gabungan straddle dan membedakan perhitungan tersebut dari payoff saat jatuh tempo.</p>

<h4>Poin bahasan</h4>
<p>Sebelum jatuh tempo, premi opsi terdiri atas nilai intrinsik dan nilai waktu. Dengan faktor lain tetap, waktu yang tersisa lebih sedikit umumnya mengurangi nilai waktu; pada long straddle, penurunan premi gabungan dapat mengurangi nilai posisi sebelum jatuh tempo. Ini bukan jaminan penurunan harga straddle dalam setiap keadaan karena harga aset dan kondisi pasar juga dapat berubah. Pada jatuh tempo, nilai opsi ditentukan oleh payoff intrinsik, sedangkan sebelum jatuh tempo nilai jual posisi ialah jumlah harga pasar call dan put. Uraian ini bersifat kualitatif dan tidak menghitung Greeks atau valuasi model.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat nilai pasar call dan put pada waktu pengamatan pertama. 2. Jumlahkan untuk memperoleh nilai straddle. 3. Ulangi pada waktu berikutnya dan hitung perubahan nilai. 4. Pisahkan perubahan yang teramati dari kesimpulan sebab-akibat karena harga aset dan faktor lain mungkin turut berubah.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada awal pengamatan, call bernilai $4,50 dan put $4,00, sehingga straddle bernilai $8,50 per saham. Beberapa hari kemudian, dengan asumsi harga saham dan faktor lain tidak berubah, call bernilai $4,00 dan put $3,60. Nilai gabungan menjadi $4,00 + $3,60 = $7,60. Penurunan = $8,50 − $7,60 = $0,90 per saham, atau $0,90 ÷ $8,50 × 100% ≈ 10,59%. <strong>Jawaban:</strong> Nilai straddle turun $0,90 per saham, sekitar 10,59%, dalam skenario asumsi tersebut. <strong>Latihan inti:</strong> Nilai call dan put mula-mula masing-masing $2,40 dan $3,10; kemudian menjadi $2,10 dan $2,70. Hitung penurunan nilai gabungan per saham.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menurunkan formula theta atau Greeks lain dan tidak memberikan estimasi nilai opsi berdasarkan model. Greeks rinci serta rumus Black–Scholes kontinu dibahas dalam Buku 30; valuasi binomial dibahas dalam Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi kasus pengumuman laba pada Subbab D: posisi dapat kehilangan nilai waktu bila pergerakan yang diharapkan tidak segera terjadi. Pemahaman ini juga menjadi pengantar untuk membandingkan strategi volatilitas dan strategi dengan jatuh tempo berbeda pada bagian terkait. Rujukan utama: Pembahasan opsi, nilai waktu, dan pengaruh waktu terhadap nilai opsi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap penurunan waktu tersisa selalu menurunkan nilai straddle dengan jumlah tetap. Verifikasi perbandingan dengan mencatat harga call dan put pada tiap waktu, serta nyatakan apakah harga aset dan faktor lain diasumsikan tetap.</p>

</details>
</details>

<details>
<summary><h2>Bab 10: Strategi volatilitas: strangle, strip, dan strap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi opsi yang menggabungkan posisi beli untuk memperoleh manfaat dari pergerakan harga besar, dengan rasio posisi yang dapat mencerminkan keyakinan arah. Fokusnya adalah payoff saat jatuh tempo dan biaya premi; valuasi opsi dan ukuran risiko portofolio berada di luar cakupan, sedangkan bab berikutnya dapat menerapkan kerangka ini pada strategi volatilitas lain.</p>

<details>
<summary><h3>A. Long strangle dengan strike put lebih rendah dari call</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun posisi long strangle dengan strike put di bawah strike call, lalu menghitung biaya awal, payoff, laba-rugi bersih, dan kedua titik impas saat jatuh tempo.</p>

<h4>Poin bahasan</h4>
<p>Long strangle terdiri atas satu opsi put beli dengan strike Kp dan satu opsi call beli dengan strike Kc, dengan syarat Kp &lt; Kc. Jika premi per unit masing-masing adalah P dan C, debit awal per unit underlying adalah D = P + C. Pada harga underlying saat jatuh tempo ST, laba-rugi bersih per unit adalah max(Kp − ST, 0) + max(ST − Kc, 0) − D. Titik impas bawah ialah Kp − D dan titik impas atas ialah Kc + D; kedua rumus titik impas tersebut berlaku bila Kp − D ≥ 0. Kerugian maksimum terbatas pada D jika kedua opsi berakhir tanpa nilai, sedangkan keuntungan dapat meningkat ketika harga bergerak cukup jauh ke salah satu sisi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih Kp dan Kc dengan Kp &lt; Kc serta tanggal jatuh tempo yang sama. 2. Catat premi P dan C, lalu hitung D = P + C. 3. Hitung titik impas Kp − D dan Kc + D. 4. Untuk setiap skenario ST, jumlahkan nilai intrinsik kedua opsi dan kurangi D.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli put Kp = 90 dengan premi 3 dan call Kc = 110 dengan premi 4. Debit D = 3 + 4 = 7. Titik impas bawah = 90 − 7 = 83 dan titik impas atas = 110 + 7 = 117. Jika ST = 80, nilai put = 90 − 80 = 10, nilai call = 0, sehingga laba-rugi bersih = 10 − 7 = 3. <strong>Jawaban:</strong> Biaya awal 7 per unit, titik impas 83 dan 117, serta laba bersih 3 per unit pada ST = 80. <strong>Latihan inti:</strong> Dengan posisi dan premi yang sama, hitung laba-rugi bersih jika ST = 120.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas penentuan premi wajar, volatilitas tersirat, atau perubahan nilai opsi sebelum jatuh tempo. Paritas put-call dan konsep payoff dasar diperkenalkan di Buku 27; valuasi binomial dibahas di Buku 29; Black-Scholes kontinu dan Greeks rinci dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar untuk membandingkan biaya strangle dengan straddle pada subbab B. Logika membeli put dan call untuk mengantisipasi pergerakan besar juga menjadi prasyarat memahami variasi berarah strip dan strap pada subbab C dan D. Rujukan utama: Struktur strategi opsi dan payoff saat jatuh tempo: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap premi hanya dibayar untuk opsi yang akhirnya bernilai; pada posisi long, seluruh premi kedua opsi tetap merupakan biaya. Verifikasi laba-rugi dengan menjumlahkan nilai intrinsik kedua kaki terlebih dahulu, lalu mengurangi total debit.</p>

</details>

<details>
<summary><h3>B. Perbandingan biaya premi strangle terhadap straddle</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan debit awal dan titik impas strangle dengan straddle menggunakan premi opsi yang diberikan, serta menjelaskan pertukaran antara biaya dan jarak strike.</p>

<h4>Poin bahasan</h4>
<p>Long straddle membeli satu call dan satu put dengan strike sama K; debitnya C + P. Long strangle membeli satu put pada Kp dan satu call pada Kc, dengan Kp &lt; Kc; debitnya P(Kp) + C(Kc). Strangle sering memiliki biaya lebih rendah karena opsi yang dibeli berada lebih jauh dari harga underlying, tetapi jarak strike yang lebih lebar membuat harga harus bergerak lebih jauh agar strategi melewati titik impas. Perbandingan harus menggunakan underlying, ukuran kontrak, dan jatuh tempo yang sebanding; perbedaan premi bukan jaminan bahwa strategi yang lebih murah akan menghasilkan laba lebih besar.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat strike dan premi untuk masing-masing strategi. 2. Jumlahkan premi untuk memperoleh debit setiap strategi. 3. Hitung titik impas: straddle memiliki K − debit dan K + debit; strangle memiliki Kp − debit dan Kc + debit. 4. Bandingkan debit serta jarak harga menuju titik impas pada arah yang relevan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Straddle K = 100 memiliki premi call 6 dan put 5, sehingga debitnya 11 dan titik impasnya 100 − 11 = 89 serta 100 + 11 = 111. Strangle memiliki put Kp = 90 berpremi 3 dan call Kc = 110 berpremi 4, sehingga debitnya 7 dan titik impasnya 90 − 7 = 83 serta 110 + 7 = 117. Selisih biaya strangle terhadap straddle adalah 11 − 7 = 4 lebih rendah. Pada ST = 120, laba straddle = (120 − 100) − 11 = 9, sedangkan laba strangle = (120 − 110) − 7 = 3. <strong>Jawaban:</strong> Strangle menghemat premi 4, tetapi pada ST = 120 laba bersihnya 3, lebih kecil daripada laba straddle sebesar 9. <strong>Latihan inti:</strong> Dengan data yang sama, hitung laba-rugi bersih kedua strategi jika ST = 80.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak menghitung nilai waktu, volatilitas tersirat, atau sensitivitas premi terhadap perubahan pasar. Rumus Black-Scholes kontinu dan Greeks rinci merupakan cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Strangle pada subbab A menjadi acuan strategi dua sisi dengan strike berbeda. Perbedaan biaya dan kebutuhan pergerakan harga yang dibahas di sini membantu pembaca memahami mengapa rasio opsi pada strip dan strap di subbab C dan D dapat dipilih untuk mencerminkan pandangan arah. Rujukan utama: Perbandingan strategi opsi dan penghitungan payoff: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan bahwa strategi berpremi lebih rendah selalu lebih baik. Periksa juga jarak ke titik impas dan hitung laba-rugi pada beberapa harga jatuh tempo, bukan hanya membandingkan debit awal.</p>

</details>

<details>
<summary><h3>C. Strip: satu call dan dua put untuk condong turun</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membentuk strip dengan rasio satu call beli terhadap dua put beli, lalu menghitung debit, payoff, dan titik impas ketika pandangan lebih condong pada penurunan harga.</p>

<h4>Poin bahasan</h4>
<p>Strip long standar membeli satu call dan dua put, umumnya dengan strike K dan jatuh tempo yang sama. Jika premi call c dan premi put p per opsi, debit total per unit rasio adalah D = c + 2p. Payoff bersih saat jatuh tempo ialah max(ST − K, 0) + 2max(K − ST, 0) − D. Di atas K, titik impas ialah K + D; di bawah K, persamaan 2(K − ST) = D menghasilkan titik impas K − D/2. Posisi ini memiliki manfaat yang lebih besar pada penurunan karena dua put berpartisipasi, sementara kerugian maksimum terbatas pada debit ketika semua opsi berakhir tanpa nilai.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan strike K dan jatuh tempo yang sama untuk semua opsi. 2. Beli satu call dan dua put; catat premi masing-masing. 3. Hitung D = c + 2p, lalu titik impas bawah K − D/2 dan atas K + D. 4. Hitung nilai intrinsik setiap kaki pada ST dan kurangi D satu kali.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli satu call K = 100 berpremi 6 dan dua put K = 100 yang masing-masing berpremi 5. Debit D = 6 + 2(5) = 16. Titik impas bawah = 100 − 16/2 = 92 dan titik impas atas = 100 + 16 = 116. Jika ST = 90, payoff call = 0 dan payoff dua put = 2(100 − 90) = 20; laba-rugi bersih = 20 − 16 = 4. <strong>Jawaban:</strong> Debit 16, titik impas 92 dan 116, serta laba bersih 4 per rasio pada ST = 90. <strong>Latihan inti:</strong> Dengan data yang sama, hitung laba-rugi bersih strip jika ST = 120.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penentuan rasio optimal, harga opsi sebelum jatuh tempo, atau lindung nilai dinamis. Valuasi binomial termasuk Buku 29, sedangkan Black-Scholes kontinu dan Greeks rinci termasuk Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Strip memperluas strategi dua sisi dari strangle dan straddle dengan memberi bobot lebih besar pada put. Subbab D membalik rasio tersebut untuk pandangan naik, sedangkan subbab E merumuskan titik impas kedua strategi secara umum. Rujukan utama: Strategi opsi berasio dan payoff saat jatuh tempo: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menghitung premi put hanya satu kali meskipun ada dua kontrak put. Verifikasi debit dengan menjumlahkan premi berdasarkan jumlah kontrak: c + 2p.</p>

</details>

<details>
<summary><h3>D. Strap: dua call dan satu put untuk condong naik</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membentuk strap dengan rasio dua call beli terhadap satu put beli, lalu menghitung debit, payoff, dan titik impas untuk pandangan yang lebih condong pada kenaikan harga.</p>

<h4>Poin bahasan</h4>
<p>Strap long standar membeli dua call dan satu put, umumnya dengan strike K dan jatuh tempo yang sama. Jika premi call c dan premi put p per opsi, debit total ialah D = 2c + p. Payoff bersih saat jatuh tempo ialah 2max(ST − K, 0) + max(K − ST, 0) − D. Di atas K, titik impas diperoleh dari 2(ST − K) = D, sehingga ST = K + D/2. Di bawah K, titik impas ialah K − D. Dua call memberi respons payoff lebih besar pada kenaikan, sedangkan kerugian maksimum tetap terbatas pada debit jika semua opsi berakhir tanpa nilai.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan strike K dan jatuh tempo yang sama. 2. Beli dua call dan satu put, lalu catat premi masing-masing. 3. Hitung D = 2c + p dan titik impas bawah K − D serta atas K + D/2. 4. Jumlahkan nilai intrinsik sesuai rasio kontrak dan kurangi debit.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli dua call K = 100 yang masing-masing berpremi 6 dan satu put K = 100 berpremi 5. Debit D = 2(6) + 5 = 17. Titik impas bawah = 100 − 17 = 83 dan titik impas atas = 100 + 17/2 = 108,5. Jika ST = 110, payoff dua call = 2(110 − 100) = 20 dan payoff put = 0; laba-rugi bersih = 20 − 17 = 3. <strong>Jawaban:</strong> Debit 17, titik impas 83 dan 108,5, serta laba bersih 3 per rasio pada ST = 110. <strong>Latihan inti:</strong> Dengan data yang sama, hitung laba-rugi bersih strap jika ST = 80.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas valuasi opsi sebelum jatuh tempo, pemilihan rasio berdasarkan model statistik, atau penyesuaian posisi secara dinamis. Valuasi binomial dibahas di Buku 29; Black-Scholes kontinu dan Greeks rinci dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Strap merupakan pasangan berarah dari strip pada subbab C: rasio call lebih besar menggantikan rasio put yang lebih besar. Subbab E menyatukan cara menghitung titik impas kedua struktur, dan subbab F membandingkan hasilnya pada skenario harga yang sama. Rujukan utama: Strategi opsi berasio dan payoff saat jatuh tempo: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan rumus titik impas kenaikan strip pada strap. Verifikasi dengan menyelesaikan persamaan payoff yang tepat di atas K, yaitu 2(ST − K) = D.</p>

</details>

<details>
<summary><h3>E. Menentukan titik impas asimetris strip dan strap</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan titik impas bawah dan atas strip serta strap dari persamaan laba-rugi, lalu memeriksa bahwa hasilnya berada pada sisi strike yang sesuai.</p>

<h4>Poin bahasan</h4>
<p>Untuk strip, debit D = c + 2p dan payoff sebelum biaya adalah satu kali nilai call ditambah dua kali nilai put. Pada ST &lt; K, persamaan impas 2(K − ST) = D memberi ST = K − D/2; pada ST &gt; K, persamaan ST − K = D memberi ST = K + D. Untuk strap, D = 2c + p; pada ST &lt; K, persamaan K − ST = D memberi ST = K − D; pada ST &gt; K, persamaan 2(ST − K) = D memberi ST = K + D/2. Rumus berlaku untuk nilai ST yang sesuai wilayahnya; titik impas bawah yang negatif tidak dapat dicapai oleh underlying dengan harga nonnegatif.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung debit total berdasarkan jumlah call dan put. 2. Pisahkan perhitungan menjadi dua wilayah, ST &lt; K dan ST &gt; K. 3. Samakan payoff wilayah tersebut dengan debit untuk memperoleh titik impas. 4. Uji setiap hasil terhadap syarat wilayah dan harga minimum underlying.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Gunakan K = 100, premi call c = 6, dan premi put p = 5. Untuk strip, D = 6 + 2(5) = 16; titik impas bawah = 100 − 16/2 = 92, yang memenuhi 92 &lt; 100, dan titik impas atas = 100 + 16 = 116, yang memenuhi 116 &gt; 100. Untuk strap, D = 2(6) + 5 = 17; titik impas bawah = 100 − 17 = 83 dan atas = 100 + 17/2 = 108,5. Substitusi pada titik impas strip bawah memberi 2(100 − 92) − 16 = 0; pada titik impas strap atas memberi 2(108,5 − 100) − 17 = 0. <strong>Jawaban:</strong> Titik impas strip adalah 92 dan 116; titik impas strap adalah 83 dan 108,5. <strong>Latihan inti:</strong> Untuk K = 50, c = 4, dan p = 3, hitung kedua titik impas strip dan strap serta periksa sisi strike-nya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas titik impas berdasarkan premi yang diberikan dan payoff saat jatuh tempo, bukan probabilitas mencapai titik impas atau nilai harapan strategi. Pengukuran risiko portofolio merupakan cakupan Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Rumus ini merangkum payoff strip dan strap dari subbab C dan D. Pembaca dapat memakai titik impas untuk membandingkan hasil skenario pada subbab F tanpa mencampuradukkan titik impas dengan prediksi harga. Rujukan utama: Penghitungan payoff dan strategi opsi berasio: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan rasio opsi yang sama untuk kedua sisi payoff, padahal strip dan strap memiliki jumlah kontrak berbeda. Verifikasi setiap titik impas dengan memasukkan ST ke persamaan payoff bersih dan memastikan hasilnya nol.</p>

</details>

<details>
<summary><h3>F. Contoh numerik memilih strategi sesuai keyakinan arah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan laba-rugi strip dan strap pada beberapa harga jatuh tempo menggunakan premi dan strike yang sama, lalu mengaitkan pilihan strategi dengan pandangan arah yang dinyatakan secara eksplisit.</p>

<h4>Poin bahasan</h4>
<p>Pilihan antara strip dan strap mengubah bobot payoff, bukan menghapus risiko premi. Dengan strike K yang sama, strip memiliki debit c + 2p dan payoff yang lebih besar pada penurunan; strap memiliki debit 2c + p dan payoff yang lebih besar pada kenaikan. Perbandingan yang layak menggunakan harga jatuh tempo yang sama untuk kedua strategi dan memasukkan seluruh premi. Keyakinan arah hanya menjadi dasar pemilihan skenario, bukan jaminan hasil; laba-rugi yang dihitung di sini adalah laba-rugi pada jatuh tempo dan tidak mencakup biaya transaksi atau pajak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan apakah pandangan utama adalah penurunan, kenaikan, atau pergerakan besar tanpa arah tertentu. 2. Hitung debit strip dan strap dari premi yang tersedia. 3. Hitung laba-rugi kedua strategi pada skenario ST yang sama. 4. Bandingkan hasil dengan titik impas dan catat bahwa kerugian maksimum long strategy adalah debitnya.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dengan K = 100, premi call 6 dan put 5, debit strip = 6 + 2(5) = 16 dan debit strap = 2(6) + 5 = 17. Jika pandangan condong turun dan ST = 90, laba strip = 2(100 − 90) − 16 = 20 − 16 = 4; laba strap = (100 − 90) − 17 = 10 − 17 = −7. Jika pandangan condong naik dan ST = 110, laba strip = (110 − 100) − 16 = −6; laba strap = 2(110 − 100) − 17 = 20 − 17 = 3. Pada ST = 100, seluruh opsi berakhir tanpa nilai intrinsik sehingga laba strip = −16 dan laba strap = −17. <strong>Jawaban:</strong> Untuk skenario turun ke 90, strip menghasilkan 4 dan strap rugi 7; untuk skenario naik ke 110, strap menghasilkan 3 dan strip rugi 6. Jika ST = 100, kerugian masing-masing sebesar debitnya. <strong>Latihan inti:</strong> Dengan data yang sama, hitung laba-rugi strip dan strap jika ST = 120, lalu tentukan strategi mana yang lebih menguntungkan pada skenario itu.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak memprediksi harga, menetapkan probabilitas skenario, atau menilai kesesuaian strategi bagi investor tertentu. Pengukuran risiko portofolio ditangani Buku 21; valuasi opsi binomial ditangani Buku 29; Black-Scholes kontinu dan Greeks rinci ditangani Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan perbandingan rasio dan titik impas dari subbab C, D, dan E. Kerangka membandingkan laba-rugi pada skenario yang sama juga dapat digunakan saat mempelajari strategi opsi lain dalam bab-bab berikutnya. Rujukan utama: Perbandingan strategi opsi, struktur posisi, dan payoff saat jatuh tempo: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap strategi yang cocok dengan arah pandangan pasti menguntungkan, padahal besar pergerakan tetap harus melampaui titik impas. Verifikasi kesimpulan dengan menghitung laba-rugi bersih, bukan payoff kotor, pada setiap skenario.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Calendar spread dan perbedaan jatuh tempo</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas calendar spread sebagai kombinasi opsi sejenis dengan strike sama tetapi jatuh tempo berbeda, termasuk sumber keuntungan, kondisi pasar, dan risiko perubahan volatilitas. Fokusnya adalah membaca profil posisi sebelum opsi pendek jatuh tempo; bab berikutnya dapat meneruskan pembahasan ke strategi opsi lain tanpa mengulang payoff dasar atau model valuasi.</p>

<details>
<summary><h3>A. Horizontal spread: jual opsi pendek, beli opsi panjang</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi kaki opsi pendek dan panjang dalam calendar spread serta menghitung debit awal dan nilai posisi pada tanggal antara. Pembaca juga dapat membedakan jatuh tempo kedua opsi tanpa mencampuradukkan strike atau jenis opsi.</p>

<h4>Poin bahasan</h4>
<p>Horizontal spread atau calendar spread standar terdiri atas menjual satu opsi berjangka pendek dan membeli satu opsi sejenis—keduanya call atau keduanya put—dengan strike K sama dan jatuh tempo berbeda, T<sub>1</sub> &lt; T<sub>2</sub>. Untuk calendar call, debit awal per unit aset adalah D = C(T<sub>2</sub>) − C(T<sub>1</sub>); untuk calendar put, D = P(T<sub>2</sub>) − P(T<sub>1</sub>). D positif berarti biaya bersih keluar. Satu opsi panjang tidak otomatis menghapus risiko kewajiban kaki pendek: posisi setelah T<sub>1</sub> bergantung pada harga aset dan nilai pasar opsi panjang yang tersisa. Perhitungan di bawah mengabaikan biaya transaksi, pajak, dan margin.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan jenis opsi, strike K, jumlah kontrak, dan dua tanggal jatuh tempo dengan T<sub>1</sub> &lt; T<sub>2</sub>. 2. Catat premi opsi panjang dan pendek pada waktu transaksi. 3. Hitung debit atau kredit bersih per unit dan kalikan dengan pengali kontrak bila diperlukan. 4. Pada tanggal evaluasi, nilai setiap kaki dengan harga pasar saat itu; sebelum T<sub>1</sub>, jangan menganggap kaki pendek hanya bernilai intrinsik.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Satu calendar call berstrike K = 100: beli call tiga bulan seharga 6,20 dan jual call satu bulan seharga 2,10. Debit awal = 6,20 − 2,10 = 4,10 per saham, atau 4,10 × 100 = 410 untuk satu kontrak pada tiap kaki dengan pengali 100. Pada tanggal jatuh tempo kaki pendek, andaikan S = 100 dan nilai pasar call panjang yang masih memiliki dua bulan tersisa adalah 5,40. Call pendek bernilai intrinsik 0 pada S = K; nilai posisi saat itu = 5,40 − 0 = 5,40 per saham. Laba-rugi kumulatif terhadap debit awal = 5,40 − 4,10 = 1,30 per saham, atau 130 per pasangan kontrak. <strong>Jawaban:</strong> debit awal 410; nilai posisi pada tanggal evaluasi 540; laba-rugi 130, sebelum biaya dan dengan asumsi nilai pasar call panjang tersebut. <strong>Latihan inti:</strong> Beli put enam bulan seharga 7,80 dan jual put dua bulan dengan strike sama seharga 3,25; hitung debit awal per saham dan untuk pengali 100.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menguraikan payoff dasar semua opsi, yang menjadi cakupan Buku 27, atau valuasi binomial, yang menjadi cakupan Buku 29. Nilai opsi panjang pada tanggal evaluasi harus dibaca dari harga pasar atau model yang sesuai, bukan diturunkan di sini dengan Black–Scholes kontinu, yang menjadi cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menetapkan struktur posisi yang menjadi prasyarat untuk membahas peluruhan waktu pada subbab B dan pembacaan profil sebelum jatuh tempo pertama pada subbab D. Rujukan utama: Konsep kombinasi opsi, jatuh tempo, dan strategi calendar dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kedua opsi memiliki jatuh tempo sama mengubah strategi menjadi kombinasi lain; verifikasi urutan T<sub>1</sub> &lt; T<sub>2</sub>. Menganggap debit awal sebagai kerugian maksimum tanpa memeriksa kaki pendek dan nilai opsi panjang juga keliru; hitung nilai kedua kaki pada tanggal evaluasi.</p>

</details>

<details>
<summary><h3>B. Pemanfaatan perbedaan laju peluruhan nilai waktu</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bagaimana perubahan nilai waktu kedua opsi memengaruhi nilai calendar spread. Pembaca dapat menghitung dampak peluruhan waktu berdasarkan perubahan premi yang diberikan, tanpa menyimpulkan bahwa peluruhan selalu menguntungkan posisi.</p>

<h4>Poin bahasan</h4>
<p>Nilai opsi dapat dipilah menjadi nilai intrinsik dan nilai waktu; untuk call, nilai intrinsik = max(S − K, 0), sedangkan untuk put = max(K − S, 0). Sebelum jatuh tempo, perubahan nilai waktu pada dua opsi kalender dapat berbeda karena sisa waktu dan volatilitasnya berbeda. Secara lokal, perubahan nilai posisi kira-kira ΔV ≈ ΔV<sub>panjang</sub> − ΔV<sub>pendek</sub>. Jika harga aset dan faktor lain tetap, peluruhan kaki pendek yang lebih besar secara absolut daripada peluruhan kaki panjang dapat mendukung posisi bersih. Namun, laju aktual bergantung pada harga aset, tenor, volatilitas, dan kondisi pasar; calendar spread tidak memberikan keuntungan dari peluruhan secara otomatis.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat nilai pasar kedua kaki pada awal periode. 2. Catat nilai keduanya kembali pada akhir periode dengan harga aset serta kondisi lain yang dinyatakan. 3. Hitung perubahan kaki panjang dan kaki pendek secara terpisah. 4. Jumlahkan perubahan nilai posisi sebagai perubahan kaki panjang dikurangi perubahan kaki pendek, lalu pisahkan hasil tersebut dari debit awal.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Calendar call mula-mula memiliki nilai kaki panjang 6,00 dan kaki pendek 2,00, sehingga posisi bernilai 6,00 − 2,00 = 4,00 per saham. Setelah waktu berlalu, dengan asumsi yang diberikan harga aset dan volatilitas tetap, nilai kaki panjang turun menjadi 5,70 dan kaki pendek menjadi 1,35. Perubahan kaki panjang = 5,70 − 6,00 = −0,30; perubahan kaki pendek = 1,35 − 2,00 = −0,65. Perubahan nilai posisi = −0,30 − (−0,65) = +0,35 per saham. Nilai posisi baru = 5,70 − 1,35 = 4,35, konsisten dengan kenaikan 0,35. <strong>Jawaban:</strong> nilai posisi bertambah 0,35 per saham dalam skenario ini; hasil tersebut berlaku untuk perubahan yang dinyatakan, bukan jaminan hasil umum. <strong>Latihan inti:</strong> Nilai awal kaki panjang 8,10 dan pendek 3,40; kemudian masing-masing menjadi 7,85 dan 2,90. Hitung perubahan nilai calendar spread per saham.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menghitung Greeks secara rinci atau menurunkan rumus Black–Scholes kontinu; keduanya menjadi cakupan Buku 30. Peluruhan waktu bukan ukuran risiko portofolio, yang menjadi cakupan Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menerangkan mekanisme yang mendasari pemilihan kondisi pasar pada subbab C dan menyediakan cara membandingkan nilai posisi pada subbab D. Rujukan utama: Perilaku opsi terhadap waktu dan strategi calendar dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap opsi pendek selalu kehilangan nilai lebih cepat daripada opsi panjang tidak berlaku untuk semua harga aset dan kondisi pasar; verifikasi perubahan nilai kedua kaki secara terpisah. Menyamakan perubahan nilai posisi dengan laba bersih juga mengabaikan debit awal; bandingkan nilai posisi dengan biaya awal.</p>

</details>

<details>
<summary><h3>C. Kondisi pasar ideal saat harga mendekati strike</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa harga aset di sekitar strike sering menjadi skenario yang diinginkan untuk calendar spread standar menjelang jatuh tempo opsi pendek. Pembaca dapat mengidentifikasi bahwa hasil tetap bergantung pada tenor panjang, volatilitas, dan pergerakan harga.</p>

<h4>Poin bahasan</h4>
<p>Untuk calendar call atau put standar yang dibeli dengan debit, posisi sering dirancang agar harga aset berada dekat K ketika opsi pendek mendekati jatuh tempo. Dalam keadaan itu, opsi pendek dapat memiliki nilai intrinsik kecil, sedangkan opsi panjang masih memiliki sisa waktu dan dapat mempertahankan nilai waktu. Untuk call dengan S dekat K, nilai intrinsik max(S − K, 0) kecil; untuk put, max(K − S, 0) kecil. Ini adalah skenario pasar yang diharapkan, bukan batas jaminan keuntungan atau aturan bahwa posisi selalu memuncak tepat pada K. Pergerakan harga yang menjauh dari strike, perubahan volatilitas, serta waktu yang tersisa dapat mengubah nilai posisi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan strike dan harga aset saat ini. 2. Tentukan jarak harga terhadap strike, misalnya |S − K|. 3. Pada tanggal sebelum jatuh tempo pendek, nilai kaki pendek dan opsi panjang secara terpisah. 4. Bandingkan nilai bersih dengan debit awal dan uji juga skenario harga di atas serta di bawah strike.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk calendar call berstrike 100, andaikan pada hari sebelum jatuh tempo pendek S = 100, nilai call pendek 0,30, dan nilai call panjang 5,10. Nilai posisi = 5,10 − 0,30 = 4,80 per saham. Jika debit awal 4,20, laba-rugi saat itu = 4,80 − 4,20 = 0,60 per saham, sebelum biaya. Sebagai pembanding pada skenario harga lain, andaikan S = 105 dan harga pasar kedua opsi masing-masing 5,00 untuk call panjang dan 5,20 untuk call pendek; nilai posisi = 5,00 − 5,20 = −0,20, sehingga laba-rugi terhadap debit 4,20 = −4,40 per saham. Angka premi pada kedua skenario adalah asumsi pasar, bukan hasil rumus yang diturunkan di sini. <strong>Jawaban:</strong> pada S = 100, posisi bernilai 4,80 dan laba-rugi 0,60 per saham; pada skenario S = 105, nilai posisi −0,20 dan laba-rugi −4,40 per saham. <strong>Latihan inti:</strong> Untuk calendar put berstrike 50, nilai kaki panjang 3,60 dan kaki pendek 0,45 saat S = 50; debit awal 2,80. Hitung nilai posisi dan laba-rugi per saham.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menjanjikan profit maksimum pada strike atau menyajikan rumus payoff dasar sebagai pengganti nilai pasar opsi sebelum jatuh tempo. Payoff dasar dibahas dalam Buku 27; valuasi binomial dalam Buku 29 dan Black–Scholes kontinu dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menggunakan struktur pada subbab A dan mekanisme peluruhan pada subbab B. Pengujian beberapa harga aset secara sistematis dilanjutkan pada perbandingan profil di subbab D. Rujukan utama: Strategi calendar dan pengaruh harga aset terhadap opsi dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Mengira harga yang tepat di strike menjamin laba mengabaikan debit awal dan nilai pasar kedua kaki; hitung nilai bersih lalu kurangi debit. Menganggap satu skenario harga cukup untuk menggambarkan risiko juga keliru; bandingkan skenario di sekitar dan di luar strike.</p>

</details>

<details>
<summary><h3>D. Contoh perbandingan profil sebelum jatuh tempo pertama</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan nilai dan laba-rugi calendar spread pada beberapa harga aset sebelum opsi pendek jatuh tempo. Pembaca dapat menyatakan asumsi harga pasar opsi yang digunakan dan tidak memperlakukan tabel skenario sebagai profil pasti.</p>

<h4>Poin bahasan</h4>
<p>Sebelum T<sub>1</sub>, laba-rugi per unit posisi pada harga aset S adalah V(S,t) − D, dengan V(S,t) = nilai opsi panjang − nilai opsi pendek dan D = debit awal. V adalah nilai pasar bersih pada waktu t, bukan hanya payoff intrinsik; kedua opsi masih dapat memiliki nilai waktu. Perbandingan pada beberapa S hanya bermakna bila waktu evaluasi dan asumsi premi tiap kaki dinyatakan. Untuk kontrak berpengali M, laba-rugi per pasangan kontrak = M[V(S,t) − D], dengan asumsi satu kontrak panjang dan satu kontrak pendek.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat debit awal D. 2. Pilih satu waktu evaluasi sebelum T<sub>1</sub> dan beberapa harga aset. 3. Untuk setiap harga, masukkan nilai pasar kedua opsi pada waktu yang sama. 4. Hitung V = nilai panjang − nilai pendek, lalu laba-rugi = V − D; kalikan pengali kontrak bila menghitung nilai kontrak.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Calendar call berstrike 100 dibuka dengan debit 4,00 per saham. Pada satu waktu sebelum jatuh tempo pendek, gunakan asumsi nilai pasar berikut: saat S = 95, call panjang 2,50 dan call pendek 0,20; saat S = 100, call panjang 5,00 dan call pendek 0,70; saat S = 105, call panjang 8,00 dan call pendek 5,30. Untuk S = 95, V = 2,50 − 0,20 = 2,30 dan laba-rugi = 2,30 − 4,00 = −1,70. Untuk S = 100, V = 5,00 − 0,70 = 4,30 dan laba-rugi = 4,30 − 4,00 = +0,30. Untuk S = 105, V = 8,00 − 5,30 = 2,70 dan laba-rugi = 2,70 − 4,00 = −1,30. <strong>Jawaban:</strong> laba-rugi berturut-turut pada S = 95, 100, dan 105 adalah −1,70, +0,30, dan −1,30 per saham; untuk pengali 100 hasilnya −170, +30, dan −130. <strong>Latihan inti:</strong> Debit awal calendar spread adalah 3,60. Sebelum jatuh tempo pendek, pada S = 40 nilai opsi panjang 4,80 dan pendek 1,50; pada S = 45 nilainya 7,10 dan 4,20. Hitung laba-rugi per saham pada kedua harga.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini menggunakan premi pasar hipotetis yang dinyatakan, bukan menghitung premi dari model valuasi. Valuasi binomial berada dalam Buku 29, rumus Black–Scholes kontinu dan Greeks rinci dalam Buku 30, sedangkan pengukuran risiko portofolio dalam Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini menggabungkan struktur calendar pada subbab A, peluruhan waktu pada subbab B, dan kondisi harga dekat strike pada subbab C. Hasil perbandingan harus dibaca bersama risiko volatilitas antar-tenor pada subbab E. Rujukan utama: Kerangka strategi opsi dan pembacaan nilai posisi merujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menghitung laba-rugi dengan mengurangkan nilai opsi pendek dari debit terbalik menghasilkan tanda yang salah; gunakan V = panjang − pendek, lalu V − D. Menganggap angka skenario sebagai hasil yang pasti juga keliru; pastikan semua premi dinyatakan sebagai asumsi atau kuotasi pasar pada waktu yang sama.</p>

</details>

<details>
<summary><h3>E. Risiko perubahan volatilitas antar dua tenor berbeda</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi bahwa perubahan volatilitas dapat memengaruhi opsi panjang dan pendek dengan besaran berbeda. Pembaca dapat menghitung perubahan nilai bersih dari perubahan nilai kedua kaki yang diberikan tanpa menganggap arah pengaruhnya selalu sama.</p>

<h4>Poin bahasan</h4>
<p>Opsi dengan tenor berbeda dapat merespons perubahan volatilitas secara berbeda; karena itu, perubahan nilai calendar spread adalah perubahan nilai opsi panjang dikurangi perubahan nilai opsi pendek. Secara pendekatan lokal, ΔV ≈ ΔV<sub>panjang</sub> − ΔV<sub>pendek</sub>; tanda hasilnya bergantung pada perubahan tiap kaki. Perubahan volatilitas dapat pula berbeda antar-tenor, misalnya volatilitas tenor pendek berubah sementara tenor panjang tetap, atau sebaliknya. Risiko ini tidak dihilangkan oleh kesamaan strike dan jenis opsi. Penilaian numerik berikut menggunakan perubahan nilai pasar yang diasumsikan, bukan sensitivitas yang dihitung dari model.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat nilai pasar awal setiap kaki. 2. Nyatakan skenario perubahan volatilitas untuk tenor pendek dan panjang. 3. Gunakan perubahan nilai pasar tiap kaki yang sesuai dengan skenario tersebut. 4. Hitung ΔV = ΔV<sub>panjang</sub> − ΔV<sub>pendek</sub> dan tambahkan ke nilai posisi awal; bandingkan nilai baru dengan debit awal untuk memperoleh laba-rugi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Calendar spread memiliki nilai awal 4,00 per saham dan debit awal 3,50. Dalam skenario perubahan volatilitas antar-tenor, andaikan nilai opsi panjang naik 0,60, sedangkan nilai opsi pendek naik 0,90. Perubahan posisi = +0,60 − (+0,90) = −0,30. Nilai posisi baru = 4,00 − 0,30 = 3,70; laba-rugi terhadap debit awal = 3,70 − 3,50 = +0,20 per saham. Dalam skenario lain, jika opsi panjang naik 0,80 dan opsi pendek turun 0,10, perubahan posisi = +0,80 − (−0,10) = +0,90. <strong>Jawaban:</strong> skenario pertama menurunkan nilai posisi 0,30 dan menghasilkan laba-rugi 0,20 per saham; skenario kedua menaikkan nilai posisi 0,90. <strong>Latihan inti:</strong> Nilai posisi awal 5,20 dan debit awal 4,70. Perubahan nilai opsi panjang adalah −0,15, sedangkan perubahan nilai opsi pendek adalah −0,55. Hitung perubahan nilai posisi, nilai posisi baru, dan laba-rugi terhadap debit awal.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menguraikan Greeks rinci atau rumus Black–Scholes kontinu, yang menjadi cakupan Buku 30, dan tidak menghitung ukuran risiko portofolio, yang menjadi cakupan Buku 21. Valuasi binomial menjadi cakupan Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Bagian ini melengkapi pembacaan profil pada subbab D dengan menunjukkan bahwa perubahan harga aset dan berlalunya waktu bukan satu-satunya faktor yang mengubah nilai posisi; perubahan volatilitas pada kedua tenor juga perlu diperhitungkan. Rujukan utama: Risiko opsi, volatilitas, dan strategi calendar dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kenaikan volatilitas selalu menguntungkan calendar spread mengabaikan respons kedua tenor; hitung perubahan tiap kaki secara terpisah. Menggunakan perubahan kaki pendek dengan tanda yang sama seperti posisi short juga dapat membalik hasil; perubahan posisi short adalah negatif dari perubahan nilai opsi yang dijual.</p>

</details>
</details>

<details>
<summary><h2>Bab 12: Batas kerugian, keuntungan, dan titik impas terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan cara menghitung titik impas, keuntungan, dan kerugian strategi opsi pada saat jatuh tempo, dengan asumsi premi dan harga saham dinyatakan per saham. Pembahasan dibatasi pada profil strategi dasar; bab berikutnya menerapkan kerangka tersebut untuk menilai strategi dalam konteks lindung nilai portofolio.</p>

<details>
<summary><h3>A. Menyusun rumus tertutup breakeven per tipe strategi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan titik impas dari laba-rugi pada saat jatuh tempo dan menghitungnya untuk strategi opsi dasar. Pembaca juga dapat mengenali strategi yang titik impasnya tidak dapat diringkas menjadi satu rumus universal.</p>

<h4>Poin bahasan</h4>
<p>Untuk posisi opsi, laba-rugi bersih pada jatuh tempo adalah payoff dikurangi debit awal, atau payoff ditambah kredit awal; semua premi dianggap dibayar atau diterima pada awal transaksi dan bunga diabaikan. Pada posisi saham dengan harga perolehan \(S_0\), biaya efektif saham-plus-opsi adalah \(B=S_0+p-c\), dengan \(p\) premi put yang dibeli dan \(c\) premi call yang dijual. Covered call impas pada \(S_0-c\); protective put impas pada \(S_0+p\). Untuk collar dengan \(K_p\leq K_c\), titik impas berada pada ruas \(S=B\) jika \(K_p\leq B\leq K_c\); jika \(B\) di luar ruas itu, laba-rugi dapat selalu positif atau selalu negatif pada profil yang dibatasi collar, sehingga tidak ada titik impas pada ruas tengah. Bull call spread berstrike \(K_1<K_2\) dan debit \(d\) impas di \(K_1+d\); bear put spread dengan strike sama dan debit \(d\) impas di \(K_2-d\). Butterfly call simetris berstrike \(K_1<K_2<K_3\), jarak sama, dan debit \(d\) impas di \(K_2-d\) dan \(K_2+d\). Box spread standar dengan lebar \(w=K_2-K_1\) memiliki payoff jatuh tempo tetap \(w\), sehingga tidak mempunyai titik impas yang bergantung pada \(S_T\): laba bersihnya \(w-d\). Straddle berstrike \(K\) dengan total premi \(q\) impas di \(K-q\) dan \(K+q\); strangle dengan put \(K_p\), call \(K_c>K_p\), dan total premi \(q\) impas di \(K_p-q\) dan \(K_c+q\). Strip (dua put dan satu call) dengan strike \(K\), total premi \(q\), impas di \(K-q/2\) dan \(K+q\); strap (satu put dan dua call) impas di \(K-q\) dan \(K+q/2\). Calendar spread tidak memiliki rumus titik impas universal sederhana karena nilai opsi berjangka lebih panjang pada saat opsi pendek jatuh tempo bergantung pada sisa waktu dan nilai opsi tersebut. Rumus di atas mengasumsikan jumlah kontrak dan pengali telah dinormalisasi menjadi satu unit per saham, serta tidak memasukkan biaya transaksi, pajak, atau bunga.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan payoff setiap kaki opsi pada jatuh tempo, termasuk jumlah kontraknya. 2. Tambahkan posisi saham bila ada, lalu kurangi debit bersih atau tambahkan kredit bersih. 3. Pecah fungsi laba-rugi menurut wilayah strike, tetapkan laba-rugi sama dengan nol, dan selesaikan hanya pada wilayah yang sesuai. 4. Periksa bahwa hasil berada dalam domain harga saham \(S_T\geq0\).</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli satu call berstrike \(K=100\) dengan premi 7 dan satu put berstrike sama dengan premi 5. Total premi \(q=7+5=12\). Untuk straddle, laba-rugi impas saat \(S_T\leq100\) pada \(100-S_T-12=0\), sehingga \(S_T=88\); saat \(S_T\geq100\), \(S_T-100-12=0\), sehingga \(S_T=112\). <strong>Jawaban:</strong> Titik impas straddle adalah 88 dan 112; laba-rugi bernilai nol pada kedua harga tersebut. <strong>Latihan inti:</strong> Beli call berstrike 50 dan put berstrike 50 dengan total premi 8. Hitung kedua titik impas pada jatuh tempo.</p>

<h4>Batas Cakupan</h4>
<p>Penurunan payoff dasar dan paritas put-call dibahas di Buku 27. Valuasi binomial dibahas di Buku 29, sedangkan rumus Black-Scholes kontinu dan Greeks rinci dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi landasan bagi pembedaan debit-kredit pada Subbab B dan audit grafik payoff pada Subbab E; rumus titik impas yang sama digunakan untuk mengidentifikasi profil risiko di Subbab C. Rujukan utama: Kerangka payoff strategi opsi dan analisis titik impas: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan satu titik impas untuk strategi yang memiliki dua titik impas, seperti straddle; verifikasi dengan menyelesaikan fungsi laba-rugi pada kedua sisi strike. Kesalahan lain adalah memasukkan premi ke strike dengan tanda yang keliru; cek bahwa kenaikan biaya opsi memperlebar jarak titik impas dari daerah payoff puncak.</p>

</details>

<details>
<summary><h3>B. Membedakan strategi debit bersih dan kredit bersih</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan apakah transaksi menghasilkan debit atau kredit bersih dari premi setiap kaki. Pembaca dapat menghitung laba-rugi jatuh tempo dengan tanda kas awal yang konsisten.</p>

<h4>Poin bahasan</h4>
<p>Debit bersih \(D&gt;0\) berarti kas keluar saat pembukaan; laba-rugi jatuh tempo \(=P_T-D\), dengan \(P_T\) payoff bersih semua kaki. Kredit bersih \(C&gt;0\) berarti kas masuk; laba-rugi \(=P_T+C\), dengan payoff kaki jual bernilai negatif bila kewajibannya melampaui payoff kaki beli. Sebagai contoh, bull call spread lazimnya debit: call strike rendah dibeli dan call strike tinggi dijual. Bear call spread lazimnya kredit: call strike rendah dijual dan call strike tinggi dibeli. Sebutan debit atau kredit menerangkan arus kas awal, bukan jaminan bahwa strategi akan untung atau rugi. Untuk satu kontrak dengan pengali \(m\), jumlah kas premi adalah premi per saham dikali \(m\); seluruh payoff harus dikalikan dengan pengali yang sama.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat setiap premi dengan tanda positif untuk penerimaan dan negatif untuk pembayaran. 2. Jumlahkan seluruh arus kas awal; jumlah negatif menunjukkan debit, sedangkan jumlah positif menunjukkan kredit. 3. Hitung payoff jatuh tempo kaki demi kaki dengan tanda posisi beli atau jual. 4. Tambahkan arus kas awal bertanda ke payoff dan cocokkan satuan pengali kontrak.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli call strike 40 dengan premi 6 dan jual call strike 50 dengan premi 2. Debit bersih \(D=6-2=4\). Pada \(S_T=47\), payoff call yang dibeli \(=47-40=7\), sedangkan call yang dijual tidak menghasilkan kewajiban karena \(47&lt;50\). Laba bersih \(=7-4=3\). <strong>Jawaban:</strong> Strategi adalah debit bersih 4 per saham dan menghasilkan laba 3 per saham pada \(S_T=47\). <strong>Latihan inti:</strong> Jual put dengan premi 5 dan beli put lain dengan premi 2. Tentukan debit atau kredit bersih serta jumlahnya per saham.</p>

<h4>Batas Cakupan</h4>
<p>Penentuan harga wajar premi dan valuasi opsi sebelum jatuh tempo berada di luar bab ini; valuasi binomial dibahas di Buku 29 dan Black-Scholes kontinu di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Penetapan tanda arus kas pada subbab ini diperlukan untuk menerapkan rumus titik impas di Subbab A dan menghitung batas risiko maksimum di Subbab C–D. Rujukan utama: Struktur posisi opsi dan penghitungan arus kas strategi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menganggap semua strategi yang menerima kredit pasti berisiko terbatas; risiko ditentukan oleh bentuk payoff, bukan oleh arus kas awal. Verifikasi dengan menghitung payoff ekstrem saat \(S_T=0\) dan saat \(S_T\) meningkat tanpa batas.</p>

</details>

<details>
<summary><h3>C. Identifikasi strategi berisiko terbatas versus tak terbatas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan apakah kerugian maksimum suatu strategi terbatas dan menghitung nilainya dari payoff pada wilayah ekstrem. Pembaca dapat membedakan risiko kerugian yang terbatas dari potensi keuntungan yang tak terbatas.</p>

<h4>Poin bahasan</h4>
<p>Risiko terbatas berarti laba-rugi memiliki batas bawah hingga nilai minimum yang berhingga; risiko tak terbatas berarti potensi kerugian tidak memiliki batas bawah berhingga pada salah satu arah harga. Long call memiliki kerugian maksimum sebesar premi, tetapi potensi keuntungan tak terbatas; short call tanpa lindung nilai berpotensi rugi tak terbatas. Long put memiliki kerugian maksimum sebesar premi, sedangkan short put memiliki kerugian maksimum \(K-\text{premi}\) per saham jika harga saham tidak dapat turun di bawah nol. Debit vertical spread, butterfly, dan box standar memiliki kerugian terbatas karena payoff-nya terbatas. Covered call tetap memiliki risiko penurunan saham yang besar, tetapi untuk saham berharga nonnegatif kerugian maksimumnya terbatas pada basis saham dikurangi kredit call; protective put membatasi kerugian penurunan saham. Collar juga membatasi hasil pada kedua sisi, sedangkan straddle, strangle, strip, dan strap yang dibeli membatasi kerugian pada total premi tetapi memiliki potensi keuntungan naik yang tak terbatas apabila mencakup call beli. Spread kalender memerlukan pemeriksaan payoff pada waktu jatuh tempo yang relevan, bukan sekadar melihat debit awal.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tulis fungsi laba-rugi bersih setiap kaki. 2. Uji batas \(S_T=0\) dan \(S_T\to\infty\), serta setiap strike tempat kemiringan payoff berubah. 3. Cari nilai minimum pada batas dan titik patah. 4. Nyatakan batas kerugian per saham, lalu kalikan dengan jumlah saham atau pengali kontrak.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli call strike 30 dengan premi 4 dan jual call strike 40 dengan premi 1. Debit bersih \(=4-1=3\). Payoff spread maksimum \(=40-30=10\), sehingga laba maksimum \(=10-3=7\); jika \(S_T\leq30\), kedua call tidak bernilai dan rugi \(=3\). <strong>Jawaban:</strong> Risiko terbatas dengan kerugian maksimum 3 per saham; keuntungan maksimum 7 per saham. <strong>Latihan inti:</strong> Beli put strike 25 dengan premi 3. Hitung kerugian maksimum dan payoff bersih jika \(S_T=0\).</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak menghitung probabilitas kerugian atau ukuran risiko portofolio; pengukuran risiko portofolio menjadi materi Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Identifikasi batas pada subbab ini menyediakan nilai penyebut untuk rasio imbal hasil terhadap risiko di Subbab D dan menjadi pemeriksaan ekstrem dalam audit grafik di Subbab E. Rujukan utama: Profil risiko strategi opsi dan batas payoff: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Mengira short put dapat rugi tak terbatas karena harga saham bisa terus turun; harga saham dibatasi bawah oleh nol, sehingga kerugian short put memiliki batas. Sebaliknya, short call tanpa perlindungan dapat rugi tak terbatas karena \(S_T\) tidak memiliki batas atas dalam model payoff.</p>

</details>

<details>
<summary><h3>D. Menentukan rasio imbal hasil terhadap risiko maksimum</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung rasio potensi keuntungan maksimum terhadap kerugian maksimum untuk strategi dengan kedua batas yang terdefinisi. Pembaca dapat menyebutkan kapan rasio tersebut tidak bermakna atau tidak berhingga.</p>

<h4>Poin bahasan</h4>
<p>Untuk profil yang memiliki keuntungan maksimum \(G_{\max}\geq0\) dan kerugian maksimum \(L_{\max}&gt;0\), rasio imbal hasil terhadap risiko maksimum didefinisikan di sini sebagai \(R=G_{\max}/L_{\max}\). Nilai \(R=1\) berarti potensi keuntungan maksimum sama dengan potensi kerugian maksimum; rasio ini bukan probabilitas untung dan tidak memasukkan peluang mencapai tiap hasil. Pada long straddle, keuntungan naik tidak berbatas sehingga rasio dengan penyebut kerugian maksimum berhingga tidak memiliki nilai maksimum berhingga. Jika \(L_{\max}=0\), rasio tidak terdefinisi. Perhitungan harus menggunakan basis yang sama—misalnya per saham—dan mengikutsertakan seluruh premi bersih.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung laba maksimum dari payoff paling menguntungkan dikurangi debit atau ditambah kredit. 2. Hitung kerugian maksimum sebagai nilai mutlak laba-rugi minimum. 3. Pastikan satuan dan pengali kontrak sama. 4. Bagi \(G_{\max}\) dengan \(L_{\max}\), atau nyatakan rasio tak berhingga/tidak terdefinisi jika syaratnya tidak terpenuhi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebuah bull call spread berstrike 50 dan 60 dibuka dengan debit 3 per saham. Payoff maksimum adalah lebar spread \(60-50=10\), sehingga laba maksimum \(=10-3=7\). Kerugian maksimum sama dengan debit, yaitu 3. Maka \(R=7/3=2{,}333\ldots\). <strong>Jawaban:</strong> Rasio keuntungan maksimum terhadap kerugian maksimum adalah \(7:3\), atau sekitar \(2{,}33:1\). <strong>Latihan inti:</strong> Sebuah bear put spread memiliki lebar strike 8 dan debit 2,5 per saham. Hitung keuntungan maksimum, kerugian maksimum, dan rasionya.</p>

<h4>Batas Cakupan</h4>
<p>Rasio ini bukan ukuran risiko probabilistik atau risiko portofolio; pengukuran risiko portofolio dibahas di Buku 21. Valuasi probabilistik opsi tidak dibahas di sini.</p>

<h4>Keterkaitan</h4>
<p>Subbab C menyediakan batas kerugian dan keuntungan yang diperlukan; hasil rasio harus tetap konsisten dengan titik impas pada Subbab A dan bentuk grafik pada Subbab E. Rujukan utama: Perhitungan payoff maksimum dan risiko strategi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Membagi lebar spread dengan debit lalu menyebut hasilnya sebagai rasio keuntungan terhadap risiko; lebar spread adalah payoff maksimum, bukan laba maksimum. Kurangi debit dari payoff maksimum sebelum membagi dengan kerugian maksimum.</p>

</details>

<details>
<summary><h3>E. Audit konsistensi titik impas terhadap grafik payoff</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa titik impas dengan menguji payoff pada wilayah strike dan pada titik tepat di sekitar akar. Pembaca dapat menemukan kesalahan tanda premi atau strike melalui perubahan tanda laba-rugi.</p>

<h4>Poin bahasan</h4>
<p>Grafik payoff jatuh tempo bersifat linear di antara strike; pada setiap wilayah, kemiringan ditentukan oleh jumlah posisi saham atau opsi yang aktif. Titik impas adalah akar fungsi laba-rugi, bukan selalu strike. Audit yang kuat memastikan nilai fungsi tepat nol di akar, kemiringan dan tanda pada kedua sisinya sesuai grafik, serta batas laba-rugi cocok dengan payoff ekstrem. Untuk strategi dua titik impas, fungsi biasanya negatif di antara akar dan positif di luar, atau sebaliknya bergantung pada bentuk transaksi; hal itu harus ditentukan dari substitusi, bukan diasumsikan. Uji harga \(S_T\geq0\) dan gunakan titik uji di setiap ruas yang dipisahkan oleh strike.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Urutkan semua strike dan pecah sumbu harga menjadi ruas. 2. Tulis fungsi laba-rugi pada setiap ruas. 3. Substitusikan kandidat titik impas ke fungsi ruasnya. 4. Uji satu harga di kiri dan kanan akar serta nilai pada strike untuk memastikan tanda dan batas sesuai grafik.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli call strike 50 dengan premi 4. Titik impas yang diusulkan adalah \(50+4=54\). Untuk \(S_T&gt;50\), laba-rugi \(=S_T-50-4\); pada \(S_T=54\), hasilnya \(54-50-4=0\). Pada \(S_T=53\), hasilnya \(-1\); pada \(S_T=55\), hasilnya \(+1\). Untuk \(S_T\leq50\), laba-rugi \(-4\), konsisten dengan grafik. <strong>Jawaban:</strong> Titik impas 54 terverifikasi; laba-rugi berubah dari negatif menjadi positif saat melewati 54. <strong>Latihan inti:</strong> Beli put strike 40 dengan premi 3. Usulkan titik impas, lalu audit dengan menghitung laba-rugi pada \(S_T=36\), 37, dan 38.</p>

<h4>Batas Cakupan</h4>
<p>Audit ini menggunakan payoff pada jatuh tempo dan tidak membahas valuasi opsi sebelum jatuh tempo, sensitivitas Greeks, atau dinamika volatilitas.</p>

<h4>Keterkaitan</h4>
<p>Audit ini memeriksa hasil rumus Subbab A serta perhitungan debit-kredit Subbab B; teknik pemeriksaan ruas juga digunakan dalam latihan pemetaan strategi di Subbab F. Rujukan utama: Penyusunan dan interpretasi payoff strategi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Menerima akar aljabar tanpa memeriksa bahwa akar berada pada ruas yang menghasilkan rumus tersebut; uji akar ke fungsi ruasnya. Kesalahan lain adalah menilai titik impas dari grafik payoff bruto tanpa mengurangkan premi; grafik laba-rugi bersih harus mencakup arus kas awal.</p>

</details>

<details>
<summary><h3>F. Latihan cepat memetakan profil dari spesifikasi kontrak</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengubah spesifikasi strike, premi, dan posisi beli-jual menjadi klasifikasi strategi serta profil laba-rugi. Pembaca dapat merangkum debit atau kredit, titik impas, dan batas hasil untuk strategi spread dasar.</p>

<h4>Poin bahasan</h4>
<p>Spesifikasi kontrak harus mencantumkan jenis opsi, strike, premi, jumlah kontrak, dan posisi long atau short. Untuk bull call spread, call strike rendah dibeli dan call strike tinggi dijual; jika debit \(D\), titik impas \(K_1+D\), rugi maksimum \(D\), dan untung maksimum \(K_2-K_1-D\), dengan \(D\leq K_2-K_1\) untuk debit yang tidak melebihi lebar spread. Untuk bear put spread, put strike tinggi dibeli dan put strike rendah dijual; titik impas \(K_2-D\), rugi maksimum \(D\), dan untung maksimum \(K_2-K_1-D\). Rasio serta titik impas harus dihitung setelah premi bersih, bukan dari strike saja. Kontrak dengan jumlah berbeda perlu dikalikan jumlah kontrak dan pengali sebelum dijumlahkan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi jenis strategi dari kombinasi kaki dan urutan strike. 2. Hitung premi bersih serta klasifikasikan debit atau kredit. 3. Tentukan payoff maksimum dan minimum dari wilayah harga ekstrem. 4. Hitung titik impas, lalu verifikasi dengan satu harga di tiap ruas strike.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli call strike 100 dengan premi 8 dan jual call strike 110 dengan premi 3. Ini bull call spread dengan debit \(D=8-3=5\). Titik impas \(=100+5=105\); rugi maksimum \(=5\); laba maksimum \(=(110-100)-5=5\). Pada \(S_T=105\), payoff call long \(=5\), call short tidak bernilai, sehingga laba bersih \(=5-5=0\). <strong>Jawaban:</strong> Bull call spread debit 5 per saham, titik impas 105, rugi maksimum 5, dan untung maksimum 5 per saham. <strong>Latihan inti:</strong> Beli put strike 80 dengan premi 9 dan jual put strike 70 dengan premi 4. Tentukan jenis spread, debit bersih, titik impas, kerugian maksimum, dan keuntungan maksimum per saham.</p>

<h4>Batas Cakupan</h4>
<p>Latihan ini tidak mengestimasi premi dari harga pasar atau menilai risiko gabungan portofolio. Dasar payoff dan paritas put-call milik Buku 27; pengukuran risiko portofolio milik Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini mengintegrasikan rumus titik impas pada Subbab A, tanda arus kas pada Subbab B, batas risiko pada Subbab C, rasio pada Subbab D, dan audit grafik pada Subbab E. Rujukan utama: Klasifikasi dan payoff spread opsi: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Mengklasifikasikan spread hanya dari call atau put yang digunakan tanpa memperhatikan kaki yang dibeli dan dijual; identifikasi berdasarkan strike dan arah posisi. Untuk memverifikasi hasil, hitung payoff pada harga di bawah strike rendah, di antara kedua strike, dan di atas strike tinggi.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Tabel imbal hasil dan diagram profil strategi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun tabel laba-rugi dan profil strategi dari payoff tiap kaki posisi, dengan fokus pada kombinasi opsi dasar dan tanpa membahas valuasi opsi. Tabel dan pemeriksaan kemiringan yang dibuat di sini menjadi dasar untuk menafsirkan strategi gabungan pada bab berikutnya.</p>

<details>
<summary><h3>A. Memilih rentang grid harga saham jatuh tempo</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memilih grid harga saham jatuh tempo yang mencakup seluruh strike dan wilayah di bawah serta di atasnya. Pembaca juga dapat menjelaskan mengapa titik tepat pada setiap strike diperlukan untuk memeriksa perubahan payoff.</p>

<h4>Poin bahasan</h4>
<p>Misalkan \(S_T\) adalah harga saham saat jatuh tempo dan \(K_1,\ldots,K_n\) adalah strike yang muncul dalam strategi. Grid yang informatif memuat titik di bawah strike terkecil, setiap strike, titik di antara strike yang berurutan, dan titik di atas strike terbesar. Untuk strike 50, 55, dan 60, misalnya, grid \(45,50,52{,}5,55,57{,}5,60,65\) mencakup titik batas dan interval tempat rumus payoff bersifat linear. Jarak grid tidak wajib seragam, tetapi titik-titik harus memenuhi \(S_T\geq 0\), karena harga saham tidak negatif.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat semua strike dari seluruh kaki opsi. 2. Urutkan strike dari yang terkecil hingga terbesar. 3. Pilih sedikitnya satu harga di bawah strike terkecil dan satu di atas strike terbesar. 4. Tambahkan setiap strike secara tepat serta titik antara untuk memperlihatkan perilaku pada tiap interval. 5. Periksa bahwa tidak ada harga grid negatif.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Strategi memiliki strike 50, 55, dan 60. Pilih grid berjarak 2,5 di sekitar strike, dengan batas luar 45 dan 65. Gridnya adalah \(45, 50, 52{,}5, 55, 57{,}5, 60, 65\). Titik 50, 55, dan 60 tepat pada strike; 52,5 dan 57,5 berada di antara strike berurutan; 45 dan 65 menunjukkan wilayah luar. Semua harga tidak negatif. <strong>Jawaban:</strong> Grid yang dipilih adalah \(45, 50, 52{,}5, 55, 57{,}5, 60, 65\). <strong>Latihan inti:</strong> Untuk strike 90, 100, dan 110, buat grid dengan titik batas 80 dan 120, semua strike, serta titik tengah pada setiap interval antarkstrike.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penentuan harga wajar opsi atau probabilitas harga saham mencapai suatu titik. Valuasi binomial termasuk cakupan Buku 29, sedangkan rumus Black–Scholes kontinu termasuk cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Grid yang dipilih di sini menjadi masukan untuk menghitung payoff setiap kaki pada Subbab B, lalu untuk menjumlahkan laba-rugi strategi pada Subbab C. Rujukan utama: Penyusunan tabel payoff opsi dan penggunaan harga saham jatuh tempo sebagai masukan analisis strategi dibahas dalam kerangka instrumen derivatif pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah hanya memilih harga di sekitar harga saham saat ini dan melewatkan strike. Verifikasi grid dengan mencocokkan daftar titiknya terhadap seluruh strike yang tercantum dalam posisi.</p>

</details>

<details>
<summary><h3>B. Menghitung payoff setiap kaki posisi secara terpisah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung payoff jatuh tempo setiap kaki opsi secara mandiri pada harga saham tertentu. Pembaca dapat membedakan payoff kontrak dari premi dan laba-rugi bersih posisi.</p>

<h4>Poin bahasan</h4>
<p>Untuk satu unit opsi beli, payoff pemegang saat jatuh tempo adalah \(\max(S_T-K,0)\); untuk satu unit opsi jual, payoff pemegang adalah \(\max(K-S_T,0)\). Penjual opsi memiliki payoff kontrak berlawanan tanda, sehingga payoff opsi beli yang dijual adalah \(-\max(S_T-K,0)\), sedangkan payoff opsi jual yang dijual adalah \(-\max(K-S_T,0)\). Rumus ini menyatakan payoff pada jatuh tempo, tidak termasuk premi. Jika kuantitas kaki \(q_i\) ditetapkan positif untuk posisi beli dan negatif untuk posisi jual, payoff kaki opsi beli dapat ditulis \(q_i\max(S_T-K_i,0)\); bentuk serupa berlaku untuk opsi jual.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat jenis opsi, posisi beli atau jual, strike, kuantitas, dan premi tiap kaki. 2. Masukkan \(S_T\) ke rumus payoff yang sesuai. 3. Terapkan tanda negatif untuk kaki jual. 4. Catat hasil tiap kaki dalam kolom terpisah. 5. Jangan mencampur payoff dengan arus premi sebelum semua kaki dihitung.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Posisi terdiri atas satu opsi beli saham dengan \(K=100\), dibeli dengan premi 6, dan satu opsi jual dengan \(K=95\), dijual dengan premi 4. Pada \(S_T=90\), payoff opsi beli adalah \(\max(90-100,0)=0\). Payoff opsi jual yang dijual adalah \(-\max(95-90,0)=-5\). Arus premi bersih saat pembukaan adalah \(-6+4=-2\), sehingga laba-rugi total pada jatuh tempo adalah \(0-5-2=-7\). <strong>Jawaban:</strong> Payoff kaki opsi beli \(=0\), payoff kaki opsi jual \(=-5\), dan laba-rugi total setelah premi \(=-7\). <strong>Latihan inti:</strong> Hitung payoff masing-masing kaki pada \(S_T=105\) untuk satu opsi beli \(K=100\) yang dibeli dan satu opsi jual \(K=95\) yang dijual. Premi tidak perlu dimasukkan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menguraikan paritas put-call, yang termasuk cakupan Buku 27, atau metode valuasi binomial, yang termasuk cakupan Buku 29. Pembahasan juga tidak mencakup Greeks rinci yang menjadi cakupan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Hasil per kaki dari subbab ini dijumlahkan bersama arus premi pada Subbab C. Aturan tanda dan pemisahan payoff dari premi juga digunakan dalam contoh strategi tiga kaki pada Subbab E. Rujukan utama: Definisi payoff opsi beli dan opsi jual serta perbedaan posisi pemegang dan penjual menjadi materi dasar dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah memberi payoff positif kepada penjual opsi saat opsi dieksekusi terhadap posisinya. Verifikasi tanda dengan membalik tanda payoff pemegang: posisi jual harus memiliki payoff kontrak yang berlawanan.</p>

</details>

<details>
<summary><h3>C. Menjumlahkan laba bersih setelah dikurangi total premi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung laba-rugi bersih jatuh tempo dari beberapa kaki opsi dengan memasukkan premi secara konsisten. Pembaca dapat membedakan debit bersih saat pembukaan dari payoff gabungan saat jatuh tempo.</p>

<h4>Poin bahasan</h4>
<p>Untuk setiap kaki \(i\), misalkan \(P_i(S_T)\) adalah payoff jatuh temponya dan \(c_i\) adalah premi per unit yang dibayar saat membeli atau diterima saat menjual. Dengan \(q_i>0\) untuk posisi beli dan \(q_i<0\) untuk posisi jual, laba-rugi bersih sebelum biaya transaksi dan bunga adalah \(\Pi(S_T)=\sum_i q_iP_i(S_T)-\sum_i q_ic_i\). Nilai \(\sum_i q_ic_i\) positif berarti debit bersih yang dibayar saat pembukaan; nilai negatif berarti kredit bersih yang diterima. Rumus ini mengasumsikan kuantitas dan pengali kontrak telah dinyatakan dalam satuan yang konsisten.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung payoff jatuh tempo setiap kaki. 2. Kalikan setiap payoff dengan kuantitas posisi. 3. Hitung premi bersih dengan konvensi tanda yang sama. 4. Kurangi debit premi bersih dari jumlah payoff, atau tambahkan kredit bersih yang diterima. 5. Periksa tanda dan satuan hasil akhir.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli satu opsi beli \(K=100\) dengan premi 8 dan jual satu opsi beli \(K=110\) dengan premi 3. Debit premi bersih adalah \(8-3=5\). Pada \(S_T=105\), payoff opsi beli pertama \(=\max(105-100,0)=5\), sedangkan payoff opsi beli yang dijual \(=-\max(105-110,0)=0\). Laba-rugi bersih \(=5+0-5=0\). Sebagai pemeriksaan tambahan pada \(S_T=115\), payoff gabungan \(=15-5=10\), sehingga laba-rugi bersih \(=10-5=5\). <strong>Jawaban:</strong> Pada \(S_T=105\), laba-rugi bersih \(=0\); pada \(S_T=115\), laba-rugi bersih \(=5\). <strong>Latihan inti:</strong> Beli satu opsi beli \(K=50\) dengan premi 4 dan jual satu opsi beli \(K=60\) dengan premi 1. Hitung laba-rugi bersih ketika \(S_T=55\).</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan di sini mengabaikan komisi, pajak, biaya pendanaan, dan bunga atas premi. Analisis risiko portofolio secara agregat termasuk cakupan Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Perhitungan laba bersih pada subbab ini melengkapi tabel payoff yang dibangun pada Subbab A dan B. Sesudahnya, Subbab D memeriksa perubahan kemiringan payoff di strike. Rujukan utama: Perhitungan nilai strategi gabungan dari payoff kontrak dan premi selaras dengan pembahasan pasar derivatif dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering muncul adalah mengurangkan premi untuk posisi jual, padahal premi itu diterima dan menjadi kredit. Verifikasi arus kas pembukaan: pembelian adalah arus keluar, sedangkan penjualan adalah arus masuk.</p>

</details>

<details>
<summary><h3>D. Verifikasi perubahan kemiringan tepat di setiap strike</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan kemiringan profil payoff pada setiap interval harga saham dan memverifikasi perubahan kemiringan di setiap strike. Pembaca dapat memakai perhitungan selisih antarbaris tabel untuk menguji profil strategi.</p>

<h4>Poin bahasan</h4>
<p>Di antara dua strike berurutan, payoff opsi biasa merupakan fungsi linear terhadap \(S_T\), sehingga kemiringan dapat dihitung sebagai perubahan payoff dibagi perubahan harga. Pada strike, kemiringan satu sisi dapat berubah; tepat di titik tersebut, turunan biasa mungkin tidak terdefinisi. Untuk butterfly berupa beli satu opsi beli \(K=90\), jual dua opsi beli \(K=100\), dan beli satu opsi beli \(K=110\), payoff gabungan adalah \(\max(S_T-90,0)-2\max(S_T-100,0)+\max(S_T-110,0)\). Kemiringannya berturut-turut \(0,+1,-1,0\) pada interval yang dipisahkan oleh strike 90, 100, dan 110.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Urutkan strike dan tentukan interval di antaranya. 2. Hitung payoff gabungan pada beberapa titik dalam tiap interval. 3. Hitung perubahan payoff per perubahan \(S_T\) untuk memperoleh kemiringan interval. 4. Bandingkan kemiringan sebelum dan sesudah setiap strike. 5. Pastikan perubahan tersebut sesuai dengan jumlah dan jenis kaki yang strike-nya berada pada titik itu.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk butterfly dengan strike 90, 100, dan 110, payoff gabungan pada \(S_T=95\) adalah \(5-0+0=5\); pada 100 adalah \(10-0+0=10\); pada 105 adalah \(15-2(5)+0=5\); dan pada 115 adalah \(25-2(15)+5=0\). Kemiringan dari 95 ke 100 adalah \((10-5)/(100-95)=+1\); dari 100 ke 105 adalah \((5-10)/5=-1\); dari 105 ke 115 adalah \((0-5)/10=-0{,}5\). Nilai terakhir melintasi strike 110, sehingga bukan kemiringan satu interval. Pada interval 110 hingga 115, payoff tetap 0 dan kemiringannya 0. Jadi perubahan kemiringan di strike 90 adalah \(0\) menjadi \(+1\), di 100 adalah \(+1\) menjadi \(-1\), dan di 110 adalah \(-1\) menjadi \(0\). <strong>Jawaban:</strong> Kemiringan per interval adalah \(0,+1,-1,0\); perubahan pada strike 90, 100, dan 110 terverifikasi. <strong>Latihan inti:</strong> Untuk posisi beli satu opsi beli \(K=50\) dan jual satu opsi beli \(K=60\), tentukan kemiringan payoff pada interval \(S_T&lt;50\), \(50&lt;S_T&lt;60\), dan \(S_T&gt;60\).</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini memeriksa payoff dan kemiringan, bukan sensitivitas nilai opsi sebelum jatuh tempo. Greeks rinci termasuk cakupan Buku 30; valuasi binomial termasuk cakupan Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan kemiringan melengkapi penjumlahan laba-rugi pada Subbab C dengan uji bentuk profil. Metode yang sama digunakan untuk membaca perubahan pada tabel strategi tiga kaki di Subbab E. Rujukan utama: Representasi payoff opsi dan kombinasi posisi sebagai fungsi harga saham jatuh tempo dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah menghitung kemiringan memakai dua titik yang melintasi lebih dari satu strike. Verifikasi dengan memilih titik pada satu interval saja; kemiringan satu sisi tepat di strike diperoleh dari interval sebelum dan sesudahnya secara terpisah.</p>

</details>

<details>
<summary><h3>E. Contoh tabel lengkap strategi gabungan tiga kaki</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun tabel yang memisahkan payoff setiap kaki, payoff gabungan, premi bersih, dan laba-rugi bersih pada beberapa harga jatuh tempo. Pembaca dapat memverifikasi titik impas dan bentuk profil strategi dari tabel tersebut.</p>

<h4>Poin bahasan</h4>
<p>Strategi tiga kaki dapat diringkas dengan satu baris untuk setiap \(S_T\) dan satu kolom untuk payoff tiap kaki. Sebagai contoh, strip terdiri atas beli dua opsi jual dan beli satu opsi beli dengan strike sama \(K=100\). Jika premi setiap opsi jual adalah 4 dan premi opsi beli adalah 6, debit bersihnya \(2(4)+6=14\). Payoff gabungan adalah \(2\max(100-S_T,0)+\max(S_T-100,0)\), sedangkan laba-rugi bersih adalah payoff gabungan dikurangi 14. Dengan asumsi satu unit per kontrak dan tanpa biaya lain, titik impas sisi bawah memenuhi \(2(100-S_T)=14\), yaitu \(S_T=93\); titik impas sisi atas memenuhi \(S_T-100=14\), yaitu \(S_T=114\).</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tuliskan jenis, arah, kuantitas, strike, dan premi tiap kaki. 2. Hitung debit atau kredit bersih saat pembukaan. 3. Untuk setiap harga grid, hitung payoff setiap kaki secara terpisah. 4. Jumlahkan payoff dan masukkan arus premi untuk memperoleh laba-rugi bersih. 5. Uji tabel terhadap titik impas dan perubahan kemiringan di strike.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Strip terdiri atas dua opsi jual \(K=100\), masing-masing dibeli dengan premi 4, dan satu opsi beli \(K=100\) yang dibeli dengan premi 6. Debit bersih \(=2(4)+6=14\). Tabel berikut mencantumkan payoff opsi jual gabungan, payoff opsi beli, payoff total, dan laba-rugi bersih.<br />
\(S_T=80\): \(40,\ 0,\ 40,\ 26\).<br />
\(S_T=90\): \(20,\ 0,\ 20,\ 6\).<br />
\(S_T=100\): \(0,\ 0,\ 0,\ -14\).<br />
\(S_T=110\): \(0,\ 10,\ 10,\ -4\).<br />
\(S_T=120\): \(0,\ 20,\ 20,\ 6\).<br />
Sebagai pemeriksaan, laba-rugi bersih pada \(S_T=93\) adalah \(2(100-93)-14=14-14=0\); pada \(S_T=114\) adalah \(114-100-14=0\). <strong>Jawaban:</strong> Debit bersih \(=14\); laba-rugi pada harga grid 80, 90, 100, 110, dan 120 berturut-turut \(26, 6, -14, -4,\) dan \(6\); titik impasnya \(S_T=93\) dan \(S_T=114\). <strong>Latihan inti:</strong> Susun tabel payoff per kaki dan laba-rugi bersih pada \(S_T=40, 50, 60, 70\) untuk strategi beli dua opsi jual \(K=60\), premi masing-masing 3, dan beli satu opsi beli \(K=60\), premi 5. Tentukan pula dua titik impasnya.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini hanya menghitung payoff jatuh tempo dan premi yang telah diberikan, bukan menentukan premi melalui model valuasi. Paritas put-call termasuk cakupan Buku 27, valuasi binomial Buku 29, rumus Black–Scholes kontinu dan Greeks rinci Buku 30, serta pengukuran risiko portofolio Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Contoh ini menerapkan pemilihan grid pada Subbab A, pemisahan payoff kaki pada Subbab B, penjumlahan laba-rugi pada Subbab C, dan pemeriksaan perubahan kemiringan pada Subbab D. Tabel semacam ini membantu pembaca menilai bentuk hasil strategi sebelum mempelajari penerapan lindung nilai portofolio lebih lanjut. Rujukan utama: Konstruksi posisi opsi gabungan dan evaluasi payoff pada jatuh tempo sejalan dengan pembahasan strategi derivatif dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menghitung dua opsi jual sebagai satu kontrak atau mengurangkan premi hanya satu kali. Verifikasi kuantitas dengan menghitung debit \(2(4)+6=14\), lalu periksa setiap baris tabel terhadap rumus payoff dan kurangi debit yang sama.</p>

</details>
</details>

<details>
<summary><h2>Bab 14: Biaya premi, biaya transaksi, dan efek pengali kontrak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana ukuran kontrak, spread bid-ask, komisi, dan biaya pinjam saham mengubah arus kas serta hasil bersih strategi opsi dan lindung nilai dasar. Fokusnya adalah perhitungan biaya transaksi, bukan valuasi opsi; bab berikutnya dapat menggunakan hasil bersih ini untuk membandingkan strategi secara lebih utuh.</p>

<details>
<summary><h3>A. Dampak ukuran kontrak standar (100 lembar) terhadap kas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengubah premi per lembar menjadi arus kas per kontrak dengan pengali 100 dan membedakan arus kas opsi dari kas pembelian saham.</p>

<h4>Poin bahasan</h4>
<p>Untuk kontrak standar opsi saham yang mewakili 100 lembar, premi per lembar <em>p</em> menghasilkan pembayaran atau penerimaan premi sebesar 100 × <em>p</em> per kontrak. Jika posisi opsi terdiri atas <em>n</em> kontrak, nilai totalnya 100 × <em>p</em> × <em>n</em>. Pengali 100 berlaku pada kontrak standar yang tidak mengalami penyesuaian; kontrak yang disesuaikan dapat memiliki deliverable berbeda. Pada covered call, misalnya, pembelian 100 saham dan penjualan satu kontrak call menghasilkan arus kas saham sebesar 100 × harga saham dan penerimaan premi sebesar 100 × premi per lembar, sebelum biaya lain.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa jumlah lembar yang diwakili kontrak. 2. Kalikan premi per lembar dengan pengali kontrak dan jumlah kontrak. 3. Hitung terpisah kas untuk saham, premi, dan biaya transaksi. 4. Verifikasi tanda arus kas: premi yang diterima merupakan kas masuk, sedangkan premi yang dibayar merupakan kas keluar.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli 100 saham pada harga $50 per saham dan menjual satu call standar dengan premi $2,40 per lembar. Kas untuk saham = 100 × $50 = $5.000. Premi yang diterima = 100 × $2,40 = $240. Arus kas bersih awal sebelum biaya lain = $5.000 − $240 = $4.760. <strong>Jawaban:</strong> Investor mengeluarkan kas bersih awal $4.760 dan memiliki 100 saham serta kewajiban dari satu call. <strong>Latihan inti:</strong> Satu kontrak put standar dijual dengan premi $1,75 per lembar. Berapa premi yang diterima sebelum biaya transaksi?</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas payoff dasar opsi atau paritas put-call; materi tersebut termasuk Buku 27. Penyesuaian kontrak akibat aksi korporasi juga tidak dihitung secara terperinci.</p>

<h4>Keterkaitan</h4>
<p>Pengali kontrak menjadi dasar penghitungan spread bid-ask dan komisi pada Subbab B serta penghitungan titik impas bersih pada Subbab D. Rujukan utama: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menganggap premi $2,40 berarti biaya $2,40 untuk satu kontrak. Verifikasi dengan mengalikan premi per lembar dengan 100; untuk satu kontrak, nilainya $240.</p>

</details>

<details>
<summary><h3>B. Selisih bid-ask dan komisi pada strategi multi-kaki</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung biaya eksekusi strategi dua kaki berdasarkan sisi bid atau ask yang relevan dan menambahkan komisi per kaki.</p>

<h4>Poin bahasan</h4>
<p>Bid adalah harga yang tersedia bagi penjual, sedangkan ask adalah harga yang diminta penjual. Karena itu, pembelian opsi umumnya dihitung pada ask dan penjualan pada bid; menggunakan harga tengah (mid) untuk semua kaki dapat meremehkan biaya eksekusi. Untuk strategi dengan <em>m</em> kaki, komisi seragam <em>c</em> per kontrak per kaki, dan satu kontrak pada setiap kaki, komisi total = <em>m</em> × <em>c</em>. Premi bersih strategi kredit atau debit dihitung dari arus kas tiap kaki dengan pengali kontrak, lalu komisi ditambahkan sebagai biaya. Asumsi ini mengabaikan slippage tambahan dan perubahan kuotasi selama eksekusi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat apakah setiap kaki dibeli atau dijual. 2. Gunakan ask untuk kaki beli dan bid untuk kaki jual. 3. Kalikan premi bersih per lembar dengan 100 dan jumlah kontrak. 4. Tambahkan komisi semua kaki dengan tanda sebagai biaya. 5. Bandingkan hasilnya dengan estimasi berbasis harga tengah.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sebuah spread terdiri atas pembelian satu call pada ask $4,20 dan penjualan satu call pada bid $2,10. Debit premi berdasarkan kuotasi yang dapat dieksekusi = ($4,20 − $2,10) × 100 = $210. Komisi $0,65 per kontrak per kaki menghasilkan 2 × $0,65 = $1,30. Total debit awal = $210 + $1,30 = $211,30. Jika harga tengah dipakai, estimasi debit premi dapat berbeda dan belum tentu dapat dieksekusi. <strong>Jawaban:</strong> Debit awal termasuk komisi adalah $211,30. <strong>Latihan inti:</strong> Untuk spread dua kaki, beli opsi pada ask $3,60 dan jual opsi pada bid $1,40; komisi $0,75 per kaki. Hitung debit total satu spread sebelum biaya lain.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas konstruksi payoff strategi spread atau paritas put-call; payoff dasar dan paritas menjadi materi Buku 27. Dampak model harga pada opsi tidak dibahas di sini.</p>

<h4>Keterkaitan</h4>
<p>Penghitungan biaya per kaki berlaku bagi strategi multi-kaki, termasuk spread dan collar. Biaya yang dihitung di sini diteruskan ke penghitungan titik impas pada Subbab D dan perbandingan hasil pada Subbab E. Rujukan utama: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah memakai bid untuk pembelian opsi atau ask untuk penjualan, sehingga biaya terlihat lebih kecil. Verifikasi arah transaksi setiap kaki sebelum memilih sisi kuotasi.</p>

</details>

<details>
<summary><h3>C. Pengaruh biaya pinjam saham pada posisi lindung nilai</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung biaya pinjam saham sederhana berdasarkan nilai saham yang dipinjam, tingkat biaya tahunan, dan lama pinjaman dalam hari.</p>

<h4>Poin bahasan</h4>
<p>Posisi jual saham yang digunakan untuk lindung nilai dapat menimbulkan biaya pinjam. Dengan asumsi tingkat tahunan sederhana <em>r</em>, nilai saham pinjaman <em>V</em>, dan basis 360 hari, biaya untuk <em>d</em> hari adalah <em>C</em> = <em>V</em> × <em>r</em> × <em>d</em>/360. Untuk <em>q</em> saham pada harga <em>S</em>, <em>V</em> = <em>q</em> × <em>S</em>. Biaya aktual dapat berubah menurut tingkat pinjaman, ketersediaan saham, dan kebijakan broker; rumus ini mengasumsikan tingkat tetap serta tidak memasukkan dividen atau biaya lain.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan jumlah saham dan harga yang menjadi dasar nilai pinjaman. 2. Ubah tingkat tahunan menjadi desimal. 3. Kalikan nilai pinjaman, tingkat tahunan, dan proporsi hari. 4. Catat biaya sebagai pengurang hasil posisi lindung nilai. 5. Periksa apakah basis hari yang digunakan sesuai dengan ketentuan yang diasumsikan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor meminjam dan menjual 100 saham pada harga $50 per saham selama 30 hari. Biaya tahunan adalah 8% dengan basis 360 hari. Nilai pinjaman = 100 × $50 = $5.000. Biaya pinjam = $5.000 × 0,08 × 30/360 = $33,33 (dibulatkan ke sen). Jika posisi opsi terkait menghasilkan premi $120, hasil setelah biaya pinjam saja = $120 − $33,33 = $86,67, sebelum biaya lain dan perubahan nilai posisi. <strong>Jawaban:</strong> Biaya pinjam saham adalah $33,33; sisa premi setelah biaya tersebut adalah $86,67. <strong>Latihan inti:</strong> Hitung biaya pinjam 200 saham pada harga $30 selama 45 hari dengan tingkat tahunan 6% dan basis 360 hari.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini hanya menghitung biaya pinjam sederhana, bukan seluruh risiko posisi jual saham atau model lindung nilai dinamis. Pengukuran risiko portofolio menjadi materi Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Biaya pinjam merupakan salah satu komponen biaya bersih yang perlu ditambahkan pada strategi lindung nilai. Prinsip pencatatan biaya ini sejalan dengan Subbab D dan E. Rujukan utama: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menghitung biaya berdasarkan harga satu saham, bukan nilai seluruh saham yang dipinjam. Verifikasi bahwa basis perhitungan menggunakan jumlah saham × harga saham.</p>

</details>

<details>
<summary><h3>D. Menghitung titik impas bersih setelah biaya transaksi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan titik impas bersih opsi call beli saat jatuh tempo setelah premi dan biaya transaksi diperhitungkan.</p>

<h4>Poin bahasan</h4>
<p>Untuk satu call beli dengan harga kesepakatan <em>K</em>, premi <em>c</em> per lembar, dan satu kontrak 100 lembar, laba bersih saat jatuh tempo adalah 100 × [max(<em>S</em><sub>T</sub> − <em>K</em>, 0) − <em>c</em>] − <em>F</em>, dengan <em>F</em> sebagai total biaya transaksi dalam dolar dan <em>S</em><sub>T</sub> sebagai harga saham saat jatuh tempo. Jika <em>S</em><sub>T</sub> &gt; <em>K</em>, titik impas bersih memenuhi <em>S</em><sub>T</sub> = <em>K</em> + <em>c</em> + <em>F</em>/100. Rumus ini mengasumsikan premi dan biaya telah diketahui serta tidak memasukkan pajak atau biaya pendanaan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat harga kesepakatan dan premi per lembar. 2. Jumlahkan biaya transaksi dalam dolar. 3. Bagi biaya total dengan 100 untuk memperoleh biaya per lembar. 4. Tambahkan premi dan biaya per lembar ke harga kesepakatan. 5. Uji hasil dengan menghitung laba bersih pada harga saham yang sama dengan titik impas.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli satu call dengan harga kesepakatan $100 dan premi $3,00 per lembar. Total komisi saat pembukaan dan biaya transaksi lain adalah $2,50 per kontrak. Titik impas bersih = $100 + $3,00 + ($2,50/100) = $103,025 per saham. Pemeriksaan: pada harga saham $103,025, payoff = 100 × ($103,025 − $100) = $302,50; biaya premi dan transaksi = 100 × $3,00 + $2,50 = $302,50, sehingga laba bersih nol. <strong>Jawaban:</strong> Titik impas bersih adalah $103,025 per saham, atau sekitar $103,03 jika dibulatkan ke sen. <strong>Latihan inti:</strong> Satu call dengan harga kesepakatan $50 berpremi $2,20 per lembar dan total biaya transaksi $3,00. Tentukan titik impas bersih saat jatuh tempo.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini menghitung titik impas pada jatuh tempo untuk call beli dan tidak membahas harga opsi sebelum jatuh tempo. Payoff dasar opsi menjadi materi Buku 27, sedangkan valuasi binomial menjadi materi Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Pengali kontrak dari Subbab A dan biaya eksekusi dari Subbab B menjadi masukan langsung. Titik impas bersih membantu membandingkan hasil kotor dan bersih pada Subbab E. Rujukan utama: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menambahkan biaya transaksi per kontrak seolah-olah biaya itu berlaku per lembar. Verifikasi dengan membagi total biaya kontrak dengan 100 sebelum menambahkannya ke premi per lembar.</p>

</details>

<details>
<summary><h3>E. Perbandingan profitabilitas kotor versus bersih</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan laba kotor strategi opsi dari laba bersih setelah komisi dan biaya transaksi, lalu menjelaskan pengaruh biaya pada hasil akhir.</p>

<h4>Poin bahasan</h4>
<p>Laba kotor mengukur hasil strategi setelah premi dan payoff posisi diperhitungkan, tetapi sebelum biaya transaksi yang ditentukan. Laba bersih = laba kotor − total biaya transaksi yang relevan. Untuk strategi multi-kaki, biaya perlu dihitung untuk setiap kontrak dan setiap transaksi yang benar-benar terjadi; jika posisi dibiarkan berakhir tanpa transaksi penutupan, tidak ada komisi penutupan yang boleh ditambahkan. Perbandingan harus menggunakan jumlah kontrak, pengali, harga eksekusi, dan asumsi biaya yang sama agar hasil dapat diaudit.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung arus kas premi awal dan payoff saat evaluasi. 2. Jumlahkan keduanya untuk memperoleh laba kotor. 3. Hitung komisi dan biaya transaksi yang benar-benar timbul. 4. Kurangkan seluruh biaya dari laba kotor. 5. Sajikan kedua angka beserta asumsi eksekusi dan waktu pengukuran.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli satu call berharga kesepakatan $100 dengan premi $6 per lembar dan menjual satu call berharga kesepakatan $110 dengan premi $2 per lembar. Debit awal bersih = ($6 − $2) × 100 = $400. Saat jatuh tempo, harga saham $112; payoff bersih kedua call = [($112 − $100) − ($112 − $110)] × 100 = ($12 − $2) × 100 = $1.000. Laba kotor = $1.000 − $400 = $600. Jika komisi pembukaan $1 per kaki dan tidak ada transaksi penutupan, total komisi = 2 × $1 = $2. Laba bersih = $600 − $2 = $598. <strong>Jawaban:</strong> Laba kotor $600 dan laba bersih $598. <strong>Latihan inti:</strong> Pada spread yang sama, jika harga saham saat jatuh tempo $106, hitung payoff, laba kotor, dan laba bersih dengan komisi pembukaan $1 per kaki serta tanpa transaksi penutupan.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini membandingkan biaya dengan hasil strategi pada skenario tertentu, bukan mengukur risiko portofolio atau mengoptimalkan strategi. Pengukuran risiko portofolio termasuk Buku 21; rumus Black-Scholes kontinu dan Greeks rinci termasuk Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Perbandingan ini merangkum penerapan pengali kontrak, spread bid-ask, komisi, biaya pinjam, dan titik impas bersih pada Subbab A–D. Hasilnya dapat digunakan sebagai dasar evaluasi strategi opsi dan lindung nilai dasar. Rujukan utama: [S1], [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum adalah menyebut payoff saat jatuh tempo sebagai laba bersih tanpa mengurangkan debit premi awal dan biaya. Verifikasi dengan menyusun urutan payoff, arus kas premi, lalu biaya transaksi secara terpisah.</p>

</details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan umum dalam merancang strategi opsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan kesalahan hitung, struktur kontrak, dan risiko pelaksanaan pada strategi opsi dasar; fokusnya bukan valuasi opsi atau pengukuran risiko portofolio secara menyeluruh. Benang merahnya adalah mengaudit posisi dan skenario sebelum transaksi, sebagai persiapan untuk pembahasan valuasi opsi pada Bab 29.</p>

<details>
<summary><h3>A. Tertukar tanda posisi panjang dan pendek saat menjumlah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memberi tanda positif pada posisi panjang dan negatif pada posisi pendek, lalu menjumlahkan payoff bersih beberapa kaki strategi. Pembaca juga dapat membedakan payoff saat jatuh tempo dari laba-rugi setelah premi.</p>

<h4>Poin bahasan</h4>
<p>Untuk opsi call pada saat jatuh tempo, payoff per unit bagi posisi panjang adalah \(+\max(S_T-K,0)\), sedangkan bagi posisi pendek adalah \(-\max(S_T-K,0)\); \(S_T\) ialah harga aset pada jatuh tempo dan \(K\) ialah harga pelaksanaan. Payoff put masing-masing adalah \(+\max(K-S_T,0)\) dan \(-\max(K-S_T,0)\). Laba-rugi juga memasukkan premi: premi yang dibayar posisi panjang dikurangkan, sementara premi yang diterima posisi pendek ditambahkan. Rumus ini berlaku untuk payoff pada jatuh tempo, sebelum biaya transaksi, pajak, dan penyesuaian kontrak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat setiap kaki sebagai posisi panjang atau pendek, jumlah kontrak, jenis opsi, dan harga pelaksanaan. 2. Hitung payoff tiap kaki secara terpisah pada harga \(S_T\) yang diuji. 3. Kalikan payoff dengan jumlah kontrak dan pengali kontrak yang sesuai. 4. Jumlahkan payoff bertanda, lalu masukkan premi bertanda untuk memperoleh laba-rugi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil satu call panjang dengan \(K=100\) dan premi 4 per unit, serta dua call pendek dengan \(K=100\) dan premi 2 per unit masing-masing. Abaikan pengali kontrak dan biaya. Jika \(S_T=120\), payoff call panjang adalah \(+(120-100)=+20\), sedangkan payoff dua call pendek adalah \(-2(120-100)=-40\). Payoff bersih \(=20-40=-20\). Arus premi bersih \(=-4+2(2)=0\), sehingga laba-rugi bersih juga \(-20\) per unit ukuran posisi. <strong>Jawaban:</strong> Rugi bersih 20 per unit ukuran posisi. <strong>Latihan inti:</strong> Satu call panjang \(K=50\), premi 6, dan satu call pendek \(K=55\), premi 3. Hitung laba-rugi gabungan saat \(S_T=60\); abaikan pengali dan biaya.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak mengulang uraian lengkap payoff dasar dan paritas put-call yang menjadi cakupan Buku 27, juga tidak membahas valuasi binomial yang menjadi cakupan Buku 29.</p>

<h4>Keterkaitan</h4>
<p>Penandaan posisi adalah prasyarat untuk menghitung premi dan titik impas pada Subbab B, serta untuk mengaudit rasio kaki strategi pada Subbab D dan F. Rujukan utama: Prinsip payoff dan posisi opsi dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Miskonsepsi yang sering terjadi ialah menjumlahkan payoff semua kaki sebagai nilai positif, termasuk kaki pendek. Verifikasi dengan menulis tanda setiap posisi sebelum memasukkan angka, lalu uji satu skenario harga yang membuat opsi berada dalam uang.</p>

</details>

<details>
<summary><h3>B. Mengabaikan total premi pada perhitungan titik impas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung premi bersih strategi multi-kaki dan menentukan titik impas dari payoff jatuh tempo serta arus premi. Pembaca dapat memeriksa apakah titik impas yang diperoleh berada pada wilayah harga yang relevan.</p>

<h4>Poin bahasan</h4>
<p>Untuk bull call spread yang terdiri atas satu call panjang dengan \(K_1\) dan satu call pendek dengan \(K_2>K_1\), premi bersih yang dibayar adalah \(D=c_1-c_2\), dengan \(c_1\) dan \(c_2\) sebagai premi per unit. Jika \(D>0\), titik impas pada jatuh tempo ialah \(S_T=K_1+D\), selama \(K_1<S_T<K_2\). Di bawah \(K_1\), rugi bersih terbatas sebesar \(D\); di atas \(K_2\), laba maksimum per unit adalah \(K_2-K_1-D\). Rumus tersebut mengasumsikan jumlah kontrak sama, kontrak sejenis, dan premi dibayar atau diterima pada awal strategi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Jumlahkan premi yang dibayar dan kurangi premi yang diterima, dengan tanda yang benar. 2. Tuliskan payoff gabungan menurut wilayah harga di bawah, di antara, dan di atas harga pelaksanaan. 3. Samakan laba-rugi dengan nol pada wilayah yang sesuai. 4. Periksa titik impas dengan memasukkannya kembali ke rumus laba-rugi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli satu call \(K_1=50\) dengan premi 7 dan jual satu call \(K_2=60\) dengan premi 3. Premi bersih \(D=7-3=4\). Untuk \(50<S_T<60\), laba-rugi \(=(S_T-50)-4\). Titik impas diperoleh dari \(S_T-50-4=0\), sehingga \(S_T=54\). Pada \(S_T=54\), nilai intrinsik bersih adalah 4 dan setelah dikurangi premi bersih 4, laba-rugi nol. Laba maksimum \(=60-50-4=6\) per unit. <strong>Jawaban:</strong> Titik impas 54; laba maksimum 6 per unit. <strong>Latihan inti:</strong> Beli call \(K=40\) dengan premi 5 dan jual call \(K=48\) dengan premi 2. Tentukan premi bersih, titik impas, dan laba maksimum per unit.</p>

<h4>Batas Cakupan</h4>
<p>Uraian ini menggunakan payoff saat jatuh tempo dan tidak mengembangkan paritas put-call milik Buku 27 atau model valuasi opsi yang dibahas pada Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Perhitungan premi bersih bergantung pada ketepatan tanda posisi di Subbab A. Hasilnya perlu diaudit bersama kesesuaian jumlah dan tanggal kontrak di Subbab D. Rujukan utama: Struktur spread opsi dan perhitungan hasil strategi dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menggunakan hanya premi yang dibayar untuk strategi yang juga menerima premi dari kaki pendek. Verifikasikan premi bersih dengan tabel arus kas awal: premi dibayar bertanda negatif dan premi diterima bertanda positif.</p>

</details>

<details>
<summary><h3>C. Menjual opsi telanjang tanpa memperhitungkan skenario ekstrem</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung laba-rugi posisi opsi telanjang pada skenario harga yang merugikan dan membedakan risiko call pendek dari risiko put pendek. Pembaca dapat menjelaskan mengapa premi yang diterima tidak dengan sendirinya membatasi kerugian.</p>

<h4>Poin bahasan</h4>
<p>Call pendek tanpa kepemilikan aset memiliki laba-rugi per unit \(c-\max(S_T-K,0)\), dengan \(c\) sebagai premi yang diterima; jika harga aset meningkat tanpa batas, kerugian teoretisnya juga tidak terbatas. Put pendek memiliki laba-rugi \(p-\max(K-S_T,0)\); bila harga aset turun hingga nol, kerugian maksimum teoretis per unit adalah \(K-p\), dengan asumsi aset tidak dapat bernilai negatif dan mengabaikan biaya. Perhitungan ini tidak memperhitungkan kebutuhan margin, biaya transaksi, likuiditas, atau perubahan aturan bursa.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan apakah posisi pendek dilindungi oleh aset atau opsi lain. 2. Tetapkan skenario harga ekstrem yang relevan, termasuk kenaikan tajam untuk call pendek dan penurunan menuju nol untuk put pendek. 3. Hitung payoff dan kurangi atau tambahkan premi sesuai tanda posisi. 4. Kalikan hasil dengan ukuran kontrak dan jumlah kontrak, lalu periksa kemampuan menanggung kerugian serta persyaratan margin.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Jual satu call telanjang dengan \(K=100\) dan premi 5 per unit. Jika \(S_T=160\), payoff bagi penjual adalah \(-\max(160-100,0)=-60\) per unit. Setelah premi diterima, laba-rugi \(=5-60=-55\) per unit. Untuk ukuran 100 unit, laba-rugi \(=-55(100)=-5.500\), sebelum biaya. <strong>Jawaban:</strong> Rugi 55 per unit atau 5.500 untuk 100 unit. <strong>Latihan inti:</strong> Jual put telanjang \(K=80\) dengan premi 4 per unit. Hitung laba-rugi per unit dan untuk 100 unit jika \(S_T=50\), sebelum biaya.</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini tidak menetapkan rekomendasi transaksi, ukuran posisi, atau model margin. Pengukuran risiko portofolio merupakan cakupan Buku 21.</p>

<h4>Keterkaitan</h4>
<p>Penilaian skenario ekstrem melengkapi penghitungan payoff di Subbab A dan premi di Subbab B. Pemeriksaan keseluruhan risiko dilanjutkan dalam prosedur audit Subbab F. Rujukan utama: Risiko posisi opsi pendek dan karakter hasil strategi dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Miskonsepsi yang umum adalah menganggap premi sebagai batas kerugian penjual opsi. Verifikasi dengan menghitung payoff pada harga aset yang jauh di atas harga pelaksanaan untuk call pendek atau mendekati nol untuk put pendek.</p>

</details>

<details>
<summary><h3>D. Salah mencocokkan tanggal jatuh tempo atau rasio kontrak</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa kesamaan atau perbedaan jatuh tempo, jumlah kontrak, dan pengali sebelum menjumlahkan kaki strategi. Pembaca dapat mengenali bahwa perbedaan jatuh tempo membuat hasil strategi bergantung pada jalur harga dan nilai opsi yang tersisa.</p>

<h4>Poin bahasan</h4>
<p>Setiap kaki opsi harus dicatat dengan aset acuan, jenis opsi, harga pelaksanaan, tanggal jatuh tempo, jumlah kontrak, dan pengali kontrak. Rasio, misalnya satu opsi panjang terhadap dua opsi pendek, mengubah besar payoff dan dapat mengubah profil risiko. Pada calendar spread, kaki-kaki memiliki harga pelaksanaan yang dapat sama tetapi tanggal jatuh tempo berbeda; payoff jatuh tempo awal saja tidak menentukan laba-rugi akhir strategi karena opsi panjang masih memiliki nilai dan kewajiban posisi pendek dapat berakhir lebih awal. Karena itu, rumus titik impas spread sederhana tidak boleh diterapkan tanpa memeriksa struktur dan waktu tiap kaki.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Cocokkan aset acuan dan spesifikasi kontrak pada setiap kaki. 2. Susun tanggal jatuh tempo secara kronologis. 3. Hitung jumlah unit efektif sebagai jumlah kontrak dikali pengali kontrak. 4. Periksa rasio panjang-pendek dan hitung payoff tiap kaki pada tanggal yang relevan. 5. Tandai kaki yang masih terbuka setelah jatuh tempo kaki lain dan tentukan bagaimana risiko itu akan dikelola.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Seorang investor membeli satu call enam bulan dan menjual dua call satu bulan, semuanya dengan pengali 100. Premi call panjang adalah 12 per unit dan premi tiap call pendek 4 per unit. Arus premi awal bersih \(=-12(100)+2(4)(100)=-1.200+800=-400\), yakni debit 400. Rasio efektifnya satu kontrak panjang terhadap dua kontrak pendek, bukan satu banding satu; pada tanggal jatuh tempo satu bulan, perubahan nilai intrinsik kaki pendek dapat mencapai dua kali perubahan per unit harga di atas harga pelaksanaan, sedangkan call enam bulan belum jatuh tempo. Debit 400 bukan titik impas tetap untuk seluruh strategi karena kaki panjang masih memiliki nilai waktu dan jatuh tempo berbeda. <strong>Jawaban:</strong> Debit awal 400 dan rasio 1:2; titik impas keseluruhan tidak dapat ditentukan hanya dari debit dan payoff pada satu tanggal karena tanggal jatuh tempo kaki berbeda. <strong>Latihan inti:</strong> Beli satu call dengan premi 9 dan jual tiga call dengan premi 2 per unit; pengali setiap kontrak 100. Hitung arus premi bersih awal dan nyatakan apakah berupa debit atau kredit.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak memodelkan nilai opsi yang tersisa pada calendar spread. Valuasi binomial ditangani Buku 29, sedangkan rumus Black–Scholes kontinu dan Greeks rinci ditangani Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan rasio dan tanggal menggunakan penandaan posisi dari Subbab A serta penghitungan arus premi dari Subbab B. Pemeriksaan spesifikasi tersebut menjadi bagian penting audit mandiri pada Subbab F. Rujukan utama: Spesifikasi kontrak dan strategi dengan lebih dari satu kaki dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Miskonsepsi yang sering terjadi ialah menganggap semua kaki berakhir pada tanggal yang sama karena tercatat dalam satu strategi. Verifikasi dengan membuat satu baris per kaki yang memuat tanggal jatuh tempo dan jumlah unit efektif.</p>

</details>

<details>
<summary><h3>E. Mengabaikan risiko assignment awal pada opsi Amerika</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengenali risiko penugasan awal pada opsi Amerika yang dijual dan mengidentifikasi faktor yang perlu diperiksa menjelang tanggal ex-dividen. Pembaca dapat membedakan nilai intrinsik dari nilai ekstrinsik untuk tujuan pemeriksaan, bukan sebagai model valuasi lengkap.</p>

<h4>Poin bahasan</h4>
<p>Opsi Amerika dapat dilaksanakan sebelum jatuh tempo; karena itu, penjualnya dapat terkena assignment sebelum tanggal tersebut. Untuk call, nilai intrinsik adalah \(\max(S-K,0)\), sedangkan nilai ekstrinsik adalah premi opsi dikurangi nilai intrinsik. Call yang berada dalam uang dengan nilai ekstrinsik kecil menjelang pembayaran dividen dapat menghadapi risiko assignment awal, terutama jika dividen yang akan diterima pemegang saham lebih besar daripada nilai ekstrinsik yang dikorbankan. Perbandingan ini merupakan pemeriksaan risiko, bukan jaminan bahwa assignment akan terjadi; ketentuan kontrak, waktu, dan kondisi pasar tetap berpengaruh.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan gaya pelaksanaan opsi dan tanggal jatuh temponya. 2. Untuk call pendek, catat harga aset, harga pelaksanaan, premi opsi, dan nilai intrinsik. 3. Hitung nilai ekstrinsik sebagai premi opsi dikurangi nilai intrinsik. 4. Periksa tanggal ex-dividen dan besar dividen yang diumumkan. 5. Tentukan tindakan sebelum tanggal terkait dengan mempertimbangkan kemungkinan assignment dan kewajiban setelah assignment.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor menjual call Amerika dengan \(S=110\), \(K=100\), dan premi pasar 10,10 per saham. Nilai intrinsik \(=110-100=10\); nilai ekstrinsik \(=10,10-10=0,10\). Jika dividen yang akan dibayarkan adalah 1 per saham, besarnya dividen melampaui nilai ekstrinsik sebesar \(1-0,10=0,90\) per saham. Ini menandakan risiko assignment awal perlu diperiksa, bukan memastikan assignment akan terjadi. <strong>Jawaban:</strong> Nilai intrinsik 10, nilai ekstrinsik 0,10, dan dividen lebih besar 0,90 per saham; posisi call pendek perlu ditinjau sebelum tanggal ex-dividen. <strong>Latihan inti:</strong> Call Amerika pendek memiliki \(S=75\), \(K=70\), dan premi 5,30 per saham. Dividen mendatang 0,50 per saham. Hitung nilai intrinsik dan ekstrinsik, lalu bandingkan nilai ekstrinsik dengan dividen.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menghitung probabilitas assignment atau menilai opsi dengan model. Valuasi binomial merupakan cakupan Buku 29; pembahasan Black–Scholes kontinu dan Greeks rinci berada di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan assignment melengkapi analisis risiko posisi pendek pada Subbab C. Hasil pemeriksaan tanggal dan kewajiban kontrak perlu dicatat dalam audit mandiri Subbab F. Rujukan utama: Gaya pelaksanaan opsi dan risiko terkait opsi Amerika dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Miskonsepsi yang umum ialah menganggap opsi pendek hanya dapat ditugaskan pada jatuh tempo. Verifikasi gaya pelaksanaan pada spesifikasi kontrak dan periksa nilai ekstrinsik serta jadwal dividen untuk opsi Amerika yang dijual.</p>

</details>

<details>
<summary><h3>F. Prosedur audit mandiri sebelum mengeksekusi transaksi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun daftar pemeriksaan yang dapat diulang untuk memvalidasi struktur, premi, payoff, dan risiko pelaksanaan strategi sebelum transaksi. Pembaca dapat menguji hasil strategi pada lebih dari satu skenario harga dan mengidentifikasi informasi kontrak yang masih perlu dikonfirmasi.</p>

<h4>Poin bahasan</h4>
<p>Audit mandiri merangkum unsur yang rawan salah: tanda posisi, jumlah kontrak dan pengali, harga pelaksanaan, premi, tanggal jatuh tempo, gaya pelaksanaan, serta risiko skenario. Untuk saham yang dibeli pada \(S_0\) dan put perlindungan dengan \(K<S_0\) berpremi \(p\), nilai posisi saat jatuh tempo sebelum biaya adalah \(S_T+\max(K-S_T,0)\), sedangkan laba-rugi dibandingkan pengeluaran awal adalah \(S_T+\max(K-S_T,0)-S_0-p\), per saham. Rumus ini mengasumsikan satu saham dipasangkan dengan satu put, jumlah kontrak sesuai pengali, dan tidak memasukkan dividen atau biaya.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tulis tesis dan batas kerugian yang dapat ditanggung. 2. Catat spesifikasi setiap kaki serta pastikan aset acuan, rasio, dan tanggal cocok. 3. Hitung arus premi bersih dan payoff bertanda. 4. Uji sekurang-kurangnya skenario harga turun, tetap, dan naik, termasuk skenario ekstrem yang relevan. 5. Periksa gaya pelaksanaan, kemungkinan assignment, margin, likuiditas, dan biaya. 6. Cocokkan hasil hitung dengan konfirmasi transaksi sebelum mengirim instruksi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli 100 saham seharga 50 per saham dan satu put perlindungan dengan \(K=45\), premi 2 per saham, serta pengali 100. Pengeluaran awal saham \(=100(50)=5.000\); premi put \(=100(2)=200\); total pengeluaran awal \(=5.200\). Jika \(S_T=38\), nilai saham \(=100(38)=3.800\), payoff put \(=100(45-38)=700\), dan nilai gabungan pada jatuh tempo \(=3.800+700=4.500\). Laba-rugi bersih \(=4.500-5.200=-700\), sebelum biaya dan dividen. <strong>Jawaban:</strong> Rugi bersih 700 untuk posisi tersebut pada \(S_T=38\). <strong>Latihan inti:</strong> Beli 100 saham seharga 60 per saham dan satu put \(K=55\) dengan premi 3 per saham, pengali 100. Hitung laba-rugi bersih pada \(S_T=50\), sebelum biaya dan dividen.</p>

<h4>Batas Cakupan</h4>
<p>Audit ini bukan pengganti pengukuran risiko portofolio, yang menjadi cakupan Buku 21. Payoff dasar dan paritas put-call dibahas di Buku 27, valuasi binomial di Buku 29, serta rumus Black–Scholes kontinu dan Greeks rinci di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Prosedur audit menggabungkan penandaan posisi pada Subbab A, pemeriksaan premi pada Subbab B, skenario ekstrem pada Subbab C, pencocokan kontrak pada Subbab D, dan pemeriksaan assignment pada Subbab E. Rujukan utama: Strategi opsi dan ciri kontraknya dibahas dalam [S1] dan [S2]. Perhitungan arus kas dan nilai waktu uang sebagai konteks keuangan didukung oleh [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memeriksa laba-rugi hanya pada harga yang diharapkan dan mengabaikan biaya, pengali, atau tanggal kontrak. Verifikasikan setiap kaki secara terpisah, uji skenario yang merugikan, dan cocokkan semua spesifikasi dengan dokumen kontrak serta konfirmasi transaksi.</p>

</details>
</details>

<details>
<summary><h2>Bab 16: Latihan terarah strategi tunggal dan spread</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih perhitungan hasil strategi opsi tunggal dan spread sederhana untuk perlindungan atau spekulasi terbatas, dengan premi dinyatakan per unit aset dan tanpa biaya transaksi. Pembahasan berfokus pada payoff saat jatuh tempo; bab berikutnya memperluas analisis ke strategi opsi lain dan pengantar lindung nilai portofolio.</p>

<details>
<summary><h3>A. Latihan covered call dan protective put bernilai rupiah</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung laba-rugi saat jatuh tempo untuk covered call dan protective put, termasuk premi, serta membedakan perlindungan nilai dari pembatasan potensi kenaikan.</p>

<h4>Poin bahasan</h4>
<p>Misalkan harga aset saat ini \(S_0\), harga saat jatuh tempo \(S_T\), strike \(K\), premi call \(c\), dan premi put \(p\), semuanya dalam rupiah per unit. Covered call terdiri atas aset dan call yang dijual; laba-ruginya \(S_T-S_0+c-\max(S_T-K,0)\). Protective put terdiri atas aset dan put yang dibeli; laba-ruginya \(S_T-S_0-p+\max(K-S_T,0)\). Rumus ini berlaku untuk posisi satu unit aset dan satu kontrak opsi yang mewakili satu unit; jika kontrak memiliki pengali \(m\), jumlah opsi harus disesuaikan agar unitnya sebanding.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat posisi awal, harga beli aset, strike, dan premi. 2. Hitung nilai intrinsik opsi pada \(S_T\). 3. Jumlahkan laba-rugi aset dan opsi beserta premi. 4. Uji hasil pada harga di bawah, sama dengan, dan di atas strike untuk memeriksa perlindungan atau pembatasan keuntungan.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli aset pada Rp10.000, menjual call strike Rp11.000 dengan premi Rp400, lalu harga jatuh tempo menjadi Rp12.000. Laba aset = Rp12.000 − Rp10.000 = Rp2.000; kewajiban call = max(Rp12.000 − Rp11.000, 0) = Rp1.000; premi diterima = Rp400. Laba bersih = Rp2.000 − Rp1.000 + Rp400 = Rp1.400. <strong>Jawaban:</strong> Laba covered call adalah Rp1.400 per unit. <strong>Latihan inti:</strong> Aset dibeli Rp10.000 dan protective put strike Rp9.500 dibeli dengan premi Rp300. Hitung laba-rugi jika \(S_T=\) Rp8.000.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini tidak mengulang definisi payoff opsi dasar dan paritas put-call, yang menjadi materi Buku 27. Valuasi opsi sebelum jatuh tempo, termasuk model binomial, dibahas dalam Buku 29; rumus Black–Scholes kontinu dan Greeks rinci dibahas dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan payoff opsi dasar sebagai prasyarat. Selanjutnya, Subbab B menggabungkan opsi dengan strike berbeda untuk membentuk spread terarah. Rujukan utama: Strategi opsi dan karakteristik hasilnya dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menganggap premi call yang diterima menghapus seluruh risiko penurunan covered call; premi hanya menjadi penyangga sebesar nominal premi. Verifikasi dengan menguji \(S_T=0\): kerugian covered call tetap besar, sedangkan protective put membatasi kerugian melalui nilai put.</p>

</details>

<details>
<summary><h3>B. Latihan bull spread dan bear spread debit maupun kredit</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan apakah spread merupakan debit atau kredit dan menghitung laba maksimum, rugi maksimum, serta titik impas spread vertikal pada saat jatuh tempo.</p>

<h4>Poin bahasan</h4>
<p>Untuk spread call dengan \(K_1&lt;K_2\), bull call spread membeli call \(K_1\) dan menjual call \(K_2\); debit bersih \(d=c_1-c_2\), laba maksimum \(K_2-K_1-d\), rugi maksimum \(d\), dan titik impas \(K_1+d\). Bear call spread menjual call \(K_1\) dan membeli call \(K_2\); kredit bersih \(q=c_1-c_2\), laba maksimum \(q\), rugi maksimum \(K_2-K_1-q\), dan titik impas \(K_1+q\). Untuk spread put dengan \(K_1&lt;K_2\), bull put spread menjual put \(K_2\) dan membeli put \(K_1\), sedangkan bear put spread membeli put \(K_2\) dan menjual put \(K_1\). Nilai maksimum dan titik impas dihitung dari payoff posisi dikurangi debit atau ditambah kredit; seluruh rumus mengandaikan premi per unit dan opsi dengan unit yang sepadan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tulis setiap kaki sebagai beli atau jual beserta strike dan premi. 2. Hitung debit atau kredit bersih. 3. Hitung payoff bersih pada wilayah \(S_T\) di bawah, di antara, dan di atas kedua strike. 4. Tentukan titik impas dengan menyamakan laba-rugi bersih dengan nol. 5. Pastikan rugi maksimum tidak melebihi lebar strike setelah memperhitungkan premi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Bull call spread membeli call \(K_1=\) Rp10.000 dengan premi Rp700 dan menjual call \(K_2=\) Rp12.000 dengan premi Rp200. Debit bersih = Rp700 − Rp200 = Rp500. Lebar strike = Rp2.000. Laba maksimum = Rp2.000 − Rp500 = Rp1.500; rugi maksimum = Rp500; titik impas = Rp10.000 + Rp500 = Rp10.500. Untuk bear call spread pada strike dan premi yang sama, kredit bersihnya Rp500, laba maksimum Rp500, rugi maksimum Rp2.000 − Rp500 = Rp1.500, dan titik impas Rp10.500. <strong>Jawaban:</strong> Bull call spread memiliki rugi maksimum Rp500 dan laba maksimum Rp1.500; bear call spread memiliki laba maksimum Rp500 dan rugi maksimum Rp1.500. <strong>Latihan inti:</strong> Bear put spread membeli put strike Rp12.000 dengan premi Rp900 dan menjual put strike Rp10.000 dengan premi Rp300. Hitung debit bersih, laba maksimum, rugi maksimum, dan titik impas.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan ini memakai hasil pada jatuh tempo dan tidak memodelkan perubahan nilai spread sebelum jatuh tempo. Valuasi binomial menjadi materi Buku 29, sedangkan Greeks rinci menjadi materi Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab A memperkenalkan posisi opsi tunggal dan aset; subbab ini menggabungkan dua kaki opsi. Subbab C menerapkan logika serupa pada tiga strike. Rujukan utama: Spread opsi dan batas hasilnya dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyebut posisi debit atau kredit hanya dari arah pasar: tentukan dari total premi yang dibayar atau diterima. Periksa hasil pada harga ekstrem; laba atau rugi spread vertikal harus konsisten dengan lebar strike dan premi bersih.</p>

</details>

<details>
<summary><h3>C. Latihan butterfly spread tiga strike</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun butterfly call spread dengan tiga strike berjarak sama dan menghitung debit, laba maksimum, rugi maksimum, serta titik impasnya.</p>

<h4>Poin bahasan</h4>
<p>Butterfly call standar membeli satu call pada \(K_1\), menjual dua call pada \(K_2\), dan membeli satu call pada \(K_3\), dengan \(K_1&lt;K_2&lt;K_3\) serta \(K_2-K_1=K_3-K_2=w\). Debit bersih \(d=c_1-2c_2+c_3\). Jika \(0&lt;d&lt;w\), rugi maksimum adalah \(d\), laba maksimum di \(S_T=K_2\) adalah \(w-d\), dan titik impasnya \(K_1+d\) serta \(K_3-d\). Hasil ini mengasumsikan opsi call sejenis, jatuh tempo sama, dan jumlah unit yang sebanding.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan jarak strike bawah–tengah sama dengan jarak tengah–atas. 2. Kalikan premi call tengah dengan dua karena dua opsi dijual. 3. Hitung debit bersih. 4. Evaluasi payoff pada \(S_T\leq K_1\), \(K_1&lt;S_T&lt;K_2\), \(K_2\leq S_T&lt;K_3\), dan \(S_T\geq K_3\). 5. Kurangi debit untuk memperoleh laba-rugi bersih.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli satu call strike Rp10.000 dengan premi Rp1.200, jual dua call strike Rp12.000 dengan premi masing-masing Rp500, dan beli satu call strike Rp14.000 dengan premi Rp200. Strike berjarak sama, \(w=\) Rp2.000. Debit bersih = Rp1.200 − 2(Rp500) + Rp200 = Rp400. Pada \(S_T=\) Rp12.000, payoff call sebelum premi = Rp2.000 − 2(0) + 0 = Rp2.000, sehingga laba bersih maksimum = Rp2.000 − Rp400 = Rp1.600. Rugi maksimum = Rp400; titik impas = Rp10.000 + Rp400 = Rp10.400 dan Rp14.000 − Rp400 = Rp13.600. <strong>Jawaban:</strong> Debit dan rugi maksimum Rp400; laba maksimum Rp1.600 pada Rp12.000; titik impas Rp10.400 dan Rp13.600. <strong>Latihan inti:</strong> Butterfly call memakai strike Rp20.000, Rp22.000, dan Rp24.000, dengan premi berturut-turut Rp1.000, Rp450, dan Rp150. Hitung debit, laba maksimum, rugi maksimum, dan kedua titik impas.</p>

<h4>Batas Cakupan</h4>
<p>Bahasan dibatasi pada butterfly call standar dengan jarak strike sama dan evaluasi saat jatuh tempo. Harga opsi sebelum jatuh tempo serta sensitivitas terperinci bukan cakupan subbab ini dan dibahas dalam Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab B membangun pemahaman tentang spread dua strike; butterfly menambahkan kaki ketiga dan bobot posisi yang berbeda. Subbab D menggunakan penguraian kaki dan pemeriksaan konsistensi hitungan. Rujukan utama: Strategi kombinasi opsi dan analisis hasilnya dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah melupakan faktor dua pada opsi tengah yang dijual, sehingga debit dan payoff salah. Verifikasi bahwa payoff bruto butterfly tidak melebihi lebar satu interval strike dan bernilai nol di luar kedua strike luar.</p>

</details>

<details>
<summary><h3>D. Pembahasan langkah demi langkah dan cek silang paritas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengaudit perhitungan strategi dengan memisahkan payoff tiap kaki dan memeriksa konsistensi harga call–put melalui paritas put-call pada asumsi yang dinyatakan.</p>

<h4>Poin bahasan</h4>
<p>Audit strategi dilakukan dengan mencatat kuantitas, jenis opsi, strike, premi, dan arah posisi untuk setiap kaki, lalu menjumlahkan hasil per kaki. Sebagai cek silang harga opsi Eropa tanpa dividen, paritas put-call adalah \(c+PV(K)=p+S_0\), dengan \(PV(K)\) nilai kini strike untuk jatuh tempo yang sama. Contoh berikut memakai \(S_0=\) Rp100, \(K=\) Rp100, faktor diskonto \(0{,}98\), call Rp8, dan put Rp6: \(8+0{,}98(100)=106=6+100\). Hubungan tersebut berlaku untuk opsi Eropa dengan aset dan jatuh tempo yang sama serta asumsi tanpa dividen; ia bukan pengganti perhitungan payoff strategi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Susun tabel setiap kaki dengan posisi, strike, premi, dan kuantitas. 2. Hitung payoff jatuh tempo per kaki pada skenario yang dipilih. 3. Jumlahkan payoff dan premi bertanda sesuai arah posisi. 4. Untuk cek paritas, samakan aset dasar, strike, jatuh tempo, dan asumsi dividen. 5. Hitung kedua sisi \(c+PV(K)\) dan \(p+S_0\); selisih bukan nol menunjukkan input atau asumsi perlu diperiksa.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Investor membeli satu call strike Rp100 dengan premi Rp8 dan menjual satu put strike Rp100 dengan premi Rp6. Pada \(S_T=\) Rp110, payoff call = Rp10 dan payoff short put = −max(Rp100 − Rp110, 0) = Rp0. Premi bersih awal = −Rp8 + Rp6 = −Rp2. Laba-rugi bersih saat jatuh tempo, tidak termasuk nilai waktu uang, = Rp10 + Rp0 − Rp2 = Rp8. Cek paritas untuk data harga: \(c+PV(K)=Rp8+0{,}98(Rp100)=Rp106\); \(p+S_0=Rp6+Rp100=Rp106\). <strong>Jawaban:</strong> Laba-rugi gabungan pada \(S_T=\) Rp110 adalah Rp8 per unit, dan kedua sisi paritas sama-sama Rp106. <strong>Latihan inti:</strong> Dengan \(S_0=\) Rp200, \(K=\) Rp200, faktor diskonto \(0{,}95\), call Rp14, dan put Rp4, hitung kedua sisi paritas dan nyatakan apakah input konsisten.</p>

<h4>Batas Cakupan</h4>
<p>Paritas digunakan sebagai cek harga, bukan dibuktikan atau dijadikan materi payoff dasar; pembahasan konsep payoff dasar dan paritas menjadi milik Buku 27. Valuasi binomial dan Black–Scholes kontinu tidak dihitung di sini, masing-masing menjadi materi Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab A–C menyediakan contoh posisi yang dapat diaudit dengan prosedur ini. Subbab E memakai hasil hitungan yang telah diperiksa untuk membandingkan strategi di bawah batas anggaran. Rujukan utama: Paritas put-call dan strategi opsi dibahas dalam [S1] dan [S2]. Faktor diskonto merupakan konsep nilai waktu uang yang terkait dengan [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Jangan membandingkan call dan put dengan strike atau jatuh tempo berbeda, atau mengabaikan faktor diskonto pada strike. Periksa pula asumsi dividen: bentuk paritas yang ditampilkan berlaku untuk aset tanpa dividen selama periode opsi.</p>

</details>

<details>
<summary><h3>E. Menyimpulkan pilihan strategi berdasarkan batasan anggaran</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan kebutuhan dana awal dan batas rugi dari beberapa strategi, lalu memilih kandidat yang sesuai dengan anggaran dan tujuan yang dinyatakan tanpa menganggap pilihan itu sebagai rekomendasi investasi.</p>

<h4>Poin bahasan</h4>
<p>Untuk posisi yang dibuka dengan premi, debit awal adalah kas bersih yang dibayar dan kredit awal adalah kas bersih yang diterima; kredit bukan laba pasti karena kewajiban posisi dapat menimbulkan rugi. Sebagai perbandingan sederhana, protective put memerlukan dana aset ditambah premi put, sedangkan bull call spread umumnya membatasi kebutuhan dana pada debit bersih dan membatasi rugi maksimum pada debit tersebut. Covered call memerlukan kepemilikan aset dan tetap menanggung risiko penurunan harga. Pemilihan harus mempertimbangkan anggaran kas, rugi maksimum yang dapat diterima, dan bentuk hasil yang dicari, dengan ukuran posisi serta satuan kontrak yang konsisten.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan tujuan dan batas kas awal. 2. Untuk setiap strategi, hitung dana yang diperlukan untuk membuka posisi serta rugi maksimum. 3. Singkirkan strategi yang melampaui salah satu batas. 4. Bandingkan hasil pada skenario harga jatuh tempo yang relevan. 5. Nyatakan asumsi, risiko yang tersisa, dan alasan pemilihan secara terukur.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Harga aset Rp10.000. Investor membandingkan satu protective put dengan put strike Rp9.500 berpremi Rp300, satu bull call spread dengan debit Rp500, dan satu covered call yang menjual call berpremi Rp400. Anggaran kas awal adalah Rp10.500 per unit dan batas rugi maksimum yang ditetapkan Rp700. Protective put memerlukan Rp10.000 + Rp300 = Rp10.300; kerugian maksimumnya sampai jatuh tempo adalah Rp10.000 − Rp9.500 + Rp300 = Rp800, sehingga melewati batas rugi. Bull call spread memerlukan debit Rp500 dan rugi maksimum Rp500, sehingga memenuhi kedua batas. Covered call memerlukan pembelian aset Rp10.000 dan menerima premi Rp400, sehingga arus kas bersih awal Rp9.600, tetapi potensi rugi jika aset jatuh ke nol adalah Rp10.000 − Rp400 = Rp9.600, jauh di atas batas. <strong>Jawaban:</strong> Dari tiga kandidat tersebut, bull call spread adalah satu-satunya yang memenuhi anggaran Rp10.500 dan batas rugi Rp700; ini kesimpulan berdasarkan batas yang diberikan, bukan rekomendasi investasi. <strong>Latihan inti:</strong> Harga aset Rp20.000; anggaran Rp20.800 dan batas rugi Rp600. Bandingkan protective put strike Rp19.500 berpremi Rp200 dengan bull call spread yang debitnya Rp550. Tentukan strategi mana yang memenuhi kedua batas.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak mengukur risiko portofolio, korelasi, atau ukuran risiko agregat; materi tersebut menjadi milik Buku 21. Bab ini juga tidak memberikan valuasi opsi sebelum jatuh tempo, yang dibahas dalam Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab A–C menghasilkan ukuran premi, payoff, dan batas rugi; Subbab D memberi prosedur audit. Subbab ini menyatukan hasil tersebut menjadi keputusan yang tunduk pada batas anggaran. Rujukan utama: Karakteristik strategi dan batas hasilnya dibahas dalam [S1] dan [S2]. Prinsip nilai waktu uang untuk pembayaran pada waktu berbeda dibahas dalam [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Jangan menyamakan kredit premi dengan keuntungan tanpa risiko: posisi kredit tetap dapat rugi ketika harga bergerak berlawanan. Verifikasi pilihan dengan dua pemeriksaan terpisah—kas awal tidak melampaui anggaran dan rugi maksimum tidak melampaui toleransi yang ditentukan.</p>

</details>
</details>

<details>
<summary><h2>Bab 17: Latihan terarah strategi volatilitas dan pandangan pasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih evaluasi strategi opsi berdasarkan harga saat jatuh tempo, premi, dan batas risiko, tanpa mengulang teori payoff dasar. Latihan berfokus pada keputusan taktis; pembahasan valuasi yang lebih lanjut diteruskan pada Buku 29 dan Buku 30.</p>

<details>
<summary><h3>A. Latihan straddle dan strangle pada laporan kinerja</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menghitung laba-rugi bersih dan titik impas posisi long straddle serta long strangle pada laporan kinerja saat jatuh tempo. Pembaca juga dapat membedakan risiko premi dari nilai payoff.</p>

<h4>Poin bahasan</h4>
<p>Untuk satu unit opsi dengan pengali kontrak diabaikan, long straddle membeli satu call dan satu put dengan strike sama K; debitnya C₀ + P₀, payoff saat jatuh tempo S<sub>T</sub> adalah max(S<sub>T</sub> − K, 0) + max(K − S<sub>T</sub>, 0), dan titik impasnya K ± (C₀ + P₀). Long strangle membeli put berstrike K<sub>P</sub> dan call berstrike K<sub>C</sub>, dengan K<sub>P</sub> &lt; K<sub>C</sub>; debitnya P₀ + C₀, titik impas bawah K<sub>P</sub> − (P₀ + C₀), dan titik impas atas K<sub>C</sub> + (P₀ + C₀). Rumus laba-rugi bersih mengasumsikan opsi ditahan sampai jatuh tempo dan mengabaikan biaya transaksi, pajak, serta bunga.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat strike, premi, jumlah opsi, dan tanggal jatuh tempo. 2. Jumlahkan premi sebagai debit awal. 3. Hitung payoff setiap kaki pada S<sub>T</sub>, lalu kurangi debit. 4. Bandingkan harga akhir dengan kedua titik impas dan catat laba atau rugi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli straddle K = 100 dengan premi call 6 dan put 5. Debit = 6 + 5 = 11; titik impas = 100 ± 11, yaitu 89 dan 111. Jika S<sub>T</sub> = 120, payoff call = 20 dan payoff put = 0; laba bersih = 20 − 11 = 9 per unit. <strong>Jawaban:</strong> debit maksimum yang dapat hilang saat jatuh tempo adalah 11 per unit, dan laba bersih pada S<sub>T</sub> = 120 adalah 9 per unit. <strong>Latihan inti:</strong> Strangle membeli put K<sub>P</sub> = 90 seharga 4 dan call K<sub>C</sub> = 110 seharga 3. Hitung debit, kedua titik impas, dan laba-rugi bersih jika S<sub>T</sub> = 120.</p>

<h4>Batas Cakupan</h4>
<p>Uraian ini tidak mengembangkan teori payoff dasar atau paritas put-call; materi tersebut milik Buku 27. Valuasi binomial dibahas di Buku 29, sedangkan rumus Black-Scholes kontinu dan Greeks rinci dibahas di Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan dasar hitung untuk membandingkan modal dan titik impas pada Subbab C serta rentang kinerja pada Subbab D. Hasilnya juga menjadi bahan interpretasi rezim volatilitas pada Subbab E. Rujukan utama: Strategi opsi dan evaluasi posisi dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menganggap payoff positif otomatis berarti laba bersih positif; verifikasi dengan mengurangkan seluruh premi. Kesalahan lain ialah memakai strike yang sama untuk strangle; periksa bahwa K<sub>P</sub> &lt; K<sub>C</sub>.</p>

</details>

<details>
<summary><h3>B. Latihan strip dan strap untuk pandangan asimetris</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membedakan struktur strip dan strap serta menghitung debit, titik impas, dan laba-ruginya. Pembaca dapat menjelaskan secara numerik bagaimana jumlah opsi pada satu sisi mencerminkan pandangan arah yang lebih kuat.</p>

<h4>Poin bahasan</h4>
<p>Strip long terdiri atas satu call dan dua put dengan strike serta jatuh tempo sama; strap long terdiri atas dua call dan satu put. Untuk strip, debit D = C₀ + 2P₀, payoff = max(S<sub>T</sub> − K, 0) + 2max(K − S<sub>T</sub>, 0), titik impas atas K + D, dan titik impas bawah K − D/2. Untuk strap, D = 2C₀ + P₀, payoff = 2max(S<sub>T</sub> − K, 0) + max(K − S<sub>T</sub>, 0), titik impas atas K + D/2, dan titik impas bawah K − D. Kedua posisi long memiliki kerugian maksimum sebesar debit awal; hasil berlaku untuk opsi Eropa yang dinilai saat jatuh tempo, dengan biaya lain diabaikan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan pandangan arah: strip memberi bobot lebih besar pada penurunan, strap pada kenaikan. 2. Kalikan premi kaki yang berjumlah dua dengan dua. 3. Hitung payoff setiap kaki pada harga akhir. 4. Kurangi debit, lalu periksa hasil terhadap titik impas sisi terkait.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Beli strip K = 100: satu call berpremi 6 dan dua put masing-masing berpremi 5. Debit = 6 + 2(5) = 16. Titik impas bawah = 100 − 16/2 = 92; titik impas atas = 100 + 16 = 116. Jika S<sub>T</sub> = 80, payoff call = 0 dan payoff dua put = 2(100 − 80) = 40; laba bersih = 40 − 16 = 24. <strong>Jawaban:</strong> laba bersih strip pada S<sub>T</sub> = 80 adalah 24 per unit kombinasi. <strong>Latihan inti:</strong> Beli strap K = 100 dengan call berpremi 6 dan put berpremi 5. Hitung debit, titik impas atas dan bawah, serta laba-rugi bersih jika S<sub>T</sub> = 120.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas valuasi opsi sebelum jatuh tempo, paritas put-call, atau Greeks rinci. Payoff dasar dan paritas put-call merupakan materi Buku 27; valuasi dan Greeks ditangani Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memperluas straddle dan strangle pada Subbab A dengan bobot arah yang tidak simetris. Perbandingan debit dan titik impasnya diteruskan pada Subbab C, sedangkan pemilihan taktis dibahas pada Subbab F. Rujukan utama: Struktur kombinasi opsi dan analisis laba-rugi dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menukar rasio kaki: strip adalah satu call dan dua put, sedangkan strap adalah dua call dan satu put. Verifikasi jumlah kontrak sebelum menghitung debit maupun payoff.</p>

</details>

<details>
<summary><h3>C. Membandingkan kebutuhan modal dan titik impas setiap strategi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan debit awal, kerugian maksimum, dan titik impas long straddle serta long strangle pada asumsi ukuran posisi yang setara. Pembaca dapat menggunakan harga akhir untuk membandingkan laba-rugi bersih kedua strategi.</p>

<h4>Poin bahasan</h4>
<p>Untuk posisi long tanpa margin, modal premi yang dibayar adalah debit awal dan kerugian maksimum saat jatuh tempo tidak melebihi debit tersebut. Straddle K = 100 dengan total premi 11 memiliki titik impas 89 dan 111. Strangle K<sub>P</sub> = 90 dan K<sub>C</sub> = 110 dengan total premi 7 memiliki titik impas bawah 83 dan atas 117. Titik impas strangle yang lebih jauh mencerminkan debit lebih kecil, tetapi rentang harga tanpa laba bersih lebih lebar. Perbandingan mengasumsikan satu unit pada setiap kaki, mata uang dan jatuh tempo sama, serta tidak ada biaya tambahan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Samakan ukuran posisi dan jatuh tempo. 2. Jumlahkan premi setiap strategi sebagai kebutuhan modal awal. 3. Hitung titik impas masing-masing. 4. Pada harga akhir yang sama, hitung payoff dikurangi debit untuk kedua strategi. 5. Catat strategi dengan laba bersih lebih tinggi, bukan hanya payoff lebih besar.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Straddle K = 100 memerlukan premi call 6 + put 5 = 11, dengan titik impas 89 dan 111. Strangle K<sub>P</sub> = 90, K<sub>C</sub> = 110 memerlukan put 4 + call 3 = 7, dengan titik impas 83 dan 117. Jika S<sub>T</sub> = 120, straddle memiliki payoff 20 dan laba bersih 20 − 11 = 9; strangle memiliki payoff call 10 dan laba bersih 10 − 7 = 3. Kerugian maksimum masing-masing adalah 11 dan 7 per unit. <strong>Jawaban:</strong> strangle memerlukan modal premi 4 lebih kecil, tetapi pada S<sub>T</sub> = 120 laba straddle lebih besar 6 per unit. <strong>Latihan inti:</strong> Gunakan premi dan strike pada contoh. Hitung laba-rugi kedua strategi jika S<sub>T</sub> = 100, lalu nyatakan kebutuhan modal dan kerugian maksimum masing-masing.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak mencakup kebutuhan margin untuk posisi short, biaya pendanaan, atau risiko perubahan nilai sebelum jatuh tempo. Pengukuran risiko portofolio berada di Buku 21; valuasi opsi berada di Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan perhitungan straddle, strangle, strip, dan strap pada Subbab A dan B. Perbandingan numerik menjadi dasar menentukan rentang harga unggul pada Subbab D. Rujukan utama: Evaluasi strategi opsi dan karakteristik risikonya dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyamakan modal dengan nilai nominal saham yang mendasari; untuk posisi long opsi sederhana, bandingkan debit premi. Pastikan pula titik impas dihitung dari debit strategi yang benar, bukan dari premi salah satu kaki.</p>

</details>

<details>
<summary><h3>D. Menentukan rentang harga tempat strategi mengungguli pesaing</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menentukan rentang harga saat jatuh tempo ketika laba bersih satu strategi lebih besar daripada strategi pesaing. Pembaca dapat memverifikasi batas rentang dengan menyamakan kedua fungsi laba-rugi.</p>

<h4>Poin bahasan</h4>
<p>Gunakan straddle K = 100 berdebit 11 dan strangle K<sub>P</sub> = 90, K<sub>C</sub> = 110 berdebit 7. Untuk S<sub>T</sub> ≤ 90, laba straddle = 100 − S<sub>T</sub> − 11 = 89 − S<sub>T</sub>, sedangkan laba strangle = 90 − S<sub>T</sub> − 7 = 83 − S<sub>T</sub>; straddle unggul 6. Untuk 90 ≤ S<sub>T</sub> ≤ 100, laba straddle = 89 − S<sub>T</sub> dan laba strangle = −7; selisihnya = 96 − S<sub>T</sub>. Untuk 100 ≤ S<sub>T</sub> ≤ 110, selisih laba straddle terhadap strangle = S<sub>T</sub> − 104. Untuk S<sub>T</sub> ≥ 110, selisihnya 6. Maka strangle mengungguli straddle tepat saat 96 &lt; S<sub>T</sub> &lt; 104; pada batas, keduanya sama. Asumsi: semua opsi ditahan sampai jatuh tempo dan biaya diabaikan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tuliskan payoff dan debit setiap strategi. 2. Bagi sumbu harga pada setiap strike. 3. Bentuk fungsi laba bersih pada setiap rentang. 4. Samakan fungsi untuk mencari titik peralihan. 5. Uji satu harga di setiap rentang untuk memastikan pihak yang unggul.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada S<sub>T</sub> = 98, straddle menghasilkan payoff 2, sehingga laba = 2 − 11 = −9. Strangle tidak memiliki payoff, sehingga laba = 0 − 7 = −7. Selisih laba strangle terhadap straddle = −7 − (−9) = 2. Titik peralihan di sisi bawah diperoleh dari 89 − S<sub>T</sub> = −7, sehingga S<sub>T</sub> = 96. Di sisi atas, S<sub>T</sub> − 111 = −7, sehingga S<sub>T</sub> = 104. <strong>Jawaban:</strong> strangle lebih unggul untuk 96 &lt; S<sub>T</sub> &lt; 104; kedua strategi setara pada 96 dan 104, sedangkan straddle lebih unggul di luar rentang itu. <strong>Latihan inti:</strong> Pada S<sub>T</sub> = 102, hitung laba bersih masing-masing strategi dari contoh dan tentukan strategi yang unggul serta selisihnya.</p>

<h4>Batas Cakupan</h4>
<p>Analisis ini membandingkan hasil saat jatuh tempo saja, bukan nilai pasar atau peluang strategi sebelum jatuh tempo. Model valuasi binomial milik Buku 29 dan rumus Black-Scholes kontinu serta Greeks rinci milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan debit dan titik impas dari Subbab C untuk menghasilkan rentang keunggulan yang lebih informatif. Rentang tersebut dapat dipakai saat menafsirkan skenario volatilitas pada Subbab E. Rujukan utama: Perbandingan payoff strategi opsi dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyimpulkan strategi berdebit lebih kecil selalu unggul. Verifikasi dengan membandingkan laba bersih kedua strategi pada setiap rentang strike, bukan hanya membandingkan premi awal.</p>

</details>

<details>
<summary><h3>E. Interpretasi hasil laba rugi pada tiga rezim volatilitas</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat mengklasifikasikan hasil strategi long volatilitas pada skenario pergerakan kecil, sedang, dan besar. Pembaca dapat membedakan hasil laba-rugi yang direalisasikan saat jatuh tempo dari volatilitas sebagai ukuran ketidakpastian harga.</p>

<h4>Poin bahasan</h4>
<p>Untuk straddle K = 100 dengan debit 11, laba bersih saat jatuh tempo adalah |S<sub>T</sub> − 100| − 11. Dalam latihan ini, tiga rezim didefinisikan menurut besar pergerakan harga akhir: kecil jika S<sub>T</sub> = 100, sedang jika S<sub>T</sub> = 108, dan besar jika S<sub>T</sub> = 120. Hasilnya berturut-turut −11, −3, dan +9 per unit. Klasifikasi tersebut hanya ilustrasi skenario harga; volatilitas pasar yang tersirat atau terealisasi tidak dapat disimpulkan hanya dari satu harga akhir. Opsi diasumsikan ditahan sampai jatuh tempo dengan biaya lain diabaikan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan debit dan strike posisi. 2. Definisikan skenario harga akhir secara eksplisit. 3. Hitung payoff dan kurangi debit untuk setiap skenario. 4. Tandai laba, rugi, atau titik impas. 5. Pisahkan kesimpulan hasil skenario dari klaim tentang volatilitas statistik.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk straddle K = 100, premi call 6 dan put 5 memberi debit 11. Pada rezim kecil S<sub>T</sub> = 100, payoff = 0 dan laba = −11. Pada rezim sedang S<sub>T</sub> = 108, payoff call = 8 dan put = 0, sehingga laba = 8 − 11 = −3. Pada rezim besar S<sub>T</sub> = 120, payoff call = 20 dan put = 0, sehingga laba = 20 − 11 = 9. <strong>Jawaban:</strong> laba-rugi berturut-turut adalah −11, −3, dan +9 per unit; hanya skenario besar yang menghasilkan laba pada angka contoh ini. <strong>Latihan inti:</strong> Dengan straddle yang sama, hitung laba-rugi pada S<sub>T</sub> = 80 dan S<sub>T</sub> = 111, lalu tentukan apakah masing-masing skenario mencapai titik impas.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengestimasi volatilitas, menghitung harga opsi sebelum jatuh tempo, atau menguraikan sensitivitas Greeks. Pengukuran risiko portofolio dibahas di Buku 21; valuasi dan Greeks ditangani Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Interpretasi tiga rezim menggunakan titik impas dan rentang harga dari Subbab A sampai D. Hasil skenario menjadi masukan untuk menyusun rekomendasi dengan batas risiko pada Subbab F. Rujukan utama: Analisis strategi volatilitas dan payoff opsi dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyebut satu skenario dengan pergerakan besar sebagai bukti bahwa volatilitas terealisasi tinggi secara statistik. Verifikasi dengan membedakan skenario harga akhir dari ukuran volatilitas yang memerlukan data dan metode tersendiri.</p>

</details>

<details>
<summary><h3>F. Penyusunan rekomendasi taktis berbasis batas risiko</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca dapat menyusun rekomendasi taktis yang menyatakan pandangan pasar, struktur posisi, debit maksimum, dan kondisi impas. Pembaca dapat memeriksa bahwa kerugian maksimum strategi tidak melampaui batas risiko yang ditetapkan.</p>

<h4>Poin bahasan</h4>
<p>Rekomendasi harus menghubungkan pandangan arah dengan payoff dan batas kerugian yang dapat dihitung. Sebagai contoh, bull call spread membeli call K<sub>1</sub> dan menjual call K<sub>2</sub>, dengan K<sub>1</sub> &lt; K<sub>2</sub>; jika debit bersih D, kerugian maksimum = D, titik impas = K<sub>1</sub> + D, dan laba maksimum = (K<sub>2</sub> − K<sub>1</sub>) − D per unit. Untuk satu kontrak dengan pengali 100, jumlah tersebut dikalikan 100. Kesimpulan berlaku saat jatuh tempo, dengan asumsi eksekusi sesuai harga dan tanpa biaya transaksi; batas kerugian yang dihitung tidak menghapus risiko likuiditas maupun risiko pelaksanaan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan pandangan dan horizon jatuh tempo. 2. Pilih strategi dengan batas kerugian yang sesuai. 3. Hitung debit, titik impas, kerugian maksimum, dan laba maksimum. 4. Kalikan dengan jumlah kontrak serta pengali yang berlaku. 5. Tolak rekomendasi jika kerugian maksimum melampaui anggaran risiko atau asumsi transaksi tidak realistis.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk pandangan naik terbatas, beli call K<sub>1</sub> = 100 seharga 7 dan jual call K<sub>2</sub> = 110 seharga 3. Debit bersih = 7 − 3 = 4 per saham. Titik impas = 100 + 4 = 104. Lebar spread = 110 − 100 = 10; laba maksimum = 10 − 4 = 6 per saham, sedangkan rugi maksimum = 4 per saham. Untuk satu kontrak berpengali 100, rugi maksimum = 4 × 100 = 400 dan laba maksimum = 6 × 100 = 600. Jika batas risiko satu posisi adalah 500, satu kontrak memenuhi batas; dua kontrak berisiko maksimum 800 dan tidak memenuhi batas. <strong>Jawaban:</strong> rekomendasi satu bull call spread memiliki rugi maksimum 400, titik impas 104, dan laba maksimum 600 per kontrak; dua kontrak melampaui batas risiko 500. <strong>Latihan inti:</strong> Dengan harga opsi dan pengali yang sama, tentukan apakah satu atau dua kontrak memenuhi batas risiko 700, lalu hitung laba maksimum untuk jumlah kontrak yang memenuhi batas tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Rekomendasi ini tidak merupakan analisis kesesuaian bagi investor tertentu dan tidak menghitung risiko seluruh portofolio. Pengukuran risiko portofolio milik Buku 21; valuasi binomial milik Buku 29; Black-Scholes kontinu dan Greeks rinci milik Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan hasil perhitungan modal, titik impas, rentang keunggulan, dan skenario laba-rugi dari Subbab A sampai E. Pembaca dapat meneruskan analisis strategi lain dalam buku dengan kerangka batas risiko yang sama. Rujukan utama: Strategi spread dan karakteristik risiko opsi dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menetapkan jumlah kontrak berdasarkan laba maksimum tanpa menghitung rugi maksimum. Verifikasi jumlah posisi dengan mengalikan kerugian maksimum per kontrak dengan jumlah kontrak dan pengali yang berlaku.</p>

</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus lindung nilai eksportir dan portofolio</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggunakan kasus piutang ekspor sebesar USD 1.000.000 untuk membandingkan nilai kas tanpa lindung nilai, dengan protective put, dan dengan collar. Pembahasan berfokus pada arus kas dan keputusan praktis; pengukuran risiko portofolio yang lebih luas menjadi jembatan ke materi Buku 21.</p>

<details>
<summary><h3>A. Memetakan eksposur nilai tukar piutang ekspor</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Identifikasi arah eksposur nilai tukar dari piutang ekspor dan hitung nilai rupiahnya pada kurs yang ditentukan. Susun data dasar yang diperlukan untuk memilih instrumen lindung nilai.</p>

<h4>Poin bahasan</h4>
<p>Eksportir yang akan menerima USD memiliki eksposur terhadap penurunan kurs USD dalam rupiah: semakin rendah kurs saat penerimaan dikonversi, semakin kecil penerimaan rupiah. Tetapkan <em>Q</em> sebagai jumlah piutang dalam USD dan <em>S</em><sub>T</sub> sebagai kurs rupiah per USD pada jatuh tempo; nilai tanpa lindung nilai adalah <em>Q</em> × <em>S</em><sub>T</sub>, dengan syarat piutang dibayar penuh dan kurs serta jumlah dinyatakan konsisten. Kurs acuan kasus adalah Rp15.000/USD dan jatuh tempo tiga bulan lagi. Pemetaan mencatat jumlah, mata uang, tanggal, kurs acuan, dan ketidakpastian waktu atau jumlah penerimaan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Catat mata uang dan nominal piutang. 2. Tentukan tanggal penerimaan yang diperkirakan. 3. Catat kurs acuan dalam rupiah per USD. 4. Hitung nilai rupiah acuan dengan mengalikan nominal USD dan kurs. 5. Nyatakan secara eksplisit risiko utama: kurs USD/IDR turun sebelum penerimaan dikonversi.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Eksportir menagih USD 1.000.000 dan menggunakan kurs acuan Rp15.000/USD. Nilai acuan = 1.000.000 × 15.000 = Rp15.000.000.000. Jika kurs jatuh tempo menjadi Rp14.000/USD, penerimaan tanpa lindung nilai = 1.000.000 × 14.000 = Rp14.000.000.000; penurunan dari nilai acuan = Rp1.000.000.000. <strong>Jawaban:</strong> Eksposur adalah piutang USD 1.000.000 yang nilainya turun Rp1.000.000.000 jika kurs turun dari Rp15.000/USD menjadi Rp14.000/USD. <strong>Latihan inti:</strong> Piutang USD 800.000 memiliki kurs acuan Rp15.200/USD. Hitung nilai rupiah acuan dan penerimaan tanpa lindung nilai jika kurs jatuh tempo Rp14.900/USD.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas pengukuran risiko portofolio secara statistik, yang menjadi cakupan Buku 21, maupun valuasi opsi dengan pohon binomial yang dibahas dalam Buku 29. Paritas put-call dan payoff dasar secara menyeluruh menjadi cakupan Buku 27.</p>

<h4>Keterkaitan</h4>
<p>Pemetaan ini menjadi dasar penentuan batas kurs pada protective put di Subbab B dan collar di Subbab C. Data nominal serta tanggal juga digunakan untuk menghitung arus kas pada Subbab D. Rujukan utama: Konsep eksposur nilai tukar dan penggunaan derivatif untuk pengelolaan risiko dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menganggap eksportir penerima USD diuntungkan oleh penurunan USD/IDR; verifikasi dengan mengalikan jumlah USD dengan kurs yang lebih rendah. Kesalahan kedua adalah mencampur satuan rupiah per USD dengan USD per rupiah; pastikan perkalian menghasilkan rupiah.</p>

</details>

<details>
<summary><h3>B. Merancang protective put valuta asing pada kurs dasar</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Tentukan jumlah opsi put valuta asing yang sepadan dengan piutang USD dan hitung batas minimum penerimaan rupiah sebelum biaya premi. Bedakan perlindungan dari jaminan penerimaan bersih setelah biaya opsi.</p>

<h4>Poin bahasan</h4>
<p>Protective put untuk eksportir berarti membeli hak menjual USD pada kurs pelaksanaan <em>K</em>, sehingga piutang terlindungi dari kurs di bawah <em>K</em> tetapi tetap memperoleh manfaat jika kurs naik. Untuk nominal yang sepenuhnya dilindungi, jumlah nosional opsi put adalah <em>Q</em> USD. Nilai bruto gabungan pada jatuh tempo adalah <em>Q</em> × max(<em>S</em><sub>T</sub>, <em>K</em>); jika premi dibayar di muka sebesar <em>p</em> rupiah per USD, nilai bersih sederhana setelah premi adalah <em>Q</em> × [max(<em>S</em><sub>T</sub>, <em>K</em>) − <em>p</em>]. Rumus bersih ini mengabaikan nilai waktu uang atas premi. Put memberi hak, bukan kewajiban, untuk menjual USD pada kurs pelaksanaan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Cocokkan jumlah nosional opsi dengan piutang yang hendak dilindungi. 2. Pilih kurs pelaksanaan sesuai batas kurs yang ingin dijaga. 3. Catat premi per USD dan waktu pembayarannya. 4. Pada jatuh tempo, bandingkan kurs pasar dengan kurs pelaksanaan. 5. Hitung penerimaan gabungan dan kurangi premi tanpa menghitung manfaat yang sama dua kali.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk piutang USD 1.000.000, eksportir membeli put dengan <em>K</em> = Rp14.500/USD dan premi <em>p</em> = Rp300/USD. Jika kurs jatuh tempo Rp13.800/USD, put memberi hak konversi pada Rp14.500/USD. Penerimaan bruto = 1.000.000 × 14.500 = Rp14.500.000.000; premi = 1.000.000 × 300 = Rp300.000.000; penerimaan bersih sederhana = Rp14.200.000.000. <strong>Jawaban:</strong> Penerimaan bruto terlindungi Rp14.500.000.000 dan penerimaan setelah premi Rp14.200.000.000. <strong>Latihan inti:</strong> Piutang USD 600.000 dilindungi put dengan <em>K</em> = Rp15.000/USD dan premi Rp250/USD. Hitung penerimaan bersih sederhana jika kurs jatuh tempo Rp14.700/USD.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menghitung harga wajar opsi atau sensitivitasnya. Valuasi binomial dibahas dalam Buku 29, sedangkan rumus Black–Scholes kontinu dan Greeks rinci dibahas dalam Buku 30; konsep payoff dasar secara umum menjadi cakupan Buku 27.</p>

<h4>Keterkaitan</h4>
<p>Protective put menetapkan batas bawah penerimaan. Subbab C menambahkan penjualan call untuk mengimbangi premi, sedangkan Subbab D membandingkan arus kas strategi pada skenario kurs yang sama. Rujukan utama: Penggunaan opsi untuk membatasi risiko nilai tukar dan karakter hak pemegang opsi dirujuk pada [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah mengurangkan premi dua kali, baik dari penerimaan opsi maupun dari arus kas lain; periksa bahwa premi hanya dikurangkan satu kali. Kesalahan kedua adalah menyebut batas bawah bruto sebagai penerimaan bersih; bedakan hasil sebelum dan sesudah premi.</p>

</details>

<details>
<summary><h3>C. Membangun zero-cost collar untuk menekan biaya premi</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Rancang collar dengan membeli put dan menjual call pada nominal yang sesuai dengan piutang. Hitung penerimaan rupiah dalam rentang kurs yang dibatasi oleh kedua kurs pelaksanaan.</p>

<h4>Poin bahasan</h4>
<p>Zero-cost collar dalam ilustrasi ini terdiri atas long put dengan kurs pelaksanaan bawah <em>K</em><sub>P</sub> dan short call dengan kurs pelaksanaan atas <em>K</em><sub>C</sub>, untuk jumlah nosional USD yang sama. Put membatasi kerugian kurs di bawah <em>K</em><sub>P</sub>; call yang dijual membatasi manfaat kurs di atas <em>K</em><sub>C</sub>. Dengan premi put dan call yang sama, premi bersih awal nol, tetapi hal itu bergantung pada kuotasi pasar dan tidak dijamin secara umum. Untuk piutang eksportir, penerimaan bruto per USD pada jatuh tempo adalah min(max(<em>S</em><sub>T</sub>, <em>K</em><sub>P</sub>), <em>K</em><sub>C</sub>), dengan syarat <em>K</em><sub>P</sub> &lt; <em>K</em><sub>C</sub>. Rumus mengasumsikan jumlah opsi sama dengan piutang dan penyelesaian dapat dilaksanakan sesuai kontrak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan kurs batas bawah yang ingin dijaga. 2. Pilih kurs call atas yang bersedia diterima sebagai batas manfaat. 3. Cocokkan nominal put dan call dengan piutang. 4. Bandingkan premi kedua opsi untuk memeriksa apakah struktur benar-benar berbiaya awal nol. 5. Dokumentasikan bahwa biaya nol bukan berarti tanpa risiko atau tanpa pengorbanan manfaat.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Eksportir memiliki piutang USD 1.000.000, membeli put pada <em>K</em><sub>P</sub> = Rp14.500/USD dengan premi Rp300/USD, dan menjual call pada <em>K</em><sub>C</sub> = Rp15.500/USD dengan premi Rp300/USD. Premi bersih awal per USD = 300 − 300 = Rp0; total premi bersih = Rp0. Jika kurs jatuh tempo Rp16.000/USD, call yang dijual membatasi penerimaan pada Rp15.500/USD, sehingga penerimaan = 1.000.000 × 15.500 = Rp15.500.000.000. <strong>Jawaban:</strong> Collar memiliki premi bersih awal Rp0 pada kuotasi ilustratif tersebut dan penerimaan Rp15.500.000.000 pada kurs Rp16.000/USD. <strong>Latihan inti:</strong> Untuk piutang USD 400.000, collar memiliki batas bawah Rp14.000/USD dan batas atas Rp15.200/USD, dengan premi put Rp180/USD serta premi call Rp180/USD. Hitung premi bersih awal dan penerimaan jika kurs jatuh tempo Rp13.500/USD.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menentukan harga pasar opsi atau membuktikan kesetaraan premi melalui model valuasi. Valuasi binomial menjadi cakupan Buku 29, Black–Scholes kontinu dan Greeks rinci menjadi cakupan Buku 30, sedangkan payoff dasar dan paritas put-call menjadi cakupan Buku 27.</p>

<h4>Keterkaitan</h4>
<p>Collar mengembangkan protective put pada Subbab B dengan menukar sebagian potensi kenaikan kurs demi mengurangi premi. Batas bawah dan atasnya dipakai langsung dalam perbandingan skenario di Subbab D. Rujukan utama: Kombinasi opsi dan penerapannya pada lindung nilai dibahas dalam [S1] dan [S2].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menyimpulkan semua collar pasti berbiaya nol; verifikasi premi put dan call aktual serta biaya transaksi. Kesalahan kedua adalah mengabaikan call yang dijual saat kurs naik; periksa bahwa penerimaan tidak melampaui <em>K</em><sub>C</sub> per USD pada kurs di atas batas itu.</p>

</details>

<details>
<summary><h3>D. Menghitung arus kas bersih pada tiga skenario kurs jatuh tempo</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung penerimaan bersih tanpa lindung nilai, dengan protective put, dan dengan zero-cost collar pada tiga kurs jatuh tempo. Verifikasi bahwa tiap hasil konsisten dengan batas opsi dan perlakuan premi.</p>

<h4>Poin bahasan</h4>
<p>Gunakan piutang <em>Q</em> = USD 1.000.000, put <em>K</em><sub>P</sub> = Rp14.500/USD dengan premi Rp300/USD, serta call terjual <em>K</em><sub>C</sub> = Rp15.500/USD dengan premi Rp300/USD. Penerimaan tanpa lindung nilai adalah <em>Q S</em><sub>T</sub>. Penerimaan bersih protective put, dengan premi dibayar di muka dan tanpa penyesuaian nilai waktu uang, adalah <em>Q</em>[max(<em>S</em><sub>T</sub>, 14.500) − 300]. Penerimaan collar adalah <em>Q</em> × min(max(<em>S</em><sub>T</sub>, 14.500), 15.500), karena premi bersihnya nol dalam ilustrasi. Skenario Rp13.800, Rp15.000, dan Rp16.200/USD masing-masing menguji kurs di bawah, di antara, dan di atas batas collar.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan kurs jatuh tempo untuk setiap skenario. 2. Hitung penerimaan tanpa lindung nilai. 3. Untuk put, gunakan nilai yang lebih besar antara kurs pasar dan kurs pelaksanaan, lalu kurangi premi per USD. 4. Untuk collar, batasi kurs efektif pada rentang Rp14.500–Rp15.500/USD. 5. Kalikan kurs efektif dengan USD 1.000.000 dan bandingkan hasil.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada kurs Rp13.800/USD, penerimaan tanpa lindung nilai = 1.000.000 × 13.800 = Rp13.800.000.000; protective put = 1.000.000 × (14.500 − 300) = Rp14.200.000.000; collar = 1.000.000 × 14.500 = Rp14.500.000.000. Pada kurs Rp15.000/USD, hasil berturut-turut adalah Rp15.000.000.000, Rp14.700.000.000, dan Rp15.000.000.000. Pada kurs Rp16.200/USD, hasil berturut-turut adalah Rp16.200.000.000, Rp15.900.000.000, dan Rp15.500.000.000. <strong>Jawaban:</strong> Untuk tiga skenario tersebut, penerimaan tanpa lindung nilai adalah Rp13.800.000.000, Rp15.000.000.000, dan Rp16.200.000.000; protective put setelah premi adalah Rp14.200.000.000, Rp14.700.000.000, dan Rp15.900.000.000; collar adalah Rp14.500.000.000, Rp15.000.000.000, dan Rp15.500.000.000. <strong>Latihan inti:</strong> Dengan parameter strategi yang sama, hitung ketiga penerimaan pada kurs jatuh tempo Rp14.200/USD, termasuk premi protective put.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan ini tidak memasukkan pajak, biaya transaksi, risiko gagal bayar, perubahan jumlah piutang, maupun nilai waktu uang premi. Pengukuran risiko portofolio menjadi cakupan Buku 21; valuasi opsi binomial dan Black–Scholes menjadi cakupan Buku 29 dan Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan pemetaan eksposur Subbab A dengan struktur opsi Subbab B dan C. Tabel hasil skenario menjadi masukan bagi laporan keputusan di Subbab E. Rujukan utama: Analisis arus kas strategi opsi dan lindung nilai derivatif dirujuk pada [S1] dan [S2]. Perlakuan nilai waktu uang atas arus kas dapat dikembangkan dengan prinsip dalam [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menghitung premi protective put sebagai biaya collar, padahal collar memiliki premi bersih nol pada kuotasi ilustratif. Kesalahan kedua adalah membiarkan penerimaan collar terus naik di atas Rp15.500/USD; verifikasi penggunaan batas atas saat kurs melampaui kurs call.</p>

</details>

<details>
<summary><h3>E. Menyusun laporan ringkas keputusan lindung nilai siap pakai</h3></summary>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Susun ringkasan keputusan yang menyebut eksposur, tujuan, instrumen, biaya, dan hasil skenario secara dapat diaudit. Berikan rekomendasi bersyarat yang sesuai dengan prioritas perlindungan atau partisipasi kenaikan kurs.</p>

<h4>Poin bahasan</h4>
<p>Laporan keputusan harus membedakan fakta eksposur dari asumsi pasar dan preferensi manajemen. Untuk kasus ini, fakta yang digunakan ialah piutang USD 1.000.000 dengan jatuh tempo tiga bulan; asumsi ilustratif ialah put Rp14.500/USD dan premi Rp300/USD serta call Rp15.500/USD dengan premi Rp300/USD. Protective put menghasilkan batas bawah bersih sederhana Rp14.200/USD setelah premi dan mempertahankan manfaat saat kurs naik. Collar memberi rentang penerimaan Rp14.500–Rp15.500/USD tanpa premi bersih pada kuotasi ilustratif, tetapi mengorbankan manfaat di atas batas atas. Keputusan tidak dapat ditetapkan hanya dari satu skenario: perlu mempertimbangkan toleransi perusahaan terhadap penurunan penerimaan, biaya, kebijakan internal, serta kecocokan nominal dan jatuh tempo.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi utama mengikuti standar Hull [S1] dan McDonald [S2]: $S_0$ (harga spot awal), $S_T$ (harga spot saat jatuh tempo $T$), $K$ (harga pelaksanaan), $c/p$ (premi call/put), serta $r$ (suku bunga bebas risiko).</p>

<h4>Rumus &amp; prosedur</h4>
<p>1. Cantumkan nilai dan jatuh tempo piutang. 2. Nyatakan risiko yang hendak dikendalikan. 3. Ringkas instrumen, kurs pelaksanaan, premi, dan jumlah nosional. 4. Sajikan penerimaan pada kurs rendah, tengah, dan tinggi. 5. Jelaskan manfaat dan pengorbanan setiap strategi. 6. Catat pilihan, alasan, penanggung jawab, serta hal yang perlu dipantau.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk piutang USD 1.000.000, skenario kurs rendah Rp13.800/USD menghasilkan Rp13.800.000.000 tanpa lindung nilai, Rp14.200.000.000 dengan protective put setelah premi, dan Rp14.500.000.000 dengan collar. Pada skenario tinggi Rp16.200/USD, hasilnya masing-masing Rp16.200.000.000, Rp15.900.000.000, dan Rp15.500.000.000. Selisih antara hasil tanpa lindung nilai dan collar pada skenario tinggi = Rp16.200.000.000 − Rp15.500.000.000 = Rp700.000.000. <strong>Jawaban:</strong> Jika prioritas utama adalah batas bawah Rp14.500/USD dan perusahaan bersedia melepas kenaikan di atas Rp15.500/USD, collar dapat dipilih berdasarkan asumsi premi ilustratif; jika partisipasi kenaikan kurs lebih penting, protective put mempertahankan kenaikan tersebut setelah biaya premi. <strong>Latihan inti:</strong> Untuk piutang USD 500.000, bandingkan penerimaan bersih collar dengan penerimaan protective put pada kurs Rp16.000/USD, memakai batas collar Rp14.500–Rp15.500/USD, kurs pelaksanaan put Rp14.500/USD, dan premi put Rp300/USD.</p>

<h4>Batas Cakupan</h4>
<p>Laporan ini bukan rekomendasi investasi universal dan tidak menggantikan kebijakan treasury, penilaian kredit, atau nasihat profesional. Pengukuran risiko portofolio dibahas dalam Buku 21; payoff dasar dan paritas put-call dalam Buku 27; valuasi binomial dalam Buku 29; serta Black–Scholes kontinu dan Greeks rinci dalam Buku 30.</p>

<h4>Keterkaitan</h4>
<p>Subbab E merangkum data Subbab A, desain protective put Subbab B, desain collar Subbab C, serta perbandingan numerik Subbab D. Kerangka keputusan ini dapat diterapkan pada eksposur lain setelah jumlah, mata uang, dan jatuh temponya dipetakan. Rujukan utama: Penerapan instrumen derivatif untuk lindung nilai dan pertimbangan strategi dirujuk pada [S1] dan [S2]. Prinsip nilai waktu uang untuk analisis lanjutan arus kas dapat dirujuk pada [S3] dan [S4].</p>

<h4>Kesalahan umum</h4>
<p>Kesalahan pertama adalah menyebut collar sebagai perlindungan tanpa pengorbanan; periksa batas atas terhadap skenario kurs tinggi. Kesalahan kedua adalah menyatakan pilihan sebagai pasti terbaik tanpa mengaitkannya dengan prioritas perusahaan; tuliskan tujuan, asumsi premi, dan alasan keputusan secara eksplisit.</p>

</details>

</details>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
  <li><strong>[S1]</strong> Hull, J. C. (2022). <em>Options, Futures, and Other Derivatives</em> (11th ed.). Pearson. ISBN 978-0-13-693997-9.</li>
  <li><strong>[S2]</strong> McDonald, R. L. (2013). <em>Derivatives Markets</em> (3rd ed.). Pearson. ISBN 978-0-321-54308-0.</li>
  <li><strong>[S3]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed.). ACTEX Learning. ISBN 978-1-63588-221-6.</li>
  <li><strong>[S4]</strong> Kellison, S. G. (2009). <em>The Theory of Interest</em> (3rd ed.). McGraw-Hill/Irwin. ISBN 978-0-07-338244-9.</li>
</ul>
