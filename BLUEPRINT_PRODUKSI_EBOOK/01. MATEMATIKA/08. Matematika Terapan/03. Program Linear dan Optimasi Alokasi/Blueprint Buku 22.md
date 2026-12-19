<h1>Optimasi Nonlinier dan Pemrograman Kuadratik</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> Buku 22 membahas optimasi fungsi tujuan melengkung, optimum tanpa kendala satu dan dua peubah (gradien serta Hessian), kendala kesamaan dengan penggali Lagrange, kendala pertaksamaan dengan syarat KKT sederhana, pemrograman kuadratik, konveksitas/konkavitas, perbedaan optimum lokal dan global, model biaya dan harga nonlinier, serta kajian kasus penentuan luas gudang. Pemrograman bilangan bulat berada pada Buku 21.</p>

<p><strong>Catatan:</strong> Blueprint Buku 22 terdiri atas 18 bab dan 96 subbab (5–6 subbab per bab) sebagai panduan penulisan buku ajar Matematika Terapan dalam Bahasa Indonesia baku. Seluruh titik kritis, turunan, pengali Lagrange/KKT, nilai kuadratik, harga optimal, dan dimensi gudang telah dihitung dan diverifikasi eksak.</p>

<ul>
  <li>Bab 1: Gagasan optimasi nonlinier (6 subbab)</li>
  <li>Bab 2: Optimum tanpa kendala satu peubah (5 subbab)</li>
  <li>Bab 3: Optimum tanpa kendala dua peubah (5 subbab)</li>
  <li>Bab 4: Optimum dengan kendala kesamaan (6 subbab)</li>
  <li>Bab 5: Optimum dengan kendala pertaksamaan (5 subbab)</li>
  <li>Bab 6: Pemrograman kuadratik (5 subbab)</li>
  <li>Bab 7: Penyelesaian kuadratik sederhana (6 subbab)</li>
  <li>Bab 8: Fungsi cekung dan cembung (5 subbab)</li>
  <li>Bab 9: Optimum lokal dan global (5 subbab)</li>
  <li>Bab 10: Model biaya nonlinier terapan (6 subbab)</li>
  <li>Bab 11: Tabel titik kritis (5 subbab)</li>
  <li>Bab 12: Kesalahan umum optimasi nonlinier (5 subbab)</li>
  <li>Bab 13: Latihan tanpa kendala (6 subbab)</li>
  <li>Bab 14: Latihan berkendala (5 subbab)</li>
  <li>Bab 15: Soal cerita biaya produksi melengkung (5 subbab)</li>
  <li>Bab 16: Menaksir titik optimum (6 subbab)</li>
  <li>Bab 17: Optimasi nonlinier dan keputusan harga (5 subbab)</li>
  <li>Bab 18: Kajian kasus penentuan luas gudang (5 subbab)</li>
</ul>

<details><summary><h2>Bab 1: Gagasan optimasi nonlinier</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan fungsi tujuan melengkung seperti biaya rata-rata dan keuntungan kuadratik.</p>

