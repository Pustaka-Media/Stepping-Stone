<h1>Strategi Campuran: Maximin dan Minimax</h1>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Buku 40 membahas strategi campuran dalam permainan nol-sum dua orang, penyelesaian matriks 2&times;2 (rumus tertutup dan metode grafik), reduksi dominasi dan formulasi program linear untuk matriks 3&times;3, prinsip maximin-minimax beserta kesetaraan nilainya, tabel peluang campuran, serta kajian kasus bisnis. Konsep dasar strategi murni dan nilai permainan menjadi milik Buku 39, sedangkan keputusan di bawah risiko melawan alam menjadi milik Buku 37.</p>

<details>
<summary><h2>Bab 1: Gagasan strategi campuran</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan alasan pemain dalam permainan nol-sum dua orang tanpa titik pelana wajib memilih strategi secara acak agar tidak dapat ditebak lawan.</p>

  <details>
  <summary><h3>A. Memilih acak dengan peluang</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan strategi murni yang tetap dan strategi campuran yang memilih tindakan menurut distribusi peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjelaskan mengapa pengacakan strategi mencegah lawan mengeksploitasi pola tetap dalam permainan nol-sum dua orang (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi murni memilih satu baris atau kolom dengan peluang 100%.</li>
    <li>Strategi campuran menetapkan vektor peluang p = (p<sub>1</sub>, ..., p<sub>m</sub>) untuk pemain baris dan q = (q<sub>1</sub>, ..., q<sub>n</sub>) untuk pemain kolom.</li>
    <li>Pengacakan dilakukan secara independen pada tiap putaran agar lawan tidak membaca urutan.</li>
    <li>Sasaran pemain adalah mengoptimalkan nilai bayaran harapan jangka panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi campuran pemain baris memenuhi p<sub>i</sub> &ge; 0 dan &Sigma;<sub>i=1..m</sub> p<sub>i</sub> = 1; pemain kolom memenuhi q<sub>j</sub> &ge; 0 dan &Sigma;<sub>j=1..n</sub> q<sub>j</sub> = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan peluang: (1) pastikan tidak ada peluang negatif; (2) pastikan jumlah seluruh peluang pada tiap pemain tepat sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A lempar koin cocok (Matching Pennies) dengan matriks [[1, &minus;1], [&minus;1, 1]], memilih angka terus menerus akan selalu kalah saat lawan menebak gambar. Memilih acak p = (1/2, 1/2) membuat nilai harapan tepat 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi perilaku pada permainan berurutan (extensive form) atau permainan lebih dari dua pemain.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan konsep strategi murni dan matriks bayaran pada Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira strategi campuran berarti bergantian secara teratur (ABAB) yang justru mudah ditebak lawan.</p>
  </details>

  <details>
  <summary><h3>B. Contoh permainan tanpa pelana</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi permainan yang tidak memiliki keseimbangan strategi murni melalui perbandingan maximin dan minimax.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menguji ketiadaan titik pelana pada matriks 2&times;2 dan menyimpulkan perlunya strategi campuran (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung nilai minimum setiap baris lalu ambil maksimumnya (nilai bawah v<sub>&minus;</sub> = maximin).</li>
    <li>Hitung nilai maksimum setiap kolom lalu ambil minimumnya (nilai atas v<sup>+</sup> = minimax).</li>
    <li>Jika v<sub>&minus;</sub> = v<sup>+</sup>, titik pelana ada (selesai dengan strategi murni).</li>
    <li>Jika v<sub>&minus;</sub> &lt; v<sup>+</sup>, tidak ada titik pelana sehingga strategi campuran wajib digunakan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah strategi campuran muncul tepat bila max<sub>i</sub> min<sub>j</sub> a<sub>ij</sub> &lt; min<sub>j</sub> max<sub>i</sub> a<sub>ij</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek wajib: baris minimum &rarr; maximin; kolom maksimum &rarr; minimax; bandingkan keduanya sebelum menghitung rumus campuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B Strategi Iklan [[4, &minus;1], [0, 3]]: minimum baris adalah (&minus;1, 0) sehingga maximin = 0; maksimum kolom adalah (4, 3) sehingga minimax = 3. Karena 0 &lt; 3, tidak ada titik pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep dasar nilai permainan murni telah diuraikan tuntas pada Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang penentu wajib sebelum memakai rumus penyelesaian 2&times;2 di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai rumus strategi campuran pada permainan bertitik pelana sehingga menghasilkan peluang negatif.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memastikan interpretasi praktis peluang acak terhadap rata-rata bayaran dalam banyak pengulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menafsirkan nilai harapan strategi campuran secara tepat dalam pengulangan permainan (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi campuran menjamin rata-rata jangka panjang, bukan hasil satu putaran tunggal.</li>
    <li>Jika lawan bermain murni terbaik melawan p* optimal, nilai harapan pemain baris tetap sebesar v.</li>
    <li>Nilai permainan v selalu terjepit di antara maximin dan minimax: v<sub>&minus;</sub> &le; v &le; v<sup>+</sup>.</li>
    <li>Uji kewajaran cepat: tolak jawaban v yang berada di luar rentang [v<sub>&minus;</sub>, v<sup>+</sup>].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bayaran harapan: E(p, q) = p<sup>T</sup> A q = &Sigma;<sub>i</sub> &Sigma;<sub>j</sub> p<sub>i</sub> a<sub>ij</sub> q<sub>j</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan p* ke setiap kolom A untuk memverifikasi bahwa semua hasil kolom sama dengan v pada permainan 2&times;2 aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B [[4, &minus;1], [0, 3]] dengan p* = (3/8, 5/8): jika lawan pilih kolom 1, E = (3/8)(4) + (5/8)(0) = 12/8 = 1,5; jika kolom 2, E = (3/8)(&minus;1) + (5/8)(3) = 12/8 = 1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keputusan di bawah risiko acak alam (nature) yang berada di Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi nilai permainan Bab 1 ke rumus langsung Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan bayaran tepat 1,5 pada satu putaran padahal angka yang mungkin muncul hanyalah 4, &minus;1, 0, atau 3.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kondisi kapan strategi campuran memberi keunggulan strategis dibanding strategi murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menilai selisih perbaikan dari maximin menuju nilai permainan campuran v (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada permainan tanpa titik pelana, strategi campuran selalu mengangkat batas jaminan pemain baris dari v<sub>&minus;</sub> ke v.</li>
    <li>Sekaligus menekan kerugian maksimum pemain kolom dari v<sup>+</sup> ke v.</li>
    <li>Strategi campuran optimal bersifat defensif: aman bahkan jika lawan mengetahui vektor peluang kita.</li>
    <li>Bila ada titik pelana, pengacakan tidak menambah nilai harapan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan jaminan pemain baris = v &minus; v<sub>&minus;</sub>; penghematan kerugian pemain kolom = v<sup>+</sup> &minus; v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan v terhadap v<sub>&minus;</sub> dan v<sup>+</sup> dalam satu kalimat keputusan ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B [[4, &minus;1], [0, 3]], pemain baris menaikkan hasil terjamin dari 0 menjadi 1,5 (+1,5), sedangkan pemain kolom memangkas kerugian terjamin dari 3 menjadi 1,5 (&minus;1,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk permainan nol-sum dua orang; permainan bukan nol-sum memerlukan konsep keseimbangan Nash umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju pendalaman makna peluang strategi di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan pemain baris wajib mengubah p* jika lawan mengetahui nilai p* tersebut.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun peluang strategi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca merumuskan himpunan vektor peluang yang sah untuk 2 dan 3 strategi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun dan menguji keabsahan vektor peluang strategi campuran untuk matriks berukuran kecil (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah proporsi bobot (misal 3 banding 5) menjadi vektor peluang (3/8, 5/8).</li>
    <li>Periksa bahwa komponen 0 diperbolehkan (artinya strategi tersebut tidak dipakai).</li>
    <li>Latih konversi pecahan ke desimal dan persen tanpa kehilangan pembulatan.</li>
    <li>Gunakan contoh matriks [[6, 2], [1, 5]] (Model C) untuk memeriksa v<sub>&minus;</sub> dan v<sup>+</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk normalisasi bobot positif w<sub>1</sub>, ..., w<sub>m</sub> adalah p<sub>i</sub> = w<sub>i</sub> / &Sigma;<sub>k</sub> w<sub>k</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan seluruh pembilang pecahan; hasilnya harus persis sama dengan penyebut bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C Diskon Dua Ritel [[6, 2], [1, 5]]: baris min = (2, 1) &rarr; v<sub>&minus;</sub> = 2; kolom max = (6, 5) &rarr; v<sup>+</sup> = 5. Latihan: uji apakah p = (0,6; 0,4) sah secara peluang dan hitung E terhadap kolom 1 dan kolom 2. (Kunci: sah karena 0,6 + 0,4 = 1 dan tiap komponen &ge; 0; E terhadap kolom 1 = 0,6(6) + 0,4(1) = 4,0; E terhadap kolom 2 = 0,6(2) + 0,4(5) = 3,2.)</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian peluang optimal Model C diselesaikan penuh pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kesiapan aljabar pecahan sebelum memasuki Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis vektor peluang seperti (0,4; 0,7) yang jumlahnya 1,1 tanpa normalisasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Peluang strategi</h2></summary>

<p><strong>Catatan:</strong> Membahas penulisan, syarat indiferensi, dan perhitungan bayaran harapan untuk setiap kombinasi strategi campuran pemain baris dan kolom.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa bayaran harapan berbagai pilihan peluang pada Model B Strategi Iklan [[4, &minus;1], [0, 3]].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung nilai harapan E(p, q) untuk pasangan peluang tertentu dan mengamati pergeserannya (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika p = (1/2, 1/2) dan q = (1/2, 1/2), hitung hasil tiap sel dibobot p<sub>i</sub>q<sub>j</sub>.</li>
    <li>Jika lawan mengetahui p = (1/2, 1/2), lawan memilih kolom 2 yang memberi hasil (1/2)(&minus;1)+(1/2)(3) = 1,0 (lebih rendah dari 1,5).</li>
    <li>Jika p = (3/8, 5/8), kedua kolom sama-sama memberi tepat 1,5.</li>
    <li>Prinsip ini disebut prinsip ketidakpedulian (indifference principle).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>E(p, j) = &Sigma;<sub>i</sub> p<sub>i</sub> a<sub>ij</sub> adalah bayaran harapan baris ketika kolom memilih strategi murni j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan baris demi baris dengan p<sub>i</sub> untuk tiap kolom j, lalu bandingkan nilai minimumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B [[4, &minus;1], [0, 3]] dengan p = (1/2, 1/2): kolom 1 memberi 2,0 dan kolom 2 memberi 1,0, sehingga lawan pasti memilih kolom 2 dan pemain baris hanya mendapat 1,0. Dengan p* = (3/8, 5/8), nilai minimum naik ke 1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika pembelajaran berulang (fictitious play).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi intuisi utama di balik penurunan rumus 2&times;2 di Bab 3A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata dari kolom 1 dan kolom 2 seolah lawan memilih secara acak 50:50 walau p tidak seimbang.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi perhitungan dua arah antara perspektif pemain baris dan pemain kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menguji syarat ketidakpedulian bagi kedua pemain secara serentak (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang p* pemain baris dipilih agar pemain kolom tak peduli antara kolom 1 dan kolom 2.</li>
    <li>Peluang q* pemain kolom dipilih agar pemain baris tak peduli antara baris 1 dan baris 2.</li>
    <li>Untuk p* = (3/8, 5/8) dan q* = (1/2, 1/2), hitung E(p*, q*) secara penuh.</li>
    <li>Bandingkan hasil dengan rumus baris per baris maupun kolom per kolom.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat keseimbangan 2&times;2 campuran: E(p*, 1) = E(p*, 2) = v dan E(1, q*) = E(2, q*) = v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji silang ganda: cek E terhadap masing-masing kolom untuk p*, lalu cek E terhadap masing-masing baris untuk q*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C [[6, 2], [1, 5]] dengan p* = (1/2, 1/2) dan q* = (3/8, 5/8): E(1, q*) = (3/8)(6)+(5/8)(2) = 28/8 = 3,5; E(2, q*) = (3/8)(1)+(5/8)(5) = 28/8 = 3,5. Kedua baris seimbang di v = 3,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada matriks lebih besar (3&times;3), tidak semua baris/kolom harus aktif dalam keseimbangan (lihat Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pembuktian cepat kebenaran jawaban pada seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peluang p* hanya ditentukan oleh bayaran baris sendiri tanpa melibatkan struktur kolom lawan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prinsip inti bahwa peluang optimal membuat lawan tidak dapat menghukum strategi kita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjelaskan paradoks mengapa pemain baris memakai kolom lawan untuk menghitung peluang p* (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan p* adalah menyamakan hasil semua kolom lawan sehingga lawan kehilangan celah eksploitasi.</li>
    <li>Sebaliknya, tujuan q* adalah menyamakan hasil semua baris lawan.</li>
    <li>Strategi campuran optimal adalah pelindung terhadap lawan rasional berinformasi penuh.</li>
    <li>Nilai keseimbangan v selalu tunggal meskipun kadang terdapat lebih dari satu pasangan (p*, q*).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip simetri peran: p* menetralkan variasi kolom; q* menetralkan variasi baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis secara eksplisit alasan menyamakan dua ekspresi E sebelum memecahkan persamaan linearnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A [[1, &minus;1], [&minus;1, 1]], menyamakan 1&middot;p<sub>1</sub> + (&minus;1)(1&minus;p<sub>1</sub>) = (&minus;1)p<sub>1</sub> + 1(1&minus;p<sub>1</sub>) menghasilkan 4p<sub>1</sub> = 2, yakni p<sub>1</sub> = 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi non-eksploitatif ini berlaku untuk permainan nol-sum; permainan bukan nol-sum bisa mendorong kerja sama.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca langsung ke rumus tertutup cepat di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menukar vektor peluang pemain baris p* dengan vektor peluang pemain kolom q*.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format pencatatan baku vektor peluang, persamaan ketidakpedulian, dan nilai harapan v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendokumentasikan perhitungan peluang strategi dalam tiga baris rapi (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: pasangan peluang pemain baris p* dan jumlahnya (= 1).</li>
    <li>Baris 2: pasangan peluang pemain kolom q* dan jumlahnya (= 1).</li>
    <li>Baris 3: nilai permainan v beserta bukti E tiap strategi murni lawan.</li>
    <li>Sertakan bentuk pecahan eksak terlebih dahulu baru desimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekaman standar: p* = (p<sub>1</sub>, p<sub>2</sub>), q* = (q<sub>1</sub>, q<sub>2</sub>), v = angka eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Biasakan menjaga pecahan eksak hingga langkah akhir agar tidak timbul selisih pembulatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rekaman Model B: p* = (3/8, 5/8) [jumlah 8/8=1]; q* = (1/2, 1/2) [jumlah 2/2=1]; v = 3/2 = 1,5 (cek kolom: 1,5 dan 1,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan perangkat lunak spreadsheet.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format seragam yang dipakai pada tabel Bab 12 dan laporan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan 1/3 menjadi 0,33 sejak awal sehingga jumlah tiga peluang tampak 0,99 bukan 1.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sensitivitas peluang terhadap perubahan satu sel</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bagaimana perubahan satu angka bayaran menggeser peluang optimal kedua pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memprediksi arah pergeseran p* dan q* saat satu entri matriks dinaikkan (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Naikkan satu entri di baris 1 kolom 1 pada Model B (misal 4 menjadi 5).</li>
    <li>Uji dengan persamaan ketidakpedulian apakah kenaikan a justru menurunkan nilai p<sub>1</sub>.</li>
    <li>Gunakan persamaan ketidakpedulian untuk memastikan intuisi tanpa menebak.</li>
    <li>Catat apakah perubahan besar memunculkan titik pelana baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada [[a, b], [c, d]], p<sub>1</sub> = (d &minus; c) / (a &minus; b &minus; c + d), sehingga p<sub>1</sub> justru bergantung pada a sebagai penyebut!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang p<sub>1</sub> baru sebelum menyimpulkan arah perubahan; jangan hanya mengandalkan tebakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B jika a berubah 4 &rarr; 5 (matriks [[5, &minus;1], [0, 3]]): p<sub>1</sub> turun dari 3/8 (0,375) menjadi 3/9 = 1/3 (0,333), dan v naik dari 1,5 menjadi 15/9 = 5/3 (1,667)! Ini hasil klasik teori permainan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini hanya menyoroti perubahan satu sel tanpa teori analisis kepekaan LP penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pemahaman hubungan antar-entri sebelum rumus umum Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan bayaran baris 1 otomatis memperbesar peluang pemain baris memilih baris 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Penyelesaian dua kali dua</h2></summary>

<p><strong>Catatan:</strong> Menurunkan dan mempraktikkan rumus aljabar cepat (metode oddments dan rumus pecahan tertutup) untuk menyelesaikan setiap permainan 2&times;2 tanpa titik pelana.</p>

  <details>
  <summary><h3>A. Rumus peluang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup p<sub>1</sub>, p<sub>2</sub>, q<sub>1</sub>, q<sub>2</sub>, dan v dari sistem persamaan ketidakpedulian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menurunkan dan menerapkan rumus cepat 2&times;2 untuk matriks A = [[a, b], [c, d]] (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat penggunaan: tidak ada titik pelana sehingga penyebut D = a &minus; b &minus; c + d &ne; 0.</li>
    <li>Dari a&middot;p<sub>1</sub> + c(1&minus;p<sub>1</sub>) = b&middot;p<sub>1</sub> + d(1&minus;p<sub>1</sub>), peroleh p<sub>1</sub> = (d &minus; c)/D dan p<sub>2</sub> = (a &minus; b)/D.</li>
    <li>Dari a&middot;q<sub>1</sub> + b(1&minus;q<sub>1</sub>) = c&middot;q<sub>1</sub> + d(1&minus;q<sub>1</sub>), peroleh q<sub>1</sub> = (d &minus; b)/D dan q<sub>2</sub> = (a &minus; c)/D.</li>
    <li>Nilai permainan: v = (ad &minus; bc) / (a &minus; b &minus; c + d).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D = (a + d) &minus; (b + c); p<sub>1</sub> = (d &minus; c)/D, q<sub>1</sub> = (d &minus; b)/D, v = (ad &minus; bc)/D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hafal trik oddments: selisih absolut dua entri baris 2 ditaruh di baris 1, selisih baris 1 ditaruh di baris 2, lalu bagi dengan jumlahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada Model A [[1, &minus;1], [&minus;1, 1]]: D = 1+1&minus;(&minus;1&minus;1) = 4; p<sub>1</sub> = (1&minus;(&minus;1))/4 = 1/2; q<sub>1</sub> = (1&minus;(&minus;1))/4 = 1/2; v = (1&minus;1)/4 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus tertutup ini hanya sah untuk matriks 2&times;2 tanpa titik pelana; matriks 3&times;3 memakai Bab 6 atau Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung utama di Bab 4, Bab 5, Bab 14, Bab 16, dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pemeriksaan titik pelana sehingga rumus menghasilkan p<sub>1</sub> &lt; 0 atau p<sub>1</sub> &gt; 1.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan Model B [[4, &minus;1], [0, 3]] dan Model C [[6, 2], [1, 5]] dengan rumus tertutup sekaligus metode oddments.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung p*, q*, dan v kedua model secara cepat dan bebas salah tanda (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model B [[4, &minus;1], [0, 3]]: D = (4+3)&minus;(&minus;1+0) = 8.</li>
    <li>p<sub>1</sub> = (3&minus;0)/8 = 3/8, p<sub>2</sub> = 5/8; q<sub>1</sub> = (3&minus;(&minus;1))/8 = 4/8 = 1/2, q<sub>2</sub> = 1/2; v = (12&minus;0)/8 = 3/2.</li>
    <li>Model C [[6, 2], [1, 5]]: D = (6+5)&minus;(2+1) = 8.</li>
    <li>p<sub>1</sub> = (5&minus;1)/8 = 1/2, p<sub>2</sub> = 1/2; q<sub>1</sub> = (5&minus;2)/8 = 3/8, q<sub>2</sub> = 5/8; v = (30&minus;2)/8 = 28/8 = 7/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan matriks 2&times;2: ad &minus; bc. Pada Model C: 6(5)&minus;2(1) = 28.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode oddments sebagai pengecek silang: pada Model B, |4&minus;(&minus;1)|=5 untuk baris 2 dan |0&minus;3|=3 untuk baris 1 &rarr; rasio 3:5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan cepat: selesaikan Drill 14A [[7, 2], [3, 6]] menggunakan kedua metode. Hasil verifikasi: D = 8, p* = (3/8, 5/8), q* = (1/2, 1/2), v = 9/2 = 4,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Interpretasi bisnis Model C dikupas penuh di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kemiripan aljabar Model B dan Model C sebagai latihan penguatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung 3 &minus; (&minus;1) menjadi 2 (bukan 4) sehingga q<sub>1</sub> meleset menjadi 1/4.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun uji balik 3 langkah agar tidak ada kesalahan tanda pada rumus pecahan 2&times;2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memverifikasi p*, q*, dan v hanya dengan perkalian sederhana (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: p<sub>1</sub> + p<sub>2</sub> = 1 dan q<sub>1</sub> + q<sub>2</sub> = 1 dengan semua komponen di [0, 1].</li>
    <li>Cek 2: a&middot;p<sub>1</sub> + c&middot;p<sub>2</sub> = b&middot;p<sub>1</sub> + d&middot;p<sub>2</sub> = v.</li>
    <li>Cek 3: a&middot;q<sub>1</sub> + b&middot;q<sub>2</sub> = c&middot;q<sub>1</sub> + d&middot;q<sub>2</sub> = v.</li>
    <li>Uji kewajaran tambahan: maximin &le; v &le; minimax.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika salah satu persamaan cek gagal menghasilkan v yang sama, pasti ada galat tanda di D atau pembilang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan cek 2 dan cek 3 pada Drill 14C [[8, &minus;2], [&minus;1, 5]]: p*=(3/8,5/8), q*=(7/16,9/16), v=19/8=2,375.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi Drill 14C: kolom 1 = (3/8)(8)+(5/8)(&minus;1) = 19/8; kolom 2 = (3/8)(&minus;2)+(5/8)(5) = 19/8; baris 1 = (7/16)(8)+(9/16)(&minus;2) = 38/16 = 19/8. Cocok sempurna!</p>
  <h4>Batas Cakupan</h4>
  <p>Uji grafis 2&times;2 akan melengkapi uji aljabar ini pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil perhitungan Bab 3B ke gerbang pemeriksaan sistematis Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa p<sub>1</sub> + p<sub>2</sub> = 1 tanpa memasukkan p* ke kedua kolom matriks.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kelebihan rumus tertutup 2&times;2 dan syarat batas berlakunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memutuskan dengan cepat kapan rumus tertutup sah dan kapan harus beralih ke reduksi dominasi atau LP (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cepat, eksak, dan bebas iterasi untuk seluruh permainan 2&times;2 tanpa pelana.</li>
    <li>Dapat dipakai pula pada matriks 3&times;3 atau 2&times;n setelah direduksi menjadi 2&times;2 (Bab 6).</li>
    <li>Wajib didahului uji titik pelana (maximin vs. minimax).</li>
    <li>Untuk 3&times;3 tanpa dominasi, wajib menggunakan program linear (Bab 7).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan: uji pelana &rarr; jika tak ada &amp; ukuran 2&times;2 &rarr; rumus tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selalu nilai D terlebih dahulu; bila |D| besar dan berlawanan tanda, periksa kembali pengurangan (b + c).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model D tereduksi [[5, 2], [1, 4]], D = (5+4)&minus;(2+1) = 6, sehingga p*=(3/6, 3/6)=(1/2, 1/2), q*=(2/6, 4/6)=(1/3, 2/3), v=(20&minus;2)/6=3.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode grafis untuk permainan 2&times;n berada pada perluasan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup prosedur 2&times;2 sebelum memperdalam audit keabsahan hasil di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan penyebut negatif tanpa memperhatikan tanda pembilang sehingga hasil peluang tampak negatif lalu dimutlakkan sembarangan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun lembar hitung ringkas satu kotak untuk setiap permainan 2&times;2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendokumentasikan entri a,b,c,d, nilai D, peluang, dan v dalam satu format standar (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis matriks A dan rentang [v<sub>&minus;</sub>, v<sup>+</sup>] di baris teratas.</li>
    <li>Tulis D, pembilang p<sub>1</sub>, q<sub>1</sub>, dan determinan (ad &minus; bc).</li>
    <li>Tulis hasil akhir p*, q*, dan v.</li>
    <li>Akhiri dengan 1 baris tanda cek silang (v cocok pada 2 kolom dan 2 baris).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Template 4 baris: Matriks &amp; [v<sub>&minus;</sub>, v<sup>+</sup>] &rarr; D &amp; Det &rarr; (p*, q*, v) &rarr; Uji Silang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan template ini di pinggir buku catatan agar waktu pengerjaan 2&times;2 turun di bawah 2 menit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Model B: [[4,&minus;1],[0,3]], [0, 3] &rarr; D=8, Det=12 &rarr; p*=(3/8,5/8), q*=(1/2,1/2), v=3/2 &rarr; Cek: K1=12/8, K2=12/8, B1=3/2, B2=3/2 OK.</p>
  <h4>Batas Cakupan</h4>
  <p>Format ini khusus untuk perhitungan manual 2&times;2.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat seluruh pengerjaan latihan di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencatatan v<sub>&minus;</sub> dan v<sup>+</sup> sehingga lupa bahwa matriks sebenarnya bertitik pelana.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Memeriksa hasil penyelesaian</h2></summary>

<p><strong>Catatan:</strong> Membangun disiplin verifikasi menyeluruh atas setiap kandidat solusi strategi campuran: non-negativitas peluang, jumlah satu, dan jaminan kesetimbangan nilai harapan.</p>

  <details>
  <summary><h3>A. Peluang tak negatif</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada satu pun komponen peluang p<sub>i</sub> atau q<sub>j</sub> yang bernilai negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendeteksi penyebab munculnya peluang negatif dan memperbaikinya dengan tepat (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak peluang: p<sub>i</sub> &ge; 0 dan q<sub>j</sub> &ge; 0 untuk seluruh i, j.</li>
    <li>Peluang negatif pada rumus 2&times;2 adalah tanda pasti bahwa permainan sebenarnya memiliki titik pelana atau terjadi kesalahan tanda aljabar.</li>
    <li>Nilai 0 diperbolehkan (artinya strategi murni tersebut tidak pernah dipilih).</li>
    <li>Selalu periksa ulang tanda penyebut D = (a + d) &minus; (b + c).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat domain probabilitas: 0 &le; p<sub>i</sub> &le; 1 dan 0 &le; q<sub>j</sub> &le; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika rumus memberi p<sub>1</sub> &lt; 0, berhenti segera dan hitung ulang baris minimum (maximin) serta kolom maksimum (minimax).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Drill 14B [[5, 3], [4, 2]]: bila siswa lupa uji pelana dan memaksakan rumus, D = (5+2)&minus;(3+4) = 0 (pembagian dengan nol!). Pemeriksaan awal langsung menunjukkan maximin = minimax = 3 di (1,2), jadi p*=(1,0), q*=(0,1).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus penyebut D = 0 muncul saat ada dua entri sama atau dominasi kuat yang melahirkan titik pelana.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah kaprah klasik yang diulas lagi di Bab 13A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai mutlak dari peluang negatif seolah-olah &minus;0,2 bisa diganti menjadi +0,2.</p>
  </details>

  <details>
  <summary><h3>B. Jumlah peluang satu</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa normalisasi vektor peluang p dan q agar tepat berjumlah 1 baik dalam pecahan maupun desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengaudit penjumlahan peluang dan mendeteksi kesalahan pembulatan dini (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah peluang baris wajib tepat 1: &Sigma;<sub>i</sub> p<sub>i</sub> = 1.</li>
    <li>Jumlah peluang kolom wajib tepat 1: &Sigma;<sub>j</sub> q<sub>j</sub> = 1.</li>
    <li>Gunakan pecahan eksak saat menghitung selisih 1 &minus; p<sub>1</sub>.</li>
    <li>Pada 3&times;3, jumlah ketiga pecahan berpenyebut sama harus tepat sama dengan penyebutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normalisasi: &Sigma;<sub>i=1..m</sub> p<sub>i</sub> = 1 dan &Sigma;<sub>j=1..n</sub> q<sub>j</sub> = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung penjumlahan pembilang pada tiap vektor sebelum menulis jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model E (3&times;3 tanpa dominasi), p* = (43/109, 34/109, 32/109): cek 43+34+32 = 109 (tepat 1!). Untuk q* = (35/109, 9/109, 65/109): cek 35+9+65 = 109 (tepat 1!).</p>
  <h4>Batas Cakupan</h4>
  <p>Desimal pembulatan (0,394 + 0,312 + 0,294 = 1,000) kadang meleset 0,001; selalu cantumkan pecahan eksak bila ada.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat probabilitas dasar ke keluaran solusi LP Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis p = (43/109, 34/109, 30/109) akibat salah kurang 109 &minus; 77.</p>
  </details>

  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan audit lengkap 4 tahap pada hasil solusi Model D tereduksi dan Model E penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengaudit vektor peluang campuran pada permainan 2&times;2 maupun 3&times;3 (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: uji non-negativitas seluruh entri p dan q.</li>
    <li>Tahap 2: uji jumlah total = 1.</li>
    <li>Tahap 3: kalikan p<sup>T</sup> A dan cek semua kolom aktif = v, kolom tak aktif &ge; v.</li>
    <li>Tahap 4: kalikan A q dan cek semua baris aktif = v, baris tak aktif &le; v.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji optimalitas LP (komplementer): (p<sup>T</sup>A)<sub>j</sub> &ge; v untuk semua j, dan (Aq)<sub>i</sub> &le; v untuk semua i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada strategi yang berpeluang 0 (didominasi), nilai harapannya boleh lebih buruk dari v dan justru membuktikan strategi tersebut layak ditinggalkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model D 3&times;3 [[5,2,6],[1,4,5],[0,1,3]] dengan p*=(1/2,1/2,0) dan q*=(1/3,2/3,0): p<sup>T</sup>A = (3, 3, 5,5) (semua &ge; 3!); Aq = (3, 3, 2/3) (semua &le; 3!). Terbukti optimal global di v = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi ini berlaku sebagai bukti tuntas tanpa perlu mengulang seluruh pivot simplex.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan kepercayaan terhadap hasil reduksi dominasi Bab 6 dan LP Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil kolom ketiga 5,5 &ne; 3 menandakan hitungan salah, padahal pemain kolom meminimumkan kerugian sehingga 5,5 memang lebih buruk baginya.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan 4 daftar periksa emas sebelum menyatakan sebuah solusi strategi campuran sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengidentifikasi secara cepat apakah suatu jawaban siap dilaporkan atau masih cacat (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: semua peluang &ge; 0.</li>
    <li>Cek 2: &Sigma;p = 1 dan &Sigma;q = 1.</li>
    <li>Cek 3: v<sub>&minus;</sub> &le; v &le; v<sup>+</sup>.</li>
    <li>Cek 4: seluruh baris &le; v (melawan q*) dan seluruh kolom &ge; v (melawan p*).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat syarat bersama bersifat perlu dan cukup untuk optimalitas nol-sum dua orang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tempelkan tanda centang di samping setiap syarat setelah menghitung langsung dengan tangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu jawaban menyatakan v = 5 pada Model C [[6,2],[1,5]] padahal v<sup>+</sup> = 5 dan tak ada titik pelana, langsung tolak karena v sejati wajib ketat di bawah 5 (yakni 3,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pada permainan bertitik pelana, batas v<sub>&minus;</sub> = v = v<sup>+</sup> berlaku sebagai kesamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar verifikasi bagi nilai permainan campuran di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satu sisi pemain (baris saja) tanpa memastikan syarat kolom terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan audit jawaban salah</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketajaman mendeteksi kesalahan tersembunyi pada tiga kandidat jawaban yang tampak meyakinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menemukan cacat spesifik pada jawaban strategi campuran yang keliru (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat 1 (Model B): p = (1/2, 1/2), q = (1/2, 1/2), v = 1,5. Uji! Ternyata kolom 2 memberi 1,0 &ne; 1,5 (SALAH).</li>
    <li>Kandidat 2 (Model A): p = (1/3, 2/3), q = (1/2, 1/2), v = 0. Uji! Kolom 1 memberi &minus;1/3 &ne; 0 (SALAH).</li>
    <li>Kandidat 3 (Model C): p = (0,6; 0,4), q = (0,4; 0,6), v = 3,5. Uji! Kolom 1 = 4,0 &ne; 3,5 (SALAH).</li>
    <li>Pelajaran: rata-rata keseluruhan (p<sup>T</sup>Aq) bisa kebetulan terlihat benar padahal melanggar syarat ketidakpedulian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling licik adalah jawaban dengan p<sup>T</sup>Aq = v tetapi tidak melindungi tiap kolom murni secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung E terhadap setiap strategi murni lawan satu per satu, bukan hanya E(p, q) tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Kandidat 1 Model B, kebetulan (1/4)(4&minus;1+0+3) = 1,5, sehingga tampak benar! Namun bila lawan memainkan kolom 2 terus menerus, pemain baris cuma mendapat 1,0, bukan 1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh audit ini langsung melengkapi daftar jebakan Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketelitian pemeriksaan sebelum melangkah ke Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Puas dengan angka p<sup>T</sup>Aq = v tanpa memeriksa masing-masing kolom secara individual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Nilai permainan campuran</h2></summary>

<p><strong>Catatan:</strong> Memperdalam makna, sifat pergeseran konstanta, dan penskalaan nilai permainan v pada strategi campuran.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan membandingkan nilai permainan v pada keempat model utama (A, B, C, dan D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membaca siapa yang diuntungkan dan berapa besar keunggulan dari tanda serta besar nilai v (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model A Matching Pennies: v = 0 (permainan adil / fair game).</li>
    <li>Model B Strategi Iklan: v = +1,5 (menguntungkan pemain baris 1,5 satuan/putaran).</li>
    <li>Model C Diskon Dua Ritel: v = +3,5 (menguntungkan ritel baris 3,5 poin pangsa pasar).</li>
    <li>Model E (3&times;3): v = &minus;99/109 &approx; &minus;0,9083 (menguntungkan pemain kolom!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permainan disebut adil (fair) jika v = 0; memihak baris jika v &gt; 0; memihak kolom jika v &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tanda + atau &minus; secara tegas dan sertakan satuan nyata (rupiah, poin persen, skor) pada setiap nilai v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model E, nilai v negatif (&minus;0,9083) bukan berarti salah hitung; itu menunjukkan matriks tersebut secara struktural memang lebih menguntungkan pemain kolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Permainan konstan-sum (misal pangsa pasar berjumlah 100%) bersifat setara secara strategis dengan nol-sum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan nilai numerik Bab 3 dan Bab 4 ke dalam tafsir ekonomi yang jelas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak nilai permainan negatif karena mengira v harus selalu &ge; 0.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat translasi konstanta (+k) yang dipakai saat mengubah permainan ke bentuk Program Linear (Bab 7).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membuktikan bahwa menambah konstanta k ke seluruh entri matriks tidak mengubah p* dan q* tetapi menggeser v menjadi v + k (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan bilangan k &gt; 0 ke semua sel sehingga seluruh a'<sub>ij</sub> = a<sub>ij</sub> + k &gt; 0.</li>
    <li>Peluang optimal p* dan q* tetap identik karena &Sigma;p<sub>i</sub> = 1 dan &Sigma;q<sub>j</sub> = 1.</li>
    <li>Nilai permainan baru menjadi v' = v + k.</li>
    <li>Setelah selesai, kembalikan ke nilai asli: v = v' &minus; k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat invariansi translasi: p*(A + kJ) = p*(A), q*(A + kJ) = q*(A), v(A + kJ) = v(A) + k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih k = |min(a<sub>ij</sub>)| + 1 agar seluruh entri matriks positif ketat sebelum membentuk LP di Bab 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A [[1, &minus;1], [&minus;1, 1]], tambahkan k = 2 sehingga menjadi [[3, 1], [1, 3]]. Hasilnya p*=(1/2, 1/2), q*=(1/2, 1/2), dan v' = 2. Kurangkan k=2: v = 2 &minus; 2 = 0 (identik!).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan pernah lupa mengurangkan kembali k pada langkah akhir!</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan teknis mutlak menuju formulasi Program Linear di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan k dari v' sehingga permainan adil Model A salah dilaporkan bernilai v = 2.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan sifat penskalaan positif (&alpha; &gt; 0) dan dampak perubahan satuan uang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjelaskan pengaruh perubahan satuan (misal ribuan ke jutaan rupiah) terhadap p*, q*, dan v (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengalikan seluruh matriks dengan &alpha; &gt; 0 tidak mengubah strategi campuran optimal p* dan q*.</li>
    <li>Nilai permainan ikut terkalikan sebesar &alpha;: v(&alpha;A) = &alpha;&middot;v(A).</li>
    <li>Sifat ini memastikan satuan uang (rupiah vs. ribu rupiah) tidak mengubah keputusan taktis.</li>
    <li>Peringatan: mengalikan dengan bilangan negatif (&minus;1) membalik peran pemaksimum dan peminimum!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat homogenitas positif: v(&alpha;A) = &alpha;v(A) untuk setiap &alpha; &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi seluruh entri matriks dengan faktor persekutuan terbesar (FPB) bila angkanya besar agar hitung manual tetap ringan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika matriks Model C [[6,2],[1,5]] dinyatakan dalam ratusan juta rupiah [[600,200],[100,500]], peluang tetap p*=(1/2,1/2), q*=(3/8,5/8), dan nilai permainan otomatis menjadi 350 juta rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Penskalaan hanya berlaku untuk konstanta sama pada seluruh entri, bukan berbeda tiap baris.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah pengerjaan soal cerita berskala rupiah besar di Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peluang p* ikut dikalikan 100 saat seluruh matriks dikalikan 100.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan nilai permainan lengkap dengan rentang [v<sub>&minus;</sub>, v<sup>+</sup>] dan pergeseran konstanta k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mencatat nilai permainan asli, nilai geser, dan interpretasi keuntungan dalam satu tabel ringkas (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat v<sub>&minus;</sub>, v, dan v<sup>+</sup> berdampingan.</li>
    <li>Tulis konstanta k bila translasi digunakan, dan tandai v = v' &minus; k.</li>
    <li>Sebutkan pihak yang diuntungkan (baris, kolom, atau adil).</li>
    <li>Sertakan satuan asli dari narasi soal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek konsistensi tabel: v<sub>&minus;</sub> &le; v &le; v<sup>+</sup> selalu terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu kolom 'Keuntungan Relatif' untuk memudahkan pembaca bisnis menangkap inti angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan Model B: v<sub>&minus;</sub>=0, v=+1,5, v<sup>+</sup>=3 (memihak pemain baris); Model E: v<sub>&minus;</sub> = &minus;2, v = &minus;0,9083, v<sup>+</sup> = 2 (dari max(min baris) = max(&minus;3, &minus;2, &minus;6) = &minus;2 dan min(max kolom) = min(3, 4, 2) = 2), sehingga &minus;2 &le; &minus;0,9083 &le; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan ringkasan permainan nol-sum dua orang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat saat menaksir kewajaran nilai permainan di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat v' hasil geser konstanta tanpa memisahkan label dari v asli.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa batas nilai permainan pada matriks 3&times;3</h3></summary>
  <p><strong>Catatan:</strong> Melatih estimasi cepat rentang [v<sub>&minus;</sub>, v<sup>+</sup>] pada matriks lebih besar sebelum menjalankan LP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mempersempit taksiran nilai permainan pada Model E dan Model F (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model F (Batu-Gunting-Kertas): [[0,1,&minus;1],[&minus;1,0,1],[1,&minus;1,0]], v<sub>&minus;</sub>=&minus;1, v<sup>+</sup>=+1.</li>
    <li>Karena matriks bersifat anti-simetris (A<sup>T</sup> = &minus;A), otomatis v = 0 tanpa perlu hitung LP!</li>
    <li>Model E: baris min = (&minus;3, &minus;2, &minus;6) &rarr; v<sub>&minus;</sub>=&minus;2; kolom max = (3, 4, 2) &rarr; v<sup>+</sup>=2.</li>
    <li>Solusi eksak v = &minus;99/109 (&approx; &minus;0,9083) berada tepat di dalam [&minus;2, +2].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema simetri: setiap permainan dengan A<sup>T</sup> = &minus;A selalu memiliki v = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa sifat anti-simetris lebih dulu pada matriks persegi; jika berlaku, nilai v pasti nol!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model F [[0,1,&minus;1],[&minus;1,0,1],[1,&minus;1,0]], karena simetris berputar dan anti-simetris, pemain baris dan kolom sama-sama bermain seragam (1/3, 1/3, 1/3) dengan nilai v = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Permainan anti-simetris yang tidak berputar mungkin memiliki peluang tak seragam walau v tetap 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi langsung untuk latihan 3&times;3 di Bab 6, Bab 7, dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pivot LP panjang untuk matriks Batu-Gunting-Kertas padahal v = 0 langsung tampak dari sifat anti-simetrinya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Penyelesaian tiga kali tiga dengan dominasi</h2></summary>

<p><strong>Catatan:</strong> Mempelajari aturan reduksi dominasi baris dan kolom untuk memangkas matriks 3&times;3 menjadi 2&times;2 yang mudah diselesaikan dengan rumus tertutup Bab 3.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi Model D [[5,2,6],[1,4,5],[0,1,3]] langkah demi langkah hingga menjadi matriks 2&times;2 [[5,2],[1,4]].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghapus baris yang didominasi dan kolom yang didominasi secara sah tanpa mengubah nilai permainan (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan baris (pemaksimum): hapus baris X jika ada baris Y lain yang seluruh entrinya &ge; baris X.</li>
    <li>Aturan kolom (peminimum): hapus kolom X jika ada kolom Y lain yang seluruh entrinya &le; kolom X.</li>
    <li>Pada Model D, bandingkan Baris 3 (0, 1, 3) dengan Baris 1 (5, 2, 6): 0&le;5, 1&le;2, 3&le;6 &rarr; hapus Baris 3!</li>
    <li>Pada sisa 2&times;3 [[5,2,6],[1,4,5]], bandingkan Kolom 3 (6, 5) dengan Kolom 2 (2, 4): 6&ge;2, 5&ge;4 &rarr; hapus Kolom 3!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dominasi baris: Y mendominasi X bila a<sub>Yj</sub> &ge; a<sub>Xj</sub> untuk semua j. Dominasi kolom: Y mendominasi X bila a<sub>iY</sub> &le; a<sub>iX</sub> untuk semua i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat perbedaan arah: pemain baris membuang yang lebih KECIL; pemain kolom membuang yang lebih BESAR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah menghapus Baris 3 dan Kolom 3, tersisa 2&times;2 [[5, 2], [1, 4]]. Gunakan rumus Bab 3: D = (5+4)&minus;(2+1) = 6, p* = (1/2, 1/2), q* = (1/3, 2/3), v = 3. Kembalikan ke ukuran 3&times;3 dengan memberi peluang 0 pada strategi terhapus: p* = (1/2, 1/2, 0), q* = (1/3, 2/3, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Dominasi campuran (rata-rata dua baris mendominasi satu baris lain) jarang dipakai di pemula dan tidak wajib bila LP tersedia.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan analisis matriks dengan rumus cepat Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik arah pada pemain kolom: menghapus kolom yang nilainya paling kecil alih-alih paling besar.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kembali vektor peluang 3&times;3 hasil reduksi terhadap matriks asli lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membuktikan bahwa strategi yang dihapus memang berpeluang 0 secara optimal (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung p<sup>T</sup>A untuk seluruh 3 kolom matriks asli.</li>
    <li>Hitung Aq untuk seluruh 3 baris matriks asli.</li>
    <li>Pastikan semua kolom &ge; v dan semua baris &le; v.</li>
    <li>Periksa bahwa |p| = 1 dan |q| = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah reduksi dominasi: entri kolom terhapus &ge; v (melawan p*) dan entri baris terhapus &le; v (melawan q*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menghapus strategi dari jawaban akhir tanpa memberi angka peluang 0 di posisi aslinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek Model D dengan p*=(1/2,1/2,0) dan q*=(1/3,2/3,0): Kolom 3 memberi (1/2)(6)+(1/2)(5) = 5,5 &gt; 3 (aman!); Baris 3 memberi (1/3)(0)+(2/3)(1) = 2/3 &lt; 3 (aman!).</p>
  <h4>Batas Cakupan</h4>
  <p>Dominasi ketat menjamin peluang optimal strategi terhapus selalu 0.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kehilangan dimensi saat menuliskan hasil akhir 3&times;3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan p* = (1/2, 1/2) saja tanpa menuliskan angka 0 untuk Baris 3 yang telah dihapus.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui batas metode dominasi ketika tidak ada lagi baris atau kolom yang dapat dihapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengenali matriks tak tereduksi dan segera beralih ke program linear (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode dominasi hanya bekerja jika satu strategi selalu kalah (atau sama) di setiap kolom/baris.</li>
    <li>Jika tidak ada pasangan yang memenuhi ketaksamaan menyeluruh, dominasi murni berhenti.</li>
    <li>Perhatikan Model E [[3,&minus;1,&minus;3],[&minus;2,4,&minus;1],[&minus;5,&minus;6,2]]: tidak ada baris atau kolom yang terdominasi!</li>
    <li>Saat dominasi berhenti di ukuran 3&times;3, langsung pindah ke formulasi LP di Bab 7.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks tanpa dominasi murni memerlukan penyelesaian sistem pertaksamaan LP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi waktu mencari dominasi maksimal 1 menit; jika gagal, langsung susun model LP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model E: Baris 1 unggul di kolom 1 (3), Baris 2 di kolom 2 (4), Baris 3 di kolom 3 (2). Karena tiap baris menang di satu kolom berbeda, tidak satu pun bisa dihapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Juga berlaku pada Model F Batu-Gunting-Kertas (tiap pilihan menang 1, seri 1, kalah 1).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi perlunya Bab 7 (Penyelesaian 3&times;3 dengan Program Linear).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus Baris 3 di Model E hanya karena memiliki angka &minus;6 padahal di kolom 3 ia justru tertinggi (+2).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan urutan penghapusan baris dan kolom secara berurutan agar dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mencatat alasan setiap penghapusan strategi secara ringkas (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis langkah 1: strategi yang dihapus, strategi pendominasi, dan bukti angka tiap pasangan.</li>
    <li>Tulis matriks sisa hasil pemangkasan.</li>
    <li>Tulis solusi 2&times;2 dan pemulihan vektor 3&times;3 (sisipkan 0).</li>
    <li>Sertakan hasil cek silang pada matriks asli.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jejak reduksi: 'B<sub>3</sub> &le; B<sub>1</sub> &rarr; hapus B<sub>3</sub>; K<sub>3</sub> &ge; K<sub>2</sub> &rarr; hapus K<sub>3</sub>'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek ulang dominasi pada matriks sisa karena penghapusan kolom sering memunculkan dominasi baris baru!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Log Model D: (1) B3=(0,1,3) &le; B1=(5,2,6) &rarr; hapus B3; (2) K3=(6,5) &ge; K2=(2,4) &rarr; hapus K3; (3) Sisa [[5,2],[1,4]] &rarr; p*=(1/2,1/2,0), q*=(1/3,2/3,0), v=3.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan hanya mencakup dominasi murni.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada latihan Bab 15A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus dua baris sekaligus tanpa menuliskan baris mana yang mendominasi masing-masing.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun strategi dominasi bertahap</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan memeriksa apakah penghapusan satu baris memicu penghapusan kolom di tahap berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu melakukan reduksi dominasi bergantian (iterated elimination) hingga matriks 2&times;2 atau 1&times;1 (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek seluruh baris dulu, lalu seluruh kolom.</li>
    <li>Setelah satu kolom hilang, periksa ulang baris yang tadinya hampir terdominasi.</li>
    <li>Pada matriks 3&times;3, proses bisa berhenti di 2&times;2 (strategi campuran) atau bahkan 1&times;1 (titik pelana).</li>
    <li>Perhatikan urutan penghapusan tidak mengubah nilai v akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eliminasi berulang (iterated dominance) selalu menjaga nilai permainan v dan minimal satu keseimbangan optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri nomor langkah (L1, L2, ...) di sebelah baris/kolom yang dicoret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model D, sebelum B3 dihapus, K3=(6,5,3) tampak kalah dari K2=(2,4,1) juga (sebenarnya sudah terdominasi di semua 3 baris), sedangkan K1=(5,1,0) tidak selalu &le; K3 karena 0 &lt; 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika tersisa 2&times;3 tanpa dominasi lanjutan, selesaikan dengan metode grafis perluasan atau LP.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan pembaca menghadapi soal campuran di Bab 15C.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa dominasi setelah hanya satu putaran baris padahal penghapusan kolom berikutnya sangat mudah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Penyelesaian tiga kali tiga dengan program linear</h2></summary>

<p><strong>Catatan:</strong> Mengubah permainan nol-sum 3&times;3 tanpa dominasi (Model E) menjadi pasangan Program Linear primal-dual sehingga seluruh strategi optimal dan nilai permainan terhitung pasti.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan Model E [[3,&minus;1,&minus;3],[&minus;2,4,&minus;1],[&minus;5,&minus;6,2]] ke bentuk LP standar setelah translasi konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun model LP primal (pemain baris) dan dual (pemain kolom) dari matriks 3&times;3 (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari entri terkecil Model E: &minus;6. Tambahkan konstanta k = 7 agar seluruh entri positif (&ge; 1).</li>
    <li>Matriks geser A' = [[10, 6, 4], [5, 11, 6], [2, 1, 9]] sehingga pasti v' = v + 7 &gt; 0.</li>
    <li>Peubah baru pemain baris: y<sub>i</sub> = p<sub>i</sub> / v' &ge; 0 dengan tujuan Min W = y<sub>1</sub> + y<sub>2</sub> + y<sub>3</sub>.</li>
    <li>Kendala tiap kolom: 10y<sub>1</sub>+5y<sub>2</sub>+2y<sub>3</sub> &ge; 1; 6y<sub>1</sub>+11y<sub>2</sub>+y<sub>3</sub> &ge; 1; 4y<sub>1</sub>+6y<sub>2</sub>+9y<sub>3</sub> &ge; 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LP Pemain Baris: Min W = &Sigma;y<sub>i</sub> s.t. A'<sup>T</sup>y &ge; 1, y &ge; 0; dengan v' = 1/W* dan p<sub>i</sub>* = y<sub>i</sub>* &middot; v'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu geser matriks dengan k &gt; |min(a<sub>ij</sub>)| terlebih dahulu agar pembagian p<sub>i</sub>/v' terjamin sah (v' &gt; 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah diselesaikan (dengan simplex atau perangkat lunak), diperoleh W* = 109/664 &approx; 0,164157, sehingga v' = 664/109 &approx; 6,091743. Kurangkan k=7: v = 664/109 &minus; 7 = &minus;99/109 &approx; &minus;0,9083!</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma simplex untuk memecahkan LP tidak diulang di sini karena telah tuntas di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung antara teori permainan Buku 40 dan pemrograman linear Buku 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan v ketika v bernilai negatif atau nol tanpa melakukan translasi konstanta k lebih dulu.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan peubah LP (y*, z*) menjadi peluang asli (p*, q*) dan menguji seluruh kendala matriks asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengonversi solusi LP ke vektor peluang eksak dan memverifikasi keseimbangannya (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari y* = (43/664, 34/664, 32/664), kalikan dengan v' = 664/109 &rarr; p* = (43/109, 34/109, 32/109).</li>
    <li>Dari solusi dual pemain kolom z* = (35/664, 9/664, 65/664), kalikan dengan v' &rarr; q* = (35/109, 9/109, 65/109).</li>
    <li>Cek jumlah: 43+34+32 = 109 (pas 1) dan 35+9+65 = 109 (pas 1).</li>
    <li>Cek kolom 1 matriks asli melawan p*: (43(3)+34(&minus;2)+32(&minus;5))/109 = (129&minus;68&minus;160)/109 = &minus;99/109.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan primal-dual LP: Min W = &Sigma;y<sub>i</sub> = Max Z = &Sigma;z<sub>j</sub> = 1/v'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung ketiga kolom melawan p* dan ketiga baris melawan q* pada matriks asli (bukan matriks geser A').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek baris 1 melawan q*: (35(3)+9(&minus;1)+65(&minus;3))/109 = (105&minus;9&minus;195)/109 = &minus;99/109; baris 2: (&minus;70+36&minus;65)/109 = &minus;99/109; baris 3: (&minus;175&minus;54+130)/109 = &minus;99/109. Seluruhnya tepat sama!</p>
  <h4>Batas Cakupan</h4>
  <p>Memverifikasi angka desimal pembulatan (0,3945; 0,3119; 0,2936) memberi hasil &approx; &minus;0,9083.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung teorema dualitas kuat Buku 18 ke kesetaraan nilai permainan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan y* dengan W* alih-alih membaginya (atau mengalikan dengan 1/W* = v').</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum mengapa formulasi LP menjadi metode umum terkuat untuk seluruh permainan matriks m&times;n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menilai kapan LP wajib dipakai dan hubungan langsungnya dengan dualitas (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap permainan nol-sum dua orang berukuran m&times;n apa pun pasti memiliki solusi melalui LP.</li>
    <li>Pemain baris memecahkan masalah minimasi &Sigma;y<sub>i</sub>, sedangkan pemain kolom memecahkan dual maksimasi &Sigma;z<sub>j</sub>.</li>
    <li>Dualitas kuat LP menjamin kedua pemain memperoleh nilai permainan v yang tepat sama.</li>
    <li>LP otomatis mengabaikan strategi terdominasi dengan menetapkan y<sub>i</sub>* = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dual Pemain Kolom: Max Z = &Sigma;z<sub>j</sub> s.t. A'z &le; 1, z &ge; 0; dengan z<sub>j</sub> = q<sub>j</sub> / v'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan LP untuk semua matriks 3&times;3 ke atas yang lolos dari uji pelana dan dominasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meski Model E memiliki pecahan berpenyebut 109 yang rumit bila dicari secara grafis, formulasi LP menyelesaikannya secara sistematis dalam satu kali eksekusi solver.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori algoritma simplex dua fase dan dualitas LP tidak diulang di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bukti konseptual utama bagi Bab 10 (Kesetaraan nilai maximin dan minimax).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda pertaksamaan antara LP pemain baris (&ge; 1) dan LP pemain kolom (&le; 1).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format dokumentasi standar untuk transformasi matriks permainan ke model LP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mencatat konstanta geser k, kendala primal-dual, dan solusi balik dalam satu lembar ringkas (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat entri terkecil matriks dan konstanta geser k.</li>
    <li>Tuliskan 3 kendala &ge; 1 untuk pemain baris (atau &le; 1 untuk pemain kolom).</li>
    <li>Catat W* (= Z*), v' = 1/W*, lalu v = v' &minus; k.</li>
    <li>Catat vektor p*, q*, dan hasil uji terhadap seluruh baris dan kolom asli.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekaman LP lengkap: (A, k, A', W*, v', v, p*, q*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri kotak tebal pada langkah 'v = v' &minus; k' agar pembaca tidak pernah tertukar antara v' dan v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rekaman ringkas Model E: k=7 &rarr; W*=109/664 &rarr; v'=664/109 &rarr; v=&minus;99/109 (&minus;0,9083); p*=(43/109, 34/109, 32/109); q*=(35/109, 9/109, 65/109).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan satu merek perangkat lunak solver tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali sebagai acuan kunci pada latihan Bab 15B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis y* dan z* langsung sebagai peluang tanpa mengalikannya dengan v'.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun formulasi LP dari matriks baru</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan menerjemahkan matriks 3&times;3 sembarang (Model F) ke dalam model LP primal-dual lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merumuskan konstanta geser, peubah, fungsi tujuan, dan kendala LP tanpa salah tanda (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan Model F [[0, 1, &minus;1], [&minus;1, 0, 1], [1, &minus;1, 0]].</li>
    <li>Pilih konstanta geser k = 2 agar seluruh entri menjadi {1, 2, 3} &gt; 0.</li>
    <li>Matriks geser A' = [[2, 3, 1], [1, 2, 3], [3, 1, 2]].</li>
    <li>Tulis LP minimasi pemain baris: Min W = y<sub>1</sub>+y<sub>2</sub>+y<sub>3</sub> s.t. 2y<sub>1</sub>+y<sub>2</sub>+3y<sub>3</sub>&ge;1, 3y<sub>1</sub>+2y<sub>2</sub>+y<sub>3</sub>&ge;1, y<sub>1</sub>+3y<sub>2</sub>+2y<sub>3</sub>&ge;1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi simetri A': y<sub>1</sub>=y<sub>2</sub>=y<sub>3</sub>=1/6 &rarr; W* = 3/6 = 1/2 &rarr; v' = 2 &rarr; v = 2 &minus; 2 = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek semua kendala: (2+1+3)/6 = 6/6 = 1 (pas!); p* = (1/6)(2) = 1/3 untuk tiap pilihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan ini membuktikan secara langsung bagaimana LP mereproduksi hasil simetri Model F (Batu-Gunting-Kertas): p* = q* = (1/3, 1/3, 1/3) dan v = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak perlu menjalankan simplex penuh bila simetri sudah terlihat langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian metode komputasi (Bab 6&ndash;7) sebelum memperdalam prinsip maximin-minimax (Bab 8&ndash;10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Model F tidak dapat diformulasikan sebagai LP hanya karena entri diagonalnya nol dan ada angka negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Prinsip maximin</h2></summary>

<p><strong>Catatan:</strong> Mengkaji strategi defensif pemain baris untuk memaksimalkan hasil terburuk yang mungkin diterima baik pada strategi murni maupun strategi campuran.</p>

  <details>
  <summary><h3>A. Memaksimalkan hasil terburuk</h3></summary>
  <p><strong>Catatan:</strong> Memahami logika kehati-hatian pemain baris: menganggap lawan selalu merespons dengan tindakan paling merugikan kita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merumuskan sasaran maximin pemain baris dalam notasi matematis maupun bahasa bisnis (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap strategi p, tentukan skenario terburuknya: min<sub>j</sub> E(p, j).</li>
    <li>Pilih strategi p* yang membuat nilai skenario terburuk tersebut sebesar mungkin.</li>
    <li>Pada strategi murni, kandidat terbatas pada {1, ..., m} baris.</li>
    <li>Pada strategi campuran, p* boleh mengambil titik mana pun pada simpleks peluang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Maximin murni: v<sub>&minus;</sub> = max<sub>i</sub> min<sub>j</sub> a<sub>ij</sub>. Maximin campuran: v<sub>baris</sub> = max<sub>p</sub> min<sub>j</sub> (&Sigma;<sub>i</sub> p<sub>i</sub> a<sub>ij</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis minimum tiap kolom sebagai batas atas bagi pemain baris, lalu pilih p yang memaksimalkan batas bawah bersama tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B [[4, &minus;1], [0, 3]]: strategi murni baris 1 terburuknya &minus;1; baris 2 terburuknya 0 (maximin murni = 0). Strategi campuran p*=(3/8, 5/8) mengangkat hasil terburuk menjadi tepat 1,5!</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip maximin di sini diterapkan melawan lawan rasional cerdas, bukan melawan alam acak (Buku 37).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan simetris langsung dengan prinsip minimax pemain kolom di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira strategi maximin berarti mencari angka terbesar di seluruh tabel (optimis) alih-alih mengamankan batas bawah.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil maximin murni dan maximin campuran pada Model C Diskon Dua Ritel [[6, 2], [1, 5]].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung jaminan minimum pemain baris untuk berbagai p dan menemukan puncak maximinnya (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1 murni (p<sub>1</sub>=1): jaminan min(6, 2) = 2.</li>
    <li>Baris 2 murni (p<sub>1</sub>=0): jaminan min(1, 5) = 1.</li>
    <li>Uji p<sub>1</sub> = 0,25: K1 = 0,25(6)+0,75(1) = 2,25; K2 = 0,25(2)+0,75(5) = 4,25 &rarr; min = 2,25.</li>
    <li>Uji p<sub>1</sub> = 0,50: K1 = 0,5(6)+0,5(1) = 3,5; K2 = 0,5(2)+0,5(5) = 3,5 &rarr; min = 3,5 (PUNCAK!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi batas bawah pemain baris: g(p<sub>1</sub>) = min(1 + 5p<sub>1</sub>, 5 &minus; 3p<sub>1</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Puncak fungsi min dua garis terjadi tepat di titik potongnya: 1 + 5p<sub>1</sub> = 5 &minus; 3p<sub>1</sub> &rarr; 8p<sub>1</sub> = 4 &rarr; p<sub>1</sub> = 1/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menariknya, p<sub>1</sub> = 0,75 memberi K1 = 4,75 dan K2 = 2,75 (min = 2,75, turun lagi). Jadi puncak maximin tunggal berada tepat di p<sub>1</sub> = 0,5 dengan nilai 3,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Interpretasi grafis kedua garis g(p<sub>1</sub>) digambar jelas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa prinsip maximin campuran secara otomatis melahirkan rumus peluang Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menambah peluang strategi berangka tertinggi (6) terus menerus akan menaikkan hasil terjamin.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah ada peluang p lain yang dapat memberikan nilai minimum lebih tinggi dari v<sub>baris</sub> = 3,5 pada Model C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membuktikan secara aljabar bahwa p* memaksimalkan batas bawah (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika p<sub>1</sub> &gt; 0,5, garis kedua (5 &minus; 3p<sub>1</sub>) turun di bawah 3,5.</li>
    <li>Jika p<sub>1</sub> &lt; 0,5, garis pertama (1 + 5p<sub>1</sub>) turun di bawah 3,5.</li>
    <li>Maka tidak ada satu pun p<sub>1</sub> &isin; [0, 1] yang sanggup menembus jaminan di atas 3,5.</li>
    <li>Cek terhadap q* lawan: bila lawan memakai q*=(3/8,5/8), seluruh p memberi tepat 3,5.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti batas atas: v<sub>baris</sub> &le; v<sub>kolom</sub> (teorema dualitas lemah teori permainan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua titik kecil di kiri dan kanan p* (misal p* &minus; 0,1 dan p* + 0,1) untuk membuktikan keduanya menghasilkan nilai min lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C, p<sub>1</sub>=0,4 memberi min(3,0; 3,8) = 3,0 &lt; 3,5; p<sub>1</sub>=0,6 memberi min(4,0; 3,2) = 3,2 &lt; 3,5. Terbukti p*=0,5 puncak unik!</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan formal kesetaraan v<sub>baris</sub> = v<sub>kolom</sub> diulas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman mengapa grafik maximin selalu berbentuk atap segitiga (amplop bawah cekung).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek nilai maksimum dua garis bukan nilai minimumnya.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum makna praktis maximin campuran sebagai jaminan keamanan pendapatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memaparkan manfaat jaminan maximin kepada pengambil keputusan bisnis (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Maximin murni bersifat konservatif tetapi rentan mengunci diri di angka rendah.</li>
    <li>Maximin campuran memperluas ruang pilihan sehingga batas bawah naik drastis.</li>
    <li>Strategi maximin optimal melindungi pemain baris bahkan jika bocoran informasi terjadi.</li>
    <li>Selisih v<sub>baris</sub> &minus; v<sub>&minus;</sub> mengukur nilai ekonomi fleksibilitas acak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pengacakan baris = v<sub>baris</sub> &minus; v<sub>&minus;</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan peningkatan dari maximin murni ke campuran dalam satu kalimat angka jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C Diskon Dua Ritel, memilih diskon acak 50:50 meningkatkan jaminan pangsa pasar terburuk dari 2 poin (strategi murni) menjadi 3,5 poin (+1,5 poin).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi utama: lawan rasional dan sepenuhnya mengetahui matriks bayaran.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perspektif pemain baris sebelum masuk ke perspektif pemain kolom di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap strategi maximin menjamin tidak mungkin pernah mendapat hasil di bawah 3,5 pada satu kali permainan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa peran maximin pada permainan bertitik pelana</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bahwa pada permainan bertitik pelana, maximin campuran sama persis dengan maximin murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membuktikan mengapa pengacakan tidak menguntungkan saat titik pelana hadir (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Drill 14B [[5, 3], [4, 2]], v<sub>&minus;</sub> = 3 dan v<sup>+</sup> = 3.</li>
    <li>Uji campuran p<sub>1</sub> = 0,5: K1 = 4,5, K2 = 2,5 &rarr; min = 2,5 (turun dari 3!).</li>
    <li>Setiap p<sub>1</sub> &lt; 1 membuat nilai kolom 2 jatuh di bawah 3 karena 2 &lt; 3.</li>
    <li>Oleh karena itu, strategi murni p<sub>1</sub> = 1 tetap merupakan maximin mutlak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika maximin murni = minimax murni, tidak ada strategi campuran yang mampu memperbaiki nilai terburuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan satu contoh angka campuran (p<sub>1</sub> = 0,5) yang justru memperburuk batas bawah sebagai bukti langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Drill 14B, mengacak 50:50 justru menurunkan hasil terjamin dari 3 menjadi 2,5 (&minus;0,5 poin kerugian tanpa alasan!).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku umum untuk semua ukuran matriks bertitik pelana.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat kembali konsep Bab 1B ke teori maximin Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa melakukan pengacakan dengan alasan 'lebih aman' pada permainan yang jelas bertitik pelana.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Prinsip minimax</h2></summary>

<p><strong>Catatan:</strong> Mengkaji sudut pandang pemain kolom yang berupaya meminimalkan kerugian maksimum yang dapat dipaksakan oleh pemain baris.</p>

  <details>
  <summary><h3>A. Meminimalkan kerugian terburuk</h3></summary>
  <p><strong>Catatan:</strong> Memahami sasaran defensif pemain kolom sebagai cermin persis dari prinsip maximin pemain baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merumuskan prinsip minimax pemain kolom dalam notasi murni maupun campuran (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk tiap strategi q pemain kolom, kerugian terburuk adalah max<sub>i</sub> E(i, q).</li>
    <li>Pemain kolom memilih q* agar kerugian maksimum tersebut sekecil mungkin.</li>
    <li>Pada strategi murni, minimax adalah nilai terkecil di antara maksimum kolom.</li>
    <li>Pada strategi campuran, q* mengoptimalkan batas atas (amplop atas) seluruh garis baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Minimax murni: v<sup>+</sup> = min<sub>j</sub> max<sub>i</sub> a<sub>ij</sub>. Minimax campuran: v<sub>kolom</sub> = min<sub>q</sub> max<sub>i</sub> (&Sigma;<sub>j</sub> a<sub>ij</sub> q<sub>j</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat: entri matriks adalah bayaran baris = kerugian kolom, sehingga kolom selalu memilih nilai paling kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B [[4, &minus;1], [0, 3]]: kolom 1 kerugian maksimumnya 4; kolom 2 kerugian maksimumnya 3 (minimax murni = 3). Campuran q*=(1/2, 1/2) menekan kerugian maksimum menjadi hanya 1,5!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria penyesalan minimax (minimax regret) untuk keputusan melawan alam (Buku 37).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pasangan Bab 8 untuk menuju teorema utama Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar memilih maksimum kolom paling besar karena lupa pemain kolom sedang meminimalkan kerugian.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fungsi batas atas kerugian pemain kolom dan menemukan titik minimax pada Model C [[6, 2], [1, 5]].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung titik minimum dari maksimum dua garis baris secara aljabar (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1 sebagai fungsi q<sub>1</sub>: h<sub>1</sub>(q<sub>1</sub>) = 6q<sub>1</sub> + 2(1&minus;q<sub>1</sub>) = 2 + 4q<sub>1</sub>.</li>
    <li>Baris 2 sebagai fungsi q<sub>1</sub>: h<sub>2</sub>(q<sub>1</sub>) = 1q<sub>1</sub> + 5(1&minus;q<sub>1</sub>) = 5 &minus; 4q<sub>1</sub>.</li>
    <li>Uji q<sub>1</sub>=0: max(2, 5)=5; q<sub>1</sub>=1: max(6, 1)=6; q<sub>1</sub>=0,5: max(4, 3)=4.</li>
    <li>Samakan kedua garis: 2 + 4q<sub>1</sub> = 5 &minus; 4q<sub>1</sub> &rarr; 8q<sub>1</sub> = 3 &rarr; q<sub>1</sub> = 3/8 (0,375), v = 3,5.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi batas atas pemain kolom: h(q<sub>1</sub>) = max(2 + 4q<sub>1</sub>, 5 &minus; 4q<sub>1</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik terendah (lembah V) dari dua garis berlawanan kemiringan berada tepat di perpotongannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan q* = (3/8, 5/8): h<sub>1</sub> = 2 + 12/8 = 3,5 dan h<sub>2</sub> = 5 &minus; 12/8 = 3,5. Kerugian maksimum terpangkas dari 5 (strategi murni) menjadi 3,5!</p>
  <h4>Batas Cakupan</h4>
  <p>Pada kasus garis tidak berpotongan di [0, 1], titik terendah jatuh di ujung 0 atau 1 (titik pelana).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kecocokan identik q* = (3/8, 5/8) dengan hasil rumus tertutup Bab 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil titik potong yang berada di luar selang [0, 1] tanpa memeriksa apakah itu permainan bertitik pelana.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menguji dua titik di kiri dan kanan q* = 3/8 untuk membuktikan bahwa tidak ada strategi kolom yang menekan kerugian di bawah 3,5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membuktikan secara numerik bahwa q* mencapai minimum kerugian terburuk (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji q<sub>1</sub> = 0,25: h<sub>1</sub> = 3,0; h<sub>2</sub> = 4,0 &rarr; max = 4,0 (&gt; 3,5!).</li>
    <li>Uji q<sub>1</sub> = 0,50: h<sub>1</sub> = 4,0; h<sub>2</sub> = 3,0 &rarr; max = 4,0 (&gt; 3,5!).</li>
    <li>Seluruh q<sub>1</sub> selain 3/8 membuat salah satu baris naik melampaui 3,5.</li>
    <li>Bandingkan dengan nilai maximin baris dari Bab 8: keduanya tepat 3,5!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek simetri optimal: max<sub>i</sub> E(i, q*) = 3,5 = min<sub>j</sub> E(p*, j).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua nilai baris pada titik potong benar-benar sama sampai pecahan terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C, selisih 0,125 di kiri maupun kanan q* = 0,375 langsung menaikkan kerugian maksimum sebesar 0,5 poin (dari 3,5 menjadi 4,0).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengonfirmasi bahwa deviasi dari q* selalu membuka peluang dieksploitasi oleh lawan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 10 (Kesetaraan maximin dan minimax).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan rata-rata h<sub>1</sub> dan h<sub>2</sub> alih-alih mengambil nilai maksimum keduanya.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kontribusi prinsip minimax terhadap perencanaan pertahanan bisnis atau keamanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjelaskan mengapa pemain bertahan wajib memanfaatkan strategi minimax campuran (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimax campuran membatasi kerugian terburuk bahkan terhadap penyerang paling cerdas.</li>
    <li>Pada Model B, kerugian terpangkas 50% (dari 3 menjadi 1,5).</li>
    <li>Pada Model C, kerugian terpangkas 30% (dari 5 menjadi 3,5).</li>
    <li>Dalam praktiknya, minimax membantu mencegah keputusan ekstrem satu arah yang mudah ditebak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan risiko kolom = v<sup>+</sup> &minus; v<sub>kolom</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selalu rasio pengurangan (v<sup>+</sup> &minus; v)/v<sup>+</sup> saat memaparkan hasil minimax pada kasus bisnis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ritel kolom pada Model C memangkas potensi kehilangan pangsa pasar maksimum dari 5 poin menjadi 3,5 poin dengan mengacak promosi 37,5% banding 62,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan lengkap pada keputusan diskon dua ritel dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis pemain kolom sebelum menyatukan kedua sisi di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan minimax selalu menjamin keuntungan positif bagi pemain kolom (padahal bisa sekadar memperkecil kerugian).</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel berdampingan maximin baris dan minimax kolom sebelum membuktikan kesetaraannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyandingkan nilai murni dan nilai campuran kedua pemain secara rapi (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat v<sub>&minus;</sub>, v<sub>baris</sub>, v<sub>kolom</sub>, dan v<sup>+</sup> dalam satu baris ringkas.</li>
    <li>Cantumkan p* di bawah v<sub>baris</sub> dan q* di bawah v<sub>kolom</sub>.</li>
    <li>Pastikan urutan ketaksamaan v<sub>&minus;</sub> &le; v<sub>baris</sub> = v<sub>kolom</sub> &le; v<sup>+</sup> terpenuhi.</li>
    <li>Tambahkan satu catatan singkat tentang apakah permainan adil atau memihak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel 4-nilai: (v<sub>&minus;</sub>, v<sub>baris</sub>, v<sub>kolom</sub>, v<sup>+</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel 4-nilai ini pada semua laporan kajian kasus untuk memperlihatkan besar manfaat pengacakan bagi kedua pihak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model B: (0; 1,5; 1,5; 3). Model C: (2; 3,5; 3,5; 5). Model A: (&minus;1; 0; 0; 1). Model D: (2; 3; 3; 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti formal teorema von Neumann (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa membaca kesimpulan utama Bab 10 dalam satu pandangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan angka v<sub>&minus;</sub> lebih besar dari v<sup>+</sup> akibat tertukar baris dan kolom.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kesetaraan nilai maximin dan minimax</h2></summary>

<p><strong>Catatan:</strong> Membahas Teorema Minimax von Neumann yang menjadi jantung teori permainan nol-sum: pada strategi campuran, hasil terjamin maksimum baris selalu sama persis dengan kerugian maksimum minimum kolom.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara numerik kesetaraan v<sub>baris</sub> = v<sub>kolom</sub> = v pada seluruh model utama buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memverifikasi Teorema Minimax pada contoh 2&times;2 dan 3&times;3 secara nyata (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model A (&minus;1 &lt; 1 murni): v<sub>baris</sub> = v<sub>kolom</sub> = 0.</li>
    <li>Model B (0 &lt; 3 murni): v<sub>baris</sub> = v<sub>kolom</sub> = 1,5.</li>
    <li>Model C (2 &lt; 5 murni): v<sub>baris</sub> = v<sub>kolom</sub> = 3,5.</li>
    <li>Model E (&minus;2 &lt; 2 murni): v<sub>baris</sub> = v<sub>kolom</sub> = &minus;99/109 (&approx; &minus;0,9083).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Minimax (von Neumann, 1928): max<sub>p</sub> min<sub>q</sub> p<sup>T</sup>Aq = min<sub>q</sub> max<sub>p</sub> p<sup>T</sup>Aq = v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perlihatkan bagaimana celah besar antara maximin dan minimax murni (misal 2 vs. 5) selalu tertutup rapat (3,5 = 3,5) ketika strategi campuran diizinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model E 3&times;3, celah strategi murni selebar 4 satuan (&minus;2 hingga +2) tertutup sempurna tepat di titik &minus;99/109 berkat vektor peluang campuran 3 komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti aljabar umum teorema minimax bersandar langsung pada teorema dualitas kuat LP (Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak konseptual yang menyatukan Bab 7, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kesetaraan v<sub>baris</sub> = v<sub>kolom</sub> juga berlaku untuk strategi murni (padahal hanya bila ada titik pelana).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa mengapa tidak boleh terjadi v<sub>baris</sub> &gt; v<sub>kolom</sub> pada perhitungan siapa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menggunakan ketaksamaan lemah v<sub>baris</sub> &le; v<sub>kolom</sub> sebagai alat deteksi kesalahan hitung (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk sembarang p dan q layak, selalu berlaku min<sub>j</sub> E(p, j) &le; E(p, q) &le; max<sub>i</sub> E(i, q).</li>
    <li>Jika hitungan siswa menghasilkan v<sub>baris</sub> = 4 tetapi v<sub>kolom</sub> = 3, pasti ada salah hitung.</li>
    <li>Jika p dan q optimal ditemukan, celah menjadi tepat nol.</li>
    <li>Uji silang ini setara dengan uji kelayakan primal-dual LP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan lemah universal: min<sub>j</sub> E(p, j) &le; v &le; max<sub>i</sub> E(i, q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menemukan v<sub>baris</sub> &ne; v<sub>kolom</sub>, cek ulang urutan tanda negatif atau kesalahan pembagian penyebut D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C, p=(0,5; 0,5) memberi min=3,5 dan q=(0,375; 0,625) memberi max=3,5. Karena batas bawah sudah menyentuh batas atas, keduanya dijamin 100% optimal tanpa perlu memeriksa titik lain!</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kesederhanaan pembuktian tanpa analisis topologi titik tetap Brouwer.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan bukti sertifikasi paling bersih bagi seluruh latihan Bab 14&ndash;18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selisih kecil akibat pembulatan desimal (3,49 vs 3,51) menyalahi teorema minimax.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menarik implikasi strategis bahwa pada keseimbangan campuran tidak ada pemain yang menyesal walau lawannya tahu rencananya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjelaskan mengapa (p*, q*) disebut keseimbangan stabil (titik pelana strategi campuran) (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika pemain baris membocorkan p* kepada lawan, lawan tetap tidak dapat menekan hasil baris di bawah v.</li>
    <li>Jika pemain kolom membocorkan q*, pemain baris tetap tidak dapat menaikkan hasil di atas v.</li>
    <li>Karena itu, tidak ada satu pihak pun yang memiliki insentif menyimpang secara sepihak.</li>
    <li>Namun pada permainan satu putaran, kerahasiaan pilihan acak *aktual* (hasil lemparan dadu) tetap wajib dijaga!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat keseimbangan Nash nol-sum: E(p, q*) &le; E(p*, q*) &le; E(p*, q) untuk semua p, q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan tegas antara membocorkan *aturan peluang* (aman) vs. membocorkan *hasil pengacakan putaran ini* (berbahaya).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada lempar koin (Model A), mengumumkan 'saya melempar koin adil 50:50' sama sekali tidak merugikan. Tetapi membocorkan 'lemparan kali ini muncul angka' langsung membuat lawan menang pasti!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas permainan berulang dengan komitmen reputasi (Stackelberg).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memahami makna praktis metode grafis Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan kerahasiaan distribusi peluang p* dengan kerahasiaan hasil realisasi acak.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan sertifikat optimalitas (p*, q*, v) yang ringkas dan bebas keraguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menulis bukti kesetaraan minimax dalam 4 baris siap periksa (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: v<sub>&minus;</sub> &le; v<sup>+</sup> (cek status titik pelana).</li>
    <li>Baris 2: hasil maximin baris (p* dan v<sub>baris</sub>).</li>
    <li>Baris 3: hasil minimax kolom (q* dan v<sub>kolom</sub>).</li>
    <li>Baris 4: pernyataan kesetaraan v = v<sub>baris</sub> = v<sub>kolom</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat optimalitas sah bila: p*, q* layak peluang + v<sub>baris</sub> = v<sub>kolom</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda '=' tebal di antara kedua nilai akhir sebagai penutup pembuktian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sertifikat Model C: murni [2, 5]; p*=(1/2, 1/2) &rarr; min=7/2; q*=(3/8, 5/8) &rarr; max=7/2. Kesetaraan 7/2 = 7/2 terbukti, sehingga (p*, q*, 7/2) optimal global.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk permainan nol-sum dua orang.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada bagian kesimpulan Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim terbukti hanya dengan menampilkan v = 3,5 tanpa menunjukkan bukti kedua sisi.</p>
  </details>

  <details>
  <summary><h3>E. Kaitan kesetaraan minimax dengan dualitas LP</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan secara langsung Teorema Minimax von Neumann ke Teorema Dualitas Kuat Program Linear (Buku 18).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan korespondensi 1-ke-1 antara primal-dual LP dan pasangan maximin-minimax (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada LP translasi, Min W* = Max Z*.</li>
    <li>Karena v' = 1/W* dan v' = 1/Z*, kesetaraan nilai objektif LP langsung melahirkan kesetaraan nilai permainan!</li>
    <li>Syarat kelonggaran komplementer LP menjelaskan mengapa strategi dengan peluang &gt; 0 selalu menghasilkan tepat v.</li>
    <li>Strategi yang didominasi ketat selalu memiliki hasil harapan berbeda dari v sehingga peluangnya wajib 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dualitas Kuat LP (W* = Z*) &hArr; Teorema Minimax (v<sub>baris</sub> = v<sub>kolom</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kaitan ini untuk mengingat arah pertaksamaan kedua LP di Bab 7 tanpa menghafal buta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model D 3&times;3: kolom 3 memiliki hasil 5,5 &gt; 3 (slack positif &gt; 0), sehingga sesuai kelonggaran komplementer, q<sub>3</sub>* wajib sama dengan 0!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian dualitas LP penuh (lihat Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat benang merah antara blok LP (Buku 16–18) dan blok Permainan (Buku 39–40).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa hubungan v' = 1/W* menuntut konstanta geser k agar v' &gt; 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Grafik penyelesaian dua kali dua</h2></summary>

<p><strong>Catatan:</strong> Memvisualisasikan pencarian maximin pemain baris dan minimax pemain kolom pada sumbu peluang [0, 1] untuk membangun intuisi geometri amplop bawah dan amplop atas.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menggambar dua garis bayaran kolom untuk Model B [[4, &minus;1], [0, 3]] pada bidang (p<sub>1</sub>, E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menggambar grafik garis kolom dan membaca koordinat titik maximin secara tepat (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu mendatar adalah p<sub>1</sub> &isin; [0, 1]; sumbu tegak adalah nilai harapan E.</li>
    <li>Garis Kolom 1 menghubungkan (p<sub>1</sub>=0, E=0) ke (p<sub>1</sub>=1, E=4) &rarr; E<sub>1</sub> = 4p<sub>1</sub>.</li>
    <li>Garis Kolom 2 menghubungkan (p<sub>1</sub>=0, E=3) ke (p<sub>1</sub>=1, E=&minus;1) &rarr; E<sub>2</sub> = 3 &minus; 4p<sub>1</sub>.</li>
    <li>Tebalkan amplop bawah (nilai minimum kedua garis pada tiap p<sub>1</sub>) lalu cari titik tertingginya!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong: 4p<sub>1</sub> = 3 &minus; 4p<sub>1</sub> &rarr; 8p<sub>1</sub> = 3 &rarr; p<sub>1</sub>* = 3/8 (0,375), E* = 1,5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup plot 2 titik ujung (p<sub>1</sub>=0 dan p<sub>1</sub>=1) untuk tiap garis lalu tarik lurus dengan penggaris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B, puncak amplop bawah tampak jelas di (0,375; 1,5), berada tepat di atas maximin murni (0) dan di bawah minimax murni (3).</p>
  <h4>Batas Cakupan</h4>
  <p>Grafik serupa untuk sisi kolom (q<sub>1</sub>) menghasilkan lembah V terendah di (0,5; 1,5).</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas secara visual perhitungan aljabar Bab 3B dan Bab 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebalkan amplop atas (garis maksimum) alih-alih amplop bawah saat mencari maximin pemain baris.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan koordinat puncak grafik terhadap rumus aljabar 2&times;2 dan memeriksa kemungkinan perluasan ke 2&times;n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memverifikasi pembacaan grafik secara aljabar agar bebas galat skala gambar (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan pernah hanya memperkirakan angka dari penggaris; selalu hitung perpotongan dua persamaan garisnya.</li>
    <li>Untuk permainan 2&times;3 (2 baris, 3 kolom), gambar 3 garis kolom dan cari puncak amplop bawah.</li>
    <li>Dua garis yang berpotongan di puncak menentukan 2 kolom aktif yang dipakai lawan (kolom ke-3 berpeluang 0).</li>
    <li>Selesaikan pasangan 2&times;2 dari dua kolom aktif tersebut dengan rumus Bab 3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode grafis bekerja untuk setiap permainan 2&times;n (pemain baris) maupun m&times;2 (pemain kolom).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ulang dengan memasukkan p<sub>1</sub>* ke garis ketiga pada permainan 2&times;3: nilainya harus &ge; v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C [[6,2],[1,5]]: garis K1 dari (0,1) ke (1,6), garis K2 dari (0,5) ke (1,2). Perpotongan aljabar memberi (0,5; 3,5), cocok persis dengan Bab 3B!</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk matriks 3&times;3 penuh tanpa dominasi, grafik 2 dimensi tidak lagi mencukupi (pakai LP Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kemampuan metode 2&times;2 ke permainan persegi panjang 2&times;n.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan garis kolom ketiga yang berada lebih rendah di puncak amplop bawah pada soal 2&times;3.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri visual titik pelana, strategi campuran unik, dan garis sejajar pada grafik 2&times;2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membaca jenis keseimbangan permainan hanya dari bentuk grafik dua garis (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua garis berpotongan membentuk huruf &Lambda; (puncak di tengah) &rarr; strategi campuran unik di dalam (0, 1).</li>
    <li>Dua garis tidak berpotongan di [0, 1] (satu selalu di bawah yang lain) &rarr; titik pelana atau dominasi murni.</li>
    <li>Puncak berada tepat di p<sub>1</sub>=0 atau p<sub>1</sub>=1 &rarr; strategi murni optimal.</li>
    <li>Dua garis berimpit datar &rarr; solusi optimal jamak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk amplop bawah g(p<sub>1</sub>) selalu bersifat cekung (concave) dan kontinu pada [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kemiringan kedua garis: tanda berlawanan adalah gejala umum strategi campuran aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Drill 14B [[5,3],[4,2]], garis K1 (4 ke 5) selalu berada di atas garis K2 (2 ke 3). Amplop bawahnya adalah garis K2 murni yang mencapai puncak tepat di ujung kanan p<sub>1</sub>=1 (nilai 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Representasi visual 2D tidak berlaku bagi permainan 3&times;3 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat cek cepat visual untuk soal Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan mencari titik potong dua garis yang sebenarnya berpotongan di p<sub>1</sub> = &minus;0,5 atau p<sub>1</sub> = 1,4.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan dua titik ujung garis, persamaan, dan titik puncak ke dalam catatan grafik ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menuliskan spesifikasi grafik yang lengkap tanpa perlu gambar berukuran besar (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis tabel kecil 3 kolom: Garis | Nilai di p<sub>1</sub>=0 | Nilai di p<sub>1</sub>=1.</li>
    <li>Tulis persamaan aljabar kedua garis.</li>
    <li>Tulis koordinat puncak (p<sub>1</sub>*, v) dan nilai p<sub>2</sub>* = 1 &minus; p<sub>1</sub>*.</li>
    <li>Tandai jenis solusi (campuran dalam atau titik pelana di ujung).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat ujung: di p<sub>1</sub>=0 nilainya c atau d; di p<sub>1</sub>=1 nilainya a atau b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel ujung 2-baris memudahkan pengecekan cepat sebelum mulai menarik garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Spesifikasi grafik Model B: K1 [(0,0)&ndash;(1,4), E=4p<sub>1</sub>]; K2 [(0,3)&ndash;(1,&minus;1), E=3&minus;4p<sub>1</sub>]; puncak amplop bawah = (3/8; 3/2) [campuran].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk model grafis 2&times;n dan m&times;2.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada dokumentasi latihan Bab 14 dan penjelasan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan label sumbu p<sub>1</sub> sehingga pembaca mengira grafik tersebut milik pemain kolom q<sub>1</sub>.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan grafik pemain baris dan pemain kolom</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan grafik maximin (puncak atap &Lambda;) dan grafik minimax (lembah V) pada satu kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membedakan pembacaan amplop bawah baris dan amplop atas kolom tanpa tertukar (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemain baris (sumbu p<sub>1</sub>): cari puncak tertinggi dari amplop bawah (max dari min).</li>
    <li>Pemain kolom (sumbu q<sub>1</sub>): cari titik terendah dari amplop atas (min dari max).</li>
    <li>Ketinggian vertikal E* puncak baris dan lembah kolom selalu sama persis (= v).</li>
    <li>Posisi mendatar (p<sub>1</sub>* vs q<sub>1</sub>*) umumnya berbeda bila matriks tidak simetris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simetri vertikal: puncak(amplop bawah baris) = lembah(amplop atas kolom) = v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek tinggi kedua titik potong; keduanya wajib sama persis pada sumbu E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C [[6,2],[1,5]]: puncak baris berada di (p<sub>1</sub>=0,5; E=3,5), sedangkan lembah kolom berada di (q<sub>1</sub>=0,375; E=3,5). Ketinggian tepat sama 3,5!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggambar 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci pemahaman visual Bab 8, 9, dan 10 secara tuntas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira p<sub>1</sub>* dan q<sub>1</sub>* harus selalu bernilai sama di sumbu mendatar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel peluang campuran</h2></summary>

<p><strong>Catatan:</strong> Merancang tabel pelaporan strategi campuran yang seragam, mudah dibaca oleh pihak non-teknis, dan siap dipakai pada evaluasi berulang.</p>

  <details>
  <summary><h3>A. Kolom strategi</h3></summary>
  <p><strong>Catatan:</strong> Menata nama dan deskripsi singkat setiap tindakan alternatif pemain baris dan kolom agar bebas kode membingungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menerjemahkan label simbolik (B1, B2) menjadi deskripsi operasional nyata dalam tabel strategi (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan kode singkat yang dipasangkan dengan nama tindakan (misal B1: Diskon Besar, B2: Promo Bundling).</li>
    <li>Pisahkan blok pemain baris dan blok pemain kolom agar tidak tercampur.</li>
    <li>Pertahankan seluruh strategi termasuk yang berpeluang 0 (strategi terdominasi).</li>
    <li>Sebutkan satuan waktu pengacakan (tiap pekan, tiap kampanye, tiap putaran).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kejelasan label mencegah kesalahan eksekusi saat tim operasional menjalankan hasil model.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan urutan baris dan kolom pada tabel peluang selalu identik dengan urutan di matriks bayaran asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model D 3&times;3, baris 3 tetap dicantumkan dengan keterangan 'Didominasi B1' sehingga pimpinan tahu strategi tersebut sengaja tidak dipilih, bukan terlewat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas antarmuka dasbor interaktif.</p>
  <h4>Keterkaitan</h4>
  <p>Menstandarkan penyajian keluaran dari Bab 3 sampai Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menulis label B1 dan B2 tanpa penjelasan arti tindakannya.</p>
  </details>

  <details>
  <summary><h3>B. Kolom peluang</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan peluang optimal dalam tiga format berdampingan: pecahan eksak, desimal, dan persentase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyajikan vektor peluang secara akurat untuk pembaca akademis maupun praktis (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecahan eksak menjamin ketelitian pembuktian (jumlah tepat 1).</li>
    <li>Desimal (3&ndash;4 angka di belakang koma) memudahkan perhitungan spreadsheet.</li>
    <li>Persentase memudahkan pemahaman tim pemasaran atau operasi.</li>
    <li>Tambahkan baris Jumlah di paling bawah yang harus tepat 1 / 1,000 / 100%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterkaitan format: 3/8 = 0,375 = 37,5%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda &approx; bila persentase harus dibulatkan (seperti 1/3 &approx; 33,3%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model E: p<sub>1</sub> = 43/109 (0,3945; 39,45%), p<sub>2</sub> = 34/109 (0,3119; 31,19%), p<sub>3</sub> = 32/109 (0,2936; 29,36%); jumlah tepat 109/109 = 1,0000 = 100,00%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hindari memotong pecahan sebelum menghitung nilai harapan v.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat standar pelaporan Bab 2D dan Bab 4B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan tiga peluang 1/3 menjadi 33% semua sehingga baris jumlah tertulis 99% tanpa keterangan.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Mengisi satu tabel peluang campuran lengkap untuk Model B Strategi Iklan [[4, &minus;1], [0, 3]].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun tabel peluang siap pakai dari hasil perhitungan mentah (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukkan baris pemain pengiklan A: TV (3/8; 37,5%) dan Digital (5/8; 62,5%).</li>
    <li>Masukkan baris pesaing B: Promo Harga (1/2; 50%) dan Bundling (1/2; 50%).</li>
    <li>Tambahkan baris Nilai Harapan tiap strategi lawan (semua 1,5).</li>
    <li>Tambahkan keterangan 'v = +1,5 (keuntungan pemain A)' di kaki tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur 4 kolom: Pemain &amp; Strategi | Pecahan Eksak | Persentase | E Melawan Lawan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kembali agar total tiap pemain = 100% dan seluruh E strategi aktif = v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel Model B langsung menunjukkan bahwa pesaing B yang ingin meminimalkan keunggulan A wajib membagi kampanye secara merata 50:50.</p>
  <h4>Batas Cakupan</h4>
  <p>Interpretasi bisnis lengkap Model B dilanjutkan pada soal cerita Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cetakan langsung bagi tabel Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan peluang pemain A dan pemain B ke dalam satu kolom jumlah sehingga total tampak 200%.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun uji audit cepat atas tabel peluang sebelum dikirim ke pengambil keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memverifikasi kelengkapan, pembulatan, dan konsistensi tabel peluang dalam 30 detik (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan jumlah peluang tiap pemain tepat 100%.</li>
    <li>Periksa bahwa tidak ada nilai negatif atau melebihi 100%.</li>
    <li>Periksa konsistensi label strategi antara teks narasi dan baris tabel.</li>
    <li>Uji satu perkalian baris secara acak dengan kalkulator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit 4-cek tabel: (1) non-negatif, (2) jumlah 1, (3) label konsisten, (4) nilai E = v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pula tanggal atau versi matriks biaya yang digunakan sebagai sumber tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu sel persentase tertulis 62,4% sementara pasangannya 37,5%, cek apakah salah ketik atau salah pembulatan dari 5/8 = 62,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan verifikasi aljabar LP Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi kualitas laporan Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim tabel yang memuat nilai harapan tanpa menyebut satuan atau siapa yang diuntungkan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan metode pengacakan praktis untuk mengeksekusi tabel peluang di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menerjemahkan vektor peluang menjadi aturan undian sederhana yang adil (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk p = (3/8, 5/8): gunakan generator angka 1 sampai 8 (1&ndash;3 pilih strategi 1; 4&ndash;8 pilih strategi 2).</li>
    <li>Untuk p = (1/2, 1/2): lempar koin adil atau angka genap-ganjil.</li>
    <li>Untuk p = (1/3, 1/3, 1/3): lempar dadu (1&ndash;2, 3&ndash;4, 5&ndash;6).</li>
    <li>Simpan catatan bahwa pengacakan dilakukan independen tanpa melihat hasil putaran lalu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan interval seragam: rentang [1..K] dibagi persis sebesar pembilang tiap pecahan berpenyebut K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari pengacakan manual berbasis perasaan manusia karena manusia cenderung menghindari pengulangan beruntun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C (q* = 3/8, 5/8), tim ritel cukup memakai angka acak 1&ndash;8 sebelum tiap siklus promo: muncul 1&ndash;3 jalankan strategi 1, muncul 4&ndash;8 jalankan strategi 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generator bilangan acak kriptografis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian teknis utama (Bab 1&ndash;12) sebelum masuk ke diagnosis kesalahan (Bab 13) dan latihan (Bab 14&ndash;18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan 3 kali strategi 1 lalu 5 kali strategi 2 secara berurutan setiap 8 minggu karena dikira sama dengan peluang 3/8 dan 5/8.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum strategi campuran</h2></summary>

<p><strong>Catatan:</strong> Mendiagnosis empat kekeliruan paling sering muncul saat mengerjakan strategi campuran dan cara mengoreksinya secara sistematis.</p>

  <details>
  <summary><h3>A. Lupa memeriksa titik pelana</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak langsung jika rumus 2&times;2 dipakai pada matriks yang sebenarnya memiliki keseimbangan murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mencegah pemakaian rumus campuran secara membabi buta dengan selalu memulai dari uji maximin-minimax (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu hitung minimum baris dan maksimum kolom sebelum menyentuh rumus pecahan.</li>
    <li>Jika maximin = minimax, langsung berhenti di strategi murni!</li>
    <li>Gejala khas lupa cek pelana: muncul peluang negatif, peluang &gt; 1, atau penyebut D = 0.</li>
    <li>Pada Drill 14B [[5, 3], [4, 2]], titik pelana ada di (1,2) dengan v = 3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang 0 wajib: uji max<sub>i</sub> min<sub>j</sub> a<sub>ij</sub> = min<sub>j</sub> max<sub>i</sub> a<sub>ij</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nilai v<sub>&minus;</sub> dan v<sup>+</sup> di pojok kiri atas lembar jawaban sebelum rumus apa pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika siswa langsung memakai rumus Bab 3 pada [[5, 3], [4, 2]], ia mendapati D = 5+2&minus;(3+4) = 0 (gagal total!). Uji pelana di detik ke-5 langsung menemukan jawabannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Termasuk pula kasus titik pelana tersembunyi pada matriks 3&times;3.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan kebiasaan awal Bab 1B dan Bab 4A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai mutlak dari hasil peluang negatif agar seolah-olah tampak sah.</p>
  </details>

  <details>
  <summary><h3>B. Salah tanda bayaran</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan menukar tanda positif/negatif atau salah memandang siapa pemain yang memaksimumkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memastikan konsistensi konvensi tanda baris (untung) dan kolom (rugi) di seluruh matriks (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi baku: seluruh entri a<sub>ij</sub> adalah bayaran bagi pemain BARIS.</li>
    <li>Angka negatif berarti pemain baris membayar kepada pemain kolom.</li>
    <li>Saat menghitung selisih (d &minus; c) atau (d &minus; b) dengan bilangan negatif, kurung bilangan negatif dengan rapi.</li>
    <li>Pada LP translasi, jangan pernah lupa mengurangkan kembali konstanta geser k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada a<sub>ij</sub> &lt; 0: contoh 3 &minus; (&minus;1) = 4, bukan 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tanda kurung penuh pada setiap substitusi angka negatif ke rumus tertutup maupun persamaan garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B [[4, &minus;1], [0, 3]], penyebut D = 4 &minus; (&minus;1) &minus; 0 + 3 = 8. Kesalahan tanda satu kali saja menjadi 4 &minus; 1 &minus; 0 + 3 = 6 langsung merusak p* dan v.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan konvensi menjadi matriks kerugian kolom kecuali disebutkan eksplisit di soal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari jebakan aritmatika Bab 3B dan Bab 7A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai absolut secara sembarangan ketika entri negatif muncul di diagonal.</p>
  </details>

  <details>
  <summary><h3>C. Peluang tidak berjumlah satu</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penyebab jumlah peluang meleset dari 1 akibat salah pembilang, salah penyebut, atau pembulatan terlalu dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengoreksi vektor peluang yang jumlahnya &ne; 1 dengan cepat (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab 1: lupa membagi bobot oddments dengan jumlah totalnya.</li>
    <li>Penyebab 2: pembulatan 2 angka desimal sebelum langkah akhir.</li>
    <li>Penyebab 3: salah mengurangi 1 &minus; p<sub>1</sub> pada pecahan berbeda penyebut.</li>
    <li>Pengecekan instan: jumlahkan pembilang seluruh komponen; harus tepat sama dengan penyebut bersama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan normalisasi: &Sigma;<sub>i</sub> p<sub>i</sub> = 1 dan &Sigma;<sub>j</sub> q<sub>j</sub> = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan pecahan eksak selama perhitungan; ubah ke persen di baris paling akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model E, p<sub>1</sub>=43/109, p<sub>2</sub>=34/109, p<sub>3</sub>=32/109. Jika dibulatkan dini menjadi 0,39 + 0,31 + 0,29 = 0,99 (kurang 0,01). Dalam pecahan, 43+34+32 = 109 (pas 1!).</p>
  <h4>Batas Cakupan</h4>
  <p>Normalisasi ulang vektor acak tidak mengubah fakta jika persamaan ketidakpedulian awalnya sudah salah.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci standar pelaporan Bab 4B dan Bab 12B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah 0,01 secara acak ke strategi pertama hanya agar total tertulis 1,00 tanpa mengecek kembali sumber kesalahan.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur perbaikan 4 langkah saat nilai v<sub>baris</sub> dan v<sub>kolom</sub> tidak cocok atau peluang tidak sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu melacak dan membetulkan kesalahan pengerjaan dalam waktu di bawah 3 menit (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek kembali apakah ada titik pelana (v<sub>&minus;</sub> vs. v<sup>+</sup>).</li>
    <li>Langkah 2: cek tanda pada rumus D = a &minus; b &minus; c + d dan semua kurung angka negatif.</li>
    <li>Langkah 3: cek apakah v berada di dalam rentang [v<sub>&minus;</sub>, v<sup>+</sup>].</li>
    <li>Langkah 4: hitung ulang E terhadap tiap kolom melawan p* dan tiap baris melawan q*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan audit: Pelana &rarr; Tanda D &rarr; Rentang v &rarr; Cek kolom/baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berhenti di langkah pertama yang meleset dan perbaiki langsung di sana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada Drill 14C [[8,&minus;2],[&minus;1,5]] hasilmu memberi v = 4 padahal p*=(3/8,5/8), hitung ulang kolom 1: (3/8)(8)+(5/8)(&minus;1) = 19/8 = 2,375 &rarr; langsung ketahuan salah hitung di v, bukan di p*!</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk LP 3&times;3, tambahkan Langkah 5: pastikan v = v' &minus; k.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan mandiri sebelum siswa mengerjakan paket latihan Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh coretan saat satu nilai E tidak cocok padahal cukup memeriksa ulang satu tanda negatif.</p>
  </details>

  <details>
  <summary><h3>E. Salah menafsirkan nilai harapan satu putaran</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan konseptual bahwa nilai permainan v pasti muncul setiap kali permainan dimainkan sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membedakan bayaran satu realisasi dengan nilai harapan jangka panjang v (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada satu putaran tunggal, hasil yang mungkin muncul hanyalah salah satu entri a<sub>ij</sub> asli.</li>
    <li>Nilai v adalah rata-rata tertimbang yang didekati seiring bertambahnya pengulangan permainan.</li>
    <li>Pemain tetap bisa merugi sementara dalam 1 atau 2 putaran meski memakai strategi optimal.</li>
    <li>Disiplin mengikuti distribusi peluang p* menjamin rata-rata optimal dalam jangka panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum bilangan besar menjelaskan konvergensi rata-rata bayaran menuju E(p*, q*) = v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis selalu 'rata-rata per putaran' di samping setiap nilai v pada kesimpulan bisnis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B [[4, &minus;1], [0, 3]] dengan v = 1,5, tidak satu pun sel matriks bernilai 1,5! Dalam satu kampanye, hasilnya pasti 4, &minus;1, 0, atau 3; angka 1,5 muncul sebagai rata-rata jangka panjang.</p>
  <h4>Batas Cakupan</h4>
  <p>Variansi satu putaran berada di luar lingkup analisis nilai permainan dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat komunikasi akurat dalam laporan manajemen Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengkritik strategi campuran sebagai 'gagal' hanya karena putaran pertama kebetulan mendapat entri &minus;1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan dua kali dua</h2></summary>

<p><strong>Catatan:</strong> Paket latihan terpadu permainan 2&times;2 yang mencakup soal tanpa pelana, soal dengan titik pelana, dan soal campuran lengkap dengan kunci eksak.</p>

  <details>
  <summary><h3>A. Soal tanpa pelana</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan Drill 14A [[7, 2], [3, 6]] menggunakan uji pelana, rumus tertutup, dan pengecekan silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengeksekusi penyelesaian permainan 2&times;2 tanpa titik pelana secara tepat (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks: [[7, 2], [3, 6]].</li>
    <li>Uji pelana: baris min = (2, 3) &rarr; v<sub>&minus;</sub> = 3; kolom max = (7, 6) &rarr; v<sup>+</sup> = 6.</li>
    <li>Karena 3 &lt; 6, tidak ada titik pelana.</li>
    <li>Hitung D, p*, q*, dan v.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D = (7+6) &minus; (2+3) = 8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan rumus Bab 3A lalu uji balik terhadap kedua kolom dan kedua baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kunci Drill 14A: p<sub>1</sub> = (6&minus;3)/8 = 3/8, p<sub>2</sub> = 5/8; q<sub>1</sub> = (6&minus;2)/8 = 1/2, q<sub>2</sub> = 1/2; v = (42&minus;6)/8 = 36/8 = 9/2 (4,5). Cek kolom: (21+15)/8 = 4,5 dan (6+30)/8 = 4,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Cek kembali rentang: 3 &le; 4,5 &le; 6 (sah).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan dasar Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung 42 &minus; 6 = 34 sehingga nilai v meleset menjadi 4,25.</p>
  </details>

  <details>
  <summary><h3>B. Soal dengan pelana</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan Drill 14B [[5, 3], [4, 2]] tanpa memaksakan rumus strategi campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengenali keseimbangan murni secara cepat dan menulis solusi lengkap (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks: [[5, 3], [4, 2]].</li>
    <li>Baris min: min(5,3)=3; min(4,2)=2 &rarr; maximin v<sub>&minus;</sub> = 3.</li>
    <li>Kolom max: max(5,4)=5; max(3,2)=3 &rarr; minimax v<sup>+</sup> = 3.</li>
    <li>Karena v<sub>&minus;</sub> = v<sup>+</sup> = 3, titik pelana berada di sel (1, 2)!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi murni dalam notasi peluang: p* = (1, 0), q* = (0, 1), v = 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat sel titik pelana: apakah 3 terkecil di baris 1 (ya, 3&le;5) sekaligus terbesar di kolom 2 (ya, 3&ge;2)?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Juga perhatikan dominasi: Baris 1 (5,3) mendominasi Baris 2 (4,2); Kolom 2 (3,2) mendominasi Kolom 1 (5,4). Jadi strategi murni (B1, K2) pasti optimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak perlu menghitung D = 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji langsung kewaspadaan Bab 13A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan rumus 2&times;2 terlebih dahulu sehingga terjebak pembagian dengan nol.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan Drill 14C [[8, &minus;2], [&minus;1, 5]] yang mengandung dua entri negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menangani operasi bilangan negatif dalam rumus 2&times;2 secara teliti (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks: [[8, &minus;2], [&minus;1, 5]].</li>
    <li>Uji pelana: baris min = (&minus;2, &minus;1) &rarr; v<sub>&minus;</sub> = &minus;1; kolom max = (8, 5) &rarr; v<sup>+</sup> = 5.</li>
    <li>Karena &minus;1 &lt; 5, pakai rumus campuran dengan D = (8+5) &minus; (&minus;2&minus;1) = 13 + 3 = 16.</li>
    <li>Hitung p*, q*, dan v.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan: (8)(5) &minus; (&minus;2)(&minus;1) = 40 &minus; 2 = 38.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurung setiap bilangan negatif sebelum mengurangkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kunci Drill 14C: p* = (6/16, 10/16) = (3/8, 5/8); q* = (7/16, 9/16); v = 38/16 = 19/8 = 2,375. Cek baris 1: (56&minus;18)/16 = 38/16 = 2,375; baris 2: (&minus;7+45)/16 = 38/16 = 2,375.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan hasil positif 2,375 walau ada dua entri negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketelitian tanda negatif sebelum melangkah ke matriks 3&times;3 Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung (&minus;2)(&minus;1) = &minus;2 sehingga determinan menjadi 42 dan v menjadi 2,625.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketiga hasil latihan 14A–14C dan meninjau batas nilai v terhadap [v<sub>&minus;</sub>, v<sup>+</sup>].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengevaluasi jawaban sendiri terhadap kunci lengkap dan mendeteksi pola kesalahan (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>14A (tanpa pelana): [3, 6] &rarr; v = 4,5 (naik +1,5 dari maximin).</li>
    <li>14B (pelana): [3, 3] &rarr; v = 3 (tetap, tak perlu acak).</li>
    <li>14C (campuran bertanda negatif): [&minus;1, 5] &rarr; v = 2,375 (naik +3,375 dari maximin!).</li>
    <li>Semua peluang berjumlah tepat 1 dan memenuhi uji kolom/baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga bentuk keluaran 2&times;2: murni di ujung (14B), campuran positif (14A), campuran bertanda negatif (14C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan grafik cepat Bab 11 jika salah satu jawaban masih meragukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Drill 14C, keuntungan strategi campuran bagi pemain baris sangat besar: mengamankan +2,375 alih-alih risiko rugi &minus;1 pada strategi murni!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan soal 2&times;n baru pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup paket latihan 2&times;2 sebelum naik kelas ke 3&times;3 di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah pengecekan tanda negatif saat mengoreksi jawaban sendiri.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa nilai permainan</h3></summary>
  <p><strong>Catatan:</strong> Menguji ulang ketiga soal dengan menggeser konstanta (k) pada Drill 14C sebagai latihan kesiapan LP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membuktikan invariansi p*, q* dan pergeseran v pada soal 2&times;2 (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan k = 3 pada Drill 14C [[8, &minus;2], [&minus;1, 5]] &rarr; [[11, 1], [2, 8]].</li>
    <li>Hitung D = (11+8) &minus; (1+2) = 16 (tidak berubah!).</li>
    <li>p* = (8&minus;2)/16 = 3/8, q* = (8&minus;1)/16 = 7/16 (identik!).</li>
    <li>v' = (88&minus;2)/16 = 86/16 = 5,375 &rarr; v = 5,375 &minus; 3 = 2,375 (cocok!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi translasi: v(A + 3J) &minus; 3 = v(A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji translasi ini sebagai pemeriksaan kedua saat menghadapi soal dengan angka negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan seluruh entri positif pada [[11,1],[2,8]], risiko salah tanda langsung hilang sepenuhnya, lalu cukup kurangkan k = 3 di akhir!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila k sama untuk keempat sel matriks.</p>
  <h4>Keterkaitan</h4>
  <p>Mematangkan trik translasi Bab 5B sebelum diterapkan di Bab 15B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah 3 hanya pada entri negatif alih-alih pada seluruh 4 sel matriks.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan tiga kali tiga</h2></summary>

<p><strong>Catatan:</strong> Paket latihan permainan 3&times;3 yang menguji pemilihan strategi penyelesaian: dominasi, program linear, atau kombinasi keduanya.</p>

  <details>
  <summary><h3>A. Soal dengan dominasi</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan Model D [[5,2,6],[1,4,5],[0,1,3]] secara mandiri dari uji pelana hingga pemulihan vektor 3 komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mereduksi matriks 3&times;3 ke 2&times;2 dan memulihkan peluang 0 bagi strategi terhapus (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pelana Model D: baris min (2, 1, 0) &rarr; v<sub>&minus;</sub> = 2; kolom max (5, 4, 6) &rarr; v<sup>+</sup> = 4 (tanpa pelana).</li>
    <li>Hapus Baris 3 (didominasi Baris 1) dan Kolom 3 (didominasi Kolom 2).</li>
    <li>Selesaikan sisa 2&times;2 [[5, 2], [1, 4]] dengan rumus Bab 3.</li>
    <li>Pulihkan vektor 3 komponen: p*=(1/2, 1/2, 0), q*=(1/3, 2/3, 0), v=3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi sah memelihara v dan memetakan strategi terhapus ke peluang 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji balik p<sup>T</sup>A dan Aq pada matriks 3&times;3 penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi penuh: p<sup>T</sup>A = (3, 3, 5,5) &ge; 3; Aq = (3, 3, 2/3) &le; 3. Semua sah!</p>
  <h4>Batas Cakupan</h4>
  <p>Cakupan dominasi terbatas pada dominasi murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan angka 0 di posisi ketiga vektor p* dan q*.</p>
  </details>

  <details>
  <summary><h3>B. Soal tanpa dominasi</h3></summary>
  <p><strong>Catatan:</strong> Meninjau langkah penuh penyelesaian Model E [[3,&minus;1,&minus;3],[&minus;2,4,&minus;1],[&minus;5,&minus;6,2]] melalui formulasi LP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merumuskan model LP lengkap dan memverifikasi solusi pecahannya (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek pelana: v<sub>&minus;</sub> = &minus;2, v<sup>+</sup> = 2.</li>
    <li>Cek dominasi: tidak ada baris atau kolom terdominasi.</li>
    <li>Geser k = 7 &rarr; A' = [[10,6,4],[5,11,6],[2,1,9]].</li>
    <li>Selesaikan LP &rarr; W* = 109/664 &rarr; v = &minus;99/109 (&approx; &minus;0,9083); p*=(43/109, 34/109, 32/109), q*=(35/109, 9/109, 65/109).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh 3 strategi aktif bagi kedua pemain (tidak ada entri 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji kolom/baris asli sebagai pembuktian bebas perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek kolom 3 melawan p*: (43(&minus;3)+34(&minus;1)+32(2))/109 = (&minus;129&minus;34+64)/109 = &minus;99/109 (cocok!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengerjaan manual simplex tiga variabel memakan banyak langkah sehingga solver dianjurkan setelah formulasi tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pecahan tak bulat seperti 43/109 menandakan kesalahan perhitungan.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan Model F Batu-Gunting-Kertas [[0,1,&minus;1],[&minus;1,0,1],[1,&minus;1,0]] dan membandingkannya dengan Model D serta Model E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memilih jalan tercepat berdasarkan sifat matriks (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model F: tak ada titik pelana (&minus;1 &lt; 1), tak ada dominasi.</li>
    <li>Cek simetri: A<sup>T</sup> = &minus;A (anti-simetris) dan berputar &rarr; langsung ketahui v = 0!</li>
    <li>Uji p* = q* = (1/3, 1/3, 1/3): tiap baris memberi (0+1&minus;1)/3 = 0; tiap kolom memberi 0.</li>
    <li>Solusi sah terbukti dalam 20 detik tanpa simplex!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga jalur 3&times;3: dominasi (Model D), simetri (Model F), LP umum (Model E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa pelana &rarr; dominasi &rarr; simetri &rarr; baru LP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model F, meleset sedikit saja dari (1/3,1/3,1/3) seperti (0,5; 0,25; 0,25) langsung memberi celah lawan memilih kertas/gunting untuk menghukum kita.</p>
  <h4>Batas Cakupan</h4>
  <p>Simetri berputar hanya berlaku bila seluruh baris adalah pergeseran siklik satu sama lain.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih pemilihan alat yang paling efisien pada Bab 15D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membangun tabel LP panjang untuk Batu-Gunting-Kertas tanpa memeriksa sifat anti-simetrisnya.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peta perbandingan ketiga soal 3&times;3 (Model D, E, dan F).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjelaskan kapan suatu soal 3&times;3 bisa selesai secara manual cepat dan kapan butuh LP (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model D: pelana [2,4] &rarr; dominasi &rarr; 2&times;2 &rarr; v = 3 (menguntungkan baris).</li>
    <li>Model E: pelana [&minus;2,2] &rarr; LP penuh &rarr; v = &minus;99/109 (menguntungkan kolom).</li>
    <li>Model F: pelana [&minus;1,1] &rarr; anti-simetri &rarr; v = 0 (adil sempurna).</li>
    <li>Seluruh hasil lulus 4 cek wajib Bab 4D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua v berada ketat di dalam [v<sub>&minus;</sub>, v<sup>+</sup>] dan seluruh peluang berjumlah 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis alasan pemilihan metode di baris pertama tiap pembahasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keuntungan utama mengenali urutan cek (pelana &rarr; dominasi &rarr; simetri &rarr; LP) adalah memangkas waktu pengerjaan rata-rata lebih dari separuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan contoh 4&times;4.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca masuk ke soal cerita kontekstual Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan matriks 3&times;3 selalu butuh LP tanpa memeriksa kemungkinan titik pelana atau dominasi.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kartu capaian latihan 3&times;3 (Model D, E, dan F) dalam satu tabel siap arsip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendokumentasikan vektor peluang eksak, metode, dan status bukti untuk tiap matriks 3&times;3 (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cantumkan kolom: Model | Metode Tercepat | p* | q* | v.</li>
    <li>Tandai strategi berpeluang 0 dengan keterangan 'terdominasi'.</li>
    <li>Sertakan pecahan eksak dan desimal pembulatan bila penyebut besar.</li>
    <li>Tambahkan 1 kolom 'Cek v<sub>&minus;</sub>&le;v&le;v<sup>+</sup>' sebagai bukti kendali mutu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu baris ringkasan menangkap seluruh identitas keseimbangan satu permainan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga kerapian penyusunan pecahan agar siap dirujuk di Bab 17.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Arsip ringkas: D (Dominasi; 1/2,1/2,0; 1/3,2/3,0; v=3), E (LP; 43/109,34/109,32/109; 35/109,9/109,65/109; v=&minus;99/109), F (Simetri; 1/3 semua; v=0).</p>
  <h4>Batas Cakupan</h4>
  <p>Format ringkas manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan cepat bagi soal cerita Bab 16 dan evaluasi Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mencatat penyebut pecahan eksak pada Model E sehingga sulit diaudit ulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita strategi iklan</h2></summary>

<p><strong>Catatan:</strong> Mempraktikkan seluruh alur strategi campuran pada narasi persaingan dua merek menggunakan Model B Strategi Iklan [[4, &minus;1], [0, 3]] dari teks mentah hingga keputusan pemasaran.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak dua pilihan saluran iklan masing-masing perusahaan dan perubahan pangsa pasar dalam poin persen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyaring angka relevan dari narasi pemasaran kompetitif (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perusahaan A (baris) memilih antara Iklan TV (A1) atau Iklan Digital (A2).</li>
    <li>Pesaing B (kolom) memilih antara Promo Harga (B1) atau Bundling Produk (B2).</li>
    <li>Skenario pangsa pasar A: (A1,B1) naik +4 poin; (A1,B2) turun &minus;1 poin; (A2,B1) tetap 0; (A2,B2) naik +3 poin.</li>
    <li>Asumsi nol-sum/konstan-sum: kenaikan pangsa pasar A setara penurunan pangsa pasar B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu unit entri matriks = 1 poin persen pangsa pasar per kuartal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tanda + berarti keuntungan bagi pemain baris (A) dan &minus; berarti kerugian bagi A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Poin narasi yang tidak memengaruhi selisih pangsa pasar (seperti jumlah cabang lama yang sama) diabaikan agar matriks tetap bersih.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi utama: total ukuran pasar tetap dan kedua perusahaan memutuskan kampanye secara serentak tanpa melihat pilihan lawan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan pemodelan narasi dari Buku 39 ke kasus strategi campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka positif +1 pada sel (A1, B2) padahal narasi menyatakan pangsa pasar A turun 1 poin.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun matriks</h3></summary>
  <p><strong>Catatan:</strong> Menata seluruh data narasi menjadi matriks 2&times;2 dan memeriksa keberadaan titik pelana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun matriks bayaran berlabel lengkap dan menyimpulkan perlunya pengacakan (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks Model B: baris A1=(4, &minus;1), baris A2=(0, 3).</li>
    <li>Hitung minimum baris: A1 = &minus;1, A2 = 0 &rarr; maximin v<sub>&minus;</sub> = 0.</li>
    <li>Hitung maksimum kolom: B1 = 4, B2 = 3 &rarr; minimax v<sup>+</sup> = 3.</li>
    <li>Karena 0 &lt; 3, tidak ada titik pelana; pengacakan strategi diperlukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang nilai permainan: 0 &le; v &le; 3 poin pangsa pasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang apakah label baris/kolom cocok dengan narasi (A1 vs B2 adalah &minus;1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesaing B tidak memiliki strategi dominan karena B1 terbaik melawan A2 (0 &lt; 3) sedangkan B2 terbaik melawan A1 (&minus;1 &lt; 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan batasan anggaran media tetap bila biaya TV jauh berbeda dari Digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan narasi langsung ke perhitungan campuran Bab 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menempatkan entri B2 di kolom B1 sehingga hasil strategi menjadi terbalik.</p>
  </details>

  <details>
  <summary><h3>C. Mencari campuran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung vektor peluang optimal p* dan q* beserta nilai permainan v menggunakan rumus tertutup 2&times;2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menerjemahkan solusi tertutup Model B (yang diturunkan di Bab 3B) ke keputusan bauran kampanye TV dan Digital per kuartal bagi Perusahaan A dan B (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Merujuk hasil aljabar Bab 3B (D = 8), komposisi kampanye optimal A ialah 37,5% kuartal TV (p<sub>1</sub> = 3/8) dan 62,5% kuartal Digital (p<sub>2</sub> = 5/8).</li>
    <li>Respons seimbang B ialah membagi rata 50% Promo Harga (q<sub>1</sub> = 1/2) dan 50% Bundling (q<sub>2</sub> = 1/2) sepanjang horizon kampanye.</li>
    <li>Rata-rata keunggulan jangka panjang A sebesar v = +1,5 poin pangsa pasar per kuartal (dari rentang &minus;1 hingga +4 per kuartal).</li>
    <li>Interpretasi manajerial: porsi Digital lebih besar karena meredam risiko rugi &minus;1 saat B meluncurkan Bundling.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi optimal: p* = (3/8, 5/8), q* = (1/2, 1/2), v = +1,5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji kolom melawan p* dan uji baris melawan q*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melawan p*: B1 memberi (3/8)(4)+(5/8)(0) = 1,5; B2 memberi (3/8)(&minus;1)+(5/8)(3) = 1,5. Melawan q*: A1 memberi (4&minus;1)/2 = 1,5; A2 memberi (0+3)/2 = 1,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tersedia pula pemeriksaan grafik 2&times;2 pada Bab 11A.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali hasil Model B Bab 3B dengan konteks penuh pemasaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyimpulkan bahwa A harus memilih TV lebih sering karena memiliki angka tertinggi (+4).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan solusi matematis menjadi rekomendasi praktis bagi direktur pemasaran perusahaan A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyampaikan strategi campuran dalam bahasa bisnis yang jelas dan dapat dijalankan (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari mengunci kampanye di TV saja (risiko turun &minus;1 poin bila B meluncurkan Bundling).</li>
    <li>Gunakan pengacakan 37,5% TV dan 62,5% Digital antar-kuartal.</li>
    <li>Keuntungan terjamin rata-rata adalah +1,5 poin pangsa pasar per kuartal.</li>
    <li>Jika dibanding maximin murni (0 poin), strategi campuran menghasilkan tambahan +1,5 poin/kuartal!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpretasi alokasi riil: 3 dari 8 siklus kampanye condong ke TV, 5 dari 8 siklus condong ke Digital (secara acak independen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan peringatan bahwa +1,5 poin adalah rata-rata jangka panjang, bukan angka pasti kuartal depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bagi pesaing B, membagi promo 50:50 memotong potensi kehilangan pasar maksimumnya dari 3 poin menjadi hanya 1,5 poin per kuartal.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam bisnis nyata, pengacakan sering diwujudkan sebagai pembagian porsi anggaran 37,5% TV dan 62,5% Digital secara simultan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan narasi serupa untuk kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuruh tim pemasaran memakai pola tetap 3 kuartal TV berturut-turut lalu 5 kuartal Digital yang mudah ditebak pesaing.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun peluang strategi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca merespons perubahan kecil pada narasi (misal TV naik menjadi +5 saat melawan Promo Harga).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung ulang dampak perubahan 1 tarif kampanye terhadap p*, q*, dan v (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah entri (A1, B1) dari 4 menjadi 5 &rarr; matriks [[5, &minus;1], [0, 3]].</li>
    <li>Hitung D baru = (5+3) &minus; (&minus;1+0) = 9.</li>
    <li>Hitung p* baru = (3/9, 6/9) = (1/3, 2/3) dan q* baru = (4/9, 5/9).</li>
    <li>Nilai permainan v naik dari 1,5 menjadi (15&minus;0)/9 = 5/3 &approx; 1,67 poin/kuartal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan efektivitas TV justru membuat porsi TV A sedikit turun (37,5% &rarr; 33,3%) agar B tetap tak peduli!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan v baru terhadap v lama: selisih +1/6 poin (&approx; +0,17 poin/kuartal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebaliknya, B menaikkan porsi Bundling (50% &rarr; 55,6%) untuk menekan keunggulan baru dari iklan TV perusahaan A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji perubahan 1 entri tanpa menambahkan strategi ke-3.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan temuan paradoks sensitivitas Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka naiknya skor TV otomatis harus menaikkan porsi pemakaian TV.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa nilai permainan</h3></summary>
  <p><strong>Catatan:</strong> Menguji kewajaran nilai v = +1,5 terhadap skenario terburuk, skenario tebakan sempurna, dan rata-rata polos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengaudit nilai v strategi iklan dengan membandingkannya terhadap tolok ukur non-optimal (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tolok ukur 1 (murni defensif A2): selalu menjamin 0 poin.</li>
    <li>Tolok ukur 2 (campuran polos 50:50 A): B akan memilih B2 sehingga A hanya mendapat 1,0 poin.</li>
    <li>Strategi optimal p*=(3/8, 5/8): menjamin +1,5 poin (+0,5 poin lebih tinggi dari 50:50!).</li>
    <li>Seluruh perbandingan cocok berada di dalam rentang [0, 3].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki jaminan baris: murni (0) &lt; acak 50:50 (1,0) &lt; optimal (1,5) &lt; minimax murni (3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sajikan tolok ukur acak 50:50 sebagai bukti bahwa optimasi peluang benar-benar bernilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan A memperoleh +0,5 poin tambahan tiap kuartal semata-mata karena menghitung rasio optimal 3:5 alih-alih asal membagi rata 50:50!</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi jembatan langsung ke Bab 17 (Menaksir nilai permainan campuran).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup soal cerita strategi iklan dengan audit bisnis yang meyakinkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap asal mengacak 50:50 sudah cukup baik tanpa menyadari kerugian 0,5 poin per kuartal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir nilai permainan campuran</h2></summary>

<p><strong>Catatan:</strong> Melatih kepekaan menaksir dan mengaudit kewajaran nilai permainan v secara cepat sebelum maupun sesudah perhitungan eksak.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan rentang [v<sub>&minus;</sub>, v<sup>+</sup>], titik tengah kasar, dan nilai permainan eksak pada semua model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membandingkan taksiran kasar terhadap nilai v sebenarnya untuk menilai deviasi (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model A [[1,&minus;1],[&minus;1,1]]: [&minus;1, 1], titik tengah 0, eksak 0.</li>
    <li>Model B [[4,&minus;1],[0,3]]: [0, 3], titik tengah 1,5, eksak 1,5.</li>
    <li>Model C [[6,2],[1,5]]: [2, 5], titik tengah 3,5, eksak 3,5.</li>
    <li>Model E (3&times;3): [&minus;2, 2], titik tengah 0, eksak &minus;0,9083.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran awal titik tengah: v<sub>est</sub> = (v<sub>&minus;</sub> + v<sup>+</sup>) / 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan titik tengah hanya sebagai tebakan awal cepat, bukan jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B dan C titik tengah kebetulan tepat sama dengan v eksak, namun pada Drill 14C [[8,&minus;2],[&minus;1,5]], titik tengah adalah (&minus;1+5)/2 = 2,0 sedangkan nilai eksaknya 2,375 (selisih 0,375).</p>
  <h4>Batas Cakupan</h4>
  <p>Pada matriks tak simetris berukuran 3&times;3 (Model E), selisih titik tengah bisa mencapai hampir 1 satuan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi cepat sebelum menghadapi studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan titik tengah (v<sub>&minus;</sub>+v<sup>+</sup>)/2 sebagai nilai permainan resmi tanpa menyelesaikan persamaan.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah suatu nilai v yang dilaporkan masuk akal berdasarkan batas ekstrem matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menangkap salah hitung skala atau tanda v dalam 10 detik (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek mutlak 1: v &ge; v<sub>&minus;</sub> (tidak mungkin lebih buruk dari maximin murni).</li>
    <li>Cek mutlak 2: v &le; v<sup>+</sup> (tidak mungkin lebih baik dari minimax murni).</li>
    <li>Cek mutlak 3: v berada di antara entri terkecil dan terbesar matriks.</li>
    <li>Cek khusus 4: pada matriks anti-simetris (Model F), v wajib tepat 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bersarang: min<sub>ij</sub> a<sub>ij</sub> &le; v<sub>&minus;</sub> &le; v &le; v<sup>+</sup> &le; max<sub>ij</sub> a<sub>ij</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila menemukan v di luar [v<sub>&minus;</sub>, v<sup>+</sup>], langsung tandai sebagai galat dan ulangi langkah D atau konstanta k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rekanmu melaporkan v = 5,375 pada Drill 14C (yang rentangnya [&minus;1, 5]), kamu langsung tahu dalam 2 detik bahwa ia lupa mengurangkan konstanta translasi k = 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Memeriksa kewajaran tidak menjamin 100% tepat (harus tetap cek E melawan tiap strategi lawan).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi gerbang audit Bab 4D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima angka v = 6 pada matriks yang nilai tertingginya hanya 5.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum nilai tambah strategi campuran terhadap batas bawah maximin dan batas atas minimax.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan posisi v secara proporsional di dalam selang [v<sub>&minus;</sub>, v<sup>+</sup>] (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika v sangat dekat ke v<sup>+</sup>, pengacakan memberi keuntungan besar bagi pemain baris.</li>
    <li>Jika v sangat dekat ke v<sub>&minus;</sub>, pengacakan justru memberi keuntungan besar bagi pemain kolom.</li>
    <li>Pada Model E (&minus;0,9083 di dalam [&minus;2, 2]), posisi v lebih condong ke bawah sehingga pemain kolom sedikit lebih diuntungkan.</li>
    <li>Indikator posisi relatif = (v &minus; v<sub>&minus;</sub>) / (v<sup>+</sup> &minus; v<sub>&minus;</sub>) &times; 100%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi relatif r = (v &minus; v<sub>&minus;</sub>) / (v<sup>+</sup> &minus; v<sub>&minus;</sub>) &isin; [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung r hanya ketika v<sub>&minus;</sub> &lt; v<sup>+</sup> (hindari pembagian nol pada titik pelana).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Drill 14C (v=2,375 di [&minus;1, 5]): r = 3,375 / 6 = 56,25%, berarti pemain baris merebut sedikit lebih dari separuh celah strategis.</p>
  <h4>Batas Cakupan</h4>
  <p>Ukuran r ini adalah metrik deskriptif tambahan, bukan syarat keseimbangan.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu narasi interpretasi keputusan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio r pada permainan bertitik pelana di mana penyebut v<sup>+</sup> &minus; v<sub>&minus;</sub> = 0.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan nilai taksiran dan nilai eksak lintas semua model Buku 40.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendokumentasikan selisih taksiran dan bukti kewajaran seluruh contoh buku (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: Model | v<sub>&minus;</sub> | v<sup>+</sup> | Titik Tengah | v Eksak | Posisi r.</li>
    <li>Model A: &minus;1 | 1 | 0 | 0 | 50%.</li>
    <li>Model B: 0 | 3 | 1,5 | 1,5 | 50%.</li>
    <li>Model C: 2 | 5 | 3,5 | 3,5 | 50%; Model E: &minus;2 | 2 | 0 | &minus;0,9083 | 27,3%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih taksiran = v<sub>eksak</sub> &minus; v<sub>est</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan catatan ini untuk melatih intuisi sebelum menyelesaikan soal baru tanpa kalkulator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan pada Model D (v=3 di [2,4]), posisi r juga tepat 50%, sementara pada Model E posisi r turun ke 27,3% karena struktur matriks memang lebih memihak kolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk permainan nol-sum dua orang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lampiran pembanding menuju kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan satuan pada tabel sehingga sulit dibandingkan pada kasus bisnis berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa nilai permainan dengan batas rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Menguji batas atas tambahan melalui rata-rata seluruh sel baris/kolom (keputusan acak seragam 1/m atau 1/n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memperketat taksiran nilai permainan tanpa menyelesaikan rumus penuh (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika pemain baris memilih acak seragam p = (1/m, ..., 1/m), nilai minimum kolomnya selalu &le; v.</li>
    <li>Jika pemain kolom memilih acak seragam q = (1/n, ..., 1/n), nilai maksimum barisnya selalu &ge; v.</li>
    <li>Kedua angka acak seragam ini sering jauh lebih ketat daripada [v<sub>&minus;</sub>, v<sup>+</sup>]!</li>
    <li>Ini memberikan celah tebakan cepat untuk memverifikasi hasil LP 3&times;3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas acak seragam: min<sub>j</sub>(rata-rata kolom j) &le; v &le; max<sub>i</sub>(rata-rata baris i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rata-rata baris dan kolom secara mental untuk mempersempit batas v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C [[6,2],[1,5]]: rata-rata kolom = (3,5; 3,5) &rarr; batas bawah langsung 3,5! Rata-rata baris = (4, 3) &rarr; batas atas 4. Jadi 3,5 &le; v &le; 4 (jauh lebih sempit dari [2, 5]!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pada permainan tak seimbang, rata-rata seragam bisa sedikit lebih rendah dari maximin murni; ambil max(v<sub>&minus;</sub>, batas bawah seragam).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kotak alat estimasi cepat Bab 17 sebelum masuk Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rata-rata seluruh sel matriks (grand mean) selalu sama dengan v.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus penetapan diskon dua ritel</h2></summary>

<p><strong>Catatan:</strong> Kajian kasus penutup yang mengemas Model C [[6, 2], [1, 5]] secara utuh dari latar persaingan dua ritel hingga keputusan jadwal diskon siap pakai dan laporan manajemen.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Memahami konteks persaingan promosi antara Ritel X (baris) dan Ritel Y (kolom) dalam merebut poin pangsa pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan skenario perang diskon dua ritel menjadi model permainan nol-sum 2&times;2 yang siap dihitung (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ritel X memilih antara Diskon Akhir Pekan (X1) atau Poin Loyalitas (X2).</li>
    <li>Ritel Y memilih antara Promo Kilat (Y1) atau Paket Bundling (Y2).</li>
    <li>Perubahan pangsa pasar mingguan Ritel X (poin persen): (X1,Y1)=+6, (X1,Y2)=+2, (X2,Y1)=+1, (X2,Y2)=+5.</li>
    <li>Matriks Model C: [[6, 2], [1, 5]] dengan sifat konstan-sum (keuntungan X = kehilangan Y).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala dampak: 1 poin pangsa pasar setara nilai penjualan mingguan tetap di wilayah layanan bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan informasi konteks (jumlah gerai, jam buka) dari angka bayaran perubahan pangsa pasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan seluruh entri matriks bernilai positif (+1 sampai +6), artinya Ritel X selalu unggul secara relatif di semua kombinasi; persoalan strategisnya adalah memaksimalkan besar keunggulan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengabaikan dampak penurunan margin laba jika perang diskon terjadi berkepanjangan (di luar model pangsa pasar murni).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Buku 40 ke dalam kasus bisnis konkret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena seluruh angka positif maka Ritel Y tidak mungkin memiliki strategi optimal minimax.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan seluruh tahap penyelesaian Model C: uji pelana, rumus tertutup, grafik, dan sertifikat minimax.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendemonstrasikan penyelesaian lengkap Model C dari awal sampai bukti akhir (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pelana: baris min (2, 1) &rarr; v<sub>&minus;</sub> = 2; kolom max (6, 5) &rarr; v<sup>+</sup> = 5 (2 &lt; 5, tanpa pelana).</li>
    <li>Rumus tertutup: D = (6+5)&minus;(2+1) = 8; Det = 30&minus;2 = 28.</li>
    <li>Peluang Ritel X: p* = (4/8, 4/8) = (1/2, 1/2) &rarr; 50% Diskon, 50% Poin Loyalitas.</li>
    <li>Peluang Ritel Y: q* = (3/8, 5/8) &rarr; 37,5% Promo Kilat, 62,5% Bundling. Nilai permainan: v = 28/8 = 3,5 poin!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat optimalitas: v<sub>baris</sub> = min(3,5; 3,5) = 3,5 = max(3,5; 3,5) = v<sub>kolom</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan pula verifikasi batas acak seragam Bab 17E: 3,5 &le; v &le; 4 (terbukti sangat wajar!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melawan p*=(0,5; 0,5), strategi Promo Kilat Y1 memberi (6+1)/2 = 3,5 dan Paket Bundling Y2 memberi (2+5)/2 = 3,5. Kedua belah pihak mencapai keseimbangan stabil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak perlu memakai LP 3&times;3 karena hanya ada 2 strategi untuk masing-masing ritel.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung seluruh alat Bab 3, 4, 8, 9, 10, dan 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah p*=(1/2,1/2) juga berlaku untuk Ritel Y (padahal Ritel Y wajib 37,5% : 62,5%!).</p>
  </details>

  <details>
  <summary><h3>C. Memutuskan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan operasional pengacakan mingguan yang dapat dijalankan tim toko tanpa memunculkan pola terbaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merancang prosedur eksekusi strategi campuran mingguan bagi kedua ritel (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ritel X: gunakan pengacakan adil 50:50 independen setiap awal pekan untuk memilih X1 atau X2.</li>
    <li>Ritel Y: gunakan angka acak 1&ndash;8 independen (1&ndash;3 jalankan Y1, 4&ndash;8 jalankan Y2).</li>
    <li>Jaga kerahasiaan realisasi pekan berjalan hingga promosi diumumkan ke publik.</li>
    <li>Tolak pola kaku bergantian (X1, X2, X1, X2) karena Ritel Y akan langsung membalas dengan Y2 lalu Y1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak pola terbaca bagi Ritel X: jatuh dari +3,5 poin/pekan menjadi rata-rata terburuk +1 sampai +2 poin/pekan!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kembali angka bayaran setiap kuartal bila respons pelanggan mulai bergeser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika Ritel X memilih Diskon Akhir Pekan (X1) setiap minggu, Ritel Y akan membalas dengan Bundling (Y2) terus menerus sehingga keunggulan Ritel X anjlok dari +3,5 poin menjadi +2 poin (hilang 1,5 poin/pekan!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengambilan keputusan nyata tetap perlu mempertimbangkan biaya logistik perubahan spanduk dan stok barang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan eksekusi Bab 12E ke praktik ritel modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumumkan kalender diskon satu bulan penuh sekaligus ke pemasok/publik sehingga lawan membaca pilihan aktual.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pelajaran utama kasus diskon dua ritel dan dampaknya bagi posisi kompetitif jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyajikan kesimpulan eksekutif 3 kalimat yang padat angka dan bebas jargon (Hillier &amp; Lieberman, 2001, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi campuran menaikkan keunggulan terjamin Ritel X dari 2 poin menjadi 3,5 poin/pekan (+75% kenaikan jaminan!).</li>
    <li>Sekaligus memangkas potensi kerugian maksimum Ritel Y dari 5 poin menjadi 3,5 poin/pekan (&minus;30% pengurangan risiko!).</li>
    <li>Nilai permainan v = +3,5 poin merupakan titik keseimbangan stabil di mana tidak ada pihak yang diuntungkan bila menyimpang sendiri.</li>
    <li>Rahasia ketahanan strategi bukan menyembunyikan rumus peluang, melainkan menjaga keacakan tiap pekan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan relatif jaminan X = (3,5 &minus; 2) / 2 = +75%; penurunan risiko Y = (5 &minus; 3,5) / 5 = &minus;30%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selalu kedua sisi (keuntungan X dan pertahanan Y) dalam satu paragraf penutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Secara total, analisis strategi campuran membuktikan mengapa promosi ritel yang tampak 'tidak terduga' oleh pelanggan sering kali justru merupakan keputusan paling rasional secara matematis.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila ukuran pasar berkembang atau pelanggan loyal bergeser, perlu model permainan bukan nol-sum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perjalanan konseptual seluruh Buku 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan strategi campuran menghilangkan persaingan padahal hanya mengunci batas optimalnya.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan seluruh artefak kasus (matriks, tabel peluang, sertifikat minimax, dan asumsi) dalam satu arsip ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menutup laporan kajian kasus dengan arsip terverifikasi lengkap (Taha, 2007, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsip 1: Matriks bayaran asli [[6,2],[1,5]] beserta satuan poin pangsa pasar/pekan.</li>
    <li>Arsip 2: Tabel peluang lengkap (X: 50%/50%; Y: 37,5%/62,5%).</li>
    <li>Arsip 3: Sertifikat kesetaraan minimax v = +3,5 di dalam [2, 5].</li>
    <li>Arsip 4: Aturan evaluasi ulang bila harga pokok atau elastisitas promosi berubah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek final arsip: seluruh 4 cek Bab 4D lulus tanpa catatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan tanggal penyusunan dan nama penanggung jawab pemantauan pangsa pasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tuntasnya arsip Model C ini, seluruh rangkaian kompetensi cabang 08. Matematika Terapan (kelompok 06. Analisis Keputusan dan Permainan) resmi selesai dipelajari.</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi ke cabang berikutnya (09. Persamaan Diferensial) memperkenalkan pemodelan perubahan kontinu terhadap waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup resmi Buku 40 sekaligus penutup cabang 08. Matematika Terapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil akhir tanpa mencantumkan matriks asli sehingga tidak bisa diaudit saat data berubah.</p>
  </details>

  <details>
  <summary><h3>F. Keterbatasan model dan evaluasi ulang berkala</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan batasan asumsi permainan nol-sum 2&times;2 di dunia ritel nyata dan kapan model harus diperbarui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengenali tiga kondisi nyata yang memaksa pembaruan atau perluasan model diskon (Winston, 2004, Bab 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batasan 1: jika diskon memperbesar total pembeli baru di pasar (bukan sekadar merebut pelanggan lawan), permainan berubah menjadi bukan nol-sum.</li>
    <li>Batasan 2: jika terdapat ritel ketiga besar di wilayah yang sama, model dua pemain tidak lagi cukup.</li>
    <li>Batasan 3: jika pilihan promo memengaruhi margin laba per unit secara berbeda jauh, ganti satuan matriks dari pangsa pasar ke laba bersih!</li>
    <li>Jadwalkan tinjauan ulang setiap akhir kuartal menggunakan data penjualan riil terbaru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator hitung ulang: pergeseran salah satu sel matriks &ge; 1 poin atau masuknya pesaing besar baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selalu tiga batasan ini pada catatan kaki laporan agar pimpinan memahami ruang lingkup berlakunya angka v = +3,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya Diskon Akhir Pekan (X1) ternyata memangkas margin jauh lebih besar daripada Poin Loyalitas (X2), matriks baru berbasis laba bersih bisa mengubah p* Ritel X secara drastis dari 50:50.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan permainan bukan nol-sum dan multi-pemain berada di luar cakupan Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 40 dengan kejujuran ilmiah mengenai batas asumsi model.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka matriks pangsa pasar selamanya tanpa pernah menguji dampaknya terhadap laba bersih perusahaan.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ol>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2001). <em>Introduction to Operations Research</em> (ed. ke-7). McGraw-Hill. <a href="https://abdulkadir.blog.uma.ac.id/wp-content/uploads/sites/621/2020/01/Introduction-to-Operations-Research-Hillier-Lieberman.pdf">PDF</a></li>
<li>Taha, H. A. (2007). <em>Operations Research: An Introduction</em> (ed. ke-8). Pearson Prentice Hall. <a href="https://lalt.fecfau.unicamp.br/projects/wp-content/uploads/2020/livros/Pesquisa%20Operacional/Hamdy_A_Taha_2007_EN_Operations_Research_An_Introduction_8th_Ed.pdf">PDF</a></li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (ed. ke-4). Brooks/Cole (Cengage Learning).</li>
</ol>