<details><summary><h3>A. Tujuan melengkung</h3></summary>
<p><strong>Brief:</strong> Subbab 1.A merumuskan fungsi tujuan kuadratik untuk model biaya bengkel cetak dengan parameter \(a=1\).</p>
<h4>Tujuan</h4>
<p>Setelah mempelajari bagian ini, pembaca dapat menentukan titik minimum dan nilai biaya minimum untuk parameter \((a,h,k)=(1,2,5)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=2x-4=0\) memberi kandidat optimum \(x^*=2\).</li><li>Karena \(f''(x)=2>0\), fungsi cembung dan titik stasioner tersebut merupakan minimum.</li><li>Substitusi \(x^*=2\) ke fungsi menghasilkan \(f^*=5\) (indeks 1).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel riil \(x_{1A}\) mewakili skala biaya bengkel cetak. Simbol \(f^*_{1A}=5\) menyatakan nilai minimum fungsi pada model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi tujuan ialah \(f_{1A}(x)=1x^2-4x+9\). Cari titik stasioner dengan syarat orde pertama \(f'(x)=0\), lalu periksa kelengkungan melalui \(f''(x)=2>0\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model bengkel cetak, \(f'_{1A}(x)=2x-4\). Persamaan \(2x-4=0\) menghasilkan \(x^*=2\); karena \(f''_{1A}(2)=2>0\), nilai minimumnya \(f^*_{1A}=f_{1A}(2)=5\).</li><li>Hitung \(f_{1A}(3)\), kemudian bandingkan hasilnya dengan minimum. Kunci: \(f_{1A}(3)=6\), yaitu 1 satuan di atas \(f^*_{1A}=5\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini terbatas pada fungsi tujuan melengkung dalam Bab 1 sebagai pengantar optimasi nonlinier. Model dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 1 menuju kajian kasus gudang Bab 18; Sumber: Hillier & Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan minimum hanya dari \(f'(x)=0\); pastikan kelengkungan diperiksa melalui \(f''(x)=2>0\). Jika domain model dibatasi, titik kandidat juga harus memenuhi batas tersebut.</p>
</details>

<details><summary><h3>B. Contoh fungsi biaya</h3></summary>
<p><strong>Brief:</strong> Penentuan titik minimum dan nilai biaya melalui turunan pertama serta turunan kedua pada \(x^*=3\).</p>
<h4>Tujuan</h4>
<p>Menguraikan analisis fungsi biaya bengkel cetak dengan parameter \((a,h,k)=(2,3,8)\), dari pencarian titik stasioner hingga verifikasi minimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=4x-12=0\) memberikan titik stasioner \(x^*=3\).</li><li>Nilai \(f''(x)=4>0\) menunjukkan kurva cembung; karena fungsi kuadratik ini terdefinisi pada seluruh \(\mathbb{R}\), titik tersebut merupakan minimum global.</li><li>Substitusi \(x=3\) ke fungsi menghasilkan biaya minimum \(f^*=8\) (indeks 2).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{1B}\in\mathbb{R}\) menyatakan skala biaya bengkel cetak. Simbol \(f^*_{1B}=8\) menyatakan nilai minimum fungsi tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{1B}(x)=2x^2-12x+26\). Cari kandidat dengan syarat orde pertama \(f'(x)=0\), lalu verifikasi melalui syarat orde kedua \(f''(x)=4>0\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model biaya bengkel cetak, \(f'_{1B}(x)=4x-12\). Penyelesaian \(4x-12=0\) memberi \(x^*=3\); karena \(f''_{1B}(3)=4>0\), titik itu meminimumkan fungsi secara global dengan \(f^*_{1B}=8\).</li><li>Hitung biaya saat \(x=4\), kemudian bandingkan dengan minimum. Hasilnya \(f_{1B}(4)=10\), atau 2 satuan di atas \(f^*_{1B}\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada contoh fungsi biaya untuk gagasan optimasi nonlinier di Bab 1. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 1 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan minimum. Periksa pula turunan kedua dan pastikan domain atau batas model tidak menyingkirkan titik kandidat; pada contoh ini domainnya \(\mathbb{R}\), sehingga \(x=3\) layak.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Verifikasi titik stasioner dan nilai minimum fungsi biaya, yaitu \(f^*=11\).</p>
<h4>Tujuan</h4>
<p>Menguasai pemeriksaan solusi untuk model biaya bengkel cetak dengan parameter \((a,h,k)=(1,4,11)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Dari \(f'(x)=2x-8=0\), diperoleh kandidat optimum \(x^*=4\).</li><li>Karena \(f''(x)=2>0\), fungsi cembung dan titik stasioner merupakan minimum.</li><li>Substitusi \(x^*=4\) ke fungsi memberi \(f^*=11\), berindeks 3.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{1C}\in\mathbb{R}\) merepresentasikan skala biaya bengkel cetak. Nilai optimum lokal sekaligus global dinyatakan dengan \(f^*_{1C}=11\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{1C}(x)=1x^2-8x+27\). Tentukan kandidat dengan syarat orde pertama \(f'(x)=0\), lalu verifikasi melalui syarat orde kedua \(f''(x)=2>0\) dan evaluasi fungsi pada kandidat tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model biaya bengkel cetak \(f_{1C}(x)=1x^2-8x+27\), persamaan \(f'(x)=2x-8=0\) memberi \(x^*=4\). Nilai \(f''(4)=2>0\) menegaskan minimum global dengan \(f^*=11\).</li><li>Hitung \(f_{1C}(5)\), kemudian bandingkan dengan minimum. Hasilnya \(12\), lebih besar satu satuan daripada \(f^*=11\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini membatasi pemeriksaan solusi pada gagasan optimasi nonlinier di Bab 1; optimasi bilangan bulat menjadi bahasan Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 1 menuju kajian kasus gudang Bab 18; Sumber: Boyd &amp; Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Kesimpulan \(f'(x)=0\) saja belum membuktikan minimum. Periksa kelengkungan melalui \(f''(x)=2\) dan pastikan kandidat memenuhi batas kelayakan yang ditetapkan untuk biaya bengkel cetak.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Tafsirkan hasil minimisasi sebagai ukuran efisiensi pengeluaran bengkel cetak.</p>
<h4>Tujuan</h4>
<p>Peserta mampu menentukan dan menafsirkan skala biaya optimal untuk model bengkel cetak dengan parameter $(a,h,k)=(2,5,14)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=4x-20=0$ memberi titik stasioner $x^*=5$.</li><li>Karena $f''(x)=4>0$, fungsi cembung dan titik tersebut merupakan minimum global.</li><li>Substitusi $x^*=5$ ke fungsi menghasilkan biaya minimum $f^*=14$ (indeks 4).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{1D}\in\mathbb{R}$ merepresentasikan skala biaya bengkel cetak. Simbol $f^*_{1D}=14$ menyatakan nilai fungsi pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{1D}(x)=2x^2-20x+64$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu periksa sifatnya melalui $f''(x)=4>0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model tersebut, $f'(x)=4x-20=0$ menghasilkan $x^*=5$. Nilai $f''(5)=4>0$ mengonfirmasi minimum global, dengan $f^*=14$.</li><li>Hitung $f_{1D}(6)$ dan bandingkan dengan nilai minimum. Kunci: $f_{1D}(6)=16$, yakni 2 satuan lebih besar daripada $f^*=14$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini membatasi pembahasan pada gagasan optimasi nonlinier Bab 1. Variabel bilangan bulat menjadi bahasan Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 1 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja cukup untuk menetapkan minimum, tanpa memeriksa kelengkungan melalui $f''(x)=4$ maupun memastikan batas kelayakan biaya bengkel cetak.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Soal indeks 5 menguji penentuan dan verifikasi titik kritis pada model biaya bengkel cetak.</p>
<h4>Tujuan</h4>
<p>Menggunakan syarat turunan untuk menemukan titik kritis, mengklasifikasikannya, dan menghitung biaya pada titik tersebut dengan parameter $(a,h,k)=(1,6,17)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=2x-12=0$, diperoleh kandidat titik kritis $x^*=6$.</li><li>Nilai $f''(x)=2>0$ menunjukkan fungsi cembung, sehingga titik kritis itu merupakan minimum.</li><li>Substitusi $x^*=6$ memberi biaya minimum $f^*=17$; indeks kasusnya 5.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{1E}\in\mathbb{R}$ menyatakan skala biaya bengkel cetak. Simbol $f^*_{1E}=17$ menandai nilai minimum fungsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{1E}(x)=1x^2-12x+53$. Tentukan titik kritis dengan menyelesaikan $f'(x)=0$, lalu periksa $f''(x)=2>0$. Terakhir, evaluasi fungsi pada titik tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{1E}(x)=1x^2-12x+53$, persamaan $f'(x)=2x-12=0$ menghasilkan $x^*=6$. Karena $f''(6)=2>0$, titik itu adalah minimum global dengan $f^*=17$.</li><li>Hitung $f_{1E}(7)$ dan bandingkan dengan minimum. Hasilnya $18$, yakni satu satuan lebih tinggi daripada $f^*=17$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Materi ini terbatas pada pemeriksaan titik kritis dalam pembahasan gagasan optimasi nonlinier di Bab 1. Formulasi variabel bilangan bulat disajikan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 1 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah membuktikan minimum, tanpa memeriksa $f''(x)=2$. Jika skala biaya dibatasi, mengabaikan kelayakan batas domain juga dapat menyebabkan kesimpulan keliru.</p>
</details>

<details><summary><h3>F. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Uji status kendala biaya bengkel cetak pada kandidat solusi \(x^*=7\), Unit 6, dengan parameter \((a,h,k)=(2,7,20)\).</p>
<h4>Tujuan</h4>
<p>Menentukan kondisi optimal fungsi biaya dan membedakan verifikasi optimum dari pemeriksaan keaktifan kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan stasioner \(f'(x)=4x-28=0\) memberikan kandidat \(x^*=7\).</li><li>Turunan kedua bernilai \(4\), sehingga fungsi konveks ketat dan kandidat tersebut merupakan minimum global pada domain \(\mathbb{R}\).</li><li>Nilai fungsi di titik itu adalah \(f(7)=20\); status kendala aktif tidak dapat dipastikan tanpa bentuk kendala dan batas kelayakan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{1F}\in\mathbb{R}\) merepresentasikan skala biaya bengkel cetak. Notasi \(f^*_{1F}=20\) menyatakan nilai minimum fungsi pada solusi \(x^*_{1F}=7\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{1F}(x)=2x^2-28x+118\). Cari titik stasioner dari \(f'(x)=4x-28=0\), lalu verifikasi \(f''(x)=4>0\) dan hitung \(f_{1F}(7)=20\). Untuk menguji keaktifan kendala, bandingkan solusi dengan kendala eksplisit; data yang tersedia belum mencantumkan kendala tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi biaya bengkel cetak, \(4x-28=0\) menghasilkan \(x^*=7\). Karena \(f''(7)=4>0\), titik ini adalah minimum global dengan nilai \(20\).</li><li>Hitung \(f_{1F}(8)\) dan bandingkan dengan nilai minimum. Hasilnya \(22\), atau 2 satuan lebih besar daripada \(f^*_{1F}\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pengenalan optimasi nonlinier dan verifikasi kandidat dalam Bab 1. Formulasi bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 1 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan kendala aktif hanya dari \(f'(x^*)=0\), atau mengabaikan uji kelengkungan dan pemeriksaan kelayakan. Tanpa persamaan kendala maupun batas domain, keaktifan kendala belum dapat ditetapkan.</p>
</details>

</details>

<details><summary><h2>Bab 2: Optimum tanpa kendala satu peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pencarian titik kritis $f'(x)=0$ dan klasifikasi dengan uji turunan kedua.</p>

<details><summary><h3>A. Titik kritis</h3></summary>
<p><strong>Brief:</strong> Penetapan titik kritis pada model produksi botol kaca berkode 2A dengan parameter \(a=2\).</p>
<h4>Tujuan</h4>
<p>Menentukan skala produksi yang meminimumkan fungsi biaya botol kaca untuk parameter \((a,h,k)=(2,3,7)\), lalu memverifikasi sifat titik optimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian persamaan \(f'(x)=4x-12=0\) memberikan kandidat titik kritis \(x^*=3\).</li><li>Nilai turunan kedua, \(f''(x)=4>0\), menunjukkan fungsi cembung dan mengonfirmasi minimum di titik tersebut.</li><li>Substitusi \(x^*=3\) ke fungsi menghasilkan \(f^*=7\), sesuai indeks 7.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{2A}\in\mathbb{R}\) menyatakan skala produksi botol kaca. Nilai fungsi pada solusi optimal ditulis \(f^*_{2A}=7\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{2A}(x)=2x^2-12x+25\). Cari titik stasioner dengan syarat orde pertama \(f'(x)=0\), kemudian periksa \(f''(x)=4>0\) untuk menetapkan minimum. Karena koefisien kuadrat positif, titik tersebut merupakan minimum global pada \(\mathbb{R}\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Model botol kaca \(f_{2A}(x)=2x^2-12x+25\) memiliki turunan \(4x-12\). Persamaan \(4x-12=0\) memberi \(x^*=3\); dengan \(f''(3)=4>0\), diperoleh minimum global \(f^*=7\).</li><li>Hitung \(f_{2A}(4)\), lalu bandingkan dengan nilai minimum. Hasilnya \(f_{2A}(4)=9\), yaitu 2 satuan lebih tinggi daripada \(f^*=7\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pencarian titik kritis untuk optimasi satu peubah tanpa kendala dalam Bab 2. Formulasi produksi dengan variabel bilangan bulat dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 2 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan optimum hanya dari \(f'(x)=0\): periksa tanda turunan kedua dan, bila skala produksi dibatasi, pastikan kandidat memenuhi batas kelayakan serta bandingkan dengan titik batas.</p>
</details>

<details><summary><h3>B. Uji turunan kedua</h3></summary>
<p><strong>Brief:</strong> Menentukan titik stasioner dan mengklasifikasikannya melalui turunan kedua pada $x^*=4$.</p>
<h4>Tujuan</h4>
<p>Menerapkan kriteria turunan kedua pada model produksi botol kaca dengan parameter $(a,h,k)=(3,4,10)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=6x-24$, diperoleh titik stasioner $x^*=4$.</li><li>Nilai $f''(x)=6$ menunjukkan kelengkungan positif dan menetapkan titik tersebut sebagai minimum.</li><li>Evaluasi fungsi memberi $f(4)=10$; nilai optimum ini berindeks 8.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala produksi botol kaca dimodelkan oleh peubah kontinu $x_{2B}\in\mathbb{R}$. Nilai minimum lokal sekaligus global dinyatakan sebagai $f^*_{2B}=10$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{2B}(x)=3x^2-24x+58$. Cari kandidat dengan menyelesaikan $f'(x)=0$, lalu klasifikasikan melalui $f''(x)=6>0$. Terakhir, substitusikan kandidat ke fungsi untuk memperoleh nilai optimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model botol kaca, $f'(x)=6x-24=0$ menghasilkan $x^*=4$. Karena $f''(4)=6>0$, titik itu merupakan minimum global dengan $f^*=10$.</li><li>Hitung $f_{2B}(5)$ dan bandingkan dengan nilai minimum. Hasilnya $13$, atau 3 satuan lebih besar daripada $f^*=10$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kriteria turunan kedua untuk optimasi satu peubah tanpa kendala di Bab 2. Optimasi dengan peubah bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 2 menuju kajian kasus gudang Bab 18; Sumber: Boyd &amp; Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja cukup untuk menetapkan minimum mengabaikan klasifikasi melalui $f''(x)=6$. Pada model dengan batas produksi, kandidat juga harus memenuhi batas kelayakan tersebut.</p>
</details>

<details><summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Verifikasi titik stasioner pada model produksi botol kaca berparameter $(a,h,k)=(2,5,13)$ dan tunjukkan bahwa nilai minimumnya $f^*=13$.</p>
<h4>Tujuan</h4>
<p>Peserta mampu menentukan titik optimum dan nilai fungsi minimum pada contoh produksi botol kaca satu peubah tanpa kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=4x-20=0$ diperoleh kandidat stasioner $x^*=5$.</li><li>Karena $f''(x)=4>0$, fungsi cembung dan titik tersebut merupakan minimum global.</li><li>Substitusi $x^*=5$ memberi $f^*=13$; nilai ini tercatat pada indeks 9.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah kontinu $x_{2C}\in\mathbb{R}$ menyatakan skala produksi botol kaca. Simbol $f^*_{2C}=13$ menandai nilai optimum model.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{2C}(x)=2x^2-20x+63$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu periksa $f''(x)=4>0$. Nilai fungsi pada kandidat ialah $f_{2C}(5)=2(25)-20(5)+63=13$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi produksi botol kaca tersebut, persamaan $4x-20=0$ menghasilkan $x^*=5$. Turunan kedua bernilai $f''(5)=4>0$, sehingga minimum globalnya adalah $13$.</li><li>Hitung $f_{2C}(6)$ dan bandingkan dengan minimum. Hasilnya $15$, atau 2 satuan lebih tinggi daripada $f^*=13$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada contoh Bab 2 tentang optimasi satu peubah tanpa kendala. Kasus variabel bilangan bulat dialihkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 2 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menyimpulkan optimum dapat menghasilkan keputusan keliru. Periksa tanda turunan kedua dan, bila skala produksi dibatasi, pastikan kandidat memenuhi batas kelayakan tersebut.</p>
</details>

<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menafsirkan pemeriksaan solusi optimum sebagai ukuran efisiensi pada model produksi botol kaca.</p>
<h4>Tujuan</h4>
<p>Menggunakan turunan dan evaluasi fungsi untuk memvalidasi solusi model produksi botol kaca dengan parameter $(a,h,k)=(3,6,16)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=6x-36=0$ memberikan titik stasioner $x^*=6$.</li><li>Nilai $f''(x)=6$ positif, sehingga titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x=6$ ke fungsi menghasilkan biaya minimum $f^*=16$ (indeks 10).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{2D}\in\mathbb{R}$ menyatakan skala produksi botol kaca. Notasi $f^*_{2D}=16$ menunjukkan nilai fungsi pada solusi optimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{2D}(x)=3x^2-36x+124$. Cari titik stasioner dengan syarat orde pertama $f'(x)=0$, lalu periksa kelengkungan melalui $f''(x)=6>0$ dan hitung nilai fungsi pada titik tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi produksi botol kaca tersebut, $f'(x)=6x-36=0$ menghasilkan $x^*=6$. Karena $f''(6)=6>0$, titik itu merupakan minimum global dengan nilai $f^*=16$.</li><li>Hitung $f_{2D}(7)$ dan bandingkan dengan nilai minimum. Hasilnya $19$, atau 3 satuan lebih tinggi daripada $f^*=16$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada verifikasi optimum tanpa kendala untuk satu peubah di Bab 2. Kasus dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 2 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap syarat $f'(x)=0$ sudah cukup tanpa memeriksa turunan kedua. Pastikan pula titik $x^*=6$ berada dalam rentang produksi yang diizinkan apabila model menetapkan batas produksi.</p>
</details>

<details><summary><h3>E. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Uji calon minimum dan kelayakan batas produksi pada model botol kaca (indeks 11).</p>
<h4>Tujuan</h4>
<p>Menganalisis model produksi botol kaca dengan parameter $(a,h,k)=(2,7,19)$, termasuk menentukan titik minimum dan memeriksa batas kelayakan produksi.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-28=0$ memberikan calon titik stasioner $x^*=7$.</li><li>Turunan kedua bernilai $f''(x)=4>0$, sehingga fungsi cembung dan titik stasioner merupakan minimum.</li><li>Substitusi $x^*=7$ ke fungsi menghasilkan $f^*=19$ (indeks 11).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah real $x_{2E}$ mengukur skala produksi botol kaca. Simbol $f^*_{2E}=19$ menyatakan nilai minimum model; kelayakan titik tersebut terhadap batas produksi harus diperiksa terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{2E}(x)=2x^2-28x+117$. Cari titik stasioner dengan menyelesaikan $f'(x)=4x-28=0$, lalu verifikasi sifatnya melalui $f''(x)=4>0$. Terakhir, evaluasi fungsi pada kandidat dan cek apakah nilai $x$ memenuhi batas produksi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Model botol kaca memiliki titik stasioner saat $4x-28=0$, yakni $x^*=7$. Karena $f''(7)=4>0$, titik ini adalah minimum global, dengan $f_{2E}(7)=19$.</li><li>Hitung $f_{2E}(8)$ dan bandingkan dengan minimum. Hasilnya $21$, yaitu 2 satuan lebih tinggi daripada $f^*=19$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pengujian batas kelayakan dalam konteks optimum tanpa kendala satu peubah di Bab 2. Model dengan keputusan bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 2 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan optimum. Pastikan tanda turunan kedua dan kelayakan $x^*=7$ terhadap batas produksi botol kaca telah diperiksa.</p>
</details>

</details>

<details><summary><h2>Bab 3: Optimum tanpa kendala dua peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas syarat stasioner ke gradien nol dan uji determinan matriks Hessian.</p>

<details><summary><h3>A. Turunan parsial nol</h3></summary>
<p><strong>Brief:</strong> Subbab 3.A merumuskan kondisi turunan bernilai nol untuk fungsi kapasitas tangki minyak berkode 3A, dengan parameter \(a=3\).</p>
<h4>Tujuan</h4>
<p>Menentukan titik optimum fungsi kapasitas tangki minyak untuk parameter \((a,h,k)=(3,4,9)\), lalu memverifikasi sifatnya melalui turunan kedua.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=6x-24=0\) memberikan kandidat stasioner \(x^*=4\).</li><li>Nilai \(f''(x)=6>0\) menunjukkan kelengkungan cembung dan mengonfirmasi minimum.</li><li>Substitusi \(x^*=4\) ke fungsi menghasilkan \(f^*=9\); evaluasi di \(x=5\) memberikan 12 (indeks 12).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{3A}\in\mathbb{R}\) merepresentasikan skala kapasitas tangki minyak. Notasi \(f^*_{3A}=9\) menyatakan nilai fungsi pada optimum lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{3A}(x)=3x^2-24x+57\). Cari titik stasioner dengan menyelesaikan \(f'(x)=6x-24=0\), sehingga \(x^*=4\). Verifikasi \(f''(x)=6>0\); kemudian hitung \(f_{3A}(4)=9\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model tangki berkode 3A, persamaan stasioner \(6x-24=0\) menetapkan \(x^*=4\). Karena \(f''(4)=6>0\), titik tersebut merupakan minimum global dengan nilai \(f^*=9\).</li><li>Hitung \(f_{3A}(5)\), kemudian bandingkan hasilnya dengan nilai optimum. Kunci: \(f_{3A}(5)=12\), yakni 3 satuan di atas \(f^*=9\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kondisi turunan nol dalam Bab 3, yaitu optimum tanpa kendala dua peubah. Formulasi bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 3 menuju kajian kasus gudang Bab 18; Sumber: Boyd &amp; Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan minimum tanpa memeriksa \(f''(x)=6\), atau mengabaikan batas kelayakan kapasitas tangki apabila batas tersebut diberlakukan pada model.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Analisis turunan pertama dan kedua pada kasus kapasitas tangki minyak dengan kandidat optimum di $x^*=5$.</p>
<h4>Tujuan</h4>
<p>Kasus ini menggunakan parameter $(a,h,k)=(4,5,12)$ untuk menentukan titik minimum fungsi kapasitas tangki minyak melalui turunan.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=8x-40=0$ memberi kandidat stasioner $x^*=5$.</li><li>Karena $f''(x)=8>0$, fungsi cekung ke atas dan titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x^*=5$ ke fungsi menghasilkan $f^*=12$ (indeks 13).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{3B}\in\mathbb{R}$ menyatakan skala kapasitas tangki minyak. Notasi $f^*_{3B}=12$ menunjukkan nilai fungsi pada optimum lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{3B}(x)=4x^2-40x+112$. Cari titik stasioner dengan menyelesaikan $f'(x)=0$, lalu periksa turunan kedua: $f''(x)=8>0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi kapasitas tangki minyak tersebut, $f'(x)=8x-40=0$ menghasilkan $x^*=5$. Nilai $f''(5)=8>0$ menegaskan minimum global, dengan $f^*=12$.</li><li>Hitung $f_{3B}(6)$ dan bandingkan dengan nilai minimum. Hasilnya $16$, yakni 4 satuan lebih besar daripada $f^*=12$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada contoh kasus dalam Bab 3, yaitu optimasi tanpa kendala dua peubah. Formulasi dengan variabel bilangan bulat tersedia di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 3 menuju kajian kasus gudang Bab 18; Sumber: Nocedal &amp; Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap syarat $f'(x)=0$ sudah cukup tanpa memeriksa $f''(x)=8$. Periksa pula kelayakan kandidat terhadap batas kapasitas tangki jika batas tersebut diberlakukan.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Verifikasi turunan, kelengkungan, dan nilai fungsi pada titik stasioner menunjukkan minimum sebesar $15$.</p>
<h4>Tujuan</h4>
<p>Memeriksa solusi model kapasitas tangki minyak dengan parameter $(a,h,k)=(3,6,15)$ serta mengonfirmasi nilai optimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=6x-36$, titik stasioner diperoleh pada $x^*=6$.</li><li>Nilai $f''(x)=6$ menandakan kelengkungan positif, sehingga titik tersebut merupakan minimum.</li><li>Substitusi $x^*=6$ ke fungsi menghasilkan $f^*=15$ (indeks 14).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala kapasitas tangki minyak dimodelkan sebagai peubah kontinu $x_{3C}\in\mathbb{R}$. Simbol $f^*_{3C}=15$ menyatakan nilai minimum; status global berlaku pada domain real model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{3C}(x)=3x^2-36x+123$. Cari titik stasioner dengan $f'(x)=0$, lalu periksa turunan kedua: $f''(x)=6>0$. Terakhir, hitung nilai fungsi pada titik tersebut; sebelum menerapkan hasil ke kapasitas fisik, pastikan batas operasional model terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model tangki, $f'_{3C}(x)=6x-36=0$ memberikan $x^*=6$. Karena $f''_{3C}(6)=6>0$ dan koefisien kuadrat positif, minimum global pada $\mathbb{R}$ bernilai $f_{3C}(6)=15$.</li><li>Hitung $f_{3C}(7)$ dan bandingkan dengan minimum. Hasilnya $18$, yaitu $3$ satuan lebih besar daripada $f^*=15$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas verifikasi hasil pada Bab 3, yang mengkaji optimum tanpa kendala dua peubah. Optimasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 3 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ cukup untuk menyimpulkan minimum tanpa memeriksa $f''(x)$, atau mengabaikan batas kapasitas tangki sebelum menafsirkan solusi secara fisik.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menafsirkan hasil optimasi sebagai ukuran efisiensi kapasitas tangki minyak.</p>
<h4>Tujuan</h4>
<p>Subbab ini mengarahkan pembaca untuk menilai solusi kapasitas tangki minyak dengan parameter $(a,h,k)=(4,7,18)$ melalui nilai optimum dan makna praktisnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=8x-56=0$ memberikan titik stasioner $x^*=7$.</li><li>Karena $f''(x)=8>0$, fungsi cekung ke atas dan titik stasioner tersebut merupakan minimum global.</li><li>Substitusi $x^*=7$ menghasilkan $f^*=18$ (indeks 15), sebagai nilai efisiensi pada kapasitas optimal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{3D}\in\mathbb{R}$ menyatakan skala kapasitas tangki minyak. Notasi $f^*_{3D}=18$ merujuk pada nilai fungsi minimum yang dicapai di $x_{3D}=7$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{3D}(x)=4x^2-56x+214$. Tentukan kandidat optimum dengan syarat orde pertama $f'(x)=0$, lalu periksa sifatnya melalui $f''(x)=8>0$. Terakhir, hitung nilai fungsi pada kandidat tersebut dan verifikasi kesesuaiannya dengan batas kapasitas yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{3D}(x)=4x^2-56x+214$, diperoleh $f'(x)=8x-56=0$ sehingga $x^*=7$. Nilai $f''(7)=8>0$ mengonfirmasi minimum global, dengan $f^*=18$.</li><li>Hitung $f_{3D}(8)$ dan bandingkan dengan nilai minimum. Hasilnya $22$, atau 4 satuan lebih tinggi daripada $f^*=18$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada penafsiran hasil optimasi dalam Bab 3, yaitu optimum tanpa kendala dua peubah. Kapasitas bilangan bulat tidak dibahas di sini; materi tersebut tersedia di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 3 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan optimum, tanpa memeriksa $f''(x)=8$ dan kelayakan nilai $x=7$ terhadap batas kapasitas tangki.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Indeks 16 memakai model tangki minyak untuk melatih penentuan dan pencatatan titik minimum.</p>
<h4>Tujuan</h4>
<p>Menentukan skala kapasitas optimal pada model berparameter $(a,h,k)=(3,8,21)$, lalu mencatat lokasi dan nilai minimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=6x-48=0$ memberikan calon titik stasioner $x^*=8$.</li><li>Karena $f''(x)=6>0$, grafik cekung ke atas; titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x=8$ ke fungsi menghasilkan $f(8)=21$, sehingga pasangan optimum adalah $(8,21)$ pada indeks 16.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{3E}\in\mathbb{R}$ menyatakan skala kapasitas tangki minyak. Simbol $f^*_{3E}=21$ merujuk pada nilai fungsi minimum, yang dicapai saat $x_{3E}=8$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{3E}(x)=3x^2-48x+213$. Cari titik stasioner dari $f'(x)=0$, kemudian periksa $f''(x)=6>0$. Terakhir, hitung nilai fungsi di titik tersebut dan pastikan nilai $x$ memenuhi batas kapasitas yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model tangki minyak, $f'_{3E}(x)=6x-48=0$ memberi $x^*=8$. Nilai $f''(8)=6>0$ mengonfirmasi minimum global pada domain real, dengan $f^*=f_{3E}(8)=21$.</li><li>Hitung $f_{3E}(9)$ dan bandingkan dengan nilai minimum. Hasilnya $f_{3E}(9)=24$, yaitu 3 satuan lebih besar daripada $f^*=21$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pencatatan hasil di Bab 3, yakni optimum tanpa kendala dua peubah; optimasi dengan variabel bilangan bulat dialihkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 3 menuju kajian kasus gudang Bab 18; Sumber: Hillier & Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja sudah membuktikan optimum. Pastikan uji kelengkungan menunjukkan $f''=6>0$ dan kandidat $x=8$ berada dalam batas kapasitas tangki yang ditetapkan.</p>
</details>

</details>

<details><summary><h2>Bab 4: Optimum dengan kendala kesamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan metode penggali Lagrange untuk mengoptimalkan fungsi bersyarat persamaan.</p>

<details><summary><h3>A. Penggali Lagrange</h3></summary>
<p><strong>Brief:</strong> Perumusan penggali Lagrange untuk model alokasi waktu belajar, kode 4A dengan parameter \(a=1\).</p>
<h4>Tujuan</h4>
<p>Menuntaskan analisis penggali Lagrange pada model alokasi waktu belajar dengan parameter \((a,h,k)=(1,5,11)\), termasuk pemeriksaan titik stasioner dan kelayakan domain.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari \(f'(x)=2x-10\), persamaan stasioner memberikan kandidat \(x^*=5\).</li><li>Turunan kedua bernilai \(f''(x)=2>0\), sehingga titik tersebut merupakan minimum.</li><li>Substitusi \(x=5\) ke fungsi menghasilkan \(f^*=11\); nilai ini tercatat sebagai indeks 17.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel riil \(x_{4A}\) merepresentasikan skala waktu belajar yang dialokasikan. Nilai fungsi pada optimum dinyatakan dengan \(f^*_{4A}=11\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{4A}(x)=1x^2-10x+36\). Selesaikan syarat stasioner \(f'(x)=0\), lalu periksa \(f''(x)=2>0\). Terakhir, hitung nilai fungsi di kandidat dan pastikan kandidat memenuhi batas alokasi yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi alokasi \(f_{4A}(x)=1x^2-10x+36\), persamaan \(2x-10=0\) memberi \(x^*=5\). Karena \(f''(5)=2>0\), titik itu merupakan minimum global dengan nilai \(f^*=11\).</li><li>Hitung \(f_{4A}(6)\), kemudian bandingkan dengan nilai minimum. Hasilnya \(12\), atau satu satuan lebih tinggi daripada \(f^*=11\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada penggali Lagrange dalam Bab 4 mengenai optimum dengan kendala kesamaan. Optimasi dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 4 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan optimum, tanpa memeriksa kelengkungan melalui \(f''(x)=2\) dan tanpa menguji apakah \(x=5\) memenuhi batas alokasi waktu belajar.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Evaluasi turunan pertama dan kedua pada alokasi belajar optimal \(x^*=6\).</p>
<h4>Tujuan</h4>
<p>Menganalisis model alokasi waktu belajar dengan parameter \((a,h,k)=(2,6,14)\), termasuk verifikasi titik optimum dan penerapan pengali Lagrange pada kendala kesamaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk \(f'(x)=4x-24\), persamaan stasioner \(f'(x)=0\) memberikan \(x^*=6\).</li><li>Nilai \(f''(x)=4>0\) menunjukkan kelengkungan positif dan mengonfirmasi bahwa titik stasioner merupakan minimum.</li><li>Substitusi \(x^*=6\) ke fungsi menghasilkan \(f^*=14\), dengan indeks 18.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{4B}\in\mathbb{R}\) merepresentasikan skala alokasi waktu belajar. Nilai fungsi pada optimum ditulis \(f^*_{4B}=14\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya \(f_{4B}(x)=2x^2-24x+86\). Tentukan titik stasioner dari \(f'(x)=0\), lalu periksa \(f''(x)=4>0\). Karena fungsi kuadratik ini cembung pada seluruh \(\mathbb{R}\), titik stasionernya merupakan minimum global pada domain tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk memaksimumkan \(f(x,y)=xy\) dengan \(2x+y=20\), kondisi Lagrange menghasilkan \(y=2\lambda\) dan \(x=\lambda\). Bersama kendala, diperoleh \(x^*=5\), \(y^*=10\), \(\lambda^*=5\), dan \(f^*=50\).</li><li>Periksa pasangan layak \((4,12)\) pada kendala \(2x+y=20\). Nilai fungsinya ialah \(f(4,12)=48\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup contoh kasus Bab 4, yaitu optimasi dengan kendala kesamaan. Optimasi dengan variabel bilangan bulat dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 4 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menerima \(f'(x)=0\) sebagai bukti optimum tanpa memeriksa \(f''(x)=4\) dapat mengaburkan jenis titik stasioner. Periksa pula bahwa alokasi yang diperoleh memenuhi batas kelayakan model.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Pemeriksaan turunan dan substitusi nilai kandidat mengonfirmasi bahwa nilai minimum fungsi adalah $f^*=17$.</p>
<h4>Tujuan</h4>
<p>Subbab ini melatih verifikasi solusi alokasi waktu belajar dengan parameter $(a,h,k)=(1,7,17)$ melalui uji turunan dan evaluasi fungsi.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=2x-14=0$ memberikan kandidat stasioner $x^*=7$.</li><li>Turunan kedua bernilai $f''(x)=2>0$, sehingga fungsi cembung dan titik stasioner merupakan minimum.</li><li>Substitusi $x^*=7$ ke fungsi menghasilkan $f^*=17$; hasil ini tercatat pada indeks 19.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{4C}\in\mathbb{R}$ merepresentasikan skala alokasi waktu belajar. Simbol $f^*_{4C}=17$ menyatakan nilai fungsi pada solusi optimal lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{4C}(x)=1x^2-14x+66$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu periksa kelengkungan melalui $f''(x)=2>0$. Terakhir, hitung $f_{4C}(x^*)$ untuk memperoleh nilai objektif. Jika model menetapkan batas alokasi, pastikan kandidat juga memenuhi batas tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{4C}(x)=1x^2-14x+66$, persamaan $f'(x)=2x-14=0$ memberi $x^*=7$. Karena $f''(7)=2>0$, titik tersebut adalah minimum global, dengan $f^*=17$.</li><li>Hitung $f_{4C}(8)$ dan bandingkan dengan minimum. Kunci: $f_{4C}(8)=18$, yakni 1 satuan lebih besar daripada $f^*=17$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada verifikasi hasil dalam Bab 4 tentang optimum dengan kendala kesamaan. Optimasi dengan variabel bilangan bulat dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 4 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan $f'(x)=0$ sebagai bukti akhir tanpa menguji $f''(x)=2$ dapat mengabaikan sifat titik stasioner. Periksa pula kelayakan kandidat terhadap batas alokasi waktu belajar apabila batas tersebut ditentukan.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menafsirkan nilai minimum model sebagai dasar penilaian efisiensi alokasi waktu belajar.</p>
<h4>Tujuan</h4>
<p>Menggunakan parameter $(a,h,k)=(2,8,20)$ untuk menentukan alokasi yang meminimumkan fungsi dan membaca dampaknya terhadap nilai objektif.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-32=0$ memberikan titik stasioner $x^*=8$.</li><li>Karena $f''(x)=4>0$, kurva cembung dan titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x=8$ menghasilkan $f^*=20$, yakni indeks minimum model.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{4D}\in\mathbb{R}$ merepresentasikan skala alokasi waktu belajar. Simbol $f^*_{4D}=20$ menyatakan nilai objektif minimum pada $x^*_{4D}=8$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{4D}(x)=2x^2-32x+148$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu periksa kelengkungan melalui $f''(x)=4>0$. Pastikan pula kandidat memenuhi batas kelayakan alokasi yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model alokasi waktu, $f'_{4D}(x)=4x-32=0$ memberi $x^*=8$. Nilai $f''(8)=4>0$ menegaskan minimum global pada domain real, dengan $f^*=20$.</li><li>Hitung $f_{4D}(9)$ dan bandingkan dengan minimum. Hasilnya $22$, atau 2 satuan di atas $f^*=20$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini membahas penafsiran hasil optimasi pada Bab 4, Optimum dengan kendala kesamaan. Kasus variabel bilangan bulat berada di luar cakupan dan dibahas dalam Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 4 menuju kajian kasus gudang Bab 18; Sumber: Hillier & Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja sudah membuktikan optimum. Kesimpulan minimum memerlukan pemeriksaan $f''=4$ serta verifikasi bahwa $x^*=8$ memenuhi batas alokasi waktu belajar.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Indeks 21 menguji penentuan titik kritis pada model kuadratik alokasi waktu belajar.</p>
<h4>Tujuan</h4>
<p>Menentukan lokasi dan sifat minimum fungsi alokasi waktu dengan parameter $(a,h,k)=(1,9,23)$ serta memeriksa nilainya pada titik uji.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=2x-18=0$ memberikan kandidat stasioner $x^*=9$.</li><li>Nilai turunan kedua, $f''(x)=2$, menunjukkan kelengkungan positif dan mengonfirmasi minimum.</li><li>Substitusi $x^*=9$ ke fungsi menghasilkan $f^*=23$, sesuai indeks 21.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{4E}\in\mathbb{R}$ mengukur skala waktu belajar. Simbol $f^*_{4E}=23$ menyatakan nilai fungsi minimum pada solusi $x^*=9$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{4E}(x)=1x^2-18x+104$. Cari titik stasioner dari syarat orde pertama $f'(x)=0$, lalu periksa syarat orde kedua $f''=2>0$. Karena koefisien kuadrat positif, titik tersebut merupakan minimum global pada $\mathbb{R}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Model alokasi waktu $f_{4E}(x)=1x^2-18x+104$ memiliki $f'(x)=2x-18$. Persamaan $f'(x)=0$ memberi $x^*=9$; pemeriksaan $f''(9)=2>0$ memastikan minimum global dengan nilai $f^*=23$.</li><li>Hitung $f_{4E}(10)$ dan bandingkan dengan nilai minimum. Hasilnya $f_{4E}(10)=24$, yakni satu satuan di atas $f^*=23$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Materi ini terbatas pada pemeriksaan titik kritis dalam Bab 4, yaitu optimum dengan kendala kesamaan. Pembatasan keputusan menjadi bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 4 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan sifat minimum hanya dari $f'(x)=0$. Periksa tanda turunan kedua dan pastikan titik $x^*=9$ memenuhi batas alokasi waktu yang berlaku.</p>
</details>

<details><summary><h3>F. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Menguji status kendala alokasi waktu belajar pada kandidat optimum \(x^*=10\), dengan nilai fungsi 26 (unit 22).</p>
<h4>Tujuan</h4>
<p>Menerapkan pemeriksaan kendala aktif pada model alokasi waktu belajar dengan parameter \((a,h,k)=(2,10,26)\), sekaligus menilai kelayakan kandidat minimizer.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=4x-40=0\) memberi titik stasioner \(x^*=10\).</li><li>Turunan kedua bernilai \(f''(x)=4>0\), sehingga fungsi cembung ketat dan titik stasioner merupakan minimum.</li><li>Substitusi \(x=10\) ke fungsi menghasilkan \(f^*=26\) (indeks 22); status kendala aktif tetap ditentukan dengan memeriksa kelayakan batas alokasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{4F}\in\mathbb{R}\) menyatakan skala waktu belajar. Simbol \(f^*_{4F}=26\) menandai nilai fungsi pada solusi optimal lokal maupun global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{4F}(x)=2x^2-40x+226\). Cari kandidat dari syarat orde pertama \(f'(x)=0\), lalu verifikasi minimum melalui \(f''(x)=4>0\). Terakhir, bandingkan kandidat dengan batas kelayakan alokasi waktu untuk menentukan apakah kendala aktif.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{4F}(x)=2x^2-40x+226\), diperoleh \(f'(x)=4x-40\), sehingga \(x^*=10\). Karena \(f''(10)=4>0\), kandidat itu adalah minimum global dengan \(f^*=26\), jika memenuhi batas alokasi.</li><li>Hitung \(f_{4F}(11)\) dan bandingkan dengan nilai minimum. Hasilnya \(28\), yakni 2 satuan lebih besar daripada \(f^*=26\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada verifikasi kendala aktif dalam Bab 4 tentang optimasi dengan kendala kesamaan. Formulasi bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 4 menuju kajian kasus gudang Bab 18; Sumber: Boyd &amp; Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan solusi, tanpa memeriksa kelengkungan \(f''=4\) dan kelayakan kandidat terhadap batas alokasi waktu belajar.</p>
</details>

</details>

<details><summary><h2>Bab 5: Optimum dengan kendala pertaksamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan syarat Karush-Kuhn-Tucker (KKT) sederhana dan kelonggaran komplementer.</p>

<details><summary><h3>A. Syarat Kuhn-Tucker sederhana</h3></summary>
<p><strong>Brief:</strong> Formulasi syarat Kuhn–Tucker sederhana untuk model batas suhu reaktor, kode 5A dengan parameter \(a=2\).</p>
<h4>Tujuan</h4>
<p>Menggunakan syarat Kuhn–Tucker pada persoalan batas suhu reaktor dengan parameter \((a,h,k)=(2,6,13)\), sambil membedakan titik stasioner dari solusi yang memenuhi kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=4x-24=0\) memberikan titik stasioner \(x^*=6\).</li><li>Nilai \(f''(x)=4>0\) menunjukkan fungsi kuadratik cembung dan titik tersebut merupakan minimum.</li><li>Substitusi \(x^*=6\) ke fungsi menghasilkan \(f^*=13\) (indeks 23); penerimaan sebagai solusi berkendala tetap mensyaratkan kelayakan terhadap batas suhu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{5A}\in\mathbb{R}\) menyatakan skala batas suhu reaktor. Notasi \(f^*_{5A}=13\) digunakan untuk nilai minimum fungsi; kendala pertaksamaan perlu diperiksa tersendiri untuk memastikan titik minimumnya layak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi tujuan ialah \(f_{5A}(x)=2x^2-24x+85\). Turunannya adalah \(f'(x)=4x-24\), sehingga syarat stasioner \(f'(x)=0\) memberi \(x=6\). Turunan keduanya \(f''(x)=4>0\) mengonfirmasi minimum global fungsi kuadratik. Dalam penerapan Kuhn–Tucker, periksa pula kelayakan titik terhadap pertaksamaan yang ditetapkan; bentuk kendala tidak dirinci di sini.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model 5A, \(f'_{5A}(x)=4x-24=0\) menghasilkan \(x^*=6\). Karena \(f''_{5A}(6)=4>0\), titik itu meminimumkan fungsi, dengan \(f_{5A}(6)=13\).</li><li>Hitung \(f_{5A}(7)\) dan bandingkan dengan nilai minimum. Hasilnya \(15\), yaitu 2 satuan lebih tinggi daripada \(f^*=13\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada syarat Kuhn–Tucker sederhana dalam Bab 5, yaitu optimasi dengan kendala pertaksamaan. Optimasi bilangan bulat ditempatkan pada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 5 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) saja cukup untuk menetapkan solusi berkendala. Selain menguji kelengkungan melalui \(f''=4\), pastikan titik kandidat memenuhi batas suhu yang berlaku.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menelaah turunan orde satu dan dua pada model batas suhu reaktor, dengan titik kandidat \(x^*=7\).</p>
<h4>Tujuan</h4>
<p>Menentukan titik optimum model batas suhu reaktor untuk parameter \((a,h,k)=(3,7,16)\), serta memeriksa kelayakannya dalam konteks kendala pertaksamaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari \(f'(x)=6x-42\), persamaan stasioner memberi kandidat \(x^*=7\).</li><li>Karena \(f''(x)=6>0\), fungsi cembung dan titik stasioner merupakan minimum.</li><li>Substitusi \(x=7\) memberikan \(f^*=16\), dengan indeks 24.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{5B}\in\mathbb{R}\) merepresentasikan skala batas suhu reaktor. Nilai minimum pada model ditulis \(f^*_{5B}=16\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya \(f_{5B}(x)=3x^2-42x+163\). Cari kandidat dengan syarat orde pertama \(f'(x)=0\), lalu verifikasi minimum melalui \(f''(x)=6>0\) dan uji kelayakan terhadap batas yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk meminimumkan \(f(x)=(x-4)^2\) dengan \(x\le2\), titik bebas \(x=4\) melanggar kendala. Batas aktif menghasilkan \(x^*=2\) dan \(f^*=4\); pengali KKT \(\mu=-f'(2)=4>0\).</li><li>Uji \(x=1\): apakah syarat KKT terpenuhi? Tidak. Kendala tidak aktif sehingga \(\mu=0\), tetapi \(f'(1)=-6\), maka syarat stasioner gagal.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada contoh dalam Bab 5 tentang optimasi dengan kendala pertaksamaan. Formulasi dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 5 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah membuktikan optimum tanpa memeriksa \(f''(x)=6\) dan kelayakan terhadap batas suhu reaktor.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Verifikasi kandidat optimum pada model kuadratik dan cocokkan nilai objektifnya; hasil minimum adalah \(f^*=19\).</p>
<h4>Tujuan</h4>
<p>Gunakan turunan dan pemeriksaan kelayakan untuk menilai solusi model batas suhu reaktor dengan parameter \((a,h,k)=(2,8,19)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=4x-32=0\) memberikan kandidat \(x^*=8\).</li><li>Nilai \(f''(x)=4>0\) menunjukkan fungsi cembung, sehingga kandidat merupakan minimum global pada domain yang relevan.</li><li>Substitusi \(x^*=8\) ke fungsi menghasilkan \(f^*=19\) (indeks 25); kelayakan terhadap batas suhu tetap harus diperiksa.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{5C}\in\mathbb{R}\) merepresentasikan skala batas suhu reaktor. Notasi \(f^*_{5C}=19\) menyatakan nilai optimal model.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk \(f_{5C}(x)=2x^2-32x+147\), cari kandidat dari syarat orde pertama \(f'(x)=0\), lalu uji kelengkungan melalui \(f''(x)=4>0\). Evaluasi fungsi pada kandidat dan pastikan nilainya memenuhi batas model.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Model batas suhu reaktor \(f_{5C}(x)=2x^2-32x+147\) memiliki \(f'(x)=4x-32\), sehingga kandidatnya \(x^*=8\). Karena \(f''(8)=4>0\), titik tersebut adalah minimum global dengan \(f^*=19\).</li><li>Hitung \(f_{5C}(9)\), kemudian bandingkan dengan minimum. Hasilnya \(21\), yaitu 2 satuan di atas \(f^*=19\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas verifikasi hasil dalam Bab 5, khususnya optimum dengan kendala pertaksamaan. Optimasi bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 5 menuju kajian kasus gudang Bab 18; Sumber: Hillier & Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan solusi. Periksa kelengkungan melalui \(f''=4\) dan pastikan kandidat memenuhi batas suhu reaktor.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menafsirkan titik minimum fungsi sebagai dasar menilai efisiensi pada skala batas suhu reaktor.</p>
<h4>Tujuan</h4>
<p>Menentukan kandidat optimum model batas suhu reaktor dengan parameter $(a,h,k)=(3,9,22)$, lalu menilai nilai fungsi dan kelayakannya terhadap batas yang berlaku.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan stasioner $f'(x)=6x-54=0$ memberikan kandidat $x^*=9$.</li><li>Nilai $f''(x)=6>0$ menunjukkan fungsi cembung, sehingga titik stasioner merupakan minimum.</li><li>Substitusi $x^*=9$ ke fungsi menghasilkan $f^*=22$ (indeks 26); penerimaan sebagai solusi terkendala tetap bergantung pada kelayakan batas suhu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{5D}\in\mathbb{R}$ menyatakan skala batas suhu reaktor. Simbol $f^*_{5D}=22$ menandai nilai fungsi minimum pada $x^*_{5D}=9$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{5D}(x)=3x^2-54x+265$. Cari kandidat melalui syarat orde pertama $f'(x)=0$, periksa kelengkungan dengan $f''(x)=6>0$, lalu evaluasi fungsi pada kandidat dan pastikan nilainya memenuhi batas suhu yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{5D}(x)=3x^2-54x+265$, diperoleh $f'(x)=6x-54=0$ sehingga $x^*=9$. Karena $f''(9)=6>0$, titik itu merupakan minimum global dengan $f^*=22$.</li><li>Hitung $f_{5D}(10)$ dan bandingkan dengan minimum. Hasilnya $25$, yakni 3 satuan di atas $f^*=22$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini menyoroti penarikan kesimpulan pada Bab 5 tentang optimum dengan kendala pertaksamaan. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 5 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan solusi terkendala. Periksa pula sifat minimum melalui $f''(x)=6$ dan uji apakah kandidat memenuhi batas suhu reaktor.</p>
</details>

<details><summary><h3>E. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Subbab 5.E menggunakan model batas suhu reaktor untuk mengidentifikasi titik stasioner dan menilai apakah batas pertaksamaan aktif (indeks 27).</p>
<h4>Tujuan</h4>
<p>Menentukan kandidat optimum model dengan parameter $(a,h,k)=(2,10,25)$ serta membedakan pengujian titik stasioner dari pemeriksaan keaktifan kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-40=0$ memberikan kandidat $x^*=10$.</li><li>Karena $f''(x)=4>0$, fungsi cembung ketat dan kandidat tersebut merupakan minimum global pada $\mathbb{R}$.</li><li>Substitusi menghasilkan $f(10)=25$. Status kendala aktif memerlukan pertaksamaan batas suhu yang eksplisit; batas itu tidak tercantum dalam data model.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{5E}\in\mathbb{R}$ mewakili skala batas suhu reaktor. Nilai minimum fungsi dinyatakan dengan $f^*_{5E}=25$; notasi ini tidak dengan sendirinya menetapkan apakah suatu kendala aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{5E}(x)=2x^2-40x+225$. Cari titik stasioner dari syarat orde pertama $f'(x)=0$, lalu periksa kelengkungan melalui $f''(x)=4>0$. Untuk menetapkan keaktifan, bandingkan nilai kandidat dengan pertaksamaan suhu yang berlaku; tanpa rumusan batas tersebut, status aktif tidak dapat diputuskan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{5E}(x)=2x^2-40x+225$, diperoleh $f'(x)=4x-40=0$, sehingga $x^*=10$. Nilai $f''(10)=4>0$ mengonfirmasi minimum global, dengan $f^*=25$. Keaktifan kendala tetap memerlukan batas pertaksamaan yang dinyatakan secara terpisah.</li><li>Hitung $f_{5E}(11)$ dan bandingkan dengan minimum. Hasilnya $27$, atau 2 satuan lebih tinggi daripada $f^*=25$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan kandidat optimum dan hubungan hasilnya dengan kendala pertaksamaan di Bab 5. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 5 menuju kajian kasus gudang Bab 18; Sumber: Boyd &amp; Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah membuktikan keaktifan kendala, atau mengabaikan uji kelengkungan. Titik stasioner dan status batas pertaksamaan memerlukan pemeriksaan yang berbeda; untuk kasus ini, syarat batas belum diberikan.</p>
</details>

</details>

<details><summary><h2>Bab 6: Pemrograman kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan masalah dengan tujuan kuadratik dan seluruh kendala tetap linear.</p>

<details><summary><h3>A. Tujuan berbentuk kuadrat</h3></summary>
<p><strong>Brief:</strong> Perumusan fungsi tujuan kuadratik untuk portofolio dua aset dalam model 6A dengan koefisien utama 3.</p>
<h4>Tujuan</h4>
<p>Menentukan titik minimum fungsi kuadratik portofolio dua aset dan menafsirkan nilainya dengan parameter \((a,h,k)=(3,2,15)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=6x-12=0\) memberikan titik stasioner \(x^*=2\).</li><li>Karena \(f''(x)=6>0\), fungsi cekung ke atas dan titik stasioner tersebut merupakan minimum global pada domain riil.</li><li>Substitusi \(x^*=2\) ke fungsi menghasilkan \(f^*=15\) (indeks 28); kelayakan portofolio tetap bergantung pada batas model.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{6A}\in\mathbb{R}\) menyatakan skala portofolio dua aset. Simbol \(f^*_{6A}=15\) menandai nilai minimum fungsi pada titik optimal \(x^*=2\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi tujuan dinyatakan sebagai \(f_{6A}(x)=3x^2-12x+27\). Cari kandidat dengan syarat orde pertama \(f'(x)=0\), lalu periksa kelengkungan melalui syarat orde kedua \(f''(x)=6>0\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{6A}(x)=3x^2-12x+27\), diperoleh \(f'(x)=6x-12=0\), sehingga \(x^*=2\). Nilai \(f''(2)=6>0\) menegaskan minimum global \(f^*=15\).</li><li>Hitung \(f_{6A}(3)\), kemudian bandingkan dengan minimum. Hasilnya \(18\), yakni 3 satuan lebih tinggi daripada \(f^*=15\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini membatasi pembahasan pada fungsi tujuan kuadratik dalam Bab 6, Pemrograman kuadratik. Formulasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 6 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan \(f'(x)=0\) sebagai kesimpulan tanpa memeriksa \(f''=6\) dapat mengaburkan jenis titik stasioner. Selain itu, titik minimum aljabar belum tentu memenuhi batas kelayakan portofolio dua aset.</p>
</details>

<details><summary><h3>B. Kendala linear</h3></summary>
<p><strong>Brief:</strong> Penentuan titik minimum fungsi kuadratik portofolio dua aset melalui turunan pertama dan kedua pada \(x^*=3\).</p>
<h4>Tujuan</h4>
<p>Mengolah model berkendala linear dengan parameter \((a,h,k)=(4,3,18)\), lalu memeriksa optimalitas kandidat terhadap fungsi dan kelayakan portofolio.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=8x-24=0\) memberikan kandidat \(x^*=3\).</li><li>Nilai \(f''(x)=8>0\) menunjukkan fungsi cekung ke atas dan kandidat tersebut merupakan minimum.</li><li>Substitusi \(x=3\) menghasilkan \(f^*=18\), dengan indeks 29.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel riil \(x_{6B}\) menyatakan skala portofolio dua aset. Simbol \(f^*_{6B}=18\) menandai nilai fungsi pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya \(f_{6B}(x)=4x^2-24x+54\). Cari titik stasioner dengan \(f'(x)=0\), lalu uji \(f''(x)=8>0\). Terakhir, evaluasi fungsi pada kandidat dan pastikan titik itu memenuhi kendala linear.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{6B}(x)=4x^2-24x+54\), persamaan \(8x-24=0\) memberi \(x^*=3\). Karena \(f''(3)=8>0\), titik ini merupakan minimum global fungsi, dengan \(f^*=18\).</li><li>Hitung nilai fungsi saat \(x=4\) dan bandingkan dengan minimum. Hasilnya \(f_{6B}(4)=22\), yakni 4 satuan di atas \(f^*=18\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kendala linear dalam pemrograman kuadratik Bab 6. Formulasi dengan variabel bilangan bulat tersedia di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 6 menuju kajian kasus gudang Bab 18; Sumber: Hillier &amp; Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan solusi tanpa memeriksa kelengkungan dan kelayakan kandidat terhadap batas portofolio dua aset.</p>
</details>

<details><summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Verifikasi titik stasioner pada kasus portofolio dua aset dan konfirmasi bahwa nilai minimumnya 21.</p>
<h4>Tujuan</h4>
<p>Menelaah penyelesaian kuadratik untuk parameter portofolio \((a,h,k)=(3,4,21)\), termasuk pemeriksaan titik optimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari \(f'(x)=6x-24=0\) diperoleh kandidat stasioner \(x^*=4\).</li><li>Nilai \(f''(x)=6>0\) menunjukkan fungsi cembung, sehingga titik tersebut merupakan minimum.</li><li>Evaluasi fungsi pada \(x^*=4\) memberikan \(f^*=21\) (indeks 30).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{6C}\in\mathbb{R}\) mewakili skala portofolio dua aset. Notasi \(f^*_{6C}=21\) menyatakan nilai minimum lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{6C}(x)=3x^2-24x+69\). Tentukan titik stasioner dengan \(f'(x)=0\), lalu verifikasi sifat minimum melalui \(f''(x)=6>0\) dan hitung \(f_{6C}(4)\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(\min Q(x,y)=x^2+2y^2-6x-8y\) dengan kendala \(x+y=4\), substitusi \(y=4-x\) menghasilkan \(g(x)=3x^2-14x\). Solusinya \(x^*=7/3\), \(y^*=5/3\), dan \(Q^*=-49/3\approx-16{,}33\).</li><li>Uji titik bulat layak \((2,2)\). Hasilnya \(Q(2,2)=4+8-12-16=-16\), sedikit lebih besar daripada nilai minimum \(-16{,}33\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kasus pemrograman kuadratik di Bab 6. Model dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 6 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan optimum hanya dari \(f'(x)=0\) tanpa memeriksa \(f''(x)=6\), atau mengabaikan kelayakan batas pada model portofolio dua aset.</p>
</details>

<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menafsirkan pemeriksaan nilai optimum sebagai tolok ukur efisiensi portofolio dua aset.</p>
<h4>Tujuan</h4>
<p>Menilai kandidat optimum dan nilai objektif portofolio dua aset dengan parameter $(a,h,k)=(4,5,24)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian persamaan stasioner $8x-40=0$ memberikan $x^*=5$.</li><li>Karena turunan kedua bernilai konstan $8>0$, fungsi bersifat cembung dan kandidat tersebut merupakan minimum global.</li><li>Substitusi $x^*=5$ ke fungsi menghasilkan $f^*=24$ (indeks 31).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala portofolio dinyatakan oleh peubah kontinu $x_{6D}\in\mathbb{R}$. Simbol $f^*_{6D}=24$ menunjukkan nilai minimum objektif untuk model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{6D}(x)=4x^2-40x+124$. Cari titik stasioner dengan syarat orde pertama $f'(x)=0$, lalu periksa kelengkungan melalui $f''(x)=8>0$. Evaluasi fungsi pada kandidat untuk memperoleh nilai minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{6D}(x)=4x^2-40x+124$, turunan $f'(x)=8x-40$ menghasilkan $x^*=5$. Nilai $f''(5)=8>0$ menegaskan minimum global, dengan $f^*=24$.</li><li>Hitung $f_{6D}(6)$ dan bandingkan dengan minimum. Hasilnya $28$, atau $4$ satuan lebih tinggi daripada $f^*=24$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada verifikasi hasil pemrograman kuadratik di Bab 6. Model dengan variabel bilangan bulat ditempatkan pada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 6 menuju kajian kasus gudang Bab 18; Sumber: Boyd & Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan optimum dapat menghasilkan kesimpulan keliru. Periksa tanda turunan kedua serta kelayakan kandidat terhadap batas portofolio dua aset.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum hasil identifikasi titik kritis pada contoh portofolio dua aset (indeks 32).</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyajikan solusi optimasi portofolio dua aset dengan parameter $(a,h,k)=(3,6,27)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=6x-36=0$ memberi titik stasioner $x^*=6$.</li><li>Nilai turunan kedua yang konstan, $f''(x)=6>0$, menunjukkan fungsi cembung dan titik tersebut merupakan minimum.</li><li>Substitusi $x^*$ ke fungsi objektif menghasilkan $f^*=27$ (indeks 32).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{6E}\in\mathbb{R}$ menyatakan skala portofolio dua aset. Simbol $f^*_{6E}=27$ menandai nilai minimum fungsi objektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{6E}(x)=3x^2-36x+135$. Tentukan kandidat dengan syarat orde pertama $f'(x)=0$, lalu periksa kelengkungan melalui $f''(x)=6>0$. Evaluasi fungsi pada kandidat untuk memperoleh nilai minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model portofolio $f_{6E}(x)=3x^2-36x+135$, persamaan $6x-36=0$ memberi $x^*=6$. Karena $f''(6)=6>0$, nilai minimum globalnya ialah $f^*=f_{6E}(6)=27$.</li><li>Hitung $f_{6E}(7)$ dan bandingkan hasilnya dengan minimum. Kunci: $f_{6E}(7)=30$, yakni 3 satuan lebih tinggi daripada $27$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pencatatan hasil dalam Bab 6, Pemrograman kuadratik. Optimasi dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 6 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap syarat $f'(x)=0$ sudah cukup tanpa memeriksa kelengkungan atau memastikan kandidat memenuhi batas kelayakan portofolio dua aset.</p>
</details>

</details>

<details><summary><h2>Bab 7: Penyelesaian kuadratik sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan substitusi kendala untuk mereduksi masalah kuadratik dua peubah menjadi satu peubah.</p>

<details><summary><h3>A. Substitusi kendala</h3></summary>
<p><strong>Brief:</strong> Perumusan substitusi kendala untuk model ruang simpan farmasi, kode 7A dengan koefisien kuadrat \(a=1\).</p>
<h4>Tujuan</h4>
<p>Menentukan titik minimum fungsi kuadrat ruang simpan farmasi dengan parameter \((a,h,k)=(1,3,17)\), serta menilai pengaruh batas kelayakan pada hasilnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=2x-6=0\) memberi kandidat \(x^*=3\).</li><li>Nilai \(f''(x)=2>0\) menunjukkan fungsi cembung, sehingga kandidat tersebut merupakan minimum.</li><li>Substitusi \(x=3\) ke fungsi menghasilkan \(f^*=17\) (indeks 33).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Besaran \(x_{7A}\in\mathbb{R}\) menyatakan skala ruang simpan farmasi. Nilai minimum fungsi diberi notasi \(f^*_{7A}=17\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{7A}(x)=1x^2-6x+26\). Cari titik stasioner dengan menyelesaikan \(f'(x)=0\), lalu verifikasi \(f''(x)=2>0\). Setelah itu, substitusikan kandidat ke fungsi dan periksa apakah nilainya memenuhi batas ruang simpan yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model 7A, \(f'(x)=2x-6=0\) menghasilkan \(x^*=3\). Karena \(f''(3)=2>0\), titik itu merupakan minimum global dengan nilai \(f^*=17\).</li><li>Hitung \(f_{7A}(4)\), kemudian bandingkan hasilnya dengan minimum. Kunci: \(f_{7A}(4)=18\), yaitu 1 satuan lebih tinggi daripada \(f^*=17\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada substitusi kendala dalam penyelesaian kuadratik sederhana di Bab 7. Optimasi dengan variabel bilangan bulat dibahas dalam Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 7 menuju kajian kasus gudang Bab 18; Sumber: Hillier &amp; Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan solusi tanpa menguji kelengkungan atau memeriksa apakah \(x=3\) memenuhi batas kelayakan ruang simpan.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menentukan titik stasioner dan memeriksa turunan kedua pada kasus ruang simpan farmasi dengan kandidat optimum \(x^*=4\).</p>
<h4>Tujuan</h4>
<p>Menganalisis fungsi kuadratik ruang simpan farmasi dengan parameter \((a,h,k)=(2,4,20)\), termasuk verifikasi titik minimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Turunan \(f'(x)=4x-16\) bernilai nol pada \(x^*=4\).</li><li>Turunan kedua konstan, \(f''(x)=4>0\), sehingga fungsi cembung dan titik stasioner merupakan minimum.</li><li>Substitusi \(x^*=4\) memberi \(f^*=20\) (indeks 34).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{7B}\in\mathbb{R}\) merepresentasikan skala ruang simpan farmasi. Nilai minimum dinotasikan \(f^*_{7B}=20\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{7B}(x)=2x^2-16x+52\). Cari titik stasioner dengan \(f'(x)=0\), lalu verifikasi minimum melalui \(f''(x)=4>0\). Pastikan kandidat juga memenuhi batas kelayakan ruang simpan apabila batas tersebut ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{7B}(x)=2x^2-16x+52\), persamaan \(f'(x)=4x-16=0\) memberikan \(x^*=4\). Karena \(f''(4)=4>0\), titik itu adalah minimum global dengan nilai \(f^*=20\).</li><li>Hitung \(f_{7B}(5)\) dan bandingkan dengan minimum. Hasilnya \(22\), atau 2 satuan lebih besar daripada \(f^*=20\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada optimasi kuadratik sederhana dalam Bab 7. Formulasi dengan variabel bilangan bulat tersedia di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 7 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) saja cukup untuk menetapkan minimum; pemeriksaan tanda turunan kedua dan kelayakan terhadap batas ruang simpan tetap diperlukan.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Verifikasi titik stasioner dan nilai objektif memastikan bahwa minimum fungsi adalah $f^*=23$.</p>
<h4>Tujuan</h4>
<p>Gunakan turunan dan pemeriksaan kelayakan untuk menilai solusi model ruang simpan farmasi dengan parameter $(a,h,k)=(1,5,23)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=2x-10=0$ memberikan kandidat stasioner $x^*=5$.</li><li>Karena $f''(x)=2>0$, fungsi cembung ketat dan titik stasioner tersebut merupakan minimum global pada domain $\mathbb{R}$.</li><li>Substitusi $x^*=5$ ke fungsi menghasilkan $f^*=23$ (indeks 35).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala ruang simpan farmasi dinyatakan oleh peubah kontinu $x_{7C}\in\mathbb{R}$. Simbol $f^*_{7C}=23$ menandai nilai minimum optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi objektifnya ialah $f_{7C}(x)=1x^2-10x+48$. Cari titik stasioner dengan syarat orde pertama $f'(x)=0$, lalu uji kelengkungan melalui syarat orde kedua $f''(x)=2>0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk ruang simpan farmasi, $f_{7C}(x)=1x^2-10x+48$ memiliki turunan $f'(x)=2x-10$. Persamaan $f'(x)=0$ memberi $x^*=5$; hasil $f''(5)=2>0$ mengonfirmasi minimum global dengan nilai $f^*=23$.</li><li>Hitung $f_{7C}(6)$ dan bandingkan dengan minimum. Kunci: $f_{7C}(6)=24$, yakni 1 satuan di atas $f^*=23$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada verifikasi solusi kuadratik sederhana di Bab 7. Formulasi dengan variabel bilangan bulat berada di luar cakupan dan dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 7 menuju kajian kasus gudang Bab 18; Sumber: Boyd & Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan minimum mengabaikan uji kelengkungan. Pastikan pula kandidat memenuhi batas fisik ruang simpan jika model memberlakukannya.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menafsirkan hasil optimasi kuadratik sebagai ukuran efisiensi ruang simpan farmasi.</p>
<h4>Tujuan</h4>
<p>Menentukan skala ruang simpan yang meminimalkan fungsi kuadratik dengan parameter $(a,h,k)=(2,6,26)$ serta menafsirkan nilai minimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan stasioner $f'(x)=4x-24=0$ memberikan titik kandidat $x^*=6$.</li><li>Turunan kedua bernilai konstan, $f''(x)=4>0$, sehingga fungsi cembung dan titik tersebut merupakan minimum global.</li><li>Substitusi $x^*=6$ ke fungsi menghasilkan $f^*=26$; indeks nilai minimum adalah 36.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{7D}\in\mathbb{R}$ merepresentasikan skala ruang simpan farmasi. Simbol $f^*_{7D}=26$ menyatakan nilai minimum fungsi pada skala optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{7D}(x)=2x^2-24x+98$. Cari titik stasioner dengan syarat orde pertama $f'(x)=0$, lalu verifikasi minimum melalui syarat orde kedua $f''(x)=4>0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model ruang simpan farmasi tersebut, $f'(x)=4x-24=0$ memberi $x^*=6$. Karena $f''(6)=4>0$, titik ini adalah minimum global, dengan $f^*=26$.</li><li>Hitung $f_{7D}(7)$ dan bandingkan dengan nilai minimum. Hasilnya $28$, yakni 2 satuan lebih tinggi daripada $f^*=26$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada penyelesaian kuadratik sederhana di Bab 7. Kendala yang mengharuskan variabel bernilai bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 7 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan solusi hanya dari $f'(x)=0$ mengabaikan verifikasi kelengkungan. Periksa pula apakah titik $x^*=6$ memenuhi batas fisik ruang simpan; tanpa kelayakan tersebut, minimum tak terkendala belum tentu dapat diterapkan.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Latihan diagnosis titik kritis pada model ruang simpan farmasi (indeks 37).</p>
<h4>Tujuan</h4>
<p>Menguasai pemeriksaan titik kritis fungsi kuadratik ruang simpan farmasi dengan parameter $(a,h,k)=(1,7,29)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=2x-14=0$ memberikan satu kandidat, yakni $x^*=7$.</li><li>Nilai $f''(x)=2>0$ menunjukkan kurva cembung; kandidat tersebut merupakan minimum.</li><li>Substitusi $x^*=7$ ke fungsi menghasilkan $f^*=29$, sesuai indeks 37.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel real $x_{7E}\in\mathbb{R}$ merepresentasikan skala ruang simpan farmasi. Simbol $f^*_{7E}=29$ menyatakan nilai minimum fungsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{7E}(x)=x^2-14x+78$. Tentukan kandidat melalui syarat orde pertama $f'(x)=0$, lalu periksa sifatnya dengan turunan kedua $f''(x)=2>0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model ruang simpan $f_{7E}(x)=x^2-14x+78$, persamaan $f'(x)=2x-14=0$ menetapkan $x^*=7$. Karena $f''(7)=2>0$, titik itu adalah minimum global dengan nilai $f^*=29$.</li><li>Hitung $f_{7E}(8)$ dan bandingkan dengan nilai minimum. Kunci: $f_{7E}(8)=30$, atau 1 satuan lebih besar daripada $29$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan titik kritis melalui penyelesaian kuadratik sederhana dalam Bab 7. Model dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 7 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan sifat titik hanya dari $f'(x)=0$. Periksa tanda turunan kedua dan pastikan kandidat memenuhi domain yang ditetapkan.</p>
</details>

<details><summary><h3>F. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Menilai keaktifan kendala kapasitas ruang simpan farmasi pada kandidat solusi \(x^*=8\), dengan nilai fungsi minimum \(32\) (unit 38).</p>
<h4>Tujuan</h4>
<p>Menentukan titik minimum fungsi kuadratik untuk parameter \((a,h,k)=(2,8,32)\), lalu memeriksa apakah titik tersebut memenuhi batas ruang simpan yang berlaku.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari turunan \(f'(x)=4x-32\), titik stasioner diperoleh pada \(x^*=8\).</li><li>Karena \(f''(x)=4>0\), fungsi cembung dan titik stasioner merupakan minimum global.</li><li>Substitusi \(x=8\) memberi \(f^*=32\); status kendala aktif ditentukan dengan membandingkan \(x^*\) terhadap batas kapasitas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{7F}\in\mathbb{R}\) menyatakan skala ruang simpan farmasi. Notasi \(f^*_{7F}=32\) menunjukkan nilai fungsi minimum pada \(x^*=8\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{7F}(x)=2x^2-32x+160\). Cari titik stasioner dengan menyelesaikan \(f'(x)=4x-32=0\), lalu verifikasi minimum melalui \(f''(x)=4>0\). Terakhir, uji kelayakan \(x^*=8\) terhadap batas ruang simpan; kendala aktif hanya jika batas tersebut terpenuhi sebagai persamaan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi ruang simpan \(f_{7F}(x)=2x^2-32x+160\), persamaan \(4x-32=0\) menghasilkan \(x^*=8\). Nilai \(f''(8)=4>0\) menegaskan minimum global, dengan \(f^*=32\).</li><li>Hitung \(f_{7F}(9)\), kemudian bandingkan dengan minimum. Hasilnya \(34\), atau \(2\) satuan lebih tinggi daripada \(f^*=32\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada optimasi kuadratik sederhana dalam Bab 7 dan pemeriksaan kelayakan terhadap batas kapasitas. Formulasi variabel bilangan bulat dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 7 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah membuktikan kendala aktif. Turunan nol hanya mengidentifikasi titik stasioner; uji kelengkungan memastikan jenis titik, sedangkan keaktifan memerlukan pemeriksaan batas kapasitas yang dinyatakan dalam model.</p>
</details>

</details>

<details><summary><h2>Bab 8: Fungsi cekung dan cembung</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan sifat cembung-cekung fungsi dengan jaminan optimum global tunggal.</p>

<details><summary><h3>A. Ciri hasil optimum</h3></summary>
<p><strong>Brief:</strong> Merumuskan kriteria optimum bagi model profil kecepatan pompa 8A dengan parameter \(a=2\).</p>
<h4>Tujuan</h4>
<p>Menganalisis titik stasioner dan menetapkan sifat optimumnya untuk profil kecepatan pompa dengan parameter \((a,h,k)=(2,4,19)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=4x-16=0\) memberikan kandidat optimum \(x^*=4\).</li><li>Karena \(f''(x)=4>0\), fungsi cembung dan kandidat tersebut merupakan titik minimum.</li><li>Substitusi \(x^*=4\) ke fungsi menghasilkan \(f^*=19\) (indeks 39).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{8A}\in\mathbb{R}\) mengukur skala profil kecepatan pompa. Nilai optimum, yang pada model ini merupakan minimum lokal sekaligus global, ditulis \(f^*_{8A}=19\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{8A}(x)=2x^2-16x+51\). Cari kandidat dengan syarat orde pertama \(f'(x)=0\), lalu verifikasi minimum melalui syarat orde kedua \(f''(x)=4>0\). Terakhir, hitung nilai fungsi pada kandidat tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{8A}(x)=2x^2-16x+51\), diperoleh \(f'(x)=4x-16=0\), sehingga \(x^*=4\). Nilai \(f''(4)=4>0\) menegaskan minimum global dengan \(f^*=19\).</li><li>Hitung \(f_{8A}(5)\) dan bandingkan dengan nilai optimum. Hasilnya \(21\), yakni 2 satuan di atas \(f^*=19\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada kriteria optimum fungsi cekung dan cembung di Bab 8. Optimasi dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 8 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan optimum hanya dari \(f'(x)=0\) mengabaikan pemeriksaan kelengkungan melalui \(f''(x)=4\) serta kelayakan titik terhadap batas profil kecepatan pompa.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Penentuan turunan pertama dan kedua pada model profil kecepatan pompa, dengan kandidat optimum di \(x^*=5\).</p>
<h4>Tujuan</h4>
<p>Menganalisis titik minimum model kuadratik berparameter \((a,h,k)=(3,5,22)\) melalui syarat turunan dan pemeriksaan kelayakan.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=6x-30\) bernilai nol saat \(x=5\), sehingga titik itu menjadi kandidat ekstrem.</li><li>Turunan kedua \(f''(x)=6>0\) menunjukkan fungsi cembung dan mengonfirmasi minimum.</li><li>Substitusi \(x=5\) ke fungsi memberikan \(f^*=22\), dengan indeks 40.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{8B}\in\mathbb{R}\) merepresentasikan skala profil kecepatan pompa. Notasi \(f^*_{8B}=22\) menyatakan nilai fungsi pada optimum lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{8B}(x)=3x^2-30x+97\). Cari titik stasioner dengan menyelesaikan \(f'(x)=6x-30=0\), lalu verifikasi \(f''(x)=6>0\). Periksa pula apakah kandidat memenuhi batas domain profil yang digunakan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model pompa tersebut, persamaan \(6x-30=0\) memberi \(x^*=5\). Karena \(f''(5)=6>0\), titik ini adalah minimum global; nilainya \(f_{8B}(5)=22\).</li><li>Hitung \(f_{8B}(6)\) dan bandingkan dengan minimum. Hasilnya \(25\), atau 3 satuan lebih tinggi daripada \(f^*=22\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada contoh fungsi cekung dan cembung di Bab 8. Optimasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 8 menuju kajian kasus gudang Bab 18; Sumber: Boyd & Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan minimum dapat menghasilkan kesimpulan keliru. Pastikan tanda turunan kedua dan kelayakan titik terhadap batas profil kecepatan pompa.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Verifikasi titik stasioner pada model profil kecepatan pompa dan konfirmasi bahwa nilai minimumnya adalah $f^*=25$.</p>
<h4>Tujuan</h4>
<p>Menilai kandidat optimum untuk parameter $(a,h,k)=(2,6,25)$ dengan memeriksa turunan, kelengkungan, dan nilai fungsi.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-24=0$ memberikan kandidat stasioner $x^*=6$.</li><li>Karena $f''(x)=4>0$, fungsi cembung ketat; titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x=6$ ke fungsi menghasilkan $f(6)=25$, nilai minimum global yang dicatat pada indeks 41.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{8C}\in\mathbb{R}$ menyatakan skala profil kecepatan pompa. Nilai optimum ditulis $f^*_{8C}=25$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{8C}(x)=2x^2-24x+97$. Cari titik stasioner dengan syarat orde pertama $f'(x)=0$, lalu uji orde kedua melalui $f''(x)=4>0$. Terakhir, hitung nilai fungsi pada kandidat dan pastikan titik itu memenuhi batas kelayakan profil yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model pompa tersebut, $f'(x)=4x-24=0$ memberi $x^*=6$. Nilai $f''(6)=4>0$ menegaskan minimum global, dengan $f(6)=25$.</li><li>Hitung $f_{8C}(7)$ dan bandingkan dengan nilai minimum. Kunci: $f_{8C}(7)=27$, yakni 2 satuan lebih tinggi daripada $f^*=25$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada verifikasi optimum kontinu dalam Bab 8 tentang fungsi cekung dan cembung. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 8 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup tanpa menguji kelengkungan atau memeriksa kelayakan titik terhadap batas profil kecepatan pompa.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menafsirkan nilai minimum fungsi sebagai ukuran efisiensi profil kecepatan pompa.</p>
<h4>Tujuan</h4>
<p>Menentukan skala kecepatan yang meminimalkan model kuadratik pompa dengan parameter $(a,h,k)=(3,7,28)$ serta menjelaskan arti nilai minimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=6x-42=0$ memberikan titik stasioner $x^*=7$.</li><li>Karena $f''(x)=6>0$, grafik cembung dan titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x^*=7$ ke fungsi menghasilkan $f^*=28$; indeks yang terkait adalah 42.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{8D}\in\mathbb{R}$ merepresentasikan skala profil kecepatan pompa. Simbol $f^*_{8D}=28$ menyatakan nilai minimum fungsi pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{8D}(x)=3x^2-42x+175$. Cari kandidat dengan syarat stasioner $f'(x)=0$, lalu verifikasi jenis titik melalui $f''(x)=6>0$. Periksa pula apakah kandidat memenuhi batas operasional profil kecepatan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{8D}(x)=3x^2-42x+175$, persamaan $6x-42=0$ memberi $x^*=7$. Nilai $f''(7)=6>0$ mengonfirmasi minimum global, dengan $f^*=28$.</li><li>Hitung $f_{8D}(8)$ dan bandingkan dengan minimum. Hasilnya $31$, yaitu 3 satuan lebih tinggi daripada $f^*=28$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada penarikan kesimpulan melalui sifat cekung dan cembung dalam Bab 8. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 8 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan minimum tanpa memeriksa $f''(x)$, atau menerima $x^*=7$ tanpa memastikan skala tersebut berada dalam batas kecepatan pompa yang diizinkan.</p>
</details>

<details><summary><h3>E. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Kasus profil kecepatan pompa (indeks 43) digunakan untuk menguji titik stasioner sekaligus memeriksa apakah batas profil membatasi solusi.</p>
<h4>Tujuan</h4>
<p>Menentukan minimum fungsi profil dengan parameter $(a,h,k)=(2,8,31)$, lalu memastikan kandidatnya memenuhi kendala yang berlaku.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=4x-32=0$ diperoleh kandidat stasioner $x^*=8$.</li><li>Nilai $f''(x)=4>0$ menunjukkan fungsi cembung, sehingga titik stasioner merupakan minimum.</li><li>Substitusi $x^*=8$ memberi $f^*=31$; kelayakan kandidat tetap harus dicocokkan dengan batas profil.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{8E}\in\mathbb{R}$ merepresentasikan skala profil kecepatan pompa. Simbol $f^*_{8E}=31$ menyatakan nilai minimum fungsi untuk kasus ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{8E}(x)=2x^2-32x+159$. Cari kandidat dengan menyelesaikan $f'(x)=0$, verifikasi sifat minimum melalui $f''(x)=4>0$, kemudian periksa apakah $x^*=8$ berada dalam batas profil yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{8E}(x)=2x^2-32x+159$, persamaan $4x-32=0$ menghasilkan $x^*=8$. Karena $f''(8)=4>0$, titik tersebut merupakan minimum global dengan $f^*=31$.</li><li>Hitung $f_{8E}(9)$ dan bandingkan dengan nilai minimum. Kunci: $f_{8E}(9)=33$, yaitu $2$ satuan di atas $31$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan kendala aktif dalam konteks fungsi cekung dan cembung di Bab 8. Optimasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 8 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Kesimpulan tidak cukup didasarkan pada $f'(x)=0$: tanpa uji $f''(x)$, sifat titik belum terverifikasi, sedangkan tanpa pemeriksaan batas, kelayakan profil pada $x^*=8$ belum dipastikan.</p>
</details>

</details>

<details><summary><h2>Bab 9: Optimum lokal dan global</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan titik stasioner lokal dengan ekstrem global pada domain terbatas.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Formulasi kasus lintasan bukit kubik 9A dengan parameter \(a=3\).</p>
<h4>Tujuan</h4>
<p>Menentukan titik minimum dan nilai fungsi untuk parameter \((a,h,k)=(3,5,21)\), serta membandingkan nilai fungsi pada titik lain.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=6x-30=0\) memberi kandidat minimum \(x^*=5\).</li><li>Karena \(f''(x)=6>0\), fungsi cembung dan titik stasioner tersebut merupakan minimum.</li><li>Substitusi \(x^*=5\) ke fungsi menghasilkan \(f^*=21\), dengan indeks 44.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah kontinu \(x_{9A}\in\mathbb{R}\) menyatakan skala lintasan. Simbol \(f^*_{9A}=21\) menandai nilai optimum lokal sekaligus global pada model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{9A}(x)=3x^2-30x+96\). Cari titik stasioner dengan syarat orde pertama \(f'(x)=0\), lalu periksa kelengkungan melalui \(f''(x)=6>0\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{9A}(x)=3x^2-30x+96\), persamaan \(6x-30=0\) menghasilkan \(x^*=5\). Nilai \(f''(5)=6>0\) menegaskan minimum global, dengan \(f^*=21\).</li><li>Hitung \(f_{9A}(6)\) dan bandingkan dengan nilai minimum. Hasilnya \(24\), yaitu 3 satuan di atas \(f^*=21\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada kasus optimum lokal dan global dalam Bab 9. Formulasi dengan peubah bilangan bulat tersedia di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 9 menuju kajian kasus gudang Bab 18; Sumber: Boyd & Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan minimum. Periksa kelengkungan dengan \(f''(x)=6\) dan, jika lintasan memiliki batas, pastikan kandidat memenuhi batas tersebut.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Verifikasi titik kandidat \(x^*=6\) melalui turunan pertama dan kedua, lalu evaluasi nilai fungsi pada titik tersebut.</p>
<h4>Tujuan</h4>
<p>Menilai ketepatan solusi model lintasan bukit kubik berparameter \((a,h,k)=(4,6,24)\) dengan memeriksa kondisi stasioner, kelengkungan, dan nilai objektif.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=8x-48=0\) memberikan kandidat stasioner \(x^*=6\).</li><li>Nilai \(f''(x)=8>0\) menunjukkan fungsi cembung; kandidat tersebut merupakan titik minimum.</li><li>Substitusi \(x=6\) ke fungsi menghasilkan \(f^*=24\) (indeks 45).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{9B}\in\mathbb{R}\) menyatakan skala lintasan. Notasi \(f^*_{9B}=24\) menandai nilai optimum lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{9B}(x)=4x^2-48x+168\). Tentukan titik stasioner dari \(f'(x)=0\), kemudian verifikasi minimum melalui \(f''(x)=8>0\) dan hitung \(f_{9B}(x^*)\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{9B}(x)=4x^2-48x+168\), diperoleh \(f'(x)=8x-48=0\), sehingga \(x^*=6\). Karena \(f''(6)=8>0\), titik itu adalah minimum global dengan nilai \(f^*=24\).</li><li>Hitung \(f_{9B}(7)\) dan bandingkan dengan nilai minimum. Hasilnya \(28\), yaitu \(4\) satuan lebih tinggi daripada \(f^*=24\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada verifikasi optimum lokal dan global dalam Bab 9. Optimasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 9 menuju kajian kasus gudang Bab 18; Sumber: Nocedal &amp; Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sebagai bukti minimum tanpa memeriksa \(f''(x)\), atau mengabaikan apakah kandidat memenuhi batas lintasan yang berlaku.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Pemeriksaan stasioneritas menetapkan titik minimum fungsi pada \(x^*=7\) dan nilai optimum \(f^*=27\).</p>
<h4>Tujuan</h4>
<p>Menganalisis titik stasioner pada model lintasan bukit dengan parameter \((a,h,k)=(3,7,27)\), lalu menentukan apakah titik tersebut merupakan minimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=6x-42=0\) memberikan kandidat optimum \(x^*=7\).</li><li>Nilai \(f''(x)=6>0\) menunjukkan kekonveksan ketat, sehingga titik stasioner merupakan minimum.</li><li>Substitusi \(x^*=7\) ke fungsi menghasilkan \(f^*=27\) (indeks 46); karena domainnya \(\mathbb{R}\) dan fungsi konveks ketat, minimum tersebut bersifat global.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{9C}\in\mathbb{R}\) menyatakan skala lintasan bukit. Notasi \(f^*_{9C}=27\) digunakan untuk nilai minimum fungsi pada model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{9C}(x)=3x^2-42x+174\). Cari titik stasioner dengan syarat orde pertama \(f'(x)=0\), kemudian verifikasi minimum melalui syarat orde kedua \(f''(x)=6>0\). Evaluasi fungsi pada titik tersebut untuk memperoleh nilai optimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{9C}(x)=3x^2-42x+174\), persamaan \(f'(x)=6x-42=0\) menghasilkan \(x^*=7\). Karena \(f''(7)=6>0\), titik ini merupakan minimum global dengan \(f^*=27\).</li><li>Hitung \(f_{9C}(8)\) dan bandingkan hasilnya dengan \(f^*=27\). Kunci: \(f_{9C}(8)=30\), yakni 3 satuan lebih besar daripada nilai minimum.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas penentuan optimum lokal dan global dalam Bab 9 untuk variabel kontinu. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 9 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menyatakan minimum tanpa memeriksa turunan kedua. Jika domain dibatasi, kelayakan titik terhadap batas lintasan juga harus diperiksa.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menafsirkan catatan hasil optimasi sebagai ukuran efisiensi lintasan bukit kubik.</p>
<h4>Tujuan</h4>
<p>Menentukan dan mencatat skala lintasan yang meminimalkan fungsi untuk parameter $(a,h,k)=(4,8,30)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=8x-64=0$ memberi titik stasioner $x^*=8$.</li><li>Karena $f''(x)=8>0$, titik tersebut merupakan minimum; kuadrat dengan koefisien utama positif juga memastikan minimum global pada $\mathbb{R}$.</li><li>Substitusi $x^*=8$ ke fungsi menghasilkan nilai minimum $f^*=30$ (indeks 47).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala lintasan dinyatakan oleh peubah kontinu $x_{9D}\in\mathbb{R}$. Simbol $f^*_{9D}=30$ menandai nilai fungsi minimum pada $x^*=8$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{9D}(x)=4x^2-64x+286$. Cari kandidat melalui syarat orde pertama $f'(x)=0$, lalu verifikasi minimum dengan $f''(x)=8>0$ dan hitung nilai fungsi pada kandidat.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk lintasan dengan fungsi tersebut, $8x-64=0$ memberi $x^*=8$. Nilai $f''(8)=8>0$ mengonfirmasi minimum global, dengan $f^*=30$.</li><li>Hitung $f_{9D}(9)$ dan bandingkan dengan minimum. Hasilnya $f_{9D}(9)=34$, atau 4 satuan di atas $f^*=30$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pencatatan hasil optimum lokal dan global dalam Bab 9. Optimasi dengan peubah bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 9 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Mencatat $f'(x)=0$ sebagai kesimpulan akhir tanpa memeriksa kelengkungan dapat mengaburkan jenis titik stasioner. Pastikan pula kandidat berada dalam domain lintasan yang ditetapkan; pada model ini domainnya $\mathbb{R}$.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Pemeriksaan titik kritis pada fungsi lintasan bukit kubik, indeks 48.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi titik kritis dan menguji sifat optimumnya untuk parameter lintasan \((a,h,k)=(3,9,33)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Dari \(f'(x)=6x-54\), diperoleh kandidat stasioner \(x^*=9\).</li><li>Turunan kedua bernilai \(f''(x)=6>0\), sehingga titik tersebut merupakan minimum.</li><li>Substitusi \(x^*=9\) ke fungsi memberi \(f^*=33\); karena fungsi kuadratik cembung pada seluruh garis riil, minimum ini bersifat global (indeks 48).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{9E}\in\mathbb{R}\) mengukur skala lintasan. Simbol \(f^*_{9E}=33\) menyatakan nilai minimum optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{9E}(x)=3x^2-54x+276\). Cari kandidat dengan syarat orde pertama \(f'(x)=0\), lalu klasifikasikan melalui \(f''(x)=6>0\). Evaluasi fungsi pada kandidat untuk memperoleh nilai optimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{9E}(x)=3x^2-54x+276\), persamaan \(6x-54=0\) menghasilkan \(x^*=9\). Karena \(f''(9)=6>0\), titik itu adalah minimum global dengan \(f^*=33\).</li><li>Hitung \(f_{9E}(10)\) dan bandingkan dengan nilai minimum. Hasilnya \(f_{9E}(10)=36\), yakni 3 satuan di atas \(f^*=33\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Materi ini terbatas pada pemeriksaan titik kritis untuk optimum lokal dan global di Bab 9. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 9 menuju kajian kasus gudang Bab 18; Sumber: Hillier &amp; Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan \(f'(x)=0\) sebagai kesimpulan akhir tanpa memeriksa \(f''(x)=6\) dapat mengabaikan klasifikasi titik. Periksa pula batas domain jika kendala lintasan menetapkannya; dalam model ini domainnya \(\mathbb{R}\), sehingga tidak ada batas yang perlu diuji.</p>
</details>

</details>

<details><summary><h2>Bab 10: Model biaya nonlinier terapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model biaya total dan rata-rata produksi dengan komponen tetap, linear, serta kuadratik.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Formulasi kasus tarif pengemasan susu pada model biaya Bab 10, Subbab 10.A, dengan parameter \(a=1\).</p>
<h4>Tujuan</h4>
<p>Menggunakan turunan dan evaluasi fungsi untuk menentukan skala tarif yang meminimalkan biaya pengemasan susu ketika \((a,h,k)=(1,6,23)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=2x-12=0\) memberikan titik stasioner \(x^*=6\).</li><li>Nilai \(f''(x)=2>0\) menunjukkan fungsi cembung, sehingga titik tersebut merupakan minimum global pada domain riil.</li><li>Substitusi \(x^*=6\) ke fungsi menghasilkan \(f^*=23\), dengan indeks 49.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{10A}\in\mathbb{R}\) menyatakan skala tarif pengemasan susu. Notasi \(f^*_{10A}=23\) menunjukkan biaya minimum pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model biaya ialah \(f_{10A}(x)=1x^2-12x+59\). Cari titik stasioner dengan syarat orde pertama \(f'(x)=0\), lalu periksa kelengkungan melalui syarat orde kedua \(f''(x)=2>0\). Evaluasi fungsi di titik yang diperoleh untuk menentukan biaya minimumnya.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model tarif pengemasan susu, \(f'_{10A}(x)=2x-12\). Persamaan \(2x-12=0\) memberi \(x^*=6\); karena \(f''(6)=2>0\), biaya minimum globalnya \(f^*=f_{10A}(6)=23\).</li><li>Hitung \(f_{10A}(7)\) dan bandingkan dengan nilai minimum. Hasilnya \(f_{10A}(7)=24\), yaitu satu satuan lebih tinggi daripada \(f^*=23\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada contoh kasus model biaya nonlinier terapan di Bab 10. Optimasi dengan variabel bilangan bulat berada di luar cakupan dan dibahas dalam Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 10 menuju kajian kasus gudang Bab 18; Sumber: Nocedal &amp; Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan minimum tanpa memeriksa \(f''(x)\). Periksa pula apakah nilai tarif yang diperoleh memenuhi batas kelayakan jika domain aplikasi menetapkannya.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Verifikasi kandidat optimum melalui turunan pertama dan kedua pada \(x^*=7\).</p>
<h4>Tujuan</h4>
<p>Subbab ini melatih pemeriksaan solusi model biaya pengemasan susu dengan parameter \((a,h,k)=(2,7,26)\), termasuk kecocokan nilai fungsi dan kelayakan tarif.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=4x-28=0\) memberikan kandidat stasioner \(x^*=7\).</li><li>Karena \(f''(x)=4>0\), fungsi cembung dan kandidat tersebut merupakan minimum.</li><li>Substitusi \(x^*=7\) ke fungsi menghasilkan \(f^*=26\) (indeks 50).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah kontinu \(x_{10B}\in\mathbb{R}\) menyatakan skala tarif pengemasan susu. Simbol \(f^*_{10B}=26\) menandai nilai minimum fungsi pada \(x^*=7\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{10B}(x)=2x^2-28x+124\). Cari titik stasioner dengan \(f'(x)=0\), lalu periksa kelengkungan melalui \(f''(x)=4>0\) dan hitung \(f_{10B}(7)\). Pastikan pula kandidat memenuhi batas tarif yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model tarif tersebut, \(f'_{10B}(x)=4x-28\), sehingga \(f'_{10B}(x)=0\) memberi \(x^*=7\). Nilai \(f''_{10B}(7)=4>0\) mengonfirmasi minimum global, dengan \(f^*=26\).</li><li>Hitung \(f_{10B}(8)\) dan bandingkan dengan minimum. Hasilnya \(28\), yakni 2 satuan lebih besar daripada \(f^*=26\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada verifikasi solusi model biaya nonlinier terapan di Bab 10. Optimasi dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 10 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan minimum dapat menghasilkan kesimpulan keliru. Periksa turunan kedua dan pastikan \(x^*=7\) memenuhi batas kelayakan tarif pengemasan susu.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menetapkan titik stasioner dan memverifikasi bahwa biaya minimum model bernilai $29$.</p>
<h4>Tujuan</h4>
<p>Menafsirkan hasil optimasi kontinu untuk tarif pengemasan susu dengan parameter $(a,h,k)=(1,8,29)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian persamaan $f'(x)=2x-16=0$ memberikan titik stasioner $x^*=8$.</li><li>Karena $f''(x)=2>0$, fungsi cembung dan titik stasioner tersebut merupakan minimum global pada domain real.</li><li>Substitusi $x=8$ ke fungsi biaya menghasilkan $f^*=29$ (indeks 51); penerapan dengan batas tarif harus tetap memeriksa kelayakan $x^*$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{10C}\in\mathbb{R}$ merepresentasikan skala tarif pengemasan susu. Notasi $f^*_{10C}=29$ menyatakan nilai minimum fungsi pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{10C}(x)=1x^2-16x+93$. Tentukan kandidat dengan syarat orde pertama $f'(x)=0$, lalu uji $f''(x)=2>0$. Evaluasi fungsi di kandidat untuk memperoleh nilai minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{10C}(x)=1x^2-16x+93$, persamaan $2x-16=0$ menghasilkan $x^*=8$. Nilai $f''(8)=2>0$ mengonfirmasi minimum global, dengan $f^*=f_{10C}(8)=29$.</li><li>Hitung $f_{10C}(9)$ dan bandingkan dengan minimum. Kunci: $f_{10C}(9)=30$, yaitu satu satuan lebih tinggi daripada $f^*=29$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup penarikan kesimpulan dari model biaya nonlinier terapan di Bab 10. Optimasi dengan variabel bilangan bulat dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 10 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja sudah membuktikan minimum dapat menyesatkan: periksa kelengkungan melalui $f''(x)$ dan, jika tarif dibatasi, pastikan kandidat memenuhi batas tersebut.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menafsirkan hasil optimasi sebagai ukuran efisiensi tarif pengemasan susu.</p>
<h4>Tujuan</h4>
<p>Menentukan tarif pengemasan yang meminimalkan biaya menurut model Bab 10 untuk parameter $(a,h,k)=(2,9,32)$, lalu mengaitkan nilai minimumnya dengan hasil pencatatan.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-36=0$ memberikan titik stasioner $x^*=9$.</li><li>Karena $f''(x)=4>0$, fungsi cekung ke atas; titik stasioner tersebut merupakan minimum global pada domain real.</li><li>Substitusi $x=9$ menghasilkan biaya minimum $f^*=32$, dengan indeks 52.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel real $x_{10D}$ menyatakan skala tarif pengemasan susu. Simbol $f^*_{10D}=32$ menandai nilai minimum model pada $x^*=9$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model biaya ialah $f_{10D}(x)=2x^2-36x+194$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, periksa minimum melalui $f''(x)=4>0$, lalu hitung nilai fungsi di kandidat. Jika tarif dibatasi oleh ketentuan operasional, pastikan kandidat termasuk dalam domain yang diizinkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model tarif pengemasan susu, $f'(x)=4x-36=0$ sehingga $x^*=9$. Nilai $f''(9)=4>0$ menegaskan minimum global, dan $f(9)=32$.</li><li>Hitung biaya pada $x=10$ dan bandingkan dengan minimum. Kunci: $f(10)=34$, yaitu 2 satuan lebih tinggi daripada $f^*=32$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini membahas pencatatan hasil optimasi dalam Bab 10, tentang model biaya nonlinier terapan. Optimasi dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 10 menuju kajian kasus gudang Bab 18; Sumber: Hillier & Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan minimum. Periksa kelengkungan melalui $f''(x)=4$, dan verifikasi pula bahwa tarif kandidat memenuhi batas domain jika batas operasional diberlakukan.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Subbab 10.E menyajikan latihan identifikasi titik kritis melalui model tarif pengemasan susu (indeks 53).</p>
<h4>Tujuan</h4>
<p>Menggunakan turunan untuk menentukan lokasi dan nilai minimum model biaya pengemasan susu dengan parameter $(a,h,k)=(1,10,35)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=2x-20=0$ memberikan satu kandidat titik kritis, yakni $x^*=10$.</li><li>Nilai turunan kedua, $f''(x)=2$, menunjukkan kurva cembung dan mengonfirmasi minimum.</li><li>Substitusi $x^*=10$ ke fungsi menghasilkan biaya minimum $f^*=35$ (indeks 53).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Besaran kontinu $x_{10E}\in\mathbb{R}$ menyatakan skala tarif pengemasan susu. Simbol $f^*_{10E}$ merujuk pada nilai fungsi minimum, yaitu $35$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{10E}(x)=x^2-20x+135$. Tentukan titik stasioner dari syarat orde pertama $f'(x)=0$, lalu gunakan $f''(x)=2>0$ untuk menguji minimum. Evaluasi fungsi pada titik tersebut memberi $f_{10E}(10)=35$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk tarif pengemasan susu, penyelesaian $2x-20=0$ menghasilkan $x^*=10$. Karena $f''(10)=2>0$, titik itu merupakan minimum global; nilai biayanya $f^*=35$.</li><li>Hitung $f_{10E}(11)$ dan bandingkan dengan nilai minimum. Hasilnya $f_{10E}(11)=36$, atau satu satuan di atas $f^*=35$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Materi ini terbatas pada pemeriksaan titik kritis dalam Bab 10, yaitu model biaya nonlinier terapan. Optimasi dengan peubah bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 10 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap syarat $f'(x)=0$ sudah membuktikan minimum tanpa memeriksa turunan kedua. Dalam model ini, kesimpulan minimum didukung oleh $f''(x)=2>0$; peubah juga tidak dibatasi pada himpunan selain $\mathbb{R}$.</p>
</details>

<details><summary><h3>F. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Menguji status kendala tarif pengemasan susu pada kandidat optimum \(x^*=11\) dalam unit 54.</p>
<h4>Tujuan</h4>
<p>Menentukan kondisi yang harus dipenuhi agar kendala tarif pengemasan susu aktif pada parameter \((a,h,k)=(2,11,38)\), serta membedakan pemeriksaan optimum dari pemeriksaan kelayakan.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=4x-44=0\) memberikan kandidat stasioner \(x^*=11\).</li><li>Karena \(f''(x)=4>0\), fungsi cembung ketat dan kandidat tersebut merupakan minimum global tanpa kendala.</li><li>Status aktif tidak dapat dipastikan dari fungsi objektif saja: batas tarif harus diketahui dan bernilai sama dengan 11 agar kendala batas itu aktif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{10F}\in\mathbb{R}\) merepresentasikan skala tarif pengemasan susu. Nilai fungsi minimum ialah \(f^*_{10F}=38\); kendala batas disebut aktif apabila berlaku sebagai persamaan di solusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{10F}(x)=2x^2-44x+280\). Cari titik stasioner dari \(f'(x)=4x-44=0\), lalu periksa \(f''(x)=4>0\). Terakhir, bandingkan \(x^*=11\) dengan batas tarif yang ditetapkan; kesamaan menandakan kendala aktif, sedangkan batas yang tidak diberikan membuat statusnya belum dapat disimpulkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi biaya tersebut, \(4x-44=0\) menghasilkan \(x^*=11\). Nilai \(f''(11)=4>0\), dan \(f(11)=38\), sehingga titik itu adalah minimum global tanpa kendala.</li><li>Hitung \(f_{10F}(12)\), kemudian bandingkan dengan minimum. Hasilnya \(40\), yaitu 2 satuan lebih tinggi daripada \(f^*=38\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan kandidat minimum dan kriteria keaktifan batas tarif dalam model biaya nonlinier terapan Bab 10. Formulasi bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 10 menuju kajian kasus gudang Bab 18; Sumber: Boyd &amp; Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah membuktikan kendala aktif. Persamaan turunan hanya menentukan kandidat optimum tanpa kendala; kelengkungan perlu diuji dan nilai kandidat harus dicocokkan dengan batas tarif yang berlaku.</p>
</details>

</details>

<details><summary><h2>Bab 11: Tabel titik kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan tabel evaluasi titik kritis, nilai fungsi, turunan kedua, dan jenis ekstrem.</p>

<details><summary><h3>A. Kolom titik</h3></summary>
<p><strong>Brief:</strong> Perumusan kolom koordinat untuk entri titik stasioner pada model 11A, dengan parameter \(a=2\).</p>
<h4>Tujuan</h4>
<p>Menyusun entri kolom titik pada tabel titik kritis untuk fungsi berparameter \((a,h,k)=(2,2,25)\), termasuk verifikasi letak dan jenis ekstremumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=4x-8=0\) memberikan koordinat stasioner \(x^*=2\).</li><li>Nilai \(f''(x)=4>0\) menunjukkan kurva cembung, sehingga titik tersebut merupakan minimum.</li><li>Substitusi \(x^*=2\) ke fungsi menghasilkan ordinat \(f^*=25\), tercatat pada indeks 55.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{11A}\in\mathbb{R}\) menyatakan koordinat pada daftar titik stasioner. Notasi \(f^*_{11A}=25\) digunakan untuk nilai optimum lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{11A}(x)=2x^2-8x+33\). Tentukan kandidat melalui syarat orde pertama \(f'(x)=0\), kemudian klasifikasikan dengan turunan kedua \(f''(x)=4>0\). Evaluasi fungsi pada kandidat untuk memperoleh pasangan titik \((x^*,f^*)=(2,25)\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model 11A, persamaan \(4x-8=0\) menghasilkan \(x^*=2\). Karena \(f''(2)=4>0\), nilai fungsi di koordinat itu, \(f(2)=25\), merupakan minimum global.</li><li>Hitung \(f_{11A}(3)\) dan bandingkan dengan minimum. Hasilnya \(27\), yakni 2 satuan di atas \(f^*=25\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian dibatasi pada pengisian kolom titik dalam tabel titik kritis Bab 11. Penanganan variabel bilangan bulat berada di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 11 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Mencatat \(x=2\) hanya karena memenuhi \(f'(x)=0\), tanpa memeriksa \(f''(2)=4\) dan memastikan kandidat memenuhi batas domain yang berlaku pada daftar titik stasioner.</p>
</details>

<details><summary><h3>B. Kolom nilai</h3></summary>
<p><strong>Brief:</strong> Menentukan nilai fungsi dan menguji turunan pertama serta kedua pada titik kritis \(x^*=3\).</p>
<h4>Tujuan</h4>
<p>Mengisi kolom nilai tabel titik kritis untuk parameter \((a,h,k)=(3,3,28)\), termasuk verifikasi sifat minimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=6x-18=0\) memberikan kandidat \(x^*=3\).</li><li>Nilai \(f''(x)=6>0\) mengonfirmasi minimum melalui kelengkungan positif.</li><li>Substitusi \(x^*=3\) menghasilkan \(f^*=28\), dengan indeks 56.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah kontinu \(x_{11B}\in\mathbb{R}\) menyatakan posisi pada daftar titik stasioner. Nilai optimum lokal sekaligus global ditulis \(f^*_{11B}=28\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk \(f_{11B}(x)=3x^2-18x+55\), cari akar syarat orde pertama \(f'(x)=0\), lalu evaluasi turunan kedua \(f''(x)=6>0\). Hitung nilai fungsi pada akar tersebut untuk mengisi kolom nilai.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh 11B: Dari \(f'_{11B}(x)=6x-18=0\), diperoleh \(x^*=3\). Karena \(f''(3)=6>0\), titik itu merupakan minimum global; substitusi ke fungsi memberi \(f^*=28\).</li><li>Latihan 11B: Hitung \(f_{11B}(4)\) dan bandingkan dengan \(f^*=28\). Kunci: \(f_{11B}(4)=31\), lebih tinggi 3 satuan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pengisian kolom nilai dalam tabel titik kritis Bab 11. Model dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 11 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan minimum, tanpa memeriksa \(f''(x)\) dan memastikan kandidat memenuhi batas daftar titik stasioner.</p>
</details>

<details><summary><h3>C. Kolom jenis</h3></summary>
<p><strong>Brief:</strong> Menentukan jenis titik stasioner pada kolom terkait dan memverifikasi minimum bernilai \(f^*=31\).</p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan titik stasioner untuk parameter \((a,h,k)=(2,4,31)\) pada daftar titik kritis.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=4x-16=0\) memberikan kandidat \(x^*=4\).</li><li>Nilai \(f''(x)=4>0\) menunjukkan kurvatur positif, sehingga kandidat tersebut merupakan minimum.</li><li>Substitusi \(x^*=4\) ke fungsi menghasilkan \(f^*=31\), dengan indeks 57.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{11C}\in\mathbb{R}\) mengukur skala pada daftar titik stasioner. Simbol \(f^*_{11C}=31\) menyatakan nilai optimum lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{11C}(x)=2x^2-16x+63\). Cari kandidat melalui \(f'(x)=0\), lalu klasifikasikan dengan turunan kedua \(f''(x)=4>0\); hitung nilai fungsi pada kandidat untuk memperoleh \(f^*_{11C}\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{11C}(x)=2x^2-16x+63\), persamaan \(4x-16=0\) memberi \(x^*=4\). Karena \(f''(4)=4>0\), titik itu adalah minimum global dengan nilai \(f^*=31\).</li><li>Hitung \(f_{11C}(5)\), kemudian bandingkan dengan minimum. Hasilnya \(33\), yaitu 2 satuan di atas \(f^*=31\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kolom jenis dalam tabel titik kritis Bab 11. Model dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 11 menuju kajian kasus gudang Bab 18; Sumber: Hillier & Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan jenis titik hanya dari \(f'(x)=0\) mengabaikan uji kelengkungan. Periksa pula apakah kandidat memenuhi batas kelayakan yang berlaku pada daftar titik stasioner.</p>
</details>

<details><summary><h3>D. Contoh pengisian</h3></summary>
<p><strong>Brief:</strong> Contoh numerik ini menunjukkan bagaimana nilai fungsi mengisi satu entri tabel titik stasioner dan membantu menilai efisiensi pencatatan.</p>
<h4>Tujuan</h4>
<p>Menggunakan parameter $(a,h,k)=(3,5,34)$ untuk melengkapi entri titik stasioner pada tabel Bab 11.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=6x-30=0$ memberikan kandidat stasioner $x^*=5$.</li><li>Karena $f''(x)=6>0$, kurva cekung ke atas dan kandidat tersebut merupakan minimum.</li><li>Substitusi $x^*=5$ menghasilkan $f^*=34$, yang dicatat pada indeks 58.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{11D}\in\mathbb{R}$ menyatakan koordinat pada daftar titik stasioner; nilai optimum lokal sekaligus global ditulis $f^*_{11D}=34$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{11D}(x)=3x^2-30x+109$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu periksa sifatnya melalui turunan kedua $f''(x)=6>0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{11D}(x)=3x^2-30x+109$, persamaan $6x-30=0$ memberi $x^*=5$. Nilai $f''(5)=6>0$ menegaskan minimum global, dengan $f^*=34$.</li><li>Hitung $f_{11D}(6)$ dan bandingkan dengan minimum. Hasilnya $37$, atau 3 satuan lebih besar daripada $f^*=34$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pengisian tabel titik kritis Bab 11; optimasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 11 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Mencatat solusi $f'(x)=0$ sebagai titik minimum tanpa memeriksa $f''=6$ atau memastikan bahwa titik itu memenuhi batas kelayakan daftar.</p>
</details>

<details><summary><h3>E. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Subbab 11.E menguji kandidat stasioner terhadap kendala yang aktif dalam tabel titik kritis (indeks 59).</p>
<h4>Tujuan</h4>
<p>Menentukan kandidat optimum untuk model berparameter $(a,h,k)=(2,6,37)$ serta memeriksa apakah kandidat tersebut memenuhi batas yang berlaku.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-24=0$ memberikan kandidat stasioner $x^*=6$.</li><li>Karena $f''(x)=4>0$, fungsi cembung dan kandidat itu merupakan minimum global pada domain real.</li><li>Substitusi $x^*=6$ menghasilkan $f^*=37$; kelayakan terhadap batas tabel tetap harus diperiksa.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{11E}\in\mathbb{R}$ menyatakan skala pada daftar titik stasioner. Simbol $f^*_{11E}$ menandai nilai minimum, yaitu $37$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{11E}(x)=2x^2-24x+109$. Cari akar syarat orde pertama $f'(x)=0$, periksa kelengkungan melalui $f''(x)=4>0$, lalu cocokkan kandidat dengan kendala atau batas domain yang tercantum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{11E}(x)=2x^2-24x+109$, turunan $4x-24$ bernilai nol saat $x=6$. Nilai turunan kedua, $f''(6)=4$, menegaskan minimum global dengan nilai $f^*=37$.</li><li>Hitung $f_{11E}(7)$ dan bandingkan dengan nilai minimum. Hasilnya $39$, atau 2 satuan lebih tinggi daripada $37$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan kandidat dan kendala aktif dalam tabel titik kritis Bab 11. Optimasi dengan variabel bilangan bulat dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 11 menuju kajian kasus gudang Bab 18; Sumber: Boyd &amp; Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan solusi, tanpa menguji kelengkungan dan kelayakan kandidat terhadap batas daftar titik stasioner.</p>
</details>

</details>

<details><summary><h2>Bab 12: Kesalahan umum optimasi nonlinier</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum jebakan umum seperti mengabaikan uji kedua, batas domain, dan tanda pengali Lagrange.</p>

<details><summary><h3>A. Hanya memakai turunan pertama</h3></summary>
<p><strong>Brief:</strong> Menelaah kekeliruan saat optimasi nonlinier dihentikan pada kondisi turunan pertama, melalui model audit tanda Hessian 12A dengan parameter \(a=3\).</p>
<h4>Tujuan</h4>
<p>Subbab ini mengarahkan analisis dari titik stasioner menuju verifikasi kelengkungan pada model berparameter \((a,h,k)=(3,3,27)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=6x-18=0\) menghasilkan kandidat \(x^*=3\).</li><li>Nilai \(f''(x)=6>0\) mengonfirmasi bahwa titik tersebut merupakan minimum.</li><li>Substitusi \(x^*=3\) ke fungsi memberi \(f^*=27\), dengan indeks 60.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{12A}\in\mathbb{R}\) merepresentasikan skala audit tanda Hessian. Notasi \(f^*_{12A}=27\) menyatakan nilai optimal lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{12A}(x)=3x^2-18x+54\). Tentukan titik stasioner dari syarat orde pertama \(f'(x)=0\), lalu periksa \(f''(x)=6>0\) sebagai uji orde kedua sebelum menetapkan nilai minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi audit \(f_{12A}(x)=3x^2-18x+54\), diperoleh \(f'(x)=6x-18\), sehingga titik stasionernya \(x^*=3\). Karena \(f''(3)=6>0\), titik itu adalah minimum global dengan nilai \(f^*=27\).</li><li>Hitung \(f_{12A}(4)\), kemudian bandingkan dengan nilai minimum. Hasilnya \(30\), atau 3 satuan lebih besar daripada \(f^*=27\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kekeliruan mengandalkan turunan pertama tanpa memeriksa kelengkungan dalam optimasi nonlinier Bab 12. Optimasi dengan variabel bilangan bulat dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 12 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Kesimpulan bahwa \(x=3\) adalah minimum tidak cukup didasarkan pada \(f'(x)=0\). Abaikan pemeriksaan \(f''(3)=6>0\), atau pemeriksaan kelayakan bila domain audit memiliki batas, dapat menghasilkan klasifikasi titik yang keliru.</p>
</details>

<details><summary><h3>B. Lupa memeriksa batas peubah</h3></summary>
<p><strong>Brief:</strong> Audit kelayakan batas peubah dan turunan hingga orde dua pada kandidat stasioner \(x^*=4\).</p>
<h4>Tujuan</h4>
<p>Menggunakan parameter \((a,h,k)=(4,4,30)\) untuk menilai kandidat optimum melalui syarat stasioner, kelengkungan, dan kelayakan domain.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari \(f'(x)=8x-32\), titik stasioner diperoleh pada \(x^*=4\).</li><li>Nilai \(f''(x)=8>0\) menunjukkan kelengkungan positif dan mengidentifikasi minimum.</li><li>Substitusi kandidat ke fungsi memberi \(f^*=30\) (indeks 61); domain \(\mathbb{R}\) tidak memiliki batas hingga yang perlu diuji.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{12B}\in\mathbb{R}\) menyatakan skala audit tanda Hessian. Nilai optimum ditulis \(f^*_{12B}=30\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{12B}(x)=4x^2-32x+94\). Selesaikan syarat orde pertama \(f'(x)=0\), periksa \(f''(x)=8>0\), lalu pastikan kandidat memenuhi domain sebelum menetapkan nilai optimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{12B}(x)=4x^2-32x+94\), persamaan \(8x-32=0\) memberi \(x^*=4\). Karena \(f''(4)=8>0\) dan \(4\in\mathbb{R}\), titik tersebut merupakan minimum global dengan \(f^*=30\).</li><li>Hitung \(f_{12B}(5)\) dan bandingkan dengan nilai minimum. Hasilnya \(34\), yakni 4 satuan di atas \(f^*=30\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada kekeliruan mengabaikan batas peubah dalam optimasi nonlinier Bab 12. Formulasi variabel bilangan bulat dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 12 menuju kajian kasus gudang Bab 18; Sumber: Hillier &amp; Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menerima \(f'(x)=0\) sebagai bukti optimum tanpa menguji kelengkungan dan kelayakan kandidat. Untuk fungsi ini, \(f''=8\) positif dan \(x^*=4\) berada dalam domain \(\mathbb{R}\); pada domain berbatas, titik batas juga harus diperiksa.</p>
</details>

<details><summary><h3>C. Salah tanda pengali</h3></summary>
<p><strong>Brief:</strong> Audit pengaruh salah tanda pengali terhadap penentuan titik stasioner dan verifikasi minimum $f^*=33$.</p>
<h4>Tujuan</h4>
<p>Menilai kekeliruan tanda pengali melalui parameter $(a,h,k)=(3,5,33)$ serta menguji syarat turunan dan kelengkungan fungsi.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=6x-30=0$ memberikan titik stasioner $x^*=5$.</li><li>Turunan kedua bernilai $f''(x)=6$, sehingga fungsi cembung dan titik stasioner merupakan minimum.</li><li>Substitusi $x^*=5$ ke fungsi memberi $f^*=33$ (indeks 62).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{12C}\in\mathbb{R}$ digunakan untuk mengaudit tanda pada uji Hessian satu dimensi. Notasi $f^*_{12C}=33$ menyatakan nilai minimum fungsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{12C}(x)=3x^2-30x+108$, lalu cari titik stasioner dari $f'(x)=0$. Verifikasi hasil dengan $f''(x)=6>0$ dan hitung nilai fungsi pada titik tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{12C}(x)=3x^2-30x+108$, diperoleh $f'(x)=6x-30=0$, sehingga $x^*=5$. Karena $f''(5)=6>0$, titik itu adalah minimum global dengan nilai $f^*=33$.</li><li>Hitung $f_{12C}(6)$ dan bandingkan dengan minimum. Hasilnya $36$, yakni $3$ satuan lebih besar daripada $f^*=33$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kekeliruan tanda pengali dalam optimasi nonlinier Bab 12. Formulasi variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 12 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan $f'(x)=0$ sebagai bukti minimum tanpa memeriksa tanda $f''(x)=6$ dapat menghasilkan klasifikasi yang keliru. Jika audit melibatkan batas domain, kelayakan titik terhadap batas tersebut juga harus diperiksa.</p>
</details>

<details><summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Brief:</strong> Perbaikan audit tanda Hessian membuat pemeriksaan minimum lebih efisien: kandidat stasioner ditentukan dari turunan pertama, lalu dikonfirmasi melalui kelengkungan dan nilai fungsi.</p>
<h4>Tujuan</h4>
<p>Menggunakan parameter $(a,h,k)=(4,6,36)$ untuk menilai titik minimum fungsi kuadratik melalui pemeriksaan turunan yang tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=8x-48=0$ memberikan kandidat stasioner $x^*=6$.</li><li>Turunan kedua bernilai konstan, $f''(x)=8>0$, sehingga titik stasioner merupakan minimum.</li><li>Substitusi $x^*=6$ ke fungsi menghasilkan $f^*=36$ (indeks 63); pada domain real, minimum ini bersifat global.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala audit tanda Hessian direpresentasikan oleh peubah kontinu $x_{12D}\in\mathbb{R}$. Notasi $f^*_{12D}=36$ menyatakan nilai fungsi pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{12D}(x)=4x^2-48x+180$. Cari titik stasioner dengan syarat orde pertama $f'(x)=0$, periksa syarat orde kedua $f''(x)=8>0$, lalu hitung nilai fungsi pada kandidat tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi audit $f_{12D}(x)=4x^2-48x+180$, diperoleh $f'(x)=8x-48=0$, sehingga $x^*=6$. Karena $f''(6)=8>0$, titik itu adalah minimum global dengan nilai $f^*=36$.</li><li>Hitung $f_{12D}(7)$ dan bandingkan dengan minimum. Hasilnya $40$, atau 4 satuan lebih tinggi daripada $f^*=36$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada perbaikan audit tanda Hessian dalam Bab 12, yang mengulas kekeliruan optimasi nonlinier. Optimasi dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 12 menuju kajian kasus gudang Bab 18; Sumber: Boyd & Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan minimum dapat menghasilkan kesimpulan tanpa dasar. Periksa $f''(x)=8$ dan pastikan kandidat memenuhi batas audit yang berlaku.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Rekam hasil pemeriksaan titik stasioner melalui audit tanda Hessian (indeks 64).</p>
<h4>Tujuan</h4>
<p>Menetapkan titik minimum dan nilai objektif untuk parameter $(a,h,k)=(3,7,39)$, serta mendokumentasikan dasar uji kelengkungannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=6x-42=0$ memberi titik stasioner $x^*=7$.</li><li>Turunan kedua bernilai $f''(x)=6>0$, sehingga fungsi cembung dan titik stasioner merupakan minimum.</li><li>Substitusi $x^*=7$ ke fungsi menghasilkan $f^*=39$; hasil ini tercatat pada indeks 64.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{12E}\in\mathbb{R}$ merepresentasikan skala audit tanda Hessian. Notasi $f^*_{12E}=39$ menyatakan nilai fungsi pada optimum lokal sekaligus global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{12E}(x)=3x^2-42x+186$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu verifikasi sifatnya memakai syarat orde kedua $f''(x)=6>0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi $f_{12E}(x)=3x^2-42x+186$, persamaan $f'(x)=6x-42=0$ menetapkan $x^*=7$. Karena $f''(7)=6>0$, titik tersebut adalah minimum global dengan nilai $f^*=39$.</li><li>Hitung $f_{12E}(8)$ dan bandingkan dengan nilai minimum. Hasilnya $42$, yakni 3 satuan di atas $f^*=39$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pencatatan hasil di Bab 12 dan kekeliruan optimasi nonlinier. Formulasi bilangan bulat berada di luar cakupan ini dan dibahas dalam Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 12 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Kesimpulan minimum tidak cukup didasarkan pada $f'(x)=0$. Catat pula hasil uji $f''=6$ dan pastikan kelayakan terhadap batas audit yang berlaku.</p>
</details>

</details>

<details><summary><h2>Bab 13: Latihan tanpa kendala</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pencarian titik kritis dan klasifikasi untuk fungsi satu dan dua peubah.</p>

<details><summary><h3>A. Soal satu peubah</h3></summary>
<p><strong>Brief:</strong> Formulasi optimasi satu peubah untuk kurva permintaan sepatu, kode 13A, dengan koefisien kuadrat \(a=1\).</p>
<h4>Tujuan</h4>
<p>Subbab ini melatih pembentukan dan pemeriksaan solusi minimum untuk fungsi satu peubah pada model permintaan sepatu dengan parameter \((a,h,k)=(1,4,29)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan stasioner \(f'(x)=2x-8=0\) memberikan kandidat minimum \(x^*=4\).</li><li>Turunan kedua bernilai konstan, \(f''(x)=2>0\), sehingga fungsi cembung dan titik stasionernya merupakan minimum global.</li><li>Substitusi \(x^*=4\) ke fungsi menghasilkan \(f^*=29\), dengan indeks 65.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala kurva permintaan sepatu dinyatakan oleh peubah kontinu \(x_{13A}\in\mathbb{R}\). Notasi \(f^*_{13A}=29\) menunjukkan nilai minimum fungsi pada \(x^*_{13A}=4\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{13A}(x)=1x^2-8x+45\). Tentukan titik stasioner dengan syarat orde pertama \(f'(x)=0\), lalu periksa kelengkungan melalui \(f''(x)=2>0\). Nilai fungsi di titik tersebut adalah \(f_{13A}(4)=29\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi permintaan sepatu \(f_{13A}(x)=1x^2-8x+45\), penyelesaian \(2x-8=0\) memberi \(x^*=4\). Karena \(f''(4)=2>0\), titik itu merupakan minimum global dengan nilai \(f^*=29\).</li><li>Hitung \(f_{13A}(5)\), kemudian bandingkan dengan minimum. Hasilnya \(f_{13A}(5)=30\), atau satu satuan lebih tinggi daripada \(f^*=29\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada optimasi tanpa kendala dengan satu peubah di Bab 13. Formulasi bilangan bulat berada di luar cakupan dan dibahas dalam Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 13 menuju kajian kasus gudang Bab 18; Sumber: Hillier & Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) saja cukup untuk menetapkan minimum mengabaikan pemeriksaan turunan kedua. Pastikan pula bahwa kandidat berada dalam domain yang diizinkan oleh kurva permintaan sepatu.</p>
</details>

<details><summary><h3>B. Soal dua peubah</h3></summary>
<p><strong>Brief:</strong> Penentuan titik minimum melalui turunan pertama dan kedua pada soal dua peubah, dengan kandidat $x^*=5$.</p>
<h4>Tujuan</h4>
<p>Menganalisis kurva permintaan sepatu berparameter $(a,h,k)=(2,5,32)$ dan memeriksa apakah titik stasioner yang diperoleh layak sebagai minimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-20=0$ memberikan kandidat stasioner $x^*=5$.</li><li>Nilai $f''(x)=4$ menunjukkan kelengkungan positif; titik stasioner merupakan minimum.</li><li>Substitusi $x=5$ ke fungsi menghasilkan $f^*=32$, yang tercatat pada indeks 66.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{13B}\in\mathbb{R}$ menyatakan skala kurva permintaan sepatu. Notasi $f^*_{13B}=32$ merujuk pada nilai fungsi di titik optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{13B}(x)=2x^2-20x+82$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu periksa syarat orde kedua $f''(x)=4>0$. Terakhir, hitung nilai fungsi pada kandidat dan pastikan titik tersebut berada dalam domain yang diizinkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{13B}(x)=2x^2-20x+82$, diperoleh $f'(x)=4x-20=0$, sehingga $x^*=5$. Karena $f''(5)=4>0$, titik tersebut adalah minimum global dengan nilai $f^*=32$.</li><li>Hitung $f_{13B}(6)$ dan bandingkan dengan nilai minimum. Hasilnya $34$, yaitu 2 satuan lebih besar daripada $f^*=32$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada latihan tanpa kendala dalam Bab 13. Optimasi dengan variabel bilangan bulat dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 13 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan minimum, tanpa memeriksa $f''(x)=4$ dan memastikan bahwa $x=5$ memenuhi batas domain kurva permintaan.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Memeriksa syarat minimum pada soal campuran dan memperoleh nilai optimal \(f^*=35\).</p>
<h4>Tujuan</h4>
<p>Subbab ini membahas penerapan uji turunan pada kurva permintaan sepatu dengan parameter \((a,h,k)=(1,6,35)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian \(f'(x)=2x-12=0\) memberikan titik stasioner \(x^*=6\).</li><li>Turunan kedua bernilai \(f''(x)=2>0\), sehingga fungsi cekung ke atas dan titik stasioner merupakan minimum.</li><li>Substitusi \(x=6\) ke fungsi menghasilkan \(f^*=35\) (indeks 67).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{13C}\in\mathbb{R}\) menyatakan skala pada kurva permintaan sepatu. Notasi \(f^*_{13C}=35\) menunjukkan nilai minimum fungsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{13C}(x)=x^2-12x+71\). Tentukan titik stasioner dari \(f'(x)=0\), lalu periksa \(f''(x)=2>0\). Evaluasi fungsi di titik tersebut untuk memperoleh nilai minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{13C}(x)=x^2-12x+71\), diperoleh \(f'(x)=2x-12=0\), sehingga \(x^*=6\). Karena \(f''(6)=2>0\), titik itu adalah minimum global; \(f_{13C}(6)=35\).</li><li>Hitung \(f_{13C}(7)\) dan bandingkan dengan minimum. Hasilnya \(36\), yaitu satu satuan lebih besar daripada \(f^*=35\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada soal campuran tanpa kendala dalam Bab 13. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 13 menuju kajian kasus gudang Bab 18; Sumber: Boyd &amp; Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan \(x=6\) sebagai minimum hanya karena \(f'(6)=0\) mengabaikan uji turunan kedua. Jika domain model membatasi nilai \(x\), kandidat batas yang layak juga perlu diperiksa.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Menafsirkan hasil optimasi kuadratik sebagai ukuran efisiensi pada kurva permintaan sepatu.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menganalisis kurva permintaan sepatu dengan parameter $(a,h,k)=(2,7,38)$ dan menjelaskan arti titik minimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-28=0$ memberikan titik stasioner $x^*=7$.</li><li>Nilai turunan kedua, $f''(x)=4>0$, menunjukkan kurva cekung ke atas sehingga titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x^*=7$ ke fungsi menghasilkan $f^*=38$; hasil ini tercatat pada indeks 68.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel real $x_{13D}\in\mathbb{R}$ menyatakan skala kurva permintaan sepatu. Notasi $f^*_{13D}=38$ menunjukkan nilai minimum fungsi pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{13D}(x)=2x^2-28x+136$. Tentukan titik stasioner dari syarat orde pertama $f'(x)=0$, lalu periksa kelengkungan melalui $f''(x)=4>0$ dan hitung nilai fungsi di titik tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{13D}(x)=2x^2-28x+136$, diperoleh $f'(x)=4x-28=0$ sehingga $x^*=7$. Karena $f''(7)=4>0$, titik itu merupakan minimum global dengan nilai $f^*=38$.</li><li>Hitung $f_{13D}(8)$ dan bandingkan dengan minimum. Hasilnya $40$, atau 2 satuan lebih tinggi daripada $f^*=38$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada optimasi tanpa kendala dalam Bab 13. Penanganan variabel bilangan bulat tersedia di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 13 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap $f'(x)=0$ sudah cukup untuk menetapkan minimum. Verifikasi tanda $f''(x)$ dan pastikan $x^*=7$ memenuhi batas domain kurva permintaan sepatu yang digunakan.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Latihan deteksi titik kritis pada kurva permintaan sepatu, dengan indeks kasus 69.</p>
<h4>Tujuan</h4>
<p>Menganalisis titik kritis fungsi permintaan sepatu berparameter $(a,h,k)=(1,8,41)$ dan menetapkan jenis ekstremumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=2x-16=0$ memberikan kandidat titik kritis $x^*=8$.</li><li>Karena $f''(x)=2>0$, fungsi cekung ke atas dan titik tersebut merupakan minimum.</li><li>Substitusi $x^*=8$ menghasilkan $f^*=41$, yaitu minimum global (indeks 69).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{13E}\in\mathbb{R}$ menyatakan skala kurva permintaan sepatu. Nilai minimum dinotasikan $f^*_{13E}=41$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{13E}(x)=1x^2-16x+105$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu klasifikasikan menggunakan turunan kedua $f''(x)=2>0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{13E}(x)=1x^2-16x+105$, persamaan $2x-16=0$ menghasilkan $x^*=8$. Nilai $f''(8)=2>0$ menegaskan minimum global, dengan $f^*=41$.</li><li>Hitung $f_{13E}(9)$ dan bandingkan dengan nilai minimum. Hasilnya $42$, atau satu satuan di atas $f^*=41$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Materi mencakup pemeriksaan titik kritis untuk optimasi tanpa kendala di Bab 13. Model dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 13 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan titik kritis sebagai minimum hanya dari $f'(x)=0$ mengabaikan klasifikasi. Verifikasi $f''(8)=2>0$ diperlukan untuk memastikan sifat minimum.</p>
</details>

<details><summary><h3>F. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Menilai status kendala kurva permintaan sepatu pada kandidat solusi \(x^*=9\), dengan nilai fungsi \(44\) (indeks 70).</p>
<h4>Tujuan</h4>
<p>Menentukan apakah solusi kurva permintaan sepatu dengan parameter \((a,h,k)=(2,9,44)\) memenuhi kendala aktif, serta memverifikasi sifat minimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan stasioner \(f'(x)=4x-36=0\) memberikan kandidat \(x^*=9\).</li><li>Turunan kedua bernilai \(f''(x)=4>0\), sehingga fungsi cembung dan titik stasioner merupakan minimum global.</li><li>Evaluasi pada kandidat menghasilkan \(f(9)=44\); status kendala ditentukan dengan memeriksa kelayakan \(x^*\) terhadap batas kurva yang berlaku.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{13F}\in\mathbb{R}\) menyatakan skala kurva permintaan sepatu. Notasi \(f^*_{13F}=44\) menunjukkan nilai minimum fungsi pada solusi \(x^*_{13F}=9\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{13F}(x)=2x^2-36x+206\). Tentukan kandidat dari syarat orde pertama \(f'(x)=4x-36=0\), lalu pastikan minimum melalui \(f''(x)=4>0\). Substitusikan \(x^*=9\) untuk memperoleh \(f^*_{13F}=44\), kemudian uji kelayakan kandidat terhadap batas kendala.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk kurva tersebut, \(4x-36=0\) menghasilkan \(x^*=9\). Karena \(f''(9)=4>0\), titik itu merupakan minimum global, dengan \(f(9)=44\).</li><li>Hitung \(f_{13F}(10)\) dan bandingkan dengan nilai minimum. Hasilnya \(46\), yakni \(2\) satuan lebih tinggi daripada \(f^*=44\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pemeriksaan kendala aktif dalam Bab 13 yang berfokus pada latihan tanpa kendala. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 13 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk mengesahkan solusi. Kesimpulan minimum memerlukan uji kelengkungan \(f''=4\), sedangkan status kendala aktif tidak dapat dipastikan tanpa membandingkan \(x^*=9\) dengan batas kelayakan kurva permintaan sepatu.</p>
</details>

</details>

<details><summary><h2>Bab 14: Latihan berkendala</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengasah penggunaan metode Lagrange dan KKT pada satu maupun dua kendala.</p>

<details><summary><h3>A. Soal satu kendala</h3></summary>
<p><strong>Brief:</strong> Subbab 14.A merumuskan optimasi satu kendala untuk model batas daya listrik, kode 14A, dengan parameter \(a=2\).</p>
<h4>Tujuan</h4>
<p>Menguasai penyelesaian soal satu kendala pada model batas daya listrik berparameter \((a,h,k)=(2,5,31)\), termasuk pemeriksaan kandidat terhadap batas kelayakan.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=4x-20=0\) memberikan kandidat stasioner \(x^*=5\).</li><li>Nilai turunan kedua \(f''(x)=4>0\) menunjukkan fungsi cembung dan mengonfirmasi minimum pada kandidat tersebut.</li><li>Substitusi \(x^*=5\) ke fungsi menghasilkan \(f^*=31\), dengan indeks 71.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{14A}\in\mathbb{R}\) menyatakan skala batas daya listrik. Notasi \(f^*_{14A}=31\) menandai nilai fungsi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya \(f_{14A}(x)=2x^2-20x+81\). Cari titik stasioner dengan \(f'(x)=0\), lalu periksa \(f''(x)=4>0\). Verifikasi pula bahwa kandidat memenuhi batas kelayakan daya; karena kuadratnya cembung dan koefisien \(x^2\) positif, titik stasioner merupakan minimum global pada domain \(\mathbb{R}\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(f_{14A}(x)=2x^2-20x+81\), diperoleh \(f'(x)=4x-20=0\), sehingga \(x^*=5\). Karena \(f''(5)=4>0\), titik tersebut memberi minimum global \(f^*=31\).</li><li>Hitung \(f_{14A}(6)\), kemudian bandingkan dengan nilai minimum. Hasilnya \(33\), atau 2 satuan lebih tinggi daripada \(f^*=31\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada soal satu kendala dalam Bab 14, Latihan berkendala. Model dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 14 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan \(x^*\) hanya dari \(f'(x)=0\) tanpa menguji kelengkungan, atau menerima titik tersebut tanpa memeriksa apakah nilainya memenuhi batas daya listrik.</p>
</details>

<details><summary><h3>B. Soal dua kendala</h3></summary>
<p><strong>Brief:</strong> Menguji kondisi turunan orde pertama dan kedua pada model dua kendala di titik optimal \(x^*=6\).</p>
<h4>Tujuan</h4>
<p>Menggunakan parameter \((a,h,k)=(3,6,34)\) untuk menentukan dan memeriksa solusi masalah batas daya listrik dengan dua kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=6x-36=0\) memberikan titik stasioner \(x^*=6\).</li><li>Nilai \(f''(x)=6>0\) menunjukkan kelengkungan positif dan mendukung klasifikasi minimum.</li><li>Substitusi \(x^*=6\) ke fungsi menghasilkan \(f^*=34\), tercatat pada indeks 72.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{14B}\in\mathbb{R}\) menyatakan skala batas daya listrik. Notasi \(f^*_{14B}=34\) menunjukkan nilai fungsi pada solusi optimal lokal atau global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{14B}(x)=3x^2-36x+142\). Tentukan titik stasioner dari \(f'(x)=0\), lalu periksa \(f''(x)=6>0\). Untuk menyatakan solusi layak bagi masalah dua kendala, verifikasi pula bahwa titik tersebut memenuhi kedua batas yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi batas daya listrik \(f_{14B}(x)=3x^2-36x+142\), diperoleh \(f'(x)=6x-36\). Persamaan stasioner memberi \(x^*=6\); karena \(f''(6)=6>0\), titik ini merupakan minimum global fungsi, dengan \(f^*=34\).</li><li>Hitung \(f_{14B}(7)\), kemudian bandingkan dengan nilai minimum. Hasilnya \(37\), atau 3 satuan lebih besar daripada \(f^*=34\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini membahas pemeriksaan solusi kontinu untuk soal dua kendala dalam Bab 14. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 14 menuju kajian kasus gudang Bab 18; Sumber: Boyd & Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan solusi, tanpa memeriksa kelengkungan maupun kelayakan titik terhadap kedua batas daya listrik.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Analisis stasioneritas pada soal campuran dengan parameter $(a,h,k)=(2,7,37)$, disertai verifikasi bahwa nilai minimum fungsi ialah $f^*=37$.</p>
<h4>Tujuan</h4>
<p>Menguasai penentuan titik minimum untuk model batas daya listrik dengan parameter $(a,h,k)=(2,7,37)$ serta memeriksa kelayakan kandidat terhadap batas yang berlaku.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-28=0$ memberikan kandidat stasioner $x^*=7$.</li><li>Nilai turunan kedua, $f''(x)=4>0$, menunjukkan kurvatur positif dan mengonfirmasi minimum.</li><li>Substitusi $x^*=7$ ke fungsi menghasilkan $f^*=37$; hasil ini tercatat pada indeks 73.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah kontinu $x_{14C}\in\mathbb{R}$ mengukur skala batas daya listrik. Notasi $f^*_{14C}=37$ menyatakan nilai optimal lokal sekaligus global untuk model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{14C}(x)=2x^2-28x+135$. Tentukan titik stasioner melalui syarat orde pertama $f'(x)=0$, lalu periksa syarat orde kedua $f''(x)=4>0$. Setelah itu, evaluasi fungsi pada kandidat dan pastikan nilainya memenuhi batas daya listrik.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model batas daya listrik $f_{14C}(x)=2x^2-28x+135$, penyelesaian $4x-28=0$ memberi $x^*=7$. Karena $f''(7)=4>0$, titik tersebut merupakan minimum global dengan nilai $f^*=37$.</li><li>Hitung $f_{14C}(8)$ dan bandingkan dengan minimum. Hasilnya $39$, atau $2$ satuan lebih tinggi daripada $f^*=37$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada soal campuran dalam Bab 14 (latihan berkendala). Formulasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 14 menuju kajian kasus gudang Bab 18; Sumber: Nocedal &amp; Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan minimum tanpa memeriksa $f''(x)=4$. Kandidat juga harus diuji terhadap kelayakan batas daya listrik.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Menafsirkan hasil pembahasan sebagai ukuran efisiensi pada penetapan batas daya listrik.</p>
<h4>Tujuan</h4>
<p>Menguasai analisis fungsi batas daya listrik dengan parameter $(a,h,k)=(3,8,40)$ dan menilai makna nilai minimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan stasioner $f'(x)=6x-48=0$ memberikan kandidat optimum $x^*=8$.</li><li>Karena turunan kedua bernilai $f''(x)=6>0$, grafik cekung ke atas dan kandidat tersebut merupakan minimum.</li><li>Substitusi $x^*=8$ ke fungsi menghasilkan $f^*=40$ (indeks 74); sifat kuadratik cembung memastikan minimum global pada domain real.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{14D}\in\mathbb{R}$ merepresentasikan skala batas daya listrik. Notasi $f^*_{14D}=40$ menyatakan nilai minimum fungsi pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{14D}(x)=3x^2-48x+232$. Tentukan titik stasioner dari syarat orde pertama $f'(x)=0$, lalu verifikasi minimum melalui $f''(x)=6>0$ dan periksa kelayakan batas daya listrik yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model batas daya listrik $f_{14D}(x)=3x^2-48x+232$, diperoleh $f'(x)=6x-48=0$ sehingga $x^*=8$. Nilai $f''(8)=6>0$ menegaskan minimum global, dengan $f^*=40$.</li><li>Hitung $f_{14D}(9)$ dan bandingkan dengan minimum. Hasilnya $43$, yakni $3$ satuan di atas $f^*=40$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini terbatas pada materi Bab 14 tentang latihan berkendala; optimasi dengan variabel bilangan bulat menjadi cakupan Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 14 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menerima $f'(x)=0$ sebagai bukti cukup tanpa memeriksa kelengkungan melalui $f''(x)=6$ atau memastikan bahwa kandidat memenuhi batas daya listrik.</p>
</details>

<details><summary><h3>E. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Subbab 14.E (indeks 75) mengulas pemeriksaan kandidat optimum dan kelayakannya terhadap batas daya listrik.</p>
<h4>Tujuan</h4>
<p>Menggunakan parameter $(a,h,k)=(2,9,43)$ untuk menentukan titik minimum fungsi kuadratik dan memeriksa pemenuhan batas daya yang berlaku.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan $f'(x)=4x-36=0$ memberikan kandidat optimum $x^*=9$.</li><li>Turunan kedua bernilai $f''(x)=4>0$, sehingga fungsi cembung dan titik tersebut merupakan minimum global.</li><li>Substitusi $x^*=9$ menghasilkan $f^*=43$; kelayakan terhadap batas daya diperiksa berdasarkan kendala yang ditetapkan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah riil $x_{14E}\in\mathbb{R}$ mewakili skala batas daya listrik. Notasi $f^*_{14E}=43$ menyatakan nilai minimum fungsi pada titik optimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{14E}(x)=2x^2-36x+205$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu pastikan sifat minimum melalui $f''(x)=4>0$ dan verifikasi kelayakan kandidat terhadap kendala daya.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{14E}(x)=2x^2-36x+205$, diperoleh $f'(x)=4x-36=0$, sehingga $x^*=9$. Karena $f''(9)=4>0$, titik ini adalah minimum global dengan $f^*=43$.</li><li>Hitung $f_{14E}(10)$ dan bandingkan dengan minimum. Hasilnya $45$, atau 2 satuan lebih tinggi daripada $f^*=43$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pemeriksaan kendala aktif dalam Bab 14 tentang latihan berkendala. Optimasi dengan peubah bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 14 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan $f'(x)=0$ sebagai kesimpulan tanpa menguji kelengkungan atau memastikan kandidat memenuhi batas daya dapat menghasilkan keputusan optimum yang tidak sah.</p>
</details>

</details>

<details><summary><h2>Bab 15: Soal cerita biaya produksi melengkung</h2></summary>
<p><strong>Catatan:</strong> Bab ini meminimalkan biaya rata-rata unit dari fungsi biaya kuadratik $C(q)=F+vq+aq^2$.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Pembacaan data model biaya produksi pabrik keramik berkode 15A dengan parameter \(a=3\).</p>
<h4>Tujuan</h4>
<p>Menginterpretasikan titik biaya minimum untuk model pabrik keramik dengan parameter \((a,h,k)=(3,6,33)\), serta mengaitkan hasil optimasi dengan nilai fungsi.</p>
<h4>Poin bahasan</h4>
<ul><li>Akar turunan \(f'(x)=6x-36\) memberi kandidat minimum \(x^*=6\).</li><li>Karena \(f''(x)=6>0\), grafik cembung dan titik stasioner tersebut merupakan minimum.</li><li>Substitusi \(x=6\) menghasilkan \(f^*=33\), yang tercatat pada indeks 76.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{15A}\in\mathbb{R}\) mengukur skala biaya pabrik keramik. Simbol \(f^*_{15A}=33\) menyatakan nilai minimum fungsi pada model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{15A}(x)=3x^2-36x+141\). Cari titik stasioner dengan menyelesaikan \(f'(x)=0\), lalu periksa kelengkungan melalui \(f''(x)=6>0\). Nilai fungsi pada kandidat memberikan \(f_{15A}(6)=33\); jika domain dibatasi, bandingkan pula dengan nilai pada batas yang layak.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model biaya keramik 15A, \(f'(x)=6x-36=0\) menghasilkan \(x^*=6\). Turunan kedua bernilai \(f''(6)=6>0\), sehingga minimum global pada domain real adalah \(f^*=33\).</li><li>Hitung \(f_{15A}(7)\) dan bandingkan dengan nilai minimum. Hasilnya \(36\), atau 3 satuan lebih tinggi daripada \(f^*=33\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada penafsiran data soal biaya produksi berkendala kurva dalam Bab 15. Optimasi dengan variabel bilangan bulat dialihkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 15 menuju kajian kasus gudang Bab 18; Sumber: Boyd & Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menyimpulkan minimum dapat menghasilkan keputusan keliru. Periksa tanda turunan kedua dan, bila skala biaya dibatasi, pastikan kandidat memenuhi domain serta bandingkan dengan nilai pada batasnya.</p>
</details>

<details><summary><h3>B. Menyusun model</h3></summary>
<p><strong>Brief:</strong> Gunakan turunan hingga orde dua untuk menentukan titik biaya minimum dan merumuskan model pada $x^*=7$.</p>
<h4>Tujuan</h4>
<p>Peserta mampu memformulasikan dan menganalisis fungsi biaya produksi pabrik keramik dengan parameter $(a,h,k)=(4,7,36)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=8x-56=0$ menempatkan titik stasioner pada $x^*=7$.</li><li>Nilai $f''(x)=8$ menunjukkan kurva cembung; titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x=7$ ke fungsi memberi $f^*=36$ (indeks 77).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{15B}\in\mathbb{R}$ menyatakan skala produksi pada model biaya pabrik keramik. Notasi $f^*_{15B}=36$ menyatakan nilai fungsi minimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model biaya dinyatakan oleh $f_{15B}(x)=4x^2-56x+232$. Tentukan kandidat dengan syarat orde pertama $f'(x)=0$, lalu uji kelengkungan melalui $f''(x)=8>0$. Setelah itu, evaluasi fungsi pada kandidat untuk memperoleh nilai minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{15B}(x)=4x^2-56x+232$, diperoleh $f'(x)=8x-56=0$, sehingga $x^*=7$. Karena $f''(7)=8>0$, titik tersebut adalah minimum global dengan $f^*=36$.</li><li>Hitung $f_{15B}(8)$ dan bandingkan dengan nilai minimum. Hasilnya $40$, atau $4$ satuan lebih tinggi daripada $f^*=36$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup pemodelan kontinu untuk soal cerita biaya produksi melengkung di Bab 15. Formulasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 15 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap syarat $f'(x)=0$ sudah cukup untuk menyimpulkan adanya minimum. Periksa pula turunan kedua dan, jika domain model memuat batas produksi, pastikan kandidat memenuhi batas tersebut serta bandingkan nilainya dengan titik batas yang relevan.</p>
</details>

<details><summary><h3>C. Menghitung</h3></summary>
<p><strong>Brief:</strong> Verifikasi titik stasioner pada model biaya pabrik keramik dan tetapkan nilai minimum $f^*=39$.</p>
<h4>Tujuan</h4>
<p>Subbab ini melatih penyelesaian masalah menghitung untuk fungsi biaya pabrik keramik dengan parameter $(a,h,k)=(3,8,39)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=6x-48=0$ memberikan kandidat stasioner $x^*=8$.</li><li>Nilai $f''(x)=6>0$ menunjukkan fungsi cembung, sehingga titik stasioner merupakan minimum.</li><li>Substitusi $x^*=8$ ke fungsi menghasilkan $f^*=39$ pada indeks 78.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{15C}\in\mathbb{R}$ merepresentasikan skala biaya pabrik keramik. Nilai optimal lokal maupun global ditulis $f^*_{15C}=39$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model yang dianalisis ialah $f_{15C}(x)=3x^2-48x+231$. Cari titik stasioner dengan syarat orde pertama $f'(x)=0$, lalu periksa syarat orde kedua $f''(x)=6>0$. Pastikan pula kandidat memenuhi batas kelayakan model.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $C(q)=800+20q+0{,}5q^2$, biaya rata-rata ialah $AC(q)=800/q+20+0{,}5q$. Persamaan $AC'(q)=-800/q^2+0{,}5=0$ menghasilkan $q^*=40$ unit, $AC^*=60$, dan $C^*=2400$.</li><li>Latihan: tentukan $AC(20)$ dan $AC(50)$. Hasilnya $AC(20)=70$ dan $AC(50)=61$; kedua nilai melampaui minimum $60$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada masalah menghitung dalam Bab 15, khususnya soal cerita dengan biaya produksi melengkung. Formulasi bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 15 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan minimum hanya dari $f'(x)=0$. Verifikasi kelengkungan melalui $f''(x)=6$ dan periksa apakah titik kandidat memenuhi batas biaya pabrik keramik.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menafsirkan titik minimum fungsi biaya sebagai dasar menilai efisiensi produksi pabrik keramik.</p>
<h4>Tujuan</h4>
<p>Gunakan model biaya dengan parameter $(a,h,k)=(4,9,42)$ untuk menentukan skala produksi yang meminimalkan biaya dan menafsirkan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=8x-72=0$ memberi titik stasioner $x^*=9$.</li><li>Karena $f''(x)=8>0$, grafik cekung ke atas; titik stasioner tersebut merupakan minimum global pada domain real.</li><li>Substitusi $x=9$ ke fungsi menghasilkan biaya minimum $f^*=42$ (indeks 79).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{15D}\in\mathbb{R}$ menyatakan skala biaya pabrik keramik. Simbol $f^*_{15D}=42$ merujuk pada nilai minimum fungsi biaya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{15D}(x)=4x^2-72x+366$. Cari kandidat minimum dengan syarat orde pertama $f'(x)=0$, lalu verifikasi menggunakan turunan kedua $f''(x)=8>0$ dan hitung nilai fungsi pada kandidat tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{15D}(x)=4x^2-72x+366$, persamaan $f'(x)=8x-72=0$ memberikan $x^*=9$. Nilai $f''(9)=8>0$ menegaskan minimum global, dengan $f^*=42$.</li><li>Hitung biaya saat $x=10$ dan bandingkan dengan minimum. Hasilnya $f_{15D}(10)=46$, atau 4 satuan lebih tinggi daripada $f^*=42$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini terbatas pada penarikan kesimpulan dari soal biaya produksi berbentuk fungsi melengkung di Bab 15. Optimasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 15 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja sudah membuktikan minimum dapat menghasilkan kesimpulan prematur. Periksa kelengkungan melalui $f''(x)$ serta pastikan kandidat memenuhi batas kelayakan skala biaya pabrik keramik.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Pencatatan hasil optimasi pada model biaya pabrik keramik dengan indeks minimum 80.</p>
<h4>Tujuan</h4>
<p>Menetapkan skala produksi yang meminimumkan biaya untuk parameter $(a,h,k)=(3,10,45)$, lalu mencatat nilai fungsi pada titik tersebut.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=6x-60=0$ memberikan titik stasioner $x^*=10$.</li><li>Karena $f''(x)=6>0$, fungsi cembung dan titik stasioner merupakan minimum.</li><li>Substitusi $x^*$ menghasilkan biaya minimum $f^*=45$, sesuai indeks 80.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel riil $x_{15E}\in\mathbb{R}$ menyatakan skala biaya pabrik keramik. Notasi $f^*_{15E}=45$ menunjukkan nilai minimum fungsi pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{15E}(x)=3x^2-60x+345$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, kemudian verifikasi kelengkungan melalui $f''(x)=6>0$. Pastikan pula kandidat memenuhi batas kelayakan model.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{15E}(x)=3x^2-60x+345$, diperoleh $f'(x)=6x-60=0$, sehingga $x^*=10$. Nilai $f''(10)=6>0$ menegaskan minimum global, dengan $f^*=45$.</li><li>Hitung $f_{15E}(11)$ dan bandingkan dengan minimum. Hasilnya $48$, atau 3 satuan lebih tinggi daripada $f^*=45$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pencatatan solusi kontinu dalam Bab 15, khususnya soal cerita biaya produksi dengan fungsi melengkung. Pembatasan variabel pada bilangan bulat menjadi bahasan Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 15 menuju kajian kasus gudang Bab 18; Sumber: Hillier & Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja sudah membuktikan minimum, tanpa memeriksa $f''(x)=6$ dan kelayakan $x=10$ terhadap batas biaya pabrik keramik.</p>
</details>

</details>

<details><summary><h2>Bab 16: Menaksir titik optimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan nilai solusi eksak terhadap evaluasi titik grid di sekitarnya.</p>

<details><summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Brief:</strong> Subbab 16.A merumuskan contoh acuan untuk tabel uji grid berkode 16A dengan parameter \(a=1\).</p>
<h4>Tujuan</h4>
<p>Menggunakan fungsi kuadratik untuk menentukan titik minimumnya, memeriksa kelengkungan, lalu membandingkan nilai fungsi pada titik uji lain.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=2x-4=0\) memberikan kandidat stasioner \(x^*=2\).</li><li>Karena \(f''(x)=2>0\), fungsi cembung dan titik stasioner tersebut merupakan minimum global.</li><li>Substitusi \(x^*=2\) menghasilkan \(f^*=35\), dengan indeks tabel 81.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{16A}\in\mathbb{R}\) menyatakan skala pada tabel uji grid. Simbol \(f^*_{16A}=35\) menandai nilai optimum model.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{16A}(x)=1x^2-4x+39\). Cari kandidat dengan menyelesaikan syarat orde pertama \(f'(x)=0\), lalu periksa syarat orde kedua \(f''(x)=2>0\). Nilai fungsi pada kandidat adalah \(f_{16A}(2)=35\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk kode 16A, penyelesaian \(2x-4=0\) memberi \(x^*=2\). Nilai \(f''(2)=2>0\) mengonfirmasi minimum global dengan \(f^*=35\).</li><li>Hitung \(f_{16A}(3)\) dan bandingkan dengan optimum. Hasilnya \(36\), yakni satu satuan lebih besar daripada \(35\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada contoh pembanding Bab 16 untuk menaksir titik optimum. Optimasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 16 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan minimum tanpa memeriksa \(f''(x)\). Jika tabel grid memiliki batas kelayakan, pastikan pula kandidat \(x^*=2\) berada dalam rentang yang diizinkan.</p>
</details>

<details><summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Brief:</strong> Audit kewajaran kandidat optimum di $x^*=3$ dengan turunan pertama dan kedua.</p>
<h4>Tujuan</h4>
<p>Menggunakan parameter $(a,h,k)=(2,3,38)$ untuk menilai kandidat kontinu pada tabel uji grid dan membandingkan nilainya dengan titik grid lain.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=4x-12$, persamaan stasioner memberi $x^*=3$.</li><li>Karena $f''(x)=4>0$, grafik cekung ke atas; kandidat tersebut merupakan minimum global pada domain kontinu.</li><li>Substitusi $x^*=3$ menghasilkan $f^*=38$, sesuai indeks 82 pada tabel uji grid.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{16B}\in\mathbb{R}$ menyatakan skala pada tabel uji grid. Nilai optimum ditulis $f^*_{16B}=38$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{16B}(x)=2x^2-12x+56$. Cari titik stasioner dengan $f'(x)=0$, lalu periksa kelengkungan melalui $f''(x)=4>0$. Pastikan pula kandidat memenuhi batas tabel uji grid.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{16B}(x)=2x^2-12x+56$, diperoleh $f'(x)=4x-12=0$, sehingga $x^*=3$. Nilai $f''(3)=4>0$ mengonfirmasi minimum global, dengan $f^*=38$.</li><li>Hitung $f_{16B}(4)$ dan bandingkan dengan nilai minimum. Hasilnya $40$, atau 2 satuan lebih tinggi daripada $f^*=38$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pemeriksaan kewajaran dalam Bab 16, yang menaksir titik optimum kontinu. Model dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 16 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, & Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan minimum, tanpa memeriksa $f''(x)=4$ atau memastikan $x^*=3$ berada dalam batas tabel uji grid.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menentukan titik stasioner pada fungsi kuadratik dan memverifikasi minimum $f^*=41$.</p>
<h4>Tujuan</h4>
<p>Subbab ini melatih analisis fungsi uji grid berparameter $(a,h,k)=(1,4,41)$ melalui syarat stasioner dan uji kelengkungan.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=2x-8$, persamaan stasioner memberi kandidat $x^*=4$.</li><li>Turunan kedua bernilai konstan, $f''(x)=2>0$, sehingga fungsi cekung ke atas dan titik stasionernya merupakan minimum.</li><li>Substitusi $x^*=4$ ke fungsi menghasilkan $f^*=41$, yang tercatat pada indeks 83.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{16C}\in\mathbb{R}$ mewakili skala pada tabel uji grid. Simbol $f^*_{16C}=41$ menyatakan nilai optimum lokal sekaligus global untuk model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{16C}(x)=1x^2-8x+57$. Cari titik stasioner dengan menyelesaikan $f'(x)=0$, lalu periksa $f''(x)=2>0$. Pastikan pula bahwa kandidat $x=4$ termasuk dalam batas tabel uji grid.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{16C}(x)=1x^2-8x+57$, diperoleh $f'(x)=2x-8=0$, sehingga $x^*=4$. Karena $f''(4)=2>0$, titik tersebut adalah minimum global dengan nilai $f^*=f_{16C}(4)=41$.</li><li>Hitung $f_{16C}(5)$ dan bandingkan dengan minimum. Hasilnya $f_{16C}(5)=42$, yakni $1$ satuan lebih besar daripada $f^*=41$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada penentuan dan pemeriksaan titik optimum dalam Bab 16; optimasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 16 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan minimum hanya dari $f'(x)=0$ mengabaikan pemeriksaan kelengkungan. Kandidat juga tidak sah untuk tabel uji grid apabila $x=4$ berada di luar batas yang ditetapkan.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menafsirkan catatan hasil agar efisiensi tabel uji grid dapat dinilai dari posisi dan nilai optimum.</p>
<h4>Tujuan</h4>
<p>Peserta mampu mengolah hasil pencarian optimum kontinu pada tabel uji grid dengan parameter $(a,h,k)=(2,5,44)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan turunan $f'(x)=4x-20$ bernilai nol pada kandidat optimum $x^*=5$.</li><li>Turunan kedua konstan, $f''=4>0$, sehingga fungsi cembung dan titik tersebut merupakan minimum.</li><li>Substitusi $x^*=5$ memberi $f^*=44$, yang tercatat pada indeks 84.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{16D}\in\mathbb{R}$ merepresentasikan skala pada tabel uji grid. Notasi $f^*_{16D}=44$ menyatakan nilai minimum fungsi pada titik optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model yang dicatat ialah $f_{16D}(x)=2x^2-20x+94$. Tentukan kandidat dengan syarat orde pertama $f'(x)=0$, lalu verifikasi minimum melalui $f''(x)=4>0$ dan periksa kelayakan titik terhadap batas tabel uji grid.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{16D}(x)=2x^2-20x+94$, diperoleh $f'(x)=4x-20=0$, sehingga $x^*=5$. Karena $f''(5)=4>0$, titik itu merupakan minimum global dengan nilai $f^*=44$.</li><li>Hitung $f_{16D}(6)$ dan bandingkan dengan minimum. Hasilnya $46$, atau 2 satuan lebih tinggi daripada $f^*=44$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini membatasi pembahasan pada pencatatan hasil untuk Bab 16, Menaksir titik optimum. Penanganan model dengan variabel bilangan bulat menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 16 menuju kajian kasus gudang Bab 18; Sumber: Hillier &amp; Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menyatakan optimum. Catatan hasil perlu memuat pemeriksaan kelengkungan melalui $f''=4$ serta memastikan titik kandidat memenuhi batas tabel uji grid.</p>
</details>

<details><summary><h3>E. Latihan memeriksa titik kritis</h3></summary>
<p><strong>Brief:</strong> Menguji titik kritis pada tabel uji grid melalui turunan dan nilai fungsi (indeks 85).</p>
<h4>Tujuan</h4>
<p>Subbab ini mengembangkan kecakapan memeriksa kandidat optimum untuk fungsi kuadrat dengan parameter $(a,h,k)=(1,6,47)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=2x-12=0$ menempatkan kandidat stasioner di $x^*=6$.</li><li>Karena $f''(x)=2>0$, kurva cembung dan titik tersebut merupakan minimum.</li><li>Substitusi $x^*=6$ memberi $f^*=47$, sesuai indeks 85.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan $x_{16E}\in\mathbb{R}$ untuk menyatakan skala kontinu pada tabel uji grid. Simbol $f^*_{16E}=47$ menyatakan nilai optimum fungsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi yang diperiksa ialah $f_{16E}(x)=1x^2-12x+83$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu verifikasi menggunakan turunan kedua $f''(x)=2>0$ dan periksa kelayakan terhadap batas tabel uji grid.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{16E}(x)=1x^2-12x+83$, persamaan $2x-12=0$ menghasilkan $x^*=6$. Nilai $f''(6)=2>0$ menegaskan minimum global dengan $f^*=47$.</li><li>Hitung $f_{16E}(7)$ dan bandingkan dengan nilai minimum. Hasilnya $48$, yakni satu satuan di atas $f^*=47$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pemeriksaan titik kritis untuk penaksiran optimum di Bab 16. Optimasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 16 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan optimum hanya dari $f'(x)=0$ melewatkan verifikasi kelengkungan. Kandidat juga harus memenuhi batas yang berlaku pada tabel uji grid.</p>
</details>

<details><summary><h3>F. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Subbab 16.F menguji status kendala di sekitar kandidat optimum \(x^*=7\) pada tabel uji grid (unit 86).</p>
<h4>Tujuan</h4>
<p>Menentukan apakah titik stasioner \(x=7\) memenuhi syarat minimum dan apakah kendala yang dinyatakan aktif pada titik tersebut.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=4x-28=0\) memberikan kandidat \(x^*=7\).</li><li>Nilai \(f''(x)=4>0\) menunjukkan kurva cembung dan menegaskan bahwa kandidat tersebut merupakan minimum global.</li><li>Substitusi ke fungsi menghasilkan \(f(7)=50\), sesuai nilai pada indeks 86; karena domain yang diberikan adalah \(\mathbb{R}\), tidak ada batas domain yang aktif di titik itu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu \(x_{16F}\in\mathbb{R}\) menyatakan skala pada tabel uji grid. Nilai minimum ditulis \(f^*_{16F}=50\), yang dicapai saat \(x^*_{16F}=7\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{16F}(x)=2x^2-28x+148\). Cari titik stasioner dengan menyelesaikan \(f'_{16F}(x)=4x-28=0\), lalu periksa \(f''_{16F}(x)=4>0\). Terakhir, evaluasi fungsi di kandidat dan cocokkan dengan nilai tabel. Pemeriksaan status kendala memerlukan batas atau syarat eksplisit; untuk domain \(\mathbb{R}\) yang tercantum, tidak ada batas hingga yang mengikat.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi \(f_{16F}(x)=2x^2-28x+148\), persamaan turunan pertama memberi \(x^*=7\). Karena turunan keduanya bernilai \(4>0\), titik tersebut adalah minimum global, dengan \(f^*=50\).</li><li>Hitung \(f_{16F}(8)\) dan bandingkan dengan minimum. Hasilnya \(52\), yakni 2 satuan lebih tinggi daripada \(f^*=50\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pemeriksaan kandidat optimum dan kendala domain dalam Bab 16. Optimasi dengan variabel bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 16 menuju kajian kasus gudang Bab 18; Sumber: Boyd &amp; Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) saja sudah cukup untuk memastikan minimum, tanpa memeriksa kelengkungan atau mencocokkan titik kandidat dengan batas domain yang benar-benar ditetapkan.</p>
</details>

</details>

<details><summary><h2>Bab 17: Optimasi nonlinier dan keputusan harga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menentukan harga jual dan kuantitas optimum bagi kurva permintaan linear.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Subbab 17.A (kode 17A) merumuskan contoh optimasi harga tiket dengan parameter \(a=2\).</p>
<h4>Tujuan</h4>
<p>Menggunakan turunan untuk menentukan dan memeriksa harga optimal pada model tiket berparameter \((a,h,k)=(2,3,37)\).</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=4x-12=0\) memberikan titik stasioner \(x^*=3\).</li><li>Karena \(f''(x)=4>0\), fungsi cembung dan titik tersebut merupakan minimum.</li><li>Substitusi \(x=3\) menghasilkan \(f^*=37\), dengan indeks 87.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala harga tiket dinyatakan oleh \(x_{17A}\in\mathbb{R}\). Nilai optimal model diberi notasi \(f^*_{17A}=37\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{17A}(x)=2x^2-12x+55\). Tentukan kandidat melalui \(f'(x)=0\), lalu verifikasi minimum dengan \(f''(x)=4>0\); periksa pula apakah kandidat memenuhi batas harga yang berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk permintaan \(P(q)=100-2q\) dan biaya \(C(q)=20q+150\), laba menjadi \(\pi(q)=-2q^2+80q-150\). Titik maksimum terjadi pada \(q^*=20\), sehingga \(P^*=60\) dan \(\pi^*=650\).</li><li>Evaluasi laba jika harga ditetapkan \(P=70\), yang berpadanan dengan \(q=15\). Hasilnya \(\pi(15)=1050-450=600\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada contoh optimasi nonlinier dan keputusan harga dalam Bab 17. Pemodelan bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 17 menuju kajian kasus gudang Bab 18; Sumber: Bazaraa, Sherali, &amp; Shetty (2006), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah membuktikan optimum tanpa memeriksa \(f''(x)=4\) dan kelayakan \(x=3\) terhadap batas penetapan harga tiket.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Verifikasi titik harga optimal dengan turunan pertama dan kedua, kemudian cocokkan nilai fungsi pada $x^*=4$.</p>
<h4>Tujuan</h4>
<p>Subbab ini melatih pengujian solusi model penetapan harga tiket dengan parameter $(a,h,k)=(3,4,40)$ melalui kondisi optimalitas dan evaluasi fungsi.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=6x-24$, kondisi stasioner memberikan kandidat $x^*=4$.</li><li>Nilai $f''(x)=6>0$ menunjukkan fungsi cembung; titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x^*=4$ memberi $f^*=40$, sesuai indeks 88 pada konstanta fungsi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{17B}\in\mathbb{R}$ merepresentasikan skala harga tiket. Notasi $f^*_{17B}=40$ menyatakan nilai fungsi minimum pada solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{17B}(x)=3x^2-24x+88$. Tentukan kandidat dengan syarat orde pertama $f'(x)=0$, lalu periksa syarat orde kedua $f''(x)=6>0$. Terakhir, evaluasi fungsi pada kandidat dan pastikan batas kelayakan harga tidak menyingkirkannya.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model tiket $f_{17B}(x)=3x^2-24x+88$, diperoleh $f'(x)=6x-24=0$, sehingga $x^*=4$. Karena $f''(4)=6>0$ dan koefisien kuadrat positif, titik ini merupakan minimum global dengan $f^*=40$.</li><li>Hitung $f_{17B}(5)$ dan bandingkan hasilnya dengan minimum. Kunci: $f_{17B}(5)=43$, yakni 3 satuan di atas $f^*=40$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada verifikasi solusi optimasi nonlinier dan keputusan harga dalam Bab 17. Penanganan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 17 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan solusi tanpa memeriksa kelengkungan atau memastikan kandidat memenuhi batas kelayakan harga tiket.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini menilai kestasioneran kandidat dan mengonfirmasi minimum fungsi sebesar $f^*=43$.</p>
<h4>Tujuan</h4>
<p>Menentukan nilai optimal model harga tiket dengan parameter $(a,h,k)=(2,5,43)$ melalui syarat turunan dan pemeriksaan kelengkungan.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=4x-20=0$ memberikan kandidat stasioner $x^*=5$.</li><li>Nilai $f''(x)=4>0$ menunjukkan fungsi cembung; kandidat tersebut merupakan minimum.</li><li>Substitusi $x^*=5$ ke fungsi menghasilkan $f^*=43$ (indeks 89).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{17C}\in\mathbb{R}$ merepresentasikan skala harga tiket. Notasi $f^*_{17C}=43$ menyatakan nilai fungsi pada optimum global model.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{17C}(x)=2x^2-20x+93$. Cari titik stasioner dari $f'(x)=0$, lalu verifikasi minimum dengan $f''(x)=4>0$. Evaluasi fungsi di titik itu untuk memperoleh nilai optimal.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model harga tiket tersebut, $4x-20=0$ memberi $x^*=5$. Karena $f''(5)=4>0$, titik ini adalah minimum global, dengan $f_{17C}(5)=43$.</li><li>Hitung $f_{17C}(6)$ dan bandingkan dengan optimum. Hasilnya $f_{17C}(6)=45$, yakni 2 satuan lebih tinggi daripada $f^*=43$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada penarikan kesimpulan untuk optimasi harga dalam Bab 17. Formulasi dengan variabel bilangan bulat tersedia di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 17 menuju kajian kasus gudang Bab 18; Sumber: Hillier & Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan minimum, tanpa memeriksa $f''(x)=4$ atau memastikan kandidat memenuhi batas kelayakan harga tiket.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menafsirkan catatan hasil optimasi sebagai dasar pemilihan skala harga tiket yang efisien.</p>
<h4>Tujuan</h4>
<p>Subbab ini melatih penggunaan model kuadratik dengan parameter $(a,h,k)=(3,6,46)$ untuk menentukan skala harga tiket yang meminimalkan fungsi biaya.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan turunan $f'(x)=6x-36$ memberikan titik stasioner $x^*=6$.</li><li>Turunan kedua konstan, $f''(x)=6>0$, sehingga fungsi cembung dan titik stasioner merupakan minimum.</li><li>Substitusi $x^*=6$ menghasilkan $f^*=46$, dengan indeks 90 sebagai penanda hasil pencatatan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{17D}\in\mathbb{R}$ menyatakan skala penetapan harga tiket. Simbol $f^*_{17D}=46$ menandai nilai minimum lokal sekaligus global pada model tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{17D}(x)=3x^2-36x+154$. Cari titik stasioner dengan syarat orde pertama $f'(x)=0$, lalu verifikasi minimum melalui syarat orde kedua $f''(x)=6>0$ dan hitung nilai fungsi pada titik tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk $f_{17D}(x)=3x^2-36x+154$, diperoleh $f'(x)=6x-36=0$, sehingga $x^*=6$. Karena $f''(6)=6>0$, titik ini adalah minimum global; substitusi memberi $f^*=46$.</li><li>Hitung $f_{17D}(7)$ dan bandingkan dengan nilai minimum. Hasilnya $49$, atau 3 satuan lebih tinggi daripada $f^*=46$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pencatatan hasil optimasi kontinu dalam Bab 17, khususnya keputusan harga. Formulasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 17 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan $f'(x)=0$ sebagai kesimpulan akhir mengabaikan pemeriksaan kelengkungan dan kelayakan nilai $x$ terhadap batas penetapan harga tiket.</p>
</details>

<details><summary><h3>E. Memeriksa kendala aktif</h3></summary>
<p><strong>Brief:</strong> Analisis harga tiket dengan indeks 91 untuk menentukan apakah titik optimum berada pada batas kendala atau di bagian interior domain.</p>
<h4>Tujuan</h4>
<p>Menggunakan parameter $(a,h,k)=(2,7,49)$ untuk menemukan kandidat optimum dan memeriksa kelayakannya terhadap kendala aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=4x-28=0$ diperoleh titik stasioner $x^*=7$.</li><li>Karena $f''(x)=4>0$, fungsi cembung ketat; titik stasioner tersebut merupakan minimum global pada $\mathbb{R}$.</li><li>Substitusi $x^*=7$ memberi $f^*=49$, sesuai indeks 91; tanpa batas tambahan yang mengikat, solusi berada di interior domain.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel riil $x_{17E}$ menyatakan skala penetapan harga tiket. Simbol $f^*_{17E}=49$ menandai nilai minimum fungsi pada solusi $x^*=7$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{17E}(x)=2x^2-28x+147$. Cari akar kondisi orde pertama $f'(x)=4x-28=0$, lalu evaluasi kelengkungan melalui $f''(x)=4>0$. Terakhir, uji kelayakan kandidat terhadap batas yang berlaku; model yang diberikan tidak mencantumkan batas eksplisit.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk fungsi harga tiket tersebut, persamaan $4x-28=0$ menghasilkan $x^*=7$. Nilai $f''(7)=4$ menegaskan minimum global, dengan $f(7)=49$.</li><li>Hitung $f_{17E}(8)$ dan bandingkan dengan nilai minimum. Hasilnya $f_{17E}(8)=51$, yaitu 2 satuan lebih tinggi daripada $f^*=49$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan kendala aktif dalam Bab 17, Optimasi nonlinier dan keputusan harga. Formulasi keputusan dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 17 menuju kajian kasus gudang Bab 18; Sumber: Boyd & Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja sudah membuktikan solusi optimal, tanpa memeriksa kelengkungan dan kelayakan terhadap batas. Untuk model ini, uji $f''=4>0$ memastikan minimum; pemeriksaan batas tetap diperlukan bila kendala eksplisit ditambahkan.</p>
</details>

</details>

<details><summary><h2>Bab 18: Kajian kasus penentuan luas gudang</h2></summary>
<p><strong>Catatan:</strong> Bab ini meminimalkan biaya dinding gudang persegi panjang seluas $800\,\mathrm{m}^2$ dengan Lagrange.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Subbab 18.A merumuskan cara membaca keluaran model luas gudang logistik berkode 18A dengan parameter \(a=3\).</p>
<h4>Tujuan</h4>
<p>Menafsirkan titik optimum model luas gudang untuk parameter \((a,h,k)=(3,4,39)\), termasuk nilai fungsi pada titik tersebut.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari \(f'(x)=6x-24=0\), diperoleh kandidat optimum \(x^*=4\).</li><li>Karena \(f''(x)=6>0\), grafik cekung ke atas dan titik stasioner merupakan minimum.</li><li>Evaluasi fungsi di \(x=4\) memberi \(f^*=39\), tercatat sebagai indeks 92.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel riil \(x_{18A}\) menyatakan skala luas gudang logistik. Simbol \(f^*_{18A}=39\) menandai nilai fungsi minimum lokal sekaligus global pada model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah \(f_{18A}(x)=3x^2-24x+87\). Cari titik stasioner dengan menyelesaikan \(f'(x)=0\), lalu verifikasi minimum melalui \(f''(x)=6>0\). Nilai fungsi di titik terpilih menentukan \(f^*_{18A}\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model 18A, \(f'_{18A}(x)=6x-24\), sehingga \(f'_{18A}(x)=0\) menghasilkan \(x^*=4\). Selanjutnya, \(f''_{18A}(4)=6>0\) dan \(f_{18A}(4)=39\); jadi minimum globalnya bernilai 39.</li><li>Hitung \(f_{18A}(5)\), kemudian bandingkan dengan minimum. Hasilnya \(f_{18A}(5)=42\), atau 3 satuan lebih tinggi daripada \(f^*=39\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pembacaan data dalam Bab 18, khususnya kasus penentuan luas gudang. Formulasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 18 menuju kajian kasus gudang Bab 18; Sumber: Winston (2004), Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan optimum dapat menghasilkan kesimpulan keliru. Periksa tanda turunan kedua dan pastikan kandidat memenuhi batas kelayakan luas gudang logistik.</p>
</details>

<details><summary><h3>B. Menyusun model</h3></summary>
<p><strong>Brief:</strong> Bentuk model luas gudang logistik dan tentukan titik minimumnya melalui turunan pertama serta kedua di $x^*=5$.</p>
<h4>Tujuan</h4>
<p>Peserta mampu merumuskan model kasus gudang dengan parameter $(a,h,k)=(4,5,42)$ dan mengidentifikasi minimum yang dihasilkannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=8x-40=0$ memberikan calon optimum $x^*=5$.</li><li>Nilai $f''(x)=8>0$ menunjukkan kurva cembung, sehingga titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x=5$ menghasilkan $f^*=42$; indeksnya adalah 93.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala luas gudang dinyatakan oleh peubah kontinu $x_{18B}\in\mathbb{R}$. Notasi $f^*_{18B}=42$ menyatakan nilai fungsi minimum lokal maupun global untuk model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $f_{18B}(x)=4x^2-40x+142$. Cari titik stasioner dengan syarat orde pertama $f'(x)=0$, lalu periksa syarat orde kedua $f''(x)=8>0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model gudang $f_{18B}(x)=4x^2-40x+142$, persamaan $f'(x)=8x-40=0$ memberi $x^*=5$. Karena $f''(5)=8>0$, titik itu merupakan minimum global dengan nilai $f^*=42$.</li><li>Hitung $f_{18B}(6)$ dan bandingkan hasilnya dengan minimum. Nilainya $46$, atau 4 satuan lebih tinggi daripada $f^*$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas perumusan model kontinu untuk kasus penentuan luas gudang dalam Bab 18. Formulasi dengan variabel bilangan bulat berada dalam cakupan Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 18 menuju kajian kasus gudang Bab 18; Sumber: Hillier &amp; Lieberman (2021), Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ sudah cukup untuk menetapkan optimum dapat menghasilkan kesimpulan keliru. Verifikasi $f''(x)=8$ dan pastikan nilai kandidat memenuhi batas kelayakan luas gudang.</p>
</details>

<details><summary><h3>C. Menghitung</h3></summary>
<p><strong>Brief:</strong> Menentukan titik stasioner model kuadrat dan memverifikasi bahwa nilai minimumnya $f^*=45$.</p>
<h4>Tujuan</h4>
<p>Subbab ini membahas penerapan uji turunan untuk menentukan skala luas gudang logistik yang meminimumkan fungsi biaya dengan parameter $(a,h,k)=(3,6,45)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Dari $f'(x)=6x-36=0$ diperoleh kandidat stasioner $x^*=6$.</li><li>Turunan kedua bernilai $f''(x)=6>0$, sehingga fungsi cekung ke atas dan titik stasioner tersebut merupakan minimum.</li><li>Substitusi $x^*=6$ ke fungsi menghasilkan $f^*=45$ (indeks 94).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{18C}\in\mathbb{R}$ menyatakan skala luas gudang logistik. Notasi $f^*_{18C}=45$ digunakan untuk nilai optimal fungsi pada model ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya ialah $f_{18C}(x)=3x^2-36x+153$. Tentukan titik stasioner dengan menyelesaikan syarat orde pertama $f'(x)=0$, lalu periksa sifatnya melalui turunan kedua $f''(x)=6>0$. Nilai fungsi di titik tersebut adalah $f_{18C}(6)=45$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk gudang dengan luas $LW=800\,\mathrm{m}^2$ dan biaya dinding $C(L,W)=8L+4W$ juta rupiah, gunakan $W=800/L$ sehingga $C'(L)=8-3200/L^2$. Persamaan $C'(L)=0$ memberikan $L^*=20$ m dan $W^*=40$ m; biaya minimumnya $C^*=320$ juta rupiah.</li><li>Latihan: Hitung biaya dinding jika gudang berbentuk bujur sangkar dengan $L=W\approx28{,}28$ m. Kunci: dengan sisi tak dibulatkan $\sqrt{800}$, biaya $12\sqrt{800}\approx339{,}41$ juta rupiah, atau sekitar $19{,}41$ juta lebih tinggi daripada biaya minimum.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada optimasi kontinu dalam kajian kasus gudang Bab 18. Formulasi dengan variabel bilangan bulat ditempatkan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 18 menuju kajian kasus gudang Bab 18; Sumber: Taha (2017), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja sudah membuktikan minimum. Kesimpulan itu belum sah sebelum tanda turunan kedua diperiksa; pada model ini, $f''=6>0$ menegaskan sifat minimum.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menafsirkan hasil optimasi sebagai dasar penilaian efisiensi luas gudang logistik.</p>
<h4>Tujuan</h4>
<p>Subbab 18.D mengarahkan pembaca untuk mengaitkan solusi model dengan pilihan skala luas gudang pada parameter $(a,h,k)=(4,7,48)$.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyelesaian $f'(x)=8x-56=0$ memberi titik stasioner $x^*=7$.</li><li>Turunan kedua bernilai konstan, $f''(x)=8>0$, sehingga fungsi cembung dan titik tersebut merupakan minimum global.</li><li>Substitusi $x^*=7$ ke fungsi menghasilkan $f^*=48$ (indeks 95), yang menjadi acuan untuk menilai pilihan luas lain.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel kontinu $x_{18D}\in\mathbb{R}$ merepresentasikan skala luas gudang logistik. Nilai fungsi minimum dinotasikan $f^*_{18D}=48$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan model $f_{18D}(x)=4x^2-56x+244$. Cari kandidat dengan syarat orde pertama $f'(x)=0$, lalu periksa $f''(x)=8>0$. Terakhir, substitusikan kandidat ke fungsi untuk memperoleh nilai minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model luas gudang $f_{18D}(x)=4x^2-56x+244$, persamaan $8x-56=0$ menghasilkan $x^*=7$. Karena $f''(7)=8>0$, titik ini adalah minimum global; nilainya $f^*=48$.</li><li>Hitung $f_{18D}(8)$ dan bandingkan dengan minimum. Hasilnya $52$, atau 4 satuan lebih tinggi daripada $f^*=48$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada penafsiran hasil optimasi kontinu dalam studi penentuan luas gudang Bab 18. Formulasi dengan variabel bilangan bulat disajikan di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 18 menuju kajian kasus gudang Bab 18; Sumber: Boyd & Vandenberghe (2004), Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $f'(x)=0$ saja cukup untuk menetapkan solusi dapat menghasilkan kesimpulan tanpa dasar kelengkungan. Selain menguji $f''(x)=8$, periksa pula apakah kandidat memenuhi batas kelayakan luas gudang yang ditetapkan model.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Rekam hasil optimasi luas gudang logistik: titik minimum berada pada \(x=8\), dengan nilai fungsi 51 dan indeks 96.</p>
<h4>Tujuan</h4>
<p>Menghasilkan catatan hasil yang dapat ditelusuri untuk model luas gudang dengan parameter \((a,h,k)=(3,8,51)\), mencakup lokasi minimum dan nilai fungsi pada titik tersebut.</p>
<h4>Poin bahasan</h4>
<ul><li>Persamaan \(f'(x)=6x-48=0\) memberikan satu kandidat stasioner, yaitu \(x^*=8\).</li><li>Turunan kedua bernilai konstan, \(f''(x)=6>0\); fungsi cembung ketat sehingga kandidat itu merupakan minimum global.</li><li>Substitusi \(x^*=8\) ke fungsi menghasilkan \(f^*=51\), sesuai indeks 96.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah riil \(x_{18E}\in\mathbb{R}\) menyatakan skala luas gudang logistik. Simbol \(f^*_{18E}=51\) mencatat nilai fungsi minimum pada solusi \(x^*=8\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(f_{18E}(x)=3x^2-48x+243\). Tentukan titik stasioner dari syarat orde pertama \(f'(x)=6x-48=0\), lalu periksa \(f''(x)=6>0\). Nilai fungsi pada titik tersebut adalah \(f_{18E}(8)=3(8)^2-48(8)+243=51\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model \(f_{18E}(x)=3x^2-48x+243\), persamaan \(6x-48=0\) menetapkan \(x^*=8\). Karena \(f''(8)=6>0\), titik ini adalah minimum global dengan nilai \(f^*=51\).</li><li>Hitung dan bandingkan \(f_{18E}(9)\) dengan nilai minimum. Hasilnya \(f_{18E}(9)=54\), yakni 3 satuan lebih besar daripada \(f^*=51\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencatat hasil model kontinu dalam Bab 18, yaitu kajian penentuan luas gudang. Pembatasan variabel menjadi bilangan bulat dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan urutan Bab 18 menuju kajian kasus gudang Bab 18; Sumber: Nocedal & Wright (2006), Bab 1–2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(f'(x)=0\) sudah cukup untuk menetapkan minimum dapat menghasilkan kesimpulan tanpa dasar. Periksa kelengkungan melalui \(f''(x)=6\), dan pastikan pula \(x=8\) memenuhi batas kelayakan luas gudang yang digunakan dalam model.</p>
</details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Bazaraa, M. S., Sherali, H. D., &amp; Shetty, C. M. (2006). <em>Nonlinear Programming: Theory and Algorithms</em> (3rd ed.). Wiley.</li>
  <li>Boyd, S., &amp; Vandenberghe, L. (2004). <em>Convex Optimization</em>. Cambridge University Press.</li>
  <li>Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (11th ed.). McGraw-Hill.</li>
  <li>Nocedal, J., &amp; Wright, S. J. (2006). <em>Numerical Optimization</em> (2nd ed.). Springer.</li>
  <li>Taha, H. A. (2017). <em>Operations Research: An Introduction</em> (10th ed.). Pearson.</li>
  <li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (4th ed.). Thomson Brooks/Cole.</li>
</ul>
